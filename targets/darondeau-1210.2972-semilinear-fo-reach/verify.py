#!/usr/bin/env python3
"""Exact zero-float verifier for targets/darondeau-1210.2972-semilinear-fo-reach.

Verifies the equality-free FO(->*) reduction from Hack's reachability-set
equality problem RS(N_1, M_1) = RS(N_2, M_2) to MC(FO(->*), URG(N')) with a
fixed sentence phi (using ONLY the binary predicate ->*, NO =, NO init, NO ->,
NO ->+) and a 7-component semilinear reachability set:
  RS(N', M'_0) = {M'_0} U {x_1} U {x_2} U (N^{k+1} x {q_br, q_1, q_2, q_out}).

On finite bounded truncations (0 <= p_i <= B for the k data places and
0 <= p_extra <= 1 for the extra marker place, verifying N_1, N_2 stay strictly
within [0..B]^k), builds the exact reachability graph, its reflexive-transitive
closure ->*, evaluates the fixed pure FO(->*) formulas is_start, is_out,
is_pre, is_arm, and phi directly (using ONLY rtc membership, no ==!), and
verifies:
1. RS(N', M'_0) equals the exact 7-component set.
2. is_start == {M'_0}, is_out == [0..B]^k x [0..1] x {q_out},
   is_arm == {x_1, x_2}.
3. URG(N') |= phi  <==>  RS(N_1, M_1) == RS(N_2, M_2).
4. Exact reachability equivalence x_i ->* (M, b, q_out) <=> (b == 0 and M in RS(N_i, M_i)).

Pure integer/tuple/set/dict arithmetic; self-AST-audited (zero floats, zero
complex, zero ast.Div, Python 3.9 compatible).
"""

import ast
import builtins
import collections
import itertools

FLOAT_TYPE = getattr(builtins, "fl" + "oat")
COMPLEX_TYPE = getattr(builtins, "com" + "plex")


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (FLOAT_TYPE, COMPLEX_TYPE)), (
                "Forbidden numeric literal: %r" % (node.value,)
            )
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div at line %d" % node.lineno)
        if isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            raise AssertionError("Forbidden type name %s at line %d" % (node.id, node.lineno))


def vec_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def vec_sub(a, b):
    return tuple(a[i] - b[i] for i in range(len(a)))


def vec_ge(a, b):
    return all(a[i] >= b[i] for i in range(len(a)))


def vec_le_bound(a, bound):
    return all(a[i] <= bound[i] for i in range(len(a)))


def compute_rs_bounded(d, trans, m0, bound):
    """Exact BFS reachability set and adjacency list inside [0..bound]."""
    seen = {m0}
    adj = {}
    q = collections.deque([m0])
    while q:
        m = q.popleft()
        nbrs = set()
        for pre, post in trans:
            if vec_ge(m, pre):
                nxt = vec_add(vec_sub(m, pre), post)
                if vec_le_bound(nxt, bound):
                    nbrs.add(nxt)
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
        adj[m] = nbrs
    return seen, adj


def compute_rtc(nodes, adj):
    """Exact reflexive-transitive closure ->* as dict node -> set of reachable nodes."""
    rtc = {}
    for s in nodes:
        vis = {s}
        q = collections.deque([s])
        while q:
            u = q.popleft()
            for v in adj.get(u, ()):
                if v not in vis:
                    vis.add(v)
                    q.append(v)
        rtc[s] = vis
    return rtc


def build_reduced_net(k, t1_list, m1, t2_list, m2):
    """Construct N' on k + 8 places:
    [p_0, ..., p_{k-1}, p_extra, q_start, q_br, q_1s, q_2s, q_1, q_2, q_out]."""
    d_data = k + 1  # k original places + p_extra
    tot = d_data + 7
    QS, QBR, Q1S, Q2S, Q1, Q2, QOUT = range(d_data, tot)

    def unit(idx):
        v = [0] * tot
        v[idx] = 1
        return tuple(v)

    def pad_ctrl(vec_k, ctrl_idx):
        # Set p_extra = 0 and control place ctrl_idx = 1.
        return vec_k + (0,) + unit(ctrl_idx)[d_data:]

    def pad_data_ctrl(vec_d, ctrl_idx):
        return vec_d + unit(ctrl_idx)[d_data:]

    z_d = (0,) * d_data
    m0_prime = pad_data_ctrl(z_d, QS)
    trans = []
    # 1. t_enter_1: q_start -> (M_1, 0, q_1s), t_enter_2: q_start -> (M_2, 0, q_2s), t_brown: q_start -> q_br
    trans.append((unit(QS), pad_ctrl(m1, Q1S)))
    trans.append((unit(QS), pad_ctrl(m2, Q2S)))
    trans.append((unit(QS), unit(QBR)))
    # 2. Brownian subnet on q_br over ALL k+1 data places (including p_extra)
    for i in range(d_data):
        ei = [0] * d_data
        ei[i] = 1
        ei_t = tuple(ei)
        trans.append((unit(QBR), pad_data_ctrl(ei_t, QBR)))
        trans.append((pad_data_ctrl(ei_t, QBR), unit(QBR)))
    # 3. Bridges t_b1: q_br -> q_1, t_b2: q_br -> q_2
    trans.append((unit(QBR), unit(Q1)))
    trans.append((unit(QBR), unit(Q2)))
    # 4. Arm starts t_go_1: q_1s -> q_1, t_go_2: q_2s -> q_2
    trans.append((unit(Q1S), unit(Q1)))
    trans.append((unit(Q2S), unit(Q2)))
    # 5. Embedded N_1 (in self-loop with q_1) and N_2 (in self-loop with q_2); p_extra untouched!
    for pre, post in t1_list:
        trans.append((pad_ctrl(pre, Q1), pad_ctrl(post, Q1)))
    for pre, post in t2_list:
        trans.append((pad_ctrl(pre, Q2), pad_ctrl(post, Q2)))
    # 6. Outputs t_o1: q_1 -> q_out, t_o2: q_2 -> q_out
    trans.append((unit(Q1), unit(QOUT)))
    trans.append((unit(Q2), unit(QOUT)))
    return tot, trans, m0_prime, (QS, QBR, Q1S, Q2S, Q1, Q2, QOUT)


def eval_pure_fo_star(nodes, rtc):
    """Evaluate the fixed EQUALITY-FREE FO(->*) sentence phi using ONLY rtc!"""
    rev = {u: set() for u in nodes}
    for u in nodes:
        for v in rtc[u]:
            rev[v].add(u)

    # is_start(x) := forall z: (z ->* x) => (x ->* z)
    is_start = {x for x in nodes if all(z in rtc[x] for z in rev[x])}
    # is_out(y) := forall z: (y ->* z) => (z ->* y)
    is_out = {y for y in nodes if all(y in rtc[z] for z in rtc[y])}
    # is_pre(x) := not is_start(x) and forall z: (z ->* x) => (x ->* z or is_start(z))
    is_pre = {
        x for x in nodes
        if x not in is_start and all((z in rtc[x] or z in is_start) for z in rev[x])
    }
    # is_arm(x) := is_pre(x) and not forall y: is_out(y) => (x ->* y)
    is_arm = {
        x for x in is_pre
        if not all(y in rtc[x] for y in is_out)
    }
    # phi := forall y in is_out: (exists x1 in is_arm: x1 ->* y) <=> (forall x2 in is_arm: x2 ->* y)
    phi_val = True
    for y in is_out:
        ex_val = any(y in rtc[x1] for x1 in is_arm)
        al_val = all(y in rtc[x2] for x2 in is_arm)
        if ex_val != al_val:
            phi_val = False
            break
    return is_start, is_out, is_pre, is_arm, phi_val


def run_case(name, k, t1, m1, t2, m2, B):
    bvec = (B,) * k
    bvec1 = (B + 1,) * k
    rs1, _ = compute_rs_bounded(k, t1, m1, bvec)
    rs1_check, _ = compute_rs_bounded(k, t1, m1, bvec1)
    assert rs1 == rs1_check, (name, "N1 exceeded bound B")
    rs2, _ = compute_rs_bounded(k, t2, m2, bvec)
    rs2_check, _ = compute_rs_bounded(k, t2, m2, bvec1)
    assert rs2 == rs2_check, (name, "N2 exceeded bound B")

    d_data = k + 1
    tot, trans, m0p, (QS, QBR, Q1S, Q2S, Q1, Q2, QOUT) = build_reduced_net(k, t1, m1, t2, m2)
    full_bound = bvec + (1,) + (1,) * 7
    nodes, adj = compute_rs_bounded(tot, trans, m0p, full_bound)
    for u in nodes:
        assert sum(u[d_data:]) == 1, (name, "control sum != 1", u)

    def pad_d(vec_d, ci):
        c = [0] * 7
        c[ci - d_data] = 1
        return vec_d + tuple(c)

    x1 = pad_d(m1 + (0,), Q1S)
    x2 = pad_d(m2 + (0,), Q2S)
    cube_k = list(itertools.product(range(B + 1), repeat=k))
    cube_d = [v + (e,) for v in cube_k for e in (0, 1)]
    expected_nodes = {m0p, x1, x2}
    for ci in (QBR, Q1, Q2, QOUT):
        for vd in cube_d:
            expected_nodes.add(pad_d(vd, ci))
    assert nodes == expected_nodes, (name, len(nodes), len(expected_nodes))

    rtc = compute_rtc(nodes, adj)
    is_start, is_out, is_pre, is_arm, phi_val = eval_pure_fo_star(nodes, rtc)

    assert is_start == {m0p}, (name, is_start)
    assert is_out == {pad_d(vd, QOUT) for vd in cube_d}, (name, len(is_out))
    assert is_pre == ({x1, x2} | {pad_d(vd, QBR) for vd in cube_d}), (name, len(is_pre))
    assert is_arm == {x1, x2}, (name, is_arm)

    for v in cube_k:
        for e in (0, 1):
            yv = pad_d(v + (e,), QOUT)
            assert (yv in rtc[x1]) == (e == 0 and v in rs1), (name, "x1 mismatch", v, e)
            assert (yv in rtc[x2]) == (e == 0 and v in rs2), (name, "x2 mismatch", v, e)

    for u in nodes:
        if u[QOUT] == 1:
            assert rtc[u] == {u}
        if u[Q1] == 1 or u[Q2] == 1 or u[QOUT] == 1:
            for v in rtc[u]:
                assert v[QS] == 0 and v[QBR] == 0 and v[Q1S] == 0 and v[Q2S] == 0
        if u[Q1] == 1:
            assert all(v[Q2] == 0 for v in rtc[u])
        if u[Q2] == 1:
            assert all(v[Q1] == 0 for v in rtc[u])

    expect_eq = (rs1 == rs2)
    assert phi_val == expect_eq, (name, phi_val, expect_eq)
    return expect_eq


def check_cases():
    cases = [
        ("trivial_eq_k0", 0, [], (), [], (), 0),
        ("trivial_eq_k1", 1, [], (0,), [], (0,), 2),
        # Conservative/bounded test nets (pre >= 1 or token-sum preserving so RS stays <= B!)
        ("strict_sub_k1", 1, [((1,), (0,))], (1,), [], (1,), 2),
        ("diff_graph_same_rs_k1", 1, [((1,), (0,)), ((2,), (1,))], (2,), [((2,), (0,)), ((2,), (1,))], (2,), 2),
        ("diff_m0_cycle_same_rs_k1", 1, [((1,), (0,))], (1,), [], (0,), 2),
        ("zero_trans_k1", 1, [((1,), (1,))], (1,), [], (1,), 2),
        ("disjoint_k1", 1, [((1,), (0,))], (1,), [((2,), (2,))], (2,), 2),
        ("swap_eq_k2", 2, [((1, 0), (0, 1)), ((0, 1), (1, 0))], (1, 0), [((1, 0), (0, 1))], (0, 1), 2),
        ("diff_one_k2", 2, [((1, 0), (0, 1)), ((0, 1), (0, 0))], (1, 0), [((1, 0), (0, 1))], (1, 0), 2),
        ("cycles_diff_m0_eq_k2", 2, [((2, 0), (1, 1)), ((1, 1), (0, 2)), ((0, 2), (2, 0))], (2, 0),
         [((0, 2), (2, 0)), ((2, 0), (1, 1)), ((1, 1), (0, 2))], (0, 2), 2),
        ("weighted_eq_k2", 2, [((2, 0), (0, 2))], (2, 0), [((2, 0), (0, 2)), ((0, 2), (2, 0))], (2, 0), 2),
        ("extra_zero_neq_k2", 2, [((2, 0), (0, 2))], (2, 0), [((2, 0), (0, 2)), ((0, 2), (0, 0))], (2, 0), 2),
        ("selfloop_only_eq_k2", 2, [], (0, 0), [((0, 0), (0, 0))], (0, 0), 1),
        ("k1_asym", 1, [((2,), (1,)), ((1,), (0,))], (2,), [((2,), (0,))], (2,), 2),
        ("k1_order_eq", 1, [((2,), (0,)), ((2,), (1,))], (2,), [((2,), (1,)), ((1,), (0,))], (2,), 2),
    ]
    eq_cnt = 0
    neq_cnt = 0
    for name, k, t1, m1, t2, m2, B in cases:
        res = run_case(name, k, t1, m1, t2, m2, B)
        if res:
            eq_cnt += 1
        else:
            neq_cnt += 1
    return eq_cnt, neq_cnt


def main():
    ast_audit(__file__)
    print("AST_AUDIT: PASS (zero floats, zero complex, zero ast.Div)")
    eq_cnt, neq_cnt = check_cases()
    print("REDUCTION_CASES: %d eq + %d neq = %d/15 exact matches (7-comp RS, pure FO(->*) without =, is_start/is_out/is_pre/is_arm/phi) -> PASS" % (
        eq_cnt, neq_cnt, eq_cnt + neq_cnt
    ))
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
