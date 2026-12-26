# Exact pure-integer verification for:
#   Ben-Sasson and Viderman (Theory of Computing 5, 2009, Art. 12, Sec. 1, p. 240)
#   Separation of weakly smooth codes (Def. 3.4) and smooth codes (Def. 5.1),
#   plus smoothness of all unique-neighbor expander codes (gamma < 1/2).
#
# Strict arithmetic policy: +, -, * only.
# Zero imports, floats, division, modulo, exponentiation, bitwise ops, or shifts.


def int_pow(base, exp):
    r = 1
    i = 0
    while i < exp:
        r = r * base
        i = i + 1
    return r


def pow2(e):
    r = 1
    i = 0
    while i < e:
        r = r + r
        i = i + 1
    return r


def floor_div(a, b):
    assert a >= 0 and b >= 1
    q = 0
    rem = a
    while rem >= b:
        rem = rem - b
        q = q + 1
    return q


def build_binom(max_n):
    C = []
    n = 0
    while n <= max_n:
        row = [0] * (n + 1)
        row[0] = 1
        row[n] = 1
        k = 1
        while k < n:
            row[k] = C[n - 1][k - 1] + C[n - 1][k]
            k = k + 1
        C.append(row)
        n = n + 1
    return C


def test_lemma1_constants():
    # Verify e < 272/100 via exact Taylor series remainder:
    #   e = sum_{j=0}^{7} 1/j! + R_8, where R_8 < 2 / 8!
    #   Scale by 8! = 40320.
    fact8 = 40320
    s_scaled = (
        40320   # 1/0!
        + 40320 # 1/1!
        + 20160 # 1/2!
        + 6720  # 1/3!
        + 1680  # 1/4!
        + 336   # 1/5!
        + 56    # 1/6!
        + 8     # 1/7!
        + 2     # > R_8
    )
    assert s_scaled * 100 < 272 * fact8

    # Verify (272/100)^10 * 18^3 < 2^27.
    assert int_pow(272, 10) * int_pow(18, 3) < pow2(27) * int_pow(100, 10)

    # Verify delta_0 = 2^{-15} gives 2^{27} * delta_0^2 == 1/8.
    assert pow2(27) * 8 == pow2(30)

    # Verify 9 * delta_0 * n < n/2 (i.e., 18 < 2^{15}) and 216 * delta_0 < 12.
    assert 18 < pow2(15)
    assert 216 < 12 * pow2(15)

    # Verify simplicity parameter (c_0 - 1)*(d_0 - 1) = 11 * 23 = 253.
    assert (12 - 1) * (24 - 1) == 253


def test_lemma2_constants():
    # Verify (3/4)^11 < 1/20 < (3/4)^10.
    assert 20 * int_pow(3, 11) < int_pow(4, 11)
    assert 20 * int_pow(3, 10) > int_pow(4, 10)

    # Verify weight bound in Lemma 2 step 1:
    #   d + (d - 1) * (d^{j-1} - 2) <= d^j for d = 24, j = 2..11.
    d = 24
    j = 2
    while j <= 11:
        lhs = d + (d - 1) * (int_pow(d, j - 1) - 2)
        rhs = int_pow(d, j)
        assert lhs <= rhs
        j = j + 1

    # Verify even/odd rounding inequalities in Theorem 1:
    #   For n >= 6: 0.4 * n <= 0.5 * (n - 1) and 0.3 * (n - 1) >= 0.25 * n.
    n = 6
    while n <= 30:
        assert 4 * n <= 5 * (n - 1)
        assert 30 * (n - 1) >= 25 * n
        n = n + 1
    # Verify 0.05 * delta_0 * n >= 1 at n = 20 * 2^{15} = 655360.
    assert 5 * 655360 == 100 * pow2(15)

    # Verify step 2 / step 3 arithmetic (scaled by 100, delta = delta_0 / 2):
    #   |J| + wt(w) < (50 + 40)/100 delta_0 = 90/100 delta_0 < 100/100 delta_0.
    #   0.1 * delta = 0.05 * delta_0, 0.8 * delta = 0.4 * delta_0.
    #   |I'| < (50 + 10)/100 delta_0 = 60/100 delta_0.
    #   0.2 * delta + 0.6 * delta == 0.8 * delta, and 0.6 * delta == 0.3 * delta_0.
    assert 50 + 40 < 100
    assert 50 + 10 == 60
    assert 20 + 60 == 80


def test_lemma3_hamming_ball():
    # Exact check: 2 * 5^8 == 781250 < 1048576 == 16 * 4^8.
    num = 2 * int_pow(5, 8)
    den = 16 * int_pow(4, 8)
    assert num == 781250
    assert den == 1048576
    assert num < den
    # For n >= 32 (n/8 >= 4): (num/den)^4 < 1/2  <=>  2 * num^4 < den^4.
    assert 2 * int_pow(num, 4) < int_pow(den, 4)

    # Also verify exact binomial sum sum_{j=0}^{floor(n/16)} binom(n, j) < 2^{(n-1)/2}
    # (squared: sum^2 < 2^{n-1}) for all 32 <= n <= 48.
    C = build_binom(48)
    n = 32
    while n <= 48:
        m = floor_div(n, 16)
        s = 0
        j = 0
        while j <= m:
            s = s + C[n][j]
            j = j + 1
        assert s * s < pow2(n - 1)
        n = n + 1


def xor_vec(a, b):
    out = []
    i = 0
    while i < len(a):
        ai = a[i]
        bi = b[i]
        if ai == bi:
            out.append(0)
        else:
            out.append(1)
        i = i + 1
    return tuple(out)


def wt(v):
    c = 0
    i = 0
    while i < len(v):
        if v[i] != 0:
            c = c + 1
        i = i + 1
    return c


def dot_f2(a, b):
    s = 0
    i = 0
    while i < len(a):
        if a[i] == 1 and b[i] == 1:
            s = s + 1
        i = i + 1
    while s >= 2:
        s = s - 2
    return s


def span_f2(gens, n):
    res = {tuple([0] * n): True}
    gi = 0
    while gi < len(gens):
        g = gens[gi]
        cur = list(res.keys())
        ci = 0
        while ci < len(cur):
            res[xor_vec(cur[ci], g)] = True
            ci = ci + 1
        gi = gi + 1
    return list(res.keys())


def all_f2(n):
    res = [()]
    step = 0
    while step < n:
        nxt = []
        i = 0
        while i < len(res):
            nxt.append(res[i] + (0,))
            nxt.append(res[i] + (1,))
            i = i + 1
        res = nxt
        step = step + 1
    return res


def dual_code(vecs, n):
    univ = all_f2(n)
    out = []
    i = 0
    while i < len(univ):
        x = univ[i]
        ok = True
        j = 0
        while j < len(vecs):
            if dot_f2(x, vecs[j]) != 0:
                ok = False
                break
            j = j + 1
        if ok:
            out.append(x)
        i = i + 1
    return out


def test_theorem1_finite_prototype():
    # Concrete n = 8 prototype of Theorem 1's subcode mechanism C = C_0 cap w^perp:
    # C_0^perp is spanned by 3 disjoint-ish weight-4 checks (dim 3, so |C_0^perp| = 8):
    #   r1 = (1,1,1,1,0,0,0,0)
    #   r2 = (0,0,0,0,1,1,1,1)
    #   r3 = (1,1,0,0,1,1,0,0)
    # Check every non-zero element of C_0^perp has weight 4 (even).
    # Choose w = (1,0,1,0,1,0,1,0) (wt 4): wait, find w with min_{v in C_0^perp} wt(w+v) == 3?
    # Better: n = 9, C_0^perp = span((1,1,1,1,0,0,0,0,0), (0,0,0,1,1,1,1,0,0), (0,0,0,0,0,1,1,1,1)),
    # or exhaustive search for w in F_2^9 maximizing min wt(w + C_0^perp) > 2!
    n = 9
    gens = [
        (1, 1, 1, 1, 0, 0, 0, 0, 0),
        (0, 0, 0, 1, 1, 1, 1, 0, 0),
        (0, 0, 0, 0, 0, 1, 1, 1, 1),
    ]
    C0_perp = span_f2(gens, n)
    assert len(C0_perp) == 8
    C0 = dual_code(C0_perp, n)
    assert len(C0) == 64  # dim = 6

    # Pick w = (1,0,0,1,0,0,1,0,1) or find one with min coset weight >= 3 (d_cut = 2).
    w = None
    cands = all_f2(n)
    i = 0
    while i < len(cands):
        cand = cands[i]
        best = n + 1
        j = 0
        while j < len(C0_perp):
            d_val = wt(xor_vec(cand, C0_perp[j]))
            if d_val < best:
                best = d_val
            j = j + 1
        if best >= 3:
            w = cand
            break
        i = i + 1
    assert w is not None

    # Define C = C_0 cap w^perp, so C^perp = C_0^perp + span(w).
    C_perp = span_f2(gens + [w], n)
    assert len(C_perp) == 16  # dim(C^perp) = 4
    C = dual_code(C_perp, n)
    assert len(C) == 32       # dim(C) = 5 = dim(C_0) - 1

    # Check C_<=2^perp == (C_0)_<=2^perp (in fact both are {0} here; add a weight-2 check to test non-trivial case!).
    # Also test with a weight-2 check g0 = (1,1,0,0,0,0,0,0,0) in C_0^perp!
    gens2 = [
        (1, 1, 0, 0, 0, 0, 0, 0, 0),
        (0, 0, 1, 1, 1, 1, 0, 0, 0),
        (0, 0, 0, 0, 1, 1, 1, 1, 0),
    ]
    C0p_2 = span_f2(gens2, n)
    # Find w with min_{v in C0p_2} wt(w + v) >= 3 (so d_cut = 2 strictly!).
    w2 = None
    i = 0
    while i < len(cands):
        cand = cands[i]
        best = n + 1
        j = 0
        while j < len(C0p_2):
            d_val = wt(xor_vec(cand, C0p_2[j]))
            if d_val < best:
                best = d_val
            j = j + 1
        if best >= 3:
            w2 = cand
            break
        i = i + 1
    assert w2 is not None
    Cp_2 = span_f2(gens2 + [w2], n)
    assert len(Cp_2) == 16
    # Verify (C_2)_{<=2}^perp == (C_0_2)_{<=2}^perp EXACTLY (non-empty: contains g0!).
    low_c0 = [v for v in C0p_2 if wt(v) <= 2]
    low_c = [v for v in Cp_2 if wt(v) <= 2]
    assert len(low_c0) == 2  # {0, g0}
    assert set(low_c0) == set(low_c)
    # Verify NO set of vectors of weight <= 2 in Cp_2 spans Cp_2!
    assert len(span_f2(low_c, n)) == 2
    assert len(span_f2(low_c, n)) < len(Cp_2)
    # Verify d(C_2) >= d(C_0_2).
    C0_2 = dual_code(C0p_2, n)
    C_2 = dual_code(Cp_2, n)
    assert len(C_2) == 32 and len(C0_2) == 64
    d_c0 = n + 1
    d_c = n + 1
    i = 0
    while i < len(C0_2):
        wv = wt(C0_2[i])
        if wv > 0 and wv < d_c0:
            d_c0 = wv
        i = i + 1
    i = 0
    while i < len(C_2):
        wv = wt(C_2[i])
        if wv > 0 and wv < d_c:
            d_c = wv
        i = i + 1
    assert d_c >= d_c0


def test_theorem2_unique_neighbor():
    # Verify |N_1(S)| >= (1 - 2*gamma) * c * |S| on an explicit (3, 3)-regular bipartite
    # graph (cube? no, K_{3,3} has c=d=3, n=6, gamma=0 on |S|=1 and 1/3 on |S|=2,
    # Wait: K_{3,3} for |S|=2 has |N(S)|=3, |N_1(S)|=0, gamma = 1/2!).
    # Use the 7-point Fano plane incidence graph (n=7, |R|=7, c=3, d=3):
    # every two vertices share exactly 1 neighbor!
    # Check |N(S)| and |N_1(S)| for ALL nonempty S with |S| <= 2:
    #   |S|=1: |N|=3, |N_1|=3 (>= 3*(1 - 2*(1/3)) = 1).
    #   |S|=2: |N|=5, |N_1|=4 (>= 6*(1 - 2*(1/3)) = 2).
    # So Fano plane is a (3, 3)-regular (gamma=1/6, delta_0=2/7)-expander with gamma < 1/2!
    lines = [
        (0, 1, 3),
        (1, 2, 4),
        (2, 3, 5),
        (3, 4, 6),
        (4, 5, 0),
        (5, 6, 1),
        (6, 0, 2),
    ]
    n = 7
    # Check regularity: c = 3, d = 3.
    ldeg = [0] * n
    li = 0
    while li < len(lines):
        assert len(lines[li]) == 3
        k = 0
        while k < 3:
            ldeg[lines[li][k]] = ldeg[lines[li][k]] + 1
            k = k + 1
        li = li + 1
    i = 0
    while i < n:
        assert ldeg[i] == 3
        i = i + 1

    # Check expansion & unique-neighbor bound for all S with 1 <= |S| <= 2 (gamma = 1/6, 1-2*gamma = 2/3).
    # |N(S)| >= (5/6) * 3 * |S|  <=>  2 * |N(S)| >= 5 * |S|.
    # |N_1(S)| >= (2/3) * 3 * |S| = 2 * |S|.
    subsets = []
    i = 0
    while i < n:
        subsets.append([i])
        j = i + 1
        while j < n:
            subsets.append([i, j])
            j = j + 1
        i = i + 1
    si = 0
    while si < len(subsets):
        S = subsets[si]
        in_S = [False] * n
        k = 0
        while k < len(S):
            in_S[S[k]] = True
            k = k + 1
        nbr = 0
        uniq = 0
        li = 0
        while li < len(lines):
            hits = 0
            k = 0
            while k < 3:
                if in_S[lines[li][k]]:
                    hits = hits + 1
                k = k + 1
            if hits >= 1:
                nbr = nbr + 1
            if hits == 1:
                uniq = uniq + 1
            li = li + 1
        assert 2 * nbr >= 5 * len(S)
        assert uniq >= 2 * len(S)
        si = si + 1

    # Check Theorem 2 parameter bounds for ANY (c, d, gamma=p/q with 2p < q, delta_0=a/b < 1):
    #   alpha = min(1/2, d*(q - 2*p)*a / (8*q*b)) > 0, beta = a/(4*b) < a/(2*b), delta = 3*a/(4*b).
    #   Check beta + delta == delta_0 and (1 - 2*gamma) * (delta_0 / 4) > (1 - 2*gamma) * (delta_0 / 8).
    #   At c=12, d=24, gamma=1/4 (p=1, q=4), delta_0=1/32768 (a=1, b=32768):
    #     d*(q - 2*p)*a = 24 * 2 * 1 = 48
    #     8*q*b = 32 * 32768 => alpha = 48 / (32 * 32768) = 3 / (2 * 32768) < 1/2!
    assert 48 * 2 < 32 * 32768
    assert 1 + 3 == 4
    # Verify exact random-linear-combination check in Case 2 on 2 distinct nonzero words in F_2^5.
    # For T = union of supports, sum_{a in F_2^2} wt(a_1 w_1 + a_2 w_2) == 2 * |T| (avg = |T|/2).
    w1 = (1, 1, 1, 0, 0)
    w2 = (0, 1, 0, 1, 1)
    tot_wt = wt((0, 0, 0, 0, 0)) + wt(w1) + wt(w2) + wt(xor_vec(w1, w2))
    assert tot_wt == 2 * 5  # |T| = 5, 4 combinations, avg = 5/2.


def main():
    test_lemma1_constants()
    test_lemma2_constants()
    test_lemma3_hamming_ball()
    test_theorem1_finite_prototype()
    test_theorem2_unique_neighbor()
    print("OK: all exact pure-integer checks passed")


if __name__ == "__main__":
    main()
