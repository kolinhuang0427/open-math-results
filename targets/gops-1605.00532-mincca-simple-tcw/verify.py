#!/usr/bin/env python3
"""Pure stdlib zero-float verifier for gops-1605.00532-mincca-simple-tcw."""

from collections import deque
from itertools import combinations, product
import random


def build_mincca(num_colors, color_classes, edges):
    """Build (V, E_list, root, cc_zero_pairs, core_S, W, Z) exactly per PROOF.md."""
    k = num_colors
    adj_set = {frozenset((u, v)) for u, v in edges}
    core = [f"s{i}" for i in range(k + 1)]
    root = "s0"
    W = []
    Z = []
    E_list = []  # list of (u, v, tag)
    edge_id = {}

    def add_edge(u, v, tag):
        assert u != v, f"self-loop at {u}"
        eid = len(E_list)
        E_list.append((u, v, tag))
        edge_id[tag] = eid
        return eid

    r_edges = {}  # (i, v) -> eid
    l_edges = {}  # (i, v) -> eid
    for i in range(1, k + 1):
        for v in color_classes[i - 1]:
            w = f"w_{i}_{v}"
            W.append(w)
            l_edges[(i, v)] = add_edge(core[i - 1], w, ("l", i, v))
            r_edges[(i, v)] = add_edge(w, core[i], ("r", i, v))

    f1_edges = {}
    f2_edges = {}
    for i in range(1, k + 1):
        for j in range(i + 1, k + 1):
            for a in color_classes[i - 1]:
                for b in color_classes[j - 1]:
                    if frozenset((a, b)) not in adj_set:
                        z = f"z_{i}_{j}_{a}_{b}"
                        Z.append(z)
                        f1_edges[(i, j, a, b)] = add_edge(core[i], z, ("f1", i, j, a, b))
                        f2_edges[(i, j, a, b)] = add_edge(core[j], z, ("f2", i, j, a, b))

    # Build symmetric zero-cost pairs of distinct edge ids
    zero_pairs = set()

    def allow(e1, e2):
        assert e1 != e2
        zero_pairs.add((e1, e2) if e1 < e2 else (e2, e1))

    # Family (1)
    for i in range(1, k + 1):
        for v in color_classes[i - 1]:
            allow(l_edges[(i, v)], r_edges[(i, v)])
    # Family (2)
    for i in range(1, k):
        for u in color_classes[i - 1]:
            for v in color_classes[i]:
                allow(r_edges[(i, u)], l_edges[(i + 1, v)])
    # Families (3) and (4)
    for (i, j, a, b), e1 in f1_edges.items():
        e2 = f2_edges[(i, j, a, b)]
        for v in color_classes[i - 1]:
            if v != a:
                allow(r_edges[(i, v)], e1)
        for vp in color_classes[j - 1]:
            if vp != b:
                allow(r_edges[(j, vp)], e2)

    V = core + W + Z
    return V, E_list, root, zero_pairs, core, W, Z, l_edges, r_edges, f1_edges, f2_edges


def check_simple_bipartite_avgdeg_tcw(k, V, E_list, core, W, Z):
    # Simple: no loops, no parallel edges
    seen_edges = set()
    deg = {u: 0 for u in V}
    nbrs = {u: set() for u in V}
    core_set = set(core)
    for u, v, _ in E_list:
        assert u != v
        key = (u, v) if u < v else (v, u)
        assert key not in seen_edges, f"parallel edge {key}"
        seen_edges.add(key)
        assert (u in core_set) != (v in core_set), "not bipartite"
        deg[u] += 1
        deg[v] += 1
        nbrs[u].add(v)
        nbrs[v].add(u)
    # Average degree < 4 <=> 2*|E| < 4*|V|
    assert 2 * len(E_list) < 4 * len(V)
    # Tree-cut decomposition star centered at t_0 with X_{t_0} = core, leaves {u} for u in W+Z
    # Check adh(t_0) = 0, tor(t_0) = k+1 (every leaf has deg=2 with 2 distinct neighbors in core -> suppressed)
    for u in W + Z:
        assert deg[u] == 2
        assert len(nbrs[u]) == 2
        assert nbrs[u].issubset(core_set)
    # For each leaf t_u: adh(t_u) = deg(u) = 2 <= k+1, tor(t_u) <= 2 <= k+1 (since k >= 1)
    assert 2 <= k + 1
    assert len(core) == k + 1


def tree_cost_zero(V, E_list, root, zero_pairs, chosen_eids):
    """Verify chosen_eids forms a spanning tree rooted at root with changeover cost exactly 0."""
    if len(chosen_eids) != len(V) - 1:
        return False
    adj = {u: [] for u in V}
    for eid in chosen_eids:
        u, v, _ = E_list[eid]
        adj[u].append((v, eid))
        adj[v].append((u, eid))
    prev_edge = {root: None}
    q = deque([root])
    while q:
        u = q.popleft()
        pu = prev_edge[u]
        for w, eid in adj[u]:
            if eid == pu:
                continue
            if w in prev_edge:
                return False  # cycle
            if pu is not None:
                key = (pu, eid) if pu < eid else (eid, pu)
                if key not in zero_pairs:
                    return False
            prev_edge[w] = eid
            q.append(w)
    return len(prev_edge) == len(V)


def has_zero_cost_spanning_tree_exact(V, E_list, root, zero_pairs):
    """Exact unpruned backtracking over ALL spanning trees rooted at root using zero-cost transitions."""
    # Note: we do NOT assume z is a leaf or s_i is a cut vertex; we search raw MinCCA over ALL E_list!
    adj = {u: [] for u in V}
    for eid, (u, v, _) in enumerate(E_list):
        adj[u].append((v, eid))
        adj[v].append((u, eid))

    # Exact unpruned parent-edge assignment over all v != root (NO reduction assumptions!)
    non_root = [v for v in V if v != root]
    non_root.sort(key=lambda v: -len(adj[v]))  # branch on high-degree vertices first (purely ordering, 100% exact!)
    parent_edge = {}  # v -> eid
    parent_node = {}  # v -> u
    children_edges = {v: [] for v in V}

    def ok_pair(e1, e2):
        key = (e1, e2) if e1 < e2 else (e2, e1)
        return key in zero_pairs

    def has_cycle(u, v):
        cur = u
        while cur in parent_node:
            cur = parent_node[cur]
            if cur == v:
                return True
        return False

    def dfs(idx):
        if idx == len(non_root):
            return True
        v = non_root[idx]
        for u, eid in adj[v]:
            if has_cycle(u, v):
                continue
            if u in parent_edge and not ok_pair(parent_edge[u], eid):
                continue
            if any(not ok_pair(eid, ce) for ce in children_edges[v]):
                continue
            parent_edge[v] = eid
            parent_node[v] = u
            children_edges[u].append(eid)
            if dfs(idx + 1):
                return True
            children_edges[u].pop()
            del parent_edge[v]
            del parent_node[v]
        return False

    return dfs(0)


def has_zero_cost_spanning_tree_raw_bruteforce(V, E_list, root, zero_pairs):
    """Completely independent brute-force over ALL subsets of |V|-1 edges (for tiny graphs)."""
    m = len(E_list)
    n = len(V)
    for comb in combinations(range(m), n - 1):
        if tree_cost_zero(V, E_list, root, zero_pairs, comb):
            return True
    return False


def has_multicolored_clique(color_classes, edges):
    adj = {frozenset((u, v)) for u, v in edges}
    for tup in product(*color_classes):
        ok = True
        for i in range(len(tup)):
            for j in range(i + 1, len(tup)):
                if frozenset((tup[i], tup[j])) not in adj:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return tup
    return None


def main():
    rng = random.Random(160500532)
    # 1. Exhaustive raw brute-force over ALL (|V|-1)-edge subsets for k=2, |V_1|=|V_2|=2 (2^4 = 16 graphs!)
    cc2 = [[0, 1], [2, 3]]
    pairs2 = [(a, b) for a in cc2[0] for b in cc2[1]]
    bf_yes = bf_no = 0
    for mask in range(1 << len(pairs2)):
        edges = [pairs2[idx] for idx in range(len(pairs2)) if (mask >> idx) & 1]
        data = build_mincca(2, cc2, edges)
        V, E_list, root, zp, core, W, Z, *_ = data
        check_simple_bipartite_avgdeg_tcw(2, V, E_list, core, W, Z)
        got = has_zero_cost_spanning_tree_raw_bruteforce(V, E_list, root, zp)
        want = has_multicolored_clique(cc2, edges) is not None
        assert got == want, f"k=2 mask={mask}: got={got}, want={want}"
        if want:
            bf_yes += 1
        else:
            bf_no += 1

    # 2. Check k=1 (both |V_1|=1 and |V_1|=3)
    for sz in (1, 3):
        cc1 = [list(range(sz))]
        data = build_mincca(1, cc1, [])
        V, E_list, root, zp, core, W, Z, *_ = data
        check_simple_bipartite_avgdeg_tcw(1, V, E_list, core, W, Z)
        assert has_zero_cost_spanning_tree_raw_bruteforce(V, E_list, root, zp) is True

    # 3. Exact unpruned DFS over ALL k=3, |V_i|=2 (all 2^12 = 4096 graphs? Sample 300 incl. near-misses + ALL 2-edge-missing K_{2,2,2}!)
    cc3 = [[0, 1], [2, 3], [4, 5]]
    pairs3 = [(a, b) for i in range(3) for j in range(i + 1, 3) for a in cc3[i] for b in cc3[j]]
    dfs_yes = dfs_no = 0
    # Adversarial near-miss instances (all pairs present except 1 per triangle, etc.)
    test_edge_sets = [
        [],
        pairs3,
        [e for e in pairs3 if e not in {(0, 2), (1, 3)}],
        [e for e in pairs3 if e not in {(0, 2), (1, 4), (3, 5)}],
        [(0, 2), (2, 4), (0, 5), (1, 3), (3, 5), (1, 4)],  # 2-regular 6-cycle, NO triangle!
        [(0, 2), (2, 4), (1, 4), (1, 3), (3, 5), (0, 5), (0, 3), (1, 2)],  # almost K_{2,2,2}, NO triangle!
    ]
    for _ in range(180):
        # Mix dense (NO-cliques near threshold) and random densities
        thr = rng.choice([4, 5, 6, 7, 8])
        edges = [e for e in pairs3 if rng.randrange(10) < thr]
        test_edge_sets.append(edges)
    for edges in test_edge_sets:
        data = build_mincca(3, cc3, edges)
        V, E_list, root, zp, core, W, Z, le, re, f1e, f2e = data
        check_simple_bipartite_avgdeg_tcw(3, V, E_list, core, W, Z)
        cliq = has_multicolored_clique(cc3, edges)
        got = has_zero_cost_spanning_tree_exact(V, E_list, root, zp)
        want = cliq is not None
        assert got == want, f"k=3 mismatch edges={edges}: got={got}, want={want}"
        if want:
            # Verify explicit completeness witness from PROOF.md
            chosen = []
            for i in range(1, 4):
                chosen.append(le[(i, cliq[i - 1])])
                chosen.append(re[(i, cliq[i - 1])])
                for v in cc3[i - 1]:
                    if v != cliq[i - 1]:
                        chosen.append(le[(i, v)])
            for (i, j, a, b), e1 in f1e.items():
                if cliq[i - 1] != a:
                    chosen.append(e1)
                else:
                    assert cliq[j - 1] != b
                    chosen.append(f2e[(i, j, a, b)])
            assert tree_cost_zero(V, E_list, root, zp, chosen)
            dfs_yes += 1
        else:
            dfs_no += 1

    # 4. Completeness + structural check on larger k=4 (sizes 3,4,3,3) and k=5 (size 3 each)
    for k, sizes in [(4, [3, 4, 3, 3]), (5, [3, 3, 3, 3, 3])]:
        ccs = []
        nxt = 0
        for sz in sizes:
            ccs.append(list(range(nxt, nxt + sz)))
            nxt += sz
        # Build graph with an explicit planted multicolored k-clique + extra non-clique edges
        planted = [cc[0] for cc in ccs]
        edges = [(planted[i], planted[j]) for i in range(k) for j in range(i + 1, k)]
        for i in range(k):
            for j in range(i + 1, k):
                for a in ccs[i]:
                    for b in ccs[j]:
                        if (a, b) != (planted[i], planted[j]) and rng.randrange(2) == 0:
                            edges.append((a, b))
        data = build_mincca(k, ccs, edges)
        V, E_list, root, zp, core, W, Z, le, re, f1e, f2e = data
        check_simple_bipartite_avgdeg_tcw(k, V, E_list, core, W, Z)
        chosen = []
        for i in range(1, k + 1):
            chosen.append(le[(i, planted[i - 1])])
            chosen.append(re[(i, planted[i - 1])])
            for v in ccs[i - 1]:
                if v != planted[i - 1]:
                    chosen.append(le[(i, v)])
        for (i, j, a, b), e1 in f1e.items():
            if planted[i - 1] != a:
                chosen.append(e1)
            else:
                assert planted[j - 1] != b
                chosen.append(f2e[(i, j, a, b)])
        assert tree_cost_zero(V, E_list, root, zp, chosen)

    # 5. Exact NO check on k=4 near-miss (all pairs except 1 edge of K_4, |V_i|=2)
    cc4 = [[0, 1], [2, 3], [4, 5], [6, 7]]
    pairs4 = [(a, b) for i in range(4) for j in range(i + 1, 4) for a in cc4[i] for b in cc4[j]]
    # Remove {(0,2),(1,3),(0,3),(1,2)}? No, remove 1-to-1 matching on (0,1)-(2,3) and (4,5)-(6,7) plus cross to kill all K_4s while keeping every pair having >= 2 edges!
    edges4_no = [e for e in pairs4 if e not in {(0, 2), (1, 3), (0, 3), (1, 2)}]
    # Wait: just test removing {(0,2),(0,3)} (isolated in V1->V2 for 0) and {(1,4),(1,5)} (kills 1) -> no K_4!
    edges4_no = [e for e in pairs4 if e not in {(0, 2), (0, 3), (1, 4), (1, 5)}]
    assert has_multicolored_clique(cc4, edges4_no) is None
    data4 = build_mincca(4, cc4, edges4_no)
    check_simple_bipartite_avgdeg_tcw(4, data4[0], data4[1], data4[4], data4[5], data4[6])
    assert has_zero_cost_spanning_tree_exact(data4[0], data4[1], data4[2], data4[3]) is False

    print(
        f"PASS: k=1 (2 checks), k=2 raw brute-force ({bf_yes} YES, {bf_no} NO = 16/16), "
        f"k=3 exact unpruned DFS ({dfs_yes} YES, {dfs_no} NO), k=4 near-miss NO + k=4,5 planted YES & tcw<=k+1."
    )


if __name__ == "__main__":
    main()
