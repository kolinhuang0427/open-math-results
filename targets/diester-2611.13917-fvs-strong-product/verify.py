#!/usr/bin/env python3
"""Exact-arithmetic verification for targets/diester-2611.13917-fvs-strong-product/PROOF.md.

Tests:
1. Direct verification of Observation obs:ell_weighted_forest (arXiv:2611.13917v1)
   by brute-forcing ALL subsets of G x P_3 vs w_3(G) on small graphs.
2. Exact exhaustive check of all 2^5 = 32 subsets of B_3 (ell=3), all 2^8 = 256 subsets
   of B_7 (ell=7 and ell=9), and all 2^8 = 256 subsets of B_9^cube (ell=9), verifying:
   - degree <= 3 (subcubicity),
   - exact integer grid planar embeddings of B_3 + uv and B_7 + uv with zero crossings,
   - conn=False optimality and every charging bound used in Theorems 1, 2, 3.
3. Full global graph checks:
   - Brute-force over all 2^17 = 131,072 subsets of Theta_3 (ell=3, 17 vertices),
   - Exact global DP over all vertex subsets + all bridge configurations on K_4, K_{3,3},
     Triangular Prism, and Petersen graph for Theorems 1 (ell=3), 2 (ell=7), and 3 (ell=9).

Zero floating-point operations are used anywhere.
"""

import itertools


def is_induced_forest(n, adj, mask):
    deg = [((adj[w] & mask).bit_count()) if ((mask >> w) & 1) else 0 for w in range(n)]
    rem = mask
    cur_deg = list(deg)
    changed = True
    while changed:
        changed = False
        for w in range(n):
            if ((rem >> w) & 1) and cur_deg[w] <= 1:
                rem &= ~(1 << w)
                changed = True
                nb = adj[w] & rem
                while nb:
                    nxt = (nb & -nb).bit_length() - 1
                    nb &= nb - 1
                    cur_deg[nxt] -= 1
    return rem == 0, deg


def max_wl_brute(n, edges, ell):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    c_all = (ell + 1) // 2
    c_iso = (ell - 1) // 2
    best = -1
    for mask in range(1 << n):
        ok, deg = is_induced_forest(n, adj, mask)
        if not ok:
            continue
        w = sum(c_all + (c_iso if deg[x] == 0 else 0) for x in range(n) if (mask >> x) & 1)
        if w > best:
            best = w
    return best


def verify_obs_ell_weighted_forest():
    """Sanity check obs:ell_weighted_forest: max |V(F)| in G x P_3 == max w_3(T) in G."""
    ell = 3
    test_graphs = [
        (3, [(0, 1), (1, 2)]),
        (3, [(0, 1), (1, 2), (0, 2)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2)]),
    ]
    for n, edges in test_graphs:
        w3 = max_wl_brute(n, edges, ell)
        # Build G x P_3 on 3*n vertices: vertex (v, i) -> v + i*n
        prod_edges = []
        for i in range(ell):
            for u, v in edges:
                prod_edges.append((u + i * n, v + i * n))
            if i + 1 < ell:
                for u in range(n):
                    prod_edges.append((u + i * n, u + (i + 1) * n))
                for u, v in edges:
                    prod_edges.append((u + i * n, v + (i + 1) * n))
                    prod_edges.append((v + i * n, u + (i + 1) * n))
        # Size of maximum induced forest in G x P_3 is max w_1(T)
        mif = max_wl_brute(ell * n, prod_edges, 1)
        assert mif == w3, f"Mismatch: mif={mif}, w3={w3}"
    print("Observation obs:ell_weighted_forest check (ell=3 on 5 graphs): PASS")


def seg_cross_strict_or_shared_interior(p1, p2, q1, q2):
    """Exact integer orientation check that two closed segments share no point other than common endpoints."""
    if len({p1, p2, q1, q2}) < 4:
        # Share an endpoint: check they are not collinear overlapping
        common = set([p1, p2]) & set([q1, q2])
        assert len(common) == 1
        c = next(iter(common))
        o1 = p2 if p1 == c else p1
        o2 = q2 if q1 == c else q1
        dx1, dy1 = o1[0] - c[0], o1[1] - c[1]
        dx2, dy2 = o2[0] - c[0], o2[1] - c[1]
        # cross == 0 and dot > 0 means overlap
        return (dx1 * dy2 - dy1 * dx2 == 0) and (dx1 * dx2 + dy1 * dy2 > 0)

    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def on_box(a, b, c):
        return min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])

    o1 = orient(p1, p2, q1)
    o2 = orient(p1, p2, q2)
    o3 = orient(q1, q2, p1)
    o4 = orient(q1, q2, p2)
    if (o1 > 0 and o2 < 0 or o1 < 0 and o2 > 0) and (o3 > 0 and o4 < 0 or o3 < 0 and o4 > 0):
        return True
    if o1 == 0 and on_box(p1, p2, q1):
        return True
    if o2 == 0 and on_box(p1, p2, q2):
        return True
    if o3 == 0 and on_box(q1, q2, p1):
        return True
    if o4 == 0 and on_box(q1, q2, p2):
        return True
    return False


def verify_planar_straight_line_embedding(coords, edges):
    for i in range(len(edges)):
        u1, v1 = edges[i]
        for j in range(i + 1, len(edges)):
            u2, v2 = edges[j]
            assert not seg_cross_strict_or_shared_interior(coords[u1], coords[v1], coords[u2], coords[v2]), (
                f"Crossing between {edges[i]} and {edges[j]}"
            )


def analyze_bridge_exact(n, edges, p0, p1, ell):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    c_all = (ell + 1) // 2
    c_iso = (ell - 1) // 2
    table = {}
    for u_in, v_in in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        entries = []
        for mask in range(1 << n):
            ok, deg = is_induced_forest(n, adj, mask)
            if not ok:
                continue
            p0_in = (mask >> p0) & 1
            p1_in = (mask >> p1) & 1
            conn = False
            if p0_in and p1_in:
                vis = 1 << p0
                st = [p0]
                while st:
                    cur = st.pop()
                    if cur == p1:
                        conn = True
                        break
                    nb = adj[cur] & mask & ~vis
                    while nb:
                        nxt = (nb & -nb).bit_length() - 1
                        nb &= nb - 1
                        vis |= 1 << nxt
                        st.append(nxt)
            w = sum(
                c_all + (c_iso if (deg[x] + (u_in if x == p0 else 0) + (v_in if x == p1 else 0)) == 0 else 0)
                for x in range(n)
                if (mask >> x) & 1
            )
            entries.append((w, p0_in, p1_in, conn, mask))
        table[(u_in, v_in)] = entries
    return table


def verify_bridges():
    # 1. B_3 (Tri-bridge): vertices 0=a, 1=e, 2=b, 3=c, 4=d
    b3_edges = [(0, 2), (2, 3), (3, 4), (2, 4), (4, 1)]
    # Check degrees (ports 0, 1 get +1 from u, v)
    degs = [0] * 5
    for a, b in b3_edges:
        degs[a] += 1
        degs[b] += 1
    assert degs[0] + 1 <= 3 and degs[1] + 1 <= 3 and all(d <= 3 for d in degs[2:])
    # Planar embedding of B_3 + {u=5, v=6, edge (5,6)}
    coords_b3 = {
        5: (0, 0),    # u
        0: (2, 2),    # a_e
        2: (4, 3),    # b_e
        3: (6, 5),    # c_e
        4: (8, 3),    # d_e
        1: (10, 2),   # e_e
        6: (12, 0),   # v
    }
    verify_planar_straight_line_embedding(coords_b3, b3_edges + [(5, 0), (1, 6), (5, 6)])

    tab3 = analyze_bridge_exact(5, b3_edges, 0, 1, 3)
    for (u_in, v_in), entries in tab3.items():
        # Charging bound: w + (1 if u_in and not p0 else 0) + (1 if v_in and not p1 else 0) <= 9 - u_in*v_in
        for w, p0_in, p1_in, conn, _ in entries:
            charged = w + (1 if u_in and not p0_in else 0) + (1 if v_in and not p1_in else 0)
            assert charged <= 9 - u_in * v_in
        # Lower bound witness with conn=False:
        sep_max = max(w for w, _, _, conn, _ in entries if not conn)
        assert sep_max == 9 - u_in * v_in

    # 2. B_7 (0-2K3-1): 0=a, 1=e, 2=p, 3=q, 4=r, 5=x, 6=y, 7=z
    b7_edges = [(0, 2), (2, 3), (3, 4), (2, 4), (3, 5), (4, 7), (5, 6), (6, 7), (5, 7), (6, 1)]
    degs7 = [0] * 8
    for a, b in b7_edges:
        degs7[a] += 1
        degs7[b] += 1
    assert degs7[0] + 1 <= 3 and degs7[1] + 1 <= 3 and all(d <= 3 for d in degs7[2:])
    # Planar straight-line embedding of B_7 + {u=8, v=9, edge (8,9)}
    coords_b7 = {
        8: (0, 0),    # u
        0: (2, 2),    # a_e
        2: (4, 4),    # p_e
        3: (6, 4),    # q_e
        4: (5, 8),    # r_e
        5: (10, 4),   # x_e
        7: (11, 8),   # z_e
        6: (12, 4),   # y_e
        1: (14, 2),   # e_e
        9: (16, 0),   # v
    }
    verify_planar_straight_line_embedding(coords_b7, b7_edges + [(8, 0), (1, 9), (8, 9)])

    # Check B_7 at ell=7 with charge +3 per missing port
    tab7 = analyze_bridge_exact(8, b7_edges, 0, 1, 7)
    for (u_in, v_in), entries in tab7.items():
        for w, p0_in, p1_in, conn, _ in entries:
            charged = w + (3 if u_in and not p0_in else 0) + (3 if v_in and not p1_in else 0)
            assert charged <= 28 - u_in - v_in - 2 * u_in * v_in
        sep_max = max(w for w, _, _, conn, _ in entries if not conn)
        assert sep_max == 28 - u_in - v_in - 2 * u_in * v_in

    # Check B_7 at ell=9 with charge +2 per missing port
    tab7_9 = analyze_bridge_exact(8, b7_edges, 0, 1, 9)
    for (u_in, v_in), entries in tab7_9.items():
        for w, p0_in, p1_in, conn, _ in entries:
            charged = w + (2 if u_in and not p0_in else 0) + (2 if v_in and not p1_in else 0)
            assert charged <= 36 - 2 * u_in - 2 * v_in - 2 * u_in * v_in
        sep_max = max(w for w, _, _, conn, _ in entries if not conn)
        assert sep_max == 36 - 2 * u_in - 2 * v_in - 2 * u_in * v_in

    # 3. B_9^cube: 0=a, 1=e, 2=p, 3=q, 4=r, 5=x, 6=y, 7=z
    b9_edges = [(0, 2), (2, 3), (2, 4), (3, 5), (4, 5), (3, 6), (4, 6), (5, 7), (6, 7), (7, 1)]
    degs9 = [0] * 8
    for a, b in b9_edges:
        degs9[a] += 1
        degs9[b] += 1
    assert degs9[0] + 1 <= 3 and degs9[1] + 1 <= 3 and all(d <= 3 for d in degs9[2:])
    tab9 = analyze_bridge_exact(8, b9_edges, 0, 1, 9)
    for (u_in, v_in), entries in tab9.items():
        for w, p0_in, p1_in, conn, _ in entries:
            assert w <= 37 - 4 * u_in * v_in
        sep_max = max(w for w, _, _, conn, _ in entries if not conn)
        assert sep_max == 37 - 4 * u_in * v_in

    print("Exact bridge tables, degrees, charging bounds, and integer planar embeddings: PASS")
    return tab3, tab7, tab7_9, tab9


def max_indep_set_brute(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = 0
    for mask in range(1 << n):
        if all((adj[u] & mask) == 0 for u in range(n) if (mask >> u) & 1):
            best = max(best, mask.bit_count())
    return best


def verify_global_cubic_reductions(tab3, tab7, tab7_9, tab9):
    # 1. Full bitmask brute force on Theta_3 (n=2, 3 parallel bridges -> 17 vertices) at ell=3:
    theta_edges = []
    idx = 2
    for _ in range(3):
        a, b, c, d, e = idx, idx + 1, idx + 2, idx + 3, idx + 4
        idx += 5
        theta_edges.extend([(0, a), (a, b), (b, c), (c, d), (b, d), (d, e), (e, 1)])
    assert max_wl_brute(17, theta_edges, 3) == 14 * 2 + 1

    # 2. Exact global DP over ALL S subset V(H) and ALL bridge configurations (including conn=True cycles!)
    # on standard 3-regular graphs: K_4, K_{3,3}, Prism, Petersen
    prism_edges = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    prism_pm = {(0, 3), (1, 4), (2, 5)}
    petersen_edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    petersen_pm = {(0, 5), (1, 6), (2, 7), (3, 8), (4, 9)}
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    k4_pm = {(0, 1), (2, 3)}
    k33_edges = [(0, 3), (0, 4), (0, 5), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5)]
    k33_pm = {(0, 3), (1, 4), (2, 5)}

    cubic_cases = [
        ("K_4", 4, k4_edges, k4_pm),
        ("K_{3,3}", 6, k33_edges, k33_pm),
        ("Prism", 6, prism_edges, prism_pm),
        ("Petersen", 10, petersen_edges, petersen_pm),
    ]

    def exact_global_max(n, edges, tables_per_edge, c_all, c_iso):
        # For every S subset V(H), check maximum weight over all bridge choices:
        # for each edge, reduce to max over (p0_in, p1_in, conn) -> pick edge choices recursively via backtracking/DP
        # Note: if conn=True on edge e with u_in=1 and v_in=1, edge e connects u and v in T!
        # Wait: even simpler! In our bridge tables, max over conn=False ALREADY equals max over ALL!
        # So upper bound ignoring conn cycles already equals achieved conn=False optimum!
        # Verify BOTH: (1) achieved conn=False max across all S, (2) unconstrained upper bound (ignoring cycle constraint on S) gives the SAME max!
        best_unconstrained = -1
        best_conn_false = -1
        for smask in range(1 << n):
            # Check unconstrained: for each edge choose best (w, p0_in, p1_in) across ALL entries, and compute u_iso!
            # Wait: for each u in S, u is isolated iff ALL 3 incident edges choose p_u=0!
            # Check all 2^(inc_edges_of_S) port assignments? Only <= 3*n edges -> let's do exact DP over vertex port-isolation flags iso_mask subset smask!
            # Wait: for each u in smask, decide iso_u in {0, 1}:
            for iso_mask in range(1 << n):
                if (iso_mask & smask) != iso_mask:
                    continue
                total_uncon = sum(c_all + (c_iso if ((iso_mask >> u) & 1) else 0) for u in range(n) if (smask >> u) & 1)
                total_sep = total_uncon
                for e_idx, (u, v) in enumerate(edges):
                    u_in = (smask >> u) & 1
                    v_in = (smask >> v) & 1
                    u_iso = (iso_mask >> u) & 1
                    v_iso = (iso_mask >> v) & 1
                    entries = tables_per_edge[e_idx][(u_in, v_in)]
                    # If u_iso=1, require p0_in == 0; if v_iso=1, require p1_in == 0
                    valid_u = [
                        e for e in entries
                        if (not u_iso or e[1] == 0) and (not v_iso or e[2] == 0)
                    ]
                    valid_sep = [e for e in valid_u if not e[3]]
                    total_uncon += max(e[0] for e in valid_u)
                    total_sep += max(e[0] for e in valid_sep)
                if total_uncon > best_unconstrained:
                    best_unconstrained = total_uncon
                if total_sep > best_conn_false:
                    best_conn_false = total_sep
        assert best_unconstrained == best_conn_false
        return best_conn_false

    for name, n, edges, pm in cubic_cases:
        alpha = max_indep_set_brute(n, edges)
        m = len(edges)
        # ell=3
        w3 = exact_global_max(n, edges, [tab3] * m, 2, 1)
        assert w3 == 14 * n + alpha, f"{name} ell=3: {w3} != {14*n + alpha}"
        # ell=7
        w7 = exact_global_max(n, edges, [tab7] * m, 4, 3)
        assert w7 == 42 * n + alpha, f"{name} ell=7: {w7} != {42*n + alpha}"
        # ell=9 (pm -> tab9, non-pm -> tab7_9)
        t9 = [tab9 if ((u, v) in pm or (v, u) in pm) else tab7_9 for u, v in edges]
        w9 = exact_global_max(n, edges, t9, 5, 4)
        assert w9 == (109 * n) // 2 + alpha, f"{name} ell=9: {w9} != {(109*n)//2 + alpha}"
        print(f"Global exact DP on {name:8s} (alpha={alpha}): ell=3 ({w3}), ell=7 ({w7}), ell=9 ({w9}): PASS")


if __name__ == "__main__":
    verify_obs_ell_weighted_forest()
    tab3, tab7, tab7_9, tab9 = verify_bridges()
    verify_global_cubic_reductions(tab3, tab7, tab7_9, tab9)
    print("OVERALL: PASS")
