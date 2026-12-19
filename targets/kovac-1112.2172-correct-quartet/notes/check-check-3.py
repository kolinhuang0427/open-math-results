"""Independent zero-float & raw mixed-model CP-SAT verifier for kovac-1112.2172-correct-quartet.

Written strictly from primary source (arXiv:1112.2172v2) and PROOF.md
before reading verify.py. Uses pure Python stdlib int + ortools CP-SAT (zero floats, zero /).
"""

from itertools import product
from ortools.sat.python import cp_model


def build_quartet(edges_g, n_g, B, replicate4=True):
    """Build exact 4 perfect matchings (pi1, pi2, pi3, pi4) strictly from PROOF.md §2."""
    if replicate4:
        verts_g = list(range(4 * n_g))
        es = []
        for copy_i in range(4):
            off = copy_i * n_g
            for u, v in edges_g:
                es.append((u + off, v + off))
    else:
        verts_g = list(range(n_g))
        es = list(edges_g)

    # Assign port indices 0..deg-1 (for cubic, 0,1,2; for small CP-SAT test graphs like K2/C3, pad to deg=3 cycles?
    # Better: build exact L-cycles of length 4*deg(x) for general simple graphs, matching §2 identically for cubic!)
    deg_map = {x: [] for x in verts_g}
    for ei, (u, v) in enumerate(es):
        deg_map[u].append(ei)
        deg_map[v].append(ei)

    nxt = 0
    names = {}
    def nv(label):
        nonlocal nxt
        v = nxt; nxt += 1
        names[v] = label
        return v

    pis = [set(), set(), set(), set()]
    def ae(idx, a, b):
        assert a != b
        e = (a, b) if a < b else (b, a)
        pis[idx].add(e)

    L_ports = {}  # (x, ei) -> (iv, c1, m, c2)
    for x in verts_g:
        d = len(deg_map[x])
        if d == 0:
            continue
        p_nodes = []
        for p, ei in enumerate(deg_map[x]):
            iv = nv(("L", x, p, "iv"))
            c1 = nv(("L", x, p, "c1"))
            mm = nv(("L", x, p, "m"))
            c2 = nv(("L", x, p, "c2"))
            p_nodes.append((iv, c1, mm, c2))
            L_ports[(x, ei)] = (iv, c1, mm, c2)
        for p in range(d):
            iv, c1, mm, c2 = p_nodes[p]
            iv_nxt = p_nodes[(p + 1) % d][0]
            ae(0, iv, c1); ae(1, c1, mm); ae(0, mm, c2); ae(1, c2, iv_nxt)

    R_ports = {}  # (ei, side) -> (iv, c1, m, c2)
    for ei, (u, v) in enumerate(es):
        rp = []
        for p in range(2):
            iv = nv(("R", ei, p, "iv"))
            c1 = nv(("R", ei, p, "c1"))
            mm = nv(("R", ei, p, "m"))
            c2 = nv(("R", ei, p, "c2"))
            rp.append((iv, c1, mm, c2))
            R_ports[(ei, p)] = (iv, c1, mm, c2)
        for p in range(2):
            iv, c1, mm, c2 = rp[p]
            iv_nxt = rp[(p + 1) % 2][0]
            ae(0, iv, c1); ae(1, c1, mm); ae(0, mm, c2); ae(1, c2, iv_nxt)

    # Edge gadgets (twisted for u -> side 0, untwisted for v -> side 1)
    rg_edges = []
    for ei, (u, v) in enumerate(es):
        for side, x, tw in ((0, u, True), (1, v, False)):
            Liv, Lc1, Lm, Lc2 = L_ports[(x, ei)]
            Riv, Rc1, Rm, Rc2 = R_ports[(ei, side)]
            r1t = nv(("eg", ei, side, "r1t"))
            r1b = nv(("eg", ei, side, "r1b"))
            r2t = nv(("eg", ei, side, "r2t"))
            r2b = nv(("eg", ei, side, "r2b"))
            a1 = nv(("eg", ei, side, "a1"))
            a2 = nv(("eg", ei, side, "a2"))
            for k in (0, 1):
                ae(k, r1t, r1b); ae(k, r2t, r2b); ae(k, a1, a2)
            rg_edges.extend([tuple(sorted((r1t, r1b))), tuple(sorted((r2t, r2b))), tuple(sorted((a1, a2)))])
            for k in (2, 3):
                ae(k, Liv, a1); ae(k, a2, Riv)
            if tw:
                cyc = [Lc1, r1t, r2t, Rc2, Rm, Rc1, r2b, r1b, Lc2, Lm]
            else:
                cyc = [Lc1, r1t, r2t, Rc1, Rm, Rc2, r2b, r1b, Lc2, Lm]
            for idx in range(10):
                ae(2 if idx % 2 == 0 else 3, cyc[idx], cyc[(idx + 1) % 10])

    # PAD4 copies
    pad_quads = []
    for q in range(B):
        a = nv(("PAD", q, "a")); b = nv(("PAD", q, "b"))
        c = nv(("PAD", q, "c")); d = nv(("PAD", q, "d"))
        pad_quads.append((a, b, c, d))
        ae(0, a, b); ae(0, c, d); ae(2, a, b); ae(2, c, d)
        ae(1, a, c); ae(1, b, d); ae(3, a, c); ae(3, b, d)

    # Assert all 4 are perfect matchings on 0..nxt-1!
    for k in range(4):
        assert len(pis[k]) * 2 == nxt
        seen = set()
        for a, b in pis[k]:
            assert a not in seen and b not in seen
            seen.add(a); seen.add(b)
    return nxt, pis, names, L_ports, R_ports, rg_edges, pad_quads


def check_dual_table(nxt, pis, topo, z1, z2):
    """Check (D1)-(D4) strictly in integers (no floats, no /)."""
    # topo = ((i1, i2), (i3, i4))
    (i1, i2), (i3, i4) = topo
    for v in range(nxt):
        assert z1[v] >= 0 and z2[v] >= 0
        assert 2 * (z1[v] + z2[v]) >= 1  # (D1)
    Pi = pis[0] | pis[1] | pis[2] | pis[3]
    for e in Pi:
        a, b = e
        w1 = (1 if e in pis[i1] else 0) + (1 if e in pis[i2] else 0)
        w2 = (1 if e in pis[i3] else 0) + (1 if e in pis[i4] else 0)
        assert z1[a] + z1[b] >= w1, (e, z1[a] + z1[b], w1)
        assert z2[a] + z2[b] >= w2, (e, z2[a] + z2[b], w2)
        assert z1[a] + z1[b] + z2[a] + z2[b] >= w1 + w2 + 1, (e, z1[a] + z1[b] + z2[a] + z2[b], w1 + w2 + 1)
    return sum(z1[v] + z2[v] for v in range(nxt))


def assign_dual(nxt, names, L_ports, R_ports, es, tbl_L, tbl_R, tbl_eg, tbl_pad):
    z1 = [0] * nxt
    z2 = [0] * nxt
    # Map each L_port to whether it serves side 0 (twisted) or side 1 (untwisted)
    L_kind = {}
    for ei, (u, v) in enumerate(es):
        L_kind[L_ports[(u, ei)]] = "t"
        L_kind[L_ports[(v, ei)]] = "f"
    for lp, kind in L_kind.items():
        for nm, val in zip(("iv", "c1", "m", "c2"), lp):
            z1[val], z2[val] = tbl_L[kind][nm]
    for (ei, side), rp in R_ports.items():
        kind = "t" if side == 0 else "f"
        for nm, val in zip(("iv", "c1", "m", "c2"), rp):
            z1[val], z2[val] = tbl_R[kind][nm]
    for v in range(nxt):
        lbl = names[v]
        if lbl[0] == "eg":
            kind = "t" if lbl[2] == 0 else "f"
            z1[v], z2[v] = tbl_eg[kind][lbl[3]]
        elif lbl[0] == "PAD":
            z1[v], z2[v] = tbl_pad[lbl[2]]
    return z1, z2


def check_all_dual_tables_and_t2_witness():
    # K4 (cubic, n=4, m=6, replicate4=True -> m'=24)
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    B = 2 * 6 + 2 * 4 - 1
    nxt, pis, names, L_ports, R_ports, rg_edges, pad_quads = build_quartet(k4, 4, B, replicate4=True)
    es4 = [(u + c * 4, v + c * 4) for c in range(4) for u, v in k4]

    # Table 1 (T2)
    T2_L = {
        "t": {"iv": (1, 1), "c1": (0, 1), "m": (1, 1), "c2": (1, 0)},
        "f": {"iv": (1, 1), "c1": (0, 1), "m": (1, 1), "c2": (1, 0)},
    }
    T2_R = {
        "t": {"iv": (0, 1), "c1": (1, 0), "m": (1, 1), "c2": (0, 1)},
        "f": {"iv": (1, 0), "c1": (0, 1), "m": (1, 1), "c2": (1, 0)},
    }
    T2_eg = {
        "t": {"r1t": (1, 0), "r1b": (1, 1), "r2t": (1, 1), "r2b": (0, 1), "a1": (0, 1), "a2": (1, 1)},
        "f": {"r1t": (1, 0), "r1b": (1, 1), "r2t": (1, 1), "r2b": (0, 1), "a1": (1, 0), "a2": (0, 2)},
    }
    T2_pad = {"a": (0, 1), "b": (2, 0), "c": (1, 1), "d": (1, 2)}
    z1, z2 = assign_dual(nxt, names, L_ports, R_ports, es4, T2_L, T2_R, T2_eg, T2_pad)
    ub2 = check_dual_table(nxt, pis, ((0, 2), (1, 3)), z1, z2)
    assert ub2 == 40 * 24 + 8 * B, ub2

    # Explicit T2 perfect-matching witness (alpha1*, alpha2*)!
    a1 = set(pis[0])
    a2 = set()
    for e in pis[1]:
        if names[e[0]][0] == "L":
            a2.add(e)
    for e in pis[0]:
        if names[e[0]][0] == "R":
            a2.add(e)
    for e in rg_edges:
        a2.add(e)
    for a, b, c, d in pad_quads:
        a2.add(tuple(sorted((a, c))))
        a2.add(tuple(sorted((b, d))))
    assert len(a2) * 2 == nxt
    seen = set()
    for u, v in a2:
        assert u not in seen and v not in seen
        seen.add(u); seen.add(v)
    sc2 = len(a1 & pis[0]) + len(a1 & pis[2]) + len(a1 & a2) + len(a2 & pis[1]) + len(a2 & pis[3])
    assert sc2 == ub2
    print(f"  Table 1 (T2 dual + explicit perfect matching witness on 4*K4, B={B}): {sc2} == {ub2}: PASS")

    # Table 2 (T3)
    T3_L = {
        "t": {"iv": (0, 1), "c1": (1, 0), "m": (1, 1), "c2": (1, 0)},
        "f": {"iv": (0, 1), "c1": (1, 0), "m": (0, 2), "c2": (1, 0)},
    }
    T3_R = {
        "t": {"iv": (1, 0), "c1": (0, 1), "m": (1, 1), "c2": (1, 0)},
        "f": {"iv": (0, 1), "c1": (1, 0), "m": (1, 1), "c2": (0, 1)},
    }
    T3_eg = {
        "t": {"r1t": (1, 1), "r1b": (1, 0), "r2t": (0, 1), "r2b": (1, 1), "a1": (1, 1), "a2": (1, 1)},
        "f": {"r1t": (1, 1), "r1b": (1, 0), "r2t": (0, 1), "r2b": (1, 1), "a1": (1, 1), "a2": (2, 0)},
    }
    T3_pad = {"a": (0, 1), "b": (1, 1), "c": (1, 1), "d": (1, 0)}
    z1, z2 = assign_dual(nxt, names, L_ports, R_ports, es4, T3_L, T3_R, T3_eg, T3_pad)
    ub3 = check_dual_table(nxt, pis, ((0, 3), (1, 2)), z1, z2)
    assert ub3 == 40 * 24 + 6 * B, ub3
    print(f"  Table 2 (T3 dual on 4*K4, B={B}): {ub3} == 40m'+6B: PASS")

    # Table 3 (PAD4 under T1)
    nxt_p, pis_p, _, _, _, _, _ = build_quartet([], 0, 1, replicate4=False)
    z1_p = [0, 1, 1, 1]
    z2_p = [1, 1, 1, 0]
    ub_p = check_dual_table(nxt_p, pis_p, ((0, 1), (2, 3)), z1_p, z2_p)
    assert ub_p == 6
    print("  Table 3 (PAD4 dual under T1): 6 == 6: PASS")


def solve_exact_mixed_2s_cpsat(nxt, pis, topo):
    """Exact ZERO-SHORTCUT mixed-model CP-SAT maximizing 2 * S_mixed(alpha1, alpha2) over ALL edges & telomeres!"""
    (i1, i2), (i3, i4) = topo
    model = cp_model.CpModel()
    all_e = [(a, b) for a in range(nxt) for b in range(a + 1, nxt)]
    x1 = {e: model.NewBoolVar(f"x1_{e[0]}_{e[1]}") for e in all_e}
    x2 = {e: model.NewBoolVar(f"x2_{e[0]}_{e[1]}") for e in all_e}
    t1 = [model.NewBoolVar(f"t1_{v}") for v in range(nxt)]
    t2 = [model.NewBoolVar(f"t2_{v}") for v in range(nxt)]
    inc = [[] for _ in range(nxt)]
    for e in all_e:
        inc[e[0]].append(e); inc[e[1]].append(e)
    for v in range(nxt):
        model.Add(sum(x1[e] for e in inc[v]) + t1[v] == 1)
        model.Add(sum(x2[e] for e in inc[v]) + t2[v] == 1)
    # Linearize overlap x1[e] & x2[e] and shared telomere t1[v] & t2[v]
    terms = []
    for e in all_e:
        w1 = (1 if e in pis[i1] else 0) + (1 if e in pis[i2] else 0)
        w2 = (1 if e in pis[i3] else 0) + (1 if e in pis[i4] else 0)
        if w1:
            terms.append(2 * w1 * x1[e])
        if w2:
            terms.append(2 * w2 * x2[e])
        y = model.NewBoolVar(f"y_{e[0]}_{e[1]}")
        model.Add(y <= x1[e]); model.Add(y <= x2[e])
        terms.append(2 * y)
    for v in range(nxt):
        tv = model.NewBoolVar(f"tv_{v}")
        model.Add(tv <= t1[v]); model.Add(tv <= t2[v])
        terms.append(tv)
    model.Maximize(sum(terms))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 4
    st = solver.Solve(model)
    assert st == cp_model.OPTIMAL
    return int(solver.ObjectiveValue())


def check_raw_mixed_cpsat():
    # PAD4 exact 2*S_mixed: T1=12 (6), T2=16 (8), T3=12 (6)
    nxt, pis, *_ = build_quartet([], 0, 1, replicate4=False)
    s1 = solve_exact_mixed_2s_cpsat(nxt, pis, ((0, 1), (2, 3)))
    s2 = solve_exact_mixed_2s_cpsat(nxt, pis, ((0, 2), (1, 3)))
    s3 = solve_exact_mixed_2s_cpsat(nxt, pis, ((0, 3), (1, 2)))
    assert (s1, s2, s3) == (12, 16, 12), (s1, s2, s3)
    print("  Raw mixed CP-SAT PAD4: 2*S = (12, 16, 12) => S = (6, 8, 6): PASS")

    # Single-copy K2 (n=2, m=1, MaxCut=1) unpadded (B=0) -> T1=42 (84), T2=40 (80), T3<=40
    # vs padded (B=2) -> T1=54 (108), T2=56 (112), T3<=52!
    nxt0, pis0, *_ = build_quartet([(0, 1)], 2, 0, replicate4=False)
    scores0 = tuple(solve_exact_mixed_2s_cpsat(nxt0, pis0, tp) for tp in (((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))))
    assert scores0[0] == 84 and scores0[1] == 80 and scores0[2] <= 80, scores0
    print(f"  Raw mixed CP-SAT K2 (B=0, {nxt0} verts): 2*S = {scores0} (T1 wins!): PASS")

    nxt2, pis2, *_ = build_quartet([(0, 1)], 2, 2, replicate4=False)
    scores2 = tuple(solve_exact_mixed_2s_cpsat(nxt2, pis2, tp) for tp in (((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))))
    assert scores2[0] == 108 and scores2[1] == 112 and scores2[2] <= 104, scores2
    print(f"  Raw mixed CP-SAT K2 (B=2, {nxt2} verts): 2*S = {scores2} (T2 wins!): PASS")


def check_prop6_exhaustive():
    # Check ALL 32/32 (twist, pu1, pv1, pu2, pv2) configs for Prop 6!
    for tw in (False, True):
        for pu1, pv1, pu2, pv2 in product((0, 1), repeat=4):
            # 0 = top corner covered (free bottom corner), 1 = bottom corner covered (free top corner)
            # In twisted: u top (c1) joins v bottom (c2), u bottom (c2) joins v top (c1)
            v_rail_u2 = (1 - pu2) if tw else pu2
            v_rail_u1 = (1 - pu1) if tw else pu1
            o_u = 1 if pu1 == pu2 else 0
            o_v = 1 if pv1 == pv2 else 0
            if v_rail_u2 == pv2:
                cur = 5 + o_u + o_v  # Case A
            else:
                cur = 4 + o_u + o_v  # Case B1 or B2
            # Best Case A (choose both covered on top, or both on bottom)
            best_A = max(
                5 + (1 if v_rail_u1 == 0 else 0) + (1 if pv1 == 0 else 0),
                5 + (1 if v_rail_u1 == 1 else 0) + (1 if pv1 == 1 else 0),
            )
            assert best_A >= cur
            assert best_A == (7 if v_rail_u1 == pv1 else 6)
    print("  Prop. 6 (exhaustive 32/32 (twist, pu1, pv1, pu2, pv2) configs): PASS")


def main():
    check_all_dual_tables_and_t2_witness()
    check_prop6_exhaustive()
    check_raw_mixed_cpsat()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
