#!/usr/bin/env python3
"""Independent zero-float verifier for targets/hirahara-2611.26273-keep-all-but-one."""

import random


class PrimeField:
    def __init__(self, p):
        self.p = p
        self.Q = p
        self.zero = 0
        self.one = 1

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def neg(self, a):
        return (-a) % self.p

    def inv(self, a):
        assert a % self.p != 0
        return pow(a, self.p - 2, self.p)

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    def elem_from_int(self, k):
        return k % self.p

    def all_elems(self):
        return list(range(self.p))


class GF2Ext:
    """Binary extension field GF(2^e) represented as ints < 2^e."""

    def __init__(self, e, irred_poly):
        self.e = e
        self.Q = 1 << e
        self.irred = irred_poly
        self.zero = 0
        self.one = 1

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def neg(self, a):
        return a

    def mul(self, a, b):
        res = 0
        while b:
            if b & 1:
                res ^= a
            b >>= 1
            a <<= 1
            if (a >> self.e) & 1:
                a ^= self.irred
        return res

    def inv(self, a):
        assert a != 0
        # Extended Euclidean algorithm over GF(2)[x]
        u, v = a, self.irred
        g1, g2 = 1, 0
        while u != 1:
            du = u.bit_length() - 1
            dv = v.bit_length() - 1
            j = du - dv
            if j < 0:
                u, v = v, u
                g1, g2 = g2, g1
                j = -j
            u ^= (v << j)
            g1 ^= (g2 << j)
        return g1

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    def elem_from_int(self, k):
        assert 0 <= k < self.Q
        return k


def mat_inv(F, mat):
    """Gaussian elimination matrix inverse over field F."""
    m = len(mat)
    aug = [row[:] + [F.one if i == j else F.zero for j in range(m)] for i, row in enumerate(mat)]
    for col in range(m):
        piv = None
        for r in range(col, m):
            if aug[r][col] != F.zero:
                piv = r
                break
        if piv is None:
            return None
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = F.inv(aug[col][col])
        aug[col] = [F.mul(v, inv_p) for v in aug[col]]
        for r in range(m):
            if r != col and aug[r][col] != F.zero:
                fac = aug[r][col]
                aug[r] = [F.sub(aug[r][c], F.mul(fac, aug[col][c])) for c in range(2 * m)]
    return [row[m:] for row in aug]


# Multivariate sparse polynomial: list of (coeff, (e_0, ..., e_{n-1}))
def eval_poly(F, poly, pt):
    res = F.zero
    for coeff, exps in poly:
        term = coeff
        for xi, ei in zip(pt, exps):
            if ei:
                p = F.one
                base = xi
                k = ei
                while k:
                    if k & 1:
                        p = F.mul(p, base)
                    base = F.mul(base, base)
                    k >>= 1
                term = F.mul(term, p)
        res = F.add(res, term)
    return res


def poly_partial_deriv(F, poly, var_idx):
    out = []
    for coeff, exps in poly:
        ei = exps[var_idx]
        if ei >= 1:
            c_new = F.mul(coeff, F.elem_from_int(ei % F.p if hasattr(F, "p") else (ei & 1)))
            if c_new != F.zero:
                new_e = list(exps)
                new_e[var_idx] = ei - 1
                out.append((c_new, tuple(new_e)))
    return out


def shift_poly(F, poly, xi_pt):
    """Return g(Y) = f(Y + xi_pt) as sparse polynomial."""
    n = len(xi_pt)
    # Accumulate in dict exps -> coeff
    acc = {}

    def add_term(exps, coeff):
        if coeff == F.zero:
            return
        cur = acc.get(exps, F.zero)
        nxt = F.add(cur, coeff)
        if nxt == F.zero:
            acc.pop(exps, None)
        else:
            acc[exps] = nxt

    def poly_mul(p1, p2):
        res = {}
        for e1, c1 in p1.items():
            for e2, c2 in p2.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                c = F.mul(c1, c2)
                nxt = F.add(res.get(e, F.zero), c)
                if nxt == F.zero:
                    res.pop(e, None)
                else:
                    res[e] = nxt
        return res

    for coeff, exps in poly:
        cur = {tuple([0] * n): coeff}
        for idx, ei in enumerate(exps):
            if ei == 0:
                continue
            lin = {}
            e_var = [0] * n
            e_var[idx] = 1
            lin[tuple(e_var)] = F.one
            if xi_pt[idx] != F.zero:
                lin[tuple([0] * n)] = xi_pt[idx]
            for _ in range(ei):
                cur = poly_mul(cur, lin)
        for e, c in cur.items():
            add_term(e, c)
    return [(c, e) for e, c in acc.items()]


def permute_poly_vars(poly, perm):
    """perm[new_i] = old_i."""
    out = []
    for c, exps in poly:
        out.append((c, tuple(exps[old_i] for old_i in perm)))
    return out


def poly_total_deg(poly):
    return max((sum(e) for _, e in poly), default=0)


# Truncated power series in K[T]/(T^M) represented as length-M list
def ps_add(F, a, b):
    return [F.add(x, y) for x, y in zip(a, b)]


def ps_mul(F, a, b, M):
    res = [F.zero] * M
    for i, ai in enumerate(a):
        if ai == F.zero:
            continue
        for j in range(M - i):
            bj = b[j]
            if bj != F.zero:
                res[i + j] = F.add(res[i + j], F.mul(ai, bj))
    return res


def eval_poly_series(F, poly, series_args, M):
    """Evaluate sparse polynomial in K[T]/(T^M) at tuple of power series."""
    res = [F.zero] * M
    one_ps = [F.one] + [F.zero] * (M - 1)
    for coeff, exps in poly:
        term = [coeff] + [F.zero] * (M - 1)
        for s_arg, ei in zip(series_args, exps):
            if ei:
                p = one_ps
                base = s_arg
                k = ei
                while k:
                    if k & 1:
                        p = ps_mul(F, p, base, M)
                    base = ps_mul(F, base, base, M)
                    k >>= 1
                term = ps_mul(F, term, p, M)
        res = ps_add(F, res, term)
    return res


def find_minimal_bivariate_poly(F, ell_series, Delta, M):
    """
    Step 3 incremental Gaussian elimination in increasing total degree (a + b <= Delta)
    to find irreducible P_ell(T, Z) from T^a * ell(T)^b mod T^M.
    """
    monomials = []
    for tot in range(Delta + 1):
        for a in range(tot, -1, -1):
            b = tot - a
            monomials.append((a, b))

    one_ps = [F.one] + [F.zero] * (M - 1)
    ell_pows = [one_ps]
    for _ in range(Delta):
        ell_pows.append(ps_mul(F, ell_pows[-1], ell_series, M))

    # Incremental row reduction with basis tracking
    basis = {}  # pivot_col -> (reduced_row, combo_dict {mono_idx: coeff})
    for m_idx, (a, b) in enumerate(monomials):
        base_ps = ell_pows[b]
        # Multiply by T^a mod T^M
        row = ([F.zero] * a + base_ps[: M - a]) if a < M else [F.zero] * M
        combo = {m_idx: F.one}

        for col in range(M):
            if row[col] != F.zero:
                if col in basis:
                    brow, bcombo = basis[col]
                    fac = row[col]  # brow[col] == 1
                    for c_idx in range(col, M):
                        if brow[c_idx] != F.zero:
                            row[c_idx] = F.sub(row[c_idx], F.mul(fac, brow[c_idx]))
                    for k_idx, kc in bcombo.items():
                        prev = combo.get(k_idx, F.zero)
                        nxt = F.sub(prev, F.mul(fac, kc))
                        if nxt == F.zero:
                            combo.pop(k_idx, None)
                        else:
                            combo[k_idx] = nxt
                else:
                    inv_piv = F.inv(row[col])
                    row = [F.mul(v, inv_piv) for v in row]
                    combo = {k_idx: F.mul(kc, inv_piv) for k_idx, kc in combo.items()}
                    basis[col] = (row, combo)
                    break
        else:
            # First linear dependency -> P_ell(T, Z)
            terms = {}
            for k_idx, kc in combo.items():
                terms[monomials[k_idx]] = kc
            return terms
    raise AssertionError("No minimal bivariate relation found up to degree Delta")


# Univariate polynomials over F represented as coeff list [c0, c1, ..., cd]
def upoly_trim(F, p):
    p = list(p)
    while p and p[-1] == F.zero:
        p.pop()
    return p


def upoly_eval(F, p, x):
    res = F.zero
    for c in reversed(p):
        res = F.add(F.mul(res, x), c)
    return res


def upoly_mul(F, a, b):
    if not a or not b:
        return []
    res = [F.zero] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == F.zero:
            continue
        for j, bj in enumerate(b):
            res[i + j] = F.add(res[i + j], F.mul(ai, bj))
    return upoly_trim(F, res)


def upoly_divmod(F, a, b):
    a = upoly_trim(F, a)
    b = upoly_trim(F, b)
    assert b
    if len(a) < len(b):
        return [], a
    inv_lead = F.inv(b[-1])
    rem = list(a)
    q = [F.zero] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        coef = F.mul(rem[i + len(b) - 1], inv_lead)
        q[i] = coef
        if coef != F.zero:
            for j, bj in enumerate(b):
                rem[i + j] = F.sub(rem[i + j], F.mul(coef, bj))
    return upoly_trim(F, q), upoly_trim(F, rem)


def upoly_gcd(F, a, b):
    a = upoly_trim(F, a)
    b = upoly_trim(F, b)
    while b:
        _, r = upoly_divmod(F, a, b)
        a, b = b, r
    if a:
        inv_l = F.inv(a[-1])
        a = [F.mul(c, inv_l) for c in a]
    return a


def upoly_powmod(F, base, exp, mod):
    res = [F.one]
    b = upoly_divmod(F, base, mod)[1]
    while exp:
        if exp & 1:
            res = upoly_divmod(F, upoly_mul(F, res, b), mod)[1]
        b = upoly_divmod(F, upoly_mul(F, b, b), mod)[1]
        exp >>= 1
    return res


def find_k_roots(F, poly, rng):
    """Exact Las Vegas Cantor-Zassenhaus root finder over arbitrary F_Q (including char 2)."""
    poly = upoly_trim(F, poly)
    assert poly, "Zero polynomial passed to find_k_roots"
    roots = []
    # Check 0 first
    if poly[0] == F.zero:
        roots.append(F.zero)
        while poly and poly[0] == F.zero:
            poly = poly[1:]
    if len(poly) <= 1:
        return roots

    # Compute g(Z) = gcd(poly(Z), Z^Q - Z)
    z_poly = [F.zero, F.one]
    zQ = upoly_powmod(F, z_poly, F.Q, poly)
    # Subtract Z
    if len(zQ) < 2:
        zQ = zQ + [F.zero] * (2 - len(zQ))
    zQ[1] = F.sub(zQ[1], F.one)
    g = upoly_gcd(F, poly, zQ)

    def split(h):
        d = len(h) - 1
        if d <= 0:
            return
        if d == 1:
            roots.append(F.div(F.neg(h[0]), h[1]))
            return
        while True:
            a = F.elem_from_int(rng.randrange(F.Q))
            lin = [a, F.one]
            if F.Q % 2 == 1:
                # Odd characteristic: gcd(h, (Z + a)^{(Q-1)//2} - 1)
                pw = upoly_powmod(F, lin, (F.Q - 1) // 2, h)
                pw[0] = F.sub(pw[0], F.one) if pw else F.neg(F.one)
                s = upoly_gcd(F, h, pw)
            else:
                # Characteristic 2 (Q = 2^e): trace map Tr(Z + a) = sum_{j=0}^{e-1} (Z + a)^{2^j}
                tr = []
                cur = lin
                for _ in range(F.e):
                    # add cur to tr
                    m_len = max(len(tr), len(cur))
                    nxt_tr = []
                    for idx in range(m_len):
                        c1 = tr[idx] if idx < len(tr) else F.zero
                        c2 = cur[idx] if idx < len(cur) else F.zero
                        nxt_tr.append(F.add(c1, c2))
                    tr = upoly_trim(F, nxt_tr)
                    cur = upoly_divmod(F, upoly_mul(F, cur, cur), h)[1]
                s = upoly_gcd(F, h, tr)
            if 1 <= len(s) - 1 < d:
                q, _ = upoly_divmod(F, h, s)
                split(s)
                split(q)
                return

    split(g)
    return roots


def eval_bivariate_at_t(F, biv_terms, t_val):
    deg_z = max((b for (_, b) in biv_terms), default=0)
    coeffs = [F.zero] * (deg_z + 1)
    for (a, b), c in biv_terms.items():
        # t_val^a
        ta = F.one
        base = t_val
        k = a
        while k:
            if k & 1:
                ta = F.mul(ta, base)
            base = F.mul(base, base)
            k >>= 1
        coeffs[b] = F.add(coeffs[b], F.mul(c, ta))
    return upoly_trim(F, coeffs)


def eval_bivariate_pt(F, biv_terms, t_val, z_val):
    up = eval_bivariate_at_t(F, biv_terms, t_val)
    return upoly_eval(F, up, z_val)


def solve_instance(F, polys, xi, seed=1):
    """Independent full implementation of Steps 1-5 of PROOF.md."""
    n = len(polys)
    assert n >= 2
    for f in polys:
        assert eval_poly(F, f, xi) == F.zero

    Delta = 1
    for i in range(n - 1):
        Delta *= poly_total_deg(polys[i])
    deg_fn = poly_total_deg(polys[-1])
    assert F.Q > 9 * (Delta ** 5) and F.Q > 9 * Delta * deg_fn

    # Step 1: Jacobian at xi
    J = []
    for fi in polys:
        row = [eval_poly(F, poly_partial_deriv(F, fi, j), xi) for j in range(n)]
        J.append(row)
    assert mat_inv(F, J) is not None, "Jacobian not invertible at xi"

    # Find column free_idx whose deletion leaves invertible (n-1)x(n-1) minor A0
    free_idx = None
    A0_inv = None
    for col in range(n):
        cols_keep = [c for c in range(n) if c != col]
        sub = [[J[r][c] for c in cols_keep] for r in range(n - 1)]
        inv_sub = mat_inv(F, sub)
        if inv_sub is not None:
            free_idx = col
            A0_inv = inv_sub
            break
    assert free_idx is not None

    # Reorder so free_idx is last, and shift Y = X - xi
    perm = [c for c in range(n) if c != free_idx] + [free_idx]
    inv_perm = [0] * n
    for new_i, old_i in enumerate(perm):
        inv_perm[old_i] = new_i

    shifted_polys = [permute_poly_vars(shift_poly(F, f, xi), perm) for f in polys]
    for sf in shifted_polys:
        assert eval_poly(F, sf, [F.zero] * n) == F.zero

    # Step 2: Char-free Hensel lifting to M = Delta^2 + 1
    M = Delta * Delta + 1
    Y_series = [[F.zero] * M for _ in range(n - 1)]
    T_series = [F.zero, F.one] + [F.zero] * (M - 2)
    for d in range(1, M):
        args = Y_series + [T_series]
        coeffs_d = []
        for fi in shifted_polys[:-1]:
            val_ps = eval_poly_series(F, fi, args, M)
            assert all(val_ps[k] == F.zero for k in range(d))
            coeffs_d.append(val_ps[d])
        for r in range(n - 1):
            delta_r = F.zero
            for c in range(n - 1):
                delta_r = F.add(delta_r, F.mul(A0_inv[r][c], coeffs_d[c]))
            Y_series[r][d] = F.neg(delta_r)

    for fi in shifted_polys[:-1]:
        check_ps = eval_poly_series(F, fi, Y_series + [T_series], M)
        assert all(v == F.zero for v in check_ps), "Hensel lift residual != 0 mod T^M"

    # Step 3 & Step 4: Minimal bivariate models + moment curve
    Gamma = [F.elem_from_int(g) for g in range(3 * Delta * n + 1)]
    assert len(Gamma) < F.Q

    P_coord = [find_minimal_bivariate_poly(F, Y_series[i], Delta, M) for i in range(n - 1)]
    P_mom = {}
    for i in range(1, n - 1):
        for g in Gamma:
            # L_{i, g} = sum_{j=0..i} g^j * Y_j
            ell_ps = [F.zero] * M
            g_pow = F.one
            for j in range(i + 1):
                for idx in range(M):
                    ell_ps[idx] = F.add(ell_ps[idx], F.mul(g_pow, Y_series[j][idx]))
                g_pow = F.mul(g_pow, g)
            P_mom[(i, g)] = find_minimal_bivariate_poly(F, ell_ps, Delta, M)

    # Step 5: Pick t in K (random or deterministic small search)
    rng = random.Random(seed)
    for trial in range(100 * Delta + 50):
        t = F.elem_from_int(rng.randrange(F.Q))
        # Reconstruct fiber S_{n-1} at t
        p0_u = eval_bivariate_at_t(F, P_coord[0], t)
        assert p0_u, "P_0(t, Z) identically zero!"
        S = [(z,) for z in find_k_roots(F, p0_u, rng)]
        assert len(S) <= 2 * Delta
        for i in range(1, n - 1):
            pi_u = eval_bivariate_at_t(F, P_coord[i], t)
            assert pi_u, f"P_{i}(t, Z) identically zero!"
            cand_z = find_k_roots(F, pi_u, rng)
            new_S = []
            for tup in S:
                for z in cand_z:
                    full = tup + (z,)
                    ok = True
                    for g in Gamma:
                        val_L = F.zero
                        g_pow = F.one
                        for j in range(i + 1):
                            val_L = F.add(val_L, F.mul(g_pow, full[j]))
                            g_pow = F.mul(g_pow, g)
                        if eval_bivariate_pt(F, P_mom[(i, g)], t, val_L) != F.zero:
                            ok = False
                            break
                    if ok:
                        new_S.append(full)
            S = new_S
            assert len(S) <= 2 * Delta

        for tup in S:
            y_pt = list(tup) + [t]
            if eval_poly(F, shifted_polys[-1], y_pt) != F.zero:
                assert all(eval_poly(F, sf, y_pt) == F.zero for sf in shifted_polys[:-1])
                # Map back to original coordinates X = Y_permuted + xi
                x_pt = [F.add(y_pt[inv_perm[k]], xi[k]) for k in range(n)]
                assert all(eval_poly(F, f, x_pt) == F.zero for f in polys[:-1])
                assert eval_poly(F, polys[-1], x_pt) != F.zero
                return x_pt
    raise AssertionError("Failed to find witness within trial bound")


def verify_post_audit_guards_and_step1():
    """Verify TARGET.md/PROOF.md post-audit fixes, Step 1 partial linear elimination, and finite-T pole cancellation."""
    import os, pathlib
    base = "targets/hirahara-2611.26273-keep-all-but-one"
    t_txt = pathlib.Path(os.path.join(base, "TARGET.md")).read_text()
    p_txt = pathlib.Path(os.path.join(base, "PROOF.md")).read_text()
    assert "Section 2.5" in t_txt and "Lemma 2.19" in t_txt
    assert "Section 2.1" not in t_txt and "Lemma 2.5" not in t_txt
    assert "Fact 2.17" in p_txt and "Lemma 2.16" in p_txt and "Fact 2.15" in p_txt
    assert "m^{2+o(1)}" in p_txt and "O(M^3 S' + (n')^2 M)" in p_txt
    assert "p \\equiv 1 \\pmod 4" in p_txt
    assert "S_1 = B_1(t) \\cap K" in p_txt

    # 1. Partial Step 1 single-pass linear elimination (n_orig=3 -> n'=2) over F_10007:
    # Linear equation f1: X0 - 2*X1 + X2 - 1 = 0 => X0 = 1 + 2*X1 - X2 around xi = (2, 1, 1)
    # Non-linear f2: X0^2 + X1^2 - X2 - 4 = 0 (at (2,1,1): 4 + 1 - 1 - 4 = 0)
    # f3: X2 - 1 = 0 (at (2,1,1): 0)
    # Jacobian at (2,1,1): [[1, -2, 1], [4, 2, -1], [0, 0, 1]]; det = 1*(2 + 8) = 10 != 0.
    # Parametrization X = xi + B * X' with X' = (U, V) = (X1 - 1, X2 - 1), X0 - 2 = 2U - V:
    # B = [[2, -1], [1, 0], [0, 1]], xi = [2, 1, 1]
    # Restricted f2_tilde(U, V) = (2 + 2U - V)^2 + (1 + U)^2 - (1 + V) - 4
    #                          = 5U^2 - 4UV + V^2 + 10U - 5V  (deg 2, Delta = 2)
    # Restricted f3_tilde(U, V) = V (deg 1)
    Fp = PrimeField(10007)
    f1 = [(1, (1, 0, 0)), (10005, (0, 1, 0)), (1, (0, 0, 1)), (10006, (0, 0, 0))]
    f2 = [(1, (2, 0, 0)), (1, (0, 2, 0)), (10006, (0, 0, 1)), (10003, (0, 0, 0))]
    f3 = [(1, (0, 0, 1)), (10006, (0, 0, 0))]
    xi3 = [2, 1, 1]
    assert all(eval_poly(Fp, f, xi3) == 0 for f in (f1, f2, f3))
    f2_t = [(5, (2, 0)), (10003, (1, 1)), (1, (0, 2)), (10, (1, 0)), (10002, (0, 1))]
    f3_t = [(1, (0, 1))]
    uv_sol = solve_instance(Fp, [f2_t, f3_t], [0, 0], seed=17)
    U, V = uv_sol
    x_sol = [
        Fp.add(2, Fp.sub(Fp.mul(2, U), V)),
        Fp.add(1, U),
        Fp.add(1, V),
    ]
    assert eval_poly(Fp, f1, x_sol) == 0 and eval_poly(Fp, f2, x_sol) == 0 and eval_poly(Fp, f3, x_sol) != 0

    # 2. Curve with finite-T pole cancellation at infinity (T = 1):
    # (1 - T)*Y1 - T = 0, Y2 - Y1 - T^2 = 0, f3 = T around xi = (0, 0, 0) over F_10007 (Delta = 4)
    p_c1 = [(1, (1, 0, 0)), (10006, (1, 0, 1)), (10006, (0, 0, 1))]
    p_c2 = [(1, (0, 1, 0)), (10006, (1, 0, 0)), (10006, (0, 0, 2))]
    p_c3 = [(1, (0, 0, 1))]
    sol_pole = solve_instance(Fp, [p_c1, p_c2, p_c3], [0, 0, 0], seed=29)
    assert eval_poly(Fp, p_c1, sol_pole) == 0 and eval_poly(Fp, p_c2, sol_pole) == 0 and eval_poly(Fp, p_c3, sol_pole) != 0
    # Also directly check Step 3 polynomial P_{2, -1} has Z + T^2 = 0 (vanishing at (T=1, Z=-1) from pole cancellation):
    M = 17
    # Y1(T) = sum_{k>=1} T^k, Y2(T) = Y1(T) + T^2 => L_{2,-1}(T) = Y1 - Y2 = -T^2
    l_neg1 = [0, 0, 10006] + [0] * (M - 3)
    biv_neg1 = find_minimal_bivariate_poly(Fp, l_neg1, 4, M)
    assert eval_bivariate_pt(Fp, biv_neg1, 1, 10006) == 0
    print(f"POST_AUDIT_GUARDS_STEP1_POLE: OK partial_sol={x_sol}, pole_sol={sol_pole}")


def main():
    verify_post_audit_guards_and_step1()
    # 1. Inequality checks from PROOF.md L37, L76, L93, L101
    for Delta in range(2, 200):
        n_max = (Delta.bit_length() - 1) + 1
        assert 3 * Delta * n_max + 1 < 9 * (Delta ** 5)
        if n_max >= 3:
            assert 3 * Delta * (n_max - 2) < 3 * Delta * n_max + 1

    # 2. Test 1 (n=3 over prime field F_p, p=1009, Delta=4, 9*Delta^5 = 9216? Wait use p=10007 > 9*1024=9216!)
    # Curve with spurious hyperplane component away from xi=(1, 2, 3):
    # f1(X0, X1, X2) = (X0 - 1) * (X1 - 2*X0) -> linear in X1 at xi, Wait: zero at (1, 2, 3)?
    # Better: make f1 vanish on X1 = X0 + 1 AND on spurious plane X2 = 0!
    # Wait: if f1 = (X2)*(X1 - X0 - 1 - (X0-1)^2) -> at xi=(1,2,3), X2=3 != 0, gradient wrt X1 is 3 != 0!
    # Let f1 = X2 * (X1 - X0 - 1 - (X0 - 1)^2) -> deg 3! Wait: X2 * quadratic is deg 3; to keep Delta=4, let f2 = (X2 - 3) - (X0 - 1)^2 -> deg 2, or
    # let f1 = X2 * (X1 - 2 - (X0 - 1)) (deg 2! vanishes on plane X2=0!), f2 = (X0 - 1) + (X1 - 2)^2 - (X2 - 3) (deg 2!), f3 = X0 - 1 (deg 1)!
    # Check at xi=(1, 2, 3):
    # f1(X) = X2*(X1 - X0 - 1) = X1*X2 - X0*X2 - X2. At (1,2,3): 3*(2 - 1 - 1) = 0. Grad at (1,2,3): (-3, 3, 0).
    # f2(X) = X0 - 1 + (X1 - 2)^2 - X2 + 3 = X0 + X1^2 - 4*X1 - X2 + 6. At (1,2,3): 1 + 4 - 8 - 3 + 6 = 0. Grad at (1,2,3): (1, 0, -1).
    # f3(X) = X0 - 1. At (1,2,3): 0. Grad: (1, 0, 0).
    # det J at (1,2,3): | -3 3 0 ; 1 0 -1 ; 1 0 0 | = 3 * (0 - (-1)) = 3 != 0!
    # Delta = 2 * 2 = 4 -> 9 * Delta^5 = 9216. Use p = 10007 > 9216!
    Fp = PrimeField(10007)
    f1 = [(1, (0, 1, 1)), (10006, (1, 0, 1)), (10006, (0, 0, 1))]
    f2 = [(1, (1, 0, 0)), (1, (0, 2, 0)), (10003, (0, 1, 0)), (10006, (0, 0, 1)), (6, (0, 0, 0))]
    f3 = [(1, (1, 0, 0)), (10006, (0, 0, 0))]
    sol_p = solve_instance(Fp, [f1, f2, f3], [1, 2, 3], seed=42)
    print(f"TEST_PRIME_SPURIOUS_3VAR: OK sol={sol_p}")

    # 3. Test 2 (char-2 extension field F_{2^14}, Q = 16384 > 9216, irreducible x^14 + x^5 + x^3 + x + 1 -> 0b100000000101011 = 16427)
    # Test non-linear 3-var curve over F_{2^14} (n=3, deg f1=2, deg f2=2, Delta=4, Q=16384 > 9216):
    # f1 = X0*X2 + X1^2 + X1 + 1 (at xi=(1, 1, 1): 1 + 1 + 1 + 1 = 0; grad at (1,1,1) in char 2: (1, 1, 1) -> wait d(X1^2)=0 in char 2, d(X1)=1!)
    # f2 = X0^2 + X2*X1 + X2 + X0 + 1 (at (1,1,1): 1 + 1 + 1 + 1 + 1 = 1? Make const=0: at (1,1,1) -> 1+1+1+1 = 0! grad at (1,1,1) in char 2: (1, 1, 0))
    # f3 = X2 + 1 (at (1,1,1): 0; grad: (0, 0, 1))
    # det J at (1,1,1) over GF(2): | 1 1 1 ; 1 1 0 ; 0 0 1 | -> row1 + row2 has (0,0,1), wait rows (1,1,1),(1,1,0),(0,0,1): rank 2 over GF(2)!!
    # Fix f2 = X0^2 + X1*X2 + X0 + X1? At (1,1,1): 1+1+1+1=0. Grad: (1, 1+1=0, 1) -> (1, 0, 1)!
    # Check det J: | 1 1 1 ; 1 0 1 ; 0 0 1 | = 1*(0 - 0) - 1*(1 - 0) + ... = -1 = 1 != 0!!
    F2e = GF2Ext(14, (1 << 14) | (1 << 5) | (1 << 3) | (1 << 1) | 1)
    g1 = [(1, (1, 0, 1)), (1, (0, 2, 0)), (1, (0, 1, 0)), (1, (0, 0, 0))]
    g2 = [(1, (2, 0, 0)), (1, (0, 1, 1)), (1, (1, 0, 0)), (1, (0, 1, 0))]
    g3 = [(1, (0, 0, 1)), (1, (0, 0, 0))]
    sol_gf2 = solve_instance(F2e, [g1, g2, g3], [1, 1, 1], seed=99)
    print(f"TEST_CHAR2_GF2_14_3VAR: OK sol={sol_gf2}")

    # 4. Test 3: Elliptic curve barrier instance (n=2, Delta=3, deg f2=1, p=2203 > 2187)
    # f1 = Y^2 - X^3 - 5*X, f2 = Y, xi = (0, 0)
    Fp_ec = PrimeField(2203)
    ec1 = [(1, (0, 2)), (2202, (3, 0)), (2198, (1, 0))]
    ec2 = [(1, (0, 1))]
    sol_ec = solve_instance(Fp_ec, [ec1, ec2], [0, 0], seed=7)
    print(f"TEST_ELLIPTIC_BARRIER_2203: OK sol={sol_ec}")

    # 5. Test 4: Step 1 linear elimination (n=3 -> n'=1 all-linear case over F_101, Delta=1, deg f3=2)
    # f1 = X0 + 2*X1 - 3*X2 - 4 (zero at (1, 0, -1)? 1 + 0 + 3 - 4 = 0 -> xi=(1,0,100))
    # f2 = 2*X0 - X1 + X2 - 1 (at (1,0,100=-1): 2 - 0 - 1 - 1 = 0)
    # Eliminate X0 = 4 - 2*X1 + 3*X2, then f2 = 8 - 4*X1 + 6*X2 - X1 + X2 - 1 = -5*X1 + 7*X2 + 7 = 0 => X1 = (7*X2+7)/5
    # Verify line parametrization xi + t*v solves f1=f2=0 and finds f3 != 0 within deg(f3)+1 evaluations:
    Fp_lin = PrimeField(101)
    h1 = [(1, (1, 0, 0)), (2, (0, 1, 0)), (98, (0, 0, 1)), (97, (0, 0, 0))]
    h2 = [(2, (1, 0, 0)), (100, (0, 1, 0)), (1, (0, 0, 1)), (100, (0, 0, 0))]
    h3 = [(1, (2, 0, 0)), (100, (0, 0, 0))]  # X0^2 - 1, deg 2, vanishes at xi=(1, 0, 100)
    xi_lin = [1, 0, 100]
    assert all(eval_poly(Fp_lin, h, xi_lin) == 0 for h in (h1, h2, h3))
    # Kernel vector of [[1, 2, -3], [2, -1, 1]]: cross product (2*1 - (-3)*(-1), -3*2 - 1*1, 1*(-1) - 2*2) = (-1, -7, -5) mod 101
    v_ker = [100, 94, 96]
    sol_lin = None
    for t in range(3):  # deg(f3) + 1 = 3 distinct points suffice
        cand = [Fp_lin.add(xi_lin[k], Fp_lin.mul(t, v_ker[k])) for k in range(3)]
        assert eval_poly(Fp_lin, h1, cand) == 0 and eval_poly(Fp_lin, h2, cand) == 0
        if eval_poly(Fp_lin, h3, cand) != 0:
            sol_lin = cand
            break
    assert sol_lin is not None
    print(f"TEST_STEP1_LINEAR_CASE: OK sol={sol_lin}")

    print("PASS")


if __name__ == "__main__":
    main()
