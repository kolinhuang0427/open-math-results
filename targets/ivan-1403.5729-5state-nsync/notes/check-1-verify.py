"""Independent exact-arithmetic verifier for targets/ivan-1403.5729-5state-nsync.

Written from scratch directly from arXiv:1403.5729v3 and PROOF.md,
WITHOUT reading verify.py. Zero floating point (pure int only).
"""

import itertools


def int_val(w):
    # w is a tuple of ints in {1, 2}
    s = 0
    p = 1
    for a in w:
        assert a in (1, 2)
        s += a * p
        p *= 4
    return s


def mat_mul(A, B):
    n = len(A)
    assert len(B) == n
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n))
        for i in range(n)
    )


def eye(n):
    return tuple(tuple(1 if i == j else 0 for j in range(n)) for i in range(n))


def A_mat(u, v):
    return (
        (4 ** len(u), 0, int_val(u), 0),
        (0, 4 ** len(v), int_val(v), 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    )


def B_mat():
    return (
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (1, 0, 0, 0),
        (1, 0, 0, 1),
    )


def C_mat(u1, v1):
    return (
        (int_val(u1), 0, 0, 0),
        (int_val(v1), 0, 0, 0),
        (1, 0, 0, 0),
        (0, 0, 0, 0),
    )


def is_sync(M):
    n = len(M)
    nz_cols = set()
    for i in range(n):
        for j in range(n):
            if M[i][j] != 0:
                nz_cols.add(j)
    if len(nz_cols) != 1:
        return False
    q = next(iter(nz_cols))
    vals = {M[i][q] for i in range(n)}
    return len(vals) == 1 and next(iter(vals)) != 0


def phi(M):
    n = len(M)
    rows = [row + (0,) for row in M]
    rows.append(M[0] + (0,))
    return tuple(rows)


def all_words(max_len):
    res = [()]
    for L in range(1, max_len + 1):
        res.extend(itertools.product((1, 2), repeat=L))
    return res


def test_int_and_monoid():
    words6 = all_words(6)
    seen = {}
    for w in words6:
        val = int_val(w)
        assert val not in seen, (w, seen[val], val)
        seen[val] = w
        if w:
            assert val >= 1
        else:
            assert val == 0

    words2 = all_words(2)
    for u in words2:
        for w in words2:
            assert int_val(u + w) == int_val(u) + (4 ** len(u)) * int_val(w)

    # Monoid homomorphism A(u,v) A(w,z) == A(uw, vz)
    assert A_mat((), ()) == eye(4)
    w1 = all_words(2)
    for u in w1[:5]:
        for v in w1[:5]:
            for w in w1[:5]:
                for z in w1[:5]:
                    assert mat_mul(A_mat(u, v), A_mat(w, z)) == A_mat(u + w, v + z)

    print(f"int & monoid OK: {len(words6)} words injective, 625 matrix hom checks passed")


def test_fpcp_instances():
    B = B_mat()

    def build_gens(tiles):
        u1, v1 = tiles[0]
        return [A_mat(u, v) for u, v in tiles], B, C_mat(u1, v1)

    def check_soundness_properties(tiles, max_len=6):
        As, Bm, Cm = build_gens(tiles)
        gens = As + [Bm, Cm]
        k = len(tiles)
        # Step 1: products without C have M[0][0]>=1, M[1][1]>=1, never sync
        noC = As + [Bm]
        frontier = [eye(4)]
        for depth in range(1, 5):
            nxt = []
            for X in frontier:
                for g in noC:
                    P = mat_mul(X, g)
                    assert P[0][0] >= 1 and P[1][1] >= 1
                    assert not is_sync(P)
                    nxt.append(P)
            # Deduplicate to stay tiny
            frontier = list(set(nxt))[:200]

        # Step 3: A(u,v) C has 4th entry 0
        for u in all_words(3):
            for v in all_words(3):
                P = mat_mul(A_mat(u, v), Cm)
                assert P[3][0] == 0 and not is_sync(P)

        # Step 4 Claim: M_r = B A(w_r, z_r) ... B A(w_1, z_1) C has col1 (x_r, y_r, x_r, x_r + d_r)
        # with d_1 = 0, d_r >= 1 for r >= 2, x_r, y_r >= 1
        M1_set = []
        for idx in range(k):
            M1 = mat_mul(mat_mul(Bm, As[idx]), Cm)
            M1_set.append(M1)
        M1_set.append(mat_mul(Bm, Cm))
        for M1 in M1_set:
            x1, y1, r3, r4 = M1[0][0], M1[1][0], M1[2][0], M1[3][0]
            assert x1 >= 1 and y1 >= 1 and r3 == x1 and r4 == x1
            assert all(M1[i][j] == 0 for i in range(4) for j in (1, 2, 3))

        cur = M1_set
        for r in range(2, 5):
            nxt = []
            for M in cur[:40]:
                for idx in range(k):
                    Mr = mat_mul(mat_mul(Bm, As[idx]), M)
                    xr, yr, r3, r4 = Mr[0][0], Mr[1][0], Mr[2][0], Mr[3][0]
                    assert xr >= 1 and yr >= 1 and r3 == xr and r4 > xr
                    assert all(Mr[i][j] == 0 for i in range(4) for j in (1, 2, 3))
                    nxt.append(Mr)
                    # Prefix A(u', v') Mr cannot be sync (since r4 > xr)
                    assert not is_sync(mat_mul(As[0], Mr))
            cur = nxt

        return gens, As, Bm, Cm

    # Instance 1: YES with t=1 (u1=v1=(1,2))
    t_yes1 = [((1, 2), (1, 2)), ((1,), (2,))]
    gens, As, Bm, Cm = check_soundness_properties(t_yes1)
    P1 = mat_mul(Bm, Cm)
    assert is_sync(P1) and P1[0][0] == int_val((1, 2))
    # Also check padded Phi^d for n=5, 6, 7
    Q = P1
    for _ in range(3):
        Q = phi(Q)
        assert is_sync(Q)

    # Instance 2: YES with t=4 (last tile fixed to tile 1!)
    # tiles: 1: (1, 21), 2: (12, 1), 3: (21, 2) -> try 2, 3, 2, 1:
    # u = 12 21 12 1, v = 1 2 1 21 -> no; build explicit match:
    # tile 1: (2, 12), tile 2: (1, 2), tile 3: (12, 1)
    # seq (2, 3, 1): u = 1 12 2 = 1122, v = 2 1 12 = 2112 (no)
    # tile 1: (12, 2), tile 2: (1, 121), tile 3: (21, 1)
    # seq (2, 3, 1): u = 1 21 12, v = 121 1 2 -> exact match: 12112 == 12112!
    t_yes3 = [((1, 2), (2,)), ((1,), (1, 2, 1)), ((2, 1), (1,))]
    gens, As, Bm, Cm = check_soundness_properties(t_yes3)
    P3 = mat_mul(mat_mul(mat_mul(Bm, As[1]), As[2]), Cm)
    assert is_sync(P3) and P3[0][0] == int_val((1, 2, 1, 1, 2))
    # Check right-padding P3 * Y where Y is arbitrary (Step 2)
    for Y in [As[0], Bm, Cm, mat_mul(As[1], Bm)]:
        P3Y = mat_mul(P3, Y)
        # P3Y is sync iff Y's first row has a unique nonzero entry
        row1_nz = sum(1 for val in Y[0] if val != 0)
        assert is_sync(P3Y) == (row1_nz == 1)

    # Instance 3: NO instance with leading-zero trap (1, 2) vs (1, 1, 2) etc.
    # Also make sure NO product of length <= 6 is synchronizing by BFS!
    t_no = [((1,), (1, 2)), ((2,), (1, 1)), ((1, 2), (2, 2))]
    # Check: |v_i| > |u_i| for i=1,2, and for i=3 |u_3|=|v_3|=2 with u_3 != v_3 starting 1 vs 2;
    # wait: every tile has |u_i| <= |v_i|, and tile 1 has |u_1| < |v_1|, so |u| < |v| always -> guaranteed NO!
    gens_no, As_no, B_no, C_no = check_soundness_properties(t_no)
    # Exhaustive BFS over ALL words of length 1..6 (|gens_no|=5, sum 5^d = 19530)
    # Deduplicate matrices at each length? Even without dedup, 19530 matmuls is instant!
    layer = {eye(4)}
    total_checked = 0
    for length in range(1, 7):
        nxt = set()
        for X in layer:
            for g in gens_no:
                P = mat_mul(X, g)
                assert not is_sync(P), (length, P)
                nxt.add(P)
                total_checked += 1
        layer = nxt

    # Instance 4: Another NO instance where lengths CAN match (|u|=|v|), e.g., ((1,2),(2,1)), ((1,),(2,)), ((2,),(1,))
    # Wait: ((1,),(2,)) and ((2,),(1,)) never match at last position! Here tile 1 = ((1,2),(2,1)) ends in 2 vs 1 -> NO!
    t_no2 = [((1, 2), (2, 1)), ((1,), (2,)), ((2,), (1,))]
    gens_no2, *_ = check_soundness_properties(t_no2)
    # Verify Step 2 directly on non-sync X*C * Y: can X*C*Y be sync when X*C isn't?
    layer2 = {eye(4)}
    for length in range(1, 7):
        nxt = set()
        for X in layer2:
            for g in gens_no2:
                P = mat_mul(X, g)
                assert not is_sync(P), (length, P)
                nxt.add(P)
                total_checked += 1
        layer2 = nxt

    # Check Phi homomorphism and sync preservation explicitly for n=4->5->6
    test_mats = [As[0], As[1], As[2], Bm, Cm, P3, mat_mul(As[0], Cm)]
    for M in test_mats:
        assert is_sync(phi(M)) == is_sync(M)
        assert is_sync(phi(phi(M))) == is_sync(M)
        for N in test_mats:
            assert mat_mul(phi(M), phi(N)) == phi(mat_mul(M, N))

    print(f"FPCP & Soundness OK: YES (t=1, t=3), NO BFS (6 levels, {total_checked} products), Phi hom & sync-equiv verified")


if __name__ == "__main__":
    test_int_and_monoid()
    test_fpcp_instances()
    print("PASS")
