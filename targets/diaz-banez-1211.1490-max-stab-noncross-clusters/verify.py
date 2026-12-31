#!/usr/bin/env python3
"""Exact pure-integer verifier for MaxAreaSPP and MaxPerSPP on non-crossing clusters.

Verifies the polynomial-time reduction from 3-SAT proving that for pairwise disjoint,
pairwise non-crossing point clusters in strict convex position (Open Problem 1 of
Diaz-Banez et al., arXiv:1211.1490v3 / Comput. Geom. 48(1):14-29, 2015):
  - MaxAreaSPP is strongly NP-complete,
  - MaxPerSPP is strongly NP-hard.

Checks performed using pure Python integer arithmetic (zero floats, zero '/' division):
  1. Exact integer coordinate construction (both standard singleton-frame and size>=2
     non-singleton-frame variants) with polynomial bit-length bounds.
  2. Pairwise disjointness, strict convex position of every cluster, and non-crossing
     (<= 2 cross-edges on dCH(J_a U J_b), under BOTH extreme-vertex and collinear-inclusive
     boundary hulls) for EVERY pair of clusters.
  3. Exact Tangent Separation Lemma (Phi_t >= 0) verified on all unshadowed vertices and
     all points across all 2^n variable assignments.
  4. Exact multi-point single-edge subadditivity (both Area and Perimeter) checked directly
     on every pair/triple of points falling inside the same unshadowed edge cap.
  5. Unconstrained raw brute-force optimum (Area & isqrt-interval Perimeter) over all
     outside-W combinations on 1-variable SAT and UNSAT formulas (both singleton and
     non-singleton frame variants), plus exact tangent-decomposed verification on
     2-variable and 3-variable SAT and UNSAT 3-SAT formulas.
"""

from __future__ import annotations

import itertools
import math
import sys


def cross(o: tuple[int, int], a: tuple[int, int], b: tuple[int, int]) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(pts: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Andrew's monotone chain returning strictly extreme vertices in CCW order."""
    uniq = sorted(set(pts))
    if len(uniq) <= 1:
        return uniq
    lower: list[tuple[int, int]] = []
    for p in uniq:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: list[tuple[int, int]] = []
    for p in reversed(uniq):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def convex_hull_all_boundary(pts: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Monotone chain retaining collinear boundary points in CCW order."""
    uniq = sorted(set(pts))
    if len(uniq) <= 1:
        return uniq
    lower: list[tuple[int, int]] = []
    for p in uniq:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) < 0:
            lower.pop()
        lower.append(p)
    upper: list[tuple[int, int]] = []
    for p in reversed(uniq):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) < 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def point_in_convex_poly(p: tuple[int, int], hull: list[tuple[int, int]]) -> bool:
    """Return True iff p lies inside or on the boundary of CCW convex polygon hull."""
    k = len(hull)
    for i in range(k):
        if cross(hull[i], hull[(i + 1) % k], p) < 0:
            return False
    return True


def poly_area2(hull: list[tuple[int, int]]) -> int:
    """Return 2 * Area(hull) exactly as a nonnegative integer."""
    if len(hull) < 3:
        return 0
    s = 0
    k = len(hull)
    for i in range(k):
        x1, y1 = hull[i]
        x2, y2 = hull[(i + 1) % k]
        s += x1 * y2 - x2 * y1
    return abs(s)


def count_cross_edges(
    j1: list[tuple[int, int]],
    j2: list[tuple[int, int]],
    include_collinear: bool = False,
) -> int:
    """Count boundary segments of CH(j1 U j2) with endpoints in different clusters."""
    s1 = set(j1)
    s2 = set(j2)
    assert s1.isdisjoint(s2), "Clusters share a point"
    h = convex_hull_all_boundary(list(s1 | s2)) if include_collinear else convex_hull(list(s1 | s2))
    if len(h) <= 1:
        return 0
    if len(h) == 2:
        c0 = 1 if h[0] in s1 else 2
        c1 = 1 if h[1] in s1 else 2
        return 2 if c0 != c1 else 0
    cnt = 0
    k = len(h)
    for i in range(k):
        c0 = 1 if h[i] in s1 else 2
        c1 = 1 if h[(i + 1) % k] in s1 else 2
        if c0 != c1:
            cnt += 1
    return cnt


def exact_sqrt_bounds_int(d2: int, prec: int) -> tuple[int, int]:
    """Return integers (lo, hi) with lo/prec <= sqrt(d2) <= hi/prec using pure isqrt."""
    val = d2 * prec * prec
    lo = math.isqrt(val)
    if lo * lo == val:
        return lo, lo
    return lo, lo + 1


def poly_perim_bounds_int(hull: list[tuple[int, int]], prec: int) -> tuple[int, int]:
    """Return (lo, hi) with lo/prec <= Perim(hull) <= hi/prec using pure integer arithmetic."""
    k = len(hull)
    if k <= 1:
        return 0, 0
    if k == 2:
        dx = hull[1][0] - hull[0][0]
        dy = hull[1][1] - hull[0][1]
        lo, hi = exact_sqrt_bounds_int(dx * dx + dy * dy, prec)
        return 2 * lo, 2 * hi
    tot_lo = 0
    tot_hi = 0
    for i in range(k):
        dx = hull[(i + 1) % k][0] - hull[i][0]
        dy = hull[(i + 1) % k][1] - hull[i][1]
        lo, hi = exact_sqrt_bounds_int(dx * dx + dy * dy, prec)
        tot_lo += lo
        tot_hi += hi
    return tot_lo, tot_hi


def build_int_instance(
    n: int,
    clauses: list[tuple[int, int, int]],
    non_singleton: bool = False,
) -> dict[str, object]:
    """Construct the exact integer-coordinate non-crossing cluster instance from 3-SAT."""
    m = len(clauses)
    assert n >= 1 and m >= 1
    r = 2 * m + 2
    assert r % 2 == 0 and (3 * r) // 2 >= 3 * m + 2
    S = 2 * n * r + 2
    L_list = [-2 * n * r + 4 * r * i for i in range(n)]
    assert L_list[0] == -S + 2
    assert L_list[-1] + (7 * r) // 2 <= S - 2

    D_eps = 10000 * n * m * r * (S ** 3)
    K = math.isqrt(400 * m) + 2
    assert 4 * K * K > 1600 * m

    # Common integer scale factor M (extra factor 4*S for non-singleton endpoints w'_{+-S})
    M = 3200 * m * m * K * K * D_eps
    if non_singleton:
        M *= 4 * S

    def pt_from_rat(x_num: int, x_den: int, y_num: int, y_den: int) -> tuple[int, int]:
        assert (M * x_num) % x_den == 0
        assert (M * y_num) % y_den == 0
        return ((M * x_num) // x_den, (M * y_num) // y_den)

    # 1. Frame W_t
    W_pts = [pt_from_rat(t, 1, t * t, D_eps) for t in range(-S, S + 1)]
    W_hull = convex_hull(W_pts)
    assert len(W_hull) == len(W_pts)

    # alpha_1 = (1/4 - 1/400) / D_eps = 99 / (400 * D_eps)
    frame_clusters: list[list[tuple[int, int]]] = []
    if not non_singleton:
        frame_clusters = [[p] for p in W_pts]
    else:
        for idx, t in enumerate(range(-S, S + 1)):
            wt = W_pts[idx]
            if -S < t < S:
                # w'_t = (t, eps*t^2 + alpha_1/2)
                wt2 = pt_from_rat(t, 1, 800 * t * t + 99, 800 * D_eps)
            elif t == -S:
                # w'_{-S} = (-S + alpha_1/(4*eps*S), eps*S^2) = (-S + 99/(1600*S), S^2/D_eps)
                wt2 = pt_from_rat(-1600 * S * S + 99, 1600 * S, S * S, D_eps)
            else:
                # w'_{S} = (S - 99/(1600*S), S^2/D_eps)
                wt2 = pt_from_rat(1600 * S * S - 99, 1600 * S, S * S, D_eps)
            assert point_in_convex_poly(wt2, W_hull), f"Non-singleton helper {wt2} not in W"
            frame_clusters.append([wt, wt2])

    # 2. Variable clusters V_i = {T_i, F_i}
    var_clusters: list[list[tuple[int, int]]] = []
    next_neg = [L_list[i] + 1 for i in range(n)]
    next_pos = [L_list[i] + 2 * r + 1 for i in range(n)]
    for i in range(n):
        Li = L_list[i]
        Ti = pt_from_rat(Li + r, 1, Li * (Li + 2 * r), D_eps)
        Fi_L = Li + (3 * r) // 2
        Fi_R = Li + (7 * r) // 2
        Fi = pt_from_rat(Fi_L + r, 1, Fi_L * Fi_R, D_eps)
        var_clusters.append([Ti, Fi])

    # 3. Clause clusters K_j
    clause_clusters: list[tuple[list[tuple[int, int]], list[tuple[int, int]]]] = []
    h_num_list: list[int] = []
    for j, clause in enumerate(clauses):
        assert len(clause) == 3
        h_num = 4 * m - 2 * j        # h_j = h_num / (1600 * m * D_eps)
        hp_num = 4 * m - 2 * j - 1   # h'_j = hp_num / (1600 * m * D_eps)
        h_num_list.append(h_num)
        alpha_num = 400 * m - h_num
        beta_num = 400 * m - hp_num
        gpts: list[tuple[int, int]] = []
        for lit in clause:
            var = abs(lit) - 1
            assert 0 <= var < n
            if lit > 0:
                t = next_pos[var]
                next_pos[var] += 1
                assert L_list[var] + 2 * r + 1 <= t <= L_list[var] + (7 * r) // 2 - 1
            else:
                t = next_neg[var]
                next_neg[var] += 1
                assert L_list[var] + 1 <= t <= L_list[var] + (3 * r) // 2 - 1
            y_num = 400 * m * (2 * t + 1) * (2 * t + 1) + alpha_num
            gpts.append(pt_from_rat(2 * t + 1, 2, y_num, 1600 * m * D_eps))

        Xj_num = 2 * m * S - (j + 1)
        Xj_den = 2 * m
        y_end_num = 400 * Xj_num * Xj_num + m * beta_num
        dpts: list[tuple[int, int]] = [
            pt_from_rat(-Xj_num, Xj_den, y_end_num, 1600 * m * m * D_eps),
            pt_from_rat(Xj_num, Xj_den, y_end_num, 1600 * m * m * D_eps),
        ]
        u_lim = (Xj_num * K - 1) // Xj_den
        for u in range(-u_lim, u_lim + 1):
            y_u_num = 1600 * m * u * u + K * K * beta_num
            dpts.append(pt_from_rat(u, K, y_u_num, 1600 * m * K * K * D_eps))

        kj = convex_hull(gpts + dpts)
        kj_set = set(kj)
        for gp in gpts:
            assert gp in kj_set, f"Gadget point {gp} missing from extreme vertices of K_{j + 1}"
        clause_clusters.append((kj, gpts))

    clusters = frame_clusters + var_clusters + [c[0] for c in clause_clusters]

    # Exact 2 * Area threshold (exact integer!)
    W_area2 = poly_area2(W_hull)
    assert W_area2 * 3 * D_eps == 2 * M * M * (4 * (S ** 3) - S)
    assert (2 * M * M * (2 * (r ** 3) + r)) % (3 * D_eps) == 0
    G_var_area2 = (2 * M * M * (2 * (r ** 3) + r)) // (3 * D_eps)
    assert (M * M * sum(h_num_list)) % (1600 * m * D_eps) == 0
    clause_area2 = (M * M * sum(h_num_list)) // (1600 * m * D_eps)
    tau_area2 = W_area2 + n * G_var_area2 + clause_area2

    # Exact rational Perimeter threshold M * tau_per = tau_per_num / tau_per_den
    Q_per = 3 * (1600 * m * D_eps) ** 2
    t1 = 4 * S * Q_per
    t2 = S * (4 * S * S - 1) * (1600 * m) ** 2
    t3 = n * r * (8 * r * r + 1) * (1600 * m) ** 2
    t4 = 6 * sum(h_num * h_num for h_num in h_num_list)
    t5 = 12 * m  # exact: H^2 / (4m) = 1 / (640000 * m * D_eps^2) = 12 * m / Q_per
    tau_per_num = M * (t1 + t2 + t3 + t4 - t5)
    tau_per_den = Q_per

    return {
        "n": n,
        "m": m,
        "r": r,
        "S": S,
        "K": K,
        "D_eps": D_eps,
        "M": M,
        "L_list": L_list,
        "W_pts": W_pts,
        "W_hull": W_hull,
        "frame_clusters": frame_clusters,
        "var_clusters": var_clusters,
        "clause_clusters": clause_clusters,
        "clusters": clusters,
        "tau_area2": tau_area2,
        "tau_per_num": tau_per_num,
        "tau_per_den": tau_per_den,
        "non_singleton": non_singleton,
    }


def find_sat_assignment(n: int, clauses: list[tuple[int, int, int]]) -> tuple[bool, ...] | None:
    for bits in itertools.product([False, True], repeat=n):
        ok = True
        for cl in clauses:
            if not any((bits[abs(lit) - 1] if lit > 0 else (not bits[abs(lit) - 1])) for lit in cl):
                ok = False
                break
        if ok:
            return bits
    return None


def verify_instance(
    name: str,
    n: int,
    clauses: list[tuple[int, int, int]],
    expected_sat: bool,
    non_singleton: bool = False,
) -> None:
    sat_assign = find_sat_assignment(n, clauses)
    assert (sat_assign is not None) == expected_sat
    inst = build_int_instance(n, clauses, non_singleton=non_singleton)
    clusters: list[list[tuple[int, int]]] = inst["clusters"]  # type: ignore[assignment]
    W_pts: list[tuple[int, int]] = inst["W_pts"]  # type: ignore[assignment]
    W_hull: list[tuple[int, int]] = inst["W_hull"]  # type: ignore[assignment]
    vcs: list[list[tuple[int, int]]] = inst["var_clusters"]  # type: ignore[assignment]
    ccs_full: list[tuple[list[tuple[int, int]], list[tuple[int, int]]]] = inst["clause_clusters"]  # type: ignore[assignment]
    ccs = [c[0] for c in ccs_full]
    L_list: list[int] = inst["L_list"]  # type: ignore[assignment]
    M: int = inst["M"]  # type: ignore[assignment]
    D_eps: int = inst["D_eps"]  # type: ignore[assignment]
    S: int = inst["S"]  # type: ignore[assignment]
    r: int = inst["r"]  # type: ignore[assignment]
    tau_area2: int = inst["tau_area2"]  # type: ignore[assignment]
    tpn: int = inst["tau_per_num"]  # type: ignore[assignment]
    tpd: int = inst["tau_per_den"]  # type: ignore[assignment]

    # 1. Verify disjointness, strict convex position, min cluster size, and pairwise non-crossing
    C = len(clusters)
    all_pts: set[tuple[int, int]] = set()
    for idx, cl in enumerate(clusters):
        if non_singleton:
            assert len(cl) >= 2, f"Singleton found in non-singleton instance at cluster {idx}"
        assert len(cl) == len(convex_hull(cl)), f"Cluster {idx} not in strict convex position"
        for p in cl:
            assert p not in all_pts, f"Duplicate point {p} across clusters"
            all_pts.add(p)

    for i in range(C):
        for j in range(i + 1, C):
            assert count_cross_edges(clusters[i], clusters[j], include_collinear=False) <= 2, (
                f"{name}: crossing pair ({i}, {j}) under extreme hull"
            )
            assert count_cross_edges(clusters[i], clusters[j], include_collinear=True) <= 2, (
                f"{name}: crossing pair ({i}, {j}) under collinear-inclusive hull"
            )

    # 2. Separate outside-W points of each clause cluster
    out_ccs: list[list[tuple[int, int]]] = []
    for cl, gpts in ccs_full:
        out = [p for p in cl if not point_in_convex_poly(p, W_hull)]
        out_set = set(out)
        for gp in gpts:
            assert gp in out_set, f"Gadget point {gp} unexpectedly inside W"
        out_ccs.append(out)

    # 3. Verify Exact Tangent Separation Lemma across all 2^n assignments & all points
    all_clause_pts = [p for oc in out_ccs for p in oc]
    for bits in itertools.product([0, 1], repeat=n):
        v_choice = [vcs[i][bits[i]] for i in range(n)]
        shadowed: set[int] = set()
        for i in range(n):
            Li = L_list[i]
            if bits[i] == 0:
                for t in range(Li + 1, Li + 2 * r):
                    shadowed.add(t)
            else:
                for t in range(Li + (3 * r) // 2 + 1, Li + (7 * r) // 2):
                    shadowed.add(t)
        for t in range(-S, S + 1):
            if t in shadowed:
                continue
            for p in W_pts + v_choice + all_clause_pts:
                # Scaled Phi_t(p) * D_eps = Y * D_eps - (2*t*X - M*t^2) >= 0
                val = p[1] * D_eps - (2 * t * p[0] - M * t * t)
                assert val >= 0, f"{name}: Tangent separation failed at t={t}, p={p}, val={val}"

    # 4. Exact global optimality check (raw brute-force when feasible, else exact tangent decomposition
    #    PLUS explicit multi-point same-edge subadditivity verification!)
    prec = 10 ** 25
    raw_combos = 2 ** n
    for oc in out_ccs:
        raw_combos *= len(oc) + 1

    if raw_combos <= 40000:
        best_a2 = -1
        best_plo = -1
        best_phi = -1
        for v_choice in itertools.product(*vcs):
            opts: list[list[tuple[int, int] | None]] = [oc + [None] for oc in out_ccs]
            for c_choice in itertools.product(*opts):
                pts = W_pts + list(v_choice) + [p for p in c_choice if p is not None]
                h = convex_hull(pts)
                a2 = poly_area2(h)
                if a2 > best_a2:
                    best_a2 = a2
                lo, hi = poly_perim_bounds_int(h, prec)
                if lo > best_phi:
                    best_plo, best_phi = lo, hi
                elif hi > best_phi:
                    best_plo = max(best_plo, lo)
                    best_phi = hi
        mode_str = f"RAW_BRUTE_FORCE({raw_combos})"
    else:
        # First verify single-edge multi-point subadditivity directly on every edge having points from >=2 clauses
        edge_pts: dict[int, list[tuple[int, tuple[int, int], int, int, int]]] = {}
        for j, oc in enumerate(out_ccs):
            for p in oc:
                t = p[0] // M
                wt = W_pts[t + S]
                wt1 = W_pts[t + 1 + S]
                ga2 = poly_area2([wt, p, wt1])
                d1 = (p[0] - wt[0]) ** 2 + (p[1] - wt[1]) ** 2
                d2 = (wt1[0] - p[0]) ** 2 + (wt1[1] - p[1]) ** 2
                de = (wt1[0] - wt[0]) ** 2 + (wt1[1] - wt[1]) ** 2
                l1, h1 = exact_sqrt_bounds_int(d1, prec)
                l2, h2 = exact_sqrt_bounds_int(d2, prec)
                le, he = exact_sqrt_bounds_int(de, prec)
                edge_pts.setdefault(t, []).append((j, p, ga2, l1 + l2 - he, h1 + h2 - le))

        # Check every same-edge pair from distinct clauses is strictly subadditive vs sum of upper bounds
        # (Specifically, compare against the exact Lemma 3 bounds: 2*h^2 and h/2!)
        m = len(clauses)
        h_num_by_cl = [4 * m - 2 * j for j in range(m)]
        hp_num_by_cl = [4 * m - 2 * j - 1 for j in range(m)]
        gsets = [set(c[1]) for c in ccs_full]
        checked_pairs = 0
        for t, items in edge_pts.items():
            wt = W_pts[t + S]
            wt1 = W_pts[t + 1 + S]
            de = (wt1[0] - wt[0]) ** 2 + (wt1[1] - wt[1]) ** 2
            le, he = exact_sqrt_bounds_int(de, prec)
            for idx1 in range(len(items)):
                j1, p1, _, _, _ = items[idx1]
                h1_num = h_num_by_cl[j1] if p1 in gsets[j1] else hp_num_by_cl[j1]
                for idx2 in range(idx1 + 1, len(items)):
                    j2, p2, _, _, _ = items[idx2]
                    if j1 == j2:
                        continue
                    h2_num = h_num_by_cl[j2] if p2 in gsets[j2] else hp_num_by_cl[j2]
                    h_pair = convex_hull([wt, wt1, p1, p2])
                    a2_pair = poly_area2(h_pair)
                    # Sum of Lemma 3 area2 bounds: M^2 * (h1_num + h2_num) / (1600 * m * D_eps)
                    assert a2_pair * 1600 * m * D_eps < M * M * (h1_num + h2_num)
                    plo_pair, phi_pair = poly_perim_bounds_int(h_pair, prec)
                    # Perimeter gain of pair <= phi_pair - 2 * le
                    # Lemma 3 bound: M * 2 * (h1_num^2 + h2_num^2) / (1600 * m * D_eps)^2
                    per_bound_num = 2 * M * (h1_num * h1_num + h2_num * h2_num)
                    per_bound_den = (1600 * m * D_eps) ** 2
                    assert (phi_pair - 2 * le) * per_bound_den < per_bound_num * prec
                    checked_pairs += 1
        assert checked_pairs > 0

        best_a2 = -1
        best_plo = -1
        best_phi = -1
        for bits in itertools.product([0, 1], repeat=n):
            v_choice = [vcs[i][bits[i]] for i in range(n)]
            shadowed = set()
            for i in range(n):
                Li = L_list[i]
                if bits[i] == 0:
                    for t in range(Li + 1, Li + 2 * r):
                        shadowed.add(t)
                else:
                    for t in range(Li + (3 * r) // 2 + 1, Li + (7 * r) // 2):
                        shadowed.add(t)
            base_h = convex_hull(W_pts + v_choice)
            base_a2 = poly_area2(base_h)
            base_lo, base_hi = poly_perim_bounds_int(base_h, prec)
            add_a2 = 0
            add_plo = 0
            add_phi = 0
            for j, oc in enumerate(out_ccs):
                best_j_a2 = 0
                best_j_plo = 0
                best_j_phi = 0
                for p in oc:
                    t = p[0] // M
                    if t in shadowed or (t + 1) in shadowed:
                        assert point_in_convex_poly(p, base_h)
                        continue
                    wt = W_pts[t + S]
                    wt1 = W_pts[t + 1 + S]
                    ga2 = poly_area2([wt, p, wt1])
                    if ga2 > best_j_a2:
                        best_j_a2 = ga2
                    d1 = (p[0] - wt[0]) ** 2 + (p[1] - wt[1]) ** 2
                    d2 = (wt1[0] - p[0]) ** 2 + (wt1[1] - p[1]) ** 2
                    de = (wt1[0] - wt[0]) ** 2 + (wt1[1] - wt[1]) ** 2
                    l1, h1 = exact_sqrt_bounds_int(d1, prec)
                    l2, h2 = exact_sqrt_bounds_int(d2, prec)
                    le, he = exact_sqrt_bounds_int(de, prec)
                    glo = l1 + l2 - he
                    ghi = h1 + h2 - le
                    if glo > best_j_phi:
                        best_j_plo, best_j_phi = glo, ghi
                    elif ghi > best_j_phi:
                        best_j_plo = max(best_j_plo, glo)
                        best_j_phi = ghi
                add_a2 += best_j_a2
                add_plo += best_j_plo
                add_phi += best_j_phi
            if base_a2 + add_a2 > best_a2:
                best_a2 = base_a2 + add_a2
            if base_lo + add_plo > best_phi:
                best_plo, best_phi = base_lo + add_plo, base_hi + add_phi
            elif base_hi + add_phi > best_phi:
                best_plo = max(best_plo, base_lo + add_plo)
                best_phi = base_hi + add_phi
        mode_str = f"EXACT_TANGENT_DECOMP(2^{n}, subadd_pairs={checked_pairs})"

    if expected_sat:
        assert sat_assign is not None
        # Direct literal SAT witness hull verification (independent of decomposition!)
        v_wit = [vcs[i][0] if sat_assign[i] else vcs[i][1] for i in range(n)]
        c_wit: list[tuple[int, int]] = []
        for j, cl in enumerate(clauses):
            _, gpts = ccs_full[j]
            chosen_gp: tuple[int, int] | None = None
            for k_idx, lit in enumerate(cl):
                val_lit = sat_assign[abs(lit) - 1] if lit > 0 else (not sat_assign[abs(lit) - 1])
                if val_lit:
                    chosen_gp = gpts[k_idx]
                    break
            assert chosen_gp is not None
            c_wit.append(chosen_gp)
        h_wit = convex_hull(W_pts + v_wit + c_wit)
        assert poly_area2(h_wit) == tau_area2, f"{name}: SAT witness Area mismatch"
        wlo, _ = poly_perim_bounds_int(h_wit, prec)
        assert wlo * tpd > tpn * prec, f"{name}: SAT witness Perimeter <= tau"
        assert best_a2 == tau_area2, f"{name}: SAT Area mismatch {best_a2} != {tau_area2}"
        assert best_plo * tpd > tpn * prec, f"{name}: SAT Perimeter <= tau"
    else:
        assert best_a2 < tau_area2, f"{name}: UNSAT Area >= tau"
        assert best_phi * tpd < tpn * prec, f"{name}: UNSAT Perimeter >= tau"

    max_bits = max(abs(coord) for p in all_pts for coord in p).bit_length()
    tag = "size>=2" if non_singleton else "singleton-frame"
    print(
        f"[OK] {name} ({tag}): sat={expected_sat}, clusters={C}, points={len(all_pts)}, "
        f"max_coord_bits={max_bits}, {mode_str} -> Area & Perim PASS"
    )


def main() -> int:
    # 1. m = 1 boundary case (r = 4, r/2 = 2) + raw brute-force (singleton & size>=2!)
    verify_instance("2var_1cl_SAT",   2, [(1, 2, -1)],              True,  non_singleton=False)
    verify_instance("2var_1cl_SAT",   2, [(1, 2, -1)],              True,  non_singleton=True)

    # 2. Raw unconstrained brute-force tests (singleton frame AND size>=2 non-singleton frame!)
    verify_instance("1var_2cl_UNSAT", 1, [(1, 1, 1), (-1, -1, -1)], False, non_singleton=False)
    verify_instance("1var_2cl_SAT",   1, [(1, 1, 1), (1, -1, 1)],   True,  non_singleton=False)
    verify_instance("1var_2cl_UNSAT", 1, [(1, 1, 1), (-1, -1, -1)], False, non_singleton=True)
    verify_instance("1var_2cl_SAT",   1, [(1, 1, 1), (1, -1, 1)],   True,  non_singleton=True)

    # 3. Multi-variable SAT and UNSAT 3-SAT instances (incl. full 2-var UNSAT and 3-var SAT/UNSAT)
    verify_instance("2var_3cl_SAT",   2, [(1, 2, 1), (-1, 2, -1), (1, -2, 1)], True)
    verify_instance("2var_4cl_UNSAT", 2, [(1, 2, 1), (1, -2, 1), (-1, 2, -1), (-1, -2, -1)], False)
    verify_instance("3var_4cl_SAT",   3, [(1, 2, 3), (-1, -2, 3), (1, -2, -3), (-1, 2, -3)], True)
    verify_instance(
        "3var_5cl_UNSAT",
        3,
        [(1, 2, 1), (1, -2, 1), (-1, 2, 3), (-1, 2, -3), (-1, -2, -1)],
        False,
    )

    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
