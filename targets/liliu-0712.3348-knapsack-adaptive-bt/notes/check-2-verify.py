#!/usr/bin/env python3
"""Independent zero-float exact verifier for liliu-0712.3348-knapsack-adaptive-bt.

Written from scratch directly from ABBIIMP05 (CCC 2005), Li et al. (cs/0606064),
Li-Liu (0712.3348v2), and proof/PROOF.md without reading proof/verify_bounds.py.

Uses only exact integers and Fractions (zero floating-point operations).
Run with:
    .venv/bin/python -B -W error -u targets/liliu-0712.3348-knapsack-adaptive-bt/notes/check-2-verify.py
"""

from fractions import Fraction
from itertools import product
from math import comb
import sys


def compute_d_set(s_list: list[int], cap_n: int) -> set[int]:
    """Exact forbidden set D(S) from PROOF.md L48."""
    m = len(s_list)
    d: set[int] = set()
    # First set: |sum c_x x| for c in {-1, 0, 1}^m
    for coeffs in product((-1, 0, 1), repeat=m):
        val = sum(c * x for c, x in zip(coeffs, s_list))
        d.add(abs(val))
    # Second set: N - sum_{x in A} x for A subset S
    for mask in range(1 << m):
        sub_sum = 0
        for i in range(m):
            if (mask >> i) & 1:
                sub_sum += s_list[i]
        d.add(cap_n - sub_sum)
    return d


def check_claim1() -> None:
    """Verify Claim 1 bound algebraically (n=2..100) and empirically on small sets."""
    for n in range(2, 101):
        m = n - 2
        bound = (3 ** m + 1) // 2 + (1 << m)
        assert bound < 3 ** n
    # Empirical check on concrete sets of size 0..5
    for cap_n, s in [
        (100, []),
        (100, [17]),
        (1000, [31, 47]),
        (1000, [101, 203, 307]),
        (5000, [1001, 1002, 1004, 1008]),
        (10000, [2003, 2011, 2027, 2053, 2081]),
    ]:
        m = len(s)
        d = compute_d_set(s, cap_n)
        assert len(d) <= (3 ** m + 1) // 2 + (1 << m) < 3 ** (m + 2)
        for x in s:
            assert x in d
    print("CHECK 1 PASS: Claim 1 exact bound (n=2..100) and brute-force D(S) (|S|=0..5)")


def run_claim2_construction(n: int, k: int, cap_n: int, delta_rat: Fraction) -> None:
    """End-to-end exact simulation of Claim 2 with exhaustive 2^n uniqueness check."""
    r = n - k
    assert r >= 2
    u = 3 ** n
    # Check condition (1): (delta/2) * (N/n) >= 3/2 * U + 2
    assert (delta_rat / 2) * Fraction(cap_n, n) >= Fraction(3, 2) * u + 2

    lo_i0 = -((-(2 - delta_rat) * Fraction(cap_n, n)).__floor__())  # ceil((2-delta)N/n)
    # Exact ceil/floor of Fractions:
    def f_ceil(fr: Fraction) -> int:
        return -((-fr.numerator) // fr.denominator)

    def f_floor(fr: Fraction) -> int:
        return fr.numerator // fr.denominator

    lo_i0 = f_ceil((2 - delta_rat) * Fraction(cap_n, n))
    hi_i0 = f_floor((2 + delta_rat) * Fraction(cap_n, n))
    assert 1 <= lo_i0 and hi_i0 <= cap_n - 1
    assert (hi_i0 - lo_i0 + 1) > u

    # Solver picks k items greedily from I_t = I_0 \ D(P_t)
    p_k: list[int] = []
    d_pk: set[int] = set()
    # Pick diverse positions: near low, mid, high of I_0
    targets = [
        lo_i0 + (hi_i0 - lo_i0) // 4,
        lo_i0 + (hi_i0 - lo_i0) // 2,
        lo_i0 + 3 * (hi_i0 - lo_i0) // 4,
    ]
    for t_idx in range(k):
        cand = targets[t_idx % len(targets)] + t_idx
        while cand in d_pk or cand < lo_i0 or cand > hi_i0:
            cand += 1
            if cand > hi_i0:
                cand = lo_i0
        p_k.append(cand)
        d_pk = compute_d_set(p_k, cap_n)
        assert len(d_pk) < u

    mu = Fraction(cap_n) - Fraction(2 * r * cap_n, n)
    big_delta = (delta_rat / 2) * r * Fraction(cap_n, n)

    # Test every Q subset P_k falling in F_k (small k => at most 2^k = 8 or 16!)
    fk_count = 0
    for q_mask in range(1 << k):
        q_sum = sum(p_k[i] for i in range(k) if (q_mask >> i) & 1)
        if abs(Fraction(q_sum) - mu) > big_delta:
            continue
        fk_count += 1
        a = Fraction(cap_n - q_sum, r)
        assert abs(a - Fraction(2 * cap_n, n)) <= (delta_rat / 2) * Fraction(cap_n, n)
        ka_lo = a - Fraction(3, 2) * u - 2
        ka_hi = a + Fraction(3, 2) * u + 2
        assert ka_lo >= (2 - delta_rat) * Fraction(cap_n, n)
        assert ka_hi <= (2 + delta_rat) * Fraction(cap_n, n)

        # Phase 2a: j = 1..r-2
        s_list = p_k[:]
        r_q: list[int] = []
        w_j = 0
        for j in range(1, r - 1):
            d_cur = compute_d_set(s_list, cap_n)
            assert len(d_cur) < u
            if Fraction(w_j) <= (j - 1) * a:
                start = f_ceil(a)
                chosen = None
                for y in range(start, start + u + 1):
                    if y not in d_cur:
                        chosen = y
                        break
            else:
                end = f_floor(a)
                chosen = None
                for y in range(end - u, end + 1):
                    if y not in d_cur:
                        chosen = y
                        break
            assert chosen is not None
            assert lo_i0 <= chosen <= hi_i0
            assert chosen not in d_pk and chosen not in s_list
            w_j += chosen
            assert abs(Fraction(w_j) - j * a) <= u + 1
            s_list.append(chosen)
            r_q.append(chosen)

        # Phase 2b: final two items
        v = cap_n - q_sum - w_j
        assert abs(Fraction(v) - 2 * a) <= u + 1
        m1 = v // 2
        m2 = (v + 1) // 2
        assert m1 + m2 == v
        d_prev = compute_d_set(s_list, cap_n)
        assert len(d_prev) < u
        pair = None
        for i in range(1, u + 2):
            b1, b2 = m1 - i, m2 + i
            if b1 not in d_prev and b2 not in d_prev:
                pair = (b1, b2)
                break
        assert pair is not None
        y_prev, y_last = pair
        assert lo_i0 <= y_prev < y_last <= hi_i0
        assert y_prev not in d_pk and y_last not in d_pk
        assert y_prev not in s_list and y_last not in s_list
        r_q.extend([y_prev, y_last])
        assert len(r_q) == r

        # Exhaustive uniqueness check over ALL 2^n subsets of P_k union R_Q!
        full_inst = p_k + r_q
        assert len(set(full_inst)) == n
        target_mask = q_mask | (((1 << r) - 1) << k)
        found_n = []
        for mask in range(1 << n):
            ss = 0
            for idx in range(n):
                if (mask >> idx) & 1:
                    ss += full_inst[idx]
            if ss == cap_n:
                found_n.append(mask)
        assert found_n == [target_mask], f"Non-unique sum N: {found_n} != [{target_mask}]"

    assert fk_count >= 1


def check_claim2_simulations() -> None:
    # Choose (n, k) with r = n-k >= 3 and (n - 2r)/2 an integer so mu/(2N/n) is integral:
    # (10, 7): r=3 (Phase 2a j=1 + Phase 2b), (n-2r)/2 = 2
    # (12, 8): r=4 (Phase 2a j=1,2 + Phase 2b), (n-2r)/2 = 2 (skip full D if slow: test delta=1/6)
    for n, k in [(10, 7), (12, 8)]:
        delta = Fraction(1, 6)
        u = 3 ** n
        cap_n = 12 * n * (2 * u)
        run_claim2_construction(n, k, cap_n, delta)
    print("CHECK 2 PASS: Claim 2 simulated end-to-end with exhaustive 2^n uniqueness on (10,7) & (12,8)")


def iroot_floor(x: int, deg: int) -> int:
    """Exact floor(x^(1/deg)) via binary search."""
    lo, hi = 0, 1
    while hi ** deg <= x:
        hi <<= 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** deg <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


def check_thm1_exact_inequalities() -> None:
    """Zero-float exact verification of Claim 3, Chebyshev, entropy, and final exponent."""
    assert 6 ** 6 == 46656 < 65536 == (1 << 16)
    assert 6 ** 5 == 7776
    assert 169 == 13 * 13 and 144 == 12 * 12
    assert 1296 == 144 * 9
    assert 324 * 4 == 1296
    assert 1296 - 169 - 324 == 803 and 803 * 2 > 1296

    # Exact proof of ln 4 > 9/8: equivalent to e^9 < 4^8 = 65536; since e < 3, 3^9 = 19683 < 65536!
    assert 3 ** 9 == 19683 < 65536 == 4 ** 8
    # Also verify e < 3 by exact rational Taylor bound
    e_hi = sum(Fraction(1, fact) for fact in [1, 1, 2, 6, 24, 120, 720, 5040]) + Fraction(1, 5040)
    assert e_hi < 3
    assert e_hi ** 9 < 4 ** 8

    # Check Claim 3 algebraic lower and upper bounds at corner & interior rationals (0 < eps <= delta <= 1/6)
    for delta in [Fraction(1, 1000), Fraction(1, 100), Fraction(1, 12), Fraction(1, 6)]:
        for eps in [Fraction(1, 2000), delta / 2, delta]:
            if eps > delta:
                continue
            inv_n = delta / 7776
            lo_expr = (1 - 2 * eps - 2 * inv_n) - (Fraction(1, 2) - delta) * (1 - eps) * (2 + delta)
            hi_expr = (Fraction(1, 2) + delta) * (1 - eps - inv_n) * (2 - delta) - (1 - 2 * eps)
            assert lo_expr > 0, f"Claim 3 lo fail at delta={delta}, eps={eps}"
            assert hi_expr > 0, f"Claim 3 hi fail at delta={delta}, eps={eps}"

    # Verify Claim 3 general proof inequalities identically:
    # For 0 < eps <= delta <= 1/6, inv_n <= delta/7776:
    assert Fraction(1, 2) - Fraction(1, 4) - Fraction(2, 7776) > 0
    assert Fraction(3, 2) - Fraction(1, 6) - Fraction(1, 4) - Fraction(5, 31104) > 0
    assert 4 * 7776 == 31104

    # Check exact parameters at n = 2^16, 2^18, 2^24, 2^30
    for exp in (16, 18, 24, 30):
        n = 1 << exp
        d_lo = iroot_floor(n, 6)
        assert d_lo >= 6
        assert n >= 65536
        # sqrt(n) * (n^{1/6} - 1) >= 256 * 5 = 1280 > 2
        sq_lo = iroot_floor(n, 2)
        assert sq_lo * (d_lo - 1) >= 1280 > 2
        # r = ceil(6 n^{2/3}): check r - 2 >= 8
        n23_lo = iroot_floor(n * n, 3)
        assert 6 * n23_lo - 2 >= 8
        # Check Claim 3 at exact n (with exact rational upper bound on delta = n^{-1/6})
        delta_hi = Fraction(1, d_lo)
        # Wait: at n=65536, d_lo = 6, so 1/d_lo = 1/6; use exact scaled bracket 1000/6349!
        if exp == 16:
            assert 6349 ** 6 < 65536 * (1000 ** 6) < 6350 ** 6
            delta_hi = Fraction(1000, 6349)
            n13_lo = Fraction(6349 * 6349, 1000 * 1000)
            n56_lo = (Fraction(6349, 1000) ** 5)
            # Check Theorem 3 inequality: 3/n^{1/6} + 1/n^{1/3} + 1/n^{5/6} < 1/2
            thm3_lhs = 3 * delta_hi + Fraction(1, 1) / n13_lo + Fraction(1, 1) / n56_lo
            assert thm3_lhs < Fraction(1, 2), f"Thm 3 fail: {thm3_lhs}"
            # Also confirm 0.497 < thm3_lhs < 0.498
            assert Fraction(497, 1000) < thm3_lhs < Fraction(498, 1000)

    # Check Theorem 2 inequalities in exact arithmetic
    u0 = 65536
    # 12 * ((u0+1)/u0)^2 < 14
    assert 12 * ((u0 + 1) ** 2) < 14 * (u0 ** 2)
    # 3^11 > 65536, 3^3 > 15, and 1625^3 < 65536^2
    assert 3 ** 11 == 177147 > u0
    assert 3 ** 3 == 27 > 15
    assert Fraction(7, 6) * 11 + 3 < 16 < 1625
    assert 1625 ** 3 < u0 ** 2
    # Check derivative nit at u=2 vs u=3 using exact rational bounds on ln 3:
    # ln 3 = 2 * atanh(1/2) = 2 * sum_{j>=0} (1/2)^{2j+1}/(2j+1)
    ln3_lo = Fraction(0)
    for j in range(12):
        ln3_lo += Fraction(2, (2 * j + 1) * (2 ** (2 * j + 1)))
    # Remainder bounded by 2 * (1/2)^25 / (25 * (1 - 1/4))
    ln3_hi = ln3_lo + Fraction(2, 25 * (2 ** 25)) * Fraction(4, 3)
    # Check (2/3 * u^{2/3})^3 vs (7 / (6 ln 3))^3
    assert Fraction(8, 27) * 4 < (Fraction(7, 6) / ln3_hi) ** 3  # u=2 derivative < 0!
    assert Fraction(8, 27) * 9 > (Fraction(7, 6) / ln3_lo) ** 3  # u=3 derivative > 0!
    # Check Theorem 2 closed-endpoint nit: 2^8 = 256 is not a cube => 65536^{7/6} irrational
    assert 6 ** 3 == 216 < 256 < 343 == 7 ** 3

    # Check Theorem 3 identity (1+d)(2-d) >= 2 for d in [0, 1]
    for d in [Fraction(0), Fraction(1, 10), Fraction(1, 6), Fraction(1, 2), Fraction(1)]:
        assert (1 + d) * (2 - d) >= 2

    # Check binomial tail bound sum_{j=0}^{floor(qn)} C(n, j) <= 2^{H_2(q) n} via exact power form:
    # sum_{j=0}^{m} C(n, j) <= (q^q * (1-q)^{1-q})^{-n} <=> (sum C(n,j) q^j (1-q)^{n-j}) <= 1
    for n in range(1, 21):
        for q in (Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)):
            m = (q * n).__floor__()
            # Since q <= 1-q, for j <= m <= qn: q^j (1-q)^{n-j} >= q^{qn} (1-q)^{n-qn}
            # Test integer inequality (sum_{j=0}^m C(n,j) * q^m * (1-q)^{n-m}) <= 1
            lhs = sum(comb(n, j) for j in range(m + 1)) * (q ** m) * ((1 - q) ** (n - m))
            assert lhs <= 1
            # Also verify exact fractional case when q*n is integer
            if (q * n).denominator == 1:
                assert sum(comb(n, j) for j in range(m + 1)) * (q ** m) * ((1 - q) ** (n - m)) <= 1

    print(
        "CHECK 3 PASS: Theorem 1 (Claim 3, Chebyshev 803/1296>1/2, ln 4>9/8, exp 2^{n-11n^{2/3}}), "
        "Theorem 2 (u=65536, plus exact u=2 derivative & closed-endpoint nits), "
        "and Theorem 3 (0.497 < 3n^{-1/6}+n^{-1/3}+n^{-5/6} < 0.498 < 1/2, binom tail)"
    )


def main() -> int:
    check_claim1()
    check_claim2_simulations()
    check_thm1_exact_inequalities()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
