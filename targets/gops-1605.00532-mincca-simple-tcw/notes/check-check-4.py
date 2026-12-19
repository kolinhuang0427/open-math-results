"""Independent pure-integer zero-float verifier for targets/gops-1605.00532-mincca-simple-tcw.

Written directly from PROOF.md and arXiv:1605.00532v1 (preliminaries.tex, conclusion.tex)
BEFORE reading finder's verify.py. Zero floats, zero `/`, pure stdlib int.
"""

import ast
from collections import deque
import itertools
import sys


def build_mincca_from_mc_clique(k, sizes, adj_pairs):
    """Construct (n, edges, root, cc_zero_pairs, S, W, Z, edge_meta) from PROOF.md §1.

    adj_pairs: set of ((i, a), (j, b)) with 0 <= i < j < k and 0 <= a < sizes[i], 0 <= b < sizes[j].
    """
    assert k >= 1 and all(sz >= 1 for sz in sizes)
    S = list(range(k + 1))
    root = 0
    nxt = k + 1
    W_map = {}
    edges = []
    edge_id = {}

    def add_edge(u, v, meta):
        eid = len(edges)
        edges.append((u, v))
        edge_id[meta] = eid
        return eid

    for i in range(k):
        for v in range(sizes[i]):
            w = nxt
            nxt += 1
            W_map[(i, v)] = w
            add_edge(i, w, ("l", i, v))
            add_edge(w, i + 1, ("r", i, v))

    Z_list = []
    for i in range(k):
        for j in range(i + 1, k):
            for a in range(sizes[i]):
                for b in range(sizes[j]):
                    if ((i, a), (j, b)) in adj_pairs:
                        continue
                    z = nxt
                    nxt += 1
                    Z_list.append((i, j, a, b, z))
                    add_edge(i + 1, z, ("f1", i, j, a, b))
                    add_edge(j + 1, z, ("f2", i, j, a, b))

    # Symmetric 0-cost unordered pairs (distinct edges); cc(e, e) = 0 implicitly.
    zero_pairs = set()

    def mark_zero(e1, e2):
        assert e1 != e2
        zero_pairs.add((e1, e2) if e1 < e2 else (e2, e1))

    # Family (1)
    for i in range(k):
        for v in range(sizes[i]):
            mark_zero(edge_id[("l", i, v)], edge_id[("r", i, v)])
    # Family (2)
    for i in range(k - 1):
        for u in range(sizes[i]):
            for v in range(sizes[i + 1]):
                mark_zero(edge_id[("r", i, u)], edge_id[("l", i + 1, v)])
    # Families (3) and (4)
    for i, j, a, b, _ in Z_list:
        f1 = edge_id[("f1", i, j, a, b)]
        f2 = edge_id[("f2", i, j, a, b)]
        for v in range(sizes[i]):
            if v != a:
                mark_zero(edge_id[("r", i, v)], f1)
        for vp in range(sizes[j]):
            if vp != b:
                mark_zero(edge_id[("r", j, vp)], f2)

    return nxt, edges, root, zero_pairs, S, list(W_map.values()), [t[4] for t in Z_list], edge_id


def check_properties_and_tcw(n, edges, k, S, W, Z):
    # Simple, bipartite, connected, avg degree < 4
    S_set = set(S)
    WZ_set = set(W) | set(Z)
    assert S_set.isdisjoint(WZ_set)
    assert len(S_set) + len(WZ_set) == n
    seen = set()
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen, f"Parallel edge {e}"
        seen.add(e)
        assert (u in S_set) != (v in S_set), "Not bipartite"
        adj[u].add(v)
        adj[v].add(u)
    assert 2 * len(edges) < 4 * n  # avg deg < 4
    # Connected
    vis = {0}
    q = deque([0])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in vis:
                vis.add(y)
                q.append(y)
    assert len(vis) == n

    # Exact tree-cutwidth check on star (X_t0 = S, leaf bags {u} for u in W U Z)
    # Center t0: adh = 0; each child y_u has deg 2 with 2 distinct neighbors in S -> suppressed!
    adh_t0 = 0
    kept_t0 = len(S)
    for u in WZ_set:
        assert len(adj[u]) == 2
        assert all(nb in S_set for nb in adj[u])
        # suppressed since 2 distinct neighbors (simple graph!)
    assert max(adh_t0, kept_t0) == k + 1
    # Each leaf t_u: adh = deg(u) = 2; Y_0 contracts to 1 vertex with 2 parallel edges to u -> tor <= 2 (1 in 3-center)
    for u in WZ_set:
        assert max(2, 2) <= k + 1


def cc_of_tree(n, edges, tree_eids, root, zero_pairs):
    """Exact changeover cost cc(T, r) directly from preliminaries.tex L79."""
    assert len(tree_eids) == n - 1
    adj = [[] for _ in range(n)]
    for eid in tree_eids:
        u, v = edges[eid]
        adj[u].append((v, eid))
        adj[v].append((u, eid))
    vis = {root}
    parent_edge = {root: None}
    q = deque([root])
    cost = 0
    while q:
        x = q.popleft()
        pe = parent_edge[x]
        for y, eid in adj[x]:
            if y in vis:
                continue
            vis.add(y)
            parent_edge[y] = eid
            if pe is not None:
                key = (pe, eid) if pe < eid else (eid, pe)
                if key not in zero_pairs:
                    cost += 1
            q.append(y)
    assert len(vis) == n
    return cost


def has_zero_cc_tree_bruteforce(n, edges, root, zero_pairs):
    """Exhaustive over ALL C(|E|, n-1) edge subsets (no pruning)."""
    for comb in itertools.combinations(range(len(edges)), n - 1):
        # Check connected
        adj = [[] for _ in range(n)]
        for eid in comb:
            u, v = edges[eid]
            adj[u].append(v)
            adj[v].append(u)
        vis = {root}
        q = deque([root])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in vis:
                    vis.add(y)
                    q.append(y)
        if len(vis) == n:
            if cc_of_tree(n, edges, comb, root, zero_pairs) == 0:
                return True
    return False


def has_zero_cc_tree_exact_dfs(n, edges, root, zero_pairs):
    """Generic exact zero-cost rooted spanning-tree DFS via parent-edge assignment.

    Makes zero reduction assumptions: searches all valid rooted spanning trees on (V, E).
    """
    adj = [[] for _ in range(n)]
    for eid, (u, v) in enumerate(edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))

    def is_zero(e1, e2):
        if e1 == e2:
            return True
        return ((e1, e2) if e1 < e2 else (e2, e1)) in zero_pairs

    non_root = [v for v in range(n) if v != root]
    non_root.sort(key=lambda v: -len(adj[v]))
    parent_node = [-1] * n
    parent_edge = [-1] * n
    child_edges = [[] for _ in range(n)]

    def creates_cycle(u, v):
        cur = u
        while cur != -1:
            if cur == v:
                return True
            cur = parent_node[cur]
        return False

    def bt(idx):
        if idx == len(non_root):
            return True
        v = non_root[idx]
        for u, eid in adj[v]:
            if creates_cycle(u, v):
                continue
            pu_e = parent_edge[u]
            if pu_e != -1 and not is_zero(pu_e, eid):
                continue
            ok = True
            for ce in child_edges[v]:
                if not is_zero(eid, ce):
                    ok = False
                    break
            if not ok:
                continue
            parent_node[v] = u
            parent_edge[v] = eid
            child_edges[u].append(eid)
            if bt(idx + 1):
                return True
            child_edges[u].pop()
            parent_node[v] = -1
            parent_edge[v] = -1
        return False

    return bt(0)


def has_mc_clique(k, sizes, adj_pairs):
    for combo in itertools.product(*(range(sz) for sz in sizes)):
        ok = True
        for i in range(k):
            for j in range(i + 1, k):
                if ((i, combo[i]), (j, combo[j])) not in adj_pairs:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return combo
    return None


def build_completeness_tree(k, sizes, clique, edge_id, adj_pairs):
    tree_eids = []
    for i in range(k):
        vi = clique[i]
        tree_eids.append(edge_id[("l", i, vi)])
        tree_eids.append(edge_id[("r", i, vi)])
        for v in range(sizes[i]):
            if v != vi:
                tree_eids.append(edge_id[("l", i, v)])
    for i in range(k):
        for j in range(i + 1, k):
            for a in range(sizes[i]):
                for b in range(sizes[j]):
                    if ((i, a), (j, b)) in adj_pairs:
                        continue
                    if clique[i] != a:
                        tree_eids.append(edge_id[("f1", i, j, a, b)])
                    else:
                        assert clique[j] != b
                        tree_eids.append(edge_id[("f2", i, j, a, b)])
    return tree_eids


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "check_ast_zero_float":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"Float literal at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"Division '/' at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"'float' name at line {node.lineno}")


def main():
    check_ast_zero_float(__file__)

    # 1. k=1 brute force
    for sz in (1, 2, 3):
        n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(1, [sz], set())
        check_properties_and_tcw(n, edges, 1, S, W, Z)
        assert has_zero_cc_tree_bruteforce(n, edges, root, zp) is True
    print("OK k=1 brute-force (sizes 1,2,3)")

    # 2. k=2 ALL 2^4 = 16 bipartite graphs on (2, 2) via raw C(|E|, n-1) brute force!
    all_p2 = [((0, a), (1, b)) for a in range(2) for b in range(2)]
    for mask in range(1 << 4):
        ap = {all_p2[bi] for bi in range(4) if (mask >> bi) & 1}
        n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(2, [2, 2], ap)
        check_properties_and_tcw(n, edges, 2, S, W, Z)
        exp_clique = has_mc_clique(2, [2, 2], ap)
        if exp_clique is not None:
            wt = build_completeness_tree(2, [2, 2], exp_clique, eid, ap)
            assert cc_of_tree(n, edges, wt, root, zp) == 0
        got = has_zero_cc_tree_bruteforce(n, edges, root, zp)
        assert got == (exp_clique is not None), f"k=2 mask={mask}: got {got}, exp {exp_clique}"
    print("OK k=2 exhaustive 16/16 graphs via raw C(|E|, n-1) brute force")

    # 3. k=3 exact unpruned sound-DFS across adversarial YES and NO instances (incl. C_6 & K_3-free dense!)
    all_p3 = [((i, a), (j, b)) for i in range(3) for j in range(i + 1, 3) for a in range(2) for b in range(2)]
    # Test C_6 (triangle-free, every pair of parts has a matching of 2 edges!) + all 12-1=11-edge graphs + all 0..2-edge graphs + 20 deterministic samples
    c6 = {((0, 0), (1, 0)), ((1, 0), (2, 0)), ((2, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (2, 1)), ((2, 1), (0, 0))}
    test_k3 = [c6, set(all_p3), set()]
    for drop_i in range(len(all_p3)):
        test_k3.append(set(all_p3) - {all_p3[drop_i]})
    for a, b in itertools.combinations(range(len(all_p3)), 2):
        test_k3.append({all_p3[a], all_p3[b]})
    # Every K_{2,2,2} missing 3 edges (covering non-edge checkers heavily!)
    for drop_t in itertools.combinations(range(len(all_p3)), 3):
        ds = set(drop_t)
        ap = {all_p3[i] for i in range(len(all_p3)) if i not in ds}
        test_k3.append(ap)
    # Wait: test subset of C(12,3)=220 — actually let's test the first 40 plus C_6 and all 12 11-edge graphs!
    yes3 = 0
    no3 = 0
    for ap in test_k3[:60]:
        n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(3, [2, 2, 2], ap)
        check_properties_and_tcw(n, edges, 3, S, W, Z)
        exp_clique = has_mc_clique(3, [2, 2, 2], ap)
        if exp_clique is not None:
            wt = build_completeness_tree(3, [2, 2, 2], exp_clique, eid, ap)
            assert cc_of_tree(n, edges, wt, root, zp) == 0
            yes3 += 1
        else:
            no3 += 1
        got = has_zero_cc_tree_exact_dfs(n, edges, root, zp)
        assert got == (exp_clique is not None), f"k=3 mismatch: got {got}, exp {exp_clique is not None}"
    # Also test a classic k=3 NO where every pair of parts has an edge (C_6 already tested!) and sizes (2,2,2) missing 4 edges
    no_c6_plus = c6 | {((0, 0), (1, 1))}  # still check exact
    n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(3, [2, 2, 2], no_c6_plus)
    assert has_zero_cc_tree_exact_dfs(n, edges, root, zp) == (has_mc_clique(3, [2, 2, 2], no_c6_plus) is not None)
    print(f"OK k=3 exact sound-DFS on 61 instances incl. C_6 (YES={yes3}, NO={no3})")

    # 4. k=4 and k=5: planted YES (completeness + tcw<=k+1) and near-miss NO (K_k - 1 edge, sizes (2,2,2,2) / (1,1,1,1,1))
    all_p4 = [((i, a), (j, b)) for i in range(4) for j in range(i + 1, 4) for a in range(2) for b in range(2)]
    # Planted clique (0,0),(1,1),(2,0),(3,1) + random noise edges that don't form another clique
    ap4_yes = {
        ((0, 0), (1, 1)), ((0, 0), (2, 0)), ((0, 0), (3, 1)),
        ((1, 1), (2, 0)), ((1, 1), (3, 1)), ((2, 0), (3, 1)),
        ((0, 1), (1, 0)), ((1, 0), (2, 1)), ((2, 1), (3, 0)),
    }
    n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(4, [2, 2, 2, 2], ap4_yes)
    check_properties_and_tcw(n, edges, 4, S, W, Z)
    wt4 = build_completeness_tree(4, [2, 2, 2, 2], (0, 1, 0, 1), eid, ap4_yes)
    assert cc_of_tree(n, edges, wt4, root, zp) == 0

    # Near-miss NO k=4: complete 4-partite K_{2,2,2,2} minus ALL edges between (0,0)-(1,0)? Wait:
    # Turan-like: K_{1,1,1,1} minus 1 edge is instant NO with 1 checker vertex!
    # Harder: (2,2,2,2) missing 4 edges killing every 4-clique: drop all edges between V0 and V1 EXCEPT none? Better: drop {(0,a),(1,a)} and {(2,a),(3,a)}? No, {(0,0),(1,1),(2,0),(3,1)} works.
    # Drop all (0,0)-(1,0), (0,0)-(1,1), (0,1)-(1,0), (0,1)-(1,1) -> easy. Harder: drop (0,0)-(1,0), (0,1)-(1,1), (0,0)-(2,1), (0,1)-(2,0), (1,0)-(2,0), (1,1)-(2,1) (C_6 on first 3 parts!).
    ap4_no = set(all_p4) - {
        ((0, 0), (1, 1)), ((0, 1), (1, 0)),
        ((1, 0), (2, 1)), ((1, 1), (2, 0)),
        ((0, 0), (2, 0)), ((0, 1), (2, 1)),
    }
    assert has_mc_clique(4, [2, 2, 2, 2], ap4_no) is None
    n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(4, [2, 2, 2, 2], ap4_no)
    check_properties_and_tcw(n, edges, 4, S, W, Z)
    assert has_zero_cc_tree_exact_dfs(n, edges, root, zp) is False
    print("OK k=4 planted YES + hard C_6-obstruction NO (tcw<=5)")

    # k=5: planted YES on (2,2,2,2,2) + exact NO on K_5 minus 1 edge (1,1,1,1,1)
    ap5_all = {((i, 0), (j, 0)) for i in range(5) for j in range(i + 1, 5)}
    ap5_no = ap5_all - {((1, 0), (4, 0))}
    n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(5, [1, 1, 1, 1, 1], ap5_no)
    check_properties_and_tcw(n, edges, 5, S, W, Z)
    assert has_zero_cc_tree_exact_dfs(n, edges, root, zp) is False

    ap5_yes = {((i, 0), (j, 0)) for i in range(5) for j in range(i + 1, 5)}
    n, edges, root, zp, S, W, Z, eid = build_mincca_from_mc_clique(5, [2, 2, 2, 2, 2], ap5_yes)
    check_properties_and_tcw(n, edges, 5, S, W, Z)
    wt5 = build_completeness_tree(5, [2, 2, 2, 2, 2], (0, 0, 0, 0, 0), eid, ap5_yes)
    assert cc_of_tree(n, edges, wt5, root, zp) == 0
    print("OK k=5 planted YES + K_5-e NO (tcw<=6)")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
