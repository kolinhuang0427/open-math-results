"""Independent exact-arithmetic verifier for targets/fmss-2104.14395-steiner-clawfree.

Written solely from the primary source (arXiv:2104.14395v1) and PROOF.md,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/fmss-2104.14395-steiner-clawfree/notes/check_c_chk_2.py
"""

from collections import deque
import itertools
import math
import random
import sys


INF = 10**18


def make_graph(n, edges):
    """Build adjacency-set representation of a finite simple undirected graph."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u == v:
            continue
        adj[u].add(v)
        adj[v].add(u)
    return adj


def induced_components(adj, verts):
    """Return connected components of G[verts] as lists of vertices."""
    vset = set(verts)
    seen = set()
    comps = []
    for start in sorted(vset):
        if start in seen:
            continue
        comp = []
        q = deque([start])
        seen.add(start)
        while q:
            u = q.popleft()
            comp.append(u)
            for w in adj[u]:
                if w in vset and w not in seen:
                    seen.add(w)
                    q.append(w)
        comps.append(comp)
    return comps


def is_induced_connected(adj, verts):
    """Return True iff G[verts] is connected (empty set is vacuously connected)."""
    if len(verts) <= 1:
        return True
    return len(induced_components(adj, verts)) == 1


def has_induced_star(adj, d):
    """Return True iff G contains an induced K_{1,d}."""
    n = len(adj)
    for center in range(n):
        nbrs = sorted(adj[center])
        if len(nbrs) < d:
            continue
        for comb in itertools.combinations(nbrs, d):
            indep = True
            for i in range(d):
                ui = comb[i]
                ai = adj[ui]
                for j in range(i + 1, d):
                    if comb[j] in ai:
                        indep = False
                        break
                if not indep:
                    break
            if indep:
                return True
    return False


def is_k1d_free(adj, d):
    return not has_induced_star(adj, d)


def brute_force_min_steiner(adj, X):
    """Exact minimum |S| with S subset V \\ X and G[X U S] connected, or INF."""
    n = len(adj)
    xset = set(X)
    if len(xset) <= 1 or is_induced_connected(adj, xset):
        return 0, []
    R = [v for v in range(n) if v not in xset]
    for size in range(1, len(R) + 1):
        for comb in itertools.combinations(R, size):
            if is_induced_connected(adj, xset | set(comb)):
                return size, list(comb)
    return INF, None


def brute_force_opt_table(adj_p, c):
    """Exact brute-force OPT(M, v) for contracted graph with T = 0..c-1, R = c..n'-1."""
    n_p = len(adj_p)
    R = list(range(c, n_p))
    # w(t) = 0 for t < c, w(r) = 1 for r >= c
    opt = {}
    for mask in range(1, 1 << c):
        mt = [i for i in range(c) if (mask >> i) & 1]
        for v in range(n_p):
            req = set(mt)
            req.add(v)
            if is_induced_connected(adj_p, req):
                opt[(mask, v)] = 1 if v >= c else 0
                continue
            # A connected subgraph containing req has weight = |V(H) intersect R|
            # Minimize over subsets of R_free = R \ req; note unused terminals of T \ req
            # cost 0 so include ALL of T \ req freely (never hurts connectivity or weight!).
            free_t = [i for i in range(c) if i not in req]
            # Wait: be careful! Including a terminal t in T \ req only helps connectivity
            # if it bridges two vertices; including all free_t is valid because w(t) = 0.
            # Wait: could adding a vertex of free_t disconnect req? No, adding vertices preserves
            # paths! And w(free_t) = 0. So min |S| over subsets of (R \ req) U free_t equals
            # min |S intersect R| over subsets of R \ req allowing all free_t!
            base_w = 1 if v >= c else 0
            r_free = [r for r in R if r not in req]
            base_set = req | set(free_t)
            # Check if req can be connected using only free_t (actually subset of base_set)
            # Check component of base_set containing req:
            # Simpler: BFS inside base_set to see if all of req is in one component.
            def all_req_connected(allowed):
                start = mt[0]
                seen = {start}
                q = deque([start])
                while q:
                    u = q.popleft()
                    for nb in adj_p[u]:
                        if nb in allowed and nb not in seen:
                            seen.add(nb)
                            q.append(nb)
                return req.issubset(seen)

            if all_req_connected(base_set):
                opt[(mask, v)] = base_w
                continue
            best = INF
            for sz in range(1, len(r_free) + 1):
                found = False
                for comb in itertools.combinations(r_free, sz):
                    if all_req_connected(base_set | set(comb)):
                        best = base_w + sz
                        found = True
                        break
                if found:
                    break
            opt[(mask, v)] = best
    return opt


def brute_force_dist_v(adj_p, c):
    """Exact minimum vertex-weighted path weight dist_V(u, v) by simple path check via subsets."""
    n_p = len(adj_p)
    w = [0 if u < c else 1 for u in range(n_p)]
    dist = [[INF] * n_p for _ in range(n_p)]
    for u in range(n_p):
        dist[u][u] = w[u]
        for v in range(u + 1, n_p):
            # Equivalent to min weight connected subgraph containing {u, v}:
            # use Dijkstra/exact BFS over states (actually simple Bellman-Ford over vertices)
            # Better: enumerate with explicit min-heap or DFS over shortest simple paths.
            # Let's use Bellman-Ford (independent of 0-1 deque BFS!).
            d_arr = [INF] * n_p
            d_arr[u] = w[u]
            for _ in range(n_p - 1):
                changed = False
                for x in range(n_p):
                    dx = d_arr[x]
                    if dx >= INF:
                        continue
                    for y in adj_p[x]:
                        nd = dx + w[y]
                        if nd < d_arr[y]:
                            d_arr[y] = nd
                            changed = True
                if not changed:
                    break
            dist[u][v] = d_arr[v]
            dist[v][u] = d_arr[v]
    return dist


def contract_components(adj, X):
    """Lemma 2 contraction of connected components of G[X]."""
    n = len(adj)
    xset = set(X)
    comps = induced_components(adj, xset)
    c = len(comps)
    R = [v for v in range(n) if v not in xset]
    r_idx = {v: c + i for i, v in enumerate(R)}
    n_p = c + len(R)
    adj_p = [set() for _ in range(n_p)]
    for u in R:
        iu = r_idx[u]
        for v in adj[u]:
            if v in r_idx:
                iv = r_idx[v]
                adj_p[iu].add(iv)
                adj_p[iv].add(iu)
    for ci, comp in enumerate(comps):
        for x in comp:
            for v in adj[x]:
                if v in r_idx:
                    iv = r_idx[v]
                    adj_p[ci].add(iv)
                    adj_p[iv].add(ci)
    return adj_p, c, R, comps


def zero_one_bfs_dist_and_parents(adj_p, c):
    """Compute dist_V(u, v) and parent pointers via 0-1 BFS from every u."""
    n_p = len(adj_p)
    w = [0 if u < c else 1 for u in range(n_p)]
    all_dist = []
    all_par = []
    for s in range(n_p):
        dist = [INF] * n_p
        par = [-1] * n_p
        dist[s] = w[s]
        dq = deque([s])
        while dq:
            u = dq.popleft()
            du = dist[u]
            for v in adj_p[u]:
                nd = du + w[v]
                if nd < dist[v]:
                    dist[v] = nd
                    par[v] = u
                    if w[v] == 0:
                        dq.appendleft(v)
                    else:
                        dq.append(v)
        all_dist.append(dist)
        all_par.append(par)
    return all_dist, all_par


def dw_vertex_weighted(adj_p, c):
    """Lemma 3 vertex-weighted Dreyfus-Wagner DP with backtracking."""
    n_p = len(adj_p)
    w = [0 if u < c else 1 for u in range(n_p)]
    dist, par = zero_one_bfs_dist_and_parents(adj_p, c)

    full = (1 << c) - 1
    D = [[INF] * n_p for _ in range(1 << c)]
    B = [[INF] * n_p for _ in range(1 << c)]
    split_B = [[-1] * n_p for _ in range(1 << c)]
    pred_D = [[-1] * n_p for _ in range(1 << c)]

    for i in range(c):
        mask = 1 << i
        row = D[mask]
        di = dist[i]
        for v in range(n_p):
            row[v] = di[v]

    # Group masks by popcount
    by_size = [[] for _ in range(c + 1)]
    for mask in range(1, 1 << c):
        by_size[mask.bit_count()].append(mask)

    for sz in range(2, c + 1):
        for mask in by_size[sz]:
            lsb = mask & -mask
            b_row = B[mask]
            sb_row = split_B[mask]
            # Enumerate proper nonempty submasks containing lsb
            sub = (mask - 1) & mask
            while sub > 0:
                if sub & lsb:
                    comp = mask ^ sub
                    ds = D[sub]
                    dc = D[comp]
                    for v in range(n_p):
                        if ds[v] < INF and dc[v] < INF:
                            val = ds[v] + dc[v] - w[v]
                            if val < b_row[v]:
                                b_row[v] = val
                                sb_row[v] = sub
                sub = (sub - 1) & mask
            d_row = D[mask]
            pd_row = pred_D[mask]
            for v in range(n_p):
                best = INF
                best_u = -1
                for u in range(n_p):
                    bu = b_row[u]
                    duv = dist[u][v]
                    if bu < INF and duv < INF:
                        val = bu + duv - w[u]
                        if val < best:
                            best = val
                            best_u = u
                d_row[v] = best
                pd_row[v] = best_u

    # Backtrack optimal Steiner vertex set in R (indices >= c)
    def reconstruct_path(u, v, acc):
        cur = v
        while cur != -1:
            if cur >= c:
                acc.add(cur)
            if cur == u:
                break
            cur = par[u][cur]

    def reconstruct_D(mask, v, acc):
        if D[mask][v] >= INF:
            return
        if mask.bit_count() == 1:
            i = (mask & -mask).bit_length() - 1
            reconstruct_path(i, v, acc)
            return
        u = pred_D[mask][v]
        assert u != -1
        reconstruct_path(u, v, acc)
        sub = split_B[mask][u]
        assert sub != -1
        reconstruct_D(sub, u, acc)
        reconstruct_D(mask ^ sub, u, acc)

    opt_val = D[full][0]
    chosen_r = None
    if opt_val < INF:
        acc = set()
        reconstruct_D(full, 0, acc)
        chosen_r = sorted(acc)
        assert len(chosen_r) == opt_val, (
            f"Backtracked |S|={len(chosen_r)} != D[full,0]={opt_val}"
        )
    return opt_val, chosen_r, D, B, dist


def solve_k_steiner_k1d(adj, X, k, d):
    """Full algorithm from Proof of Theorems 1 and 2."""
    if len(X) <= 1:
        return True, []
    comps = induced_components(adj, X)
    c = len(comps)
    if c == 1:
        return True, []
    if c > (d - 2) * k + 1:
        return False, None
    adj_p, c, R, _ = contract_components(adj, X)
    opt_val, chosen_r, _, _, _ = dw_vertex_weighted(adj_p, c)
    if opt_val <= k:
        S = [R[idx - c] for idx in chosen_r]
        return True, S
    return False, None


def line_graph_of_multigraph(num_verts, edges):
    """Return L(H) where edges is a list of (u, v) loopless multigraph edges."""
    m = len(edges)
    adj = [set() for _ in range(m)]
    for i in range(m):
        u1, v1 = edges[i]
        assert u1 != v1
        for j in range(i + 1, m):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def random_k1d_free(rng, n, d, p_num, p_den):
    """Generate a random K_{1,d}-free graph by starting empty/random and repairing claws."""
    adj = [set() for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if rng.randrange(p_den) < p_num:
                adj[u].add(v)
                adj[v].add(u)
    # Repair any induced K_{1,d} by adding a random edge between two leaves
    for _ in range(n * n * 4):
        found = None
        order = list(range(n))
        rng.shuffle(order)
        for center in order:
            nbrs = list(adj[center])
            if len(nbrs) < d:
                continue
            rng.shuffle(nbrs)
            for comb in itertools.combinations(nbrs, d):
                indep = True
                for i in range(d):
                    ai = adj[comb[i]]
                    for j in range(i + 1, d):
                        if comb[j] in ai:
                            indep = False
                            break
                    if not indep:
                        break
                if indep:
                    found = comb
                    break
            if found is not None:
                break
        if found is None:
            return adj
        a, b = rng.sample(list(found), 2)
        adj[a].add(b)
        adj[b].add(a)
    assert is_k1d_free(adj, d)
    return adj


def random_complement_triangle_free(rng, n, p_num, p_den):
    """Generate complement of a triangle-free graph (guaranteed claw-free, often non-line)."""
    adj_tf = [set() for _ in range(n)]
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    rng.shuffle(pairs)
    for u, v in pairs:
        if rng.randrange(p_den) < p_num:
            if not (adj_tf[u] & adj_tf[v]):
                adj_tf[u].add(v)
                adj_tf[v].add(u)
    # Complement
    adj = [set() for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if v not in adj_tf[u]:
                adj[u].add(v)
                adj[v].add(u)
    assert is_k1d_free(adj, 3)
    return adj


def tightness_gadget(d, k):
    """Lemma 1 tightness construction for d >= 3, k >= 0."""
    if k == 0:
        return make_graph(1, []), [0], []
    # k disjoint copies of K_{1, d-1} with centers s_0..s_{k-1}
    # For i = 0..k-2, identify one leaf of copy i with a distinct leaf of copy i+1.
    next_id = 0
    centers = []
    for _ in range(k):
        centers.append(next_id)
        next_id += 1
    shared = []
    for _ in range(k - 1):
        shared.append(next_id)
        next_id += 1
    edges = []
    X = list(shared)
    for i in range(k):
        deg_used = 0
        if i > 0:
            edges.append((centers[i], shared[i - 1]))
            deg_used += 1
        if i < k - 1:
            edges.append((centers[i], shared[i]))
            deg_used += 1
        while deg_used < d - 1:
            leaf = next_id
            next_id += 1
            edges.append((centers[i], leaf))
            X.append(leaf)
            deg_used += 1
    return make_graph(next_id, edges), sorted(X), centers


def test_tightness_and_sharpness():
    count = 0
    for d in (3, 4, 5, 6, 7):
        for k in (0, 1, 2, 3, 4):
            adj, X, S = tightness_gadget(d, k)
            assert is_k1d_free(adj, d), f"Gadget not K_{{1,{d}}}-free for d={d}, k={k}"
            comps = induced_components(adj, X)
            c = len(comps)
            assert c == (d - 2) * k + 1, f"c={c} != {(d-2)*k+1} for d={d}, k={k}"
            assert is_induced_connected(adj, set(X) | set(S))
            assert len(S) == k
            if len(adj) <= 13:
                bf_opt, _ = brute_force_min_steiner(adj, X)
                assert bf_opt == k, f"bf_opt={bf_opt} != {k} for d={d}, k={k}"
                if k >= 1:
                    ok_minus, _ = solve_k_steiner_k1d(adj, X, k - 1, d)
                    assert not ok_minus
            if c <= 10:
                ok, sol = solve_k_steiner_k1d(adj, X, k, d)
                assert ok and len(sol) == k
                assert set(sol).isdisjoint(X)
                assert is_induced_connected(adj, set(X) | set(sol))
                if k >= 1:
                    ok_minus, _ = solve_k_steiner_k1d(adj, X, k - 1, d)
                    assert not ok_minus
            count += 1
    # Verify sharpness of K_{1,d}-freeness hypothesis: K_{1,d} itself violates the bound
    for d in (3, 4, 5, 6):
        edges = [(0, i) for i in range(1, d + 1)]
        adj = make_graph(d + 1, edges)
        assert not is_k1d_free(adj, d)
        X = list(range(1, d + 1))
        c = len(induced_components(adj, X))
        assert c == d > (d - 2) * 1 + 1
        bf_opt, _ = brute_force_min_steiner(adj, X)
        assert bf_opt == 1
        count += 1
    return count


def test_exhaustive_small_graphs():
    """Exhaustively check Lemma 1 over ALL simple labeled graphs on n = 1..5."""
    pairs = [(u, v) for u in range(5) for v in range(u + 1, 5)]
    checked_instances = 0
    for n in range(1, 6):
        npairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        for gmask in range(1 << len(npairs)):
            edges = [npairs[i] for i in range(len(npairs)) if (gmask >> i) & 1]
            adj = make_graph(n, edges)
            # Determine minimal d >= 3 for which G is K_{1,d}-free
            free_ds = [d for d in (3, 4, 5) if is_k1d_free(adj, d)]
            # Test ALL graphs on n=1..5 (including disconnected ones)
            for xmask in range(1, 1 << n):
                X = [v for v in range(n) if (xmask >> v) & 1]
                comps = induced_components(adj, X)
                c = len(comps)
                if c <= 1:
                    continue
                bf_opt, _ = brute_force_min_steiner(adj, X)
                if bf_opt < INF:
                    for d in free_ds:
                        assert c <= (d - 2) * bf_opt + 1, (
                            f"Lemma 1 violated: n={n} edges={edges} X={X} d={d} c={c} opt={bf_opt}"
                        )
                # Also verify algorithm matches brute force on a deterministic sample (and all n <= 4)
                if n <= 4 or (gmask + xmask) % 31 == 0:
                    d_test = free_ds[0] if free_ds else 6
                    if is_k1d_free(adj, d_test):
                        for k_val in (0, 1, max(0, bf_opt - 1) if bf_opt < INF else 2, bf_opt if bf_opt < INF else n):
                            ok, sol = solve_k_steiner_k1d(adj, X, k_val, d_test)
                            exp_ok = bf_opt <= k_val
                            assert ok == exp_ok, (
                                f"Mismatch n={n} edges={edges} X={X} k={k_val} d={d_test} ok={ok} exp={exp_ok}"
                            )
                            if ok:
                                assert len(sol) <= k_val
                                assert set(sol).isdisjoint(X)
                                assert is_induced_connected(adj, set(X) | set(sol))
                checked_instances += 1
    assert len(pairs) == 10
    return checked_instances


def test_handcrafted_edge_cases():
    cases = []

    # 1. Empty graph, X = empty
    cases.append(("empty_G_empty_X_k0", make_graph(0, []), [], 0, 3))
    cases.append(("empty_G_empty_X_k2", make_graph(0, []), [], 2, 3))
    # 2. Nonempty disconnected graph, X = empty
    cases.append(("disconn_empty_X_k0", make_graph(4, [(0, 1)]), [], 0, 3))
    # 3. |X| = 1 in disconnected graph
    cases.append(("single_X_disconn_k0", make_graph(4, [(1, 2)]), [0], 0, 3))
    # 4. Connected G[X] with cycles, k = 0
    cases.append(("cycle_GX_k0", make_graph(6, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4)]), [0, 1, 2], 0, 3))
    # 5. Disconnected G, X inside one component (YES) and across two (NO)
    cases.append(("disconn_X_one_comp_yes", make_graph(6, [(0, 1), (1, 2), (3, 4), (4, 5)]), [0, 2], 1, 3))
    cases.append(("disconn_X_two_comps_no", make_graph(6, [(0, 1), (1, 2), (3, 4), (4, 5)]), [0, 3], 3, 3))
    # 6. k = 0 with c = 2 (NO)
    cases.append(("k0_c2_no", make_graph(3, [(0, 1), (1, 2)]), [0, 2], 0, 3))
    # 7. Non-tree minimal Steiner induced subgraph (triangles and chords)
    cases.append((
        "nontree_induced_clique",
        make_graph(5, [(0, 1), (1, 2), (0, 2), (2, 3), (0, 3), (3, 4), (2, 4)]),
        [0, 1, 4],
        1,
        3,
    ))
    cases.append((
        "nontree_two_triangles_bridge",
        make_graph(8, [
            (0, 1), (1, 2), (2, 0),
            (3, 4), (4, 5), (5, 3),
            (0, 6), (2, 6), (3, 6), (5, 6),
            (0, 7), (1, 7), (2, 7), (6, 7),
        ]),
        [0, 1, 2, 3, 4, 5],
        1,
        3,
    ))
    # 8. Disconnected G[X] with cycles inside components needing path of length 2
    cases.append((
        "cycles_in_GX_need_2",
        make_graph(8, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 6), (6, 7), (7, 3)]),
        [0, 1, 2, 3, 4, 5],
        1,
        3,
    ))
    cases.append((
        "cycles_in_GX_need_2_yes",
        make_graph(8, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 6), (6, 7), (7, 3)]),
        [0, 1, 2, 3, 4, 5],
        2,
        3,
    ))
    # 9. NO instances with c = (d - 2)k + 2
    # d=3, k=2 => c = 4 (path of 7 vertices)
    g_c4, x_c4, _ = tightness_gadget(3, 3)
    cases.append(("no_c_d3_k2_c4", g_c4, x_c4, 2, 3))
    # d=4, k=1 => c = 4 (needs k=2)
    g_d4, x_d4, _ = tightness_gadget(4, 2)
    # Wait: tightness_gadget(4, 2) has c = 2*2 + 1 = 5 = 2*1 + 3; build exact c = 2*1 + 2 = 4:
    adj_d4_c4 = make_graph(6, [(4, 0), (4, 1), (4, 2), (5, 2), (5, 3)])
    assert is_k1d_free(adj_d4_c4, 4)
    cases.append(("no_c_d4_k1_c4", adj_d4_c4, [0, 1, 2, 3], 1, 4))
    cases.append(("yes_c_d4_k2_c4", adj_d4_c4, [0, 1, 2, 3], 2, 4))
    # d=5, k=1 => c = 3*1 + 2 = 5:
    adj_d5_c5 = make_graph(7, [(5, 0), (5, 1), (5, 2), (5, 3), (6, 3), (6, 4)])
    assert is_k1d_free(adj_d5_c5, 5)
    cases.append(("no_c_d5_k1_c5", adj_d5_c5, [0, 1, 2, 3, 4], 1, 5))
    cases.append(("yes_c_d5_k2_c5", adj_d5_c5, [0, 1, 2, 3, 4], 2, 5))

    # 10. Lemma 3 Case 2 stress test: weight-0 terminal t_j not in M of degree 2 and >= 3
    # Terminals: 0, 1, 2, 3; Steiner vertices: 4, 5, 6, 7
    # Optimal tree connecting {0, 1, 2} passes through terminal 3 (cost 0)!
    # Path 0-4-3-5-1 and 3-6-2, plus decoy expensive path 0-7-1
    adj_t0 = make_graph(8, [
        (0, 4), (4, 3), (3, 5), (5, 1), (3, 6), (6, 2),
    ])
    # Also add a degree-2 terminal routing test:
    adj_t0_deg2 = make_graph(7, [
        (0, 4), (4, 2), (2, 5), (5, 1), (4, 6), (6, 5),
    ])
    # Notice 0..2 are terminals; to connect {0, 1}, going via 4-2-5 costs 2, via 4-6-5 costs 3!
    for name, adj_g, X_g, d_g in [
        ("lemma3_deg3_wt0_terminal", adj_t0, [0, 1, 2, 3], 4),
        ("lemma3_deg2_wt0_terminal", adj_t0_deg2, [0, 1, 2], 4),
    ]:
        assert is_k1d_free(adj_g, d_g)
        adj_p, c, R, _ = contract_components(adj_g, X_g)
        _, _, D, _, _ = dw_vertex_weighted(adj_p, c)
        bf_opt_tbl = brute_force_opt_table(adj_p, c)
        for (mask, v), exp in bf_opt_tbl.items():
            assert D[mask][v] == exp, (
                f"{name}: D[{bin(mask)}, {v}]={D[mask][v]} != {exp}"
            )
        bf_opt, _ = brute_force_min_steiner(adj_g, X_g)
        for kv in (0, 1, 2, 3, 4):
            cases.append((f"{name}_k{kv}", adj_g, X_g, kv, d_g))
        assert bf_opt >= 0

    # 11. Subtle Case 2 from PROOF.md L123: leaf v not in M_T attached via degree-2 p_1
    # to branch vertex u not in M_T!
    adj_l123 = make_graph(8, [
        (0, 3), (1, 3), (2, 4), (3, 4),  # terminals 0,1,2; u=3 (deg 3 in T* for {0,1,2})
        (3, 5), (5, 6),  # p_1 = 5 (deg 2), v = 6 (leaf not in M_T)
        (6, 7),  # extra vertex
    ])
    adj_p, c, R, _ = contract_components(adj_l123, [0, 1, 2])
    _, _, D, _, _ = dw_vertex_weighted(adj_p, c)
    bf_opt_tbl = brute_force_opt_table(adj_p, c)
    for (mask, v), exp in bf_opt_tbl.items():
        assert D[mask][v] == exp, (
            f"lemma3_l123: D[{bin(mask)}, {v}]={D[mask][v]} != {exp}"
        )

    # Check all handcrafted cases against brute force
    for name, adj_g, X_g, k_g, d_g in cases:
        if len(adj_g) > 0:
            assert is_k1d_free(adj_g, d_g), f"Handcrafted {name} not K_{{1,{d_g}}}-free"
        bf_opt, _ = brute_force_min_steiner(adj_g, X_g)
        ok, sol = solve_k_steiner_k1d(adj_g, X_g, k_g, d_g)
        exp_ok = bf_opt <= k_g
        assert ok == exp_ok, f"Case {name}: ok={ok} != exp_ok={exp_ok} (bf_opt={bf_opt}, k={k_g})"
        if ok:
            assert len(sol) <= k_g
            assert set(sol).isdisjoint(X_g)
            assert is_induced_connected(adj_g, set(X_g) | set(sol))
    return len(cases) + 3


def test_random_line_graphs(rng):
    """Test 200 random line graphs of simple graphs and loopless multigraphs."""
    checked = 0
    edge_steiner_checked = 0
    for trial in range(200):
        nv = rng.randint(2, 7)
        ne = rng.randint(1, 10)
        is_multi = (trial % 2 == 1)
        edges = []
        used = set()
        attempts = 0
        while len(edges) < ne and attempts < 50:
            attempts += 1
            u = rng.randrange(nv)
            v = rng.randrange(nv)
            if u == v:
                continue
            if u > v:
                u, v = v, u
            if not is_multi and (u, v) in used:
                continue
            used.add((u, v))
            edges.append((u, v))
        if not edges:
            continue
        adj = line_graph_of_multigraph(nv, edges)
        assert is_k1d_free(adj, 3), "Line graph of loopless multigraph failed claw-freeness!"
        m = len(edges)
        x_sz = rng.randint(0, m)
        X = sorted(rng.sample(range(m), x_sz))
        bf_opt, _ = brute_force_min_steiner(adj, X)
        if bf_opt < INF and len(X) >= 1:
            c = len(induced_components(adj, X))
            assert c <= bf_opt + 1
        # Test multiple k values including boundary bf_opt - 1, bf_opt, bf_opt + 1
        ks = {0, rng.randint(0, 4)}
        if bf_opt < INF:
            ks.add(bf_opt)
            if bf_opt > 0:
                ks.add(bf_opt - 1)
        for kv in ks:
            ok, sol = solve_k_steiner_k1d(adj, X, kv, 3)
            exp_ok = bf_opt <= kv
            assert ok == exp_ok, f"Line trial {trial}: ok={ok} != {exp_ok}, bf={bf_opt}, k={kv}"
            if ok:
                assert len(sol) <= kv
                assert set(sol).isdisjoint(X)
                assert is_induced_connected(adj, set(X) | set(sol))
            checked += 1

        # Verify Line-Graph Remark (PROOF.md L35): contracted simple root graph H'
        if len(X) >= 1:
            # Build H[X] on vertices incident to X
            h_adj_x = [set() for _ in range(nv)]
            active = set()
            for ei in X:
                u, v = edges[ei]
                active.add(u)
                active.add(v)
                h_adj_x[u].add(v)
                h_adj_x[v].add(u)
            h_comps = induced_components(h_adj_x, active)
            # Isolated vertices not in active become singletons in H'
            v_to_id = {}
            nxt = 0
            for comp in h_comps:
                for u in comp:
                    v_to_id[u] = nxt
                nxt += 1
            term_ids = set(range(nxt))
            for u in range(nv):
                if u not in v_to_id:
                    v_to_id[u] = nxt
                    nxt += 1
            # Simple contracted graph H' using edges in E(H) \ X (no loops, dedup parallel)
            xset = set(X)
            hp_adj = [set() for _ in range(nxt)]
            for ei in range(m):
                if ei in xset:
                    continue
                a = v_to_id[edges[ei][0]]
                b = v_to_id[edges[ei][1]]
                if a != b:
                    hp_adj[a].add(b)
                    hp_adj[b].add(a)
            # Brute-force minimum edge-Steiner set in H' connecting term_ids
            hp_edges = [(u, v) for u in range(nxt) for v in sorted(hp_adj[u]) if v > u]
            if len(hp_edges) <= 12:
                def edge_connects(esub):
                    if len(term_ids) <= 1:
                        return True
                    ea = [set() for _ in range(nxt)]
                    for a, b in esub:
                        ea[a].add(b)
                        ea[b].add(a)
                    start = min(term_ids)
                    seen = {start}
                    q = deque([start])
                    while q:
                        u = q.popleft()
                        for w in ea[u]:
                            if w not in seen:
                                seen.add(w)
                                q.append(w)
                    return term_ids.issubset(seen)
                e_opt = INF
                for sz in range(0, len(hp_edges) + 1):
                    found = False
                    for comb in itertools.combinations(hp_edges, sz):
                        if edge_connects(comb):
                            e_opt = sz
                            found = True
                            break
                    if found:
                        break
                assert e_opt == bf_opt, f"Root-graph mismatch trial {trial}: e_opt={e_opt} != bf_opt={bf_opt}"
                edge_steiner_checked += 1
    return checked, edge_steiner_checked


def test_random_k1d_graphs(rng):
    """Test random claw-free (incl. non-line), K_{1,4}-free (w/ claws), and K_{1,5}-free graphs."""
    checked = 0
    saw_claw_in_k14 = 0
    saw_nonline_clawfree = 0

    def is_induced_forbidden_k13(adj):
        return has_induced_star(adj, 3)

    def has_induced_beineke_clawfree_nonline_witness(adj):
        # Quick check for K_{1,3}-free non-line witness: induced K_5 - e (double triangle + extra edges)
        # or simply check if n >= 6 and contains induced 4-wheel W_4 (center adjacent to C_4)
        # Note: W_4 is forbidden in all line graphs (Beineke's 9 graphs include K_5 - e, W_5, etc.).
        n = len(adj)
        for center in range(n):
            nbrs = sorted(adj[center])
            if len(nbrs) < 4:
                continue
            for comb in itertools.combinations(nbrs, 4):
                # Check if comb induces C_4 (every vertex has deg 2 inside comb)
                degs = [sum(1 for y in comb if y in adj[x]) for x in comb]
                if degs == [2, 2, 2, 2]:
                    return True
        return False

    # 1. 200 claw-free graphs (100 complements of triangle-free + 100 repaired random)
    for trial in range(200):
        n = rng.randint(5, 11)
        if trial < 100:
            adj = random_complement_triangle_free(rng, n, rng.randint(3, 7), 10)
        else:
            adj = random_k1d_free(rng, n, 3, rng.randint(2, 6), 10)
        if has_induced_beineke_clawfree_nonline_witness(adj):
            saw_nonline_clawfree += 1
        x_sz = rng.randint(0, n)
        X = sorted(rng.sample(range(n), x_sz))
        bf_opt, _ = brute_force_min_steiner(adj, X)
        if bf_opt < INF and len(X) >= 1:
            assert len(induced_components(adj, X)) <= bf_opt + 1
        ks = {0, rng.randint(0, 4)}
        if bf_opt < INF:
            ks.add(bf_opt)
            if bf_opt > 0:
                ks.add(bf_opt - 1)
        for kv in ks:
            ok, sol = solve_k_steiner_k1d(adj, X, kv, 3)
            assert ok == (bf_opt <= kv)
            if ok:
                assert len(sol) <= kv and set(sol).isdisjoint(X)
                assert is_induced_connected(adj, set(X) | set(sol))
            checked += 1

    # 2. 200 K_{1,4}-free graphs
    for trial in range(200):
        n = rng.randint(5, 11)
        adj = random_k1d_free(rng, n, 4, rng.randint(2, 6), 10)
        if is_induced_forbidden_k13(adj):
            saw_claw_in_k14 += 1
        x_sz = rng.randint(0, n)
        X = sorted(rng.sample(range(n), x_sz))
        bf_opt, _ = brute_force_min_steiner(adj, X)
        if bf_opt < INF and len(X) >= 1:
            assert len(induced_components(adj, X)) <= 2 * bf_opt + 1
        ks = {0, rng.randint(0, 4)}
        if bf_opt < INF:
            ks.add(bf_opt)
            if bf_opt > 0:
                ks.add(bf_opt - 1)
        for kv in ks:
            ok, sol = solve_k_steiner_k1d(adj, X, kv, 4)
            assert ok == (bf_opt <= kv)
            if ok:
                assert len(sol) <= kv and set(sol).isdisjoint(X)
                assert is_induced_connected(adj, set(X) | set(sol))
            checked += 1

    # 3. 100 K_{1,5}-free graphs
    for trial in range(100):
        n = rng.randint(6, 11)
        adj = random_k1d_free(rng, n, 5, rng.randint(2, 5), 10)
        x_sz = rng.randint(0, n)
        X = sorted(rng.sample(range(n), x_sz))
        bf_opt, _ = brute_force_min_steiner(adj, X)
        if bf_opt < INF and len(X) >= 1:
            assert len(induced_components(adj, X)) <= 3 * bf_opt + 1
        ks = {0, rng.randint(0, 3)}
        if bf_opt < INF:
            ks.add(bf_opt)
            if bf_opt > 0:
                ks.add(bf_opt - 1)
        for kv in ks:
            ok, sol = solve_k_steiner_k1d(adj, X, kv, 5)
            assert ok == (bf_opt <= kv)
            if ok:
                assert len(sol) <= kv and set(sol).isdisjoint(X)
                assert is_induced_connected(adj, set(X) | set(sol))
            checked += 1

    assert saw_claw_in_k14 > 0, "Expected at least one K_{1,4}-free graph containing a claw!"
    assert saw_nonline_clawfree > 0, "Expected at least one non-line claw-free graph (induced W_4)!"
    return checked, saw_nonline_clawfree, saw_claw_in_k14


def test_random_general_dp_tables(rng):
    """Verify Lemma 2 + Lemma 3 (0-1 BFS dist_V and FULL D[M,v] table) on 150 random general graphs."""
    table_entries = 0
    for trial in range(150):
        n = rng.randint(2, 9)
        p_num = rng.randint(1, 6)
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.randrange(10) < p_num]
        adj = make_graph(n, edges)
        x_sz = rng.randint(1, n)
        X = sorted(rng.sample(range(n), x_sz))
        adj_p, c, R, _ = contract_components(adj, X)
        if c < 2 or c > 5 or len(R) > 6:
            continue
        # Verify Lemma 2 equivalence for a sample of subsets S subset R
        for s_mask in range(min(1 << len(R), 32)):
            S_idx = [c + i for i in range(len(R)) if (s_mask >> i) & 1]
            S_orig = [R[i] for i in range(len(R)) if (s_mask >> i) & 1]
            lhs = is_induced_connected(adj, set(X) | set(S_orig))
            rhs = is_induced_connected(adj_p, set(range(c)) | set(S_idx))
            assert lhs == rhs
        # Verify dist_V from 0-1 BFS matches Bellman-Ford
        dist_bf = brute_force_dist_v(adj_p, c)
        opt_val, chosen_r, D, B, dist_01 = dw_vertex_weighted(adj_p, c)
        assert dist_01 == dist_bf, f"0-1 BFS dist mismatch on trial {trial}"
        # Verify full D[M, v] == OPT(M, v)
        bf_opt_tbl = brute_force_opt_table(adj_p, c)
        for (mask, v), exp in bf_opt_tbl.items():
            assert D[mask][v] == exp, (
                f"General trial {trial}: D[{bin(mask)}, {v}]={D[mask][v]} != {exp}"
            )
            table_entries += 1
        # Verify backtracking and equivalence with original graph brute force
        bf_orig, _ = brute_force_min_steiner(adj, X)
        assert opt_val == bf_orig
        if opt_val < INF:
            S_orig = [R[idx - c] for idx in chosen_r]
            assert len(S_orig) == opt_val
            assert set(S_orig).isdisjoint(X)
            assert is_induced_connected(adj, set(X) | set(S_orig))
    return table_entries


def test_runtime_combinatorial_identity():
    """Verify Lemma 3 L141: sum_{s=2}^c C(c,s)*(2^s - 2) == 3^c - 2*2^c + 1 < 3^c."""
    for c in range(2, 21):
        total = sum(math.comb(c, s) * ((1 << s) - 2) for s in range(2, c + 1))
        exact = 3**c - 2 * (2**c) + 1
        assert total == exact
        assert total < 3**c
    return 19


def check_self_ast_hygiene():
    import ast
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    rng = random.Random(2104143952)

    n_tight = test_tightness_and_sharpness()
    print(f"[OK] tightness_and_sharpness: {n_tight} checks")

    n_exh = test_exhaustive_small_graphs()
    print(f"[OK] exhaustive_small_graphs (n=1..5): {n_exh} instances")

    n_hand = test_handcrafted_edge_cases()
    print(f"[OK] handcrafted_edge_cases: {n_hand} checks")

    n_line, n_root = test_random_line_graphs(rng)
    print(f"[OK] random_line_graphs (simple+multigraph): {n_line} decision checks, {n_root} root-graph equiv checks")

    n_k1d, n_nl, n_claws = test_random_k1d_graphs(rng)
    print(f"[OK] random_k1d_graphs (claw-free/K14/K15): {n_k1d} decision checks (non-line W4 witnesses={n_nl}, K14 w/ claws={n_claws})")

    n_tbl = test_random_general_dp_tables(rng)
    print(f"[OK] random_general_dp_tables (full D[M,v]+dist_V+L2): {n_tbl} table entries")

    n_comb = test_runtime_combinatorial_identity()
    print(f"[OK] combinatorial_identity (c=2..20): {n_comb} values")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
