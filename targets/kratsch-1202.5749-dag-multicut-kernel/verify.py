"""Pure exact-integer, zero-float verification suite for PROOF.md (arXiv:1202.5749v1).

Verifies all components of Theorem 1 (Set Cover(|U|) -> Skew Multicut / DAG Multicut PPT),
Corollary 1 (no polynomial compression unless NP <= coNP/poly; WK[1]-hardness / no poly
Turing kernel), and Corollary 2 (simple-DAG arc-deletion variant):

  Suite 1: Acyclic DAG selector H_h (h in {0, 1, 2, 3, 4}):
           - Explicit topological ordering, exact vertex/arc counts, pairwise vertex-disjoint
             terminals, indeg(s)=0, outdeg(t)=0, zero direct terminal-to-terminal arcs,
             and exact packing of 4h pairwise vertex-disjoint terminal paths disjoint from V(T).
           - Zero-assumption exhaustive enumeration over ALL 562 non-terminal vertex subsets
             of size <= 4 for h=1 (proving OPT = 4 and every size-4 DAG multicut avoids V(T),
             satisfies Observation 1, leaves >= 1 leaf reachable from r, and is a Skew Multicut).
           - Exhaustive enumeration over all 1,536 path-hitting size-8 cuts for h=2.
           - Full Skew Multicut + unique-leaf reachability check of X_w for every leaf w of
             h in {0, 1, 2, 3, 4}.
  Suite 2: End-to-end exact Set Cover <-> DAG Multicut <-> Skew Multicut equivalence on 19
           diverse YES/NO instances (all 4 boundary cases U=empty, ell=0, F=empty, ell>n;
           h=0; ell=1; duplicates in F; non-power-of-two |F|; repeated-set covers; near-miss
           NO instances) using a completely generic, zero-assumption black-box exact
           branch-and-bound vertex-multicut solver.
  Suite 3: Larger scaling & full Skew Multicut verification (n in {4, 5, 6}, h in {3, 4},
           ell in {3, 4}, verifying > 5,000 skew pairs, exact vertex formula, parameter
           bounds p <= 5n^2 and d <= 6n^2 + 2n + 1, and cover extraction).
  Suite 4: Simple-DAG arc-deletion variant (Corollary 2): explicit vertex splitting with
           p + 1 length-2 paths per arc, verifying zero parallel arcs, explicit topological
           order, p arc-disjoint terminal paths, lifted Skew Multicut on YES instances, and
           generic black-box exact arc-multicut solver equivalence on YES & NO instances.
"""

from collections import deque
from itertools import combinations, product
import time


# =============================================================================
# Core Graph & Exact Reduction Construction (Section 3 of PROOF.md)
# =============================================================================


def build_selector(h, tag=0):
    """Build acyclic DAG selector H_h with explicit topological order and 4h-path packing."""
    V = []
    adj = {}

    def add_v(v):
        if v not in adj:
            V.append(v)
            adj[v] = []

    def add_e(u, v):
        add_v(u)
        add_v(v)
        if v not in adj[u]:
            adj[u].append(v)

    for d in range(h + 1):
        for i in range(1, (1 << d) + 1):
            add_v(("T", tag, d, i))

    terminals = set()
    forced_paths = []
    pairs_ordered = []

    for d in range(h):
        M = 1 << d
        sa, ta = ("s_a", tag, d), ("t_a", tag, d)
        sap, tzp = ("s_ap", tag, d), ("t_zp", tag, d)
        s0, t0 = ("s_0", tag, d), ("t_0", tag, d)
        s1, t1 = ("s_1", tag, d), ("t_1", tag, d)
        sz, tz = ("s_z", tag, d), ("t_z", tag, d)
        terminals.update([sa, ta, sap, tzp, s0, t0, s1, t1, sz, tz])

        # Path P_a and coupling source s'_a -> a_0
        add_e(sa, ("a", tag, d, 0))
        add_e(sap, ("a", tag, d, 0))
        pa_path = [sa] + [("a", tag, d, i) for i in range(M + 1)] + [ta]
        for i in range(1, M + 1):
            add_e(("a", tag, d, i - 1), ("a", tag, d, i))
        add_e(("a", tag, d, M), ta)
        forced_paths.append(pa_path)

        # Paths P_0 and P_1
        for b, sb, tb in ((0, s0, t0), (1, s1, t1)):
            add_e(sb, ("u", tag, d, b, 1))
            pb_path = [sb]
            for i in range(1, M + 1):
                u_v = ("u", tag, d, b, i)
                v_v = ("v", tag, d, b, i)
                pb_path.extend([u_v, v_v])
                add_e(u_v, v_v)
                if i < M:
                    add_e(v_v, ("u", tag, d, b, i + 1))
            add_e(("v", tag, d, b, M), tb)
            pb_path.append(tb)
            forced_paths.append(pb_path)

        # Path P_z
        add_e(sz, ("z", tag, d, 0))
        add_e(("z", tag, d, 0), ("z", tag, d, 1))
        add_e(("z", tag, d, 1), tz)
        forced_paths.append([sz, ("z", tag, d, 0), ("z", tag, d, 1), tz])

        # Strictly forward cross-arcs & coupling sink
        for i in range(1, M + 1):
            add_e(("a", tag, d, i - 1), ("v", tag, d, 0, i))
            add_e(("a", tag, d, i - 1), ("v", tag, d, 1, i))
        add_e(("v", tag, d, 0, M), ("z", tag, d, 0))
        add_e(("v", tag, d, 1, M), ("z", tag, d, 1))
        add_e(("z", tag, d, 0), tzp)
        add_e(("z", tag, d, 1), tzp)

        # Tree attachments
        for i in range(1, M + 1):
            p_node = ("T", tag, d, i)
            c0 = ("T", tag, d + 1, 2 * i - 1)
            c1 = ("T", tag, d + 1, 2 * i)
            add_e(p_node, ("a", tag, d, i))
            add_e(p_node, ("u", tag, d, 0, i))
            add_e(p_node, ("u", tag, d, 1, i))
            add_e(("a", tag, d, i), c0)
            add_e(("u", tag, d, 0, i), c0)
            add_e(("a", tag, d, i), c1)
            add_e(("u", tag, d, 1, i), c1)

    # Skew order for single selector: decreasing depth d = h-1 .. 0
    for d in range(h - 1, -1, -1):
        pairs_ordered.append((f"p0({tag},{d})", ("s_0", tag, d), ("t_0", tag, d)))
        pairs_ordered.append((f"p1({tag},{d})", ("s_1", tag, d), ("t_1", tag, d)))
        pairs_ordered.append((f"coup({tag},{d})", ("s_ap", tag, d), ("t_zp", tag, d)))
        pairs_ordered.append((f"pa({tag},{d})", ("s_a", tag, d), ("t_a", tag, d)))
        pairs_ordered.append((f"pz({tag},{d})", ("s_z", tag, d), ("t_z", tag, d)))

    # Explicit topological order from Section 3.2
    topo = []
    for d in range(h):
        M = 1 << d
        for i in range(1, M + 1):
            topo.append(("T", tag, d, i))
        topo.extend([
            ("s_a", tag, d), ("s_ap", tag, d), ("s_0", tag, d),
            ("s_1", tag, d), ("s_z", tag, d),
        ])
        topo.append(("a", tag, d, 0))
        for i in range(1, M + 1):
            topo.extend([
                ("u", tag, d, 0, i), ("u", tag, d, 1, i),
                ("v", tag, d, 0, i), ("v", tag, d, 1, i),
                ("a", tag, d, i),
            ])
        topo.extend([("z", tag, d, 0), ("z", tag, d, 1)])
        topo.extend([
            ("t_a", tag, d), ("t_0", tag, d), ("t_1", tag, d),
            ("t_z", tag, d), ("t_zp", tag, d),
        ])
    for i in range(1, (1 << h) + 1):
        topo.append(("T", tag, h, i))

    return V, adj, pairs_ordered, forced_paths, terminals, topo


def selector_yes_cut(h, leaf_1idx, tag=0):
    """Construct X_w of size 4h selecting leaf_1idx in {1, ..., 2^h}."""
    Z = set()
    cur = leaf_1idx
    for d in range(h - 1, -1, -1):
        b = (cur - 1) & 1
        parent = (cur + 1) // 2
        Z.add(("a", tag, d, parent))
        Z.add(("v", tag, d, b, parent))
        Z.add(("u", tag, d, 1 - b, parent))
        Z.add(("z", tag, d, 1 - b))
        cur = parent
    return Z


def verify_topo_order(V, adj, topo):
    """Verify topo is a bijection on V and every arc (u, v) satisfies pos[u] < pos[v]."""
    assert len(topo) == len(V)
    pos = {v: idx for idx, v in enumerate(topo)}
    assert len(pos) == len(V)
    assert set(pos.keys()) == set(V)
    for u in V:
        for v in adj[u]:
            assert pos[u] < pos[v], f"Backward/self arc {u} -> {v} in topo!"


def verify_terminal_hygiene(V, adj, pairs, terminals):
    """Verify pairwise vertex-disjoint terminal pairs, indeg(s)=0, outdeg(t)=0, no s->t arc."""
    seen = set()
    sources = set()
    sinks = set()
    for _, s, t in pairs:
        assert s in terminals and t in terminals
        assert s != t
        assert s not in seen and t not in seen, f"Shared terminal in {(s, t)}"
        seen.add(s)
        seen.add(t)
        sources.add(s)
        sinks.add(t)
    assert seen == terminals
    for u in V:
        for v in adj[u]:
            assert v not in sources, f"Source {v} has incoming arc from {u}"
            assert u not in sinks, f"Sink {u} has outgoing arc to {v}"
            assert not (u in terminals and v in terminals), f"Direct terminal arc {u}->{v}"


def verify_vertex_disjoint_packing(adj, forced_paths, pairs, terminals):
    """Verify forced_paths is a packing of pairwise vertex-disjoint terminal paths."""
    pair_set = {(s, t) for _, s, t in pairs}
    used = set()
    for path in forced_paths:
        assert len(path) >= 3
        s, t = path[0], path[-1]
        assert (s, t) in pair_set
        for idx, v in enumerate(path):
            assert v not in used, f"Packing overlap at {v}"
            used.add(v)
            if 0 < idx < len(path) - 1:
                assert v not in terminals, f"Internal terminal {v} in packing path"
            if idx + 1 < len(path):
                assert path[idx + 1] in adj[v], f"Missing arc {v}->{path[idx+1]}"


def build_set_cover_reduction(n, F_raw, ell):
    """PPT from Set Cover (U={0..n-1}, F_raw list of bitmasks, ell) to Skew/DAG Multicut."""
    # Boundary Case 1: U = empty -> trivial YES
    if n == 0:
        V = [("s_triv",), ("t_triv",)]
        adj = {("s_triv",): [], ("t_triv",): []}
        pairs = [("triv", ("s_triv",), ("t_triv",))]
        terminals = {("s_triv",), ("t_triv",)}
        return {
            "V": V, "adj": adj, "pairs": pairs, "terminals": terminals,
            "p": 0, "forced_paths": [], "topo": list(V), "trivial": True,
            "trivial_yes": True, "n": n, "ell": ell, "h": 0, "S": [],
        }

    # Boundary Case 2: U != empty and (ell == 0 or F_raw empty) -> trivial NO
    if ell == 0 or len(F_raw) == 0:
        V = [("s_triv",), ("v_triv",), ("t_triv",)]
        adj = {("s_triv",): [("v_triv",)], ("v_triv",): [("t_triv",)], ("t_triv",): []}
        pairs = [("triv", ("s_triv",), ("t_triv",))]
        terminals = {("s_triv",), ("t_triv",)}
        return {
            "V": V, "adj": adj, "pairs": pairs, "terminals": terminals,
            "p": 0, "forced_paths": [], "topo": list(V), "trivial": True,
            "trivial_yes": False, "n": n, "ell": ell, "h": 0, "S": [],
        }

    # Boundary Case 3: ell > n -> decide in poly time whether union(F_raw) == U
    full_mask = (1 << n) - 1
    if ell > n:
        union_mask = 0
        for s_mask in F_raw:
            union_mask |= (s_mask & full_mask)
        is_yes = (union_mask == full_mask)
        if is_yes:
            V = [("s_triv",), ("t_triv",)]
            adj = {("s_triv",): [], ("t_triv",): []}
        else:
            V = [("s_triv",), ("v_triv",), ("t_triv",)]
            adj = {("s_triv",): [("v_triv",)], ("v_triv",): [("t_triv",)], ("t_triv",): []}
        pairs = [("triv", ("s_triv",), ("t_triv",))]
        terminals = {("s_triv",), ("t_triv",)}
        return {
            "V": V, "adj": adj, "pairs": pairs, "terminals": terminals,
            "p": 0, "forced_paths": [], "topo": list(V), "trivial": True,
            "trivial_yes": is_yes, "n": n, "ell": ell, "h": 0, "S": [],
        }

    # Main Case: 1 <= ell <= n and F_raw nonempty. Deduplicate F_raw in order.
    dedup = []
    seen_masks = set()
    for s_mask in F_raw:
        cm = s_mask & full_mask
        if cm not in seen_masks:
            seen_masks.add(cm)
            dedup.append(cm)
    assert 1 <= len(dedup) <= (1 << n)

    h = 0
    while (1 << h) < len(dedup):
        h += 1
    assert 0 <= h <= n
    S = list(dedup) + [dedup[0]] * ((1 << h) - len(dedup))

    V = []
    adj = {}
    terminals = set()
    forced_paths = []
    sel_topos = []

    def add_v(v):
        if v not in adj:
            V.append(v)
            adj[v] = []

    def add_e(u, v):
        add_v(u)
        add_v(v)
        if v not in adj[u]:
            adj[u].append(v)

    for t in range(ell):
        sV, sAdj, _, sForced, sTerm, sTopo = build_selector(h, tag=t)
        for u in sV:
            add_v(u)
        for u in sV:
            for v in sAdj[u]:
                add_e(u, v)
        terminals.update(sTerm)
        forced_paths.extend(sForced)
        sel_topos.append(sTopo)

    # Skew-ordered pairs:
    # Block 1: cov(t)
    pairs = []
    for t in range(ell):
        sc = ("s_cov", t)
        tc = ("t_cov", t)
        terminals.update([sc, tc])
        add_e(sc, ("T", t, 0, 1))
        add_v(tc)
        pairs.append((f"cov({t})", sc, tc))

    # Block 2: var(e, t)
    for e in range(n):
        for t in range(ell):
            sv = ("s_var", e, t)
            tv = ("t_var", e, t)
            q = ("q", e, t)
            qb = ("qb", e, t)
            terminals.update([sv, tv])
            add_e(sv, q)
            add_e(q, qb)
            add_e(qb, tv)
            add_e(q, ("t_cov", t))
            for i in range(1, (1 << h) + 1):
                if not ((S[i - 1] >> e) & 1):
                    add_e(("T", t, h, i), q)
            forced_paths.append([sv, q, qb, tv])
            pairs.append((f"var({e},{t})", sv, tv))

    # Block 3: cl(e)
    for e in range(n):
        scl = ("s_cl", e)
        tcl = ("t_cl", e)
        terminals.update([scl, tcl])
        add_e(scl, ("qb", e, 0))
        for t in range(ell - 1):
            add_e(("qb", e, t), ("qb", e, t + 1))
        add_e(("qb", e, ell - 1), tcl)
        pairs.append((f"cl({e})", scl, tcl))

    # Block 4: decreasing depth d = h-1 down to 0
    for d in range(h - 1, -1, -1):
        for t in range(ell):
            pairs.append((f"p0({t},{d})", ("s_0", t, d), ("t_0", t, d)))
            pairs.append((f"p1({t},{d})", ("s_1", t, d), ("t_1", t, d)))
        for t in range(ell):
            pairs.append((f"coup({t},{d})", ("s_ap", t, d), ("t_zp", t, d)))
            pairs.append((f"pa({t},{d})", ("s_a", t, d), ("t_a", t, d)))
        for t in range(ell):
            pairs.append((f"pz({t},{d})", ("s_z", t, d), ("t_z", t, d)))

    # Explicit global topological order (Section 3.2)
    topo = []
    for t in range(ell):
        topo.append(("s_cov", t))
    for t in range(ell):
        topo.extend(sel_topos[t])
    for e in range(n):
        for t in range(ell):
            topo.append(("s_var", e, t))
    for e in range(n):
        for t in range(ell):
            topo.append(("q", e, t))
    for t in range(ell):
        topo.append(("t_cov", t))
    for e in range(n):
        topo.append(("s_cl", e))
    for e in range(n):
        for t in range(ell):
            topo.append(("qb", e, t))
    for e in range(n):
        for t in range(ell):
            topo.append(("t_var", e, t))
    for e in range(n):
        topo.append(("t_cl", e))

    p = 4 * h * ell + n * ell
    return {
        "V": V, "adj": adj, "pairs": pairs, "terminals": terminals,
        "p": p, "forced_paths": forced_paths, "topo": topo, "trivial": False,
        "n": n, "ell": ell, "h": h, "S": S,
    }


def make_set_cover_yes_cut(inst, chosen_1idx):
    """Construct size-p Skew/DAG Multicut from cover indices chosen_1idx (length ell)."""
    if inst["trivial"]:
        assert inst["trivial_yes"]
        return set()
    n = inst["n"]
    ell = inst["ell"]
    h = inst["h"]
    S = inst["S"]
    assert len(chosen_1idx) == ell
    Z = set()
    for t, leaf_1idx in enumerate(chosen_1idx):
        Z.update(selector_yes_cut(h, leaf_1idx, tag=t))
    for e in range(n):
        for t, leaf_1idx in enumerate(chosen_1idx):
            if (S[leaf_1idx - 1] >> e) & 1:
                Z.add(("qb", e, t))
            else:
                Z.add(("q", e, t))
    return Z


# =============================================================================
# Reachability, Brute-Force Set Cover, & Zero-Assumption Exact Multicut Solvers
# =============================================================================


def reachable_set(adj, start, banned_v=None, banned_e=None):
    if banned_v is not None and start in banned_v:
        return set()
    vis = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if banned_v is not None and v in banned_v:
                continue
            if banned_e is not None and (u, v) in banned_e:
                continue
            if v not in vis:
                vis.add(v)
                q.append(v)
    return vis


def check_cut_valid(adj, pairs, banned_v=None, banned_e=None, skew=False):
    """Verify whether banned_v / banned_e separates all diagonal (or all skew) pairs."""
    d = len(pairs)
    for a in range(d):
        R = reachable_set(adj, pairs[a][1], banned_v=banned_v, banned_e=banned_e)
        if not skew:
            if pairs[a][2] in R:
                return False
        else:
            for b in range(a, d):
                if pairs[b][2] in R:
                    return False
    return True


def solve_set_cover_exact(n, F_raw, ell):
    """Exact brute-force solver for Set Cover (<= ell sets covering {0..n-1})."""
    if n == 0:
        return []
    if ell == 0 or not F_raw:
        return None
    full_mask = (1 << n) - 1
    dedup = []
    seen = set()
    for m in F_raw:
        cm = m & full_mask
        if cm not in seen:
            seen.add(cm)
            dedup.append(cm)
    max_k = min(ell, len(dedup))
    for k in range(1, max_k + 1):
        for comb in combinations(range(len(dedup)), k):
            u = 0
            for idx in comb:
                u |= dedup[idx]
            if u == full_mask:
                return [idx + 1 for idx in comb]
    return None


def _bfs_shortest_path(adj, s, t, banned_v, banned_e=None):
    if s in banned_v or t in banned_v:
        return None
    parent = {s: None}
    q = deque([s])
    while q:
        u = q.popleft()
        if u == t:
            path = []
            cur = t
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path
        for v in adj[u]:
            if v in banned_v or v in parent:
                continue
            if banned_e is not None and (u, v) in banned_e:
                continue
            parent[v] = u
            q.append(v)
    return None


def _zero_one_bfs_vertex(adj, s, t, banned_v, deletable_v):
    """Exact 0-1 BFS finding an s->t path minimizing number of vertices in deletable_v."""
    if s in banned_v or t in banned_v:
        return None
    dist = {s: 0}
    parent = {s: None}
    dq = deque([s])
    while dq:
        u = dq.popleft()
        if u == t:
            del_on_path = []
            cur = t
            while cur is not None:
                if cur in deletable_v:
                    del_on_path.append(cur)
                cur = parent[cur]
            return del_on_path
        du = dist[u]
        for v in adj[u]:
            if v in banned_v:
                continue
            w = 1 if v in deletable_v else 0
            nd = du + w
            if v not in dist or nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)
    return None


def has_vertex_multicut_exact(adj, pair_list, terminals, budget):
    """Zero-assumption exact branch-and-bound solver for vertex-deletion Multicut.

    Uses ONLY (adj, pair_list, terminals, budget):
      - Computes a sound maximal packing of pairwise vertex-disjoint surviving paths;
      - If packing size > rem: exact prune;
      - If packing size == rem: every vertex outside the packed paths is provably
        undeletable (frozen), and exact 0-1 BFS finds the surviving path with fewest
        deletable vertices (0 -> prune, 1 -> unit-forced deletion, >=2 -> branch);
      - Whenever branching on a path P = [v_1, ..., v_k], when skipping v_1..v_{i-1}
        to try v_i, vertices v_1..v_{i-1} are frozen (exact symmetry-free branching).
    Sound and complete on arbitrary directed graphs with ZERO gadget assumptions.
    """
    all_non_term = {v for v in adj if v not in terminals}
    banned = set()

    def dfs(rem, deletable):
        # 1. Exact 0-1 BFS check for all pairs: find minimum-deletable surviving paths
        best_path = None
        shortest_all = []
        for s, t in pair_list:
            dpath = _zero_one_bfs_vertex(adj, s, t, banned, deletable)
            if dpath is not None:
                if len(dpath) == 0:
                    return False  # Surviving path with 0 deletable vertices -> impossible!
                if best_path is None or len(dpath) < len(best_path):
                    best_path = dpath
                shortest_all.append((len(dpath), s, t, dpath))
        if not shortest_all:
            return True
        if rem == 0:
            return False

        # Unit-propagation: if any surviving path has only 1 deletable vertex, MUST delete it!
        if len(best_path) == 1:
            v = best_path[0]
            banned.add(v)
            ok = dfs(rem - 1, deletable - {v})
            banned.remove(v)
            return ok

        # 2. Sound maximal packing of pairwise vertex-disjoint surviving paths
        shortest_all.sort(key=lambda x: x[0])
        packed_verts = set()
        pack_paths = []
        for _, s, t, dpath in shortest_all:
            if all(v not in packed_verts for v in dpath):
                packed_verts.update(dpath)
                pack_paths.append(dpath)
                if len(pack_paths) > rem:
                    return False
        # Second pass: try extending packing using paths avoiding packed_verts
        temp_ban = banned | packed_verts
        for _, s, t, _ in shortest_all:
            if _bfs_shortest_path(adj, s, t, temp_ban) is not None:
                dpath2 = _zero_one_bfs_vertex(adj, s, t, temp_ban, deletable - packed_verts)
                if dpath2 is not None:
                    if len(dpath2) == 0:
                        return False
                    packed_verts.update(dpath2)
                    temp_ban.update(dpath2)
                    pack_paths.append(dpath2)
                    if len(pack_paths) > rem:
                        return False

        # 3. Exact freezing theorem: if pack_cnt == rem, ONLY packed_verts can be deleted!
        if len(pack_paths) == rem and not deletable.issubset(packed_verts):
            return dfs(rem, deletable & packed_verts)

        # 4. Exact mutually-exclusive branching on best_path
        cur_del = set(deletable)
        for v in best_path:
            cur_del.discard(v)
            banned.add(v)
            if dfs(rem - 1, cur_del):
                banned.remove(v)
                return True
            banned.remove(v)
        return False

    return dfs(budget, all_non_term)


def build_arc_deletion_simple_dag(inst):
    """Corollary 2 vertex-splitting reduction to simple-DAG arc-deletion Multicut."""
    V_orig = inst["V"]
    adj_orig = inst["adj"]
    terminals = inst["terminals"]
    p = inst["p"]
    topo_orig = inst["topo"]

    V = []
    adj = {}

    def add_v(v):
        if v not in adj:
            V.append(v)
            adj[v] = []

    def add_e(u, v):
        add_v(u)
        add_v(v)
        assert v not in adj[u], f"Parallel arc detected: {u} -> {v}"
        adj[u].append(v)

    split_arcs = {}
    for v in V_orig:
        if v in terminals:
            add_v(v)
        else:
            vin = ("IN", v)
            vout = ("OUT", v)
            add_e(vin, vout)
            split_arcs[v] = (vin, vout)

    # For each original arc (u, v), add p + 1 length-2 paths u_out -> mid -> v_in
    bundle_mids = {}
    for u in V_orig:
        u_out = u if u in terminals else ("OUT", u)
        for v in adj_orig[u]:
            v_in = v if v in terminals else ("IN", v)
            mids = []
            for j in range(p + 1):
                m = ("MID", u, v, j)
                add_e(u_out, m)
                add_e(m, v_in)
                mids.append(m)
            bundle_mids[(u, v)] = mids

    # Explicit topological order for G_arc
    topo = []
    for u in topo_orig:
        if u in terminals:
            topo.append(u)
        else:
            topo.append(("IN", u))
            topo.append(("OUT", u))
        for v in adj_orig[u]:
            topo.extend(bundle_mids[(u, v)])

    # Lift the p vertex-disjoint paths to p arc-disjoint paths
    lifted_packing = []
    for path in inst["forced_paths"]:
        arc_seq = []
        for idx in range(len(path) - 1):
            u, v = path[idx], path[idx + 1]
            u_out = u if u in terminals else ("OUT", u)
            v_in = v if v in terminals else ("IN", v)
            m0 = ("MID", u, v, 0)
            arc_seq.append((u_out, m0))
            arc_seq.append((m0, v_in))
            if idx + 1 < len(path) - 1:
                arc_seq.append((("IN", v), ("OUT", v)))
        lifted_packing.append(arc_seq)

    return {
        "V": V, "adj": adj, "pairs": inst["pairs"], "terminals": terminals,
        "p": p, "topo": topo, "split_arcs": split_arcs,
        "lifted_packing": lifted_packing,
    }


def _zero_one_bfs_arc(adj, s, t, banned_e, deletable_e):
    """Exact 0-1 BFS finding an s->t path minimizing number of arcs in deletable_e."""
    dist = {s: 0}
    parent = {s: None}
    dq = deque([s])
    while dq:
        u = dq.popleft()
        if u == t:
            del_arcs = []
            cur = t
            while parent[cur] is not None:
                p_u = parent[cur]
                if (p_u, cur) in deletable_e:
                    del_arcs.append((p_u, cur))
                cur = p_u
            return del_arcs
        du = dist[u]
        for v in adj[u]:
            arc = (u, v)
            if arc in banned_e:
                continue
            w = 1 if arc in deletable_e else 0
            nd = du + w
            if v not in dist or nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)
    return None


def has_arc_multicut_exact(adj, pair_list, budget):
    """Zero-assumption exact branch-and-bound solver for arc-deletion Multicut."""
    all_arcs = {(u, v) for u in adj for v in adj[u]}
    banned_e = set()
    empty_v = set()

    def dfs(rem, deletable_e):
        best_path = None
        shortest_all = []
        for s, t in pair_list:
            dpath = _zero_one_bfs_arc(adj, s, t, banned_e, deletable_e)
            if dpath is not None:
                if len(dpath) == 0:
                    return False
                if best_path is None or len(dpath) < len(best_path):
                    best_path = dpath
                shortest_all.append((len(dpath), s, t, dpath))
        if not shortest_all:
            return True
        if rem == 0:
            return False

        if len(best_path) == 1:
            arc = best_path[0]
            banned_e.add(arc)
            ok = dfs(rem - 1, deletable_e - {arc})
            banned_e.remove(arc)
            return ok

        shortest_all.sort(key=lambda x: x[0])
        packed_arcs = set()
        pack_paths = []
        for _, s, t, dpath in shortest_all:
            if all(a not in packed_arcs for a in dpath):
                packed_arcs.update(dpath)
                pack_paths.append(dpath)
                if len(pack_paths) > rem:
                    return False
        temp_ban = banned_e | packed_arcs
        for _, s, t, _ in shortest_all:
            if _bfs_shortest_path(adj, s, t, empty_v, banned_e=temp_ban) is not None:
                dpath2 = _zero_one_bfs_arc(adj, s, t, temp_ban, deletable_e - packed_arcs)
                if dpath2 is not None:
                    if len(dpath2) == 0:
                        return False
                    packed_arcs.update(dpath2)
                    temp_ban.update(dpath2)
                    pack_paths.append(dpath2)
                    if len(pack_paths) > rem:
                        return False

        if len(pack_paths) == rem and not deletable_e.issubset(packed_arcs):
            return dfs(rem, deletable_e & packed_arcs)

        cur_del = set(deletable_e)
        for arc in best_path:
            cur_del.discard(arc)
            banned_e.add(arc)
            if dfs(rem - 1, cur_del):
                banned_e.remove(arc)
                return True
            banned_e.remove(arc)
        return False

    return dfs(budget, all_arcs)


# =============================================================================
# Suite 1: Complete Acyclic Selector Verification (h = 0, 1, 2, 3, 4)
# =============================================================================


def run_suite_1():
    print("[Suite 1] Acyclic DAG Selector H_h (h = 0..4): topology, packing, exhaustive cuts & Skew")
    for h in range(5):
        V, adj, pairs, forced_paths, terminals, topo = build_selector(h, tag=0)
        # Exact vertex & arc count formulas from Section 3.1
        exp_V = 7 * (1 << h) + 13 * h - 6
        exp_A = 14 * (1 << h) + 12 * h - 14
        got_A = sum(len(adj[u]) for u in V)
        assert len(V) == exp_V, f"h={h}: |V|={len(V)} != {exp_V}"
        assert got_A == exp_A, f"h={h}: |A|={got_A} != {exp_A}"
        assert len(pairs) == 5 * h
        assert len(forced_paths) == 4 * h

        verify_topo_order(V, adj, topo)
        verify_terminal_hygiene(V, adj, pairs, terminals)
        verify_vertex_disjoint_packing(adj, forced_paths, pairs, terminals)

        # Packing disjoint from V(T)
        tree_verts = {("T", 0, d, i) for d in range(h + 1) for i in range(1, (1 << d) + 1)}
        for path in forced_paths:
            assert tree_verts.isdisjoint(path)

        # Verify X_w for EVERY leaf w in {1..2^h}
        for w in range(1, (1 << h) + 1):
            Xw = selector_yes_cut(h, w, tag=0)
            assert len(Xw) == 4 * h
            assert Xw.isdisjoint(terminals)
            assert Xw.isdisjoint(tree_verts)
            assert check_cut_valid(adj, pairs, banned_v=Xw, skew=True), (
                f"h={h}, w={w}: X_w failed Skew Multicut!"
            )
            R = reachable_set(adj, ("T", 0, 0, 1), banned_v=Xw)
            leaves = [i for i in range(1, (1 << h) + 1) if ("T", 0, h, i) in R]
            assert leaves == [w], f"h={h}, w={w}: reachable leaves={leaves}"

    # Zero-assumption exhaustive subset check over ALL 562 non-terminal subsets of size <= 4 (h=1)
    V1, adj1, pairs1, forced1, term1, _ = build_selector(1, tag=0)
    non_term1 = [v for v in V1 if v not in term1]
    assert len(non_term1) == 11
    checked_subsets = 0
    valid_sz4_dag = 0
    valid_sz4_skew = 0
    for sz in range(5):
        for comb in combinations(non_term1, sz):
            checked_subsets += 1
            Z = set(comb)
            if check_cut_valid(adj1, pairs1, banned_v=Z, skew=False):
                assert sz == 4, f"Found selector h=1 cut of size {sz} < 4!"
                valid_sz4_dag += 1
                # Must avoid tree vertices & satisfy Observation 1
                assert ("T", 0, 0, 1) not in Z
                assert ("T", 0, 1, 1) not in Z and ("T", 0, 1, 2) not in Z
                assert not {("a", 0, 0, 1), ("u", 0, 0, 0, 1), ("u", 0, 0, 1, 1)}.issubset(Z)
                R = reachable_set(adj1, ("T", 0, 0, 1), banned_v=Z)
                leaves = [i for i in (1, 2) if ("T", 0, 1, i) in R]
                assert len(leaves) >= 1
                if check_cut_valid(adj1, pairs1, banned_v=Z, skew=True):
                    valid_sz4_skew += 1
    assert checked_subsets == 562 and valid_sz4_dag == 12 and valid_sz4_skew == 12

    # Exhaustive check over ALL 1,536 path-hitting size-8 tuples for h=2
    V2, adj2, pairs2, forced2, term2, _ = build_selector(2, tag=0)
    forced_internals2 = [[v for v in path if v not in term2] for path in forced2]
    total_h2 = 0
    valid_h2_dag = 0
    valid_h2_skew = 0
    for tup in product(*forced_internals2):
        total_h2 += 1
        Z = set(tup)
        if check_cut_valid(adj2, pairs2, banned_v=Z, skew=False):
            valid_h2_dag += 1
            for d in range(2):
                for i in range(1, (1 << d) + 1):
                    assert not {
                        ("a", 0, d, i), ("u", 0, d, 0, i), ("u", 0, d, 1, i)
                    }.issubset(Z)
            R = reachable_set(adj2, ("T", 0, 0, 1), banned_v=Z)
            leaves = [i for i in range(1, 5) if ("T", 0, 2, i) in R]
            assert len(leaves) >= 1
            if check_cut_valid(adj2, pairs2, banned_v=Z, skew=True):
                valid_h2_skew += 1
    assert total_h2 == 1536 and valid_h2_dag == 768 and valid_h2_skew == 768
    print(
        f"  h=0..4 ALL leaves Skew+unique OK; h=1 exhaustive {checked_subsets} subsets "
        f"(0<4, {valid_sz4_dag}/12 DAG=Skew); h=2 exhaustive {total_h2} tuples "
        f"({valid_h2_dag}/768 DAG=Skew) OK"
    )


# =============================================================================
# Suite 2: Black-Box Exact Set Cover <-> DAG Multicut <-> Skew Multicut (19 Cases)
# =============================================================================


def run_suite_2():
    print("[Suite 2] End-to-end exact Set Cover <-> DAG Multicut <-> Skew Multicut (19 cases)")
    cases = [
        # Boundary cases (1..5)
        ("EDGE_U_empty", 0, [], 0, True),
        ("EDGE_ell_0", 2, [0b11], 0, False),
        ("EDGE_F_empty", 2, [], 1, False),
        ("EDGE_ell_gt_n_YES", 2, [0b01, 0b10], 5, True),
        ("EDGE_ell_gt_n_NO", 2, [0b01, 0b01], 5, False),
        # h = 0 (|F| = 1)
        ("H0_YES_full", 3, [0b111], 1, True),
        ("H0_YES_repeat_ell2", 3, [0b111], 2, True),
        ("H0_NO_missing", 3, [0b101], 2, False),
        # ell = 1 with h = 1, 2
        ("L1_H1_YES", 3, [0b101, 0b111], 1, True),
        ("L1_H1_NO", 3, [0b101, 0b011], 1, False),
        ("L1_H2_YES_pad3", 3, [0b001, 0b011, 0b111], 1, True),
        ("L1_H2_NO_pad3", 3, [0b011, 0b101, 0b110], 1, False),
        # Duplicates in F
        ("DUP_YES", 3, [0b011, 0b011, 0b100, 0b100], 2, True),
        # Multi-selector ell = 2, h = 1 and h = 2 (YES & near-miss NO)
        ("L2_H1_YES", 3, [0b011, 0b101], 2, True),
        ("L2_H1_NO_uncovered", 3, [0b011, 0b001], 2, False),
        ("L2_H2_YES_pad3", 3, [0b001, 0b011, 0b101], 2, True),
        ("L2_H2_NO_nearmiss_n4", 4, [0b0011, 0b0101, 0b0110, 0b1000], 2, False),
        ("L2_H2_YES_n4", 4, [0b0011, 0b0101, 0b1001, 0b0110], 2, True),
        ("L2_H2_YES_subcover_repeat", 3, [0b001, 0b010, 0b111], 2, True),
    ]

    yes_cnt = 0
    no_cnt = 0
    for name, n, F_raw, ell, exp_yes in cases:
        sc_sol = solve_set_cover_exact(n, F_raw, ell)
        assert (sc_sol is not None) == exp_yes, f"Brute-force Set Cover mismatch on {name}"

        inst = build_set_cover_reduction(n, F_raw, ell)
        V = inst["V"]
        adj = inst["adj"]
        pairs = inst["pairs"]
        terminals = inst["terminals"]
        p = inst["p"]
        d = len(pairs)

        # Verify parameter bounds from Theorem 1
        assert p <= 5 * n * n
        assert d <= 6 * n * n + 2 * n + 1
        assert p + d <= 11 * n * n + 2 * n + 1

        # Verify topological order, terminal hygiene, and packing
        verify_topo_order(V, adj, inst["topo"])
        verify_terminal_hygiene(V, adj, pairs, terminals)
        if not inst["trivial"]:
            h = inst["h"]
            exp_V = ell * (7 * (1 << h) + 13 * h + 4 * n - 4) + 2 * n
            assert len(V) == exp_V, f"{name}: |V|={len(V)} != {exp_V}"
            verify_vertex_disjoint_packing(adj, inst["forced_paths"], pairs, terminals)
            assert len(inst["forced_paths"]) == p

        diag_pairs = [(s, t) for _, s, t in pairs]
        skew_pairs = [(pairs[a][1], pairs[b][2]) for a in range(d) for b in range(a, d)]

        if exp_yes:
            yes_cnt += 1
            if not inst["trivial"]:
                padded_sol = list(sc_sol) + [sc_sol[0]] * (ell - len(sc_sol))
                Z = make_set_cover_yes_cut(inst, padded_sol)
                assert len(Z) == p and Z.isdisjoint(terminals)
                assert check_cut_valid(adj, pairs, banned_v=Z, skew=True), (
                    f"{name}: explicit YES cut failed Skew Multicut!"
                )
                assert check_cut_valid(adj, pairs, banned_v=Z, skew=False)
                # Verify OPT = p via black-box solver at budget p (True) and p - 1 (False)
                if p <= 20:
                    assert has_vertex_multicut_exact(adj, diag_pairs, terminals, p), (
                        f"{name}: black-box solver failed to find YES cut at budget p={p}!"
                    )
                    assert has_vertex_multicut_exact(adj, skew_pairs, terminals, p), (
                        f"{name}: black-box solver failed to find Skew YES cut at budget p={p}!"
                    )
                assert not has_vertex_multicut_exact(adj, diag_pairs, terminals, p - 1), (
                    f"{name}: found cut smaller than packing p={p}!"
                )
            else:
                assert has_vertex_multicut_exact(adj, diag_pairs, terminals, p)
                assert has_vertex_multicut_exact(adj, skew_pairs, terminals, p)
        else:
            no_cnt += 1
            # Black-box exact solver MUST return False on BOTH DAG Multicut and Skew Multicut!
            assert not has_vertex_multicut_exact(adj, diag_pairs, terminals, p), (
                f"{name}: FALSE POSITIVE in DAG Multicut at budget p={p}!"
            )
            assert not has_vertex_multicut_exact(adj, skew_pairs, terminals, p), (
                f"{name}: FALSE POSITIVE in Skew Multicut at budget p={p}!"
            )

    print(
        f"  {len(cases)}/19 instances ({yes_cnt} YES, {no_cnt} NO): "
        f"topo + hygiene + packing + Skew YES + black-box exact solver ALL OK"
    )


# =============================================================================
# Suite 3: Larger Scaling & Cover-Extraction Verification (n = 4, 5, 6)
# =============================================================================


def run_suite_3():
    print("[Suite 3] Larger scaling (n=4..6, h=3..4, ell=3..4): >5,000 skew pairs & cover extraction")
    large_cases = [
        # (name, n, F_raw, ell, witness_1idx_in_dedup)
        (
            "LARGE_n4_h3_ell3",
            4,
            [0b0001, 0b0010, 0b0100, 0b1000, 0b0011, 0b0110, 0b1100, 0b1001],
            3,
            [5, 6, 7],  # {0,1}, {1,2}, {2,3} cover {0,1,2,3}
        ),
        (
            "LARGE_n5_h3_ell3",
            5,
            [0b00011, 0b00110, 0b01100, 0b11000, 0b10001, 0b00101, 0b01010, 0b10100],
            3,
            [1, 3, 4],  # {0,1}, {2,3}, {3,4} cover {0..4}
        ),
        (
            "LARGE_n6_h4_ell4",
            6,
            [
                0b000011, 0b000110, 0b001100, 0b011000, 0b110000, 0b100001,
                0b000101, 0b001010, 0b010100, 0b101000, 0b010001, 0b100010,
                0b001001, 0b010010, 0b100100,
            ],  # 15 sets -> h=4 (padded to 16)
            4,
            [1, 3, 5, 1],  # {0,1}, {2,3}, {4,5} + repeat cover {0..5}
        ),
    ]
    total_skew_checked = 0
    for name, n, F_raw, ell, sol_1idx in large_cases:
        inst = build_set_cover_reduction(n, F_raw, ell)
        V, adj, pairs, terminals, p = (
            inst["V"], inst["adj"], inst["pairs"], inst["terminals"], inst["p"]
        )
        d = len(pairs)
        h = inst["h"]
        exp_V = ell * (7 * (1 << h) + 13 * h + 4 * n - 4) + 2 * n
        assert len(V) == exp_V
        assert p == 4 * h * ell + n * ell <= 5 * n * n
        assert d == 5 * h * ell + n * ell + n + ell <= 6 * n * n + 2 * n
        verify_topo_order(V, adj, inst["topo"])
        verify_terminal_hygiene(V, adj, pairs, terminals)
        verify_vertex_disjoint_packing(adj, inst["forced_paths"], pairs, terminals)

        Z = make_set_cover_yes_cut(inst, sol_1idx)
        assert len(Z) == p and Z.isdisjoint(terminals)
        assert check_cut_valid(adj, pairs, banned_v=Z, skew=True)
        skew_cnt = d * (d + 1) // 2
        total_skew_checked += skew_cnt

        # Verify reverse cover-extraction proof directly on G \ Z
        extracted_union = 0
        for t in range(ell):
            R = reachable_set(adj, ("T", t, 0, 1), banned_v=Z)
            leaves = [i for i in range(1, (1 << h) + 1) if ("T", t, h, i) in R]
            assert len(leaves) >= 1
            extracted_union |= inst["S"][leaves[0] - 1]
        assert extracted_union == (1 << n) - 1
        print(
            f"  {name}: |V|={len(V)}, p={p}, d={d}, skew_pairs={skew_cnt} OK"
        )
    assert total_skew_checked > 5000


# =============================================================================
# Suite 4: Simple-DAG Arc-Deletion Variant (Corollary 2)
# =============================================================================


def run_suite_4():
    print("[Suite 4] Simple-DAG Arc-Deletion variant (Corollary 2): exact black-box verification")
    arc_cases = [
        ("ARC_H0_YES", 2, [0b11], 1, True),
        ("ARC_H0_NO", 2, [0b01], 1, False),
        ("ARC_L1_H1_YES", 2, [0b01, 0b11], 1, True),
        ("ARC_L1_H1_NO", 2, [0b01, 0b10], 1, False),
        ("ARC_L2_H1_YES", 3, [0b011, 0b101], 2, True),
        ("ARC_L2_H1_NO", 3, [0b011, 0b001], 2, False),
        ("ARC_L1_H2_NO", 3, [0b011, 0b101, 0b110], 1, False),
    ]
    for name, n, F_raw, ell, exp_yes in arc_cases:
        sc_sol = solve_set_cover_exact(n, F_raw, ell)
        assert (sc_sol is not None) == exp_yes
        inst = build_set_cover_reduction(n, F_raw, ell)
        arc_inst = build_arc_deletion_simple_dag(inst)
        V = arc_inst["V"]
        adj = arc_inst["adj"]
        pairs = arc_inst["pairs"]
        p = arc_inst["p"]
        d = len(pairs)

        # Verify simple DAG (no parallel arcs checked inside builder) + explicit topo
        verify_topo_order(V, adj, arc_inst["topo"])
        verify_terminal_hygiene(V, adj, pairs, arc_inst["terminals"])

        # Verify lifted packing of p pairwise arc-disjoint terminal paths
        used_arcs = set()
        assert len(arc_inst["lifted_packing"]) == p
        for arc_seq in arc_inst["lifted_packing"]:
            assert len(arc_seq) >= 3
            for u, v in arc_seq:
                assert v in adj[u]
                assert (u, v) not in used_arcs
                used_arcs.add((u, v))

        diag_pairs = [(s, t) for _, s, t in pairs]
        skew_pairs = [(pairs[a][1], pairs[b][2]) for a in range(d) for b in range(a, d)]

        if exp_yes:
            padded_sol = list(sc_sol) + [sc_sol[0]] * (ell - len(sc_sol))
            Z_v = make_set_cover_yes_cut(inst, padded_sol)
            F_e = {arc_inst["split_arcs"][v] for v in Z_v}
            assert len(F_e) == p
            assert check_cut_valid(adj, pairs, banned_e=F_e, skew=True)
            assert has_arc_multicut_exact(adj, diag_pairs, p)
            assert has_arc_multicut_exact(adj, skew_pairs, p)
            assert not has_arc_multicut_exact(adj, diag_pairs, p - 1)
        else:
            assert not has_arc_multicut_exact(adj, diag_pairs, p)
            assert not has_arc_multicut_exact(adj, skew_pairs, p)

    print(f"  {len(arc_cases)}/{len(arc_cases)} simple-DAG arc-deletion YES/NO instances ALL OK")


def main():
    t0 = time.monotonic_ns()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"ALL 4 SUITES PASSED ({elapsed_ms} ms)")
    print("PASS")


if __name__ == "__main__":
    main()
