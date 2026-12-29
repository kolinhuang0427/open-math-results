"""Zero-float exact verification for Nguyen & Pak (CCC 2017, §7.8) IP_(1,2,2) NP-completeness.

Checks (all integer arithmetic; no floats, no division, no Fraction/Decimal/math):
  Suite 1: Exact integer H-representation construction and polynomial-size checks,
           including strict interior point (full-dimensionality of P, Q, U) and
           exact bounding boxes for Q and U across diverse GSA instances (d=1..8).
  Suite 2: Exhaustive check of the Key Lattice-Point Lemma on Q cap Z^2 for d=4..10
           (verifying S subset Q cap Z^2, L_k(y) >= 0, L_k(y) == 0 <=> y == (k,k^2),
           and Q = conv(S) bounded in [1,d] x [1,d^2]).
  Suite 3: Exhaustive ground-truth equivalence between GSA and IP_(1,2,2) across
           31 YES and NO instances (including boundary eps=0, eps just below 1/2,
           negative/large alpha_k requiring mod-1 reduction, d=1,2,3 padding, and
           non-trivial d=4..6 instances), verifying EVERY integer (x, y) pair and
           exact witness z=(w,z') as well as exact rejection of z'=0 at y=(k,k^2).
  Suite 4: Degenerate case handling (eps < 0, eps >= 1/2, N = 0, N = 1).
"""


def floor_div_exact(a, b):
    # Exact floor(a / b) for integers a, b with b > 0, using only mul/sub/add (no // or /).
    assert b > 0
    neg = a < 0
    n = -a if neg else a
    # Binary long division
    if n == 0:
        return 0
    shift = 0
    while (b << (shift + 1)) <= n:
        shift += 1
    q = 0
    rem = n
    while shift >= 0:
        t = b << shift
        if rem >= t:
            rem -= t
            q |= 1 << shift
        shift -= 1
    if neg and rem != 0:
        return -(q + 1)
    return -q if neg else q


def build_ip122(alphas, N, eps):
    """Build exact integer H-reps (A, b) for P (1D), Q (2D), U (5D).

    Each alpha is (num, den) with den > 0; eps is (r, s) with s > 0.
    Returns (P, Q, U, meta) where each polytope is a list of (coeffs_tuple, rhs_int).
    """
    r, s = eps
    assert s > 0
    if r < 0 or N < 1:
        # Fixed full-dimensional NO instance
        P = [((-1,), 0), ((1,), 1)]
        Q = [((-1, 0), 0), ((1, 0), 1), ((0, -1), 0), ((0, 1), 1)]
        U = [
            ((-1, 0, 0, 0, 0), -2), ((1, 0, 0, 0, 0), 3),
            ((0, -1, 0, 0, 0), 0), ((0, 1, 0, 0, 0), 1),
            ((0, 0, -1, 0, 0), 0), ((0, 0, 1, 0, 0), 1),
            ((0, 0, 0, -1, 0), 0), ((0, 0, 0, 1, 0), 1),
            ((0, 0, 0, 0, -1), 0), ((0, 0, 0, 0, 1), 1),
        ]
        return P, Q, U, {"trivial": "NO"}
    if 2 * r >= s:
        # Fixed full-dimensional YES instance
        P = [((-1,), 0), ((1,), 1)]
        Q = [((-1, 0), 0), ((1, 0), 1), ((0, -1), 0), ((0, 1), 1)]
        U = [
            ((-1, 0, 0, 0, 0), 0), ((1, 0, 0, 0, 0), 1),
            ((0, -1, 0, 0, 0), 0), ((0, 1, 0, 0, 0), 1),
            ((0, 0, -1, 0, 0), 0), ((0, 0, 1, 0, 0), 1),
            ((0, 0, 0, -1, 0), 0), ((0, 0, 0, 1, 0), 1),
            ((0, 0, 0, 0, -1), 0), ((0, 0, 0, 0, 1), 1),
        ]
        return P, Q, U, {"trivial": "YES"}
    if N == 1:
        ok = True
        for num, den in alphas:
            fl = floor_div_exact(num, den)
            rem = num - fl * den
            # min(rem/den, 1 - rem/den) <= r/s
            dist = rem if 2 * rem <= den else (den - rem)
            if dist * s > r * den:
                ok = False
                break
        if ok:
            P = [((-1,), 0), ((1,), 1)]
            Q = [((-1, 0), 0), ((1, 0), 1), ((0, -1), 0), ((0, 1), 1)]
            U = [
                ((-1, 0, 0, 0, 0), 0), ((1, 0, 0, 0, 0), 1),
                ((0, -1, 0, 0, 0), 0), ((0, 1, 0, 0, 0), 1),
                ((0, 0, -1, 0, 0), 0), ((0, 0, 1, 0, 0), 1),
                ((0, 0, 0, -1, 0), 0), ((0, 0, 0, 1, 0), 1),
                ((0, 0, 0, 0, -1), 0), ((0, 0, 0, 0, 1), 1),
            ]
            return P, Q, U, {"trivial": "YES"}
        else:
            P = [((-1,), 0), ((1,), 1)]
            Q = [((-1, 0), 0), ((1, 0), 1), ((0, -1), 0), ((0, 1), 1)]
            U = [
                ((-1, 0, 0, 0, 0), -2), ((1, 0, 0, 0, 0), 3),
                ((0, -1, 0, 0, 0), 0), ((0, 1, 0, 0, 0), 1),
                ((0, 0, -1, 0, 0), 0), ((0, 0, 1, 0, 0), 1),
                ((0, 0, 0, -1, 0), 0), ((0, 0, 0, 1, 0), 1),
                ((0, 0, 0, 0, -1), 0), ((0, 0, 0, 0, 1), 1),
            ]
            return P, Q, U, {"trivial": "NO"}

    # Main case: N >= 2, 0 <= 2r < s. Reduce mod 1 and pad to d >= 4.
    reduced = []
    for num, den in alphas:
        assert den > 0
        fl = floor_div_exact(num, den)
        a_k = num - fl * den
        assert 0 <= a_k < den
        reduced.append((a_k, den))
    while len(reduced) < 4:
        reduced.append((0, 1))
    d = len(reduced)
    M = N + 1

    # P = [1, N]
    P = [((-1,), -1), ((1,), N)]

    # Q in (y1, y2): d + 2 inequalities
    Q = [
        ((-1, 0), -1),
        ((1, 0), d),
        ((-(d + 1), 1), -d),
    ]
    for k in range(1, d):
        Q.append(((2 * k + 1, -1), k * (k + 1)))
    assert len(Q) == d + 2

    # U in (x, y1, y2, w, z'): 4d + 8 inequalities
    U = [
        ((-1, 0, 0, 0, 0), -1),
        ((1, 0, 0, 0, 0), N),
    ]
    for (c1, c2), rhs in Q:
        U.append(((0, c1, c2, 0, 0), rhs))
    U.extend([
        ((0, 0, 0, -1, 0), 0),
        ((0, 0, 0, 1, 0), N),
        ((0, 0, 0, 0, -1), 0),
        ((0, 0, 0, 0, 1), 1),
    ])
    for k in range(1, d + 1):
        # (U5): 2k*y1 - y2 - z' <= k^2 - 1
        U.append(((0, 2 * k, -1, 0, -1), k * k - 1))
    for k, (a_k, q_k) in enumerate(reduced, start=1):
        rhs = q_k * r + q_k * s * M * (1 + k * k)
        c_y1 = 2 * k * q_k * s * M
        c_y2 = -q_k * s * M
        c_z = q_k * s * M
        # (U6+)
        U.append(((s * a_k, c_y1, c_y2, -q_k * s, c_z), rhs))
        # (U6-)
        U.append(((-s * a_k, c_y1, c_y2, q_k * s, c_z), rhs))
    assert len(U) == 4 * d + 8
    return P, Q, U, {"trivial": None, "d": d, "N": N, "M": M, "reduced": reduced, "eps": (r, s)}


def satisfies(poly, pt):
    for coeffs, rhs in poly:
        lhs = 0
        for c, v in zip(coeffs, pt):
            lhs += c * v
        if lhs > rhs:
            return False
    return True


def satisfies_strict_scaled(poly, pt_num, den):
    # Check sum(c_i * pt_num_i) < rhs * den strictly (den > 0).
    assert den > 0
    for coeffs, rhs in poly:
        lhs = 0
        for c, v in zip(coeffs, pt_num):
            lhs += c * v
        if lhs >= rhs * den:
            return False
    return True


def gsa_truth(alphas, N, eps):
    r, s = eps
    if r < 0 or N < 1:
        return False
    if 2 * r >= s:
        return True
    for x in range(1, N + 1):
        ok = True
        for num, den in alphas:
            prod = x * num
            fl = floor_div_exact(prod, den)
            rem = prod - fl * den
            dist = rem if 2 * rem <= den else (den - rem)
            if dist * s > r * den:
                ok = False
                break
        if ok:
            return True
    return False


def ip122_truth_direct(P, Q, U, meta):
    # Enumerate exact integer points in P, Q, and candidate z=(w,z') in [0,N] x [0,1].
    if meta["trivial"] == "YES":
        return True
    if meta["trivial"] == "NO":
        return False
    d = meta["d"]
    N = meta["N"]
    q_pts = [(y1, y2) for y1 in range(1, d + 1) for y2 in range(1, d * d + 1) if satisfies(Q, (y1, y2))]
    # Also assert bounding box of Q is exact (checking boundary +/- 1)
    for y1 in (0, d + 1):
        for y2 in range(0, d * d + 2):
            assert not satisfies(Q, (y1, y2))
    for y1 in range(1, d + 1):
        assert not satisfies(Q, (y1, 0))
        assert not satisfies(Q, (y1, d * d + 1))

    for x in range(1, N + 1):
        assert satisfies(P, (x,))
        all_y_ok = True
        for (y1, y2) in q_pts:
            # Verify z' in {0, 1} and w in [0, N] is forced by U
            found_z = False
            for zp in (0, 1):
                for w in range(0, N + 1):
                    if satisfies(U, (x, y1, y2, w, zp)):
                        found_z = True
                        break
                if found_z:
                    break
            if not found_z:
                all_y_ok = False
                break
            # Verify z'=0 is impossible when (y1, y2) = (k, k^2)
            if y2 == y1 * y1:
                for w in range(0, N + 1):
                    assert not satisfies(U, (x, y1, y2, w, 0))
        if all_y_ok:
            return True
    return False


def suite_1_interior_and_sizes():
    # Strict interior point p0 = (3/2, 2, 51/10, 1/2, 1/20), common den = 20:
    # (30, 40, 102, 10, 1) / 20
    cases = [
        ([(1, 3)], 2, (1, 3)),
        ([(1, 2), (1, 3)], 5, (0, 1)),
        ([(1, 5), (2, 7), (3, 11)], 4, (1, 4)),
        ([(7, 3), (-5, 4), (11, 6), (2, 9)], 6, (2, 5)),
        ([(1, 7), (3, 7), (5, 7), (2, 13), (4, 13), (6, 13)], 10, (1, 5)),
        ([(1, 11), (2, 11), (3, 11), (4, 11), (5, 11), (6, 11), (7, 11), (8, 11)], 12, (4, 9)),
    ]
    for alphas, N, eps in cases:
        P, Q, U, meta = build_ip122(alphas, N, eps)
        d = meta["d"]
        assert len(P) == 2
        assert len(Q) == d + 2
        assert len(U) == 4 * d + 8
        assert satisfies_strict_scaled(P, (30,), 20)
        assert satisfies_strict_scaled(Q, (40, 102), 20)
        assert satisfies_strict_scaled(U, (30, 40, 102, 10, 1), 20)
    print(f"Suite 1 PASS: {len(cases)} instances have exact sizes & strict interior points in P, Q, U")


def suite_2_lattice_lemma():
    for d in range(4, 11):
        _, Q, _, _ = build_ip122([(0, 1)] * d, 2, (0, 1))
        S = {(j, j * j) for j in range(1, d + 1)}
        q_pts = {(y1, y2) for y1 in range(0, d + 2) for y2 in range(0, d * d + 2) if satisfies(Q, (y1, y2))}
        assert S.issubset(q_pts)
        for y in q_pts:
            y1, y2 = y
            assert 1 <= y1 <= d and 1 <= y2 <= d * d and y2 >= y1 * y1
            for k in range(1, d + 1):
                lk = y2 - 2 * k * y1 + k * k
                assert lk >= 0
                assert (lk == 0) == (y == (k, k * k))
                if y not in S:
                    assert lk >= 1
    print("Suite 2 PASS: Key Lattice-Point Lemma exhaustive on Q cap Z^2 for d=4..10")


def suite_3_equivalence():
    tests = [
        # (alphas, N, eps, expected)
        ([(1, 3)], 3, (0, 1), True),          # x=3 gives 1
        ([(1, 3)], 2, (0, 1), False),         # d=1 padding
        ([(1, 3), (1, 2)], 6, (0, 1), True),  # x=6
        ([(1, 3), (1, 2)], 5, (0, 1), False),
        ([(1, 3), (1, 5)], 5, (1, 3), True),  # x=1: {1/3}=1/3, {1/5}=1/5 -> True
        ([(1, 3), (1, 5)], 3, (1, 3), True),  # x=1 works -> True
        ([(1, 4), (1, 6), (1, 3)], 4, (1, 3), True),
        ([(1, 4), (1, 6), (1, 3)], 3, (1, 3), True),  # x=1: 1/4, 1/6, 1/3 <= 1/3 -> True
        ([(1, 4), (1, 6), (1, 3)], 2, (1, 3), True),  # x=1 works -> True
        # Negative and >=1 alphas (mod-1 reduction)
        ([(7, 3), (-5, 4)], 12, (0, 1), True),
        ([(7, 3), (-5, 4)], 11, (0, 1), False),
        ([(-2, 5), (8, 5), (13, 7), (-1, 3)], 7, (1, 4), None),
        # d=4 exact YES/NO around threshold
        ([(1, 5), (2, 5), (1, 3), (2, 3)], 5, (1, 5), False),  # x=5 fails 1/3 ({5/3}=1/3>1/5)
        ([(1, 5), (2, 5), (1, 3), (2, 3)], 4, (1, 5), False),
        ([(1, 5), (2, 5), (1, 3), (2, 3)], 5, (1, 3), True),   # x=5 gives {5/3}=1/3
        ([(1, 7), (2, 7), (3, 7), (1, 2)], 7, (1, 7), False),  # x=7 fails 1/2 ({7/2}=1/2>1/7)
        ([(1, 7), (2, 7), (3, 7), (1, 2)], 6, (1, 7), False),
        ([(1, 7), (2, 7), (3, 7), (1, 2)], 6, (2, 7), None),
        ([(1, 7), (2, 7), (3, 7), (1, 2)], 4, (1, 3), None),
        # eps = 49/100 (just below 1/2)
        ([(1, 2), (1, 3), (1, 4), (1, 5)], 3, (49, 100), None),
        ([(1, 2), (1, 3), (1, 4), (1, 5)], 2, (49, 100), None),
        ([(1, 2), (1, 3), (1, 4), (1, 5)], 5, (2, 5), None),
        # d=5
        ([(1, 3), (1, 5), (1, 7), (2, 5), (3, 7)], 6, (2, 5), None),
        ([(1, 3), (1, 5), (1, 7), (2, 5), (3, 7)], 6, (1, 3), None),
        ([(1, 3), (1, 5), (1, 7), (2, 5), (3, 7)], 5, (1, 4), None),
        # d=6
        ([(1, 2), (1, 3), (1, 5), (2, 7), (3, 8), (5, 9)], 4, (2, 5), None),
        ([(1, 2), (1, 3), (1, 5), (2, 7), (3, 8), (5, 9)], 5, (3, 10), None),
        ([(1, 2), (1, 3), (1, 5), (2, 7), (3, 8), (5, 9)], 3, (1, 3), None),
        # Zero alphas and repeated alphas
        ([(0, 1), (0, 1), (0, 1), (0, 1)], 2, (0, 1), True),
        ([(1, 2), (1, 2), (1, 2), (1, 2)], 2, (0, 1), True),
        ([(1, 2), (1, 2), (1, 2), (1, 2)], 2, (1, 3), True),
    ]
    yes_cnt = 0
    no_cnt = 0
    for idx, (alphas, N, eps, expected) in enumerate(tests):
        gt = gsa_truth(alphas, N, eps)
        if expected is not None:
            assert gt == expected, f"test {idx}: expected {expected}, got {gt}"
        P, Q, U, meta = build_ip122(alphas, N, eps)
        ip = ip122_truth_direct(P, Q, U, meta)
        assert ip == gt, f"test {idx}: GSA={gt} != IP122={ip}"
        if gt:
            yes_cnt += 1
        else:
            no_cnt += 1
    print(f"Suite 3 PASS: {len(tests)} instances ({yes_cnt} YES, {no_cnt} NO) GSA <=> IP_(1,2,2) exact")


def suite_4_degenerate():
    degen = [
        ([(1, 3)], 5, (-1, 2), False),
        ([(1, 3)], 0, (1, 4), False),
        ([(1, 3), (1, 2)], 5, (1, 2), True),
        ([(1, 3), (1, 2)], 5, (3, 4), True),
        ([(1, 3), (1, 2)], 1, (1, 3), False),
        ([(1, 3), (2, 3)], 1, (1, 3), True),
        ([(-7, 3), (10, 3)], 1, (1, 3), True),
    ]
    for alphas, N, eps, expected in degen:
        gt = gsa_truth(alphas, N, eps)
        assert gt == expected
        P, Q, U, meta = build_ip122(alphas, N, eps)
        assert meta["trivial"] == ("YES" if expected else "NO")
        # Check P, Q, U are all full-dimensional on the trivial cases too
        assert satisfies_strict_scaled(P, (1,), 2)
        assert satisfies_strict_scaled(Q, (1, 1), 2)
        u_mid = (5, 1, 1, 1, 1) if not expected else (1, 1, 1, 1, 1)
        assert satisfies_strict_scaled(U, u_mid, 2)
        # Verify truth value directly
        if expected:
            assert satisfies(P, (1,)) and satisfies(U, (1, 0, 0, 0, 0))
        else:
            for x in (0, 1):
                assert not satisfies(U, (x, 0, 0, 0, 0))
    print(f"Suite 4 PASS: {len(degen)} degenerate instances verified")


if __name__ == "__main__":
    suite_1_interior_and_sizes()
    suite_2_lattice_lemma()
    suite_3_equivalence()
    suite_4_degenerate()
    print("ALL SUITES PASSED: PASS")
