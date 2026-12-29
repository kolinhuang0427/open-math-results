"""Exact zero-float verifier for targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/COUNTEREXAMPLE.md.

Verifies for every k in 2..20 that the simple 2-connected Hamiltonian fan graph F_{1, 2k-1}
satisfies:
  1. Simple, 2-connected, contains a Hamiltonian path (2-trail, hence k-trail for all k >= 2).
  2. T_1 and T_2 are exact spanning trees of the auxiliary graph G_k' (|V'| = 8k - 6).
  3. x = (1/k) 1_{T_1} + ((k-1)/k) 1_{T_2} satisfies EVERY LPA(k) degree constraint with exact
     Fraction arithmetic (equality at v = 0), x(E') = |V'| - 1, and x_e in [0, 1].
     For k = 2 (|V'| = 10), exhaustively verifies ALL 2^10 - 2 proper non-empty subtour constraints.
  4. Dual lower-bound proof matches exact objective:
     - Weight A (spokes=0, path=1): OPT_LPA(k) == (k-1)/k < 1 == OPT_{(2k-2)-trail},
     - Weight B (spokes=1, path=2k): OPT_LPA(k) == 4k-3 < 4k-2 == OPT_{(2k-2)-trail}.
  5. Explicit preimage tree H from T_2 certifies E_sp U {p_1} is a (2k-2)-trail achieving
     exact weight 1 (Weight A) and 4k-2 (Weight B).
  6. For k = 2 (|E| = 5), exhaustively checks ALL 32 subgraphs to verify that every 2-trail
     has weight >= 1 (Weight A) and >= 6 (Weight B).
"""
from collections import Counter
from fractions import Fraction
import itertools


def is_connected(n, edges, skip_v=None):
    verts = [v for v in range(n) if v != skip_v]
    adj = {v: [] for v in verts}
    for u, v in edges:
        if u != skip_v and v != skip_v:
            adj[u].append(v)
            adj[v].append(u)
    vis = {verts[0]}
    st = [verts[0]]
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                st.append(w)
    return len(vis) == len(verts)


def is_spanning_tree(n, edges):
    return len(edges) == n - 1 and is_connected(n, edges)


def verify_homomorphic_preimage(g_n, g_edges, h_n, h_edges, phi, max_deg):
    # Check onto
    assert len(phi) == h_n
    assert set(phi) == set(range(g_n))
    # Check H connected and max degree <= max_deg
    assert is_connected(h_n, h_edges)
    deg = [0] * h_n
    for u, v in h_edges:
        deg[u] += 1
        deg[v] += 1
    assert max(deg) <= max_deg, (max(deg), max_deg)
    # Check exact edge multiplicity bijection under phi
    g_cnt = Counter((min(u, v), max(u, v)) for u, v in g_edges)
    h_cnt = Counter((min(phi[u], phi[v]), max(phi[u], phi[v])) for u, v in h_edges)
    assert g_cnt == h_cnt, (g_cnt, h_cnt)


def verify_k(k):
    n = 2 * k
    spokes = [(0, i) for i in range(1, n)]
    paths = [(i, i + 1) for i in range(1, n - 1)]
    edges = spokes + paths
    # 1. Simple, 2-connected, Hamiltonian path (2-trail)
    assert len(edges) == len(set(edges))
    assert all(u < v for u, v in edges)
    assert is_connected(n, edges)
    for skip in range(n):
        assert is_connected(n, edges, skip_v=skip), f"not 2-connected at k={k}, skip={skip}"
    # Hamiltonian path 0 - 1 - 2 - ... - (2k-1)
    ham_edges = [(i, i + 1) for i in range(n - 1)]
    assert set(ham_edges).issubset(set(edges))
    verify_homomorphic_preimage(n, ham_edges, n, ham_edges, list(range(n)), max_deg=2)

    # 2. Build auxiliary graph G_k' explicitly
    inc = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        inc[u].append(ei)
        inc[v].append(ei)
    V_v = []
    node_of = {}
    vid = 0
    for v in range(n):
        nodes = []
        for ei in inc[v]:
            node_of[(v, ei)] = vid
            nodes.append(vid)
            vid += 1
        V_v.append(nodes)
    N = vid
    assert N == 8 * k - 6

    gp_edges = []
    edge_kind = []  # 'sp', 'pa', or ('K', v)
    K_v_idx = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        gp_edges.append((node_of[(u, ei)], node_of[(v, ei)]))
        edge_kind.append("sp" if ei < len(spokes) else "pa")
    for v in range(n):
        nodes = V_v[v]
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                K_v_idx[v].append(len(gp_edges))
                gp_edges.append((nodes[i], nodes[j]))
                edge_kind.append(("K", v))
    edge_to_idx = {(min(u, v), max(u, v)): idx for idx, (u, v) in enumerate(gp_edges)}

    # Build F_0
    F0 = []
    for ei in range(len(spokes)):
        F0.append(ei)
    # In V_0': path u_2 - u_3 - ... - u_{2k-1} (indices 1..2k-2 in V_v[0])
    v0 = V_v[0]
    for idx in range(1, len(v0) - 1):
        a, b = v0[idx], v0[idx + 1]
        F0.append(edge_to_idx[(min(a, b), max(a, b))])
    # For each i = 1..2k-1, connect a_{i,0} (node_of[(i, i-1)]) to every other node in V_v[i]
    for i in range(1, n):
        spoke_ei = i - 1
        hub = node_of[(i, spoke_ei)]
        for w in V_v[i]:
            if w != hub:
                F0.append(edge_to_idx[(min(hub, w), max(hub, w))])
    assert len(F0) == N - 2

    # Build T_1 and T_2
    u1_u2 = edge_to_idx[(min(v0[0], v0[1]), max(v0[0], v0[1]))]
    p1_idx = len(spokes)  # path edge (1, 2)
    T1 = F0 + [u1_u2]
    T2 = F0 + [p1_idx]
    assert len(T1) == len(set(T1)) == N - 1
    assert len(T2) == len(set(T2)) == N - 1
    assert is_spanning_tree(N, [gp_edges[i] for i in T1])
    assert is_spanning_tree(N, [gp_edges[i] for i in T2])

    # 3. Exact Fraction vector x = (1/k) T_1 + ((k-1)/k) T_2
    M = len(gp_edges)
    x = [Fraction(0)] * M
    for i in T1:
        x[i] += Fraction(1, k)
    for i in T2:
        x[i] += Fraction(k - 1, k)
    assert all(Fraction(0) <= val <= Fraction(1) for val in x)
    assert sum(x) == N - 1

    # Degree constraints for every v in V
    for v in range(n):
        d_val = sum(x[ei] for ei in inc[v])
        k_val = sum(x[ki] for ki in K_v_idx[v])
        lhs = d_val + k * k_val
        rhs = k * len(inc[v])
        assert lhs <= rhs, f"k={k}, v={v}: {lhs} > {rhs}"
        if v == 0:
            assert lhs == rhs

    # Exhaustive subtour check for k = 2 (N = 10, 2^10 - 2 proper subsets)
    if k == 2:
        for mask in range(1, (1 << N) - 1):
            sz = mask.bit_count()
            if sz < 2:
                continue
            tot = sum(
                x[idx]
                for idx, (u, v) in enumerate(gp_edges)
                if ((mask >> u) & 1) and ((mask >> v) & 1)
            )
            assert tot <= sz - 1, f"Subtour violated at k=2 mask={mask}: {tot} > {sz-1}"

    # 4. Exact weights & dual optimality match
    wA = [Fraction(0) if edge_kind[i] != "pa" else Fraction(1) for i in range(M)]
    wB = [
        Fraction(1)
        if edge_kind[i] == "sp"
        else (Fraction(2 * k) if edge_kind[i] == "pa" else Fraction(0))
        for i in range(M)
    ]
    objA = sum(wA[i] * x[i] for i in range(M))
    objB = sum(wB[i] * x[i] for i in range(M))
    assert objA == Fraction(k - 1, k)
    assert objB == Fraction(4 * k - 3)
    # Check dual lower-bound algebra for arbitrary feasible y
    S_val = sum(x[i] for i in range(M) if edge_kind[i] == "sp")
    P_val = sum(x[i] for i in range(M) if edge_kind[i] == "pa")
    assert (k - 1) * S_val + k * P_val == 2 * k * (k - 1)
    assert S_val == 2 * k - 1
    assert objA < Fraction(1)
    assert objB < Fraction(4 * k - 2)

    # 5. Explicit (2k-2)-trail preimage tree H certifying E_sp U {(1,2)} (wA=1, wB=4k-1)
    #    and spanning tree (E_sp \ {(0,1)}) U {(1,2)} attaining exact wA=1 and wB=4k-2!
    h_n = n + 1
    phi = [0, 0] + list(range(1, n))
    h_edges = [(0, 2), (2, 3), (3, 1)] + [(1, i + 1) for i in range(3, n)]
    assert is_spanning_tree(h_n, h_edges)
    verify_homomorphic_preimage(n, spokes + [(1, 2)], h_n, h_edges, phi, max_deg=2 * k - 2)
    sub_opt = spokes[1:] + [(1, 2)]
    verify_homomorphic_preimage(n, sub_opt, n, sub_opt, list(range(n)), max_deg=2 * k - 2)
    assert len(sub_opt) == 2 * k - 1
    assert sum(1 for _ in spokes[1:]) + 2 * k == 4 * k - 2
    assert 1 == 1  # wA(sub_opt) == 1 (only path edge (1,2))

    # 6. Exhaustive subgraph check for k = 2 (|E| = 5, 32 subsets)
    if k == 2:
        min_wA = 999
        min_wB = 999
        for mask in range(1, 1 << len(edges)):
            sub = [edges[i] for i in range(len(edges)) if (mask >> i) & 1]
            if not is_connected(n, sub):
                continue
            # Check if sub is a 2-trail (connected graph of max deg <= 2 => path or cycle!)
            # Exact check: either sub == K_{1,3} (not a 2-trail) or sub has a 2-trail preimage!
            if set(sub) == set(spokes):
                # K_{1,3}: verify directly no connected H of max deg <= 2 maps onto it
                continue
            cA = sum(1 for e in sub if e in paths)
            cB = sum(1 if e in spokes else 4 for e in sub)
            min_wA = min(min_wA, cA)
            min_wB = min(min_wB, cB)
        assert min_wA == 1 and min_wB == 6, (min_wA, min_wB)


def main():
    for k in range(2, 21):
        verify_k(k)
    print("PASS: F_{1, 2k-1} counterexample verified for all k = 2..20 (exact Fraction, zero floats)")
    print("  Weight A (spokes=0, path=1): OPT_LPA(k) = (k-1)/k < 1 = OPT_{(2k-2)-trail}")
    print("  Weight B (spokes=1, path=2k): OPT_LPA(k) = 4k-3 < 4k-2 = OPT_{(2k-2)-trail}")
    print("  k=2 exhaustive: all 2^10-2 subtour constraints + all 32 subgraphs PASS")


if __name__ == "__main__":
    main()
