"""Exact pure-integer verifier for the Farzad-Olver-Vetta (CJTCS 2008, Art. 1)
multicommodity timestamp-game counterexample.

Verifies:
  Suite 0: Hardened AST self-audit (strictly integer stdlib; zero floating-point,
           division, power, dynamic-exec, or forbidden-module constructs).
  Suite 1: Graph topology, exact DFS enumeration of all simple s_j-t_j paths,
           and order-4 rotational automorphism.
  Suite 2: Exact Section 2.2 timestamp simulation under Equation (2) integral
           latency f_e(x) = a_e * x across all 16 simple-path profiles, under
           both tie-breaking orders, checking exact antiderivative identity,
           strict tie-freeness (min gap = 4), exact 4x4 cost table, best-response
           4-cycle, and zero pure Nash equilibria.
  Suite 3: Strictly distinct starting times tau = (0, 1) (min gap = 3, zero PNE).
  Suite 4: Non-simple s_j-t_j walk lower bound (>= 23) and short-path upper bound
           (<= 9) against all bounded walks up to length 17, plus exact simulation
           over all walk profiles with at most 1 full cycle (zero PNE).
  Suite 5: Alternative p. 5 delay conventions: post-load f_e(x+1) on f_e(x) = a_e*x,
           and affine f_e(x) = a_e*(x+1) simultaneously under integral Eq. (2),
           pre-load f_e(x), and post-load f_e(x+1) (all zero ties, zero PNE).
  Suite 6: Positive controls verifying that the exact same simulator finds PNEs
           in both the single-commodity version and the global-priority version
           on the same directed graph.
"""

import ast
from pathlib import Path
import sys


ALLOWED_IMPORTS = {
    "ast",
    "pathlib",
    "sys",
}

FORBIDDEN_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "eval",
    "exec",
    "compile",
    "__import__",
    "pow",
}


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    violations.append(f"line {node.lineno}: import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                violations.append(f"line {node.lineno}: from {node.module} import ...")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                violations.append(f"line {node.lineno}: non-integer literal {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                violations.append(f"line {node.lineno}: forbidden op {type(node.op).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                violations.append(f"line {node.lineno}: forbidden name {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                violations.append(f"line {node.lineno}: forbidden attr {node.attr}")
    if violations:
        raise AssertionError("AST self-audit failed:\n" + "\n".join(violations))


# Store half-slopes b_e so that a_e = 2 * b_e in {2, 6}.
# Then int_x^{x+1} (2 * b_e * z) dz = b_e * ((x + 1)^2 - x^2) = b_e * (2 * x + 1).
HALF_SLOPES = {
    # Shared ring edges e_i = (u_i, v_i), a_e = 2
    ("u0", "v0"): 1,
    ("u1", "v1"): 1,
    ("u2", "v2"): 1,
    ("u3", "v3"): 1,
    # Connector edges c_i = (v_i, u_{i+1}), a_e = 6
    ("v0", "u1"): 3,
    ("v1", "u2"): 3,
    ("v2", "u3"): 3,
    ("v3", "u0"): 3,
    # Entry edges, a_e = 2
    ("s1", "u0"): 1,
    ("s1", "u2"): 1,
    ("s2", "u1"): 1,
    ("s2", "u3"): 1,
    # Exit edges, a_e = 2
    ("v1", "t1"): 1,
    ("v3", "t1"): 1,
    ("v2", "t2"): 1,
    ("v0", "t2"): 1,
}

VERTICES = (
    "s1", "t1", "s2", "t2",
    "u0", "v0", "u1", "v1", "u2", "v2", "u3", "v3",
)

ROTATE_VERTEX = {
    "s1": "s2", "s2": "s1",
    "t1": "t2", "t2": "t1",
    "u0": "u1", "u1": "u2", "u2": "u3", "u3": "u0",
    "v0": "v1", "v1": "v2", "v2": "v3", "v3": "v0",
}


def build_adj(edge_map):
    adj = {v: [] for v in VERTICES}
    for u, v in edge_map:
        adj[u].append(v)
    for v in adj:
        adj[v].sort()
    return adj


def enumerate_simple_paths(adj, start, goal):
    found = []

    def dfs(curr, path, seen):
        if curr == goal:
            found.append(tuple(path))
            return
        for nxt in adj[curr]:
            if nxt not in seen:
                seen.add(nxt)
                path.append(nxt)
                dfs(nxt, path, seen)
                path.pop()
                seen.remove(nxt)

    dfs(start, [start], {start})
    return found


def enumerate_walks_up_to_edges(adj, start, goal, max_edges):
    found = []

    def dfs(curr, path):
        if curr == goal:
            found.append(tuple(path))
            return
        if len(path) - 1 >= max_edges:
            return
        for nxt in adj[curr]:
            path.append(nxt)
            dfs(nxt, path)
            path.pop()

    dfs(start, [start])
    return found


def edge_delay(half_slope: int, prior_load: int, mode: str) -> int:
    """Exact integer edge cost/delay for unit-weight player (w = 1)."""
    a = 2 * half_slope
    x = prior_load
    if mode == "integral_linear":
        # int_x^{x+1} (a * z) dz = half_slope * ((x+1)*(x+1) - x*x)
        val = half_slope * (2 * x + 1)
        assert 2 * val == a * ((x + 1) * (x + 1) - x * x)
        return val
    if mode == "postload_linear":
        # f_e(x + 1) = a * (x + 1)
        return a * (x + 1)
    if mode == "preload_affine":
        # f_e(x) for f_e(z) = a * (z + 1)
        return a * (x + 1)
    if mode == "integral_affine":
        # int_x^{x+1} a * (z + 1) dz = half_slope * ((x+2)^2 - (x+1)^2) = half_slope * (2x + 3)
        val = half_slope * (2 * x + 3)
        assert 2 * val == a * ((x + 2) * (x + 2) - (x + 1) * (x + 1))
        return val
    if mode == "postload_affine":
        # f_e(x + 1) for f_e(z) = a * (z + 1)
        return a * (x + 2)
    raise ValueError(f"Unknown mode: {mode}")


def simulate_timestamp_game(walk1, walk2, tau, mode="integral_linear", tie_order=(0, 1)):
    """Exact Section 2.2 timestamp simulation for 2 unweighted players.

    Returns:
      costs: (C_1, C_2)
      shared_ties: list of (edge, timestamp) where both players simultaneously
                   sit at the tail of the same edge
      shared_events: dict mapping shared edge -> list of (player, arrival_time, load, delay)
    """
    edge_seqs = [
        tuple((walk1[i], walk1[i + 1]) for i in range(len(walk1) - 1)),
        tuple((walk2[i], walk2[i + 1]) for i in range(len(walk2) - 1)),
    ]
    shared_set = set(edge_seqs[0]) & set(edge_seqs[1])
    shared_events = {e: [] for e in shared_set}
    shared_ties = []

    idx = [0, 0]
    time = [tau[0], tau[1]]
    load = {e: 0 for e in HALF_SLOPES}

    while idx[0] < len(edge_seqs[0]) or idx[1] < len(edge_seqs[1]):
        active = [j for j in (0, 1) if idx[j] < len(edge_seqs[j])]
        if len(active) == 2 and time[0] == time[1]:
            if edge_seqs[0][idx[0]] == edge_seqs[1][idx[1]]:
                shared_ties.append((edge_seqs[0][idx[0]], time[0]))
        if len(active) == 2:
            if time[0] < time[1]:
                j = 0
            elif time[1] < time[0]:
                j = 1
            else:
                j = tie_order[0]
        else:
            j = active[0]

        e = edge_seqs[j][idx[j]]
        x = load[e]
        dt = edge_delay(HALF_SLOPES[e], x, mode)
        if e in shared_set:
            shared_events[e].append((j, time[j], x, dt))
        load[e] += 1
        time[j] += dt
        idx[j] += 1

    costs = (time[0] - tau[0], time[1] - tau[1])
    return costs, shared_ties, shared_events


def find_pnes(strats1, strats2, cost_mat):
    pnes = []
    for i in range(len(strats1)):
        for j in range(len(strats2)):
            c1, c2 = cost_mat[(i, j)]
            br1 = min(cost_mat[(i2, j)][0] for i2 in range(len(strats1)))
            br2 = min(cost_mat[(i, j2)][1] for j2 in range(len(strats2)))
            if c1 == br1 and c2 == br2:
                pnes.append((i, j))
    return pnes


def suite_1_graph_and_paths():
    assert len(VERTICES) == 12
    assert len(HALF_SLOPES) == 16
    for u, v in HALF_SLOPES:
        assert u in VERTICES and v in VERTICES
        # Verify order-4 rotational automorphism preserves directed edges and slopes
        ru, rv = ROTATE_VERTEX[u], ROTATE_VERTEX[v]
        assert (ru, rv) in HALF_SLOPES
        assert HALF_SLOPES[(ru, rv)] == HALF_SLOPES[(u, v)]

    adj = build_adj(HALF_SLOPES)
    p1 = enumerate_simple_paths(adj, "s1", "t1")
    p2 = enumerate_simple_paths(adj, "s2", "t2")
    assert len(p1) == 4 and len(p2) == 4

    expected_p1 = {
        ("s1", "u0", "v0", "u1", "v1", "t1"),
        ("s1", "u2", "v2", "u3", "v3", "t1"),
        ("s1", "u0", "v0", "u1", "v1", "u2", "v2", "u3", "v3", "t1"),
        ("s1", "u2", "v2", "u3", "v3", "u0", "v0", "u1", "v1", "t1"),
    }
    expected_p2 = {
        ("s2", "u1", "v1", "u2", "v2", "t2"),
        ("s2", "u3", "v3", "u0", "v0", "t2"),
        ("s2", "u1", "v1", "u2", "v2", "u3", "v3", "u0", "v0", "t2"),
        ("s2", "u3", "v3", "u0", "v0", "u1", "v1", "u2", "v2", "t2"),
    }
    assert set(p1) == expected_p1
    assert set(p2) == expected_p2
    print("SUITE1_OK vertices=12 edges=16 simple_paths=(4,4) rot_automorphism=4")


def suite_2_primary_timestamp_game():
    s1_0 = ("s1", "u0", "v0", "u1", "v1", "t1")
    s1_2 = ("s1", "u2", "v2", "u3", "v3", "t1")
    l1_0 = ("s1", "u0", "v0", "u1", "v1", "u2", "v2", "u3", "v3", "t1")
    l1_2 = ("s1", "u2", "v2", "u3", "v3", "u0", "v0", "u1", "v1", "t1")

    s2_1 = ("s2", "u1", "v1", "u2", "v2", "t2")
    s2_3 = ("s2", "u3", "v3", "u0", "v0", "t2")
    l2_1 = ("s2", "u1", "v1", "u2", "v2", "u3", "v3", "u0", "v0", "t2")
    l2_3 = ("s2", "u3", "v3", "u0", "v0", "u1", "v1", "u2", "v2", "t2")

    p1 = [s1_0, s1_2, l1_0, l1_2]
    p2 = [s2_1, s2_3, l2_1, l2_3]

    expected_costs = {
        (0, 0): (9, 7),  (0, 1): (7, 9),  (0, 2): (9, 17), (0, 3): (7, 25),
        (1, 0): (7, 9),  (1, 1): (9, 7),  (1, 2): (7, 25), (1, 3): (9, 17),
        (2, 0): (25, 7), (2, 1): (17, 9), (2, 2): (33, 17), (2, 3): (17, 33),
        (3, 0): (17, 9), (3, 1): (25, 7), (3, 2): (17, 33), (3, 3): (33, 17),
    }

    cost_mat = {}
    min_gap = None
    shared_edge_checks = 0
    for i, path1 in enumerate(p1):
        for j, path2 in enumerate(p2):
            c_a, ties_a, ev_a = simulate_timestamp_game(
                path1, path2, tau=(0, 0), mode="integral_linear", tie_order=(0, 1)
            )
            c_b, ties_b, ev_b = simulate_timestamp_game(
                path1, path2, tau=(0, 0), mode="integral_linear", tie_order=(1, 0)
            )
            assert c_a == c_b == expected_costs[(i, j)]
            assert ties_a == [] and ties_b == []
            assert ev_a == ev_b
            for e, recs in ev_a.items():
                assert len(recs) == 2
                gap = abs(recs[0][1] - recs[1][1])
                assert gap > 0
                shared_edge_checks += 1
                if min_gap is None or gap < min_gap:
                    min_gap = gap
            cost_mat[(i, j)] = c_a

    pnes = find_pnes(p1, p2, cost_mat)
    assert pnes == []
    assert min_gap == 4

    # Verify strict best-response 4-cycle on short-path profiles:
    # (S1_0, S2_1) -> (S1_2, S2_1) -> (S1_2, S2_3) -> (S1_0, S2_3) -> (S1_0, S2_1)
    assert cost_mat[(0, 0)][0] == 9 and cost_mat[(1, 0)][0] == 7
    assert cost_mat[(1, 0)][1] == 9 and cost_mat[(1, 1)][1] == 7
    assert cost_mat[(1, 1)][0] == 9 and cost_mat[(0, 1)][0] == 7
    assert cost_mat[(0, 1)][1] == 9 and cost_mat[(0, 0)][1] == 7

    # Every profile has best-response cost 7 for both players
    for j in range(4):
        assert min(cost_mat[(i, j)][0] for i in range(4)) == 7
    for i in range(4):
        assert min(cost_mat[(i, j)][1] for j in range(4)) == 7

    print(
        f"SUITE2_OK profiles=16 shared_checks={shared_edge_checks} "
        f"ties=0 min_gap={min_gap} pne_count=0"
    )
    return p1, p2, cost_mat


def suite_3_distinct_start_times(p1, p2, primary_mat):
    cost_mat = {}
    min_gap = None
    for i, path1 in enumerate(p1):
        for j, path2 in enumerate(p2):
            c_a, ties_a, ev_a = simulate_timestamp_game(
                path1, path2, tau=(0, 1), mode="integral_linear", tie_order=(0, 1)
            )
            c_b, ties_b, ev_b = simulate_timestamp_game(
                path1, path2, tau=(0, 1), mode="integral_linear", tie_order=(1, 0)
            )
            assert c_a == c_b == primary_mat[(i, j)]
            assert ties_a == [] and ties_b == []
            assert ev_a == ev_b
            for recs in ev_a.values():
                gap = abs(recs[0][1] - recs[1][1])
                assert gap > 0
                if min_gap is None or gap < min_gap:
                    min_gap = gap
            cost_mat[(i, j)] = c_a
    assert find_pnes(p1, p2, cost_mat) == []
    assert min_gap == 3
    print(f"SUITE3_OK distinct_tau=(0,1) ties=0 min_gap={min_gap} pne_count=0")


def suite_4_nonsimple_walks():
    adj = build_adj(HALF_SLOPES)
    w1_all = enumerate_walks_up_to_edges(adj, "s1", "t1", max_edges=17)
    w2_all = enumerate_walks_up_to_edges(adj, "s2", "t2", max_edges=17)
    # Lengths 5 (2), 9 (2), 13 (2), 17 (2) => 8 walks each
    assert len(w1_all) == 8 and len(w2_all) == 8

    s1_0 = ("s1", "u0", "v0", "u1", "v1", "t1")
    s2_1 = ("s2", "u1", "v1", "u2", "v2", "t2")

    # Verify every non-simple walk has unloaded cost >= 23
    min_nonsimple_unloaded = None
    for w in w1_all + w2_all:
        is_simple = len(set(w)) == len(w)
        unloaded = sum(
            edge_delay(HALF_SLOPES[(w[k], w[k + 1])], 0, "integral_linear")
            for k in range(len(w) - 1)
        )
        if not is_simple:
            assert unloaded >= 23
            if min_nonsimple_unloaded is None or unloaded < min_nonsimple_unloaded:
                min_nonsimple_unloaded = unloaded
    assert min_nonsimple_unloaded == 23

    # Verify S1_0 costs <= 9 against EVERY bounded walk of Player 2,
    # and S2_1 costs <= 9 against EVERY bounded walk of Player 1.
    max_s1_cost = 0
    for w2 in w2_all:
        c, _, _ = simulate_timestamp_game(s1_0, w2, tau=(0, 0), mode="integral_linear")
        if c[0] > max_s1_cost:
            max_s1_cost = c[0]
        assert c[0] <= 9
    max_s2_cost = 0
    for w1 in w1_all:
        c, _, _ = simulate_timestamp_game(w1, s2_1, tau=(0, 0), mode="integral_linear")
        if c[1] > max_s2_cost:
            max_s2_cost = c[1]
        assert c[1] <= 9

    # Exhaustively simulate all 8x8 = 64 bounded walk profiles: zero PNE
    walk_mat = {}
    for i, w1 in enumerate(w1_all):
        for j, w2 in enumerate(w2_all):
            c, _, _ = simulate_timestamp_game(w1, w2, tau=(0, 0), mode="integral_linear")
            walk_mat[(i, j)] = c
    assert find_pnes(w1_all, w2_all, walk_mat) == []
    print(
        f"SUITE4_OK walks=(8,8) profiles=64 min_nonsimple={min_nonsimple_unloaded} "
        f"max_short_vs_walk=({max_s1_cost},{max_s2_cost}) pne_count=0"
    )


def suite_5_alternative_delay_conventions(p1, p2):
    modes = [
        ("postload_linear", 8),
        ("preload_affine", 8),
        ("integral_affine", 12),
        ("postload_affine", 16),
    ]
    results = []
    for mode, expected_gap in modes:
        cost_mat = {}
        min_gap = None
        for i, path1 in enumerate(p1):
            for j, path2 in enumerate(p2):
                c_a, ties_a, ev_a = simulate_timestamp_game(
                    path1, path2, tau=(0, 0), mode=mode, tie_order=(0, 1)
                )
                c_b, ties_b, ev_b = simulate_timestamp_game(
                    path1, path2, tau=(0, 0), mode=mode, tie_order=(1, 0)
                )
                assert c_a == c_b and ties_a == [] and ties_b == [] and ev_a == ev_b
                for recs in ev_a.values():
                    gap = abs(recs[0][1] - recs[1][1])
                    assert gap > 0
                    if min_gap is None or gap < min_gap:
                        min_gap = gap
                cost_mat[(i, j)] = c_a
        assert min_gap == expected_gap
        assert find_pnes(p1, p2, cost_mat) == []
        results.append(f"{mode}:gap={min_gap}")
    print("SUITE5_OK " + " ".join(results) + " all_pne_count=0")


def suite_6_positive_controls(p1, p2):
    # Control A: Single-commodity timestamp game (both players route s1 -> t1, tau=(0,1))
    sc_mat = {}
    for i, path1 in enumerate(p1):
        for j, path2 in enumerate(p1):
            c, ties, _ = simulate_timestamp_game(
                path1, path2, tau=(0, 1), mode="integral_linear", tie_order=(0, 1)
            )
            assert ties == []
            sc_mat[(i, j)] = c
    sc_pnes = find_pnes(p1, p1, sc_mat)
    assert len(sc_pnes) >= 2

    # Control B: Global-priority game (1 > 2 on every edge) on the exact same 2-commodity graph
    gp_mat = {}
    for i, path1 in enumerate(p1):
        edges1 = set((path1[k], path1[k + 1]) for k in range(len(path1) - 1))
        c1 = sum(edge_delay(HALF_SLOPES[e], 0, "integral_linear") for e in edges1)
        for j, path2 in enumerate(p2):
            edges2 = set((path2[k], path2[k + 1]) for k in range(len(path2) - 1))
            c2 = sum(
                edge_delay(HALF_SLOPES[e], 1 if e in edges1 else 0, "integral_linear")
                for e in edges2
            )
            gp_mat[(i, j)] = (c1, c2)
    gp_pnes = find_pnes(p1, p2, gp_mat)
    assert len(gp_pnes) >= 2
    print(
        f"SUITE6_OK single_commodity_pnes={len(sc_pnes)} "
        f"global_priority_pnes={len(gp_pnes)}"
    )


def main() -> int:
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    suite_1_graph_and_paths()
    p1, p2, primary_mat = suite_2_primary_timestamp_game()
    suite_3_distinct_start_times(p1, p2, primary_mat)
    suite_4_nonsimple_walks()
    suite_5_alternative_delay_conventions(p1, p2)
    suite_6_positive_controls(p1, p2)
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
