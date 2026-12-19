#!/usr/bin/env python3
"""
Exact zero-float Z3 verifier for Exact-(2, N+, N+)-Partition DP-completeness
(ECCC TR02-068 / arXiv:cs/0212016 / ECCC TR06-036 Table 2, closing row (N+, N+) to 1 | 2).

Uses int and z3 exclusively (zero floats, zero true divisions).
"""

import ast
import z3


def has_k_td(adj, k):
    """Exact check: does graph (dict v -> set of neighbors) admit a k-total-domatic coloring?"""
    verts = sorted(adj.keys())
    if not verts:
        return True
    s = z3.Solver()
    col = {v: [z3.Bool(f"c_{v}_{i}") for i in range(k)] for v in verts}
    for v in verts:
        s.add(z3.PbEq([(col[v][i], 1) for i in range(k)], 1))
        nbrs = adj[v]
        if len(nbrs) < k:
            return False
        for i in range(k):
            s.add(z3.Or([col[u][i] for u in nbrs]))
    res = s.check()
    assert res in (z3.sat, z3.unsat)
    return res == z3.sat


def exact_td(adj):
    for k in (1, 2, 3, 4):
        if not has_k_td(adj, k):
            return k - 1
    raise AssertionError("Expected td <= 3")


def add_edge(adj, u, v):
    assert u != v
    adj.setdefault(u, set()).add(v)
    adj.setdefault(v, set()).add(u)


def build_R(verts_H, edges_H):
    """Build R(H) from a 4-uniform hypergraph H = (verts_H, edges_H)."""
    adj = {}
    for v in verts_H:
        adj[("v", v)] = set()
    for ei, e in enumerate(edges_H):
        assert len(e) == 4 and len(set(e)) == 4
        en = ("e", ei)
        adj[en] = set()
        for v in e:
            add_edge(adj, en, ("v", v))
    r = [("r", 0), ("r", 1), ("r", 2)]
    for i in range(3):
        adj[r[i]] = set()
    for i in range(3):
        for j in range(i + 1, 3):
            add_edge(adj, r[i], r[j])
    for i in range(3):
        for v in verts_H:
            add_edge(adj, r[i], ("v", v))
    d = ("d", 0)
    adj[d] = set()
    for i in range(3):
        add_edge(adj, r[i], d)
    return adj


def build_S(verts_G, edges_G):
    """Build S(G) from a simple graph G = (verts_G, edges_G)."""
    adj = {}
    for v in verts_G:
        adj[("v", v)] = set()
    for ei, (u, v) in enumerate(edges_G):
        assert u != v
        we = ("w", ei)
        te = ("t", ei)
        adj[we] = set()
        adj[te] = set()
        add_edge(adj, te, ("v", u))
        add_edge(adj, te, ("v", v))
        add_edge(adj, te, we)
    r = [("r", 0), ("r", 1), ("r", 2)]
    for i in range(3):
        adj[r[i]] = set()
    for i in range(3):
        for j in range(i + 1, 3):
            add_edge(adj, r[i], r[j])
    for i in range(3):
        for v in verts_G:
            add_edge(adj, r[i], ("v", v))
        for ei in range(len(edges_G)):
            add_edge(adj, r[i], ("w", ei))
    d = ("d", 0)
    adj[d] = set()
    for i in range(3):
        add_edge(adj, r[i], d)
    return adj


def disjoint_union(g1, g2):
    out = {}
    for v, nbrs in g1.items():
        out[(1, v)] = {(1, u) for u in nbrs}
    for v, nbrs in g2.items():
        out[(2, v)] = {(2, u) for u in nbrs}
    return out


def check_hypergraph_props(verts_H, edges_H):
    """Return (is_3_rainbow, is_2_colorable)."""
    def sat_k(k, rainbow):
        s = z3.Solver()
        col = {v: [z3.Bool(f"h_{v}_{i}") for i in range(k)] for v in verts_H}
        for v in verts_H:
            s.add(z3.PbEq([(col[v][i], 1) for i in range(k)], 1))
        for e in edges_H:
            if rainbow:
                for i in range(k):
                    s.add(z3.Or([col[v][i] for v in e]))
            else:
                for i in range(k):
                    s.add(z3.Not(z3.And([col[v][i] for v in e])))
        res = s.check()
        assert res in (z3.sat, z3.unsat)
        return res == z3.sat

    return sat_k(3, True), sat_k(2, False)


def is_3_col(verts_G, edges_G):
    s = z3.Solver()
    col = {v: z3.Int(f"g_{v}") for v in verts_G}
    for v in verts_G:
        s.add(0 <= col[v], col[v] < 3)
    for u, v in edges_G:
        s.add(col[u] != col[v])
    res = s.check()
    assert res in (z3.sat, z3.unsat)
    return res == z3.sat


def main():
    with open(__file__) as fh:
        tree = ast.parse(fh.read())
    bad_consts = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))]
    divs = [n for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)]
    assert not bad_consts and not divs

    # 1. Test R(H) on 4-uniform hypergraphs:
    #    (a) 3-rainbow YES: single 4-edge and 3-partite+1 (5 verts, 5 edges? Wait: complete 4-uniform K_5^{(4)} is NOT 2-col!)
    #    (b) K_5^{(4)}: 5 verts, ALL C(5,4)=5 4-edges -> in any 2-coloring of 5 verts, >=3 share a color... wait 3+2 -> NO monochromatic 4-edge!
    #        For NOT 2-colorable 4-uniform: K_7^{(4)} (7 verts, ALL C(7,4)=35 4-edges -> by pigeonhole, >=4 share a color)!
    #    (c) Intermediate (2-colorable, NOT 3-rainbow): K_5^{(4)}!
    import itertools
    H_rainbow = (list(range(4)), [(0, 1, 2, 3)])
    H_rainbow2 = (list(range(6)), [(0, 1, 2, 3), (0, 1, 2, 4), (0, 2, 3, 5), (1, 3, 4, 5)])
    H_mid = (list(range(5)), list(itertools.combinations(range(5), 4)))
    H_no2 = (list(range(7)), list(itertools.combinations(range(7), 4)))

    # Check exact hypergraph properties
    assert check_hypergraph_props(*H_rainbow) == (True, True)
    assert check_hypergraph_props(*H_no2) == (False, False)
    assert check_hypergraph_props(*H_mid) == (False, True)
    rb2, c2_2 = check_hypergraph_props(*H_rainbow2)
    assert rb2 and c2_2

    R_yes = build_R(*H_rainbow)
    R_yes2 = build_R(*H_rainbow2)
    R_no = build_R(*H_no2)
    assert exact_td(R_yes) == 3
    assert exact_td(R_yes2) == 3
    assert exact_td(R_no) == 1
    print("  R(H): YES(4-vert)->td=3, YES(6-vert)->td=3, NO(K_7^(4), not 2-col)->td=1")

    # 2. Test S(G) on K_2 (3-col), C_5 (3-col), K_3 (3-col), K_4 (NOT 3-col), Moser spindle (NOT 3-col)!
    G_K2 = (list(range(2)), [(0, 1)])
    G_K3 = (list(range(3)), [(0, 1), (1, 2), (0, 2)])
    G_C5 = (list(range(5)), [(i, (i + 1) % 5) for i in range(5)])
    G_K4 = (list(range(4)), list(itertools.combinations(range(4), 2)))
    # Odd wheel W_5 (hub 5 connected to C_5 0-1-2-3-4-0): chi = 4 (NOT 3-col, K_4-free!)
    G_W5 = (list(range(6)), [(i, (i + 1) % 5) for i in range(5)] + [(5, i) for i in range(5)])

    for name, G, exp_3c, exp_td in [
        ("K2", G_K2, True, 3),
        ("K3", G_K3, True, 3),
        ("C5", G_C5, True, 3),
        ("K4", G_K4, False, 2),
        ("W5", G_W5, False, 2),
    ]:
        assert is_3_col(*G) == exp_3c
        SG = build_S(*G)
        td_val = exact_td(SG)
        assert td_val == exp_td, f"S({name}) gave td={td_val}, expected {exp_td}"
        # Also verify explicit always-2-TD coloring from PROOF.md directly!
        c2 = {}
        for v in G[0]:
            c2[("v", v)] = 0
        for ei in range(len(G[1])):
            c2[("w", ei)] = 1
            c2[("t", ei)] = 0
        c2[("r", 0)] = 0
        c2[("r", 1)] = 1
        c2[("r", 2)] = 0
        c2[("d", 0)] = 0
        for u, nbrs in SG.items():
            assert {c2[w] for w in nbrs} == {0, 1}, f"Explicit 2-TD failed at {u}"
    print("  S(G): K2/K3/C5 -> td=3, K4/W5 -> td=2 (explicit 2-TD coloring verified on all 5!)")

    # 3. Verify all 4 truth-table cells of R(H) disjoint-union S(G):
    for (name_H, H, yes_H) in [("H_rainbow2", H_rainbow2, True), ("K_7^(4)", H_no2, False)]:
        for (name_G, G, not3_G) in [("K4", G_K4, True), ("C5", G_C5, False)]:
            F = disjoint_union(build_R(*H), build_S(*G))
            td_F = exact_td(F)
            assert (td_F == 2) == (yes_H and not3_G), f"Mismatch ({name_H}, {name_G}): td={td_F}"
            print(f"  R({name_H}) u S({name_G}) -> td={td_F} (YES={td_F == 2})")

    # 4. Negative control: check that in R(H_mid) (2-col, NOT 3-rainbow), td = 2 (confirming why promise gap is needed!)
    assert exact_td(build_R(*H_mid)) == 2
    print("  Negative control R(K_5^(4)) -> td=2 confirmed.")
    print("ALL CHECKS PASSED (ZERO FLOATS)!")


if __name__ == "__main__":
    main()
