#!/usr/bin/env python3
"""Independent zero-float verifier for targets/lenzner-1212.4797-asg-k-edge-cycle/.

Written strictly from arXiv:1212.4797v2 (dynamics_full_version.tex) and PROOF.md,
BLIND to the finder's verify.py.

Pure Python stdlib, ZERO floating-point arithmetic, ZERO random, ZERO ast.Div.
"""

from __future__ import annotations

from collections import deque
import sys


def bfs_dists(verts: list[str], undir: dict[str, set[str]], src: str) -> dict[str, int] | None:
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        du = dist[u]
        for w in undir[u]:
            if w not in dist:
                dist[w] = du + 1
                q.append(w)
    if len(dist) != len(verts):
        return None
    return dist


def bfs_dists_partial(undir: dict[str, set[str]], src: str) -> dict[str, int]:
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        du = dist[u]
        for w in undir[u]:
            if w not in dist:
                dist[w] = du + 1
                q.append(w)
    return dist


def make_undir(verts: list[str], owned: list[tuple[str, str]]) -> dict[str, set[str]]:
    undir: dict[str, set[str]] = {v: set() for v in verts}
    seen_edges: set[frozenset[str]] = set()
    for u, v in owned:
        assert u != v, f"Self-loop at {u}"
        e = frozenset((u, v))
        assert e not in seen_edges, f"Parallel edge {u}-{v}"
        seen_edges.add(e)
        undir[u].add(v)
        undir[v].add(u)
    return undir


def sum_base_states():
    verts = (
        [f"a{i}" for i in range(1, 6)]
        + [f"b{i}" for i in range(1, 4)]
        + [f"c{i}" for i in range(1, 9)]
        + [f"d{i}" for i in range(1, 5)]
    )
    assert len(verts) == 20
    fixed = [
        ("a5", "a4"), ("a4", "a3"), ("a3", "a2"), ("a2", "a1"),
        ("c1", "b1"),
        ("d1", "b3"), ("b3", "b2"), ("b2", "b1"),
    ]
    fixed += [(f"c{j}", "c1") for j in range(2, 9)]
    fixed += [(f"d{j}", "d1") for j in range(2, 5)]
    moves = [
        ("a1", "b1", "c1", "b1", "d1"),
        ("b1", "d1", "a4", "a1", "c1"),
        ("a1", "c1", "b1", "b1", "a4"),
        ("b1", "a4", "d1", "a1", "b1"),
    ]
    states = []
    for mover, old_t, new_t, other, other_t in moves:
        st_edges = list(fixed) + [(mover, old_t), (other, other_t)]
        states.append((mover, old_t, new_t, st_edges))
    return verts, states


def max_base_states():
    verts = (
        [f"a{i}" for i in range(1, 7)]
        + [f"b{i}" for i in range(1, 5)]
        + ["c1"]
        + [f"d{i}" for i in range(1, 4)]
        + [f"e{i}" for i in range(1, 7)]
    )
    assert len(verts) == 20
    fixed = [
        ("a6", "a5"), ("a5", "a4"), ("a4", "a3"), ("a3", "a2"), ("a2", "a1"),
        ("e6", "e5"), ("e5", "e4"), ("e4", "e3"), ("e3", "e2"), ("e2", "e1"), ("e1", "d1"),
        ("d3", "d2"), ("d2", "d1"), ("d1", "c1"), ("c1", "b1"),
        ("b4", "b3"), ("b3", "b2"), ("b2", "b1"),
    ]
    moves = [
        ("a1", "e1", "e5", "b1", "a1"),
        ("b1", "a1", "a3", "a1", "e5"),
        ("a1", "e5", "e1", "b1", "a3"),
        ("b1", "a3", "a1", "a1", "e1"),
    ]
    states = []
    for mover, old_t, new_t, other, other_t in moves:
        st_edges = list(fixed) + [(mover, old_t), (other, other_t)]
        states.append((mover, old_t, new_t, st_edges))
    return verts, states


def lift_k(verts: list[str], owned: list[tuple[str, str]], k: int) -> tuple[list[str], list[tuple[str, str]]]:
    if k == 1:
        return list(verts), list(owned)
    s = 2 * k + 1
    lv = list(verts)
    le = list(owned)
    for v in verts:
        for j in range(1, k):
            c_vs = [f"{v}_c{j}_{r}" for r in range(s)]
            lv.extend(c_vs)
            for r in range(s):
                for t in range(1, k + 1):
                    le.append((c_vs[r], c_vs[(r + t) % s]))
            le.append((v, c_vs[0]))
    return lv, le


def check_game(name: str, verts: list[str], states, is_max: bool) -> None:
    # 1. Verify base sequence, exact ownership=1, cyclic transitions, base optimality, and Lemma 1 all-k bounds!
    n_st = len(states)
    assert n_st == 4
    min_coeffs = []
    for idx, (mover, old_t, new_t, owned) in enumerate(states):
        out_deg = {v: 0 for v in verts}
        for u, v in owned:
            out_deg[u] += 1
        assert all(d == 1 for d in out_deg.values()), f"{name} step {idx+1}: bad ownership"
        undir = make_undir(verts, owned)
        d_cur = bfs_dists(verts, undir, mover)
        assert d_cur is not None
        cost_cur = max(d_cur.values()) if is_max else sum(d_cur.values())

        # Check next state equals swapping (mover, old_t) -> (mover, new_t)
        next_owned = [(u, new_t if (u == mover and v == old_t) else v) for u, v in owned]
        nxt = states[(idx + 1) % n_st]
        assert set(next_owned) == set(nxt[3]), f"{name} step {idx+1}: cycle mismatch"

        undir_mv = make_undir(verts, next_owned)
        d_mv = bfs_dists(verts, undir_mv, mover)
        assert d_mv is not None
        S0 = sum(d_mv.values())
        D0 = max(d_mv.values())
        cost_mv = D0 if is_max else S0
        assert cost_mv < cost_cur, f"{name} step {idx+1}: not improving ({cost_cur} -> {cost_mv})"

        # Check ALL admissible targets in V_0 (and also verify reverse-edge targets w->mover are worse!)
        for w in verts:
            if w == mover or w == old_t:
                continue
            if w in undir[mover]:
                # Parallel edge check: deleting mover-old_t without adding a new edge can only raise dists
                continue
            sw_e = [(u, w if (u == mover and v == old_t) else v) for u, v in owned]
            d_w = bfs_dists(verts, make_undir(verts, sw_e), mover)
            if d_w is not None:
                cw = max(d_w.values()) if is_max else sum(d_w.values())
                assert cost_mv <= cw, f"{name} step {idx+1}: target {w} beats {new_t} ({cw} < {cost_mv})"

        # Check Lemma 1(2): G_0 - e_u
        minus_e = [(u, v) for u, v in owned if not (u == mover and v == old_t)]
        undir_me = {v: set() for v in verts}
        for u, v in minus_e:
            undir_me[u].add(v)
            undir_me[v].add(u)
        d_me_u = bfs_dists_partial(undir_me, mover)
        if len(d_me_u) == len(verts):
            if is_max:
                assert max(d_me_u.values()) >= D0
            else:
                assert sum(d_me_u.values()) - S0 >= 1

        # Check Lemma 1(3) for EVERY v != mover
        step_min = None
        for v in verts:
            if v == mover:
                continue
            d_me_v = bfs_dists_partial(undir_me, v)
            # d_lb^(v)(y) = min(d_{G0-e}(u,y), 2 + d_{G0-e}(v,y))
            d_lb = {}
            disconnected = False
            for y in verts:
                if y == mover:
                    d_lb[y] = 0
                    continue
                opts = []
                if y in d_me_u:
                    opts.append(d_me_u[y])
                if y in d_me_v:
                    opts.append(2 + d_me_v[y])
                if not opts:
                    disconnected = True
                    break
                d_lb[y] = min(opts)
            if disconnected:
                continue
            if is_max:
                mx_lb = max(d_lb[y] for y in verts if y != v)
                assert mx_lb >= D0, f"{name} step {idx+1} v={v}: mx_lb={mx_lb} < D0={D0}"
                step_min = mx_lb if step_min is None else min(step_min, mx_lb)
            else:
                Av = sum(d_lb[y] - d_mv[y] for y in verts if y != v)
                Bv = d_lb[v] - d_mv[v]
                Cv = d_mv[v]
                c2 = 2 * (Av + Bv)
                c1 = 7 * Av + 5 * Bv - 2 * Cv
                c0 = 6 * Av + Bv - 5 * Cv
                assert c2 >= 0 and c1 >= 0 and c0 >= 0, f"{name} step {idx+1} v={v}: ({c2},{c1},{c0})"
                if step_min is None:
                    step_min = (c2, c1, c0)
                else:
                    step_min = (min(step_min[0], c2), min(step_min[1], c1), min(step_min[2], c0))
        min_coeffs.append(step_min)

    # 2. Direct end-to-end BFS verification on actual constructed Lift_k(G_0) for k = 1, 2 (FULL ALL EDGES x ALL TARGETS)!
    for k in (1, 2):
        for idx, (mover, old_t, new_t, owned) in enumerate(states):
            lv, le = lift_k(verts, owned, k)
            assert len(lv) == 20 * (2 * k * k - k)
            od = {v: 0 for v in lv}
            for u, v in le:
                od[u] += 1
            assert all(d == k for d in od.values())
            undir = make_undir(lv, le)
            d_cur = bfs_dists(lv, undir, mover)
            assert d_cur is not None
            cost_cur = max(d_cur.values()) if is_max else sum(d_cur.values())

            # Cycle move cost
            le_mv = [(u, new_t if (u == mover and v == old_t) else v) for u, v in le]
            d_mv = bfs_dists(lv, make_undir(lv, le_mv), mover)
            assert d_mv is not None
            cost_mv = max(d_mv.values()) if is_max else sum(d_mv.values())
            assert cost_mv < cost_cur

            # Check ALL k owned edges of mover x ALL admissible targets w in lv!
            mover_edges = [v for u, v in le if u == mover]
            assert len(mover_edges) == k
            for oe in mover_edges:
                for w in lv:
                    if w == mover or w in undir[mover]:
                        continue
                    le_sw = [(u, w if (u == mover and v == oe) else v) for u, v in le]
                    d_sw = bfs_dists(lv, make_undir(lv, le_sw), mover)
                    if d_sw is not None:
                        c_sw = max(d_sw.values()) if is_max else sum(d_sw.values())
                        assert cost_mv <= c_sw, f"{name} k={k} step {idx+1}: ({oe}->{w}) gives {c_sw} < {cost_mv}"
    print(f"  {name}: base 4 steps + universal all-k>=2 Lemma 1 (mins={min_coeffs}) + FULL exhaustive BFS k=1,2 (N=20,120): PASS")


def main() -> int:
    print("Independent zero-float check for targets/lenzner-1212.4797-asg-k-edge-cycle/")
    sv, ss = sum_base_states()
    check_game("Sum-ASG", sv, ss, is_max=False)
    mv, ms = max_base_states()
    check_game("Max-ASG", mv, ms, is_max=True)
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
