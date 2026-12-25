"""Pure-integer verification for Cabello & Luksic (E-JC 18, 2011, #P49)
Section 4, Bullet 1: DBEA and STRONG-DBEA are NP-complete for every fixed
constant diameter D >= 3.

Zero floating-point, division, floor-division, exponentiation, or dynamic
execution constructs are used anywhere in this script.
"""

import ast
from collections import deque
import itertools
from pathlib import Path


def pow_int(base, exp):
    acc = 1
    for _ in range(exp):
        acc *= base
    return acc


def binom_row(m):
    row = [1]
    for _ in range(m):
        nxt = [1]
        for i in range(len(row) - 1):
            nxt.append(row[i] + row[i + 1])
        nxt.append(1)
        row = nxt
    return row


def bfs_distances(n_verts, adj, src):
    dist = [-1] * n_verts
    dist[src] = 0
    q = deque([src])
    while q:
        u = q.popleft()
        du = dist[u] + 1
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = du
                q.append(v)
    return dist


def all_pairs_stats(n_verts, adj):
    """Return (diam, dist_sums, dd_profiles) via exact integer BFS."""
    diam = 0
    dist_sums = []
    dd_profiles = []
    for u in range(n_verts):
        dist = bfs_distances(n_verts, adj, u)
        s = 0
        mx = 0
        counts = {}
        for d in dist:
            assert d >= 0, "Graph must be connected"
            s += d
            if d > mx:
                mx = d
            counts[d] = counts.get(d, 0) + 1
        if mx > diam:
            diam = mx
        dist_sums.append(s)
        dd_profiles.append(tuple(counts.get(r, 0) for r in range(mx + 1)))
    return diam, dist_sums, dd_profiles


def add_edge(adj, u, v):
    assert u != v, "Self-loop forbidden"
    assert v not in adj[u] and u not in adj[v], "Parallel edge forbidden"
    adj[u].add(v)
    adj[v].add(u)


def del_edge(adj, u, v):
    assert v in adj[u] and u in adj[v], "Missing edge to delete"
    adj[u].remove(v)
    adj[v].remove(u)


def cubic_k33():
    adj = [set() for _ in range(6)]
    for i in range(3):
        for j in range(3, 6):
            add_edge(adj, i, j)
    return 6, adj


def cubic_prism():
    adj = [set() for _ in range(6)]
    for u, v in [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]:
        add_edge(adj, u, v)
    return 6, adj


def cubic_q3():
    adj = [set() for _ in range(8)]
    for u in range(8):
        for bit in (1, 2, 4):
            v = u ^ bit
            if u < v:
                add_edge(adj, u, v)
    return 8, adj


def cubic_2k4():
    adj = [set() for _ in range(8)]
    for base in (0, 4):
        for i in range(4):
            for j in range(i + 1, 4):
                add_edge(adj, base + i, base + j)
    return 8, adj


def cubic_petersen():
    adj = [set() for _ in range(10)]
    for i in range(5):
        add_edge(adj, i, (i + 1) % 5)
        add_edge(adj, 5 + i, 5 + ((i + 2) % 5))
        add_edge(adj, i, 5 + i)
    return 10, adj


def verify_cubic(n, adj):
    assert len(adj) == n
    for u in range(n):
        assert len(adj[u]) == 3
        for v in adj[u]:
            assert u != v and u in adj[v]


def is_dominating_set(n, adj, subset):
    dom = set(subset)
    for u in subset:
        dom.update(adj[u])
    return len(dom) == n


def build_h_even(n, g_adj, k):
    """Construct H^even(G, k) with canonical ordering X0, A, B, C, z."""
    verify_cubic(n, g_adj)
    assert n >= 6 and n % 2 == 0
    assert 2 <= k and 2 * k <= n

    n_x = 2 * n
    n_a = 2 * n + 1
    n_b = 2 * n + 5 - 2 * k
    n_c = 2 * n - 1
    big_n = 8 * n - 2 * k + 6
    half_n = 4 * n - k + 3
    assert big_n == 2 * half_n
    assert big_n == n_x + n_a + n_b + n_c + 1

    off_g = 0
    off_gp = n
    off_a = n_x
    off_b = off_a + n_a
    off_c = off_b + n_b
    z_idx = off_c + n_c
    assert z_idx == big_n - 1

    adj = [set() for _ in range(big_n)]

    # 1. Copies G and G'
    for u in range(n):
        for v in g_adj[u]:
            if u < v:
                add_edge(adj, off_g + u, off_g + v)
                add_edge(adj, off_gp + u, off_gp + v)

    # 2. Cycle on A
    for i in range(n_a):
        add_edge(adj, off_a + i, off_a + ((i + 1) % n_a))

    # 3. 4-regular circulant on B
    for i in range(n_b):
        add_edge(adj, off_b + i, off_b + ((i + 1) % n_b))
        add_edge(adj, off_b + i, off_b + ((i + 2) % n_b))

    # 4. (2k - 2)-regular circulant on C
    for s in range(1, k):
        for i in range(n_c):
            add_edge(adj, off_c + i, off_c + ((i + s) % n_c))

    # 5. Complete joins: z <-> B, B <-> C, A <-> X0
    for i in range(n_b):
        add_edge(adj, z_idx, off_b + i)
    for i in range(n_b):
        for j in range(n_c):
            add_edge(adj, off_b + i, off_c + j)
    for i in range(n_a):
        for x in range(n_x):
            add_edge(adj, off_a + i, x)

    # 6. Between A and C (deleting {c0, c1} and {c2, c3})
    for i in range(n_c):
        add_edge(adj, off_a + i, off_c + i)
        add_edge(adj, off_a + i, off_c + ((i + 1) % n_c))
    del_edge(adj, off_c + 0, off_c + 1)
    del_edge(adj, off_c + 2, off_c + 3)
    add_edge(adj, off_a + n_c, off_c + 0)
    add_edge(adj, off_a + n_c, off_c + 1)
    add_edge(adj, off_a + n_c + 1, off_c + 2)
    add_edge(adj, off_a + n_c + 1, off_c + 3)

    # 7. Between A and B (deleting k - 2 disjoint edges in B)
    for i in range(n_b):
        add_edge(adj, off_a + i, off_b + i)
    for j in range(k - 2):
        del_edge(adj, off_b + 2 * j, off_b + 2 * j + 1)
        add_edge(adj, off_a + n_b + 2 * j, off_b + 2 * j)
        add_edge(adj, off_a + n_b + 2 * j + 1, off_b + 2 * j + 1)

    # Canonical sign partition: first half_n are '-' (0), last half_n are '+' (1)
    signs = [0] * half_n + [1] * half_n
    for x in range(n_x):
        assert signs[x] == 0
    assert signs[z_idx] == 1

    meta = {
        "N": big_n,
        "half_N": half_n,
        "n_x": n_x,
        "off_a": off_a,
        "off_b": off_b,
        "off_c": off_c,
        "z_idx": z_idx,
        "signs": signs,
    }
    return adj, meta


def build_circulant_r(n, k):
    """Build the explicit (2n + 5)-regular diameter-2 circulant R(n, k)."""
    assert n >= 6 and n % 2 == 0
    assert 2 <= k and 2 * k <= n
    big_n = 8 * n - 2 * k + 6
    half_n = 4 * n - k + 3
    assert big_n == 2 * half_n

    gens = list(range(1, n + 2)) + [2 * n + 3]
    steps = set()
    for g in gens:
        assert 0 < g < half_n
        steps.add(g)
        steps.add(big_n - g)
    steps.add(half_n)
    assert len(steps) == 2 * n + 5

    adj = [set() for _ in range(big_n)]
    for u in range(big_n):
        for s in steps:
            v = (u + s) % big_n
            if u < v:
                add_edge(adj, u, v)

    # Parity split: even -> '+' (1), odd -> '-' (0)
    signs = [1 if u % 2 == 0 else 0 for u in range(big_n)]
    return adj, signs


def build_gamma_tilde(n, g_adj, k, dim_d, m_param, add_dom_set=None):
    """Build sign-split Hamming blow-up Gamma~_D(G, k) with parameter M >= 2."""
    assert dim_d >= 3 and m_param >= 2
    h_adj, meta = build_h_even(n, g_adj, k)
    big_n = meta["N"]
    half_n = meta["half_N"]
    h_signs = meta["signs"]
    z_idx = meta["z_idx"]

    if add_dom_set is not None:
        dom = list(add_dom_set)
        assert len(dom) == k
        assert is_dominating_set(n, g_adj, dom)
        dom_set = set(dom)
        for u in dom:
            add_edge(h_adj, z_idx, u)
            add_edge(h_adj, z_idx, n + u)
        for v in range(n):
            if v not in dom_set:
                add_edge(h_adj, v, n + v)

    r_adj, r_signs = build_circulant_r(n, k)

    q_verts = list(itertools.product(range(m_param), repeat=dim_d - 1))
    num_q = len(q_verts)
    assert num_q == pow_int(m_param, dim_d - 1)
    q0 = tuple([0] * (dim_d - 1))
    assert q_verts[0] == q0

    total_v = num_q * big_n
    adj = [set() for _ in range(total_v)]
    v_signs = [0] * total_v
    layer_halves = []

    for qi in range(num_q):
        base = qi * big_n
        local_adj = h_adj if qi == 0 else r_adj
        local_signs = h_signs if qi == 0 else r_signs
        neg_half = []
        pos_half = []
        for u in range(big_n):
            s = local_signs[u]
            v_signs[base + u] = s
            if s == 0:
                neg_half.append(base + u)
            else:
                pos_half.append(base + u)
            for v in local_adj[u]:
                if u < v:
                    add_edge(adj, base + u, base + v)
        assert len(neg_half) == half_n and len(pos_half) == half_n
        layer_halves.append((neg_half, pos_half))

    # Inter-layer complete bipartite joins between matching sign halves
    for i in range(num_q):
        qi = q_verts[i]
        for j in range(i + 1, num_q):
            qj = q_verts[j]
            diffs = 0
            for c in range(dim_d - 1):
                if qi[c] != qj[c]:
                    diffs += 1
            if diffs == 1:
                for side in (0, 1):
                    for u in layer_halves[i][side]:
                        for v in layer_halves[j][side]:
                            add_edge(adj, u, v)

    return total_v, adj, q_verts, v_signs, meta


def suite1_h_even():
    """Verify H^even(G, k) on five cubic graphs across valid k values."""
    instances = [
        ("K3,3", cubic_k33(), [2, 3], [0, 3]),
        ("Prism", cubic_prism(), [2, 3], [0, 4]),
        ("Q3", cubic_q3(), [2, 3, 4], [0, 7]),
        ("2K4", cubic_2k4(), [2, 3, 4], [0, 4]),
        ("Petersen", cubic_petersen(), [2, 3, 4, 5], [0, 2, 6]),
    ]
    checked = 0
    for name, (n, g_adj), ks, base_dom in instances:
        assert is_dominating_set(n, g_adj, base_dom), f"Bad dom set on {name}"
        for k in ks:
            adj, meta = build_h_even(n, g_adj, k)
            big_n = meta["N"]
            n_x = meta["n_x"]
            z_idx = meta["z_idx"]
            signs = meta["signs"]

            # Degree checks
            for x in range(n_x):
                assert len(adj[x]) == 2 * n + 4
            for w in range(n_x, z_idx):
                assert len(adj[w]) == 2 * n + 5
            assert len(adj[z_idx]) == 2 * n + 5 - 2 * k

            # All-pairs distance checks
            expected_dw = 14 * n - 4 * k + 5
            for u in range(big_n):
                dist = bfs_distances(big_n, adj, u)
                dsum = sum(dist)
                for v in range(big_n):
                    if (u == z_idx and v < n_x) or (v == z_idx and u < n_x):
                        assert dist[v] == 3
                    else:
                        assert 0 <= dist[v] <= 2
                    if signs[u] == signs[v]:
                        assert dist[v] <= 2
                if u < n_x:
                    assert dsum == expected_dw + 2
                elif u == z_idx:
                    assert dsum == expected_dw + 2 * n + 2 * k
                else:
                    assert dsum == expected_dw

            # Forward check whenever k >= len(base_dom)
            if k >= len(base_dom):
                dom = list(base_dom)
                for v in range(n):
                    if len(dom) < k and v not in dom:
                        dom.append(v)
                assert len(dom) == k
                dom_set = set(dom)
                for u in dom:
                    add_edge(adj, z_idx, u)
                    add_edge(adj, z_idx, n + u)
                for v in range(n):
                    if v not in dom_set:
                        add_edge(adj, v, n + v)
                for u in range(big_n):
                    assert len(adj[u]) == 2 * n + 5
                diam, dsums, profiles = all_pairs_stats(big_n, adj)
                assert diam == 2
                assert len(set(dsums)) == 1 and dsums[0] == expected_dw
                assert len(set(profiles)) == 1
                assert profiles[0] == (1, 2 * n + 5, big_n - 2 * n - 6)
            checked += 1
    print(f"SUITE1_OK checked_h_even_configs={checked}")


def suite2_circulant_r():
    """Verify R(n, k) for all even n in {6..16} and 2 <= k <= n/2."""
    checked = 0
    for n in range(6, 17, 2):
        for k in range(2, n):
            if 2 * k > n:
                break
            adj, signs = build_circulant_r(n, k)
            big_n = 8 * n - 2 * k + 6
            half_n = 4 * n - k + 3
            assert len(adj) == big_n
            assert signs.count(0) == half_n and signs.count(1) == half_n

            for u in range(big_n):
                assert len(adj[u]) == 2 * n + 5
                has_opp = False
                for v in adj[u]:
                    if signs[v] != signs[u]:
                        has_opp = True
                        break
                assert has_opp, "Missing cross-parity neighbor"

            # By vertex-transitivity, BFS from 0 checks all distances
            dist0 = bfs_distances(big_n, adj, 0)
            assert max(dist0) == 2
            assert sum(dist0) == 14 * n - 4 * k + 5
            checked += 1
    print(f"SUITE2_OK checked_circulants={checked}")


def suite3_gamma_tilde():
    """Verify exact distances, diameter D, d*, and DDR profile on Gamma~_D."""
    configs = [
        ("K3,3_D3_M3", cubic_k33(), 2, [0, 3], 3, 3),
        ("K3,3_D4_M2", cubic_k33(), 2, [0, 3], 4, 2),
        ("Q3_D4_M2", cubic_q3(), 2, [0, 7], 4, 2),
        ("2K4_D4_M2", cubic_2k4(), 2, [0, 4], 4, 2),
        ("K3,3_D5_M2", cubic_k33(), 2, [0, 3], 5, 2),
    ]
    for label, (n, g_adj), k, dom, dim_d, m_param in configs:
        total_v, adj, q_verts, v_signs, meta = build_gamma_tilde(
            n, g_adj, k, dim_d, m_param, add_dom_set=None
        )
        big_n = meta["N"]
        half_n = meta["half_N"]
        n_x = meta["n_x"]
        z_idx = meta["z_idx"]

        s_ext = (
            big_n * (dim_d - 1) * (m_param - 1) * pow_int(m_param, dim_d - 2)
            + half_n * (pow_int(m_param, dim_d - 1) - 1)
        )
        d_star = s_ext + (14 * n - 4 * k + 5)

        # Build exact (layer_idx, local_idx) lookup tables without '//'
        layer_of = []
        local_of = []
        for qi in range(len(q_verts)):
            layer_of.extend([qi] * big_n)
            local_of.extend(range(big_n))

        # Precompute exact intra-layer distance tables for H^even and R(n, k)
        h_adj0, _ = build_h_even(n, g_adj, k)
        r_adj0, _ = build_circulant_r(n, k)
        h_dist0 = [bfs_distances(big_n, h_adj0, u) for u in range(big_n)]
        r_dist0 = [bfs_distances(big_n, r_adj0, u) for u in range(big_n)]

        # Precompute Hamming distances on Q
        num_q = len(q_verts)
        q_dist = [[0] * num_q for _ in range(num_q)]
        for i in range(num_q):
            for j in range(num_q):
                dq = 0
                for c in range(dim_d - 1):
                    if q_verts[i][c] != q_verts[j][c]:
                        dq += 1
                q_dist[i][j] = dq

        # Verify Lemma 4 on EVERY single vertex pair (u_global, v_global)
        diam = 0
        dsums = []
        for u_global in range(total_v):
            dist = bfs_distances(total_v, adj, u_global)
            qi = layer_of[u_global]
            lu = local_of[u_global]
            su = v_signs[u_global]
            s = 0
            for v_global in range(total_v):
                qj = layer_of[v_global]
                lv = local_of[v_global]
                if qi != qj:
                    expected = q_dist[qi][qj] + (1 if su != v_signs[v_global] else 0)
                elif qi == 0:
                    expected = h_dist0[lu][lv]
                else:
                    expected = r_dist0[lu][lv]
                d_uv = dist[v_global]
                assert d_uv == expected, f"{label}: Lemma 4 mismatch at ({u_global},{v_global})"
                s += d_uv
                if d_uv > diam:
                    diam = d_uv
            dsums.append(s)
        assert diam == dim_d, f"{label}: expected diam {dim_d}, got {diam}"

        # Verify exact distance-sum profile of Gamma~_D
        for v_global in range(total_v):
            if v_global < n_x:
                assert dsums[v_global] == d_star + 2
            elif v_global == z_idx:
                assert dsums[v_global] == d_star + 2 * n + 2 * k
            else:
                assert dsums[v_global] == d_star

        # Forward direction: Gamma~_D + F* satisfies Lemma 4 and is DDR of diameter D
        total_v2, adj2, _, _, _ = build_gamma_tilde(
            n, g_adj, k, dim_d, m_param, add_dom_set=dom
        )
        assert total_v2 == total_v

        h_adj_f = [set(nbrs) for nbrs in h_adj0]
        dom_set = set(dom)
        for u in dom:
            add_edge(h_adj_f, z_idx, u)
            add_edge(h_adj_f, z_idx, n + u)
        for v in range(n):
            if v not in dom_set:
                add_edge(h_adj_f, v, n + v)
        h_dist_f = [bfs_distances(big_n, h_adj_f, u) for u in range(big_n)]

        diam2 = 0
        dsums2 = []
        profiles2 = []
        for u_global in range(total_v2):
            dist = bfs_distances(total_v2, adj2, u_global)
            qi = layer_of[u_global]
            lu = local_of[u_global]
            su = v_signs[u_global]
            s = 0
            mx = 0
            counts = {}
            for v_global in range(total_v2):
                qj = layer_of[v_global]
                lv = local_of[v_global]
                if qi != qj:
                    expected = q_dist[qi][qj] + (1 if su != v_signs[v_global] else 0)
                elif qi == 0:
                    expected = h_dist_f[lu][lv]
                else:
                    expected = r_dist0[lu][lv]
                d_uv = dist[v_global]
                assert d_uv == expected, f"{label}+F*: Lemma 4 mismatch at ({u_global},{v_global})"
                s += d_uv
                if d_uv > mx:
                    mx = d_uv
                counts[d_uv] = counts.get(d_uv, 0) + 1
            if mx > diam2:
                diam2 = mx
            dsums2.append(s)
            profiles2.append(tuple(counts.get(r, 0) for r in range(mx + 1)))
        assert diam2 == dim_d
        assert len(set(dsums2)) == 1 and dsums2[0] == d_star
        assert len(set(profiles2)) == 1

        # Match closed-form DDR vector (d_0, d_1, ..., d_D)
        b_row = binom_row(dim_d - 1)
        c_vals = [b_row[r] * pow_int(m_param - 1, r) for r in range(dim_d)]
        c_vals.append(0)
        expected_dd = [0] * (dim_d + 1)
        expected_dd[0] = 1
        expected_dd[1] = (2 * n + 5) + c_vals[1] * half_n
        expected_dd[2] = (big_n - 2 * n - 6) + (c_vals[2] + c_vals[1]) * half_n
        for r in range(3, dim_d):
            expected_dd[r] = (c_vals[r] + c_vals[r - 1]) * half_n
        expected_dd[dim_d] = c_vals[dim_d - 1] * half_n
        assert sum(expected_dd) == total_v2
        assert profiles2[0] == tuple(expected_dd)

    print(f"SUITE3_OK verified_blowups={len(configs)}")


def suite4_shield_petersen_and_boundaries():
    """Verify Shield Lemma on adversarial cross-layer chord, Petersen NO-instance,
    and constant-size diameter-D boundary gadgets C_{2D} and P_{D+1}.
    """
    # 1. Explicit Shield Lemma test on Gamma~_4(K_{3,3}, 2) with M = 3 (1,350 vertices)
    n, g_adj = cubic_k33()
    k = 2
    dim_d = 4
    m_param = 3
    total_v, adj, q_verts, v_signs, meta = build_gamma_tilde(
        n, g_adj, k, dim_d, m_param, add_dom_set=None
    )
    big_n = meta["N"]
    z_idx = meta["z_idx"]

    q_target_idx = q_verts.index((1, 1, 1))
    q_shield_idx = q_verts.index((2, 2, 2))
    p1 = z_idx  # in L_{q0}^+
    # Pick an opposite-sign vertex in L_{(1,1,1)}^- so original distance is D = 4
    p2 = q_target_idx * big_n + 1  # odd index in R => '-'
    assert v_signs[p1] == 1 and v_signs[p2] == 0

    w_star = q_shield_idx * big_n + 0  # even index in R => '+'
    assert v_signs[w_star] == 1

    dist_w_before = bfs_distances(total_v, adj, w_star)
    dist_p1_before = bfs_distances(total_v, adj, p1)
    assert dist_p1_before[p2] == 4
    assert dist_w_before[p1] == 3 and dist_w_before[p2] == 4
    assert abs(dist_w_before[p1] - dist_w_before[p2]) <= 1

    # Add adversarial diameter-4 cross-layer chord {p1, p2}
    add_edge(adj, p1, p2)
    dist_w_after = bfs_distances(total_v, adj, w_star)
    dist_p1_after = bfs_distances(total_v, adj, p1)
    assert dist_p1_after[p2] == 1
    assert dist_w_after == dist_w_before
    assert sum(dist_w_after) == sum(dist_w_before)

    # 2. Petersen graph NO-instance for k = 2 (n = 10, gamma(P) = 3)
    np, p_adj = cubic_petersen()
    dom2_count = 0
    for comb in itertools.combinations(range(np), 2):
        if is_dominating_set(np, p_adj, comb):
            dom2_count += 1
    assert dom2_count == 0
    assert is_dominating_set(np, p_adj, [0, 2, 6])

    # Build P U P' (20 vertices) and verify 0 subsets of size 2k = 4 dominate P U P'
    pp_adj = [set() for _ in range(2 * np)]
    for u in range(np):
        for v in p_adj[u]:
            if u < v:
                add_edge(pp_adj, u, v)
                add_edge(pp_adj, np + u, np + v)
    dom4_count = 0
    total_4sets = 0
    for comb in itertools.combinations(range(2 * np), 4):
        total_4sets += 1
        if is_dominating_set(2 * np, pp_adj, comb):
            dom4_count += 1
    assert total_4sets == 4845 and dom4_count == 0

    # Verify Gamma~_4(Petersen, 2) with M = 2 (656 vertices) has diam 4 and exact d*
    pv, padj, _, _, pmeta = build_gamma_tilde(np, p_adj, 2, 4, 2, add_dom_set=None)
    assert pv == 8 * 82
    pdiam, pdsums, _ = all_pairs_stats(pv, padj)
    p_sext = 82 * 3 * 1 * 4 + 41 * 7
    p_dstar = p_sext + (14 * 10 - 4 * 2 + 5)
    assert pdiam == 4
    assert pdsums[pmeta["z_idx"]] == p_dstar + 2 * 10 + 4
    assert pdsums[0] == p_dstar + 2
    assert pdsums[pmeta["off_a"]] == p_dstar

    # 3. Constant-size boundary gadgets C_{2D} (YES) and P_{D+1} (NO) for D in {3..6}
    for dim_d in (3, 4, 5, 6):
        # C_{2D}
        cn = 2 * dim_d
        cadj = [set() for _ in range(cn)]
        for i in range(cn):
            add_edge(cadj, i, (i + 1) % cn)
        cdiam, cdsums, cprofs = all_pairs_stats(cn, cadj)
        assert cdiam == dim_d and len(set(cdsums)) == 1 and len(set(cprofs)) == 1

        # P_{D+1}
        pn = dim_d + 1
        padj_b = [set() for _ in range(pn)]
        for i in range(pn - 1):
            add_edge(padj_b, i, i + 1)
        bdiam, bdsums, _ = all_pairs_stats(pn, padj_b)
        assert bdiam == dim_d and bdsums[0] - bdsums[1] == dim_d - 1 and bdsums[0] > bdsums[1]

    print(
        f"SUITE4_OK shield_v={total_v} petersen_4sets={total_4sets} "
        f"petersen_dom4={dom4_count} petersen_blowup_v={pv}"
    )


def ast_self_audit():
    """Verify strict pure-integer hygiene across this source file."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)

    allowed_imports = {"ast", "collections", "itertools", "pathlib"}
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "eval",
        "exec",
        "compile",
        "__import__",
        "math",
        "cmath",
        "decimal",
        "fractions",
        "truediv",
        "floordiv",
        "pow",
    }
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Pow)

    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    violations.append((node.lineno, f"import {alias.name}"))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed_imports:
                violations.append((node.lineno, f"from {node.module} import ..."))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, forbidden_ops):
                violations.append((node.lineno, f"op {type(node.op).__name__}"))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                violations.append((node.lineno, f"const {type(node.value).__name__}"))
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                violations.append((node.lineno, f"name {node.id}"))
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_names:
                violations.append((node.lineno, f"attr {node.attr}"))

    assert not violations, f"AST self-audit violations: {violations}"
    print(f"AST_SELF_AUDIT=PASS imports={sorted(allowed_imports)}")


def main():
    ast_self_audit()
    suite1_h_even()
    suite2_circulant_r()
    suite3_gamma_tilde()
    suite4_shield_petersen_and_boundaries()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
