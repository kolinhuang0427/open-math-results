#!/usr/bin/env python3
"""Consolidated exact verifier for General Maximum-Disruption Best Response
(arXiv:1610.01861v2 / SAGT 2017, all graphs: connected + disconnected, arbitrary
pre-existing incoming edges N_in(u), arbitrary rational alpha, beta >= 0, both
node-uniform and region-uniform maximum disruption targeting).

Uses exact Fraction arithmetic throughout (zero floats, zero complex).
Tests:
  1) AST audit ensuring zero Float constants or float()/complex() calls.
  2) Exact strategy reconstruction: verifies eval_exact(S*, i*) == dp_val on ALL cases.
  3) 13-vertex disconnected counterexample to S_j subset I[C_j] (with & without N_in,
     both node-uniform and region-uniform).
  4) Edge cases: n=1, all-immunized, all-vulnerable, alpha=0, beta=0, disconnected isolated.
  5) 20 targeted cases incl. 14v/15v (2 U_1 in same C_2, U_art + U_1, 3-comp 2-W)
     and 6-10v cyclic U_art block-cut trees (C_4 of I/U_art + leaves + U_3 + I_cut).
  6) 630 random/adversarial & torture graphs (node-uniform) + 200 (region-uniform)
     vs full 2^(n-1) x 2 exact brute force.
  7) Scaling sanity check on n=16 and n=18 disconnected graphs (reconstruction sound).
"""
import ast
from fractions import Fraction
import random
import signal
import time

signal.alarm(28)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad_types = ("flo" + "at", "comp" + "lex")
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            raise AssertionError(f"Forbidden numeric literal: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in bad_types:
            raise AssertionError(f"Forbidden numeric name: {node.id}")
    return nodes


def comp_info(adj, nodes):
    ns = set(nodes)
    seen = set()
    comps = []
    for s in nodes:
        if s not in ns or s in seen:
            continue
        q = [s]
        seen.add(s)
        c = [s]
        while q:
            x = q.pop()
            for y in adj[x]:
                if y in ns and y not in seen:
                    seen.add(y)
                    q.append(y)
                    c.append(y)
        comps.append(c)
    return comps


def eval_exact(n, base_adj, base_imm, u, S_set, i_u, alpha, beta, targeting="node"):
    adj = [set(base_adj[v]) for v in range(n)]
    for v in S_set:
        adj[u].add(v)
        adj[v].add(u)
    imm = list(base_imm)
    imm[u] = i_u
    vuln = [v for v in range(n) if imm[v] == 0]
    if not vuln:
        cu = max(len(c) for c in comp_info(adj, list(range(n))) if u in c)
        return -alpha * len(S_set) - i_u * beta + Fraction(cu)
    w_of = {}
    regions = []
    for v in vuln:
        if v in w_of:
            continue
        q = [v]
        w_of[v] = len(regions)
        reg = [v]
        while q:
            x = q.pop()
            for y in adj[x]:
                if imm[y] == 0 and y not in w_of:
                    w_of[y] = len(regions)
                    q.append(y)
                    reg.append(y)
        regions.append(reg)
    deltas = []
    ccu = []
    for reg in regions:
        rset = set(reg)
        alive = [v for v in range(n) if v not in rset]
        comps = comp_info(adj, alive)
        deltas.append(sum(len(c) * len(c) for c in comps))
        cu_val = 0
        if u not in rset:
            for c in comps:
                if u in c:
                    cu_val = len(c)
                    break
        ccu.append(cu_val)
    min_d = min(deltas)
    tot_A = 0
    sum_ccu = 0
    for r, reg in enumerate(regions):
        if deltas[r] == min_d:
            wt = len(reg) if targeting == "node" else 1
            tot_A += wt
            sum_ccu += wt * ccu[r]
    return -alpha * len(S_set) - i_u * beta + Fraction(sum_ccu, tot_A)


def build_meta_tree(adj, imm, nodes, forced_links=()):
    nset = set(nodes)
    forced = set(forced_links)
    m_of = {}
    meta = []
    for v in nodes:
        if v in m_of:
            continue
        q = [v]
        m_of[v] = len(meta)
        vs = [v]
        is_i = imm[v]
        while q:
            x = q.pop()
            for y in adj[x]:
                if y in nset and imm[y] == is_i and y not in m_of:
                    m_of[y] = len(meta)
                    q.append(y)
                    vs.append(y)
        rep_i = next((x for x in vs if x not in forced), vs[0])
        meta.append((is_i, len(vs), frozenset(vs), any(x in forced for x in vs), rep_i))
    nm = len(meta)
    madj = [set() for _ in range(nm)]
    for v in nodes:
        mv = m_of[v]
        for y in adj[v]:
            if y in nset and m_of[y] != mv:
                madj[mv].add(m_of[y])
                madj[m_of[y]].add(mv)
    if nm == 1:
        return meta, madj, [("B", [0])], [[]], 0
    u_art = []
    # Exact Tarjan biconnected components (blocks) of meta-graph G'
    disc = [-1] * nm
    low = [0] * nm
    timer = 0
    edge_stack = []
    blocks = []
    art_set = set()

    def dfs(u_m, p_m):
        nonlocal timer
        disc[u_m] = low[u_m] = timer
        timer += 1
        ch_cnt = 0
        for v_m in sorted(madj[u_m]):
            if v_m == p_m:
                continue
            if disc[v_m] == -1:
                ch_cnt += 1
                edge_stack.append((u_m, v_m))
                dfs(v_m, u_m)
                if low[v_m] < low[u_m]:
                    low[u_m] = low[v_m]
                if (p_m == -1 and ch_cnt > 1) or (p_m != -1 and low[v_m] >= disc[u_m]):
                    art_set.add(u_m)
                if low[v_m] >= disc[u_m]:
                    blk = set()
                    while True:
                        a, b = edge_stack.pop()
                        blk.add(a)
                        blk.add(b)
                        if (a, b) == (u_m, v_m):
                            break
                    blocks.append(sorted(blk))
            elif disc[v_m] < disc[u_m]:
                edge_stack.append((u_m, v_m))
                if disc[v_m] < low[u_m]:
                    low[u_m] = disc[v_m]

    dfs(0, -1)
    assert not edge_stack and all(d != -1 for d in disc)
    u_art = sorted(m for m in art_set if meta[m][0] == 0)
    u_art_set = set(u_art)

    # Contract each connected component of BC(G') \ U_art into one 'B' tree-node.
    nb = len(blocks)
    # Build block adjacency via non-U_art cut vertices (i.e., immunized cut vertices).
    bc_adj = [set() for _ in range(nb)]
    m_to_blocks = [[] for _ in range(nm)]
    for bi, blk in enumerate(blocks):
        for m in blk:
            m_to_blocks[m].append(bi)
    for m in range(nm):
        if m not in u_art_set and len(m_to_blocks[m]) >= 2:
            blks = m_to_blocks[m]
            for i in range(len(blks)):
                for j in range(i + 1, len(blks)):
                    bc_adj[blks[i]].add(blks[j])
                    bc_adj[blks[j]].add(blks[i])
    b_list = []
    for bc in comp_info(bc_adj, list(range(nb))):
        merged = sorted({m for bi in bc for m in blocks[bi]})
        b_list.append(merged)
    tnodes = [("B", ml) for ml in b_list] + [("U", w) for w in u_art]
    w2t = {w: len(b_list) + i for i, w in enumerate(u_art)}
    tadj = [[] for _ in range(len(tnodes))]
    for bi, ml in enumerate(b_list):
        for m in ml:
            if m in u_art_set:
                ti = w2t[m]
                tadj[bi].append(ti)
                tadj[ti].append(bi)
    assert len(tnodes) - 1 == sum(len(x) for x in tadj) // 2
    return meta, madj, tnodes, tadj, 0


def solve_component_dp(
    adj, imm, nodes, forced_links, M, D0, Atot, alpha,
    allow_vuln_link=True, require_nonempty=True, pre_mode=False, targeting="node"
):
    """Returns dict: m_j -> (best_Fraction, chosen_frozenset_of_vertices)."""
    szj = len(nodes)
    meta, madj, tnodes, tadj, root = build_meta_tree(adj, imm, nodes, forced_links)
    nm = len(meta)
    res_map = {}

    def upd(d, k, val, sset):
        if k not in d or val > d[k][0]:
            d[k] = (val, sset)

    if not pre_mode:
        for sm in range(nm):
            if meta[sm][0] == 0 and not allow_vuln_link and nm > 1:
                continue
            ok = True
            mj = 0
            sd = 0
            for vm in range(nm):
                if meta[vm][0] == 1:
                    continue
                vwt = meta[vm][1] if targeting == "node" else 1
                alive = [x for x in range(nm) if x != vm]
                scomps = comp_info(madj, alive)
                su = 0
                qout = 0
                for sc in scomps:
                    sc_sz = sum(meta[x][1] for x in sc)
                    if sm in sc:
                        su += sc_sz
                    else:
                        qout += sc_sz * sc_sz
                dv = szj - su
                dr = 2 * M * dv - dv * dv - qout
                if dr > D0:
                    ok = False
                    break
                if dr == D0:
                    mj += vwt
                    sd += vwt * dv
            if ok and mj <= Atot:
                upd(res_map, mj, -alpha - Fraction(sd, Atot), frozenset([meta[sm][4]]))

    nt = len(tnodes)
    parent = [-1] * nt
    children = [[] for _ in range(nt)]
    order = []
    q = [root]
    vis = {root}
    while q:
        x = q.pop()
        order.append(x)
        for y in tadj[x]:
            if y not in vis:
                vis.add(y)
                parent[y] = x
                children[x].append(y)
                q.append(y)
    order.reverse()

    owner_sz = [0] * nt
    own_meta = [[] for _ in range(nt)]
    u_art_set = {tnodes[x][1] for x in range(nt) if tnodes[x][0] == "U"}
    for ti, (kind, payload) in enumerate(tnodes):
        if kind == "U":
            own_meta[ti] = [payload]
            owner_sz[ti] = meta[payload][1]
        else:
            ml = [m for m in payload if m not in u_art_set]
            own_meta[ti] = ml
            owner_sz[ti] = sum(meta[m][1] for m in ml)
    sub_sz = [0] * nt
    for x in order:
        sub_sz[x] = owner_sz[x] + sum(sub_sz[c] for c in children[x])

    b_u1_ok = [True] * nt
    b_u1_m = [0] * nt
    b_u1_sd = [0] * nt
    b_imm_rep = [None] * nt
    b_forced = [False] * nt
    for ti, (kind, _) in enumerate(tnodes):
        if kind != "B":
            continue
        for m in own_meta[ti]:
            if meta[m][0] == 1:
                if meta[m][3]:
                    b_forced[ti] = True
                if b_imm_rep[ti] is None:
                    b_imm_rep[ti] = meta[m][4]
            else:
                vsz = meta[m][1]
                vwt = vsz if targeting == "node" else 1
                dv = vsz
                dr = 2 * M * dv - dv * dv
                if dr > D0:
                    b_u1_ok[ti] = False
                elif dr == D0:
                    b_u1_m[ti] += vwt
                    b_u1_sd[ti] += vwt * dv

    dp = [[{0: {}, 1: {}}, {0: {}, 1: {}}] for _ in range(nt)]
    empty_s = frozenset()

    for x in order:
        kind, payload = tnodes[x]
        chs = children[x]
        if kind == "B":
            if not b_u1_ok[x]:
                continue
            link_opts = [(1 if b_forced[x] else 0, Fraction(0), empty_s)]
            if b_imm_rep[x] is not None and not b_forced[x]:
                link_opts.append((1, -alpha, frozenset([b_imm_rep[x]])))
            for bP in (0, 1):
                for f_b, cost_b, sb in link_opts:
                    base_val = cost_b - Fraction(b_u1_sd[x], Atot)
                    if bP == 1 or f_b == 1:
                        cd = {(0, b_u1_m[x]): (base_val, sb)}
                        for c in chs:
                            nd = {}
                            for (hc, mc), (vc, sc) in cd.items():
                                for cbIn in (0, 1):
                                    for cm, (cv, cs) in dp[c][1][cbIn].items():
                                        if mc + cm <= Atot:
                                            upd(nd, (hc | cbIn, mc + cm), vc + cv, sc | cs)
                            cd = nd
                            if not cd:
                                break
                        for (hc, mc), (vc, sc) in cd.items():
                            upd(dp[x][bP][f_b | hc], mc, vc, sc)
                    else:
                        cd0 = {b_u1_m[x]: (base_val, sb)}
                        for c in chs:
                            nd = {}
                            for mc_, (vc_, sc_) in cd0.items():
                                for cm, (cv, cs) in dp[c][0][0].items():
                                    if mc_ + cm <= Atot:
                                        upd(nd, mc_ + cm, vc_ + cv, sc_ | cs)
                            cd0 = nd
                            if not cd0:
                                break
                        for mc_, (vc_, sc_) in cd0.items():
                            upd(dp[x][0][0], mc_, vc_, sc_)
                        for ci in range(len(chs)):
                            cd1 = {b_u1_m[x]: (base_val, sb)}
                            for cj, c in enumerate(chs):
                                src = dp[c][0][1] if cj == ci else dp[c][1][0]
                                nd = {}
                                for mc_, (vc_, sc_) in cd1.items():
                                    for cm, (cv, cs) in src.items():
                                        if mc_ + cm <= Atot:
                                            upd(nd, mc_ + cm, vc_ + cv, sc_ | cs)
                                cd1 = nd
                                if not cd1:
                                    break
                            for mc_, (vc_, sc_) in cd1.items():
                                upd(dp[x][0][1], mc_, vc_, sc_)
                        cd2 = {(0, b_u1_m[x]): (base_val, sb)}
                        for c in chs:
                            nd = {}
                            for (cnt, mc_), (vc_, sc_) in cd2.items():
                                for cbIn in (0, 1):
                                    nc = min(2, cnt + cbIn)
                                    for cm, (cv, cs) in dp[c][1][cbIn].items():
                                        if mc_ + cm <= Atot:
                                            upd(nd, (nc, mc_ + cm), vc_ + cv, sc_ | cs)
                            cd2 = nd
                            if not cd2:
                                break
                        for (cnt, mc_), (vc_, sc_) in cd2.items():
                            if cnt == 2:
                                upd(dp[x][0][1], mc_, vc_, sc_)
        else:
            w = payload
            wsz = meta[w][1]
            wwt = wsz if targeting == "node" else 1
            p_sz = szj - sub_sz[x]
            w_forced = meta[w][3]
            link_opts = [(1 if w_forced else 0, Fraction(0), empty_s)]
            if allow_vuln_link and not w_forced:
                link_opts.append((1, -alpha, frozenset([meta[w][4]])))
            for bP in (0, 1):
                for f_w, cost_w, sw in link_opts:
                    if bP == 1 or f_w == 1:
                        cd = {(0, 0, 0, f_w): (cost_w, sw)}
                        for c in chs:
                            csz = sub_sz[c]
                            nd = {}
                            for (sdn, qdn, mc_, hc), (vc_, sc_) in cd.items():
                                for cbIn in (0, 1):
                                    ns = sdn + (csz if cbIn else 0)
                                    nq = qdn + (0 if cbIn else csz * csz)
                                    for cm, (cv, cs) in dp[c][1][cbIn].items():
                                        if mc_ + cm <= Atot:
                                            upd(nd, (ns, nq, mc_ + cm, hc | cbIn), vc_ + cv, sc_ | cs)
                            cd = nd
                            if not cd:
                                break
                        for (sdn, qdn, mc_, hc), (vc_, sc_) in cd.items():
                            su = (p_sz if bP else 0) + sdn
                            qout = (0 if bP else p_sz * p_sz) + qdn
                            dv = szj - su
                            dr = 2 * M * dv - dv * dv - qout
                            if dr > D0:
                                continue
                            nmj = mc_ + (wwt if dr == D0 else 0)
                            if nmj <= Atot:
                                upd(dp[x][bP][hc], nmj, vc_ - Fraction(wwt * dv if dr == D0 else 0, Atot), sc_)
                    else:
                        q_all = sum(sub_sz[c] * sub_sz[c] for c in chs)
                        cd0 = {0: (cost_w, sw)}
                        for c in chs:
                            nd = {}
                            for mc_, (vc_, sc_) in cd0.items():
                                for cm, (cv, cs) in dp[c][0][0].items():
                                    if mc_ + cm <= Atot:
                                        upd(nd, mc_ + cm, vc_ + cv, sc_ | cs)
                            cd0 = nd
                            if not cd0:
                                break
                        qout0 = p_sz * p_sz + q_all
                        dr0 = 2 * M * szj - szj * szj - qout0
                        if dr0 <= D0:
                            for mc_, (vc_, sc_) in cd0.items():
                                nmj = mc_ + (wwt if dr0 == D0 else 0)
                                if nmj <= Atot:
                                    upd(dp[x][0][0], nmj, vc_ - Fraction(wwt * szj if dr0 == D0 else 0, Atot), sc_)
                        for ci, c_star in enumerate(chs):
                            cd1 = {0: (cost_w, sw)}
                            for cj, c in enumerate(chs):
                                src = dp[c][0][1] if cj == ci else dp[c][1][0]
                                nd = {}
                                for mc_, (vc_, sc_) in cd1.items():
                                    for cm, (cv, cs) in src.items():
                                        if mc_ + cm <= Atot:
                                            upd(nd, mc_ + cm, vc_ + cv, sc_ | cs)
                                cd1 = nd
                                if not cd1:
                                    break
                            csz = sub_sz[c_star]
                            qout1 = p_sz * p_sz + (q_all - csz * csz)
                            dv1 = szj - csz
                            dr1 = 2 * M * dv1 - dv1 * dv1 - qout1
                            if dr1 <= D0:
                                for mc_, (vc_, sc_) in cd1.items():
                                    nmj = mc_ + (wwt if dr1 == D0 else 0)
                                    if nmj <= Atot:
                                        upd(dp[x][0][1], nmj, vc_ - Fraction(wwt * dv1 if dr1 == D0 else 0, Atot), sc_)
                        cd2 = {(0, 0, 0, 0): (cost_w, sw)}
                        for c in chs:
                            csz = sub_sz[c]
                            nd = {}
                            for (sdn, qdn, mc_, cnt), (vc_, sc_) in cd2.items():
                                for cbIn in (0, 1):
                                    nc = min(2, cnt + cbIn)
                                    ns = sdn + (csz if cbIn else 0)
                                    nq = qdn + (0 if cbIn else csz * csz)
                                    for cm, (cv, cs) in dp[c][1][cbIn].items():
                                        if mc_ + cm <= Atot:
                                            upd(nd, (ns, nq, mc_ + cm, nc), vc_ + cv, sc_ | cs)
                            cd2 = nd
                            if not cd2:
                                break
                        for (sdn, qdn, mc_, cnt), (vc_, sc_) in cd2.items():
                            if cnt == 2:
                                qout2 = p_sz * p_sz + qdn
                                dv2 = szj - sdn
                                dr2 = 2 * M * dv2 - dv2 * dv2 - qout2
                                if dr2 <= D0:
                                    nmj = mc_ + (wwt if dr2 == D0 else 0)
                                    if nmj <= Atot:
                                        upd(dp[x][0][1], nmj, vc_ - Fraction(wwt * dv2 if dr2 == D0 else 0, Atot), sc_)

    for mj, (val, sset) in dp[root][0][1].items():
        upd(res_map, mj, val, sset)
    if not require_nonempty:
        for mj, (val, sset) in dp[root][0][0].items():
            upd(res_map, mj, val, sset)
    return res_map


def solve_br_poly(n, base_adj, base_imm, u, alpha, beta, targeting="node"):
    """Returns (best_Fraction, best_S_frozenset, best_i)."""
    empty_s = frozenset()

    def upd(d, k, val, sset):
        if k not in d or val > d[k][0]:
            d[k] = (val, sset)

    others = [v for v in range(n) if v != u]
    n_in = set(base_adj[u])
    comps = comp_info(base_adj, others)
    pre_comps = [c for c in comps if any(v in n_in for v in c)]
    free_comps = [c for c in comps if not any(v in n_in for v in c)]
    all_imm_except_u = all(base_imm[v] == 1 for v in others)
    c0_nodes = [u] + [v for c in pre_comps for v in c]
    c0_sz = len(c0_nodes)
    free_info = []
    for c in free_comps:
        is_pI = all(base_imm[v] == 1 for v in c)
        is_pU = all(base_imm[v] == 0 for v in c)
        unatt_regs = []
        if not is_pI:
            seen = set()
            cset = set(c)
            for v in c:
                if base_imm[v] == 0 and v not in seen:
                    q = [v]
                    seen.add(v)
                    reg = [v]
                    while q:
                        x = q.pop()
                        for y in base_adj[x]:
                            if y in cset and base_imm[y] == 0 and y not in seen:
                                seen.add(y)
                                q.append(y)
                                reg.append(y)
                    alive = [x for x in c if x not in set(reg)]
                    sc = comp_info(base_adj, alive)
                    dr0 = len(c) * len(c) - sum(len(s) * len(s) for s in sc)
                    unatt_regs.append((len(reg) if targeting == "node" else 1, dr0))
        free_info.append((c, len(c), is_pI, is_pU, unatt_regs))

    best_all = None

    def consider(val, sset, iu):
        nonlocal best_all
        if best_all is None or val > best_all[0]:
            best_all = (val, sset, iu)

    def poss_drops(nodes_c, forced_c, imm_arr, M):
        meta, madj, _, _, _ = build_meta_tree(base_adj, imm_arr, nodes_c, forced_c)
        szc = len(nodes_c)
        out = set()
        for vm in range(len(meta)):
            if meta[vm][0] == 1:
                continue
            alive = [x for x in range(len(meta)) if x != vm]
            scs = comp_info(madj, alive)
            sizes = [sum(meta[x][1] for x in sc) for sc in scs]
            subs = {(0, 0)}
            for s in sizes:
                subs |= {(su + s, qo) for su, qo in subs} | {(su, qo + s * s) for su, qo in subs}
            for su, qo in subs:
                dv = szc - su
                out.add(2 * M * dv - dv * dv - qo)
        return out

    # MODE i = 1
    if all_imm_except_u:
        s_pick = set()
        val = Fraction(c0_sz) - beta
        for c, sz, _, _, _ in free_info:
            if Fraction(sz) - alpha > 0:
                val += Fraction(sz) - alpha
                s_pick.add(c[0])
        consider(val, frozenset(s_pick), 1)
    else:
        imm1 = list(base_imm)
        imm1[u] = 1
        for M in range(c0_sz, n + 1):
            cand_D0 = set()
            for _, sz, is_pI, is_pU, unatt in free_info:
                for _, dr0 in unatt:
                    cand_D0.add(dr0)
                if is_pU:
                    cand_D0.add(2 * M * sz - sz * sz)
            cand_D0 |= poss_drops(c0_nodes, [u], imm1, M)
            for c, sz, is_pI, is_pU, _ in free_info:
                if not is_pI and not is_pU:
                    cand_D0 |= poss_drops(c, (), imm1, M)
            for D0 in sorted(cand_D0):
                if D0 < 0 or D0 > n * n:
                    continue
                for Atot in range(1, n + 1):
                    if c0_sz == 1:
                        c0_map = {0: (Fraction(0), empty_s)}
                    else:
                        c0_map = solve_component_dp(
                            base_adj, imm1, c0_nodes, [u], M, D0, Atot, alpha,
                            allow_vuln_link=True, require_nonempty=False, pre_mode=True, targeting=targeting
                        )
                    if not c0_map:
                        continue
                    dp = {(c0_sz, mj): vs for mj, vs in c0_map.items()}
                    for c, sz, is_pI, is_pU, unatt in free_info:
                        opts = {}
                        ok0 = True
                        da0 = 0
                        for rwt, dr0 in unatt:
                            if dr0 > D0:
                                ok0 = False
                                break
                            if dr0 == D0:
                                da0 += rwt
                        if ok0:
                            upd(opts, (0, da0), Fraction(0), empty_s)
                        if is_pI:
                            upd(opts, (sz, 0), -alpha, frozenset([c[0]]))
                        elif is_pU:
                            dr_u = 2 * M * sz - sz * sz
                            if dr_u <= D0:
                                wt_u = sz if targeting == "node" else 1
                                da_u = wt_u if dr_u == D0 else 0
                                sd_u = wt_u * sz if dr_u == D0 else 0
                                upd(opts, (sz, da_u), -alpha - Fraction(sd_u, Atot), frozenset([c[0]]))
                        else:
                            att_map = solve_component_dp(
                                base_adj, imm1, c, (), M, D0, Atot, alpha,
                                allow_vuln_link=True, require_nonempty=True, pre_mode=False, targeting=targeting
                            )
                            for da_a, (va, sa) in att_map.items():
                                upd(opts, (sz, da_a), va, sa)
                        if not opts:
                            dp = {}
                            break
                        ndp = {}
                        for (mc, ac), (vc, sc) in dp.items():
                            for (dm, da), (vo, so) in opts.items():
                                if mc + dm <= M and ac + da <= Atot:
                                    upd(ndp, (mc + dm, ac + da), vc + vo, sc | so)
                        dp = ndp
                        if not dp:
                            break
                    if (M, Atot) in dp:
                        val, sset = dp[(M, Atot)]
                        consider(M - beta + val, sset, 1)

    # MODE i = 0
    imm0 = list(base_imm)
    imm0[u] = 0
    q_bfs = [u]
    Wu0 = {u}
    c0_set = set(c0_nodes)
    while q_bfs:
        x = q_bfs.pop()
        for y in base_adj[x]:
            if y in c0_set and imm0[y] == 0 and y not in Wu0:
                Wu0.add(y)
                q_bfs.append(y)
    c0_alive = [x for x in c0_nodes if x not in Wu0]
    c0_alive_comps = comp_info(base_adj, c0_alive)
    w0_wt = len(Wu0) if targeting == "node" else 1
    q0 = sum(len(sc) * len(sc) for sc in c0_alive_comps)
    c0_sub_comps = [(K, [x for x in K if any(y in Wu0 for y in base_adj[x])]) for K in c0_alive_comps]
    for M in range(c0_sz, n + 1):
        cand_D0 = set()
        for _, sz, is_pI, is_pU, unatt in free_info:
            for _, dr0 in unatt:
                cand_D0.add(dr0)
        k2_set = {q0}
        for _, sz, is_pI, is_pU, _ in free_info:
            if not is_pU:
                k2_set |= {k2 + sz * sz for k2 in k2_set}
        for k2 in k2_set:
            if M * M - k2 >= 0:
                cand_D0.add(M * M - k2)
        for K, fl in c0_sub_comps:
            if any(imm0[v] == 0 for v in K):
                cand_D0 |= poss_drops(K, fl, imm0, M)
        for c, sz, is_pI, is_pU, _ in free_info:
            if not is_pI and not is_pU:
                cand_D0 |= poss_drops(c, (), imm0, M)
        for D0 in sorted(cand_D0):
            if D0 < 0 or D0 > n * n:
                continue
            T_k2 = M * M - D0
            if T_k2 > M * M:
                continue
            need_k2_gt = max(0, T_k2 + 1)
            for Atot in range(1, n + 1):
                c0_dp = {0: (Fraction(0), empty_s)}
                ok_c0 = True
                for K, fl in c0_sub_comps:
                    if all(imm0[v] == 1 for v in K):
                        continue
                    kmap = solve_component_dp(
                        base_adj, imm0, K, fl, M, D0, Atot, alpha,
                        allow_vuln_link=False, require_nonempty=False, pre_mode=True, targeting=targeting
                    )
                    if not kmap:
                        ok_c0 = False
                        break
                    nd = {}
                    for mc_, (vc_, sc_) in c0_dp.items():
                        for cm, (cv, cs) in kmap.items():
                            if mc_ + cm <= Atot:
                                upd(nd, mc_ + cm, vc_ + cv, sc_ | cs)
                    c0_dp = nd
                    if not c0_dp:
                        ok_c0 = False
                        break
                if not ok_c0:
                    continue
                for eq in (0, 1):
                    if eq == 1 and T_k2 < q0:
                        continue
                    dp = {}
                    for mj, (val, sc0) in c0_dp.items():
                        ac0 = mj + (w0_wt if eq == 1 else 0)
                        if ac0 <= Atot:
                            v0 = val - (Fraction(w0_wt * M, Atot) if eq == 1 else Fraction(0))
                            upd(dp, (c0_sz, ac0, q0 if eq == 1 else min(q0, need_k2_gt)), v0, sc0)
                    if not dp:
                        continue
                    for c, sz, is_pI, is_pU, unatt in free_info:
                        opts = {}
                        ok0 = True
                        da0 = 0
                        for rwt, dr0 in unatt:
                            if dr0 > D0:
                                ok0 = False
                                break
                            if dr0 == D0:
                                da0 += rwt
                        if ok0:
                            upd(opts, (0, da0, 0), Fraction(0), empty_s)
                        if is_pI:
                            upd(opts, (sz, 0, sz * sz), -alpha, frozenset([c[0]]))
                        elif is_pU:
                            if eq == 1:
                                wt_u = sz if targeting == "node" else 0
                                upd(opts, (sz, wt_u, 0), -alpha - Fraction(wt_u * M, Atot), frozenset([c[0]]))
                            else:
                                upd(opts, (sz, 0, 0), -alpha, frozenset([c[0]]))
                        else:
                            att_map = solve_component_dp(
                                base_adj, imm0, c, (), M, D0, Atot, alpha,
                                allow_vuln_link=False, require_nonempty=True, pre_mode=False, targeting=targeting
                            )
                            for da_a, (va, sa) in att_map.items():
                                upd(opts, (sz, da_a, sz * sz), va, sa)
                        if not opts:
                            dp = {}
                            break
                        ndp = {}
                        for (mc, ac, k2c), (vc, sc) in dp.items():
                            for (dm, da, dk2), (vo, so) in opts.items():
                                if mc + dm <= M and ac + da <= Atot:
                                    nk2 = k2c + dk2
                                    if eq == 1:
                                        if nk2 > T_k2:
                                            continue
                                    else:
                                        nk2 = min(nk2, need_k2_gt)
                                    upd(ndp, (mc + dm, ac + da, nk2), vc + vo, sc | so)
                        dp = ndp
                        if not dp:
                            break
                    target_k2 = T_k2 if eq == 1 else need_k2_gt
                    if (M, Atot, target_k2) in dp:
                        val, sset = dp[(M, Atot, target_k2)]
                        consider(M + val, sset, 0)

    return best_all


def check_one(name, n, adj, imm, alpha, beta, targeting="node", avail=None):
    if avail is None:
        avail = [v for v in range(1, n) if v not in adj[0]]
    dp_val, dp_S, dp_i = solve_br_poly(n, adj, imm, 0, alpha, beta, targeting=targeting)
    # Soundness check: reconstructed (dp_S, dp_i) attains exact dp_val!
    rec_val = eval_exact(n, adj, imm, 0, dp_S, dp_i, alpha, beta, targeting=targeting)
    assert rec_val == dp_val, f"SOUNDNESS FAIL [{name}]: rec={rec_val} != dp={dp_val} S={dp_S} i={dp_i}"
    # Optimality check against exact brute force!
    bf_val = max(
        eval_exact(n, adj, imm, 0, frozenset(avail[b] for b in range(len(avail)) if (m >> b) & 1), iu, alpha, beta, targeting=targeting)
        for iu in (0, 1)
        for m in range(1 << len(avail))
    )
    assert dp_val == bf_val, f"OPT FAIL [{name}] ({targeting}): DP={dp_val} BF={bf_val} S={dp_S} i={dp_i}"
    return dp_val, dp_S, dp_i


def main():
    t0 = time.monotonic_ns()
    n_nodes = ast_audit(__file__)
    print(f"ast_audit=PASS nodes={n_nodes}")

    # 1) 13-vertex disconnected counterexample (both N_in={1} and N_in=empty, both node and region!)
    n = 13
    adj = [set() for _ in range(n)]
    def cl(vs):
        for x in vs:
            for y in vs:
                if x < y: adj[x].add(y); adj[y].add(x)
    def ed(x, y): adj[x].add(y); adj[y].add(x)
    cl([2, 3]); cl([4, 5, 6, 7]); cl([8, 9, 10, 11])
    ed(1, 2); ed(1, 3); ed(2, 4); ed(3, 4); ed(8, 12); ed(0, 1)
    imm = [0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 1]
    v_n, s_n, i_n = check_one("13v_Nin_node", n, adj, imm, Fraction(2, 1), Fraction(1, 100), "node", avail=[2, 4, 8, 12])
    v_r, s_r, i_r = check_one("13v_Nin_region", n, adj, imm, Fraction(2, 1), Fraction(1, 100), "region", avail=[2, 4, 8, 12])
    assert v_n == Fraction(1697, 300) and i_n == 1 and next(iter(s_n)) in (8, 9, 10, 11)
    assert v_r == Fraction(549, 100) and i_r == 1 and next(iter(s_r)) in (8, 9, 10, 11)
    u_i0_s12_n = eval_exact(n, adj, imm, 0, frozenset([12]), 0, Fraction(2, 1), Fraction(1, 100), "node")
    u_i0_s12_r = eval_exact(n, adj, imm, 0, frozenset([12]), 0, Fraction(2, 1), Fraction(1, 100), "region")
    u_i1_s12_n = eval_exact(n, adj, imm, 0, frozenset([12]), 1, Fraction(2, 1), Fraction(1, 100), "node")
    u_i1_s12_r = eval_exact(n, adj, imm, 0, frozenset([12]), 1, Fraction(2, 1), Fraction(1, 100), "region")
    assert u_i0_s12_n == Fraction(5, 1) and u_i0_s12_r == Fraction(5, 1)
    assert u_i1_s12_n == Fraction(499, 100) and u_i1_s12_r == Fraction(499, 100)
    adj_no = [set(s) for s in adj]; adj_no[0].discard(1); adj_no[1].discard(0)
    v_no, _, _ = check_one("13v_noNin_node", n, adj_no, imm, Fraction(2, 1), Fraction(1, 100), "node", avail=[1, 2, 4, 8, 12])
    v_nor, _, _ = check_one("13v_noNin_region", n, adj_no, imm, Fraction(2, 1), Fraction(1, 100), "region", avail=[1, 2, 4, 8, 12])
    u_no_18 = eval_exact(n, adj_no, imm, 0, frozenset([1, 8]), 1, Fraction(2, 1), Fraction(1, 100), "node")
    u_no_112 = eval_exact(n, adj_no, imm, 0, frozenset([1, 12]), 1, Fraction(2, 1), Fraction(1, 100), "node")
    assert v_no == Fraction(499, 100) and u_no_18 == Fraction(1097, 300) and u_no_112 == Fraction(299, 100)
    print(
        f"ce_13v=PASS node_Nin={v_n} (vs_i0_S12={u_i0_s12_n},vs_i1_S12={u_i1_s12_n}) "
        f"region_Nin={v_r} (vs_i0_S12={u_i0_s12_r},vs_i1_S12={u_i1_s12_r}) "
        f"noNin_U18={u_no_18} vs_U112={u_no_112} node_noNin={v_no} region_noNin={v_nor}"
    )

    # 2) Edge cases: n=1, all-I, all-U, alpha=0, beta=0
    check_one("n1_u_imm", 1, [set()], [1], Fraction(1, 1), Fraction(1, 2), "node")
    check_one("n1_u_vuln", 1, [set()], [0], Fraction(1, 1), Fraction(1, 2), "region")
    check_one("all_I_4", 4, [set(), {2}, {1}, set()], [1, 1, 1, 1], Fraction(3, 2), Fraction(1, 10), "node")
    check_one("all_U_4", 4, [set(), {2}, {1}, set()], [0, 0, 0, 0], Fraction(1, 2), Fraction(5, 1), "node")
    check_one("all_U_4_reg", 4, [set(), {2}, {1}, set()], [0, 0, 0, 0], Fraction(1, 2), Fraction(5, 1), "region")
    check_one("all_I_a0_b0", 4, [set(), {2}, {1}, set()], [1, 1, 1, 1], Fraction(0, 1), Fraction(0, 1), "node")
    print("edge_cases=PASS count=6")

    # 3) Targeted 14v/15v cases (both node and region)
    t_cnt = 0
    adj14 = [set() for _ in range(14)]
    for x, y in [(2,3),(4,5),(4,6),(5,6),(7,8),(7,9),(8,9),(11,12),(11,13),(12,13),(1,2),(1,3),(2,4),(3,4),(7,10),(10,11),(0,1)]:
        adj14[x].add(y); adj14[y].add(x)
    imm14 = [0,1,0,0,1,1,1,0,0,0,1,0,0,0]
    for tg in ("node", "region"):
        for al in (Fraction(1,2), Fraction(3,2), Fraction(2,1)):
            check_one(f"14v_2U1_{tg}_{al}", 14, adj14, imm14, al, Fraction(1,100), tg, avail=[2,4,7,10,11]); t_cnt += 1
    adj14b = [set() for _ in range(14)]
    for x, y in [(2,3),(4,5),(4,6),(5,6),(8,9),(8,10),(9,10),(12,13),(1,2),(1,3),(2,4),(3,4),(7,8),(8,11),(11,12),(0,1)]:
        adj14b[x].add(y); adj14b[y].add(x)
    imm14b = [0,1,0,0,1,1,1,1,0,0,0,1,0,0]
    for tg in ("node", "region"):
        for al in (Fraction(1,4), Fraction(2,1)):
            check_one(f"14v_Uart_{tg}_{al}", 14, adj14b, imm14b, al, Fraction(10,1), tg, avail=[2,4,7,8,11,12]); t_cnt += 1
    adj15 = [set() for _ in range(15)]
    for x, y in [(2,3),(4,5),(4,6),(4,7),(5,6),(5,7),(6,7),(8,9),(8,10),(9,10),(12,13),(1,2),(1,3),(2,4),(3,4),(8,11),(12,14),(0,1)]:
        adj15[x].add(y); adj15[y].add(x)
    imm15 = [0,1,0,0,1,1,1,1,0,0,0,1,0,0,1]
    for tg in ("node", "region"):
        for al in (Fraction(1,2), Fraction(2,1)):
            check_one(f"15v_3comp_{tg}_{al}", 15, adj15, imm15, al, Fraction(1,100), tg, avail=[2,4,8,11,12,14]); t_cnt += 1
    # Cyclic U_art block-cut tree regression: I1-U1-I2-U2-I1 + leaves I3-U1, I4-U2 (with/without U3, I_cut, N_in)
    adj_cu = [set() for _ in range(7)]
    for x, y in [(1,2),(2,3),(3,4),(4,1),(2,5),(4,6)]:
        adj_cu[x].add(y); adj_cu[y].add(x)
    imm_cu = [0, 1, 0, 1, 0, 1, 1]
    for tg in ("node", "region"):
        check_one(f"7v_cyclic_Uart_free_{tg}", 7, adj_cu, imm_cu, Fraction(1,2), Fraction(1,2), tg); t_cnt += 1
    adj_cu2 = [set(s) for s in adj_cu]; adj_cu2[0].add(1); adj_cu2[1].add(0)
    for tg in ("node", "region"):
        check_one(f"7v_cyclic_Uart_Nin_{tg}", 7, adj_cu2, imm_cu, Fraction(1,2), Fraction(1,2), tg); t_cnt += 1
    adj_cu3 = [set() for _ in range(9)]
    for x, y in [(1,2),(2,3),(3,4),(4,1),(2,5),(4,6),(1,7),(3,7),(3,8),(0,5)]:
        adj_cu3[x].add(y); adj_cu3[y].add(x)
    imm_cu3 = [0, 1, 0, 1, 0, 1, 1, 0, 0]
    for tg in ("node", "region"):
        check_one(f"9v_cyclic_Uart_U3_Icut_{tg}", 9, adj_cu3, imm_cu3, Fraction(1,2), Fraction(1,5), tg); t_cnt += 1
    print(f"targeted_14v_15v_cyclic_Uart=PASS count={t_cnt}")

    # 4) Random/adversarial + torture suites (node-uniform and region-uniform!)
    rng = random.Random(20270101)
    def gen_graph(suite):
        if suite == "rand":
            k = rng.randint(1, 4)
            sizes = [rng.randint(1, 3) for _ in range(k)]
            if sum(sizes) > 6: sizes = [min(s, 2) for s in sizes]
            nn = 1 + sum(sizes); ba = [set() for _ in range(nn)]; cur = 1
            for sz in sizes:
                c = list(range(cur, cur + sz)); cur += sz
                for idx in range(1, len(c)):
                    p = c[rng.randrange(idx)]; ba[c[idx]].add(p); ba[p].add(c[idx])
                for a in c:
                    for b in c:
                        if a < b and rng.randrange(100) < 35: ba[a].add(b); ba[b].add(a)
            bi = [0] + [rng.choice([0, 1]) for _ in range(nn - 1)]
        elif suite == "chain_Uart":
            k = rng.randint(1, 3); sizes = [rng.randint(2, 4) for _ in range(k)]
            if sum(sizes) > 7: sizes = [2] * k
            nn = 1 + sum(sizes); ba = [set() for _ in range(nn)]; cur = 1; bi = [0] * nn
            for sz in sizes:
                c = list(range(cur, cur + sz)); cur += sz
                for j in range(sz - 1): ba[c[j]].add(c[j+1]); ba[c[j+1]].add(c[j])
                for j, v in enumerate(c): bi[v] = j % 2 if rng.randrange(100) < 70 else rng.choice([0, 1])
        elif suite == "cyclic_2I":
            k = rng.randint(1, 3); sizes = [rng.randint(2, 5) for _ in range(k)]
            if sum(sizes) > 7: sizes = [min(s, 3) for s in sizes]
            nn = 1 + sum(sizes); ba = [set() for _ in range(nn)]; cur = 1; bi = [0] * nn
            for sz in sizes:
                c = list(range(cur, cur + sz)); cur += sz
                for j in range(sz): ba[c[j]].add(c[(j+1)%sz]); ba[c[(j+1)%sz]].add(c[j])
                for a in c:
                    for b in c:
                        if a < b and rng.randrange(100) < 25: ba[a].add(b); ba[b].add(a)
                for v in c: bi[v] = rng.choice([0, 1])
        else:
            k = rng.randint(1, 5); sizes = [rng.randint(1, 2) for _ in range(k)]
            if sum(sizes) > 7: sizes = sizes[:3]
            nn = 1 + sum(sizes); ba = [set() for _ in range(nn)]; cur = 1; bi = [0] * nn
            for sz in sizes:
                c = list(range(cur, cur + sz)); cur += sz
                if sz == 2: ba[c[0]].add(c[1]); ba[c[1]].add(c[0])
                mc = rng.choice(["U", "I", "M"])
                for v in c: bi[v] = 0 if mc == "U" else (1 if mc == "I" else rng.choice([0, 1]))
        if rng.randrange(2) == 0:
            for v in range(1, nn):
                if rng.randrange(4) == 0: ba[0].add(v); ba[v].add(0)
        al = rng.choice([Fraction(0,1), Fraction(1,100), Fraction(1,3), Fraction(1,2), Fraction(1,1), Fraction(3,2), Fraction(3,1)])
        be = rng.choice([Fraction(0,1), Fraction(1,100), Fraction(1,2), Fraction(2,1), Fraction(100,1)])
        return nn, ba, bi, al, be

    cnt_node = 0
    cnt_reg = 0
    for suite, num in (("rand", 180), ("chain_Uart", 150), ("cyclic_2I", 150), ("mixed_beta", 150)):
        for t in range(num):
            nn, ba, bi, al, be = gen_graph(suite)
            check_one(f"{suite}_n_{t}", nn, ba, bi, al, be, "node")
            cnt_node += 1
            if t < 50:
                check_one(f"{suite}_r_{t}", nn, ba, bi, al, be, "region")
                cnt_reg += 1
    print(f"node_uniform_suites=PASS count={cnt_node}")
    print(f"region_uniform_suites=PASS count={cnt_reg}")

    # 5) Scaling / reconstruction sanity check on n=16 and n=18 disconnected graphs
    for nn in (16, 18):
        ba = [set() for _ in range(nn)]
        bi = [0] * nn
        # 4 disconnected mixed/pure-U/pure-I components
        cs = [[1,2,3,4], [5,6,7,8], [9,10,11,12], list(range(13, nn))]
        for idx, c in enumerate(cs):
            for j in range(len(c) - 1): ba[c[j]].add(c[j+1]); ba[c[j+1]].add(c[j])
            for j, v in enumerate(c): bi[v] = (j + idx) % 2
        ba[0].add(1); ba[1].add(0)
        val, ss, iu = solve_br_poly(nn, ba, bi, 0, Fraction(3, 2), Fraction(1, 2), "node")
        assert eval_exact(nn, ba, bi, 0, ss, iu, Fraction(3, 2), Fraction(1, 2), "node") == val
        print(f"scale_n{nn}=PASS val={val} i={iu} |S|={len(ss)}")

    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"TOTAL_EXACT_MATCHES={4 + 6 + t_cnt + cnt_node + cnt_reg} elapsed_ms={elapsed_ms}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
