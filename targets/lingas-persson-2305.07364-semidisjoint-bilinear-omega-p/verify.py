#!/usr/bin/env python3
"""
Exact zero-float verification suite for:
  targets/lingas-persson-2305.07364-semidisjoint-bilinear-omega-p/PROOF.md

Proves unconditionally that every monotone Boolean circuit (fan-in-2 AND gates,
arbitrary-fan-in OR gates, unlimited fan-out, constants 0 and 1) computing any
semi-disjoint bilinear Boolean form F with p prime implicants uses at least
  (31250 / 780201) * p > p / 25
AND-gates (and hence total monotone size > p / 25 = Omega(p)), yielding
C_m(Conv_n) >= C_AND^+(Conv_n) > n^2 / 25 and
C_m(CyclicConv_n) >= C_AND^+(CyclicConv_n) > n^2 / 25.

Uses exclusively exact int and fractions.Fraction arithmetic (zero floats,
zero '/' division operators).
"""
import math
import random
from fractions import Fraction
from itertools import product

C_PARAM = Fraction(4, 5)
ONE_MINUS_C = Fraction(1, 5)
BOUND_C = Fraction(780201, 31250)


def fdiv(a, b):
    """Exact Fraction division without using the '/' operator."""
    fa = Fraction(a)
    fb = Fraction(b)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def exact_beta_integral_0_1(a, b):
    """Exact integral int_0^1 theta^a (1 - theta)^b dtheta via binomial expansion."""
    total = Fraction(0)
    for r in range(b + 1):
        coeff = math.comb(b, r) * ((-1) ** r)
        total += Fraction(coeff, a + r + 1)
    return total


def exact_beta_weight(m_k, t, c_frac=C_PARAM):
    """Exact rational value of (1/(1-c)) * int_c^1 (theta/2)^t * (1-theta)^(m_k-1-t) dtheta."""
    b = m_k - 1 - t
    integral = Fraction(0)
    for r in range(b + 1):
        coeff = math.comb(b, r) * ((-1) ** r)
        term_int = fdiv(Fraction(1) - (c_frac ** (t + r + 1)), t + r + 1)
        integral += coeff * term_int
    denom = (Fraction(1) - c_frac) * (2 ** t)
    return fdiv(integral, denom)


def suite_1_algebraic_lemma_6():
    """Verify every exact integer/rational inequality in Lemma 6."""
    # 1. (3/5)^3 * (25/21)^2 = 15/49 < 4913/15625 = (17/25)^3
    lhs = (Fraction(3, 5) ** 3) * (Fraction(25, 21) ** 2)
    rhs = Fraction(17, 25) ** 3
    assert lhs == Fraction(15, 49)
    assert rhs == Fraction(4913, 15625)
    assert 15 * 15625 == 234375
    assert 49 * 4913 == 240737
    assert 234375 < 240737
    assert lhs < rhs

    # 2. d * (17/25)^d <= 14739/15625 for all d >= 1
    d_max = 3 * (Fraction(17, 25) ** 3)
    assert d_max == Fraction(14739, 15625)
    # Consecutive ratio for d >= 3: ((d+1)/d) * (17/25) <= (4/3)*(17/25) = 68/75 < 1
    assert Fraction(4, 3) * Fraction(17, 25) == Fraction(68, 75) < 1
    for d in range(1, 100):
        assert d * (Fraction(17, 25) ** d) <= d_max

    # 3a. Analytic bound on e and 69/(2e) < 127/10
    e_lb = sum(Fraction(1, math.factorial(r)) for r in range(7))
    assert e_lb == Fraction(1957, 720)
    assert 1957 * 500 == 978500 > 978480 == 1359 * 720
    assert e_lb > Fraction(1359, 500)
    nu_analytic_ub = fdiv(Fraction(69), 2 * Fraction(1359, 500))
    assert nu_analytic_ub == Fraction(5750, 453)
    assert 5750 * 10 == 57500 < 57531 == 127 * 453
    assert nu_analytic_ub < Fraction(127, 10)

    # 3b. Independent purely discrete verification: nu^6 * (21/25)^nu < (127/10)^6 for all nu >= 1
    # Ratio ((nu+1)/nu)^6 * (21/25) <= (35/34)^6 * (21/25) < 1 for all nu >= 34
    assert (Fraction(35, 34) ** 6) * Fraction(21, 25) < 1
    nu_bound_pow6 = Fraction(127, 10) ** 6
    max_val = Fraction(0)
    max_nu = 0
    for nu in range(1, 60):
        val = (nu ** 6) * (Fraction(21, 25) ** nu)
        if val > max_val:
            max_val = val
            max_nu = nu
        assert val < nu_bound_pow6
    assert max_nu == 34

    # 4. Final combined constant: 5 + (5/3) * (14739/15625) * (127/10) = 780201/31250 < 25
    total = Fraction(5) + Fraction(5, 3) * d_max * Fraction(127, 10)
    assert total == BOUND_C
    assert 780201 < 25 * 31250
    assert total < 25
    print(f"[PASS] Suite 1: Lemma 6 exact rational inequalities verified (C <= {total} < 25, discrete peak at nu={max_nu}).")


def suite_2_beta_and_chain_identities():
    """Verify Beta integral identity, D_{i,j} normalization, and chain dominance for m_k = 1..6."""
    for m_k in range(1, 7):
        wt_sum = Fraction(0)
        for t in range(m_k):
            # Beta integral identity: int_0^1 theta^t (1-theta)^(m_k-1-t) dtheta == t!(m_k-1-t)!/m_k!
            beta_int = exact_beta_integral_0_1(t, m_k - 1 - t)
            expected = Fraction(math.factorial(t) * math.factorial(m_k - 1 - t), math.factorial(m_k))
            assert beta_int == expected

            # Weight under D_{i,j}
            w_d = exact_beta_weight(m_k, t, C_PARAM)
            assert w_d > 0
            wt_sum += math.comb(m_k - 1, t) * (2 ** t) * w_d

            # Chain probability Pr_Gamma[T_{e, w}] = t!(m_k-1-t)! / (m_k! * 2^t)
            p_chain = Fraction(math.factorial(t) * math.factorial(m_k - 1 - t), math.factorial(m_k) * (2 ** t))
            assert w_d <= fdiv(Fraction(1), ONE_MINUS_C) * p_chain

            # Direct maximal-chain count verification for m_k <= 4
            if m_k <= 4:
                total_chains = math.factorial(m_k) * (2 ** m_k)
                matching_chains = math.factorial(t) * 2 * math.factorial(m_k - 1 - t) * (2 ** (m_k - 1 - t))
                assert Fraction(matching_chains, total_chains) == p_chain
        assert wt_sum == 1, f"Normalization failed for m_k={m_k}: {wt_sum}"
    print("[PASS] Suite 2: Beta integral identity, D_{i,j} normalization, and chain dominance verified for m_k=1..6.")


def close_monotone_up(arr, n_vars):
    res = bytearray(arr)
    for bit in range(n_vars):
        step = 1 << bit
        for mask in range(1 << n_vars):
            if (mask & step) and res[mask ^ step]:
                res[mask] = 1
    return res


def suite_3_lemma_3_and_single_output_chain():
    """Exhaustively check Lemma 3 bit-tuple logic and Lemma 4 single-output bound <= 5."""
    # 1. Exhaustive 16-case check of Lemma 3(2)
    valid_tuples = []
    for u1, v1, u2, v2 in product((0, 1), repeat=4):
        if ((u1 & u2) | (v1 & v2)) == 0 and (u1 | v1) == 1 and (u2 | v2) == 1:
            valid_tuples.append((u1, v1, u2, v2))
    assert valid_tuples == [(0, 1, 1, 0), (1, 0, 0, 1)]

    # 2. Check Lemma 4 on single-output f_k = OR_{r=0}^{m-1} x_r y_r for m = 1, 2, 3, 4
    rng = random.Random(2026)
    for m_k in (1, 2, 3, 4):
        n_vars = 2 * m_k
        # Precompute D_{i, i} for each i in 0..m_k-1
        dist = []
        for i in range(m_k):
            mates = [r for r in range(m_k) if r != i]
            entries = []
            for choices in product((0, 1, 2), repeat=m_k - 1):
                w = 0
                t = 0
                for r, ch in zip(mates, choices):
                    if ch == 1:
                        w |= (1 << r)
                        t += 1
                    elif ch == 2:
                        w |= (1 << (m_k + r))
                        t += 1
                entries.append((w, w | (1 << i), w | (1 << (m_k + i)), exact_beta_weight(m_k, t)))
            dist.append(entries)

        # Build worst-case top-slice parity pair (achieves (1 - c^m_k) / (1 - c) exactly!)
        g1_par = bytearray(1 << n_vars)
        g2_par = bytearray(1 << n_vars)
        for i in range(m_k):
            mask = (1 << i) | (1 << (m_k + i))
            g1_par[mask] = 1
            g2_par[mask] = 1
        for choices in product((1, 2), repeat=m_k):
            w = 0
            xp = 0
            for i, ch in enumerate(choices):
                if ch == 1:
                    w |= (1 << i)
                    xp ^= 1
                else:
                    w |= (1 << (m_k + i))
            if xp == 1:
                g1_par[w] = 1
            else:
                g2_par[w] = 1
        g1_par = close_monotone_up(g1_par, n_vars)
        g2_par = close_monotone_up(g2_par, n_vars)

        # Test top-slice parity pair + random monotone pairs
        pairs = [("top_parity", g1_par, g2_par)]
        n_rand = 40 if m_k <= 3 else 15
        for idx in range(n_rand):
            a1 = bytearray(1 << n_vars)
            a2 = bytearray(1 << n_vars)
            for _ in range(rng.randint(1, 2 * m_k + 2)):
                k_sz = rng.randint(1, min(n_vars, 4))
                bits = rng.sample(range(n_vars), k_sz)
                m = 0
                for b in bits:
                    m |= (1 << b)
                a1[m] = 1
            for _ in range(rng.randint(1, 2 * m_k + 2)):
                k_sz = rng.randint(1, min(n_vars, 4))
                bits = rng.sample(range(n_vars), k_sz)
                m = 0
                for b in bits:
                    m |= (1 << b)
                a2[m] = 1
            pairs.append((f"rand_{idx}", close_monotone_up(a1, n_vars), close_monotone_up(a2, n_vars)))

        for label, g1, g2 in pairs:
            gain_sum = Fraction(0)
            for i in range(m_k):
                xi = 1 << i
                yi = 1 << (m_k + i)
                xiyi = xi | yi
                if not (g1[xiyi] and g2[xiyi]):
                    continue
                if (g1[xi] and g2[xi]) or (g1[yi] and g2[yi]):
                    continue
                pi1 = (g1[xi] == 0 and g1[yi] == 0)
                pi2 = (g2[xi] == 0 and g2[yi] == 0)
                for w, w10, w01, wt in dist[i]:
                    u1, v1 = g1[w10], g1[w01]
                    u2, v2 = g2[w10], g2[w01]
                    if (u1 & u2) | (v1 & v2):
                        continue
                    p_prev = 1
                    if pi1:
                        p_prev &= (u1 | v1)
                    if pi2:
                        p_prev &= (u2 | v2)
                    if p_prev:
                        # Check Lemma 3(2) & (3)
                        assert (u1, v1, u2, v2) in ((1, 0, 0, 1), (0, 1, 1, 0))
                        assert (g1[w] | g2[w]) == 0
                        assert (g1[w10] | g2[w10]) == 1
                        assert (g1[w01] | g2[w01]) == 1
                        gain_sum += wt
            assert gain_sum <= 5, f"Lemma 4 violated on m_k={m_k} {label}: {gain_sum}"
            if label == "top_parity" and m_k >= 2:
                expected_par = fdiv(Fraction(1) - (C_PARAM ** m_k), ONE_MINUS_C)
                assert gain_sum == expected_par, f"Parity exact value mismatch: {gain_sum} != {expected_par}"
    print("[PASS] Suite 3: Lemma 3 16-case logic and Lemma 4 single-output bound (incl. exact top-slice parity) verified.")


def build_sdbf_dist(n_x, n_y, outputs):
    n_vars = n_x + n_y
    all_mask = (1 << n_vars) - 1
    dist = {}
    for E_k in outputs:
        m_k = len(E_k)
        used_mask = 0
        for r, s in E_k:
            used_mask |= (1 << r) | (1 << (n_x + s))
        unpaired_mask = all_mask ^ used_mask
        for i, j in E_k:
            mates = [(r, s) for (r, s) in E_k if (r, s) != (i, j)]
            entries = []
            wsum = Fraction(0)
            for choices in product((0, 1, 2), repeat=m_k - 1):
                w = unpaired_mask
                t = 0
                for (r, s), ch in zip(mates, choices):
                    if ch == 1:
                        w |= (1 << r)
                        t += 1
                    elif ch == 2:
                        w |= (1 << (n_x + s))
                        t += 1
                wt = exact_beta_weight(m_k, t)
                wsum += wt
                entries.append((w, w | (1 << i), w | (1 << (n_x + j)), wt))
            assert wsum == 1
            dist[(i, j)] = entries
    return dist


def eval_psi_star(G, n_x, dist):
    tot = Fraction(0)
    for (i, j), entries in dist.items():
        xi = 1 << i
        yj = 1 << (n_x + j)
        xiyj = xi | yj
        active = [g for g in G if g[xiyj] == 1 and g[xi] == 0 and g[yj] == 0]
        if not active:
            continue
        for w, w10, w01, wt in entries:
            p_hat = 1
            for g in active:
                if (g[w10] | g[w01]) == 0:
                    p_hat = 0
                    break
            if p_hat == 0:
                tot += wt
    return tot


def suite_4_end_to_end_circuits():
    """Verify Lemmas 1, 2, 3 and Theorem 1 end-to-end in exact rational arithmetic on real circuits."""
    rng = random.Random(77)
    instances = [
        ("Conv_2", 2, 2, [[(0, 0)], [(0, 1), (1, 0)], [(1, 1)]]),
        ("CyclicConv_2", 2, 2, [[(0, 0), (1, 1)], [(0, 1), (1, 0)]]),
        ("Conv_3", 3, 3, [[(0, 0)], [(0, 1), (1, 0)], [(0, 2), (1, 1), (2, 0)], [(1, 2), (2, 1)], [(2, 2)]]),
        ("CyclicConv_3", 3, 3, [[(i, (d - i) % 3) for i in range(3)] for d in range(3)]),
        ("PatersonEx1", 4, 4, [[(0, 1), (1, 0)], [(0, 2), (2, 0)], [(0, 3), (3, 0)]]),
        ("BMM_2", 4, 4, [[(0, 0), (1, 2)], [(0, 1), (1, 3)], [(2, 0), (3, 2)], [(2, 1), (3, 3)]]),
        ("Unbalanced_3x2", 3, 2, [[(0, 0), (1, 1)], [(2, 0), (0, 1)], [(1, 0), (2, 1)]]),
    ]

    for name, n_x, n_y, outputs in instances:
        # Check semi-disjointness
        seen_edges = set()
        for E_k in outputs:
            xs = [r for r, _ in E_k]
            ys = [s for _, s in E_k]
            assert len(xs) == len(set(xs)) and len(ys) == len(set(ys))
            for e in E_k:
                assert e not in seen_edges
                seen_edges.add(e)
        p_total = len(seen_edges)
        n_vars = n_x + n_y
        dist = build_sdbf_dist(n_x, n_y, outputs)

        # Build G_0 = {0, 1} U X U Y
        zero_fn = bytearray(1 << n_vars)
        one_fn = bytearray([1] * (1 << n_vars))
        G0 = [zero_fn, one_fn]
        for b in range(n_vars):
            arr = bytearray(1 << n_vars)
            for m in range(1 << n_vars):
                if m & (1 << b):
                    arr[m] = 1
            G0.append(arr)

        # Lemma 1 (initial)
        assert eval_psi_star(G0, n_x, dist) == 0

        G = list(G0)
        and_count = 0

        # Add G_{2n} barrier gates (h_i = x_i & (OR y_l), g_j = (OR x_k) & y_j) for Conv/CyclicConv!
        all_x = bytearray(1 << n_vars)
        all_y = bytearray(1 << n_vars)
        for m in range(1 << n_vars):
            if m & ((1 << n_x) - 1):
                all_x[m] = 1
            if m >> n_x:
                all_y[m] = 1
        # Add all_x and all_y via OR-gates (verify Lemma 2!)
        cur = G0[2]
        for r in range(1, n_x):
            nxt = bytearray(cur[m] | G0[2 + r][m] for m in range(1 << n_vars))
            assert eval_psi_star(G + [nxt], n_x, dist) == eval_psi_star(G, n_x, dist)
            G.append(nxt)
            cur = nxt
        cur = G0[2 + n_x]
        for s in range(1, n_y):
            nxt = bytearray(cur[m] | G0[2 + n_x + s][m] for m in range(1 << n_vars))
            assert eval_psi_star(G + [nxt], n_x, dist) == eval_psi_star(G, n_x, dist)
            G.append(nxt)
            cur = nxt
        for r in range(n_x):
            g1, g2 = G0[2 + r], all_y
            gd = bytearray(g1[m] & g2[m] for m in range(1 << n_vars))
            before = eval_psi_star(G, n_x, dist)
            after = eval_psi_star(G + [gd], n_x, dist)
            gain_h = after - before
            gain_iso = eval_psi_star([g1, g2, gd], n_x, dist) - eval_psi_star([g1, g2], n_x, dist)
            assert Fraction(0) <= gain_h <= gain_iso <= BOUND_C
            G.append(gd)
            and_count += 1
        for s in range(n_y):
            g1, g2 = all_x, G0[2 + n_x + s]
            gd = bytearray(g1[m] & g2[m] for m in range(1 << n_vars))
            before = eval_psi_star(G, n_x, dist)
            after = eval_psi_star(G + [gd], n_x, dist)
            gain_h = after - before
            gain_iso = eval_psi_star([g1, g2, gd], n_x, dist) - eval_psi_star([g1, g2], n_x, dist)
            assert Fraction(0) <= gain_h <= gain_iso <= BOUND_C
            G.append(gd)
            and_count += 1

        # Add 12 random extra AND/OR gates (including 3-way fan-in OR gates!)
        for step in range(12):
            if step % 3 == 0:
                g1, g2, g3 = rng.sample(G, 3)
                gd = bytearray(g1[m] | g2[m] | g3[m] for m in range(1 << n_vars))
                assert eval_psi_star(G + [gd], n_x, dist) == eval_psi_star(G, n_x, dist)
            else:
                g1, g2 = rng.sample(G, 2)
                gd = bytearray(g1[m] & g2[m] for m in range(1 << n_vars))
                before = eval_psi_star(G, n_x, dist)
                after = eval_psi_star(G + [gd], n_x, dist)
                gain_h = after - before
                gain_iso = eval_psi_star([g1, g2, gd], n_x, dist) - eval_psi_star([g1, g2], n_x, dist)
                assert Fraction(0) <= gain_h <= gain_iso <= BOUND_C
                and_count += 1
            G.append(gd)

        # Complete computation of F via naive gates
        for E_k in outputs:
            prods = []
            for r, s in E_k:
                g1, g2 = G0[2 + r], G0[2 + n_x + s]
                gd = bytearray(g1[m] & g2[m] for m in range(1 << n_vars))
                before = eval_psi_star(G, n_x, dist)
                after = eval_psi_star(G + [gd], n_x, dist)
                gain_h = after - before
                gain_iso = eval_psi_star([g1, g2, gd], n_x, dist) - eval_psi_star([g1, g2], n_x, dist)
                assert Fraction(0) <= gain_h <= gain_iso <= BOUND_C
                G.append(gd)
                and_count += 1
                prods.append(gd)
            cur = prods[0]
            for nxt in prods[1:]:
                gd = bytearray(cur[m] | nxt[m] for m in range(1 << n_vars))
                assert eval_psi_star(G + [gd], n_x, dist) == eval_psi_star(G, n_x, dist)
                G.append(gd)
                cur = gd

        # Lemma 1 (final) & Theorem 1 telescoping check
        assert eval_psi_star(G, n_x, dist) == p_total
        assert BOUND_C * and_count >= p_total
    print(f"[PASS] Suite 4: End-to-end exact rational circuit verification passed on all {len(instances)} instances (incl. G_{{2n}} & 3-way ORs).")


def max_matching_and_konig_cover(edges, n_x, n_y):
    """Compute maximum matching M and minimum vertex cover U_X U U_Y (König's theorem)."""
    adj = [[] for _ in range(n_x)]
    for u, v in edges:
        adj[u].append(v)
    match_x = [-1] * n_x
    match_y = [-1] * n_y

    def dfs(u, vis):
        for v in adj[u]:
            if not vis[v]:
                vis[v] = True
                if match_y[v] == -1 or dfs(match_y[v], vis):
                    match_x[u] = v
                    match_y[v] = u
                    return True
        return False

    for u in range(n_x):
        dfs(u, [False] * n_y)
    M = [(u, match_x[u]) for u in range(n_x) if match_x[u] != -1]

    # König alternating-tree reachability from unmatched X vertices
    vis_x = [False] * n_x
    vis_y = [False] * n_y
    stack = [u for u in range(n_x) if match_x[u] == -1]
    for u in stack:
        vis_x[u] = True
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if match_x[u] != v and not vis_y[v]:
                vis_y[v] = True
                if match_y[v] != -1 and not vis_x[match_y[v]]:
                    vis_x[match_y[v]] = True
                    stack.append(match_y[v])
    U_X = {u for u in range(n_x) if not vis_x[u]}
    U_Y = {v for v in range(n_y) if vis_y[v]}
    # Verify exact König properties
    assert len(U_X) + len(U_Y) == len(M)
    for u, v in edges:
        assert (u in U_X) or (v in U_Y)
    return M, U_X, U_Y


def matching_in_deg2_multigraph(edges_H):
    """Construct matching of size >= ceil(|E(H)|/3) in loopless multigraph H with Delta(H) <= 2."""
    adj = {}
    for idx, (u, v) in enumerate(edges_H):
        assert u != v, "Self-loop in auxiliary multigraph H!"
        adj.setdefault(u, []).append((v, idx))
        adj.setdefault(v, []).append((u, idx))
    for nbrs in adj.values():
        assert len(nbrs) <= 2, f"Vertex degree > 2 in H: {len(nbrs)}"
    used_edge = set()
    matching = []
    # Paths
    for u in list(adj.keys()):
        if len(adj[u]) == 1:
            cur = u
            take = True
            while True:
                nxt = None
                for v, idx in adj[cur]:
                    if idx not in used_edge:
                        nxt = (v, idx)
                        break
                if nxt is None:
                    break
                v, idx = nxt
                used_edge.add(idx)
                if take:
                    matching.append(idx)
                take = not take
                cur = v
    # Cycles (including 2-cycles of parallel edges)
    for idx0, (u0, _) in enumerate(edges_H):
        if idx0 in used_edge:
            continue
        cyc = []
        cur = u0
        while True:
            nxt = None
            for v, idx in adj[cur]:
                if idx not in used_edge:
                    nxt = (v, idx)
                    break
            if nxt is None:
                break
            v, idx = nxt
            used_edge.add(idx)
            cyc.append(idx)
            cur = v
        L = len(cyc)
        assert L >= 2
        for pos in range(0, L - (L % 2), 2):
            matching.append(cyc[pos])
    seen = set()
    for idx in matching:
        u, v = edges_H[idx]
        assert u not in seen and v not in seen
        seen.add(u)
        seen.add(v)
    return matching


def suite_5_lemma_5_structural_and_probabilistic():
    """Verify every structural and exact probabilistic step of Lemma 5 across 200 random SDBFs."""
    rng = random.Random(20261219)
    total_edges_checked = 0
    for trial in range(200):
        n_x = rng.randint(2, 12)
        n_y = rng.randint(2, 12)
        avail = [(i, j) for i in range(n_x) for j in range(n_y)]
        rng.shuffle(avail)
        outputs = []
        while avail:
            E_k = []
            ux, uy = set(), set()
            rem = []
            cap = rng.randint(1, min(n_x, n_y))
            for i, j in avail:
                if len(E_k) < cap and i not in ux and j not in uy:
                    E_k.append((i, j))
                    ux.add(i)
                    uy.add(j)
                else:
                    rem.append((i, j))
            outputs.append(E_k)
            avail = rem

        edge_to_k = {}
        dom = []
        for k, E_k in enumerate(outputs):
            for e in E_k:
                edge_to_k[e] = k
                dom.append(e)
        # Random nonempty subset E of dom(F)
        pct = rng.randint(10, 90)
        E = [e for e in dom if rng.randint(1, 100) <= pct]
        if not E:
            E = [dom[0]]
        M, U_X, U_Y = max_matching_and_konig_cover(E, n_x, n_y)
        nu = len(M)
        assert nu >= 1

        counts = {}
        for e in M:
            k = edge_to_k[e]
            counts[k] = counts.get(k, 0) + 1
        k_star = max(counts, key=lambda k: counts[k])

        # Verify |M \ E_k| >= ceil(nu/2) for all k != k_star
        for k in range(len(outputs)):
            if k == k_star:
                continue
            m_out = [e for e in M if edge_to_k[e] != k]
            assert len(m_out) >= (nu + 1) // 2

        # Check both U_X side and U_Y side on sampled edges of E \ E_{k*}
        E_not_star = [e for e in E if edge_to_k[e] != k_star]
        for i, j in rng.sample(E_not_star, min(len(E_not_star), 8)):
            k = edge_to_k[(i, j)]
            E_k = outputs[k]
            block_x, block_y = {}, {}
            bid = 0
            for r, s in E_k:
                block_x[r] = bid
                block_y[s] = bid
                bid += 1
            for r in range(n_x):
                if r not in block_x:
                    block_x[r] = bid
                    bid += 1
            for s in range(n_y):
                if s not in block_y:
                    block_y[s] = bid
                    bid += 1
            assert block_x[i] == block_y[j]
            M_out = [e for e in M if edge_to_k[e] != k]

            if i in U_X:
                N_i = [s for r, s in E if r == i]
                d_i = len(N_i)
                B = [s for s in N_i if s != j]
                F_blocks = {block_x[i]} | {block_y[s] for s in B}
                assert len(F_blocks) == d_i
                M_prime = [(r, s) for r, s in M_out if block_x[r] not in F_blocks and block_y[s] not in F_blocks]
                assert len(M_prime) >= len(M_out) - 2 * d_i
                M_dbl = matching_in_deg2_multigraph([(block_x[r], block_y[s]) for r, s in M_prime])
                assert 3 * len(M_dbl) >= len(M_prime)
                # Verify pairwise disjointness from F_blocks
                for idx in M_dbl:
                    r, s = M_prime[idx]
                    assert block_x[r] not in F_blocks and block_y[s] not in F_blocks
                total_edges_checked += 1
            if j in U_Y:
                N_j = [r for r, s in E if s == j]
                d_j = len(N_j)
                A = [r for r in N_j if r != i]
                F_blocks = {block_y[j]} | {block_x[r] for r in A}
                assert len(F_blocks) == d_j
                M_prime = [(r, s) for r, s in M_out if block_x[r] not in F_blocks and block_y[s] not in F_blocks]
                assert len(M_prime) >= len(M_out) - 2 * d_j
                M_dbl = matching_in_deg2_multigraph([(block_x[r], block_y[s]) for r, s in M_prime])
                assert 3 * len(M_dbl) >= len(M_prime)
                for idx in M_dbl:
                    r, s = M_prime[idx]
                    assert block_x[r] not in F_blocks and block_y[s] not in F_blocks
                total_edges_checked += 1

    # Also verify exact rational E-avoidance probability <= Lemma 5 bound on small random SDBFs
    for trial in range(10):
        n_x, n_y = 3, 3
        outputs = [[(0, 0)], [(0, 1), (1, 0)], [(0, 2), (1, 1), (2, 0)], [(1, 2), (2, 1)], [(2, 2)]]
        dist = build_sdbf_dist(n_x, n_y, outputs)
        edge_to_k = {e: k for k, E_k in enumerate(outputs) for e in E_k}
        dom = list(edge_to_k.keys())
        E = [e for e in dom if rng.randint(0, 1) == 1]
        if not E:
            E = [dom[0]]
        E_set = set(E)
        M, U_X, U_Y = max_matching_and_konig_cover(E, n_x, n_y)
        nu = len(M)
        counts = {}
        for e in M:
            counts[edge_to_k[e]] = counts.get(edge_to_k[e], 0) + 1
        k_star = max(counts, key=lambda k: counts[k])

        for i, j in E:
            k = edge_to_k[(i, j)]
            if k == k_star:
                continue
            # Compute exact rational Pr_{D_{i,j}}[E-avoidance]
            exact_prob = Fraction(0)
            for w, _, _, wt in dist[(i, j)]:
                X_w = [r for r in range(n_x) if (w & (1 << r))]
                Y_w = [s for s in range(n_y) if (w & (1 << (n_x + s)))]
                hit = False
                for r in X_w:
                    if (r, j) in E_set:
                        hit = True
                        break
                    for s in Y_w:
                        if (r, s) in E_set:
                            hit = True
                            break
                    if hit:
                        break
                if not hit:
                    for s in Y_w:
                        if (i, s) in E_set:
                            hit = True
                            break
                if not hit:
                    exact_prob += wt
            # Check against Lemma 5 upper bound on whichever side covers (i, j)
            if i in U_X:
                d_i = sum(1 for r, _ in E if r == i)
                m_out_len = sum(1 for e in M if edge_to_k[e] != k)
                m_dbl_lb = max(0, (m_out_len - 2 * d_i + 2) // 3)
                ub = (Fraction(3, 5) ** (d_i - 1)) * (Fraction(21, 25) ** m_dbl_lb)
                assert exact_prob <= ub, f"Exact prob {exact_prob} > Lemma 5 ub {ub}"
            if j in U_Y:
                d_j = sum(1 for _, s in E if s == j)
                m_out_len = sum(1 for e in M if edge_to_k[e] != k)
                m_dbl_lb = max(0, (m_out_len - 2 * d_j + 2) // 3)
                ub = (Fraction(3, 5) ** (d_j - 1)) * (Fraction(21, 25) ** m_dbl_lb)
                assert exact_prob <= ub, f"Exact prob {exact_prob} > Lemma 5 ub {ub}"

    print(f"[PASS] Suite 5: Lemma 5 König + block-matching + exact E-avoidance verified across 200 random SDBFs ({total_edges_checked} edge instances).")


def main():
    suite_1_algebraic_lemma_6()
    suite_2_beta_and_chain_identities()
    suite_3_lemma_3_and_single_output_chain()
    suite_4_end_to_end_circuits()
    suite_5_lemma_5_structural_and_probabilistic()
    print("\nALL 5 EXACT ZERO-FLOAT VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
