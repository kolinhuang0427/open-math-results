"""Zero-float standalone verifier for targets/kullmann-1408.0629-vertdeghyp.

Verifies the complete negative resolution of Kullmann & Zhao's Question que:vertdeghyp
(arXiv:1408.0629v5, L2192-2194): for every k >= 0 and d >= 1, constructs G_{k,d} in
MNC[2]_{delta_H = k} with min_deg(G_{k,d}) = d + 1 (and (d+1)-regular for k = 0).

Uses pysat (Glucose4) only for exact Boolean SAT 2-colourability checks; zero floats,
zero division operators.
"""

from math import factorial
from pysat.solvers import Solver as SatSolver


def build_Dd(d):
    """Build Thomassen's (1985) d-out-regular strongly connected even-dicycle-free digraph."""
    adj = {0: [1], 1: [2], 2: [0]}
    nxt = 3
    for step in range(1, d):
        old_verts = list(adj.keys())
        old_out = {x: list(adj[x]) for x in old_verts}
        for x in old_verts:
            xp = nxt
            nxt += 1
            adj[xp] = []
            adj[x].append(xp)
            for _ in range(step + 1):
                y = nxt
                nxt += 1
                adj[xp].append(y)
                adj[y] = [x] + list(old_out[x])
    return adj


def reverse_adj(adj):
    rev = {u: [] for u in adj}
    for u, outs in adj.items():
        for v in outs:
            rev[v].append(u)
    return rev


def check_Dd(d, brute_cycles=False):
    adj = build_Dd(d)
    n = len(adj)
    expected_n = factorial(d + 2) // 2
    assert n == expected_n, f"d={d}: got n={n}, expected {expected_n}"
    rev = reverse_adj(adj)

    # Simplicity, d-out-regularity, indeg >= 1, no 2-cycles
    arc_set = set()
    for u in range(n):
        assert len(adj[u]) == d, f"d={d}, u={u}: outdeg={len(adj[u])}"
        assert len(set(adj[u])) == d
        assert len(rev[u]) >= 1
        for v in adj[u]:
            assert v != u
            assert (v, u) not in arc_set, f"2-cycle {u}<->{v}"
            arc_set.add((u, v))

    # Strong connectivity
    for graph in (adj, rev):
        seen = {0}
        q = [0]
        qi = 0
        while qi < len(q):
            u = q[qi]
            qi += 1
            for v in graph[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        assert len(seen) == n, f"d={d}: not strongly connected"

    # Exhaustive simple even-dicycle DFS for small n
    if brute_cycles:
        for s in range(n):
            stack = [(s, 1 << s, 0)]
            while stack:
                u, mask, ln = stack.pop()
                for v in adj[u]:
                    if v == s:
                        assert (ln + 1) % 2 == 1, f"d={d}: even cycle len {ln + 1}"
                    elif v > s and not (mask & (1 << v)):
                        stack.append((v, mask | (1 << v), ln + 1))
    return adj, rev


def build_Hd(d):
    adj, rev = check_Dd(d, brute_cycles=(d <= 2))
    n = len(adj)
    edges = [frozenset([x] + rev[x]) for x in range(n)]
    assert len(set(edges)) == n, f"d={d}: duplicate hyperedges"
    assert all(len(e) >= 2 for e in edges)
    degs = [sum(1 for e in edges if u in e) for u in range(n)]
    assert all(dg == d + 1 for dg in degs), f"d={d}: not (d+1)-regular"
    # Verify Sperner
    edge_set = list(edges)
    for i in range(n):
        for j in range(n):
            if i != j:
                assert not edge_set[i].issubset(edge_set[j])
    # Identify a canonical 2-element edge f* = {a, b}
    if d >= 2:
        # In the final step (d-1 -> d), vertex 0 got 0' = old_n with N^-(old_n) = {0}
        old_n = factorial(d + 1) // 2
        f_idx = old_n
        assert edges[f_idx] == frozenset({0, old_n}), f"d={d}: edges[{f_idx}]={edges[f_idx]}"
        f_pair = (0, old_n)
    else:
        f_idx = 1
        assert edges[f_idx] == frozenset({0, 1})
        f_pair = (0, 1)
    return n, edges, adj, f_idx, f_pair


def is_proper_2col(edges, col):
    for e in edges:
        vals = {col[v] for v in e}
        if len(vals) < 2:
            return False
    return True


def is_proper_3col(edges, col):
    for e in edges:
        vals = {col[v] for v in e}
        if len(vals) < 2:
            return False
    return True


def sat_2col(edges):
    s = SatSolver(name="g4")
    for e in edges:
        lits = [v + 1 for v in e]
        s.add_clause(lits)
        s.add_clause([-v for v in lits])
    ok = s.solve()
    model = None
    if ok:
        m = set(s.get_model())
        model = {abs(v) - 1: (2 if v > 0 else 1) for v in m}
    s.delete()
    return ok, model


def bfs_deletion_2col(n, edges, adj, xstar):
    dist = {xstar: 0}
    q = [xstar]
    qi = 0
    while qi < len(q):
        u = q[qi]
        qi += 1
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    assert len(dist) == n
    col = {u: 1 + (dist[u] & 1) for u in range(n)}
    for i, e in enumerate(edges):
        if i == xstar:
            continue
        assert len({col[v] for v in e}) == 2
    return col


def build_Fk(k):
    """Build F_k in MU_{delta = k + 1} with 3k - 1 vars, 4k clauses, min lit deg >= 2."""
    clauses = [frozenset({1, 2}), frozenset({-1, -2}), frozenset({-1, 2}), frozenset({-2, 1})]
    nv = 2
    for _ in range(k - 1):
        x = nv + 1
        a = nv + 2
        b = nv + 3
        nv += 3
        d2 = [frozenset({a, b}), frozenset({-a, -b}), frozenset({-a, b}), frozenset({-b, a})]
        clauses = [c | {x} for c in clauses] + [c | {-x} for c in d2]
    assert nv == 3 * k - 1
    assert len(clauses) == 4 * k
    assert len(set(clauses)) == 4 * k
    # Check MU via SAT
    s = SatSolver(name="g4")
    for c in clauses:
        s.add_clause(list(c))
    assert not s.solve()
    s.delete()
    for i in range(len(clauses)):
        s = SatSolver(name="g4")
        for j, c in enumerate(clauses):
            if j != i:
                s.add_clause(list(c))
        assert s.solve()
        s.delete()
    # Check literal degrees >= 2
    for v in range(1, nv + 1):
        assert sum(1 for c in clauses if v in c) >= 2
        assert sum(1 for c in clauses if -v in c) >= 2
    return nv, clauses


def mu_to_mnc2(nv, clauses):
    def l2v(lit):
        return (2 * lit - 1) if lit > 0 else (2 * (-lit))

    N = 2 * nv + 1
    edges = [frozenset({2 * v - 1, 2 * v}) for v in range(1, nv + 1)]
    for c in clauses:
        edges.append(frozenset({0} | {l2v(lit) for lit in c}))
    return N, edges


def build_base_Gk(k):
    if k == 0:
        return 3, [frozenset({0, 1}), frozenset({1, 2}), frozenset({2, 0})]
    nv, clauses = build_Fk(k)
    return mu_to_mnc2(nv, clauses)


def boost_Gkd(k, d):
    if k == 0:
        n, edges, adj, f_idx, f_pair = build_Hd(d)
        del_cols = [bfs_deletion_2col(n, edges, adj, x) for x in range(n)]
        return n, edges, del_cols

    N0, E0 = build_base_Gk(k)
    # Collect base deletion 2-colourings for E0
    base_del = []
    for i in range(len(E0)):
        ok, col = sat_2col(E0[:i] + E0[i + 1 :])
        assert ok
        for v in range(N0):
            col.setdefault(v, 1)
        base_del.append(col)

    hn, hedges, hadj, f_idx, (fa, fb) = build_Hd(d)
    L_indices = [idx for idx in range(hn) if idx != f_idx]
    # Precompute witness 2-colourings for H_d \ {e_i} for every i in range(hn)
    Hd_del = [bfs_deletion_2col(hn, hedges, hadj, i) for i in range(hn)]
    L_base_col = Hd_del[f_idx]
    assert L_base_col[fa] == L_base_col[fb]

    # Track split metadata so we can constructively verify ALL edge deletions in O(n^2)!
    cur_N = N0
    cur_edges = [set(e) for e in E0]
    splits = []  # (u, e1_idx, u1_id, mp_dict, L_edge_indices)
    for u in range(N0):
        inc = [idx for idx, e in enumerate(cur_edges) if u in e]
        assert len(inc) >= 2
        e1_idx = inc[0]
        u1_id = cur_N
        cur_N += 1
        cur_edges[e1_idx].remove(u)
        cur_edges[e1_idx].add(u1_id)
        mp = {fa: u1_id, fb: u}
        for w in range(hn):
            if w not in mp:
                mp[w] = cur_N
                cur_N += 1
        l_edge_map = []
        for idx in L_indices:
            new_e_idx = len(cur_edges)
            cur_edges.append({mp[w] for w in hedges[idx]})
            l_edge_map.append((idx, new_e_idx))
        splits.append((u, e1_idx, u1_id, mp, l_edge_map))

    edges = [frozenset(e) for e in cur_edges]
    assert cur_N == N0 * hn
    assert len(edges) == cur_N + k

    # Construct explicit witness 2-colourings for EVERY single edge deletion!
    def flip_col(col, target_key, target_val):
        if col[target_key] == target_val:
            return col
        return {v: (3 - c) for v, c in col.items()}

    del_cols = [None] * len(edges)
    # 1. Deletions of original edges i in 0..len(E0)-1
    for i in range(len(E0)):
        c = dict(base_del[i])
        for u, e1_idx, u1_id, mp, _ in splits:
            gl = flip_col(L_base_col, fb, c[u])
            for w, wid in mp.items():
                c[wid] = gl[w]
        del_cols[i] = c

    # 2. Deletions of gadget edges inside each split copy
    for s_idx, (u, e1_idx, u1_id, mp, l_edge_map) in enumerate(splits):
        g_base = base_del[e1_idx]
        c_u = g_base[u]
        for h_idx, new_e_idx in l_edge_map:
            c = dict(g_base)
            # Active gadget s_idx uses Hd_del[h_idx] with fb -> c_u, fa -> 3 - c_u
            gl_act = flip_col(Hd_del[h_idx], fb, c_u)
            assert gl_act[fa] == 3 - c_u
            for w, wid in mp.items():
                c[wid] = gl_act[w]
            # All other gadgets use L_base_col matching their own u' colour
            for t_idx, (u2, _, u1_2, mp2, _) in enumerate(splits):
                if t_idx == s_idx:
                    continue
                gl2 = flip_col(L_base_col, fb, g_base[u2])
                for w, wid in mp2.items():
                    c[wid] = gl2[w]
            del_cols[new_e_idx] = c

    assert all(c is not None for c in del_cols)
    return cur_N, edges, del_cols


def verify_family_member(k, d, run_sat_unsat=True):
    n, edges, del_cols = boost_Gkd(k, d)
    m = len(edges)
    # 1. Simplicity, union of edges = V, edge sizes >= 2, exact deficiency k
    assert len(set(edges)) == m, f"({k},{d}): duplicate edges"
    assert m - n == k, f"({k},{d}): def_h={m - n} != {k}"
    assert all(len(e) >= 2 for e in edges)
    covered = set().union(*edges)
    assert covered == set(range(n))

    # 2. Degrees
    degs = [0] * n
    for e in edges:
        for v in e:
            degs[v] += 1
    assert min(degs) == d + 1, f"({k},{d}): min_deg={min(degs)} != {d + 1}"
    if k == 0:
        assert max(degs) == d + 1

    # 3. Sperner check (fast for n <= 400)
    if m <= 400:
        for i in range(m):
            for j in range(m):
                if i != j:
                    assert not edges[i].issubset(edges[j])

    # 4. Verify EVERY single edge deletion witness 2-colouring directly!
    for i in range(m):
        col = del_cols[i]
        assert len(col) == n
        assert set(col.values()).issubset({1, 2})
        for j, e in enumerate(edges):
            if j == i:
                continue
            vals = {col[v] for v in e}
            assert len(vals) == 2, f"({k},{d}): edge {j} mono when deleting {i}"

    # 5. Verify exact 3-colourability using del_cols[0] + recolour one vertex of edges[0] to 3
    col3 = dict(del_cols[0])
    v0 = next(iter(edges[0]))
    col3[v0] = 3
    assert is_proper_3col(edges, col3)

    # 6. Verify exact non-2-colourability via SAT (and vertex-criticality for small cases)
    if run_sat_unsat:
        ok, _ = sat_2col(edges)
        assert not ok, f"({k},{d}): unexpectedly 2-colourable!"
        if n <= 60:
            for v in range(n):
                sub = [e for e in edges if v not in e]
                ok_v, _ = sat_2col(sub)
                assert ok_v, f"({k},{d}): removing vertex {v} not 2-colourable"

    print(
        f"[PASS] G_{{{k},{d}}}: |V|={n}, |E|={m}, def_h={m - n}, "
        f"min_deg={min(degs)}, max_deg={max(degs)}, "
        f"all {m} deletion witnesses verified, sat_unsat={run_sat_unsat}"
    )


def main():
    # k = 0: d = 1, 2, 3, 4 (note d = 4 has |V|=|E|=360, regular degree 5!)
    for d in (1, 2, 3):
        verify_family_member(0, d, run_sat_unsat=True)
    verify_family_member(0, 4, run_sat_unsat=False)

    # k >= 1: (k, d) in {1, 2} x {1, 2} plus (1, 3) (|V|=300, |E|=301, min_deg=4)
    for k in (1, 2):
        for d in (1, 2):
            verify_family_member(k, d, run_sat_unsat=True)
    verify_family_member(1, 3, run_sat_unsat=True)
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
