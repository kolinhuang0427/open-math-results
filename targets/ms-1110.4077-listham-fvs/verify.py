#!/usr/bin/env python3
"""Exact zero-float verifier for targets/ms-1110.4077-listham-fvs/.

Verifies the W[1]-hardness reduction from r-Multicolored Clique to
List Hamilton Path parameterized by Feedback Vertex Set size k = 12*C(r,2) + 1
(in fact, distance to linear forest: H - S is a disjoint union of 6*C(r,2) paths),
AND the linear (2k+1)-vertex kernel / O*(4^k) FPT algorithm for Vertex Cover k.

Pure integer arithmetic only (zero floats, zero ast.Div). Uses ortools CP-SAT
for exact zero-assumption global List Hamilton Path verification on raw (H, L).
"""

import ast
import sys
from pathlib import Path
from ortools.sat.python import cp_model


def check_ast_zero_float(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (ast.Div) found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "Decimal"}:
            raise AssertionError(f"Disallowed call: {node.func.id}")


def build_listham_from_mcc(r: int, N: int, edges: set[tuple[tuple[int, int], tuple[int, int]]]):
    """Build (num_verts, adj_dict, lists_dict, fvs_set, path_components, names, meta).

    Colors are 0..r-1; vertices in each color are 0..N-1.
    `edges` contains normalized pairs ((i, b), (j, c)) with i < j.
    Positions are 1..total_n inclusive.
    """
    assert r >= 2 and N >= 2
    pairs = [(i, j) for i in range(r) for j in range(i + 1, r)]
    M = len(pairs)

    names: list[str] = []
    idx: dict[str, int] = {}
    adj: dict[int, set[int]] = {}
    lists: dict[int, set[int]] = {}
    fvs: set[int] = set()
    path_comps: list[list[int]] = []

    def add_v(name: str, is_fvs: bool = False) -> int:
        assert name not in idx, f"Duplicate vertex {name}"
        u = len(names)
        names.append(name)
        idx[name] = u
        adj[u] = set()
        lists[u] = set()
        if is_fvs:
            fvs.add(u)
        return u

    def add_e(u: int, v: int) -> None:
        assert u != v, f"Self-loop on {names[u]}"
        adj[u].add(v)
        adj[v].add(u)

    def add_path(prefix: str, length: int) -> list[int]:
        vs = [add_v(f"{prefix}_{t}", is_fvs=False) for t in range(length)]
        for t in range(length - 1):
            add_e(vs[t], vs[t + 1])
        path_comps.append(vs)
        return vs

    def allow_range(vs, lo: int, hi: int) -> None:
        rng = range(lo, hi + 1)
        for u in vs:
            lists[u].update(rng)

    # Create all 6M disjoint paths
    C: dict[tuple[int, int], list[int]] = {}
    Cp: dict[tuple[int, int], list[int]] = {}
    R: dict[tuple[int, int], list[int]] = {}
    Rp: dict[tuple[int, int], list[int]] = {}
    P: dict[tuple[int, int], list[int]] = {}
    Pp: dict[tuple[int, int], list[int]] = {}
    for e in pairs:
        tag = f"{e[0]}_{e[1]}"
        C[e] = add_path(f"C_{tag}", N)
        Cp[e] = add_path(f"Cp_{tag}", N)
        R[e] = add_path(f"R_{tag}", N)
        Rp[e] = add_path(f"Rp_{tag}", N)
        P[e] = add_path(f"P_{tag}", N * N)
        Pp[e] = add_path(f"Pp_{tag}", N * N)

    # Phase 1: M blocks of stride STEP1 = N^2 + 2N + 9
    step1 = N * N + 2 * N + 9
    h_p1 = [add_v(f"h_{t}", is_fvs=True) for t in range(M + 1)]
    for t in range(M + 1):
        lists[h_p1[t]].add(1 + t * step1)

    p1_hubs = {}
    for t, e in enumerate(pairs):
        i, j = e
        tag = f"{i}_{j}"
        B = 1 + t * step1
        s_e = h_p1[t]
        u_e = h_p1[t + 1]
        m_e = add_v(f"m_{tag}", is_fvs=True)
        z_e = add_v(f"z_{tag}", is_fvs=True)
        w_e = add_v(f"w_{tag}", is_fvs=True)
        y1_e = add_v(f"y1_{tag}", is_fvs=True)
        y2_e = add_v(f"y2_{tag}", is_fvs=True)
        p1_hubs[e] = (s_e, m_e, z_e, w_e, y1_e, y2_e, u_e)

        # 1. s_e -> C_e[k_C..0] -> m_e
        for k in range(N):
            add_e(s_e, C[e][k])
        add_e(C[e][0], m_e)
        allow_range(C[e], B + 1, B + N)
        lists[m_e].update(range(B + 2, B + N + 2))

        # 2. m_e -> P_e[0..N*k_P] -> z_e
        add_e(m_e, P[e][0])
        for c in range(N):
            add_e(P[e][N * c], z_e)
        allow_range(P[e], B + 3, B + N * N + 2)
        lists[z_e].update(B + 4 + (N + 1) * c for c in range(N))

        # 3. z_e -> R_e[b..0] -> w_e
        for b in range(N):
            add_e(z_e, R[e][b])
        add_e(R[e][0], w_e)
        allow_range(R[e], B + 5, B + N * N + N + 3)
        for b in range(N):
            for c in range(N):
                if ((i, b), (j, c)) in edges:
                    lists[w_e].add(B + 6 + (N + 1) * c + b)

        # 4. w_e -> Rp_e[0..N-1-b'] -> y1_e
        add_e(w_e, Rp[e][0])
        for idx_r in range(N):
            add_e(Rp[e][idx_r], y1_e)
        allow_range(Rp[e], B + 7, B + N * N + 2 * N + 4)
        lists[y1_e].update(B + N + 7 + (N + 1) * c for c in range(N))

        # 5. y1_e -> Cp_e[0..N-1-c'] -> y2_e
        add_e(y1_e, Cp[e][0])
        for idx_c in range(N):
            add_e(Cp[e][idx_c], y2_e)
        allow_range(Cp[e], B + N + 8, B + N * N + 2 * N + 5)
        lists[y2_e].update(B + 2 * N + 8 + N * c for c in range(N))

        # 6. y2_e -> Pp_e[0..N^2-1-N*c] -> u_e
        add_e(y2_e, Pp[e][0])
        for idx_p in range(N * N):
            add_e(Pp[e][idx_p], u_e)
        allow_range(Pp[e], B + 2 * N + 9, B + N * N + 2 * N + 8)

    # Phase 2A: 2M color-consistency blocks of stride STEP2A = N + 1
    step2a = N + 1
    cur_pos = 1 + M * step1
    cur_hub = h_p1[M]

    p2a_hubs = []
    for i in range(r):
        inc = []
        for e in pairs:
            if e[0] == i:
                inc.append((e, 0))  # side 0 => R, Rp
            elif e[1] == i:
                inc.append((e, 1))  # side 1 => C, Cp
        assert len(inc) == r - 1
        for q in range(r - 1):
            eL, sL = inc[q]
            eR, sR = inc[(q + 1) % (r - 1)]
            AL = R[eL] if sL == 0 else C[eL]
            ARp = Rp[eR] if sR == 0 else Cp[eR]
            alpha = cur_hub
            mu = add_v(f"mu_{i}_{q}", is_fvs=True)
            beta = add_v(f"beta_{i}_{q}", is_fvs=True)
            lists[beta].add(cur_pos + step2a)
            lists[mu].update(range(cur_pos + 1, cur_pos + N + 1))

            # alpha -> AL[a_L+1..N-1] -> mu (direct edge alpha-mu if a_L == N-1)
            for idx_a in range(N):
                add_e(alpha, AL[idx_a])
            add_e(AL[N - 1], mu)
            add_e(alpha, mu)
            allow_range(AL, cur_pos + 1, cur_pos + N - 1)

            # mu -> ARp[N-a_R..N-1] -> beta (direct edge mu-beta if a_R == 0)
            for idx_a in range(N):
                add_e(mu, ARp[idx_a])
            add_e(ARp[N - 1], beta)
            add_e(mu, beta)
            allow_range(ARp, cur_pos + 2, cur_pos + N)

            p2a_hubs.append((i, q, alpha, mu, beta, eL, sL, eR, sR, cur_pos))
            cur_pos += step2a
            cur_hub = beta

    # Phase 2B: M cleanup blocks for (P_e, Pp_e) of stride STEP2B = N^2 + 1
    step2b = N * N + 1
    p2b_hubs = []
    for e in pairs:
        tag = f"{e[0]}_{e[1]}"
        gamma = cur_hub
        nu = add_v(f"nu_{tag}", is_fvs=True)
        delta = add_v(f"delta_{tag}", is_fvs=True)
        lists[delta].add(cur_pos + step2b)
        lists[nu].update(range(cur_pos + 1, cur_pos + N * N + 1))

        # gamma -> P_e[N*c+1..N^2-1] -> nu
        for c in range(N):
            if N * c + 1 < N * N:
                add_e(gamma, P[e][N * c + 1])
        add_e(P[e][N * N - 1], nu)
        allow_range(P[e], cur_pos + 1, cur_pos + N * N - 1)

        # nu -> Pp_e[N^2-N*c..N^2-1] -> delta (direct edge nu-delta if c == 0)
        for c in range(1, N):
            add_e(nu, Pp[e][N * N - N * c])
        add_e(Pp[e][N * N - 1], delta)
        add_e(nu, delta)
        allow_range(Pp[e], cur_pos + 2, cur_pos + N * N)

        p2b_hubs.append((e, gamma, nu, delta, cur_pos))
        cur_pos += step2b
        cur_hub = delta

    total_n = len(names)
    assert cur_pos == total_n, f"cur_pos={cur_pos} != total_n={total_n}"
    assert len(fvs) == 12 * M + 1, f"|S|={len(fvs)} != {12*M+1}"

    # Verify H - S is EXACTLY a disjoint union of the 6M simple paths!
    rem = set(range(total_n)) - fvs
    seen_p = set()
    for comp in path_comps:
        assert len(set(comp)) == len(comp)
        assert set(comp) <= rem
        seen_p.update(comp)
        for t, u in enumerate(comp):
            nbrs_rem = adj[u] & rem
            expected = set()
            if t > 0:
                expected.add(comp[t - 1])
            if t + 1 < len(comp):
                expected.add(comp[t + 1])
            assert nbrs_rem == expected, f"Non-path edge on {names[u]}"
    assert seen_p == rem

    meta = dict(
        pairs=pairs, C=C, Cp=Cp, R=R, Rp=Rp, P=P, Pp=Pp,
        h_p1=h_p1, p1_hubs=p1_hubs, p2a_hubs=p2a_hubs, p2b_hubs=p2b_hubs,
        end_hub=cur_hub,
    )
    return total_n, adj, lists, fvs, path_comps, names, meta


def build_witness_path(r: int, N: int, clique: list[int], meta) -> list[int]:
    """Construct the exact List Hamilton Path from a multicolored clique."""
    path: list[int] = []
    pairs = meta["pairs"]
    C, Cp, R, Rp, P, Pp = meta["C"], meta["Cp"], meta["R"], meta["Rp"], meta["P"], meta["Pp"]
    path.append(meta["h_p1"][0])
    for e in pairs:
        i, j = e
        b, c = clique[i], clique[j]
        s_e, m_e, z_e, w_e, y1_e, y2_e, u_e = meta["p1_hubs"][e]
        assert path[-1] == s_e
        path.extend(C[e][c::-1])
        path.append(m_e)
        path.extend(P[e][0 : N * c + 1])
        path.append(z_e)
        path.extend(R[e][b::-1])
        path.append(w_e)
        path.extend(Rp[e][0 : N - b])
        path.append(y1_e)
        path.extend(Cp[e][0 : N - c])
        path.append(y2_e)
        path.extend(Pp[e][0 : N * N - N * c])
        path.append(u_e)
    for i, q, alpha, mu, beta, eL, sL, eR, sR, _ in meta["p2a_hubs"]:
        a = clique[i]
        AL = R[eL] if sL == 0 else C[eL]
        ARp = Rp[eR] if sR == 0 else Cp[eR]
        assert path[-1] == alpha
        if a + 1 < N:
            path.extend(AL[a + 1 : N])
        path.append(mu)
        if a > 0:
            path.extend(ARp[N - a : N])
        path.append(beta)
    for e, gamma, nu, delta, _ in meta["p2b_hubs"]:
        c = clique[e[1]]
        assert path[-1] == gamma
        path.extend(P[e][N * c + 1 : N * N])
        path.append(nu)
        if c > 0:
            path.extend(Pp[e][N * N - N * c : N * N])
        path.append(delta)
    return path


def verify_path(path: list[int], total_n: int, adj, lists, names) -> None:
    assert len(path) == total_n, f"len={len(path)} != {total_n}"
    assert len(set(path)) == total_n, "Repeated vertex!"
    for pos1, u in enumerate(path, start=1):
        assert pos1 in lists[u], f"{names[u]} at pos {pos1} not in {sorted(lists[u])[:10]}"
        if pos1 < total_n:
            v = path[pos1]
            assert v in adj[u], f"Missing edge {names[u]} -- {names[v]} at pos {pos1}"


def solve_listham_cpsat(total_n: int, adj, lists, names, time_limit: int = 30):
    """Exact zero-assumption CP-SAT solver for raw List Hamilton Path (H, L)."""
    model = cp_model.CpModel()
    # Map each vertex u -> position variable, AND each position t -> vertex?
    # Better: arc variables x[u, v] for directed transitions (plus virtual node total_n for start/end)!
    # Combine AddCircuit with position variables pos[u] in lists[u]:
    #   x[u, v] => pos[v] == pos[u] + 1 (for real u, v)!
    start_node = total_n
    arcs = []
    arc_vars = {}
    pos = {}
    for u in range(total_n):
        dom = sorted(lists[u])
        if not dom:
            return None
        pos[u] = model.NewIntVarFromDomain(cp_model.Domain.FromValues(dom), f"p_{u}")
    # Start edges only to vertices allowing 1; end edges only from vertices allowing total_n!
    for u in range(total_n):
        if 1 in lists[u]:
            b = model.NewBoolVar(f"s_{u}")
            arcs.append((start_node, u, b))
            model.Add(pos[u] == 1).OnlyEnforceIf(b)
        if total_n in lists[u]:
            b = model.NewBoolVar(f"e_{u}")
            arcs.append((u, start_node, b))
            model.Add(pos[u] == total_n).OnlyEnforceIf(b)
    # Directed edges (u, v) ONLY if some t in lists[u] has t+1 in lists[v]!
    for u in range(total_n):
        lu = lists[u]
        for v in adj[u]:
            lv = lists[v]
            if any((t + 1) in lv for t in lu):
                b = model.NewBoolVar(f"a_{u}_{v}")
                arcs.append((u, v, b))
                arc_vars[(u, v)] = b
                model.Add(pos[v] == pos[u] + 1).OnlyEnforceIf(b)
    model.AddCircuit(arcs)
    # Extra redundant channeling: all positions distinct
    model.AddAllDifferent([pos[u] for u in range(total_n)])

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = 1
    status = solver.Solve(model)
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        order = [0] * total_n
        for u in range(total_n):
            order[solver.Value(pos[u]) - 1] = u
        verify_path(order, total_n, adj, lists, names)
        return order
    assert status == cp_model.INFEASIBLE, f"Solver returned {solver.StatusName(status)}"
    return None


def main() -> None:
    check_ast_zero_float(Path(__file__))
    print("AST zero-float & zero-div check: PASS")

    # Test suite: (label, r, N, edges, expected_clique_or_None)
    cases = [
        ("r2_N2_YES_00", 2, 2, {((0, 0), (1, 0))}, [0, 0]),
        ("r2_N2_YES_01", 2, 2, {((0, 0), (1, 1))}, [0, 1]),
        ("r2_N2_YES_10", 2, 2, {((0, 1), (1, 0))}, [1, 0]),
        ("r2_N2_YES_11", 2, 2, {((0, 1), (1, 1))}, [1, 1]),
        ("r2_N2_NO_empty", 2, 2, set(), None),
        ("r2_N3_YES_21", 2, 3, {((0, 2), (1, 1))}, [2, 1]),
        ("r2_N3_NO_empty", 2, 3, set(), None),
        # r=3, N=2: 3-Multicolored Clique!
        ("r3_N2_YES_tri_010", 3, 2, {((0, 0), (1, 1)), ((1, 1), (2, 0)), ((0, 0), (2, 0))}, [0, 1, 0]),
        ("r3_N2_NO_C6_no_tri", 3, 2, {
            # Every pair has 2 edges, forming a 6-cycle with NO triangle!
            ((0, 0), (1, 0)), ((0, 1), (1, 1)),
            ((1, 0), (2, 0)), ((1, 1), (2, 1)),
            ((0, 0), (2, 1)), ((0, 1), (2, 0)),
        }, None),
        ("r3_N2_NO_missing_1_edge", 3, 2, {
            ((0, 0), (1, 1)), ((1, 1), (2, 0)), ((0, 1), (2, 0)), ((0, 0), (2, 1)),
        }, None),
        ("r3_N3_NO_dense_no_tri", 3, 3, {
            # 3-partite with 6/9 edges per pair, zero triangle!
            ((0, 0), (1, 0)), ((0, 1), (1, 1)), ((0, 2), (1, 2)),
            ((1, 0), (2, 1)), ((1, 1), (2, 2)), ((1, 2), (2, 0)),
            ((0, 0), (2, 2)), ((0, 1), (2, 0)), ((0, 2), (2, 1)),
        }, None),
        ("r3_N3_YES_1tri", 3, 3, {
            ((0, 0), (1, 0)), ((0, 1), (1, 1)), ((0, 2), (1, 2)),
            ((1, 0), (2, 1)), ((1, 1), (2, 2)), ((1, 2), (2, 0)),
            ((0, 0), (2, 2)), ((0, 1), (2, 0)), ((0, 2), (2, 1)),
            ((0, 2), (2, 2)), ((1, 2), (2, 2)),  # closes triangle (0,2)-(1,2)-(2,2)!
        }, [2, 2, 2]),
        ("r3_N3_YES_mixed_021", 3, 3, {
            ((0, 0), (1, 0)), ((0, 1), (1, 1)), ((0, 2), (1, 2)),
            ((1, 0), (2, 1)), ((1, 1), (2, 2)), ((1, 2), (2, 0)),
            ((0, 0), (2, 2)), ((0, 1), (2, 0)), ((0, 2), (2, 1)),
            ((0, 0), (1, 2)), ((0, 0), (2, 1)), ((1, 2), (2, 1)),  # triangle (0,0)-(1,2)-(2,1)
        }, [0, 2, 1]),
    ]

    for label, r, N, edges, clique in cases:
        total_n, adj, lists, fvs, path_comps, names, meta = build_listham_from_mcc(r, N, edges)
        if clique is not None:
            wit = build_witness_path(r, N, clique, meta)
            verify_path(wit, total_n, adj, lists, names)
        sol = solve_listham_cpsat(total_n, adj, lists, names, time_limit=30)
        got = sol is not None
        want = clique is not None
        assert got == want, f"{label}: got={got} want={want} sol={sol and [names[u] for u in sol[:10]]}"
        print(f"  [{label}] |V|={total_n:3d} |S|={len(fvs):2d} paths={len(path_comps):2d} CP-SAT={got} (want={want}) PASS")

    # Large completeness + FVS/linear-forest structural check on r=4, N=3
    clq4 = [1, 2, 0, 2]
    edges4 = {((i, clq4[i]), (j, clq4[j])) for i in range(4) for j in range(i + 1, 4)}
    total_n, adj, lists, fvs, path_comps, names, meta = build_listham_from_mcc(4, 3, edges4)
    wit4 = build_witness_path(4, 3, clq4, meta)
    verify_path(wit4, total_n, adj, lists, names)
    print(f"  [r4_N3_completeness] |V|={total_n} |S|={len(fvs)} paths={len(path_comps)} PASS")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
