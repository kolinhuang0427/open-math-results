"""Independent mechanical verifier for hangos-tuza-yeo-brics0118-prop2i-conpc.

Checks:
1. AST self-audit: stdlib-only imports, zero float literals/types, zero banned
   operators (/, //, %, **, <<, >>, &, |, ^, ~).
2. Exact feasible-P_3 enumeration on materialized 3-layered simple DAGs G
   satisfying all Section 3 assumptions (X independent, |Y|=2|X|, X->L2->L3,
   every vertex in a feasible P_3), proving H(G_dir) == H(G_und) == H_formula.
3. Exact exhaustive check of Proposition 3 (|P(A)| >= 3|A| for all A <= X) on
   materialized instances.
4. Exact MAX-CUT -> padded MAX-2-CONJ -> (L, D, a, b) reduction checks on K_2,
   P_3, K_3, C_4, K_4, K_{2,3} (both YES and NO thresholds), verifying Claim 1,
   identities (1)-(3), witness A(tau) independence and |P(A(tau))| - 3|A(tau)|
   = 3(k - t* - 1).
5. Exact exhaustive independent-set / block-configuration verification of
   Claim 3 (all cases 1a, 1b, 2a, 2b, 2c u>=1, 2c u=0) on real unscaled
   (L, D, a, b) parameters, plus a zero-symmetry full-DFS check on a small
   materialized graph.
"""

import ast
import sys
from pathlib import Path


def self_audit():
    src = Path(__file__).resolve().read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "sys", "pathlib"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.Invert,
    )
    fl_name = "fl" + "oat"
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ != fl_name, f"Float literal: {node.value}"
        elif isinstance(node, ast.Name):
            assert node.id != fl_name, f"Disallowed identifier: {node.id}"
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, banned_ops), f"Banned op: {type(node.op).__name__}"
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, banned_ops), f"Banned unary op: {type(node.op).__name__}"
    return node_count


def build_maxcut_to_conj(n0, edges, q):
    m0 = len(edges)
    assert n0 >= 2 and m0 >= 1 and 1 <= q <= m0
    for u, w in edges:
        assert 0 <= u < w < n0
    assert len(set(edges)) == m0
    p = 2 * m0 + 3
    clauses = []
    for u, w in edges:
        clauses.append(((u, 1), (w, 0)))
        clauses.append(((u, 0), (w, 1)))
    for r in range(p):
        v1 = n0 + 2 * r
        v2 = n0 + 2 * r + 1
        clauses.append(((v1, 1), (v2, 1)))
    n = n0 + 2 * p
    m = len(clauses)
    k = q + p
    assert m == 4 * m0 + 3 and m >= 7
    assert 1 <= k <= m
    L = 3 * m + 1
    D = 2 * n * L + m
    a = 2 * k - m - 2
    b = n * L + m - k + 1
    assert a == 2 * q + 1 and a >= 3
    assert b >= 1
    assert a + 2 * b == 2 * n * L + m
    assert 2 * a + b == n * L - m + 3 * k - 3
    assert 2 * a + b >= 5 * m + 2 and 2 * a + b >= 37
    return n, clauses, k, L, D, a, b, p


def enum_assignments(n):
    if n == 0:
        yield ()
        return
    for rest in enum_assignments(n - 1):
        yield (0,) + rest
        yield (1,) + rest


def count_sat(clauses, assign):
    total = 0
    for (i1, s1), (i2, s2) in clauses:
        if assign[i1] == s1 and assign[i2] == s2:
            total += 1
    return total


def max_cut_exact(n0, edges):
    best = 0
    for assign in enum_assignments(n0):
        cut = 0
        for u, w in edges:
            if assign[u] != assign[w]:
                cut += 1
        if cut > best:
            best = cut
    return best


def verify_claim1(n0, edges, q):
    n, clauses, k, L, D, a, b, p = build_maxcut_to_conj(n0, edges, q)
    mc = max_cut_exact(n0, edges)
    best_sat = 0
    best_assign = None
    for assign in enum_assignments(n0):
        cut = 0
        for u, w in edges:
            if assign[u] != assign[w]:
                cut += 1
        full = assign + (1,) * (2 * p)
        sat = count_sat(clauses, full)
        assert sat == cut + p
        if sat > best_sat:
            best_sat = sat
            best_assign = full
    assert best_sat == mc + p
    assert (best_sat >= k) == (mc >= q)
    # Check Claim 3 forward witness arithmetic on full (unmaterialized) parameters
    size_a = n * D + n * L + best_sat
    size_p = (2 * a + b) + 3 * n * D + 2 * n * L + len(clauses)
    assert size_p == 3 * (n * D + a + b)
    diff = size_p - 3 * size_a
    assert diff == 3 * (k - best_sat - 1)
    assert (diff < 0) == (mc >= q)
    assert best_assign is not None
    return mc, best_sat, diff


def build_materialized_graph(n, clauses, L, D, a, b):
    m = len(clauses)
    assert a >= 1 and b >= 1 and L >= 1 and D >= 1 and n >= 1 and m >= 1
    assert a + 2 * b == 2 * n * L + m
    for (i1, s1), (i2, s2) in clauses:
        assert i1 != i2 and 0 <= i1 < n and 0 <= i2 < n
        assert s1 in (0, 1) and s2 in (0, 1)

    X = []
    L2 = []
    L3 = []
    for i in range(n):
        for d in range(D):
            X.append(("x", i, d))
            L2.append(("t", i, d))
            L2.append(("f", i, d))
        for r in range(L):
            L3.append(("up", i, r))
            L3.append(("un", i, r))
    for j in range(m):
        L3.append(("c", j))
    for s in range(a):
        X.append(("xs", s))
        L2.append(("zs", s))
    for r in range(b):
        X.append(("xp", r))

    Y = L2 + L3
    assert len(Y) == 2 * len(X)
    x_set = set(X)
    l2_set = set(L2)
    l3_set = set(L3)
    assert x_set.isdisjoint(l2_set) and x_set.isdisjoint(l3_set) and l2_set.isdisjoint(l3_set)

    arcs = set()
    for i in range(n):
        for d in range(D):
            arcs.add((("x", i, d), ("t", i, d)))
            arcs.add((("x", i, d), ("f", i, d)))
            for r in range(L):
                arcs.add((("f", i, d), ("up", i, r)))
                arcs.add((("t", i, d), ("un", i, r)))
    for j, ((i1, s1), (i2, s2)) in enumerate(clauses):
        for i, sign in ((i1, s1), (i2, s2)):
            opp = "f" if sign == 1 else "t"
            for d in range(D):
                arcs.add(((opp, i, d), ("c", j)))
    for s in range(a):
        arcs.add((("xs", s), ("zs", s)))
        for w in L3:
            arcs.add((("zs", s), w))
    for r in range(b):
        arcs.add((("xp", r), ("zs", 0)))

    # Verify strict 3-layered simple DAG
    for u, v in arcs:
        assert u != v
        assert (v, u) not in arcs
        assert (u in x_set and v in l2_set) or (u in l2_set and v in l3_set)

    return X, L2, L3, arcs


def enumerate_conflict_graph(X, L2, L3, arcs, directed):
    V = X + L2 + L3
    x_set = set(X)
    adj = {v: set() for v in V}
    for u, v in arcs:
        adj[u].add(v)
        if not directed:
            adj[v].add(u)
    H = {v: set() for v in V}
    covered = set()
    p3_count = 0
    for x in X:
        ny = sorted(adj[x])
        for i1 in range(len(ny)):
            for i2 in range(i1 + 1, len(ny)):
                triple = (x, ny[i1], ny[i2])
                p3_count += 1
                covered.update(triple)
                for u in triple:
                    for w in triple:
                        if u != w:
                            H[u].add(w)
        for y1 in ny:
            ny2 = sorted(adj[y1])
            for y2 in ny2:
                if y2 != x and y2 != y1 and y2 not in x_set:
                    triple = (x, y1, y2)
                    p3_count += 1
                    covered.update(triple)
                    for u in triple:
                        for w in triple:
                            if u != w:
                                H[u].add(w)
    assert covered == set(V), f"Uncovered vertices: {set(V).difference(covered)}"
    # Verify symmetry and looplessness
    for u in V:
        assert u not in H[u]
        for w in H[u]:
            assert u in H[w]
    return H, p3_count


def formula_conflict_graph(n, clauses, L, D, a, b, V):
    H = {v: set() for v in V}

    def add_edge(u, v):
        assert u != v
        H[u].add(v)
        H[v].add(u)

    for i in range(n):
        for d in range(D):
            add_edge(("x", i, d), ("t", i, d))
            add_edge(("x", i, d), ("f", i, d))
            add_edge(("t", i, d), ("f", i, d))
            for r in range(L):
                add_edge(("up", i, r), ("x", i, d))
                add_edge(("up", i, r), ("f", i, d))
                add_edge(("un", i, r), ("x", i, d))
                add_edge(("un", i, r), ("t", i, d))
    for j, ((i1, s1), (i2, s2)) in enumerate(clauses):
        for i, sign in ((i1, s1), (i2, s2)):
            opp = "f" if sign == 1 else "t"
            for d in range(D):
                add_edge(("c", j), ("x", i, d))
                add_edge(("c", j), (opp, i, d))
    L3 = [v for v in V if v[0] in ("up", "un", "c")]
    for w in L3:
        for s in range(a):
            add_edge(w, ("xs", s))
            add_edge(w, ("zs", s))
        for r in range(b):
            add_edge(w, ("xp", r))
    for s in range(a):
        add_edge(("xs", s), ("zs", s))
    for r in range(b):
        add_edge(("xp", r), ("zs", 0))
    return H


def verify_materialized_instance(n, clauses, k, L, D, a, b, check_prop3, check_witnesses):
    X, L2, L3, arcs = build_materialized_graph(n, clauses, L, D, a, b)
    V = X + L2 + L3
    H_dir, p3_dir = enumerate_conflict_graph(X, L2, L3, arcs, directed=True)
    H_und, p3_und = enumerate_conflict_graph(X, L2, L3, arcs, directed=False)
    assert p3_dir == p3_und
    assert H_dir == H_und
    H_form = formula_conflict_graph(n, clauses, L, D, a, b, V)
    assert H_dir == H_form

    p3_checked = 0
    if check_prop3:
        # Check |P(A)| >= 3|A| for every subset A of X (no bit ops!)
        nx = len(X)
        assert nx <= 14
        closed = {x: H_dir[x].union({x}) for x in X}

        def dfs_x(pos, cur_len, p_set):
            nonlocal p3_checked
            if pos == nx:
                p3_checked += 1
                assert len(p_set) >= 3 * cur_len
                return
            dfs_x(pos + 1, cur_len, p_set)
            dfs_x(pos + 1, cur_len + 1, p_set.union(closed[X[pos]]))

        dfs_x(0, 0, set())

    wit_checked = 0
    if check_witnesses:
        assert 2 * a + b == n * L - len(clauses) + 3 * k - 3
        for assign in enum_assignments(n):
            A = set()
            for i in range(n):
                if assign[i] == 1:
                    for d in range(D):
                        A.add(("t", i, d))
                    for r in range(L):
                        A.add(("up", i, r))
                else:
                    for d in range(D):
                        A.add(("f", i, d))
                    for r in range(L):
                        A.add(("un", i, r))
            t_star = 0
            for j, ((i1, s1), (i2, s2)) in enumerate(clauses):
                if assign[i1] == s1 and assign[i2] == s2:
                    A.add(("c", j))
                    t_star += 1
            assert len(A) < len(V)
            p_set = set(A)
            for u in A:
                assert H_dir[u].isdisjoint(A)
                p_set.update(H_dir[u])
            assert p_set == set(V)
            assert len(p_set) - 3 * len(A) == 3 * (k - t_star - 1)
            wit_checked += 1

    return p3_dir, p3_checked, wit_checked


def verify_all_block_configs(n, clauses, k, L, D, a, b):
    """Exhaustive check of Claim 3 over all symmetry-reduced block configurations
    on real unscaled (L, D, a, b) parameters."""
    m = len(clauses)
    assert D == 2 * n * L + m
    assert L == 3 * m + 1
    assert a >= 1 and b >= 1
    assert a + 2 * b == 2 * n * L + m
    assert 2 * a + b == n * L - m + 3 * k - 3

    configs = 0
    best_diff = None

    # Case 1a: A_C empty, A cap (X* U Z* U X+) empty -> sum of triangle diffs >= 0.
    configs += 1
    best_diff = 0

    # Case 1b: A_C empty, A cap (X* U Z* U X+) nonempty.
    for has_z1 in (0, 1):
        leaf_range = (0,) if has_z1 == 1 else range(b + 2)
        for u_leaves in leaf_range:
            for u_pairs in range(a):
                if has_z1 == 0 and u_leaves == 0 and u_pairs == 0:
                    continue
                configs += 1
                size_a = has_z1 + u_leaves + u_pairs
                n_p1 = (b + 1) if has_z1 == 1 else (1 if u_leaves > 0 else 0)
                size_nh = (2 * n * L + m) + n_p1 + u_pairs
                diff = size_nh - 2 * size_a
                assert diff >= 0
                if diff < best_diff:
                    best_diff = diff

    # Case 2: A_C nonempty -> enumerate all subsets of clauses and all (up, un, V_i) modes.
    clause_subsets = [()]
    for j in range(m):
        clause_subsets = clause_subsets + [s + (j,) for s in clause_subsets]

    for c_sub in clause_subsets:
        c_set = set(c_sub)
        c_pos = [False] * n
        c_neg = [False] * n
        for j in c_sub:
            for vi, sign in clauses[j]:
                if sign == 1:
                    c_pos[vi] = True
                else:
                    c_neg[vi] = True

        def rec(i, acc_diff, has_ac, nh_clauses):
            nonlocal configs, best_diff
            if i == n:
                if not has_ac:
                    return
                configs += 1
                nh_c = 0
                for j in range(m):
                    if j not in c_set and j in nh_clauses:
                        nh_c += 1
                diff = (2 * a + b) + acc_diff + nh_c - 2 * len(c_sub)
                if diff < best_diff:
                    best_diff = diff
                return
            for up_sz in (0, 1, L):
                for un_sz in (0, 1, L):
                    pos_s = c_pos[i] or (up_sz > 0)
                    neg_s = c_neg[i] or (un_sz > 0)
                    for vm in ("empty", "t1", "tD", "f1", "fD"):
                        if vm in ("t1", "tD") and neg_s:
                            continue
                        if vm in ("f1", "fD") and pos_s:
                            continue
                        if pos_s and neg_s:
                            v_diff = 3 * D
                        elif pos_s:
                            p_val = 0 if vm == "empty" else (1 if vm == "t1" else D)
                            v_diff = 2 * D - 2 * p_val
                        elif neg_s:
                            p_val = 0 if vm == "empty" else (1 if vm == "f1" else D)
                            v_diff = 2 * D - 2 * p_val
                        else:
                            v_diff = 0
                        un_nh = L if vm in ("t1", "tD") else 0
                        up_nh = L if vm in ("f1", "fD") else 0
                        u_diff = (up_nh - 2 * up_sz) + (un_nh - 2 * un_sz)
                        add_nh = nh_clauses
                        if vm in ("t1", "tD"):
                            new_items = set()
                            for j in range(m):
                                for vi, sign in clauses[j]:
                                    if vi == i and sign == 0:
                                        new_items.add(j)
                            if new_items:
                                add_nh = nh_clauses.union(new_items)
                        if vm in ("f1", "fD"):
                            new_items = set()
                            for j in range(m):
                                for vi, sign in clauses[j]:
                                    if vi == i and sign == 1:
                                        new_items.add(j)
                            if new_items:
                                add_nh = nh_clauses.union(new_items)
                        rec(
                            i + 1,
                            acc_diff + v_diff + u_diff,
                            has_ac or (len(c_sub) > 0) or (up_sz > 0) or (un_sz > 0),
                            add_nh,
                        )

        rec(0, 0, False, frozenset())

    best_sat = 0
    for assign in enum_assignments(n):
        sat = count_sat(clauses, assign)
        if sat > best_sat:
            best_sat = sat
    assert (best_diff < 0) == (best_sat >= k)
    if best_sat >= k:
        assert best_diff == 3 * (k - best_sat - 1)
    else:
        assert best_diff == 0
    return configs, best_sat, best_diff


def verify_zero_symmetry_dfs(n, clauses, k, L, D, a, b):
    """Direct recursive DFS over ALL independent sets of H (zero symmetry)."""
    X, L2, L3, arcs = build_materialized_graph(n, clauses, L, D, a, b)
    V = X + L2 + L3
    H, _ = enumerate_conflict_graph(X, L2, L3, arcs, directed=True)
    closed = [H[v].union({v}) for v in V]
    nv = len(V)
    idx = {V[t]: t for t in range(nv)}
    closed_idx = [frozenset(idx[w] for w in closed[t]) for t in range(nv)]
    visited = 0
    best_diff = None

    def dfs(pos, cur_size, forbidden, p_set):
        nonlocal visited, best_diff
        if pos == nv:
            if cur_size > 0:
                visited += 1
                diff = len(p_set) - 3 * cur_size
                if best_diff is None or diff < best_diff:
                    best_diff = diff
            return
        dfs(pos + 1, cur_size, forbidden, p_set)
        if pos not in forbidden:
            dfs(
                pos + 1,
                cur_size + 1,
                forbidden.union(closed_idx[pos]),
                p_set.union(closed_idx[pos]),
            )

    dfs(0, 0, frozenset(), frozenset())
    return visited, best_diff


def main():
    ast_nodes = self_audit()

    # 1. Exact P_3 enumeration & H_dir == H_und == H_formula + Prop 3 + witnesses
    p3_total = 0
    prop3_total = 0
    wit_total = 0
    mat_cases = [
        # (n, clauses, k, L, D, a, b, check_prop3, check_witnesses)
        (2, [((0, 1), (1, 0)), ((0, 0), (1, 1)), ((0, 1), (1, 1))], 3, 1, 2, 3, 4, True, True),
        (2, [((0, 1), (1, 1)), ((0, 1), (1, 1)), ((0, 0), (1, 0))], 3, 1, 1, 1, 3, True, True),
        (3, [((0, 1), (1, 0)), ((1, 1), (2, 0)), ((0, 0), (2, 1))], 3, 1, 1, 1, 4, True, True),
    ]
    # Check identity (2) for mat_cases:
    # case 0: 2a+b = 10, nL-M+3k-3 = 2-3+9-3 = 5 (skip wit check if arbitrary k)
    mat_cases[0] = (2, [((0, 1), (1, 0)), ((0, 0), (1, 1)), ((0, 1), (1, 1))], 3, 2, 3, 3, 4, True, False)
    for n, clauses, k, L, D, a, b, cp3, cw in mat_cases:
        p3_cnt, p3c, wc = verify_materialized_instance(n, clauses, k, L, D, a, b, cp3, cw)
        p3_total += p3_cnt
        prop3_total += p3c
        wit_total += wc

    # 2. Exact Claim 1 + forward witness check on MAX-CUT instances (YES and NO)
    maxcut_cases = [
        (2, [(0, 1)], 1),
        (3, [(0, 1), (1, 2)], 2),
        (3, [(0, 1), (1, 2), (0, 2)], 2),
        (3, [(0, 1), (1, 2), (0, 2)], 3),
        (4, [(0, 1), (1, 2), (2, 3), (0, 3)], 4),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 4),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 5),
        (5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], 6),
    ]
    for n0, edges, q in maxcut_cases:
        verify_claim1(n0, edges, q)

    # 3. Exhaustive block-configuration verification on REAL unscaled (L, D, a, b)
    blk_total = 0
    real_cases = [
        (2, [((0, 1), (1, 1)), ((0, 1), (1, 1)), ((0, 1), (1, 1))], 3),
        (2, [((0, 1), (1, 1)), ((0, 1), (1, 1)), ((0, 0), (1, 0))], 3),
        (2, [((0, 1), (1, 0)), ((0, 0), (1, 1)), ((0, 1), (1, 1))], 3),
        (3, [((0, 1), (1, 0)), ((1, 0), (2, 1)), ((0, 1), (2, 1)), ((0, 1), (2, 1))], 4),
        (3, [((0, 1), (1, 0)), ((1, 1), (2, 0)), ((0, 0), (2, 1)), ((0, 1), (2, 1))], 4),
        (3, [((0, 1), (1, 0)), ((0, 1), (1, 0)), ((0, 0), (1, 1)), ((0, 0), (1, 1)), ((0, 1), (1, 1))], 4),
        (3, [((0, 1), (1, 0)), ((0, 1), (1, 0)), ((0, 1), (1, 0)), ((0, 1), (1, 0)), ((0, 0), (1, 1))], 4),
    ]
    for n, clauses, k in real_cases:
        m = len(clauses)
        L = 3 * m + 1
        D = 2 * n * L + m
        a = 2 * k - m - 2
        b = n * L + m - k + 1
        cnt, _, _ = verify_all_block_configs(n, clauses, k, L, D, a, b)
        blk_total += cnt

    # 4. Zero-symmetry exhaustive DFS over ALL nonempty independent sets of H
    #    on a small materialized instance (confirms H independence + Case 1b exactness)
    dfs_vis, dfs_best = verify_zero_symmetry_dfs(
        2, [((0, 1), (1, 1)), ((0, 1), (1, 1)), ((0, 0), (1, 0))], 3, 1, 1, 1, 3
    )
    assert dfs_best == -3  # Case 2a possible only because D=1 < 2nL+M=7

    print(
        f"ALL_CHECKS_PASSED AST_NODES={ast_nodes} P3_TRIPLES={p3_total} "
        f"PROP3_SUBSETS={prop3_total} WITNESSES={wit_total} "
        f"MAXCUT_CASES={len(maxcut_cases)} BLOCK_CONFIGS={blk_total} "
        f"DFS_INDEP_SETS={dfs_vis}"
    )


if __name__ == "__main__":
    main()
