#!/usr/bin/env python3
"""Exact zero-float mechanical verification for targets/degraaf-0211179-eqp-modmp/PROOF.md.

Verifies Theorems 1, 2, and Corollary 2.2 with exact integers and fractions.Fraction only
(zero floating-point literals, zero '/' float division, zero float() calls).
"""

import ast
import itertools
import math
import pathlib
import sys
from fractions import Fraction


def assert_eq(got, expected, msg):
    if got != expected:
        print(f"FAIL: {msg} (got={got!r}, expected={expected!r})")
        sys.exit(1)


def assert_true(cond, msg):
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


def factorize(m):
    """Exact prime factorization of m >= 2 as list of (p, e) with p increasing."""
    factors = []
    x = m
    d = 2
    while d * d <= x:
        if x % d == 0:
            e = 0
            while x % d == 0:
                x //= d
                e += 1
            factors.append((d, e))
        d += 1
    if x > 1:
        factors.append((x, 1))
    return factors


def vp(p, x):
    """Exact p-adic valuation of positive integer x."""
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def d_star(N, m):
    """Exact closed-form symmetric degree formula from Theorem 1."""
    best = None
    for p, e in factorize(m):
        k = max(0, vp(p, 2 * N) - e + 1)
        val = p ** k
        if best is None or val < best:
            best = val
    return best


def rad(m):
    r = 1
    for p, _ in factorize(m):
        r *= p
    return r


def eps2(m):
    return 2 if (m % 2 == 0) else 1


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1 — Exact Symmetric Degree Formula d*(N, m) & Explicit
#          Polynomial Verification
# ---------------------------------------------------------------------------
def suite_1_exact_sym_degree():
    moduli = [2, 3, 4, 5, 6, 8, 9, 10, 12, 14, 15, 18, 20, 24, 30, 36, 42, 60]
    checked = 0
    for m in moduli:
        facs = factorize(m)
        for N in range(1, 61):
            # True minimum symmetric degree: least d >= 1 with C(N, d) != C(3N, d) mod m
            # (since any symmetric poly of degree < d evaluates identically on N and 3N mod m).
            true_d = None
            for d in range(1, 4 * N + 1):
                if (math.comb(N, d) - math.comb(3 * N, d)) % m != 0:
                    true_d = d
                    break
            pred_d = d_star(N, m)
            assert_eq(true_d, pred_d, f"d_star mismatch at m={m}, N={N}")

            # Verify Lemma 1.1 explicitly on every prime-power factor p^e || m
            for p, e in facs:
                pe = p ** e
                k = max(0, vp(p, 2 * N) - e + 1)
                pk = p ** k
                for j in range(pk):
                    assert_eq((math.comb(3 * N, j) - math.comb(N, j)) % pe, 0,
                              f"Lemma 1.1(1) failed at p^e={pe}, N={N}, j={j}")
                assert_true((math.comb(3 * N, pk) - math.comb(N, pk)) % pe != 0,
                            f"Lemma 1.1(2) failed at p^e={pe}, N={N}, p^k={pk}")

            # Verify explicit constructed polynomial q(x) = (m/p^e)*(e_d(x) - C(3N, d)) mod m
            chosen_pe = None
            for p, e in facs:
                k = max(0, vp(p, 2 * N) - e + 1)
                if p ** k == pred_d:
                    chosen_pe = p ** e
                    break
            assert_true(chosen_pe is not None, f"no achieving prime power at m={m}, N={N}")
            scale = m // chosen_pe
            val_hi = (scale * (math.comb(3 * N, pred_d) - math.comb(3 * N, pred_d))) % m
            val_lo = (scale * (math.comb(N, pred_d) - math.comb(3 * N, pred_d))) % m
            assert_eq(val_hi, 0, f"explicit poly nonzero at 3N for m={m}, N={N}")
            assert_true(val_lo != 0, f"explicit poly zero at N for m={m}, N={N}")
            checked += 1

    print(f"Suite 1 PASS: exact symmetric degree d*(N, m), Lemma 1.1, and explicit polynomials "
          f"verified across {checked} (m, N) pairs.")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 1(a)(b)(c) — Strict Q1 Refutation (1/r < 1/log_p m) &
#          Tight Balanced O(n^{1/r}) / Omega(n^{1/r}) Bounds
# ---------------------------------------------------------------------------
def suite_2_q1_refutation_and_bounds():
    # 2A: Verify exact integer inequality m < p_max^r (equiv. 1/r < 1/log_{p_max}(m))
    # for EVERY squarefree composite m <= 105
    sqfree_composites = []
    for m in range(6, 106):
        facs = factorize(m)
        if len(facs) >= 2 and all(e == 1 for _, e in facs):
            sqfree_composites.append(m)
            r = len(facs)
            p_max = facs[-1][0]
            assert_true(m < p_max ** r, f"m < p_max^r failed at m={m}")

    # 2B: Verify universal upper bound (d*(N, m))^r <= max(1, eps2(m)*rad(m)*N / m)
    # for all N = 1..2000 across representative squarefree and non-squarefree composites
    bound_checks = 0
    for m in (6, 10, 12, 15, 18, 24, 30, 36, 60):
        facs = factorize(m)
        r = len(facs)
        e2 = eps2(m)
        rm = rad(m)
        for N in range(1, 2001):
            d = d_star(N, m)
            if d > 1:
                assert_true((d ** r) * m <= e2 * rm * N,
                            f"Theorem 1(a) upper bound failed at m={m}, N={N}, d={d}")
            bound_checks += 1

    # 2C: Verify Theorem 1(c) balanced lower & upper bounds for infinitely many n_T = 4*N_T
    balanced_checks = 0
    for m in (6, 10, 12, 15, 18, 24, 30, 36, 60):
        facs = factorize(m)
        r = len(facs)
        e2 = eps2(m)
        rm = rad(m)
        for T in (2, 4, 8, 16, 32, 64):
            N_T = 1
            for p, e in facs:
                # k_i = ceil(log_p T): least integer k >= 1 with p^k >= T
                k_i = 1
                while p ** k_i < T:
                    k_i += 1
                v_i = k_i + e - 1 - (1 if p == 2 else 0)
                assert_true(v_i >= 0, f"negative v_i at m={m}, T={T}")
                N_T *= p ** v_i
            d = d_star(N_T, m)
            n_T = 4 * N_T
            assert_true(d >= T, f"balanced d < T at m={m}, T={T}")
            # Exact integer form of (eps2(m)/(4m) * n_T)^(1/r) < d <= (eps2(m)*rad(m)/(4m) * n_T)^(1/r)
            assert_true(e2 * n_T < 4 * m * (d ** r), f"Theorem 1(c) lower bound failed at m={m}, T={T}")
            assert_true(4 * m * (d ** r) <= e2 * rm * n_T, f"Theorem 1(c) upper bound failed at m={m}, T={T}")
            balanced_checks += 1

    print(f"Suite 2 PASS: strict Q1 refutation m < p_max^r on all {len(sqfree_composites)} squarefree composites <=105, "
          f"{bound_checks} upper-bound checks, and {balanced_checks} balanced Theta(n^(1/r)) checks.")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2 — Exact Lucas Vanishing Identity (Lemma 2.2) &
#          Prime-Power Reduction (Lemma 2.1 / lem:ppk)
# ---------------------------------------------------------------------------
def suite_3_lucas_and_ppk():
    # 3A: Verify exact Lucas containment binomial C((2p+1)*p^t - u, p^t) mod p == (1 if u==0 else 0)
    lucas_cases = [(2, 0), (2, 1), (2, 2), (2, 3), (3, 0), (3, 1), (3, 2),
                   (5, 0), (5, 1), (5, 2), (7, 0), (7, 1), (11, 0), (11, 1), (13, 0), (13, 1)]
    lucas_entries = 0
    for p, t in lucas_cases:
        pt = p ** t
        K = (2 * p + 1) * pt
        assert_eq(math.comb(K, pt) % p, 1, f"Lucas u=0 failed at p={p}, t={t}")
        for u in range(1, pt + 1):
            assert_eq(math.comb(K - u, pt) % p, 0, f"Lucas u={u} failed at p={p}, t={t}")
            lucas_entries += 1

    # 3B: Exhaustive exact verification of Lemma 2.1 (Beigel / lem:ppk) on H in [0..5*p^e]
    ppk_checks = 0
    for p, e in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2)):
        pe = p ** e
        for H in range(5 * pe + 1):
            val = 0
            for i in range(e):
                term = math.comb(H, p ** i) % p
                prod = 1
                for a in range(i):
                    c_a = math.comb(H, p ** a) % p
                    prod = (prod * (1 - pow(c_a, p - 1, p))) % p
                val = (val + term * prod) % p
            assert_eq(val == 0, (H % pe) == 0, f"lem:ppk failed at p={p}, e={e}, H={H}")
            ppk_checks += 1

    # 3C: Explicit multilinear polynomial test of Lemma 2.1 degree bound d*(2*p^(e-1)-1)
    # Test g(x1,x2,x3) = 1 + 2*x1 + x2 + 3*x3 (deg d=1) over Z_4 (p=2, e=2 => bound 1*(4-1)=3)
    # Construct h explicitly from E_1(x) and E_2(x) of the 7 unit monomials [1, x1, x1, x2, x3, x3, x3]
    for bits in itertools.product((0, 1), repeat=3):
        x1, x2, x3 = bits
        g_val = (1 + 2 * x1 + x2 + 3 * x3) % 4
        # List of 7 unit-coefficient monomial evaluations (each degree <= 1)
        mons = [1, x1, x1, x2, x3, x3, x3]
        e1 = sum(mons) % 2
        e2 = sum(mons[a] * mons[b] for a in range(7) for b in range(a + 1, 7)) % 2
        # deg(e1) <= 1, deg(e2*(1 - e1)) <= 2 + 1 = 3 = 1*(2*2^1 - 1)
        h_val = (e1 + e2 * (1 - e1)) % 2
        assert_eq(h_val == 0, g_val == 0, f"explicit Z_4 poly lem:ppk mismatch at {bits}")

    print(f"Suite 3 PASS: exact Lucas vanishing ({lucas_entries} entries across {len(lucas_cases)} (p,t) pairs) "
          f"and Beigel lem:ppk ({ppk_checks} integer checks + explicit Z_4 multilinear test).")


# ---------------------------------------------------------------------------
# Suite 4: Theorem 2 — Direct Non-Symmetric Exact Gaussian Elimination Over
#          F_2 and F_3 on Single-Block and 2-Block F_s Instances
# ---------------------------------------------------------------------------
def rank_mod_p(rows, ncols, p):
    """Exact Gaussian elimination rank over F_p (rows is list of lists of ints mod p)."""
    mat = [r[:] for r in rows]
    r_idx = 0
    for c in range(ncols):
        piv = None
        for i in range(r_idx, len(mat)):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r_idx], mat[piv] = mat[piv], mat[r_idx]
        inv = pow(mat[r_idx][c], p - 2, p)
        row_p = [(v * inv) % p for v in mat[r_idx]]
        mat[r_idx] = row_p
        for i in range(r_idx + 1, len(mat)):
            f = mat[i][c] % p
            if f != 0:
                row_i = mat[i]
                for j in range(c, ncols):
                    row_i[j] = (row_i[j] - f * row_p[j]) % p
        r_idx += 1
    return r_idx


def suite_4_nonsym_elimination():
    # 4A: Single-block Lemma 2.2 check over F_2:
    # p=2, t=1 => n_2 = 12, A_2 = 2, B_2 = 10, max degree d = 2 (C(12,<=2) = 79 monomials)
    # p=3, t=0 => n_3 = 8,  A_3 = 1, B_3 = 7,  max degree d = 1 (C(8,<=1) = 9 monomials)
    # p=2, t=0 => n_2 = 6,  A_2 = 1, B_2 = 5,  max degree d = 1 (C(6,<=1) = 7 monomials)
    def verify_block_vanishing(p, n_vars, A_wt, B_wt, max_deg):
        mons = []
        for k in range(max_deg + 1):
            mons.extend(itertools.combinations(range(n_vars), k))
        ncols = len(mons)

        def eval_row(ones_set):
            return [1 if all(idx in ones_set for idx in S) else 0 for S in mons]

        rows_B = [eval_row(set(c)) for c in itertools.combinations(range(n_vars), B_wt)]
        rows_A = [eval_row(set(c)) for c in itertools.combinations(range(n_vars), A_wt)]
        rk_B = rank_mod_p(rows_B, ncols, p)
        rk_AB = rank_mod_p(rows_B + rows_A, ncols, p)
        # Vanishing on all weight-B inputs forces vanishing on all weight-A inputs iff rk_AB == rk_B!
        assert_eq(rk_AB, rk_B, f"non-sym vanishing failed at p={p}, n={n_vars}, A={A_wt}, B={B_wt}, d={max_deg}")
        return rk_B, ncols

    r1, c1 = verify_block_vanishing(2, 12, 2, 10, 2)
    r2, c2 = verify_block_vanishing(3, 8, 1, 7, 1)
    r3, c3 = verify_block_vanishing(2, 6, 1, 5, 1)

    # 4B: Full 2-block Z_6 instance of F_s (block 1: p=2, t=0, n1=6, A1=1, B1=5;
    # block 2: p=3, t=0, n2=8, A2=1, B2=7; total n = 14 variables, degree d = 1, 15 monomials):
    # Verify over BOTH F_2 and F_3 that EVERY degree-1 polynomial vanishing on all NO-inputs
    # (|x1|=B1 or |x2|=B2) vanishes identically on ALL YES-inputs (|x1|=A1 and |x2|=A2)!
    n1, A1, B1 = 6, 1, 5
    n2, A2, B2 = 8, 1, 7
    n_tot = n1 + n2
    # Monomials of degree <= 1: constant 1 plus x_0..x_{13}
    ncols = 1 + n_tot
    yes_rows = []
    no_rows = []
    wt1_A = [set(c) for c in itertools.combinations(range(n1), A1)]
    wt1_B = [set(c) for c in itertools.combinations(range(n1), B1)]
    wt2_A = [{n1 + j for j in c} for c in itertools.combinations(range(n2), A2)]
    wt2_B = [{n1 + j for j in c} for c in itertools.combinations(range(n2), B2)]

    def row_deg1(S):
        return [1] + [1 if i in S else 0 for i in range(n_tot)]

    for s1 in wt1_A:
        for s2 in wt2_A:
            yes_rows.append(row_deg1(s1 | s2))
    for s1 in wt1_A:
        for s2 in wt2_B:
            no_rows.append(row_deg1(s1 | s2))
    for s1 in wt1_B:
        for s2 in wt2_A:
            no_rows.append(row_deg1(s1 | s2))
    for s1 in wt1_B:
        for s2 in wt2_B:
            no_rows.append(row_deg1(s1 | s2))

    for p in (2, 3):
        rk_no = rank_mod_p(no_rows, ncols, p)
        rk_all = rank_mod_p(no_rows + yes_rows, ncols, p)
        assert_eq(rk_all, rk_no, f"2-block Z_6 degree-1 lower bound failed mod {p}")

    print(f"Suite 4 PASS: exact non-symmetric elimination verified (F_2 n=12 d=2 rk={r1}/{c1}; "
          f"F_3 n=8 d=1 rk={r2}/{c2}; F_2 n=6 d=1 rk={r3}/{c3}; full 2-block Z_6 n=14 d=1 impossible).")


# ---------------------------------------------------------------------------
# Suite 5: Corollary 2.2 — Exact Encoding Headroom, Exact Q(sqrt(p))
#          Householder Gate U_p, & Exact Rational Matrix Grover Simulation
# ---------------------------------------------------------------------------
def suite_5_exact_grover_eqp():
    # 5A: Verify exact padding arithmetic AND oracle encoding headroom n_j < n_tilde < 2^(L(s)-b_blk)
    for m in (2, 4, 6, 10, 12, 15, 30, 60):
        facs = factorize(m)
        r = len(facs)
        p_max = facs[-1][0]
        b_blk = 0 if r == 1 else (r - 1).bit_length()
        # Least C_m >= 2 with 2^C_m > 8 * r * p_max^2
        C_m = 2
        while (1 << C_m) <= 8 * r * p_max * p_max:
            C_m += 1
        assert_true(r <= (1 << b_blk) < 2 * r, f"b_blk bound failed at m={m}")
        for s in (1, 2, 3):
            L_s = 2 * s + C_m
            assert_true(L_s >= 4, f"L(s) < 4 at m={m}, s={s}")
            cap = 1 << (L_s - b_blk)
            for p, _ in facs:
                t_j = 1
                while p ** t_j < (1 << s):
                    t_j += 1
                pt = p ** t_j
                n_j = (2 * p + 2) * pt
                A_j = pt
                B_j = (2 * p + 1) * pt
                D_0 = (p - 1) * pt
                D_1 = (p - 1) * pt
                n_tilde = n_j + D_0 + D_1
                assert_eq(n_tilde, 4 * p * pt, f"n_tilde mismatch at m={m}, s={s}, p={p}")
                assert_true(n_j < n_tilde < cap, f"encoding headroom failed at m={m}, s={s}, p={p}")
                marked_on_B = (n_j - B_j) + D_0
                marked_on_A = (n_j - A_j) + D_0
                assert_eq(4 * marked_on_B, n_tilde, f"marked_on_B != n_tilde/4 at p={p}, t={t_j}")
                assert_eq(4 * marked_on_A, 3 * n_tilde, f"marked_on_A != 3*n_tilde/4 at p={p}, t={t_j}")

    # 5B: Exact algebraic verification of Householder gate U_p = I - (2/||v||^2) v v^T over Q(sqrt(p))!
    # Represent elements of Q(sqrt(p)) as exact pairs (a, b) = a + b*sqrt(p) with Fraction coefficients.
    for p in (2, 3, 5, 7, 11):
        b_j = (p - 1).bit_length()
        dim = 1 << b_j
        zero = (Fraction(0, 1), Fraction(0, 1))
        one = (Fraction(1, 1), Fraction(0, 1))

        def qadd(x, y):
            return (x[0] + y[0], x[1] + y[1])

        def qsub(x, y):
            return (x[0] - y[0], x[1] - y[1])

        def qmul(x, y):
            return (x[0] * y[0] + p * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

        def qinv(x):
            # 1 / (a + b*sqrt(p)) = (a - b*sqrt(p)) / (a^2 - p*b^2)
            den = x[0] * x[0] - p * x[1] * x[1]
            assert_true(den != 0, f"zero norm in Q(sqrt({p}))")
            return (x[0] * Fraction(1, den), -x[1] * Fraction(1, den))

        inv_sqrt_p = (Fraction(0, 1), Fraction(1, p))  # sqrt(p)/p = 1/sqrt(p)
        w = [inv_sqrt_p if i < p else zero for i in range(dim)]
        e0 = [one if i == 0 else zero for i in range(dim)]
        v = [qsub(e0[i], w[i]) for i in range(dim)]
        norm_sq = zero
        for vi in v:
            norm_sq = qadd(norm_sq, qmul(vi, vi))
        # Exact ||v||^2 = 2 - 2/sqrt(p)
        assert_eq(norm_sq, (Fraction(2, 1), Fraction(-2, p)), f"Householder ||v||^2 mismatch at p={p}")
        coeff = qmul((Fraction(2, 1), Fraction(0, 1)), qinv(norm_sq))
        U = []
        for i in range(dim):
            row = []
            for j in range(dim):
                delta = one if i == j else zero
                entry = qsub(delta, qmul(coeff, qmul(v[i], v[j])))
                row.append(entry)
            U.append(row)
        # Verify U^T == U, U * U == I, and U * e0 == w
        for i in range(dim):
            assert_eq(U[i][0], w[i], f"U_p * e0 != w at p={p}, i={i}")
            for j in range(dim):
                assert_eq(U[i][j], U[j][i], f"U_p not symmetric at p={p}, ({i},{j})")
                dot = zero
                for k in range(dim):
                    dot = qadd(dot, qmul(U[i][k], U[k][j]))
                assert_eq(dot, one if i == j else zero, f"U_p^2 != I at p={p}, ({i},{j})")

    # 5C: Full exact Fraction state-vector simulation of 1 Grover iteration on ALL n_tilde basis states!
    # Test p=2 (t=0 => n_tilde=8), p=3 (t=0 => n_tilde=12), p=5 (t=0 => n_tilde=20), p=2 (t=1 => n_tilde=16).
    for p, t in ((2, 0), (3, 0), (5, 0), (2, 1)):
        pt = p ** t
        n_j = (2 * p + 2) * pt
        A_j = pt
        B_j = (2 * p + 1) * pt
        D_0 = (p - 1) * pt
        n_tilde = 4 * p * pt

        for label, wt, expected_marked_prob in (("B_j", B_j, Fraction(1, 1)), ("A_j", A_j, Fraction(0, 1))):
            # Construct concrete oracle string x of length n_j with exact weight wt
            x_bits = [1] * wt + [0] * (n_j - wt)
            f_vals = []
            for u in range(n_tilde):
                if u < n_j:
                    f_vals.append(1 - x_bits[u])
                elif u < n_j + D_0:
                    f_vals.append(1)
                else:
                    f_vals.append(0)

            # Exact vector evolution: let v0 = (1, 1, ..., 1) represent sqrt(n_tilde) * |s_j> (purely integer!)
            # O * v0 has entry (-1)^f(u); mean = (1/n_tilde) * sum_u (-1)^f(u) is an exact Fraction!
            ov0 = [(-1 if f == 1 else 1) for f in f_vals]
            mean = Fraction(sum(ov0), n_tilde)
            # G * v0 = (2|s><s| - I) O v0 has entry 2*mean - ov0[u] (scaled by sqrt(n_tilde))
            gv0 = [2 * mean - val for val in ov0]
            # Exact probabilities: |<u | G | s_j>|^2 = gv0[u]^2 / n_tilde
            total_prob = sum(val * val for val in gv0) * Fraction(1, n_tilde)
            marked_prob = sum(gv0[u] * gv0[u] for u in range(n_tilde) if f_vals[u] == 1) * Fraction(1, n_tilde)
            assert_eq(total_prob, Fraction(1, 1), f"unitarity check failed at p={p}, t={t}, {label}")
            assert_eq(marked_prob, expected_marked_prob,
                      f"exact Grover probability failed at p={p}, t={t}, {label}")

    print("Suite 5 PASS: exact encoding headroom, exact Q(sqrt(p)) Householder gates U_p (p=2,3,5,7,11), "
          "& full-state Fraction Grover simulation (prob=1 on B_j, prob=0 on A_j) verified.")


def ast_zero_float_self_check():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_divs = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            float_divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
    assert_eq((float_lits, float_divs, float_calls), (0, 0, 0),
              f"AST zero-float audit failed: {(float_lits, float_divs, float_calls)}")


def main():
    ast_zero_float_self_check()
    suite_1_exact_sym_degree()
    suite_2_q1_refutation_and_bounds()
    suite_3_lucas_and_ppk()
    suite_4_nonsym_elimination()
    suite_5_exact_grover_eqp()
    print("PASS")


if __name__ == "__main__":
    main()
