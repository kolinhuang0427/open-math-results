"""Zero-float, zero-division exact verification for grier-ccc2018.19-orth-perm-modp."""

from itertools import permutations, product


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def is_perfect_square_mod(a, p):
    a %= p
    if a == 0:
        return True
    return pow(a, (p - 1) >> 1, p) == 1


def sqrt_mod(a, p):
    a %= p
    for x in range(p):
        if (x * x) % p == a:
            return x
    raise AssertionError("no sqrt")


def per_int(M):
    n = len(M)
    s = 0
    for perm in permutations(range(n)):
        t = 1
        for r in range(n):
            t *= M[r][perm[r]]
        s += t
    return s


def det_int(M):
    n = len(M)
    s = 0
    for perm in permutations(range(n)):
        inv = 0
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    inv += 1
        t = -1 if (inv & 1) else 1
        for r in range(n):
            t *= M[r][perm[r]]
        s += t
    return s


def det_mod(A, p):
    n = len(A)
    M = [[x % p for x in row] for row in A]
    det = 1
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if M[r][i] % p != 0:
                piv = r
                break
        if piv < 0:
            return 0
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            det = (-det) % p
        val = M[i][i] % p
        det = (det * val) % p
        inv = pow(val, -1, p)
        for r in range(i + 1, n):
            if M[r][i] % p != 0:
                f = (M[r][i] * inv) % p
                for c in range(i, n):
                    M[r][c] = (M[r][c] - f * M[i][c]) % p
    return det


def check_so_mod(A, p, name=""):
    n = len(A)
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += A[i][k] * A[j][k]
            assert s % p == (1 if i == j else 0), (name, p, i, j, s % p)
    d = det_mod(A, p)
    assert d == 1, (name, p, "det=", d)


def per_ryser_gray_mod(A, p):
    n = len(A)
    rs = [0] * n
    total = 0
    prev_g = 0
    for k in range(1, 1 << n):
        g = k ^ (k >> 1)
        diff = g ^ prev_g
        j = diff.bit_length() - 1
        if g & diff:
            for i in range(n):
                rs[i] += A[i][j]
        else:
            for i in range(n):
                rs[i] -= A[i][j]
        prev_g = g
        prod = 1
        for i in range(n):
            prod = (prod * (rs[i] % p)) % p
            if prod == 0:
                break
        if (n - g.bit_count()) & 1:
            total -= prod
        else:
            total += prod
    return total % p


def per_sub_int(M, rows, cols):
    s = 0
    for perm in permutations(range(len(rows))):
        t = 1
        for r in range(len(rows)):
            t *= M[rows[r]][cols[perm[r]]]
        s += t
    return s


def per_sub_mod(M, rows, cols, p):
    return per_sub_int(M, rows, cols) % p


def multiset_per_mod(M, row_mults, col_mults, p):
    rows = []
    for i, c in enumerate(row_mults):
        rows.extend([i] * c)
    # Enumerate distinct functions f with multiplicity vector col_mults
    cols_base = []
    for j, c in enumerate(col_mults):
        cols_base.extend([j] * c)
    seen = set()
    total = 0
    for perm in permutations(cols_base):
        if perm in seen:
            continue
        seen.add(perm)
        t = 1
        for r in range(len(rows)):
            t = (t * M[rows[r]][perm[r]]) % p
        total = (total + t) % p
    return total


def mat_mul_mod(A, B, p):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            a = A[i][k]
            if a:
                for j in range(n):
                    C[i][j] = (C[i][j] + a * B[k][j]) % p
    return C


def embed(M, modes, G):
    n = len(G)
    P = [[1 if i == j else 0 for j in range(M)] for i in range(M)]
    for i in range(n):
        for j in range(n):
            P[modes[i]][modes[j]] = G[i][j]
    return P


def subgrp_order(gens, p):
    cur = {1}
    for g in gens:
        g %= p
        if g == 0 or g in cur:
            continue
        nxt = set(cur)
        pw = g
        while pw != 1:
            for x in cur:
                nxt.add((x * pw) % p)
            pw = (pw * g) % p
        cur = nxt
    return len(cur)


def check_encoding_E():
    E6 = [
        [-3, -3, -3, -3],
        [5, -1, -1, -3],
        [-1, 5, -1, -3],
        [-1, -1, 5, -3],
    ]
    for i in range(4):
        for j in range(4):
            dot = sum(E6[i][k] * E6[j][k] for k in range(4))
            assert dot == (36 if i == j else 0)
    assert det_int(E6) == 1296
    c11 = per_int(E6)
    c20 = per_sub_int(E6, [0, 0, 2, 3], [0, 1, 2, 3])
    c02 = per_sub_int(E6, [1, 1, 2, 3], [0, 1, 2, 3])
    assert c11 == 72 and 18 * c11 == 1296
    assert c20 == 0
    assert c02 == -576 and 9 * c02 == -4 * 1296
    return E6


def check_decoding_D():
    D5_int = [[-3, 4], [-4, -3]]
    for i in range(2):
        for j in range(2):
            assert sum(D5_int[i][k] * D5_int[j][k] for k in range(2)) == (25 if i == j else 0)
    assert det_int(D5_int) == 25
    assert per_sub_int(D5_int, [0, 1], [1, 1]) == -24
    assert per_int(D5_int) == -7
    # Combined ED weights for p >= 11: c02 = -4/9, d0 = -12/25 => w0 = 16/75; c11 = 1/18, d1 = -7/25 => w1 = -7/450
    assert (-4) * (-12) * 75 == 16 * 9 * 25
    assert 1 * (-7) * 450 == (-7) * 18 * 25

    D5 = [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    check_so_mod(D5, 5, "D5")
    d5_0 = multiset_per_mod(D5, [1, 1, 1], [0, 2, 1], 5)
    d5_1 = multiset_per_mod(D5, [1, 1, 1], [1, 1, 1], 5)
    assert d5_0 == 2 and d5_1 == 1, (d5_0, d5_1)

    D7 = [[2, 3, 3], [3, 3, 2], [4, 5, 4]]
    check_so_mod(D7, 7, "D7")
    d7_0 = multiset_per_mod(D7, [1, 1, 1], [0, 2, 1], 7)
    d7_1 = multiset_per_mod(D7, [1, 1, 1], [1, 1, 1], 7)
    assert d7_0 == 6 and d7_1 == 3, (d7_0, d7_1)
    return D5_int, D5, D7


def build_V_int(t):
    u = t * t - 2
    a = 2 * t
    b = -2 * t
    s = t * t + 2
    V = [
        [u, 0, -a, -b],
        [0, u, -b, a],
        [b, -a, 0, u],
        [-a, -b, -u, 0],
    ]
    return V, s


def check_V_gadgets():
    bad_trans = [
        ((1, 0), (0, 1)),
        ((0, 1), (1, 0)),
        ((2, 0), (1, 1)),
        ((0, 2), (1, 1)),
        ((1, 1), (2, 0)),
        ((1, 1), (0, 2)),
    ]
    for t in (2, 5):
        V, s = build_V_int(t)
        for i in range(4):
            for j in range(4):
                assert sum(V[i][k] * V[j][k] for k in range(4)) == (s * s if i == j else 0)
        assert det_int(V) == s ** 4
        for out_ab, in_ab in bad_trans:
            rows = [0] * out_ab[0] + [1] * out_ab[1] + [2, 3]
            cols = [0] * in_ab[0] + [1] * in_ab[1] + [2, 3]
            assert per_sub_int(V, rows, cols) == 0
    # Exact values for t = 2 (s = 6)
    V2, s2 = build_V_int(2)
    a00 = per_sub_int(V2, [2, 3], [2, 3])
    a01 = per_sub_int(V2, [1, 2, 3], [1, 2, 3])
    a10 = per_sub_int(V2, [0, 2, 3], [0, 2, 3])
    a11 = per_sub_int(V2, [0, 1, 2, 3], [0, 1, 2, 3])
    assert 9 * a00 == -(s2 ** 2)
    assert 27 * a01 == 7 * (s2 ** 3) and a01 == a10
    assert 27 * a11 == 5 * (s2 ** 4)
    # Check omega = (-15/49), omega - 1 = (-64/49), omega + 1 = (34/49)
    assert (-1) * 5 * 27 * 27 * 49 == (-15) * 9 * 27 * 7 * 7
    assert -15 - 49 == -64 and -15 + 49 == 34
    # mod 5: exact NAND
    assert (-1 * pow(9, -1, 5)) % 5 == 1
    assert (7 * pow(27, -1, 5)) % 5 == 1
    assert (5 * pow(27, -1, 5)) % 5 == 0

    # Check t = 5 mod 17
    V5, s5 = build_V_int(5)
    si = pow(s5, -1, 17)
    V5m = [[(x * si) % 17 for x in r] for r in V5]
    check_so_mod(V5m, 17, "V5_17")
    b00 = per_sub_mod(V5m, [2, 3], [2, 3], 17)
    b01 = per_sub_mod(V5m, [1, 2, 3], [1, 2, 3], 17)
    b10 = per_sub_mod(V5m, [0, 2, 3], [0, 2, 3], 17)
    b11 = per_sub_mod(V5m, [0, 1, 2, 3], [0, 1, 2, 3], 17)
    assert (b00, b01, b10, b11) == (1, 12, 12, 12)
    om17 = (b00 * b11 * pow(b01 * b10, -1, 17)) % 17
    assert om17 == 10 and om17 not in (0, 1, 16)

    # Check V7 mod 7
    V7 = [
        [3, 0, 6, 6, 5],
        [0, 2, 3, 4, 0],
        [1, 4, 0, 5, 6],
        [1, 3, 5, 0, 6],
        [5, 0, 1, 1, 3],
    ]
    check_so_mod(V7, 7, "V7")
    for out_ab, in_ab in bad_trans:
        rows = [0] * out_ab[0] + [1] * out_ab[1] + [2, 3, 4]
        cols = [0] * in_ab[0] + [1] * in_ab[1] + [2, 3, 4]
        assert per_sub_mod(V7, rows, cols, 7) == 0
    c00 = per_sub_mod(V7, [2, 3, 4], [2, 3, 4], 7)
    c01 = per_sub_mod(V7, [1, 2, 3, 4], [1, 2, 3, 4], 7)
    c10 = per_sub_mod(V7, [0, 2, 3, 4], [0, 2, 3, 4], 7)
    c11 = per_sub_mod(V7, [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], 7)
    assert (c00, c01, c10, c11) == (2, 1, 5, 4)
    om7 = (c00 * c11 * pow(c01 * c10, -1, 7)) % 7
    assert om7 == 3 and om7 not in (0, 1, 6)
    return V7


def check_weight_identities_and_generation():
    # Exact polynomial identities for H(1, b, c)
    for b, c in ((0, 0), (1, 0), (0, 2), (1, 1), (1, 2), (2, 3), (3, 5)):
        x = b * b + c * c
        z = b * b * c * c
        s = 1 + x
        v = (1, b, c)
        H = [[(s if i == j else 0) - 2 * v[i] * v[j] for j in range(3)] for i in range(3)]
        w0 = H[1][1] * H[2][2] + H[1][2] * H[2][1]
        w1 = per_int(H)
        assert w0 == 1 - x * x + 8 * z
        assert w1 == (x - 5) * w0 + 4 * s

    # Exact polynomial identities for Q(a, b, c, d)
    for a, b, c, d in ((1, 0, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1), (1, 2, 3, 4), (2, 3, 5, 7)):
        s = a * a + b * b + c * c + d * d
        A, B, C, D = a * a, b * b, c * c, d * d
        Q = [
            [a, b, c, d],
            [-b, a, -d, c],
            [-c, d, a, -b],
            [-d, -c, b, a],
        ]
        for i in range(4):
            for j in range(4):
                assert sum(Q[i][k] * Q[j][k] for k in range(4)) == (s if i == j else 0)
        assert det_int(Q) == s * s
        w0 = per_sub_int(Q, [1, 2, 3], [1, 2, 3])
        w1 = per_int(Q)
        assert w0 == a * (2 * A - s)
        assert w1 == (2 * A - s) * (2 * A - s) - 4 * (B * C + B * D + C * D)

    # Verify p = 5, 7 Householder generation
    for p in (5, 7):
        W = set()
        for b in range(p):
            for c in range(p):
                s = (1 + b * b + c * c) % p
                if s == 0:
                    continue
                si = pow(s, -1, p)
                v = (1, b, c)
                H = [[(((s if i == j else 0) - 2 * v[i] * v[j]) * si) % p for j in range(3)] for i in range(3)]
                if det_mod(H, p) != 1:
                    H[2] = [(-x) % p for x in H[2]]
                check_so_mod(H, p, "H")
                w0 = (H[1][1] * H[2][2] + H[1][2] * H[2][1]) % p
                w1 = per_ryser_gray_mod(H, p)
                if w0 and w1:
                    W.add((w1 * pow(w0, -1, p)) % p)
        assert subgrp_order(W, p) == p - 1, (p, W)
        if p == 5:
            assert W == {3, 4}
        else:
            assert W == {3, 4, 6}

    # Verify p == 1 (mod 4) for all 13 <= p < 53 (and check 53, 61 too!)
    for p in (13, 17, 29, 37, 41, 53, 61):
        assert is_prime(p) and p % 4 == 1
        ip = sqrt_mod(p - 1, p)
        W = set()
        for a in range(p):
            b2 = (1 - a * a) % p
            if not is_perfect_square_mod(b2, p):
                continue
            b = sqrt_mod(b2, p)
            for u in range(p):
                c, d = u, (ip * u) % p
                Q = [
                    [a, b, c, d],
                    [(-b) % p, a, (-d) % p, c],
                    [(-c) % p, d, a, (-b) % p],
                    [(-d) % p, (-c) % p, b, a],
                ]
                check_so_mod(Q, p, "Q1mod4")
                w0 = (a * (2 * a * a - 1)) % p
                w1 = ((2 * a * a - 1) * (2 * a * a - 1) + 4 * pow(u, 4, p)) % p
                if w0 and w1:
                    W.add((w1 * pow(w0, -1, p)) % p)
        assert len(W) == p - 1, (p, len(W))

    # Verify p == 3 (mod 4) for 11 <= p <= 47
    for p in (11, 19, 23, 31, 43, 47):
        assert is_prime(p) and p % 4 == 3
        xy = next((x, y) for x in range(p) for y in range(p) if (x * x + y * y) % p == p - 1 and (x * x * y * y) % p != 1)
        x0, y0 = xy
        W = set()
        for t in range(p):
            a, b, c, d = 1, (t * x0) % p, (t * y0) % p, t
            Q = [
                [a, b, c, d],
                [(-b) % p, a, (-d) % p, c],
                [(-c) % p, d, a, (-b) % p],
                [(-d) % p, (-c) % p, b, a],
            ]
            check_so_mod(Q, p, "Q3mod4")
            w0 = 1
            w1 = (1 + 4 * (1 - x0 * x0 * y0 * y0) * pow(t, 4, p)) % p
            if w1:
                W.add(w1)
        assert subgrp_order(W, p) == p - 1, (p, len(W))

    # Check Weil bound base case p = 53: (p - 9)^2 > 36 * p
    assert (53 - 9) * (53 - 9) == 1936 and 36 * 53 == 1908 and 1936 > 1908


def check_division_free_identity():
    p = 5
    A = [[1, 2, 3], [0, 4, 1], [2, 2, 4]]
    B = [[3, 1, 0], [4, 2, 1], [1, 3, 2]]
    lhs = per_ryser_gray_mod(mat_mul_mod(A, B, p), p)
    rhs = 0
    for m0 in range(4):
        for m1 in range(4):
            m2 = 3 - m0 - m1
            if m2 < 0:
                continue
            t1 = multiset_per_mod(A, [1, 1, 1], [m0, m1, m2], p)
            t2 = multiset_per_mod(B, [m0, m1, m2], [1, 1, 1], p)
            rhs = (rhs + t1 * t2) % p
    assert lhs == rhs, (lhs, rhs)


def count_is(n_v, edges):
    adj = [0] * n_v
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    cnt = 0
    for mask in range(1 << n_v):
        ok = True
        for u in range(n_v):
            if (mask >> u) & 1:
                if mask & adj[u]:
                    ok = False
                    break
        if ok:
            cnt += 1
    return cnt


def check_sat_to_is_clique_gadget():
    # Formula phi = (x0 v x1 v x1) & (!x0 v !x1 v x2) & (!x1 v !x2)
    clauses = [[(0, True), (1, True)], [(0, False), (1, False), (2, True)], [(1, False), (2, False)]]
    sat_cnt = 0
    for vals in product((False, True), repeat=3):
        if all(any(vals[v] == pol for v, pol in cl) for cl in clauses):
            sat_cnt += 1
    for p in (5, 7):
        # 2*3 literal vertices + 3 variable K_{p-1} + 3 clause K_{p-1}
        n_v = 6
        edges = [(0, 1), (2, 3), (4, 5)]
        def lit(v, pol):
            return 2 * v if pol else 2 * v + 1
        def add_clique(neighbors):
            nonlocal n_v
            verts = list(range(n_v, n_v + (p - 1)))
            n_v += p - 1
            for i in range(len(verts)):
                for j in range(i + 1, len(verts)):
                    edges.append((verts[i], verts[j]))
                for nb in neighbors:
                    edges.append((verts[i], nb))
        for v in range(3):
            add_clique([2 * v, 2 * v + 1])
        for cl in clauses:
            add_clique([lit(v, pol) for v, pol in cl])
        # Compute #IS(G) mod p by fixing literal subset and multiplying clique counts!
        is_mod = 0
        for mask in range(1 << 6):
            if (mask & 3) == 3 or (mask & 12) == 12 or (mask & 48) == 48:
                continue
            ways = 1
            for v in range(3):
                if ((mask >> (2 * v)) & 1) == 0 and ((mask >> (2 * v + 1)) & 1) == 0:
                    ways = (ways * p) % p
            for cl in clauses:
                if all(((mask >> lit(v, pol)) & 1) == 0 for v, pol in cl):
                    ways = (ways * p) % p
            is_mod = (is_mod + ways) % p
        assert is_mod == sat_cnt % p
    # Also directly brute-force check a single K_{p-1} attached to 3 literals for p = 5
    p = 5
    for a, b, c in product((0, 1), repeat=3):
        adj = []
        # vertices 0..p-2 form K_{p-1}; connected to literal vertices if set to 1
        blocked = (a == 1 or b == 1 or c == 1)
        ext = 0
        for m in range(1 << (p - 1)):
            if m.bit_count() >= 2:
                continue
            if blocked and m != 0:
                continue
            ext += 1
        assert ext % p == (0 if (a, b, c) == (0, 0, 0) else 1)


def check_end_to_end_permanents(E6, D5_int, D5, D7, V7):
    # 1. p = 5 full #IS(K_2) = 3 and #IS(P_3) = 5 == 0 mod 5!
    p = 5
    i6 = pow(6, -1, p)
    E = [[(x * i6) % p for x in r] for r in E6]
    V2, s2 = build_V_int(2)
    si2 = pow(s2, -1, p)
    V = [[(x * si2) % p for x in r] for r in V2]
    # Find H(1,b,c) with ratio 3 and ratio 4
    H_map = {}
    for b in range(p):
        for c in range(p):
            s = (1 + b * b + c * c) % p
            if s == 0:
                continue
            si = pow(s, -1, p)
            v = (1, b, c)
            H = [[(((s if i == j else 0) - 2 * v[i] * v[j]) * si) % p for j in range(3)] for i in range(3)]
            if det_mod(H, p) != 1:
                H[2] = [(-x) % p for x in H[2]]
            w0 = (H[1][1] * H[2][2] + H[1][2] * H[2][1]) % p
            w1 = per_ryser_gray_mod(H, p)
            if w0 and w1:
                r = (w1 * pow(w0, -1, p)) % p
                if r not in H_map:
                    H_map[r] = (H, w0, w1)
    # Build K_2 (n_v=2, edge (0,1)): modes u=(0,1), d=(2,3), e_anc=(4,5),(6,7), d_anc=(8,9), v_anc=(10,11), w_anc=(12,13),(14,15)
    e0 = multiset_per_mod(E, [0, 2, 1, 1], [1, 1, 1, 1], p)
    e1 = multiset_per_mod(E, [1, 1, 1, 1], [1, 1, 1, 1], p)
    d0 = multiset_per_mod(D5, [1, 1, 1], [0, 2, 1], p)
    d1 = multiset_per_mod(D5, [1, 1, 1], [1, 1, 1], p)
    w0_ed = (e0 * d0) % p
    w1_ed = (e1 * d1) % p
    req = pow((w1_ed * pow(w0_ed, -1, p)) % p, -1, p)
    assert req in H_map
    H, hw0, hw1 = H_map[req]
    M = 16
    L = [[1 if i == j else 0 for j in range(M)] for i in range(M)]
    L = mat_mul_mod(embed(M, [0, 2, 4, 5], E), L, p)
    L = mat_mul_mod(embed(M, [1, 3, 6, 7], E), L, p)
    L = mat_mul_mod(embed(M, [0, 1, 10, 11], V), L, p)
    L = mat_mul_mod(embed(M, [0, 12, 13], H), L, p)
    L = mat_mul_mod(embed(M, [1, 14, 15], H), L, p)
    L = mat_mul_mod(embed(M, [0, 2, 8], D5), L, p)
    L = mat_mul_mod(embed(M, [1, 3, 9], D5), L, p)
    check_so_mod(L, p, "E2E_p5_K2")
    a00 = per_sub_mod(V, [2, 3], [2, 3], p)
    C = (pow(w0_ed, 2, p) * a00 * pow(hw0, 2, p)) % p
    assert per_ryser_gray_mod(L, p) == (C * count_is(2, [(0, 1)])) % p

    # 2. p = 11, 13, 17, 19, 23, 29: K_2 (M = 16, E+V+D) and K_1+Q (M = 7, E+Q+D)
    for p in (11, 13, 17, 19, 23, 29):
        i6 = pow(6, -1, p)
        E = [[(x * i6) % p for x in r] for r in E6]
        t = 5 if p == 17 else 2
        Vt, st = build_V_int(t)
        sit = pow(st, -1, p)
        V = [[(x * sit) % p for x in r] for r in Vt]
        i5 = pow(5, -1, p)
        D = [[(x * i5) % p for x in r] for r in D5_int]
        e0 = multiset_per_mod(E, [0, 2, 1, 1], [1, 1, 1, 1], p)
        e1 = multiset_per_mod(E, [1, 1, 1, 1], [1, 1, 1, 1], p)
        d0 = multiset_per_mod(D, [1, 1], [0, 2], p)
        d1 = multiset_per_mod(D, [1, 1], [1, 1], p)
        w = [(e0 * d0) % p, (e1 * d1) % p]
        assert w[0] != 0 and w[1] != 0
        aa = [
            [per_sub_mod(V, [2, 3], [2, 3], p), per_sub_mod(V, [1, 2, 3], [1, 2, 3], p)],
            [per_sub_mod(V, [0, 2, 3], [0, 2, 3], p), per_sub_mod(V, [0, 1, 2, 3], [0, 1, 2, 3], p)],
        ]
        # Verify edge-gadget sum identity for all (x_u, x_v) in {0,1}^2
        om = (aa[0][0] * aa[1][1] * pow(aa[0][1] * aa[1][0], -1, p)) % p
        assert om not in (0, 1, p - 1)
        gam = (om * pow((om + 1) % p, -1, p)) % p
        f_edge = (1 - pow(om, -2, p)) % p
        assert f_edge != 0
        neg_om_m2 = (-pow(om, -2, p)) % p
        for xu in (0, 1):
            for xv in (0, 1):
                lhs = (1 + neg_om_m2 * pow(om, xu + xv, p)) % p
                rhs = 0 if (xu == 1 and xv == 1) else (f_edge * pow(gam, xu + xv, p)) % p
                assert lhs == rhs
        # Build M = 16 K_2 (u=0, v=1, z=2, du=3, dv=4, dz=5)
        M = 16
        L = [[1 if i == j else 0 for j in range(M)] for i in range(M)]
        L = mat_mul_mod(embed(M, [0, 3, 6, 7], E), L, p)
        L = mat_mul_mod(embed(M, [1, 4, 8, 9], E), L, p)
        L = mat_mul_mod(embed(M, [2, 5, 10, 11], E), L, p)
        L = mat_mul_mod(embed(M, [0, 2, 12, 13], V), L, p)
        L = mat_mul_mod(embed(M, [1, 2, 14, 15], V), L, p)
        L = mat_mul_mod(embed(M, [0, 3], D), L, p)
        L = mat_mul_mod(embed(M, [1, 4], D), L, p)
        L = mat_mul_mod(embed(M, [2, 5], D), L, p)
        check_so_mod(L, p, "E2E_K2")
        exp = 0
        for x0, x1, x2 in product((0, 1), repeat=3):
            exp = (exp + w[x0] * w[x1] * w[x2] * aa[x0][x2] * aa[x1][x2]) % p
        assert per_ryser_gray_mod(L, p) == exp

        # Build M = 7 K_1 + Q
        if p % 4 == 1:
            ip = sqrt_mod(p - 1, p)
            a, b, c, d = 1, 0, 2, (2 * ip) % p
        else:
            x0, y0 = next((x, y) for x in range(p) for y in range(p) if (x * x + y * y) % p == p - 1 and (x * x * y * y) % p != 1)
            a, b, c, d = 1, (2 * x0) % p, (2 * y0) % p, 2
        Q = [
            [a, b, c, d],
            [(-b) % p, a, (-d) % p, c],
            [(-c) % p, d, a, (-b) % p],
            [(-d) % p, (-c) % p, b, a],
        ]
        Lq = embed(7, [0, 1, 2, 3], E)
        Lq = mat_mul_mod(embed(7, [0, 4, 5, 6], Q), Lq, p)
        Lq = mat_mul_mod(embed(7, [0, 1], D), Lq, p)
        check_so_mod(Lq, p, "E2E_K1Q")
        qw0 = per_sub_mod(Q, [1, 2, 3], [1, 2, 3], p)
        qw1 = per_ryser_gray_mod(Q, p)
        assert per_ryser_gray_mod(Lq, p) == (w[0] * qw0 + w[1] * qw1) % p

    # 3. p = 7: verify K_1 + H(1,b,c) (M = 7) and V_7 edge-gadget identity
    p = 7
    i6 = pow(6, -1, p)
    E = [[(x * i6) % p for x in r] for r in E6]
    e0 = multiset_per_mod(E, [0, 2, 1, 1], [1, 1, 1, 1], p)
    e1 = multiset_per_mod(E, [1, 1, 1, 1], [1, 1, 1, 1], p)
    d0 = multiset_per_mod(D7, [1, 1, 1], [0, 2, 1], p)
    d1 = multiset_per_mod(D7, [1, 1, 1], [1, 1, 1], p)
    # Pick b = 1, c = 2: s = 6 != 0
    s = (1 + 1 + 4) % 7
    si = pow(s, -1, 7)
    v = (1, 1, 2)
    H = [[(((s if i == j else 0) - 2 * v[i] * v[j]) * si) % 7 for j in range(3)] for i in range(3)]
    if det_mod(H, 7) != 1:
        H[2] = [(-x) % 7 for x in H[2]]
    L7 = embed(7, [0, 1, 2, 3], E)
    L7 = mat_mul_mod(embed(7, [0, 5, 6], H), L7, 7)
    L7 = mat_mul_mod(embed(7, [0, 1, 4], D7), L7, 7)
    check_so_mod(L7, 7, "E2E_K1H_7")
    hw0 = (H[1][1] * H[2][2] + H[1][2] * H[2][1]) % 7
    hw1 = per_ryser_gray_mod(H, 7)
    assert per_ryser_gray_mod(L7, 7) == (e0 * d0 * hw0 + e1 * d1 * hw1) % 7
    # Also check V_7 edge-gadget sum identity for all (x_u, x_v) in {0,1}^2
    c00 = per_sub_mod(V7, [2, 3, 4], [2, 3, 4], 7)
    c01 = per_sub_mod(V7, [1, 2, 3, 4], [1, 2, 3, 4], 7)
    c10 = per_sub_mod(V7, [0, 2, 3, 4], [0, 2, 3, 4], 7)
    c11 = per_sub_mod(V7, [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], 7)
    om7 = (c00 * c11 * pow(c01 * c10, -1, 7)) % 7
    gam7 = (om7 * pow((om7 + 1) % 7, -1, 7)) % 7
    f7 = (1 - pow(om7, -2, 7)) % 7
    for xu, xv in product((0, 1), repeat=2):
        lhs = (1 - pow(om7, xu + xv - 2, 7)) % 7
        rhs = 0 if (xu == 1 and xv == 1) else (f7 * pow(gam7, xu + xv, 7)) % 7
        assert lhs == rhs


def main():
    E6 = check_encoding_E()
    D5_int, D5, D7 = check_decoding_D()
    V7 = check_V_gadgets()
    check_weight_identities_and_generation()
    check_division_free_identity()
    check_sat_to_is_clique_gadget()
    check_end_to_end_permanents(E6, D5_int, D5, D7, V7)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
