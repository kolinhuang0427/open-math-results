"""Zero-float stdlib-only verifier for Theorem 1.3 (W[1]-hardness of Hitting Set on (3,6)-systems).

Verifies:
1. AST self-audit: stdlib imports restricted to ['ast', 'sys'], zero floats/complex,
   zero division/mod/pow/shift/bitwise BinOps (only Add, Sub, Mult), zero eval/exec.
2. Combinatorial Lemma 4.2 Case 3 (all pairs of disjoint-pair partitions of {0,1,2}: <= 6)
   and Proposition 4.3 Case 1 (all pairs of disjoint-pair partitions of {0,1,2,3}: <= 8).
3. Soundness inequality 2*sum_{i in A} deg_H(i) - 2*|B_2| >= |A| exhaustively over all
   2^|V(H)| * 2^|E(H)| pairs (A, B) for H in {K3, K4, K23, W4, C5}.
4. Exact Replicated-Hub Spoke-Edge reduction (k' = 5k) on YES and NO instances across
   K3 (n=2, n=3, and complete bipartite), K4 (n=2 and unequal |V_i| with |V_0|=1 full fiber),
   K23 (skewed degrees 3/2), W4 (wheel deg 4/3 with empty fibers), plus trivial edge cases:
   - Exhaustive check of |PR_F(D)| <= 6 over ALL C(|X|, 3) triples;
   - Exhaustive check of |PR_F(D)| <= 9 over ALL C(|X|, 4) quadruples on complete-bipartite P3/K3;
   - Exact branch-and-bound hitting-set solver proving:
       * YES instances: explicit hitting set of size k' hits all sets, and NO hitting set of size <= k'-1;
       * NO instances: NO hitting set of size <= k' exists, and explicit hitting set of size k'+1 hits all sets.
"""

import ast
import sys


def ast_self_audit(source_path):
    with open(source_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=source_path)

    allowed_imports = {"ast", "sys"}
    allowed_binops = {"Add", "Sub", "Mult"}
    forbidden_calls = {"eval", "exec", "compile", "float", "complex", "__import__"}

    seen_imports = set()
    seen_binops = set()
    node_count = 0

    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                seen_imports.add(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            seen_imports.add(mod)
            if mod not in allowed_imports:
                raise AssertionError("Forbidden import-from: " + mod)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Forbidden float/complex constant")
        elif isinstance(node, ast.BinOp):
            op_name = type(node.op).__name__
            seen_binops.add(op_name)
            if op_name not in allowed_binops:
                raise AssertionError("Forbidden BinOp: " + op_name)
        elif isinstance(node, ast.AugAssign):
            op_name = type(node.op).__name__
            seen_binops.add(op_name)
            if op_name not in allowed_binops:
                raise AssertionError("Forbidden AugAssign op: " + op_name)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError("Forbidden call: " + node.func.id)

    return node_count, sorted(seen_imports), sorted(seen_binops)


# ---------------------------------------------------------------------------
# 1. Exhaustive partition-pair checks (Lemma 4.2 Case 3 & Prop 4.3 Case 1)
# ---------------------------------------------------------------------------

def all_set_partitions(items):
    if not items:
        return [()]
    first = items[0]
    rest_parts = all_set_partitions(items[1:])
    out = []
    for part in rest_parts:
        out.append(((first,),) + part)
        for idx in range(len(part)):
            new_block = (first,) + part[idx]
            new_part = part[:idx] + (new_block,) + part[idx + 1:]
            out.append(new_part)
    return out


def pairs_in_partition(part):
    res = set()
    for blk in part:
        blen = len(blk)
        for a in range(blen):
            for b in range(a + 1, blen):
                x, y = blk[a], blk[b]
                res.add((x, y) if x < y else (y, x))
    return res


def verify_partition_pairs(size_d, expected_max):
    elems = tuple(range(size_d))
    parts = all_set_partitions(elems)
    full = frozenset(elems)
    worst = 0
    checked = 0
    for p1 in parts:
        pairs1 = pairs_in_partition(p1)
        for p2 in parts:
            pairs2 = pairs_in_partition(p2)
            if pairs1.intersection(pairs2):
                continue
            checked += 1
            traces = {frozenset(), full}
            for blk in p1:
                traces.add(full.difference(blk))
            for blk in p2:
                traces.add(full.difference(blk))
            if len(traces) > worst:
                worst = len(traces)
    assert worst == expected_max, (size_d, worst, expected_max)
    return checked, worst


# ---------------------------------------------------------------------------
# 2. Exhaustive Soundness Inequality check over all (A, B)
# ---------------------------------------------------------------------------

def all_subsets(seq):
    res = [()]
    for x in seq:
        extra = []
        for s in res:
            extra.append(s + (x,))
        res.extend(extra)
    return res


def verify_soundness_inequality(name, edges):
    verts = sorted(set(v for e in edges for v in e))
    deg = {v: 0 for v in verts}
    for i, j in edges:
        deg[i] += 1
        deg[j] += 1
    v_subs = all_subsets(verts)
    e_subs = all_subsets(edges)
    checked = 0
    for a_tup in v_subs:
        a_set = set(a_tup)
        sum_deg = sum(deg[v] for v in a_set)
        for b_tup in e_subs:
            checked += 1
            b2 = 0
            b0 = 0
            for i, j in b_tup:
                cnt = (1 if i in a_set else 0) + (1 if j in a_set else 0)
                if cnt == 2:
                    b2 += 1
                elif cnt == 0:
                    b0 += 1
            lhs = 2 * sum_deg - 2 * b2
            rhs = len(a_set)
            assert lhs >= rhs, (name, a_tup, b_tup, lhs, rhs)
            if a_tup or b_tup:
                # 2 * (sum_{i in A} deg(i) - |B2| + |B0|) >= |A| + 2|B0| > 0
                assert lhs + 2 * b0 >= 1, (name, a_tup, b_tup)
    return checked


# ---------------------------------------------------------------------------
# 3. Exact Replicated-Hub Spoke-Edge Reduction (k' = 5k)
# ---------------------------------------------------------------------------

def build_psi_reduction(t_verts, H_edges, V_sizes, allowed_edges):
    """Exact reduction from PSI to Hitting Set (Section 2)."""
    # Step 0: Trivial edge-case preprocessing
    for i in range(t_verts):
        if V_sizes[i] == 0:
            return [("triv", 0), ("triv", 1)], [frozenset([0]), frozenset([1])], 1, [frozenset([0]), frozenset([1])]

    deg = {i: 0 for i in range(t_verts)}
    for i, j in H_edges:
        assert i < j
        deg[i] += 1
        deg[j] += 1

    U = [i for i in range(t_verts) if deg[i] >= 1]
    if not H_edges:
        return [("triv", 0)], [], 0, []

    for e in H_edges:
        if not allowed_edges[e]:
            return [("triv", 0), ("triv", 1)], [frozenset([0]), frozenset([1])], 1, [frozenset([0]), frozenset([1])]

    elems = []

    def add_elem(tag):
        idx = len(elems)
        elems.append(tag)
        return idx

    hubs = {}
    for i in U:
        for l in range(deg[i]):
            hubs[(i, l)] = [add_elem(("C", i, l, u)) for u in range(V_sizes[i])]

    spokes = {}
    for e_idx, (i, j) in enumerate(H_edges):
        spokes[(i, e_idx)] = [add_elem(("V", i, e_idx, u)) for u in range(V_sizes[i])]
        spokes[(j, e_idx)] = [add_elem(("V", j, e_idx, v)) for v in range(V_sizes[j])]

    edge_blocks = {}
    for e_idx, (i, j) in enumerate(H_edges):
        edge_blocks[e_idx] = [add_elem(("E", e_idx, u, v)) for (u, v) in allowed_edges[(i, j)]]

    sets_unique = set()
    disjoint_mandatory = []

    # Type H: Full hub sets
    for i in U:
        for l in range(deg[i]):
            fs = frozenset(hubs[(i, l)])
            sets_unique.add(fs)
            disjoint_mandatory.append(fs)

    # Type E: Full edge sets
    for e_idx in range(len(H_edges)):
        fs = frozenset(edge_blocks[e_idx])
        sets_unique.add(fs)
        disjoint_mandatory.append(fs)

    # Type T: Hub-spoke co-singleton sets
    for e_idx, (i, j) in enumerate(H_edges):
        for a in (i, j):
            V_blk = spokes[(a, e_idx)]
            for l in range(deg[a]):
                C_blk = hubs[(a, l)]
                for w in range(V_sizes[a]):
                    st = set(C_blk)
                    st.remove(C_blk[w])
                    st.add(V_blk[w])
                    sets_unique.add(frozenset(st))

    # Type S: Spoke-edge fiber-complement sets
    for e_idx, (i, j) in enumerate(H_edges):
        elist = allowed_edges[(i, j)]
        E_blk = edge_blocks[e_idx]
        Vi_blk = spokes[(i, e_idx)]
        Vj_blk = spokes[(j, e_idx)]
        for u in range(V_sizes[i]):
            st = {Vi_blk[u]}
            for idx_e, (eu, ev) in enumerate(elist):
                if eu != u:
                    st.add(E_blk[idx_e])
            sets_unique.add(frozenset(st))
        for v in range(V_sizes[j]):
            st = {Vj_blk[v]}
            for idx_e, (eu, ev) in enumerate(elist):
                if ev != v:
                    st.add(E_blk[idx_e])
            sets_unique.add(frozenset(st))

    sets_list = sorted(sets_unique, key=lambda s: (len(s), sorted(s)))
    k_prime = 5 * len(H_edges)
    return elems, sets_list, k_prime, disjoint_mandatory


def check_psi_exact(t_verts, H_edges, V_sizes, allowed_edges):
    """Exact backtracking solver for PSI (ground truth)."""
    edge_sets = {e: set(allowed_edges[e]) for e in H_edges}
    adj = {i: [] for i in range(t_verts)}
    for i, j in H_edges:
        adj[j].append((i, (i, j)))

    chosen = [0] * t_verts

    def bt(v):
        if v == t_verts:
            return tuple(chosen)
        for u in range(V_sizes[v]):
            ok = True
            for prev, e in adj[v]:
                if (chosen[prev], u) not in edge_sets[e]:
                    ok = False
                    break
            if ok:
                chosen[v] = u
                ans = bt(v + 1)
                if ans is not None:
                    return ans
        return None

    return bt(0)


# ---------------------------------------------------------------------------
# 4. Exact Projection Checkers (zero bitwise ops, pure tuples/sets)
# ---------------------------------------------------------------------------

def exact_max_proj_3(n_elems, sets_list):
    m = len(sets_list)
    cols = []
    for x in range(n_elems):
        cols.append(tuple(1 if x in st else 0 for st in sets_list))
    worst = 0
    triples = 0
    for a in range(n_elems):
        ca = cols[a]
        for b in range(a + 1, n_elems):
            cb = cols[b]
            # Group row indices by (ca[r], cb[r]) to speed up inner loop without bitops
            ab_groups = {}
            for r in range(m):
                key = (ca[r], cb[r])
                if key in ab_groups:
                    ab_groups[key].append(r)
                else:
                    ab_groups[key] = [r]
            group_lists = list(ab_groups.values())
            for c in range(b + 1, n_elems):
                triples += 1
                cc = cols[c]
                cnt = 0
                for rows_idx in group_lists:
                    seen0 = False
                    seen1 = False
                    for r in rows_idx:
                        if cc[r]:
                            seen1 = True
                        else:
                            seen0 = True
                        if seen0 and seen1:
                            break
                    if seen0:
                        cnt += 1
                    if seen1:
                        cnt += 1
                if cnt > worst:
                    worst = cnt
    return worst, triples


def exact_max_proj_4(n_elems, sets_list):
    m = len(sets_list)
    cols = []
    for x in range(n_elems):
        cols.append(tuple(1 if x in st else 0 for st in sets_list))
    worst = 0
    quads = 0
    for a in range(n_elems):
        ca = cols[a]
        for b in range(a + 1, n_elems):
            cb = cols[b]
            ab_groups = {}
            for r in range(m):
                key = (ca[r], cb[r])
                if key in ab_groups:
                    ab_groups[key].append(r)
                else:
                    ab_groups[key] = [r]
            ab_items = list(ab_groups.values())
            for c in range(b + 1, n_elems):
                cc = cols[c]
                abc_groups = []
                for rows_idx in ab_items:
                    g0 = []
                    g1 = []
                    for r in rows_idx:
                        if cc[r]:
                            g1.append(r)
                        else:
                            g0.append(r)
                    if g0:
                        abc_groups.append(g0)
                    if g1:
                        abc_groups.append(g1)
                for d in range(c + 1, n_elems):
                    quads += 1
                    cd = cols[d]
                    cnt = 0
                    for rows_idx in abc_groups:
                        seen0 = False
                        seen1 = False
                        for r in rows_idx:
                            if cd[r]:
                                seen1 = True
                            else:
                                seen0 = True
                            if seen0 and seen1:
                                break
                        if seen0:
                            cnt += 1
                        if seen1:
                            cnt += 1
                    if cnt > worst:
                        worst = cnt
    return worst, quads


# ---------------------------------------------------------------------------
# 5. Exact Pure-Python Branch-and-Bound Hitting-Set Solver (100% sound)
# ---------------------------------------------------------------------------

def verify_hitting_set(sets_list, chosen_set):
    for st in sets_list:
        if not chosen_set.intersection(st):
            return False
    return True


def exact_hitting_set_exists(n_elems, sets_list, disjoint_mandatory, budget):
    """Exact sound & complete decision procedure for Hitting Set of size <= budget.

    Uses:
    - Unit propagation (sets of size 1 force their unique remaining element);
    - Exact lower bound from pairwise-disjoint unhit mandatory blocks (hubs + edges)
      plus greedily packed pairwise-disjoint unhit sets of small size;
    - Exhaustive disjoint-branch recursion on the smallest unhit set.
    Returns a valid hitting set (frozenset) of size <= budget, or None if NONE exists.
    """
    all_sets = [set(st) for st in sets_list]
    mand_indices = []
    mand_lookup = set(disjoint_mandatory)
    for idx, st in enumerate(sets_list):
        if st in mand_lookup:
            mand_indices.append(idx)

    # Precompute element -> list of set indices containing it
    elem_to_sets = [[] for _ in range(n_elems)]
    for s_idx, st in enumerate(all_sets):
        for x in st:
            elem_to_sets[x].append(s_idx)

    def solve(rem_budget, active_sets, excluded):
        # Unit propagation loop
        forced = []
        active = list(active_sets)
        excl = set(excluded)

        while True:
            if not active:
                return set(forced)
            if rem_budget < 0:
                return None

            # Check empty sets and unit sets
            unit_elem = None
            smallest_idx = -1
            smallest_avail = None

            for s_idx in active:
                avail = all_sets[s_idx].difference(excl)
                sz = len(avail)
                if sz == 0:
                    return None
                if sz == 1:
                    unit_elem = next(iter(avail))
                    break
                if smallest_avail is None or sz < len(smallest_avail):
                    smallest_avail = avail
                    smallest_idx = s_idx

            if unit_elem is not None:
                if rem_budget == 0:
                    return None
                forced.append(unit_elem)
                rem_budget -= 1
                hit_set = set(elem_to_sets[unit_elem])
                active = [idx for idx in active if idx not in hit_set]
                continue

            # Exact lower bound: count unhit pairwise-disjoint mandatory sets
            # PLUS greedily pack any additional unhit sets disjoint from all packed sets
            active_set_ids = set(active)
            lb = 0
            used_elems = set()
            for m_idx in mand_indices:
                if m_idx in active_set_ids:
                    lb += 1
                    used_elems.update(all_sets[m_idx].difference(excl))
            if lb > rem_budget:
                return None

            # Pack additional pairwise-disjoint unhit sets (ordered by smallest available size)
            extra_cands = []
            for s_idx in active:
                avail = all_sets[s_idx].difference(excl)
                if not avail.intersection(used_elems):
                    extra_cands.append((len(avail), avail))
            extra_cands.sort(key=lambda item: item[0])
            for _, avail in extra_cands:
                if not avail.intersection(used_elems):
                    lb += 1
                    used_elems.update(avail)
                    if lb > rem_budget:
                        return None

            # Branch on smallest unhit set (prefer smallest_avail, sorted deterministically)
            branch_elems = sorted(smallest_avail)
            local_excl = set(excl)
            for x in branch_elems:
                if rem_budget >= 1:
                    hit_set = set(elem_to_sets[x])
                    next_active = [idx for idx in active if idx not in hit_set]
                    sub = solve(rem_budget - 1, next_active, local_excl)
                    if sub is not None:
                        sub.add(x)
                        sub.update(forced)
                        return sub
                local_excl.add(x)
            return None

    return solve(budget, list(range(len(all_sets))), set())


def build_honest_witness(elems, H_edges, psi_sol):
    """Construct the exact size-5k hitting set from Lemma 3.1."""
    chosen = set()
    for idx, tag in enumerate(elems):
        kind = tag[0]
        if kind == "C":
            _, i, _, u = tag
            if psi_sol[i] == u:
                chosen.add(idx)
        elif kind == "V":
            _, a, _, w = tag
            if psi_sol[a] == w:
                chosen.add(idx)
        elif kind == "E":
            _, e_idx, u, v = tag
            i, j = H_edges[e_idx]
            if psi_sol[i] == u and psi_sol[j] == v:
                chosen.add(idx)
    return chosen


def main():
    nodes, imports, binops = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} binops={binops}")

    # 1. Partition-pair checks
    chk3, max3 = verify_partition_pairs(3, 6)
    chk4, max4 = verify_partition_pairs(4, 8)
    print(f"PARTITION_PAIRS_CHECK=PASS d3_pairs={chk3} d3_max={max3} d4_pairs={chk4} d4_max={max4}")

    # 2. Exhaustive soundness inequality checks
    sound_graphs = [
        ("K3", [(0, 1), (1, 2), (0, 2)]),
        ("K4", [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("K23", [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
        ("W4", [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (1, 4)]),
        ("C5", [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
    ]
    total_ab = 0
    for gname, gedges in sound_graphs:
        total_ab += verify_soundness_inequality(gname, gedges)
    print(f"SOUNDNESS_INEQ_CHECK=PASS graphs={len(sound_graphs)} total_AB_pairs={total_ab}")

    # 3. Exhaustive (3,6) + exact hitting-set checks across YES/NO instances
    test_cases = [
        # (name, t_verts, H_edges, V_sizes, allowed_edges, expect_yes, run_exact_hs, run_proj4)
        (
            "K3_n2_YES",
            3,
            [(0, 1), (1, 2), (0, 2)],
            [2, 2, 2],
            {(0, 1): [(0, 0), (1, 1), (0, 1)], (1, 2): [(0, 0), (1, 1)], (0, 2): [(0, 0), (1, 0)]},
            True,
            True,
            True,
        ),
        (
            "K3_n2_NO",
            3,
            [(0, 1), (1, 2), (0, 2)],
            [2, 2, 2],
            {(0, 1): [(0, 0), (1, 1)], (1, 2): [(0, 0), (1, 1)], (0, 2): [(0, 1), (1, 0)]},
            False,
            True,
            True,
        ),
        (
            "K3_n3_YES",
            3,
            [(0, 1), (1, 2), (0, 2)],
            [3, 3, 3],
            {
                (0, 1): [(0, 0), (1, 1), (2, 2), (0, 1), (1, 2)],
                (1, 2): [(0, 0), (1, 1), (2, 2), (1, 0), (2, 1)],
                (0, 2): [(0, 0), (1, 2), (2, 1), (0, 1), (2, 0)],
            },
            True,
            True,
            False,
        ),
        (
            "K3_n3_NO",
            3,
            [(0, 1), (1, 2), (0, 2)],
            [3, 3, 3],
            {
                (0, 1): [(0, 0), (1, 1), (2, 2)],
                (1, 2): [(0, 0), (1, 1), (2, 2)],
                (0, 2): [(0, 1), (1, 2), (2, 0)],
            },
            False,
            True,
            False,
        ),
        (
            "K3_full_n3",
            3,
            [(0, 1), (1, 2), (0, 2)],
            [3, 3, 3],
            {
                (0, 1): [(u, v) for u in range(3) for v in range(3)],
                (1, 2): [(u, v) for u in range(3) for v in range(3)],
                (0, 2): [(u, v) for u in range(3) for v in range(3)],
            },
            True,
            False,
            False,
        ),
        (
            "P3_full_n3_proj4",
            3,
            [(0, 1), (0, 2)],
            [3, 3, 3],
            {
                (0, 1): [(u, v) for u in range(3) for v in range(3)],
                (0, 2): [(u, v) for u in range(3) for v in range(3)],
            },
            True,
            False,
            True,
        ),
        (
            "K4_n2_YES",
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
            [2, 2, 2, 2],
            {
                (0, 1): [(0, 0), (1, 1), (0, 1)],
                (0, 2): [(0, 0), (1, 1)],
                (0, 3): [(0, 0), (1, 1)],
                (1, 2): [(0, 0), (1, 1)],
                (1, 3): [(0, 0), (1, 1)],
                (2, 3): [(0, 0), (1, 0)],
            },
            True,
            True,
            False,
        ),
        (
            "K4_n2_NO",
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
            [2, 2, 2, 2],
            {
                (0, 1): [(0, 0), (1, 1)],
                (0, 2): [(0, 0), (1, 1)],
                (0, 3): [(0, 0), (1, 1)],
                (1, 2): [(0, 0), (1, 1)],
                (1, 3): [(0, 0), (1, 1)],
                (2, 3): [(0, 1), (1, 0)],
            },
            False,
            True,
            False,
        ),
        (
            "K4_singletonV0_YES",
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
            [1, 2, 2, 2],
            {
                (0, 1): [(0, 0), (0, 1)],
                (0, 2): [(0, 0), (0, 1)],
                (0, 3): [(0, 0), (0, 1)],
                (1, 2): [(0, 0), (1, 1)],
                (1, 3): [(0, 0), (1, 1)],
                (2, 3): [(0, 0), (1, 1)],
            },
            True,
            True,
            False,
        ),
        (
            "K4_singletonV0_NO",
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
            [1, 2, 2, 2],
            {
                (0, 1): [(0, 0), (0, 1)],
                (0, 2): [(0, 0), (0, 1)],
                (0, 3): [(0, 0), (0, 1)],
                (1, 2): [(0, 0), (1, 1)],
                (1, 3): [(0, 0), (1, 1)],
                (2, 3): [(0, 1), (1, 0)],
            },
            False,
            True,
            False,
        ),
        (
            "K23_skew_YES",
            5,
            [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)],
            [3, 2, 2, 2, 2],
            {
                (0, 2): [(0, 0), (1, 1), (2, 0)],
                (0, 3): [(0, 0), (1, 1), (2, 1)],
                (0, 4): [(0, 0), (1, 1), (2, 0)],
                (1, 2): [(0, 0), (1, 1)],
                (1, 3): [(0, 1), (1, 0)],
                (1, 4): [(0, 0), (1, 1)],
            },
            True,
            True,
            False,
        ),
        (
            "K23_skew_NO",
            5,
            [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)],
            [2, 2, 2, 2, 2],
            {
                (0, 2): [(0, 0), (1, 1)],
                (0, 3): [(0, 0), (1, 1)],
                (0, 4): [(0, 0), (1, 1)],
                (1, 2): [(0, 0), (1, 1)],
                (1, 3): [(0, 1), (1, 0)],
                (1, 4): [(0, 0), (1, 1)],
            },
            False,
            True,
            False,
        ),
        (
            "W4_emptyFiber_YES",
            5,
            [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (1, 4)],
            [3, 2, 2, 2, 2],
            {
                (0, 1): [(0, 0), (1, 1)],
                (0, 2): [(0, 0), (1, 1)],
                (0, 3): [(0, 0), (1, 1)],
                (0, 4): [(0, 0), (1, 1)],
                (1, 2): [(0, 0), (1, 1)],
                (2, 3): [(0, 0), (1, 1)],
                (3, 4): [(0, 0), (1, 1)],
                (1, 4): [(0, 0), (1, 1)],
            },
            True,
            True,
            False,
        ),
        (
            "W4_emptyFiber_NO",
            5,
            [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (1, 4)],
            [3, 2, 2, 2, 2],
            {
                (0, 1): [(0, 0), (1, 1)],
                (0, 2): [(0, 0), (1, 1)],
                (0, 3): [(0, 0), (1, 1)],
                (0, 4): [(0, 0), (1, 1)],
                (1, 2): [(0, 0), (1, 1)],
                (2, 3): [(0, 0), (1, 1)],
                (3, 4): [(0, 0), (1, 1)],
                (1, 4): [(0, 1), (1, 0)],
            },
            False,
            True,
            False,
        ),
        # Trivial edge cases: isolated vertex + empty edge list / empty E_e / empty V_i
        ("TRIV_isolated_YES", 2, [], [2, 1], {}, True, True, False),
        ("TRIV_emptyV_NO", 2, [(0, 1)], [0, 2], {(0, 1): []}, False, True, False),
        ("TRIV_emptyE_NO", 2, [(0, 1)], [2, 2], {(0, 1): []}, False, True, False),
    ]

    total_triples = 0
    total_quads = 0
    for name, tv, He, Vs, Ee, expect_yes, run_hs, run_p4 in test_cases:
        psi_sol = check_psi_exact(tv, He, Vs, Ee)
        assert (psi_sol is not None) == expect_yes, (name, psi_sol, expect_yes)

        elems, sets_list, kp, mand = build_psi_reduction(tv, He, Vs, Ee)
        mp3, n_triples = exact_max_proj_3(len(elems), sets_list)
        total_triples += n_triples
        assert mp3 <= 6, (name, mp3)

        p4_str = ""
        if run_p4:
            mp4, n_quads = exact_max_proj_4(len(elems), sets_list)
            total_quads += n_quads
            assert mp4 <= 9, (name, mp4)
            p4_str = f" max_proj_4={mp4} quads={n_quads}"

        hs_str = ""
        if run_hs:
            if expect_yes:
                if He:
                    wit = build_honest_witness(elems, He, psi_sol)
                    assert len(wit) == kp and verify_hitting_set(sets_list, wit), name
                else:
                    assert kp == 0 and verify_hitting_set(sets_list, set()), name
                if kp >= 1:
                    smaller = exact_hitting_set_exists(len(elems), sets_list, mand, kp - 1)
                    assert smaller is None, (name, "found smaller hitting set!", smaller)
                hs_str = f" min_hs={kp}(exact)"
            else:
                none_k = exact_hitting_set_exists(len(elems), sets_list, mand, kp)
                assert none_k is None, (name, "NO instance had hitting set <= k'!", none_k)
                wit_plus1 = exact_hitting_set_exists(len(elems), sets_list, mand, kp + 1)
                assert wit_plus1 is not None and verify_hitting_set(sets_list, wit_plus1), name
                hs_str = f" min_hs={kp + 1}(exact)"

        print(f"CASE {name}: |X|={len(elems)} |C|={len(sets_list)} k'={kp} max_proj_3={mp3} triples={n_triples}{p4_str}{hs_str}")

    print(f"TOTAL_EXHAUSTIVE_CHECKS triples={total_triples} quads={total_quads} cases={len(test_cases)}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
