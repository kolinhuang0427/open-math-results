"""Pure-Python, zero-float, AST-audited verification for:
  Adler, Gottlob, & Grohe (2005), EuroComb 2005 DMTCS proc. AE, pp. 5-10, Theorem 8:
  Strict separation hbramble-no(H_7) = 2 < 3 = mw(H_7) = ghw(H_7) = hw(H_7).
"""
import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert False, f"Disallowed ImportFrom: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), f"Disallowed BinOp: {type(node.op).__name__}"
        elif isinstance(node, ast.AugAssign):
            assert isinstance(node.op, allowed_binops), f"Disallowed AugAssign: {type(node.op).__name__}"
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, (ast.UAdd, ast.USub, ast.Not)), f"Disallowed UnaryOp: {type(node.op).__name__}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in {"float", "eval", "exec", "pow", "divmod"}, (
                    f"Disallowed call: {node.func.id}"
                )


def subsets_of_size(items, k):
    if k == 0:
        return [()]
    if k > len(items):
        return []
    out = []
    n = len(items)
    for i in range(n):
        head = items[i]
        for tail in subsets_of_size(items[i + 1 :], k - 1):
            out.append((head,) + tail)
    return out


def all_nonempty_subsets(items):
    out = []
    for r in range(1, len(items) + 1):
        out.extend(subsets_of_size(items, r))
    return out


def build_primal_adj(n, edges):
    adj = [set() for _ in range(n)]
    for e in edges:
        for u in e:
            for v in e:
                if u != v:
                    adj[u].add(v)
    return adj


def union_edges(edges, idxs):
    res = set()
    for i in idxs:
        res.update(edges[i])
    return res


def is_connected(adj, subset):
    if not subset:
        return False
    start = min(subset)
    visited = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v in subset and v not in visited:
                visited.add(v)
                stack.append(v)
    return len(visited) == len(subset)


def components_avoiding(n, adj, blocked):
    remaining = set(range(n)).difference(blocked)
    comps = []
    while remaining:
        start = min(remaining)
        comp = {start}
        remaining.remove(start)
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v in remaining:
                    remaining.remove(v)
                    comp.add(v)
                    stack.append(v)
        comps.append(tuple(sorted(comp)))
    comps.sort()
    return comps


def sets_touch(edges, s1, s2):
    if not s1.isdisjoint(s2):
        return True
    for e in edges:
        if (not e.isdisjoint(s1)) and (not e.isdisjoint(s2)):
            return True
    return False


def reachable_avoiding(n, adj, start_set, target_set, blocked):
    allowed = set(range(n)).difference(blocked)
    vis = set(start_set).intersection(allowed)
    if not vis.isdisjoint(target_set):
        return True
    frontier = list(vis)
    while frontier:
        u = frontier.pop()
        for v in adj[u]:
            if v in allowed and v not in vis:
                if v in target_set:
                    return True
                vis.add(v)
                frontier.append(v)
    return False


def has_k_marshal_win_exact(n, edges, k):
    """Returns (marshal_wins, alive_dict) for the non-monotone robber-and-k-marshals game
    with flight-blocking set (union M) cap (union N).
    """
    m = len(edges)
    adj = build_primal_adj(n, edges)
    states = []
    for r in range(k + 1):
        states.extend(subsets_of_size(list(range(m)), r))
    um = {M: union_edges(edges, M) for M in states}
    alive = {M: set(components_avoiding(n, adj, um[M])) for M in states}
    changed = True
    while changed:
        changed = False
        for M in states:
            dead = []
            for C in alive[M]:
                c_set = set(C)
                for N in states:
                    blk = um[M].intersection(um[N])
                    ok = False
                    for D in alive[N]:
                        if reachable_avoiding(n, adj, c_set, set(D), blk):
                            ok = True
                            break
                    if not ok:
                        dead.append(C)
                        break
            for C in dead:
                alive[M].remove(C)
                changed = True
    return (len(alive[()]) == 0), alive


def has_hb_at_least_3(n, edges):
    """Exact pure-Python check for a bramble of hyper-order >= 3 on small H (n <= 7)
    via the 4-pair necessary-tuple test, plus general check if needed.
    """
    adj = build_primal_adj(n, edges)
    m = len(edges)
    conn = [frozenset(s) for s in all_nonempty_subsets(list(range(n))) if is_connected(adj, set(s))]
    # Check if any single pair already hits all connected sets
    pairs = subsets_of_size(list(range(m)), 2)
    missed = []
    for p in pairs:
        u = union_edges(edges, p)
        ms = [c for c in conn if c.isdisjoint(u)]
        if not ms:
            return False
        missed.append((len(ms), p, ms))
    missed.sort(key=lambda x: x[0])
    # Branch-and-bound over all connected sets? Pick the smallest 4 missed lists whose
    # Cartesian product has no pairwise-touching tuple; if none found among first 6, recurse.
    # For general minimality checks (where mw<=2, hb<=2), checking exact backtrack on
    # maximal-pruned missed lists with a quick 4-list certificate covers all deletions!
    small = [x[2] for x in missed]
    # First quick check: any 2 pairs with no touching cross-pair
    for i in range(len(small)):
        for j in range(i + 1, len(small)):
            if not any(sets_touch(edges, a, b) for a in small[i] for b in small[j]):
                return False
    # Exact backtracking to find a subset B of conn pairwise touching and hitting all missed lists
    # Order missed lists smallest-first; for each uncovered missed list, branch on picking one element
    def bt(chosen, idx_list):
        # Find smallest uncovered missed list
        best = None
        best_cands = None
        for idx in idx_list:
            ms = small[idx]
            covered = False
            for c in chosen:
                if c in ms:
                    covered = True
                    break
            if covered:
                continue
            cands = [x for x in ms if all(sets_touch(edges, x, c) for c in chosen)]
            if not cands:
                return False
            if best_cands is None or len(cands) < len(best_cands):
                best = idx
                best_cands = cands
        if best is None:
            return True
        rem = [idx for idx in idx_list if idx != best]
        for x in best_cands:
            if bt(chosen + [x], rem):
                return True
        return False

    return bt([], list(range(len(small))))


def main():
    ast_audit(__file__)

    # Define H_7 = (V, E)
    n = 7
    edges_raw = [
        [1, 2],
        [1, 5],
        [2, 6],
        [3, 4],
        [3, 5],
        [4, 6],
        [5, 6],
        [0, 1, 3],
        [0, 2, 4],
    ]
    edges = [frozenset(e) for e in edges_raw]
    m = len(edges)
    assert n == 7 and m == 9
    assert all(len(e) >= 1 for e in edges)
    assert all(v in union_edges(edges, list(range(m))) for v in range(n))
    # Sperner check
    for i in range(m):
        for j in range(m):
            if i != j:
                assert not edges[i].issubset(edges[j]), f"Non-Sperner: {i} subset {j}"
    sizes = [len(e) for e in edges]
    degs = [sum(1 for e in edges if v in e) for v in range(n)]
    assert sizes == [2, 2, 2, 2, 2, 2, 2, 3, 3]
    assert degs == [2, 3, 3, 3, 3, 3, 3]

    adj = build_primal_adj(n, edges)

    # Verify automorphisms (1 2)(3 4)(5 6) and (1 3)(2 4)
    edge_set = {tuple(sorted(e)) for e in edges}
    for aut in [
        {0: 0, 1: 2, 2: 1, 3: 4, 4: 3, 5: 6, 6: 5},
        {0: 0, 1: 3, 3: 1, 2: 4, 4: 2, 5: 5, 6: 6},
    ]:
        mapped = {tuple(sorted(aut[v] for v in e)) for e in edges}
        assert mapped == edge_set

    # Verify closed primal neighborhoods
    expected_nb = {
        0: {0, 1, 2, 3, 4},
        1: {0, 1, 2, 3, 5},
        2: {0, 1, 2, 4, 6},
        3: {0, 1, 3, 4, 5},
        4: {0, 2, 3, 4, 6},
        5: {1, 3, 5, 6},
        6: {2, 4, 5, 6},
    }
    for v in range(n):
        assert adj[v].union({v}) == expected_nb[v]

    # 1. Verify hbramble-no(H_7) >= 2 via explicit bramble B_2 = {{0}, {1}, {2}}
    b2 = [frozenset({0}), frozenset({1}), frozenset({2})]
    for x in b2:
        assert is_connected(adj, set(x))
    for i in range(len(b2)):
        for j in range(i + 1, len(b2)):
            assert sets_touch(edges, b2[i], b2[j])
    for e in edges:
        assert not all(not e.isdisjoint(x) for x in b2), f"Single edge {e} hits all of B_2"

    # 2. Verify hbramble-no(H_7) <= 2 directly via the 4-pair proof AND full 36-tuple check
    conn_all = [frozenset(s) for s in all_nonempty_subsets(list(range(n))) if is_connected(adj, set(s))]
    assert len(conn_all) == 106
    cert_pairs = [
        ((6, 7), [{2}, {4}, {2, 4}]),
        ((6, 8), [{1}, {3}, {1, 3}]),
        ((1, 8), [{3}, {6}]),
        ((5, 7), [{2}, {5}]),
    ]
    missed_lists = []
    for pair, expected in cert_pairs:
        u = union_edges(edges, pair)
        actual = [set(c) for c in conn_all if c.isdisjoint(u)]
        assert len(actual) == len(expected)
        assert all(s in expected for s in actual)
        missed_lists.append([frozenset(s) for s in actual])

    # Check the human-readable exclusion statements
    assert all(not sets_touch(edges, frozenset({6}), b) for b in missed_lists[1])
    assert not sets_touch(edges, frozenset({2}), frozenset({3}))
    assert all(not sets_touch(edges, frozenset({5}), a) for a in missed_lists[0])

    # Also check ALL 3 x 3 x 2 x 2 = 36 tuples fail pairwise touching
    tuple_count = 0
    for a in missed_lists[0]:
        for b in missed_lists[1]:
            for c in missed_lists[2]:
                for d in missed_lists[3]:
                    tuple_count = tuple_count + 1
                    chosen = [a, b, c, d]
                    all_touch = True
                    for i in range(4):
                        for j in range(i + 1, 4):
                            if not sets_touch(edges, chosen[i], chosen[j]):
                                all_touch = False
                    assert not all_touch, f"Unexpected touching 4-tuple: {chosen}"
    assert tuple_count == 36
    assert not has_hb_at_least_3(n, edges)

    # 3. Verify mw(H_7) >= 3 via explicit winning robber strategy sigma on all 46 states
    states = []
    for r in range(3):
        states.extend(subsets_of_size(list(range(m)), r))
    assert len(states) == 46

    special = {
        (0, 3): (5, 6),
        (1, 8): (3,),
        (2, 7): (4,),
        (4, 8): (1,),
        (5, 7): (2,),
    }
    sigma = {}
    um = {}
    for M in states:
        uM = union_edges(edges, M)
        um[M] = uM
        comps = components_avoiding(n, adj, uM)
        if M in special:
            assert len(comps) == 2
            assert special[M] in comps
            sigma[M] = special[M]
        else:
            assert len(comps) == 1, f"Expected 1 component for {M}, got {comps}"
            sigma[M] = comps[0]

    # Verify every component axiom for sigma[M]
    for M in states:
        comp = set(sigma[M])
        uM = um[M]
        assert len(comp) >= 1
        assert comp.isdisjoint(uM)
        assert is_connected(adj, comp)
        outside = set(range(n)).difference(uM).difference(comp)
        for e in edges:
            assert e.isdisjoint(comp) or e.isdisjoint(outside)

    # Verify all 46 x 46 = 2116 robber transitions (both (uM cap uN) and u(M cap N))
    non_touching = []
    trans_count = 0
    for M in states:
        sM = set(sigma[M])
        for N in states:
            sN = set(sigma[N])
            trans_count = trans_count + 1
            blk_strong = um[M].intersection(um[N])
            assert sM.isdisjoint(blk_strong) and sN.isdisjoint(blk_strong)
            assert reachable_avoiding(n, adj, sM, sN, blk_strong), (
                f"Robber trapped: {M} -> {N}"
            )
            # Weaker-for-marshals blocked set union(M cap N) subset blk_strong
            stay = set(M).intersection(set(N))
            blk_weak = union_edges(edges, sorted(stay))
            assert blk_weak.issubset(blk_strong)
            if M < N and not sets_touch(edges, sM, sN):
                non_touching.append((M, sigma[M], N, sigma[N]))
    assert trans_count == 2116
    assert non_touching == [
        ((1, 8), (3,), (5, 7), (2,)),
        ((2, 7), (4,), (4, 8), (1,)),
    ]

    # Verify explicit escape paths for the two non-touching pairs
    assert um[(1, 8)].intersection(um[(5, 7)]) == {0, 1, 4}
    assert {3, 5}.issubset(edges[4]) and {5, 6}.issubset(edges[6]) and {6, 2}.issubset(edges[2])
    assert {3, 5, 6, 2}.isdisjoint({0, 1, 4})
    assert um[(2, 7)].intersection(um[(4, 8)]) == {0, 2, 3}
    assert {4, 6}.issubset(edges[5]) and {6, 5}.issubset(edges[6]) and {5, 1}.issubset(edges[1])
    assert {4, 6, 5, 1}.isdisjoint({0, 2, 3})

    # Verify hyper-haven monotonicity: M1 subset M2 => sigma(M2) subset sigma(M1)
    for M1 in states:
        sM1 = set(M1)
        for M2 in states:
            if sM1.issubset(set(M2)):
                assert set(sigma[M2]).issubset(set(sigma[M1]))

    # Cross-check uniqueness of winning robber positions via full fixpoint
    win2, alive2 = has_k_marshal_win_exact(n, edges, 2)
    assert not win2
    for M in states:
        assert alive2[M] == {sigma[M]}

    # 4. Verify mw(H_7) <= ghw(H_7) <= hw(H_7) <= 3 via single-bag cover {e6, e7, e8}
    assert union_edges(edges, (6, 7, 8)) == set(range(n))

    # 5. Verify hlink(H_7) = 2
    m0 = (0, 1, 2)
    for sr in range(2):
        for S in subsets_of_size(list(range(m)), sr):
            uS = union_edges(edges, S)
            comps = components_avoiding(n, adj, uS)
            assert any(
                sum(1 for i in m0 if not edges[i].isdisjoint(set(c))) * 2 > len(m0)
                for c in comps
            )
    for M in all_nonempty_subsets(list(range(m))):
        found_sep = False
        for sr in range(3):
            for S in subsets_of_size(list(range(m)), sr):
                uS = union_edges(edges, S)
                comps = components_avoiding(n, adj, uS)
                if not any(
                    sum(1 for i in M if not edges[i].isdisjoint(set(c))) * 2 > len(M)
                    for c in comps
                ):
                    found_sep = True
                    break
            if found_sep:
                break
        assert found_sep, f"Found 3-hyperlinked set: {M}"

    # 6. Verify edge- and vertex-deletion minimality
    for i in range(m):
        sub_e = edges[:i] + edges[i + 1 :]
        w2, _ = has_k_marshal_win_exact(n, sub_e, 2)
        assert w2, f"Edge {i} deletion still has mw>=3"
        assert not has_hb_at_least_3(n, sub_e)
    for v in range(n):
        sub_raw = []
        seen = set()
        for e in edges_raw:
            ne = tuple(sorted(u if u < v else u - 1 for u in e if u != v))
            if ne and ne not in seen:
                seen.add(ne)
                sub_raw.append(frozenset(ne))
        w2, _ = has_k_marshal_win_exact(n - 1, sub_raw, 2)
        assert w2, f"Vertex {v} deletion still has mw>=3"
        assert not has_hb_at_least_3(n - 1, sub_raw)

    print("H_7: n=7, m=9, Sperner=True, hlink=2, hbramble-no=2, mw=ghw=hw=3")
    print("Checked 106 connected subsets, 36 proof tuples, 2116 marshal transitions, 511 hlink subsets, 16 deletions.")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
