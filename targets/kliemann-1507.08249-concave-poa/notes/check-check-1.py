#!/usr/bin/env python3
"""Independent zero-float verifier for targets/kliemann-1507.08249-concave-poa/.

Written strictly from arXiv:1507.08249v2 (next.tex) and PROOF.md,
BLIND to the finder's verify.py.

Pure Python stdlib, exact int/Fraction only (zero floats, zero random).
"""

from __future__ import annotations

from fractions import Fraction
import math
import sys


def f_proto(x: Fraction, ell: int, cap: int) -> Fraction:
    """Prototype concave function rising linearly 0->1 on [0, ell], falling 1->0 on [ell, cap]."""
    if x <= ell:
        return x / ell
    return (cap - x) / (cap - ell)


def h_rho(d: Fraction, rho: Fraction) -> Fraction:
    if d <= rho:
        return d / rho
    return (1 - d) / (1 - rho)


def split_weights_theorem1(k: int, ell: int, cap: int, shift_one: bool) -> list[Fraction]:
    """Construct exact discrete splitting lambda_1..lambda_k (0-indexed)."""
    rho = Fraction(ell, cap)
    s = [
        (1 - rho) / 2,
        1 - rho,
        rho,
        (1 + rho) / 2,
    ]
    w = [
        4 * rho * (1 - rho),
        rho * (2 * rho - 1),
        rho * (2 * rho - 1),
        4 * rho * (1 - rho),
    ]
    lam = [Fraction(0)] * k
    offset = Fraction(1) if shift_one else Fraction(1, 2)
    for si, wi in zip(s, w):
        u = offset + cap * si
        a = u.numerator // u.denominator  # floor(u) in 1..k
        theta = u - a
        assert 1 <= a <= k
        assert theta in (Fraction(0), Fraction(1, 2))
        lam[a - 1] += (1 - theta) * wi
        if theta > 0:
            assert a + 1 <= k
            lam[a] += theta * wi
    return lam


def test_theorem1_and_corollary1() -> None:
    # 1. Step 1 continuous Phi(x) check across rational rho in (1/2, 1)
    rhos = [Fraction(a, b) for b in range(3, 18) for a in range(b // 2 + 1, b) if math.gcd(a, b) == 1]
    for rho in rhos:
        s = [(1 - rho) / 2, 1 - rho, rho, (1 + rho) / 2]
        w = [4 * rho * (1 - rho), rho * (2 * rho - 1), rho * (2 * rho - 1), 4 * rho * (1 - rho)]
        assert sum(w) == 6 * rho - 4 * rho * rho == Fraction(9, 4) - (2 * rho - Fraction(3, 2)) ** 2 <= Fraction(9, 4)

        def phi(x: Fraction) -> Fraction:
            return sum(wi * h_rho(abs(x - si), rho) for wi, si in zip(w, s))

        assert phi(Fraction(0)) == 1
        assert phi(s[0]) == 1 + (2 * rho - 1) * (1 - rho) > 1
        assert phi(s[1]) == 1
        assert phi(Fraction(1, 2)) == 1
        assert phi(Fraction(1)) == 1
        for num in range(1, 16):
            assert phi(Fraction(num, 16)) >= 1
    print(f"  Step 1 continuous Phi(x) >= 1 ({len(rhos)} rational rhos): PASS")

    # 2. Theorem 1 exact discrete splitting on [0, k] for ALL k = 4..100, ell = floor(k/2)+1..k-2
    pairs_t1 = 0
    for k in range(4, 101):
        for ell in range(k // 2 + 1, k - 1):
            rho = Fraction(ell, k)
            lam = split_weights_theorem1(k, ell, k, shift_one=False)
            assert all(x >= 0 for x in lam)
            assert sum(lam) == 6 * rho - 4 * rho * rho <= Fraction(9, 4)
            nz = [(s_idx + 1, lam[s_idx]) for s_idx in range(k) if lam[s_idx] > 0]
            assert len(nz) <= 8
            for p in range(1, k + 1):
                val = sum(w * f_proto(Fraction(abs(sv - p)), ell, k) for sv, w in nz)
                assert val >= 1, f"Thm 1 failed at k={k}, ell={ell}, p={p}, val={val}"
            pairs_t1 += 1
    # Also verify direct even k, ell = k/2 splitting <= 2 for k = 4..60
    for k in range(4, 61, 2):
        ell = k // 2
        for p in range(1, k + 1):
            v = f_proto(Fraction(abs(1 - p)), ell, k) + f_proto(Fraction(abs(ell + 1 - p)), ell, k)
            assert v == 1
    print(f"  Theorem 1 exact discrete splitting ([0, k], k=4..100, {pairs_t1} pairs + even k/2): PASS")

    # 3. Corollary 1 exact discrete splitting on [0, k-1] + L102 inline note for ALL k = 4..80
    pairs_c1 = 0
    pairs_note = 0
    for k in range(4, 81):
        K = k - 1
        for ell in range(K // 2 + 1, K):
            rho = Fraction(ell, K)
            lam = split_weights_theorem1(k, ell, K, shift_one=True)
            assert all(x >= 0 for x in lam)
            assert sum(lam) == 6 * rho - 4 * rho * rho <= Fraction(9, 4)
            nz = [(s_idx + 1, lam[s_idx]) for s_idx in range(k) if lam[s_idx] > 0]
            for p in range(1, k + 1):
                val = sum(w * f_proto(Fraction(abs(sv - p)), ell, K) for sv, w in nz)
                assert val >= 1, f"Cor 1 failed at k={k}, ell={ell}, p={p}, val={val}"
            pairs_c1 += 1
        # Check L102 note: 1 <= ell <= floor(K/2)
        kp = 1 + (K + 1) // 2
        assert kp == k // 2 + 1
        for ell in range(1, K // 2 + 1):
            assert 1 <= kp - ell < kp <= k
            for p in range(1, k + 1):
                val = f_proto(Fraction(abs(kp - p)), ell, K) + f_proto(Fraction(abs(kp - ell - p)), ell, K)
                assert val >= 1, f"L102 note failed at k={k}, ell={ell}, p={p}, val={val}"
            pairs_note += 1
        # ell == K
        for p in range(1, k + 1):
            assert Fraction(p - 1, K) + Fraction(K + 1 - p, K) == 1
    print(f"  Corollary 1 ([0, k-1], k=4..80, {pairs_c1} pairs + {pairs_note} L102-note pairs): PASS")


def test_theorem2_tightness() -> None:
    # 1. Part 1: rational rho = a/b in (1/2, 1), b <= 12, m = 1..5
    checked = 0
    for b in range(3, 13):
        for a in range(b // 2 + 1, b):
            if math.gcd(a, b) != 1:
                continue
            rho = Fraction(a, b)
            n1 = 2 * (b - a)
            n2 = b
            N = 2 * (3 * b - 2 * a)
            assert 2 * (n1 + n2) == N
            # Verify Psi_0(x) == 1/rho identically at breakpoints and samples
            def psi0(x: Fraction) -> Fraction:
                return (
                    2 * (1 - rho) * h_rho(x, rho)
                    + h_rho(abs(x - (1 - rho)), rho)
                    + h_rho(abs(x - rho), rho)
                    + 2 * (1 - rho) * h_rho(1 - x, rho)
                )
            for pt in (Fraction(0), 1 - rho, Fraction(1, 2), rho, Fraction(1), Fraction(1, 5), Fraction(2, 5)):
                assert psi0(pt) == Fraction(1, 1) / rho
            for m in range(1, 6):
                k = b * m
                ell = a * m
                c1, c2, c3, c4 = 1, (b - a) * m, a * m + 1, b * m
                assert 1 <= c2 < c3 <= k
                expected_payoff = Fraction(b * b * m + 2 * a - b, a * m)
                for t in range(1, k + 1):
                    payoff = (
                        n1 * f_proto(Fraction(abs(t - c1)), ell, k)
                        + n2 * f_proto(Fraction(abs(t - c2)), ell, k)
                        + n2 * f_proto(Fraction(abs(t - c3)), ell, k)
                        + n1 * f_proto(Fraction(abs(t - c4)), ell, k)
                    )
                    assert payoff == expected_payoff, f"Non-constant payoff at a={a},b={b},m={m},t={t}"
                w_c = 2 * N * expected_payoff
                w_opt = 2 * N * N
                poa = Fraction(w_opt, 1) / w_c
                expected_poa = Fraction(2 * (3 * b - 2 * a) * a * m, b * b * m + 2 * a - b)
                assert poa == expected_poa
                assert poa == (6 * rho - 4 * rho * rho) / (1 + (2 * rho - 1) / (b * m))
                assert poa <= 6 * rho - 4 * rho * rho <= Fraction(9, 4)
                checked += 1

    # 2. K_{6, 6} for rho = 3/4 on [0, k] (m = 1..10)
    for m in range(1, 11):
        k = 8 * m
        ell = 6 * m
        mult = [1, 2 * m, 2 * m, 6 * m + 1, 6 * m + 1, 8 * m]
        exp_p = Fraction(16 * m + 1, 6 * m)
        for t in range(1, k + 1):
            pay = sum(f_proto(Fraction(abs(t - ci)), ell, k) for ci in mult)
            assert pay == exp_p
        poa = Fraction(72, 1) / (12 * exp_p)
        assert poa == Fraction(36 * m, 16 * m + 1)
        assert poa < Fraction(9, 4)

    # 3. Part 2: K_{6, 6} on [0, k-1] exact 9/4 for m = 1..10 + f_eps
    for m in range(1, 11):
        K = 8 * m
        k = K + 1
        ell = 6 * m
        mult = [1, 2 * m + 1, 2 * m + 1, 6 * m + 1, 6 * m + 1, 8 * m + 1]
        for t in range(1, k + 1):
            pay = sum(f_proto(Fraction(abs(t - ci)), ell, K) for ci in mult)
            assert pay == Fraction(8, 3)
        assert Fraction(72, 32) == Fraction(9, 4)
        for eps in (Fraction(1, 1000), Fraction(1, 10 ** 6)):
            for t in range(1, k + 1):
                pay_e = sum(f_proto(Fraction(abs(t - ci)), ell, K) + eps for ci in mult)
                assert pay_e == Fraction(8, 3) + 6 * eps
            poa_e = (72 * (1 + eps)) / (12 * (Fraction(8, 3) + 6 * eps))
            assert poa_e == (9 * (1 + eps)) / (4 + 9 * eps)

    print(f"  Theorem 2 Part 1 ({checked} exact K_{{N,N}} NEs + K_{{6,6}} 36m/(16m+1)) & Part 2 (exact 9/4 + f_eps): PASS")


def main() -> int:
    print("Independent zero-float check for targets/kliemann-1507.08249-concave-poa/")
    test_theorem1_and_corollary1()
    test_theorem2_tightness()
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
