#!/usr/bin/env python3
"""
Exact zero-float verification suite for targets/jukna-1203.5414-clique-game/PROOF.md.

All arithmetic is exact integer / fractions.Fraction arithmetic (zero floating point).
Verifies six independent suites matching Lemmas 1-5, Theorem 1, and Corollary 1:
  Suite 1: Pair-conflict graph H_{N,k} construction, star-freeness, exact vertex count,
           SAT verification alpha(H_{N,k}) < M, explicit witness I_0 of size M-1,
           and isolated-vertex padding invariance (Lemma 1 & Section 5).
  Suite 2: Exhaustive verification of the zero-overhead KW^+_{N,k} -> CliqueGame(G_{N,k})
           reduction over ALL (S, chi) pairs for (N,k) in {(3,3),(4,3),(4,4),(5,3)} (Lemma 2).
  Suite 3: End-to-end deterministic protocol tree (with empty-branch pruning) compiled to a
           monotone De Morgan formula of <= 2^c - 1 gates verified exhaustively on all
           K_S and T_chi for (N,k) = (4,3) (Lemma 3).
  Suite 4: Non-uniform Erdős-Rado Sunflower Lemma verification (including empty set and
           singletons), exact verification of Ind_X properties (P1)-(P3) on D = P U N,
           and exact rational verification of the plucking false-positive bound (Lemmas 4-5).
  Suite 5: Exact integer & Fraction verification of ALL Theorem 1 parameter inequalities,
           isolated-vertex padding bounds, and the n >= 2^400 dominance over log_2^2(n).
  Suite 6: Exhaustive verification of the 3/4-shrinkage centroid lemma on ALL rooted
           unary-binary trees up to s = 11 nodes, plus a concrete tree-like CP protocol
           simulation (Corollary 1).
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial
from pysat.card import CardEnc
from pysat.solvers import Cadical195


# ---------------------------------------------------------------------------
# Graph H_{N,k} constructor (matching PROOF.md Section 2 verbatim)
# ---------------------------------------------------------------------------

def build_H(N, k):
    """Build complement graph H_{N,k} = (V_A U V_B, E_H) for N >= k >= 3."""
    assert N >= k >= 3
    verts = []
    A_blocks = {}
    for i, j in combinations(range(1, k + 1), 2):
        blk = []
        for p, q in combinations(range(1, N + 1), 2):
            vid = len(verts)
            verts.append(('A', i, j, p, q))
            blk.append(vid)
        A_blocks[(i, j)] = blk

    B_blocks = {}
    for p, q in combinations(range(1, N + 1), 2):
        blk = []
        for c1, c2 in product(range(1, k), repeat=2):
            vid = len(verts)
            verts.append(('B', p, q, c1, c2))
            blk.append(vid)
        B_blocks[(p, q)] = blk

    n = len(verts)
    edges = []
    deg = [0] * n
    for u in range(n):
        vu = verts[u]
        for v in range(u + 1, n):
            vv = verts[v]
            conflict = False
            if vu[0] == 'A' and vv[0] == 'A':
                _, i1, j1, p1, q1 = vu
                _, i2, j2, p2, q2 = vv
                if (i1, j1) == (i2, j2):
                    conflict = True
                else:
                    phi1 = {i1: p1, j1: q1}
                    phi2 = {i2: p2, j2: q2}
                    for r in set(phi1) & set(phi2):
                        if phi1[r] != phi2[r]:
                            conflict = True
                            break
            elif vu[0] == 'B' and vv[0] == 'B':
                _, p1, q1, c11, c12 = vu
                _, p2, q2, c21, c22 = vv
                if (p1, q1) == (p2, q2):
                    conflict = True
                else:
                    psi1 = {p1: c11, q1: c12}
                    psi2 = {p2: c21, q2: c22}
                    for r in set(psi1) & set(psi2):
                        if psi1[r] != psi2[r]:
                            conflict = True
                            break
            else:
                va, vb = (vu, vv) if vu[0] == 'A' else (vv, vu)
                _, _i, _j, pa, qa = va
                _, pb, qb, c1, c2 = vb
                if (pa, qa) == (pb, qb) and c1 == c2:
                    conflict = True
            if conflict:
                edges.append((u, v))
                deg[u] += 1
                deg[v] += 1

    return verts, A_blocks, B_blocks, edges, deg


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (Exact clique number, star-freeness, witness I_0, padding)
# ---------------------------------------------------------------------------

def suite1_graph_and_clique_number():
    for N, k in [(3, 3), (4, 3), (4, 4), (5, 3), (5, 4)]:
        verts, A_blocks, B_blocks, edges, deg = build_H(N, k)
        n = len(verts)
        M = comb(k, 2) + comb(N, 2)

        # 1. Exact vertex formula (1)
        expected_n = N * (N - 1) * (k - 1) * (3 * k - 2) // 4
        assert n == expected_n, f"Vertex count mismatch: {n} != {expected_n}"

        # 2. Star-freeness of G_{N,k} = complement(H_{N,k}) <-> min deg_H >= 1 (in fact >= 2)
        assert min(deg) >= 2, f"Expected min deg_H >= 2, got {min(deg)}"

        # 3. Verify alpha(H_{N,k}) <= M - 1 via CaDiCaL (both clique-pick & general CardEnc)
        clauses = [[-(u + 1), -(v + 1)] for u, v in edges]
        s_blk = Cadical195(bootstrap_with=clauses)
        for blk in list(A_blocks.values()) + list(B_blocks.values()):
            s_blk.add_clause([u + 1 for u in blk])
        assert not s_blk.solve(), f"Found size-M block IS for ({N},{k})!"
        s_blk.delete()

        # General cardinality encoding >= M (unrestricted by block structure)
        if n <= 100:
            card_M = CardEnc.atleast(lits=list(range(1, n + 1)), bound=M, top_id=n)
            s_gen = Cadical195(bootstrap_with=clauses + card_M.clauses)
            assert not s_gen.solve(), f"Found general size-M IS for ({N},{k})!"
            s_gen.delete()

        # 4. Verify explicit Lemma 1 witness I_0 of size M - 1 directly (no solver)
        vert_to_id = {v: idx for idx, v in enumerate(verts)}
        edge_set = set(edges) | {(v, u) for u, v in edges}
        chi = {}
        chi[1] = 1
        chi[2] = 1
        for r in range(3, k + 1):
            chi[r] = r - 1
        for r in range(k + 1, N + 1):
            chi[r] = 1
        I0 = []
        for i, j in combinations(range(1, k + 1), 2):
            if (i, j) != (1, 2):
                I0.append(vert_to_id[('A', i, j, i, j)])
        for p, q in combinations(range(1, N + 1), 2):
            I0.append(vert_to_id[('B', p, q, chi[p], chi[q])])
        assert len(I0) == M - 1
        assert len(set(I0)) == M - 1
        for u, v in combinations(I0, 2):
            assert (u, v) not in edge_set, f"Witness I_0 has edge ({verts[u]}, {verts[v]})"

        # 5. Isolated-vertex padding check on (3,3) and (4,3): adding r isolated vertices to G
        #    corresponds to adding r universal vertices to H.
        if (N, k) in [(3, 3), (4, 3)]:
            for r_pad in [1, 4]:
                n_pad = n + r_pad
                pad_edges = list(edges)
                for w in range(n, n_pad):
                    for u in range(w):
                        pad_edges.append((u, w))
                pad_clauses = [[-(u + 1), -(v + 1)] for u, v in pad_edges]
                card_pad = CardEnc.atleast(lits=list(range(1, n_pad + 1)), bound=M, top_id=n_pad)
                sp = Cadical195(bootstrap_with=pad_clauses + card_pad.clauses)
                assert not sp.solve(), f"Padding changed alpha for ({N},{k}), r={r_pad}"
                sp.delete()
                # Star-freeness of G_pad: every vertex has >= 1 incident edge in H_pad
                pad_deg = [0] * n_pad
                for u, v in pad_edges:
                    pad_deg[u] += 1
                    pad_deg[v] += 1
                assert min(pad_deg) >= 2

    print("  [PASS] Suite 1: Lemma 1 exact clique number, star-freeness, witness I_0, and padding verified")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2 (Exhaustive KW^+_{N,k} -> CliqueGame(G_{N,k}) reduction)
# ---------------------------------------------------------------------------

def suite2_exhaustive_reduction():
    total_pairs = 0
    for N, k in [(3, 3), (4, 3), (4, 4), (5, 3)]:
        verts, A_blocks, B_blocks, edges, _ = build_H(N, k)
        vert_to_id = {v: idx for idx, v in enumerate(verts)}
        edge_set = set(edges) | {(v, u) for u, v in edges}
        M = comb(k, 2) + comb(N, 2)
        VA_ids = {idx for idx, v in enumerate(verts) if v[0] == 'A'}
        VB_ids = {idx for idx, v in enumerate(verts) if v[0] == 'B'}
        assert VA_ids.isdisjoint(VB_ids)

        for S in combinations(range(1, N + 1), k):
            a = [vert_to_id[('A', i + 1, j + 1, S[i], S[j])]
                 for i, j in combinations(range(k), 2)]
            assert len(a) == comb(k, 2)
            assert set(a).issubset(VA_ids)
            for u, v in combinations(a, 2):
                assert (u, v) not in edge_set

            for chi in product(range(1, k), repeat=N):
                b = [vert_to_id[('B', p, q, chi[p - 1], chi[q - 1])]
                     for p, q in combinations(range(1, N + 1), 2)]
                assert len(b) == comb(N, 2)
                assert set(b).issubset(VB_ids)
                for u, v in combinations(b, 2):
                    assert (u, v) not in edge_set
                assert len(a) + len(b) == M

                # Every nonedge of G_{N,k} inside a U b must cross and decode a monochromatic clique edge
                cross_found = 0
                for u in a:
                    for v in b:
                        if (u, v) in edge_set:
                            _, _i, _j, pa, qa = verts[u]
                            _, pb, qb, c1, c2 = verts[v]
                            assert (pa, qa) == (pb, qb) and c1 == c2
                            assert pa in S and qa in S and pa < qa
                            assert chi[pa - 1] == chi[qa - 1]
                            cross_found += 1
                assert cross_found >= 1
                total_pairs += 1

    print(f"  [PASS] Suite 2: Lemma 2 exhaustive reduction verified across all {total_pairs} (S, chi) pairs")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 3 (Protocol-tree pruning + compilation to monotone formula)
# ---------------------------------------------------------------------------

def suite3_protocol_to_formula():
    # Build a concrete deterministic protocol tree for KW^+_{4, 3} with an intentionally
    # unreachable (empty-rectangle) branch, prune it, compile to monotone De Morgan formula,
    # and exhaustively verify separation on all K_S and T_chi!
    N, k = 4, 3
    all_S = list(combinations(range(1, N + 1), k))      # 4 cliques
    all_X = list(product(range(1, k), repeat=N))        # 16 2-colorings

    # Protocol node representation:
    #   ('leaf', (p, q)) or ('A', pred_A, left, right) or ('B', pred_B, left, right)
    # Build recursive protocol: Alice splits on whether 1 in S, then 2 in S, etc., plus Bob splits on chi(p)==chi(q)
    def build_proto(S_set, X_set):
        # Check if a single monochromatic clique edge works for ALL (S, chi) in S_set x X_set
        for p, q in combinations(range(1, N + 1), 2):
            if all(p in S and q in S for S in S_set) and all(chi[p - 1] == chi[q - 1] for chi in X_set):
                return ('leaf', (p, q))
        if len(S_set) > 1:
            # Alice speaks: pick first element distinguishing S_set
            for v in range(1, N + 1):
                S0 = [S for S in S_set if v not in S]
                S1 = [S for S in S_set if v in S]
                if S0 and S1:
                    return ('A', lambda S, vv=v: (vv in S), build_proto(S0, X_set), build_proto(S1, X_set))
        # Otherwise |S_set| == 1; Bob knows S and splits on which pair in S is monochromatic
        S0 = S_set[0]
        pairs = list(combinations(S0, 2))
        for p, q in pairs:
            X0 = [chi for chi in X_set if chi[p - 1] != chi[q - 1]]
            X1 = [chi for chi in X_set if chi[p - 1] == chi[q - 1]]
            if X0 and X1:
                return ('B', lambda chi, pp=p, qq=q: (chi[pp - 1] == chi[qq - 1]),
                        build_proto(S_set, X0), build_proto(S_set, X1))
        raise RuntimeError("Should never reach here")

    raw_proto = build_proto(all_S, all_X)
    # Deliberately wrap with a dummy root having an empty branch to test pruning!
    proto_with_empty = ('A', lambda S: False, raw_proto, ('leaf', (1, 2)))

    def prune(node, S_set, X_set):
        if node[0] == 'leaf':
            assert S_set and X_set
            return node
        kind, pred, left, right = node
        if kind == 'A':
            S0 = [S for S in S_set if not pred(S)]
            S1 = [S for S in S_set if pred(S)]
            if not S0:
                return prune(right, S1, X_set)
            if not S1:
                return prune(left, S0, X_set)
            return ('A', pred, prune(left, S0, X_set), prune(right, S1, X_set))
        else:
            X0 = [chi for chi in X_set if not pred(chi)]
            X1 = [chi for chi in X_set if pred(chi)]
            if not X0:
                return prune(right, S_set, X1)
            if not X1:
                return prune(left, S_set, X0)
            return ('B', pred, prune(left, S_set, X0), prune(right, S_set, X1))

    pruned = prune(proto_with_empty, all_S, all_X)

    def tree_stats(node):
        if node[0] == 'leaf':
            return 0, 1, 0  # depth, leaves, gates
        d0, l0, g0 = tree_stats(node[2])
        d1, l1, g1 = tree_stats(node[3])
        return 1 + max(d0, d1), l0 + l1, g0 + g1 + 1

    depth, leaves, gates = tree_stats(pruned)
    assert leaves <= 2**depth
    assert gates == leaves - 1 <= 2**depth - 1

    # Compile pruned protocol tree to monotone De Morgan formula (Lemma 3)
    def eval_formula(node, edge_pred):
        if node[0] == 'leaf':
            return edge_pred(node[1])
        if node[0] == 'A':
            return eval_formula(node[2], edge_pred) or eval_formula(node[3], edge_pred)
        else:
            return eval_formula(node[2], edge_pred) and eval_formula(node[3], edge_pred)

    for S in all_S:
        assert eval_formula(pruned, lambda e, SS=S: (e[0] in SS and e[1] in SS)) is True
    for chi in all_X:
        assert eval_formula(pruned, lambda e, cc=chi: (cc[e[0] - 1] != cc[e[1] - 1])) is False

    print(f"  [PASS] Suite 3: Lemma 3 protocol pruning & monotone formula compilation verified (depth={depth}, gates={gates})")


# ---------------------------------------------------------------------------
# Suite 4: Lemmas 4 & 5 (Non-uniform Sunflower Lemma + Ind_X + exact plucking)
# ---------------------------------------------------------------------------

def find_sunflower(family, ell, p):
    """Constructive implementation of Lemma 4's non-uniform Erdős-Rado proof."""
    F = [frozenset(X) for X in set(family)]
    assert all(len(X) <= ell for X in F)
    assert len(F) > (p - 1)**ell * factorial(ell)

    if ell == 0:
        raise AssertionError("Vacuous case ell=0 cannot have |F| > 1")

    has_empty = frozenset() in F
    nonempty = [X for X in F if len(X) > 0]

    # Greedy maximal pairwise disjoint subcollection of nonempty sets
    M_disj = []
    used = set()
    for X in nonempty:
        if used.isdisjoint(X):
            M_disj.append(X)
            used.update(X)

    if not has_empty:
        if len(M_disj) >= p:
            return M_disj[:p], frozenset()
        U = used
        assert 1 <= len(U) <= (p - 1) * ell
        # Pick u in U with maximum degree
        best_u = max(U, key=lambda u: sum(1 for X in F if u in X))
        F_u = [X - {best_u} for X in F if best_u in X]
        assert len(F_u) > (p - 1)**(ell - 1) * factorial(ell - 1)
        sub_sf, sub_core = find_sunflower(F_u, ell - 1, p)
        return [Z | {best_u} for Z in sub_sf], sub_core | {best_u}
    else:
        if len(M_disj) >= p - 1:
            return [frozenset()] + M_disj[:p - 1], frozenset()
        assert p >= 3
        U = used
        assert 1 <= len(U) <= (p - 2) * ell
        best_u = max(U, key=lambda u: sum(1 for X in nonempty if u in X))
        F_u = [X - {best_u} for X in nonempty if best_u in X]
        assert len(F_u) > (p - 1)**(ell - 1) * factorial(ell - 1)
        sub_sf, sub_core = find_sunflower(F_u, ell - 1, p)
        return [Z | {best_u} for Z in sub_sf], sub_core | {best_u}


def verify_is_sunflower(sets, core, p):
    assert len(sets) == p
    assert len(set(sets)) == p
    for i in range(p):
        for j in range(i + 1, p):
            assert (sets[i] & sets[j]) == core


def suite4_sunflower_and_approx():
    # 1. Test non-uniform Erdős-Rado including empty set and singletons
    test_cases = [
        (1, 2, [frozenset(), frozenset({1})]),
        (1, 3, [frozenset(), frozenset({1}), frozenset({2})]),
        (2, 2, [frozenset(), frozenset({1}), frozenset({1, 2})]),
        (2, 3, [frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2}),
                frozenset({1, 3}), frozenset({1, 4}), frozenset({2, 3}),
                frozenset({2, 4}), frozenset({3, 4})]),
        (2, 3, [frozenset({1, 2}), frozenset({1, 3}), frozenset({1, 4}),
                frozenset({2, 3}), frozenset({2, 4}), frozenset({3, 4}),
                frozenset({1, 5}), frozenset({2, 5}), frozenset({3, 5})]),
    ]
    for ell, p, fam in test_cases:
        sf, core = find_sunflower(fam, ell, p)
        verify_is_sunflower(sf, core, p)
        assert all(X in fam for X in sf)

    # 2. Exhaustively verify (P1), (P2), (P3) of Ind_X on D = P U N for (N, k) = (4, 3) and (5, 3)
    for N, k in [(4, 3), (5, 3)]:
        all_S = [frozenset(S) for S in combinations(range(1, N + 1), k)]
        all_X = list(product(range(1, k), repeat=N))
        all_subsets = []
        for r in range(N + 1):
            all_subsets.extend(frozenset(X) for X in combinations(range(1, N + 1), r))

        def ind_P(X, S):
            return X.issubset(S)

        def ind_N(X, chi):
            colors = [chi[v - 1] for v in X]
            return len(colors) == len(set(colors))

        # (P1): edge exactness
        for u, v in combinations(range(1, N + 1), 2):
            e = frozenset({u, v})
            for S in all_S:
                assert ind_P(e, S) == (u in S and v in S)
            for chi in all_X:
                assert ind_N(e, chi) == (chi[u - 1] != chi[v - 1])

        # (P2) & (P3) across all pairs X, Y (for N=4, all 16x16; for N=5, all subsets of size <= 3)
        sub_check = all_subsets if N == 4 else [X for X in all_subsets if len(X) <= 3]
        for X in sub_check:
            for Y in sub_check:
                if X.issubset(Y):
                    for S in all_S:
                        assert int(ind_P(Y, S)) <= int(ind_P(X, S))
                    for chi in all_X:
                        assert int(ind_N(Y, chi)) <= int(ind_N(X, chi))
                XY = X | Y
                for S in all_S:
                    assert (ind_P(X, S) and ind_P(Y, S)) == ind_P(XY, S)
                for chi in all_X:
                    assert int(ind_N(XY, chi)) <= int(ind_N(X, chi) and ind_N(Y, chi))

    # 3. Exact rational verification of plucking false-positive bound (4) on concrete sunflowers
    #    Test N=6, k=5 (4 colors), ell=2, p=2 (both core size 0 and core size 1) and k=7, ell=3, p=2
    for N, k, ell, p, sf, core in [
        (6, 5, 2, 2, [frozenset({1, 2}), frozenset({3, 4})], frozenset()),
        (6, 5, 2, 2, [frozenset({1, 2}), frozenset({1, 3})], frozenset({1})),
        (5, 7, 3, 2, [frozenset({1, 2, 3}), frozenset({1, 4, 5})], frozenset({1})),
    ]:
        verify_is_sunflower(sf, core, p)
        total = (k - 1)**N
        fp = 0
        for chi in product(range(1, k), repeat=N):
            c_inj = len({chi[v - 1] for v in core}) == len(core)
            all_fail = all(len({chi[v - 1] for v in X}) < len(X) for X in sf)
            if c_inj and all_fail:
                fp += 1
        exact_prob = Fraction(fp, total)
        bound = Fraction(comb(ell, 2), k - 1)**p
        assert exact_prob <= bound, f"Plucking bound failed: {exact_prob} > {bound}"

    print("  [PASS] Suite 4: Lemmas 4-5 sunflower finder, Ind_X properties (P1)-(P3), and exact plucking bound verified")


# ---------------------------------------------------------------------------
# Suite 5: Theorem 1 exact integer & Fraction inequalities (Section 5)
# ---------------------------------------------------------------------------

def suite5_theorem1_exact_arithmetic():
    def n_of_ell(ell):
        k = 2 * ell**3 + 1
        N = 50 * ell**4 * k
        return N * (N - 1) * (k - 1) * (3 * k - 2) // 4

    # 1. Exact starting size n_0 = n(2)
    n0 = n_of_ell(2)
    assert n0 == 36249494400, f"Expected 36249494400, got {n0}"

    # 2. Check all explicit integer inequalities in Section 5 for ell = 2..50
    assert 17**4 == 83521 < 86016 == 21 * 8**4
    assert 1875 * 21 == 39375 < 65536 == 2**16
    assert 3**20 == 3486784401 < 4294967296 == 2**32
    assert 2**7 == 128 < 243 == 3**5
    assert 2**28 < 3**20

    prev_n = 0
    for ell in range(2, 51):
        p = 5 * ell
        k = 2 * ell**3 + 1
        N = 50 * ell**4 * k
        m = (p - 1)**ell * factorial(ell)

        assert k >= 3 and N > k and 2 <= ell < k - 1
        c_ell_2 = comb(ell, 2)
        assert 2 * c_ell_2 <= k - 1
        assert Fraction(k - 1, c_ell_2) > 4 * ell
        assert m * m < 25**ell * ell**(4 * ell)

        # Exact Lemma 5 Case 1 & Case 2 bounds > 2^ell
        term1 = Fraction(N**(ell + 1), m * m * k**(ell + 1))
        term2 = Fraction((k - 1)**p, 2 * m * m * c_ell_2**p)
        assert term1 > 2**ell, f"term1 failed at ell={ell}"
        assert term2 > 2**ell, f"term2 failed at ell={ell}"

        # Exact vertex count monotonicity & upper bounds
        n_cur = n_of_ell(ell)
        assert n_cur > prev_n
        prev_n = n_cur
        assert n_cur < 2**16 * ell**20

        # Padding bound: n(ell+1) < 2^28 * ell^20 < 3^20 * ell^20
        n_next = n_of_ell(ell + 1)
        assert n_next < 2**28 * ell**20
        assert n_next < 3**20 * ell**20

    # 3. Exact integer verification of dominance over log_2^2(n) for n >= 2^400
    assert 2**20 == 1048576 > 482403 == 3 * 401**2
    assert Fraction(402, 401)**2 == Fraction(161604, 160801) < Fraction(101, 100)
    assert 101**20 == 12201900399479668244827490915525641902001 < 2 * 100**20

    print("  [PASS] Suite 5: Theorem 1 exact integer/Fraction inequalities verified (ell=2..50 & n >= 2^400)")


# ---------------------------------------------------------------------------
# Suite 6: Corollary 1 exhaustive 3/4-centroid shrinkage + CP walk simulation
# ---------------------------------------------------------------------------

def gen_unary_binary_trees(s):
    """Generate ALL distinct rooted ordered trees of size s where each node has 0, 1, or 2 children."""
    if s == 1:
        yield ()
        return
    # 1 child
    for t in gen_unary_binary_trees(s - 1):
        yield (t,)
    # 2 children
    for s1 in range(1, s - 1):
        s2 = s - 1 - s1
        for t1 in gen_unary_binary_trees(s1):
            for t2 in gen_unary_binary_trees(s2):
                yield (t1, t2)


def tree_size(t):
    return 1 + sum(tree_size(c) for c in t)


def select_centroid_size(t):
    """Run Corollary 1's exact centroid walk and return (s_w, depth_from_root)."""
    s = tree_size(t)
    assert s >= 2
    u = t
    su = s
    steps = 0
    while Fraction(su, 1) > Fraction(2 * s, 3):
        # Pick child maximizing subtree size
        best_c = max(u, key=tree_size)
        u = best_c
        su = tree_size(u)
        steps += 1
    return su, steps


def suite6_centroid_and_cp_walk():
    trees_checked = 0
    for s in range(2, 12):
        for t in gen_unary_binary_trees(s):
            sw, steps = select_centroid_size(t)
            assert steps >= 1, "Selected root instead of non-root!"
            assert Fraction(sw, 1) <= Fraction(2 * s, 3)
            assert Fraction(sw, 1) < Fraction(3 * s, 4)
            assert Fraction(s - sw, 1) <= Fraction(3 * s, 4), f"s={s}, sw={sw}"
            trees_checked += 1

    # Also simulate the exact protocol walk on a concrete tree-like CP refutation of K_3
    # (x1+x2<=1, x2+x3<=1, x1+x3<=1, x1+x2+x3>=2 -> 0>=1):
    #   L1: -x1-x2 >= -1, L2: -x2-x3 >= -1, L3: -x1-x3 >= -1, L4: x1+x2+x3 >= 2
    #   N1 = L1+L2: -x1-2x2-x3 >= -2
    #   N2 = N1+L3: -2x1-2x2-2x3 >= -3
    #   N3 = div2(N2): -x1-x2-x3 >= -1   (since ceil(-3/2) = -1)
    #   ROOT = N3+L4: 0 >= 1
    # Each node: (id, coeffs_dict, rhs, children_tuple)
    L1 = ('L1', {1: -1, 2: -1}, -1, ())
    L2 = ('L2', {2: -1, 3: -1}, -1, ())
    L3 = ('L3', {1: -1, 3: -1}, -1, ())
    L4 = ('L4', {1: 1, 2: 1, 3: 1}, 2, ())
    N1 = ('N1', {1: -1, 2: -2, 3: -1}, -2, (L1, L2))
    N2 = ('N2', {1: -2, 2: -2, 3: -2}, -3, (N1, L3))
    N3 = ('N3', {1: -1, 2: -1, 3: -1}, -1, (N2,))
    ROOT = ('ROOT', {}, 1, (N3, L4))

    def cp_size(node):
        return 1 + sum(cp_size(c) for c in node[3])

    def cp_delete(node, target_id):
        if node[0] == target_id:
            return None
        new_ch = tuple(c2 for c in node[3] if (c2 := cp_delete(c, target_id)) is not None)
        return (node[0], node[1], node[2], new_ch)

    def eval_false(node, alpha):
        lhs = sum(coeff * alpha[v] for v, coeff in node[1].items())
        return lhs < node[2]

    # Test on ALL assignments alpha in {0,1}^3 with sum(alpha) >= 2 (4 valid Clique Game inputs)
    for bits in product([0, 1], repeat=3):
        if sum(bits) < 2:
            continue
        alpha = {1: bits[0], 2: bits[1], 3: bits[2]}
        cur = ROOT
        rounds = 0
        while cp_size(cur) >= 2:
            s_cur = cp_size(cur)
            # Find centroid node w
            u = cur
            while Fraction(cp_size(u), 1) > Fraction(2 * s_cur, 3):
                u = max(u[3], key=cp_size)
            w = u
            if eval_false(w, alpha):
                cur = w
            else:
                cur = cp_delete(cur, w[0])
            assert Fraction(cp_size(cur), 1) <= Fraction(3 * s_cur, 4)
            rounds += 1
        assert cur[0] in ('L1', 'L2', 'L3')
        assert eval_false(cur, alpha)
        assert rounds <= 7

    print(f"  [PASS] Suite 6: Corollary 1 3/4-centroid verified on all {trees_checked} unary-binary trees (s<=11) + CP walk")


if __name__ == "__main__":
    print("Running exact zero-float verification for targets/jukna-1203.5414-clique-game/PROOF.md...")
    suite1_graph_and_clique_number()
    suite2_exhaustive_reduction()
    suite3_protocol_to_formula()
    suite4_sunflower_and_approx()
    suite5_theorem1_exact_arithmetic()
    suite6_centroid_and_cp_walk()
    print("PASS")
