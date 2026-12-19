"""Independent zero-float & raw graph Star Colouring CP-SAT verifier for lyons2011-split-star-coloring.

Written strictly from PROOF.md before reading verify.py.
Uses pure Python stdlib int + ortools CP-SAT (zero floats, zero /).
"""

from itertools import product
import random
from ortools.sat.python import cp_model


def tm_sets(M: int):
    A = []
    for i in range(M):
        s = {i}
        for j in range(M):
            if j < i and (i - j == 1 or (i - j) % 2 == 0):
                s.add(j)
            elif j > i and (j - i >= 3 and (j - i) % 2 == 1):
                s.add(j)
        A.append(s)
    # Exact tournament dichotomy
    for i in range(M):
        for j in range(i + 1, M):
            assert (j in A[i]) != (i in A[j])
    return A


def check_lemma1_rigidity():
    for M in range(7, 26):
        A = tm_sets(M)
        # Solve (M1)-(M2) with CP-SAT asking if ANY non-identity valid assignment exists!
        model = cp_model.CpModel()
        x = {(i, c): model.NewBoolVar(f"x_{i}_{c}") for i in range(M) for c in A[i]}
        for i in range(M):
            model.Add(sum(x[(i, c)] for c in A[i]) == 1)
        for i in range(M):
            for j in range(i + 1, M):
                for ci in A[i]:
                    if ci not in A[j]:
                        for cj in A[j]:
                            if cj not in A[i]:
                                model.Add(x[(i, ci)] + x[(j, cj)] <= 1)
        # Require non-identity
        model.Add(sum(x[(i, i)] for i in range(M)) <= M - 1)
        solver = cp_model.CpSolver()
        assert solver.Solve(model) == cp_model.INFEASIBLE, f"T_{M} not rigid!"
    print("  Lemma 1 (T_M exact dichotomy + CP-SAT unique rigidity for ALL M=7..25): PASS")


def build_split_graph(n: int, clauses: list[tuple[tuple[int, bool], tuple[int, bool], tuple[int, bool]]]):
    """Build exact simple connected split graph G(Phi) strictly from PROOF.md §Theorem 1."""
    m = len(clauses)
    M = max(7, m + 2 * n + 2)
    p_pad = M - (m + 2 * n + 2)

    # Clique K names
    L1 = []
    for i in range(n):
        L1.extend([("t", i), ("f", i), ("a", i), ("b", i)])
    L2 = []
    for i in range(n):
        L2.extend([("T", i), ("F", i)])
    L = L1 + L2
    L1_set, L2_set = set(L1), set(L2)

    U = []
    for j in range(m):
        U.append(("c", j))
    for i in range(n):
        U.append(("h1", i))
        U.append(("h2", i))
    U.append(("g2",))
    U.append(("g3",))
    for s_i in range(p_pad):
        U.append(("pad", s_i))
    assert len(U) == M
    U_set = set(U)

    K_list = L1 + L2 + U + [("g",), ("d",)]
    K_set = set(K_list)
    k_idx = {v: idx for idx, v in enumerate(K_list)}

    def lit2(var_i, pos):
        return ("T", var_i) if pos else ("F", var_i)

    def neg1(var_i, pos):
        return ("f", var_i) if pos else ("t", var_i)

    S_blk = {}
    for j, cl in enumerate(clauses):
        S_blk[("c", j)] = L2_set - {lit2(vi, pos) for vi, pos in cl}
    for i in range(n):
        S_blk[("h1", i)] = L1_set - {("t", i), ("a", i)}
        S_blk[("h2", i)] = L1_set - {("f", i), ("b", i)}
    S_blk[("g2",)] = set(L2_set)
    S_blk[("g3",)] = set(L1_set)
    for s_i in range(p_pad):
        S_blk[("pad", s_i)] = set()

    A_tm = tm_sets(M)
    A_rows = {}
    I_list = []
    for i in range(n):
        I_list.extend([("v1", i), ("v2", i)])
        A_rows[("v1", i)] = K_set - {("F", i), ("b", i), ("h1", i), ("g",), ("g2",)}
        A_rows[("v2", i)] = K_set - {("T", i), ("a", i), ("h2", i), ("g",), ("g2",)}
    for j, cl in enumerate(clauses):
        I_list.append(("w", j))
        A_rows[("w", j)] = K_set - ({("g",), ("g3",), ("c", j)} | {neg1(vi, pos) for vi, pos in cl})
    for q in range(M):
        I_list.append(("r", q))
        tm_q = {U[qp] for qp in A_tm[q]}
        A_rows[("r", q)] = tm_q | {("g",)} | (set(L) - S_blk[U[q]])
    I_list.extend([("pg",), ("pd",)])
    A_rows[("pg",)] = set(L) | {("g",), ("d",)}
    A_rows[("pd",)] = U_set | {("d",)}

    # Build raw undirected graph G(Phi)
    nK = len(K_list)
    nI = len(I_list)
    nV = nK + nI
    assert nK == 6 * n + M + 2 and nV == 8 * n + m + 2 * M + 4
    edges = set()
    for a in range(nK):
        for b in range(a + 1, nK):
            edges.add((a, b))
    for i_idx, iv in enumerate(I_list):
        u = nK + i_idx
        ax = A_rows[iv]
        assert 1 <= len(ax) < nK  # ensures omega = nK and deg(u) >= 1
        for kv in K_list:
            if kv not in ax:
                edges.add((k_idx[kv], u))
    return nV, nK, edges, K_list, I_list, A_rows, U


def verify_raw_star_coloring(nV, nK, edges, col):
    assert len(col) == nV and all(0 <= c < nK for c in col)
    adj = [set() for _ in range(nV)]
    for u, v in edges:
        assert col[u] != col[v]
        adj[u].add(v)
        adj[v].add(u)
    # Check no bicoloured P4: for every edge (u, v) with u in I? Just check all pairs of colors!
    by_col = [set() for _ in range(nK)]
    for v, c in enumerate(col):
        by_col[c].add(v)
    for c1 in range(nK):
        for c2 in range(c1 + 1, nK):
            # In G[by_col[c1] u by_col[c2]], every connected component must be a star (at most 1 vertex of deg >= 2)!
            nodes = by_col[c1] | by_col[c2]
            seen = set()
            for st in nodes:
                if st in seen:
                    continue
                comp = []
                stack = [st]
                seen.add(st)
                while stack:
                    x = stack.pop()
                    comp.append(x)
                    for y in adj[x]:
                        if y in nodes and y not in seen:
                            seen.add(y)
                            stack.append(y)
                deg_ge2 = sum(1 for x in comp if sum(1 for y in adj[x] if y in nodes) >= 2)
                assert deg_ge2 <= 1, f"Non-star component on colors ({c1},{c2}): {comp}"


def solve_raw_star_cpsat(nV, nK, edges):
    """Direct RAW graph Star Colouring CaDiCaL SAT (zero Proposition 1, zero Lemma 2 assumptions!).

    Fix clique vertices 0..nK-1 to colors 0..nK-1 (lossless color permutation!),
    let every vertex u in nK..nV-1 pick ANY color in 0..nK-1 not adjacent to it,
    and directly forbid every bicoloured P4 = (u, k2, k1, v)!
    """
    from pysat.solvers import Solver
    adj = [set() for _ in range(nV)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    top = 1
    c_var = {}
    clauses = []
    for u in range(nK, nV):
        allowed = [c for c in range(nK) if c not in adj[u]]
        row = []
        for c in allowed:
            v_id = top; top += 1
            c_var[(u, c)] = v_id
            row.append(v_id)
        clauses.append(row)
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                clauses.append([-row[i], -row[j]])
    # Directly forbid every bicoloured P4 = (u, k2, k1, v) with u, v in I and k1, k2 in K
    for u in range(nK, nV):
        nu = adj[u]
        for v in range(u + 1, nV):
            nv = adj[v]
            k1s = [k1 for k1 in nu - nv if (v, k1) in c_var]
            if not k1s:
                continue
            k2s = [k2 for k2 in nv - nu if (u, k2) in c_var]
            for k1 in k1s:
                vk1 = -c_var[(v, k1)]
                for k2 in k2s:
                    clauses.append([-c_var[(u, k2)], vk1])
    with Solver(name="cadical195", bootstrap_with=clauses) as sol:
        if not sol.solve():
            return False, None
        model = set(sol.get_model())
    col = list(range(nK))
    for u in range(nK, nV):
        picked = [c for c in range(nK) if (u, c) in c_var and c_var[(u, c)] in model]
        assert len(picked) == 1
        col.append(picked[0])
    verify_raw_star_coloring(nV, nK, edges, col)
    return True, col


def solve_3sat(n, clauses):
    for bits in product((False, True), repeat=n):
        if all(any(bits[vi] == pos for vi, pos in cl) for cl in clauses):
            return bits
    return None


def main():
    check_lemma1_rigidity()
    rng = random.Random(20261213)
    cases = [
        ("UNSAT_1v", 1, [((0, True), (0, True), (0, True)), ((0, False), (0, False), (0, False))]),
        ("SAT_1v_taut", 1, [((0, True), (0, False), (0, True))]),
        ("SAT_XOR2", 2, [((0, True), (1, True), (1, True)), ((0, False), (1, False), (1, False))]),
        ("UNSAT_2v", 2, [
            ((0, True), (1, True), (1, True)),
            ((0, True), (1, False), (1, False)),
            ((0, False), (1, True), (1, True)),
            ((0, False), (1, False), (1, False)),
        ]),
        ("SAT_3v", 3, [
            ((0, True), (1, False), (2, True)),
            ((0, False), (1, True), (2, False)),
            ((0, True), (1, True), (2, False)),
        ]),
    ]
    # Add 10 random 3-SAT instances (n=2..4, m=3..8)
    for idx in range(10):
        nv = rng.choice((2, 3, 4))
        mc = rng.randint(3, 8)
        cls = []
        for _ in range(mc):
            cl = tuple((rng.randrange(nv), rng.choice((False, True))) for _ in range(3))
            cls.append(cl)
        cases.append((f"rand_{idx}", nv, cls))

    sat_cnt = 0
    unsat_cnt = 0
    for name, n, cls in cases:
        nV, nK, edges, K_list, I_list, A_rows, U = build_split_graph(n, cls)
        got, col = solve_raw_star_cpsat(nV, nK, edges)
        ans = solve_3sat(n, cls)
        assert got == (ans is not None), f"{name}: got={got}, ans={ans}"
        if got:
            sat_cnt += 1
        else:
            unsat_cnt += 1
    print(f"  Raw graph Star Colouring CP-SAT vs 3-SAT: {len(cases)}/{len(cases)} exact (sat={sat_cnt}, unsat={unsat_cnt}): PASS")
    # Also verify Remark inequality numerically r=1..10
    for r in range(1, 11):
        lhs = r * r * (r * r - 1)
        rhs = 4 * r * r * (r - 1)
        assert (lhs <= rhs) == (r <= 3)
    print("  Remark (2P2-free co-bipartite r<=3 inequality): PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
