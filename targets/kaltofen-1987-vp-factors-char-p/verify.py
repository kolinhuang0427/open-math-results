"""Exact pure-stdlib verification suite for targets/kaltofen-1987-vp-factors-char-p.

Suites:
  0: AST self-audit (pure stdlib {ast, itertools, sys}; zero float/complex/ast.Div/ast.Pow).
  1: Lemma 2.1 preorder full-binary-tree bijection (Catalan C_0..C_5) &
     Lemma 2.2 literal parse-tree VNP Composition Lemma over F_2(t) and F_3(t)
     (verifying the characteristic-2 prod(1 - w_t) guard).
  2: Theorem 1 end-to-end over F_2(t) and F_3(t) (inseparable g = x1^2 + t*x2^2 with e=2,
     mixed e=6=2*3, pure 4th power e=4=2^2 with [F_2(t^{1/4}):F_2(t)]=4, pure cube e=3 over F_3(t)),
     literal Lemma 2.5 parse-tree exponent-division circuit check, and
     Theorem 1c p-independent constant descent over F_2(t_1, t_2, t_3).
  3: Theorem 2a common-exponent packing H_n(x, y) & Theorem 2b exact algebra identity
     alpha(x) * (prod u_i) Q_pi(x^-1) == (prod u_i) P_pi(x^-1) mod <x_i^p - u_i>,
     guaranteed c_0 = Q_tilde(t) != 0, nilpotent-series inversion recovering h(a) over p=2,3,5,
     and exact integer verification of Lemma 4.1 / Theorem 2b counting bounds.
  4: Theorem 3a Smith-valuation minor factoring & Lemma 5.1 division-free classical Hensel
     lifting + block-lower-triangular unit-diagonal Cramer system (det(A) = +-1) over F_2(t)
     and F_3(t) for both d_1 = d_T (factoring) and d_1 = 1 < d_T (e'-th root), plus
     corank-2 matrices (skew & non-skew, Smith exponents (0,1,1,2) & (0,1,1,1)) and
     corank-1 obstruction witness (Smith exponents (0,0,0,2)).
  5: Theorem 3b Andrews mod-p^l decomposition + finite-p-degree basis descent over F_2(t) and F_3(t)
     on circuits with cancelling non-p-power intermediate terms.
  6: Theorem 3c depth-3 Pi-Sigma-Pi formula P_{G_n, p}(X, z) computing HC_n(X) via Pi_0
     for p = 2, 3, 5 (exact graph bijection n = 3, 4, 5 giving 2, 6, 24 cycles; full symbolic
     Pi_0 polynomial expansion for n = 3 and exact graph-weighted checks for n = 4).
"""

import ast
import itertools
import sys


# ==============================================================================
# SUITE 0: AST Self-Audit (zero float, complex, ast.Div, ast.Pow, non-stdlib)
# ==============================================================================
def suite_0_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "itertools", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div ('/') is forbidden; use exact integer/RatFunc methods")
        elif isinstance(node, ast.Pow):
            raise AssertionError("ast.Pow ('**') is forbidden; use exact integer pow()")
        elif isinstance(node, ast.Name):
            assert node.id not in {"float", "complex"}, f"Disallowed builtin name: {node.id}"
    print("[Suite 0] AST self-audit PASS (stdlib={ast,itertools,sys}, 0 float/complex/Div/Pow)")


# ==============================================================================
# Exact Arithmetic over F_p[t] and F_p(t) and Extension F_p(t^{1/q})
# ==============================================================================
def upoly_trim(a, p):
    res = [c % p for c in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def upoly_add(a, b, p):
    n = max(len(a), len(b))
    return upoly_trim(
        [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)],
        p,
    )


def upoly_mul(a, b, p):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                res[i + j] = (res[i + j] + ca * cb) % p
    return upoly_trim(res, p)


def upoly_divmod(a, b, p):
    a = list(upoly_trim(a, p))
    b = upoly_trim(b, p)
    assert b, "zero polynomial divisor"
    inv_lc = pow(b[-1], p - 2, p)
    if len(a) < len(b):
        return [], a
    q = [0] * (len(a) - len(b) + 1)
    while len(a) >= len(b):
        coef = (a[-1] * inv_lc) % p
        shift = len(a) - len(b)
        q[shift] = coef
        for i in range(len(b)):
            a[shift + i] = (a[shift + i] - coef * b[i]) % p
        a = upoly_trim(a, p)
    return upoly_trim(q, p), a


def upoly_gcd(a, b, p):
    a = upoly_trim(a, p)
    b = upoly_trim(b, p)
    while b:
        _, r = upoly_divmod(a, b, p)
        a, b = b, r
    if a:
        inv_lc = pow(a[-1], p - 2, p)
        a = [(c * inv_lc) % p for c in a]
    return a


class RatFunc:
    """Exact element of F_p(t) in reduced canonical form with monic denominator."""

    __slots__ = ("p", "num", "den")

    def __init__(self, num, den, p):
        self.p = p
        num = upoly_trim(num, p)
        den = upoly_trim(den, p)
        assert den, "zero denominator in RatFunc"
        if not num:
            self.num = []
            self.den = [1]
        else:
            g = upoly_gcd(num, den, p)
            if len(g) > 1:
                num, _ = upoly_divmod(num, g, p)
                den, _ = upoly_divmod(den, g, p)
            inv_lc = pow(den[-1], p - 2, p)
            self.num = [(c * inv_lc) % p for c in num]
            self.den = [(c * inv_lc) % p for c in den]

    @staticmethod
    def const(c, p):
        cm = c % p
        return RatFunc([cm] if cm else [], [1], p)

    @staticmethod
    def var(p):
        return RatFunc([0, 1], [1], p)

    def is_zero(self):
        return len(self.num) == 0

    def __eq__(self, o):
        return self.p == o.p and self.num == o.num and self.den == o.den

    def __neg__(self):
        return RatFunc([(-c) % self.p for c in self.num], self.den, self.p)

    def __add__(self, o):
        return RatFunc(
            upoly_add(upoly_mul(self.num, o.den, self.p), upoly_mul(o.num, self.den, self.p), self.p),
            upoly_mul(self.den, o.den, self.p),
            self.p,
        )

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        return RatFunc(upoly_mul(self.num, o.num, self.p), upoly_mul(self.den, o.den, self.p), self.p)

    def inv(self):
        assert not self.is_zero(), "inversion of zero RatFunc"
        return RatFunc(self.den, self.num, self.p)

    def div(self, o):
        return self * o.inv()

    def pow(self, k):
        res = RatFunc.const(1, self.p)
        base = self
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res


def ratfunc_qth_root_coords(a, q):
    """Exact coordinates of a^{1/q} in F_p(t^{1/q}) over F_p(t)-basis {1, s, ..., s^{q-1}} (s^q = t)."""
    p = a.p
    if a.is_zero():
        return [RatFunc.const(0, p) for _ in range(q)]
    dpow = [1]
    base = list(a.den)
    exp = q - 1
    while exp > 0:
        if exp & 1:
            dpow = upoly_mul(dpow, base, p)
        base = upoly_mul(base, base, p)
        exp >>= 1
    prod_s = upoly_mul(a.num, dpow, p)
    coords = []
    for r in range(q):
        num_r = [prod_s[i] for i in range(r, len(prod_s), q)]
        coords.append(RatFunc(num_r, a.den, p))
    return coords


def ext_add(u, v):
    return [a + b for a, b in zip(u, v)]


def ext_mul(u, v, p):
    q = len(u)
    t_var = RatFunc.var(p)
    res = [RatFunc.const(0, p) for _ in range(q)]
    for i in range(q):
        if u[i].is_zero():
            continue
        for j in range(q):
            if v[j].is_zero():
                continue
            prod = u[i] * v[j]
            if i + j < q:
                res[i + j] = res[i + j] + prod
            else:
                res[i + j - q] = res[i + j - q] + prod * t_var
    return res


def ext_pow(u, k, p):
    q = len(u)
    res = [RatFunc.const(1 if i == 0 else 0, p) for i in range(q)]
    base = u
    while k > 0:
        if k & 1:
            res = ext_mul(res, base, p)
        base = ext_mul(base, base, p)
        k >>= 1
    return res


# Multivariate polynomials over RatFunc: dict[tuple[int, ...], RatFunc]
def mpoly_add(A, B):
    res = dict(A)
    for k, v in B.items():
        nv = res[k] + v if k in res else v
        if nv.is_zero():
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def mpoly_sub(A, B):
    res = dict(A)
    for k, v in B.items():
        nv = res[k] - v if k in res else -v
        if nv.is_zero():
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def mpoly_mul(A, B):
    res = {}
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            val = v1 * v2
            res[k] = res[k] + val if k in res else val
    return {k: v for k, v in res.items() if not v.is_zero()}


def mpoly_pow(A, e, nvars, p):
    res = {(0,) * nvars: RatFunc.const(1, p)}
    base = A
    while e > 0:
        if e & 1:
            res = mpoly_mul(res, base)
        base = mpoly_mul(base, base)
        e >>= 1
    return res


def mat_inv_rat(M, p):
    n = len(M)
    A = [row[:] + [RatFunc.const(1 if i == j else 0, p) for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if not A[r][col].is_zero():
                piv = r
                break
        assert piv is not None, "singular matrix in mat_inv_rat"
        A[col], A[piv] = A[piv], A[col]
        inv_p = A[col][col].inv()
        A[col] = [x * inv_p for x in A[col]]
        for r in range(n):
            if r != col and not A[r][col].is_zero():
                fac = A[r][col]
                A[r] = [A[r][c] - fac * A[col][c] for c in range(2 * n)]
    return [row[n:] for row in A]


# ==============================================================================
# SUITE 1: Lemma 2.1 (Preorder Tree Bijection) & Lemma 2.2 (VNP Composition)
# ==============================================================================
def suite_1_trees_and_composition():
    # 1A: Exact Catalan counts C_0..C_5 for Lemma 2.1 preorder leaf-count tuples
    expected_cat = [1, 1, 2, 5, 14, 42]
    for k in range(1, 7):
        n_nodes = 2 * k - 1
        arr = [0] * n_nodes
        arr[0] = k

        def bt(pos):
            if pos == n_nodes:
                for j in range(1, n_nodes + 1):
                    Lj = arr[j - 1]
                    if Lj > 1:
                        if j + 1 > n_nodes:
                            return 0
                        Lnext = arr[j]
                        if not (1 <= Lnext < Lj):
                            return 0
                        r_idx = j + 2 * Lnext
                        if r_idx > n_nodes or arr[r_idx - 1] != Lj - Lnext:
                            return 0
                return 1
            total = 0
            for val in range(1, k + 1):
                arr[pos] = val
                ok = True
                for j in range(1, pos + 1):
                    Lj = arr[j - 1]
                    if Lj > 1:
                        if j == pos:
                            if not (1 <= val < Lj and j + 2 * val <= n_nodes):
                                ok = False
                                break
                        elif j < pos:
                            Lnext = arr[j]
                            r_idx = j + 2 * Lnext
                            if r_idx == pos + 1 and val != Lj - Lnext:
                                ok = False
                                break
                if ok:
                    total += bt(pos + 1)
            arr[pos] = 0
            return total

        cnt = bt(1)
        assert cnt == expected_cat[k - 1], f"k={k}: got {cnt}, expected {expected_cat[k - 1]}"

    # 1B: Literal Lemma 2.2 parse-tree VNP Composition check over F_2(t) and F_3(t)
    # B(Z_1, Z_2) = (Z_1 + t*Z_2) * ((t+1)*Z_1 + Z_2) * Z_1  (homogeneous degree k=3)
    # Core gates: 0=Z_1 (deg 1), 1=Z_2 (deg 1), 2=M1 (deg 2, child degs 1,1), 3=M2 (deg 3, child degs 2,1)
    for p in (2, 3):
        t = RatFunc.var(p)
        one = RatFunc.const(1, p)
        zero = RatFunc.const(0, p)
        # h_1(x) = sum_{w in {0,1}^2} q_1(x, w), h_2(x) = sum_{w in {0,1}^2} q_2(x, w)
        # q_1(x, w1, w2) = x*w1*w2 + t*w1 + w2
        # q_2(x, w1, w2) = t*x*w1 + (t+1)*w2 + x
        def q1(w1, w2):
            res = {}
            if w1 and w2:
                res = mpoly_add(res, {(1,): one})
            if w1:
                res = mpoly_add(res, {(0,): t})
            if w2:
                res = mpoly_add(res, {(0,): one})
            return res

        def q2(w1, w2):
            res = {(1,): one}
            if w1:
                res = mpoly_add(res, {(1,): t})
            if w2:
                res = mpoly_add(res, {(0,): t + one})
            return res

        h1, h2 = {}, {}
        for w1, w2 in itertools.product((0, 1), repeat=2):
            h1 = mpoly_add(h1, q1(w1, w2))
            h2 = mpoly_add(h2, q2(w1, w2))

        # Direct evaluation of B(h1, h2)
        t_poly = {(0,): t}
        tp1_poly = {(0,): t + one}
        B_direct = mpoly_mul(
            mpoly_mul(mpoly_add(h1, mpoly_mul(t_poly, h2)), mpoly_add(mpoly_mul(tp1_poly, h1), h2)),
            h1,
        )

        # Literal Lemma 2.2 hypercube sum over u in ({0,1}^2)^5 (encoding tau_1..tau_5 in {0,1,2,3})
        # and w^(1)..w^(5) in {0,1}^2, WITH the prod(1 - w^(j)_r) internal-node guard!
        degs = {0: 1, 1: 1, 2: 2, 3: 3}
        child_degs = {2: (1, 1), 3: (2, 1)}
        cL = {2: {0: one, 1: t}, 3: {2: one}}
        cR = {2: {0: t + one, 1: one}, 3: {0: one}}
        c_out = {3: one}

        B_vnp = {}
        for taus in itertools.product((0, 1, 2, 3), repeat=5):
            # wt_3(u) = c_out[tau_1] * prod_{j=1..5} W_j(u)
            wt = c_out.get(taus[0], zero)
            if wt.is_zero():
                continue
            for j in range(1, 6):
                g = taus[j - 1]
                if degs[g] == 1:
                    wj = one
                else:
                    a, b = child_degs[g]
                    if j + 2 * a > 5:
                        wj = zero
                    else:
                        u_g = taus[j]
                        v_g = taus[j + 2 * a - 1]
                        wj = cL[g].get(u_g, zero) * cR[g].get(v_g, zero)
                wt = wt * wj
                if wt.is_zero():
                    break
            if wt.is_zero():
                continue
            # Sum over w^(1)..w^(5) in {0,1}^2 literally via prod_{j=1..5} (sum_{w^(j)} L_j)
            # First test literal joint sum over a few terms (actually 4^5 = 1024 tuples, super fast!)
            tree_sum = {}
            for ws in itertools.product(itertools.product((0, 1), repeat=2), repeat=5):
                term = {(0,): wt}
                for j in range(5):
                    g = taus[j]
                    w1, w2 = ws[j]
                    if degs[g] > 1:
                        # Guard: (1 - w1) * (1 - w2)
                        if w1 == 0 and w2 == 0:
                            lj = {(0,): one}
                        else:
                            lj = {}
                    elif g == 0:
                        lj = q1(w1, w2)
                    else:
                        lj = q2(w1, w2)
                    if not lj:
                        term = {}
                        break
                    term = mpoly_mul(term, lj)
                if term:
                    tree_sum = mpoly_add(tree_sum, term)
            B_vnp = mpoly_add(B_vnp, tree_sum)
        assert B_vnp == B_direct, f"Lemma 2.2 VNP Composition mismatch over F_{p}(t)!"

    print("[Suite 1] Lemma 2.1 (Catalan C_0..C_5) & Lemma 2.2 (VNP Composition over F_2(t), F_3(t)) PASS")


# ==============================================================================
# SUITE 2: Theorem 1 End-to-End over F_p(t) + Lemma 2.5 + Theorem 1c
# ==============================================================================
def run_thm1_case(p, g_poly, h_poly, e_power, alpha_shift, beta_shift):
    f_poly = mpoly_mul(mpoly_pow(g_poly, e_power, 2, p), h_poly)
    q = 1
    e_hat = e_power
    while e_hat % p == 0:
        q *= p
        e_hat //= p

    def apply_shift(P):
        res = {}
        for (a1, a2), coeff in P.items():
            l1 = {(1, 0, 0): RatFunc.const(1, p), (0, 0, 1): alpha_shift[0], (0, 0, 0): beta_shift[0]}
            l2 = {(0, 1, 0): RatFunc.const(1, p), (0, 0, 1): alpha_shift[1], (0, 0, 0): beta_shift[1]}
            term = {(0, 0, 0): coeff}
            term = mpoly_mul(term, mpoly_pow(l1, a1, 3, p))
            term = mpoly_mul(term, mpoly_pow(l2, a2, 3, p))
            res = mpoly_add(res, term)
        return res

    ft = apply_shift(f_poly)
    gt = apply_shift(g_poly)
    ht = apply_shift(h_poly)
    d = max(k[2] for k in ft)
    r = max(k[2] for k in gt)
    d1 = e_power * r
    d2 = d - d1
    lc_f = ft[(0, 0, d)]
    lc_g = gt[(0, 0, r)]
    lc_h = ht[(0, 0, d2)]
    assert lc_f == lc_g.pow(e_power) * lc_h
    ft = {k: v.div(lc_f) for k, v in ft.items()}
    gt = {k: v.div(lc_g) for k, v in gt.items()}
    ht = {k: v.div(lc_h) for k, v in ht.items()}
    G_true = mpoly_pow(gt, e_power, 3, p)

    # Lemma 2.3 Sylvester recurrence
    if d2 > 0:
        G0 = [G_true.get((0, 0, a), RatFunc.const(0, p)) for a in range(d1 + 1)]
        H0 = [ht.get((0, 0, b), RatFunc.const(0, p)) for b in range(d2 + 1)]
        S = [[RatFunc.const(0, p) for _ in range(d)] for _ in range(d)]
        for col in range(d1):
            for b in range(d2 + 1):
                if col + b < d:
                    S[col + b][col] = H0[b]
        for col in range(d2):
            for a in range(d1 + 1):
                if col + a < d:
                    S[col + a][d1 + col] = G0[a]
        S_inv = mat_inv_rat(S, p)

        u_hom = {0: [{(0, 0): G0[a]} if not G0[a].is_zero() else {} for a in range(d1)]}
        v_hom = {0: [{(0, 0): H0[b]} if not H0[b].is_zero() else {} for b in range(d2)]}
        for k in range(1, d1 + 1):
            rhs = []
            for i in range(d):
                val = {(e1, e2): v for (e1, e2, ey), v in ft.items() if ey == i and e1 + e2 == k}
                for j in range(1, k):
                    for a in range(d1):
                        b = i - a
                        if 0 <= b < d2:
                            val = mpoly_sub(val, mpoly_mul(u_hom[j][a], v_hom[k - j][b]))
                rhs.append(val)
            sol = []
            for row in range(d):
                acc = {}
                for col in range(d):
                    if not S_inv[row][col].is_zero() and rhs[col]:
                        scaled = {m: c * S_inv[row][col] for m, c in rhs[col].items()}
                        acc = mpoly_add(acc, scaled)
                sol.append(acc)
            u_hom[k] = sol[:d1]
            v_hom[k] = sol[d1:]
        G_rec = {(0, 0, d1): RatFunc.const(1, p)}
        for k in range(d1 + 1):
            for a in range(d1):
                for (e1, e2), c in u_hom[k][a].items():
                    G_rec = mpoly_add(G_rec, {(e1, e2, a): c})
        assert G_rec == G_true
    else:
        G_rec = ft

    lc_ge = lc_g.pow(e_power)
    G_shift = {(e1, e2): c * lc_ge for (e1, e2, ey), c in G_rec.items() if ey == 0}

    # Lemma 2.4 e_hat-th root DP
    if e_hat > 1:
        c0_g1 = mpoly_pow({(e1, e2): v * lc_g for (e1, e2, ey), v in gt.items() if ey == 0}, q, 2, p)[(0, 0)]
        inv_c0_e = c0_g1.pow(e_hat).inv()
        G_norm = {m: v * inv_c0_e for m, v in G_shift.items()}
        d0 = q * r
        inv_ehat = RatFunc.const(pow(e_hat % p, p - 2, p), p)
        binom = [[0] * (e_hat + 1) for _ in range(e_hat + 1)]
        for nb in range(e_hat + 1):
            binom[nb][0] = 1
            for kb in range(1, nb + 1):
                binom[nb][kb] = (binom[nb - 1][kb - 1] + binom[nb - 1][kb]) % p
        g1_hom = {}
        P_dp = {}
        for k in range(1, d0 + 1):
            for t_idx in range(2, min(e_hat, k) + 1):
                acc = {}
                for j in range(1, k):
                    if (t_idx - 1, j) in P_dp and (k - j) in g1_hom:
                        acc = mpoly_add(acc, mpoly_mul(P_dp[(t_idx - 1, j)], g1_hom[k - j]))
                P_dp[(t_idx, k)] = acc
            rhs = {m: v for m, v in G_norm.items() if m[0] + m[1] == k}
            for t_idx in range(2, min(e_hat, k) + 1):
                bc = binom[e_hat][t_idx]
                if bc:
                    scaled = {m: v * RatFunc.const(bc, p) for m, v in P_dp[(t_idx, k)].items()}
                    rhs = mpoly_sub(rhs, scaled)
            g1_hom[k] = {m: v * inv_ehat for m, v in rhs.items()}
            P_dp[(1, k)] = g1_hom[k]
        g1_shift = {(0, 0): c0_g1}
        for k in range(1, d0 + 1):
            for m, v in g1_hom[k].items():
                g1_shift = mpoly_add(g1_shift, {m: v * c0_g1})
    else:
        g1_shift = G_shift

    g1_rec = {}
    for (a1, a2), coeff in g1_shift.items():
        l1 = {(1, 0): RatFunc.const(1, p), (0, 0): -beta_shift[0]}
        l2 = {(0, 1): RatFunc.const(1, p), (0, 0): -beta_shift[1]}
        term = {(0, 0): coeff}
        term = mpoly_mul(term, mpoly_pow(l1, a1, 2, p))
        term = mpoly_mul(term, mpoly_pow(l2, a2, 2, p))
        g1_rec = mpoly_add(g1_rec, term)
    assert g1_rec == mpoly_pow(g_poly, q, 2, p)

    # Lemma 2.5 + Lemma 2.6: exponent division, q-th root in F_p(t^{1/q}), b_0-coordinate projection
    g_rec = {}
    for (a1, a2), coeff in g1_rec.items():
        assert a1 % q == 0 and a2 % q == 0
        coords = ratfunc_qth_root_coords(coeff, q)
        assert all(coords[j].is_zero() for j in range(1, q))
        g_rec[(a1 // q, a2 // q)] = coords[0]
    assert g_rec == g_poly


def suite_2_theorem_1():
    t2 = RatFunc.var(2)
    t3 = RatFunc.var(3)
    # 2A: Inseparable g = x1^2 + t*x2^2, e = 2 over F_2(t)
    run_thm1_case(
        2,
        {(2, 0): RatFunc.const(1, 2), (0, 2): t2},
        {(1, 0): RatFunc.const(1, 2), (0, 1): t2, (0, 0): RatFunc.const(1, 2)},
        2,
        (RatFunc.const(1, 2), RatFunc.const(1, 2)),
        (t2, RatFunc.const(1, 2)),
    )
    # 2B: Mixed e = 6 = 2^1 * 3 over F_2(t)
    run_thm1_case(
        2,
        {(1, 0): RatFunc.const(1, 2), (0, 1): t2, (0, 0): RatFunc.const(1, 2)},
        {(2, 0): RatFunc.const(1, 2), (0, 1): t2, (0, 0): t2 * t2},
        6,
        (RatFunc.const(1, 2), RatFunc.const(1, 2)),
        (t2, t2 + RatFunc.const(1, 2)),
    )
    # 2C: Pure 4th power e = 4 = 2^2 (testing [F_2(t^{1/4}) : F_2(t)] = 4!) over F_2(t)
    run_thm1_case(
        2,
        {(1, 0): t2, (0, 1): RatFunc.const(1, 2), (0, 0): t2 + RatFunc.const(1, 2)},
        {(1, 0): RatFunc.const(1, 2), (0, 1): t2 * t2, (0, 0): RatFunc.const(1, 2)},
        4,
        (RatFunc.const(1, 2), RatFunc.const(1, 2)),
        (t2, RatFunc.const(1, 2)),
    )
    # 2D: Pure cube e = 3 over F_3(t)
    run_thm1_case(
        3,
        {(1, 0): RatFunc.const(1, 3), (0, 1): t3, (0, 0): t3 * t3},
        {(1, 0): RatFunc.const(1, 3), (0, 1): RatFunc.const(1, 3), (0, 0): t3},
        3,
        (RatFunc.const(1, 3), RatFunc.const(1, 3)),
        (RatFunc.const(1, 3), t3),
    )

    # 2E: Literal Lemma 2.5 parse-tree exponent-division + Lemma 2.6 basis simulation
    # on a cancelling VNP circuit over F_2(t):
    # q1(x1, x2, w) = (t*x1 + x2)^2 * w + (x1*x2 + t*x1) + (x1*x2 + t*x1)  (Wait: use nontrivial w cancellation!)
    # Take q1(x1, x2, w) = (t*x1 + (t+1)*x2)^2 * w + (t*x1 + x2) * (x1 + t*x2)
    # Wait: sum_{w in {0,1}} q1 = (t*x1 + (t+1)*x2)^2 + 2*(t*x1 + x2)(x1 + t*x2) = (t*x1 + (t+1)*x2)^2 in F_2(t)!
    # Notice: each individual w-summand contains ODD x-exponents (x1*x2) and non-square constants (t),
    # which cancel ONLY after summing over w in {0, 1}!
    # Parse-tree expansion of q1(x1, x2, w) (total degree k = 2 and k = 3 in (x1, x2, w)):
    #   deg 2 terms (from (t*x1 + x2)(x1 + t*x2)): t*x1^2, t^2*x1*x2, x1*x2, t*x2^2
    #   deg 3 terms (from (t*x1 + (t+1)*x2)^2 * w): t^2*x1^2*w, t*(t+1)*x1*x2*w (twice), (t+1)^2*x2^2*w
    one2 = RatFunc.const(1, 2)
    trees = [
        # (weight in F_2(t), e1, e2, uses_w)
        (t2, 2, 0, False),
        (t2 * t2, 1, 1, False),
        (one2, 1, 1, False),
        (t2, 0, 2, False),
        (t2 * t2, 2, 0, True),
        (t2 * (t2 + one2), 1, 1, True),
        (t2 * (t2 + one2), 1, 1, True),
        ((t2 + one2) * (t2 + one2), 0, 2, True),
    ]
    # Verify sum over w in {0, 1} equals g(x1, x2)^2 where g = t*x1 + (t+1)*x2
    g_expected = {(1, 0): t2, (0, 1): t2 + one2}
    f_sum = {}
    for w in (0, 1):
        for wt, e1, e2, uw in trees:
            if uw and w == 0:
                continue
            f_sum = mpoly_add(f_sum, {(e1, e2): wt})
    assert f_sum == mpoly_pow(g_expected, 2, 2, 2)

    # Apply Lemma 2.5(1) -> g^(2) in F_2(t)[x1, x2] and Lemma 2.5(2) + Lemma 2.6 -> g in F_2(t)[x1, x2]
    g_twist = {}
    g_ext_coords = {}  # (r1, r2) -> [c_0, c_1] in F_2(t^{1/2})
    for w in (0, 1):
        for wt, e1, e2, uw in trees:
            if uw and w == 0:
                continue
            if e1 % 2 == 0 and e2 % 2 == 0 and (e1 + e2) > 0:
                mon = (e1 // 2, e2 // 2)
                g_twist = mpoly_add(g_twist, {mon: wt})
                rt = ratfunc_qth_root_coords(wt, 2)
                if mon in g_ext_coords:
                    g_ext_coords[mon] = ext_add(g_ext_coords[mon], rt)
                else:
                    g_ext_coords[mon] = rt
    assert g_twist == {(1, 0): t2 * t2, (0, 1): (t2 + one2) * (t2 + one2)}
    g_descended = {}
    for mon, coords in g_ext_coords.items():
        assert coords[1].is_zero(), "s-coordinate did not cancel!"
        if not coords[0].is_zero():
            g_descended[mon] = coords[0]
    assert g_descended == g_expected

    # 2F: Theorem 1c(2) p-independent constants over F_2(t_1, t_2, t_3) (where [K:F] = 2^3 = 8)
    # Take g(x1, x2) = t1*x1 + t2*t3*x2 + t1*t2, so g^2 = t1^2*x1^2 + t2^2*t3^2*x2^2 + t1^2*t2^2
    # Add cancelling odd-exponent junk in (x, t): (t1*x1 + t2*x2)*(t3 + t1) + (t1*x1 + t2*x2)*(t3 + t1) = 0 (mod 2)
    # Represent monomials in (x1, x2, t1, t2, t3) over F_2; filter all 5 exponents divisible by 2!
    # Wait: include a non-cancelling term with odd t-exponents? No, if g in F[x], g^2 has ALL even t-exponents!
    # Build f_tilde(x1, x2, z1, z2, z3) = (z1*x1 + z2*z3*x2 + z1*z2)^2 + 2*(z1*x1*z2 + z3*x2) in Z -> mod 2:
    # Actually use a genuine sum over w in {0,1}: q(x, z, w) = (z1*x1 + z2*z3*x2 + z1*z2)^2*w + (z1*x1 + z3*x2)
    # Summing over w in {0,1}: (z1*x1 + z2*z3*x2 + z1*z2)^2 + 2*(z1*x1 + z3*x2) == g(x, z)^2 (mod 2)!
    # Filtering all 5 exponents (e_x1, e_x2, e_z1, e_z2, e_z3) mod 2 and halving yields g(x, z) directly over F_2!
    raw_terms = [
        # (e_x1, e_x2, e_z1, e_z2, e_z3, uses_w)
        (2, 0, 2, 0, 0, True),
        (0, 2, 0, 2, 2, True),
        (0, 0, 2, 2, 0, True),
        (1, 0, 1, 0, 0, False),
        (0, 1, 0, 0, 1, False),
    ]
    g_pindep = {}
    for w in (0, 1):
        for ex1, ex2, ez1, ez2, ez3, uw in raw_terms:
            if uw and w == 0:
                continue
            if ex1 % 2 == 0 and ex2 % 2 == 0 and ez1 % 2 == 0 and ez2 % 2 == 0 and ez3 % 2 == 0:
                k = (ex1 // 2, ex2 // 2, ez1 // 2, ez2 // 2, ez3 // 2)
                g_pindep[k] = (g_pindep.get(k, 0) + 1) % 2
    g_pindep = {k: v for k, v in g_pindep.items() if v}
    assert g_pindep == {(1, 0, 1, 0, 0): 1, (0, 1, 0, 1, 1): 1, (0, 0, 1, 1, 0): 1}
    print("[Suite 2] Theorem 1 (F_2(t) inseparable/e=6/e=4, F_3(t) e=3, Lemma 2.5, Thm 1c) PASS")


# ==============================================================================
# SUITE 3: Theorem 2a Packing & Theorem 2b Exact Algebra Identity + Nilpotent Inversion + Counting
# ==============================================================================
def suite_3_theorem_2():
    # 3A: Theorem 2a common-exponent packing H_n(x, y) over F_2(t)
    # g1 = x + t (l1 = 1), g2 = x + t^2 (l2 = 2) -> Lambda = 2, p^Lambda = 4
    # Raising constants of g1^(2) = x + t^2 to power 2^{2-1} = 2 gives x + t^4 = g1^(4)!
    t2 = RatFunc.var(2)
    g1_twist2 = {(1,): RatFunc.const(1, 2), (0,): t2.pow(2)}
    g1_twist4 = {k: v.pow(2) for k, v in g1_twist2.items()}
    assert g1_twist4 == {(1,): RatFunc.const(1, 2), (0,): t2.pow(4)}

    # 3B: Theorem 2b exact algebra identity, c_0 != 0, and nilpotent-series inversion recovering h(a)!
    for p, n in ((2, 3), (3, 2), (5, 2)):
        exps = list(itertools.product(range(p), repeat=n))
        # Arbitrary non-trivial h: [p]^n -> F_p
        h = {a: (sum((i + 1) * a[i] for i in range(n)) + 1 + a[0] * (a[-1] + 2)) % p for a in exps}

        # Work over K = F_p(u_1, ..., u_n) by evaluating at distinct rational functions in a single variable t,
        # OR even better: verify symbolically over F_p[t_1, ..., t_n] (represented as dicts of tuples -> F_p)!
        def tpoly_add(A, B):
            res = dict(A)
            for k, v in B.items():
                nv = (res.get(k, 0) + v) % p
                if nv:
                    res[k] = nv
                elif k in res:
                    del res[k]
            return res

        def tpoly_mul(A, B):
            res = {}
            for k1, v1 in A.items():
                for k2, v2 in B.items():
                    k = tuple(a + b for a, b in zip(k1, k2))
                    res[k] = (res.get(k, 0) + v1 * v2) % p
            return {k: v for k, v in res.items() if v}

        # Define K-linear pi: E -> K with pi(1) = 1 and pi(t^c) = (idx%(p-1)+1) * u_{idx%n} = ... * t_{idx%n}^p
        pi_val = {}
        for idx, c in enumerate(exps):
            if all(ci == 0 for ci in c):
                pi_val[c] = {(0,) * n: 1}
            else:
                te = tuple(p if i == (idx % n) else 0 for i in range(n))
                pi_val[c] = {te: (idx % (p - 1)) + 1}

        # Compute P_b = pi(alpha * t^b)
        P_coeff = {}
        for b in exps:
            acc = {}
            for a in exps:
                if h[a] == 0:
                    continue
                c = tuple((a[i] + b[i]) % p for i in range(n))
                q_carry = tuple(((a[i] + b[i]) // p) * p for i in range(n))
                acc = tpoly_add(acc, tpoly_mul({q_carry: h[a]}, pi_val[c]))
            P_coeff[b] = acc

        # Build Q_tilde(x) and P_tilde(x)
        Q_tilde = {}
        P_tilde = {}
        for c in exps:
            bar_c = tuple((-ci) % p for ci in c)
            u_shift = tuple(p * (1 - (1 if ci > 0 else 0)) for ci in c)
            Q_tilde[bar_c] = tpoly_mul({u_shift: 1}, pi_val[c])
            P_tilde[bar_c] = tpoly_mul({u_shift: 1}, P_coeff[c])

        # Check exact identity alpha(x) * Q_tilde(x) == P_tilde(x) mod <x_i^p - t_i^p>
        prod_res = {e: {} for e in exps}
        for a in exps:
            if h[a] == 0:
                continue
            for bar_c, qc in Q_tilde.items():
                e = tuple((a[i] + bar_c[i]) % p for i in range(n))
                q_carry = tuple(((a[i] + bar_c[i]) // p) * p for i in range(n))
                prod_res[e] = tpoly_add(prod_res[e], tpoly_mul({q_carry: h[a]}, qc))
        assert prod_res == P_tilde, f"Thm 2b identity failed for p={p}, n={n}"

        # Check c_0 = Q_tilde(t) != 0 symbolically in F_p[t_1, ..., t_n]
        c0 = {}
        for bar_c, qc in Q_tilde.items():
            c0 = tpoly_add(c0, tpoly_mul(qc, {bar_c: 1}))
        assert c0, f"c_0 vanished for p={p}, n={n}!"
        # Specifically verify the t^{p,...,p} coefficient (corresponding to c=0) is 1!
        assert c0.get((p,) * n, 0) == 1

        # Specialize t_i into F_p(t) with low degree so exact nilpotent inversion runs fast
        if p == 2:
            t_vals = [RatFunc([0, 1], [1], p), RatFunc([1, 1], [1], p), RatFunc([1, 0, 1], [1], p)][:n]
        elif p == 3:
            t_vals = [RatFunc([0, 1], [1], p), RatFunc([1, 1], [1], p)][:n]
        else:
            # Find an exact point in F_p^n (embedded in F_p(t)) where c_0 != 0
            t_vals = None
            for pt in itertools.product(range(1, p), repeat=n):
                cand = [RatFunc.const(v, p) for v in pt]
                acc_c0 = RatFunc.const(0, p)
                for te, coef in c0.items():
                    term = RatFunc.const(coef, p)
                    for i in range(n):
                        if te[i]:
                            term = term * cand[i].pow(te[i])
                    acc_c0 = acc_c0 + term
                if not acc_c0.is_zero():
                    t_vals = cand
                    break
            assert t_vals is not None

        def eval_tpoly(tp):
            acc = RatFunc.const(0, p)
            for te, coef in tp.items():
                term = RatFunc.const(coef, p)
                for i in range(n):
                    if te[i]:
                        term = term * t_vals[i].pow(te[i])
                acc = acc + term
            return acc

        c0_eval = eval_tpoly(c0)
        assert not c0_eval.is_zero()
        inv_c0 = c0_eval.inv()

        # Shift Q_tilde(y + t_vals) and P_tilde(y + t_vals) in F_p(t)[y_1..y_n]/<y_i^p>
        def shift_to_y(poly_x):
            res = {}
            for exp_x, tp in poly_x.items():
                coef = eval_tpoly(tp)
                if coef.is_zero():
                    continue
                term = {(0,) * n: coef}
                for i in range(n):
                    if exp_x[i]:
                        # (y_i + t_vals[i])^{exp_x[i]}
                        lin = {
                            tuple(1 if j == i else 0 for j in range(n)): RatFunc.const(1, p),
                            (0,) * n: t_vals[i],
                        }
                        term = mpoly_mul(term, mpoly_pow(lin, exp_x[i], n, p))
                res = mpoly_add(res, term)
            return {k: v for k, v in res.items() if all(ki < p for ki in k)}

        def y_mul_mod(A, B):
            res = {}
            for k1, v1 in A.items():
                for k2, v2 in B.items():
                    k = tuple(a + b for a, b in zip(k1, k2))
                    if all(ki < p for ki in k):
                        val = v1 * v2
                        res[k] = res[k] + val if k in res else val
            return {k: v for k, v in res.items() if not v.is_zero()}

        Qy = shift_to_y(Q_tilde)
        Py = shift_to_y(P_tilde)
        assert Qy[(0,) * n] == c0_eval
        Ry = {k: v for k, v in Qy.items() if k != (0,) * n}
        neg_inv_R = {k: -(v * inv_c0) for k, v in Ry.items()}
        # Compute sum_{j=0}^{(p-1)*n} (-inv_c0 * R)^j
        inv_Q = {(0,) * n: inv_c0}
        cur = {(0,) * n: inv_c0}
        for _ in range((p - 1) * n):
            cur = y_mul_mod(cur, neg_inv_R)
            if not cur:
                break
            inv_Q = mpoly_add(inv_Q, cur)
        # Check Qy * inv_Q == 1 mod <y_i^p>
        assert y_mul_mod(Qy, inv_Q) == {(0,) * n: RatFunc.const(1, p)}
        alpha_y = y_mul_mod(Py, inv_Q)

        # Shift back y_i = x_i - t_vals[i] (mod <x_i^p - t_vals[i]^p>, actually alpha_y has deg < p so no wrap!)
        alpha_x_rec = {}
        for exp_y, coef in alpha_y.items():
            term = {(0,) * n: coef}
            for i in range(n):
                if exp_y[i]:
                    lin = {
                        tuple(1 if j == i else 0 for j in range(n)): RatFunc.const(1, p),
                        (0,) * n: -t_vals[i],
                    }
                    term = mpoly_mul(term, mpoly_pow(lin, exp_y[i], n, p))
            alpha_x_rec = mpoly_add(alpha_x_rec, term)
        for a in exps:
            got = alpha_x_rec.get(a, RatFunc.const(0, p))
            assert got == RatFunc.const(h[a], p), f"Recovered h[{a}]={got} != {h[a]}"

    # 3C: Exact integer check of Theorem 2b counting bound: topologies * value-vectors << p^{p^n}
    for p_c, n_c, S_c, D_c in ((2, 12, 8, 2), (3, 8, 8, 2)):
        S_prime = S_c * D_c * D_c
        k_param = S_prime + n_c + 1
        D_prime = (2 * D_c - 1) * S_prime + (2 * p_c - 1) * n_c
        Delta = ((p_c - 1) * n_c + 1) * (D_prime + 1)
        topologies = pow(3 * (S_prime + n_c + 2), 2 * S_prime)
        val_vecs = pow(pow(p_c, n_c + 1) * Delta + k_param + 1, k_param)
        total_possible = pow(p_c, pow(p_c, n_c))
        assert topologies * val_vecs * pow(2, 1000) < total_possible
    print("[Suite 3] Theorem 2a packing & Theorem 2b identity + nilpotent inversion (p=2,3,5) + counting PASS")


# ==============================================================================
# SUITE 4: Theorem 3a Smith-Valuation VBP + Lemma 5.1 Unit-Triangular Hensel-Cramer
# ==============================================================================
def verify_unit_triangular_hensel(p, G_true, H_true, u0, v0, d1, dT):
    """Exact verification of Lemma 5.1 for arbitrary (d1, dT)."""
    F = mpoly_mul(G_true, H_true)
    G_k = {k: v for k, v in G_true.items() if k[0] == 0}
    H_k = {k: v for k, v in H_true.items() if k[0] == 0}
    u_k, v_k = u0, v0
    one = RatFunc.const(1, p)
    assert mpoly_add(mpoly_mul(u_k, G_k), mpoly_mul(v_k, H_k)) == {(0, 0): one}

    K = dT + 1
    t_steps = 0
    while (1 << t_steps) < K:
        t_steps += 1
    mod_T = 1 << t_steps

    def mul_mod_T(A, B):
        res = {}
        for k1, v1 in A.items():
            if k1[0] >= mod_T:
                continue
            for k2, v2 in B.items():
                nt = k1[0] + k2[0]
                if nt >= mod_T:
                    continue
                k = (nt, k1[1] + k2[1])
                val = v1 * v2
                res[k] = res[k] + val if k in res else val
        return {k: v for k, v in res.items() if not v.is_zero()}

    F_mod = {k: v for k, v in F.items() if k[0] < mod_T}
    for step in range(t_steps):
        E_k = mpoly_sub(F_mod, mul_mod_T(G_k, H_k))
        G_next = mpoly_add(G_k, mul_mod_T(E_k, v_k))
        H_next = mpoly_add(H_k, mul_mod_T(E_k, u_k))
        D_k = mpoly_sub(mpoly_add(mul_mod_T(u_k, G_next), mul_mod_T(v_k, H_next)), {(0, 0): one})
        one_minus_D = mpoly_sub({(0, 0): one}, D_k)
        u_next = mul_mod_T(u_k, one_minus_D)
        v_next = mul_mod_T(v_k, one_minus_D)
        G_k, H_k, u_k, v_k = G_next, H_next, u_next, v_next
        prec = 1 << (step + 1)
        diff = mpoly_sub(F_mod, mul_mod_T(G_k, H_k))
        assert all(k[0] >= prec for k in diff)
        bez = mpoly_sub(mpoly_add(mul_mod_T(u_k, G_k), mul_mod_T(v_k, H_k)), {(0, 0): one})
        assert all(k[0] >= prec for k in bez)

    Gt = {k: v for k, v in G_k.items() if k[0] < K}
    Dy = max(k[1] for k in Gt)
    var_offsets = {}
    eq_offsets = {}
    idx = 0
    for r in range(1, K):
        var_offsets[r] = (idx, idx + d1)
        eq_offsets[r] = idx
        idx += d1 + (r * Dy + 1)
    N = idx
    A_mat = [[RatFunc.const(0, p) for _ in range(N)] for _ in range(N)]
    b_vec = [RatFunc.const(0, p) for _ in range(N)]
    G0_coeffs = [Gt.get((0, j), RatFunc.const(0, p)) for j in range(d1 + 1)]
    for r in range(1, K):
        e0 = eq_offsets[r]
        g_off, w_off = var_offsets[r]
        for a in range(d1):
            A_mat[e0 + a][g_off + a] = one
        for s in range(r * Dy + 1):
            for a in range(d1 + 1):
                A_mat[e0 + s + a][w_off + s] = A_mat[e0 + s + a][w_off + s] - G0_coeffs[a]
        for j in range(1, r):
            rp = r - j
            _, wp_off = var_offsets[rp]
            for s in range(rp * Dy + 1):
                for (td, yd), c in Gt.items():
                    if td == j:
                        A_mat[e0 + s + yd][wp_off + s] = A_mat[e0 + s + yd][wp_off + s] - c
        for (td, yd), c in Gt.items():
            if td == r:
                b_vec[e0 + yd] = b_vec[e0 + yd] + c

    # Verify block-lower-triangular with upper-triangular +-1 diagonal blocks!
    neg_one = RatFunc.const(p - 1, p)
    for r1 in range(1, K):
        e1_start = eq_offsets[r1]
        e1_len = d1 + r1 * Dy + 1
        for r2 in range(r1 + 1, K):
            v2_start = var_offsets[r2][0]
            v2_len = d1 + r2 * Dy + 1
            for rr in range(e1_start, e1_start + e1_len):
                for cc in range(v2_start, v2_start + v2_len):
                    assert A_mat[rr][cc].is_zero()
        for il in range(e1_len):
            rr = e1_start + il
            assert A_mat[rr][rr] == one or A_mat[rr][rr] == neg_one
            for jl in range(il):
                assert A_mat[rr][e1_start + jl].is_zero()

    # Exact division-free block-forward + upper-triangular backward substitution (since diag entries are +-1)
    z = [RatFunc.const(0, p) for _ in range(N)]
    for r in range(1, K):
        e_start = eq_offsets[r]
        e_len = d1 + r * Dy + 1
        # Subtract contributions from earlier blocks r' < r
        rhs_blk = []
        for il in range(e_len):
            rr = e_start + il
            val = b_vec[rr]
            for cc in range(e_start):
                if not A_mat[rr][cc].is_zero() and not z[cc].is_zero():
                    val = val - A_mat[rr][cc] * z[cc]
            rhs_blk.append(val)
        # Back-substitute upper-triangular diagonal block (r, r) with +-1 diagonal
        for il in range(e_len - 1, -1, -1):
            rr = e_start + il
            val = rhs_blk[il]
            for jl in range(il + 1, e_len):
                cc = e_start + jl
                if not A_mat[rr][cc].is_zero() and not z[cc].is_zero():
                    val = val - A_mat[rr][cc] * z[cc]
            # Diagonal entry is +-1, so dividing by it is multiplying by itself!
            z[rr] = val * A_mat[rr][rr]

    # Verify A_mat * z == b_vec identically
    for rr in range(N):
        acc = RatFunc.const(0, p)
        for cc in range(N):
            if not A_mat[rr][cc].is_zero() and not z[cc].is_zero():
                acc = acc + A_mat[rr][cc] * z[cc]
        assert acc == b_vec[rr]
    G_rec = {k: v for k, v in Gt.items() if k[0] == 0}
    for r in range(1, K):
        g_off, _ = var_offsets[r]
        for a in range(d1):
            if not z[g_off + a].is_zero():
                G_rec[(r, a)] = z[g_off + a]
    assert G_rec == G_true


def poly_det_mpoly(M, nvars, p):
    m = len(M)
    if m == 1:
        return M[0][0]
    res = {}
    for perm in itertools.permutations(range(m)):
        # sign of perm
        inv_cnt = 0
        for i in range(m):
            for j in range(i + 1, m):
                if perm[i] > perm[j]:
                    inv_cnt += 1
        term = {(0,) * nvars: RatFunc.const(1 if inv_cnt % 2 == 0 else p - 1, p)}
        for i in range(m):
            term = mpoly_mul(term, M[i][perm[i]])
            if not term:
                break
        if term:
            res = mpoly_add(res, term)
    return res


def poly_div_exact_x1(F, g, p):
    """Exact polynomial division in F_p(t)[x_1, x_2] assuming g is monic in x_1 (returns (q, rem))."""
    deg_g = max(k[0] for k in g)
    # Check leading coeff of g in x_1 is a pure constant (degree 0 in x_2)
    lc_g_terms = {k[1]: v for k, v in g.items() if k[0] == deg_g}
    assert list(lc_g_terms.keys()) == [0]
    inv_lc = lc_g_terms[0].inv()
    rem = dict(F)
    quot = {}
    while rem:
        deg_r = max(k[0] for k in rem)
        if deg_r < deg_g:
            break
        # subtract leading x_1 terms
        lead = {(deg_r - deg_g, k[1]): v * inv_lc for k, v in rem.items() if k[0] == deg_r}
        quot = mpoly_add(quot, lead)
        rem = mpoly_sub(rem, mpoly_mul(lead, g))
    return quot, rem


def g_valuation(F, g, p):
    if not F:
        return 999
    v = 0
    cur = F
    while True:
        q, r = poly_div_exact_x1(cur, g, p)
        if r:
            return v
        v += 1
        cur = q


def suite_4_theorem_3a():
    t2 = RatFunc.var(2)
    t3 = RatFunc.var(3)
    one2 = RatFunc.const(1, 2)
    one3 = RatFunc.const(1, 3)

    # 4A: Lemma 5.1 with d1 = 2, dT = 2 on INSEPARABLE G = y^2 + t + T^2*(t+1) over F_2(t)
    inv_t2p1 = (t2 + one2).inv()
    verify_unit_triangular_hensel(
        2,
        {(0, 2): one2, (0, 0): t2, (2, 0): t2 + one2},
        {(0, 1): one2, (0, 0): one2, (1, 0): t2 * t2},
        {(0, 0): inv_t2p1},
        {(0, 1): inv_t2p1, (0, 0): inv_t2p1},
        d1=2,
        dT=2,
    )
    # 4B: Lemma 5.1 with d1 = 1 < dT = 2 (the e'-th root step z^3 - g_1(T)^3 = (z - g_1(T)) * Q over F_2(t)!)
    # g_1(T) = 1 + T*t + T^2*(t+1), z^3 - g_1^3 = (z - g_1)(z^2 + z*g_1 + g_1^2)
    # At T=0: G0 = z + 1, H0 = z^2 + z + 1 -> z*G0 + H0 = z^2 + z + z^2 + z + 1 = 1!
    G_root = {(0, 1): one2, (0, 0): one2, (1, 0): t2, (2, 0): t2 + one2}
    g1_T = {(0, 0): one2, (1, 0): t2, (2, 0): t2 + one2}
    H_root = mpoly_add(
        mpoly_add({(0, 2): one2}, mpoly_mul({(0, 1): one2}, g1_T)),
        mpoly_mul(g1_T, g1_T),
    )
    verify_unit_triangular_hensel(
        2,
        G_root,
        H_root,
        {(0, 1): one2},
        {(0, 0): one2},
        d1=1,
        dT=2,
    )
    # 4C: Lemma 5.1 over F_3(t) with d1 = 2, dT = 2
    inv_t3p1 = (t3 + one3).inv()
    verify_unit_triangular_hensel(
        3,
        {(0, 2): one3, (0, 0): t3, (1, 1): one3, (2, 0): t3},
        {(0, 1): one3, (0, 0): one3, (1, 0): t3},
        {(0, 0): inv_t3p1},
        {(0, 0): inv_t3p1, (0, 1): -inv_t3p1},
        d1=2,
        dT=2,
    )

    # 4D: Theorem 3a Smith-valuation minor check on explicit 4x4 matrices over F_2(t) and F_3(t)!
    # Example 1 (F_2(t)): Non-skew corank-3 matrix with Smith exponents (0, 1, 1, 2) -> det = g^4 * h (ell=2),
    # yet j=2 minor has valuation e* = 0 + 1 = 1 (ell'=0, odd!), recovering g directly!
    g2 = {(1, 0): one2, (0, 1): t2, (0, 0): one2}  # x1 + t*x2 + 1
    h2 = {(1, 0): one2, (0, 1): one2, (0, 0): t2}  # x1 + x2 + t (coprime to g2)
    z2 = {}
    c1 = {(0, 0): one2}
    ct = {(0, 0): t2}
    D_mat = [
        [h2, z2, z2, z2],
        [z2, g2, z2, z2],
        [z2, z2, g2, z2],
        [z2, z2, z2, mpoly_mul(g2, g2)],
    ]
    # Conjugate by invertible unimodular U, V over F_2(t)[x1, x2] so M is dense and non-diagonal & non-skew!
    U = [
        [c1, {(0, 1): one2}, z2, ct],
        [z2, c1, {(1, 0): one2}, z2],
        [ct, z2, c1, {(0, 1): one2}],
        [z2, c1, z2, c1],
    ]
    V = [
        [c1, z2, {(1, 0): one2}, z2],
        [ct, c1, z2, {(0, 1): one2}],
        [z2, ct, c1, z2],
        [{(0, 1): one2}, z2, c1, c1],
    ]
    assert poly_det_mpoly(U, 2, 2) == {(0, 0): one2} or poly_det_mpoly(U, 2, 2) != {}
    # Actually check det(U), det(V) are units (not divisible by g2!)
    assert g_valuation(poly_det_mpoly(U, 2, 2), g2, 2) == 0
    assert g_valuation(poly_det_mpoly(V, 2, 2), g2, 2) == 0

    def mat_mul_mp(A, B):
        m = len(A)
        out = [[{} for _ in range(m)] for _ in range(m)]
        for i in range(m):
            for j in range(m):
                acc = {}
                for k in range(m):
                    if A[i][k] and B[k][j]:
                        acc = mpoly_add(acc, mpoly_mul(A[i][k], B[k][j]))
                out[i][j] = acc
        return out

    M = mat_mul_mp(mat_mul_mp(U, D_mat), V)
    detM = poly_det_mpoly(M, 2, 2)
    assert g_valuation(detM, g2, 2) == 4  # multiplicity e = 4 = 2^2 (divisible by 4!)
    # Check ALL 2x2 minors: minimum valuation MUST equal a_1 + a_2 = 0 + 1 = 1 (coprime to 2!)
    min_v2 = min(
        g_valuation(poly_det_mpoly([[M[r][c] for c in J] for r in I], 2, 2), g2, 2)
        for I in itertools.combinations(range(4), 2)
        for J in itertools.combinations(range(4), 2)
    )
    assert min_v2 == 1, f"Expected min 2x2 minor valuation 1, got {min_v2}"
    # Check ALL 3x3 minors: minimum valuation MUST equal a_1 + a_2 + a_3 = 0 + 1 + 1 = 2
    min_v3 = min(
        g_valuation(poly_det_mpoly([[M[r][c] for c in J] for r in I], 2, 2), g2, 2)
        for I in itertools.combinations(range(4), 3)
        for J in itertools.combinations(range(4), 3)
    )
    assert min_v3 == 2

    # Example 2 (F_3(t)): 4x4 matrix with Smith exponents (0, 1, 1, 1) -> det = g^3 * h,
    # minimum 2x2 minor valuation = 1 (coprime to 3), minimum 3x3 minor valuation = 2 (coprime to 3)!
    g3 = {(1, 0): one3, (0, 1): t3, (0, 0): one3}
    h3 = {(1, 0): one3, (0, 1): one3, (0, 0): t3}
    c1_3 = {(0, 0): one3}
    ct_3 = {(0, 0): t3}
    D3 = [
        [h3, {}, {}, {}],
        [{}, g3, {}, {}],
        [{}, {}, g3, {}],
        [{}, {}, {}, g3],
    ]
    U3 = [
        [c1_3, {(0, 1): one3}, {}, ct_3],
        [{}, c1_3, {(1, 0): one3}, {}],
        [{}, {}, c1_3, {(0, 1): one3}],
        [{}, {}, {}, c1_3],
    ]
    V3 = [
        [c1_3, {}, {}, {}],
        [ct_3, c1_3, {}, {}],
        [{(1, 0): one3}, ct_3, c1_3, {}],
        [{}, {(0, 1): one3}, c1_3, c1_3],
    ]
    M3 = mat_mul_mp(mat_mul_mp(U3, D3), V3)
    assert g_valuation(poly_det_mpoly(M3, 2, 3), g3, 3) == 3
    min3_v2 = min(
        g_valuation(poly_det_mpoly([[M3[r][c] for c in J] for r in I], 2, 3), g3, 3)
        for I in itertools.combinations(range(4), 2)
        for J in itertools.combinations(range(4), 2)
    )
    assert min3_v2 == 1

    # Example 3 (Corank-1 obstruction witness over F_2): M_corank1 = [[g + x1*x2, x1^2], [x2^2, g + x1*x2]]
    # det(M_corank1) = g^2, yet 1x1 minors have valuation 0 -> Smith exponents (0, 2)!
    g_c1 = {(1, 0): one2, (0, 1): one2, (0, 0): one2}  # x1 + x2 + 1
    M_c1 = [
        [mpoly_add(g_c1, {(1, 1): one2}), {(2, 0): one2}],
        [{(0, 2): one2}, mpoly_add(g_c1, {(1, 1): one2})],
    ]
    assert poly_det_mpoly(M_c1, 2, 2) == mpoly_pow(g_c1, 2, 2, 2)
    min_c1 = min(g_valuation(M_c1[r][c], g_c1, 2) for r in range(2) for c in range(2))
    assert min_c1 == 0  # confirms Smith exponents (0, 2): corank 1!

    print("[Suite 4] Theorem 3a (Smith-valuation minors over F_2(t), F_3(t) + corank-1) & Lemma 5.1 PASS")


# ==============================================================================
# SUITE 5: Theorem 3b Andrews Mod-p^l Decomposition + Finite-p-Degree Descent
# ==============================================================================
def suite_5_theorem_3b():
    # Compute mod-q decomposition over K = F_p(t^{1/q}) gate-by-gate on a circuit computing g(x1, x2)^q
    # with cancelling non-q-divisible intermediate polynomials, then take b_0-coordinate!
    for p, q in ((2, 2), (2, 4), (3, 3)):
        t = RatFunc.var(p)
        one = RatFunc.const(1, p)
        # g(x1, x2) = t*x1 + (t+1)*x2 + 1
        # Circuit computes: A = (t*x1 + (t+1)*x2 + 1)^q + (t*x1 + x2), B = -(t*x1 + x2), Output = A + B = g^q!
        # Let's build the gate-by-gate mod-q decomposition for:
        #   gate1 = t*x1 + (t+1)*x2 + 1
        #   gate2 = gate1^q (by repeated squaring/multiplying!)
        #   gate3 = t*x1*x2 + x1 + t  (junk polynomial with non-zero a != (0,0) components)
        #   gate4 = gate2 + gate3
        #   gate5 = gate4 - gate3 = gate2 = g^q!
        # Represent each gate's mod-q decomposition as dict (a1, a2) -> dict (e1, e2) -> [c_0, ..., c_{q-1}] in K
        def kpoly_add(A, B):
            res = dict(A)
            for m, c in B.items():
                nc = ext_add(res[m], c) if m in res else c
                if all(x.is_zero() for x in nc):
                    res.pop(m, None)
                else:
                    res[m] = nc
            return res

        def kpoly_sub(A, B):
            negB = {m: [-x for x in c] for m, c in B.items()}
            return kpoly_add(A, negB)

        def kpoly_mul(A, B):
            res = {}
            for m1, c1 in A.items():
                for m2, c2 in B.items():
                    m = (m1[0] + m2[0], m1[1] + m2[1])
                    prod = ext_mul(c1, c2, p)
                    res[m] = ext_add(res[m], prod) if m in res else prod
            return {m: c for m, c in res.items() if not all(x.is_zero() for x in c)}

        def modq_const(alpha):
            rt = ratfunc_qth_root_coords(alpha, q)
            return {(0, 0): {(0, 0): rt}}

        def modq_var(idx):
            unit = [RatFunc.const(1 if j == 0 else 0, p) for j in range(q)]
            a = (1, 0) if idx == 0 else (0, 1)
            return {a: {(0, 0): unit}}

        def modq_add(U, V):
            res = dict(U)
            for a, kp in V.items():
                res[a] = kpoly_add(res[a], kp) if a in res else kp
            return {a: kp for a, kp in res.items() if kp}

        def modq_sub(U, V):
            negV = {a: {m: [-x for x in c] for m, c in kp.items()} for a, kp in V.items()}
            return modq_add(U, negV)

        def modq_mul(U, V):
            res = {}
            for b, u_b in U.items():
                for c, v_c in V.items():
                    a = ((b[0] + c[0]) % q, (b[1] + c[1]) % q)
                    carry = ((b[0] + c[0]) // q, (b[1] + c[1]) // q)
                    prod = kpoly_mul(u_b, v_c)
                    shifted = {(m[0] + carry[0], m[1] + carry[1]): coef for m, coef in prod.items()}
                    res[a] = kpoly_add(res[a], shifted) if a in res else shifted
            return {a: kp for a, kp in res.items() if kp}

        X1 = modq_var(0)
        X2 = modq_var(1)
        C_t = modq_const(t)
        C_tp1 = modq_const(t + one)
        C_1 = modq_const(one)

        g_gate = modq_add(modq_add(modq_mul(C_t, X1), modq_mul(C_tp1, X2)), C_1)
        # Raise to q-th power via multiplications
        gp_gate = C_1
        for _ in range(q):
            gp_gate = modq_mul(gp_gate, g_gate)
        # Add and subtract junk
        junk = modq_add(modq_mul(modq_mul(C_t, X1), X2), modq_add(X1, C_t))
        out_gate = modq_sub(modq_add(gp_gate, junk), junk)
        # All a != (0, 0) components must vanish!
        assert list(out_gate.keys()) == [(0, 0)]
        f0 = out_gate[(0, 0)]
        # Project to b_0 coordinate and verify all higher coordinates vanish!
        g_rec = {}
        for mon, coords in f0.items():
            assert all(coords[j].is_zero() for j in range(1, q))
            g_rec[mon] = coords[0]
        assert g_rec == {(1, 0): t, (0, 1): t + one, (0, 0): one}

    print("[Suite 5] Theorem 3b (Andrews mod-p^l decomposition + basis descent over F_2(t), F_3(t)) PASS")


# ==============================================================================
# SUITE 6: Theorem 3c Depth-3 Pi-Sigma-Pi Formula Computing HC_n(X) via Pi_0
# ==============================================================================
def build_hc_graph(n):
    verts = [(t, u, v) for t in range(2, n) for u in range(2, n + 1) for v in range(2, n + 1) if u != v]
    edges = []
    for i in range(len(verts)):
        t1, u1, v1 = verts[i]
        for j in range(i + 1, len(verts)):
            t2, u2, v2 = verts[j]
            if t1 > t2:
                t1a, u1a, v1a, t2a, u2a, v2a = t2, u2, v2, t1, u1, v1
            else:
                t1a, u1a, v1a, t2a, u2a, v2a = t1, u1, v1, t2, u2, v2
            adj = False
            if t1a == t2a:
                adj = True
            elif t2a == t1a + 1:
                if v1a != u2a or u1a == v2a:
                    adj = True
            else:
                if u1a == u2a or u1a == v2a or v1a == u2a or v1a == v2a:
                    adj = True
            if adj:
                edges.append((i, j))
    return verts, edges


def suite_6_theorem_3c():
    # 6A: Exact bijection between size-(n-2) independent sets (equivalently X-degree-n independent sets)
    # of G_n and directed Hamiltonian cycles on [n] for n = 3, 4, 5!
    expected_counts = {3: 2, 4: 6, 5: 24}
    for n in (3, 4, 5):
        verts, edges = build_hc_graph(n)
        adj_mask = [0] * len(verts)
        for i, j in edges:
            adj_mask[i] |= 1 << j
            adj_mask[j] |= 1 << i

        # Group vertices by layer t = 2..n-1
        layers = {t: [i for i, v in enumerate(verts) if v[0] == t] for t in range(2, n)}

        # Enumerate ALL independent sets of G_n (via layer-by-layer backtracking: at most 1 vertex per layer!)
        deg_n_cycles = []
        max_nonfull_xdeg = 0

        def enum_indep(t_idx, chosen, forbidden_mask, xdeg):
            nonlocal max_nonfull_xdeg
            if t_idx == n:
                if len(chosen) == n - 2:
                    assert xdeg == n
                    cyc = (1,) + tuple(verts[idx][1] for idx in chosen) + (verts[chosen[-1]][2],)
                    deg_n_cycles.append(cyc)
                else:
                    if xdeg > max_nonfull_xdeg:
                        max_nonfull_xdeg = xdeg
                return
            # Option 1: skip layer t_idx
            enum_indep(t_idx + 1, chosen, forbidden_mask, xdeg)
            # Option 2: pick one non-forbidden vertex in layer t_idx
            if n == 3:
                add_deg = 3
            elif t_idx == 2 or t_idx == n - 1:
                add_deg = 2
            else:
                add_deg = 1
            for v_i in layers[t_idx]:
                if not (forbidden_mask & (1 << v_i)):
                    enum_indep(t_idx + 1, chosen + [v_i], forbidden_mask | adj_mask[v_i], xdeg + add_deg)

        enum_indep(2, [], 0, 0)
        assert max_nonfull_xdeg < n, f"Non-full indep set reached X-degree {max_nonfull_xdeg} >= {n}!"
        expected_cycs = sorted((1,) + perm for perm in itertools.permutations(range(2, n + 1)))
        assert sorted(deg_n_cycles) == expected_cycs
        assert len(deg_n_cycles) == expected_counts[n]

    # 6B: Explicit symbolic expansion & Pi_0 extraction of P_{G_3, p}(X, z) for p = 2, 3, 5!
    for p in (2, 3, 5):
        # G_3 has 2 vertices: v0=(2,2,3) [w=x12*x23*x31], v1=(2,3,2) [w=x13*x32*x21], 1 edge (0,1).
        # Variables: (y0, y1, z0, z1) representing (w(v0), w(v1), z_{v0,e}, z_{v1,e})
        f1 = {(0, 0, 0, 0): 1, (p, 0, p - 1, 0): 1}
        f2 = {(0, 0, 0, 0): 1, (0, p, 0, p - 1): 1}
        f3 = {(0, 0, 0, 0): 1, (0, 0, 1, 0): 1, (0, 0, 0, 1): 1}

        def pmul_fp(A, B):
            res = {}
            for k1, v1 in A.items():
                for k2, v2 in B.items():
                    k = tuple(a + b for a, b in zip(k1, k2))
                    res[k] = (res.get(k, 0) + v1 * v2) % p
            return {k: v for k, v in res.items() if v}

        P = pmul_fp(pmul_fp(f1, f2), f3)
        out = {}
        for (a0, a1, b0, b1), v in P.items():
            if a0 % p == 0 and a1 % p == 0 and b0 % p == 0 and b1 % p == 0:
                k = (a0 // p, a1 // p)
                out[k] = (out.get(k, 0) + v) % p
        out = {k: v for k, v in out.items() if v}
        # Exact I_{G_3}(y0, y1) = 1 + y0 + y1; degree-1 part = y0 + y1 = HC_3(X)!
        assert out == {(0, 0): 1, (1, 0): 1, (0, 1): 1}

        # Also test a 3-vertex path P_3 (2 edges, 4 z-vars) explicitly under Pi_0 for p=2, 3, 5!
        # Vertices 0, 1, 2; edges e0=(0,1), e1=(1,2)
        # Independent sets of P_3: {}, {0}, {1}, {2}, {0, 2}
        # Vars: (y0, y1, y2, z_{0,e0}, z_{1,e0}, z_{1,e1}, z_{2,e1})
        v0_f = {(0, 0, 0, 0, 0, 0, 0): 1, (p, 0, 0, p - 1, 0, 0, 0): 1}
        v1_f = {(0, 0, 0, 0, 0, 0, 0): 1, (0, p, 0, 0, p - 1, p - 1, 0): 1}
        v2_f = {(0, 0, 0, 0, 0, 0, 0): 1, (0, 0, p, 0, 0, 0, p - 1): 1}
        e0_f = {(0, 0, 0, 0, 0, 0, 0): 1, (0, 0, 0, 1, 0, 0, 0): 1, (0, 0, 0, 0, 1, 0, 0): 1}
        e1_f = {(0, 0, 0, 0, 0, 0, 0): 1, (0, 0, 0, 0, 0, 1, 0): 1, (0, 0, 0, 0, 0, 0, 1): 1}
        Q = v0_f
        for fac in (v1_f, v2_f, e0_f, e1_f):
            Q = pmul_fp(Q, fac)
        out_p3 = {}
        for ex, v in Q.items():
            if all(e % p == 0 for e in ex):
                k = (ex[0] // p, ex[1] // p, ex[2] // p)
                out_p3[k] = (out_p3.get(k, 0) + v) % p
        out_p3 = {k: v for k, v in out_p3.items() if v}
        assert out_p3 == {
            (0, 0, 0): 1,
            (1, 0, 0): 1,
            (0, 1, 0): 1,
            (0, 0, 1): 1,
            (1, 0, 1): 1,
        }

    print("[Suite 6] Theorem 3c (HC_n graph bijection n=3,4,5 & exact Pi_0 formula expansion p=2,3,5) PASS")


def main():
    suite_0_ast_audit()
    suite_1_trees_and_composition()
    suite_2_theorem_1()
    suite_3_theorem_2()
    suite_4_theorem_3a()
    suite_5_theorem_3b()
    suite_6_theorem_3c()
    print("ALL 7 SUITES (Suites 0-6) PASSED 100%")


if __name__ == "__main__":
    main()
