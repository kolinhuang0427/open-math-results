"""Independent zero-float verifier for targets/zhao-1610.09210-local-constraints-extrema.

Written directly from PROOF.md and arXiv:1610.09210v2 (extremal_regular.tex)
BEFORE reading the finder's verify.py. Pure stdlib int/Fraction, zero floats, zero `/`.
"""

import ast
from collections import deque
from fractions import Fraction
import itertools
import sys


def make_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert v not in adj[u], f"Parallel edge {(u, v)}"
        adj[u].add(v)
        adj[v].add(u)
    return adj


def brute_ind_sets_by_ports(n, edges, ports=()):
    """Brute-force count independent sets conditioned on indicator tuple of ports."""
    adj = make_adj(n, edges)
    counts = {}
    for bits in itertools.product((0, 1), repeat=len(ports)):
        counts[bits] = 0
    for mask in range(1 << n):
        ok = True
        for u, v in edges:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if ok:
            key = tuple((mask >> p) & 1 for p in ports)
            counts[key] += 1
    return counts


def is_2_edge_connected(n, edges):
    """Check 2-edge-connectivity by removing each edge and running BFS."""
    for idx in range(len(edges)):
        adj = [set() for _ in range(n)]
        for j, (u, v) in enumerate(edges):
            if j != idx:
                adj[u].add(v)
                adj[v].add(u)
        seen = {0}
        q = deque([0])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        if len(seen) != n:
            return False
    return True


def shortest_cycle_len_containing(adj, start, limit):
    """Return min length of a simple cycle through start, or None if > limit."""
    best = limit + 1
    n = len(adj)
    for nb in adj[start]:
        # BFS from nb to other neighbors of start without edge (start, nb)
        dist = [-1] * n
        dist[start] = 0
        dist[nb] = 1
        q = deque([nb])
        while q:
            x = q.popleft()
            if dist[x] >= best - 1:
                continue
            for y in adj[x]:
                if x == nb and y == start:
                    continue
                if y == start:
                    cyc = dist[x] + 1
                    if cyc < best:
                        best = cyc
                elif dist[y] == -1:
                    dist[y] = dist[x] + 1
                    q.append(y)
    return best if best <= limit else None


def bfs_dists(adj, src):
    n = len(adj)
    dist = [-1] * n
    dist[src] = 0
    q = deque([src])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if dist[y] == -1:
                dist[y] = dist[x] + 1
                q.append(y)
    return dist


def matmul(A, B):
    m = len(A)
    k = len(B)
    p = len(B[0])
    return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(p)] for i in range(m)]


def matvec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def kron(A, B):
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    out = [[0] * (na * nb) for _ in range(ma * mb)]
    for i in range(ma):
        for j in range(na):
            for r in range(mb):
                for s in range(nb):
                    out[i * mb + r][j * nb + s] = A[i][j] * B[r][s]
    return out


def check_spd_ldlt(M):
    """Exact rational LDL^T check for strict positive definiteness (zero floats)."""
    n = len(M)
    for i in range(n):
        for j in range(n):
            assert M[i][j] == M[j][i], "Not symmetric"
    A = [[Fraction(M[i][j], 1) for j in range(n)] for i in range(n)]
    L = [[Fraction(1 if i == j else 0, 1) for j in range(n)] for i in range(n)]
    D = [Fraction(0, 1)] * n
    for j in range(n):
        s = A[j][j] - sum(L[j][k] * L[j][k] * D[k] for k in range(j))
        assert s > 0, f"Pivot {j} not positive: {s}"
        D[j] = s
        for i in range(j + 1, n):
            num = A[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))
            L[i][j] = Fraction(num.numerator * s.denominator, num.denominator * s.numerator)
    # Verify L D L^T == M exactly
    for i in range(n):
        for j in range(n):
            val = sum(L[i][k] * D[k] * L[j][k] for k in range(n))
            assert val == M[i][j]
    return D


def find_bridges(n, edges):
    """Return list of bridge edge indices via removal BFS."""
    bridges = []
    for idx in range(len(edges)):
        adj = [set() for _ in range(n)]
        for j, (u, v) in enumerate(edges):
            if j != idx:
                adj[u].add(v)
                adj[v].add(u)
        seen = {0}
        q = deque([0])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        if len(seen) != n:
            bridges.append(idx)
    return bridges


def rooted_tree_of_blocks_ind_vec(n, edges, root):
    """Independent exact rooted independent-set vector (z0, z1) of a graph whose
    2-edge-connected components form a tree, using brute force on each block!
    """
    br_set = set(find_bridges(n, edges))
    adj_nobr = [set() for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        if idx not in br_set:
            adj_nobr[u].add(v)
            adj_nobr[v].add(u)
    comp_id = [-1] * n
    comps = []
    for v in range(n):
        if comp_id[v] != -1:
            continue
        cid = len(comps)
        comp = [v]
        comp_id[v] = cid
        q = deque([v])
        while q:
            x = q.popleft()
            for y in adj_nobr[x]:
                if comp_id[y] == -1:
                    comp_id[y] = cid
                    comp.append(y)
                    q.append(y)
        comps.append(comp)
    # Build block tree
    badj = [[] for _ in range(len(comps))]
    for idx in br_set:
        u, v = edges[idx]
        cu, cv = comp_id[u], comp_id[v]
        badj[cu].append((cv, u, v))
        badj[cv].append((cu, v, u))

    def solve(cid, entry_v, parent_cid):
        verts = comps[cid]
        vset = set(verts)
        vmap = {v: i for i, v in enumerate(verts)}
        local_edges = [(vmap[u], vmap[v]) for u, v in edges if u in vset and v in vset]
        # Gather child bridge attachments
        child_vecs = {}
        for ncid, u_here, v_child in badj[cid]:
            if ncid == parent_cid:
                continue
            cz0, cz1 = solve(ncid, v_child, cid)
            assert u_here not in child_vecs, "Multiple bridges on same vertex"
            # If u_here not in I: cz0 + cz1; if u_here in I: cz0
            child_vecs[vmap[u_here]] = (cz0 + cz1, cz0)
        # Brute-force independent sets on this block weighted by child_vecs
        ep = vmap[entry_v]
        z0 = 0
        z1 = 0
        k = len(verts)
        for mask in range(1 << k):
            ok = True
            for a, b in local_edges:
                if ((mask >> a) & 1) and ((mask >> b) & 1):
                    ok = False
                    break
            if not ok:
                continue
            wt = 1
            for li, (w0, w1) in child_vecs.items():
                wt *= w1 if ((mask >> li) & 1) else w0
            if (mask >> ep) & 1:
                z1 += wt
            else:
                z0 += wt
        return z0, z1

    return solve(comp_id[root], root, -1)


def is_u_reversed(u_verts, u_edges, entry_v, p_in_v, p_out_v):
    """Identify entry port of a copy of U intrinsically via the unique triangle {4,6,7}."""
    vset = set(u_verts)
    adj = {v: set() for v in u_verts}
    for a, b in u_edges:
        if a in vset and b in vset:
            adj[a].add(b)
            adj[b].add(a)
    tris = []
    vs = list(u_verts)
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            if vs[j] not in adj[vs[i]]:
                continue
            for k in range(j + 1, len(vs)):
                if vs[k] in adj[vs[i]] and vs[k] in adj[vs[j]]:
                    tris.append({vs[i], vs[j], vs[k]})
    assert len(tris) == 1
    tri = tris[0]
    if adj[entry_v] & tri:
        return 0
    return 1


def decode_tag_bits(n, edges, root):
    """Decode bitstring sigma directly from unlabeled rooted graph (M_sigma, r_sigma)."""
    br_set = set(find_bridges(n, edges))
    adj_nobr = [set() for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        if idx not in br_set:
            adj_nobr[u].add(v)
            adj_nobr[v].add(u)
    comp_id = [-1] * n
    comps = []
    for v in range(n):
        if comp_id[v] != -1:
            continue
        cid = len(comps)
        comp = [v]
        comp_id[v] = cid
        q = deque([v])
        while q:
            x = q.popleft()
            for y in adj_nobr[x]:
                if comp_id[y] == -1:
                    comp_id[y] = cid
                    comp.append(y)
                    q.append(y)
        comps.append(comp)
    badj = [[] for _ in range(len(comps))]
    for idx in br_set:
        u, v = edges[idx]
        cu, cv = comp_id[u], comp_id[v]
        badj[cu].append((cv, u, v))
        badj[cv].append((cu, v, u))
    cur = comp_id[root]
    entry = root
    prev = -1
    bits = []
    while len(comps[cur]) == 8:
        bits.append(is_u_reversed(comps[cur], edges, entry, None, None))
        nxts = [(ncid, v_child) for ncid, _, v_child in badj[cur] if ncid != prev]
        assert len(nxts) == 1
        prev = cur
        cur, entry = nxts[0]
    assert len(comps[cur]) == 5
    return tuple(bits)


class GraphBuilder:
    def __init__(self):
        self.n = 0
        self.edges = []

    def add_v(self, cnt=1):
        base = self.n
        self.n += cnt
        return list(range(base, base + cnt))

    def add_e(self, u, v):
        self.edges.append((u, v))

    def add_block(self, bn, bedges):
        vs = self.add_v(bn)
        for u, v in bedges:
            self.add_e(vs[u], vs[v])
        return vs


# Primitive graphs straight from PROOF.md §2
Q_N = 5
Q_EDGES = [(0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3), (2, 4)]

U_N = 8
U_EDGES = [
    (0, 2), (0, 7), (1, 3), (1, 5), (2, 3), (2, 5),
    (3, 6), (4, 5), (4, 6), (4, 7), (6, 7),
]

K33M_N = 6
K33M_EDGES = [
    (0, 4), (0, 5), (2, 1), (2, 4), (2, 5), (3, 1), (3, 4), (3, 5),
]

ECAP_N = 7
ECAP_EDGES = [
    (0, 1), (0, 4), (1, 5), (1, 6), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6),
]


def build_tag(gb, sigma):
    prev_out = None
    root = None
    for bit in sigma:
        vs = gb.add_block(U_N, U_EDGES)
        a_j, b_j = (vs[0], vs[1]) if bit == 0 else (vs[1], vs[0])
        if root is None:
            root = a_j
        else:
            gb.add_e(prev_out, a_j)
        prev_out = b_j
    qvs = gb.add_block(Q_N, Q_EDGES)
    gb.add_e(prev_out, qvs[0])
    return root


def build_cap(gb):
    prev_out = None
    root = None
    for _ in range(5):
        vs = gb.add_block(K33M_N, K33M_EDGES)
        if root is None:
            root = vs[0]
        else:
            gb.add_e(prev_out, vs[0])
        prev_out = vs[1]
    evs = gb.add_block(ECAP_N, ECAP_EDGES)
    gb.add_e(prev_out, evs[0])
    return root


def build_tile(gb, sigma_tile):
    # 8-cycle: 0=NW, 1=N, 2=NE, 3=E, 4=SE, 5=S, 6=SW, 7=W
    cyc = gb.add_v(8)
    for i in range(8):
        gb.add_e(cyc[i], cyc[(i + 1) % 8])
    ports = {}
    dir_tags = {"N": (0, 0), "E": (0, 1), "S": (1, 0), "W": (1, 1)}
    dir_side = {"N": 1, "E": 3, "S": 5, "W": 7}
    for d in ("N", "E", "S", "W"):
        p = gb.add_v(1)[0]
        gb.add_e(cyc[dir_side[d]], p)
        r_tag = build_tag(gb, dir_tags[d])
        gb.add_e(p, r_tag)
        ports[d] = p
    for idx, c_sig in [
        (0, sigma_tile),
        (2, (0, 0, 0, 0)),
        (4, (0, 0, 0, 0)),
        (6, (0, 0, 0, 0)),
    ]:
        r_c = build_tag(gb, c_sig)
        gb.add_e(cyc[idx], r_c)
    return cyc, ports


def add_bridge(gb, p1, p2):
    m = gb.add_v(1)[0]
    qvs = gb.add_block(Q_N, Q_EDGES)
    gb.add_e(m, qvs[0])
    gb.add_e(p1, m)
    gb.add_e(p2, m)
    return m, qvs


def build_model_rect(W, H, tile_sigs=None):
    gb = GraphBuilder()
    tiles = {}
    for i in range(W):
        for j in range(H):
            sig = (0, 0, 0, 0) if tile_sigs is None else tile_sigs[(i, j)]
            tiles[(i, j)] = build_tile(gb, sig)
    mids = []
    for i in range(W):
        for j in range(H):
            _, ports = tiles[(i, j)]
            if i + 1 < W:
                m, _ = add_bridge(gb, ports["E"], tiles[(i + 1, j)][1]["W"])
                mids.append(m)
            if j + 1 < H:
                m, _ = add_bridge(gb, ports["N"], tiles[(i, j + 1)][1]["S"])
                mids.append(m)
    for i in range(W):
        r_s = build_cap(gb)
        gb.add_e(tiles[(i, 0)][1]["S"], r_s)
        r_n = build_cap(gb)
        gb.add_e(tiles[(i, H - 1)][1]["N"], r_n)
    for j in range(H):
        r_w = build_cap(gb)
        gb.add_e(tiles[(0, j)][1]["W"], r_w)
        r_e = build_cap(gb)
        gb.add_e(tiles[(W - 1, j)][1]["E"], r_e)
    return gb, tiles, mids


def build_skeleton_torus(p, q):
    """Build weighted skeleton of T_{p, q} directly for independent exact counting."""
    # Per tile: 8 cycle verts (0..7), 4 ports (N,E,S,W)
    wc = (8806656, 5998080)
    wp = (8880, 6048)
    wq = (9, 6)
    n = 0
    weights = []
    edges = []
    tiles = {}
    for i in range(p):
        for j in range(q):
            cyc = list(range(n, n + 8))
            n += 8
            for k in range(8):
                weights.append(wc if k % 2 == 0 else (1, 1))
            for k in range(8):
                edges.append((cyc[k], cyc[(k + 1) % 8]))
            ports = {}
            for d, si in [("N", 1), ("E", 3), ("S", 5), ("W", 7)]:
                pv = n
                n += 1
                weights.append(wp)
                edges.append((cyc[si], pv))
                ports[d] = pv
            tiles[(i, j)] = (cyc, ports)
    for i in range(p):
        for j in range(q):
            m_h = n
            n += 1
            weights.append(wq)
            edges.append((tiles[(i, j)][1]["E"], m_h))
            edges.append((tiles[((i + 1) % p, j)][1]["W"], m_h))
            m_v = n
            n += 1
            weights.append(wq)
            edges.append((tiles[(i, j)][1]["N"], m_v))
            edges.append((tiles[(i, (j + 1) % q)][1]["S"], m_v))
    return n, edges, weights, tiles


def weighted_ind_sum_bf(n, edges, weights):
    total = 0
    for mask in range(1 << n):
        ok = True
        for u, v in edges:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if ok:
            wt = 1
            for i in range(n):
                wt *= weights[i][1] if ((mask >> i) & 1) else weights[i][0]
            total += wt
    return total


def build_row_transfer_matrix(p):
    """Build exact 2^p x 2^p row transfer matrix R_p directly by brute force on row skeleton."""
    wc = (8806656, 5998080)
    wp = (8880, 6048)
    wq = (9, 6)
    n = 0
    weights = []
    edges = []
    p_s = []
    p_n = []
    ports_e = []
    ports_w = []
    for i in range(p):
        cyc = list(range(n, n + 8))
        n += 8
        for k in range(8):
            weights.append(wc if k % 2 == 0 else (1, 1))
        for k in range(8):
            edges.append((cyc[k], cyc[(k + 1) % 8]))
        pn = n; n += 1; weights.append(wp); edges.append((cyc[1], pn)); p_n.append(pn)
        pe = n; n += 1; weights.append(wp); edges.append((cyc[3], pe)); ports_e.append(pe)
        ps = n; n += 1; weights.append(wp); edges.append((cyc[5], ps)); p_s.append(ps)
        pw = n; n += 1; weights.append(wp); edges.append((cyc[7], pw)); ports_w.append(pw)
    for i in range(p):
        mh = n; n += 1; weights.append(wq)
        edges.append((ports_e[i], mh))
        edges.append((ports_w[(i + 1) % p], mh))
    # Sum out internal vertices using exact transfer over 1 tile x p? For p=1 (13 verts) brute force 2^13=8192 is instant!
    if p == 1:
        R = [[0, 0], [0, 0]]
        for mask in range(1 << n):
            ok = True
            for u, v in edges:
                if ((mask >> u) & 1) and ((mask >> v) & 1):
                    ok = False
                    break
            if not ok:
                continue
            wt = 1
            for i in range(n):
                wt *= weights[i][1] if ((mask >> i) & 1) else weights[i][0]
            s = (mask >> p_s[0]) & 1
            t = (mask >> p_n[0]) & 1
            R[s][t] += wt
        return R
    # For p >= 2: compute 4x4 tile-slice transfer matrix between (p_W, u_W) and (p_E, u_E) conditioned on (s_i, t_i),
    # then multiply cyclic product over p tiles (including horizontal bridges M between p_E(i) and p_W(i+1))!
    M = [[15, 9], [9, 9]]
    # Build 1-tile skeleton (12 verts: 0..7 cycle, 8=pN, 9=pE, 10=pS, 11=pW)
    tw = [wc if k % 2 == 0 else (1, 1) for k in range(8)] + [wp, wp, wp, wp]
    te = [(k, (k + 1) % 8) for k in range(8)] + [(1, 8), (3, 9), (5, 10), (7, 11)]
    # Notice u_W=7 and u_E=3 do NOT connect across horizontal bridges; only p_W=11 and p_E=9 connect via M!
    # So T_st[w_spin][e_spin] = weight of 1 tile with p_S=s, p_N=t, p_W=w_spin, p_E=e_spin.
    T_st = [[[[0, 0], [0, 0]] for _ in range(2)] for _ in range(2)]
    for mask in range(1 << 12):
        ok = True
        for u, v in te:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if not ok:
            continue
        wt = 1
        for i in range(12):
            wt *= tw[i][1] if ((mask >> i) & 1) else tw[i][0]
        s = (mask >> 10) & 1
        t = (mask >> 8) & 1
        ws = (mask >> 11) & 1
        es = (mask >> 9) & 1
        T_st[s][t][ws][es] += wt
    dim = 1 << p
    R = [[0] * dim for _ in range(dim)]
    for s_bits in range(dim):
        for t_bits in range(dim):
            prod = [[1, 0], [0, 1]]
            for i in range(p):
                si = (s_bits >> i) & 1
                ti = (t_bits >> i) & 1
                prod = matmul(prod, T_st[si][ti])
                prod = matmul(prod, M)
            R[s_bits][t_bits] = prod[0][0] + prod[1][1]
    return R


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "check_ast_zero_float":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"Float literal at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"Division '/' at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"'float' name at line {node.lineno}")


def main():
    check_ast_zero_float(__file__)

    # 1. Primitive gadgets Q, U, K_{3,3}^-, E_cap
    for name, n, edges, deg_exp, max_cyc, port_d in [
        ("Q", Q_N, Q_EDGES, [2, 3, 3, 3, 3], 4, [(0, 2)]),
        ("U", U_N, U_EDGES, [2, 2, 3, 3, 3, 3, 3, 3], 5, [(0, 3), (1, 3)]),
        ("K33-", K33M_N, K33M_EDGES, [2, 2, 3, 3, 3, 3], 4, [(0, 3), (1, 3)]),
        ("E_cap", ECAP_N, ECAP_EDGES, [2, 3, 3, 3, 3, 3, 3], 5, [(0, 2)]),
    ]:
        adj = make_adj(n, edges)
        assert sorted(len(adj[v]) for v in range(n)) == deg_exp
        assert is_2_edge_connected(n, edges)
        for v in range(n):
            cl = shortest_cycle_len_containing(adj, v, max_cyc)
            assert cl is not None and cl <= max_cyc, f"{name} v={v} cyc={cl}"
        for p, md in port_d:
            assert max(bfs_dists(adj, p)) == md
    assert bfs_dists(make_adj(U_N, U_EDGES), 0)[1] == 3
    assert bfs_dists(make_adj(K33M_N, K33M_EDGES), 0)[1] == 3

    # Full 8! = 40,320 permutation check on U confirming no automorphism swaps 0 <-> 1
    u_edge_set = {frozenset(e) for e in U_EDGES}
    auto_cnt = 0
    for perm in itertools.permutations(range(U_N)):
        mapped = {frozenset((perm[a], perm[b])) for a, b in U_EDGES}
        if mapped == u_edge_set:
            auto_cnt += 1
            assert perm[0] != 1, f"Automorphism swaps 0->1: {perm}"
    print(f"OK primitives Q, U, K33-, E_cap; |Aut(U)|={auto_cnt}, zero autos swap p_in<->p_out")

    # Brute-force independent-set counts & transfer matrices
    zq = brute_ind_sets_by_ports(Q_N, Q_EDGES, (0,))
    assert (zq[(0,)], zq[(1,)]) == (6, 3) and zq[(0,)] + zq[(1,)] == 9

    tu = brute_ind_sets_by_ports(U_N, U_EDGES, (0, 1))
    TU = [[tu[(0, 0)], tu[(0, 1)]], [tu[(1, 0)], tu[(1, 1)]]]
    assert TU == [[16, 8], [8, 3]], f"TU={TU}"

    tk = brute_ind_sets_by_ports(K33M_N, K33M_EDGES, (0, 1))
    TK = [[tk[(0, 0)], tk[(0, 1)]], [tk[(1, 0)], tk[(1, 1)]]]
    assert TK == [[7, 4], [4, 1]], f"TK={TK}"

    ze = brute_ind_sets_by_ports(ECAP_N, ECAP_EDGES, (0,))
    assert (ze[(0,)], ze[(1,)]) == (16, 7) and ze[(0,)] + ze[(1,)] == 23

    # Bridge E_br: 6 vertices (0=m, 1..5=Q)
    ebr_edges = [(0, 1 + a) for a in (0,)] + [(1 + a, 1 + b) for a, b in Q_EDGES]
    ebr_tot = brute_ind_sets_by_ports(6, ebr_edges, ())
    assert ebr_tot[()] == 15
    # Bridge with two ports 6=p1, 7=p2
    ebr_p = brute_ind_sets_by_ports(8, ebr_edges + [(6, 0), (7, 0)], (6, 7))
    M = [[ebr_p[(0, 0)], ebr_p[(0, 1)]], [ebr_p[(1, 0)], ebr_p[(1, 1)]]]
    assert M == [[15, 9], [9, 9]], f"M={M}"
    d_M = check_spd_ldlt(M)
    print(f"OK brute-force transfer matrices: T(U)={TU}, T(K33-)={TK}, M={M}, LDL^T D(M)={d_M}")

    # 2. All 4 port tags (k=2), all 16 corner tags (k=4), and cap A (L=5)
    seen_k2 = set()
    for sig in itertools.product((0, 1), repeat=2):
        gb = GraphBuilder()
        r = build_tag(gb, sig)
        assert gb.n == 21
        assert max(bfs_dists(make_adj(gb.n, gb.edges), r)) == 10  # 4*2+2=10 (11 from host)
        z0, z1 = rooted_tree_of_blocks_ind_vec(gb.n, gb.edges, r)
        assert (z0, z1) == (6048, 2832) and z0 + z1 == 8880
        dec = decode_tag_bits(gb.n, gb.edges, r)
        assert dec == sig
        seen_k2.add(dec)
    assert len(seen_k2) == 4

    seen_k4 = set()
    for sig in itertools.product((0, 1), repeat=4):
        gb = GraphBuilder()
        r = build_tag(gb, sig)
        assert gb.n == 37
        assert max(bfs_dists(make_adj(gb.n, gb.edges), r)) == 18  # 4*4+2=18 (19 from host)
        z0, z1 = rooted_tree_of_blocks_ind_vec(gb.n, gb.edges, r)
        assert (z0, z1) == (5998080, 2808576) and z0 + z1 == 8806656
        dec = decode_tag_bits(gb.n, gb.edges, r)
        assert dec == sig
        seen_k4.add(dec)
    assert len(seen_k4) == 16

    gb_a = GraphBuilder()
    ra = build_cap(gb_a)
    assert gb_a.n == 37
    assert max(bfs_dists(make_adj(gb_a.n, gb_a.edges), ra)) == 22  # 23 from host
    za0, za1 = rooted_tree_of_blocks_ind_vec(gb_a.n, gb_a.edges, ra)
    assert (za0, za1) == (9594855, 4624533) and za0 + za1 == 14219388
    print("OK all 4 k=2 tags, 16 k=4 tags (neutrality + non-iso decode), and cap A (raw block-tree DP)")

    # 3. Verify D4 symmetry of bulk tile 16-entry tensor & R1, R2 reflection positivity + monotonicity
    wc = (8806656, 5998080)
    wp = (8880, 6048)
    tw = [wc if k % 2 == 0 else (1, 1) for k in range(8)] + [wp, wp, wp, wp]
    te = [(k, (k + 1) % 8) for k in range(8)] + [(1, 8), (3, 9), (5, 10), (7, 11)]
    ZB = {}
    for mask in range(1 << 12):
        ok = True
        for u, v in te:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if not ok:
            continue
        wt = 1
        for i in range(12):
            wt *= tw[i][1] if ((mask >> i) & 1) else tw[i][0]
        key = ((mask >> 8) & 1, (mask >> 9) & 1, (mask >> 10) & 1, (mask >> 11) & 1)
        ZB[key] = ZB.get(key, 0) + wt
    for n_, e_, s_, w_ in itertools.product((0, 1), repeat=4):
        assert ZB[(n_, e_, s_, w_)] == ZB[(e_, s_, w_, n_)]  # 90-deg rotation
        assert ZB[(n_, e_, s_, w_)] == ZB[(n_, w_, s_, e_)]  # horizontal reflection

    R1 = build_row_transfer_matrix(1)
    d_R1 = check_spd_ldlt(R1)
    # Z(1, 1) via brute-force 13-vertex? Wait T_{1,1} skeleton has 14 verts (8+4+2)!
    # Check 14-vertex brute force directly (2^14 = 16,384 — instant!).
    n11, e11, w11, _ = build_skeleton_torus(1, 1)
    assert n11 == 14
    z11_bf = weighted_ind_sum_bf(n11, e11, w11)
    RM1 = matmul(R1, M)
    z11_tr = RM1[0][0] + RM1[1][1]
    assert z11_bf == z11_tr
    expected_z11 = 779378967443569649436295561219409073150955094016
    assert z11_bf == expected_z11, f"Z(1,1) mismatch: {z11_bf}"

    R2 = build_row_transfer_matrix(2)
    d_R2 = check_spd_ldlt(R2)
    M2 = kron(M, M)
    RM2 = matmul(R2, M2)
    RM1_sq = matmul(RM1, RM1)
    RM2_sq = matmul(RM2, RM2)
    z12 = sum(RM1_sq[i][i] for i in range(2))
    z21 = sum(RM2[i][i] for i in range(4))
    z22 = sum(RM2_sq[i][i] for i in range(4))
    assert z12 == z21, f"Symmetry broken: Z(1,2)={z12} vs Z(2,1)={z21}"
    assert z11_bf * z11_bf > z12, "Monotonicity Z(1,1)^2 > Z(1,2) failed"
    assert z12 * z12 > z22, "Monotonicity Z(1,2)^2 > Z(2,2) failed"
    print(f"OK D4 symmetry, exact 14-vert brute-force Z(1,1)={z11_bf}, SPD R1/R2, Z(1,2)=Z(2,1), monotonicity")

    # 4. Master strict integer inequality
    lhs = za0 ** 512
    rhs = (15 ** 256) * (z11_bf ** 68)
    assert lhs > rhs
    print(
        f"OK master inequality: lhs_bits={lhs.bit_length()}, rhs_bits={rhs.bit_length()}, "
        f"margin_bits={lhs.bit_length() - rhs.bit_length()}"
    )

    # 5. Model graph M_{2x2} (1,296 verts): simplicity, 3-regularity, core-pendant dichotomy,
    #    exact distance bounds cited in PROOF.md Theorem 4!
    gb22, tiles22, mids22 = build_model_rect(2, 2)
    assert gb22.n == 4 * 244 + 4 * 6 + 8 * 37 == 1296
    adj22 = make_adj(gb22.n, gb22.edges)
    assert all(len(adj22[v]) == 3 for v in range(gb22.n))
    core_set = set(mids22)
    for (i, j), (cyc, ports) in tiles22.items():
        core_set.update(cyc)
        core_set.update(ports.values())
    for v in range(gb22.n):
        cl = shortest_cycle_len_containing(adj22, v, 7)
        if v in core_set:
            assert cl is None, f"Core vertex {v} on cycle of length {cl} <= 7!"
        else:
            assert cl is not None and cl <= 5, f"Pend vertex {v} on cycle {cl} > 5!"
    # Check Step 1/2/3 distance bounds explicitly on M_{2x2}!
    # Step 1: every vertex has distance <= 28 to all 8 vertices of its tile's C_8
    for v in range(gb22.n):
        ds = bfs_dists(adj22, v)
        min_full_c8 = min(max(ds[u] for u in cyc) for cyc, _ in tiles22.values())
        assert min_full_c8 <= 28, f"Step 1 dist {min_full_c8} > 28 at v={v}"
    # Step 3(L4): from u_E(0,0) (cyc[3]), max dist to ENTIRE M_{2x2} (all 4 tiles + bridges + caps!) <= 38
    ue00 = tiles22[(0, 0)][0][3]
    max_l4 = max(bfs_dists(adj22, ue00))
    assert max_l4 <= 38, f"L4 max dist {max_l4} > 38"
    print(f"OK M_2x2 (1296 verts): simple, 3-regular, exact core/pend dichotomy, Step1<=28, L4 max_dist={max_l4}<=38")

    # Also check M_{2x2} midpoint girth == 24 in the FULL graph M_{2x2}
    for m in mids22:
        cl_m = shortest_cycle_len_containing(adj22, m, 23)
        assert cl_m is None, f"Midpoint {m} on cycle of length {cl_m} < 24!"
    cl_24 = shortest_cycle_len_containing(adj22, mids22[0], 24)
    assert cl_24 == 24
    print("OK M_2x2 full-graph midpoint girth == 24")

    # Verify M_2x2 vertex count formula & Z(1,1) consistency with R_1, R_2
    assert 2 * 2 * 256 + (2 + 2) * 68 == 1296

    # Check PROOF.md bit counts L269 (11,876 and 11,819)
    assert lhs.bit_length() == 11876, f"lhs bits={lhs.bit_length()}"
    assert rhs.bit_length() == 11819, f"rhs bits={rhs.bit_length()}"
    print("OK exact PROOF.md bit lengths (11876 vs 11819)")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
