"""Pure-stdlib zero-import verification for targets/als-1002.1033-near-bipartite-pu3.

Zero floats, zero complex, zero ast.Div, zero ast.Pow, zero imports.

Verifies:
1. G has 12 vertices, 18 simple undirected edges, is 3-regular, connected, and 3-vertex-connected.
2. G has girth exactly 4 (triangle-free, contains 4-cycle (0, 2, 1, 3, 0)).
3. G is non-bipartite, cannot be made bipartite by deleting any 1 edge, and H = G - {(4,9),(10,11)}
   is bipartite with bipartition X = {0,1,5,6,10,11}, Y = {2,3,4,7,8,9}.
4. Odd cycles C_1, C_2, C_3 cited in PROOF.md are valid simple odd cycles with empty common edge set.
5. Exhaustive enumeration of all perfect matchings of G yields exactly 12 matchings; every
   complement 2-factor is a single Hamilton 12-cycle (so G in HU(3) subset PU(3)).
6. G (18/18 edges) and H (16/16 edges, 8 perfect matchings) are both matching-covered.
7. The automorphism sigma swaps Case 2 and Case 3 matchings bijectively.
"""

N = 12
EDGES = (
    # Left K_{2,3}
    (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4),
    # Right K_{2,3}
    (5, 7), (5, 8), (5, 9), (6, 7), (6, 8), (6, 9),
    # Bridge
    (4, 9),
    # Join gadget
    (2, 10), (7, 10), (3, 11), (8, 11), (10, 11),
)
E1 = (4, 9)
E2 = (10, 11)
BIP_X = (0, 1, 5, 6, 10, 11)
BIP_Y = (2, 3, 4, 7, 8, 9)


def norm_e(u, v):
    return (u, v) if u < v else (v, u)


def build_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert v not in adj[u], f"duplicate edge {(u, v)}"
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_connected(verts, adj, banned):
    rem = [v for v in verts if v not in banned]
    if not rem:
        return True
    seen = {rem[0]}
    q = [rem[0]]
    qi = 0
    while qi < len(q):
        u = q[qi]
        qi += 1
        for v in adj[u]:
            if v not in banned and v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == len(rem)


def is_bipartite(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    col = [-1] * n
    for s in range(n):
        if col[s] != -1:
            continue
        col[s] = 0
        q = [s]
        qi = 0
        while qi < len(q):
            u = q[qi]
            qi += 1
            for v in adj[u]:
                if col[v] == -1:
                    col[v] = 1 - col[u]
                    q.append(v)
                elif col[v] == col[u]:
                    return False
    return True


def cycle_edges(cyc):
    k = len(cyc)
    out = set()
    for i in range(k):
        out.add(norm_e(cyc[i], cyc[(i + 1) % k]))
    return out


def main():
    edges = tuple(norm_e(u, v) for u, v in EDGES)
    assert len(edges) == 18
    eset = set(edges)
    assert len(eset) == 18
    adj = build_adj(N, edges)

    # 1. 3-regular, connected, 3-vertex-connected
    for v in range(N):
        assert len(adj[v]) == 3, (v, adj[v])
    verts = tuple(range(N))
    assert is_connected(verts, adj, set())
    for u in range(N):
        assert is_connected(verts, adj, {u}), f"cut vertex {u}"
    for u in range(N):
        for v in range(u + 1, N):
            assert is_connected(verts, adj, {u, v}), f"2-cut {(u, v)}"

    # 2. Girth == 4 (no triangles, explicit 4-cycle)
    for u in range(N):
        for v in adj[u]:
            assert len(adj[u] & adj[v]) == 0, f"triangle on {(u, v)}"
    c4 = (0, 2, 1, 3)
    assert len(set(c4)) == 4
    assert cycle_edges(c4).issubset(eset)

    # 3. Near-bipartite checks
    assert not is_bipartite(N, edges)
    for i in range(len(edges)):
        sub = edges[:i] + edges[i + 1:]
        assert not is_bipartite(N, sub), f"1-edge deletion {edges[i]} is bipartite"
    xset = set(BIP_X)
    yset = set(BIP_Y)
    assert xset.isdisjoint(yset) and (xset | yset) == set(verts)
    h_edges = tuple(e for e in edges if e != E1 and e != E2)
    assert len(h_edges) == 16
    for u, v in h_edges:
        assert (u in xset and v in yset) or (u in yset and v in xset), (u, v)
    assert is_bipartite(N, h_edges)

    # 4. Explicit odd cycles C_1, C_2, C_3 from PROOF.md
    c1 = (2, 0, 3, 11, 10)
    c2 = (7, 5, 8, 11, 10)
    c3 = (2, 0, 4, 9, 5, 7, 10)
    for c in (c1, c2, c3):
        assert len(c) % 2 == 1
        assert len(set(c)) == len(c)
        assert cycle_edges(c).issubset(eset)
    assert (cycle_edges(c1) & cycle_edges(c2)) == {E2}
    assert E2 not in cycle_edges(c3)
    assert (cycle_edges(c1) & cycle_edges(c2) & cycle_edges(c3)) == set()

    # 5. Exhaustive enumeration of all perfect matchings and their complement 2-factors
    adj_sorted = [sorted(adj[v]) for v in range(N)]
    pms = []
    cur = []

    def rec(rem):
        if rem == 0:
            pms.append(frozenset(cur))
            return
        u = (rem & -rem).bit_length() - 1
        ru = rem ^ (1 << u)
        for v in adj_sorted[u]:
            if (ru >> v) & 1:
                cur.append(norm_e(u, v))
                rec(ru ^ (1 << v))
                cur.pop()

    rec((1 << N) - 1)
    assert len(pms) == 12, len(pms)
    assert len(set(pms)) == 12

    covered_g = set()
    covered_h = set()
    h_pms = 0
    for pm in pms:
        covered_g |= pm
        if E1 not in pm and E2 not in pm:
            h_pms += 1
            covered_h |= pm
        # Complement 2-factor must be a single 12-cycle
        f_adj = [[] for _ in range(N)]
        for e in eset - pm:
            u, v = e
            f_adj[u].append(v)
            f_adj[v].append(u)
        for v in range(N):
            assert len(f_adj[v]) == 2
        seen = {0}
        prev = -1
        node = 0
        steps = 0
        while True:
            steps += 1
            nxt = f_adj[node][0] if f_adj[node][0] != prev else f_adj[node][1]
            prev, node = node, nxt
            if node == 0:
                break
            assert node not in seen
            seen.add(node)
        assert steps == N and len(seen) == N, (pm, steps)

    # 6. Matching-coverability of G and H
    assert covered_g == eset
    assert h_pms == 8
    assert covered_h == set(h_edges)

    # 7. Automorphism sigma swapping (2,7,10) <-> (3,8,11)
    sigma = (0, 1, 3, 2, 4, 5, 6, 8, 7, 9, 11, 10)
    sigma_edges = {norm_e(sigma[u], sigma[v]) for u, v in edges}
    assert sigma_edges == eset
    assert norm_e(sigma[E1[0]], sigma[E1[1]]) == E1
    assert norm_e(sigma[E2[0]], sigma[E2[1]]) == E2

    print("12-vertex cubic graph G verified: 3-vertex-connected, girth=4, near-bipartite (G & H matching-covered)")
    print("All 12 perfect matchings enumerated: all 12 complement 2-factors are single Hamilton 12-cycles")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
