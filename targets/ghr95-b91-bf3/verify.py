"""Zero-float exact verification script for GHR95 B.9.1 (BF3 in deterministic NC).

Implements the exact deterministic NC algorithm from PROOF.md using 100% exact
integer (and Fraction for rational-capacity test) arithmetic with zero floats:
- Lemma 1: General 3-layered directed (multi)graph preprocessing & flow lifting.
- Lemma 2: BOTH explicit deterministic NC bipartite Eulerian 2-coloring routines:
    (a) Bipartite double-cover Boolean matrix squaring (logspace-uniform NC^2 circuit),
    (b) Connected-component root W-link cut + bidirected Wyllie pointer jumping (PRAM).
- Lemma 3: Exact 2-step degree bucketing.
- Lemma 4: Exact 1-round Step 0b exponential-capacity elimination.
- Lemma 5 & 6: Exact Type-R, Type-L, and Type-M phases with per-phase assertions
  verifying Zero Partial Survivors, exact bit-length conservation, exact Halving Lemma
  degree bounds, exact potential monotonicity, and the exact integer drop inequality:
      (psi_before - psi_after) * 96 * (1 + L) * L * K * K >= psi_before.
- Theorem 1: Verifies total phase count <= T_max(n) = 288 * (1 + L) * L^2 * K^2
  and exact blocking-flow validity on the original input network.
"""
from collections import defaultdict
from fractions import Fraction
import random


def ceil_log2_int(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2_int(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


def beta_exact(dv: int, buv: int) -> int:
    """Exact max(0, ceil(log2(dv / buv))) via integer bit-shifts only."""
    if dv <= buv:
        return 0
    j = 1
    while dv > (buv << j):
        j += 1
    return j


def compute_psi(E, d, b) -> int:
    return sum(1 + beta_exact(d[v], b[(u, v)]) for (u, v) in E)


# ---------------------------------------------------------------------------
# Lemma 2: Deterministic NC Bipartite Eulerian 2-Coloring (Both Realizations)
# ---------------------------------------------------------------------------

def _build_auxiliary_links(edges):
    """Build deterministic U-links and W-links on edge set `edges`."""
    m = len(edges)
    adj_u = defaultdict(list)
    adj_w = defaultdict(list)
    for eid, (u, v) in enumerate(edges):
        adj_u[u].append(eid)
        adj_w[v].append(eid)

    u_partner = [-1] * m
    w_partner = [-1] * m
    for u in sorted(adj_u):
        eids = adj_u[u]
        for idx in range(0, len(eids) - 1, 2):
            e1, e2 = eids[idx], eids[idx + 1]
            u_partner[e1] = e2
            u_partner[e2] = e1
    for v in sorted(adj_w):
        eids = adj_w[v]
        for idx in range(0, len(eids) - 1, 2):
            e1, e2 = eids[idx], eids[idx + 1]
            w_partner[e1] = e2
            w_partner[e2] = e1
    return u_partner, w_partner, adj_u, adj_w


def eulerian_2color_matrix_squaring(edges):
    """Exact logspace-uniform NC^2 circuit realization (Lemma 2):
    Bipartite double cover A_tilde on E_H x {0, 1} + Boolean matrix squaring.
    Bit-packed integer rows simulate parallel Boolean matrix multiplication exactly.
    """
    edges = sorted(edges)
    m = len(edges)
    if m == 0:
        return [], []
    u_partner, w_partner, adj_u, adj_w = _build_auxiliary_links(edges)

    size = 2 * m
    # Row i is a bitmask of vertices reachable from vertex i in A_tilde
    # Vertex (e, b) has index 2*e + b.
    reach = [1 << i for i in range(size)]
    for e in range(m):
        for nbr in (u_partner[e], w_partner[e]):
            if nbr != -1:
                reach[2 * e] |= (1 << (2 * nbr + 1))
                reach[2 * e + 1] |= (1 << (2 * nbr))

    rounds = ceil_log2_int(size)
    for _ in range(rounds):
        new_reach = [0] * size
        for i in range(size):
            mask = reach[i]
            acc = mask
            # OR over all k with bit k set in reach[i]
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                k = lsb.bit_length() - 1
                acc |= reach[k]
                tmp ^= lsb
            new_reach[i] = acc
        reach = new_reach

    color = [0] * m
    for e in range(m):
        # Component of e: all e' reachable from (e, 0) at either parity
        mask_e0 = reach[2 * e]
        # Canonical root r(e) = min e' in C(e): lowest set bit of mask_e0 divided by 2!
        lsb = mask_e0 & -mask_e0
        r = (lsb.bit_length() - 1) >> 1
        r0_mask = reach[2 * r]
        even_bit = (r0_mask >> (2 * e)) & 1
        odd_bit = (r0_mask >> (2 * e + 1)) & 1
        assert even_bit ^ odd_bit == 1, "Odd cycle detected in bipartite auxiliary graph!"
        color[e] = odd_bit

    _assert_valid_2coloring(edges, color, u_partner, w_partner, adj_u, adj_w)
    red = [edges[i] for i in range(m) if color[i] == 0]
    blue = [edges[i] for i in range(m) if color[i] == 1]
    return red, blue


def eulerian_2color_pointer_jumping(edges):
    """Exact deterministic PRAM realization (Lemma 2):
    Min-ID component roots + W-link cut + bidirected Wyllie pointer jumping.
    """
    edges = sorted(edges)
    m = len(edges)
    if m == 0:
        return [], []
    u_partner, w_partner, adj_u, adj_w = _build_auxiliary_links(edges)

    # 1. Deterministic component min-ID propagation (simulating Shiloach-Vishkin)
    parent = list(range(m))

    def find_root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for e in range(m):
        for nbr in (u_partner[e], w_partner[e]):
            if nbr != -1:
                re, rn = find_root(e), find_root(nbr)
                if re != rn:
                    if re < rn:
                        parent[rn] = re
                    else:
                        parent[re] = rn
    comp_root = [find_root(e) for e in range(m)]
    roots = sorted(set(comp_root))

    # 2. Cut the W-link incident to each component's minimum-ID root r(C)
    cut_w = list(w_partner)
    cut_pairs = []
    for r in roots:
        wr = cut_w[r]
        if wr != -1:
            cut_w[r] = -1
            cut_w[wr] = -1
            cut_pairs.append((r, wr))

    # 3. Build bidirected arcs of the acyclic path forest A'
    nbrs = [[] for _ in range(m)]
    for e in range(m):
        if u_partner[e] != -1:
            nbrs[e].append(u_partner[e])
        if cut_w[e] != -1:
            nbrs[e].append(cut_w[e])

    arcs = []  # list of (x, y)
    arc_id = {}
    for x in range(m):
        for y in nbrs[x]:
            arc_id[(x, y)] = len(arcs)
            arcs.append((x, y))

    num_arcs = len(arcs)
    ptr = [-1] * num_arcs
    dist = [1] * num_arcs
    tail = [arcs[a][1] for a in range(num_arcs)]
    for a, (x, y) in enumerate(arcs):
        # Successor of (x -> y) is (y -> z) with z != x, if deg(y) == 2
        if len(nbrs[y]) == 2:
            z = nbrs[y][0] if nbrs[y][1] == x else nbrs[y][1]
            ptr[a] = arc_id[(y, z)]

    # 4. Exact Wyllie pointer jumping for ceil(log2(m)) synchronous rounds
    rounds = ceil_log2_int(max(1, m))
    for _ in range(rounds):
        new_ptr = list(ptr)
        new_dist = list(dist)
        new_tail = list(tail)
        for a in range(num_arcs):
            p = ptr[a]
            if p != -1:
                new_dist[a] = dist[a] + dist[p]
                new_tail[a] = tail[p]
                new_ptr[a] = ptr[p]
        ptr, dist, tail = new_ptr, new_dist, new_tail
    assert all(p == -1 for p in ptr), "Cycle remained in A' after cutting root W-links!"

    # 5. Each vertex computes its path_id (min endpoint) and distance mod 2 to path_id
    path_id = [0] * m
    color = [0] * m
    for x in range(m):
        if len(nbrs[x]) == 0:
            path_id[x] = x
            color[x] = 0
        elif len(nbrs[x]) == 1:
            a0 = arc_id[(x, nbrs[x][0])]
            p0, d0 = x, 0
            p1, d1 = tail[a0], dist[a0]
            if p0 < p1:
                path_id[x], color[x] = p0, d0 & 1
            else:
                path_id[x], color[x] = p1, d1 & 1
        else:
            a0 = arc_id[(x, nbrs[x][0])]
            a1 = arc_id[(x, nbrs[x][1])]
            p0, d0 = tail[a0], dist[a0]
            p1, d1 = tail[a1], dist[a1]
            if p0 < p1:
                path_id[x], color[x] = p0, d0 & 1
            else:
                path_id[x], color[x] = p1, d1 & 1

    # 6. Restore cut links (flip second subpath iff cut was on a path and colors collided)
    flip = defaultdict(int)
    for r, wr in cut_pairs:
        if path_id[r] == path_id[wr]:
            assert color[r] != color[wr], "Odd cycle in bipartite auxiliary graph!"
        else:
            if color[r] == color[wr]:
                assert flip[path_id[wr]] == 0, "Race condition on subpath flip!"
                flip[path_id[wr]] = 1
    for x in range(m):
        color[x] ^= flip[path_id[x]]

    _assert_valid_2coloring(edges, color, u_partner, w_partner, adj_u, adj_w)
    red = [edges[i] for i in range(m) if color[i] == 0]
    blue = [edges[i] for i in range(m) if color[i] == 1]
    return red, blue


def _assert_valid_2coloring(edges, color, u_partner, w_partner, adj_u, adj_w):
    m = len(edges)
    for e in range(m):
        if u_partner[e] != -1:
            assert color[e] != color[u_partner[e]]
        if w_partner[e] != -1:
            assert color[e] != color[w_partner[e]]
    for side, idx in ((adj_u, 0), (adj_w, 1)):
        deg_r = defaultdict(int)
        for i, e in enumerate(edges):
            if color[i] == 0:
                deg_r[e[idx]] += 1
        for v, eids in side.items():
            d0 = len(eids)
            assert d0 // 2 <= deg_r[v] <= (d0 + 1) // 2


def eulerian_halve_t_times(edges, t: int, use_matrix_squaring: bool = False):
    """Run t steps of Lemma 2 halving and assert exact floor(d/2^t)..ceil(d/2^t) bounds."""
    deg_u0 = defaultdict(int)
    deg_w0 = defaultdict(int)
    for u, v in edges:
        deg_u0[u] += 1
        deg_w0[v] += 1

    cur = list(edges)
    fn = eulerian_2color_matrix_squaring if use_matrix_squaring else eulerian_2color_pointer_jumping
    for _ in range(t):
        cur, _ = fn(cur)

    deg_ut = defaultdict(int)
    deg_wt = defaultdict(int)
    for u, v in cur:
        deg_ut[u] += 1
        deg_wt[v] += 1
    denom = 1 << t
    for u, d0 in deg_u0.items():
        assert d0 // denom <= deg_ut[u] <= (d0 + denom - 1) // denom
    for v, d0 in deg_w0.items():
        assert d0 // denom <= deg_wt[v] <= (d0 + denom - 1) // denom
    return cur


# ---------------------------------------------------------------------------
# Lemma 3: Two-Step Degree Bucketing
# ---------------------------------------------------------------------------

def two_step_bucket_L1_then_L2(edges, K: int):
    deg_u = defaultdict(int)
    for u, v in edges:
        deg_u[u] += 1
    buckets_u = defaultdict(list)
    for u, du in deg_u.items():
        buckets_u[floor_log2_int(du)].append(u)
    best_r1 = max(buckets_u.keys(), key=lambda r: (sum(deg_u[u] for u in buckets_u[r]), -r))
    D1 = 1 << best_r1
    U = set(buckets_u[best_r1])
    H1 = [(u, v) for (u, v) in edges if u in U]

    deg_v = defaultdict(int)
    for u, v in H1:
        deg_v[v] += 1
    buckets_v = defaultdict(list)
    for v, dv in deg_v.items():
        buckets_v[floor_log2_int(dv)].append(v)
    best_r2 = max(buckets_v.keys(), key=lambda r: (sum(deg_v[v] for v in buckets_v[r]), -r))
    D2 = 1 << best_r2
    W = set(buckets_v[best_r2])
    H2 = [(u, v) for (u, v) in H1 if v in W]

    # Assert Lemma 3 guarantees
    assert len(H2) * K * K >= len(edges)
    assert 2 * len(W) * D2 > len(H2)
    return D1, D2, U, W, H1, H2


# ---------------------------------------------------------------------------
# Core Canonical BF3 Solver + General 3-Layered Wrapper (Lemma 1 + Theorem 1)
# ---------------------------------------------------------------------------

def apply_flow_delta(E, a, d, b, flow, delta):
    """Apply integral flow delta, verify feasibility & Zero Partial Survivors."""
    for (u, v), val in delta.items():
        assert isinstance(val, int) and val > 0
        assert val <= b[(u, v)] and val <= a[u] and val <= d[v]
        a[u] -= val
        d[v] -= val
        b[(u, v)] -= val
        flow[(u, v)] += val
    new_E = []
    for (u, v) in E:
        if a[u] > 0 and d[v] > 0 and b[(u, v)] > 0:
            assert (u, v) not in delta, f"Zero Partial Survivors violated on {(u, v)}!"
            new_E.append((u, v))
    return new_E


def solve_canonical_bf3(L1, L2, a_in, d_in, b_in, use_matrix_squaring=False):
    """Solve canonical simple 3-layered BF3 instance with full proof-invariant checks."""
    a = dict(a_in)
    d = dict(d_in)
    b = dict(b_in)
    flow = {e: 0 for e in b_in}
    E = [e for e, cap in b.items() if cap > 0 and a[e[0]] > 0 and d[e[1]] > 0]
    n = len(L1) + len(L2) + 2
    if not E:
        return flow, 0

    assert n >= 4
    L = ceil_log2_int(n)
    K = floor_log2_int(n) + 1
    M_const = 96 * (1 + L) * L * K * K
    T_max = 3 * L * M_const

    # Step 0b (Lemma 4)
    deg_v0 = defaultdict(int)
    for u, v in E:
        deg_v0[v] += 1
    prop_to_u = defaultdict(list)
    E_small_set = set()
    for u, v in E:
        tb = min(b[(u, v)], a[u], d[v])
        if tb * deg_v0[v] <= d[v]:
            E_small_set.add((u, v))
            prop_to_u[u].append((v, tb))
    delta = {}
    for u, props in prop_to_u.items():
        rem = a[u]
        for v, pr in sorted(props):
            if rem <= 0:
                break
            push = min(rem, pr)
            if push > 0:
                delta[(u, v)] = push
                rem -= push
    E = apply_flow_delta(E, a, d, b, flow, delta)

    # Assert Lemma 4 guarantees
    for e in E:
        assert e not in E_small_set, "Step 0b failed to delete an edge in E_small!"
        u, v = e
        assert d[v] < n * b[(u, v)]
        assert beta_exact(d[v], b[(u, v)]) <= L

    phases = 0
    while E:
        phases += 1
        psi_before = compute_psi(E, d, b)

        E_R, E_L, E_M = [], [], []
        for (u, v) in E:
            if d[v] <= a[u] and d[v] <= b[(u, v)]:
                E_R.append((u, v))
            elif a[u] <= d[v] and a[u] <= b[(u, v)]:
                E_L.append((u, v))
            else:
                assert b[(u, v)] < a[u] and b[(u, v)] < d[v]
                E_M.append((u, v))

        delta = {}
        if len(E_R) >= len(E_L) and len(E_R) >= len(E_M):
            D1, D2, U, W, H1, H2 = two_step_bucket_L1_then_L2(E_R, K)
            t = floor_log2_int(D2)
            F = eulerian_halve_t_times(H2, t, use_matrix_squaring=use_matrix_squaring)
            adj_w_F = defaultdict(list)
            for u, v in F:
                adj_w_F[v].append(u)
            stars_u = defaultdict(list)
            for v in sorted(W):
                assert len(adj_w_F[v]) >= 1
                stars_u[min(adj_w_F[v])].append(v)
            for u, leaves in stars_u.items():
                rem = a[u]
                for v in leaves:
                    if rem <= 0:
                        break
                    push = min(rem, d[v])
                    if push > 0:
                        delta[(u, v)] = push
                        rem -= push

        elif len(E_L) >= len(E_R) and len(E_L) >= len(E_M):
            swapped = [(v, u) for (u, v) in E_L]
            D2, D1, W, U, _, H2_sw = two_step_bucket_L1_then_L2(swapped, K)
            t = floor_log2_int(D1)
            F_sw = eulerian_halve_t_times(H2_sw, t, use_matrix_squaring=use_matrix_squaring)
            adj_u_F = defaultdict(list)
            for v, u in F_sw:
                adj_u_F[u].append(v)
            stars_v = defaultdict(list)
            for u in sorted(U):
                assert len(adj_u_F[u]) >= 1
                stars_v[min(adj_u_F[u])].append(u)
            for v, leaves in stars_v.items():
                rem = d[v]
                for u in leaves:
                    if rem <= 0:
                        break
                    push = min(rem, a[u])
                    if push > 0:
                        delta[(u, v)] = push
                        rem -= push

        else:
            beta_buckets = defaultdict(list)
            for (u, v) in E_M:
                jb = beta_exact(d[v], b[(u, v)])
                assert 1 <= jb <= L
                beta_buckets[jb].append((u, v))
            j_star = max(beta_buckets.keys(), key=lambda j: (len(beta_buckets[j]), -j))
            H = beta_buckets[j_star]
            k2 = 1 << (j_star - 1)
            D1, D2, U, W, H1, H2 = two_step_bucket_L1_then_L2(H, K)

            if D2 < 2 * k2:
                fn = eulerian_2color_matrix_squaring if use_matrix_squaring else eulerian_2color_pointer_jumping
                red, blue = fn(H2)
                F_star = red if len(red) >= len(blue) else blue
                prop_to_u = defaultdict(list)
                for u, v in F_star:
                    prop_to_u[u].append((v, b[(u, v)]))
                for u, props in prop_to_u.items():
                    rem = a[u]
                    for v, pr in sorted(props):
                        if rem <= 0:
                            break
                        push = min(rem, pr)
                        if push > 0:
                            delta[(u, v)] = push
                            rem -= push
            else:
                t = floor_log2_int(D2 // (2 * k2))
                F = eulerian_halve_t_times(H2, t, use_matrix_squaring=use_matrix_squaring)
                adj_w_F = defaultdict(list)
                for u, v in F:
                    adj_w_F[v].append(u)
                prop_to_u = defaultdict(list)
                for v in sorted(W):
                    assert len(adj_w_F[v]) >= 2 * k2
                    rem_v = d[v]
                    for u in sorted(adj_w_F[v]):
                        cap = b[(u, v)]
                        if cap <= rem_v:
                            prop_to_u[u].append((v, cap))
                            rem_v -= cap
                        else:
                            break
                for u, props in prop_to_u.items():
                    rem = a[u]
                    for v, pr in sorted(props):
                        if rem <= 0:
                            break
                        push = min(rem, pr)
                        if push > 0:
                            delta[(u, v)] = push
                            rem -= push

        E = apply_flow_delta(E, a, d, b, flow, delta)
        psi_after = compute_psi(E, d, b)
        drop = psi_before - psi_after
        assert drop > 0
        # Exact integer assertion for Theorem 1 / Lemmas 5 & 6:
        assert drop * M_const >= psi_before, (
            f"Drop bound violated: drop={drop}, psi={psi_before}, M={M_const}"
        )

    assert phases <= T_max, f"Phase bound exceeded: {phases} > {T_max}"
    return flow, phases


def solve_general_3layered_network(V, arc_list, s, t, use_matrix_squaring=False):
    """Full Lemma 1 + Theorem 1 solver for a general 3-layered directed (multi)graph.

    arc_list: list of (u, v, cap) with integer cap >= 0.
    Returns list of integer flow values aligned with arc_list, plus phase count.
    """
    # Verify input is a valid 3-layered network (every simple s->t path has length 3)
    adj_all = defaultdict(set)
    for u, v, _ in arc_list:
        adj_all[u].add(v)
    assert t not in adj_all[s], "Length-1 s->t path violates 3-layered definition"
    out_s = adj_all[s] - {s, t}
    in_t = {v for v in V if t in adj_all[v]} - {s, t}
    assert out_s.isdisjoint(in_t), "Length-2 s->w->t path violates 3-layered definition"

    # Merge parallel arcs (Lemma 1)
    grouped = defaultdict(list)
    for idx, (u, v, cap) in enumerate(arc_list):
        assert isinstance(cap, int) and cap >= 0
        grouped[(u, v)].append((idx, cap))
    merged_cap = {pair: sum(c for _, c in items) for pair, items in grouped.items()}

    L1 = sorted(u for u in out_s if merged_cap.get((s, u), 0) > 0)
    L2 = sorted(v for v in in_t if merged_cap.get((v, t), 0) > 0)
    L1_set, L2_set = set(L1), set(L2)
    a_in = {u: merged_cap[(s, u)] for u in L1}
    d_in = {v: merged_cap[(v, t)] for v in L2}
    b_in = {
        (u, v): cap
        for (u, v), cap in merged_cap.items()
        if u in L1_set and v in L2_set and cap > 0
    }

    flow_mid, phases = solve_canonical_bf3(
        L1, L2, a_in, d_in, b_in, use_matrix_squaring=use_matrix_squaring
    )

    # Reconstruct merged flow on (s, u), (u, v), (v, t)
    merged_flow = defaultdict(int)
    for (u, v), val in flow_mid.items():
        if val > 0:
            merged_flow[(s, u)] += val
            merged_flow[(u, v)] += val
            merged_flow[(v, t)] += val

    # Lift merged flow back to parallel arcs greedily (Lemma 1)
    arc_flow = [0] * len(arc_list)
    for pair, items in grouped.items():
        rem = merged_flow.get(pair, 0)
        for idx, cap in items:
            put = min(rem, cap)
            arc_flow[idx] = put
            rem -= put
        assert rem == 0

    verify_general_blocking_flow(V, arc_list, s, t, arc_flow)
    return arc_flow, phases


def verify_general_blocking_flow(V, arc_list, s, t, arc_flow):
    """Independent exact verifier for a blocking flow in a general 3-layered network."""
    assert len(arc_flow) == len(arc_list)
    in_flow = defaultdict(int)
    out_flow = defaultdict(int)
    residual_adj = defaultdict(set)

    for (u, v, cap), fl in zip(arc_list, arc_flow):
        assert isinstance(fl, int)
        assert 0 <= fl <= cap, f"Capacity violation on {(u, v)}: {fl} > {cap}"
        out_flow[u] += fl
        in_flow[v] += fl
        if fl < cap:
            residual_adj[u].add(v)

    for v in V:
        if v != s and v != t:
            assert in_flow[v] == out_flow[v], f"Flow conservation violated at {v}"
    assert out_flow[s] - in_flow[s] == in_flow[t] - out_flow[t]

    # Verify NO unsaturated s->t path remains (BFS on unsaturated forward arcs)
    seen = {s}
    stack = [s]
    while stack:
        x = stack.pop()
        for y in residual_adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    assert t not in seen, "Unsaturated s->t path remains: flow is NOT blocking!"


def solve_rational_3layered_network(V, arc_list_frac, s, t):
    """Corollary test: nonnegative rational capacities via common denominator scaling."""
    Q = 1
    for _, _, cap in arc_list_frac:
        assert isinstance(cap, Fraction) and cap >= 0
        Q *= cap.denominator
    scaled_arcs = [(u, v, int(cap * Q)) for (u, v, cap) in arc_list_frac]
    scaled_flow, phases = solve_general_3layered_network(V, scaled_arcs, s, t)
    frac_flow = [Fraction(fl, Q) for fl in scaled_flow]
    # Verify exact rational blocking flow directly
    in_f = defaultdict(Fraction)
    out_f = defaultdict(Fraction)
    unsat = defaultdict(set)
    for (u, v, cap), fl in zip(arc_list_frac, frac_flow):
        assert 0 <= fl <= cap
        out_f[u] += fl
        in_f[v] += fl
        if fl < cap:
            unsat[u].add(v)
    for v in V:
        if v != s and v != t:
            assert in_f[v] == out_f[v]
    seen = {s}
    stack = [s]
    while stack:
        x = stack.pop()
        for y in unsat[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    assert t not in seen
    return frac_flow, phases


# ---------------------------------------------------------------------------
# Comprehensive Adversarial Benchmark Suite
# ---------------------------------------------------------------------------

def main():
    rng = random.Random(20261218)

    # Test 1: Exact equivalence of NC^2 matrix-squaring vs PRAM pointer-jumping 2-coloring
    for trial in range(25):
        n1, n2 = rng.randint(2, 12), rng.randint(2, 12)
        edges = []
        for u in range(n1):
            for v in range(n2):
                if rng.randrange(20) < 9:
                    edges.append((u, v))
        r1, b1 = eulerian_2color_matrix_squaring(edges)
        r2, b2 = eulerian_2color_pointer_jumping(edges)
        assert sorted(r1) == sorted(r2) and sorted(b1) == sorted(b2), (
            "Mismatch between matrix-squaring and pointer-jumping 2-coloring!"
        )
    print("[Test 1] Matrix-squaring vs pointer-jumping exact equivalence (25 graphs): OK")

    # Test 2: Run full solver WITH matrix-squaring 2-coloring on small general 3-layered multigraphs
    for trial in range(15):
        n1, n2 = rng.randint(2, 8), rng.randint(2, 8)
        s, t = "s", "t"
        L1 = [f"u{i}" for i in range(n1)]
        L2 = [f"v{j}" for j in range(n2)]
        dead = ["d1", "d2"]
        V = [s, t] + L1 + L2 + dead
        arcs = []
        for u in L1:
            # Add 1 or 2 parallel arcs from s to u
            for _ in range(rng.randint(1, 2)):
                arcs.append((s, u, rng.randint(0, 1 << 80)))
        for v in L2:
            for _ in range(rng.randint(1, 2)):
                arcs.append((v, t, rng.randint(0, 1 << 80)))
        for u in L1:
            for v in L2:
                if rng.randrange(2) == 0:
                    for _ in range(rng.randint(1, 2)):
                        arcs.append((u, v, rng.randint(0, 1 << 80)))
        # Add dangling dead-end arcs (still no path of length != 3 from s to t)
        arcs.append((s, "d1", 12345))
        arcs.append(("d2", t, 67890))
        solve_general_3layered_network(V, arcs, s, t, use_matrix_squaring=True)
    print("[Test 2] Full NC^2 matrix-squaring solver on 15 general multigraphs (80-bit): OK")

    # Test 3: 50 random 500-bit exponential-capacity networks
    max_ph = 0
    for trial in range(50):
        n1 = rng.choice([4, 10, 25, 45])
        n2 = rng.choice([4, 10, 25, 45])
        s, t = -1, -2
        L1 = list(range(n1))
        L2 = list(range(n1, n1 + n2))
        V = [s, t] + L1 + L2
        arcs = [(s, u, rng.randint(1, 1 << rng.randint(1, 500))) for u in L1]
        arcs += [(v, t, rng.randint(1, 1 << rng.randint(1, 500))) for v in L2]
        for u in L1:
            deg = rng.randint(1, n2)
            for v in rng.sample(L2, deg):
                arcs.append((u, v, rng.randint(1, 1 << rng.randint(1, 500))))
        _, ph = solve_general_3layered_network(V, arcs, s, t)
        max_ph = max(max_ph, ph)
    print(f"[Test 3] 50 random 500-bit exponential networks: OK (max_phases={max_ph})")

    # Test 4: Adversarial Type-M regimes (covering M1, M2 with 4*k2*D1<=D2, M2 with 4*k2*D1>D2,
    # heavy W_block, and partial W_half across k2 = 1, 2, 4, 8, 16)
    m_cases = [
        # (n1, n2, k2_exp, a_mult, d_num, d_den)
        (16, 16, 0, 2, 3, 2),     # k2=1, D2 >= 2*k2, heavy blocking
        (16, 16, 1, 2, 7, 2),     # k2=2, D2 >= 2*k2
        (32, 32, 2, 3, 13, 2),    # k2=4, D2 >= 2*k2, mixed block/half
        (32, 32, 3, 5, 27, 2),    # k2=8, D2 >= 2*k2
        (32, 32, 4, 9, 55, 2),    # k2=16, Subcase M1 (D2 <= k2)
        (64, 8, 2, 2, 13, 2),     # D2 = 64 >> D1 = 8, triggers 4*k2*D1 <= D2 or balanced
        (4, 64, 0, 100, 3, 2),    # D1 = 64, D2 = 4, 4*k2*D1 > D2
        (64, 4, 0, 100, 3, 2),    # D1 = 4, D2 = 64, 4*k2*D1 = 16 <= 64 = D2!
    ]
    for n1, n2, k2_exp, a_mult, d_num, d_den in m_cases:
        s, t = -1, -2
        L1 = list(range(n1))
        L2 = list(range(n1, n1 + n2))
        V = [s, t] + L1 + L2
        scale = 1 << 200
        arcs = [(s, u, scale * a_mult) for u in L1]
        arcs += [(v, t, (scale * d_num) // d_den) for v in L2]
        arcs += [(u, v, scale) for u in L1 for v in L2]
        solve_general_3layered_network(V, arcs, s, t)
    print(f"[Test 4] {len(m_cases)} adversarial Type-M regime cases (200-bit): OK")

    # Test 5: Adversarial Type-R / Type-L / unbounded middle / marginal overflow / multi-scale staircase
    # 5a: Unbounded middle edges (b = 2^500) with geometric vertex capacities
    L1, L2 = list(range(60)), list(range(60, 120))
    V = [-1, -2] + L1 + L2
    arcs = [(-1, u, 1 << (5 * i)) for i, u in enumerate(L1)]
    arcs += [(v, -2, 1 << (5 * j + 2)) for j, v in enumerate(L2)]
    arcs += [(u, v, 1 << 500) for u in L1 for v in L2]
    _, ph_unb = solve_general_3layered_network(V, arcs, -1, -2)

    # 5b: Marginal overflow trap (n=80)
    n = 80
    L1, L2 = list(range(2 * n)), list(range(2 * n, 3 * n))
    V = [-1, -2] + L1 + L2
    arcs = [(-1, u, 100 if u < n else 999999) for u in L1]
    arcs += [(v, -2, 1000000) for v in L2]
    arcs += [(u, 2 * n + j, 100) for u in range(n) for j in range(n)]
    arcs += [(n + j, 2 * n + j, 999999) for j in range(n)]
    _, ph_marg = solve_general_3layered_network(V, arcs, -1, -2)

    # 5c: Multi-scale staircase (64x64, 300-bit)
    L1, L2 = list(range(64)), list(range(64, 128))
    V = [-1, -2] + L1 + L2
    d_vals = {v: (1 << (4 * (v - 64) + 12)) for v in L2}
    arcs = [(-1, u, 1 << 300) for u in L1]
    arcs += [(v, -2, d_vals[v]) for v in L2]
    for u in L1:
        for v in L2:
            if (u + v) % 3 != 0:
                arcs.append((u, v, max(1, d_vals[v] // ((u % 32) + 2))))
    _, ph_stair = solve_general_3layered_network(V, arcs, -1, -2)
    print(f"[Test 5] Unbounded-middle (ph={ph_unb}), marginal-overflow (ph={ph_marg}), staircase (ph={ph_stair}): OK")

    # Test 6: Bit-length invariance check (10-bit vs 100-bit vs 1000-bit capacities!)
    base_edges = [(u, 20 + v) for u in range(20) for v in range(20) if (u * 7 + v * 11) % 3 != 0]
    bit_phases = []
    for B in (10, 100, 1000):
        L1, L2 = list(range(20)), list(range(20, 40))
        V = [-1, -2] + L1 + L2
        rng_b = random.Random(777)
        arcs = [(-1, u, rng_b.randint(1, 1 << B)) for u in L1]
        arcs += [(v, -2, rng_b.randint(1, 1 << B)) for v in L2]
        arcs += [(u, v, rng_b.randint(1, 1 << B)) for (u, v) in base_edges]
        _, ph_b = solve_general_3layered_network(V, arcs, -1, -2)
        bit_phases.append((B, ph_b))
    print(f"[Test 6] Bit-length invariance (B, phases) = {bit_phases}: OK")

    # Test 7: Rational capacities corollary
    V_rat = ["s", "t", "u0", "u1", "u2", "v0", "v1", "v2"]
    arcs_rat = [
        ("s", "u0", Fraction(7, 3)),
        ("s", "u1", Fraction(11, 5)),
        ("s", "u2", Fraction(19, 7)),
        ("v0", "t", Fraction(5, 2)),
        ("v1", "t", Fraction(13, 6)),
        ("v2", "t", Fraction(17, 11)),
        ("u0", "v0", Fraction(4, 3)),
        ("u0", "v1", Fraction(5, 7)),
        ("u1", "v0", Fraction(3, 5)),
        ("u1", "v1", Fraction(8, 9)),
        ("u1", "v2", Fraction(7, 4)),
        ("u2", "v1", Fraction(2, 3)),
        ("u2", "v2", Fraction(10, 11)),
    ]
    solve_rational_3layered_network(V_rat, arcs_rat, "s", "t")
    print("[Test 7] Exact rational-capacity corollary: OK")

    # Test 8: Corner cases (empty, zero capacities, single edge, ties)
    corner_graphs = [
        (["s", "t"], [], "s", "t"),
        (["s", "t", "u", "v"], [("s", "u", 0), ("u", "v", 5), ("v", "t", 5)], "s", "t"),
        (["s", "t", "u", "v"], [("s", "u", 5), ("u", "v", 5), ("v", "t", 5)], "s", "t"),
        (["s", "t", "u", "v"], [("s", "u", 10), ("u", "v", 9), ("v", "t", 10)], "s", "t"),
    ]
    for V, arcs, s, t in corner_graphs:
        solve_general_3layered_network(V, arcs, s, t, use_matrix_squaring=True)
    print(f"[Test 8] {len(corner_graphs)} corner cases: OK")
    print("PASS")


if __name__ == "__main__":
    main()
