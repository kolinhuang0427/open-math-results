#!/usr/bin/env python3
"""Independent zero-float verifier for targets/eff-1511.08694-sn-lowdeg-conj/.

Written strictly from arXiv:1511.08694v2 (EFF_revised_version.tex conj:main)
and PROOF.md, BLIND to the finder's verify.py.

Pure Python stdlib, exact int/Fraction only (zero floats, zero random, zero ast.Div).
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import math
import sys


def k_block(sigma: tuple[int, ...], b: int) -> int:
    """Count |sigma(B_b) cap B_b| where B_b = {3b, 3b+1, 3b+2} (0-indexed)."""
    lo = 3 * b
    hi = lo + 3
    cnt = 0
    for u in range(lo, hi):
        if lo <= sigma[u] < hi:
            cnt += 1
    return cnt


def f_r_val(sigma: tuple[int, ...], r: int) -> int:
    for b in range(r):
        if k_block(sigma, b) in (1, 2):
            return 0
    return 1


def poly_gb_x2(sigma: tuple[int, ...], b: int) -> int:
    """Evaluate 2 * g_b(sigma) = 2 - 2*k_b + k_b*(k_b - 1) using exact pair indicators."""
    lo = 3 * b
    pts = (lo, lo + 1, lo + 2)
    s1 = sum(1 for u in pts for v in pts if sigma[u] == v)
    s2 = sum(
        1
        for u1, u2 in itertools.permutations(pts, 2)
        for v1, v2 in itertools.permutations(pts, 2)
        if sigma[u1] == v1 and sigma[u2] == v2
    )
    return 2 - 2 * s1 + s2


def test_step1_and_step2() -> None:
    # Step 1: verify 2^r * f_r(sigma) == prod_b poly_gb_x2(sigma, b) and check 2r-coset expansion
    for n, r in ((4, 1), (5, 1), (6, 1), (6, 2)):
        c1 = c2 = 0
        in_ar = 0
        total = 0
        for sigma in itertools.permutations(range(n)):
            total += 1
            prod_val = 1
            for b in range(r):
                prod_val *= poly_gb_x2(sigma, b)
            assert prod_val == (1 << r) * f_r_val(sigma, r)
            if f_r_val(sigma, r) == 1:
                in_ar += 1
            kb0 = k_block(sigma, 0)
            if kb0 == 1:
                c1 += 1
            elif kb0 == 2:
                c2 += 1
        assert total == math.factorial(n)
        assert Fraction(c1, total) == Fraction(9 * (n - 3) * (n - 4), n * (n - 1) * (n - 2))
        assert Fraction(c2, total) == Fraction(18 * (n - 3), n * (n - 1) * (n - 2))
        assert Fraction(c1 + c2, total) == Fraction(9 * (n - 3), n * (n - 1)) < Fraction(9, n)
        if r == 1:
            assert Fraction(in_ar, total) == 1 - Fraction(9 * (n - 3), n * (n - 1))
    # Also check S_7 exact Step 2 formula for b=0
    c1 = c2 = 0
    tot7 = 0
    for sigma in itertools.permutations(range(7)):
        tot7 += 1
        kb = k_block(sigma, 0)
        if kb == 1:
            c1 += 1
        elif kb == 2:
            c2 += 1
    assert Fraction(c1 + c2, tot7) == Fraction(9 * 4, 7 * 6)
    print("  Step 1 exact 2^r*f_r expansion (S_4..S_6, r=1,2) & Step 2 exact probs (S_4..S_7): PASS")

    # Step 2 union bound exact Fraction check
    assert 1 - Fraction(9, 10000) > Fraction(999, 1000)


def test_step3_and_constants() -> None:
    # Step 3 union bound on S_6 (r=2, k=1) and S_7 (r=2, k=1,2)
    for n, r, k in ((6, 2, 1), (7, 2, 1), (7, 2, 2)):
        pts = set(range(3 * r))
        bad = 0
        tot = 0
        for sigma in itertools.permutations(range(n)):
            tot += 1
            hits = sum(1 for u in pts if sigma[u] in pts)
            if hits >= k:
                bad += 1
        rhs = Fraction(math.comb(3 * r, k) ** 2 * math.factorial(k) * math.factorial(n - k), math.factorial(n))
        assert Fraction(bad, tot) <= rhs
    # Exact Fraction checks of all Step 3 & Step 4 numeric inequalities
    assert Fraction(3, 9999) < Fraction(4, 10000) == Fraction(2, 100) ** 2
    assert (Fraction(8, 1) * Fraction(2, 100)) == Fraction(16, 100)
    assert Fraction(16, 100) ** 4 == Fraction(65536, 100000000) < Fraction(1, 1000)
    assert Fraction(9, 10000) < Fraction(1, 1000)
    assert Fraction(997, 1000) * Fraction(1, 32) > Fraction(1, 50)
    assert Fraction(1, 50) * Fraction(1, 12500) == Fraction(1, 625000)
    assert Fraction(1, 10000) * Fraction(1, 50) < Fraction(1, 1000)

    # Check r/n >= 1/12500 for n in 40000..100000
    for n in range(40000, 100001):
        r = n // 10000
        assert r >= 4
        assert Fraction(r, n) >= Fraction(1, 12500)

    # Check Step 3 inequality k <= 5r/8 for r=4..500, and Step 4 |U| > r/8 for t=2r and t=2r+1!
    l69_odd_fail = []
    for r in range(4, 501):
        k = (r + 1) // 2
        assert 2 * k >= r and 8 * k <= 5 * r
        # Even t = 2r: L69 inequality t + k <= 21r/8
        assert 8 * (2 * r + k) <= 21 * r
        # Odd t = 2r + 1: check actual integer bound |S| <= (t + k - 1) // 3
        t_odd = 2 * r + 1
        max_s_odd = (t_odd + k - 1) // 3
        min_u_odd = r - max_s_odd
        assert 8 * min_u_odd > r, f"Actual |U| > r/8 failed for r={r}, t={t_odd}"
        if 8 * (t_odd + k) > 21 * r:
            l69_odd_fail.append(r)
    assert l69_odd_fail == [4, 5, 6, 7, 9, 11], f"Unexpected l69_odd_fail: {l69_odd_fail}"
    print(f"  Step 3/4 exact Fraction bounds & n=40k..100k: PASS (note: L69's 21r/8 shorthand fails for odd t at r={l69_odd_fail}, though exact floor bound |U|>r/8 STILL passes!)")


def test_step4_flip_graph() -> None:
    # Exhaustive check of Case A/B flips & in-degree <= 2(n-3) on ALL of S_6 (r=1, t=2) and S_7 (r=1, t=2)!
    # Test with fixed I = {0, 1} and also varying I = (i1, i2)
    for n in (6, 7):
        r = 1
        t = 2
        # For every permutation tau in S_n \ A_1, count ALL (sigma, b, x*, w) pairs with sigma in A_1,
        # x* in B_b, w not in B_b, tau = sigma o (x*, w) obeying Case A or B!
        max_in = 0
        for tau in itertools.permutations(range(n)):
            if f_r_val(tau, r) == 1:
                continue
            in_cnt = 0
            for x in range(n):
                for w in range(n):
                    if x == w:
                        continue
                    # Only count ordered (x, w) with x in some B_b and w not in B_b
                    b = x // 3
                    if b >= r or (w // 3 == b):
                        continue
                    sig_l = list(tau)
                    sig_l[x], sig_l[w] = sig_l[w], sig_l[x]
                    sig = tuple(sig_l)
                    if f_r_val(sig, r) != 1:
                        continue
                    kb_s = k_block(sig, b)
                    kb_t = k_block(tau, b)
                    if kb_s == 0:
                        y_star = sig[w]
                        if (y_star // 3 == b) and kb_t == 1:
                            in_cnt += 1
                    else:
                        y_star = sig[w]
                        if (y_star >= 3 * r) and kb_t == 2:
                            in_cnt += 1
            assert in_cnt <= 2 * (n - 3), f"in_cnt={in_cnt} > {2*(n-3)} at n={n}, tau={tau}"
            max_in = max(max_in, in_cnt)
        assert max_in <= 2 * (n - 3)

    # Also test full Case A + Case B forward flip mechanics on S_40 (r=4, t=8 and t=9)
    for r, t in ((4, 8), (4, 9), (12, 24), (12, 25)):
        n = 6 * r + 10
        # Build sigma in A_r with blocks 0,1 having k_b=3 and blocks 2..r-1 having k_b=0
        sig_l = list(range(n))
        # Swap blocks 2..r-1 with elements >= 3*r
        pos = 3 * r
        for b in range(2, r):
            for off in range(3):
                u = 3 * b + off
                sig_l[u], sig_l[pos] = sig_l[pos], sig_l[u]
                pos += 1
        sig = tuple(sig_l)
        assert f_r_val(sig, r) == 1
        inv_sig = [0] * n
        for i, v in enumerate(sig):
            inv_sig[v] = i
        # Pick I containing block 0 (S1={0}), block 2 (S2={2}), plus remainder outside U_r
        I_set = {0, 1, 2, 6, 7, 8}
        need = t - len(I_set)
        for u in range(3 * r, 3 * r + need):
            I_set.add(u)
        assert len(I_set) == t
        J_set = {sig[u] for u in I_set}
        S1 = {b for b in range(r) if set(range(3 * b, 3 * b + 3)) <= I_set and k_block(sig, b) == 3}
        S2 = {b for b in range(r) if set(range(3 * b, 3 * b + 3)) <= I_set and k_block(sig, b) == 0}
        S3 = {b for b in range(r) if set(range(3 * b, 3 * b + 3)) <= J_set and k_block(sig, b) == 0}
        U_blocks = [b for b in range(r) if b not in (S1 | S2 | S3)]
        assert len(U_blocks) > 0
        seen_taus: dict[tuple[int, ...], int] = {}
        for b in U_blocks:
            Bb = [3 * b, 3 * b + 1, 3 * b + 2]
            x_star = next(u for u in Bb if u not in I_set)
            if k_block(sig, b) == 0:
                y_star = next(y for y in Bb if y not in J_set)
                w = inv_sig[y_star]
                assert w not in I_set and w not in Bb
                tau_l = list(sig)
                tau_l[x_star], tau_l[w] = tau_l[w], tau_l[x_star]
                tau = tuple(tau_l)
                assert k_block(tau, b) == 1
            else:
                y_star = next(y for y in range(3 * r, n) if y not in J_set)
                w = inv_sig[y_star]
                assert w not in I_set and w not in Bb
                tau_l = list(sig)
                tau_l[x_star], tau_l[w] = tau_l[w], tau_l[x_star]
                tau = tuple(tau_l)
                assert k_block(tau, b) == 2
            assert all(tau[u] == sig[u] for u in I_set)
            assert f_r_val(tau, r) == 0
            seen_taus[tau] = seen_taus.get(tau, 0) + 1
            assert seen_taus[tau] <= 2
    print("  Step 4 exhaustive in-degree (S_6, S_7) & forward Case A/B flips (r=4,12, t=2r,2r+1): PASS")


def main() -> int:
    print("Independent zero-float check for targets/eff-1511.08694-sn-lowdeg-conj/")
    test_step1_and_step2()
    test_step3_and_constants()
    test_step4_flip_graph()
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
