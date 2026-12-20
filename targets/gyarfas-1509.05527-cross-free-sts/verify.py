"""Pure-stdlib exact verifier for Conjectures 2 and 5 of Gyarfas
(arXiv:1509.05527v1 / J. Combin. Des. 23(8):321-327 (2015; online 2014), doi:10.1002/jcd.21395):
  G(6k+3) = 2k,  G(6k+1) = 2k-1,
  f(6k+3) = 4k+3, f(6k+1) = 4k+2  for all k >= 1.

Verifies complete STS(n) block-by-block across all 6 residue classes mod 18
and all 12 subcases of t mod 12 for n = 18t + 15, plus exact algebraic
verification of the infinite-family prefix + L_m lifting lemmas.

Zero float, zero complex, zero ast.Div, zero ast.Pow, zero pow().
"""

import ast

STS13 = [
    (0, 1, 4), (0, 2, 3), (0, 5, 9), (0, 6, 12), (0, 7, 11), (0, 8, 10),
    (1, 2, 5), (1, 3, 12), (1, 6, 8), (1, 7, 10), (1, 9, 11),
    (2, 4, 11), (2, 6, 9), (2, 7, 8), (2, 10, 12),
    (3, 4, 7), (3, 5, 8), (3, 6, 11), (3, 9, 10),
    (4, 5, 12), (4, 6, 10), (4, 8, 9), (5, 6, 7), (5, 10, 11),
    (7, 9, 12), (8, 11, 12),
]

STS15 = [
    (0, 1, 4), (0, 2, 11), (0, 3, 5), (0, 6, 7), (0, 8, 12), (0, 9, 10), (0, 13, 14),
    (1, 2, 6), (1, 3, 7), (1, 5, 12), (1, 8, 13), (1, 9, 14), (1, 10, 11),
    (2, 3, 8), (2, 4, 7), (2, 5, 13), (2, 9, 12), (2, 10, 14),
    (3, 4, 6), (3, 9, 13), (3, 10, 12), (3, 11, 14),
    (4, 5, 9), (4, 8, 14), (4, 10, 13), (4, 11, 12),
    (5, 6, 10), (5, 7, 14), (5, 8, 11),
    (6, 8, 9), (6, 11, 13), (6, 12, 14),
    (7, 8, 10), (7, 9, 11), (7, 12, 13),
]

STS33_EXTRA = [
    (0, 1, 17), (0, 2, 12), (0, 4, 15), (0, 5, 14), (0, 7, 11), (0, 8, 18),
    (1, 3, 18), (1, 4, 27), (1, 6, 11), (1, 7, 29), (1, 9, 21), (1, 12, 30),
    (1, 14, 32), (1, 15, 19), (1, 20, 22), (1, 23, 24), (1, 25, 26), (1, 28, 31),
    (2, 3, 15), (2, 5, 19), (2, 6, 17), (2, 8, 29), (2, 9, 27), (2, 11, 32),
    (2, 14, 30), (2, 18, 31), (2, 20, 25), (2, 21, 23), (2, 22, 28), (2, 24, 26),
    (3, 4, 12), (3, 5, 11), (3, 7, 14), (3, 8, 17),
    (4, 6, 18), (4, 7, 31), (4, 9, 11), (4, 14, 19), (4, 17, 32), (4, 20, 24),
    (4, 21, 29), (4, 22, 30), (4, 23, 25), (4, 26, 28),
    (5, 6, 12), (5, 8, 15), (5, 9, 18), (5, 17, 30), (5, 20, 28), (5, 21, 32),
    (5, 22, 26), (5, 23, 27), (5, 24, 29), (5, 25, 31),
    (6, 7, 15), (6, 8, 14),
    (7, 9, 24), (7, 12, 18), (7, 17, 19), (7, 20, 21), (7, 22, 23), (7, 25, 30),
    (7, 26, 27), (7, 28, 32),
    (8, 9, 22), (8, 11, 31), (8, 12, 19), (8, 20, 27), (8, 21, 26), (8, 23, 28),
    (8, 24, 30), (8, 25, 32),
    (9, 12, 15), (9, 14, 17), (9, 25, 28),
    (10, 11, 28), (10, 12, 24), (10, 14, 21), (10, 15, 27), (10, 17, 22), (10, 18, 25),
    (11, 13, 21), (11, 14, 25), (11, 16, 22), (11, 17, 29), (11, 19, 24), (11, 27, 30),
    (12, 13, 28), (12, 16, 25), (12, 21, 31), (12, 22, 29), (12, 27, 32),
    (13, 14, 22), (13, 15, 18), (13, 17, 25), (13, 24, 27),
    (14, 16, 27), (14, 24, 31), (14, 28, 29),
    (15, 16, 21), (15, 22, 31), (15, 24, 32), (15, 25, 29), (15, 28, 30),
    (16, 17, 28), (16, 18, 24),
    (17, 21, 24), (17, 27, 31),
    (18, 19, 28), (18, 21, 30), (18, 22, 32), (18, 27, 29),
    (19, 21, 27), (19, 22, 25),
]

G18_P = (3, 4, 2, 0, 1, 5)
G18_COLS = [
    [(0, 1, 1, 2), (0, 0, 1, 3), (0, 4, 1, 1), (0, 5, 1, 5), (1, 0, 2, 2), (1, 4, 2, 5), (2, 3, 2, 4), (2, 1, 0, 2), (2, 0, 0, 3)],
    [(0, 0, 0, 1), (0, 3, 1, 5), (1, 3, 1, 4), (1, 0, 2, 3), (1, 1, 2, 4), (1, 2, 2, 2), (2, 0, 0, 2), (2, 1, 0, 4), (2, 5, 0, 5)],
    [(0, 3, 0, 4), (0, 0, 1, 2), (1, 0, 1, 1), (1, 3, 2, 0), (1, 4, 2, 1), (1, 5, 2, 5), (2, 3, 0, 5), (2, 2, 0, 2), (2, 4, 0, 1)],
    [(0, 4, 1, 5), (0, 1, 1, 4), (0, 2, 1, 2), (0, 3, 1, 0), (1, 1, 2, 2), (1, 3, 2, 5), (2, 0, 2, 1), (2, 4, 0, 5), (2, 3, 0, 0)],
]

G15_P = (0, 3, 2, 1, 4)
G15_BETA = (0, 4, 2, 1, 3)
G15_COLS = [
    [(0, 1, 1, 2), (0, 0, 1, 0), (1, 1, 2, 2), (1, 3, 2, 1), (1, 4, 2, 4), (2, 0, 0, 2)],
    [(0, 0, 1, 2), (1, 0, 1, 1), (2, 0, 2, 1), (2, 2, 0, 2), (2, 3, 0, 1), (2, 4, 0, 4)],
    [(0, 0, 0, 1), (0, 3, 1, 1), (0, 4, 1, 4), (1, 0, 2, 0), (1, 2, 2, 2), (2, 1, 0, 2)],
    [(0, 1, 1, 3), (0, 2, 1, 2), (1, 0, 2, 2), (1, 1, 2, 3), (2, 0, 0, 0), (2, 1, 0, 3)],
]

W_SMALL_18T15 = {
    3: (
        [(8, 1, 16, 13), (18, 2, 20, 3), (11, 4, 9, 17)],
        [(5, 19), (6, 12), (10, 15)],
    ),
    5: (
        [(30, 1, 15, 20), (10, 2, 32, 7), (26, 3, 6, 24), (5, 8, 28, 19), (9, 29, 31, 25)],
        [(4, 17), (12, 13), (14, 18), (16, 21), (23, 27)],
    ),
    7: (
        [(39, 2, 6, 22), (20, 3, 33, 21), (32, 5, 13, 35), (17, 25, 44, 27), (24, 26, 38, 9), (7, 28, 37, 40), (4, 36, 43, 29)],
        [(1, 16), (8, 23), (10, 41), (11, 14), (12, 31), (18, 34), (19, 42)],
    ),
}

# Prefix tables for n = 18t + 15, t = 6s + t0: key = (t0, s_par_or_None)
PREFIX_18T15 = {
    (2, None): (
        [((0, 1), (0, 3), (2, 3), (1, 3)), ((1, 4), (0, 4), (2, 4), (2, 2))],
        [((0, 2), (1, 2)), ((1, 1), (2, 1))],
    ),
    (4, None): (
        [((1, 3), (0, 1), (2, 7), (0, 7)), ((2, 2), (0, 2), (2, 8), (0, 4)), ((1, 5), (0, 3), (2, 3), (1, 1)), ((0, 5), (1, 7), (2, 1), (2, 5))],
        [((0, 6), (1, 4)), ((0, 8), (1, 8)), ((1, 2), (2, 4)), ((1, 6), (2, 6))],
    ),
    (1, 0): (
        [((0, 2), (0, 1), (2, 2), (1, 2))],
        [((1, 1), (2, 1))],
    ),
    (3, 0): (
        [((0, 3), (0, 1), (2, 5), (2, 3)), ((0, 4), (0, 6), (1, 6), (1, 4)), ((1, 3), (2, 2), (2, 4), (1, 2))],
        [((0, 2), (2, 6)), ((0, 5), (1, 5)), ((1, 1), (2, 1))],
    ),
    (3, 1): (
        [((2, 3), (0, 1), (2, 5), (0, 3)), ((1, 2), (0, 2), (1, 1), (0, 5)), ((1, 4), (0, 4), (2, 6), (0, 6))],
        [((1, 3), (2, 1)), ((1, 5), (2, 4)), ((1, 6), (2, 2))],
    ),
    (5, 0): (
        [((0, 10), (0, 2), (0, 7), (1, 9)), ((2, 8), (0, 3), (1, 5), (2, 1)), ((1, 1), (0, 8), (2, 10), (0, 6)), ((0, 5), (0, 9), (1, 10), (1, 4)), ((1, 7), (1, 3), (1, 6), (2, 5))],
        [((0, 1), (2, 7)), ((0, 4), (1, 2)), ((1, 8), (2, 2)), ((2, 3), (2, 9)), ((2, 4), (2, 6))],
    ),
    (5, 1): (
        [((2, 1), (0, 1), (2, 3), (1, 10)), ((1, 9), (0, 5), (1, 2), (1, 5)), ((0, 9), (0, 7), (1, 1), (2, 9)), ((2, 5), (0, 8), (2, 2), (1, 6)), ((2, 4), (2, 6), (2, 7), (1, 7))],
        [((0, 2), (0, 4)), ((0, 3), (1, 3)), ((0, 6), (2, 8)), ((0, 10), (2, 10)), ((1, 4), (1, 8))],
    ),
    (7, 0): (
        [((2, 13), (0, 1), (2, 9), (0, 11)), ((2, 8), (0, 5), (0, 13), (2, 2)), ((1, 11), (0, 7), (2, 11), (2, 1)), ((1, 14), (0, 9), (2, 14), (0, 10)), ((0, 3), (1, 3), (1, 5), (2, 5)), ((0, 4), (1, 9), (1, 13), (0, 2)), ((1, 12), (2, 3), (2, 7), (1, 7))],
        [((0, 6), (2, 10)), ((0, 8), (1, 8)), ((0, 12), (1, 2)), ((0, 14), (1, 10)), ((1, 1), (2, 12)), ((1, 4), (2, 4)), ((1, 6), (2, 6))],
    ),
}


def fac_odd(u, v, M):
    if u == M:
        return v
    if v == M:
        return u
    return ((u + v) * ((M + 1) // 2)) % M


def norm_edge(a, b):
    return (a, b) if a < b else (b, a)


def std_E(f, M):
    res = []
    for d in range(1, (M - 1) // 2 + 1):
        res.append(norm_edge((f - d) % M, (f + d) % M))
    return res


def std_F(f, M):
    return [(f, M)] + std_E(f, M)


def L_m(m, M):
    def w(x):
        return x % M
    return [
        ((w(m), w(m + 2), w(m + 4), w(m + 6)), (w(m + 1), w(m + 3))),
        ((w(m + 5), w(m + 7), w(m + 9), w(m + 11)), (w(m + 8), w(m + 10))),
    ]


def verify_sts(n, m, blocks, label):
    """Verify full STS(n) with cross-free set X_0, X_1, X_2 of size m."""
    assert len(blocks) == (n * (n - 1)) // 6, (label, len(blocks))
    seen_pairs = set()
    verts = set()
    for a, b, c in blocks:
        assert a != b and b != c and a != c, (label, (a, b, c))
        verts.add(a)
        verts.add(b)
        verts.add(c)
        assert {a[0], b[0], c[0]} != {0, 1, 2}, (label, "CROSS", (a, b, c))
        for u, v in ((a, b), (a, c), (b, c)):
            p = (u, v) if u < v else (v, u)
            assert p not in seen_pairs, (label, "DUP", p, (a, b, c))
            seen_pairs.add(p)
    assert len(verts) == n, (label, len(verts), n)
    assert len(seen_pairs) == (n * (n - 1)) // 2, (label, len(seen_pairs))
    for i in range(3):
        cnt = sum(1 for v in verts if v[0] == i)
        assert cnt == m, (label, i, cnt, m)


def add_h18_blocks(blocks, gadgets):
    for (p0, p1, p2, p3), (q0, q1) in gadgets:
        for i in range(3):
            pi = (i + 2) % 3
            blocks.append(((i, p1), (i, p2), (3, 0)))
            blocks.append(((i, p0), (pi, q1), (3, 0)))
            blocks.append(((i, q0), (pi, p3), (3, 0)))
            blocks.append(((i, p3), (pi, p1), (3, 1)))
            blocks.append(((i, q0), (pi, p2), (3, 1)))
            blocks.append(((i, q1), (pi, p0), (3, 1)))
            blocks.append(((i, p0), (pi, q0), (3, 2)))
            blocks.append(((i, p3), (pi, p2), (3, 2)))
            blocks.append(((i, q1), (pi, p1), (3, 2)))


def add_g18_blocks(blocks, tup):
    for cv in range(4):
        for i1, a1, i2, a2 in G18_COLS[cv]:
            blocks.append(((i1, tup[a1]), (i2, tup[a2]), (3, cv)))


def build_18t7(t):
    M = 6 * t + 1
    owner = {0: 0}
    deleted = {}
    gadgets = []
    for j in range(t):
        tup = (6 * j + 1, 6 * j + 5, 6 * j + 3, 6 * j + 2, 6 * j + 6, 6 * j + 4)
        assert fac_odd(tup[0], tup[1], M) == tup[2]
        assert fac_odd(tup[3], tup[4], M) == tup[5]
        gadgets.append(tup)
        deleted[tup[2]] = norm_edge(tup[0], tup[1])
        deleted[tup[5]] = norm_edge(tup[3], tup[4])
        for a, b in enumerate(G18_P):
            owner[tup[a]] = tup[b]
    blocks = [((3, 0), (3, 1), (3, 2))]
    for i in range(3):
        ni = (i + 1) % 3
        for f in range(M):
            ow = owner[f]
            de = deleted.get(f)
            for a, b in std_E(f, M):
                if de is not None and (a, b) == de:
                    continue
                blocks.append(((i, a), (i, b), (ni, ow)))
        blocks.append(((i, 0), (3, i), (3, 3)))
        blocks.append(((i, 0), (ni, 0), (3, (i + 2) % 3)))
    for tup in gadgets:
        add_g18_blocks(blocks, tup)
    verify_sts(18 * t + 7, M, blocks, f"18t+7(t={t})")


def build_18t13(t):
    M = 6 * t + 3
    q = 2 * t + 1
    bmap = (0, q, 2 * q)
    bset = set(bmap)

    def map_v(v):
        return (v // 3, bmap[v % 3]) if v < 9 else (3, v - 9)

    blocks = [tuple(map_v(v) for v in blk) for blk in STS13]
    owner = {0: 0, q: q, 2 * q: 2 * q}
    deleted = {}
    gadgets = []
    for j in range(t):
        x1 = 2 * j + 1
        x2 = 2 * j + 2
        tup = (x1, x1 + 2 * q, x1 + q, x2, x2 + 2 * q, x2 + q)
        assert fac_odd(tup[0], tup[1], M) == tup[2]
        assert fac_odd(tup[3], tup[4], M) == tup[5]
        gadgets.append(tup)
        deleted[tup[2]] = norm_edge(tup[0], tup[1])
        deleted[tup[5]] = norm_edge(tup[3], tup[4])
        for a, b in enumerate(G18_P):
            owner[tup[a]] = tup[b]
    for i in range(3):
        ni = (i + 1) % 3
        for f in range(M):
            ow = owner[f]
            de = deleted.get(f)
            for a, b in std_E(f, M):
                if f in bset and a in bset and b in bset:
                    continue
                if de is not None and (a, b) == de:
                    continue
                blocks.append(((i, a), (i, b), (ni, ow)))
    for tup in gadgets:
        add_g18_blocks(blocks, tup)
    verify_sts(18 * t + 13, M, blocks, f"18t+13(t={t})")


def build_18t19(t):
    M = 6 * t + 5
    assert fac_odd(0, 4, M) == 2
    owner = {}
    deleted = {2: (0, 4)}
    for a, b in enumerate(G15_P):
        owner[G15_BETA[a]] = G15_BETA[b]
    gadgets = []
    for j in range(t):
        tup = (6 * j + 5, 6 * j + 9, 6 * j + 7, 6 * j + 6, 6 * j + 10, 6 * j + 8)
        assert fac_odd(tup[0], tup[1], M) == tup[2]
        assert fac_odd(tup[3], tup[4], M) == tup[5]
        gadgets.append(tup)
        deleted[tup[2]] = norm_edge(tup[0], tup[1])
        deleted[tup[5]] = norm_edge(tup[3], tup[4])
        for a, b in enumerate(G18_P):
            owner[tup[a]] = tup[b]
    blocks = []
    for i in range(3):
        ni = (i + 1) % 3
        for f in range(M):
            ow = owner[f]
            de = deleted.get(f)
            for a, b in std_E(f, M):
                if de is not None and (a, b) == de:
                    continue
                blocks.append(((i, a), (i, b), (ni, ow)))
        blocks.append(((i, 1), (3, i), (3, ni)))
        blocks.append(((i, 3), (3, i), (3, 3)))
    for cv in range(4):
        for i1, a1, i2, a2 in G15_COLS[cv]:
            blocks.append(((i1, G15_BETA[a1]), (i2, G15_BETA[a2]), (3, cv)))
    for tup in gadgets:
        add_g18_blocks(blocks, tup)
    verify_sts(18 * t + 19, M, blocks, f"18t+19(t={t})")


def build_18t3(t):
    M = 6 * t - 1
    def w(x):
        return x % M
    gadgets = [((w(1), w(3), w(5), M), (w(2), w(4)))]
    if t % 2 == 1:
        for j in range((t - 1) // 2):
            gadgets.extend(L_m(6 + 12 * j, M))
    else:
        for j in range(t // 2):
            m = 6 + 6 * j
            gadgets.append(((w(m + 1), w(m), w(m + 2), w(m + 4)), (w(m + 3), w(m + 5))))
        for j in range(t // 2 - 1):
            m = 6 + 3 * t + 6 * j
            gadgets.append(((w(m), w(m + 2), w(m + 1), w(m + 3)), (w(m + 4), w(m + 5))))
    assert len(gadgets) == t
    edge_owner = {}
    mid_verts = []
    fstar = []
    used_facs = set()
    for (p0, p1, p2, p3), (q0, q1) in gadgets:
        for e, ow in (((p1, p2), p3), ((q0, q1), p0), ((p0, p1), q1), ((p2, p3), q0)):
            ne = norm_edge(e[0], e[1])
            edge_owner[ne] = ow
            f = fac_odd(ne[0], ne[1], M)
            assert f not in used_facs
            used_facs.add(f)
        for e in ((p0, p1), (p2, p3), (q0, q1)):
            fstar.append(norm_edge(e[0], e[1]))
        mid_verts.extend([p1, p2])
    unused_facs = sorted(set(range(M)) - used_facs)
    assert len(unused_facs) == 2 * t - 1 and len(mid_verts) == 2 * t
    blocks = [((3, 0), (3, 1), (3, 2))]
    for i in range(3):
        ni = (i + 1) % 3
        for e, ow in edge_owner.items():
            f = fac_odd(e[0], e[1], M)
            for a, b in std_F(f, M):
                if (a, b) != e:
                    blocks.append(((i, a), (i, b), (ni, ow)))
        for mv, f in zip(mid_verts[:-1], unused_facs):
            for a, b in std_F(f, M):
                blocks.append(((i, a), (i, b), (ni, mv)))
        for a, b in fstar:
            blocks.append(((i, a), (i, b), (ni, mid_verts[-1])))
    add_h18_blocks(blocks, gadgets)
    verify_sts(18 * t + 3, M + 1, blocks, f"18t+3(t={t})")


def build_18t9(t):
    if t == 0:
        # Explicit STS(9) with X_i = {(i,0),(i,1)}, E = {(3,0),(3,1),(3,2)}
        blocks = [
            ((0, 0), (0, 1), (1, 0)), ((1, 0), (1, 1), (2, 0)), ((2, 0), (2, 1), (0, 0)),
            ((0, 0), (1, 1), (3, 0)), ((1, 0), (2, 1), (3, 1)), ((2, 0), (0, 1), (3, 2)),
            ((0, 1), (1, 1), (3, 1)), ((1, 1), (2, 1), (3, 2)), ((2, 1), (0, 1), (3, 0)),
            ((0, 0), (3, 1), (3, 2)), ((1, 0), (3, 2), (3, 0)), ((2, 0), (3, 0), (3, 1)),
        ]
        verify_sts(9, 2, blocks, "18t+9(t=0)")
        return
    M = 6 * t + 1
    if t == 1:
        gadgets = [((2, 6, 4, 5), (1, 3))]
    else:
        gadgets = []
        if t % 2 == 0:
            start = 1
        elif t % 4 == 3:
            gadgets.append(((1, 2, 4, 6), (3, 5)))
            start = 7
        else:
            gadgets.append(((3, 4, 6, 2), (1, 5)))
            start = 7
        for mm in range(start, M - 11, 12):
            gadgets.extend(L_m(mm, M))
    assert len(gadgets) == t
    e0 = (0, M)
    edge_owner = {e0: 0}
    fstar = [e0]
    mid_verts = []
    used_facs = {0}
    for (p0, p1, p2, p3), (q0, q1) in gadgets:
        for e, ow in (((p1, p2), p3), ((q0, q1), p0), ((p0, p1), q1), ((p2, p3), q0)):
            ne = norm_edge(e[0], e[1])
            edge_owner[ne] = ow
            f = fac_odd(ne[0], ne[1], M)
            assert f not in used_facs
            used_facs.add(f)
        for e in ((p0, p1), (p2, p3), (q0, q1)):
            fstar.append(norm_edge(e[0], e[1]))
        mid_verts.extend([p1, p2])
    unused_facs = sorted(set(range(M)) - used_facs)
    assert len(unused_facs) == 2 * t
    blocks = []
    for i in range(3):
        ni = (i + 1) % 3
        for e, ow in edge_owner.items():
            f = fac_odd(e[0], e[1], M)
            for a, b in std_F(f, M):
                if (a, b) != e:
                    blocks.append(((i, a), (i, b), (ni, ow)))
        for mv, f in zip(mid_verts, unused_facs):
            for a, b in std_F(f, M):
                blocks.append(((i, a), (i, b), (ni, mv)))
        for a, b in fstar:
            blocks.append(((i, a), (i, b), (ni, M)))
        blocks.append(((i, M), (3, i), (3, ni)))
        blocks.append(((i, 0), (ni, 0), (3, i)))
        blocks.append(((i, M), (ni, 0), (3, (i + 2) % 3)))
    add_h18_blocks(blocks, gadgets)
    verify_sts(18 * t + 9, M + 1, blocks, f"18t+9(t={t})")


def build_18t15_from_gadgets(t, gadgets):
    M = 6 * t + 3
    q = 2 * t + 1
    bmap = (0, q, 2 * q, M)
    bset = set(bmap)

    def map_v(v):
        return (v // 4, bmap[v % 4]) if v < 12 else (3, v - 12)

    blocks = [tuple(map_v(v) for v in blk) for blk in STS15]
    edge_owner = {}
    mid_verts = []
    fstar_w = []
    used_facs = set()
    used_verts = set()
    for (p0, p1, p2, p3), (q0, q1) in gadgets:
        used_verts.update([p0, p1, p2, p3, q0, q1])
        for e, ow in (((p1, p2), p3), ((q0, q1), p0), ((p0, p1), q1), ((p2, p3), q0)):
            ne = norm_edge(e[0], e[1])
            edge_owner[ne] = ow
            f = fac_odd(ne[0], ne[1], M)
            assert f not in bset and f not in used_facs
            used_facs.add(f)
        for e in ((p0, p1), (p2, p3), (q0, q1)):
            fstar_w.append(norm_edge(e[0], e[1]))
        mid_verts.extend([p1, p2])
    assert used_verts == set(range(M)) - {0, q, 2 * q}
    unused_w = sorted((set(range(M)) - {0, q, 2 * q}) - used_facs)
    assert len(unused_w) == 2 * t
    for i in range(3):
        ni = (i + 1) % 3
        for f in (0, q, 2 * q):
            for a, b in std_F(f, M):
                if a in bset and b in bset:
                    continue
                blocks.append(((i, a), (i, b), (ni, f)))
        for e, ow in edge_owner.items():
            f = fac_odd(e[0], e[1], M)
            for a, b in std_F(f, M):
                if (a, b) != e:
                    blocks.append(((i, a), (i, b), (ni, ow)))
        for mv, f in zip(mid_verts, unused_w):
            for a, b in std_F(f, M):
                blocks.append(((i, a), (i, b), (ni, mv)))
        for a, b in fstar_w:
            blocks.append(((i, a), (i, b), (ni, M)))
    add_h18_blocks(blocks, gadgets)
    verify_sts(18 * t + 15, M + 1, blocks, f"18t+15(t={t})")


def build_18t15(t):
    if t == 0:
        build_18t15_from_gadgets(0, [])
        return
    if t == 1:
        def map_i(v):
            return (v // 10, v % 10) if v < 30 else (3, v - 30)
        bmap = (0, 3, 6, 9)
        bset = set(bmap)
        def map_b(v):
            return (v // 4, bmap[v % 4]) if v < 12 else (3, v - 12)
        blocks = [tuple(map_b(v) for v in blk) for blk in STS15]
        for i in range(3):
            ni = (i + 1) % 3
            for f in (0, 3, 6):
                for a, b in std_F(f, 9):
                    if a in bset and b in bset:
                        continue
                    blocks.append(((i, a), (i, b), (ni, f)))
        blocks.extend(tuple(map_i(v) for v in blk) for blk in STS33_EXTRA)
        verify_sts(33, 10, blocks, "18t+15(t=1)")
        return
    if t in W_SMALL_18T15:
        p4s, k2s = W_SMALL_18T15[t]
        build_18t15_from_gadgets(t, list(zip(p4s, k2s)))
        return
    t0 = t % 6
    s = t // 6
    if t0 == 0:
        p4s, k2s = [], []
    elif t0 in (2, 4):
        p4s, k2s = PREFIX_18T15[(t0, None)]
    elif t0 == 1 and s % 2 == 1:
        # t = 12u + 7, t >= 19 -> shift to t0 = 7, s - 1 (even >= 2)
        t0 = 7
        s -= 1
        p4s, k2s = PREFIX_18T15[(7, 0)]
    else:
        p4s, k2s = PREFIX_18T15[(t0, s % 2)]
    q = 2 * t + 1
    r = 2 * t0
    gadgets = [
        (tuple(c * q + a for c, a in p), (k[0][0] * q + k[0][1], k[1][0] * q + k[1][1]))
        for p, k in zip(p4s, k2s)
    ]
    for c in range(3):
        for j in range(s):
            gadgets.extend(L_m(c * q + r + 1 + 12 * j, 3 * q))
    build_18t15_from_gadgets(t, gadgets)


def verify_prefix_lifting_lemmas():
    """Algebraically verify all 8 PREFIX_18T15 tables lift to all valid s."""
    for (t0, spar), (p4s, k2s) in PREFIX_18T15.items():
        r = 2 * t0
        used_v = []
        used_f = []
        for p, k in zip(p4s, k2s):
            used_v.extend(p)
            used_v.extend(k)
            for (c1, a1), (c2, a2) in ((p[0], p[1]), (p[1], p[2]), (p[2], p[3]), k):
                if (a1 + a2) % 2 == 0:
                    fc = (-(c1 + c2)) % 3
                    fa = (a1 + a2) // 2
                    assert 1 <= fa <= r
                    used_f.append(("P", fc, fa))
                else:
                    assert spar is not None
                    d = (a1 + a2 - 1) // 2
                    assert 1 <= d <= r - 1
                    # Verify 6s >= t0 and offset mod 12 skipped by L_m for s_min
                    s_min = 2 if spar == 0 else 1
                    assert 6 * s_min >= t0
                    off = (d - t0 + 6 * s_min) % 12
                    assert off in (0, 4, 7, 11), (t0, spar, d, off)
                    fc = (1 - c1 - c2) % 3
                    used_f.append(("L", fc, d + t0 + 1 + 6 * s_min))
        expected_v = {(c, a) for c in range(3) for a in range(1, r + 1)}
        assert len(used_v) == 6 * t0 and set(used_v) == expected_v
        assert len(set(used_f)) == 4 * t0
        # Double-check against full STS at s_min and s_min + 2!
        if spar is None:
            for s in (0, 1, 2):
                if t0 + 6 * s >= 2:
                    build_18t15(t0 + 6 * s)
        else:
            s_min = 2 if spar == 0 else 1
            build_18t15(t0 + 6 * s_min)
            build_18t15(t0 + 6 * (s_min + 2))
    print("PREFIX_LIFTING_LEMMAS: PASS (all 8 tables verified algebraically + end-to-end)")


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn in ("float", "complex"):
                bad.append((node.lineno, f"const:{tn}"))
        elif isinstance(node, (ast.Div, ast.Pow)):
            bad.append((node.lineno, type(node).__name__))
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("pow", "float", "complex"):
                bad.append((node.lineno, f"call:{fn.id}"))
            elif isinstance(fn, ast.Attribute) and fn.attr in ("pow", "float", "complex"):
                bad.append((node.lineno, f"attr:{fn.attr}"))
    assert not bad, f"AST_AUDIT FAIL: {bad}"
    print("AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)")


if __name__ == "__main__":
    # Verify gadgets directly
    for col_name, p, cols, deg_map in (
        ("g18", G18_P, G18_COLS, {v: 4 for v in range(6)}),
        ("g15", G15_P, G15_COLS, {0: 4, 1: 4, 2: 4, 3: 2, 4: 2}),
    ):
        for c in range(4):
            seen_v = set()
            for i1, a1, i2, a2 in cols[c]:
                v1, v2 = (i1, a1), (i2, a2)
                assert v1 not in seen_v and v2 not in seen_v
                seen_v.add(v1)
                seen_v.add(v2)
        print(f"GADGET_{col_name}: PASS")

    # Verify all 6 residue classes mod 18
    for t in range(0, 8):
        build_18t7(t)
        build_18t13(t)
        build_18t19(t)
        build_18t9(t)
    for t in range(1, 9):
        build_18t3(t)
    for t in range(0, 20):
        build_18t15(t)
    print("ALL_6_CLASSES_MOD_18: PASS (18t+7,13,19,9 t=0..7; 18t+3 t=1..8; 18t+15 t=0..19)")

    verify_prefix_lifting_lemmas()
    ast_audit(__file__)
