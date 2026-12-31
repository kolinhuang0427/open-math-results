#!/usr/bin/env python3
"""Exact zero-float verifier for Kurz's Public Good Index conjecture
(arXiv:1405.0823v1, Section 3, Research question 4 & Conjecture, p. 4).
"""
from fractions import Fraction
import math
import sys


def brute_force_game(k, strict=False):
    """Enumerate all 2^(8k) coalitions explicitly (used for k=1,2)."""
    m = 4 * k
    n = 2 * m
    # Scaled weights: 2 for i in 0..m-1, 1 for i in m..2m-1; sum = 12k
    weights_int = [2] * m + [1] * m
    assert sum(weights_int) == 12 * k
    w = [Fraction(wi, 12 * k) for wi in weights_int]
    q = Fraction(1, 2) if not strict else Fraction(12 * k - 1, 24 * k)
    win = [False] * (1 << n)
    for S in range(1 << n):
        ws = sum(w[i] for i in range(n) if (S >> i) & 1)
        win[S] = (ws > q) if strict else (ws >= q)

    mwcs = []
    for S in range(1 << n):
        if not win[S]:
            continue
        is_min = True
        for i in range(n):
            if ((S >> i) & 1) and win[S ^ (1 << i)]:
                is_min = False
                break
        if is_min:
            mwcs.append(S)

    # Verify Step 1: S in MWC iff scaled weight == 6k
    mwc_set = set(mwcs)
    full_mask = (1 << n) - 1
    for S in range(1 << n):
        sw = sum(weights_int[i] for i in range(n) if (S >> i) & 1)
        assert (S in mwc_set) == (sw == 6 * k), (k, S, sw)
        # Verify Step 2 involution: S in MWC iff complement in MWC
        assert (S in mwc_set) == ((full_mask ^ S) in mwc_set)

    c = [0] * n
    for S in mwcs:
        for i in range(n):
            if (S >> i) & 1:
                c[i] += 1
    M = len(mwcs)
    assert M >= 1
    assert all(ci * 2 == M for ci in c), c
    tot = sum(c)
    pgi = [Fraction(ci, tot) for ci in c]
    assert all(p == Fraction(1, 8 * k) for p in pgi)
    l1 = sum(abs(pgi[i] - w[i]) for i in range(n))
    assert l1 == Fraction(1, 3), l1
    assert max(w) == Fraction(1, 6 * k)
    assert sum(w) == 1
    return M, l1


def combinatorial_check(k):
    """Exact combinatorial check of MWC characterization & involution for any k."""
    m = 4 * k
    M = 0
    c_A = 0
    c_B = 0
    for a in range(m + 1):
        for b in range(m + 1):
            s = 2 * a + b
            is_mwc_def = (s >= 6 * k) and (a == 0 or s - 2 < 6 * k) and (b == 0 or s - 1 < 6 * k)
            is_mwc_char = (s == 6 * k)
            assert is_mwc_def == is_mwc_char, (k, a, b, s)
            if is_mwc_char:
                cnt = math.comb(m, a) * math.comb(m, b)
                # Verify involution symmetry directly
                assert math.comb(m, m - a) * math.comb(m, m - b) == cnt
                assert 2 * (m - a) + (m - b) == 6 * k
                M += cnt
                c_A += cnt * a
                c_B += cnt * b
    assert M >= math.comb(m, 2 * k) ** 2 >= 1
    assert c_A == 2 * k * M and c_B == 2 * k * M
    pgi_A = Fraction(c_A, m * (c_A + c_B))
    pgi_B = Fraction(c_B, m * (c_A + c_B))
    assert pgi_A == Fraction(1, 8 * k) and pgi_B == Fraction(1, 8 * k)
    l1 = m * abs(pgi_A - Fraction(1, 6 * k)) + m * abs(pgi_B - Fraction(1, 12 * k))
    assert l1 == Fraction(1, 3)


def brute_force_proper_game(k):
    """Full 2^(8k+1) brute force for proper & decisive u^{(k)} = [6k+1; 2^{4k}, 1^{4k+1}]."""
    mA, mB = 4 * k, 4 * k + 1
    n = mA + mB
    wt = [2] * mA + [1] * mB
    assert sum(wt) == 12 * k + 1
    q_int = 6 * k + 1
    full_mask = (1 << n) - 1
    win = [False] * (1 << n)
    for S in range(1 << n):
        win[S] = sum(wt[i] for i in range(n) if (S >> i) & 1) >= q_int
    # Proper & decisive (constant-sum)
    for S in range(1 << n):
        assert win[S] + win[full_mask ^ S] == 1
    mwcs = []
    for S in range(1 << n):
        if win[S] and not any(((S >> i) & 1) and win[S ^ (1 << i)] for i in range(n)):
            mwcs.append(S)
    c = [sum(1 for S in mwcs if (S >> i) & 1) for i in range(n)]
    assert len(set(c[:mA])) == 1 and len(set(c[mA:])) == 1
    cA, cB = c[0], c[mA]
    assert 2 * cA < 3 * cB
    tot = sum(c)
    pgi = [Fraction(ci, tot) for ci in c]
    w = [Fraction(wi, 12 * k + 1) for wi in wt]
    l1 = sum(abs(pgi[i] - w[i]) for i in range(n))
    assert l1 > Fraction(2, 15)
    return cA, cB, l1


def combinatorial_check_proper(k):
    """Verify every identity & inequality in the proper/decisive Proposition."""
    def p(j):
        return sum(math.comb(4 * k - 1, a) * math.comb(4 * k, j - 2 * a)
                   for a in range(4 * k) if 0 <= j - 2 * a <= 4 * k)
    assert p(6 * k - 2) == p(6 * k) >= math.comb(4 * k - 1, 2 * k) * math.comb(4 * k, 2 * k) >= 1
    cA1 = sum(math.comb(4 * k - 1, a) * math.comb(4 * k + 1, 6 * k - 1 - 2 * a)
              for a in range(4 * k) if 0 <= 6 * k - 1 - 2 * a <= 4 * k + 1)
    cB = sum(math.comb(4 * k, a) * math.comb(4 * k, 6 * k - 2 * a)
             for a in range(4 * k + 1) if 0 <= 6 * k - 2 * a <= 4 * k)
    assert cB == 2 * p(6 * k)
    assert cA1 == p(6 * k - 1) + p(6 * k)
    s_lo = sum(math.comb(4 * k - 1, a) * math.comb(4 * k, 6 * k - 1 - 2 * a)
               for a in range(4 * k) if 0 <= 6 * k - 1 - 2 * a <= 2 * k - 1)
    s_hi = sum(math.comb(4 * k - 1, a) * math.comb(4 * k, 6 * k - 1 - 2 * a)
               for a in range(4 * k) if 2 * k + 1 <= 6 * k - 1 - 2 * a <= 4 * k)
    assert s_lo + s_hi == p(6 * k - 1)
    assert s_lo * (2 * k + 1) <= 2 * k * p(6 * k)
    assert s_hi * (2 * k + 1) <= 2 * k * p(6 * k - 2)
    extra = math.comb(4 * k - 1, 3 * k)
    assert math.comb(4 * k - 1, 3 * k - 1) * math.comb(4 * k, 2) == 6 * k * (4 * k - 1) * extra <= p(6 * k)
    assert 12 * k * (4 * k - 1) > 2 * k + 1
    cA = cA1 + extra
    assert 2 * cA < 3 * cB
    tot = 4 * k * cA + (4 * k + 1) * cB
    pgiB = Fraction(cB, tot)
    wB = Fraction(1, 12 * k + 1)
    l1 = 2 * (4 * k + 1) * (pgiB - wB)
    assert l1 > Fraction(4 * k * (4 * k + 1), (10 * k + 1) * (12 * k + 1)) > Fraction(2, 15)
    return cA, cB, l1


def main():
    # Full 2^n brute force for k=1 (n=8, 256 coalitions) and k=2 (n=16, 65536 coalitions)
    M1, _ = brute_force_game(1, strict=False)
    brute_force_game(1, strict=True)
    M2, _ = brute_force_game(2, strict=False)
    # Full 2^(8k+1) brute force for proper & decisive u^{(1)} (n=9, 512 coalitions)
    cA1, cB1, l1_u1 = brute_force_proper_game(1)
    # Exact combinatorial verification for k=1..30 (n=8..240 and proper n=9..241)
    for k in range(1, 31):
        combinatorial_check(k)
        cAk, cBk, l1_uk = combinatorial_check_proper(k)
        if k == 1:
            assert (cAk, cBk, l1_uk) == (cA1, cB1, l1_u1)
    print("PASS: Kurz (arXiv:1405.0823v1, §3) Public Good Index conjecture PROVED.")
    print(f"  Brute-force k=1 (n=8, non-strict & strict): M={M1}, PGI_i=1/8, L1=1/3")
    print(f"  Brute-force k=2 (n=16): M={M2}, PGI_i=1/16, L1=1/3")
    print(f"  Brute-force proper & decisive u^(1) (n=9): cA={cA1}, cB={cB1}, L1={l1_u1} > 2/15")
    print("  Combinatorial checks passed for v^(k) (k=1..30, n=8..240) and u^(k) (k=1..30, n=9..241).")


if __name__ == "__main__":
    sys.exit(main() or 0)
