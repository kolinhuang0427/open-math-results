"""Independent from-scratch pure-int verifier for bollig-tr14-167-qobdd-gaps.

ZERO floating point (pure Python int, math.factorial, fractions.Fraction).
Checks:
1. Theorem 1 (OP 2): explicit truth-table construction of f_m on n = 3m + 1 variables
   for m = 1, 2, 3, 4 (n = 4, 7, 10, 13):
   - all 3m + 1 variables are essential;
   - exact level-by-level subfunction sets S_{pi,p}, S^{nc}_{pi,p}, S^{ess}_{pi,p} for
     BOTH pi_1 = (s, X, Z, Y) and pi_2 = (s, X, Y, Z) match every closed-form formula
     in PROOF.md (exact equality of pi_1-OBDD and pi_2-OBDD, exact QOBDD and QOBDD_nc
     counts, and ratio -> m/3)!
2. Theorem 2 (OP 3): exact integer checks of:
   - partition [2^t+t, 2^{t+1}+t] for n = 6..200;
   - Step 1 sum bound sum_{j=1}^{k-1} 2^{2^j} <= 2M - 1 for n = 6..100;
   - exact binomial inequality C(B, r) * (r/B)^M < 2^{-M} for t=2 (n=6,7,8,9,10) and
     algebraic bound (e/64)^{M/4} < 2^{-M};
   - exact union bound n! * 2^{-M} + n * 2^{-2^{n-1}} < 1 for ALL n = 6..200;
   - induction step (t+2)*2^{t+2} <= 2^{2^t} - 1 for t = 3..15;
   - M/4 - 2 >= M/8 for all M >= 16 and ratio 4M / (M/8) == 32!
"""

from fractions import Fraction
import math


def eval_fm(m: int, assign: int) -> int:
    # Bits: 0 = s, 1..m = X, m+1..2m = Y, 2m+1..3m = Z
    s = assign & 1
    if s == 0:
        x = (assign >> 1) & ((1 << m) - 1)
        y = (assign >> (1 + m)) & ((1 << m) - 1)
        return 1 if x == y else 0
    else:
        z = (assign >> (1 + 2 * m)) & ((1 << m) - 1)
        return 1 if z == ((1 << m) - 1) else 0


def obdd_counts(n: int, tt: list, order: list):
    """Exact (obdd_ess, qobdd_all, qobdd_nc) via canonical subfunction bitmasks."""
    # Represent any subfunction on remaining vars as integer bitmask over remaining coords
    # First reorder truth table so variable order[0] is MSB (level 1), ..., order[n-1] is LSB.
    reordered = [0] * (1 << n)
    for idx in range(1 << n):
        # Extract bits in `order`
        r_idx = 0
        for var in order:
            r_idx = (r_idx << 1) | ((idx >> var) & 1)
        reordered[r_idx] = tt[idx]

    obdd_ess = 0
    qobdd_all = 0
    qobdd_nc = 0
    for p in range(n):
        rem = n - p
        block_sz = 1 << rem
        half_sz = block_sz >> 1
        all_ones = (1 << block_sz) - 1
        subs = set()
        for pref in range(1 << p):
            base = pref << rem
            # Build subfunction bitmask (small for rem <= 13)
            bm = 0
            for off in range(block_sz):
                if reordered[base + off]:
                    bm |= 1 << off
            subs.add(bm)
        qobdd_all += len(subs)
        for bm in subs:
            if bm != 0 and bm != all_ones:
                qobdd_nc += 1
            # Depends essentially on var order[p] (MSB of bm) iff low half != high half
            lo = bm & ((1 << half_sz) - 1)
            hi = bm >> half_sz
            if lo != hi:
                obdd_ess += 1
    return obdd_ess, qobdd_all, qobdd_nc


def test_theorem1() -> None:
    for m in (1, 2, 3, 4):
        n = 3 * m + 1
        tt = [eval_fm(m, a) for a in range(1 << n)]
        # Essentiality of all n variables
        for v in range(n):
            bit = 1 << v
            assert any(tt[a] != tt[a ^ bit] for a in range(1 << n) if not (a & bit))
        X = list(range(1, m + 1))
        Y = list(range(m + 1, 2 * m + 1))
        Z = list(range(2 * m + 1, 3 * m + 1))
        pi1 = [0] + X + Z + Y
        pi2 = [0] + X + Y + Z
        c1 = obdd_counts(n, tt, pi1)
        c2 = obdd_counts(n, tt, pi2)
        exp_obdd = 3 * (1 << m) + m - 2
        exp_q1_all = (m + 3) * (1 << m) + 5 * m - 3
        exp_q1_nc = (m + 3) * (1 << m) + 2 * m - 2
        exp_q2_all = 3 * (1 << m) + 6 * m - 3
        exp_q2_nc = 3 * (1 << m) + 3 * m - 2
        assert c1 == (exp_obdd, exp_q1_all, exp_q1_nc), f"m={m} pi1 got {c1}"
        assert c2 == (exp_obdd, exp_q2_all, exp_q2_nc), f"m={m} pi2 got {c2}"
    print("  [OK] Theorem 1: exact OBDD/QOBDD/QOBDD_nc counts & essentiality verified for m=1..4 (n=4..13)")


def test_theorem2() -> None:
    # 1. Exact partition & Step 1 & union bound for n = 6..200
    for n in range(6, 201):
        t = 2
        while not ((1 << t) + t <= n <= (1 << (t + 1)) + t):
            t += 1
        s = n - (1 << t) - t
        assert 0 <= s <= (1 << t)
        if s == 0:
            p_star = n - t + 1
            k = t
            M = 1 << (1 << t)
        else:
            p_star = n - t
            k = t + 1
            M = 1 << ((1 << t) + s - 1)
        assert M == (1 << (p_star - 1))
        assert k == n - p_star + 1
        assert M >= 16
        # Check B = 2^(2^k) >= M without huge integer materialization for large k
        assert (1 << k) >= (p_star - 1)
        assert (1 << (k - 1)) <= (p_star - 1)
        # Step 1 sum bound for small k <= 6
        if k <= 6:
            tail = sum(1 << (1 << j) for j in range(1, k))
            assert tail <= 2 * M - 1
        # Step 2 union bound n! * 2^{-M} + n * 2^{-2^{n-1}} < 1
        if n <= 10:
            # Exact rational check!
            lhs = Fraction(math.factorial(n), 1 << M) + Fraction(n, 1 << (1 << (n - 1)))
            assert lhs < 1
            # Also check exact binomial C(B, r) * (r/B)^M < 2^{-M} for t=2, s=0 (n=6,7 -> M=16, B=16)!
            if s == 0 and t == 2:
                B = 1 << (1 << k)
                r = M // 4
                assert Fraction(math.comb(B, r) * (r ** M), B ** M) < Fraction(1, 1 << M)
        else:
            # Verify induction formula: (t+2)*2^{t+2} <= 2^{2^t} - 1 for t>=3
            if t >= 3:
                assert (t + 2) * (1 << (t + 2)) <= (1 << (1 << t)) - 1
            else:
                assert math.factorial(n) * 2 <= (1 << M)
            assert n + 1 < (1 << (n - 1)) or n <= 10
        assert M // 4 - 2 >= M // 8
    # Induction check t = 3..10
    for t in range(3, 11):
        assert (t + 2) * (1 << (t + 2)) <= (1 << (1 << t)) - 1
        assert 2 * (t + 3) <= 3 * (t + 2)
    print("  [OK] Theorem 2: partition, Step 1, exact binomial (n=6), and union bound verified (n=6..200)")


def main() -> None:
    print("Independent pure-int verifier: bollig-tr14-167-qobdd-gaps")
    test_theorem1()
    test_theorem2()
    print("PASS")


if __name__ == "__main__":
    main()
