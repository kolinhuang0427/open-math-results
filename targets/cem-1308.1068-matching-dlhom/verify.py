"""Zero-float, zero-div verifier for targets/cem-1308.1068-matching-dlhom/PROOF.md.

Builds the literal simple connected bipartite graph G, matching H = n K_2, and lists L
from Multicolored Clique instances (G_0, k), checks bipartiteness/connectedness/size/AST
purity, verifies the explicit Completeness witness (S, phi) on YES instances, and solves
from the RAW UNHINTED Matching-DLHom problem via pure-Boolean PySAT Cadical195 + Totalizer
(zero gadget assumptions, zero symmetry breaking) on both YES and NO instances
(including near-miss non-cliques).
"""
import ast
import itertools
import sys


def check_ast_purity(path: str) -> None:
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex literal: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden true division operator '/' (ast.Div)")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError(f"Forbidden call to {node.func.id}()")


def build_instance(k: int, N: int, edges_dict: dict):
    """Build literal (V, A, B, adj, colors, I_lists, K, meta) from Multicolored Clique (k, N, E)."""
    assert k >= 2 and N >= 1
    K = 4 * (k * (k - 1) // 2)
    colors = []
    C_v = {}
    for r in range(k):
        C_v[r] = []
        for v in range(1, N + 1):
            c = ("v", r, v)
            C_v[r].append(c)
            colors.append(c)
    C_e = {}
    for r in range(k):
        for s in range(r + 1, k):
            es = sorted(edges_dict[(r, s)])
            assert len(es) > 0
            C_e[(r, s)] = []
            for x, y in es:
                assert 1 <= x <= N and 1 <= y <= N
                c = ("e", r, s, x, y)
                C_e[(r, s)].append(c)
                colors.append(c)

    A = []
    B = []
    I_map = {}
    adj = {}

    def add_v(side: str, label, allowed_set):
        idx = len(I_map)
        if side == "A":
            A.append(idx)
        else:
            B.append(idx)
        I_map[idx] = set(allowed_set)
        adj[idx] = set()
        return idx

    def add_e(u: int, v: int):
        assert u != v
        adj[u].add(v)
        adj[v].add(u)

    U_A, U_B = {}, {}
    for r in range(k):
        U_A[r] = [add_v("A", ("U_A", r, i), C_v[r]) for i in range(K + 1)]
        U_B[r] = [add_v("B", ("U_B", r, i), C_v[r]) for i in range(K + 1)]
        for u in U_A[r]:
            for v in U_B[r]:
                add_e(u, v)

    P_A, P_B = {}, {}
    for r in range(k):
        for s in range(r + 1, k):
            P_A[(r, s)] = [add_v("A", ("P_A", r, s, i), C_e[(r, s)]) for i in range(K + 1)]
            P_B[(r, s)] = [add_v("B", ("P_B", r, s, i), C_e[(r, s)]) for i in range(K + 1)]
            for u in P_A[(r, s)]:
                for v in P_B[(r, s)]:
                    add_e(u, v)

    Q_fwd = {}
    Q_rev = {}
    for r in range(k):
        for s in range(r + 1, k):
            for t in (r, s):
                # Forward path Q: U_t^A -> z_1 -> w_1 -> ... -> w_N -> z_{N+1} -> P_{r,s}^A
                w_I = {0: set(C_v[t]), N + 1: set(C_e[(r, s)])}
                for b in range(1, N + 1):
                    s_b = {("v", t, v) for v in range(b + 1, N + 1)}
                    for c in C_e[(r, s)]:
                        xi = c[3] if t == r else c[4]
                        if xi < b:
                            s_b.add(c)
                    w_I[b] = s_b
                w_nodes = {b: add_v("A", ("w", r, s, t, b), w_I[b]) for b in range(1, N + 1)}
                z_nodes = {b: add_v("B", ("z", r, s, t, b), w_I[b - 1] | w_I[b]) for b in range(1, N + 2)}
                for u in U_A[t]:
                    add_e(u, z_nodes[1])
                for b in range(1, N + 1):
                    add_e(z_nodes[b], w_nodes[b])
                    add_e(w_nodes[b], z_nodes[b + 1])
                for p in P_A[(r, s)]:
                    add_e(z_nodes[N + 1], p)
                Q_fwd[(r, s, t)] = (w_nodes, z_nodes)

                # Reverse path Q_tilde: P_{r,s}^A -> zt_1 -> wt_1 -> ... -> wt_N -> zt_{N+1} -> U_t^A
                wt_I = {0: set(C_e[(r, s)]), N + 1: set(C_v[t])}
                for b in range(1, N + 1):
                    s_b = {("v", t, v) for v in range(1, b)}
                    for c in C_e[(r, s)]:
                        xi = c[3] if t == r else c[4]
                        if xi > b:
                            s_b.add(c)
                    wt_I[b] = s_b
                wt_nodes = {b: add_v("A", ("wt", r, s, t, b), wt_I[b]) for b in range(1, N + 1)}
                zt_nodes = {b: add_v("B", ("zt", r, s, t, b), wt_I[b - 1] | wt_I[b]) for b in range(1, N + 2)}
                for p in P_A[(r, s)]:
                    add_e(p, zt_nodes[1])
                for b in range(1, N + 1):
                    add_e(zt_nodes[b], wt_nodes[b])
                    add_e(wt_nodes[b], zt_nodes[b + 1])
                for u in U_A[t]:
                    add_e(zt_nodes[N + 1], u)
                Q_rev[(r, s, t)] = (wt_nodes, zt_nodes)

    meta = {"U_A": U_A, "U_B": U_B, "P_A": P_A, "P_B": P_B, "Q_fwd": Q_fwd, "Q_rev": Q_rev}
    return len(I_map), set(A), set(B), adj, colors, I_map, K, meta


def check_graph_props(k: int, N: int, num_v: int, A: set, B: set, adj: dict, K: int) -> None:
    expected_v = 2 * (K + 1) * (k + k * (k - 1) // 2) + K * (2 * N + 1)
    assert num_v == expected_v, f"vertex count mismatch: {num_v} != {expected_v}"
    assert A.isdisjoint(B) and len(A) + len(B) == num_v
    for u in range(num_v):
        assert u not in adj[u]
        for v in adj[u]:
            assert u in adj[v]
            assert (u in A and v in B) or (u in B and v in A)
    # Connectedness
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    assert len(seen) == num_v, "G must be connected"


def brute_multicolored_clique(k: int, N: int, edges_dict: dict):
    for tup in itertools.product(range(1, N + 1), repeat=k):
        ok = True
        for r in range(k):
            for s in range(r + 1, k):
                if (tup[r], tup[s]) not in edges_dict[(r, s)]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return tup
    return None


def verify_raw_solution(num_v: int, A: set, B: set, adj: dict, I_map: dict, colors: list, S: set, K: int) -> bool:
    """Verify from scratch that G - S admits a list homomorphism to H = n K_2 (no bipartition hint)."""
    if len(S) > K:
        return False
    cset = set(colors)
    rem = set(range(num_v)) - S
    vis = set()
    for start in rem:
        if start in vis:
            continue
        # BFS 2-coloring of component C
        col = {start: 0}
        comp = [start]
        q = [start]
        vis.add(start)
        while q:
            u = q.pop()
            for v in adj[u]:
                if v in rem:
                    if v in col:
                        if col[v] == col[u]:
                            return False
                    else:
                        col[v] = 1 - col[u]
                        vis.add(v)
                        comp.append(v)
                        q.append(v)
        # Check literal intersection of I_map (since L(A) subset a_c, L(B) subset b_c)
        common = set(cset)
        for u in comp:
            common &= I_map[u]
            if not common:
                return False
        # Also verify explicit mapping to H = n K_2 vertices (a_c, b_c)
        c_pick = next(iter(common))
        phi = {u: (("a", c_pick) if u in A else ("b", c_pick)) for u in comp}
        for u in comp:
            side_sym, c_sym = phi[u]
            assert (u in A and side_sym == "a") or (u in B and side_sym == "b")
            assert c_sym in I_map[u]
            for v in adj[u]:
                if v in rem:
                    assert phi[u][1] == phi[v][1] and phi[u][0] != phi[v][0]
    return True


def solve_raw_cpsat(num_v: int, A: set, B: set, adj: dict, colors: list, I_map: dict, K: int):
    """Solve literal Matching-DLHom via pure-Boolean Cadical195 + Totalizer with ZERO gadget hints!
    Encodes: d[v] in {0,1} (deleted), for each v and each c in I_map[v]: x[v, c] in {0,1}
    such that exactly one of ({d[v]} U {x[v, c] : c in I_map[v]}) is true, sum_v d[v] <= K,
    and for every edge uv in E(G) and every color c in I_map[u] U I_map[v]:
    x[u, c] => (x[v, c] OR d[v]) and x[v, c] => (x[u, c] OR d[u]).
    """
    from pysat.card import CardEnc, EncType
    from pysat.solvers import Cadical195

    nxt = 1
    d = {}
    for v in range(num_v):
        d[v] = nxt
        nxt += 1
    x = {}
    for v in range(num_v):
        for c in I_map[v]:
            x[(v, c)] = nxt
            nxt += 1

    clauses = []
    # sum_v d[v] <= K
    cnf_card = CardEnc.atmost(lits=[d[v] for v in range(num_v)], bound=K, top_id=nxt - 1, encoding=EncType.totalizer)
    clauses.extend(cnf_card.clauses)
    nxt = max(nxt, cnf_card.nv + 1)

    # For each v: sum_c x[v, c] == 1 - d[v]  <=>  exactly one of ([d[v]] + [x[v, c]]) is true
    for v in range(num_v):
        lits_v = [d[v]] + [x[(v, c)] for c in I_map[v]]
        clauses.append(lits_v)
        for i in range(len(lits_v)):
            for j in range(i + 1, len(lits_v)):
                clauses.append([-lits_v[i], -lits_v[j]])

    # Edge constraints for literal H = n K_2 with L(A) subset {a_c}, L(B) subset {b_c}
    for u in range(num_v):
        for v in adj[u]:
            if u < v:
                for c in I_map[u] | I_map[v]:
                    xu = x.get((u, c))
                    xv = x.get((v, c))
                    if xu is not None:
                        if xv is not None:
                            clauses.append([-xu, xv, d[v]])
                        else:
                            clauses.append([-xu, d[v]])
                    if xv is not None:
                        if xu is not None:
                            clauses.append([-xv, xu, d[u]])
                        else:
                            clauses.append([-xv, d[u]])

    with Cadical195(bootstrap_with=clauses) as solver:
        ok = solver.solve()
        if not ok:
            return None
        model = set(solver.get_model())
        return {v for v in range(num_v) if d[v] in model}


def main() -> None:
    check_ast_purity(sys.argv[0])
    print("[1/3] AST purity check PASSED (zero float, zero complex, zero ast.Div)")

    cases = [
        # (name, k, N, edges_dict)
        ("k2_N1_YES", 2, 1, {(0, 1): {(1, 1)}}),
        ("k2_N2_YES_diag", 2, 2, {(0, 1): {(1, 2), (2, 1)}}),
        ("k2_N3_YES_single", 2, 3, {(0, 1): {(2, 3)}}),
        ("k3_N2_YES_111", 3, 2, {(0, 1): {(1, 1), (2, 1)}, (0, 2): {(1, 1), (1, 2)}, (1, 2): {(1, 1), (2, 2)}}),
        ("k3_N2_NO_triangle_mismatch", 3, 2, {(0, 1): {(1, 2)}, (0, 2): {(2, 1)}, (1, 2): {(2, 2)}}),
        ("k3_N2_NO_off_by_one", 3, 2, {(0, 1): {(1, 1), (2, 2)}, (0, 2): {(1, 2), (2, 1)}, (1, 2): {(1, 1), (2, 2)}}),
        ("k3_N3_YES_has_clique_1", 3, 3, {(0, 1): {(1, 2), (2, 3), (3, 1)}, (0, 2): {(1, 2), (2, 3), (3, 1)}, (1, 2): {(2, 2), (3, 3), (1, 1)}}),
        ("k3_N3_YES_231", 3, 3, {(0, 1): {(1, 2), (2, 3), (3, 1)}, (0, 2): {(1, 2), (2, 1), (3, 3)}, (1, 2): {(2, 3), (3, 1), (1, 2)}}),
        ("k3_N3_YES_has_clique_2", 3, 3, {(0, 1): {(1, 3), (3, 1)}, (0, 2): {(1, 3), (3, 2)}, (1, 2): {(2, 1), (3, 3)}}),
        ("k3_N3_NO_near_miss_1", 3, 3, {(0, 1): {(1, 2), (2, 3), (3, 1)}, (0, 2): {(1, 3), (2, 1), (3, 2)}, (1, 2): {(2, 2), (3, 3), (1, 1)}}),
        ("k3_N3_NO_off_by_one_3", 3, 3, {(0, 1): {(1, 2), (2, 3), (3, 1)}, (0, 2): {(1, 2), (2, 3), (3, 1)}, (1, 2): {(2, 1), (3, 2), (1, 3)}}),
        ("k3_N4_YES_423", 3, 4, {(0, 1): {(1, 4), (4, 2), (2, 3)}, (0, 2): {(4, 3), (2, 1), (3, 4)}, (1, 2): {(2, 3), (4, 1), (3, 2)}}),
        ("k3_N4_NO_4_ne_3", 3, 4, {(0, 1): {(1, 4), (4, 2), (2, 3)}, (0, 2): {(3, 3), (2, 1), (4, 4)}, (1, 2): {(2, 3), (4, 1), (3, 2)}}),
        ("k4_N2_YES_1212", 4, 2, {
            (0, 1): {(1, 2), (2, 1)}, (0, 2): {(1, 1), (2, 2)}, (0, 3): {(1, 2), (2, 1)},
            (1, 2): {(2, 1), (1, 2)}, (1, 3): {(2, 2), (1, 1)}, (2, 3): {(1, 2), (2, 1)},
        }),
        ("k4_N2_NO_one_edge_flipped", 4, 2, {
            (0, 1): {(1, 2), (2, 1)}, (0, 2): {(1, 1), (2, 2)}, (0, 3): {(1, 2), (2, 1)},
            (1, 2): {(2, 1), (1, 2)}, (1, 3): {(2, 2), (1, 1)}, (2, 3): {(1, 1), (2, 2)},
        }),
    ]

    yes_cnt = 0
    no_cnt = 0
    for name, k, N, ed in cases:
        clique = brute_multicolored_clique(k, N, ed)
        num_v, A, B, adj, colors, I_map, K, meta = build_instance(k, N, ed)
        check_graph_props(k, N, num_v, A, B, adj, K)

        if clique is not None:
            # Verify explicit Lemma 3 Completeness witness S
            S_wit = set()
            for r in range(k):
                for s in range(r + 1, k):
                    for t in (r, s):
                        vt = clique[t]
                        S_wit.add(meta["Q_fwd"][(r, s, t)][0][vt])
                        S_wit.add(meta["Q_rev"][(r, s, t)][0][vt])
            assert len(S_wit) == K
            assert verify_raw_solution(num_v, A, B, adj, I_map, colors, S_wit, K)
            yes_cnt += 1
        else:
            no_cnt += 1

        S_sat = solve_raw_cpsat(num_v, A, B, adj, colors, I_map, K)
        if clique is not None:
            assert S_sat is not None, f"Cadical195 unexpectedly returned UNSAT on YES case {name}"
            assert verify_raw_solution(num_v, A, B, adj, I_map, colors, S_sat, K)
        else:
            assert S_sat is None, f"Cadical195 unexpectedly found solution {S_sat} on NO case {name}"
        print(f"  PASS {name:28s} (k={k}, N={N}, |V|={num_v:3d}, n={len(colors):2d}, K={K:2d}, clique={clique is not None})")

    print(f"[2/3] Literal graph + explicit witness + raw Cadical195 equivalence PASSED ({len(cases)}/{len(cases)}: yes={yes_cnt}, no={no_cnt})")

    # Also test deleting a z_b vertex (not w_b) is never a false positive:
    # For k=2, N=3, single edge (2, 2), explicitly verify deleting z_b gives exact inequality checks.
    num_v, A, B, adj, colors, I_map, K, meta = build_instance(2, 3, {(0, 1): {(2, 2)}})
    w_nodes, z_nodes = meta["Q_fwd"][(0, 1, 0)]
    wt_nodes, zt_nodes = meta["Q_rev"][(0, 1, 0)]
    # Check z_1 on Q_fwd fails (w_1 requires xi < 1)
    S_bad_z1 = {z_nodes[1], wt_nodes[2], meta["Q_fwd"][(0, 1, 1)][0][2], meta["Q_rev"][(0, 1, 1)][0][2]}
    assert not verify_raw_solution(num_v, A, B, adj, I_map, colors, S_bad_z1, K)
    # Check z_4 on Q_fwd fails (w_3 requires v > 3)
    S_bad_z4 = {z_nodes[4], wt_nodes[2], meta["Q_fwd"][(0, 1, 1)][0][2], meta["Q_rev"][(0, 1, 1)][0][2]}
    assert not verify_raw_solution(num_v, A, B, adj, I_map, colors, S_bad_z4, K)
    # Check z_2 on Q_fwd + wt_2 on Q_rev passes for (v=2, xi=2)? No: w_2 forces xi <= 1 while wt_2 forces xi >= 2!
    S_bad_z2 = {z_nodes[2], wt_nodes[2], meta["Q_fwd"][(0, 1, 1)][0][2], meta["Q_rev"][(0, 1, 1)][0][2]}
    assert not verify_raw_solution(num_v, A, B, adj, I_map, colors, S_bad_z2, K)
    # Check z_3 on Q_fwd + wt_2 on Q_rev: z_3 gives v >= 3, wt_2 gives v <= 2 -> fails!
    S_bad_z3 = {z_nodes[3], wt_nodes[2], meta["Q_fwd"][(0, 1, 1)][0][2], meta["Q_rev"][(0, 1, 1)][0][2]}
    assert not verify_raw_solution(num_v, A, B, adj, I_map, colors, S_bad_z3, K)
    print("[3/3] Relay-deletion z_b boundary stress check PASSED (4/4)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
