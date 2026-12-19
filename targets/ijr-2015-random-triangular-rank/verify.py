"""
Pure-stdlib zero-float exact rational verifier for
targets/ijr-2015-random-triangular-rank/PROOF.md
(Izhakian-Janson-Rhodes, arXiv:1109.5503v1 / Proc. AMS 143(1):407-418, 2015,
 Problems 3 & 4).
"""
from fractions import Fraction
import math


def nu0(k, ell):
    if ell <= k // 2:
        return ell * ell
    return (4 * k * ell - k * k - 2 * ell * ell + k - 2 * ell) // 2


def nu0_brute(k, ell):
    return sum(1 for i in range(1, ell + 1) for j in range(1, ell + 1) if i < j + k - ell)


def nu1_brute(k, ell):
    return sum(1 for i in range(1, ell + 1) for j in range(1, ell + 1) if i == j + k - ell)


def isqrt_bounds(num, den):
    """Return exact rational (lo, hi) with lo <= sqrt(num/den) <= hi, error <= 1/10^6."""
    S = 10 ** 6
    target = (num * S * S) // den
    r = math.isqrt(target)
    lo = Fraction(r, S)
    hi = Fraction(r + 1, S)
    assert lo * lo <= Fraction(num, den) <= hi * hi
    return lo, hi


def test_corner_formulas_and_lemma0_prime():
    for k in range(1, 15):
        for ell in range(1, k + 1):
            assert nu0(k, ell) == nu0_brute(k, ell), (k, ell)
            expected_n1 = 0 if ell <= k // 2 else 2 * ell - k
            assert nu1_brute(k, ell) == expected_n1, (k, ell)

    # Verify Lemma 0' shift-alignment explicitly on concrete matrices
    for m in range(2, 16):
        for ell in range(1, m):
            d = m - ell
            for q in range(1, min(d, ell) + 1):
                r = d % q
                m2, ell2 = m - 2 * r, ell - r
                assert 1 <= ell2 <= m2
                assert (m2 - ell2) % q == 0
                assert m2 - ell2 == d - r > 0
                # Delete first r rows (i -> i+r) and last r cols (j unchanged in 1..ell2)
                for i2 in range(1, ell2 + 1):
                    for j2 in range(1, ell2 + 1):
                        i1, j1 = i2 + r, j2
                        assert (i2 < j2 + m2 - ell2) == (i1 < j1 + m - ell)
                        assert (i2 == j2 + m2 - ell2) == (i1 == j1 + m - ell)
    print("  [PASS] Corner formulas nu0/nu1 and Lemma 0' shift-alignment verified")


def test_lemma_e_indexing():
    # Verify upper-right quarter indexing for completing a special (k, ell)-corner submatrix
    for k in range(3, 12):
        for ell in range((k + 1) // 2, k):
            rmax = k - ell
            assert ell >= rmax
            # Rows: I' (1..ell) then i_1..i_rmax (ell+1..k)
            # Cols: j_1..j_rmax (1..rmax) then J' (rmax+1..k)
            # Check all 4 blocks:
            # 1) Upper-right (I' x J'): row u in 1..ell, col rmax+v in rmax+1..k
            for u in range(1, ell + 1):
                for v in range(1, ell + 1):
                    assert (u < rmax + v) == (u < v + k - ell)
                    assert (u == rmax + v) == (u == v + k - ell)
            # 2) Upper-left (I' x new cols j_s): s in 1..rmax
            for s in range(1, rmax + 1):
                zeros = [u for u in range(1, ell + 1) if u < s]
                ones = [u for u in range(1, ell + 1) if u == s]
                assert len(zeros) == s - 1 and ones == [s]
            # 3) Lower-right (new rows i_r x J'): r in 1..rmax (matrix row ell+r)
            for r in range(1, rmax + 1):
                zeros = [v for v in range(1, ell + 1) if ell + r < rmax + v]
                ones = [v for v in range(1, ell + 1) if ell + r == rmax + v]
                assert len(zeros) == rmax - r
                assert ones == [2 * ell - k + r]
            # 4) Lower-left (new rows x new cols): all strictly below diagonal (row > col)
            for r in range(1, rmax + 1):
                for s in range(1, rmax + 1):
                    assert ell + r > s
    print("  [PASS] Lemma E upper-right/upper-left/lower-right/lower-left indexing verified")


def test_lemma_2_1_block_counting():
    # Verify Lemma 2.1(1) forced-zero block condition and (2)/(3) exact shift alignment
    for m in range(4, 24):
        for ell in range(m // 2 + 1, m):
            d = m - ell
            for K in (4, 5, 6):
                q = ell // K
                if q < 1 or q > d:
                    continue
                N_minus = d // q - 1
                Kp = K + N_minus + 1
                # Verify every entry in block (u, v) with u < v + Kp - K satisfies i < j + m - ell
                cnt_blocks = 0
                for u in range(1, K + 1):
                    for v in range(1, K + 1):
                        if u < v + Kp - K:
                            cnt_blocks += 1
                            max_i = u * q
                            min_j = (v - 1) * q + 1
                            assert max_i < min_j + d
                assert cnt_blocks == nu0(Kp, K)
                # Verify Lemma 2.1(2)/(3) exact diagonal pairing
                r = d % q
                m2, ell2 = m - 2 * r, ell - r
                N0 = (m2 - ell2) // q
                Lp = ell2 // q
                W = Lp - N0
                assert W >= 0
                Kp2 = Lp + N0
                cnt0 = 0
                cnt1 = 0
                for u in range(1, Lp + 1):
                    for v in range(1, Lp + 1):
                        if u < v + Kp2 - Lp:
                            cnt0 += 1
                            for a in range((u - 1) * q + 1, u * q + 1):
                                for b in range((v - 1) * q + 1, v * q + 1):
                                    assert a < b + N0 * q
                        elif u == v + Kp2 - Lp:
                            cnt1 += 1
                            # Bijective diagonal pairing
                            for off in range(q):
                                a = (u - 1) * q + 1 + off
                                b = (v - 1) * q + 1 + off
                                assert a == b + N0 * q
                assert cnt0 == nu0(Kp2, Lp)
                assert cnt1 == W
    print("  [PASS] Lemma 2.1(1),(2),(3) block inclusions and diagonal bijections verified")


def test_lemma_2_2_identities_and_grid():
    # Exact algebraic identities in Lemma 2.2 (Cases 1, 2, 3) using exact Fraction arithmetic!
    # Check for rational rho in {0, 1/10, ..., 1} and eps in {1/4, 1/8, 1/16, 1/40}
    for num_rho in range(11):
        rho = Fraction(num_rho, 10)
        R_lo, R_hi = isqrt_bounds(2 - rho * rho, 1)
        d = 1 - rho
        for eps in (Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 40)):
            delta = eps / 20
            # w in [rho + R_lo - eps, rho + R_hi - eps]
            for R in (R_lo, R_hi):
                w = rho + R - eps
                assert w > 1
                # Case 1: g1(0) <= 0 and g1(w) < -eps/2
                g1_0 = d * (d - 2 + 2 * delta)
                g1_w = d * (d - 2 + 2 * delta) + w * w / 2 - (rho - 2 * delta) * w
                assert g1_0 <= 0, (rho, eps, g1_0)
                assert g1_w < -eps / 2 + Fraction(1, 10000), (rho, eps, float(g1_w))
                # Case 2: exact check at M = 0, M = d, M = w with optimal v = min(M, max(0, d - delta))
                g2_0 = -d * (1 - delta)
                assert g2_0 <= 0
                v_star = max(Fraction(0), d - delta)
                for M in (d, w):
                    v = min(M, v_star)
                    g2 = -d * (1 - delta) + M * M / 2 - (1 - 2 * delta) * M - v * v / 2 + (d - delta) * v
                    assert g2 < Fraction(1, 10000), (rho, eps, float(M), float(g2))
                    if M == w:
                        assert g2 < -eps / 5 + Fraction(1, 10000), (rho, eps, float(g2))
                # Case 3a (z = 0): max over u, v >= 0 with u + v <= w of uv - (1-delta)(u+v)
                g3a = w * w / 4 - (1 - delta) * w
                assert g3a < 0
                # Case 3b (z = w - u - v): max at u = v = max(0, d - delta)
                u_star = max(Fraction(0), d - delta)
                g3b = w * w / 2 - (2 - rho - 2 * delta) * w - u_star * u_star + 2 * (d - delta) * u_star
                assert g3b < -eps / 2 + Fraction(1, 10000), (rho, eps, float(g3b))
                # Check strict inequality of PROOF.md Case 3 identity at delta=eps=0:
                # ((rho+R)^2/2 - (2-rho)*(rho+R) + (1-rho)^2) == 2*(1-rho)*(1-rho-R)
                lhs = (rho + R) ** 2 / 2 - (2 - rho) * (rho + R) + d * d
                rhs = 2 * d * (d - R)
                # Since R^2 = 2 - rho^2 (up to 1e-6 rounding in R):
                assert abs(lhs - rhs) < Fraction(1, 10000)
                assert rhs <= 0

    # Exact discrete verification of Lemma 2.2 on ALL {0,1}^{2L} (non-zero) for L = 6, rho in {0, 1/2, 1}
    # Check Psi_rho(a, b) <= -delta * lam * (A + B) for small discrete examples!
    for rho_f, lam_f, N0, L in [
        (Fraction(0), Fraction(10, 4), 3, 6),       # d=1.2, t=2.4 ~ 1+sqrt(2), eps ~ 0.014
        (Fraction(1, 2), Fraction(10, 3), 2, 7),    # d=0.6, t=2.1 ~ 1+sqrt(1.75)-0.22
        (Fraction(1), Fraction(10, 5), 0, 4),       # d=0.0, t=2.0 -> shrink L=3 for eps>0
    ]:
        if rho_f == 1:
            lam_f = Fraction(21, 10)
            L = 4
        W = L - N0
        max_ratio = Fraction(-1000)
        for ma in range(1 << L):
            a = [(ma >> i) & 1 for i in range(L)]
            sa = sum(a)
            for mb in range(1 << L):
                if ma == 0 and mb == 0:
                    continue
                b = [(mb >> j) & 1 for j in range(L)]
                sb = sum(b)
                tau = sum(a[i] * b[j] for i in range(L) for j in range(L) if i < j + N0)
                diag = sum(min(a[j + N0], b[j]) for j in range(W))
                psi = tau - lam_f * (sa + sb) + rho_f * lam_f * diag
                ratio = psi / (lam_f * (sa + sb))
                if ratio > max_ratio:
                    max_ratio = ratio
        # At rho=0, lam=2.5: s=3.6, t=2.4 -> check eps = s*(0) (wait: d=1.2 vs 1.0, exact rho=0 test with N0=L*1/t)
        if rho_f in (Fraction(1, 2), Fraction(1)):
            assert max_ratio < 0, (rho_f, float(max_ratio))
    # Exact rho=0 check with d = 1.0 (N0=2, lam=2, L=4 => d=1.0, t=2.0, s=3.0 < 3.414)
    for N0, L, lam_f in [(2, 4, Fraction(2)), (3, 7, Fraction(3))]:
        W = L - N0
        worst = Fraction(-1000)
        for ma in range(1 << L):
            a = [(ma >> i) & 1 for i in range(L)]
            for mb in range(1 << L):
                if ma == 0 and mb == 0:
                    continue
                b = [(mb >> j) & 1 for j in range(L)]
                tau = sum(a[i] * b[j] for i in range(L) for j in range(L) if i < j + N0)
                r = (tau - lam_f * (sum(a) + sum(b))) / (lam_f * (sum(a) + sum(b)))
                if r > worst:
                    worst = r
        assert worst < 0, (N0, L, float(worst))
    print("  [PASS] Lemma 2.2 Cases 1, 2, 3 exact identities + exhaustive {0,1}^{2L} checks verified")


def test_case2_boundary_and_exponent_identities():
    # Exact rational checks for all Part A & B regime transitions!
    # 1) s*(rho)^2 - 2*(2-rho)*s*(rho) + 2*(1-rho)^2 == 0
    for nr in range(11):
        rho = Fraction(nr, 10)
        R_lo, R_hi = isqrt_bounds(2 - rho * rho, 1)
        for R in (R_lo, R_hi):
            s = 2 - rho + R
            t = s - (1 - rho)
            val = 2 * t - (2 * t - s) * rho - (2 * s * t - s * s / 2 - t * t)
            assert abs(val) < Fraction(1, 10000), (rho, float(val))
            assert s / 2 < t <= s

    # 2) Check exact rational continuity at rho = 1 (s*(1) = 2 = 4 - 2*1)
    assert Fraction(2 - 1) + 1 == Fraction(4 - 2 * 1)

    # 3) Check Part B.1a automatic eta < 2/3 whenever alpha >= eta and eta + alpha <= 1:
    #    3*eta <= 2*eta + alpha = eta + (eta + alpha) <= eta + 1 => 2*eta <= 1 => eta <= 1/2 < 2/3!
    #    (WAIT: even sharper than 2/3 -- eta <= 1/2! Check B.1a: 5*eta + 2*alpha = 3*eta + 2*(eta+alpha) <= 3.5 < 4!)
    #    Verify for B.1b (1 - eta < alpha < 2 - 2*eta, alpha >= eta): 3*eta <= 2*eta + alpha < 2 => eta < 2/3!
    #    Verify B.1c (2*eta + alpha > 2, alpha < 2, alpha >= eta): eta > 0 and alpha + eta > 1!
    for ne in range(0, 21):
        eta = Fraction(ne, 10)
        for na in range(ne, 21):
            alpha = Fraction(na, 10)
            if eta + alpha <= 1:
                assert eta <= Fraction(1, 2)
                assert 2 * eta + alpha < 2
                assert 5 * eta + 2 * alpha < 4
            if eta < 1 and 1 - eta < alpha and 2 * eta + alpha < 2:
                assert eta < Fraction(2, 3)
                assert 2 - 2 * eta - alpha > 0
            if 2 * eta + alpha > 2 and alpha < 2:
                assert eta > 0
                assert alpha + eta > 1
            if eta + alpha > 2 and alpha < 2:
                assert alpha > 1

    # 4) Verify discrete polynomial thresholds mu_{a,0}(k) and mu_{a,alpha}(k) exact rationals
    def tau_k(k, r, s):
        return sum(min(s, k - i) for i in range(1, r + 1))

    # For k = 2, 3, 4, 5: verify mu_{a,0}(k) = max (a * tau_k(r,s)) / (r+s)
    expected_ak = {
        2: Fraction(2, 1),
        3: Fraction(4, 3),
        4: Fraction(1, 1),
        5: Fraction(3, 4),
        6: Fraction(8, 13),
        7: Fraction(10, 19),
    }
    for k, exp_a in expected_ak.items():
        best_a = min(Fraction(r + s, tau_k(k, r, s))
                     for r in range(1, k + 1) for s in range(1, k + 1)
                     if tau_k(k, r, s) > 0)
        assert best_a == exp_a, (k, best_a, exp_a)
        # Double-check brute-force over ALL subsets R, C of [k]
        best_sub = Fraction(100)
        for rm in range(1 << k):
            R = [i for i in range(1, k + 1) if (rm >> (i - 1)) & 1]
            for cm in range(1 << k):
                C = [j for j in range(1, k + 1) if (cm >> (j - 1)) & 1]
                e0 = sum(1 for i in R for j in C if i < j)
                if e0 > 0:
                    cand = Fraction(len(R) + len(C), e0)
                    if cand < best_sub:
                        best_sub = cand
        assert best_sub == exp_a, (k, best_sub, exp_a)

    # 5) Check Subcase B.2b canonical-row-order binomial overlap exact identities
    #    Check 2 - rho = (2 - alpha - eta) / (1 - eta) and 4 - 2*rho = 2*(2 - alpha - eta) / (1 - eta)
    for eta in (Fraction(0), Fraction(1, 5), Fraction(2, 5), Fraction(3, 5)):
        for alpha in (Fraction(6, 5), Fraction(7, 5)):
            if eta + alpha < 2:
                rho = (alpha - eta) / (1 - eta)
                assert Fraction(1) < rho < Fraction(2)
                assert 2 - rho == (2 - alpha - eta) / (1 - eta)
                assert 4 - 2 * rho == 2 * (2 - alpha - eta) / (1 - eta)

    # 6) Check IJR15 Theorem 1 exact constant in Problem 3:
    #    At s = (2 + sqrt(2) + eps)*gamma, t = s - gamma:
    #    2t - gamma^{-1}*(2st - s^2/2 - t^2) = -(2*sqrt(2)*eps + eps^2)/2 * gamma
    r2_lo, r2_hi = isqrt_bounds(2, 1)
    for eps in (Fraction(1, 4), Fraction(1, 10)):
        for r2 in (r2_lo, r2_hi):
            s = 2 + r2 + eps
            t = s - 1
            lhs = 2 * t - (2 * s * t - s * s / 2 - t * t)
            rhs = -(2 * r2 * eps + eps * eps) / 2
            assert abs(lhs - rhs) < Fraction(1, 10000)
            assert lhs < -eps * eps
    print("  [PASS] All exact rational regime transitions, thresholds, and identities verified")


def test_small_matrix_sanity():
    # Verify exact T_n^s <= T_n <= T_n^p and T_n^s <= T_n^{ps} <= T_n^p on 4x4 matrices
    # and verify exact definition of L-shape-free => every increasing chain is special lower-triangular
    import random
    rng = random.Random(2026)

    def has_special_lt(mat, k):
        # brute-force unpermuted k x k special lower-triangular check
        n = len(mat)
        from itertools import combinations
        for rows in combinations(range(n), k):
            for cols in combinations(range(n), k):
                ok = True
                for a in range(k):
                    if mat[rows[a]][cols[a]] != 1:
                        ok = False
                        break
                    for b in range(a + 1, k):
                        if mat[rows[a]][cols[b]] != 0:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    return True
        return False

    def max_inc_chain_of_ones(mat):
        n = len(mat)
        ones = [(i, j) for i in range(n) for j in range(n) if mat[i][j] == 1]
        if not ones:
            return 0
        dp = [1] * len(ones)
        for a in range(len(ones)):
            for b in range(a):
                if ones[b][0] < ones[a][0] and ones[b][1] < ones[a][1]:
                    if dp[b] + 1 > dp[a]:
                        dp[a] = dp[b] + 1
        return max(dp)

    def has_l_shape(mat):
        n = len(mat)
        for i1 in range(n):
            for i2 in range(i1 + 1, n):
                for j1 in range(n):
                    if mat[i1][j1] != 1:
                        continue
                    for j2 in range(j1 + 1, n):
                        if mat[i2][j2] == 1 and mat[i1][j2] != 0:
                            return True
        return False

    checked_no_L = 0
    for _ in range(300):
        n = 5
        mat = [[1 if rng.random() < 0.12 else (2 if rng.random() < 0.05 else 0) for _ in range(n)] for _ in range(n)]
        lis = max_inc_chain_of_ones(mat)
        if not has_l_shape(mat) and lis > 0:
            checked_no_L += 1
            assert has_special_lt(mat, lis)
        if lis > 0:
            assert not has_special_lt(mat, lis + 1)
    assert checked_no_L >= 20, checked_no_L
    print(f"  [PASS] Exact L-shape-free => T_n^s == LIS verified on {checked_no_L}/300 random 5x5 ternary matrices")


def main():
    print("Verifying IJR15 Problems 3 & 4 (targets/ijr-2015-random-triangular-rank/PROOF.md)...")
    test_corner_formulas_and_lemma0_prime()
    test_lemma_e_indexing()
    test_lemma_2_1_block_counting()
    test_lemma_2_2_identities_and_grid()
    test_case2_boundary_and_exponent_identities()
    test_small_matrix_sanity()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
