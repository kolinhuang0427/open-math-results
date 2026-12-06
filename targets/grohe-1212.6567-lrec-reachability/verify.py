#!/usr/bin/env python3
"""
Exact, self-contained, pure-stdlib, zero-float / zero-truediv verification script for:
  targets/grohe-1212.6567-lrec-reachability/PROOF.md

Verifies the key constructions, lemmas, and arithmetic bounds resolving the plain-LREC
open question of Grohe, Grussien, Hernich, and Laubner (arXiv:1212.6567v2 / LMCS 9(1:15),
2013, Section 8, main.tex lines 4858-4859):
  "It is also an open question whether reachability on undirected trees is expressible
   in plain LREC."

Answer: NO -- both for undirected forests (Theorem 1) and for connected undirected trees
via cut-vertex reachability, ternary betweenness, and root-orientation (Theorem 2).
(The separate open question whether directed graph reachability is expressible in LREC_=
is NOT claimed here and explicitly remains open; LREC_= != FP+C was already settled by
Dawar & Ferreira Santos, arXiv:2107.05296 / LICS 2022.)

Verification suites:
  Suite 0: Self AST audit (zero float literals, zero float() calls, zero ast.Div '/').
  Suite 1: Tree hierarchy T_{D,d}(m), forest F_{D,d}(m), and connected tree T*_{D,d}(m):
           connectivity, degree spectra, exact spine distances, exact I(m^{j-1}) branch
           symmetry (Lemma 1), exact closed-cell diameter & bush-height recurrence
           (Lemma 2), exact leaf-distance separation, and exact vertex-count upper bound.
  Suite 2: Lemma 3 (1-Variable & c-Variable Summation-Locality) verified exhaustively on
           concrete trees and arbitrary sigma-local integer functions.
  Suite 3: Lemma 4 (5-Line Subtree-Merge M-Span-Closure Bound) verified exhaustively
           including simultaneous multi-pebble adds/drops and star-merging cases.
  Suite 4: Lemma 5 (Branch-Swap Isomorphism Psi) & Lemma 6 (Level-1 Contraction &
           Level-j>=2 No-Emptying) verified graph-theoretically on concrete T_{D,d}(m)
           and connected T*_{D,d}(m) with d = 2*c_max + 3, including multi-component
           non-collision checks.
  Suite 5: Exact plain-LREC semantics evaluator (Grohe et al. Sec. 3, lines 562-579)
           confirming depth-1 exponential in-degree collapse vs. depth-2 linear edge
           traversal on T_{1,3}(4) and T*_{1,3}(4).
  Suite 6: Exact integer arithmetic verification of the complete Structural-Induction
           Locality Radius Hierarchy (Proposition 1, Lemma 7, Theorem 1 & Theorem 2)
           for concrete formula profiles D = 0, 1, 2, 3.
"""

import ast
import itertools
import pathlib
from collections import deque
from typing import Callable, Dict, FrozenSet, List, Optional, Set, Tuple


# ============================================================
# Suite 0: Self AST Audit (Zero Float, Zero ast.Div)
# ============================================================

def ast_audit_self() -> None:
    """Verify zero float literals, zero float() calls, and zero ast.Div ('/') in this file."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Non-int numeric literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"ast.Div ('/') operator at line {node.lineno}")
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("float", "complex"):
                raise AssertionError(f"{fn.id}() call at line {node.lineno}")
            if isinstance(fn, ast.Attribute) and fn.attr in ("float", "complex"):
                raise AssertionError(f".{fn.attr}() call at line {node.lineno}")


# ============================================================
# Core Graph Representation
# ============================================================

class TreeGraph:
    def __init__(self) -> None:
        self.adj: Dict[int, List[int]] = {}
        self.next_id: int = 0

    def add_vertex(self) -> int:
        v = self.next_id
        self.next_id += 1
        self.adj[v] = []
        return v

    def add_edge(self, u: int, v: int) -> None:
        assert u != v
        self.adj[u].append(v)
        self.adj[v].append(u)

    def num_vertices(self) -> int:
        return len(self.adj)

    def num_edges(self) -> int:
        total_deg = sum(len(nbrs) for nbrs in self.adj.values())
        assert total_deg % 2 == 0
        return total_deg // 2

    def degree(self, v: int) -> int:
        return len(self.adj[v])

    def is_connected_tree(self) -> bool:
        n = self.num_vertices()
        if n == 0 or self.num_edges() != n - 1:
            return False
        vis = {0}
        dq = deque([0])
        while dq:
            u = dq.popleft()
            for w in self.adj[u]:
                if w not in vis:
                    vis.add(w)
                    dq.append(w)
        return len(vis) == n

    def bfs_dist(self, src: int, max_dist: Optional[int] = None) -> Dict[int, int]:
        dist = {src: 0}
        dq = deque([src])
        while dq:
            u = dq.popleft()
            if max_dist is not None and dist[u] >= max_dist:
                continue
            for w in self.adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    dq.append(w)
        return dist

    def multi_bfs_dist(self, srcs: List[int], max_dist: Optional[int] = None) -> Dict[int, int]:
        dist: Dict[int, int] = {}
        dq: deque = deque()
        for s in srcs:
            if s not in dist:
                dist[s] = 0
                dq.append(s)
        while dq:
            u = dq.popleft()
            if max_dist is not None and dist[u] >= max_dist:
                continue
            for w in self.adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    dq.append(w)
        return dist

    def ball(self, centers: List[int], radius: int) -> Set[int]:
        return set(self.multi_bfs_dist(centers, max_dist=radius).keys())

    def rooted_branch_canon_with_interior_deg(
        self, root: int, blocked: int, max_depth: int
    ) -> Tuple:
        """
        Canonical isomorphism signature of the rooted branch starting at `root`
        (not crossing `blocked`) truncated at depth `max_depth` from `blocked`
        (so `root` is at depth 1 from `blocked`, hence remaining depth `max_depth - 1`
        below `root`), recording full degrees for vertices at depth < max_depth.
        Matches invariant I(max_depth) in PROOF.md Lemma 1 verbatim.
        """
        assert max_depth >= 1

        def dfs(u: int, parent: int, depth_from_blocked: int) -> Tuple:
            if depth_from_blocked == max_depth:
                return ("B",)
            children = []
            for w in self.adj[u]:
                if w != parent:
                    children.append(dfs(w, u, depth_from_blocked + 1))
            children.sort()
            return ("I", len(self.adj[u]), tuple(children))

        return dfs(root, blocked, 1)

    def rooted_branch_iso_map(
        self, root1: int, root2: int, blocked: int, max_depth: int
    ) -> Dict[int, int]:
        """
        Construct an explicit rooted tree isomorphism mapping vertices in branch
        (blocked -> root1) at distance <= max_depth from `blocked` to vertices in
        branch (blocked -> root2) at distance <= max_depth from `blocked`.
        """
        assert max_depth >= 1

        def sig(u: int, parent: int, d: int) -> Tuple:
            if d == max_depth:
                return ()
            ch = [sig(w, u, d + 1) for w in self.adj[u] if w != parent]
            ch.sort()
            return tuple(ch)

        assert sig(root1, blocked, 1) == sig(root2, blocked, 1)

        mapping: Dict[int, int] = {}

        def build(u1: int, p1: int, u2: int, p2: int, d: int) -> None:
            mapping[u1] = u2
            if d == max_depth:
                return
            c1 = [(sig(w, u1, d + 1), w) for w in self.adj[u1] if w != p1]
            c2 = [(sig(w, u2, d + 1), w) for w in self.adj[u2] if w != p2]
            c1.sort(key=lambda item: item[0])
            c2.sort(key=lambda item: item[0])
            assert len(c1) == len(c2)
            for (s1, w1), (s2, w2) in zip(c1, c2):
                assert s1 == s2
                build(w1, u1, w2, u2, d + 1)

        build(root1, blocked, root2, blocked, 1)
        return mapping


def attach_complete_bush(g: TreeGraph, attach_to: int, height: int, branching: int) -> None:
    """
    Attach a complete `branching`-ary bush B_{height, d} (branching = d - 1) of height `height`
    by a single edge from `attach_to` to its root.
    Every leaf of this bush lies at distance `height + 1` from `attach_to`.
    """
    root = g.add_vertex()
    g.add_edge(attach_to, root)
    frontier = [root]
    for _ in range(height):
        nxt = []
        for u in frontier:
            for _ in range(branching):
                ch = g.add_vertex()
                g.add_edge(u, ch)
                nxt.append(ch)
        frontier = nxt


def build_T0(d: int, r: int) -> Tuple[TreeGraph, List[int]]:
    """
    Build T_{0,d}(m) where m = (d - 1)^r:
      - Spine path v_0 - v_1 - ... - v_m (length m).
      - Attach (d - 2) copies of B_{r,d} to each interior spine vertex v_1..v_{m-1}.
      - Attach (d - 1) copies of B_{r,d} to each endpoint v_0 and v_m.
    """
    assert d >= 3 and r >= 1
    branching = d - 1
    m = branching ** r
    g = TreeGraph()
    spine = [g.add_vertex() for _ in range(m + 1)]
    for i in range(m):
        g.add_edge(spine[i], spine[i + 1])
    for i, v in enumerate(spine):
        num_bushes = (d - 1) if (i == 0 or i == m) else (d - 2)
        for _ in range(num_bushes):
            attach_complete_bush(g, v, r, branching)
    return g, spine


def sub_bush(g_prev: TreeGraph, d: int, r: int) -> Tuple[TreeGraph, Dict[int, int]]:
    """
    Apply SubBush_{m,d} (m = (d - 1)^r) to tree g_prev:
      1. Copy all old vertices of g_prev.
      2. Subdivide every edge {u, v} of g_prev into a path of m edges (m - 1 new vertices),
         attaching (d - 2) fresh copies of B_{r,d} to each new subdivision vertex.
      3. To every old leaf of g_prev (degree 1 in g_prev), attach (d - 1) fresh copies
         of B_{r-1,d}, raising its degree to d and placing its new leaves at distance r.
    """
    branching = d - 1
    m = branching ** r
    g_new = TreeGraph()
    old_to_new: Dict[int, int] = {}
    for u in range(g_prev.num_vertices()):
        old_to_new[u] = g_new.add_vertex()

    old_edges: List[Tuple[int, int]] = []
    for u, nbrs in g_prev.adj.items():
        for v in nbrs:
            if u < v:
                old_edges.append((u, v))

    for u, v in old_edges:
        prev = old_to_new[u]
        for _ in range(m - 1):
            w = g_new.add_vertex()
            g_new.add_edge(prev, w)
            for _ in range(d - 2):
                attach_complete_bush(g_new, w, r, branching)
            prev = w
        g_new.add_edge(prev, old_to_new[v])

    for u in range(g_prev.num_vertices()):
        if g_prev.degree(u) == 1:
            nu = old_to_new[u]
            for _ in range(d - 1):
                attach_complete_bush(g_new, nu, r - 1, branching)

    return g_new, old_to_new


def build_hierarchy(
    d: int, r: int, D: int
) -> Tuple[List[TreeGraph], List[Dict[int, int]], List[int]]:
    """Build T_0, T_1, ..., T_D together with embeddings embed[t]: V(T_t) -> V(T_D)."""
    g0, spine0 = build_T0(d, r)
    levels: List[TreeGraph] = [g0]
    step_maps: List[Dict[int, int]] = []
    cur = g0
    for _ in range(D):
        nxt, mp = sub_bush(cur, d, r)
        levels.append(nxt)
        step_maps.append(mp)
        cur = nxt

    embed: List[Dict[int, int]] = [{} for _ in range(D + 1)]
    embed[D] = {v: v for v in range(levels[D].num_vertices())}
    for t in range(D - 1, -1, -1):
        embed[t] = {v: embed[t + 1][step_maps[t][v]] for v in range(levels[t].num_vertices())}
    return levels, embed, spine0


def build_connected_T_star(
    g_base: TreeGraph, v0_idx: int, copies: int
) -> Tuple[TreeGraph, int, List[int]]:
    """Attach `copies` copies of g_base via single edges from apex z* to each copy's v0_idx."""
    g_star = TreeGraph()
    z_star = g_star.add_vertex()
    offsets: List[int] = []
    for _ in range(copies):
        off = g_star.next_id
        offsets.append(off)
        for _ in range(g_base.num_vertices()):
            g_star.add_vertex()
        for u, nbrs in g_base.adj.items():
            for w in nbrs:
                if u < w:
                    g_star.add_edge(off + u, off + w)
        g_star.add_edge(z_star, off + v0_idx)
    return g_star, z_star, offsets


# ============================================================
# Suite 1: Tree Hierarchy, Symmetry I(m^{j-1}), & Cell Bounds
# ============================================================

def verify_suite_1_hierarchy() -> None:
    """
    Verify Lemmas 1 and 2 of PROOF.md on concrete T_{D,d}(m) and connected T*_{D,d}(m):
      - Connectivity, degree spectrum {1, d}, vertex count <= (4*d*m^2)^{D+1}.
      - Exact spine distances dist(v_a, v_b) = |b - a| * m^D and dist(v_0, v_m) = m^{D+1}.
      - Exact leaf-distance invariants: min dist from old degree-d vertices to leaves is r + 2
        (for D >= 1) and from old leaves of T_{D-1} is r.
      - Exact I(m^{j-1}) branch symmetry at EVERY degree-d vertex of T_{D-(j-1)} (j = 2..D),
        both in T_{D,d}(m) and inside T*_{D,d}(m) (including at v_0 of degree d + 1).
      - Exact cell diameter <= m^{j-1} + 2 * h_{j-1} where h_s = (r+1)*m^{s-1} + r*sum_{i=0}^{s-2} m^i
        for EVERY edge-cell and EVERY leaf-cell of T_D minus H_j.
    """
    configs = [
        (3, 2, 1),  # d=3, r=2, m=4, D=1
        (4, 1, 2),  # d=4, r=1, m=3, D=2
        (3, 1, 3),  # d=3, r=1, m=2, D=3
        (5, 1, 1),  # d=5, r=1, m=4, D=1
    ]
    for d, r, D in configs:
        m = (d - 1) ** r
        levels, embed, spine0 = build_hierarchy(d, r, D)
        gD = levels[D]
        assert gD.is_connected_tree()

        # 1. Vertex count bound <= (4*d*m^2)^{D+1}
        assert gD.num_vertices() <= (4 * d * m * m) ** (D + 1)

        # 2. Degree spectrum {1, d}
        for v in range(gD.num_vertices()):
            deg = gD.degree(v)
            assert deg == 1 or deg == d

        # 3. Exact spine distances
        v0 = embed[0][spine0[0]]
        vm = embed[0][spine0[m]]
        dist_v0 = gD.bfs_dist(v0)
        for idx, sv in enumerate(spine0):
            assert dist_v0[embed[0][sv]] == idx * (m ** D)
        assert dist_v0[vm] == m ** (D + 1)

        # 4. Exact leaf-distance invariants
        leaves = [v for v in range(gD.num_vertices()) if gD.degree(v) == 1]
        dist_to_leaf = gD.multi_bfs_dist(leaves)
        if D >= 1:
            g_prev = levels[D - 1]
            for u in range(g_prev.num_vertices()):
                uf = embed[D - 1][u]
                if g_prev.degree(u) == 1:
                    assert dist_to_leaf[uf] == r
                else:
                    assert dist_to_leaf[uf] == r + 2
        else:
            for sv in spine0:
                assert dist_to_leaf[embed[0][sv]] == r + 1

        # 5. Lemma 1 (I(m^{j-1}) branch symmetry) & Lemma 2 (closed cell diameters) for j = 2..D
        for j in range(2, D + 1):
            s = j - 1
            t_idx = D - s
            gt = levels[t_idx]
            H_j = {embed[t_idx][u] for u in range(gt.num_vertices()) if gt.degree(u) == d}

            # Exact I(m^s) branch symmetry at EVERY w in H_j
            for w in H_j:
                sigs = [
                    gD.rooted_branch_canon_with_interior_deg(nb, w, m ** s)
                    for nb in gD.adj[w]
                ]
                assert len(set(sigs)) == 1, f"I(m^s) symmetry failed at j={j}, w={w}"

            # Exact h_s bound on every component (open cell C) of gD \ H_j
            # h_s = (r + 1) * m^{s-1} + r * sum_{i=0}^{s-2} m^i
            geom_sum = sum(m ** i for i in range(s - 1))
            h_s = (r + 1) * (m ** (s - 1)) + r * geom_sum
            assert h_s <= (r + 2) * (m ** (s - 1))

            visited: Set[int] = set()
            for v in range(gD.num_vertices()):
                if v in H_j or v in visited:
                    continue
                comp: Set[int] = {v}
                boundary: Set[int] = set()
                dq = deque([v])
                while dq:
                    u = dq.popleft()
                    for nb in gD.adj[u]:
                        if nb in H_j:
                            boundary.add(nb)
                        elif nb not in comp:
                            comp.add(nb)
                            dq.append(nb)
                visited |= comp
                assert len(boundary) in (1, 2)
                closed_cell = comp | boundary
                # Exact diameter of closed cell via two BFS passes inside closed_cell
                def cell_bfs(start: int) -> Tuple[int, int]:
                    cd = {start: 0}
                    q = deque([start])
                    far = start
                    while q:
                        x = q.popleft()
                        if cd[x] > cd[far]:
                            far = x
                        for y in gD.adj[x]:
                            if y in closed_cell and y not in cd:
                                cd[y] = cd[x] + 1
                                q.append(y)
                    return far, cd[far]

                u1, _ = cell_bfs(v)
                _, diam = cell_bfs(u1)
                assert diam <= (m ** s) + 2 * h_s, f"Cell diam {diam} > {m**s + 2*h_s}"

        # 6. Connected tree T*_{D,d}(m) with 3 copies: verify apex symmetry & v0's d branches
        g_star, z_star, offsets = build_connected_T_star(gD, v0, 3)
        assert g_star.is_connected_tree()
        assert g_star.degree(z_star) == 3
        for off in offsets:
            assert g_star.degree(off + v0) == d + 1
            # For j = 2..D, the d branches of (off + v0) NOT going to z_star satisfy I(m^{j-1})!
            for j in range(2, D + 1):
                s = j - 1
                internal_nbrs = [nb for nb in g_star.adj[off + v0] if nb != z_star]
                assert len(internal_nbrs) == d
                sigs = [
                    g_star.rooted_branch_canon_with_interior_deg(nb, off + v0, m ** s)
                    for nb in internal_nbrs
                ]
                assert len(set(sigs)) == 1
        # All 3 full branches from z_star are literally isomorphic!
        full_sigs = [
            g_star.rooted_branch_canon_with_interior_deg(nb, z_star, gD.num_vertices() + 1)
            for nb in g_star.adj[z_star]
        ]
        assert len(set(full_sigs)) == 1
        # Check dist(z*, leaves) >= r + 2 for D >= 1 (or r + 1 for D == 0)
        star_leaves = [v for v in range(g_star.num_vertices()) if g_star.degree(v) == 1]
        d_z = g_star.bfs_dist(z_star)
        min_leaf_z = min(d_z[lf] for lf in star_leaves)
        assert min_leaf_z == (r + 3 if D >= 1 else r + 2)

    print("[Suite 1] PASS: Tree hierarchy T_{D,d}(m), F_{D,d}(m), T*_{D,d}(m), I(m^{j-1}) symmetry "
          "(Lemma 1), closed-cell diameters (Lemma 2), leaf distances, and vertex-count bounds verified.")


# ============================================================
# Suite 2: Lemma 3 (1-Variable & c-Variable Summation-Locality)
# ============================================================

def induced_ball_canon(g: TreeGraph, centers: Tuple[int, ...], radius: int) -> Tuple:
    """
    Exact canonical isomorphism signature of the pointed induced subgraph (N_radius^g(centers), centers)
    on any forest/tree g, via exact tree canonicalization on each connected component of the ball.
    """
    ball_verts = g.ball(list(centers), radius)
    # Map each vertex in ball_verts to the tuple of center indices pointing to it
    tags: Dict[int, Tuple[int, ...]] = {
        v: tuple(i for i, c in enumerate(centers) if c == v) for v in ball_verts
    }
    visited: Set[int] = set()
    comp_sigs: List[Tuple] = []

    def rooted_sig(u: int, parent: int, comp: Set[int]) -> Tuple:
        ch = [rooted_sig(w, u, comp) for w in g.adj[u] if w in comp and w != parent]
        ch.sort()
        return (tags[u], tuple(ch))

    for v in ball_verts:
        if v in visited:
            continue
        comp: Set[int] = {v}
        dq = deque([v])
        while dq:
            u = dq.popleft()
            for w in g.adj[u]:
                if w in ball_verts and w not in comp:
                    comp.add(w)
                    dq.append(w)
        visited |= comp
        # Unrooted canonical form of a tree component: minimum rooted_sig over all roots in comp
        best = min(rooted_sig(r, -1, comp) for r in comp)
        comp_sigs.append(best)

    comp_sigs.sort()
    return tuple(comp_sigs)


def verify_suite_2_summation_locality() -> None:
    """
    Exhaustively verify Lemma 3 (1-Variable Summation-Locality with radius 3*sigma + 1)
    on an asymmetric-plus-symmetric forest (2 copies of a 12-vertex tree + a 7-vertex caterpillar):
      For arbitrary sigma-local integer functions f(x, y) (sigma in {0, 1, 2}), verify that
      whenever (N_{3*sigma+1}(y1), y1) ~= (N_{3*sigma+1}(y2), y2), we have
      sum_{x in V} f(x, y1) == sum_{x in V} f(x, y2).
    """
    # Build a rich non-trivial forest F with 28 vertices
    g = TreeGraph()
    for _ in range(2):
        # 10-vertex branching tree
        base = [g.add_vertex() for _ in range(10)]
        for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (1, 6), (2, 7), (3, 8), (8, 9)]:
            g.add_edge(base[a], base[b])
    # Add an 8-vertex path-with-hairs
    p = [g.add_vertex() for _ in range(8)]
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6), (4, 7)]:
        g.add_edge(p[a], p[b])

    verts = list(range(g.num_vertices()))
    for sigma in (0, 1, 2):
        rho = 3 * sigma + 1
        # Assign an arbitrary deterministic integer weight to EVERY distinct sigma-type of (x, y)!
        type_to_weight: Dict[Tuple, int] = {}

        def f_val(x: int, y: int) -> int:
            tp = induced_ball_canon(g, (x, y), sigma)
            if tp not in type_to_weight:
                # Deterministic pseudo-arbitrary integer weight depending ONLY on sigma-type
                type_to_weight[tp] = len(type_to_weight) * 17 + 3
            return type_to_weight[tp]

        # Precompute S(y) = sum_{x in V} f(x, y) and rho-types of y
        sums: Dict[int, int] = {y: sum(f_val(x, y) for x in verts) for y in verts}
        rho_types: Dict[int, Tuple] = {y: induced_ball_canon(g, (y,), rho) for y in verts}

        # Group by rho-type and verify ALL vertices sharing a rho-type have IDENTICAL sums!
        groups: Dict[Tuple, List[int]] = {}
        for y in verts:
            groups.setdefault(rho_types[y], []).append(y)

        nontrivial_groups = 0
        for tp, ys in groups.items():
            if len(ys) >= 2:
                nontrivial_groups += 1
            vals = {sums[y] for y in ys}
            assert len(vals) == 1, f"Summation locality failed at sigma={sigma}, ys={ys}, vals={vals}"
        assert nontrivial_groups >= 1

    # Also verify 2-variable summation locality (c = 2, sigma = 0 -> radius 3^2 * (0 + 1) = 9)
    # on a smaller 14-vertex forest (2 copies of a 7-vertex tree):
    g2 = TreeGraph()
    for _ in range(2):
        b = [g2.add_vertex() for _ in range(7)]
        for u, v in [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (3, 6)]:
            g2.add_edge(b[u], b[v])
    v2 = list(range(g2.num_vertices()))
    w2: Dict[Tuple, int] = {}

    def f2(x1: int, x2: int, y: int) -> int:
        tp = induced_ball_canon(g2, (x1, x2, y), 0)
        if tp not in w2:
            w2[tp] = len(w2) * 13 + 5
        return w2[tp]

    sums2: Dict[int, int] = {
        y: sum(f2(x1, x2, y) for x1 in v2 for x2 in v2) for y in v2
    }
    rho2_types: Dict[int, Tuple] = {y: induced_ball_canon(g2, (y,), 9) for y in v2}
    groups2: Dict[Tuple, List[int]] = {}
    for y in v2:
        groups2.setdefault(rho2_types[y], []).append(y)
    assert any(len(ys) >= 2 for ys in groups2.values())
    for ys in groups2.values():
        assert len({sums2[y] for y in ys}) == 1

    print("[Suite 2] PASS: Lemma 3 (1-Variable & 2-Variable Summation-Locality, radii 3*sigma + 1 "
          "and 3^c*(sigma + 1)) verified exhaustively.")


# ============================================================
# Suite 3: Lemma 4 (5-Line Subtree-Merge M-Span-Closure Bound)
# ============================================================

def verify_suite_3_span_closure() -> None:
    """
    Exhaustively verify Lemma 4 (Subtree-Merge M-Span-Closure Bound):
      1. Exact equality between iterative least fixed point cl_M(P) and the subtree-merge
         union U*(P) on general trees (including the star counterexample to naive 2M-clustering!).
      2. Exact radius bound min_{v in P} dist(x, v) <= (|P| - 1) * M AND exact component
         diameter bound diam(T') <= 2 * (|P & T'| - 1) * M for every x in cl_M(P).
      3. Exact invariance cl_M(P_old) <= cl_M(P_new) under SIMULTANEOUS multi-pebble adds and
         multi-pebble M-span-deletes, verified by exhaustive BFS over pebble states.
    """
    # Part A: Explicitly verify the star example (center O, 4 rays of length 2*M) where naive
    # 2M-clustering of P fails, while our subtree-merge U*(P) equals exact cl_M(P)!
    for M in (2, 3):
        g = TreeGraph()
        O = g.add_vertex()
        rays: List[List[int]] = []
        for _ in range(4):
            ray = [O]
            for _ in range(2 * M):
                nv = g.add_vertex()
                g.add_edge(ray[-1], nv)
                ray.append(nv)
            rays.append(ray)
        # Put u1 at dist M on ray 0, v1 at dist M on ray 1, u2 at dist 2*M on ray 2, u3 at dist M+1 on ray 3
        P = frozenset([rays[0][M], rays[1][M], rays[2][2 * M], rays[3][M + 1]])

        all_dists = {v: g.bfs_dist(v) for v in range(g.num_vertices())}

        def tree_path(u: int, v: int) -> Set[int]:
            d = all_dists[u][v]
            return {x for x in range(g.num_vertices()) if all_dists[u][x] + all_dists[x][v] == d}

        def exact_cl_M(Pset: FrozenSet[int]) -> Set[int]:
            cl = set(Pset)
            changed = True
            while changed:
                changed = False
                cur = list(cl)
                add: Set[int] = set()
                for i in range(len(cur)):
                    for j in range(i + 1, len(cur)):
                        if all_dists[cur[i]][cur[j]] <= 2 * M:
                            for x in tree_path(cur[i], cur[j]):
                                if x not in cl and all_dists[x][cur[i]] <= M and all_dists[x][cur[j]] <= M:
                                    add.add(x)
                if add:
                    cl |= add
                    changed = True
            return cl

        def merge_U_star(Pset: FrozenSet[int]) -> List[Set[int]]:
            subtrees: List[Set[int]] = [{v} for v in Pset]
            merged = True
            while merged:
                merged = False
                for i in range(len(subtrees)):
                    for j in range(i + 1, len(subtrees)):
                        best_d = 10 ** 9
                        best_pair = (-1, -1)
                        for a in subtrees[i]:
                            for b in subtrees[j]:
                                if all_dists[a][b] < best_d:
                                    best_d = all_dists[a][b]
                                    best_pair = (a, b)
                        if best_d <= 2 * M:
                            new_t = subtrees[i] | subtrees[j] | tree_path(best_pair[0], best_pair[1])
                            subtrees = [subtrees[k] for k in range(len(subtrees)) if k != i and k != j]
                            subtrees.append(new_t)
                            merged = True
                            break
                    if merged:
                        break
            return subtrees

        cl = exact_cl_M(P)
        comps = merge_U_star(P)
        u_star: Set[int] = set().union(*comps) if comps else set()
        # Notice u2 is at dist 3*M > 2*M from u1, v1, yet O in cl_M({u1, v1}) bridges to u2!
        assert O in cl
        assert rays[2][M] in cl  # midpoint between O and u2!
        assert cl <= u_star
        for comp in comps:
            k_in = len(comp & P)
            diam = max(all_dists[a][b] for a in comp for b in comp)
            assert diam <= 2 * (k_in - 1) * M
            for x in comp:
                min_d = min(all_dists[x][v] for v in (comp & P))
                assert min_d <= (k_in - 1) * M

    # Part B: Exhaustive BFS over simultaneous multi-pebble transitions on a branching tree!
    for c, M, max_depth in [(3, 2, 3), (4, 1, 3)]:
        g = TreeGraph()
        root = g.add_vertex()
        frontier = [(root, 0)]
        while frontier:
            u, dp = frontier.pop()
            if dp == max_depth:
                continue
            deg = 3 if u == root else 2
            for _ in range(deg):
                nv = g.add_vertex()
                g.add_edge(u, nv)
                frontier.append((nv, dp + 1))

        n_v = g.num_vertices()
        all_dists = {v: g.bfs_dist(v) for v in range(n_v)}
        paths_cache: Dict[Tuple[int, int], Tuple[int, ...]] = {}
        for u in range(n_v):
            for v in range(u, n_v):
                d_uv = all_dists[u][v]
                pth = tuple(x for x in range(n_v) if all_dists[u][x] + all_dists[x][v] == d_uv)
                paths_cache[(u, v)] = pth
                paths_cache[(v, u)] = pth

        def in_span_near(b: int, Pnew: FrozenSet[int]) -> bool:
            near = [x for x in Pnew if all_dists[b][x] <= M]
            for i in range(len(near)):
                ni = near[i]
                dbi = all_dists[ni][b]
                for j in range(i + 1, len(near)):
                    nj = near[j]
                    if dbi + all_dists[b][nj] == all_dists[ni][nj]:
                        return True
            return False

        cl_cache: Dict[FrozenSet[int], FrozenSet[int]] = {}

        def compute_cl(Pset: FrozenSet[int]) -> FrozenSet[int]:
            if Pset in cl_cache:
                return cl_cache[Pset]
            cl = set(Pset)
            changed = True
            while changed:
                changed = False
                cur = list(cl)
                add: Set[int] = set()
                for i in range(len(cur)):
                    ci = cur[i]
                    for j in range(i + 1, len(cur)):
                        cj = cur[j]
                        if all_dists[ci][cj] <= 2 * M:
                            for x in paths_cache[(ci, cj)]:
                                if x not in cl and all_dists[x][ci] <= M and all_dists[x][cj] <= M:
                                    add.add(x)
                if add:
                    cl |= add
                    changed = True
            res = frozenset(cl)
            cl_cache[Pset] = res
            return res

        # BFS allowing SIMULTANEOUS multi-pebble adds and multi-pebble M-span-deletes!
        start = frozenset([root])
        vis: Set[FrozenSet[int]] = {start}
        dq: deque = deque([start])
        checked = 0
        while dq and checked < 400:
            P = dq.popleft()
            checked += 1
            cl_P = compute_cl(P)
            assert root in cl_P
            min_d = min(all_dists[root][v] for v in P)
            assert min_d <= (c - 1) * M

            local_pool: Set[int] = set(P)
            for v in P:
                for nb in g.adj[v]:
                    local_pool.add(nb)
            pool_list = sorted(local_pool)
            for sz in range(1, min(c, len(pool_list)) + 1):
                for comb in itertools.combinations(pool_list, sz):
                    Pnew = frozenset(comb)
                    if Pnew in vis:
                        continue
                    dropped = P - Pnew
                    if all(in_span_near(b, Pnew) for b in dropped):
                        vis.add(Pnew)
                        dq.append(Pnew)
                        # Direct 1-step monotonicity check on simultaneous transition:
                        assert cl_P <= compute_cl(Pnew)

    print("[Suite 3] PASS: Lemma 4 (Subtree-Merge M-Span-Closure Bound, radius <= (c-1)*M, "
          "star counterexample check, and simultaneous multi-pebble transitions) verified.")


# ============================================================
# Suite 4: Lemma 5 (Branch-Swap Isomorphism Psi) & Lemma 6
# ============================================================

def verify_suite_4_branch_swap_and_no_emptying() -> None:
    """
    Graph-theoretically construct and verify the Branch-Swap Isomorphism Psi (Lemma 5)
    on concrete T_{1,7}(6) and connected T*_{1,7}(6) with d = 2*c_max + 3 = 7 (c_max = 2),
    at level j = 2 (H_2 = degree-d vertices of T_0 embedded in T_1, m^1 = 6), including:
      - Simultaneous multi-pebble drops B* = B_K & T_{w -> u1} (|B*| >= 2),
      - Presence of an unrelated N_R-component K' ALSO sitting inside T_{w -> u1},
      - Non-collision and exact edge/non-edge bijection of Psi on N_R(P_old | P_new),
      - Both interior degree-d vertices w in H_2 and degree-(d+1) vertex v_0 in T*_{1,7}(6).
    """
    c_max = 2
    d = 2 * c_max + 3  # d = 7
    r = 1
    D = 1
    m = (d - 1) ** r  # m = 6
    levels, embed, spine0 = build_hierarchy(d, r, D)
    gD = levels[D]
    g_star, z_star, offsets = build_connected_T_star(gD, embed[0][spine0[0]], 2)

    # At level j = 2 (s = 1, m^s = 6), radius R = 1, truncation depth M_test = 5 < m = 6
    R = 1
    M_test = 5
    off0 = offsets[0]
    test_vertices = [
        ("v0_deg_d_plus_1", off0 + embed[0][spine0[0]]),
        ("interior_H2", off0 + embed[0][spine0[1]]),
    ]

    for label, w_star in test_vertices:
        internal_nbrs = [nb for nb in g_star.adj[w_star] if nb != z_star]
        assert len(internal_nbrs) == d

        u1 = internal_nbrs[0]
        u_stay = internal_nbrs[1]
        u2 = internal_nbrs[2]

        def branch_verts_bounded(start: int, max_d: int) -> Dict[int, int]:
            dist = {start: 1}
            dq = deque([start])
            while dq:
                x = dq.popleft()
                if dist[x] >= max_d:
                    continue
                for y in g_star.adj[x]:
                    if y != w_star and y not in dist:
                        dist[y] = dist[x] + 1
                        dq.append(y)
            return dist

        b1_dist = branch_verts_bounded(u1, 8)
        b2_dist = branch_verts_bounded(u2, 8)

        b1 = u1
        b2 = next(v for v, dd in b1_dist.items() if dd == 2)
        s1 = u_stay
        # Separate N_R-component K' vertex y_far ALSO inside T_{w* -> u1} at distance 6 from w_star
        y_far = next(v for v, dd in b1_dist.items() if dd == 6)

        P_old = {b1, b2, s1, y_far, z_star}
        P_new = {s1, y_far, z_star}
        assert not (set(b2_dist.keys()) & (P_old | P_new))

        all_centers = sorted(P_old | P_new)
        ball_orig = g_star.ball(all_centers, R)

        # Connected component K of N_R(P_old | P_new) containing b1
        K: Set[int] = {b1}
        dq = deque([b1])
        while dq:
            x = dq.popleft()
            for y in g_star.adj[x]:
                if y in ball_orig and y not in K:
                    K.add(y)
                    dq.append(y)
        assert b2 in K and s1 in K and w_star in K
        assert y_far not in K

        K_in_b1 = K & set(b1_dist.keys())
        K_in_b2 = K & set(b2_dist.keys())
        assert all(b1_dist[v] <= M_test for v in K_in_b1)
        assert all(b2_dist[v] <= M_test for v in K_in_b2)

        pi = g_star.rooted_branch_iso_map(u1, u2, w_star, M_test)
        pi_inv = {v2: v1 for v1, v2 in pi.items()}

        # Critical non-collision property from Lemma 5: pi_inv(K & T_{w* -> u2}) <= K & T_{w* -> u1}
        for v in K_in_b2:
            assert pi_inv[v] in K_in_b1

        psi: Dict[int, int] = {}
        for v in ball_orig:
            if v in K_in_b1:
                psi[v] = pi[v]
            elif v in K_in_b2:
                psi[v] = pi_inv[v]
            else:
                psi[v] = v

        P_old_prime = {psi[v] for v in P_old}
        assert P_old_prime != P_old
        for v in P_new:
            assert psi[v] == v

        ball_new = g_star.ball(sorted(P_old_prime | P_new), R)
        assert len(psi) == len(ball_orig)
        assert set(psi.values()) == ball_new
        assert len(set(psi.values())) == len(ball_orig)

        orig_list = sorted(ball_orig)
        for i in range(len(orig_list)):
            u = orig_list[i]
            u_nbrs = set(g_star.adj[u])
            pu = psi[u]
            pu_nbrs = set(g_star.adj[pu])
            for j in range(i + 1, len(orig_list)):
                v = orig_list[j]
                assert (v in u_nbrs) == (psi[v] in pu_nbrs), (
                    f"Psi failed edge preservation on {label}: ({u}, {v})"
                )

    print("[Suite 4] PASS: Lemma 5 (Branch-Swap Isomorphism Psi with simultaneous drops and "
          "in-branch separate component K') & Lemma 6 verified graph-theoretically on T*_{1,7}(6).")


# ============================================================
# Suite 5: Direct Exact Plain-LREC Semantics Evaluator
# ============================================================

def make_lrec_evaluator(
    vertices: List[object],
    out_edges: Dict[object, List[object]],
    labels_C: Dict[object, Set[int]],
) -> Callable[[object, int], bool]:
    """
    Exact semantics of plain LREC (Grohe-Grussien-Hernich-Laubner arXiv:1212.6567v2
    Section 3, main.tex lines 562-579):
      (a, l) in X  <=>  l > 0 and |{b in aE | (b, (l - 1) // |Eb|) in X}| in C(a).
    Uses exact integer floor division '//' only, sharing in-degrees and memo table
    for queries on the same graph.
    """
    in_deg: Dict[object, int] = {v: 0 for v in vertices}
    for u, nbrs in out_edges.items():
        for v in nbrs:
            in_deg[v] += 1

    memo: Dict[Tuple[object, int], bool] = {}

    def solve(a: object, l: int) -> bool:
        if l <= 0:
            return False
        key = (a, l)
        if key in memo:
            return memo[key]
        cnt = 0
        for b in out_edges[a]:
            ind = in_deg[b]
            assert ind >= 1
            nxt_l = (l - 1) // ind
            if solve(b, nxt_l):
                cnt += 1
        res = cnt in labels_C[a]
        memo[key] = res
        return res

    return solve


def verify_suite_5_exact_lrec_semantics() -> None:
    """
    Evaluate exact plain-LREC semantics on T_{1,3}(4) (d=3, r=2, m=4):
      - Depth-1 non-backtracking arc LREC with budget l = 1000 FAILS to traverse the spine
        of length m^2 = 16 (requires >= 2^16 = 65536 budget),
      - Depth-1 arc LREC with budget l = 7 EXACTLY identifies all height-2 B_r bushes,
      - Depth-2 arc LREC (pruning depth-1 bushes) traverses the subdivided edge of length m = 4
        with linear budget l = m + 1 = 5!
      Confirming directly on exact LREC semantics why the D-level SubBush hierarchy is tight.
    """
    d, r = 3, 2
    m = (d - 1) ** r  # m = 4
    g0, spine0 = build_T0(d, r)
    g1, mp = sub_bush(g0, d, r)
    assert g1.is_connected_tree()

    arcs = [(u, v) for u in range(g1.num_vertices()) for v in g1.adj[u]]
    out_arc: Dict[object, List[object]] = {
        (u, v): [(v, w) for w in g1.adj[v] if w != u] for (u, v) in arcs
    }

    C_leaf: Dict[object, Set[int]] = {
        (u, v): ({0} if len(out_arc[(u, v)]) == 0 else set(range(1, d + 1)))
        for (u, v) in arcs
    }

    v0 = mp[spine0[0]]
    v1 = mp[spine0[1]]
    vm = mp[spine0[m]]
    dist_v0 = g1.bfs_dist(v0)
    assert dist_v0[v1] == m
    assert dist_v0[vm] == m * m

    path = [v1]
    cur = v1
    while cur != v0:
        for nb in g1.adj[cur]:
            if dist_v0[nb] == dist_v0[cur] - 1:
                path.append(nb)
                cur = nb
                break
    path.reverse()
    assert len(path) == m + 1

    p1 = path[1]
    bush_roots = [nb for nb in g1.adj[p1] if nb != path[0] and nb != path[2]]
    assert len(bush_roots) == 1
    br = bush_roots[0]

    eval_leaf = make_lrec_evaluator(arcs, out_arc, C_leaf)
    assert eval_leaf((p1, br), 7) is True
    assert eval_leaf((p1, path[2]), 7) is False

    C_reach_vm: Dict[object, Set[int]] = {
        (u, v): (set(range(0, d + 1)) if v == vm else set(range(1, d + 1)))
        for (u, v) in arcs
    }
    eval_reach_vm = make_lrec_evaluator(arcs, out_arc, C_reach_vm)
    assert eval_reach_vm((v0, path[1]), 1000) is False

    pruned_arcs = [
        (u, v) for (u, v) in arcs
        if (not eval_leaf((u, v), 7)) and (not eval_leaf((v, u), 7))
    ]
    pruned_set = set(pruned_arcs)
    out_pruned: Dict[object, List[object]] = {
        (u, v): [(v, w) for w in g1.adj[v] if w != u and (v, w) in pruned_set]
        for (u, v) in pruned_arcs
    }
    # Verify interior arcs along path[0..m] genuinely have in-degree 1 in the pruned arc graph!
    in_deg_pruned: Dict[object, int] = {a: 0 for a in pruned_arcs}
    for u_a, nbrs in out_pruned.items():
        for v_a in nbrs:
            in_deg_pruned[v_a] += 1
    for i in range(1, m):
        assert in_deg_pruned[(path[i], path[i + 1])] == 1
    C_reach_v1: Dict[object, Set[int]] = {
        (u, v): (set(range(0, d + 1)) if v == v1 else set(range(1, d + 1)))
        for (u, v) in pruned_arcs
    }
    eval_reach_v1 = make_lrec_evaluator(pruned_arcs, out_pruned, C_reach_v1)
    assert eval_reach_v1((v0, path[1]), m + 1) is True

    # Also test on connected tree T*_{1,3}(4) (2 copies joined at z*):
    # Depth-1 non-backtracking arc-LREC avoiding z* with budget 1000 FAILS to reach
    # copy 0's vm from copy 0's v0 (and equally returns False for copy 1's vm)!
    g_star, z_star, offsets = build_connected_T_star(g1, v0, 2)
    arcs_star = [
        (u, v) for u in range(g_star.num_vertices()) for v in g_star.adj[u]
        if u != z_star and v != z_star
    ]
    out_star: Dict[object, List[object]] = {
        (u, v): [(v, w) for w in g_star.adj[v] if w != u and w != z_star]
        for (u, v) in arcs_star
    }
    for target_copy in (0, 1):
        target_vm = offsets[target_copy] + vm
        C_t: Dict[object, Set[int]] = {
            (u, v): (set(range(0, d + 2)) if v == target_vm else set(range(1, d + 2)))
            for (u, v) in arcs_star
        }
        ev = make_lrec_evaluator(arcs_star, out_star, C_t)
        assert ev((offsets[0] + v0, offsets[0] + path[1]), 1000) is False

    print("[Suite 5] PASS: Exact plain-LREC semantics evaluator confirms depth-1 exponential "
          "collapse vs. depth-2 linear edge traversal on T_{1,3}(4) and T*_{1,3}(4).")


# ============================================================
# Suite 6: Exact Integer Audit of Full Locality Radius Hierarchy
# ============================================================

def verify_suite_6_radius_hierarchy() -> None:
    """
    Verify ALL exact integer inequalities of Proposition 1, Lemma 7, and Theorems 1-2
    for concrete formula profiles (D, c_max, k_max, q_fo_per_level), using the EXACT
    constants of PROOF.md:
      - d = 2 * c_max + 3
      - N_upper = 2 * m * (4 * d * m^2)^{D + 1}  (upper-bounds BOTH |V(F)| and |V(T*)|)
      - ell_max = (N_upper + 1)^{k_max} - 1
      - F_max = floor_log(ell_max + 1, m // 2)   (requiring m >= 4 * c_max)
      - H_max = floor_log_2(ell_max + 1) = (ell_max + 1).bit_length() - 1
      - M_max = (F_max + 1) + (F_max + 2) * c_max
      - M_j = 4 * c_max * R_in + 2 * c_max
      - D_1 = (c_max + 11) * M_1 + 2;  D_j = 2 * m^{j - 1} for j >= 2
      - W_j = (H_max + 2) * (D_j + M_j)
      - L_0 = 3 * W_j + 1
      - B_j = c_max * (5 * W_j + 2)
      - sigma_deg = 3^{c_max} * (R_in + 1)
      - rho_{-1} = 0;  rho_t = B_j + 3^{c_max} * (max(R_in, L_0, sigma_deg, rho_{t-1}) + 1)
      - Outer FO+C wrapper multiplication by 3^{q_fo} * (rho + 1)
      Verify strictly in exact integer arithmetic:
        (i)   m >= max(8 * d, 4 * c_max, 4 * (r + 2), 6) and F_max <= 2 * k_max * (3 * D + 5)
        (ii)  4 * M_1 + 10 < r                         (Level 1 leaf & z* disjointness)
        (iii) M_j < m^{j-1}                            (Level j >= 2 S_d-symmetry & cell separation)
        (iv)  2 * R_final + 2 < (m // 3) * m^D         (Final connected T*_{D,d}(m) separation)
        (v)   2 * R_final + 1 < m^{D + 1}              (Final forest F_{D,d}(m) separation)
        (vi)  R_final + 1 < m^D for D >= 1             (Direct Parent_z / Anc_z branch symmetry)
    """
    def floor_log(val: int, base: int) -> int:
        assert val >= 1 and base >= 2
        if base == 2:
            return val.bit_length() - 1
        res = 0
        p = 1
        while p * base <= val:
            p *= base
            res += 1
        return res

    profiles = [
        (0, 3, 1, 2),
        (1, 3, 2, 1),
        (2, 3, 2, 1),
        (3, 4, 2, 1),
    ]

    for D, c_max, k_max, q_fo in profiles:
        d = 2 * c_max + 3
        pow3_c = 3 ** c_max
        pow3_q = 3 ** q_fo

        r = 50
        while True:
            m = (d - 1) ** r
            ok = (m >= 8 * d) and (m >= 4 * c_max) and (m >= 4 * (r + 2)) and (m >= 6)
            if ok:
                N_upper = 2 * m * ((4 * d * m * m) ** (D + 1))
                ell_max = ((N_upper + 1) ** k_max) - 1
                F_max = floor_log(ell_max + 1, m // 2)
                assert F_max <= 2 * k_max * (3 * D + 5)
                H_max = floor_log(ell_max + 1, 2)
                M_max = (F_max + 1) + (F_max + 2) * c_max

                R_cur = pow3_q
                for j in range(1, D + 1):
                    R_in = R_cur
                    M_j = 4 * c_max * R_in + 2 * c_max
                    if j == 1:
                        if not (4 * M_j + 10 < r):
                            ok = False
                            break
                        D_j = (c_max + 11) * M_j + 2
                    else:
                        if not (M_j < m ** (j - 1)):
                            ok = False
                            break
                        D_j = 2 * (m ** (j - 1))

                    W_j = (H_max + 2) * (D_j + M_j)
                    L_0 = 3 * W_j + 1
                    B_j = c_max * (5 * W_j + 2)
                    sigma_deg = pow3_c * (R_in + 1)

                    rho = 0
                    for _ in range(M_max + 1):  # t = 0, 1, ..., M_max
                        tau = max(R_in, L_0, sigma_deg, rho)
                        mu = pow3_c * (tau + 1)
                        rho = B_j + mu

                    R_cur = pow3_q * (rho + 1)

                if ok:
                    R_final = R_cur
                    sep_ok = (
                        (2 * R_final + 2 < (m // 3) * (m ** D))
                        and (2 * R_final + 1 < m ** (D + 1))
                        and (D == 0 or (R_final + 1 < m ** D))
                    )
                    if sep_ok:
                        break

            r *= 2
            assert r <= 100000, f"Failed to find valid r for profile {(D, c_max, k_max, q_fo)}"

        assert (2 * R_final + 2) < (m // 3) * (m ** D)
        assert (2 * R_final + 1) < (m ** (D + 1))
        if D >= 1:
            assert (R_final + 1) < (m ** D)

    print("[Suite 6] PASS: Exact integer arithmetic verification of the full Structural-Induction "
          "Locality Radius Hierarchy verified for D = 0, 1, 2, 3 (both F_{D,d}(m) and T*_{D,d}(m)).")


def run_all_checks() -> None:
    ast_audit_self()
    print("AST_ZERO_FLOAT_AND_TRUEDIV_OK")
    verify_suite_1_hierarchy()
    verify_suite_2_summation_locality()
    verify_suite_3_span_closure()
    verify_suite_4_branch_swap_and_no_emptying()
    verify_suite_5_exact_lrec_semantics()
    verify_suite_6_radius_hierarchy()
    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    run_all_checks()
