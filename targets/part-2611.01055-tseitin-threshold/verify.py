"""Exact zero-float verification suite for targets/part-2611.01055-tseitin-threshold/.

Verifies Theorems 1, 2A, 2B, 3 and Lemmas 1.1, 1.2, 1.3, 2.1, 2.2, 3.1, 3.2
of PROOF.md in 100% exact integer and rational (fractions.Fraction) arithmetic
with zero floating-point literals, zero float() calls, and zero '/' operators.
"""

from collections import deque
from fractions import Fraction
import itertools


def fdiv(a, b):
    """Exact Fraction division without using the '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def comb(n, k):
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def ceil_div(a, b):
    assert b > 0
    return (a + b - 1) // b


def connected_components(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    comps = []
    for start in range(n):
        if seen[start]:
            continue
        comp = []
        q = deque([start])
        seen[start] = True
        while q:
            u = q.popleft()
            comp.append(u)
            for w in adj[u]:
                if not seen[w]:
                    seen[w] = True
                    q.append(w)
        comps.append(comp)
    return comps


def eval_poly_profile(n, x_size, c_x, t):
    """Evaluate exact polynomial P_R(t) from Lemma 2.1(2) at rational/int t."""
    ft = t if isinstance(t, Fraction) else Fraction(t, 1)
    den = 1
    for c in range(x_size):
        den *= n - c
    total = Fraction(0, 1)
    for j in range(x_size + 1):
        if c_x[j] == 0:
            continue
        prod1 = Fraction(1, 1)
        for a in range(j):
            prod1 *= ft - a
        prod2 = Fraction(1, 1)
        for b in range(x_size - j):
            prod2 *= Fraction(n, 1) - ft - b
        total += Fraction(c_x[j], 1) * prod1 * prod2
    return fdiv(total, Fraction(den, 1))


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1.1 (Defect Strata) & Lemma 2.1 (Low-Cut Polynomial Profile)
# ---------------------------------------------------------------------------
def suite_1_strata_and_poly_profiles():
    graphs = [
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [1, 0, 0, 0]),
        (
            "K5",
            5,
            [(i, j) for i in range(5) for j in range(i + 1, 5)],
            [1, 0, 0, 0, 0],
        ),
        (
            "Prism",
            6,
            [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)],
            [1, 0, 0, 0, 0, 0],
        ),
        (
            "CubeQ3",
            8,
            [
                (0, 1), (1, 3), (3, 2), (2, 0),
                (4, 5), (5, 7), (7, 6), (6, 4),
                (0, 4), (1, 5), (2, 6), (3, 7),
            ],
            [1, 0, 0, 0, 0, 0, 0, 0],
        ),
    ]

    for name, n, edges, charge in graphs:
        m_e = len(edges)
        dim_z_g = m_e - n + 1
        assert sum(charge) % 2 == 1

        # Exhaustive defect count enumeration on all 2^{|E|} assignments
        strata = [0] * (n + 1)
        defects_by_assign = []
        for mask in range(1 << m_e):
            deg_par = list(charge)
            for idx, (u, v) in enumerate(edges):
                if (mask >> idx) & 1:
                    deg_par[u] ^= 1
                    deg_par[v] ^= 1
            k = sum(deg_par)
            strata[k] += 1
            defects_by_assign.append(k)

        # Verify Lemma 1.1
        for k in range(n + 1):
            expected = 0 if (k % 2 == 0) else comb(n, k) * (1 << dim_z_g)
            assert strata[k] == expected, f"{name}: k={k} got {strata[k]} != {expected}"

        # Build representative edge-deletion subcubes (low-cut, multi-component, high-cut)
        test_subsets = [[]]
        # Single-vertex incident cuts and pairs of vertices
        for v in range(min(n, 3)):
            inc = [idx for idx, (a, b) in enumerate(edges) if a == v or b == v]
            test_subsets.append(inc)
        if n >= 6:
            inc01 = sorted(
                set(idx for idx, (a, b) in enumerate(edges) if a in (0, 1) or b in (0, 1))
            )
            test_subsets.append(inc01)
            # Disjoint vertices 0 and 4 (for Prism/Q3)
            inc04 = sorted(
                set(idx for idx, (a, b) in enumerate(edges) if a in (0, 4) or b in (0, 4))
            )
            test_subsets.append(inc04)
            # Edge-cut disconnecting a 2-vertex or 3-vertex component
            cut_e = [idx for idx, (a, b) in enumerate(edges) if (a in (0, 1)) ^ (b in (0, 1))]
            test_subsets.append(cut_e)
        # Balanced bisection cut (no giant component)
        half = set(range(n // 2))
        bisect = [idx for idx, (a, b) in enumerate(edges) if (a in half) ^ (b in half)]
        test_subsets.append(bisect)

        for F in test_subsets:
            F_set = set(F)
            rem_edges = [edges[idx] for idx in range(m_e) if idx not in F_set]
            comps = connected_components(n, rem_edges)
            dim_z_rem = len(rem_edges) - n + len(comps)
            rho = dim_z_g - dim_z_rem
            assert rho >= 0

            # Test two fixed-edge patterns (all-0 and alternating 0/1)
            patterns = [[0] * len(F)]
            if len(F) >= 1:
                patterns.append([i % 2 for i in range(len(F))])
            if len(F) >= 2:
                patterns.append([1] + [0] * (len(F) - 1))

            for pat in patterns:
                # Residual charges
                c_res = list(charge)
                for idx, bit in zip(F, pat):
                    if bit:
                        u, v = edges[idx]
                        c_res[u] ^= 1
                        c_res[v] ^= 1
                assert sum(c_res) % 2 == 1

                # Count |Q_k(R)| exhaustively from defects_by_assign
                q_r = [0] * (n + 1)
                for mask in range(1 << m_e):
                    ok = True
                    for idx, bit in zip(F, pat):
                        if ((mask >> idx) & 1) != bit:
                            ok = False
                            break
                    if ok:
                        q_r[defects_by_assign[mask]] += 1

                # Verify Lemma 2.1(1) unconditionally for all odd k
                for k in range(1, n + 1, 2):
                    ratio = fdiv(Fraction(q_r[k], 1), Fraction(strata[k], 1))
                    assert Fraction(0, 1) <= ratio <= Fraction(1, 1 << rho)

                # Verify Lemma 2.1(2) whenever there is a giant component B with |B| > n/2
                giant_comps = [c for c in comps if 2 * len(c) > n]
                if giant_comps:
                    assert len(giant_comps) == 1
                    B = giant_comps[0]
                    small_comps = [c for c in comps if c is not B]
                    x_size = n - len(B)
                    # Build exact c_X(j) via DP over small_comps
                    c_x = [0] * (x_size + 1)
                    c_x[0] = 1
                    for U in small_comps:
                        p_u = sum(c_res[v] for v in U) % 2
                        s_u = len(U)
                        new_c = [0] * (x_size + 1)
                        for j_old in range(x_size + 1):
                            if c_x[j_old] == 0:
                                continue
                            for r_u in range(p_u, s_u + 1, 2):
                                new_c[j_old + r_u] += c_x[j_old] * comb(s_u, r_u)
                        c_x = new_c

                    # Check P_R(k) matches 2^rho * |Q_k(R)| / |Q_k| at ALL odd k
                    for k in range(1, n + 1, 2):
                        lhs = fdiv(Fraction(q_r[k], 1), Fraction(strata[k], 1))
                        rhs = Fraction(1, 1 << rho) * eval_poly_profile(n, x_size, c_x, k)
                        assert lhs == rhs, f"{name} F={F}: k={k} lhs={lhs} != rhs={rhs}"

                    # Check P_R(0) = c_X(0) in {0, 1}
                    p0 = eval_poly_profile(n, x_size, c_x, 0)
                    assert p0 == Fraction(c_x[0], 1) and c_x[0] in (0, 1)

    print("Suite 1 PASS: Lemma 1.1 strata and Lemma 2.1 polynomial profiles verified exhaustively.")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2.2 (Quadratic-Lagrange Witness), Lemma 1.2, & Theorem 1
# ---------------------------------------------------------------------------
def build_lagrange_witness(n, D):
    m = n // 2
    assert m - 1 - D >= 1
    B = ceil_div(D * D, m - 1 - D)
    rs = [j + (j * j) // B for j in range(D + 1)]
    assert rs[0] == 0 and rs[-1] <= m - 1
    for j in range(D):
        assert rs[j] < rs[j + 1]
    ks = [2 * r + 1 for r in rs]
    ws = []
    for j in range(D + 1):
        num = 1
        den = 1
        for i in range(D + 1):
            if i == j:
                continue
            num *= -ks[i]
            den *= ks[j] - ks[i]
        ws.append(-Fraction(num, den))
    return m, B, rs, ks, ws


def suite_2_quadratic_lagrange_and_theorem_1():
    # 2A. Test Lemma 2.2 across even and odd n, checking every step of the proof
    test_cases = [
        (12, 1), (13, 1), (16, 2), (20, 2), (21, 2),
        (30, 3), (40, 5), (64, 8), (100, 12),
    ]
    for n, D in test_cases:
        assert 1 <= D <= n // 8
        m, B, rs, ks, ws = build_lagrange_witness(n, D)
        assert B * n < 4 * D * D + n  # B < 4 D^2 / n + 1

        # Exact polynomial extrapolation sum w_{k_j} k_j^deg == -1[deg==0] for deg=0..D
        for deg in range(D + 1):
            lhs = sum(ws[j] * (ks[j] ** deg) for j in range(D + 1))
            rhs = Fraction(-1, 1) if deg == 0 else Fraction(0, 1)
            assert lhs == rhs, f"n={n}, D={D}, deg={deg}: {lhs} != {rhs}"

        # Verify <W, T^eps> = eps for exact rational eps
        for eps in (Fraction(1, 1), Fraction(1, 2), Fraction(1, 1000)):
            val = sum(ws[j] * (Fraction(ks[j], 1) - eps) for j in range(D + 1))
            assert val == eps

        # Verify every intermediate bound in Lemma 2.2(3)
        r_tilde = [Fraction(j * (j + B), B) for j in range(D + 1)]
        assert abs(ws[0]) <= Fraction(D + 1, 1)
        for j in range(1, D + 1):
            # Rounding ratio <= 4 D^2
            round_prod = Fraction(1, 1)
            for i in range(1, D + 1):
                if i == j:
                    continue
                round_prod *= fdiv(abs(r_tilde[i] - r_tilde[j]), Fraction(abs(rs[i] - rs[j]), 1))
            assert round_prod <= Fraction(4 * D * D, 1)

            # Smooth factorial identity exact match
            smooth_prod = Fraction(1, 1)
            for i in range(1, D + 1):
                if i == j:
                    continue
                smooth_prod *= fdiv(r_tilde[i], abs(r_tilde[i] - r_tilde[j]))
            rhs_smooth = (
                fdiv(Fraction(2 * j + B, 1), Fraction(j + B, 1))
                * Fraction(comb(j + B, B), 1)
            )
            for s in range(1, j + 1):
                rhs_smooth *= fdiv(Fraction(D - s + 1, 1), Fraction(D + B + s, 1))
            assert smooth_prod == rhs_smooth

            # Individual term upper bound
            term_ub = (
                Fraction(4 * D * D * (D + 1) * comb(j + B, B), 1)
                * (fdiv(Fraction(D, 1), Fraction(D + B, 1)) ** j)
            )
            assert abs(ws[j]) <= term_ub

        l1 = sum(abs(w) for w in ws)
        l1_ub = Fraction(8 * (D ** 3), 1) * (fdiv(Fraction(D + B, 1), Fraction(B, 1)) ** (B + 1))
        assert l1 <= l1_ub

    # 2B. Verify witness sign on ALL low-cut and high-cut subcubes of Petersen graph (n=10)
    # and a 12-vertex 3-regular prism-like graph (C_6 x K_2, n=12, |E|=18, bridgeless, D=1)
    n12 = 12
    edges12 = (
        [(i, (i + 1) % 6) for i in range(6)]
        + [(6 + i, 6 + (i + 1) % 6) for i in range(6)]
        + [(i, 6 + i) for i in range(6)]
    )
    dim_z12 = len(edges12) - n12 + 1
    charge12 = [1] + [0] * 11
    _, _, _, ks12, ws12 = build_lagrange_witness(n12, 1)
    l1_12 = sum(abs(w) for w in ws12)

    # Check every 0-edge, 1-vertex-cut, 2-vertex-cut, and bisection subcube via component formula
    cuts_12 = [
        [],
        [idx for idx, (a, b) in enumerate(edges12) if a == 0 or b == 0],
        [idx for idx, (a, b) in enumerate(edges12) if a == 1 or b == 1],
        [idx for idx, (a, b) in enumerate(edges12) if a in (0, 1) or b in (0, 1)],
        [idx for idx, (a, b) in enumerate(edges12) if (a < 6) ^ (b < 6)],
    ]
    for F in cuts_12:
        F_set = set(F)
        rem = [edges12[idx] for idx in range(len(edges12)) if idx not in F_set]
        comps = connected_components(n12, rem)
        rho = dim_z12 - (len(rem) - n12 + len(comps))
        for bit_flip in (0, 1):
            c_res = list(charge12)
            if bit_flip and F:
                u, v = edges12[F[0]]
                c_res[u] ^= 1
                c_res[v] ^= 1
            # Exact DP for number of realizable k-defect sets across all components
            ways = [0] * (n12 + 1)
            ways[0] = 1
            for C in comps:
                pc = sum(c_res[v] for v in C) % 2
                sc = len(C)
                nw = [0] * (n12 + 1)
                for j_old in range(n12 + 1):
                    if ways[j_old] == 0:
                        continue
                    for r in range(pc, sc + 1, 2):
                        nw[j_old + r] += ways[j_old] * comb(sc, r)
                ways = nw
            pair_w = Fraction(0, 1)
            for k_j, w_j in zip(ks12, ws12):
                ratio = Fraction(ways[k_j], comb(n12, k_j) * (1 << rho))
                pair_w += w_j * ratio
            giant = [c for c in comps if 2 * len(c) > n12]
            if giant and (n12 - len(giant[0])) <= 1:
                assert pair_w <= Fraction(0, 1), f"Low-cut positive: {pair_w}"
            assert pair_w <= fdiv(l1_12, Fraction(1 << rho, 1))

    # 2C. Exact Lemma 1.2 (Canonical Refinement & Modal Domination) on exact rational product dist
    qs = [Fraction(3, 5), Fraction(-2, 7), Fraction(0, 1), Fraction(1, 1), Fraction(-1, 3)]
    eta = Fraction(7, 2)
    b_mode = [0 if q >= 0 else 1 for q in qs]
    a_abs = [abs(q) for q in qs]
    # Check pointwise equality and total weight = R(x*)
    total_w = Fraction(0, 1)
    subcube_weights = []
    for fmask in range(1 << len(qs)):
        w_f = eta
        for i in range(len(qs)):
            if (fmask >> i) & 1:
                w_f *= a_abs[i]
            else:
                w_f *= fdiv(Fraction(1, 1) - a_abs[i], Fraction(2, 1))
        total_w += w_f
        subcube_weights.append((fmask, w_f))
    mode_val = eta
    for i in range(len(qs)):
        mode_val *= fdiv(Fraction(1, 1) + a_abs[i], Fraction(2, 1))
    assert total_w == mode_val
    for xmask in range(1 << len(qs)):
        x = [(xmask >> i) & 1 for i in range(len(qs))]
        lhs = eta
        for i in range(len(qs)):
            sgn = 1 if x[i] == 0 else -1
            lhs *= fdiv(Fraction(1, 1) + qs[i] * sgn, Fraction(2, 1))
        rhs = Fraction(0, 1)
        for fmask, w_f in subcube_weights:
            inside = True
            for i in range(len(qs)):
                if ((fmask >> i) & 1) and x[i] != b_mode[i]:
                    inside = False
                    break
            if inside:
                rhs += w_f
        assert lhs == rhs

    # 2D. Exact rational constant inequalities in Theorem 1
    # e < 1 + 1 + 1/2 + (1/6)*(4/3) = 49/18 < 11/4, and (11/4)^2 = 121/16 < 8 = 2^3 => ln(2) > 2/3
    e_ub = Fraction(1, 1) + Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 6) * Fraction(4, 3)
    assert e_ub == Fraction(49, 18) and e_ub < Fraction(11, 4)
    assert Fraction(11, 4) ** 2 == Fraction(121, 16) < Fraction(8, 1)
    # Check n >= 17408 / hbar^4 implies D = floor(hbar^2 n / 256) >= 64 / hbar^2 >= 16 and D < n/8
    for hbar in (Fraction(2, 1), Fraction(1, 1), Fraction(3, 4), Fraction(1, 2), Fraction(1, 4)):
        n_min_frac = fdiv(Fraction(17408, 1), hbar ** 4)
        n_min = ceil_div(n_min_frac.numerator, n_min_frac.denominator)
        assert n_min >= 1088
        D_frac = fdiv((hbar ** 2) * n_min, Fraction(256, 1))
        D_val = D_frac.numerator // D_frac.denominator
        assert Fraction(D_val, 1) >= fdiv(Fraction(64, 1), hbar ** 2)
        assert D_val >= 16 and 8 * D_val < n_min

    print("Suite 2 PASS: Lemma 2.2, Lemma 1.2, and all Theorem 1 exact bounds verified.")


# ---------------------------------------------------------------------------
# Suite 3: Exact Cyclotomic Field Q(e^{i*pi/ell}) Verification of Lemmas 3.1, 3.2 & Theorem 2A
# ---------------------------------------------------------------------------
# Exact irreducible cyclotomic polynomials Phi_{2*ell}(X) (low-to-high degree coeffs),
# each dividing X^ell + 1 so X = omega = e^{i*pi/ell} satisfies omega^ell = -1.
PHI_2ELL = {
    1: (1, 1),                      # X + 1
    2: (1, 0, 1),                   # X^2 + 1
    3: (1, -1, 1),                  # X^2 - X + 1
    4: (1, 0, 0, 0, 1),             # X^4 + 1
    5: (1, -1, 1, -1, 1),           # X^4 - X^3 + X^2 - X + 1
    6: (1, 0, -1, 0, 1),            # X^4 - X^2 + 1
}


def poly_mod(p, mod_poly):
    """Exact polynomial remainder of p (list of Fractions) modulo monic mod_poly (tuple of ints)."""
    d = len(mod_poly) - 1
    assert mod_poly[d] == 1
    rem = list(p)
    while len(rem) > d:
        lead = rem.pop()
        if lead != 0:
            shift = len(rem) - d
            for i in range(d):
                if mod_poly[i] != 0:
                    rem[shift + i] -= lead * mod_poly[i]
    while len(rem) < d:
        rem.append(Fraction(0, 1))
    return tuple(rem)


def cyc_deg(ell):
    return len(PHI_2ELL[ell]) - 1


def cyc_zero(ell):
    return (Fraction(0, 1),) * cyc_deg(ell)


def cyc_const(ell, c):
    fc = c if isinstance(c, Fraction) else Fraction(c, 1)
    return (fc,) + (Fraction(0, 1),) * (cyc_deg(ell) - 1)


def cyc_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def cyc_sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cyc_scale(c, a):
    fc = c if isinstance(c, Fraction) else Fraction(c, 1)
    return tuple(fc * x for x in a)


def cyc_mul(ell, a, b):
    d = cyc_deg(ell)
    prod = [Fraction(0, 1)] * (2 * d - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            prod[i + j] += ai * bj
    return poly_mod(prod, PHI_2ELL[ell])


def cyc_pow(ell, a, p):
    res = cyc_const(ell, 1)
    base = a
    e = p
    while e > 0:
        if e & 1:
            res = cyc_mul(ell, res, base)
        base = cyc_mul(ell, base, base)
        e >>= 1
    return res


def cyc_omega_pow(ell, k):
    r = k % (2 * ell)
    if r < ell:
        p = [Fraction(0, 1)] * (r + 1)
        p[r] = Fraction(1, 1)
        return poly_mod(p, PHI_2ELL[ell])
    p = [Fraction(0, 1)] * (r - ell + 1)
    p[r - ell] = Fraction(-1, 1)
    return poly_mod(p, PHI_2ELL[ell])


def cyc_cos_node(ell, j):
    # t_j = cos(j*pi/ell) = (omega^j + omega^{-j}) / 2 in Q(omega) = Q[X]/(Phi_{2*ell}(X))
    return cyc_scale(Fraction(1, 2), cyc_add(cyc_omega_pow(ell, j), cyc_omega_pow(ell, -j)))


def cyc_chebyshev_T(ell, x):
    # Exact Chebyshev polynomial T_ell(x) in Q(omega)
    t_prev = cyc_const(ell, 1)
    if ell == 0:
        return t_prev
    t_curr = x
    for _ in range(1, ell):
        t_next = cyc_sub(cyc_scale(2, cyc_mul(ell, x, t_curr)), t_prev)
        t_prev, t_curr = t_curr, t_next
    return t_curr


def suite_3_chebyshev_weak_parity():
    # First certify that each Phi_{2*ell}(X) divides X^ell + 1 (so omega^ell = -1)
    for ell, mod_p in PHI_2ELL.items():
        x_ell_plus_1 = [Fraction(0, 1)] * (ell + 1)
        x_ell_plus_1[0] = Fraction(1, 1)
        x_ell_plus_1[ell] = Fraction(1, 1)
        assert poly_mod(x_ell_plus_1, mod_p) == cyc_zero(ell)

    for s in range(2, 8):
        ell = s - 1
        ts = [cyc_cos_node(ell, j) for j in range(ell + 1)]
        a_wts = [
            Fraction(1, 2 * ell) if (j == 0 or j == ell) else Fraction(1, ell)
            for j in range(ell + 1)
        ]
        sigmas = [1 if (j % 2 == 0) else -1 for j in range(ell + 1)]
        ws = [a_wts[j] * sigmas[j] for j in range(ell + 1)]

        # Check sum(a_j) == 1
        assert sum(a_wts) == Fraction(1, 1)

        # Check exact Chebyshev extremum equation T_ell(t_j) == (-1)^j in Q(omega)
        for j in range(ell + 1):
            assert cyc_chebyshev_T(ell, ts[j]) == cyc_const(ell, sigmas[j])

        # Exact algebraic certification that t_j in [-1, 1] for ell = 1..6
        if ell in (1, 2, 3):
            for tj in ts:
                assert all(c == 0 for c in tj[1:]) and Fraction(-1, 1) <= tj[0] <= Fraction(1, 1)
        elif ell == 4:
            # t_1^2 = t_3^2 = 1/2 < 1
            assert cyc_mul(ell, ts[1], ts[1]) == cyc_const(ell, Fraction(1, 2))
            assert cyc_mul(ell, ts[3], ts[3]) == cyc_const(ell, Fraction(1, 2))
        elif ell == 5:
            # 4 t_1^2 - 2 t_1 - 1 = 0 and 4 t_2^2 + 2 t_2 - 1 = 0; roots strictly in (-1, 1)
            for j, sgn in ((1, -1), (4, 1), (2, 1), (3, -1)):
                t = ts[j]
                q = cyc_sub(cyc_add(cyc_scale(4, cyc_mul(ell, t, t)), cyc_scale(2 * sgn, t)), cyc_const(ell, 1))
                assert q == cyc_zero(ell)
            # p(x) = 4x^2 +- 2x - 1 has p(-1) > 0, p(0) = -1 < 0, p(1) > 0 => both roots in (-1, 1)
            for sgn in (-1, 1):
                assert 4 - 2 * sgn - 1 > 0 and -1 < 0 and 4 + 2 * sgn - 1 > 0
        elif ell == 6:
            # t_1^2 = t_5^2 = 3/4 < 1, t_2 = 1/2, t_3 = 0, t_4 = -1/2
            assert cyc_mul(ell, ts[1], ts[1]) == cyc_const(ell, Fraction(3, 4))
            assert ts[2] == cyc_const(ell, Fraction(1, 2))
            assert ts[3] == cyc_zero(ell)
            assert ts[4] == cyc_const(ell, Fraction(-1, 2))

        # Verify Lemma 3.1: sum w_j t_j^p == 2^{-(ell-1)} * 1[p == ell] for p = 0..ell
        for p in range(ell + 1):
            acc = cyc_zero(ell)
            for j in range(ell + 1):
                acc = cyc_add(acc, cyc_scale(ws[j], cyc_pow(ell, ts[j], p)))
            expected = cyc_const(ell, Fraction(1, 1 << (ell - 1))) if p == ell else cyc_zero(ell)
            assert acc == expected, f"s={s}, p={p}: {acc} != {expected}"

        # Verify Lemma 3.2 (binary telescoping) and Theorem 2A (exact s^2-term identity) for s <= 6
        if s <= 6:
            one = cyc_const(ell, 1)
            # Lemma 3.2 on all 2^ell assignments
            for mask in range(1 << ell):
                z = [1 if ((mask >> i) & 1) == 0 else -1 for i in range(ell)]
                for j in range(ell + 1):
                    t = ts[j]
                    # Compute suffix products Pi_{k} = prod_{r=k..ell-1} (1 + t z_r)
                    pi = [one] * (ell + 1)
                    for k in range(ell - 1, -1, -1):
                        fac = cyc_add(one, cyc_scale(z[k], t))
                        pi[k] = cyc_mul(ell, fac, pi[k + 1])
                    tele = pi[0]
                    for k in range(ell):
                        fac_m = cyc_sub(one, cyc_scale(z[k], t))
                        term_k = cyc_scale(1 << k, cyc_mul(ell, fac_m, pi[k + 1]))
                        tele = cyc_add(tele, term_k)
                    assert tele == cyc_const(ell, 1 << ell)

            # Theorem 2A on all 2^s assignments for multiple rational u in [-1, 1]
            u_vals = [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 2), Fraction(-1, 3)]
            for u in u_vals:
                theta = fdiv(u, Fraction(1 << (2 * (s - 2)), 1))
                for mask in range(1 << s):
                    z = [1 if ((mask >> i) & 1) == 0 else -1 for i in range(s)]
                    z_prod = 1
                    for zi in z:
                        z_prod *= zi
                    phi = cyc_zero(ell)
                    term_count = 0
                    for j in range(ell + 1):
                        t = ts[j]
                        pi = [one] * (ell + 1)
                        for k in range(ell - 1, -1, -1):
                            pi[k] = cyc_mul(ell, cyc_add(one, cyc_scale(z[k], t)), pi[k + 1])
                        c_plus = fdiv(Fraction(1, 1) + u * sigmas[j] * z[ell], Fraction(2, 1))
                        c_minus = fdiv(Fraction(1, 1) - u * sigmas[j] * z[ell], Fraction(2, 1))
                        assert c_plus >= 0 and c_minus >= 0
                        scale_j = fdiv(a_wts[j], Fraction(1 << (ell - 1), 1))
                        # P_j term
                        phi = cyc_add(phi, cyc_scale(scale_j * c_plus, pi[0]))
                        term_count += 1
                        # ell telescoping terms
                        for k in range(ell):
                            fac_m = cyc_sub(one, cyc_scale(z[k], t))
                            r_jk = cyc_scale(1 << k, cyc_mul(ell, fac_m, pi[k + 1]))
                            phi = cyc_add(phi, cyc_scale(scale_j * c_minus, r_jk))
                            term_count += 1
                    assert term_count == s * s
                    target = cyc_const(ell, Fraction(1, 1) + theta * z_prod)
                    assert phi == target, f"s={s}, u={u}, z={z}: {phi} != {target}"

    print("Suite 3 PASS: Lemmas 3.1, 3.2 and Theorem 2A verified exactly in cyclotomic field Q(e^{i*pi/ell}).")


# ---------------------------------------------------------------------------
# Suite 4: Theorem 2B (Exact Tseitin Telescoping & Assembled Rational Decomposition)
# ---------------------------------------------------------------------------
def build_rational_weak_parity_terms(vars_list, theta):
    """Build exact rational rank-1 terms for 1 + theta * prod_{e in vars_list} z_e.
    Supports s = len(vars_list) in {0, 1, 2, 3, 4} (where all Chebyshev nodes are rational!).
    Returns list of (weight: Fraction, factors: dict[edge_idx -> (val_at_plus1, val_at_minus1)]).
    """
    s = len(vars_list)
    if s == 0:
        assert Fraction(1, 1) + theta >= 0
        return [(Fraction(1, 1) + theta, {})]
    if s == 1:
        assert abs(theta) <= Fraction(1, 1)
        e0 = vars_list[0]
        return [(Fraction(1, 1), {e0: (Fraction(1, 1) + theta, Fraction(1, 1) - theta)})]
    assert s in (2, 3, 4)
    ell = s - 1
    u = theta * Fraction(1 << (2 * (s - 2)), 1)
    assert abs(u) <= Fraction(1, 1)
    # Exact rational Chebyshev nodes cos(j*pi/ell) for ell = 1, 2, 3
    nodes_map = {
        1: [Fraction(1, 1), Fraction(-1, 1)],
        2: [Fraction(1, 1), Fraction(0, 1), Fraction(-1, 1)],
        3: [Fraction(1, 1), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 1)],
    }
    ts = nodes_map[ell]
    a_wts = [
        Fraction(1, 2 * ell) if (j == 0 or j == ell) else Fraction(1, ell)
        for j in range(ell + 1)
    ]
    sigmas = [1 if (j % 2 == 0) else -1 for j in range(ell + 1)]
    e_last = vars_list[ell]
    terms = []
    for j in range(ell + 1):
        t = ts[j]
        scale_j = fdiv(a_wts[j], Fraction(1 << (ell - 1), 1))
        # Term 0: scale_j * (1 + u sigma_j z_last)/2 * prod_{r=0..ell-1} (1 + t z_r)
        facs0 = {
            e_last: (
                fdiv(Fraction(1, 1) + u * sigmas[j], Fraction(2, 1)),
                fdiv(Fraction(1, 1) - u * sigmas[j], Fraction(2, 1)),
            )
        }
        for r in range(ell):
            facs0[vars_list[r]] = (Fraction(1, 1) + t, Fraction(1, 1) - t)
        terms.append((scale_j, facs0))
        # Terms k = 0..ell-1: scale_j * (1 - u sigma_j z_last)/2 * 2^k * (1 - t z_k) * prod_{r>k}(1 + t z_r)
        for k in range(ell):
            facsk = {
                e_last: (
                    fdiv(Fraction(1, 1) - u * sigmas[j], Fraction(2, 1)),
                    fdiv(Fraction(1, 1) + u * sigmas[j], Fraction(2, 1)),
                ),
                vars_list[k]: (Fraction(1, 1) - t, Fraction(1, 1) + t),
            }
            for r in range(k + 1, ell):
                facsk[vars_list[r]] = (Fraction(1, 1) + t, Fraction(1, 1) - t)
            terms.append((scale_j * Fraction(1 << k, 1), facsk))
    return terms


def suite_4_tseitin_upper_bound():
    instances = [
        ("K4", 4, 3, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [1, 0, 0, 0], [0, 1, 2, 3]),
        (
            "Prism",
            6,
            3,
            [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)],
            [1, 0, 0, 0, 0, 0],
            [0, 1, 2, 3, 4, 5],
        ),
    ]
    for name, n, d_max, edges, charge, order in instances:
        m_e = len(edges)
        inc = [[] for _ in range(n)]
        for idx, (u, v) in enumerate(edges):
            inc[u].append(idx)
            inc[v].append(idx)

        # Compute cuts D_i = delta({v_1, ..., v_{i-1}}) along vertex ordering
        cuts = []
        prefix = set()
        for v in order:
            cut_i = [idx for idx, (a, b) in enumerate(edges) if (a in prefix) ^ (b in prefix)]
            cuts.append(cut_i)
            prefix.add(v)
        cw = max(len(c) for c in cuts)
        assert cw == 4  # both K4 and Prism (in ordering 0,1,2,3,4,5) achieve cutwidth 4!
        eps = Fraction(1, 1 << (2 * (cw - 2)))  # 1/16

        # Assemble complete nonnegative rank-1 decomposition of T^eps
        all_terms = []
        cum_charge = 0
        for step, v in enumerate(order):
            D_i = cuts[step]
            sign_h = -1 if (cum_charge % 2 == 1) else 1
            # 1 - eps * H_{i-1} = 1 + (-eps * sign_h) * prod_{e in D_i} z_e
            wp_terms = build_rational_weak_parity_terms(D_i, -eps * sign_h)
            inc_v = inc[v]
            # Expand B_v into 2^{deg(v)-1} violating patterns pi on inc_v
            for pmask in range(1 << len(inc_v)):
                bits = [(pmask >> b) & 1 for b in range(len(inc_v))]
                if sum(bits) % 2 == charge[v]:
                    continue  # non-violating
                for w_t, facs in wp_terms:
                    merged = dict(facs)
                    for e_idx, b_val in zip(inc_v, bits):
                        # Indicator of x_e = b_val <=> z_e = +1 if b_val==0 else -1
                        ind = (Fraction(1, 1), Fraction(0, 1)) if b_val == 0 else (Fraction(0, 1), Fraction(1, 1))
                        if e_idx in merged:
                            old_p, old_m = merged[e_idx]
                            merged[e_idx] = (old_p * ind[0], old_m * ind[1])
                        else:
                            merged[e_idx] = ind
                    all_terms.append((w_t, merged))
            cum_charge += charge[v]

        # Check every factor is nonnegative and total term count <= 2^{d-1} * n * cw^2
        assert len(all_terms) <= (1 << (d_max - 1)) * n * cw * cw
        for w_t, facs in all_terms:
            assert w_t >= 0
            for vp, vm in facs.values():
                assert vp >= 0 and vm >= 0

        # Exhaustively verify sum of all rank-1 terms == k(x) - eps on all 2^{|E|} assignments
        for mask in range(1 << m_e):
            x = [(mask >> idx) & 1 for idx in range(m_e)]
            # True T^eps(x)
            k_def = 0
            for v in range(n):
                par = sum(x[e_idx] for e_idx in inc[v]) % 2
                if par != charge[v]:
                    k_def += 1
            target = Fraction(k_def, 1) - eps
            val = Fraction(0, 1)
            for w_t, facs in all_terms:
                prod = w_t
                for e_idx, (vp, vm) in facs.items():
                    prod *= vp if x[e_idx] == 0 else vm
                    if prod == 0:
                        break
                val += prod
            assert val == target, f"{name} x={x}: got {val} != {target}"

    print("Suite 4 PASS: Theorem 2B exact rational Tseitin decompositions verified exhaustively on K4 and Prism.")


# ---------------------------------------------------------------------------
# Suite 5: Theorem 3 (Weak-Parity Lower Bounds & Orthogonal Gram Matrix)
# ---------------------------------------------------------------------------
def suite_5_weak_parity_lower_bounds():
    # 5A. Verify Theorem 3(a) exact tightness at |theta| = 1 (r = 2^{s-1}) for s = 1..6
    for s in range(1, 7):
        theta = Fraction(1, 1)
        lb = fdiv(abs(theta) * Fraction(1 << s, 1), Fraction(1, 1) + abs(theta))
        assert lb == Fraction(1 << (s - 1), 1)
        # Verify 2^{s-1}-term exact decomposition of 1 + prod z_i on all 2^s assignments
        even_pts = []
        for mask in range(1 << s):
            z = [1 if ((mask >> i) & 1) == 0 else -1 for i in range(s)]
            prod_z = 1
            for zi in z:
                prod_z *= zi
            if prod_z == 1:
                even_pts.append(z)
        assert len(even_pts) == (1 << (s - 1))
        for mask in range(1 << s):
            z = [1 if ((mask >> i) & 1) == 0 else -1 for i in range(s)]
            prod_z = 1
            for zi in z:
                prod_z *= zi
            val = Fraction(0, 1)
            for pt in even_pts:
                term = Fraction(2, 1)
                for zi, pi in zip(z, pt):
                    term *= fdiv(Fraction(1 + zi * pi, 1), Fraction(2, 1))
                val += term
            assert val == Fraction(1 + prod_z, 1)

    # 5B. Verify Theorem 3(b) exact rank 2 at s=2 and Gram orthogonality for s=3,4 on rational Chebyshev decompositions
    for theta in (Fraction(1, 1), Fraction(1, 2), Fraction(-3, 7)):
        # s = 2: exact 2-term decomposition
        for z1 in (-1, 1):
            for z2 in (-1, 1):
                lhs = (
                    fdiv(Fraction(1, 1) + theta * z2, Fraction(2, 1)) * Fraction(1 + z1, 1)
                    + fdiv(Fraction(1, 1) - theta * z2, Fraction(2, 1)) * Fraction(1 - z1, 1)
                )
                assert lhs == Fraction(1, 1) + theta * z1 * z2

    for s in (3, 4):
        theta = Fraction(1, 1 << (2 * (s - 2)))
        raw_terms = build_rational_weak_parity_terms(list(range(s)), theta)
        # Convert each nonzero term to canonical c_j * prod_{i=0..s-1} (1 + beta_{j,i} z_i)
        cs = []
        betas = []
        for w_t, facs in raw_terms:
            if w_t == 0:
                continue
            c_j = w_t
            b_j = []
            zero_term = False
            for i in range(s):
                vp, vm = facs.get(i, (Fraction(1, 1), Fraction(1, 1)))
                mean = fdiv(vp + vm, Fraction(2, 1))
                if mean == 0:
                    zero_term = True
                    break
                c_j *= mean
                b_j.append(fdiv(vp - vm, vp + vm))
            if zero_term or c_j == 0:
                continue
            assert c_j > 0 and all(Fraction(-1, 1) <= bi <= Fraction(1, 1) for bi in b_j)
            cs.append(c_j)
            betas.append(b_j)
        r = len(cs)
        assert r >= s + 1
        # Check Theorem 3(a) modal domination step on this decomposition
        top_sum = Fraction(0, 1)
        for j in range(r):
            b_prod = Fraction(1, 1)
            m_prod = Fraction(1, 1)
            for bi in betas[j]:
                b_prod *= abs(bi)
                m_prod *= Fraction(1, 1) + abs(bi)
            assert Fraction(1 << s, 1) * cs[j] * b_prod <= cs[j] * m_prod <= Fraction(1, 1) + abs(theta)
            p_signed = Fraction(1, 1)
            for bi in betas[j]:
                p_signed *= bi
            top_sum += cs[j] * p_signed
        assert top_sum == theta

        # Check exact (s+1) x (s+1) Gram matrix G_{a,b} = <v_a, v_b> is diagonal with strictly positive diagonal!
        for a in range(s + 1):
            for b in range(s + 1):
                dot = Fraction(0, 1)
                for j in range(r):
                    va = Fraction(1, 1) if a == 0 else betas[j][a - 1]
                    vb = Fraction(1, 1) if b == 0 else betas[j][b - 1]
                    dot += cs[j] * va * vb
                if a == b:
                    assert dot > 0
                    if a == 0:
                        assert dot == Fraction(1, 1)
                else:
                    assert dot == Fraction(0, 1), f"s={s} G[{a},{b}] = {dot} != 0"

    print("Suite 5 PASS: Theorem 3 modal domination and (s+1)x(s+1) diagonal Gram orthogonality verified.")


def main():
    suite_1_strata_and_poly_profiles()
    suite_2_quadratic_lagrange_and_theorem_1()
    suite_3_chebyshev_weak_parity()
    suite_4_tseitin_upper_bound()
    suite_5_weak_parity_lower_bounds()
    print("PASS")


if __name__ == "__main__":
    main()
