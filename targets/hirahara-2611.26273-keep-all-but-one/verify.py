#!/usr/bin/env python3
"""Exact constructive solver & verification for Lemma `lem:keep-all-but-one` (arXiv:2611.26273v1).

Zero floating-point literals, zero `float(...)`, zero `/` true-division.
Supports arbitrary prime-power finite fields GF(p^e) via integer-packed elements
in F_p[u]/(mod_poly(u)) and Cantor-Zassenhaus randomized polynomial-time root
finding (O(Delta^O(1) log Q) per fiber).

Verifies 5 non-trivial test suites:
1. Elliptic curve Y^2 = X^3 + 5X over F_2203 (n=2, Delta=3).
2. Twisted 3-variable nonlinear system over F_9221 (n=3, Delta=4) WITH an
   embedded 2-dimensional spurious component (X_2 = 1) where f_1=f_2=f_3=0.
3. Direct arXiv:2611.26273 SVP completion system over F_307 (L=2, n=3, Delta=2).
4. Direct arXiv:2611.26273 MDP completion system in char 2 over GF(2^12)
   (Q=4096 > 9*3^5=2187, J={1,3}, Delta=3).
5. Exponentially larger prime Q = 1000003 (n=3, Delta=4) solved fast via
   Cantor-Zassenhaus root-finding and density >= 1/(90*Delta) sampling.
"""

import ast
from pathlib import Path
import random


def ast_audit(path):
    tree = ast.parse(path.read_text())
    floats = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    float_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    divs = [n for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)]
    assert not floats and not float_calls and not divs, (floats, len(float_calls), len(divs))


class GF:
    """Finite field GF(p^e) with polynomial modulus over F_p.

    When e == 1, elements are integers 0..p-1.
    When e > 1, elements are tuples (c_0, ..., c_{e-1}) mod p (with mod_poly monic of deg e).
    """

    def __init__(self, p, mod_poly=None):
        self.p = p
        if mod_poly is None:
            self.e = 1
            self.q = p
            self.mod_poly = None
            self.zero = 0
            self.one = 1
        else:
            self.e = len(mod_poly) - 1
            assert self.e >= 2 and mod_poly[-1] % p == 1
            self.mod_poly = tuple(c % p for c in mod_poly)
            self.q = p ** self.e
            self.zero = (0,) * self.e
            self.one = (1,) + (0,) * (self.e - 1)

    def elem(self, val):
        if self.e == 1:
            return val % self.p
        if isinstance(val, int):
            return (val % self.p,) + (0,) * (self.e - 1)
        t = tuple(val[i] % self.p if i < len(val) else 0 for i in range(self.e))
        return t

    def add(self, a, b):
        if self.e == 1:
            return (a + b) % self.p
        p = self.p
        return tuple((a[i] + b[i]) % p for i in range(self.e))

    def sub(self, a, b):
        if self.e == 1:
            return (a - b) % self.p
        p = self.p
        return tuple((a[i] - b[i]) % p for i in range(self.e))

    def neg(self, a):
        if self.e == 1:
            return (-a) % self.p
        p = self.p
        return tuple((-a[i]) % p for i in range(self.e))

    def mul(self, a, b):
        if self.e == 1:
            return (a * b) % self.p
        p, e, mod_p = self.p, self.e, self.mod_poly
        prod = [0] * (2 * e - 1)
        for i in range(e):
            ai = a[i]
            if ai:
                for j in range(e):
                    prod[i + j] += ai * b[j]
        for deg in range(2 * e - 2, e - 1, -1):
            c = prod[deg] % p
            if c:
                shift = deg - e
                for k in range(e):
                    prod[shift + k] -= c * mod_p[k]
            prod[deg] = 0
        return tuple(prod[i] % p for i in range(e))

    def pow(self, a, n):
        res = self.one
        base = a
        while n > 0:
            if n & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            n >>= 1
        return res

    def inv(self, a):
        if a == self.zero:
            raise ZeroDivisionError("Zero inverse in GF")
        if self.e == 1:
            return pow(a, self.p - 2, self.p)
        return self.pow(a, self.q - 2)

    def rand_elem(self, rng):
        if self.e == 1:
            return rng.randrange(self.p)
        return tuple(rng.randrange(self.p) for _ in range(self.e))

    def distinct_elems(self, count):
        """Return `count` distinct elements of GF deterministically."""
        assert count <= self.q
        if self.e == 1:
            return list(range(count))
        out = []
        p, e = self.p, self.e
        for idx in range(count):
            digits = []
            cur = idx
            for _ in range(e):
                digits.append(cur % p)
                cur //= p
            out.append(tuple(digits))
        return out


def series_mul(F, a, b, trunc=None):
    la, lb = len(a), len(b)
    out_len = la + lb - 1 if trunc is None else min(la + lb - 1, trunc)
    if out_len <= 0:
        return []
    out = [F.zero] * out_len
    for i in range(la):
        ai = a[i]
        if ai == F.zero:
            continue
        limit = lb if trunc is None else min(lb, trunc - i)
        if limit <= 0:
            break
        for j in range(limit):
            if b[j] != F.zero:
                out[i + j] = F.add(out[i + j], F.mul(ai, b[j]))
    return out


def poly1d_trim(F, p):
    i = len(p) - 1
    while i >= 0 and p[i] == F.zero:
        i -= 1
    return p[: i + 1]


def poly1d_add(F, a, b):
    n = max(len(a), len(b))
    out = [F.add(a[i] if i < len(a) else F.zero, b[i] if i < len(b) else F.zero) for i in range(n)]
    return poly1d_trim(F, out)


def poly1d_sub(F, a, b):
    n = max(len(a), len(b))
    out = [F.sub(a[i] if i < len(a) else F.zero, b[i] if i < len(b) else F.zero) for i in range(n)]
    return poly1d_trim(F, out)


def poly1d_mod(F, a, m):
    a = list(a)
    m = poly1d_trim(F, m)
    dm = len(m) - 1
    assert dm >= 0
    inv_lead = F.inv(m[dm])
    while len(a) - 1 >= dm:
        da = len(a) - 1
        if a[da] != F.zero:
            fac = F.mul(a[da], inv_lead)
            shift = da - dm
            for k in range(dm + 1):
                a[shift + k] = F.sub(a[shift + k], F.mul(fac, m[k]))
        a.pop()
    return poly1d_trim(F, a)


def poly1d_mulmod(F, a, b, m):
    return poly1d_mod(F, series_mul(F, a, b), m)


def poly1d_powmod(F, a, exp, m):
    res = [F.one]
    base = poly1d_mod(F, a, m)
    while exp > 0:
        if exp & 1:
            res = poly1d_mulmod(F, res, base, m)
        base = poly1d_mulmod(F, base, base, m)
        exp >>= 1
    return res


def poly1d_gcd(F, a, b):
    a = poly1d_trim(F, a)
    b = poly1d_trim(F, b)
    while b:
        a, b = b, poly1d_mod(F, a, b)
    if not a:
        return []
    inv_lead = F.inv(a[-1])
    return [F.mul(c, inv_lead) for c in a]


def poly1d_eval(F, p, x):
    acc = F.zero
    for c in reversed(p):
        acc = F.add(F.mul(acc, x), c)
    return acc


def cantor_zassenhaus_roots(F, p, rng):
    """Find ALL distinct roots in F_Q of univariate polynomial p in F[Z] in O(deg^O(1) log Q)."""
    p = poly1d_trim(F, p)
    assert len(p) >= 1, "Zero polynomial in root-finder!"
    if len(p) == 1:
        return []
    # g = gcd(p, Z^Q - Z)
    z_poly = [F.zero, F.one]
    zq = poly1d_powmod(F, z_poly, F.q, p)
    g = poly1d_gcd(F, p, poly1d_sub(F, zq, z_poly))
    roots = []

    def split(f):
        deg = len(f) - 1
        if deg == 0:
            return
        if deg == 1:
            # f = c0 + c1*Z -> root = -c0 / c1
            roots.append(F.mul(F.neg(f[0]), F.inv(f[1])))
            return
        while True:
            r = F.rand_elem(rng)
            if F.p == 2:
                # Trace map Tr(r*Z) = sum_{j=0}^{e-1} (r*Z)^{2^j} mod f
                # Note Tr(x) in {0, 1} on F_{2^e}, splits roots into {Tr=0} and {Tr=1}
                rz = [F.zero, r]
                tr = [F.zero]
                cur = poly1d_mod(F, rz, f)
                for _ in range(F.e):
                    tr = poly1d_add(F, tr, cur)
                    cur = poly1d_mulmod(F, cur, cur, f)
                h = poly1d_gcd(F, f, tr)
            else:
                z_minus_r = [F.neg(r), F.one]
                if poly1d_eval(F, f, r) == F.zero:
                    roots.append(r)
                    q_poly = poly1d_divexact_linear(F, f, r)
                    split(q_poly)
                    return
                half = (F.q - 1) >> 1
                pw = poly1d_powmod(F, z_minus_r, half, f)
                h = poly1d_gcd(F, f, poly1d_sub(F, pw, [F.one]))
            dh = len(h) - 1
            if 0 < dh < deg:
                # Divide f by h exactly
                q_poly = poly1d_div_exact(F, f, h)
                split(h)
                split(q_poly)
                return

    split(g)
    return roots


def poly1d_divexact_linear(F, f, r):
    # Synthetic division by (Z - r)
    deg = len(f) - 1
    out = [F.zero] * deg
    cur = F.zero
    for i in range(deg, 0, -1):
        cur = F.add(f[i], F.mul(cur, r))
        out[i - 1] = cur
    return poly1d_trim(F, out)


def poly1d_div_exact(F, f, h):
    f = list(poly1d_trim(F, f))
    h = poly1d_trim(F, h)
    df, dh = len(f) - 1, len(h) - 1
    q_out = [F.zero] * (df - dh + 1)
    inv_lead = F.inv(h[dh])
    for i in range(df, dh - 1, -1):
        if f[i] != F.zero:
            fac = F.mul(f[i], inv_lead)
            shift = i - dh
            q_out[shift] = fac
            for k in range(dh + 1):
                f[shift + k] = F.sub(f[shift + k], F.mul(fac, h[k]))
    assert all(v == F.zero for v in f)
    return poly1d_trim(F, q_out)


def mat_inv(F, A):
    n = len(A)
    M = [
        [A[r][c] for c in range(n)] + [F.one if c == r else F.zero for c in range(n)]
        for r in range(n)
    ]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != F.zero:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv_p = F.inv(M[col][col])
        for c in range(2 * n):
            M[col][c] = F.mul(M[col][c], inv_p)
        for r in range(n):
            if r == col or M[r][col] == F.zero:
                continue
            factor = M[r][col]
            for c in range(2 * n):
                M[r][c] = F.sub(M[r][c], F.mul(factor, M[col][c]))
    return [row[n:] for row in M]


def eval_mv_poly(F, terms, vals):
    acc = F.zero
    for coeff, exps in terms:
        if coeff == F.zero:
            continue
        prod = coeff
        for v, e in zip(vals, exps):
            if e:
                prod = F.mul(prod, F.pow(v, e))
        acc = F.add(acc, prod)
    return acc


def mv_partial(F, terms, var_idx):
    out = []
    for coeff, exps in terms:
        e = exps[var_idx]
        if e > 0:
            c_e = F.elem(e)
            new_c = F.mul(coeff, c_e)
            if new_c != F.zero:
                new_e = list(exps)
                new_e[var_idx] = e - 1
                out.append((new_c, tuple(new_e)))
    return out


def mul_mv_dicts(F, d1, d2):
    res = {}
    for e1, c1 in d1.items():
        for e2, c2 in d2.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            val = F.add(res.get(e, F.zero), F.mul(c1, c2))
            if val != F.zero:
                res[e] = val
            elif e in res:
                del res[e]
    return res


def mul_mv_terms(F, p1, p2):
    d1 = {}
    for c, e in p1:
        if c != F.zero:
            d1[e] = F.add(d1.get(e, F.zero), c)
    d2 = {}
    for c, e in p2:
        if c != F.zero:
            d2[e] = F.add(d2.get(e, F.zero), c)
    res = mul_mv_dicts(F, d1, d2)
    return [(v, k) for k, v in res.items() if v != F.zero]


def eval_mv_series(F, terms, series_vals, M):
    acc = [F.zero] * M
    n_vars = len(series_vals)
    max_e = [0] * n_vars
    for _, exps in terms:
        for i, e in enumerate(exps):
            if e > max_e[i]:
                max_e[i] = e
    pows = []
    for i in range(n_vars):
        p_i = [[F.one] + [F.zero] * (M - 1)]
        for e in range(1, max_e[i] + 1):
            p_i.append(series_mul(F, p_i[-1], series_vals[i], trunc=M))
        pows.append(p_i)

    for coeff, exps in terms:
        if coeff == F.zero:
            continue
        term = [coeff] + [F.zero] * (M - 1)
        for i, e in enumerate(exps):
            if e > 0:
                term = series_mul(F, term, pows[i][e], trunc=M)
        for k in range(M):
            if term[k] != F.zero:
                acc[k] = F.add(acc[k], term[k])
    return acc


def shift_mv_poly(F, terms, xi, order):
    n = len(xi)
    out = {}
    for coeff, exps in terms:
        if coeff == F.zero:
            continue
        cur = {(0,) * n: coeff}
        for orig_i, e in enumerate(exps):
            if e == 0:
                continue
            new_i = order.index(orig_i)
            lin = {}
            if xi[orig_i] != F.zero:
                lin[(0,) * n] = xi[orig_i]
            unit = [0] * n
            unit[new_i] = 1
            lin[tuple(unit)] = F.one
            p_cur = {(0,) * n: F.one}
            for _ in range(e):
                p_cur = mul_mv_dicts(F, p_cur, lin)
            cur = mul_mv_dicts(F, cur, p_cur)
        for e, val in cur.items():
            nv = F.add(out.get(e, F.zero), val)
            if nv != F.zero:
                out[e] = nv
            elif e in out:
                del out[e]
    return [(v, k) for k, v in out.items() if v != F.zero]


def find_pivot_variable(F, polys, xi):
    n = len(xi)
    J = [[eval_mv_poly(F, mv_partial(F, polys[r], c), xi) for c in range(n)] for r in range(n)]
    assert all(eval_mv_poly(F, polys[r], xi) == F.zero for r in range(n)), "xi not common zero"
    assert mat_inv(F, J) is not None, "Jacobian not invertible at xi"
    for free_idx in range(n):
        sub = [[J[r][c] for c in range(n) if c != free_idx] for r in range(n - 1)]
        if mat_inv(F, sub) is not None:
            return free_idx
    raise AssertionError("No invertible (n-1)x(n-1) minor")


def hensel_lift_curve(F, shifted_f, n, M):
    zeros = [F.zero] * n
    A0 = [[eval_mv_poly(F, mv_partial(F, shifted_f[r], c), zeros) for c in range(n - 1)] for r in range(n - 1)]
    A0_inv = mat_inv(F, A0)
    assert A0_inv is not None

    Y = [[F.zero] * M for _ in range(n - 1)]
    T_series = [F.zero] * M
    if M > 1:
        T_series[1] = F.one
    for deg in range(1, M):
        prec = deg + 1
        vals = [y[:prec] for y in Y] + [T_series[:prec]]
        res_vecs = [eval_mv_series(F, shifted_f[r], vals, prec) for r in range(n - 1)]
        f_deg = [res_vecs[r][deg] for r in range(n - 1)]
        for c in range(n - 1):
            delta = F.zero
            for r in range(n - 1):
                delta = F.add(delta, F.mul(A0_inv[c][r], f_deg[r]))
            Y[c][deg] = F.sub(Y[c][deg], delta)
    return Y, T_series


def find_minimal_bivariate_poly(F, Z_series, Delta):
    M = len(Z_series)
    assert M >= Delta * Delta + 1
    Z_pows = [[F.one] + [F.zero] * (M - 1)]
    for b in range(1, Delta + 1):
        Z_pows.append(series_mul(F, Z_pows[-1], Z_series, trunc=M))

    monoms = []
    for d in range(Delta + 1):
        for b in range(d + 1):
            a = d - b
            monoms.append((a, b))

    basis_pivots = {}
    for (a, b) in monoms:
        vec = ([F.zero] * a + Z_pows[b][: M - a]) if a < M else [F.zero] * M
        combo = {(a, b): F.one}
        for r in range(M):
            if vec[r] == F.zero:
                continue
            if r in basis_pivots:
                p_vec, p_combo = basis_pivots[r]
                factor = vec[r]
                for k in range(r, M):
                    if p_vec[k] != F.zero:
                        vec[k] = F.sub(vec[k], F.mul(factor, p_vec[k]))
                for mk, mc in p_combo.items():
                    nv = F.sub(combo.get(mk, F.zero), F.mul(factor, mc))
                    if nv != F.zero:
                        combo[mk] = nv
                    elif mk in combo:
                        del combo[mk]
            else:
                inv_v = F.inv(vec[r])
                vec = [F.mul(x, inv_v) for x in vec]
                combo = {mk: F.mul(mc, inv_v) for mk, mc in combo.items() if mc != F.zero}
                basis_pivots[r] = (vec, combo)
                combo = None
                break
        if combo is not None:
            P = {mk: mc for mk, mc in combo.items() if mc != F.zero}
            assert P
            return P
    raise AssertionError("No bivariate relation of total degree <= Delta found")


def eval_bivariate(F, P, t, z):
    acc = F.zero
    for (a, b), c in P.items():
        acc = F.add(acc, F.mul(c, F.mul(F.pow(t, a), F.pow(z, b))))
    return acc


def univariate_in_z_at_t(F, P, t):
    deg_z = max(b for (_, b) in P.keys())
    coeffs = [F.zero] * (deg_z + 1)
    for (a, b), c in P.items():
        coeffs[b] = F.add(coeffs[b], F.mul(c, F.pow(t, a)))
    return poly1d_trim(F, coeffs)


def mv_total_degree(F, terms):
    return max((sum(exps) for c, exps in terms if c != F.zero), default=0)


def nullspace_basis(F, rows, n_cols):
    """Return an n_cols x n_free matrix B whose columns span ker(rows)."""
    r_cnt = len(rows)
    M = [[rows[r][c] for c in range(n_cols)] for r in range(r_cnt)]
    pivots = []
    cur_r = 0
    for col in range(n_cols):
        if cur_r >= r_cnt:
            break
        piv = None
        for r in range(cur_r, r_cnt):
            if M[r][col] != F.zero:
                piv = r
                break
        if piv is None:
            continue
        M[cur_r], M[piv] = M[piv], M[cur_r]
        inv_p = F.inv(M[cur_r][col])
        M[cur_r] = [F.mul(x, inv_p) for x in M[cur_r]]
        for r in range(r_cnt):
            if r != cur_r and M[r][col] != F.zero:
                fac = M[r][col]
                M[r] = [F.sub(M[r][c], F.mul(fac, M[cur_r][c])) for c in range(n_cols)]
        pivots.append(col)
        cur_r += 1
    free_cols = [c for c in range(n_cols) if c not in pivots]
    n_free = len(free_cols)
    B = [[F.zero] * n_free for _ in range(n_cols)]
    for j, fc in enumerate(free_cols):
        B[fc][j] = F.one
        for r_idx, pc in enumerate(pivots):
            B[pc][j] = F.neg(M[r_idx][fc])
    return B


def compose_affine_mv(F, terms, offset, B):
    """Substitute X_orig[i] = offset[i] + sum_j B[i][j] * X'_j once in n_free vars."""
    n_orig = len(offset)
    n_free = len(B[0]) if B else 0
    out = {}
    lin_forms = []
    for i in range(n_orig):
        d = {}
        if offset[i] != F.zero:
            d[(0,) * n_free] = offset[i]
        for j in range(n_free):
            if B[i][j] != F.zero:
                e = [0] * n_free
                e[j] = 1
                d[tuple(e)] = B[i][j]
        lin_forms.append(d)
    for coeff, exps in terms:
        if coeff == F.zero:
            continue
        cur = {(0,) * n_free: coeff}
        for i, e in enumerate(exps):
            for _ in range(e):
                cur = mul_mv_dicts(F, cur, lin_forms[i])
        for ex, val in cur.items():
            nv = F.add(out.get(ex, F.zero), val)
            if nv != F.zero:
                out[ex] = nv
            elif ex in out:
                del out[ex]
    return [(v, k) for k, v in out.items() if v != F.zero]


def solve_keep_all_but_one(F, polys, xi, Delta, deg_fn, seed=42):
    n_orig = len(xi)
    assert F.q > 9 * (Delta ** 5) and F.q > 9 * Delta * deg_fn

    J_orig = [[eval_mv_poly(F, mv_partial(F, polys[r], c), xi) for c in range(n_orig)] for r in range(n_orig)]
    assert all(eval_mv_poly(F, polys[r], xi) == F.zero for r in range(n_orig)), "xi not common zero"
    assert mat_inv(F, J_orig) is not None, "Jacobian not invertible at xi"

    lin_indices = [r for r in range(n_orig - 1) if mv_total_degree(F, polys[r]) == 1]
    nonlin_indices = [r for r in range(n_orig - 1) if mv_total_degree(F, polys[r]) >= 2]
    assert len(lin_indices) + len(nonlin_indices) == n_orig - 1

    if lin_indices:
        lin_rows = [J_orig[r] for r in lin_indices]
        B = nullspace_basis(F, lin_rows, n_orig)
        n = n_orig - len(lin_indices)
        assert len(B[0]) == n
        work_polys = [compose_affine_mv(F, polys[r], xi, B) for r in nonlin_indices]
        work_polys.append(compose_affine_mv(F, polys[-1], xi, B))
        work_xi = [F.zero] * n
    else:
        B = None
        n = n_orig
        work_polys = polys
        work_xi = xi

    def lift_back(y_sol):
        if B is None:
            return y_sol
        out_x = []
        for r in range(n_orig):
            acc = xi[r]
            for c in range(n):
                acc = F.add(acc, F.mul(B[r][c], y_sol[c]))
            out_x.append(acc)
        return out_x

    if n == 1:
        for t in F.distinct_elems(deg_fn + 1):
            if eval_mv_poly(F, work_polys[0], [t]) != F.zero:
                x = lift_back([t])
                assert (
                    all(eval_mv_poly(F, polys[r], x) == F.zero for r in range(n_orig - 1))
                    and eval_mv_poly(F, polys[-1], x) != F.zero
                )
                return x
        raise AssertionError("1D linear case failed!")

    free_idx = find_pivot_variable(F, work_polys, work_xi)
    order = [i for i in range(n) if i != free_idx] + [free_idx]
    shifted_all = [shift_mv_poly(F, p, work_xi, order) for p in work_polys]
    shifted_f = shifted_all[:-1]

    M = Delta * Delta + 1
    Y_series, _ = hensel_lift_curve(F, shifted_f, n, M)

    P_coord = [find_minimal_bivariate_poly(F, Y_series[i], Delta) for i in range(n - 1)]

    n_gammas = 3 * Delta * n + 1
    assert n_gammas <= F.q
    gammas = F.distinct_elems(n_gammas)
    P_moment = {}
    for i in range(1, n - 1):
        for g in gammas:
            L_series = [F.zero] * M
            g_pow = F.one
            for j in range(i + 1):
                for k in range(M):
                    if Y_series[j][k] != F.zero:
                        L_series[k] = F.add(L_series[k], F.mul(g_pow, Y_series[j][k]))
                g_pow = F.mul(g_pow, g)
            P_moment[(i, g)] = find_minimal_bivariate_poly(F, L_series, Delta)

    rng = random.Random(seed)
    if F.q <= 10 * Delta * deg_fn:
        t_iter = F.distinct_elems(F.q)
    else:
        # Random sampling hits valid t with prob >= 1 / (90 * Delta)
        t_iter = (F.rand_elem(rng) for _ in range(500 * Delta))

    for t in t_iter:
        S_prev = [()]
        for i in range(n - 1):
            poly_z = univariate_in_z_at_t(F, P_coord[i], t)
            assert len(poly_z) >= 1, f"P_coord[{i}](t, Z) identically zero!"
            z_cands = cantor_zassenhaus_roots(F, poly_z, rng)
            if not z_cands:
                S_prev = []
                break
            if i == 0:
                S_prev = [(z,) for z in z_cands]
            else:
                S_next = []
                for prefix in S_prev:
                    for z in z_cands:
                        tup = prefix + (z,)
                        ok = True
                        for g in gammas:
                            val = F.zero
                            g_pow = F.one
                            for v in tup:
                                val = F.add(val, F.mul(g_pow, v))
                                g_pow = F.mul(g_pow, g)
                            if eval_bivariate(F, P_moment[(i, g)], t, val) != F.zero:
                                ok = False
                                break
                        if ok:
                            S_next.append(tup)
                S_prev = S_next
                if not S_prev:
                    break
            assert len(S_prev) <= 2 * Delta

        for tup in S_prev:
            y_vec = list(tup) + [t]
            y_sol = [F.zero] * n
            for new_pos, orig_pos in enumerate(order):
                y_sol[orig_pos] = F.add(work_xi[orig_pos], y_vec[new_pos])
            x = lift_back(y_sol)
            if (
                all(eval_mv_poly(F, polys[r], x) == F.zero for r in range(n_orig - 1))
                and eval_mv_poly(F, polys[n_orig - 1], x) != F.zero
            ):
                return x
    raise AssertionError("No valid solution found!")


def verify_suite():
    # 1. Elliptic curve Y^2 = X^3 + 5X over F_2203 (n=2, Delta=3)
    F1 = GF(2203)
    f1 = [(1, (0, 2)), (2202, (3, 0)), (2198, (1, 0))]
    f2 = [(1, (0, 1))]
    x1 = solve_keep_all_but_one(F1, [f1, f2], [0, 0], Delta=3, deg_fn=1)
    assert eval_mv_poly(F1, f1, x1) == 0 and eval_mv_poly(F1, f2, x1) != 0

    # 2. Twisted 3-variable nonlinear system WITH spurious 2D component (X_2 - 1 = 0)
    # Use truly curved base b1 = X_0 + X_1 - X_2 + X_0^2, b2 = X_0 - 2*X_1 + X_2 + X_1^2
    # multiplied by (X_2 - 1) so the ENTIRE 2D plane X_2 = 1 satisfies f1 = f2 = f3 = 0,
    # while the local curve C through (0,0,0) is nonlinear (degree >= 2) and non-axis!
    F2b = GF(531457)
    p2b = [(1, (0, 0, 1)), (F2b.neg(1), (0, 0, 0))]
    f2b_1 = mul_mv_terms(
        F2b, p2b, [(1, (1, 0, 0)), (1, (0, 1, 0)), (F2b.neg(1), (0, 0, 1)), (1, (2, 0, 0))]
    )
    f2b_2 = mul_mv_terms(
        F2b, p2b, [(1, (1, 0, 0)), (F2b.neg(2), (0, 1, 0)), (1, (0, 0, 1)), (1, (0, 2, 0))]
    )
    f2b_3 = mul_mv_terms(F2b, p2b, [(1, (1, 0, 0)), (1, (0, 1, 0)), (1, (0, 0, 1))])
    x2 = solve_keep_all_but_one(F2b, [f2b_1, f2b_2, f2b_3], [0, 0, 0], Delta=9, deg_fn=2)
    assert (
        eval_mv_poly(F2b, f2b_1, x2) == 0
        and eval_mv_poly(F2b, f2b_2, x2) == 0
        and eval_mv_poly(F2b, f2b_3, x2) != 0
    )
    assert x2[2] != 1 and (x2[0] != 0 or x2[1] != 0)  # escaped 2D plane X_2=1 on curved branch!

    # 3. Direct arXiv:2611.26273 SVP completion (F_307, L=2, n=3, Delta=2)
    F3 = GF(307)
    y0, y1, xv = 10, 25, 42
    h1 = [(1, (1, 0, 0)), (1, (0, 1, 0)), (1, (0, 0, 1)), (F3.neg(y0 + y1), (0, 0, 0))]
    h2 = [
        (1, (2, 0, 0)),
        (1, (0, 2, 0)),
        (1, (0, 0, 2)),
        (2 * xv, (0, 0, 1)),
        (F3.neg(y0 * y0 + y1 * y1), (0, 0, 0)),
    ]
    h3 = [(1, (0, 0, 1))]
    h3 = mul_mv_terms(F3, h3, [(1, (1, 0, 0)), (F3.neg(1), (0, 1, 0))])
    h3 = mul_mv_terms(F3, h3, [(1, (1, 0, 0)), (F3.neg(xv), (0, 0, 0))])
    h3 = mul_mv_terms(F3, h3, [(1, (0, 1, 0)), (F3.neg(xv), (0, 0, 0))])
    x3 = solve_keep_all_but_one(F3, [h1, h2, h3], [y0, y1, 0], Delta=2, deg_fn=4)
    assert eval_mv_poly(F3, h1, x3) == 0 and eval_mv_poly(F3, h2, x3) == 0 and eval_mv_poly(F3, h3, x3) != 0

    # 4. Direct arXiv:2611.26273 MDP completion over GF(2^12) (char p=2, Q=4096 > 9*3^5=2187)
    # Irreducible primitive polynomial over GF(2): u^12 + u^6 + u^4 + u + 1
    mod2_12 = (1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1)
    F4 = GF(2, mod2_12)
    alpha = F4.elem((0, 1))  # generator u
    y0_4 = F4.pow(alpha, 1)
    y1_4 = F4.pow(alpha, 5)
    x0_4 = F4.pow(alpha, 10)
    # J = {1, 3} (j not divisible by p=2, mdp.tex eq:bch-completion-equations):
    # m1 = (Z0 - y0) + (Z1 - y1) - ((x0 + Y) - x0) = Z0 + Z1 + Y + (y0 + y1) in char 2
    m1 = [
        (F4.one, (1, 0, 0)),
        (F4.one, (0, 1, 0)),
        (F4.one, (0, 0, 1)),
        (F4.add(y0_4, y1_4), (0, 0, 0)),
    ]
    # m2 = (Z0^3 + y0^3) + (Z1^3 + y1^3) + ((x0+Y)^3 + x0^3)
    # Note (x0 + Y)^3 + x0^3 = x0^2*Y + x0*Y^2 + Y^3 in char 2!
    c_y0_3 = F4.pow(y0_4, 3)
    c_y1_3 = F4.pow(y1_4, 3)
    m2 = [
        (F4.one, (3, 0, 0)),
        (F4.one, (0, 3, 0)),
        (F4.one, (0, 0, 3)),
        (x0_4, (0, 0, 2)),
        (F4.pow(x0_4, 2), (0, 0, 1)),
        (F4.add(c_y0_3, c_y1_3), (0, 0, 0)),
    ]
    # g = Y * (Z0 - Z1) * (Z0 - x0) * (Z1 - x0)
    m3 = [(F4.one, (0, 0, 1))]
    m3 = mul_mv_terms(F4, m3, [(F4.one, (1, 0, 0)), (F4.one, (0, 1, 0))])
    m3 = mul_mv_terms(F4, m3, [(F4.one, (1, 0, 0)), (x0_4, (0, 0, 0))])
    m3 = mul_mv_terms(F4, m3, [(F4.one, (0, 1, 0)), (x0_4, (0, 0, 0))])
    x4 = solve_keep_all_but_one(F4, [m1, m2, m3], [y0_4, y1_4, F4.zero], Delta=3, deg_fn=4)
    assert eval_mv_poly(F4, m1, x4) == F4.zero and eval_mv_poly(F4, m2, x4) == F4.zero and eval_mv_poly(F4, m3, x4) != F4.zero

    # 5. 4-variable SVP completion (n=4, L=3, Delta=3!=6, q=70001 > 9*6^5=69984)
    F5 = GF(70001)
    y_vals = [7, 19, 31]
    xv5 = 53
    # j = 1, 2, 3: sum(Z_l^j - y_l^j) + (xv5 + Y)^j - xv5^j = 0
    s1 = [
        (1, (1, 0, 0, 0)),
        (1, (0, 1, 0, 0)),
        (1, (0, 0, 1, 0)),
        (1, (0, 0, 0, 1)),
        (F5.neg(sum(y_vals)), (0, 0, 0, 0)),
    ]
    s2 = [
        (1, (2, 0, 0, 0)),
        (1, (0, 2, 0, 0)),
        (1, (0, 0, 2, 0)),
        (1, (0, 0, 0, 2)),
        ((2 * xv5) % 70001, (0, 0, 0, 1)),
        (F5.neg(sum(v * v for v in y_vals)), (0, 0, 0, 0)),
    ]
    s3 = [
        (1, (3, 0, 0, 0)),
        (1, (0, 3, 0, 0)),
        (1, (0, 0, 3, 0)),
        (1, (0, 0, 0, 3)),
        ((3 * xv5) % 70001, (0, 0, 0, 2)),
        ((3 * xv5 * xv5) % 70001, (0, 0, 0, 1)),
        (F5.neg(sum(v * v * v for v in y_vals)), (0, 0, 0, 0)),
    ]
    # g = Y * prod_{l<l'} (Z_l - Z_{l'}) * prod_l (Z_l - xv5)
    s4 = [(1, (0, 0, 0, 1))]
    for a, b in ((0, 1), (0, 2), (1, 2)):
        ea = [0, 0, 0, 0]
        ea[a] = 1
        eb = [0, 0, 0, 0]
        eb[b] = 1
        s4 = mul_mv_terms(F5, s4, [(1, tuple(ea)), (F5.neg(1), tuple(eb))])
    for a in (0, 1, 2):
        ea = [0, 0, 0, 0]
        ea[a] = 1
        s4 = mul_mv_terms(F5, s4, [(1, tuple(ea)), (F5.neg(xv5), (0, 0, 0, 0))])
    x5 = solve_keep_all_but_one(F5, [s1, s2, s3, s4], y_vals + [0], Delta=6, deg_fn=7)
    assert (
        eval_mv_poly(F5, s1, x5) == 0
        and eval_mv_poly(F5, s2, x5) == 0
        and eval_mv_poly(F5, s3, x5) == 0
        and eval_mv_poly(F5, s4, x5) != 0
    )

    # 6. Large prime Q = 1000003 (n=3, Delta=4): fast via Cantor-Zassenhaus + sampling!
    F6 = GF(1000003)
    p6_1 = [(1, (2, 0, 0)), (F6.neg(2), (1, 0, 0)), (1, (0, 0, 0)), (1, (0, 1, 0)), (F6.neg(1), (0, 0, 1))]
    p6_2 = [(1, (1, 0, 1)), (1, (0, 2, 0)), (F6.neg(2), (0, 1, 0))]
    p6_3 = [(1, (0, 1, 0)), (F6.neg(2), (0, 0, 1)), (1, (1, 0, 1))]
    x6 = solve_keep_all_but_one(F6, [p6_1, p6_2, p6_3], [1, 1, 1], Delta=4, deg_fn=2)
    assert eval_mv_poly(F6, p6_1, x6) == 0 and eval_mv_poly(F6, p6_2, x6) == 0 and eval_mv_poly(F6, p6_3, x6) != 0

    # 7. Partial Step 1 single-pass linear elimination (n_orig=3 -> n'=2) over F_2203
    F7 = GF(2203)
    # f1 = X_0 + 2*X_1 - 3*X_2 (deg 1), f2 = X_1^2 - X_2^3 - 5*X_2 + X_0 (deg 3), f3 = X_1 (deg 1)
    p7_1 = [(1, (1, 0, 0)), (2, (0, 1, 0)), (F7.neg(3), (0, 0, 1))]
    p7_2 = [(1, (0, 2, 0)), (F7.neg(1), (0, 0, 3)), (F7.neg(5), (0, 0, 1)), (1, (1, 0, 0))]
    p7_3 = [(1, (0, 1, 0))]
    x7 = solve_keep_all_but_one(F7, [p7_1, p7_2, p7_3], [0, 0, 0], Delta=3, deg_fn=1)
    assert eval_mv_poly(F7, p7_1, x7) == 0 and eval_mv_poly(F7, p7_2, x7) == 0 and eval_mv_poly(F7, p7_3, x7) != 0

    # 8. Finite-T pole cancellation at infinity (T=1) over F_70001:
    # f1 = Y_1 - T*Y_1 - T^2 = 0 (Y_1 = T^2/(1-T) has pole at T=1),
    # f2 = Y_2 - Y_1 - T*(Y_1 - Y_2)^2 - T = 0 (Y_2 has pole at T=1 while Y_1 - Y_2 stays finite),
    # f3 = Y_1 + Y_2 + T (invertible J at (0,0,0), Delta = 2*3 = 6, q = 70001 > 9*6^5)
    F8 = GF(70001)
    q8_1 = [(1, (1, 0, 0)), (F8.neg(1), (1, 0, 1)), (F8.neg(1), (0, 0, 2))]
    # (Y_1 - Y_2)^2 = Y_1^2 - 2*Y_1*Y_2 + Y_2^2
    q8_2 = [
        (1, (0, 1, 0)),
        (F8.neg(1), (1, 0, 0)),
        (F8.neg(1), (2, 0, 1)),
        (2, (1, 1, 1)),
        (F8.neg(1), (0, 2, 1)),
        (F8.neg(1), (0, 0, 1)),
    ]
    q8_3 = [(1, (1, 0, 0)), (1, (0, 1, 0)), (1, (0, 0, 1))]
    x8 = solve_keep_all_but_one(F8, [q8_1, q8_2, q8_3], [0, 0, 0], Delta=6, deg_fn=1)
    assert eval_mv_poly(F8, q8_1, x8) == 0 and eval_mv_poly(F8, q8_2, x8) == 0 and eval_mv_poly(F8, q8_3, x8) != 0

    print(
        f"PASS: 8 finite-field implicit-function suites verified: "
        f"EC(F_2203)={x1}, CurvedSpurious2D(F_531457)={x2}, SVP-L2(F_307)={x3}, "
        f"MDP-L2(GF(2^12)) solved, SVP-L3-4var(F_70001)={x5}, LargePrime(F_1000003)={x6}, "
        f"PartialLinear(F_2203)={x7}, PoleCancel(F_70001)={x8}."
    )


if __name__ == "__main__":
    ast_audit(Path(__file__))
    verify_suite()
