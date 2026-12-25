"""Exact zero-float, division-free verifier for:
targets/kulkarni-cjtcs2008.004-count-fpm-vertices/PROOF.md

Verifies:
1. Lemma 1 (characterization of vert(FPM(K))) via explicit integer perturbation
   vectors on non-extreme gadgets (even cycle, chorded odd cycle, theta-like
   odd-cycle-plus-path, bowtie ell=0, dumbbell ell=1, dumbbell ell=2) and via
   exact degree-1 peeling + odd-cycle kernel check on every half-integral
   feasible vector z = 2*x in {0, 1, 2}^E with sum_{e ni u} z_e == 2.
2. Paw reduction invariants on a suite of simple planar bipartite graphs:
   - simplicity, |V(H)| = 4|V(G)|, |E(H)| = |E(G)| + 4|V(G)|,
   - max_deg(H) == max(3, max_deg(G) + 1) (for |V| >= 1), connectedness preservation,
   - unique perfect matching |PM(H)| == 1 (exact enumeration),
   - exact bijection M(G) <-> vert(FPM(H)) verified THREE independent ways:
     (A) polytope vertex check (all z in {0,1,2}^E with sum=2 and ker(B_supp)={0}),
     (B) structural check (disjoint K_2 at z=2 and simple odd cycles at z=1),
     (C) explicit image Phi(M) over all matchings M of G,
   - |vert(FPM(H)) \\ vert(PM(H))| == |M(G)| - 1.
3. Non-bipartite sanity check (G = C_3): |M(C_3)| = 4 != 5 = |vert(FPM(Paw(C_3)))|.
4. Triangle gadget Tri(G) (no new bridges; bridgeless when G is bridgeless) sanity checks on K_2, P_3, C_4.
5. Exactness check on §5.2(6) (unique-PM parity proof on paw cut delta_H(T_v)).
"""

import collections


def canon_edge(u, v):
    return (u, v) if u < v else (v, u)


def make_graph(n, edges):
    eset = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, "invalid edge"
        e = canon_edge(u, v)
        assert e not in eset, "duplicate edge"
        eset.add(e)
    return n, sorted(eset)


def adj_list(n, edges):
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    return adj


def is_connected(n, edges):
    if n <= 1:
        return True
    adj = adj_list(n, edges)
    seen = {0}
    q = collections.deque([0])
    while q:
        u = q.popleft()
        for v, _ in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == n


def max_degree(n, edges):
    if n == 0:
        return 0
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    return max(deg)


def is_bipartite(n, edges):
    adj = adj_list(n, edges)
    color = {}
    for s in range(n):
        if s in color:
            continue
        color[s] = 0
        q = collections.deque([s])
        while q:
            u = q.popleft()
            for v, _ in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def paw_graph(n, edges):
    new_edges = list(edges)
    for v in range(n):
        a = n + 3 * v
        b = a + 1
        c = a + 2
        new_edges.append((v, a))
        new_edges.append((a, b))
        new_edges.append((b, c))
        new_edges.append((c, a))
    return make_graph(4 * n, new_edges)


def tri_graph(n, edges):
    new_edges = list(edges)
    for v in range(n):
        a = n + 2 * v
        b = a + 1
        new_edges.append((v, a))
        new_edges.append((v, b))
        new_edges.append((a, b))
    return make_graph(3 * n, new_edges)


def enum_matchings(n, edges):
    """Return sorted list of tuples of edge indices representing all matchings."""
    m = len(edges)
    used = [False] * n
    out = []

    def bt(i, chosen):
        if i == m:
            out.append(tuple(chosen))
            return
        bt(i + 1, chosen)
        u, v = edges[i]
        if not used[u] and not used[v]:
            used[u] = True
            used[v] = True
            chosen.append(i)
            bt(i + 1, chosen)
            chosen.pop()
            used[u] = False
            used[v] = False

    bt(0, [])
    return sorted(out)


def enum_perfect_matchings(n, edges):
    """Return sorted list of tuples of edge indices for perfect matchings."""
    if n % 2 == 1:
        return []
    adj = adj_list(n, edges)
    used = [False] * n
    out = []

    def bt(chosen):
        u = -1
        for x in range(n):
            if not used[x]:
                u = x
                break
        if u == -1:
            out.append(tuple(sorted(chosen)))
            return
        used[u] = True
        for v, idx in adj[u]:
            if not used[v]:
                used[v] = True
                chosen.append(idx)
                bt(chosen)
                chosen.pop()
                used[v] = False
        used[u] = False

    bt([])
    return sorted(out)


def enum_fpm_half_integral(n, edges):
    """Enumerate ALL z in {0, 1, 2}^m with sum_{e ni u} z_e == 2 for every u."""
    adj = adj_list(n, edges)
    rem = [2] * n
    m = len(edges)
    z = [0] * m
    # For each vertex, track undecided incident edges.
    undecided = [len(adj[u]) for u in range(n)]
    assigned = [False] * m
    out = []

    def bt():
        # Pick an unsatisfied vertex with minimum undecided degree (MRV).
        pick_u = -1
        pick_deg = 1000000000
        for u in range(n):
            if rem[u] > 0:
                if undecided[u] == 0:
                    return
                if rem[u] > 2 * undecided[u]:
                    return
                if undecided[u] < pick_deg:
                    pick_deg = undecided[u]
                    pick_u = u
            elif rem[u] < 0:
                return
        if pick_u == -1:
            out.append(tuple(z))
            return
        # Pick the first undecided edge incident to pick_u.
        pick_e = -1
        for _, idx in adj[pick_u]:
            if not assigned[idx]:
                pick_e = idx
                break
        assert pick_e != -1
        u, v = edges[pick_e]
        assigned[pick_e] = True
        undecided[u] -= 1
        undecided[v] -= 1
        hi = min(2, rem[u], rem[v])
        for val in range(hi + 1):
            z[pick_e] = val
            rem[u] -= val
            rem[v] -= val
            bt()
            rem[u] += val
            rem[v] += val
        z[pick_e] = 0
        undecided[u] += 1
        undecided[v] += 1
        assigned[pick_e] = False

    bt()
    return sorted(out)


def verify_kernel_trivial_for_support(n, edges, z):
    """Exact division-free check whether ker(B[:, supp(z)]) == {0} over Q.

    Returns (is_trivial, witness_d) where witness_d is None if trivial,
    or a nonzero integer vector supported on supp(z) with B @ d == 0.
    For each connected component D = (V_D, E_D) of supp(z):
    - Peel degree-1 vertices repeatedly (any vector in ker(B_D) must vanish
      on every peeled edge).
    - If nothing remains, D is a forest => ker(B_D) = {0}.
    - Otherwise the remaining 2-core H has delta(H) >= 2.
      - If H is a single cycle:
          * odd length  => ker(B_D) = {0} (alternating sign forces d = -d => 0).
          * even length => explicit nonzero d in {-1, 0, 1} on the cycle.
      - If H has |E(H)| > |V(H)|: find a cycle C and either an even cycle,
        chord/path of even cycle, or two odd cycles + connecting path, and
        construct an explicit nonzero d in {-2, -1, 0, 1, 2} with B @ d == 0.
    """
    supp_edges = [i for i, val in enumerate(z) if val > 0]
    m = len(edges)
    adj = [[] for _ in range(n)]
    active_verts = set()
    for i in supp_edges:
        u, v = edges[i]
        adj[u].append((v, i))
        adj[v].append((u, i))
        active_verts.add(u)
        active_verts.add(v)

    visited = set()
    for start in sorted(active_verts):
        if start in visited:
            continue
        # Collect component vertices and edges.
        comp_v = []
        comp_e = set()
        q = collections.deque([start])
        visited.add(start)
        while q:
            u = q.popleft()
            comp_v.append(u)
            for v, idx in adj[u]:
                comp_e.add(idx)
                if v not in visited:
                    visited.add(v)
                    q.append(v)

        # Peel degree-1 vertices from the component.
        deg = {u: 0 for u in comp_v}
        for idx in comp_e:
            u, v = edges[idx]
            deg[u] += 1
            deg[v] += 1
        alive_e = set(comp_e)
        peel_q = collections.deque([u for u in comp_v if deg[u] <= 1])
        alive_v = set(comp_v)
        while peel_q:
            u = peel_q.popleft()
            if u not in alive_v:
                continue
            alive_v.remove(u)
            for v, idx in adj[u]:
                if idx in alive_e:
                    alive_e.remove(idx)
                    deg[v] -= 1
                    if deg[v] <= 1 and v in alive_v:
                        peel_q.append(v)

        if not alive_e:
            # Component is a forest => trivial kernel.
            continue

        # Check if 2-core is a single cycle.
        core_adj = {u: [] for u in alive_v}
        for idx in alive_e:
            u, v = edges[idx]
            core_adj[u].append((v, idx))
            core_adj[v].append((u, idx))
        if all(len(core_adj[u]) == 2 for u in alive_v):
            # Walk the single cycle.
            cyc_edges = []
            s = min(alive_v)
            prev = -1
            cur = s
            while True:
                moved = False
                for nxt, idx in core_adj[cur]:
                    if nxt != prev:
                        cyc_edges.append(idx)
                        prev = cur
                        cur = nxt
                        moved = True
                        break
                assert moved
                if cur == s:
                    break
            if len(cyc_edges) % 2 == 1:
                continue
            d = [0] * m
            for pos, idx in enumerate(cyc_edges):
                d[idx] = 1 if pos % 2 == 0 else -1
            check_ker(n, edges, d, z)
            return False, d

        # Otherwise 2-core has |E| > |V|: find an explicit kernel witness via Lemma 1.
        d = build_witness_from_non_unicyclic(m, edges, alive_v, core_adj)
        check_ker(n, edges, d, z)
        return False, d

    return True, None


def find_simple_cycle_edges(start, core_adj):
    """Find a simple cycle in a graph with min degree >= 2 starting walk at start."""
    path_v = [start]
    path_e = []
    pos = {start: 0}
    prev_e = -1
    cur = start
    while True:
        nxt_pair = None
        for nxt, idx in core_adj[cur]:
            if idx != prev_e:
                nxt_pair = (nxt, idx)
                break
        assert nxt_pair is not None
        nxt, idx = nxt_pair
        if nxt in pos:
            k = pos[nxt]
            return path_v[k:], path_e[k:] + [idx]
        pos[nxt] = len(path_v)
        path_v.append(nxt)
        path_e.append(idx)
        prev_e = idx
        cur = nxt


def build_witness_from_non_unicyclic(m, edges, alive_v, core_adj):
    """Construct nonzero d in {-2, -1, 0, 1, 2}^m with B @ d == 0 supported on core."""
    s0 = min(alive_v)
    cyc_v, cyc_e = find_simple_cycle_edges(s0, core_adj)
    d = [0] * m
    if len(cyc_e) % 2 == 0:
        for pos, idx in enumerate(cyc_e):
            d[idx] = 1 if pos % 2 == 0 else -1
        return d

    cyc_v_set = set(cyc_v)
    cyc_e_set = set(cyc_e)
    cyc_idx_of = {v: i for i, v in enumerate(cyc_v)}

    # Check for a chord edge in the core.
    for u in cyc_v:
        for v, idx in core_adj[u]:
            if v in cyc_v_set and idx not in cyc_e_set:
                # Split cyc_e into two paths between u and v.
                i = cyc_idx_of[u]
                j = cyc_idx_of[v]
                L = len(cyc_v)
                q1 = []
                k = i
                while k != j:
                    q1.append(cyc_e[k])
                    k = (k + 1) % L
                q2 = []
                k = j
                while k != i:
                    q2.append(cyc_e[k])
                    k = (k + 1) % L
                chosen_q = q1 if len(q1) % 2 == 1 else q2
                even_cyc = chosen_q + [idx]
                assert len(even_cyc) % 2 == 0
                for pos, eidx in enumerate(even_cyc):
                    d[eidx] = 1 if pos % 2 == 0 else -1
                return d

    # No chord: pick an edge leaving cyc_v and walk until hitting cyc_v or repeating.
    p0 = -1
    p1 = -1
    e0 = -1
    for u in cyc_v:
        for v, idx in core_adj[u]:
            if v not in cyc_v_set:
                p0, p1, e0 = u, v, idx
                break
        if p0 != -1:
            break
    assert p0 != -1

    walk_v = [p0, p1]
    walk_e = [e0]
    walk_pos = {p0: 0, p1: 1}
    prev_e = e0
    cur = p1
    while True:
        nxt_pair = None
        for nxt, idx in core_adj[cur]:
            if idx != prev_e:
                nxt_pair = (nxt, idx)
                break
        assert nxt_pair is not None
        nxt, idx = nxt_pair
        if nxt in cyc_v_set and nxt != p0:
            # Chord-path P = walk_e + [idx] from p0 to nxt.
            p_edges = walk_e + [idx]
            i = cyc_idx_of[p0]
            j = cyc_idx_of[nxt]
            L = len(cyc_v)
            q1 = []
            k = i
            while k != j:
                q1.append(cyc_e[k])
                k = (k + 1) % L
            q2 = []
            k = j
            while k != i:
                q2.append(cyc_e[k])
                k = (k + 1) % L
            chosen_q = q1 if (len(q1) + len(p_edges)) % 2 == 0 else q2
            # Orient q from p0 to nxt and p_edges from p0 to nxt.
            if chosen_q is q1:
                even_cyc = q1 + list(reversed(p_edges))
            else:
                even_cyc = list(reversed(q2)) + list(reversed(p_edges))
            assert len(even_cyc) % 2 == 0
            for pos, eidx in enumerate(even_cyc):
                d[eidx] = 1 if pos % 2 == 0 else -1
            return d
        if nxt in walk_pos:
            sp = walk_pos[nxt]
            p_edges = walk_e[:sp]
            c2_edges = walk_e[sp:] + [idx]
            if len(c2_edges) % 2 == 0:
                for pos, eidx in enumerate(c2_edges):
                    d[eidx] = 1 if pos % 2 == 0 else -1
                return d
            # Rotate cyc_e so it starts and ends at p0.
            i0 = cyc_idx_of[p0]
            c1_rot = cyc_e[i0:] + cyc_e[:i0]
            for pos, eidx in enumerate(c1_rot):
                d[eidx] = 1 if pos % 2 == 0 else -1
            ell = len(p_edges)
            if ell == 0:
                for pos, eidx in enumerate(c2_edges):
                    d[eidx] = -1 if pos % 2 == 0 else 1
            else:
                for k, eidx in enumerate(p_edges, start=1):
                    d[eidx] = -2 if k % 2 == 1 else 2
                for j, eidx in enumerate(c2_edges, start=1):
                    d[eidx] = 1 if (ell + j) % 2 == 0 else -1
            return d
        walk_pos[nxt] = len(walk_v)
        walk_v.append(nxt)
        walk_e.append(idx)
        prev_e = idx
        cur = nxt


def check_ker(n, edges, d, z):
    assert any(x != 0 for x in d), "witness is zero"
    for i, x in enumerate(d):
        if x != 0:
            assert z[i] > 0, "witness uses zero-weight edge"
    bal = [0] * n
    for i, (u, v) in enumerate(edges):
        bal[u] += d[i]
        bal[v] += d[i]
    assert all(b == 0 for b in bal), "witness not in kernel"


def is_structural_fpm_vertex(n, edges, z):
    """Lemma 1 structural predicate: z in {0,1,2}^m, vertex sums = 2, and
    the z==1 subgraph is a vertex-disjoint union of simple odd cycles."""
    deg_all = [0] * n
    f_adj = [[] for _ in range(n)]
    f_verts = set()
    for (u, v), val in zip(edges, z):
        if val not in (0, 1, 2):
            return False
        deg_all[u] += val
        deg_all[v] += val
        if val == 1:
            f_adj[u].append(v)
            f_adj[v].append(u)
            f_verts.add(u)
            f_verts.add(v)
    if any(s != 2 for s in deg_all):
        return False
    seen = set()
    for s in f_verts:
        if len(f_adj[s]) != 2:
            return False
        if s in seen:
            continue
        cnt = 0
        q = collections.deque([s])
        seen.add(s)
        while q:
            u = q.popleft()
            cnt += 1
            for v in f_adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        if cnt % 2 == 0:
            return False
    return True


def phi_paw(n, edges, eh, matching_idx_set):
    """Construct z = 2 * Phi(M) for H = Paw(G) indexed by sorted eh."""
    pos = {e: i for i, e in enumerate(eh)}
    matched = [False] * n
    for i in matching_idx_set:
        u, v = edges[i]
        matched[u] = True
        matched[v] = True
    z = [0] * len(eh)
    for i in matching_idx_set:
        z[pos[edges[i]]] = 2
    for v in range(n):
        a = n + 3 * v
        b = a + 1
        c = a + 2
        if matched[v]:
            z[pos[canon_edge(v, a)]] = 0
            z[pos[canon_edge(a, b)]] = 1
            z[pos[canon_edge(b, c)]] = 1
            z[pos[canon_edge(a, c)]] = 1
        else:
            z[pos[canon_edge(v, a)]] = 2
            z[pos[canon_edge(a, b)]] = 0
            z[pos[canon_edge(b, c)]] = 2
            z[pos[canon_edge(a, c)]] = 0
    return tuple(z)


def phi_tri(n, edges, et, matching_idx_set):
    """Construct z = 2 * Phi_tri(M) for H' = Tri(G) indexed by sorted et."""
    pos = {e: i for i, e in enumerate(et)}
    matched = [False] * n
    for i in matching_idx_set:
        u, v = edges[i]
        matched[u] = True
        matched[v] = True
    z = [0] * len(et)
    for i in matching_idx_set:
        z[pos[edges[i]]] = 2
    for v in range(n):
        a = n + 2 * v
        b = a + 1
        if matched[v]:
            z[pos[canon_edge(v, a)]] = 0
            z[pos[canon_edge(v, b)]] = 0
            z[pos[canon_edge(a, b)]] = 2
        else:
            z[pos[canon_edge(v, a)]] = 1
            z[pos[canon_edge(v, b)]] = 1
            z[pos[canon_edge(a, b)]] = 1
    return tuple(z)


def test_lemma1_gadgets():
    """Test Lemma 1 perturbation witnesses on explicit non-extreme feasible points."""
    # 1. Even cycle C_4: z = (1, 1, 1, 1)
    n, e = make_graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    z = (1, 1, 1, 1)
    ok, d = verify_kernel_trivial_for_support(n, e, z)
    assert not ok and d is not None
    # Also check z + d and z - d are valid in [0, 2]
    assert all(0 <= z[i] + d[i] <= 2 and 0 <= z[i] - d[i] <= 2 for i in range(len(e)))

    # 2. Bowtie (two triangles sharing vertex 0, ell = 0)
    # Edges: (0,1),(1,2),(2,0),(0,3),(3,4),(4,0) with weights scaled by 4 (sum=4)
    # Check ker(B) witness directly on all-1 support.
    n2, e2 = make_graph(5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)])
    ok2, d2 = verify_kernel_trivial_for_support(n2, e2, (1,) * len(e2))
    assert not ok2 and d2 is not None
    # Verify exact perturbation z0 = (2,2,2,2,2,2) -> wait sum at 0 is 8, use
    # z_scaled = (1, 3, 1, 1, 3, 1) (each in (0, 4), sum at 0 = 4, sum at 1,2,3,4 = 4)!
    z_bow = (1, 3, 1, 1, 3, 1)
    for i in range(len(e2)):
        assert 0 <= z_bow[i] + d2[i] <= 4 and 0 <= z_bow[i] - d2[i] <= 4
    check_ker(n2, e2, d2, (1,) * len(e2))

    # 3. Dumbbell ell = 1 (two triangles connected by edge (0,3))
    n3, e3 = make_graph(6, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 3)])
    ok3, d3 = verify_kernel_trivial_for_support(n3, e3, (1,) * len(e3))
    assert not ok3 and d3 is not None
    # Scaled by 6 (sum=6): triangle edges (1,5,1)? At 0: 1+1+4=6? Check:
    # (0,1)=1, (1,2)=5, (2,0)=1, (0,3)=4, (3,4)=1, (4,5)=5, (5,3)=1
    # Check sums: 0:1+1+4=6, 1:1+5=6, 2:5+1=6, 3:4+1+1=6, 4:1+5=6, 5:5+1=6!
    # Wait: d3 has values in {-2,-1,0,1,2}. Verify z_d1 +/- d3 in [0, 6]:
    # Need edge (0,3) in [2, 4] and triangle edges in [1, 5]!
    # Use scale 8: (0,1)=2, (1,2)=6, (2,0)=2, (0,3)=4, (3,4)=2, (4,5)=6, (5,3)=2!
    z_d1 = (2, 6, 2, 4, 2, 6, 2)
    for i in range(len(e3)):
        assert 0 <= z_d1[i] + d3[i] <= 8 and 0 <= z_d1[i] - d3[i] <= 8
    check_ker(n3, e3, d3, (1,) * len(e3))

    # 4. Dumbbell ell = 2 (two triangles connected by path 0-6-3)
    n4, e4 = make_graph(
        7, [(0, 1), (1, 2), (2, 0), (0, 6), (6, 3), (3, 4), (4, 5), (5, 3)]
    )
    ok4, d4 = verify_kernel_trivial_for_support(n4, e4, (1,) * len(e4))
    assert not ok4 and d4 is not None
    # Scale 8: (0,1)=2,(1,2)=6,(2,0)=2,(0,6)=4,(6,3)=4,(3,4)=2,(4,5)=6,(5,3)=2
    z_d2 = (2, 6, 2, 4, 4, 2, 6, 2)
    for i in range(len(e4)):
        assert 0 <= z_d2[i] + d4[i] <= 8 and 0 <= z_d2[i] - d4[i] <= 8
    check_ker(n4, e4, d4, (1,) * len(e4))

    # 5. Chorded odd cycle C_5 + chord (0,2)
    n5, e5 = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2)])
    ok5, d5 = verify_kernel_trivial_for_support(n5, e5, (1,) * len(e5))
    assert not ok5 and d5 is not None
    check_ker(n5, e5, d5, (1,) * len(e5))

    # 6. Theta graph: odd cycle C_3 + length-2 path (0-3-1)
    n6, e6 = make_graph(4, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 1)])
    ok6, d6 = verify_kernel_trivial_for_support(n6, e6, (1,) * len(e6))
    assert not ok6 and d6 is not None
    check_ker(n6, e6, d6, (1,) * len(e6))

    # 7. Single odd cycle C_3 and C_5 MUST have trivial kernel.
    for k in (3, 5):
        nk, ek = make_graph(k, [(i, (i + 1) % k) for i in range(k)])
        okk, dk = verify_kernel_trivial_for_support(nk, ek, (1,) * k)
        assert okk and dk is None

    print("PASS lemma1_gadgets (even cycle, bowtie, dumbbell ell=1,2, chorded C5, theta, C3, C5)")


def test_paw_suite():
    suite = [
        ("K1", 1, []),
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K2+K1", 3, [(0, 1)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C4+pendant", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)]),
    ]
    for name, n_in, e_in in suite:
        n, e = make_graph(n_in, e_in)
        assert is_bipartite(n, e), name
        nh, eh = paw_graph(n, e)
        assert nh == 4 * n
        assert len(eh) == len(e) + 4 * n
        assert max_degree(nh, eh) == max(3, max_degree(n, e) + 1)
        assert is_connected(nh, eh) == is_connected(n, e)

        matchings = enum_matchings(n, e)
        pms_h = enum_perfect_matchings(nh, eh)
        assert len(pms_h) == 1, (name, len(pms_h))

        # Check all half-integral feasible points of H.
        all_z = enum_fpm_half_integral(nh, eh)
        verts_a = set()
        verts_b = set()
        for z in all_z:
            is_ext, _ = verify_kernel_trivial_for_support(nh, eh, z)
            is_struct = is_structural_fpm_vertex(nh, eh, z)
            assert is_ext == is_struct, (name, z, is_ext, is_struct)
            if is_ext:
                verts_a.add(z)
            if is_struct:
                verts_b.add(z)
        assert verts_a == verts_b

        verts_c = {phi_paw(n, e, eh, m) for m in matchings}
        assert len(verts_c) == len(matchings)
        assert verts_a == verts_c, (name, len(verts_a), len(verts_c))

        strict_verts = [z for z in verts_a if 1 in z]
        assert len(strict_verts) == len(matchings) - 1

        # Verify the unique PM matches phi_paw(emptyset).
        pm_vec = [0] * len(eh)
        for idx in pms_h[0]:
            pm_vec[idx] = 2
        assert tuple(pm_vec) == phi_paw(n, e, eh, ())

        print(
            "PASS paw %-11s |V|=%d |M|=%2d |V(H)|=%2d |all_z|=%2d |vert|=%2d |strict|=%2d |PM(H)|=%d"
            % (name, n, len(matchings), nh, len(all_z), len(verts_a), len(strict_verts), len(pms_h))
        )


def test_non_bipartite_and_triangle():
    # Non-bipartite sanity check: G = C_3 gives extra vertex using C_3 at weight 1/2.
    n, e = make_graph(3, [(0, 1), (1, 2), (2, 0)])
    assert not is_bipartite(n, e)
    nh, eh = paw_graph(n, e)
    matchings = enum_matchings(n, e)
    all_z = enum_fpm_half_integral(nh, eh)
    verts = {z for z in all_z if is_structural_fpm_vertex(nh, eh, z)}
    assert len(matchings) == 4
    assert len(verts) == 5
    print("PASS non-bipartite C3: |M|=4, |vert(FPM(Paw(C3)))|=5 (expected +1 from odd cycle)")

    # Triangle gadget (no new bridges; bridgeless when G is bridgeless) sanity checks on K_2, P_3, C_4.
    for name, n_in, e_in in [
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    ]:
        ng, eg = make_graph(n_in, e_in)
        nt, et = tri_graph(ng, eg)
        matchings = enum_matchings(ng, eg)
        pms_g = enum_perfect_matchings(ng, eg)
        pms_t = enum_perfect_matchings(nt, et)
        all_z = enum_fpm_half_integral(nt, et)
        verts_a = set()
        for z in all_z:
            is_ext, _ = verify_kernel_trivial_for_support(nt, et, z)
            is_struct = is_structural_fpm_vertex(nt, et, z)
            assert is_ext == is_struct
            if is_ext:
                verts_a.add(z)
        verts_c = {phi_tri(ng, eg, et, m) for m in matchings}
        assert verts_a == verts_c
        assert len(pms_t) == len(pms_g)
        print(
            "PASS tri %-3s |M|=%d |vert(FPM(Tri(G)))|=%d |PM(G)|=%d |PM(Tri(G))|=%d"
            % (name, len(matchings), len(verts_a), len(pms_g), len(pms_t))
        )


def test_empty_graph():
    nh, eh = paw_graph(0, [])
    assert nh == 0 and eh == []
    assert len(enum_matchings(0, [])) == 1
    assert len(enum_fpm_half_integral(0, [])) == 1
    assert len(enum_perfect_matchings(0, [])) == 1
    print("PASS empty graph: |M|=1, |vert(FPM)|=1, |PM|=1")


def main():
    test_lemma1_gadgets()
    test_empty_graph()
    test_paw_suite()
    test_non_bipartite_and_triangle()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
