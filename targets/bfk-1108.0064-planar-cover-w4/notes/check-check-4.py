"""Independent pure-integer zero-float + combinatorial-embedding planarity + raw W_4-cover SAT verifier
for targets/bfk-1108.0064-planar-cover-w4.

Written strictly from PROOF.md and arXiv:1108.0064v1 BEFORE reading finder's
verify.py. Pure int + networkx + pysat Cadical195 (zero float, zero ast.Div).
"""

import ast
from collections import deque
import itertools
import networkx as nx
from pysat.solvers import Cadical195


def verify_raw_w4_cover(G, f):
    w4_adj = {0: {1, 2, 3, 4}, 1: {0, 2, 4}, 2: {0, 1, 3}, 3: {0, 2, 4}, 4: {0, 1, 3}}
    assert set(f.keys()) == set(G.nodes())
    for v, fv in f.items():
        assert fv in w4_adj
        nbr_vals = [f[u] for u in G.neighbors(v)]
        assert len(nbr_vals) == len(w4_adj[fv])
        assert set(nbr_vals) == w4_adj[fv], f"Local bijection failed at {v} (f={fv}): {nbr_vals}"


def check_outer_cyclic_order(G, boundary_ports, expected_clockwise=True):
    """Add an outer cycle along boundary_ports and verify planarity (strictly pins outer cyclic order!)."""
    H = G.copy()
    z = ("__OUTER_Z__",)
    assert z not in H
    ring = []
    for i, p in enumerate(boundary_ports):
        r = ("__RING__", i)
        H.add_edge(r, p)
        H.add_edge(z, r)
        ring.append(r)
    for i in range(len(ring)):
        H.add_edge(ring[i], ring[(i + 1) % len(ring)])
    is_p, emb = nx.check_planarity(H)
    assert is_p, f"Not planar with outer cycle along ports {boundary_ports}"
    return list(emb.neighbors_cw_order(z))


def solve_raw_w4_sat(G, forced_eq_pairs=None, port_parities=None, extra_white_ports=None):
    """Pure raw locally bijective homomorphism f: V(G) -> {0,1,2,3,4} via Cadical195.
    If extra_white_ports is provided, those black port vertices allow deg=3 (+1 dummy white neighbor).
    """
    nodes = list(G.nodes())
    nxt = 1
    cvar = {}
    clauses = []
    for v in nodes:
        vs = []
        for c in range(5):
            cvar[(v, c)] = nxt
            vs.append(nxt)
            nxt += 1
        clauses.append(vs)
        for i in range(5):
            for j in range(i + 1, 5):
                clauses.append([-vs[i], -vs[j]])
    w4_adj = {0: {1, 2, 3, 4}, 1: {0, 2, 4}, 2: {0, 1, 3}, 3: {0, 2, 4}, 4: {0, 1, 3}}
    # Degree constraint: deg=4 -> 0; deg=3 -> in {1,2,3,4} (unless port!)
    if port_parities is None:
        for v in nodes:
            d = G.degree(v)
            assert d in (3, 4), f"bad deg {d} at {v}"
            if d == 4:
                clauses.append([cvar[(v, 0)]])
            else:
                clauses.append([-cvar[(v, 0)]])
        # Edge homomorphism + local bijection
        for u, v in G.edges():
            for cu in range(5):
                allowed = w4_adj[cu]
                for cv in range(5):
                    if cv not in allowed:
                        clauses.append([-cvar[(u, cu)], -cvar[(v, cv)]])
        for v in nodes:
            nbrs = list(G.neighbors(v))
            for c in range(5):
                for nc in w4_adj[c]:
                    clauses.append([-cvar[(v, c)]] + [cvar[(u, nc)] for u in nbrs])
    else:
        raise NotImplementedError
    with Cadical195(bootstrap_with=clauses) as sv:
        ok = sv.solve()
        if not ok:
            return False, None
        m = set(sv.get_model())
        f = {v: next(c for c in range(5) if cvar[(v, c)] in m) for v in nodes}
        verify_raw_w4_cover(G, f)
        return True, f


def add_A9(G, tag, nid):
    """Add A_9 atom; return (ports_cw=[v0,v2,v3,v5], white_cycle_verts, b_in, all_verts)."""
    vs = [nid() for _ in range(8)]
    b_in = nid()
    for i in range(8):
        G.add_edge(vs[i], vs[(i + 1) % 8])
    for j in (1, 4, 6, 7):
        G.add_edge(b_in, vs[j])
    ports = [vs[0], vs[2], vs[3], vs[5]]
    return ports, vs, b_in


def add_C4(G, nid):
    vs = [nid() for _ in range(4)]
    for i in range(4):
        G.add_edge(vs[i], vs[(i + 1) % 4])
    return vs


def build_crossover_X(nid):
    """Build 40-vertex simple planar crossover X from PROOF.md Lemma 4."""
    G = nx.Graph()
    (tN, tR, tM, tL), t_cyc, t_bin = add_A9(G, "T", nid)
    (bL, bM, bR, bS), b_cyc, b_bin = add_A9(G, "B", nid)
    u = add_C4(G, nid)
    w = add_C4(G, nid)
    up = add_C4(G, nid)
    q = add_C4(G, nid)
    L, M, R, b1, b2, bN = [nid() for _ in range(6)]
    for v in (tL, bL, u[0], q[0]):
        G.add_edge(L, v)
    for v in (bM, u[1], w[1], up[0]):
        G.add_edge(M, v)
    for v in (tR, bR, up[1]):
        G.add_edge(R, v)
    for v in (tM, u[2], u[3], w[0]):
        G.add_edge(b1, v)
    for v in (w[2], w[3], up[2], up[3]):
        G.add_edge(b2, v)
    for v in (tN, q[2], q[3]):
        G.add_edge(bN, v)
    assert G.number_of_nodes() == 40
    assert G.number_of_edges() == 62
    meta = {
        "NW": bN, "NE": R, "SE": bS, "SW": q[1],
        "t_cyc": t_cyc, "b_cyc": b_cyc,
        "t_ports": (tN, tR, tM, tL), "b_ports": (bL, bM, bR, bS),
        "u": u, "w": w, "up": up, "q": q,
        "b_ext": [L, M, R, b1, b2, bN],
        "b_in": [t_bin, b_bin],
        "white_cycles": [("A9", t_cyc, (tN, tR, tM, tL)), ("A9", b_cyc, (bL, bM, bR, bS)),
                         ("C4", u, u), ("C4", w, w), ("C4", up, up), ("C4", q, q)],
    }
    return G, meta


def build_splitter_tree(G, k, nid):
    """Build planar balanced splitter tree V(x, k) for even k>=2 (PROOF.md Lemma 3)."""
    assert k >= 2 and k % 2 == 0
    w_cycles = []
    b_ext = []
    # Maintain contour list of (vertex, sign, atom_id) in CCW order along bottom boundary
    p0, c0, bin0 = add_A9(G, "root", nid)
    w_cycles.append(("A9", c0, tuple(p0)))
    # (v0, v2, v3, v5) = (+, +, -, -)
    contour = [(p0[0], 1, 0), (p0[1], 1, 0), (p0[2], -1, 0), (p0[3], -1, 0)]
    atom_cnt = 1
    cur = 2
    while cur < k:
        # Find consecutive (+, +) belonging to same atom
        idx = next(i for i in range(len(contour) - 1) if contour[i][1] == 1 and contour[i + 1][1] == 1 and contour[i][2] == contour[i + 1][2])
        u0, _, _ = contour[idx]
        u1, _, _ = contour[idx + 1]
        pL, cL, _ = add_A9(G, f"L{atom_cnt}", nid)
        w_cycles.append(("A9", cL, tuple(pL)))
        aidL = atom_cnt; atom_cnt += 1
        pR, cR, _ = add_A9(G, f"R{atom_cnt}", nid)
        w_cycles.append(("A9", cR, tuple(pR)))
        aidR = atom_cnt; atom_cnt += 1
        bs = nid()
        b_ext.append(bs)
        for v in (u0, u1, pL[2], pR[2]):
            G.add_edge(bs, v)
        new_slice = [
            (pL[3], -1, aidL), (pL[0], 1, aidL), (pL[1], 1, aidL),
            (pR[3], -1, aidR), (pR[0], 1, aidR), (pR[1], 1, aidR),
        ]
        contour = contour[:idx] + new_slice + contour[idx + 2 :]
        cur += 2
    assert len(contour) == 2 * k
    assert len(w_cycles) == k - 1
    assert len(b_ext) == k // 2 - 1
    return [(v, sg) for v, sg, _ in contour], w_cycles, b_ext


def two_matching_lift(G, white_cycles, b_ext, par):
    """Lemma 2: Lift ANY valid Layer-1 parity assignment into an exact W_4-cover f: V(G)->{0..4}."""
    f = {}
    for b in b_ext:
        f[b] = 0
    for ctype, cyc, ext_p in white_cycles:
        if ctype == "A9":
            # find b_in: the unique black vertex adjacent to cyc[1]
            b_in = next(u for u in G.neighbors(cyc[1]) if G.degree(u) == 4)
            f[b_in] = 0
    # Build M1 and M2 on W_odd (parity 1 -> {1, 3}) and W_even (parity 0 -> {2, 4})
    for target_par, vals in ((1, (1, 3)), (0, (2, 4))):
        w_set = []
        adj = {}
        def add_m(u, v):
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, []).append(u)
        for ctype, cyc, ext_p in white_cycles:
            ps = [w for w in ext_p if par[w] == target_par]
            assert len(ps) == 2, f"Bad cycle parity count {ps}"
            w_set.extend(ps)
            add_m(ps[0], ps[1])
        for b in b_ext:
            ps = [w for w in G.neighbors(b) if par[w] == target_par]
            assert len(ps) == 2, f"Bad black parity count at {b}: {ps}"
            add_m(ps[0], ps[1])
        # 2-color multigraph (union of 2 perfect matchings -> bipartite!)
        col = {}
        for s in w_set:
            if s in col:
                continue
            col[s] = 0
            dq = deque([s])
            while dq:
                u = dq.popleft()
                for v in adj[u]:
                    if v not in col:
                        col[v] = 1 - col[u]
                        dq.append(v)
                    else:
                        assert col[v] == 1 - col[u]
        for w in w_set:
            f[w] = vals[col[w]]
    # Fill remaining internal vertices of each A_9 by Lemma 1(4)!
    for ctype, cyc, ext_p in white_cycles:
        if ctype == "A9":
            v0, v2, v3, v5 = ext_p
            d = 1 if ((f[v3] - f[v0]) % 4 == 3) else -1
            assert (f[v0] + 3 * d - f[v3]) % 4 == 0
            # Re-check 1-based labels in {1,2,3,4}: 4 == 0 mod 4
            assert ((f[v0] - 1 + 2 * d) % 4) + 1 == f[v2]
            assert ((f[v0] - 1 + d) % 4) + 1 == f[v5]
            f[cyc[4]] = f[v0]
            f[cyc[6]] = f[v2]
            f[cyc[1]] = f[v5]
            f[cyc[7]] = f[v3]
    verify_raw_w4_cover(G, f)
    return f


def build_phi_graph(n, clauses, alpha=None):
    """Build full simple connected planar graph G(Phi) from PROOF.md §3."""
    # Step 1: connectivity bridges
    c_adj = {i: set() for i in range(1, n + 1)}
    for cl in clauses:
        vs = sorted({abs(l) for l in cl})
        for i in vs:
            for j in vs:
                if i != j:
                    c_adj[i].add(j)
    seen = set()
    reps = []
    for i in range(1, n + 1):
        if i in seen:
            continue
        reps.append(i)
        dq = deque([i]); seen.add(i)
        while dq:
            u = dq.popleft()
            for v in c_adj[u]:
                if v not in seen:
                    seen.add(v); dq.append(v)
    C0 = list(clauses)
    for idx in range(len(reps) - 1):
        r1, r2 = reps[idx], reps[idx + 1]
        C0.append((r1, -r1, r2, -r2))
    # Step 2: 4x balanced even replication
    Cp = []
    for cl in C0:
        neg = tuple(-l for l in cl)
        Cp.extend([cl, cl, neg, neg])
    occ_pos = {i: 0 for i in range(1, n + 1)}
    occ_neg = {i: 0 for i in range(1, n + 1)}
    for cl in Cp:
        for l in cl:
            if l > 0:
                occ_pos[l] += 1
            else:
                occ_neg[-l] += 1
    for i in range(1, n + 1):
        assert occ_pos[i] == occ_neg[i] and occ_pos[i] >= 2 and occ_pos[i] % 2 == 0
    # Build graph
    cnt = [0]
    def nid():
        v = cnt[0]; cnt[0] += 1; return v
    G = nx.Graph()
    white_cycles = []
    b_ext = []
    top_ports = []
    top_lits = []
    par = {}
    for i in range(1, n + 1):
        pts, wcs, be = build_splitter_tree(G, occ_pos[i], nid)
        white_cycles.extend(wcs)
        b_ext.extend(be)
        for v, sg in pts:
            top_ports.append(v)
            top_lits.append(i if sg == 1 else -i)
            if alpha is not None:
                val = alpha[i - 1]
                # Set all A9s in tree to alpha[i-1]
                for ct, cyc, _ in wcs:
                    for idx_c, vc in enumerate(cyc):
                        par[vc] = val if (idx_c % 2 == 0) else (1 - val)
    M = len(top_ports)
    assert M == 4 * len(Cp)
    # Match top_lits to bottom slots via stable pairing
    src_by_lit = {}
    for idx_t, lit in enumerate(top_lits):
        src_by_lit.setdefault(lit, []).append(idx_t)
    bottom_lits = [l for cl in Cp for l in cl]
    # arr[pos] = (target_slot, current_wire_vertex)
    target_for_top = [0] * M
    ptr = {lit: 0 for lit in src_by_lit}
    for slot, lit in enumerate(bottom_lits):
        ti = src_by_lit[lit][ptr[lit]]
        ptr[lit] += 1
        target_for_top[ti] = slot
    arr = [[target_for_top[i], top_ports[i]] for i in range(M)]
    # Bubble sort adjacent swaps with 40-vertex crossover X
    changed = True
    while changed:
        changed = False
        for i in range(M - 1):
            if arr[i][0] > arr[i + 1][0]:
                Xg, xm = build_crossover_X(nid)
                G.add_edges_from(Xg.edges())
                white_cycles.extend(xm["white_cycles"])
                b_ext.extend(xm["b_ext"])
                w_nw, w_ne = arr[i][1], arr[i + 1][1]
                G.add_edge(w_nw, xm["NW"])
                G.add_edge(w_ne, xm["NE"])
                if alpha is not None:
                    a, b = par[w_nw], par[w_ne]
                    t_v, s_v, x_v, y_v, w0_v, q0_v = 1 - a, 1 - a, b, b, 1 - a, 1 - b
                    for idx_c, vc in enumerate(xm["t_cyc"]):
                        par[vc] = t_v if (idx_c % 2 == 0) else (1 - t_v)
                    for idx_c, vc in enumerate(xm["b_cyc"]):
                        par[vc] = s_v if (idx_c % 2 == 0) else (1 - s_v)
                    for idx_c, vc in enumerate(xm["u"]):
                        par[vc] = x_v if (idx_c % 2 == 0) else (1 - x_v)
                    for idx_c, vc in enumerate(xm["up"]):
                        par[vc] = y_v if (idx_c % 2 == 0) else (1 - y_v)
                    for idx_c, vc in enumerate(xm["w"]):
                        par[vc] = w0_v if (idx_c % 2 == 0) else (1 - w0_v)
                    for idx_c, vc in enumerate(xm["q"]):
                        par[vc] = q0_v if (idx_c % 2 == 0) else (1 - q0_v)
                    assert par[xm["SE"]] == a and par[xm["SW"]] == b
                arr[i], arr[i + 1] = [arr[i + 1][0], xm["SW"]], [arr[i][0], xm["SE"]]
                changed = True
    # Connect bottom clause black vertices
    for j in range(len(Cp)):
        bc = nid()
        b_ext.append(bc)
        for off in range(4):
            assert arr[4 * j + off][0] == 4 * j + off
            G.add_edge(arr[4 * j + off][1], bc)
    assert nx.is_connected(G)
    assert nx.check_planarity(G)[0]
    assert {G.degree(v) for v in G.nodes()} == {3, 4}
    f_wit = two_matching_lift(G, white_cycles, b_ext, par) if alpha is not None else None
    return G, f_wit


def solve_2in4(n, clauses):
    for mk in range(1 << n):
        ok = True
        for cl in clauses:
            s = sum((((mk >> (abs(l) - 1)) & 1) if l > 0 else (1 - ((mk >> (abs(l) - 1)) & 1))) for l in cl)
            if s != 2:
                ok = False
                break
        if ok:
            return [(mk >> i) & 1 for i in range(n)]
    return None


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. Lemma 1: A_9 outer planarity + all 8 cycle labellings automatically cover b_in
    cnt = [0]
    def nid():
        v = cnt[0]; cnt[0] += 1; return v
    GA = nx.Graph()
    pA, cA, binA = add_A9(GA, "A", nid)
    check_outer_cyclic_order(GA, pA)
    for f0 in (1, 2, 3, 4):
        for delta in (1, -1):
            labs = [((f0 - 1 + delta * j) % 4) + 1 for j in range(8)]
            assert {labs[j] for j in (1, 4, 6, 7)} == {1, 2, 3, 4}
    print("OK Lemma 1: A_9 outer planarity & all 8 cycle labellings verified")

    # 2. Lemma 3: V(x, k) outer contour planarity for k = 2, 4, 6, 8
    for k in (2, 4, 6, 8):
        GV = nx.Graph()
        pts, wcs, be = build_splitter_tree(GV, k, nid)
        check_outer_cyclic_order(GV, [v for v, _ in pts])
    print("OK Lemma 3: Splitter trees V(x, k) outer contour planarity (k=2,4,6,8) verified")

    # 3. Lemma 4: 40-v 62-e crossover X outer cyclic order (NW, NE, SE, SW) + RAW W_4-cover SAT 4/16!
    GX, xm = build_crossover_X(nid)
    check_outer_cyclic_order(GX, [xm["NW"], xm["NE"], xm["SE"], xm["SW"]])
    # Attach 4 dummy white neighbors? Even cleaner: attach a dummy white-cycle port pair + verify ALL 16 (a,b,a',b')
    # via direct raw W_4-cover on X + two top A_9 feeders + two bottom black collectors?
    # Easier & exact: build a closed test via raw Layer-0 W_4-cover SAT enforcing NW,NE see wNW,wNE (with f in {1,2,3,4})
    # and SE,SW see bSE,bSW (with f = 0), testing all 16 parities!
    valid_4 = set()
    for a, b, ap, bp in itertools.product((0, 1), repeat=4):
        HX = GX.copy()
        wNW, wNE, bSE, bSW = nid(), nid(), nid(), nid()
        HX.add_edge(wNW, xm["NW"])
        HX.add_edge(wNE, xm["NE"])
        HX.add_edge(xm["SE"], bSE)
        HX.add_edge(xm["SW"], bSW)
        # Encode exact local bijection at ALL 40 vertices of X using raw W_4 labels {0..4}!
        w4_adj = {0: {1, 2, 3, 4}, 1: {0, 2, 4}, 2: {0, 1, 3}, 3: {0, 2, 4}, 4: {0, 1, 3}}
        nxt = 1
        cv = {}
        cls = []
        for v in HX.nodes():
            vs = []
            for c in range(5):
                cv[(v, c)] = nxt; vs.append(nxt); nxt += 1
            cls.append(vs)
            for i in range(5):
                for j in range(i + 1, 5):
                    cls.append([-vs[i], -vs[j]])
        for v in GX.nodes():
            if v in xm["b_ext"] or v in xm["b_in"]:
                cls.append([cv[(v, 0)]])
            else:
                cls.append([-cv[(v, 0)]])
        for v in (bSE, bSW):
            cls.append([cv[(v, 0)]])
        for v, pv in ((wNW, a), (wNE, b)):
            cls.append([-cv[(v, 0)]])
            allowed = (1, 3) if pv == 1 else (2, 4)
            cls.append([cv[(v, c)] for c in allowed])
        for v, pv in ((xm["SE"], ap), (xm["SW"], bp)):
            allowed = (1, 3) if pv == 1 else (2, 4)
            cls.append([cv[(v, c)] for c in allowed])
        for u, v in HX.edges():
            for cu in range(5):
                for c_v in range(5):
                    if c_v not in w4_adj[cu]:
                        cls.append([-cv[(u, cu)], -cv[(v, c_v)]])
        for v in GX.nodes():
            nbrs = list(HX.neighbors(v))
            for c in range(5):
                for nc in w4_adj[c]:
                    cls.append([-cv[(v, c)]] + [cv[(u, nc)] for u in nbrs])
        with Cadical195(bootstrap_with=cls) as sv:
            if sv.solve():
                valid_4.add((a, b, ap, bp))
    assert valid_4 == {(a, b, a, b) for a in (0, 1) for b in (0, 1)}, f"Bad crossover truth table: {valid_4}"
    print("OK Lemma 4: 40v/62e crossover X planar (NW,NE,SE,SW) & raw W_4-cover SAT exact 4/16")

    # 4. End-to-end Section 3 G(Phi) on SAT & UNSAT 2-in-4-SAT (check planarity, connectedness, deg {3,4}, raw witness & raw SAT!)
    # Use 1-clause UNSAT (x1,x1,x1,x2) and 1-clause SAT (x1,x1,x2,x2) (M = 16*4 = 64 -> super clean & fast!)
    e2e = [
        ("SAT_1cl", 2, [(1, 1, 2, 2)]),
        ("UNSAT_1cl", 2, [(1, 1, 1, 2)]),
        ("SAT_2cl", 2, [(1, 1, 2, 2), (1, -1, 2, -2)]),
    ]
    for nm, n, cls in e2e:
        alpha = solve_2in4(n, cls)
        G, f_wit = build_phi_graph(n, cls, alpha=alpha)
        if alpha is not None:
            assert f_wit is not None
        got, f_sat = solve_raw_w4_sat(G)
        assert got == (alpha is not None), f"Mismatch {nm}: got={got}, alpha={alpha}"
        print(f"OK E2E {nm:10s}: |V|={G.number_of_nodes()} |E|={G.number_of_edges()} planar+conn+deg{{3,4}} raw_W4_SAT={'YES' if got else 'NO'}")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
