"""Independent zero-float verifier for targets/bfmms-1606.09000-secluded-qds/PROOF.md.

Written strictly from primary source (arXiv:1606.09000v5) and PROOF.md before reading verify.py.
Uses only Python stdlib int + ortools CP-SAT (zero floats, zero /, zero reduction assumptions).
"""

from collections import deque
from itertools import combinations
from ortools.sat.python import cp_model


def build_reduction(n_u: int, h_edges: list[tuple[int, int]], r: int, p: int, q: int):
    assert 1 <= p < q and r >= 2
    if n_u < r or len(h_edges) < r * (r - 1) // 2:
        # Trivial no-instance (K_2, k=0, ell=0)
        return 2, [(0, 1)], 0, 0, None
    ell = r + (p - 1) * (r * (r - 1) // 2)
    M = ell + 1
    nxt = 0
    def new_v():
        nonlocal nxt
        v = nxt
        nxt += 1
        return v
    edges = []
    def add_e(u, v):
        assert u != v
        edges.append((u, v) if u < v else (v, u))
    def make_clique(sz):
        vs = [new_v() for _ in range(sz)]
        for i in range(sz):
            for j in range(i + 1, sz):
                add_e(vs[i], vs[j])
        return vs

    anchors = [make_clique(M) for _ in range(q + 2)]
    for j in range(q + 1):
        for a in anchors[j]:
            for b in anchors[j + 1]:
                add_e(a, b)
    u_vs = [new_v() for _ in range(n_u)]
    for a in anchors[0]:
        for u in u_vs:
            add_e(a, u)
    p_map = {}
    z_map = {}
    for e_idx, (u, w) in enumerate(h_edges):
        ze = make_clique(M)
        z_map[e_idx] = ze
        if p == 1:
            p_map[e_idx] = []
            for z in ze:
                add_e(u_vs[u], z)
                add_e(u_vs[w], z)
        else:
            pe = [new_v() for _ in range(p - 1)]
            p_map[e_idx] = pe
            add_e(u_vs[u], pe[0])
            add_e(u_vs[w], pe[0])
            for j in range(len(pe) - 1):
                add_e(pe[j], pe[j + 1])
            for z in ze:
                add_e(pe[-1], z)

    k = nxt - M * (r * (r - 1) // 2) - ell
    assert k >= 0
    assert nxt == (q + 2) * (ell + 1) + n_u + (p - 1 + M) * len(h_edges)
    # Check simplicity & connectedness
    assert len(set(edges)) == len(edges)
    adj = [[] for _ in range(nxt)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    seen = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                dq.append(w)
    assert len(seen) == nxt
    meta = (anchors, u_vs, p_map, z_map)
    return nxt, edges, k, ell, meta


def all_pairs_ball(n_v: int, edges: list[tuple[int, int]], rad: int) -> list[list[int]]:
    adj = [[] for _ in range(n_v)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    balls = []
    for src in range(n_v):
        dist = [-1] * n_v
        dist[src] = 0
        dq = deque([src])
        while dq:
            u = dq.popleft()
            if dist[u] == rad:
                continue
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    dq.append(w)
        balls.append([v for v in range(n_v) if dist[v] != -1])
    return balls


def check_solution_raw(n_v: int, edges: list[tuple[int, int]], S: set[int], k: int, ell: int, p: int, q: int) -> bool:
    if len(S) > k:
        return False
    bp = all_pairs_ball(n_v, edges, p)
    bq = all_pairs_ball(n_v, edges, q)
    np_closed = set()
    nq_closed = set()
    for s in S:
        np_closed.update(bp[s])
        nq_closed.update(bq[s])
    return len(nq_closed) == n_v and len(np_closed - S) <= ell


def cpsat_solve_secluded_qds(n_v: int, edges: list[tuple[int, int]], k: int, ell: int, p: int, q: int, sym_cliques=None) -> bool:
    """Zero-assumption exact CP-SAT solver on ALL 2^{n_v} subsets S of G (with optional lossless true-twin ordering)."""
    bp = all_pairs_ball(n_v, edges, p)
    bq = all_pairs_ball(n_v, edges, q)
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x_{v}") for v in range(n_v)]   # 1 iff v in S
    y = [model.NewBoolVar(f"y_{v}") for v in range(n_v)]   # 1 iff v in N^p(S) = N^p[S] \ S
    model.Add(sum(x) <= k)
    model.Add(sum(y) <= ell)
    if sym_cliques:
        for clq in sym_cliques:
            # Verify all members are exact true twins (same closed neighborhood)
            n0 = set(bp[clq[0]]) if p == 1 else None
            for i in range(len(clq) - 1):
                model.Add(x[clq[i]] >= x[clq[i + 1]])
    for v in range(n_v):
        # q-domination: at least one vertex in B_q[v] lies in S
        model.Add(sum(x[u] for u in bq[v]) >= 1)
        # If u in S and u != v and u in B_p[v], then v in N^p[S], so if v not in S then y[v] == 1
        for u in bp[v]:
            if u != v:
                model.Add(y[v] >= x[u] - x[v])
    solver = cp_model.CpSolver()
    st = solver.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    if st == cp_model.INFEASIBLE:
        return False
    S = {v for v in range(n_v) if solver.Value(x[v]) == 1}
    assert check_solution_raw(n_v, edges, S, k, ell, p, q)
    return True


def has_clique(n_u: int, h_edges, r: int):
    eset = {(min(a, b), max(a, b)) for a, b in h_edges}
    for comb in combinations(range(n_u), r):
        if all((min(a, b), max(a, b)) in eset for a, b in combinations(comb, 2)):
            return set(comb)
    return None


def main():
    graphs = [
        ("K2_r2", 2, [(0, 1)], 2),
        ("P3_r2", 3, [(0, 1), (1, 2)], 2),
        ("K3_r3", 3, [(0, 1), (1, 2), (0, 2)], 3),
        ("P4_r3", 4, [(0, 1), (1, 2), (2, 3)], 3),
        ("K1,3_r3", 4, [(0, 1), (0, 2), (0, 3)], 3),
        ("C4_r3", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 3),
        ("paw_r3", 4, [(0, 1), (1, 2), (0, 2), (2, 3)], 3),
        ("C5_r3", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 3),
    ]
    for p, q in ((1, 2), (2, 3), (3, 4), (3, 5)):
        for name, n_u, hes, r in graphs:
            n_v, edges, k, ell, meta = build_reduction(n_u, hes, r, p, q)
            clq = has_clique(n_u, hes, r)
            sym_clqs = None
            if meta is not None:
                anchors, u_vs, p_map, z_map = meta
                # Verify exact true-twin closed neighborhoods for every A_j and Z_e
                adj_closed = [{v} for v in range(n_v)]
                for a, b in edges:
                    adj_closed[a].add(b)
                    adj_closed[b].add(a)
                sym_clqs = list(anchors) + list(z_map.values())
                for sc in sym_clqs:
                    ref = adj_closed[sc[0]]
                    assert all(adj_closed[v] == ref for v in sc)
                if clq is not None:
                    D = {u_vs[u] for u in clq}
                    for e_idx, (u, w) in enumerate(hes):
                        if u in clq and w in clq:
                            D.update(p_map[e_idx])
                            D.update(z_map[e_idx])
                    S_comp = set(range(n_v)) - D
                    assert len(S_comp) == k
                    assert check_solution_raw(n_v, edges, S_comp, k, ell, p, q)
            got = cpsat_solve_secluded_qds(n_v, edges, k, ell, p, q, sym_cliques=sym_clqs)
            assert got == (clq is not None), f"(p={p},q={q}) {name}: got={got}, clq={clq}"
        print(f"  (p={p}, q={q}): 8/8 zero-assumption global CP-SAT instances PASS")

    # Larger completeness check on K4 (r=4) for (2,3), (3,5), (4,5)
    k4_e = list(combinations(range(4), 2))
    for p, q in ((2, 3), (3, 5), (4, 5)):
        n_v, edges, k, ell, meta = build_reduction(4, k4_e, 4, p, q)
        anchors, u_vs, p_map, z_map = meta
        D = set(u_vs)
        for e_idx in range(len(k4_e)):
            D.update(p_map[e_idx])
            D.update(z_map[e_idx])
        S_comp = set(range(n_v)) - D
        assert check_solution_raw(n_v, edges, S_comp, k, ell, p, q)
    print("  K4 (r=4) completeness for (2,3), (3,5), (4,5): PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
