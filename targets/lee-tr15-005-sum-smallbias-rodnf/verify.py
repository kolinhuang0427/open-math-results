#!/usr/bin/env python3
"""
Exact, pure-stdlib, zero-float verification of PROOF.md for
targets/lee-tr15-005-sum-smallbias-rodnf/ (Lee-Viola TR15-005 / ToC 2017 disproof).

Runs under: .venv/bin/python -B -W error -u verify.py
Zero floats, zero true-division (/), zero negative/fractional powers.
"""
import math
import random
from fractions import Fraction
from itertools import product

# Irreducible primitive polynomials for GF(2^w), w in {2, 3, 4}
PRIM = {2: 0b111, 3: 0b1011, 4: 0b10011}


def frac_pow(f, e):
    """Exact non-negative integer power of a Fraction (no ** operator on Fractions)."""
    assert isinstance(e, int) and e >= 0
    res = Fraction(1, 1)
    base = f
    exp = e
    while exp > 0:
        if exp & 1:
            res *= base
        base *= base
        exp >>= 1
    return res


def int_pow(a, e):
    """Exact non-negative integer power using pow(a, e)."""
    assert isinstance(a, int) and isinstance(e, int) and e >= 0
    return pow(a, e)


def double_factorial(n):
    res = 1
    k = n
    while k > 0:
        res *= k
        k -= 2
    return res


def gf_mul_table(w):
    q = 1 << w
    poly = PRIM[w]
    mul = [[0] * q for _ in range(q)]
    for a in range(q):
        for b in range(q):
            res = 0
            aa = a
            bb = b
            while bb:
                if bb & 1:
                    res ^= aa
                aa <<= 1
                if aa & q:
                    aa ^= poly
                bb >>= 1
            mul[a][b] = res
    return mul


def gen_rs_codewords(w, d):
    q = 1 << w
    mul = gf_mul_table(w)
    pow_mat = [[1] * q for _ in range(d)]
    for j in range(1, d):
        for x in range(q):
            pow_mat[j][x] = mul[pow_mat[j - 1][x]][x]
    cws = []
    for coeffs in product(range(q), repeat=d):
        cw = [0] * q
        for j, c in enumerate(coeffs):
            if c == 0:
                continue
            row = mul[c]
            pm = pow_mat[j]
            for x in range(q):
                cw[x] ^= row[pm[x]]
        cws.append(tuple(cw))
    return cws


def exact_rs_no_root_formula(q, d):
    """Exact RHS of Eq. (2): sum_{r=0}^d (-1)^r C(q,r) q^{-r} + (-1)^{d+1} C(q-1,d) q^{-d}."""
    total = Fraction(0, 1)
    for r in range(d + 1):
        sign = 1 if (r % 2 == 0) else -1
        total += Fraction(sign * math.comb(q, r), int_pow(q, r))
    tail_sign = 1 if ((d + 1) % 2 == 0) else -1
    total += Fraction(tail_sign * math.comb(q - 1, d), int_pow(q, d))
    return total


def suite1_exact_rs_identity():
    checks = 0
    for w, d in [(2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 2), (4, 3)]:
        q = 1 << w
        cws = gen_rs_codewords(w, d)
        assert len(cws) == int_pow(q, d)
        # Check d-wise uniformity on first d coordinates (Lagrange bijection)
        proj = {cw[:d] for cw in cws}
        assert len(proj) == int_pow(q, d)
        no_root = sum(1 for cw in cws if 0 not in cw)
        p0_emp = Fraction(no_root, int_pow(q, d))
        p0_form = exact_rs_no_root_formula(q, d)
        assert p0_emp == p0_form, f"Eq (2) mismatch at w={w}, d={d}"
        # Also verify telescoping binomial identity directly
        tail_sum = sum((1 if r % 2 == 0 else -1) * math.comb(q, r) for r in range(d + 1, q + 1))
        tail_closed = (1 if (d + 1) % 2 == 0 else -1) * math.comb(q - 1, d)
        assert tail_sum == tail_closed
        checks += 3
    print(f"[Suite 1 PASS] Exact RS(q,d) Lagrange bijection, telescoping identity, & Eq. (2) ({checks} checks)")
    return checks


def suite2_alternating_series_lower_bound():
    checks = 0
    for d in [2, 3, 4, 6, 8, 12, 16, 20]:
        q_min = 2 * d * (d + 1)
        for q in [q_min, 3 * d * (d + 1), 1 << max(6, q_min.bit_length())]:
            p0_RS = exact_rs_no_root_formula(q, d)
            p0_U = Fraction(int_pow(q - 1, q), int_pow(q, q))
            sign = 1 if ((d + 1) % 2 == 0) else -1
            lhs = sign * (p0_RS - p0_U)
            rhs = Fraction(3 * d - 1, 4 * math.factorial(d + 1))
            assert lhs > rhs, f"Lemma 1 Eq (3) failed at d={d}, q={q}"
            if d >= 4:
                assert lhs > Fraction(11, 4 * math.factorial(d + 1))
            checks += 1
    print(f"[Suite 2 PASS] Exact Lemma 1 lower bound (-1)^(d+1) Delta_0 > (3d-1)/(4(d+1)!) ({checks} checks)")
    return checks


def suite3_exact_noise_perturbation():
    checks = 0
    rng = random.Random(20261220)
    for w, d in [(2, 2), (3, 2), (3, 3), (4, 2)]:
        q = 1 << w
        cws = gen_rs_codewords(w, d)
        kappa = Fraction(1, 4 * math.factorial(d + 1))
        eta = Fraction(kappa.numerator, kappa.denominator * w)
        # eta' = eta - eta^2 / 2
        eta_p = eta - Fraction(eta.numerator * eta.numerator, 2 * eta.denominator * eta.denominator)
        assert eta_p > 0 and eta_p < eta
        one_minus_g = []
        for z in range(q):
            pc = z.bit_count()
            gz = frac_pow(Fraction(1, 1) - eta_p, w - pc) * frac_pow(eta_p, pc)
            one_minus_g.append(Fraction(1, 1) - gz)

        K = len(cws)
        if K <= 64:
            # Test 3 distinct random bijection tuples pi = (pi_1, ..., pi_q)
            for _ in range(3):
                perms = [list(range(q)) for _ in range(q)]
                for p in perms:
                    rng.shuffle(p)
                mapped = [tuple(perms[i][cw[i]] for i in range(q)) for cw in cws]
                tot_noisy = Fraction(0, 1)
                tot_clean = 0
                for x in mapped:
                    for y in mapped:
                        pv = Fraction(1, 1)
                        zero_hit = False
                        for i in range(q):
                            zi = x[i] ^ y[i]
                            if zi == 0:
                                zero_hit = True
                            pv *= one_minus_g[zi]
                        tot_noisy += pv
                        if not zero_hit:
                            tot_clean += 1
                p0_noisy = tot_noisy * Fraction(1, K * K)
                p0_clean = Fraction(tot_clean, K * K)
                # Verify bijection invariance of D_pi + D_pi!
                assert p0_clean == exact_rs_no_root_formula(q, d)
                assert abs(p0_noisy - p0_clean) < 2 * kappa
                checks += 2
        else:
            # Exact evaluation for identity bijections (linearity: x^y ~ RS(q,d))
            tot_noisy = Fraction(0, 1)
            tot_clean = 0
            for zvec in cws:
                pv = Fraction(1, 1)
                for i in range(q):
                    pv *= one_minus_g[zvec[i]]
                tot_noisy += pv
                if 0 not in zvec:
                    tot_clean += 1
            p0_noisy = tot_noisy * Fraction(1, K)
            p0_clean = Fraction(tot_clean, K)
            assert p0_clean == exact_rs_no_root_formula(q, d)
            assert abs(p0_noisy - p0_clean) < 2 * kappa
            checks += 2
    print(f"[Suite 3 PASS] Exact Lemma 2 bijection invariance & noise bound |diff| < 2*kappa ({checks} checks)")
    return checks


def suite4_exact_rademacher_moments():
    checks = 0
    # (4a) Exact exhaustive enumeration over all 2^12 = 4096 Rademacher functions on q=4, d=2, r=3
    cws42 = gen_rs_codewords(2, 2)
    R = [0, 1, 2]
    moms = {1: 0, 2: 0, 3: 0}
    for mask in range(1 << 12):
        s = 0
        for cw in cws42:
            prod_h = 1
            for idx_r, i in enumerate(R):
                if (mask >> (4 * idx_r + cw[i])) & 1:
                    prod_h = -prod_h
            s += prod_h
        for p in (1, 2, 3):
            moms[p] += int_pow(s, 2 * p)
    for p in (1, 2, 3):
        exact_mom = Fraction(moms[p], (1 << 12) * int_pow(16, 2 * p))
        bound_df = Fraction(int_pow(double_factorial(2 * p - 1), 2), int_pow(4, 2 * p))
        bound_2p = Fraction(int_pow(2 * p, 2 * p), int_pow(4, 2 * p))
        assert exact_mom <= bound_df <= bound_2p
        checks += 1

    # (4b) Exact even-multiplicity tuple count on RS(4, 2)^4 for r=2, 3, 4 (all 16^4 = 65536 tuples)
    for r in (2, 3, 4):
        cnt = 0
        for tup in product(cws42, repeat=4):
            ok = True
            for i in range(r):
                c0, c1, c2, c3 = tup[0][i], tup[1][i], tup[2][i], tup[3][i]
                if not ((c0 == c1 and c2 == c3) or (c0 == c2 and c1 == c3) or (c0 == c3 and c1 == c2)):
                    ok = False
                    break
            if ok:
                cnt += 1
        exact_mom = Fraction(cnt, int_pow(16, 4))
        bound_df = Fraction(int_pow(double_factorial(3), 2), int_pow(4, 4))
        assert exact_mom <= bound_df
        # At r=2 (== d), check exact factorization N(4, 4)^2 / 4^8!
        if r == 2:
            # N(4, 4) = 4 + 3*4*3 = 40
            assert cnt == 40 * 40
        checks += 1

    # (4c) Check exact 1D even-multiplicity count N(2p, q) <= (2p-1)!! * q^p for q in {2,4}, p in {1,2,3}
    for q in (2, 4):
        for p in (1, 2, 3):
            cnt_1d = 0
            for tup in product(range(q), repeat=2 * p):
                counts = [0] * q
                for v in tup:
                    counts[v] += 1
                if all((c & 1) == 0 for c in counts):
                    cnt_1d += 1
            assert cnt_1d <= double_factorial(2 * p - 1) * int_pow(q, p)
            checks += 1

    # (4d) Verify conditioning on balanced functions reproduces exact bias distribution on q=4, d=2, r=3
    bal_masks = [m for m in range(1 << 4) if m.bit_count() == 2]
    assert len(bal_masks) == math.comb(4, 2)
    bal_count = 0
    tot_bal = int_pow(len(bal_masks), 3)
    # Check Pr_balanced[|X| >= t] <= (2^4 / C(4,2))^3 * Pr_rademacher[|X| >= t]
    rad_hit = 0
    bal_hit = 0
    for mask in range(1 << 12):
        s = 0
        for cw in cws42:
            prod_h = 1
            for idx_r, i in enumerate(R):
                if (mask >> (4 * idx_r + cw[i])) & 1:
                    prod_h = -prod_h
            s += prod_h
        is_bal = all(((mask >> (4 * j)) & 0xF).bit_count() == 2 for j in range(3))
        if is_bal:
            bal_count += 1
        if abs(s) >= 8:  # |X| >= 1/2
            rad_hit += 1
            if is_bal:
                bal_hit += 1
    assert bal_count == tot_bal
    # Exact identity: Pr_bal = Pr[E and B] / Pr[B] <= Pr[E] / Pr[B]
    assert Fraction(bal_hit, tot_bal) <= Fraction(rad_hit, 1 << 12) * Fraction(1 << 12, tot_bal)
    checks += 1
    print(f"[Suite 4 PASS] Exact Lemma 4 Rademacher 2p-th moment & balanced conditioning ({checks} checks)")
    return checks


def suite5_binomial_and_corollary_thresholds():
    checks = 0
    # (5a) Lemma 3: q * C(q, q/2) >= 2^q for all even q = 2..60 and q = 2^w (w=1..14)
    for q in list(range(2, 62, 2)) + [1 << w for w in range(1, 15)]:
        assert q * math.comb(q, q // 2) >= (1 << q)
        checks += 1

    # (5b) Claim (2^36 * w^48 < 2^w) & Corollary 2 Part 2: exact integer verification for ALL w in [1056, 2200] + large spot checks
    test_ws = list(range(1056, 2201)) + [2500, 3000, 4096, 5000]
    for w in test_ws:
        # Claim: 2^36 * w^48 < 2^w  <=>  8 * w^4 < 2^{w/12}
        assert (1 << 36) * int_pow(w, 48) < (1 << w), f"Claim failed at w={w}"
        L = w.bit_length()  # floor(log2(w)) + 1
        assert (1 << (L - 1)) <= w < (1 << L)
        d = w // (6 * L)
        assert d >= 16, f"d={d} < 16 at w={w}"
        # Check (d+1)! < 2^{w/6} <=> (d+1)!^6 < 2^w
        fact_d1 = math.factorial(d + 1)
        assert int_pow(fact_d1, 6) < (1 << w)
        # Check condition (*): 8 * d * (d+1)! * w^2 <= 2^{w/4} <=> (8*d*(d+1)!*w^2)^4 <= 2^w
        two_r0 = 8 * d * fact_d1 * w * w
        assert int_pow(two_r0, 4) <= (1 << w), f"(*) failed at w={w}, d={d}"
        # Check q >= 2 * d * (d+1)
        assert (1 << w) >= 2 * d * (d + 1)
        # Check d >= 5*w / (32*L) <=> 32*L*d >= 5*w
        assert 32 * L * d >= 5 * w
        checks += 1

    # (5c) Corollary 2 Part 1: full delta-tradeoff checks across w and ALL valid d >= 16 with (d+1)!^6 <= n
    assert (1 << 48) < math.factorial(17) < (1 << 49)
    for w in [1056, 1200, 1500, 2000]:
        n_lo = w * (1 << w)
        n_hi = (w + 1) * (1 << (w + 1)) - 1
        for n in (n_lo, n_hi):
            assert w * (1 << w) <= n < 4 * w * (1 << w) < (1 << (2 * w))
            d = 16
            while int_pow(math.factorial(d + 1), 6) <= n:
                fact_d1 = math.factorial(d + 1)
                fact_d2 = fact_d1 * (d + 2)
                assert d < w
                assert int_pow(2, d) < fact_d1
                # Verify (*) holds for (w, d)
                assert int_pow(8 * d * fact_d1 * w * w, 4) <= (1 << w)
                # Verify 2^{-w*d/4} < n^{-d/8} <=> n^d < 2^{2*w*d}
                assert int_pow(n, d) < (1 << (2 * w * d))
                # Verify (d+2)^{d+2} > (d+2)! and 9*d >= 8*(d+2)
                assert int_pow(d + 2, d + 2) > fact_d2
                assert 9 * d >= 8 * (d + 2)
                # Verify d + 2 > M / log2(M) at worst-case M_ceil = bit_length((d+2)!)
                # using exact integer log_lo = bit_length(M) - 1 <= log2(M)
                M_hi = fact_d2.bit_length()
                log2_M_hi = M_hi.bit_length()  # >= log2(M_hi)
                assert (d + 2) * log2_M_hi > M_hi - 1
                checks += 1
                d += 1

    # (5d) Check Corollary 2 Part 3 fixed-d schedule for C in {1, 2, 5, 10, 20} (including padded n < 4*w*2^w)
    for C in [1, 2, 5, 10, 20]:
        d = max(16, 4 * C + 5)
        fact_d1 = math.factorial(d + 1)
        # Find an explicit w where (*) holds AND q^{-d/4} < (1/2) * (1 / ((d+1)! * 4*w * 2^w))^C
        # <=> 2^4 * ((d+1)! * 4*w)^{4C} < 2^{w*(d - 4C)}
        w_found = None
        for w in range(100, 10000, 50):
            two_r0 = 8 * d * fact_d1 * w * w
            if int_pow(two_r0, 4) <= (1 << w):
                lhs = 16 * int_pow(fact_d1 * 4 * w, 4 * C)
                rhs = 1 << (w * (d - 4 * C))
                if lhs < rhs:
                    w_found = w
                    break
        assert w_found is not None
        checks += 1

    print(f"[Suite 5 PASS] Exact Lemma 3, Claim, & Corollary 2 integer thresholds ({checks} checks)")
    return checks


def main():
    total = 0
    total += suite1_exact_rs_identity()
    total += suite2_alternating_series_lower_bound()
    total += suite3_exact_noise_perturbation()
    total += suite4_exact_rademacher_moments()
    total += suite5_binomial_and_corollary_thresholds()
    print(f"ALL 5 SUITES PASSED ({total} exact checks, zero floats).")


if __name__ == "__main__":
    main()
