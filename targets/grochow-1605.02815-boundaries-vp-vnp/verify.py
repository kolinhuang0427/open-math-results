#!/usr/bin/env python3
"""
Exact pure-stdlib verifier for:
  Joshua A. Grochow, Ketan D. Mulmuley, and Youming Qiao,
  "Boundaries of VP and VNP", ICALP 2016 (LIPIcs 55, Art. 34,
  DOI:10.4230/LIPIcs.ICALP.2016.34) and arXiv:1605.02815v1.

Verifies:
  Suite 1: Theorem 1 (Question 4.5 / ICALP Question 19 — Affirmative, a = 1):
           Exact L^1 separation, exact rational barycenter, Bombieri-Weyl
           criticality, exact RREF Lie stabilizers over Q (n=1..7) and over
           F_p (p=5,7,11; n=1..4), and explicit 1-PS degeneration.
  Suite 2: Theorem 2(a) (Conjecture 5.1 `cexp` — Empty-face collapse):
           Exact enumeration of all 60 labeled 3-regular non-bipartite graphs
           on 6 vertices (S_6-symmetry edge probability), explicit empty-face
           non-bipartite witness on n=8, and exact rational Markov decay.
  Suite 3: Theorem 2(b) Lemma 3.2 (Odd-cut Pfaffian contraction identity):
           Exact multivariate polynomial identity Pf(T_G)|_Q' = sgn(pi)*Pf(V^T T_ext V)
           over Z[x_e] on K_6 (contiguous & non-contiguous cuts), K_8, and Petersen.
  Suite 4: Theorem 2(b) Lemma 3.3 (Reordered MSV single-source l-sink ABP):
           Exhaustive verification of the MSV sign-reversing involution on all
           nonzero non-cycle alternating clow sequences (m=4, 6, 8), exact symbolic
           verification of all l sub-Pfaffians in Z[a_ij] (l=1, 3, 5), and exact
           mod-p verification (l=7, 9, 11, 13) with exact state-count bound.
  Suite 5: Theorem 2(b) Lemma 3.4 (Explicit linear symbolic determinant M):
           Symbolic entry-linearity verification and exact mod-p verification of
           det(M) = det(T_G)|_Q across K_6 (contiguous & non-contiguous), K_8,
           K_10, K_12, K_14, Petersen, and empty-face witness.
  Suite 6: Self-AST purity check (pure stdlib, zero float/complex/ast.Div/neg-Pow).
"""

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path
import random
import sys


# ============================================================================
# Exact Multivariate Polynomial Arithmetic over Z (dict: monom_tuple -> int)
# ============================================================================

def poly_zero():
    return {}


def poly_const(c):
    return {(): c} if c != 0 else {}


def poly_var(name, c=1):
    return {((name, 1),): c} if c != 0 else {}


def poly_add(p, q):
    res = dict(p)
    for m, c in q.items():
        nc = res.get(m, 0) + c
        if nc == 0:
            res.pop(m, None)
        else:
            res[m] = nc
    return res


def poly_sub(p, q):
    res = dict(p)
    for m, c in q.items():
        nc = res.get(m, 0) - c
        if nc == 0:
            res.pop(m, None)
        else:
            res[m] = nc
    return res


def poly_neg(p):
    return {m: -c for m, c in p.items()}


def poly_scale(p, s):
    if s == 0:
        return {}
    return {m: c * s for m, c in p.items()}


def monom_mul(m1, m2):
    if not m1:
        return m2
    if not m2:
        return m1
    d = dict(m1)
    for k, v in m2:
        d[k] = d.get(k, 0) + v
    return tuple(sorted(d.items()))


def poly_mul(p, q):
    if not p or not q:
        return {}
    res = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = monom_mul(m1, m2)
            nc = res.get(m, 0) + c1 * c2
            if nc == 0:
                res.pop(m, None)
            else:
                res[m] = nc
    return res


def pfaffian_poly(M):
    """Exact Pfaffian of an m x m skew-symmetric matrix of polynomials (m even)."""
    m = len(M)
    if m == 0:
        return poly_const(1)
    if m == 2:
        return dict(M[0][1])
    res = poly_zero()
    for j in range(1, m):
        if not M[0][j]:
            continue
        idx = [k for k in range(1, m) if k != j]
        sub = [[M[r][c] for c in idx] for r in idx]
        term = poly_mul(M[0][j], pfaffian_poly(sub))
        if (j - 1) % 2 == 1:
            term = poly_neg(term)
        res = poly_add(res, term)
    return res


def det_mod(A, mod):
    """Exact determinant over F_mod via Gaussian elimination."""
    m = len(A)
    M = [[A[i][j] % mod for j in range(m)] for i in range(m)]
    det = 1
    for col in range(m):
        piv = -1
        for r in range(col, m):
            if M[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            det = (-det) % mod
        pv = M[col][col]
        det = (det * pv) % mod
        inv = pow(pv, mod - 2, mod)
        row_c = M[col]
        for r in range(col + 1, m):
            if M[r][col] != 0:
                f = (M[r][col] * inv) % mod
                row_r = M[r]
                for j in range(col, m):
                    row_r[j] = (row_r[j] - f * row_c[j]) % mod
    return det


def perm_sign(perm):
    """Exact sign (+1 or -1) of a permutation of 0..n-1."""
    inv = 0
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return 1 if (inv % 2 == 0) else -1


# ============================================================================
# Suite 1: Theorem 1 — Question 4.5 / ICALP Question 19
# ============================================================================

def rref_nullspace_Q(rows, ncols):
    """Exact RREF over Q using Fraction (no ast.Div)."""
    A = [[Fraction(x, 1) for x in r] for r in rows]
    nrows = len(A)
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        inv = Fraction(pv.denominator, pv.numerator)
        A[r] = [x * inv for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(ncols)]
        piv_cols.append(c)
        r += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0, 1)] * ncols
        vec[fc] = Fraction(1, 1)
        for idx, pc in enumerate(piv_cols):
            vec[pc] = -A[idx][fc]
        basis.append(vec)
    return len(free_cols), basis


def rref_nullity_mod(rows, ncols, mod):
    """Exact nullspace dimension over F_mod."""
    A = [[x % mod for x in r] for r in rows]
    nrows = len(A)
    rank = 0
    for c in range(ncols):
        piv = -1
        for i in range(rank, nrows):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][c], mod - 2, mod)
        A[rank] = [(x * inv) % mod for x in A[rank]]
        for i in range(nrows):
            if i != rank and A[i][c] != 0:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[rank][j]) % mod for j in range(ncols)]
        rank += 1
    return ncols - rank


def build_theorem1_exponents(n):
    """Variables: x_1..x_N (0..N-1), y_1..y_N (N..2N-1), where N = n + 1."""
    N = n + 1
    m = 2 * N
    S = []
    for r in range(N - 1):
        e = [0] * m
        e[r] = 4
        e[r + 1] = 2
        S.append(tuple(e))
    for r in range(N - 1):
        e = [0] * m
        e[N + r] = 4
        e[N + r + 1] = 2
        S.append(tuple(e))
    eL = [0] * m
    eL[N - 1] = 3
    eL[2 * N - 1] = 3
    S.append(tuple(eL))
    gamma = [0] * m
    gamma[N - 1] = 6
    return N, m, S, tuple(gamma)


def lie_stab_rows(exponents, m):
    monom_eqs = {}
    for e in exponents:
        for i in range(m):
            if e[i] == 0:
                continue
            for j in range(m):
                ne = list(e)
                ne[i] -= 1
                ne[j] += 1
                ne = tuple(ne)
                dct = monom_eqs.setdefault(ne, {})
                v = i * m + j
                dct[v] = dct.get(v, 0) - e[i]
    ncols = m * m
    rows = []
    tr_row = [0] * ncols
    for i in range(m):
        tr_row[i * m + i] = 1
    rows.append(tr_row)
    for dct in monom_eqs.values():
        row = [0] * ncols
        for v, coeff in dct.items():
            row[v] = coeff
        rows.append(row)
    return rows, ncols


def suite1_kempf_1ps():
    print("=== Suite 1: Theorem 1 (Question 4.5 / ICALP Question 19) ===")
    for n in range(1, 8):
        N, m, S, gamma = build_theorem1_exponents(n)
        Sg = S + [gamma]

        # 1. Exact L1 distances
        min_d_S = min(
            sum(abs(a - b) for a, b in zip(S[i], S[j]))
            for i in range(len(S)) for j in range(i + 1, len(S))
        )
        min_d_Sg = min(
            sum(abs(a - b) for a, b in zip(Sg[i], Sg[j]))
            for i in range(len(Sg)) for j in range(i + 1, len(Sg))
        )
        assert min_d_S == 8, f"n={n}: expected min_d_S=8, got {min_d_S}"
        assert min_d_Sg == 6, f"n={n}: expected min_d_Sg=6, got {min_d_Sg}"

        # 2. Exact rational barycenter sum w_a * a == (1,...,1)
        w_M = []
        for r in range(1, N):
            wr = (Fraction(1, 1) - (Fraction(-1, 2) ** r)) * Fraction(1, 6)
            assert Fraction(1, 8) <= wr <= Fraction(1, 4)
            w_M.append(wr)
        w_L = (Fraction(2, 1) + (Fraction(-1, 2) ** (N - 1))) * Fraction(1, 9)
        assert Fraction(1, 6) <= w_L <= Fraction(1, 4)
        weights = w_M + list(w_M) + [w_L]
        bary = [sum(weights[idx] * S[idx][j] for idx in range(len(S))) for j in range(m)]
        assert bary == [Fraction(1, 1)] * m

        # 3. Exact Bombieri-Weyl criticality checks on sl(2N) basis
        S_set = set(S)
        for a in S:
            for i in range(m):
                if a[i] == 0:
                    continue
                for j in range(m):
                    if i == j:
                        continue
                    sh = list(a)
                    sh[i] -= 1
                    sh[j] += 1
                    assert tuple(sh) not in S_set
        for i in range(m - 1):
            # Traceless diagonal basis vector e_i - e_{i+1}
            assert bary[i] - bary[i + 1] == 0

        # 4. Exact invertibility of log-scaling linear system for (v_1..v_N, C)
        # Equations: 4 v_r + 2 v_{r+1} - C = s_{M_r} (r=0..N-2), 6 v_{N-1} - C = s_L, 2 sum v_r = 0
        # Determinant of (N+1)x(N+1) matrix should be nonzero!
        mat_scale = []
        for r in range(N - 1):
            row = [0] * (N + 1)
            row[r] = 4
            row[r + 1] = 2
            row[N] = -1
            mat_scale.append(row)
        rowL = [0] * (N + 1)
        rowL[N - 1] = 6
        rowL[N] = -1
        mat_scale.append(rowL)
        rowTr = [2] * N + [0]
        mat_scale.append(rowTr)
        null_sc, _ = rref_nullspace_Q(mat_scale, N + 1)
        assert null_sc == 0, f"Log-scaling system singular for n={n}"

        # 5. Exact Lie algebra stabilizers over Q
        rows_f, ncols = lie_stab_rows(S, m)
        dim_f, basis_f = rref_nullspace_Q(rows_f, ncols)
        assert dim_f == 1, f"n={n}: expected dim stab(f_n)=1, got {dim_f}"

        k_star = [(-2) ** r for r in range(N)] + [-((-2) ** r) for r in range(N)]
        assert sum(k_star) == 0
        assert len(set(k_star)) == m
        assert math.gcd(*[abs(x) for x in k_star]) == 1

        vec = basis_f[0]
        for i in range(m):
            for j in range(m):
                if i != j:
                    assert vec[i * m + j] == 0
        diag = [vec[i * m + i] for i in range(m)]
        # k_star[0] == 1 so diag[i] == diag[0] * k_star[i]
        assert all(diag[i] == diag[0] * k_star[i] for i in range(m))

        rows_g, _ = lie_stab_rows(Sg, m)
        dim_g, _ = rref_nullspace_Q(rows_g, ncols)
        assert dim_g == 0, f"n={n}: expected dim stab(g_n)=0, got {dim_g}"

        # 6. Positive characteristic check for p in {5, 7, 11} (n=1..4)
        if n <= 4:
            for p in (5, 7, 11):
                assert rref_nullity_mod(rows_f, ncols, p) == 1
                assert rref_nullity_mod(rows_g, ncols, p) == 0

        # 7. Explicit 1-PS lambda_n^*(t) action and total degree
        eps_N = 1 if (N % 2 == 0) else -1
        lam = [eps_N * x for x in k_star]
        assert sum(lam) == 0
        for a in S:
            assert -sum(lam[j] * a[j] for j in range(m)) == 0
        t_exp = -sum(lam[j] * gamma[j] for j in range(m))
        assert t_exp == 3 * (2 ** N)
        tot_deg = sum(abs(x) for x in lam)
        assert tot_deg == (2 ** (n + 2)) - 2
        print(
            f"  n={n} (N={N}, m={m:2d}): minL1(S)=8, minL1(Sg)=6, "
            f"dim_stab(f)=1, dim_stab(g)=0, deg(lambda)={tot_deg}, t^{t_exp} OK"
        )
    print("Suite 1 PASSED.\n")


# ============================================================================
# Suite 2: Theorem 2(a) — Conjecture 5.1 (Empty-Face Collapse)
# ============================================================================

def is_bipartite(n, adj):
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        q = [s]
        while q:
            u = q.pop()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def suite2_empty_face_collapse():
    print("=== Suite 2: Theorem 2(a) (Conjecture 5.1 Empty-Face Collapse) ===")
    # 1. Enumerate ALL 3-regular non-bipartite simple graphs on [6]
    all_edges_6 = list(itertools.combinations(range(6), 2))
    nb_graphs = []
    for edge_subset in itertools.combinations(all_edges_6, 9):
        deg = [0] * 6
        adj = [[] for _ in range(6)]
        for u, v in edge_subset:
            deg[u] += 1
            deg[v] += 1
            adj[u].append(v)
            adj[v].append(u)
        if all(d == 3 for d in deg) and not is_bipartite(6, adj):
            nb_graphs.append(set(edge_subset))
    assert len(nb_graphs) == 60, f"Expected 60 labeled prisms on [6], got {len(nb_graphs)}"
    for e in all_edges_6:
        cnt = sum(1 for G in nb_graphs if e in G)
        assert Fraction(cnt, len(nb_graphs)) == Fraction(3, 5)
    # Check Markov inequality on C1 = {0, 1, 2}
    C1 = {0, 1, 2}
    internal_counts = [sum(1 for (u, v) in G if u in C1 and v in C1) for G in nb_graphs]
    exp_int = Fraction(sum(internal_counts), len(nb_graphs))
    assert exp_int == Fraction(3 * 2 * 3, 2 * 5)  # binom(3,2) * 3/5 = 9/5
    prob_nonempty = Fraction(sum(1 for c in internal_counts if c >= 1), len(nb_graphs))
    assert prob_nonempty <= exp_int
    print(f"  [6] 3-reg non-bipartite: count=60, exact edge prob=3/5, E[|E(C1)|]={exp_int} OK")

    # 2. Explicit non-bipartite graph on n=8 where C1={0,1,2} is independent,
    #    det(T_G) != 0 (has perfect matchings), yet Q = empty so det(T_G)|_Q == 0!
    #    Vertices 0,1,2 connected to 3,4,5,6,7 plus an odd cycle (3,4,5) inside {3..7}!
    edges_8 = []
    for u in (0, 1, 2):
        for v in (3, 4, 5, 6, 7):
            edges_8.append((u, v))
    edges_8.extend([(3, 4), (4, 5), (3, 5), (5, 6), (6, 7), (3, 7)])
    adj_8 = [[] for _ in range(8)]
    for u, v in edges_8:
        adj_8[u].append(v)
        adj_8[v].append(u)
    assert not is_bipartite(8, adj_8)
    # Count perfect matchings and check EVERY perfect matching crosses C1 exactly 3 times
    edge_set_8 = set(edges_8)
    pm_count = 0
    for perm in itertools.permutations(range(8)):
        # Canonical matching: pairs (perm[2i], perm[2i+1]) with perm[2i] < perm[2i+1] and increasing firsts
        ok = True
        pairs = []
        for i in range(4):
            a, b = perm[2 * i], perm[2 * i + 1]
            if a > b or (a, b) not in edge_set_8:
                ok = False
                break
            if i > 0 and a < perm[2 * (i - 1)]:
                ok = False
                break
            pairs.append((a, b))
        if ok:
            pm_count += 1
            cross = sum(1 for (a, b) in pairs if (a in C1) != (b in C1))
            assert cross == 3, f"Expected 3 cross edges, got {cross}"
    assert pm_count > 0
    print(f"  n=8 non-bipartite witness with E(G[C1])=empty: {pm_count} perfect matchings, ALL cross C1 3 times -> Q=empty, f=0 OK")

    # 3. Pure-integer verification of Markov decay bound E[|E(C1)|] = binom(l,2)*d/(n-1)
    #    for a = 1/5 (l ~ n^{1/5}, d ~ n^{1/2}) across powers n = 2^10, 2^20, 2^30
    prev = None
    for k_pow in (10, 20, 30, 60):
        n = 2 ** k_pow
        d = 2 ** (k_pow // 2)
        l = 2 ** (k_pow // 5) + 1  # odd >= n^{1/5}
        bound = Fraction(l * (l - 1) * d, 2 * (n - 1))
        if prev is not None:
            assert bound < prev
        prev = bound
    assert prev < Fraction(1, 100)
    print(f"  Markov bound at n=2^60 (a=1/5): <= {prev.numerator}/{prev.denominator} (< 1/100) OK")
    print("Suite 2 PASSED.\n")


# ============================================================================
# Suite 3: Theorem 2(b) Lemma 3.2 — Exact Symbolic Odd-Cut Contraction
# ============================================================================

def tutte_poly_matrix(n, edges):
    T = [[poly_zero() for _ in range(n)] for _ in range(n)]
    for u, v in edges:
        a, b = (u, v) if u < v else (v, u)
        sym = poly_var(f"x_{a}_{b}")
        T[a][b] = sym
        T[b][a] = poly_neg(sym)
    return T


def pfaffian_face_direct(n, edges, cuts):
    """Direct exact sum over perfect matchings M of G with |M cap delta(C_i)| = 1 for all i."""
    edge_set = set((min(u, v), max(u, v)) for u, v in edges)
    adj = [set() for _ in range(n)]
    for a, b in edge_set:
        adj[a].add(b)
        adj[b].add(a)

    res = poly_zero()

    def backtrack(rem, pairs):
        nonlocal res
        if not rem:
            for C in cuts:
                cross = sum(1 for (a, b) in pairs if (a in C) != (b in C))
                if cross != 1:
                    return
            seq = []
            monom = []
            for a, b in pairs:
                seq.append(a)
                seq.append(b)
                monom.append((f"x_{a}_{b}", 1))
            sgn = perm_sign(seq)
            term = {tuple(sorted(monom)): sgn}
            res = poly_add(res, term)
            return
        u = rem[0]
        rest = rem[1:]
        for idx, v in enumerate(rest):
            if v in adj[u]:
                nxt = rest[:idx] + rest[idx + 1:]
                pairs.append((u, v))
                backtrack(nxt, pairs)
                pairs.pop()

    backtrack(list(range(n)), [])
    return res


def check_contraction_poly(label, n, edges, cuts):
    T = tutte_poly_matrix(n, edges)
    pf_direct = pfaffian_face_direct(n, edges, cuts)

    ordered_cuts = [sorted(C) for C in cuts]
    used = set()
    for C in ordered_cuts:
        used.update(C)
    R = [v for v in range(n) if v not in used]
    pi = [u for C in ordered_cuts for u in C] + R
    sgn_pi = perm_sign(pi)

    k = len(ordered_cuts)
    r = len(R)
    m = k + r
    V = [[poly_zero() for _ in range(m)] for _ in range(n)]
    for idx_c, C in enumerate(ordered_cuts):
        l = len(C)
        assert l % 2 == 1
        T_C = [[T[u][v] for v in C] for u in C]
        for pos, u in enumerate(C):
            rem = [p for p in range(l) if p != pos]
            sub = [[T_C[a][b] for b in rem] for a in rem]
            val = pfaffian_poly(sub)
            if pos % 2 == 1:
                val = poly_neg(val)
            V[u][idx_c] = val
    for idx_r, u in enumerate(R):
        V[u][k + idx_r] = poly_const(1)

    T_ext = [[dict(T[i][j]) for j in range(n)] for i in range(n)]
    for C in ordered_cuts:
        for u in C:
            for v in C:
                T_ext[u][v] = poly_zero()

    # Compute T_hat = V^T T_ext V and also check == V^T T V!
    def matmul_poly(A, B):
        ra, ca, cb = len(A), len(A[0]), len(B[0])
        out = [[poly_zero() for _ in range(cb)] for _ in range(ra)]
        for i in range(ra):
            for t in range(ca):
                if not A[i][t]:
                    continue
                for j in range(cb):
                    if not B[t][j]:
                        continue
                    out[i][j] = poly_add(out[i][j], poly_mul(A[i][t], B[t][j]))
        return out

    VT = [[V[i][j] for i in range(n)] for j in range(m)]
    T_hat = matmul_poly(matmul_poly(VT, T_ext), V)
    T_hat_full = matmul_poly(matmul_poly(VT, T), V)
    assert T_hat == T_hat_full

    pf_hat = pfaffian_poly(T_hat)
    expected = pf_hat if sgn_pi == 1 else poly_neg(pf_hat)
    assert pf_direct == expected, f"{label}: symbolic mismatch!"
    print(f"  {label}: sgn(pi)={sgn_pi:+d}, terms={len(pf_direct)}, Pf(T_G)|_Q == sgn(pi)*Pf(V^T T_ext V) EXACT!")


def suite3_contraction_identity():
    print("=== Suite 3: Theorem 2(b) Lemma 3.2 (Exact Symbolic Contraction) ===")
    K6 = list(itertools.combinations(range(6), 2))
    K8 = list(itertools.combinations(range(8), 2))
    pet = (
        [(i, (i + 1) % 5) for i in range(5)]
        + [(i, i + 5) for i in range(5)]
        + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    )
    check_contraction_poly("K_6 contiguous [3,3]", 6, K6, [{0, 1, 2}, {3, 4, 5}])
    check_contraction_poly("K_6 non-contiguous {0,2,4},{1,3,5}", 6, K6, [{0, 2, 4}, {1, 3, 5}])
    check_contraction_poly("K_6 single cut [3], |R|=3", 6, K6, [{0, 1, 2}])
    check_contraction_poly("K_8 cuts [3,3], |R|=2", 8, K8, [{0, 1, 2}, {3, 4, 5}])
    check_contraction_poly("K_8 single cut [5], |R|=3", 8, K8, [{0, 1, 2, 3, 4}])
    check_contraction_poly("Petersen (n=10) cuts [5,5]", 10, pet, [{0, 1, 2, 3, 4}, {5, 6, 7, 8, 9}])
    print("Suite 3 PASSED.\n")


# ============================================================================
# Suite 4: Theorem 2(b) Lemma 3.3 — MSV Involution & Reordered l-Sink ABP
# ============================================================================

def msv_clow_seq_weight_poly(clows):
    """Exact symbolic weight of an alternating clow sequence in Z[x_{i,j}]."""
    prod = poly_const(1)
    for C in clows:
        L = len(C)
        c_prod = poly_const(-1)
        for t in range(L):
            u = C[t]
            v = C[(t + 1) % L]
            pu = u ^ 1
            s0 = 1 if (u % 2 == 0) else -1
            if pu == v:
                return poly_zero()
            a, b = (pu, v) if pu < v else (v, pu)
            sgn_M = 1 if pu < v else -1
            edge_poly = poly_var(f"x_{a}_{b}", s0 * sgn_M)
            c_prod = poly_mul(c_prod, edge_poly)
        prod = poly_mul(prod, c_prod)
    return prod


def msv_involution(clows):
    """Exact sign-reversing involution on nonzero non-cycle alternating clow sequences."""
    q = len(clows)
    # Find largest j such that (clows[j+1:]) is simple pair-disjoint AND clows[j] violates it
    suffix_pairs = {}  # pair_even -> clow_idx
    j = q - 1
    while j >= 0:
        C = clows[j]
        seen_here = set()
        ok = True
        for u in C:
            pe = u & ~1
            if pe in seen_here or pe in suffix_pairs:
                ok = False
                break
            seen_here.add(pe)
        if not ok:
            break
        for pe in seen_here:
            suffix_pairs[pe] = j
        j -= 1
    assert j >= 0, "Called on a genuine cycle cover!"

    Cj = list(clows[j])
    L = len(Cj)
    # Scan t = 0..L-1 for first repeat or intersection with suffix
    seen_pos = {}  # pair_even -> index in Cj
    t_star = -1
    mode = None
    hit_info = None
    for t, u in enumerate(Cj):
        pe = u & ~1
        if pe in seen_pos:
            t_star = t
            t1 = seen_pos[pe]
            mode = "A1" if (Cj[t] == Cj[t1]) else "A2"
            hit_info = t1
            break
        if pe in suffix_pairs:
            t_star = t
            mode = "B"
            hit_info = suffix_pairs[pe]
            break
        seen_pos[pe] = t
    assert mode is not None

    if mode == "A1":
        t1 = hit_info
        K = Cj[t1:t_star]
        # Find min pair in K
        min_idx = min(range(len(K)), key=lambda idx: (K[idx] & ~1))
        if K[min_idx] % 2 == 0:
            C_new = tuple(K[min_idx:] + K[:min_idx])
        else:
            # Reverse cycle starting at K[min_idx]^1
            rev = [K[min_idx] ^ 1]
            for step in range(1, len(K)):
                rev.append(K[(min_idx - step) % len(K)] ^ 1)
            C_new = tuple(rev)
        Cj_new = tuple(Cj[:t1 + 1] + Cj[t_star + 1:])
        new_clows = list(clows[:j]) + [Cj_new] + list(clows[j + 1:])
        # Insert C_new in sorted head order among j+1..
        pos = j + 1
        while pos < len(new_clows) and new_clows[pos][0] < C_new[0]:
            pos += 1
        new_clows.insert(pos, C_new)
        return tuple(new_clows), "A1"

    if mode == "B":
        p = hit_info
        Cp = list(clows[p])
        u_target = Cj[t_star]
        pe = u_target & ~1
        v_idx = next(idx for idx, x in enumerate(Cp) if (x & ~1) == pe)
        if Cp[v_idx] == u_target:
            K = Cp[v_idx:] + Cp[:v_idx]
        else:
            K = [Cp[v_idx] ^ 1]
            for step in range(1, len(Cp)):
                K.append(Cp[(v_idx - step) % len(Cp)] ^ 1)
        assert K[0] == u_target
        Cj_new = tuple(Cj[:t_star] + K + Cj[t_star:])
        new_clows = list(clows[:j]) + [Cj_new] + [clows[idx] for idx in range(j + 1, q) if idx != p]
        return tuple(new_clows), "B"

    # mode == "A2"
    t1 = hit_info
    mid = Cj[t1 + 1:t_star]
    assert len(mid) >= 1
    mid_rev = [x ^ 1 for x in reversed(mid)]
    Cj_new = tuple(Cj[:t1 + 1] + mid_rev + Cj[t_star:])
    new_clows = list(clows)
    new_clows[j] = Cj_new
    return tuple(new_clows), "A2"


def enumerate_nonzero_clow_seqs_h0(m):
    """Enumerate all alternating clow sequences of length r=m//2 with h_1=0 and no u -> u^1 step."""
    r = m // 2
    seqs = []

    def gen_clows(min_h, rem_len, acc):
        if rem_len == 0:
            seqs.append(tuple(acc))
            return
        # If acc is empty, force h = 0; else choose even h >= min_h
        heads = [0] if not acc else list(range(min_h, m, 2))
        for h in heads:
            # Generate clow of length L in 1..rem_len with head h and intermediate vertices >= h+2
            for L in range(1, rem_len + 1):
                def gen_walk(walk):
                    if len(walk) == L:
                        if (walk[-1] ^ 1) != h:
                            acc.append(tuple(walk))
                            gen_clows(h + 2, rem_len - L, acc)
                            acc.pop()
                        return
                    prev_partner = walk[-1] ^ 1
                    for u2 in range(h + 2, m):
                        if u2 != prev_partner:
                            walk.append(u2)
                            gen_walk(walk)
                            walk.pop()
                gen_walk([h])

    gen_clows(0, r, [])
    return seqs


def build_subpfaffians_abp_generic(l, entry_fn, zero_val, one_val, neg_one_val, add_fn, mul_const_fn):
    """
    Build reordered MSV single-source l-sink ABP matrix N (strictly upper triangular)
    for an l x l skew-symmetric matrix T_block (l odd, l >= 1).
    entry_fn(a, b) returns T_block[a, b] for 0 <= a, b < l.
    """
    assert l % 2 == 1
    m = l + 1
    r = m // 2

    states = []
    st_idx = {}

    def get_id(st):
        if st not in st_idx:
            st_idx[st] = len(states)
            states.append(st)
        return st_idx[st]

    src = get_id(("START",))
    edges = []

    layer_nodes = {0: set()}
    for h in [0] + list(range(2, m, 2)):
        if h >= 2 and r < 2:
            continue
        nid = get_id(("L", 0, h, h))
        edges.append((src, nid, one_val))
        layer_nodes[0].add((h, h))

    sinks = [None] * l
    for lay in range(r):
        nxt = set()
        for (h, u) in sorted(layer_nodes.get(lay, set())):
            uid = get_id(("L", lay, h, u))
            pu = u ^ 1
            s0 = 1 if (u % 2 == 0) else -1
            if h >= 2:
                if lay + 1 <= r - 2:
                    for u2 in range(h + 2, m):
                        if pu == u2:
                            continue
                        w = mul_const_fn(entry_fn(pu - 1, u2 - 1), s0)
                        vid = get_id(("L", lay + 1, h, u2))
                        edges.append((uid, vid, w))
                        nxt.add((h, u2))
                if pu != h:
                    w_close = mul_const_fn(entry_fn(pu - 1, h - 1), -s0)
                    if lay + 1 <= r - 2:
                        for h2 in range(h + 2, m, 2):
                            vid = get_id(("L", lay + 1, h2, h2))
                            edges.append((uid, vid, w_close))
                            nxt.add((h2, h2))
                    vid0 = get_id(("L", lay + 1, 0, 0))
                    edges.append((uid, vid0, w_close))
                    nxt.add((0, 0))
            else:
                if lay + 1 <= r - 1:
                    for u2 in range(2, m):
                        if pu == u2:
                            continue
                        w = mul_const_fn(entry_fn(pu - 1, u2 - 1), s0)
                        vid = get_id(("L", lay + 1, 0, u2))
                        edges.append((uid, vid, w))
                        nxt.add((0, u2))
                if lay + 1 == r:
                    target_u = pu - 1
                    if sinks[target_u] is None:
                        sinks[target_u] = get_id(("SINK", target_u))
                    edges.append((uid, sinks[target_u], one_val if s0 == 1 else neg_one_val))
        layer_nodes[lay + 1] = nxt

    for u in range(l):
        if sinks[u] is None:
            sinks[u] = get_id(("SINK", u))

    def sort_key(st):
        if st[0] == "START":
            return (-1, 0, 0, 0)
        if st[0] == "SINK":
            return (r + 1, st[1], 0, 0)
        return (st[1], st[2], st[3], 0)

    order = sorted(range(len(states)), key=lambda i: sort_key(states[i]))
    remap = {old: new for new, old in enumerate(order)}
    sz = len(states)
    N = [[zero_val for _ in range(sz)] for _ in range(sz)]
    for u_id, v_id, w in edges:
        ru, rv = remap[u_id], remap[v_id]
        assert ru < rv
        N[ru][rv] = add_fn(N[ru][rv], w)
    return N, remap[src], [remap[s] for s in sinks]


def suite4_msv_abp():
    print("=== Suite 4: Theorem 2(b) Lemma 3.3 (MSV Involution & l-Sink ABP) ===")
    # 1. Exhaustive verification of the MSV involution on m = 4, 6, 8!
    for m in (4, 6, 8):
        r = m // 2
        seqs = enumerate_nonzero_clow_seqs_h0(m)
        cycle_covers = []
        non_cycles = []
        for cs in seqs:
            pairs_seen = [u & ~1 for C in cs for u in C]
            if len(set(pairs_seen)) == r:
                cycle_covers.append(cs)
            else:
                non_cycles.append(cs)
        mode_counts = {"A1": 0, "A2": 0, "B": 0}
        for cs in non_cycles:
            img, mode = msv_involution(cs)
            mode_counts[mode] += 1
            assert img != cs, f"Fixed point found: {cs}"
            assert img[0][0] == 0, f"h_1 not preserved: {cs} -> {img}"
            back, mode_back = msv_involution(img)
            assert back == cs, f"Not an involution: {cs} -> {img} -> {back}"
            if mode == "A1":
                assert mode_back == "B"
            elif mode == "B":
                assert mode_back == "A1"
            else:
                assert mode_back == "A2"
            w1 = msv_clow_seq_weight_poly(cs)
            w2 = msv_clow_seq_weight_poly(img)
            assert poly_add(w1, w2) == poly_zero(), f"Not sign-reversing: {cs} -> {img}"
        if m == 8:
            assert all(mode_counts[k] > 0 for k in ("A1", "A2", "B")), f"Missing mode at m=8: {mode_counts}"
        # Also verify sum over cycle covers equals Pf(M) for m = 4, 6 (exact in Z[x]) and m = 8
        T_m = [[poly_zero() for _ in range(m)] for _ in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                s = poly_var(f"x_{i}_{j}")
                T_m[i][j] = s
                T_m[j][i] = poly_neg(s)
        sum_cc = poly_zero()
        for cs in cycle_covers:
            sum_cc = poly_add(sum_cc, msv_clow_seq_weight_poly(cs))
        assert sum_cc == pfaffian_poly(T_m)
        print(
            f"  MSV involution m={m}: {len(cycle_covers)} cycle covers (= Pf), "
            f"{len(non_cycles)} non-cycle clow seqs ALL paired sign-reversingly (modes={mode_counts})!"
        )

    # 2. Exact symbolic verification of reordered single-source l-sink ABP in Z[a_ij] for l = 1, 3, 5
    for l in (1, 3, 5):
        r = (l + 1) // 2
        T_b = [[poly_zero() for _ in range(l)] for _ in range(l)]
        for i in range(l):
            for j in range(i + 1, l):
                s = poly_var(f"a_{i}_{j}")
                T_b[i][j] = s
                T_b[j][i] = poly_neg(s)
        N, src, sinks = build_subpfaffians_abp_generic(
            l, lambda a, b: T_b[a][b], poly_zero(), poly_const(1), poly_const(-1), poly_add, poly_scale
        )
        sz = len(N)
        bound = r ** 3 - 2 * (r ** 2) + 5 * r - 1
        assert sz <= bound, f"l={l}: sz={sz} > bound={bound}"
        # Forward DP for row src of (I - N)^{-1}
        row = [poly_zero() for _ in range(sz)]
        row[src] = poly_const(1)
        for i in range(sz):
            if not row[i]:
                continue
            for j in range(i + 1, sz):
                if N[i][j]:
                    row[j] = poly_add(row[j], poly_mul(row[i], N[i][j]))
        for u in range(l):
            rem = [k for k in range(l) if k != u]
            sub = [[T_b[a][b] for b in rem] for a in rem]
            exp = pfaffian_poly(sub)
            if u % 2 == 1:
                exp = poly_neg(exp)
            assert row[sinks[u]] == exp, f"l={l}, u={u}: mismatch"
        print(f"  Reordered ABP l={l} (r={r}): states={sz} <= {bound}, ALL {l} sub-Pfaffians EXACT in Z[a_ij]!")

    # 3. Exact mod-p verification for l = 7, 9, 11, 13
    p = 1000003
    rng = random.Random(202612)
    for l in (7, 9, 11, 13):
        r = (l + 1) // 2
        T_b = [[0] * l for _ in range(l)]
        for i in range(l):
            for j in range(i + 1, l):
                val = rng.randint(1, 50)
                T_b[i][j] = val
                T_b[j][i] = (-val) % p
        N, src, sinks = build_subpfaffians_abp_generic(
            l,
            lambda a, b: T_b[a][b],
            0,
            1,
            p - 1,
            lambda x, y: (x + y) % p,
            lambda x, c: (x * c) % p,
        )
        sz = len(N)
        bound = r ** 3 - 2 * (r ** 2) + 5 * r - 1
        assert sz <= bound
        row = [0] * sz
        row[src] = 1
        for i in range(sz):
            if row[i] == 0:
                continue
            ri = row[i]
            Ni = N[i]
            for j in range(i + 1, sz):
                if Ni[j] != 0:
                    row[j] = (row[j] + ri * Ni[j]) % p
        v = [row[sinks[u]] for u in range(l)]
        # Verify T_b * v == 0 mod p and v[u]^2 == det(T_b[\hat u, \hat u]) mod p!
        for i in range(l):
            dot = sum(T_b[i][j] * v[j] for j in range(l)) % p
            assert dot == 0
        for u in range(l):
            rem = [k for k in range(l) if k != u]
            sub = [[T_b[a][b] for b in rem] for a in rem]
            assert (v[u] * v[u]) % p == det_mod(sub, p)
        print(f"  Reordered ABP l={l:2d} (r={r}): states={sz:3d} <= {bound:3d}, T*v=0 & v_u^2=minor mod p ALL MATCH!")
    print("Suite 4 PASSED.\n")


# ============================================================================
# Suite 5: Theorem 2(b) Lemma 3.4 — Full Linear Symbolic Determinant M
# ============================================================================

def build_full_linear_det_mod(T_num, cuts, p):
    n = len(T_num)
    ordered_cuts = [sorted(C) for C in cuts]
    used = set(u for C in ordered_cuts for u in C)
    R = [v for v in range(n) if v not in used]
    k = len(ordered_cuts)
    r = len(R)
    m_out = k + r

    T_ext = [[T_num[i][j] % p for j in range(n)] for i in range(n)]
    for C in ordered_cuts:
        for u in C:
            for v in C:
                T_ext[u][v] = 0

    blocks = []
    tot_N = 0
    for C in ordered_cuts:
        l = len(C)
        T_C = [[T_num[u][v] % p for v in C] for u in C]
        N_i, src_i, sinks_i = build_subpfaffians_abp_generic(
            l,
            lambda a, b, TC=T_C: TC[a][b],
            0,
            1,
            p - 1,
            lambda x, y: (x + y) % p,
            lambda x, c: (x * c) % p,
        )
        blocks.append((C, N_i, src_i, sinks_i))
        tot_N += len(N_i)

    D = tot_N + r
    sz_tot = m_out + 2 * D
    M = [[0] * sz_tot for _ in range(sz_tot)]

    # Build I - N_full (at [m_out : m_out+D, m_out : m_out+D]) and I - N_full^T (at [m_out+D:, m_out+D:])
    # Also record sink_to_vertex map for P (each row of P has at most one 1!)
    row_to_vertex = [-1] * D
    offset = 0
    for idx_c, (C, N_i, src_i, sinks_i) in enumerate(blocks):
        sz = len(N_i)
        for a in range(sz):
            M[m_out + offset + a][m_out + offset + a] = 1
            M[m_out + D + offset + a][m_out + D + offset + a] = 1
            for b in range(a + 1, sz):
                if N_i[a][b] != 0:
                    val = (-N_i[a][b]) % p
                    M[m_out + offset + a][m_out + offset + b] = val
                    M[m_out + D + offset + b][m_out + D + offset + a] = val
        # E[idx_c, offset + src_i] = 1
        M[idx_c][m_out + offset + src_i] = 1
        M[m_out + D + offset + src_i][idx_c] = 1
        for pos, u in enumerate(C):
            row_to_vertex[offset + sinks_i[pos]] = u
        offset += sz
    for idx_r, u in enumerate(R):
        M[m_out + offset + idx_r][m_out + offset + idx_r] = 1
        M[m_out + D + offset + idx_r][m_out + D + offset + idx_r] = 1
        M[k + idx_r][m_out + offset + idx_r] = 1
        M[m_out + D + offset + idx_r][k + idx_r] = 1
        row_to_vertex[offset + idx_r] = u

    # Fill -P T_ext P^T at [m_out : m_out+D, m_out+D : sz_tot]
    for a in range(D):
        ua = row_to_vertex[a]
        if ua == -1:
            continue
        for b in range(D):
            ub = row_to_vertex[b]
            if ub == -1:
                continue
            if T_ext[ua][ub] != 0:
                M[m_out + a][m_out + D + b] = (-T_ext[ua][ub]) % p
    return M


def det_face_via_interpolation_mod(T_num, cuts, p):
    """Extract [y^{2s}] det(T_tilde(y)) mod p via exact Lagrange interpolation at y = 1..2n+1."""
    n = len(T_num)
    s = len(cuts)
    pts = list(range(1, 2 * n + 2))
    f_vals = []
    for yv in pts:
        Ty = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if T_num[i][j] == 0:
                    continue
                ke = sum(1 for C in cuts if (i in C) != (j in C))
                val = (T_num[i][j] * pow(yv, ke, p)) % p
                Ty[i][j] = val
                Ty[j][i] = (-val) % p
        d_val = det_mod(Ty, p)
        f_vals.append((d_val * pow(yv, (p - 2) * (2 * s), p)) % p)

    # Lagrange interpolation at y = 0
    res = 0
    for i in range(len(pts)):
        num = 1
        den = 1
        for j in range(len(pts)):
            if i == j:
                continue
            num = (num * (-pts[j])) % p
            den = (den * (pts[i] - pts[j])) % p
        res = (res + f_vals[i] * num * pow(den, p - 2, p)) % p
    return res


def suite5_full_linear_det():
    print("=== Suite 5: Theorem 2(b) Lemma 3.4 (Full Linear Symbolic Determinant M) ===")
    # 1. Full symbolic matrix M affine-linearity check on K_6 with cuts [{0,1,2}, {3,4,5}]
    K6 = list(itertools.combinations(range(6), 2))
    T_sym = tutte_poly_matrix(6, K6)
    cuts_6 = [{0, 1, 2}, {3, 4, 5}]
    ordered_6 = [sorted(C) for C in cuts_6]
    T_ext_sym = [[dict(T_sym[i][j]) for j in range(6)] for i in range(6)]
    for C in ordered_6:
        for u in C:
            for v in C:
                T_ext_sym[u][v] = poly_zero()
    blocks_sym = []
    tot_N_sym = 0
    for C in ordered_6:
        T_C = [[T_sym[u][v] for v in C] for u in C]
        N_i, src_i, sinks_i = build_subpfaffians_abp_generic(
            len(C),
            lambda a, b, TC=T_C: TC[a][b],
            poly_zero(),
            poly_const(1),
            poly_const(-1),
            poly_add,
            poly_scale,
        )
        blocks_sym.append((C, N_i, src_i, sinks_i))
        tot_N_sym += len(N_i)
    D_sym = tot_N_sym
    m_sym = len(ordered_6)
    sz_sym = m_sym + 2 * D_sym
    M_sym = [[poly_zero() for _ in range(sz_sym)] for _ in range(sz_sym)]
    r2v_sym = [-1] * D_sym
    off_sym = 0
    for idx_c, (C, N_i, src_i, sinks_i) in enumerate(blocks_sym):
        sz = len(N_i)
        for a in range(sz):
            M_sym[m_sym + off_sym + a][m_sym + off_sym + a] = poly_const(1)
            M_sym[m_sym + D_sym + off_sym + a][m_sym + D_sym + off_sym + a] = poly_const(1)
            for b in range(a + 1, sz):
                if N_i[a][b]:
                    val = poly_neg(N_i[a][b])
                    M_sym[m_sym + off_sym + a][m_sym + off_sym + b] = val
                    M_sym[m_sym + D_sym + off_sym + b][m_sym + D_sym + off_sym + a] = val
        M_sym[idx_c][m_sym + off_sym + src_i] = poly_const(1)
        M_sym[m_sym + D_sym + off_sym + src_i][idx_c] = poly_const(1)
        for pos, u in enumerate(C):
            r2v_sym[off_sym + sinks_i[pos]] = u
        off_sym += sz
    for a in range(D_sym):
        ua = r2v_sym[a]
        if ua == -1:
            continue
        for b in range(D_sym):
            ub = r2v_sym[b]
            if ub == -1:
                continue
            if T_ext_sym[ua][ub]:
                M_sym[m_sym + a][m_sym + D_sym + b] = poly_neg(T_ext_sym[ua][ub])
    assert sz_sym == 38
    for row in M_sym:
        for entry in row:
            assert len(entry) <= 1, f"Multi-term entry in M: {entry}"
            for monom, coeff in entry.items():
                deg = sum(exp for _, exp in monom)
                assert deg <= 1, f"Non-linear entry in M: {entry}"
                assert coeff in (-1, 1), f"Non-unit coeff in M: {entry}"
    print("  Symbolic affine-linearity of every entry of full 38x38 M on K_6 verified (each entry in {0, +-1, +-x_e}).")

    # 2. Exact mod-p verification of det(M) == det(T_G)|_Q (with EXACT +1 sign!)
    p = 1000003
    rng = random.Random(314159)
    cases = [
        ("K_6 contiguous [3,3]", 6, list(itertools.combinations(range(6), 2)), [{0, 1, 2}, {3, 4, 5}]),
        ("K_6 non-contiguous {0,2,4},{1,3,5}", 6, list(itertools.combinations(range(6), 2)), [{0, 2, 4}, {1, 3, 5}]),
        ("K_8 cuts [3,3], |R|=2", 8, list(itertools.combinations(range(8), 2)), [{0, 1, 2}, {3, 4, 5}]),
        ("K_10 cuts [5,5]", 10, list(itertools.combinations(range(10), 2)), [{0, 1, 2, 3, 4}, {5, 6, 7, 8, 9}]),
        ("K_12 cuts [3,3,3,3]", 12, list(itertools.combinations(range(12), 2)), [{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {9, 10, 11}]),
        ("K_14 cuts [5,5,3], |R|=1", 14, list(itertools.combinations(range(14), 2)), [{0, 1, 2, 3, 4}, {5, 6, 7, 8, 9}, {10, 11, 12}]),
        (
            "Petersen (n=10) cuts [5,5]",
            10,
            [(i, (i + 1) % 5) for i in range(5)]
            + [(i, i + 5) for i in range(5)]
            + [(5 + i, 5 + (i + 2) % 5) for i in range(5)],
            [{0, 1, 2, 3, 4}, {5, 6, 7, 8, 9}],
        ),
        (
            "Empty-face n=8 (E(G[C1])=empty)",
            8,
            [(u, v) for u in (0, 1, 2) for v in (3, 4, 5, 6, 7)]
            + [(3, 4), (4, 5), (3, 5), (5, 6), (6, 7), (3, 7)],
            [{0, 1, 2}],
        ),
    ]
    for label, n, edges, cuts in cases:
        for trial in range(3):
            T_num = [[0] * n for _ in range(n)]
            for u, v in edges:
                a, b = (u, v) if u < v else (v, u)
                val = rng.randint(1, 100)
                T_num[a][b] = val
                T_num[b][a] = (-val) % p
            M = build_full_linear_det_mod(T_num, cuts, p)
            d_M = det_mod(M, p)
            d_face = det_face_via_interpolation_mod(T_num, cuts, p)
            assert d_M == d_face, f"{label} trial {trial}: det(M)={d_M} != det_face={d_face}"
            # Verify dimension bound
            r_rem = n - sum(len(C) for C in cuts)
            bound = len(cuts) + 3 * r_rem + 2 * sum(
                (((len(C) + 1) // 2) ** 3) - 2 * (((len(C) + 1) // 2) ** 2) + 5 * ((len(C) + 1) // 2) - 1
                for C in cuts
            )
            assert len(M) <= bound
        print(f"  {label}: size={len(M)}x{len(M)} <= {bound}, 3 random trials det(M) == (+1)*det(T_G)|_Q mod p EXACT!")
    print("Suite 5 PASSED.\n")


# ============================================================================
# Suite 6: Self-AST Purity Check
# ============================================================================

def suite6_ast_purity():
    print("=== Suite 6: Self-AST Purity Check ===")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "random", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.Name):
            assert node.id not in ("float", "complex"), f"Forbidden name: {node.id}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), f"Forbidden ast.Div at line {node.lineno}"
            if isinstance(node.op, ast.Pow):
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError(f"Negative ast.Pow at line {node.lineno}")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                    raise AssertionError(f"Negative ast.Pow at line {node.lineno}")
    print("  AST purity check passed (pure stdlib, zero float/complex/ast.Div/neg-Pow).")
    print("Suite 6 PASSED.\n")


def main():
    suite1_kempf_1ps()
    suite2_empty_face_collapse()
    suite3_contraction_identity()
    suite4_msv_abp()
    suite5_full_linear_det()
    suite6_ast_purity()
    print("ALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
