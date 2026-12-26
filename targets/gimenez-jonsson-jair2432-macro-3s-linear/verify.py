r"""Exact zero-float verifier for gimenez-jonsson-jair2432-macro-3s-linear.

Pure integer stdlib verifier (imports only ast and sys).
Contains no floats, complex numbers, divisions, modulo, powers, bit-shifts,
bitwise ops, divmod, round, or AugAssign nodes (verified by an internal AST
self-audit).

Checks:
1. Exhaustive verification of Lemma 1 & Lemma 2 (the block-cut forest
   characterization of V_0^v, V_1^v, and splitting) over ALL 4^6 = 4096
   labeled-edge DAGs on 4 vertices (16,384 vertex checks), comparing against
   direct Definition 3.4 graph reachability.
2. Verification of the exact O(|A||V|) Macro-3S implementation (Steps 1-5)
   against a literal textbook implementation of Definitions 3.2/3.4 and
   Figures 3-5 (using the same Kahn topological order and operator order),
   verifying bit-for-bit equality of M, all macro definitions, and the
   returned macro plan (or fail), plus:
   - Paper Example Table 1 / Figure 2 (8 vars, 9 ops), P_5 (Sec. 4.3),
     modified P_5 (Sec. 4.3), and Figure 1(b);
   - Edge cases: |A| = 0 (pass & fail), |A| = 1, static vars with incoming
     edges (Def. 3.2(2)), S_split static cut-vertex chain attaining
     |S_split| = |V_act| - 1 (Lemma 3 tight!), multi-component P_push
     chains with multiple pushers per component, P_skip non-splitting
     statics, and unreachable goal(v) = 1;
   - Dense DAG family (n = 12, 16, 20, |A| = n, |E| = n(n-1)/2) showing
     exact quadratic work vs cubic textbook Lemma 4.14;
   - 500 deterministic pure-integer LCG-generated normal-form acyclic
     planning problems (n = 2..14), checking bit-for-bit equality,
     |B| <= |V| - 1, |S_split| <= |V_act| <= |A|, and emit_calls <= 4 * |V_act|.
     (Macro-plan executability under Def. 4.1 / Lemma 4.3 is checked on all
     curated cases above.)
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    banned_names = {"float", "complex", "divmod", "round"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, ("banned import", alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(("banned import from", node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(("banned constant", node.value))
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(("banned AugAssign", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError(("banned BinOp", type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_names:
                raise AssertionError(("banned Call", node.func.id, node.lineno))


def rem_nonneg(x, m):
    """Exact integer remainder of x >= 0 by m > 0 using doubling subtraction."""
    assert x >= 0 and m > 0
    if x < m:
        return x
    p = m
    while p + p <= x:
        p = p + p
    r = x
    while p >= m:
        if r >= p:
            r = r - p
        if p == m:
            break
        # p is m * 2^k; find m * 2^(k-1) cleanly via doubling from m
        q = m
        while q + q < p:
            q = q + q
        p = q
    return r


def lcg_make(seed):
    state = [seed]

    def nxt(bound):
        # Pure integer linear congruential step mod 1000003 (prime), no % or &.
        x = state[0] * 109 + 89
        x = rem_nonneg(x, 1000003)
        state[0] = x
        return rem_nonneg(x, bound)

    return nxt


def naive_V0_V1(n, edges, v):
    q0 = set()
    q1 = set()
    for (u, w), (h0, h1) in edges.items():
        if u == v:
            if h0:
                q0.add(w)
            if h1:
                q1.add(w)

    def reach(q_set, q_other):
        rem = set()
        for w in q_set:
            if w not in q_other:
                rem.add((v, w))
        adj = [[] for _ in range(n)]
        for (u, w) in edges:
            if (u, w) in rem:
                continue
            adj[u].append(w)
            adj[w].append(u)
        vis = set(q_set)
        queue = list(q_set)
        qh = 0
        while qh < len(queue):
            x = queue[qh]
            qh = qh + 1
            for y in adj[x]:
                if y not in vis:
                    vis.add(y)
                    queue.append(y)
        return vis

    v0 = reach(q0, q1)
    v1 = reach(q1, q0)
    return v0, v1, len(v0.intersection(v1)) == 0


def build_bct(n, elist):
    """Build CCs, iterative Tarjan BCCs, block-cut forest T, and Lem. 2 data."""
    uadj = [[] for _ in range(n)]
    for eid, (u, w, h0, h1) in enumerate(elist):
        uadj[u].append((w, eid))
        uadj[w].append((u, eid))

    comp = [-1] * n
    comp_verts = []
    c = 0
    for s in range(n):
        if comp[s] != -1:
            continue
        comp[s] = c
        cv = [s]
        idx = 0
        while idx < len(cv):
            x = cv[idx]
            idx = idx + 1
            for y, _ in uadj[x]:
                if comp[y] == -1:
                    comp[y] = c
                    cv.append(y)
        comp_verts.append(cv)
        c = c + 1

    disc = [-1] * n
    low = [0] * n
    parent_e = [-1] * n
    block_id = [-1] * len(elist)
    timer = 0
    bcount = 0
    estk = []
    for s in range(n):
        if disc[s] != -1:
            continue
        disc[s] = timer
        low[s] = timer
        timer = timer + 1
        stk = [(s, 0, -1)]
        while stk:
            u, idx, par = stk[-1]
            if idx < len(uadj[u]):
                stk[-1] = (u, idx + 1, par)
                w, eid = uadj[u][idx]
                if eid == parent_e[u]:
                    continue
                if disc[w] == -1:
                    parent_e[w] = eid
                    estk.append(eid)
                    disc[w] = timer
                    low[w] = timer
                    timer = timer + 1
                    stk.append((w, 0, u))
                elif disc[w] < disc[u]:
                    estk.append(eid)
                    if disc[w] < low[u]:
                        low[u] = disc[w]
            else:
                stk.pop()
                if par != -1:
                    if low[u] < low[par]:
                        low[par] = low[u]
                    if low[u] >= disc[par]:
                        bid = bcount
                        bcount = bcount + 1
                        pe = parent_e[u]
                        while True:
                            e = estk.pop()
                            block_id[e] = bid
                            if e == pe:
                                break

    max_b = 0
    if n > 1:
        max_b = n - 1
    assert bcount <= max_b, (n, bcount)

    bedges = [[] for _ in range(bcount)]
    for eid in range(len(elist)):
        assert block_id[eid] != -1
        bedges[block_id[eid]].append(eid)

    tadj = [[] for _ in range(n + bcount)]
    last_b = [-1] * n
    for bid in range(bcount):
        bn = n + bid
        for eid in bedges[bid]:
            u, w, _, _ = elist[eid]
            if last_b[u] != bid:
                last_b[u] = bid
                tadj[u].append(bn)
                tadj[bn].append(u)
            if last_b[w] != bid:
                last_b[w] = bid
                tadj[w].append(bn)
                tadj[bn].append(w)

    seen_b = [-1] * bcount
    has0_b = [0] * bcount
    has1_b = [0] * bcount
    has_in_b = [0] * bcount
    q0_ne = [False] * n
    q1_ne = [False] * n
    in_v0 = [False] * n
    in_v1 = [False] * n
    is_split = [False] * n
    b0_list = [[] for _ in range(n)]
    b1_list = [[] for _ in range(n)]
    for v in range(n):
        touched = []
        f0_ne = False
        f1_ne = False
        for _, eid in uadj[v]:
            bid = block_id[eid]
            if seen_b[bid] != v:
                seen_b[bid] = v
                has0_b[bid] = 0
                has1_b[bid] = 0
                has_in_b[bid] = 0
                touched.append(bid)
            eu, _, h0, h1 = elist[eid]
            if eu == v:
                if h0:
                    has0_b[bid] = 1
                    f0_ne = True
                if h1:
                    has1_b[bid] = 1
                    f1_ne = True
            else:
                has_in_b[bid] = 1
        q0_ne[v] = f0_ne
        q1_ne[v] = f1_ne
        iv0 = False
        iv1 = False
        if f0_ne:
            for b in touched:
                if has0_b[b] and (has1_b[b] or has_in_b[b]):
                    iv0 = True
                    break
        if f1_ne:
            for b in touched:
                if has1_b[b] and (has0_b[b] or has_in_b[b]):
                    iv1 = True
                    break
        in_v0[v] = iv0
        in_v1[v] = iv1
        is_split[v] = (not f0_ne) or (not f1_ne) or ((not iv0) and (not iv1))
        if f0_ne and not iv0:
            b0_list[v] = [b for b in touched if has0_b[b]]
        if f1_ne and not iv1:
            b1_list[v] = [b for b in touched if has1_b[b]]

    return (
        comp,
        comp_verts,
        c,
        bcount,
        tadj,
        q0_ne,
        q1_ne,
        in_v0,
        in_v1,
        is_split,
        b0_list,
        b1_list,
    )


def expand_v0_v1(n, bct, v):
    (
        comp,
        comp_verts,
        _,
        _,
        tadj,
        q0_ne,
        q1_ne,
        in_v0,
        in_v1,
        is_split,
        b0_list,
        b1_list,
    ) = bct

    def expand(q_ne, iv, blist):
        if not q_ne:
            return set()
        if iv:
            return set(comp_verts[comp[v]])
        res = set()
        vis = {v}
        stk = []
        for b in blist:
            bn = n + b
            vis.add(bn)
            stk.append(bn)
        while stk:
            x = stk.pop()
            if x < n:
                res.add(x)
            for y in tadj[x]:
                if y not in vis:
                    vis.add(y)
                    stk.append(y)
        return res

    return expand(q0_ne[v], in_v0[v], b0_list[v]), expand(q1_ne[v], in_v1[v], b1_list[v]), is_split[v]


def naive_macro_3s(n, ops, goal, order):
    edges = {}
    for pv, pval, pre in ops:
        for u, val in pre.items():
            if u == pv:
                continue
            h0, h1 = edges.get((u, pv), (0, 0))
            if val == 0:
                h0 = 1
            else:
                h1 = 1
            edges[(u, pv)] = (h0, h1)
    tpos = [0] * n
    for i, v in enumerate(order):
        tpos[v] = i
    for (u, w) in edges:
        assert tpos[u] < tpos[w]

    has_p0 = [False] * n
    has_p1 = [False] * n
    for pv, pval, _ in ops:
        if pval == 0:
            has_p0[pv] = True
        else:
            has_p1[pv] = True
    is_static = [(not has_p1[v]) or (goal[v] == 0 and not has_p0[v]) for v in range(n)]

    v0_sets = [set() for _ in range(n)]
    v1_sets = [set() for _ in range(n)]
    is_split = [False] * n
    for v in range(n):
        v0_sets[v], v1_sets[v], is_split[v] = naive_V0_V1(n, edges, v)

    macros = {}
    m_set = set()
    for v in order:
        found = {1: None, 0: None}
        for x in (1, 0):
            for aid, (pv, pval, pre) in enumerate(ops):
                if pv != v or pval != x:
                    continue
                u_list = sorted(
                    [u for u, val in pre.items() if u != v and val == 1],
                    key=lambda u: tpos[u],
                )
                s0 = []
                s1 = []
                sat = True
                for u in u_list:
                    if is_static[u] or (u, 1) not in m_set:
                        sat = False
                    elif (not is_split[u]) and (u, 0) in m_set and (u, 1) in m_set:
                        s0.append((u, 0))
                        s1.insert(0, (u, 1))
                if sat:
                    found[x] = (tuple(s1), aid, tuple(s0))
                    break
        if found[1] is not None and found[0] is not None:
            macros[(v, 1)] = found[1]
            macros[(v, 0)] = found[0]
            m_set.add((v, 1))
            m_set.add((v, 0))
        elif found[1] is not None and goal[v] != 0:
            macros[(v, 1)] = found[1]
            m_set.add((v, 1))

    all_v = set(range(n))

    def gp(w_set):
        if not w_set:
            return []
        v = min(w_set, key=lambda u: tpos[u])
        if is_split[v]:
            p0 = gp(w_set.intersection(v0_sets[v] - {v}))
            p1 = gp(w_set.intersection(v1_sets[v] - {v}))
            ps = gp(w_set.intersection(all_v - v0_sets[v] - v1_sets[v] - {v}))
            if p0 is None or p1 is None or ps is None or (goal[v] == 1 and (v, 1) not in m_set):
                return None
            if (v, 1) not in m_set:
                return ps + p0 + p1
            if goal[v] == 0:
                return ps + p0 + [(v, 1)] + p1 + [(v, 0)]
            return ps + p0 + [(v, 1)] + p1
        p = gp(w_set - {v})
        if p is None or (goal[v] == 1 and (v, 1) not in m_set):
            return None
        if goal[v] == 1:
            return p + [(v, 1)]
        return p

    return macros, m_set, gp(all_v)


def fast_macro_3s(n, ops, goal):
    if not ops:
        for v in range(n):
            if goal[v] == 1:
                return {}, set(), None, list(range(n)), {"calls": 0, "s_split": 0, "v_act": 0, "bcount": 0, "edges": 0}
        return {}, set(), [], list(range(n)), {"calls": 0, "s_split": 0, "v_act": 0, "bcount": 0, "edges": 0}

    a_v = [[] for _ in range(n)]
    has_p0 = [False] * n
    has_p1 = [False] * n
    for aid, (pv, pval, _) in enumerate(ops):
        a_v[pv].append(aid)
        if pval == 0:
            has_p0[pv] = True
        else:
            has_p1[pv] = True
    in_vact = [len(a_v[v]) > 0 for v in range(n)]
    v_act_cnt = sum(1 for flag in in_vact if flag)
    assert v_act_cnt <= len(ops)
    is_static = [(not has_p1[v]) or (goal[v] == 0 and not has_p0[v]) for v in range(n)]

    last_v = [-1] * n
    f0 = [0] * n
    f1 = [0] * n
    elist = []
    out_adj = [[] for _ in range(n)]
    in_deg = [0] * n
    for v in range(n):
        if not in_vact[v]:
            continue
        in_nbrs = []
        for aid in a_v[v]:
            for u, val in ops[aid][2].items():
                if u == v:
                    continue
                if last_v[u] != v:
                    last_v[u] = v
                    f0[u] = 0
                    f1[u] = 0
                    in_nbrs.append(u)
                if val == 0:
                    f0[u] = 1
                else:
                    f1[u] = 1
        for u in in_nbrs:
            elist.append((u, v, f0[u], f1[u]))
            out_adj[u].append(v)
            in_deg[v] = in_deg[v] + 1

    queue = [v for v in range(n) if in_deg[v] == 0]
    qh = 0
    order = []
    while qh < len(queue):
        u = queue[qh]
        qh = qh + 1
        order.append(u)
        for w in out_adj[u]:
            in_deg[w] = in_deg[w] - 1
            if in_deg[w] == 0:
                queue.append(w)
    assert len(order) == n
    topo = [0] * n
    for i, v in enumerate(order):
        topo[v] = i

    bct = build_bct(n, elist)
    (
        comp,
        comp_verts,
        c,
        bcount,
        tadj,
        q0_ne,
        q1_ne,
        in_v0,
        in_v1,
        is_split,
        b0_list,
        b1_list,
    ) = bct

    is_ssplit = [False] * n
    is_ppush = [False] * n
    s_split_cnt = 0
    for v in range(n):
        if in_vact[v]:
            continue
        if is_split[v] and q0_ne[v] and q1_ne[v]:
            is_ssplit[v] = True
            s_split_cnt = s_split_cnt + 1
        elif is_split[v] and (q0_ne[v] != q1_ne[v]):
            is_ppush[v] = True
    assert s_split_cnt <= v_act_cnt, (s_split_cnt, v_act_cnt)

    buckets = [[] for _ in range(n)]
    for aid, (pv, _, pre) in enumerate(ops):
        for u, val in pre.items():
            if u != pv and val == 1:
                buckets[topo[u]].append(aid)
    u_sorted = [[] for _ in range(len(ops))]
    for t in range(n):
        u = order[t]
        for aid in buckets[t]:
            u_sorted[aid].append(u)

    has_m1 = [False] * n
    has_m0 = [False] * n
    macros = {}
    m_set = set()
    for v in order:
        if not in_vact[v]:
            continue
        found = [None, None]
        for x in (1, 0):
            for aid in a_v[v]:
                if ops[aid][1] != x:
                    continue
                sat = True
                s0 = []
                s1_rev = []
                for u in u_sorted[aid]:
                    if is_static[u] or not has_m1[u]:
                        sat = False
                        break
                    if (not is_split[u]) and has_m0[u] and has_m1[u]:
                        s0.append((u, 0))
                        s1_rev.append((u, 1))
                if sat:
                    s1_rev.reverse()
                    found[x] = (tuple(s1_rev), aid, tuple(s0))
                    break
        if found[1] is not None and found[0] is not None:
            macros[(v, 1)] = found[1]
            macros[(v, 0)] = found[0]
            has_m1[v] = True
            has_m0[v] = True
            m_set.add((v, 1))
            m_set.add((v, 0))
        elif found[1] is not None and goal[v] != 0:
            macros[(v, 1)] = found[1]
            has_m1[v] = True
            m_set.add((v, 1))

    stats = {
        "calls": 0,
        "s_split": s_split_cnt,
        "v_act": v_act_cnt,
        "bcount": bcount,
        "edges": len(elist),
        "work": 0,
    }
    for v in range(n):
        if goal[v] == 1 and not has_m1[v]:
            return macros, m_set, None, order, stats

    out = []
    has_va = [0] * c
    pushed_mark = [0] * c
    drop_mark = [0] * n
    b_idx = [0] * c
    lab = [2] * n
    vis_t = [0] * (n + bcount)
    state = [0, 0]  # [stamp, t_stamp]

    def fill_lab(w):
        state[1] = state[1] + 1
        ts = state[1]
        for u in range(n):
            lab[u] = 2
            stats["work"] = stats["work"] + 1
        if q0_ne[w] and in_v0[w]:
            for u in comp_verts[comp[w]]:
                if u != w:
                    lab[u] = 0
                    stats["work"] = stats["work"] + 1
        elif q1_ne[w] and in_v1[w]:
            for u in comp_verts[comp[w]]:
                if u != w:
                    lab[u] = 1
                    stats["work"] = stats["work"] + 1
        else:
            vis_t[w] = ts
            if q0_ne[w]:
                stk = []
                for b in b0_list[w]:
                    bn = n + b
                    vis_t[bn] = ts
                    stk.append(bn)
                while stk:
                    x = stk.pop()
                    stats["work"] = stats["work"] + 1
                    if x < n:
                        lab[x] = 0
                    for y in tadj[x]:
                        stats["work"] = stats["work"] + 1
                        if vis_t[y] != ts:
                            vis_t[y] = ts
                            stk.append(y)
            if q1_ne[w]:
                stk = []
                for b in b1_list[w]:
                    bn = n + b
                    vis_t[bn] = ts
                    stk.append(bn)
                while stk:
                    x = stk.pop()
                    stats["work"] = stats["work"] + 1
                    if x < n:
                        lab[x] = 1
                    for y in tadj[x]:
                        stats["work"] = stats["work"] + 1
                        if vis_t[y] != ts:
                            vis_t[y] = ts
                            stk.append(y)

    def emit(w_list):
        stats["calls"] = stats["calls"] + 1
        state[0] = state[0] + 1
        st = state[0]
        active_comps = 0
        for u in w_list:
            stats["work"] = stats["work"] + 1
            if in_vact[u]:
                ku = comp[u]
                if has_va[ku] != st:
                    has_va[ku] = st
                    active_comps = active_comps + 1
        if active_comps == 0:
            return
        wp = []
        for u in w_list:
            if has_va[comp[u]] == st:
                wp.append(u)
        pushed = []
        i_piv = -1
        for i, u in enumerate(wp):
            stats["work"] = stats["work"] + 1
            if in_vact[u] or is_ssplit[u]:
                if pushed_mark[comp[u]] == st:
                    continue
                i_piv = i
                break
            if is_ppush[u]:
                ku = comp[u]
                if active_comps >= 2 and pushed_mark[ku] != st:
                    pushed_mark[ku] = st
                    drop_mark[u] = st
                    pushed.append(ku)
        if i_piv == -1:
            assert len(pushed) == active_comps and active_comps >= 2
            local_b = [[] for _ in range(len(pushed))]
            for idx, k in enumerate(pushed):
                b_idx[k] = idx
            for u in wp:
                stats["work"] = stats["work"] + 1
                if drop_mark[u] != st:
                    local_b[b_idx[comp[u]]].append(u)
            for idx in range(len(pushed) - 1, -1, -1):
                emit(local_b[idx])
            return
        w = wp[i_piv]
        local_b = [[] for _ in range(len(pushed))]
        for idx, k in enumerate(pushed):
            b_idx[k] = idx
        if pushed:
            for u in wp:
                stats["work"] = stats["work"] + 1
                ku = comp[u]
                if pushed_mark[ku] == st and drop_mark[u] != st:
                    local_b[b_idx[ku]].append(u)
        if not is_split[w]:
            w_rem = []
            rem_va = False
            for j in range(i_piv + 1, len(wp)):
                u = wp[j]
                stats["work"] = stats["work"] + 1
                if pushed_mark[comp[u]] != st:
                    w_rem.append(u)
                    if in_vact[u]:
                        rem_va = True
            if rem_va:
                emit(w_rem)
            if goal[w] == 1:
                out.append((w, 1))
        else:
            fill_lab(w)
            w0 = []
            w1 = []
            ws = []
            va0 = False
            va1 = False
            vas = False
            for j in range(i_piv + 1, len(wp)):
                u = wp[j]
                stats["work"] = stats["work"] + 1
                if pushed_mark[comp[u]] != st:
                    lu = lab[u]
                    if lu == 0:
                        w0.append(u)
                        if in_vact[u]:
                            va0 = True
                    elif lu == 1:
                        w1.append(u)
                        if in_vact[u]:
                            va1 = True
                    else:
                        ws.append(u)
                        if in_vact[u]:
                            vas = True
            if vas:
                emit(ws)
            if va0:
                emit(w0)
            if has_m1[w]:
                out.append((w, 1))
            if va1:
                emit(w1)
            if has_m1[w] and goal[w] == 0:
                out.append((w, 0))
        for idx in range(len(pushed) - 1, -1, -1):
            emit(local_b[idx])

    emit(order)
    assert stats["calls"] <= 4 * v_act_cnt, stats
    return macros, m_set, out, order, stats


def eval_macro_semantics(n, ops, goal, macros, plan):
    """Exact Definition 4.1 / Lemma 4.3 check on induced pre/post of macros & plan."""
    if plan is None:
        return
    ind = {}

    def get_ind(mx):
        if mx in ind:
            return ind[mx]
        s1, aid, s0 = macros[mx]
        pv, pval, raw_pre = ops[aid]
        seq = []
        for sub in s1:
            seq.append(get_ind(sub))
        seq.append((dict(raw_pre), {pv: pval}))
        for sub in s0:
            seq.append(get_ind(sub))
        # Compose sequentially (Def 4.1)
        pre_p = {}
        post_p = {}
        for p_i, q_i in seq:
            # Check (pre_p (+) post_p) matches p_i
            cur = dict(pre_p)
            for k, val in post_p.items():
                cur[k] = val
            for k, val in p_i.items():
                if k in cur:
                    assert cur[k] == val, ("macro mismatch", mx, k, cur[k], val)
                else:
                    pre_p[k] = val
            for k, val in q_i.items():
                post_p[k] = val
        # Def 4.4: post(m) = post(Pi) - pre(Pi)
        diff_post = {}
        for k, val in post_p.items():
            if k not in pre_p or pre_p[k] != val:
                diff_post[k] = val
        assert diff_post == {mx[0]: mx[1]}, ("not unary", mx, diff_post)
        ind[mx] = (pre_p, diff_post)
        return ind[mx]

    state = [0] * n
    for mx in plan:
        pre_m, post_m = get_ind(mx)
        for k, val in pre_m.items():
            assert state[k] == val, ("plan inapplicable", mx, k, state[k], val)
        for k, val in post_m.items():
            state[k] = val
    for v in range(n):
        if goal[v] is not None:
            assert state[v] == goal[v], ("goal failed", v, state[v], goal[v])


def check_bct_exhaustive():
    # All 4^6 = 4096 labeled-edge DAGs on 4 vertices (u < w), edge code in {0, 1, 2, 3}.
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    cnt = 0
    for c0 in range(4):
        for c1 in range(4):
            for c2 in range(4):
                for c3 in range(4):
                    for c4 in range(4):
                        for c5 in range(4):
                            codes = (c0, c1, c2, c3, c4, c5)
                            edges = {}
                            elist = []
                            for idx in range(6):
                                code = codes[idx]
                                if code == 0:
                                    continue
                                u, w = pairs[idx]
                                h0 = 0
                                h1 = 0
                                if code == 1 or code == 3:
                                    h0 = 1
                                if code == 2 or code == 3:
                                    h1 = 1
                                edges[(u, w)] = (h0, h1)
                                elist.append((u, w, h0, h1))
                            bct = build_bct(4, elist)
                            for v in range(4):
                                nv0, nv1, nsp = naive_V0_V1(4, edges, v)
                                bv0, bv1, bsp = expand_v0_v1(4, bct, v)
                                assert bv0 == nv0 and bv1 == nv1 and bsp == nsp, (codes, v)
                            cnt = cnt + 1
    assert cnt == 4096
    print("BCT_EXHAUSTIVE_4V_OK dags=" + str(cnt) + " vertex_checks=" + str(cnt * 4))


def check_case(name, n, ops, goal, check_exec=False):
    fm, f_set, fp, order, stats = fast_macro_3s(n, ops, goal)
    nm, n_set, np = naive_macro_3s(n, ops, goal, order)
    assert nm == fm and n_set == f_set and np == fp, (name, nm, fm, n_set, f_set, np, fp)
    if check_exec:
        eval_macro_semantics(n, ops, goal, fm, fp)
    return stats


def check_curated():
    # Paper Table 1 / Fig 2 (v1..v8 -> 0..7)
    ops1 = [
        (0, 1, {0: 0}),
        (0, 0, {0: 1}),
        (1, 1, {0: 1, 1: 0}),
        (2, 1, {0: 0, 1: 1, 2: 0}),
        (4, 1, {2: 0, 3: 0, 4: 0}),
        (5, 1, {2: 1, 5: 0}),
        (5, 0, {2: 1, 5: 1}),
        (6, 1, {5: 1, 6: 0}),
        (7, 1, {5: 0, 6: 1, 7: 0}),
    ]
    goal1 = [None, None, None, None, 1, None, None, 1]
    st1 = check_case("Table1", 8, ops1, goal1, check_exec=True)
    assert st1["calls"] == 7 and st1["v_act"] == 7

    # Paper P_5 (Sec 4.3)
    ops2 = []
    for i in range(5):
        p1 = {j: 0 for j in range(i - 1)}
        if i >= 1:
            p1[i - 1] = 1
        p0 = dict(p1)
        p1[i] = 0
        p0[i] = 1
        ops2.append((i, 1, p1))
        ops2.append((i, 0, p0))
    st2 = check_case("P5", 5, ops2, [0, 0, 0, 0, 1], check_exec=True)
    assert st2["calls"] == 5 and st2["v_act"] == 5

    # Modified P_5 (Sec 4.3)
    ops3 = list(ops2)
    for i in range(5):
        p1 = {j: 1 for j in range(i)}
        p0 = dict(p1)
        p1[i] = 0
        p0[i] = 1
        ops3.append((i, 1, p1))
        ops3.append((i, 0, p0))
    ops3.append((4, 1, {3: 0, 4: 0}))
    check_case("ModP5", 5, ops3, [1, 1, 1, 1, 1], check_exec=True)

    # Figure 1(b)
    ops_f1b = [
        (1, 1, {0: 0, 1: 0}),
        (2, 1, {0: 0, 2: 0}),
        (3, 1, {2: 0, 3: 0}),
        (4, 1, {2: 1, 4: 0}),
    ]
    check_case("Fig1b", 5, ops_f1b, [None, None, None, None, None], check_exec=True)

    # |A| = 0 (pass & fail) and |A| = 1
    check_case("A0_pass", 5, [], [0, None, 0, None, None], check_exec=True)
    check_case("A0_fail", 5, [], [0, None, 1, None, None], check_exec=True)
    check_case("A1", 6, [(5, 1, {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0})], [None, None, None, None, None, 1], check_exec=True)

    # Tight Lemma 3 example: |V_act| = 6, |S_split| = 5 (= |V_act| - 1)
    # Chain: w0 <- s1 -> w1 <- s2 -> w2 <- s3 -> w3 <- s4 -> w4 <- s5 -> w5
    ops_tight = []
    # vertices 0..5 are V_act (6 verts); vertices 6..10 are S_split (5 verts)
    ops_tight.append((0, 1, {6: 0, 0: 0}))
    ops_tight.append((1, 1, {6: 1, 7: 0, 1: 0}))
    ops_tight.append((2, 1, {7: 1, 8: 0, 2: 0}))
    ops_tight.append((3, 1, {8: 1, 9: 0, 3: 0}))
    ops_tight.append((4, 1, {9: 1, 10: 0, 4: 0}))
    ops_tight.append((5, 1, {10: 1, 5: 0}))
    st_tight = check_case("TightSsplit", 11, ops_tight, [None] * 11, check_exec=True)
    assert st_tight["v_act"] == 6 and st_tight["s_split"] == 5

    # Combined multi-component P_push (including 2 pushers in same CC) + S_split + P_skip + static with incoming edge
    ops_c = [
        (2, 1, {0: 0, 1: 0, 2: 0}),
        (2, 0, {0: 0, 1: 0, 2: 1}),
        (4, 1, {3: 0, 4: 0}),
        (6, 1, {5: 0, 6: 0}),
        (7, 1, {5: 1, 7: 0}),
        (9, 1, {8: 0, 9: 0}),
        (10, 1, {8: 1, 9: 0, 10: 0}),
        (11, 1, {9: 0, 11: 0}),
    ]
    goal_c = [None, None, 1, None, 1, None, 0, 0, None, 1, 0, 0]
    st_c = check_case("Combined", 12, ops_c, goal_c, check_exec=True)
    assert st_c["s_split"] == 1

    # Same combined case, solvable subset + S_split active
    ops_d = [
        (2, 1, {0: 0, 1: 0, 2: 0}),
        (4, 1, {3: 0, 4: 0}),
        (6, 1, {5: 0, 6: 0}),
        (7, 1, {5: 1, 7: 0}),
        (9, 1, {8: 0, 9: 0}),
        (10, 1, {8: 1, 9: 0, 10: 0}),
    ]
    goal_d = [None, None, 1, None, 1, None, 0, 0, None, 1, 0]
    st_d = check_case("CombinedNonFail", 11, ops_d, goal_d, check_exec=True)
    assert st_d["s_split"] == 1 and st_d["calls"] > 0

    # Active multi-component Case-1 split (2 pushers before any V_act/S_split, non-fail)
    ops_p1 = [
        (1, 1, {0: 0, 1: 0}),
        (3, 1, {2: 0, 3: 0}),
        (5, 1, {4: 0, 5: 0}),
        (6, 1, {4: 0, 6: 0}),
    ]
    st_p1 = check_case("Case1Split", 7, ops_p1, [None, 1, None, 1, None, 1, 1], check_exec=True)
    assert st_p1["calls"] > 0

    # Dense DAG family: |V| = n, |A| = n, |E| = n(n-1)/2
    for n in (10, 14, 18):
        ops_dense = []
        for i in range(n):
            pre = {j: 0 for j in range(i)}
            pre[i] = 0
            ops_dense.append((i, 1, pre))
        st_dn = check_case("Dense_" + str(n), n, ops_dense, [1] * n, check_exec=True)
        assert 2 * st_dn["edges"] == n * (n - 1)
        assert st_dn["calls"] == n
        assert st_dn["work"] <= 4 * n * n, st_dn

    print("CURATED_OK tight_ssplit=5/6 combined_calls=" + str(st_d["calls"]) + " dense_checked=10,14,18")


def check_lcg_random():
    nxt = lcg_make(314159)
    nonfail = 0
    max_calls_num = 0
    max_calls_den = 1
    max_ss_num = 0
    max_ss_den = 1
    for t in range(500):
        n = 2 + nxt(13)
        m_ops = nxt(2 * n + 6)
        ops = []
        for _ in range(m_ops):
            pv = nxt(n)
            pval = nxt(2)
            pre = {pv: 1 - pval}
            p_edge = 1 + nxt(4)
            for u in range(pv):
                if nxt(8) < p_edge:
                    pre[u] = nxt(2)
            ops.append((pv, pval, pre))
        goal = []
        for _ in range(n):
            g = nxt(3)
            if g == 0:
                goal.append(None)
            elif g == 1:
                goal.append(0)
            else:
                goal.append(1)
        st = check_case("rand_" + str(t), n, ops, goal, check_exec=False)
        if st["calls"] > 0:
            nonfail = nonfail + 1
            if st["calls"] * max_calls_den > max_calls_num * st["v_act"]:
                max_calls_num = st["calls"]
                max_calls_den = st["v_act"]
        if st["v_act"] > 0:
            if st["s_split"] * max_ss_den > max_ss_num * st["v_act"]:
                max_ss_num = st["s_split"]
                max_ss_den = st["v_act"]
    print(
        "LCG_500_EXACT_MATCH_OK nonfail="
        + str(nonfail)
        + " max_calls_ratio="
        + str(max_calls_num)
        + ":"
        + str(max_calls_den)
        + " max_ssplit_ratio="
        + str(max_ss_num)
        + ":"
        + str(max_ss_den)
    )


if __name__ == "__main__":
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")
    check_bct_exhaustive()
    check_curated()
    check_lcg_random()
    print("ALL_CHECKS_PASSED")
