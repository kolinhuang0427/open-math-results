"""Zero-float AST-clean verifier for W[1]-hardness of Edge (2, 2)-Partization (kp-1504.08120-edge-22-partization)."""
import ast
import inspect
from ortools.sat.python import cp_model


def build_edge22_instance(r, n, mc_edges):
    """Construct (G, k) from an r-Multicolored Clique instance exactly as in PROOF.md Section 2.1."""
    assert r >= 2 and n >= 2
    k = r * (r - 1)
    M = 2 * r + 2

    e_set = set()
    for (i, u), (j, v) in mc_edges:
        assert 0 <= i < r and 0 <= j < r and i != j
        assert 0 <= u < n and 0 <= v < n
        if i > j:
            i, u, j, v = j, v, i, u
        e_set.add(((i, u), (j, v)))

    names = []

    def add_v(label):
        idx = len(names)
        names.append(label)
        return idx

    K1 = [add_v(("K1", t)) for t in range(M)]
    K2 = [add_v(("K2", t)) for t in range(M)]
    X = [[add_v(("X", i, u)) for u in range(n)] for i in range(r)]
    DX = [[add_v(("DX", i, t)) for t in range(n + 1)] for i in range(r)]
    Y = [[add_v(("Y", j, v)) for v in range(n)] for j in range(r)]
    DY = [[add_v(("DY", j, t)) for t in range(n + 1)] for j in range(r)]
    B0 = list(range(len(names)))

    P = [add_v(("P", t)) for t in range(k + 1)]
    Q = [add_v(("Q", t)) for t in range(k + 1)]

    non_edges_B0 = set()
    for a in K1:
        for b in K2:
            non_edges_B0.add((a, b) if a < b else (b, a))

    def add_odd_cycle(reals, dums):
        cyc = []
        for idx in range(n):
            cyc.append(reals[idx])
            cyc.append(dums[idx])
        cyc.append(dums[n])
        assert len(cyc) == 2 * n + 1
        for pos in range(len(cyc)):
            a = cyc[pos]
            b = cyc[(pos + 1) % len(cyc)]
            non_edges_B0.add((a, b) if a < b else (b, a))

    for i in range(r):
        add_odd_cycle(X[i], DX[i])
        add_odd_cycle(Y[i], DY[i])

    edges = set()

    def add_e(a, b):
        assert a != b
        edges.add((a, b) if a < b else (b, a))

    # G[B0] edges
    for a in B0:
        for b in B0:
            if a < b and (a, b) not in non_edges_B0:
                add_e(a, b)

    # G[P U Q] = K_{k+1, k+1}
    for pv in P:
        for qv in Q:
            add_e(pv, qv)

    all_X = [v for row in X for v in row]
    all_Y = [v for row in Y for v in row]
    all_D = [v for row in DX for v in row] + [v for row in DY for v in row]

    for pv in P:
        for xv in all_X:
            add_e(pv, xv)
        for dv in all_D:
            add_e(pv, dv)
    for qv in Q:
        for yv in all_Y:
            add_e(qv, yv)
        for dv in all_D:
            add_e(qv, dv)

    Z_eq = []
    for i in range(r):
        for u in range(n):
            for v in range(n):
                if u != v:
                    z = add_v(("Z_eq", i, u, v))
                    Z_eq.append((z, i, u, v))
                    add_e(z, X[i][u])
                    add_e(z, Y[i][v])

    Z_ne = []
    for i in range(r):
        for j in range(i + 1, r):
            for u in range(n):
                for v in range(n):
                    if ((i, u), (j, v)) not in e_set:
                        z = add_v(("Z_ne", i, j, u, v))
                        Z_ne.append((z, i, j, u, v))
                        add_e(z, X[i][u])
                        add_e(z, Y[j][v])

    A0 = list(range(len(B0), len(names)))
    expected_v = (
        2 * M
        + 2 * r * (2 * n + 1)
        + 2 * (k + 1)
        + r * n * (n - 1)
        + ((r * (r - 1)) // 2) * n * n
        - len(e_set)
    )
    assert len(names) == expected_v, f"Vertex count mismatch: {len(names)} != {expected_v}"

    return {
        "r": r,
        "n": n,
        "k": k,
        "M": M,
        "num_v": len(names),
        "edges": edges,
        "names": names,
        "B0": B0,
        "A0": A0,
        "K1": K1,
        "K2": K2,
        "X": X,
        "DX": DX,
        "Y": Y,
        "DY": DY,
        "P": P,
        "Q": Q,
        "Z_eq": Z_eq,
        "Z_ne": Z_ne,
        "e_set": e_set,
    }


def verify_22_split_structure(inst):
    """Verify G is a (2, 2)-split graph with G[A0] bipartite, G_bar[B0] triangle-free, and G[X], G[Y] cliques."""
    edges = inst["edges"]
    A0 = set(inst["A0"])
    B0 = inst["B0"]

    # Check G[A0] is bipartite via P vs (Q U Z)
    side1 = set(inst["P"])
    side2 = set(inst["Q"]) | {z for z, *_ in inst["Z_eq"]} | {z for z, *_ in inst["Z_ne"]}
    assert side1.isdisjoint(side2) and (side1 | side2) == A0
    for u, v in edges:
        if u in A0 and v in A0:
            assert not (u in side1 and v in side1)
            assert not (u in side2 and v in side2)

    # Check G_bar[B0] is triangle-free (alpha(G[B0]) <= 2)
    b_adj_comp = {v: set() for v in B0}
    for i_idx in range(len(B0)):
        u = B0[i_idx]
        for j_idx in range(i_idx + 1, len(B0)):
            v = B0[j_idx]
            if (u, v) not in edges:
                b_adj_comp[u].add(v)
                b_adj_comp[v].add(u)
    for u in B0:
        for v in b_adj_comp[u]:
            if v > u:
                assert b_adj_comp[u].isdisjoint(b_adj_comp[v]), "Triangle found in G_bar[B0]!"

    # Check G[X] and G[Y] are complete graphs, and zero edges between A0 and K1 U K2
    all_X = [v for row in inst["X"] for v in row]
    all_Y = [v for row in inst["Y"] for v in row]
    for grp in (all_X, all_Y):
        for a_i in range(len(grp)):
            for b_i in range(a_i + 1, len(grp)):
                u, v = grp[a_i], grp[b_i]
                assert ((u, v) if u < v else (v, u)) in edges
    K12 = set(inst["K1"]) | set(inst["K2"])
    for u, v in edges:
        assert not ((u in A0 and v in K12) or (v in A0 and u in K12))


def find_mc_clique(r, n, mc_edges):
    e_set = set()
    for (i, u), (j, v) in mc_edges:
        if i > j:
            i, u, j, v = j, v, i, u
        e_set.add(((i, u), (j, v)))

    def dfs(i, chosen):
        if i == r:
            return chosen
        for u in range(n):
            if all(((j, chosen[j]), (i, u)) in e_set for j in range(i)):
                res = dfs(i + 1, chosen + [u])
                if res is not None:
                    return res
        return None

    return dfs(0, [])


def verify_completeness_witness(inst, clique):
    """Construct exact (I1', I2', C1', C2') and F from Lemma 1 and verify G - F is a (2, 2)-graph with |F| == k."""
    r = inst["r"]
    n = inst["n"]
    k = inst["k"]
    edges = inst["edges"]

    WX = {inst["X"][i][clique[i]] for i in range(r)}
    WY = {inst["Y"][i][clique[i]] for i in range(r)}

    C1 = set(inst["K1"])
    C2 = set(inst["K2"])

    def color_cycle_minus_real(reals, dums, skip_u):
        cyc = []
        for idx in range(n):
            cyc.append(reals[idx])
            cyc.append(dums[idx])
        cyc.append(dums[n])
        pos = cyc.index(reals[skip_u])
        path = cyc[pos + 1 :] + cyc[:pos]
        assert len(path) == 2 * n
        for step, v in enumerate(path):
            if step % 2 == 0:
                C1.add(v)
            else:
                C2.add(v)

    for i in range(r):
        color_cycle_minus_real(inst["X"][i], inst["DX"][i], clique[i])
        color_cycle_minus_real(inst["Y"][i], inst["DY"][i], clique[i])

    Z1 = set()
    Z2 = set()
    for z, i, u, v in inst["Z_eq"]:
        if inst["X"][i][u] not in WX:
            Z1.add(z)
        else:
            assert inst["Y"][i][v] not in WY
            Z2.add(z)
    for z, i, j, u, v in inst["Z_ne"]:
        if inst["X"][i][u] not in WX:
            Z1.add(z)
        else:
            assert inst["Y"][j][v] not in WY
            Z2.add(z)

    I1 = WX | set(inst["Q"]) | Z1
    I2 = WY | set(inst["P"]) | Z2

    # Verify exact partition of V(G)
    parts = [I1, I2, C1, C2]
    for a in range(4):
        for b in range(a + 1, 4):
            assert parts[a].isdisjoint(parts[b])
    assert (I1 | I2 | C1 | C2) == set(range(inst["num_v"]))

    # Verify C1 and C2 are cliques in G
    for clq in (C1, C2):
        clq_list = sorted(clq)
        for a_i in range(len(clq_list)):
            for b_i in range(a_i + 1, len(clq_list)):
                assert (clq_list[a_i], clq_list[b_i]) in edges

    # Count deleted edges in I1 and I2
    F = set()
    for u, v in edges:
        if (u in I1 and v in I1) or (u in I2 and v in I2):
            F.add((u, v))
    assert len(F) == k, f"Expected |F|={k}, got {len(F)}"


def solve_exact_edge22_cpsat(inst):
    """Global exact CP-SAT decision solver for Edge (2, 2)-Partization with lossless twin symmetry ordering."""
    num_v = inst["num_v"]
    edges = inst["edges"]
    k = inst["k"]

    model = cp_model.CpModel()
    c = [model.NewIntVar(0, 3, f"c_{v}") for v in range(num_v)]
    b = [[model.NewBoolVar(f"b_{v}_{p}") for p in range(4)] for v in range(num_v)]
    for v in range(num_v):
        model.AddExactlyOne(b[v])
        model.Add(c[v] == sum(p * b[v][p] for p in range(4)))

    # 100% lossless identical-twin symmetry ordering (automorphism swaps two true or false twins)
    adj = [set() for _ in range(num_v)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    by_closed = {}
    by_open = {}
    for v in range(num_v):
        by_closed.setdefault(frozenset(adj[v] | {v}), []).append(v)
        by_open.setdefault(frozenset(adj[v]), []).append(v)
    for grp in list(by_closed.values()) + list(by_open.values()):
        if len(grp) > 1:
            for idx in range(len(grp) - 1):
                model.Add(c[grp[idx]] <= c[grp[idx + 1]])

    # 100% lossless label-swap symmetry breaking: I1 <-> I2 and C1 <-> C2
    model.Add(sum(b[v][0] for v in range(num_v)) <= sum(b[v][1] for v in range(num_v)))
    model.Add(sum(b[v][2] for v in range(num_v)) <= sum(b[v][3] for v in range(num_v)))

    # Clique constraints for C1 (p=2) and C2 (p=3)
    for u in range(num_v):
        for v in range(u + 1, num_v):
            if (u, v) not in edges:
                model.Add(b[u][2] + b[v][2] <= 1)
                model.Add(b[u][3] + b[v][3] <= 1)

    # Edge deletion indicators for I1 (p=0) and I2 (p=1)
    del_vars = []
    for u, v in edges:
        d = model.NewBoolVar(f"d_{u}_{v}")
        model.Add(d >= b[u][0] + b[v][0] - 1)
        model.Add(d >= b[u][1] + b[v][1] - 1)
        del_vars.append(d)

    model.Add(sum(del_vars) <= k)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 60
    solver.parameters.num_search_workers = 4
    st = solver.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE), solver.StatusName(st)
    return st != cp_model.INFEASIBLE


def verify_ast_zero_float():
    src = inspect.getsource(inspect.getmodule(verify_ast_zero_float))
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (/) found; only exact // allowed")


def main():
    verify_ast_zero_float()
    cases = [
        # (name, r, n, mc_edges, run_cpsat)
        ("r2_n2_NO_empty", 2, 2, [], True),
        ("r2_n2_YES_1edge", 2, 2, [((0, 0), (1, 1))], True),
        ("r2_n3_NO_empty", 2, 3, [], True),
        ("r2_n3_YES_diag", 2, 3, [((0, 2), (1, 0))], True),
        ("r3_n2_NO_empty", 3, 2, [], True),
        ("r3_n2_NO_nearmiss", 3, 2, [((0, 0), (1, 0)), ((1, 0), (2, 0)), ((0, 0), (2, 1)), ((0, 1), (1, 1)), ((1, 1), (2, 1))], True),
        # Maximal triangle-free r=3, n=2 instance (6 of 12 edges, every pair has 2 edges, 0 triangles!)
        ("r3_n2_NO_max6e", 3, 2, [((0, 0), (1, 0)), ((0, 1), (1, 1)), ((1, 0), (2, 0)), ((1, 1), (2, 1)), ((0, 0), (2, 1)), ((0, 1), (2, 0))], True),
        ("r3_n2_YES_tri", 3, 2, [((0, 0), (1, 1)), ((1, 1), (2, 0)), ((0, 0), (2, 0))], True),
        # Large completeness & (2,2)-split structural checks at r=3, n=3 and r=4, n=3
        (
            "r3_n3_YES_1tri",
            3,
            3,
            [
                ((0, 0), (1, 0)), ((0, 1), (1, 1)), ((0, 2), (1, 2)),
                ((0, 0), (1, 1)), ((0, 1), (1, 2)), ((0, 2), (1, 0)),
                ((1, 0), (2, 0)), ((1, 1), (2, 1)), ((1, 2), (2, 2)),
                ((0, 0), (2, 2)), ((0, 1), (2, 0)), ((0, 2), (2, 1)),
                ((0, 0), (2, 0)),
            ],
            True,
        ),
        (
            "r4_n3_YES_K4",
            4,
            3,
            [
                ((0, 1), (1, 2)), ((0, 1), (2, 0)), ((0, 1), (3, 2)),
                ((1, 2), (2, 0)), ((1, 2), (3, 2)), ((2, 0), (3, 2)),
                ((0, 0), (1, 0)), ((1, 0), (2, 1)), ((2, 1), (3, 0)),
            ],
            False,
        ),
    ]
    cpsat_count = 0
    for name, r, n, mc_edges, do_cpsat in cases:
        inst = build_edge22_instance(r, n, mc_edges)
        verify_22_split_structure(inst)
        clq = find_mc_clique(r, n, mc_edges)
        truth = clq is not None
        if truth:
            verify_completeness_witness(inst, clq)
        cpsat_tag = "structural+witness OK"
        if do_cpsat:
            ans = solve_exact_edge22_cpsat(inst)
            assert ans == truth, f"CP-SAT mismatch on {name}: truth={truth} != ans={ans}"
            cpsat_count += 1
            cpsat_tag = f"CP-SAT exact={ans}"
        print(
            f"  OK {name:18s}: r={r}, n={n}, |V|={inst['num_v']:3d}, |E|={len(inst['edges']):4d}, "
            f"k={inst['k']:2d}, mc_clique={truth}, {cpsat_tag}"
        )
    print(f"ALL CHECKS PASSED ({len(cases)} instances, AST zero-float/zero-div, {cpsat_count}/{cpsat_count} global exact CP-SAT YES/NO matches)")


if __name__ == "__main__":
    main()
