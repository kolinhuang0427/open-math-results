"""Exact zero-float standalone verifier for the counterexample to
proof-complexity-cpls-cheb-psd-r1 (Conjecture #18).

Verifies at (t = 2, n = 8) (d = 4, d + 2 = 6) for the explicit block-degree-2
polynomial p = 7*(Z_2 - Z_3) - 3*(Z_2^2 - Z_3^2) + (Z_2 - Z_3)*sum_{k=4}^8 Z_k
               + 7*sum_{j=1}^8 sum_{a=1}^8 [[e_{(8,j)}=a]]([[c_{(1,2),a}=1]] - [[c_{(1,3),a}=1]])
that:
  - every monomial of p lies in A(X)_{<= 2},
  - E_{D_k(pi_{8,2})}[p^2] > 0 for every k in {1..6},
  - E_{mu(pi_{8,2})}[p^2] = -29488/7203 < 0,
via TWO completely independent exact rational methods:
  Method 1 (Suite 2): exact conditional/hypergeometric D_1..D_6 summation (Lemmas 1-3).
  Method 2 (Suite 3): literal indicator-algebra expansion of p in A(X)_{<=2} into all
                      856 partial-assignment monomials chi_sigma (|sigma| <= 2), exact
                      multiplication mod J, and first-principles D_k(pi_{8,2}) evaluation
                      over uniform permutations tau in S_8 (NOT assuming Lemma 1).

Prints PASS on success (exit 0) or FAIL on error (exit 1).
"""

import ast
from fractions import Fraction
import pathlib
import sys


def exact_comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def exact_ldl(M: list[list[Fraction]]):
    n = len(M)
    L = [[Fraction(0)] * n for _ in range(n)]
    D = [Fraction(0)] * n
    for i in range(n):
        L[i][i] = Fraction(1)
        s = sum(L[i][k] * L[i][k] * D[k] for k in range(i))
        D[i] = M[i][i] - s
        if D[i] != 0:
            for j in range(i + 1, n):
                s2 = sum(L[j][k] * L[i][k] * D[k] for k in range(i))
                L[j][i] = (M[j][i] - s2) / D[i]
    # Verify exact reconstruction L * diag(D) * L^T == M
    for i in range(n):
        for j in range(n):
            rec = sum(L[i][k] * D[k] * L[j][k] for k in range(n))
            assert rec == M[i][j], f"LDL reconstruction failed at ({i},{j})"
    return D, L


# ============================================================================
# Suite 1: Exact Verbatim Chebyshev Nodes, pi_{8,2}, Moments, and mu_SC
# ============================================================================

def suite1_cheb_pi_and_moments():
    print("Suite 1: Exact Verbatim Parameters, Chebyshev Measure pi_{8,2}, and Moments")
    t = 2
    n = 8
    d = 2 * t
    assert t >= 1 and n >= t * t + 4 and d + 2 == 6 and d + 2 <= n - 1

    # z_0 = 1, z_1 = ceil((n+1)/2 - (n-1)/2 * cos(pi/2) - 1/2) = ceil(9/2 - 0 - 1/2) = 4, z_2 = 8
    # Note cos(pi/2) = 0 identically!
    z0 = 1
    z1_exact = Fraction(n + 1, 2) - Fraction(1, 2)
    assert z1_exact.denominator == 1
    z1 = z1_exact.numerator
    z2 = n
    zs = [z0, z1, z2]
    assert zs == [1, 4, 8]

    # Exact Lagrange basis values ell_j(0)
    ells = []
    for j in range(3):
        val = Fraction(1)
        for m in range(3):
            if m != j:
                val *= Fraction(-zs[m], zs[j] - zs[m])
        ells.append(val)
    assert ells == [Fraction(32, 21), Fraction(-14, 21), Fraction(3, 21)]
    L_sum = sum(abs(v) for v in ells)
    assert L_sum == Fraction(7, 3)

    pi = [abs(v) / L_sum for v in ells]
    assert pi == [Fraction(32, 49), Fraction(2, 7), Fraction(3, 49)]
    assert sum(pi) == Fraction(1)

    EZ = [sum(p * (z ** r) for p, z in zip(pi, zs)) for r in range(5)]
    assert EZ == [
        Fraction(1),
        Fraction(16, 7),
        Fraction(64, 7),
        Fraction(352, 7),
        Fraction(2272, 7),
    ]

    # Verify Lagrange weights mu_SC(a, b) for a + b <= 4
    for a in range(5):
        for b in range(5 - a):
            val = Fraction(0)
            for k in range(1, 7):
                w = ((-1) ** (k - 1)) * exact_comb(6, k)
                pr = Fraction(exact_comb(7 - a - b, k - 1 - a), exact_comb(7, k - 1))
                val += w * pr
            # Closed form (-1)^a * a! * 8^{\underline{b}} / 7^{\underline{a+b}}
            num = ((-1) ** a)
            for x in range(1, a + 1):
                num *= x
            for x in range(b):
                num *= (8 - x)
            den = 1
            for x in range(a + b):
                den *= (7 - x)
            assert val == Fraction(num, den), f"mu_SC mismatch at ({a},{b})"

    print("  z = [1, 4, 8], pi_{8,2} = [32/49, 2/7, 3/49], EZ = [1, 16/7, 64/7, 352/7, 2272/7]: PASS")
    return zs, pi, EZ


# ============================================================================
# Suite 2: Method 1 — Exact Conditional/Hypergeometric D_1..D_6 Evaluation
# ============================================================================

def compute_Mk_method1(k: int, zs, pi, EZ):
    n = 8

    def pr_SC(a: int, b: int) -> Fraction:
        return Fraction(exact_comb(7 - a - b, k - 1 - a), exact_comb(7, k - 1))

    def hypergeom(z2: int, z3: int):
        tot = exact_comb(n, z3)
        out = []
        for m in range(max(0, z2 + z3 - n), min(z2, z3) + 1):
            out.append((m, Fraction(exact_comb(z2, m) * exact_comb(n - z2, z3 - m), tot)))
        assert sum(p for _, p in out) == Fraction(1)
        return out

    def EW_cond(i2: int, i3: int, z2: int, z3: int) -> Fraction:
        tot = Fraction(0)
        for m, pm in hypergeom(z2, z3):
            mu2 = Fraction(-z3, n) if i2 == 0 else (Fraction(1) - Fraction(m, z2))
            mu3 = Fraction(z2, n) if i3 == 0 else (Fraction(m, z3) - Fraction(1))
            mu_o = Fraction(z2 - z3, n)
            tot += pm * (mu2 + mu3 + 6 * mu_o)
        closed = Fraction(i2 - i3) + Fraction(7, 8) * Fraction(z2 - z3)
        assert tot == closed
        return tot

    def EW2_cond(i2: int, i3: int, z2: int, z3: int) -> Fraction:
        tot = Fraction(0)
        for m, pm in hypergeom(z2, z3):
            if i2 == 0:
                mu2, q2 = Fraction(-z3, n), Fraction(z3, n)
            else:
                mu2 = q2 = Fraction(1) - Fraction(m, z2)
            if i3 == 0:
                mu3, q3 = Fraction(z2, n), Fraction(z2, n)
            else:
                mu3, q3 = Fraction(m, z3) - Fraction(1), Fraction(1) - Fraction(m, z3)
            mu_o = Fraction(z2 - z3, n)
            q_o = Fraction(z2 + z3 - 2 * m, n)
            val = (
                q2 + q3 + 6 * q_o
                + 2 * mu2 * mu3
                + 12 * (mu2 + mu3) * mu_o
                + 30 * (mu_o ** 2)
            )
            tot += pm * val
        return tot

    def bg_pr(i2: int, i3: int, b1: int, b2: int) -> Fraction:
        a0 = (1 - i2) + (1 - i3)
        b0 = i2 + i3
        if b1 == 0 and b2 == 0:
            return pr_SC(a0, b0)
        if b1 > 0 and b2 == 0:
            return 5 * pr_SC(a0, b0 + 1) * EZ[b1]
        if b1 == 0 and b2 > 0:
            return 5 * pr_SC(a0, b0 + 1) * EZ[b2]
        return 5 * pr_SC(a0, b0 + 1) * EZ[b1 + b2] + 20 * pr_SC(a0, b0 + 2) * EZ[b1] * EZ[b2]

    basis = [("R", 1, 0), ("R", 2, 0), ("R", 1, 1), ("W", 0)]
    Mk = [[Fraction(0)] * 4 for _ in range(4)]
    for r in range(4):
        for c in range(r, 4):
            d1, d2 = basis[r], basis[c]
            b1 = d1[2] if d1[0] == "R" else d1[1]
            b2 = d2[2] if d2[0] == "R" else d2[1]
            tot = Fraction(0)
            for i2 in (0, 1):
                for i3 in (0, 1):
                    bm = bg_pr(i2, i3, b1, b2)
                    if bm == 0:
                        continue
                    l2 = [(Fraction(1), 0)] if i2 == 0 else list(zip(pi, zs))
                    l3 = [(Fraction(1), 0)] if i3 == 0 else list(zip(pi, zs))
                    inn = Fraction(0)
                    for p2, z2 in l2:
                        for p3, z3 in l3:
                            if d1[0] == "R" and d2[0] == "R":
                                val = Fraction((z2 ** d1[1] - z3 ** d1[1]) * (z2 ** d2[1] - z3 ** d2[1]))
                            elif d1[0] == "R" and d2[0] == "W":
                                val = Fraction(z2 ** d1[1] - z3 ** d1[1]) * EW_cond(i2, i3, z2, z3)
                            elif d1[0] == "W" and d2[0] == "R":
                                val = EW_cond(i2, i3, z2, z3) * Fraction(z2 ** d2[1] - z3 ** d2[1])
                            else:
                                val = EW2_cond(i2, i3, z2, z3)
                            inn += p2 * p3 * val
                    tot += bm * inn
            Mk[r][c] = Mk[c][r] = tot
    return Mk


def suite2_method1_exact_gram(zs, pi, EZ):
    print("Suite 2: Method 1 — Exact D_1..D_6 Gram Matrices, LDL^T, and Witness Value")
    v = [Fraction(7), Fraction(-3), Fraction(1), Fraction(7)]
    M_by_k = {}
    M_mu = [[Fraction(0)] * 4 for _ in range(4)]
    expected_dk_p2 = {
        1: Fraction(1555194, 2401),
        2: Fraction(15197516, 16807),
        3: Fraction(45834710, 50421),
        4: Fraction(13017800, 16807),
        5: Fraction(1397314, 2401),
        6: Fraction(392396, 1029),
    }

    for k in range(1, 7):
        Mk = compute_Mk_method1(k, zs, pi, EZ)
        M_by_k[k] = Mk
        Dk, _ = exact_ldl(Mk)
        assert all(x >= 0 for x in Dk), f"M^({k}) must be PSD for true distribution D_{k}"
        val_k = sum(v[r] * Mk[r][c] * v[c] for r in range(4) for c in range(4))
        assert val_k == expected_dk_p2[k] and val_k > 0
        w = ((-1) ** (k - 1)) * exact_comb(6, k)
        for r in range(4):
            for c in range(4):
                M_mu[r][c] += w * Mk[r][c]

    expected_M_mu = [
        [Fraction(1024, 147), Fraction(8704, 147), Fraction(90112, 1029), Fraction(256, 49)],
        [Fraction(8704, 147), Fraction(76288, 147), Fraction(790528, 1029), Fraction(2368, 49)],
        [Fraction(90112, 1029), Fraction(790528, 1029), Fraction(8814592, 7203), Fraction(3072, 49)],
        [Fraction(256, 49), Fraction(2368, 49), Fraction(3072, 49), Fraction(5680, 1029)],
    ]
    assert M_mu == expected_M_mu

    D, L = exact_ldl(M_mu)
    assert D == [
        Fraction(1024, 147),
        Fraction(768, 49),
        Fraction(622592, 7203),
        Fraction(-5984, 19551),
    ]
    assert D[3] < 0

    # Check both 3x3 submatrices (pure Row-0 and no-background) are strictly PD
    assert D[0] > 0 and D[1] > 0 and D[2] > 0
    M3_nobg = [[M_mu[i][j] for j in (0, 1, 3)] for i in (0, 1, 3)]
    D3_nobg, _ = exact_ldl(M3_nobg)
    assert D3_nobg == [Fraction(1024, 147), Fraction(768, 49), Fraction(640, 1029)]

    val_mu = sum(v[r] * M_mu[r][c] * v[c] for r in range(4) for c in range(4))
    assert val_mu == Fraction(-29488, 7203) and val_mu < 0

    # Also check the exact LDL eigenvector and the (14, -4, 1, 10) witness mentioned in Remark
    v_opt = [Fraction(215, 152), Fraction(-31, 76), Fraction(63, 608), Fraction(1)]
    assert sum(v_opt[r] * M_mu[r][c] * v_opt[c] for r in range(4) for c in range(4)) == Fraction(-5984, 19551)
    v_alt = [Fraction(14), Fraction(-4), Fraction(1), Fraction(10)]
    assert sum(v_alt[r] * M_mu[r][c] * v_alt[c] for r in range(4) for c in range(4)) == Fraction(-219328, 7203)

    print(f"  All 6/6 D_k PSD; E_{{mu(pi_{{8,2}})}}[p^2] = {val_mu} < 0; LDL D[3] = {D[3]} < 0: PASS")
    return M_by_k, M_mu


# ============================================================================
# Suite 3: Method 2 — Independent Literal Indicator-Algebra Monomial Check
# ============================================================================

def eval_monomial_Dk_first_principles(atoms, k: int, zs, pi) -> Fraction:
    """First-principles exact expectation E_{D_k(pi_{8,2})}[prod atoms] for any
    partial-assignment indicator monomial touching Row-1 c_{(1,i),a} and Row-8 e_{(8,j)}.

    Does NOT assume Lemma 1 (W_{2,3} bijection sum); instead averages directly over
    uniform bottom-row assignments tau^{-1}(j) in [8] (distinct for distinct j)!
    """
    n = 8
    c_sets = {}   # col in 1..8 -> set of required colours in 1..8
    e_map = {}    # bottom j in 1..8 -> required colour in 1..8
    for at in atoms:
        if at[0] == "c":
            _, col, alpha = at
            c_sets.setdefault(col, set()).add(alpha)
        elif at[0] == "e":
            _, j, alpha = at
            if j in e_map and e_map[j] != alpha:
                return Fraction(0)  # [[e_{(8,j)}=a]] * [[e_{(8,j)}=b]] = 0 in A(X)
            e_map[j] = alpha
        else:
            raise ValueError(at)

    # Precompute exact single-coloured-path probabilities under (gamma_i, C_i) ~ rho_tilde(pi):
    # - Pr[K subset C_i] = sum_z pi(z) * C(z, |K|) / C(8, |K|)
    # - Pr[K subset C_i and gamma_i = a] for a in K:
    #     gamma_i = a has prob 1/8; then R_i of size z-1 from [8]\{a} must contain K\{a} (size |K|-1):
    #     (1/8) * sum_z pi(z) * C(z-1, |K|-1) / C(7, |K|-1)
    # - Pr[K subset C_i and gamma_i = a] for a not in K:
    #     gamma_i = a has prob 1/8; then R_i of size z-1 from [8]\{a} must contain K (size |K|):
    #     (1/8) * sum_z pi(z) * C(z-1, |K|) / C(7, |K|)
    def pr_path_coloured(K: set[int], gamma_req) -> Fraction:
        sz = len(K)
        if gamma_req is None:
            return sum(
                (p * Fraction(exact_comb(z, sz), exact_comb(n, sz)) for p, z in zip(pi, zs)),
                Fraction(0),
            )
        if gamma_req in K:
            return Fraction(1, n) * sum(
                (p * Fraction(exact_comb(z - 1, sz - 1), exact_comb(n - 1, sz - 1)) for p, z in zip(pi, zs)),
                Fraction(0),
            )
        return Fraction(1, n) * sum(
            (p * Fraction(exact_comb(z - 1, sz), exact_comb(n - 1, sz)) for p, z in zip(pi, zs)),
            Fraction(0),
        )

    # Bottom columns j_1, ..., j_m (m <= 2 here) map via uniform bijection tau^{-1} to
    # distinct paths (i_1, ..., i_m) in [8]^{\underline{m}}!
    bot_cols = sorted(e_map.keys())
    m = len(bot_cols)
    assert m <= 2

    # Generate all injective assignments of bot_cols -> paths in 1..8
    assignments = []
    if m == 0:
        assignments = [{}]
        denom_perm = 1
    elif m == 1:
        assignments = [{bot_cols[0]: i1} for i1 in range(1, n + 1)]
        denom_perm = n
    else:
        assignments = [
            {bot_cols[0]: i1, bot_cols[1]: i2}
            for i1 in range(1, n + 1)
            for i2 in range(1, n + 1)
            if i1 != i2
        ]
        denom_perm = n * (n - 1)

    total = Fraction(0)
    for assign in assignments:
        # Combine per-path requirements: path i -> (K_i, gamma_i or None)
        path_gamma = {}
        for j, i_path in assign.items():
            path_gamma[i_path] = e_map[j]
        # Path 1 is ALWAYS in S, so if 1 has any c-requirement, prob = 0!
        if 1 in c_sets:
            continue
        # Every path i in c_sets (subset of {2..8}) MUST satisfy i not in S!
        # Paths with ONLY gamma_i (no c_sets) may be in S or not in S, and in BOTH cases
        # Pr[gamma_i = a] = 1/8 independently of S (by Definition 2)!
        r_forced_notS = len(c_sets)
        pr_S = Fraction(exact_comb(7 - r_forced_notS, k - 1), exact_comb(7, k - 1))
        if pr_S == 0:
            continue
        prob = pr_S
        for i_path, K in c_sets.items():
            prob *= pr_path_coloured(K, path_gamma.get(i_path, None))
        for i_path, g_val in path_gamma.items():
            if i_path not in c_sets:
                prob *= Fraction(1, n)
        total += prob

    return total / denom_perm


def suite3_method2_literal_monomials(zs, pi, M_by_k_m1, M_mu_m1):
    print("Suite 3: Method 2 — Literal Indicator-Algebra Monomial-by-Monomial Cross-Check")
    n = 8

    # Construct literal indicator expansions in A(X)_{<= 2}
    def simplify_poly(terms):
        acc = {}
        for coef, mon in terms:
            # Reduce mod J: deduplicate identical indicators, kill conflicting e_{(8,j)}
            seen_e = {}
            ok = True
            for at in mon:
                if at[0] == "e":
                    if at[1] in seen_e and seen_e[at[1]] != at[2]:
                        ok = False
                        break
                    seen_e[at[1]] = at[2]
            if not ok:
                continue
            key = tuple(sorted(set(mon)))
            assert len(key) <= 2, f"Block-degree > 2: {key}"
            acc[key] = acc.get(key, Fraction(0)) + coef
        return [(c, m) for m, c in acc.items() if c != 0]

    b0 = simplify_poly(
        [(Fraction(1), (("c", 2, a),)) for a in range(1, n + 1)]
        + [(Fraction(-1), (("c", 3, a),)) for a in range(1, n + 1)]
    )
    b1 = simplify_poly(
        [(Fraction(1), (("c", 2, a), ("c", 2, b))) for a in range(1, n + 1) for b in range(1, n + 1)]
        + [(Fraction(-1), (("c", 3, a), ("c", 3, b))) for a in range(1, n + 1) for b in range(1, n + 1)]
    )
    b2 = simplify_poly(
        [(Fraction(1), (("c", 2, a), ("c", k_col, b))) for k_col in range(4, n + 1) for a in range(1, n + 1) for b in range(1, n + 1)]
        + [(Fraction(-1), (("c", 3, a), ("c", k_col, b))) for k_col in range(4, n + 1) for a in range(1, n + 1) for b in range(1, n + 1)]
    )
    b3 = simplify_poly(
        [(Fraction(1), (("e", j, a), ("c", 2, a))) for j in range(1, n + 1) for a in range(1, n + 1)]
        + [(Fraction(-1), (("e", j, a), ("c", 3, a))) for j in range(1, n + 1) for a in range(1, n + 1)]
    )
    polys = [b0, b1, b2, b3]
    total_mons = sum(len(p) for p in polys)
    assert [len(p) for p in polys] == [16, 72, 640, 128] and total_mons == 856

    # Canonicalize product monomials under symmetry of colours [8], bottom cols [8], bg cols {4..8}
    # (purely to cache identical evaluations without losing exactness)
    def canon_prod(mon):
        seen_e = {}
        for at in mon:
            if at[0] == "e":
                if at[1] in seen_e and seen_e[at[1]] != at[2]:
                    return None
                seen_e[at[1]] = at[2]
        bg_map, j_map, a_map = {}, {}, {}
        out = []
        for at in sorted(set(mon)):
            if at[0] == "c":
                _, col, a = at
                if col >= 4:
                    if col not in bg_map:
                        bg_map[col] = 4 + len(bg_map)
                    col = bg_map[col]
                if a not in a_map:
                    a_map[a] = 1 + len(a_map)
                out.append(("c", col, a_map[a]))
            else:
                _, j, a = at
                if j not in j_map:
                    j_map[j] = 1 + len(j_map)
                if a not in a_map:
                    a_map[a] = 1 + len(a_map)
                out.append(("e", j_map[j], a_map[a]))
        return tuple(sorted(out))

    # Build canonicalized product counts for all 10 entries (r, c)
    pair_hist = {}
    all_keys = set()
    for r in range(4):
        for c in range(r, 4):
            hist = {}
            for c1, m1 in polys[r]:
                for c2, m2 in polys[c]:
                    key = canon_prod(m1 + m2)
                    if key is None:
                        continue
                    hist[key] = hist.get(key, Fraction(0)) + c1 * c2
                    all_keys.add(key)
            pair_hist[(r, c)] = hist

    # Evaluate every canonical key directly under D_k(pi_{8,2}) for k = 1..6 and verify exact match!
    M_mu_m2 = [[Fraction(0)] * 4 for _ in range(4)]
    for k in range(1, 7):
        val_map = {key: eval_monomial_Dk_first_principles(key, k, zs, pi) for key in all_keys}
        Mk_m2 = [[Fraction(0)] * 4 for _ in range(4)]
        for r in range(4):
            for c in range(r, 4):
                s = sum((coef * val_map[key] for key, coef in pair_hist[(r, c)].items()), Fraction(0))
                Mk_m2[r][c] = Mk_m2[c][r] = s
        assert Mk_m2 == M_by_k_m1[k], f"Method 1 vs Method 2 mismatch at k={k}"
        w = ((-1) ** (k - 1)) * exact_comb(6, k)
        for r in range(4):
            for c in range(4):
                M_mu_m2[r][c] += w * Mk_m2[r][c]

    assert M_mu_m2 == M_mu_m1
    v = [Fraction(7), Fraction(-3), Fraction(1), Fraction(7)]
    val_m2 = sum(v[r] * M_mu_m2[r][c] * v[c] for r in range(4) for c in range(4))
    assert val_m2 == Fraction(-29488, 7203) and val_m2 < 0
    print(f"  All {total_mons} indicator monomials ({len(all_keys)} product classes), all 6/6 D_k match Method 1 bit-for-bit; E_mu[p^2] = {val_m2}: PASS")


# ============================================================================
# Suite 4: Strict AST Zero-Float Self-Audit
# ============================================================================

def suite4_ast_zero_float_audit():
    src_path = pathlib.Path(__file__)
    tree = ast.parse(src_path.read_text(), filename=str(src_path))
    float_lits = 0
    bad_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            bad_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "cmath", "numpy", "scipy"):
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module in ("math", "cmath", "numpy", "scipy"):
                bad_imports += 1
    assert float_lits == 0 and bad_calls == 0 and bad_imports == 0
    print(f"Suite 4: AST Zero-Float Audit: float_lits={float_lits}, bad_calls={bad_calls}, bad_imports={bad_imports}: PASS")


def main():
    try:
        zs, pi, EZ = suite1_cheb_pi_and_moments()
        M_by_k, M_mu = suite2_method1_exact_gram(zs, pi, EZ)
        suite3_method2_literal_monomials(zs, pi, M_by_k, M_mu)
        suite4_ast_zero_float_audit()
        print("PASS")
    except Exception as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
