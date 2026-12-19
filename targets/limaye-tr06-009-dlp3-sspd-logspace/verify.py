#!/usr/bin/env python3
"""
Exact zero-float verification suite for:
  targets/limaye-tr06-009-dlp3-sspd-logspace
  (ECCC TR06-009 / Comput. Complexity 18(3):377-412, 2009, Section 7 Bullet 4)

Verifies every combinatorial, topological, and algorithmic reduction in PROOF.md
using purely exact integer arithmetic (zero floats, zero floating-point division).
"""

import ast
import os
import random
from collections import deque


# ===========================================================================
# Core Exact Combinatorial Planar Embedding (CCW Rotation System) Primitives
# ===========================================================================

def build_faces(vertices, edges, rotation):
    """
    Validate a combinatorial rotation system and compute its face orbits.
    Each edge i = (u, v) has two darts:
      (i, 0): tail=u, head=v  (left face = face of (i, 0))
      (i, 1): tail=v, head=u  (right face of e = face of (i, 1))
    rotation[x] lists all darts with tail=x in counterclockwise (CCW) cyclic order.
    Face-traversal permutation: phi(d) = rho_{head(d)}^{-1}(twin(d)).
    Returns (faces, dart_face, euler_ok) where euler_ok checks |V_c| - |E_c| + |F_c| == 2
    on every connected component c.
    """
    v_set = set(vertices)
    assert len(v_set) == len(vertices), "Duplicate vertices!"
    dart_tail = {}
    dart_head = {}
    for i, (u, v) in enumerate(edges):
        assert u in v_set and v in v_set
        dart_tail[(i, 0)] = u
        dart_head[(i, 0)] = v
        dart_tail[(i, 1)] = v
        dart_head[(i, 1)] = u

    pos_in_rot = {}
    for v in vertices:
        rot = rotation[v]
        assert len(rot) == len(set(rot)), f"Duplicate dart in rotation[{v}]"
        for idx, d in enumerate(rot):
            assert dart_tail[d] == v, f"Dart {d} tail {dart_tail[d]} != {v}"
            pos_in_rot[d] = idx
    assert len(pos_in_rot) == 2 * len(edges), (
        f"Rotation dart count {len(pos_in_rot)} != {2 * len(edges)}"
    )

    def phi(d):
        h = dart_head[d]
        tw = (d[0], 1 - d[1])
        rot = rotation[h]
        return rot[(pos_in_rot[tw] - 1) % len(rot)]

    visited = set()
    faces = []
    dart_face = {}
    for i in range(len(edges)):
        for bit in (0, 1):
            d0 = (i, bit)
            if d0 in visited:
                continue
            cyc = []
            cur = d0
            while cur not in visited:
                visited.add(cur)
                cyc.append(cur)
                cur = phi(cur)
            assert cur == d0
            fid = len(faces)
            faces.append(cyc)
            for d in cyc:
                dart_face[d] = fid

    adj = {v: [] for v in vertices}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = set()
    euler_ok = True
    for v in vertices:
        if v in seen:
            continue
        comp = set()
        q = deque([v])
        seen.add(v)
        while q:
            x = q.popleft()
            comp.add(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        comp_e = [i for i, (u, w) in enumerate(edges) if u in comp]
        if len(comp_e) == 0:
            continue
        comp_f = set()
        for i in comp_e:
            comp_f.add(dart_face[(i, 0)])
            comp_f.add(dart_face[(i, 1)])
        if len(comp) - len(comp_e) + len(comp_f) != 2:
            euler_ok = False
    return faces, dart_face, euler_ok


def is_connected(vertices, edges):
    if not vertices:
        return True
    adj = {v: [] for v in vertices}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {vertices[0]}
    q = deque([vertices[0]])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                q.append(y)
    return len(seen) == len(vertices)


def topo_order(vertices, edges):
    adj = {v: [] for v in vertices}
    indeg = {v: 0 for v in vertices}
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = deque([v for v in vertices if indeg[v] == 0])
    order = []
    while q:
        x = q.popleft()
        order.append(x)
        for y in adj[x]:
            indeg[y] -= 1
            if indeg[y] == 0:
                q.append(y)
    if len(order) != len(vertices):
        return None
    return order


def dag_extrema_paths(vertices, edges, s, t, weights=None):
    """
    Exact DAG DP returning (max_weight, min_weight) over all s->t paths
    (or (None, None) if unreachable). Default weight = 1 per edge.
    """
    order = topo_order(vertices, edges)
    assert order is not None, "Graph is not a DAG!"
    adj = {v: [] for v in vertices}
    for idx, (u, v) in enumerate(edges):
        w = 1 if weights is None else weights[idx]
        adj[u].append((v, w))
    dp_max = {v: None for v in vertices}
    dp_min = {v: None for v in vertices}
    dp_max[s] = 0
    dp_min[s] = 0
    for u in order:
        if dp_max[u] is None:
            continue
        for v, w in adj[u]:
            c_max = dp_max[u] + w
            c_min = dp_min[u] + w
            if dp_max[v] is None or c_max > dp_max[v]:
                dp_max[v] = c_max
            if dp_min[v] is None or c_min < dp_min[v]:
                dp_min[v] = c_min
    return dp_max[t], dp_min[t]


def dag_any_pair_longest(vertices, edges):
    """Exact longest directed path length between ANY pair of vertices in a DAG."""
    if not vertices:
        return 0
    order = topo_order(vertices, edges)
    assert order is not None, "Graph is not a DAG!"
    adj = {v: [] for v in vertices}
    for u, v in edges:
        adj[u].append(v)
    dp = {v: 0 for v in vertices}
    for u in order:
        for v in adj[u]:
            if dp[u] + 1 > dp[v]:
                dp[v] = dp[u] + 1
    return max(dp.values())


def reach_all(vertices, edges):
    adj = {v: [] for v in vertices}
    for u, v in edges:
        adj[u].append(v)
    reach = {}
    for u in vertices:
        seen = {u}
        q = deque([u])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        reach[u] = seen
    return reach


def sources_and_sinks(vertices, edges):
    indeg = {v: 0 for v in vertices}
    outdeg = {v: 0 for v in vertices}
    for u, v in edges:
        outdeg[u] += 1
        indeg[v] += 1
    srcs = [v for v in vertices if indeg[v] == 0]
    snks = [v for v in vertices if outdeg[v] == 0]
    return srcs, snks


def assert_sspd(vertices, edges, s, t):
    assert topo_order(vertices, edges) is not None, "Not a DAG!"
    srcs, snks = sources_and_sinks(vertices, edges)
    assert srcs == [s], f"Unique source expected {[s]}, got {srcs}"
    assert snks == [t], f"Unique sink expected {[t]}, got {snks}"
    assert len(edges) == len(set(edges)), "Parallel edges present!"
    for u, v in edges:
        assert u != v, "Self-loop present!"


def assert_st_planar_sspd(vertices, edges, rotation, s, t):
    assert_sspd(vertices, edges, s, t)
    if len(vertices) == 1:
        return 0
    assert is_connected(vertices, edges), "SSPD not connected!"
    faces, df, euler_ok = build_faces(vertices, edges, rotation)
    assert euler_ok, "st-planar SSPD failed Euler genus-0 check!"
    s_f = {df[d] for d in rotation[s]}
    t_f = {df[d] for d in rotation[t]}
    common = s_f & t_f
    assert len(common) >= 1, "s and t do not share a face!"
    return min(common)


# ===========================================================================
# Construction 1: Meridian Slit Unrolling Along Dual Path Q (f_a -> f_b)
# ===========================================================================

def compute_dual_path_signs(vertices, edges, rotation, f_a, f_b):
    """
    Logspace-faithful computation of spanning tree T* of undirected dual graph
    and crossing signs sigma(e) in {-1, 0, +1} for the unique path Q from f_a to f_b in T*.
    """
    faces, dart_face, euler_ok = build_faces(vertices, edges, rotation)
    assert euler_ok
    num_f = len(faces)
    dual_edges = []
    for i in range(len(edges)):
        fl = dart_face[(i, 0)]
        fr = dart_face[(i, 1)]
        if fl != fr:
            dual_edges.append((i, fl, fr))

    parent = list(range(num_f))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree_edges = []
    for i, fl, fr in dual_edges:
        ra, rb = find(fl), find(fr)
        if ra != rb:
            parent[ra] = rb
            tree_edges.append((i, fl, fr))

    t_adj = {f: [] for f in range(num_f)}
    for i, fl, fr in tree_edges:
        t_adj[fl].append((fr, i))
        t_adj[fr].append((fl, i))

    sigma = {}
    for i, fl, fr in tree_edges:
        seen = {f_a}
        q = deque([f_a])
        while q:
            x = q.popleft()
            for y, ei in t_adj[x]:
                if ei == i:
                    continue
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        if f_b not in seen:
            if fr in seen and fl not in seen:
                sigma[i] = 1
            elif fl in seen and fr not in seen:
                sigma[i] = -1
            else:
                raise AssertionError("Dual tree separation inconsistency")
    return sigma, faces, dart_face


def unroll_strip(vertices, edges, rotation, f_a, f_b, radius=None):
    """
    Slit connected planar DAG G along dual path Q from f_a to f_b and unroll
    sheets j in [-radius, +radius] (default radius = |V|).
    Returns (u_verts, u_edges, u_rot, f_out, orig_to_new_dart).
    """
    n = len(vertices)
    if radius is None:
        radius = n
    sigma, faces, dart_face = compute_dual_path_signs(vertices, edges, rotation, f_a, f_b)
    sheets = list(range(-radius, radius + 1))
    u_verts = [(v, j) for j in sheets for v in vertices]
    u_edges = []
    orig_to_new_dart = {}
    for i, (u, v) in enumerate(edges):
        step = sigma.get(i, 0)
        for j in sheets:
            j2 = j + step
            if -radius <= j2 <= radius:
                nid = len(u_edges)
                u_edges.append(((u, j), (v, j2)))
                orig_to_new_dart[(u, j, (i, 0))] = (nid, 0)
                orig_to_new_dart[(v, j2, (i, 1))] = (nid, 1)

    u_rot = {}
    for j in sheets:
        for v in vertices:
            u_rot[(v, j)] = [
                orig_to_new_dart[(v, j, d)]
                for d in rotation[v]
                if (v, j, d) in orig_to_new_dart
            ]

    u_faces, u_df, u_euler = build_faces(u_verts, u_edges, u_rot)
    assert u_euler, "Unrolled strip G_tilde failed Euler planarity!"
    assert is_connected(u_verts, u_edges), "Unrolled strip G_tilde must be connected (Q subset T* acyclic)!"
    for x in u_verts:
        assert len(u_rot[x]) >= 1, f"Isolated vertex {x} in G_tilde!"

    # Identify the merged outer face F_out from any surviving dart on f_a in sheet 0
    f_out_set = set()
    for d in faces[f_a]:
        eid, bit = d
        tail = edges[eid][0] if bit == 0 else edges[eid][1]
        nd = orig_to_new_dart.get((tail, 0, d))
        if nd is not None:
            f_out_set.add(u_df[nd])
    assert len(f_out_set) == 1, f"Expected 1 outer face, got {f_out_set}"
    f_out = next(iter(f_out_set))
    return u_verts, u_edges, u_rot, f_out, u_df


def meridian_unroll_sspd_to_st_planar(vertices, edges, rotation, s, t):
    """
    Theorem 1(b): Convert ANY planar SSPD (G, s, t) to an st-planar SSPD
    (H, h_s, h_t) with max_path(H) == max_path(G) + delta (delta in {0, 1}).
    """
    assert_sspd(vertices, edges, s, t)
    if len(vertices) == 1:
        return list(vertices), [], {s: []}, s, t, 0, 0

    faces, dart_face, euler_ok = build_faces(vertices, edges, rotation)
    assert euler_ok
    s_faces = {dart_face[d] for d in rotation[s]}
    t_faces = {dart_face[d] for d in rotation[t]}
    common = s_faces & t_faces
    if common:
        return list(vertices), list(edges), {v: list(rotation[v]) for v in vertices}, s, t, min(common), 0

    f_s = min(s_faces)
    f_t = min(t_faces)
    n = len(vertices)
    u_verts, u_edges, u_rot, f_out, u_df = unroll_strip(vertices, edges, rotation, f_s, f_t, radius=n)

    # Verify every non-isolated source and sink of G_tilde touches f_out!
    indeg_u = {x: 0 for x in u_verts}
    outdeg_u = {x: 0 for x in u_verts}
    for a, b in u_edges:
        outdeg_u[a] += 1
        indeg_u[b] += 1
    for x in u_verts:
        if indeg_u[x] == 0 and outdeg_u[x] > 0:
            assert f_out in {u_df[d] for d in u_rot[x]}, f"Source {x} not on f_out!"
        if outdeg_u[x] == 0 and indeg_u[x] > 0:
            assert f_out in {u_df[d] for d in u_rot[x]}, f"Sink {x} not on f_out!"

    # Prune to V* = {w : (s,0) ~> w and exists j, w ~> (t,j)}
    reach_u = reach_all(u_verts, u_edges)
    t_copies = {(t, j) for j in range(-n, n + 1)}
    v_star = [w for w in u_verts if w in reach_u[(s, 0)] and (reach_u[w] & t_copies)]
    v_star_set = set(v_star)

    h0_edges = []
    old_to_h0 = {}
    for eid, (a, b) in enumerate(u_edges):
        if a in v_star_set and b in v_star_set:
            nid = len(h0_edges)
            h0_edges.append((a, b))
            old_to_h0[(eid, 0)] = (nid, 0)
            old_to_h0[(eid, 1)] = (nid, 1)
    h0_rot = {w: [old_to_h0[d] for d in u_rot[w] if d in old_to_h0] for w in v_star}
    h0_faces, h0_df, h0_euler = build_faces(v_star, h0_edges, h0_rot)
    assert h0_euler

    surviving_ts = [w for w in v_star if w[0] == t]
    assert len(surviving_ts) >= 1
    common_f = {h0_df[d] for d in h0_rot[(s, 0)]}
    for tj in surviving_ts:
        common_f &= {h0_df[d] for d in h0_rot[tj]}
    assert len(common_f) >= 1
    f_h0 = min(common_f)

    # Insert super-sink T* inside f_h0 connected from every surviving (t, j)
    t_star = ("T_STAR", 0)
    h_verts = list(v_star) + [t_star]
    h_edges = list(h0_edges)
    h_rot = {w: list(h0_rot[w]) for w in v_star}

    f_cyc = h0_faces[f_h0]
    t_corners = []
    seen_tj = set()
    for d in f_cyc:
        eid, bit = d
        head = h0_edges[eid][1] if bit == 0 else h0_edges[eid][0]
        if head[0] == t and head not in seen_tj:
            seen_tj.add(head)
            t_corners.append((head, (eid, 1 - bit)))
    assert len(seen_tj) == len(surviving_ts)

    new_t_darts = []
    for tj, twin_d in t_corners:
        neid = len(h_edges)
        h_edges.append((tj, t_star))
        rot = h_rot[tj]
        rot.insert(rot.index(twin_d), (neid, 0))
        new_t_darts.append((neid, 1))

    # Rays from T* to vertices along CCW facial boundary f_h0 go CCW in reverse order of
    # CW-bounded outer face; verify exact Euler planarity!
    h_rot[t_star] = list(reversed(new_t_darts))
    h_faces, h_df, h_euler = build_faces(h_verts, h_edges, h_rot)
    if not h_euler:
        h_rot[t_star] = list(new_t_darts)
        h_faces, h_df, h_euler = build_faces(h_verts, h_edges, h_rot)
    assert h_euler, "Final st-planar SSPD H failed Euler planarity!"

    f_inf = assert_st_planar_sspd(h_verts, h_edges, h_rot, (s, 0), t_star)
    return h_verts, h_edges, h_rot, (s, 0), t_star, f_inf, 1


# ===========================================================================
# Construction 2: st-Planar SSPD -> H^+ = H + (s -> x_virt -> t) -> H* -> LIS
# ===========================================================================

def st_planar_sspd_to_dual_and_lis(vertices, edges, rotation, s, t, outer_face_id):
    """
    Theorem 2(a): Build simple augmented planar graph H^+ = H + {s->x_virt->t},
    extract dual SSPD H*, verify contiguous in/out intervals & exact 4-way trichotomy,
    and produce 2-realizer (r1, r2) and permutation sigma with LIS(sigma) == 1 + max_path(H).
    """
    assert_st_planar_sspd(vertices, edges, rotation, s, t)
    if len(vertices) == 1:
        return [1], None, None

    faces, dart_face, euler_ok = build_faces(vertices, edges, rotation)
    assert euler_ok

    # Locate unique corners of outer_face_id at s and t
    f_cyc = faces[outer_face_id]
    s_twin = None
    t_twin = None
    for d in f_cyc:
        eid, bit = d
        head = edges[eid][1] if bit == 0 else edges[eid][0]
        if head == s and s_twin is None:
            s_twin = (eid, 1 - bit)
        if head == t and t_twin is None:
            t_twin = (eid, 1 - bit)
    assert s_twin is not None and t_twin is not None

    # Insert simple subdivided virtual path s -> x_virt -> t inside outer_face_id
    # (guarantees H^+ is ALWAYS a simple planar graph even if (s, t) in E(H)!)
    x_virt = ("X_VIRT", id(vertices))
    e_a = len(edges)
    e_b = len(edges) + 1
    aug_verts = list(vertices) + [x_virt]
    aug_edges = list(edges) + [(s, x_virt), (x_virt, t)]
    assert len(aug_edges) == len(set(aug_edges)), "H^+ must be simple!"
    aug_rot = {v: list(rotation[v]) for v in vertices}
    aug_rot[s].insert(aug_rot[s].index(s_twin), (e_a, 0))
    aug_rot[t].insert(aug_rot[t].index(t_twin), (e_b, 1))
    aug_rot[x_virt] = [(e_a, 1), (e_b, 0)]

    aug_faces, aug_df, aug_euler = build_faces(aug_verts, aug_edges, aug_rot)
    assert aug_euler, "Simple augmented graph H^+ failed Euler planarity!"

    # Verify e_a and e_b separate the EXACT SAME two distinct faces {s*, t*}
    assert aug_df[(e_a, 0)] == aug_df[(e_b, 0)]
    assert aug_df[(e_a, 1)] == aug_df[(e_b, 1)]
    assert aug_df[(e_a, 0)] != aug_df[(e_a, 1)]

    # Build dual DAG H* on faces of H^+ (excluding virtual edges e_a, e_b)
    num_f = len(aug_faces)
    dual_verts = list(range(num_f))
    dual_edges_multi = []
    dual_edges_set = set()
    for i in range(len(edges)):
        fl = aug_df[(i, 0)]
        fr = aug_df[(i, 1)]
        assert fl != fr, f"Bridge {i} in biconnected H^+!"
        dual_edges_multi.append((fl, fr))
        dual_edges_set.add((fl, fr))
    dual_edges = sorted(dual_edges_set)

    d_srcs, d_snks = sources_and_sinks(dual_verts, dual_edges)
    assert len(d_srcs) == 1 and len(d_snks) == 1
    s_star, t_star = d_srcs[0], d_snks[0]
    assert {s_star, t_star} == {aug_df[(e_a, 0)], aug_df[(e_a, 1)]}
    assert topo_order(dual_verts, dual_edges) is not None, "Dual H* not acyclic!"

    # Extract left(v), right(v) for each internal vertex v in V(H) \ {s, t}
    left_v = {s: s_star, t: s_star}
    right_v = {s: t_star, t: t_star}
    for v in vertices:
        if v == s or v == t:
            continue
        rot = aug_rot[v]
        m = len(rot)
        out_to_in = []
        in_to_out = []
        for k in range(m):
            b1 = rot[k][1]
            b2 = rot[(k + 1) % m][1]
            if b1 == 0 and b2 == 1:
                out_to_in.append(aug_df[rot[k]])
            elif b1 == 1 and b2 == 0:
                in_to_out.append(aug_df[rot[k]])
        assert len(out_to_in) == 1 and len(in_to_out) == 1, (
            f"Non-contiguous in/out intervals around {v}!"
        )
        left_v[v] = out_to_in[0]
        right_v[v] = in_to_out[0]

    reach_h = reach_all(vertices, edges)
    reach_d = reach_all(dual_verts, dual_edges)

    def prec_h(u, v):
        return u != v and v in reach_h[u]

    def prec_left(u, v):
        if u in (s, t) or v in (s, t):
            return False
        return left_v[v] in reach_d[right_v[u]]

    for u in vertices:
        for v in vertices:
            if u == v:
                continue
            tot = int(prec_h(u, v)) + int(prec_h(v, u)) + int(prec_left(u, v)) + int(prec_left(v, u))
            assert tot == 1, f"4-way trichotomy failed on ({u}, {v})!"

    r1 = {v: 1 + sum(1 for u in vertices if u != v and (prec_h(u, v) or prec_left(u, v))) for v in vertices}
    r2 = {v: 1 + sum(1 for u in vertices if u != v and (prec_h(u, v) or prec_left(v, u))) for v in vertices}
    n = len(vertices)
    assert set(r1.values()) == set(range(1, n + 1))
    assert set(r2.values()) == set(range(1, n + 1))
    for u in vertices:
        for v in vertices:
            if u != v:
                assert (r1[u] < r1[v] and r2[u] < r2[v]) == prec_h(u, v)

    sigma = [0] * n
    for v in vertices:
        sigma[r1[v] - 1] = r2[v]

    dual_info = (dual_verts, dual_edges, dual_edges_multi, s_star, t_star, aug_df)
    return sigma, (r1, r2), dual_info


# ===========================================================================
# Construction 3: Parallel Outer-Face Gluing of st-Planar SSPDs (<=_dtt^L)
# ===========================================================================

def parallel_glue_st_planar_sspds(instances):
    """
    Given list of (verts, edges, rot, s, t, outer_face_id, k_i) with k_i >= 1,
    construct a SINGLE simple st-planar SSPD (H, S, T, K_new) whose longest S->T path
    is >= K_new iff exists i with max_path(H_i) >= k_i.
    Prepends a path of length (K - k_i + 1) >= 1 before each s_i so H_OR is ALWAYS simple!
    """
    assert len(instances) >= 1
    K = max(inst[6] for inst in instances)
    S = ("SUPER_S", 0)
    T = ("SUPER_T", 0)
    all_verts = [S, T]
    all_edges = []
    all_rot = {S: [], T: []}

    for idx, (verts, edges, rot, s, t, f_inf, k_i) in enumerate(instances):
        delta = K - k_i + 1
        assert delta >= 1
        # Relabel vertices of H_i as (idx, v), EXCEPT t_i is identified with T!
        def map_v(v):
            return T if v == t else (idx, v)

        # Build chain S -> p_1 -> ... -> p_{delta-1} -> (idx, s)
        chain_nodes = [S] + [(idx, "PAD", step) for step in range(1, delta)] + [map_v(s)]
        for v in verts:
            if v != t:
                all_verts.append((idx, v))
        for step in range(1, delta):
            all_verts.append((idx, "PAD", step))

        # Copy edges of H_i
        old_to_new_d = {}
        for eid, (u, v) in enumerate(edges):
            neid = len(all_edges)
            all_edges.append((map_v(u), map_v(v)))
            old_to_new_d[(eid, 0)] = (neid, 0)
            old_to_new_d[(eid, 1)] = (neid, 1)

        # Find outer-face corners at s and t in H_i (if |V(H_i)| > 1)
        if len(verts) == 1:
            # Degenerate 1-vertex SSPD (s == t): single chain S -> ... -> T of length delta
            s_dart_in_chain = None
            chain_darts = []
            for step in range(delta):
                neid = len(all_edges)
                all_edges.append((chain_nodes[step], chain_nodes[step + 1]))
                chain_darts.append(neid)
            all_rot[S].append((chain_darts[0], 0))
            for step in range(1, delta):
                all_rot[chain_nodes[step]] = [(chain_darts[step - 1], 1), (chain_darts[step], 0)]
            # At T: insert in reverse order to keep strips planar side-by-side!
            all_rot[T].insert(0, (chain_darts[-1], 1))
            continue

        faces, df, euler_ok = build_faces(verts, edges, rot)
        assert euler_ok
        f_cyc = faces[f_inf]
        s_twin = None
        t_twin = None
        for d in f_cyc:
            eid, bit = d
            head = edges[eid][1] if bit == 0 else edges[eid][0]
            if head == s and s_twin is None:
                s_twin = (eid, 1 - bit)
            if head == t and t_twin is None:
                t_twin = (eid, 1 - bit)
        assert s_twin is not None and t_twin is not None

        # Copy rotations of internal vertices of H_i
        for v in verts:
            if v != t:
                all_rot[(idx, v)] = [old_to_new_d[d] for d in rot[v]]

        # Add chain edges S -> p_1 -> ... -> (idx, s)
        chain_eids = []
        for step in range(delta):
            neid = len(all_edges)
            all_edges.append((chain_nodes[step], chain_nodes[step + 1]))
            chain_eids.append(neid)

        all_rot[S].append((chain_eids[0], 0))
        for step in range(1, delta):
            all_rot[chain_nodes[step]] = [(chain_eids[step - 1], 1), (chain_eids[step], 0)]

        # Attach last chain dart (chain_eids[-1], 1) into outer-face corner at (idx, s)
        s_rot = all_rot[(idx, s)]
        s_rot.insert(s_rot.index(old_to_new_d[s_twin]), (chain_eids[-1], 1))

        # Splice H_i's rotation around t (starting right after t_twin going CCW so outer-face corner
        # sits cleanly between adjacent strips!) into T's rotation in REVERSE strip order!
        t_orig_rot = rot[t]
        pos_t = t_orig_rot.index(t_twin)
        ordered_t_darts = [old_to_new_d[t_orig_rot[(pos_t + k) % len(t_orig_rot)]] for k in range(len(t_orig_rot))]
        # Prepend block to all_rot[T] so strips 0, 1, ..., r-1 radiate CCW around S and CW around T
        all_rot[T] = ordered_t_darts + all_rot[T]

    f_inf_or = assert_st_planar_sspd(all_verts, all_edges, all_rot, S, T)
    return all_verts, all_edges, all_rot, S, T, f_inf_or, K + 1


# ===========================================================================
# Construction 4: Weighted / Shortest Path SSPD <-> Unweighted DLP_3
# ===========================================================================

def subdivide_weighted_sspd(vertices, edges, s, t, weights):
    """
    Theorem 3(a): Using tau(v) = #{u : u ~> v}, subdivide each edge (u, v) into
    L(u, v) = (W + 1) * (tau(v) - tau(u)) + w(u, v) >= 1 unweighted edges.
    Every s->t path P gets exact length (W + 1) * (tau(t) - tau(s)) + w(P).
    """
    reach = reach_all(vertices, edges)
    tau = {v: sum(1 for u in vertices if v in reach[u]) for v in vertices}
    W = max(abs(w) for w in weights) if weights else 0
    new_verts = list(vertices)
    new_edges = []
    for idx, (u, v) in enumerate(edges):
        diff = tau[v] - tau[u]
        assert diff >= 1
        L = (W + 1) * diff + weights[idx]
        assert L >= 1
        cur = u
        for step in range(1, L):
            mid = ("SUB", idx, step)
            new_verts.append(mid)
            new_edges.append((cur, mid))
            cur = mid
        new_edges.append((cur, v))
    shift = (W + 1) * (tau[t] - tau[s])
    return new_verts, new_edges, shift


# ===========================================================================
# Construction 5: LIS, LCS, EditDist_poly, 2D-Chain, Order Ideal, LGGR
# ===========================================================================

def lis_length(seq):
    n = len(seq)
    if n == 0:
        return 0
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if seq[j] < seq[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
    return max(dp)


def lcs_dp(A, B):
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            if A[i] == B[j]:
                dp[i + 1][j + 1] = dp[i][j] + 1
            else:
                dp[i + 1][j + 1] = dp[i][j + 1] if dp[i][j + 1] >= dp[i + 1][j] else dp[i + 1][j]
    return dp[m][n]


def lcs_to_lis_hunt_szymanski(A, B):
    """Hunt-Szymanski (1977) AC^0 reduction LCS -> LIS (with strict distinct elements)."""
    # List matching pairs (i, j) with A[i] == B[j] sorted by (i asc, j desc),
    # then rank by (j asc, i desc) so it is a true permutation with no ties!
    pairs = [(i, j) for i in range(len(A)) for j in range(len(B)) if A[i] == B[j]]
    if not pairs:
        return []
    M = len(A) + len(B) + 5
    by_j = sorted(pairs, key=lambda p: M * p[1] - p[0])
    j_rank = {p: idx + 1 for idx, p in enumerate(by_j)}
    by_i = sorted(pairs, key=lambda p: M * p[0] - p[1])
    return [j_rank[p] for p in by_i]


def build_grid_with_diagonals_st_planar(m, n, diag_lengths, east_lengths, south_lengths):
    """
    Build an exact st-planar SSPD (with exact geometric CCW rotation!) on the
    (m+1) x (n+1) grid where each East/South/Diagonal edge is subdivided to the
    specified positive integer length (or omitted if length is None).
    """
    # Place base vertices (i, j) for 0 <= i <= m, 0 <= j <= n with geometric coords (x=j, y=-i).
    # Compass CCW order for outgoing/incoming grid edges:
    #   East (1,0): 0, North (0,1): 1, West (-1,0): 2, NW (-1,1): 3, South (0,-1): 4, SE (1,-1): 5
    # Wait: verify exact CCW angles around origin (dx, dy)!
    #   (1, 0)  ->   0 deg -> rank 0
    #   (0, 1)  ->  90 deg -> rank 1
    #   (-1, 1) -> 135 deg -> rank 2
    #   (-1, 0) -> 180 deg -> rank 3
    #   (0, -1) -> 270 deg -> rank 4
    #   (1, -1) -> 315 deg -> rank 5
    dir_rank = {
        (1, 0): 0,
        (0, 1): 1,
        (-1, 1): 2,
        (-1, 0): 3,
        (0, -1): 4,
        (1, -1): 5,
    }
    verts = [(i, j) for i in range(m + 1) for j in range(n + 1)]
    edges = []
    rot_tmp = {v: [] for v in verts}

    def add_subdivided(u, v, length, tag):
        dx = v[1] - u[1]
        dy = -(v[0] - u[0])
        if length == 1:
            eid = len(edges)
            edges.append((u, v))
            rot_tmp[u].append((dir_rank[(dx, dy)], (eid, 0)))
            rot_tmp[v].append((dir_rank[(-dx, -dy)], (eid, 1)))
        else:
            cur = u
            for step in range(1, length):
                mid = ("M", tag, u, v, step)
                verts.append(mid)
                rot_tmp[mid] = []
                eid = len(edges)
                edges.append((cur, mid))
                if step == 1:
                    rot_tmp[u].append((dir_rank[(dx, dy)], (eid, 0)))
                else:
                    rot_tmp[cur].append((1, (eid, 0)))
                rot_tmp[mid].append((0, (eid, 1)))
                cur = mid
            eid = len(edges)
            edges.append((cur, v))
            rot_tmp[cur].append((1, (eid, 0)))
            rot_tmp[v].append((dir_rank[(-dx, -dy)], (eid, 1)))

    for i in range(m + 1):
        for j in range(n):
            L = east_lengths(i, j)
            if L is not None:
                add_subdivided((i, j), (i, j + 1), L, "E")
    for i in range(m):
        for j in range(n + 1):
            L = south_lengths(i, j)
            if L is not None:
                add_subdivided((i, j), (i + 1, j), L, "S")
    for i in range(m):
        for j in range(n):
            L = diag_lengths(i, j)
            if L is not None:
                add_subdivided((i, j), (i + 1, j + 1), L, "D")

    rotation = {v: [d for _, d in sorted(rot_tmp[v])] for v in verts}
    f_inf = assert_st_planar_sspd(verts, edges, rotation, (0, 0), (m, n))
    return verts, edges, rotation, (0, 0), (m, n), f_inf


def edit_dist_dp(A, B, c_ins, c_del, c_sub):
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        dp[i][0] = dp[i - 1][0] + c_del(A[i - 1])
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j - 1] + c_ins(B[j - 1])
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = min(
                dp[i - 1][j] + c_del(A[i - 1]),
                dp[i][j - 1] + c_ins(B[j - 1]),
                dp[i - 1][j - 1] + c_sub(A[i - 1], B[j - 1]),
            )
    return dp[m][n]


def exact_max_order_ideal(vertices, edges, alpha):
    """Exact recursive enumeration of ALL downward-closed order ideals (fast & 100% exhaustive)."""
    order = topo_order(vertices, edges)
    assert order is not None
    # Build direct parents (in-neighbors) for each vertex
    parents = {v: [] for v in vertices}
    for u, v in edges:
        parents[v].append(u)
    idx_of = {v: i for i, v in enumerate(order)}
    n = len(order)
    best = [0]  # empty ideal
    chosen = [False] * n

    def dfs(pos, cur_sum):
        if pos == n:
            if cur_sum > best[0]:
                best[0] = cur_sum
            return
        # Branch 1: exclude order[pos]
        dfs(pos + 1, cur_sum)
        # Branch 2: include order[pos] iff all its parents are already chosen
        v = order[pos]
        for p in parents[v]:
            if not chosen[idx_of[p]]:
                return
        chosen[pos] = True
        dfs(pos + 1, cur_sum + alpha[v])
        chosen[pos] = False

    dfs(0, 0)
    return best[0]


def lggr_reachable(n, east_edges, south_edges):
    reach = [[False] * (n + 1) for _ in range(n + 1)]
    reach[1][1] = True
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            if not reach[u][v]:
                continue
            if (u, v) in east_edges:
                reach[u][v + 1] = True
            if (u, v) in south_edges:
                reach[u + 1][v] = True
    return reach[n][n]


def lggr_to_lis(n, east_edges, south_edges):
    """Theorem 4(a): Exact 15-line AC^0 reduction LGGR -> LIS."""
    pts = []
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            pts.append((4 * u + 2 * v, 2 * u + 4 * v))
    for u, v in east_edges:
        pts.append((4 * u + 2 * v + 1, 2 * u + 4 * v + 2))
    for u, v in south_edges:
        pts.append((4 * u + 2 * v + 2, 2 * u + 4 * v + 1))
    M = 12 * n + 10
    by_j = sorted(pts, key=lambda p: M * p[1] - p[0])
    j_rank = {p: idx + 1 for idx, p in enumerate(by_j)}
    by_i = sorted(pts, key=lambda p: M * p[0] - p[1])
    return [j_rank[p] for p in by_i]


def lggr_to_lis_fo_box(n, east_edges, south_edges):
    """
    Theorem 4(a'): DLOGTIME-uniform FO[BIT]-projection reduction LGGR -> distinct-integer LIS
    indexed over the fixed coordinate box (I, J_tilde) in [6..6n+2] x [0..6n-4] (no sorting!).
    LIS == 4*n - 1 iff (1,1) ~> (n,n).
    """
    R = 6 * n + 2
    side = R - 5
    L_box = side * side
    M = 12 * n + 10
    seq = [L_box + 1, L_box + 2]
    for I in range(6, R + 1):
        for j_tilde in range(side):
            J = R - j_tilde
            idx = (I - 6) * side + j_tilde
            pI = I % 2
            pJ = J % 2
            present = False
            if pI == 0 and pJ == 0:
                num_u = 2 * I - J
                num_v = 2 * J - I
                if num_u % 6 == 0 and num_v % 6 == 0:
                    u = num_u // 6
                    v = num_v // 6
                    if 1 <= u <= n and 1 <= v <= n:
                        present = True
            elif pI == 1 and pJ == 0:
                # (c_I, c_J) = (1, 2) -> 2c_I - c_J = 0, 2c_J - c_I = 3
                num_u = 2 * I - J
                num_v = 2 * J - I - 3
                if num_u % 6 == 0 and num_v % 6 == 0:
                    u = num_u // 6
                    v = num_v // 6
                    if 1 <= u <= n and 1 <= v <= n - 1 and (u, v) in east_edges:
                        present = True
            elif pI == 0 and pJ == 1:
                # (c_I, c_J) = (2, 1) -> 2c_I - c_J = 3, 2c_J - c_I = 0
                num_u = 2 * I - J - 3
                num_v = 2 * J - I
                if num_u % 6 == 0 and num_v % 6 == 0:
                    u = num_u // 6
                    v = num_v // 6
                    if 1 <= u <= n - 1 and 1 <= v <= n and (u, v) in south_edges:
                        present = True
            if present:
                seq.append(L_box + 3 + (M * J - I))
            else:
                seq.append(L_box - idx)
    assert len(seq) == L_box + 2
    assert len(seq) == len(set(seq)), "FO-box LIS sequence has duplicate values!"
    return seq


def build_fixed_vertex_bypass_lens_grid(m, n, W, diag_len, east_len, south_len):
    """
    Lemma 3.4(3): Genuine fixed-vertex AC^0 reduction EditDist_poly -> st-planar DLP_3
    using a fixed pool of (2*W + 3) internal vertices per grid edge inside a planar lens:
    chain u -> v_1 -> ... -> v_{L-1} -> v of length L >= 2, plus parallel 2-edge bypasses
    u -> v_r -> v for all remaining r in [L..2*W+3]. Zero isolated vertices!
    """
    pool_sz = 2 * W + 3
    # Base vertices (i, j) for 0 <= i <= m, 0 <= j <= n (coords x=j, y=-i).
    # Around each base vertex, allocate disjoint CCW angular bands per compass direction:
    #   East (out): 0, North (in): 1, NW (in): 2, West (in): 3, South (out): 4, SE (out): 5
    # Multiply band by (pool_sz + 2) so all parallel lens arcs sit cleanly inside their edge's angular wedge!
    stride = pool_sz + 2
    verts = [(i, j) for i in range(m + 1) for j in range(n + 1)]
    edges = []
    rot_tmp = {v: [] for v in verts}

    def add_bypass_lens(u, v, L, band_u, band_v, tag):
        assert 2 <= L <= pool_sz + 1
        nodes = [(tag, u, v, r) for r in range(1, pool_sz + 1)]
        for nd in nodes:
            verts.append(nd)
            rot_tmp[nd] = []
        # Chain u -> nodes[0] -> ... -> nodes[L-2] -> v (topmost arc in lens: slot 0 at u, slot pool_sz at v)
        # Parallel bypasses u -> nodes[r] -> v for r in [L-1 .. pool_sz-1] stacked cleanly below chain!
        # At u: CCW slots go band_u * stride + slot (increasing CCW = slot 0, 1, ..., pool_sz-1)
        # At v: corresponding CCW slots go in REVERSE order band_v * stride + (pool_sz - slot) so zero crossings!
        # Chain edge u -> nodes[0]
        e0 = len(edges); edges.append((u, nodes[0]))
        rot_tmp[u].append((band_u * stride + 0, (e0, 0)))
        rot_tmp[nodes[0]].append((0, (e0, 1)))
        for idx in range(L - 2):
            ek = len(edges); edges.append((nodes[idx], nodes[idx + 1]))
            rot_tmp[nodes[idx]].append((1, (ek, 0)))
            rot_tmp[nodes[idx + 1]].append((0, (ek, 1)))
        el = len(edges); edges.append((nodes[L - 2], v))
        rot_tmp[nodes[L - 2]].append((1, (el, 0)))
        rot_tmp[v].append((band_v * stride + pool_sz, (el, 1)))

        # Bypasses for r_idx = L-1 .. pool_sz-1
        for r_idx in range(L - 1, pool_sz):
            slot = r_idx - (L - 2)  # 1, 2, ...
            ea = len(edges); edges.append((u, nodes[r_idx]))
            eb = len(edges); edges.append((nodes[r_idx], v))
            rot_tmp[u].append((band_u * stride + slot, (ea, 0)))
            rot_tmp[nodes[r_idx]] = [(0, (ea, 1)), (1, (eb, 0))]
            rot_tmp[v].append((band_v * stride + (pool_sz - slot), (eb, 1)))

    for i in range(m + 1):
        for j in range(n):
            add_bypass_lens((i, j), (i, j + 1), east_len(i, j), 0, 3, "E")
    for i in range(m):
        for j in range(n + 1):
            add_bypass_lens((i, j), (i + 1, j), south_len(i, j), 4, 1, "S")
    for i in range(m):
        for j in range(n):
            add_bypass_lens((i, j), (i + 1, j + 1), diag_len(i, j), 5, 2, "D")

    expected_v = (m + 1) * (n + 1) + pool_sz * ((m + 1) * n + m * (n + 1) + m * n)
    assert len(verts) == expected_v
    rotation = {v: [d for _, d in sorted(rot_tmp[v])] for v in verts}
    f_inf = assert_st_planar_sspd(verts, edges, rotation, (0, 0), (m, n))
    return verts, edges, rotation, (0, 0), (m, n), f_inf


def build_lcs_fo_lens_grid(A, B):
    """
    Lemma 3.4(3): Exact FO / AC^0 reduction LCS -> fixed-vertex st-planar DLP_3:
    East=1, South=1, and 2-node lens {a, b} per diagonal (i,j)->(i+1,j+1):
      A[i] == B[j] -> u -> a -> b -> v (length 3)
      A[i] != B[j] -> u -> a -> v and u -> b -> v (two parallel length-2 paths)
    Fixed vertex count = (m+1)*(n+1) + 2*m*n, max path == m + n + LCS(A, B).
    """
    m, n = len(A), len(B)
    # CCW angular slots around each (i, j) [x=j, y=-i]:
    #   East: 0, North: 1, NW-upper: 2, NW-lower: 3, West: 4, South: 5, SE-lower: 6, SE-upper: 7
    verts = [(i, j) for i in range(m + 1) for j in range(n + 1)]
    edges = []
    rot_tmp = {v: [] for v in verts}
    for i in range(m + 1):
        for j in range(n):
            e = len(edges); edges.append(((i, j), (i, j + 1)))
            rot_tmp[(i, j)].append((0, (e, 0)))
            rot_tmp[(i, j + 1)].append((4, (e, 1)))
    for i in range(m):
        for j in range(n + 1):
            e = len(edges); edges.append(((i, j), (i + 1, j)))
            rot_tmp[(i, j)].append((5, (e, 0)))
            rot_tmp[(i + 1, j)].append((1, (e, 1)))
    for i in range(m):
        for j in range(n):
            u, v = (i, j), (i + 1, j + 1)
            a = ("LA", i, j)
            b = ("LB", i, j)
            verts.extend([a, b])
            if A[i] == B[j]:
                e1 = len(edges); edges.append((u, a))
                e2 = len(edges); edges.append((a, b))
                e3 = len(edges); edges.append((b, v))
                rot_tmp[u].append((7, (e1, 0)))
                rot_tmp[a] = [(0, (e1, 1)), (1, (e2, 0))]
                rot_tmp[b] = [(0, (e2, 1)), (1, (e3, 0))]
                rot_tmp[v].append((3, (e3, 1)))
            else:
                e1 = len(edges); edges.append((u, a))
                e2 = len(edges); edges.append((a, v))
                e3 = len(edges); edges.append((u, b))
                e4 = len(edges); edges.append((b, v))
                rot_tmp[u].append((7, (e1, 0)))
                rot_tmp[u].append((6, (e3, 0)))
                rot_tmp[a] = [(0, (e1, 1)), (1, (e2, 0))]
                rot_tmp[b] = [(0, (e3, 1)), (1, (e4, 0))]
                rot_tmp[v].append((2, (e2, 1)))
                rot_tmp[v].append((3, (e4, 1)))
    assert len(verts) == (m + 1) * (n + 1) + 2 * m * n
    rotation = {v: [d for _, d in sorted(rot_tmp[v])] for v in verts}
    f_inf = assert_st_planar_sspd(verts, edges, rotation, (0, 0), (m, n))
    return verts, edges, rotation, (0, 0), (m, n), f_inf


def lggr_to_lis_fo_projection(n, east_edges, south_edges):
    """
    Theorem 4(a'): Pure FO-projection (AC^0) reduction LGGR -> distinct-integer LIS!
    Fixed output length = 2 + n^2 + 2*n*(n-1), independent of edge presence.
    LIS == 4*n - 1 iff (1,1) ~> (n,n).
    """
    M = 12 * n + 10
    cand = []
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            p = (4 * u + 2 * v, 2 * u + 4 * v)
            cand.append((M * p[0] - p[1], M * p[1] - p[0], True))
    for u in range(1, n + 1):
        for v in range(1, n):
            p = (4 * u + 2 * v + 1, 2 * u + 4 * v + 2)
            cand.append((M * p[0] - p[1], M * p[1] - p[0], (u, v) in east_edges))
    for u in range(1, n):
        for v in range(1, n + 1):
            p = (4 * u + 2 * v + 2, 2 * u + 4 * v + 1)
            cand.append((M * p[0] - p[1], M * p[1] - p[0], (u, v) in south_edges))
    cand.sort(key=lambda item: item[0])
    L = len(cand)
    # Fixed anchors A1, A2 at positions 0, 1 with values L+1, L+2
    # Absent edges at index idx get strictly decreasing values L - idx in [1..L]
    # Present edges / vertices get strictly larger distinct values L + 3 + j_key
    seq = [L + 1, L + 2]
    for idx, (_, j_key, present) in enumerate(cand):
        if present:
            seq.append(L + 3 + j_key)
        else:
            seq.append(L - idx)
    assert len(seq) == len(set(seq)), "FO-projection LIS sequence has duplicate values!"
    return seq


def lggr_to_st_planar_dlp3_fo_lens(n, east_edges, south_edges):
    """
    Theorem 4(b'): Pure FO-projection (AC^0) reduction LGGR -> st-planar DLP_3
    using the fixed-vertex 2-node lens gadget {a_e, b_e}:
      e in E(G): u -> a_e -> b_e -> v  (length 3)
      e not in E(G): u -> a_e -> v and u -> b_e -> v  (two parallel length-2 paths)
    Fixed vertex count = n^2 + 4*n*(n-1), zero isolated vertices, simple st-planar SSPD!
    Max path length <= 6*(n-1), with equality iff (1,1) ~> (n,n).
    """
    verts = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1)]
    edges = []
    # Exact geometric CCW around (u, v) [x=v, y=-u]:
    # East outgoing (a_e slightly north of b_e): angle ~+eps (rank 1), ~-eps (rank 7 -> wrap: use 0..11!)
    # Ranks around (u, v) in CCW order:
    #   East-lower (b_e): 0, East-upper (a_e): 1,
    #   North-right (b_e): 2, North-left (a_e): 3,
    #   West-upper (a_e): 4, West-lower (b_e): 5,
    #   South-left (a_e): 6, South-right (b_e): 7
    rot_tmp = {v: [] for v in verts}

    def add_lens(u, v, is_present, is_east, tag):
        a = ("A", tag, u, v)
        b = ("B", tag, u, v)
        verts.append(a)
        verts.append(b)
        rot_tmp[a] = []
        rot_tmp[b] = []
        if is_east:
            r_ua, r_ub = 1, 0
            r_va, r_vb = 4, 5
        else:
            r_ua, r_ub = 6, 7
            r_va, r_vb = 3, 2
        if is_present:
            # u -> a -> b -> v (draw a on upper/left side, b on lower/right side, edge a->b inside lens)
            e1 = len(edges); edges.append((u, a))
            e2 = len(edges); edges.append((a, b))
            e3 = len(edges); edges.append((b, v))
            rot_tmp[u].append((r_ua, (e1, 0)))
            rot_tmp[a] = [(0, (e1, 1)), (1, (e2, 0))]
            rot_tmp[b] = [(0, (e2, 1)), (1, (e3, 0))]
            rot_tmp[v].append((r_vb, (e3, 1)))
        else:
            # u -> a -> v (upper/left) and u -> b -> v (lower/right)
            e1 = len(edges); edges.append((u, a))
            e2 = len(edges); edges.append((a, v))
            e3 = len(edges); edges.append((u, b))
            e4 = len(edges); edges.append((b, v))
            rot_tmp[u].append((r_ua, (e1, 0)))
            rot_tmp[u].append((r_ub, (e3, 0)))
            rot_tmp[a] = [(0, (e1, 1)), (1, (e2, 0))]
            rot_tmp[b] = [(0, (e3, 1)), (1, (e4, 0))]
            rot_tmp[v].append((r_va, (e2, 1)))
            rot_tmp[v].append((r_vb, (e4, 1)))

    for u in range(1, n + 1):
        for v in range(1, n):
            add_lens((u, v), (u, v + 1), (u, v) in east_edges, True, "E")
    for u in range(1, n):
        for v in range(1, n + 1):
            add_lens((u, v), (u + 1, v), (u, v) in south_edges, False, "S")

    rotation = {v: [d for _, d in sorted(rot_tmp[v])] for v in verts}
    f_inf = assert_st_planar_sspd(verts, edges, rotation, (1, 1), (n, n))
    assert len(verts) == n * n + 4 * n * (n - 1)
    return verts, edges, rotation, (1, 1), (n, n), f_inf


def lggr_to_st_planar_dlp3(n, east_edges, south_edges):
    """Theorem 4(b): Telescoping Potential reduction LGGR -> st-planar DLP_3."""
    return build_grid_with_diagonals_st_planar(
        n - 1,
        n - 1,
        diag_lengths=lambda i, j: None,
        east_lengths=lambda i, j: 2 if (i + 1, j + 1) in east_edges else 1,
        south_lengths=lambda i, j: 2 if (i + 1, j + 1) in south_edges else 1,
    )


# ===========================================================================
# Synthetic Graph Generators (Exact Geometric CCW Planar Embeddings)
# ===========================================================================

DIR8_CCW = {
    (1, 0): 0,
    (1, 1): 1,
    (0, 1): 2,
    (-1, 1): 3,
    (-1, 0): 4,
    (-1, -1): 5,
    (0, -1): 6,
    (1, -1): 7,
}


def grid_rotation_from_edges(verts, edges):
    rot = {v: [] for v in verts}
    for i, (u, v) in enumerate(edges):
        dx = v[1] - u[1]
        dy = -(v[0] - u[0])
        rot[u].append((DIR8_CCW[(dx, dy)], (i, 0)))
        rot[v].append((DIR8_CCW[(-dx, -dy)], (i, 1)))
    return {v: [d for _, d in sorted(rot[v])] for v in verts}


def make_grid_undirected(rows, cols, rng):
    raw = []
    for r in range(rows):
        for c in range(cols):
            if c + 1 < cols:
                raw.append(((r, c), (r, c + 1)))
            if r + 1 < rows:
                raw.append(((r, c), (r + 1, c)))
            if r + 1 < rows and c + 1 < cols:
                ch = rng.randrange(3)
                if ch == 1:
                    raw.append(((r, c), (r + 1, c + 1)))
                elif ch == 2:
                    raw.append(((r + 1, c), (r, c + 1)))
    return [(r, c) for r in range(rows) for c in range(cols)], raw


def make_non_st_planar_sspd(rows, cols, s_rc, t_rc, rng):
    verts, raw = make_grid_undirected(rows, cols, rng)
    sr, sc = s_rc
    tr, tc = t_rc
    pot = {}
    for r, c in verts:
        if (r, c) == s_rc:
            pot[(r, c)] = -10**6
        elif (r, c) == t_rc:
            pot[(r, c)] = 10**6
        else:
            ring = max(abs(r - sr), abs(c - sc))
            dist_t = abs(r - tr) + abs(c - tc)
            pot[(r, c)] = 1000 * ring - 50 * dist_t + rng.randrange(40)
    dir_edges = [(u, v) if (pot[u], u) < (pot[v], v) else (v, u) for u, v in raw]
    reach = reach_all(verts, dir_edges)
    v_star = [v for v in verts if v in reach[s_rc] and t_rc in reach[v]]
    v_set = set(v_star)
    edges = [(u, v) for u, v in dir_edges if u in v_set and v in v_set]
    return v_star, edges, grid_rotation_from_edges(v_star, edges)


def make_single_source_planar_dag(rows, cols, s_rc, rng):
    verts, raw = make_grid_undirected(rows, cols, rng)
    sr, sc = s_rc
    pot = {}
    for r, c in verts:
        if (r, c) == s_rc:
            pot[(r, c)] = -10**6
        else:
            ring = max(abs(r - sr), abs(c - sc))
            pot[(r, c)] = 100 * ring + rng.randrange(250)
    dir_edges = []
    for u, v in raw:
        if rng.randrange(10) < 8:
            dir_edges.append((u, v) if (pot[u], u) < (pot[v], v) else (v, u))
    reach = reach_all(verts, dir_edges)
    v_star = [v for v in verts if v in reach[s_rc]]
    v_set = set(v_star)
    edges = [(u, v) for u, v in dir_edges if u in v_set and v in v_set]
    return v_star, edges, grid_rotation_from_edges(v_star, edges)


# ===========================================================================
# Explicit Corner-Case Planar Graphs
# ===========================================================================

def corner_sspd_list():
    """Adversarial edge-case SSPDs: n=1, n=2, direct (s,t) edge, cut-vertices, bridge + nested shell."""
    cases = []

    # Case A: n=1 (s == t)
    cases.append(("n1_trivial", [0], [], {0: []}, 0, 0))

    # Case B: n=2 (single edge s -> t)
    cases.append(("n2_edge", [0, 1], [(0, 1)], {0: [(0, 0)], 1: [(0, 1)]}, 0, 1))

    # Case C: Direct edge (s, t) PLUS two internal paths (one on each side of (s, t)!)
    # Vertices: s=0 at (0,0), w1=1 at (-1,1), w2=2 at (1,1), t=3 at (0,2)
    # Edges: 0:(0,3) [up], 1:(0,1) [NW], 2:(1,3) [NE], 3:(0,2) [NE], 4:(2,3) [NW]
    # CCW around 0: 3 (NE), 0 (N), 1 (NW)
    # CCW around 3: 2 (SW), 0 (S), 4 (SE)
    # CCW around 1: 1 (SE), 2 (NE)
    # CCW around 2: 4 (NW), 3 (SW)
    cases.append((
        "direct_st_chord",
        [0, 1, 2, 3],
        [(0, 3), (0, 1), (1, 3), (0, 2), (2, 3)],
        {
            0: [(3, 0), (0, 0), (1, 0)],
            3: [(2, 1), (0, 1), (4, 1)],
            1: [(1, 1), (2, 0)],
            2: [(4, 0), (3, 1)],
        },
        0,
        3,
    ))

    # Case D: Series-parallel with cut-vertex w=3 (two diamonds in series)
    # s=0 -> {1, 2} -> 3 -> {4, 5} -> t=6
    # Edges: 0:(0,1), 1:(0,2), 2:(1,3), 3:(2,3), 4:(3,4), 5:(3,5), 6:(4,6), 7:(5,6)
    # 1,4 on left; 2,5 on right
    cases.append((
        "series_cut_vertex",
        [0, 1, 2, 3, 4, 5, 6],
        [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6)],
        {
            0: [(1, 0), (0, 0)],
            1: [(0, 1), (2, 0)],
            2: [(3, 0), (1, 1)],
            3: [(5, 0), (4, 0), (2, 1), (3, 1)],
            4: [(4, 1), (6, 0)],
            5: [(7, 0), (5, 1)],
            6: [(6, 1), (7, 1)],
        },
        0,
        6,
    ))

    # Case E: Strictly non-st-planar SSPD with bridge w -> t sticking outside a nested shell around s!
    # Grid 3x3: s=(1,1) surrounded by ring of 8 boundary vertices flowing to w=(0,0), plus bridge (0,0)->(-1,0)=t
    v_ring = [(r, c) for r in range(3) for c in range(3)]
    t_out = (-1, 0)
    verts_e = v_ring + [t_out]
    # Ring order moving toward (0,0):
    # (1,1)->(2,1), (1,1)->(1,2), (1,1)->(0,1), (1,1)->(1,0)
    # Outer ring: (2,2)->(2,1)->(2,0)->(1,0)->(0,0), (2,2)->(1,2)->(0,2)->(0,1)->(0,0),
    # and (1,1)->(2,2) diagonal, plus bridge (0,0)->(-1,0)
    edges_e = [
        ((1, 1), (2, 2)),
        ((1, 1), (2, 1)),
        ((1, 1), (1, 2)),
        ((1, 1), (0, 1)),
        ((1, 1), (1, 0)),
        ((2, 2), (2, 1)),
        ((2, 1), (2, 0)),
        ((2, 0), (1, 0)),
        ((1, 0), (0, 0)),
        ((2, 2), (1, 2)),
        ((1, 2), (0, 2)),
        ((0, 2), (0, 1)),
        ((0, 1), (0, 0)),
        ((0, 0), (-1, 0)),
    ]
    cases.append((
        "nested_shell_with_bridge",
        verts_e,
        edges_e,
        grid_rotation_from_edges(verts_e, edges_e),
        (1, 1),
        (-1, 0),
    ))
    return cases


# ===========================================================================
# Verification Suites 1–8
# ===========================================================================

def suite_1_and_2(rng):
    """Suite 1: Meridian Slit Unrolling; Suite 2: H^+ Dual & 2-Realizer -> LIS."""
    # Corner cases first
    for name, verts, edges, rot, s, t in corner_sspd_list():
        orig_max, _ = dag_extrema_paths(verts, edges, s, t)
        assert orig_max is not None
        hv, he, hr, hs, ht, finf, delta = meridian_unroll_sspd_to_st_planar(verts, edges, rot, s, t)
        h_max, _ = dag_extrema_paths(hv, he, hs, ht)
        assert h_max == orig_max + delta, f"Corner {name}: {h_max} != {orig_max}+{delta}"
        sigma, _, _ = st_planar_sspd_to_dual_and_lis(hv, he, hr, hs, ht, finf)
        assert lis_length(sigma) == h_max + 1, f"Corner {name} LIS mismatch"

    # 80 random non-st-planar grid SSPDs (5x5, 6x6, 7x7)
    strictly_non_st = 0
    for _ in range(80):
        rows = rng.choice([5, 6, 7])
        cols = rng.choice([5, 6, 7])
        s_rc = (rows // 2, cols // 2)
        t_rc = (0, 0)
        verts, edges, rot = make_non_st_planar_sspd(rows, cols, s_rc, t_rc, rng)
        orig_max, _ = dag_extrema_paths(verts, edges, s_rc, t_rc)
        hv, he, hr, hs, ht, finf, delta = meridian_unroll_sspd_to_st_planar(verts, edges, rot, s_rc, t_rc)
        if delta == 1:
            strictly_non_st += 1
        h_max, _ = dag_extrema_paths(hv, he, hs, ht)
        assert h_max == orig_max + delta
        sigma, _, _ = st_planar_sspd_to_dual_and_lis(hv, he, hr, hs, ht, finf)
        assert lis_length(sigma) == h_max + 1

    assert strictly_non_st >= 40, f"Too few non-st-planar cases: {strictly_non_st}"
    print(f"[Suite 1 & 2 PASS] 5 corner cases + 80 random SSPDs ({strictly_non_st} strictly non-st-planar): "
          f"Meridian unrolling -> st-planar -> H^+ dual -> 2-realizer -> LIS exact match.")


def suite_3_dlp2_and_dtt(rng):
    """Suite 3: DLP_2 = DLP_3 (fixed-pair & any-pair, single-source & single-sink) + <=_dtt^L closure."""
    # Part A: 50 single-source & 50 single-sink planar DAGs (fixed-pair & any-pair)
    fixed_reach = 0
    fixed_unreach = 0
    for mode in ("single_source", "single_sink"):
        for _ in range(50):
            rows = rng.choice([4, 5])
            cols = rng.choice([4, 5])
            s0 = (rows // 2, cols // 2)
            verts, edges, rot = make_single_source_planar_dag(rows, cols, s0, rng)
            if mode == "single_sink":
                # Reverse all edges (and swap dart direction bits 0 <-> 1 in rotation!)
                edges = [(v, u) for (u, v) in edges]
                rot = {v: [(eid, 1 - bit) for (eid, bit) in rot[v]] for v in verts}

            # Fixed-pair (G, s, t, k) for random pair (s, t)
            s_q = rng.choice(verts)
            t_q = rng.choice(verts)
            direct_max, _ = dag_extrema_paths(verts, edges, s_q, t_q)
            reach = reach_all(verts, edges)
            if t_q not in reach[s_q]:
                assert direct_max is None
                fixed_unreach += 1
            else:
                fixed_reach += 1
                v_trim = [v for v in verts if v in reach[s_q] and t_q in reach[v]]
                v_trim_set = set(v_trim)
                e_trim = [(u, v) for (u, v) in edges if u in v_trim_set and v in v_trim_set]
                assert_sspd(v_trim, e_trim, s_q, t_q)
                trim_max, _ = dag_extrema_paths(v_trim, e_trim, s_q, t_q)
                assert trim_max == direct_max

            # Any-pair (G, k) -> SINGLE simple st-planar SSPD via parallel outer-face gluing!
            any_max = dag_any_pair_longest(verts, edges)
            if any_max == 0:
                continue
            # If single-sink, reverse to single-source first (preserves any-pair longest path!)
            w_edges = [(v, u) for (u, v) in edges] if mode == "single_sink" else list(edges)
            w_rot = (
                {v: [(eid, 1 - bit) for (eid, bit) in rot[v]] for v in verts}
                if mode == "single_sink"
                else rot
            )
            srcs, snks = sources_and_sinks(verts, w_edges)
            assert srcs == [s0]
            reach_w = reach_all(verts, w_edges)
            k_test = rng.choice([1, any_max, any_max + 1])
            st_instances = []
            for ti in snks:
                v_sub = [v for v in verts if ti in reach_w[v]]
                v_sub_set = set(v_sub)
                e_sub = []
                old_to_sub = {}
                for eid, (a, b) in enumerate(w_edges):
                    if a in v_sub_set and b in v_sub_set:
                        nid = len(e_sub)
                        e_sub.append((a, b))
                        old_to_sub[(eid, 0)] = (nid, 0)
                        old_to_sub[(eid, 1)] = (nid, 1)
                r_sub = {v: [old_to_sub[d] for d in w_rot[v] if d in old_to_sub] for v in v_sub}
                hv, he, hr, hs, ht, finf, delta = meridian_unroll_sspd_to_st_planar(v_sub, e_sub, r_sub, s0, ti)
                st_instances.append((hv, he, hr, hs, ht, finf, k_test + delta))

            gv, ge, gr, gs, gt, gfinf, K_new = parallel_glue_st_planar_sspds(st_instances)
            g_max, _ = dag_extrema_paths(gv, ge, gs, gt)
            assert (g_max >= K_new) == (any_max >= k_test), (
                f"Any-pair DLP_2 mismatch: g_max={g_max}, K_new={K_new}, any_max={any_max}, k_test={k_test}"
            )

    # Part B: 40 heterogeneous disjunctive OR queries via BOTH st-planar gluing AND LIS block concat
    for _ in range(40):
        r_cnt = rng.choice([2, 3, 4])
        st_insts = []
        lis_insts = []
        expected_or = False
        for _ in range(r_cnt):
            verts, edges, rot = make_non_st_planar_sspd(4, 4, (2, 2), (0, 0), rng)
            hv, he, hr, hs, ht, finf, _ = meridian_unroll_sspd_to_st_planar(verts, edges, rot, (2, 2), (0, 0))
            h_max, _ = dag_extrema_paths(hv, he, hs, ht)
            ki = rng.choice([max(1, h_max), h_max + 1, h_max + 2])
            if h_max >= ki:
                expected_or = True
            st_insts.append((hv, he, hr, hs, ht, finf, ki))
            sigma, _, _ = st_planar_sspd_to_dual_and_lis(hv, he, hr, hs, ht, finf)
            lis_insts.append((sigma, ki + 1))

        gv, ge, gr, gs, gt, _, K_new = parallel_glue_st_planar_sspds(st_insts)
        g_max, _ = dag_extrema_paths(gv, ge, gs, gt)
        assert (g_max >= K_new) == expected_or

        # Direct LIS OR-concatenation (pad each to K_lis, stack in decreasing value blocks)
        K_lis = max(kl for _, kl in lis_insts)
        padded = []
        for sig, kl in lis_insts:
            pad = K_lis - kl
            # Prepend 1..pad and shift sig by +pad
            padded.append(list(range(1, pad + 1)) + [x + pad for x in sig])
        total_len = sum(len(p) for p in padded)
        offset = total_len
        combined_sigma = []
        for p in padded:
            offset -= len(p)
            combined_sigma.extend([x + offset for x in p])
        assert (lis_length(combined_sigma) >= K_lis) == expected_or

    print(f"[Suite 3 PASS] 100 DLP_2 (fixed-pair {fixed_reach} reach/{fixed_unreach} unreach + any-pair) "
          f"& 40 heterogeneous <=_dtt^L OR reductions verified.")


def suite_4_two_source_face(rng):
    """Suite 4: 2-source-face planar DAGs (multiple sources on 2 separated faces) -> DLP_3."""
    tested = 0
    for _ in range(40):
        rows, cols = 5, 5
        verts, raw = make_grid_undirected(rows, cols, rng)
        # Put 2 sources on inner face around (2,2)-(2,3)-(3,2)-(3,3) and 2 sources on outer face (0,0), (0,4)
        # Force those 4 vertices to be sources by giving them very low potentials!
        f1_srcs = [(2, 2), (2, 3)]
        f2_srcs = [(0, 0), (0, 4)]
        all_forced = set(f1_srcs + f2_srcs)
        pot = {}
        for r, c in verts:
            if (r, c) in all_forced:
                pot[(r, c)] = -10**6
            else:
                pot[(r, c)] = 100 * min(abs(r - sr) + abs(c - sc) for sr, sc in all_forced) + rng.randrange(150)
        dir_edges = []
        for u, v in raw:
            if u in all_forced and v in all_forced:
                continue  # keep all 4 as true sources!
            dir_edges.append((u, v) if (pot[u], u) < (pot[v], v) else (v, u))
        # Ensure graph is connected and ONLY those 4 vertices are sources!
        srcs, snks = sources_and_sinks(verts, dir_edges)
        if set(srcs) != all_forced or not is_connected(verts, dir_edges):
            continue
        rot = grid_rotation_from_edges(verts, dir_edges)
        faces, df, euler_ok = build_faces(verts, dir_edges, rot)
        assert euler_ok
        f1_common = {df[d] for d in rot[(2, 2)]} & {df[d] for d in rot[(2, 3)]}
        f2_common = {df[d] for d in rot[(0, 0)]} & {df[d] for d in rot[(0, 4)]}
        if not f1_common or not f2_common:
            continue
        f1 = min(f1_common)
        f2 = min(f2_common)
        if f1 == f2:
            continue

        # Unroll along dual path Q from f1 to f2!
        n = len(verts)
        u_verts, u_edges, u_rot, f_out, u_df = unroll_strip(verts, dir_edges, rot, f1, f2, radius=n)
        # Verify EVERY non-isolated source of G_tilde lies on the single outer face f_out!
        indeg_u = {x: 0 for x in u_verts}
        outdeg_u = {x: 0 for x in u_verts}
        for a, b in u_edges:
            outdeg_u[a] += 1
            indeg_u[b] += 1
        for x in u_verts:
            if indeg_u[x] == 0 and outdeg_u[x] > 0:
                assert f_out in {u_df[d] for d in u_rot[x]}, f"2-face source {x} not on f_out!"

        # Compute single-source DP in u_verts once per source (fast & exact!)
        u_order = topo_order(u_verts, u_edges)
        assert u_order is not None
        u_adj = {x: [] for x in u_verts}
        for a, b in u_edges:
            u_adj[a].append(b)

        def longest_from(start_node):
            dp = {x: None for x in u_verts}
            dp[start_node] = 0
            for x in u_order:
                dx = dp[x]
                if dx is None:
                    continue
                nd = dx + 1
                for y in u_adj[x]:
                    if dp[y] is None or nd > dp[y]:
                        dp[y] = nd
            return dp

        # Check fixed-pair longest path matches max over sheets j in [-n, n]
        s_q = rng.choice(verts)
        t_q = rng.choice(verts)
        orig_max, _ = dag_extrema_paths(verts, dir_edges, s_q, t_q)
        dp_sq = longest_from((s_q, 0))
        best_sheet = None
        for j in range(-n, n + 1):
            val = dp_sq[(t_q, j)]
            if val is not None and (best_sheet is None or val > best_sheet):
                best_sheet = val
        assert best_sheet == orig_max

        # Check any-pair longest path matches max over (src, snk, j)
        orig_any = dag_any_pair_longest(verts, dir_edges)
        best_any = 0
        for u_src in srcs:
            dp_u = longest_from((u_src, 0))
            for v_snk in snks:
                for j in range(-n, n + 1):
                    val = dp_u[(v_snk, j)]
                    if val is not None and val > best_any:
                        best_any = val
        assert best_any == orig_any
        tested += 1

    assert tested >= 15, f"Too few 2-source-face tests generated: {tested}"
    print(f"[Suite 4 PASS] {tested} multi-source 2-source-face planar DAGs (4 sources on 2 separated faces): "
          f"all unrolled sources on outer face & exact fixed-pair/any-pair longest-path match.")


def suite_5_weighted_and_shortest(rng):
    """Suite 5: Signed poly-weight SSPD longest/shortest path & unweighted SSPD shortest path <-> DLP_3."""
    for _ in range(60):
        verts, edges, _ = make_non_st_planar_sspd(4, 4, (2, 2), (0, 0), rng)
        s, t = (2, 2), (0, 0)
        weights = [rng.randint(-15, 15) for _ in edges]
        w_max, w_min = dag_extrema_paths(verts, edges, s, t, weights=weights)
        assert w_max is not None

        # Signed max-weight -> unweighted DLP_3
        nv, ne, shift = subdivide_weighted_sspd(verts, edges, s, t, weights)
        assert_sspd(nv, ne, s, t)
        u_max, u_min = dag_extrema_paths(nv, ne, s, t)
        assert u_max == shift + w_max
        assert u_min == shift + w_min

        # Signed min-weight -> unweighted DLP_3 via negated weights -w
        nv_neg, ne_neg, shift_neg = subdivide_weighted_sspd(verts, edges, s, t, [-w for w in weights])
        assert_sspd(nv_neg, ne_neg, s, t)
        uneg_max, _ = dag_extrema_paths(nv_neg, ne_neg, s, t)
        assert uneg_max == shift_neg - w_min

        # Unweighted Distance(SSPD) <-> LongPath(SSPD) via w == -1
        orig_max, orig_min = dag_extrema_paths(verts, edges, s, t)
        nv_d, ne_d, shift_d = subdivide_weighted_sspd(verts, edges, s, t, [-1] * len(edges))
        assert_sspd(nv_d, ne_d, s, t)
        d_max, d_min = dag_extrema_paths(nv_d, ne_d, s, t)
        assert d_max == shift_d - orig_min  # Distance(SSPD) -> LongPath(SSPD)
        assert d_min == shift_d - orig_max  # LongPath(SSPD) -> Distance(SSPD)

    print("[Suite 5 PASS] 60 random SSPDs: signed poly-weight max/min & unweighted shortest/longest bidirectional exact match.")


def suite_6_lcs_edit_2dchain(rng):
    """Suite 6: LCS, EditDist_poly, Levenshtein, 2D-Chain <-> st-planar DLP_3 <-> LIS."""
    # Part A: 60 random string pairs: LCS -> st-planar DLP_3 -> LIS AND Hunt-Szymanski
    for _ in range(60):
        alpha_sz = rng.choice([2, 3, 5, 10])
        m = rng.randint(1, 6)
        n = rng.randint(1, 6)
        A = [rng.randrange(alpha_sz) for _ in range(m)]
        B = [rng.randrange(alpha_sz) for _ in range(n)]
        true_lcs = lcs_dp(A, B)

        # Direct FO / AC^0 LCS -> fixed-vertex st-planar DLP_3 (2-node diagonal lens, 3 on match, 2 on mismatch)
        lv, le, lr, ls, lt, lfinf = build_lcs_fo_lens_grid(A, B)
        l_max, _ = dag_extrema_paths(lv, le, ls, lt)
        assert l_max == m + n + true_lcs

        # Round-trip st-planar DLP_3 -> LIS!
        sigma_rt, _, _ = st_planar_sspd_to_dual_and_lis(lv, le, lr, ls, lt, lfinf)
        assert lis_length(sigma_rt) == m + n + true_lcs + 1

        # Hunt-Szymanski LCS -> LIS
        sigma_hs = lcs_to_lis_hunt_szymanski(A, B)
        assert lis_length(sigma_hs) == true_lcs

    # Part B: 50 random EditDist_poly (including unit Levenshtein) -> FIXED-VERTEX AC^0 bypass-lens st-planar DLP_3
    for trial in range(50):
        m = rng.randint(1, 4)
        n = rng.randint(1, 4)
        alpha = [0, 1, 2, 3]
        A = [rng.choice(alpha) for _ in range(m)]
        B = [rng.choice(alpha) for _ in range(n)]
        if trial < 15:
            # Unit Levenshtein
            ins_tbl = {c: 1 for c in alpha}
            del_tbl = {c: 1 for c in alpha}
            sub_tbl = {(a, b): (0 if a == b else 1) for a in alpha for b in alpha}
            W = 1
        else:
            ins_tbl = {c: rng.randint(0, 3) for c in alpha}
            del_tbl = {c: rng.randint(0, 3) for c in alpha}
            sub_tbl = {(a, b): rng.randint(0, 3) for a in alpha for b in alpha}
            W = 3
        true_ed = edit_dist_dp(A, B, lambda b: ins_tbl[b], lambda a: del_tbl[a], lambda a, b: sub_tbl[(a, b)])
        gv, ge, gr, gs, gt, _ = build_fixed_vertex_bypass_lens_grid(
            m, n, W,
            diag_len=lambda i, j: 2 * (W + 2) - sub_tbl[(A[i], B[j])],
            east_len=lambda i, j: (W + 2) - ins_tbl[B[j]],
            south_len=lambda i, j: (W + 2) - del_tbl[A[i]],
        )
        g_max, _ = dag_extrema_paths(gv, ge, gs, gt)
        assert g_max == (W + 2) * (m + n) - true_ed

    # Part C: 50 random 2D-Chain instances (with coordinate ties!) -> strict LIS permutation
    for _ in range(50):
        N = rng.randint(3, 8)
        k_pts = rng.randint(1, 18)
        pts = sorted({(rng.randint(1, N), rng.randint(1, N)) for _ in range(k_pts)})
        # Exact DP for longest strictly increasing 2D chain
        dp = [1] * len(pts)
        for i in range(len(pts)):
            for j in range(i):
                if pts[j][0] < pts[i][0] and pts[j][1] < pts[i][1] and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
        true_chain = max(dp)
        M = 2 * N + 3
        by_j = sorted(pts, key=lambda p: M * p[1] - p[0])
        j_rank = {p: idx + 1 for idx, p in enumerate(by_j)}
        by_i = sorted(pts, key=lambda p: M * p[0] - p[1])
        sigma = [j_rank[p] for p in by_i]
        assert lis_length(sigma) == true_chain

    print("[Suite 6 PASS] 60 LCS round-trips, 50 EditDist_poly/Levenshtein, and 50 tied 2D-Chain -> LIS exact match.")


def suite_7_order_ideal(rng):
    """Suite 7: st-Planar Max-Weight Order Ideal <-> Signed Poly-Weight st-Planar SSPD (both directions!)."""
    # Build small st-planar SSPDs (including an explicit chain 0->1->2->3 where ALL dual edges are parallel!)
    instances = [
        (
            [0, 1, 2, 3],
            [(0, 1), (1, 2), (2, 3)],
            {0: [(0, 0)], 1: [(0, 1), (1, 0)], 2: [(1, 1), (2, 0)], 3: [(2, 1)]},
            0,
            3,
            0,
        )
    ]
    for _ in range(40):
        m = rng.choice([2, 3])
        n = rng.choice([2, 3])
        diag_set = {(i, j) for i in range(m) for j in range(n) if rng.randrange(2) == 0}
        instances.append(build_grid_with_diagonals_st_planar(
            m, n,
            diag_lengths=lambda i, j: 1 if (i, j) in diag_set else None,
            east_lengths=lambda i, j: 1,
            south_lengths=lambda i, j: 1,
        ))

    for trial, (gv, ge, gr, gs, gt, finf) in enumerate(instances):
        # Forward: weighted st-planar SSPD H -> Max-Weight proper nonempty Order Ideal on H*
        w_edges = [rng.randint(-10, 10) for _ in ge]
        true_max_path, _ = dag_extrema_paths(gv, ge, gs, gt, weights=w_edges)
        _, _, dual_info = st_planar_sspd_to_dual_and_lis(gv, ge, gr, gs, gt, finf)
        d_verts, d_edges, d_multi, s_star, t_star, _ = dual_info

        # Compute face weights Delta(f) = sum_{e: left(e)=f} w(e) - sum_{e: right(e)=f} w(e)
        delta = {f: 0 for f in d_verts}
        for idx, (fl, fr) in enumerate(d_multi):
            delta[fl] += w_edges[idx]
            delta[fr] -= w_edges[idx]

        # Maximize sum_{f in I} Delta(f) over proper nonempty ideals I (s* in I, t* not in I)!
        # Shift s* by +BIG and t* by -BIG to force s* in I and t* not in I in general order-ideal problem!
        BIG = sum(abs(v) for v in delta.values()) + 100
        alpha_shifted = dict(delta)
        alpha_shifted[s_star] += BIG
        alpha_shifted[t_star] -= BIG
        best_ideal = exact_max_order_ideal(d_verts, d_edges, alpha_shifted)
        assert best_ideal == true_max_path + BIG, (
            f"Forward Order Ideal mismatch: {best_ideal - BIG} != {true_max_path}"
        )

        # Reverse: Given st-planar SSPD D (= gv, ge, gs, gt) with arbitrary signed vertex weights alpha,
        # reduce Max-Weight Order Ideal on D to weighted longest path on dual H = D* via deterministic in-tree T_D!
        if trial == 0:
            alpha = {v: -rng.randint(1, 5) for v in gv}  # all negative -> empty ideal wins (0)
        elif trial == 1:
            alpha = {v: rng.randint(1, 5) for v in gv}   # all positive -> full ideal wins
        else:
            alpha = {v: rng.randint(-10, 10) for v in gv}

        true_best_ideal = exact_max_order_ideal(gv, ge, alpha)

        # Deterministic in-tree T_D: lexicographically first outgoing edge of every v != gt
        out_edges = {v: [] for v in gv}
        for eid, (u, v) in enumerate(ge):
            out_edges[u].append((v, eid))
        tree_edge_of = {}
        parent_of = {}
        for v in gv:
            if v != gt:
                out_edges[v].sort()
                nxt, eid = out_edges[v][0]
                tree_edge_of[v] = eid
                parent_of[v] = nxt

        # Compute w(e) for each edge of D (equivalently edge of D*!):
        # w(e_v) = sum_{u : u ~>_{T_D} v} alpha(u); w(e) = 0 for non-tree edges.
        edge_w = [0] * len(ge)
        for v in gv:
            if v == gt:
                continue
            subtotal = 0
            for u in gv:
                cur = u
                while cur != v and cur != gt:
                    cur = parent_of[cur]
                if cur == v:
                    subtotal += alpha[u]
            edge_w[tree_edge_of[v]] = subtotal

        # Check exact divergence identity at every v != gt!
        div = {v: 0 for v in gv}
        for eid, (u, v) in enumerate(ge):
            div[u] += edge_w[eid]
            div[v] -= edge_w[eid]
        for v in gv:
            if v != gt:
                assert div[v] == alpha[v], f"Tree divergence mismatch at {v}: {div[v]} != {alpha[v]}"

        # Dual graph D* has edges (fl, fr) with weight edge_w[eid],
        # wait: careful about dual orientation!
        # Let's check: in D, an order ideal I with gs in I and gt not in I has NO edge (u, v) with u not in I, v in I.
        # In the dual D* (with vertices = faces of D^+, edges = (left(e), right(e))),
        # wait: an s*-to-t* path P* in D* crosses edges e_1, ..., e_r of D separating vertices on one side of P*
        # from the other side! Specifically, walking along P* from s* to t*, each dual edge (left(e), right(e))
        # crosses primal edge e = (u, v) with u on the RIGHT of P* and v on the LEFT of P*!
        # WAIT A SECOND! CHECK THAT RIGHT-HAND RULE!
        # Draw primal edge e = (u -> v) pointing NORTH (up).
        # Then left(e) is WEST and right(e) is EAST.
        # So dual edge e* = (left(e) -> right(e)) points EAST (left to right)!
        # Walking EAST along e*, u (South) is on your RIGHT, and v (North) is on your LEFT!
        # So every primal edge crossing P* goes FROM RIGHT OF P* (containing gs!) TO LEFT OF P* (containing gt!)!
        # Therefore the order ideal I (containing gs, NOT gt) sits on the RIGHT of P*,
        # and sum_{v in I} alpha(v) = sum_{e=(u,v): u in I, v not in I} edge_w[e] = sum_{e* in P*} edge_w[e]!
        # Let's verify that max_{s* -> t* path in D* (with parallel edges kept!)} sum edge_w[e] equals
        # max proper nonempty order ideal weight!
        # Note: keep parallel edges of D* (d_multi) with their respective weights edge_w[eid]
        # (deduplicating parallel edges by taking max weight preserves planarity & SSPD!).
        best_parallel = {}
        for eid, (fl, fr) in enumerate(d_multi):
            if (fl, fr) not in best_parallel or edge_w[eid] > best_parallel[(fl, fr)]:
                best_parallel[(fl, fr)] = edge_w[eid]
        dedup_edges = list(best_parallel.keys())
        dedup_weights = [best_parallel[e] for e in dedup_edges]
        dual_max_path, _ = dag_extrema_paths(d_verts, dedup_edges, s_star, t_star, weights=dedup_weights)
        assert dual_max_path is not None

        # Combine with trivial ideals empty (0) and full (sum(alpha))!
        computed_best = max(0, sum(alpha.values()), dual_max_path)
        assert computed_best == true_best_ideal, (
            f"Reverse Order Ideal mismatch on trial {trial}: computed={computed_best} != true={true_best_ideal}"
        )

    print(f"[Suite 7 PASS] {len(instances)} st-planar SSPDs (1 parallel-dual chain + 40 grids, incl. all-neg/all-pos/mixed): "
          f"bidirectional Order Ideal <-> DLP_3 exact match.")


def suite_8_lggr_barriers(rng):
    """Suite 8: Exhaustive 3x3 (4096/4096) + 200 random 2x2..6x6 LGGR -> LIS and LGGR -> st-planar DLP_3."""
    east_all = [(u, v) for u in range(1, 4) for v in range(1, 3)]
    south_all = [(u, v) for u in range(1, 3) for v in range(1, 4)]
    all_e = [("E", e) for e in east_all] + [("S", e) for e in south_all]
    yes_3 = 0
    for mask in range(1 << len(all_e)):
        ee, se = set(), set()
        for bit, (kind, coord) in enumerate(all_e):
            if (mask >> bit) & 1:
                (ee if kind == "E" else se).add(coord)
        ans = lggr_reachable(3, ee, se)

        # Reduction A: LGGR -> permutation LIS (TC^0)
        sigma = lggr_to_lis(3, ee, se)
        l = lis_length(sigma)
        assert l <= 4 * 3 - 3
        assert (l == 4 * 3 - 3) == ans

        # Reduction A': LGGR -> distinct-integer LIS (DLOGTIME-uniform FO[BIT]-box projection)
        if mask % 16 == 0:
            seq_box = lggr_to_lis_fo_box(3, ee, se)
            l_box = lis_length(seq_box)
            assert l_box <= 4 * 3 - 1
            assert (l_box == 4 * 3 - 1) == ans
        seq_fo = lggr_to_lis_fo_projection(3, ee, se)
        l_fo = lis_length(seq_fo)
        assert l_fo <= 4 * 3 - 1
        assert (l_fo == 4 * 3 - 1) == ans

        # Reduction B': LGGR -> fixed-vertex st-planar DLP_3 lens gadget (pure FO-projection / AC^0)
        lv, le, _, ls, lt, _ = lggr_to_st_planar_dlp3_fo_lens(3, ee, se)
        l_max, _ = dag_extrema_paths(lv, le, ls, lt)
        assert l_max <= 6 * (3 - 1)
        assert (l_max == 6 * (3 - 1)) == ans

        # Reduction B: LGGR -> st-planar DLP_3 (Telescoping Potential 2-vs-1)
        gv, ge, _, gs, gt, _ = lggr_to_st_planar_dlp3(3, ee, se)
        g_max, _ = dag_extrema_paths(gv, ge, gs, gt)
        assert g_max <= 4 * (3 - 1)
        assert (g_max == 4 * (3 - 1)) == ans
        if ans:
            yes_3 += 1

    # Random 2x2, 4x4, 5x5, 6x6
    yes_r = 0
    for trial in range(200):
        n = 2 if trial < 16 else rng.choice([4, 5, 6])
        if trial == 0:
            ee, se = set(), set()
        elif trial == 1:
            ee = {(u, v) for u in range(1, n + 1) for v in range(1, n)}
            se = {(u, v) for u in range(1, n) for v in range(1, n + 1)}
        else:
            p = rng.choice([3, 4, 5, 6, 7])
            ee = {(u, v) for u in range(1, n + 1) for v in range(1, n) if rng.randrange(10) < p}
            se = {(u, v) for u in range(1, n) for v in range(1, n + 1) if rng.randrange(10) < p}
        ans = lggr_reachable(n, ee, se)
        sigma = lggr_to_lis(n, ee, se)
        l = lis_length(sigma)
        assert l <= 4 * n - 3
        assert (l == 4 * n - 3) == ans
        seq_fo = lggr_to_lis_fo_projection(n, ee, se)
        l_fo = lis_length(seq_fo)
        assert l_fo <= 4 * n - 1
        assert (l_fo == 4 * n - 1) == ans
        if n <= 4:
            seq_box = lggr_to_lis_fo_box(n, ee, se)
            l_box = lis_length(seq_box)
            assert l_box <= 4 * n - 1
            assert (l_box == 4 * n - 1) == ans
        lv, le, _, ls, lt, _ = lggr_to_st_planar_dlp3_fo_lens(n, ee, se)
        l_max, _ = dag_extrema_paths(lv, le, ls, lt)
        assert l_max <= 6 * (n - 1)
        assert (l_max == 6 * (n - 1)) == ans
        gv, ge, _, gs, gt, _ = lggr_to_st_planar_dlp3(n, ee, se)
        g_max, _ = dag_extrema_paths(gv, ge, gs, gt)
        assert g_max <= 4 * (n - 1)
        assert (g_max == 4 * (n - 1)) == ans
        if ans:
            yes_r += 1

    print(f"[Suite 8 PASS] Exhaustive 4096/4096 3x3 ({yes_3} YES/{4096-yes_3} NO) + "
          f"200/200 2x2..6x6 ({yes_r} YES/{200-yes_r} NO) LGGR -> LIS (perm + FO-proj) & st-planar DLP_3 (lens FO-proj + 2v1) exact match.")


def ast_zero_float_self_audit():
    """Verify this script contains zero float literals, zero ast.Div, zero float() calls."""
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad_floats = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    bad_divs = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Div)]
    bad_calls = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float"
    ]
    assert bad_floats == [] and bad_divs == [] and bad_calls == [], (
        f"AST zero-float audit failed: floats={bad_floats}, divs={bad_divs}, calls={bad_calls}"
    )
    print("[AST Audit PASS] Zero float literals, zero ast.Div, zero float() calls.")


def main():
    ast_zero_float_self_audit()
    rng = random.Random(20261219)
    suite_1_and_2(rng)
    suite_3_dlp2_and_dtt(rng)
    suite_4_two_source_face(rng)
    suite_5_weighted_and_shortest(rng)
    suite_6_lcs_edit_2dchain(rng)
    suite_7_order_ideal(rng)
    suite_8_lggr_barriers(rng)
    print("PASS: ALL 8 VERIFICATION SUITES + AST ZERO-FLOAT AUDIT PASSED.")


if __name__ == "__main__":
    main()
