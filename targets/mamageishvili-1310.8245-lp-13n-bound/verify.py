#!/usr/bin/env python3
"""Exact-arithmetic verifier for the counterexample to the LP conjecture of
Mamageishvili, Mihalak, and Muller (arXiv:1310.8245v1, Sec. 4, lines 896-898).

Exhibits a concrete girth c = 40, ALL-RIGHT orientation (every cycle vertex a_i
buys the edge {a_i, a_{i+1}}), and an explicit rational distribution x over
normalized outer-distance vectors d in {0, 39}^{40} (sum x_d = 1, x_d >= 0,
min_j d_j = 0) together with alpha = 5723/4000 = 1.43075 > 1.3 = 13/10.

Checks directly (with exact integer/Fraction arithmetic, zero floating point,
and NO symmetry shortcut -- every player i in 0..39 is checked explicitly):
1. All vectors lie in D = {0, ..., c-1}^c with min_j d_j = 0, and weights sum to 1.
2. Every strategy change in Sec. 4 (lines 841-844) for every player i in 0..39:
   - Delete bought cycle edge {a_i, a_{i+1}} (delta_edges = -1)
   - Buy one extra edge {a_i, a_j} for j not in {i-1, i, i+1} (delta_edges = +1)
   - Swap {a_i, a_{i+1}} for {a_i, a_j} for j not in {i-1, i, i+1} (delta_edges = 0)
   (Note: no player buys two adjacent cycle edges in the all-right orientation.)
3. Bonus check: also verifies buying 2 extra edges and swapping 1 for 2 extra edges
   for player 0 (and hence all players by cyclic symmetry of x).
4. Verifies alpha = 5723/4000 > 13/10, proving the LP optimum at c = 40 is at
   least 1.43075 > 1.3.

Prints PASS iff every check succeeds.
"""

from fractions import Fraction
import sys

C = 40
# Orbit generators: (step_zero_indices, integer_weight_per_orbit)
# Total weight across 40 cyclic shifts = 40 * sum(weights) = 4000.
GENERATORS = [
    ([0], 4),                                           # single zero (also covers cycle vertices C_40)
    (list(range(0, C, 3)), 36),                         # multiples of 3
    (list(range(0, C, 4)), 3),                          # multiples of 4
    (list(range(0, C, 5)), 20),                         # multiples of 5
    (list(range(0, C, 7)), 11),                         # multiples of 7
    (list(range(0, C, 8)), 7),                          # multiples of 8
    (list(range(0, C, 11)), 14),                        # multiples of 11
    ([0, 20], 5),                                       # antipodal pair
]
ALPHA = Fraction(5723, 4000)


def bfs_distances(src, removed_edges, added_edges):
    adj = [[] for _ in range(C)]
    for u in range(C):
        v = (u + 1) % C
        e = (min(u, v), max(u, v))
        if e not in removed_edges:
            adj[u].append(v)
            adj[v].append(u)
    for u, v in added_edges:
        adj[u].append(v)
        adj[v].append(u)
    dist = [-1] * C
    dist[src] = 0
    queue = [src]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        du = dist[u] + 1
        for w in adj[u]:
            if dist[w] == -1:
                dist[w] = du
                queue.append(w)
    assert all(d >= 0 for d in dist), "Graph disconnected!"
    return dist


def main():
    # Build explicit distribution x as dict: vector -> integer count (denominator = TOTAL)
    counts = {}
    for zeros, wt in GENERATORS:
        for shift in range(C):
            vec = [C - 1] * C
            for z in zeros:
                vec[(z + shift) % C] = 0
            tv = tuple(vec)
            assert len(tv) == C and min(tv) == 0 and all(0 <= val <= C - 1 for val in tv)
            counts[tv] = counts.get(tv, 0) + wt

    total_count = sum(counts.values())
    assert total_count == 4000, f"Expected 4000, got {total_count}"
    items = list(counts.items())

    # Sanity check: cycle vertices C_40 fit inside the single-zero orbit (4*40 = 160 >= 40)
    assert counts[tuple([0] + [C - 1] * (C - 1))] == 4

    # Precompute original cycle distances
    orig_dists = [bfs_distances(i, set(), set()) for i in range(C)]
    orig_usage = []
    for i in range(C):
        di = orig_dists[i]
        ui = {}
        for vec, wt in items:
            ui[vec] = min(di[j] + vec[j] for j in range(C))
        orig_usage.append(ui)

    # Check ALL 40 players for ALL Sec. 4 strategy changes
    max_buy_lb = Fraction(0)
    min_del_ub = None
    min_swap_slack = None
    checked = 0

    for i in range(C):
        bought = (min(i, (i + 1) % C), max(i, (i + 1) % C))
        forbidden = {i, (i - 1) % C, (i + 1) % C}
        changes = [(-1, {bought}, set())]
        for j in range(C):
            if j not in forbidden:
                e_new = (min(i, j), max(i, j))
                changes.append((+1, set(), {e_new}))
                changes.append((0, {bought}, {e_new}))

        ui = orig_usage[i]
        for delta_edges, rem, add in changes:
            nd = bfs_distances(i, rem, add)
            # Total weighted change in usage cost (numerator over total_count)
            delta_num = 0
            for vec, wt in items:
                nv = min(nd[j] + vec[j] for j in range(C))
                delta_num += wt * (nv - ui[vec])
            delta_usage = Fraction(delta_num, total_count)
            # Equilibrium inequality: delta_edges * ALPHA + delta_usage >= 0
            slack = delta_edges * ALPHA + delta_usage
            if slack < 0:
                print(f"FAIL: player {i}, delta_edges={delta_edges}, rem={rem}, add={add}, slack={slack}")
                sys.exit(1)
            if delta_edges == -1:
                if min_del_ub is None or delta_usage < min_del_ub:
                    min_del_ub = delta_usage
            elif delta_edges == +1:
                if -delta_usage > max_buy_lb:
                    max_buy_lb = -delta_usage
            else:
                if min_swap_slack is None or delta_usage < min_swap_slack:
                    min_swap_slack = delta_usage
            checked += 1

    # Bonus check: verify 2-extra-edge buys and swap-1-for-2 for player 0
    # (valid for all players since counts is strictly invariant under cyclic shifts!)
    for shift in range(1):
        for vec, wt in items:
            rot = vec[1:] + vec[:1]
            assert counts.get(rot, 0) == wt, "Distribution not cyclically symmetric!"
    bought0 = (0, 1)
    u0 = orig_usage[0]
    bonus_checked = 0
    bonus_min_slack = None
    for j in range(2, C - 1):
        for k in range(j + 1, C - 1):
            e1, e2 = (0, j), (0, k)
            for delta_edges, rem, add in [(+2, set(), {e1, e2}), (+1, {bought0}, {e1, e2})]:
                nd = bfs_distances(0, rem, add)
                delta_num = sum(wt * (min(nd[m] + vec[m] for m in range(C)) - u0[vec]) for vec, wt in items)
                slack = delta_edges * ALPHA + Fraction(delta_num, total_count)
                if slack < 0:
                    print(f"FAIL (bonus 2-edge): delta_edges={delta_edges}, add={add}, slack={slack}")
                    sys.exit(1)
                if bonus_min_slack is None or slack < bonus_min_slack:
                    bonus_min_slack = slack
                bonus_checked += 1

    assert ALPHA > Fraction(13, 10)
    print(f"c = {C}, distinct vectors = {len(items)}, total_count = {total_count}")
    print(f"ALPHA = {ALPHA} ({float(ALPHA):.6f}) > 13/10 (1.3)")
    print(f"Sec. 4 constraints checked (all 40 players): {checked}")
    print(f"  min delete UB  = {min_del_ub} ({float(min_del_ub):.6f})")
    print(f"  max buy-1 LB   = {max_buy_lb} ({float(max_buy_lb):.6f})")
    print(f"  min swap slack = {min_swap_slack} ({float(min_swap_slack):.6f})")
    print(f"Bonus 2-edge constraints checked (player 0, symmetric): {bonus_checked}")
    print(f"  min 2-edge slack = {bonus_min_slack} ({float(bonus_min_slack):.6f})")
    print("PASS")


if __name__ == "__main__":
    main()
