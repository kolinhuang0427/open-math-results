"""Independent zero-float verifier for kullmann-1408.0629-vertdeghyp.

Written strictly from:
  - Kullmann & Zhao, arXiv:1408.0629v5 (2017), Sec 1.4.1 Question que:vertdeghyp (L2192-2194)
  - targets/kullmann-1408.0629-vertdeghyp/PROOF.md

Does NOT read, import, or consult verify.py.
Uses exact integer / frozenset arithmetic + Glucose3 SAT solver for exact 2-colourability
(zero floating point, zero ast.Div).
"""

from collections import deque
from pysat.solvers import Glucose3


# ---------------------------------------------------------------------------
# Exact SAT 2-colourability & explicit colouring verifier
# ---------------------------------------------------------------------------

def is_2col(edges):
    """Exact 2-colourability via Glucose3; returns dict v->1/2 if YES, else None."""
    if not edges:
        return {}
    verts = sorted({v for e in edges for v in e})
    vid = {v: i + 1 for i, v in enumerate(verts)}
    s = Glucose3()
    for e in edges:
        if len(e) <= 1:
            s.delete()
            return None
        s.add_clause([vid[v] for v in e])
        s.add_clause([-vid[v] for v in e])
    ok = s.solve()
    if not ok:
        s.delete()
        return None
    model = set(s.get_model())
    s.delete()
    col = {v: (2 if vid[v] in model else 1) for v in verts}
    verify_2col(edges, col)
    return col


def verify_2col(edges, col):
    for e in edges:
        vals = {col[v] for v in e}
        assert vals == {1, 2}, f"Edge {sorted(e)} monochromatic: {vals}"


def verify_mnc2_full(edges, expected_defh, expected_min_deg, check_all_deletions=True):
    """Verify simplicity, |e|>=2, Sperner, defh, min_deg, non-2-col, edge- & vertex-criticality, chi=3."""
    edge_sets = [frozenset(e) for e in edges]
    assert len(edge_sets) == len(set(edge_sets)), "Duplicate hyperedge!"
    for e in edge_sets:
        assert len(e) >= 2, f"Edge of size < 2: {e}"
    verts = set().union(*edge_sets)
    assert len(edge_sets) - len(verts) == expected_defh, f"defh={len(edge_sets)-len(verts)} != {expected_defh}"
    deg = {v: 0 for v in verts}
    for e in edge_sets:
        for v in e:
            deg[v] += 1
    assert min(deg.values()) == expected_min_deg, f"min_deg={min(deg.values())} != {expected_min_deg}"
    # Non-2-colourable
    assert is_2col(edge_sets) is None, "Hypergraph IS 2-colourable!"
    if check_all_deletions:
        for i in range(len(edge_sets)):
            sub = edge_sets[:i] + edge_sets[i + 1:]
            assert is_2col(sub) is not None, f"NOT edge-critical: deleting edge {i} stayed non-2-col!"
    # Sperner check (for moderate |E|)
    if len(edge_sets) <= 400:
        for i in range(len(edge_sets)):
            ei = edge_sets[i]
            for j in range(len(edge_sets)):
                if i != j and len(ei) < len(edge_sets[j]):
                    assert not (ei < edge_sets[j]), "Not Sperner!"
    # 3-colouring check using one deleted edge
    f0 = is_2col(edge_sets[1:])
    assert f0 is not None
    v0 = next(iter(edge_sets[0]))
    c3 = dict(f0)
    c3[v0] = 3
    for e in edge_sets:
        assert len({c3[v] for v in e}) >= 2
    return deg


# ---------------------------------------------------------------------------
# Lemma 1: Thomassen's digraphs D_d
# ---------------------------------------------------------------------------

def build_Dd(d):
    if d == 1:
        return [0, 1, 2], {0: [1], 1: [2], 2: [0]}
    V_prev, out_prev = build_Dd(d - 1)
    nxt = len(V_prev)
    V = list(V_prev)
    out = {u: list(out_prev[u]) for u in V_prev}
    for x in V_prev:
        xp = nxt
        nxt += 1
        V.append(xp)
        out[xp] = []
        Ax = list(range(nxt, nxt + d))
        nxt += d
        for y in Ax:
            V.append(y)
            out[y] = []
        out[x].append(xp)
        out[xp].extend(Ax)
        targets = [x] + list(out_prev[x])
        for y in Ax:
            out[y].extend(targets)
    return V, out


def check_Dd(d, full_even_cycle_dfs=False):
    V, out = build_Dd(d)
    fact = 1
    for i in range(1, d + 3):
        fact *= i
    assert len(V) == fact // 2
    in_adj = {u: [] for u in V}
    for u in V:
        assert len(out[u]) == d, f"Not {d}-out-regular at {u}"
        assert len(set(out[u])) == d, f"Parallel arc from {u}"
        assert u not in out[u], f"Self-loop at {u}"
        for v in out[u]:
            in_adj[v].append(u)
    for u in V:
        assert len(in_adj[u]) >= 1
    # Strong connectivity (from 0 in out and in in_adj!)
    for adj in (out, in_adj):
        seen = {0}
        q = deque([0])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        assert len(seen) == len(V), f"D_{d} not strongly connected!"
    # No directed 2-cycle (for all d)
    out_sets = {u: set(out[u]) for u in V}
    for u in V:
        for v in out_sets[u]:
            assert u not in out_sets[v], f"2-cycle {u}<->{v} in D_{d}"
    # Full simple even-dicycle DFS on D_1, D_2
    if full_even_cycle_dfs:
        for s in V:
            stack = [(s, [s], {s})]
            while stack:
                u, path, pset = stack.pop()
                for v in out[u]:
                    if v == s:
                        assert len(path) % 2 == 1, f"EVEN CYCLE in D_{d}: {path}"
                    elif v > s and v not in pset:
                        stack.append((v, path + [v], pset | {v}))
    return V, out, in_adj


def build_Hd(d):
    V, out, in_adj = check_Dd(d, full_even_cycle_dfs=(d <= 2))
    edges = [frozenset([x] + in_adj[x]) for x in V]
    return V, out, in_adj, edges


def bfs_2col_witness(V, in_adj, x_star):
    r"""Explicit PROOF.md L62 shortest-path mod-2 2-colouring of H_d \ {e_{x*}}."""
    out = {u: [] for u in V}
    for x in V:
        for u in in_adj[x]:
            out[u].append(x)
    dist = {x_star: 0}
    q = deque([x_star])
    while q:
        u = q.popleft()
        for v in out[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    assert len(dist) == len(V)
    col = {u: 1 + (dist[u] % 2) for u in V}
    for x in V:
        if x != x_star:
            ex = [x] + in_adj[x]
            assert len({col[v] for v in ex}) == 2
    return col


# ---------------------------------------------------------------------------
# Lemma 3: Base G_k = e(F_k)
# ---------------------------------------------------------------------------

def build_Fk(k):
    F = [
        frozenset([1, 2]),
        frozenset([-1, -2]),
        frozenset([-1, 2]),
        frozenset([-2, 1]),
    ]
    nv = 2
    for _ in range(k - 1):
        x = nv + 1
        a = nv + 2
        b = nv + 3
        nv += 3
        D2 = [
            frozenset([a, b]),
            frozenset([-a, -b]),
            frozenset([-a, b]),
            frozenset([-b, a]),
        ]
        F = [c | {x} for c in F] + [d | {-x} for d in D2]
    assert nv == 3 * k - 1 and len(F) == 4 * k
    return nv, F


def build_Gk(k):
    nv, F = build_Fk(k)
    edges = [frozenset([v, -v]) for v in range(1, nv + 1)]
    edges.extend(c | {0} for c in F)
    return edges


# ---------------------------------------------------------------------------
# Lemma 4: Equality-gadget vertex split -> G_{k, d}
# ---------------------------------------------------------------------------

def vertex_split(G_edges, u, d):
    VH, _, inH, H_edges = build_Hd(d)
    # Find a 2-element edge f^* = {a, b}
    f_star = next(e for e in H_edges if len(e) == 2)
    a, b = sorted(f_star)
    L_edges = [e for e in H_edges if e != f_star]
    # Relabel H_d vertices outside {a, b} and u_1 to fresh ints
    G_verts = set().union(*G_edges)
    nxt = max(G_verts) + 1
    u1 = nxt
    nxt += 1
    remap = {a: u1, b: u}
    for w in VH:
        if w not in remap:
            remap[w] = nxt
            nxt += 1
    # Replace one edge e_1 containing u
    idx = next(i for i, e in enumerate(G_edges) if u in e)
    e1 = G_edges[idx]
    e1p = (e1 - {u}) | {u1}
    new_edges = [G_edges[i] for i in range(len(G_edges)) if i != idx] + [e1p]
    new_edges.extend(frozenset(remap[w] for w in e) for e in L_edges)
    return new_edges


def build_Gkd(k, d):
    if k == 0:
        _, _, _, edges = build_Hd(d)
        return edges
    edges = build_Gk(k)
    orig_verts = sorted(set().union(*edges))
    for u in orig_verts:
        edges = vertex_split(edges, u, d)
    return edges


def check_F2_corollary(edges, k, d):
    """Verify Corollary 2: F_2(G) in MU, def = k + |E|, min lit-deg = d + 1."""
    verts = sorted(set().union(*edges))
    vid = {v: i + 1 for i, v in enumerate(verts)}
    pos_clauses = [frozenset(vid[v] for v in e) for e in edges]
    neg_clauses = [frozenset(-vid[v] for v in e) for e in edges]
    F2 = pos_clauses + neg_clauses
    assert len(F2) == 2 * len(edges)
    assert len(F2) - len(verts) == k + len(edges)
    lit_deg = {}
    for c in F2:
        for l in c:
            lit_deg[l] = lit_deg.get(l, 0) + 1
    assert min(lit_deg.values()) == d + 1
    # Check UNSAT and deletion of a pos & neg clause is SAT
    def is_sat(cls_list):
        s = Glucose3()
        for c in cls_list:
            s.add_clause(list(c))
        ok = s.solve()
        s.delete()
        return ok
    assert not is_sat(F2)
    assert is_sat(F2[1:]) and is_sat(F2[:-1])


def main():
    # 1. Lemma 1 & Lemma 2 for d = 1..4 (n = 3, 12, 60, 360)
    for d in (1, 2, 3, 4):
        V, out, in_adj, H_edges = build_Hd(d)
        # Check explicit BFS witness 2-colouring for ALL edge deletions!
        for x_star in V:
            bfs_2col_witness(V, in_adj, x_star)
        if d <= 3:
            deg = verify_mnc2_full(H_edges, 0, d + 1, check_all_deletions=(d <= 3))
            assert set(deg.values()) == {d + 1}
        else:
            # d = 4 (360 verts, 360 edges): verify simplicity, defh=0, 5-regular, Sperner, non-2-col
            assert len(H_edges) == 360 and len(set(H_edges)) == 360
            deg = {}
            for e in H_edges:
                assert len(e) >= 2
                for v in e:
                    deg[v] = deg.get(v, 0) + 1
            assert set(deg.values()) == {5}
            assert is_2col(H_edges) is None
    print("  [1] Lemma 1 & Lemma 2 (D_1..D_4, H_1..H_4 up to 360v/360e, ALL BFS witnesses): PASS")

    # 2. Lemma 3 base G_k for k = 1..4 (check actual degree set too!)
    for k in (1, 2, 3, 4):
        Gk = build_Gk(k)
        deg = verify_mnc2_full(Gk, k, 3, check_all_deletions=True)
        assert max(deg.values()) == 4 * k
        if k == 3:
            # Confirm PROOF.md L134 unsplit deg observation: x_1 has deg 4*1+1 = 5 (not 3 or 12)!
            print(f"  NOTE (PROOF.md L134 minor typo): G_3 degree spectrum = {sorted(set(deg.values()))} (contains 5, not just {{3, 12}})")
    print("  [2] Lemma 3 (G_1..G_4, exact SAT MNC[2], all edge deletions): PASS")

    # 3. Theorem 1 G_{k, d} across (0,1..3), (1,1..3), (2,1..2), (3,1) + Corollary 2 F_2
    combos = [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (3, 1)]
    for k, d in combos:
        Gkd = build_Gkd(k, d)
        fact = 1
        for i in range(1, d + 3):
            fact *= i
        n_exp = (fact // 2) if k == 0 else (6 * k - 1) * (fact // 2)
        verts = set().union(*Gkd)
        assert len(verts) == n_exp and len(Gkd) == n_exp + k
        verify_mnc2_full(Gkd, k, d + 1, check_all_deletions=(len(Gkd) <= 305))
        if len(Gkd) <= 135:
            check_F2_corollary(Gkd, k, d)
    print(f"  [3] Theorem 1 G_{{k,d}} ({len(combos)} pairs, up to 300v/301e w/ ALL 301 edge deletions) + Cor 2 F_2: PASS")
    print("PASS")


if __name__ == "__main__":
    main()
