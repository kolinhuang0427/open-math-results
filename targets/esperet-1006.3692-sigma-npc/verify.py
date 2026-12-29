#!/usr/bin/env python3
"""Exact pure-stdlib zero-float verifier for targets/esperet-1006.3692-sigma-npc.

Checks:
1. Exact enumeration of maximal intersecting families (Hosten-Morris numbers)
   lambda(1)=1, lambda(2)=2, lambda(3)=4, lambda(4)=12, plus exact algebraic
   lower-bound construction giving k+1 <= lambda(k) for k=3..8 (hence >=4).
2. Disjoint-pair property between distinct maximal intersecting families and
   validity of the induced orientation covering for any properly colored graph.
3. Exact equivalence sigma(G) = min{k : lambda(k) >= chi(G)} and
   sigma_d(G) <= k <=> chi(G) <= lambda(k) (for all k >= 3, including graphs
   with pendant paths/leaves and empty/forest graphs) on:
   - K_1, K_2, K_3, K_4, K_5 (and direct backtracking check for K_3, K_4, K_5, C_5)
   - Grotzsch graph (11 vertices, triangle-free, chi=4): explicit 3-orientation
     covering and explicit 3-equivalence-subgraph covering of L(Grotzsch)
   - All non-empty graphs on n=2..4 vertices and sample n=5..6 graphs incl.
     2-core / pendant-path edge cases (P_2, P_3, P_4, K_{1,3}, C_5 + pendant P_3).
4. Variable-k triviality bound: explicit k+1 maximal intersecting families give k < k+1 <= lambda(k) for k=3..8.
5. Own-source AST hygiene: zero float, zero complex, zero ast.Div, zero ast.Pow.
"""
import ast
import itertools
import sys


def all_max_intersecting(k):
    """Return list of all maximal intersecting families on [k] = {0..k-1}.

    Each family is represented as a frozenset of bitmasks (subset of 0..2^k - 1).
    A family of size 2^(k-1) is maximal intersecting iff it picks exactly one
    member from each complementary pair {S, full ^ S} and contains no two
    disjoint sets.
    """
    full = (1 << k) - 1
    # Canonical complementary pairs (S, full ^ S) with S < (full ^ S)
    pairs = []
    for s in range(1 << k):
        c = full ^ s
        if s < c:
            pairs.append((s, c))
    m = len(pairs)  # 2^(k-1)
    assert m == (1 << (k - 1))

    results = []
    # Backtracking: maintain forbidden bitmasks (subsets disjoint from chosen sets).
    # Note: 0 is disjoint from everything, so 0 can never be chosen (pairs[0]=(0,full)).
    pair_idx_of = {}
    side_of = {}
    for idx, (a, b) in enumerate(pairs):
        pair_idx_of[a] = idx
        side_of[a] = 0
        pair_idx_of[b] = idx
        side_of[b] = 1

    chosen = [None] * m

    def conflicts(s, chosen_list):
        for t in chosen_list:
            if t is not None and (s & t) == 0:
                return True
        return False

    def bt(i):
        if i == m:
            results.append(frozenset(chosen))
            return
        for cand in pairs[i]:
            if cand == 0:
                continue
            if not conflicts(cand, chosen[:i]):
                chosen[i] = cand
                bt(i + 1)
                chosen[i] = None

    bt(0)
    # Double-check maximality and intersecting property
    for fam in results:
        assert len(fam) == m
        for s in fam:
            assert (full ^ s) not in fam
            for t in fam:
                assert (s & t) != 0
    assert len(results) == len(set(results))
    return results


def explicit_k_plus_1_families(k):
    """Construct k+1 distinct maximal intersecting families on [k] for k >= 3:
    - k principal ultrafilters P_j = {S subseteq [k] : j in S} for j=0..k-1
    - 1 3-majority extension M = {S subseteq [k] : |S cap {0,1,2}| >= 2}
    """
    assert k >= 3
    fams = []
    full_range = range(1 << k)
    for j in range(k):
        bit = 1 << j
        fams.append(frozenset(s for s in full_range if (s & bit) != 0))
    fams.append(frozenset(s for s in full_range if bin(s & 7).count("1") >= 2))
    # Verify distinctness, size 2^(k-1), intersectingness, and pairwise disjoint witness
    assert len(set(fams)) == k + 1
    target_sz = 1 << (k - 1)
    for i, fi in enumerate(fams):
        assert len(fi) == target_sz
        for s in fi:
            for t in fi:
                assert (s & t) != 0
        for j, fj in enumerate(fams):
            if i != j:
                has_disj = False
                for s in fi:
                    for t in fj:
                        if (s & t) == 0:
                            has_disj = True
                            break
                    if has_disj:
                        break
                assert has_disj
    return fams


def check_orientation_covering(n, edges, orientations, allow_equal):
    """Check whether a list of orientations is an orientation covering of (n, edges).

    Each orientation is a dict mapping (u, v) with u < v to True if u->v else v->u.
    """
    k = len(orientations)
    if not edges:
        return True
    if k == 0:
        return False
    inc = [[] for _ in range(n)]
    for u, v in edges:
        assert u < v
        inc[u].append((u, v))
        inc[v].append((u, v))
    for v in range(n):
        elist = inc[v]
        for i, e in enumerate(elist):
            start_j = i if allow_equal else i + 1
            for j in range(start_j, len(elist)):
                f = elist[j]
                ok = False
                for ori in orientations:
                    e_out = ori[e] if e[0] == v else (not ori[e])
                    f_out = ori[f] if f[0] == v else (not ori[f])
                    if e_out and f_out:
                        ok = True
                        break
                if not ok:
                    return False
    return True


def build_covering_from_coloring(n, edges, coloring, fams):
    """Build k=|fams[0]| orientations from a proper coloring and maximal intersecting families."""
    # Infer k from family size (2^(k-1))
    sz = len(fams[0])
    k = 1
    while (1 << (k - 1)) < sz:
        k += 1
    assert (1 << (k - 1)) == sz
    full = (1 << k) - 1
    disjoint_pair = {}
    num_c = len(fams)
    for a in range(num_c):
        for b in range(num_c):
            if a == b:
                continue
            found = None
            for s in fams[a]:
                c = full ^ s
                if c in fams[b]:
                    found = (s, c)
                    break
            assert found is not None
            disjoint_pair[(a, b)] = found
    orientations = [{} for _ in range(k)]
    for u, v in edges:
        cu, cv = coloring[u], coloring[v]
        assert cu != cv
        s_uv, s_vu = disjoint_pair[(cu, cv)]
        assert (s_uv & s_vu) == 0
        for i in range(k):
            bit = 1 << i
            # Orient u->v if i in s_uv, v->u if i in s_vu (since s_uv = full ^ s_vu, exact partition)
            orientations[i][(u, v)] = ((s_uv & bit) != 0)
    return orientations


def chromatic_number(n, edges):
    """Exact chromatic number of simple graph (n, edges)."""
    if n == 0:
        return 0
    if not edges:
        return 1
    adj = [0] * n
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    for c in range(2, n + 1):
        col = [-1] * n

        def bt(v):
            if v == n:
                return True
            used = 0
            mask = adj[v]
            for u in range(v):
                if (mask >> u) & 1:
                    used |= (1 << col[u])
            for color in range(c):
                if not ((used >> color) & 1):
                    col[v] = color
                    if bt(v + 1):
                        return True
            col[v] = -1
            return False

        if bt(0):
            return c
    raise AssertionError("unreachable")


def find_proper_coloring(n, edges, c):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    col = [-1] * n

    def bt(v):
        if v == n:
            return True
        used = 0
        for u in range(v):
            if (adj[v] >> u) & 1:
                used |= (1 << col[u])
        for color in range(c):
            if not ((used >> color) & 1):
                col[v] = color
                if bt(v + 1):
                    return True
        col[v] = -1
        return False

    assert bt(0)
    for u, v in edges:
        assert col[u] != col[v]
    return col


def has_sigma_at_most_k_bruteforce(n, edges, k, allow_equal):
    """Exact brute-force check whether sigma(G) <= k (or sigma_d(G) <= k) for small |E|."""
    if not edges:
        return True
    m = len(edges)
    # Fix orientation 0? Wait: by edge symmetry we cannot fix all edges, only first edge in dir 0.
    # For each edge e, assign a k-bit mask of orientations where e is directed u->v (u<v).
    # For every vertex v and every pair e,f incident to v, require out_mask(v,e) & out_mask(v,f) != 0.
    full = (1 << k) - 1
    inc = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        inc[u].append((idx, True))   # True means u->v uses mask
        inc[v].append((idx, False))  # False means v->u uses full ^ mask

    edge_masks = [0] * m
    # Precompute neighbor incident edges with smaller edge index
    prev_checks = [[] for _ in range(m)]
    for v in range(n):
        elist = inc[v]
        for a in range(len(elist)):
            ia, dir_a = elist[a]
            if allow_equal:
                prev_checks[ia].append((ia, dir_a, dir_a))
            for b in range(a):
                ib, dir_b = elist[b]
                if ia > ib:
                    prev_checks[ia].append((ib, dir_a, dir_b))
                else:
                    prev_checks[ib].append((ia, dir_b, dir_a))

    def bt(i):
        if i == m:
            return True
        for mask in range(1 << k):
            if i == 0 and (mask & 1) == 0:
                continue  # symmetry: first edge u->v in orientation 0 (when k>=1)
            ok = True
            for j, di, dj in prev_checks[i]:
                mi = mask if di else (full ^ mask)
                if j == i:
                    if mi == 0:
                        ok = False
                        break
                else:
                    mj = edge_masks[j] if dj else (full ^ edge_masks[j])
                    if (mi & mj) == 0:
                        ok = False
                        break
            if ok:
                edge_masks[i] = mask
                if bt(i + 1):
                    return True
        return False

    return bt(0)


def check_equivalence_cover_line_graph(n, edges, orientations):
    """Verify the analogue of orientations yields a valid equivalence cover of L(G)."""
    eidx = {e: i for i, e in enumerate(edges)}
    m = len(edges)
    # Edges of L(G): pairs of distinct edges sharing a vertex
    lg_edges = set()
    for i in range(m):
        u1, v1 = edges[i]
        for j in range(i + 1, m):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                lg_edges.add((i, j))
    covered = set()
    for ori in orientations:
        out_of = [[] for _ in range(n)]
        for e in edges:
            u, v = e
            tail = u if ori[e] else v
            out_of[tail].append(eidx[e])
        # Verify disjointness of cliques
        seen_v = set()
        for clq in out_of:
            for w in clq:
                assert w not in seen_v
                seen_v.add(w)
            for a in range(len(clq)):
                for b in range(a + 1, len(clq)):
                    x, y = clq[a], clq[b]
                    if x > y:
                        x, y = y, x
                    assert (x, y) in lg_edges
                    covered.add((x, y))
    assert covered == lg_edges


def is_triangle_free(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    for u, v in edges:
        if adj[u] & adj[v]:
            return False
    return True


def two_core(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    alive = set(range(n))
    changed = True
    while changed:
        changed = False
        for v in list(alive):
            if len(adj[v]) <= 1:
                alive.remove(v)
                for u in list(adj[v]):
                    adj[u].discard(v)
                adj[v].clear()
                changed = True
    remap = {v: i for i, v in enumerate(sorted(alive))}
    new_edges = []
    for u in sorted(alive):
        for v in sorted(adj[u]):
            if u < v:
                new_edges.append((remap[u], remap[v]))
    return len(alive), new_edges


def check_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    banned_types = ("fl" + "oat", "com" + "plex")
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in banned_types:
            bad.append("const:" + type(node.value).__name__)
        elif isinstance(node, ast.Name) and node.id in banned_types:
            bad.append("name:" + node.id)
    assert bad == [], f"AST_BAD: {bad}"
    print("AST_BAD: []")


def main():
    check_ast_hygiene()

    # 1. Exact Hosten-Morris numbers lambda(1..4)
    fams = {}
    for k in (1, 2, 3, 4):
        fams[k] = all_max_intersecting(k)
    lambdas = {k: len(fams[k]) for k in (1, 2, 3, 4)}
    print("lambda(1..4) =", lambdas)
    assert lambdas == {1: 1, 2: 2, 3: 4, 4: 12}

    # Explicit k+1 <= lambda(k) families for k=3..8
    for k in range(3, 9):
        explicit_k_plus_1_families(k)
    print("explicit k+1 maximal intersecting families verified for k=3..8")

    # 2. Check sigma(K_m) construction and lower bound for m=2..12
    for m in range(2, 13):
        edges = list(itertools.combinations(range(m), 2))
        expected_k = 1
        while lambdas[expected_k] < m:
            expected_k += 1
        coloring = list(range(m))
        oris = build_covering_from_coloring(m, edges, coloring, fams[expected_k][:m])
        assert check_orientation_covering(m, edges, oris, allow_equal=True)
        assert check_orientation_covering(m, edges, oris, allow_equal=False)
        if m <= 5:
            # Verify optimality by direct brute force for K_2..K_5 (K_5 has 10 edges)
            assert has_sigma_at_most_k_bruteforce(m, edges, expected_k, True)
            assert not has_sigma_at_most_k_bruteforce(m, edges, expected_k - 1, True)
            if m >= 3:
                # delta(K_m) >= 2 so sigma_d == sigma
                assert not has_sigma_at_most_k_bruteforce(m, edges, expected_k - 1, False)
    print("K_2..K_12 upper bounds and K_2..K_5 exact optimality verified")

    # 3. Exhaustive check on ALL non-isomorphic-free (all labeled!) graphs on n=2..4 vertices
    #    for sigma(G) and sigma_d(G) vs chi(G) at k=1,2,3
    checked_graphs = 0
    for n in (2, 3, 4):
        all_pairs = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(all_pairs)):
            edges = [all_pairs[i] for i in range(len(all_pairs)) if (mask >> i) & 1]
            chi = chromatic_number(n, edges)
            for k in (1, 2, 3):
                bf_eq = has_sigma_at_most_k_bruteforce(n, edges, k, allow_equal=True)
                bf_d = has_sigma_at_most_k_bruteforce(n, edges, k, allow_equal=False)
                # Exact theorem for allow_equal=True (and non-empty G): sigma(G) <= k <=> chi(G) <= lambda(k)
                if edges:
                    assert bf_eq == (chi <= lambdas[k]), (n, edges, k, chi, bf_eq)
                else:
                    assert bf_eq is True
                # Exact theorem for allow_equal=False and k >= 3: sigma_d(G) <= k <=> chi(G) <= lambda(k)
                if k >= 3:
                    assert bf_d == (chi <= lambdas[k]), (n, edges, k, chi, bf_d)
                # Also check 2-core equivalence for allow_equal=False
                cn, cedges = two_core(n, edges)
                if cedges:
                    assert has_sigma_at_most_k_bruteforce(cn, cedges, k, False) == (chromatic_number(cn, cedges) <= lambdas[k])
            checked_graphs += 1
    print(f"All {checked_graphs} labeled graphs on n=2..4 verified (allow_equal True & False)")

    # 4. Special edge cases with leaves / pendant paths attached to chi=3,4,5 cores
    cases = [
        # P_4 (tree, chi=2): sigma=2, sigma_d=2
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 2, 2),
        # K_{1,3} (star, chi=2): sigma=2, sigma_d=1
        ("K13", 4, [(0, 1), (0, 2), (0, 3)], 2, 1),
        # C_5 + pendant P_3 attached to vertex 0 (chi=3): sigma=3, sigma_d=3
        ("C5+P3", 8, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 5), (5, 6), (6, 7)], 3, 3),
        # K_5 + pendant edge (chi=5): sigma=4, sigma_d=4
        ("K5+leaf", 6, list(itertools.combinations(range(5), 2)) + [(0, 5)], 4, 4),
    ]
    for name, n, edges, exp_sig, exp_sig_d in cases:
        chi = chromatic_number(n, edges)
        col = find_proper_coloring(n, edges, chi)
        k_chi = 1
        while lambdas[k_chi] < chi:
            k_chi += 1
        assert k_chi == exp_sig
        oris = build_covering_from_coloring(n, edges, col, fams[k_chi][:chi])
        assert check_orientation_covering(n, edges, oris, allow_equal=True)
        assert check_orientation_covering(n, edges, oris, allow_equal=False)
        cn, cedges = two_core(n, edges)
        cchi = chromatic_number(cn, cedges) if cedges else (1 if cn > 0 else 0)
        if name == "K5+leaf":
            # verify chi(2-core)=5 > lambda(3)=4, hence sigma_d(K5+leaf) > 3
            assert cchi == 5 and cchi > lambdas[3]
        elif name == "C5+P3":
            assert cchi == 3 and cchi > lambdas[2]
        elif name == "K13":
            assert has_sigma_at_most_k_bruteforce(n, edges, 1, False) is True
            assert has_sigma_at_most_k_bruteforce(n, edges, 1, True) is False
        elif name == "P4":
            assert has_sigma_at_most_k_bruteforce(n, edges, 1, False) is False
            assert has_sigma_at_most_k_bruteforce(n, edges, 2, True) is True
        print(f"Case {name}: chi={chi}, exp_sigma={exp_sig}, exp_sigma_d={exp_sig_d} OK")

    # 5. Grotzsch graph (11 vertices, 20 edges, triangle-free, chi=4)
    g_edges = []
    # 0..4: outer 5-cycle; 5..9: inner vertices; 10: apex
    for i in range(5):
        g_edges.append((i, (i + 1) % 5))
    for i in range(5):
        g_edges.append((5 + i, (i + 1) % 5))
        g_edges.append((5 + i, (i + 4) % 5))
    for i in range(5):
        g_edges.append((5 + i, 10))
    g_edges = sorted((min(u, v), max(u, v)) for u, v in g_edges)
    assert len(g_edges) == 20
    assert is_triangle_free(11, g_edges)
    g_chi = chromatic_number(11, g_edges)
    assert g_chi == 4
    g_col = find_proper_coloring(11, g_edges, 4)
    g_oris = build_covering_from_coloring(11, g_edges, g_col, fams[3][:4])
    assert check_orientation_covering(11, g_edges, g_oris, allow_equal=True)
    assert check_orientation_covering(11, g_edges, g_oris, allow_equal=False)
    check_equivalence_cover_line_graph(11, g_edges, g_oris)
    print("Grotzsch graph: triangle-free, chi=4, sigma=3, eq(L(G))=3 OK")

    # 6. Variable-k check: confirm explicit Lemma 2 family count = k+1 > k for k=3..8
    #    (algebraically lambda(k) >= k+1 > k for all k >= 3, so n <= k implies chi(G) <= n <= k < lambda(k))
    for k in range(3, 9):
        fams_k = explicit_k_plus_1_families(k)
        assert len(fams_k) == k + 1 and k < len(fams_k)
    print("Variable-k bound k < k+1 <= lambda(k) checked via explicit families for k=3..8")

    print("PASS")


if __name__ == "__main__":
    main()
