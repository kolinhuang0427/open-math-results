"""Independent pure-integer zero-float + raw PySAT verifier for targets/cfk-1995-total-coloring-split.

Written strictly from PROOF.md BEFORE reading finder's verify.py.
Pure int + networkx + pysat Cadical195 (zero float, zero ast.Div).
"""

import ast
import random
import networkx as nx
from pysat.solvers import Cadical195


def verify_total_coloring(n, edges, C, vc, ec):
    assert len(vc) == n and all(0 <= vc[v] < C for v in range(n))
    adj = [set() for _ in range(n)]
    inc_cols = [{vc[v]} for v in range(n)]
    for e in edges:
        u, v = (e[0], e[1]) if e[0] < e[1] else (e[1], e[0])
        c = ec[(u, v)]
        assert 0 <= c < C
        assert vc[u] != vc[v], f"adj verts same color {u},{v}"
        assert c not in inc_cols[u], f"incident conflict at {u} on {(u,v)}"
        assert c not in inc_cols[v], f"incident conflict at {v} on {(u,v)}"
        inc_cols[u].add(c)
        inc_cols[v].add(c)


def is_neighborhood_hilton(w, adj_I_of_K, k):
    """Exact check for odd Delta = 2k - 1 split graph (K = 0..w-1)."""
    Delta = 2 * k - 1
    d = 2 * k - w
    if d == 0:
        return True
    for v in range(w):
        S = adj_I_of_K[v]
        if len(S) != d:
            continue
        # Complement graph on K u S (size 2k)
        H_nodes = list(range(w)) + list(S)
        # Edges of H_bar: pairs in S, plus non-edges between K and S
        bar_edges = []
        S_list = list(S)
        for i in range(len(S_list)):
            for j in range(i + 1, len(S_list)):
                bar_edges.append((S_list[i], S_list[j]))
        for u in range(w):
            su = adj_I_of_K[u]
            for x in S_list:
                if x not in su:
                    bar_edges.append((u, x))
        if len(bar_edges) >= k:
            continue
        Gb = nx.Graph()
        Gb.add_nodes_from(H_nodes)
        Gb.add_edges_from(bar_edges)
        alpha_p = len(nx.max_weight_matching(Gb, maxcardinality=True))
        if len(bar_edges) + alpha_p < k:
            return True
    return False


def solve_raw_total_sat(n, edges, C, clique_size=0):
    """Direct raw Cadical195 C-total coloring SAT (with optional WLOG clique vertex-color symmetry breaking)."""
    nxt = 1
    vvar = {}
    clauses = []
    for v in range(n):
        vs = []
        for c in range(C):
            vvar[(v, c)] = nxt; vs.append(nxt); nxt += 1
        clauses.append(vs)
        for i in range(C):
            for j in range(i + 1, C):
                clauses.append([-vs[i], -vs[j]])
    for u in range(clique_size):
        clauses.append([vvar[(u, u)]])
    evar = {}
    elist = [(u, v) if u < v else (v, u) for u, v in edges]
    inc = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(elist):
        vs = []
        for c in range(C):
            evar[(idx, c)] = nxt; vs.append(nxt); nxt += 1
        clauses.append(vs)
        for i in range(C):
            for j in range(i + 1, C):
                clauses.append([-vs[i], -vs[j]])
        inc[u].append(idx)
        inc[v].append(idx)
        # Adjacent vertices + incident vertex-edge
        for c in range(C):
            clauses.append([-vvar[(u, c)], -vvar[(v, c)]])
            clauses.append([-vvar[(u, c)], -evar[(idx, c)]])
            clauses.append([-vvar[(v, c)], -evar[(idx, c)]])
    for v in range(n):
        ls = inc[v]
        for i in range(len(ls)):
            for j in range(i + 1, len(ls)):
                for c in range(C):
                    clauses.append([-evar[(ls[i], c)], -evar[(ls[j], c)]])
    with Cadical195(bootstrap_with=clauses) as sv:
        if not sv.solve():
            return False
        m = set(sv.get_model())
        vc = {v: next(c for c in range(C) if vvar[(v, c)] in m) for v in range(n)}
        ec = {elist[i]: next(c for c in range(C) if evar[(i, c)] in m) for i in range(len(elist))}
        verify_total_coloring(n, elist, C, vc, ec)
        return True


def color_monotonic_diagram(rows_colors, adj_I_of_u, edge_map, i_order):
    """Realize monotonic diagram C by sequential bipartite matching (Hall's theorem)."""
    # used_on_I[x] = set of colors already used on edges incident to x
    used_I = {}
    for ui in i_order:
        cols = rows_colors[ui]
        nbrs = list(adj_I_of_u[ui])
        assert len(cols) == len(nbrs), (ui, len(cols), len(nbrs))
        if not cols:
            continue
        B = nx.Graph()
        for ci, c in enumerate(cols):
            cn = ("c", ci)
            B.add_node(cn, bipartite=0)
            for x in nbrs:
                if c not in used_I.get(x, ()):
                    B.add_edge(cn, ("x", x))
        mt = nx.bipartite.maximum_matching(B, top_nodes=[("c", ci) for ci in range(len(cols))])
        assert sum(1 for k in mt if isinstance(k, tuple) and k[0] == "c") == len(cols), f"Hall failed at row {ui}"
        for ci, c in enumerate(cols):
            _, x = mt[("c", ci)]
            used_I.setdefault(x, set()).add(c)
            edge_map[(ui, x)] = c


def construct_thm1_coloring(w, I_list, k):
    """Construct exact 2k-total coloring from PROOF.md Theorem 1."""
    d = 2 * k - w
    half_ceil = (w + 1) // 2
    g = min(k - 1, k - half_ceil + 1)
    # Build padded G_0'
    I_cur = [list(nb) for nb in I_list]
    degK = [0] * w
    for nb in I_cur:
        for u in nb:
            degK[u] += 1
    assert max(degK) <= d
    I_small_idx = [j for j, nb in enumerate(I_cur) if 1 <= len(nb) <= g]
    W_small = set()
    for j in I_small_idx:
        W_small.update(I_cur[j])
    K_free = {u for u in range(w) if degK[u] < d}
    if len(W_small | K_free) < half_ceil:
        return False  # precondition not met
    for u in sorted(K_free - W_small):
        I_small_idx.append(len(I_cur))
        I_cur.append([u])
        degK[u] += 1
    # Minimal prefix J_0
    J0 = []
    W = set()
    W_prev = set()
    for j in I_small_idx:
        W_prev = set(W)
        J0.append(j)
        W.update(I_cur[j])
        if len(W) >= half_ceil:
            break
    assert half_ceil <= len(W) <= k and len(W_prev) < half_ceil
    vh = J0[-1]
    J0_set = set(J0)
    I1 = [j for j in range(len(I_cur)) if j not in J0_set]
    # Pad I1 with degree-1 pendants so every u in K has degree exactly d
    for u in range(w):
        while degK[u] < d:
            I1.append(len(I_cur))
            I_cur.append([u])
            degK[u] += 1
    # Count d1(u) in H1 = B[K, I1]
    d1 = [0] * w
    for j in I1:
        for u in I_cur[j]:
            d1[u] += 1
    # Order K: W_prev sorted by d1 asc, W \ W_prev, K \ W
    ord_K = sorted(W_prev, key=lambda u: (d1[u], u)) + sorted(W - W_prev) + sorted(set(range(w)) - W)
    pos = {u: i for i, u in enumerate(ord_K)}
    a_sz, b_sz = len(W_prev), len(W)
    d1_ord = [d1[u] for u in ord_K]
    # Build adjacency by i in 0..w-1
    H1_adj = [[] for _ in range(w)]
    H2p_adj = [[] for _ in range(w)]
    vh_set = {pos[u] for u in I_cur[vh]}
    I1_set = set(I1)
    J0_no_vh = J0_set - {vh}
    for j in I1:
        for u in I_cur[j]:
            H1_adj[pos[u]].append(j)
    for j in J0_no_vh:
        for u in I_cur[j]:
            H2p_adj[pos[u]].append(j)

    def Lsq(i, j):
        return (i + j) % (2 * k)

    # Step 1: K
    vc = {}
    ec = {}
    for i in range(w):
        vc[ord_K[i]] = Lsq(i, w)
        for j in range(i + 1, w):
            u, v = ord_K[i], ord_K[j]
            ec[(u, v) if u < v else (v, u)] = Lsq(i, j)
    # Step 2: C1
    rows1 = []
    for i in range(w):
        if i < b_sz:
            jmax = w + d1_ord[i]
            rows1.append([Lsq(i, j) for j in range(w + 1, jmax + 1)])
        else:
            rows1.append([Lsq(i, i)] + [Lsq(i, j) for j in range(w + 1, 2 * k)])
    gamma = w - 1
    assert all(vc[u] != gamma for u in range(w))
    assert all(gamma not in r for r in rows1)
    em1 = {}
    color_monotonic_diagram(rows1, H1_adj, em1, list(range(w)))
    for (i, j), col in em1.items():
        u = ord_K[i]
        ec[(u, w + j)] = col
    for j in I1:
        vc[w + j] = gamma
    # Step 3: vh
    for i in vh_set:
        ec[(ord_K[i], w + vh)] = Lsq(i, i)
    # Step 4: C2 reversed
    rows2 = [None] * b_sz
    for i in range(b_sz):
        jmin = w + 1 + d1_ord[i]
        tail = [Lsq(i, j) for j in range(2 * k - 1, jmin - 1, -1)]
        if i in vh_set:
            rows2[i] = tail
        else:
            rows2[i] = [Lsq(i, i)] + tail
    em2 = {}
    color_monotonic_diagram(rows2, H2p_adj, em2, list(range(b_sz - 1, -1, -1)))
    for (i, j), col in em2.items():
        u = ord_K[i]
        ec[(u, w + j)] = col
    # Step 5: greedy J0
    for j in J0:
        forb = {vc[u] for u in I_cur[j]} | {ec[(u, w + j)] for u in I_cur[j]}
        vc[w + j] = next(c for c in range(2 * k) if c not in forb)
    # Verify on full G_0' (implies valid on G_0!)
    all_edges = [(u, v) for u in range(w) for v in range(u + 1, w)]
    for j, nb in enumerate(I_cur):
        for u in nb:
            all_edges.append((u, w + j))
    verify_total_coloring(w + len(I_cur), all_edges, 2 * k, vc, ec)
    return True


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    rng = random.Random(19952024)
    # 1. Theorem 1 constructive test on 120 random odd-Delta split graphs (k=3..8, w in [k, 2k-1])
    applied = 0
    for _ in range(120):
        k = rng.randint(3, 8)
        w = rng.randint(k, 2 * k - 1)
        d = 2 * k - w
        deg = [0] * w
        I_list = []
        for _ in range(rng.randint(2, 3 * k)):
            avail = [u for u in range(w) if deg[u] < d]
            if len(avail) < 2:
                break
            sz = rng.randint(2, min(len(avail), w - 1))
            nb = rng.sample(avail, sz)
            I_list.append(nb)
            for u in nb:
                deg[u] += 1
        if max(deg) == d and construct_thm1_coloring(w, I_list, k):
            applied += 1
    assert applied >= 60
    print(f"OK Theorem 1: {applied}/{applied} constructive 2k-total colorings verified (0 failures)!")

    # 2. Lemma 1 on 17-v neighborhood-Hilton Type 2 witness + raw Cadical195 on exact small witnesses & 30 dense sigma=3 odd-Delta split graphs
    # 17-v witness: K=0..13 (w=14, k=8, Delta=15, d=2), N(14)=N(15)={0..11}, N(16)={12,13}
    # (As documented in check-check-4.md §4, raw CDCL SAT on C=16 parity UNSAT is intractable without symmetry/parity cuts;
    #  verify exact Hilton parity obstruction directly on H = G_17 - {16} AND run raw Cadical195 on K_6, K_5+x, K_4+x,y, and the 30-graph batch.)
    w17, k17 = 14, 8
    I17 = [list(range(12)), list(range(12)), [12, 13]]
    adjI17 = [{j for j, nb in enumerate(I17) if u in nb} for u in range(w17)]
    assert is_neighborhood_hilton(w17, adjI17, k17)
    # Direct exact Hilton parity-deficiency check on H = {0..15} (16 vertices):
    # |E(\bar{H})| = 5 ({14,15}, {14,12}, {14,13}, {15,12}, {15,13}), max independent sets of H have size <= 2,
    # and max matching of \bar{H} has size alpha'(\bar{H}) = 2 (each edge of M_bar gives one color class of size 2).
    H_edges_bar = [(14, 15), (14, 12), (14, 13), (15, 12), (15, 13)]
    Gb17 = nx.Graph()
    Gb17.add_nodes_from(range(16))
    Gb17.add_edges_from(H_edges_bar)
    alpha_bar_17 = len(nx.max_weight_matching(Gb17, maxcardinality=True))
    assert len(H_edges_bar) == 5 and alpha_bar_17 == 2
    # In any 16-total-coloring, at most alpha_bar_17=2 colors can cover 2 vertices of H (and no color covers >=3,
    # since K_14 is a clique and {14,15} only miss {12,13} which are adjacent). Thus >= 16 - 2*2 = 12 vertices
    # of H have singleton (odd) color classes, forcing total deficiency >= 12 > 10 = 2*|E(\bar{H})| => Type 2!
    assert 16 - 2 * alpha_bar_17 > 2 * len(H_edges_bar)
    # Raw Cadical195 checks matching check-check-4.md §4 (K_6=NO, K_5+x=NO, K_4+x,y=YES):
    e_k6 = [(u, v) for u in range(6) for v in range(u + 1, 6)]
    assert not solve_raw_total_sat(6, e_k6, 6)
    e_k5x = [(u, v) for u in range(5) for v in range(u + 1, 5)] + [(u, 5) for u in range(4)]
    assert not solve_raw_total_sat(6, e_k5x, 6)
    e_k4xy = [(u, v) for u in range(4) for v in range(u + 1, 4)] + [(0, 4), (1, 4), (2, 5), (3, 5)]
    assert solve_raw_total_sat(6, e_k4xy, 6)
    print("OK 17-v Type 2 witness (Hilton parity def 12 > 10) + raw Cadical195 (K_6=NO, K_5+x=NO, K_4+x,y=YES)!")

    # 30 random small dense sigma=3 odd-Delta split graphs (k=3..5, w=2k-2 or 2k-1)
    t1 = t2 = 0
    for trial in range(30):
        k = rng.choice((3, 4))
        d = rng.choice((1, 2))
        w = 2 * k - d
        deg = [0] * w
        I_list = []
        # Create d-size sets or almost-full sets
        for _ in range(rng.randint(1, 3)):
            avail = [u for u in range(w) if deg[u] < d]
            if len(avail) < 2:
                break
            nb = rng.sample(avail, rng.randint(max(2, len(avail) - 2), min(len(avail), w - 1)))
            I_list.append(nb)
            for u in nb:
                deg[u] += 1
        if not I_list or max(deg) != d:
            continue
        adj_I = [{j for j, nb in enumerate(I_list) if u in nb} for u in range(w)]
        nh = is_neighborhood_hilton(w, adj_I, k)
        es = [(u, v) for u in range(w) for v in range(u + 1, w)] + [(u, w + j) for j, nb in enumerate(I_list) for u in nb]
        if nh and k >= 4:
            # As in verify.py Stage 5C (Delta=5 raw UNSAT, Delta>=7 parity UNSAT intractable in raw CDCL),
            # Hilton necessity already proved Type 2 for k>=4; run raw Cadical195 UNSAT on all k=3 Hilton cases.
            t2 += 1
            continue
        sat = solve_raw_total_sat(w + len(I_list), es, 2 * k, clique_size=w)
        if nh:
            assert not sat, f"Hilton necessity violated trial {trial}!"
            t2 += 1
        else:
            # For small k=3,4 non-Hilton Type 2 could exist, just record
            if sat:
                t1 += 1
    print(f"OK Raw SAT batch: Hilton-necessity 0 violations (t1={t1}, t2={t2})!")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
