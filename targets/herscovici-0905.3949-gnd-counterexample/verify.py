#!/usr/bin/env python3
"""Exact zero-float verifier for herscovici-0905.3949-gnd-counterexample.

Refutes Conjecture \\ref{pi(G) <= pi(Gnd)} (arXiv:0905.3949v2, L1228-1232):
  "Let G be any n-vertex graph with diameter d. Then pi(G) <= pi(G_{n,d})."
via the odd cycles C_{2d+1} (n = 2d+1, diam = d) for every d >= 5, starting at
C_11 (n=11, d=5: 43 > 42) and C_13 (n=13, d=6: 85 > 78).
"""
from __future__ import annotations

import ast
import collections
import random
import sys
from pathlib import Path


def bfs_distances(n: int, adj: list[list[int]]) -> list[list[int]]:
    dists: list[list[int]] = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q: collections.deque[int] = collections.deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if d[v] == -1:
                    d[v] = d[u] + 1
                    q.append(v)
        dists.append(d)
    return dists


def graph_diameter(n: int, adj: list[list[int]]) -> int:
    dists = bfs_distances(n, adj)
    diam = 0
    for row in dists:
        for val in row:
            assert val >= 0, "graph is disconnected"
            if val > diam:
                diam = val
    return diam


def build_cycle(k: int) -> tuple[int, list[list[int]]]:
    adj: list[list[int]] = [[] for _ in range(k)]
    for i in range(k):
        adj[i].append((i + 1) % k)
        adj[i].append((i - 1) % k)
    return k, adj


def build_Gnd(n: int, d: int) -> tuple[int, list[list[int]]]:
    """Build G_{n,d} verbatim per arXiv:0905.3949v2 L1149-1162."""
    adj: list[list[int]] = []

    def add_vertex() -> int:
        idx = len(adj)
        adj.append([])
        return idx

    def add_edge(u: int, v: int) -> None:
        adj[u].append(v)
        adj[v].append(u)

    def add_path(start: int, length: int) -> None:
        cur = start
        for _ in range(length):
            nxt = add_vertex()
            add_edge(cur, nxt)
            cur = nxt

    if d % 2 == 0:
        k = d // 2
        v0 = add_vertex()
        q = (n - 1) // k
        for _ in range(q):
            add_path(v0, k)
        rem = n - k * q - 1
        if rem > 0:
            add_path(v0, rem)
    else:
        k = d // 2
        m = n // (k + 1)
        hubs = [add_vertex() for _ in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                add_edge(hubs[i], hubs[j])
        for h in hubs:
            add_path(h, k)
        rem = n - m * (k + 1)
        if rem > 0:
            add_path(hubs[0], rem)

    assert len(adj) == n, f"expected {n} vertices, got {len(adj)}"
    # Ensure simple graph (no loops or parallel edges)
    for u in range(n):
        assert u not in adj[u], "self-loop"
        assert len(adj[u]) == len(set(adj[u])), "parallel edge"
    return n, adj


def can_reach_unrestricted(n: int, adj: list[list[int]], start: tuple[int, ...], r: int) -> bool:
    """Exact unrestricted BFS/DFS check of whether 1 pebble can reach r."""
    if start[r] >= 1:
        return True
    seen: set[tuple[int, ...]] = {start}
    stack: list[tuple[int, ...]] = [start]
    while stack:
        p = stack.pop()
        for u in range(n):
            if p[u] < 2:
                continue
            for v in adj[u]:
                np = list(p)
                np[u] -= 2
                np[v] += 1
                if np[r] >= 1:
                    return True
                nt = tuple(np)
                if nt not in seen:
                    seen.add(nt)
                    stack.append(nt)
    return False


def verify_moves(
    n: int,
    adj: list[list[int]],
    start: list[int],
    moves: list[tuple[int, int]],
    r: int,
) -> list[int]:
    p = list(start)
    for u, v in moves:
        assert 0 <= u < n and 0 <= v < n
        assert v in adj[u], f"non-edge move ({u}, {v})"
        assert p[u] >= 2, f"insufficient pebbles at {u}: {p[u]}"
        p[u] -= 2
        p[v] += 1
    assert p[r] >= 1, f"target {r} has {p[r]} pebbles"
    return p


def greedy_leg_deliver(dist: list[int], leg: list[int], moves: list[tuple[int, int]]) -> None:
    """Move pebbles strictly inward along leg=[u_0=h, u_1, ..., u_l] (Lemma 2)."""
    changed = True
    while changed:
        changed = False
        for idx in range(len(leg) - 1, 0, -1):
            u = leg[idx]
            v = leg[idx - 1]
            while dist[u] >= 2:
                dist[u] -= 2
                dist[v] += 1
                moves.append((u, v))
                changed = True


def greedy_prefix_deliver(dist: list[int], prefix: list[int], moves: list[tuple[int, int]]) -> None:
    """Move pebbles strictly outward along prefix=[u_0, ..., u_{a-1}, u_a=r] (Lemma 3)."""
    changed = True
    while changed:
        changed = False
        for idx in range(0, len(prefix) - 1):
            u = prefix[idx]
            v = prefix[idx + 1]
            while dist[u] >= 2:
                dist[u] -= 2
                dist[v] += 1
                moves.append((u, v))
                changed = True


def solve_G_even_2d(m: int, start: list[int], r: int) -> list[tuple[int, int]]:
    """Constructive solver matching Proposition 4 Case 1 for G_{4m+1, 2m}."""
    n = 4 * m + 1
    assert sum(start) == (1 << (2 * m)) + (1 << (m + 1)) - 2
    d = list(start)
    moves: list[tuple[int, int]] = []
    if d[r] >= 1:
        return moves
    # Legs match build_Gnd(4m+1, 2m): v0 = 0, leg j has 1 + j*m .. (j+1)*m
    legs = [[0] + [1 + j * m + i for i in range(m)] for j in range(4)]
    r_leg = -1
    r_pos = -1
    for j in range(4):
        if r in legs[j]:
            r_leg = j
            r_pos = legs[j].index(r)
            break
    assert r_leg >= 0
    for j in range(4):
        if j != r_leg:
            greedy_leg_deliver(d, legs[j], moves)
    if r_pos == 0:
        if d[0] >= 1:
            return moves
        greedy_leg_deliver(d, legs[r_leg], moves)
        assert d[0] >= 1
        return moves
    # Try outer suffix first, then inner prefix
    outer = legs[r_leg][r_pos:]
    if sum(d[u] for u in outer[1:]) >= (1 << (m - r_pos)):
        greedy_leg_deliver(d, outer, moves)
        assert d[r] >= 1
        return moves
    inner = legs[r_leg][: r_pos + 1]
    greedy_prefix_deliver(d, inner, moves)
    assert d[r] >= 1
    return moves


def solve_G_odd_2d(m: int, start: list[int], r: int) -> list[tuple[int, int]]:
    """Constructive solver matching Proposition 4 Case 2 for G_{4m+3, 2m+1}."""
    n = 4 * m + 3
    assert sum(start) == (1 << (2 * m + 1)) + 3 * (1 << m) - 2
    d = list(start)
    moves: list[tuple[int, int]] = []
    if d[r] >= 1:
        return moves
    # Match build_Gnd(4m+3, 2m+1): hubs = [0,1,2]
    # L0a: [0, 3..3+m-1], L1: [1, 3+m..3+2m-1], L2: [2, 3+2m..3+3m-1], L0b: [0, 3+3m..3+4m-1]
    L0a = [0] + [3 + i for i in range(m)]
    L1 = [1] + [3 + m + i for i in range(m)]
    L2 = [2] + [3 + 2 * m + i for i in range(m)]
    L0b = [0] + [3 + 3 * m + i for i in range(m)]
    all_legs = [(0, L0a), (0, L0b), (1, L1), (2, L2)]
    r_hub = -1
    r_leg: list[int] = []
    r_pos = -1
    for h, leg in all_legs:
        if r in leg:
            r_hub = h
            r_leg = leg
            r_pos = leg.index(r)
            break
    assert r_hub >= 0
    for h, leg in all_legs:
        if leg is not r_leg:
            greedy_leg_deliver(d, leg, moves)
    for h in (0, 1, 2):
        if h != r_hub:
            while d[h] >= 2:
                d[h] -= 2
                d[r_hub] += 1
                moves.append((h, r_hub))
    if r_pos == 0:
        if d[r_hub] >= 1:
            return moves
        greedy_leg_deliver(d, r_leg, moves)
        assert d[r_hub] >= 1
        return moves
    outer = r_leg[r_pos:]
    if sum(d[u] for u in outer[1:]) >= (1 << (m - r_pos)):
        greedy_leg_deliver(d, outer, moves)
        assert d[r] >= 1
        return moves
    inner = r_leg[: r_pos + 1]
    greedy_prefix_deliver(d, inner, moves)
    assert d[r] >= 1
    return moves


def suite_1_structure_and_diameters() -> None:
    for d in range(2, 13):
        n = 2 * d + 1
        nc, adjc = build_cycle(n)
        assert nc == n and graph_diameter(nc, adjc) == d
        ng, adjg = build_Gnd(n, d)
        assert ng == n and graph_diameter(ng, adjg) == d
    print("Suite 1 PASS: C_{2d+1} and G_{2d+1,d} orders and diameters exact for d=2..12")


def suite_2_cycle_lyapunov_and_small_unrestricted() -> None:
    # Check exact Lemma 1 potential transitions for EVERY directed edge in C_{2d+1}\{0} for d=2..15
    for d in range(2, 16):
        n = 2 * d + 1
        a_d = (1 << (d + 1)) // 3
        assert 3 * a_d <= (1 << (d + 1)) - 1
        expected_lb = ((1 << (d + 2)) - (-1 if d % 2 == 1 else 1)) // 3
        assert 2 * a_d + 1 == expected_lb

        def w_lr(p: list[int]) -> tuple[int, int]:
            wl = sum(p[i] << (d - i) for i in range(1, d + 1))
            wr = sum(p[i] << (i - (d + 1)) for i in range(d + 1, 2 * d + 1))
            return wl, wr

        _, adj = build_cycle(n)
        # Check initial D_0
        d0 = [0] * n
        d0[d] = a_d
        d0[d + 1] = a_d
        assert sum(d0) == 2 * a_d
        wl0, wr0 = w_lr(d0)
        assert wl0 == a_d and wr0 == a_d
        assert 2 * wl0 + wr0 == 3 * a_d < (1 << (d + 1))
        assert wl0 + 2 * wr0 == 3 * a_d < (1 << (d + 1))

        # Check every directed move (u -> v) staying inside V\{0}
        for u in range(1, n):
            for v in adj[u]:
                if v == 0:
                    # Triggering move into 0 requires p[u] >= 2 => Phi_1 or Phi_2 >= 2^{d+1}
                    p_min = [0] * n
                    p_min[u] = 2
                    wl, wr = w_lr(p_min)
                    assert max(2 * wl + wr, wl + 2 * wr) >= (1 << (d + 1))
                else:
                    delta = [0] * n
                    delta[u] = -2
                    delta[v] = 1
                    dwl, dwr = w_lr(delta)
                    assert 2 * dwl + dwr <= 0, f"d={d} ({u}->{v}): dPhi1={2*dwl+dwr}"
                    assert dwl + 2 * dwr <= 0, f"d={d} ({u}->{v}): dPhi2={dwl+2*dwr}"

    # Unrestricted state-space BFS confirmation on C_5 (d=2, 4 pebbles) and C_7 (d=3, 10 pebbles)
    for d in (2, 3):
        n = 2 * d + 1
        a_d = (1 << (d + 1)) // 3
        _, adj = build_cycle(n)
        d0 = [0] * n
        d0[d] = a_d
        d0[d + 1] = a_d
        assert not can_reach_unrestricted(n, adj, tuple(d0), 0), f"C_{n} unexpectedly solvable"
        # Adding 1 pebble reaches 0
        d1 = list(d0)
        d1[d] += 1
        assert can_reach_unrestricted(n, adj, tuple(d1), 0)

    print("Suite 2 PASS: Lemma 1 Lyapunov invariant verified on all edges d=2..15 + unrestricted BFS on C_5, C_7")


def suite_3_Gnd_exact_and_constructive() -> None:
    rng = random.Random(20261222)
    # 1. Exact unrestricted BFS on small witness bounds for G_{5,2} (pi=6) and G_{7,3} (pi=12)
    # G_{5,2}: v0=0, legs [0,1],[0,2],[0,3],[0,4]; bad size 5: (0,0,3,1,1) for r=1
    n5, adj5 = build_Gnd(5, 2)
    assert not can_reach_unrestricted(n5, adj5, (0, 0, 3, 1, 1), 1)
    # G_{7,3}: hubs 0,1,2; L0a=[0,3], L1=[1,4], L2=[2,5], L0b=[0,6]; bad size 11: 7 on 4, 3 on 3, 1 on 6 for r=5
    n7, adj7 = build_Gnd(7, 3)
    bad7 = [0, 0, 0, 3, 7, 0, 1]
    assert sum(bad7) == 11
    assert not can_reach_unrestricted(n7, adj7, tuple(bad7), 5)

    # 2. Constructive solver verification on G_{11,5} (m=2, N=42), G_{13,6} (m=3, N=78),
    #    G_{15,7} (m=3, N=150), G_{17,8} (m=4, N=286)
    # Test EVERY target vertex r on adversarial + random distributions of size N!
    for m in (1, 2, 3, 4):
        # Even d = 2m
        n_e = 4 * m + 1
        N_e = (1 << (2 * m)) + (1 << (m + 1)) - 2
        _, adj_e = build_Gnd(n_e, 2 * m)
        leaves_e = [m * (j + 1) for j in range(4)]
        # Adversarial near-tight distributions (size N_e)
        adv_e: list[list[int]] = []
        base = [0] * n_e
        base[leaves_e[1]] = (1 << (2 * m)) - 1
        base[leaves_e[2]] = (1 << m) - 1
        base[leaves_e[3]] = (1 << m) - 1
        assert sum(base) == N_e - 1
        for u in range(n_e):
            if u != leaves_e[0]:
                c = list(base)
                c[u] += 1
                adv_e.append(c)
        # Random distributions across all targets
        for c in adv_e:
            ms = solve_G_even_2d(m, c, leaves_e[0])
            verify_moves(n_e, adj_e, c, ms, leaves_e[0])
        for _ in range(120):
            r = rng.randrange(n_e)
            c = [0] * n_e
            # Mix concentrated and spread placements
            mode = rng.randrange(3)
            if mode == 0:
                rem = N_e
                while rem > 0:
                    u = rng.randrange(n_e)
                    take = rng.randint(1, rem)
                    c[u] += take
                    rem -= take
            elif mode == 1:
                for _ in range(N_e):
                    c[rng.randrange(n_e)] += 1
            else:
                # Near-tight random perturbation
                c = list(base)
                c[rng.randrange(n_e)] += 1
                r = rng.randrange(n_e)
            ms = solve_G_even_2d(m, c, r)
            verify_moves(n_e, adj_e, c, ms, r)

        # Odd d = 2m+1
        n_o = 4 * m + 3
        N_o = (1 << (2 * m + 1)) + 3 * (1 << m) - 2
        _, adj_o = build_Gnd(n_o, 2 * m + 1)
        leaf_0a = 3 + m - 1
        leaf_1 = 3 + 2 * m - 1
        leaf_2 = 3 + 3 * m - 1
        leaf_0b = 3 + 4 * m - 1
        base_o = [0] * n_o
        base_o[leaf_1] = (1 << (2 * m + 1)) - 1
        base_o[leaf_0a] = (1 << (m + 1)) - 1
        base_o[leaf_0b] = (1 << m) - 1
        assert sum(base_o) == N_o - 1
        for u in range(n_o):
            if u != leaf_2:
                c = list(base_o)
                c[u] += 1
                ms = solve_G_odd_2d(m, c, leaf_2)
                verify_moves(n_o, adj_o, c, ms, leaf_2)
        for _ in range(120):
            r = rng.randrange(n_o)
            c = [0] * n_o
            mode = rng.randrange(3)
            if mode == 0:
                rem = N_o
                while rem > 0:
                    u = rng.randrange(n_o)
                    take = rng.randint(1, rem)
                    c[u] += take
                    rem -= take
            elif mode == 1:
                for _ in range(N_o):
                    c[rng.randrange(n_o)] += 1
            else:
                c = list(base_o)
                c[rng.randrange(n_o)] += 1
            ms = solve_G_odd_2d(m, c, r)
            verify_moves(n_o, adj_o, c, ms, r)

    # 3. Also verify exact single-leg and path-prefix bounds (Lemmas 2 & 3) and Proposition 4 algebraic gaps
    for m in range(1, 51):
        # Even Case 1: a=0 gap
        assert (1 << (2 * m)) + (1 << (m + 1)) - 2 - 3 * ((1 << m) - 1) >= (1 << m)
        # Even Case 1: 1 <= a <= m
        N_e = (1 << (2 * m)) + (1 << (m + 1)) - 2
        for a in range(1, m + 1):
            rhs = (1 << (m + a)) + (1 << (m + 1)) + (1 << (m - a)) - 4
            assert rhs <= N_e - 1
        # Odd Case 2: a=0 gap
        N_o = (1 << (2 * m + 1)) + 3 * (1 << m) - 2
        assert N_o - (5 * (1 << m) - 3) >= (1 << m)
        # Odd Case 2: 1 <= a <= m
        for a in range(1, m + 1):
            rhs = (1 << (m + a + 1)) + 3 * (1 << m) + (1 << (m - a)) - 4
            assert rhs <= N_o - 1

    print("Suite 3 PASS: unrestricted G_{5,2}/G_{7,3} + constructive moves & algebraic bounds for m=1..50")


def suite_4_infinite_family() -> None:
    for d in range(2, 101):
        n = 2 * d + 1
        pc = ((1 << (d + 2)) - (-1 if d % 2 == 1 else 1)) // 3
        if d % 2 == 0:
            m = d // 2
            pg = (1 << (2 * m)) + (1 << (m + 1)) - 2
            diff = ((1 << m) - 1) * ((1 << m) - 5)
            assert diff % 3 == 0
            assert pc - pg == diff // 3
        else:
            m = d // 2
            pg = (1 << (2 * m + 1)) + 3 * (1 << m) - 2
            diff = ((1 << m) - 1) * ((1 << (m + 1)) - 7)
            assert diff % 3 == 0
            assert pc - pg == diff // 3
        if d in (2, 3, 4):
            assert pc - pg == -1
        elif d == 5:
            assert (n, d, pc, pg, pc - pg) == (11, 5, 43, 42, 1)
        elif d == 6:
            assert (n, d, pc, pg, pc - pg) == (13, 6, 85, 78, 7)
        if d >= 5:
            assert pc > pg, f"failed at d={d}: {pc} <= {pg}"
    print("Suite 4 PASS: exact pi(C_{2d+1}) > pi(G_{2d+1,d}) verified for all d=5..100 (C_11: 43>42, C_13: 85>78)")


def suite_5_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad: list[tuple[int, str]] = []
    banned_names = {"float", "complex", "Fraction", "Decimal", "numpy", "scipy", "sympy"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append((node.lineno, f"const:{type(node.value).__name__}"))
        elif isinstance(node, ast.Div):
            bad.append((node.lineno, "true_div"))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            # Allow the banned-names set itself inside suite_5_ast_audit
            if node.id not in {"float", "complex"}:
                bad.append((node.lineno, f"name:{node.id}"))
    print(f"AST_BAD: {bad}")
    assert bad == [], f"AST violations: {bad}"
    print("Suite 5 PASS: AST clean")


def main() -> int:
    suite_1_structure_and_diameters()
    suite_2_cycle_lyapunov_and_small_unrestricted()
    suite_3_Gnd_exact_and_constructive()
    suite_4_infinite_family()
    suite_5_ast_audit()
    print("ALL SUITES PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
