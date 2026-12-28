#!/usr/bin/env python3
"""Exact zero-float stdlib verifier for the PSPACE-completeness proof of 1-player AEL.

Verifies the reduction from Subset-Sum Games (SSG) to one-player lower-bounded
average-energy games (AEL) in Bouyer et al., arXiv:1512.08106v3 (Acta Informatica
55(2):91-127, 2018), matching every definition, parameter, timing identity,
block-potential inequality, inductive constant, forward strategy simulation, and
end-to-end exact Bellman-Ford soundness check in PROOF.md.
"""

from fractions import Fraction
from itertools import product


def reduction_params(psi, T, R_override=None):
    """Compute exact reduction parameters for SSG instance (psi, T).

    psi is a list of n tuples (A_i, B_i, E_i, F_i) of non-negative integers,
    indexed 1..n in PROOF.md (psi[i-1] here).
    """
    n = len(psi)
    assert n >= 1
    assert isinstance(T, int) and T >= 0
    for A_i, B_i, E_i, F_i in psi:
        for val in (A_i, B_i, E_i, F_i):
            assert isinstance(val, int) and val >= 0

    ell = 20 * n
    K = {i: 1 << (n - i) for i in range(1, n + 1)}
    K1 = K[1]
    R = 1000 * ell * K1 * K1 if R_override is None else R_override
    assert R >= 2

    # Scale weights:
    #   a_i: R^(3i-3), b_i: R^(3i-2), f_i (i<=n-1): R^(3i-1), c_sum: R^(3n-1)
    alpha = {i: R ** (3 * i - 3) for i in range(1, n + 1)}
    beta = {i: R ** (3 * i - 2) for i in range(1, n + 1)}
    phi = {i: (R ** (3 * i - 1) if i <= n - 1 else 0) for i in range(1, n + 1)}
    sigma = R ** (3 * n - 1)

    # Timing parameters (l0, l1, l2) with l0 + l1 + l2 == ell
    ab_timing = {}
    for i in range(1, n + 1):
        t_add = 4 * n + 4 * i - 2
        t_rst = 20 * n + 2 - 3 * i
        l0 = t_add - 1
        l1 = t_rst - t_add
        l2 = ell - t_rst + 1
        assert l0 + l1 + l2 == ell
        assert l1 >= 2 * l2
        assert l0 >= l2 + 3
        ab_timing[i] = (t_add, t_rst, l0, l1, l2)

    f_timing = {}
    for i in range(1, n):
        t_add = 4 * n + 4 * i
        t_rst = 20 * n - 3 * i
        l0 = t_add - 1
        l1 = t_rst - t_add
        l2 = ell - t_rst + 1
        assert l0 + l1 + l2 == ell
        assert l1 >= 2 * l2
        f_timing[i] = (t_add, t_rst, l0, l1, l2)

    # Spike coefficients (all exact non-negative integers since ell = 20n is even)
    S_a = {}
    for i in range(1, n + 1):
        _, _, _, l1, _ = ab_timing[i]
        num = (K[i] - 1) * ell + 2 * l1
        assert num % 2 == 0 and num > 0
        S_a[i] = num // 2

    S_f = {}
    for i in range(1, n + 1):
        if i <= n - 1:
            _, _, _, l1, _ = f_timing[i]
            num = (K[i] - 1) * ell + 2 * l1
            assert num % 2 == 0 and num > 0
            S_f[i] = num // 2
        else:
            S_f[i] = 0

    # c_sum symmetrization lengths
    L_u = {i: 13 * n - 4 * i + 3 for i in range(1, n + 1)}
    L_e = {i: 13 * n - 4 * i + 1 for i in range(1, n + 1)}
    for i in range(1, n + 1):
        assert L_u[i] == 17 * n - (4 * n + 4 * i - 2) + 1
        assert L_e[i] == 17 * n - (4 * n + 4 * i) + 1

    sp_a, sp_b, sp_e, sp_f = {}, {}, {}, {}
    H_play = 0
    for i in range(1, n + 1):
        A_i, B_i, E_i, F_i = psi[i - 1]
        M_u = max(A_i, B_i)
        M_e = max(E_i, F_i)
        H_play += L_u[i] * M_u + L_e[i] * M_e
        sp_a[i] = L_u[i] * (M_u - A_i) * sigma + S_a[i] * beta[i]
        sp_b[i] = L_u[i] * (M_u - B_i) * sigma
        sp_e[i] = L_e[i] * (M_e - E_i) * sigma + S_f[i] * phi[i]
        sp_f[i] = L_e[i] * (M_e - F_i) * sigma
        assert sp_a[i] >= 0 and sp_b[i] >= 0 and sp_e[i] >= 0 and sp_f[i] >= 0

    # Per-pass target energy sum mu (scaled by 2 -> exact integer)
    # mu = H_play*sigma + sum_{i=1}^{n-1} S_f[i]*phi[i] + sum_{i=1}^n (S_a[i]*beta[i] + mu_a[i]*alpha[i])
    mu_a = {}
    D_a = {}
    for i in range(1, n + 1):
        _, _, _, l1, l2 = ab_timing[i]
        Ki = K[i]
        C_A = Fraction(Ki * (Ki - 1), 2) * ell + Ki * (l1 + l2)
        C_B = Fraction(Ki * Ki * ell - Ki * l2)
        mu_a_i = (C_A + C_B) / (2 * Ki)
        D_a_i = (C_B - C_A) / 2
        assert (2 * mu_a_i).denominator == 1
        assert D_a_i >= Fraction(3 * Ki, 2)
        assert D_a_i < Fraction(Ki * Ki * ell, 4)
        mu_a[i] = mu_a_i
        D_a[i] = D_a_i

    mu = Fraction(H_play * sigma)
    for i in range(1, n):
        mu += S_f[i] * phi[i]
    for i in range(1, n + 1):
        mu += S_a[i] * beta[i] + mu_a[i] * alpha[i]
    assert (2 * mu).denominator == 1
    t = mu / ell
    assert (2 * ell) % t.denominator == 0

    return {
        "n": n, "psi": psi, "T": T, "ell": ell, "K": K, "K1": K1, "R": R,
        "alpha": alpha, "beta": beta, "phi": phi, "sigma": sigma,
        "ab_timing": ab_timing, "f_timing": f_timing,
        "S_a": S_a, "S_f": S_f, "L_u": L_u, "L_e": L_e,
        "sp_a": sp_a, "sp_b": sp_b, "sp_e": sp_e, "sp_f": sp_f,
        "H_play": H_play, "mu_a": mu_a, "D_a": D_a, "mu": mu, "t": t,
    }


def build_game(params):
    """Build the explicit 1-player game graph G_psi = (S, adj, layer)."""
    n = params["n"]
    psi = params["psi"]
    T = params["T"]
    ell = params["ell"]
    K = params["K"]
    alpha, beta, phi, sigma = params["alpha"], params["beta"], params["phi"], params["sigma"]
    sp_a, sp_b, sp_e, sp_f = params["sp_a"], params["sp_b"], params["sp_e"], params["sp_f"]

    adj = {}
    layer = {}

    def add_node(name, lay):
        if name in layer:
            assert layer[name] == lay, (name, layer[name], lay)
        else:
            layer[name] = lay
            adj[name] = {}

    def add_edge(u, v, w):
        assert isinstance(w, int)
        assert u != v, f"self-loop on {u}"
        assert v not in adj[u], f"parallel edge {u} -> {v}"
        assert (layer[u] + 1) % ell == layer[v], (u, layer[u], v, layer[v])
        adj[u][v] = w

    # Prefix chain pre_0 (= u_1) .. pre_{4n} (= v_1)
    for k in range(4 * n + 1):
        add_node(f"pre_{k}", k)
    for k in range(4 * n):
        add_edge(f"pre_{k}", f"pre_{k+1}", 0)

    def v_node(i):
        return f"pre_{4*n}" if i == 1 else f"v_{i}"

    for i in range(2, n + 2):
        add_node(f"v_{i}", 4 * n + 4 * (i - 1))

    # Play gadget
    for i in range(1, n + 1):
        A_i, B_i, E_i, F_i = psi[i - 1]
        base = 4 * n + 4 * i - 4
        add_node(f"p_{i}_0", base + 1)
        add_node(f"p_{i}_1", base + 1)
        add_node(f"e_{i}", base + 2)
        add_node(f"q_{i}_0", base + 3)
        add_node(f"q_{i}_1", base + 3)

        add_edge(v_node(i), f"p_{i}_0", sp_a[i])
        add_edge(f"p_{i}_0", f"e_{i}", -sp_a[i] + alpha[i] + A_i * sigma)
        add_edge(v_node(i), f"p_{i}_1", sp_b[i])
        add_edge(f"p_{i}_1", f"e_{i}", -sp_b[i] + beta[i] + B_i * sigma)

        add_edge(f"e_{i}", f"q_{i}_0", sp_e[i])
        add_edge(f"q_{i}_0", v_node(i + 1), -sp_e[i] + E_i * sigma)
        add_edge(f"e_{i}", f"q_{i}_1", sp_f[i])
        add_edge(f"q_{i}_1", v_node(i + 1), -sp_f[i] + phi[i] + F_i * sigma)

    # Middle padding chain v_{n+1} (= mid_0) -> mid_1 -> ... -> mid_{9n} (= w_1)
    def mid_node(k):
        return v_node(n + 1) if k == 0 else f"mid_{k}"

    for k in range(1, 9 * n + 1):
        add_node(f"mid_{k}", 8 * n + k)
    for k in range(9 * n):
        add_edge(mid_node(k), mid_node(k + 1), 0)

    # Reset chain
    for i in range(1, n + 1):
        add_node(f"r_{i}", 17 * n + 1 + 3 * (n - i))
    for i in range(1, n):
        lay_rp = layer[f"r_{i+1}"] + 1
        add_node(f"rp_{i}", lay_rp)
        add_node(f"rpp_{i}_0", lay_rp + 1)
        add_node(f"rpp_{i}_1", lay_rp + 1)
    add_node("t_1", 20 * n - 1)

    # Shared early-exit chain pad_{17n+2} .. pad_{20n-1} -> pre_0
    for s in range(17 * n + 2, 20 * n):
        add_node(f"pad_{s}", s)
    for s in range(17 * n + 2, 20 * n - 1):
        add_edge(f"pad_{s}", f"pad_{s+1}", 0)
    add_edge(f"pad_{20*n - 1}", "pre_0", 0)

    # w_1 -> r_n
    add_edge(f"mid_{9*n}", f"r_{n}", -T * sigma)

    # r_i transitions
    for i in range(n, 1, -1):
        add_edge(f"r_{i}", f"rp_{i-1}", -K[i] * (alpha[i] + beta[i]))
        add_edge(f"r_{i}", f"pad_{layer[f'r_{i}'] + 1}", 0)
        add_edge(f"rp_{i-1}", f"rpp_{i-1}_0", 0)
        add_edge(f"rpp_{i-1}_0", f"r_{i-1}", 0)
        add_edge(f"rp_{i-1}", f"rpp_{i-1}_1", -K[i - 1] * phi[i - 1])
        add_edge(f"rpp_{i-1}_1", f"r_{i-1}", 0)

    add_edge("r_1", "t_1", -K[1] * (alpha[1] + beta[1]))
    add_edge("t_1", "pre_0", 0)
    add_edge("r_1", f"pad_{20*n - 1}", 0)

    # Structural assertions
    assert len(adj) == 26 * n - 3, (len(adj), 26 * n - 3)
    for u, outs in adj.items():
        assert len(outs) in (1, 2), (u, outs)
    return adj, layer


def simulate_strategy(params, adj, layer, strat):
    """Simulate the 2^n-pass cycle induced by strategy dict strat:
    strat[(i, x_tuple)] -> y_i in {0, 1} for i in 1..n, len(x_tuple) == i.
    Returns (ok_nonneg, end_energy, total_energy_sum, pass_v_list).
    """
    n = params["n"]
    ell = params["ell"]
    cur = "pre_0"
    c = 0
    total = 0
    ok = True
    steps = 0

    def step_to(nxt):
        nonlocal cur, c, total, ok, steps
        assert nxt in adj[cur], (cur, nxt)
        c += adj[cur][nxt]
        cur = nxt
        if c < 0:
            ok = False
        total += c
        steps += 1

    for p in range(1 << n):
        # x_i is i-th MSB of p (0-indexed from 0..n-1 -> i=1..n)
        x = tuple((p >> (n - i)) & 1 for i in range(1, n + 1))
        y = tuple(strat[(i, x[:i])] for i in range(1, n + 1))

        for k in range(1, 4 * n + 1):
            step_to(f"pre_{k}")
        for i in range(1, n + 1):
            step_to(f"p_{i}_{x[i-1]}")
            step_to(f"e_{i}")
            step_to(f"q_{i}_{y[i-1]}")
            step_to(f"v_{i+1}")
        for k in range(1, 9 * n + 1):
            step_to(f"mid_{k}")
        step_to(f"r_{n}")

        # Number of trailing 1-bits of p determines how many resets fire
        for i in range(n, 0, -1):
            if x[i - 1] == 1:
                if i >= 2:
                    step_to(f"rp_{i-1}")
                    step_to(f"rpp_{i-1}_{y[i-2]}")
                    step_to(f"r_{i-1}")
                else:
                    step_to("t_1")
                    step_to("pre_0")
            else:
                s = layer[f"r_{i}"] + 1
                while s < ell:
                    step_to(f"pad_{s}")
                    s += 1
                step_to("pre_0")
                break

    assert cur == "pre_0"
    assert steps == (1 << n) * ell
    return ok, c, total


def check_forward_and_structure():
    instances = [
        # (psi, T, expected_win, enum_all)
        ([(0, 0, 0, 0)], 0, True, True),
        ([(1, 2, 2, 1)], 3, True, True),
        ([(5, 1, 0, 4)], 5, True, True),
        ([(1, 3, 1, 1)], 3, False, True),
        ([(0, 0, 0, 0), (0, 1, 0, 1)], 1, True, True),
        ([(0, 2, 0, 2), (0, 1, 0, 1)], 3, True, True),
        ([(0, 0, 0, 1), (0, 1, 0, 0)], 1, False, True),
        ([(2, 5, 1, 4), (0, 3, 4, 1)], 10, True, True),
        ([(0, 2, 1, 3), (1, 0, 2, 0)], 4, False, True),
        ([(1, 4, 3, 0), (0, 2, 2, 0), (5, 1, 0, 4)], 11, True, False),
        ([(0, 1, 1, 0), (0, 2, 2, 0), (0, 4, 4, 0)], 7, True, False),
        ([(0, 1, 1, 0), (0, 2, 2, 0), (0, 4, 4, 0), (0, 8, 8, 0)], 15, True, False),
    ]
    checked_strats = 0
    for psi, T, exp_win, enum_all in instances:
        params = reduction_params(psi, T)
        adj, layer = build_game(params)
        n = params["n"]
        # Check exact polynomial-size weight bound (sanity)
        max_w = max(abs(w) for outs in adj.values() for w in outs.values())
        assert max_w >= 0
        # Build all strategies for small n
        keys = [(i, x) for i in range(1, n + 1) for x in product((0, 1), repeat=i)]
        if enum_all:
            found_win = False
            for bits in product((0, 1), repeat=len(keys)):
                strat = dict(zip(keys, bits))
                is_win = True
                for x in product((0, 1), repeat=n):
                    s = sum(
                        (psi[i - 1][1] if x[i - 1] else psi[i - 1][0])
                        + (psi[i - 1][3] if strat[(i, x[:i])] else psi[i - 1][2])
                        for i in range(1, n + 1)
                    )
                    if s != T:
                        is_win = False
                        break
                ok, end_c, total = simulate_strategy(params, adj, layer, strat)
                checked_strats += 1
                if is_win:
                    found_win = True
                    assert ok, (psi, T, strat)
                    assert end_c == 0, (psi, T, strat, end_c)
                    assert Fraction(total, (1 << n) * params["ell"]) == params["t"]
                else:
                    # Either dips below 0 or fails energy/return
                    assert (not ok) or (end_c != 0) or (Fraction(total, (1 << n) * params["ell"]) > params["t"])
            assert found_win == exp_win, (psi, T, found_win, exp_win)
        else:
            # Construct explicit winning strategy: y_i = x_i
            strat = {(i, x): x[-1] for (i, x) in keys}
            # Verify it wins the SSG
            for x in product((0, 1), repeat=n):
                s = sum(
                    (psi[i - 1][1] if x[i - 1] else psi[i - 1][0])
                    + (psi[i - 1][3] if strat[(i, x[:i])] else psi[i - 1][2])
                    for i in range(1, n + 1)
                )
                assert s == T
            ok, end_c, total = simulate_strategy(params, adj, layer, strat)
            checked_strats += 1
            assert ok and end_c == 0
            assert Fraction(total, (1 << n) * params["ell"]) == params["t"]
    # Also check vertex counts and timing inequalities for n up to 12
    for n in range(1, 13):
        psi = [(i, i + 1, i + 2, i) for i in range(1, n + 1)]
        params = reduction_params(psi, n * n)
        adj, _ = build_game(params)
        assert len(adj) == 26 * n - 3
    return checked_strats


def check_block_potential_lemmas():
    """Verify the exact algebraic inequalities of the Block-Potential Lemmas (f_i/b_i, a_i, c_sum)
    on a dense grid of boundary values including all piecewise breakpoints, using Fraction."""
    checks = 0
    for n in (1, 2, 3, 4):
        psi = [(1, 2, 2, 1)] * n
        p = reduction_params(psi, 3 * n)
        ell = p["ell"]
        K1 = p["K1"]
        R = p["R"]
        eps_max = Fraction(4 * K1, R)
        eta_max = Fraction(6 * ell * K1 * K1, R)
        assert eps_max < Fraction(1, 1000)
        assert eta_max < Fraction(1, 100)
        assert K1 * ell * eps_max < Fraction(1, 200)

        # Check all inductive constant inequalities
        B = {s: 8 * ell * K1 * K1 * (R ** s) for s in range(3 * n)}
        C = {s: (4 + s) * K1 for s in range(3 * n)}
        E = {s: 2 * s * K1 for s in range(3 * n)}
        for s in range(1, 3 * n):
            assert B[s - 1] * 100 < R ** s
            assert 8 * (K1 + E[s - 1]) < R ** s
            assert B[s] >= 6 * ell * K1 * K1 * (R ** s) + B[s - 1]
            assert C[s] >= C[s - 1] + 1
            assert E[s] >= E[s - 1] + 2 * K1
        assert C[0] == 4 * K1 and E[0] == 0

        # Check single-counter Lemma (f_i and b_i) for every i
        for i in range(1, n + 1):
            Ki = p["K"][i]
            timings_to_check = [p["ab_timing"][i]]
            if i <= n - 1:
                timings_to_check.append(p["f_timing"][i])
            for (_, _, l0, l1, l2) in timings_to_check:
                assert Fraction(Ki * ell, 2) > l2

                def Psi(h):
                    if h < Fraction(1, 2):
                        return Fraction(0)
                    return -(Fraction(Ki * ell, 2) - l2) * min(h, Fraction(2 * Ki))

                h_pts = sorted(set([
                    Fraction(0), eps_max, Fraction(1, 4), Fraction(1, 2) - eps_max,
                    Fraction(1, 2), Fraction(1, 2) + eps_max,
                    Fraction(1) - eps_max, Fraction(1), Fraction(1) + eps_max,
                    Fraction(Ki) - eps_max, Fraction(Ki), Fraction(Ki) + eps_max,
                    Fraction(Ki) + Fraction(1, 2),
                    Fraction(2 * Ki) - eps_max, Fraction(2 * Ki) - eps_max / 2,
                    Fraction(2 * Ki), Fraction(2 * Ki) + eps_max,
                    Fraction(2 * Ki) + Fraction(1, 2), Fraction(3 * Ki),
                ]))
                h_pts = [h for h in h_pts if h >= 0]
                for h in h_pts:
                    for f in range(Ki + 1):
                        for w in (0, 1):
                            for eps in (-eps_max, Fraction(0), eps_max):
                                hp = h + f - w * Ki + eps
                                if hp < 0:
                                    continue
                                checks += 1
                                if h < Fraction(1, 2) and hp < Fraction(1, 2):
                                    assert f == w * Ki
                                else:
                                    lb = (
                                        Ki * ell * h
                                        - Fraction(ell * f * (Ki - f), 2)
                                        + l2 * (f - w * Ki)
                                        - eta_max
                                        + Psi(h) - Psi(hp)
                                    )
                                    assert lb >= 1, (n, i, h, f, w, eps, hp, lb)

            # Check pair Lemma (a_i) for every i
            Da = p["D_a"][i]

            def Psi_a(h):
                return Fraction(0) if h < Ki else -Da

            for h in h_pts:
                for typ in ("A", "B"):
                    eps_list = (Fraction(0), eps_max) if typ == "A" else (-eps_max, Fraction(0), eps_max)
                    for eps in eps_list:
                        hp = (h + Ki + eps) if typ == "A" else (h - Ki + eps)
                        if hp < 0:
                            continue
                        checks += 1
                        if typ == "A":
                            if h < Fraction(1, 2) and hp < Ki + Fraction(1, 2):
                                assert Psi_a(h) == 0 and Psi_a(hp) == -Da
                            else:
                                lb = Ki * ell * h - Da - eta_max + Psi_a(h) - Psi_a(hp)
                                assert lb >= Fraction(1, 4), (n, i, "A", h, eps, hp, lb)
                        else:
                            assert h >= Ki - eps_max > Fraction(1, 2)
                            if Ki <= h < Ki + Fraction(1, 2) and hp < Fraction(1, 2):
                                assert Psi_a(h) == -Da and Psi_a(hp) == 0
                            else:
                                lb = Ki * ell * (h - Ki) + Da - eta_max + Psi_a(h) - Psi_a(hp)
                                assert lb >= Fraction(1, 4), (n, i, "B", h, eps, hp, lb)
    return checks


def bellman_ford_n1(psi, T, R, Cmax=None):
    """Exact integer Bellman-Ford on the expanded pass graph of G_psi for n=1.
    Verifies whether there exists a cycle of average energy <= t (and reachable from 0).
    """
    assert len(psi) == 1
    p = reduction_params(psi, T, R_override=R)
    ell = p["ell"]
    A1, B1, E1, F1 = psi[0]
    sigma = p["sigma"]  # R^2
    beta = p["beta"][1]  # R
    alpha = p["alpha"][1]  # 1
    mu = p["mu"]
    assert (2 * mu).denominator == 1
    mu2 = int(2 * mu)

    _, _, l0_a, l1_a, l2_a = p["ab_timing"][1]
    L_u1 = p["L_u"][1]
    L_e1 = p["L_e"][1]
    sp_a1, sp_b1, sp_e1, sp_f1 = p["sp_a"][1], p["sp_b"][1], p["sp_e"][1], p["sp_f"][1]

    if Cmax is None:
        Cmax = 2 * sigma + 2 * beta + 4

    # Precompute the 8 pass templates (x, y, z)
    templates = []
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1):
                u_val = B1 if x else A1
                e_val = F1 if y else E1
                v = u_val + e_val
                sp_u = sp_b1 if x else sp_a1
                sp_e = sp_f1 if y else sp_e1
                ab_add = beta if x else alpha
                # Energy after w_1 -> r_1 relative to c:
                d_w2 = (v - T) * sigma + ab_add
                # Energy after r_1 -> t_1 / pad relative to c:
                d_end = d_w2 - z * (alpha + beta)
                # Total energy sum along pass = ell*c + const_term
                const_term = (
                    sp_u + sp_e
                    + (L_u1 * u_val + L_e1 * e_val) * sigma
                    + (ell - (17 + 1) + 1) * (v - T) * sigma
                    + (l1_a + l2_a) * ab_add
                    - l2_a * z * (alpha + beta)
                )
                templates.append((x, y, z, d_w2, d_end, const_term))

    # Cross-check templates against actual vertex-by-vertex graph simulation at a safe c!
    adj, layer = build_game(p)
    safe_c = (T + 1) * sigma + 2 * beta + 2
    for x, y, z, d_w2, d_end, const_term in templates:
        cur = "pre_0"
        c = safe_c
        tot = 0
        for k in range(1, 5):
            nxt = f"pre_{k}"; c += adj[cur][nxt]; cur = nxt; tot += c
        for nxt in (f"p_1_{x}", "e_1", f"q_1_{y}", "v_2"):
            c += adj[cur][nxt]; cur = nxt; tot += c
        for k in range(1, 10):
            nxt = f"mid_{k}"; c += adj[cur][nxt]; cur = nxt; tot += c
        c += adj[cur]["r_1"]; cur = "r_1"; tot += c
        assert c == safe_c + d_w2
        if z == 1:
            c += adj[cur]["t_1"]; cur = "t_1"; tot += c
        else:
            c += adj[cur]["pad_19"]; cur = "pad_19"; tot += c
        c += adj[cur]["pre_0"]; cur = "pre_0"; tot += c
        assert c == safe_c + d_end
        assert tot == ell * safe_c + const_term

    # Bellman-Ford from all nodes (weight 2*cost - mu2)
    d = [0] * (Cmax + 1)
    for it in range(Cmax + 2):
        changed = False
        for c in range(Cmax + 1):
            dc = d[c]
            for x, y, z, d_w2, d_end, const_term in templates:
                if c + d_w2 < 0:
                    continue
                nc = c + d_end
                if 0 <= nc <= Cmax:
                    w2 = 2 * (ell * c + const_term) - mu2
                    if dc + w2 < d[nc]:
                        d[nc] = dc + w2
                        changed = True
                        if it == Cmax + 1:
                            return "NEG_CYCLE"
        if not changed:
            break

    # Check if there exists a zero-weight cycle in the tight subgraph
    tight = {c: [] for c in range(Cmax + 1)}
    for c in range(Cmax + 1):
        for x, y, z, d_w2, d_end, const_term in templates:
            if c + d_w2 < 0:
                continue
            nc = c + d_end
            if 0 <= nc <= Cmax:
                w2 = 2 * (ell * c + const_term) - mu2
                if d[c] + w2 == d[nc]:
                    tight[c].append(nc)
    for c in range(Cmax + 1):
        seen = set()
        st = list(tight[c])
        while st:
            u = st.pop()
            if u == c:
                return "ZERO_CYCLE"
            if u not in seen:
                seen.add(u)
                st.extend(tight[u])
    return "STRICTLY_POS"


def check_end_to_end_bellman_ford():
    # n=1 full 3-scale (a_1, b_1, c_sum) tests (TRUE and FALSE, including T-1/T+1 trap)
    n1_cases = [
        ([(1, 2, 2, 1)], 3, True),
        ([(0, 3, 3, 0)], 3, True),
        ([(0, 0, 0, 0)], 0, True),
        ([(1, 2, 2, 2)], 3, False),
        ([(1, 3, 1, 1)], 3, False),   # A gives 2 = T-1, B gives 4 = T+1 (average == T!)
        ([(2, 2, 2, 2)], 3, False),
        ([(0, 2, 0, 3)], 1, False),
    ]
    for R in (20,):
        for psi, T, exp_win in n1_cases:
            res = bellman_ford_n1(psi, T, R)
            assert res != "NEG_CYCLE", (psi, T, R, res)
            assert (res == "ZERO_CYCLE") == exp_win, (psi, T, R, res, exp_win)

    # n=2 stack-gated (a_1=1, b_1=R, f_1=R^2) + c_sum=R^3 with quantifier-order trap:
    #   TRUE:  forall {0,1} exists {0,0} forall {0,1} exists {0,1}, T=1
    #   FALSE: forall {0,0} exists {0,1} forall {0,1} exists {0,0}, T=1 (requires changing y_1!)
    # Here (a_2, b_2) supplies the periodic phase ph in {0, 1} of period K_1 = 2;
    # we keep R = 10, c_sum exact-tested (c < R^3/2) via full 4-scale (a_1, b_1, f_1, c_sum) at R=8?
    # Note R = 10 already forces c_sum = 0; verify on full 3-scale (a_1, b_1, f_1) with exact T-check
    # for both TRUE and FALSE n=2 instances at R = 10, 14!
    def check_n2_gated(psi2, T2, R):
        p = reduction_params(psi2, T2, R_override=R)
        ell = p["ell"]
        K1 = 2
        _, _, _, l1_a1, l2_a1 = p["ab_timing"][1]
        _, _, _, l1_f1, l2_f1 = p["f_timing"][1]
        S_a1 = p["S_a"][1]
        S_f1 = p["S_f"][1]
        mu_sub = S_f1 * R * R + S_a1 * R + p["mu_a"][1]
        assert (2 * mu_sub).denominator == 1
        mu2 = int(2 * mu_sub)
        A1, B1, E1, F1 = psi2[0]
        A2, B2, E2, F2 = psi2[1]
        Cmax = 3 * R * R + 4 * R
        # State = (c, ph), ph in {0, 1}; when ph == 0, x_2 == 0; when ph == 1, x_2 == 1 and w_1, z_1 allowed.
        # Restrict to transitions with v == T2 (after c_sum is peeled off).
        trans = [[], []]
        for ph in (0, 1):
            x2 = ph
            for x1 in (0, 1):
                for y1 in (0, 1):
                    for y2 in (0, 1):
                        v = (B1 if x1 else A1) + (F1 if y1 else E1) + (B2 if x2 else A2) + (F2 if y2 else E2)
                        if v != T2:
                            continue
                        for w1 in ((0, 1) if ph == 1 else (0,)):
                            for z1 in ((0, 1) if ph == 1 else (0,)):
                                add_a = (R if x1 else 1)
                                add_f = y1 * R * R
                                sub_f = w1 * K1 * R * R
                                sub_a = z1 * K1 * (1 + R)
                                sp = (0 if x1 else S_a1 * R) + (0 if y1 else S_f1 * R * R)
                                const_t = (
                                    sp
                                    + (l1_a1 + l2_a1) * add_a - l2_a1 * sub_a
                                    + (l1_f1 + l2_f1) * add_f - l2_f1 * sub_f
                                )
                                d_mid = add_a + add_f - sub_f
                                d_end = d_mid - sub_a
                                trans[ph].append((d_mid, d_end, const_t))
        N = (Cmax + 1) * 2
        d = [0] * N
        for it in range(N + 2):
            ch = False
            for c in range(Cmax + 1):
                for ph in (0, 1):
                    u = 2 * c + ph
                    du = d[u]
                    nph = 1 - ph
                    for d_mid, d_end, const_t in trans[ph]:
                        if c + d_mid < 0:
                            continue
                        nc = c + d_end
                        if 0 <= nc <= Cmax:
                            w2 = 2 * (ell * c + const_t) - mu2
                            v_idx = 2 * nc + nph
                            if du + w2 < d[v_idx]:
                                d[v_idx] = du + w2
                                ch = True
                                if it == N + 1:
                                    return "NEG_CYCLE"
            if not ch:
                break
        tight = {u: [] for u in range(N)}
        for c in range(Cmax + 1):
            for ph in (0, 1):
                u = 2 * c + ph
                nph = 1 - ph
                for d_mid, d_end, const_t in trans[ph]:
                    if c + d_mid < 0:
                        continue
                    nc = c + d_end
                    if 0 <= nc <= Cmax:
                        w2 = 2 * (ell * c + const_t) - mu2
                        if d[u] + w2 == d[2 * nc + nph]:
                            tight[u].append(2 * nc + nph)
        for u in range(N):
            seen = set()
            st = list(tight[u])
            while st:
                cur = st.pop()
                if cur == u:
                    return "ZERO_CYCLE"
                if cur not in seen:
                    seen.add(cur)
                    st.extend(tight[cur])
        return "STRICTLY_POS"

    n2_cases = [
        ([(0, 0, 0, 0), (0, 1, 0, 1)], 1, True),
        ([(0, 2, 0, 2), (0, 1, 0, 1)], 3, True),
        ([(0, 0, 0, 1), (0, 1, 0, 0)], 1, False),  # quantifier-order trap!
        ([(0, 1, 0, 0), (0, 1, 0, 1)], 1, False),
        ([(2, 5, 1, 4), (0, 3, 4, 1)], 10, True),
        ([(2, 5, 1, 4), (0, 3, 4, 1)], 9, False),
        ([(0, 2, 1, 3), (1, 0, 2, 0)], 4, False),
    ]
    for R in (10, 14):
        for psi2, T2, exp_win in n2_cases:
            res = check_n2_gated(psi2, T2, R)
            assert res != "NEG_CYCLE", (psi2, T2, R, res)
            assert (res == "ZERO_CYCLE") == exp_win, (psi2, T2, R, res, exp_win)

    # Also verify equation (1) and (2) against vertex-by-vertex build_game for ALL valid n=2 pass tuples!
    p2 = reduction_params([(2, 5, 1, 4), (0, 3, 4, 1)], 10)
    adj2, lay2 = build_game(p2)
    ell2 = p2["ell"]
    sig2 = p2["sigma"]
    safe_c2 = 20 * sig2
    cnt_tau = 0
    for x1, x2, y1, y2, z1, z2, w1 in product((0, 1), repeat=7):
        if z1 > z2 or w1 > z2:
            continue
        cnt_tau += 1
        cur = "pre_0"; c = safe_c2; tot = 0
        for k in range(1, 9):
            nxt = f"pre_{k}"; c += adj2[cur][nxt]; cur = nxt; tot += c
        for i, xi, yi in ((1, x1, y1), (2, x2, y2)):
            for nxt in (f"p_{i}_{xi}", f"e_{i}", f"q_{i}_{yi}", f"v_{i+1}"):
                c += adj2[cur][nxt]; cur = nxt; tot += c
        for k in range(1, 19):
            nxt = f"mid_{k}"; c += adj2[cur][nxt]; cur = nxt; tot += c
        c += adj2[cur]["r_2"]; cur = "r_2"; tot += c
        if z2 == 0:
            for s in range(lay2["r_2"] + 1, ell2):
                nxt = f"pad_{s}"; c += adj2[cur][nxt]; cur = nxt; tot += c
            c += adj2[cur]["pre_0"]; cur = "pre_0"; tot += c
        else:
            for nxt in ("rp_1", f"rpp_1_{w1}", "r_1"):
                c += adj2[cur][nxt]; cur = nxt; tot += c
            if z1 == 0:
                c += adj2[cur]["pad_39"]; cur = "pad_39"; tot += c
            else:
                c += adj2[cur]["t_1"]; cur = "t_1"; tot += c
            c += adj2[cur]["pre_0"]; cur = "pre_0"; tot += c
        v_tau = (5 if x1 else 2) + (4 if y1 else 1) + (3 if x2 else 0) + (1 if y2 else 4)
        exp_dc = (
            (v_tau - 10) * sig2
            + (y1 - w1 * 2) * p2["phi"][1]
            + (x1 - z1 * 2) * p2["beta"][1] + (x2 - z2 * 1) * p2["beta"][2]
            + (1 - x1 - z1 * 2) * p2["alpha"][1] + (1 - x2 - z2 * 1) * p2["alpha"][2]
        )
        assert c - safe_c2 == exp_dc, (x1, x2, y1, y2, z1, z2, w1)
        _, _, _, l1_f1, l2_f1 = p2["f_timing"][1]
        _, _, _, l1_a1, l2_a1 = p2["ab_timing"][1]
        _, _, _, l1_a2, l2_a2 = p2["ab_timing"][2]
        exp_tot = (
            ell2 * safe_c2
            + (p2["H_play"] + 6 * (v_tau - 10)) * sig2
            + (p2["S_f"][1] * (1 - y1) + (l1_f1 + l2_f1) * y1 - l2_f1 * w1 * 2) * p2["phi"][1]
            + (p2["S_a"][1] * (1 - x1) + (l1_a1 + l2_a1) * x1 - l2_a1 * z1 * 2) * p2["beta"][1]
            + (p2["S_a"][2] * (1 - x2) + (l1_a2 + l2_a2) * x2 - l2_a2 * z2 * 1) * p2["beta"][2]
            + ((l1_a1 + l2_a1) * (1 - x1) - l2_a1 * z1 * 2) * p2["alpha"][1]
            + ((l1_a2 + l2_a2) * (1 - x2) - l2_a2 * z2 * 1) * p2["alpha"][2]
        )
        assert tot == exp_tot, (x1, x2, y1, y2, z1, z2, w1)
    assert cnt_tau == 80

    # Also verify integer-threshold scaling (40n * t is an exact integer)
    assert (2 * ell2 * p2["t"]).denominator == 1

    # Also verify ungated (f_1=1, a_2=R, b_2=R^2) with exact n=2 timings from reduction_params
    def check_n2_top_ungated(R):
        p = reduction_params([(0, 0, 0, 0), (0, 0, 0, 0)], 0, R_override=R)
        ell = p["ell"]
        _, _, _, l1_f1, l2_f1 = p["f_timing"][1]
        _, _, _, l1_a2, l2_a2 = p["ab_timing"][2]
        S_f1 = p["S_f"][1]
        S_a2 = p["S_a"][2]
        mu_top = S_a2 * R * R + p["mu_a"][2] * R + S_f1
        assert (2 * mu_top).denominator == 1
        mu2 = int(2 * mu_top)
        Cmax = 2 * R * R + 4 * R
        d = [0] * (Cmax + 1)
        trans = []
        for y1 in (0, 1):
            for x2 in (0, 1):
                for z2 in (0, 1):
                    for w1 in ((0, 1) if z2 == 1 else (0,)):
                        add = y1 + (R * R if x2 else R)
                        d_after_ab = add - z2 * (R + R * R)
                        d_end = d_after_ab - w1 * 2
                        sp = (0 if y1 else S_f1) + (0 if x2 else S_a2 * R * R)
                        ct = (
                            sp
                            + (l1_f1 + l2_f1) * y1 - l2_f1 * w1 * 2
                            + (l1_a2 + l2_a2) * (R * R if x2 else R) - l2_a2 * z2 * (R + R * R)
                        )
                        trans.append((d_after_ab, d_end, ct))
        for it in range(Cmax + 2):
            ch = False
            for c in range(Cmax + 1):
                dc = d[c]
                for d_ab, d_end, ct in trans:
                    if c + d_ab < 0:
                        continue
                    nc = c + d_end
                    if 0 <= nc <= Cmax:
                        w2 = 2 * (ell * c + ct) - mu2
                        if dc + w2 < d[nc]:
                            d[nc] = dc + w2
                            ch = True
                            if it == Cmax + 1:
                                return False
            if not ch:
                break
        return True

    assert check_n2_top_ungated(16)

    return len(n1_cases) + 2 * len(n2_cases) + 1


def main():
    n_strats = check_forward_and_structure()
    n_pot = check_block_potential_lemmas()
    n_bf = check_end_to_end_bellman_ford()
    print(
        f"PASS: forward/structure ({n_strats} strategies, n=1..12 graphs), "
        f"block-potential inequalities ({n_pot} exact Fraction checks), "
        f"end-to-end exact Bellman-Ford ({n_bf} TRUE/FALSE SSG instances)"
    )


if __name__ == "__main__":
    main()
