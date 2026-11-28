#!/usr/bin/env python3
"""Exact-arithmetic (zero-float) verification for PROOF.md on NRD(BCK, n) = O(n^{6/5}).

Verifies every finite predicate identity, constant inequality, intermediate lemma
(Lemmas 1-5, Theorem 1), and the sharpness barrier family H_q (Proposition 2)
using exclusively integer and fractions.Fraction arithmetic.
"""

from collections import deque
from fractions import Fraction
import sys

BCK = frozenset([(0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)])
BCK_PLUS = BCK | frozenset([(0, 1, 2)])


def exact_rank_q(rows):
    """Exact Gaussian elimination rank over Q using Fraction (no floats)."""
    if not rows:
        return 0
    mat = [[Fraction(x) for x in r] for r in rows]
    m = len(mat)
    n = len(mat[0])
    rank = 0
    for c in range(n):
        piv = None
        for r in range(rank, m):
            if mat[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        pv = mat[rank][c]
        mat[rank] = [v / pv for v in mat[rank]]
        for r in range(m):
            if r != rank and mat[r][c] != 0:
                f = mat[r][c]
                mat[r] = [mat[r][j] - f * mat[rank][j] for j in range(n)]
        rank += 1
    return rank


def exact_nullspace_basis_q(rows, n_cols):
    """Return an exact basis of ker_Q(A) where A has rows `rows` and `n_cols` columns."""
    mat = [[Fraction(x) for x in r] for r in rows]
    m = len(mat)
    piv_cols = []
    rank = 0
    for c in range(n_cols):
        piv = None
        for r in range(rank, m):
            if mat[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        pv = mat[rank][c]
        mat[rank] = [v / pv for v in mat[rank]]
        for r in range(m):
            if r != rank and mat[r][c] != 0:
                f = mat[r][c]
                mat[r] = [mat[r][j] - f * mat[rank][j] for j in range(n_cols)]
        piv_cols.append(c)
        rank += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(n_cols) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * n_cols
        vec[fc] = Fraction(1)
        for r, pc in enumerate(piv_cols):
            vec[pc] = -mat[r][fc]
        basis.append(vec)
    return basis


def is_c4_free_bipartite(edge_pairs):
    """Check whether a simple bipartite graph (pairs (u, v) with u in L, v in R) is C_4-free."""
    adj = {}
    for u, v in edge_pairs:
        adj.setdefault(u, []).append(v)
    seen_pairs = set()
    for u, vs in adj.items():
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                a, b = vs[i], vs[j]
                pair = (a, b) if a < b else (b, a)
                if pair in seen_pairs:
                    return False
                seen_pairs.add(pair)
    return True


def verify_suite_1():
    """Suite 1: Exhaustive finite predicate identities for Lemmas 1, 2, 3, and 5."""
    assert len(BCK) == 5 and len(BCK_PLUS) == 6
    assert (0, 1, 2) not in BCK and (0, 1, 2) in BCK_PLUS

    # Lemma 1: indicator characterization of BCK+ over all 27 triples in {0,1,2}^3
    for a in range(3):
        for b in range(3):
            for c in range(3):
                t = (a, b, c)
                eq0 = (1 if a == 0 else 0) + (1 if b == 0 else 0) + (1 if c == 0 else 0) == 1
                eq1 = (1 if a == 1 else 0) + (1 if b == 1 else 0) + (1 if c == 1 else 0) == 1
                assert (eq0 and eq1) == (t in BCK_PLUS), f"Lemma 1 failed on {t}"

    # Lemma 2: 2-coordinate projections of BCK avoid projections of (0,1,2)
    assert all((t[0], t[1]) != (0, 1) for t in BCK)
    assert all((t[0], t[2]) != (0, 2) for t in BCK)
    assert all((t[1], t[2]) != (1, 2) for t in BCK)

    # Lemma 3: unique-extension property of BCK for each fixed coordinate of (0,1,2)
    assert [t for t in BCK if t[0] == 0] == [(0, 2, 1)]
    assert [t for t in BCK if t[1] == 1] == [(2, 1, 0)]
    assert [t for t in BCK if t[2] == 2] == [(1, 0, 2)]

    # Lemma 5 Step 3: Hadamard indicator identity on BCK+
    for t in BCK_PLUS:
        prod = (1 if t[0] == 0 else 0) * (1 if t[1] == 1 else 0)
        assert prod == (1 if t == (0, 1, 2) else 0), f"Hadamard failed on {t}"

    print("[Suite 1] Finite predicate tables (Lemmas 1, 2, 3, 5): PASS")


def verify_suite_2():
    """Suite 2: Exact integer constants and 12-signature enumeration."""
    # Exact powers in Lemma 5 and Theorem 1
    assert 128 * 128 == 16384
    assert 2 * 16384 == 32768 == 8 ** 5
    assert (8 ** 5) * (3 ** 6) == 23887872 < 24300000 == 30 ** 5

    # Verify 30 n^{6/5} + 2n + 1 <= 33 n^{6/5} for all n >= 1 via 2n + 1 <= 3n <= 3 n^{6/5}
    for n in range(1, 201):
        assert 2 * n + 1 <= 3 * n
        assert (2 * n + 1) ** 5 <= (3 ** 5) * (n ** 6)

    # Exact enumeration of valid 3-part 4-cycle part-signatures in {1,2,3}^4 (Lemma 4)
    valid_sigs = []
    for p0 in (1, 2, 3):
        for p1 in (1, 2, 3):
            for p2 in (1, 2, 3):
                for p3 in (1, 2, 3):
                    if p0 == p1 or p1 == p2 or p2 == p3 or p3 == p0:
                        continue
                    if p0 == p2 and p1 == p3:
                        # 2-part C_4, forbidden by C_4-freeness of shadows
                        continue
                    # Must use all 3 parts and have exactly one opposite pair equal
                    assert len({p0, p1, p2, p3}) == 3
                    assert (p0 == p2) != (p1 == p3)
                    valid_sigs.append((p0, p1, p2, p3))
    assert len(valid_sigs) == 12, f"Expected 12 signatures, got {len(valid_sigs)}"

    print("[Suite 2] Exact integer constants & 12 C_4 part-signatures: PASS")


def check_tripartite_instance_end_to_end(name, part_sizes, edges, witness_strs):
    """Run every step of Lemmas 2-5 with exact rational arithmetic on a 3-partite instance."""
    m1, m2, m3 = part_sizes
    N = m1 + m2 + m3
    m = len(edges)
    assert len(witness_strs) == m

    def part_of(v):
        if v < m1:
            return 1
        if v < m1 + m2:
            return 2
        return 3

    # Verify 3-partiteness and exact witnesses
    wits = [[int(ch) for ch in s] for s in witness_strs]
    for f in wits:
        assert len(f) == N and all(c in (0, 1, 2) for c in f)
    for u, v, w in edges:
        assert part_of(u) == 1 and part_of(v) == 2 and part_of(w) == 3
    for i, e in enumerate(edges):
        f = wits[i]
        assert (f[e[0]], f[e[1]], f[e[2]]) == (0, 1, 2)
        for j, ep in enumerate(edges):
            if i != j:
                assert (f[ep[0]], f[ep[1]], f[ep[2]]) in BCK

    # Verify Lemma 2 (linearity) & Lemma 3 (C_4-freeness of all 3 shadows)
    g12, g13, g23 = set(), set(), set()
    for u, v, w in edges:
        assert (u, v) not in g12 and (u, w) not in g13 and (v, w) not in g23
        g12.add((u, v))
        g13.add((u, w))
        g23.add((v, w))
    assert is_c4_free_bipartite(g12)
    assert is_c4_free_bipartite(g13)
    assert is_c4_free_bipartite(g23)

    # Lemma 5 Step 1: exact peeling with d = m / (2N)
    d = Fraction(m, 2 * N)
    alive_v = set(range(N))
    alive_e = list(range(m))
    while True:
        deg = {v: 0 for v in alive_v}
        for ei in alive_e:
            u, v, w = edges[ei]
            deg[u] += 1
            deg[v] += 1
            deg[w] += 1
        low = [v for v in alive_v if Fraction(deg[v]) < d]
        if not low:
            break
        rem = low[0]
        alive_v.remove(rem)
        alive_e = [ei for ei in alive_e if rem not in edges[ei]]

    vp_list = sorted(alive_v)
    vp_idx = {v: i for i, v in enumerate(vp_list)}
    n_p = len(vp_list)
    m_p = len(alive_e)
    assert Fraction(m_p) > Fraction(m, 2)
    assert n_p <= N

    deg_p = [0] * n_p
    edges_p = []
    for ei in alive_e:
        u, v, w = edges[ei]
        ep = (vp_idx[u], vp_idx[v], vp_idx[w])
        edges_p.append(ep)
        for x in ep:
            deg_p[x] += 1
    assert all(Fraction(dv) >= d and dv >= 1 for dv in deg_p)

    # Incidence matrix A and 2-section adjacency B
    A_rows = []
    adj = [set() for _ in range(n_p)]
    for u, v, w in edges_p:
        row = [0] * n_p
        row[u] = 1
        row[v] = 1
        row[w] = 1
        A_rows.append(row)
        adj[u].add(v); adj[u].add(w)
        adj[v].add(u); adj[v].add(w)
        adj[w].add(u); adj[w].add(v)

    for u in range(n_p):
        assert len(adj[u]) == 2 * deg_p[u]

    # Exact verification of A^T A = D + B
    for u in range(n_p):
        for v in range(n_p):
            dot = sum(row[u] * row[v] for row in A_rows)
            expected = deg_p[u] if u == v else (1 if v in adj[u] else 0)
            assert dot == expected

    # Exact rational similarity L = D^{-1} B (same spectrum & Tr(L^4) = Tr(M^4))
    # Verify L * 1 = 2 * 1 (eigenvalue +2) and L * x = -x for basis of ker_Q(A)
    for u in range(n_p):
        val = sum(Fraction(1, deg_p[u]) for _ in adj[u])
        assert val == Fraction(2)

    ker_basis = exact_nullspace_basis_q(A_rows, n_p)
    dim_ker = len(ker_basis)
    for x in ker_basis:
        for u in range(n_p):
            lx_u = sum(x[v] for v in adj[u]) / Fraction(deg_p[u])
            assert lx_u == -x[u]

    # Exact rational Tr(L^4) = Tr(M^4) by direct matrix-power trace AND walk decomposition
    # Compute L^2 entries sparsely
    L2 = [[Fraction(0)] * n_p for _ in range(n_p)]
    for u in range(n_p):
        du = Fraction(deg_p[u])
        for mid in adj[u]:
            dm = Fraction(deg_p[mid])
            w_um = Fraction(1) / (du * dm)
            for v in adj[mid]:
                L2[u][v] += w_um
    tr_M4 = Fraction(0)
    for u in range(n_p):
        for v in range(n_p):
            tr_M4 += L2[u][v] * L2[v][u]

    # Exact walk split: Set 1 (x0=x2 or x1=x3) + Set 2 (C_4s)
    set1_sum = Fraction(0)
    set2_sum = Fraction(0)
    for x0 in range(n_p):
        for x1 in adj[x0]:
            for x2 in adj[x1]:
                for x3 in adj[x2]:
                    if x0 in adj[x3]:
                        wt = Fraction(1, deg_p[x0] * deg_p[x1] * deg_p[x2] * deg_p[x3])
                        if x0 == x2 or x1 == x3:
                            set1_sum += wt
                        else:
                            set2_sum += wt
    assert set1_sum + set2_sum == tr_M4
    assert set1_sum <= Fraction(8 * n_p) / (d * d)
    assert set2_sum < Fraction(12 * m_p) / (d * d * d)
    assert Fraction(dim_ker + 16) <= tr_M4 < Fraction(8 * n_p) / (d * d) + Fraction(12 * m_p) / (d * d * d)
    assert tr_M4 < Fraction(32 * N) / (d * d) == Fraction(128 * (N ** 3), m * m)

    # Lemma 5 Step 2 & Step 3: X_0, X_1 ranks and Hadamard product
    X0 = [[1 if wits[ei][vp_list[u]] == 0 else 0 for ei in alive_e] for u in range(n_p)]
    X1 = [[1 if wits[ei][vp_list[u]] == 1 else 0 for ei in alive_e] for u in range(n_p)]
    # Verify A * (X_i - (1/3) J) = 0
    for X in (X0, X1):
        for r_idx, (u, v, w) in enumerate(edges_p):
            for c_idx in range(m_p):
                assert X[u][c_idx] + X[v][c_idx] + X[w][c_idx] == 1
    dim_W0 = exact_rank_q(X0)
    dim_W1 = exact_rank_q(X1)
    assert dim_W0 <= dim_ker + 1 and dim_W1 <= dim_ker + 1
    assert Fraction(dim_W0) < Fraction(128 * (N ** 3), m * m)
    assert Fraction(dim_W1) < Fraction(128 * (N ** 3), m * m)

    # Hadamard product hits every standard basis vector of Q^{E'}
    for idx_e, (e1, e2, _e3) in enumerate(edges_p):
        vec = [X0[e1][j] * X1[e2][j] for j in range(m_p)]
        for j in range(m_p):
            assert vec[j] == (1 if j == idx_e else 0)
    assert m_p <= dim_W0 * dim_W1

    # Final inequality m^5 < 8^5 N^6
    assert (m ** 5) < (8 ** 5) * (N ** 6)
    return n_p, m_p, dim_ker, dim_W0, dim_W1, tr_M4


def verify_suite_3():
    """Suite 3: End-to-end exact rational lemma checks on 6 explicit 3-partite instances."""
    cases = [
        (
            "tri_333",
            (3, 3, 3),
            [(0, 3, 6), (0, 4, 7), (1, 4, 8), (1, 5, 6), (2, 3, 8), (2, 5, 7)],
            ['012120210', '021210120', '201012102', '102021201', '210102012', '120201021'],
        ),
        (
            "tri_555",
            (5, 5, 5),
            [(0, 5, 10), (0, 6, 11), (0, 7, 12), (1, 7, 13), (1, 8, 11),
             (2, 5, 14), (2, 9, 11), (3, 6, 13), (3, 8, 12), (4, 6, 14), (4, 9, 10)],
            ['002011222021110', '011222120012100', '020102210211201', '202120012011021',
             '101210021022012', '220211000201112', '110122000102221', '212021102100120',
             '121012201200210', '221200111210002', '112100222120001'],
        ),
        (
            "tri_666_nonreg",
            (6, 6, 6),
            [(0, 6, 12), (0, 7, 13), (0, 8, 14), (1, 6, 15), (1, 9, 14), (2, 6, 16),
             (3, 8, 17), (3, 10, 13), (4, 7, 17), (4, 10, 14), (5, 9, 12), (5, 11, 15)],
            ['022001122022211001', '001120212202121100', '011212221001112000',
             '202221100200011201', '101112200100022102', '220222111111000020',
             '222012101121010002', '110021202212020011', '222102010020101112',
             '112201020010202211', '122110022122200110', '212220011211100210'],
        ),
        (
            "tri_777_deg2_to_4",
            (7, 7, 7),
            [(0, 7, 14), (0, 8, 15), (0, 9, 16), (0, 10, 17), (1, 7, 18), (1, 11, 15),
             (2, 8, 18), (2, 11, 14), (3, 10, 19), (3, 12, 15), (4, 9, 20), (4, 13, 17),
             (5, 8, 19), (5, 12, 17), (6, 10, 20), (6, 13, 16)],
            ['021000012220222111011', '012102021220021211001', '000020122122201121110',
             '000211222212001112100', '201222210002000111211', '102111120001000222122',
             '210222201112111000200', '120111102221222000100', '222021200110211100120',
             '111012100220122200210', '222202100100021101112', '111101200200012202221',
             '222120211001200011021', '111210122002100022012', '222212011011120010002',
             '111121022022210020001'],
        ),
        (
            "capset_maxsub",
            (9, 9, 9),
            [(0, 10, 20), (0, 12, 24), (1, 11, 18), (1, 13, 25), (1, 14, 24),
             (2, 9, 19), (2, 14, 26), (3, 13, 23), (3, 15, 18), (4, 14, 21),
             (4, 16, 19), (4, 17, 18), (5, 12, 22), (5, 17, 20), (6, 16, 26),
             (6, 9, 21), (7, 17, 24), (7, 10, 22), (7, 11, 21), (8, 15, 25), (8, 11, 23)],
            ['022221222010200000112101111', '011112111020100000221202222',
             '201112122201022020201010110', '000200001222212022111110121',
             '102021210102021210102021210', '110111211122222202020000001',
             '220222122211111101010000002', '222022221000010200111112101',
             '111011112000020100222221202', '122201112020201022110201010',
             '001000200022222212121111110', '210102021210102021210102021',
             '211110111202122222001020000', '122220222101211111002010000',
             '221222022200000010101111112', '112111011100000020202222221',
             '112122201022020201010110201', '200001000212022222110121111',
             '021210102021210102021210102', '111211110222202122000001020',
             '222122220111101211000002010'],
        ),
        (
            "RS_Z5_A12",
            (5, 5, 5),
            [(0, 6, 12), (0, 7, 14), (1, 7, 13), (1, 8, 10), (2, 8, 14),
             (2, 9, 11), (3, 9, 10), (3, 5, 12), (4, 5, 11), (4, 6, 13)],
            ['012120120021201', '021012210210102', '201012012210120', '102102221021010',
             '120102201201012', '010210222102101', '012012220120101', '101021022210210',
             '101201222012010', '210102102201021'],
        ),
    ]
    for name, parts, edges, wits in cases:
        n_p, m_p, dim_ker, dim_W0, dim_W1, tr_M4 = check_tripartite_instance_end_to_end(
            name, parts, edges, wits
        )
        print(
            f"  {name:18s}: |V'|={n_p:2d}, |E'|={m_p:2d}, dim_ker={dim_ker:2d}, "
            f"dim_W=({dim_W0:2d},{dim_W1:2d}), Tr(M^4)={tr_M4}"
        )
    print("[Suite 3] End-to-end exact rational lemma checks on 6 3-partite instances: PASS")


def verify_suite_4():
    """Suite 4: Boundary cases n=1,2 and non-3-partite 3-lift verification."""
    # Boundary n = 1, 2: no assignment satisfies BCK+, so NRD(BCK|BCK+, n)=0 and NRD(BCK, n)=1
    for n in (1, 2):
        # Every triple (a,b,c) in {0..n-1}^3 has a repeated entry, hence no map f:{0..n-1}->{0,1,2} hits S_3
        all_triples = [(a, b, c) for a in range(n) for b in range(n) for c in range(n)]
        all_maps = []
        if n == 1:
            all_maps = [(c0,) for c0 in range(3)]
        else:
            all_maps = [(c0, c1) for c0 in range(3) for c1 in range(3)]
        for t in all_triples:
            for f in all_maps:
                assert (f[t[0]], f[t[1]], f[t[2]]) not in BCK_PLUS
        assert 1 <= 2 * n + 1 and 1 < 33 * (n ** 2)

    # Non-3-partite instances at n=3 (m=6), n=6 (m=10), and n=8 (m=11) through Lemma 2 3-lift
    non_tripartite_cases = [
        (
            "gen_n3_k6_3lift",
            3,
            [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)],
            ['012', '021', '102', '201', '120', '210'],
        ),
        (
            "gen_n6_k10_3lift",
            6,
            [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1),
             (3, 4, 5), (3, 5, 4), (4, 3, 5), (4, 5, 3), (5, 3, 4)],
            ['012210', '021210', '102210', '201210', '120210',
             '210012', '210021', '210102', '210201', '210120'],
        ),
        (
            "gen_n8_k11_3lift",
            8,
            [(0, 1, 2), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0),
             (3, 4, 5), (3, 5, 4), (5, 4, 3), (5, 6, 7), (6, 5, 7), (6, 7, 5)],
            ['01212021', '10212021', '20112021', '12012021', '21012021',
             '02101210', '02102120', '02121021', '02112012', '02120102', '02110201'],
        ),
    ]
    for cname, n, edges_gen, wits_gen in non_tripartite_cases:
        edges_lift = [(a, n + b, 2 * n + c) for (a, b, c) in edges_gen]
        wits_lift = [s + s + s for s in wits_gen]
        n_p, m_p, dim_ker, dim_W0, dim_W1, tr_M4 = check_tripartite_instance_end_to_end(
            cname, (n, n, n), edges_lift, wits_lift
        )
        assert len(edges_lift) == len(edges_gen)
        assert (len(edges_gen) ** 5) < (30 ** 5) * (n ** 6)
        print(
            f"  {cname:18s}: N={3*n:2d}, |V'|={n_p:2d}, |E'|={m_p:2d}, dim_ker={dim_ker:2d}, "
            f"dim_W=({dim_W0:2d},{dim_W1:2d}), Tr(M^4)={tr_M4}"
        )

    # Also test a mixed full-BCK instance (n=4, E = E_1 u E_2) for Lemma 1 triangle inequality:
    # E_1 has 6 edges on {0,1,2} (all 6 permutations of (0,1,2), witnesses in BCK+\BCK),
    # Wait: E_1 = 5 edges on {0,1,2} + 1 edge (0,1,3) falsified outside BCK+ via f(0)=f(3)=0?
    # Let's build an exact valid mixed full-BCK instance on n=4:
    # e0=(0,1,2) with f=(0,1,2,0) -> (0,1,2) in BCK+\BCK, e1=(0,1,3) -> (0,1,0) not in BCK!
    # Instead: e0=(0,1,2) wit f0=(0,1,2,1) -> e0=(0,1,2), e1=(1,2,3)->(1,2,1) no;
    # Use disjoint edges: e0=(0,1,2) [BCK|BCK+] and e1=(3,4,5) [non-BCK+]:
    # On n=6: E = {(0,1,2), (3,4,5)}, f_0=(0,1,2,0,2,1) [hits (0,1,2) in BCK+\BCK],
    # f_1=(0,2,1,0,0,0) [hits (0,0,0) not in BCK+].
    e_mix = [(0, 1, 2), (3, 4, 5)]
    f_mix = [[0, 1, 2, 0, 2, 1], [0, 2, 1, 0, 0, 0]]
    E1, E2 = [], []
    for idx, (e, f) in enumerate(zip(e_mix, f_mix)):
        fe = (f[e[0]], f[e[1]], f[e[2]])
        assert fe not in BCK
        for j, ep in enumerate(e_mix):
            if j != idx:
                assert (f[ep[0]], f[ep[1]], f[ep[2]]) in BCK
        if fe in BCK_PLUS:
            E1.append(idx)
        else:
            E2.append(idx)
    assert E1 == [0] and E2 == [1]
    # Check Lemma 1 matrix RW for E2 = [(3,4,5)] with witness f_1
    r_row = [0] * (2 * 6 + 1)
    for v in e_mix[1]:
        r_row[v] += 1  # i=0 coordinate
    r_row[12] = -1
    w_col = [1 if f_mix[1][v] == 0 else 0 for v in range(6)] + [1 if f_mix[1][v] == 1 else 0 for v in range(6)] + [1]
    assert sum(a * b for a, b in zip(r_row, w_col)) == 2 != 0
    print("[Suite 4] Boundary cases (n=1,2), Lemma 1 split, and non-3-partite 3-lift: PASS")


def verify_suite_5():
    """Suite 5: Exact verification of Proposition 2 sharpness family H_q (q = 2, 3, 5)."""
    for q in (2, 3, 5):
        U = [(x, y) for x in range(q) for y in range(q)]
        M = len(U)
        u_idx = {u: i for i, u in enumerate(U)}
        V1 = [(b, c) for b in U for c in U]
        V2 = [(c, a) for c in U for a in U]
        V3 = [(a, b) for a in U for b in U]
        idx1 = {v: i for i, v in enumerate(V1)}
        idx2 = {v: M * M + i for i, v in enumerate(V2)}
        idx3 = {v: 2 * M * M + i for i, v in enumerate(V3)}
        N = 3 * M * M
        edges = []
        g12, g13, g23 = set(), set(), set()
        deg = [0] * N
        adj = [set() for _ in range(N)]
        for a in U:
            a1, a2 = a
            for b in U:
                b1, b2 = b
                for c in U:
                    c1, c2 = c
                    if ((a1 - b1) * (b1 - c1) + a2 + b2 + c2) % q == 0:
                        u, v, w = idx1[(b, c)], idx2[(c, a)], idx3[(a, b)]
                        edges.append((u, v, w))
                        assert (u, v) not in g12 and (u, w) not in g13 and (v, w) not in g23
                        g12.add((u, v)); g13.add((u, w)); g23.add((v, w))
                        deg[u] += 1; deg[v] += 1; deg[w] += 1
                        adj[u].add(v); adj[u].add(w)
                        adj[v].add(u); adj[v].add(w)
                        adj[w].add(u); adj[w].add(v)
        assert len(edges) == q ** 5
        assert min(deg) == max(deg) == q
        assert is_c4_free_bipartite(g12)
        assert is_c4_free_bipartite(g13)
        assert is_c4_free_bipartite(g23)

        # (6,3)-freeness
        e_set = set(edges)
        adj12 = {}
        for u, v in g12:
            adj12.setdefault(u, []).append(v)
        for u, w in g13:
            for v in adj12.get(u, ()):
                if (v, w) in g23:
                    assert (u, v, w) in e_set

        # Connectivity of G_2(H_q)
        seen = {0}
        dq = deque([0])
        while dq:
            x = dq.popleft()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    dq.append(y)
        assert len(seen) == N

        # Coboundary subspace A * C = 0 and rank_Q(C) = 3q^2 - 1 (for q = 2, 3)
        if q in (2, 3):
            C_rows = [[0] * (3 * M) for _ in range(N)]
            for b in U:
                for c in U:
                    C_rows[idx1[(b, c)]][M + u_idx[b]] = 1
                    C_rows[idx1[(b, c)]][2 * M + u_idx[c]] = -1
            for c in U:
                for a in U:
                    C_rows[idx2[(c, a)]][2 * M + u_idx[c]] = 1
                    C_rows[idx2[(c, a)]][u_idx[a]] = -1
            for a in U:
                for b in U:
                    C_rows[idx3[(a, b)]][u_idx[a]] = 1
                    C_rows[idx3[(a, b)]][M + u_idx[b]] = -1
            for u, v, w in edges:
                for col in range(3 * M):
                    assert C_rows[u][col] + C_rows[v][col] + C_rows[w][col] == 0
            rc = exact_rank_q(C_rows)
            assert rc == 3 * q * q - 1 == N // (q * q) - 1

            # Exact Tr(L^4) = (1/q^4) * #closed_4_walks in G_2(H_q)
            closed_4_walks = 0
            for u in range(N):
                # Count paths of length 2 from u to every v
                p2 = {}
                for mid in adj[u]:
                    for v in adj[mid]:
                        p2[v] = p2.get(v, 0) + 1
                for cnt in p2.values():
                    closed_4_walks += cnt * cnt
            tr_M4 = Fraction(closed_4_walks, q ** 4)
            rhs = Fraction(8 * N, q ** 2) + Fraction(12 * len(edges), q ** 3)
            assert Fraction(rc + 16) <= tr_M4 < rhs
            print(
                f"  H_{q}: N={N:4d}, |E|={len(edges):4d}, q-reg, connected, C4-free, (6,3)-free, "
                f"rank(C)={rc} (=N/q^2-1), Tr(M^4)={tr_M4} < {rhs}"
            )
        else:
            print(
                f"  H_{q}: N={N:4d}, |E|={len(edges):4d}, q-reg, connected, C4-free, (6,3)-free"
            )

    print("[Suite 5] Sharpness barrier family H_q (Proposition 2, q=2,3,5): PASS")


def main():
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    verify_suite_4()
    verify_suite_5()
    print("PASS")


if __name__ == "__main__":
    main()
