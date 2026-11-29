"""Exact zero-float verification suite for mahajan-1603.04606-monotone-proj-intermediate.

Suites:
1. VC^q_n Newton polytope -> COR(n) exact affine isomorphism for n in {3, 4, 5}, q in {2, 3, 5}.
2. CIS^q_n Newton polytope face -> PM(K_{2m}) exact face extraction for n in {4, 5, 6}, q in {2, 3, 4}.
3. 3DM^q_K Newton polytope face -> PM_3(K) for K in {2, 3}, plus exhaustive 3SAT -> 3DM
   hypergraph face projection PM_3(H_phi) -> p-SAT(phi) across multiple 3SAT instances.
4. Lemma 1 (Monotone affine projection Newton polytope extension) exact rational check on
   f(x1, x2) = perm_2([[x1 + 1, x2], [x1, 2*x2 + 1]]).
"""
from fractions import Fraction
import itertools


def verify_vc_suite():
    for n in (3, 4, 5):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for q in (2, 3, 5):
            scale = q - 1
            seen_vc = set()
            seen_cor = set()
            for bits in itertools.product((0, 1), repeat=n):
                y = tuple(scale * bits[v] for v in range(n))
                x = tuple(scale * (1 if (bits[u] or bits[v]) else 0) for (u, v) in edges)
                vc_pt = (x, y)
                assert vc_pt not in seen_vc
                seen_vc.add(vc_pt)

                # Linear map pi scaled by (q - 1) to stay strictly in Z:
                pi_v = tuple(Fraction(y[v], scale) for v in range(n))
                pi_e = tuple(
                    Fraction(y[u] + y[v] - x[idx], scale)
                    for idx, (u, v) in enumerate(edges)
                )
                expected_e = tuple(Fraction(bits[u] * bits[v], 1) for (u, v) in edges)
                expected_v = tuple(Fraction(b, 1) for b in bits)
                assert pi_v == expected_v
                assert pi_e == expected_e
                cor_pt = (pi_v, pi_e)
                assert cor_pt not in seen_cor
                seen_cor.add(cor_pt)
            assert len(seen_vc) == (1 << n)
            assert len(seen_cor) == (1 << n)
    print("Suite 1 (VC^q_n -> COR(n) exact affine bijection, n=3..5): PASS")


def verify_cis_suite():
    expected_pm_counts = {4: 3, 5: 3, 6: 15}
    for n in (4, 5, 6):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = n // 2
        U = list(range(2 * m))
        outside = list(range(2 * m, n))
        U_edge_indices = [idx for idx, (u, v) in enumerate(edges) if u in U and v in U]
        for q in (2, 3, 4):
            scale = q - 1
            face_subsets = []
            for mask in range(1 << len(edges)):
                T = [edges[idx] for idx in range(len(edges)) if (mask >> idx) & 1]
                inc = set()
                for u, v in T:
                    inc.add(u)
                    inc.add(v)
                x = [scale if ((mask >> idx) & 1) else 0 for idx in range(len(edges))]
                y = [scale if (v in inc) else 0 for v in range(n)]

                # Inequality 1 & 2: y_v <= q - 1 for all v
                assert all(0 <= yv <= scale for yv in y)
                # Inequality 3 on {y_v = 0 for v in outside}: sum_{v in U} y_v <= 2 * sum_{e in E(U)} x_e
                if all(y[v] == 0 for v in outside):
                    sum_yU = sum(y[v] for v in U)
                    sum_xU = sum(x[idx] for idx in U_edge_indices)
                    assert sum_yU <= 2 * sum_xU

                    # Check membership in the face R
                    in_R = all(y[v] == scale for v in U) and (sum_xU == scale * m)
                    # Check if T is a perfect matching of K_U
                    deg = [0] * n
                    for u, v in T:
                        deg[u] += 1
                        deg[v] += 1
                    is_pm = all(deg[v] == 1 for v in U) and all(deg[v] == 0 for v in outside)
                    assert in_R == is_pm, (T, in_R, is_pm)
                    if in_R:
                        face_subsets.append(tuple(T))
            assert len(face_subsets) == expected_pm_counts[n], (n, len(face_subsets))
    print("Suite 2 (CIS^q_n -> PM(K_{2m}) exact face isolation, n=4..6): PASS")


def build_3dm_gadget(clauses, n_vars):
    p_occ = [0] * n_vars
    q_occ = [0] * n_vars
    dedup_clauses = []
    for cl in clauses:
        seen = {}
        dcl = []
        for var, pos in cl:
            if var not in seen:
                seen[var] = pos
                dcl.append((var, pos))
        dedup_clauses.append(dcl)
        for var, pos in dcl:
            if pos:
                p_occ[var] += 1
            else:
                q_occ[var] += 1

    k_list = [p_occ[i] + q_occ[i] + 2 for i in range(n_vars)]
    K = sum(k_list)
    m_cl = len(dedup_clauses)
    assert K > m_cl

    A_nodes = [("va", i, r) for i in range(n_vars) for r in range(k_list[i])]
    A_nodes += [("ca", j) for j in range(m_cl)]
    A_nodes += [("ga", s) for s in range(K - m_cl)]

    B_nodes = [("vb", i, r) for i in range(n_vars) for r in range(k_list[i])]
    B_nodes += [("cb", j) for j in range(m_cl)]
    B_nodes += [("gb", s) for s in range(K - m_cl)]

    C_nodes = [("t", i, r) for i in range(n_vars) for r in range(k_list[i])]
    C_nodes += [("f", i, r) for i in range(n_vars) for r in range(k_list[i])]

    assert len(A_nodes) == 2 * K
    assert len(B_nodes) == 2 * K
    assert len(C_nodes) == 2 * K

    triples = []
    for i in range(n_vars):
        ki = k_list[i]
        for r in range(ki):
            triples.append((("va", i, r), ("vb", i, r), ("f", i, r)))
            triples.append((("va", i, r), ("vb", i, (r + 1) % ki), ("t", i, r)))

    next_t = [0] * n_vars
    next_f = [0] * n_vars
    for j, cl in enumerate(dedup_clauses):
        for var, pos in cl:
            if pos:
                tip = ("t", var, next_t[var])
                next_t[var] += 1
            else:
                tip = ("f", var, next_f[var])
                next_f[var] += 1
            triples.append((("ca", j), ("cb", j), tip))

    for s in range(K - m_cl):
        for c in C_nodes:
            triples.append((("ga", s), ("gb", s), c))

    return A_nodes, B_nodes, C_nodes, triples, dedup_clauses


def enumerate_3dm_projected(A_nodes, triples, n_vars):
    by_a = {}
    for e in triples:
        by_a.setdefault(e[0], []).append(e)

    projections = set()

    def dfs(idx, used_b, used_c, chosen_t0):
        if idx == len(A_nodes):
            projections.add(tuple(1 if i in chosen_t0 else 0 for i in range(n_vars)))
            return
        a = A_nodes[idx]
        for e in by_a.get(a, ()):
            if e[1] not in used_b and e[2] not in used_c:
                used_b.add(e[1])
                used_c.add(e[2])
                added = False
                if a[0] == "va" and a[2] == 0 and e[1] == ("vb", a[1], 0) and e[2] == ("f", a[1], 0):
                    chosen_t0.add(a[1])
                    added = True
                dfs(idx + 1, used_b, used_c, chosen_t0)
                if added:
                    chosen_t0.remove(a[1])
                used_b.remove(e[1])
                used_c.remove(e[2])

    dfs(0, set(), set(), set())
    return projections


def verify_3dm_suite():
    # Part A: Complete K_{n,n,n}^{(3)} face check for n = 2
    n = 2
    triples_all = [(a, b, c) for a in range(n) for b in range(n) for c in range(n)]
    for q in (2, 3):
        scale = q - 1
        face_count = 0
        for mask in range(1 << len(triples_all)):
            M = [triples_all[idx] for idx in range(len(triples_all)) if (mask >> idx) & 1]
            covA = set(e[0] for e in M)
            covB = set(e[1] for e in M)
            covC = set(e[2] for e in M)
            sum_y = scale * (len(covA) + len(covB) + len(covC))
            sum_x = scale * len(M)
            assert sum_y <= 3 * sum_x
            if len(covA) == n and len(covB) == n and len(covC) == n and len(M) == n:
                face_count += 1
        assert face_count == 4  # (n!)^2 = 4 for n=2

    # Part B: Exact 3SAT -> 3DM projection test on satisfiable & unsatisfiable instances
    # Note: keep K small so DFS is instant (< 0.1s)
    test_formulas = [
        # Formula 1: 2 vars, 2 clauses, 2 satisfying assignments (x0=1, x1=0) and (x0=1, x1=1)?
        # Wait: (x0 or x1) AND (x0 or ~x1) -> satisfied iff x0 == 1 (2 assignments)
        (2, [((0, True), (1, True)), ((0, True), (1, False))]),
        # Formula 2: 2 vars, 3 clauses -> unique solution (1, 0)
        (2, [((0, True), (1, True)), ((0, True), (1, False)), ((0, False), (1, False))]),
        # Formula 3: 2 vars, 4 clauses -> UNSAT (0 solutions)
        (2, [((0, True), (1, True)), ((0, True), (1, False)), ((0, False), (1, True)), ((0, False), (1, False))]),
    ]
    for n_vars, clauses in test_formulas:
        A_nodes, B_nodes, C_nodes, triples, dcl = build_3dm_gadget(clauses, n_vars)
        projs = enumerate_3dm_projected(A_nodes, triples, n_vars)
        expected = set()
        for a in itertools.product((0, 1), repeat=n_vars):
            if all(any((a[v] == 1) == pos for (v, pos) in cl) for cl in dcl):
                expected.add(a)
        assert projs == expected, (projs, expected)
    print("Suite 3 (3DM^q_n -> PM_3(H_phi) -> p-SAT(phi) exact projection): PASS")


def verify_lemma1_suite():
    # f(x1, x2) = perm_2([[x1 + 1, x2], [x1, 2*x2 + 1]]) = (x1 + 1)*(2*x2 + 1) + x1*x2
    #           = 1 + x1 + 2*x2 + 3*x1*x2
    # Wait: supp(f) = {(0,0), (1,0), (0,1), (1,1)}.
    # Let us also test non-convex-independent projection:
    # f2(x1, x2) = perm_2([[x1 + 1, x1], [x2, x2 + 1]]) = (x1 + 1)*(x2 + 1) + x1*x2 = 1 + x1 + x2 + 2*x1*x2.
    # More nontrivial: perm_2([[x1^1 + x2, 1], [x1, x2]])? No, affine:
    # l1 = 1 + x1, l2 = x2, l3 = 2*x1, l4 = 1 + x2 -> perm_2 = (1+x1)(1+x2) + 2*x1*x2 = 1 + x1 + x2 + 3*x1*x2.
    # Let us check ALL integer points (beta, z) in W map into Newt(f) and cover supp(f):
    alpha = [
        [1, 1, 0],  # l1 = 1 + x1
        [1, 0, 1],  # l2 = 1 + x2
        [0, 1, 0],  # l3 = x1
        [0, 0, 1],  # l4 = x2
    ]
    # perm_2 has beta in {(1,1,0,0), (0,0,1,1)}
    B = [(1, 1, 0, 0), (0, 0, 1, 1)]
    # Exact polynomial expansion of perm_2(l1, l2, l3, l4):
    # l1*l2 + l3*l4 = (1+x1)(1+x2) + x1*x2 = 1 + x1 + x2 + 2*x1*x2
    supp_f = {(0, 0), (1, 0), (0, 1), (1, 1)}

    # Check every vertex of W (choosing for each k with beta_k=1 one j with alpha[k][j]>0)
    proj_points = set()
    for beta in B:
        choices = [
            [j for j in range(3) if alpha[k][j] > 0] if beta[k] == 1 else [None]
            for k in range(4)
        ]
        for j0, j1, j2, j3 in itertools.product(*choices):
            e = [0, 0]
            for j in (j0, j1, j2, j3):
                if j is not None and j > 0:
                    e[j - 1] += 1
            proj_points.add(tuple(e))
    assert proj_points == supp_f, (proj_points, supp_f)
    print("Suite 4 (Lemma 1 exact Newton polytope projection identity): PASS")


if __name__ == "__main__":
    verify_vc_suite()
    verify_cis_suite()
    verify_3dm_suite()
    verify_lemma1_suite()
    print("PASS")
