#!/usr/bin/env python3
"""Exact zero-float verifier for the disproof of ECCC TR98-031 (1998) Conjecture 12.

Checks:
1. Exact brute-force verification (ZERO pruning shortcuts) that G_11 (k=6, n=11=2k-1)
   is a valid simple graph partitioned into 6 cliques whose UNIQUE Hamiltonian cycle
   is H_11, using 0 intra-clique edges and 11 inter-clique edges.
2. Exact exhaustive verification that Conjecture 12 HOLDS for all 2 <= k <= 5
   (all canonical proper k-colorings of C_{2k-1}: 0, 5, 70, 1407 colorings).
3. Exact verification of the dead-vertex subdivision family (Theorem 2) for k=6..10
   on n=2k-1 vertices.
4. Exact verification of the F_9 2-edge-cut chain G^(m) (Theorem 3) for m=1,2,3
   (k=6,10,14; n=11,20,29 = (9/4)k - 5/2), including m=2 (k=10, n=20=2k) and
   subdivided n=2k counterexamples for k=10..12.
5. Exact verification of Lemma 3 (portal rigidity of F_9: all spanning 2-path covers
   cross-pairing {3,4} with {7,8} reduce to {P_top, P_bot}) and isomorphism F_9+{u,w} ~= G_11.
"""

import sys


def build_graph(n: int, cliques: list[list[int]], H_cycle: list[int]) -> tuple[list[set[int]], set[tuple[int, int]], set[tuple[int, int]]]:
    """Validate clique partition and inter-clique Hamiltonian cycle; return adjacency + edge sets."""
    seen: set[int] = set()
    col: dict[int, int] = {}
    for cid, cl in enumerate(cliques):
        assert len(cl) >= 1, f"Empty clique {cid}"
        for v in cl:
            assert 0 <= v < n, f"Vertex {v} out of range"
            assert v not in seen, f"Duplicate vertex {v}"
            seen.add(v)
            col[v] = cid
    assert len(seen) == n, "Cliques do not partition V"

    assert len(H_cycle) == n and set(H_cycle) == set(range(n)), "H_cycle is not a spanning cycle"

    inter_edges: set[tuple[int, int]] = set()
    intra_edges: set[tuple[int, int]] = set()
    adj: list[set[int]] = [set() for _ in range(n)]

    for i in range(n):
        u, v = H_cycle[i], H_cycle[(i + 1) % n]
        assert col[u] != col[v], f"H_cycle edge {(u, v)} is intra-clique!"
        e = (u, v) if u < v else (v, u)
        inter_edges.add(e)
        adj[u].add(v)
        adj[v].add(u)

    for cl in cliques:
        for i in range(len(cl)):
            for j in range(i + 1, len(cl)):
                u, v = cl[i], cl[j]
                e = (u, v) if u < v else (v, u)
                assert e not in inter_edges, f"Intra-clique edge {e} overlaps H_cycle!"
                intra_edges.add(e)
                adj[u].add(v)
                adj[v].add(u)

    return adj, inter_edges, intra_edges


def all_hamiltonian_cycles_bruteforce(n: int, adj: list[set[int]]) -> list[tuple[int, ...]]:
    """Pure brute-force enumeration of ALL undirected Hamiltonian cycles (no pruning assumptions)."""
    hcs: list[tuple[int, ...]] = []
    vis = [False] * n
    vis[0] = True
    path = [0]

    def dfs(u: int, depth: int) -> None:
        if depth == n - 1:
            if 0 in adj[u] and path[1] < u:
                hcs.append(tuple(path))
            return
        for v in sorted(adj[u]):
            if not vis[v]:
                vis[v] = True
                path.append(v)
                dfs(v, depth + 1)
                path.pop()
                vis[v] = False

    dfs(0, 0)
    return hcs


def count_hcs_exact(n: int, adj: list[set[int]], cap: int = 2) -> int:
    """Exact HC counter using sound iterative degree-2 forced-edge propagation."""
    cur_adj = [set(nbrs) for nbrs in adj]
    changed = True
    while changed:
        changed = False
        forced: list[set[int]] = [set() for _ in range(n)]
        for v in range(n):
            if len(cur_adj[v]) == 2:
                for u in cur_adj[v]:
                    forced[v].add(u)
                    forced[u].add(v)
        for v in range(n):
            if len(forced[v]) == 2 and cur_adj[v] != forced[v]:
                for u in list(cur_adj[v] - forced[v]):
                    cur_adj[v].remove(u)
                    cur_adj[u].remove(v)
                    changed = True

    deg2 = [v for v in range(n) if len(cur_adj[v]) == 2]
    forced = [set() for _ in range(n)]
    for v in deg2:
        for u in cur_adj[v]:
            forced[v].add(u)
            forced[u].add(v)

    s = deg2[0] if deg2 else 0
    nbrs = sorted(cur_adj[s])
    cnt = [0]
    vis = [False] * n
    vis[s] = True

    def dfs(u: int, depth: int, first_v: int) -> None:
        if cnt[0] >= cap:
            return
        if depth == n - 1:
            if s in cur_adj[u] and u > first_v:
                cnt[0] += 1
            return
        f_unvis = [w for w in forced[u] if not vis[w]]
        if len(f_unvis) > 1:
            return
        cands = f_unvis if f_unvis else [w for w in cur_adj[u] if not vis[w]]
        for w in cands:
            vis[w] = True
            dfs(w, depth + 1, first_v)
            vis[w] = False
            if cnt[0] >= cap:
                return

    for v in nbrs:
        if deg2 and v not in forced[s]:
            continue
        vis[v] = True
        dfs(v, 1, v)
        vis[v] = False
        if cnt[0] >= cap:
            break
    return cnt[0]


def verify_g11() -> None:
    """Theorem 1: Pure brute-force verification of G_11 (k=6, n=11)."""
    n = 11
    cliques = [[0, 2], [1, 5, 8], [3, 7], [4], [6, 10], [9]]
    H11 = list(range(11))
    adj, inter_edges, intra_edges = build_graph(n, cliques, H11)
    assert len(cliques) == 6 and n == 2 * len(cliques) - 1
    assert len(inter_edges) == 11 and len(intra_edges) == 6

    hcs = all_hamiltonian_cycles_bruteforce(n, adj)
    assert len(hcs) == 1, f"Expected 1 HC in G_11, found {len(hcs)}: {hcs}"
    assert hcs[0] == tuple(H11), f"Unique HC mismatch: {hcs[0]}"
    # Verify H11 uses 0 intra-clique edges
    hc_edges = {(min(hcs[0][i], hcs[0][(i + 1) % n]), max(hcs[0][i], hcs[0][(i + 1) % n])) for i in range(n)}
    assert len(hc_edges & intra_edges) == 0
    assert hc_edges == inter_edges
    print("[PASS] Theorem 1: G_11 (k=6, n=11=2k-1) brute-force verified: #HC = 1, 0 intra-clique edges")


def verify_minimality_k_le_5() -> None:
    """Theorem 1 minimality: exhaustive check of all proper k-colorings of C_{2k-1} for k=2,3,4,5."""
    expected_counts = {2: 0, 3: 5, 4: 70, 5: 1407}
    for k in [2, 3, 4, 5]:
        n = 2 * k - 1
        col = [0] * n
        tested = [0]

        def enum_col(pos: int, max_used: int, rem: int) -> None:
            if pos == n:
                if col[n - 1] == col[0] or max_used != k - 1:
                    return
                tested[0] += 1
                # Quick 2-opt check for same-direction parallel inter-clique edges
                for i in range(n):
                    i2 = (i + 1) % n
                    for j in range(i + 1, n):
                        j2 = (j + 1) % n
                        if col[i] == col[j] and col[i2] == col[j2]:
                            return
                cliques = [[] for _ in range(k)]
                for v, c in enumerate(col):
                    cliques[c].append(v)
                adj, _, _ = build_graph(n, cliques, list(range(n)))
                hc = count_hcs_exact(n, adj, cap=2)
                assert hc >= 2, f"Unexpected counterexample at k={k}, col={col}"
                return
            if n - pos < rem:
                return
            for c in range(max_used + 1):
                if c == col[pos - 1]:
                    continue
                col[pos] = c
                enum_col(pos + 1, max_used, rem)
            if max_used + 1 < k:
                col[pos] = max_used + 1
                enum_col(pos + 1, max_used + 1, rem - 1)

        col[0] = 0
        enum_col(1, 0, k - 1)
        assert tested[0] == expected_counts[k], f"Count mismatch at k={k}: got {tested[0]}"
        print(f"[PASS] Minimality k={k} (n={n}): all {tested[0]} canonical proper colorings have >= 2 HCs")


def verify_f9_lemma3() -> None:
    """Lemma 3: Verify isomorphism F_9+{u,w} ~= G_11 and portal rigidity of F_9 directly."""
    # F_9 on 0..8
    cliques_f9 = [[0, 2], [1, 4, 7], [3, 6], [5, 8]]
    p_top = [(4, 5), (5, 6), (6, 7)]
    p_bot = [(3, 2), (2, 1), (1, 0), (0, 8)]
    adj_f9: list[set[int]] = [set() for _ in range(9)]
    for u, v in p_top + p_bot:
        adj_f9[u].add(v)
        adj_f9[v].add(u)
    for cl in cliques_f9:
        for i in range(len(cl)):
            for j in range(i + 1, len(cl)):
                u, v = cl[i], cl[j]
                adj_f9[u].add(v)
                adj_f9[v].add(u)

    # Check isomorphism phi: V(F_9) U {u=9, w=10} -> V(G_11)
    phi = {0: 0, 1: 1, 2: 2, 3: 3, 9: 4, 4: 5, 5: 6, 6: 7, 7: 8, 10: 9, 8: 10}
    edges_ext = set()
    for u in range(9):
        for v in adj_f9[u]:
            if u < v:
                edges_ext.add((u, v))
    for u, v in [(3, 9), (4, 9), (7, 10), (8, 10)]:
        edges_ext.add((min(u, v), max(u, v)))

    adj_g11, inter_g11, intra_g11 = build_graph(
        11, [[0, 2], [1, 5, 8], [3, 7], [4], [6, 10], [9]], list(range(11))
    )
    edges_g11 = inter_g11 | intra_g11
    mapped_edges = {(min(phi[u], phi[v]), max(phi[u], phi[v])) for u, v in edges_ext}
    assert mapped_edges == edges_g11, "Isomorphism phi failed!"

    # Directly enumerate ALL spanning 2-path covers of F_9 cross-pairing {3,4} with {7,8}
    cross_covers = []
    def find_paths(start: int, targets: set[int]) -> list[tuple[int, ...]]:
        res: list[tuple[int, ...]] = []
        def dfs(u: int, vis: set[int], path: list[int]) -> None:
            if u in targets:
                res.append(tuple(path))
                return
            for v in sorted(adj_f9[u]):
                if v not in vis and v not in {3, 4}:
                    if v in {7, 8} and v not in targets:
                        continue
                    vis.add(v)
                    path.append(v)
                    dfs(v, vis, path)
                    path.pop()
                    vis.remove(v)
        dfs(start, {start}, [start])
        return res

    for p1 in find_paths(3, {7, 8}):
        end1 = p1[-1]
        other_t = 8 if end1 == 7 else 7
        used = set(p1)
        for p2 in find_paths(4, {other_t}):
            if used.isdisjoint(p2) and len(used) + len(p2) == 9:
                cross_covers.append((p1, p2))

    assert len(cross_covers) == 1, f"Expected 1 cross-pairing cover, found {len(cross_covers)}: {cross_covers}"
    assert cross_covers[0] == ((3, 2, 1, 0, 8), (4, 5, 6, 7))
    print("[PASS] Lemma 3: Isomorphism F_9+{u,w} ~= G_11 and unique cross-pairing cover of F_9 verified")


def build_subdivided_g11(k: int) -> tuple[int, list[list[int]], list[int]]:
    assert k >= 6
    extra = k - 6
    H = [0, 1, 2, 3, 4]
    cliques = [[0, 2], [1, 5, 8], [3, 7], [4], [6, 10], [9]]
    nxt = 11
    for _ in range(extra):
        d, s = nxt, nxt + 1
        nxt += 2
        H.extend([d, s])
        cliques[0].append(d)
        cliques.append([s])
    H.extend([5, 6, 7, 8, 9, 10])
    return nxt, cliques, H


def build_chain(m: int) -> tuple[int, list[list[int]], list[int]]:
    assert m >= 1
    n = 9 * m + 2
    sL, sR = 9 * m, 9 * m + 1
    cliques: list[list[int]] = []
    for i in range(m):
        b = 9 * i
        for cl in [[0, 2], [1, 4, 7], [3, 6], [5, 8]]:
            cliques.append([b + x for x in cl])
    cliques.append([sL])
    cliques.append([sR])

    H = [sL]
    for i in range(m):
        b = 9 * i
        H.extend([b + 4, b + 5, b + 6, b + 7])
    H.append(sR)
    for i in range(m - 1, -1, -1):
        b = 9 * i
        H.extend([b + 8, b + 0, b + 1, b + 2, b + 3])
    return n, cliques, H


def build_subdivided_2k(k: int) -> tuple[int, list[list[int]], list[int]]:
    """Subdivide G^(2) (k=10, n=20=2k) on edge (sL, 4^(0)) adding dead vertices to D_0^(0)={0,2}."""
    assert k >= 10
    n, cliques, H = build_chain(2)
    extra = k - 10
    # H starts [sL, 4, 5, ...]; insert d, s' right after sL
    assert H[0] == 18 and H[1] == 4
    prefix = [H[0]]
    nxt = n
    for _ in range(extra):
        d, s = nxt, nxt + 1
        nxt += 2
        prefix.extend([d, s])
        cliques[0].append(d)
        cliques.append([s])
    H_new = prefix + H[1:]
    return nxt, cliques, H_new


def verify_families() -> None:
    for k in range(6, 11):
        n, cliques, H = build_subdivided_g11(k)
        assert n == 2 * k - 1 and len(cliques) == k
        adj, _, _ = build_graph(n, cliques, H)
        hc = count_hcs_exact(n, adj, cap=2)
        assert hc == 1, f"Subdivided G_11 failed at k={k}: #HC={hc}"
    print("[PASS] Theorem 2: Subdivided G_11 on n=2k-1 verified uniquely Hamiltonian for k=6..10")

    for m in [1, 2, 3]:
        n, cliques, H = build_chain(m)
        k = len(cliques)
        assert k == 4 * m + 2 and n == 9 * m + 2 and 4 * n == 9 * k - 10
        assert n - (2 * (k - 1)) == m
        adj, _, _ = build_graph(n, cliques, H)
        hc = count_hcs_exact(n, adj, cap=2)
        assert hc == 1, f"Chain G^({m}) failed: #HC={hc}"
    print("[PASS] Theorem 3: F_9 chain G^(m) (k=4m+2, n=9m+2=(9/4)k-5/2) verified #HC=1 for m=1,2,3")

    for k in [10, 11, 12]:
        n, cliques, H = build_subdivided_2k(k)
        assert n == 2 * k and len(cliques) == k
        adj, _, _ = build_graph(n, cliques, H)
        hc = count_hcs_exact(n, adj, cap=2)
        assert hc == 1, f"Subdivided 2k failed at k={k}: #HC={hc}"
    print("[PASS] Corollary: |V|=2k counterexamples verified #HC=1 for k=10,11,12")


def main() -> int:
    verify_g11()
    verify_minimality_k_le_5()
    verify_f9_lemma3()
    verify_families()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
