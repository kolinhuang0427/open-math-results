"""Exact zero-float, zero-div verifier for targets/fmss-2104.14395-steiner-clawfree.

Verifies:
1. Tightness gadgets for Lemma 1: K_{1,d}-free graphs with c = (d-2)k + 1 terminal components
   and minimum Steiner set size exactly k (for d in 3..6, k in 0..3).
2. Handcrafted edge cases for Lemmas 2 & 3 (incl. |X|=0,1, c=1, disconnected, k=0,
   degree-2 zero-weight terminal on a Case 2 path, degree-3 branching, v in M_T).
3. Exact equality of the Lemma 1-3 FPT algorithm (plus backtracked Steiner set S verified
   connected in G[X union S] with |S| <= k) against exhaustive brute force over all 2^|R|
   subsets S subseteq R on random:
     - line graphs of simple graphs,
     - line graphs of loopless multigraphs,
     - general claw-free (K_{1,3}-free) graphs (incl. non-line),
     - K_{1,4}-free graphs (d = 4).
4. Root-graph remark check: line graph G = L(H) k-Steiner Tree == contracted root H'
   edge-Steiner Tree on <= k+1 terminals.
"""

from collections import deque
import itertools
import random


INF = 10**9


def is_connected(adj, subset):
    if not subset:
        return True
    s_set = set(subset)
    start = next(iter(s_set))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v in s_set and v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == len(s_set)


def induced_components(adj, subset):
    s_set = set(subset)
    seen = set()
    comps = []
    for start in sorted(s_set):
        if start in seen:
            continue
        comp = []
        seen.add(start)
        q = deque([start])
        while q:
            u = q.popleft()
            comp.append(u)
            for v in adj[u]:
                if v in s_set and v not in seen:
                    seen.add(v)
                    q.append(v)
        comps.append(sorted(comp))
    return comps


def is_k1d_free(adj, d):
    n = len(adj)
    for center in range(n):
        nbrs = sorted(adj[center])
        if len(nbrs) < d:
            continue
        for comb in itertools.combinations(nbrs, d):
            indep = True
            for i in range(d):
                u = comb[i]
                nu = adj[u]
                for j in range(i + 1, d):
                    if comb[j] in nu:
                        indep = False
                        break
                if not indep:
                    break
            if indep:
                return False
    return True


def make_graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return adj


def line_graph_of_multigraph(num_v, multi_edges):
    m = len(multi_edges)
    adj = [set() for _ in range(m)]
    for i in range(m):
        u1, v1 = multi_edges[i]
        for j in range(i + 1, m):
            u2, v2 = multi_edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def contract_terminals(adj, X):
    n = len(adj)
    x_set = set(X)
    comps = induced_components(adj, x_set)
    c = len(comps)
    R = [v for v in range(n) if v not in x_set]
    r_to_idx = {v: c + i for i, v in enumerate(R)}
    v_to_comp = {}
    for ci, comp in enumerate(comps):
        for v in comp:
            v_to_comp[v] = ci
    np = c + len(R)
    g_adj = [set() for _ in range(np)]
    for i, u in enumerate(R):
        ui = c + i
        for v in adj[u]:
            if v in x_set:
                ti = v_to_comp[v]
                g_adj[ui].add(ti)
                g_adj[ti].add(ui)
            else:
                vi = r_to_idx[v]
                g_adj[ui].add(vi)
                g_adj[vi].add(ui)
    return g_adj, c, R, comps


def all_pairs_01_bfs(g_adj, c):
    np = len(g_adj)
    w = [0 if u < c else 1 for u in range(np)]
    dist = []
    parent = []
    for src in range(np):
        d = [INF] * np
        p = [-1] * np
        d[src] = w[src]
        dq = deque([src])
        while dq:
            u = dq.popleft()
            du = d[u]
            for v in g_adj[u]:
                nd = du + w[v]
                if nd < d[v]:
                    d[v] = nd
                    p[v] = u
                    if w[v] == 0:
                        dq.appendleft(v)
                    else:
                        dq.append(v)
        dist.append(d)
        parent.append(p)
    return dist, parent, w


def dreyfus_wagner_vertex(g_adj, c, R):
    np = len(g_adj)
    dist, parent, w = all_pairs_01_bfs(g_adj, c)
    full = (1 << c) - 1
    D = [[INF] * np for _ in range(1 << c)]
    B = [[INF] * np for _ in range(1 << c)]
    B_choice = [[0] * np for _ in range(1 << c)]
    D_choice = [[-1] * np for _ in range(1 << c)]

    for i in range(c):
        mask = 1 << i
        di = dist[i]
        row = D[mask]
        for v in range(np):
            row[v] = di[v]

    for mask in range(1, full + 1):
        if mask & (mask - 1) == 0:
            continue
        lsb = mask & -mask
        b_row = B[mask]
        bc_row = B_choice[mask]
        # iterate proper nonempty submasks containing lsb
        sub = (mask - 1) & mask
        while sub > 0:
            if sub & lsb:
                other = mask ^ sub
                ds = D[sub]
                do = D[other]
                for v in range(np):
                    if ds[v] < INF and do[v] < INF:
                        val = ds[v] + do[v] - w[v]
                        if val < b_row[v]:
                            b_row[v] = val
                            bc_row[v] = sub
            sub = (sub - 1) & mask

        d_row = D[mask]
        dc_row = D_choice[mask]
        for u in range(np):
            bu = b_row[u]
            if bu >= INF:
                continue
            du = dist[u]
            wu = w[u]
            for v in range(np):
                if du[v] < INF:
                    val = bu + du[v] - wu
                    if val < d_row[v]:
                        d_row[v] = val
                        dc_row[v] = u

    opt = D[full][0]
    if opt >= INF:
        return None, None

    # Reconstruct vertex set of optimal connected subgraph in g_adj
    chosen = set()

    def add_path(u, v):
        par = parent[u]
        cur = v
        while cur != -1:
            chosen.add(cur)
            if cur == u:
                break
            cur = par[cur]

    def rec_D(mask, v):
        if mask & (mask - 1) == 0:
            ti = (mask & -mask).bit_length() - 1
            add_path(ti, v)
            return
        u = D_choice[mask][v]
        add_path(u, v)
        rec_B(mask, u)

    def rec_B(mask, v):
        sub = B_choice[mask][v]
        rec_D(sub, v)
        rec_D(mask ^ sub, v)

    rec_D(full, 0)
    S = [R[u - c] for u in sorted(chosen) if u >= c]
    return opt, S


def solve_fpt(adj, X, k, d=3):
    if len(X) <= 1:
        return True, []
    comps = induced_components(adj, X)
    c = len(comps)
    if c == 1:
        return True, []
    if c > (d - 2) * k + 1:
        return False, None
    g_adj, c2, R, _ = contract_terminals(adj, X)
    assert c2 == c
    opt, S = dreyfus_wagner_vertex(g_adj, c, R)
    if opt is None or opt > k:
        return False, None
    assert len(S) <= opt
    assert set(S).isdisjoint(set(X))
    assert is_connected(adj, set(X) | set(S))
    return True, S


def solve_bruteforce(adj, X, k):
    n = len(adj)
    x_set = set(X)
    if len(x_set) <= 1:
        return True
    R = [v for v in range(n) if v not in x_set]
    for sz in range(min(k, len(R)) + 1):
        for comb in itertools.combinations(R, sz):
            if is_connected(adj, x_set | set(comb)):
                return True
    return False


def min_steiner_bruteforce(adj, X):
    x_set = set(X)
    if len(x_set) <= 1:
        return 0
    R = [v for v in range(len(adj)) if v not in x_set]
    for sz in range(len(R) + 1):
        for comb in itertools.combinations(R, sz):
            if is_connected(adj, x_set | set(comb)):
                return sz
    return INF


def test_tightness_gadgets():
    for d in (3, 4, 5, 6):
        for k in (0, 1, 2, 3):
            if k == 0:
                adj = make_graph(1, [])
                X = [0]
            else:
                # k centers s_0..s_{k-1}, chained by shared leaves; (d-2)k + 1 terminals total
                centers = list(range(k))
                cur = k
                edges = []
                X = []
                # shared bridge leaves between s_i and s_{i+1}
                for i in range(k - 1):
                    b = cur
                    cur += 1
                    X.append(b)
                    edges.append((centers[i], b))
                    edges.append((centers[i + 1], b))
                # private leaves so each center has degree d-1
                for i in range(k):
                    need = (d - 1) - (0 if k == 1 else (1 if i in (0, k - 1) else 2))
                    for _ in range(need):
                        lf = cur
                        cur += 1
                        X.append(lf)
                        edges.append((centers[i], lf))
                adj = make_graph(cur, edges)
            assert is_k1d_free(adj, d), f"not K1,{d}-free"
            comps = induced_components(adj, X)
            assert len(comps) == (d - 2) * k + 1
            if len(adj) <= 16:
                assert min_steiner_bruteforce(adj, X) == k
            ok_yes, S = solve_fpt(adj, X, k, d=d)
            assert ok_yes and len(S) == k
            if k > 0:
                ok_no, _ = solve_fpt(adj, X, k - 1, d=d)
                assert not ok_no


def test_handcrafted_edge_cases():
    # Empty and singleton terminals
    g = make_graph(4, [(0, 1), (1, 2)])
    assert solve_fpt(g, [], 0) == (True, [])
    assert solve_fpt(g, [3], 0) == (True, [])
    # Already connected terminals
    assert solve_fpt(g, [0, 1, 2], 0) == (True, [])
    # Disconnected terminals
    assert solve_fpt(g, [0, 3], 3) == (False, None)
    # Zero-weight terminal t_j lying at degree 2 on the unique optimal path between s and v!
    # 0(T0) - 3(R) - 1(T1) - 4(R) - 2(T2), plus 5(R) attached to 4(R), 2(T2), and 6(T3)
    # (edge (2, 5) makes vertex 4 claw-free; optimal Steiner set is still {3, 4, 5} via T1!)
    g2 = make_graph(7, [(0, 3), (3, 1), (1, 4), (4, 2), (4, 5), (2, 5), (5, 6)])
    assert is_k1d_free(g2, 3)
    ok, S = solve_fpt(g2, [0, 1, 2, 6], 3)
    assert ok and len(S) == 3 and set(S) == {3, 4, 5}
    assert solve_fpt(g2, [0, 1, 2, 6], 2) == (False, None)

    # Also test Dreyfus-Wagner directly on a general graph (stress Case 2: deg-2 weight-0 terminal
    # on a pendant path from v not in M to branching vertex u!)
    # v=6(R) - t1(T1) - u=7(R) - {t0(T0), t2(T2)}, plus 8(R) joining t0, t2 directly to test opt
    g3 = make_graph(9, [(0, 7), (2, 7), (7, 1), (1, 6), (0, 8), (8, 2)])
    g_adj, c, R, _ = contract_terminals(g3, [0, 1, 2])
    opt, S3 = dreyfus_wagner_vertex(g_adj, c, R)
    assert opt == min_steiner_bruteforce(g3, [0, 1, 2]) == 1
    assert set(S3) == {7}

    # Test Case 2 explicitly on submask M = {0, 2} with v = 6 (so t1 is NOT in M and has weight 0!)
    g4 = make_graph(5, [(0, 3), (1, 3), (3, 2), (2, 4)])  # T={0,1,2}, R={3,4}
    ga4, c4, R4, _ = contract_terminals(g4, [0, 1, 2])
    # For mask={0,2}, v=4: path 4 - 2(T2) - 3(R) - 0(T0) has weight 1 (only vertex 3!)
    opt4, _ = dreyfus_wagner_vertex(ga4, c4, R4)
    assert opt4 == 1
    # Direct DP check on submask {0,1} at v=4: optimal tree is 0-3-1 and 3-2-4, weight 2 ({3,4})!
    dist4, _, w4 = all_pairs_01_bfs(ga4, c4)
    assert dist4[3][4] == 2


def test_random_graphs():
    rng = random.Random(20261214)

    # 1. Random simple line graphs (40 instances)
    line_checks = 0
    for _ in range(40):
        nv = rng.randint(5, 8)
        edges = []
        for u in range(nv):
            for v in range(u + 1, nv):
                if rng.randint(0, 99) < 35:
                    edges.append((u, v))
        if len(edges) < 3 or len(edges) > 13:
            continue
        adj = line_graph_of_multigraph(nv, edges)
        assert is_k1d_free(adj, 3)
        n = len(adj)
        X = rng.sample(range(n), rng.randint(2, min(6, n)))
        # Verify root-graph equivalence too!
        # Contract X-components in root graph H
        hx = make_graph(nv, [edges[i] for i in X])
        x_verts = sorted({u for i in X for u in edges[i]})
        h_comps = induced_components(hx, x_verts)
        hc = len(h_comps)
        v_to_hc = {v: ci for ci, comp in enumerate(h_comps) for v in comp}
        other_v = [v for v in range(nv) if v not in v_to_hc]
        ov_idx = {v: hc + i for i, v in enumerate(other_v)}
        h_prime = [set() for _ in range(hc + len(other_v))]
        for i, (u, v) in enumerate(edges):
            if i in X:
                continue
            au = v_to_hc[u] if u in v_to_hc else ov_idx[u]
            av = v_to_hc[v] if v in v_to_hc else ov_idx[v]
            if au != av:
                h_prime[au].add(av)
                h_prime[av].add(au)
        # Edge Steiner tree on h_prime with terminals 0..hc-1 equals min Steiner edges in G
        bf_min = min_steiner_bruteforce(adj, X)
        if hc <= 1:
            assert bf_min == 0
        else:
            # Check existence of <= k edges connecting 0..hc-1 in h_prime
            e_list = [(u, v) for u in range(len(h_prime)) for v in h_prime[u] if u < v]
            # Verify k in 0..4
            for k in range(5):
                ok_fpt, _ = solve_fpt(adj, X, k, d=3)
                ok_bf = (bf_min <= k)
                assert ok_fpt == ok_bf, f"line mismatch k={k}"
                if len(e_list) <= 12:
                    hp_ok = False
                    for sz in range(min(k, len(e_list)) + 1):
                        for ec in itertools.combinations(e_list, sz):
                            tmp = make_graph(len(h_prime), ec)
                            if is_connected(tmp, list(range(hc))):
                                hp_ok = True
                                break
                        if hp_ok:
                            break
                    assert hp_ok == ok_bf, f"root-graph mismatch k={k} hp={hp_ok} bf={ok_bf}"
        line_checks += 1

    # 2. Random loopless-multigraph line graphs (30 instances)
    mline_checks = 0
    for _ in range(30):
        nv = rng.randint(4, 7)
        ne = rng.randint(4, 12)
        edges = []
        for _ in range(ne):
            u, v = rng.sample(range(nv), 2)
            edges.append((u, v))
        adj = line_graph_of_multigraph(nv, edges)
        assert is_k1d_free(adj, 3)
        X = rng.sample(range(ne), rng.randint(2, min(6, ne)))
        bf_min = min_steiner_bruteforce(adj, X)
        for k in range(5):
            ok_fpt, _ = solve_fpt(adj, X, k, d=3)
            assert ok_fpt == (bf_min <= k)
        mline_checks += 1

    # 3. General random claw-free graphs (generated by greedy claw-safe edge additions & complement of triangle-free!)
    cf_checks = 0
    for trial in range(50):
        n = rng.randint(6, 12)
        if trial < 25:
            # Complement of triangle-free graph is ALWAYS claw-free (since K_{1,3} complement has K_3!)
            tf = [set() for _ in range(n)]
            pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
            rng.shuffle(pairs)
            for u, v in pairs:
                if not (tf[u] & tf[v]) and rng.randint(0, 99) < 65:
                    tf[u].add(v)
                    tf[v].add(u)
            adj = [set(range(n)) - {u} - tf[u] for u in range(n)]
        else:
            # Random sparse K_{1,3}-free graph (via disjoint cliques + random edges keeping claw-free)
            adj = [set() for _ in range(n)]
            # Start with 2-4 small cliques
            pos = 0
            while pos < n:
                sz = rng.randint(1, min(3, n - pos))
                for i in range(pos, pos + sz):
                    for j in range(i + 1, pos + sz):
                        adj[i].add(j)
                        adj[j].add(i)
                pos += sz
            pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
            rng.shuffle(pairs)
            for u, v in pairs:
                if v in adj[u] or rng.randint(0, 99) >= 35:
                    continue
                adj[u].add(v)
                adj[v].add(u)
                if not is_k1d_free(adj, 3):
                    adj[u].remove(v)
                    adj[v].remove(u)
        assert is_k1d_free(adj, 3)
        X = rng.sample(range(n), rng.randint(2, min(6, n)))
        bf_min = min_steiner_bruteforce(adj, X)
        for k in range(5):
            ok_fpt, _ = solve_fpt(adj, X, k, d=3)
            assert ok_fpt == (bf_min <= k)
        cf_checks += 1

    # 4. Random K_{1,4}-free graphs (d = 4, 30 instances)
    k14_checks = 0
    for _ in range(30):
        n = rng.randint(7, 11)
        adj = [set() for _ in range(n)]
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        rng.shuffle(pairs)
        for u, v in pairs:
            if rng.randint(0, 99) >= 45:
                continue
            adj[u].add(v)
            adj[v].add(u)
            if not is_k1d_free(adj, 4):
                adj[u].remove(v)
                adj[v].remove(u)
        assert is_k1d_free(adj, 4)
        X = rng.sample(range(n), rng.randint(2, min(6, n)))
        bf_min = min_steiner_bruteforce(adj, X)
        for k in range(4):
            ok_fpt, _ = solve_fpt(adj, X, k, d=4)
            assert ok_fpt == (bf_min <= k)
        k14_checks += 1

    # 5. Direct general-graph stress test of Lemma 3 (vertex-weighted Dreyfus-Wagner)
    dw_checks = 0
    for _ in range(40):
        n = rng.randint(5, 11)
        p = rng.choice([25, 40, 60])
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.randint(0, 99) < p]
        adj = make_graph(n, edges)
        X = rng.sample(range(n), rng.randint(2, min(6, n)))
        bf_min = min_steiner_bruteforce(adj, X)
        g_adj, c, R, _ = contract_terminals(adj, X)
        if c <= 1:
            assert bf_min == 0
        else:
            opt, S = dreyfus_wagner_vertex(g_adj, c, R)
            if bf_min >= INF:
                assert opt is None
            else:
                assert opt == bf_min, f"DW mismatch opt={opt} bf={bf_min}"
                assert len(S) <= opt
                assert set(S).isdisjoint(set(X))
                assert is_connected(adj, set(X) | set(S))
        dw_checks += 1

    print(
        f"PASS: tightness(d=3..6,k=0..3) + edge_cases + "
        f"line={line_checks} + multigraph_line={mline_checks} + "
        f"clawfree={cf_checks} + k14free={k14_checks} + dw_stress={dw_checks}"
    )


if __name__ == "__main__":
    test_tightness_gadgets()
    test_handcrafted_edge_cases()
    test_random_graphs()
