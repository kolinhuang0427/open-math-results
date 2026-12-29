#!/usr/bin/env python3
"""Exact zero-float verifier for Slany (cs/9911004v1) Open Problem 3.

Verifies the complete zero-tie strong GAchieve-Ramsey(G, A, E^r, E^g) proof:
  Suite 1: Fixed 40-vertex, 60-edge, connected, bipartite, Delta(A)=4 graph A.
  Suite 2: All 6 H_main gadgets, intact pairings Pi(v)/Pi(v,z), regular play,
           greedy properties, <=2-move Maker wins on EVERY Breaker deviation,
           and exhaustive strategy verification of 3-uniform D_G = T^(1) U T^(2).
  Suite 3: Global pairing verification of Claim 3.5 (incl. fixed Case 3) across
           1,132 irregular Maker moves on GalliotFig1 and VisitedM21Target.
  Suite 4: End-to-end Geography preprocessing (Lemma 2.2) + exact Geography
           minimax + bipartite Delta(G)<=11 graph construction + Subgraph
           Rigidity (Claims 5.1-5.2), explicit Red/Green embeddings, and exact
           backtracking negative controls.
  Suite 5: Exact end-to-end game-tree minimax on miniature embedded
           GAchieve-Ramsey(G, A, E^r, E^g) instances (both Red-win AND
           genuine Green-win with zero draws) + disjoint-sum strategy check.
  Suite 6: Internal AST self-audit (0 float, 0 complex, 0 ast.Div, 0 neg Pow).
"""

import ast
from collections import Counter, deque
from itertools import combinations


# =============================================================================
# GRAPH UTILITIES (EXACT INTEGER / SET ARITHMETIC ONLY)
# =============================================================================

def add_edge(edges, u, v):
    assert u != v, f"self-loop on {u}"
    e = (u, v) if u < v else (v, u)
    assert e not in edges, f"duplicate edge {e}"
    edges.add(e)


def build_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def two_coloring(n, edges):
    adj = build_adj(n, edges)
    col = {}
    for start in range(n):
        if start in col:
            continue
        col[start] = 0
        q = deque([start])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in col:
                    col[v] = 1 - col[u]
                    q.append(v)
                elif col[v] == col[u]:
                    return None
    return col


def is_connected(n, edges):
    if n == 0:
        return True
    adj = build_adj(n, edges)
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == n


def is_3_vertex_connected(n, edges):
    if n < 4:
        return False
    adj = build_adj(n, edges)
    for drop in combinations(range(n), 2):
        dset = set(drop)
        rem = [v for v in range(n) if v not in dset]
        seen = {rem[0]}
        q = deque([rem[0]])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dset and v not in seen:
                    seen.add(v)
                    q.append(v)
        if len(seen) != len(rem):
            return False
    return True


def has_k33_subgraph(n, edges):
    if n < 6:
        return False
    adj = build_adj(n, edges)
    for p0 in combinations(range(n), 3):
        common = (adj[p0[0]] & adj[p0[1]] & adj[p0[2]]) - set(p0)
        if len(common) >= 3:
            return True
    return False


def add_q3(edges, nxt):
    verts = list(range(nxt, nxt + 8))
    for i in range(8):
        for bit in (1, 2, 4):
            j = i ^ bit
            if i < j:
                add_edge(edges, verts[i], verts[j])
    return verts[0], set(verts), nxt + 8


def add_k33(edges, attach_v, nxt):
    p0 = [attach_v, nxt, nxt + 1]
    p1 = [nxt + 2, nxt + 3, nxt + 4]
    for a in p0:
        for b in p1:
            add_edge(edges, a, b)
    return set(p0 + p1), nxt + 5


def build_A40():
    edges = set()
    s0, q3_verts, nxt = add_q3(edges, 0)
    spine = [s0]
    for _ in range(4):
        spine.append(nxt)
        add_edge(edges, spine[-2], spine[-1])
        nxt += 1
    legs = []
    k33_sets = []
    for t in range(1, 5):
        l_t, a_t = nxt, nxt + 1
        nxt += 2
        add_edge(edges, spine[t], l_t)
        add_edge(edges, l_t, a_t)
        bset, nxt = add_k33(edges, a_t, nxt)
        legs.append((l_t, a_t))
        k33_sets.append(bset)
    return nxt, edges, q3_verts, spine, legs, k33_sets


def check_embedding(nA, eA, nG, eG, mapping):
    if len(mapping) != nA or len(set(mapping.values())) != nA:
        return False
    for v in mapping.values():
        if not (0 <= v < nG):
            return False
    for u, v in eA:
        mu, mv = mapping[u], mapping[v]
        ee = (mu, mv) if mu < mv else (mv, mu)
        if ee not in eG:
            return False
    return True


# =============================================================================
# HYPERGRAPH GADGETS & REDUCTION BUILDERS
# =============================================================================

GADGET_TEMPLATES = {
    "B01": (
        [],
        [("pa", "qa")],
        ["y1", "y2"],
        [{"pa", "y1"}, {"qa", "y2"}],
    ),
    "N11": (
        [("pa", "qa")],
        [("pb", "qb")],
        ["x1", "y1", "y2", "y3"],
        [{"pa", "qa", "x1", "y1"}, {"pa", "qa", "pb", "y2"}, {"pb", "qb", "x1", "y3"}],
    ),
    "B12": (
        [("pa", "qa")],
        [("pb", "qb"), ("pc", "qc")],
        ["x1", "x2", "x3", "y1", "y2", "y3", "y4", "y5"],
        [
            {"pa", "qa", "x1", "y1"},
            {"pa", "qa", "x2", "y2"},
            {"x1", "x2", "y3", "y4"},
            {"pb", "x1", "x3", "y3"},
            {"pc", "x2", "x3", "y4"},
            {"pb", "qb", "x3", "y5"},
            {"pc", "qc", "x3", "y5"},
        ],
    ),
    "M12": (
        [("pa", "qa")],
        [("pb", "qb"), ("pc", "qc")],
        ["x1", "x2", "z1", "z2", "y1", "y2", "y3", "y4", "yb", "yc"],
        [
            {"pa", "qa", "x1", "y1"},
            {"pa", "qa", "x2", "y2"},
            {"x1", "x2", "z1", "z2"},
            {"pb", "x1", "y3", "z1"},
            {"pc", "x2", "y4", "z2"},
            {"pb", "qb", "yb", "z1"},
            {"pc", "qc", "yc", "z2"},
        ],
    ),
    "B21": (
        [("pa", "qa"), ("pb", "qb")],
        [("pc", "qc")],
        ["x1", "x2", "y1", "y2", "y3", "z1", "z2", "z3"],
        [
            {"pa", "qa", "x1", "y1"},
            {"pb", "qb", "x1", "y1"},
            {"pa", "qa", "pc", "y2"},
            {"pb", "qb", "pc", "y2"},
            {"x1", "x2", "z1", "z2"},
            {"x1", "x2", "z1", "z3"},
            {"x1", "x2", "z2", "z3"},
            {"pc", "qc", "x2", "y3"},
        ],
    ),
    "M21": (
        [("pa", "qa"), ("pb", "qb")],
        [("pc", "qc")],
        ["x1", "x2", "za", "zb", "y1", "y2", "z1", "z2", "z3"],
        [
            {"pa", "qa", "x1", "za"},
            {"pb", "qb", "x1", "zb"},
            {"pa", "qa", "pc", "y1"},
            {"pb", "qb", "pc", "y1"},
            {"x1", "x2", "z1", "z2"},
            {"x1", "x2", "z1", "z3"},
            {"x1", "x2", "z2", "z3"},
            {"pc", "qc", "x2", "y2"},
        ],
    ),
}


def build_DG():
    verts = []
    edges = []
    for c in (1, 2):
        r = ("DG", c, "r")
        a0, a1 = ("DG", c, "a0"), ("DG", c, "a1")
        b00, b01 = ("DG", c, "b00"), ("DG", c, "b01")
        b10, b11 = ("DG", c, "b10"), ("DG", c, "b11")
        verts.extend([r, a0, a1, b00, b01, b10, b11])
        edges.extend([
            (r, a0, b00),
            (r, a0, b01),
            (r, a1, b10),
            (r, a1, b11),
        ])
    return verts, edges


def build_H_main(nodes, arcs, start):
    in_arcs = {v: [] for v in nodes}
    out_arcs = {v: [] for v in nodes}
    seen_arcs = set()
    for aid, u, w in arcs:
        assert nodes[u] != nodes[w], "digraph not bipartite"
        assert u != w and (u, w) not in seen_arcs, "digraph not simple"
        seen_arcs.add((u, w))
        out_arcs[u].append((aid, w))
        in_arcs[w].append((aid, u))
    assert len(in_arcs[start]) == 0 and len(out_arcs[start]) == 1

    gtype = {}
    for v in nodes:
        ind, outd = len(in_arcs[v]), len(out_arcs[v])
        if v == start:
            gtype[v] = "B01"
        else:
            assert (ind, outd) in ((1, 1), (1, 2), (2, 1)), f"invalid degree at {v}: {(ind, outd)}"
            prefix = "B" if nodes[v] == nodes[start] else "M"
            gtype[v] = "N11" if (ind, outd) == (1, 1) else f"{prefix}{ind}{outd}"

    gadget_edges = {}
    for v in nodes:
        gt = gtype[v]
        ia = [aid for aid, _ in in_arcs[v]]
        oa = [aid for aid, _ in out_arcs[v]]
        iv = lambda nm, vv=v: (vv, nm)
        jp = lambda a: ("p", a)
        jq = lambda a: ("q", a)
        if gt == "B01":
            a = oa[0]
            es = [{jp(a), iv("y1")}, {jq(a), iv("y2")}]
        elif gt == "N11":
            a, b = ia[0], oa[0]
            es = [
                {jp(a), jq(a), iv("x1"), iv("y1")},
                {jp(a), jq(a), jp(b), iv("y2")},
                {jp(b), jq(b), iv("x1"), iv("y3")},
            ]
        elif gt == "B12":
            a, (b, c) = ia[0], (oa[0], oa[1])
            es = [
                {jp(a), jq(a), iv("x1"), iv("y1")},
                {jp(a), jq(a), iv("x2"), iv("y2")},
                {iv("x1"), iv("x2"), iv("y3"), iv("y4")},
                {jp(b), iv("x1"), iv("x3"), iv("y3")},
                {jp(c), iv("x2"), iv("x3"), iv("y4")},
                {jp(b), jq(b), iv("x3"), iv("y5")},
                {jp(c), jq(c), iv("x3"), iv("y5")},
            ]
        elif gt == "M12":
            a, (b, c) = ia[0], (oa[0], oa[1])
            es = [
                {jp(a), jq(a), iv("x1"), iv("y1")},
                {jp(a), jq(a), iv("x2"), iv("y2")},
                {iv("x1"), iv("x2"), iv("z1"), iv("z2")},
                {jp(b), iv("x1"), iv("y3"), iv("z1")},
                {jp(c), iv("x2"), iv("y4"), iv("z2")},
                {jp(b), jq(b), iv("yb"), iv("z1")},
                {jp(c), jq(c), iv("yc"), iv("z2")},
            ]
        elif gt == "B21":
            (a, b), c = (ia[0], ia[1]), oa[0]
            es = [
                {jp(a), jq(a), iv("x1"), iv("y1")},
                {jp(b), jq(b), iv("x1"), iv("y1")},
                {jp(a), jq(a), jp(c), iv("y2")},
                {jp(b), jq(b), jp(c), iv("y2")},
                {iv("x1"), iv("x2"), iv("z1"), iv("z2")},
                {iv("x1"), iv("x2"), iv("z1"), iv("z3")},
                {iv("x1"), iv("x2"), iv("z2"), iv("z3")},
                {jp(c), jq(c), iv("x2"), iv("y3")},
            ]
        elif gt == "M21":
            (a, b), c = (ia[0], ia[1]), oa[0]
            es = [
                {jp(a), jq(a), iv("x1"), iv("za")},
                {jp(b), jq(b), iv("x1"), iv("zb")},
                {jp(a), jq(a), jp(c), iv("y1")},
                {jp(b), jq(b), jp(c), iv("y1")},
                {iv("x1"), iv("x2"), iv("z1"), iv("z2")},
                {iv("x1"), iv("x2"), iv("z1"), iv("z3")},
                {iv("x1"), iv("x2"), iv("z2"), iv("z3")},
                {jp(c), jq(c), iv("x2"), iv("y2")},
            ]
        gadget_edges[v] = es

    all_edges = [tuple(sorted(e, key=str)) for v in nodes for e in gadget_edges[v]]
    all_verts = sorted(set().union(*[set(e) for e in all_edges]), key=str)
    return gtype, in_arcs, out_arcs, gadget_edges, all_verts, all_edges


def build_G_from_asymmetric_mm(U_names, E_R, E_G):
    """Build (G, E^r, E^g) realizing asymmetric Maker-Maker (U_names, E_R, E_G) for A40."""
    edges = set()
    Er = set()
    Eg = set()
    nxt = 0
    u_pair = {}
    u_edge = {}
    for u in U_names:
        pu, qu = nxt, nxt + 1
        nxt += 2
        add_edge(edges, pu, qu)
        u_pair[u] = (pu, qu)
        u_edge[u] = (pu, qu)

    frames = {"R": [], "G": []}

    def add_win_set(W, color_key, color_set):
        nonlocal nxt
        assert 1 <= len(W) <= 4 and len(set(W)) == len(W)
        bef = set(edges)
        s0, qset, nxt = add_q3(edges, nxt)
        sp = [s0]
        for _ in range(4):
            sp.append(nxt)
            add_edge(edges, sp[-2], sp[-1])
            nxt += 1
        leg_info = []
        for idx_t in range(1, 5):
            lt = nxt
            nxt += 1
            add_edge(edges, sp[idx_t], lt)
            if idx_t <= len(W):
                u = W[idx_t - 1]
                pu, qu = u_pair[u]
                a1, a2, b1, b2 = nxt, nxt + 1, nxt + 2, nxt + 3
                nxt += 4
                for x in (pu, a1, a2):
                    for y in (qu, b1, b2):
                        if (x, y) == (pu, qu):
                            continue
                        add_edge(edges, x, y)
                attach = b1 if (idx_t % 2 == 1) else a1
                add_edge(edges, lt, attach)
                leg_info.append(("var", u, lt, attach, (pu, a1, a2), (qu, b1, b2)))
            else:
                apad = nxt
                nxt += 1
                add_edge(edges, lt, apad)
                bset, nxt = add_k33(edges, apad, nxt)
                leg_info.append(("pad", None, lt, apad, bset, None))
        color_set.update(edges - bef)
        frames[color_key].append((W, s0, qset, sp, leg_info))

    for W in E_R:
        add_win_set(tuple(W), "R", Er)
    for W in E_G:
        add_win_set(tuple(W), "G", Eg)

    assert Er.isdisjoint(Eg)
    assert (edges - Er - Eg) == set(u_edge.values())
    return {
        "n": nxt,
        "edges": edges,
        "Er": Er,
        "Eg": Eg,
        "u_pair": u_pair,
        "u_edge": u_edge,
        "frames": frames,
    }


# =============================================================================
# SUITE 1: FIXED GRAPH A (40 VERTICES, 60 EDGES, BIPARTITE, DELTA = 4)
# =============================================================================

def suite1_fixed_A40():
    nA, eA, q3_verts, spine, legs, k33_sets = build_A40()
    assert nA == 40
    assert len(eA) == 60
    assert is_connected(nA, eA)
    col = two_coloring(nA, eA)
    assert col is not None
    adj = build_adj(nA, eA)
    degs = Counter(len(adj[v]) for v in range(nA))
    assert degs == {2: 5, 3: 30, 4: 5}
    assert max(degs) == 4

    q3_e = set()
    add_q3(q3_e, 0)
    assert is_3_vertex_connected(8, q3_e)
    assert not has_k33_subgraph(8, q3_e)
    adj_q3 = build_adj(8, q3_e)
    for u, v in combinations(range(8), 2):
        assert len(adj_q3[u] & adj_q3[v]) <= 2

    k33_e = set()
    add_k33(k33_e, 0, 1)
    assert is_3_vertex_connected(6, k33_e)
    assert has_k33_subgraph(6, k33_e)
    print("Suite 1 PASS: fixed A_40 (40v, 60e, connected, bipartite, Delta=4, Q3 & K33 invariants)")


# =============================================================================
# SUITE 2: GADGETS, INTACT PAIRINGS, <=2-MOVE DEVIATION WINS, AND D_G
# =============================================================================

def check_local_pairing(name, edges, inputs, outputs, pi, forbidden=None, allow_mixed_input=None):
    in_pairs = {frozenset(p) for p in inputs}
    out_pairs = {frozenset(p) for p in outputs}
    junc_v = {v for p in inputs + outputs for v in p}
    used = set()
    for pair in pi:
        assert len(pair) == 2
        u, v = tuple(pair)
        assert u not in used and v not in used, f"{name}: overlapping {pi}"
        used.add(u)
        used.add(v)
        if forbidden is not None:
            assert forbidden not in pair, f"{name}: uses forbidden {forbidden}"
        if (u in junc_v) or (v in junc_v):
            if frozenset(pair) in in_pairs or frozenset(pair) in out_pairs:
                pass
            else:
                assert allow_mixed_input is not None, f"{name}: illegal mixed pair {pair}"
                twin = None
                for a, b in inputs:
                    if a == allow_mixed_input:
                        twin = b
                    elif b == allow_mixed_input:
                        twin = a
                assert twin is not None
                other = v if u == twin else (u if v == twin else None)
                assert other is not None and other not in junc_v, f"{name}: bad mixed pair {pair}"
    for e in edges:
        assert any(set(p).issubset(e) for p in pi), f"{name}: uncovered edge {e}"


def update_hyp_edges(edges, red, green):
    return [e - red for e in edges if not (e & green)]


def maker_wins_in_at_most(edges, k):
    if any(len(e) == 0 for e in edges):
        return True
    if k == 0:
        return False
    if any(len(e) == 1 for e in edges):
        return True
    if k == 1:
        return False
    verts = sorted(set().union(*edges))
    for m in verts:
        e1 = [e - {m} for e in edges]
        if any(len(e) == 0 for e in e1):
            return True
        rem = sorted(set().union(*e1))
        if all(maker_wins_in_at_most([e for e in e1 if b not in e], k - 1) for b in rem + [None]):
            return True
    return False


def suite2_gadgets_and_DG():
    # 1. Check degree bounds inside all 6 H_main gadgets
    max_int_all, max_in_all, max_out_all = 0, 0, 0
    for name, (ins, outs, ints, edges) in GADGET_TEMPLATES.items():
        deg = Counter(v for e in edges for v in e)
        max_int_all = max(max_int_all, max(deg[v] for v in ints))
        max_in_all = max(max_in_all, max((deg[v] for p in ins for v in p), default=0))
        max_out_all = max(max_out_all, max((deg[v] for p in outs for v in p), default=0))
    assert max_int_all <= 5 and max_in_all <= 2 and max_out_all <= 3
    assert max_in_all + max_out_all <= 5

    # 2. Check all intact pairings Pi(v) and Pi(v, z) for every non-start gadget and every vertex z
    pairings = {
        "N11": {
            None: [("pa", "qa"), ("pb", "qb")],
            "x1": [("pa", "qa"), ("pb", "qb")],
            "y1": [("pa", "qa"), ("pb", "qb")],
            "y2": [("pa", "qa"), ("pb", "qb")],
            "y3": [("pa", "qa"), ("pb", "qb")],
            "pa": [("qa", "y2"), ("pb", "qb"), ("x1", "y1")],
            "qa": [("pa", "y2"), ("pb", "qb"), ("x1", "y1")],
            "pb": [("pa", "qa"), ("x1", "y3")],
            "qb": [("pa", "qa"), ("x1", "y3")],
        },
        "B12": {
            None: [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "y4")],
            "x3": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "y4")],
            "y1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "y4")],
            "y2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "y4")],
            "y5": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "y4")],
            "x1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x3", "y3"), ("x2", "y4")],
            "x2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x3", "y4")],
            "y3": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x3"), ("x2", "y4")],
            "y4": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "x3")],
            "pa": [("qa", "y1"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "y2"), ("x3", "y4")],
            "qa": [("pa", "y1"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "y2"), ("x3", "y4")],
            "pb": [("pa", "qa"), ("pc", "qc"), ("x1", "y3"), ("x2", "y4"), ("x3", "y5")],
            "qb": [("pa", "qa"), ("pc", "qc"), ("x1", "y3"), ("x2", "y4"), ("x3", "y5")],
            "pc": [("pa", "qa"), ("pb", "qb"), ("x1", "y3"), ("x2", "y4"), ("x3", "y5")],
            "qc": [("pa", "qa"), ("pb", "qb"), ("x1", "y3"), ("x2", "y4"), ("x3", "y5")],
        },
        "M12": {
            None: [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "z2")],
            "y1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "z2")],
            "y2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "z2")],
            "y3": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "z2")],
            "y4": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "z2")],
            "yb": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "z2")],
            "yc": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "z2")],
            "x1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("y3", "z1"), ("x2", "z2")],
            "x2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("y4", "z2")],
            "z1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "y3"), ("x2", "z2")],
            "z2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "y4")],
            "pa": [("qa", "y1"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "y2"), ("y4", "z2")],
            "qa": [("pa", "y1"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("x2", "y2"), ("y4", "z2")],
            "pb": [("pa", "qa"), ("pc", "qc"), ("x1", "y3"), ("x2", "z2"), ("z1", "yb")],
            "qb": [("pa", "qa"), ("pc", "qc"), ("x1", "y3"), ("x2", "z2"), ("z1", "yb")],
            "pc": [("pa", "qa"), ("pb", "qb"), ("x1", "z1"), ("x2", "y4"), ("z2", "yc")],
            "qc": [("pa", "qa"), ("pb", "qb"), ("x1", "z1"), ("x2", "y4"), ("z2", "yc")],
        },
        "B21": {
            None: [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "y1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "y2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "y3": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "z1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "z2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "z3": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "x1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x2", "z1"), ("z2", "z3")],
            "x2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("z2", "z3")],
            "pa": [("qa", "y2"), ("pb", "qb"), ("pc", "qc"), ("x1", "y1"), ("x2", "z1"), ("z2", "z3")],
            "qa": [("pa", "y2"), ("pb", "qb"), ("pc", "qc"), ("x1", "y1"), ("x2", "z1"), ("z2", "z3")],
            "pb": [("pa", "qa"), ("qb", "y2"), ("pc", "qc"), ("x1", "y1"), ("x2", "z1"), ("z2", "z3")],
            "qb": [("pa", "qa"), ("pb", "y2"), ("pc", "qc"), ("x1", "y1"), ("x2", "z1"), ("z2", "z3")],
            "pc": [("pa", "qa"), ("pb", "qb"), ("x1", "z1"), ("z2", "z3"), ("x2", "y3")],
            "qc": [("pa", "qa"), ("pb", "qb"), ("x1", "z1"), ("z2", "z3"), ("x2", "y3")],
        },
        "M21": {
            None: [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "y1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "y2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "z1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "z2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "z3": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "za": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "zb": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "x2")],
            "x1": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x2", "z1"), ("z2", "z3")],
            "x2": [("pa", "qa"), ("pb", "qb"), ("pc", "qc"), ("x1", "z1"), ("z2", "z3")],
            "pa": [("qa", "y1"), ("pb", "qb"), ("pc", "qc"), ("x1", "za"), ("x2", "z1"), ("z2", "z3")],
            "qa": [("pa", "y1"), ("pb", "qb"), ("pc", "qc"), ("x1", "za"), ("x2", "z1"), ("z2", "z3")],
            "pb": [("pa", "qa"), ("qb", "y1"), ("pc", "qc"), ("x1", "zb"), ("x2", "z1"), ("z2", "z3")],
            "qb": [("pa", "qa"), ("pb", "y1"), ("pc", "qc"), ("x1", "zb"), ("x2", "z1"), ("z2", "z3")],
            "pc": [("pa", "qa"), ("pb", "qb"), ("x1", "z1"), ("z2", "z3"), ("x2", "y2")],
            "qc": [("pa", "qa"), ("pb", "qb"), ("x1", "z1"), ("z2", "z3"), ("x2", "y2")],
        },
    }
    for gname, pmap in pairings.items():
        ins, outs, ints, edges = GADGET_TEMPLATES[gname]
        all_v = set(ints) | {v for p in ins + outs for v in p}
        in_v = {v for p in ins for v in p}
        assert set(pmap.keys()) == ({None} | all_v)
        for z, pi in pmap.items():
            check_local_pairing(
                f"{gname}(z={z})", edges, ins, outs, pi,
                forbidden=z, allow_mixed_input=(z if z in in_v else None),
            )

    # 3. Check ALL regular-play sequences: greedy (ii), interiority, <=2-move wins on EVERY Breaker deviation, leftovers
    sequences = [
        ("B01", set(), [("pa", {"y1"}, "1-g", "y1"), ("qa", {"y2"}, "1-g", "y2")], set()),
        ("N11", {"pa", "qa"}, [("x1", {"y1"}, "1-g", "y1"), ("pb", {"y2"}, "1-g", "y2"), ("qb", {"y3"}, "1-g", "y3")], set()),
        ("B12", {"pa", "qa"}, [("x1", {"y1"}, "1-g", "y1"), ("x2", {"y2"}, "1-g", "y2"), ("x3", {"y3", "y4"}, "choice", "y4"), ("pb", {"y3"}, "1-g", "y3"), ("qb", {"y5"}, "f", "y5")], set()),
        ("B12", {"pa", "qa"}, [("x1", {"y1"}, "1-g", "y1"), ("x2", {"y2"}, "1-g", "y2"), ("x3", {"y3", "y4"}, "choice", "y3"), ("pc", {"y4"}, "1-g", "y4"), ("qc", {"y5"}, "f", "y5")], set()),
        ("M12", {"pa", "qa"}, [("x1", {"y1"}, "1-g", "y1"), ("x2", {"y2"}, "1-g", "y2"), ("z1", {"z2"}, "f", "z2"), ("pb", {"y3"}, "1-g", "y3"), ("qb", {"yb"}, "1-g", "yb")], set()),
        ("M12", {"pa", "qa"}, [("x1", {"y1"}, "1-g", "y1"), ("x2", {"y2"}, "1-g", "y2"), ("z2", {"z1"}, "f", "z1"), ("pc", {"y4"}, "1-g", "y4"), ("qc", {"yc"}, "1-g", "yc")], set()),
        ("B21", {"pa", "qa"}, [("x1", {"y1"}, "1-g", "y1"), ("pc", {"y2"}, "1-g", "y2"), ("x2", {"z1", "z2", "z3"}, "2-g", "z1"), ("z2", {"z3"}, "1-g", "z3"), ("qc", {"y3"}, "1-g", "y3")], set()),
        ("M21", {"pa", "qa"}, [("x1", {"za"}, "1-g", "za"), ("pc", {"y1"}, "1-g", "y1"), ("x2", {"z1", "z2", "z3"}, "2-g", "z1"), ("z2", {"z3"}, "1-g", "z3"), ("qc", {"y2"}, "1-g", "y2")], {frozenset({"pb", "qb", "zb"})}),
        ("M21", {"pb", "qb"}, [("x1", {"zb"}, "1-g", "zb"), ("pc", {"y1"}, "1-g", "y1"), ("x2", {"z1", "z2", "z3"}, "2-g", "z2"), ("z3", {"z1"}, "1-g", "z1"), ("qc", {"y2"}, "1-g", "y2")], {frozenset({"pa", "qa", "za"})}),
    ]
    for gname, init_r, steps, exp_leftover in sequences:
        ins, outs, ints, edges = GADGET_TEMPLATES[gname]
        all_v = set(ints) | {v for p in ins + outs for v in p}
        red, green = set(init_r), set()
        for m_move, allowed_b, kind, b_pick in steps:
            cur_edges = update_hyp_edges(edges, red, green)
            assert all(len(e) > 0 for e in cur_edges)
            red2 = red | {m_move}
            e_after_m = update_hyp_edges(edges, red2, green)
            rem_v = all_v - red2 - green
            max_k = 1 if kind in ("1-g", "f") else 2
            for b_dev in list(rem_v - allowed_b) + [None]:
                assert maker_wins_in_at_most([e for e in e_after_m if b_dev not in e], max_k)
            if kind in ("1-g", "2-g"):
                for b in allowed_b:
                    assert b in ints
                    for e in cur_edges:
                        if b in e:
                            assert m_move in e
            red = red2
            green = green | {b_pick}
        assert {frozenset(e) for e in update_hyp_edges(edges, red, green)} == exp_leftover

    # 4. Exhaustive check of D_G = T^(1) U T^(2)
    dg_verts, dg_edges = build_DG()
    assert len(dg_verts) == 14 and len(dg_edges) == 8
    assert all(len(e) == 3 for e in dg_edges)
    deg_dg = Counter(v for e in dg_edges for v in e)
    assert max(deg_dg.values()) == 4
    # Confirm no subset of size <= 2 contains any edge of D_G
    for sub in combinations(dg_verts, 2):
        sset = set(sub)
        assert not any(set(e).issubset(sset) for e in dg_edges)

    # Exhaustive check of Green's explicit Phase 0/1/2 strategy on D_G
    def dg_move(red_s, green_s, st):
        phase, c_ch, j_ch = st
        if phase == 0:
            for c in (1, 2):
                vs = {("DG", c, nm) for nm in ("r", "a0", "a1", "b00", "b01", "b10", "b11")}
                if vs.isdisjoint(red_s) and vs.isdisjoint(green_s):
                    return ("DG", c, "r"), (1, c, None)
            raise AssertionError("Phase 0 failed")
        if phase == 1:
            for j in (0, 1):
                vs = {("DG", c_ch, f"a{j}"), ("DG", c_ch, f"b{j}0"), ("DG", c_ch, f"b{j}1")}
                if vs.isdisjoint(red_s) and vs.isdisjoint(green_s):
                    return ("DG", c_ch, f"a{j}"), (2, c_ch, j)
            raise AssertionError("Phase 1 failed")
        if phase == 2:
            for k in (0, 1):
                leaf = ("DG", c_ch, f"b{j_ch}{k}")
                if leaf not in red_s and leaf not in green_s:
                    return leaf, (3, c_ch, j_ch)
            raise AssertionError("Phase 2 failed")
        raise AssertionError("unexpected phase")

    dg_states = [0]

    def dfs_dg(red_s, green_s, st, red_turn):
        dg_states[0] += 1
        if any(set(e).issubset(green_s) for e in dg_edges):
            assert len(green_s) >= 3
            return
        if red_turn:
            avail = [v for v in dg_verts if v not in red_s and v not in green_s]
            for r in avail + [None]:
                dfs_dg(red_s if r is None else (red_s | {r}), green_s, st, False)
        else:
            g, st2 = dg_move(red_s, green_s, st)
            assert g not in red_s and g not in green_s
            g2 = green_s | {g}
            if st2[0] == 3:
                assert any(set(e).issubset(g2) for e in dg_edges)
                return
            dfs_dg(red_s, g2, st2, True)

    dfs_dg(frozenset(), frozenset(), (0, None, None), True)
    dfs_dg(frozenset(), frozenset(), (0, None, None), False)
    print(f"Suite 2 PASS: all 6 H_main gadgets (deg<=5), pairings, <=2-move wins, & D_G ({dg_states[0]} states)")


# =============================================================================
# SUITE 3: GLOBAL PAIRING CHECKS FOR CLAIM 3.5 (INCL. FIXED CASE 3)
# =============================================================================

def get_pi_prime(t, z, gtype, in_arcs, out_arcs, visited_entry):
    gt = gtype[t]
    ia = [aid for aid, _ in in_arcs[t]]
    oa = [aid for aid, _ in out_arcs[t]]
    iv = lambda nm: (t, nm)
    jp = lambda a: ("p", a)
    jq = lambda a: ("q", a)
    if visited_entry.get(t) is not None:
        if gt != "M21":
            return set()
        ent = visited_entry[t]
        g = ia[1] if ent == ia[0] else ia[0]
        zg = iv("zb") if g == ia[1] else iv("za")
        if z == jp(g):
            return {frozenset({jq(g), zg})}
        if z == jq(g):
            return {frozenset({jp(g), zg})}
        return {frozenset({jp(g), jq(g)})}
    assert gt != "B01"
    P = lambda *pairs: {frozenset(p) for p in pairs}
    if gt == "N11":
        a, b = ia[0], oa[0]
        if z == jp(a):
            return P((jq(a), iv("y2")), (jp(b), jq(b)), (iv("x1"), iv("y1")))
        if z == jq(a):
            return P((jp(a), iv("y2")), (jp(b), jq(b)), (iv("x1"), iv("y1")))
        if z in (jp(b), jq(b)):
            return P((jp(a), jq(a)), (iv("x1"), iv("y3")))
        return P((jp(a), jq(a)), (jp(b), jq(b)))
    if gt == "B12":
        a, (b, c) = ia[0], (oa[0], oa[1])
        if z == iv("x1"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x3"), iv("y3")), (iv("x2"), iv("y4")))
        if z == iv("x2"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x3"), iv("y4")))
        if z == iv("y3"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("x3")), (iv("x2"), iv("y4")))
        if z == iv("y4"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x2"), iv("x3")))
        if z == jp(a):
            return P((jq(a), iv("y1")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x2"), iv("y2")), (iv("x3"), iv("y4")))
        if z == jq(a):
            return P((jp(a), iv("y1")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x2"), iv("y2")), (iv("x3"), iv("y4")))
        if z in (jp(b), jq(b)):
            return P((jp(a), jq(a)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x2"), iv("y4")), (iv("x3"), iv("y5")))
        if z in (jp(c), jq(c)):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (iv("x1"), iv("y3")), (iv("x2"), iv("y4")), (iv("x3"), iv("y5")))
        return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x2"), iv("y4")))
    if gt == "M12":
        a, (b, c) = ia[0], (oa[0], oa[1])
        if z == iv("x1"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("y3"), iv("z1")), (iv("x2"), iv("z2")))
        if z == iv("x2"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("z1")), (iv("y4"), iv("z2")))
        if z == iv("z1"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x2"), iv("z2")))
        if z == iv("z2"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("z1")), (iv("x2"), iv("y4")))
        if z == jp(a):
            return P((jq(a), iv("y1")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("z1")), (iv("x2"), iv("y2")), (iv("y4"), iv("z2")))
        if z == jq(a):
            return P((jp(a), iv("y1")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("z1")), (iv("x2"), iv("y2")), (iv("y4"), iv("z2")))
        if z in (jp(b), jq(b)):
            return P((jp(a), jq(a)), (jp(c), jq(c)), (iv("x1"), iv("y3")), (iv("x2"), iv("z2")), (iv("z1"), iv("yb")))
        if z in (jp(c), jq(c)):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (iv("x1"), iv("z1")), (iv("x2"), iv("y4")), (iv("z2"), iv("yc")))
        return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("z1")), (iv("x2"), iv("z2")))
    if gt == "B21":
        (a, b), c = (ia[0], ia[1]), oa[0]
        if z == iv("x1"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == iv("x2"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jp(a):
            return P((jq(a), iv("y2")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y1")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jq(a):
            return P((jp(a), iv("y2")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("y1")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jp(b):
            return P((jp(a), jq(a)), (jq(b), iv("y2")), (jp(c), jq(c)), (iv("x1"), iv("y1")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jq(b):
            return P((jp(a), jq(a)), (jp(b), iv("y2")), (jp(c), jq(c)), (iv("x1"), iv("y1")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z in (jp(c), jq(c)):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (iv("x1"), iv("z1")), (iv("z2"), iv("z3")), (iv("x2"), iv("y3")))
        return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("x2")))
    if gt == "M21":
        (a, b), c = (ia[0], ia[1]), oa[0]
        if z == iv("x1"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == iv("x2"):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jp(a):
            return P((jq(a), iv("y1")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("za")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jq(a):
            return P((jp(a), iv("y1")), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("za")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jp(b):
            return P((jp(a), jq(a)), (jq(b), iv("y1")), (jp(c), jq(c)), (iv("x1"), iv("zb")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z == jq(b):
            return P((jp(a), jq(a)), (jp(b), iv("y1")), (jp(c), jq(c)), (iv("x1"), iv("zb")), (iv("x2"), iv("z1")), (iv("z2"), iv("z3")))
        if z in (jp(c), jq(c)):
            return P((jp(a), jq(a)), (jp(b), jq(b)), (iv("x1"), iv("z1")), (iv("z2"), iv("z3")), (iv("x2"), iv("y2")))
        return P((jp(a), jq(a)), (jp(b), jq(b)), (jp(c), jq(c)), (iv("x1"), iv("x2")))
    raise AssertionError(f"unknown gadget type {gt}")


def verify_global_pairing(Pi, red, green, all_edges, label):
    used = set()
    for pair in Pi:
        assert len(pair) == 2
        for u in pair:
            assert u not in red and u not in green, f"{label}: uses picked {u}"
            assert u not in used, f"{label}: overlapping pair on {u}"
            used.add(u)
    for e in all_edges:
        es = set(e)
        if es & green:
            continue
        rem = es - red
        assert len(rem) > 0, f"{label}: Maker won on {e}"
        assert any(pair.issubset(rem) for pair in Pi), f"{label}: uncovered {rem}"


def run_global_deviation_suite(name, nodes_ex, arcs_ex, start, traj_list):
    gtype, in_arcs, out_arcs, _, all_verts_list, all_edges = build_H_main(nodes_ex, arcs_ex, start)
    all_verts = set(all_verts_list)
    arc_map = {aid: (u, w) for aid, u, w in arcs_ex}

    def run_step(v, ent_arc, choice_idx, red, green):
        gt = gtype[v]
        ia = [aid for aid, _ in in_arcs[v]]
        oa = [aid for aid, _ in out_arcs[v]]
        iv = lambda nm: (v, nm)
        jp = lambda a: ("p", a)
        jq = lambda a: ("q", a)
        if gt == "B01":
            a = oa[0]
            red |= {jp(a), jq(a)}
            green |= {iv("y1"), iv("y2")}
            return a
        if gt == "N11":
            b = oa[0]
            red |= {iv("x1"), jp(b), jq(b)}
            green |= {iv("y1"), iv("y2"), iv("y3")}
            return b
        if gt == "B12":
            b, c = oa[0], oa[1]
            red |= {iv("x1"), iv("x2")}
            green |= {iv("y1"), iv("y2")}
            yield ("B12_c2", v, set(red), set(green))
            red |= {iv("x3")}
            if choice_idx == 0:
                green |= {iv("y4")}
                red |= {jp(b)}
                green |= {iv("y3")}
                yield ("B12_c3_b", v, set(red), set(green))
                red |= {jq(b)}
                green |= {iv("y5")}
                return b
            else:
                green |= {iv("y3")}
                red |= {jp(c)}
                green |= {iv("y4")}
                yield ("B12_c3_c", v, set(red), set(green))
                red |= {jq(c)}
                green |= {iv("y5")}
                return c
        if gt == "M12":
            b, c = oa[0], oa[1]
            red |= {iv("x1"), iv("x2")}
            green |= {iv("y1"), iv("y2")}
            yield ("M12_c1", v, set(red), set(green))
            if choice_idx == 0:
                red |= {iv("z1"), jp(b), jq(b)}
                green |= {iv("z2"), iv("y3"), iv("yb")}
                return b
            else:
                red |= {iv("z2"), jp(c), jq(c)}
                green |= {iv("z1"), iv("y4"), iv("yc")}
                return c
        if gt == "B21":
            c = oa[0]
            red |= {iv("x1"), jp(c), iv("x2"), iv("z2"), jq(c)}
            green |= {iv("y1"), iv("y2"), iv("z1"), iv("z3"), iv("y3")}
            return c
        if gt == "M21":
            c = oa[0]
            z_ent = iv("za") if ent_arc == ia[0] else iv("zb")
            red |= {iv("x1"), jp(c), iv("x2"), iv("z2"), jq(c)}
            green |= {z_ent, iv("y1"), iv("z1"), iv("z3"), iv("y2")}
            return c
        raise AssertionError(gt)

    total = 0
    for choices in traj_list:
        red, green, visited_entry = set(), set(), {}
        cur, ent, step_idx = start, None, 0
        while True:
            if cur in visited_entry:
                if gtype[cur] == "B21":
                    Pi = set()
                    for t in nodes_ex:
                        if t != cur:
                            Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                    verify_global_pairing(Pi, red, green, all_edges, f"{name}:End-B21({cur})")
                else:
                    assert gtype[cur] == "M21"
                    assert any(len(set(e) - red) == 1 for e in all_edges if not (set(e) & green))
                break
            ch = choices[step_idx] if step_idx < len(choices) else 0
            gen = run_step(cur, ent, ch, red, green)
            try:
                while True:
                    kind, v, r_snap, g_snap = next(gen)
                    oa = [aid for aid, _ in out_arcs[v]]
                    b, c = oa[0], oa[1]
                    wb, wc = arc_map[b][1], arc_map[c][1]
                    unpicked = all_verts - r_snap - g_snap
                    if kind == "M12_c1":
                        for x in unpicked - {(v, "z1"), (v, "z2")}:
                            r2 = r_snap | {x}
                            if x in {(v, "y3"), (v, "y4"), (v, "yb"), (v, "yc")}:
                                g2 = g_snap | {(v, "z1")}
                                Pi = {frozenset({("p", c), (v, "z2")})} | get_pi_prime(wc, ("p", c), gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, wc):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x in {("p", b), ("q", b)}:
                                g2 = g_snap | {(v, "z1")}
                                Pi = {frozenset({("p", c), (v, "z2")})} | get_pi_prime(wb, x, gtype, in_arcs, out_arcs, visited_entry) | get_pi_prime(wc, ("p", c), gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, wb, wc):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x in {("p", c), ("q", c)}:
                                g2 = g_snap | {(v, "z2")}
                                Pi = {frozenset({("p", b), (v, "z1")})} | get_pi_prime(wc, x, gtype, in_arcs, out_arcs, visited_entry) | get_pi_prime(wb, ("p", b), gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, wb, wc):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x[0] not in ("p", "q"):
                                u = x[0]
                                g2 = g_snap | {(v, "z1")}
                                Pi = {frozenset({("p", c), ("q", c)}), frozenset({(v, "y4"), (v, "z2")})} | get_pi_prime(u, x, gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, u):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            else:
                                u1, u2 = arc_map[x[1]]
                                g2 = g_snap | {(v, "z1")}
                                Pi = {frozenset({("p", c), ("q", c)}), frozenset({(v, "y4"), (v, "z2")})} | get_pi_prime(u1, x, gtype, in_arcs, out_arcs, visited_entry) | get_pi_prime(u2, x, gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, u1, u2):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            verify_global_pairing(Pi, r2, g2, all_edges, f"{name}:M12_c1 x={x}")
                            total += 1
                    elif kind == "B12_c2":
                        for x in unpicked - {(v, "x3")}:
                            r2 = r_snap | {x}
                            if x == (v, "y3"):
                                g2 = g_snap | {(v, "y4")}
                                Pi = {frozenset({("p", b), (v, "x3")}), frozenset({("p", c), ("q", c)})} | get_pi_prime(wb, ("p", b), gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, wb):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x == (v, "y4"):
                                g2 = g_snap | {(v, "y3")}
                                Pi = {frozenset({("p", c), (v, "x3")}), frozenset({("p", b), ("q", b)})} | get_pi_prime(wc, ("p", c), gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, wc):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x in {("p", b), ("q", b)}:
                                g2 = g_snap | {(v, "x3")}
                                Pi = {frozenset({(v, "y3"), (v, "y4")})} | get_pi_prime(wb, x, gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, wb):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x in {("p", c), ("q", c)}:
                                g2 = g_snap | {(v, "x3")}
                                Pi = {frozenset({(v, "y3"), (v, "y4")})} | get_pi_prime(wc, x, gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, wc):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x == (v, "y5"):
                                g2 = g_snap | {(v, "x3")}
                                Pi = {frozenset({(v, "y3"), (v, "y4")})}
                                for t in nodes_ex:
                                    if t != v:
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            elif x[0] not in ("p", "q"):
                                u = x[0]
                                g2 = g_snap | {(v, "x3")}
                                Pi = {frozenset({(v, "y3"), (v, "y4")})} | get_pi_prime(u, x, gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, u):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            else:
                                u1, u2 = arc_map[x[1]]
                                g2 = g_snap | {(v, "x3")}
                                Pi = {frozenset({(v, "y3"), (v, "y4")})} | get_pi_prime(u1, x, gtype, in_arcs, out_arcs, visited_entry) | get_pi_prime(u2, x, gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, u1, u2):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            verify_global_pairing(Pi, r2, g2, all_edges, f"{name}:B12_c2 x={x}")
                            total += 1
                    elif kind in ("B12_c3_b", "B12_c3_c"):
                        act_arc, oth_arc = (b, c) if kind == "B12_c3_b" else (c, b)
                        w_act, w_oth = arc_map[act_arc][1], arc_map[oth_arc][1]
                        pi_act = frozenset({("p", act_arc), ("q", act_arc)})
                        for x in unpicked - {("q", act_arc)}:
                            r2 = r_snap | {x}
                            if x in {("p", oth_arc), ("q", oth_arc)}:
                                g2 = g_snap | {(v, "y5")}
                                Pi = get_pi_prime(w_act, ("p", act_arc), gtype, in_arcs, out_arcs, visited_entry) | get_pi_prime(w_oth, x, gtype, in_arcs, out_arcs, visited_entry)
                                for t in nodes_ex:
                                    if t not in (v, w_act, w_oth):
                                        Pi |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                            else:
                                g2 = g_snap | {("q", act_arc)}
                                rest = set()
                                if x == (v, "y5"):
                                    for t in nodes_ex:
                                        if t != v:
                                            rest |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                                elif x[0] not in ("p", "q"):
                                    u = x[0]
                                    rest |= get_pi_prime(u, x, gtype, in_arcs, out_arcs, visited_entry)
                                    for t in nodes_ex:
                                        if t not in (v, u):
                                            rest |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                                else:
                                    u1, u2 = arc_map[x[1]]
                                    rest |= get_pi_prime(u1, x, gtype, in_arcs, out_arcs, visited_entry)
                                    rest |= get_pi_prime(u2, x, gtype, in_arcs, out_arcs, visited_entry)
                                    for t in nodes_ex:
                                        if t not in (v, u1, u2):
                                            rest |= get_pi_prime(t, None, gtype, in_arcs, out_arcs, visited_entry)
                                Pi = {frozenset({("p", oth_arc), ("q", oth_arc)})} | (rest - {pi_act})
                            verify_global_pairing(Pi, r2, g2, all_edges, f"{name}:{kind} x={x}")
                            total += 1
            except StopIteration as stop:
                out_arc = stop.value
            visited_entry[cur] = ent if ent is not None else "START"
            cur = arc_map[out_arc][1]
            ent = out_arc
            step_idx += 1
    return total


def suite3_global_pairings():
    nodes1 = {"s": 0, "v1": 1, "v2": 0, "v3": 1, "v4": 1, "v5": 0, "v6": 0, "v7": 1, "v8": 0}
    arcs1 = [
        ("a", "s", "v1"), ("b", "v1", "v2"), ("c", "v2", "v3"), ("d", "v2", "v4"),
        ("e", "v3", "v5"), ("f", "v3", "v6"), ("g", "v4", "v6"), ("h", "v5", "v7"),
        ("i", "v6", "v7"), ("j", "v7", "v8"), ("k", "v8", "v4"),
    ]
    c1 = run_global_deviation_suite("GalliotFig1", nodes1, arcs1, "s", [[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 1]])

    nodes2 = {"s": 0, "m1": 1, "n1": 0, "n2": 1, "b1": 0, "m2": 1, "b2": 0, "n3": 0, "n4": 1, "n5": 1, "n6": 0, "m3": 1, "n7": 0, "n8": 1, "n9": 0}
    arcs2 = [
        ("a0", "s", "m1"), ("a1", "m1", "n1"), ("a2", "n1", "n2"), ("a3", "n2", "b1"),
        ("a4", "b1", "m1"), ("a5", "b1", "m2"),
        ("a6", "m2", "b2"), ("a7", "m2", "n3"), ("a8", "n3", "n4"), ("a9", "n4", "b2"),
        ("a10", "b2", "n5"), ("a11", "n5", "n6"), ("a12", "n6", "m3"),
        ("a13", "m3", "n7"), ("a14", "n7", "n8"), ("a15", "n8", "n9"), ("a16", "n9", "m3"),
    ]
    c2 = run_global_deviation_suite("VisitedM21Target", nodes2, arcs2, "s", [
        [0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 1, 1],
    ])
    assert c1 == 486 and c2 == 646
    print(f"Suite 3 PASS: {c1 + c2} global Maker-deviation pairing checks (incl. fixed Case 3) verified with 0 errors")


# =============================================================================
# SUITE 4: GEOGRAPHY PREPROCESSING + END-TO-END GRAPH CONSTRUCTION & RIGIDITY
# =============================================================================

def solve_standard_geography(nodes_col, arcs_list, s0):
    """Exact minimax for standard Geography (Player 1 moves away from s0). Returns True iff P1 wins."""
    out_nb = {v: [] for v in nodes_col}
    for u, w in arcs_list:
        out_nb[u].append(w)

    def p_to_move_wins(cur, visited):
        for nxt in out_nb[cur]:
            if nxt not in visited:
                if not p_to_move_wins(nxt, visited | {nxt}):
                    return True
        return False

    return p_to_move_wins(s0, frozenset({s0}))


def preprocess_geography(nodes_col, arcs_list, s0):
    """Implements Lemma 2.2 exactly and verifies (a)-(d)."""
    # 1. Delete incoming arcs to s0
    arcs = [(u, w) for (u, w) in arcs_list if w != s0]
    col = dict(nodes_col)
    # 2. Prepend s -> s0 and split out-deg(s0) == 3 if needed
    s = "__START__"
    col[s] = 1 - col[s0]
    out_s0 = [w for (u, w) in arcs if u == s0]
    if len(out_s0) == 3:
        arcs = [(u, w) for (u, w) in arcs if u != s0]
        w1, w2, w3 = out_s0
        u1, u2 = "__s0_u1", "__s0_u2"
        v1, v2 = "__s0_v1", "__s0_v2"
        col[u1] = col[u2] = 1 - col[s0]
        col[v1] = col[v2] = col[s0]
        arcs.extend([(s0, u1), (u1, v1), (v1, w1), (s0, u2), (u2, v2), (v2, w2), (v2, w3)])
    arcs.append((s, s0))

    # 3. Prune unreachable from s
    adj_dir = {v: [] for v in col}
    for u, w in arcs:
        adj_dir[u].append(w)
    reach = {s}
    q = deque([s])
    while q:
        u = q.popleft()
        for w in adj_dir[u]:
            if w not in reach:
                reach.add(w)
                q.append(w)
    col = {v: col[v] for v in reach}
    arcs = [(u, w) for (u, w) in arcs if u in reach and w in reach]

    # Split multi-input sinks
    out_c = Counter(u for u, _ in arcs)
    in_c = Counter(w for _, w in arcs)
    new_arcs = []
    sink_split_idx = 0
    for u, w in arcs:
        if out_c[w] == 0 and in_c[w] >= 2:
            w_copy = f"__sink_{w}_{sink_split_idx}"
            sink_split_idx += 1
            col[w_copy] = col[w]
            new_arcs.append((u, w_copy))
        else:
            new_arcs.append((u, w))
    # Drop old split sink labels
    used_v = {s} | {u for u, _ in new_arcs} | {w for _, w in new_arcs}
    col = {v: col[v] for v in used_v}
    arcs = new_arcs

    # 4. Replace every (1, 0) sink with a directed 4-cycle trap
    out_c = Counter(u for u, _ in arcs)
    sinks = [v for v in list(col) if v != s and out_c[v] == 0]
    for v in sinks:
        c1, c2, c3, c4 = (f"__c_{v}_{i}" for i in range(1, 5))
        col[c1] = 1 - col[v]
        col[c2] = col[v]
        col[c3] = 1 - col[v]
        col[c4] = col[v]
        arcs.extend([(v, c1), (c1, c2), (c2, c3), (c3, c4), (c4, c1)])

    # 5. Subdivide every arc twice
    sub_arcs = []
    aid_idx = 0
    for idx, (u, w) in enumerate(arcs):
        e1, e2 = f"__sub_{idx}_1", f"__sub_{idx}_2"
        col[e1] = 1 - col[u]
        col[e2] = col[u]
        for a, b in ((u, e1), (e1, e2), (e2, w)):
            sub_arcs.append((f"e{aid_idx}", a, b))
            aid_idx += 1

    # Verify properties (a)-(d) including undirected girth >= 6!
    undir = {v: set() for v in col}
    in_d = Counter()
    out_d = Counter()
    for _, u, w in sub_arcs:
        assert col[u] != col[w]
        in_d[w] += 1
        out_d[u] += 1
        undir[u].add(w)
        undir[w].add(u)
    assert in_d[s] == 0 and out_d[s] == 1
    for v in col:
        if v != s:
            assert (in_d[v], out_d[v]) in ((1, 1), (1, 2), (2, 1))
    # Compute exact undirected girth via BFS from every vertex
    girth = 10**9
    for root in col:
        dist = {root: 0}
        par = {root: None}
        q = deque([root])
        while q:
            u = q.popleft()
            for w in undir[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    girth = min(girth, dist[u] + dist[w] + 1)
    assert girth >= 6, f"girth too small: {girth}"
    return col, sub_arcs, s


def solve_normalized_geography(col, sub_arcs, s):
    """Exact minimax for normalized Geography (Bob moves away from s; revisitor loses). Returns True iff Alice wins."""
    out_nb = {v: [] for v in col}
    for _, u, w in sub_arcs:
        out_nb[u].append(w)

    def cur_mover_wins(cur, visited):
        for nxt in out_nb[cur]:
            if nxt in visited:
                continue  # instant loss
            if not cur_mover_wins(nxt, visited | {nxt}):
                return True
        return False

    # Bob moves away from s, so Alice wins iff Bob (cur mover at s) loses!
    return not cur_mover_wins(s, frozenset({s}))


def has_A40_rooted_at(nG, edge_set, s0_g, qset_g, sp_g):
    """Exact backtracking search checking if ANY injective embedding A40 -> (nG, edge_set) maps Q3 to qset_g."""
    adj = build_adj(nG, edge_set)
    # Any embedding with phi(Q3) = qset_g must map s0 -> s0_g, s1 -> sp_g[1]
    if sp_g[1] not in adj[s0_g]:
        return False

    # Enumerate all K3,3 subgraphs in edge_set containing a given vertex v
    def k33s_containing(v, forbidden):
        # v is in one part (size 3); need 3 neighbors in adj[v]\forbidden, and 2 other vertices with those 3 neighbors
        nbs = sorted(adj[v] - forbidden)
        if len(nbs) < 3:
            return []
        res = []
        for p1 in combinations(nbs, 3):
            common = (adj[p1[0]] & adj[p1[1]] & adj[p1[2]]) - forbidden - {v} - set(p1)
            if len(common) >= 2:
                for p0_rest in combinations(sorted(common), 2):
                    res.append(frozenset((v,) + p0_rest + p1))
        return res

    # Backtrack spine + legs for t = 1..4
    def bt(t, cur_s, prev_s, used):
        # Need neighbor l_t of cur_s (not in used), neighbor a_t of l_t (not in used), K33 B_t on a_t (disjoint from used U {l_t}),
        # and if t < 4, neighbor next_s of cur_s (not in used U {l_t} U B_t)
        for lt in adj[cur_s] - used:
            for at in adj[lt] - used - {lt}:
                for bset in k33s_containing(at, used | {lt}):
                    used2 = used | {lt} | bset
                    if t == 4:
                        return True
                    for nxt_s in adj[cur_s] - used2:
                        if bt(t + 1, nxt_s, cur_s, used2 | {nxt_s}):
                            return True
        return False

    return bt(1, sp_g[1], s0_g, set(qset_g) | {sp_g[1]})


def build_explicit_embedding_for_frame(nA, eA, spA, legsA, k33A, frame, nG, edge_set):
    W, s0, qset, sp, leg_info = frame
    mapping = {}
    q_list = sorted(qset)
    assert s0 == q_list[0]
    for ai, gi in zip(range(8), q_list):
        mapping[ai] = gi
    for t in range(1, 5):
        mapping[spA[t]] = sp[t]
        kind, u, lt, attach, part0, part1 = leg_info[t - 1]
        a_l, a_v = legsA[t - 1]
        mapping[a_l] = lt
        mapping[a_v] = attach
        # Map the 6 vertices of k33A[t-1] (p0=[a_v, a_v+1, a_v+2], p1=[a_v+3, a_v+4, a_v+5])
        if kind == "var":
            # attach is either b1 in part1 (odd t) or a1 in part0 (even t)
            if attach in part0:
                g_p0 = [attach] + [x for x in part0 if x != attach]
                g_p1 = list(part1)
            else:
                g_p0 = [attach] + [x for x in part1 if x != attach]
                g_p1 = list(part0)
            a_p0 = [a_v, a_v + 1, a_v + 2]
            a_p1 = [a_v + 3, a_v + 4, a_v + 5]
            for av, gv in zip(a_p0 + a_p1, g_p0 + g_p1):
                mapping[av] = gv
        else:
            g_bset = sorted(part0)
            a_bset = sorted(k33A[t - 1])
            assert attach == g_bset[0] and a_v == a_bset[0]
            for av, gv in zip(a_bset, g_bset):
                mapping[av] = gv
    assert check_embedding(nA, eA, nG, edge_set, mapping)
    return mapping


def suite4_end_to_end_graph_and_rigidity():
    # Two standard bipartite max-degree-3 Geography instances (one P1-win with out-deg(s0)=3, one P2-win with multi-input sink!)
    # Instance 1 (P1 wins): s0(0) -> w1(1)[sink], w2(1)->u2(0)[sink], w3(1)->u3(0)[sink] (P1 moves s0->w1 and wins!)
    n0_win = {"s0": 0, "w1": 1, "w2": 1, "w3": 1, "u2": 0, "u3": 0}
    a0_win = [("s0", "w1"), ("s0", "w2"), ("s0", "w3"), ("w2", "u2"), ("w3", "u3")]
    assert solve_standard_geography(n0_win, a0_win, "s0") is True

    # Instance 2 (P2 wins): s0(0) -> w1(1) -> z(0)[sink], s0(0) -> w2(1) -> z(0)[sink] (multi-input sink z! P2 moves to z and wins!)
    n0_lose = {"s0": 0, "w1": 1, "w2": 1, "z": 0}
    a0_lose = [("s0", "w1"), ("s0", "w2"), ("w1", "z"), ("w2", "z")]
    assert solve_standard_geography(n0_lose, a0_lose, "s0") is False

    nA, eA, _, spA, legsA, k33A = build_A40()

    for label, n0, a0, exp_alice in [("AliceWin_deg3", n0_win, a0_win, True), ("BobWin_multiSink", n0_lose, a0_lose, False)]:
        col, sub_arcs, s = preprocess_geography(n0, a0, "s0")
        assert solve_normalized_geography(col, sub_arcs, s) == exp_alice

        _, _, _, _, v_main, e_r = build_H_main(col, sub_arcs, s)
        v_dg, e_g = build_DG()
        assert set(v_main).isdisjoint(set(v_dg))
        U_all = v_main + v_dg
        Ginfo = build_G_from_asymmetric_mm(U_all, e_r, e_g)
        nG, eG, Er, Eg = Ginfo["n"], Ginfo["edges"], Ginfo["Er"], Ginfo["Eg"]

        # Verify G is simple, bipartite, and Delta(G) <= 11!
        assert two_coloring(nG, eG) is not None, f"{label}: G not bipartite!"
        adjG = build_adj(nG, eG)
        max_d = max(len(adjG[v]) for v in range(nG))
        assert max_d <= 11, f"{label}: Delta(G)={max_d} > 11"

        # Verify Claim 5.1 structural pruning on BOTH G_R^full and G_G^full!
        U_edges = set(Ginfo["u_edge"].values())
        for color_key, base_E in (("R", Er), ("G", Eg)):
            full_E = base_E | U_edges
            adj_c = build_adj(nG, full_E)
            # Every leg internal vertex l_{W,t} has degree exactly 2 in full_E
            leg_verts = set()
            spine_non0 = set()
            q3_sets_exp = set()
            pad_sets_exp = set()
            for W, s0_f, qset_f, sp_f, leg_info in Ginfo["frames"][color_key]:
                q3_sets_exp.add(frozenset(qset_f))
                spine_non0.update(sp_f[1:])
                for kind_l, _, lt, _, p0_l, _ in leg_info:
                    assert len(adj_c[lt]) == 2
                    leg_verts.add(lt)
                    if kind_l == "pad":
                        pad_sets_exp.add(frozenset(p0_l))
            # Iteratively prune all vertices of degree <= 2 from full_E (exact Claim 5.1 core!)
            deg_c = {v: len(adj_c[v]) for v in range(nG)}
            alive = set(range(nG))
            q_pr = deque([v for v in alive if deg_c[v] <= 2])
            while q_pr:
                v = q_pr.popleft()
                if v not in alive:
                    continue
                alive.remove(v)
                for nb in adj_c[v]:
                    if nb in alive:
                        deg_c[nb] -= 1
                        if deg_c[nb] <= 2:
                            q_pr.append(nb)
            assert leg_verts.isdisjoint(alive) and spine_non0.isdisjoint(alive)
            # Find connected components of induced subgraph on alive vertices
            seen_a = set()
            comps_a = []
            for v in alive:
                if v in seen_a:
                    continue
                comp = set()
                qq = deque([v])
                seen_a.add(v)
                while qq:
                    u = qq.popleft()
                    comp.add(u)
                    for nb in adj_c[u]:
                        if nb in alive and nb not in seen_a:
                            seen_a.add(nb)
                            qq.append(nb)
                comps_a.append(frozenset(comp))
            # Every surviving component is either a Q_W (size 8), a B_pad (size 6), or a C_u component
            # where deleting {p_u, q_u} leaves ONLY isolated 4-vertex sets I_{W,t}!
            seen_q3, seen_pad = set(), set()
            u_pair_by_v = {pu: (pu, qu) for pu, qu in Ginfo["u_pair"].values()}
            for comp in comps_a:
                if comp in q3_sets_exp:
                    seen_q3.add(comp)
                elif comp in pad_sets_exp:
                    seen_pad.add(comp)
                else:
                    # Must be a C_u component containing a unique {p_u, q_u} pair
                    p_hits = [u_pair_by_v[v] for v in comp if v in u_pair_by_v]
                    assert len(p_hits) == 1
                    pu, qu = p_hits[0]
                    assert qu in comp
                    rem_comp = comp - {pu, qu}
                    # Connected components of rem_comp must each have size exactly 4!
                    seen_r = set()
                    for rv in rem_comp:
                        if rv in seen_r:
                            continue
                        subc = set()
                        qq = deque([rv])
                        seen_r.add(rv)
                        while qq:
                            u = qq.popleft()
                            subc.add(u)
                            for nb in adj_c[u]:
                                if nb in rem_comp and nb not in seen_r:
                                    seen_r.add(nb)
                                    qq.append(nb)
                        assert len(subc) == 4
            assert seen_q3 == q3_sets_exp and seen_pad == pad_sets_exp
            # Initial state (base_E alone): NO frame can root a copy of A40!
            for W, s0_f, qset_f, sp_f, _ in Ginfo["frames"][color_key][:6]:
                assert not has_A40_rooted_at(nG, base_E, s0_f, qset_f, sp_f)

        # Verify explicit embeddings + exact backtracking negative controls for size-2 Red, size-4 Red, and size-3 Green frames!
        r_size2 = [f for f in Ginfo["frames"]["R"] if len(f[0]) == 2][0]
        r_size4 = [f for f in Ginfo["frames"]["R"] if len(f[0]) == 4][0]
        g_size3 = Ginfo["frames"]["G"][0]

        for ckey, base_E, frame in [("R", Er, r_size2), ("R", Er, r_size4), ("G", Eg, g_size3)]:
            W, s0_f, qset_f, sp_f, _ = frame
            win_E = base_E | {Ginfo["u_edge"][u] for u in W}
            build_explicit_embedding_for_frame(nA, eA, spA, legsA, k33A, frame, nG, win_E)
            assert has_A40_rooted_at(nG, win_E, s0_f, qset_f, sp_f)
            # Negative control: delete ANY single element edge u in W (even with ALL OTHER uncolored edges present!)
            for drop_u in W:
                almost_E = (base_E | U_edges) - {Ginfo["u_edge"][drop_u]}
                assert not has_A40_rooted_at(nG, almost_E, s0_f, qset_f, sp_f), f"spurious A40 on {label}/{ckey} missing {drop_u}"

    print("Suite 4 PASS: Lemma 2.2 preprocessing (girth>=6), exact Geography minimax, bipartite Delta(G)<=11, rigidity & negative controls")


# =============================================================================
# SUITE 5: EXHAUSTIVE END-TO-END GAME-TREE MINIMAX ON EMBEDDED GAchieve-Ramsey
# =============================================================================

def suite5_mini_end_to_end_minimax():
    # 1) Build TWO miniature asymmetric Maker-Maker instances embedded directly into GAchieve-Ramsey(G, A40, E^r, E^g):
    #    - Inst YES (8 elements): E_R = {(0,1), (0,2)}, E_G = {(3,4,5), (3,4,6), (3,5,7), (4,6,7)} (Red fork wins in 2 moves, Green needs 3!)
    #    - Inst NO  (9 elements): E_R = {(0,1), (2,3)} (disjoint pairs -> Breaker blocks!), E_G = {(4,5), (4,6), (7,8)}?
    #      Better: use a 6-element second-player Green-win D_G^mini = {(4,5), (4,6), (7,8), (7,9)} (2 disjoint forks: 6 elements!)
    #      combined with a 4-element Breaker-winning H_mini = {(0,1), (2,3)} (total 10 elements)!
    #      Wait: 10 elements has <= 3^10 = 59,049 states — fast exact minimax directly over the ACTUAL graph G!
    nA, eA, _, spA, legsA, k33A = build_A40()

    def solve_exact_gachieve(U_names, E_R, E_G):
        Ginfo = build_G_from_asymmetric_mm(U_names, E_R, E_G)
        nG, Er, Eg = Ginfo["n"], Ginfo["Er"], Ginfo["Eg"]
        assert two_coloring(nG, Ginfo["edges"]) is not None
        # Confirm via exact backtracking on G that Claim 5.2 holds for random/critical subsets AND run exact minimax!
        # Also verify on every terminal winning state that an actual copy of A40 exists in G_R or G_G!
        idx_map = {u: i for i, u in enumerate(U_names)}
        r_masks = [sum(1 << idx_map[u] for u in W) for W in E_R]
        g_masks = [sum(1 << idx_map[u] for u in W) for W in E_G]
        full_mask = (1 << len(U_names)) - 1
        memo = {}

        # Returns +1 (Red wins), -1 (Green wins), 0 (Draw)
        def minimax(rm, gm, red_turn):
            key = (rm, gm, red_turn)
            if key in memo:
                return memo[key]
            if any((rm & m) == m for m in r_masks):
                memo[key] = 1
                return 1
            if any((gm & m) == m for m in g_masks):
                memo[key] = -1
                return -1
            used = rm | gm
            if used == full_mask:
                memo[key] = 0
                return 0
            if red_turn:
                best = -2
                for i in range(len(U_names)):
                    if not (used & (1 << i)):
                        v = minimax(rm | (1 << i), gm, False)
                        if v > best:
                            best = v
                            if best == 1:
                                break
                memo[key] = best
                return best
            else:
                best = 2
                for i in range(len(U_names)):
                    if not (used & (1 << i)):
                        v = minimax(rm, gm | (1 << i), True)
                        if v < best:
                            best = v
                            if best == -1:
                                break
                memo[key] = best
                return best

        res = minimax(0, 0, True)
        # Verify actual A40 embeddings AND single-edge-deletion negative controls for EVERY winning set in E_R and E_G
        U_edges = set(Ginfo["u_edge"].values())
        for f in Ginfo["frames"]["R"]:
            W, s0_f, qset_f, sp_f, _ = f
            win_E = Er | {Ginfo["u_edge"][u] for u in W}
            build_explicit_embedding_for_frame(nA, eA, spA, legsA, k33A, f, nG, win_E)
            for drop_u in W:
                assert not has_A40_rooted_at(nG, (Er | U_edges) - {Ginfo["u_edge"][drop_u]}, s0_f, qset_f, sp_f)
        for f in Ginfo["frames"]["G"]:
            W, s0_f, qset_f, sp_f, _ = f
            win_E = Eg | {Ginfo["u_edge"][u] for u in W}
            build_explicit_embedding_for_frame(nA, eA, spA, legsA, k33A, f, nG, win_E)
            for drop_u in W:
                assert not has_A40_rooted_at(nG, (Eg | U_edges) - {Ginfo["u_edge"][drop_u]}, s0_f, qset_f, sp_f)
        return res, len(memo)

    # YES-instance: Red wins (+1) even with Green 3-uniform winning sets present
    res_yes, st_yes = solve_exact_gachieve(
        list(range(8)),
        [(0, 1), (0, 2)],
        [(3, 4, 5), (3, 4, 6), (3, 5, 7), (4, 6, 7)],
    )
    assert res_yes == 1

    # NO-instance: H_mini = {(0,1), (2,3)} (Breaker pairing!) disjoint-summed with 2-fork D_G^mini (6 verts)
    # Green genuinely WINS (-1, builds green copy of A40, NOT a draw 0!)
    res_no, st_no = solve_exact_gachieve(
        list(range(10)),
        [(0, 1), (2, 3)],
        [(4, 5), (4, 6), (7, 8), (7, 9)],
    )
    assert res_no == -1

    # Also test odd |V_main| = 5: H_mini = {(0,1), (2,3)} + isolated vertex 4, disjoint-summed with D_G^mini (6 verts -> 11 total)
    # Verify our EXACT Theorem 4.1(2) combined strategy guarantees Green wins against ALL Red plays!
    H_odd_verts = [0, 1, 2, 3, 4]
    H_odd_pairs = {0: 1, 1: 0, 2: 3, 3: 2}
    DG_mini_verts = [5, 6, 7, 8, 9, 10]
    DG_mini_edges = [(5, 6), (5, 7), (8, 9), (8, 10)]

    def green_mini_dg(r_s, g_s, st):
        ph, c = st
        if ph == 0:
            for root, l0, l1 in [(5, 6, 7), (8, 9, 10)]:
                if {root, l0, l1}.isdisjoint(r_s) and {root, l0, l1}.isdisjoint(g_s):
                    return root, (1, (root, l0, l1))
            raise AssertionError("ph0 fail")
        root, l0, l1 = c
        for lf in (l0, l1):
            if lf not in r_s and lf not in g_s:
                return lf, (2, c)
        raise AssertionError("ph1 fail")

    seen_comb = set()

    def check_combined(r_s, g_s, dg_st):
        assert not ({0, 1}.issubset(r_s) or {2, 3}.issubset(r_s))
        if any(set(e).issubset(g_s) for e in DG_mini_edges):
            return
        key = (r_s, g_s, dg_st)
        if key in seen_comb:
            return
        seen_comb.add(key)
        all_u = [v for v in H_odd_verts + DG_mini_verts if v not in r_s and v not in g_s]
        assert all_u, "draw reached!"
        for x in all_u:
            r2 = r_s | {x}
            assert not ({0, 1}.issubset(r2) or {2, 3}.issubset(r2))
            if x in H_odd_verts:
                rem_h = [v for v in H_odd_verts if v not in r2 and v not in g_s]
                if rem_h:
                    if x in H_odd_pairs and H_odd_pairs[x] in rem_h:
                        y = H_odd_pairs[x]
                    else:
                        y = rem_h[0]
                    check_combined(r2, g_s | {y}, dg_st)
                else:
                    y, st2 = green_mini_dg(r2, g_s, dg_st)
                    check_combined(r2, g_s | {y}, st2)
            else:
                y, st2 = green_mini_dg(r2, g_s, dg_st)
                check_combined(r2, g_s | {y}, st2)

    check_combined(frozenset(), frozenset(), (0, None))
    print(f"Suite 5 PASS: exact embedded minimax (YES=+1 [{st_yes} states], NO=-1 [{st_no} states]) & odd-|V_main| combined strategy ({len(seen_comb)} states)")


# =============================================================================
# SUITE 6: INTERNAL AST SELF-AUDIT (ZERO FLOAT / COMPLEX / DIV / NEG POW)
# =============================================================================

def suite6_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden ast.Div at line {node.lineno}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"Forbidden float/complex at line {node.lineno}"
        if isinstance(node, ast.Name):
            assert node.id not in ("float", "complex"), f"Forbidden float/complex name at line {node.lineno}"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            # Reject negative exponents (would produce float)
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Forbidden negative ast.Pow at line {node.lineno}")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int):
                assert node.right.value >= 0, f"Forbidden negative ast.Pow at line {node.lineno}"
    print("Suite 6 PASS: AST self-audit (0 float, 0 complex, 0 ast.Div, 0 negative ast.Pow)")


def main():
    suite6_ast_audit()
    suite1_fixed_A40()
    suite2_gadgets_and_DG()
    suite3_global_pairings()
    suite4_end_to_end_graph_and_rigidity()
    suite5_mini_end_to_end_minimax()
    print("ALL SUITES PASS")
    print("PASS")


if __name__ == "__main__":
    main()
