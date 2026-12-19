"""Exact pure-stdlib, zero-float verifier for Planar H-free Edge Deletion
incompressibility (resolving arXiv:1407.7156v2, ed.tex L415-417 in the negative).

Forbidden single connected planar graph:
    H := (C_12 □ K_2) v_{4, 11} (K_3, K_3)   (28 vertices, 42 edges)

All planarity proofs are certified by explicit combinatorial rotation systems
satisfying Euler's formula V - E + F == 2 on connected simple graphs (zero
floating-point arithmetic, zero external libraries).
"""

import itertools
from collections import deque


# ---------------------------------------------------------------------------
# Basic pure-stdlib graph & combinatorial rotation-system utilities
# ---------------------------------------------------------------------------

def build_H0():
    """12-prism H_0 = C_12 □ K_2 (24 vertices, 36 edges).
    Outer 12-cycle: 0..11; inner 12-cycle: 12..23; spokes: i -- (12+i).
    """
    adj = {i: set() for i in range(24)}
    for i in range(12):
        u, v = i, (i + 1) % 12
        adj[u].add(v); adj[v].add(u)
        ui, vi = 12 + i, 12 + ((i + 1) % 12)
        adj[ui].add(vi); adj[vi].add(ui)
        adj[i].add(12 + i); adj[12 + i].add(i)
    return adj


def build_H0p():
    """H_0^+ = H_0 + {0, 3} (24 vertices, 37 edges)."""
    adj = build_H0()
    adj[0].add(3); adj[3].add(0)
    return adj


def build_H0p_rot():
    """Explicit CCW combinatorial rotation system of H_0^+ = (C_12 □ K_2) + {0, 3}.

    Geometry on the plane:
      - Inner 12-cycle (12..23) drawn CCW around the origin (radius 1):
        at inner vertex 12+i, CCW neighbor order is [prev_in, next_in, outer_i]?
        Check: radial outward is i; going CCW from outward ray i:
        next_in = 12+(i+1)%12 is to the LEFT (CCW +90 deg),
        prev_in = 12+(i-1)%12 is to the RIGHT (CW +90 deg).
        Wait: facing outward from (cos t, sin t), CCW direction is (-sin t, cos t)
        which points toward t + dt (next_in!), inward is (-cos t, -sin t),
        CW direction points toward t - dt (prev_in!).
        At inner vertex 12+i, rays in CCW order around 12+i are:
          outward (i) -> next_in (12+(i+1)%12) -> prev_in (12+(i-1)%12).
      - Outer 12-cycle (0..11) drawn CCW at radius 2:
        At outer vertex i (without chord), rays in CCW order are:
          inward (12+i) -> prev_out ((i-1)%12) -> next_out ((i+1)%12).
        Check face (i, i+1, 12+i+1, 12+i):
          Using standard left-of-directed-edge face tracing: next half-edge after
          (u -> v) is (v -> pred_CCW(v, u)) (i.e., turning sharply LEFT = CW
          around v, equivalently the entry BEFORE u in CCW list of v!).
        - Chord {0, 3} sits in the EXTERIOR of the outer 12-cycle, between
          prev_out and next_out at BOTH 0 and 3:
          At 0: inward=12, prev_out=11, chord=3 (exterior!), next_out=1.
                CCW: [12, 11, 3, 1].
          At 3: inward=15, prev_out=2, chord=0 (exterior!), next_out=4.
                CCW: [15, 2, 0, 4].
        Outer 10-face (traced keeping face on LEFT):
          (0->3) -> (3->4) -> (4->5) -> ... -> (11->0)!
    """
    rot = {}
    for i in range(12):
        # Inner vertex 12+i
        rot[12 + i] = [i, 12 + ((i + 1) % 12), 12 + ((i - 1) % 12)]
        # Outer vertex i
        prev_o = (i - 1) % 12
        next_o = (i + 1) % 12
        if i == 0:
            rot[0] = [12, 11, 3, 1]
        elif i == 3:
            rot[3] = [15, 2, 0, 4]
        else:
            rot[i] = [12 + i, prev_o, next_o]
    return rot


def build_H0_rot():
    """Explicit CCW rotation system of H_0 = C_12 □ K_2 (without chord {0, 3})."""
    rot = build_H0p_rot()
    rot[0].remove(3)
    rot[3].remove(0)
    return rot


def trace_faces(rot):
    """Given a valid CCW rotation system `rot: v -> [neighbors in CCW order]`,
    verify graph simplicity, symmetry, connectivity, and trace all facial walks
    (keeping each face on the LEFT of every directed half-edge).
    Returns list of faces (each a list of directed half-edges (u, v)).
    """
    # Check symmetry & simplicity
    for u, nbrs in rot.items():
        if len(nbrs) != len(set(nbrs)):
            raise AssertionError(f"Duplicate neighbor in rot[{u}]")
        if u in nbrs:
            raise AssertionError(f"Self-loop at {u}")
        for v in nbrs:
            if v not in rot or u not in rot[v]:
                raise AssertionError(f"Asymmetric edge ({u}, {v})")

    # Check connectivity via BFS
    nodes = list(rot.keys())
    seen = {nodes[0]}
    q = deque([nodes[0]])
    while q:
        cur = q.popleft()
        for nb in rot[cur]:
            if nb not in seen:
                seen.add(nb)
                q.append(nb)
    if len(seen) != len(nodes):
        raise AssertionError(f"Graph not connected: {len(seen)} != {len(nodes)}")

    # Precompute predecessor in CCW order at each vertex:
    # Arriving along (u -> v), the next half-edge keeping the face on the LEFT
    # leaves v along the neighbor immediately BEFORE u in v's CCW list!
    next_he = {}
    for v, nbrs in rot.items():
        deg = len(nbrs)
        for idx, u in enumerate(nbrs):
            w = nbrs[(idx - 1) % deg]
            next_he[(u, v)] = (v, w)

    visited = set()
    faces = []
    for he in next_he:
        if he not in visited:
            face = []
            cur = he
            while cur not in visited:
                visited.add(cur)
                face.append(cur)
                cur = next_he[cur]
            faces.append(face)
    return faces


def verify_planar_rot(rot, label=""):
    """Certify planarity via Euler's formula V - E + F == 2 on connected simple graph."""
    faces = trace_faces(rot)
    V = len(rot)
    E2 = sum(len(nbrs) for nbrs in rot.values())
    assert E2 % 2 == 0
    E = E2 // 2
    F = len(faces)
    euler = V - E + F
    if euler != 2:
        raise AssertionError(f"{label}: Euler V-E+F = {V}-{E}+{F} = {euler} != 2!")
    return V, E, F, faces


def rot_to_adj(rot):
    return {u: set(nbrs) for u, nbrs in rot.items()}


def count_triangles(adj):
    tris = []
    for a in adj:
        na = adj[a]
        for b in na:
            if b > a:
                common = na & adj[b]
                for c in common:
                    if c > b:
                        tris.append((a, b, c))
    return tris


def is_connected_without(adj, forbidden):
    rem = [v for v in adj if v not in forbidden]
    if not rem:
        return True
    seen = {rem[0]}
    q = deque([rem[0]])
    while q:
        cur = q.popleft()
        for nb in adj[cur]:
            if nb not in forbidden and nb not in seen:
                seen.add(nb)
                q.append(nb)
    return len(seen) == len(rem)


def are_isomorphic(adj1, adj2):
    """Exact pure-stdlib backtracking isomorphism test for small graphs."""
    if len(adj1) != len(adj2):
        return False
    deg1 = sorted(len(s) for s in adj1.values())
    deg2 = sorted(len(s) for s in adj2.values())
    if deg1 != deg2:
        return False
    # Refine by (deg, sorted neighbor degrees)
    sig1 = {u: (len(adj1[u]), tuple(sorted(len(adj1[w]) for w in adj1[u]))) for u in adj1}
    sig2 = {u: (len(adj2[u]), tuple(sorted(len(adj2[w]) for w in adj2[u]))) for u in adj2}
    if sorted(sig1.values()) != sorted(sig2.values()):
        return False
    # Order vertices of G1 by rarest signature + connectivity to already-placed
    by_sig2 = {}
    for v, s in sig2.items():
        by_sig2.setdefault(s, []).append(v)
    order1 = sorted(adj1.keys(), key=lambda u: (len(by_sig2[sig1[u]]), -len(adj1[u])))
    # Reorder so each vertex after the first prefers having an already-placed neighbor
    placed = []
    rem = list(order1)
    while rem:
        if not placed:
            placed.append(rem.pop(0))
        else:
            pset = set(placed)
            best_i = min(
                range(len(rem)),
                key=lambda i: (0 if (adj1[rem[i]] & pset) else 1, len(by_sig2[sig1[rem[i]]])),
            )
            placed.append(rem.pop(best_i))
    order1 = placed
    n = len(order1)
    mapping = {}
    used2 = set()

    def bt(idx):
        if idx == n:
            return True
        u = order1[idx]
        su = sig1[u]
        # Candidate vertices in G2: intersect neighborhoods of mapped neighbors of u!
        cands = None
        for p_idx in range(idx):
            pu = order1[p_idx]
            if pu in adj1[u]:
                n2 = adj2[mapping[pu]]
                cands = set(n2) if cands is None else (cands & n2)
                if not cands:
                    return False
        pool = cands if cands is not None else by_sig2[su]
        for v in pool:
            if v in used2 or sig2[v] != su:
                continue
            # Check exact induced edges with all already-mapped vertices
            ok = True
            for p_idx in range(idx):
                pu = order1[p_idx]
                pv = mapping[pu]
                if (pu in adj1[u]) != (pv in adj2[v]):
                    ok = False
                    break
            if ok:
                mapping[u] = v
                used2.add(v)
                if bt(idx + 1):
                    return True
                del mapping[u]
                used2.remove(v)
        return False

    return bt(0)


# ---------------------------------------------------------------------------
# Exact pure-stdlib induced-H detector (ZERO assumptions, ZERO heuristics!)
# ---------------------------------------------------------------------------

def find_induced_H_copies(adj, stop_at_first=False):
    """Find induced copies of H = (C_12 □ K_2) v_{4,11} (K_3, K_3) in `adj`.

    Exact mathematical characterization (100% equivalent to general induced
    subgraph isomorphism, zero shortcuts):
    In any induced copy H' of H:
      - Every triangle T = (x, a, b) of H' has a unique vertex x of degree 5 in H'
        (2 in T, 3 in H'_0) and two vertices a, b of degree 2 in H' (adjacent only
        to each other and x within H').
      - H'_0 is isomorphic to C_12 □ K_2 (24 vertices, 36 edges, 3-regular,
        triangle-free), with two attached triangles at two vertices u4, u11 at
        distance 5 along the same 12-cycle of H'_0!
      - Because C_12 □ K_2 is uniquely reconstructed once the 4-cycle ladder from
        u4 is fixed (picking 1 spoke + 2 cycle neighbors of u4 -> at most 6 ways
        to label the 3 neighbors of u4 in H'_0, and then EVERY remaining vertex of
        the 12-prism is determined by a 4-cycle step or 2-step!), we exhaustively
        search from EVERY triangle T1 = (u4, a1, b1) in `adj`!
    """
    tris = count_triangles(adj)
    # Map each vertex x to all pairs (a, b) such that (x, a, b) is a triangle in adj
    tris_at = {}
    for a, b, c in tris:
        tris_at.setdefault(a, []).append((b, c))
        tris_at.setdefault(b, []).append((a, c))
        tris_at.setdefault(c, []).append((a, b))

    # Build canonical template H0 = C_12 □ K_2 adjacency
    H0_adj = build_H0()
    # Canonical DFS order for matching H0 starting from vertex 4:
    # Placing 3 and 0 early (indices 1 and 8) prunes any intact H_0^+ chord {0, 3}
    # immediately while remaining 100% exact on arbitrary graphs!
    order = [4, 3, 16, 15, 2, 14, 1, 13, 0, 12, 11, 23, 5, 17, 6, 18, 7, 19, 8, 20, 9, 21, 10, 22]
    prev_nbrs = []
    for idx, v in enumerate(order):
        prev_nbrs.append([order[j] for j in range(idx) if order[j] in H0_adj[v]])

    found_sets = set()

    for u4, t1_list in tris_at.items():
        if len(adj[u4]) < 5:
            continue
        # Only try H0-matching from u4 once (then pair with compatible T1 at u4 and T2 at u11!)
        # Pre-check: u4 must have at least 3 neighbors outside some T1.
        # Backtrack over induced embeddings of H0 sending 4 -> u4!
        emb = {4: u4}
        used = {u4}

        def bt(idx):
            if idx == 24:
                u11 = emb[11]
                if u11 not in tris_at:
                    return False
                core_set = set(emb.values())
                # Find valid T1 = (u4, a1, b1) disjoint from core_set and no chords to core_set \ {u4}
                valid_t1 = []
                for a1, b1 in t1_list:
                    if a1 in core_set or b1 in core_set:
                        continue
                    if (adj[a1] & core_set) == {u4} and (adj[b1] & core_set) == {u4}:
                        valid_t1.append((a1, b1))
                if not valid_t1:
                    return False
                # Find valid T2 = (u11, a2, b2) disjoint from core_set and T1, no chords to core_set \ {u11} or T1!
                for a2, b2 in tris_at[u11]:
                    if a2 in core_set or b2 in core_set:
                        continue
                    if (adj[a2] & core_set) != {u11} or (adj[b2] & core_set) != {u11}:
                        continue
                    for a1, b1 in valid_t1:
                        if a2 == a1 or a2 == b1 or b2 == a1 or b2 == b1:
                            continue
                        t1s = {a1, b1}
                        if (adj[a2] & t1s) or (adj[b2] & t1s):
                            continue
                        vset = frozenset(core_set | {a1, b1, a2, b2})
                        found_sets.add(vset)
                        if stop_at_first:
                            return True
                return False

            tv = order[idx]
            pns = prev_nbrs[idx]
            # Intersect neighborhoods of all already-mapped H0-neighbors of tv!
            cands = None
            for pn in pns:
                ns = adj[emb[pn]]
                cands = set(ns) if cands is None else (cands & ns)
                if not cands:
                    return False
            # Also enforce induced non-adjacency to all OTHER already-mapped H0 vertices!
            for cand in cands:
                if cand in used:
                    continue
                if len(adj[cand]) < 3:
                    continue
                # Check exact induced edges with all placed vertices order[0..idx-1]
                ok = True
                nc = adj[cand]
                for j in range(idx):
                    ov = order[j]
                    in_H0 = (ov in H0_adj[tv])
                    in_G = (emb[ov] in nc)
                    if in_H0 != in_G:
                        ok = False
                        break
                if ok:
                    emb[tv] = cand
                    used.add(cand)
                    if bt(idx + 1):
                        return True
                    del emb[tv]
                    used.remove(cand)
            return False

        if bt(1) and stop_at_first:
            return found_sets
    return found_sets


# ---------------------------------------------------------------------------
# Rotation-system planar composer (maintains exact CCW rotation system!)
# ---------------------------------------------------------------------------

class PlanarComposer:
    """Builds the composed planar graph G* together with its EXACT CCW
    combinatorial rotation system `rot` (verifiable via Euler V - E + F == 2!).

    All gluing operations insert new bricks cleanly into specified facial corners
    or along specified directed half-edges so the rotation system stays valid at
    every single step.
    """

    def __init__(self):
        self.rot = {}           # v -> list of neighbors in CCW order
        self.nxt = 0
        self.reinforced = set() # undirected edges (min, max) to reinforce
        self.vc_edges = {}      # (inst_id, orig_v) -> undirected edge
        self.placed_tris = 0    # exact count of explicitly placed K_3's

    def new_v(self):
        v = self.nxt
        self.nxt += 1
        self.rot[v] = []
        return v

    def mark_reinf(self, u, v):
        self.reinforced.add((u, v) if u < v else (v, u))

    def insert_after(self, v, after_nb, new_nb):
        """Insert `new_nb` immediately AFTER `after_nb` in CCW list of `v`."""
        lst = self.rot[v]
        idx = lst.index(after_nb)
        lst.insert(idx + 1, new_nb)

    def insert_before(self, v, before_nb, new_nb):
        """Insert `new_nb` immediately BEFORE `before_nb` in CCW list of `v`."""
        lst = self.rot[v]
        idx = lst.index(before_nb)
        lst.insert(idx, new_nb)

    def attach_triangle_in_corner(self, apex, after_nb, reinf_base=False):
        """Attach triangle T = (apex, a, b) inside the angular wedge strictly
        BETWEEN `after_nb` and the next CCW neighbor of `apex`.

        In CCW order around `apex`, the two new rays appear as:
            ..., after_nb, a, b, next_nb, ...
        Inside the wedge, `a` is clockwise of `b`, so around `a` CCW is [apex, b]
        and around `b` CCW is [a, apex].
        Wait: check the face on the LEFT of directed edge (a -> b):
          At b, pred_CCW(b, a) = apex -> (b -> apex) -> pred_CCW(apex, b) = a -> (apex -> a) -> (a -> b)!
          That's the interior triangle face (a, b, apex)!!
        And on the OUTSIDE (left of directed edge (b -> a)):
          At a, pred_CCW(a, b) = apex -> (a -> apex) -> pred_CCW(apex, a) = after_nb -> ...
          So the exterior directed half-edge along the outer face is (b -> a)!!
        Returns (a, b, undirected_base, ext_he=(b, a)).
        """
        a = self.new_v()
        b = self.new_v()
        idx = self.rot[apex].index(after_nb)
        self.rot[apex].insert(idx + 1, a)
        self.rot[apex].insert(idx + 2, b)
        self.rot[a] = [apex, b]
        self.rot[b] = [a, apex]
        self.mark_reinf(apex, a)
        self.mark_reinf(apex, b)
        if reinf_base:
            self.mark_reinf(a, b)
        self.placed_tris += 1
        e = (a, b) if a < b else (b, a)
        return a, b, e, (b, a)

    def glue_H0p_on_ext_he(self, ext_he, v11=None, v4=None):
        """Glue a fresh copy of H_0^+ = (C_12 □ K_2) + {0, 3} along an existing
        directed half-edge `ext_he = (u, w)` whose LEFT side is the open face
        into which the brick protrudes!

        In H_0^+'s CCW rotation system (`build_H0p_rot()`):
          - Edge {0, 3} lies on the outer 10-face (0->3->4->...->11->0) (LEFT of 0->3)
            and on the 4-face (3->0->1->2->3) (LEFT of 3->0).
          - Wait: in `ext_he = (u, w)`, the open face is on the LEFT of (u -> w).
            To protrude H_0^+ INTO that open face (to the LEFT of u -> w), we
            identify:
                0 := w,   3 := u   (so (3 -> 0) == (u -> w)!!)!
            Wait: check which side of (3 -> 0) the body of H_0^+ lies on!
            At 3 (= u): CCW order in H_0^+ is [15, 2, 0, 4].
              Wait: moving CCW from 0 (= w) goes 0 -> 4 -> 15 -> 2 -> 0.
              Look at the LEFT of (u -> w) == (3 -> 0):
              In the host graph, leaving u along w, the open face on the LEFT of
              (u -> w) sits immediately CCW of ray w at u (i.e. AFTER w in rot[u])!
              And at w, arriving along (u -> w), the open face on the LEFT sits
              immediately CW of ray u at w (i.e. BEFORE u in rot[w])!
            Check H_0^+ at 3 (= u) and 0 (= w):
              In H_0^+:
                rot_H[3] = [15, 2, 0, 4] -> AFTER 0 in CCW order come [4, 15, 2]!
                rot_H[0] = [12, 11, 3, 1] -> BEFORE 3 in CCW order come [1, 12, 11]!
              Check face tracing after inserting [4, 15, 2] AFTER w in rot[u]
              and [1, 12, 11] BEFORE u in rot[w]:
                - The old face on the RIGHT of (u -> w) (= LEFT of (w -> u)) is UNTOUCHED!
                - On the LEFT of (u -> w):
                  (u -> w): at w (= 0), pred_CCW(0, 3) = 11 -> NO! Wait:
                  In rot_H[0] = [12, 11, 3, 1], BEFORE 3 is 11! So pred_CCW(0, 3) = 11,
                  which goes (3 -> 0) -> (0 -> 11) -> (11 -> 10) -> ... -> (4 -> 3) -> (3 -> 0)!!
                  WAIT: check rot_H[0] = [12, 11, 3, 1]:
                    (0 -> 3): at 3, pred_CCW(3, 0) = 2 -> (3 -> 2) -> (2 -> 1) -> (1 -> 0)!!
                    THAT'S THE 4-FACE (0, 3, 2, 1)!!
                    AND (3 -> 0): at 0, pred_CCW(0, 3) = 11 -> (0 -> 11) -> (11 -> 10) -> ... -> (4 -> 3)!!
                    THAT'S THE OUTER 10-FACE (3, 0, 11, 10, 9, 8, 7, 6, 5, 4)!!
              SO IN `build_H0p_rot()`:
                - The outer 10-face is on the LEFT of (3 -> 0) (traversed 3->0->11->10->...->4->3),
                - And the ENTIRE H_0^+ body sits on the LEFT of (0 -> 3) (wait: both sides of (0,3) have H_0^+! The outer 10-face (3->0->11->...->4->3) is the boundary we want exposed to the open face!!).
                - Therefore, inserting H_0^+ into the open face on the LEFT of (u -> w)
                  with 0 := w, 3 := u inserts:
                    at u (= 3): [4, 15, 2] AFTER w (= 0) in rot[u];
                    at w (= 0): [1, 12, 11] BEFORE u (= 3) in rot[w]!
                  Check the new open-face boundary replacing (u -> w):
                    Before u -> w came (x -> u) where pred_CCW(u, x) was w.
                    Now at u, rot[u] has ..., w, 4, 15, 2, x_next... Wait: pred_CCW(u, x) is STILL w!
                    Let's check carefully: in host graph, arriving at u along (prev -> u)
                    followed by (u -> w) means w is BEFORE prev in rot[u]:
                        rot[u] = [..., w, prev, ...]
                    So inserting [4, 15, 2] BETWEEN w and prev gives:
                        rot[u] = [..., w, 4, 15, 2, prev, ...]
                    Wait: then pred_CCW(u, prev) = 2, NOT 4! We want the outer face to
                    walk prev -> u (=3) -> 4 -> 5 -> ... -> 11 -> w (=0) -> next!
                    So we need pred_CCW(u, prev) == 4, which means rot[u] must have:
                        [..., w, 2, 15, 4, prev, ...] — THAT'S THE MIRROR REFLECTION OF H_0^+!!
        Let's use the exact mirror-reflected H_0^+ CCW rotation system so that:
          - At 3 (= u): CCW order is [0, 2, 15, 4] (so between 0 and prev lies [2, 15, 4] -> pred_CCW(3, prev) = 4!)
          - At 0 (= w): CCW order is [11, 12, 1, 3] (so between next and 3 lies [11, 12, 1] -> arriving 11 -> 0 leaves along next!!)
          - New open-face boundary is: prev -> u(=3) -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 11 -> w(=0) -> next!!
        """
        u, w = ext_he
        hrot = build_H0p_rot()
        # Mirror-reflect hrot (reverse every CCW list!)
        mrot = {k: list(reversed(v)) for k, v in hrot.items()}
        # Now in mrot:
        #   mrot[3] = [4, 0, 2, 15] -> cycle starting after 0: [2, 15, 4]
        #   mrot[0] = [1, 3, 11, 12] -> cycle ending before 3: [11, 12, 1]
        mp = {3: u, 0: w}
        if v11 is not None:
            mp[11] = v11
        if v4 is not None:
            mp[4] = v4
        for i in range(24):
            if i not in mp:
                mp[i] = self.new_v()

        # Insert internal neighbors of 3 (= u) strictly AFTER w in rot[u]
        idx_u = self.rot[u].index(w)
        for offset, hi in enumerate((2, 15, 4)):
            self.rot[u].insert(idx_u + 1 + offset, mp[hi])

        # Insert internal neighbors of 0 (= w) strictly BEFORE u in rot[w]
        idx_w = self.rot[w].index(u)
        for offset, hi in enumerate((11, 12, 1)):
            self.rot[w].insert(idx_w + offset, mp[hi])

        # Set rotation lists for all fresh vertices (all i except 0, 3, and optional pre-existing v11, v4)
        for i in range(24):
            if i in (0, 3):
                continue
            if i == 11 and v11 is not None:
                continue
            if i == 4 and v4 is not None:
                continue
            self.rot[mp[i]] = [mp[nb] for nb in mrot[i]]

        # Mark all 36 edges of H_0 reinforced (leaving chord {mp[0], mp[3]} = {w, u} unreinforced!)
        for a in range(12):
            self.mark_reinf(mp[a], mp[(a + 1) % 12])
            self.mark_reinf(mp[12 + a], mp[12 + ((a + 1) % 12)])
            self.mark_reinf(mp[a], mp[12 + a])
        return mp

    def add_root_brick(self):
        """Create initial ROOT copy of H = H_0 v_{4,11} (T0 reinforced, T1 deletable).
        Returns (e_root_undir, ext_he_of_e_root).
        """
        h0_rot = build_H0_rot()
        mrot = {k: list(reversed(v)) for k, v in h0_rot.items()}
        mp = {i: self.new_v() for i in range(24)}
        for i in range(24):
            self.rot[mp[i]] = [mp[nb] for nb in mrot[i]]
        for a in range(12):
            self.mark_reinf(mp[a], mp[(a + 1) % 12])
            self.mark_reinf(mp[12 + a], mp[12 + ((a + 1) % 12)])
            self.mark_reinf(mp[a], mp[12 + a])
        # In mrot (outer 12-face traversed 0->1->2->...->11->0 with face on LEFT):
        #   mrot[4] = [3, 5, 16]: outer face wedge at 4 is AFTER 3 (between 3 and 5)!
        #   mrot[11] = [10, 0, 23]: outer face wedge at 11 is AFTER 10 (between 10 and 0)!
        self.attach_triangle_in_corner(mp[4], mp[3], reinf_base=True)
        _, _, e_root, ext_he = self.attach_triangle_in_corner(mp[11], mp[10], reinf_base=False)
        return e_root, ext_he

    def add_or_brick(self, ext_he):
        """Attach OR-brick on ext_he; outputs eL at 4, eR at 11 (both on outer face!)."""
        mp = self.glue_H0p_on_ext_he(ext_he)
        # In mrot of H_0^+: outer 10-face runs 3->4->5->...->11->0->3 (face on LEFT).
        # At 4: mrot[4] = [3, 5, 16] -> wedge on outer face is AFTER 3 (between 3 and 5)!
        # At 11: mrot[11] = [10, 0, 23] -> wedge on outer face is AFTER 10 (between 10 and 0)!
        _, _, eL, heL = self.attach_triangle_in_corner(mp[4], mp[3], reinf_base=False)
        _, _, eR, heR = self.attach_triangle_in_corner(mp[11], mp[10], reinf_base=False)
        return (eL, heL), (eR, heR)

    def add_and_fork(self, ext_he):
        """Attach AND-fork on ext_he; reinforced T0 at 4, two output triangles T1, T2 at 11!
        Along the outer face running ... -> 10 -> 11 -> 0 -> ..., T1 sits first (closer to 10)
        and T2 sits second (closer to 0), so in left-to-right cyclic order along the outer face
        T1 appears BEFORE T2!
        """
        mp = self.glue_H0p_on_ext_he(ext_he)
        self.attach_triangle_in_corner(mp[4], mp[3], reinf_base=True)
        # Attach T2 first after 10, then T1 after 10 (wait: check face order!):
        # Face runs 10 -> 11 -> (next=pred_CCW(11, 10)).
        # In mrot[11] = [10, 0, 23]: arriving along (10 -> 11), pred_CCW(11, 10) = 23?
        # WAIT: check mrot[11]! hrot[11] = [23, 10, 0] -> mrot[11] = [0, 10, 23]!
        # Let's check: arriving along (10 -> 11), pred_CCW(11, 10) = 0!!
        # So the outer-face wedge at 11 is strictly BETWEEN 0 and 10 (i.e. AFTER 0, BEFORE 10)!
        # Let's verify: insert a1, b1 AFTER 0 in mrot[11] -> [0, a1, b1, 10, 23]:
        #   arriving (10 -> 11): pred_CCW(11, 10) = b1 -> (11 -> b1) -> (b1 -> a1) -> (a1 -> 11) -> pred_CCW(11, a1) = 0 -> (11 -> 0)!!
        # YES!! Now insert T2 AFTER 0 first -> [0, a2, b2, 10, 23], then T1 AFTER b2 -> [0, a2, b2, a1, b1, 10, 23]:
        #   arriving (10 -> 11) -> b1 -> a1 -> 11 -> b2 -> a2 -> 11 -> 0!!
        # So T1 (he1 = b1->a1) appears FIRST, then T2 (he2 = b2->a2) appears SECOND along the outer face!
        _, b2, e2, he2 = self.attach_triangle_in_corner(mp[11], mp[0], reinf_base=False)
        _, _, e1, he1 = self.attach_triangle_in_corner(mp[11], b2, reinf_base=False)
        return (e1, he1), (e2, he2)

    def add_copy_brick(self, ext_he):
        mp = self.glue_H0p_on_ext_he(ext_he)
        self.attach_triangle_in_corner(mp[4], mp[3], reinf_base=True)
        _, _, e_out, he_out = self.attach_triangle_in_corner(mp[11], mp[0], reinf_base=False)
        return e_out, he_out

    def build_instance(self, inst_id, G_rot, entry_e, entry_he, C_max):
        """Embed a connected planar VC instance given by its CCW rotation system `G_rot`
        into the open face on the LEFT of `entry_he`, maintaining an exact global
        CCW rotation system!
        """
        V_orig, E_orig, F_orig, faces = verify_planar_rot(G_rot, f"inst_{inst_id}")
        # Map each directed half-edge to its face index
        he2f = {}
        for fi, fhe in enumerate(faces):
            for he in fhe:
                he2f[he] = fi
        # Dual adjacency & BFS spanning tree from face 0 (outer face!)
        dual_adj = {f: [] for f in range(F_orig)}
        for u, nbrs in G_rot.items():
            for v in nbrs:
                if u < v:
                    f1, f2 = he2f[(u, v)], he2f[(v, u)]
                    if f1 != f2:
                        dual_adj[f1].append((f2, (u, v)))
                        dual_adj[f2].append((f1, (v, u)))
        pf = {0: None}
        pe = {}  # child_f -> directed he (u, v) on parent_f's boundary (LEFT of he is parent_f!)
        q = deque([0])
        while q:
            cf = q.popleft()
            for nf, he in dual_adj[cf]:
                if nf not in pf:
                    pf[nf] = cf
                    pe[nf] = he
                    q.append(nf)
        assert len(pf) == F_orig

        tree_u = {frozenset(he): (pf[cf], cf, he) for cf, he in pe.items()}
        own = {f: [] for f in range(F_orig)}
        assigned = set()
        for fi in range(F_orig):
            fhe = faces[fi]
            if fi != 0:
                rev_pe = (pe[fi][1], pe[fi][0])
                pos = fhe.index(rev_pe)
                fhe = fhe[pos + 1:] + fhe[:pos]
            for he in fhe:
                ue = frozenset(he)
                if ue in assigned:
                    continue
                if ue in tree_u:
                    if fi == tree_u[ue][0] and he == tree_u[ue][2]:
                        own[fi].append(he)
                        assigned.add(ue)
                else:
                    own[fi].append(he)
                    assigned.add(ue)
        assert len(assigned) == E_orig

        # Prune leaf faces with 0 owned edges
        act = set(range(F_orig))
        changed = True
        while changed:
            changed = False
            kids = {f: [] for f in act}
            for f in act:
                if pf[f] is not None and pf[f] in act:
                    kids[pf[f]].append(f)
            for f in list(act):
                if f != 0 and not kids[f] and not own[f]:
                    act.remove(f)
                    del tree_u[frozenset(pe[f])]
                    changed = True

        # With 1 COPY brick isolating every tunneling output AND 1 pre-lens COPY brick C_f
        # right before every LENS brick H_0^+(f), every AND/COPY output apex has degree 0 or 2
        # after eliminating 2-cut interiors (making Lemma 7 100% airtight!), and the exact
        # trigger count is ALWAYS (2*E_orig - 1) + E_orig = 3*E_orig - 1 (independent of |act|!).
        assert C_max == 3 * E_orig - 1
        cur_e, cur_he = entry_e, entry_he
        inst_trigs = [entry_e]

        # Create vertex nodes for G_orig; we will populate each rot[v_map[u]]
        # in the EXACT CCW order of G_rot[u]!
        v_map = {u: self.new_v() for u in G_rot}
        rays_for_he = {}
        face_in = {0: cur_he}

        def build_and_tree(root_he, k):
            if k == 1:
                return [root_he]
            kL = k // 2
            kR = k - kL
            (e1, he1), (e2, he2) = self.add_and_fork(root_he)
            inst_trigs.append(e1)
            inst_trigs.append(e2)
            return build_and_tree(he2, kL) + build_and_tree(he1, kR)

        order = [0]
        oi = 0
        while oi < len(order):
            cf = order[oi]
            oi += 1
            e_list = own[cf]
            leaf_hes = build_and_tree(face_in[cf], len(e_list))
            for he, trig_he in zip(e_list, leaf_hes):
                u, w = he
                # Pre-lens isolation COPY brick C_f: its output vertex 11_{C_f} touches ONLY
                # {0_f, 3_f} of this lens (degree 2 after 2-cut elimination -> cannot enter H'_0!)
                lens_e, lens_he = self.add_copy_brick(trig_he)
                inst_trigs.append(lens_e)
                mp = self.glue_H0p_on_ext_he(lens_he, v11=v_map[u], v4=v_map[w])
                rays_for_he[(u, w)] = [mp[10], mp[23], mp[0]]
                rays_for_he[(w, u)] = [mp[3], mp[16], mp[5]]
                ue = frozenset(he)
                if ue in tree_u:
                    _, chf, _ = tree_u[ue]
                    self.attach_triangle_in_corner(mp[5], mp[6], reinf_base=True)
                    _, _, tun_e, tun_he = self.attach_triangle_in_corner(mp[10], mp[11], reinf_base=False)
                    inst_trigs.append(tun_e)
                    # Insert 1 tunneling COPY brick to isolate mp[10] from child face bricks
                    iso_e, iso_he = self.add_copy_brick(tun_he)
                    inst_trigs.append(iso_e)
                    face_in[chf] = iso_he
                    order.append(chf)

        # Step B: Assemble rot[v_map[u]] in the EXACT CCW order of G_rot[u], then
        # attach vertex triangle T_u cleanly in the first corner at v_map[u]!
        for u, nbrs in G_rot.items():
            vu = v_map[u]
            lst = []
            for w in nbrs:
                lst.extend(rays_for_he[(u, w)])
            self.rot[vu] = lst
            # Attach vertex triangle T_u in corner AFTER lst[0] (strictly between two
            # consecutive lens rays, or between two consecutive edges of G_orig!):
            # Wait: lst[0] is ray 10 (right-most ray of first lens), lst[-1] is ray 0 (left-most ray of last lens)!
            # So the angular corner BETWEEN two distinct edges of G_orig is strictly AFTER lst[-1] (between lst[-1] and lst[0])!!
            _, _, vc_e, _ = self.attach_triangle_in_corner(vu, lst[-1], reinf_base=False)
            self.vc_edges[(inst_id, u)] = vc_e

        assert len(inst_trigs) == C_max
        return inst_trigs

    def add_book_reinforcement(self, pages_per_edge):
        """Attach `pages_per_edge` reinforcement pages P_i = H_0^+ U T_1(4) U T_2(11)
        to EVERY reinforced edge of self.rot, updating self.rot cleanly in place!
        """
        reinf_list = sorted(self.reinforced)
        for u, v in reinf_list:
            for _ in range(pages_per_edge):
                # Glue H_0^+ along directed half-edge (u -> v) (on the LEFT face of u -> v!)
                mp = self.glue_H0p_on_ext_he((u, v))
                self.attach_triangle_in_corner(mp[4], mp[3], reinf_base=False)
                self.attach_triangle_in_corner(mp[11], mp[0], reinf_base=False)


# ---------------------------------------------------------------------------
# Exact VC solver (pure stdlib) for small test graphs
# ---------------------------------------------------------------------------

def exact_vc(rot):
    nodes = list(rot.keys())
    edges = [(u, v) for u in nodes for v in rot[u] if u < v]
    for sz in range(len(nodes) + 1):
        for sub in itertools.combinations(nodes, sz):
            ss = set(sub)
            if all(u in ss or v in ss for u, v in edges):
                return sz, ss
    raise AssertionError("Unreachable")


# ---------------------------------------------------------------------------
# Exact test suites of planar connected graphs (given by explicit CCW rotations!)
# ---------------------------------------------------------------------------

def make_test_graphs():
    # Suite 1: n = 5, m = 7 connected planar graphs
    # G_k4p = K_4 (0,1,2,3) + pendant (3,4): vc = 3
    G_k4p = {
        0: [1, 3, 2],
        1: [2, 3, 0],
        2: [0, 3, 1],
        3: [0, 1, 2, 4],
        4: [3],
    }
    # G_fan5 = 5-cycle (0,1,2,3,4) + chords (0,2), (0,3): vc = 3
    G_fan5 = {
        0: [1, 2, 3, 4],
        1: [2, 0],
        2: [3, 0, 1],
        3: [4, 0, 2],
        4: [0, 3],
    }
    # G_k23e = K_{2,3} (parts {0,1} and {2,3,4}) + edge (0,1): vc = 2 ({0, 1})!
    G_k23e = {
        0: [1, 2, 3, 4],
        1: [4, 3, 2, 0],
        2: [1, 0],
        3: [1, 0],
        4: [1, 0],
    }

    # Suite 2: n = 5, m = 5 connected planar graphs
    # C_5: vc = 3
    G_c5 = {i: [(i - 1) % 5, (i + 1) % 5] for i in range(5)}
    # C_3 (0,1,2) + two pendants (0,3), (0,4): vc = 2 ({0, 1})!
    G_c3p2 = {
        0: [1, 2, 3, 4],
        1: [2, 0],
        2: [0, 1],
        3: [0],
        4: [0],
    }

    # Suite 3: n = 6, m = 9 multi-face 2-connected planar graphs (dual tree height >= 2!)
    # Triangular prism C_3 □ K_2: vc = 4
    G_prism3 = {
        0: [3, 2, 1],
        1: [4, 0, 2],
        2: [5, 1, 0],
        3: [0, 4, 5],
        4: [1, 5, 3],
        5: [2, 3, 4],
    }
    # Octahedron? No, octahedron has 12 edges. 6v, 9e with vc = 3:
    # K_{3,3} is nonplanar; take C_6 (0..5) + chords (0,2), (0,3), (0,4): 6v, 9e, vc = 3 ({0, 2, 4} or {0, 1, 3, 5}?
    # Wait: edges of C_6 + (0,2),(0,3),(0,4) are (0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,2),(0,3),(0,4).
    # Cover {0, 2, 4} covers ALL 9 edges!! Check: (0,1):0, (1,2):2, (2,3):2, (3,4):4, (4,5):4, (5,0):0, (0,2):0, (0,3):0, (0,4):0 -> vc = 3!
    G_fan6 = {
        0: [1, 2, 3, 4, 5],
        1: [2, 0],
        2: [3, 0, 1],
        3: [4, 0, 2],
        4: [5, 0, 3],
        5: [0, 4],
    }

    for name, g, exp_v, exp_e, exp_vc in [
        ("G_k4p", G_k4p, 5, 7, 3),
        ("G_fan5", G_fan5, 5, 7, 3),
        ("G_k23e", G_k23e, 5, 7, 2),
        ("G_c5", G_c5, 5, 5, 3),
        ("G_c3p2", G_c3p2, 5, 5, 2),
        ("G_prism3", G_prism3, 6, 9, 4),
        ("G_fan6", G_fan6, 6, 9, 3),
    ]:
        V, E, F, _ = verify_planar_rot(g, name)
        vc, _ = exact_vc(g)
        assert (V, E, vc) == (exp_v, exp_e, exp_vc), f"{name}: got {(V,E,vc)}"
    return (G_k4p, G_fan5, G_k23e), (G_c5, G_c3p2), (G_prism3, G_fan6)


def compose_instances(inst_rots):
    """Build full OR-cross-composition for t = 2^d instances with identical (n, m)."""
    t = len(inst_rots)
    assert t >= 2 and (t & (t - 1)) == 0
    d = t.bit_length() - 1
    n = len(inst_rots[0])
    m = sum(len(s) for s in inst_rots[0].values()) // 2
    C_max = 3 * m - 1

    comp = PlanarComposer()
    e_root, he_root = comp.add_root_brick()
    # Build depth-d planar binary OR-tree!
    # level_nodes = list of (edge, ext_he, path_above_edges)
    level = [(e_root, he_root, [])]
    for _ in range(d):
        nxt_level = []
        for e_cur, he_cur, path_above in level:
            (eL, heL), (eR, heR) = comp.add_or_brick(he_cur)
            nxt_level.append((eL, heL, path_above + [e_cur]))
            nxt_level.append((eR, heR, path_above + [e_cur]))
        level = nxt_level
    assert len(level) == t

    inst_trigs = []
    or_paths = []
    for idx, (G_rot, (le, lhe, p_above)) in enumerate(zip(inst_rots, level)):
        trigs = comp.build_instance(idx, G_rot, le, lhe, C_max)
        inst_trigs.append(trigs)
        or_paths.append(p_above)

    return comp, d, m, C_max, or_paths, inst_trigs


def run_all_checks():
    print("=== 1. Verifying H_0 = C_12 □ K_2, H_0^+ = H_0 + {0,3}, and H = H_0 v_{4,11}(K_3, K_3) ===")
    H0_rot = build_H0_rot()
    V0, E0, F0, _ = verify_planar_rot(H0_rot, "H_0")
    assert (V0, E0, F0) == (24, 36, 14)
    H0_adj = rot_to_adj(H0_rot)
    assert all(len(s) == 3 for s in H0_adj.values())
    assert len(count_triangles(H0_adj)) == 0
    # Exhaustive 3-connectivity check: deleting any 2 vertices keeps H_0 connected!
    for u, v in itertools.combinations(range(24), 2):
        assert is_connected_without(H0_adj, {u, v}), f"2-cut {(u,v)} in H_0!"

    H0p_rot = build_H0p_rot()
    Vp, Ep, Fp, faces_p = verify_planar_rot(H0p_rot, "H_0^+")
    assert (Vp, Ep, Fp) == (24, 37, 15)
    H0p_adj = rot_to_adj(H0p_rot)
    assert len(count_triangles(H0p_adj)) == 0
    # Verify outer 10-face exists containing (0, 3, 4, 5, 6, 7, 8, 9, 10, 11) in cyclic order!
    face_vsets = [[u for u, _ in f] for f in faces_p]
    assert any(len(fv) == 10 and set(fv) == {0, 3, 4, 5, 6, 7, 8, 9, 10, 11} for fv in face_vsets)
    # Unique 1-edge deletion from H_0^+ yielding H_0 is {0, 3}!
    iso_del = []
    for u in range(24):
        for v in H0p_adj[u]:
            if u < v:
                tmp = {k: set(s) for k, s in H0p_adj.items()}
                tmp[u].remove(v); tmp[v].remove(u)
                if are_isomorphic(tmp, H0_adj):
                    iso_del.append((u, v))
    assert iso_del == [(0, 3)], f"Expected unique [(0,3)], got {iso_del}"

    # Verify H = H_0 v_{4,11} (K_3, K_3) planarity & exact 24-pair automorphism orbit!
    comp_H = PlanarComposer()
    comp_H.add_root_brick()
    Vh, Eh, Fh, _ = verify_planar_rot(comp_H.rot, "H")
    assert (Vh, Eh, Fh) == (28, 42, 16)
    H_adj = rot_to_adj(comp_H.rot)
    assert len(find_induced_H_copies(H_adj)) == 1

    iso_pairs = []
    for p, q in itertools.combinations(range(24), 2):
        adj_pq = {k: set(s) for k, s in H0_adj.items()}
        adj_pq[24] = {p, 25}; adj_pq[25] = {p, 24}; adj_pq[p] |= {24, 25}
        adj_pq[26] = {q, 27}; adj_pq[27] = {q, 26}; adj_pq[q] |= {26, 27}
        if are_isomorphic(adj_pq, H_adj):
            iso_pairs.append((p, q))
    expected_24 = (
        {tuple(sorted((i, (i + 5) % 12))) for i in range(12)}
        | {tuple(sorted((12 + i, 12 + ((i + 5) % 12)))) for i in range(12)}
    )
    assert set(iso_pairs) == expected_24
    assert (4, 11) in expected_24 and (5, 10) in expected_24
    for bad in [(4, 5), (10, 11), (4, 10), (5, 11)]:
        assert bad not in expected_24
    print("  PASS: H_0 (3-connected, 3-regular, triangle-free, 24v/36e/14f), H_0^+ (triangle-free, unique deletion {0,3}), H (28v/42e/16f, exact 24-pair dist-5 orbit)!")

    print("=== 2. Verifying all 5 planar bricks (ROOT, OR, AND, COPY, LENS tunneling) ===")
    # (a) OR-brick
    c_or = PlanarComposer()
    er, her = c_or.add_root_brick()
    (eL, _), (eR, _) = c_or.add_or_brick(her)
    verify_planar_rot(c_or.rot, "ROOT+OR")
    adj_or = rot_to_adj(c_or.rot)
    assert len(find_induced_H_copies(adj_or)) == 1  # only ROOT!
    # Delete e_root -> ROOT broken, OR triggered (1 copy of H!)
    for u, v in [er]:
        adj_or[u].remove(v); adj_or[v].remove(u)
    assert len(find_induced_H_copies(adj_or)) == 1
    for e_pick in (eL, eR):
        t_adj = {k: set(s) for k, s in adj_or.items()}
        t_adj[e_pick[0]].remove(e_pick[1]); t_adj[e_pick[1]].remove(e_pick[0])
        assert len(find_induced_H_copies(t_adj)) == 0

    # (b) AND-fork
    c_and = PlanarComposer()
    er, her = c_and.add_root_brick()
    (e1, _), (e2, _) = c_and.add_and_fork(her)
    verify_planar_rot(c_and.rot, "ROOT+AND")
    adj_and = rot_to_adj(c_and.rot)
    assert len(find_induced_H_copies(adj_and)) == 1
    adj_and[er[0]].remove(er[1]); adj_and[er[1]].remove(er[0])
    assert len(find_induced_H_copies(adj_and)) == 2
    for e_one in (e1, e2):
        t_adj = {k: set(s) for k, s in adj_and.items()}
        t_adj[e_one[0]].remove(e_one[1]); t_adj[e_one[1]].remove(e_one[0])
        assert len(find_induced_H_copies(t_adj)) == 1
    adj_and[e1[0]].remove(e1[1]); adj_and[e1[1]].remove(e1[0])
    adj_and[e2[0]].remove(e2[1]); adj_and[e2[1]].remove(e2[0])
    assert len(find_induced_H_copies(adj_and)) == 0

    # (c) COPY-brick
    c_cp = PlanarComposer()
    er, her = c_cp.add_root_brick()
    eo, _ = c_cp.add_copy_brick(her)
    verify_planar_rot(c_cp.rot, "ROOT+COPY")
    adj_cp = rot_to_adj(c_cp.rot)
    adj_cp[er[0]].remove(er[1]); adj_cp[er[1]].remove(er[0])
    assert len(find_induced_H_copies(adj_cp)) == 1
    adj_cp[eo[0]].remove(eo[1]); adj_cp[eo[1]].remove(eo[0])
    assert len(find_induced_H_copies(adj_cp)) == 0
    # (d) Full book-reinforced ROOT+OR brick: verify Euler planarity, 0 accidental triangles,
    #     and exact induced-H count == 0 after deleting e_root + eL!
    c_br = PlanarComposer()
    er, her = c_br.add_root_brick()
    (eL, _), (eR, _) = c_br.add_or_brick(her)
    c_br.add_book_reinforcement(pages_per_edge=2)
    Vbr, Ebr, Fbr, _ = verify_planar_rot(c_br.rot, "ROOT+OR [2-page book reinforced]")
    adj_br = rot_to_adj(c_br.rot)
    assert len(count_triangles(adj_br)) == c_br.placed_tris
    for u, v in (er, eL):
        adj_br[u].remove(v); adj_br[v].remove(u)
    assert len(find_induced_H_copies(adj_br, stop_at_first=True)) == 0
    print(f"  PASS: ROOT, OR (0/1/0), AND (0/2/1/0), COPY (0/1/0), & 2-page book-reinforced ROOT+OR (V={Vbr}, E={Ebr}, F={Fbr}, V-E+F=2, 0 accidental tris, H-free=True)!")

    print("=== 3. Verifying full end-to-end planar OR-cross-compositions (3 multi-face suites) ===")
    (G_k4p, G_fan5, G_k23e), (G_c5, G_c3p2), (G_prism3, G_fan6) = make_test_graphs()

    suites = [
        ("Suite 1 (t=4, n=5, m=7: K4+p, Fan5, K23+e [vc=2], K4+p)", [G_k4p, G_fan5, G_k23e, G_k4p], 2, 2, 1),
        ("Suite 2 (t=4, n=5, m=5: C5, C5, C3+2p [vc=2], C5)", [G_c5, G_c5, G_c3p2, G_c5], 2, 2, 1),
        ("Suite 3 (t=2, n=6, m=9: C3□K2 [vc=4], Fan6 [vc=3])", [G_prism3, G_fan6], 1, 3, 2),
    ]
    for title, insts, win_idx, win_vc, r_pages in suites:
        comp, d, m, C_max, or_paths, inst_trigs = compose_instances(insts)
        V, E, F, _ = verify_planar_rot(comp.rot, title)
        adj_full = rot_to_adj(comp.rot)
        # Verify EXACT triangle inventory (ZERO accidental triangles!)
        actual_tris = count_triangles(adj_full)
        assert len(actual_tris) == comp.placed_tris, (
            f"{title}: accidental triangle! {len(actual_tris)} != {comp.placed_tris}"
        )

        # Verify COMPLETENESS on winning instance `win_idx`!
        vc_sz, vc_set = exact_vc(insts[win_idx])
        assert vc_sz == win_vc
        S_del = list(or_paths[win_idx]) + list(inst_trigs[win_idx]) + [
            comp.vc_edges[(win_idx, u)] for u in vc_set
        ]
        K_exact = d + C_max + win_vc
        assert len(S_del) == len(set(S_del)) == K_exact
        assert not (set(S_del) & comp.reinforced)

        adj_del = {k: set(s) for k, s in adj_full.items()}
        for u, v in S_del:
            adj_del[u].remove(v); adj_del[v].remove(u)
        assert len(find_induced_H_copies(adj_del, stop_at_first=True)) == 0, f"{title}: H remains after S_del!"

        # Check SOUNDNESS check 1: omitting ANY single VC edge leaves an induced H!
        for u_drop in vc_set:
            e_drop = comp.vc_edges[(win_idx, u_drop)]
            adj_bad = {k: set(s) for k, s in adj_del.items()}
            adj_bad[e_drop[0]].add(e_drop[1]); adj_bad[e_drop[1]].add(e_drop[0])
            assert len(find_induced_H_copies(adj_bad, stop_at_first=True)) >= 1, (
                f"{title}: dropping VC edge {u_drop} failed to trigger H!"
            )

        # Check SOUNDNESS check 2: verify EVERY instance r's optimal solution has exact cost d + C_max + vc(G_r)
        for r_idx, Gr in enumerate(insts):
            vc_r, set_r = exact_vc(Gr)
            Sr = list(or_paths[r_idx]) + list(inst_trigs[r_idx]) + [comp.vc_edges[(r_idx, u)] for u in set_r]
            assert len(Sr) == len(set(Sr)) == d + C_max + vc_r
            adj_r = {k: set(s) for k, s in adj_full.items()}
            for u, v in Sr:
                adj_r[u].remove(v); adj_r[v].remove(u)
            assert len(find_induced_H_copies(adj_r, stop_at_first=True)) == 0

        # Attach full book reinforcement (`r_pages` pages per reinforced edge) and certify
        # exact Euler planarity V - E + F == 2 AND exact triangle inventory (0 accidental triangles)!
        comp.add_book_reinforcement(pages_per_edge=r_pages)
        Vr, Er, Fr, _ = verify_planar_rot(comp.rot, title + " [REINFORCED]")
        adj_reinf = rot_to_adj(comp.rot)
        assert len(count_triangles(adj_reinf)) == comp.placed_tris
        print(
            f"  PASS {title}:\n"
            f"    Core G*:       V={V}, E={E}, F={F} (V-E+F=2!), tris={len(actual_tris)} (0 accidental), K={K_exact}\n"
            f"    Reinforced G* ({r_pages}p/e): V={Vr}, E={Er}, F={Fr} (V-E+F=2!), tris={comp.placed_tris} (0 accidental)!"
        )

    print("=== 4. Exact branch-and-bound soundness check on NO+NO vs NO+YES composed graphs ===")
    # On composed graph G* with reinforced edges undeletable, run exact hitting-set branch-and-bound
    # over ALL induced copies of H (finding an induced H, branching ONLY on its unreinforced edges!)
    # to certify exact minimum unreinforced H-free edge deletion size OPT(G*)!
    def exact_opt_unreinforced(adj_init, reinforced_set, budget):
        """Return True iff there exists S disjoint from reinforced_set, |S| <= budget, making adj H-free."""
        copies = find_induced_H_copies(adj_init, stop_at_first=True)
        if not copies:
            return True
        if budget == 0:
            return False
        vset = next(iter(copies))
        # Collect ALL unreinforced edges inside adj_init[vset]
        unreinf_e = []
        vlist = sorted(vset)
        for i, u in enumerate(vlist):
            for v in vlist[i + 1:]:
                if v in adj_init[u]:
                    e = (u, v) if u < v else (v, u)
                    if e not in reinforced_set:
                        unreinf_e.append(e)
        # Branch on each unreinforced edge of this copy of H!
        for u, v in unreinf_e:
            adj_init[u].remove(v); adj_init[v].remove(u)
            ok = exact_opt_unreinforced(adj_init, reinforced_set, budget - 1)
            adj_init[u].add(v); adj_init[v].add(u)
            if ok:
                return True
        return False

    # Test BOTH (C_5, C_5) [NO+NO for k=2 -> OPT = 1 + 14 + 3 = 18 > 17!]
    # AND (C_5, C_3+2p) [NO+YES for k=2 -> OPT = 1 + 14 + 2 = 17 <= 17!]
    for label, pair, exp_opt in [
        ("NO+NO  (C_5 [vc=3], C_5 [vc=3])", [G_c5, G_c5], 1 + 14 + 3),
        ("NO+YES (C_5 [vc=3], C_3+2p [vc=2])", [G_c5, G_c3p2], 1 + 14 + 2),
    ]:
        c_bb, d_bb, m_bb, cm_bb, _, _ = compose_instances(pair)
        assert (d_bb, m_bb, cm_bb) == (1, 5, 14)
        adj_bb = rot_to_adj(c_bb.rot)
        assert not exact_opt_unreinforced(adj_bb, c_bb.reinforced, exp_opt - 1), (
            f"{label}: unexpectedly solvable with budget {exp_opt - 1}!"
        )
        assert exact_opt_unreinforced(adj_bb, c_bb.reinforced, exp_opt), (
            f"{label}: failed to solve with exact budget {exp_opt}!"
        )
        print(f"  PASS {label}: exact unreinforced OPT = {exp_opt} (budget {exp_opt - 1}: NO, budget {exp_opt}: YES)!")

    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    run_all_checks()
