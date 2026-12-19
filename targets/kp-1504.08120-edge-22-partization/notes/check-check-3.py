"""Independent zero-float & CP-SAT verifier for targets/kp-1504.08120-edge-22-partization/PROOF.md.

Written strictly from primary source (arXiv:1504.08120v1) and PROOF.md before reading verify.py.
Uses only Python stdlib int + ortools CP-SAT (zero floats, zero /, zero reduction assumptions).
"""

from itertools import combinations
from ortools.sat.python import cp_model


def build_reduction(r: int, n: int, e0_list: list[tuple[tuple[int, int], tuple[int, int]]]):
    """Build (G, k) from PROOF.md §2.1. Color classes 1..r, vertices 0..n-1."""
    assert r >= 2 and n >= 2
    e0 = set()
    for (i1, u1), (i2, u2) in e0_list:
        assert 1 <= i1 <= r and 1 <= i2 <= r and i1 != i2
        assert 0 <= u1 < n and 0 <= u2 < n
        a, b = ((i1, u1), (i2, u2)) if i1 < i2 else ((i2, u2), (i1, u1))
        e0.add((a, b))

    k = r * (r - 1)
    M = 2 * r + 2
    nxt = 0
    def new_v():
        nonlocal nxt
        v = nxt
        nxt += 1
        return v

    # Part 1: B0
    K1 = [new_v() for _ in range(M)]
    K2 = [new_v() for _ in range(M)]
    X = {}
    Y = {}
    DX = {}
    DY = {}
    HX = {}
    HY = {}
    for i in range(1, r + 1):
        xs = [new_v() for _ in range(n)]
        ds = [new_v() for _ in range(n + 1)]
        X[i] = xs
        DX[i] = ds
        HX[i] = xs + ds
    for j in range(1, r + 1):
        ys = [new_v() for _ in range(n)]
        ds = [new_v() for _ in range(n + 1)]
        Y[j] = ys
        DY[j] = ds
        HY[j] = ys + ds
    B0 = K1 + K2 + [v for i in range(1, r + 1) for v in HX[i] + HY[i]]

    # Build complement edges inside B0
    comp_b0 = set()
    for u in K1:
        for v in K2:
            comp_b0.add((min(u, v), max(u, v)))
    for i in range(1, r + 1):
        xs, ds = X[i], DX[i]
        cyc = []
        for s in range(n):
            cyc.append(xs[s])
            cyc.append(ds[s])
        cyc.append(ds[n])
        assert len(cyc) == 2 * n + 1
        for idx in range(len(cyc)):
            a, b = cyc[idx], cyc[(idx + 1) % len(cyc)]
            comp_b0.add((min(a, b), max(a, b)))
    for j in range(1, r + 1):
        ys, ds = Y[j], DY[j]
        cyc = []
        for s in range(n):
            cyc.append(ys[s])
            cyc.append(ds[s])
        cyc.append(ds[n])
        assert len(cyc) == 2 * n + 1
        for idx in range(len(cyc)):
            a, b = cyc[idx], cyc[(idx + 1) % len(cyc)]
            comp_b0.add((min(a, b), max(a, b)))

    edges = set()
    for idx_a in range(len(B0)):
        a = B0[idx_a]
        for idx_b in range(idx_a + 1, len(B0)):
            b = B0[idx_b]
            pair = (a, b) if a < b else (b, a)
            if pair not in comp_b0:
                edges.add(pair)

    # Part 2: A0
    P = [new_v() for _ in range(k + 1)]
    Q = [new_v() for _ in range(k + 1)]
    Z_eq = []
    Z_ne = []
    for p in P:
        for q in Q:
            edges.add((min(p, q), max(p, q)))
    all_X = [v for i in range(1, r + 1) for v in X[i]]
    all_Y = [v for j in range(1, r + 1) for v in Y[j]]
    all_D = [v for i in range(1, r + 1) for v in DX[i] + DY[i]]
    for p in P:
        for v in all_X + all_D:
            edges.add((min(p, v), max(p, v)))
    for q in Q:
        for v in all_Y + all_D:
            edges.add((min(q, v), max(q, v)))
    for i in range(1, r + 1):
        for u in range(n):
            for v in range(n):
                if u != v:
                    z = new_v()
                    Z_eq.append((z, i, u, v))
                    edges.add((min(z, X[i][u]), max(z, X[i][u])))
                    edges.add((min(z, Y[i][v]), max(z, Y[i][v])))
    for i in range(1, r + 1):
        for j in range(i + 1, r + 1):
            for u in range(n):
                for v in range(n):
                    if ((i, u), (j, v)) not in e0:
                        z = new_v()
                        Z_ne.append((z, i, j, u, v))
                        edges.add((min(z, X[i][u]), max(z, X[i][u])))
                        edges.add((min(z, Y[j][v]), max(z, Y[j][v])))

    A0 = P + Q + [t[0] for t in Z_eq] + [t[0] for t in Z_ne]
    exp_nv = 2 * M + 2 * r * (2 * n + 1) + 2 * (k + 1) + r * n * (n - 1) + (r * (r - 1) // 2) * n * n - len(e0)
    assert nxt == exp_nv

    # Verify (2,2)-split properties: G[A0] bipartite, G_bar[B0] triangle-free, G[X] and G[Y] cliques
    for a, b in combinations(all_X, 2):
        assert (min(a, b), max(a, b)) in edges
    for a, b in combinations(all_Y, 2):
        assert (min(a, b), max(a, b)) in edges
    # Triangle-free check on comp_b0
    cadj = {v: set() for v in B0}
    for a, b in comp_b0:
        cadj[a].add(b)
        cadj[b].add(a)
    for a, b in comp_b0:
        assert not (cadj[a] & cadj[b])

    meta = (K1, K2, X, Y, DX, DY, P, Q, Z_eq, Z_ne, all_X, all_Y, e0)
    return nxt, edges, k, meta


def verify_completeness_partition(n_v, edges, k, meta, clique_u):
    K1, K2, X, Y, DX, DY, P, Q, Z_eq, Z_ne, all_X, all_Y, e0 = meta
    r = len(clique_u)
    n = len(X[1])
    WX = {X[i + 1][clique_u[i]] for i in range(r)}
    WY = {Y[i + 1][clique_u[i]] for i in range(r)}
    C1, C2 = set(K1), set(K2)
    for i in range(1, r + 1):
        ui = clique_u[i - 1]
        # Walk path H_i^(X) \ {x_{i, ui}}
        cyc_x = []
        for s in range(n):
            cyc_x.append(X[i][s])
            cyc_x.append(DX[i][s])
        cyc_x.append(DX[i][n])
        pos_x = cyc_x.index(X[i][ui])
        path_x = cyc_x[pos_x + 1 :] + cyc_x[:pos_x]
        for idx, v in enumerate(path_x):
            (C1 if idx % 2 == 0 else C2).add(v)
        cyc_y = []
        for s in range(n):
            cyc_y.append(Y[i][s])
            cyc_y.append(DY[i][s])
        cyc_y.append(DY[i][n])
        pos_y = cyc_y.index(Y[i][ui])
        path_y = cyc_y[pos_y + 1 :] + cyc_y[:pos_y]
        for idx, v in enumerate(path_y):
            (C1 if idx % 2 == 0 else C2).add(v)
    Z1, Z2 = set(), set()
    for z, i, u, v in Z_eq:
        (Z1 if X[i][u] not in WX else Z2).add(z)
    for z, i, j, u, v in Z_ne:
        (Z1 if X[i][u] not in WX else Z2).add(z)
    I1 = WX | set(Q) | Z1
    I2 = WY | set(P) | Z2
    # Check exact partition of 0..n_v-1
    assert I1.isdisjoint(I2) and I1.isdisjoint(C1) and I1.isdisjoint(C2)
    assert I2.isdisjoint(C1) and I2.isdisjoint(C2) and C1.isdisjoint(C2)
    assert (I1 | I2 | C1 | C2) == set(range(n_v))
    # Verify C1, C2 are cliques in G
    for C in (C1, C2):
        for a, b in combinations(sorted(C), 2):
            assert (a, b) in edges
    # Count edges inside I1 and I2 (must equal exactly k!)
    f_cnt = 0
    for a, b in edges:
        if (a in I1 and b in I1) or (a in I2 and b in I2):
            f_cnt += 1
    assert f_cnt == k


def cpsat_edge_22_partization(n_v: int, edges: set, k: int, twin_groups=None) -> bool:
    """Zero-assumption exact CP-SAT solver over ALL partitions V = I1 u I2 u C1 u C2."""
    model = cp_model.CpModel()
    i1 = [model.NewBoolVar(f"i1_{v}") for v in range(n_v)]
    i2 = [model.NewBoolVar(f"i2_{v}") for v in range(n_v)]
    c1 = [model.NewBoolVar(f"c1_{v}") for v in range(n_v)]
    c2 = [model.NewBoolVar(f"c2_{v}") for v in range(n_v)]
    for v in range(n_v):
        model.Add(i1[v] + i2[v] + c1[v] + c2[v] == 1)
    # Lossless symmetry breaking on exact identical-neighborhood twin sets (K1, K2, P, Q):
    # encode role code 0*i1 + 1*i2 + 2*c1 + 3*c2 non-decreasing!
    if twin_groups:
        adj = [set() for _ in range(n_v)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        for grp in twin_groups:
            ref_open = adj[grp[0]] - set(grp)
            ref_in = adj[grp[0]] & set(grp)
            is_clique = (len(ref_in) == len(grp) - 1)
            is_ind = (len(ref_in) == 0)
            assert is_clique or is_ind
            for v in grp:
                assert (adj[v] - set(grp)) == ref_open
                assert ((len(adj[v] & set(grp)) == len(grp) - 1) if is_clique else (len(adj[v] & set(grp)) == 0))
            for idx in range(len(grp) - 1):
                u, v = grp[idx], grp[idx + 1]
                cu = i2[u] + 2 * c1[u] + 3 * c2[u]
                cv = i2[v] + 2 * c1[v] + 3 * c2[v]
                model.Add(cu <= cv)
    # Non-edges cannot both be in C1 or both in C2
    for u in range(n_v):
        for v in range(u + 1, n_v):
            if (u, v) not in edges:
                model.Add(c1[u] + c1[v] <= 1)
                model.Add(c2[u] + c2[v] <= 1)
    # Deleted edges = edges inside I1 or inside I2
    del_vars = []
    for u, v in sorted(edges):
        b1 = model.NewBoolVar(f"d1_{u}_{v}")
        b2 = model.NewBoolVar(f"d2_{u}_{v}")
        model.Add(b1 >= i1[u] + i1[v] - 1)
        model.Add(b2 >= i2[u] + i2[v] - 1)
        del_vars.append(b1)
        del_vars.append(b2)
    model.Add(sum(del_vars) <= k)
    solver = cp_model.CpSolver()
    st = solver.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    return st != cp_model.INFEASIBLE


def has_multicolored_clique(r, n, e0):
    from itertools import product
    for tup in product(range(n), repeat=r):
        ok = True
        for i in range(r):
            for j in range(i + 1, r):
                if ((i + 1, tup[i]), (j + 1, tup[j])) not in e0:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return tup
    return None


def main():
    cases = [
        ("r2_n2_NO", 2, 2, []),
        ("r2_n2_YES", 2, 2, [((1, 0), (2, 1))]),
        ("r2_n3_NO", 2, 3, []),
        ("r2_n3_YES", 2, 3, [((1, 2), (2, 0))]),
        ("r3_n2_NO_2e", 3, 2, [((1, 0), (2, 0)), ((2, 0), (3, 0))]),
        ("r3_n2_NO_6e_max_tf", 3, 2, [
            ((1, 0), (2, 0)), ((1, 0), (2, 1)),
            ((2, 0), (3, 0)), ((2, 1), (3, 1)),
            ((1, 1), (3, 0)), ((1, 1), (3, 1)),
        ]),
        ("r3_n2_NO_mismatch", 3, 2, [
            ((1, 0), (2, 0)), ((2, 1), (3, 0)), ((1, 0), (3, 0)),
        ]),
        ("r3_n2_YES_tri", 3, 2, [((1, 0), (2, 1)), ((2, 1), (3, 0)), ((1, 0), (3, 0))]),
        ("r3_n3_YES_1tri", 3, 3, [((1, 1), (2, 2)), ((2, 2), (3, 0)), ((1, 1), (3, 0))]),
    ]
    for name, r, n, e0_list in cases:
        nv, edges, k, meta = build_reduction(r, n, e0_list)
        clq = has_multicolored_clique(r, n, meta[-1])
        if clq is not None:
            verify_completeness_partition(nv, edges, k, meta, clq)
        K1, K2, _, _, _, _, P, Q = meta[:8]
        got = cpsat_edge_22_partization(nv, edges, k, twin_groups=[K1, K2, P, Q])
        assert got == (clq is not None), f"{name}: got={got}, clq={clq}"
        print(f"  CP-SAT exact {name} (|V|={nv}, |E|={len(edges)}, k={k}): {'YES' if got else 'NO'} PASS")
    # Also completeness check on r=4, n=2
    e4 = [((i, 1), (j, 1)) for i in range(1, 5) for j in range(i + 1, 5)]
    nv4, edges4, k4, meta4 = build_reduction(4, 2, e4)
    verify_completeness_partition(nv4, edges4, k4, meta4, (1, 1, 1, 1))
    print(f"  Completeness r=4, n=2 (|V|={nv4}, |E|={len(edges4)}, k={k4}): PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
