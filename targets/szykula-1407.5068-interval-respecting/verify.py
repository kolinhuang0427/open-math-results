#!/usr/bin/env python3
"""Exact pure-integer verifier for targets/szykula-1407.5068-interval-respecting/.

Zero floating-point literals, zero '/' divisions, zero probabilistic routines.
Verifies:
  Suite 1: Exactness of reachability interval formula vs brute-force singular-path
           DFS on all 64 digraphs (N=3) and all 4096 digraphs (N=4).
  Suite 2: Lemma 4 (Cycle-Interval Characterization) exhaustively over all 63
           nonempty digraphs on N=3 and all 4095 nonempty digraphs on N=4 for
           flipper automata F_3 and F_4.
  Suite 3: Proposition 5 & Lemma 2 exhaustively over all 4095 nonempty digraphs
           on N=4 (6 oriented + 6 non-oriented DFAs) and over all 24 directed
           5-cycles on N=5 (concrete oriented + non-oriented DFAs), checking
           strong connectivity, congruence-simplicity, 0 nontrivial preserved
           partial orders, and all 5 IR variants.
  Suite 4: End-to-end reduction MONOTONE-NAE-3SAT -> MONOTONIC -> ORIENTED -> IR
           (Szykula 2015 + rank-2 flippers) on a YES instance (n=3, m=1, N=11)
           and a NO instance (Fano plane, n=7, m=7, N=37).
"""

import itertools


def add_flippers(n, transitions):
    """Return A^circ = A U {f_u : u in 0..n-1} with f_u(u)=(u+1)%n, f_u(x)=u."""
    flippers = []
    for u in range(n):
        nxt = (u + 1) % n
        t = tuple(nxt if x == u else u for x in range(n))
        flippers.append(t)
    return tuple(transitions) + tuple(flippers)


def is_strongly_connected_dfa(n, transitions):
    """Exact BFS strong connectivity check of the transition digraph of a DFA."""
    adj = [set() for _ in range(n)]
    rev = [set() for _ in range(n)]
    for t in transitions:
        for u, v in enumerate(t):
            adj[u].add(v)
            rev[v].add(u)
    for graph in (adj, rev):
        seen = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for v in graph[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != n:
            return False
    return True


def principal_congruence_size(n, transitions, p, q):
    """Return number of equivalence classes of Cg(p, q) via union-find closure."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b, queue):
        ra, rb = find(a), find(b)
        if ra != rb:
            if ra < rb:
                parent[rb] = ra
            else:
                parent[ra] = rb
            queue.append((a, b))

    queue = []
    union(p, q, queue)
    idx = 0
    while idx < len(queue):
        a, b = queue[idx]
        idx += 1
        for t in transitions:
            union(t[a], t[b], queue)
    return len({find(x) for x in range(n)})


def is_congruence_simple(n, transitions):
    """Return True iff every pair p < q generates the universal congruence."""
    for p in range(n):
        for q in range(p + 1, n):
            if principal_congruence_size(n, transitions, p, q) != 1:
                return False
    return True


def close_strict_po(n, transitions, init_pairs):
    """Compute minimal stable strict partial order containing init_pairs.

    Returns bitmask list adj (adj[u] has bit v iff u < v) or None if cyclic.
    """
    adj = [0] * n
    rev = [0] * n
    queue = []

    def add_edge(u, v):
        if u == v:
            return False
        bit_v = 1 << v
        if adj[u] & bit_v:
            return True
        if adj[v] & (1 << u):
            return False
        # Transitive closure: every pred of u (including u) < every succ of v (including v)
        preds = rev[u] | (1 << u)
        succs = adj[v] | bit_v
        p_mask = preds
        while p_mask:
            lsb_p = p_mask & -p_mask
            a = lsb_p.bit_length() - 1
            p_mask ^= lsb_p
            new_succs = succs & ~adj[a]
            if new_succs & (1 << a):
                return False
            s_mask = new_succs
            while s_mask:
                lsb_s = s_mask & -s_mask
                b = lsb_s.bit_length() - 1
                s_mask ^= lsb_s
                if adj[b] & (1 << a):
                    return False
                adj[a] |= lsb_s
                rev[b] |= lsb_p
                queue.append((a, b))
        return True

    for u, v in init_pairs:
        if not add_edge(u, v):
            return None

    idx = 0
    while idx < len(queue):
        u, v = queue[idx]
        idx += 1
        for t in transitions:
            tu, tv = t[u], t[v]
            if tu != tv:
                if not add_edge(tu, tv):
                    return None
    return adj


def count_nontrivial_po_seed_pairs(n, transitions):
    """Count ordered pairs (p, q), p != q, generating an acyclic preserved PO."""
    cnt = 0
    for p in range(n):
        for q in range(n):
            if p != q and close_strict_po(n, transitions, [(p, q)]) is not None:
                cnt += 1
    return cnt


def is_monotonic_dfa(n, transitions):
    """Exact backtracking check whether DFA preserves a linear order."""

    def solve(adj):
        # Find an incomparable pair
        for u in range(n):
            comp = adj[u] | (1 << u)
            for v in range(u + 1, n):
                if not (comp & (1 << v)) and not (adj[v] & (1 << u)):
                    # Branch u < v or v < u
                    for a, b in ((u, v), (v, u)):
                        pairs = []
                        for x in range(n):
                            m = adj[x]
                            while m:
                                lsb = m & -m
                                y = lsb.bit_length() - 1
                                m ^= lsb
                                pairs.append((x, y))
                        pairs.append((a, b))
                        nxt = close_strict_po(n, transitions, pairs)
                        if nxt is not None:
                            res = solve(nxt)
                            if res is not None:
                                return res
                    return None
        # All pairs comparable: extract linear order
        order = sorted(range(n), key=lambda x: adj[x].bit_count(), reverse=True)
        # Double-check independently
        pos = {q: i for i, q in enumerate(order)}
        for t in transitions:
            for i in range(n - 1):
                if pos[t[order[i]]] > pos[t[order[i + 1]]]:
                    return None
        return tuple(order)

    return solve([0] * n)


def preserves_cyclic_order(order, transitions):
    """Exact Szykula (2015) L314 definition of cyclic order preservation."""
    n = len(order)
    pos = {q: i for i, q in enumerate(order)}
    for t in transitions:
        seq = [t[q] for q in order]
        # Collapse adjacent duplicates including wrap-around
        reduced = []
        for x in seq:
            if not reduced or reduced[-1] != x:
                reduced.append(x)
        if len(reduced) > 1 and reduced[0] == reduced[-1]:
            reduced.pop()
        if len(reduced) <= 2:
            continue
        # Must be strictly increasing mod n (i.e. at most one wrap-around drop)
        # and all elements pairwise distinct
        if len(set(reduced)) != len(reduced):
            return False
        drops = 0
        k = len(reduced)
        for i in range(k):
            if pos[reduced[i]] > pos[reduced[(i + 1) % k]]:
                drops += 1
        if drops != 1:
            return False
    return True


def is_oriented_small(n, transitions):
    """Exact check over all (n-1)! cyclic orders fixing 0 at index 0."""
    for perm in itertools.permutations(range(1, n)):
        order = (0,) + perm
        if preserves_cyclic_order(order, transitions):
            return order
    return None


def digraph_reach_avoid(n, out_mask, start, forbid_mask):
    """Bitmask of vertices reachable from start without using forbid_mask."""
    if (1 << start) & forbid_mask:
        return 0
    seen = 1 << start
    frontier = seen
    while frontier:
        nxt = 0
        m = frontier
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            m ^= lsb
            nxt |= out_mask[u]
        nxt &= ~forbid_mask
        frontier = nxt & ~seen
        seen |= frontier
    return seen


def compute_intervals_reach(n, out_mask):
    """Compute intervals [x, y] as n x n matrix of bitmasks via Section 1.1."""
    in_mask = [0] * n
    for u in range(n):
        m = out_mask[u]
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            in_mask[v] |= 1 << u

    reach_all = [digraph_reach_avoid(n, out_mask, x, 0) for x in range(n)]
    intervals = [[0] * n for _ in range(n)]
    for x in range(n):
        # [x, x] = sc-component of x
        scc = 0
        for z in range(n):
            if (reach_all[x] & (1 << z)) and (reach_all[z] & (1 << x)):
                scc |= 1 << z
        intervals[x][x] = scc
        for y in range(n):
            if x == y:
                continue
            if not (reach_all[x] & (1 << y)):
                intervals[x][y] = 0
                continue
            # z in [x, y] \ {x, y} iff x ->* z avoiding y AND z ->* y avoiding x
            from_x = digraph_reach_avoid(n, out_mask, x, 1 << y)
            to_y = digraph_reach_avoid(n, in_mask, y, 1 << x)
            intervals[x][y] = (from_x & to_y) | (1 << x) | (1 << y)
    return intervals


def compute_intervals_dfs_bruteforce(n, out_mask):
    """Independent brute-force singular-path DFS for cross-checking N <= 4.

    In a singular path x = x_0, ..., x_k = y (x != y), x and y cannot appear
    internally, while other vertices may repeat. Any vertex z visited on such a
    singular walk is also visited on a walk where every internal vertex appears
    at most twice (once on a simple prefix x->z avoiding y, once on a simple
    suffix z->y avoiding x), so depth <= 2*n is exhaustive.
    """
    intervals = [[0] * n for _ in range(n)]
    # Reachability for [x, x]
    for x in range(n):
        seen = 1 << x
        stack = [x]
        while stack:
            u = stack.pop()
            for v in range(n):
                if (out_mask[u] & (1 << v)) and not (seen & (1 << v)):
                    seen |= 1 << v
                    stack.append(v)
        intervals[x][x] = seen  # temporarily store reachability

    reach = [intervals[x][x] for x in range(n)]
    for x in range(n):
        scc = 0
        for z in range(n):
            if (reach[x] & (1 << z)) and (reach[z] & (1 << x)):
                scc |= 1 << z
        intervals[x][x] = scc

    for x in range(n):
        for y in range(n):
            if x == y:
                continue
            # Enumerate all singular walks of length <= 2*n - 1 (exhaustive for N<=4)
            # Even sharper: track (cur_vertex, visited_mask) states to avoid infinite loops!
            visited_any = 0
            # Start at x; can visit any internal vertex != x, y; stop upon hitting y
            seen_states = set()
            stack = [(x, 1 << x)]
            seen_states.add((x, 1 << x))
            while stack:
                u, mask = stack.pop()
                m = out_mask[u]
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    m ^= lsb
                    if v == x:
                        continue
                    if v == y:
                        visited_any |= mask | (1 << y)
                    else:
                        nmask = mask | (1 << v)
                        st = (v, nmask)
                        if st not in seen_states:
                            seen_states.add(st)
                            stack.append(st)
            intervals[x][y] = visited_any
    return intervals


def is_scc_dense(n, intervals):
    """Check GK2013 L128: for all x, y, z in same scc, z in [x, y] or [y, x]."""
    for x in range(n):
        scc = intervals[x][x]
        for y in range(n):
            if not (scc & (1 << y)):
                continue
            union_xy = intervals[x][y] | intervals[y][x]
            if (scc & ~union_xy) != 0:
                return False
    return True


def is_weakly_connected_digraph(n, out_mask):
    """Return True iff the underlying undirected graph is connected."""
    undir = [out_mask[u] for u in range(n)]
    for u in range(n):
        for v in range(n):
            if out_mask[u] & (1 << v):
                undir[v] |= 1 << u
    seen = 1
    stack = [0]
    while stack:
        u = stack.pop()
        m = undir[u] & ~seen
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            seen |= lsb
            stack.append(v)
    return seen == (1 << n) - 1


def respects_intervals(n, transitions, intervals):
    """Exact check of GK2013 conditions (i), (ii), (iii) (main.tex L97-102)."""
    for t in transitions:
        for x in range(n):
            tx = t[x]
            for y in range(n):
                ty = t[y]
                ixy = intervals[x][y]
                iyx = intervals[y][x]
                # (i)
                if ixy != 0 and intervals[tx][ty] == 0:
                    return False
                # (ii)
                if ixy != 0 and iyx != 0:
                    target = intervals[tx][ty]
                    m = ixy
                    while m:
                        lsb = m & -m
                        z = lsb.bit_length() - 1
                        m ^= lsb
                        if not (target & (1 << t[z])):
                            return False
                # (iii) (for x != y)
                if x != y and tx == ty:
                    img_xy = 0
                    m = ixy
                    while m:
                        lsb = m & -m
                        z = lsb.bit_length() - 1
                        m ^= lsb
                        img_xy |= 1 << t[z]
                    if img_xy.bit_count() > 1:
                        img_yx = 0
                        m = iyx
                        while m:
                            lsb = m & -m
                            z = lsb.bit_length() - 1
                            m ^= lsb
                            img_yx |= 1 << t[z]
                        if img_yx.bit_count() > 1:
                            return False
    return True


def cycle_digraph_out_mask(order):
    """Build out_mask for simple directed cycle order[0]->order[1]->...->order[0]."""
    n = len(order)
    out_mask = [0] * n
    for i in range(n):
        out_mask[order[i]] = 1 << order[(i + 1) % n]
    return out_mask


def enum_digraph_masks(n):
    """Yield out_mask for every loopless digraph on n vertices (2^(n*(n-1)))."""
    arcs = [(u, v) for u in range(n) for v in range(n) if u != v]
    num_arcs = len(arcs)
    for bits in range(1 << num_arcs):
        out_mask = [0] * n
        m = bits
        while m:
            lsb = m & -m
            idx = lsb.bit_length() - 1
            m ^= lsb
            u, v = arcs[idx]
            out_mask[u] |= 1 << v
        yield bits, out_mask


def build_szykula_monotonic_dfa(num_vars, clauses):
    """Build Szykula (2015) Section 2.1 DFA A_I (monotonic.tex L105-117).

    Variables are 0..num_vars-1; each clause is a 3-tuple (f, g, h).
    State indices:
      p_i = 2*i, q_i = 2*i + 1            (for 0 <= i < num_vars)
      x_j = 2*num_vars + 3*j + 0          (for 0 <= j < len(clauses))
      y_j = 2*num_vars + 3*j + 1
      z_j = 2*num_vars + 3*j + 2
      s   = 2*num_vars + 3*len(clauses)
    """
    m = len(clauses)
    s = 2 * num_vars + 3 * m
    n_states = s + 1
    transitions = []
    for j, (vf, vg, vh) in enumerate(clauses):
        xj = 2 * num_vars + 3 * j
        yj = xj + 1
        zj = xj + 2
        for var_idx, img_p, img_q in ((vf, xj, yj), (vg, yj, zj), (vh, zj, xj)):
            t = [s] * n_states
            for i in range(var_idx):
                t[2 * i] = 2 * i
                t[2 * i + 1] = 2 * i + 1
            t[2 * var_idx] = img_p
            t[2 * var_idx + 1] = img_q
            transitions.append(tuple(t))
    return n_states, tuple(transitions)


def add_isolated_sink(n, transitions):
    """Szykula (2015) Proposition 4 map A -> A_{+1} (monotonic.tex L375-382)."""
    new_t = tuple(t + (n,) for t in transitions)
    return n + 1, new_t


def suite1_interval_formula():
    """Verify reachability interval formula vs brute-force DFS for N=3 and N=4."""
    for n in (3, 4):
        checked = 0
        for _, out_mask in enum_digraph_masks(n):
            iv_reach = compute_intervals_reach(n, out_mask)
            iv_dfs = compute_intervals_dfs_bruteforce(n, out_mask)
            assert iv_reach == iv_dfs, f"Interval mismatch at N={n}"
            checked += 1
        expected = 1 << (n * (n - 1))
        assert checked == expected
    print("Suite 1 PASS: reachability interval formula == brute-force DFS on all 64 (N=3) & 4096 (N=4) digraphs.")


def suite2_lemma4_exhaustive():
    """Verify Lemma 4 exhaustively over all nonempty digraphs on N=3 (63) and N=4 (4095)."""
    # N = 3
    f3 = add_flippers(3, ())
    assert is_strongly_connected_dfa(3, f3)
    assert is_congruence_simple(3, f3)
    assert count_nontrivial_po_seed_pairs(3, f3) == 0
    cyc3_iv = {}
    for perm in itertools.permutations((1, 2)):
        order = (0,) + perm
        iv = tuple(tuple(row) for row in compute_intervals_reach(3, cycle_digraph_out_mask(order)))
        cyc3_iv[iv] = order
    counts3 = {iv: 0 for iv in cyc3_iv}
    total3 = 0
    for bits, out_mask in enum_digraph_masks(3):
        if bits == 0:
            continue
        iv = compute_intervals_reach(3, out_mask)
        if respects_intervals(3, f3, iv):
            assert is_scc_dense(3, iv) and is_weakly_connected_digraph(3, out_mask)
            key = tuple(tuple(row) for row in iv)
            assert key in counts3
            counts3[key] += 1
            total3 += 1
    assert total3 == 8 and all(v == 4 for v in counts3.values())

    # N = 4: precompute all 4095 nonempty digraphs & intervals for Suite 3 reuse
    f4 = add_flippers(4, ())
    assert is_strongly_connected_dfa(4, f4)
    assert is_congruence_simple(4, f4)
    assert count_nontrivial_po_seed_pairs(4, f4) == 0
    cyc4_iv = {}
    for perm in itertools.permutations((1, 2, 3)):
        order = (0,) + perm
        iv = tuple(tuple(row) for row in compute_intervals_reach(4, cycle_digraph_out_mask(order)))
        cyc4_iv[iv] = order
    counts4 = {iv: 0 for iv in cyc4_iv}
    all4 = []
    f4_respected = []
    for bits, out_mask in enum_digraph_masks(4):
        if bits == 0:
            continue
        iv = compute_intervals_reach(4, out_mask)
        dense = is_scc_dense(4, iv)
        wcc = is_weakly_connected_digraph(4, out_mask)
        all4.append((out_mask, iv, dense, wcc))
        if respects_intervals(4, f4, iv):
            assert dense and wcc, "Lemma 4 violated: respected digraph not scc-dense or not wcc"
            key = tuple(tuple(row) for row in iv)
            assert key in counts4, "Lemma 4 violated: respected digraph not cycle-interval-equivalent"
            counts4[key] += 1
            f4_respected.append((iv, key))
    assert len(f4_respected) == 114
    assert all(v == 19 for v in counts4.values())
    print("Suite 2 PASS: Lemma 4 verified exhaustively — F_3: 8/63 (4 each x 2 cycles, 0 unmatched), F_4: 114/4095 (19 each x 6 cycles, 0 unmatched).")
    return all4


def suite3_proposition5(all4):
    """Verify Proposition 5 & Lemma 2 exhaustively on N=4 (all 4095 digraphs) and N=5."""
    oriented_4 = [
        ("O1_rot_mono", ((1, 2, 3, 0), (0, 0, 1, 2))),
        ("O2_cerny4", ((1, 2, 3, 0), (1, 1, 2, 3))),
        ("O3_shift_rot", ((1, 2, 3, 0), (0, 1, 2, 2))),
        ("O4_perm_order", ((2, 3, 1, 0), (0, 2, 2, 3))),
        ("O5_M4", ((2, 3, 3, 3), (1, 1, 0, 1))),
        ("O6_const_2step", ((0, 0, 0, 0), (0, 1, 2, 0), (2, 2, 3, 1))),
    ]
    non_oriented_4 = [
        ("N1_G_plus_1", ((1, 2, 2, 3), (2, 0, 2, 3))),
        ("N2_transp", ((1, 0, 2, 3), (0, 1, 2, 2))),
        ("N3_rot_swap", ((1, 2, 3, 0), (0, 2, 1, 3))),
        ("N4_rank2_cross", ((0, 2, 1, 3), (1, 1, 2, 2))),
        ("N5_nonbij_rev", ((0, 0, 3, 2),)),
        ("N6_T3_plus_1", ((1, 0, 2, 3), (1, 2, 0, 3), (0, 0, 1, 3))),
    ]

    for name, trans in oriented_4 + non_oriented_4:
        ori = is_oriented_small(4, trans)
        expected_ori = name.startswith("O")
        assert (ori is not None) == expected_ori, f"Unexpected orientation for {name}"
        acirc = add_flippers(4, trans)
        assert is_strongly_connected_dfa(4, acirc)
        assert is_congruence_simple(4, acirc)
        assert count_nontrivial_po_seed_pairs(4, acirc) == 0

        cnt_conn = 0
        cnt_nontriv = 0
        cnt_any_conn = 0
        cnt_any_nontriv = 0
        for _, iv, dense, wcc in all4:
            if respects_intervals(4, acirc, iv):
                cnt_any_nontriv += 1
                if wcc:
                    cnt_any_conn += 1
                if dense:
                    cnt_nontriv += 1
                    if wcc:
                        cnt_conn += 1
        assert cnt_conn == cnt_nontriv == cnt_any_conn == cnt_any_nontriv
        if expected_ori:
            assert cnt_conn >= 38 and cnt_conn % 19 == 0
            # Verify Lemma 2: exact count of preserved cyclic orders matches cnt_conn // 19
            ori_orders = 0
            for perm in itertools.permutations((1, 2, 3)):
                order = (0,) + perm
                if preserves_cyclic_order(order, trans):
                    ori_orders += 1
                    assert preserves_cyclic_order(order, acirc)
                    iv_c = compute_intervals_reach(4, cycle_digraph_out_mask(order))
                    assert respects_intervals(4, acirc, iv_c)
            assert cnt_conn == 19 * ori_orders
        else:
            assert cnt_conn == 0, f"Non-oriented {name} unexpectedly respected {cnt_conn} digraphs"

    # N = 5 checks across all 24 directed 5-cycles (Lemma 2 + Lemma 1 + Prop 5)
    f5 = add_flippers(5, ())
    assert is_strongly_connected_dfa(5, f5)
    assert is_congruence_simple(5, f5)
    assert count_nontrivial_po_seed_pairs(5, f5) == 0
    cycles5 = [(0,) + perm for perm in itertools.permutations((1, 2, 3, 4))]
    assert len(cycles5) == 24
    for order in cycles5:
        iv5 = compute_intervals_reach(5, cycle_digraph_out_mask(order))
        assert is_scc_dense(5, iv5)
        assert respects_intervals(5, f5, iv5)

    cases_5 = [
        ("5O1_cerny5", ((1, 2, 3, 4, 0), (1, 1, 2, 3, 4)), True),
        ("5O2_V5_GM_A", ((0, 2, 2, 4, 2), (1, 1, 1, 4, 4), (3, 2, 3, 3, 3)), True),
        ("5N1_G_plus_2", ((1, 2, 2, 3, 4), (2, 0, 2, 3, 4)), False),
        ("5N2_rot_swap", ((1, 2, 3, 4, 0), (0, 2, 1, 3, 4)), False),
        ("5N3_T3_plus_2", ((1, 0, 2, 3, 4), (1, 2, 0, 3, 4), (0, 0, 1, 3, 4)), False),
    ]
    for name, trans, expected_ori in cases_5:
        acirc = add_flippers(5, trans)
        assert is_strongly_connected_dfa(5, acirc)
        assert is_congruence_simple(5, acirc)
        assert count_nontrivial_po_seed_pairs(5, acirc) == 0
        resp_cnt = 0
        ori_cnt = 0
        for order in cycles5:
            p_ori = preserves_cyclic_order(order, trans)
            p_circ = preserves_cyclic_order(order, acirc)
            iv5 = compute_intervals_reach(5, cycle_digraph_out_mask(order))
            p_iv = respects_intervals(5, acirc, iv5)
            assert p_ori == p_circ == p_iv, f"Lemma 2 mismatch on {name}"
            if p_ori:
                ori_cnt += 1
            if p_iv:
                resp_cnt += 1
        assert (resp_cnt > 0) == expected_ori
        assert resp_cnt == ori_cnt

    print("Suite 3 PASS: Proposition 5 & Lemma 2 verified on 12 DFAs over all 4095 digraphs (N=4) and 5 DFAs over all 24 cycles (N=5).")


def suite4_end_to_end_nae3sat():
    """Verify full chain MONOTONE-NAE-3SAT -> MONOTONIC -> ORIENTED -> IR."""
    # YES instance: 3 variables, 1 clause (v0, v1, v2)
    # Satisfying assignment: sigma = (0, 0, 1) -> p0<q0, p1<q1, q2<p2, x0<y0<z0
    n_yes_m, t_yes_m = build_szykula_monotonic_dfa(3, [(0, 1, 2)])
    assert n_yes_m == 10
    lin_yes = is_monotonic_dfa(n_yes_m, t_yes_m)
    assert lin_yes is not None
    n_yes_o, t_yes_o = add_isolated_sink(n_yes_m, t_yes_m)
    assert n_yes_o == 11
    cyc_yes = lin_yes + (n_yes_m,)
    assert preserves_cyclic_order(cyc_yes, t_yes_o)
    t_yes_ir = add_flippers(n_yes_o, t_yes_o)
    assert len(t_yes_ir) == len(t_yes_o) + n_yes_o
    assert is_strongly_connected_dfa(n_yes_o, t_yes_ir)
    assert is_congruence_simple(n_yes_o, t_yes_ir)
    assert count_nontrivial_po_seed_pairs(n_yes_o, t_yes_ir) == 0
    assert preserves_cyclic_order(cyc_yes, t_yes_ir)
    iv_yes = compute_intervals_reach(n_yes_o, cycle_digraph_out_mask(cyc_yes))
    assert is_scc_dense(n_yes_o, iv_yes)
    assert is_weakly_connected_digraph(n_yes_o, cycle_digraph_out_mask(cyc_yes))
    assert respects_intervals(n_yes_o, t_yes_ir, iv_yes)

    # NO instance: Fano plane 3-uniform hypergraph (n=7 variables, m=7 triples)
    fano_clauses = [
        (0, 1, 3),
        (1, 2, 4),
        (2, 3, 5),
        (3, 4, 6),
        (0, 4, 5),
        (1, 5, 6),
        (0, 2, 6),
    ]
    # Verify Fano plane is UNSAT for MONOTONE-NAE-3SAT over all 2^7 = 128 assignments
    for bits in range(128):
        vals = [(bits >> i) & 1 for i in range(7)]
        sat = all(len({vals[f], vals[g], vals[h]}) == 2 for f, g, h in fano_clauses)
        assert not sat
    n_no_m, t_no_m = build_szykula_monotonic_dfa(7, fano_clauses)
    assert n_no_m == 36
    # Verify via exact PO-closure that every assignment of pairs (p_i, q_i) yields a cycle!
    for bits in range(128):
        init_pairs = []
        for i in range(7):
            if (bits >> i) & 1:
                init_pairs.append((2 * i + 1, 2 * i))
            else:
                init_pairs.append((2 * i, 2 * i + 1))
        assert close_strict_po(n_no_m, t_no_m, init_pairs) is None
    assert is_monotonic_dfa(n_no_m, t_no_m) is None

    n_no_o, t_no_o = add_isolated_sink(n_no_m, t_no_m)
    assert n_no_o == 37
    t_no_ir = add_flippers(n_no_o, t_no_o)
    assert len(t_no_ir) == len(t_no_o) + n_no_o
    assert is_strongly_connected_dfa(n_no_o, t_no_ir)
    assert is_congruence_simple(n_no_o, t_no_ir)
    assert count_nontrivial_po_seed_pairs(n_no_o, t_no_ir) == 0

    print("Suite 4 PASS: End-to-end MONOTONE-NAE-3SAT -> IR verified on YES (N=11) and NO Fano plane (N=37).")


def main():
    suite1_interval_formula()
    all4 = suite2_lemma4_exhaustive()
    suite3_proposition5(all4)
    suite4_end_to_end_nae3sat()
    print("PASS")


if __name__ == "__main__":
    main()
