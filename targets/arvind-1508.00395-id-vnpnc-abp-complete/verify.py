#!/usr/bin/env python3
"""Exact-arithmetic verifier for targets/arvind-1508.00395-id-vnpnc-abp-complete.

Verifies all key lemmas, exact algebraic decompositions, matrix ranks over
Q, F_2, F_3, F_5, reductions (PAL^2 <=_abp D_2, PAL^2 <=_proj PER, transitivity),
combinatorial counts, and self-AST purity (pure stdlib, zero float/complex/Div/neg-Pow).
"""

import ast
from fractions import Fraction
from itertools import permutations, product
import math
import random
import sys


# ---------------------------------------------------------------------------
# Exact field arithmetic (Q via Fraction without ast.Div, or F_p for prime p)
# ---------------------------------------------------------------------------

def f_zero(p):
    return 0


def f_one(p):
    return 1


def f_cast(val, p):
    return (val % p) if p else int(val)


def f_add(a, b, p):
    return ((a + b) % p) if p else (a + b)


def f_sub(a, b, p):
    return ((a - b) % p) if p else (a - b)


def f_mul(a, b, p):
    return ((a * b) % p) if p else (a * b)


def f_div(a, b, p):
    assert b != 0
    if p:
        inv = pow(b, p - 2, p)
        return (a * inv) % p
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def exact_matrix_rank(mat, p=0):
    """Exact Gaussian elimination rank over Q (p=0) or F_p (prime p)."""
    if not mat or not mat[0]:
        return 0
    rows = len(mat)
    cols = len(mat[0])
    if p:
        A = [[x % p for x in row] for row in mat]
    else:
        A = [[x if isinstance(x, Fraction) else Fraction(x, 1) for x in row] for row in mat]
    rank = 0
    for c in range(cols):
        pivot = None
        for r in range(rank, rows):
            if A[r][c] != 0:
                pivot = r
                break
        if pivot is None:
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        piv_val = A[rank][c]
        for r in range(rank + 1, rows):
            if A[r][c] != 0:
                factor = f_div(A[r][c], piv_val, p)
                for j in range(c, cols):
                    A[r][j] = f_sub(A[r][j], f_mul(factor, A[rank][j], p), p)
        rank += 1
        if rank == rows:
            break
    return rank


# ---------------------------------------------------------------------------
# Exact noncommutative polynomial arithmetic over {0, 1}
# ---------------------------------------------------------------------------

def poly_add(p1, p2, p=0):
    res = dict(p1)
    for w, c in p2.items():
        nv = f_add(res.get(w, f_zero(p)), c, p)
        if nv == 0:
            res.pop(w, None)
        else:
            res[w] = nv
    return res


def poly_mul(p1, p2, p=0):
    res = {}
    for w1, c1 in p1.items():
        for w2, c2 in p2.items():
            w = w1 + w2
            nv = f_add(res.get(w, f_zero(p)), f_mul(c1, c2, p), p)
            if nv == 0:
                res.pop(w, None)
            else:
                res[w] = nv
    return res


def mat_mul(A, B, p=0):
    q = len(A)
    res = [[{} for _ in range(q)] for _ in range(q)]
    for i in range(q):
        for j in range(q):
            acc = {}
            for k in range(q):
                if A[i][k] and B[k][j]:
                    acc = poly_add(acc, poly_mul(A[i][k], B[k][j], p), p)
            res[i][j] = acc
    return res


def mat_id(q, p=0):
    res = [[{} for _ in range(q)] for _ in range(q)]
    one = f_one(p)
    for i in range(q):
        res[i][i] = {(): one}
    return res


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (Double-Tent Prefix Sum & Exact Fréchet Imbalance)
# ---------------------------------------------------------------------------

def build_double_tent(m):
    chi = [1] * m + [-1] * m + [1] * m + [-1] * m
    S = [0]
    for x in chi:
        S.append(S[-1] + x)
    return chi, S


def suite_1_frechet_lemma():
    # Check properties (P1)-(P4) for 1 <= m <= 12
    for m in range(1, 13):
        chi, S = build_double_tent(m)
        N = 4 * m
        # (P1) Boundary values
        assert S[0] == 0 and S[2 * m] == 0 and S[4 * m] == 0
        assert S[m] == m and S[3 * m] == m
        # (P2) 1-Lipschitzness
        for x in range(N + 1):
            for y in range(N + 1):
                assert abs(S[x] - S[y]) <= abs(x - y)
        # (P3) Palindromic symmetry
        for x in range(N + 1):
            assert S[N - x] == S[x]
        # (P4) Unimodality on [0, 2m]
        for r in range(2 * m + 1):
            for a1 in range(r + 1):
                for a2 in range(a1, r + 1):
                    assert S[a2] >= min(S[a1], S[r])

    # Exact DP minimax over all monotone paths for 1 <= m <= 10, 1 <= Delta <= 5, all 0 <= r <= 4m
    INF = 10 ** 9
    for m in range(1, 11):
        chi, S = build_double_tent(m)
        N = 4 * m
        for Delta in range(1, 6):
            bound = (m + 1) // 2 - (Delta // 2)
            worst_all_r = INF
            for r in range(N + 1):
                M_len = N - r
                dp = [[INF] * (M_len + 1) for _ in range(r + 1)]
                dp[0][0] = 0
                for a in range(r + 1):
                    for c in range(M_len + 1):
                        if a == 0 and c == 0:
                            continue
                        best_prev = INF
                        a_lo = max(0, a - Delta)
                        c_lo = max(0, c - Delta)
                        for pa in range(a_lo, a + 1):
                            for pc in range(c_lo, c + 1):
                                if pa == a and pc == c:
                                    continue
                                if dp[pa][pc] < best_prev:
                                    best_prev = dp[pa][pc]
                        cur = abs(S[a] + S[r + c] - S[r])
                        dp[a][c] = cur if cur > best_prev else best_prev
                val = dp[r][M_len]
                assert val >= bound, f"Failed m={m} Delta={Delta} r={r}: {val} < {bound}"
                if val < worst_all_r:
                    worst_all_r = val
            # Verify exact sharpness at Delta == 1
            if Delta == 1:
                assert worst_all_r == (m + 1) // 2, f"Expected sharp bound at Delta=1, m={m}"

    # Verify Case 2 symmetry identity on random paths
    rng = random.Random(2026)
    for m in (3, 5, 8):
        _, S = build_double_tent(m)
        N = 4 * m
        for r in range(2 * m + 1, N + 1):
            r_prime = N - r
            # Generate a random monotone path
            a_seq = [0]
            c_seq = [0]
            while a_seq[-1] < r or c_seq[-1] < N - r:
                da = rng.randint(0, min(2, r - a_seq[-1]))
                dc = rng.randint(0, min(2, N - r - c_seq[-1]))
                if da == 0 and dc == 0:
                    if a_seq[-1] < r:
                        da = 1
                    else:
                        dc = 1
                a_seq.append(a_seq[-1] + da)
                c_seq.append(c_seq[-1] + dc)
            d_len = len(a_seq) - 1
            for t in range(d_len + 1):
                ap = (N - r) - c_seq[d_len - t]
                cp = r - a_seq[d_len - t]
                lhs = S[ap] + S[r_prime + cp] - S[r_prime]
                rhs = S[a_seq[d_len - t]] + S[r + c_seq[d_len - t]] - S[r]
                assert lhs == rhs
    print("Suite 1 PASS: Lemma 1 (P1)-(P4), exact DP Fréchet bound (m<=10, Delta<=5, all r), sharpness, symmetry.")


# ---------------------------------------------------------------------------
# Suite 2: Combinatorial Count Identity & Asymptotic Inequality
# ---------------------------------------------------------------------------

def suite_2_combinatorial_and_asymptotic():
    for m in range(1, 26):
        N = 4 * m
        triples = set()
        subsets = set()
        for r in range(N + 1):
            for a in range(r + 1):
                for c in range(N - r + 1):
                    triples.add((r, a, c))
                    sub = (a, r + 1, r + c + 2)
                    assert 0 <= sub[0] < sub[1] < sub[2] <= N + 2
                    subsets.add(sub)
        expected = math.comb(N + 3, 3)
        assert len(triples) == expected
        assert len(subsets) == expected
        assert sum((r + 1) * (N - r + 1) for r in range(N + 1)) == expected

    # Check M(m) >= floor(m/4) whenever Delta <= m//2 for 1 <= m <= 100
    for m in range(1, 101):
        for Delta in range(1, m // 2 + 1):
            assert (m + 1) // 2 - (Delta // 2) >= m // 4

    # Check Corollary 1 elementary binomial bound for concrete (C, e, m1)
    for C, e, m1 in [(1, 1, 4), (2, 1, 4), (2, 2, 10), (3, 1, 8)]:
        K = 6 * e + 3
        m0 = max(
            m1,
            8 * (K + 1),
            343 * (C ** 6) * (10 ** (K + 1)) * math.factorial(K + 1) + 1,
        )
        t = m0 // 4
        assert t >= 2 * (K + 1)
        assert m0 <= 5 * t
        assert 2 * (t - K) > t
        comb_val = math.comb(t, K + 1)
        rhs_val = 343 * (C ** 6) * (m0 ** K)
        assert comb_val > rhs_val
        # Also directly check small explicit m where 2^(m//4) > comb(4m+3, 3) * C^6 * m^(6e)
        m_small = m1
        while (2 ** (m_small // 4)) <= math.comb(4 * m_small + 3, 3) * (C ** 6) * (m_small ** (6 * e)):
            m_small += 1
        assert m_small <= m0
    print("Suite 2 PASS: Combinatorial bijection sum=(4m+3 choose 3) (m<=25) and Corollary 1 asymptotic bounds.")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2 (Exact First-Hitting Decomposition & Matrix Rank Bound)
# ---------------------------------------------------------------------------

def build_H_RC(poly, m, p=0):
    """Build the 2^(2m) x 2^(2m) matrix H_{R, C}(poly) over field p."""
    N = 4 * m
    chi, _ = build_double_tent(m)
    R_pos = [i for i in range(N) if chi[i] == 1]
    C_pos = [i for i in range(N) if chi[i] == -1]
    rows_words = list(product((0, 1), repeat=2 * m))
    cols_words = list(product((0, 1), repeat=2 * m))
    zero = f_zero(p)
    H = [[zero] * (2 ** (2 * m)) for _ in range(2 ** (2 * m))]
    for ri, zR in enumerate(rows_words):
        for ci, zC in enumerate(cols_words):
            z = [0] * N
            for idx, pos in enumerate(R_pos):
                z[pos] = zR[idx]
            for idx, pos in enumerate(C_pos):
                z[pos] = zC[idx]
            val = poly.get(tuple(z), zero)
            if val != 0:
                H[ri][ci] = val
    return H


def verify_decomp_case(m, d, q, Delta, i0, j0, p, seed, check_exact_theta_ranks=True):
    rng = random.Random(seed)
    N = 4 * m
    chi, S = build_double_tent(m)
    M_thresh = (m + 1) // 2 - (Delta // 2)
    assert M_thresh >= 1

    # Random matrices M_b = sum_{e=0}^Delta M_b^{(e)}
    M_parts = {}
    for b in (0, 1):
        for e in range(Delta + 1):
            words_e = list(product((0, 1), repeat=e))
            mat = [[{} for _ in range(q)] for _ in range(q)]
            for i in range(q):
                for j in range(q):
                    poly = {}
                    for w in words_e:
                        c = f_cast(rng.randint(-2, 2), p)
                        if c != 0:
                            poly[w] = c
                    mat[i][j] = poly
            M_parts[(b, e)] = mat

    M_full = []
    for b in (0, 1):
        mat = [[{} for _ in range(q)] for _ in range(q)]
        for e in range(Delta + 1):
            for i in range(q):
                for j in range(q):
                    mat[i][j] = poly_add(mat[i][j], M_parts[(b, e)][i][j], p)
        M_full.append(mat)

    # Direct evaluation of degree-N component of (ID_d(M_0, M_1))_{i0, j0}
    F_direct = {}
    if d == 0:
        if i0 == j0 and N == 0:
            F_direct[()] = f_one(p)
    else:
        for w in product((0, 1), repeat=d):
            Mw = M_full[w[0]]
            for b in w[1:]:
                Mw = mat_mul(Mw, M_full[b], p)
            for k in range(q):
                if not Mw[i0][k] or not Mw[k][j0]:
                    continue
                by_len1 = {}
                for z1, c1 in Mw[i0][k].items():
                    if len(z1) <= N:
                        by_len1.setdefault(len(z1), []).append((z1, c1))
                by_len2 = {}
                for z2, c2 in Mw[k][j0].items():
                    if len(z2) <= N:
                        by_len2.setdefault(len(z2), []).append((z2, c2))
                for l1, items1 in by_len1.items():
                    items2 = by_len2.get(N - l1)
                    if not items2:
                        continue
                    for z1, c1 in items1:
                        for z2, c2 in items2:
                            z = z1 + z2
                            nv = f_add(F_direct.get(z, f_zero(p)), f_mul(c1, c2, p), p)
                            if nv == 0:
                                F_direct.pop(z, None)
                            else:
                                F_direct[z] = nv

    # Edge cases d <= 1
    if d <= 1:
        assert F_direct == {}, f"Expected F_[4m]=0 for d={d}, M={M_thresh}"
        return

    # Helper for M_w^{(e_vec)}
    cache_M = {}
    def eval_M_seq(w_seq, e_seq):
        key = (w_seq, e_seq)
        if key in cache_M:
            return cache_M[key]
        if len(w_seq) == 0:
            res = mat_id(q, p)
        else:
            res = M_parts[(w_seq[0], e_seq[0])]
            for b, e in zip(w_seq[1:], e_seq[1:]):
                res = mat_mul(res, M_parts[(b, e)], p)
        cache_M[key] = res
        return res

    # Verify exact bijection of E_r and compute decomposed sum
    F_decomp = {}
    H_sum = [[f_zero(p)] * (2 ** (2 * m)) for _ in range(2 ** (2 * m))]
    R_pos = [i for i in range(N) if chi[i] == 1]
    C_pos = [i for i in range(N) if chi[i] == -1]
    row_map = {w: idx for idx, w in enumerate(product((0, 1), repeat=2 * m))}
    col_map = {w: idx for idx, w in enumerate(product((0, 1), repeat=2 * m))}

    theta_count = 0
    rank_sum_bound = 0

    for r in range(N + 1):
        # Verify exact bijection for small cases where d <= 4, Delta == 1
        if d <= 4 and Delta == 1:
            e_all = [ev for ev in product(range(Delta + 1), repeat=d) if sum(ev) == r]
            f_all = [fv for fv in product(range(Delta + 1), repeat=d) if sum(fv) == N - r]
            direct_E_r = set(product(e_all, f_all))
            reconstructed_E_r = set()
        else:
            direct_E_r = None

        for t_star in range(1, d):
            P_groups = {}
            for e_pref in product(range(Delta + 1), repeat=t_star):
                a = sum(e_pref)
                if a > r:
                    continue
                for f_pref in product(range(Delta + 1), repeat=t_star):
                    c = sum(f_pref)
                    if c > N - r:
                        continue
                    if abs(S[a] + S[r + c] - S[r]) < M_thresh:
                        continue
                    ok = True
                    sa, sc = 0, 0
                    for t in range(t_star - 1):
                        sa += e_pref[t]
                        sc += f_pref[t]
                        if abs(S[sa] + S[r + sc] - S[r]) >= M_thresh:
                            ok = False
                            break
                    if ok:
                        P_groups.setdefault((a, c), []).append((e_pref, f_pref))
            if not P_groups:
                continue

            S_groups = {}
            for (a, c) in P_groups:
                e_sufs = [es for es in product(range(Delta + 1), repeat=d - t_star) if sum(es) == r - a]
                f_sufs = [fs for fs in product(range(Delta + 1), repeat=d - t_star) if sum(fs) == N - r - c]
                if e_sufs and f_sufs:
                    S_groups[(a, c)] = (e_sufs, f_sufs)
                    if direct_E_r is not None:
                        for ep, fp in P_groups[(a, c)]:
                            for es in e_sufs:
                                for fs in f_sufs:
                                    pair = (ep + es, fp + fs)
                                    assert pair not in reconstructed_E_r, "Duplicate in bijection!"
                                    reconstructed_E_r.add(pair)

            w_prefs = list(product((0, 1), repeat=t_star))
            w_sufs = list(product((0, 1), repeat=d - t_star))

            for (a, c), (e_sufs, f_sufs) in S_groups.items():
                A_pos = list(range(0, a)) + list(range(r, r + c))
                B_pos = list(range(a, r)) + list(range(r + c, N))
                delta_ac = abs(S[a] + S[r + c] - S[r])
                assert delta_ac >= M_thresh
                rA = sum(1 for idx in A_pos if chi[idx] == 1)
                cA = sum(1 for idx in A_pos if chi[idx] == -1)
                rB = sum(1 for idx in B_pos if chi[idx] == 1)
                cB = sum(1 for idx in B_pos if chi[idx] == -1)
                assert abs(rA - cA) == delta_ac
                assert rA + rB == 2 * m and cA + cB == 2 * m
                assert min(rA, cA) + min(rB, cB) == 2 * m - delta_ac

                U = {}
                for ep, fp in P_groups[(a, c)]:
                    for wp in w_prefs:
                        Me = eval_M_seq(wp, ep)
                        Mf = eval_M_seq(wp, fp)
                        for k in range(q):
                            for pp in range(q):
                                if not Me[i0][pp]:
                                    continue
                                for s in range(q):
                                    if not Mf[k][s]:
                                        continue
                                    d_kps = U.setdefault((k, pp, s), {})
                                    for z1, c1 in Me[i0][pp].items():
                                        for z2, c2 in Mf[k][s].items():
                                            key = z1 + z2
                                            nv = f_add(d_kps.get(key, f_zero(p)), f_mul(c1, c2, p), p)
                                            if nv == 0:
                                                d_kps.pop(key, None)
                                            else:
                                                d_kps[key] = nv

                W = {}
                for es in e_sufs:
                    for fs in f_sufs:
                        for ws in w_sufs:
                            Me = eval_M_seq(ws, es)
                            Mf = eval_M_seq(ws, fs)
                            for k in range(q):
                                for pp in range(q):
                                    if not Me[pp][k]:
                                        continue
                                    for s in range(q):
                                        if not Mf[s][j0]:
                                            continue
                                        d_kps = W.setdefault((k, pp, s), {})
                                        for z3, c3 in Me[pp][k].items():
                                            for z4, c4 in Mf[s][j0].items():
                                                key = z3 + z4
                                                nv = f_add(d_kps.get(key, f_zero(p)), f_mul(c3, c4, p), p)
                                                if nv == 0:
                                                    d_kps.pop(key, None)
                                                else:
                                                    d_kps[key] = nv

                for kps in set(U.keys()) & set(W.keys()):
                    theta_count += 1
                    u_dict = U[kps]
                    w_dict = W[kps]
                    # Build H_theta explicitly when checking exact theta ranks (m <= 2)
                    if check_exact_theta_ranks and m <= 2:
                        H_th = [[f_zero(p)] * (2 ** (2 * m)) for _ in range(2 ** (2 * m))]
                    else:
                        H_th = None

                    for zA, valA in u_dict.items():
                        z1, z2 = zA[:a], zA[a:]
                        for zB, valB in w_dict.items():
                            z3, z4 = zB[:r - a], zB[r - a:]
                            z = z1 + z3 + z2 + z4
                            prod_val = f_mul(valA, valB, p)
                            nv = f_add(F_decomp.get(z, f_zero(p)), prod_val, p)
                            if nv == 0:
                                F_decomp.pop(z, None)
                            else:
                                F_decomp[z] = nv
                            if H_th is not None:
                                zR = tuple(z[idx] for idx in R_pos)
                                zC = tuple(z[idx] for idx in C_pos)
                                ri = row_map[zR]
                                ci = col_map[zC]
                                H_th[ri][ci] = f_add(H_th[ri][ci], prod_val, p)
                                H_sum[ri][ci] = f_add(H_sum[ri][ci], prod_val, p)

                    if H_th is not None:
                        rk_th = exact_matrix_rank(H_th, p)
                        assert rk_th <= 2 ** (2 * m - delta_ac) <= 2 ** (2 * m - M_thresh)
                        rank_sum_bound += rk_th

        if direct_E_r is not None:
            assert reconstructed_E_r == direct_E_r, f"Bijection mismatch at r={r}"

    assert F_direct == F_decomp, f"Exact decomposition mismatch! p={p} m={m} d={d} q={q} Delta={Delta}"
    max_thetas = math.comb(4 * m + 3, 3) * (d - 1) * (q ** 3)
    assert theta_count <= max_thetas

    if check_exact_theta_ranks and m <= 2:
        H_direct = build_H_RC(F_direct, m, p)
        assert H_direct == H_sum
        rk_direct = exact_matrix_rank(H_direct, p)
        assert rk_direct <= rank_sum_bound
        assert rk_direct <= max_thetas * (2 ** (2 * m - M_thresh))


def suite_3_lemma2_decomposition():
    # Edge cases d=0, d=1 across fields
    for p in (0, 2, 3, 5):
        verify_decomp_case(m=1, d=0, q=2, Delta=1, i0=0, j0=1, p=p, seed=10 + p)
        verify_decomp_case(m=1, d=1, q=2, Delta=1, i0=0, j0=1, p=p, seed=20 + p)
        verify_decomp_case(m=3, d=1, q=2, Delta=2, i0=0, j0=1, p=p, seed=30 + p)

    # Full decomposition + exact bijection + exact per-theta rank over Q, F_2, F_3, F_5
    for p in (0, 2, 3, 5):
        # q = 1 case
        verify_decomp_case(m=1, d=4, q=1, Delta=1, i0=0, j0=0, p=p, seed=100 + p, check_exact_theta_ranks=True)
        # Standard (1, q) entry
        verify_decomp_case(m=1, d=4, q=3, Delta=1, i0=0, j0=2, p=p, seed=200 + p, check_exact_theta_ranks=True)
        # Interior entry (i0, j0) = (1, 1)
        verify_decomp_case(m=1, d=4, q=3, Delta=1, i0=1, j0=1, p=p, seed=250 + p, check_exact_theta_ranks=True)
        # Larger d
        verify_decomp_case(m=1, d=5, q=2, Delta=1, i0=0, j0=1, p=p, seed=300 + p, check_exact_theta_ranks=True)
        # m = 2, N = 8 (16x16 matrices, exact Gaussian elimination on every H_theta!)
        verify_decomp_case(m=2, d=5, q=2, Delta=1, i0=0, j0=1, p=p, seed=400 + p, check_exact_theta_ranks=True)

    # Higher degree Delta = 2 with m = 3 (M = ceil(3/2) - floor(2/2) = 2 - 1 = 1) over Q and F_2
    verify_decomp_case(m=3, d=4, q=2, Delta=2, i0=0, j0=1, p=0, seed=500, check_exact_theta_ranks=False)
    verify_decomp_case(m=3, d=4, q=2, Delta=2, i0=0, j0=1, p=2, seed=501, check_exact_theta_ranks=False)

    # Trace and arbitrary F-linear combination check (m=1, d=4, q=2, Delta=1)
    rng_lin = random.Random(612)
    for p in (0, 2, 3):
        q, d, m = 2, 4, 1
        N = 4 * m
        M_mats = []
        for b in (0, 1):
            mat = [[{} for _ in range(q)] for _ in range(q)]
            for i in range(q):
                for j in range(q):
                    poly = {}
                    for w in [(), (0,), (1,)]:
                        c = f_cast(rng_lin.randint(-2, 2), p)
                        if c != 0:
                            poly[w] = c
                    mat[i][j] = poly
            M_mats.append(mat)
        ID_mat = [[{} for _ in range(q)] for _ in range(q)]
        for w in product((0, 1), repeat=d):
            Mw = M_mats[w[0]]
            for b in w[1:]:
                Mw = mat_mul(Mw, M_mats[b], p)
            Mw2 = mat_mul(Mw, Mw, p)
            for i in range(q):
                for j in range(q):
                    ID_mat[i][j] = poly_add(ID_mat[i][j], Mw2[i][j], p)
        # Trace and general linear combination
        tr_poly = {}
        lin_poly = {}
        for i in range(q):
            tr_poly = poly_add(tr_poly, {z: c for z, c in ID_mat[i][i].items() if len(z) == N}, p)
            for j in range(q):
                lam = f_cast(rng_lin.randint(-2, 2), p)
                if lam != 0:
                    entry_N = {z: f_mul(lam, c, p) for z, c in ID_mat[i][j].items() if len(z) == N}
                    lin_poly = poly_add(lin_poly, entry_N, p)
        rk_tr = exact_matrix_rank(build_H_RC(tr_poly, m, p), p)
        rk_lin = exact_matrix_rank(build_H_RC(lin_poly, m, p), p)
        assert rk_tr <= math.comb(4 * m + 3, 3) * (d - 1) * (q ** 4) * (2 ** (2 * m - 1))
        assert rk_lin <= math.comb(4 * m + 3, 3) * (d - 1) * (q ** 5) * (2 ** (2 * m - 1))

    print("Suite 3 PASS: Lemma 2 exact bijection, polynomial equality, and per-theta/trace/linear-comb rank bounds over Q, F_2, F_3, F_5.")


# ---------------------------------------------------------------------------
# Suite 4: Exact Full Rank of H_{R, C}(PAL_m^2) and H_{R, C}(ID_m^2)
# ---------------------------------------------------------------------------

def build_PAL_m(m, p=0):
    one = f_one(p)
    return {w + w[::-1]: one for w in product((0, 1), repeat=m)}


def build_ID_m(m, p=0):
    one = f_one(p)
    return {w + w: one for w in product((0, 1), repeat=m)}


def suite_4_full_rank():
    for m in (1, 2, 3):
        dim = 2 ** (2 * m)
        for p in (0, 2, 3, 5):
            pal_m = build_PAL_m(m, p)
            pal_m_sq = poly_mul(pal_m, pal_m, p)
            H_pal = build_H_RC(pal_m_sq, m, p)
            # Check it is a permutation matrix and has full rank dim
            for row in H_pal:
                assert sum(1 for x in row if x != 0) == 1
                assert sum(1 for x in row if x == f_one(p)) == 1
            for c in range(dim):
                assert sum(1 for r in range(dim) if H_pal[r][c] != 0) == 1
            assert exact_matrix_rank(H_pal, p) == dim

            id_m = build_ID_m(m, p)
            id_m_sq = poly_mul(id_m, id_m, p)
            H_id = build_H_RC(id_m_sq, m, p)
            for r in range(dim):
                for c in range(dim):
                    assert H_id[r][c] == (f_one(p) if r == c else f_zero(p))
            assert exact_matrix_rank(H_id, p) == dim
    print("Suite 4 PASS: H_{R,C}(PAL_m^2) (permutation) and H_{R,C}(ID_m^2) (identity) have exact rank 2^(2m) over Q, F_2, F_3, F_5 (m=1,2,3).")


# ---------------------------------------------------------------------------
# Suite 5: Corollaries 2 & 3 (VP_nc/VNP_nc, PAL^2 <=_abp D_2, PAL^2 <=_proj PER, Transitivity)
# ---------------------------------------------------------------------------

def gen_dyck_2(half_len):
    """Generate all well-balanced strings of length 2*half_len over 2 bracket types:
    0='(', 1=')', 2='[', 3=']'.
    """
    res = []
    n_total = 2 * half_len
    def backtrack(prefix, stack):
        rem = n_total - len(prefix)
        if rem == 0:
            if not stack:
                res.append(tuple(prefix))
            return
        if len(stack) > rem:
            return
        # Open '(' or '['
        if len(stack) + 1 <= rem - 1:
            prefix.append(0)
            stack.append(1)
            backtrack(prefix, stack)
            stack.pop()
            prefix.pop()

            prefix.append(2)
            stack.append(3)
            backtrack(prefix, stack)
            stack.pop()
            prefix.pop()
        # Close top of stack
        if stack:
            expected = stack.pop()
            prefix.append(expected)
            backtrack(prefix, stack)
            prefix.pop()
            stack.append(expected)
    backtrack([], [])
    return res


def suite_5_corollaries():
    # 5a. Skew circuit recurrence for PAL_m and VNP_nc representation for PAL_m^2
    for p in (0, 2, 3, 5):
        one = f_one(p)
        x0 = {(0,): one}
        x1 = {(1,): one}
        cur = {(): one}
        for m in range(1, 5):
            cur = poly_add(
                poly_mul(poly_mul(x0, cur, p), x0, p),
                poly_mul(poly_mul(x1, cur, p), x1, p),
                p,
            )
            assert cur == build_PAL_m(m, p)
            # Check sum_{y in {0,1}} y * PAL_m^2 == PAL_m^2
            pal_sq = poly_mul(cur, cur, p)
            vnp_sum = poly_add(
                poly_mul({(): f_zero(p)}, pal_sq, p),
                poly_mul({(): one}, pal_sq, p),
                p,
            )
            assert vnp_sum == pal_sq

    # 5b. Explicit (4m+1)x(4m+1) reduction PAL_m^2 <=_abp D_{2, 2m} for m = 1, 2
    for m in (1, 2):
        q = 4 * m + 1
        dyck_words = gen_dyck_2(2 * m)
        # Check Catalan count * 2^(2m)
        cat = math.comb(4 * m, 2 * m) // (2 * m + 1)
        assert len(dyck_words) == cat * (2 ** (2 * m))
        for p in (0, 2, 3):
            one = f_one(p)
            # Matrices for 0='(', 1=')', 2='[', 3=']'
            mats = [[[{} for _ in range(q)] for _ in range(q)] for _ in range(4)]
            for idx in list(range(0, m)) + list(range(2 * m, 3 * m)):
                mats[0][idx][idx + 1] = {(0,): one}
                mats[2][idx][idx + 1] = {(1,): one}
            for idx in list(range(m, 2 * m)) + list(range(3 * m, 4 * m)):
                mats[1][idx][idx + 1] = {(0,): one}
                mats[3][idx][idx + 1] = {(1,): one}
            # Evaluate (D_{2,2m}(mats))_{0, q-1} using sparse path multiplication
            total = {}
            for w in dyck_words:
                # Since each matrix is strictly superdiagonal i -> i+1, path product is a single chain!
                term = {(): one}
                for step, sym in enumerate(w):
                    entry = mats[sym][step][step + 1]
                    if not entry:
                        term = {}
                        break
                    term = poly_mul(term, entry, p)
                if term:
                    total = poly_add(total, term, p)
            pal_m = build_PAL_m(m, p)
            assert total == poly_mul(pal_m, pal_m, p)

    # 5c. Explicit 4m x 4m projection PAL_m^2 = PER_{4m}(diag(A, A)) over all permutations!
    def build_A_matrix(m, p):
        dim = 2 * m
        one = f_one(p)
        A = [[{} for _ in range(dim)] for _ in range(dim)]
        for i in range(m):
            # 0-indexed rows i and 2m-1-i, cols 2i and 2i+1
            A[i][2 * i] = {(0,): one}
            A[i][2 * i + 1] = {(1,): one}
            A[dim - 1 - i][2 * i] = {(1,): one}
            A[dim - 1 - i][2 * i + 1] = {(0,): one}
        return A

    def eval_nc_perm(M, p):
        n = len(M)
        total = {}
        for sigma in permutations(range(n)):
            term = {(): f_one(p)}
            for i in range(n):
                entry = M[i][sigma[i]]
                if not entry:
                    term = {}
                    break
                term = poly_mul(term, entry, p)
            if term:
                total = poly_add(total, term, p)
        return total

    for p in (0, 2, 3):
        # Full 4m x 4m permanent over all (4m)! permutations for m = 1 (4!=24) and m = 2 (8!=40320)
        for m in (1, 2):
            A = build_A_matrix(m, p)
            dim2 = 2 * m
            dim4 = 4 * m
            B = [[{} for _ in range(dim4)] for _ in range(dim4)]
            for r in range(dim2):
                for c in range(dim2):
                    B[r][c] = A[r][c]
                    B[dim2 + r][dim2 + c] = A[r][c]
            per_val = eval_nc_perm(B, p)
            pal_m = build_PAL_m(m, p)
            assert per_val == poly_mul(pal_m, pal_m, p)
        # Also verify PER_{6}(A) == PAL_3 for m = 3 (6! = 720 permutations)
        A3 = build_A_matrix(3, p)
        assert eval_nc_perm(A3, p) == build_PAL_m(3, p)

    # 5d. Block-matrix transitivity of <=_abp
    rng = random.Random(777)
    for p in (0, 2, 3):
        q1, q2 = 2, 3
        # h(z0, z1) = z0*z1 + z1*z0 + z0*z0
        # phi2 maps z0, z1 -> q2 x q2 matrices with entries in {y0, y1} U F
        # phi1 maps y0, y1 -> q1 x q1 matrices with entries in {x0, x1} U F
        def rand_entry(var_syms):
            choice = rng.randint(0, 3)
            if choice == 0:
                return ("var", var_syms[0])
            if choice == 1:
                return ("var", var_syms[1])
            return ("const", f_cast(rng.randint(-1, 2), p))

        phi1_raw = {y: [[rand_entry((0, 1)) for _ in range(q1)] for _ in range(q1)] for y in (0, 1)}
        phi2_raw = {z: [[rand_entry((0, 1)) for _ in range(q2)] for _ in range(q2)] for z in (0, 1)}

        def to_poly_mat(raw_mat):
            q = len(raw_mat)
            out = [[{} for _ in range(q)] for _ in range(q)]
            for i in range(q):
                for j in range(q):
                    kind, val = raw_mat[i][j]
                    if kind == "var":
                        out[i][j] = {(val,): f_one(p)}
                    elif val != 0:
                        out[i][j] = {(): val}
            return out

        def eval_h(M0, M1):
            t1 = mat_mul(M0, M1, p)
            t2 = mat_mul(M1, M0, p)
            t3 = mat_mul(M0, M0, p)
            q = len(M0)
            res = [[{} for _ in range(q)] for _ in range(q)]
            for i in range(q):
                for j in range(q):
                    res[i][j] = poly_add(poly_add(t1[i][j], t2[i][j], p), t3[i][j], p)
            return res

        # Step 1: g(y0, y1) = (h(phi2(z0), phi2(z1)))_{0, q2-1}
        M_z0 = to_poly_mat(phi2_raw[0])
        M_z1 = to_poly_mat(phi2_raw[1])
        g_poly = eval_h(M_z0, M_z1)[0][q2 - 1]

        # Step 2: f(x0, x1) = (g(phi1(y0), phi1(y1)))_{0, q1-1}
        N_y = [to_poly_mat(phi1_raw[0]), to_poly_mat(phi1_raw[1])]
        g_eval = [[{} for _ in range(q1)] for _ in range(q1)]
        for w, coeff in g_poly.items():
            prod_m = mat_id(q1, p)
            for sym in w:
                prod_m = mat_mul(prod_m, N_y[sym], p)
            for i in range(q1):
                for j in range(q1):
                    if prod_m[i][j]:
                        scaled = poly_mul({(): coeff}, prod_m[i][j], p)
                        g_eval[i][j] = poly_add(g_eval[i][j], scaled, p)
        f_two_step = g_eval[0][q1 - 1]

        # Step 3: Direct block-matrix substitution psi(z) of size (q2*q1) x (q2*q1)
        def build_psi(z_raw):
            r_dim = q2 * q1
            out = [[{} for _ in range(r_dim)] for _ in range(r_dim)]
            for u in range(q2):
                for v in range(q2):
                    kind, val = z_raw[u][v]
                    if kind == "var":
                        blk = N_y[val]
                    else:
                        blk = [[{} for _ in range(q1)] for _ in range(q1)]
                        if val != 0:
                            for a in range(q1):
                                blk[a][a] = {(): val}
                    for a in range(q1):
                        for b in range(q1):
                            out[u * q1 + a][v * q1 + b] = blk[a][b]
            return out

        psi_z0 = build_psi(phi2_raw[0])
        psi_z1 = build_psi(phi2_raw[1])
        f_direct = eval_h(psi_z0, psi_z1)[0][q2 * q1 - 1]
        assert f_two_step == f_direct

    print("Suite 5 PASS: VP_nc/VNP_nc recurrence, PAL_m^2 <=_abp D_{2,2m}, PAL_m^2 <=_proj PER_{4m}, and <=_abp transitivity.")


# ---------------------------------------------------------------------------
# Suite 6: Self-AST Purity Audit
# ---------------------------------------------------------------------------

def suite_6_ast_purity():
    allowed_imports = {"ast", "fractions", "itertools", "math", "random", "sys"}
    forbidden_names = {"float", "complex", "eval", "exec", "compile", "__import__"}

    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"Forbidden constant: {node.value!r}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Forbidden ast.Div operator found"
            if isinstance(node.op, ast.Pow):
                # Reject literal negative exponents
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError("Forbidden negative ast.Pow exponent")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                    raise AssertionError("Forbidden negative ast.Pow exponent")
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, f"Forbidden identifier: {node.id}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "pow":
                if len(node.args) >= 2:
                    exp = node.args[1]
                    if isinstance(exp, ast.UnaryOp) and isinstance(exp.op, ast.USub):
                        raise AssertionError("Forbidden negative pow() exponent")
                    if isinstance(exp, ast.Constant) and isinstance(exp.value, int) and exp.value < 0:
                        raise AssertionError("Forbidden negative pow() exponent")
    print("Suite 6 PASS: Self-AST purity verified (0 float/complex/Div/neg-Pow/eval/exec; pure stdlib).")


def main():
    suite_1_frechet_lemma()
    suite_2_combinatorial_and_asymptotic()
    suite_3_lemma2_decomposition()
    suite_4_full_rank()
    suite_5_corollaries()
    suite_6_ast_purity()
    print("ALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
