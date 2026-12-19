#!/usr/bin/env python3
"""Exact zero-float verification for the disproof of Yufei Zhao's Conjecture 9.6
("Local constraints imply bounded extrema", arXiv:1610.09210v2, L1264-1269).

Uses pure stdlib exact arithmetic (int / Fraction only; zero floating-point ops).
Run with:
    .venv/bin/python -B -W error -u targets/zhao-1610.09210-local-constraints-extrema/verify.py
"""

from collections import deque
from fractions import Fraction
import itertools


# ---------------------------------------------------------------------------
# Primitive 3-regular-except-ports gadgets (all simple graphs)
# ---------------------------------------------------------------------------

# 5-vertex balancer / tag-endcap Q: root r=0 (deg 2), K4 minus edge (3,4) on {1,2,3,4}
Q_N = 5
Q_EDGES = [(0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3), (2, 4)]

# 8-vertex asymmetric 2-port gadget U: p_in=0 (deg 2), p_out=1 (deg 2), others deg 3
# Unique triangle is {4, 6, 7}; vertex 0 is adjacent to 7, vertex 1 has neighbors {3, 5}.
U_N = 8
U_EDGES = [
    (0, 2), (0, 7),
    (1, 3), (1, 5),
    (2, 3), (2, 5),
    (3, 6),
    (4, 5), (4, 6), (4, 7),
    (6, 7),
]

# 6-vertex K_{3,3}^- block: bipartition {0, 2, 3} and {1, 4, 5} minus edge (0, 1)
# p_in=0 (deg 2), p_out=1 (deg 2), others deg 3
K33M_N = 6
K33M_EDGES = sorted(
    (min(a, b), max(a, b))
    for a in (0, 2, 3)
    for b in (1, 4, 5)
    if not (a == 0 and b == 1)
)

# 7-vertex cap endcap E_cap: K_{3,3} on {1,2,3} x {4,5,6} with edge (1,4) subdivided by root r=0
ECAP_N = 7
ECAP_EDGES = sorted(
    [(0, 1), (0, 4)]
    + [
        (a, b)
        for a in (1, 2, 3)
        for b in (4, 5, 6)
        if not (a == 1 and b == 4)
    ]
)

# Construction parameters
K_PORT = 2       # 2^2 = 4 pairwise non-isomorphic port tags (N, E, S, W)
K_CORNER = 4     # 2^4 = 16 pairwise non-isomorphic corner tags (enough for any |T| <= 16)
L_CAP = 5        # cap A = 5 copies of K_{3,3}^- + E_cap (v_A = 37)
R_BALL = 50      # forbidden-ball radius (strictly exceeds max 2x2 neighborhood radius 44)


# ---------------------------------------------------------------------------
# Basic graph helpers (pure exact integer / combinatorial)
# ---------------------------------------------------------------------------

def make_adj(n, edges):
    adj = [set() for _ in range(n)]
    seen = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, f"invalid edge {(u, v)}"
        e = (u, v) if u < v else (v, u)
        assert e not in seen, f"duplicate edge {e}"
        seen.add(e)
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_connected(n, adj, skip_edge=None):
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if skip_edge is not None and ((u == skip_edge[0] and v == skip_edge[1]) or (u == skip_edge[1] and v == skip_edge[0])):
                continue
            if v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == n


def is_2_edge_connected(n, edges):
    adj = make_adj(n, edges)
    if not is_connected(n, adj):
        return False
    for e in edges:
        if not is_connected(n, adj, skip_edge=e):
            return False
    return True


def shortest_cycle_through(adj, s, limit=8):
    """Exact length of shortest simple cycle containing vertex s (or limit+1 if > limit)."""
    best = limit + 1
    for u in adj[s]:
        dist = {u: 0}
        q = deque([u])
        while q:
            x = q.popleft()
            d = dist[x]
            if d + 2 >= best:
                continue
            for y in adj[x]:
                if (x == u and y == s) or (x == s and y == u):
                    continue
                if y == s:
                    best = min(best, d + 2)
                elif y not in dist and d + 1 < limit - 1:
                    dist[y] = d + 1
                    q.append(y)
    return best


def bfs_distances(adj, start):
    n = len(adj)
    dist = [-1] * n
    dist[start] = 0
    q = deque([start])
    while q:
        u = q.popleft()
        du = dist[u]
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = du + 1
                q.append(v)
    return dist


def brute_indep_rooted(n, edges, root=0):
    """Exact brute-force (i(G-r), i(G-N[r])) over all 2^n subsets."""
    c0 = 0
    c1 = 0
    for mask in range(1 << n):
        ok = True
        for u, v in edges:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if not ok:
            continue
        if (mask >> root) & 1:
            c1 += 1
        else:
            c0 += 1
    return c0, c1


def brute_transfer_2port(n, edges, pin=0, pout=1):
    """Exact brute-force 2x2 transfer matrix T[s_in][s_out] over all 2^n subsets."""
    T = [[0, 0], [0, 0]]
    for mask in range(1 << n):
        ok = True
        for u, v in edges:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if not ok:
            continue
        T[(mask >> pin) & 1][(mask >> pout) & 1] += 1
    return T


def matmul(A, B):
    m = len(A)
    k = len(B)
    p = len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(p)] for i in range(m)]


def matvec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def check_spd_exact_ldlt(A, name):
    """Verify real symmetric matrix A is strictly positive definite via exact Fraction LDL^T."""
    n = len(A)
    for i in range(n):
        for j in range(n):
            assert A[i][j] == A[j][i], f"{name} not symmetric at ({i},{j})"
    L = [[Fraction(0)] * n for _ in range(n)]
    D = [Fraction(0)] * n
    for i in range(n):
        L[i][i] = Fraction(1)
        pivot = Fraction(A[i][i]) - sum(L[i][k] * L[i][k] * D[k] for k in range(i))
        assert pivot > 0, f"{name} failed SPD at pivot {i}: {pivot}"
        D[i] = pivot
        for j in range(i + 1, n):
            L[j][i] = (Fraction(A[j][i]) - sum(L[j][k] * L[i][k] * D[k] for k in range(i))) / D[i]
    # Reconstruct L D L^T and confirm exact equality with A
    for i in range(n):
        for j in range(n):
            val = sum(L[i][k] * D[k] * L[j][k] for k in range(min(i, j) + 1))
            assert val == Fraction(A[i][j]), f"{name} LDL^T mismatch at ({i},{j})"
    return D


# ---------------------------------------------------------------------------
# Explicit graph builder for tags, caps, tiles, and model graphs
# ---------------------------------------------------------------------------

class GraphBuilder:
    def __init__(self):
        self.n = 0
        self.edges = []

    def add_vertices(self, count):
        s = self.n
        self.n += count
        return list(range(s, s + count))

    def add_edge(self, u, v):
        assert u != v
        e = (u, v) if u < v else (v, u)
        self.edges.append(e)

    def add_gadget(self, k, local_edges):
        vs = self.add_vertices(k)
        for u, v in local_edges:
            self.add_edge(vs[u], vs[v])
        return vs

    def add_tag(self, bits):
        prev_out = None
        root = None
        for b in bits:
            vs = self.add_gadget(U_N, U_EDGES)
            pin, pout = (vs[0], vs[1]) if b == 0 else (vs[1], vs[0])
            if root is None:
                root = pin
            else:
                self.add_edge(prev_out, pin)
            prev_out = pout
        qv = self.add_gadget(Q_N, Q_EDGES)
        self.add_edge(prev_out, qv[0])
        return root

    def add_cap(self, L=L_CAP):
        prev_out = None
        root = None
        for _ in range(L):
            vs = self.add_gadget(K33M_N, K33M_EDGES)
            pin, pout = vs[0], vs[1]
            if root is None:
                root = pin
            else:
                self.add_edge(prev_out, pin)
            prev_out = pout
        ev = self.add_gadget(ECAP_N, ECAP_EDGES)
        self.add_edge(prev_out, ev[0])
        return root

    def add_bridge(self, p1, p2):
        m = self.add_vertices(1)[0]
        qv = self.add_gadget(Q_N, Q_EDGES)
        self.add_edge(p1, m)
        self.add_edge(p2, m)
        self.add_edge(m, qv[0])
        return m

    def add_tile(self, tile_bits):
        # 8-cycle: 0=u_NW, 1=u_N, 2=u_NE, 3=u_E, 4=u_SE, 5=u_S, 6=u_SW, 7=u_W
        cyc = self.add_vertices(8)
        for i in range(8):
            self.add_edge(cyc[i], cyc[(i + 1) % 8])
        ports = {}
        for idx, (dname, dbits) in enumerate([("N", (0, 0)), ("E", (0, 1)), ("S", (1, 0)), ("W", (1, 1))]):
            p = self.add_vertices(1)[0]
            self.add_edge(cyc[2 * idx + 1], p)
            r = self.add_tag(dbits)
            self.add_edge(p, r)
            ports[dname] = p
        for idx, cbits in [(0, tile_bits), (2, (0, 0, 0, 0)), (4, (0, 0, 0, 0)), (6, (0, 0, 0, 0))]:
            r = self.add_tag(cbits)
            self.add_edge(cyc[idx], r)
        return cyc, ports


def exact_indep_via_cut_edge_blocks(n, edges, root):
    """Independently compute (i(G-root), i(G-N[root])) on ANY explicit chain-of-blocks graph
    directly from its raw edge list by finding its actual cut-edges and brute-forcing each
    2-edge-connected block."""
    adj = make_adj(n, edges)
    cut_edges = []
    for e in edges:
        if not is_connected(n, adj, skip_edge=e):
            cut_edges.append(e)
    cut_set = set(cut_edges)

    # Find 2-edge-connected components (blocks)
    comp_id = [-1] * n
    blocks = []
    for v in range(n):
        if comp_id[v] != -1:
            continue
        cid = len(blocks)
        verts = []
        q = deque([v])
        comp_id[v] = cid
        while q:
            x = q.popleft()
            verts.append(x)
            for y in adj[x]:
                e = (x, y) if x < y else (y, x)
                if e in cut_set:
                    continue
                if comp_id[y] == -1:
                    comp_id[y] = cid
                    q.append(y)
        blocks.append(verts)

    # Build block tree rooted at comp_id[root]
    b_adj = [[] for _ in range(len(blocks))]
    for u, v in cut_edges:
        cu, cv = comp_id[u], comp_id[v]
        assert cu != cv
        b_adj[cu].append((cv, u, v))
        b_adj[cv].append((cu, v, u))

    def solve_block(cid, parent_cid, entry_vertex):
        # Children of this block in block tree
        children = [(ncid, my_v, ch_v) for (ncid, my_v, ch_v) in b_adj[cid] if ncid != parent_cid]
        # Solve children first; for each child attached to my_v by cut-edge (my_v, ch_v),
        # multiply vertex weight of my_v by (c0+c1) if my_v=0, c0 if my_v=1
        child_wt = {}
        for ncid, my_v, ch_v in children:
            c0, c1 = solve_block(ncid, cid, ch_v)
            w0, w1 = child_wt.get(my_v, (1, 1))
            child_wt[my_v] = (w0 * (c0 + c1), w1 * c0)

        verts = blocks[cid]
        k = len(verts)
        assert k <= 10, f"block too large ({k}) for brute force"
        idx_map = {v: i for i, v in enumerate(verts)}
        local_edges = [
            (idx_map[u], idx_map[v])
            for u, v in edges
            if u in idx_map and v in idx_map
        ]
        e_idx = idx_map[entry_vertex]
        r0 = 0
        r1 = 0
        for mask in range(1 << k):
            ok = True
            for a, b in local_edges:
                if ((mask >> a) & 1) and ((mask >> b) & 1):
                    ok = False
                    break
            if not ok:
                continue
            wt = 1
            for v, (w0, w1) in child_wt.items():
                wt *= w1 if ((mask >> idx_map[v]) & 1) else w0
            if (mask >> e_idx) & 1:
                r1 += wt
            else:
                r0 += wt
        return r0, r1

    return solve_block(comp_id[root], -1, root), len(blocks), [len(b) for b in blocks]


def decode_tag_orientation(n, edges, root):
    """Canonical orientation decoder for a rooted tag (M_sigma, root) using ONLY
    unlabeled graph invariants (cut-edges, 2-edge-connected blocks, and unique triangle)."""
    adj = make_adj(n, edges)
    cut_set = {e for e in edges if not is_connected(n, adj, skip_edge=e)}

    # Walk the chain of blocks from root
    comp_id = [-1] * n
    blocks = []
    for v in range(n):
        if comp_id[v] != -1:
            continue
        cid = len(blocks)
        verts = []
        q = deque([v])
        comp_id[v] = cid
        while q:
            x = q.popleft()
            verts.append(x)
            for y in adj[x]:
                e = (x, y) if x < y else (y, x)
                if e in cut_set:
                    continue
                if comp_id[y] == -1:
                    comp_id[y] = cid
                    q.append(y)
        blocks.append(verts)

    b_adj = [[] for _ in range(len(blocks))]
    for u, v in cut_set:
        cu, cv = comp_id[u], comp_id[v]
        b_adj[cu].append((cv, u, v))
        b_adj[cv].append((cu, v, u))

    bits = []
    curr = comp_id[root]
    prev = -1
    entry_v = root
    while True:
        verts = blocks[curr]
        nexts = [(nc, mv, nv) for (nc, mv, nv) in b_adj[curr] if nc != prev]
        if len(verts) == 5:
            assert len(nexts) == 0, "Q must be end block"
            break
        assert len(verts) == 8 and len(nexts) == 1
        # Find triangles inside this 8-vertex block
        vset = set(verts)
        tris = [
            (a, b, c)
            for a in verts
            for b in verts
            if b > a and b in adj[a]
            for c in verts
            if c > b and c in adj[a] and c in adj[b]
        ]
        assert len(tris) == 1, f"expected unique triangle, got {tris}"
        tri_verts = set(tris[0])
        touches_tri = any(nb in tri_verts for nb in adj[entry_v] if nb in vset)
        bits.append(0 if touches_tri else 1)
        nc, _mv, nv = nexts[0]
        prev = curr
        curr = nc
        entry_v = nv
    return tuple(bits)


# ---------------------------------------------------------------------------
# Main verification pipeline
# ---------------------------------------------------------------------------

def main():
    print("=== [1] Verifying primitive gadgets (Q, U, K33-, E_cap) ===")
    for name, n, edges, deg2_verts, max_cyc_expected in [
        ("Q", Q_N, Q_EDGES, {0}, 4),
        ("U", U_N, U_EDGES, {0, 1}, 5),
        ("K33-", K33M_N, K33M_EDGES, {0, 1}, 4),
        ("E_cap", ECAP_N, ECAP_EDGES, {0}, 5),
    ]:
        adj = make_adj(n, edges)
        for v in range(n):
            expected_deg = 2 if v in deg2_verts else 3
            assert len(adj[v]) == expected_deg, f"{name}: deg({v})={len(adj[v])} != {expected_deg}"
        assert is_2_edge_connected(n, edges), f"{name} not 2-edge-connected"
        cyc_lens = [shortest_cycle_through(adj, v, limit=8) for v in range(n)]
        assert max(cyc_lens) == max_cyc_expected, f"{name}: max cycle len {max(cyc_lens)} != {max_cyc_expected}"
        print(f"  {name:5s}: n={n}, |E|={len(edges)}, 2-edge-conn=True, min_cycle_per_v={cyc_lens}")

    # Verify U distances, unique triangle, and complete automorphism asymmetry (all 8! perms)
    adjU = make_adj(U_N, U_EDGES)
    dU0 = bfs_distances(adjU, 0)
    dU1 = bfs_distances(adjU, 1)
    assert max(dU0) == 3 and dU0[1] == 3
    assert max(dU1) == 3 and dU1[0] == 3
    tris_U = [
        (a, b, c)
        for a in range(U_N)
        for b in range(a + 1, U_N)
        for c in range(b + 1, U_N)
        if b in adjU[a] and c in adjU[a] and c in adjU[b]
    ]
    assert tris_U == [(4, 6, 7)], f"Unexpected triangles in U: {tris_U}"
    assert 7 in adjU[0] and adjU[1] == {3, 5} and adjU[1].isdisjoint({4, 6, 7})

    aut_count = 0
    swap_aut = False
    for perm in itertools.permutations(range(U_N)):
        if all((perm[v] in adjU[perm[u]]) for u, v in U_EDGES):
            aut_count += 1
            if perm[0] == 1 or perm[1] == 0:
                swap_aut = True
    assert not swap_aut, "Found automorphism swapping p_in and p_out!"
    print(f"  U: unique triangle={tris_U[0]}, |Aut(U)|={aut_count}, swap_aut=False (checked all 8!=40320 perms)")

    # Verify triangle-freeness of K33- and E_cap and exact distances
    for name, n, edges, expected_maxd in [("K33-", K33M_N, K33M_EDGES, 3), ("E_cap", ECAP_N, ECAP_EDGES, 2)]:
        adj = make_adj(n, edges)
        tris = [
            (a, b, c)
            for a in range(n)
            for b in range(a + 1, n)
            for c in range(b + 1, n)
            if b in adj[a] and c in adj[a] and c in adj[b]
        ]
        assert len(tris) == 0, f"{name} has triangles: {tris}"
        d0 = bfs_distances(adj, 0)
        assert max(d0) == expected_maxd
    dQ0 = bfs_distances(make_adj(Q_N, Q_EDGES), 0)
    assert max(dQ0) == 2

    # Exact independent-set counts & transfer matrices of primitives
    q0, q1 = brute_indep_rooted(Q_N, Q_EDGES, root=0)
    assert (q0, q1) == (6, 3)
    wQ0, wQ1 = q0 + q1, q0  # (9, 6)
    i_Ebr = wQ0 + wQ1       # 15
    M = [[wQ0 + wQ1, wQ0], [wQ0, wQ0]]  # [[15, 9], [9, 9]]
    assert M == [[15, 9], [9, 9]]
    check_spd_exact_ldlt(M, "M")

    TU = brute_transfer_2port(U_N, U_EDGES, pin=0, pout=1)
    assert TU == [[16, 8], [8, 3]], f"Unexpected T(U): {TU}"
    assert TU[0][1] == TU[1][0], "T(U) not symmetric!"

    TK = brute_transfer_2port(K33M_N, K33M_EDGES, pin=0, pout=1)
    assert TK == [[7, 4], [4, 1]]

    ec0, ec1 = brute_indep_rooted(ECAP_N, ECAP_EDGES, root=0)
    assert (ec0, ec1) == (16, 7)
    print(f"  Exact counts: Q=({q0},{q1}), i(E_br)={i_Ebr}, M={M}, T(U)={TU}, T(K33-)={TK}, E_cap=({ec0},{ec1})")

    # -----------------------------------------------------------------------
    print("=== [2] Verifying all 4 port tags, all 16 corner tags, and cap A ===")
    W = [[1, 1], [1, 0]]
    TWU = matmul(TU, W)

    # Check port tags (k=2) and corner tags (k=4) by building EVERY explicit graph
    expected_tag_vecs = {}
    for k, label in [(K_PORT, "port"), (K_CORNER, "corner")]:
        v_formula = [q0, q1]
        for _ in range(k):
            v_formula = matvec(TWU, v_formula)
        expected_tag_vecs[k] = tuple(v_formula)

        decoded_set = set()
        for bits in itertools.product((0, 1), repeat=k):
            gb = GraphBuilder()
            root = gb.add_tag(bits)
            assert gb.n == 8 * k + 5
            adj = make_adj(gb.n, gb.edges)
            for v in range(gb.n):
                assert len(adj[v]) == (2 if v == root else 3)
                assert shortest_cycle_through(adj, v, limit=6) <= 5
            # Exact depth from attachment vertex (1 + max dist from root)
            depth = 1 + max(bfs_distances(adj, root))
            assert depth == 4 * k + 3, f"tag depth {depth} != {4*k+3}"
            # Independent exact computation from raw edge list
            (c0, c1), nblocks, _sizes = exact_indep_via_cut_edge_blocks(gb.n, gb.edges, root)
            assert nblocks == k + 1
            assert (c0, c1) == tuple(v_formula), f"mismatch on {bits}: {(c0, c1)} != {v_formula}"
            # Canonical unlabeled orientation decoding
            dec = decode_tag_orientation(gb.n, gb.edges, root)
            assert dec == bits, f"decode mismatch: {dec} != {bits}"
            decoded_set.add(dec)
        assert len(decoded_set) == (1 << k)
        w0, w1 = v_formula[0] + v_formula[1], v_formula[0]
        print(
            f"  All {1 << k:2d} {label:6s} tags (k={k}, v={8*k+5}, depth={4*k+3}): "
            f"identical (i(M), i(M-r))=({w0}, {w1}), pairwise non-isomorphic=True"
        )

    wp0 = expected_tag_vecs[K_PORT][0] + expected_tag_vecs[K_PORT][1]
    wp1 = expected_tag_vecs[K_PORT][0]
    wc0 = expected_tag_vecs[K_CORNER][0] + expected_tag_vecs[K_CORNER][1]
    wc1 = expected_tag_vecs[K_CORNER][0]
    assert (wp0, wp1) == (8880, 6048)
    assert (wc0, wc1) == (8806656, 5998080)

    # Build explicit cap A (L=5, v_A=37) and verify independently from raw edge list
    gb_cap = GraphBuilder()
    r_cap = gb_cap.add_cap(L_CAP)
    v_A = gb_cap.n
    assert v_A == 6 * L_CAP + 7 == 37
    adj_cap = make_adj(v_A, gb_cap.edges)
    for v in range(v_A):
        assert len(adj_cap[v]) == (2 if v == r_cap else 3)
        assert shortest_cycle_through(adj_cap, v, limit=6) <= 5
    cap_depth = 1 + max(bfs_distances(adj_cap, r_cap))
    assert cap_depth == 4 * L_CAP + 3 == 23
    (i_A_minus_r, i_A_minus_Nr), nblocks_cap, _ = exact_indep_via_cut_edge_blocks(v_A, gb_cap.edges, r_cap)
    assert nblocks_cap == L_CAP + 1
    i_A = i_A_minus_r + i_A_minus_Nr
    # Cross-check with transfer matrix formula
    vec_cap = [ec0, ec1]
    TWK = matmul(TK, W)
    for _ in range(L_CAP):
        vec_cap = matvec(TWK, vec_cap)
    assert (i_A_minus_r, i_A_minus_Nr) == tuple(vec_cap) == (9594855, 4624533)
    assert i_A == 14219388
    print(f"  Cap A (L={L_CAP}, v_A={v_A}, depth={cap_depth}): i(A-r)={i_A_minus_r}, i(A)={i_A}")

    # -----------------------------------------------------------------------
    print("=== [3] Verifying tile tensor Z_B, D4 symmetry, PSD R1/R2, and torus monotonicity ===")
    base_edges = [(i, (i + 1) % 8) for i in range(8)] + [(1, 8), (3, 9), (5, 10), (7, 11)]
    ZB = [[[[0, 0], [0, 0]], [[0, 0], [0, 0]]], [[[0, 0], [0, 0]], [[0, 0], [0, 0]]]]
    for mask in range(1 << 12):
        ok = True
        for u, v in base_edges:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if not ok:
            continue
        wt = 1
        for c in (0, 2, 4, 6):
            wt *= wc1 if ((mask >> c) & 1) else wc0
        for p in (8, 9, 10, 11):
            wt *= wp1 if ((mask >> p) & 1) else wp0
        ZB[(mask >> 8) & 1][(mask >> 9) & 1][(mask >> 10) & 1][(mask >> 11) & 1] += wt

    for a, b, c, d in itertools.product((0, 1), repeat=4):
        assert ZB[a][b][c][d] == ZB[c][b][a][d], "N<->S reflection failed"
        assert ZB[a][b][c][d] == ZB[a][d][c][b], "E<->W reflection failed"
        assert ZB[a][b][c][d] == ZB[b][c][d][a], "90-deg rotation failed"

    # Build R1 (2x2) and R2 (4x4), and independently build them via the midline Gram sum
    # to verify the reflection-positivity factorization R_p = sum_sigma W(sigma) v_sigma v_sigma^T!
    # Single-tile top-half vector given midline spins (u_E, u_W):
    # Top half vertices: u_NW (w_c), u_N (1), u_NE (w_c), p_N (w_p)
    # Edges in top half: (u_NW, u_N), (u_N, u_NE), (u_N, p_N); to midline: (u_NW, u_W), (u_NE, u_E)
    half_vec = {}
    for sE in (0, 1):
        for sW in (0, 1):
            vec = [0, 0]  # indexed by p_N in {0, 1}
            for uNW, uN, uNE, pN in itertools.product((0, 1), repeat=4):
                if (uNW and uN) or (uN and uNE) or (uN and pN):
                    continue
                if (uNW and sW) or (uNE and sE):
                    continue
                wt = (wc1 if uNW else wc0) * (wc1 if uNE else wc0) * (wp1 if pN else wp0)
                vec[pN] += wt
            half_vec[(sE, sW)] = vec

    # Build R1 via Gram sum over midline (u_E, p_E, u_W, p_W, m_h)
    R1_gram = [[0, 0], [0, 0]]
    for uE, pE, uW, pW, mh in itertools.product((0, 1), repeat=5):
        if (uE and pE) or (uW and pW) or (pE and mh) or (pW and mh):
            continue
        w_sig = (wp1 if pE else wp0) * (wp1 if pW else wp0) * (wQ1 if mh else wQ0)
        v = half_vec[(uE, uW)]
        for sS in (0, 1):
            for sN in (0, 1):
                R1_gram[sS][sN] += w_sig * v[sS] * v[sN]

    R1 = [[0, 0], [0, 0]]
    for sS in (0, 1):
        for sN in (0, 1):
            R1[sS][sN] = sum(
                ZB[sN][sE][sS][sW] * M[sE][sW]
                for sE in (0, 1)
                for sW in (0, 1)
            )
    assert R1 == R1_gram, "R1 Gram factorization mismatch!"
    check_spd_exact_ldlt(R1, "R1")

    # Build R2 directly AND via Gram sum over 10-vertex midline
    R2 = [[0] * 4 for _ in range(4)]
    for sS0, sS1, sN0, sN1 in itertools.product((0, 1), repeat=4):
        R2[2 * sS0 + sS1][2 * sN0 + sN1] = sum(
            ZB[sN0][e0][sS0][w0] * M[e0][w1] * ZB[sN1][e1][sS1][w1] * M[e1][w0]
            for e0, w1, e1, w0 in itertools.product((0, 1), repeat=4)
        )
    R2_gram = [[0] * 4 for _ in range(4)]
    for uE0, pE0, uW0, pW0, mh0, uE1, pE1, uW1, pW1, mh1 in itertools.product((0, 1), repeat=10):
        if (uE0 and pE0) or (uW0 and pW0) or (uE1 and pE1) or (uW1 and pW1):
            continue
        if (pE0 and mh0) or (pW1 and mh0) or (pE1 and mh1) or (pW0 and mh1):
            continue
        w_sig = (
            (wp1 if pE0 else wp0) * (wp1 if pW0 else wp0)
            * (wp1 if pE1 else wp0) * (wp1 if pW1 else wp0)
            * (wQ1 if mh0 else wQ0) * (wQ1 if mh1 else wQ0)
        )
        v0 = half_vec[(uE0, uW0)]
        v1 = half_vec[(uE1, uW1)]
        v = [v0[0] * v1[0], v0[0] * v1[1], v0[1] * v1[0], v0[1] * v1[1]]
        for a in range(4):
            for b in range(4):
                R2_gram[a][b] += w_sig * v[a] * v[b]
    assert R2 == R2_gram, "R2 Gram factorization mismatch!"
    check_spd_exact_ldlt(R2, "R2")

    M2 = [[M[i >> 1][j >> 1] * M[i & 1][j & 1] for j in range(4)] for i in range(4)]
    RM1 = matmul(R1, M)
    RM2 = matmul(R2, M2)
    Z11 = sum(RM1[i][i] for i in range(2))
    RM1_sq = matmul(RM1, RM1)
    Z12 = sum(RM1_sq[i][i] for i in range(2))
    Z21 = sum(RM2[i][i] for i in range(4))
    RM2_sq = matmul(RM2, RM2)
    Z22 = sum(RM2_sq[i][i] for i in range(4))

    assert Z11 == 779378967443569649436295561219409073150955094016
    assert Z12 == Z21
    assert Z11 ** 2 > Z12
    assert Z12 ** 2 > Z22
    print(f"  Z_B passes D4 symmetry; R1 & R2 match midline Gram sums and are exact SPD")
    print(f"  Z(1,1) = {Z11}")
    print(f"  Z(1,2) == Z(2,1) = True; Z(1,1)^2 > Z(1,2), Z(1,2)^2 > Z(2,2) verified")

    # -----------------------------------------------------------------------
    print("=== [4] Verifying THE MASTER STRICT INTEGER INEQUALITY (Gamma > 1) ===")
    v_B = 12 + 4 * (8 * K_PORT + 5) + 4 * (8 * K_CORNER + 5)
    v_br = 1 + Q_N
    v_cell = v_B + 2 * v_br
    assert (v_B, v_br, v_cell, v_A) == (244, 6, 256, 37)
    delta_v = 2 * v_A - v_br
    assert delta_v == 68 > 0

    lhs = pow(i_A_minus_r, 2 * v_cell)
    rhs = pow(i_Ebr, v_cell) * pow(Z11, delta_v)
    assert lhs > rhs, "Master integer inequality FAILED!"
    bit_gap = lhs.bit_length() - rhs.bit_length()
    print(f"  v_B={v_B}, v_br={v_br}, v_cell={v_cell}, v_A={v_A}, 2*v_A - v_br={delta_v}")
    print(f"  LHS = i(A-r)^(2*v_cell) bit_length = {lhs.bit_length()}")
    print(f"  RHS = i(E_br)^v_cell * Z(1,1)^(2*v_A-v_br) bit_length = {rhs.bit_length()}")
    print(f"  STRICT INEQUALITY LHS > RHS VERIFIED (margin: +{bit_gap} bits > 2^{bit_gap - 1})")

    # -----------------------------------------------------------------------
    print("=== [5] Verifying explicit 1296-vertex model graph M_2x2 and C_2 x P_2 ===")
    gb = GraphBuilder()
    tiles = {}
    tile_codes = {
        (0, 0): (0, 0, 0, 1),
        (1, 0): (0, 0, 1, 0),
        (0, 1): (0, 1, 0, 0),
        (1, 1): (1, 0, 0, 0),
    }
    for i in range(2):
        for j in range(2):
            tiles[(i, j)] = gb.add_tile(tile_codes[(i, j)])
    mids = []
    for j in range(2):
        mids.append(gb.add_bridge(tiles[(0, j)][1]["E"], tiles[(1, j)][1]["W"]))
    for i in range(2):
        mids.append(gb.add_bridge(tiles[(i, 0)][1]["N"], tiles[(i, 1)][1]["S"]))
    for j in range(2):
        gb.add_edge(tiles[(0, j)][1]["W"], gb.add_cap(L_CAP))
        gb.add_edge(tiles[(1, j)][1]["E"], gb.add_cap(L_CAP))
    for i in range(2):
        gb.add_edge(tiles[(i, 0)][1]["S"], gb.add_cap(L_CAP))
        gb.add_edge(tiles[(i, 1)][1]["N"], gb.add_cap(L_CAP))

    v_M22 = 4 * v_cell + 4 * delta_v
    assert gb.n == v_M22 == 1296
    adj_M = make_adj(gb.n, gb.edges)
    assert all(len(adj_M[v]) == 3 for v in range(gb.n))
    assert len(gb.edges) == 3 * gb.n // 2 == 1944

    # Verify V_core vs V_pend dichotomy on all 1296 vertices
    core_set = set()
    pend_set = set()
    for v in range(gb.n):
        c = shortest_cycle_through(adj_M, v, limit=8)
        if c > 7:
            core_set.add(v)
        else:
            assert c <= 5, f"vertex {v} has shortest cycle {c} in (5,7]"
            pend_set.add(v)

    expected_core = set(mids)
    base_cyc_verts = set()
    for cyc, ports in tiles.values():
        expected_core.update(cyc)
        base_cyc_verts.update(cyc)
        expected_core.update(ports.values())
    assert core_set == expected_core and len(core_set) == 52 and len(pend_set) == 1244

    # Verify shortest cycle through every bridge midpoint in M_2x2 is EXACTLY 24
    for m in mids:
        cm = shortest_cycle_through(adj_M, m, limit=25)
        assert cm == 24, f"Expected shortest cycle through midpoint to be 24, got {cm}"

    # Verify exact distance bounds for R = 50:
    # (a) Every vertex of M_2x2 is at distance <= 28 from an ENTIRE base 8-cycle
    # (b) From any vertex of any base 8-cycle, EVERY vertex of M_2x2 is at distance <= 40 <= 49 = R - 1
    max_from_cyc = 0
    for s in base_cyc_verts:
        dists = bfs_distances(adj_M, s)
        max_from_cyc = max(max_from_cyc, max(dists))
    assert max_from_cyc == 40 and max_from_cyc + 2 <= R_BALL - 1

    # Max distance from ANY vertex of M_2x2 to the farthest vertex of its own tile's 8-cycle:
    # For each tile, compute max over its vertices of max distance to its 8-cycle (via BFS from the 8 cycle vertices)
    min_max_dist_to_a_cycle = [10**9] * gb.n
    for cyc, _ports in tiles.values():
        cyc_dists = [bfs_distances(adj_M, c) for c in cyc]
        for v in range(gb.n):
            d_to_entire_cyc = max(cd[v] for cd in cyc_dists)
            if d_to_entire_cyc < min_max_dist_to_a_cycle[v]:
                min_max_dist_to_a_cycle[v] = d_to_entire_cyc
    max_to_entire_cyc = max(min_max_dist_to_a_cycle)
    assert max_to_entire_cyc == 28 and max_to_entire_cyc <= R_BALL - 1

    # Exact independent-set counts on P_2 x P_2 and C_2 x P_2
    u_cap = [i_A, i_A_minus_r]
    u_cap2 = [u_cap[i >> 1] * u_cap[i & 1] for i in range(4)]

    # C_2 x P_2 (1160 vertices)
    i_C2P2 = sum(u_cap2[i] * matvec(R2, matvec(M2, matvec(R2, u_cap2)))[i] for i in range(4))
    v_C2P2 = 4 * v_cell + 2 * delta_v
    assert v_C2P2 == 1160

    # P_2 x P_2 (1296 vertices)
    R2_open = [[0] * 4 for _ in range(4)]
    for sS0, sS1, sN0, sN1 in itertools.product((0, 1), repeat=4):
        R2_open[2 * sS0 + sS1][2 * sN0 + sN1] = sum(
            ZB[sN0][e0][sS0][w0] * u_cap[w0] * M[e0][w1] * ZB[sN1][e1][sS1][w1] * u_cap[e1]
            for e0, w1, e1, w0 in itertools.product((0, 1), repeat=4)
        )
    i_P2P2 = sum(u_cap2[i] * matvec(R2_open, matvec(M2, matvec(R2_open, u_cap2)))[i] for i in range(4))

    assert i_C2P2 * (i_Ebr ** 2) >= Z22 * (i_A_minus_r ** 4)
    assert i_P2P2 * (i_Ebr ** 4) >= Z22 * (i_A_minus_r ** 8)
    assert i_P2P2 <= Z22 * (i_A ** 8)
    assert pow(i_C2P2, v_cell) > pow(Z11, v_C2P2)
    assert pow(i_P2P2, v_cell) > pow(Z11, v_M22)

    print(
        f"  M_2x2 (1296v, 3-reg): |V_core|=52, |V_pend|=1244, midpoint girth=24, "
        f"max_from_cyc={max_from_cyc}, max_to_entire_cyc={max_to_entire_cyc} (all <= R-1={R_BALL - 1})"
    )
    print(f"  Exact i(P_2 x P_2) and i(C_2 x P_2) pass all lower, upper, and strict separation inequalities!")
    print("PASS")


if __name__ == "__main__":
    main()
