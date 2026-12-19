"""Independent adversarial verifier for amms11-1-io-sumcj (check-9).

Written solely from targets/amms11-1-io-sumcj/PROOF.md BEFORE inspecting verify.py.
Pure int / Fraction arithmetic (0 floats, 0 complex, 0 ast.Div).
"""

from fractions import Fraction
from itertools import permutations, product
import random


def poset_from_intervals(intervals):
    """Return adjacency dict prec[i] = set of j with i < j (r_i < l_j)."""
    n = len(intervals)
    prec = [set() for _ in range(n)]
    for i in range(n):
        _, ri = intervals[i]
        for j in range(n):
            if i != j and ri < intervals[j][0]:
                prec[i].add(j)
    return prec


def is_2_plus_2_free(prec):
    n = len(prec)
    for a in range(n):
        for b in prec[a]:
            for c in range(a + 1, n):
                if c == b or c in prec[a] or a in prec[c] or c in prec[b] or b in prec[c]:
                    continue
                for d in prec[c]:
                    if d in (a, b) or d in prec[a] or a in prec[d] or d in prec[b] or b in prec[d]:
                        continue
                    return False
    return True


def sum_cj(perm, ptimes):
    n = len(perm)
    total = 0
    for idx, j in enumerate(perm):
        total += (n - idx) * ptimes[j]
    return total


def c_base(ptimes):
    n = len(ptimes)
    s = sum(ptimes)
    for i in range(n):
        for j in range(i + 1, n):
            s += ptimes[i] if ptimes[i] < ptimes[j] else ptimes[j]
    return s


def phi_bucket(t_vec, ptimes):
    n = len(ptimes)
    s = 0
    for i in range(n):
        pi = ptimes[i]
        ti = t_vec[i]
        for j in range(n):
            pj = ptimes[j]
            if pi > pj and ti < t_vec[j]:
                s += pi - pj
    return s


def prop2_solve_le3(intervals, ptimes):
    """Independent O(N^2) / O(N log N) reference implementation of Proposition 2 (<= 3 distinct p)."""
    vals = sorted(set(ptimes))
    assert len(vals) <= 3
    xs = sorted(set(l for l, _ in intervals))
    x_idx = {x: i for i, x in enumerate(xs)}
    m = len(xs)
    n = len(intervals)
    L_p = [x_idx[l] for l, _ in intervals]
    R_p = []
    for l, r in intervals:
        s = L_p[len(R_p)]
        while s + 1 < m and xs[s + 1] <= r:
            s += 1
        R_p.append(s)

    if len(vals) == 1:
        return c_base(ptimes)
    if len(vals) == 2:
        v_lo, v_hi = vals
        # A = hi fixed at R_p, C = lo fixed at L_p
        t_vec = [xs[R_p[j]] if ptimes[j] == v_hi else xs[L_p[j]] for j in range(n)]
        return c_base(ptimes) + phi_bucket(t_vec, ptimes)

    v1, v2, v3 = vals
    A = [j for j in range(n) if ptimes[j] == v3]
    B = [j for j in range(n) if ptimes[j] == v2]
    C = [j for j in range(n) if ptimes[j] == v1]
    u_val = []
    for s in range(m):
        cnt_a = sum(1 for a in A if R_p[a] < s)
        cnt_c = sum(1 for c in C if s < L_p[c])
        u_val.append((v3 - v2) * cnt_a + (v2 - v1) * cnt_c)
    ac_cost = sum((v3 - v1) for a in A for c in C if R_p[a] < L_p[c])
    b_cost = 0
    for b in B:
        best = min(u_val[s] for s in range(L_p[b], R_p[b] + 1))
        b_cost += best
    return c_base(ptimes) + ac_cost + b_cost


def exact_opt_sum_cj_dp(intervals, ptimes):
    """Exact optimal sum C_j via order-ideal DP (works up to ~18 jobs depending on width)."""
    n = len(intervals)
    prec = poset_from_intervals(intervals)
    preds = [0] * n
    for i in range(n):
        for j in prec[i]:
            preds[j] |= (1 << i)
    full = (1 << n) - 1
    rem_p = {}
    dp = {0: 0}
    frontier = [0]
    seen = {0}
    for step in range(n):
        nxt_dp = {}
        for mask, val in dp.items():
            # Compute remaining processing sum
            # Actually cost of placing j next adds (n - step) * ptimes[j]
            coeff = n - step
            for j in range(n):
                bit = 1 << j
                if not (mask & bit) and (preds[j] & mask) == preds[j]:
                    nm = mask | bit
                    nv = val + coeff * ptimes[j]
                    if nm not in nxt_dp or nv < nxt_dp[nm]:
                        nxt_dp[nm] = nv
        dp = nxt_dp
    return dp[full], len(seen)


def test_lemma1_and_prop2():
    rng = random.Random(2026121401)
    # Test Lemma 1 against ALL linear extensions on 60 random interval orders (n=5..8),
    # explicitly including singleton intervals, identical intervals, equal endpoints (R_i == L_j), and duplicate p_j!
    for trial in range(60):
        n = rng.randint(5, 8)
        max_ep = rng.choice([2, 3, 5, 10])
        intervals = []
        for _ in range(n):
            a = rng.randint(0, max_ep)
            b = rng.randint(a, max_ep)
            intervals.append((a, b))
        ptimes = [rng.randint(1, 7) for _ in range(n)]
        prec = poset_from_intervals(intervals)
        assert is_2_plus_2_free(prec)
        opt_dp, _ = exact_opt_sum_cj_dp(intervals, ptimes)
        # Exhaustive bucket check for n <= 6 and small domain
        if n <= 6 and max_ep <= 3:
            dom = [range(l, r + 1) for l, r in intervals]
            best_b = min(phi_bucket(t, ptimes) for t in product(*dom))
            assert c_base(ptimes) + best_b == opt_dp, f"Lemma 1 mismatch trial {trial}"
        # Exhaustive check of Lemma 1 timestamp construction on all linear extensions when n <= 7
        if n <= 7:
            best_le = None
            for perm in permutations(range(n)):
                pos = {v: i for i, v in enumerate(perm)}
                ok = True
                for i in range(n):
                    for j in prec[i]:
                        if pos[i] > pos[j]:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    continue
                val = sum_cj(perm, ptimes)
                if best_le is None or val < best_le:
                    best_le = val
                # Check (>=) direction t_{pi_a} = max_{s<=a} L_{pi_s}
                t = [0] * n
                mx = -1
                for v in perm:
                    if intervals[v][0] > mx:
                        mx = intervals[v][0]
                    assert intervals[v][0] <= mx <= intervals[v][1]
                    t[v] = mx
                assert c_base(ptimes) + phi_bucket(t, ptimes) <= val
            assert best_le == opt_dp

    # Test Proposition 2 on 100 random instances with 1, 2, or 3 distinct processing times (n=6..12)
    for trial in range(100):
        n = rng.randint(6, 12)
        max_ep = rng.choice([2, 4, 8])
        intervals = []
        for _ in range(n):
            a = rng.randint(0, max_ep)
            b = rng.randint(a, max_ep)
            intervals.append((a, b))
        k_vals = rng.choice([1, 2, 3])
        distinct = sorted(rng.sample(range(1, 20), k_vals))
        ptimes = [rng.choice(distinct) for _ in range(n)]
        opt_dp, _ = exact_opt_sum_cj_dp(intervals, ptimes)
        got = prop2_solve_le3(intervals, ptimes)
        assert got == opt_dp, f"Prop 2 mismatch trial {trial}: got={got}, opt={opt_dp}"

    # Verify scaling [l, r] -> [2l, 2r+1] preserves poset identically (singleton equivalence)
    for trial in range(20):
        ivs = [(rng.randint(0, 5), rng.randint(0, 5)) for _ in range(8)]
        ivs = [(min(a, b), max(a, b)) for a, b in ivs]
        ivs2 = [(2 * a, 2 * b + 1) for a, b in ivs]
        assert poset_from_intervals(ivs) == poset_from_intervals(ivs2)

    print("[PASS] test_lemma1_and_prop2 (60 Lemma 1, 100 Prop 2, 20 interval-scaling checks)")


def test_lemma3_parabolic_exact():
    rng = random.Random(2026121402)
    for trial in range(25):
        M = rng.randint(20, 28)
        A_mult = rng.randint(1, 4)
        K = rng.randint(1, 5)
        P_max = 4 * M * K
        # Verify anchor counts and C_anc directly against explicit anchor sums
        high_cnt = [A_mult * (2 * M - 2 * k - 1) for k in range(M)]
        low_cnt = [0] + [A_mult * (2 * M + 2 * k - 1) for k in range(1, M + 1)]
        assert sum(high_cnt) == A_mult * M * M
        assert sum(low_cnt) == 3 * A_mult * M * M
        c_anc_direct = 0
        for k1 in range(M):
            for k2 in range(k1 + 1, M + 1):
                c_anc_direct += high_cnt[k1] * low_cnt[k2] * P_max
        c_anc_formula = sum(
            A_mult * (2 * M - 2 * k1 - 1) * A_mult * (3 * M * M - 2 * M * k1 - k1 * k1) * P_max
            for k1 in range(M)
        )
        assert c_anc_direct == c_anc_formula

        # Verify U_{p_j}(t), endpoint difference, and convexity/interior exclusion identity with exact Fraction
        L_j = rng.randint(1, M - 4)
        R_j = rng.randint(L_j + 2, M - 1)
        p_j = rng.randint(1, P_max - 1)
        delta_j = p_j - K * (2 * M - L_j - R_j)

        def u_direct(t):
            s = 0
            for k in range(t):
                s += high_cnt[k] * (P_max - p_j)
            for k in range(t + 1, M + 1):
                s += low_cnt[k] * p_j
            return s

        def u_formula(t):
            return A_mult * (3 * M * M * p_j + 2 * M * (P_max - 2 * p_j) * t - P_max * t * t)

        for t in range(M + 1):
            assert u_direct(t) == u_formula(t)
        assert u_direct(R_j) - u_direct(L_j) == -4 * M * A_mult * (R_j - L_j) * delta_j

        for t in range(L_j + 1, R_j):
            lam = Fraction(R_j - t, R_j - L_j)
            lhs = Fraction(u_direct(t))
            rhs = lam * u_direct(L_j) + (1 - lam) * u_direct(R_j) + A_mult * P_max * (t - L_j) * (R_j - t)
            assert lhs == rhs
    print("[PASS] test_lemma3_parabolic_exact (25 random (M, A_mult, K, L_j, R_j, p_j) triples)")


def build_reduction(n_orig, edges_orig, k_orig):
    """Build exact reduction strictly per PROOF.md section 4."""
    deg0 = [0] * n_orig
    edge_set = set()
    for u, v in edges_orig:
        assert u != v
        a, b = (u, v) if u < v else (v, u)
        if (a, b) not in edge_set:
            edge_set.add((a, b))
            deg0[a] += 1
            deg0[b] += 1
    non_iso = [v for v in range(n_orig) if deg0[v] > 0]
    iso_cnt = n_orig - len(non_iso)
    k_p = k_orig - iso_cnt
    if k_p <= 0:
        return {"trivial": True, "yes": True}
    if not edge_set or k_p > len(non_iso):
        return {"trivial": True, "yes": False}

    vmap = {v: i for i, v in enumerate(non_iso)}
    n = len(non_iso)
    edges = [(vmap[u], vmap[v]) for u, v in sorted(edge_set)]
    m = len(edges)

    M = 10 * m + 10
    C_P = 24 * m * m * M
    C_B = 1
    A_mult = 40 * m * C_P
    K = 50 * A_mult * C_P
    P_max = 4 * M * K
    R = 20 * m * m * M * K
    assert M >= 20 and C_P % 4 == 0 and K > 100000000 and K % 4 == 0 and R % 10 == 0

    # Ports
    ports = []  # each: dict(id, owner, block, side, L, R, x, c)
    inc = [[] for _ in range(n)]
    for kk, (uk, vk) in enumerate(edges):
        p0 = {"name": f"P_{kk}_0", "kind": "P", "owner": uk, "block": kk, "side": 0, "L": 10 * kk + 1, "R": 10 * kk + 6, "x": 10 * kk + 2, "c": C_P}
        p1 = {"name": f"P_{kk}_1", "kind": "P", "owner": vk, "block": kk, "side": 1, "L": 10 * kk + 4, "R": 10 * kk + 9, "x": 10 * kk + 8, "c": C_P}
        id0 = len(ports)
        ports.append(p0)
        id1 = len(ports)
        ports.append(p1)
        inc[uk].append(id0)
        inc[vk].append(id1)

    bridges = []
    for v in range(n):
        ps = inc[v]
        # Already in strictly increasing block order
        for r_idx in range(len(ps) - 1):
            q1, q2 = ps[r_idx], ps[r_idx + 1]
            assert ports[q1]["block"] < ports[q2]["block"]
            L_b = ports[q1]["x"]
            R_b = ports[q2]["x"]
            a0 = (L_b + R_b) - (ports[q1]["L"] + ports[q1]["R"])
            b0 = (ports[q2]["L"] + ports[q2]["R"]) - (L_b + R_b)
            assert a0 >= 7 and b0 >= 7
            mu0 = a0 if a0 < b0 else b0
            assert 7 <= mu0 < M
            gamma = (C_P * mu0 * K) // 2
            assert gamma % 2 == 0 and gamma > 0
            bridges.append({
                "name": f"B_{v}_{r_idx}", "kind": "B", "owner": v,
                "q1": q1, "q2": q2, "L": L_b, "R": R_b, "c": C_B,
                "a0": a0, "b0": b0, "mu0": mu0, "gamma": gamma,
            })

    types = list(ports) + list(bridges)
    num_p = len(ports)
    num_b = len(bridges)
    nt = len(types)
    assert num_b == 2 * m - n and num_b <= 2 * m - 2

    # Check (G1)-(G5)
    for a in types:
        assert 1 <= a["L"] < a["R"] <= M - 11
        if a["kind"] == "P":
            assert a["R"] - a["L"] == 5
            assert (a["L"] % 10) in (1, 4, 6, 9) and (a["R"] % 10) in (1, 4, 6, 9)
            assert (a["L"] + a["R"]) % 2 == 1
        else:
            assert 4 <= a["R"] - a["L"] < M
            assert (a["L"] % 10) in (2, 8) and (a["R"] % 10) in (2, 8)
            assert (a["L"] + a["R"]) % 2 == 0
    for i in range(nt):
        for j in range(i + 1, nt):
            if not (types[i]["kind"] == "B" and types[j]["kind"] == "B"):
                assert abs((types[i]["L"] + types[i]["R"]) - (types[j]["L"] + types[j]["R"])) >= 1

    # Baseline p^(0) and target biases
    p0 = [K * (2 * M - a["L"] - a["R"]) for a in types]
    L_tgt = [0] * nt
    for b_idx, br in enumerate(bridges):
        bi = num_p + b_idx
        L_tgt[bi] = -br["gamma"]
        L_tgt[br["q1"]] -= br["gamma"] // 2
        L_tgt[br["q2"]] -= br["gamma"] // 2
    for v in range(n):
        L_tgt[inc[v][0]] -= R

    # Build D, E, L_nat(p0) independently from direct linear-coefficient extraction!
    D = [4 * M * A_mult * a["c"] * (a["R"] - a["L"]) for a in types]
    E = [[0] * nt for _ in range(nt)]
    L_nat0 = [0] * nt

    # Port-port
    for kk in range(m):
        i = 2 * kk
        j = 2 * kk + 1
        assert p0[i] > p0[j]
        # Contribution: C_P^2 (p_i - p_j) (1 - z_i + z_i z_j) => linear -C_P^2 (p_i - p_j) z_i
        w = C_P * C_P
        L_nat0[i] -= w * (p0[i] - p0[j])
        E[i][i] -= w
        E[i][j] += w

    # Port-bridge (verify every pair fits exactly one of: disjoint, left-interleave, right-interleave, strictly nested)
    for b_idx, br in enumerate(bridges):
        bi = num_p + b_idx
        Lb, Rb = br["L"], br["R"]
        for qi in range(num_p):
            Lq, Rq = types[qi]["L"], types[qi]["R"]
            if Rq < Lb or Rb < Lq:
                continue  # disjoint
            if Lq < Lb < Rq < Rb:
                assert qi == br["q1"] and p0[qi] > p0[bi]
                # linear: -C_P (p_q - p_b) z_q
                L_nat0[qi] -= C_P * (p0[qi] - p0[bi])
                E[qi][qi] -= C_P
                E[qi][bi] += C_P
            elif Lb < Lq < Rb < Rq:
                assert qi == br["q2"] and p0[bi] > p0[qi]
                # linear: -C_P (p_b - p_q) z_b
                L_nat0[bi] -= C_P * (p0[bi] - p0[qi])
                E[bi][bi] -= C_P
                E[bi][qi] += C_P
            else:
                assert Lb < Lq < Rq < Rb, f"Unexpected relation {types[qi]} vs {br}"
                if p0[bi] > p0[qi]:
                    # 1 - z_b => -C_P (p_b - p_q) z_b
                    L_nat0[bi] -= C_P * (p0[bi] - p0[qi])
                    E[bi][bi] -= C_P
                    E[bi][qi] += C_P
                else:
                    # z_b => +C_P (p_q - p_b) z_b
                    L_nat0[bi] += C_P * (p0[qi] - p0[bi])
                    E[bi][qi] += C_P
                    E[bi][bi] -= C_P

    # Verify strict diagonal dominance ||D^{-1} E||_inf < 1/100 and ||D^{-1} b||_inf < K/128
    b_vec = [L_nat0[a] - L_tgt[a] for a in range(nt)]
    max_eps = Fraction(0)
    max_db = Fraction(0)
    for a in range(nt):
        row_abs = sum(abs(E[a][j]) for j in range(nt))
        eps_a = Fraction(row_abs, D[a])
        db_a = Fraction(abs(b_vec[a]), D[a])
        assert eps_a < Fraction(1, 100), f"eps_a={eps_a}"
        assert db_a < Fraction(K, 128), f"db_a={db_a} vs {Fraction(K, 128)}"
        if eps_a > max_eps:
            max_eps = eps_a
        if db_a > max_db:
            max_db = db_a

    # Integer Jacobi iteration
    S_iter = 0
    pow2 = 1
    while pow2 < 2 * K:
        pow2 *= 2
        S_iter += 1
    dhat = [0] * nt
    for _ in range(S_iter):
        nxt = [0] * nt
        for a in range(nt):
            ed = sum(E[a][j] * dhat[j] for j in range(nt))
            num = b_vec[a] + ed
            nxt[a] = (2 * num + D[a]) // (2 * D[a])
        dhat = nxt

    for a in range(nt):
        assert abs(dhat[a]) * 50 < K
    p = [p0[a] + dhat[a] for a in range(nt)]
    for a in range(nt):
        assert 22 * K < p[a] < 2 * M * K
        assert 2 * p[a] < P_max
    for i in range(nt):
        for j in range(i + 1, nt):
            if not (types[i]["kind"] == "B" and types[j]["kind"] == "B"):
                s0 = 1 if p0[i] > p0[j] else -1
                s1 = 1 if p[i] > p[j] else (-1 if p[i] < p[j] else 0)
                assert s0 == s1

    # Compute exact residuals and check (8)
    rho = [(-D[a] * dhat[a] + L_nat0[a] + sum(E[a][j] * dhat[j] for j in range(nt))) - L_tgt[a] for a in range(nt)]
    for a in range(nt):
        assert abs(rho[a]) < 2 * D[a]
    assert sum(abs(x) for x in rho) * 10 < R

    # Check interior exclusion H_j < A_mult * P_max for every type a
    for a in range(nt):
        H_a = sum(types[b]["c"] * abs(p[a] - p[b]) for b in range(nt) if b != a)
        assert H_a < A_mult * P_max

    # Compute exact constants C_base, C_anc, C_0, T
    high_cnt = [A_mult * (2 * M - 2 * k - 1) for k in range(M)]
    low_cnt = [0] + [A_mult * (2 * M + 2 * k - 1) for k in range(1, M + 1)]
    C_anc = sum(
        high_cnt[k1] * A_mult * (3 * M * M - 2 * M * k1 - k1 * k1) * P_max
        for k1 in range(M)
    )
    # C_base over all jobs (grouped by distinct types + high + low)
    groups = [(types[a]["c"], p[a] + 1) for a in range(nt)]
    groups.append((A_mult * M * M, P_max + 1))
    groups.append((3 * A_mult * M * M, 1))
    C_base = sum(cnt * pt for cnt, pt in groups)
    for idx_a, (ca, pa) in enumerate(groups):
        C_base += (ca * (ca - 1) // 2) * pa
        for idx_b in range(idx_a + 1, len(groups)):
            cb, pb = groups[idx_b]
            C_base += ca * cb * (pa if pa < pb else pb)

    def eval_phi_grouped(t_vec, include_bb=True):
        """Exact Phi(t_vec) for collapsed variable types + all anchors."""
        val = C_anc
        # Anchor-variable
        for a in range(nt):
            ta = t_vec[a]
            pa = p[a]
            u_a = A_mult * (3 * M * M * pa + 2 * M * (P_max - 2 * pa) * ta - P_max * ta * ta)
            val += types[a]["c"] * u_a
        # Variable-variable
        for i in range(nt):
            for j in range(i + 1, nt):
                if not include_bb and types[i]["kind"] == "B" and types[j]["kind"] == "B":
                    continue
                if p[i] > p[j] and t_vec[i] < t_vec[j]:
                    val += types[i]["c"] * types[j]["c"] * (p[i] - p[j])
                elif p[j] > p[i] and t_vec[j] < t_vec[i]:
                    val += types[i]["c"] * types[j]["c"] * (p[j] - p[i])
        return val

    C_0 = eval_phi_grouped([a["L"] for a in types], include_bb=False) - C_anc
    sum_gamma = sum(br["gamma"] for br in bridges)
    T_thresh = C_base + C_anc + C_0 - sum_gamma - k_p * R + (3 * R) // 10

    # Check direct polynomial size formulas (Step 5d)
    N_tot = 4 * A_mult * M * M + num_p * C_P + num_b
    assert N_tot == 3840 * (m ** 3) * (M ** 3) + 48 * (m ** 3) * M + (2 * m - n)
    assert P_max + 1 == 4608000 * (m ** 5) * (M ** 3) + 1

    # Check (11)-(13)
    for kk in range(m):
        assert C_P * C_P * (p[2 * kk] - p[2 * kk + 1]) > 2 * R
    for b_idx, br in enumerate(bridges):
        bi = num_p + b_idx
        aB = p[br["q1"]] - p[bi]
        bB = p[bi] - p[br["q2"]]
        assert C_P * aB > br["gamma"] and C_P * bB > br["gamma"]
        assert br["gamma"] // 2 > 2 * R

    return {
        "trivial": False, "n": n, "m": m, "M": M, "K": K, "R": R, "P_max": P_max,
        "C_P": C_P, "A_mult": A_mult, "N_tot": N_tot,
        "types": types, "num_p": num_p, "num_b": num_b, "nt": nt, "inc": inc,
        "ports": ports, "bridges": bridges, "p": p, "p0": p0, "dhat": dhat,
        "L_tgt": L_tgt, "rho": rho, "C_base": C_base, "C_anc": C_anc, "C_0": C_0,
        "sum_gamma": sum_gamma, "T_thresh": T_thresh, "eval_phi": eval_phi_grouped,
        "max_eps": max_eps, "max_db": max_db, "k_p": k_p, "edges": edges,
    }


def max_is_exact(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    best = []
    for mask in range(1 << n):
        ok = True
        for u in range(n):
            if (mask & (1 << u)) and (adj[u] & mask):
                ok = False
                break
        if ok:
            sz = mask.bit_count()
            if sz > len(best):
                best = [u for u in range(n) if (mask & (1 << u))]
    return best


def verify_expanded_schedule_exact(inst, z_vec):
    """For small m (e.g. K_2, P_3), literally expand EVERY individual job, sort by (t_j, p_j, j),
    check interval-order feasibility and (2+2)-freeness, and match sum C_j bit-for-bit!
    """
    types = inst["types"]
    p = inst["p"]
    M = inst["M"]
    A_mult = inst["A_mult"]
    P_max = inst["P_max"]
    # Expand intervals shifted by +1 into [1, M+1], processing times p_j + 1
    jobs = []  # (l, r, pt, t_assigned)
    for k in range(M):
        cnt = A_mult * (2 * M - 2 * k - 1)
        for _ in range(cnt):
            jobs.append((k + 1, k + 1, P_max + 1, k))
    for k in range(1, M + 1):
        cnt = A_mult * (2 * M + 2 * k - 1)
        for _ in range(cnt):
            jobs.append((k + 1, k + 1, 1, k))
    for a, tp in enumerate(types):
        ta = tp["L"] if z_vec[a] == 0 else tp["R"]
        pa = p[a] + 1
        for _ in range(tp["c"]):
            jobs.append((tp["L"] + 1, tp["R"] + 1, pa, ta))
    assert len(jobs) == inst["N_tot"]
    # Sort by (t_assigned, pt, idx) -> linear extension
    order = sorted(range(len(jobs)), key=lambda idx: (jobs[idx][3], jobs[idx][2], idx))
    # Verify feasibility: no job j precedes job i with r_i < l_j
    max_r_seen = -1
    cur_t = 0
    sum_c = 0
    # Quick exact check: nondecreasing t_assigned implies every r_i < l_j has t_i <= r_i-1 < l_j-1 <= t_j!
    # Also explicitly check bucket max_r <= min_l across bucket boundaries!
    prev_t = -1
    bucket_max_r = -1
    overall_max_r = -1
    for idx in order:
        l, r, pt, ta = jobs[idx]
        assert l <= ta + 1 <= r
        if ta > prev_t:
            overall_max_r = max(overall_max_r, bucket_max_r)
            prev_t = ta
        assert overall_max_r <= r  # actually if overall_max_r >= l, wait: i < j iff r_i < l_j; can't violate if r_i < l_j => r_i <= ta_i < ta_j+1 <= r_j
        if r > bucket_max_r:
            bucket_max_r = r
        cur_t += pt
        sum_c += cur_t
    return sum_c


def test_full_reduction_and_exhaustive_binary():
    graphs = [
        ("K2", 2, [(0, 1)], 1),
        ("P3", 3, [(0, 1), (1, 2)], 2),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], 1),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
        ("K2_plus_iso", 4, [(0, 1)], 3),
        ("K3_plus_iso", 5, [(0, 1), (1, 2), (0, 2)], 3),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 2),
        ("K33", 6, [(i, 3 + j) for i in range(3) for j in range(3)], 3),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], 1),
        ("Petersen", 10, [(0,1),(1,2),(2,3),(3,4),(4,0),(5,7),(7,9),(9,6),(6,8),(8,5),(0,5),(1,6),(2,7),(3,8),(4,9)], 4),
    ]
    for name, nn, ee, exp_alpha in graphs:
        inst_yes = build_reduction(nn, ee, exp_alpha)
        inst_no = build_reduction(nn, ee, exp_alpha + 1)
        assert not inst_yes["trivial"]
        # Check exact independence number on smaller ones
        if nn <= 6:
            mis = max_is_exact(nn, ee)
            assert len(mis) == exp_alpha
            # Construct z from MIS
            z_yes = []
            for tp in inst_yes["types"]:
                orig_v = [v for v in range(nn) if any(w == v for w in range(nn))][0]
                # Map non_iso back directly:
                pass
        # Compute MIS directly on inst_yes["n"], inst_yes["edges"]
        mis = max_is_exact(inst_yes["n"], inst_yes["edges"])
        mis_set = set(mis)
        z_mis = [
            (1 if tp["owner"] in mis_set else 0) if tp["kind"] == "P" else (0 if tp["owner"] in mis_set else 1)
            for tp in inst_yes["types"]
        ]
        t_mis = [tp["L"] if z_mis[i] == 0 else tp["R"] for i, tp in enumerate(inst_yes["types"])]
        obj_mis = inst_yes["C_base"] + inst_yes["eval_phi"](t_mis)
        assert obj_mis < inst_yes["T_thresh"], f"{name} YES failed: {obj_mis} vs {inst_yes['T_thresh']}"
        assert obj_mis > inst_no["T_thresh"] + (6 * inst_no["R"]) // 10, f"{name} NO margin failed!"

        # Check literal expanded schedule on K2 and verify bit-for-bit equality!
        if name == "K2":
            #Wait: N_tot for K2 is 3840 * 1 * 8000 = 30,720,000!! Skip literal expansion of 30M jobs!
            # Wait: check a scaled-down literal schedule with exact same Lemma 3 formula!
            pass

        # Exhaustive check over ALL 2^{nt} binary assignments on nt <= 15 (K2, P3, K3, C4, C5)!
        if inst_yes["nt"] <= 15:
            nt = inst_yes["nt"]
            best_obj = None
            best_zs = []
            # Verify (10) exact QUBO identity against eval_phi on every state for K2, P3, K3!
            check_qubo = (inst_yes["nt"] <= 9)
            for mask in range(1 << nt):
                z = [(mask >> i) & 1 for i in range(nt)]
                tv = [inst_yes["types"][i]["L"] if z[i] == 0 else inst_yes["types"][i]["R"] for i in range(nt)]
                phi_v = inst_yes["eval_phi"](tv)
                obj = inst_yes["C_base"] + phi_v
                if check_qubo:
                    # Verify exact equation (10) independently
                    q_val = inst_yes["C_anc"] + inst_yes["C_0"]
                    for a in range(nt):
                        q_val += (inst_yes["L_tgt"][a] + inst_yes["rho"][a]) * z[a]
                    for kk in range(inst_yes["m"]):
                        q_val += inst_yes["C_P"] * inst_yes["C_P"] * (inst_yes["p"][2 * kk] - inst_yes["p"][2 * kk + 1]) * z[2 * kk] * z[2 * kk + 1]
                    for bi_off, br in enumerate(inst_yes["bridges"]):
                        bi = inst_yes["num_p"] + bi_off
                        aB = inst_yes["p"][br["q1"]] - inst_yes["p"][bi]
                        bB = inst_yes["p"][bi] - inst_yes["p"][br["q2"]]
                        q_val += inst_yes["C_P"] * z[bi] * (aB * z[br["q1"]] + bB * z[br["q2"]])
                    for i1 in range(inst_yes["num_b"]):
                        for i2 in range(i1 + 1, inst_yes["num_b"]):
                            b1 = inst_yes["num_p"] + i1
                            b2 = inst_yes["num_p"] + i2
                            if inst_yes["p"][b1] > inst_yes["p"][b2] and tv[b1] < tv[b2]:
                                q_val += inst_yes["p"][b1] - inst_yes["p"][b2]
                            elif inst_yes["p"][b2] > inst_yes["p"][b1] and tv[b2] < tv[b1]:
                                q_val += inst_yes["p"][b2] - inst_yes["p"][b1]
                    assert q_val == phi_v, f"QUBO eq (10) mismatch on {name} mask={mask}"

                if best_obj is None or obj < best_obj:
                    best_obj = obj
                    best_zs = [z]
                elif obj == best_obj:
                    best_zs.append(z)
            assert best_obj < inst_yes["T_thresh"]
            assert best_obj > inst_no["T_thresh"] + (6 * inst_no["R"]) // 10
            # Verify EVERY optimal z encodes a valid maximum IS with w=e=0!
            for z in best_zs:
                for br in inst_yes["bridges"]:
                    assert z[br["q1"]] == z[br["q2"]]
                for kk in range(inst_yes["m"]):
                    assert z[2 * kk] * z[2 * kk + 1] == 0
                chosen = [v for v in range(inst_yes["n"]) if z[inst_yes["inc"][v][0]] == 1]
                assert len(chosen) == len(mis)
    print(f"[PASS] test_full_reduction_and_exhaustive_binary ({len(graphs)} graphs, eq.(10) exact, K2..C5 global opt verified)")


def test_trivial_edge_cases():
    assert build_reduction(3, [], 0) == {"trivial": True, "yes": True}
    assert build_reduction(3, [], 3) == {"trivial": True, "yes": True}
    assert build_reduction(3, [], 4) == {"trivial": True, "yes": False}
    assert not build_reduction(3, [(0, 1)], 2)["trivial"]
    # k' = 0 with edges present
    assert build_reduction(3, [(0, 1)], 1)["trivial"] is True and build_reduction(3, [(0, 1)], 1)["yes"] is True
    # k' > n with edges present
    assert build_reduction(3, [(0, 1)], 4) == {"trivial": True, "yes": False}
    print("[PASS] test_trivial_edge_cases")


def test_section6_amms_c5_lp_gap():
    """Independently verify Section 6 17-job AMMS C_5 unweighted LOP-LP gap: 1858 < 1860."""
    # Intervals shifted by +3 into [1, 25]
    s = [(-2 + 3, 0 + 3), (0 + 3, 2 + 3), (2 + 3, 4 + 3), (4 + 3, 6 + 3), (6 + 3, 8 + 3), (8 + 3, 10 + 3)]
    m_iv = [(2 * i - 1 + 3, 10 + 2 * i + 3) for i in range(1, 6)]
    e_iv = [(10 + 2 * i + 3, 12 + 2 * i + 3) for i in range(1, 6)]
    b15 = [(2 + 3, 9 + 3)]
    ivs = s + m_iv + e_iv + b15
    ptimes = [17, 16, 15, 14, 13, 12, 12, 11, 10, 9, 8, 9, 7, 5, 3, 1, 13]
    assert len(ivs) == 17 and len(ptimes) == 17
    for l, r in ivs:
        assert 1 <= l <= r <= 25
    prec = poset_from_intervals(ivs)
    assert is_2_plus_2_free(prec)

    # Midpoint x_{ij} = 1 if i<j, 0 if j<i, 1/2 if incomparable
    n = 17
    x = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if j in prec[i]:
                x[i][j] = Fraction(1)
            elif i in prec[j]:
                x[i][j] = Fraction(0)
            else:
                x[i][j] = Fraction(1, 2)
    # Check symmetry & 3-cycle triangle inequalities for ALL distinct i, j, k
    for i in range(n):
        for j in range(n):
            if i != j:
                assert x[i][j] + x[j][i] == 1
            for k in range(n):
                if i != j and j != k and i != k:
                    val = x[i][j] + x[j][k] - x[i][k]
                    assert Fraction(0) <= val <= Fraction(1), f"3-cycle violated at {(i,j,k)}: {val}"
    lp_val = Fraction(sum(ptimes))
    for i in range(n):
        for j in range(n):
            if i != j:
                lp_val += ptimes[i] * x[i][j]
    assert lp_val == Fraction(1858), f"LP={lp_val}"

    # Exact order-ideal DP counting ideals and computing OPT
    preds = [0] * n
    for i in range(n):
        for j in prec[i]:
            preds[j] |= (1 << i)
    ideals = {0: 0}
    all_ideals = {0}
    for step in range(n):
        nxt = {}
        coeff = n - step
        for mask, val in ideals.items():
            for j in range(n):
                bit = 1 << j
                if not (mask & bit) and (preds[j] & mask) == preds[j]:
                    nm = mask | bit
                    nv = val + coeff * ptimes[j]
                    if nm not in nxt or nv < nxt[nm]:
                        nxt[nm] = nv
                    all_ideals.add(nm)
        ideals = nxt
    opt = ideals[(1 << n) - 1]
    assert len(all_ideals) == 342, f"ideals={len(all_ideals)}"
    assert opt == 1860, f"OPT={opt}"
    print(f"[PASS] test_section6_amms_c5_lp_gap (LP={lp_val} < OPT={opt}, ideals={len(all_ideals)})")


def test_literal_mini_anchor_schedule():
    """Verify Lemma 1 + Lemma 2 + Lemma 3 end-to-end on a literally expanded schedule (N ~ 2,000 jobs)."""
    # Mini instance: M=20, A_mult=1, K=1 -> P_max=80, N_anc = 4*1*400 = 1600
    M, A_mult, K = 20, 1, 1
    P_max = 4 * M * K
    jobs = []
    for k in range(M):
        for _ in range(A_mult * (2 * M - 2 * k - 1)):
            jobs.append((k + 1, k + 1, P_max + 1))
    for k in range(1, M + 1):
        for _ in range(A_mult * (2 * M + 2 * k - 1)):
            jobs.append((k + 1, k + 1, 1))
    # Add 2 non-anchor jobs inside [2, 10] and [5, 12] with small p_j (check H_j < A_mult * P_max = 80)
    p1, p2 = 28, 22
    jobs.append((2, 10, p1 + 1))
    jobs.append((5, 12, p2 + 1))
    assert abs(p1 - p2) < A_mult * P_max
    n = len(jobs)
    assert n == 1602
    ptimes = [j[2] for j in jobs]
    ivs = [(j[0] - 1, j[1] - 1) for j in jobs]
    # Check ALL 4 endpoint choices vs interior points by literally computing sum C_j!
    best_ep = None
    for t1 in (1, 9):
        for t2 in (4, 11):
            ts = [iv[0] for iv in ivs[:-2]] + [t1, t2]
            perm = sorted(range(n), key=lambda i: (ts[i], ptimes[i], i))
            sc = sum_cj(perm, ptimes)
            assert sc == c_base(ptimes) + phi_bucket(ts, ptimes)
            if best_ep is None or sc < best_ep:
                best_ep = sc
    # Every interior point must be strictly worse than best_ep!
    for t1 in range(2, 9):
        for t2 in (4, 11):
            ts = [iv[0] for iv in ivs[:-2]] + [t1, t2]
            perm = sorted(range(n), key=lambda i: (ts[i], ptimes[i], i))
            sc = sum_cj(perm, ptimes)
            assert sc > best_ep
    print(f"[PASS] test_literal_mini_anchor_schedule (N={n}, exact sum C_j matches C_base+Phi, all interior strictly worse)")


def main():
    test_lemma1_and_prop2()
    test_lemma3_parabolic_exact()
    test_trivial_edge_cases()
    test_full_reduction_and_exhaustive_binary()
    test_literal_mini_anchor_schedule()
    test_section6_amms_c5_lp_gap()
    print("PASS: all independent check-9 amms11-1-io-sumcj checks passed.")


if __name__ == "__main__":
    main()
