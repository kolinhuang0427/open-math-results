"""Independent from-scratch pure-int verifier for fotakis-spirakis-tr98-031-clique-partition-hc.

ZERO floating point. Checks:
1. G_11 simplicity, clique partition, inter-clique H_11, and exact unique HC.
2. Exhaustive minimality: ALL canonical proper k-colorings of C_{2k-1} for k=2,3,4,5
   (confirming every one has a second HC using an intra-clique edge), and uniqueness
   of G_11 up to dihedral symmetry & color relabeling at k=6 (C_11)!
3. Theorem 2: dead-vertex subdivision for k=6,7,8 (|V|=2k-1, exact unique HC).
4. Lemma 3: exact graph isomorphism F_9 U {u,w} ~= G_11 AND direct enumeration of
   all spanning cross-pairing 2-path subgraphs of F_9.
5. Theorem 3: G^(m) for m=1,2,3 (|V|=9m+2, k=4m+2, exact unique HC, 0 intra-clique edges),
   plus |V|=2k subdivision at k=10,11,12.
"""


def build_from_cliques(n: int, cycle: list, cliques: list):
    """Build simple graph E(cycle) U union K(C_r)."""
    color = [-1] * n
    for r, C in enumerate(cliques):
        assert len(C) >= 1
        for v in C:
            assert 0 <= v < n and color[v] == -1
            color[v] = r
    assert all(c != -1 for c in color)
    adj = [set() for _ in range(n)]
    edges = set()
    # Cycle edges (must be inter-clique)
    for i in range(n):
        u, v = cycle[i], cycle[(i + 1) % n]
        assert u != v and color[u] != color[v]
        e = (u, v) if u < v else (v, u)
        assert e not in edges
        edges.add(e)
        adj[u].add(v)
        adj[v].add(u)
    # Intra-clique edges (must be disjoint from cycle edges)
    for C in cliques:
        for i in range(len(C)):
            for j in range(i + 1, len(C)):
                u, v = C[i], C[j]
                e = (u, v) if u < v else (v, u)
                assert e not in edges
                edges.add(e)
                adj[u].add(v)
                adj[v].add(u)
    return adj, edges, color


def count_hcs(n: int, adj: list, limit: int = 2) -> list:
    """Exact backtracking enumeration of Hamiltonian cycles (canonicalized), up to `limit`."""
    found = []
    used = [False] * n
    used[0] = True
    path = [0]

    def dfs(u: int):
        if len(found) >= limit:
            return
        if len(path) == n:
            if 0 in adj[u]:
                # Canonicalize direction so path[1] < path[-1]
                if path[1] < path[-1]:
                    found.append(tuple(path))
            return
        # Prune: if any unvisited vertex has < 2 available neighbors (or endpoint?), skip
        # (light pruning: if degree-2 vertex already reached, standard)
        for v in adj[u]:
            if not used[v]:
                used[v] = True
                path.append(v)
                dfs(v)
                path.pop()
                used[v] = False
                if len(found) >= limit:
                    return

    dfs(0)
    return found


def has_second_hc(n: int, adj: list, known_cycle_edges: set) -> bool:
    """Fast exact check whether graph has any HC other than known cycle."""
    # Since known cycle is unique iff count_hcs(..., limit=2) == 1
    return len(count_hcs(n, adj, limit=2)) >= 2


def canonical_dihedral_coloring(col: tuple) -> tuple:
    n = len(col)
    best = None
    for shift in range(n):
        for step in (1, -1):
            seq = [col[(shift + step * i) % n] for i in range(n)]
            mp = {}
            norm = []
            nxt = 0
            for c in seq:
                if c not in mp:
                    mp[c] = nxt
                    nxt += 1
                norm.append(mp[c])
            t = tuple(norm)
            if best is None or t < best:
                best = t
    return best


def gen_surjective_proper_colorings(n: int, k: int) -> list:
    """All canonical (restricted-growth) proper k-colorings of C_n."""
    # Fix vertex 0 color 0; generate restricted-growth strings using all colors 0..k-1
    res = []
    col = [0] * n

    def dfs(i: int, max_used: int):
        # Need remaining (n - i) slots >= remaining unused colors (k - 1 - max_used)
        if n - i < (k - 1 - max_used):
            return
        if i == n:
            if max_used == k - 1 and col[n - 1] != col[0]:
                res.append(tuple(col))
            return
        upper = min(k - 1, max_used + 1)
        for c in range(upper + 1):
            if c == col[i - 1]:
                continue
            col[i] = c
            dfs(i + 1, max(max_used, c))

    dfs(1, 0)
    return res


def test_g11_and_minimality() -> None:
    cliques_11 = [[0, 2], [1, 5, 8], [3, 7], [4], [6, 10], [9]]
    cycle_11 = list(range(11))
    adj11, edges11, _ = build_from_cliques(11, cycle_11, cliques_11)
    assert len(edges11) == 17
    hcs = count_hcs(11, adj11, limit=5)
    assert hcs == [tuple(range(11))]
    print("  [OK] G_11: 11 vertices, 17 edges, 6 cliques, UNIQUE HC = H_11 (0 intra-clique edges)")

    # Exhaustive minimality for k = 2, 3, 4, 5 and uniqueness at k = 6
    for k in (2, 3, 4, 5, 6):
        n = 2 * k - 1
        rgs = gen_surjective_proper_colorings(n, k)
        # Canonicalize under dihedral group of C_n
        canon_set = {canonical_dihedral_coloring(c) for c in rgs}
        bad = []
        for col in sorted(canon_set):
            cliques = [[] for _ in range(k)]
            for v, c in enumerate(col):
                cliques[c].append(v)
            adj, edges, _ = build_from_cliques(n, list(range(n)), cliques)
            if not has_second_hc(n, adj, edges):
                bad.append(col)
        if k <= 5:
            assert len(bad) == 0, f"Unexpected counterexample at k={k}: {bad}"
            print(f"  [OK] k={k}, n={n}: {len(rgs)} RGS ({len(canon_set)} dihedral-canon) — 0 counterexamples")
        else:
            assert len(bad) == 1
            g11_col = canonical_dihedral_coloring((0, 1, 0, 2, 3, 1, 4, 2, 1, 5, 4))
            assert bad[0] == g11_col
            print(f"  [OK] k=6, n=11: {len(rgs)} RGS ({len(canon_set)} dihedral-canon) — G_11 is UNIQUE minimal counterexample!")


def dead_vertex_subdivide(n: int, cycle: list, cliques: list, s_v: int, u_v: int, a_idx: int):
    # Ensure {s_v} is singleton clique and s_v, u_v not in cliques[a_idx]
    assert s_v not in cliques[a_idx] and u_v not in cliques[a_idx]
    assert any(C == [s_v] for C in cliques)
    d_v, sp_v = n, n + 1
    new_cliques = [list(C) for C in cliques]
    new_cliques[a_idx].append(d_v)
    new_cliques.append([sp_v])
    # Replace edge (s_v, u_v) in cycle with s_v - d_v - sp_v - u_v
    new_cycle = []
    replaced = False
    for i in range(n):
        x, y = cycle[i], cycle[(i + 1) % n]
        new_cycle.append(x)
        if x == s_v and y == u_v:
            new_cycle.extend([d_v, sp_v])
            replaced = True
        elif x == u_v and y == s_v:
            new_cycle.extend([sp_v, d_v])
            replaced = True
    assert replaced
    return n + 2, new_cycle, new_cliques, sp_v


def test_theorem2_and_lemma3_and_theorem3() -> None:
    # Theorem 2: k = 6, 7, 8
    n, cyc, cliq = 11, list(range(11)), [[0, 2], [1, 5, 8], [3, 7], [4], [6, 10], [9]]
    cur_s = 4
    for k in (7, 8):
        n, cyc, cliq, cur_s = dead_vertex_subdivide(n, cyc, cliq, cur_s, 5, 0)
        assert n == 2 * k - 1 and len(cliq) == k
        adj, _, _ = build_from_cliques(n, cyc, cliq)
        hcs = count_hcs(n, adj, limit=2)
        assert len(hcs) == 1
    print("  [OK] Theorem 2 dead-vertex subdivision verified (unique HC for k=7, n=13 and k=8, n=15)")

    # Lemma 3: exact isomorphism F_9 U {u, w} ~= G_11 + direct 2-path check on F_9
    D = [[0, 2], [1, 4, 7], [3, 6], [5, 8]]
    P_top = [4, 5, 6, 7]
    P_bot = [3, 2, 1, 0, 8]
    f9_edges = set()
    for C in D:
        for i in range(len(C)):
            for j in range(i + 1, len(C)):
                u, v = C[i], C[j]
                f9_edges.add((u, v) if u < v else (v, u))
    for P in (P_top, P_bot):
        for i in range(len(P) - 1):
            u, v = P[i], P[i + 1]
            e = (u, v) if u < v else (v, u)
            assert e not in f9_edges
            f9_edges.add(e)
    # Check isomorphism phi onto G_11
    u_v, w_v = 9, 10
    f9_ext = set(f9_edges) | {(3, u_v), (4, u_v), (7, w_v), (8, w_v)}
    phi = {0: 0, 1: 1, 2: 2, 3: 3, u_v: 4, 4: 5, 5: 6, 6: 7, 7: 8, w_v: 9, 8: 10}
    mapped = {tuple(sorted((phi[a], phi[b]))) for a, b in f9_ext}
    _, edges11, _ = build_from_cliques(11, list(range(11)), [[0, 2], [1, 5, 8], [3, 7], [4], [6, 10], [9]])
    assert mapped == edges11

    # Direct spanning cross-pairing 2-path check in F_9
    f9_adj = [set() for _ in range(9)]
    for a, b in f9_edges:
        f9_adj[a].add(b)
        f9_adj[b].add(a)
    expected_S = {tuple(sorted((P[i], P[i + 1]))) for P in (P_top, P_bot) for i in range(len(P) - 1)}
    cross_sols = []
    for end3, end4 in ((8, 7), (7, 8)):
        # Find simple path from 3 to end3, then simple path from 4 to end4 covering remaining vertices
        used = [False] * 9
        used[3] = True
        p1 = [3]

        def dfs1(x):
            if x == end3:
                if used[4] or used[end4]:
                    return
                used[4] = True
                p2 = [4]

                def dfs2(y):
                    if y == end4:
                        if all(used):
                            es = {tuple(sorted((p1[i], p1[i + 1]))) for i in range(len(p1) - 1)} | \
                                 {tuple(sorted((p2[i], p2[i + 1]))) for i in range(len(p2) - 1)}
                            cross_sols.append(es)
                        return
                    for z in f9_adj[y]:
                        if not used[z]:
                            used[z] = True
                            p2.append(z)
                            dfs2(z)
                            p2.pop()
                            used[z] = False

                dfs2(4)
                used[4] = False
                return
            for z in f9_adj[x]:
                if not used[z] and z != 4 and z != end4:
                    used[z] = True
                    p1.append(z)
                    dfs1(z)
                    p1.pop()
                    used[z] = False

        dfs1(3)
    assert cross_sols == [expected_S]
    print("  [OK] Lemma 3: exact isomorphism F_9 U {u,w} ~= G_11 & unique cross-pairing 2-path span")

    # Theorem 3: G^(m) for m = 1, 2, 3 (and |V|=2k subdivision at k=10, 11)
    for m in (1, 2, 3):
        nv = 9 * m + 2
        k = 4 * m + 2
        sL, sR = 9 * m, 9 * m + 1
        cliques = [[sL], [sR]]
        for i in range(m):
            base = 9 * i
            for C in D:
                cliques.append([base + v for v in C])
        # Build H^(m)
        cyc = [sL]
        for i in range(m):
            cyc.extend([9 * i + v for v in P_top])
        cyc.append(sR)
        for i in range(m - 1, -1, -1):
            cyc.extend([9 * i + v for v in reversed(P_bot)])
        assert len(cyc) == nv and len(set(cyc)) == nv
        adj, _, _ = build_from_cliques(nv, cyc, cliques)
        hcs = count_hcs(nv, adj, limit=2)
        assert len(hcs) == 1
        assert nv == 2 * (k - 1) + m
        print(f"  [OK] Theorem 3 G^({m}): k={k}, |V|={nv} (= 2(k-1)+{m}), UNIQUE inter-clique HC")
        if m == 2:
            # Verify |V| = 2k corollary at k = 10, 11, 12
            ns, cycs, cliqs, cs = nv, cyc, cliques, sL
            for kk in (11, 12):
                ns, cycs, cliqs, cs = dead_vertex_subdivide(ns, cycs, cliqs, cs, 4, 2)
                assert ns == 2 * kk and len(cliqs) == kk
                adjs, _, _ = build_from_cliques(ns, cycs, cliqs)
                assert len(count_hcs(ns, adjs, limit=2)) == 1
            print("  [OK] Theorem 3 Corollary: |V|=2k counterexamples verified unique HC for k=10,11,12")


def main() -> None:
    print("Independent pure-int verifier: fotakis-spirakis-tr98-031-clique-partition-hc")
    test_g11_and_minimality()
    test_theorem2_and_lemma3_and_theorem3()
    print("PASS")


if __name__ == "__main__":
    main()
