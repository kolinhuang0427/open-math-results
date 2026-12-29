"""Exact zero-float verifier for burcsi-1404.2824-memberpn-avg-linear."""

from fractions import Fraction


def pow_int(base, exp):
    acc = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            acc = acc * b
        b = b * b
        e >>= 1
    return acc


def blocks_from_bits(bits):
    out = []
    i = 0
    n = len(bits)
    while i < n:
        s = 0
        while i < n and bits[i] == 1:
            s += 1
            i += 1
        t = 0
        while i < n and bits[i] == 0:
            t += 1
            i += 1
        out.append((s, t))
    return out


def pass_test_a(bits):
    bl = blocks_from_bits(bits)
    s1 = bl[0][0]
    for i in range(1, len(bl)):
        if bl[i][0] > s1:
            return False
    return True


def pass_test_b(bits):
    bl = blocks_from_bits(bits)
    s1, t1 = bl[0]
    for i in range(1, len(bl)):
        sp, tp = bl[i - 1]
        si = bl[i][0]
        if sp + tp + si <= s1 + t1 and sp + si > s1:
            return False
    return True


def is_prefix_normal(bits):
    n = len(bits)
    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + bits[i]
    for i in range(1, n):
        f = 0
        for j in range(i, n):
            f += bits[j]
            if f > pref[j - i + 1]:
                return False
    return True


def round_milli_exact(num, den):
    """Return rounded integer value of (1000 * num) / den (round half to even)."""
    q, r = divmod(1000 * num, den)
    two_r = 2 * r
    if two_r > den or (two_r == den and (q & 1) == 1):
        q += 1
    return q


def avoid_counts(r, max_m):
    """Return list [a_r(0), a_r(1), ..., a_r(max_m)] counting {0,1}^m avoiding 1^r."""
    dp = [1] + [0] * (r - 1)
    res = [1]
    for _ in range(max_m):
        total = sum(dp)
        ndp = [total] + dp[:-1]
        dp = ndp
        res.append(sum(dp))
    return res


def test_1_bruteforce_and_soundness():
    expected_a = {10: 2500, 12: 2561, 14: 2602}
    expected_b = {10: 2168, 12: 2142, 14: 2121}
    for n in range(1, 15):
        ma = 0
        mb = 0
        pn = 0
        total = pow_int(2, n)
        for x in range(total):
            bits = [(x >> k) & 1 for k in range(n - 1, -1, -1)]
            pa = pass_test_a(bits)
            pb = pass_test_b(bits)
            is_pn = is_prefix_normal(bits)
            if is_pn:
                pn += 1
                assert pa, ("Test (a) rejected PN word", n, bits)
                assert pb, ("Test (b) rejected PN word", n, bits)
            if pa:
                ma += 1
                if pb:
                    mb += 1
        assert mb <= ma
        # Exact match with Eq. (1): M_a(n) = 1 + sum_{r=1}^n a_r(n - r)
        ma_dp = 1
        for r in range(1, n + 1):
            ma_dp += avoid_counts(r, n - r)[n - r]
        assert ma == ma_dp, (n, ma, ma_dp)
        assert n * ma < 50 * total
        if n in expected_a:
            assert round_milli_exact(n * ma, total) == expected_a[n], (n, ma)
            assert round_milli_exact(n * mb, total) == expected_b[n], (n, mb)
    print("TEST 1 PASS: brute-force n=1..14, soundness, Eq.(1), Table (a)&(b) exact")


def test_2_dp_and_table_a():
    expected_table_a = {
        10: 2500,
        12: 2561,
        14: 2602,
        16: 2632,  # exact 2.631836 rounds to 2.632 (paper printed truncated 2.631)
        18: 2656,
        20: 2675,
        22: 2693,
        24: 2708,
    }
    # Precompute a_r(m) for r=1..200, m<=200-r
    max_n = 200
    a_tbl = {}
    for r in range(1, max_n + 1):
        a_tbl[r] = avoid_counts(r, max_n - r)
    max_ratio = Fraction(0)
    for n in range(1, max_n + 1):
        ma = 1
        for r in range(1, n + 1):
            ma += a_tbl[r][n - r]
        total = pow_int(2, n)
        assert n * ma < 50 * total
        ratio = Fraction(n * ma, total)
        assert ratio < Fraction(3), (n, ratio)
        if ratio > max_ratio:
            max_ratio = ratio
        if n in expected_table_a:
            got = round_milli_exact(n * ma, total)
            assert got == expected_table_a[n], (n, got, expected_table_a[n])
    print("TEST 2 PASS: DP n=1..200, all n*M_a/2^n < 3 < 50, Table (a) matched")


def test_3_lemma_induction_exact():
    for r in range(1, 21):
        pow2_r = pow_int(2, r)
        pow2_rp1 = 2 * pow2_r
        q = Fraction(pow2_rp1 - 1, pow2_rp1)
        # Base bound: q^(r-1) > 1/2 and Bernoulli lower bound
        q_rm1 = Fraction(1)
        for _ in range(r - 1):
            q_rm1 = q_rm1 * q
        assert q_rm1 > Fraction(1, 2)
        assert q_rm1 >= Fraction(1) - Fraction(r - 1, pow2_rp1)
        assert Fraction(r - 1, pow2_rp1) < Fraction(1, 2)
        # Geometric sum: sum_{j=1}^r (2q)^(-j) < 1
        inv_2q = Fraction(pow2_r, pow2_rp1 - 1)
        gsum = Fraction(0)
        cur = Fraction(1)
        for _ in range(r):
            cur = cur * inv_2q
            gsum = gsum + cur
        assert gsum < Fraction(1), (r, gsum)
        # Exact recurrence and Lemma (2) bound for m=0..40
        counts = avoid_counts(r, 40)
        for m in range(41):
            if m >= r:
                assert counts[m] == sum(counts[m - j] for j in range(1, r + 1))
            p_rm = Fraction(counts[m], pow_int(2, m))
            q_m = Fraction(1)
            for _ in range(m):
                q_m = q_m * q
            assert p_rm <= Fraction(2) * q_m, (r, m, p_rm, q_m)
    print("TEST 3 PASS: exact recurrence & Lemma (2) for r=1..20, m=0..40")


def test_4_step3_bounds_exact():
    for n in range(1, 201):
        h = n >> 1
        # Small-n bound: n / 2^n <= 1/2 and n / 2^floor(n/2) <= 3/2
        assert 2 * n <= pow_int(2, n)
        assert 2 * n <= 3 * pow_int(2, h)
        if n >= 4:
            assert 4 * n <= 5 * pow_int(2, h)
        # Geometric-set bound: sum_{r=1}^h x_r * b(x_r) < 6,
        # where b(u) = 1 for u <= 1 and b(u) = 2 / u^2 for u > 1
        s_low = Fraction(0)
        s_high = Fraction(0)
        for r in range(1, h + 1):
            u = Fraction(n, pow_int(2, r + 2))
            if u <= Fraction(1):
                s_low = s_low + u
            else:
                s_high = s_high + Fraction(2) * Fraction(u.denominator, u.numerator)
        assert s_low <= Fraction(2), (n, s_low)
        assert s_high < Fraction(4), (n, s_high)
        assert s_low + s_high < Fraction(6), (n, s_low + s_high)
    print("TEST 4 PASS: Step 3 exact rational bounds for n=1..200")


def main():
    test_1_bruteforce_and_soundness()
    test_2_dp_and_table_a()
    test_3_lemma_induction_exact()
    test_4_step3_bounds_exact()
    print("PASS")


if __name__ == "__main__":
    main()
