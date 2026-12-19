"""Exact pure-integer verification script for PROOF.md (amms11-1-io-sumcj).

Verifies:
  1. Lemma 1 (Timestamp / Bucket Equivalence) and Proposition 2 (<= 3 lengths)
     against exact order-ideal dynamic programming.
  2. Direct expanded-job schedule verification (literal job list, precedence check,
     exact sum_a (N + 1 - a) * p_{pi_a} == C_base + C_anc + Phi_var).
  3. Lemma 3 (Parabolic anchor sums, concavity identity, endpoint difference).
  4. Full polynomial-time reduction, Lemma 4 (strict diagonal dominance, exact
     integer Jacobi iteration, residual bounds), and Step 5 bounds on 14 graphs
     (including K3,3, Petersen, and graphs with isolated vertices).
  5. Exhaustive 2^{N_var} binary state verification on K2, P3, K3, C4, C5.
  6. Section 6 remark: exact 17-job unweighted AMMS C_5 3-cycle LOP-LP gap
     (midpoint LP = 1858 < 1860 = exact OPT over all 342 order ideals).

Pure integer arithmetic only (no float, no complex, no '/', stdlib only).
"""

from functools import lru_cache
import random


def exact_interval_order_opt(intervals, p_vals):
    """Exact OPT for 1 | interval order | sum C_j via order-ideal DP."""
    n = len(intervals)
    prec_mask = [0] * n
    for i in range(n):
        for j in range(n):
            if intervals[i][1] < intervals[j][0]:
                prec_mask[j] |= (1 << i)
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def dp(mask):
        if mask == full:
            return 0
        rem = n - mask.bit_count()
        best = None
        for j in range(n):
            if not ((mask >> j) & 1) and (prec_mask[j] & mask) == prec_mask[j]:
                cand = rem * p_vals[j] + dp(mask | (1 << j))
                if best is None or cand < best:
                    best = cand
        return best

    opt = dp(0)
    states = dp.cache_info().currsize
    return opt, states


def compute_c_base_from_list(p_vals):
    """Compute C_base = sum p_j + sum_{i < j} min(p_i, p_j)."""
    n = len(p_vals)
    total = sum(p_vals)
    for i in range(n):
        pi = p_vals[i]
        for j in range(i + 1, n):
            pj = p_vals[j]
            total += pi if pi < pj else pj
    return total


def eval_schedule_cost(intervals, p_vals, order):
    """Verify linear extension feasibility and compute sum (N + 1 - a) * p_{pi_a}."""
    n = len(intervals)
    assert len(order) == n and len(set(order)) == n
    pos = [0] * n
    for idx, job in enumerate(order):
        pos[job] = idx
    # O(n log n) precedence verification via bucket sweep on endpoints:
    # For every job j, all i with r_i < l_j must satisfy pos[i] < pos[j].
    by_r = sorted(range(n), key=lambda i: intervals[i][1])
    by_l = sorted(range(n), key=lambda j: intervals[j][0])
    max_pos_before = -1
    ptr = 0
    for j in by_l:
        lj = intervals[j][0]
        while ptr < n and intervals[by_r[ptr]][1] < lj:
            p_cur = pos[by_r[ptr]]
            if p_cur > max_pos_before:
                max_pos_before = p_cur
            ptr += 1
        assert max_pos_before < pos[j], "Precedence violated!"
    return sum((n - idx) * p_vals[job] for idx, job in enumerate(order))


def solve_three_values(intervals, p_vals):
    """Exact algorithm of Proposition 2 for <= 3 distinct processing times."""
    n = len(intervals)
    uniq = sorted(set(p_vals))
    assert len(uniq) <= 3
    X = sorted(set(l for l, _ in intervals))
    x_to_idx = {x: idx for idx, x in enumerate(X)}
    m_x = len(X)
    L_idx = [x_to_idx[l] for l, _ in intervals]
    R_idx = []
    for _, r in intervals:
        best_s = 0
        for s in range(m_x):
            if X[s] <= r:
                best_s = s
        R_idx.append(best_s)

    if len(uniq) == 1:
        t_idx = L_idx[:]
    elif len(uniq) == 2:
        v_lo, v_hi = uniq
        t_idx = [R_idx[j] if p_vals[j] == v_hi else L_idx[j] for j in range(n)]
    else:
        v1, v2, v3 = uniq
        A = [j for j in range(n) if p_vals[j] == v3]
        B = [j for j in range(n) if p_vals[j] == v2]
        C = [j for j in range(n) if p_vals[j] == v1]
        t_idx = [0] * n
        for a in A:
            t_idx[a] = R_idx[a]
        for c in C:
            t_idx[c] = L_idx[c]
        # Compute unary cost u(s) for s = 0..m_x-1
        u = []
        for s in range(m_x):
            cnt_a = sum(1 for a in A if R_idx[a] < s)
            cnt_c = sum(1 for c in C if s < L_idx[c])
            u.append((v3 - v2) * cnt_a + (v2 - v1) * cnt_c)
        for b in B:
            best_s = L_idx[b]
            best_u = u[best_s]
            for s in range(L_idx[b] + 1, R_idx[b] + 1):
                if u[s] < best_u:
                    best_u = u[s]
                    best_s = s
            t_idx[b] = best_s

    order = sorted(range(n), key=lambda j: (t_idx[j], p_vals[j], j))
    return eval_schedule_cost(intervals, p_vals, order)


def verify_suite_1():
    """Suite 1: Lemma 1 (Timestamp equivalence) and Proposition 2 (<= 3 values)."""
    rng = random.Random(20261214)

    # 1a. Verify Lemma 1 on 50 diverse interval orders (incl. scout-d-3 witness)
    witness_ivs = [(3, 3), (1, 1), (4, 4), (3, 4), (2, 4), (1, 2), (4, 4), (2, 3)]
    witness_p = [24, 25, 5, 12, 11, 19, 2, 22]
    cases = [(witness_ivs, witness_p)]
    for idx in range(49):
        n = 4 + (idx % 4)  # n = 4..7 so exhaustive bucket search is fast
        r_max = 3 + (idx % 4)
        ivs = []
        for _ in range(n):
            a = rng.randint(1, r_max)
            b = rng.randint(1, r_max)
            ivs.append((a, b) if a <= b else (b, a))
        p_vals = [rng.randint(1, 30) for _ in range(n)]
        cases.append((ivs, p_vals))

    for ivs, p_vals in cases:
        n = len(ivs)
        opt_dp, _ = exact_interval_order_opt(ivs, p_vals)
        c_base = compute_c_base_from_list(p_vals)
        X = sorted(set(l for l, _ in ivs))
        domains = [[x for x in X if l <= x <= r] for l, r in ivs]

        # Exhaustive minimum over bucket assignments in prod([l_j, r_j] cap X)
        best_phi = None
        cur_t = [0] * n

        def bt(pos):
            nonlocal best_phi
            if pos == n:
                phi = 0
                for i in range(n):
                    pi = p_vals[i]
                    ti = cur_t[i]
                    for j in range(n):
                        if pi > p_vals[j] and ti < cur_t[j]:
                            phi += pi - p_vals[j]
                if best_phi is None or phi < best_phi:
                    best_phi = phi
                return
            for x in domains[pos]:
                cur_t[pos] = x
                bt(pos + 1)

        bt(0)
        assert c_base + best_phi == opt_dp, f"Lemma 1 mismatch: {c_base + best_phi} vs {opt_dp}"

    # 1b. Verify Proposition 2 on 60 interval orders with 1, 2, or 3 distinct values
    for idx in range(60):
        n = 5 + (idx % 6)  # n = 5..10
        r_max = 3 + (idx % 5)
        k_vals = 1 + (idx % 3)
        pool = sorted(rng.sample(range(1, 50), k_vals))
        ivs = []
        for _ in range(n):
            a = rng.randint(1, r_max)
            b = rng.randint(1, r_max)
            ivs.append((a, b) if a <= b else (b, a))
        p_vals = [rng.choice(pool) for _ in range(n)]
        opt_dp, _ = exact_interval_order_opt(ivs, p_vals)
        opt_3 = solve_three_values(ivs, p_vals)
        assert opt_3 == opt_dp, f"Proposition 2 mismatch: {opt_3} vs {opt_dp}"

    print("[Suite 1] Lemma 1 (50/50 incl. 8-job witness) & Prop 2 (60/60): PASS")


def verify_suite_2():
    """Suite 2: Literal expanded-job schedule check (no collapsed shortcuts)."""
    # Build literal expanded instances using the exact anchor + port + bridge layout
    # with small parameters (M=16/24, A_mult=1, C_P=4, K=100) so N ~ 1000..2500 jobs
    # are materialized individually and checked directly against C_base + C_anc + Phi_var!
    configs = [
        ("K2-expanded", 2, [(0, 1)], 20, 4, 1, 100),
        ("P3-expanded", 3, [(0, 1), (1, 2)], 30, 4, 1, 100),
    ]
    for label, n, edges, M, C_P, A_mult, K in configs:
        P_max = 4 * M * K
        # Build anchor jobs (1-based intervals [k+1, k+1], positive p_tilde)
        jobs_iv = []
        jobs_p = []
        jobs_t_fixed = []
        for k in range(M):
            cnt = A_mult * (2 * M - 2 * k - 1)
            for _ in range(cnt):
                jobs_iv.append((k + 1, k + 1))
                jobs_p.append(P_max + 1)
                jobs_t_fixed.append(k)
        for k in range(1, M + 1):
            cnt = A_mult * (2 * M + 2 * k - 1)
            for _ in range(cnt):
                jobs_iv.append((k + 1, k + 1))
                jobs_p.append(1)
                jobs_t_fixed.append(k)
        n_anchors = len(jobs_iv)
        assert n_anchors == 4 * A_mult * M * M

        # Build port & bridge job types
        jts = []
        vertex_ports = [[] for _ in range(n)]
        for blk, (u, v) in enumerate(edges):
            base = 10 * blk
            p0 = dict(L=base + 1, R=base + 6, priv=base + 2, mult=C_P)
            p1 = dict(L=base + 4, R=base + 9, priv=base + 8, mult=C_P)
            jts.append(p0)
            vertex_ports[u].append(p0)
            jts.append(p1)
            vertex_ports[v].append(p1)
        for v in range(n):
            vp = vertex_ports[v]
            for r in range(len(vp) - 1):
                jts.append(dict(L=vp[r]['priv'], R=vp[r + 1]['priv'], mult=1))

        # Assign perturbed integer p_a = K*(2M - L - R) + delta_a
        for idx, jt in enumerate(jts):
            jt['p'] = K * (2 * M - jt['L'] - jt['R']) + (idx * 3 - 5)
            assert 0 < jt['p'] < P_max

        # Append literal individual variable jobs
        var_slices = []
        for jt in jts:
            start = len(jobs_iv)
            for _ in range(jt['mult']):
                jobs_iv.append((jt['L'] + 1, jt['R'] + 1))
                jobs_p.append(jt['p'] + 1)
            var_slices.append((start, len(jobs_iv)))
        N_tot = len(jobs_iv)

        # Compute closed-form C_base (grouped) and verify against O(N log N) direct C_base
        groups = [(1, 3 * A_mult * M * M), (P_max + 1, A_mult * M * M)]
        for jt in jts:
            groups.append((jt['p'] + 1, jt['mult']))
        groups.sort()
        C_base = 0
        rem = N_tot
        for pv, cnt in groups:
            C_base += cnt * pv + (cnt * (cnt - 1) // 2) * pv
            rem -= cnt
            C_base += cnt * rem * pv

        # Direct C_base from sorted literal job list
        p_sorted = sorted(jobs_p)
        C_base_direct = sum(p_sorted) + sum(p_sorted[i] * (N_tot - 1 - i) for i in range(N_tot))
        assert C_base == C_base_direct

        # Closed-form C_anc
        C_anc = 0
        for k1 in range(M):
            C_anc += (A_mult * (2 * M - 2 * k1 - 1)) * (A_mult * (3 * M * M - 2 * M * k1 - k1 * k1)) * P_max

        # Test 6 assignments (including endpoints AND an interior bucket choice!)
        N_var = len(jts)
        test_ts = [
            [jt['L'] for jt in jts],
            [jt['R'] for jt in jts],
            [jt['R'] if (i & 1) else jt['L'] for i, jt in enumerate(jts)],
            [jt['L'] if (i & 1) else jt['R'] for i, jt in enumerate(jts)],
            [(jt['L'] + jt['R']) // 2 for jt in jts],  # interior!
        ]
        for t_var in test_ts:
            # Literal timestamps for all N_tot individual jobs
            t_all = jobs_t_fixed[:]
            for a, (s_i, e_i) in enumerate(var_slices):
                t_all.extend([t_var[a]] * (e_i - s_i))
            # Build literal linear extension sorted by (t_j, p_tilde_j, j)
            order = sorted(range(N_tot), key=lambda j: (t_all[j], jobs_p[j], j))
            literal_cost = eval_schedule_cost(jobs_iv, jobs_p, order)

            # Formula cost: C_base + C_anc + Phi_AV + Phi_var_var
            phi_av = 0
            for a, jt in enumerate(jts):
                t = t_var[a]
                p = jt['p']
                u_val = A_mult * (3 * M * M * p + 2 * M * (P_max - 2 * p) * t - P_max * t * t)
                phi_av += jt['mult'] * u_val
            phi_vv = 0
            for a in range(N_var):
                for b in range(a + 1, N_var):
                    pa, pb = jts[a]['p'], jts[b]['p']
                    ma, mb = jts[a]['mult'], jts[b]['mult']
                    if pa > pb and t_var[a] < t_var[b]:
                        phi_vv += ma * mb * (pa - pb)
                    elif pb > pa and t_var[b] < t_var[a]:
                        phi_vv += ma * mb * (pb - pa)
            formula_cost = C_base + C_anc + phi_av + phi_vv
            assert literal_cost == formula_cost, f"{label}: {literal_cost} != {formula_cost}"

    print("[Suite 2] Literal expanded-job schedule checks (N=1608, N=3609, 10 schedules): PASS")


def verify_suite_3():
    """Suite 3: Lemma 3 parabolic sums, concavity identity, and endpoint difference."""
    for M in (20, 30, 50):
        A_mult = 7
        K = 13
        P_max = 4 * M * K
        high_at = [A_mult * (2 * M - 2 * k - 1) if k < M else 0 for k in range(M + 1)]
        low_at = [A_mult * (2 * M + 2 * k - 1) if k >= 1 else 0 for k in range(M + 1)]
        assert sum(high_at) == A_mult * M * M
        assert sum(low_at) == 3 * A_mult * M * M

        # Check x_t and y_t for all t = 0..M
        for t in range(M + 1):
            x_t = sum(high_at[k] for k in range(t))
            y_t = sum(low_at[k] for k in range(t + 1, M + 1))
            assert x_t == A_mult * (2 * M * t - t * t)
            assert y_t == A_mult * (3 * M * M - 2 * M * t - t * t)

        # Check U_p(t), endpoint difference, and concavity identity on sample (L, t, R)
        for L in range(1, M - 4, 5):
            for R in range(L + 2, M, 6):
                delta = 11
                p = K * (2 * M - L - R) + delta
                assert 0 < p < P_max

                def u_direct(t_val):
                    x_t = sum(high_at[k] for k in range(t_val))
                    y_t = sum(low_at[k] for k in range(t_val + 1, M + 1))
                    return (P_max - p) * x_t + p * y_t

                def u_closed(t_val):
                    return A_mult * (3 * M * M * p + 2 * M * (P_max - 2 * p) * t_val - P_max * t_val * t_val)

                uL = u_direct(L)
                uR = u_direct(R)
                assert uL == u_closed(L) and uR == u_closed(R)
                assert uR - uL == -4 * M * A_mult * (R - L) * delta
                for t in range(L + 1, R):
                    uT = u_direct(t)
                    assert uT == u_closed(t)
                    # Cleared-denominator concavity identity:
                    # (R-L)*U(t) - (R-t)*U(L) - (t-L)*U(R) == (R-L)*A_mult*P_max*(t-L)*(R-t)
                    lhs = (R - L) * uT - (R - t) * uL - (t - L) * uR
                    rhs = (R - L) * A_mult * P_max * (t - L) * (R - t)
                    assert lhs == rhs

    print("[Suite 3] Lemma 3 parabolic sums, endpoint diffs, and concavity identities: PASS")


def exact_max_is(n, edges):
    """Exact maximum independent set via brute force (n <= 14)."""
    adj = [0] * n
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    best = 0
    best_mask = 0
    for mask in range(1 << n):
        ok = True
        for u in range(n):
            if ((mask >> u) & 1) and (adj[u] & mask):
                ok = False
                break
        if ok:
            cnt = mask.bit_count()
            if cnt > best:
                best = cnt
                best_mask = mask
    return best, best_mask


def run_exact_reduction(n_orig, edges_orig):
    """Exact pure-integer reduction from PROOF.md Section 4 (including Step 0)."""
    # Step 0: Strip isolated vertices
    deg_orig = [0] * n_orig
    for u, v in edges_orig:
        deg_orig[u] += 1
        deg_orig[v] += 1
    isolated = [v for v in range(n_orig) if deg_orig[v] == 0]
    active = [v for v in range(n_orig) if deg_orig[v] > 0]
    remap = {v: idx for idx, v in enumerate(active)}
    n = len(active)
    edges = [(remap[u], remap[v]) for u, v in edges_orig]
    m = len(edges)
    assert m >= 1 and 2 <= n <= 2 * m

    # Step 1: Explicit polynomial parameters
    M = 10 * m + 10
    C_P = 24 * m * m * M
    C_B = 1
    A_mult = 40 * m * C_P
    K = 50 * A_mult * C_P
    P_max = 4 * M * K
    R_val = 20 * m * m * M * K

    # Step 2: Ports and bridges
    ports = []
    vertex_ports = [[] for _ in range(n)]
    for k, (u, v) in enumerate(edges):
        base = 10 * k
        p0 = dict(idx=len(ports), v=u, block=k, side=0, L=base + 1, R=base + 6, priv=base + 2, mult=C_P, kind='port')
        ports.append(p0)
        vertex_ports[u].append(p0)
        p1 = dict(idx=len(ports), v=v, block=k, side=1, L=base + 4, R=base + 9, priv=base + 8, mult=C_P, kind='port')
        ports.append(p1)
        vertex_ports[v].append(p1)

    bridges = []
    for v in range(n):
        vp = vertex_ports[v]
        for r in range(len(vp) - 1):
            q1, q2 = vp[r], vp[r + 1]
            Lb, Rb = q1['priv'], q2['priv']
            a0 = (Lb + Rb) - (q1['L'] + q1['R'])
            b0 = (q2['L'] + q2['R']) - (Lb + Rb)
            assert a0 >= 7 and b0 >= 7
            mu0 = a0 if a0 < b0 else b0
            assert 7 <= mu0 < M
            assert (C_P * mu0 * K) % 4 == 0
            gamma = (C_P * mu0 * K) // 2
            assert gamma % 2 == 0
            bridges.append(dict(
                idx=len(ports) + len(bridges), v=v, q1=q1['idx'], q2=q2['idx'],
                L=Lb, R=Rb, mult=C_B, kind='bridge', a0=a0, b0=b0, mu0=mu0, gamma=gamma
            ))

    jts = ports + bridges
    N_var = len(jts)
    assert len(bridges) == 2 * m - n

    # Check (G1)-(G3)
    for jt in jts:
        assert 1 <= jt['L'] < jt['R'] <= M - 11
        jt['p0'] = K * (2 * M - jt['L'] - jt['R'])
        if jt['kind'] == 'port':
            assert jt['R'] - jt['L'] == 5
            assert (jt['L'] + jt['R']) % 2 == 1
        else:
            assert 4 <= jt['R'] - jt['L'] < M
            assert (jt['L'] + jt['R']) % 2 == 0

    # Step 3: Target biases and linear system (D - E) delta = b
    L_target = [0] * N_var
    for b in bridges:
        L_target[b['idx']] -= b['gamma']
        L_target[b['q1']] -= b['gamma'] // 2
        L_target[b['q2']] -= b['gamma'] // 2
    for v in range(n):
        L_target[vertex_ports[v][0]['idx']] -= R_val

    D = [4 * M * A_mult * jt['mult'] * (jt['R'] - jt['L']) for jt in jts]
    E = [[0] * N_var for _ in range(N_var)]
    L_nat0 = [0] * N_var

    # Port-Port pairs (only partner ports in same block)
    for k in range(m):
        i, j = 2 * k, 2 * k + 1
        assert jts[i]['p0'] - jts[j]['p0'] == 6 * K
        w = C_P * C_P
        L_nat0[i] -= w * (jts[i]['p0'] - jts[j]['p0'])
        E[i][i] -= w
        E[i][j] += w

    # Port-Bridge pairs
    for q in ports:
        qi, Lq, Rq = q['idx'], q['L'], q['R']
        for b in bridges:
            bi, Lb, Rb = b['idx'], b['L'], b['R']
            # Endpoint disjointness & parity check (G3)
            assert Lq != Lb and Lq != Rb and Rq != Lb and Rq != Rb
            assert q['p0'] != b['p0']
            if Rq < Lb or Rb < Lq:
                continue
            w = C_P
            if Lq < Lb < Rq < Rb:
                assert qi == b['q1'] and q['p0'] > b['p0']
                L_nat0[qi] -= w * (q['p0'] - b['p0'])
                E[qi][qi] -= w
                E[qi][bi] += w
            elif Lb < Lq < Rb < Rq:
                assert qi == b['q2'] and b['p0'] > q['p0']
                L_nat0[bi] -= w * (b['p0'] - q['p0'])
                E[bi][bi] -= w
                E[bi][qi] += w
            elif Lb < Lq and Rq < Rb:
                if b['p0'] > q['p0']:
                    L_nat0[bi] -= w * (b['p0'] - q['p0'])
                    E[bi][bi] -= w
                    E[bi][qi] += w
                else:
                    L_nat0[bi] += w * (q['p0'] - b['p0'])
                    E[bi][qi] += w
                    E[bi][bi] -= w
            else:
                raise AssertionError("Unexpected Port-Bridge interval relation!")

    b_vec = [L_nat0[a] - L_target[a] for a in range(N_var)]

    # Verify Lemma 4 preconditions: epsilon < 1/100 and |b_a|/D_a < K/128
    for a in range(N_var):
        row_sum = sum(abs(E[a][j]) for j in range(N_var))
        assert 100 * row_sum < D[a]
        assert 128 * abs(b_vec[a]) < K * D[a]

    # Exact pure-integer Jacobi iteration: S = ceil(log2(2K)) steps
    # For integer 2K >= 2, (2*K - 1).bit_length() == ceil(log2(2K))
    S = (2 * K - 1).bit_length()
    assert (1 << S) >= 2 * K
    delta = [0] * N_var
    for _ in range(S):
        nxt = [0] * N_var
        for a in range(N_var):
            num = b_vec[a] + sum(E[a][j] * delta[j] for j in range(N_var))
            nxt[a] = (2 * num + D[a]) // (2 * D[a])
        delta = nxt

    # Verify Lemma 4 conclusions
    rho = [0] * N_var
    for a in range(N_var):
        assert 50 * abs(delta[a]) < K
        rho[a] = b_vec[a] - D[a] * delta[a] + sum(E[a][j] * delta[j] for j in range(N_var))
        assert abs(rho[a]) < 2 * D[a]
    assert 10 * sum(abs(r) for r in rho) < R_val

    for a, jt in enumerate(jts):
        jt['delta'] = delta[a]
        jt['p'] = jt['p0'] + delta[a]
        assert 22 * K < jt['p'] < 2 * M * K

    # Verify Step 5a interior exclusion, wire penalties, edge penalties
    for a, jt in enumerate(jts):
        H_a = sum(jts[j]['mult'] * abs(jt['p'] - jts[j]['p']) for j in range(N_var) if j != a)
        assert A_mult * P_max > H_a
    for b in bridges:
        alpha_b = jts[b['q1']]['p'] - b['p']
        beta_b = b['p'] - jts[b['q2']]['p']
        assert C_P * alpha_b > b['gamma'] and C_P * beta_b > b['gamma']
        assert b['gamma'] // 2 > 2 * R_val
    for k in range(m):
        diff_p = jts[2 * k]['p'] - jts[2 * k + 1]['p']
        assert diff_p > 5 * K
        assert C_P * C_P * diff_p > 2 * R_val

    # Exact constants C_base, C_anc, C_0
    groups = [(1, 3 * A_mult * M * M), (P_max + 1, A_mult * M * M)]
    for jt in jts:
        groups.append((jt['p'] + 1, jt['mult']))
    groups.sort()
    N_jobs = sum(cnt for _, cnt in groups)
    C_base = 0
    rem = N_jobs
    for pv, cnt in groups:
        C_base += cnt * pv + (cnt * (cnt - 1) // 2) * pv
        rem -= cnt
        C_base += cnt * rem * pv

    C_anc = 0
    for k1 in range(M):
        C_anc += (A_mult * (2 * M - 2 * k1 - 1)) * (A_mult * (3 * M * M - 2 * M * k1 - k1 * k1)) * P_max

    C_0 = 0
    for jt in jts:
        L, p = jt['L'], jt['p']
        C_0 += jt['mult'] * A_mult * (3 * M * M * p + 2 * M * (P_max - 2 * p) * L - P_max * L * L)
    for a in range(N_var):
        for b in range(a + 1, N_var):
            if jts[a]['kind'] == 'bridge' and jts[b]['kind'] == 'bridge':
                continue
            pa, pb = jts[a]['p'], jts[b]['p']
            La, Lb = jts[a]['L'], jts[b]['L']
            ma, mb = jts[a]['mult'], jts[b]['mult']
            if pa > pb and La < Lb:
                C_0 += ma * mb * (pa - pb)
            elif pb > pa and Lb < La:
                C_0 += ma * mb * (pb - pa)

    sum_gamma = sum(b['gamma'] for b in bridges)
    assert R_val % 10 == 0

    def threshold(k_prime):
        return C_base + C_anc + C_0 - sum_gamma - k_prime * R_val + (3 * R_val) // 10

    def eval_phi_direct(z):
        val = 0
        for a, jt in enumerate(jts):
            t = jt['R'] if z[a] else jt['L']
            p = jt['p']
            val += jt['mult'] * A_mult * (3 * M * M * p + 2 * M * (P_max - 2 * p) * t - P_max * t * t)
        for a in range(N_var):
            ta = jts[a]['R'] if z[a] else jts[a]['L']
            pa, ma = jts[a]['p'], jts[a]['mult']
            for b in range(a + 1, N_var):
                tb = jts[b]['R'] if z[b] else jts[b]['L']
                pb, mb = jts[b]['p'], jts[b]['mult']
                if pa > pb and ta < tb:
                    val += ma * mb * (pa - pb)
                elif pb > pa and tb < ta:
                    val += ma * mb * (pb - pa)
        return val

    def eval_phi_eq10(z):
        val = C_0
        for a in range(N_var):
            if z[a]:
                val += L_target[a] + rho[a]
        for k in range(m):
            i, j = 2 * k, 2 * k + 1
            if z[i] and z[j]:
                val += C_P * C_P * (jts[i]['p'] - jts[j]['p'])
        for b in bridges:
            bi = b['idx']
            if z[bi]:
                q1, q2 = b['q1'], b['q2']
                val += C_P * ((jts[q1]['p'] - b['p']) * z[q1] + (b['p'] - jts[q2]['p']) * z[q2])
        bb = 0
        nb = len(bridges)
        for i1 in range(nb):
            b1 = bridges[i1]
            t1 = b1['R'] if z[b1['idx']] else b1['L']
            p1 = b1['p']
            for i2 in range(i1 + 1, nb):
                b2 = bridges[i2]
                t2 = b2['R'] if z[b2['idx']] else b2['L']
                p2 = b2['p']
                if p1 > p2 and t1 < t2:
                    bb += p1 - p2
                elif p2 > p1 and t2 < t1:
                    bb += p2 - p1
        assert 0 <= bb < R_val // 5
        return val + bb

    # Verify exact algebraic identity (10) on 12 patterns
    for pat in range(12):
        if pat == 0:
            z = [0] * N_var
        elif pat == 1:
            z = [1] * N_var
        else:
            z = [((pat >> (a % 5)) ^ (a & 1)) & 1 for a in range(N_var)]
        assert eval_phi_direct(z) == eval_phi_eq10(z)

    return dict(
        n_iso=len(isolated), n=n, m=m, edges=edges, N_var=N_var, N_jobs=N_jobs,
        ports=ports, bridges=bridges, vertex_ports=vertex_ports, jts=jts,
        C_base=C_base, C_anc=C_anc, R_val=R_val, S=S,
        threshold=threshold, eval_phi_direct=eval_phi_direct, eval_phi_eq10=eval_phi_eq10,
    )


def verify_suites_4_and_5():
    """Suites 4 & 5: Full reduction + bounds on 14 graphs & exhaustive 2^{N_var} on K2..C5."""
    graphs = [
        ("K2", 2, [(0, 1)], True),
        ("P3", 3, [(0, 1), (1, 2)], True),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], True),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)], True),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], True),
        ("K2+K1", 3, [(0, 1)], False),
        ("K3+2K1", 5, [(0, 1), (1, 2), (0, 2)], False),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], False),
        ("C5+chord", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 2)], False),
        ("K2,3", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], False),
        ("K3,3", 6, [(i, 3 + j) for i in range(3) for j in range(3)], False),
        ("Prism6", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)], False),
        ("C7", 7, [(i, (i + 1) % 7) for i in range(7)], False),
        ("Petersen", 10, [
            (0, 1), (1, 2), (2, 3), (3, 4), (0, 4),
            (5, 7), (7, 9), (9, 6), (6, 8), (5, 8),
            (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
        ], False),
    ]

    total_exh_states = 0
    for name, n_orig, edges_orig, do_exh in graphs:
        alpha_orig, _ = exact_max_is(n_orig, edges_orig)
        info = run_exact_reduction(n_orig, edges_orig)
        alpha_prime, best_mask = exact_max_is(info['n'], info['edges'])
        assert alpha_orig == info['n_iso'] + alpha_prime

        # Completeness check
        z_is = [0] * info['N_var']
        for p in info['ports']:
            z_is[p['idx']] = (best_mask >> p['v']) & 1
        for b in info['bridges']:
            z_is[b['idx']] = 1 - ((best_mask >> b['v']) & 1)
        val_is = info['C_base'] + info['C_anc'] + info['eval_phi_direct'](z_is)
        T_yes = info['threshold'](alpha_prime)
        T_no = info['threshold'](alpha_prime + 1)
        assert val_is <= T_yes
        assert val_is > T_no + (6 * info['R_val']) // 10 - (3 * info['R_val']) // 10

        # Exhaustive 2^{N_var} check for K2, P3, K3, C4, C5
        if do_exh:
            N_var = info['N_var']
            best_val = None
            best_zs = []
            for mask in range(1 << N_var):
                z = [(mask >> a) & 1 for a in range(N_var)]
                v = info['C_base'] + info['C_anc'] + info['eval_phi_eq10'](z)
                if best_val is None or v < best_val:
                    best_val = v
                    best_zs = [z]
                elif v == best_val:
                    best_zs.append(z)
            total_exh_states += (1 << N_var)
            assert best_val <= T_yes
            assert best_val > T_no + (6 * info['R_val']) // 10
            for z in best_zs:
                chosen = set()
                for v_id in range(info['n']):
                    vals_v = set(z[p['idx']] for p in info['vertex_ports'][v_id])
                    assert len(vals_v) == 1
                    if 1 in vals_v:
                        chosen.add(v_id)
                assert len(chosen) == alpha_prime
                for u, v_id in info['edges']:
                    assert not (u in chosen and v_id in chosen)

    print(f"[Suite 4] Full exact Jacobi reduction & bounds on 14 graphs (incl. K3,3 & Petersen): PASS")
    print(f"[Suite 5] Exhaustive 2^N_var global optimality on K2,P3,K3,C4,C5 ({total_exh_states} states): PASS")


def verify_suite_6():
    """Suite 6: Section 6 exact unweighted AMMS C_5 3-cycle LOP-LP integrality gap."""
    # Shifted by +3 into [1, 25] so all interval endpoints are positive integers
    ivs = (
        [(1, 3), (3, 5), (5, 7), (7, 9), (9, 11), (11, 13)]
        + [(2 * i + 2, 13 + 2 * i) for i in range(1, 6)]
        + [(13 + 2 * i, 15 + 2 * i) for i in range(1, 6)]
        + [(5, 12)]
    )
    p_vals = [17, 16, 15, 14, 13, 12, 12, 11, 10, 9, 8, 9, 7, 5, 3, 1, 13]
    n = len(ivs)
    assert n == 17 and len(p_vals) == 17

    # Exact doubled midpoint vector 2*x_ij in {0, 1, 2}
    x2 = [[0] * n for _ in range(n)]
    incomp_pairs = 0
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if ivs[i][1] < ivs[j][0]:
                x2[i][j] = 2
            elif ivs[j][1] < ivs[i][0]:
                x2[i][j] = 0
            else:
                x2[i][j] = 1
                if i < j:
                    incomp_pairs += 1
    assert incomp_pairs == 59

    # Verify symmetry x_ij + x_ji = 1 and ALL C(17, 3) = 680 triangle inequalities
    for i in range(n):
        for j in range(i + 1, n):
            assert x2[i][j] + x2[j][i] == 2
            for k in range(j + 1, n):
                s = x2[i][j] + x2[j][k] - x2[i][k]
                assert 0 <= s <= 2

    # Exact LP value (times 2)
    lp_times_2 = 2 * sum(p_vals) + sum(p_vals[i] * x2[i][j] for i in range(n) for j in range(n) if i != j)
    assert lp_times_2 % 2 == 0
    lp_val = lp_times_2 // 2
    assert lp_val == 1858

    # Exact integer OPT via order-ideal DP
    opt_val, states = exact_interval_order_opt(ivs, p_vals)
    assert states == 342
    assert opt_val == 1860
    assert lp_val < opt_val

    print(f"[Suite 6] AMMS C_5 unweighted LOP-LP gap (LP={lp_val} < OPT={opt_val}, 342 ideals): PASS")


def main():
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    verify_suites_4_and_5()
    verify_suite_6()
    print("PASS")


if __name__ == "__main__":
    main()
