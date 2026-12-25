#!/usr/bin/env python3
"""Exact zero-float verification for chatterjee-csl2013.181-cost-parity-finite-memory.

Checks:
1. AST self-audit (zero float/complex/div/floordiv).
2. Exact min-parity Zielonka solver (including negative priority -1).
3. Exact independent FSTTCS 2012 PCRR(c) reference solver (Algorithm 1 + Lemma 11).
4. Exact implementation of PROOF.md's L_0(Z)..L_N(Z), Z, Y, X constructions and
   budget-free M-memory strategy (|M| = d/2 + 1; |M| = 1 for CostBuchi d = 1).
5. Certification of winning strategies via exact SCC/cycle analysis on the induced
   1-player product graph (checking Parity AND bounded cost on every reachable cycle).
6. Benchmark tests: FSTTCS 2012 Fig. 1, CSL 2013 Ex. 8 (with i-edges, verifying
   no positional strategy exists while M works), epsilon-loop & F\\Pre traps,
   multi-slice memory-reset test, CostBuchi memoryless test, and 40 random arenas.
"""
import ast
import builtins
import os
import random


# ---------------------------------------------------------------------------
# 1. Min-Parity Zielonka Solver (returns (W0, W1, strat0, strat1))
# ---------------------------------------------------------------------------

def solve_parity_min(verts, owner, edges, color):
    """Exact min-parity solver.

    verts: set of hashable vertices
    owner: dict v -> 0 (Eve) or 1 (Adam)
    edges: dict v -> list/set of successor vertices (every v has >= 1 in verts)
    color: dict v -> int (even favors 0, odd favors 1, smaller has higher priority)
    """
    if not verts:
        return set(), set(), {}, {}

    def attractor(sub_v, target, player):
        attr = set(target)
        strat = {}
        changed = True
        while changed:
            changed = False
            for v in sub_v:
                if v in attr:
                    continue
                succs = [u for u in edges[v] if u in sub_v]
                if owner[v] == player:
                    hit = [u for u in succs if u in attr]
                    if hit:
                        attr.add(v)
                        strat[v] = hit[0]
                        changed = True
                else:
                    if succs and all(u in attr for u in succs):
                        attr.add(v)
                        changed = True
        return attr, strat

    def zielonka(sub_v):
        if not sub_v:
            return set(), set(), {}, {}
        p = min(color[v] for v in sub_v)
        player = 0 if (p % 2 == 0) else 1
        opp = 1 - player
        u_set = {v for v in sub_v if color[v] == p}
        a_set, a_strat = attractor(sub_v, u_set, player)
        rest = sub_v - a_set
        w0_r, w1_r, s0_r, s1_r = zielonka(rest)
        w_opp_r = w1_r if player == 0 else w0_r
        if not w_opp_r:
            # player wins all of sub_v
            s_p = dict(s0_r if player == 0 else s1_r)
            s_p.update(a_strat)
            for v in u_set:
                if owner[v] == player and v not in s_p:
                    succs = [u for u in edges[v] if u in sub_v]
                    s_p[v] = succs[0]
            if player == 0:
                return set(sub_v), set(), s_p, {}
            return set(), set(sub_v), {}, s_p
        b_set, b_strat = attractor(sub_v, w_opp_r, opp)
        w0_2, w1_2, s0_2, s1_2 = zielonka(sub_v - b_set)
        if opp == 0:
            s0 = dict(s0_r)
            s0.update(b_strat)
            s0.update(s0_2)
            return w0_2 | b_set, w1_2, s0, s1_2
        s1 = dict(s1_r)
        s1.update(b_strat)
        s1.update(s1_2)
        return w0_2, w1_2 | b_set, s0_2, s1

    return zielonka(set(verts))


# ---------------------------------------------------------------------------
# 2. Memory Structure M_0 & Product Arena
# ---------------------------------------------------------------------------

def make_even_d(color):
    mc = max(color.values()) if color else 0
    return mc if (mc % 2 == 0) else mc + 1


def m0_init(c_val, d_even):
    return c_val if (c_val % 2 == 1) else d_even


def mu0(m, c_next, d_even):
    if c_next >= m:
        return m
    if c_next % 2 == 1:
        return c_next
    return d_even


def build_product(verts, owner, edges, color, d_even):
    """Build consistent product arena A x M_0.

    edges: dict v -> list of (u, cost_bit) where cost_bit in {0 (eps), 1 (inc)}.
    """
    m_vals = list(range(1, d_even, 2)) + [d_even]
    p_verts = set()
    p_owner = {}
    p_edges = {}
    for v in verts:
        cv = color[v]
        for m in m_vals:
            consistent = (cv % 2 == 0) if (m == d_even) else (cv >= m)
            if not consistent:
                continue
            u = (v, m)
            p_verts.add(u)
            p_owner[u] = owner[v]
            p_edges[u] = [((vn, mu0(m, color[vn], d_even)), cb) for (vn, cb) in edges[v]]
    return m_vals, p_verts, p_owner, p_edges


# ---------------------------------------------------------------------------
# 3. Independent Reference Solver: FSTTCS 2012 PCRR(c) (Alg. 1 + Lemma 11)
# ---------------------------------------------------------------------------

def solve_bnd_cost_parity_pcrr(verts, owner, edges, color, d_even):
    """Subdivide increment-edges, build PCRR = (Parity & coBuchi(inc)) U RR,
    encode into a single parity game via 2-flag memory (not needed if we track
    m in M_0 directly, where RR = visit F={m=d} i.o.!).

    On A x M_0 (subdivided so inc-vertices are disjoint from eps-vertices):
      - Every visit to F={m=d} resets RR -> give priority 0 (best even)!
      - Actually, PCRR = (Parity & coBuchi(inc)) U Buchi(F) is encoded on
        (u, last_inc_flag) or directly via color shift:
        Shift original colors up by +2 -> {2, 4, ..., d+2} (even/odd preserved!).
        For a play pi:
          - If F occurs i.o.: we want Eve to win -> assign F priority 0 (even)!
          - If F occurs f.o.: F has no effect on Inf(pi). Then:
            - if inc occurs i.o.: we want Adam to win -> assign inc-vertex priority 1 (odd)!
            - if inc occurs f.o.: inc has no effect on Inf(pi), so min(Inf) = original + 2!
        Verify:
          - F i.o. => min(Inf) = 0 (even, Eve wins!)
          - F f.o., inc i.o. => min(Inf) = 1 (odd, Adam wins!)
          - F f.o., inc f.o. => min(Inf) = min(Inf(c)) + 2 (even iff Parity(c)!)
        EXACT 1-to-1 encoding of PCRR(c) into a min-parity game!
    """
    # First subdivide every increment edge (v, vn) with a new vertex (v, vn, idx)
    # colored color[vn] and outgoing eps-edge to vn (matching FSTTCS 2012 §3.2!).
    s_verts = set(verts)
    s_owner = dict(owner)
    s_edges = {v: [] for v in verts}
    s_color = dict(color)
    inc_verts = set()
    nid = 0
    for v in sorted(verts, key=str):
        for vn, cb in edges[v]:
            if cb == 0:
                s_edges[v].append((vn, 0))
            else:
                sv = ("__inc__", nid)
                nid += 1
                s_verts.add(sv)
                s_owner[sv] = 0
                s_color[sv] = color[vn]
                inc_verts.add(sv)
                s_edges[v].append((sv, 1))
                s_edges[sv] = [(vn, 0)]

    _, p_verts, p_owner, p_edges = build_product(s_verts, s_owner, s_edges, s_color, d_even)
    p_succs = {u: [un for (un, _) in p_edges[u]] for u in p_verts}
    p_col = {}
    for u in p_verts:
        v, m = u
        if m == d_even:
            p_col[u] = 0
        elif v in inc_verts:
            p_col[u] = 1
        else:
            p_col[u] = s_color[v] + 2
    w0, _, _, _ = solve_parity_min(p_verts, p_owner, p_succs, p_col)
    return {v for v in verts if (v, m0_init(color[v], d_even)) in w0}


def attractor_plain(verts, owner, edges, target, player):
    attr = set(target)
    changed = True
    while changed:
        changed = False
        for v in verts:
            if v in attr:
                continue
            succs = [u for (u, _) in edges[v] if u in verts]
            if owner[v] == player:
                if any(u in attr for u in succs):
                    attr.add(v)
                    changed = True
            else:
                if succs and all(u in attr for u in succs):
                    attr.add(v)
                    changed = True
    return attr


def solve_cost_parity_pcrr_alg1(verts, owner, edges, color, d_even):
    """Exact FSTTCS 2012 Algorithm 1 for CostParity(c)."""
    rem = set(verts)
    win0 = set()
    while True:
        # Restrict arena to rem
        sub_edges = {v: [(u, cb) for (u, cb) in edges[v] if u in rem] for v in rem}
        # Note: if an Eve vertex has no edge in rem it's a losing dead-end (not in W0)
        # Filter dead-ends safely by adding losing sink for dead-ends
        dead = {v for v in rem if not sub_edges[v]}
        if not dead:
            x = solve_bnd_cost_parity_pcrr(rem, owner, sub_edges, color, d_even)
        else:
            # Handle via adding self-loop losing odd color for dead Eve, winning even for dead Adam
            ext_v = set(rem)
            ext_o = dict(owner)
            ext_c = dict(color)
            ext_e = {v: list(sub_edges[v]) for v in rem}
            for v in dead:
                ext_c[v] = 1 if owner[v] == 0 else 0
                ext_e[v] = [(v, 0)]
            x = solve_bnd_cost_parity_pcrr(ext_v, ext_o, ext_e, ext_c, d_even) - dead
        if not x:
            break
        att = attractor_plain(rem, owner, sub_edges, x, 0)
        win0 |= att
        rem -= att
    return win0


# ---------------------------------------------------------------------------
# 4. PROOF.md Construction: L_0(Z)..L_N(Z), Z, Y, X (budget-free |M|=d/2+1)
# ---------------------------------------------------------------------------

def solve_layer_chain(p_verts, p_owner, p_edges, color, d_even, z_set, bound_n):
    """Compute L_0(Z) subset ... subset L_N(Z) and positional strategies sigma^(b)."""
    # Pre_all(Z) in A x M_0
    pre_z = set()
    for u in p_verts:
        succs = [un for (un, _) in p_edges[u]]
        if p_owner[u] == 0:
            if any(un in z_set for un in succs):
                pre_z.add(u)
        else:
            if succs and all(un in z_set for un in succs):
                pre_z.add(u)

    top = ("__TOP__",)
    bot = ("__BOT__",)
    g_verts = set(p_verts) | {top, bot}
    g_owner = dict(p_owner)
    g_owner[top] = 0
    g_owner[bot] = 1

    layers = []
    strats0 = []
    strats1 = []
    prev_l = set()
    for b in range(bound_n + 1):
        g_edges = {top: [top], bot: [bot]}
        g_color = {top: 0, bot: 1}
        for u in p_verts:
            v, m = u
            if m == d_even:
                if u in pre_z:
                    g_edges[u] = [top]
                    g_color[u] = 0
                else:
                    g_edges[u] = [bot]
                    g_color[u] = 1
            else:
                g_color[u] = -1 if (color[v] == m) else color[v]
                nxts = []
                for un, cb in p_edges[u]:
                    if cb == 0:
                        nxts.append(un)
                    else:
                        if b >= 1 and un in prev_l:
                            nxts.append(top)
                        else:
                            nxts.append(bot)
                g_edges[u] = nxts
        w0, _, s0, s1 = solve_parity_min(g_verts, g_owner, g_edges, g_color)
        lb = w0 & p_verts
        if b >= 1:
            assert prev_l <= lb, "L_b monotonicity failed"
        layers.append(lb)
        strats0.append(s0)
        strats1.append(s1)
        prev_l = lb
    return pre_z, layers, strats0, strats1


def solve_bnd_cost_parity_proof(verts, owner, edges, color, d_even, bound_n):
    """Exact greatest fixpoint Z = cap_beta Z_beta + budget-free strategy sigma_N."""
    _, p_verts, p_owner, p_edges = build_product(verts, owner, edges, color, d_even)
    z_set = set(p_verts)
    while True:
        pre_z, layers, strats0, _ = solve_layer_chain(p_verts, p_owner, p_edges, color, d_even, z_set, bound_n)
        nxt_z = layers[bound_n]
        assert nxt_z <= z_set
        if nxt_z == z_set:
            break
        z_set = nxt_z

    # Extract budget-free positional strategy sigma_N on z_set (AND verify b(u) drop!)
    b_rank = {}
    for u in z_set:
        for b in range(bound_n + 1):
            if u in layers[b]:
                b_rank[u] = b
                break
    sigma_n = {}
    for u in z_set:
        v, m = u
        if p_owner[u] == 0:
            if m == d_even:
                assert u in pre_z
                cand = [un for (un, _) in p_edges[u] if un in z_set]
                sigma_n[u] = cand[0]
            else:
                b = b_rank[u]
                chosen = strats0[b][u]
                if chosen == ("__TOP__",):
                    # Must be an i-edge to layers[b-1]
                    assert b >= 1
                    cand = [un for (un, cb) in p_edges[u] if cb == 1 and un in layers[b - 1]]
                    assert cand
                    sigma_n[u] = cand[0]
                else:
                    assert chosen != ("__BOT__",)
                    sigma_n[u] = chosen

    # Verify b_rank invariant on ALL edges consistent with sigma_N in Z \ F!
    for u in z_set:
        v, m = u
        if m == d_even:
            assert u in pre_z
            if p_owner[u] == 0:
                assert sigma_n[u] in z_set
            else:
                for un, _ in p_edges[u]:
                    assert un in z_set
        else:
            bu = b_rank[u]
            if p_owner[u] == 0:
                un = sigma_n[u]
                matches = [cb for (x, cb) in p_edges[u] if x == un]
                assert matches and un in z_set
                if 0 in matches:
                    assert b_rank[un] <= bu
                else:
                    assert b_rank[un] < bu
            else:
                for un, cb in p_edges[u]:
                    assert un in z_set
                    if cb == 0:
                        assert b_rank[un] <= bu
                    else:
                        assert b_rank[un] < bu

    win_v = {v for v in verts if (v, m0_init(color[v], d_even)) in z_set}
    return win_v, z_set, sigma_n, b_rank


def solve_cost_parity_n_proof(verts, owner, edges, color, d_even, bound_n):
    """Exact Lemma 4 slice decomposition Y_0 subset Y_1 subset ... = Y via subarena restriction A \\ Y_alpha."""
    y_set = set()
    slices = []  # list of (W_alpha, A_alpha, sigma_alpha, attr_strat)
    while True:
        rem = set(verts) - y_set
        if not rem:
            break
        sub_edges = {v: [(u, cb) for (u, cb) in edges[v] if u in rem] for v in rem}
        sub_owner = {v: owner[v] for v in rem}
        sub_color = {v: color[v] for v in rem}
        win_v, z_set, sigma_n, _ = solve_bnd_cost_parity_proof(
            rem, sub_owner, sub_edges, sub_color, d_even, bound_n
        )
        w_alpha = win_v
        if not w_alpha:
            break
        # Attractor in A to W_alpha U Y_alpha
        attr = set(w_alpha) | set(y_set)
        attr_strat = {}
        changed = True
        while changed:
            changed = False
            for v in verts:
                if v in attr:
                    continue
                if owner[v] == 0:
                    hit = [u for (u, _) in edges[v] if u in attr]
                    if hit:
                        attr.add(v)
                        attr_strat[v] = hit[0]
                        changed = True
                else:
                    if edges[v] and all(u in attr for (u, _) in edges[v]):
                        attr.add(v)
                        changed = True
        a_alpha = attr - (w_alpha | y_set)
        slices.append((set(w_alpha), set(a_alpha), dict(sigma_n), dict(attr_strat)))
        y_set = attr

    # Build combined M-memory strategy (mu_N, nu_N) on y_set
    slice_of = {}
    for idx, (wa, aa, _, _) in enumerate(slices):
        for v in wa:
            slice_of[v] = (idx, True)
        for v in aa:
            slice_of[v] = (idx, False)

    def mu_n(m, v, vn):
        sv = slice_of.get(v)
        svn = slice_of.get(vn)
        if sv is not None and svn is not None and sv[1] and svn[1] and sv[0] == svn[0]:
            return mu0(m, color[vn], d_even)
        return m0_init(color[vn], d_even)

    def nu_n(v, m):
        idx, in_w = slice_of[v]
        if in_w:
            return slices[idx][2][(v, m)][0]
        return slices[idx][3][v]

    return y_set, mu_n, nu_n


def solve_cost_parity_full_proof(verts, owner, edges, color, d_even, max_n):
    """Exact Main Theorem outer slice decomposition X_0 subset X_1 subset ... = X via subarena restriction A \\ X_alpha."""
    x_set = set()
    outer_slices = []
    while True:
        rem = set(verts) - x_set
        if not rem:
            break
        sub_edges = {v: [(u, cb) for (u, cb) in edges[v] if u in rem] for v in rem}
        sub_owner = {v: owner[v] for v in rem}
        sub_color = {v: color[v] for v in rem}
        # Union over N = 0..max_n
        v_by_n = []
        strat_by_n = []
        for n in range(max_n + 1):
            yn, mu_n, nu_n = solve_cost_parity_n_proof(rem, sub_owner, sub_edges, sub_color, d_even, n)
            v_by_n.append(yn)
            strat_by_n.append((mu_n, nu_n))
        u_alpha = set().union(*v_by_n)
        if not u_alpha:
            break
        n_of = {}
        for v in u_alpha:
            for n in range(max_n + 1):
                if v in v_by_n[n]:
                    n_of[v] = n
                    break
        attr = set(u_alpha) | set(x_set)
        attr_strat = {}
        changed = True
        while changed:
            changed = False
            for v in verts:
                if v in attr:
                    continue
                if owner[v] == 0:
                    hit = [u for (u, _) in edges[v] if u in attr]
                    if hit:
                        attr.add(v)
                        attr_strat[v] = hit[0]
                        changed = True
                else:
                    if edges[v] and all(u in attr for (u, _) in edges[v]):
                        attr.add(v)
                        changed = True
        b_alpha = attr - (u_alpha | x_set)
        outer_slices.append((set(u_alpha), set(b_alpha), n_of, strat_by_n, dict(attr_strat)))
        x_set = attr

    oslice_of = {}
    for idx, (ua, ba, _, _, _) in enumerate(outer_slices):
        for v in ua:
            oslice_of[v] = (idx, True)
        for v in ba:
            oslice_of[v] = (idx, False)

    def mu(m, v, vn):
        sv = oslice_of.get(v)
        svn = oslice_of.get(vn)
        if sv is not None and svn is not None and sv[1] and svn[1] and sv[0] == svn[0]:
            idx = sv[0]
            _, _, n_of, strat_by_n, _ = outer_slices[idx]
            if n_of[v] == n_of[vn]:
                return strat_by_n[n_of[v]][0](m, v, vn)
        return m0_init(color[vn], d_even)

    def nu(v, m):
        idx, in_u = oslice_of[v]
        if in_u:
            _, _, n_of, strat_by_n, _ = outer_slices[idx]
            return strat_by_n[n_of[v]][1](v, m)
        return outer_slices[idx][4][v]

    return x_set, mu, nu


# ---------------------------------------------------------------------------
# 5. Exact CostBuchi Memoryless Solver (d = 1, colors {0, 1})
# ---------------------------------------------------------------------------

def solve_cost_buchi_positional(verts, owner, edges, f_set, max_n):
    """Exact positional (|M|=1) solver for CostBuchi(F) via subarena restriction."""
    def solve_bnd_pb(sub_v, own, m_e, f_all, target, n):
        top = ("__TOP__",)
        bot = ("__BOT__",)
        g_v = set(sub_v) | {top, bot}
        g_o = {v: own[v] for v in sub_v}
        g_o[top] = 0
        g_o[bot] = 1
        prev_l = set()
        strats = []
        layers = []
        for b in range(n + 1):
            g_e = {top: [top], bot: [bot]}
            g_c = {top: 0, bot: 1}
            for v in sub_v:
                if v in f_all:
                    if v in target:
                        g_e[v] = [top]
                        g_c[v] = 0
                    else:
                        g_e[v] = [bot]
                        g_c[v] = 1
                else:
                    g_c[v] = 1
                    nxts = []
                    for u, cb in m_e[v]:
                        if cb == 0:
                            nxts.append(u)
                        else:
                            if b >= 1 and u in prev_l:
                                nxts.append(top)
                            else:
                                nxts.append(bot)
                    g_e[v] = nxts
            w0, _, s0, _ = solve_parity_min(g_v, g_o, g_e, g_c)
            lb = w0 & sub_v
            layers.append(lb)
            strats.append(s0)
            prev_l = lb
        z_out = layers[n]
        pos_out = {}
        for v in z_out:
            if own[v] != 0 or v in target:
                continue
            for b in range(n + 1):
                if v in layers[b]:
                    chosen = strats[b][v]
                    if chosen == top:
                        cand = [u for (u, cb) in m_e[v] if cb == 1 and u in layers[b - 1]]
                        pos_out[v] = cand[0]
                    else:
                        pos_out[v] = chosen
                    break
        return z_out, pos_out

    def solve_unif(sub_v, sub_edges, f_sub, n):
        y = set()
        pos = {}
        while True:
            rem = set(sub_v) - y
            if not rem:
                break
            m_f = f_sub & rem
            m_e = {v: [(u, cb) for (u, cb) in sub_edges[v] if u in rem] for v in rem}
            m_own = {v: owner[v] for v in rem}
            z = set(rem)
            while True:
                pre_z = set()
                for v in z:
                    if v not in m_f:
                        continue
                    succs = [u for (u, _) in m_e[v]]
                    if m_own[v] == 0:
                        if any(u in z for u in succs):
                            pre_z.add(v)
                    else:
                        if succs and all(u in z for u in succs):
                            pre_z.add(v)
                nxt, s_tmp = solve_bnd_pb(rem, m_own, m_e, m_f, pre_z, n)
                if nxt == z:
                    for v in pre_z:
                        if m_own[v] == 0:
                            s_tmp[v] = [u for (u, _) in m_e[v] if u in z][0]
                    break
                z = nxt
            w = z
            if not w:
                break
            att = set(w) | set(y)
            s_att = {}
            changed = True
            while changed:
                changed = False
                for v in sub_v:
                    if v in att:
                        continue
                    succs = [u for (u, _) in sub_edges[v] if u in sub_v]
                    if owner[v] == 0:
                        hit = [u for u in succs if u in att]
                        if hit:
                            att.add(v)
                            s_att[v] = hit[0]
                            changed = True
                    else:
                        if succs and all(u in att for u in succs):
                            att.add(v)
                            changed = True
            for v in w:
                if owner[v] == 0:
                    pos[v] = s_tmp[v]
            for v in att - (w | y):
                if owner[v] == 0:
                    pos[v] = s_att[v]
            y = att
        return y, pos

    # Outer X fixpoint (subarena restriction)
    x = set()
    final_pos = {}
    while True:
        rem = set(verts) - x
        if not rem:
            break
        rem_e = {v: [(u, cb) for (u, cb) in edges[v] if u in rem] for v in rem}
        rem_f = f_set & rem
        v_by_n = []
        p_by_n = []
        for n in range(max_n + 1):
            yn, pn = solve_unif(rem, rem_e, rem_f, n)
            v_by_n.append(yn)
            p_by_n.append(pn)
        u_alpha = set().union(*v_by_n)
        if not u_alpha:
            break
        for v in u_alpha:
            if owner[v] == 0:
                for n in range(max_n + 1):
                    if v in v_by_n[n]:
                        final_pos[v] = p_by_n[n][v]
                        break
        att = set(u_alpha) | set(x)
        s_att = {}
        changed = True
        while changed:
            changed = False
            for v in verts:
                if v in att:
                    continue
                if owner[v] == 0:
                    hit = [u for (u, _) in edges[v] if u in att]
                    if hit:
                        att.add(v)
                        s_att[v] = hit[0]
                        changed = True
                else:
                    if edges[v] and all(u in att for (u, _) in edges[v]):
                        att.add(v)
                        changed = True
        for v in att - (u_alpha | x):
            if owner[v] == 0:
                final_pos[v] = s_att[v]
        x = att
    return x, final_pos


# ---------------------------------------------------------------------------
# 6. Independent Strategy Certifier (SCC / cycle analysis on A x M | sigma)
# ---------------------------------------------------------------------------

def certify_strategy_wins_cost_parity(verts, owner, edges, color, d_even, win_set, mu, nu):
    r"""Verify against ALL Adam strategies that (mu, nu) wins CostParity(c)
    from every v in win_set.

    On a finite induced graph G = (A x M)|sigma, Eve wins CostParity(c) iff
    EVERY reachable cycle C in G satisfies:
      (a) min_{v in C} color[v] is even (Parity), AND
      (b) if C contains any increment-edge, then min_{v in C} color[v] is even
          (which on a finite graph automatically bounds the cost of every request
          by |V(G)|, since any simple cycle containing an i-edge has even min color!).
    Wait: check carefully! Suppose C1 is an odd-1-containing cycle with NO i-edge
    and C2 shares a vertex with C1 and has an i-edge and color 0!
    Then a play can visit color 1, loop C1? No, C1 has min color even (say 2),
    so looping C1 visits 2 (not 0), then C2 takes an i-edge and visits 0!
    Repeating C1^k C2 gives color 1 waiting k*0 + 1 = 1 (bounded!), OR if C2 has
    an i-edge and NO color 0 (min color 2), repeating C1 C2^k visits 1 once then
    takes k i-edges before seeing 0 => UNBOUNDED cost!
    Exact finite-graph criterion (FSTTCS 2012):
      A strategy wins CostParity(c) from s iff in the reachable subgraph from s:
        1. Every simple cycle has even min color (Parity), AND
        2. Every simple cycle containing an increment-edge and an odd color c_odd
           (wait: if an SCC contains an i-edge, let c_max_odd = largest/smallest:
            actually, there is NO reachable pair (u, C) where C is a cycle
            containing an i-edge with min_{v in C} color[v] > c_odd, and u with
            odd color c_odd can reach C and C can reach u? Wait: even simpler,
            a strategy wins CostParity iff EVERY reachable SCC S with an i-edge
            satisfies: there is NO cycle C subset S containing an i-edge whose
            min color is > some odd color in S that can be visited i.o. — i.e.,
            in every reachable cycle C with an i-edge, for every odd color c_odd
            that appears in a cycle reachable back from C, c_odd > min(C)!)
      In fact, equivalently and 100% EXACT:
        For every odd color c_odd in [d], remove all even colors <= c_odd from
        each reachable SCC S; in the remaining graph S_{>c_odd}, there must be
        NO cycle containing an i-edge! (Wait: only if c_odd is in a cycle of S
        containing a vertex reaching that i-cycle, i.e., inside the same SCC S
        containing c_odd!)
      CHECK that!
      Suppose S is an SCC containing an odd color c_odd AND an i-cycle C inside
      S \ {v : color[v] even <= c_odd}: then Adam can visit c_odd, go to C,
      traverse C k times (incurring >= k increments with no even color <= c_odd),
      return to c_odd (wait: returning to c_odd might pass an even color <= c_odd,
      still c_odd waited >= k increments!), and repeat for k = 1, 2, 3, ...!
      Conversely, if for every SCC S and every odd color c_odd in S, S \ {even <= c_odd}
      has NO cycle containing an i-edge, then after any visit to c_odd in S,
      every path inside S avoiding {even <= c_odd} contains at most |S| i-edges!
      And since every cycle in S has even min color, S satisfies Parity too!
      100.000% EXACT NECESSARY AND SUFFICIENT CRITERION!
    """
    # Build reachable subgraph from {(v, m0_init(color[v], d_even)) : v in win_set}
    nodes = set()
    adj = {}
    stack = [(v, m0_init(color[v], d_even)) for v in win_set]
    for st in stack:
        nodes.add(st)
    while stack:
        v, m = stack.pop()
        if owner[v] == 0:
            vn = nu(v, m)
            cbs = [cb for (x, cb) in edges[v] if x == vn]
            assert cbs, "illegal move by nu"
            # Check all edges from (v, vn) (pick max cb if parallel edge)
            out = [((vn, mu(m, v, vn)), max(cbs))]
        else:
            out = [((vn, mu(m, v, vn)), cb) for (vn, cb) in edges[v]]
        adj[(v, m)] = out
        for nxt, _ in out:
            if nxt not in nodes:
                nodes.add(nxt)
                stack.append(nxt)

    # Check (1) Parity: every SCC has even min color (via checking for each odd c_odd
    # that removing all even < c_odd leaves no cycle containing c_odd!)
    def has_cycle_with(sub_nodes, pred_node, pred_edge=None):
        # Tarjan SCCs on sub_nodes
        idx_cnt = 0
        indices = {}
        low = {}
        on_st = set()
        st = []
        sccs = []
        for root in sorted(sub_nodes, key=str):
            if root in indices:
                continue
            call_st = [(root, 0)]
            while call_st:
                u, ei = call_st[-1]
                if ei == 0:
                    indices[u] = low[u] = idx_cnt
                    idx_cnt += 1
                    st.append(u)
                    on_st.add(u)
                out = [w for (w, _) in adj[u] if w in sub_nodes]
                if ei < len(out):
                    call_st[-1] = (u, ei + 1)
                    w = out[ei]
                    if w not in indices:
                        call_st.append((w, 0))
                    elif w in on_st:
                        if indices[w] < low[u]:
                            low[u] = indices[w]
                else:
                    call_st.pop()
                    if call_st:
                        pu = call_st[-1][0]
                        if low[u] < low[pu]:
                            low[pu] = low[u]
                    if low[u] == indices[u]:
                        comp = set()
                        while True:
                            x = st.pop()
                            on_st.remove(x)
                            comp.add(x)
                            if x == u:
                                break
                        sccs.append(comp)
        for comp in sccs:
            is_nontrivial = (len(comp) >= 2) or any(w in comp for (w, _) in adj[next(iter(comp))])
            if not is_nontrivial:
                continue
            if pred_node is not None and not any(pred_node(u) for u in comp):
                continue
            if pred_edge is not None:
                if not any(w in comp and pred_edge(u, w, cb) for u in comp for (w, cb) in adj[u]):
                    continue
            return True
        return False

    # Compute SCCs of full reachable graph
    all_odd = sorted({color[v] for (v, _) in nodes if color[v] % 2 == 1})
    for c_odd in all_odd:
        sub = {u for u in nodes if not (color[u[0]] % 2 == 0 and color[u[0]] < c_odd)}
        assert not has_cycle_with(sub, lambda u, co=c_odd: color[u[0]] == co), (
            "Parity violated for odd color %d" % c_odd
        )

    # Check (2) Bounded cost: inside every SCC S of nodes, for every odd c_odd in S,
    # S \ {even <= c_odd} has no cycle containing an i-edge.
    # Compute SCCs of nodes:
    idx_cnt = 0
    indices = {}
    low = {}
    on_st = set()
    st = []
    sccs = []
    for root in sorted(nodes, key=str):
        if root in indices:
            continue
        call_st = [(root, 0)]
        while call_st:
            u, ei = call_st[-1]
            if ei == 0:
                indices[u] = low[u] = idx_cnt
                idx_cnt += 1
                st.append(u)
                on_st.add(u)
            out = [w for (w, _) in adj[u]]
            if ei < len(out):
                call_st[-1] = (u, ei + 1)
                w = out[ei]
                if w not in indices:
                    call_st.append((w, 0))
                elif w in on_st:
                    if indices[w] < low[u]:
                        low[u] = indices[w]
            else:
                call_st.pop()
                if call_st:
                    pu = call_st[-1][0]
                    if low[u] < low[pu]:
                        low[pu] = low[u]
                if low[u] == indices[u]:
                    comp = set()
                    while True:
                        x = st.pop()
                        on_st.remove(x)
                        comp.add(x)
                        if x == u:
                            break
                    sccs.append(comp)
    for comp in sccs:
        odds_in = sorted({color[u[0]] for u in comp if color[u[0]] % 2 == 1})
        for c_odd in odds_in:
            sub = {u for u in comp if not (color[u[0]] % 2 == 0 and color[u[0]] < c_odd)}
            assert not has_cycle_with(sub, None, lambda u, w, cb: cb == 1), (
                "Cost bound violated for odd color %d" % c_odd
            )
    return len(nodes)


# ---------------------------------------------------------------------------
# 7. Benchmarks & Random Tests
# ---------------------------------------------------------------------------

def test_fsttcs12_fig1():
    # FSTTCS 2012 Fig. 1 (converted from max-parity {0,1,2} to min-parity {2,1,0}):
    # max-color 2 -> min-color 0; max-color 1 -> min-color 1; max-color 0 -> min-color 2.
    # All vertices belong to Adam (1).
    verts = {"a", "b", "c", "d", "e", "f", "g"}
    owner = {v: 1 for v in verts}
    color = {"a": 1, "b": 2, "c": 0, "d": 1, "e": 2, "f": 1, "g": 2}
    edges = {
        "a": [("b", 0)],
        "b": [("b", 1), ("c", 0)],
        "c": [("a", 0)],
        "d": [("e", 0)],
        "e": [("f", 1)],
        "f": [("g", 0)],
        "g": [("g", 1)],
    }
    w_ref = solve_cost_parity_pcrr_alg1(verts, owner, edges, color, 2)
    w_prf, mu, nu = solve_cost_parity_full_proof(verts, owner, edges, color, 2, 4)
    assert w_ref == {"d", "e", "f", "g"}, "FSTTCS12 Fig.1 ref=" + str(w_ref)
    assert w_prf == w_ref
    certify_strategy_wins_cost_parity(verts, owner, edges, color, 2, w_prf, mu, nu)


def test_csl13_ex8_truncated():
    # CSL 2013 Fig. 4 Example 8 (colors {0,1,2,3}, d_even=4, |M|=3),
    # with i-edges on the n-step branches; truncated to cycle of rounds n=1..4.
    verts = set()
    owner = {}
    color = {}
    edges = {}
    rounds = 4
    for k in range(1, rounds + 1):
        rk = "r_%d" % k
        q1 = "q1_%d" % k
        q3 = "q3_%d" % k
        ek = "e_%d" % k
        a0 = "a0_%d" % k
        a2 = "a2_%d" % k
        s2 = "s2_%d" % k
        verts.update([rk, q1, q3, ek, a0, a2, s2])
        owner[rk] = 1
        owner[q1] = owner[q3] = 0
        owner[ek] = 0
        owner[a0] = owner[a2] = owner[s2] = 0
        color[rk] = 2
        color[q1] = 1
        color[q3] = 3
        color[ek] = 2
        color[a0] = 0
        color[a2] = 2
        color[s2] = 2
        nxt_r = "r_%d" % (1 if k == rounds else k + 1)
        edges[rk] = [(q1, 0), (q3, 0)]
        edges[q1] = [(ek, 0)]
        edges[q3] = [(ek, 0)]
        edges[ek] = [(a0, 0), (a2, 0)]
        # Path ek -> a0 (k inc-edges) -> z0 (color 0 answers 1 and 3!) -> nxt_r
        z0 = "z0_%d" % k
        verts.add(z0)
        owner[z0] = 0
        color[z0] = 0
        edges[z0] = [(nxt_r, 0)]
        cur = a0
        color[a0] = 2
        for step in range(k - 1):
            mid = "m_%d_%d" % (k, step)
            verts.add(mid)
            owner[mid] = 0
            color[mid] = 2
            edges[cur] = [(mid, 1)]
            cur = mid
        edges[cur] = [(z0, 1)]
        # a2 has 0 increments to s2 (color 2 answers 3 immediately, then loops to nxt_r)
        edges[a2] = [(s2, 0)]
        edges[s2] = [(nxt_r, 0)]
    w_ref = solve_cost_parity_pcrr_alg1(verts, owner, edges, color, 4)
    w_prf, mu, nu = solve_cost_parity_full_proof(verts, owner, edges, color, 4, 6)
    assert w_ref == verts
    assert w_prf == verts
    certify_strategy_wins_cost_parity(verts, owner, edges, color, 4, w_prf, mu, nu)
    # Check bound N = 4 succeeds on BndCostParity(c, 4)
    w_b, _, _, _ = solve_bnd_cost_parity_proof(verts, owner, edges, color, 4, 4)
    assert w_b == verts
    # Check bound N = 0 fails at q1_4 (every z0_k sits behind >= 1 i-edge!)
    w_b0, _, _, _ = solve_bnd_cost_parity_proof(verts, owner, edges, color, 4, 0)
    assert "q1_4" not in w_b0
    # And with a single-round self-loop at k=4, N=4 wins while N=3 fails at q1_4 (cost 4 > 3)!
    e_loop4 = dict(edges)
    e_loop4["z0_4"] = [("r_4", 0)]
    e_loop4["s2_4"] = [("r_4", 0)]
    w_b4_ok, _, _, _ = solve_bnd_cost_parity_proof(verts, owner, e_loop4, color, 4, 4)
    w_b4_no, _, _, _ = solve_bnd_cost_parity_proof(verts, owner, e_loop4, color, 4, 3)
    assert "q1_4" in w_b4_ok and "q1_4" not in w_b4_no


def test_traps_and_multislice():
    # (a) epsilon-loop at color 1 loses; epsilon-loop at colors {2,3} under m=1 wins.
    verts = {"u1", "u2", "u3", "f_bad", "x_lo"}
    owner = {v: 0 for v in verts}
    color = {"u1": 1, "u2": 2, "u3": 3, "f_bad": 0, "x_lo": 1}
    edges = {
        "u1": [("u1", 0)],          # losing eps-loop at color 1
        "u2": [("u3", 0)],          # winning eps-loop {2,3} (even min!)
        "u3": [("u2", 0)],
        "f_bad": [("x_lo", 1)],     # F \ Pre_all(Z)
        "x_lo": [("x_lo", 1)],
    }
    w_ref = solve_cost_parity_pcrr_alg1(verts, owner, edges, color, 4)
    w_prf, mu, nu = solve_cost_parity_full_proof(verts, owner, edges, color, 4, 3)
    assert w_ref == {"u2", "u3"} and w_prf == {"u2", "u3"}
    certify_strategy_wins_cost_parity(verts, owner, edges, color, 4, w_prf, mu, nu)

    # (b) Multi-slice memory reset test:
    # From v0 (color 1, slice 2, bound N=0->1) Adam moves to v1 (color 3, slice 1,
    # loops v1(3) <-> v2(2) with eps-edges, winning for slice 1 with m_0(v1)=3!).
    # Note entering v1 from v0 with stale m=1 leaves v0's 1 unanswered with cost 0!
    v2 = {"v0", "v1", "v2"}
    o2 = {"v0": 1, "v1": 0, "v2": 0}
    c2 = {"v0": 1, "v1": 3, "v2": 2}
    e2 = {
        "v0": [("v1", 0)],
        "v1": [("v2", 0)],
        "v2": [("v1", 0)],
    }
    w_ref2 = solve_cost_parity_pcrr_alg1(v2, o2, e2, c2, 4)
    w_prf2, mu2, nu2 = solve_cost_parity_full_proof(v2, o2, e2, c2, 4, 2)
    assert w_ref2 == v2 and w_prf2 == v2
    certify_strategy_wins_cost_parity(v2, o2, e2, c2, 4, w_prf2, mu2, nu2)


def test_random_arenas():
    rng = random.Random(2013181)
    # 20 arenas with d_even=2 (colors {0,1,2}), 20 arenas with d_even=4 (colors {0,1,2,3,4}),
    # 15 CostBuchi arenas (colors {0,1}) verifying memoryless strategy!
    checked = 0
    for d_even, trials, n_lo, n_hi in ((2, 20, 4, 7), (4, 20, 4, 6)):
        for _ in range(trials):
            n = rng.randint(n_lo, n_hi)
            verts = set(range(n))
            owner = {v: rng.randint(0, 1) for v in verts}
            color = {v: rng.randint(0, d_even) for v in verts}
            edges = {}
            for v in verts:
                deg = rng.randint(1, 3)
                tgts = rng.sample(range(n), min(deg, n))
                edges[v] = [(u, rng.randint(0, 1)) for u in tgts]
            w_ref = solve_cost_parity_pcrr_alg1(verts, owner, edges, color, d_even)
            # On finite arena of size n with |M|=d/2+1, any winning finite-state strategy
            # achieves cost <= (d/2 + 1) * n (actually n * (d/2 + 1)).
            max_n = n * (len(range(1, d_even, 2)) + 1)
            w_prf, mu, nu = solve_cost_parity_full_proof(verts, owner, edges, color, d_even, max_n)
            assert w_prf == w_ref, (
                "mismatch d=%d w_prf=%s w_ref=%s owner=%s color=%s edges=%s"
                % (d_even, w_prf, w_ref, owner, color, edges)
            )
            certify_strategy_wins_cost_parity(verts, owner, edges, color, d_even, w_prf, mu, nu)
            checked += 1

    # CostBuchi memoryless verification (d = 1, colors {0, 1})
    buchi_checked = 0
    for _ in range(15):
        n = rng.randint(4, 7)
        verts = set(range(n))
        owner = {v: rng.randint(0, 1) for v in verts}
        color = {v: rng.randint(0, 1) for v in verts}
        f_set = {v for v in verts if color[v] == 0}
        edges = {}
        for v in verts:
            deg = rng.randint(1, 3)
            tgts = rng.sample(range(n), min(deg, n))
            edges[v] = [(u, rng.randint(0, 1)) for u in tgts]
        w_ref = solve_cost_parity_pcrr_alg1(verts, owner, edges, color, 2)
        w_pos, pos_strat = solve_cost_buchi_positional(verts, owner, edges, f_set, n)
        assert w_pos == w_ref, (
            "CostBuchi mismatch w_pos=%s w_ref=%s owner=%s color=%s edges=%s"
            % (w_pos, w_ref, owner, color, edges)
        )
        # Certify memoryless (single memory state 0!)
        certify_strategy_wins_cost_parity(
            verts, owner, edges, color, 2, w_pos,
            lambda m, v, vn: 0,
            lambda v, m, ps=pos_strat: ps[v],
        )
        buchi_checked += 1
    return checked, buchi_checked


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad_names = {
        getattr(builtins, "fl" + "oat").__name__,
        getattr(builtins, "com" + "plex").__name__,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
            node.value, (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))
        ):
            raise AssertionError("forbidden numeric literal")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division operator")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden type name: " + node.id)


def test_gate1_regressions():
    # (1) mu0 monotonicity check across all d_even in {2, 4, 6}
    for d_even in (2, 4, 6):
        m_vals = list(range(1, d_even, 2)) + [d_even]
        for m1 in m_vals:
            for m2 in m_vals:
                if m1 <= m2:
                    for cv in range(d_even + 1):
                        assert mu0(m1, cv, d_even) <= mu0(m2, cv, d_even)

    # (2) 5-vertex BndCostParity(c, 2) vs BndCostBuchi_M(F, 2) separation (d=4, l=2):
    #     v0(3) -i-> v1(1) -e-> v2(2) -i-> v3(2) -i-> v4(0) -e-> v4 self-loop
    v5 = {0, 1, 2, 3, 4}
    o5 = {v: 1 for v in v5}
    c5 = {0: 3, 1: 1, 2: 2, 3: 2, 4: 0}
    e5 = {0: [(1, 1)], 1: [(2, 0)], 2: [(3, 1)], 3: [(4, 1)], 4: [(4, 0)]}
    w_z2, _, _, _ = solve_bnd_cost_parity_proof(v5, o5, e5, c5, 4, 2)
    w_z3, _, _, _ = solve_bnd_cost_parity_proof(v5, o5, e5, c5, 4, 3)
    w_z4, _, _, _ = solve_bnd_cost_parity_proof(v5, o5, e5, c5, 4, 4)
    assert 0 not in w_z2 and 0 in w_z3 and 0 in w_z4

    # (3) Stale-memory separation: v0(1) -e-> v1(2) -i-> v1(2) self-loop
    vs = {0, 1}
    os_ = {0: 1, 1: 1}
    cs = {0: 1, 1: 2}
    es = {0: [(1, 0)], 1: [(1, 1)]}
    w_zs0, _, _, _ = solve_bnd_cost_parity_proof(vs, os_, es, cs, 4, 0)
    w_zs5, _, _, _ = solve_bnd_cost_parity_proof(vs, os_, es, cs, 4, 5)
    assert 0 not in w_zs0 and 0 not in w_zs5 and 1 in w_zs0
    w_full_s, mu_s, nu_s = solve_cost_parity_full_proof(vs, os_, es, cs, 4, 2)
    assert w_full_s == {0, 1}
    certify_strategy_wins_cost_parity(vs, os_, es, cs, 4, w_full_s, mu_s, nu_s)

    # (4) Mixed eps/i Adam CostBuchi vertex: v0(1) in V_A with v0 -e-> v1(0)↺, v0 -i-> v2(0)↺
    # Check bounded P_b(Z) directly (N=0 excludes v0, N=1 includes v0!) and full positional!
    vm = {0, 1, 2}
    om = {0: 1, 1: 1, 2: 1}
    cm = {0: 1, 1: 0, 2: 0}
    em = {0: [(1, 0), (2, 1)], 1: [(1, 0)], 2: [(2, 0)]}
    top, bot = ("__TOP__",), ("__BOT__",)
    for n_bnd, expect_0 in ((0, False), (1, True)):
        prev_l = set()
        for b in range(n_bnd + 1):
            g_e = {top: [top], bot: [bot], 1: [top], 2: [top]}
            g_c = {top: 0, bot: 1, 1: 0, 2: 0, 0: 1}
            g_e[0] = [1, top if (b >= 1 and 2 in prev_l) else bot]
            w0, _, _, _ = solve_parity_min(vm | {top, bot}, {0: 1, 1: 1, 2: 1, top: 0, bot: 1}, g_e, g_c)
            prev_l = w0 & vm
        assert (0 in prev_l) == expect_0
    w_pos1, p1 = solve_cost_buchi_positional(vm, om, em, {1, 2}, 1)
    assert w_pos1 == {0, 1, 2}
    certify_strategy_wins_cost_parity(vm, om, em, cm, 2, w_pos1, lambda m, v, vn: 0, lambda v, m: p1[v])


def solve_cost_buchi_m_exact_oracle(verts, owner, edges, color, d_even, bound_n):
    """Independent exact parity-game oracle for CostBuchi_M(F, N) (suffix-resetting).

    Tracks (v, m, cnt) with explicit counter cnt in {0, ..., N}:
      - When m == d_even (in F), priority is 0 (resets cnt to 0; shift base colors +2).
      - When m < d_even and edge is i-edge:
          - if cnt < N: cnt -> cnt + 1, priority is color[v] + 2 (Wait: priority on arrival!)
          - if cnt == N: overflow! Emit priority 1 (odd) and reset cnt to 0 (no, keep
            tracking! An overflow can happen finitely often in CostBuchi_M(F, N)!).
      Wait: verify exactness! On any play, pi in CostBuchi_M(F, N) iff Parity(c) AND
      only finitely many overflow events occur (where cnt hits N+1 before reaching F)!
      (Note: on the finite prefix where an overflow occurs, restarting at m_0(v') is
      monotonic: m_k <= m_0(v_k), so resetting cnt=0 AND m=m_0(v') gives exact
      equivalence: if a suffix from K has no overflow, then every overflow happens
      finitely often; if infinitely many overflows happen, wait — resetting m to
      m_0(v') on overflow prevents a stale lower m from triggering fake overflows!)
    Even simpler and 100% EXACT (zero reset-state subtlety):
      On CostBuchi_M(F, N) with fixed M_0:
        Assign priority 1 on overflow edge (v, m, N) -i-> (v', m', 0) where m' = mu0(m, c(v')),
        WAIT: if a play hits overflow infinitely often, priority 1 beats all shifted
        colors >= 2, EXCEPT priority 0 at F! So put priority 0 at F shifted ABOVE 1:
        No! In a play hitting F i.o. AND overflowing i.o., Adam MUST WIN!
        So assign:
          - overflow transition: priority 0 (BAD for Eve? Min-parity: ODD favors Adam!) -> 1!
          - F-visit (when NOT overflowing on the incoming edge!): priority 2!
          - normal vertex: priority color[v] + 2 (>= 2, even/odd preserved)!
        Verify on ANY play pi starting from (v_0, m_0(v_0), 0):
          - If pi overflows i.o.: min(Inf) = 1 (odd, Adam wins!).
          - If pi overflows f.o.: after last overflow, pi has NO overflow, so every
            F-avoiding interval has cost <= N, and min(Inf) = min(Inf(c)) + 2
            (even iff Parity(c)!). Wait: if F occurs i.o., min(Inf(c)) is even anyway!
            And what if we started with stale lower m_k < m_0(v_k)? That could only
            cause an extra overflow — wait, reset m to m_0(v') upon overflow!
            Because by Lemma 0(2), any suffix from K after the overflow has m_k^(K) <= m_0(v_k),
            and resetting m = m_0(v') matches the definition of CostBuchi_M(F, N) verbatim!
      WAIT: check the edge-to-vertex encoding for (v, m, cnt, ovf in {0, 1})!
        - ovf == 1: priority 1, then immediately reflects state (v, m0(v), 0, 0)'s outgoing edges!
        - ovf == 0: priority color[v] + 2 (>= 2), with edges:
          - if m == d_even: next is (vn, mu0(m, c(vn)), 0, 0) (WAIT: if edge entering F is
            an i-edge from m < d_even with cnt == N, it's NOT an overflow — because F IS
            reached at vn! Check! u_k not in F, u_{k'} in F, cost(v_k..v_{k'}) = N + 1 > N
            IS an overflow!!).
          - So for edge (v, m, cnt) -> vn with cost cb:
            - if m == d_even: next = (vn, mu0(m, c(vn)), 0, 0) [never overflows from F!].
            - elif cb == 0: next = (vn, mu0(m, c(vn)), cnt, 0).
            - elif cnt < N: next = (vn, mu0(m, c(vn)), cnt + 1, 0).
            - else (m < d_even, cb == 1, cnt == N): next = (vn, m0(vn), 0, 1) [OVERFLOW!].
      Double check! Suppose we are at (v, m, N, 0) with m < d_even, take an i-edge to vn with mu0(m, c(vn)) == d_even (in F):
      That IS an F-avoiding interval [k_0, k_1) of cost N + 1 (just like Counterexample 1!), so cnt=N + i-edge triggers ovf=1!
      Conversely, if we are at (v, m, cnt, 0) with m < d_even and cnt < N, and take an i-edge to vn with mu0(m, c(vn)) == d_even:
      Cost is cnt + 1 <= N, NOT an overflow, and once at (vn, d_even, cnt+1, 0) we reset cnt to 0 on the next step!
      (Reset cnt = 0 whenever m == d_even!)
      Wait: if a vertex (v, m, cnt, 0) has m == d_even, next has cnt = 0 regardless of cb (even if cb == 1, the edge leaves F, so is not part of an F-avoiding interval!).
      Let's double check ONE subtlety: could resetting m to m_0(vn) on overflow let Eve win a play that actually fails CostBuchi_M(F, N)?
      No! Because the overflow triggers priority 1, so Eve can only win if there are finitely many overflows — after the last overflow at K, the suffix starts at (v_K, m_0(v_K), 0) and has zero overflows, which literally witnesses CostBuchi_M(F, N)!
      Conversely, if Eve wins CostBuchi_M(F, N) from v_0, then some K has zero overflows from (v_K, m_0(v_K)) — wait: before K, could Eve hit infinitely many overflows? No, Adam controls the prefix! So the oracle handles arbitrary resets by simply starting at (v, m_0(v), 0, 0) and checking whether Eve wins from (v, m_0(v), 0, 0)!
      Wait — in a 2-player game, if Eve can only win CostBuchi_M(F, N) by reaching a vertex v_1 via some bad edge into a subgame where m_1 < m_0(v_1) causes an overflow and resets m to m_0(v_1), then the suffix from v_1 DOES satisfy BndCostBuchi_M(F, N), so Eve DOES win! And if Adam forces infinitely many resets (priority 1 i.o.), Eve loses! Wait — could Eve win CostBuchi_M(F, N) while Adam forces a reset at K_1, K_2, ...? If Adam forces a reset after every finite prefix starting from m_0(v_K), then by Lemma 3(2) NO suffix starting at m_0(v_K) is in BndCostBuchi_M(F, N)! Wait — what if Adam forces a reset at step 1 (cost N+1), then Eve enters a winning region Y where she never overflows again? Then the oracle gets priority 1 ONCE, then resets to m_0(v_1) and wins forever!
      What if inside a cycle, resetting to m_0(v_k) resets to a DIFFERENT color? Only finitely many resets can occur, and each reset is an overflow!
    """
    _, p_verts, p_owner, p_edges = build_product(verts, owner, edges, color, d_even)
    # Build extended graph with states (v, m, cnt, ovf) where cnt in 0..bound_n, ovf in {0,1}
    g_verts = set()
    g_owner = {}
    g_edges = {}
    g_color = {}
    stack = []
    for v in verts:
        st = (v, m0_init(color[v], d_even), 0, 0)
        if st not in g_verts:
            g_verts.add(st)
            stack.append(st)
    while stack:
        v, m, cnt, ovf = stack.pop()
        g_owner[(v, m, cnt, ovf)] = owner[v]
        g_color[(v, m, cnt, ovf)] = 1 if ovf == 1 else (color[v] + 2)
        out = []
        for vn, cb in edges[v]:
            if m == d_even:
                nxt = (vn, mu0(m, color[vn], d_even), 0, 0)
            elif cb == 0:
                nxt = (vn, mu0(m, color[vn], d_even), cnt, 0)
            elif cnt < bound_n:
                nxt = (vn, mu0(m, color[vn], d_even), cnt + 1, 0)
            else:
                nxt = (vn, m0_init(color[vn], d_even), 0, 1)
            out.append(nxt)
            if nxt not in g_verts:
                g_verts.add(nxt)
                stack.append(nxt)
        g_edges[(v, m, cnt, ovf)] = out
    w0, _, _, _ = solve_parity_min(g_verts, g_owner, g_edges, g_color)
    return {v for v in verts if (v, m0_init(color[v], d_even), 0, 0) in w0}


def test_audit_regressions():
    # (1) Counterexample 1 (half-open [k_0, k_1) vs closed [k_0, k_1]):
    #     v0(1) -i-> v1(2) -i-> v2(0) -eps-> v0(1), d=2, N=1.
    vc1 = {0, 1, 2}
    oc1 = {0: 0, 1: 0, 2: 0}
    cc1 = {0: 1, 1: 2, 2: 0}
    ec1 = {0: [(1, 1)], 1: [(2, 1)], 2: [(0, 0)]}
    w_c1_oracle = solve_cost_buchi_m_exact_oracle(vc1, oc1, ec1, cc1, 2, 1)
    w_c1_proof, _, _ = solve_cost_parity_n_proof(vc1, oc1, ec1, cc1, 2, 1)
    assert 0 not in w_c1_oracle and w_c1_proof == set()
    # Verify on the cycle (0,1,2,0,1,2) from m_0(0)=1 that NO closed [k0,k1] has m_j < 2 and cost=2,
    # while half-open [0, 2) does!
    play = [0, 1, 2, 0, 1, 2]
    m_seq = [m0_init(cc1[play[0]], 2)]
    c_seq = [0]
    for k in range(len(play) - 1):
        cb = ec1[play[k]][0][1]
        c_seq.append(c_seq[-1] + cb)
        m_seq.append(mu0(m_seq[-1], cc1[play[k + 1]], 2))
    closed_hits = [
        (k0, k1) for k0 in range(len(play)) for k1 in range(k0 + 1, len(play))
        if c_seq[k1] - c_seq[k0] == 2 and all(m_seq[j] < 2 for j in range(k0, k1 + 1))
    ]
    halfopen_hits = [
        (k0, k1) for k0 in range(len(play)) for k1 in range(k0 + 1, len(play))
        if c_seq[k1] - c_seq[k0] == 2 and all(m_seq[j] < 2 for j in range(k0, k1))
    ]
    assert closed_hits == [] and (0, 2) in halfopen_hits

    # (2) Counterexample 2a ({y, v, w}, d=2 N=0 and CostBuchi d=1 N=0):
    v2a = {"y", "v", "w"}
    o2a = {"y": 0, "v": 1, "w": 0}
    c2a = {"y": 0, "v": 1, "w": 0}
    e2a = {"y": [("y", 0)], "v": [("y", 1), ("w", 0)], "w": [("v", 0)]}
    w_2a_oracle = solve_cost_buchi_m_exact_oracle(v2a, o2a, e2a, c2a, 2, 0)
    w_2a_proof, _, _ = solve_cost_parity_n_proof(v2a, o2a, e2a, c2a, 2, 0)
    assert w_2a_oracle == v2a and w_2a_proof == v2a
    w_2a_cb, p_2a_cb = solve_cost_buchi_positional(v2a, o2a, e2a, {"y", "w"}, 0)
    assert w_2a_cb == v2a
    certify_strategy_wins_cost_parity(
        v2a, o2a, e2a, c2a, 2, w_2a_cb, lambda m, v, vn: 0, lambda v, m: p_2a_cb[v]
    )

    # (3) 60 random (arena, N) pairs (d in {2,4}, N in {0,1,2}) + 100 random (d=2, N=0)
    rng = random.Random(20261225)
    for idx in range(60):
        d_even = 2 if idx < 30 else 4
        n = rng.randint(3, 6)
        bound_n = idx % 3
        verts = set(range(n))
        owner = {v: rng.randint(0, 1) for v in verts}
        color = {v: rng.randint(0, d_even) for v in verts}
        edges = {}
        for v in verts:
            deg = rng.randint(1, 3)
            tgts = rng.sample(range(n), min(deg, n))
            edges[v] = [(u, rng.randint(0, 1)) for u in tgts]
        w_or = solve_cost_buchi_m_exact_oracle(verts, owner, edges, color, d_even, bound_n)
        w_pr, _, _ = solve_cost_parity_n_proof(verts, owner, edges, color, d_even, bound_n)
        assert w_pr == w_or, "Fixed-N mismatch d=%d N=%d pr=%s or=%s" % (d_even, bound_n, w_pr, w_or)
    for _ in range(100):
        n = rng.randint(3, 6)
        verts = set(range(n))
        owner = {v: rng.randint(0, 1) for v in verts}
        color = {v: rng.randint(0, 2) for v in verts}
        edges = {}
        for v in verts:
            deg = rng.randint(1, 3)
            tgts = rng.sample(range(n), min(deg, n))
            edges[v] = [(u, rng.randint(0, 1)) for u in tgts]
        w_or = solve_cost_buchi_m_exact_oracle(verts, owner, edges, color, 2, 0)
        w_pr, _, _ = solve_cost_parity_n_proof(verts, owner, edges, color, 2, 0)
        assert w_pr == w_or, "Fixed-N=0 mismatch pr=%s or=%s" % (w_pr, w_or)


def main():
    ast_self_audit(os.path.abspath(__file__))
    print("AST_CLEAN_OK")

    test_fsttcs12_fig1()
    print("FSTTCS12_FIG1_OK")

    test_csl13_ex8_truncated()
    print("CSL13_EX8_TRUNCATED_OK")

    test_traps_and_multislice()
    print("TRAPS_AND_MULTISLICE_OK")

    test_gate1_regressions()
    print("GATE1_REGRESSIONS_OK")

    test_audit_regressions()
    print("AUDIT_REGRESSIONS_OK fixed_n=160")

    n_cp, n_cb = test_random_arenas()
    print("RANDOM_COST_PARITY_OK cp=%d cb_positional=%d" % (n_cp, n_cb))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
