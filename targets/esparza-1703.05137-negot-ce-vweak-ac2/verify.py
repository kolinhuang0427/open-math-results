#!/usr/bin/env python3
"""Exact zero-float verifier for targets/esparza-1703.05137-negot-ce-vweak-ac2.

Checks:
  suite_0_ast_audit           Zero banned float/complex/div/pow/mod/eval AST nodes.
  suite_1_paper_and_gadgets   Counterexamples tiny (lem:1nd), vw_ce (l:vw-oneproc),
                              nfin_bdry (n = n_fin), Fig. 1 (middle & right) from
                              arXiv:1703.05137v4, dead-node / rem:soundequiv case,
                              w-collision Case 2 gadget (Perl-Shiloach pair graph),
                              and dom(z) disjoint from dom(x) M+ transitivity case.
  suite_2_structural_lemmas   Lemmas 1, 2, 3(a)-(f) (domain containment, New in Sub,
                              Sub nesting, No Re-Entry, pairwise disjointness,
                              size sum bound) on 400 rich sound det negotiations.
  suite_3_uac2_0omit_2omit    Theorem E (layered Boolean-matrix-squaring uAC2 for
                              ALL W_E(x), incl. n_fin in B) and Theorem F(1)
                              (2-omitting via Perl-Shiloach pair graph vs brute-force
                              all positional strategies).
  suite_4_very_weak_soundness Theorem F(2) full uAC2 soundness algorithm (rank order,
                              det-soundness, repaired lem:1nd, 1/2-omitting) vs exact
                              BFS deadlock reachability on 400 acyclic very weakly
                              non-det negotiations (sound & unsound, 1-2 non-det
                              procs, hyper-arcs, unreachable nodes).
"""

import ast
import os
import random
import sys


def suite_0_ast_audit():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_names = (
        "fl" + "oat",
        "comp" + "lex",
        "Dec" + "imal",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
    )
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    banned_aug = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and not isinstance(
            node.value, (int, bool, str, bytes, type(None))
        ):
            bad.append(("const", getattr(node, "lineno", 0), repr(node.value)))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", getattr(node, "lineno", 0), node.id))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            bad.append(("binop", getattr(node, "lineno", 0), type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_aug):
            bad.append(("augop", getattr(node, "lineno", 0), type(node.op).__name__))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")
    print("PASS suite_0_ast_audit")


# ---------------------------------------------------------------------------
# Core negotiation representation
#   P       : int (processes 0..P-1)
#   n_init  : int
#   n_fin   : int
#   dom     : list[frozenset[int]] of length n
#   delta   : list[list[dict[int, frozenset[int]]]]
#             delta[u][a_idx][p] = nonempty frozenset of next nodes
#             (for deterministic p, singleton frozenset)
# ---------------------------------------------------------------------------


def make_neg(P, n_init, n_fin, dom, delta):
    return {
        "P": P,
        "n_init": n_init,
        "n_fin": n_fin,
        "dom": [frozenset(d) for d in dom],
        "delta": [
            [{p: frozenset(ts) for p, ts in o.items()} for o in outs]
            for outs in delta
        ],
    }


def det_procs(neg):
    P = neg["P"]
    det = []
    for p in range(P):
        ok = True
        for outs in neg["delta"]:
            for o in outs:
                if p in o and len(o[p]) != 1:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            det.append(p)
    return frozenset(det)


def is_weakly_nondet(neg):
    det = det_procs(neg)
    for d in neg["dom"]:
        if not (d & det):
            return False
    return True


def is_very_weakly_nondet(neg):
    det = det_procs(neg)
    for outs in neg["delta"]:
        for o in outs:
            for p, ts in o.items():
                common = set(det)
                for t in ts:
                    common &= neg["dom"][t]
                if not common:
                    return False
    return True


def all_nodes_enabled_in_some_run(neg):
    P = neg["P"]
    n = len(neg["dom"])
    ni = neg["n_init"]
    nf = neg["n_fin"]
    init = tuple(frozenset([ni]) for _ in range(P))
    seen = {init}
    stack = [init]
    ever = set()
    while stack:
        C = stack.pop()
        for u in range(n):
            if all(u in C[p] for p in neg["dom"][u]):
                ever.add(u)
        if all(nf in C[p] for p in range(P)):
            continue
        for u in range(n):
            if all(u in C[p] for p in neg["dom"][u]):
                for o in neg["delta"][u]:
                    nC = list(C)
                    for p in neg["dom"][u]:
                        nC[p] = o[p]
                    tC = tuple(nC)
                    if tC not in seen:
                        seen.add(tC)
                        stack.append(tC)
    return len(ever) == n


def restrict_to_procs(neg, keep_set):
    keep = frozenset(keep_set)
    n = len(neg["dom"])
    old_nodes = [u for u in range(n) if neg["dom"][u] & keep]
    idx_map = {u: i for i, u in enumerate(old_nodes)}
    p_list = sorted(keep)
    p_map = {p: i for i, p in enumerate(p_list)}
    ndom = [frozenset(p_map[p] for p in (neg["dom"][u] & keep)) for u in old_nodes]
    ndelta = []
    for u in old_nodes:
        outs = []
        for o in neg["delta"][u]:
            no = {}
            for p in neg["dom"][u] & keep:
                no[p_map[p]] = frozenset(idx_map[t] for t in o[p] if t in idx_map)
            outs.append(no)
        ndelta.append(outs)
    return make_neg(
        len(p_list), idx_map[neg["n_init"]], idx_map[neg["n_fin"]], ndom, ndelta
    )


def bool_mat_mul(A, B, m):
    C = [[False] * m for _ in range(m)]
    for i in range(m):
        Ai = A[i]
        Ci = C[i]
        for k in range(m):
            if Ai[k]:
                Bk = B[k]
                for j in range(m):
                    if Bk[j]:
                        Ci[j] = True
    return C


def bool_reach_matrix(adj, m):
    # adj: m x m bool matrix; returns reflexive-transitive closure via squaring
    R = [list(row) for row in adj]
    for i in range(m):
        R[i][i] = True
    step = 1
    while step < m:
        R = bool_mat_mul(R, R, m)
        step = step << 1
    return R


def bool_plus_matrix(adj, m):
    # strict transitive closure (length >= 1)
    R = bool_reach_matrix(adj, m)
    return bool_mat_mul(adj, R, m)


def neg_graph_adj(neg):
    n = len(neg["dom"])
    adj = [[False] * n for _ in range(n)]
    for u in range(n):
        for o in neg["delta"][u]:
            for ts in o.values():
                for v in ts:
                    adj[u][v] = True
    return adj


def restrict_reachable_and_check_acyclic(neg):
    n = len(neg["dom"])
    adj = neg_graph_adj(neg)
    plus = bool_plus_matrix(adj, n)
    for u in range(n):
        if plus[u][u]:
            return False, None
    ni = neg["n_init"]
    reach = [u for u in range(n) if u == ni or plus[ni][u]]
    idx_map = {u: i for i, u in enumerate(reach)}
    assert neg["n_fin"] in idx_map, "n_fin unreachable from n_init"
    ndom = [neg["dom"][u] for u in reach]
    ndelta = [
        [{p: frozenset(idx_map[v] for v in ts) for p, ts in o.items()} for o in neg["delta"][u]]
        for u in reach
    ]
    return True, make_neg(neg["P"], idx_map[ni], idx_map[neg["n_fin"]], ndom, ndelta)


def compute_rank_topo_order(neg):
    # Exact (max, +) matrix squaring simulating the uAC1 topological order
    n = len(neg["dom"])
    ni = neg["n_init"]
    nf = neg["n_fin"]
    NEG_INF = -1
    A = [[NEG_INF] * n for _ in range(n)]
    for u in range(n):
        A[u][u] = 0
        for o in neg["delta"][u]:
            for ts in o.values():
                for v in ts:
                    if A[u][v] < 1:
                        A[u][v] = 1
    step = 1
    while step < n:
        B = [[NEG_INF] * n for _ in range(n)]
        for i in range(n):
            for k in range(n):
                aik = A[i][k]
                if aik == NEG_INF:
                    continue
                for j in range(n):
                    akj = A[k][j]
                    if akj == NEG_INF:
                        continue
                    s = aik + akj
                    if s > B[i][j]:
                        B[i][j] = s
        A = B
        step = step << 1
    ranks = [A[ni][u] for u in range(n)]
    ranks[nf] = n
    # sort by (rank, input index)
    order = sorted(range(n), key=lambda u: (ranks[u], u))
    for u in range(n):
        for o in neg["delta"][u]:
            for ts in o.values():
                for v in ts:
                    assert (ranks[u], u) < (ranks[v], v), "rank order not topological"
    assert order[-1] == nf
    assert order[0] == ni
    # relabel so node index == position in <=_N
    pos = {u: i for i, u in enumerate(order)}
    ndom = [neg["dom"][u] for u in order]
    ndelta = [
        [{p: frozenset(pos[v] for v in ts) for p, ts in o.items()} for o in neg["delta"][u]]
        for u in order
    ]
    return make_neg(neg["P"], pos[ni], pos[nf], ndom, ndelta)


def bfs_is_sound_acyclic(neg):
    # Exact ground-truth soundness check for acyclic negotiations (no deadlocks)
    P = neg["P"]
    n = len(neg["dom"])
    ni = neg["n_init"]
    nf = neg["n_fin"]
    init = tuple(frozenset([ni]) for _ in range(P))
    fin = tuple(frozenset([nf]) for _ in range(P))
    seen = {init}
    stack = [init]
    while stack:
        C = stack.pop()
        if all(nf in C[p] for p in range(P)):
            continue
        enabled = [u for u in range(n) if all(u in C[p] for p in neg["dom"][u])]
        if not enabled:
            return False
        fired = False
        for u in enabled:
            for o in neg["delta"][u]:
                fired = True
                nC = list(C)
                for p in neg["dom"][u]:
                    nC[p] = o[p]
                tC = tuple(nC)
                if tC not in seen:
                    seen.add(tC)
                    stack.append(tC)
        if not fired:
            return False
    return True


def det_step_target(neg, u, a_idx, p):
    ts = neg["delta"][u][a_idx][p]
    assert len(ts) == 1
    return next(iter(ts))


def compute_M_structures(neg):
    # neg is sound, acyclic, deterministic, reachable, topologically sorted with n_fin = n - 1
    P = neg["P"]
    n = len(neg["dom"])
    nf = neg["n_fin"]
    assert nf == n - 1
    # p-graph adjacency for each p
    p_adj = [[[False] * n for _ in range(n)] for _ in range(P)]
    for u in range(n):
        for o in neg["delta"][u]:
            for p, ts in o.items():
                v = next(iter(ts))
                p_adj[p][u][v] = True
    # must[p][s][y] = True iff no p-path from s to n_fin avoiding y
    must = [[[False] * n for _ in range(n)] for _ in range(P)]
    for p in range(P):
        for y in range(n):
            adj_del = [list(row) for row in p_adj[p]]
            for u in range(n):
                adj_del[u][y] = False
                adj_del[y][u] = False
            R = bool_reach_matrix(adj_del, n)
            for s in range(n):
                must[p][s][y] = (s == y) or (not R[s][nf])
    M_ea = [[frozenset() for _ in neg["delta"][e]] for e in range(n)]
    M_e = [frozenset() for _ in range(n)]
    New_ea = [[frozenset() for _ in neg["delta"][e]] for e in range(n)]
    for e in range(n - 1):
        de = neg["dom"][e]
        sets = []
        for a_idx in range(len(neg["delta"][e])):
            s = set()
            for y in range(e + 1, n - 1):
                for p in (neg["dom"][y] & de):
                    t = det_step_target(neg, e, a_idx, p)
                    if must[p][t][y]:
                        s.add(y)
                        break
            fs = frozenset(s)
            M_ea[e][a_idx] = fs
            sets.append(fs)
        inter = set(sets[0])
        for fs in sets[1:]:
            inter.intersection_update(fs)
        M_e[e] = frozenset(inter)
        for a_idx in range(len(neg["delta"][e])):
            New_ea[e][a_idx] = M_ea[e][a_idx] - M_e[e]
    # M^+ via strict transitive closure
    M_mat = [[(v in M_e[u]) for v in range(n)] for u in range(n)]
    M_plus_mat = bool_plus_matrix(M_mat, n)
    M_plus = [frozenset(v for v in range(n) if M_plus_mat[u][v]) for u in range(n)]
    # Sub(e) via Boolean matrix squaring on G \ (M(e) union {n_fin})
    base_adj = neg_graph_adj(neg)
    Sub_e = [frozenset() for _ in range(n)]
    size_e = [1] * n
    for e in range(n - 1):
        stop = M_e[e] | {nf}
        adj_sub = [list(row) for row in base_adj]
        for z in stop:
            for u in range(n):
                adj_sub[u][z] = False
                adj_sub[z][u] = False
        R = bool_reach_matrix(adj_sub, n)
        starts = set()
        for a_idx in range(len(neg["delta"][e])):
            for p in neg["dom"][e]:
                t = det_step_target(neg, e, a_idx, p)
                if t not in stop:
                    starts.add(t)
        sub = set()
        for s in starts:
            for x in range(n):
                if x not in stop and R[s][x]:
                    sub.add(x)
        Sub_e[e] = frozenset(sub)
        size_e[e] = len(sub) + 1
    return {
        "M_ea": M_ea,
        "M_e": M_e,
        "New_ea": New_ea,
        "M_plus": M_plus,
        "Sub_e": Sub_e,
        "size_e": size_e,
        "base_adj": base_adj,
    }


def uac2_compute_WE(neg, st, B):
    n = len(neg["dom"])
    nf = neg["n_fin"]
    M_e = st["M_e"]
    New_ea = st["New_ea"]
    M_plus = st["M_plus"]
    size_e = st["size_e"]
    val = [False] * n
    d = 0
    while True:
        lo = 0 if d == 0 else (1 << (d - 1))
        hi = 1 << d
        if lo >= n:
            break
        # graph H_d on 0..n where vertex n is ACC
        H = [[False] * (n + 1) for _ in range(n + 1)]
        for e in range(n - 1):
            se = size_e[e]
            if not (lo < se <= hi):
                continue
            if e in B:
                continue
            for a_idx in range(len(neg["delta"][e])):
                new_m = New_ea[e][a_idx]
                if new_m & B:
                    continue
                ok = True
                heavy = []
                for y in new_m:
                    if size_e[y] <= lo:
                        if not val[y]:
                            ok = False
                            break
                    else:
                        heavy.append(y)
                if not ok:
                    continue
                assert len(heavy) <= 1, f"more than one heavy child: {heavy}"
                if not heavy:
                    H[e][n] = True
                else:
                    H[e][heavy[0]] = True
        R = bool_reach_matrix(H, n + 1)
        for e in range(n - 1):
            if lo < size_e[e] <= hi:
                val[e] = R[e][n]
        d += 1
    W = [False] * n
    nf_ok = nf not in B
    W[nf] = nf_ok
    for x in range(n - 1):
        if not nf_ok or x in B or not val[x]:
            W[x] = False
        else:
            W[x] = all((y not in B) and val[y] for y in M_plus[x])
    return W, d


def ground_truth_WE(neg, B):
    n = len(neg["dom"])
    nf = neg["n_fin"]
    W = [False] * n
    if nf not in B:
        W[nf] = True
    for e in range(n - 2, -1, -1):
        if e in B:
            continue
        ok = False
        for a_idx in range(len(neg["delta"][e])):
            if all(W[det_step_target(neg, e, a_idx, p)] for p in neg["dom"][e]):
                ok = True
                break
        W[e] = ok
    return W


def build_perl_shiloach_adj(G_adj, n, m, target_n):
    N2 = n * n
    adj2 = [[False] * N2 for _ in range(N2)]
    for u1 in range(n):
        for u2 in range(n):
            if u1 == u2:
                continue
            if u1 == m and u2 == target_n:
                continue
            src = u1 * n + u2
            if u2 == target_n or (u1 != m and u1 < u2):
                for u1p in range(n):
                    if G_adj[u1][u1p] and u1p != u2:
                        adj2[src][u1p * n + u2] = True
            else:
                for u2p in range(n):
                    if G_adj[u2][u2p] and u2p != u1:
                        adj2[src][u1 * n + u2p] = True
    return adj2


def perl_shiloach_disjoint_paths(G_adj, n, x1, m, x2, target_n):
    # Returns True iff there exist vertex-disjoint paths x1 -> m and x2 -> target_n
    # in DAG G_adj (already topologically indexed 0..n-1).
    if x1 == x2:
        return False
    adj2 = build_perl_shiloach_adj(G_adj, n, m, target_n)
    R2 = bool_reach_matrix(adj2, n * n)
    return R2[x1 * n + x2][m * n + target_n]


def perl_shiloach_can_reach_target_set(G_adj, n, m, target_n):
    # Exact same pair graph as build_perl_shiloach_adj, backward reachability to (m, target_n).
    adj2_rev = {}
    for u1 in range(n):
        for u2 in range(n):
            if u1 == u2 or (u1 == m and u2 == target_n):
                continue
            src = u1 * n + u2
            if u2 == target_n or (u1 != m and u1 < u2):
                for u1p in range(n):
                    if G_adj[u1][u1p] and u1p != u2:
                        dst = u1p * n + u2
                        adj2_rev.setdefault(dst, []).append(src)
            else:
                for u2p in range(n):
                    if G_adj[u2][u2p] and u2p != u1:
                        dst = u1 * n + u2p
                        adj2_rev.setdefault(dst, []).append(src)
    tgt = m * n + target_n
    good = {tgt}
    st = [tgt]
    while st:
        cur = st.pop()
        for prev in adj2_rev.get(cur, ()):
            if prev not in good:
                good.add(prev)
                st.append(prev)
    return good


def uac2_2omitting(neg, st, m, a_idx, n_node, b_idx, B):
    n = len(neg["dom"])
    ni = neg["n_init"]
    W, _ = uac2_compute_WE(neg, st, B)
    sigma_max = [[] for _ in range(n)]
    G_adj = [[False] * n for _ in range(n)]
    for x in range(n - 1):
        if x in B:
            continue
        for c_idx in range(len(neg["delta"][x])):
            if all(W[det_step_target(neg, x, c_idx, q)] for q in neg["dom"][x]):
                sigma_max[x].append(c_idx)
                for q in neg["dom"][x]:
                    G_adj[x][det_step_target(neg, x, c_idx, q)] = True
    if a_idx not in sigma_max[m] or b_idx not in sigma_max[n_node]:
        return False
    R = bool_reach_matrix(G_adj, n)
    # Case 1: linear
    if R[ni][m]:
        for q in neg["dom"][m]:
            if R[det_step_target(neg, m, a_idx, q)][n_node]:
                return True
    # Case 2: single branching node v with Perl-Shiloach 2 disjoint paths
    good_pairs = None
    for v in range(n - 1):
        if not R[ni][v]:
            continue
        for c_idx in sigma_max[v]:
            targets = sorted({det_step_target(neg, v, c_idx, q) for q in neg["dom"][v]})
            if len(targets) < 2:
                continue
            if good_pairs is None:
                good_pairs = perl_shiloach_can_reach_target_set(G_adj, n, m, n_node)
            for i in range(len(targets)):
                for j in range(len(targets)):
                    if i == j:
                        continue
                    x1 = targets[i]
                    x2 = targets[j]
                    if (x1 * n + x2) in good_pairs:
                        return True
    return False


def uac2_1omitting(neg, st, m, a_idx, B):
    n = len(neg["dom"])
    ni = neg["n_init"]
    W, _ = uac2_compute_WE(neg, st, B)
    sigma_max = [[] for _ in range(n)]
    G_adj = [[False] * n for _ in range(n)]
    for x in range(n - 1):
        if x in B:
            continue
        for c_idx in range(len(neg["delta"][x])):
            if all(W[det_step_target(neg, x, c_idx, q)] for q in neg["dom"][x]):
                sigma_max[x].append(c_idx)
                for q in neg["dom"][x]:
                    G_adj[x][det_step_target(neg, x, c_idx, q)] = True
    if a_idx not in sigma_max[m]:
        return False
    R = bool_reach_matrix(G_adj, n)
    return R[ni][m]


def uac2_weak_is_sound(neg):
    ok_acyc, neg_r = restrict_reachable_and_check_acyclic(neg)
    if not ok_acyc:
        return False
    neg_t = compute_rank_topo_order(neg_r)
    n = len(neg_t["dom"])
    det = det_procs(neg_t)
    # Check weak non-determinism
    for d in neg_t["dom"]:
        assert d & det, "input is not weakly non-deterministic"
    # Restrict to deterministic processes
    neg_d_raw = restrict_to_procs(neg_t, det)
    if not bfs_is_sound_acyclic(neg_d_raw):
        return False
    # Restrict neg_d_raw to nodes reachable from n_init in G(N_D), preserving <=_N from neg_t
    adj_d = neg_graph_adj(neg_d_raw)
    R_d = bool_reach_matrix(adj_d, n)
    ni_t = neg_t["n_init"]
    nf_t = neg_t["n_fin"]
    reach_d = [u for u in range(n) if R_d[ni_t][u]]
    if nf_t not in reach_d:
        return False
    d_map = {u: i for i, u in enumerate(reach_d)}
    ndom_d = [neg_d_raw["dom"][u] for u in reach_d]
    ndelta_d = [
        [
            {p: frozenset(d_map[v] for v in ts) for p, ts in o.items()}
            for o in neg_d_raw["delta"][u]
        ]
        for u in reach_d
    ]
    neg_d = make_neg(neg_d_raw["P"], d_map[ni_t], d_map[nf_t], ndom_d, ndelta_d)
    # Check repaired Lemma 4.10 for every non-deterministic process p (incl. n_node == n_fin boundary!)
    st = compute_M_structures(neg_d)
    for p in range(neg_t["P"]):
        if p in det:
            continue
        for m in reach_d:
            if m == nf_t or p not in neg_t["dom"][m]:
                continue
            for n_node in reach_d:
                if n_node <= m or p not in neg_t["dom"][n_node]:
                    continue
                for a_idx in range(len(neg_t["delta"][m])):
                    targets_p = neg_t["delta"][m][a_idx][p]
                    if n_node in targets_p:
                        continue
                    B = frozenset(
                        d_map[np]
                        for np in targets_p
                        if m < np < n_node and np in d_map
                    )
                    if n_node == nf_t:
                        if uac2_1omitting(neg_d, st, d_map[m], a_idx, B):
                            return False
                    else:
                        for b_idx in range(len(neg_t["delta"][n_node])):
                            if uac2_2omitting(
                                neg_d, st, d_map[m], a_idx, d_map[n_node], b_idx, B
                            ):
                                return False
    return True


def brute_force_2omitting(neg, m, a_idx, n_node, b_idx, B):
    # Enumerate ALL positional strategies sigma : 0..n-2 -> out_idx
    n = len(neg["dom"])
    nf = neg["n_fin"]
    if nf in B:
        return False
    choices = [range(len(neg["delta"][u])) for u in range(n - 1)]
    # Recursive DFS over sigma (only feasible for small prod |out|)
    def dfs(u, sigma):
        if u == n - 1:
            # check if sigma avoids B and visits both m (using a_idx) and n_node (using b_idx)
            if sigma[m] != a_idx or sigma[n_node] != b_idx:
                return False
            vis = {neg["n_init"]}
            st = [neg["n_init"]]
            while st:
                x = st.pop()
                if x in B:
                    return False
                if x == n - 1:
                    continue
                c = sigma[x]
                for p in neg["dom"][x]:
                    nx = det_step_target(neg, x, c, p)
                    if nx not in vis:
                        vis.add(nx)
                        st.append(nx)
            return (m in vis) and (n_node in vis)
        for c in choices[u]:
            if u == m and c != a_idx:
                continue
            if u == n_node and c != b_idx:
                continue
            sigma[u] = c
            if dfs(u + 1, sigma):
                return True
        return False
    return dfs(0, [0] * (n - 1))


def build_rich_sound_det(rng, P, steps_lo=6, steps_hi=12):
    dom = [set(range(P)), set(range(P))]
    delta = [[{p: {1} for p in range(P)}], []]
    n_fin = 1

    def new_node(d):
        idx = len(dom)
        dom.append(set(d))
        delta.append([])
        return idx

    for _ in range(rng.randint(steps_lo, steps_hi)):
        cands = [u for u in range(len(dom)) if u != n_fin and delta[u]]
        u = rng.choice(cands)
        o = delta[u][rng.randrange(len(delta[u]))]
        du = sorted(dom[u])
        kind = rng.choice(
            ["seq_sub", "par_split", "cross", "choice_dup", "subset_choice", "dag_diamond"]
        )
        if kind == "seq_sub":
            S = set(rng.sample(du, rng.randint(1, len(du))))
            v = new_node(S)
            old_t = {p: set(o[p]) for p in S}
            if rng.randrange(10) < 7:
                w = new_node(S)
                delta[w] = [{p: set(old_t[p]) for p in S}]
                delta[v] = [{p: set(old_t[p]) for p in S}, {p: {w} for p in S}]
            else:
                delta[v] = [{p: set(old_t[p]) for p in S}]
            for p in S:
                o[p] = {v}
        elif kind == "par_split" and len(du) >= 2:
            rng.shuffle(du)
            mid = rng.randint(1, len(du) - 1)
            S1, S2 = set(du[:mid]), set(du[mid:])
            S = S1 | S2
            v1 = new_node(S1)
            v2 = new_node(S2)
            delta[v1] = [{p: set(o[p]) for p in S1}]
            delta[v2] = [{p: set(o[p]) for p in S2}]
            if rng.randrange(10) < 6:
                w = new_node(S)
                delta[w] = [{p: set(o[p]) for p in S}]
                delta[v1] = [{p: {w} for p in S1}]
                delta[v2] = [{p: {w} for p in S2}]
            for p in S1:
                o[p] = {v1}
            for p in S2:
                o[p] = {v2}
        elif kind == "cross" and len(du) >= 4:
            rng.shuffle(du)
            S1, S2, S3, S4 = {du[0]}, {du[1]}, {du[2]}, set(du[3:])
            m12 = new_node(S1 | S2)
            m34 = new_node(S3 | S4)
            m13 = new_node(S1 | S3)
            m24 = new_node(S2 | S4)
            delta[m13] = [{p: set(o[p]) for p in S1 | S3}]
            delta[m24] = [{p: set(o[p]) for p in S2 | S4}]
            o12 = {}
            for p in S1:
                o12[p] = {m13}
            for p in S2:
                o12[p] = {m24}
            delta[m12] = [o12]
            o34 = {}
            for p in S3:
                o34[p] = {m13}
            for p in S4:
                o34[p] = {m24}
            delta[m34] = [o34]
            for p in S1 | S2:
                o[p] = {m12}
            for p in S3 | S4:
                o[p] = {m34}
        elif kind == "choice_dup":
            S = set(rng.sample(du, rng.randint(1, len(du))))
            v = new_node(S)
            delta[v] = [{p: set(o[p]) for p in S}]
            o2 = {p: set(t) for p, t in o.items()}
            for p in S:
                o2[p] = {v}
            delta[u].append(o2)
        elif kind == "subset_choice" and len(du) >= 2:
            S = set(rng.sample(du, rng.randint(2, len(du))))
            v = new_node(S)
            a = new_node(S)
            b = new_node(S)
            w = new_node(S)
            delta[w] = [{p: set(o[p]) for p in S}]
            delta[a] = [{p: {w} for p in S}]
            delta[b] = [{p: {w} for p in S}]
            delta[v] = [{p: {a} for p in S}, {p: {b} for p in S}]
            for p in S:
                o[p] = {v}
        elif kind == "dag_diamond":
            S = set(rng.sample(du, rng.randint(1, len(du))))
            old_t = {p: set(o[p]) for p in S}
            v = new_node(S)
            a = new_node(S)
            b = new_node(S)
            x = new_node(S)
            y = new_node(S)
            delta[x] = [{p: set(old_t[p]) for p in S}]
            delta[y] = [{p: set(old_t[p]) for p in S}]
            delta[a] = [{p: {x} for p in S}, {p: {y} for p in S}]
            delta[b] = [{p: {x} for p in S}, {p: {y} for p in S}]
            delta[v] = [{p: {a} for p in S}, {p: {b} for p in S}]
            for p in S:
                o[p] = {v}

    neg = make_neg(P, 0, n_fin, dom, delta)
    ok, neg_r = restrict_reachable_and_check_acyclic(neg)
    assert ok
    return compute_rank_topo_order(neg_r)


def suite_1_paper_and_gadgets():
    # 0A. Theorem A: 5-node counterexample `tiny` to Lemma lem:1nd (arXiv:1703.05137v4)
    tiny = make_neg(
        3, 0, 4,
        [{0, 1, 2}, {1, 2}, {0, 2}, {0, 1, 2}, {0, 1, 2}],
        [
            [{0: {2}, 1: {1}, 2: {1, 2}}],
            [{1: {3}, 2: {2, 3}}],
            [{0: {3}, 2: {3}}],
            [{0: {4}, 1: {4}, 2: {4}}],
            [],
        ],
    )
    assert is_weakly_nondet(tiny) is True
    assert is_very_weakly_nondet(tiny) is False
    assert det_procs(tiny) == frozenset({0, 1})
    assert all_nodes_enabled_in_some_run(tiny) is True
    assert bfs_is_sound_acyclic(restrict_to_procs(tiny, {0, 1})) is True
    assert bfs_is_sound_acyclic(tiny) is False
    # Exact deadlock reached by (0,0)(2,0): ({3}, {1}, {3})
    assert uac2_weak_is_sound(tiny) is True  # literal lem:1nd (even w/ n=n_fin fix) falsely says sound!
    # Also check unique topological order 0 < 1 < 2 < 3 < 4
    adj_tiny = neg_graph_adj(tiny)
    assert adj_tiny[0][1] and adj_tiny[1][2] and adj_tiny[2][3] and adj_tiny[3][4]
    for u in range(5):
        for v in range(u + 1):
            assert not adj_tiny[u][v]

    # 0B. Theorem B: 5-node counterexample `vw_ce` to Lemma l:vw-oneproc (arXiv:1703.05137v4)
    vw_ce = make_neg(
        4, 0, 4,
        [{0, 1, 2, 3}, {1, 2, 3}, {0, 2, 3}, {0, 1, 2, 3}, {0, 1, 2, 3}],
        [
            [{0: {2}, 1: {1}, 2: {1}, 3: {1, 2}}],
            [{1: {3}, 2: {2, 3}, 3: {2, 3}}],
            [{0: {3}, 2: {3}, 3: {3}}],
            [{0: {4}, 1: {4}, 2: {4}, 3: {4}}],
            [],
        ],
    )
    assert is_weakly_nondet(vw_ce) is True
    assert is_very_weakly_nondet(vw_ce) is False
    assert det_procs(vw_ce) == frozenset({0, 1})
    assert all_nodes_enabled_in_some_run(vw_ce) is True
    assert bfs_is_sound_acyclic(restrict_to_procs(vw_ce, {0, 1})) is True
    assert bfs_is_sound_acyclic(restrict_to_procs(vw_ce, {0, 1, 2})) is True
    assert bfs_is_sound_acyclic(restrict_to_procs(vw_ce, {0, 1, 3})) is False
    assert bfs_is_sound_acyclic(vw_ce) is True  # l:vw-oneproc falsely says unsound!

    # 1. Figure 1 middle of arXiv:1703.05137v4 (weakly non-det, NOT very weakly non-det, sound)
    # p0, p2 det; p1 non-det; n0={0,1,2} -> a:{0:1, 1:{2,3}, 2:1}; n1={0,2} -> b:{0:2, 2:3};
    # n2={0,1} -> c:{0:4, 1:4}; n3={1,2} -> d:{1:4, 2:4}; n4={0,1,2}
    # Note: wait, check exact Fig. 1 middle from 2-preliminaries.tex:
    # d(n0, a, p1) = {n2, n3}, p0->n2, p2->n3; in middle, n1 negotiates who gets resource p1!
    fig1_mid = make_neg(
        3, 0, 4,
        [{0, 1, 2}, {0, 2}, {0, 1}, {1, 2}, {0, 1, 2}],
        [
            [{0: {1}, 1: {2, 3}, 2: {1}}],
            [{0: {2}, 2: {4}}, {0: {4}, 2: {3}}],
            [{0: {4}, 1: {4}}],
            [{1: {4}, 2: {4}}],
            [],
        ],
    )
    assert is_weakly_nondet(fig1_mid)
    assert bfs_is_sound_acyclic(fig1_mid) is True
    assert uac2_weak_is_sound(fig1_mid) is True

    # Make it unsound: n1 result 0 sends p0->n2, p2->n4, n2 sends p1->n4, OK;
    # instead make n1 result 1 send p0->n2, p2->n3 (both try to take p1 -> deadlock after one wins!)
    fig1_mid_bad = make_neg(
        3, 0, 4,
        [{0, 1, 2}, {0, 2}, {0, 1}, {1, 2}, {0, 1, 2}],
        [
            [{0: {1}, 1: {2, 3}, 2: {1}}],
            [{0: {2}, 2: {3}}],
            [{0: {4}, 1: {4}}],
            [{1: {4}, 2: {4}}],
            [],
        ],
    )
    assert bfs_is_sound_acyclic(fig1_mid_bad) is False
    assert uac2_weak_is_sound(fig1_mid_bad) is False

    # 2. Figure 1 right (very weakly non-det, sound)
    fig1_right = make_neg(
        2, 0, 3,
        [{0, 1}, {0}, {0, 1}, {0, 1}],
        [
            [{0: {1}, 1: {2, 3}}],
            [{0: {2}}, {0: {3}}],
            [{0: {3}, 1: {3}}],
            [],
        ],
    )
    assert is_weakly_nondet(fig1_right)
    assert bfs_is_sound_acyclic(fig1_right) is True
    assert uac2_weak_is_sound(fig1_right) is True

    # Unsound version of Fig. 1 right: d(n0, a, p1) = {3} (from 2-preliminaries.tex L160!)
    fig1_right_bad = make_neg(
        2, 0, 3,
        [{0, 1}, {0}, {0, 1}, {0, 1}],
        [
            [{0: {1}, 1: {3}}],
            [{0: {2}}, {0: {3}}],
            [{0: {3}, 1: {3}}],
            [],
        ],
    )
    assert bfs_is_sound_acyclic(fig1_right_bad) is False
    assert uac2_weak_is_sound(fig1_right_bad) is False

    # 3. Unreachable dead node (rem:soundequiv): node 1 is unreachable, self-contained deadlock if kept
    neg_dead = make_neg(
        2, 0, 2,
        [{0, 1}, {0}, {0, 1}],
        [
            [{0: {2}, 1: {2}}],
            [{0: {2}}],
            [],
        ],
    )
    assert bfs_is_sound_acyclic(neg_dead) is True
    assert uac2_weak_is_sound(neg_dead) is True

    # 4. w-collision Case 2 gadget (where naive un-disjoint Case 2 falsely accepts!)
    # n_init=0 ({0,1}) -> v=0 splits x1=1 ({0}), x2=2 ({1}) -> both enter w=3 ({0,1}).
    # w=3 has outcome 0: (0->m=4, 1->fin=6) and outcome 1: (0->fin=6, 1->n=5).
    # m=4 ({0}) -> 6; n=5 ({1}) -> 6.
    # No single strategy can visit BOTH m=4 and n=5!
    w_col = make_neg(
        2, 0, 6,
        [{0, 1}, {0}, {1}, {0, 1}, {0}, {1}, {0, 1}],
        [
            [{0: {1}, 1: {2}}],
            [{0: {3}}],
            [{1: {3}}],
            [{0: {4}, 1: {6}}, {0: {6}, 1: {5}}],
            [{0: {6}}],
            [{1: {6}}],
            [],
        ],
    )
    assert bfs_is_sound_acyclic(w_col) is True
    st_w = compute_M_structures(w_col)
    # Naive check sees 0->1->3->4 and 0->2->3->5, but Perl-Shiloach rejects!
    assert uac2_2omitting(w_col, st_w, 4, 0, 5, 0, frozenset()) is False
    assert brute_force_2omitting(w_col, 4, 0, 5, 0, frozenset()) is False
    # Check that the pair graph specifically rejects (1, 2) -> (4, 5)
    assert perl_shiloach_disjoint_paths(st_w["base_adj"], 7, 1, 4, 2, 5) is False
    assert (1 * 7 + 2) not in perl_shiloach_can_reach_target_set(st_w["base_adj"], 7, 4, 5)

    # 5. M+ transitivity with dom(z) disjoint from dom(x):
    # 0={0,1} -> (0:x=1, 1:y=2); x=1={0} -> y=2={0,1} -> (0:fin=4, 1:z=3); z=3={1} -> fin=4.
    # Here y in M(x), z in M(y), dom(z)={1} disjoint from dom(x)={0}, so z in M+(x) \ M(x).
    # With B = {z}, W_E(x) MUST be False!
    trans_neg = make_neg(
        2, 0, 4,
        [{0, 1}, {0}, {0, 1}, {1}, {0, 1}],
        [
            [{0: {1}, 1: {2}}],
            [{0: {2}}],
            [{0: {4}, 1: {3}}],
            [{1: {4}}],
            [],
        ],
    )
    assert bfs_is_sound_acyclic(trans_neg) is True
    st_t = compute_M_structures(trans_neg)
    assert 2 in st_t["M_e"][1]
    assert 3 not in st_t["M_e"][1]
    assert 3 in st_t["M_plus"][1]
    W_t, _ = uac2_compute_WE(trans_neg, st_t, frozenset([3]))
    assert W_t == ground_truth_WE(trans_neg, frozenset([3]))
    assert W_t[1] is False

    # 6. n_fin in B case
    W_nf, _ = uac2_compute_WE(trans_neg, st_t, frozenset([4]))
    assert W_nf == ground_truth_WE(trans_neg, frozenset([4]))
    assert all(not w for w in W_nf)

    # 7. lem:1nd n = n_fin boundary regression (discovered by suite_4 trial=276):
    # N_D is sound, yet (0, 0) sends p2 to {1} while p0, p1 go to n_fin=2 -> deadlock!
    nfin_bdry = make_neg(
        3, 0, 2,
        [{0, 1, 2}, {1, 2}, {0, 1, 2}],
        [
            [{0: {2}, 1: {2}, 2: {1}}, {0: {2}, 1: {1}, 2: {1, 2}}],
            [{1: {2}, 2: {2}}],
            [],
        ],
    )
    assert is_weakly_nondet(nfin_bdry)
    assert is_very_weakly_nondet(nfin_bdry)
    assert bfs_is_sound_acyclic(nfin_bdry) is False
    assert uac2_weak_is_sound(nfin_bdry) is False

    # 8. Nodes reachable in G(N) only via a non-det edge (unreachable in G(N_D)):
    #    valid, acyclic, sound, very weakly non-det 11-node regression `neg3` (plus unsound variant).
    neg3 = make_neg(
        3, 0, 10,
        [
            {0, 1, 2}, {0, 1, 2}, {0, 1}, {0, 1}, {0, 1}, {0, 1},
            {0, 1}, {0, 1}, {0, 1}, {0, 1, 2}, {0, 1, 2},
        ],
        [
            [{0: {9}, 1: {9}, 2: {1, 9}}],
            [{0: {2}, 1: {3}, 2: {10}}, {0: {10}, 1: {10}, 2: {10}}],
            [{0: {4}, 1: {4}}, {0: {10}, 1: {10}}],
            [{0: {4}, 1: {4}}, {0: {10}, 1: {10}}],
            [{0: {5}, 1: {5}}],
            [{0: {6}, 1: {6}}],
            [{0: {7}, 1: {7}}],
            [{0: {10}, 1: {10}}],
            [{0: {10}, 1: {10}}],
            [{0: {10}, 1: {10}, 2: {10}}],
            [],
        ],
    )
    assert is_very_weakly_nondet(neg3) is True
    assert bfs_is_sound_acyclic(neg3) is True
    assert uac2_weak_is_sound(neg3) is True

    neg3_bad = make_neg(
        3, 0, 10,
        [
            {0, 1, 2}, {0, 1, 2}, {0, 1}, {0, 1}, {0, 1}, {0, 1},
            {0, 1}, {0, 1}, {0, 1}, {0, 1, 2}, {0, 1, 2},
        ],
        [
            [{0: {9}, 1: {9}, 2: {1}}],
            [{0: {2}, 1: {3}, 2: {10}}, {0: {10}, 1: {10}, 2: {10}}],
            [{0: {4}, 1: {4}}, {0: {10}, 1: {10}}],
            [{0: {4}, 1: {4}}, {0: {10}, 1: {10}}],
            [{0: {5}, 1: {5}}],
            [{0: {6}, 1: {6}}],
            [{0: {7}, 1: {7}}],
            [{0: {10}, 1: {10}}],
            [{0: {10}, 1: {10}}],
            [{0: {10}, 1: {10}, 2: {10}}],
            [],
        ],
    )
    assert is_very_weakly_nondet(neg3_bad) is True
    assert bfs_is_sound_acyclic(neg3_bad) is False
    assert uac2_weak_is_sound(neg3_bad) is False

    print("PASS suite_1_paper_and_gadgets")


def suite_2_structural_lemmas():
    rng = random.Random(20261222)
    max_depth_seen = 0
    total_nodes_seen = 0
    for trial in range(400):
        P = rng.randint(2, 7)
        neg = build_rich_sound_det(rng, P, 6, 13)
        n = len(neg["dom"])
        total_nodes_seen += n
        assert bfs_is_sound_acyclic(neg) is True
        st = compute_M_structures(neg)
        M_ea = st["M_ea"]
        M_e = st["M_e"]
        New_ea = st["New_ea"]
        Sub_e = st["Sub_e"]
        size_e = st["size_e"]
        base_adj = st["base_adj"]
        R_all = bool_reach_matrix(base_adj, n)

        # Verify Lemma 2 (Singleton Omitting) directly against ground_truth_WE for (e, a)
        if trial < 80:
            for e in range(n - 1):
                for y in range(e + 1, n - 1):
                    if not (neg["dom"][y] & neg["dom"][e]):
                        continue
                    W_y = ground_truth_WE(neg, frozenset([y]))
                    for a_idx in range(len(neg["delta"][e])):
                        in_M = y in M_ea[e][a_idx]
                        forced = not all(
                            W_y[det_step_target(neg, e, a_idx, p)] for p in neg["dom"][e]
                        )
                        assert in_M == forced, (
                            f"Lemma 2 mismatch trial={trial} e={e} a={a_idx} y={y}"
                        )

        # Verify Lemma 3(a)-(f)
        for e in range(n - 1):
            se = Sub_e[e]
            me = M_e[e]
            # (a) dom(x) <= dom(e) for all x in Sub(e)
            for x in se:
                assert neg["dom"][x].issubset(neg["dom"][e]), "Lemma 3(a) failed"
            # (d) No Re-Entry: no path from v in M(e) to w in Sub(e)
            for v in me:
                for w in se:
                    assert not R_all[v][w], "Lemma 3(d) No Re-Entry failed"
            for a_idx in range(len(neg["delta"][e])):
                new_m = New_ea[e][a_idx]
                sum_sz = 0
                for y in new_m:
                    # (b) y in Sub(e)
                    assert y in se, "Lemma 3(b) failed"
                    assert neg["dom"][y].issubset(neg["dom"][e]), "Lemma 3(b) dom failed"
                    # (c) Sub(y) <= Sub(e)
                    assert Sub_e[y].issubset(se), "Lemma 3(c) failed"
                    sum_sz += size_e[y]
                # (e) pairwise disjointness
                ys = sorted(new_m)
                for i in range(len(ys)):
                    ai = Sub_e[ys[i]] | {ys[i]}
                    for j in range(i + 1, len(ys)):
                        aj = Sub_e[ys[j]] | {ys[j]}
                        assert not (ai & aj), "Lemma 3(e) disjointness failed"
                # (f) size sum bound
                assert sum_sz <= size_e[e] - 1, "Lemma 3(f) sum bound failed"
        # Track max bucket count <= ceil(log2 n) + 1
        _, layers = uac2_compute_WE(neg, st, frozenset())
        if layers > max_depth_seen:
            max_depth_seen = layers
        ceil_log = (n - 1).bit_length()
        assert layers <= ceil_log + 1, f"unexpected layers={layers} for n={n}"
    print(
        f"STATS suite_2: trials=400 total_nodes={total_nodes_seen} max_layers={max_depth_seen}"
    )
    print("PASS suite_2_structural_lemmas")


def suite_3_uac2_0omit_2omit():
    rng = random.Random(170305137)
    # Part A: Theorem 1 on 300 rich sound negotiations x 3 random B each (all x in N!)
    checked_0 = 0
    for _ in range(300):
        P = rng.randint(2, 7)
        neg = build_rich_sound_det(rng, P, 6, 13)
        n = len(neg["dom"])
        st = compute_M_structures(neg)
        for rep in range(3):
            if rep == 0 and n > 2:
                B = frozenset(rng.sample(range(n), rng.randint(0, 2)))
            else:
                k = rng.randint(0, max(0, (n - 2) >> 1))
                B = frozenset(rng.sample(range(1, n - 1), k)) if n > 2 else frozenset()
            W_uac2, _ = uac2_compute_WE(neg, st, B)
            W_true = ground_truth_WE(neg, B)
            assert W_uac2 == W_true, f"Theorem 1 mismatch B={B}"
            checked_0 += 1

    # Part B: Lemma 5 (2-omitting) vs brute-force enumeration of ALL positional strategies
    checked_2 = 0
    yes_2 = 0
    no_2 = 0
    for _ in range(60):
        P = rng.randint(2, 4)
        neg = build_rich_sound_det(rng, P, 4, 7)
        n = len(neg["dom"])
        # Keep brute-force product bounded
        prod = 1
        for u in range(n - 1):
            prod *= len(neg["delta"][u])
        if prod > 256:
            continue
        st = compute_M_structures(neg)
        for _ in range(4):
            if n < 4:
                continue
            m = rng.randint(0, n - 3)
            n_node = rng.randint(m + 1, n - 2)
            a_idx = rng.randrange(len(neg["delta"][m]))
            b_idx = rng.randrange(len(neg["delta"][n_node]))
            B = frozenset(
                rng.sample(range(1, n - 1), rng.randint(0, min(2, n - 3)))
            )
            r_uac2 = uac2_2omitting(neg, st, m, a_idx, n_node, b_idx, B)
            r_bf = brute_force_2omitting(neg, m, a_idx, n_node, b_idx, B)
            assert r_uac2 == r_bf, (
                f"Lemma 5 mismatch m={m} a={a_idx} n={n_node} b={b_idx} B={B} "
                f"uac2={r_uac2} bf={r_bf}"
            )
            checked_2 += 1
            if r_uac2:
                yes_2 += 1
            else:
                no_2 += 1
    assert yes_2 > 0 and no_2 > 0, f"degenerate 2-omit split yes={yes_2} no={no_2}"
    print(f"STATS suite_3: checked_0={checked_0} checked_2={checked_2} (yes={yes_2} no={no_2})")
    print("PASS suite_3_uac2_0omit_2omit")


def make_random_very_weak_neg(rng):
    # Start from a rich sound det negotiation on D deterministic procs,
    # then attach 1 or 2 non-deterministic processes obeying def:very-weak!
    D = rng.randint(2, 4)
    neg_d = build_rich_sound_det(rng, D, 4, 8)
    n = len(neg_d["dom"])
    K = rng.randint(1, 2)
    P = D + K
    dom = [set(d) for d in neg_d["dom"]]
    dom[0].update(range(D, P))
    dom[n - 1].update(range(D, P))
    sound_mode = rng.randrange(10) < 5
    guard = [rng.randrange(D) for _ in range(K)]
    for idx_k in range(K):
        p = D + idx_k
        g = guard[idx_k]
        for u in range(1, n - 1):
            if sound_mode:
                if g in neg_d["dom"][u] and rng.randrange(10) < 7:
                    dom[u].add(p)
            else:
                if rng.randrange(10) < 6:
                    dom[u].add(p)
    delta = [[{q: set(ts) for q, ts in o.items()} for o in outs] for outs in neg_d["delta"]]
    for idx_k in range(K):
        p = D + idx_k
        g = guard[idx_k]
        for u in range(n - 1):
            if p not in dom[u]:
                continue
            if sound_mode and g in neg_d["dom"][u]:
                for o in delta[u]:
                    # Walk g forward until hitting a node containing p (guaranteed to exist since n_fin has p)
                    # Wait: include the FIRST p-node on every g-path from o[g] to n_fin (all guarded by g!)
                    g_tgt = next(iter(o[g]))
                    front = set()
                    st_g = [g_tgt]
                    vis_g = {g_tgt}
                    while st_g:
                        cur = st_g.pop()
                        if p in dom[cur]:
                            front.add(cur)
                            continue
                        for oo in neg_d["delta"][cur]:
                            nx = next(iter(oo[g]))
                            if nx not in vis_g:
                                vis_g.add(nx)
                                st_g.append(nx)
                    # Optionally add extra later nodes containing g (still very weakly non-det!)
                    if rng.randrange(10) < 5:
                        extras = [v for v in range(u + 1, n) if p in dom[v] and g in dom[v]]
                        if extras:
                            front.add(rng.choice(extras))
                    o[p] = front
            else:
                q_cands = []
                for q in range(D):
                    vs = [v for v in range(u + 1, n) if p in dom[v] and q in dom[v]]
                    if vs:
                        q_cands.append((q, vs))
                if not q_cands:
                    q_cands = [(0, [n - 1])]
                for o in delta[u]:
                    q, vs = rng.choice(q_cands)
                    k = rng.randint(1, min(3, len(vs)))
                    o[p] = set(rng.sample(vs, k))
    # Optionally add an unreachable dead node
    if rng.randrange(10) < 2:
        dom.append({0})
        delta.append([{0: {n - 1}}])
    # Optionally add a node reachable in G(N) ONLY via a non-deterministic edge
    # (unreachable in G(N_D)) with a branching gadget to stress N_D^reach restriction!
    if rng.randrange(10) < 3 and K >= 1 and D >= 2:
        p_nd = D
        g0 = 0
        g1 = 1
        # Ensure node 0 contains p_nd, g0, g1 and has an outcome
        if p_nd in dom[0] and g0 in dom[0] and g1 in dom[0] and delta[0]:
            x0 = len(dom)
            dom.append({g0, g1, p_nd})
            x1 = x0 + 1
            dom.append({g0, g1})
            x2 = x0 + 2
            dom.append({g0, g1})
            x3 = x0 + 3
            dom.append({g0, g1})
            x4 = x0 + 4
            dom.append({g0, g1})
            delta.append([
                {g0: {x1}, g1: {x2}, p_nd: {n - 1}},
                {g0: {n - 1}, g1: {n - 1}, p_nd: {n - 1}},
            ])
            delta.append([{g0: {x3}, g1: {x3}}, {g0: {n - 1}, g1: {n - 1}}])
            delta.append([{g0: {x3}, g1: {x3}}, {g0: {n - 1}, g1: {n - 1}}])
            delta.append([{g0: {x4}, g1: {x4}}])
            delta.append([{g0: {n - 1}, g1: {n - 1}}])
            # Attach x0 only to non-det process p_nd on outcome 0 of node 0
            old_t = set(delta[0][0][p_nd])
            old_t.add(x0)
            delta[0][0][p_nd] = old_t
    return make_neg(P, 0, n - 1, dom, delta)


def suite_4_very_weak_soundness():
    rng = random.Random(20180116)
    sound_cnt = 0
    unsound_cnt = 0
    checked = 0
    for trial in range(400):
        neg = make_random_very_weak_neg(rng)
        if not is_very_weakly_nondet(neg):
            continue
        checked += 1
        r_uac2 = uac2_weak_is_sound(neg)
        r_bfs = bfs_is_sound_acyclic(neg)
        assert r_uac2 == r_bfs, (
            f"Theorem F(2) mismatch trial={trial} uac2={r_uac2} bfs={r_bfs}"
        )
        if r_uac2:
            sound_cnt += 1
        else:
            unsound_cnt += 1
    assert sound_cnt > 50 and unsound_cnt > 50, (
        f"unbalanced split checked={checked} sound={sound_cnt} unsound={unsound_cnt}"
    )
    print(f"STATS suite_4: checked={checked} sound={sound_cnt} unsound={unsound_cnt}")
    print("PASS suite_4_very_weak_soundness")


def main():
    suite_0_ast_audit()
    suite_1_paper_and_gadgets()
    suite_2_structural_lemmas()
    suite_3_uac2_0omit_2omit()
    suite_4_very_weak_soundness()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
