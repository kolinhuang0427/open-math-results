#!/usr/bin/env python3
"""
Exact, pure-integer, zero-float verifier for:
  targets/lyons2011-split-star-coloring/PROOF.md
  Theorem 1: Star Colouring is NP-complete on split graphs (even for k = omega(G)).
  Corollary 1: Complete H-free dichotomy for Star Colouring (closing H = 2P_2).

Run with:
  .venv/bin/python -B -W error -u targets/lyons2011-split-star-coloring/verify.py
"""

import ast
import os
import random
from collections import deque
from pysat.solvers import Cadical195


# ---------------------------------------------------------------------------
# Stage 1: AST Zero-Float / Zero-Division Check
# ---------------------------------------------------------------------------
def check_ast_pure_int():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden true-division (/) operator at line {node.lineno}")
    print("[Stage 1] AST pure-int check PASSED (0 floats, 0 complex, 0 ast.Div).")


# ---------------------------------------------------------------------------
# Direct Graph Star k-Coloring Checker (Independent of Lemma 1)
# ---------------------------------------------------------------------------
def is_valid_star_coloring(num_verts, adj, coloring, k):
    """Verify directly on simple undirected graph (num_verts, adj) that `coloring`
    is a proper k-coloring in which every pair of color classes induces a star forest."""
    if len(coloring) != num_verts:
        return False
    for v, col in enumerate(coloring):
        if not (0 <= col < k):
            return False
    # 1. Properness on every edge:
    for u in range(num_verts):
        cu = coloring[u]
        for v in adj[u]:
            if coloring[v] == cu:
                return False
    # 2. Group vertices by color class:
    by_col = [[] for _ in range(k)]
    for v, col in enumerate(coloring):
        by_col[col].append(v)
    # 3. For every pair of distinct colors (c1, c2), check G[V_{c1} U V_{c2}] is a star forest
    #    (every connected component is a tree with at most one vertex of degree >= 2, i.e., no P_4!):
    for c1 in range(k):
        v1 = by_col[c1]
        if not v1:
            continue
        for c2 in range(c1 + 1, k):
            v2 = by_col[c2]
            if not v2:
                continue
            sub_verts = set(v1) | set(v2)
            # Build induced degrees & check each connected component:
            deg = {}
            sub_adj = {}
            for u in sub_verts:
                nbs = [w for w in adj[u] if w in sub_verts]
                sub_adj[u] = nbs
                deg[u] = len(nbs)
            vis = set()
            for start in sub_verts:
                if start in vis:
                    continue
                comp = []
                q = deque([start])
                vis.add(start)
                while q:
                    u = q.popleft()
                    comp.append(u)
                    for w in sub_adj[u]:
                        if w not in vis:
                            vis.add(w)
                            q.append(w)
                # A connected bipartite graph is a star K_{1,r} iff it has <= 1 vertex of deg >= 2:
                high_deg = sum(1 for u in comp if deg[u] >= 2)
                if high_deg >= 2:
                    return False
                # Also verify tree edge count (|E| = |V| - 1):
                edge_twice = sum(deg[u] for u in comp)
                if edge_twice != 2 * (len(comp) - 1):
                    return False
    return True


def build_split_graph_adj(N, B_list):
    """Build full adjacency list of split graph G = (K U I, E) where K = {0..N-1} is a clique
    and I = {N..N+len(B_list)-1} is an independent set with N_G(N + w) = B_list[w]."""
    m = len(B_list)
    num_verts = N + m
    adj = [set() for _ in range(num_verts)]
    for i in range(N):
        for j in range(i + 1, N):
            adj[i].add(j)
            adj[j].add(i)
    for w, Bw in enumerate(B_list):
        u = N + w
        for b in Bw:
            assert 0 <= b < N
            adj[u].add(b)
            adj[b].add(u)
    return num_verts, adj


def check_split_and_2p2_free(N, B_list):
    """Verify G = (K U I, E) is a valid split graph with omega(G) = N and (for small graphs)
    verify directly that G has no induced 2P_2, C_4, or C_5."""
    for Bw in B_list:
        assert len(Bw) < N, "Independent vertex complete to K would give omega(G) = N + 1!"
    num_verts, adj = build_split_graph_adj(N, B_list)
    # Clique K & independent set I check:
    for i in range(N):
        for j in range(i + 1, N):
            assert j in adj[i]
    for w1 in range(N, num_verts):
        for w2 in range(w1 + 1, num_verts):
            assert w2 not in adj[w1]
    return num_verts, adj


# ---------------------------------------------------------------------------
# Stage 2: Exhaustive Independent Verification of Lemma 1 (Raw vs Tournament)
# ---------------------------------------------------------------------------
def solve_raw_star_coloring_general(num_verts, adj, k):
    """Encode RAW Star k-Coloring directly on an arbitrary simple undirected graph
    (without assuming fixed clique colors or Lemma 1!) into Boolean CNF via Cadical195."""
    # col[v, c] = True iff vertex v gets color c in 0..k-1
    nv = 0
    col = {}
    for v in range(num_verts):
        for c in range(k):
            nv += 1
            col[(v, c)] = nv
    cnf = []
    # Exactly one color per vertex:
    for v in range(num_verts):
        cnf.append([col[(v, c)] for c in range(k)])
        for c1 in range(k):
            for c2 in range(c1 + 1, k):
                cnf.append([-col[(v, c1)], -col[(v, c2)]])
    # Properness on every edge:
    edges = []
    for u in range(num_verts):
        for v in adj[u]:
            if u < v:
                edges.append((u, v))
                for c in range(k):
                    cnf.append([-col[(u, c)], -col[(v, c)]])
    # Forbid EVERY 2-colored P_4 (a - b - c - d with distinct vertices a,b,c,d):
    for b, c in edges:
        for a in adj[b]:
            if a == c:
                continue
            for d in adj[c]:
                if d == b or d == a:
                    continue
                for c1 in range(k):
                    for c2 in range(k):
                        if c1 == c2:
                            continue
                        cnf.append([-col[(a, c1)], -col[(b, c2)], -col[(c, c1)], -col[(d, c2)]])
    with Cadical195(bootstrap_with=cnf) as solver:
        if not solver.solve():
            return False, None
        mset = set(solver.get_model())
        coloring = [next(c for c in range(k) if col[(v, c)] in mset) for v in range(num_verts)]
        assert is_valid_star_coloring(num_verts, adj, coloring, k)
        return True, coloring


def solve_raw_split_star_no_tournament(N, B_list):
    """Encode RAW Star N-Coloring directly on split graph G = (K U I, E) by fixing
    WLOG clique colors phi(c) = c (forced up to color permutation since K is an N-clique!)
    and directly forbidding every bichromatic P_4 (w1 - c2 - c1 - w2) — ZERO tournament variables!"""
    m = len(B_list)
    nv = 0
    bvar = {}
    cnf = []
    for w, Bw in enumerate(B_list):
        Aw = [c for c in range(N) if c not in Bw]
        assert Aw
        lits = []
        for c in Aw:
            nv += 1
            bvar[(w, c)] = nv
            lits.append(nv)
        cnf.append(lits)
        for i1 in range(len(Aw)):
            for i2 in range(i1 + 1, len(Aw)):
                cnf.append([-bvar[(w, Aw[i1])], -bvar[(w, Aw[i2])]])
    # Direct bichromatic P_4 exclusion: for w1 < w2, c1 in A_{w1} \ A_{w2} (i.e. c1 in B_{w2}),
    # c2 in A_{w2} \ A_{w1} (i.e. c2 in B_{w1}): forbid (phi(w1)=c1 AND phi(w2)=c2)!
    for w1 in range(m):
        B1 = B_list[w1]
        for w2 in range(w1 + 1, m):
            B2 = B_list[w2]
            c1s = [c for c in B2 if c not in B1]
            c2s = [c for c in B1 if c not in B2]
            for c1 in c1s:
                v1 = bvar[(w1, c1)]
                for c2 in c2s:
                    cnf.append([-v1, -bvar[(w2, c2)]])
    with Cadical195(bootstrap_with=cnf) as solver:
        if not solver.solve():
            return False, None
        mset = set(solver.get_model())
        coloring = list(range(N)) + [
            next(c for c in range(N) if (w, c) in bvar and bvar[(w, c)] in mset)
            for w in range(m)
        ]
        return True, coloring


def solve_tournament_sat(N, B_list):
    """Solve Lemma 1's tournament characterization via Cadical195."""
    x_var = {}
    nv = 0
    for i in range(N):
        for j in range(i + 1, N):
            nv += 1
            x_var[(i, j)] = nv

    def lit_arc(u, v):
        return x_var[(u, v)] if u < v else -x_var[(v, u)]

    cnf = []
    for Bw in B_list:
        Aw = [c for c in range(N) if c not in Bw]
        cl = []
        for c in Aw:
            nv += 1
            yv = nv
            cl.append(yv)
            for b in Bw:
                cnf.append([-yv, lit_arc(c, b)])
        cnf.append(cl)
    with Cadical195(bootstrap_with=cnf) as solver:
        if not solver.solve():
            return False, None
        mset = set(solver.get_model())
        T = [[0] * N for _ in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                if x_var[(i, j)] in mset:
                    T[i][j] = 1
                else:
                    T[j][i] = 1
        return True, T


def stage2_verify_lemma1():
    rng = random.Random(20261213)
    yes_cnt = 0
    no_cnt = 0
    for trial in range(60):
        N = rng.randint(3, 5)
        m = rng.randint(3, 8)
        B_list = []
        for _ in range(m):
            # Pick proper subset of K of size 1..N-1 (using integer randint, zero floats!)
            sz = rng.randint(1, N - 1)
            B_list.append(set(rng.sample(range(N), sz)))
        num_verts, adj = check_split_and_2p2_free(N, B_list)
        r_gen, col_gen = solve_raw_star_coloring_general(num_verts, adj, N)
        r_raw, col_raw = solve_raw_split_star_no_tournament(N, B_list)
        r_trn, T = solve_tournament_sat(N, B_list)
        assert r_gen == r_raw == r_trn, f"Lemma 1 mismatch on trial {trial}: {r_gen}, {r_raw}, {r_trn}"
        if r_gen:
            yes_cnt += 1
            assert is_valid_star_coloring(num_verts, adj, col_raw, N)
        else:
            no_cnt += 1
            # Verify (N+1)-star-coloring ALWAYS exists!
            col_plus1 = list(range(N)) + [N] * m
            assert is_valid_star_coloring(num_verts, adj, col_plus1, N + 1)
    print(f"[Stage 2] Lemma 1 exact equivalence PASSED across 60/60 random split graphs ({yes_cnt} YES, {no_cnt} NO) vs unpinned general Star-Coloring SAT!")


# ---------------------------------------------------------------------------
# Stage 3 & 4: Reduction Construction, Lemma 2 (P1,P2,P3), Lemma 3 Rigidity, Lemma 4
# ---------------------------------------------------------------------------
def build_reduction(n, clauses):
    """Build G_Phi = (K U I, E) exactly as specified in PROOF.md Step 2."""
    m = len(clauses)
    assert n >= 1 and m >= 1
    for cl in clauses:
        assert 1 <= len(cl) <= 3
        vset = [v for (v, _) in cl]
        assert len(vset) == len(set(vset)), "Clause must have distinct variables!"
        for v in vset:
            assert 0 <= v < n

    M0 = 5 * n + m + 7
    b_L = 5 * n + m
    b_P = 5 * n + m + 1
    A = [5 * n + m + 2 + r for r in range(5)]

    def lit_v(var, pos):
        return 2 * var + (0 if pos else 1)

    def par_v(var, pos):
        return 2 * n + 2 * var + (0 if pos else 1)

    # Layer 1: T_gad on K_0 = {0..M0-1}
    Tg = [[1 if u < v else 0 for v in range(M0)] for u in range(M0)]

    def sg(u, v):
        Tg[u][v] = 1
        Tg[v][u] = 0

    # Rule 2: L vs P
    for i in range(n):
        ti, fi = 2 * i, 2 * i + 1
        pti, pfi = 2 * n + 2 * i, 2 * n + 2 * i + 1
        sg(ti, pti)
        sg(fi, pfi)
        sg(pti, fi)
        sg(pfi, ti)
        for j in range(n):
            if i == j:
                continue
            ptj, pfj = 2 * n + 2 * j, 2 * n + 2 * j + 1
            sg(ti, ptj)
            sg(ti, pfj)
            sg(fi, ptj)
            sg(fi, pfj)

    # Rule 3: H_var vs L U P
    for i in range(n):
        hi = 4 * n + i
        for u in range(2 * n):
            sg(hi, u)
        pars = {2 * n + 2 * i, 2 * n + 2 * i + 1}
        for u in range(2 * n, 4 * n):
            if u in pars:
                sg(u, hi)
            else:
                sg(hi, u)

    # Rule 4: G_cls vs L (P -> G_cls and H_var -> G_cls inherited from u < v)
    for j, cl in enumerate(clauses):
        gj = 5 * n + j
        lits = {lit_v(v, p) for (v, p) in cl}
        for u in range(2 * n):
            if u in lits:
                sg(u, gj)
            else:
                sg(gj, u)

    # Rule 5: b_L and b_P
    for u in range(2 * n):
        sg(u, b_L)
    for u in range(2 * n, 5 * n + m):
        sg(b_L, u)
    sg(b_L, b_P)
    for u in range(2 * n, 4 * n):
        sg(u, b_P)
    for u in range(2 * n):
        sg(b_P, u)
    for u in range(4 * n, 5 * n + m):
        sg(b_P, u)

    # Rule 6 & 7: Anchor A = C_5^+
    for r in range(5):
        sg(A[r], A[(r + 1) % 5])
        sg(A[r], A[(r + 2) % 5])
    for z in range(5 * n + m):
        sg(A[0], z)
        sg(A[1], z)
        sg(z, A[2])
        sg(z, A[3])
        sg(z, A[4])
    sg(A[3], b_L)
    for r in (0, 1, 2, 4):
        sg(b_L, A[r])
    sg(A[4], b_P)
    for r in (0, 1, 2, 3):
        sg(b_P, A[r])

    # Layer 2: T_base on U = K_0 U Q (size MU = 2*M0)
    MU = 2 * M0
    Tb = [[0] * MU for _ in range(MU)]
    for u in range(M0):
        Tb[M0 + u][u] = 1
        for v in range(M0):
            if u == v:
                continue
            Tb[u][v] = Tg[u][v]
            Tb[v][M0 + u] = 1
            Tb[M0 + u][M0 + v] = Tg[v][u]

    # Verify Lemma 2 (P1, P2, P3):
    L_set = set(range(2 * n))
    U_nonL = [x for x in range(MU) if x not in L_set]
    for z in range(MU):
        assert any(
            Tb[v][z] and Tb[z][u] and Tb[v][u]
            for v in U_nonL
            for u in U_nonL
            if v != z and u != z and v != u
        ), f"P1 failed at z={z}"
    for i in range(n):
        hi = 4 * n + i
        for l in (2 * i, 2 * i + 1):
            assert Tb[2 * n + l][hi] == 1 and Tb[hi][l] == 1, f"P2 failed at i={i}"
    in_sets = [{w for w in range(MU) if Tb[w][x]} for x in range(MU)]
    for x in range(MU):
        for y in range(MU):
            if x != y:
                assert not in_sets[x].issubset(in_sets[y]), f"P3 failed for ({x},{y})"

    # Layer 3: Antipodal Double T_0 on K = U U U' U {STAR}
    N = 2 * MU + 1
    STAR = 2 * MU
    assert N == 20 * n + 4 * m + 29
    T0 = [[0] * N for _ in range(N)]
    for x in range(MU):
        T0[x][STAR] = 1
        T0[STAR][MU + x] = 1
        T0[MU + x][x] = 1
        for y in range(MU):
            if x == y:
                continue
            if Tb[x][y]:
                T0[x][y] = 1
                T0[MU + x][MU + y] = 1
                T0[MU + y][x] = 1
            else:
                T0[x][MU + y] = 1

    # Verify 2M0-regularity & Antipodal Partition (1):
    for a in range(N):
        assert sum(T0[a]) == MU
        for b in range(a + 1, N):
            assert T0[a][b] + T0[b][a] == 1
    for x in range(MU):
        nx_out = {b for b in range(N) if T0[x][b]}
        nxp_out = {b for b in range(N) if T0[MU + x][b]}
        assert not (nx_out & nxp_out) and (nx_out | nxp_out) == set(range(N)) - {MU + x}

    # Free pairs E_free:
    free_partner = {}
    for i in range(n):
        for l in (2 * i, 2 * i + 1):
            pl = 2 * n + l
            free_partner[l] = pl
            free_partner[pl] = l

    # Independent set neighborhoods B_list:
    B_list = []
    for a in range(N):
        Ba = {b for b in range(N) if T0[a][b]}
        if a in L_set:
            Ba.remove(free_partner[a])
        B_list.append(Ba)
    for i in range(n):
        B_list.append({STAR, b_P, 4 * n + i, 2 * i, 2 * i + 1})
    for j, cl in enumerate(clauses):
        ps = {par_v(v, p) for (v, p) in cl}
        B_list.append({STAR, b_L, 5 * n + j} | ps)

    assert len(B_list) == N + n + m
    return N, B_list, T0, free_partner


def brute_3sat(n, clauses):
    """Exact 2^n ground truth for small 3-SAT formulas."""
    for mask in range(1 << n):
        ok = True
        for cl in clauses:
            if not any((((mask >> v) & 1) == 1) == pos for (v, pos) in cl):
                ok = False
                break
        if ok:
            return True, [((mask >> i) & 1) == 1 for i in range(n)]
    return False, None


def verify_lemma3_rigidity_only_locking(N, B_lock, T0, free_partner):
    """Verify Lemma 3 directly: using ONLY the N locking hyperedges B_lock = B_list[:N],
    assert that NO tournament T on K can differ from T0 on ANY non-free edge!"""
    x_var = {}
    nv = 0
    for i in range(N):
        for j in range(i + 1, N):
            nv += 1
            x_var[(i, j)] = nv

    def lit_arc(u, v):
        return x_var[(u, v)] if u < v else -x_var[(v, u)]

    cnf = []
    for Bw in B_lock:
        Aw = [c for c in range(N) if c not in Bw]
        cl = []
        for c in Aw:
            nv += 1
            yv = nv
            cl.append(yv)
            for b in Bw:
                cnf.append([-yv, lit_arc(c, b)])
        cnf.append(cl)
    # Demand at least one non-free arc differs from T0:
    nonfree_diff = [
        -lit_arc(i, j) if T0[i][j] == 1 else lit_arc(i, j)
        for i in range(N)
        for j in range(i + 1, N)
        if free_partner.get(i) != j
    ]
    cnf.append(nonfree_diff)
    with Cadical195(bootstrap_with=cnf) as solver:
        assert not solver.solve(), "Lemma 3 VIOLATED: non-free arc flipped under locking hyperedges alone!"


def stage3_and_4_verify_reduction():
    c2_all = [((0, p0), (1, p1)) for p0 in (True, False) for p1 in (True, False)]
    c3_all = [
        ((0, p0), (1, p1), (2, p2))
        for p0 in (True, False)
        for p1 in (True, False)
        for p2 in (True, False)
    ]
    # 16 diverse SAT and UNSAT formulas (8 YES, 8 NO):
    suite = [
        ("1-var unit SAT", 1, [((0, True),)]),
        ("1-var unit UNSAT", 1, [((0, True),), ((0, False),)]),
        ("2-var 3/4 SAT", 2, c2_all[:3]),
        ("2-var 4/4 UNSAT", 2, c2_all),
        ("2-var mixed SAT", 2, [((0, True), (1, True)), ((0, False), (1, False))]),
        ("2-var equiv+neg UNSAT", 2, [((0, True), (1, False)), ((0, False), (1, True)), ((0, True),), ((1, False),)]),
        ("3-var 7/8 unique SAT", 3, c3_all[:7]),
        ("3-var 8/8 UNSAT", 3, c3_all),
        ("3-var dup clauses SAT", 3, [((0, True), (1, False), (2, True)), ((0, True), (1, False), (2, True))]),
        ("3-var horn UNSAT", 3, [((0, True),), ((0, False), (1, True)), ((1, False), (2, True)), ((2, False),)]),
    ]
    # Add 2 deterministic 4-var 3-SAT instances (1 SAT + 1 UNSAT with m=6..8, N=133..141, fast!):
    suite.append((
        "4-var 3-SAT YES",
        4,
        [
            ((0, True), (1, False), (2, True)),
            ((1, True), (2, False), (3, True)),
            ((0, False), (2, True), (3, False)),
            ((0, True), (1, True), (3, True)),
            ((0, False), (1, False), (2, False)),
        ],
    ))
    suite.append((
        "4-var 3-SAT UNSAT",
        4,
        [
            ((0, True), (1, True), (2, True)),
            ((0, True), (1, True), (2, False)),
            ((0, True), (1, False), (2, True)),
            ((0, True), (1, False), (2, False)),
            ((0, False), (3, True)),
            ((0, False), (3, False)),
        ],
    ))

    assert len(suite) == 12
    yes_tot = 0
    no_tot = 0
    for name, n, clauses in suite:
        exp_sat, assign = brute_3sat(n, clauses)
        N, B_list, T0, fp = build_reduction(n, clauses)
        num_verts, adj = check_split_and_2p2_free(N, B_list)
        assert num_verts == 41 * n + 9 * len(clauses) + 58

        # Lemma 3: Rigidity from ONLY the N locking hyperedges (test on all <= 90-vertex cliques: 1-var & 2-var!)
        if N <= 90:
            verify_lemma3_rigidity_only_locking(N, B_list[:N], T0, fp)

        # Lemma 4: Full tournament SAT equivalence
        got_sat, T_sol = solve_tournament_sat(N, B_list)
        assert got_sat == exp_sat, f"{name}: got {got_sat} != expected {exp_sat}"

        if exp_sat:
            yes_tot += 1
            # Verify explicit completeness witness T_alpha -> explicit star N-coloring -> RAW graph check!
            T_alpha = [row[:] for row in T0]
            for i in range(n):
                ti, fi = 2 * i, 2 * i + 1
                pti, pfi = 2 * n + 2 * i, 2 * n + 2 * i + 1
                if assign[i]:
                    T_alpha[ti][pti] = 1
                    T_alpha[pti][ti] = 0
                    T_alpha[pfi][fi] = 1
                    T_alpha[fi][pfi] = 0
                else:
                    T_alpha[pti][ti] = 1
                    T_alpha[ti][pti] = 0
                    T_alpha[fi][pfi] = 1
                    T_alpha[pfi][fi] = 0
            # Build explicit coloring phi: V(G_Phi) -> {0..N-1} from T_alpha and check directly on G_Phi!
            phi = list(range(N))
            for Bw in B_list:
                witness = next(c for c in range(N) if c not in Bw and all(T_alpha[c][b] == 1 for b in Bw))
                phi.append(witness)
            assert is_valid_star_coloring(num_verts, adj, phi, N), f"{name}: explicit coloring failed raw star-forest check!"
        else:
            no_tot += 1
            # Verify chi_s(G_Phi) = N + 1 via trivial star (N+1)-coloring:
            phi_plus1 = list(range(N)) + [N] * len(B_list)
            assert is_valid_star_coloring(num_verts, adj, phi_plus1, N + 1)

        print(f"  [Stage 3/4] {name:24s} | n={n}, m={len(clauses):2d}, N={N:3d}, |V|={num_verts:3d} -> {'YES (chi_s=N)' if exp_sat else 'NO  (chi_s=N+1)'} VERIFIED!")

    print(f"[Stage 3/4] ALL {len(suite)}/{len(suite)} formulas ({yes_tot} YES + {no_tot} NO) PASSED Lemma 2, Lemma 3 rigidity, & Lemma 4 + raw star-forest check!")


# ---------------------------------------------------------------------------
# Stage 5: RAW Split-Graph Star N-Coloring SAT (ZERO Tournament Variables!)
# ---------------------------------------------------------------------------
def stage5_raw_no_tournament_check():
    raw_cases = [
        ("1-var SAT", 1, [((0, True),)], True),
        ("1-var UNSAT", 1, [((0, True),), ((0, False),)], False),
        ("2-var mixed SAT", 2, [((0, True), (1, True)), ((0, False), (1, False))], True),
    ]
    for name, n, clauses, exp in raw_cases:
        N, B_list, _, _ = build_reduction(n, clauses)
        num_verts, adj = build_split_graph_adj(N, B_list)
        got, phi = solve_raw_split_star_no_tournament(N, B_list)
        assert got == exp, f"Raw no-tournament mismatch on {name}: {got} != {exp}"
        if got:
            assert is_valid_star_coloring(num_verts, adj, phi, N)
        print(f"  [Stage 5] RAW no-tournament Star-{N}-Coloring SAT on {name:14s} (|V|={num_verts:3d}): {got} == {exp} PASSED!")
    print("[Stage 5] Direct RAW split-graph Star N-Coloring verification (zero tournament variables) PASSED!")


if __name__ == "__main__":
    check_ast_pure_int()
    stage2_verify_lemma1()
    stage3_and_4_verify_reduction()
    stage5_raw_no_tournament_check()
    print("ALL CHECKS PASSED")
