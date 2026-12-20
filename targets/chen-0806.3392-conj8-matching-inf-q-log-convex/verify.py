"""Exact verification for the disproof of Chen (2008) Conjecture 1.8 (arXiv:0806.3392v2).

Zero imports, zero float/complex arithmetic, zero `/` or `**` operators.
Run with: .venv/bin/python -B -W error -u targets/chen-0806.3392-conj8-matching-inf-q-log-convex/verify.py
"""


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def double_fact(m):
    res = 1
    i = m
    while i > 1:
        res *= i
        i -= 2
    return res


def poly_strip(p):
    q = list(p)
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return q


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x != 0:
            for j, y in enumerate(b):
                res[i + j] += x * y
    return poly_strip(res)


def poly_sub(a, b):
    length = len(a) if len(a) >= len(b) else len(b)
    res = [0] * length
    for i, x in enumerate(a):
        res[i] += x
    for i, x in enumerate(b):
        res[i] -= x
    return poly_strip(res)


def H_operator(seq):
    """Apply H: B_i = A_{i-1} * A_{i+1} - A_i^2 for interior indices."""
    out = []
    for i in range(1, len(seq) - 1):
        bi = poly_sub(poly_mul(seq[i - 1], seq[i + 1]), poly_mul(seq[i], seq[i]))
        out.append(bi)
    return out


def oscillating_vk(n, k):
    """Count oscillating tableaux of length 2n (empty -> empty) with lambda_1 <= k."""
    states = {(): 1}
    total_steps = 2 * n
    for step in range(total_steps):
        rem = total_steps - step - 1
        nstates = {}
        for lam, cnt in states.items():
            size = 0
            for part in lam:
                size += part
            if size + 1 <= rem:
                if (not lam and k >= 1) or (lam and lam[0] < k):
                    nlam = ((lam[0] + 1,) + lam[1:]) if lam else (1,)
                    nstates[nlam] = nstates.get(nlam, 0) + cnt
                for i in range(1, len(lam)):
                    if lam[i] < lam[i - 1]:
                        nlam = lam[:i] + (lam[i] + 1,) + lam[i + 1:]
                        nstates[nlam] = nstates.get(nlam, 0) + cnt
                if lam:
                    nlam = lam + (1,)
                    nstates[nlam] = nstates.get(nlam, 0) + cnt
            if size - 1 >= 0:
                for i in range(len(lam)):
                    if i == len(lam) - 1 or lam[i] > lam[i + 1]:
                        if lam[i] == 1:
                            nlam = lam[:i] + lam[i + 1:]
                        else:
                            nlam = lam[:i] + (lam[i] - 1,) + lam[i + 1:]
                        nstates[nlam] = nstates.get(nlam, 0) + cnt
        states = nstates
    return states.get((), 0)


def matching_poly_osc(n):
    prev = 0
    coeffs = [0] * (n + 1)
    for k in range(1, n + 1):
        cur = oscillating_vk(n, k)
        coeffs[k] = cur - prev
        prev = cur
    return coeffs


def grabiner_magyar_vk_table(max_n):
    """Exact integer scaled Grabiner-Magyar determinant: v_k(n) for 1 <= k <= n <= max_n."""
    deg = 2 * max_n
    scale = fact(deg)

    def scaled_bessel(r):
        if r < 0:
            r = -r
        s = [0] * (deg + 1)
        m = r
        while m <= deg:
            p = (m - r) // 2
            q = (m + r) // 2
            denom = fact(p) * fact(q)
            assert scale % denom == 0
            s[m] = scale // denom
            m += 2
        return s

    def ser_mul_unscaled(a, b):
        # Multiply two series, both scaled by `scale`; divide result by `scale`?
        # Track integer power of `scale` directly by keeping scale^r exact!
        res = [0] * (deg + 1)
        for i in range(deg + 1):
            ai = a[i]
            if ai != 0:
                lim = deg - i + 1
                for j in range(lim):
                    bj = b[j]
                    if bj != 0:
                        res[i + j] += ai * bj
        return res

    # Compute v_k(n) for each k=1..max_n via memoized column-bitmask Laplace expansion.
    # Product of k entries each scaled by `scale` is scaled by scale^k.
    scale_pows = [1] * (max_n + 1)
    for i in range(1, max_n + 1):
        scale_pows[i] = scale_pows[i - 1] * scale

    table = {}
    for k in range(1, max_n + 1):
        mat = []
        for i in range(1, k + 1):
            row = []
            for j in range(1, k + 1):
                a = scaled_bessel(i - j)
                b = scaled_bessel(i + j)
                row.append([a[t] - b[t] for t in range(deg + 1)])
            mat.append(row)

        memo = {}

        def det_rec(row_idx, col_mask):
            if row_idx == k:
                one = [0] * (deg + 1)
                one[0] = 1
                return one
            key = (row_idx, col_mask)
            if key in memo:
                return memo[key]
            acc = [0] * (deg + 1)
            sign = 1
            for col in range(k):
                if (col_mask >> col) & 1:
                    continue
                sub = det_rec(row_idx + 1, col_mask | (1 << col))
                term = ser_mul_unscaled(mat[row_idx][col], sub)
                if sign == 1:
                    for t in range(deg + 1):
                        acc[t] += term[t]
                else:
                    for t in range(deg + 1):
                        acc[t] -= term[t]
                sign = -sign
            memo[key] = acc
            return acc

        det = det_rec(0, 0)
        denom = scale_pows[k]
        for n in range(k, max_n + 1):
            num = det[2 * n] * fact(2 * n)
            assert num % denom == 0
            table[(n, k)] = num // denom
    return table


def crossing_number_edges(edges):
    """Maximum k such that k edges pairwise cross: a_1 < ... < a_k < b_1 < ... < b_k."""
    m = len(edges)
    # Fix the first edge (a0, b0) in the crossing (edges are sorted by left endpoint a).
    # Remaining edges must satisfy a0 < a < b0 < b, with strictly increasing right endpoints b.
    best = 0
    for s in range(m):
        a0, b0 = edges[s]
        cands = []
        for i in range(s + 1, m):
            ai, bi = edges[i]
            if ai < b0 and bi > b0:
                cands.append(bi)
        c = len(cands)
        dp = [1] * c
        sub_best = 0
        for i in range(c):
            bi = cands[i]
            for j in range(i):
                if cands[j] < bi and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
            if dp[i] > sub_best:
                sub_best = dp[i]
        if 1 + sub_best > best:
            best = 1 + sub_best
    return best


def matching_poly_bruteforce(n):
    coeffs = [0] * (n + 1)
    size = 2 * n
    used = [False] * size
    edges = []

    def rec(first_free):
        while first_free < size and used[first_free]:
            first_free += 1
        if first_free == size:
            coeffs[crossing_number_edges(edges)] += 1
            return
        used[first_free] = True
        for partner in range(first_free + 1, size):
            if not used[partner]:
                used[partner] = True
                edges.append((first_free, partner))
                rec(first_free + 1)
                edges.pop()
                used[partner] = False
        used[first_free] = False

    rec(0)
    return coeffs


PAPER_M = {
    1: [0, 1],
    2: [0, 2, 1],
    3: [0, 5, 9, 1],
    4: [0, 14, 70, 20, 1],
    5: [0, 42, 552, 315, 35, 1],
    6: [0, 132, 4587, 4730, 891, 54, 1],
    7: [0, 429, 40469, 71500, 20657, 2002, 77, 1],
    8: [0, 1430, 377806, 1110174, 468650, 64960, 3900, 104, 1],
}


def suite_1_verify_M():
    gm = grabiner_magyar_vk_table(8)
    for n in range(1, 9):
        m_osc = matching_poly_osc(n)
        assert m_osc == PAPER_M[n], (n, m_osc, PAPER_M[n])
        # Cross-check against Grabiner-Magyar determinant table
        prev = 0
        m_gm = [0] * (n + 1)
        for k in range(1, n + 1):
            cur = gm[(n, k)]
            m_gm[k] = cur - prev
            prev = cur
        assert m_gm == PAPER_M[n], (n, m_gm, PAPER_M[n])
        total = 0
        for c in m_osc:
            total += c
        assert total == double_fact(2 * n - 1)
        if n <= 6:
            m_bf = matching_poly_bruteforce(n)
            assert m_bf == PAPER_M[n], (n, m_bf, PAPER_M[n])
    print("Suite 1 PASS: M_2..M_16 match Grabiner-Magyar, oscillating tableaux & paper; M_2..M_12 match brute force.")


def suite_2_verify_H3_disproof():
    seq = [PAPER_M[n] for n in range(1, 9)]  # indices 0..7 represent n=1..8
    h1 = H_operator(seq)  # indices 0..5 represent n=2..7
    h2 = H_operator(h1)   # indices 0..3 represent n=3..6
    h3 = H_operator(h2)   # indices 0..1 represent n=4..5

    expected_u = {3: 19, 4: 95, 5: 186, 6: 314, 7: 474}
    for n in range(3, 8):
        bn = h1[n - 2]
        assert len(bn) - 1 == 2 * n - 1, (n, len(bn) - 1)
        assert bn[2 * n - 1] == 4, (n, bn[2 * n - 1])
        assert bn[2 * n - 2] == expected_u[n], (n, bn[2 * n - 2])

    expected_c_lead = {4: (13, 60), 5: (17, 148), 6: (21, 128)}
    for n in range(4, 7):
        cn = h2[n - 3]
        deg, lead = expected_c_lead[n]
        assert len(cn) - 1 == deg, (n, len(cn) - 1, deg)
        assert cn[deg] == lead, (n, cn[deg], lead)

    d5 = h3[1]
    assert len(d5) - 1 == 34
    expected_negs = [
        (26, -2905300995989576),
        (27, -591200499735596),
        (28, -63723354472882),
        (29, -4551401444754),
        (30, -225446564618),
        (31, -7701372776),
        (32, -173770524),
        (33, -2337200),
        (34, -14224),
    ]
    actual_negs = [(deg, coeff) for deg, coeff in enumerate(d5) if coeff < 0]
    assert actual_negs == expected_negs, (actual_negs, expected_negs)
    assert d5[25] == 6372770058715566

    # Invariance check 1: prepend M_0(x) = [1]
    seq0 = [[1]] + seq
    h3_0 = H_operator(H_operator(H_operator(seq0)))
    assert h3_0[2] == d5

    # Invariance check 2: divide each M_{2n}(x) by x
    seq_shift = [p[1:] for p in seq]
    h3_shift = H_operator(H_operator(H_operator(seq_shift)))
    d5_shift = h3_shift[1]
    assert d5_shift == d5[8:]
    assert d5_shift[26] == -14224

    print("Suite 2 PASS: D_5 = H^3(M)_5 has deg 34, lead coeff -14224, 9 negative coeffs; M_0/shift invariant.")


def suite_3_verify_closed_form_derivation():
    a = {n: PAPER_M[n][n - 1] for n in range(2, 9)}
    b = {n: PAPER_M[n][n - 2] for n in range(2, 9)}
    for n in range(2, 9):
        assert PAPER_M[n][n] == 1
        assert a[n] == n * (2 * n - 3)

    u = {}
    for n in range(3, 8):
        assert a[n - 1] + a[n + 1] - 2 * a[n] == 4
        d2b = b[n - 1] - 2 * b[n] + b[n + 1]
        adiff = a[n - 1] * a[n + 1] - a[n] * a[n]
        u[n] = d2b + adiff
    assert u == {3: 19, 4: 95, 5: 186, 6: 314, 7: 474}

    c_lead = {n: 4 * (u[n - 1] - 2 * u[n] + u[n + 1]) for n in range(4, 7)}
    assert c_lead == {4: 60, 5: 148, 6: 128}
    assert c_lead[4] * c_lead[6] - c_lead[5] * c_lead[5] == -14224

    # Verify M_18 matches oscillating tableaux; note unrelated paper typo in M_20 (L333: 250367036 vs 250367636).
    m9_paper = [0, 4862, 3707054, 17850170, 10717004, 2005830, 167484, 6885, 135, 1]
    assert matching_poly_osc(9) == m9_paper
    m10_true = matching_poly_osc(10)
    m10_expected = [0, 16796, 37958960, 298110266, 250367636, 61205916, 6681255, 376770, 11305, 170, 1]
    assert m10_true == m10_expected
    total_10 = 0
    for c in m10_true:
        total_10 += c
    assert total_10 == double_fact(19)
    ext = [PAPER_M[n] for n in range(1, 9)] + [m9_paper, m10_true]
    h3_ext = H_operator(H_operator(H_operator(ext)))
    assert len(h3_ext) == 4  # n = 4, 5, 6, 7
    assert all(c >= 0 for c in h3_ext[0]) and h3_ext[0][-1] == 592 and len(h3_ext[0]) - 1 == 27
    assert any(c < 0 for c in h3_ext[1]) and h3_ext[1][-1] == -14224 and len(h3_ext[1]) - 1 == 34
    assert all(c >= 0 for c in h3_ext[2]) and h3_ext[2][-1] == 2560 and len(h3_ext[2]) - 1 == 42
    assert all(c >= 0 for c in h3_ext[3]) and h3_ext[3][-1] == 168960 and len(h3_ext[3]) - 1 == 49

    print("Suite 3 PASS: Top-3 derivation & D_4, D_6, D_7 nonnegativity verified.")


if __name__ == "__main__":
    suite_1_verify_M()
    suite_2_verify_H3_disproof()
    suite_3_verify_closed_form_derivation()
    print("ALL 3 SUITES PASSED")
