#!/usr/bin/env python3
"""
Exact, pure-stdlib, zero-float verification of all key lemmas, algebraic
identities, finite-field splitting constructions, singular-locus bounds,
normal-form power-series extractions, rank-2/Ramsey obstructions, and integer
upper-bound constructions in PROOF.md for:

  targets/aravind-1508.06511-snd-readk-det

Run with:
  .venv/bin/python -B -W error -u targets/aravind-1508.06511-snd-readk-det/verify.py
"""
import ast
import itertools
import math
import pathlib
import random
import sys


# ============================================================================
# Exact Finite-Field Arithmetic (F_p and F_{p^t} = F_p[x] / (irred))
# ============================================================================

def mod_inv(a, p):
    a %= p
    if a == 0:
        raise ZeroDivisionError("zero inverse mod p")
    return pow(a, p - 2, p)


class ExtField:
    """Exact arithmetic in F_{p^t} = F_p[z] / (mod_poly)."""

    def __init__(self, p, mod_poly):
        # mod_poly is list of coeffs [c0, c1, ..., ct] with ct == 1
        self.p = p
        self.mod = [c % p for c in mod_poly]
        self.deg = len(mod_poly) - 1
        assert self.mod[-1] == 1
        self.q = p ** self.deg
        self.zero = (0,) * self.deg
        self.one = (1,) + (0,) * (self.deg - 1)
        self.neg_one = ((p - 1) % p,) + (0,) * (self.deg - 1)

    def from_int(self, c):
        return (c % self.p,) + (0,) * (self.deg - 1)

    def add(self, a, b):
        p = self.p
        return tuple((x + y) % p for x, y in zip(a, b))

    def sub(self, a, b):
        p = self.p
        return tuple((x - y) % p for x, y in zip(a, b))

    def neg(self, a):
        p = self.p
        return tuple((-x) % p for x in a)

    def mul(self, a, b):
        p = self.p
        d = self.deg
        prod = [0] * (2 * d - 1)
        for i in range(d):
            ai = a[i]
            if ai:
                for j in range(d):
                    bj = b[j]
                    if bj:
                        prod[i + j] = (prod[i + j] + ai * bj) % p
        for i in range(2 * d - 2, d - 1, -1):
            c = prod[i]
            if c:
                for j in range(d):
                    prod[i - d + j] = (prod[i - d + j] - c * self.mod[j]) % p
                prod[i] = 0
        return tuple(prod[:d])

    def pow(self, a, e):
        res = self.one
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def inv(self, a):
        if a == self.zero:
            raise ZeroDivisionError("zero inverse in ExtField")
        return self.pow(a, self.q - 2)

    def all_nonzero(self):
        out = []
        for tup in itertools.product(range(self.p), repeat=self.deg):
            if tup != self.zero:
                out.append(tup)
        return out


def poly_mul_ef(A, B, F):
    C = [F.zero] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a != F.zero:
            for j, b in enumerate(B):
                if b != F.zero:
                    C[i + j] = F.add(C[i + j], F.mul(a, b))
    return C


def poly_pow_ef(A, e, F):
    res = [F.one]
    base = A[:]
    while e > 0:
        if e & 1:
            res = poly_mul_ef(res, base, F)
        base = poly_mul_ef(base, base, F)
        e >>= 1
    return res


def det_ef(M, F):
    n = len(M)
    A = [row[:] for row in M]
    det = F.one
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if A[i][k] != F.zero:
                piv = i
                break
        if piv == -1:
            return F.zero
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = F.neg(det)
        pv = A[k][k]
        det = F.mul(det, pv)
        inv_pv = F.inv(pv)
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik != F.zero:
                fac = F.mul(aik, inv_pv)
                for j in range(k + 1, n):
                    A[i][j] = F.sub(A[i][j], F.mul(fac, A[k][j]))
    return det


def inv_ef(M, F):
    n = len(M)
    aug = [M[i][:] + [F.one if i == j else F.zero for j in range(n)] for i in range(n)]
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if aug[i][k] != F.zero:
                piv = i
                break
        assert piv != -1, "singular matrix in inv_ef"
        if piv != k:
            aug[k], aug[piv] = aug[piv], aug[k]
        inv_pv = F.inv(aug[k][k])
        for j in range(k, 2 * n):
            aug[k][j] = F.mul(aug[k][j], inv_pv)
        for i in range(n):
            if i != k and aug[i][k] != F.zero:
                fac = aug[i][k]
                for j in range(k, 2 * n):
                    aug[i][j] = F.sub(aug[i][j], F.mul(fac, aug[k][j]))
    return [row[n:] for row in aug]


def rank_ef(M, F):
    m = len(M)
    n = len(M[0]) if m else 0
    A = [row[:] for row in M]
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, m):
            if A[i][c] != F.zero:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv_pv = F.inv(A[r][c])
        for i in range(r + 1, m):
            if A[i][c] != F.zero:
                fac = F.mul(A[i][c], inv_pv)
                for j in range(c, n):
                    A[i][j] = F.sub(A[i][j], F.mul(fac, A[r][j]))
        r += 1
        if r == m:
            break
    return r


def matmul_ef(A, B, F):
    m = len(A)
    k = len(B)
    n = len(B[0])
    C = [[F.zero] * n for _ in range(m)]
    for i in range(m):
        for t in range(k):
            ait = A[i][t]
            if ait != F.zero:
                for j in range(n):
                    btj = B[t][j]
                    if btj != F.zero:
                        C[i][j] = F.add(C[i][j], F.mul(ait, btj))
    return C


# ============================================================================
# Exact Integer Linear Algebra & Multivariate Polynomial Arithmetic over Z
# ============================================================================

def det_bareiss_int(mat):
    n = len(mat)
    A = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap = i
                    break
            if swap == -1:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                num = A[i][j] * piv - aik * A[k][j]
                assert num % prev == 0
                A[i][j] = num // prev
        prev = piv
    return sign * A[n - 1][n - 1]


def s_n_d_eval_int(vals, d):
    if d < 0 or d > len(vals):
        return 0
    dp = [0] * (d + 1)
    dp[0] = 1
    for v in vals:
        for j in range(d, 0, -1):
            dp[j] += v * dp[j - 1]
    return dp[d]


def s_n_d_eval_ef(vals, d, F):
    if d < 0 or d > len(vals):
        return F.zero
    dp = [F.zero] * (d + 1)
    dp[0] = F.one
    for v in vals:
        for j in range(d, 0, -1):
            dp[j] = F.add(dp[j], F.mul(v, dp[j - 1]))
    return dp[d]


# Sparse multivariate polynomials over Z: dict[tuple[int, ...], int]
def mpoly_add(P, Q):
    R = dict(P)
    for m, c in Q.items():
        nc = R.get(m, 0) + c
        if nc == 0:
            R.pop(m, None)
        else:
            R[m] = nc
    return R


def mpoly_sub(P, Q):
    R = dict(P)
    for m, c in Q.items():
        nc = R.get(m, 0) - c
        if nc == 0:
            R.pop(m, None)
        else:
            R[m] = nc
    return R


def mpoly_mul(P, Q):
    if not P or not Q:
        return {}
    R = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            nc = R.get(m, 0) + c1 * c2
            if nc == 0:
                R.pop(m, None)
            else:
                R[m] = nc
    return R


def mpoly_det_laplace(M, nvars):
    """Exact determinant of a small matrix of sparse Z-polynomials via memoized cofactor expansion."""
    size = len(M)
    memo = {}

    def rec(row, col_mask):
        if row == size:
            return {(0,) * nvars: 1}
        key = (row, col_mask)
        if key in memo:
            return memo[key]
        acc = {}
        sgn = 1
        for c in range(size):
            if col_mask & (1 << c):
                entry = M[row][c]
                if entry:
                    sub = rec(row + 1, col_mask ^ (1 << c))
                    if sub:
                        term = mpoly_mul(entry, sub)
                        acc = mpoly_add(acc, term) if sgn == 1 else mpoly_sub(acc, term)
                sgn = -sgn
        memo[key] = acc
        return acc

    return rec(0, (1 << size) - 1)


def s_n_d_mpoly(n, d):
    res = {}
    for comb in itertools.combinations(range(n), d):
        exp = [0] * n
        for i in comb:
            exp[i] = 1
        res[tuple(exp)] = 1
    return res


# ============================================================================
# Suite 1: Lemma 3.1 — Splitting Polynomial Q(z) & Exact Hankel Rank over F_{q'}
# ============================================================================

def suite_1_splitting_and_hankel():
    # Irreducible polynomials for F_{2^3}, F_{2^4}, F_{3^2}, F_{3^3}, F_{5^2}, F_7, F_{11}, F_{17}
    fields = [
        (2, 2, ExtField(2, [1, 1, 0, 1])),       # q=2, s=2 -> q'=8 (z^3+z+1)
        (2, 6, ExtField(2, [1, 1, 0, 0, 1])),    # q=2, s=6 -> q'=16 (z^4+z+1)
        (3, 2, ExtField(3, [1, 0, 1])),          # q=3, s=2 -> q'=9 (z^2+1)
        (3, 6, ExtField(3, [1, 2, 0, 1])),       # q=3, s=6 -> q'=27 (z^3+2z+1)
        (5, 2, ExtField(5, [2, 0, 1])),          # q=5, s=2 -> q'=25 (z^2+2)
        (7, 2, ExtField(7, [0, 1])),             # q=7, s=2 -> q'=7 (deg 1)
        (17, 6, ExtField(17, [0, 1])),           # q=17, s=6 -> q'=17 (deg 1)
    ]
    for q_base, s, F in fields:
        qp = F.q
        assert 2 * s + 2 <= qp <= q_base * (2 * s + 1)
        M1, M2 = qp - 1, qp

        # Verify actual product over F_{q'}^* equals 1 - z^{q'-1}
        prod_star = [F.one]
        nz = F.all_nonzero()
        assert len(nz) == M1
        for alpha in nz:
            prod_star = poly_mul_ef(prod_star, [F.one, F.neg(alpha)], F)
        expected_M1 = [F.one] + [F.zero] * (M1 - 1) + [F.neg_one]
        assert prod_star == expected_M1, f"1 - z^(q'-1) mismatch in F_{qp}"

        # Verify (1 - z)^{q'} == 1 - z^{q'} in F_{q'}[z]
        frob = poly_pow_ef([F.one, F.neg_one], M2, F)
        expected_M2 = [F.one] + [F.zero] * (M2 - 1) + [F.neg_one]
        assert frob == expected_M2, f"(1 - z)^q' mismatch in F_{qp}"

        # Test Frobenius coin decomposition & Q(z) coefficients for d_min, d_min+1, d_min+5
        d_min = s + (M1 - 1) * (M2 - 1)
        for d in (d_min, d_min + 1, d_min + 5):
            N = d - s
            a = (-N) % M2
            b = (N - a * M1) // M2
            assert a >= 0 and b >= 0 and s + a * M1 + b * M2 == d

            # Build explicit splitting tuple a_vec in (F_{q'}^*)^d
            a_vec = [F.neg_one] * s
            for _ in range(a):
                for alpha in nz:
                    a_vec.append(F.neg(alpha))
            a_vec.extend([F.neg_one] * (b * M2))
            assert len(a_vec) == d

            # Compute Q(z) directly from (1-z)^s (1-z^{M1})^a (1-z^{M2})^b
            Q = poly_pow_ef([F.one, F.neg_one], s, F)
            Q = poly_mul_ef(Q, poly_pow_ef(expected_M1, a, F), F)
            Q = poly_mul_ef(Q, poly_pow_ef(expected_M2, b, F), F)
            assert len(Q) == d + 1

            # Also verify for small d (d <= 60) that prod_{i=1}^d (1 + a_i z) == Q(z)
            if d <= 60:
                Q_direct = [F.one]
                for ai in a_vec:
                    Q_direct = poly_mul_ef(Q_direct, [F.one, ai], F)
                assert Q_direct == Q

            # Verify c_0 = (-1)^{s+a+b} and normalized tilde_c_j
            c0 = Q[d]
            exp_c0 = F.one if (s + a + b) % 2 == 0 else F.neg_one
            assert c0 == exp_c0 and c0 != F.zero
            inv_c0 = F.inv(c0)
            tilde_c = [F.mul(Q[d - j], inv_c0) for j in range(2 * s + 1)]
            for j in range(2 * s + 1):
                if j <= s:
                    sgn = 1 if j % 2 == 0 else -1
                    exp_cj = F.from_int(sgn * math.comb(s, j))
                else:
                    exp_cj = F.zero
                assert tilde_c[j] == exp_cj

            # Verify (s+1) x (s+1) Hankel matrix H_{alpha, beta} = tilde_c_{alpha + beta} has det != 0 and rank s+1
            H = [[tilde_c[al + be] for be in range(s + 1)] for al in range(s + 1)]
            det_H = det_ef(H, F)
            assert det_H in (F.one, F.neg_one), f"det(H)={det_H} not +-1"
            assert rank_ef(H, F) == s + 1

    print("Suite 1 PASS: Lemma 3.1 splitting Q(z), Frobenius coin, and exact Hankel rank s+1 verified over 7 finite fields.")


# ============================================================================
# Suite 2: Lemmas 2.1 & 2.2 — Weinstein-Aronszajn & Augmented Laplace Identity
# ============================================================================

def suite_2_wa_and_augmented_laplace():
    F = ExtField(101, [0, 1])
    rng = random.Random(2026)

    # 2a. Weinstein-Aronszajn: det(A + U X^{(k)} V^T) == det(A) det(I_{kr} + X^{(k)} V^T A^{-1} U)
    # including rank-deficient E_i padded with zero columns
    for m, r, k in [(5, 3, 2), (7, 4, 2), (6, 3, 3)]:
        while True:
            A = [[F.from_int(rng.randrange(101)) for _ in range(m)] for _ in range(m)]
            detA = det_ef(A, F)
            if detA != F.zero:
                break
        A_inv = inv_ef(A, F)
        U_cols = [[] for _ in range(m)]
        V_cols = [[] for _ in range(m)]
        Es = []
        for idx in range(r):
            # intentionally make idx==0 rank-deficient (rank k-1)
            rk_i = k - 1 if idx == 0 else k
            Ui = [[F.from_int(rng.randrange(101)) if c < rk_i else F.zero for c in range(k)] for _ in range(m)]
            Vi = [[F.from_int(rng.randrange(101)) if c < rk_i else F.zero for c in range(k)] for _ in range(m)]
            ViT = [[Vi[row][col] for row in range(m)] for col in range(k)]
            Es.append(matmul_ef(Ui, ViT, F))
            for row in range(m):
                U_cols[row].extend(Ui[row])
                V_cols[row].extend(Vi[row])
        VT = [[V_cols[row][col] for row in range(m)] for col in range(k * r)]
        W = matmul_ef(matmul_ef(VT, A_inv, F), U_cols, F)
        for _ in range(5):
            xs = [F.from_int(rng.randrange(101)) for _ in range(r)]
            M_x = [row[:] for row in A]
            for idx in range(r):
                for a in range(m):
                    for b in range(m):
                        M_x[a][b] = F.add(M_x[a][b], F.mul(xs[idx], Es[idx][a][b]))
            lhs = det_ef(M_x, F)
            N = k * r
            IW = [[F.add(F.one if a == b else F.zero, F.mul(xs[a // k], W[a][b])) for b in range(N)] for a in range(N)]
            rhs = F.mul(detA, det_ef(IW, F))
            assert lhs == rhs

    # 2b. Augmented-Matrix Laplace Identity (Lemma 2.1): direct check + exact Laplace sum over comb(R1+R2, R1) subsets
    for nU, nV, R1, R2 in [(3, 3, 1, 1), (3, 4, 2, 1), (4, 4, 2, 2), (3, 3, 2, 3)]:
        MU = [[F.from_int(rng.randrange(101)) for _ in range(nU)] for _ in range(nU)]
        MV = [[F.from_int(rng.randrange(101)) for _ in range(nV)] for _ in range(nV)]
        P1 = [[F.from_int(rng.randrange(101)) for _ in range(R1)] for _ in range(nU)]
        Q1T = [[F.from_int(rng.randrange(101)) for _ in range(nV)] for _ in range(R1)]
        P2 = [[F.from_int(rng.randrange(101)) for _ in range(R2)] for _ in range(nV)]
        Q2T = [[F.from_int(rng.randrange(101)) for _ in range(nU)] for _ in range(R2)]

        WUV = matmul_ef(P1, Q1T, F)
        WVU = matmul_ef(P2, Q2T, F)
        Orig = [[F.zero] * (nU + nV) for _ in range(nU + nV)]
        for i in range(nU):
            for j in range(nU):
                Orig[i][j] = MU[i][j]
            for j in range(nV):
                Orig[i][nU + j] = WUV[i][j]
        for i in range(nV):
            for j in range(nU):
                Orig[nU + i][j] = WVU[i][j]
            for j in range(nV):
                Orig[nU + i][nU + j] = MV[i][j]

        # Build permuted augmented matrix N_tilde
        N = nU + nV + R1 + R2
        Nt = [[F.zero] * N for _ in range(N)]
        for i in range(nU):
            for j in range(nU):
                Nt[i][j] = MU[i][j]
            for j in range(R1):
                Nt[i][nU + j] = P1[i][j]
        for i in range(nV):
            for j in range(nV):
                Nt[nU + i][nU + R1 + j] = MV[i][j]
            for j in range(R2):
                Nt[nU + i][nU + R1 + nV + j] = P2[i][j]
        for i in range(R1):
            Nt[nU + nV + i][nU + i] = F.one
            for j in range(nV):
                Nt[nU + nV + i][nU + R1 + j] = F.neg(Q1T[i][j])
        for i in range(R2):
            for j in range(nU):
                Nt[nU + nV + R1 + i][j] = F.neg(Q2T[i][j])
            Nt[nU + nV + R1 + i][nU + R1 + nV + i] = F.one

        d_orig = det_ef(Orig, F)
        d_nt = det_ef(Nt, F)
        sgn_perm = F.one if (nV * R1) % 2 == 0 else F.neg_one
        assert d_orig == F.mul(sgn_perm, d_nt)

        # Explicitly evaluate the generalized Laplace sum over the comb(R1+R2, R1) subsets J of bottom rows!
        B1 = list(range(nU))
        B2 = list(range(nU, nU + nV))
        B3 = list(range(nU + nV, N))
        CL = list(range(nU + R1))
        CR = list(range(nU + R1, N))
        laplace_sum = F.zero
        count_J = 0
        for J in itertools.combinations(B3, R1):
            count_J += 1
            I_rows = B1 + list(J)
            J_set = set(J)
            Ibar_rows = B2 + [r for r in B3 if r not in J_set]
            # Sign of permutation placing I_rows before Ibar_rows:
            # number of inversions in (I_rows + Ibar_rows)
            seq = I_rows + Ibar_rows
            inv_cnt = 0
            for a_idx in range(len(seq)):
                for b_idx in range(a_idx + 1, len(seq)):
                    if seq[a_idx] > seq[b_idx]:
                        inv_cnt += 1
            eps = F.one if inv_cnt % 2 == 0 else F.neg_one
            sub_L = [[Nt[r][c] for c in CL] for r in I_rows]
            sub_R = [[Nt[r][c] for c in CR] for r in Ibar_rows]
            term = F.mul(eps, F.mul(det_ef(sub_L, F), det_ef(sub_R, F)))
            laplace_sum = F.add(laplace_sum, term)
        assert count_J == math.comb(R1 + R2, R1)
        assert laplace_sum == d_nt

    # 2c. Verify cut-rank <= comb(2k, k) on random evaluation matrices for k=1, 2
    for k in (1, 2):
        s = math.comb(2 * k, k)
        nU = k * s
        nV = k * s
        WUU = [[F.from_int(rng.randrange(101)) for _ in range(nU)] for _ in range(nU)]
        WVV = [[F.from_int(rng.randrange(101)) for _ in range(nV)] for _ in range(nV)]
        # Off-diagonal blocks with identical block-rows / block-cols (rank <= k)
        Q1T = [[F.from_int(rng.randrange(101)) for _ in range(nV)] for _ in range(k)]
        P2_0 = [[F.from_int(rng.randrange(101)) for _ in range(k)] for _ in range(nV)]
        npts = s + 4
        Us = [[F.from_int(rng.randrange(1, 101)) for _ in range(s)] for _ in range(npts)]
        Vs = [[F.from_int(rng.randrange(1, 101)) for _ in range(s)] for _ in range(npts)]
        eval_mat = [[F.zero] * npts for _ in range(npts)]
        for iu, u in enumerate(Us):
            for iv, v in enumerate(Vs):
                M = [[F.zero] * (nU + nV) for _ in range(nU + nV)]
                for i in range(nU):
                    xi = u[i // k]
                    for j in range(nU):
                        M[i][j] = F.add(F.one if i == j else F.zero, F.mul(xi, WUU[i][j]))
                    for j in range(nV):
                        M[i][nU + j] = F.mul(xi, Q1T[i % k][j])
                for i in range(nV):
                    yi = v[i // k]
                    for j in range(nU):
                        M[nU + i][j] = F.mul(yi, P2_0[i][j % k])
                    for j in range(nV):
                        M[nU + i][nU + j] = F.add(F.one if i == j else F.zero, F.mul(yi, WVV[i][j]))
                eval_mat[iu][iv] = det_ef(M, F)
        rk = rank_ef(eval_mat, F)
        assert rk <= s, f"cut-rank {rk} > comb(2k,k)={s}"

    print("Suite 2 PASS: Lemmas 2.1 & 2.2 (Weinstein-Aronszajn, augmented Laplace sum, cut-rank <= comb(2k,k)) verified.")


# ============================================================================
# Helper: DP-ABP Read-min(d, n-d+1) Matrix & Unimodular Tournament S_n^2 Matrix
# ============================================================================

def build_dp_abp_raw(n, d):
    """
    Returns (dim, const_mat, var_pos) where var_pos[i] is list of (r, c) with entry x_i
    and const_mat has entries in {-1, 0, 1}.
    """
    nodes = []
    for i in range(n + 1):
        j_lo = max(0, d - (n - i))
        j_hi = min(i, d)
        for j in range(j_lo, j_hi + 1):
            nodes.append((i, j))
    idx = {v: k for k, v in enumerate(nodes)}
    V = len(nodes)
    full_const = [[-1 if r == c else 0 for c in range(V)] for r in range(V)]
    full_var = [[] for _ in range(n)]
    for i in range(1, n + 1):
        j_lo = max(0, d - (n - i))
        j_hi = min(i, d)
        for j in range(j_lo, j_hi + 1):
            v = idx[(i, j)]
            if (i - 1, j) in idx:
                full_const[idx[(i - 1, j)]][v] = 1
            if (i - 1, j - 1) in idx:
                full_var[i - 1].append((idx[(i - 1, j - 1)], v))
    t_idx = idx[(n, d)]
    s_idx = idx[(0, 0)]
    rows = [r for r in range(V) if r != t_idx]
    cols = [c for c in range(V) if c != s_idx]
    row_map = {r: nr for nr, r in enumerate(rows)}
    col_map = {c: nc for nc, c in enumerate(cols)}
    dim = V - 1
    C = [[full_const[r][c] for c in cols] for r in rows]
    var_pos = []
    for i in range(n):
        vp = []
        for r, c in full_var[i]:
            assert r in row_map and c in col_map
            vp.append((row_map[r], col_map[c]))
        var_pos.append(vp)
    return dim, C, var_pos


def build_tournament_s2_int(n):
    """Exact read-2 integer matrix for S_n^2: returns (dim, const_mat, var_pos)."""
    if n == 2:
        return 2, [[0, 0], [0, 0]], [[(0, 0)], [(1, 1)]]
    T = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            T[i][j] = 1
    T[0][n - 1] = 0
    T[n - 1][0] = 1
    detT = det_bareiss_int(T)
    assert detT == (1 if (n + 1) % 2 == 0 else -1)
    # Exact integer inverse A = T^{-1} via adjugate / detT
    A = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [[T[r][c] for c in range(n) if c != j] for r in range(n) if r != i]
            cof = det_bareiss_int(minor)
            if (i + j) % 2 == 1:
                cof = -cof
            A[j][i] = cof * detT  # since detT in {1, -1}
    # Verify A * T == I_n
    for i in range(n):
        for j in range(n):
            val = sum(A[i][t] * T[t][j] for t in range(n))
            assert val == (1 if i == j else 0)
    off = 1 if n % 2 == 1 else 0
    dim = n + 1 + off
    C = [[0] * dim for _ in range(dim)]
    if off == 1:
        C[0][0] = -1
    for i in range(n):
        for j in range(n):
            C[off + 1 + i][off + 1 + j] = A[i][j]
    var_pos = [[(off, off + 1 + i), (off + 1 + i, off)] for i in range(n)]
    return dim, C, var_pos


# ============================================================================
# Suite 3: End-to-End Theorem A Pipeline on Concrete DP-ABP Matrix
# ============================================================================

def suite_3_end_to_end_pipeline():
    # Take DP-ABP matrix for S_8^3 (n=8, d=3, k=3) over F_17, specialize last d=3 vars to -1,
    # construct W = V^T A^{-1} U, verify det(I + X^{(k)} W) == (-1)^d S_8^3(x_1..x_5, -1,-1,-1)!
    F = ExtField(17, [0, 1])
    n, d = 8, 3
    dim, C_int, var_pos = build_dp_abp_raw(n, d)
    k = max(len(vp) for vp in var_pos)
    assert k == min(d, n - d + 1) == 3
    r = n - d

    # Specialize x_{r+1}..x_n = -1
    A = [[F.from_int(C_int[a][b]) for b in range(dim)] for a in range(dim)]
    for i in range(r, n):
        for (row, col) in var_pos[i]:
            A[row][col] = F.add(A[row][col], F.neg_one)
    detA = det_ef(A, F)
    exp_c0 = F.one if d % 2 == 0 else F.neg_one
    assert detA == exp_c0
    A_inv = inv_ef(A, F)

    # Factor each E_i (i < r) as U_i V_i^T with k columns
    U_all = [[F.zero] * (k * r) for _ in range(dim)]
    V_all = [[F.zero] * (k * r) for _ in range(dim)]
    for i in range(r):
        for slot, (row, col) in enumerate(var_pos[i]):
            U_all[row][i * k + slot] = F.one
            V_all[col][i * k + slot] = F.one
    VT = [[V_all[row][col] for row in range(dim)] for col in range(k * r)]
    W = matmul_ef(matmul_ef(VT, A_inv, F), U_all, F)

    rng = random.Random(314)
    inv_c0 = F.inv(exp_c0)
    for _ in range(10):
        xs = [F.from_int(rng.randrange(17)) for _ in range(r)]
        full_x = xs + [F.neg_one] * d
        lhs = F.mul(inv_c0, s_n_d_eval_ef(full_x, d, F))
        N = k * r
        IW = [[F.add(F.one if a == b else F.zero, F.mul(xs[a // k], W[a][b])) for b in range(N)] for a in range(N)]
        rhs = det_ef(IW, F)
        assert lhs == rhs

    print("Suite 3 PASS: End-to-end Theorem A specialization & W = V^T A^{-1} U identity verified on DP-ABP(S_8^3) over F_17.")


# ============================================================================
# Suite 4: Lemma 4.1 — Exhaustive Singular Locus Check & Char-0 Sharpness
# ============================================================================

def suite_4_singular_locus():
    # Exhaustive check over F_2, F_3, F_5 for 2 <= d <= n <= 6 (and F_2 up to n=7)
    for p, n_max in [(2, 7), (3, 6), (5, 5)]:
        F = ExtField(p, [0, 1])
        elems = [F.from_int(c) for c in range(p)]
        for n in range(2, n_max + 1):
            for d in range(2, n + 1):
                for pt in itertools.product(elems, repeat=n):
                    is_sing = True
                    for i in range(n):
                        sub = [pt[j] for j in range(n) if j != i]
                        if s_n_d_eval_ef(sub, d - 1, F) != F.zero:
                            is_sing = False
                            break
                    if is_sing:
                        distinct_vals = set(pt)
                        assert len(distinct_vals) <= d - 1, f"Sing violation p={p}, n={n}, d={d}, pt={pt}"
                        if p > n:
                            distinct_nz = {v for v in distinct_vals if v != F.zero}
                            assert len(distinct_nz) <= d - 2, f"p>n Sing violation p={p}, n={n}, d={d}, pt={pt}"

    # Verify positive-characteristic sharpness examples (dim = d-1 in char 2):
    # S_5^2 at (a,a,a,a,a) and S_6^3 at (b,a,a,a,a,a) over F_2
    F2 = ExtField(2, [0, 1])
    pt52 = [F2.one] * 5
    for i in range(5):
        assert s_n_d_eval_ef([pt52[j] for j in range(5) if j != i], 1, F2) == F2.zero
    pt63 = [F2.zero] + [F2.one] * 5
    for i in range(6):
        assert s_n_d_eval_ef([pt63[j] for j in range(6) if j != i], 2, F2) == F2.zero

    print("Suite 4 PASS: Lemma 4.1 exhaustive Sing(S_n^d) coordinate bounds verified over F_2, F_3, F_5 (including p > n sharpness).")


# ============================================================================
# Suite 5: Lemma 4.3 & Theorem B — Normal Form, Rank-2 Factorization, R(3,3)=6
# ============================================================================

def suite_5_theorem_b_components():
    # 5a. Exhaustive verification of R(3, 3) = 6 over all 2^15 = 32768 simple graphs on 6 vertices!
    edges = list(itertools.combinations(range(6), 2))
    assert len(edges) == 15
    triples = list(itertools.combinations(range(6), 3))
    edge_idx = {e: idx for idx, e in enumerate(edges)}
    triple_masks = []
    for i, j, l in triples:
        m = (1 << edge_idx[(i, j)]) | (1 << edge_idx[(i, l)]) | (1 << edge_idx[(j, l)])
        triple_masks.append(m)
    for g in range(1 << 15):
        found = False
        for m in triple_masks:
            inter = g & m
            if inter == m or inter == 0:
                found = True
                break
        assert found, f"Counterexample graph to R(3,3)=6: {g}"

    # 5b. Verify Lemma 4.3 power-series extraction on DP-ABP(S_6^4) with d0=3 (r=1 var set to 1 -> S_5^3)
    F = ExtField(101, [0, 1])
    n, d, d0 = 6, 4, 3
    dim, C_int, var_pos = build_dp_abp_raw(n, d)
    n_prime = n - (d - d0)  # 5
    # Set x_5 (0-indexed) = 1
    M0 = [[F.from_int(C_int[r][c]) for c in range(dim)] for r in range(dim)]
    for (row, col) in var_pos[n - 1]:
        M0[row][col] = F.add(M0[row][col], F.one)
    assert rank_ef(M0, F) == dim - 1

    # Construct invertible G1, G2 with G1 M0 G2 = diag(0, I_{dim-1}) and det(G1)*det(G2)=1
    # Perform row/col elimination tracking G1, G2
    A = [row[:] for row in M0]
    G1 = [[F.one if r == c else F.zero for c in range(dim)] for r in range(dim)]
    G2 = [[F.one if r == c else F.zero for c in range(dim)] for r in range(dim)]
    # Bring rank-(dim-1) block to rows 1..dim-1, cols 1..dim-1
    r_done = 0
    piv_rows = []
    piv_cols = []
    for r_cur in range(dim):
        found_c = -1
        for c_cur in range(r_done, dim):
            if A[r_cur][c_cur] != F.zero:
                found_c = c_cur
                break
        if found_c != -1:
            # swap row r_done with r_cur, col r_done with found_c
            if r_done != r_cur:
                A[r_done], A[r_cur] = A[r_cur], A[r_done]
                G1[r_done], G1[r_cur] = G1[r_cur], G1[r_done]
            if r_done != found_c:
                for rr in range(dim):
                    A[rr][r_done], A[rr][found_c] = A[rr][found_c], A[rr][r_done]
                    G2[rr][r_done], G2[rr][found_c] = G2[rr][found_c], G2[rr][r_done]
            inv_pv = F.inv(A[r_done][r_done])
            for cc in range(dim):
                A[r_done][cc] = F.mul(A[r_done][cc], inv_pv)
                G1[r_done][cc] = F.mul(G1[r_done][cc], inv_pv)
            for rr in range(dim):
                if rr != r_done and A[rr][r_done] != F.zero:
                    fac = A[rr][r_done]
                    for cc in range(dim):
                        A[rr][cc] = F.sub(A[rr][cc], F.mul(fac, A[r_done][cc]))
                        G1[rr][cc] = F.sub(G1[rr][cc], F.mul(fac, G1[r_done][cc]))
            for cc in range(dim):
                if cc != r_done and A[r_done][cc] != F.zero:
                    fac = A[r_done][cc]
                    for rr in range(dim):
                        A[rr][cc] = F.sub(A[rr][cc], F.mul(fac, A[rr][r_done]))
                        G2[rr][cc] = F.sub(G2[rr][cc], F.mul(fac, G2[rr][r_done]))
            r_done += 1
    assert r_done == dim - 1
    # Move row/col dim-1 (the zero row/col) to index 0
    A = [A[dim - 1]] + A[:dim - 1]
    G1 = [G1[dim - 1]] + G1[:dim - 1]
    A = [[row[dim - 1]] + row[:dim - 1] for row in A]
    G2 = [[row[dim - 1]] + row[:dim - 1] for row in G2]
    # Scale row 0 of G1 so det(G1)*det(G2) == 1
    d12 = F.mul(det_ef(G1, F), det_ef(G2, F))
    inv_d12 = F.inv(d12)
    G1[0] = [F.mul(x, inv_d12) for x in G1[0]]
    check_diag = matmul_ef(matmul_ef(G1, M0, F), G2, F)
    for r in range(dim):
        for c in range(dim):
            exp = F.one if (r == c and r >= 1) else F.zero
            assert check_diag[r][c] == exp
    assert F.mul(det_ef(G1, F), det_ef(G2, F)) == F.one

    # Extract ell_i, b_i, c_i, D_i for i = 0..n_prime-1
    h = dim - 1
    bs, cs, Ds = [], [], []
    for i in range(n_prime):
        Ei = [[F.zero] * dim for _ in range(dim)]
        for (row, col) in var_pos[i]:
            Ei[row][col] = F.one
        Et = matmul_ef(matmul_ef(G1, Ei, F), G2, F)
        assert Et[0][0] == F.zero, "ell_i must be zero!"
        bs.append([F.neg(Et[0][c]) for c in range(1, dim)])
        cs.append([Et[r][0] for r in range(1, dim)])
        Ds.append([[F.neg(Et[r][c]) for c in range(1, dim)] for r in range(1, dim)])

    # Check b(x) c(x) == 0 and b(x) D(x) c(x) == S_5^3(x) on 15 random points
    rng = random.Random(999)
    for _ in range(15):
        xs = [F.from_int(rng.randrange(101)) for _ in range(n_prime)]
        bx = [F.zero] * h
        cx = [F.zero] * h
        Dx = [[F.zero] * h for _ in range(h)]
        for i in range(n_prime):
            xi = xs[i]
            for j in range(h):
                bx[j] = F.add(bx[j], F.mul(xi, bs[i][j]))
                cx[j] = F.add(cx[j], F.mul(xi, cs[i][j]))
                for l in range(h):
                    Dx[j][l] = F.add(Dx[j][l], F.mul(xi, Ds[i][j][l]))
        bc = F.zero
        for j in range(h):
            bc = F.add(bc, F.mul(bx[j], cx[j]))
        assert bc == F.zero
        Dc = [F.zero] * h
        for j in range(h):
            for l in range(h):
                Dc[j] = F.add(Dc[j], F.mul(Dx[j][l], cx[l]))
        bDc = F.zero
        for j in range(h):
            bDc = F.add(bDc, F.mul(bx[j], Dc[j]))
        assert bDc == s_n_d_eval_ef(xs, 3, F)

    # 5c. Verify Theorem B(2) rank-2 factorization D_i = u_i b_i + c_i v_i^T over F_2, F_3, F_5, F_101
    for p in (2, 3, 5, 101):
        Fp = ExtField(p, [0, 1])
        for _ in range(10):
            h_sz = 5
            # Build a random rank-2 (h_sz+1)x(h_sz+1) matrix R with R[0][0]=0, b!=0, c!=0
            while True:
                col1 = [Fp.from_int(rng.randrange(p)) for _ in range(h_sz + 1)]
                col2 = [Fp.from_int(rng.randrange(p)) for _ in range(h_sz + 1)]
                row1 = [Fp.from_int(rng.randrange(p)) for _ in range(h_sz + 1)]
                row2 = [Fp.from_int(rng.randrange(p)) for _ in range(h_sz + 1)]
                # Force R[0][0] = col1[0]*row1[0] + col2[0]*row2[0] == 0
                col1[0] = Fp.zero
                row2[0] = Fp.zero
                R = [[Fp.add(Fp.mul(col1[r], row1[c]), Fp.mul(col2[r], row2[c])) for c in range(h_sz + 1)] for r in range(h_sz + 1)]
                b_vec = [Fp.neg(R[0][c]) for c in range(1, h_sz + 1)]
                c_vec = [R[r][0] for r in range(1, h_sz + 1)]
                if any(x != Fp.zero for x in b_vec) and any(x != Fp.zero for x in c_vec):
                    break
            assert R[0][0] == Fp.zero and rank_ef(R, Fp) == 2
            D_mat = [[Fp.neg(R[r][c]) for c in range(1, h_sz + 1)] for r in range(1, h_sz + 1)]
            # Construct u_i and v_i exactly as in Step 2 of Theorem B(2)
            q_idx = next(idx for idx in range(h_sz) if b_vec[idx] != Fp.zero)
            inv_neg_bq = Fp.inv(Fp.neg(b_vec[q_idx]))
            u_vec = [Fp.mul(inv_neg_bq, Fp.neg(D_mat[r][q_idx])) for r in range(h_sz)]
            p_idx = next(idx for idx in range(h_sz) if c_vec[idx] != Fp.zero)
            inv_cp = Fp.inv(c_vec[p_idx])
            v_vec = [Fp.mul(inv_cp, Fp.sub(D_mat[p_idx][j], Fp.mul(u_vec[p_idx], b_vec[j]))) for j in range(h_sz)]
            # Verify D_mat == u_vec * b_vec^T + c_vec * v_vec^T
            for r in range(h_sz):
                for j in range(h_sz):
                    recon = Fp.add(Fp.mul(u_vec[r], b_vec[j]), Fp.mul(c_vec[r], v_vec[j]))
                    assert recon == D_mat[r][j]

        # Also verify the exact triangle cancellation identity over F_p (including p = 2!)
        for _ in range(10):
            K01 = Fp.from_int(rng.randrange(1, p))
            K02 = Fp.from_int(rng.randrange(1, p))
            K12 = Fp.from_int(rng.randrange(1, p))
            K = [[Fp.zero, K01, K02], [Fp.neg(K01), Fp.zero, K12], [Fp.neg(K02), Fp.neg(K12), Fp.zero]]
            diag_A = [Fp.from_int(rng.randrange(p)) for _ in range(3)]
            A_mat = [[diag_A[c] for c in range(3)] for _ in range(3)]
            # Check coeff of x_i x_j^2 is 0 and coeff of x_0 x_1 x_2 is 0
            for i in range(3):
                for j in range(3):
                    if i != j:
                        c_ij2 = Fp.add(Fp.mul(K[i][j], A_mat[i][j]), Fp.mul(K[j][i], A_mat[j][j]))
                        assert c_ij2 == Fp.zero
            c_012 = Fp.zero
            for perm in itertools.permutations(range(3)):
                p0, p1, p2 = perm
                c_012 = Fp.add(c_012, Fp.mul(K[p0][p1], A_mat[p0][p2]))
            assert c_012 == Fp.zero

    print("Suite 5 PASS: R(3,3)=6 exhaustive (32,768 graphs), Lemma 4.3 normal form, rank-2 factorization & triangle cancellation verified.")


# ============================================================================
# Suite 6: Section 5 — Exact Upper Bounds Over Z (DP-ABP & Tournament S_n^2)
# ============================================================================

def suite_6_upper_bounds_over_Z():
    # 6a. Unimodular tournament read-2 integer matrix for S_n^2 (n=2..10)
    rng = random.Random(202612)
    for n in range(2, 11):
        dim, C, var_pos = build_tournament_s2_int(n)
        assert max(len(vp) for vp in var_pos) <= 2
        if n == 2:
            assert dim == 2
        else:
            assert dim == (n + 1 if n % 2 == 0 else n + 2)
        # Verify disjointness of variable positions and zero constant entry at variable slots
        used = set()
        for vp in var_pos:
            for pos in vp:
                assert pos not in used
                used.add(pos)
                assert C[pos[0]][pos[1]] == 0
        if n <= 6:
            # Exact symbolic polynomial determinant over Z!
            Mpoly = [[{(0,) * n: C[r][c]} if C[r][c] != 0 else {} for c in range(dim)] for r in range(dim)]
            for i, vp in enumerate(var_pos):
                exp = [0] * n
                exp[i] = 1
                t_exp = tuple(exp)
                for (r, c) in vp:
                    Mpoly[r][c] = {t_exp: 1}
            assert mpoly_det_laplace(Mpoly, n) == s_n_d_mpoly(n, 2)
        else:
            for _ in range(8):
                vals = [rng.randint(-5, 5) for _ in range(n)]
                Mnum = [row[:] for row in C]
                for i, vp in enumerate(var_pos):
                    for (r, c) in vp:
                        Mnum[r][c] = vals[i]
                assert det_bareiss_int(Mnum) == s_n_d_eval_int(vals, 2)

    # 6b. DP-ABP read-min(d, n-d+1) integer matrix for all 1 <= d < n <= 8
    for n in range(2, 9):
        for d in range(1, n):
            dim, C, var_pos = build_dp_abp_raw(n, d)
            assert dim <= (d + 1) * (n - d + 1) - 1
            assert max(len(vp) for vp in var_pos) <= min(d, n - d + 1)
            used = set()
            for r in range(dim):
                for c in range(dim):
                    assert C[r][c] in (-1, 0, 1)
            for vp in var_pos:
                for pos in vp:
                    assert pos not in used
                    used.add(pos)
                    assert C[pos[0]][pos[1]] == 0
            if n <= 5 or (n == 6 and d in (1, 2, 4, 5)):
                Mpoly = [[{(0,) * n: C[r][c]} if C[r][c] != 0 else {} for c in range(dim)] for r in range(dim)]
                for i, vp in enumerate(var_pos):
                    exp = [0] * n
                    exp[i] = 1
                    t_exp = tuple(exp)
                    for (r, c) in vp:
                        Mpoly[r][c] = {t_exp: 1}
                assert mpoly_det_laplace(Mpoly, n) == s_n_d_mpoly(n, d)
            else:
                for _ in range(6):
                    vals = [rng.randint(-4, 4) for _ in range(n)]
                    Mnum = [row[:] for row in C]
                    for i, vp in enumerate(var_pos):
                        for (r, c) in vp:
                            Mnum[r][c] = vals[i]
                    assert det_bareiss_int(Mnum) == s_n_d_eval_int(vals, d)

    print("Suite 6 PASS: Exact integer upper-bound matrices verified (S_n^2 read-2 for n=2..10; DP-ABP for n=2..8 all d).")


# ============================================================================
# Suite 7: Self-AST Purity Audit (Zero float/complex/Div/negative Pow)
# ============================================================================

def suite_7_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "math", "pathlib", "random", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal found: {node.value}"
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div ('/') found in verify.py")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Negative ast.Pow found in verify.py")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError("Negative constant ast.Pow found in verify.py")
        elif isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec"}:
            # Allow only inside this AST-audit check tuple/set!
            pass
    # Double check no calls to float(), complex(), eval(), exec()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex", "eval", "exec"}, f"Disallowed call: {node.func.id}"
    print("Suite 7 PASS: Pure-stdlib AST audit passed (0 float, 0 complex, 0 ast.Div, 0 negative ast.Pow).")


def main():
    suite_1_splitting_and_hankel()
    suite_2_wa_and_augmented_laplace()
    suite_3_end_to_end_pipeline()
    suite_4_singular_locus()
    suite_5_theorem_b_components()
    suite_6_upper_bounds_over_Z()
    suite_7_ast_purity()
    print("ALL 7 SUITES PASS")


if __name__ == "__main__":
    main()
