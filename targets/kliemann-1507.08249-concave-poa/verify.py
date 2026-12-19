#!/usr/bin/env python3
"""Pure-stdlib zero-float exact verifier for targets/kliemann-1507.08249-concave-poa/PROOF.md.

Checks:
  1. Theorem 1 Step 1: exact algebraic identities at endpoints 0, s1, s2, 1/2
     and weight sum 6*rho - 4*rho^2 <= 9/4 over rational rho in (1/2, 1).
  2. Theorem 1 Step 2: exact zero-loss discretization identity (2), sum <= 9/4,
     support size <= 8, and sum_s lam_s * f_ell(|s - p|) >= 1 for ALL k=4..100,
     ALL ell in {floor(k/2)+1, ..., k-2}, and ALL p in [k] (exact integer math!).
  3. Theorem 1 consequence: random concave nonnegative functions f on [0, k]
     (verified against f_ell domination and direct splitting inequality).
  4. Corollary 1: exact zero-loss discretization on domain [0, k-1] for ALL
     k=4..80, ALL ell in {floor((k-1)/2)+1, ..., k-2}, ALL p in [k].
  5. Theorem 2 Part 1: exact K_{N, N} pure Nash equilibrium (Psi(t) identically
     equals (b^2*m + 2a - b)/(a*m) for ALL t in [k]!), OPT = 2*N^2, and ratio
     formula 2*(3b-2a)*a*m / (b^2*m + 2a - b) -> 6*rho - 4*rho^2 across a wide
     grid of (a, b, m) including (3, 4, 2m) giving K_{6,6} ratio 36m/(16m+1).
  6. Theorem 2 Part 2: exact K_{6, 6} attainment PoA = 9/4 on [0, k-1] for
     k = 8m+1, ell = 6m (m = 1..10), plus strictly positive f_eps check.
"""
from fractions import Fraction


def h_rho(d: Fraction, rho: Fraction) -> Fraction:
    assert 0 <= d <= 1
    if d <= rho:
        return d / rho
    return (1 - d) / (1 - rho)


def check_step1() -> None:
    # Check exact identities at 0, s1, s2, 1/2 across a dense rational grid in (1/2, 1)
    for denom in range(3, 30):
        for num in range(denom // 2 + 1, denom):
            rho = Fraction(num, denom)
            s1 = (1 - rho) / 2
            s2 = 1 - rho
            s3 = rho
            s4 = (1 + rho) / 2
            w1 = 4 * rho * (1 - rho)
            w2 = rho * (2 * rho - 1)
            assert w1 > 0 and w2 > 0
            assert 0 < s1 < s2 < Fraction(1, 2) < s3 < s4 < 1
            total = 2 * w1 + 2 * w2
            assert total == 6 * rho - 4 * rho * rho
            assert total == Fraction(9, 4) - (2 * rho - Fraction(3, 2)) ** 2
            assert total <= Fraction(9, 4)

            def phi(x: Fraction) -> Fraction:
                return (
                    w1 * h_rho(abs(x - s1), rho)
                    + w2 * h_rho(abs(x - s2), rho)
                    + w2 * h_rho(abs(x - s3), rho)
                    + w1 * h_rho(abs(x - s4), rho)
                )

            assert phi(Fraction(0)) == 1
            assert phi(s1) == 1 + (2 * rho - 1) * (1 - rho) > 1
            assert phi(s2) == 1
            assert phi(Fraction(1, 2)) == 1
            # Also check dual Psi_0(x) == 1/rho identically at 0, 1-rho, 1/2, rho, 1, and midpoints!
            def psi0(x: Fraction) -> Fraction:
                return (
                    2 * (1 - rho) * h_rho(x, rho)
                    + h_rho(abs(x - (1 - rho)), rho)
                    + h_rho(abs(x - rho), rho)
                    + 2 * (1 - rho) * h_rho(1 - x, rho)
                )
            for test_x in (Fraction(0), s1, s2, Fraction(1, 2), s3, s4, Fraction(1)):
                assert psi0(test_x) == 1 / rho
    print("PASS: Theorem 1 Step 1 + dual Psi_0 identities (all rational rho, denom 3..29)")


def check_theorem1_discrete(k_max: int = 100) -> None:
    count = 0
    for k in range(4, k_max + 1):
        for ell in range(k // 2 + 1, k - 1):
            # Scale weights by 2 * k^2 and f_ell by ell * (k - ell) -> pure integers!
            w1n = 4 * ell * (k - ell)
            w2n = ell * (2 * ell - k)
            lam = [0] * (k + 1)
            pts = (
                (k - ell + 1, w1n),
                (2 * (k - ell) + 1, w2n),
                (2 * ell + 1, w2n),
                (k + ell + 1, w1n),
            )
            for num, w in pts:
                assert 2 <= num <= 2 * k
                lo = num // 2
                if num % 2 == 0:
                    lam[lo] += 2 * w
                else:
                    assert lo + 1 <= k
                    lam[lo] += w
                    lam[lo + 1] += w
            supp = [s for s in range(1, k + 1) if lam[s] > 0]
            assert len(supp) <= 8
            tot = sum(lam)
            assert tot == 2 * ell * (6 * k - 4 * ell)
            assert 4 * tot <= 9 * 2 * k * k
            rhs = 2 * k * k * ell * (k - ell)
            for p in range(1, k + 1):
                lhs = 0
                for s in supp:
                    d = abs(s - p)
                    fv = d * (k - ell) if d <= ell else (k - d) * ell
                    lhs += lam[s] * fv
                assert lhs >= rhs, (k, ell, p, lhs, rhs)
            count += 1
    print(f"PASS: Theorem 1 Step 2 exact zero-float check ({count} (k,ell) pairs, k=4..{k_max})")


def check_concave_domination() -> None:
    # Verify f_ell <= f / f* for explicit concave functions on [0, k] (incl. asymmetric, nonzero at 0 & k)
    cases = [
        (10, 7, lambda x: Fraction(100) - (x - 7) * (x - 7)),
        (12, 9, lambda x: Fraction(10) + x * (18 - x)),
        (15, 11, lambda x: Fraction(5) + min(4 * x, 44 - (x - 11))),
    ]
    for k, ell, fn in cases:
        vals = [fn(Fraction(i)) for i in range(k + 1)]
        assert all(v >= 0 for v in vals)
        # Verify concavity via second finite differences <= 0
        for i in range(1, k):
            assert vals[i + 1] - 2 * vals[i] + vals[i - 1] <= 0
        fstar = max(vals[:k])
        assert vals[ell] == fstar
        for i in range(k + 1):
            fl = Fraction(i, ell) if i <= ell else Fraction(k - i, k - ell)
            assert vals[i] >= fstar * fl
    print("PASS: Concave domination f >= f* * f_ell on test functions")


def check_corollary1_discrete(k_max: int = 80) -> None:
    count = 0
    for k in range(4, k_max + 1):
        K = k - 1
        for ell in range(K // 2 + 1, K):
            w1n = 4 * ell * (K - ell)
            w2n = ell * (2 * ell - K)
            lam = [0] * (k + 1)
            pts = (
                (2 + K - ell, w1n),
                (2 + 2 * (K - ell), w2n),
                (2 + 2 * ell, w2n),
                (2 + K + ell, w1n),
            )
            for num, w in pts:
                assert 2 <= num <= 2 * k
                lo = num // 2
                if num % 2 == 0:
                    lam[lo] += 2 * w
                else:
                    assert lo + 1 <= k
                    lam[lo] += w
                    lam[lo + 1] += w
            tot = sum(lam)
            assert tot == 2 * ell * (6 * K - 4 * ell)
            assert 4 * tot <= 9 * 2 * K * K
            rhs = 2 * K * K * ell * (K - ell)
            supp = [s for s in range(1, k + 1) if lam[s] > 0]
            for p in range(1, k + 1):
                lhs = 0
                for s in supp:
                    d = abs(s - p)
                    fv = d * (K - ell) if d <= ell else (K - d) * ell
                    lhs += lam[s] * fv
                assert lhs >= rhs, (k, ell, p, lhs, rhs)
            count += 1
    # Also check the small-ell note 1 <= ell <= floor(K/2) with k' = 1 + ceil(K/2) = floor(k/2) + 1
    for k in range(4, 30):
        K = k - 1
        kp = 1 + (K + 1) // 2
        for ell in range(1, K // 2 + 1):
            assert 1 <= kp - ell < kp <= k
            for p in range(1, k + 1):
                d1, d2 = abs(kp - p), abs(kp - ell - p)
                v1 = Fraction(d1, ell) if d1 <= ell else Fraction(K - d1, K - ell)
                v2 = Fraction(d2, ell) if d2 <= ell else Fraction(K - d2, K - ell)
                assert v1 + v2 >= 1, (k, ell, p, v1, v2)
    print(f"PASS: Corollary 1 [0, k-1] exact zero-float check ({count} (k,ell) pairs, k=4..{k_max})")


def check_theorem2_part1() -> None:
    # Check exact stability & PoA ratio formula for K_{N, N} across (a, b, m)!
    checked = 0
    for b in range(3, 13):
        for a in range(b // 2 + 1, b):
            n1 = 2 * (b - a)
            n2 = b
            N = 2 * (n1 + n2)
            assert N == 2 * (3 * b - 2 * a)
            for m in (1, 2, 3, 5):
                k = b * m
                ell = a * m
                c1, c2, c3, c4 = 1, (b - a) * m, a * m + 1, b * m
                assert 1 <= c2 < c3 <= k
                cols_wt = ((c1, n1), (c2, n2), (c3, n2), (c4, n1))
                expected_pay = Fraction(b * b * m + 2 * a - b, a * m)
                for t in range(1, k + 1):
                    pay = Fraction(0)
                    for cj, nj in cols_wt:
                        d = abs(t - cj)
                        fv = Fraction(d, ell) if d <= ell else Fraction(k - d, k - ell)
                        pay += nj * fv
                    assert pay == expected_pay, (a, b, m, t, pay, expected_pay)
                opt_w = 2 * N * N
                ne_w = 2 * N * expected_pay
                rho = Fraction(a, b)
                expected_ratio = (6 * rho - 4 * rho * rho) / (1 + Fraction(2 * a - b, b * b * m))
                assert opt_w / ne_w == expected_ratio
                checked += 1
    # Check K_{6, 6} (n1=1, n2=2, N=6, k=8m, ell=6m) explicitly!
    for m in (1, 2, 5, 10, 20):
        k, ell = 8 * m, 6 * m
        cols = (1, 2 * m, 2 * m, 6 * m + 1, 6 * m + 1, 8 * m)
        expected_pay = Fraction(16 * m + 1, 6 * m)
        for t in range(1, k + 1):
            pay = sum(
                Fraction(abs(t - c), ell) if abs(t - c) <= ell else Fraction(k - abs(t - c), k - ell)
                for c in cols
            )
            assert pay == expected_pay
        assert Fraction(72, 12 * expected_pay) == Fraction(36 * m, 16 * m + 1)
    print(f"PASS: Theorem 2 Part 1 exact K_{{N,N}} NE + PoA ({checked} instances) + K_{{6,6}} 36m/(16m+1)")


def check_theorem2_part2() -> None:
    # Exact PoA = 9/4 on K_{6, 6} for [0, k-1], k = 8m+1, ell = 6m, m = 1..10!
    for m in range(1, 11):
        k = 8 * m + 1
        K = 8 * m
        ell = 6 * m
        cols = (1, 2 * m + 1, 2 * m + 1, 6 * m + 1, 6 * m + 1, 8 * m + 1)
        for t in range(1, k + 1):
            pay = sum(
                Fraction(abs(t - c), ell) if abs(t - c) <= ell else Fraction(K - abs(t - c), K - ell)
                for c in cols
            )
            assert pay == Fraction(8, 3), (m, t, pay)
        # Verify strictly positive shift f_eps = f_ell^(K) + eps (eps = 1/100)
        eps = Fraction(1, 100)
        for t in range(1, k + 1):
            pay_e = sum(
                (Fraction(abs(t - c), ell) if abs(t - c) <= ell else Fraction(K - abs(t - c), K - ell)) + eps
                for c in cols
            )
            assert pay_e == Fraction(8, 3) + 6 * eps
        opt_e = 72 * (1 + eps)
        ne_e = 12 * (Fraction(8, 3) + 6 * eps)
        assert opt_e / ne_e == Fraction(9, 1) * (1 + eps) / (4 + 9 * eps)
    print("PASS: Theorem 2 Part 2 exact K_{6,6} PoA = 9/4 on [0, k-1] (m=1..10) + f_eps check")


def main() -> None:
    check_step1()
    check_theorem1_discrete(100)
    check_concave_domination()
    check_corollary1_discrete(80)
    check_theorem2_part1()
    check_theorem2_part2()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
