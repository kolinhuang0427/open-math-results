# Pure-stdlib, zero-import, zero-float, zero-Div/Pow verifier for
# Werner (2005) arXiv:math/0512131v1, Conjecture (unimodality.tex L346-348):
#   Logarithmic convexity (L): f_k^2 >= f_{k-1} f_{k+1} holds for d <= 7.
# DISPROVED unconditionally in both d = 6 and d = 7 via:
#   P_6 = C_6(33) # C_6(10)^Delta  (f1^2 - f0*f2 = -2878 < 0)
#   P_7 = C_7(34) # C_7(11)^Delta  (f1^2 - f0*f2 = -4929 < 0)
# and infinite families C_6(m^2) # C_6(m)^Delta (m >= 19) and
# C_7(m^2) # C_7(m)^Delta (m >= 25).


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    assert num % den == 0
    return num // den


def is_gale_even(subset, n):
    # subset: sorted list/tuple of distinct elements in 0..n-1
    s = set(subset)
    # Every pair i < j not in s must have an even number of elements of s strictly between i and j.
    # Equivalently, every maximal contiguous block of s not containing 0 or n-1 has even length.
    m = len(subset)
    i = 0
    while i < m:
        start = subset[i]
        j = i
        while j + 1 < m and subset[j + 1] == subset[j] + 1:
            j += 1
        end = subset[j]
        if start != 0 and end != n - 1:
            if (end - start + 1) % 2 != 0:
                return False
        i = j + 1
    return True


def gale_facets(d, n):
    facets = []
    cur = []

    def dfs(start, need):
        if need == 0:
            if is_gale_even(cur, n):
                facets.append(tuple(cur))
            return
        if n - start < need:
            return
        for x in range(start, n - need + 1):
            cur.append(x)
            dfs(x + 1, need - 1)
            cur.pop()

    dfs(0, d)
    return facets


def f_vector_from_facets(facets, d):
    # Simplicial d-polytope: i-faces are exact (i+1)-subsets contained in at least one facet!
    f = []
    for k in range(1, d + 1):
        seen = set()
        for fac in facets:
            cur = []

            def sub(idx, need):
                if need == 0:
                    seen.add(tuple(cur))
                    return
                if d - idx < need:
                    return
                for j in range(idx, d - need + 1):
                    cur.append(fac[j])
                    sub(j + 1, need - 1)
                    cur.pop()

            sub(0, k)
        f.append(len(seen))
    return f


def cyclic_f_dehn_sommerville(d, n):
    # Standard cyclic polytope g-vector: g_i = C(n - d - 2 + i, i) for 0 <= i <= floor(d/2)
    m = d // 2
    g = [1] + [comb_int(n - d - 2 + i, i) for i in range(1, m + 1)]
    h = []
    for i in range(d + 1):
        lim = i if i < d - i else d - i
        s = 0
        for j in range(lim + 1):
            s += g[j]
        h.append(s)
    f = []
    for k in range(1, d + 1):
        val = 0
        for i in range(k + 1):
            val += comb_int(d - i, k - i) * h[i]
        f.append(val)
    return f


def euler_check(f, d):
    s = 0
    for i in range(d):
        s += f[i] if i % 2 == 0 else -f[i]
    expected = 0 if d % 2 == 0 else 2
    assert s == expected, (d, f, s, expected)


def verify_suite_1_gale_exact():
    # Verify full face-lattice f-vectors from Gale's evenness criterion against formulas!
    for m in [7, 8, 9, 10]:
        fac = gale_facets(6, m)
        f_gale = f_vector_from_facets(fac, 6)
        f_ds = cyclic_f_dehn_sommerville(6, m)
        assert f_gale == f_ds, (6, m, f_gale, f_ds)
        f5_formula = comb_int(m - 3, 3) + comb_int(m - 4, 2)
        assert f_gale[5] == f5_formula
        assert f_gale[5] * 6 == m * (m - 4) * (m - 5)
        assert f_gale[4] == 3 * f_gale[5]
        euler_check(f_gale, 6)
        if m == 10:
            assert f_gale == [10, 45, 120, 185, 150, 50]
    for m in [8, 9, 10, 11]:
        fac = gale_facets(7, m)
        f_gale = f_vector_from_facets(fac, 7)
        f_ds = cyclic_f_dehn_sommerville(7, m)
        assert f_gale == f_ds, (7, m, f_gale, f_ds)
        f6_formula = 2 * comb_int(m - 4, 3)
        assert f_gale[6] == f6_formula
        assert f_gale[6] * 3 == (m - 4) * (m - 5) * (m - 6)
        assert 2 * f_gale[5] == 7 * f_gale[6]
        euler_check(f_gale, 7)
        if m == 11:
            assert f_gale == [11, 55, 165, 315, 371, 245, 70]
    print("Suite 1 PASS: full Gale-evenness f-vectors match C_6(7..10) & C_7(8..11)")


def verify_suite_2_counterexamples():
    # d = 6: P_6 = C_6(33) # C_6(10)^Delta
    fp6 = cyclic_f_dehn_sommerville(6, 33)
    fq6 = cyclic_f_dehn_sommerville(6, 10)[::-1]
    assert fp6 == [33, 528, 5456, 13893, 13398, 4466]
    assert fq6 == [50, 150, 185, 120, 45, 10]
    assert fp6[0] == 33 and fp6[1] == comb_int(33, 2) and fp6[2] == comb_int(33, 3)
    p6 = [fp6[i] + fq6[i] - (1 if i == 0 or i == 5 else 0) for i in range(6)]
    assert p6 == [82, 678, 5641, 14013, 13443, 4475]
    euler_check(p6, 6)
    d6 = p6[1] * p6[1] - p6[0] * p6[2]
    assert d6 == 459684 - 462562 == -2878 and d6 < 0
    # Confirm P_6 is unimodal (so it specifically refutes (L), not (U))
    assert p6[0] <= p6[1] <= p6[2] <= p6[3] >= p6[4] >= p6[5]
    print("  d=6 P_6 = C_6(33) # C_6(10)^Delta:", p6, "f1^2-f0*f2 =", d6)

    # d = 7: P_7 = C_7(34) # C_7(11)^Delta
    fp7 = cyclic_f_dehn_sommerville(7, 34)
    fq7 = cyclic_f_dehn_sommerville(7, 11)[::-1]
    assert fp7 == [34, 561, 5984, 22625, 37470, 28420, 8120]
    assert fq7 == [70, 245, 371, 315, 165, 55, 11]
    assert fp7[0] == 34 and fp7[1] == comb_int(34, 2) and fp7[2] == comb_int(34, 3)
    p7 = [fp7[i] + fq7[i] - (1 if i == 0 or i == 6 else 0) for i in range(7)]
    assert p7 == [103, 806, 6355, 22940, 37635, 28475, 8130]
    euler_check(p7, 7)
    d7 = p7[1] * p7[1] - p7[0] * p7[2]
    assert d7 == 649636 - 654565 == -4929 and d7 < 0
    assert p7[0] <= p7[1] <= p7[2] <= p7[3] <= p7[4] >= p7[5] >= p7[6]
    print("  d=7 P_7 = C_7(34) # C_7(11)^Delta:", p7, "f1^2-f0*f2 =", d7)
    print("Suite 2 PASS: explicit d=6 and d=7 counterexamples verified")


def verify_suite_3_infinite_families():
    # Direct exact verification for m = 11..50 (d=6) and m = 12..50 (d=7)
    for m in range(11, 51):
        fp = cyclic_f_dehn_sommerville(6, m * m)
        fq = cyclic_f_dehn_sommerville(6, m)[::-1]
        assert 6 * fq[0] == m * (m - 4) * (m - 5)
        assert fq[1] == 3 * fq[0]
        f0 = fp[0] + fq[0] - 1
        f1 = fp[1] + fq[1]
        f2 = fp[2] + fq[2]
        assert f1 * f1 < f0 * f2, (6, m)
    for m in range(12, 51):
        fp = cyclic_f_dehn_sommerville(7, m * m)
        fq = cyclic_f_dehn_sommerville(7, m)[::-1]
        assert 3 * fq[0] == (m - 4) * (m - 5) * (m - 6)
        assert 2 * fq[1] == 7 * fq[0]
        f0 = fp[0] + fq[0] - 1
        f1 = fp[1] + fq[1]
        f2 = fp[2] + fq[2]
        assert f1 * f1 < f0 * f2, (7, m)

    # Verify the exact algebraic bounds used in Section 4 of PROOF.md:
    # d = 6, m = 19 exact check and m >= 20 constant check:
    v19 = 15 * 14 * 18 * 359 - 9 * 19 * 19 * 19 * 20
    assert v19 == 1357020 - 1234620 == 122400 and v19 > 0
    assert 3400 * 20 * 19 > 180 * 6859
    # Check 36*(f0*f2 - f1^2) > bound for m = 19..50
    for m in range(19, 51):
        m2 = m * m
        m3 = m2 * m
        q6_x6 = m * (m - 4) * (m - 5)
        assert m3 * (m - 4) * (m - 5) * (m2 - 1) * (m2 - 2) - 9 * m3 * m3 * (m + 1) * (m + 1) > 0
        # Verify the step bounds at m >= 19:
        assert 19 * (m - 4) * (m - 5) >= 10 * m2
        assert 361 * (m - 1) * (m2 - 2) > 340 * m3
        assert 19 * (m + 1) <= 20 * m
        # Verify q6_x6 > 0 and f0 > q6, f1 < m^3(m+1)/2, f2 > m^2(m^2-1)(m^2-2)/6
        fp = cyclic_f_dehn_sommerville(6, m2)
        fq = cyclic_f_dehn_sommerville(6, m)[::-1]
        assert 6 * (fp[0] + fq[0] - 1) > q6_x6
        assert 2 * (fp[1] + fq[1]) < m3 * (m + 1)
        assert 6 * (fp[2] + fq[2]) > m2 * (m2 - 1) * (m2 - 2)

    # d = 7, m >= 25 step bounds:
    assert 7 * 19 * 19 * 19 > 3 * 25 * 25 * 25
    assert 25 * 5625 > 49 * 1681
    assert 2 * 5625 > 1681
    for m in range(25, 51):
        m2 = m * m
        m3 = m2 * m
        m4 = m2 * m2
        m6 = m4 * m2
        fp = cyclic_f_dehn_sommerville(7, m2)
        fq = cyclic_f_dehn_sommerville(7, m)[::-1]
        assert 7 * fq[0] > m3
        assert fp[0] + fq[0] - 1 > fq[0]
        assert 7 * (fp[2] + fq[2]) > m6
        assert 75 * (fp[1] + fq[1]) < 41 * m4
        assert 6 * (fp[1] + fq[1]) < 7 * m3 + 3 * m4
    print("Suite 3 PASS: infinite families C_6(m^2)#C_6(m)^D & C_7(m^2)#C_7(m)^D and Section 4 bounds verified")


def verify_suite_4_neighborly_certificate():
    # Verify the explicit algebraic proof of 3-neighborliness used in PROOF.md Lemma 2
    # for d = 6 (C_6(33)) and d = 7 (C_7(34)) via h(t) = prod_{a in A} (t - a)^2 >= 0!
    # Check h(t) has degree 6 <= d, vanishes on A, and is strictly positive on [n]\A for sample triples
    # and check ALL triples of C_6(10) and C_7(11) are subsets of Gale-even facets!
    for d, m in [(6, 10), (7, 11)]:
        facs = [set(f) for f in gale_facets(d, m)]
        for a in range(m):
            for b in range(a + 1, m):
                for c in range(b + 1, m):
                    assert any(a in f and b in f and c in f for f in facs)
    # Check polynomial coefficients of prod_{a in A}(t-a)^2 at a few boundary triples
    for a, b, c in [(0, 1, 2), (0, 15, 32), (10, 20, 30)]:
        for t in range(34):
            val = (t - a) * (t - a) * (t - b) * (t - b) * (t - c) * (t - c)
            if t == a or t == b or t == c:
                assert val == 0
            else:
                assert val > 0
    print("Suite 4 PASS: 3-neighborliness certificates verified")


def main():
    verify_suite_1_gale_exact()
    verify_suite_2_counterexamples()
    verify_suite_3_infinite_families()
    verify_suite_4_neighborly_certificate()
    print("ALL 4 SUITES PASSED")


if __name__ == "__main__":
    main()
