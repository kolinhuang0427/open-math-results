#!/usr/bin/env python3
"""Exact-arithmetic (zero-float) verification for targets/hellmuth-1501.03931-cograph-delta-decomp.

Implements:
  - Misra-Gries (Delta + 1)-edge-coloring from scratch (exact integer logic).
  - The conflict-multigraph reduction of PROOF.md (Steps 1-4).
  - Independent verification of cograph Delta-partition:
      * exactly Delta nonempty pairwise-disjoint edge sets partitioning E(G),
      * every connected component of (V, E'_c) is K_1, K_2, or P_3,
      * direct induced-P_4-freeness check.
"""


def norm_edge(u, v):
    return (u, v) if u < v else (v, u)


def max_degree(n, edges):
    deg = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        deg[u] += 1
        deg[v] += 1
    return max(deg) if deg else 0


def verify_proper_edge_coloring(n, edges, k, phi):
    assert len(phi) == len(edges)
    inc = [set() for _ in range(n)]
    for u, v in edges:
        e = norm_edge(u, v)
        c = phi[e]
        assert 0 <= c < k
        assert c not in inc[u] and c not in inc[v]
        inc[u].add(c)
        inc[v].add(c)


def misra_gries_edge_coloring(n, edges):
    """Proper (Delta + 1)-edge-coloring using Misra-Gries fan + c/d-path inversion."""
    edges = [norm_edge(u, v) for u, v in edges]
    assert len(edges) == len(set(edges))
    Delta = max_degree(n, edges)
    if Delta == 0:
        return 0, {}
    K = Delta + 1
    phi = {}
    # inc[v][c] = neighbor w such that {v, w} has color c
    inc = [dict() for _ in range(n)]

    def set_color(u, v, c):
        e = norm_edge(u, v)
        if e in phi:
            old = phi[e]
            del inc[u][old]
            del inc[v][old]
        phi[e] = c
        inc[u][c] = v
        inc[v][c] = u

    def free_color(v):
        for c in range(K):
            if c not in inc[v]:
                return c
        raise AssertionError("No free color; exceeds Delta + 1")

    def invert_cd_path(start, c, d):
        # Maximal alternating c-d path starting at start (where c is free, or d is free).
        cur = start
        want = d if d in inc[start] else c
        path_edges = []
        while want in inc[cur]:
            nxt = inc[cur][want]
            path_edges.append((cur, nxt, want))
            cur = nxt
            want = c if want == d else d
        # Clear old colors along path first, then set swapped colors.
        for u, v, old_c in path_edges:
            e = norm_edge(u, v)
            del phi[e]
            del inc[u][old_c]
            del inc[v][old_c]
        for u, v, old_c in path_edges:
            new_c = d if old_c == c else c
            e = norm_edge(u, v)
            phi[e] = new_c
            inc[u][new_c] = v
            inc[v][new_c] = u

    for u, v in edges:
        # Build maximal fan starting with v around u.
        fan = [v]
        in_fan = {v}
        while True:
            last = fan[-1]
            c_free = free_color(last)
            if c_free not in inc[u]:
                break
            w = inc[u][c_free]
            if w in in_fan:
                break
            fan.append(w)
            in_fan.add(w)
        c = free_color(u)
        d = free_color(fan[-1])
        invert_cd_path(u, c, d)
        # Find smallest index j with d free at fan[j].
        j = 0
        while j < len(fan) and d in inc[fan[j]]:
            j += 1
        assert j < len(fan)
        # Rotate fan[0..j]: uncolor fan[1..j] then recolor (u, fan[i]) <- old color of (u, fan[i+1]), (u, fan[j]) <- d.
        old_cols = []
        for i in range(1, j + 1):
            w = fan[i]
            e = norm_edge(u, w)
            oc = phi[e]
            old_cols.append(oc)
            del phi[e]
            del inc[u][oc]
            del inc[w][oc]
        for i in range(j):
            set_color(u, fan[i], old_cols[i])
        set_color(u, fan[j], d)

    verify_proper_edge_coloring(n, edges, K, phi)
    return Delta, phi


def cograph_delta_partition_from_coloring(n, edges, Delta, phi):
    """Implements PROOF.md Steps 1-4 from a proper (Delta+1)-edge-coloring phi: E -> {0..Delta}."""
    edges = [norm_edge(u, v) for u, v in edges]
    verify_proper_edge_coloring(n, edges, Delta + 1, phi)
    if Delta == 0:
        assert not edges
        return []

    phi = dict(phi)
    # Step 1: check for unused color in 0..Delta-1 or empty extra class M.
    color_classes = [set() for _ in range(Delta + 1)]
    for e, c in phi.items():
        color_classes[c].add(e)

    if color_classes[Delta]:
        for c0 in range(Delta):
            if not color_classes[c0]:
                # Recolor all of M to c0 -> reduces to Case 1 (M empty).
                for e in color_classes[Delta]:
                    phi[e] = c0
                    color_classes[c0].add(e)
                color_classes[Delta].clear()
                break

    if not color_classes[Delta]:
        # Case 1: k <= Delta matchings. Split classes of size >= 2 if any empty class exists.
        parts = [sorted(color_classes[c]) for c in range(Delta)]
        for c in range(Delta):
            if not parts[c]:
                donor = max(range(Delta), key=lambda x: len(parts[x]))
                assert len(parts[donor]) >= 2
                parts[c].append(parts[donor].pop())
        return parts

    # Case 2: M != empty and every color 0..Delta-1 is nonempty.
    M = sorted(color_classes[Delta])
    inc = [dict() for _ in range(n)]
    for (u, v), c in phi.items():
        inc[u][c] = v
        inc[v][c] = u

    # Step 2: choose one missing color alpha(v) in {0..Delta-1} for each v in V(M).
    alpha = {}
    for u, v in M:
        for x in (u, v):
            miss = None
            for c in range(Delta):
                if c not in inc[x]:
                    miss = c
                    break
            assert miss is not None
            alpha[x] = miss

    f = {}
    M_prime = []
    for e in M:
        u, v = e
        if alpha[u] == alpha[v]:
            f[e] = alpha[u]
        else:
            M_prime.append(e)

    # Step 3: construct conflict multigraph H = (M', F) with coloring gamma.
    idx_of = {e: i for i, e in enumerate(M_prime)}
    m_edge_at = {}
    for e in M_prime:
        u, v = e
        m_edge_at[u] = e
        m_edge_at[v] = e

    # adj_H[i] holds list of (neighbor_index, color, edge_id)
    adj_H = [[] for _ in range(len(M_prime))]
    F_edges = []
    for c in range(Delta):
        for g in sorted(color_classes[c]):
            y, z = g
            if y in m_edge_at and z in m_edge_at:
                e1 = m_edge_at[y]
                e2 = m_edge_at[z]
                x1 = e1[1] if e1[0] == y else e1[0]
                x2 = e2[1] if e2[0] == z else e2[0]
                if alpha[x1] == c and alpha[x2] == c:
                    i = idx_of[e1]
                    j = idx_of[e2]
                    # Property 1: no self-loops, 4 distinct vertices
                    assert i != j
                    assert len({x1, y, z, x2}) == 4
                    hid = len(F_edges)
                    F_edges.append((i, j, c))
                    adj_H[i].append((j, c, hid))
                    adj_H[j].append((i, c, hid))

    # Properties 2 and 3: degree <= 2, distinct colors equal to L(e) when deg == 2.
    for i, e in enumerate(M_prime):
        u, v = e
        L_e = {alpha[u], alpha[v]}
        assert len(L_e) == 2
        assert len(adj_H[i]) <= 2
        cols = [col for _, col, _ in adj_H[i]]
        assert all(col in L_e for col in cols)
        assert len(cols) == len(set(cols))

    # Step 4: color each component of H.
    visited = [False] * len(M_prime)
    for start in range(len(M_prime)):
        if visited[start]:
            continue
        # Gather component vertices.
        comp = []
        stack = [start]
        visited[start] = True
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nxt, _, _ in adj_H[cur]:
                if not visited[nxt]:
                    visited[nxt] = True
                    stack.append(nxt)
        if len(comp) == 1:
            e = M_prime[comp[0]]
            f[e] = alpha[e[0]]
            continue
        endpoints = [v for v in comp if len(adj_H[v]) == 1]
        if endpoints:
            # Path component
            assert len(endpoints) == 2
            cur = endpoints[0]
            prev_hid = -1
            while True:
                nxts = [(nxt, col, hid) for nxt, col, hid in adj_H[cur] if hid != prev_hid]
                if not nxts:
                    in_col = adj_H[cur][0][1]
                    u, v = M_prime[cur]
                    f[M_prime[cur]] = alpha[u] if alpha[u] != in_col else alpha[v]
                    break
                assert len(nxts) == 1
                nxt, col, hid = nxts[0]
                f[M_prime[cur]] = col
                prev_hid = hid
                cur = nxt
        else:
            # Cycle component (including r = 2 parallel edges!)
            assert all(len(adj_H[v]) == 2 for v in comp)
            cur = comp[0]
            prev_hid = -1
            for _ in range(len(comp)):
                nxts = [(nxt, col, hid) for nxt, col, hid in adj_H[cur] if hid != prev_hid]
                nxt, col, hid = nxts[0]
                f[M_prime[cur]] = col
                prev_hid = hid
                cur = nxt
            assert cur == comp[0]

    # Verify (i) and (ii)
    for e in M_prime:
        assert f[e] in {alpha[e[0]], alpha[e[1]]}
    for i, j, col in F_edges:
        assert not (f[M_prime[i]] == col and f[M_prime[j]] == col)

    parts = [sorted(color_classes[c]) for c in range(Delta)]
    for e, c in f.items():
        parts[c].append(e)
    parts = [sorted(p) for p in parts]
    return parts


def has_induced_p4(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    for v in range(n):
        tv = adj[v]
        while tv:
            b1 = tv & -tv
            w = b1.bit_length() - 1
            tv ^= b1
            if w < v:
                continue
            # u adj v, u not adj w, x adj w, x not adj v, u != x, u not adj x
            u_mask = adj[v] & ~adj[w] & ~(1 << w)
            x_mask = adj[w] & ~adj[v] & ~(1 << v)
            tu = u_mask
            while tu:
                b2 = tu & -tu
                u = b2.bit_length() - 1
                tu ^= b2
                if x_mask & ~adj[u] & ~(1 << u):
                    return True
    return False


def verify_cograph_delta_partition(n, edges, Delta, parts):
    edge_set = {norm_edge(u, v) for u, v in edges}
    if Delta == 0:
        return len(edge_set) == 0 and len(parts) == 0, "ok" if (not edge_set and not parts) else "bad Delta=0"
    if len(parts) != Delta:
        return False, f"expected {Delta} parts, got {len(parts)}"
    seen = set()
    for c, p in enumerate(parts):
        if len(p) == 0:
            return False, f"part {c} empty"
        p_norm = []
        for u, v in p:
            e = norm_edge(u, v)
            if e not in edge_set:
                return False, f"edge {e} not in G"
            if e in seen:
                return False, f"edge {e} duplicated"
            seen.add(e)
            p_norm.append(e)
        # Check every connected component is K_1, K_2, or P_3 (max size <= 3, max deg <= 2, no triangle).
        adj = [set() for _ in range(n)]
        for u, v in p_norm:
            adj[u].add(v)
            adj[v].add(u)
        for v in range(n):
            if len(adj[v]) > 2:
                return False, f"vertex {v} has deg > 2 in part {c}"
        vis = [False] * n
        for s in range(n):
            if vis[s]:
                continue
            comp = []
            st = [s]
            vis[s] = True
            ec2 = 0
            while st:
                x = st.pop()
                comp.append(x)
                ec2 += len(adj[x])
                for y in adj[x]:
                    if not vis[y]:
                        vis[y] = True
                        st.append(y)
            ec = ec2 // 2
            if len(comp) > 3:
                return False, f"component size {len(comp)} > 3 in part {c}"
            if len(comp) == 3 and ec != 2:
                return False, f"3-vertex component is not P_3 (edges={ec}) in part {c}"
        if has_induced_p4(n, p_norm):
            return False, f"induced P_4 in part {c}"
    if seen != edge_set:
        return False, "missing edges"
    return True, "ok"


def main():
    # --- Suite 1: All nonempty simple graphs on n <= 4 vertices (exact exhaustive) ---
    s1_cnt = 0
    for n in [2, 3, 4]:
        all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m_max = len(all_pairs)
        for mask in range(1, 1 << m_max):
            edges = [all_pairs[b] for b in range(m_max) if (mask >> b) & 1]
            Delta, phi = misra_gries_edge_coloring(n, edges)
            parts = cograph_delta_partition_from_coloring(n, edges, Delta, phi)
            ok, msg = verify_cograph_delta_partition(n, edges, Delta, parts)
            assert ok, f"n={n}, edges={edges}: {msg}"
            s1_cnt += 1
    # Degenerate Delta = 0
    ok0, msg0 = verify_cograph_delta_partition(3, [], 0, [])
    assert ok0, msg0
    print(f"PASS Suite 1 (all nonempty graphs n<=4 + Delta=0): {s1_cnt} graphs")

    # --- Suite 2: Classic Class-2 & structured graphs ---
    named = []
    # Odd cycles C_5, C_7, C_9, C_11
    for n in [5, 7, 9, 11]:
        named.append((f"C_{n}", n, [(i, (i + 1) % n) for i in range(n)]))
    # Complete graphs K_3, K_5, K_7, K_9 (Class 2!)
    for n in [3, 5, 7, 9]:
        named.append((f"K_{n}", n, [(i, j) for i in range(n) for j in range(i + 1, n)]))
    # Petersen (10v, Delta=3, Class 2!)
    pet = [(0,1),(1,2),(2,3),(3,4),(4,0),(5,7),(7,9),(9,6),(6,8),(8,5),(0,5),(1,6),(2,7),(3,8),(4,9)]
    named.append(("Petersen", 10, pet))
    # Tietze (12v, Delta=3, Class 2!)
    tietze = [(1,2),(2,3),(3,4),(5,7),(7,9),(9,6),(6,8),(8,5),(1,6),(2,7),(3,8),(4,9),(0,10),(10,11),(11,0),(0,1),(10,4),(11,5)]
    named.append(("Tietze", 12, tietze))
    # Wheels W_n (n spokes + n-cycle)
    for n in [4, 5, 6, 7, 8]:
        we = [(0, i) for i in range(1, n + 1)] + [(i, 1 + (i % n)) for i in range(1, n + 1)]
        named.append((f"W_{n}", n + 1, we))
    # Overfull graph: K_7 minus 1 edge (Class 2!)
    k7_m1 = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i, j) != (0, 1)]
    named.append(("K_7-e", 7, k7_m1))
    # K_9 minus 2 disjoint edges (Class 2!)
    k9_m2 = [(i, j) for i in range(9) for j in range(i + 1, 9) if (i, j) not in {(0, 1), (2, 3)}]
    named.append(("K_9-2K_2", 9, k9_m2))
    # Hypercube Q_4 (16v, Delta=4)
    q4 = []
    for x in range(16):
        for b in range(4):
            y = x ^ (1 << b)
            if x < y:
                q4.append((x, y))
    named.append(("Q_4", 16, q4))
    # Single edge (Delta=1) and matching
    named.append(("K_2", 2, [(0, 1)]))
    named.append(("3K_2", 6, [(0, 1), (2, 3), (4, 5)]))

    for label, n, edges in named:
        Delta, phi = misra_gries_edge_coloring(n, edges)
        parts = cograph_delta_partition_from_coloring(n, edges, Delta, phi)
        ok, msg = verify_cograph_delta_partition(n, edges, Delta, parts)
        assert ok, f"{label}: {msg}"
    print(f"PASS Suite 2 (named/Class-2/structured graphs): {len(named)} graphs")

    # --- Suite 3: Adversarial synthetic (Delta+1)-colorings hitting all H structures ---
    adv_cases = []

    # (a) 2-cycle (parallel edges of distinct colors) with Delta=2.
    # Add no missing colors other than alpha(0)=0, alpha(1)=1, alpha(2)=1, alpha(3)=0.
    adv_cases.append(("2-cycle", 4, 2, {(1, 2): 0, (0, 3): 1, (0, 1): 2, (2, 3): 2}))

    # (b) Odd and even cycles of lengths r = 3, 4, 5, 6, 7 in H (Delta = r or 3).
    for r in [3, 4, 5, 6, 7]:
        Delta = 3 if r >= 3 else 2
        # Build r edges of M: (2i, 2i+1) with color Delta.
        # Connect 2i+1 to 2((i+1)%r) by color (i % Delta) — ensure consecutive colors differ!
        cols = [i % 2 for i in range(r)]
        if r % 2 == 1:
            cols[-1] = 2
        phi = {}
        for i in range(r):
            phi[norm_edge(2 * i, 2 * i + 1)] = Delta
            phi[norm_edge(2 * i + 1, 2 * ((i + 1) % r))] = cols[i]
        # Ensure every color in 0..Delta-1 is nonempty (for r>=3 with cols using 0,1,2 if odd, add dummy edge if color 2 unused)
        used = set(phi.values())
        nxt_v = 2 * r
        for c in range(Delta):
            if c not in used:
                phi[(nxt_v, nxt_v + 1)] = c
                nxt_v += 2
        adv_cases.append((f"{r}-cycle", nxt_v, Delta, phi))

    # (c) Path of length 5 in H (6 vertices of H = 6 edges of M), plus isolated H vertex and M_0 edge.
    phi_p = {}
    Delta = 3
    for i in range(6):
        phi_p[(2 * i, 2 * i + 1)] = Delta
    for i in range(5):
        phi_p[(2 * i + 1, 2 * i + 2)] = i % 2
    # Isolated M' edge (12, 13) + old color 2 edge (14, 15) + M_0 edge (16, 17)
    phi_p[(12, 13)] = Delta
    phi_p[(14, 15)] = 2
    phi_p[(16, 17)] = Delta
    # Give vertex 12 color 1 and 13 color 0 so alpha(12)=0, alpha(13)=1 (in M', isolated in H)
    phi_p[(12, 18)] = 1
    phi_p[(13, 19)] = 0
    adv_cases.append(("path5+iso+M0", 20, Delta, phi_p))

    # (d) Unused color in 0..Delta-1 while M != empty (Case 1 recoloring branch)
    adv_cases.append(("unused-color", 4, 3, {(0, 1): 0, (1, 2): 1, (2, 3): 3}))

    # (e) Delta = 1 with edge in color 1 (extra class)
    adv_cases.append(("Delta1-extra", 2, 1, {(0, 1): 1}))

    for label, n, Delta, phi in adv_cases:
        edges = sorted(phi.keys())
        parts = cograph_delta_partition_from_coloring(n, edges, Delta, phi)
        ok, msg = verify_cograph_delta_partition(n, edges, Delta, parts)
        assert ok, f"adv {label}: {msg}"
    print(f"PASS Suite 3 (adversarial H structures): {len(adv_cases)} cases")

    # --- Suite 4: Deterministic random graphs (Misra-Gries) + synthetic (Delta+1)-colorings ---
    state = 20261223
    def nxt(mod):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state % mod

    def shuffle(lst):
        for i in range(len(lst) - 1, 0, -1):
            j = nxt(i + 1)
            lst[i], lst[j] = lst[j], lst[i]

    for _ in range(500):
        n = 3 + nxt(14)
        p_num = 1 + nxt(7)  # edge prob p_num / 10
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if nxt(10) < p_num:
                    edges.append((i, j))
        if not edges:
            edges.append((0, 1))
        Delta, phi = misra_gries_edge_coloring(n, edges)
        parts = cograph_delta_partition_from_coloring(n, edges, Delta, phi)
        ok, msg = verify_cograph_delta_partition(n, edges, Delta, parts)
        assert ok, msg

    synth_checked = 0
    for _ in range(500):
        n = 4 + nxt(28)
        Delta = 1 + nxt(8)
        phi = {}
        used = set()
        for c in range(Delta + 1):
            verts = list(range(n))
            shuffle(verts)
            k = 1 + nxt(max(1, n // 2))
            for j in range(0, min(2 * k, n - 1), 2):
                e = norm_edge(verts[j], verts[j + 1])
                if e not in used:
                    used.add(e)
                    phi[e] = c
        # Trim M edges if any vertex exceeds degree Delta.
        deg = [0] * n
        for (u, v), c in phi.items():
            if c < Delta:
                deg[u] += 1
                deg[v] += 1
        for e in sorted(list(phi.keys())):
            if phi[e] == Delta:
                u, v = e
                if deg[u] >= Delta or deg[v] >= Delta:
                    del phi[e]
                else:
                    deg[u] += 1
                    deg[v] += 1
        if not phi:
            continue
        actual_D = max_degree(n, list(phi.keys()))
        if actual_D != Delta:
            continue
        parts = cograph_delta_partition_from_coloring(n, list(phi.keys()), Delta, phi)
        ok, msg = verify_cograph_delta_partition(n, list(phi.keys()), Delta, parts)
        assert ok, msg
        synth_checked += 1

    assert synth_checked >= 100
    print(f"PASS Suite 4 (500 random Misra-Gries + {synth_checked} synthetic (Delta+1)-colorings)")

    # --- Suite 5: Negative/corrupted-partition rejections ---
    p4_edges = [(0, 1), (1, 2), (2, 3)]
    assert has_induced_p4(4, p4_edges) is True
    assert verify_cograph_delta_partition(4, p4_edges, 2, [p4_edges, []])[0] is False
    assert verify_cograph_delta_partition(4, p4_edges, 1, [p4_edges])[0] is False
    assert verify_cograph_delta_partition(4, p4_edges, 2, [[(0, 1), (1, 2)], [(1, 2), (2, 3)]])[0] is False
    assert verify_cograph_delta_partition(4, p4_edges, 2, [[(0, 1)], [(2, 3)]])[0] is False
    assert verify_cograph_delta_partition(4, p4_edges, 2, [[(0, 1)], [(1, 2)], [(2, 3)]])[0] is False
    # Valid 2-partition of P_4
    assert verify_cograph_delta_partition(4, p4_edges, 2, [[(0, 1), (1, 2)], [(2, 3)]])[0] is True
    print("PASS Suite 5 (corrupted-partition rejections)")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
