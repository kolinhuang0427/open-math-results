#!/usr/bin/env python3
"""Pure stdlib zero-float verifier for ahlmrz-1609.01510-uds-akl04-boundary."""

from collections import deque
from itertools import combinations


def make_tripod(a, b, c):
    """Tripod S_{a,b,c} with center 0 and 3 arms of edge lengths a, b, c."""
    n = 1
    edges = []
    for L in (a, b, c):
        prev = 0
        for _ in range(L):
            edges.append((prev, n))
            prev = n
            n += 1
    return n, edges


def make_path(ell):
    """Path P_ell on ell vertices (ell-1 edges)."""
    return ell, [(i, i + 1) for i in range(ell - 1)]


def line_graph(n, edges):
    """Line graph L(G) with vertices 0..len(edges)-1."""
    m = len(edges)
    lg_edges = []
    for i in range(m):
        u1, v1 = edges[i]
        for j in range(i + 1, m):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                lg_edges.append((i, j))
    return m, lg_edges


def phi_graph(n, edges):
    """Co-bipartite graph Phi(G) (called Q(G) in arXiv:1609.01510v1)."""
    m = len(edges)
    N = n + m
    adj = [set() for _ in range(N)]
    # Clique on V = {0..n-1}
    for i in range(n):
        for j in range(i + 1, n):
            adj[i].add(j)
            adj[j].add(i)
    # Clique on E = {n..n+m-1}
    for i in range(m):
        for j in range(i + 1, m):
            adj[n + i].add(n + j)
            adj[n + j].add(n + i)
    # Incidences
    for idx, (u, v) in enumerate(edges):
        ev = n + idx
        adj[u].add(ev)
        adj[ev].add(u)
        adj[v].add(ev)
        adj[ev].add(v)
    return N, adj


def psi_graph(n, edges):
    """Split graph Psi(G) (called Q(G) in AKL04 / 1506.00202): V clique, E independent."""
    m = len(edges)
    N = n + m
    adj = [set() for _ in range(N)]
    for i in range(n):
        for j in range(i + 1, n):
            adj[i].add(j)
            adj[j].add(i)
    for idx, (u, v) in enumerate(edges):
        ev = n + idx
        adj[u].add(ev)
        adj[ev].add(u)
        adj[v].add(ev)
        adj[ev].add(v)
    return N, adj


def induced_sub_adj(adj, subset):
    idx_map = {v: i for i, v in enumerate(subset)}
    k = len(subset)
    sub = [set() for _ in range(k)]
    for i, u in enumerate(subset):
        for w in adj[u]:
            if w in idx_map:
                sub[i].add(idx_map[w])
    return k, sub


def is_tree(n, edges):
    if len(edges) != n - 1:
        return False
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == n


def is_tripod_iso(n, edges, a, b, c):
    """Check if tree (n, edges) is isomorphic to S_{a,b,c}."""
    if not is_tree(n, edges):
        return False
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    deg3 = [u for u in range(n) if len(adj[u]) == 3]
    if len(deg3) != 1 or any(len(adj[u]) > 3 for u in range(n)):
        return False
    center = deg3[0]
    arms = []
    for nb in adj[center]:
        prev, cur, length = center, nb, 1
        while len(adj[cur]) == 2:
            nxt = adj[cur][0] if adj[cur][1] == prev else adj[cur][1]
            prev, cur = cur, nxt
            length += 1
        assert len(adj[cur]) == 1
        arms.append(length)
    return sorted(arms) == sorted([a, b, c])


def is_path_iso(n, edges, ell):
    if n != ell or not is_tree(n, edges):
        return False
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    if ell == 1:
        return deg == [0]
    return deg.count(1) == 2 and deg.count(2) == ell - 2


def gamma_min_dom(n, adj):
    """Exact minimum dominating set size gamma(G)."""
    full = (1 << n) - 1
    nmask = [1 << i for i in range(n)]
    for i in range(n):
        for j in adj[i]:
            nmask[i] |= 1 << j
    for k in range(1, n + 1):
        for comb in combinations(range(n), k):
            cov = 0
            for v in comb:
                cov |= nmask[v]
            if cov == full:
                return k
    return 0


def upper_dom_Gamma(n, adj):
    """Exact upper domination number Gamma(G)."""
    full = (1 << n) - 1
    nmask = [1 << i for i in range(n)]
    for i in range(n):
        for j in adj[i]:
            nmask[i] |= 1 << j
    for k in range(n, 0, -1):
        for comb in combinations(range(n), k):
            cov = 0
            for v in comb:
                cov |= nmask[v]
            if cov != full:
                continue
            # Check minimality
            minimal = True
            for drop in range(k):
                cov2 = 0
                for idx, v in enumerate(comb):
                    if idx != drop:
                        cov2 |= nmask[v]
                if cov2 == full:
                    minimal = False
                    break
            if minimal:
                return k
    return 0


def two_coloring_partitions(n, adj_comp):
    """Enumerate all unordered bipartitions (2-colorings) of complement graph adj_comp."""
    # Check connected components are bipartite; return list of (U, W) pairs (with 0 in U)
    comp_id = [-1] * n
    color = [-1] * n
    comps = []
    for s in range(n):
        if comp_id[s] != -1:
            continue
        cid = len(comps)
        part0, part1 = [], []
        q = deque([s])
        comp_id[s] = cid
        color[s] = 0
        while q:
            u = q.popleft()
            (part0 if color[u] == 0 else part1).append(u)
            for w in adj_comp[u]:
                if comp_id[w] == -1:
                    comp_id[w] = cid
                    color[w] = 1 - color[u]
                    q.append(w)
                else:
                    assert color[w] == 1 - color[u], "not bipartite"
        comps.append((part0, part1))
    # All ways to orient each component (fix component 0 to avoid swap duplicates)
    out = []
    k = len(comps)
    for mask in range(1 << (k - 1)):
        U = list(comps[0][0])
        W = list(comps[0][1])
        for i in range(1, k):
            if (mask >> (i - 1)) & 1:
                U.extend(comps[i][1])
                W.extend(comps[i][0])
            else:
                U.extend(comps[i][0])
                W.extend(comps[i][1])
        out.append((sorted(U), sorted(W)))
    return out


def main():
    # 1. Verify S_{a,b,c} is a spanning subgraph of L(S_{a,b,c+1}) by deleting edge {e1, e2}
    #    AND verify Phi(S_{a,b,c}) is an induced subgraph of Phi(L(S_{a,b,c+1}))!
    tripod_count = 0
    for a in range(1, 5):
        for b in range(a, 5):
            for c in range(b, 5):
                nt, et = make_tripod(a, b, c + 1)
                nl, el = line_graph(nt, et)
                # Find the 3 edges incident to center 0 in S_{a,b,c+1}
                inc0 = [idx for idx, (u, v) in enumerate(et) if u == 0 or v == 0]
                assert len(inc0) == 3
                # Find the one edge belonging to arm c+1 (the 3rd arm starts after 1 + a + b)
                e1, e2, e3 = inc0
                drop_edge = (e1, e2) if e1 < e2 else (e2, e1)
                assert drop_edge in el
                el_minus = [e for e in el if e != drop_edge]
                assert nl == 1 + a + b + c
                assert is_tripod_iso(nl, el_minus, a, b, c), f"Failed ({a},{b},{c})"
                # Check Lemma 1 directly: Phi(S_{a,b,c}) is induced subgraph of Phi(L(S_{a,b,c+1}))!
                N_big, adj_big = phi_graph(nl, el)
                drop_idx = el.index(drop_edge)
                keep = [v for v in range(N_big) if v != nl + drop_idx]
                N_sub, adj_sub = induced_sub_adj(adj_big, keep)
                N_exp, adj_exp = phi_graph(nl, el_minus)
                assert N_sub == N_exp and adj_sub == adj_exp
                tripod_count += 1

    # 2. Verify P_ell = L(P_{ell+1}) for ell = 1..8
    for ell in range(1, 9):
        np_, ep_ = make_path(ell + 1)
        nl, el = line_graph(np_, ep_)
        assert is_path_iso(nl, el, ell)

    # 3. Verify Phi(K_3) not in Phi^*(S): enumerate ALL 4 2-clique partitions of Phi(K_3) = K_{2,2,2}
    #    and verify EVERY partition has cross-edge graph isomorphic to C_6 (contains a cycle!)
    k3_edges = [(0, 1), (1, 2), (0, 2)]
    N3, adj3 = phi_graph(3, k3_edges)
    comp3 = [set(range(N3)) - {u} - adj3[u] for u in range(N3)]
    parts = two_coloring_partitions(N3, comp3)
    assert len(parts) == 4, f"Expected 4 2-clique partitions of K_{{2,2,2}}, got {len(parts)}"
    for U, W in parts:
        assert len(U) == 3 and len(W) == 3
        Uset, Wset = set(U), set(W)
        # Cross-edges in Phi(K_3) (NOT comp3!) must be 2-regular connected bipartite on 3+3 = C_6!
        assert all(len(adj3[u] & Wset) == 2 for u in U)
        assert all(len(adj3[w] & Uset) == 2 for w in W)
        # Connectedness of cross-edge graph => uniquely C_6
        seen = {U[0]}
        q = deque([U[0]])
        while q:
            x = q.popleft()
            other = Wset if x in Uset else Uset
            for y in adj3[x] & other:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        assert len(seen) == 6
    # And confirm Phi(K_3) in Phi^*(T) since K_3 = L(K_{1,3})
    nk, ek = make_tripod(1, 1, 1)
    nlk, elk = line_graph(nk, ek)
    assert nlk == 3 and sorted(elk) == [(0, 1), (0, 2), (1, 2)]

    # 4. Verify Psi(P_n)[V(P_n)] = K_n for n=1..8 (so K_n in Q_DS and Q^*)
    for n in range(1, 9):
        np_, ep_ = make_path(n)
        N_psi, adj_psi = psi_graph(np_, ep_)
        deg = [0] * n
        for u, v in ep_:
            deg[u] += 1
            deg[v] += 1
        assert max(deg, default=0) <= 2
        k_n, sub_kn = induced_sub_adj(adj_psi, list(range(n)))
        assert k_n == n and all(len(sub_kn[i]) == n - 1 for i in range(n))

    # 5. Verify Lemma 2: Phi(c * S_{r,r,r}) (r >= 2) has UNIQUE 2-clique partition & UNIQUE valid orientation!
    for c, r in [(1, 2), (1, 3), (2, 2)]:
        edges_H = []
        off = 0
        for _ in range(c):
            nh, eh = make_tripod(r, r, r)
            edges_H.extend((off + u, off + v) for u, v in eh)
            off += nh
        NH, adjH = phi_graph(off, edges_H)
        compH = [set(range(NH)) - {u} - adjH[u] for u in range(NH)]
        all_parts = two_coloring_partitions(NH, compH)
        assert len(all_parts) == 1, f"({c},{r}): expected unique 2-clique partition, got {len(all_parts)}"
        U, W = all_parts[0]
        assert U == list(range(off)) and W == list(range(off, NH))
        Uset, Wset = set(U), set(W)
        # Normal orientation (U, W): every w in W has cross-degree exactly 2 in Phi(H)!
        assert all(len(adjH[w] & Uset) == 2 for w in W)
        # Swapped orientation (W, U): degree-3 center in U has cross-degree 3 > 2, forbidden!
        assert any(len(adjH[u] & Wset) == 3 for u in U)

    # 6. Verify Lemma lem:Q of 1609.01510: Gamma(Phi(G)) = |V(G)| - gamma(G) whenever Gamma >= 3
    lemq_checked = 0
    test_graphs = [
        (4, [(0, 1), (1, 2), (2, 3)]),          # P_4: gamma=2, Gamma(Phi)=2 (<3)
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)]),  # P_5: gamma=2, Gamma(Phi)=3
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),  # C_5: gamma=2, Gamma=3
        (4, [(0, 1), (0, 2), (0, 3)]),          # K_{1,3}: gamma=1, Gamma=3
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)]),  # K_{1,4}: gamma=1, Gamma=4
        (6, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5)]),  # triangle+P4: gamma=2, Gamma=4
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]),  # C_6: gamma=2, Gamma=4
    ]
    for n, edges in test_graphs:
        adj_g = [set() for _ in range(n)]
        for u, v in edges:
            adj_g[u].add(v)
            adj_g[v].add(u)
        gam = gamma_min_dom(n, adj_g)
        N_p, adj_p = phi_graph(n, edges)
        Gam = upper_dom_Gamma(N_p, adj_p)
        if Gam >= 3:
            assert Gam == n - gam, f"lem:Q fail n={n} edges={edges}: Gam={Gam}, n-gam={n-gam}"
            lemq_checked += 1

    print(
        f"PASS: {tripod_count} tripod embeddings S_{{a,b,c}} <= L(S_{{a,b,c+1}}) + Lemma 1 Phi induced check, "
        f"8 path line-graphs, all 4 2-clique partitions of Phi(K_3) give cross-edges C_6 (not in Phi^*(S)), "
        f"K_1..K_8 in Q_DS & Q^*, Lemma 2 unique orientation (3 pairs c,r with r>=2), "
        f"and Lemma lem:Q ({lemq_checked} graphs with Gamma>=3)."
    )


if __name__ == "__main__":
    main()
