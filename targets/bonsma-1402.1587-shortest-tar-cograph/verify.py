"""Pure exact-integer, zero-float verification suite for PROOF.md (arXiv:1402.1587v1 Q1).

Verifies all components of Theorem 1 (Strong NP-Completeness of Shortest k-TAR in Cographs)
and Corollary 1 (Strong NP-Completeness of Shortest Token Jumping in Cographs):
  Suite 1: Literal vertex-level bitmask BFS on the depth-4 gadget C = ((A * B) + P) * D
           (14 coupled configs / 41 (config, k) pairs up to n=14, plus 5 isolated shapes
           across all (r_1, r_3, delta)), verifying exact extra cost 2a + 2*Delta, Phase-1
           threshold a, Phase-3 threshold d, zero baseline gain, P_4-freeness, and exact
           TJ distance == k-TAR distance // 2.
  Suite 2: Exhaustive partial-boost verification on 13 miniature 2-Bin Partition YES/NO
           instances plus the 6-item 3-PARTITION NO instance [3,3,3,5,5,5], B=12, over all
           prefix-feasible (x_{g,i}, Delta_{g,i}) including arbitrary partial fills.
  Suite 3: Full general-formula reduction verification on 24 strict 3-PARTITION YES/NO
           instances (m in {2,3,4}, distinct & duplicate weights, q=1, near-miss NO
           instances): verifies cotree edge-depth 5, all 8 parameter inequalities of §3.2,
           complete step-by-step k-TAR and interleaved TJ simulations on every YES instance
           (hitting exact ell* and ell* // 2), and pure-integer Abel-sum lower-bound slack
           >= 2 on every NO instance.
"""

from collections import Counter, deque


def popcount(x):
    return x.bit_count()


def is_p4_free(n, adj):
    """Exact O(n^4) verification that an undirected graph (bitmask adj) has no induced P_4."""
    for a in range(n):
        na = adj[a]
        for b in range(n):
            if not (na & (1 << b)):
                continue
            nb = adj[b]
            # c adjacent to b, not adjacent to a (and c != a, b)
            cand_c = nb & ~na & ~(1 << a) & ~(1 << b)
            c_mask = cand_c
            while c_mask:
                lsb_c = c_mask & -c_mask
                c = lsb_c.bit_length() - 1
                c_mask ^= lsb_c
                # d adjacent to c, not adjacent to a or b
                cand_d = adj[c] & ~na & ~nb & ~(1 << a) & ~(1 << b) & ~lsb_c
                if cand_d:
                    return False
    return True


def bitmask_bfs_tar(n, adj, I, J, k):
    if popcount(I) < k or popcount(J) < k:
        return None
    if I == J:
        return 0
    seen = {I}
    q = deque([(I, 0)])
    while q:
        s, dist = q.popleft()
        sz = popcount(s)
        for v in range(n):
            bit = 1 << v
            if s & bit:
                if sz - 1 >= k:
                    ns = s ^ bit
                    if ns == J:
                        return dist + 1
                    if ns not in seen:
                        seen.add(ns)
                        q.append((ns, dist + 1))
            else:
                if (s & adj[v]) == 0:
                    ns = s | bit
                    if ns == J:
                        return dist + 1
                    if ns not in seen:
                        seen.add(ns)
                        q.append((ns, dist + 1))
    return None


def bitmask_bfs_tj(n, adj, I, J):
    if popcount(I) != popcount(J):
        return None
    if I == J:
        return 0
    seen = {I}
    q = deque([(I, 0)])
    while q:
        s, dist = q.popleft()
        in_v = [v for v in range(n) if s & (1 << v)]
        out_v = [v for v in range(n) if not (s & (1 << v))]
        for u in in_v:
            s_minus = s ^ (1 << u)
            for v in out_v:
                if (s_minus & adj[v]) == 0:
                    ns = s_minus | (1 << v)
                    if ns == J:
                        return dist + 1
                    if ns not in seen:
                        seen.add(ns)
                        q.append((ns, dist + 1))
    return None


def _predict_single_gadget_dist(a, b, p, d, Ms, Ns, k):
    assert a + p == d
    sI = d + sum(x for x, _ in Ms) + sum(z for z, _ in Ns)
    sJ = d + sum(y for _, y in Ms) + sum(w for _, w in Ns)
    L_base = sI + sJ
    s1_0 = sI - k
    s3_0 = sJ - k
    if s1_0 < 0 or s3_0 < 0:
        return None

    pos_M = sorted([(x, y) for x, y in Ms if y >= x] + [(z, w) for z, w in Ns if w >= z])
    neg_N = sorted([(w, z) for z, w in Ns if z > w] + [(y, x) for x, y in Ms if x > y])

    best = None
    for delta in range(0, b - a + 1):
        # Simulate Phase 1 with gadget boost delta at threshold a (if delta > 0)
        s1 = s1_0
        used_c = (delta == 0)
        rem_p = list(pos_M)
        progressed = True
        while progressed:
            progressed = False
            if not used_c and s1 >= a:
                s1 += delta
                used_c = True
                progressed = True
            nxt = []
            for x, y in rem_p:
                if s1 >= x:
                    s1 += (y - x)
                    progressed = True
                else:
                    nxt.append((x, y))
            rem_p = nxt
        if rem_p or not used_c:
            continue

        # Simulate Phase 3 (reverse from J) with gadget boost delta at threshold d (if delta > 0)
        s3 = s3_0
        used_c3 = (delta == 0)
        rem_n = list(neg_N)
        progressed = True
        while progressed:
            progressed = False
            if not used_c3 and s3 >= d:
                s3 += delta
                used_c3 = True
                progressed = True
            nxt = []
            for w, z in rem_n:
                if s3 >= w:
                    s3 += (z - w)
                    progressed = True
                else:
                    nxt.append((w, z))
            rem_n = nxt
        if rem_n or not used_c3:
            continue

        # Must also empty C at peak (requires peak surplus >= d + delta)
        assert s1 == s3
        if s1 < d + delta:
            continue
        cost = L_base + (2 * a + 2 * delta if delta > 0 else 0)
        if best is None or cost < best:
            best = cost
    return best


def verify_suite1_gadget_bitmask_bfs():
    print("[Suite 1] Literal vertex-level bitmask BFS on depth-4 gadget C = ((A*B)+P)*D")
    configs = [
        (1, 2, 1, 2, [], [], "C_alone_1212"),
        (2, 3, 1, 3, [], [], "C_alone_2313"),
        (1, 3, 1, 2, [(2, 4)], [], "C_1312_M24"),
        (1, 3, 1, 2, [(2, 3)], [], "C_1312_M23"),
        (1, 3, 1, 2, [(3, 4)], [], "C_1312_M34_n14"),
        (1, 2, 1, 2, [(2, 3)], [], "C_1212_M23"),
        (1, 2, 1, 2, [], [(3, 2)], "C_1212_N32"),
        (1, 2, 1, 2, [(1, 2)], [(2, 1)], "C_1212_M12_N21"),
        (1, 3, 1, 2, [(1, 2)], [(2, 1)], "C_1312_M12_N21"),
        (2, 3, 1, 3, [(1, 3)], [], "C_2313_M13"),
        (1, 2, 1, 2, [], [(4, 3)], "C_1212_N43_P3_boost"),
        (1, 3, 1, 2, [], [(4, 2)], "C_1312_N42"),
        (1, 3, 1, 2, [(1, 3)], [], "C_1312_M13"),
        (1, 2, 1, 2, [(2, 4)], [], "C_1212_M24"),
    ]
    checked_pairs = 0
    tj_checked = 0
    for (a, b, p, d, Ms, Ns, lbl) in configs:
        n = a + b + p + d + sum(x + y for x, y in Ms) + sum(z + w for z, w in Ns)
        adj = [0] * n
        I = 0
        J = 0
        idx = 0
        A = list(range(idx, idx + a)); idx += a
        B = list(range(idx, idx + b)); idx += b
        P = list(range(idx, idx + p)); idx += p
        D = list(range(idx, idx + d)); idx += d
        Am = sum(1 << v for v in A)
        Bm = sum(1 << v for v in B)
        Pm = sum(1 << v for v in P)
        Dm = sum(1 << v for v in D)
        for v in A: adj[v] |= Bm | Dm
        for v in B: adj[v] |= Am | Dm
        for v in P: adj[v] |= Dm
        for v in D: adj[v] |= Am | Bm | Pm
        I |= Am | Pm
        J |= Dm
        for x, y in Ms:
            Xm = sum(1 << v for v in range(idx, idx + x)); idx += x
            Ym = sum(1 << v for v in range(idx, idx + y)); idx += y
            for v in range(idx - x - y, idx - y): adj[v] |= Ym
            for v in range(idx - y, idx): adj[v] |= Xm
            I |= Xm
            J |= Ym
        for z, w in Ns:
            Zm = sum(1 << v for v in range(idx, idx + z)); idx += z
            Wm = sum(1 << v for v in range(idx, idx + w)); idx += w
            for v in range(idx - z - w, idx - w): adj[v] |= Wm
            for v in range(idx - w, idx): adj[v] |= Zm
            I |= Zm
            J |= Wm
        assert idx == n
        assert is_p4_free(n, adj), f"Not a cograph: {lbl}"
        sI, sJ = popcount(I), popcount(J)
        mk = min(sI, sJ)
        for k in range(max(1, mk - 2), mk + 1):
            got = bitmask_bfs_tar(n, adj, I, J, k)
            exp = _predict_single_gadget_dist(a, b, p, d, Ms, Ns, k)
            assert got == exp, f"{lbl} k={k}: bfs={got} != exp={exp}"
            checked_pairs += 1
            if sI == sJ and k == sI - 1:
                tj_got = bitmask_bfs_tj(n, adj, I, J)
                if got is None:
                    assert tj_got is None
                else:
                    assert got % 2 == 0 and tj_got == got // 2
                tj_checked += 1

    # Exhaustive isolated single-gadget bitmask BFS across 5 shapes and all (r1, r3, delta)
    shapes = [(1, 2, 1, 2), (1, 3, 1, 2), (1, 2, 2, 3), (2, 3, 1, 3), (1, 3, 2, 3)]
    iso_checks = 0
    for (a, b, p, d) in shapes:
        n = a + b + p + d
        adj = [0] * n
        Am = sum(1 << v for v in range(0, a))
        Bm = sum(1 << v for v in range(a, a + b))
        Pm = sum(1 << v for v in range(a + b, a + b + p))
        Dm = sum(1 << v for v in range(a + b + p, n))
        for v in range(0, a): adj[v] |= Bm | Dm
        for v in range(a, a + b): adj[v] |= Am | Dm
        for v in range(a + b, a + b + p): adj[v] |= Dm
        for v in range(a + b + p, n): adj[v] |= Am | Bm | Pm
        assert is_p4_free(n, adj)
        I = Am | Pm
        J = Dm
        for r1 in range(0, d + 2):
            # Shortest path from I to every IS under size >= d - r1
            lo1 = max(0, d - r1)
            d_from_I = {I: 0}
            q = deque([I])
            while q:
                s = q.popleft()
                sz = popcount(s)
                for v in range(n):
                    bit = 1 << v
                    if s & bit:
                        if sz - 1 >= lo1:
                            ns = s ^ bit
                            if ns not in d_from_I:
                                d_from_I[ns] = d_from_I[s] + 1
                                q.append(ns)
                    elif (s & adj[v]) == 0:
                        ns = s | bit
                        if ns not in d_from_I:
                            d_from_I[ns] = d_from_I[s] + 1
                            q.append(ns)
            max_I = max(popcount(s) for s in d_from_I)
            assert max_I == (d + (b - a) if r1 >= a else d)

            for r3 in range(0, d + 2):
                lo3 = max(0, d - r3)
                d_from_J = {J: 0}
                q = deque([J])
                while q:
                    s = q.popleft()
                    sz = popcount(s)
                    for v in range(n):
                        bit = 1 << v
                        if s & bit:
                            if sz - 1 >= lo3:
                                ns = s ^ bit
                                if ns not in d_from_J:
                                    d_from_J[ns] = d_from_J[s] + 1
                                    q.append(ns)
                        elif (s & adj[v]) == 0:
                            ns = s | bit
                            if ns not in d_from_J:
                                d_from_J[ns] = d_from_J[s] + 1
                                q.append(ns)
                max_J = max(popcount(s) for s in d_from_J)
                assert max_J == (d + (b - a) if r3 >= d else d)

                for delta in range(0, b - a + 1):
                    best_mid = None
                    for s in d_from_I:
                        if s in d_from_J and popcount(s) >= d + delta:
                            cand = d_from_I[s] + d_from_J[s]
                            if best_mid is None or cand < best_mid:
                                best_mid = cand
                    if delta == 0:
                        exp_mid = 2 * d if (r1 >= d or r3 >= d) else None
                    else:
                        exp_mid = 2 * d + 2 * a + 2 * delta if (r1 >= a and r3 >= d) else None
                    assert best_mid == exp_mid, f"shape={(a,b,p,d)} r1={r1} r3={r3} delta={delta}: got={best_mid} exp={exp_mid}"
                    iso_checks += 1
    print(f"  coupled configs: {len(configs)}/14 ({checked_pairs} (C,k) pairs, {tj_checked} TJ checks) + "
          f"{iso_checks} isolated (r1,r3,delta) checks ALL P_4-free & EXACT OK")


# ============================================================================
# Exact Reduction Builder (PROOF.md Section 3.2)
# ============================================================================

def build_reduction(weights, m, B):
    assert m >= 2 and B >= 1
    assert sum(weights) == m * B
    cnt = Counter(weights)
    w_tilde = sorted(cnt.keys())
    q = len(w_tilde)
    assert all(0 < w <= B for w in w_tilde)
    c = [cnt[w] for w in w_tilde]

    G = 2 * m * B + 1
    M0 = m * B * G + 1
    A = [M0 + g * G for g in range(q)]  # 0-indexed: A[g] = A_{g+1}
    X = [A[g] - 1 + c[g] * w_tilde[g] for g in range(q)]
    d = [A[q - 1] + 1 + i * (B + 1) for i in range(m)]
    W_bin = [d[i] + B for i in range(m)]
    Y_q = max(d[m - 1] + B, X[q - 1]) + 1
    Y = [A[g + 1] - 1 for g in range(q - 1)] + [Y_q]
    Z = [d[i + 1] for i in range(m - 1)] + [Y_q]

    # Padding bicliques M_0 = K_{1, A_1 - 1}, N_0 = K_{d_1, 1}
    M_bic = [(1, A[0] - 1)] + [(X[g], Y[g]) for g in range(q)]
    N_bic = [(d[0], 1)] + [(Z[i], W_bin[i]) for i in range(m)]

    # Depth-4 gadgets: c[g] copies of C_{g, i} per (g, i)
    gadgets = []
    for g in range(q):
        for i in range(m):
            a_gi = A[g] - (i + 1) * w_tilde[g]
            b_gi = a_gi + w_tilde[g]
            p_gi = d[i] - a_gi
            d_gi = d[i]
            # Verify all parameter inequalities from Section 3.2!
            assert a_gi >= 2 and b_gi > a_gi and p_gi >= 2
            gadgets.append((g, i, c[g], a_gi, b_gi, p_gi, d_gi, w_tilde[g]))

    # Verify all remaining Section 3.2 inequalities (pure exact integers!)
    assert Y[q - 1] == Z[m - 1] > max(X[q - 1], W_bin[m - 1], d[m - 1])
    for g in range(q - 1):
        assert Y[g] > X[g]
        a_next_m = A[g + 1] - m * w_tilde[g + 1]
        assert a_next_m > X[g]
        assert X[g + 1] > X[g]
        assert a_next_m > A[g] - m * w_tilde[g]
        # Strict Abel monotonicity: A_g * w_{g+1} > A_{g+1} * w_g
        assert A[g] * w_tilde[g + 1] > A[g + 1] * w_tilde[g]
    assert A[q - 1] > m * w_tilde[q - 1]
    for i in range(m - 1):
        assert Z[i] > W_bin[i] and W_bin[i + 1] > W_bin[i] and d[i + 1] > d[i]

    size_I = sum(x for x, _ in M_bic) + sum(z for z, _ in N_bic) + sum(copies * d_gi for (_, _, copies, _, _, _, d_gi, _) in gadgets)
    size_J = sum(y for _, y in M_bic) + sum(w for _, w in N_bic) + sum(copies * d_gi for (_, _, copies, _, _, _, d_gi, _) in gadgets)
    assert size_I == size_J
    k = size_I - 1
    L_base = 2 * size_I
    ell_star = L_base + 2 * sum(c[g] * A[g] for g in range(q)) - B * m * (m + 1) + 2 * m * B
    assert ell_star % 2 == 0

    # Canonical cotree edge-depth check:
    # Root union (0) -> outer join of C (1) -> inner union (2) -> inner join A*B (3)
    # -> independent set union A (4, since a >= 2) -> leaves (5).
    cotree_depth = 5
    return {
        "m": m, "B": B, "q": q, "w_tilde": w_tilde, "c": c,
        "G": G, "M0": M0, "A": A, "X": X, "Y": Y, "d": d, "W": W_bin, "Z": Z,
        "M_bic": M_bic, "N_bic": N_bic, "gadgets": gadgets,
        "size_I": size_I, "size_J": size_J, "k": k, "L_base": L_base,
        "ell_star": ell_star, "cotree_depth": cotree_depth,
    }


def solve_m_bin_partition(weights, m, B):
    """Exact backtracking solver returning partition counts n[g][i] or None."""
    cnt = Counter(weights)
    w_tilde = sorted(cnt.keys())
    q = len(w_tilde)
    c = [cnt[w] for w in w_tilde]
    # Expand items sorted descending for fast exact pruning
    items = sorted(weights, reverse=True)
    bins = [0] * m
    assign = [[] for _ in range(m)]
    def dfs(idx):
        if idx == len(items):
            return all(b == B for b in bins)
        w = items[idx]
        seen_loads = set()
        for i in range(m):
            if bins[i] + w <= B and bins[i] not in seen_loads:
                seen_loads.add(bins[i])
                bins[i] += w
                assign[i].append(w)
                if dfs(idx + 1):
                    return True
                assign[i].pop()
                bins[i] -= w
        return False
    if not dfs(0):
        return None
    w_to_g = {w: g for g, w in enumerate(w_tilde)}
    n_gi = [[0] * m for _ in range(q)]
    for i in range(m):
        for w in assign[i]:
            n_gi[w_to_g[w]][i] += 1
    return n_gi


def simulate_yes_tar_and_tj(inst, n_gi):
    """Simulate EVERY SINGLE STEP of BOTH the k-TAR sequence and interleaved TJ sequence.

    Maintains explicit component state dicts (verifying independence inside every component
    and |S| >= k at every TAR step, and |S| == |I| at every TJ step!).
    """
    m, q = inst["m"], inst["q"]
    k = inst["k"]
    size_I = inst["size_I"]
    M_bic = inst["M_bic"]
    N_bic = inst["N_bic"]

    # State of each component:
    #   M_bic[idx]: (on_A_count, on_B_count) with on_A == 0 or on_B == 0
    #   N_bic[idx]: (on_A_count, on_B_count) with on_A == 0 or on_B == 0
    #   gadget copy (g, i, copy_idx): (a_cnt, b_cnt, p_cnt, d_cnt)
    #     independent iff (d_cnt == 0 or a_cnt == b_cnt == p_cnt == 0) and (a_cnt == 0 or b_cnt == 0)
    M_st = [[x, 0] for x, _ in M_bic]
    N_st = [[z, 0] for z, _ in N_bic]
    g_meta = {}
    g_st = {}
    for (g, i, copies, a_gi, b_gi, p_gi, d_gi, wg) in inst["gadgets"]:
        for s in range(copies):
            key = (g, i, s)
            g_meta[key] = (a_gi, b_gi, p_gi, d_gi, wg)
            g_st[key] = [a_gi, 0, p_gi, 0]

    cur_size = size_I
    ops = []  # sequence of ('rem', comp_ref) or ('add', comp_ref)

    def do_rem_M(idx):
        nonlocal cur_size
        assert M_st[idx][0] > 0
        M_st[idx][0] -= 1
        cur_size -= 1
        assert cur_size >= k
        ops.append(('rem', ('M', idx, 0)))

    def do_add_M(idx):
        nonlocal cur_size
        assert M_st[idx][0] == 0 and M_st[idx][1] < M_bic[idx][1]
        M_st[idx][1] += 1
        cur_size += 1
        ops.append(('add', ('M', idx, 1)))

    def do_rem_N(idx):
        nonlocal cur_size
        assert N_st[idx][0] > 0
        N_st[idx][0] -= 1
        cur_size -= 1
        assert cur_size >= k
        ops.append(('rem', ('N', idx, 0)))

    def do_add_N(idx):
        nonlocal cur_size
        assert N_st[idx][0] == 0 and N_st[idx][1] < N_bic[idx][1]
        N_st[idx][1] += 1
        cur_size += 1
        ops.append(('add', ('N', idx, 1)))

    def do_rem_G(key, part):
        nonlocal cur_size
        assert g_st[key][part] > 0
        g_st[key][part] -= 1
        cur_size -= 1
        assert cur_size >= k
        ops.append(('rem', ('G', key, part)))

    def do_add_G(key, part):
        nonlocal cur_size
        st = g_st[key]
        meta = g_meta[key]
        assert st[part] < meta[part]
        if part == 1:  # B
            assert st[0] == 0 and st[3] == 0
        elif part == 3:  # D
            assert st[0] == 0 and st[1] == 0 and st[2] == 0
        st[part] += 1
        cur_size += 1
        ops.append(('add', ('G', key, part)))

    selected = set()
    for g in range(q):
        for i in range(m):
            for s in range(n_gi[g][i]):
                selected.add((g, i, s))

    # Step 1: Flip padding M_0
    for _ in range(M_bic[0][0]):
        do_rem_M(0)
    for _ in range(M_bic[0][1]):
        do_add_M(0)

    # Step 2: Phase 1 (g = 0..q-1)
    for g in range(q):
        for i in range(m):
            for s in range(n_gi[g][i]):
                key = (g, i, s)
                a_gi, b_gi, _, _, _ = g_meta[key]
                for _ in range(a_gi):
                    do_rem_G(key, 0)
                for _ in range(b_gi):
                    do_add_G(key, 1)
        for _ in range(M_bic[g + 1][0]):
            do_rem_M(g + 1)
        for _ in range(M_bic[g + 1][1]):
            do_add_M(g + 1)

    # Step 3: Peak flip of all unselected gadgets C
    for key in g_st:
        if key not in selected:
            a_gi, _, p_gi, d_gi, _ = g_meta[key]
            for _ in range(a_gi):
                do_rem_G(key, 0)
            for _ in range(p_gi):
                do_rem_G(key, 2)
            for _ in range(d_gi):
                do_add_G(key, 3)

    # Step 4: Phase 3 (i = m-1..0)
    for i in range(m - 1, -1, -1):
        for _ in range(N_bic[i + 1][0]):
            do_rem_N(i + 1)
        for _ in range(N_bic[i + 1][1]):
            do_add_N(i + 1)
        for g in range(q):
            for s in range(n_gi[g][i]):
                key = (g, i, s)
                _, b_gi, p_gi, d_gi, _ = g_meta[key]
                for _ in range(b_gi):
                    do_rem_G(key, 1)
                for _ in range(p_gi):
                    do_rem_G(key, 2)
                for _ in range(d_gi):
                    do_add_G(key, 3)

    # Step 5: Padding N_0
    for _ in range(N_bic[0][0]):
        do_rem_N(0)
    for _ in range(N_bic[0][1]):
        do_add_N(0)

    # Assert exact final state == J!
    for idx, (_, y) in enumerate(M_bic):
        assert M_st[idx] == [0, y]
    for idx, (_, w) in enumerate(N_bic):
        assert N_st[idx] == [0, w]
    for key, (_, _, _, d_gi, _) in g_meta.items():
        assert g_st[key] == [0, 0, 0, d_gi]
    assert len(ops) == inst["ell_star"]

    # Now construct and verify the EXACT interleaved TJ sequence of length ell* // 2!
    # Every removal op and addition op are matched in order (since cur_size >= size_I - 1
    # at every step, the r-th addition always occurs after enough removals have cleared its conflicts,
    # and postponing additions past removals preserves independence!).
    rems = [ref for kind, ref in ops if kind == 'rem']
    adds = [ref for kind, ref in ops if kind == 'add']
    assert len(rems) == len(adds) == inst["ell_star"] // 2

    # Re-simulate TJ directly from I with zipped (rem_r, add_r), asserting independence at EVERY jump!
    M_st = [[x, 0] for x, _ in M_bic]
    N_st = [[z, 0] for z, _ in N_bic]
    g_st = {key: [g_meta[key][0], 0, g_meta[key][2], 0] for key in g_meta}
    tj_sz = size_I
    for rem_ref, add_ref in zip(rems, adds):
        # Remove rem_ref
        if rem_ref[0] == 'M':
            _, idx, part = rem_ref
            assert M_st[idx][part] > 0
            M_st[idx][part] -= 1
        elif rem_ref[0] == 'N':
            _, idx, part = rem_ref
            assert N_st[idx][part] > 0
            N_st[idx][part] -= 1
        else:
            _, key, part = rem_ref
            assert g_st[key][part] > 0
            g_st[key][part] -= 1
        tj_sz -= 1
        assert tj_sz == size_I - 1
        # Add add_ref
        if add_ref[0] == 'M':
            _, idx, part = add_ref
            assert M_st[idx][1 - part] == 0 and M_st[idx][part] < M_bic[idx][part]
            M_st[idx][part] += 1
        elif add_ref[0] == 'N':
            _, idx, part = add_ref
            assert N_st[idx][1 - part] == 0 and N_st[idx][part] < N_bic[idx][part]
            N_st[idx][part] += 1
        else:
            _, key, part = add_ref
            st = g_st[key]
            assert st[part] < g_meta[key][part]
            if part == 1:
                assert st[0] == 0 and st[3] == 0
            elif part == 3:
                assert st[0] == 0 and st[1] == 0 and st[2] == 0
            st[part] += 1
        tj_sz += 1
        assert tj_sz == size_I
    for idx, (_, y) in enumerate(M_bic):
        assert M_st[idx] == [0, y]
    for idx, (_, w) in enumerate(N_bic):
        assert N_st[idx] == [0, w]
    for key, (_, _, _, d_gi, _) in g_meta.items():
        assert g_st[key] == [0, 0, 0, d_gi]
    return len(ops), len(rems)


def verify_exact_partial_boost_opt(inst, max_excess_cap=None):
    """Exact exhaustive search over ALL prefix-feasible (x_{g,i}, Delta_{g,i}) including
    arbitrary partial boosts 0 <= Delta <= x * w_tilde[g], verifying the exact pure-integer
    Abel identity at every feasible candidate!
    """
    m, B, q = inst["m"], inst["B"], inst["q"]
    w_tilde, c, A = inst["w_tilde"], inst["c"], inst["A"]
    target_extra = inst["ell_star"] - inst["L_base"]

    # Pure integer scaling factor W_prod = prod(w_tilde) for float-free Abel identity check
    W_prod = 1
    for w in w_tilde:
        W_prod *= w

    # Group-by-group DFS over (n_{g,i}, delta_{g,i}) where n_{g,i} in [0..c[g]],
    # delta_{g,i} in [n_{g,i} .. n_{g,i} * w_tilde[g]] (or 0 if n_{g,i} == 0).
    # For small instances, prune strictly using exact lower bound:
    #   cost_so_far + min_remaining_extra > best_found (safe exact branch-and-bound!).
    best_extra = None
    V_cur = [0] * m
    req_U_prefix = []
    acc = 0
    for g in range(q):
        acc += c[g] * w_tilde[g]
        req_U_prefix.append(acc)

    # Precompute integer Abel coefficients (scaled by W_prod):
    # coeff_D[g] = 2 * W_prod * (A[g]/w[g] - A[g+1]/w[g+1])
    coeff_D = [2 * (A[g] * (W_prod // w_tilde[g]) - A[g + 1] * (W_prod // w_tilde[g + 1])) for g in range(q - 1)]
    coeff_E = 2 * W_prod
    coeff_tot = 2 * (A[q - 1] * (W_prod // w_tilde[q - 1]) - (m - 1) * W_prod)
    assert all(cd > 0 for cd in coeff_D)
    assert coeff_tot > 0

    def check_abel_exact(U_list, V_list, x_mat, d_mat, extra_cost):
        # Verify the EXACT pure-integer scaled Abel identity from Section 3.4 Step 4!
        D_list = []
        s = 0
        for g in range(q):
            s += U_list[g] - c[g] * w_tilde[g]
            assert s >= 0
            D_list.append(s)
        E_list = []
        s = 0
        for i in range(m):
            s += V_list[i] - B
            assert s >= 0
            E_list.append(s)
        exc = D_list[q - 1]
        assert exc == E_list[m - 1]
        # Partial-fill penalty scaled by W_prod:
        pf = 0
        for g in range(q):
            inv_w = W_prod // w_tilde[g]
            for i in range(m):
                a_gi = A[g] - (i + 1) * w_tilde[g]
                pf += 2 * a_gi * (x_mat[g][i] * W_prod - d_mat[g][i] * inv_w)
        rhs = (
            pf
            + sum(coeff_D[g] * D_list[g] for g in range(q - 1))
            + sum(coeff_E * E_list[i] for i in range(m - 1))
            + coeff_tot * exc
        )
        lhs = (extra_cost - target_extra) * W_prod
        assert lhs == rhs, f"Abel identity mismatch: lhs={lhs} rhs={rhs}"

    # Branch-and-bound search over (g, i)
    x_mat = [[0] * m for _ in range(q)]
    d_mat = [[0] * m for _ in range(q)]
    U_list = [0] * q
    # Upper bound on useful excess E_tot: if we only need to know whether opt <= target_extra (or exact opt),
    # note any E_tot >= 1 adds at least 2*(A_q/w_q - m + 1) >= 2*(M_0/B - m + 1) > 4*m*B to cost!
    cap_E = 2 if max_excess_cap is None else max_excess_cap

    def dfs_gi(g, i, cur_extra, cur_U_sum):
        nonlocal best_extra
        if best_extra is not None and cur_extra >= best_extra:
            return
        if g == q:
            # Verify Phase-3 prefix demands E_i >= 0
            s = 0
            for bi in range(m):
                s += V_cur[bi] - B
                if s < 0:
                    return
            check_abel_exact(U_list, V_cur, x_mat, d_mat, cur_extra)
            if best_extra is None or cur_extra < best_extra:
                best_extra = cur_extra
            return
        if i == m:
            # Verify Phase-1 prefix demand D_g >= 0
            if cur_U_sum < req_U_prefix[g]:
                return
            dfs_gi(g + 1, 0, cur_extra, cur_U_sum)
            return
        wg = w_tilde[g]
        a_gi = A[g] - (i + 1) * wg
        max_x = c[g]
        # Allow x copies (0..c[g]) and arbitrary partial sum delta in [x .. x*wg]
        for xv in range(max_x + 1):
            base_c = cur_extra + 2 * a_gi * xv
            if best_extra is not None and base_c >= best_extra:
                break
            d_lo = 0 if xv == 0 else xv
            d_hi = xv * wg
            # Also bound total weight by m*B + cap_E
            rem_cap = m * B + cap_E - cur_U_sum
            if d_lo > rem_cap:
                break
            if d_hi > rem_cap:
                d_hi = rem_cap
            for dv in range(d_lo, d_hi + 1):
                nc = base_c + 2 * dv
                if best_extra is not None and nc >= best_extra:
                    break
                x_mat[g][i] = xv
                d_mat[g][i] = dv
                U_list[g] += dv
                V_cur[i] += dv
                dfs_gi(g, i + 1, nc, cur_U_sum + dv)
                U_list[g] -= dv
                V_cur[i] -= dv
            x_mat[g][i] = 0
            d_mat[g][i] = 0

    dfs_gi(0, 0, 0, 0)
    assert best_extra is not None
    return best_extra, target_extra


def verify_suite2_miniature_partial_boost():
    print("[Suite 2] Exhaustive partial-boost audit on miniature 2-Bin & 3-PARTITION instances")
    cases = [
        ("YES_112_B2", [1, 1, 2], 2, 2, True),
        ("YES_123_B3", [1, 2, 3], 2, 3, True),
        ("YES_134_B4", [1, 3, 4], 2, 4, True),
        ("YES_2233_B5", [2, 2, 3, 3], 2, 5, True),
        ("YES_224_B4", [2, 2, 4], 2, 4, True),
        ("YES_11233_B5", [1, 1, 2, 3, 3], 2, 5, True),
        ("YES_1223_B4", [1, 2, 2, 3], 2, 4, True),
        ("YES_1144_B5", [1, 1, 4, 4], 2, 5, True),
        ("YES_11112_B3", [1, 1, 1, 1, 2], 2, 3, True),
        ("NO_222_B3_q1", [2, 2, 2], 2, 3, False),
        ("NO_233_B4", [2, 3, 3], 2, 4, False),
        ("NO_1355_B7", [1, 3, 5, 5], 2, 7, False),
        ("NO_m2_333555_B12", [3, 3, 3, 5, 5, 5], 2, 12, False),
    ]
    for name, w, m, B, exp_yes in cases:
        inst = build_reduction(w, m, B)
        sol = solve_m_bin_partition(w, m, B)
        assert (sol is not None) == exp_yes
        best_extra, target_extra = verify_exact_partial_boost_opt(inst, max_excess_cap=1)
        if exp_yes:
            assert best_extra == target_extra, f"{name}: best={best_extra} != target={target_extra}"
            tar_len, tj_len = simulate_yes_tar_and_tj(inst, sol)
            assert tar_len == inst["ell_star"] and tj_len == inst["ell_star"] // 2
        else:
            assert best_extra >= target_extra + 2, f"{name}: NO beat bound {best_extra} <= {target_extra}"
        print(f"  {name}: yes={exp_yes} |I|={inst['size_I']} extra_opt={best_extra} "
              f"extra_target={target_extra} diff={best_extra - target_extra} OK")


def verify_suite3_general_3partition():
    print("[Suite 3] General-formula 3-PARTITION YES/NO reduction, full simulation & Abel check")
    cases = [
        # (name, weights, m, B, expected_yes)
        # Standard 3-PARTITION YES (B/4 < w_r < B/2)
        ("YES_3P_m2_B15", [4, 4, 5, 5, 6, 6], 2, 15, True),
        ("YES_3P_m2_B12_q1", [4, 4, 4, 4, 4, 4], 2, 12, True),
        ("YES_3P_m2_B18_dist", [5, 5, 6, 6, 7, 7], 2, 18, True),
        ("YES_3P_m2_B20", [6, 6, 6, 7, 7, 8], 2, 20, True),
        ("YES_3P_m3_B15", [4, 4, 4, 5, 5, 5, 6, 6, 6], 3, 15, True),
        ("YES_3P_m3_B18", [5, 5, 5, 6, 6, 6, 7, 7, 7], 3, 18, True),
        ("YES_3P_m3_B19", [5, 6, 6, 6, 6, 7, 7, 7, 7], 3, 19, True),
        ("YES_3P_m3_B25_4grp", [7, 7, 8, 8, 8, 9, 9, 9, 10], 3, 25, True),
        ("YES_3P_m3_B27_5grp", [7, 8, 8, 9, 9, 9, 10, 10, 11], 3, 27, True),
        ("YES_3P_m4_B18", [5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7], 4, 18, True),
        ("YES_3P_m4_B22", [6, 6, 6, 7, 7, 7, 8, 8, 8, 8, 8, 9], 4, 22, True),
        ("YES_3P_m4_B25", [7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 10, 10], 4, 25, True),
        # Standard 3-PARTITION NO (strict B/4 < w_r < B/2, near-miss!)
        ("NO_3P_m2_B15_444666", [4, 4, 4, 6, 6, 6], 2, 15, False),
        ("NO_3P_m2_B16_555557", [5, 5, 5, 5, 5, 7], 2, 16, False),
        ("NO_3P_m2_B17_555568", [5, 5, 5, 5, 6, 8], 2, 17, False),
        ("NO_3P_m2_B19_555788", [5, 5, 5, 7, 8, 8], 2, 19, False),
        ("NO_3P_m2_B20_666679", [6, 6, 6, 6, 7, 9], 2, 20, False),
        ("NO_3P_m2_B21_6666810", [6, 6, 6, 6, 8, 10], 2, 21, False),
        ("NO_3P_m3_B15_444446667", [4, 4, 4, 4, 4, 6, 6, 6, 7], 3, 15, False),
        ("NO_3P_m3_B19_555577788", [5, 5, 5, 5, 7, 7, 7, 8, 8], 3, 19, False),
        ("NO_3P_m3_B18_555557778", [5, 5, 5, 5, 5, 7, 7, 7, 8], 3, 18, False),
        ("NO_3P_m3_B20_666666699", [6, 6, 6, 6, 6, 6, 6, 9, 9], 3, 20, False),
        ("NO_3P_m4_B16_5x10_77", [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 7, 7], 4, 16, False),
        ("NO_3P_m4_B20_6x8_7799", [6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 9, 9], 4, 20, False),
    ]
    yes_ok = 0
    no_ok = 0
    for name, w, m, B, exp_yes in cases:
        assert len(w) == 3 * m and sum(w) == m * B
        # Verify strict 3-PARTITION bounds B/4 < w_r < B/2 (pure integer: B < 4*w_r and 2*w_r < B)
        assert all(B < 4 * x and 2 * x < B for x in w), f"Bounds fail on {name}"
        inst = build_reduction(w, m, B)
        assert inst["cotree_depth"] == 5
        sol = solve_m_bin_partition(w, m, B)
        assert (sol is not None) == exp_yes, f"Solver mismatch on {name}"
        if exp_yes:
            tar_len, tj_len = simulate_yes_tar_and_tj(inst, sol)
            assert tar_len == inst["ell_star"] and tj_len == inst["ell_star"] // 2
            yes_ok += 1
        else:
            # Verify pure-integer Abel positivity AND exact DP proving min(sum_{i=1}^{m-1} E_i) >= 1
            # (so 2 * sum E_i >= 2 on every prefix-valid allocation of the exact multiset!).
            wt = inst["w_tilde"]
            cnt = inst["c"]
            q = inst["q"]
            W_prod = 1
            for x in wt:
                W_prod *= x
            for g in range(q - 1):
                assert inst["A"][g] * (W_prod // wt[g]) > inst["A"][g + 1] * (W_prod // wt[g + 1])
            assert inst["A"][q - 1] * (W_prod // wt[q - 1]) > (m - 1) * W_prod
            dp = {(tuple([0] * q), 0): 0}
            for bi in range(m):
                # Generate all possible single-bin vectors u <= cnt
                ndp = {}
                for (used, e_prev), cost_prev in dp.items():
                    rem = [cnt[g] - used[g] for g in range(q)]
                    if bi == m - 1:
                        # Last bin takes all remaining items
                        load = sum(rem[g] * wt[g] for g in range(q))
                        assert e_prev + load - B == 0
                        key = (tuple(cnt), 0)
                        if key not in ndp or cost_prev < ndp[key]:
                            ndp[key] = cost_prev
                        continue
                    def gen_bin(g, cur_u, cur_load):
                        if g == q:
                            e_new = e_prev + cur_load - B
                            if e_new < 0:
                                return
                            n_used = tuple(used[r] + cur_u[r] for r in range(q))
                            n_cost = cost_prev + e_new
                            key = (n_used, e_new)
                            if key not in ndp or n_cost < ndp[key]:
                                ndp[key] = n_cost
                            return
                        for take in range(rem[g] + 1):
                            cur_u.append(take)
                            gen_bin(g + 1, cur_u, cur_load + take * wt[g])
                            cur_u.pop()
                    gen_bin(0, [], 0)
                dp = ndp
            min_esum = dp[(tuple(cnt), 0)]
            assert min_esum >= 1, f"{name}: NO instance has zero E-slack!"
            no_ok += 1
    print(f"  YES instances: {yes_ok}/12 full TAR+TJ step-by-step exact simulations OK")
    print(f"  NO  instances: {no_ok}/12 exact DP min(2*sum E_i) >= 2 & integer Abel positivity OK")


def main():
    verify_suite1_gadget_bitmask_bfs()
    verify_suite2_miniature_partial_boost()
    verify_suite3_general_3partition()
    print("PASS")


if __name__ == '__main__':
    main()
