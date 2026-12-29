"""Exact-arithmetic verifier for targets/wagner-0512043-anticorrelated-walk.

Pure Python stdlib, zero floats, zero complex, zero ast.Div, zero ast.Pow.
Checks:
1. Brute-force enumeration of all C(3k, k) sequences for k=1..4 (delta=2..8),
   confirming exact tail probabilities P(M_k >= m) = C(3k, k-m) / C(3k, k),
   equality with the 2k-step max (Section 3.4 remark), and exact E_k.
2. Explicit bijection phi / psi (Andre's reflection principle) on every
   sequence in Omega_k and B_{k,m} for k=1..4, 1 <= m <= k.
3. Exact match of E_k (k=1..11, delta=2..22) to all 6-digit truncated decimal
   entries in Table 1 of arXiv:cs/0512043v1, plus exact check that the fractions
   printed in Table 2 are E_1=1/3, E_2=7/15, E_3=46/84 while the fractions in
   Table 1 are the with-replacement values E[max nu_t] for delta=2,4,6.
4. Exact verification of the polynomial identities for sum_{m>=1} m^r 2^{-m}
   (r=0..4) and exact rational inequalities
   1 - 4/k <= E_k < k/(k+1) < 1 and E_k < 1 - 4/k + 93/(2k^2)
   for all k = 1..150, plus product-bound inequalities for all 1 <= m <= k <= 30.
"""

from fractions import Fraction
from itertools import combinations
import math


def check_reflection_bijection_and_bruteforce(k):
    n = 3 * k
    expected_E_num = 0
    for m in range(1, k + 1):
        A_km = set()
        B_km = set()
        for reds in combinations(range(n), k):
            x = [-1] * n
            for i in reds:
                x[i] = 1
            mu = 0
            mx = 0
            for t in range(n):
                mu += x[t]
                if mu > mx:
                    mx = mu
            if mx >= m:
                A_km.add(tuple(x))
        for reds in combinations(range(n), k - m):
            y = [-1] * n
            for i in reds:
                y[i] = 1
            B_km.add(tuple(y))
        # Check phi: A_km -> B_km and psi: B_km -> A_km are mutual inverses
        mapped_B = set()
        for x in A_km:
            mu = 0
            tau = -1
            for t in range(n):
                mu += x[t]
                if mu == m:
                    tau = t
                    break
            assert tau >= 0
            y = tuple(-x[i] if i <= tau else x[i] for i in range(n))
            assert y in B_km
            mapped_B.add(y)
            # Apply psi back
            nu = 0
            sig = -1
            for t in range(n):
                nu += y[t]
                if nu == -m:
                    sig = t
                    break
            assert sig == tau
            x2 = tuple(-y[i] if i <= sig else y[i] for i in range(n))
            assert x2 == x
        assert mapped_B == B_km
        assert len(A_km) == math.comb(n, k - m)
        expected_E_num += len(A_km)

    # Full brute-force E[max_{0<=t<=3k} mu_t] and E[max_{0<=t<=2k} mu_t]
    tot_3k = 0
    tot_2k = 0
    count = 0
    for reds in combinations(range(n), k):
        x = [-1] * n
        for i in reds:
            x[i] = 1
        mu = 0
        mx3 = 0
        mx2 = 0
        for t in range(n):
            mu += x[t]
            if mu > mx3:
                mx3 = mu
            if t < 2 * k and mu > mx2:
                mx2 = mu
        assert mx3 == mx2
        tot_3k += mx3
        tot_2k += mx2
        count += 1
    assert count == math.comb(n, k)
    assert tot_3k == tot_2k == expected_E_num


def trunc6_str(frac):
    # Return truncated 6-digit decimal string matching Table 1 of cs/0512043
    scaled = (frac.numerator * 1000000) // frac.denominator
    whole, rem = divmod(scaled, 1000000)
    return "%d.%06d" % (whole, rem)


def round6_str(frac):
    # Half-up rounding to 6 decimal places
    scaled = (frac.numerator * 1000000 * 2 + frac.denominator) // (2 * frac.denominator)
    whole, rem = divmod(scaled, 1000000)
    return "%d.%06d" % (whole, rem)


def check_paper_tables():
    # Decimal values reported in Table 1 of arXiv:cs/0512043v1 (delta = 2..22)
    table1_dec = {
        1: "0.333333",
        2: "0.466666",  # paper truncated 7/15 = 0.4666666...
        3: "0.547619",
        4: "0.604040",
        5: "0.646354",
        6: "0.679595",
        7: "0.706570",
        8: "0.728995",
        9: "0.747990",
        10: "0.764323",
        11: "0.778541",
    }
    for k, expected in table1_dec.items():
        d = math.comb(3 * k, k)
        s = sum(math.comb(3 * k, k - m) for m in range(1, k + 1))
        ek = Fraction(s, d)
        assert expected in (trunc6_str(ek), round6_str(ek)), (k, ek, expected)

    # Confirm exact fractions printed in Table 2 (swapped in paper) match E_1, E_2, E_3
    assert Fraction(sum(math.comb(3, 1 - m) for m in range(1, 2)), math.comb(3, 1)) == Fraction(1, 3)
    assert Fraction(sum(math.comb(6, 2 - m) for m in range(1, 3)), math.comb(6, 2)) == Fraction(7, 15)
    assert Fraction(sum(math.comb(9, 3 - m) for m in range(1, 4)), math.comb(9, 3)) == Fraction(46, 84)

    # Confirm fractions printed in Table 1 match E[max_{0<=t<=3k} nu_t] (with replacement, p=1/3, q=2/3)
    table1_swapped = {1: Fraction(15, 27), 2: Fraction(524, 729), 3: Fraction(16017, 19683)}
    for k, expected in table1_swapped.items():
        steps = 3 * k
        # DP over state (pos, max_pos) with weight numerator (1 for +1, 2 for -1), denom 3^steps
        dist = {(0, 0): 1}
        for _ in range(steps):
            nd = {}
            for (pos, mx), w in dist.items():
                p1 = pos + 1
                m1 = p1 if p1 > mx else mx
                nd[(p1, m1)] = nd.get((p1, m1), 0) + w
                p2 = pos - 1
                nd[(p2, mx)] = nd.get((p2, mx), 0) + 2 * w
            dist = nd
        denom = 1
        for _ in range(steps):
            denom *= 3
        num = sum(mx * w for (_, mx), w in dist.items())
        assert Fraction(num, denom) == expected, (k, Fraction(num, denom), expected)


def check_series_and_algebraic_identities():
    # Verify exact identities for f_r(x) = sum_{m>=1} m^r x^m at x = 1/2
    # by checking (1 - x)^(r+1) * f_r(x) = numerator polynomial up to degree 15
    deg = 15
    # Represent polynomials as lists of ints
    def poly_mul(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                res[i + j] += ai * bj
        return res

    def eval_poly(p, x):
        acc = Fraction(0, 1)
        xp = Fraction(1, 1)
        for c in p:
            acc += c * xp
            xp *= x
        return acc

    nums = {
        0: [0, 1],
        1: [0, 1],
        2: [0, 1, 1],
        3: [0, 1, 4, 1],
        4: [0, 1, 11, 11, 1],
    }
    expected_vals = {0: 1, 1: 2, 2: 6, 3: 26, 4: 150}
    for r in range(5):
        # Compute f_r(x) truncated to degree deg
        fr = [0] * (deg + 1)
        for m in range(1, deg + 1):
            val = 1
            for _ in range(r):
                val *= m
            fr[m] = val
        # Multiply by (1 - x)^(r+1)
        fac = [1]
        for _ in range(r + 1):
            fac = poly_mul(fac, [1, -1])
        prod = poly_mul(fr, fac)[: deg + 1]
        padded_num = nums[r] + [0] * (deg + 1 - len(nums[r]))
        assert prod == padded_num, (r, prod, padded_num)
        # Also verify recurrence: P_{r+1}(x) = x*(1-x)*P_r'(x) + (r+1)*x*P_r(x)
        if r < 4:
            p = nums[r]
            dp = [i * p[i] for i in range(1, len(p))]
            t1 = poly_mul([0, 1, -1], dp)
            t2 = [(r + 1) * c for c in ([0] + p)]
            L = max(len(t1), len(t2))
            rec = [(t1[i] if i < len(t1) else 0) + (t2[i] if i < len(t2) else 0) for i in range(L)]
            while rec and rec[-1] == 0:
                rec.pop()
            assert rec == nums[r + 1], (r, rec, nums[r + 1])
        # Evaluate P_r(1/2) / (1/2)^(r+1) = 2^(r+1) * P_r(1/2)
        pow2 = 1 << (r + 1)
        assert eval_poly(nums[r], Fraction(1, 2)) * pow2 == expected_vals[r]

    # Check linear combinations used in Steps 3 & 4
    assert 3 * expected_vals[2] - expected_vals[1] == 16
    assert 3 * expected_vals[3] - expected_vals[2] == 72
    assert 9 * expected_vals[4] - 6 * expected_vals[3] + expected_vals[2] == 1200
    assert Fraction(16, 4) == Fraction(4, 1)
    assert Fraction(72, 8) + Fraction(1200, 32) == Fraction(93, 2)


def check_bounds():
    # Verify exact factorial ratio formula and term-by-term bounds for 1 <= m <= k <= 30
    for k in range(1, 31):
        binom_3k_k = math.comb(3 * k, k)
        for m in range(1, k + 1):
            p_km = Fraction(math.comb(3 * k, k - m), binom_3k_k)
            prod = Fraction(1, 1)
            prod_b = Fraction(1, 1)
            prod_c = Fraction(1, 1)
            sum_a = Fraction(0, 1)
            sum_c = Fraction(0, 1)
            for j in range(m):
                b = Fraction(3 * j + 1, 2 * k + 1 + j)
                a = Fraction(3 * j + 1, 2 * k)
                c = Fraction(3 * j + 1, 2 * k + m)
                assert Fraction(0, 1) < b < Fraction(1, 1)
                assert Fraction(0, 1) < c < Fraction(1, 1)
                assert c <= b <= a
                prod *= Fraction(k - j, 2 * k + 1 + j)
                prod_b *= Fraction(1, 1) - b
                prod_c *= Fraction(1, 1) - c
                sum_a += a
                sum_c += c
            assert p_km == prod
            pow2 = 1 << m
            assert prod * pow2 == prod_b
            A_m = 3 * m * m - m
            assert sum_a == Fraction(A_m, 4 * k)
            assert sum_c == Fraction(A_m, 4 * k + 2 * m)
            assert prod_b >= Fraction(1, 1) - sum_a
            assert prod_b <= prod_c <= Fraction(1, 1) - sum_c + Fraction(1, 2) * sum_c * sum_c
            R_km = (
                Fraction(1, 1)
                - Fraction(A_m, 4 * k)
                + Fraction(m * A_m, 8 * k * k)
                + Fraction(A_m * A_m, 32 * k * k)
            )
            assert Fraction(1, 1) - sum_c + Fraction(1, 2) * sum_c * sum_c <= R_km
            assert R_km > Fraction(0, 1)
            base_pow = Fraction(1, 1)
            base_k = Fraction(k, 2 * k + 1)
            for _ in range(m):
                base_pow *= base_k
            assert p_km <= base_pow

    # Verify global two-sided bounds for all k = 1..150
    for k in range(1, 151):
        d = math.comb(3 * k, k)
        s = sum(math.comb(3 * k, k - m) for m in range(1, k + 1))
        ek = Fraction(s, d)
        lo = Fraction(k - 4, k)
        hi1 = Fraction(k, k + 1)
        hi2 = Fraction(1, 1) - Fraction(4, k) + Fraction(93, 2 * k * k)
        assert lo < ek < hi1 < Fraction(1, 1), (k, lo, ek, hi1)
        assert ek < hi2, (k, ek, hi2)
        # Also verify m = k + 1 tail negativity condition from Step 3
        assert 3 * (k + 1) * (k + 1) - (k + 1) > 4 * k
        # And Step 2 geometric series bound
        geo_sum = Fraction(0, 1)
        term = Fraction(1, 1)
        base = Fraction(k, 2 * k + 1)
        for _ in range(1, k + 1):
            term *= base
            geo_sum += term
        assert ek <= geo_sum < hi1


def main():
    for k in range(1, 5):
        check_reflection_bijection_and_bruteforce(k)
    check_paper_tables()
    check_series_and_algebraic_identities()
    check_bounds()
    print("PASS")


if __name__ == "__main__":
    main()
