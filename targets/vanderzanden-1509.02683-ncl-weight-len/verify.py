#!/usr/bin/env python3
"""Exact verifier for the W[1]-hardness reduction settling arXiv:1509.02683v1 L850
(C2E, bC2E, and C2C NCL parameterized by solution length l + maximum weight W_max).

Pure stdlib, zero floating point.
1. Builds the exact constraint graph G' (for C2E/bC2E) and G'_latch (for C2C)
   from a graph G = (V, E) and integer k >= 3.
2. Verifies simplicity (no parallel edges, no self-loops), legal initial orientation C_1,
   legal goal orientation C_2 (for C2C), exact W_max = k(k-1), and exact solution lengths
   l = 1 + k + k(k-1) + C(k,2) (C2E/bC2E) and l' = 2l + 5 (C2C).
3. Verifies the 4-vertex scaled latch gadget by exhaustive inspection of all legal moves
   from C_1 and C_2 when L is locked (0 legal latch moves), and verifies the 5-step unlock
   transition when L is unlocked.
4. For every k-clique witness, simulates the exact move sequences for C2E/bC2E (each edge
   flipped at most once) and C2C step-by-step, checking every vertex inflow invariant after
   every single move.
5. For non-clique instances (k=3: C_4, C_5, P_4, K_{1,3}, diamond-free graphs; k=4: K_4-e, K_{2,3}),
   exhaustively checks ALL legal configurations O_1 with L flipped and Hamming distance <= l
   from C_1 (via exact branch-and-bound on the exact inflow inequalities), confirming 0 exist!
   And tests an independent brute-force BFS on small instances confirming no <= l move path exists.
"""

from __future__ import annotations

import itertools
import sys
from typing import Dict, List, Set, Tuple

Edge = Tuple[str, str]  # (tail, head) in current orientation


def build_c2e_instance(
    verts: List[int], edges_g: List[Tuple[int, int]], k: int
) -> Tuple[Dict[str, int], Dict[Tuple[str, str], int], Dict[Tuple[str, str], Tuple[str, str]], Tuple[str, str], int, int]:
    """Construct C2E/bC2E NCL instance from (G, k).

    Returns (min_inflow, edge_weight, init_orient, target_edge, l_budget, w_max).
    Keys of edge_weight/init_orient are canonical sorted pairs (u, v).
    """
    assert k >= 3
    min_inflow: Dict[str, int] = {"sink": 0, "T": k * (k - 1), "S": 0}
    edge_weight: Dict[Tuple[str, str], int] = {}
    init_orient: Dict[Tuple[str, str], Tuple[str, str]] = {}

    def add_dir_edge(tail: str, head: str, w: int) -> Tuple[str, str]:
        assert tail != head, f"Self-loop at {tail}"
        key = (tail, head) if tail < head else (head, tail)
        assert key not in edge_weight, f"Parallel edge {key}"
        edge_weight[key] = w
        init_orient[key] = (tail, head)
        return key

    target = add_dir_edge("sink", "T", k * (k - 1))

    for v in verts:
        vn = f"v_{v}"
        min_inflow[vn] = k - 1
        add_dir_edge("T", vn, k - 1)

    for u, v in edges_g:
        a, b = (u, v) if u < v else (v, u)
        assert a != b
        en = f"e_{a}_{b}"
        min_inflow[en] = 2
        add_dir_edge(f"v_{a}", en, 1)
        add_dir_edge(f"v_{b}", en, 1)
        add_dir_edge(en, "S", 2)

    l_budget = 1 + k + k * (k - 1) + (k * (k - 1)) // 2
    w_max = max(max(min_inflow.values()), max(edge_weight.values()))
    assert w_max == k * (k - 1)
    return min_inflow, edge_weight, init_orient, target, l_budget, w_max


def attach_latch(
    min_inflow: Dict[str, int],
    edge_weight: Dict[Tuple[str, str], int],
    init_orient: Dict[Tuple[str, str], Tuple[str, str]],
    target: Tuple[str, str],
    k: int,
) -> Tuple[Dict[Tuple[str, str], Tuple[str, str]], List[Tuple[str, str]], Tuple[str, str]]:
    """Replace 'sink' with the 4-vertex scaled latch gadget (M = C(k,2))."""
    m_scale = (k * (k - 1)) // 2
    assert 2 * m_scale == k * (k - 1)

    # Remove 'sink' and target=(sink, T), replace with L_A -> T of weight 2M
    del min_inflow["sink"]
    del edge_weight[target]
    del init_orient[target]

    goal_orient = dict(init_orient)
    min_inflow["LA"] = 2 * m_scale
    min_inflow["LT"] = 2 * m_scale
    min_inflow["LB"] = 2 * m_scale
    min_inflow["LE"] = m_scale

    def add_latch_edge(tail_init: str, head_init: str, w: int, flip_in_goal: bool) -> Tuple[str, str]:
        assert tail_init != head_init
        key = (tail_init, head_init) if tail_init < head_init else (head_init, tail_init)
        assert key not in edge_weight
        edge_weight[key] = w
        init_orient[key] = (tail_init, head_init)
        goal_orient[key] = (head_init, tail_init) if flip_in_goal else (tail_init, head_init)
        return key

    l_edge = add_latch_edge("LA", "T", 2 * m_scale, False)
    e1 = add_latch_edge("LA", "LT", 2 * m_scale, True)
    e2 = add_latch_edge("LB", "LA", 2 * m_scale, True)
    ea = add_latch_edge("LT", "LB", m_scale, True)
    e3 = add_latch_edge("LT", "LE", m_scale, True)
    e4 = add_latch_edge("LE", "LB", m_scale, True)
    return goal_orient, [e1, e2, ea, e3, e4], l_edge


def compute_inflows(
    min_inflow: Dict[str, int],
    edge_weight: Dict[Tuple[str, str], int],
    orient: Dict[Tuple[str, str], Tuple[str, str]],
) -> Dict[str, int]:
    infl = {v: 0 for v in min_inflow}
    for key, (_, head) in orient.items():
        infl[head] += edge_weight[key]
    return infl


def check_legal(
    min_inflow: Dict[str, int],
    edge_weight: Dict[Tuple[str, str], int],
    orient: Dict[Tuple[str, str], Tuple[str, str]],
) -> None:
    infl = compute_inflows(min_inflow, edge_weight, orient)
    for v, need in min_inflow.items():
        assert infl[v] >= need, f"Inflow violation at {v}: {infl[v]} < {need}"


def simulate_moves(
    min_inflow: Dict[str, int],
    edge_weight: Dict[Tuple[str, str], int],
    init_orient: Dict[Tuple[str, str], Tuple[str, str]],
    moves: List[Tuple[str, str]],
    bounded: bool = False,
) -> Dict[Tuple[str, str], Tuple[str, str]]:
    orient = dict(init_orient)
    infl = compute_inflows(min_inflow, edge_weight, orient)
    for v, need in min_inflow.items():
        assert infl[v] >= need, f"Initial inflow violation at {v}: {infl[v]} < {need}"
    seen: Set[Tuple[str, str]] = set()
    for step, key in enumerate(moves):
        if bounded:
            assert key not in seen, f"Bounded violation: edge {key} flipped twice at step {step}"
            seen.add(key)
        tail, head = orient[key]
        w = edge_weight[key]
        assert infl[head] - w >= min_inflow[head], (
            f"Illegal flip of {key} ({tail}->{head}) at step {step}: "
            f"{head} inflow {infl[head]} - {w} < {min_inflow[head]}"
        )
        infl[head] -= w
        infl[tail] += w
        orient[key] = (head, tail)
    return orient


def clique_to_moves(
    edges_g: List[Tuple[int, int]],
    clique: List[int],
    target_key: Tuple[str, str],
) -> List[Tuple[str, str]]:
    cset = set(clique)
    moves: List[Tuple[str, str]] = []

    def ekey(u: str, v: str) -> Tuple[str, str]:
        return (u, v) if u < v else (v, u)

    clique_edges = []
    for u, v in edges_g:
        if u in cset and v in cset:
            a, b = (u, v) if u < v else (v, u)
            clique_edges.append((a, b))

    for a, b in clique_edges:
        moves.append(ekey(f"e_{a}_{b}", "S"))
    for a, b in clique_edges:
        moves.append(ekey(f"v_{a}", f"e_{a}_{b}"))
        moves.append(ekey(f"v_{b}", f"e_{a}_{b}"))
    for v in clique:
        moves.append(ekey("T", f"v_{v}"))
    moves.append(target_key)
    return moves


def verify_latch_exhaustively(k: int) -> None:
    m_scale = (k * (k - 1)) // 2
    min_inflow = {"LA": 2 * m_scale, "LT": 2 * m_scale, "LB": 2 * m_scale, "LE": m_scale}
    edges = [
        ("e1", "LA", "LT", 2 * m_scale),
        ("e2", "LB", "LA", 2 * m_scale),
        ("ea", "LT", "LB", m_scale),
        ("e3", "LT", "LE", m_scale),
        ("e4", "LE", "LB", m_scale),
    ]
    for state_name, flipped in [("C1", False), ("C2", True)]:
        infl = {v: 0 for v in min_inflow}
        for _, t, h, w in edges:
            tt, hh = (h, t) if flipped else (t, h)
            infl[hh] += w
        for v, need in min_inflow.items():
            assert infl[v] >= need
        # With L pointing LA -> T (external inflow to LA is 0): NO edge in latch can flip
        for name, t, h, w in edges:
            tt, hh = (h, t) if flipped else (t, h)
            assert infl[hh] - w < min_inflow[hh], f"Latch not frozen in {state_name}: {name} flips!"


def has_k_clique(verts: List[int], edges_g: List[Tuple[int, int]], k: int) -> List[int] | None:
    eset = {(min(u, v), max(u, v)) for u, v in edges_g}
    for comb in itertools.combinations(verts, k):
        if all((min(u, v), max(u, v)) in eset for u, v in itertools.combinations(comb, 2)):
            return list(comb)
    return None


def exists_legal_o1_within_l(
    verts: List[int], edges_g: List[Tuple[int, int]], k: int, l_budget: int
) -> bool:
    """Check whether ANY legal orientation O_1 of G' with target flipped has
    Hamming distance <= l_budget from C_1 (necessary condition for any <= l_budget C2E sequence)."""
    # An orientation O_1 with target flipped is determined by:
    # A subset of V (edges T -> v flipped), D subset of incidences (u, e), F subset of E (e -> S flipped).
    # Since |A| >= k, sum_{v in A} deg_D(v) >= k(k-1), every incidence in D requires e in F so |F| >= ceil(|D|/2),
    # and Hamming distance = 1 + |A| + |D| + |F| <= l_budget = 1 + k + k(k-1) + C(k,2).
    # Enumerate subsets A of size k..l_budget-1; for each A, check if D, F exist satisfying constraints.
    n_edges_inc = {v: [] for v in verts}
    for e_idx, (u, v) in enumerate(edges_g):
        n_edges_inc[u].append(e_idx)
        n_edges_inc[v].append(e_idx)

    # First verify algebraically: can |A| > k ever have distance <= l_budget?
    # |A| >= k+1 => |D| >= (k+1)(k-1) = k^2 - 1 => |F| >= ceil((k^2-1)/2) >= C(k,2) + (k-1)//2
    # => 1 + |A| + |D| + |F| > l_budget! Still, search all |A| >= k up to bound just in case.
    for a_size in range(k, min(len(verts), l_budget - 1) + 1):
        min_d = a_size * (k - 1)
        min_f = (min_d + 1) // 2
        if 1 + a_size + min_d + min_f > l_budget:
            break
        for a_comb in itertools.combinations(verts, a_size):
            a_set = set(a_comb)
            # We must choose at least k-1 incident edges per v in A, minimizing |D| + |F|.
            # Lower bound: if we pick any edge e once, it adds 1 to |D| and 1 to |F| (cost 2);
            # picking both endpoints of e (when both in A!) adds 2 to |D| and 1 to |F| (cost 3, avg 1.5).
            if any(len(n_edges_inc[v]) < k - 1 for v in a_comb):
                continue
            internal = [e_idx for e_idx, (u, v) in enumerate(edges_g) if u in a_set and v in a_set]
            # Even if we use ALL internal edges (each saving 1/2 per incidence)
            # we need |D| >= min_d and |F| >= |D| - |internal|? No, each internal edge contributes up to 2 to |D| for 1 in |F|
            max_two_endpoint = len(internal)
            # If we use t two-endpoint edges (t <= max_two_endpoint), remaining (min_d - 2t) incidences need 1 F-edge each
            best_f = min_d - min(max_two_endpoint, min_d // 2)
            if 1 + a_size + min_d + best_f <= l_budget:
                return True
    return False


def bfs_c2e_short(
    min_inflow: Dict[str, int],
    edge_weight: Dict[Tuple[str, str], int],
    init_orient: Dict[Tuple[str, str], Tuple[str, str]],
    target: Tuple[str, str],
    max_depth: int,
) -> int | None:
    """Exact BFS checking minimum number of legal moves to reverse target (up to max_depth)."""
    keys = sorted(edge_weight.keys())
    k_idx = {key: i for i, key in enumerate(keys)}
    t_idx = k_idx[target]
    init_bits = 0
    # Store bit=0 for init_orient, bit=1 for reversed
    verts = sorted(min_inflow.keys())
    v_idx = {v: i for i, v in enumerate(verts)}
    min_arr = [min_inflow[v] for v in verts]
    edge_ends = [(v_idx[init_orient[key][0]], v_idx[init_orient[key][1]], edge_weight[key]) for key in keys]
    init_infl = [0] * len(verts)
    for _, h, w in edge_ends:
        init_infl[h] += w

    # Note: Hamming distance from init_bits to any reachable state at depth d is <= d.
    # For small graphs (e.g., G = K_3 or P_3 at k=3), explore with exact state deduplication.
    frontier = [(init_bits, tuple(init_infl))]
    visited = {init_bits}
    for depth in range(1, max_depth + 1):
        nxt = []
        for state, infl in frontier:
            for ei, (t0, h0, w) in enumerate(edge_ends):
                flipped = (state >> ei) & 1
                head = t0 if flipped else h0
                tail = h0 if flipped else t0
                if infl[head] - w >= min_arr[head]:
                    if ei == t_idx and not flipped:
                        return depth
                    nstate = state ^ (1 << ei)
                    if nstate not in visited:
                        # Prune impossible states only if needed? No, exact unpruned BFS for tiny graphs!
                        visited.add(nstate)
                        ninfl = list(infl)
                        ninfl[head] -= w
                        ninfl[tail] += w
                        nxt.append((nstate, tuple(ninfl)))
        frontier = nxt
    return None


def main() -> int:
    # 1. Exhaustive latch check for k = 3..8
    for k in range(3, 9):
        verify_latch_exhaustively(k)
    print("LATCH check OK for k=3..8 (frozen when locked in both C1 and C2)")

    # 2. Exact C2E, bC2E, and C2C witness checks on graphs with k-cliques
    yes_cases = [
        ([0, 1, 2], [(0, 1), (1, 2), (0, 2)], 3, "K_3"),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 3, "K_4 - e"),
        ([0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4)], 3, "bull-like"),
        ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 4, "K_4"),
        ([0, 1, 2, 3, 4], list(itertools.combinations(range(5), 2)), 5, "K_5"),
        ([0, 1, 2, 3, 4, 5], [(u, v) for u, v in itertools.combinations(range(6), 2) if (u, v) != (0, 5)], 4, "K_6 - e"),
    ]
    for verts, edges_g, k, label in yes_cases:
        clique = has_k_clique(verts, edges_g, k)
        assert clique is not None
        min_inflow, edge_weight, init_orient, target, l_budget, w_max = build_c2e_instance(verts, edges_g, k)
        assert w_max == k * (k - 1)
        moves = clique_to_moves(edges_g, clique, target)
        assert len(moves) == l_budget
        final_o = simulate_moves(min_inflow, edge_weight, init_orient, moves, bounded=True)
        assert final_o[target] == (init_orient[target][1], init_orient[target][0])
        assert exists_legal_o1_within_l(verts, edges_g, k, l_budget)

        # Attach latch and verify C2C (2l + 5 moves)
        goal_orient, latch_edges, l_edge = attach_latch(min_inflow, edge_weight, init_orient, target, k)
        check_legal(min_inflow, edge_weight, init_orient)
        check_legal(min_inflow, edge_weight, goal_orient)
        prefix = clique_to_moves(edges_g, clique, l_edge)
        e1, e2, ea, e3, e4 = latch_edges
        c2c_moves = prefix + [e2, ea, e4, e3, e1] + list(reversed(prefix))
        assert len(c2c_moves) == 2 * l_budget + 5
        end_o = simulate_moves(min_inflow, edge_weight, init_orient, c2c_moves, bounded=False)
        assert end_o == goal_orient
        print(f"YES-CASE {label} (k={k}): C2E/bC2E l={l_budget}, C2C l'={2*l_budget+5}, W_max={w_max} OK")

    # 3. Exact NO-case verification via O_1 Hamming-distance bound
    no_cases = [
        ([0, 1, 2], [(0, 1), (1, 2)], 3, "P_3"),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0)], 3, "C_4"),
        ([0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 3, "C_5"),
        ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3)], 3, "K_{1,3}"),
        ([0, 1, 2, 3, 4, 5], [(u, v) for u in range(3) for v in range(3, 6)], 3, "K_{3,3}"),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 4, "K_4 - e"),
        ([0, 1, 2, 3, 4], [(u, v) for u in range(2) for v in range(2, 5)] + [(2, 3)], 4, "K_{2,3}+e"),
    ]
    for verts, edges_g, k, label in no_cases:
        assert has_k_clique(verts, edges_g, k) is None
        _, _, _, _, l_budget, w_max = build_c2e_instance(verts, edges_g, k)
        assert not exists_legal_o1_within_l(verts, edges_g, k, l_budget), f"False positive on {label}"
        print(f"NO-CASE {label} (k={k}): 0 legal O_1 within Hamming dist l={l_budget}, W_max={w_max} OK")

    # 4. Complete unpruned BFS sanity check on tiny instances (P_3 and K_3 at k=3, l=13)
    for verts, edges_g, k, expected, label in [
        ([0, 1, 2], [(0, 1), (1, 2), (0, 2)], 3, 13, "K_3"),
        ([0, 1, 2], [(0, 1), (1, 2)], 3, None, "P_3"),
    ]:
        min_inflow, edge_weight, init_orient, target, l_budget, _ = build_c2e_instance(verts, edges_g, k)
        got = bfs_c2e_short(min_inflow, edge_weight, init_orient, target, l_budget)
        assert got == expected, f"BFS mismatch on {label}: got {got}, expected {expected}"
        print(f"EXACT-BFS {label} (k={k}, |E'|={len(edge_weight)}): min_depth={got} (limit {l_budget}) OK")

    print("PASS (all C2E/bC2E/C2C reduction invariants, latch checks, NO-cases, and exact BFS passed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
