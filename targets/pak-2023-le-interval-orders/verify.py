"""Pure-integer verification suite for targets/pak-2023-le-interval-orders/PROOF.md.

Verifies every lemma, identity, reduction step, edge case, and bonus theorem
in PROOF.md using only Python standard library integer arithmetic (zero floats,
zero complex numbers, zero ast.Div).
"""
import ast
import collections
import itertools
import math
import pathlib
import random


# ---------------------------------------------------------------------------
# Basic exact integer utilities
# ---------------------------------------------------------------------------

def rising(x, k):
    """Exact rising factorial x*(x+1)*...*(x+k-1) for integers x, k >= 0."""
    res = 1
    for i in range(k):
        res *= (x + i)
    return res


def exact_permanent_ryser(mat):
    """Exact permanent of an n x n integer matrix via Ryser's formula (pure int)."""
    n = len(mat)
    if n == 0:
        return 1
    total = 0
    row_sums = [0] * n
    # Gray-code subset traversal over 1..(2^n - 1)
    prev_gray = 0
    popcount = 0
    for step in range(1, 1 << n):
        gray = step ^ (step >> 1)
        diff = gray ^ prev_gray
        col = diff.bit_length() - 1
        if gray & diff:
            popcount += 1
            for r in range(n):
                row_sums[r] += mat[r][col]
        else:
            popcount -= 1
            for r in range(n):
                row_sums[r] -= mat[r][col]
        prod = 1
        for r in range(n):
            prod *= row_sums[r]
            if prod == 0:
                break
        if (n - popcount) & 1:
            total -= prod
        else:
            total += prod
        prev_gray = gray
    return total


def convex_intervals_to_matrix(intervals, K):
    """Convert K intervals [(l_i, r_i)] over {0..K-1} to K x K 0-1 matrix."""
    mat = [[0] * K for _ in range(K)]
    for i, (l, r) in enumerate(intervals):
        assert 0 <= l <= r < K
        for j in range(l, r + 1):
            mat[i][j] = 1
    return mat


def exact_le_dag(n, prec):
    """Exact #LE of a poset on {0..n-1} via bitmask DP over order ideals.

    prec[y] is the bitmask of elements x with x < y.
    """
    dp = [0] * (1 << n)
    dp[0] = 1
    for mask in range(1 << n):
        val = dp[mask]
        if val == 0:
            continue
        for y in range(n):
            bit = 1 << y
            if not (mask & bit) and (prec[y] & mask) == prec[y]:
                dp[mask | bit] += val
    return dp[(1 << n) - 1]


# ---------------------------------------------------------------------------
# Lemma 1: Valiant 0-1 permanent -> simple balanced deg<=3 bipartite -> orientations
# ---------------------------------------------------------------------------

def reduce_to_deg3_bipartite(mat):
    """Parsimoniously reduce N x N 0-1 matrix to simple balanced bipartite G with Delta(G) <= 3.

    Returns (L_size, R_size, edges) where L = {0..L_size-1}, R = {0..R_size-1},
    edges is list of (u, v) with u in L, v in R. Returns None if isolated vertex exists.
    """
    n = len(mat)
    adj_L = [set() for _ in range(n)]
    adj_R = [set() for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if mat[u][v]:
                adj_L[u].add(v)
                adj_R[v].add(u)
    if any(len(s) == 0 for s in adj_L) or any(len(s) == 0 for s in adj_R):
        return None

    changed = True
    while changed:
        changed = False
        # Split any left vertex of degree >= 4
        for u in range(len(adj_L)):
            if len(adj_L[u]) >= 4:
                nbs = sorted(adj_L[u])
                n1 = nbs[:2]
                n2 = nbs[2:]
                u2 = len(adj_L)
                m = len(adj_R)
                adj_L.append(set())
                adj_R.append(set())
                # Keep n1 on u, move n2 to u2
                adj_L[u] = set(n1)
                for w in n2:
                    adj_R[w].remove(u)
                    adj_R[w].add(u2)
                    adj_L[u2].add(w)
                # Connect m to u and u2
                adj_L[u].add(m)
                adj_L[u2].add(m)
                adj_R[m].add(u)
                adj_R[m].add(u2)
                changed = True
                break
        if changed:
            continue
        # Split any right vertex of degree >= 4
        for v in range(len(adj_R)):
            if len(adj_R[v]) >= 4:
                nbs = sorted(adj_R[v])
                n1 = nbs[:2]
                n2 = nbs[2:]
                v2 = len(adj_R)
                m = len(adj_L)
                adj_R.append(set())
                adj_L.append(set())
                adj_R[v] = set(n1)
                for w in n2:
                    adj_L[w].remove(v)
                    adj_L[w].add(v2)
                    adj_R[v2].add(w)
                adj_R[v].add(m)
                adj_R[v2].add(m)
                adj_L[m].add(v)
                adj_L[m].add(v2)
                changed = True
                break

    assert len(adj_L) == len(adj_R)
    edges = [(u, v) for u in range(len(adj_L)) for v in sorted(adj_L[u])]
    return len(adj_L), adj_L, adj_R, edges


def build_orientation_instance(mat):
    """Build (V1_size, V2_size, edges, b_vec) with V1={1..m1}, V2={m1+1..m1+m2},
    0 <= b_w <= 2, 0 <= deg(w) - b_w <= 2, sum b_w = |E|, and sum_{u in V1} b_u even.
    """
    red = reduce_to_deg3_bipartite(mat)
    if red is None:
        return None
    half, adj_L, adj_R, edges0 = red
    # Parity fix if half = sum_{u in V1} b_u is odd
    if half % 2 == 1:
        x_idx = half
        y_idx = half
        half_new = half + 1
        edges = [(u + 1, half_new + v + 1) for (u, v) in edges0]
        edges.append((x_idx + 1, half_new + y_idx + 1))
        b_vec = [0] * (2 * half_new + 1)  # 1-indexed
        for u in range(half):
            b_vec[u + 1] = 1
        b_vec[x_idx + 1] = 1
        for v in range(half):
            b_vec[half_new + v + 1] = len(adj_R[v]) - 1
        b_vec[half_new + y_idx + 1] = 0
        return half_new, edges, b_vec
    else:
        edges = [(u + 1, half + v + 1) for (u, v) in edges0]
        b_vec = [0] * (2 * half + 1)
        for u in range(half):
            b_vec[u + 1] = 1
        for v in range(half):
            b_vec[half + v + 1] = len(adj_R[v]) - 1
        return half, edges, b_vec


def brute_force_orientations(M, edges):
    """Return Counter mapping indegree tuple (1..M) -> count over all 2^|E| orientations."""
    cnt = collections.Counter()
    m = len(edges)
    for mask in range(1 << m):
        indeg = [0] * (M + 1)
        for idx_e, (u, v) in enumerate(edges):
            if (mask >> idx_e) & 1:
                indeg[u] += 1
            else:
                indeg[v] += 1
        cnt[tuple(indeg[1:])] += 1
    return cnt


# ---------------------------------------------------------------------------
# Lemma 2: Hodges-Yin allocation instance A_{G,b,s} & convex bipartite expansion B
# ---------------------------------------------------------------------------

def build_allocation_and_convex_bipartite(half, edges, b_vec, s):
    """Construct A_{G,b,s} (sites 1..S, capacities c_p in {1,2}, job intervals [L,R])
    and expanded convex bipartite graph B on K = 3*s*M vertices per side.
    """
    M = 2 * half
    S = 2 * s * M
    # Site capacities (1-indexed: sites 1..S)
    c = [0] * (S + 1)
    for v in range(1, M + 1):
        base = 2 * s * (v - 1)
        for j in range(1, s + 1):
            c[base + j] = 1
        for j in range(s + 1, 2 * s + 1):
            c[base + j] = 2

    # Jobs: list of (L_site, R_site) with 1 <= L_site <= R_site <= S
    jobs = []
    # Edge jobs: u in V1 (1..half), v in V2 (half+1..M)
    for u, v in edges:
        assert 1 <= u <= half < v <= M
        jobs.append((2 * s * u + 1, 2 * s * v))
    # Prefix jobs: a_p copies of [1, p]
    for p in range(1, S + 1):
        if p % (2 * s) == 0:
            v = p // (2 * s)
            a_p = 2 - b_vec[v]
        else:
            a_p = c[p]
        assert a_p >= 0
        for _ in range(a_p):
            jobs.append((1, p))

    K = 3 * s * M
    assert len(jobs) == K
    assert sum(c[1:]) == K

    # Prefix sums of site capacities for convex bipartite expansion
    C_pref = [0] * (S + 1)
    for p in range(1, S + 1):
        C_pref[p] = C_pref[p - 1] + c[p]
    assert C_pref[S] == K

    # Convex bipartite intervals over {0..K-1}
    B_intervals = []
    for L_site, R_site in jobs:
        l_col = C_pref[L_site - 1]
        r_col = C_pref[R_site] - 1
        assert 0 <= l_col <= r_col < K
        B_intervals.append((l_col, r_col))

    return S, c, jobs, K, B_intervals


def exact_alloc_from_orientations(half, edges, b_vec, s):
    """Compute #alloc(A_{G,b,s}) via the exact orientation expansion formula in Lemma 2."""
    M = 2 * half
    S = 2 * s * M
    c = [0] * (S + 1)
    for v in range(1, M + 1):
        base = 2 * s * (v - 1)
        for j in range(1, s + 1):
            c[base + j] = 1
        for j in range(s + 1, 2 * s + 1):
            c[base + j] = 2

    ori_counts = brute_force_orientations(M, edges)
    total = 0
    for beta_tuple, g_beta in ori_counts.items():
        # beta_tuple is 0-indexed for vertices 1..M
        sign = -1 if (sum(beta_tuple[:half]) & 1) else 1
        # Compute prod_{p=1}^S comb(R_p, c_p)
        prod_coeff = 1
        # Suffix sum of (beta_w - b_w) for w >= ceil(p / (2s))
        suff = [0] * (M + 2)
        for w in range(M, 0, -1):
            suff[w] = suff[w + 1] + (beta_tuple[w - 1] - b_vec[w])
        for v in range(1, M + 1):
            delta = suff[v]
            if delta < 0:
                prod_coeff = 0
                break
            # First s sites: c_p = 1 -> comb(1 + delta, 1)^s
            # Last s sites:  c_p = 2 -> comb(2 + delta, 2)^s
            prod_coeff *= (math.comb(1 + delta, 1) ** s) * (math.comb(2 + delta, 2) ** s)
        total += sign * g_beta * prod_coeff
    return total


def direct_alloc_count_small(S, c, jobs):
    """Direct exact DP over jobs/sites for #alloc(A) without using orientations or Ryser."""
    # Group jobs by their interval (L, R) to count labeled allocations?
    # Better: process sites p = S down to 1, tracking how many jobs whose interval covers p
    # are still unassigned. Actually for tiny instances we can directly multiply via Ryser on B!
    # Or sweep sites p = 1..S tracking the exact tuple of unassigned job-counts by right endpoint!
    # Every job has interval [L, R]. When we sweep p = 1..S:
    #   - jobs with L == p enter the active pool (distinguishable!)
    #   - at site p, we pick c[p] active jobs (must pick ALL active jobs with R == p!)
    # State = tuple of counts of active jobs for each distinct right endpoint R >= p!
    jobs_by_L = collections.defaultdict(list)
    for L_s, R_s in jobs:
        jobs_by_L[L_s].append(R_s)
    # Use right-endpoint multiset state: map tuple((R, cnt)...) -> labeled ways
    dp = {(): 1}
    for p in range(1, S + 1):
        # Add newly arrived jobs with L == p
        arrivals = collections.Counter(jobs_by_L[p])
        new_dp = collections.defaultdict(int)
        for state, ways in dp.items():
            cur = dict(state)
            for R_s, cnt in arrivals.items():
                cur[R_s] = cur.get(R_s, 0) + cnt
            must = cur.pop(p, 0)
            cap = c[p]
            if must > cap:
                continue
            rem_cap = cap - must
            keys = sorted(cur.keys())
            if rem_cap == 0:
                nxt = tuple((k, cur[k]) for k in keys if cur[k] > 0)
                new_dp[nxt] += ways
            elif rem_cap == 1:
                # Choose 1 job from any active R_s > p
                for k in keys:
                    if cur[k] > 0:
                        cur[k] -= 1
                        nxt = tuple((kk, cur[kk]) for kk in keys if cur[kk] > 0)
                        new_dp[nxt] += ways * (cur[k] + 1)
                        cur[k] += 1
            elif rem_cap == 2:
                # Choose 2 jobs (unordered set of 2 labeled jobs!) from active R_s > p
                for idx1, k1 in enumerate(keys):
                    if cur[k1] >= 2:
                        c1 = cur[k1]
                        cur[k1] -= 2
                        nxt = tuple((kk, cur[kk]) for kk in keys if cur[kk] > 0)
                        new_dp[nxt] += ways * (c1 * (c1 - 1) // 2)
                        cur[k1] += 2
                    if cur[k1] >= 1:
                        for idx2 in range(idx1 + 1, len(keys)):
                            k2 = keys[idx2]
                            if cur[k2] >= 1:
                                c1, c2 = cur[k1], cur[k2]
                                cur[k1] -= 1
                                cur[k2] -= 1
                                nxt = tuple((kk, cur[kk]) for kk in keys if cur[kk] > 0)
                                new_dp[nxt] += ways * c1 * c2
                                cur[k1] += 1
                                cur[k2] += 1
            else:
                raise AssertionError("Capacity must be 1 or 2")
        dp = new_dp
    return dp.get((), 0)


# ---------------------------------------------------------------------------
# Lemma 3: Convex bipartite #PM -> Interval Order #LE (distinct-endpoint P_t)
# ---------------------------------------------------------------------------

def build_interval_order_Pt(intervals, K, t):
    """Construct strict, non-degenerate, distinct-endpoint interval order P_t.

    Returns (iv_list, prec_masks) where iv_list is list of (a, b) with a < b
    and all 2*|X| endpoints pairwise distinct integers.
    """
    M_scale = 4 * (K + 1)
    iv_list = []
    # 1. Barriers w_0..w_K
    for j in range(K + 1):
        a = M_scale * t * j
        iv_list.append((a, a + 1))
    # 2. Slot chains C_j = {c_{j,1}..c_{j,t-1}} for j = 0..K-1
    for j in range(K):
        for q in range(1, t):
            a = M_scale * t * j + M_scale * q
            iv_list.append((a, a + 1))
    # 3. Left vertices u_0..u_{K-1}
    for i, (l_i, r_i) in enumerate(intervals):
        a = M_scale * t * l_i + 2 + i
        b = M_scale * t * (r_i + 1) - 2 - i
        iv_list.append((a, b))

    m = len(iv_list)
    assert m == K * t + K + 1

    # Verify strict positive length and pairwise distinctness of all 2m endpoints
    all_pts = []
    for a, b in iv_list:
        assert a < b, f"Degenerate interval {(a, b)}"
        all_pts.append(a)
        all_pts.append(b)
    assert len(set(all_pts)) == 2 * m, "Endpoints not pairwise distinct!"

    # Build strict poset relation x < y iff b_x < a_y
    prec = [0] * m
    for x in range(m):
        bx = iv_list[x][1]
        for y in range(m):
            if bx < iv_list[y][0]:
                prec[y] |= (1 << x)
    return iv_list, prec


def verify_interval_order_axioms(m, prec):
    """Explicitly check irreflexivity, asymmetry, transitivity, and (C_2 + C_2)-freeness."""
    for x in range(m):
        assert not (prec[x] & (1 << x)), "Not irreflexive"
        for y in range(m):
            if prec[y] & (1 << x):
                assert not (prec[x] & (1 << y)), "Not asymmetric"
                # Transitivity: if z < x and x < y then z < y
                assert (prec[x] & prec[y]) == prec[x], "Not transitive"
    # Check (C_2 + C_2)-free over all 4-tuples (for small m <= 35)
    if m <= 35:
        for a, b, c, d in itertools.combinations(range(m), 4):
            # Test all 3 pairings of 4 elements into two pairs
            for (x1, y1), (x2, y2) in [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]:
                c1 = bool(prec[y1] & (1 << x1)) or bool(prec[x1] & (1 << y1))
                c2 = bool(prec[y2] & (1 << x2)) or bool(prec[x2] & (1 << y2))
                if c1 and c2:
                    # Must have at least one cross-comparability
                    cross = (
                        bool(prec[x2] & (1 << x1)) or bool(prec[x1] & (1 << x2)) or
                        bool(prec[y2] & (1 << x1)) or bool(prec[x1] & (1 << y2)) or
                        bool(prec[x2] & (1 << y1)) or bool(prec[y1] & (1 << x2)) or
                        bool(prec[y2] & (1 << y1)) or bool(prec[y1] & (1 << y2))
                    )
                    assert cross, f"Found induced C2+C2 on {(a, b, c, d)}!"


def slot_polynomial_eval(intervals, K, t):
    """Exact polynomial F(t) = sum_{phi: phi(i) in [l_i, r_i]} prod_j t^{overline{|phi^-1(j)|}}."""
    # DP over slots j = 0..K-1? Actually exact brute force for small K <= 5,
    # or exact slot-sweep DP for any K! Let's write both: brute force for K <= 5.
    if K <= 5:
        ranges = [range(l, r + 1) for l, r in intervals]
        total = 0
        for phi in itertools.product(*ranges):
            counts = [0] * K
            for j in phi:
                counts[j] += 1
            prod = 1
            for c in counts:
                prod *= rising(t, c)
            total += prod
        return total
    raise ValueError("Use brute force only for K <= 5")


def lagrange_recover_pm(le_values, K):
    """Pure-integer Lagrange recovery (-1)^K * F(-1) from le_values = [F(1), ..., F(K+1)]."""
    assert len(le_values) == K + 1
    acc = 0
    for t in range(1, K + 2):
        weight = t * math.comb(K + 2, t + 1)
        if (t - 1) & 1:
            acc -= weight * le_values[t - 1]
        else:
            acc += weight * le_values[t - 1]
    return -acc if (K & 1) else acc


# ---------------------------------------------------------------------------
# Theorem 2: O(n^3) exact DP for #LE of height-2 interval orders (Ferrers posets)
# ---------------------------------------------------------------------------

def count_le_height2_interval_order(n, prec):
    """O(n^3) exact pure-integer DP for #LE of any height-2 interval order on {0..n-1}."""
    if n == 0:
        return 1
    # Verify height <= 2: no x < y < z
    for z in range(n):
        for y in range(n):
            if prec[z] & (1 << y):
                assert prec[y] == 0, "Poset has height >= 3!"

    # Partition into minimal elements A and strictly non-minimal (maximal) elements B
    B_set = {y for y in range(n) if prec[y] != 0}
    A_set = [x for x in range(n) if x not in B_set]
    # Compute upper set U(a) = {b in B : a < b} for each a in A
    upper = {}
    for a in A_set:
        upper[a] = frozenset(b for b in B_set if prec[b] & (1 << a))

    # Verify nestedness (interval order <=> upper sets linearly ordered by inclusion)
    distinct_U = sorted(set(upper.values()), key=len, reverse=True)
    for i in range(len(distinct_U) - 1):
        assert distinct_U[i + 1] < distinct_U[i], "Not a height-2 interval order (contains C2+C2)!"

    # Build blocks A_1..A_k and B_1..B_k where U_i = B_i u ... u B_k
    k = len(distinct_U)
    A_blocks = []
    B_blocks = []
    for i in range(k):
        Ui = distinct_U[i]
        Unext = distinct_U[i + 1] if i + 1 < k else frozenset()
        A_blocks.append([a for a in A_set if upper[a] == Ui])
        B_blocks.append(sorted(Ui - Unext))
    assert sum(len(x) for x in A_blocks) + sum(len(x) for x in B_blocks) == n

    # Exact O(n^3) DP: dp[s] = #LE of P_{<=i} with exactly s elements strictly after max(A_{<=i})
    a1 = len(A_blocks[0])
    b1 = len(B_blocks[0])
    N_prev = a1 + b1
    dp = [0] * (n + 1)
    dp[b1] = math.factorial(a1) * math.factorial(b1)

    for idx_blk in range(1, k):
        a = len(A_blocks[idx_blk])
        b = len(B_blocks[idx_blk])
        # First insert A_i (incomparable to all of P_{<=i-1}) -> intermediate suffix y
        mid = [0] * (n + 1)
        for s in range(N_prev + 1):
            val = dp[s]
            if val == 0:
                continue
            # Case 1: max(A_i) lands strictly before old max(A_{<=i-1})
            mid[s] += val * rising(N_prev - s, a)
            # Case 2: max(A_i) lands after old max, leaving y in {0..s} elements after new max
            for y in range(s + 1):
                mid[y] += val * a * rising(N_prev - y + 1, a - 1)
        # Then insert B_i strictly after new max(A_{<=i}) -> suffix y + b
        nxt = [0] * (n + 1)
        for y in range(N_prev + 1):
            val = mid[y]
            if val == 0:
                continue
            nxt[y + b] += val * rising(y + 1, b)
        dp = nxt
        N_prev += a + b

    return sum(dp)


# ---------------------------------------------------------------------------
# Test Suites
# ---------------------------------------------------------------------------

def run_suite_1():
    """Verify Lemma 1: Valiant 0-1 permanent -> deg<=3 bipartite -> orientations bijection."""
    rng = random.Random(202601)
    test_mats = [
        [[0]],
        [[1]],
        [[1, 0], [0, 1]],
        [[1, 1], [1, 1]],
        [[1, 1], [0, 1]],
        [[1, 1], [1, 0]],
        [[1, 0], [1, 0]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        [[1, 1, 0], [0, 1, 1], [1, 0, 1]],
        [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],  # K_{4,4}, deg 4!
        [[1, 1, 1, 1], [1, 1, 0, 0], [1, 0, 1, 0], [1, 0, 0, 1]],  # star-like deg 4!
    ]
    for _ in range(25):
        n = rng.randint(2, 4)
        m = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
        test_mats.append(m)

    checked_ori = 0
    for mat in test_mats:
        per = exact_permanent_ryser(mat)
        red = reduce_to_deg3_bipartite(mat)
        if red is None:
            assert per == 0
            continue
        half, adj_L, adj_R, edges0 = red
        # Verify simple, balanced, Delta <= 3
        for u in range(half):
            assert 1 <= len(adj_L[u]) <= 3
        for v in range(half):
            assert 1 <= len(adj_R[v]) <= 3
        G_mat = [[1 if v in adj_L[u] else 0 for v in range(half)] for u in range(half)]
        assert exact_permanent_ryser(G_mat) == per

        half2, edges, b_vec = build_orientation_instance(mat)
        M = 2 * half2
        # Verify bounds on b_vec and parity
        deg = [0] * (M + 1)
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        for w in range(1, M + 1):
            assert 0 <= b_vec[w] <= 2
            assert 0 <= deg[w] - b_vec[w] <= 2
        assert sum(b_vec[1:]) == len(edges)
        assert sum(b_vec[1:half2 + 1]) % 2 == 0
        if len(edges) <= 14:
            ori = brute_force_orientations(M, edges)
            g_b = ori[tuple(b_vec[1:])]
            assert g_b == per, f"Mismatch g_b={g_b} vs per={per}"
            checked_ori += 1
    print(f"PASS Suite 1 (Lemma 1): {len(test_mats)} matrices (incl. K_{{4,4}} deg-4 splits), {checked_ori} exact brute-force orientation bijections verified.")


def run_suite_2():
    """Verify Lemma 2: Hodges-Yin allocation congruence + convex bipartite expansion B."""
    cases = [
        ("I1", [[1]], 2),
        ("I2", [[1, 0], [0, 1]], 2),
        ("K22", [[1, 1], [1, 1]], 2),
        ("tri2", [[1, 1], [0, 1]], 2),
        ("deg0_col", [[1, 1], [1, 1]], 3),
        ("C6", [[1, 1, 0], [0, 1, 1], [1, 0, 1]], 3),
        ("K33", [[1, 1, 1], [1, 1, 1], [1, 1, 1]], 3),
        ("K33-e", [[0, 1, 1], [1, 1, 1], [1, 1, 1]], 3),
        ("3x3_zero", [[1, 0, 0], [1, 0, 0], [0, 1, 1]], 3),
        ("4x4_deg4_sparse", [[1, 1, 1, 1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1]], 5),
    ]
    ryser_checked = 0
    dp_checked = 0
    for name, mat, s in cases:
        per = exact_permanent_ryser(mat)
        assert per < (1 << s)
        half, edges, b_vec = build_orientation_instance(mat)
        M = 2 * half
        S, c, jobs, K, B_intervals = build_allocation_and_convex_bipartite(half, edges, b_vec, s)

        # Method 1: Exact orientation expansion formula (from Lemma 2 proof)
        alloc_ori = exact_alloc_from_orientations(half, edges, b_vec, s)
        assert alloc_ori % (1 << s) == per, f"{name}: alloc_ori mod 2^s != per"

        # Method 2: Direct site-sweep DP on A_{G,b,s} (independent of orientation formula!)
        if len(edges) <= 6 and s <= 2:
            alloc_dp = direct_alloc_count_small(S, c, jobs)
            assert alloc_dp == alloc_ori, f"{name}: alloc_dp={alloc_dp} != alloc_ori={alloc_ori}"
            assert alloc_dp % (1 << s) == per
            dp_checked += 1

        # Method 3: Exact Ryser permanent on expanded convex bipartite graph B (for small K <= 18)
        if K <= 18:
            B_mat = convex_intervals_to_matrix(B_intervals, K)
            pm_B = exact_permanent_ryser(B_mat)
            factor = 1 << (s * M)
            assert pm_B % factor == 0
            assert pm_B // factor == alloc_ori, f"{name}: pm_B/2^(sM) != alloc"
            assert (pm_B // factor) % (1 << s) == per
            ryser_checked += 1

    # Also test s=1 explicitly against exact Ryser permanent on I1, I2, K22, tri2 (K=12)!
    for name, mat in [("I1_s1", [[1]]), ("I2_s1", [[1, 0], [0, 1]]), ("K22_s1", [[1, 1], [1, 1]]), ("tri2_s1", [[1, 1], [0, 1]])]:
        per = exact_permanent_ryser(mat)
        half, edges, b_vec = build_orientation_instance(mat)
        M = 2 * half
        S, c, jobs, K, B_intervals = build_allocation_and_convex_bipartite(half, edges, b_vec, 1)
        assert K == 12
        B_mat = convex_intervals_to_matrix(B_intervals, K)
        pm_B = exact_permanent_ryser(B_mat)
        alloc_dp = direct_alloc_count_small(S, c, jobs)
        alloc_ori = exact_alloc_from_orientations(half, edges, b_vec, 1)
        assert pm_B == (1 << M) * alloc_dp == (1 << M) * alloc_ori
        assert alloc_dp % 2 == per % 2
        ryser_checked += 1
        dp_checked += 1

    print(f"PASS Suite 2 (Lemma 2): {len(cases)} matrices verified for congruence mod 2^s (incl. K_{{3,3}} and deg-4 split), {dp_checked} independent site-sweep DP checks, {ryser_checked} exact Ryser #PM(B) == 2^(sM)*#alloc checks.")


def run_suite_3():
    """Verify Lemma 3: exact distinct-endpoint P_t, (C2+C2)-freeness, exact #LE, Lagrange recovery."""
    # 1. Pure-integer Lagrange weight identity for K = 1..12, d = 0..K
    for K in range(1, 13):
        for d in range(K + 1):
            lhs = 0
            for t in range(1, K + 2):
                w = t * math.comb(K + 2, t + 1)
                term = w * (t ** d)
                lhs += (-term) if ((t - 1) & 1) else term
            rhs = -1 if (d & 1) else 1
            assert lhs == rhs, f"Lagrange weight fail at K={K}, d={d}"

    # 2. Exact end-to-end #LE(P_t) bitmask DP -> Lagrange recovery -> #PM(B) on K = 1, 2, 3
    small_convex = [
        ("K11", 1, [(0, 0)]),
        ("K22", 2, [(0, 1), (0, 1)]),
        ("P4", 2, [(0, 0), (0, 1)]),
        ("2x2_zero", 2, [(0, 0), (0, 0)]),
        ("K33", 3, [(0, 2), (0, 2), (0, 2)]),
        ("3x3_stair", 3, [(0, 1), (0, 2), (1, 2)]),
        ("3x3_nonmono", 3, [(0, 2), (1, 1), (0, 2)]),
        ("3x3_zero", 3, [(0, 0), (0, 0), (0, 2)]),
        ("3x3_disconn", 3, [(0, 0), (1, 2), (1, 2)]),
    ]
    for name, K, ivs in small_convex:
        B_mat = convex_intervals_to_matrix(ivs, K)
        pm_true = exact_permanent_ryser(B_mat)
        le_vals = []
        for t in range(1, K + 2):
            iv_list, prec = build_interval_order_Pt(ivs, K, t)
            verify_interval_order_axioms(len(iv_list), prec)
            poly_val = slot_polynomial_eval(ivs, K, t)
            # Run exact bitmask #LE DP on P_t whenever |X(P_t)| <= 16 (covers all K=1,2,3 and t<=4!)
            assert len(iv_list) <= 16
            le_exact = exact_le_dag(len(iv_list), prec)
            assert le_exact == poly_val, f"{name} t={t}: le={le_exact} != poly={poly_val}"
            le_vals.append(le_exact)
        pm_rec = lagrange_recover_pm(le_vals, K)
        assert pm_rec == pm_true, f"{name}: recovered {pm_rec} != true {pm_true}"

    # 3. Larger K = 4, 5 convex bipartite graphs: verify P_t axioms + polynomial evaluation + Lagrange recovery
    rng = random.Random(202603)
    larger_cases = [
        ("4x4_stair", 4, [(0, 1), (0, 2), (1, 3), (2, 3)]),
        ("4x4_zero", 4, [(0, 1), (0, 1), (0, 1), (2, 3)]),
        ("4x4_nonmono", 4, [(0, 3), (1, 2), (1, 1), (0, 3)]),
        ("5x5_full", 5, [(0, 4)] * 5),
    ]
    for idx_r in range(10):
        K = rng.choice([4, 5])
        ivs = []
        for _ in range(K):
            a = rng.randint(0, K - 1)
            b = rng.randint(a, K - 1)
            ivs.append((a, b))
        larger_cases.append((f"rand_K{K}_{idx_r}", K, ivs))

    for name, K, ivs in larger_cases:
        B_mat = convex_intervals_to_matrix(ivs, K)
        pm_true = exact_permanent_ryser(B_mat)
        le_vals = []
        for t in range(1, K + 2):
            iv_list, prec = build_interval_order_Pt(ivs, K, t)
            if t <= 3:
                verify_interval_order_axioms(len(iv_list), prec)
            le_vals.append(slot_polynomial_eval(ivs, K, t))
        pm_rec = lagrange_recover_pm(le_vals, K)
        assert pm_rec == pm_true, f"{name}: recovered {pm_rec} != true {pm_true}"

    # 4. Full end-to-end Valiant A -> G -> (G,b) -> A_{G,b,s} -> B -> P_t interval-order axiom check!
    for name, mat, s in [("E2E_I1", [[1]], 1), ("E2E_K22_s1", [[1, 1], [1, 1]], 1)]:
        half, edges, b_vec = build_orientation_instance(mat)
        S, c, jobs, K, B_intervals = build_allocation_and_convex_bipartite(half, edges, b_vec, s)
        iv_list, prec = build_interval_order_Pt(B_intervals, K, 1)
        verify_interval_order_axioms(len(iv_list), prec)
        assert len(iv_list) == 2 * K + 1

    print(f"PASS Suite 3 (Lemma 3): Lagrange weights (K<=12), {len(small_convex)} full exact bitmask #LE(P_t) end-to-end recoveries, {len(larger_cases)} K=4,5 recoveries, and E2E Valiant->P_t axiom checks.")


def run_suite_4():
    """Verify Theorem 2: O(n^3) exact DP for height-2 interval orders (= Ferrers posets)."""
    # 1. Verify telescoping identity
    for m in range(16):
        for s in range(m + 1):
            for a in range(1, 9):
                lhs = rising(m - s, a) + sum(a * rising(m - y + 1, a - 1) for y in range(s + 1))
                rhs = rising(m + 1, a)
                assert lhs == rhs

    # 2. Verify Ferrers semiorders F_1..F_6 against exact bitmask #LE DP (F_k has 2k elements: a_i < b_j iff i <= j)
    expected_F = {1: 1, 2: 5, 3: 57, 4: 1145, 5: 35505, 6: 1566813}
    for k in range(1, 7):
        n = 2 * k
        prec = [0] * n
        for i in range(k):
            for j in range(i, k):
                prec[k + j] |= (1 << i)
        dp_val = count_le_height2_interval_order(n, prec)
        bf_val = exact_le_dag(n, prec)
        assert dp_val == bf_val == expected_F[k], f"F_{k}: dp={dp_val}, bf={bf_val}"
    # Also check F_7 = 93109737
    k = 7
    n = 2 * k
    prec = [0] * n
    for i in range(k):
        for j in range(i, k):
            prec[k + j] |= (1 << i)
    assert count_le_height2_interval_order(n, prec) == 93109737

    # 3. Verify 100 random height-2 interval orders (incl. isolated elements, empty relations, unequal blocks)
    rng = random.Random(202604)
    for trial in range(100):
        n = rng.randint(1, 12)
        k = rng.randint(1, min(6, n))
        # Assign each element to A_i or B_i (with last B_k allowed empty -> isolated elements!)
        A_blocks = [[] for _ in range(k)]
        B_blocks = [[] for _ in range(k)]
        # Make each A_i nonempty except possibly if n small; ensure A_blocks cover at least 1
        for x in range(n):
            if rng.randint(0, 1) == 0:
                A_blocks[rng.randrange(k)].append(x)
            else:
                B_blocks[rng.randrange(k)].append(x)
        prec = [0] * n
        for i in range(k):
            for a in A_blocks[i]:
                for j in range(i, k):
                    for b in B_blocks[j]:
                        prec[b] |= (1 << a)
        dp_val = count_le_height2_interval_order(n, prec)
        bf_val = exact_le_dag(n, prec)
        assert dp_val == bf_val, f"Trial {trial}: dp={dp_val} != bf={bf_val}"

    print("PASS Suite 4 (Theorem 2): telescoping identity, Ferrers F_1..F_7 exact match, and 100/100 random height-2 interval orders verified against exact bitmask #LE.")


def run_suite_5_ast():
    """Self-AST hygiene check: zero floats, zero complex, zero ast.Div, pure stdlib."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = 0
    complexes = 0
    divs = 0
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                floats += 1
            elif isinstance(node.value, complex):
                complexes += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module)
    assert floats == 0, f"Found {floats} float constants!"
    assert complexes == 0, f"Found {complexes} complex constants!"
    assert divs == 0, f"Found {divs} ast.Div nodes!"
    allowed = {"ast", "collections", "itertools", "math", "pathlib", "random"}
    assert imports <= allowed, f"Unexpected imports: {imports - allowed}"
    print(f"PASS Suite 5 (AST): floats=0, complex=0, ast.Div=0, imports={sorted(imports)}.")


if __name__ == "__main__":
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    run_suite_5_ast()
    print("ALL pak-2023-le-interval-orders VERIFICATION CHECKS PASSED (PURE STDLIB, ZERO FLOATS, ZERO ast.Div).")
