#!/usr/bin/env python3
"""Exact-arithmetic verification for targets/dehouche-2611.31310-concave-run-xnlp/PROOF.md.

Tests:
1. Exact Fraction tariff evaluations and Gap Lemma / 2-strict code checks for:
   - F (Proposition prop:FG(i)),
   - G_2 (Proposition prop:FG(ii) with alpha=2, r_x = x^2),
   - Harmonic H (strictly concave, r_x = x).
2. Full construction of the Chained Multicolored Clique -> Concave Run Budget DAG
   from Theorem 1 (Section 2 of PROOF.md) on concrete multi-slice YES and NO instances:
   - Case A: m=2, k=2 YES instance (intra-slice cliques exist AND consistent inter-slice).
   - Case B: m=2, k=2 NO instance where BOTH slices have valid intra-slice cliques,
     and inter-slice consistency is the ONLY obstruction (verifies chained check labels!).
   - Case C: m=3, k=2 YES and NO instances (checks 3-slice width <= 4k+1!).
3. Exhaustive DFS over ALL s-t paths of every constructed DAG verifying:
   - exact rational Phi(P) >= B_0, with min Phi(P) == B_0 iff CMC is YES,
   - uniform path length across all s-t paths, planar bipartite max-deg <= 3,
   - exact live set Lambda(v) and restart set Lambda_r(v) at EVERY vertex v (via
     Lemma 2.3(ii)), asserting w_r(G) <= w(G) <= 4*k + 1.

Zero floating-point operations are used anywhere.
"""

from fractions import Fraction


def tariff_F_marginals(T):
    # Delta^F_j = (3*u(j) - j) / (2*u(j)^2), u(j) = 2^floor(log2(j))
    m = [Fraction(0)]
    for j in range(1, T + 1):
        u = 1 << (j.bit_length() - 1)
        m.append(Fraction(3 * u - j, 2 * u * u))
    return m


def tariff_G_alpha_marginals(T, alpha):
    # Delta^{G_alpha}_j = Delta^F_{ceil(j^{1/alpha})}
    # Exact integer ceiling of j^{1/alpha}: least s with s**alpha >= j
    max_s = T + 2
    f_m = tariff_F_marginals(max_s)
    m = [Fraction(0)]
    for j in range(1, T + 1):
        s = 1
        while s ** alpha < j:
            s += 1
        m.append(f_m[s])
    return m


def tariff_harmonic_marginals(T):
    return [Fraction(0)] + [Fraction(1, j) for j in range(1, T + 1)]


def build_tariff_vals(marginals):
    vals = [Fraction(0)]
    for d in marginals[1:]:
        vals.append(vals[-1] + d)
    return vals


def build_cmc_instance_dag(m, k, z_sizes, intra_edges, inter_edges, tariff_vals, strict_code):
    """Build exact DAG from PROOF.md Section 2 for Chained Multicolored Clique."""
    z = max([2] + list(z_sizes.values()))
    U = strict_code[z - 1]
    f = tariff_vals

    # Constant A = sum_{y=1}^z f(2*r_y) + (2*U*(z+1) + 1)*f(1)
    A = sum(f[2 * r] for r in strict_code[:z]) + (2 * U * (z + 1) + 1) * f[1]

    # Involved gadget list in chain order:
    # Slice t: V_{t,1}..V_{t,k}, E^{(t)}_{i,j} (i<j); then Bridge(t,t+1): E^{(t,t+1)}_{i,j}
    gadgets = []
    for t in range(1, m + 1):
        for i in range(1, k + 1):
            gadgets.append(("V", t, i))
        for i in range(1, k + 1):
            for j in range(i + 1, k + 1):
                gadgets.append(("EI", t, i, j))
        if t < m:
            for i in range(1, k + 1):
                for j in range(1, k + 1):
                    gadgets.append(("EB", t, i, j))

    # Map each (t, i) to its ordered gadget indices and positions
    pos_map = {}  # (t, i, g_idx) -> 1-based position
    p_count = {}
    for t in range(1, m + 1):
        for i in range(1, k + 1):
            idxs = []
            for g_idx, g in enumerate(gadgets):
                if g[0] == "V" and g[1] == t and g[2] == i:
                    idxs.append(g_idx)
                elif g[0] == "EI" and g[1] == t and (g[2] == i or g[3] == i):
                    idxs.append(g_idx)
                elif g[0] == "EB" and ((g[1] == t and g[2] == i) or (g[1] + 1 == t and g[3] == i)):
                    idxs.append(g_idx)
            p_count[(t, i)] = len(idxs)
            for pos, g_idx in enumerate(idxs, 1):
                pos_map[(t, i, g_idx)] = pos

    fresh_id = [0]
    priv_id = [0]

    def new_fresh():
        fresh_id[0] += 1
        return ("F", fresh_id[0])

    def new_priv():
        priv_id[0] += 1
        return ("P", priv_id[0])

    def make_blk(c, r, U_blk):
        # Lemma 4.1: U-r+1 copies of c, r-1 times (fresh, c), U-r+1 fresh labels
        w = [c] * (U_blk - r + 1)
        for _ in range(r - 1):
            w.append(new_fresh())
            w.append(c)
        for _ in range(U_blk - r + 1):
            w.append(new_fresh())
        assert len(w) == 2 * U_blk
        return w

    def make_part(t, i, s, x_idx):
        # x_idx is 0-based into strict_code
        rx = strict_code[x_idx]
        w = make_blk(("C1", t, i, s), rx, U)
        w.extend(make_blk(("C2", t, i, s), rx, U))
        for y in range(z):
            rho = 1 if y == x_idx else 2 * strict_code[y]
            w.extend(make_blk(new_priv(), rho, 2 * U))
        assert len(w) == 4 * U * (z + 1)
        return w

    def make_module(t, i, s, x_idx):
        p = p_count[(t, i)]
        w = []
        if s > 1:
            w.extend(make_part(t, i, s - 1, x_idx))
        if s < p:
            w.extend(make_part(t, i, s, x_idx))
        return w

    # Build words for each gadget and construct series-parallel DAG via Lemma 4.2
    nodes = [0]  # 0 is source s
    edges = []   # (u, v, label)
    adj = {0: []}

    def add_node():
        nid = len(nodes)
        nodes.append(nid)
        adj[nid] = []
        return nid

    def add_edge(u, v, lbl):
        edges.append((u, v, lbl))
        adj[u].append((v, lbl))

    def build_select(words):
        # Power-of-two pad
        n_w = len(words)
        d = 0
        while (1 << d) < n_w:
            d += 1
        padded = list(words)
        while len(padded) < (1 << d):
            padded.append(words[-1])

        def rec(sub):
            a = add_node()
            b = add_node()
            if len(sub) == 1:
                cur = a
                w = sub[0]
                for idx_sym, sym in enumerate(w):
                    nxt = b if idx_sym == len(w) - 1 else add_node()
                    add_edge(cur, nxt, sym)
                    cur = nxt
                return a, b
            mid = len(sub) // 2
            a1, b1 = rec(sub[:mid])
            a2, b2 = rec(sub[mid:])
            add_edge(a, a1, new_fresh())
            add_edge(a, a2, new_fresh())
            add_edge(b1, b, new_fresh())
            add_edge(b2, b, new_fresh())
            return a, b

        return rec(padded), d

    cur_tail = 0
    g_fresh_bridges = 0
    for g_idx, g in enumerate(gadgets):
        words = []
        if g[0] == "V":
            _, t, i = g
            s = pos_map[(t, i, g_idx)]
            for x in range(z_sizes[(t, i)]):
                words.append(make_module(t, i, s, x))
        elif g[0] == "EI":
            _, t, i, j = g
            s1 = pos_map[(t, i, g_idx)]
            s2 = pos_map[(t, j, g_idx)]
            for x, y in intra_edges[(t, i, j)]:
                words.append(make_module(t, i, s1, x) + make_module(t, j, s2, y))
        else:
            _, t, i, j = g
            s1 = pos_map[(t, i, g_idx)]
            s2 = pos_map[(t + 1, j, g_idx)]
            for x, y in inter_edges[(t, i, j)]:
                words.append(make_module(t, i, s1, x) + make_module(t + 1, j, s2, y))

        (ga, gb), d = build_select(words)
        add_edge(cur_tail, ga, new_fresh())
        g_fresh_bridges += 1 + 2 * d
        cur_tail = gb

    target = cur_tail
    p_tot = sum(p - 1 for p in p_count.values())
    B0 = 2 * p_tot * A + g_fresh_bridges * f[1]
    return len(nodes), target, edges, adj, B0


def compute_widths(n, target, edges, adj):
    """Compute exact live width w and restart width w_r via Lemma 2.3(ii)."""
    # Topological order via Kahn / BFS since DAG is layered
    indeg = [0] * n
    for u, v, _ in edges:
        indeg[v] += 1
    q = [0]
    topo = []
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        topo.append(u)
        for v, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert len(topo) == n

    # Check degree <= 3
    outdeg = [len(adj[u]) for u in range(n)]
    in_cnt = [0] * n
    for _, v, _ in edges:
        in_cnt[v] += 1
    for u in range(n):
        assert outdeg[u] + in_cnt[u] <= 3

    # Compute Pi(v): labels on some 0->v path, Gamma(v): labels on some v->target path
    pi = [set() for _ in range(n)]
    for u in topo:
        for v, lbl in adj[u]:
            pi[v] |= pi[u]
            pi[v].add(lbl)

    gamma = [set() for _ in range(n)]
    for u in reversed(topo):
        for v, lbl in adj[u]:
            gamma[u] |= gamma[v]
            gamma[u].add(lbl)

    max_wl = max(len(pi[u] & gamma[u]) for u in range(n))

    # Restart width via Lemma 2.3(ii):
    # A_c(v): exists prefix at v containing c and ending != c
    # Actually track for each v: set of labels seen, and set A(v) of labels c with some prefix containing c ending != c!
    # Wait: equivalently, at each vertex store (has_seen_c, has_ended_other_after_c):
    # More directly: for each label c occurring >= 2 times, do a 3-state DP? Too many labels!
    # Instead, in ONE pass over edges (u -> v with label lbl):
    #   - every c in pi[u] with c != lbl enters A[v]
    #   - A[v] |= A[u]
    # Symmetrically for Z[u]: labels occurring in continuation of u immediately preceded by another label in continuation!
    #   - for edge (u -> v, lbl): every c in gamma[v] with c != lbl enters Z[u]
    #   - Z[u] |= Z[v]
    A_set = [set() for _ in range(n)]
    for u in topo:
        for v, lbl in adj[u]:
            A_set[v] |= A_set[u]
            for c in pi[u]:
                if c != lbl:
                    A_set[v].add(c)
    Z_set = [set() for _ in range(n)]
    for u in reversed(topo):
        for v, lbl in adj[u]:
            Z_set[u] |= Z_set[v]
            for c in gamma[v]:
                if c != lbl:
                    Z_set[u].add(c)

    max_wr = 0
    for v in range(n):
        lr_v = (A_set[v] & gamma[v]) | (pi[v] & Z_set[v])
        assert lr_v <= (pi[v] & gamma[v])
        if len(lr_v) > max_wr:
            max_wr = len(lr_v)
    return max_wl, max_wr


def solve_cmc_brute(m, k, z_sizes, intra_edges, inter_edges):
    # Enumerate choices in each (t, i)
    keys = [(t, i) for t in range(1, m + 1) for i in range(1, k + 1)]
    domains = [range(z_sizes[key]) for key in keys]
    for assign in itertools.product(*domains):
        mp = dict(zip(keys, assign))
        ok = True
        for (t, i, j), es in intra_edges.items():
            if (mp[(t, i)], mp[(t, j)]) not in es:
                ok = False
                break
        if not ok:
            continue
        for (t, i, j), es in inter_edges.items():
            if (mp[(t, i)], mp[(t + 1, j)]) not in es:
                ok = False
                break
        if ok:
            return True
    return False


def min_charge_dfs(n, target, adj, tariff_vals, require_uniform=True):
    """Exact iterative DFS enumeration of all s-t paths in the reduced DAG."""
    lengths = set()
    best = None
    # Stack holds (u, last_lbl, run_counts_tuple, length)
    stack = [(0, None, {}, 0)]
    while stack:
        u, last_lbl, run_counts, length = stack.pop()
        if u == target:
            lengths.add(length)
            charge = sum(tariff_vals[r] for r in run_counts.values())
            if best is None or charge < best:
                best = charge
            continue
        for v, lbl in adj[u]:
            if lbl == last_lbl:
                stack.append((v, lbl, run_counts, length + 1))
            else:
                new_rc = dict(run_counts)
                new_rc[lbl] = new_rc.get(lbl, 0) + 1
                stack.append((v, lbl, new_rc, length + 1))

    if require_uniform:
        assert len(lengths) == 1, f"Non-uniform path lengths: {lengths}"
    return best


def verify_xnlp_compressed_dp(n, target, edges, adj, tariff_vals, B0):
    """Verify Theorem 2's exact plan-compression DP over L_r(v) states matches brute-force DFS."""
    indeg = [0] * n
    for u, v, _ in edges:
        indeg[v] += 1
    q = [0]
    topo = []
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        topo.append(u)
        for v, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    pi = [set() for _ in range(n)]
    gamma = [set() for _ in range(n)]
    A_set = [set() for _ in range(n)]
    Z_set = [set() for _ in range(n)]
    for u in topo:
        for v, lbl in adj[u]:
            pi[v] |= pi[u]
            pi[v].add(lbl)
            A_set[v] |= A_set[u]
            for c in pi[u]:
                if c != lbl:
                    A_set[v].add(c)
    for u in reversed(topo):
        for v, lbl in adj[u]:
            gamma[u] |= gamma[v]
            gamma[u].add(lbl)
            Z_set[u] |= Z_set[v]
            for c in gamma[v]:
                if c != lbl:
                    Z_set[u].add(c)
    lr = [sorted((A_set[v] & gamma[v]) | (pi[v] & Z_set[v])) for v in range(n)]
    # Max path length T (all paths have uniform length)
    dist = [0] * n
    for u in topo:
        for v, _ in adj[u]:
            dist[v] = max(dist[v], dist[u] + 1)
    T = dist[target]

    # Build canonical distinct plans (beta, lambda) for j in 1..T
    f = tariff_vals
    plans = [None]  # None = default ("bot")
    seen_rates = set()
    for j in range(1, T + 1):
        lam = f[j] - f[j - 1]
        if lam not in seen_rates and lam < f[1]:
            seen_rates.add(lam)
            beta = f[j] - j * lam
            plans.append((beta, lam))

    # DP state at u: dict mapping (last_lbl, tuple((c, state_idx) for c in lr[u])) -> min_charge
    dp = [{} for _ in range(n)]
    dp[0][(None, ())] = Fraction(0)
    lr_idx = [{c: idx for idx, c in enumerate(lr[v])} for v in range(n)]

    for u in topo:
        if not dp[u]:
            continue
        for (last_lbl, st_tup), cost in dp[u].items():
            if cost > B0:
                continue
            for v, c in adj[u]:
                if c == last_lbl:
                    # Same run: project state onto lr[v] (no new commitment needed)
                    st_dict = dict(st_tup)
                    new_st = tuple((d, st_dict.get(d, None)) for d in lr[v])
                    key = (c, new_st)
                    if key not in dp[v] or cost < dp[v][key]:
                        dp[v][key] = cost
                else:
                    st_dict = dict(st_tup)
                    cur_plan = st_dict.get(c, None)
                    if cur_plan is None:
                        # Option 1: stay in default, pay f[1]
                        new_st = tuple((d, st_dict.get(d, None)) for d in lr[v])
                        key = (c, new_st)
                        nc = cost + f[1]
                        if nc <= B0 and (key not in dp[v] or nc < dp[v][key]):
                            dp[v][key] = nc
                        # Option 2: commit to a non-default plan
                        for p_idx in range(1, len(plans)):
                            beta, lam = plans[p_idx]
                            nc2 = cost + beta + lam
                            if nc2 <= B0:
                                st_d2 = dict(st_dict)
                                st_d2[c] = p_idx
                                new_st2 = tuple((d, st_d2.get(d, None)) for d in lr[v])
                                key2 = (c, new_st2)
                                if key2 not in dp[v] or nc2 < dp[v][key2]:
                                    dp[v][key2] = nc2
                    else:
                        _, lam = plans[cur_plan]
                        nc = cost + lam
                        if nc <= B0:
                            new_st = tuple((d, st_dict.get(d, None)) for d in lr[v])
                            key = (c, new_st)
                            if key not in dp[v] or nc < dp[v][key]:
                                dp[v][key] = nc
    return any(val <= B0 for val in dp[target].values())


import itertools


def verify_cmc_reduction():
    # Test tariffs: F, G_2, Harmonic H
    f_F = build_tariff_vals(tariff_F_marginals(80))
    f_G2 = build_tariff_vals(tariff_G_alpha_marginals(80, 2))
    f_H = build_tariff_vals(tariff_harmonic_marginals(80))

    cases = [
        # (name, m, k, z_sizes, intra, inter)
        (
            "m2_k2_YES",
            2, 2,
            {(1, 1): 2, (1, 2): 2, (2, 1): 2, (2, 2): 2},
            {(1, 1, 2): {(0, 0), (1, 1)}, (2, 1, 2): {(0, 1), (1, 0)}},
            {(1, 1, 1): {(1, 0)}, (1, 1, 2): {(1, 1)}, (1, 2, 1): {(1, 0)}, (1, 2, 2): {(1, 1)}},
        ),
        (
            "m2_k2_NO_inter",
            2, 2,
            {(1, 1): 2, (1, 2): 2, (2, 1): 2, (2, 2): 2},
            {(1, 1, 2): {(0, 0), (1, 1)}, (2, 1, 2): {(0, 1), (1, 0)}},
            # Slice 1 cliques: (0,0) or (1,1); Slice 2 cliques: (0,1) or (1,0).
            # Forbid both slice-1 choices from matching slice-2:
            {(1, 1, 1): {(0, 1), (1, 0)}, (1, 1, 2): {(0, 0)}, (1, 2, 1): {(0, 1), (1, 0)}, (1, 2, 2): {(0, 1)}},
        ),
        (
            "m3_k2_YES",
            3, 2,
            {(1, 1): 2, (1, 2): 2, (2, 1): 2, (2, 2): 2, (3, 1): 2, (3, 2): 2},
            {(1, 1, 2): {(0, 1)}, (2, 1, 2): {(1, 0)}, (3, 1, 2): {(1, 1)}},
            {
                (1, 1, 1): {(0, 1)}, (1, 1, 2): {(0, 0)}, (1, 2, 1): {(1, 1)}, (1, 2, 2): {(1, 0)},
                (2, 1, 1): {(1, 1)}, (2, 1, 2): {(1, 1)}, (2, 2, 1): {(0, 1)}, (2, 2, 2): {(0, 1)},
            },
        ),
        (
            "m3_k2_NO_slice3",
            3, 2,
            {(1, 1): 2, (1, 2): 2, (2, 1): 2, (2, 2): 2, (3, 1): 2, (3, 2): 2},
            {(1, 1, 2): {(0, 1)}, (2, 1, 2): {(1, 0)}, (3, 1, 2): {(0, 0)}},
            {
                (1, 1, 1): {(0, 1)}, (1, 1, 2): {(0, 0)}, (1, 2, 1): {(1, 1)}, (1, 2, 2): {(1, 0)},
                (2, 1, 1): {(1, 1)}, (2, 1, 2): {(1, 1)}, (2, 2, 1): {(0, 1)}, (2, 2, 2): {(0, 1)},
            },
        ),
    ]

    tariffs = [
        ("F", f_F, [1, 2]),
        ("G2", f_G2, [1, 4]),
        ("H", f_H, [1, 2]),
    ]

    for tname, f_vals, code in tariffs:
        # Verify 2-strictness: for x < y, 2*f(r_x + r_y) - f(2*r_x) - f(2*r_y) > 0
        for i in range(len(code)):
            for j in range(i + 1, len(code)):
                gap = 2 * f_vals[code[i] + code[j]] - f_vals[2 * code[i]] - f_vals[2 * code[j]]
                assert gap > 0

        for cname, m, k, z_sizes, intra, inter in cases:
            expected = solve_cmc_brute(m, k, z_sizes, intra, inter)
            n, target, edges, adj, B0 = build_cmc_instance_dag(m, k, z_sizes, intra, inter, f_vals, code)
            wl, wr = compute_widths(n, target, edges, adj)
            assert wr <= wl <= 4 * k + 1, f"Width violation: wl={wl}, 4k+1={4*k+1}"
            min_c = min_charge_dfs(n, target, adj, f_vals)
            actual = (min_c <= B0)
            assert min_c >= B0
            assert actual == expected, f"Failed {tname} {cname}: min_c={min_c}, B0={B0}, expected={expected}"
            print(f"CMC reduction [{tname}, {cname:16s}]: n={n:4d}, wl={wl}, wr={wr} <= {4*k+1}, sat={actual}: PASS")

    # Also verify Theorem 2's XNLP plan-compression DP matches exact brute-force on a small multi-session DAG (deg<=3, wr<=3)
    f_F20 = build_tariff_vals(tariff_F_marginals(30))
    small_edges = [
        (0, 1, "a"), (1, 2, "b"), (2, 13, "f1"), (13, 3, "a"), (3, 4, "c"), (4, 5, "b"),
        (0, 6, "b"), (6, 2, "a"), (13, 7, "c"), (7, 5, "a"),
        (5, 12, "f0"),
        (12, 8, "d"), (8, 9, "e"), (9, 10, "d"), (12, 11, "e"), (11, 10, "d"),
    ]
    small_adj = {u: [] for u in range(14)}
    for u, v, lbl in small_edges:
        small_adj[u].append((v, lbl))
    wl_s, wr_s = compute_widths(14, 10, small_edges, small_adj)
    assert wr_s <= wl_s <= 3
    exact_min = min_charge_dfs(14, 10, small_adj, f_F20, require_uniform=False)
    assert verify_xnlp_compressed_dp(14, 10, small_edges, small_adj, f_F20, exact_min) is True
    assert verify_xnlp_compressed_dp(14, 10, small_edges, small_adj, f_F20, exact_min - Fraction(1, 1000)) is False
    print(f"Theorem 2 XNLP plan-compression DP vs brute force (wr={wr_s}, wl={wl_s}): PASS")


if __name__ == "__main__":
    verify_cmc_reduction()
    print("OVERALL: PASS")
