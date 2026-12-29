"""Exact zero-float verifier for kante-1508.04718-pwtd-lrw.

Verifies the 25-vertex connected distance-hereditary counterexample G to
Question 1 of Kanté and Kwon (arXiv:1508.04718v2; EJC 74:110-139, 2018):
pw(T_D) = 3 > 2 = lrw(G).
"""

from collections import deque
from itertools import combinations, permutations


def build_split_decomposition():
    """Construct the 22-bag split decomposition D and its 21 marked edges."""
    bags = {}
    marked_edges = []
    unmarked = []

    def add_clique(name, vs):
        vlist = list(vs)
        es = {(a, b) for a in vlist for b in vlist if a != b}
        bags[name] = ("K", vlist, es, None)

    def add_star(name, center, leaves):
        vlist = [center] + list(leaves)
        es = set()
        for lf in leaves:
            es.add((center, lf))
            es.add((lf, center))
        bags[name] = ("S", vlist, es, center)

    add_star("Bv", "c0", ["m_Bv_1", "m_Bv_2", "m_Bv_3"])
    unmarked.append("c0")

    for i in (1, 2, 3):
        add_star(f"Bp_{i}", f"m_Bp_v1_{i}", [f"m_Bp_Bv_{i}", f"m_Bp_v2_{i}"])
        marked_edges.append((f"m_Bv_{i}", f"m_Bp_Bv_{i}"))

        add_clique(f"v1_{i}", [f"m_v1_Bp_{i}", f"m_v1_z1_{i}", f"m_v1_z2_{i}"])
        marked_edges.append((f"m_Bp_v1_{i}", f"m_v1_Bp_{i}"))

        add_clique(f"v2_{i}", [f"m_v2_Bp_{i}", f"b1_{i}", f"b2_{i}"])
        marked_edges.append((f"m_Bp_v2_{i}", f"m_v2_Bp_{i}"))
        unmarked.extend([f"b1_{i}", f"b2_{i}"])

        add_star(f"z1_{i}", f"q1_{i}", [f"m_z1_v1_{i}", f"m_z1_w1_{i}"])
        marked_edges.append((f"m_v1_z1_{i}", f"m_z1_v1_{i}"))
        unmarked.append(f"q1_{i}")

        add_clique(f"w1_{i}", [f"m_w1_z1_{i}", f"x1_{i}", f"x2_{i}"])
        marked_edges.append((f"m_z1_w1_{i}", f"m_w1_z1_{i}"))
        unmarked.extend([f"x1_{i}", f"x2_{i}"])

        add_star(f"z2_{i}", f"q2_{i}", [f"m_z2_v1_{i}", f"m_z2_w2_{i}"])
        marked_edges.append((f"m_v1_z2_{i}", f"m_z2_v1_{i}"))
        unmarked.append(f"q2_{i}")

        add_clique(f"w2_{i}", [f"m_w2_z2_{i}", f"x3_{i}", f"x4_{i}"])
        marked_edges.append((f"m_z2_w2_{i}", f"m_w2_z2_{i}"))
        unmarked.extend([f"x3_{i}", f"x4_{i}"])

    return bags, marked_edges, unmarked


def recompose_from_linkedness(bags, marked_edges, unmarked):
    """Build G from D via alternating unmarked-marked paths."""
    unm_adj = {}
    for btype, vlist, es, center in bags.values():
        for a, b in es:
            unm_adj.setdefault(a, []).append(b)
    mk_adj = {}
    for a, b in marked_edges:
        mk_adj.setdefault(a, []).append(b)
        mk_adj.setdefault(b, []).append(a)

    unm_set = set(unmarked)
    adj = {v: set() for v in unmarked}
    for src in unmarked:
        seen = set()
        q = deque()
        for nxt in unm_adj.get(src, []):
            q.append((nxt, True))
            seen.add((nxt, True))
        while q:
            u, last_u = q.popleft()
            if last_u and u in unm_set and u != src:
                adj[src].add(u)
            if last_u:
                for nxt in mk_adj.get(u, []):
                    if (nxt, False) not in seen:
                        seen.add((nxt, False))
                        q.append((nxt, False))
            else:
                for nxt in unm_adj.get(u, []):
                    if (nxt, True) not in seen:
                        seen.add((nxt, True))
                        q.append((nxt, True))
    return adj


def explicit_graph_edges():
    """Explicit edge set of the 25-vertex graph G from COUNTEREXAMPLE.md."""
    edges = set()

    def ae(u, v):
        edges.add((u, v) if u < v else (v, u))

    for i in (1, 2, 3):
        q1, q2 = f"q1_{i}", f"q2_{i}"
        b1, b2 = f"b1_{i}", f"b2_{i}"
        x1, x2, x3, x4 = f"x1_{i}", f"x2_{i}", f"x3_{i}", f"x4_{i}"
        ae("c0", q1)
        ae("c0", q2)
        ae(q1, q2)
        ae(q1, b1)
        ae(q1, b2)
        ae(q2, b1)
        ae(q2, b2)
        ae(b1, b2)
        ae(q1, x1)
        ae(q1, x2)
        ae(x1, x2)
        ae(q2, x3)
        ae(q2, x4)
        ae(x3, x4)
    return edges


def gf2_rank(rows):
    basis = []
    for r in rows:
        x = r
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def cut_rank_gf2(adj, left, right):
    rows = []
    for u in left:
        mask = 0
        nu = adj[u]
        for j, v in enumerate(right):
            if v in nu:
                mask |= 1 << j
        rows.append(mask)
    return gf2_rank(rows)


def is_connected(adj):
    nodes = list(adj.keys())
    seen = {nodes[0]}
    q = deque([nodes[0]])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == len(nodes)


def build_tree_td(bags, marked_edges):
    v_to_bag = {}
    for bname, (_, vlist, _, _) in bags.items():
        for v in vlist:
            v_to_bag[v] = bname
    t_adj = {bname: set() for bname in bags}
    for u, v in marked_edges:
        bu, bv = v_to_bag[u], v_to_bag[v]
        assert bu != bv
        t_adj[bu].add(bv)
        t_adj[bv].add(bu)
    return t_adj, v_to_bag


def verify_suite_1_split_decomp_and_graph():
    bags, marked_edges, unmarked = build_split_decomposition()
    assert len(bags) == 22
    assert len(marked_edges) == 21
    assert len(unmarked) == 25 and len(set(unmarked)) == 25

    v_to_bag = {}
    all_verts = set()
    for bname, (btype, vlist, es, center) in bags.items():
        assert len(vlist) >= 3
        assert len(set(vlist)) == len(vlist)
        assert btype in ("K", "S")
        if btype == "K":
            assert len(es) == len(vlist) * (len(vlist) - 1)
        else:
            assert center in vlist
            assert len(es) == 2 * (len(vlist) - 1)
        for v in vlist:
            assert v not in all_verts
            all_verts.add(v)
            v_to_bag[v] = bname

    # Each marked vertex appears in exactly one marked edge; unmarked vertices in none.
    unm_set = set(unmarked)
    mk_deg = {v: 0 for v in all_verts}
    for u, v in marked_edges:
        mk_deg[u] += 1
        mk_deg[v] += 1
    for v in all_verts:
        if v in unm_set:
            assert mk_deg[v] == 0
        else:
            assert mk_deg[v] == 1

    # Bouchet canonicality: no marked edge of type KK or S_p S_c.
    def vtype(v):
        btype, _, _, center = bags[v_to_bag[v]]
        if btype == "K":
            return "K"
        return "Sc" if v == center else "Sp"

    edge_types = set()
    for u, v in marked_edges:
        tu, tv = vtype(u), vtype(v)
        assert (tu, tv) != ("K", "K"), (u, v)
        assert (tu, tv) not in (("Sp", "Sc"), ("Sc", "Sp")), (u, v)
        edge_types.add((tu, tv))

    # Build T_D and verify it is a tree.
    t_adj, _ = build_tree_td(bags, marked_edges)
    assert is_connected(t_adj)
    assert sum(len(vs) for vs in t_adj.values()) == 2 * 21

    # Recompose G and compare against the explicit edge list in COUNTEREXAMPLE.md.
    adj = recompose_from_linkedness(bags, marked_edges, unmarked)
    assert is_connected(adj)
    got_edges = set()
    for u, nu in adj.items():
        assert u not in nu
        for v in nu:
            assert u in adj[v]
            got_edges.add((u, v) if u < v else (v, u))
    exp_edges = explicit_graph_edges()
    assert got_edges == exp_edges, (len(got_edges), len(exp_edges))
    assert len(got_edges) == 42

    # Directly verify every one of the 21 marked edges induces a valid split of G.
    for idx in range(len(marked_edges)):
        u, v = marked_edges[idx]
        bu, bv = v_to_bag[u], v_to_bag[v]
        # Component of T_D - {bu, bv} containing bu:
        seen_bags = {bu}
        q = deque([bu])
        while q:
            b = q.popleft()
            for nb in t_adj[b]:
                if (b == bu and nb == bv) or (b == bv and nb == bu):
                    continue
                if nb not in seen_bags:
                    seen_bags.add(nb)
                    q.append(nb)
        side_a = [x for x in unmarked if v_to_bag[x] in seen_bags]
        side_b = [x for x in unmarked if v_to_bag[x] not in seen_bags]
        assert len(side_a) >= 2 and len(side_b) >= 2
        assert cut_rank_gf2(adj, side_a, side_b) == 1

    # Direct forbidden-subgraph sanity check for house (5 verts), gem (5 verts), C_5 (5 verts).
    nodes = sorted(unmarked)
    for sub in combinations(nodes, 5):
        degs = [sum(1 for w in sub if w in adj[v]) for v in sub]
        # C_5: all degrees 2; house: degrees (2,2,2,3,3); gem: degrees (2,2,3,3,4).
        sd = sorted(degs)
        if sd == [2, 2, 2, 2, 2]:
            raise AssertionError(f"induced C_5: {sub}")
        if sd == [2, 2, 2, 3, 3]:
            # Check connected complement? House complement is P_5 (connected, degs 1,1,2,2,2).
            cdegs = sorted(4 - d for d in degs)
            if cdegs == [1, 1, 2, 2, 2]:
                # verify house specifically (edge between deg-3 verts, no triangle on deg-2s)
                c_adj = {v: {w for w in sub if w != v and w not in adj[v]} for v in sub}
                if is_connected(c_adj):
                    raise AssertionError(f"induced house: {sub}")
        if sd == [2, 2, 3, 3, 4]:
            # Gem = K_1 join P_4: the 4 non-universal vertices induce P_4 (degs 1,1,2,2).
            rest = [v for v in sub if sum(1 for w in sub if w in adj[v]) < 4]
            rdegs = sorted(sum(1 for w in rest if w in adj[v]) for v in rest)
            r_adj = {v: {w for w in rest if w in adj[v]} for v in rest}
            if rdegs == [1, 1, 2, 2] and is_connected(r_adj):
                raise AssertionError(f"induced gem: {sub}")

    print(
        f"SUITE 1 PASS: |V(G)|=25, |E(G)|=42, |bags|=22, |marked|=21, "
        f"canonical_types={sorted(edge_types)}, all 21 splits rank 1, 0 house/gem/C_5"
    )
    return bags, marked_edges, unmarked, adj, t_adj


def vs_exact_bruteforce(sub_adj):
    nodes = list(sub_adj.keys())
    best = len(nodes)
    for perm in permutations(nodes):
        pos = {v: i for i, v in enumerate(perm)}
        cur = 0
        for i in range(len(perm)):
            cnt = 0
            for v in perm[: i + 1]:
                if any(pos[w] > i for w in sub_adj[v]):
                    cnt += 1
            if cnt > cur:
                cur = cnt
                if cur >= best:
                    break
        if cur < best:
            best = cur
    return best


def verify_path_decomp(tree_adj, bags_seq, max_width):
    nodes = set(tree_adj.keys())
    covered = set()
    for b in bags_seq:
        assert len(b) <= max_width + 1
        covered |= set(b)
    assert covered == nodes
    # Edge coverage.
    for u, nu in tree_adj.items():
        for v in nu:
            assert any(u in b and v in b for b in bags_seq), (u, v)
    # Connectivity of each vertex's interval.
    for v in nodes:
        idxs = [i for i, b in enumerate(bags_seq) if v in b]
        assert idxs and idxs[-1] - idxs[0] + 1 == len(idxs), v


def verify_suite_2_pathwidth_td(t_adj):
    # Check each branch C_i is isomorphic to S_{2,2,2} and has exact pw == 2.
    for i in (1, 2, 3):
        b_nodes = [f"v1_{i}", f"z1_{i}", f"w1_{i}", f"z2_{i}", f"w2_{i}", f"Bp_{i}", f"v2_{i}"]
        b_set = set(b_nodes)
        sub_adj = {u: [w for w in t_adj[u] if w in b_set] for u in b_nodes}
        assert vs_exact_bruteforce(sub_adj) == 2

    # Exact frontier BFS proving T_D has vertex separation (= pathwidth) > 2.
    nodes = sorted(t_adj.keys())

    def comps_without(s_set):
        seen = set(s_set)
        comps = []
        for u in nodes:
            if u not in seen:
                comp = []
                q = deque([u])
                seen.add(u)
                while q:
                    x = q.popleft()
                    comp.append(x)
                    for y in t_adj[x]:
                        if y not in seen:
                            seen.add(y)
                            q.append(y)
                comps.append(frozenset(comp))
        return comps

    def has_vs_at_most(k):
        def canon(placed):
            frontier = frozenset(v for v in placed if any(w not in placed for w in t_adj[v]))
            if len(frontier) > k:
                return None
            comps = comps_without(frontier)
            full_marks = tuple(sorted(min(c) for c in comps if c <= placed))
            return (frontier, full_marks)

        start = frozenset()
        sk = canon(start)
        seen = {sk}
        q = deque([(sk, start)])
        while q:
            _, placed = q.popleft()
            if len(placed) == len(nodes):
                return True
            for v in nodes:
                if v in placed:
                    continue
                p2 = placed | {v}
                k2 = canon(p2)
                if k2 is not None and k2 not in seen:
                    seen.add(k2)
                    q.append((k2, p2))
        return False

    assert not has_vs_at_most(2), "T_D should have pw > 2"
    assert has_vs_at_most(3), "T_D should have pw <= 3"

    # Explicit width-3 path decomposition of T_D.
    bags_seq = []
    for i in (1, 2, 3):
        bags_seq.extend([
            {"Bv", f"v1_{i}", f"z1_{i}", f"w1_{i}"},
            {"Bv", f"v1_{i}", f"z2_{i}", f"w2_{i}"},
            {"Bv", f"v1_{i}", f"Bp_{i}", f"v2_{i}"},
        ])
    verify_path_decomp(t_adj, bags_seq, 3)
    print("SUITE 2 PASS: each C_i has exact pw=2 (7! check); T_D has exact pw=3 (frontier BFS + explicit width-3 PD)")


def verify_suite_3_linear_rank_width(adj):
    def branch(i):
        return [f"x1_{i}", f"x2_{i}", f"q1_{i}", f"b1_{i}", f"b2_{i}", f"q2_{i}", f"x3_{i}", f"x4_{i}"]

    order = branch(1) + ["c0"] + branch(2) + branch(3)
    assert len(order) == 25 and set(order) == set(adj.keys())
    ranks = []
    for cut in range(1, len(order)):
        rk = cut_rank_gf2(adj, order[:cut], order[cut:])
        assert rk <= 2, (cut, rk)
        ranks.append(rk)
    assert max(ranks) == 2

    # Induced 7-vertex S_{2,2,2} lower bound: exact check over all 7! = 5040 orderings.
    sub_nodes = ["c0", "q1_1", "x1_1", "q1_2", "x1_2", "q1_3", "x1_3"]
    sub_set = set(sub_nodes)
    sub_adj = {u: {w for w in adj[u] if w in sub_set} for u in sub_nodes}
    expected_sub_edges = {
        ("c0", "q1_1"), ("q1_1", "x1_1"),
        ("c0", "q1_2"), ("q1_2", "x1_2"),
        ("c0", "q1_3"), ("q1_3", "x1_3"),
    }
    got_sub_edges = {(u, v) if u < v else (v, u) for u, nu in sub_adj.items() for v in nu}
    norm_exp = {(u, v) if u < v else (v, u) for u, v in expected_sub_edges}
    assert got_sub_edges == norm_exp

    min_lrw = len(sub_nodes)
    for perm in permutations(sub_nodes):
        best_cut = 0
        for cut in range(1, len(perm)):
            rk = cut_rank_gf2(sub_adj, perm[:cut], perm[cut:])
            if rk > best_cut:
                best_cut = rk
                if best_cut >= min_lrw:
                    break
        if best_cut < min_lrw:
            min_lrw = best_cut
    assert min_lrw == 2

    # Bonus: verify canonical limb L_1 (branch 1 with c0 removed) has lrw == 1.
    l1_order = branch(1)
    l1_set = set(l1_order)
    l1_adj = {u: {w for w in adj[u] if w in l1_set} for u in l1_order}
    l1_max = max(cut_rank_gf2(l1_adj, l1_order[:c], l1_order[c:]) for c in range(1, len(l1_order)))
    assert l1_max == 1

    print(
        f"SUITE 3 PASS: explicit 25-vert ordering max_cutrk={max(ranks)} "
        f"(ranks={ranks}); induced S_{{2,2,2}} min_lrw={min_lrw} (all 5040 perms); L_1 lrw={l1_max}"
    )


def main():
    _, _, _, adj, t_adj = verify_suite_1_split_decomp_and_graph()
    verify_suite_2_pathwidth_td(t_adj)
    verify_suite_3_linear_rank_width(adj)
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
