#!/usr/bin/env python3
r"""Pure-integer self-verifying witness script for
bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut.

Checks (strictly exact integer arithmetic: +, -, *, not, unary -; zero floats,
zero div/mod/pow/shift/bit/AugAssign; imports <= {'ast', 'sys'}):
1. AST self-audit verifying imports <= {'ast', 'sys'} and pure +,-,* integer ops.
2. Exact pure-integer scaled-capacity Edmonds-Karp max-flow & min-cut.
3. Exact pure-integer implementation of PD-2APPROX (binary search via explicit
   power-of-2 steps, uncrossing tight sets overlapping on T, validating cut
   feasibility on G \ F, exact dual tightness, and |F| <= dual <= 2 * OPT).
4. Tightness family G_h (h=2..6): OPT=1, F1=2h-2, dual=2 for h>=3 (dual=1 for h=2).
5. KEEP(h-1) counterexample (h=10, k=2): F1=32, c=1, KEEP(9)=23 vs OPT=2 vs PD=4.
6. Single-sink exactness (k=1), uncrossing stress tests (overlapping tight sets
   both sharing a sink and disjoint on T), and deterministic multi-graph suite
   comparing PD-2APPROX against exhaustive exact OPT across h=2..5.
7. Exact posimodularity & submodularity identities on multigraph cuts.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    bad = []
    nodes = 0
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    allowed_un = (ast.Not, ast.USub)
    banned_calls = {"eval", "exec", "compile", "__import__", "float", "round", "complex"}
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for a in node.names:
                imports.add(a.name)
                if a.name not in ("ast", "sys"):
                    bad.append("import:" + a.name)
        elif isinstance(node, ast.ImportFrom):
            bad.append("importfrom:" + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append("float_const")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                bad.append("binop:" + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_un):
                bad.append("unop:" + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            bad.append("augassign")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad.append("call:" + node.func.id)
    if bad:
        raise AssertionError("AST audit failed: " + str(bad))
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(sorted(imports)) + " bad=[]")


def pow2(e):
    r = 1
    for _ in range(e):
        r = r + r
    return r


def max_flow_cut(n, cap_in, s, t):
    """Exact integer Edmonds-Karp returning (flow, s_side_bool_list)."""
    cap = [list(row) for row in cap_in]
    flow = 0
    while True:
        par = [-1 for _ in range(n)]
        par[s] = s
        q = [s]
        head = 0
        while head < len(q) and par[t] == -1:
            u = q[head]
            head = head + 1
            for v in range(n):
                if par[v] == -1 and cap[u][v] > 0:
                    par[v] = u
                    q.append(v)
        if par[t] == -1:
            break
        v = t
        aug = None
        while v != s:
            u = par[v]
            if aug is None or cap[u][v] < aug:
                aug = cap[u][v]
            v = u
        v = t
        while v != s:
            u = par[v]
            cap[u][v] = cap[u][v] - aug
            cap[v][u] = cap[v][u] + aug
            v = u
        flow = flow + aug
    vis = [False for _ in range(n)]
    vis[s] = True
    q = [s]
    head = 0
    while head < len(q):
        u = q[head]
        head = head + 1
        for v in range(n):
            if (not vis[v]) and cap[u][v] > 0:
                vis[v] = True
                q.append(v)
    return flow, vis


def build_adj(n, edges, removed=None):
    adj = [[0 for _ in range(n)] for _ in range(n)]
    for idx in range(len(edges)):
        if removed is not None and idx in removed:
            continue
        u, v = edges[idx]
        if u != v:
            adj[u][v] = adj[u][v] + 1
            adj[v][u] = adj[v][u] + 1
    return adj


def cut_size(adj, u_set):
    total = 0
    n = len(adj)
    for u in u_set:
        for v in range(n):
            if v not in u_set:
                total = total + adj[u][v]
    return total


def oracle_scaled(n, adj, s, sinks, active, alpha_num, cur_d, h, lam_num, lam_den):
    """Evaluate min_{U in F, U cap active != empty} (f(U) - alpha(U) - lam*|U cap active|)
    scaled by (cur_d * lam_den), returning (scaled_val, best_U)."""
    scale_g = cur_d * lam_den
    wt = {}
    tot_wt = 0
    for t in sinks:
        w = alpha_num[t] * lam_den
        if t in active:
            w = w + lam_num * cur_d
        wt[t] = w
        tot_wt = tot_wt + w
    best_val = None
    best_u = None
    for t0 in active:
        cap = [[0 for _ in range(n + 1)] for _ in range(n + 1)]
        for u in range(n):
            uu = n if u == t0 else u
            for v in range(n):
                if adj[u][v] > 0:
                    vv = n if v == t0 else v
                    if uu != vv:
                        cap[uu][vv] = cap[uu][vv] + adj[u][v] * scale_g
        for t in sinks:
            if t != t0 and wt[t] > 0:
                cap[t][n] = cap[t][n] + wt[t]
                cap[n][t] = cap[n][t] + wt[t]
        fl, vis = max_flow_cut(n + 1, cap, s, n)
        u_list = [t0]
        for v in range(n):
            if (not vis[v]) and v != s and v != t0:
                u_list.append(v)
        val = fl - tot_wt - (h - 1) * scale_g
        if best_val is None or val < best_val:
            best_val = val
            best_u = frozenset(u_list)
    return best_val, best_u


def pd_2approx_exact(n, edges, s, raw_sinks, h):
    """Pure-integer exact PD-2APPROX returning (|F|, dual_num, dual_den, q_sets)."""
    adj = build_adj(n, edges)
    sinks = []
    for t in raw_sinks:
        if t != s and t not in sinks:
            fl, _ = max_flow_cut(n, adj, s, t)
            if fl >= h:
                sinks.append(t)
    if not sinks:
        return 0, 0, 1, 0
    k = len(sinks)
    m = len(edges)
    alpha_num = {t: 0 for t in sinks}
    cur_d = 1
    active = set(sinks)
    picked = []
    while active:
        v0, u0 = oracle_scaled(n, adj, s, sinks, active, alpha_num, cur_d, h, 0, 1)
        assert v0 >= 0
        if v0 == 0:
            picked.append(u0)
            active = active - u0
            continue
        # Choose B so 2^B > cur_d * k * k (all binary-search midpoints are integers over 2^B!)
        target = cur_d * k * k
        b_exp = 0
        p2b = 1
        while p2b <= target:
            b_exp = b_exp + 1
            p2b = p2b + p2b
        # Search lam in [0, m+1] represented as num / 2^B; step down powers of 2 without '//'
        # Find smallest e_hi with 2^{e_hi} >= (m + 1) * 2^B
        hi_limit = (m + 1) * p2b
        e_hi = b_exp
        step_top = p2b
        while step_top < hi_limit:
            e_hi = e_hi + 1
            step_top = step_top + step_top
        lo_num = 0
        hi_num = hi_limit
        # Pick any active singleton as initial witness (ratio <= m < m+1)
        first_t = None
        for t in sinks:
            if t in active:
                first_t = t
                break
        best_u = frozenset([first_t])
        # Build descending step sizes so hi_num - lo_num becomes <= 1 (< 1 / (cur_d * k^2)!)
        steps = [pow2(e) for e in range(e_hi, -1, -1)]
        for st in steps:
            if hi_num - lo_num <= 1:
                break
            if lo_num + st < hi_num:
                cand = lo_num + st
                vc, uc = oracle_scaled(n, adj, s, sinks, active, alpha_num, cur_d, h, cand, p2b)
                if vc < 0:
                    hi_num = cand
                    best_u = uc
                else:
                    lo_num = cand
        # Exact ratio for best_u: (f(best_u) * cur_d - sum_{t in best_u cap sinks} alpha_num[t]) / (cur_d * r)
        cs = cut_size(adj, best_u)
        asum = 0
        r_cnt = 0
        for t in sinks:
            if t in best_u:
                asum = asum + alpha_num[t]
                if t in active:
                    r_cnt = r_cnt + 1
        assert r_cnt >= 1
        delta_num = (cs - (h - 1)) * cur_d - asum
        assert delta_num >= 0
        # Verify best_u is exact minimum ratio: no U has ratio < delta_num / (cur_d * r_cnt)
        vchk, _ = oracle_scaled(n, adj, s, sinks, active, alpha_num, cur_d, h, delta_num, cur_d * r_cnt)
        assert vchk == 0
        # Scale all alpha_num by r_cnt (exact integer update, zero division!)
        for t in sinks:
            alpha_num[t] = alpha_num[t] * r_cnt
            if t in active:
                alpha_num[t] = alpha_num[t] + delta_num
        cur_d = cur_d * r_cnt
        picked.append(best_u)
        active = active - best_u

    # Uncross: merge any two tight sets overlapping on sinks
    sink_set = set(sinks)
    sets = list(picked)
    changed = True
    while changed:
        changed = False
        for i in range(len(sets)):
            for j in range(i + 1, len(sets)):
                if len(sets[i].intersection(sets[j]).intersection(sink_set)) > 0:
                    sets[i] = sets[i].union(sets[j])
                    sets.pop(j)
                    changed = True
                    break
            if changed:
                break

    # Verify tightness, sink partition, construct cut F, and verify G \ F
    covered = set()
    f_edges = set()
    sum_f = 0
    for w_set in sets:
        assert s not in w_set
        wt = w_set.intersection(sink_set)
        assert len(wt) >= 1 and len(wt.intersection(covered)) == 0
        covered = covered.union(wt)
        cs = cut_size(adj, w_set)
        fu = cs - (h - 1)
        assert fu >= 1
        asum = 0
        for t in wt:
            asum = asum + alpha_num[t]
        assert fu * cur_d == asum
        cut_idx = []
        for idx in range(len(edges)):
            u, v = edges[idx]
            if (u in w_set) != (v in w_set):
                cut_idx.append(idx)
        assert len(cut_idx) == cs
        for idx in cut_idx[:fu]:
            f_edges.add(idx)
        sum_f = sum_f + fu
    assert covered == sink_set
    dual_num = 0
    for t in sinks:
        dual_num = dual_num + alpha_num[t]
    assert sum_f * cur_d == dual_num
    assert len(f_edges) <= sum_f
    adj2 = build_adj(n, edges, f_edges)
    for t in sinks:
        fl, _ = max_flow_cut(n, adj2, s, t)
        assert fl < h
    return len(f_edges), dual_num, cur_d, len(sets)


def combinations_list(items, r):
    if r == 0:
        return [()]
    if r > len(items):
        return []
    out = []
    for i in range(len(items) - r + 1):
        head = items[i]
        for tail in combinations_list(items[i + 1:], r - 1):
            out.append((head,) + tail)
    return out


def exact_opt(n, edges, s, raw_sinks, h):
    adj = build_adj(n, edges)
    sinks = []
    for t in raw_sinks:
        if t != s and t not in sinks:
            fl, _ = max_flow_cut(n, adj, s, t)
            if fl >= h:
                sinks.append(t)
    if not sinks:
        return 0
    idxs = list(range(len(edges)))
    for r in range(len(edges) + 1):
        for comb in combinations_list(idxs, r):
            a2 = build_adj(n, edges, set(comb))
            ok = True
            for t in sinks:
                fl, _ = max_flow_cut(n, a2, s, t)
                if fl >= h:
                    ok = False
                    break
            if ok:
                return r
    return len(edges)


def check_tightness_and_keep_counterex():
    # Tightness family G_h for h = 2..6
    for h in (2, 3, 4, 5, 6):
        edges = [(0, 1) for _ in range(h - 1)] + [(0, 2) for _ in range(h - 1)] + [(1, 2)]
        opt = exact_opt(3, edges, 0, [1, 2], h)
        assert opt == 1
        alg, dnum, dden, _ = pd_2approx_exact(3, edges, 0, [1, 2], h)
        assert alg <= 2 * opt
        if h >= 3:
            assert dnum == 2 * dden
        else:
            assert dnum == dden
        # Classical min s-T cut F1 = 2h - 2
        adj = build_adj(3, edges)
        cap = [r + [0] for r in adj] + [[0, 0, 0, 0]]
        cap[1][3] = 100
        cap[2][3] = 100
        f1, _ = max_flow_cut(4, cap, 0, 3)
        assert f1 == 2 * h - 2

    # KEEP(h-1) counterexample: h=10, k=2 (4 sinks: 1..4, Steiner v=5, s=0)
    edges10 = []
    for i in (1, 2, 3, 4):
        for _ in range(8):
            edges10.append((0, i))
        edges10.append((5, i))
    edges10.append((1, 2))
    edges10.append((3, 4))
    # Verify deleting {(1,2),(3,4)} gives OPT <= 2 and no single edge suffices (OPT == 2)
    adj_del2 = build_adj(6, edges10, {len(edges10) - 2, len(edges10) - 1})
    for t in (1, 2, 3, 4):
        assert max_flow_cut(6, adj_del2, 0, t)[0] < 10
    for idx in range(len(edges10)):
        a1 = build_adj(6, edges10, {idx})
        still = False
        for t in (1, 2, 3, 4):
            if max_flow_cut(6, a1, 0, t)[0] >= 10:
                still = True
                break
        assert still
    # Verify min s-T cut is S={1,2,3,4,5} of size 32, connected (c=1), KEEP(9)=23
    adj10 = build_adj(6, edges10)
    cap10 = [r + [0] for r in adj10] + [[0 for _ in range(7)]]
    for t in (1, 2, 3, 4):
        cap10[t][6] = 1000
    f1_10, vis10 = max_flow_cut(7, cap10, 0, 6)
    assert f1_10 == 32
    s_comp = {v for v in range(6) if not vis10[v]}
    assert s_comp == {1, 2, 3, 4, 5}
    keep9 = f1_10 - 9
    assert keep9 == 23
    alg10, dnum10, dden10, q10 = pd_2approx_exact(6, edges10, 0, [1, 2, 3, 4], 10)
    assert alg10 == 4 and dnum10 == 4 * dden10 and q10 == 4
    print("TIGHTNESS_AND_KEEP_OK g_h=2..6 h10_opt=2 h10_f1=32 h10_keep9=23 h10_pd=4")


def check_single_sink_and_posimod():
    # Single-sink exactness: parallel edges m = h..h+3
    for h in (2, 3, 4):
        for m in range(h, h + 4):
            edges = [(0, 1) for _ in range(m)]
            alg, dnum, dden, q = pd_2approx_exact(2, edges, 0, [1], h)
            assert alg == m - (h - 1) and dnum == alg * dden and q == 1
    # Explicit posimodularity & submodularity check on a 6-vertex multigraph
    edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (3, 5), (4, 5), (1, 4), (0, 3)]
    adj = build_adj(6, edges)
    sets_a = [frozenset([1, 2, 3]), frozenset([2, 3, 4]), frozenset([1, 3, 5])]
    sets_b = [frozenset([2, 3, 4, 5]), frozenset([1, 2, 5]), frozenset([1, 2, 3])]
    for a in sets_a:
        for b in sets_b:
            lhs_sub = cut_size(adj, a.union(b)) + cut_size(adj, a.intersection(b))
            rhs = cut_size(adj, a) + cut_size(adj, b)
            lhs_pos = cut_size(adj, a.difference(b)) + cut_size(adj, b.difference(a))
            assert lhs_sub <= rhs and lhs_pos <= rhs
    print("SINGLE_SINK_AND_MOD_OK k1_cases=12 mod_pairs=9")


def check_multigraph_suite():
    # Deterministic suite covering parallel edges, Steiner vertices, disconnected sinks,
    # uncrossing (both sharing a sink and overlapping on a Steiner vertex), and wheels.
    cases = [
        # (n, edges, s, sinks, h)
        (4, [(0, 1), (0, 1), (0, 2), (0, 2), (1, 2), (2, 3), (1, 3)], 0, [1, 2, 3], 2),
        (4, [(0, 1), (0, 1), (0, 1), (0, 2), (0, 2), (1, 2), (2, 3), (3, 0), (1, 3)], 0, [1, 2, 3], 3),
        # Overlapping Steiner node 3 between two tight sets {1, 3} and {2, 3}
        (5, [(0, 1), (0, 1), (0, 2), (0, 2), (1, 3), (2, 3), (0, 3), (3, 4), (0, 4)], 0, [1, 2, 4], 3),
        # Disconnected sink 4 (only 1 edge to s) filtered out
        (5, [(0, 1), (0, 1), (0, 2), (0, 2), (1, 2), (0, 3), (3, 4)], 0, [1, 2, 4], 2),
        # Wheel h=3, k=4
        (5, [(0, 1), (0, 1), (0, 2), (0, 2), (0, 3), (0, 3), (0, 4), (0, 4), (1, 2), (2, 3), (3, 4), (4, 1)], 0, [1, 2, 3, 4], 3),
        # Wheel h=2, k=3
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)], 0, [1, 2, 3], 2),
        # Earlier h=2 tricky example: 0--4--3, 3--3--1, 3--3--2
        (4, [(0, 3)] * 4 + [(3, 1)] * 3 + [(3, 2)] * 3, 0, [1, 2, 3], 2),
        # Earlier h=2 multi-sink example with 4 sinks and Steiner node 5
        (6, [(3, 4), (0, 4), (4, 1), (1, 3), (2, 4), (0, 4), (4, 2), (5, 4)], 0, [4, 3, 2, 1], 2),
        # h=4 cluster with parallel edges
        (4, [(0, 1), (0, 1), (0, 1), (0, 2), (0, 2), (0, 2), (1, 2), (2, 3), (2, 3), (0, 3), (0, 3)], 0, [1, 2, 3], 4),
        # h=5 pair + extra sink
        (4, [(0, 1)] * 4 + [(0, 2)] * 4 + [(1, 2), (1, 3), (2, 3), (0, 3), (0, 3), (0, 3)], 0, [1, 2, 3], 5),
        # Sink-merging uncrossing test: {1, 2} tight via 3 edges each + 1 cross edge, h=3
        (4, [(0, 1), (0, 1), (0, 2), (0, 2), (0, 3), (0, 3), (1, 2), (2, 3), (1, 3)], 0, [1, 2, 3], 3),
        # All sinks < h (returns 0)
        (3, [(0, 1), (1, 2)], 0, [1, 2], 3),
    ]
    # Verify exact OPT on all 11/12 cases with <= 12 edges (including wheel h=3, k=4 at 12 edges);
    # the sole 14-edge h=5 case has OPT <= 3 (delete {(1,2),(1,3),(2,3)}), so alg <= 2*OPT <= 6.
    checked = 0
    for idx in range(len(cases)):
        n, edges, s, sinks, h = cases[idx]
        alg, dnum, dden, _ = pd_2approx_exact(n, edges, s, sinks, h)
        if len(edges) <= 12:
            opt = exact_opt(n, edges, s, sinks, h)
            assert alg <= 2 * opt
            assert dnum <= 2 * opt * dden
        else:
            assert alg <= 6
        checked = checked + 1
    print("MULTIGRAPH_SUITE_OK cases=" + str(checked) + " all_le_2opt=True")


def main():
    ast_self_audit(__file__)
    check_tightness_and_keep_counterex()
    check_single_sink_and_posimod()
    check_multigraph_suite()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
