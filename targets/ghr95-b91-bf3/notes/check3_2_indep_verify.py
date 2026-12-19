#!/usr/bin/env python3
"""Independent clean-room zero-float verifier for GHR95 B.9.1 (BF3 in NC).

Written solely from `TARGET.md` (GHR95 B.9.1 / bf3.md) and `PROOF.md`,
without inspecting `verify.py` or `notes/test_bf3_nc.py`.
Uses exact Python int and fractions.Fraction only (zero floats, zero math.log).
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction


def floor_log2_pos(x: int) -> int:
    assert x >= 1
    return x.bit_length() - 1


def ceil_log2_pos(x: int) -> int:
    assert x >= 1
    if x == 1:
        return 0
    return (x - 1).bit_length()


def ceil_log2_ratio(num: int, den: int) -> int:
    """Exact max(0, ceil(log2(num / den))) for integers num, den >= 1."""
    assert num >= 1 and den >= 1
    if num <= den:
        return 0
    j = 1
    while (den << j) < num:
        j += 1
    return j


def double_cover_two_color(edges: list[tuple[int, int]]) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    """Independent implementation of Lemma 2 via auxiliary graph A and double cover ~A."""
    if not edges:
        return [], []
    # Sort edges deterministically by (u, v)
    sorted_edges = sorted(edges)
    m = len(sorted_edges)

    adj_u: dict[int, list[int]] = {}
    adj_v: dict[int, list[int]] = {}
    for eid, (u, v) in enumerate(sorted_edges):
        adj_u.setdefault(u, []).append(eid)
        adj_v.setdefault(v, []).append(eid)

    links: list[tuple[int, int]] = []
    for u in sorted(adj_u):
        inc = sorted(adj_u[u], key=lambda eid: sorted_edges[eid][1])
        for q in range(len(inc) // 2):
            links.append((inc[2 * q], inc[2 * q + 1]))
    for v in sorted(adj_v):
        inc = sorted(adj_v[v], key=lambda eid: sorted_edges[eid][0])
        for q in range(len(inc) // 2):
            links.append((inc[2 * q], inc[2 * q + 1]))

    # Build 2m x 2m Boolean reachability matrix on double cover E_H x {0, 1} using bitmasks
    size = 2 * m
    adj_mask = [1 << i for i in range(size)]
    for e1, e2 in links:
        adj_mask[2 * e1] |= 1 << (2 * e2 + 1)
        adj_mask[2 * e2 + 1] |= 1 << (2 * e1)
        adj_mask[2 * e1 + 1] |= 1 << (2 * e2)
        adj_mask[2 * e2] |= 1 << (2 * e1 + 1)

    R = list(adj_mask)
    steps = ceil_log2_pos(size) if size > 1 else 1
    for _ in range(steps):
        nxt = [0] * size
        for i in range(size):
            row = R[i]
            acc = 0
            x = row
            while x:
                lsb = x & -x
                k = lsb.bit_length() - 1
                acc |= R[k]
                x ^= lsb
            nxt[i] = acc
        R = nxt

    red: list[tuple[int, int]] = []
    blue: list[tuple[int, int]] = []
    colors = [0] * m
    for e in range(m):
        # Component of e: edges e' reachable from (e, 0) on either parity
        row0 = R[2 * e]
        min_root = None
        for ep in range(m):
            if ((row0 >> (2 * ep)) & 1) or ((row0 >> (2 * ep + 1)) & 1):
                min_root = ep
                break
        assert min_root is not None
        c0 = (R[2 * min_root] >> (2 * e)) & 1
        c1 = (R[2 * min_root] >> (2 * e + 1)) & 1
        assert c0 ^ c1 == 1, "Auxiliary graph not bipartite!"
        colors[e] = c1
        if c1 == 0:
            red.append(sorted_edges[e])
        else:
            blue.append(sorted_edges[e])

    # Verify links are properly 2-colored and degrees halved
    for e1, e2 in links:
        assert colors[e1] != colors[e2]
    for side, inc_map in [(0, adj_u), (1, adj_v)]:
        for x, inc in inc_map.items():
            d = len(inc)
            d_red = sum(1 for eid in inc if colors[eid] == 0)
            d_blue = sum(1 for eid in inc if colors[eid] == 1)
            assert d // 2 <= d_red <= (d + 1) // 2
            assert d // 2 <= d_blue <= (d + 1) // 2
    return red, blue


def eulerian_halve_t_steps(edges: list[tuple[int, int]], t: int) -> list[tuple[int, int]]:
    deg_u0: dict[int, int] = {}
    deg_v0: dict[int, int] = {}
    for u, v in edges:
        deg_u0[u] = deg_u0.get(u, 0) + 1
        deg_v0[v] = deg_v0.get(v, 0) + 1

    cur = list(edges)
    for _ in range(t):
        cur, _ = double_cover_two_color(cur)

    deg_ut: dict[int, int] = {}
    deg_vt: dict[int, int] = {}
    for u, v in cur:
        deg_ut[u] = deg_ut.get(u, 0) + 1
        deg_vt[v] = deg_vt.get(v, 0) + 1

    pow2t = 1 << t
    for u, d0 in deg_u0.items():
        dt = deg_ut.get(u, 0)
        assert (d0 // pow2t) <= dt <= ((d0 + pow2t - 1) // pow2t)
    for v, d0 in deg_v0.items():
        dt = deg_vt.get(v, 0)
        assert (d0 // pow2t) <= dt <= ((d0 + pow2t - 1) // pow2t)
    return cur


def two_step_bucketing(
    edges: list[tuple[int, int]], K: int
) -> tuple[int, int, set[int], set[int], list[tuple[int, int]], list[tuple[int, int]]]:
    assert edges
    deg_u: dict[int, int] = {}
    for u, _ in edges:
        deg_u[u] = deg_u.get(u, 0) + 1

    buckets1: dict[int, int] = {}
    for u, du in deg_u.items():
        r = floor_log2_pos(du)
        assert r < K
        buckets1[r] = buckets1.get(r, 0) + du
    r1 = max(buckets1, key=lambda r: (buckets1[r], -r))
    D1 = 1 << r1
    U = {u for u, du in deg_u.items() if D1 <= du < 2 * D1}
    H1 = [(u, v) for (u, v) in edges if u in U]
    assert len(H1) * K >= len(edges)

    deg_v1: dict[int, int] = {}
    for _, v in H1:
        deg_v1[v] = deg_v1.get(v, 0) + 1

    buckets2: dict[int, int] = {}
    for v, dv in deg_v1.items():
        r = floor_log2_pos(dv)
        assert r < K
        buckets2[r] = buckets2.get(r, 0) + dv
    r2 = max(buckets2, key=lambda r: (buckets2[r], -r))
    D2 = 1 << r2
    W = {v for v, dv in deg_v1.items() if D2 <= dv < 2 * D2}
    H2 = [(u, v) for (u, v) in H1 if v in W]
    assert len(H2) * K >= len(H1)
    assert len(H2) * (K * K) >= len(edges)

    deg_u2: dict[int, int] = {}
    deg_v2: dict[int, int] = {}
    for u, v in H2:
        deg_u2[u] = deg_u2.get(u, 0) + 1
        deg_v2[v] = deg_v2.get(v, 0) + 1
    for u in U:
        assert D1 <= deg_u[u] < 2 * D1
        assert deg_u2.get(u, 0) <= 2 * D1 - 1
    for v in W:
        assert deg_v2.get(v, 0) == deg_v1[v]
        assert D2 <= deg_v2[v] < 2 * D2
    assert 2 * len(W) * D2 > len(H2)
    return D1, D2, U, W, H1, H2


def verify_blocking_flow_raw(
    n_verts: int,
    s: int,
    t: int,
    raw_edges: list[tuple[int, int, int | Fraction]],
    flow: list[int | Fraction],
) -> None:
    """Check flow conservation, capacity bounds, and that NO unsaturated s-t path exists."""
    assert len(raw_edges) == len(flow)
    inflow = {}
    outflow = {}
    adj_unsat: dict[int, list[int]] = {}
    for (u, v, cap), f in zip(raw_edges, flow):
        assert 0 <= f <= cap
        outflow[u] = outflow.get(u, 0) + f
        inflow[v] = inflow.get(v, 0) + f
        if f < cap:
            adj_unsat.setdefault(u, []).append(v)

    for v in range(n_verts):
        if v == s or v == t:
            continue
        assert inflow.get(v, 0) == outflow.get(v, 0), f"Flow conservation failed at v={v}"

    # BFS from s along unsaturated edges: t must be unreachable
    seen = {s}
    q = deque([s])
    while q:
        cur = q.popleft()
        assert cur != t, "Unsaturated s-t path exists! Not a blocking flow."
        for nxt in adj_unsat.get(cur, []):
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)


def solve_and_audit_bf3(
    n_verts: int,
    s: int,
    t: int,
    raw_edges: list[tuple[int, int, int]],
    require_branches: set[str] | None = None,
) -> dict[str, int]:
    """Run the exact PROOF.md algorithm on an integer 3-layered network and audit all invariants."""
    # Lemma 1: multigraph merging & layer extraction
    merged_cap: dict[tuple[int, int], int] = {}
    grouped_idx: dict[tuple[int, int], list[int]] = {}
    for idx, (u, v, c) in enumerate(raw_edges):
        assert c >= 0
        merged_cap[(u, v)] = merged_cap.get((u, v), 0) + c
        grouped_idx.setdefault((u, v), []).append(idx)

    L1 = sorted({v for (u, v), cap in merged_cap.items() if u == s and v not in (s, t) and cap > 0})
    L2 = sorted({u for (u, v), cap in merged_cap.items() if v == t and u not in (s, t) and cap > 0})
    assert not (set(L1) & set(L2)), "Not a 3-layered network: L1 intersects L2"
    assert merged_cap.get((s, t), 0) == 0, "Not a 3-layered network: positive (s,t) edge"

    a = {u: merged_cap[(s, u)] for u in L1}
    d = {v: merged_cap[(v, t)] for v in L2}
    L1_set = set(L1)
    L2_set = set(L2)
    b: dict[tuple[int, int], int] = {}
    for (u, v), cap in merged_cap.items():
        if u in L1_set and v in L2_set and cap > 0:
            b[(u, v)] = cap

    x: dict[tuple[int, int], int] = {e: 0 for e in b}
    active = sorted(b.keys())

    stats = {"phases": 0, "R": 0, "L": 0, "M1": 0, "M2": 0}

    if active:
        assert n_verts >= 4
        L = ceil_log2_pos(n_verts)
        K = floor_log2_pos(n_verts) + 1
        assert L >= 2 and K >= 3
        assert 1 + L <= n_verts

        def apply_push(deltas: dict[tuple[int, int], int], active_list: list[tuple[int, int]]) -> list[tuple[int, int]]:
            sum_u: dict[int, int] = {}
            sum_v: dict[int, int] = {}
            for (u, v), dv in deltas.items():
                assert dv >= 0
                assert (u, v) in b and (u, v) in active_list
                assert dv <= b[(u, v)]
                sum_u[u] = sum_u.get(u, 0) + dv
                sum_v[v] = sum_v.get(v, 0) + dv
            for u, su in sum_u.items():
                assert su <= a[u]
            for v, sv in sum_v.items():
                assert sv <= d[v]

            for (u, v), dv in deltas.items():
                if dv > 0:
                    x[(u, v)] += dv
                    a[u] -= dv
                    d[v] -= dv
                    b[(u, v)] -= dv

            new_active = []
            for (u, v) in active_list:
                dead = (a[u] == 0 or d[v] == 0 or b[(u, v)] == 0)
                if deltas.get((u, v), 0) > 0:
                    # Zero Partial Survivors!
                    assert dead, f"Zero Partial Survivors violated on {(u, v)}"
                if not dead:
                    new_active.append((u, v))
            return new_active

        # Step 0b
        deg_v0: dict[int, int] = {}
        for _, v in active:
            deg_v0[v] = deg_v0.get(v, 0) + 1
        E_small = []
        for u, v in active:
            b_tilde = min(a[u], b[(u, v)], d[v])
            if b_tilde * deg_v0[v] <= d[v]:
                E_small.append((u, v))
        inc_u_small: dict[int, list[int]] = {}
        for u, v in E_small:
            inc_u_small.setdefault(u, []).append(v)
        deltas0: dict[tuple[int, int], int] = {}
        for u, vs in inc_u_small.items():
            rem = a[u]
            for v in sorted(vs):
                prop = min(a[u], b[(u, v)], d[v])
                acc = min(prop, rem)
                if acc > 0:
                    deltas0[(u, v)] = acc
                    rem -= acc

        b_before0 = {e: b[e] for e in active}
        active = apply_push(deltas0, active)
        for u, v in active:
            assert (u, v) not in E_small
            assert b[(u, v)] == b_before0[(u, v)]
            assert d[v] < n_verts * b[(u, v)]
            assert d[v] < (b[(u, v)] << L)

        def potential(active_list: list[tuple[int, int]]) -> int:
            return sum(1 + ceil_log2_ratio(d[v], b[(u, v)]) for (u, v) in active_list)

        T_max = 288 * (1 + L) * (L * L) * (K * K)
        psi_prev = potential(active)
        assert psi_prev <= (1 + L) * len(active) <= (1 + L) * n_verts * n_verts

        while active:
            stats["phases"] += 1
            assert stats["phases"] <= T_max

            for (u, v) in active:
                assert d[v] < n_verts * b[(u, v)]

            E_R = [(u, v) for (u, v) in active if d[v] <= min(a[u], b[(u, v)])]
            E_R_set = set(E_R)
            E_L = [(u, v) for (u, v) in active if (u, v) not in E_R_set and a[u] <= min(d[v], b[(u, v)])]
            E_L_set = set(E_L)
            E_M = [(u, v) for (u, v) in active if (u, v) not in E_R_set and (u, v) not in E_L_set]

            max_sz = max(len(E_R), len(E_L), len(E_M))
            assert 3 * max_sz >= len(active)

            b_before = {e: b[e] for e in active}
            d_before = {v: d[v] for _, v in active}
            deltas: dict[tuple[int, int], int] = {}

            if len(E_R) == max_sz:
                stats["R"] += 1
                D1, D2, U, W, H1, H2 = two_step_bucketing(E_R, K)
                t_steps = floor_log2_pos(D2)
                F = eulerian_halve_t_steps(H2, t_steps)
                nb_F_v: dict[int, list[int]] = {}
                for u, v in F:
                    nb_F_v.setdefault(v, []).append(u)
                star_u: dict[int, list[int]] = {}
                for v in sorted(W):
                    assert len(nb_F_v.get(v, [])) >= 1
                    u_star = min(nb_F_v[v])
                    star_u.setdefault(u_star, []).append(v)
                for u, vs in star_u.items():
                    rem = a[u]
                    for v in sorted(vs):
                        acc = min(d[v], rem)
                        if acc > 0:
                            deltas[(u, v)] = acc
                            rem -= acc
                active_new = apply_push(deltas, active)
                psi_new = potential(active_new)
                d_psi = psi_prev - psi_new
                assert 24 * (K * K) * d_psi > len(active)
                assert 24 * (1 + L) * (K * K) * d_psi > psi_prev

            elif len(E_L) == max_sz:
                stats["L"] += 1
                E_L_swapped = [(v, u) for (u, v) in E_L]
                D1, D2, W_left, U_right, H1_sw, H2_sw = two_step_bucketing(E_L_swapped, K)
                t_steps = floor_log2_pos(D2)
                F_sw = eulerian_halve_t_steps(H2_sw, t_steps)
                nb_F_u: dict[int, list[int]] = {}
                for v, u in F_sw:
                    nb_F_u.setdefault(u, []).append(v)
                star_v: dict[int, list[int]] = {}
                for u in sorted(U_right):
                    assert len(nb_F_u.get(u, [])) >= 1
                    v_star = min(nb_F_u[u])
                    star_v.setdefault(v_star, []).append(u)
                for v, us in star_v.items():
                    rem = d[v]
                    for u in sorted(us):
                        acc = min(a[u], rem)
                        if acc > 0:
                            deltas[(u, v)] = acc
                            rem -= acc
                active_new = apply_push(deltas, active)
                psi_new = potential(active_new)
                d_psi = psi_prev - psi_new
                assert 24 * (K * K) * d_psi > len(active)
                assert 24 * (1 + L) * (K * K) * d_psi > psi_prev

            else:
                # Type M
                buckets_m: dict[int, list[tuple[int, int]]] = {}
                for (u, v) in E_M:
                    assert b[(u, v)] < a[u] and b[(u, v)] < d[v]
                    j = 1
                    while d[v] > (b[(u, v)] << j):
                        j += 1
                    assert 1 <= j <= L
                    assert j == ceil_log2_ratio(d[v], b[(u, v)])
                    buckets_m.setdefault(j, []).append((u, v))
                j_star = max(buckets_m, key=lambda j: (len(buckets_m[j]), -j))
                H = buckets_m[j_star]
                k2 = 1 << (j_star - 1)
                assert len(H) * L >= len(E_M)
                for (u, v) in H:
                    assert d[v] <= 2 * k2 * b[(u, v)]
                    assert k2 * b[(u, v)] < d[v]

                D1, D2, U, W, H1, H2 = two_step_bucketing(H, K)
                if D2 < 2 * k2:
                    stats["M1"] += 1
                    assert D2 <= k2
                    red, blue = double_cover_two_color(H2)
                    F_star = red if len(red) >= len(blue) else blue
                    assert 2 * len(F_star) >= len(H2)
                    inc_u_m1: dict[int, list[int]] = {}
                    for u, v in F_star:
                        inc_u_m1.setdefault(u, []).append(v)
                    for u, vs in inc_u_m1.items():
                        rem = a[u]
                        for v in sorted(vs):
                            acc = min(b[(u, v)], rem)
                            if acc > 0:
                                deltas[(u, v)] = acc
                                rem -= acc
                    active_new = apply_push(deltas, active)
                    # All of F_star must be deleted
                    active_set_new = set(active_new)
                    for e in F_star:
                        assert e not in active_set_new
                else:
                    stats["M2"] += 1
                    assert D2 % (2 * k2) == 0
                    t_steps = floor_log2_pos(D2 // (2 * k2))
                    F = eulerian_halve_t_steps(H2, t_steps)
                    nb_F_v2: dict[int, list[int]] = {}
                    for u, v in F:
                        nb_F_v2.setdefault(v, []).append(u)
                    P_v: dict[int, list[int]] = {}
                    inc_u_m2: dict[int, list[int]] = {}
                    for v in sorted(W):
                        us = sorted(nb_F_v2.get(v, []))
                        assert len(us) >= 2 * k2
                        s_pref = 0
                        pv = []
                        for u in us:
                            if s_pref + b[(u, v)] <= d[v]:
                                s_pref += b[(u, v)]
                                pv.append(u)
                                inc_u_m2.setdefault(u, []).append(v)
                            else:
                                break
                        P_v[v] = pv
                    for u, vs in inc_u_m2.items():
                        rem = a[u]
                        for v in sorted(vs):
                            acc = min(b[(u, v)], rem)
                            if acc > 0:
                                deltas[(u, v)] = acc
                                rem -= acc
                    active_new = apply_push(deltas, active)
                    U_dead = {u for u in U if a[u] == 0}
                    W_block = {v for v in W if 4 * len([u for u in P_v[v] if u in U_dead]) >= k2}
                    W_half = W - W_block
                    for v in W_half:
                        assert 2 * d[v] <= d_before[v], f"W_half halving failed: {d[v]} vs {d_before[v]}"
                    assert 16 * len(U_dead) * D1 >= len(W_block) * D2

                psi_new = potential(active_new)
                d_psi = psi_prev - psi_new
                assert 96 * L * (K * K) * d_psi > len(active)
                assert 96 * (1 + L) * L * (K * K) * d_psi > psi_prev

            # Global invariant checks across surviving edges
            for (u, v) in active_new:
                assert b[(u, v)] == b_before[(u, v)]
                assert d[v] <= d_before[v]
            assert psi_new < psi_prev
            psi_prev = psi_new
            active = active_new

        assert psi_prev == 0

    if require_branches is not None:
        for br in require_branches:
            assert stats[br] > 0, f"Expected branch {br} to execute, got stats={stats}"

    # Lift merged integral flow back to raw_edges
    out_flow_int = [0] * len(raw_edges)
    merged_flow: dict[tuple[int, int], int] = {}
    for u in L1:
        fu = sum(x[(u, v)] for (uu, v) in x if uu == u)
        if fu > 0:
            merged_flow[(s, u)] = fu
    for (u, v), val in x.items():
        if val > 0:
            merged_flow[(u, v)] = val
    for v in L2:
        fv = sum(x[(u, v)] for (u, vv) in x if vv == v)
        if fv > 0:
            merged_flow[(v, t)] = fv

    for pair, idxs in grouped_idx.items():
        rem = merged_flow.get(pair, 0)
        for idx in idxs:
            cap = raw_edges[idx][2]
            take = min(cap, rem)
            out_flow_int[idx] = take
            rem -= take
        assert rem == 0

    verify_blocking_flow_raw(n_verts, s, t, raw_edges, out_flow_int)
    stats["_flow"] = out_flow_int  # type: ignore[assignment]
    return stats


def solve_rational_and_audit(
    n_verts: int,
    s: int,
    t: int,
    rat_edges: list[tuple[int, int, Fraction]],
) -> None:
    Q = 1
    for _, _, c in rat_edges:
        Q *= c.denominator
    int_edges = [(u, v, int(c * Q)) for (u, v, c) in rat_edges]
    st = solve_and_audit_bf3(n_verts, s, t, int_edges)
    out_flow_int = st["_flow"]  # type: ignore[index]
    rat_flow = [Fraction(f, Q) for f in out_flow_int]  # type: ignore[arg-type]
    verify_blocking_flow_raw(n_verts, s, t, rat_edges, rat_flow)


def make_bipartite_raw(
    a_caps: list[int],
    d_caps: list[int],
    e12: list[tuple[int, int, int]],
) -> tuple[int, int, int, list[tuple[int, int, int]]]:
    n1 = len(a_caps)
    n2 = len(d_caps)
    s = 0
    t = 1 + n1 + n2
    edges: list[tuple[int, int, int]] = []
    for i, c in enumerate(a_caps):
        edges.append((s, 1 + i, c))
    for i, j, c in e12:
        edges.append((1 + i, 1 + n1 + j, c))
    for j, c in enumerate(d_caps):
        edges.append((1 + n1 + j, t, c))
    return t + 1, s, t, edges


def run_adversarial_suite() -> None:
    # 1. Step 0b stress test: exponential d_v >> n*b_{u,v} mixed with d_v <= deg*b_{u,v}
    a1 = [1 << 100, (1 << 90) + 7, (1 << 80) + 13]
    d1 = [1 << 110, 50, (1 << 40)]
    e1 = [
        (0, 0, 1 << 60),
        (1, 0, 1 << 55),
        (2, 0, 1 << 50),
        (0, 1, 20),
        (1, 1, 25),
        (2, 1, 30),
        (0, 2, 1 << 39),
        (1, 2, 1 << 38),
    ]
    n, s, t, raw = make_bipartite_raw(a1, d1, e1)
    solve_and_audit_bf3(n, s, t, raw)

    # 2. Pure Type-R exponential-capacity star-collision (both D1 >= D2 and D1 < D2)
    a2 = [1 << 95, (1 << 95) + 1, (1 << 95) + 2, (1 << 95) + 3]
    d2 = [(1 << 80) + k for k in range(8)]
    e2 = [(i, j, 1 << 90) for i in range(4) for j in range(8)]
    n, s, t, raw = make_bipartite_raw(a2, d2, e2)
    solve_and_audit_bf3(n, s, t, raw, require_branches={"R"})

    # 3. Pure Type-L adversarial (a_u < d_v < deg(v)*a_u so Step 0b preserves E_L, testing asymmetric Psi)
    a3 = [(1 << 90) + k for k in range(8)]
    d3 = [(3 << 90) + 5, (3 << 90) + 9, (3 << 90) + 13, (3 << 90) + 17]
    e3 = [(i, j, 1 << 95) for i in range(8) for j in range(4)]
    n, s, t, raw = make_bipartite_raw(a3, d3, e3)
    solve_and_audit_bf3(n, s, t, raw, require_branches={"L"})

    # 4. Adversarial Type-M2 multi-scale exponential instance (capacities ~ 2^100, j*=1..L)
    # Construct large a_u, d_v > b_{u,v} with d_v / b_{u,v} in (1, 12) so Step 0b keeps edges and Type M2 runs!
    n1, n2 = 12, 12
    a4 = [(1 << 102) + 1009 * i for i in range(n1)]
    d4 = [(1 << 100) + 773 * j for j in range(n2)]
    e4 = []
    for i in range(n1):
        for j in range(n2):
            # Vary scale across buckets j*=1,2,3,4 while keeping b < min(a_i, d_j) and d_j < 12 * b
            denom = 2 + ((i + j) % 7)
            cap = ((1 << 100) // denom) + (i * 17 + j * 31)
            e4.append((i, j, cap))
    n, s, t, raw = make_bipartite_raw(a4, d4, e4)
    st4 = solve_and_audit_bf3(n, s, t, raw, require_branches={"M2"})
    assert st4["M2"] >= 1

    # 5. Type-M1 sparse-right-bucket instance (D2 <= k2: deg=6 -> D2=4, b ~ d_v/5 -> j*=3, k2=4)
    n1_5, n2_5 = 12, 12
    a5 = [(1 << 85) + i for i in range(n1_5)]
    d5 = [(1 << 82) + j for j in range(n2_5)]
    e5 = []
    for j in range(n2_5):
        for off in range(6):
            i = (j + off) % n1_5
            bval = (d5[j] // 5) + i * 7 + j * 13  # 6 * bval > d5[j] (survives Step 0b), d_j/b in (4,5) -> k2=4
            e5.append((i, j, bval))
    n, s, t, raw = make_bipartite_raw(a5, d5, e5)
    st5 = solve_and_audit_bf3(n, s, t, raw, require_branches={"M1"})
    assert st5["M1"] >= 1

    # 6. General multigraph + zero-cap + dead-end vertices + rational Fraction test
    # Build 10-vertex network with s=0, t=9, dead-end 7,8, parallel arcs, zero-cap edge (0,9,0)
    raw_multi = [
        (0, 1, 50), (0, 1, 50),          # parallel s->1 total 100
        (0, 2, 1 << 70),
        (0, 7, 1 << 60),                 # dead end
        (7, 8, 1 << 50),                 # dead end
        (0, 9, 0),                       # zero-cap (s, t)
        (1, 3, 0),                       # zero-cap mid
        (1, 3, 40), (1, 3, 30),          # parallel 1->3 total 70
        (1, 4, 60),
        (2, 3, 1 << 68),
        (2, 4, 1 << 69),
        (3, 9, 1 << 67),
        (4, 9, 90), (4, 9, 10),          # parallel 4->t total 100
    ]
    solve_and_audit_bf3(10, 0, 9, raw_multi)

    # Empty active graph (all zero middle edges)
    solve_and_audit_bf3(4, 0, 3, [(0, 1, 10), (1, 2, 0), (2, 3, 10)])

    # Rational capacities with large prime denominators
    rat_edges = [
        (0, 1, Fraction(1 << 40, 97)),
        (0, 2, Fraction((1 << 42) + 3, 101)),
        (1, 3, Fraction(1 << 39, 103)),
        (1, 4, Fraction((1 << 40) + 1, 107)),
        (2, 3, Fraction((1 << 41) + 7, 109)),
        (2, 4, Fraction((1 << 38) + 5, 113)),
        (3, 5, Fraction((1 << 41) + 9, 127)),
        (4, 5, Fraction((1 << 39) + 11, 131)),
    ]
    solve_rational_and_audit(6, 0, 5, rat_edges)

    # 7. Deterministic integer LCG suite (25 general + 15 middle-bottlenecked exponential graphs)
    seed = 20261218
    total_stats = {"phases": 0, "R": 0, "L": 0, "M1": 0, "M2": 0}
    for trial in range(40):
        def next_int(mod: int) -> int:
            nonlocal seed
            seed = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
            return seed % mod

        n1_t = 4 + next_int(11)
        n2_t = 4 + next_int(11)
        if trial < 25:
            a_t = [(1 << (20 + next_int(55))) + next_int(10000) for _ in range(n1_t)]
            d_t = [(1 << (20 + next_int(55))) + next_int(10000) for _ in range(n2_t)]
            e_t = []
            for i in range(n1_t):
                for j in range(n2_t):
                    if next_int(3) != 0:
                        cap = (1 << (15 + next_int(55))) + next_int(10000)
                        e_t.append((i, j, cap))
        else:
            # Middle-bottlenecked exponential instances with varying d_v / b_{u,v} ratios
            a_t = [(1 << 75) + next_int(1 << 40) for _ in range(n1_t)]
            d_t = [(1 << 72) + next_int(1 << 40) for _ in range(n2_t)]
            e_t = []
            for i in range(n1_t):
                for j in range(n2_t):
                    if next_int(4) != 0:
                        shift = 68 + next_int(4)
                        cap = (1 << shift) + next_int(1 << 40)
                        e_t.append((i, j, cap))
        if not e_t:
            e_t.append((0, 0, 1 << 40))
        n_t, s_t, t_t, raw_t = make_bipartite_raw(a_t, d_t, e_t)
        st = solve_and_audit_bf3(n_t, s_t, t_t, raw_t)
        for k in total_stats:
            total_stats[k] += st[k]

    assert total_stats["R"] > 0 and total_stats["L"] > 0
    assert total_stats["M1"] > 0 and total_stats["M2"] > 0
    print(f"PASS: independent clean-room BF3 verification passed all adversarial & LCG tests ({total_stats}).")


if __name__ == "__main__":
    run_adversarial_suite()
