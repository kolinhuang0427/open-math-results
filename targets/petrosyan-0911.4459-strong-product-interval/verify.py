"""Pure-stdlib zero-float verification for targets/petrosyan-0911.4459-strong-product-interval.

Verifies:
1. K_3 is simple, connected, 2-regular, and not 2-edge-colorable (hence not in N).
2. P_10 (Petersen graph) is simple, connected, 3-regular, and not 3-edge-colorable
   (exhaustive pruned backtracking; also verifies the outer/inner 5-cycle spoke
   non-adjacency in Lemma 3), hence not in N.
3. K_3 [x] P_10 is simple, connected, 30 vertices, 165 edges, and 11-regular.
4. The 11 explicit edge sets M_1..M_11 are pairwise edge-disjoint perfect matchings
   of size 15 covering all 165 edges of K_3 [x] P_10, so every color 1..11 is used
   and every vertex has incident color set exactly {1, 2, ..., 11}.
"""

K3_VERTS = (0, 1, 2)
K3_EDGES = ((0, 1), (1, 2), (0, 2))

P10_VERTS = tuple(range(10))
P10_EDGES = (
    # Outer 5-cycle
    (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
    # Spokes
    (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    # Inner 5-cycle
    (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
)

# Explicit 11-edge-coloring of K_3 [x] P_10: vertex (u, v) encoded as 10 * u + v (u in 0..2, v in 0..9).
MATCHINGS = {
    1: ((0, 1), (2, 11), (3, 24), (4, 14), (5, 20), (6, 8), (7, 19), (9, 17), (10, 15), (12, 22), (13, 23), (16, 28), (18, 25), (21, 26), (27, 29)),
    2: ((0, 4), (1, 2), (3, 23), (5, 17), (6, 9), (7, 22), (8, 13), (10, 11), (12, 27), (14, 19), (15, 18), (16, 21), (20, 24), (25, 28), (26, 29)),
    3: ((0, 5), (1, 10), (2, 7), (3, 4), (6, 11), (8, 16), (9, 19), (12, 21), (13, 14), (15, 20), (17, 22), (18, 23), (24, 29), (25, 27), (26, 28)),
    4: ((0, 10), (1, 20), (2, 3), (4, 9), (5, 25), (6, 26), (7, 17), (8, 18), (11, 16), (12, 13), (14, 24), (15, 27), (19, 29), (21, 22), (23, 28)),
    5: ((0, 11), (1, 6), (2, 12), (3, 13), (4, 20), (5, 15), (7, 25), (8, 28), (9, 24), (10, 21), (14, 23), (16, 18), (17, 29), (19, 26), (22, 27)),
    6: ((0, 14), (1, 22), (2, 13), (3, 18), (4, 29), (5, 10), (6, 21), (7, 27), (8, 23), (9, 16), (11, 26), (12, 17), (15, 28), (19, 24), (20, 25)),
    7: ((0, 15), (1, 16), (2, 23), (3, 8), (4, 24), (5, 18), (6, 28), (7, 12), (9, 26), (10, 20), (11, 21), (13, 22), (14, 29), (17, 25), (19, 27)),
    8: ((0, 20), (1, 21), (2, 27), (3, 28), (4, 10), (5, 8), (6, 16), (7, 29), (9, 14), (11, 12), (13, 24), (15, 25), (17, 19), (18, 26), (22, 23)),
    9: ((0, 21), (1, 12), (2, 22), (3, 14), (4, 19), (5, 7), (6, 18), (8, 26), (9, 27), (10, 25), (11, 20), (13, 28), (15, 17), (16, 29), (23, 24)),
    10: ((0, 24), (1, 11), (2, 17), (3, 22), (4, 13), (5, 27), (6, 19), (7, 15), (8, 25), (9, 29), (10, 14), (12, 23), (16, 26), (18, 28), (20, 21)),
    11: ((0, 25), (1, 26), (2, 21), (3, 12), (4, 23), (5, 28), (6, 29), (7, 9), (8, 15), (10, 24), (11, 22), (13, 18), (14, 20), (16, 19), (17, 27)),
}


def norm_edge(a, b):
    return (a, b) if a < b else (b, a)


def check_simple_connected_regular(verts, edges, expected_deg):
    vset = set(verts)
    assert len(vset) == len(verts)
    eset = set()
    adj = {v: [] for v in verts}
    for a, b in edges:
        assert a in vset and b in vset and a != b
        e = norm_edge(a, b)
        assert e not in eset, f"duplicate edge {e}"
        eset.add(e)
        adj[a].append(b)
        adj[b].append(a)
    for v in verts:
        assert len(adj[v]) == expected_deg, (v, len(adj[v]), expected_deg)
    seen = {verts[0]}
    queue = [verts[0]]
    qi = 0
    while qi < len(queue):
        cur = queue[qi]
        qi += 1
        for nxt in adj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    assert len(seen) == len(verts), "graph not connected"
    return eset


def has_proper_k_edge_coloring(verts, edges, k):
    """Exact backtracking search with symmetry breaking on vertex 0."""
    used = {v: set() for v in verts}
    # Fix edges incident to verts[0] to colors 0, 1, ..., deg-1
    m = len(edges)
    fixed = {}
    nxt_c = 0
    for idx, (a, b) in enumerate(edges):
        if a == verts[0] or b == verts[0]:
            if nxt_c >= k:
                return False
            fixed[idx] = nxt_c
            used[a].add(nxt_c)
            used[b].add(nxt_c)
            nxt_c += 1
    rem = [idx for idx in range(m) if idx not in fixed]

    def bt(pos):
        if pos == len(rem):
            return True
        idx = rem[pos]
        a, b = edges[idx]
        for c in range(k):
            if c not in used[a] and c not in used[b]:
                used[a].add(c)
                used[b].add(c)
                if bt(pos + 1):
                    return True
                used[a].remove(c)
                used[b].remove(c)
        return False

    return bt(0)


def main():
    k3_eset = check_simple_connected_regular(K3_VERTS, K3_EDGES, 2)
    assert not has_proper_k_edge_coloring(K3_VERTS, K3_EDGES, 2)
    print("PASS: K_3 is simple, connected, 2-regular, chi'(K_3) > 2 (hence not in N)")

    p10_eset = check_simple_connected_regular(P10_VERTS, P10_EDGES, 3)
    assert len(p10_eset) == 15
    # Verify Lemma 3 inner-cycle non-adjacency explicitly
    for a in range(5):
        v1 = 5 + a
        v2 = 5 + ((a + 1) % 5)
        assert norm_edge(v1, v2) not in p10_eset
    assert not has_proper_k_edge_coloring(P10_VERTS, P10_EDGES, 3)
    print("PASS: P_10 is simple, connected, 3-regular, chi'(P_10) > 3 (hence not in N)")

    # Build strong product K_3 [x] P_10 directly from the definition
    prod_verts = tuple(range(30))
    prod_edges = []
    for x in prod_verts:
        u1, v1 = x // 10, x % 10
        for y in range(x + 1, 30):
            u2, v2 = y // 10, y % 10
            e_g = norm_edge(u1, u2) in k3_eset
            e_h = norm_edge(v1, v2) in p10_eset
            if (e_g and e_h) or (u1 == u2 and e_h) or (v1 == v2 and e_g):
                prod_edges.append((x, y))
    prod_eset = check_simple_connected_regular(prod_verts, prod_edges, 11)
    assert len(prod_eset) == 165
    print("PASS: K_3 [x] P_10 is simple, connected, 30 vertices, 165 edges, 11-regular")

    # Verify the explicit 11-edge-coloring (interval 11-coloring)
    assert sorted(MATCHINGS.keys()) == list(range(1, 12))
    edge_color = {}
    incident_colors = {v: set() for v in prod_verts}
    for c in range(1, 12):
        ms = MATCHINGS[c]
        assert len(ms) == 15
        covered = set()
        for a, b in ms:
            e = norm_edge(a, b)
            assert e in prod_eset, f"non-edge {e} in color {c}"
            assert e not in edge_color, f"edge {e} colored twice"
            assert a not in covered and b not in covered, f"vertex clash in color {c}"
            covered.add(a)
            covered.add(b)
            edge_color[e] = c
            incident_colors[a].add(c)
            incident_colors[b].add(c)
        assert covered == set(prod_verts)
    assert set(edge_color.keys()) == prod_eset
    full_interval = set(range(1, 12))
    for v in prod_verts:
        assert incident_colors[v] == full_interval
    print("PASS: M_1..M_11 form an interval 11-coloring of K_3 [x] P_10 (w = 11, all 165 edges covered)")

    # Sanity check Lemma 1 mod-r argument on r=11
    for offset in range(1, 20):
        mods = {(offset + i) % 11 for i in range(11)}
        assert mods == set(range(11))
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
