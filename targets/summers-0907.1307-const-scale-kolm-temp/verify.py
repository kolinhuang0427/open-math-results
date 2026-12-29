"""Exact zero-float verifier for summers-0907.1307-const-scale-kolm-temp.

Verifies the core finite/combinatorial lemmas, end-to-end Section 6 glued
reconstruction, and exact integer inequalities:
1. Lemma 1:
   - Uniqueness of the maximum tau-stable subassembly eta(alpha, tau) across
     random cut-deletion orderings on 100 random weighted graphs.
   - Preservation of tau-stability under tau-stable single-tile additions
     (including verifying the S' U {x} case where S' is reinforced by x).
   - Collapse to seed for any tau > 4 * M_T.
2. Lemma 2:
   - Dual-distance-<D contraction preserves min(mincut(A, B), D) and
     equivalence classes of terminals across 60 random planar grids (with
     deleted edges, bridges, integer weights in {1,2,3}, D in {2,3,4}) x
     40 random terminal bipartitions = 2400 exact cut comparisons.
3. Lemma 3:
   - Exact cap-sum identity min(sum a_r, D) == min(sum min(a_r, D), D).
   - Exact D-capped mimicking network verification on an explicit 13-vertex
     treewidth-3 graph formed by gluing 3 edge-disjoint bounded-boundary
     regions (two replaced by 3-vertex triangles, one by a 4-vertex Steiner
     star witness) plus special-bag edges, checking all 2^6 - 2 = 62
     nontrivial terminal bipartitions.
4. Lemma 4 (Section 6 end-to-end glued reconstruction Reconstruct_eta_R):
   - Verifies exact recovery of eta(alpha, tau)|_R via pruned-exterior
     mimicking network M'_i + T_alive + weight-D linking edges (leaving M'_i
     intact during deletions) on:
     (a) Counterexample 1 (5-vertex 3-star, dead boundary terminal, tau=D=4)
         and Counterexample 2 (4-vertex abstract & literal 2D planar grid
         assembly on R=[0,2]^2 with interior exterior weak cut), also
         confirming that the naive pre-deletion mimicking network fails;
     (b) Hard stress case with dead interior cluster inside R, exterior weak
         cut, surviving boundary, and spurious dangling internal vertex in M';
     (c) 120 randomized 2D planar grid assemblies (60 on 7x7 with R=[2,4]^2
         and 60 on 9x9 with R=[3,5]^2, seed alternating strictly inside R and
         on d_in(R), full Lemma 2 dual-distance-<D contraction on G_ext(eta),
         and spurious dangling internal vertex in M'), asserting non-vacuous
         coverage of dead boundary terminals, dead interior tiles, exterior
         weak cuts, deep-contraction merges, and empty T_alive.
5. Shape & exact integer inequalities:
   - Connectivity of X_{B_n} for all 2^(n^2) matrices for n=2, 3 (528 shapes).
   - Exact integer counting, perimeter (N1), Lemma 3 constant (N5),
     bit-length, runtime, and treewidth inequalities.
"""

from collections import deque
from itertools import product
import random


def cut_strength(n, adj, S):
    tot = 0
    for u in S:
        for v, w in adj[u].items():
            if v not in S:
                tot += w
    return tot


def max_flow_capped(n, adj, s, t, cap):
    res = {}
    for u in range(n):
        for v, w in adj[u].items():
            res[(u, v)] = res.get((u, v), 0) + w
    flow = 0
    while flow < cap:
        parent = {s: None}
        q = deque([s])
        while q and t not in parent:
            u = q.popleft()
            for v in range(n):
                if v not in parent and res.get((u, v), 0) > 0:
                    parent[v] = u
                    q.append(v)
        if t not in parent:
            break
        v = t
        while v != s:
            u = parent[v]
            res[(u, v)] = res.get((u, v), 0) - 1
            res[(v, u)] = res.get((v, u), 0) + 1
            v = u
        flow += 1
    return flow, res


def reachable_in_residual(n, res, s):
    seen = {s}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in range(n):
            if v not in seen and res.get((u, v), 0) > 0:
                seen.add(v)
                q.append(v)
    return seen


def find_weak_cuts_deleting(n, adj, tau, rng):
    """Repeatedly delete a random weak cut not containing seed 0."""
    alive = set(range(n))
    while True:
        weak = []
        sub_adj = {u: {v: w for v, w in adj[u].items() if v in alive} for u in alive}
        order = sorted(alive)
        idx = {u: i for i, u in enumerate(order)}
        m = len(order)
        radj = {i: {} for i in range(m)}
        for u in order:
            for v, w in sub_adj[u].items():
                radj[idx[u]][idx[v]] = w
        for v in order:
            if v == 0:
                continue
            fl, res = max_flow_capped(m, radj, 0, idx[v], tau)
            if fl < tau:
                reach = reachable_in_residual(m, res, 0)
                cut_set = {order[i] for i in range(m) if i not in reach}
                weak.append(cut_set)
        if not weak:
            return alive
        chosen = rng.choice(weak)
        alive -= chosen


def compute_true_eta(vertices, edges, s0, tau):
    """Exact unique maximum tau-stable subassembly containing s0."""
    alive = set(vertices)
    assert s0 in alive
    while True:
        order = sorted(alive)
        idx = {u: i for i, u in enumerate(order)}
        m = len(order)
        radj = {i: {} for i in range(m)}
        for (u, v), w in edges.items():
            if u in alive and v in alive and w > 0:
                iu, iv = idx[u], idx[v]
                radj[iu][iv] = radj[iu].get(iv, 0) + w
                radj[iv][iu] = radj[iv].get(iu, 0) + w
        deleted = False
        for v in order:
            if v == s0:
                continue
            fl, res = max_flow_capped(m, radj, idx[s0], idx[v], tau)
            if fl < tau:
                reach = reachable_in_residual(m, res, idx[s0])
                cut_set = {order[i] for i in range(m) if i not in reach}
                assert s0 not in cut_set and v in cut_set
                alive -= cut_set
                deleted = True
                break
        if not deleted:
            return alive


def reconstruct_eta_R(R_verts, E_in, s0, T_partial, T_alive, equiv_class, M_verts, M_edges, tau, D):
    """Lemma 4 deterministic algorithm Reconstruct_eta_R.

    Deletes dead boundary tiles T_dead = T_partial - T_alive, forms the
    disjoint union J'(U) of (U, E_in[U]) and unmodified M' with weight-D
    linking edges (u, equiv_class[u]) for u in T_alive, and iteratively
    removes S cap U for any weak (s0, v)-cut with v in U - {s0}.
    """
    T_dead = T_partial - T_alive
    U = set(R_verts) - T_dead
    assert s0 in U and T_alive.issubset(U)
    M_list = sorted(M_verts)

    while True:
        U_list = sorted(U)
        nU = len(U_list)
        nM = len(M_list)
        n = nU + nM
        u_idx = {u: i for i, u in enumerate(U_list)}
        m_idx = {m: nU + i for i, m in enumerate(M_list)}
        adj = {i: {} for i in range(n)}
        for (u, v), w in E_in.items():
            if u in U and v in U and w > 0:
                iu, iv = u_idx[u], u_idx[v]
                adj[iu][iv] = adj[iu].get(iv, 0) + w
                adj[iv][iu] = adj[iv].get(iu, 0) + w
        for (a, b), w in M_edges.items():
            if w > 0:
                ia, ib = m_idx[a], m_idx[b]
                adj[ia][ib] = adj[ia].get(ib, 0) + w
                adj[ib][ia] = adj[ib].get(ia, 0) + w
        for u in T_alive:
            iu = u_idx[u]
            ic = m_idx[equiv_class[u]]
            adj[iu][ic] = adj[iu].get(ic, 0) + D
            adj[ic][iu] = adj[ic].get(iu, 0) + D

        s_idx = u_idx[s0]
        deleted = False
        for v in U_list:
            if v == s0:
                continue
            fl, res = max_flow_capped(n, adj, s_idx, u_idx[v], tau)
            if fl < tau:
                reach = reachable_in_residual(n, res, s_idx)
                cut_U = {U_list[i] for i in range(nU) if i not in reach}
                assert v in cut_U and s0 not in cut_U
                assert cut_U.isdisjoint(T_alive)
                U -= cut_U
                deleted = True
                break
        if not deleted:
            return U


def verify_lemma1():
    rng = random.Random(42)
    for trial in range(100):
        n = rng.randint(4, 8)
        tau = rng.randint(1, 5)
        adj = {i: {} for i in range(n)}
        for u in range(n):
            for v in range(u + 1, n):
                if rng.randrange(100) < 45:
                    w = rng.randint(1, 3)
                    adj[u][v] = w
                    adj[v][u] = w
        first = find_weak_cuts_deleting(n, adj, tau, rng)
        for _ in range(3):
            other = find_weak_cuts_deleting(n, adj, tau, rng)
            assert first == other, (trial, first, other)
        non_seed = sorted(first - {0})
        for mask in range(1, 1 << len(non_seed)):
            S = {non_seed[b] for b in range(len(non_seed)) if (mask >> b) & 1}
            sub = {u: {v: w for v, w in adj[u].items() if v in first} for u in first}
            assert cut_strength(n, sub, S) >= tau
        if first:
            att = {}
            tot = 0
            while tot < tau:
                u = rng.choice(sorted(first))
                w = rng.randint(1, 2)
                att[u] = att.get(u, 0) + w
                tot += w
            ext_nodes = first | {n}
            ext_adj = {u: {v: w for v, w in adj[u].items() if v in first} for u in first}
            ext_adj[n] = {}
            for u, w in att.items():
                ext_adj[u][n] = w
                ext_adj[n][u] = w
            ns2 = sorted(ext_nodes - {0})
            if len(ns2) <= 8:
                for mask in range(1, 1 << len(ns2)):
                    S = {ns2[b] for b in range(len(ns2)) if (mask >> b) & 1}
                    assert cut_strength(n + 1, ext_adj, S) >= tau
    M_T = 3
    tau_big = 4 * M_T + 1
    adj_full = {i: {} for i in range(9)}
    edges = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (2, 6), (3, 7), (4, 8), (5, 6), (6, 7), (7, 8), (8, 5)]
    for u, v in edges:
        adj_full[u][v] = M_T
        adj_full[v][u] = M_T
    assert find_weak_cuts_deleting(9, adj_full, tau_big, rng) == {0}
    print('lemma1_stability_and_collapse: PASS (100 trials x 4 orderings + additions + collapse)')


def verify_lemma2_grid(W, H, D, seed):
    rng = random.Random(seed)

    def vid(x, y):
        return y * W + x

    n = W * H
    edges = {}
    all_grid_edges = []
    for y in range(H):
        for x in range(W):
            if x + 1 < W:
                e = (vid(x, y), vid(x + 1, y))
                all_grid_edges.append(e)
                if rng.randrange(100) < 85:
                    edges[e] = rng.randint(1, 3)
            if y + 1 < H:
                e = (vid(x, y), vid(x, y + 1))
                all_grid_edges.append(e)
                if rng.randrange(100) < 85:
                    edges[e] = rng.randint(1, 3)

    cells = [(-1, -1)] + [(cx, cy) for cy in range(H - 1) for cx in range(W - 1)]
    fpar = {c: c for c in cells}

    def ffind(a):
        while fpar[a] != a:
            fpar[a] = fpar[fpar[a]]
            a = fpar[a]
        return a

    def cell_or_outer(cx, cy):
        return (cx, cy) if (0 <= cx < W - 1 and 0 <= cy < H - 1) else (-1, -1)

    def faces_of(e):
        u, v = e
        x1, y1 = u % W, u // W
        x2, y2 = v % W, v // W
        if y1 == y2:
            return cell_or_outer(x1, y1 - 1), cell_or_outer(x1, y1)
        return cell_or_outer(x1 - 1, y1), cell_or_outer(x1, y1)

    for e in all_grid_edges:
        if e not in edges:
            f1, f2 = faces_of(e)
            r1, r2 = ffind(f1), ffind(f2)
            if r1 != r2:
                fpar[r1] = r2

    f_R = ffind((-1, -1))
    dual_adj = {ffind(c): set() for c in cells}
    edge_faces = {}
    for e in edges:
        f1, f2 = faces_of(e)
        r1, r2 = ffind(f1), ffind(f2)
        edge_faces[e] = (r1, r2)
        dual_adj[r1].add(r2)
        dual_adj[r2].add(r1)

    dist = {f_R: 0}
    dq = deque([f_R])
    while dq:
        f = dq.popleft()
        for g in dual_adj[f]:
            if g not in dist:
                dist[g] = dist[f] + 1
                dq.append(g)

    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    contracted = 0
    for (u, v), (r1, r2) in edge_faces.items():
        if dist.get(r1, D) >= D or dist.get(r2, D) >= D:
            ra, rb = find(u), find(v)
            if ra != rb:
                parent[ra] = rb
            contracted += 1

    adj_orig = {i: {} for i in range(n)}
    adj_cont = {i: {} for i in range(n)}
    for (u, v), w in edges.items():
        w_cap = min(w, D)
        adj_orig[u][v] = adj_orig[u].get(v, 0) + w_cap
        adj_orig[v][u] = adj_orig[v].get(u, 0) + w_cap
        ru, rv = find(u), find(v)
        if ru != rv:
            adj_cont[ru][rv] = min(adj_cont[ru].get(rv, 0) + w_cap, D)
            adj_cont[rv][ru] = min(adj_cont[rv].get(ru, 0) + w_cap, D)

    terms = sorted(
        {vid(x, 0) for x in range(W)}
        | {vid(x, H - 1) for x in range(W)}
        | {vid(0, y) for y in range(H)}
        | {vid(W - 1, y) for y in range(H)}
    )
    for _ in range(40):
        k = rng.randint(1, len(terms) - 1)
        A = set(rng.sample(terms, k))
        B = set(terms) - A
        ao = {i: dict(adj_orig[i]) for i in range(n)}
        ao[n] = {}
        ao[n + 1] = {}
        for a in A:
            ao[n][a] = ao[n].get(a, 0) + D
        for b in B:
            ao[b][n + 1] = ao[b].get(n + 1, 0) + D
        fo, _ = max_flow_capped(n + 2, ao, n, n + 1, D)

        class_A = {find(a) for a in A}
        class_B = {find(b) for b in B}
        if class_A & class_B:
            assert fo == D, (W, H, D, seed, fo)
        else:
            ac = {i: dict(adj_cont[i]) for i in range(n)}
            ac[n] = {}
            ac[n + 1] = {}
            for a in class_A:
                ac[n][a] = ac[n].get(a, 0) + D
            for b in class_B:
                ac[b][n + 1] = ac[b].get(n + 1, 0) + D
            fc, _ = max_flow_capped(n + 2, ac, n, n + 1, D)
            assert fo == fc, (W, H, D, seed, fo, fc)
    return contracted


def compute_region_profile(boundary, internal, edges, D):
    """Compute exact D-capped boundary cut function f_R: {0,1}^|boundary| -> {0..D}."""
    nodes = list(boundary) + list(internal)
    idx = {u: i for i, u in enumerate(nodes)}
    adj = {i: {} for i in range(len(nodes))}
    for (u, v), w in edges.items():
        iu, iv = idx[u], idx[v]
        adj[iu][iv] = adj[iu].get(iv, 0) + w
        adj[iv][iu] = adj[iv].get(iu, 0) + w
    prof = {}
    for b_assign in product((0, 1), repeat=len(boundary)):
        best = D
        for i_assign in product((0, 1), repeat=len(internal)):
            S = {i for i, bit in enumerate(b_assign) if bit == 1}
            S |= {len(boundary) + j for j, bit in enumerate(i_assign) if bit == 1}
            c = cut_strength(len(nodes), adj, S)
            if c < best:
                best = c
        prof[b_assign] = best
    return prof


def capped_mincut_bipartition(verts, edges, A, B, D):
    vlist = sorted(verts)
    idx = {u: i for i, u in enumerate(vlist)}
    n = len(vlist)
    adj = {i: {} for i in range(n + 2)}
    for (u, v), w in edges.items():
        iu, iv = idx[u], idx[v]
        adj[iu][iv] = adj[iu].get(iv, 0) + w
        adj[iv][iu] = adj[iv].get(iu, 0) + w
    for a in A:
        adj[n][idx[a]] = adj[n].get(idx[a], 0) + D
    for b in B:
        adj[idx[b]][n + 1] = adj[idx[b]].get(n + 1, 0) + D
    fl, _ = max_flow_capped(n + 2, adj, n, n + 1, D)
    return fl


def verify_lemma3():
    # 1. Exact cap-sum identity for D in 1..6
    for D in range(1, 7):
        for vals in product(range(0, D + 2), repeat=4):
            assert min(sum(vals), D) == min(sum(min(v, D) for v in vals), D)

    # 2. Explicit 13-vertex treewidth-3 graph H formed by gluing 3 edge-disjoint
    # bounded-boundary regions onto special bags B1={0,1,2}, B2={1,2,3}, B3={3,4,5}
    # (terminals T_tilde = {0,1,2,3,4,5}, D = 4):
    D = 4
    terminals = [0, 1, 2, 3, 4, 5]
    special_edges = {(0, 1): 1, (1, 3): 1, (3, 5): 1}

    # Region 1: boundary (0, 1, 2), internal (6, 7) -> witness W1: 3-vertex triangle
    R1_edges = {(0, 6): 2, (6, 7): 2, (7, 1): 2, (6, 2): 1, (7, 2): 1}
    W1_edges = {(0, 1): 1, (1, 2): 1, (0, 2): 1}
    assert compute_region_profile((0, 1, 2), (6, 7), R1_edges, D) == compute_region_profile((0, 1, 2), (), W1_edges, D)

    # Region 2: boundary (1, 2, 3), internal (8, 9, 10) -> odd-sum profile (1,2,2),
    # witness W2: 4-vertex Steiner 3-star with center 's2' (strictly smaller than 6 vertices)
    R2_edges = {(1, 8): 1, (8, 9): 3, (9, 10): 3, (8, 10): 3, (9, 2): 2, (10, 3): 2}
    W2_edges = {(1, 20): 1, (2, 20): 2, (3, 20): 2}
    assert compute_region_profile((1, 2, 3), (8, 9, 10), R2_edges, D) == compute_region_profile((1, 2, 3), (20,), W2_edges, D)

    # Region 3: boundary (3, 4, 5), internal (11, 12) -> profile (3,3,2),
    # witness W3: 3-vertex triangle
    R3_edges = {(3, 11): 3, (11, 4): 2, (11, 12): 3, (12, 4): 1, (12, 5): 2}
    W3_edges = {(3, 4): 2, (3, 5): 1, (4, 5): 1}
    assert compute_region_profile((3, 4, 5), (11, 12), R3_edges, D) == compute_region_profile((3, 4, 5), (), W3_edges, D)

    # Glue H (13 vertices) and M (7 vertices)
    H_verts = set(range(13))
    H_edges = {}
    for src in (special_edges, R1_edges, R2_edges, R3_edges):
        for (u, v), w in src.items():
            e = (min(u, v), max(u, v))
            H_edges[e] = H_edges.get(e, 0) + w

    M_verts = set(terminals) | {20}
    M_edges = {}
    for src in (special_edges, W1_edges, W2_edges, W3_edges):
        for (u, v), w in src.items():
            e = (min(u, v), max(u, v))
            M_edges[e] = min(M_edges.get(e, 0) + w, D)

    # Verify ALL 2^6 - 2 = 62 nontrivial bipartitions of {0,1,2,3,4,5}
    checked = 0
    for mask in range(1, (1 << len(terminals)) - 1):
        A = {terminals[i] for i in range(len(terminals)) if (mask >> i) & 1}
        B = set(terminals) - A
        fh = capped_mincut_bipartition(H_verts, H_edges, A, B, D)
        fm = capped_mincut_bipartition(M_verts, M_edges, A, B, D)
        assert fh == fm, (A, B, fh, fm)
        checked += 1
    assert checked == 62
    print('lemma3_mimicking_composition: PASS (cap-sum + 3-region 13v->7v tw<=3 graph, all 62/62 bipartitions)')


def run_random_planar_grid_reconstruction(W, H, r_lo, r_hi, num_trials, seed):
    rng = random.Random(seed)
    R_box = {(x, y) for x in range(r_lo, r_hi + 1) for y in range(r_lo, r_hi + 1)}
    d_in_R = {
        p for p in R_box
        if any((p[0] + dx, p[1] + dy) not in R_box for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    }
    # Cyclic boundary C_R around R_box = [r_lo, r_hi]^2
    C_R_cycle = (
        [(x, r_lo) for x in range(r_lo, r_hi)]
        + [(r_hi, y) for y in range(r_lo, r_hi)]
        + [(x, r_hi) for x in range(r_hi, r_lo, -1)]
        + [(r_lo, y) for y in range(r_hi, r_lo, -1)]
    )
    C_R_edges = set()
    for i in range(len(C_R_cycle)):
        a, b = C_R_cycle[i], C_R_cycle[(i + 1) % len(C_R_cycle)]
        C_R_edges.add((min(a, b), max(a, b)))

    hole_cells = {(cx, cy) for cx in range(r_lo, r_hi) for cy in range(r_lo, r_hi)}
    hole_anchor = (r_lo, r_lo)
    center = ((r_lo + r_hi) // 2, (r_lo + r_hi) // 2)
    corner = (r_lo, r_lo)

    stats = {
        "dead_bdry": 0,
        "dead_int": 0,
        "ext_weak": 0,
        "deep_merges": 0,
        "seed_on_bdry": 0,
        "empty_Talive": 0,
    }

    for trial in range(num_trials):
        tau = rng.randint(1, 4)
        D = max(tau, 2)
        s0 = center if trial % 2 == 0 else corner
        if s0 in d_in_R:
            stats["seed_on_bdry"] += 1

        verts = {s0}
        for x in range(W):
            for y in range(H):
                if rng.randrange(100) < 84:
                    verts.add((x, y))
        edges = {}
        for x in range(W):
            for y in range(H):
                if (x, y) not in verts:
                    continue
                for dx, dy in ((1, 0), (0, 1)):
                    q = (x + dx, y + dy)
                    if q in verts and rng.randrange(100) < 78:
                        e = (min((x, y), q), max((x, y), q))
                        edges[e] = rng.randint(1, 3)

        eta = compute_true_eta(verts, edges, s0, tau)
        R_verts = verts & R_box
        T_partial = R_verts & d_in_R
        T_alive = eta & d_in_R
        E_in = {e: w for e, w in edges.items() if e[0] in R_box and e[1] in R_box}
        E_ext_eta = {
            e: min(w, D)
            for e, w in edges.items()
            if e[0] in eta and e[1] in eta and not (e[0] in R_box and e[1] in R_box)
        }

        if T_partial - T_alive:
            stats["dead_bdry"] += 1
        if (R_verts - T_partial) - eta:
            stats["dead_int"] += 1
        if (verts - R_box) - eta:
            stats["ext_weak"] += 1
        if not T_alive:
            stats["empty_Talive"] += 1

        # Exact Lemma 2 dual-distance-<D contraction on G^+ = G_ext(eta) U C_R
        cells = [(-1, -1)] + [(cx, cy) for cx in range(W - 1) for cy in range(H - 1)]
        fpar = {c: c for c in cells}

        def ffind(a):
            while fpar[a] != a:
                fpar[a] = fpar[fpar[a]]
                a = fpar[a]
            return a

        def funion(a, b):
            ra, rb = ffind(a), ffind(b)
            if ra != rb:
                fpar[ra] = rb

        for c in hole_cells:
            funion(hole_anchor, c)

        def cell_or_outer(cx, cy):
            return (cx, cy) if (0 <= cx < W - 1 and 0 <= cy < H - 1) else (-1, -1)

        def faces_of_grid_edge(e):
            (x1, y1), (x2, y2) = e
            if y1 == y2:
                return cell_or_outer(x1, y1 - 1), cell_or_outer(x1, y1)
            return cell_or_outer(x1 - 1, y1), cell_or_outer(x1, y1)

        G_plus_edges = set(E_ext_eta.keys()) | C_R_edges
        for x in range(W):
            for y in range(H):
                for dx, dy in ((1, 0), (0, 1)):
                    nx, ny = x + dx, y + dy
                    if nx < W and ny < H:
                        e = ((x, y), (nx, ny))
                        if e not in G_plus_edges:
                            f1, f2 = faces_of_grid_edge(e)
                            funion(f1, f2)

        f_R = ffind(hole_anchor)
        dual_adj = {ffind(c): set() for c in cells}
        for e in G_plus_edges:
            f1, f2 = faces_of_grid_edge(e)
            r1, r2 = ffind(f1), ffind(f2)
            dual_adj[r1].add(r2)
            dual_adj[r2].add(r1)

        dist = {f_R: 0}
        dq = deque([f_R])
        while dq:
            f = dq.popleft()
            for g in dual_adj[f]:
                if g not in dist:
                    dist[g] = dist[f] + 1
                    dq.append(g)

        V_ext_eta = T_alive | (eta - R_box)
        vpar = {u: u for u in V_ext_eta}

        def vfind(a):
            while vpar[a] != a:
                vpar[a] = vpar[vpar[a]]
                a = vpar[a]
            return a

        for e in E_ext_eta:
            f1, f2 = faces_of_grid_edge(e)
            r1, r2 = ffind(f1), ffind(f2)
            if dist.get(r1, D) >= D or dist.get(r2, D) >= D:
                ra, rb = vfind(e[0]), vfind(e[1])
                if ra != rb:
                    vpar[ra] = rb

        equiv_class = {u: vfind(u) for u in T_alive}
        if len(set(equiv_class.values())) < len(T_alive):
            stats["deep_merges"] += 1

        M_verts = {vfind(u) for u in V_ext_eta}
        M_edges = {}
        for (u, v), w in E_ext_eta.items():
            ru, rv = vfind(u), vfind(v)
            if ru != rv:
                key = (min(ru, rv), max(ru, rv))
                M_edges[key] = min(M_edges.get(key, 0) + w, D)

        # Deliberately attach a spurious dangling internal vertex (cut weight 1 < tau)
        # to verify Reconstruct_eta_R is immune to internal weak cuts inside M'
        if M_verts:
            anchor = min(M_verts)
            dangler = (-99, -99)
            M_verts.add(dangler)
            M_edges[(dangler, anchor)] = 1

        rec = reconstruct_eta_R(R_verts, E_in, s0, T_partial, T_alive, equiv_class, M_verts, M_edges, tau, D)
        assert rec == (eta & R_box), (W, H, trial, rec, eta & R_box)
    return stats


def verify_section6_glued_reconstruction():
    # (a1) Counterexample 1 (5-vertex 3-star vs triangle, tau=D=4)
    verts1 = {"s0", "x1", "x2", "x3", "z"}
    edges1 = {("s0", "x2"): 2, ("s0", "x3"): 2, ("z", "x1"): 2, ("z", "x2"): 2, ("z", "x3"): 2}
    eta1 = compute_true_eta(verts1, edges1, "s0", 4)
    assert eta1 == {"s0", "x2", "x3", "z"}
    # Confirm naive pre-deletion triangle fails
    naive_J1_edges = {("s0", "x2"): 2, ("s0", "x3"): 2, ("x1", "x2"): 1, ("x2", "x3"): 1, ("x3", "x1"): 1}
    assert compute_true_eta({"s0", "x1", "x2", "x3"}, naive_J1_edges, "s0", 4) == {"s0"}
    # Confirm repaired Lemma 4 succeeds (even with spurious dangling internal vertex in M')
    R1 = {"s0", "x1", "x2", "x3"}
    T_p1 = {"x1", "x2", "x3"}
    T_a1 = T_p1 & eta1
    rec1 = reconstruct_eta_R(
        R1, {("s0", "x2"): 2, ("s0", "x3"): 2}, "s0", T_p1, T_a1,
        {"x2": "c2", "x3": "c3"}, {"c2", "c3", "dangler"}, {("c2", "c3"): 2, ("c2", "dangler"): 1}, 4, 4,
    )
    assert rec1 == (eta1 & R1) == {"s0", "x2", "x3"}

    # (a2) Counterexample 2 (4-vertex abstract & literal 2D planar grid on R=[0,2]^2, M_T=3, tau=D=4)
    R2 = {(0, 0), (0, 1), (1, 0)}
    E_in2 = {((0, 0), (0, 1)): 3, ((0, 0), (1, 0)): 3}
    E_ext2 = {
        ((0, 1), (-1, 1)): 2, ((-1, 1), (-1, 0)): 3, ((-1, 0), (-1, -1)): 3,
        ((-1, -1), (0, -1)): 3, ((0, -1), (1, -1)): 3, ((1, -1), (1, 0)): 1,
    }
    verts2 = R2 | {(-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)}
    edges2 = dict(E_in2)
    edges2.update(E_ext2)
    eta2 = compute_true_eta(verts2, edges2, (0, 0), 4)
    assert eta2 == {(0, 0)}
    # Confirm naive pre-deletion mimicking edge ((0,1),(1,0)):1 fails
    naive_J2_edges = dict(E_in2)
    naive_J2_edges[((0, 1), (1, 0))] = 1
    assert compute_true_eta(R2, naive_J2_edges, (0, 0), 4) == R2
    # Confirm repaired Lemma 4 succeeds
    T_p2 = {(0, 0), (0, 1), (1, 0)}
    T_a2 = T_p2 & eta2
    rec2 = reconstruct_eta_R(R2, E_in2, (0, 0), T_p2, T_a2, {(0, 0): "c0"}, {"c0"}, {}, 4, 4)
    assert rec2 == (eta2 & R2) == {(0, 0)}

    # (b) Stress case: dead interior cluster inside R + exterior weak cut + surviving boundary + dangling M' vertex
    R3 = {"s0", "x1", "x2", "x3", "y1", "y2"}
    T_p3 = {"x1", "x2", "x3"}
    E_in3 = {("s0", "x2"): 2, ("s0", "x3"): 2, ("y1", "y2"): 3, ("y1", "x1"): 3, ("y2", "x2"): 1, ("y1", "s0"): 1}
    E_ext3 = {("x2", "z_good"): 2, ("z_good", "x3"): 2, ("x1", "z_bad"): 2, ("z_bad", "x2"): 1}
    edges3 = dict(E_in3)
    edges3.update(E_ext3)
    eta3 = compute_true_eta(R3 | {"z_good", "z_bad"}, edges3, "s0", 4)
    assert eta3 == {"s0", "x2", "x3", "z_good"}
    rec3 = reconstruct_eta_R(
        R3, E_in3, "s0", T_p3, T_p3 & eta3,
        {"x2": "c2", "x3": "c3"}, {"c2", "c3", "dangler"}, {("c2", "c3"): 2, ("c3", "dangler"): 1}, 4, 4,
    )
    assert rec3 == (eta3 & R3) == {"s0", "x2", "x3"}

    # (b2) 3-terminal surviving boundary: pruned exterior 3-star on {x2,x3,x4} replaced by
    # non-isomorphic triangle mimicking network M' + dead boundary x1 + dead interior y1
    R4 = {"s0", "x1", "x2", "x3", "x4", "y1"}
    T_p4 = {"x1", "x2", "x3", "x4"}
    E_in4 = {("s0", "x2"): 2, ("s0", "x3"): 2, ("s0", "x4"): 2, ("y1", "x1"): 3, ("y1", "x2"): 1}
    E_ext4 = {("z", "x1"): 1, ("z", "x2"): 2, ("z", "x3"): 2, ("z", "x4"): 2}
    edges4 = dict(E_in4)
    edges4.update(E_ext4)
    eta4 = compute_true_eta(R4 | {"z"}, edges4, "s0", 4)
    assert eta4 == {"s0", "x2", "x3", "x4", "z"}
    # Pruned G_ext(eta4) is 3-star z-{x2,x3,x4} (wt 2 each); exact 4-capped mimicking network is unit triangle!
    rec4 = reconstruct_eta_R(
        R4, E_in4, "s0", T_p4, T_p4 & eta4,
        {"x2": "c2", "x3": "c3", "x4": "c4"},
        {"c2", "c3", "c4", "dangler"},
        {("c2", "c3"): 1, ("c3", "c4"): 1, ("c4", "c2"): 1, ("c2", "dangler"): 1},
        4, 4,
    )
    assert rec4 == (eta4 & R4) == {"s0", "x2", "x3", "x4"}

    # (c) 120 randomized 2D planar grid assemblies (60 on 7x7 + 60 on 9x9)
    st7 = run_random_planar_grid_reconstruction(7, 7, 2, 4, 60, 2026)
    st9 = run_random_planar_grid_reconstruction(9, 9, 3, 5, 60, 4052)
    comb = {k: st7[k] + st9[k] for k in st7}
    assert comb["dead_bdry"] > 0 and comb["dead_int"] > 0 and comb["ext_weak"] > 0
    assert comb["deep_merges"] > 0 and comb["seed_on_bdry"] == 60 and comb["empty_Talive"] > 0
    print(
        f"lemma4_section6_glued_reconstruction: PASS (CE1 + CE2-grid + interior-cluster + 3-star-triangle + 120 random grids | "
        f"dead_bdry={comb['dead_bdry']}, dead_int={comb['dead_int']}, ext_weak={comb['ext_weak']}, "
        f"deep_merges={comb['deep_merges']}, empty_Talive={comb['empty_Talive']})"
    )


def verify_shapes_and_bounds():
    for n in (2, 3):
        for bits in product((0, 1), repeat=n * n):
            holes = {(2 * i + 1, 2 * j + 1) for i in range(n) for j in range(n) if bits[i * n + j] == 1}
            X = {(x, y) for x in range(2 * n + 1) for y in range(2 * n + 1)} - holes
            assert (0, 0) in X
            seen = {(0, 0)}
            dq = deque([(0, 0)])
            while dq:
                x, y = dq.popleft()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    p = (x + dx, y + dy)
                    if p in X and p not in seen:
                        seen.add(p)
                        dq.append(p)
            assert seen == X
        assert (1 << ((n * n) // 2)) - 1 < (1 << (n * n))
    # Exact perimeter bounds (N1): for all n >= 1, c >= 1
    for n in range(1, 21):
        for c in range(1, 11):
            d_in = 4 * ((2 * n + 1) * c - 1)
            d_out = 4 * (2 * n + 1) * c
            assert d_in == 8 * c * n + 4 * c - 4 < 12 * c * n
            assert d_out == 8 * c * n + 4 * c <= 12 * c * n
    # Exact Lemma 3 constant bound (N5)
    for w in range(1, 12):
        for C_wd in (1, 10, 100):
            K_wd = 4 * C_wd + w * (w + 1) + 2 * (w + 1)
            for t in range(1, 30):
                assert (2 * t + 1) * (w + 1) + (4 * t + 1) * C_wd <= K_wd * (t + 1)
                assert (2 * t + 1) * ((w * (w + 1)) // 2) + (4 * t + 1) * C_wd <= K_wd * (t + 1)
    # Explicit asymptotic check: A * n * (log2 n)^2 < n^2 // 2
    for A in (10, 1000, 1000000):
        found = None
        for m in range(4, 40):
            n = 1 << m
            if A * n * m * m < (n * n) // 2:
                found = m
                break
        assert found is not None
    # Explicit runtime check: A * n^6 * log2(n) <= n^8
    for A in (10, 1000, 1000000):
        found = None
        for m in range(2, 30):
            n = 1 << m
            if A * (n ** 6) * m <= (n ** 8):
                found = m
                break
        assert found is not None
    # Explicit treewidth constant check: floor(3*(3D-1)/2) - 1 <= 5D
    for D in range(2, 13):
        bw = 3 * D - 1
        tw = (3 * bw) // 2 - 1
        assert tw <= 5 * D
    print('shapes_and_bounds: PASS (528 shapes connected, counting/perimeter/Lemma3-const/length/runtime/tw verified)')


def main():
    verify_lemma1()
    tot_c = 0
    for s in range(20):
        tot_c += verify_lemma2_grid(7, 7, 2, s)
        tot_c += verify_lemma2_grid(7, 7, 3, s + 100)
        tot_c += verify_lemma2_grid(8, 8, 4, s + 200)
    print(f'lemma2_dual_contraction: PASS (60 grids x 40 bipartitions = 2400 cuts, contracted={tot_c})')
    verify_lemma3()
    verify_section6_glued_reconstruction()
    verify_shapes_and_bounds()
    print('ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
