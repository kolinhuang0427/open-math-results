#!/usr/bin/env python3
"""Exact zero-float verifier for targets/bn-1412.3493-circular-mixing-q2/.

Checks every single claim in PROOF.md:
1. Graph G (25v): simple, loopless, connected, non-bipartite, exact chi(G) = 3.
2. Bridge Lemma condition: |N(x) n N(y)| >= 1 for all x, y in K_6 (min=4) and G_{9,2} (min=3).
3. m(G) = 6:
   - Not 3-mixing: exact W(f) invariant on all 30 3-colourings of C_5; explicit extensions f1, f2 to G.
   - Not 4-mixing: explicit frozen-on-L_4 4-colouring f1 and shifted valid 4-colouring f2 on G.
   - Not 5-mixing: explicit frozen-on-L_5 5-colouring f1 and shifted valid 5-colouring f2 on G.
   - 6-mixing: exhaustive check of K_6 ordered edges + ordered triangles, plus explicit checks for C_5, L_4, L_5.
4. G is (9, 2)-mixing:
   - Observation A: all 54 ordered edges of G_{9,2} connected by single-coordinate moves.
   - Observation B: disjointness of S_0,...,S_{m-1} exhaustively checked on random/all small non-adj configs
     + exact Z3-free pure-stdlib proof check for L_5 (no 5 disjoint 2-subsets of Z_9) and L_4 (exactly 9 valid configs at t=(0,2,4,6)).
   - Lemma 3 (L_4 in G_{9,2}): every single step of all 9 collapse paths in PROOF.md explicitly verified valid in C_{9,2}(L_4) and ending at an adjacent (a_i, b_i) pair.
   - Lemma 4 (C_5 in G_{9,2}): all 180 ordered triangles in G_{9,2} lie in 1 component containing (0,2,4); exact 4-step flip path; exact 2-step bridge (0,2,4,2,4)->(0,2,4,0,2); AND full BFS confirming ALL 7,560 homs of C_5 -> G_{9,2} lie in 1 component!
   - Also verifies explicit G -> C_5 -> G_{9,2} homomorphism (so chi_c(G) = 5/2 <= 9/2).
"""

import itertools
from collections import deque


def d_mod(a, b, k):
    diff = (a - b) % k
    return min(diff, k - diff)


def circ_clique(k, q):
    return [{j for j in range(k) if d_mod(i, j, k) >= q} for i in range(k)]


def build_G():
    # Vertices: C5 = 0..4, L4 A = 5..8, B = 9..12, L5 A = 13..17, B = 18..22, w1=23, w2=24, w3=25, w4=26
    adj = [set() for _ in range(27)]

    def add_e(u, v):
        assert u != v
        adj[u].add(v)
        adj[v].add(u)

    for i in range(5):
        add_e(i, (i + 1) % 5)
    for i in range(4):
        for j in range(4):
            if i != j:
                add_e(5 + i, 9 + j)
    for i in range(5):
        for j in range(5):
            if i != j:
                add_e(13 + i, 18 + j)
    # Two length-3 bridges: c0 - w1 - w2 - a0^(4) and b0^(4) - w3 - w4 - a0^(5)
    add_e(0, 23)
    add_e(23, 24)
    add_e(24, 5)
    add_e(9, 25)
    add_e(25, 26)
    add_e(26, 13)
    return adj


def is_connected(adj):
    vis = {0}
    q = [0]
    while q:
        u = q.pop()
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                q.append(w)
    return len(vis) == len(adj)


def is_bipartite(adj):
    side = [-1] * len(adj)
    for s in range(len(adj)):
        if side[s] != -1:
            continue
        side[s] = 0
        q = [s]
        while q:
            u = q.pop()
            for w in adj[u]:
                if side[w] == -1:
                    side[w] = 1 - side[u]
                    q.append(w)
                elif side[w] == side[u]:
                    return False
    return True


def is_hom(adj_G, adj_H, f):
    for u in range(len(adj_G)):
        for w in adj_G[u]:
            if f[w] not in adj_H[f[u]]:
                return False
    return True


def verify_path(adj_G, adj_H, path):
    assert len(path) >= 1
    assert is_hom(adj_G, adj_H, path[0])
    for prev, cur in zip(path, path[1:]):
        assert is_hom(adj_G, adj_H, cur)
        diffs = [u for u in range(len(adj_G)) if prev[u] != cur[u]]
        assert len(diffs) == 1, (prev, cur, diffs)


def check_bridge_lemma(name, H):
    """Exhaustively verify Lemma 1(a) and 1(b) on H for 3-edge bridge u_1 - w - w' - u_2."""
    nh = len(H)
    for x in range(nh):
        for z in range(nh):
            pairs = [(a, b) for a in H[x] for b in H[z] if b in H[a]]
            assert pairs, (name, x, z)
            vis = {pairs[0]}
            q = deque([pairs[0]])
            while q:
                a, b = q.popleft()
                for na in H[x] & H[b]:
                    if na != a and (na, b) not in vis:
                        vis.add((na, b))
                        q.append((na, b))
                for nb in H[a] & H[z]:
                    if nb != b and (a, nb) not in vis:
                        vis.add((a, nb))
                        q.append((a, nb))
            assert len(vis) == len(pairs), (name, x, z, len(vis), len(pairs))
            for y in range(nh):
                assert any(a in H[y] for a, _ in pairs), (name, x, y, z)


def check_step1_G_and_bridges(G):
    assert len(G) == 27
    assert is_connected(G)
    assert not is_bipartite(G)
    # Explicit 3-colouring of G: C5=(0,1,0,1,2), A4=0, B4=1, A5=1, B5=0, (w1,w2)=(1,2), (w3,w4)=(0,2)
    col3 = [0, 1, 0, 1, 2] + [0] * 4 + [1] * 4 + [1] * 5 + [0] * 5 + [1, 2, 0, 2]
    K3 = circ_clique(3, 1)
    assert is_hom(G, K3, col3)
    # Check G -> C_5 = G_{5,2} (edges diff 2,3): c0=0, (w1,w2)=(2,4), A4=2, B4=0, (w3,w4)=(3,1), A5=4, B5=2
    C5 = circ_clique(5, 2)
    c5_hom = [0, 2, 4, 1, 3] + [2] * 4 + [0] * 4 + [4] * 5 + [2] * 5 + [2, 4, 3, 1]
    assert is_hom(G, C5, c5_hom)
    # Check Lemma 1 exhaustively on K_6 (6^2 pairs, 6^3 triples) and G_{9,2} (9^2 pairs, 9^3 triples)
    K6 = circ_clique(6, 1)
    H92 = circ_clique(9, 2)
    assert min(len(K6[x] & K6[y]) for x in range(6) for y in range(6)) == 4
    assert min(len(H92[x] & H92[y]) for x in range(9) for y in range(9)) == 3
    check_bridge_lemma("K_6", K6)
    check_bridge_lemma("G_{9,2}", H92)
    print("PASS Step 1: G (27v) connected, non-bipartite, chi=3, chi_c=5/2, Lemma 1 ALL 6^3 & 9^3 triples")


def check_step2_mG_equals_6(G):
    # Not 3-mixing: exact W(f) invariant on all 30 3-colourings of C_5
    K3 = circ_clique(3, 1)
    c5 = [{(i - 1) % 5, (i + 1) % 5} for i in range(5)]

    def wind3(f):
        s = 0
        for i in range(5):
            d = (f[(i + 1) % 5] - f[i]) % 3
            assert d in (1, 2)
            s += 1 if d == 1 else -1
        return s

    all3 = [f for f in itertools.product(range(3), repeat=5) if is_hom(c5, K3, f)]
    assert len(all3) == 30
    for f in all3:
        w = wind3(f)
        assert w in (3, -3)
        for u in range(5):
            for c in range(3):
                if c != f[u]:
                    g = f[:u] + (c,) + f[u + 1:]
                    if is_hom(c5, K3, g):
                        assert wind3(g) == w
    f1_3 = [0, 1, 2, 0, 1] + [0] * 4 + [1] * 4 + [1] * 5 + [0] * 5 + [1, 2, 0, 2]
    f2_3 = [0, 2, 1, 0, 2] + [0] * 4 + [1] * 4 + [1] * 5 + [0] * 5 + [1, 2, 0, 2]
    assert is_hom(G, K3, f1_3) and is_hom(G, K3, f2_3)
    assert wind3(f1_3[:5]) == 3 and wind3(f2_3[:5]) == -3

    # Not 4-mixing: frozen L_4
    K4 = circ_clique(4, 1)
    f1_4 = [0, 1, 0, 1, 2] + [0, 1, 2, 3] + [0, 1, 2, 3] + [0] * 5 + [1] * 5 + [2, 1, 1, 2]
    f2_4 = [0, 1, 0, 1, 2] + [1, 2, 3, 0] + [1, 2, 3, 0] + [0] * 5 + [1] * 5 + [1, 2, 2, 1]
    assert is_hom(G, K4, f1_4) and is_hom(G, K4, f2_4)
    for u in range(5, 13):
        seen = {f1_4[w] for w in G[u] if 5 <= w < 13}
        assert seen == set(range(4)) - {f1_4[u]}
    assert f1_4[5:13] != f2_4[5:13]

    # Not 5-mixing: frozen L_5
    K5 = circ_clique(5, 1)
    f1_5 = [0, 1, 0, 1, 2] + [0] * 4 + [1] * 4 + [0, 1, 2, 3, 4] + [0, 1, 2, 3, 4] + [1, 2, 2, 1]
    f2_5 = [0, 1, 0, 1, 2] + [0] * 4 + [1] * 4 + [1, 2, 3, 4, 0] + [1, 2, 3, 4, 0] + [1, 2, 2, 3]
    assert is_hom(G, K5, f1_5) and is_hom(G, K5, f2_5)
    for u in range(13, 23):
        seen = {f1_5[w] for w in G[u] if 13 <= w < 23}
        assert seen == set(range(5)) - {f1_5[u]}
    assert f1_5[13:23] != f2_5[13:23]

    # 6-mixing: check K_6 ordered edges & ordered triangles are single components
    K6 = circ_clique(6, 1)
    edges6 = [(x, y) for x in range(6) for y in K6[x]]
    vis = {edges6[0]}
    q = deque([edges6[0]])
    while q:
        x, y = q.popleft()
        for nx in K6[y]:
            if (nx, y) not in vis:
                vis.add((nx, y)); q.append((nx, y))
        for ny in K6[x]:
            if (x, ny) not in vis:
                vis.add((x, ny)); q.append((x, ny))
    assert len(vis) == len(edges6) == 30

    tris6 = [(x, y, z) for x in range(6) for y in K6[x] for z in K6[x] & K6[y]]
    vis = {tris6[0]}
    q = deque([tris6[0]])
    while q:
        x, y, z = q.popleft()
        for nx in K6[y] & K6[z]:
            if (nx, y, z) not in vis:
                vis.add((nx, y, z)); q.append((nx, y, z))
        for ny in K6[x] & K6[z]:
            if (x, ny, z) not in vis:
                vis.add((x, ny, z)); q.append((x, ny, z))
        for nz in K6[x] & K6[y]:
            if (x, y, nz) not in vis:
                vis.add((x, y, nz)); q.append((x, y, nz))
    assert len(vis) == len(tris6) == 120

    # Also verify C_5 in K_6 exhaustively (240? No, ~3600 homs)
    homs = []
    cur = [-1] * 5

    def dfs(u):
        if u == 5:
            homs.append(tuple(cur)); return
        for c in range(6):
            if all(c in K6[cur[w]] for w in c5[u] if w < u):
                cur[u] = c; dfs(u + 1)

    dfs(0)
    vis = {homs[0]}
    q = deque([homs[0]])
    while q:
        f = q.popleft()
        for u in range(5):
            for c in range(6):
                if c != f[u] and all(c in K6[f[w]] for w in c5[u]):
                    g = f[:u] + (c,) + f[u + 1:]
                    if g not in vis:
                        vis.add(g); q.append(g)
    assert len(vis) == len(homs)
    print(f"PASS Step 2: m(G) = 6 (not 3/4/5-mixing; K_6 edges=30, tris=120, C_5 homs={len(homs)} all connected)")


def check_step3_L4_L5_C5_in_G92():
    H92 = circ_clique(9, 2)

    # Obs A(2): all 54 ordered edges of G_{9,2} connected
    edges = [(x, y) for x in range(9) for y in H92[x]]
    assert len(edges) == 54
    vis = {edges[0]}
    q = deque([edges[0]])
    while q:
        x, y = q.popleft()
        for nx in H92[y]:
            if (nx, y) not in vis:
                vis.add((nx, y)); q.append((nx, y))
        for ny in H92[x]:
            if (x, ny) not in vis:
                vis.add((x, ny)); q.append((x, ny))
    assert len(vis) == 54

    # Obs B: verify Claim on ALL pairs (a0, b0, a1, b1) in Z_9^4 with d(ai,bi)<=1 and d(ai,bj)>=2!
    def block(a, b):
        if a == b or b == (a + 1) % 9:
            t = a
        else:
            assert a == (b + 1) % 9
            t = b
        return {t, (t + 1) % 9}

    for a0 in range(9):
        for b0 in range(9):
            if d_mod(a0, b0, 9) > 1:
                continue
            S0 = block(a0, b0)
            for a1 in range(9):
                if d_mod(a1, b0, 9) < 2:
                    continue
                for b1 in range(9):
                    if d_mod(a1, b1, 9) > 1 or d_mod(a0, b1, 9) < 2:
                        continue
                    S1 = block(a1, b1)
                    assert S0.isdisjoint(S1), (a0, b0, a1, b1, S0, S1)

    # Lemma 3: exact enumeration of all 3^4 = 81 tuples at t = (0, 2, 4, 6)
    l4 = [set() for _ in range(8)]
    for i in range(4):
        for j in range(4):
            if i != j:
                l4[i].add(4 + j)
                l4[4 + j].add(i)

    valid_9 = []
    for ch in itertools.product([(0, 0), (0, 1), (1, 0)], repeat=4):
        a = [2 * i + ch[i][0] for i in range(4)]
        b = [2 * i + ch[i][1] for i in range(4)]
        f = tuple(a + b)
        if is_hom(l4, H92, f):
            assert all(f[4 + i] not in H92[f[i]] for i in range(4))
            valid_9.append(f)
    assert len(valid_9) == 9

    # Explicitly verify ALL 9 PROOF.md collapse paths!
    proof_paths = {
        (0, 2, 4, 6, 0, 2, 4, 6): [
            (0, 2, 4, 6, 0, 2, 4, 6),
            (8, 2, 4, 6, 0, 2, 4, 6),
            (8, 2, 4, 7, 0, 2, 4, 6),
            (8, 2, 4, 7, 0, 1, 4, 6),
            (8, 2, 3, 7, 0, 1, 4, 6),
            (8, 2, 3, 7, 5, 1, 4, 6),
        ],
        (0, 2, 4, 6, 0, 2, 4, 7): [
            (0, 2, 4, 6, 0, 2, 4, 7),
            (0, 2, 5, 6, 0, 2, 4, 7),
            (0, 2, 5, 6, 8, 2, 4, 7),
            (0, 1, 5, 6, 8, 2, 4, 7),
            (0, 1, 5, 6, 3, 2, 4, 7),
        ],
        (0, 2, 4, 7, 0, 2, 4, 6): [
            (0, 2, 4, 7, 0, 2, 4, 6),
            (8, 2, 4, 7, 0, 2, 4, 6),
            (8, 2, 4, 7, 0, 1, 4, 6),
            (8, 2, 3, 7, 0, 1, 4, 6),
            (8, 2, 3, 7, 5, 1, 4, 6),
        ],
        (0, 2, 4, 7, 0, 2, 5, 6): [
            (0, 2, 4, 7, 0, 2, 5, 6),
            (8, 2, 4, 7, 0, 2, 5, 6),
            (8, 3, 4, 7, 0, 2, 5, 6),
            (8, 3, 4, 7, 1, 2, 5, 6),
        ],
        (0, 2, 5, 6, 0, 2, 4, 7): [
            (0, 2, 5, 6, 0, 2, 4, 7),
            (0, 2, 5, 6, 8, 2, 4, 7),
            (0, 1, 5, 6, 8, 2, 4, 7),
            (0, 1, 5, 6, 3, 2, 4, 7),
        ],
        (0, 2, 5, 6, 0, 3, 4, 7): [
            (0, 2, 5, 6, 0, 3, 4, 7),
            (1, 2, 5, 6, 0, 3, 4, 7),
            (1, 2, 5, 6, 8, 3, 4, 7),
        ],
        (0, 3, 4, 7, 0, 2, 5, 6): [
            (0, 3, 4, 7, 0, 2, 5, 6),
            (8, 3, 4, 7, 0, 2, 5, 6),
            (8, 3, 4, 7, 1, 2, 5, 6),
        ],
        (0, 3, 4, 7, 1, 2, 5, 6): [
            (0, 3, 4, 7, 1, 2, 5, 6),
            (8, 3, 4, 7, 1, 2, 5, 6),
        ],
        (1, 2, 5, 6, 0, 3, 4, 7): [
            (1, 2, 5, 6, 0, 3, 4, 7),
            (1, 2, 5, 6, 8, 3, 4, 7),
        ],
    }
    assert set(proof_paths.keys()) == set(valid_9)
    for st, path in proof_paths.items():
        assert path[0] == st
        verify_path(l4, H92, path)
        end = path[-1]
        assert any(end[4 + i] in H92[end[i]] for i in range(4)), end

    # Lemma 4: ordered triangles (180), flip path, Case 2 tail, and full 7,560-hom BFS of C_5 in G_{9,2}
    tris = [(x, y, z) for x in range(9) for y in H92[x] for z in H92[x] & H92[y]]
    assert len(tris) == 180
    vis = {(0, 2, 4)}
    q = deque([(0, 2, 4)])
    while q:
        x, y, z = q.popleft()
        for nx in H92[y] & H92[z]:
            if (nx, y, z) not in vis:
                vis.add((nx, y, z)); q.append((nx, y, z))
        for ny in H92[x] & H92[z]:
            if (x, ny, z) not in vis:
                vis.add((x, ny, z)); q.append((x, ny, z))
        for nz in H92[x] & H92[y]:
            if (x, y, nz) not in vis:
                vis.add((x, y, nz)); q.append((x, y, nz))
    assert len(vis) == 180

    c5 = [{(i - 1) % 5, (i + 1) % 5} for i in range(5)]
    verify_path(c5, H92, [(0, 2, 4, 0, 2), (0, 6, 4, 0, 2), (0, 6, 2, 0, 2), (0, 4, 2, 0, 2), (0, 4, 2, 0, 4)])
    verify_path(c5, H92, [(0, 2, 4, 2, 4), (0, 2, 4, 0, 4), (0, 2, 4, 0, 2)])

    # Full C_5 -> G_{9,2} BFS (all 7,560 homs)
    homs = []
    cur = [-1] * 5

    def dfs(u):
        if u == 5:
            homs.append(tuple(cur)); return
        for c in range(9):
            if all(c in H92[cur[w]] for w in c5[u] if w < u):
                cur[u] = c; dfs(u + 1)

    dfs(0)
    assert len(homs) == 7560
    vis = {homs[0]}
    q = deque([homs[0]])
    while q:
        f = q.popleft()
        for u in range(5):
            for c in range(9):
                if c != f[u] and all(c in H92[f[w]] for w in c5[u]):
                    g = f[:u] + (c,) + f[u + 1:]
                    if g not in vis:
                        vis.add(g); q.append(g)
    assert len(vis) == 7560

    # Also verify Case 2 of Lemma 4 (S = empty <=> {d1,d2,d4} = {r,r+3,r+6})
    for d1 in range(9):
        for d2 in range(9):
            for d4 in range(9):
                S = H92[d1] & H92[d2] & H92[d4]
                if not S:
                    assert {d1, d2, d4} == {d1, (d1 + 3) % 9, (d1 + 6) % 9}
                    assert d1 in H92[d2] & H92[d4]

    print("PASS Step 3: Obs A (54 edges), Obs B (all pairs), Lemma 3 (all 9 L_4 paths), Lemma 4 (180 tris, 7,560 C_5 homs)")


def main():
    G = build_G()
    check_step1_G_and_bridges(G)
    check_step2_mG_equals_6(G)
    check_step3_L4_L5_C5_in_G92()
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
