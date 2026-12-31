#!/usr/bin/env python3
"""Exact pure-integer verification of the all-Phi counterexample to the
Lubiw-O'Rourke (CCCG 2017, arXiv:1707.00219v1) convex-cap unfolding conjecture.

Zero floating-point arithmetic, zero '/' division, zero trigonometric calls.
All geometric, topological, combinatorial, and analytic bounds are certified
in exact arbitrary-precision integer arithmetic.
"""

from collections import deque
import math
import sys

# 58 exact integer vertices:
#   0 = v0 = (0, 0)    [origin s of Algorithm 1 in Q0]
#   1 = v1 = (14, 0)   [on +x-axis in Q0; edge (0, 1) at 0 deg]
#   2 = v2 = (14, 14)  [in Q0; edge (1, 2) at 90 deg]
#   3..37: remaining 35 interior vertices (all strictly inside circle)
#   38..57: 20 boundary vertices lying EXACTLY on (x + 25)^2 + (y - 25)^2 = 65^2
CX = -25
CY = 25
R = 65
R2 = R * R  # 4225

PTS = [
    (0, 0), (14, 0), (14, 14), (3, 11), (31, 11), (9, -9),
    (-25, 24), (-8, 26), (-19, 39), (-38, 38), (-45, 22), (-31, 8),
    (-13, 10), (5, 29), (-3, 41), (-13, 54), (-32, 53), (-50, 50),
    (-55, 38), (-64, 20), (-51, 7), (-37, -7), (-18, -6), (23, 28),
    (16, 44), (5, 57), (-6, 68), (-25, 71), (-46, 67), (-60, 60),
    (-66, 49), (-74, 30), (-76, 19), (-70, 7), (-56, -6), (-44, -19),
    (-25, -23), (-7, -18),
    (-88, 9), (-77, -14), (-64, -27), (-41, -38), (-25, -40), (-9, -38),
    (14, -27), (27, -14), (38, 9), (40, 25), (38, 41), (27, 64),
    (14, 77), (-9, 88), (-25, 90), (-41, 88), (-64, 77), (-77, 64),
    (-88, 41), (-90, 25),
]

TRIS = [
    (55, 29, 54), (34, 39, 40), (45, 5, 44), (48, 23, 47), (12, 7, 6),
    (56, 30, 55), (30, 29, 55), (41, 35, 40), (35, 34, 40), (37, 43, 44),
    (5, 37, 44), (0, 37, 5), (1, 5, 45), (1, 0, 5), (4, 23, 2),
    (1, 4, 2), (4, 46, 47), (23, 4, 47), (46, 4, 45), (4, 1, 45),
    (3, 7, 12), (0, 3, 12), (3, 1, 2), (1, 3, 0), (27, 51, 52),
    (53, 27, 52), (50, 25, 49), (31, 56, 57), (31, 30, 56), (36, 41, 42),
    (36, 35, 41), (43, 36, 42), (37, 36, 43), (35, 21, 34), (36, 21, 35),
    (22, 0, 12), (0, 22, 37), (22, 36, 37), (22, 21, 36), (27, 26, 51),
    (26, 27, 15), (25, 26, 15), (51, 26, 50), (26, 25, 50), (28, 27, 53),
    (28, 53, 54), (29, 28, 54), (8, 9, 6), (7, 8, 6), (31, 18, 30),
    (27, 16, 15), (16, 8, 15), (8, 16, 9), (28, 16, 27), (24, 48, 49),
    (25, 24, 49), (24, 23, 48), (38, 32, 57), (32, 31, 57), (11, 12, 6),
    (11, 22, 12), (22, 11, 21), (17, 18, 9), (16, 17, 9), (30, 17, 29),
    (18, 17, 30), (17, 28, 29), (17, 16, 28), (14, 24, 25), (14, 25, 15),
    (14, 8, 7), (8, 14, 15), (21, 20, 34), (11, 20, 21), (24, 13, 23),
    (14, 13, 24), (13, 14, 7), (23, 13, 2), (13, 3, 2), (3, 13, 7),
    (20, 33, 34), (34, 33, 39), (33, 38, 39), (33, 32, 38), (32, 19, 31),
    (19, 18, 31), (33, 19, 32), (19, 33, 20), (19, 10, 18), (10, 19, 20),
    (18, 10, 9), (9, 10, 6), (10, 11, 6), (10, 20, 11),
]

# Exact integer rational arithmetic: pair (p, q) with q > 0, gcd(|p|, q) == 1
def q_make(p, q=1):
    assert isinstance(p, int) and isinstance(q, int) and q != 0
    if q < 0:
        p, q = -p, -q
    g = math.gcd(abs(p), q)
    return (p // g, q // g)


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    assert b[0] != 0
    return q_make(a[0] * b[1], a[1] * b[0])


def q_neg(a):
    return (-a[0], a[1])


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_min(a, b):
    return a if q_le(a, b) else b


def q_max(a, b):
    return a if q_le(b, a) else b


def det3(p1, p2, p3):
    return (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])


def check_mesh_and_planarity():
    n = len(PTS)
    assert n == 58 and len(set(PTS)) == 58
    assert len(TRIS) == 94

    # Check every triangle is positively oriented (CCW)
    tri_area2_sum = 0
    directed_edges = {}
    edge_tris = {}
    for ti, (a, b, c) in enumerate(TRIS):
        assert len({a, b, c}) == 3
        a2 = det3(PTS[a], PTS[b], PTS[c])
        assert a2 > 0, f"Triangle {ti} not CCW: area2={a2}"
        tri_area2_sum += a2
        for u, v in ((a, b), (b, c), (c, a)):
            assert (u, v) not in directed_edges, f"Duplicate directed edge {(u, v)}"
            directed_edges[(u, v)] = ti
            e = (u, v) if u < v else (v, u)
            edge_tris.setdefault(e, []).append(ti)

    # Manifold check: every undirected edge has 1 (boundary) or 2 (interior, oppositely oriented) faces
    bnd_dir_edges = []
    int_edges = []
    for (u, v), ts in edge_tris.items():
        if len(ts) == 1:
            if (u, v) in directed_edges:
                bnd_dir_edges.append((u, v))
            else:
                bnd_dir_edges.append((v, u))
        elif len(ts) == 2:
            assert (u, v) in directed_edges and (v, u) in directed_edges
            int_edges.append((u, v))
        else:
            raise AssertionError(f"Non-manifold edge {(u, v)}: {ts}")

    assert len(bnd_dir_edges) == 20 and len(int_edges) == 131
    assert n - len(edge_tris) + len(TRIS) == 1  # Euler characteristic of disk

    # Verify boundary is the exact simple strictly convex 20-cycle 38 -> 39 -> ... -> 57 -> 38
    nxt_map = {u: v for u, v in bnd_dir_edges}
    assert len(nxt_map) == 20
    cycle = [38]
    for _ in range(19):
        cycle.append(nxt_map[cycle[-1]])
    assert nxt_map[cycle[-1]] == 38
    assert cycle == list(range(38, 58))

    # Strict convexity of outer 20-gon and exact shoelace area2 match
    poly_area2 = 0
    for i in range(20):
        u = cycle[i]
        v = cycle[(i + 1) % 20]
        w = cycle[(i + 2) % 20]
        assert det3(PTS[u], PTS[v], PTS[w]) > 0
        poly_area2 += PTS[u][0] * PTS[v][1] - PTS[u][1] * PTS[v][0]
    assert poly_area2 == tri_area2_sum, f"Area mismatch: {poly_area2} vs {tri_area2_sum}"

    # Verify every interior vertex lies strictly inside the convex boundary 20-gon
    for vi in range(38):
        for i in range(20):
            u, v = cycle[i], cycle[(i + 1) % 20]
            assert det3(PTS[u], PTS[v], PTS[vi]) > 0

    # Verify zero boundary-ear triangles (optional sanity) and exact (0,1), (1,2) edges
    assert (0, 1) in edge_tris and (1, 2) in edge_tris
    print(f"[PASS 1] Planar manifold triangulation: V={n}, E={len(edge_tris)}, F={len(TRIS)}, "
          f"chi=1, 2*Area={poly_area2}, strictly convex 20-gon boundary.")
    return edge_tris, int_edges, set(cycle)


def check_heights_convexity_and_slope(edge_tris, int_edges, bnd_set):
    h = [R2 - (x - CX) * (x - CX) - (y - CY) * (y - CY) for x, y in PTS]
    for v in range(len(PTS)):
        if v in bnd_set:
            assert h[v] == 0, f"Boundary vertex {v} has h={h[v]} != 0"
        else:
            assert h[v] > 0, f"Interior vertex {v} has h={h[v]} <= 0"

    # Strict concavity across EVERY interior edge (negative fold_det < 0)
    max_fold = None
    for a, b in int_edges:
        t1, t2 = edge_tris[(a, b)]
        c = [v for v in TRIS[t1] if v not in (a, b)][0]
        d = [v for v in TRIS[t2] if v not in (a, b)][0]
        if det3(PTS[a], PTS[b], PTS[c]) < 0:
            a, b = b, a
        assert det3(PTS[a], PTS[b], PTS[c]) > 0 and det3(PTS[a], PTS[b], PTS[d]) < 0
        fval = (
            h[d] * det3(PTS[a], PTS[b], PTS[c])
            - h[c] * det3(PTS[a], PTS[b], PTS[d])
            + h[b] * det3(PTS[a], PTS[c], PTS[d])
            - h[a] * det3(PTS[b], PTS[c], PTS[d])
        )
        assert fval < 0, f"Edge {(a, b)} not strictly convex: fold_det={fval}"
        if max_fold is None or fval > max_fold:
            max_fold = fval

    # Exact integer bound on face gradient norm^2: ||g_T||^2 <= 130^2 = 16900 for all 94 faces
    # For face (a, b, c) with area2 = det3(a,b,c) > 0:
    #   area2 * gx = (h_b - h_a)(y_c - y_a) - (h_c - h_a)(y_b - y_a)
    #   area2 * gy = (x_b - x_a)(h_c - h_a) - (x_c - x_a)(h_b - h_a)
    max_slope_bound_sq = 130 * 130
    for ti, (a, b, c) in enumerate(TRIS):
        a2 = det3(PTS[a], PTS[b], PTS[c])
        num_x = (h[b] - h[a]) * (PTS[c][1] - PTS[a][1]) - (h[c] - h[a]) * (PTS[b][1] - PTS[a][1])
        num_y = (PTS[b][0] - PTS[a][0]) * (h[c] - h[a]) - (PTS[c][0] - PTS[a][0]) * (h[b] - h[a])
        assert num_x * num_x + num_y * num_y <= max_slope_bound_sq * a2 * a2, f"Slope bound failed on tri {ti}"

    print(f"[PASS 2] Exact horizontal circle base (h=0 on all 20 bnd, h>0 on all 38 int), "
          f"strict convexity across ALL {len(int_edges)} interior edges (max fold_det={max_fold} < 0), "
          f"and exact ||grad_T|| <= 130 (so Phi(eps) <= 130*eps -> 0+).")
    return h


def check_acuteness_all_eps(h):
    # Check ALL 282 corners of ALL 94 triangles are strictly acute in 2D AND in 3D for ALL t = eps^2 in [0, 10^-6]
    # Because 3D dot product is C + a*b*t (linear in t), C > 0 and 10^6 * C + a*b > 0 suffices for ALL t in [0, 10^-6]!
    t_inv = 1000000  # T0 = 1 / 10^6
    min_ratio_num = None
    min_ratio_den = None
    for ti, (a, b, c) in enumerate(TRIS):
        cyc = (a, b, c)
        for idx in range(3):
            i, j, k = cyc[idx], cyc[(idx + 1) % 3], cyc[(idx + 2) % 3]
            ux, uy = PTS[j][0] - PTS[i][0], PTS[j][1] - PTS[i][1]
            vx, vy = PTS[k][0] - PTS[i][0], PTS[k][1] - PTS[i][1]
            A = ux * ux + uy * uy
            B = vx * vx + vy * vy
            C = ux * vx + uy * vy
            da = h[j] - h[i]
            db = h[k] - h[i]
            assert C > 0, f"2D non-acute at tri {ti}, corner {i}: C={C}"
            assert t_inv * C + da * db > 0, f"3D non-acute at t=T0, tri {ti}, corner {i}"
            # Also track minimum 2D cos^2 = C^2 / (A*B) (certifies < 84 deg since cos^2(84 deg) < 1/81)
            assert 81 * C * C > A * B, f"2D angle exceeds arccos(1/9)=83.62 deg at tri {ti}, corner {i}"
            if min_ratio_num is None or C * C * min_ratio_den < min_ratio_num * A * B:
                min_ratio_num, min_ratio_den = C * C, A * B

    print(f"[PASS 3] Strict acuteness across ALL 282 corners in 2D (min cos^2={min_ratio_num}/{min_ratio_den} > 1/81, "
          f"all angles < 83.63 deg) AND in 3D for EVERY eps in (0, 10^-3].")


def check_algorithm_1_and_dual_tree(edge_tris, bnd_set):
    n = len(PTS)
    adj = [set() for _ in range(n)]
    for a, b, c in TRIS:
        for u, v in ((a, b), (b, c), (c, a)):
            adj[u].add(v)
            adj[v].add(u)

    # Quadrants verbatim from AngMono.tex L617-622:
    #   Q0: x >= 0, y >= 0, excluding (x == 0 and y > 0) [includes origin s=(0,0) and +x-axis]
    #   Q1: x <= 0, y > 0
    #   Q2: x < 0, y <= 0
    #   Q3: x >= 0, y < 0
    def quad_of(v):
        x, y = PTS[v]
        if x >= 0 and y >= 0 and not (x == 0 and y > 0):
            return 0
        if x <= 0 and y > 0:
            return 1
        if x < 0 and y <= 0:
            return 2
        assert x >= 0 and y < 0
        return 3

    # Closed 90-degree wedge W(beta_j, u) verbatim from AngMono.tex L176-181:
    def in_wedge(u, v, j):
        dx = PTS[v][0] - PTS[u][0]
        dy = PTS[v][1] - PTS[u][1]
        if j == 0:
            return dx >= 0 and dy >= 0
        if j == 1:
            return dx <= 0 and dy >= 0
        if j == 2:
            return dx <= 0 and dy <= 0
        return dx >= 0 and dy <= 0

    # Verify quadrants partition all 58 vertices and (v0, v1, v2) are in Q0
    assert quad_of(0) == 0 and quad_of(1) == 0 and quad_of(2) == 0

    # Verify uniqueness of local cut degrees at v0 and v1:
    # No vertex u in Q0 \ {0, 1} can step into {0, 1} inside W(45 deg, u)
    for u in range(n):
        if u not in (0, 1) and quad_of(u) == 0:
            assert not in_wedge(u, 0, 0), f"Vertex {u} in Q0 could reach v0!"
            assert not in_wedge(u, 1, 0), f"Vertex {u} in Q0 could reach v1!"

    cut_edges = set()
    forest_verts = [set() for _ in range(4)]
    forest_edges = [set() for _ in range(4)]

    for j in range(4):
        Fj_v = forest_verts[j]
        Fj_e = forest_edges[j]
        q_int = [v for v in range(n) if v not in bnd_set and quad_of(v) == j]
        if j == 0:
            q_int = [0] + [v for v in q_int if v != 0]
        for start in q_int:
            if start in Fj_v:
                continue
            cur = start
            path = [cur]
            seen_in_path = {cur}
            while cur not in Fj_v and cur not in bnd_set:
                if j == 0 and cur == 0:
                    nxt = 1
                elif j == 0 and cur == 1:
                    nxt = 2
                else:
                    cands = [w for w in sorted(adj[cur]) if in_wedge(cur, w, j)]
                    assert cands, f"Algorithm 1 stuck at v={cur} in Q{j}"
                    nxt = cands[0]
                assert nxt in adj[cur] and in_wedge(cur, nxt, j)
                assert quad_of(nxt) == j, f"Step {cur}->{nxt} left quadrant Q{j}"
                assert nxt not in seen_in_path
                e = (cur, nxt) if cur < nxt else (nxt, cur)
                Fj_e.add(e)
                cut_edges.add(e)
                cur = nxt
                path.append(cur)
                seen_in_path.add(cur)
            Fj_v.update(path)

    # Check F0..F3 are pairwise vertex-disjoint (even on boundary roots!)
    for i in range(4):
        for j in range(i + 1, 4):
            assert not (forest_verts[i] & forest_verts[j]), f"F{i} and F{j} share vertices!"

    # Check every interior vertex is spanned, |F| == 38, acyclic, every component has exactly 1 boundary root
    all_int = set(range(38))
    spanned_v = set().union(*forest_verts)
    assert all_int.issubset(spanned_v)
    assert len(cut_edges) == 38
    f_adj = {v: [] for v in spanned_v}
    for u, v in cut_edges:
        f_adj[u].append(v)
        f_adj[v].append(u)
    vis = set()
    comp_count = 0
    for v in sorted(spanned_v):
        if v in vis:
            continue
        comp_count += 1
        comp = set()
        dq = deque([v])
        vis.add(v)
        while dq:
            u = dq.popleft()
            comp.add(u)
            for w in f_adj[u]:
                if w not in vis:
                    vis.add(w)
                    dq.append(w)
        comp_edges = sum(len(f_adj[u]) for u in comp) // 2
        assert comp_edges == len(comp) - 1, "Cycle in cut forest!"
        roots = comp & bnd_set
        assert len(roots) == 1, f"Component has {len(roots)} boundary roots != 1"

    # Check exact local degrees at v0 and v1
    v0_cuts = [e for e in cut_edges if 0 in e]
    v1_cuts = [e for e in cut_edges if 1 in e]
    assert v0_cuts == [(0, 1)]
    assert sorted(v1_cuts) == [(0, 1), (1, 2)]

    # Check dual graph of C \ F is a spanning tree of all 94 triangles
    dual_adj = [[] for _ in range(len(TRIS))]
    dual_edge_cnt = 0
    for e, ts in edge_tris.items():
        if len(ts) == 2 and e not in cut_edges:
            dual_adj[ts[0]].append(ts[1])
            dual_adj[ts[1]].append(ts[0])
            dual_edge_cnt += 1
    assert dual_edge_cnt == len(TRIS) - 1
    dvis = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in dual_adj[u]:
            if w not in dvis:
                dvis.add(w)
                dq.append(w)
    assert len(dvis) == len(TRIS)

    print(f"[PASS 4] Literal Algorithm 1 valid: 4 disjoint quadrant forests, {comp_count} boundary-rooted trees, "
          f"|F|=38, deg_F(v0)=1 (only (0,1)), deg_F(v1)=2 (only (0,1),(1,2)), dual spanning tree of all 94 faces.")
    return cut_edges


def check_fan_identities_and_all_eps_overlap(h, edge_tris, cut_edges):
    tris_ccw_shifts = set()
    for a, b, c in TRIS:
        tris_ccw_shifts.add((a, b, c))
        tris_ccw_shifts.add((b, c, a))
        tris_ccw_shifts.add((c, a, b))

    # 1) Exact 6-triangle CCW fan around v0 = 0 (all 5 interior edges uncut except (0, 1))
    fan0 = [(0, 1, 3), (0, 3, 12), (0, 12, 22), (0, 22, 37), (0, 37, 5), (0, 5, 1)]
    for t in fan0:
        assert t in tris_ccw_shifts
    # Verify all triangles incident to v0 are exactly these 6
    assert len([t for t in TRIS if 0 in t]) == 6
    # Verify every shared fan edge around v0 EXCEPT (0, 1) is uncut
    for idx in range(len(fan0) - 1):
        w = fan0[idx][2]
        assert w == fan0[idx + 1][1]
        e = (0, w) if 0 < w else (w, 0)
        assert e not in cut_edges, f"Fan edge {e} around v0 was cut!"
    assert (0, 1) in cut_edges
    # Verify exact 2D winding number == 1 around v0 (sums to exact 2*pi):
    # Count strict CCW crossings of the +x ray {y == 0, x > 0}:
    # Start edge (0->1) is on +x ray (y=0, x>0); subsequent rays go strictly through y>0, then y<0, back to (0->1).
    fan0_rays = [PTS[t[1]] for t in fan0]  # since PTS[0] == (0,0)
    assert fan0_rays[0] == (14, 0)
    assert fan0_rays[1][1] > 0 and fan0_rays[2][1] > 0  # upper half-plane
    assert fan0_rays[3][1] < 0 and fan0_rays[4][1] < 0 and fan0_rays[5][1] < 0  # lower half-plane
    for i in range(6):
        u = fan0_rays[i]
        v = fan0_rays[(i + 1) % 6]
        assert u[0] * v[1] - u[1] * v[0] > 0  # every step turns strictly CCW by < pi (in fact < pi/2!)
    # Because rays start on +x, enter y>0, cross -x once into y<0, and return to +x with each step in (0, pi/2),
    # the sum of the 6 2D angles around v0 is EXACTLY 2*pi!

    # 2) Exact 4-triangle right-side CCW fan around v1 = 1 (all 3 interior edges (1,5),(1,45),(1,4) uncut!)
    fan1_right = [(1, 0, 5), (1, 5, 45), (1, 45, 4), (1, 4, 2)]
    for t in fan1_right:
        assert t in tris_ccw_shifts
    for idx in range(len(fan1_right) - 1):
        w = fan1_right[idx][2]
        assert w == fan1_right[idx + 1][1]
        e = (1, w) if 1 < w else (w, 1)
        assert e not in cut_edges, f"Right-fan edge {e} around v1 was cut!"
    # Verify exact 2D angular sweep from v0-v1=(-14,0) [angle pi] CCW to v2-v1=(0,14) [angle 5*pi/2] == 3*pi/2:
    r1_vecs = [(PTS[v][0] - PTS[1][0], PTS[v][1] - PTS[1][1]) for v in (0, 5, 45, 4, 2)]
    assert r1_vecs[0] == (-14, 0)         # exact angle pi
    assert r1_vecs[1][0] < 0 and r1_vecs[1][1] < 0   # strictly in Q_III (pi, 3pi/2)
    assert r1_vecs[2][0] > 0 and r1_vecs[2][1] < 0   # strictly in Q_IV  (3pi/2, 2pi)
    assert r1_vecs[3][0] > 0 and r1_vecs[3][1] > 0   # strictly in Q_I   (2pi, 5pi/2)
    assert r1_vecs[4] == (0, 14)          # exact angle 5*pi/2
    for i in range(4):
        u, v = r1_vecs[i], r1_vecs[i + 1]
        assert u[0] * v[1] - u[1] * v[0] > 0
        assert u[0] * v[0] + u[1] * v[1] > 0  # every angle strictly in (0, pi/2)
    # Therefore the sum of the 4 2D right-fan angles around v1 is EXACTLY 3*pi/2!

    # 3) Exact rational Mean Value Theorem derivative bounds on t = eps^2 in [0, T0], T0 = 1/10^6:
    # For corner (i, j, k):
    #   theta'(t) = (N0 - N1 * t) / ((A + a^2 t)(B + b^2 t) sqrt(S^2 + D t))
    # with denominator strictly increasing in t, bounded in [W0, W_hi], where
    #   W0 = A * B * S,  W_hi = (A + a^2 T0)(B + b^2 T0)(S + D T0 / (2 S)).
    T0 = q_make(1, 1000000)

    def corner_deriv_bounds(i, j, k):
        ux, uy = PTS[j][0] - PTS[i][0], PTS[j][1] - PTS[i][1]
        vx, vy = PTS[k][0] - PTS[i][0], PTS[k][1] - PTS[i][1]
        S = ux * vy - uy * vx
        assert S > 0
        A = ux * ux + uy * uy
        B = vx * vx + vy * vy
        C = ux * vx + uy * vy
        assert A * B == C * C + S * S and C > 0
        da = h[j] - h[i]
        db = h[k] - h[i]
        D = A * db * db + B * da * da - 2 * C * da * db
        assert D >= 0
        N0 = q_make(C * (B * da * da + A * db * db) - 2 * A * B * da * db, 2)
        N1 = q_make(da * db * D, 2)
        W0 = q_make(A * B * S, 1)
        A_hi = q_add(q_make(A, 1), q_mul(q_make(da * da, 1), T0))
        B_hi = q_add(q_make(B, 1), q_mul(q_make(db * db, 1), T0))
        S_hi = q_add(q_make(S, 1), q_mul(q_make(D, 2 * S), T0))
        W_hi = q_mul(q_mul(A_hi, B_hi), S_hi)
        # Verify sqrt(S^2 + D*T0) <= S_hi by exact squaring: S_hi^2 >= S^2 + D*T0
        assert q_le(q_add(q_make(S * S, 1), q_mul(q_make(D, 1), T0)), q_mul(S_hi, S_hi))
        N_end = q_sub(N0, q_mul(N1, T0))
        M_min = q_min(N0, N_end)
        M_max = q_max(N0, N_end)
        lo = q_div(M_min, W_hi) if q_le(q_make(0, 1), M_min) else q_div(M_min, W0)
        hi = q_div(M_max, W0) if q_le(q_make(0, 1), M_max) else q_div(M_max, W_hi)
        assert q_le(lo, hi)
        return lo, hi

    sum0_lo = q_make(0, 1)
    sum0_hi = q_make(0, 1)
    for i, j, k in fan0:
        lo, hi = corner_deriv_bounds(i, j, k)
        sum0_lo = q_add(sum0_lo, lo)
        sum0_hi = q_add(sum0_hi, hi)
    om0_lo = q_neg(sum0_hi)
    om0_hi = q_neg(sum0_lo)

    d1_lo = q_make(0, 1)
    d1_hi = q_make(0, 1)
    for i, j, k in fan1_right:
        lo, hi = corner_deriv_bounds(i, j, k)
        d1_lo = q_add(d1_lo, lo)
        d1_hi = q_add(d1_hi, hi)

    # Check exact rational inequalities certifying uniform >3x margin for ALL eps in (0, 10^-3]:
    #   732 < om0_lo <= omega_0(eps)/eps^2 <= om0_hi < 857
    #   1318 < d1_lo <= delta_1(eps)/eps^2 <= d1_hi < 1554
    #   and 3 * (om0_hi / 2) < d1_lo!
    assert q_lt(q_make(732, 1), om0_lo) and q_lt(om0_hi, q_make(857, 1))
    assert q_lt(q_make(1318, 1), d1_lo) and q_lt(d1_hi, q_make(1554, 1))
    half_om0_hi = q_mul(om0_hi, q_make(1, 2))
    assert q_lt(q_mul(q_make(3, 1), half_om0_hi), d1_lo)

    # 4) Exact angular lower bound on T_R = (1, 4, 2) at v1:
    # Verify theta_R'(t) > 0 on [0, T0] and 2 * C_R^2 < A_R * B_R => theta_R(eps) >= theta_R(0) > pi/4 > 3/4 > d1_hi * T0!
    tr_lo, _ = corner_deriv_bounds(1, 4, 2)
    assert q_lt(q_make(0, 1), tr_lo)  # theta_R strictly increasing in t on [0, T0]
    ux_R, uy_R = PTS[4][0] - PTS[1][0], PTS[4][1] - PTS[1][1]
    vx_R, vy_R = PTS[2][0] - PTS[1][0], PTS[2][1] - PTS[1][1]
    A_R = ux_R * ux_R + uy_R * uy_R
    B_R = vx_R * vx_R + vy_R * vy_R
    C_R = ux_R * vx_R + uy_R * vy_R
    S_R = ux_R * vy_R - uy_R * vx_R
    assert S_R == 238 and 2 * C_R * C_R < A_R * B_R  # cos^2(theta_R(0)) < 1/2 => theta_R(0) > pi/4 > 3/4
    assert q_lt(q_mul(d1_hi, T0), q_make(3, 4))  # delta_1(eps) < 1554/10^6 < 3/4 < theta_R(eps)

    # 5) Exact radial altitude containment: ||l1 - r1|| < L01(eps)*omega_0(eps) < 1 < 10 < h_R(eps)!
    # L01(eps)^2 = 14^2 + (h[1] - h[0])^2 * t <= 196 + (h[1] - h[0])^2 * T0 < 225 = 15^2
    dh01 = h[1] - h[0]
    assert q_lt(q_add(q_make(14 * 14, 1), q_mul(q_make(dh01 * dh01, 1), T0)), q_make(15 * 15, 1))
    # Thus ||l1 - r1|| = 2*L01*sin(omega_0/2) < L01*omega_0 < 15 * (857 / 10^6) < 1
    assert 15 * 857 < 1000000
    # Altitude h_R(eps) of T_R from v1 to edge (v4, v2):
    # h_R(eps)^2 = ||(V4-V1)x(V2-V1)||^2 / ||V2-V4||^2 >= S_R^2 / (||p2-p4||^2 + (h[2]-h[4])^2 * T0) > 10^2 = 100!
    base2_2d = (PTS[2][0] - PTS[4][0]) ** 2 + (PTS[2][1] - PTS[4][1]) ** 2
    dh24 = h[2] - h[4]
    base2_hi = q_add(q_make(base2_2d, 1), q_mul(q_make(dh24 * dh24, 1), T0))
    assert q_lt(q_mul(q_make(100, 1), base2_hi), q_make(S_R * S_R, 1))

    # Also verify T_L = (1, 3, 0) is indeed a valid face of C(eps) containing vertex 1 (whose unfolded copy is l1)
    assert (1, 3, 0) in tris_ccw_shifts and (1, 4, 2) in tris_ccw_shifts

    print(f"[PASS 5] Exact fan-angle identities (sum at v0 = 2*pi, right fan at v1 = 3*pi/2) verified with zero trig.")
    print(f"[PASS 6] Exact MVT bounds for ALL eps in (0, 10^-3]: "
          f"omega_0/2 in (366, 429)*eps^2 < (1318, 1554)*eps^2 ni delta_1 (>3.0x uniform margin!).")
    print(f"[PASS 7] Exact containment l1 in int(T_R) certified for ALL eps in (0, 10^-3]: "
          f"delta_1 - theta_R < 0 < omega_0/2 < delta_1 and ||l1 - r1|| < 0.013 < 10 < h_R(eps).")


def main():
    edge_tris, int_edges, bnd_set = check_mesh_and_planarity()
    h = check_heights_convexity_and_slope(edge_tris, int_edges, bnd_set)
    check_acuteness_all_eps(h)
    cut_edges = check_algorithm_1_and_dual_tree(edge_tris, bnd_set)
    check_fan_identities_and_all_eps_overlap(h, edge_tris, cut_edges)
    print("ALL 7 EXACT INTEGER CHECKS PASSED: Counterexample certified for ALL eps in (0, 10^-3] (Phi -> 0+).")


if __name__ == "__main__":
    main()
