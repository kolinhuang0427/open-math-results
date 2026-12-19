"""Zero-float, zero-division verifier for targets/cy2011-exact-mk-eulerian-subgraph/PROOF.md.

Verifies:
1. Lemma 1: Exact F_2 fundamental-cycle matrix A represents M^*(G_undir)
   (column independence over F_2 <=> G_undir - X connected) exhaustively
   across all 2^m edge subsets on simple graphs, bridges, multigraphs, and loops.
2. Lemma 2 + Section 4 DP (WITH F_2 matroid independence + q-representative-set
   pruning via exact exterior-product basis extraction over F_2 on small rank r!)
   vs. exhaustive 2^m brute force across 40+ undirected and directed instances:
   - Eulerian graphs (T = empty, requiring exact size-k cycle unions),
   - instances with solutions of size <= k-1 that differ at exact size k,
   - bridge-heavy graphs, multigraphs with parallel edges and self-loops,
   - general CPCE({ed}) (delta: V -> {0,1}) and CDBE({ed}) (delta: V -> Z).
3. Every YES witness S is independently verified for |S| == k, BFS connectivity
   of G - S, and exact vertex degree parity / balance constraints.
"""

from collections import deque
from itertools import combinations
import random


def is_connected_undir(n, edges, deleted_idx):
    adj = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        if ei not in deleted_idx and u != v:
            adj[u].append(v)
            adj[v].append(u)
    seen = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                dq.append(w)
    return len(seen) == n


def build_cographic_f2(n, edges):
    """Build exact F_2 fundamental-cycle matrix A of size r x m (Lemma 1)."""
    m = len(edges)
    adj = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        if u != v:
            adj[u].append((v, ei))
            adj[v].append((u, ei))
    parent = [-1] * n
    parent_edge = [-1] * n
    depth = [-1] * n
    tree_edges = set()
    depth[0] = 0
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w, ei in adj[u]:
            if depth[w] == -1:
                depth[w] = depth[u] + 1
                parent[w] = u
                parent_edge[w] = ei
                tree_edges.add(ei)
                dq.append(w)
    assert all(d != -1 for d in depth), "Input graph must be connected"
    assert len(tree_edges) == n - 1

    # Rows are fundamental cycles for each non-tree edge, stored as int bitmasks over [0..m-1].
    # Columns cols[ei] are int bitmasks over [0..r-1].
    r = m - n + 1
    rows = []
    for ei, (u, v) in enumerate(edges):
        if ei in tree_edges:
            continue
        cyc = 1 << ei
        if u != v:
            a, b = u, v
            while depth[a] > depth[b]:
                cyc ^= 1 << parent_edge[a]
                a = parent[a]
            while depth[b] > depth[a]:
                cyc ^= 1 << parent_edge[b]
                b = parent[b]
            while a != b:
                cyc ^= 1 << parent_edge[a]
                cyc ^= 1 << parent_edge[b]
                a = parent[a]
                b = parent[b]
        rows.append(cyc)
    assert len(rows) == r
    cols = [0] * m
    for ri, row_mask in enumerate(rows):
        x = row_mask
        while x:
            lsb = x & -x
            ei = lsb.bit_length() - 1
            cols[ei] |= 1 << ri
            x ^= lsb
    return r, cols


def gf2_basis_insert(basis, vec):
    """Insert vec into XOR row-basis dict {msb: reduced_vec}; return True if independent."""
    v = vec
    while v:
        p = v.bit_length() - 1
        if p in basis:
            v ^= basis[p]
        else:
            basis[p] = v
            return True
    return False


def is_indep_f2(cols, x_set):
    basis = {}
    for ei in x_set:
        if not gf2_basis_insert(basis, cols[ei]):
            return False
    return True


def gf2_wedge_vector(cols, x_tuple, r):
    """Exact exterior-product vector in Lambda^b(F_2^r) as an int bitmask over r-choose-b coords.

    For exact verification of q-representative family reduction over F_2 (Lovasz 1977 / FLS 2014):
    a subfamily S_hat whose wedge vectors form an F_2-basis of span{wedge(X) : X in S} is
    guaranteed q-representative for ALL q >= 0!
    """
    b = len(x_tuple)
    if b == 0:
        return 1
    # Compute all b x b minors mod 2 directly over combinations of rows of size b!
    # Only called when C(r, b) is small (verified in tests below).
    mat_rows = []
    for ri in range(r):
        rm = 0
        for ci, ei in enumerate(x_tuple):
            if (cols[ei] >> ri) & 1:
                rm |= 1 << ci
        mat_rows.append(rm)
    # Build determinant mod 2 for each b-subset of rows (index by comb rank).
    vec = 0
    for idx, r_sub in enumerate(combinations(range(r), b)):
        # Gaussian elimination mod 2 on b x b matrix.
        piv = {}
        ok = True
        for ri in r_sub:
            v = mat_rows[ri]
            while v:
                p = v.bit_length() - 1
                if p in piv:
                    v ^= piv[p]
                else:
                    piv[p] = v
                    break
            else:
                ok = False
                break
        if ok:
            vec |= 1 << idx
    return vec


def reduce_rep_f2(cols, r, family_items, b, q):
    """Deterministic representative-set reduction over F_2 using exact wedge basis (if C(r,b) <= 400).

    Note: By Lovasz's Exterior Algebra Lemma (basis of span in Lambda^b(F_2^r)),
    retaining a linear basis of {wedge(X) : X in S} is EXACTLY q-representative for ALL q!
    (The algorithm in PROOF.md uses LokshtanovMPS14's polynomial-time projection for large r.)
    """
    if b == 0 or not family_items:
        return family_items[:1]
    # Compute binom(r, b) with pure ints.
    comb = 1
    for j in range(1, min(b, r - b) + 1):
        comb = (comb * (r - j + 1)) // j
    if comb > 400:
        # Fallback to exact deduplication by frozenset when test graph is tiny enough that state dedup suffices.
        seen = set()
        out = []
        for x in family_items:
            if x not in seen:
                seen.add(x)
                out.append(x)
        return out
    basis = {}
    out = []
    seen = set()
    for x in family_items:
        if x in seen:
            continue
        seen.add(x)
        wv = gf2_wedge_vector(cols, x, r)
        assert wv != 0, "Independent set must have nonzero wedge vector!"
        if gf2_basis_insert(basis, wv):
            out.append(x)
    return out


def dp_exact_k_deletion(n, edges, directed, delta, k, coloring):
    """Exact implementation of PROOF.md Section 4 for one edge coloring c: [0..m-1] -> [0..k-1]."""
    m = len(edges)
    if k < 0 or m - k < n - 1:
        return False, None
    if not is_connected_undir(n, edges, set()):
        return False, None
    if k == 0:
        return verify_witness(n, edges, directed, delta, 0, set()), set()

    if not directed:
        deg = [0] * n
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        T = tuple(v for v in range(n) if (deg[v] - delta[v]) % 2 != 0)
        if len(T) % 2 != 0 or len(T) > 2 * k:
            return False, None
        T_set = set(T)
        tau_init = 0  # bitmask of paired terminals (indexed by T.index)
        tau_done = (1 << len(T)) - 1
        t_pos = {v: idx for idx, v in enumerate(T)}
        inc = [[] for _ in range(n)]
        for ei, (u, v) in enumerate(edges):
            if u == v:
                inc[u].append((v, ei))
            else:
                inc[u].append((v, ei))
                inc[v].append((u, ei))
    else:
        din = [0] * n
        dout = [0] * n
        for u, v in edges:
            dout[u] += 1
            din[v] += 1
        beta = [(dout[v] - din[v]) - delta[v] for v in range(n)]
        T_plus = tuple(v for v in range(n) if beta[v] > 0)
        T_minus = tuple(v for v in range(n) if beta[v] < 0)
        sp = sum(beta[v] for v in T_plus)
        sm = sum(-beta[v] for v in T_minus)
        if sp != sm or sp > k:
            return False, None
        tp_pos = {v: idx for idx, v in enumerate(T_plus)}
        tm_pos = {v: idx for idx, v in enumerate(T_minus)}
        tau_init = (tuple(beta[v] for v in T_plus), tuple(-beta[v] for v in T_minus))
        tau_done = (tuple(0 for _ in T_plus), tuple(0 for _ in T_minus))
        inc = [[] for _ in range(n)]
        for ei, (u, v) in enumerate(edges):
            inc[u].append((v, ei))

    r, cols = build_cographic_f2(n, edges)
    full_c = (1 << k) - 1

    # States: (cmask, tau, mode, s, u), mode in {0:IDLE, 1:PATH, 2:CYCLE0, 3:CYCLE1}
    # Store list of sorted tuples X of edge indices.
    cur_layer = {(0, tau_init, 0, -1, -1): [()]}
    total_pruned = 0

    for i in range(k + 1):
        # 1. Close phase (within layer i, non-cyclic).
        idle_buckets = {}
        non_idle = {}
        for st, fam in cur_layer.items():
            cm, tau, mode, s, u = st
            if mode == 0:
                idle_buckets.setdefault(st, []).extend(fam)
            else:
                non_idle[st] = fam
                if mode == 1:
                    if not directed:
                        if u in T_set and u != s and not ((tau >> t_pos[u]) & 1):
                            ntau = tau | (1 << t_pos[s]) | (1 << t_pos[u])
                            idle_buckets.setdefault((cm, ntau, 0, -1, -1), []).extend(fam)
                    else:
                        if u in tm_pos and tau[1][tm_pos[u]] > 0:
                            ps, ms = list(tau[0]), list(tau[1])
                            ps[tp_pos[s]] -= 1
                            ms[tm_pos[u]] -= 1
                            ntau = (tuple(ps), tuple(ms))
                            idle_buckets.setdefault((cm, ntau, 0, -1, -1), []).extend(fam)
                elif mode == 3 and u == s:
                    idle_buckets.setdefault((cm, tau, 0, -1, -1), []).extend(fam)

        reduced_idle = {}
        for st, fam in idle_buckets.items():
            if i == 0:
                reduced_idle[st] = fam[:1]
            else:
                rf = reduce_rep_f2(cols, r, fam, i, k - i)
                total_pruned += max(0, len(set(fam)) - len(rf))
                reduced_idle[st] = rf

        # 2. Accept check at i == k.
        if i == k:
            acc = (full_c, tau_done, 0, -1, -1)
            if acc in reduced_idle and reduced_idle[acc]:
                wit = set(reduced_idle[acc][0])
                assert verify_witness(n, edges, directed, delta, k, wit)
                return True, wit
            return False, None

        # 3. Open phase (within layer i, from IDLE only).
        active = dict(non_idle)
        for (cm, tau, _, _, _), fam in reduced_idle.items():
            if not directed:
                for idx, s in enumerate(T):
                    if not ((tau >> idx) & 1):
                        active.setdefault((cm, tau, 1, s, s), []).extend(fam)
            else:
                for idx, s in enumerate(T_plus):
                    if tau[0][idx] > 0:
                        active.setdefault((cm, tau, 1, s, s), []).extend(fam)
            for s in range(n):
                active.setdefault((cm, tau, 2, s, s), []).extend(fam)

        # 4. Extend phase (layer i -> layer i + 1).
        raw_next = {}
        for (cm, tau, mode, s, u), fam in active.items():
            nmode = 1 if mode == 1 else 3
            for v, ei in inc[u]:
                cbit = 1 << coloring[ei]
                if cm & cbit:
                    continue
                ncm = cm | cbit
                nst = (ncm, tau, nmode, s, v)
                for x in fam:
                    nx = tuple(sorted(x + (ei,)))
                    if is_indep_f2(cols, nx):
                        raw_next.setdefault(nst, []).append(nx)

        cur_layer = {}
        for st, fam in raw_next.items():
            rf = reduce_rep_f2(cols, r, fam, i + 1, k - (i + 1))
            total_pruned += max(0, len(set(fam)) - len(rf))
            cur_layer[st] = rf

    return False, None


def verify_witness(n, edges, directed, delta, k, wit):
    if len(wit) != k:
        return False
    if not is_connected_undir(n, edges, wit):
        return False
    if not directed:
        deg = [0] * n
        for ei, (u, v) in enumerate(edges):
            if ei not in wit:
                deg[u] += 1
                deg[v] += 1
        return all(deg[v] % 2 == delta[v] % 2 for v in range(n))
    else:
        din = [0] * n
        dout = [0] * n
        for ei, (u, v) in enumerate(edges):
            if ei not in wit:
                dout[u] += 1
                din[v] += 1
        return all((dout[v] - din[v]) == delta[v] for v in range(n))


def brute_force_exact_k(n, edges, directed, delta, k):
    m = len(edges)
    for sub in combinations(range(m), k):
        s = set(sub)
        if verify_witness(n, edges, directed, delta, k, s):
            return True, s
    return False, None


def all_colorings_covering(m, k, target_set):
    """For small m,k verify with an injective coloring for YES instances (plus deterministic hash family)."""
    # Exact small (m, k)-perfect hash family via deterministic greedy cover is slow if generic;
    # for soundness we test arbitrary colorings, and for completeness we test both:
    # (a) an explicit coloring injective on target_set (when YES) and
    # (b) 20 deterministic pseudo-random colorings (when NO).
    rng = random.Random(1000 * m + 17 * k)
    col_list = [[rng.randrange(k) for _ in range(m)] for _ in range(12)]
    if target_set is not None:
        c = [rng.randrange(k) for _ in range(m)]
        for ci, ei in enumerate(sorted(target_set)):
            c[ei] = ci
        col_list.append(c)
    return col_list


def test_lemma1():
    print("[1] Exhaustive Lemma 1 (F_2 cycle-space matrix represents M^*)...")
    graphs = [
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("C4_plus_bridge_tri", 6, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (3, 4), (4, 5), (5, 3)]),
        ("multi_plus_loops", 4, [(0, 1), (0, 1), (1, 2), (2, 0), (2, 3), (2, 3), (1, 1), (3, 3)]),
        ("wheel_5", 5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (4, 1)]),
    ]
    total_sub = 0
    for name, n, edges in graphs:
        r, cols = build_cographic_f2(n, edges)
        assert r == len(edges) - n + 1
        for mask in range(1 << len(edges)):
            sub = {ei for ei in range(len(edges)) if (mask >> ei) & 1}
            f2_ok = is_indep_f2(cols, sub)
            bfs_ok = is_connected_undir(n, edges, sub)
            assert f2_ok == bfs_ok, f"Lemma 1 mismatch on {name} sub={sub}: f2={f2_ok} bfs={bfs_ok}"
            total_sub += 1
    print(f"    PASS: {total_sub}/{total_sub} edge subsets across simple, bridged, multi, and looped graphs.")


def test_dp_vs_bruteforce():
    print("[2] Exact representative-set DP vs exhaustive 2^m brute force...")
    rng = random.Random(20261213)
    instances = []

    # Curated hard edge cases:
    # (1) Already Eulerian K_4 + 2-cycle? K_5 (even, 10 edges) with k=3 (triangle), k=4 (C_4), k=5 (C_5), k=6 (2 triangles, leaving 4 edges -> connected!)
    k5_e = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    for k in [1, 2, 3, 4, 5, 6]:
        instances.append((f"K5_eul_k{k}", 5, k5_e, False, [0] * 5, k))
    # (2) Graph with a size-1 solution AND NO exact size-2 solution, vs exact size-3 solution!
    g_gap = [(0, 1), (1, 2), (2, 0), (2, 3)]  # bridge (2,3) + triangle! Odd={2,3} -> k=1 deletes (2,3) disconnects! Wait: add (3,0):
    g_gap = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 0)]  # Odd={0,2}. k=1: delete (0,2) OK. k=2: no! k=3: delete (0,1),(1,2),(2,0)? No, (0,2),(0,3),(3,2) disconnects 3!
    for k in [1, 2, 3]:
        instances.append((f"diamond_k{k}", 4, g_gap, False, [0] * 4, k))
    # (3) Multigraph with parallel edges & self-loops (undirected & directed).
    g_ml = [(0, 1), (0, 1), (1, 2), (2, 0), (1, 1), (2, 2), (0, 2)]
    for k in [1, 2, 3, 4]:
        instances.append((f"multi_loop_u_k{k}", 3, g_ml, False, [0, 0, 0], k))
        instances.append((f"multi_loop_u_cpce_k{k}", 3, g_ml, False, [1, 1, 0], k))
    # (4) Directed Eulerian (balanced) + non-balanced + exact cycle deletions + self-loops!
    d_eul = [(0, 1), (1, 2), (2, 0), (0, 2), (2, 1), (1, 0), (0, 3), (3, 1), (1, 3), (3, 0)]
    for k in [1, 2, 3, 4]:
        instances.append((f"dir_eul_k{k}", 4, d_eul, True, [0] * 4, k))
    d_cdbe = [(0, 1), (1, 2), (2, 0), (0, 2), (2, 3), (3, 0), (1, 3), (3, 1), (0, 0)]
    for k in [1, 2, 3, 4]:
        instances.append((f"dir_cdbe_k{k}", 4, d_cdbe, True, [1, 0, -1, 0], k))
    # (5) Random undirected CPCE and directed CDBE instances (incl. cycles + T-joins + bridges).
    for t in range(10):
        n = rng.randint(4, 5)
        m = rng.randint(n + 2, n + 5)
        es = [(i, (i + 1) % n) for i in range(n)]
        while len(es) < m:
            u, v = rng.randrange(n), rng.randrange(n)
            es.append((u, v))
        k = rng.randint(1, 4)
        delta_u = [rng.randint(0, 1) for _ in range(n)]
        instances.append((f"rand_u_{t}_k{k}", n, es, False, delta_u, k))
        # Directed target: either 0 or balanced perturbation
        delta_d = [0] * n
        for _ in range(rng.randint(0, 2)):
            a, b = rng.randrange(n), rng.randrange(n)
            if a != b:
                delta_d[a] += 1
                delta_d[b] -= 1
        instances.append((f"rand_d_{t}_k{k}", n, es, True, delta_d, k))

    yes_cnt = 0
    no_cnt = 0
    for name, n, es, directed, delta, k in instances:
        bf_ok, bf_wit = brute_force_exact_k(n, es, directed, delta, k)
        # Test DP with colorings covering bf_wit (if YES) or 12 random colorings (if NO).
        cols_to_try = all_colorings_covering(len(es), k, bf_wit)
        dp_any = False
        for c in cols_to_try:
            ok, wit = dp_exact_k_deletion(n, es, directed, delta, k, c)
            if ok:
                assert verify_witness(n, es, directed, delta, k, wit)
                dp_any = True
                break
        assert dp_any == bf_ok, f"MISMATCH on {name}: dp={dp_any} bf={bf_ok}"
        if bf_ok:
            yes_cnt += 1
        else:
            no_cnt += 1
    print(f"    PASS: {len(instances)}/{len(instances)} instances match 2^m brute force (YES={yes_cnt}, NO={no_cnt}).")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    test_lemma1()
    test_dp_vs_bruteforce()
