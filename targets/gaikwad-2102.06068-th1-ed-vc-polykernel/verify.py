#!/usr/bin/env python3
"""Exact zero-float verifier for No Polynomial Kernel of T_{h+1}-Free Edge Deletion in vc(G).

Verifies the two-hub OR-cross-composition from CLIQUE into T_{h+1}-Free Edge Deletion
parameterized by vertex cover number vc(G) (Gaikwad & Maity, arXiv:2102.06068v1, Section 6):
  - Strict AST zero-float / zero-true-division hygiene;
  - Exact integer verification of all parameter & proof inequalities across ell=1..8, n=4..16;
  - Literal full-graph instantiation, exact bipartiteness/simplicity, explicit matching certificate
    proving vc(G) == |S| == 8*ell + n + 20, literal BFS verification of exact |E'| == k YES witness,
    and brute-force check of constant-size fallback instances;
  - Exact Z3 integer optimization (QF_LIA over arbitrary 4-component partitions of A, V, I_fill, Y,
    plus exact bit-linearized QF_LIA permitting arbitrary splits/merges of hubs U_1, U_2 across
    4 components) across 11 YES/NO test suites including adversarial Turan C_2-leakage traps
    (K_{2,2}, K_{2,3}, T(5,3)), empty graphs, and non-power-of-2 padding.
"""

import ast
from collections import deque
from itertools import combinations
import pathlib
import sys
import z3


def verify_ast_strict_zero_float(script_path: pathlib.Path) -> None:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal: {node.value}")
        if isinstance(node, ast.Name) and node.id in {"float", "Decimal", "Fraction"}:
            raise AssertionError(f"Forbidden numeric type name: {node.id}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("Forbidden true-division operator '/'")


def make_solver(logic: str):
    s = z3.SolverFor(logic)
    s.set("random_seed", 0)
    return s


def canonical_edges(edges) -> list[tuple[int, int]]:
    out = set()
    for u, v in edges:
        assert u != v
        out.add((u, v) if u < v else (v, u))
    return sorted(out)


def find_clique(n: int, edges: list[tuple[int, int]], r: int):
    edge_set = set(edges)
    for comb in combinations(range(n), r):
        if all((u, v) in edge_set for u, v in combinations(comb, 2)):
            return list(comb)
    return None


def bits_of(idx: int, ell: int) -> tuple[int, ...]:
    return tuple((idx >> j) & 1 for j in range(ell))


def build_spec(raw_graphs: list[list[tuple[int, int]]], n: int, r: int) -> dict:
    assert n >= 4 and 3 <= r <= n - 1 and len(raw_graphs) >= 1
    graphs_clean = [canonical_edges(g) for g in raw_graphs]
    t = len(graphs_clean)
    ell = max(1, (t - 1).bit_length())
    t_pad = 1 << ell
    assert t_pad >= max(t, 2) and t_pad <= max(2 * t, 2)
    graphs = graphs_clean + [graphs_clean[0]] * (t_pad - t)

    M = r * (r - 1) // 2
    D_small = ell + 3
    D_big = 3 * ell + 10
    s_S = 2 * D_big + 2 * ell + n
    assert s_S == 8 * ell + n + 20

    Y_max = t_pad * (n * (n - 1) // 2)
    E_Y_max = Y_max * (D_small + ell + 2)
    W_V = 10 * E_Y_max + 10 * (M + s_S)
    W_A = (n + 2) * W_V
    f = 2 * ell * W_A + n * W_V
    h = 4 * f
    W_U1 = h - M - (D_big + ell + r) - ell * W_A - r * W_V
    W_U2 = h - (D_big + ell + (n - r)) - ell * W_A - (n - r) * W_V
    N_fill = W_U1 + W_U2 + f

    assert W_U1 > 2 * f and W_U1 > s_S
    assert W_U2 > 2 * f and W_U2 > s_S
    assert N_fill + s_S == 2 * h - M

    Y_items = []
    for i, g in enumerate(graphs):
        T_i = bits_of(i, ell)
        for u, v in g:
            Y_items.append((i, T_i, u, v))

    E_Y = len(Y_items) * (D_small + ell + 2)
    assert E_Y <= E_Y_max

    E_total = D_big * (W_U1 + W_U2) + (2 * D_big + 1) * f + E_Y
    K_star = D_big * N_fill + f + M * (D_small + ell + 2)
    k = E_total - K_star
    assert 0 < k < E_total

    return {
        "n": n,
        "r": r,
        "t": t,
        "ell": ell,
        "t_pad": t_pad,
        "graphs": graphs,
        "M": M,
        "D_small": D_small,
        "D_big": D_big,
        "s_S": s_S,
        "Y_max": Y_max,
        "E_Y_max": E_Y_max,
        "W_V": W_V,
        "W_A": W_A,
        "f": f,
        "h": h,
        "W_U1": W_U1,
        "W_U2": W_U2,
        "N_fill": N_fill,
        "Y_items": Y_items,
        "E_Y": E_Y,
        "E_total": E_total,
        "K_star": K_star,
        "k": k,
    }


def verify_suite_a_inequalities() -> int:
    """Verify every exact integer inequality in Section 3 and Lemma 2 across ell=1..8, n=4..16."""
    count = 0
    for ell in range(1, 9):
        t_pad = 1 << ell
        for n in range(4, 17):
            for r in range(3, n):
                count += 1
                M = r * (r - 1) // 2
                D_small = ell + 3
                D_big = 3 * ell + 10
                s_S = 2 * D_big + 2 * ell + n
                Y_max = t_pad * (n * (n - 1) // 2)
                E_Y_max = Y_max * (D_small + ell + 2)
                W_V = 10 * E_Y_max + 10 * (M + s_S)
                W_A = (n + 2) * W_V
                f = 2 * ell * W_A + n * W_V
                h = 4 * f
                W_U1 = h - M - (D_big + ell + r) - ell * W_A - r * W_V
                W_U2 = h - (D_big + ell + (n - r)) - ell * W_A - (n - r) * W_V
                N_fill = W_U1 + W_U2 + f

                assert s_S == 8 * ell + n + 20
                assert f >= 16 * W_V
                assert 10 * (M + s_S) < W_V
                assert 10 * E_Y_max < W_V
                assert W_U1 > 2 * f and W_U2 > 2 * f
                assert N_fill + s_S == 2 * h - M

                # Step A, Claim A.1: j1 == j2 impossible
                assert D_big * (N_fill - (h + f)) > E_Y_max

                # Step A, L_out bound and p1 - pj > 2f
                # L_out <= E_Y_max // D_big
                L_out_max = E_Y_max // D_big
                assert 100 * L_out_max < W_V
                p1_min = N_fill - h - L_out_max
                assert 10 * p1_min > 39 * f
                p2_max = L_out_max + f
                assert p1_min - p2_max > 2 * f
                assert p1_min - L_out_max > 2 * f
                # Claim A.2: splitting U1 or U2 loses > 2f > f + E_Y_max
                assert 2 * f > f + E_Y_max

                # Step B: bounds (3), (4), (5)
                assert 10 * E_Y_max < W_V
                assert 5 * (M + E_Y_max) < W_V
                # c_A >= ell + 1 contradiction in (4)
                lhs4_min = (W_A + 1) - r * (W_V + 1)
                assert 5 * lhs4_min > W_V
                # c_A <= ell - 1 contradiction in (5)
                lhs5_min = (W_A + 1) - (n - r) * (W_V + 1)
                assert 10 * lhs5_min > W_V

                # Step C: strictly positive coefficients
                assert D_big - (D_small + ell + 2) == ell + 5 > 0
                assert D_small == ell + 3 > 0
    return count


def verify_suite_b_literal_graph_and_fallbacks() -> int:
    """Instantiate the literal unscaled graph G for (t=2, n=4, r=3), certify vc(G)==|S|,
    verify literal |E'|==k BFS witness on a YES instance, and brute-force bipartite fallback gadgets."""
    # 1. Brute-force verify bipartite fallback gadgets (P_3, k=1, h=2) [YES] and (P_3, k=1, h=1) [NO]
    p3_edges = [(0, 1), (1, 2)]

    def max_comp_size(num_v: int, kept_edges: list[tuple[int, int]]) -> int:
        adj = [[] for _ in range(num_v)]
        for u, v in kept_edges:
            adj[u].append(v)
            adj[v].append(u)
        vis = [False] * num_v
        best = 0
        for s in range(num_v):
            if vis[s]:
                continue
            q = deque([s])
            vis[s] = True
            sz = 0
            while q:
                cur = q.popleft()
                sz += 1
                for nxt in adj[cur]:
                    if not vis[nxt]:
                        vis[nxt] = True
                        q.append(nxt)
            if sz > best:
                best = sz
        return best

    def brute_force_th1(num_v: int, edges: list[tuple[int, int]], k_exact: int, h_cap: int) -> bool:
        for del_subset in combinations(range(len(edges)), k_exact):
            del_set = set(del_subset)
            kept = [edges[idx] for idx in range(len(edges)) if idx not in del_set]
            if max_comp_size(num_v, kept) <= h_cap:
                return True
        return False

    assert brute_force_th1(3, p3_edges, 1, 2) is True
    assert brute_force_th1(3, p3_edges, 1, 1) is False

    # 2. Literal unscaled graph instantiation for (t=2, n=4, r=3): G0 = K_4 - e (has triangle), G1 = C_4
    G0 = [(0, 1), (1, 2), (0, 2), (2, 3), (0, 3)]
    G1 = [(0, 1), (1, 2), (2, 3), (0, 3)]
    spec = build_spec([G0, G1], 4, 3)

    ell = spec["ell"]
    n = spec["n"]
    D_big = spec["D_big"]
    D_small = spec["D_small"]
    W_U1 = spec["W_U1"]
    W_U2 = spec["W_U2"]
    W_A = spec["W_A"]
    W_V = spec["W_V"]
    h = spec["h"]
    k = spec["k"]
    s_S = spec["s_S"]

    # Assign explicit integer vertex IDs:
    # S: U1 [0..D_big-1], U2 [D_big..2*D_big-1], A [2*D_big..2*D_big+2*ell-1], V [..s_S-1]
    u1_ids = list(range(0, D_big))
    u1_sub_ids = u1_ids[:D_small]
    u2_ids = list(range(D_big, 2 * D_big))
    a_ids = {}
    cur_id = 2 * D_big
    for j in range(ell):
        for b in (0, 1):
            a_ids[(j, b)] = cur_id
            cur_id += 1
    v_ids = {}
    for v in range(n):
        v_ids[v] = cur_id
        cur_id += 1
    assert cur_id == s_S

    # Right side I: store neighbor tuple per vertex in I (complete literal adjacency of bipartite G)
    i_start = s_S
    u1_tuple = tuple(u1_ids)
    u2_tuple = tuple(u2_ids)
    u12_tuple = u1_tuple + u2_tuple

    # Assign contiguous ID ranges in I
    iu1_start = cur_id
    cur_id += W_U1
    iu2_start = cur_id
    cur_id += W_U2
    ia_ranges = {}
    for j in range(ell):
        for b in (0, 1):
            ia_ranges[(j, b)] = (cur_id, cur_id + W_A)
            cur_id += W_A
    iv_ranges = {}
    for v in range(n):
        iv_ranges[v] = (cur_id, cur_id + W_V)
        cur_id += W_V
    y_start = cur_id
    y_neighbors = []
    for _i, T_i, u, v in spec["Y_items"]:
        nbrs = tuple(u1_sub_ids) + tuple(a_ids[(j, T_i[j])] for j in range(ell)) + (v_ids[u], v_ids[v])
        assert len(set(nbrs)) == D_small + ell + 2
        assert all(0 <= x < s_S for x in nbrs)
        y_neighbors.append(nbrs)
        cur_id += 1
    num_vertices = cur_id
    assert num_vertices == s_S + spec["N_fill"] + len(spec["Y_items"])

    # Exact edge count check across all vertices of I (bipartite simplicity guaranteed as all nbr sets are distinct subsets of S)
    literal_edge_count = (
        W_U1 * len(u1_tuple)
        + W_U2 * len(u2_tuple)
        + (2 * ell * W_A + n * W_V) * (len(u12_tuple) + 1)
        + sum(len(nbrs) for nbrs in y_neighbors)
    )
    assert literal_edge_count == spec["E_total"]

    # Explicit matching of size |S| proving vc(G) >= |S| (and S is a vertex cover, so vc(G) == |S|)
    matching = []
    for idx_u, u_v in enumerate(u1_ids):
        matching.append((u_v, iu1_start + idx_u))
    for idx_u, u_v in enumerate(u2_ids):
        matching.append((u_v, iu2_start + idx_u))
    for j in range(ell):
        for b in (0, 1):
            matching.append((a_ids[(j, b)], ia_ranges[(j, b)][0]))
    for v in range(n):
        matching.append((v_ids[v], iv_ranges[v][0]))
    assert len(matching) == s_S
    left_matched = {x for x, _y in matching}
    right_matched = {y for _x, y in matching}
    assert left_matched == set(range(s_S))
    assert len(right_matched) == s_S and all(y >= i_start for y in right_matched)

    # Literal forward YES witness for i* = 0, K = {0, 1, 2}: build exact surviving adjacency and run BFS!
    i_star = 0
    T_star = bits_of(i_star, ell)
    K_set = {0, 1, 2}
    c1_S = set(u1_ids) | {a_ids[(j, T_star[j])] for j in range(ell)} | {v_ids[v] for v in K_set}
    c2_S = set(range(s_S)) - c1_S

    # Component assignment of every vertex in V(G): 1 -> C1, 2 -> C2, 0 -> isolated Y
    part = [0] * num_vertices
    for x in c1_S:
        part[x] = 1
    for x in c2_S:
        part[x] = 2
    for z in range(iu1_start, iu1_start + W_U1):
        part[z] = 1
    for z in range(iu2_start, iu2_start + W_U2):
        part[z] = 2
    for j in range(ell):
        for b in (0, 1):
            p_ab = 1 if b == T_star[j] else 2
            lo, hi = ia_ranges[(j, b)]
            for z in range(lo, hi):
                part[z] = p_ab
    for v in range(n):
        p_v = 1 if v in K_set else 2
        lo, hi = iv_ranges[v]
        for z in range(lo, hi):
            part[z] = p_v
    for idx_y, (i_y, _Ty, u_y, v_y) in enumerate(spec["Y_items"]):
        if i_y == i_star and u_y in K_set and v_y in K_set:
            part[y_start + idx_y] = 1
        else:
            part[y_start + idx_y] = 0

    # Construct literal surviving graph G \ E' and count deleted edges directly
    adj_surv = [[] for _ in range(num_vertices)]
    deleted_edges = 0
    kept_edges = 0

    def add_i_vertex(z: int, nbrs: tuple[int, ...]) -> None:
        nonlocal deleted_edges, kept_edges
        pz = part[z]
        for x in nbrs:
            if pz != 0 and part[x] == pz:
                adj_surv[z].append(x)
                adj_surv[x].append(z)
                kept_edges += 1
            else:
                deleted_edges += 1

    for z in range(iu1_start, iu1_start + W_U1):
        add_i_vertex(z, u1_tuple)
    for z in range(iu2_start, iu2_start + W_U2):
        add_i_vertex(z, u2_tuple)
    for j in range(ell):
        for b in (0, 1):
            nbrs = u12_tuple + (a_ids[(j, b)],)
            lo, hi = ia_ranges[(j, b)]
            for z in range(lo, hi):
                add_i_vertex(z, nbrs)
    for v in range(n):
        nbrs = u12_tuple + (v_ids[v],)
        lo, hi = iv_ranges[v]
        for z in range(lo, hi):
            add_i_vertex(z, nbrs)
    for idx_y, nbrs in enumerate(y_neighbors):
        add_i_vertex(y_start + idx_y, nbrs)

    assert deleted_edges == k
    assert kept_edges == spec["K_star"]
    assert deleted_edges + kept_edges == literal_edge_count

    # Run literal BFS across all vertices of G \ E'
    visited = bytearray(num_vertices)
    comp_sizes = []
    for s in range(num_vertices):
        if visited[s]:
            continue
        q = deque([s])
        visited[s] = 1
        sz = 0
        while q:
            cur = q.popleft()
            sz += 1
            for nxt in adj_surv[cur]:
                if not visited[nxt]:
                    visited[nxt] = 1
                    q.append(nxt)
        comp_sizes.append(sz)
    assert max(comp_sizes) == h
    assert sorted(comp_sizes, reverse=True)[:2] == [h, h]
    assert all(sz == 1 for sz in sorted(comp_sizes, reverse=True)[2:])
    assert sum(comp_sizes) == num_vertices
    assert num_vertices == 152326
    return num_vertices


def z3_check_exact_4comp_qflia(spec: dict, target_kept: int) -> bool:
    """Exact QF_LIA solver for T_{h+1}-Free Edge Deletion on the literal unscaled spec,
    with U1 in C0, U2 in C1, and completely unrestricted assignment of every vertex in A, V,
    I_{U1}, I_{U2}, I_A, I_V, Y across 4 components C0, C1, C2, C3 (plus isolation for I_fill/Y)."""
    n = spec["n"]
    ell = spec["ell"]
    D_big = spec["D_big"]
    D_small = spec["D_small"]
    W_U1 = spec["W_U1"]
    W_U2 = spec["W_U2"]
    W_A = spec["W_A"]
    W_V = spec["W_V"]
    h = spec["h"]
    Y_items = spec["Y_items"]

    # 4 components: j=0 (contains U1), j=1 (contains U2), j=2, j=3 (extra components),
    # plus bucket 4 = isolated singletons (0 kept edges, no size cap)
    Q = 4
    s = make_solver("QF_LIA")

    # Binary placement of A (2*ell vertices) and V (n vertices) into components 0..Q-1
    xA = {}
    for jb in range(2 * ell):
        for j in range(Q):
            var = z3.Int(f"xA_{jb}_{j}")
            s.add(var >= 0, var <= 1)
            xA[(jb, j)] = var
        s.add(z3.Sum([xA[(jb, j)] for j in range(Q)]) == 1)

    xV = {}
    for v in range(n):
        for j in range(Q):
            var = z3.Int(f"xV_{v}_{j}")
            s.add(var >= 0, var <= 1)
            xV[(v, j)] = var
        s.add(z3.Sum([xV[(v, j)] for j in range(Q)]) == 1)

    # Integer counts of I_{U1}, I_{U2} in each component 0..Q-1 (remainder isolated)
    mU1 = [z3.Int(f"mU1_{j}") for j in range(Q)]
    mU2 = [z3.Int(f"mU2_{j}") for j in range(Q)]
    for j in range(Q):
        s.add(mU1[j] >= 0, mU2[j] >= 0)
    s.add(z3.Sum(mU1) <= W_U1)
    s.add(z3.Sum(mU2) <= W_U2)

    # Integer counts of I_a and I_v in each component 0..Q-1, plus exact linearized bonus g <= min(m, W*x)
    mA = {}
    gA = {}
    for jb in range(2 * ell):
        for j in range(Q):
            mv = z3.Int(f"mA_{jb}_{j}")
            gv = z3.Int(f"gA_{jb}_{j}")
            s.add(mv >= 0, gv >= 0, gv <= mv, gv <= W_A * xA[(jb, j)])
            mA[(jb, j)] = mv
            gA[(jb, j)] = gv
        s.add(z3.Sum([mA[(jb, j)] for j in range(Q)]) <= W_A)

    mV = {}
    gV = {}
    for v in range(n):
        for j in range(Q):
            mv = z3.Int(f"mV_{v}_{j}")
            gv = z3.Int(f"gV_{v}_{j}")
            s.add(mv >= 0, gv >= 0, gv <= mv, gv <= W_V * xV[(v, j)])
            mV[(v, j)] = mv
            gV[(v, j)] = gv
        s.add(z3.Sum([mV[(v, j)] for j in range(Q)]) <= W_V)

    # Binary placement of each y in Y into components 0..Q-1 (or isolated) + exact kept-edge count
    y_place = {}
    y_gain = []
    deg_y = D_small + ell + 2
    for idx_y, (_i, T_i, u, v) in enumerate(Y_items):
        a_indices = [2 * j_bit + T_i[j_bit] for j_bit in range(ell)]
        for j in range(Q):
            yp = z3.Int(f"y_{idx_y}_{j}")
            yg = z3.Int(f"yg_{idx_y}_{j}")
            s.add(yp >= 0, yp <= 1, yg >= 0)
            # yg <= deg_y * yp, AND yg <= exact neighbors of y in C_j
            hub_deg = D_small if j == 0 else 0
            nbr_in_j = hub_deg + z3.Sum([xA[(ai, j)] for ai in a_indices]) + xV[(u, j)] + xV[(v, j)]
            s.add(yg <= deg_y * yp)
            s.add(yg <= nbr_in_j)
            y_place[(idx_y, j)] = yp
            y_gain.append(yg)
        s.add(z3.Sum([y_place[(idx_y, j)] for j in range(Q)]) <= 1)

    # Component capacity constraints |C_j| <= h for j = 0..Q-1
    for j in range(Q):
        hub_sz = D_big if j in (0, 1) else 0
        s_in_j = hub_sz + z3.Sum([xA[(jb, j)] for jb in range(2 * ell)]) + z3.Sum([xV[(v, j)] for v in range(n)])
        fill_in_j = (
            mU1[j]
            + mU2[j]
            + z3.Sum([mA[(jb, j)] for jb in range(2 * ell)])
            + z3.Sum([mV[(v, j)] for v in range(n)])
        )
        y_in_j = z3.Sum([y_place[(idx_y, j)] for idx_y in range(len(Y_items))]) if Y_items else 0
        s.add(s_in_j + fill_in_j + y_in_j <= h)

    # Exact total kept edges
    mF0 = z3.Sum([mA[(jb, 0)] for jb in range(2 * ell)] + [mV[(v, 0)] for v in range(n)])
    mF1 = z3.Sum([mA[(jb, 1)] for jb in range(2 * ell)] + [mV[(v, 1)] for v in range(n)])
    total_B = D_big * (mU1[0] + mF0) + D_big * (mU2[1] + mF1)
    total_G = z3.Sum(
        [gA[(jb, j)] for jb in range(2 * ell) for j in range(Q)]
        + [gV[(v, j)] for v in range(n) for j in range(Q)]
    )
    total_Y = z3.Sum(y_gain) if y_gain else 0
    s.add(total_B + total_G + total_Y >= target_kept)

    res = s.check()
    assert res in (z3.sat, z3.unsat), f"Unexpected Z3 result: {res}"
    return res == z3.sat


def z3_check_arbitrary_hub_split_exact(spec: dict) -> None:
    """Verify via exact bit-linearized QF_LIA (zero relaxation) that ANY arbitrary splitting or
    merging of hubs U1 and U2 across Q=4 components (other than placing U1 intact in one component
    and U2 intact in a distinct component) cannot achieve kept >= K* even under the optimistic
    upper bounds G_match <= f and E_Y_kept <= E_Y_max."""
    D_big = spec["D_big"]
    f = spec["f"]
    h = spec["h"]
    W_U1 = spec["W_U1"]
    W_U2 = spec["W_U2"]
    E_Y_max = spec["E_Y_max"]
    K_star = spec["K_star"]

    s = make_solver("QF_LIA")
    Q = 4
    n_bits = D_big.bit_length()
    alpha = []
    beta = []
    m1 = [z3.Int(f"m1_{j}") for j in range(Q)]
    m2 = [z3.Int(f"m2_{j}") for j in range(Q)]
    mF = [z3.Int(f"mF_{j}") for j in range(Q)]
    B_terms = []

    for j in range(Q):
        s.add(m1[j] >= 0, m2[j] >= 0, mF[j] >= 0)
        pj = m1[j] + mF[j]
        qj = m2[j] + mF[j]
        a_bits = []
        b_bits = []
        for b in range(n_bits):
            ab = z3.Int(f"ab_{j}_{b}")
            bb = z3.Int(f"bb_{j}_{b}")
            s.add(ab >= 0, ab <= 1, bb >= 0, bb <= 1)
            a_bits.append(ab)
            b_bits.append(bb)
            # Exact product tp = ab * pj and tq = bb * qj (since 0 <= pj, qj <= h)
            tp = z3.Int(f"tp_{j}_{b}")
            tq = z3.Int(f"tq_{j}_{b}")
            s.add(tp >= 0, tp <= pj, tp <= h * ab, tp >= pj - h * (1 - ab))
            s.add(tq >= 0, tq <= qj, tq <= h * bb, tq >= qj - h * (1 - bb))
            w_bit = 1 << b
            B_terms.append(w_bit * tp)
            B_terms.append(w_bit * tq)
        aj = z3.Sum([(1 << b) * a_bits[b] for b in range(n_bits)])
        bj = z3.Sum([(1 << b) * b_bits[b] for b in range(n_bits)])
        alpha.append(aj)
        beta.append(bj)
        s.add(aj + bj + m1[j] + m2[j] + mF[j] <= h)

    s.add(z3.Sum(alpha) == D_big, z3.Sum(beta) == D_big)
    s.add(z3.Sum(m1) <= W_U1, z3.Sum(m2) <= W_U2, z3.Sum(mF) <= f)

    # Exclude intact distinct placement of U1 and U2
    intact_distinct = z3.Or(
        [z3.And(alpha[j] == D_big, beta[k] == D_big) for j in range(Q) for k in range(Q) if j != k]
    )
    s.add(z3.Not(intact_distinct))

    s.add(z3.Sum(B_terms) + f + E_Y_max >= K_star)
    assert s.check() == z3.unsat, "Found non-intact hub split/merge achieving K*!"


def run_suite_c_adversarial_z3() -> int:
    """Run 11 adversarial YES/NO multi-instance suites on the exact unscaled PROOF.md formulas."""
    # Helper graphs
    c4_a = [(0, 1), (1, 2), (2, 3), (0, 3)]  # K_{2,2} on {0,2}|{1,3}
    c4_b = [(0, 1), (1, 3), (3, 2), (2, 0)]  # K_{2,2} on {0,3}|{1,2}
    c4_c = [(0, 2), (2, 1), (1, 3), (3, 0)]  # K_{2,2} on {0,1}|{2,3}
    k23 = [(u, v) for u in (0, 1) for v in (2, 3, 4)]  # Turan T(5,2), 6 edges, triangle-free
    t53 = [e for e in combinations(range(5), 2) if e not in ((0, 1), (2, 3))]  # Turan T(5,3), 8 edges, K_4-free

    suites = [
        # (name, graphs, n, r, expected_yes, check_minus1_sat)
        ("1_t2_n4_r3_YES_tri_vs_C4", [[(0, 1), (1, 2), (0, 2)], c4_a], 4, 3, True, False),
        ("2_t2_n4_r3_NO_Turan_C4_C4_leak_trap", [c4_a, c4_a], 4, 3, False, True),
        ("3_t2_n4_r3_NO_Turan_comp_C4_C4", [c4_a, c4_b], 4, 3, False, True),
        ("4_t2_n4_r3_NO_empty_graphs", [[], []], 4, 3, False, False),
        ("5_t4_n4_r3_YES_4th_instance", [c4_a, c4_b, c4_c, [(1, 2), (2, 3), (1, 3)]], 4, 3, True, False),
        ("6_t4_n4_r3_NO_4_Turan_C4", [c4_a, c4_b, c4_c, c4_a], 4, 3, False, True),
        ("7_t3_padded_n4_r3_NO_3_Turan", [c4_a, c4_b, c4_c], 4, 3, False, True),
        ("8_t2_n5_r3_NO_Turan_K23_K23", [k23, k23], 5, 3, False, True),
        ("9_t2_n5_r3_YES_K23_plus_edge", [k23, k23 + [(0, 1)]], 5, 3, True, False),
        ("10_t2_n5_r4_NO_Turan_T53_T53_extreme", [t53, t53], 5, 4, False, True),
        ("11_t2_n5_r4_YES_T53_plus_edge", [t53, t53 + [(0, 1)]], 5, 4, True, False),
    ]

    for name, graphs, n, r, exp_yes, check_m1 in suites:
        # Cross-check expected_yes via exact brute-force clique finder
        actual_yes = any(find_clique(n, canonical_edges(g), r) is not None for g in graphs)
        assert actual_yes == exp_yes, f"Mismatch on {name}"

        spec = build_spec(graphs, n, r)
        # Verify exact 4-component QF_LIA equivalence at K_star
        sat_kstar = z3_check_exact_4comp_qflia(spec, spec["K_star"])
        assert sat_kstar == exp_yes, f"QF_LIA K* mismatch on {name}: got {sat_kstar}, expected {exp_yes}"

        if exp_yes:
            # Verify K_star is the exact maximum kept edges (K_star + 1 is UNSAT)
            assert not z3_check_exact_4comp_qflia(spec, spec["K_star"] + 1), f"Exceeded K* on {name}!"
        elif check_m1:
            # Verify the Turan traps genuinely get within 1 edge of K* (confirming tightness!)
            assert z3_check_exact_4comp_qflia(spec, spec["K_star"] - 1), f"Expected K*-1 SAT on {name}"

    # Verify arbitrary U1/U2 splitting/merging across 4 components is UNSAT via bit-linearized QF_LIA
    z3_check_arbitrary_hub_split_exact(build_spec([c4_a, c4_b], 4, 3))
    z3_check_arbitrary_hub_split_exact(build_spec([t53, t53], 5, 4))

    assert len(suites) == 11
    return len(suites)


def main() -> int:
    verify_ast_strict_zero_float(pathlib.Path(__file__))
    ineq_count = verify_suite_a_inequalities()
    lit_v = verify_suite_b_literal_graph_and_fallbacks()
    suite_count = run_suite_c_adversarial_z3()
    print(
        "PASS: Two-hub OR-cross-composition for T_{h+1}-Free Edge Deletion in vc(G) verified "
        f"({ineq_count} exact parameter triples, literal {lit_v:,}-vertex graph + matching vc==32 + "
        f"BFS |E'|==k check, {suite_count} adversarial YES/NO Z3 QF_LIA suites incl. Turan C_2-leakage "
        "traps + 2 exact 4-component arbitrary-hub-split QF_LIA checks; zero-float, AST-clean)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
