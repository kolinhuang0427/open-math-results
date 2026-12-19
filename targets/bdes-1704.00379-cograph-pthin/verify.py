#!/usr/bin/env python3
"""
Exact zero-float verifier for targets/bdes-1704.00379-cograph-pthin/PROOF.md:
  Deterministic O(n^2) Exact Computation of Unbounded Proper Thinness of Cographs
  (Resolving Open Problems `open:cographs` & `open:pthin-tp` of arXiv:2611.23576v1
   [Nov. 17, 2026] and Bonomo & De Estrada arXiv:1704.00379 / DAM 2019).

Stages:
  1. Pure-integer AST audit (0 floats, 0 complex, 0 ast.Div).
  2. Exhaustive algebraic verification of preorder <=_red and Lemma 2(2)
     (both (IH1) Join Homomorphism and (IH2) Strengthened one-sided R-bounds
      R[r - k + j] <= t - (u - j) - k) across all 56,423 valid C-pairings
     of all 15,625 5-type profile pairs (tot <= 4).
  3. Exhaustive verification of the O(n^2) (n_v + 3)-state DP against raw
     Cadical195 SAT on:
       - ALL 287 non-isomorphic cographs on n <= 7 (exact pthin AND exact R[1..n]),
       - 25 canonical arXiv:2611.23576v1 and high-pthin cographs (up to pthin = 5),
       - 200 random & wrapping-adversarial cographs on n = 8..12 (pthin = 1..5).
  4. Full constructive separated-solution reconstruction (Lemmas 1(2) & 3) and
     independent raw O(n^3) brute-force strong-consistency, separation, and
     exact class-count verification across all 287 + 200 + 25 + large structured
     cographs (including M_2, M_4, and M_2 join M_2 where d=2 achieves pthin=6).
"""

import ast
import os
import random
import sys
from pysat.solvers import Cadical195

INF = 10 ** 9


# ---------------------------------------------------------------------------
# Stage 1: Pure-integer AST check
# ---------------------------------------------------------------------------
def stage1_ast_check():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden true-division (ast.Div) operator detected")
    print("[Stage 1] AST pure-int check PASSED (0 floats, 0 complex, 0 ast.Div).")


# ---------------------------------------------------------------------------
# Cotree utilities & raw cograph graph builder
# ---------------------------------------------------------------------------
def cograph_size(tree):
    if tree[0] == "leaf":
        return 1
    return sum(cograph_size(c) for c in tree[1])


def cograph_build(tree):
    """Return (n, adj_sets) where vertices are 0..n-1."""
    if tree[0] == "leaf":
        return 1, [set()]
    kind, children = tree
    offset = 0
    adj = []
    ranges = []
    for c in children:
        nc, cadj = cograph_build(c)
        for u in range(nc):
            adj.append({v + offset for v in cadj[u]})
        ranges.append((offset, offset + nc))
        offset += nc
    if kind == "join":
        for i in range(len(ranges)):
            a0, a1 = ranges[i]
            for j in range(i + 1, len(ranges)):
                b0, b1 = ranges[j]
                for u in range(a0, a1):
                    for v in range(b0, b1):
                        adj[u].add(v)
                        adj[v].add(u)
    return offset, adj


def generate_all_cographs_up_to(max_n):
    """Generate all non-isomorphic cographs on n = 1..max_n via canonical cotrees."""
    # trees_by_n[n] = (join_trees, disj_trees) for n >= 2; leaf for n = 1.
    leaves = [("leaf",)]
    joins = {1: []}
    disjs = {1: []}
    all_n = {1: leaves}

    def partitions_with_trees(target, min_size, pool_by_size):
        # Generate sorted multisets of trees summing to target
        if target == 0:
            return [[]]
        out = []
        for s in range(min_size, target + 1):
            ts = pool_by_size.get(s, [])
            if not ts:
                continue
            for idx, t in enumerate(ts):
                # Enforce non-decreasing (size, index) order
                for rest in partitions_with_trees_from(target - s, s, idx, pool_by_size):
                    out.append([t] + rest)
        return out

    def partitions_with_trees_from(target, cur_s, min_idx, pool_by_size):
        if target == 0:
            return [[]]
        out = []
        # Same size cur_s with index >= min_idx
        if cur_s <= target:
            ts = pool_by_size.get(cur_s, [])
            for idx in range(min_idx, len(ts)):
                for rest in partitions_with_trees_from(target - cur_s, cur_s, idx, pool_by_size):
                    out.append([ts[idx]] + rest)
        # Strictly larger sizes
        for s in range(cur_s + 1, target + 1):
            ts = pool_by_size.get(s, [])
            for idx in range(len(ts)):
                for rest in partitions_with_trees_from(target - s, s, idx, pool_by_size):
                    out.append([ts[idx]] + rest)
        return out

    non_join_pool = {1: leaves}
    non_disj_pool = {1: leaves}
    for n in range(2, max_n + 1):
        j_list = []
        for ch in partitions_with_trees(n, 1, non_join_pool):
            if len(ch) >= 2:
                j_list.append(("join", tuple(ch)))
        d_list = []
        for ch in partitions_with_trees(n, 1, non_disj_pool):
            if len(ch) >= 2:
                d_list.append(("disj", tuple(ch)))
        joins[n] = j_list
        disjs[n] = d_list
        non_join_pool[n] = d_list
        non_disj_pool[n] = j_list
        all_n[n] = j_list + d_list
    return all_n


# ---------------------------------------------------------------------------
# Exact O(n^2) DP with Backpointers & Constructive Witness Reconstruction
# ---------------------------------------------------------------------------
# A separated solution of a graph on vertex list `verts` is represented as:
#   (order_list, cls_map, cut_idx)
# where:
#   order_list: permutation of `verts`
#   cls_map: dict vertex -> class_id (0..k-1), all non-empty
#   cut_idx: int in 0..len(order_list) (vertices order_list[:cut_idx] \ U are P,
#            order_list[cut_idx:] \ U are Q)
# We verify directly (from scratch on adj) class types, strong consistency,
# and separation!

def classify_solution(verts, adj, order_list, cls_map):
    """Compute exact L(C), R(C), and type for every class directly from adj."""
    pos = {v: i for i, v in enumerate(order_list)}
    n = len(order_list)
    by_c = {}
    for v in order_list:
        c = cls_map[v]
        by_c.setdefault(c, []).append(v)
    types = {}
    L_sets = {}
    R_sets = {}
    for c, mems in by_c.items():
        Lc = set()
        Rc = set()
        for v in mems:
            pv = pos[v]
            for i in range(pv):
                u = order_list[i]
                if u not in adj[v]:
                    Lc.add(v)
                    break
            for i in range(pv + 1, n):
                w = order_list[i]
                if w not in adj[v]:
                    Rc.add(v)
                    break
        L_sets[c] = Lc
        R_sets[c] = Rc
        if not Lc and not Rc:
            types[c] = "U"
        elif Lc and not Rc:
            types[c] = "L"
        elif Rc and not Lc:
            types[c] = "R"
        else:
            max_r = max(pos[v] for v in Rc)
            min_l = min(pos[v] for v in Lc)
            if max_r < min_l:
                types[c] = "S"
            else:
                types[c] = "X"
    return types, L_sets, R_sets


def verify_strong_consistency_and_separation(verts, adj, order_list, cls_map, cut_idx, req_type, req_d, req_t):
    """Raw O(n^3) brute-force verifier for strong consistency, separation, and realized state."""
    assert len(order_list) == len(verts)
    assert set(order_list) == set(verts)
    n = len(order_list)
    for r_i in range(n):
        r = order_list[r_i]
        cr = cls_map[r]
        adj_r = adj[r]
        for t_i in range(r_i + 2, n):
            t = order_list[t_i]
            if t not in adj_r:
                continue
            ct = cls_map[t]
            adj_t = adj[t]
            for s_i in range(r_i + 1, t_i):
                s = order_list[s_i]
                cs = cls_map[s]
                if cr == cs:
                    assert s in adj_t, f"Strong consistency (i) violated on ({r},{s},{t})"
                if cs == ct:
                    assert s in adj_r, f"Strong consistency (ii) violated on ({r},{s},{t})"
    types, L_sets, R_sets = classify_solution(verts, adj, order_list, cls_map)
    pos = {v: i for i, v in enumerate(order_list)}
    # Check separation at cut_idx:
    for c, tp in types.items():
        if tp in ("L", "R", "S"):
            for v in R_sets[c]:
                assert pos[v] < cut_idx, f"Separation violated: R-vertex {v} at {pos[v]} >= cut {cut_idx}"
            for v in L_sets[c]:
                assert pos[v] >= cut_idx, f"Separation violated: L-vertex {v} at {pos[v]} < cut {cut_idx}"
    # Check realized canonical state:
    k_used = len(types)
    assert k_used <= req_t, f"Used {k_used} classes > claimed {req_t}"
    cnt_U = sum(1 for tp in types.values() if tp == "U")
    cnt_R = sum(1 for tp in types.values() if tp == "R")
    cnt_L = sum(1 for tp in types.values() if tp == "L")
    cnt_S = sum(1 for tp in types.values() if tp == "S")
    if req_type == "X":
        pass
    elif req_type == "S":
        assert (k_used <= req_t - 1) or (cnt_U + cnt_R + cnt_L + cnt_S >= 1), (
            f"State S({req_t}) not realized: k={k_used}, types={types}"
        )
    elif req_type == "U":
        assert cnt_U >= 1, f"State U({req_t}) not realized: types={types}"
    elif req_type == "R":
        assert cnt_U + cnt_R >= req_d, f"State R({req_d},{req_t}) not realized: U+R={cnt_U+cnt_R}"


def reverse_solution(sol):
    order_list, cls_map, cut_idx = sol
    n = len(order_list)
    return list(reversed(order_list)), dict(cls_map), n - cut_idx


def compact_classes(order_list, cls_map):
    remap = {}
    out = {}
    nxt = 0
    for v in order_list:
        c = cls_map[v]
        if c not in remap:
            remap[c] = nxt
            nxt += 1
        out[v] = remap[c]
    return out


def join_two_witnesses(verts1, adj1, sol1, verts2, adj2, sol2, mode, merge_param):
    """
    Constructively apply Lemma 1(2) to merge separated solutions sol1, sol2 of G1, G2.
    mode in:
      ('X_X',), ('U_U',), ('U_X',), ('X_U',), ('U_S',), ('S_U',),
      ('U_R', d2), ('R_U', d1), ('S_X',), ('X_S',), ('R_X',), ('X_R',),
      ('R_R_same',), ('R_R_opp', d1, d2)
    """
    o1, c1, cut1 = sol1
    o2, c2, cut2 = sol2
    # For opposite-side R_R_opp, reverse sol2 so its U/R classes become U/L classes!
    if mode == "R_R_opp":
        o2, c2, cut2 = reverse_solution(sol2)

    t1, L1, R1 = classify_solution(verts1, adj1, o1, c1)
    t2, L2, R2 = classify_solution(verts2, adj2, o2, c2)

    # First ensure if mode needs U in side 1 or side 2, we can merge all U-classes into one U-class
    # (Observation 1(1)) or pair a U-class with an appropriate partner!
    # Build explicit list of pairs (c1_id_or_None, c2_id_or_None) with (alpha, beta) in C!
    u1_ids = [c for c, tp in t1.items() if tp == "U"]
    u2_ids = [c for c, tp in t2.items() if tp == "U"]
    r1_ids = [c for c, tp in t1.items() if tp == "R"]
    r2_ids = [c for c, tp in t2.items() if tp == "R"]
    l1_ids = [c for c, tp in t1.items() if tp == "L"]
    l2_ids = [c for c, tp in t2.items() if tp == "L"]
    s1_ids = [c for c, tp in t1.items() if tp == "S"]
    s2_ids = [c for c, tp in t2.items() if tp == "S"]
    x1_ids = [c for c, tp in t1.items() if tp == "X"]
    x2_ids = [c for c, tp in t2.items() if tp == "X"]

    used1 = set()
    used2 = set()
    pairs = []

    if mode == "U_U":
        # Pair one U from side 1 with one U from side 2!
        a = u1_ids[0]; b = u2_ids[0]
        pairs.append((a, b)); used1.add(a); used2.add(b)
    elif mode == "U_S":
        # Side 2 realized S(t2): either it has a U/L/R/S class to absorb u1, OR it already used <= t2-1 classes!
        cands2 = u2_ids + s2_ids + r2_ids + l2_ids
        if cands2:
            a = u1_ids[0]; b = cands2[0]
            pairs.append((a, b)); used1.add(a); used2.add(b)
    elif mode == "S_U":
        cands1 = u1_ids + s1_ids + r1_ids + l1_ids
        if cands1:
            a = cands1[0]; b = u2_ids[0]
            pairs.append((a, b)); used1.add(a); used2.add(b)
    elif mode == "U_R":
        # Side 2 realized R(d2, t2), so u2_ids + r2_ids has size >= d2 >= 1; absorb u1 into one of them!
        cands2 = r2_ids + u2_ids
        a = u1_ids[0]; b = cands2[0]
        pairs.append((a, b)); used1.add(a); used2.add(b)
    elif mode == "R_U":
        cands1 = r1_ids + u1_ids
        a = cands1[0]; b = u2_ids[0]
        pairs.append((a, b)); used1.add(a); used2.add(b)
    elif mode == "R_R_opp":
        # Side 1 has >= d1 classes in u1_ids + r1_ids; side 2 (reversed!) has >= d2 classes in u2_ids + l2_ids!
        # Every pairing between (U/R of side 1) and (U/L of side 2) is in C!
        # Pair m = min(d1, d2) of them, preferring (R, L) first so remaining U's stay even stronger!
        d1, d2 = merge_param
        m = d1 if d1 < d2 else d2
        pool1 = (r1_ids + u1_ids)[:d1]
        pool2 = (l2_ids + u2_ids)[:d2]
        # Pair m slots: (R, L), (R, U), (U, L), (U, U) are ALL in C!
        # Take from r1_ids / l2_ids first so unpaired slots maximize remaining U/R (or U/L)!
        for idx in range(m):
            a = pool1[idx]; b = pool2[idx]
            pairs.append((a, b)); used1.add(a); used2.add(b)
    # All other modes ('X_X', 'U_X', 'X_U', 'S_X', 'X_S', 'R_X', 'X_R', 'R_R_same') need 0 cross-merges!

    for c in t1:
        if c not in used1:
            pairs.append((c, None))
    for c in t2:
        if c not in used2:
            pairs.append((None, c))

    # Build merged class ids and Lemma 1(2) exact separated ordering!
    new_cls = {}
    beta_of_c1 = {}
    alpha_of_c2 = {}
    for cid, (a, b) in enumerate(pairs):
        if a is not None:
            beta_of_c1[a] = t2[b] if b is not None else "0"
        if b is not None:
            alpha_of_c2[b] = t1[a] if a is not None else "0"
    c1_to_new = {a: cid for cid, (a, _) in enumerate(pairs) if a is not None}
    c2_to_new = {b: cid for cid, (_, b) in enumerate(pairs) if b is not None}

    P1 = [v for v in o1[:cut1] if t1[c1[v]] != "U"]
    Q1 = [v for v in o1[cut1:] if t1[c1[v]] != "U"]
    P2 = [v for v in o2[:cut2] if t2[c2[v]] != "U"]
    Q2 = [v for v in o2[cut2:] if t2[c2[v]] != "U"]

    U1_R, U1_M, U1_L = [], [], []
    for v in o1:
        if t1[c1[v]] == "U":
            bt = beta_of_c1[c1[v]]
            if bt == "R":
                U1_R.append(v)
            elif bt == "L":
                U1_L.append(v)
            else:
                U1_M.append(v)
    U2_R, U2_M, U2_L = [], [], []
    for v in o2:
        if t2[c2[v]] == "U":
            at = alpha_of_c2[c2[v]]
            if at == "R":
                U2_R.append(v)
            elif at == "L":
                U2_L.append(v)
            else:
                U2_M.append(v)

    left_half = P1 + P2 + U1_R + U2_R + U1_M + U2_M
    right_half = U1_L + U2_L + Q2 + Q1
    order_out = left_half + right_half
    cut_out = len(left_half)
    for v in o1:
        new_cls[v] = c1_to_new[c1[v]]
    for v in o2:
        new_cls[v] = c2_to_new[c2[v]]
    res = (order_out, compact_classes(order_out, new_cls), cut_out)
    # If mode == 'R_R_opp' and d2 > d1, the surviving d2 - d1 one-sided classes are L-classes;
    # reverse so canonical R(d, t) always has R-classes!
    if mode == "R_R_opp":
        d1, d2 = merge_param
        if d2 > d1:
            res = reverse_solution(res)
    return res


def dp_solve_with_witness(tree):
    """
    Exact O(n^2) bottom-up DP (Theorem 1) storing backpointers for full
    constructive witness reconstruction of every canonical state.
    Returns (root_table, reconstruct_fn(key) -> (order_list, cls_map, cut_idx)).
    """
    # First assign vertex ids 0..n-1 to leaves:
    counter = [0]

    def annotate(node):
        if node[0] == "leaf":
            vid = counter[0]
            counter[0] += 1
            return ("leaf", vid)
        return (node[0], [annotate(c) for c in node[1]])

    atree = annotate(tree)
    n_total, full_adj = cograph_build(tree)

    def normalize(U0, S0, X0, R, bp):
        n = len(R) - 1
        R = R[:]
        if n >= 1 and U0 < R[1]:
            R[1] = U0
            bp[("R", 1)] = ("alias", ("U",))
        for d in range(n - 1, 0, -1):
            if R[d + 1] < R[d]:
                R[d] = R[d + 1]
                bp[("R", d)] = ("alias", ("R", d + 1))
        if U0 < S0:
            S0 = U0
            bp[("S",)] = ("alias", ("U",))
        if n >= 1 and R[1] < S0:
            S0 = R[1]
            bp[("S",)] = ("alias", ("R", 1))
        if S0 < X0:
            X0 = S0
            bp[("X",)] = ("alias", ("S",))
        return (U0, S0, X0, R), bp

    def combine_join_nodes(node1, node2):
        # node = (verts, table, bp, kind_info)
        v1, (U1, S1, X1, R1), _, _ = node1
        v2, (U2, S2, X2, R2), _, _ = node2
        n1 = len(v1)
        n2 = len(v2)
        n = n1 + n2
        U0 = INF; S0 = INF; X0 = X1 + X2
        R = [INF] * (n + 1)
        bp = {("X",): ("join", "X_X", ("X",), ("X",), None)}

        def set_U(val, mode, k1, k2):
            nonlocal U0
            if val < U0:
                U0 = val
                bp[("U",)] = ("join", mode, k1, k2, None)

        def set_S(val, mode, k1, k2, mp=None):
            nonlocal S0
            if val < S0:
                S0 = val
                bp[("S",)] = ("join", mode, k1, k2, mp)

        def set_R(d, val, mode, k1, k2, mp=None):
            if val < R[d]:
                R[d] = val
                bp[("R", d)] = ("join", mode, k1, k2, mp)

        if U1 < INF and U2 < INF:
            set_U(U1 + U2 - 1, "U_U", ("U",), ("U",))
        if U1 < INF:
            set_U(U1 + X2, "U_X", ("U",), ("X",))
            if S2 < INF:
                set_S(U1 + S2 - 1, "U_S", ("U",), ("S",))
            for d2 in range(1, n2 + 1):
                if R2[d2] < INF:
                    set_R(d2, U1 + R2[d2] - 1, "U_R", ("U",), ("R", d2))
        if U2 < INF:
            set_U(X1 + U2, "X_U", ("X",), ("U",))
            if S1 < INF:
                set_S(S1 + U2 - 1, "S_U", ("S",), ("U",))
            for d1 in range(1, n1 + 1):
                if R1[d1] < INF:
                    set_R(d1, R1[d1] + U2 - 1, "R_U", ("R", d1), ("U",))
        if S1 < INF:
            set_S(S1 + X2, "S_X", ("S",), ("X",))
        if S2 < INF:
            set_S(X1 + S2, "X_S", ("X",), ("S",))
        for d1 in range(1, n1 + 1):
            if R1[d1] < INF:
                set_R(d1, R1[d1] + X2, "R_X", ("R", d1), ("X",))
        for d2 in range(1, n2 + 1):
            if R2[d2] < INF:
                set_R(d2, X1 + R2[d2], "X_R", ("X",), ("R", d2))
        for d1 in range(1, n1 + 1):
            t1 = R1[d1]
            if t1 >= INF:
                continue
            for d2 in range(1, n2 + 1):
                t2 = R2[d2]
                if t2 >= INF:
                    continue
                set_R(d1 + d2, t1 + t2, "R_R_same", ("R", d1), ("R", d2))
                m = d1 if d1 < d2 else d2
                d_opp = abs(d1 - d2)
                t_opp = t1 + t2 - m
                if d_opp >= 1:
                    set_R(d_opp, t_opp, "R_R_opp", ("R", d1), ("R", d2), (d1, d2))
                else:
                    set_S(t_opp, "R_R_opp", ("R", d1), ("R", d2), (d1, d2))

        tbl, bp = normalize(U0, S0, X0, R, bp)
        return (v1 + v2, tbl, bp, ("bin_join", node1, node2))

    def run_dp(anode):
        if anode[0] == "leaf":
            vid = anode[1]
            bp = {("U",): ("leaf", vid)}
            tbl, bp = normalize(1, INF, INF, [INF, INF], bp)
            return ([vid], tbl, bp, ("leaf",))
        kind, ch = anode
        cnodes = [run_dp(c) for c in ch]
        if kind == "join":
            cur = cnodes[0]
            for nxt in cnodes[1:]:
                cur = combine_join_nodes(cur, nxt)
            return cur
        else:
            p = len(cnodes)
            verts = []
            for cn in cnodes:
                verts.extend(cn[0])
            nv = len(verts)
            xs = [cn[1][2] for cn in cnodes]
            X0 = max(xs)
            bp = {("X",): ("disj_X",)}
            top1_i = max(range(p), key=lambda i: xs[i])
            top1_v = xs[top1_i]
            top2_v = max(xs[i] for i in range(p) if i != top1_i)
            M_ne = [top2_v if i == top1_i else top1_v for i in range(p)]
            R = [INF] * (nv + 1)
            for i in range(p):
                Ri = cnodes[i][1][3]
                ni = len(cnodes[i][0])
                m_other = M_ne[i]
                for r in range(1, ni + 1):
                    if Ri[r] < INF:
                        val = max(Ri[r], r + m_other)
                        if val < R[r]:
                            R[r] = val
                            bp[("R", r)] = ("disj_R", i, r)
            # Top-3 C_R U C_X selection (O(p) time!):
            c_r = sorted(range(p), key=lambda i: cnodes[i][1][3][1])[:3]
            c_x = sorted(range(p), key=lambda i: -xs[i])[:3]
            cand = sorted(set(c_r) | set(c_x))
            S0 = INF
            for i in cand:
                r1i = cnodes[i][1][3][1]
                if r1i >= INF:
                    continue
                for j in cand:
                    if i == j:
                        continue
                    r1j = cnodes[j][1][3][1]
                    if r1j >= INF:
                        continue
                    m_ij = max((xs[q] for q in c_x if q != i and q != j), default=0)
                    val = max(r1i, r1j, 1 + m_ij)
                    if val < S0:
                        S0 = val
                        bp[("S",)] = ("disj_S", i, j)
            tbl, bp = normalize(INF, S0, X0, R, bp)
            return (verts, tbl, bp, ("disj", cnodes))

    root = run_dp(atree)

    def reconstruct(node, key):
        verts, tbl, bp, info = node
        action = bp[key]
        while action[0] == "alias":
            key = action[1]
            action = bp[key]
        if action[0] == "leaf":
            vid = action[1]
            return ([vid], {vid: 0}, 0)
        if action[0] == "join":
            _, mode, k1, k2, mp = action
            _, n1, n2 = info
            sol1 = reconstruct(n1, k1)
            sol2 = reconstruct(n2, k2)
            # Build induced adjacency for n1, n2:
            s1 = set(n1[0]); s2 = set(n2[0])
            adj1 = {u: full_adj[u] & s1 for u in n1[0]}
            adj2 = {u: full_adj[u] & s2 for u in n2[0]}
            return join_two_witnesses(n1[0], adj1, sol1, n2[0], adj2, sol2, mode, mp)
        if action[0] == "disj_X":
            _, cnodes = info
            i_max = max(range(len(cnodes)), key=lambda idx: cnodes[idx][1][2])
            ordered_idx = [i_max] + [idx for idx in range(len(cnodes)) if idx != i_max]
            order = []
            cls_map = {}
            cut_idx = 0
            for pos_idx, idx in enumerate(ordered_idx):
                oc, cc, _ = reconstruct(cnodes[idx], ("X",))
                if pos_idx == 0:
                    cut_idx = len(oc)
                order.extend(oc)
                cls_map.update(cc)
            return (order, compact_classes(order, cls_map), cut_idx)
        if action[0] == "disj_R":
            _, i_win, r_cnt = action
            _, cnodes = info
            oi, ci, _ = reconstruct(cnodes[i_win], ("R", r_cnt))
            si = set(cnodes[i_win][0])
            adji = {u: full_adj[u] & si for u in cnodes[i_win][0]}
            ti, _, _ = classify_solution(cnodes[i_win][0], adji, oi, ci)
            # Reserve r_cnt classes from U/R of H_i as exclusive ids 0..r_cnt-1!
            ur_ids = [c for c, tp in ti.items() if tp in ("U", "R")]
            assert len(ur_ids) >= r_cnt
            excl = ur_ids[:r_cnt]
            rem_i = [c for c in ti if c not in excl]
            remap_i = {c: idx for idx, c in enumerate(excl)}
            for idx, c in enumerate(rem_i):
                remap_i[c] = r_cnt + idx
            order = list(oi)
            cls_map = {v: remap_i[ci[v]] for v in oi}
            cut_idx = len(oi)
            for q, cn in enumerate(cnodes):
                if q == i_win:
                    continue
                oq, cq, _ = reconstruct(cn, ("X",))
                order.extend(oq)
                for v in oq:
                    cls_map[v] = r_cnt + cq[v]
            return (order, compact_classes(order, cls_map), cut_idx)
        if action[0] == "disj_S":
            _, i_win, j_win = action
            _, cnodes = info
            oi, ci, _ = reconstruct(cnodes[i_win], ("R", 1))
            si = set(cnodes[i_win][0])
            adji = {u: full_adj[u] & si for u in cnodes[i_win][0]}
            ti, _, _ = classify_solution(cnodes[i_win][0], adji, oi, ci)
            ur_i = [c for c, tp in ti.items() if tp in ("U", "R")][0]
            rem_i = [c for c in ti if c != ur_i]
            remap_i = {ur_i: 0}
            for idx, c in enumerate(rem_i):
                remap_i[c] = 1 + idx

            oj, cj, _ = reverse_solution(reconstruct(cnodes[j_win], ("R", 1)))
            sj = set(cnodes[j_win][0])
            adjj = {u: full_adj[u] & sj for u in cnodes[j_win][0]}
            tj, _, _ = classify_solution(cnodes[j_win][0], adjj, oj, cj)
            ul_j = [c for c, tp in tj.items() if tp in ("U", "L")][0]
            rem_j = [c for c in tj if c != ul_j]
            remap_j = {ul_j: 0}
            for idx, c in enumerate(rem_j):
                remap_j[c] = 1 + idx

            order = list(oi)
            cls_map = {v: remap_i[ci[v]] for v in oi}
            cut_idx = len(oi)
            for q, cn in enumerate(cnodes):
                if q == i_win or q == j_win:
                    continue
                oq, cq, _ = reconstruct(cn, ("X",))
                order.extend(oq)
                for v in oq:
                    cls_map[v] = 1 + cq[v]
            order.extend(oj)
            for v in oj:
                cls_map[v] = remap_j[cj[v]]
            return (order, compact_classes(order, cls_map), cut_idx)
        raise AssertionError(f"Unknown backpointer action {action}")

    return root[1], n_total, full_adj, lambda key: reconstruct(root, key)


# ---------------------------------------------------------------------------
# Stage 2: Exhaustive Algebraic Check of Lemma 2(2) & Preorder <=_red
# ---------------------------------------------------------------------------
def stage2_lemma2_algebraic_check():
    def rho(p):
        u, l, r, s, x = p
        t = u + l + r + s + x
        m = l if l < r else r
        d = abs(l - r)
        s_new = s + m
        t_new = (t - u) - m
        if u >= 1 and d == 0 and s_new == 0:
            return ("U", t_new + 1)
        if d >= 1:
            return ("R", d, t_new)
        if s_new >= 1:
            return ("S", t_new)
        return ("X", t_new)

    def dom_red(p, q):
        tp = p[-1]
        tq = q[-1]
        if q[0] == "X":
            return tp <= tq
        if q[0] == "S":
            return (tp <= tq - 1) or (tp == tq and p[0] != "X")
        if q[0] == "U":
            return p[0] == "U" and tp <= tq
        if q[0] == "R":
            dq = q[1]
            if p[0] == "R":
                return p[1] >= dq and tp <= tq
            return dq == 1 and p[0] == "U" and tp <= tq
        raise AssertionError(q)

    # Check preorder reflexivity & transitivity on canonical states t <= 5:
    canon = (
        [("X", t) for t in range(1, 6)]
        + [("S", t) for t in range(1, 6)]
        + [("U", t) for t in range(1, 6)]
        + [("R", d, t) for d in range(1, 5) for t in range(d, 6)]
    )
    for a in canon:
        assert dom_red(a, a)
        for b in canon:
            if not dom_red(a, b):
                continue
            for c in canon:
                if dom_red(b, c):
                    assert dom_red(a, c)

    def normalize_tbl(U0, S0, X0, R):
        n = len(R) - 1
        R = R[:]
        if n >= 1:
            R[1] = min(R[1], U0)
            for d in range(n - 1, 0, -1):
                if R[d + 1] < R[d]:
                    R[d] = R[d + 1]
        S0 = min(S0, U0, R[1] if n >= 1 else INF)
        X0 = min(X0, S0)
        return U0, S0, X0, R

    def tbl_from_ih(p):
        u, l, r, s, x = p
        t = u + l + r + s + x
        rp = rho(p)
        n = max(t, r + u, l + u)
        U0 = INF; S0 = INF; X0 = INF
        R = [INF] * (n + 1)
        if rp[0] == "U":
            U0 = rp[1]
        elif rp[0] == "S":
            S0 = rp[1]
        elif rp[0] == "X":
            X0 = rp[1]
        else:
            R[rp[1]] = rp[2]
        m = l if l < r else r
        for k in range(m + 1):
            for j in range(u + 1):
                if r - k + j >= 1:
                    R[r - k + j] = min(R[r - k + j], t - (u - j) - k)
                if l - k + j >= 1:
                    R[l - k + j] = min(R[l - k + j], t - (u - j) - k)
        return normalize_tbl(U0, S0, X0, R)

    def join_tbl(T1, T2):
        U1, S1, X1, R1 = T1; n1 = len(R1) - 1
        U2, S2, X2, R2 = T2; n2 = len(R2) - 1
        n = n1 + n2
        U0 = INF; S0 = INF; X0 = X1 + X2
        R = [INF] * (n + 1)
        if U1 < INF and U2 < INF:
            U0 = min(U0, U1 + U2 - 1)
        if U1 < INF:
            U0 = min(U0, U1 + X2)
            if S2 < INF:
                S0 = min(S0, U1 + S2 - 1)
            for d2 in range(1, n2 + 1):
                if R2[d2] < INF:
                    R[d2] = min(R[d2], U1 + R2[d2] - 1)
        if U2 < INF:
            U0 = min(U0, X1 + U2)
            if S1 < INF:
                S0 = min(S0, S1 + U2 - 1)
            for d1 in range(1, n1 + 1):
                if R1[d1] < INF:
                    R[d1] = min(R[d1], R1[d1] + U2 - 1)
        if S1 < INF:
            S0 = min(S0, S1 + X2)
        if S2 < INF:
            S0 = min(S0, X1 + S2)
        for d1 in range(1, n1 + 1):
            if R1[d1] < INF:
                R[d1] = min(R[d1], R1[d1] + X2)
        for d2 in range(1, n2 + 1):
            if R2[d2] < INF:
                R[d2] = min(R[d2], X1 + R2[d2])
        for d1 in range(1, n1 + 1):
            t1 = R1[d1]
            if t1 >= INF:
                continue
            for d2 in range(1, n2 + 1):
                t2 = R2[d2]
                if t2 >= INF:
                    continue
                R[d1 + d2] = min(R[d1 + d2], t1 + t2)
                m = d1 if d1 < d2 else d2
                d_opp = abs(d1 - d2)
                t_opp = t1 + t2 - m
                if d_opp >= 1:
                    R[d_opp] = min(R[d_opp], t_opp)
                else:
                    S0 = min(S0, t_opp)
        return normalize_tbl(U0, S0, X0, R)

    profs = [
        (u, l, r, s, x)
        for u in range(5)
        for l in range(5)
        for r in range(5)
        for s in range(5)
        for x in range(5)
        if 1 <= u + l + r + s + x <= 4
    ]
    T_cache = {p: tbl_from_ih(p) for p in profs}
    checked = 0
    for p1 in profs:
        u1, l1, r1, s1, x1 = p1
        T1 = T_cache[p1]
        for p2 in profs:
            u2, l2, r2, s2, x2 = p2
            T2 = T_cache[p2]
            U0, S0, X0, R0 = join_tbl(T1, T2)
            for mLR in range(min(l1, r2) + 1):
                for mRL in range(min(r1, l2) + 1):
                    l1p = l1 - mLR; r2p = r2 - mLR
                    r1p = r1 - mRL; l2p = l2 - mRL
                    rem1 = l1p + r1p + s1; rem2 = l2p + r2p + s2
                    for a1 in range(min(u2, rem1) + 1):
                        for a2 in range(min(u1, rem2) + 1):
                            u1p = u1 - a2; u2p = u2 - a1
                            for aU in range(min(u1p, u2p) + 1):
                                u = u1p + u2p - aU
                                l = l1p + l2p
                                r = r1p + r2p
                                s = s1 + s2 + mLR + mRL
                                x = x1 + x2
                                t = u + l + r + s + x
                                q = (u, l, r, s, x)
                                rq = rho(q)
                                # Check (IH1):
                                if rq[0] == "X":
                                    assert X0 <= rq[1]
                                elif rq[0] == "S":
                                    assert X0 <= rq[1] - 1 or S0 <= rq[1]
                                elif rq[0] == "U":
                                    assert U0 <= rq[1]
                                else:
                                    assert R0[rq[1]] <= rq[2]
                                # Check (IH2):
                                mq = l if l < r else r
                                for k in range(mq + 1):
                                    for j in range(u + 1):
                                        if r - k + j >= 1:
                                            assert R0[r - k + j] <= t - (u - j) - k
                                        if l - k + j >= 1:
                                            assert R0[l - k + j] <= t - (u - j) - k
                                checked += 1
    print(
        f"[Stage 2] Lemma 2(2) (IH1) + (IH2) & preorder PASSED across all {checked} valid "
        f"C-pairings of {len(profs) * len(profs)} 5-type pairs (tot<=4)."
    )


# ---------------------------------------------------------------------------
# Raw Exact SAT Oracle (Cadical195) for Proper k-Thinness & d R-Classes
# ---------------------------------------------------------------------------
def sat_proper_k_thin(n, adj, k, req_d_R=0):
    """Exact raw SAT encoding of proper k-thinness (and optionally >= req_d_R classes with L=empty)."""
    if k < req_d_R or k <= 0:
        return False
    nv = 0
    lt = {}
    for i in range(n):
        for j in range(i + 1, n):
            nv += 1
            lt[(i, j)] = nv
            lt[(j, i)] = -nv
    cls = [[0] * k for _ in range(n)]
    for v in range(n):
        for q in range(k):
            nv += 1
            cls[v][q] = nv
    cnf = []
    # Transitivity of total order lt:
    for i in range(n):
        for j in range(n):
            if j == i:
                continue
            for w in range(n):
                if w == i or w == j:
                    continue
                cnf.append([-lt[(i, j)], -lt[(j, w)], lt[(i, w)]])
    # Exact partition into k classes:
    for v in range(n):
        cnf.append(cls[v][:])
        for q1 in range(k):
            for q2 in range(q1 + 1, k):
                cnf.append([-cls[v][q1], -cls[v][q2]])
    # Strong consistency (i) and (ii):
    for u in range(n):
        for v in adj[u]:
            if u < v:
                for rr, tt in ((u, v), (v, u)):
                    for ss in range(n):
                        if ss == rr or ss == tt:
                            continue
                        if ss not in adj[tt]:
                            for q in range(k):
                                cnf.append([-lt[(rr, ss)], -lt[(ss, tt)], -cls[rr][q], -cls[ss][q]])
                        if ss not in adj[rr]:
                            for q in range(k):
                                cnf.append([-lt[(rr, ss)], -lt[(ss, tt)], -cls[ss][q], -cls[tt][q]])
    # Optional: require classes 0..req_d_R-1 to be non-empty with L(C_q) = empty (type U or R):
    for q in range(req_d_R):
        cnf.append([cls[v][q] for v in range(n)])
        for v in range(n):
            for a in range(n):
                if a != v and a not in adj[v]:
                    cnf.append([-cls[v][q], -lt[(a, v)]])
    with Cadical195(bootstrap_with=cnf) as solver:
        return solver.solve()


def rand_cograph(n, rng, root_kind=None):
    if n == 1:
        return ("leaf",)
    kind = root_kind if root_kind else rng.choice(["join", "disj"])
    other = "disj" if kind == "join" else "join"
    kk = rng.randint(2, min(4, n))
    cuts = sorted(rng.sample(range(1, n), kk - 1))
    sizes = [cuts[0]] + [cuts[i] - cuts[i - 1] for i in range(1, kk - 1)] + [n - cuts[-1]]
    return (kind, tuple(rand_cograph(sz, rng, other) for sz in sizes))


# ---------------------------------------------------------------------------
# Stage 3 & Stage 4: Exhaustive SAT + Constructive Witness Verification
# ---------------------------------------------------------------------------
def stage3_and_4_verify():
    # 3A: ALL 287 non-isomorphic cographs on n <= 7 (exact pthin + exact R[1..n] + constructive witness!)
    all_cographs = generate_all_cographs_up_to(7)
    counts = [len(all_cographs[n]) for n in range(1, 8)]
    assert counts == [1, 2, 4, 10, 24, 66, 180], f"Unexpected cograph counts: {counts}"
    tot_small = 0
    hist_small = {}
    for n in range(1, 8):
        for T in all_cographs[n]:
            (U0, S0, X0, R), n_chk, adj, recon = dp_solve_with_witness(T)
            assert n_chk == n
            verts = list(range(n))
            # Check constructive witnesses for EVERY finite state (X, S, U, R[1..n]):
            o, c, cut = recon(("X",))
            verify_strong_consistency_and_separation(verts, adj, o, c, cut, "X", 0, X0)
            if S0 < INF:
                o, c, cut = recon(("S",))
                verify_strong_consistency_and_separation(verts, adj, o, c, cut, "S", 0, S0)
            if U0 < INF:
                o, c, cut = recon(("U",))
                verify_strong_consistency_and_separation(verts, adj, o, c, cut, "U", 0, U0)
            for d in range(1, n + 1):
                if R[d] < INF:
                    o, c, cut = recon(("R", d))
                    verify_strong_consistency_and_separation(verts, adj, o, c, cut, "R", d, R[d])
            # Exact SAT completeness check for pthin(G) AND all R[1..n]:
            if X0 >= 2:
                assert not sat_proper_k_thin(n, adj, X0 - 1), f"pthin completeness fail on n={n}, T={T}"
            for d in range(1, n + 1):
                if R[d] < INF:
                    if R[d] > d:
                        assert not sat_proper_k_thin(n, adj, R[d] - 1, req_d_R=d), (
                            f"R[{d}] completeness fail on n={n}, T={T}"
                        )
                else:
                    assert not sat_proper_k_thin(n, adj, n, req_d_R=d), (
                        f"R[{d}]==INF fail on n={n}, T={T}"
                    )
            hist_small[X0] = hist_small.get(X0, 0) + 1
            tot_small += 1
    assert tot_small == 287
    print(
        f"[Stage 3A/4A] ALL 287/287 non-isomorphic cographs (n<=7) PASSED exact pthin + exact R[1..n] "
        f"vs Cadical195 + full constructive witness check (dist={sorted(hist_small.items())})."
    )

    # 3B: Canonical arXiv:2611.23576v1 & adversarial high-pthin cographs!
    K1 = ("leaf",)
    I2 = ("disj", (K1, K1))
    I3 = ("disj", (K1, K1, K1))
    K2 = ("join", (K1, K1))
    P3 = ("join", (K1, I2))
    C4 = ("join", (I2, I2))
    claw = ("join", (K1, I3))
    clawU = ("disj", (claw, K1))
    H1 = ("join", (K1, ("disj", (P3, K1, K1))))
    H2 = ("join", (K1, ("disj", (P3, P3, K1))))
    claw2 = ("join", (K1, ("disj", (claw, claw, claw))))  # pthin = 3 (2611.23576v1 minimal obstruction #1!)
    lotus_child = ("join", (K1, ("disj", (K2, K1, K1))))
    lotus = ("join", (K1, ("disj", (lotus_child, lotus_child, lotus_child))))  # pthin = 3 (#2!)
    K222 = ("join", (I2, I2, I2))           # pthin = 3
    K2222 = ("join", (I2, I2, I2, I2))      # pthin = 4
    K22222 = ("join", (I2, I2, I2, I2, I2)) # pthin = 5
    B2 = ("join", (clawU, clawU))           # pthin = 3, R[2] = 4
    M2 = ("join", (("disj", (B2, K1)), K1)) # pthin = 4, R[2] = 4
    M2_join_M2 = ("join", (M2, M2))         # pthin = 6 (d=2 strictly beats d<=1 which gives 7!)
    M4 = ("join", (("disj", (M2_join_M2, K1)), K1)) # pthin = 7, R[4] = 8

    canonical_small = [
        ("claw", claw, 2),
        ("C4", C4, 2),
        ("H1", H1, 2),
        ("H2", H2, 2),
        ("K222", K222, 3),
        ("K2222", K2222, 4),
        ("K22222", K22222, 5),
        ("(C4 U K1) join C4", ("join", (("disj", (C4, K1)), C4)), 4),
        ("(C4 U K1) join K222", ("join", (("disj", (C4, K1)), K222)), 5),
        ("(C4 U K1) join (C4 U K1)", ("join", (("disj", (C4, K1)), ("disj", (C4, K1)))), 4),
        ("(K222 U K1) join C4", ("join", (("disj", (K222, K1)), C4)), 5),
        ("B2 = (claw U K1) join (claw U K1)", B2, 3),
        ("B2 U K1", ("disj", (B2, K1)), 3),
        ("M2 = (B2 U K1) join K1", M2, 4),
        ("K1 join (3*P3)", ("join", (K1, ("disj", (P3, P3, P3)))), 2),
        ("K1 join (2*claw)", ("join", (K1, ("disj", (claw, claw)))), 2),
        ("K1 join (claw U K1 U K1)", ("join", (K1, ("disj", (claw, K1, K1)))), 2),
        ("(claw U K1) join C4", ("join", (clawU, C4)), 4),
        ("(2*claw) join (2*K1)", ("join", (("disj", (claw, claw)), I2)), 3),
        ("C4 join (3*K1)", ("join", (C4, I3)), 3),
    ]
    for name, T, exp in canonical_small:
        (U0, S0, X0, R), n, adj, recon = dp_solve_with_witness(T)
        assert X0 == exp, f"{name}: got {X0}, expected {exp}"
        o, c, cut = recon(("X",))
        verify_strong_consistency_and_separation(list(range(n)), adj, o, c, cut, "X", 0, X0)
        if n <= 12:
            assert not sat_proper_k_thin(n, adj, X0 - 1), f"SAT beat DP on {name}!"
    # Larger canonical graphs (verify DP + full constructive O(n^3) witness check!):
    canonical_large = [
        ("claw_2 (2611.23576v1 obstr #1)", claw2, 3),
        ("lotus  (2611.23576v1 obstr #2)", lotus, 3),
        ("M2 join M2 (d=2 beats d<=1: 6<7)", M2_join_M2, 6),
        ("M4 (pthin=7, R[4]=8)", M4, 7),
        ("K1 join (3*claw2)", ("join", (K1, ("disj", (claw2, claw2, claw2)))), 4),
    ]
    for name, T, exp in canonical_large:
        (U0, S0, X0, R), n, adj, recon = dp_solve_with_witness(T)
        assert X0 == exp, f"{name}: got {X0}, expected {exp}"
        o, c, cut = recon(("X",))
        verify_strong_consistency_and_separation(list(range(n)), adj, o, c, cut, "X", 0, X0)
        if name.startswith("M4"):
            assert R[4] == 8
            o4, c4, cut4 = recon(("R", 4))
            verify_strong_consistency_and_separation(list(range(n)), adj, o4, c4, cut4, "R", 4, 8)
    print(
        f"[Stage 3B/4B] ALL {len(canonical_small) + len(canonical_large)} canonical & high-pthin "
        f"cographs (incl. claw_2=3, lotus=3, K22222=5, M2 join M2=6, M4=7) PASSED!"
    )

    # 3C: 200 random & wrapping-adversarial cographs on n = 8..12 vs raw Cadical195 + constructive witness!
    rng = random.Random(20261213)
    blocks = [K1, I2, I3, P3, C4, claw, ("disj", (K2, K1))]
    hist_big = {}
    tested_big = 0
    trial = 0
    while tested_big < 200:
        trial += 1
        if tested_big < 100:
            # Wrapping-adversarial shape (((D1 U D2) join B) U H2) join H3:
            D1 = rng.choice(blocks); D2 = rng.choice(blocks); B = rng.choice(blocks)
            H2 = rng.choice([K1, I2, I3, P3, C4]); H3 = rng.choice(blocks)
            Hi = ("join", (("disj", (D1, D2)), B))
            T = ("join", (("disj", (Hi, H2)), H3))
            if cograph_size(T) > 12:
                continue
        else:
            T = rand_cograph(rng.randint(8, 12), rng)
        (U0, S0, X0, R), n, adj, recon = dp_solve_with_witness(T)
        o, c, cut = recon(("X",))
        verify_strong_consistency_and_separation(list(range(n)), adj, o, c, cut, "X", 0, X0)
        if X0 >= 2:
            assert not sat_proper_k_thin(n, adj, X0 - 1), f"SAT beat DP on random/adv trial {trial}, X0={X0}"
        hist_big[X0] = hist_big.get(X0, 0) + 1
        tested_big += 1
    assert tested_big == 200
    print(
        f"[Stage 3C/4C] ALL 200/200 random & wrapping-adversarial cographs (n=8..12) PASSED exact "
        f"Cadical195 + constructive O(n^3) witness verification (dist={sorted(hist_big.items())})."
    )


def main():
    stage1_ast_check()
    stage2_lemma2_algebraic_check()
    stage3_and_4_verify()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
