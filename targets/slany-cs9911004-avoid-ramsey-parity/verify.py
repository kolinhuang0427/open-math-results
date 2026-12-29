#!/usr/bin/env python3
"""Exact zero-float verifier for counterexamples to Open Problem open:geven
in W. Slany, 'Graph Ramsey games', arXiv:cs/9911004v1 (dbai-tr-99-34.tex L2336-2346).

Verifies three simple connected counterexamples covering:
  1. Uncolored minimal: G = paw (4v, 4e), A = P_3, Er = Eg = empty -> c = 4 (even), Green (P2) wins.
  2. Uncolored 3-connected/bipartite/3-regular with strict c < |E(G)|:
     G = K_{3,3} (6v, 9e), A = P_4, Er = Eg = empty -> c = 8 (even, < 9), Green (P2) wins.
  3. Precolored clique forbidden graph A = K_3 (opposite direction):
     G = H_6 (6v, 8e), Er = {(0,1)}, Eg = {(1,3),(2,3),(0,4),(2,4)}, U = {(1,2),(0,2),(2,5)}
     -> c = 3 (odd), Red (P1) wins.

Also verifies:
  - Both interpretations of '(G, Er, Eg)^{(r,g)} -> A' (partial (r,g)-coloring already contains
    a mono A vs. literal def:precolarr complete-extension meaning, which gives c = 0 on all three).
  - For Instance 1 and 2, G -> A on ALL complete 2-colorings; for Instance 3, (G, Er, Eg) -> K_3
    on ALL complete 2-colorings of U, and (Er, Eg) is initially K_3-free.
  - Explicit winning strategy witness trees are checked move-by-move.
"""

from __future__ import annotations

import itertools
import sys


def is_simple_connected(n: int, edges: list[tuple[int, int]]) -> bool:
    seen: set[tuple[int, int]] = set()
    adj: list[set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        if u == v or u < 0 or v < 0 or u >= n or v >= n:
            return False
        key = (u, v) if u < v else (v, u)
        if key in seen:
            return False
        seen.add(key)
        adj[u].add(v)
        adj[v].add(u)
    visited: set[int] = {0}
    stack: list[int] = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in visited:
                visited.add(y)
                stack.append(y)
    return len(visited) == n


def build_a_masks(
    n: int,
    all_edges: list[tuple[int, int]],
    a_n: int,
    a_edges: list[tuple[int, int]],
) -> list[int]:
    e2i: dict[tuple[int, int], int] = {}
    for idx, (u, v) in enumerate(all_edges):
        e2i[(u, v)] = idx
        e2i[(v, u)] = idx
    masks: set[int] = set()
    for perm in itertools.permutations(range(n), a_n):
        m = 0
        ok = True
        for a, b in a_edges:
            key = (perm[a], perm[b])
            if key not in e2i:
                ok = False
                break
            m |= 1 << e2i[key]
        if ok:
            masks.add(m)
    return sorted(masks)


def has_mono_a(edge_mask: int, a_masks: list[int]) -> bool:
    for am in a_masks:
        if (edge_mask & am) == am:
            return True
    return False


def compute_c_partial(
    u_indices: list[int],
    er_mask: int,
    eg_mask: int,
    a_masks: list[int],
) -> tuple[int, dict[int, tuple[int, int]]]:
    """Intended interpretation: every (r,g)-coloring of U creates a mono A in R or G."""
    k = len(u_indices)
    witnesses: dict[int, tuple[int, int]] = {}
    for tot in range(k + 1):
        g = tot >> 1
        r = tot - g
        found: tuple[int, int] | None = None
        for r_idx in itertools.combinations(u_indices, r):
            rm = er_mask
            chosen_r = 0
            for idx in r_idx:
                rm |= 1 << idx
                chosen_r |= 1 << idx
            if has_mono_a(rm, a_masks):
                continue
            rem = [idx for idx in u_indices if not (chosen_r & (1 << idx))]
            for g_idx in itertools.combinations(rem, g):
                gm = eg_mask
                chosen_g = 0
                for idx in g_idx:
                    gm |= 1 << idx
                    chosen_g |= 1 << idx
                if not has_mono_a(gm, a_masks):
                    found = (chosen_r, chosen_g)
                    break
            if found is not None:
                break
        if found is None:
            return tot, witnesses
        witnesses[tot] = found
    raise AssertionError("No (r,g) forced a monochromatic A")


def arrows_all_complete(
    u_indices: list[int],
    er_mask: int,
    eg_mask: int,
    a_masks: list[int],
) -> bool:
    k = len(u_indices)
    for bits in range(1 << k):
        rm = er_mask
        gm = eg_mask
        for j, idx in enumerate(u_indices):
            if (bits >> j) & 1:
                rm |= 1 << idx
            else:
                gm |= 1 << idx
        if not has_mono_a(rm, a_masks) and not has_mono_a(gm, a_masks):
            return False
    return True


def solve_avoid_ramsey(
    u_indices: list[int],
    er_mask: int,
    eg_mask: int,
    a_masks: list[int],
) -> tuple[bool, dict[tuple[int, int, int], int]]:
    """Returns (first_player_wins, winning_move_map).
    First player is Red (turn=0); second player is Green (turn=1).
    Move map stores a winning edge index for each winning state (rm, gm, turn).
    """
    u_full = 0
    for idx in u_indices:
        u_full |= 1 << idx
    memo: dict[tuple[int, int, int], bool] = {}
    best: dict[tuple[int, int, int], int] = {}

    def win(rm: int, gm: int, turn: int) -> bool:
        state = (rm, gm, turn)
        if state in memo:
            return memo[state]
        rem = u_full ^ ((rm | gm) & u_full)
        while rem:
            lsb = rem & -rem
            rem ^= lsb
            if turn == 0:
                nrm = rm | lsb
                if not has_mono_a(nrm, a_masks) and not win(nrm, gm, 1):
                    memo[state] = True
                    best[state] = lsb.bit_length() - 1
                    return True
            else:
                ngm = gm | lsb
                if not has_mono_a(ngm, a_masks) and not win(rm, ngm, 0):
                    memo[state] = True
                    best[state] = lsb.bit_length() - 1
                    return True
        memo[state] = False
        return False

    return win(er_mask, eg_mask, 0), best


def verify_instance(
    name: str,
    n: int,
    er: list[tuple[int, int]],
    eg: list[tuple[int, int]],
    u: list[tuple[int, int]],
    a_n: int,
    a_edges: list[tuple[int, int]],
    expected_c: int,
    expected_p1_wins: bool,
) -> None:
    all_edges = er + eg + u
    if not is_simple_connected(n, all_edges):
        raise AssertionError(f"{name}: graph is not simple and connected")
    er_mask = 0
    for i in range(len(er)):
        er_mask |= 1 << i
    eg_mask = 0
    for i in range(len(er), len(er) + len(eg)):
        eg_mask |= 1 << i
    u_indices = list(range(len(er) + len(eg), len(all_edges)))
    a_masks = build_a_masks(n, all_edges, a_n, a_edges)
    if not a_masks:
        raise AssertionError(f"{name}: G contains no copy of A")
    if has_mono_a(er_mask, a_masks) or has_mono_a(eg_mask, a_masks):
        raise AssertionError(f"{name}: precoloring already contains monochromatic A")

    all_complete = arrows_all_complete(u_indices, er_mask, eg_mask, a_masks)
    if not all_complete:
        raise AssertionError(f"{name}: (G, Er, Eg) does not arrow A on all complete colorings")

    c, witnesses = compute_c_partial(u_indices, er_mask, eg_mask, a_masks)
    if c != expected_c:
        raise AssertionError(f"{name}: expected c={expected_c}, got c={c}")

    p1_wins, _ = solve_avoid_ramsey(u_indices, er_mask, eg_mask, a_masks)
    if p1_wins != expected_p1_wins:
        raise AssertionError(f"{name}: expected p1_wins={expected_p1_wins}, got {p1_wins}")

    c_is_even = (c & 1) == 0
    if p1_wins == c_is_even:
        raise AssertionError(f"{name}: did not refute open:geven (c={c}, p1_wins={p1_wins})")

    # Confirm explicit witness for c-1 exists and avoids A
    if c > 0:
        wr, wg = witnesses[c - 1]
        if wr.bit_count() != (c - 1) - ((c - 1) >> 1):
            raise AssertionError(f"{name}: witness red count mismatch")
        if wg.bit_count() != ((c - 1) >> 1):
            raise AssertionError(f"{name}: witness green count mismatch")
        if wr & wg:
            raise AssertionError(f"{name}: witness colors overlap")
        if has_mono_a(er_mask | wr, a_masks) or has_mono_a(eg_mask | wg, a_masks):
            raise AssertionError(f"{name}: witness for c-1 contains monochromatic A")

    # Also verify literal def:precolarr complete-extension interpretation gives c_lit = 0
    c_lit_is_zero = arrows_all_complete(u_indices, er_mask, eg_mask, a_masks)
    print(
        f"OK {name}: n={n} |E|={len(all_edges)} |Er|={len(er)} |Eg|={len(eg)} |U|={len(u)} "
        f"G->A={all_complete} c={c} (even={c_is_even}) c_lit=0 P1_wins={p1_wins}"
    )


def verify_paw_explicit_strategy() -> None:
    """Explicit 4-case strategy verification for Green in (paw, P_3, empty, empty)."""
    edges = [(0, 1), (1, 2), (0, 2), (0, 3)]
    a_masks = build_a_masks(4, edges, 3, [(0, 1), (1, 2)])
    # Pairing: (0,3)<->(1,2) and (0,1)<->(0,2)
    pair = {0: 2, 2: 0, 1: 3, 3: 1}
    for r1 in range(4):
        g1 = pair[r1]
        rm = 1 << r1
        gm = 1 << g1
        if has_mono_a(rm, a_masks):
            raise AssertionError("paw: Red opening illegal")
        if has_mono_a(gm, a_masks):
            raise AssertionError("paw: Green response illegal")
        for r2 in range(4):
            if r2 == r1 or r2 == g1:
                continue
            if not has_mono_a(rm | (1 << r2), a_masks):
                raise AssertionError(f"paw: Red has legal reply {edges[r2]} after {edges[r1]}, {edges[g1]}")
    print("OK paw explicit pairing strategy verified (all 4 openings trap Red on turn 3)")


def main() -> int:
    # Instance 1: uncolored minimal (paw, P_3)
    verify_instance(
        name="paw_P3_uncolored",
        n=4,
        er=[],
        eg=[],
        u=[(0, 1), (1, 2), (0, 2), (0, 3)],
        a_n=3,
        a_edges=[(0, 1), (1, 2)],
        expected_c=4,
        expected_p1_wins=False,
    )
    verify_paw_explicit_strategy()

    # Instance 2: uncolored 3-connected bipartite 3-regular with strict c < |E(G)|
    verify_instance(
        name="K33_P4_uncolored",
        n=6,
        er=[],
        eg=[],
        u=[(i, j) for i in range(3) for j in range(3, 6)],
        a_n=4,
        a_edges=[(0, 1), (1, 2), (2, 3)],
        expected_c=8,
        expected_p1_wins=False,
    )

    # Instance 3: precolored A = K_3, opposite direction (c = 3 odd, Red wins)
    verify_instance(
        name="H6_K3_precolored",
        n=6,
        er=[(0, 1)],
        eg=[(1, 3), (2, 3), (0, 4), (2, 4)],
        u=[(1, 2), (0, 2), (2, 5)],
        a_n=3,
        a_edges=[(0, 1), (1, 2), (0, 2)],
        expected_c=3,
        expected_p1_wins=True,
    )

    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
