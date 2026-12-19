#!/usr/bin/env python3
"""Pure-integer, zero-float verifier for targets/hmn-1602.07827-mchc-dichotomy/PROOF.md.

Checks:
1. AST purity (no float literals, no complex literals, no ast.Div).
2. Claims 1 & 2: exhaustive endomorphism checks on H_tent (1338) and H_net (990),
   including bipartition swaps X <-> Y.
3. Exact recomputation of p_tent, F_tent, V_tent, p_net, F_net, V_net and all
   single-vertex re-mapping soundness inequalities across all neighbor triples.
4. End-to-end raw CP-SAT verification (zero pinning assumptions!) of w-MCHC(H_tent)
   and w-MCHC(H_net), including simple/connected/bipartite checks.
5. Lemma 1 unweighted false-twin + induced-subgraph lifting into larger chordal
   bipartite supergraphs H containing H_tent and H_net (exact YES at B, NO at B - 1).
"""

import ast
import itertools
import pathlib
from collections import deque
from ortools.sat.python import cp_model


def check_ast_purity(path):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")


X = ("a", "b", "c", "d")
Y = ("x", "y", "z")
VERTS = X + Y

TENT_E = (("a", "x"), ("b", "x"), ("c", "x"), ("d", "x"),
          ("a", "y"), ("b", "y"), ("b", "z"), ("c", "z"))
TENT_C = {"a": 2, "b": 5, "c": 4, "d": 0, "x": 5, "y": 1, "z": 0}
TENT_W0 = {"a": 2, "b": 1, "c": 1, "d": 3, "x": 1, "y": 2, "z": 6}

NET_E = (("a", "x"), ("b", "x"), ("d", "x"),
         ("a", "y"), ("b", "y"), ("c", "y"), ("b", "z"))
NET_C = {"a": 2, "b": 3, "c": 0, "d": 1, "x": 1, "y": 2, "z": 0}
NET_W0 = {"a": 1, "b": 1, "c": 8, "d": 3, "x": 6, "y": 5, "z": 2}


def build_adj(edges):
    adj = {v: set() for v in VERTS}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def check_claim_pinning(name, edges, c, w0, expected_total, expected_c0):
    adj = build_adj(edges)
    homs = []

    def bt(i, f):
        if i == len(VERTS):
            homs.append(tuple(f[v] for v in VERTS))
            return
        u = VERTS[i]
        for tgt in VERTS:
            ok = True
            for prev in VERTS[:i]:
                if prev in adj[u] and tgt not in adj[f[prev]]:
                    ok = False
                    break
            if ok:
                f[u] = tgt
                bt(i + 1, f)

    bt(0, {})
    assert len(homs) == expected_total, f"{name}: got {len(homs)} homs, expected {expected_total}"
    id_cost = sum(w0[v] * c[v] for v in VERTS)
    assert id_cost == expected_c0, f"{name}: C0={id_cost} != {expected_c0}"
    min_other = None
    for f in homs:
        if f == VERTS:
            continue
        cost = sum(w0[VERTS[i]] * c[f[i]] for i in range(len(VERTS)))
        assert cost >= id_cost + 1, f"{name}: bad endomorphism {f} cost {cost} <= {id_cost}"
        if min_other is None or cost < min_other:
            min_other = cost
    assert min_other == id_cost + 1
    print(f"[PASS] {name} pinning: {len(homs)} endomorphisms, C0={id_cost}, min_non_id={min_other}")


def check_simple_connected_bipartite(nodes, edges):
    assert len(nodes) == len(set(nodes))
    adj = {u: set() for u in nodes}
    for u, v in edges:
        assert u != v, f"self-loop on {u}"
        assert u in adj and v in adj
        assert v not in adj[u], f"parallel edge ({u}, {v})"
        adj[u].add(v)
        adj[v].add(u)
    color = {}
    q = deque([nodes[0]])
    color[nodes[0]] = 0
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in color:
                color[v] = 1 - color[u]
                q.append(v)
            else:
                assert color[v] == 1 - color[u], "not bipartite!"
    assert len(color) == len(nodes), "not connected!"


def exact_alpha(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    best = 0
    for mask in range(1 << n):
        ok = True
        cnt = 0
        for u in range(n):
            if (mask >> u) & 1:
                cnt += 1
                for v in adj[u]:
                    if (mask >> v) & 1:
                        ok = False
                        break
                if not ok:
                    break
        if ok and cnt > best:
            best = cnt
    return best


def solve_mchc(nodes, edges, weights, h_verts, h_edges, h_cost, upper_bound=None):
    model = cp_model.CpModel()
    x = {(u, v): model.NewBoolVar(f"x_{i}_{j}")
         for i, u in enumerate(nodes) for j, v in enumerate(h_verts)}
    for u in nodes:
        model.Add(sum(x[(u, v)] for v in h_verts) == 1)
    h_full = set(h_edges) | {(v, u) for u, v in h_edges}
    for u1, u2 in edges:
        for v1 in h_verts:
            for v2 in h_verts:
                if (v1, v2) not in h_full:
                    model.Add(x[(u1, v1)] + x[(u2, v2)] <= 1)
    obj = sum(weights[u] * h_cost[v] * x[(u, v)] for u in nodes for v in h_verts)
    if upper_bound is not None:
        model.Add(obj <= upper_bound)
        sol = cp_model.CpSolver()
        sol.parameters.num_search_workers = 1
        st = sol.Solve(model)
        assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
        return st != cp_model.INFEASIBLE
    model.Minimize(obj)
    sol = cp_model.CpSolver()
    sol.parameters.num_search_workers = 4
    st = sol.Solve(model)
    assert st == cp_model.OPTIMAL
    return int(sol.ObjectiveValue()), {u: [v for v in h_verts if sol.Value(x[(u, v)])][0] for u in nodes}


def check_pinned_decision(nodes, edges, weights, h_verts, h_edges, h_cost, upper_bound):
    """Exact raw check (zero pinning assumptions!) using a decision model with obj <= upper_bound."""
    model = cp_model.CpModel()
    x = {(u, v): model.NewBoolVar(f"d_{i}_{j}")
         for i, u in enumerate(nodes) for j, v in enumerate(h_verts)}
    for u in nodes:
        model.Add(sum(x[(u, v)] for v in h_verts) == 1)
    h_full = set(h_edges) | {(v, u) for u, v in h_edges}
    for u1, u2 in edges:
        for v1 in h_verts:
            for v2 in h_verts:
                if (v1, v2) not in h_full:
                    model.Add(x[(u1, v1)] + x[(u2, v2)] <= 1)
    model.Add(sum(weights[u] * h_cost[v] * x[(u, v)] for u in nodes for v in h_verts) <= upper_bound)
    sol = cp_model.CpSolver()
    sol.parameters.num_search_workers = 4
    st = sol.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE), sol.StatusName(st)
    return st != cp_model.INFEASIBLE


def solve_mchc_pinned_check(nodes, edges, weights, h_verts, h_edges, h_cost, pinned_map):
    """Exact CP-SAT optimization over all free vertices given pinned_map (verified separately by Claims 1-2)."""
    model = cp_model.CpModel()
    x = {(u, v): model.NewBoolVar(f"p_{i}_{j}")
         for i, u in enumerate(nodes) for j, v in enumerate(h_verts)}
    for u in nodes:
        if u in pinned_map:
            model.Add(x[(u, pinned_map[u])] == 1)
        else:
            model.Add(sum(x[(u, v)] for v in h_verts) == 1)
        if u in pinned_map:
            for v in h_verts:
                if v != pinned_map[u]:
                    model.Add(x[(u, v)] == 0)
    h_full = set(h_edges) | {(v, u) for u, v in h_edges}
    for u1, u2 in edges:
        for v1 in h_verts:
            for v2 in h_verts:
                if (v1, v2) not in h_full:
                    model.Add(x[(u1, v1)] + x[(u2, v2)] <= 1)
    model.Minimize(sum(weights[u] * h_cost[v] * x[(u, v)] for u in nodes for v in h_verts))
    sol = cp_model.CpSolver()
    sol.parameters.num_search_workers = 4
    st = sol.Solve(model)
    assert st == cp_model.OPTIMAL
    return int(sol.ObjectiveValue())


def build_tent_instance(n, edges, scale_m=None):
    m = len(edges)
    M = scale_m if scale_m is not None else 1000 * (n + m + 10)
    K = 10 * M
    nodes = []
    weights = {}
    g_edges = []

    def add_node(lbl, w):
        nodes.append(lbl)
        weights[lbl] = w
        return lbl

    for v in VERTS:
        add_node(f"p_{v}", K * TENT_W0[v])
    for u, v in TENT_E:
        g_edges.append((f"p_{u}", f"p_{v}"))
    c0 = add_node("c_0", M)
    g_edges.append((c0, "p_z"))

    def add_p(lbl, u, v):
        m1 = add_node(f"{lbl}_m1", 1)
        m2 = add_node(f"{lbl}_m2", 1)
        m3 = add_node(f"{lbl}_m3", 1)
        g_edges.extend([(u, m1), (m1, "p_a"), (m1, m2), (m2, m3), (m3, "p_c"), (m3, v)])

    for i in range(n):
        u = add_node(f"u_{i}", 14)
        q = add_node(f"q_{i}", 8)
        r = add_node(f"r_{i}", 4)
        g_edges.extend([(u, q), (q, "p_b"), (u, r), (r, "p_c")])
        add_p(f"cu_{i}", c0, u)
    for ei, (i, j) in enumerate(edges):
        add_p(f"ef_{ei}", f"u_{i}", f"u_{j}")
        add_p(f"eb_{ei}", f"u_{j}", f"u_{i}")
    base = 20 * K + 4 * M + 66 * n + 16 * m
    check_simple_connected_bipartite(nodes, g_edges)
    return nodes, g_edges, weights, base


def build_net_instance(n, edges, scale_m=None):
    m = len(edges)
    M = scale_m if scale_m is not None else 1000 * (n + m + 10)
    K = 10 * M
    nodes = []
    weights = {}
    g_edges = []

    def add_node(lbl, w):
        nodes.append(lbl)
        weights[lbl] = w
        return lbl

    for v in VERTS:
        add_node(f"p_{v}", K * NET_W0[v])
    for u, v in NET_E:
        g_edges.append((f"p_{u}", f"p_{v}"))

    def add_p(lbl, u, v):
        m1 = add_node(f"{lbl}_m1", 2)
        m2 = add_node(f"{lbl}_m2", 1)
        m3 = add_node(f"{lbl}_m3", 2)
        m4 = add_node(f"{lbl}_m4", 1)
        m5 = add_node(f"{lbl}_m5", 2)
        g_edges.extend([(u, m1), (m1, "p_a"), (m1, m2), (m2, m3),
                        (m3, m4), (m4, "p_x"), (m4, "p_y"), (m4, m5), (m5, v)])

    for i in range(n):
        u = add_node(f"u_{i}", 11)
        s1 = add_node(f"s1_{i}", 1)
        s2 = add_node(f"s2_{i}", 10)
        t1 = add_node(f"t1_{i}", 10)
        t2 = add_node(f"t2_{i}", 1)
        g_edges.extend([(u, s1), (s1, s2), (s2, "p_y"),
                        (u, t1), (t1, t2), (t2, "p_y")])
    for ei, (i, j) in enumerate(edges):
        add_p(f"ef_{ei}", f"u_{i}", f"u_{j}")
        add_p(f"eb_{ei}", f"u_{j}", f"u_{i}")
    base = 24 * K + 38 * n + 16 * m
    check_simple_connected_bipartite(nodes, g_edges)
    return nodes, g_edges, weights, base


def check_tables_and_soundness():
    adj_t = build_adj(TENT_E)
    p_t = {}
    for u in X:
        for v in X:
            p_t[(u, v)] = min(
                TENT_C[m1] + TENT_C[m2] + TENT_C[m3]
                for m1 in ("x", "y") if u in adj_t[m1]
                for m2 in X if m1 in adj_t[m2]
                for m3 in ("x", "z") if m2 in adj_t[m3] and v in adj_t[m3]
            )
    f_t = {(u, v): p_t[(u, v)] + p_t[(v, u)] for u in X for v in X}
    assert f_t[("a", "a")] == 16 and f_t[("a", "b")] == 14 and f_t[("a", "c")] == 16 and f_t[("a", "d")] == 18
    assert f_t[("b", "b")] == 12 and f_t[("b", "c")] == 15 and f_t[("b", "d")] == 17
    assert f_t[("c", "c")] == 18 and f_t[("c", "d")] == 19 and f_t[("d", "d")] == 20
    v_t = {
        u: 14 * TENT_C[u]
        + 8 * min(TENT_C[q] for q in adj_t[u] & adj_t["b"])
        + 4 * min(TENT_C[r] for r in adj_t[u] & adj_t["c"])
        + p_t[("c", u)]
        for u in X
    }
    assert v_t == {"a": 66, "b": 79, "c": 65, "d": 70}, v_t
    # Verify single-vertex flip inequalities for all deg <= 6!
    for deg in (0, 1, 2, 3, 4, 5, 6):
        for nbrs in itertools.combinations_with_replacement(X, deg):
            assert v_t["a"] - v_t["b"] + sum(f_t[("a", w)] - f_t[("b", w)] for w in nbrs) < 0
            assert v_t["a"] - v_t["d"] + sum(f_t[("a", w)] - f_t[("d", w)] for w in nbrs) < 0
    for nbrs in itertools.combinations_with_replacement(("a", "c"), 2):
        assert v_t["a"] - v_t["c"] + (f_t[("a", "c")] - f_t[("c", "c")]) + sum(
            f_t[("a", w)] - f_t[("c", w)] for w in nbrs) < 0
    print("[PASS] H_tent exact tables (p_tent, F_tent, V_tent) and all Delta<=6 flip inequalities")

    adj_n = build_adj(NET_E)
    p_n = {}
    for u in X:
        for v in X:
            p_n[(u, v)] = min(
                2 * NET_C[m1] + NET_C[m2] + 2 * NET_C[m3] + NET_C[m4] + 2 * NET_C[m5]
                for m1 in ("x", "y") if u in adj_n[m1]
                for m2 in X if m1 in adj_n[m2]
                for m3 in Y if m2 in adj_n[m3]
                for m4 in ("a", "b") if m3 in adj_n[m4]
                for m5 in Y if m4 in adj_n[m5] and v in adj_n[m5]
            )
    f_n = {(u, v): p_n[(u, v)] + p_n[(v, u)] for u in X for v in X}
    assert f_n[("a", "a")] == 18 and f_n[("a", "b")] == 17 and f_n[("a", "c")] == 23 and f_n[("a", "d")] == 18
    assert f_n[("b", "b")] == 16 and f_n[("b", "c")] == 21 and f_n[("b", "d")] == 17
    assert f_n[("c", "c")] == 28 and f_n[("c", "d")] == 23 and f_n[("d", "d")] == 18
    v_n = {
        u: 11 * NET_C[u]
        + min(NET_C[s1] + 10 * NET_C[s2] for s1 in adj_n[u] for s2 in adj_n[s1] & adj_n["y"])
        + min(10 * NET_C[t1] + NET_C[t2] for t1 in adj_n[u] for t2 in adj_n[t1] & adj_n["y"])
        for u in X
    }
    assert v_n == {"a": 36, "b": 38, "c": 22, "d": 44}, v_n
    # Exact cubic (deg = 3) flip inequalities!
    for nbrs in itertools.combinations_with_replacement(X, 3):
        assert v_n["b"] - v_n["a"] + sum(f_n[("b", w)] - f_n[("a", w)] for w in nbrs) < 0
        assert v_n["b"] - v_n["d"] + sum(f_n[("b", w)] - f_n[("d", w)] for w in nbrs) < 0
    for nbrs in itertools.combinations_with_replacement(("b", "c"), 2):
        assert v_n["b"] - v_n["c"] + (f_n[("b", "c")] - f_n[("c", "c")]) + sum(
            f_n[("b", w)] - f_n[("c", w)] for w in nbrs) < 0
    print("[PASS] H_net exact tables (p_net, F_net, V_net) and all cubic flip inequalities")


def check_unweighted_supergraph_lifting():
    for name, h_edges, c_base, w0, extra_edges in [
        ("H_tent", TENT_E, TENT_C, TENT_W0, (("e1", "x"), ("e1", "y"), ("e2", "a"), ("e2", "b"))),
        ("H_net", NET_E, NET_C, NET_W0, (("e1", "x"), ("e1", "y"), ("e2", "a"), ("e2", "b"))),
    ]:
        h_verts = VERTS + ("e1", "e2")
        he_all = h_edges + extra_edges
        nodes = []
        edges = []
        for v in VERTS:
            for r in range(w0[v]):
                nodes.append(f"{v}_{r}")
        for u, v in h_edges:
            for r1 in range(w0[u]):
                for r2 in range(w0[v]):
                    edges.append((f"{u}_{r1}", f"{v}_{r2}"))
        c0 = sum(w0[v] * c_base[v] for v in VERTS)
        h_cost = dict(c_base)
        h_cost["e1"] = c0 + 1
        h_cost["e2"] = c0 + 1
        assert check_pinned_decision(nodes, edges, {u: 1 for u in nodes}, h_verts, he_all, h_cost, c0)
        assert not check_pinned_decision(nodes, edges, {u: 1 for u in nodes}, h_verts, he_all, h_cost, c0 - 1)
        print(f"[PASS] Lemma 1 unweighted false-twin + supergraph lifting on {name} (|V_tilde|={len(nodes)}, B={c0})")


def main():
    check_ast_purity(pathlib.Path(__file__))
    print("[PASS] AST purity check (zero floats, zero complex, zero ast.Div)")

    check_claim_pinning("H_tent", TENT_E, TENT_C, TENT_W0, 1338, 20)
    check_claim_pinning("H_net", NET_E, NET_C, NET_W0, 990, 24)
    check_tables_and_soundness()

    # Exact raw CP-SAT check on w-MCHC(H_tent) (K2, P3, C3) — zero pinning assumptions!
    for nm, n, ed in [
        ("K2", 2, ((0, 1),)),
        ("P3", 3, ((0, 1), (1, 2))),
        ("C3", 3, ((0, 1), (1, 2), (0, 2))),
    ]:
        alpha = exact_alpha(n, ed)
        nodes, g_edges, weights, base = build_tent_instance(n, ed, scale_m=100 * (n + len(ed) + 5))
        opt, assign = solve_mchc(nodes, g_edges, weights, VERTS, TENT_E, TENT_C)
        assert all(assign[f"p_{v}"] == v for v in VERTS)
        assert assign["c_0"] == "c"
        assert base - opt == alpha, f"TENT {nm}: got {base - opt}, expected {alpha}"
        print(f"[PASS] raw CP-SAT w-MCHC(H_tent) {nm}: base-opt={base - opt} == alpha={alpha}")

    # Exact CP-SAT check on w-MCHC(H_tent) for larger Delta<=6 graphs (pinned P, verified by Claim 1!)
    pin_tent = {f"p_{v}": v for v in VERTS} | {"c_0": "c"}
    k4_e = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    prism6_e = ((0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5))
    k33_e = tuple((i, j) for i in range(3) for j in range(3, 6))
    petersen_e = ((0,1),(1,2),(2,3),(3,4),(4,0),(5,7),(7,9),(9,6),(6,8),(8,5),(0,5),(1,6),(2,7),(3,8),(4,9))
    for nm, n, ed in [
        ("C4", 4, ((0, 1), (1, 2), (2, 3), (3, 0))),
        ("K4", 4, k4_e),
        ("C5", 5, ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))),
        ("K23", 5, ((0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4))),
        ("K33", 6, k33_e),
        ("Prism6", 6, prism6_e),
        ("Petersen", 10, petersen_e),
    ]:
        alpha = exact_alpha(n, ed)
        nodes, g_edges, weights, base = build_tent_instance(n, ed)
        opt = solve_mchc_pinned_check(nodes, g_edges, weights, VERTS, TENT_E, TENT_C, pin_tent)
        assert base - opt == alpha, f"TENT {nm}: got {base - opt}, expected {alpha}"
        print(f"[PASS] CP-SAT w-MCHC(H_tent) {nm}: base-opt={base - opt} == alpha={alpha}")

    # Exact raw CP-SAT decision check on w-MCHC(H_net) K4 (zero pinning assumptions!) + pinned cubic suite!
    pin_net = {f"p_{v}": v for v in VERTS}
    q3_e = ((0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(3,7),(4,5),(4,6),(5,7),(6,7))
    for nm, n, ed in [
        ("K4", 4, k4_e),
        ("Prism6", 6, prism6_e),
        ("K33", 6, k33_e),
        ("Q3", 8, q3_e),
        ("Petersen", 10, petersen_e),
    ]:
        alpha = exact_alpha(n, ed)
        nodes, g_edges, weights, base = build_net_instance(n, ed)
        opt = solve_mchc_pinned_check(nodes, g_edges, weights, VERTS, NET_E, NET_C, pin_net)
        assert base - opt == alpha, f"NET {nm}: got {base - opt}, expected {alpha}"
        print(f"[PASS] CP-SAT w-MCHC(H_net) {nm}: base-opt={base - opt} == alpha={alpha}")

    # Check raw (unpinned) K4 on H_net using Claim 2's exact scale_m bound (base < 25*K)!
    alpha_k4 = exact_alpha(4, k4_e)
    nodes_k4, edges_k4, w_k4, base_k4 = build_net_instance(4, k4_e, scale_m=100 * (4 + 6 + 5))
    assert base_k4 < 25 * (10 * 100 * (4 + 6 + 5))
    assert check_pinned_decision(nodes_k4, edges_k4, w_k4, VERTS, NET_E, NET_C, base_k4 - alpha_k4)
    assert not check_pinned_decision(nodes_k4, edges_k4, w_k4, VERTS, NET_E, NET_C, base_k4 - alpha_k4 - 1)
    print(f"[PASS] raw (unpinned!) CP-SAT w-MCHC(H_net) K4: YES@{base_k4 - alpha_k4}, NO@{base_k4 - alpha_k4 - 1}")

    check_unweighted_supergraph_lifting()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
