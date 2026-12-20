"""Exact verification for the disproof of Chen (2008) Conjecture 1.4 (arXiv:0806.3392v2).

Zero imports, zero float/complex arithmetic, zero `/` or `**` operators.
Run with: .venv/bin/python -B -W error -u targets/chen-0806.3392-con4-lis-inf-q-log-convex/verify.py
"""


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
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


def partitions(n, max_part):
    if n == 0:
        return [()]
    res = []
    top = n if n < max_part else max_part
    for first in range(top, 0, -1):
        for rest in partitions(n - first, first):
            res.append((first,) + rest)
    return res


def hook_f_lambda(lam):
    n = 0
    for part in lam:
        n += part
    width = lam[0]
    cols = []
    for j in range(width):
        cnt = 0
        for row in lam:
            if row > j:
                cnt += 1
        cols.append(cnt)
    prod = 1
    for i, row in enumerate(lam):
        for j in range(row):
            hook = (row - j) + (cols[j] - i) - 1
            prod *= hook
    num = fact(n)
    assert num % prod == 0
    return num // prod


def lis_poly_hook(n):
    coeffs = [0] * (n + 1)
    for lam in partitions(n, n):
        f = hook_f_lambda(lam)
        coeffs[lam[0]] += f * f
    return coeffs


def lis_length(perm):
    n = len(perm)
    dp = [1] * n
    best = 0
    for i in range(n):
        pi = perm[i]
        for j in range(i):
            if perm[j] < pi and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
        if dp[i] > best:
            best = dp[i]
    return best


def lis_poly_bruteforce(n):
    coeffs = [0] * (n + 1)
    perm = []
    used = [False] * n

    def rec(depth):
        if depth == n:
            coeffs[lis_length(perm)] += 1
            return
        for x in range(n):
            if not used[x]:
                used[x] = True
                perm.append(x)
                rec(depth + 1)
                perm.pop()
                used[x] = False

    rec(0)
    return coeffs


PAPER_P = {
    1: [0, 1],
    2: [0, 1, 1],
    3: [0, 1, 4, 1],
    4: [0, 1, 13, 9, 1],
    5: [0, 1, 41, 61, 16, 1],
    6: [0, 1, 131, 381, 181, 25, 1],
    7: [0, 1, 428, 2332, 1821, 421, 36, 1],
    8: [0, 1, 1429, 14337, 17557, 6105, 841, 49, 1],
}


def suite_1_verify_P():
    # Cross-check hook-length formula vs paper table (n=1..8) and brute force (n=1..7).
    for n in range(1, 9):
        p_hook = lis_poly_hook(n)
        assert p_hook == PAPER_P[n], (n, p_hook, PAPER_P[n])
        total = 0
        for c in p_hook:
            total += c
        assert total == fact(n)
        if n <= 7:
            p_bf = lis_poly_bruteforce(n)
            assert p_bf == p_hook, (n, p_bf, p_hook)
    print("Suite 1 PASS: P_1..P_8 match hook-length & paper table; P_1..P_7 match brute-force S_n.")


def suite_2_verify_H3_disproof():
    seq = [PAPER_P[n] for n in range(1, 9)]  # indices 0..7 represent n=1..8
    h1 = H_operator(seq)  # indices 0..5 represent n=2..7
    h2 = H_operator(h1)   # indices 0..3 represent n=3..6
    h3 = H_operator(h2)   # indices 0..1 represent n=4..5

    # Check exact leading terms of B_3..B_7 (h1[1..5])
    expected_u = {3: 4, 4: 19, 5: 41, 6: 71, 7: 109}
    for n in range(3, 8):
        bn = h1[n - 2]
        assert len(bn) - 1 == 2 * n - 1, (n, len(bn) - 1)
        assert bn[2 * n - 1] == 2, (n, bn[2 * n - 1])
        assert bn[2 * n - 2] == expected_u[n], (n, bn[2 * n - 2])

    # Check exact leading terms of C_4..C_6 (h2[1..3])
    expected_c_lead = {4: (13, 14), 5: (17, 16), 6: (21, 16)}
    for n in range(4, 7):
        cn = h2[n - 3]
        deg, lead = expected_c_lead[n]
        assert len(cn) - 1 == deg, (n, len(cn) - 1, deg)
        assert cn[deg] == lead, (n, cn[deg], lead)

    # Check D_5 = H^3(P)_5 (h3[1])
    d5 = h3[1]
    assert len(d5) - 1 == 34
    expected_negs = [
        (27, -2761419280),
        (28, -1085759197),
        (29, -177129586),
        (30, -17588136),
        (31, -1166764),
        (32, -54676),
        (33, -1800),
        (34, -32),
    ]
    actual_negs = [(deg, coeff) for deg, coeff in enumerate(d5) if coeff < 0]
    assert actual_negs == expected_negs, (actual_negs, expected_negs)
    assert d5[26] == 13282714407

    # Invariance check 1: prepend P_0(x) = [1]
    seq0 = [[1]] + seq
    h3_0 = H_operator(H_operator(H_operator(seq0)))
    assert h3_0[2] == d5

    # Invariance check 2: divide each P_n(x) by x
    seq_shift = [p[1:] for p in seq]
    h3_shift = H_operator(H_operator(H_operator(seq_shift)))
    d5_shift = h3_shift[1]
    assert d5_shift == d5[8:]
    assert d5_shift[26] == -32

    print("Suite 2 PASS: D_5 = H^3(P)_5 has deg 34, lead coeff -32, 8 negative coeffs; P_0/shift invariant.")


def suite_3_verify_closed_forms_and_remarks():
    # Closed forms for a_n, b_n, u_n, C_n lead, and D_5 lead
    a = {}
    b = {}
    for n in range(2, 9):
        a[n] = (n - 1) * (n - 1)
        if n == 2:
            b[n] = 0
        elif n == 3:
            b[n] = 1
        else:
            f1 = (n * (n - 3)) // 2
            f2 = ((n - 1) * (n - 2)) // 2
            assert (n * (n - 3)) % 2 == 0
            assert ((n - 1) * (n - 2)) % 2 == 0
            b[n] = f1 * f1 + f2 * f2
        assert PAPER_P[n][n] == 1
        assert PAPER_P[n][n - 1] == a[n]
        assert PAPER_P[n][n - 2] == b[n]

    u = {}
    for n in range(3, 8):
        d2b = b[n - 1] - 2 * b[n] + b[n + 1]
        adiff = a[n - 1] * a[n + 1] - a[n] * a[n]
        assert adiff == -2 * (n - 1) * (n - 1) + 1
        u[n] = d2b + adiff
        if n >= 5:
            assert u[n] == 4 * n * n - 14 * n + 11

    c_lead = {}
    for n in range(4, 7):
        c_lead[n] = 2 * (u[n - 1] - 2 * u[n] + u[n + 1])
    assert c_lead == {4: 14, 5: 16, 6: 16}
    assert c_lead[4] * c_lead[6] - c_lead[5] * c_lead[5] == -32

    # Check quartic identity q(n) = ((n^2 - 3n + 1)^2 + 1) // 2
    for n in range(2, 9):
        val = (n * n - 3 * n + 1) * (n * n - 3 * n + 1) + 1
        assert val % 2 == 0
        qn = val // 2
        if n == 2:
            assert qn == 1 and b[2] == 0
        else:
            assert qn == b[n]

    # Ancillary remark: B_6 = H^1(P)_6 fails coefficientwise log-concavity at x^4
    b6 = poly_sub(poly_mul(PAPER_P[5], PAPER_P[7]), poly_mul(PAPER_P[6], PAPER_P[6]))
    assert b6[3] == 207 and b6[4] == 2018 and b6[5] == 23373
    assert b6[4] * b6[4] - b6[3] * b6[5] == -765887

    print("Suite 3 PASS: Closed-form top-3 derivation & B_6 log-concavity remark verified.")


if __name__ == "__main__":
    suite_1_verify_P()
    suite_2_verify_H3_disproof()
    suite_3_verify_closed_forms_and_remarks()
    print("ALL 3 SUITES PASSED")
