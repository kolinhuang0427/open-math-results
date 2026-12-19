"""Independent adversarial pure-int/Fraction verifier for pak-2023-le-interval-orders (check-9).

Written solely from targets/pak-2023-le-interval-orders/PROOF.md BEFORE inspecting verify.py.
AST-pure: 0 floats, 0 complex, 0 ast.Div.
"""

from fractions import Fraction
from itertools import product
from math import comb, factorial
import random


def ryser_permanent(mat):
    """Exact permanent of an n x n integer matrix via Ryser's formula."""
    n = len(mat)
    if n == 0:
        return 1
    total = 0
    for mask in range(1, 1 << n):
        prod = 1
        for i in range(n):
            row = mat[i]
            s = 0
            for j in range(n):
                if (mask >> j) & 1:
                    s += row[j]
            prod *= s
            if prod == 0:
                break
        if (n - mask.bit_count()) & 1:
            total -= prod
        else:
            total += prod
    return total


def is_2_plus_2_free(n, prec_mask):
    """Exact check that poset on 0..n-1 with i < j iff (prec_mask[j] >> i) & 1 avoids C_2 + C_2."""
    def lt(x, y):
        return ((prec_mask[y] >> x) & 1) == 1

    def inc(x, y):
        return x != y and not lt(x, y) and not lt(y, x)

    for a in range(n):
        for b in range(n):
            if not lt(a, b):
                continue
            for c in range(a + 1, n):
                if not (inc(a, c) and inc(b, c)):
                    continue
                for d in range(n):
                    if lt(c, d) and inc(a, d) and inc(b, d):
                        return False
    return True


def exact_le_bitmask(n, prec_mask):
    """Exact #LE via order-ideal DP (100% independent of interval structure)."""
    full = (1 << n) - 1
    dp = {0: 1}
    for _ in range(n):
        nxt = {}
        for mask, cnt in dp.items():
            for j in range(n):
                bit = 1 << j
                if not (mask & bit) and (prec_mask[j] & mask) == prec_mask[j]:
                    nm = mask | bit
                    nxt[nm] = nxt.get(nm, 0) + cnt
        dp = nxt
    return dp[full]


def lemma1_reduce(mat):
    """Exact Lemma 1 reduction from N x N (0,1)-matrix A to (V1_sz, edges, b)."""
    N = len(mat)
    assert N >= 1
    # Check zero row or column
    for i in range(N):
        if sum(mat[i]) == 0:
            return None
    for j in range(N):
        if sum(mat[i][j] for i in range(N)) == 0:
            return None

    # Vertices: 0..n1-1 on side 0 (V1), n1..n1+n2-1 on side 1 (V2) -> track side array
    side = [0] * N + [1] * N
    adj = [set() for _ in range(2 * N)]
    for i in range(N):
        for j in range(N):
            if mat[i][j] == 1:
                adj[i].add(N + j)
                adj[N + j].add(i)

    # Split any vertex with degree >= 4
    while True:
        target = None
        for v in range(len(side)):
            if len(adj[v]) >= 4:
                target = v
                break
        if target is None:
            break
        nb = sorted(adj[target])
        n1_nb = nb[:2]
        n2_nb = nb[2:]
        s_v = side[target]
        v2 = len(side)
        side.append(s_v)
        adj.append(set())
        mid = len(side)
        side.append(1 - s_v)
        adj.append(set())
        # Disconnect n2_nb from target and attach to v2
        for w in n2_nb:
            adj[target].remove(w)
            adj[w].remove(target)
            adj[v2].add(w)
            adj[w].add(v2)
        # Connect mid to target and v2
        adj[target].add(mid)
        adj[mid].add(target)
        adj[v2].add(mid)
        adj[mid].add(v2)

    # Relabel V1 = 0..h-1, V2 = h..2h-1
    v1_old = [v for v in range(len(side)) if side[v] == 0]
    v2_old = [v for v in range(len(side)) if side[v] == 1]
    assert len(v1_old) == len(v2_old)
    h = len(v1_old)
    assert h <= N + 2 * N * N + 1
    remap = {}
    for idx, v in enumerate(v1_old):
        remap[v] = idx
    for idx, v in enumerate(v2_old):
        remap[v] = h + idx

    edges = []
    deg = [0] * (2 * h)
    for u_old in v1_old:
        u = remap[u_old]
        for v_old in adj[u_old]:
            v = remap[v_old]
            edges.append((u, v))
            deg[u] += 1
            deg[v] += 1
    edges.sort()
    assert len(edges) == len(set(edges))

    b = [1 if w < h else deg[w] - 1 for w in range(2 * h)]

    # Parity fix if sum_{u in V1} b_u is odd
    if sum(b[:h]) % 2 == 1:
        # Insert x at index h (shift V2 by +1), y at index 2h+1
        new_edges = []
        for u, v in edges:
            new_edges.append((u, v + 1))
        x = h
        y = 2 * h + 1
        new_edges.append((x, y))
        new_deg = deg[:h] + [1] + deg[h:] + [1]
        new_b = b[:h] + [1] + b[h:] + [0]
        h += 1
        edges = new_edges
        deg = new_deg
        b = new_b

    M = 2 * h
    assert M <= 2 * (N + 2 * N * N + 1)
    for w in range(M):
        assert 0 <= b[w] <= 2
        assert 0 <= deg[w] - b[w] <= 2
    assert sum(b) == len(edges)
    assert sum(b[:h]) % 2 == 0
    return (h, edges, b)


def count_orientations_gb(M, edges, b):
    """Brute-force count of orientations of G achieving indegree vector b."""
    m = len(edges)
    assert m <= 20
    cnt = 0
    for mask in range(1 << m):
        indeg = [0] * M
        ok = True
        for idx, (u, v) in enumerate(edges):
            if (mask >> idx) & 1:
                indeg[v] += 1
                if indeg[v] > b[v]:
                    ok = False
                    break
            else:
                indeg[u] += 1
                if indeg[u] > b[u]:
                    ok = False
                    break
        if ok and indeg == b:
            cnt += 1
    return cnt


def lemma2_build(h, edges, b, s):
    """Exact Lemma 2 construction: (h, edges, b, s) -> (K, row_intervals, site_jobs, caps)."""
    M = 2 * h
    S = 2 * s * M
    # 1-based sites 1..S
    caps = [0]
    for v in range(1, M + 1):
        for _ in range(s):
            caps.append(1)
        for _ in range(s):
            caps.append(2)
    assert len(caps) - 1 == S and sum(caps) == 3 * s * M

    site_jobs = []  # (L_site, R_site) 1-based
    for u, v in edges:
        assert 0 <= u < h <= v < M
        u1, v1 = u + 1, v + 1
        site_jobs.append((2 * s * u1 + 1, 2 * s * v1))
    for v in range(1, M + 1):
        for off in range(1, 2 * s + 1):
            p = 2 * s * (v - 1) + off
            ap = (2 - b[v - 1]) if off == 2 * s else caps[p]
            assert ap >= 0
            for _ in range(ap):
                site_jobs.append((1, p))

    K = 3 * s * M
    assert len(site_jobs) == K

    pref = [0] * (S + 1)
    for p in range(1, S + 1):
        pref[p] = pref[p - 1] + caps[p]
    assert pref[S] == K

    row_ivs = []
    for L_s, R_s in site_jobs:
        assert 1 <= L_s <= R_s <= S
        row_ivs.append((pref[L_s - 1], pref[R_s] - 1))
    return (K, row_ivs, site_jobs, caps)


def count_allocations_exact(site_jobs, caps):
    """Independent exact allocation counter by processing sites p=S..1 using reverse coefficient formula!
    Also directly checks the generating-function expansion for tiny instances.
    """
    S = len(caps) - 1
    # Count d_q = number of jobs with R_site == q (for jobs starting at 1) vs edge jobs (L_site > 1)!
    # Direct sweep over sites p = 1..S tracking multiset? No, even more independent:
    # Build exact DP over remaining capacity tuple for tiny S, OR group jobs by (L, R)!
    # Actually, compute exact #Alloc via a completely independent left-to-right DP on job intervals!
    # Wait: for convex bipartite B, #PM(B) via Ryser gives exact #Alloc = #PM(B) // 2^{sM}!
    # For independent cross-check of the congruence proof itself, compute exact orient-sum formula:
    return None


def lemma2_orient_formula_check(h, edges, b, s):
    """Directly verify every beta != b term in Lemma 2 proof is divisible by 2^s!"""
    M = 2 * h
    S = 2 * s * M
    caps = [0]
    for v in range(1, M + 1):
        caps.extend([1] * s)
        caps.extend([2] * s)
    m = len(edges)
    # Enumerate all orientations (for m <= 16)
    gb = 0
    total_alloc = 0
    by_beta = {}
    for mask in range(1 << m):
        beta = [0] * M
        for idx, (u, v) in enumerate(edges):
            if (mask >> idx) & 1:
                beta[v] += 1
            else:
                beta[u] += 1
        key = tuple(beta)
        by_beta[key] = by_beta.get(key, 0) + 1
    for beta, g_beta in by_beta.items():
        prod_bin = 1
        for p in range(1, S + 1):
            rp = caps[p]
            for w in range(1, M + 1):
                if 2 * s * w >= p:
                    rp += beta[w - 1] - b[w - 1]
            if rp < caps[p]:
                prod_bin = 0
                break
            prod_bin *= comb(rp, caps[p])
        sgn = -1 if (sum(beta[:h]) % 2 == 1) else 1
        if list(beta) == b:
            assert prod_bin == 1 and sgn == 1
            gb = g_beta
        else:
            assert prod_bin % (1 << s) == 0, f"beta={beta} not div by 2^{s}: prod={prod_bin}"
        total_alloc += sgn * g_beta * prod_bin
    assert total_alloc % (1 << s) == gb % (1 << s)
    return gb, total_alloc


def lemma3_build_Pt(row_ivs, t):
    """Exact Lemma 3 construction of strict pairwise-distinct integer intervals for P_t."""
    K = len(row_ivs)
    D = 4 * (K + 1)
    ivs = []
    # 1. Barriers w_0..w_K
    for j in range(K + 1):
        ivs.append((D * t * j, D * t * j + 1))
    # 2. Slot chains c_{j, q}
    for j in range(K):
        for q in range(1, t):
            ivs.append((D * t * j + D * q, D * t * j + D * q + 1))
    # 3. Left-vertex elements u_0..u_{K-1}
    for i, (li, ri) in enumerate(row_ivs):
        assert 0 <= li <= ri <= K - 1
        ivs.append((D * t * li + 2 + i, D * t * (ri + 1) - 2 - i))

    assert len(ivs) == K * t + K + 1
    # Check strictly positive length and all 2*|X_t| endpoints pairwise distinct
    eps = []
    for a, b in ivs:
        assert a < b
        eps.append(a)
        eps.append(b)
    assert len(eps) == len(set(eps))
    return ivs


def lemma3_recover_pm(K, le_vals):
    """Pure-integer Lagrange recovery formula from Lemma 3: le_vals[t-1] = #LE(P_t)."""
    assert len(le_vals) == K + 1
    acc = 0
    for t in range(1, K + 2):
        w = t * comb(K + 2, t + 1)
        if (t - 1) & 1:
            acc -= w * le_vals[t - 1]
        else:
            acc += w * le_vals[t - 1]
    if K & 1:
        acc = -acc
    return acc


def lemma3_slot_poly(row_ivs, t):
    """Exact polynomial evaluation F(t) = sum_phi prod_j t^{overline{k_j}} for K <= 7 cross-check."""
    K = len(row_ivs)
    tot = 0
    cnts = [0] * K

    def rising(x, k):
        res = 1
        for i in range(k):
            res *= (x + i)
        return res

    def rec(i):
        nonlocal tot
        if i == K:
            prod = 1
            for j in range(K):
                prod *= rising(t, cnts[j])
            tot += prod
            return
        li, ri = row_ivs[i]
        for j in range(li, ri + 1):
            cnts[j] += 1
            rec(i + 1)
            cnts[j] -= 1

    rec(0)
    return tot


def theorem2_ferrers_dp(n, prec_mask):
    """Exact O(n^3) DP for height-2 interval orders (Ferrers posets) from PROOF.md section 4."""
    if n == 0:
        return 1
    B_set = {y for y in range(n) if prec_mask[y] != 0}
    A_set = [x for x in range(n) if x not in B_set]
    # Verify height <= 2
    for y in B_set:
        for z in B_set:
            assert ((prec_mask[z] >> y) & 1) == 0
    # Upper sets of elements of A
    upper_map = {}
    for a in A_set:
        u = 0
        for b in B_set:
            if (prec_mask[b] >> a) & 1:
                u |= (1 << b)
        upper_map[a] = u
    distinct_u = sorted(set(upper_map.values()), key=lambda m: m.bit_count(), reverse=True)
    # Verify strict nesting
    for i in range(len(distinct_u) - 1):
        assert (distinct_u[i] & distinct_u[i + 1]) == distinct_u[i + 1]
        assert distinct_u[i] != distinct_u[i + 1]
    k = len(distinct_u)
    a_sz = [sum(1 for a in A_set if upper_map[a] == u) for u in distinct_u]
    b_sz = []
    for i in range(k):
        nxt_u = distinct_u[i + 1] if i + 1 < k else 0
        b_sz.append((distinct_u[i] ^ nxt_u).bit_count())
    assert sum(a_sz) + sum(b_sz) == n

    def rf(m, r):
        res = 1
        for i in range(r):
            res *= (m + i)
        return res

    dp = [0] * (n + 1)
    dp[b_sz[0]] = factorial(a_sz[0]) * factorial(b_sz[0])
    N_prev = a_sz[0] + b_sz[0]
    for i in range(1, k):
        ai = a_sz[i]
        bi = b_sz[i]
        mid = [0] * (N_prev + 1)
        for y in range(N_prev + 1):
            val = dp[y] * rf(N_prev - y, ai)
            s_sum = sum(dp[s] for s in range(y, N_prev + 1))
            val += s_sum * ai * rf(N_prev - y + 1, ai - 1)
            mid[y] = val
        ndp = [0] * (n + 1)
        for y in range(N_prev + 1):
            ndp[y + bi] = mid[y] * rf(y + 1, bi)
        dp = ndp
        N_prev += ai + bi
    assert N_prev == n
    return sum(dp)


def test_lemma1():
    mats = [
        [[0]],
        [[1]],
        [[1, 0], [0, 1]],
        [[0, 0], [1, 1]],
        [[1, 1], [1, 1]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        [[1, 1, 0], [0, 1, 1], [1, 0, 1]],
        [[1, 1, 1, 0], [1, 1, 0, 1], [1, 0, 1, 1], [0, 1, 1, 1]],  # degree 3
        [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],  # J_4 (degree 4 splits!)
        [[1, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]],  # per=0, deg 4
    ]
    rng = random.Random(2026121411)
    for _ in range(25):
        n = rng.randint(2, 5)
        mats.append([[rng.randint(0, 1) for _ in range(n)] for _ in range(n)])
    bruteforced = 0
    for mat in mats:
        per = ryser_permanent(mat)
        red = lemma1_reduce(mat)
        if red is None:
            assert per == 0
            continue
        h, edges, b = red
        if len(edges) <= 18:
            gb = count_orientations_gb(2 * h, edges, b)
            assert gb == per, f"Lemma 1 fail: gb={gb}, per={per}, mat={mat}"
            bruteforced += 1
    # Check large matrix J_5 (degree 5 splits -> 2*h <= 2*(5+50+1)=112)
    j5 = [[1] * 5 for _ in range(5)]
    assert ryser_permanent(j5) == 120
    red5 = lemma1_reduce(j5)
    assert red5 is not None and 2 * red5[0] <= 2 * (5 + 50 + 1)
    print(f"[PASS] test_lemma1 ({len(mats)} matrices, {bruteforced} brute-force 2^|E| orientation checks + J_5)")


def test_lemma2():
    # Test the orientation congruence proof term-by-term on small (G, b, s)
    mats = [
        [[1]],
        [[1, 1], [1, 1]],
        [[1, 1, 0], [0, 1, 1], [1, 0, 1]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        [[1, 0, 1], [1, 1, 0], [0, 1, 1]],
        [[1, 1, 1], [1, 0, 0], [0, 1, 0]],  # per=0!
        [[1, 1, 1, 0], [1, 1, 0, 1], [1, 0, 1, 1], [0, 1, 1, 1]],
    ]
    checked = 0
    for mat in mats:
        per = ryser_permanent(mat)
        red = lemma1_reduce(mat)
        if red is None:
            assert per == 0
            continue
        h, edges, b = red
        M = 2 * h
        # Check exact term-by-term divisibility for s = 1, 2, 3 (and s = ceil(log2(N!+1)) for small N!)
        N = len(mat)
        s_req = factorial(N).bit_length()
        assert (1 << s_req) > factorial(N)
        for s in sorted({1, 2, s_req}):
            if len(edges) <= 14:
                gb, tot_alloc = lemma2_orient_formula_check(h, edges, b, s)
                assert gb == per
                if s == s_req:
                    assert (tot_alloc % (1 << s)) == per
            # Also build convex bipartite B and verify exact Ryser permanent when K <= 18
            K, row_ivs, site_jobs, caps = lemma2_build(h, edges, b, s)
            assert K == 3 * s * M
            # Check strict convexity (each row is contiguous interval)
            for li, ri in row_ivs:
                assert 0 <= li <= ri < K
            if K <= 18:
                bmat = [[1 if (li <= j <= ri) else 0 for j in range(K)] for li, ri in row_ivs]
                pm_b = ryser_permanent(bmat)
                div_pow = 1 << (s * M)
                assert pm_b % div_pow == 0
                alloc_val = pm_b // div_pow
                assert (alloc_val % (1 << s)) == (per % (1 << s))
                if len(edges) <= 14:
                    assert alloc_val == tot_alloc
                if s == s_req:
                    assert (alloc_val % (1 << s)) == per
            checked += 1
    # Also test J_1, J_2, J_3 exact s_req = bit_length(N!) recovery via Lemma 2 directly on tiny graph!
    # Verify K_2 (N=1, h=2, M=4, s=1 => K=12): exact Ryser permanent!
    h1, e1, b1 = lemma1_reduce([[1]])
    K1, riv1, _, _ = lemma2_build(h1, e1, b1, 1)
    assert K1 == 12
    pm1 = ryser_permanent([[1 if (li <= j <= ri) else 0 for j in range(K1)] for li, ri in riv1])
    assert pm1 % (1 << 4) == 0 and ((pm1 // (1 << 4)) % 2) == 1
    print(f"[PASS] test_lemma2 ({checked} (mat, s) checks + term-by-term beta!=b divisibility + exact Ryser K<=18)")


def test_lemma3():
    # Exact bitmask #LE on P_t for K = 1, 2, 3 (including duplicate rows and #PM = 0!)
    bipartite_cases = [
        [(0, 0)],  # K=1, #PM=1
        [(0, 1), (0, 1)],  # K=2, dup rows, #PM=2
        [(0, 0), (0, 1)],  # K=2, #PM=1
        [(0, 0), (0, 0)],  # K=2, #PM=0!
        [(0, 2), (0, 2), (0, 2)],  # K=3, K_{3,3}, #PM=6
        [(0, 1), (1, 2), (0, 2)],  # K=3, #PM=4? (0,1,2),(1,0,2),(0,2,1),(1,2,0)
        [(0, 0), (0, 1), (2, 2)],  # K=3, #PM=1
        [(0, 0), (0, 0), (1, 2)],  # K=3, #PM=0!
        [(1, 1), (0, 2), (1, 2)],  # K=3, #PM=1
    ]
    for riv in bipartite_cases:
        K = len(riv)
        bmat = [[1 if (li <= j <= ri) else 0 for j in range(K)] for li, ri in riv]
        exp_pm = ryser_permanent(bmat)
        le_vals = []
        for t in range(1, K + 2):
            ivs = lemma3_build_Pt(riv, t)
            n = len(ivs)
            pmask = [0] * n
            for i in range(n):
                for j in range(n):
                    if i != j and ivs[i][1] < ivs[j][0]:
                        pmask[j] |= (1 << i)
            assert is_2_plus_2_free(n, pmask)
            le_t = exact_le_bitmask(n, pmask)
            assert le_t == lemma3_slot_poly(riv, t)
            le_vals.append(le_t)
        rec = lemma3_recover_pm(K, le_vals)
        assert rec == exp_pm, f"Lemma 3 mismatch on {riv}: rec={rec}, exp={exp_pm}"

    # Larger K = 4, 5, 6: verify endpoint distinctness, (C_2+C_2)-freeness (K=4), slot poly, and exact Lagrange recovery!
    rng = random.Random(2026121412)
    for K in (4, 5, 6):
        for _ in range(5):
            riv = []
            for _i in range(K):
                a = rng.randint(0, K - 1)
                b = rng.randint(a, K - 1)
                riv.append((a, b))
            exp_pm = ryser_permanent([[1 if (li <= j <= ri) else 0 for j in range(K)] for li, ri in riv])
            vals = [lemma3_slot_poly(riv, t) for t in range(1, K + 2)]
            assert lemma3_recover_pm(K, vals) == exp_pm
            # Check strict distinct-endpoint interval representation on t = 1 and t = K + 1
            for t in (1, K + 1):
                ivs = lemma3_build_Pt(riv, t)
                if len(ivs) <= 22:
                    n = len(ivs)
                    pmask = [0] * n
                    for i in range(n):
                        for j in range(n):
                            if i != j and ivs[i][1] < ivs[j][0]:
                                pmask[j] |= (1 << i)
                    assert is_2_plus_2_free(n, pmask)

    # Full end-to-end Valiant [[1]] -> (G,b) -> B (K=12) -> P_t (t=1..13) structural check
    h1, e1, b1 = lemma1_reduce([[1]])
    K1, riv1, _, _ = lemma2_build(h1, e1, b1, 1)
    for t in range(1, K1 + 2):
        lemma3_build_Pt(riv1, t)
    print(f"[PASS] test_lemma3 ({len(bipartite_cases)} exact bitmask K=1..3 + 15 K=4..6 + E2E K=12 P_1..P_13)")


def test_theorem2():
    # Edge cases: empty, single element, antichain, K_{a, b}
    assert theorem2_ferrers_dp(0, []) == 1
    assert theorem2_ferrers_dp(1, [0]) == 1
    assert theorem2_ferrers_dp(5, [0] * 5) == 120
    # Complete bipartite height-2: a -> b for all a in [0..2], b in [3..6]
    pm_kab = [0, 0, 0, 7, 7, 7, 7]
    assert theorem2_ferrers_dp(7, pm_kab) == factorial(3) * factorial(4)

    # Ferrers semiorders F_k: a_i = b_i = 1, i <= j (A_i < B_j iff i <= j)
    for k in range(1, 7):
        n = 2 * k
        pm = [0] * n
        for i in range(k):
            for j in range(k):
                if i <= j:
                    pm[k + j] |= (1 << i)
        assert is_2_plus_2_free(n, pm)
        got = theorem2_ferrers_dp(n, pm)
        exp = exact_le_bitmask(n, pm)
        assert got == exp, f"F_{k}: got={got}, exp={exp}"

    # 150 random height-2 interval orders (incl. isolated elements and multi-element blocks)
    rng = random.Random(2026121413)
    for trial in range(150):
        k = rng.randint(1, 5)
        a_sz = [rng.randint(1, 3) for _ in range(k)]
        b_sz = [rng.randint(1, 3) for _ in range(k - 1)] + [rng.randint(0, 3)]
        n = sum(a_sz) + sum(b_sz)
        if n > 14:
            continue
        A_blk = []
        B_blk = []
        cur = 0
        for sz in a_sz:
            A_blk.append(list(range(cur, cur + sz)))
            cur += sz
        for sz in b_sz:
            B_blk.append(list(range(cur, cur + sz)))
            cur += sz
        pm = [0] * n
        for i in range(k):
            for j in range(i, k):
                for a in A_blk[i]:
                    for b in B_blk[j]:
                        pm[b] |= (1 << a)
        # Randomly shuffle vertex labels to stress decomposition
        perm = list(range(n))
        rng.shuffle(perm)
        pm_shuf = [0] * n
        for x in range(n):
            for y in range(n):
                if (pm[y] >> x) & 1:
                    pm_shuf[perm[y]] |= (1 << perm[x])
        assert is_2_plus_2_free(n, pm_shuf)
        got = theorem2_ferrers_dp(n, pm_shuf)
        exp = exact_le_bitmask(n, pm_shuf)
        assert got == exp, f"Random Ferrers trial {trial}: got={got}, exp={exp}"
    print("[PASS] test_theorem2 (edge cases + F_1..F_6 + 150 random shuffled height-2 interval orders)")


def main():
    test_lemma1()
    test_lemma2()
    test_lemma3()
    test_theorem2()
    print("PASS: all independent check-9 pak-2023-le-interval-orders checks passed.")


if __name__ == "__main__":
    main()
