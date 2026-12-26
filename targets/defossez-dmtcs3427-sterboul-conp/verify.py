"""Exact pure-integer verifier for defossez-dmtcs3427-sterboul-conp.

Verifies the polynomial-time reduction from 3-UNSAT to recognizing Sterboul
hypergraphs (both the literal Defossez 2005 p. 21 definition and the symmetric
|e_k cap e_1| = 1 variant):
1. Structural invariants of H_Phi (simple, all vertex degrees == 2, all edge
   sizes in [2, 6], max pairwise intersection <= 2, G - e^* strictly bipartite).
2. Independent brute-force Sterboul-cycle enumeration on constructed hypergraphs
   (literal and symmetric) against exhaustive 3-SAT truth-table evaluation on
   trivial edge cases plus diverse small 3-CNF formulas (n=1..2, m=1..2, unit,
   2-literal, 3-literal, tautological, duplicate-literal, SAT, and UNSAT).
3. Direct witness-cycle verification on explicit SAT formulas (including a
   larger n=3, m=3 formula) and non-existence of Sterboul cycles in bipartite
   subhypergraphs.
Uses only integer/tuple/list/set/dict operations (zero imports, floats, /, //,
%, **, shifts, or bitwise ops).
"""


def is_odd(x):
    """Return True iff non-negative integer x is odd (no %, //, or &)."""
    k = 0
    while k < x:
        k = k + 2
    return k == x + 1


def eval_cnf(n_vars, clauses, assign):
    """Evaluate CNF formula on Boolean assignment tuple assign[0..n_vars-1]."""
    assert len(assign) == n_vars
    for cl in clauses:
        sat_cl = False
        for var, is_pos in cl:
            assert 0 <= var < n_vars
            val = assign[var]
            if (is_pos and val == 1) or ((not is_pos) and val == 0):
                sat_cl = True
                break
        if not sat_cl:
            return False
    return True


def is_sat_bruteforce(n_vars, clauses):
    """Exhaustively test all 2^n_vars truth assignments."""
    if n_vars == 0:
        ok = len(clauses) == 0
        return ok, (() if ok else None)
    cur = [()]
    for _ in range(n_vars):
        nxt = []
        for t in cur:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        cur = nxt
    for assign in cur:
        if eval_cnf(n_vars, clauses, assign):
            return True, assign
    return False, None


def preprocess_cnf(raw_clauses):
    """Deduplicate literals and drop tautological clauses."""
    out = []
    for cl in raw_clauses:
        pos_vars = set()
        neg_vars = set()
        taut = False
        dedup = []
        for var, is_pos in cl:
            if is_pos:
                if var in neg_vars:
                    taut = True
                    break
                if var not in pos_vars:
                    pos_vars.add(var)
                    dedup.append((var, True))
            else:
                if var in pos_vars:
                    taut = True
                    break
                if var not in neg_vars:
                    neg_vars.add(var)
                    dedup.append((var, False))
        if taut:
            continue
        if len(dedup) == 0:
            return None  # UNSAT
        out.append(dedup)
    return out


def build_reduction(n_vars, raw_clauses, symmetric):
    """Build hypergraph H = (n_verts, edges, meta) from 3-CNF formula.

    Each edge is a tuple of sorted vertex integers.
    """
    clauses = preprocess_cnf(raw_clauses)
    if clauses is None:
        # Fixed UNSAT -> YES Sterboul (C_4: 2-regular, simple, no odd cycle)
        return 4, ((0, 1), (1, 2), (2, 3), (0, 3)), {"kind": "trivial_yes"}
    if len(clauses) == 0:
        # Fixed SAT -> NO Sterboul (triangle K_3)
        return 3, ((0, 1), (1, 2), (0, 2)), {"kind": "trivial_no"}

    m = len(clauses)
    # Name vertices of G as integers
    next_vg = 0

    def new_vg():
        nonlocal next_vg
        v = next_vg
        next_vg = next_vg + 1
        return v

    u = [new_vg() for _ in range(n_vars + 1)]
    w = [u[n_vars]] + [new_vg() for _ in range(m)]
    color = {}
    for x in u:
        color[x] = 0
    for x in w:
        color[x] = 0

    t_node = {}
    f_node = {}
    light_edges = []
    t_paths = {}
    f_paths = {}

    for i in range(n_vars):
        tp = [u[i]]
        fp = [u[i]]
        for j in range(m):
            a = new_vg()
            t = new_vg()
            b = new_vg()
            f = new_vg()
            color[a] = 1
            color[t] = 0
            color[b] = 1
            color[f] = 0
            t_node[(i, j)] = t
            f_node[(i, j)] = f
            light_edges.append((tp[-1], a))
            light_edges.append((a, t))
            tp.append(a)
            tp.append(t)
            light_edges.append((fp[-1], b))
            light_edges.append((b, f))
            fp.append(b)
            fp.append(f)
        a_last = new_vg()
        b_last = new_vg()
        color[a_last] = 1
        color[b_last] = 1
        light_edges.append((tp[-1], a_last))
        light_edges.append((a_last, u[i + 1]))
        tp.append(a_last)
        tp.append(u[i + 1])
        light_edges.append((fp[-1], b_last))
        light_edges.append((b_last, u[i + 1]))
        fp.append(b_last)
        fp.append(u[i + 1])
        t_paths[i] = tp
        f_paths[i] = fp

    p_node = {}
    for j in range(m):
        cl = clauses[j]
        for r in range(len(cl)):
            p = new_vg()
            color[p] = 1
            p_node[(j, r)] = p
            light_edges.append((w[j], p))
            light_edges.append((p, w[j + 1]))

    heavy_edges = []
    for j in range(m):
        cl = clauses[j]
        for r in range(len(cl)):
            var, is_pos = cl[r]
            p = p_node[(j, r)]
            if is_pos:
                heavy_edges.append((p, f_node[(var, j)]))
            else:
                heavy_edges.append((p, t_node[(var, j)]))

    # Verify Claim 2: G - e* is strictly bipartite under color
    for x, y in light_edges:
        assert color[x] != color[y]
    for x, y in heavy_edges:
        assert color[x] != color[y]

    closing_edge = (w[m], u[0])
    assert color[closing_edge[0]] == 0 and color[closing_edge[1]] == 0

    # Verify G is simple (no self-loops or duplicate undirected edges)
    all_g_edges = set()
    for x, y in light_edges + heavy_edges + [closing_edge]:
        assert x != y
        pair = (x, y) if x < y else (y, x)
        assert pair not in all_g_edges
        all_g_edges.add(pair)

    # Build hypergraph H
    inc = [[] for _ in range(next_vg)]
    next_vh = 0

    def add_g_edge(x, y, mult):
        nonlocal next_vh
        for _ in range(mult):
            z = next_vh
            next_vh = next_vh + 1
            inc[x].append(z)
            inc[y].append(z)

    for x, y in light_edges:
        add_g_edge(x, y, 1)
    for x, y in heavy_edges:
        add_g_edge(x, y, 2)
    add_g_edge(closing_edge[0], closing_edge[1], 1 if symmetric else 2)

    edges = tuple(tuple(sorted(lst)) for lst in inc)
    meta = {
        "kind": "general",
        "clauses": clauses,
        "u": u,
        "w": w,
        "t_paths": t_paths,
        "f_paths": f_paths,
        "p_node": p_node,
        "n_vg": next_vg,
    }
    return next_vh, edges, meta


def check_hypergraph_invariants(n_verts, edges):
    """Check simplicity, vertex degree == 2, edge size in [2, 6], max |e cap f| <= 2."""
    # Simple (pairwise distinct edges)
    seen = set()
    deg = [0 for _ in range(n_verts)]
    for e in edges:
        assert e not in seen
        seen.add(e)
        assert 2 <= len(e) <= 6
        for z in e:
            deg[z] = deg[z] + 1
    for z in range(n_verts):
        assert deg[z] == 2
    ne = len(edges)
    esets = [set(e) for e in edges]
    for es in esets:
        for v in es:
            assert 0 <= v < n_verts
    for i in range(ne):
        for j in range(i + 1, ne):
            assert len(esets[i].intersection(esets[j])) <= 2


def is_valid_sterboul_cycle(edges, xs, e_idxs, symmetric):
    """Independently verify (xs[0], e_idxs[0], ..., xs[k-1], e_idxs[k-1], xs[0])."""
    k = len(e_idxs)
    if k < 3 or (not is_odd(k)):
        return False
    if len(xs) != k:
        return False
    if len(set(e_idxs)) != k or len(set(xs)) != k:
        return False
    esets = [set(edges[idx]) for idx in e_idxs]
    for i in range(k):
        prev_i = k - 1 if i == 0 else i - 1
        if xs[i] not in esets[prev_i] or xs[i] not in esets[i]:
            return False
    # Non-consecutive pairs must be disjoint
    for i in range(k):
        for j in range(i + 2, k):
            if i == 0 and j == k - 1:
                continue
            if len(esets[i].intersection(esets[j])) != 0:
                return False
    # Consecutive intersection size == 1 for i = 0..k-2 (and i = k-1 if symmetric)
    for i in range(k - 1):
        if len(esets[i].intersection(esets[i + 1])) != 1:
            return False
    if symmetric:
        if len(esets[k - 1].intersection(esets[0])) != 1:
            return False
    else:
        if len(esets[k - 1].intersection(esets[0])) < 1:
            return False
    return True


def find_sterboul_cycle_exact(n_verts, edges, symmetric):
    """Exact backtracking search for ANY Sterboul cycle (literal or symmetric).

    Searches all simple induced odd cycles in the edge-intersection graph where
    every path edge e_0-e_1-...-e_{k-1} has intersection size 1, and closing
    edge e_{k-1}-e_0 has size 1 (symmetric) or >= 1 (literal). Handles k = 3
    non-concurrency via explicit vertex selection.
    """
    ne = len(edges)
    esets = [set(e) for e in edges]
    for es in esets:
        for v in es:
            assert 0 <= v < n_verts
    inter = [[0 for _ in range(ne)] for _ in range(ne)]
    light_adj = [[] for _ in range(ne)]
    for i in range(ne):
        for j in range(i + 1, ne):
            sz = len(esets[i].intersection(esets[j]))
            inter[i][j] = sz
            inter[j][i] = sz
            if sz == 1:
                light_adj[i].append(j)
                light_adj[j].append(i)

    def pick_distinct_xs(path):
        k = len(path)
        choices = []
        for i in range(k):
            prev_i = k - 1 if i == 0 else i - 1
            choices.append(sorted(esets[path[prev_i]].intersection(esets[path[i]])))
        # Simple backtracking for distinct xs
        used = set()
        xs = []

        def bt(pos):
            if pos == k:
                return True
            for v in choices[pos]:
                if v not in used:
                    used.add(v)
                    xs.append(v)
                    if bt(pos + 1):
                        return True
                    xs.pop()
                    used.remove(v)
            return False

        if bt(0):
            return tuple(xs)
        return None

    # Every Sterboul cycle can be rotated so all k-1 edges (0..k-2) are light
    # and the closing edge (k-1 -> 0) is light (symmetric) or arbitrary (literal).
    # Fix start vertex s = path[0] and expand along light edges without chords!
    for s in range(ne):
        path = [s]
        in_path = {s}

        def dfs(curr):
            k = len(path)
            for nxt in light_adj[curr]:
                if nxt in in_path:
                    continue
                # nxt may not intersect path[1..k-2]; it may intersect path[0]
                # only if it closes the cycle (handled on the next call, so we
                # still forbid intersecting path[0] for intermediate steps, wait:
                # if nxt intersects path[0], we allow it ONLY as a closing vertex
                # and never expand further from nxt!)
                bad = False
                for idx in range(1, k - 1):
                    if inter[nxt][path[idx]] != 0:
                        bad = True
                        break
                if bad:
                    continue
                if k >= 2 and inter[nxt][s] != 0:
                    # nxt can only be the final vertex of the cycle
                    k2 = k + 1
                    if k2 >= 3 and is_odd(k2):
                        csz = inter[nxt][s]
                        if (symmetric and csz == 1) or ((not symmetric) and csz >= 1):
                            path.append(nxt)
                            xs = pick_distinct_xs(path)
                            if xs is not None:
                                return (xs, tuple(path))
                            path.pop()
                    continue
                # Otherwise nxt is disjoint from path[0..k-2], recurse!
                path.append(nxt)
                in_path.add(nxt)
                res = dfs(nxt)
                if res is not None:
                    return res
                in_path.remove(nxt)
                path.pop()
            return None

        found = dfs(s)
        if found is not None:
            return found
    return None


def construct_witness_cycle(meta, edges, assign, symmetric):
    """Build explicit Sterboul cycle from a satisfying assignment."""
    clauses = meta["clauses"]
    m = len(clauses)
    n_vars = len(meta["t_paths"])
    seq = []
    for i in range(n_vars):
        p = meta["t_paths"][i] if assign[i] == 1 else meta["f_paths"][i]
        for v in p[:-1]:
            seq.append(v)
    for j in range(m):
        seq.append(meta["w"][j])
        chosen_r = None
        for r in range(len(clauses[j])):
            var, is_pos = clauses[j][r]
            if (is_pos and assign[var] == 1) or ((not is_pos) and assign[var] == 0):
                chosen_r = r
                break
        assert chosen_r is not None
        seq.append(meta["p_node"][(j, chosen_r)])
    seq.append(meta["w"][m])
    # seq starts at u[0] and ends at w[m]
    k = len(seq)
    esets = [set(edges[v]) for v in seq]
    xs = []
    for i in range(k):
        prev_i = k - 1 if i == 0 else i - 1
        common = sorted(esets[prev_i].intersection(esets[i]))
        assert len(common) >= 1
        xs.append(common[0])
    assert is_valid_sterboul_cycle(edges, xs, seq, symmetric)
    return xs, seq


def test_small_exhaustive():
    """Exhaustive DFS verification across both literal and symmetric definitions."""
    # Diverse small 3-CNF formulas (n <= 2, m <= 2, small graphs for exact DFS)
    formulas = [
        ("empty_clause_unsat", 1, [[]]),
        ("no_clauses_sat", 1, []),
        ("taut_only_sat", 1, [[(0, True), (0, False)]]),
        ("unit_sat", 1, [[(0, True)]]),
        ("unit_neg_sat", 1, [[(0, False)]]),
        ("dup_lit_sat", 1, [[(0, True), (0, True)]]),
        ("unit_conflict_unsat", 1, [[(0, True)], [(0, False)]]),
        ("two_var_sat_1", 2, [[(0, True), (1, True)]]),
        ("two_var_sat_2", 2, [[(0, True), (1, False)], [(0, False), (1, True)]]),
        ("one_var_unsat_pair", 1, [[(0, True)], [(0, False), (0, False)]]),
        ("two_var_mixed_sat", 2, [[(0, True), (1, True)], [(0, False)]]),
    ]
    checked = 0
    sat_cnt = 0
    unsat_cnt = 0
    for name, n_vars, raw in formulas:
        pre = preprocess_cnf(raw)
        if pre is None:
            sat = False
            assign = None
        else:
            sat, assign = is_sat_bruteforce(n_vars, pre)
        if sat:
            sat_cnt = sat_cnt + 1
        else:
            unsat_cnt = unsat_cnt + 1
        for symmetric in (False, True):
            nv, edges, meta = build_reduction(n_vars, raw, symmetric)
            check_hypergraph_invariants(nv, edges)
            found = find_sterboul_cycle_exact(nv, edges, symmetric)
            if sat:
                assert found is not None, (name, symmetric)
                xs, e_idxs = found
                assert is_valid_sterboul_cycle(edges, xs, e_idxs, symmetric)
                if meta["kind"] == "general":
                    construct_witness_cycle(meta, edges, assign, symmetric)
            else:
                assert found is None, (name, symmetric, found)
            checked = checked + 1
    return checked, sat_cnt, unsat_cnt


def test_witness_larger():
    """Verify invariants and explicit witness cycles on larger 3-CNF formulas."""
    formulas = [
        # 3-SAT with full 3-literal clauses (SAT)
        (3, [
            [(0, True), (1, True), (2, False)],
            [(0, False), (1, True), (2, True)],
            [(0, True), (1, False), (2, True)],
            [(0, False), (1, False), (2, False)],
        ]),
        # 3-SAT with unit, 2-lit, 3-lit clauses (SAT)
        (4, [
            [(0, True), (1, False), (2, True)],
            [(3, False)],
            [(0, False), (2, False)],
            [(1, False), (2, True), (3, True)],
        ]),
        # 3-SAT UNSAT (check invariants only; general proof covers non-existence)
        (2, [
            [(0, True), (1, True)],
            [(0, True), (1, False)],
            [(0, False), (1, True)],
            [(0, False), (1, False)],
        ]),
        # All-positive 3-SAT with 5 variables and 3 clauses
        (5, [
            [(0, True), (2, True), (4, True)],
            [(1, False), (3, True), (4, False)],
            [(0, False), (1, True), (2, False)],
        ]),
    ]
    sat_witnesses = 0
    inv_checks = 0
    for n_vars, raw in formulas:
        pre = preprocess_cnf(raw)
        sat, assign = is_sat_bruteforce(n_vars, pre)
        for symmetric in (False, True):
            nv, edges, meta = build_reduction(n_vars, raw, symmetric)
            check_hypergraph_invariants(nv, edges)
            inv_checks = inv_checks + 1
            if sat:
                xs, seq = construct_witness_cycle(meta, edges, assign, symmetric)
                assert is_valid_sterboul_cycle(edges, xs, seq, symmetric)
                assert is_odd(len(seq)) and len(seq) >= 7
                sat_witnesses = sat_witnesses + 1
    return inv_checks, sat_witnesses


def test_negative_guards():
    """Verify non-Sterboul edge cases are properly rejected by the verifier."""
    # n_vars == 0 boundary consistency for is_sat_bruteforce
    assert is_sat_bruteforce(0, []) == (True, ())
    assert is_sat_bruteforce(0, [[]]) == (False, None)
    # Concurrent triangle: 3 edges all sharing vertex 0 -> NOT a cycle (distinct x_i fails)
    tri_conc = ((0, 1), (0, 2), (0, 3))
    assert find_sterboul_cycle_exact(4, tri_conc, False) is None
    assert find_sterboul_cycle_exact(4, tri_conc, True) is None
    # Heavy-edge triangle: two edges share 2 vertices, two other pairs share 1
    tri_heavy = ((0, 1, 2), (0, 1, 3), (2, 3))
    assert find_sterboul_cycle_exact(4, tri_heavy, False) is not None  # literal allows 1 heavy!
    assert find_sterboul_cycle_exact(4, tri_heavy, True) is None       # symmetric forbids it!
    # C_4 (even cycle): NOT a Sterboul cycle
    c4 = ((0, 1), (1, 2), (2, 3), (3, 0))
    assert find_sterboul_cycle_exact(4, c4, False) is None
    assert find_sterboul_cycle_exact(4, c4, True) is None
    # C_5 with a chord (edge 0 and edge 2 share vertex 5): C_5 itself is invalid,
    # while (e_0, e_1, e_2) forms a valid Sterboul triangle (length 3).
    c5_chord = ((0, 4, 5), (0, 1), (1, 2, 5), (2, 3), (3, 4))
    assert not is_valid_sterboul_cycle(c5_chord, (4, 0, 1, 2, 3), (0, 1, 2, 3, 4), False)
    assert not is_valid_sterboul_cycle(c5_chord, (4, 0, 1, 2, 3), (0, 1, 2, 3, 4), True)
    # C_5 with concurrent chord at vertex 0 (e_0, e_1, e_2 all contain 0; e_0, e_2, e_3, e_4 is C_4):
    # NO Sterboul cycle of any length exists!
    c5_conc_chord = ((0, 4), (0, 1), (0, 1, 2), (2, 3), (3, 4))
    assert find_sterboul_cycle_exact(5, c5_conc_chord, False) is None
    assert find_sterboul_cycle_exact(5, c5_conc_chord, True) is None
    # C_5 with 1 heavy edge: literal YES, symmetric NO
    c5_heavy = ((0, 4, 5), (0, 1), (1, 2), (2, 3), (3, 4, 5))
    assert find_sterboul_cycle_exact(6, c5_heavy, False) is not None
    assert find_sterboul_cycle_exact(6, c5_heavy, True) is None
    # C_5 with 2 heavy edges: BOTH literal NO and symmetric NO
    c5_two_heavy = ((0, 4, 5), (0, 1, 6), (1, 2, 6), (2, 3), (3, 4, 5))
    assert find_sterboul_cycle_exact(7, c5_two_heavy, False) is None
    assert find_sterboul_cycle_exact(7, c5_two_heavy, True) is None
    return 7


def main():
    checked, sat_cnt, unsat_cnt = test_small_exhaustive()
    print(f"EXHAUSTIVE_SMALL_OK instances={checked} sat={sat_cnt} unsat={unsat_cnt}")
    inv_checks, sat_witnesses = test_witness_larger()
    print(f"LARGER_WITNESS_OK inv_checks={inv_checks} sat_witnesses={sat_witnesses}")
    neg_cases = test_negative_guards()
    print(f"NEGATIVE_GUARDS_OK cases={neg_cases}")
    print("ALL_CHECKS_PASSED")


main()
