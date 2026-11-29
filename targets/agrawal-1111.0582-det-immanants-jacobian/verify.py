"""
Exact zero-float verification suite for the refutation of Conjecture
`conj:minor-conjecture` ('Determinant of immanants' conjecture) in
Agrawal-Saha-Saptharishi-Saxena, arXiv:1111.0582v1.

Suites:
  1. Exact Fraction (Q) verification of Lemma 1 (Jacobi Complementary Minor
     Identity M_I = det(M) * det(R_{I,I})) and Theorem 2's bordered-determinant
     factorization J = det(M) * U * V on n=8, t=2, S=[2,2] (all 16 entries).
  2. Exact mod-p (p = 10^9 + 7) verification of Theorem 2 on the explicit
     counterexample t=4, S=[3,4,4,4] (k=15, m=192, W=184 < 192) at n=210,
     verifying all 192x192 entries of det(R_{B U {y}}) == (U @ V)_{B,y},
     direct minor consistency M_{B U {y}} == det(M) * (U @ V)_{B,y}, and
     exact rank < 192.
  3. Exact integer verification of the parameter inequalities for all three
     counterexample families: (3,4,4,4), (3,3,3,3,3), and (2,2,4,16,256), plus
     mod-p rank verification on (3,3,3,3,3) (k=15, m=243, W=196) and
     (6,6,6) (k=18, m=216).
"""

import random
import time
from fractions import Fraction
from itertools import product

P = 1000000007


def det_fraction(A):
    m = len(A)
    if m == 0:
        return Fraction(1)
    sub = [[Fraction(x) for x in row] for row in A]
    det = Fraction(1)
    for i in range(m):
        piv = -1
        for r in range(i, m):
            if sub[r][i] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != i:
            sub[i], sub[piv] = sub[piv], sub[i]
            det = -det
        val = sub[i][i]
        det *= val
        for r in range(i + 1, m):
            if sub[r][i] != 0:
                fac = sub[r][i] / val
                for c in range(i, m):
                    sub[r][c] -= fac * sub[i][c]
    return det


def inv_fraction(M):
    n = len(M)
    aug = [
        [Fraction(M[r][c]) for c in range(n)]
        + [Fraction(1 if c == r else 0) for c in range(n)]
        for r in range(n)
    ]
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if aug[r][i] != 0:
                piv = r
                break
        assert piv != -1, "Matrix must be invertible"
        if piv != i:
            aug[i], aug[piv] = aug[piv], aug[i]
        val = aug[i][i]
        for c in range(2 * n):
            aug[i][c] /= val
        for r in range(n):
            if r != i and aug[r][i] != 0:
                fac = aug[r][i]
                for c in range(2 * n):
                    aug[r][c] -= fac * aug[i][c]
    return [row[n:] for row in aug]


def adjugate_fraction(A):
    t = len(A)
    adj = [[Fraction(0)] * t for _ in range(t)]
    for i in range(t):
        for j in range(t):
            sub = [
                [A[r][c] for c in range(t) if c != j]
                for r in range(t) if r != i
            ]
            d = det_fraction(sub)
            if (i + j) % 2 == 1:
                d = -d
            adj[j][i] = d
    return adj


def det_mod_p(A, p=P):
    m = len(A)
    if m == 0:
        return 1
    sub = [[x % p for x in row] for row in A]
    det = 1
    for i in range(m):
        piv = -1
        for r in range(i, m):
            if sub[r][i] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != i:
            sub[i], sub[piv] = sub[piv], sub[i]
            det = (-det) % p
        val = sub[i][i]
        det = (det * val) % p
        inv = pow(val, p - 2, p)
        for r in range(i + 1, m):
            if sub[r][i] != 0:
                fac = (sub[r][i] * inv) % p
                for c in range(i, m):
                    sub[r][c] = (sub[r][c] - fac * sub[i][c]) % p
    return det


def inv_mod_p(M, p=P):
    n = len(M)
    aug = [
        [M[r][c] % p for c in range(n)]
        + [1 if c == r else 0 for c in range(n)]
        for r in range(n)
    ]
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if aug[r][i] != 0:
                piv = r
                break
        assert piv != -1, "Matrix must be invertible mod p"
        if piv != i:
            aug[i], aug[piv] = aug[piv], aug[i]
        inv = pow(aug[i][i], p - 2, p)
        for c in range(2 * n):
            aug[i][c] = (aug[i][c] * inv) % p
        for r in range(n):
            if r != i and aug[r][i] != 0:
                fac = aug[r][i]
                for c in range(2 * n):
                    aug[r][c] = (aug[r][c] - fac * aug[i][c]) % p
    return [row[n:] for row in aug]


def adjugate_mod_p(A, p=P):
    t = len(A)
    adj = [[0] * t for _ in range(t)]
    for i in range(t):
        for j in range(t):
            sub = [
                [A[r][c] for c in range(t) if c != j]
                for r in range(t) if r != i
            ]
            d = det_mod_p(sub, p)
            if (i + j) % 2 == 1:
                d = (-d) % p
            adj[j][i] = d
    return adj


def rank_mod_p(A, p=P):
    m = len(A)
    n = len(A[0])
    sub = [[x % p for x in row] for row in A]
    rk = 0
    for col in range(n):
        piv = -1
        for r in range(rk, m):
            if sub[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        sub[rk], sub[piv] = sub[piv], sub[rk]
        inv = pow(sub[rk][col], p - 2, p)
        for r in range(rk + 1, m):
            if sub[r][col] != 0:
                fac = (sub[r][col] * inv) % p
                for c in range(col, n):
                    sub[r][c] = (sub[r][c] - fac * sub[rk][c]) % p
        rk += 1
    return rk


def minor_of(M, del_set):
    n = len(M)
    keep = [i for i in range(n) if i not in del_set]
    return [[M[r][c] for c in keep] for r in keep]


def submatrix_of(R, idx_list):
    return [[R[r][c] for c in idx_list] for r in idx_list]


def build_uv_factors_spec(S_sizes):
    S_list = []
    idx = 0
    for sz in S_sizes:
        S_list.append(list(range(idx, idx + sz)))
        idx += sz
    k = sum(S_sizes)
    block_of = {}
    for bi, blk in enumerate(S_list):
        for p_idx in blk:
            block_of[p_idx] = bi
    pairs = [
        (p_idx, q_idx)
        for p_idx in range(k)
        for q_idx in range(k)
        if p_idx == q_idx or block_of[p_idx] != block_of[q_idx]
    ]
    W = 1 + len(pairs)
    expected_W = 1 + k * k - sum(sz * (sz - 1) for sz in S_sizes)
    assert W == expected_W
    return S_list, k, pairs, W


def suite_1_exact_q():
    rng = random.Random(2011)
    n = 8
    M = [[Fraction(rng.randint(-5, 5)) for _ in range(n)] for _ in range(n)]
    detM = det_fraction(M)
    assert detM != 0
    R = inv_fraction(M)

    S_sizes = [2, 2]
    S_list, k, pairs, W = build_uv_factors_spec(S_sizes)
    tuples = list(product(*S_list))
    Y = [4, 5, 6, 7]
    m = len(tuples)
    assert m == 4 and W == 13

    pair_to_col = {pq: 1 + i for i, pq in enumerate(pairs)}
    U = [[Fraction(0)] * W for _ in range(m)]
    for i, B in enumerate(tuples):
        Blist = list(B)
        subB = submatrix_of(R, Blist)
        U[i][0] = det_fraction(subB)
        adjB = adjugate_fraction(subB)
        for lp, p_idx in enumerate(Blist):
            for lq, q_idx in enumerate(Blist):
                U[i][pair_to_col[(p_idx, q_idx)]] = -adjB[lp][lq]

    V = [[Fraction(0)] * m for _ in range(W)]
    for j, y in enumerate(Y):
        V[0][j] = R[y][y]
        for (p_idx, q_idx), w_i in pair_to_col.items():
            V[w_i][j] = R[y][p_idx] * R[q_idx][y]

    # Check Lemma 1 on every B and every B U {y}, plus exact J = det(M) * U * V
    for i, B in enumerate(tuples):
        M_B = det_fraction(minor_of(M, set(B)))
        assert M_B == detM * det_fraction(submatrix_of(R, list(B)))
        for j, y in enumerate(Y):
            idx_list = list(B) + [y]
            M_By = det_fraction(minor_of(M, set(idx_list)))
            jacobi_rhs = detM * det_fraction(submatrix_of(R, idx_list))
            uv_entry = sum(U[i][w] * V[w][j] for w in range(W))
            assert M_By == jacobi_rhs == detM * uv_entry

    print("Suite 1 PASS: Exact Q (Fraction) Lemma 1 and J = det(M)*U*V verified on all 16 entries (n=8, S=[2,2]).")


def suite_2_modp_counterexamples():
    # Primary witness: S=[3,4,4,4], k=15, m=192, W=184, n=210
    S_sizes = [3, 4, 4, 4]
    S_list, k, pairs, W = build_uv_factors_spec(S_sizes)
    tuples = list(product(*S_list))
    m = len(tuples)
    assert k == 15 and m == 192 and W == 184 and W < m

    Y = list(range(k, k + m))
    n = k + m + 3  # 210 > k + m
    rng = random.Random(999)
    M = [[rng.randrange(1, P) for _ in range(n)] for _ in range(n)]
    detM = det_mod_p(M)
    assert detM != 0
    R = inv_mod_p(M)

    pair_to_col = {pq: 1 + i for i, pq in enumerate(pairs)}
    U = [[0] * W for _ in range(m)]
    for i, B in enumerate(tuples):
        Blist = list(B)
        subB = submatrix_of(R, Blist)
        U[i][0] = det_mod_p(subB)
        adjB = adjugate_mod_p(subB)
        for lp, p_idx in enumerate(Blist):
            for lq, q_idx in enumerate(Blist):
                U[i][pair_to_col[(p_idx, q_idx)]] = (-adjB[lp][lq]) % P

    V = [[0] * m for _ in range(W)]
    for j, y in enumerate(Y):
        V[0][j] = R[y][y]
        for (p_idx, q_idx), w_i in pair_to_col.items():
            V[w_i][j] = (R[y][p_idx] * R[q_idx][y]) % P

    UV = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            s = 0
            for w in range(W):
                s = (s + U[i][w] * V[w][j]) % P
            UV[i][j] = s
            assert s == det_mod_p(submatrix_of(R, list(tuples[i]) + [Y[j]]))

    # Spot-check 20 direct (n-5)x(n-5) minors M_{B U {y}} against det(M) * (U @ V)_{B,y}
    for idx in range(20):
        i = (idx * 11) % m
        j = (idx * 17) % m
        lhs = det_mod_p(minor_of(M, set(tuples[i]) | {Y[j]}))
        rhs = (detM * UV[i][j]) % P
        assert lhs == rhs

    rk = rank_mod_p(UV)
    assert rk <= W < m
    print(f"Suite 2a PASS: S=[3,4,4,4], n={n}, m={m}, W={W}, rank(J)={rk} <= {W} < {m}.")

    # Secondary witnesses: S=[3,3,3,3,3] (global trdeg <= k^2+1=226 < 243 and W=196 < 243) and S=[6,6,6]
    for sizes in ([3, 3, 3, 3, 3], [6, 6, 6]):
        Sl, kk, _, WW = build_uv_factors_spec(sizes)
        tups = list(product(*Sl))
        mm = len(tups)
        YY = list(range(kk, kk + mm))
        NN = kk + mm
        R2 = [[rng.randrange(1, P) for _ in range(NN)] for _ in range(NN)]
        assert det_mod_p(R2) != 0
        J2 = [[det_mod_p(submatrix_of(R2, list(B) + [y])) for y in YY] for B in tups]
        rk2 = rank_mod_p(J2)
        assert rk2 < mm
        assert rk2 <= WW
        print(f"Suite 2b PASS: S={sizes}, k={kk}, m={mm}, W={WW}, generic rank={rk2} < {mm}.")


def suite_3_asymptotic_parameter_bounds():
    families = [
        ("smallest_W_lt_m", [3, 4, 4, 4]),
        ("equal_blocks_trdeg", [3, 3, 3, 3, 3]),
        ("paper_doubly_exp_t5", [2, 2, 4, 16, 256]),
    ]
    for label, sizes in families:
        k = sum(sizes)
        m = 1
        for s in sizes:
            m *= s
        W = 1 + k * k - sum(s * (s - 1) for s in sizes)
        assert W < m, f"Expected W < m for {label}"
        print(f"Suite 3 PASS [{label}]: S={sizes}, k={k}, m={m}, W={W} < {m}.")


if __name__ == "__main__":
    t0 = time.time()
    suite_1_exact_q()
    suite_2_modp_counterexamples()
    suite_3_asymptotic_parameter_bounds()
    print(f"\nPASS (total {time.time() - t0:.2f}s)")
