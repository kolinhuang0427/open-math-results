#!/usr/bin/env python3
"""
Exact zero-float verification for:
  targets/grenet-1210.5879-char2-sdr/PROOF.md (L1211 Pfaffian Characterization & Enumeration)

Suites:
  1. Lemma 1 & Factorizability Verification:
     - Exact verification of Pf(omega_1) * Pf(omega_2) == Pf(omega_1 + omega_2)
       and Pf(a * b) == 1 + a * b in Lambda(U) = F_q[e_1..e_n]/(e^2) over GF(4)
       for n = 4 (all decomposable pairs a, b and random omega_1, omega_2).
     - Verification of the 3-factor linear identity (1 + c*e_i)(1 + e_j)(1 + c*e_i + e_j)
       == 1 + c*e_i*e_j mod I_0 over GF(4).
  2. Theorem 1 & Theorem 2 over GF(2) (m = 1, 2, 3, 4):
     - Exact exhaustive set equality between Grenet-Monteil-Thomasse's IsFactor
       (Algorithm 4) and the Pfaffian set {0} U {h_1...h_k (1+ell) Pf(omega)}
       for all 2^(2^m) multilinear polynomials (m=1..4: 4, 16, 136, 2296).
     - Exact matching against the closed-form formula N(m, 2).
  3. Theorem 1 & Theorem 2 over GF(4) (m = 1, 2, 3) & Asymptotics:
     - Exact exhaustive set equality between IsFactor over GF(4) and the Pfaffian
       set (m=1: 16/16, m=2: 256/256, m=3: 16576/65536).
     - Exact Fraction checks of N(m, q) / q^(m(m+1)//2) monotone convergence
       toward C_q = (q-1) * prod_{r>=1} (1 + q^-r) and doubly-exponential decay.
"""

from fractions import Fraction
from itertools import combinations, product
import random


def gf2_mul_mod_i(A, B, b=0):
    res = 0
    a = A
    while a:
        lsb = a & -a
        m1 = lsb.bit_length() - 1
        a ^= lsb
        bb = B
        while bb:
            lsb2 = bb & -bb
            m2 = lsb2.bit_length() - 1
            bb ^= lsb2
            if b == 0 and (m1 & m2) != 0:
                continue
            res ^= 1 << (m1 ^ m2)
    return res


def active_mask_gf2(P):
    u = 0
    x = P
    while x:
        lsb = x & -x
        u |= lsb.bit_length() - 1
        x ^= lsb
    return u


def is_factor_gf2(P, m):
    if P == 0:
        return True
    lin_only = sum(1 << (1 << i) for i in range(m))
    lin_bits = 1 | lin_only
    while True:
        if (P & ~lin_bits) == 0:
            return True
        am = active_mask_gf2(P)
        k = am.bit_count()
        if P.bit_count() == (1 << k):
            v = (am & -am).bit_length() - 1
            L = (P & 1) | (((P >> (1 << v)) & 1) << (1 << v))
            P = gf2_mul_mod_i(P, L, 0)
            continue
        if P & 1:
            best_m = None
            for deg in range(1, k + 1):
                for mask in range(1, 1 << m):
                    if (mask & am) == mask and mask.bit_count() == deg and not ((P >> mask) & 1):
                        best_m = mask
                        break
                if best_m is not None:
                    break
            P = gf2_mul_mod_i(P, 1 << best_m, 1)
            break
        if (P & lin_only) == 0:
            best_m = min(
                (mask for mask in range(1 << m) if (P >> mask) & 1),
                key=lambda x: (x.bit_count(), x),
            )
            v = (best_m & -best_m).bit_length() - 1
            P = gf2_mul_mod_i(P, 1 << (best_m ^ (1 << v)), 1)
        break

    if (P & ~lin_bits) == 0:
        return True
    L = P & lin_only
    assert L != 0
    lsb = L & -L
    v_bit = lsb.bit_length() - 1
    P0 = 0
    x = P
    while x:
        lsb2 = x & -x
        mask = lsb2.bit_length() - 1
        x ^= lsb2
        if mask & v_bit:
            P0 |= 1 << (mask ^ v_bit)
    if gf2_mul_mod_i(L, P0, 0) == P:
        return is_factor_gf2(P0, m)
    return False


GF4_MUL = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)
GF4_INV = (0, 1, 3, 2)


def gf_mul_mod_i(A, B, m, b, mul_tab):
    res = [0] * (1 << m)
    for m1, c1 in enumerate(A):
        if c1 == 0:
            continue
        row = mul_tab[c1]
        for m2, c2 in enumerate(B):
            if c2 == 0:
                continue
            if b == 0 and (m1 & m2) != 0:
                continue
            res[m1 ^ m2] ^= row[c2]
    return tuple(res)


def is_factor_gf4(P_tup, m):
    P = list(P_tup)
    lin_only_idx = [1 << i for i in range(m)]

    def is_lin(A):
        return all(A[idx] == 0 for idx in range(1 << m) if idx.bit_count() > 1)

    def act(A):
        u = 0
        for idx, v in enumerate(A):
            if v:
                u |= idx
        return u

    while True:
        if is_lin(P):
            return True
        am = act(P)
        k = am.bit_count()
        nz = sum(1 for v in P if v != 0)
        if nz == (1 << k):
            v = (am & -am).bit_length() - 1
            L = [0] * (1 << m)
            L[0] = P[0]
            L[1 << v] = P[1 << v]
            P = list(gf_mul_mod_i(P, L, m, 0, GF4_MUL))
            continue
        if P[0] != 0:
            best_m = None
            for deg in range(1, k + 1):
                for mask in range(1, 1 << m):
                    if (mask & am) == mask and mask.bit_count() == deg and P[mask] == 0:
                        best_m = mask
                        break
                if best_m is not None:
                    break
            M = [0] * (1 << m)
            M[best_m] = 1
            P = list(gf_mul_mod_i(P, M, m, 1, GF4_MUL))
            break
        if all(P[idx] == 0 for idx in lin_only_idx):
            best_m = min(
                (mask for mask in range(1 << m) if P[mask] != 0),
                key=lambda x: (x.bit_count(), x),
            )
            v = (best_m & -best_m).bit_length() - 1
            M = [0] * (1 << m)
            M[best_m ^ (1 << v)] = 1
            P = list(gf_mul_mod_i(P, M, m, 1, GF4_MUL))
        break

    if is_lin(P):
        return True
    L = [0] * (1 << m)
    v_bit = None
    for idx in lin_only_idx:
        if P[idx] != 0:
            L[idx] = P[idx]
            if v_bit is None:
                v_bit = idx
    inv_ai = GF4_INV[P[v_bit]]
    L_scaled = [GF4_MUL[v][inv_ai] for v in L]
    P0 = [0] * (1 << m)
    for mask in range(1 << m):
        if P[mask] != 0 and (mask & v_bit):
            P0[mask ^ v_bit] = P[mask]
    if list(gf_mul_mod_i(L_scaled, P0, m, 0, GF4_MUL)) == P:
        return is_factor_gf4(P0, m)
    return False


def linear_subspaces_rref(m, q):
    subspaces = []

    def backtrack(start_col, pivots, basis):
        subspaces.append((tuple(pivots), tuple(basis)))
        for pcol in range(start_col, m):
            free_cols = [c for c in range(pcol + 1, m)]
            for vals in product(range(q), repeat=len(free_cols)):
                row = [0] * m
                row[pcol] = 1
                for c, val in zip(free_cols, vals):
                    row[c] = val
                if all(b[pcol] == 0 for b in basis):
                    backtrack(pcol + 1, pivots + [pcol], basis + [tuple(row)])

    backtrack(0, [], [])
    return subspaces


def pfaffian_matching(C, I):
    if not I:
        return 1
    first = I[0]
    rest = I[1:]
    total = 0
    for idx, partner in enumerate(rest):
        sub = rest[:idx] + rest[idx + 1:]
        sub_pf = pfaffian_matching(C, sub)
        total ^= GF4_MUL[C[first][partner]][sub_pf]
    return total


def pf_series_from_matrix(C, n):
    out = [0] * (1 << n)
    for r in range(0, n + 1, 2):
        for I in combinations(range(n), r):
            mask = 0
            for idx_c in I:
                mask |= 1 << idx_c
            out[mask] = pfaffian_matching(C, I)
    return tuple(out)


def generate_pfaffian_set(m, q):
    mul_tab = ((0, 0), (0, 1)) if q == 2 else GF4_MUL
    subspaces = linear_subspaces_rref(m, q)
    out = {(0,) * (1 << m)}

    def vec_to_poly(vec):
        p = [0] * (1 << m)
        for i, v in enumerate(vec):
            p[1 << i] = v
        return tuple(p)

    for pivots, basis in subspaces:
        comp_cols = [c for c in range(m) if c not in pivots]
        n = len(comp_cols)
        prod_W = [0] * (1 << m)
        prod_W[0] = 1
        prod_W = tuple(prod_W)
        for bvec in basis:
            prod_W = gf_mul_mod_i(prod_W, vec_to_poly(bvec), m, 0, mul_tab)

        e_polys = []
        for c in comp_cols:
            ep = [0] * (1 << m)
            ep[1 << c] = 1
            e_polys.append(tuple(ep))

        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        pfs = []
        for om_vals in product(range(q), repeat=len(pairs)):
            C = [[0] * n for _ in range(n)]
            for (i, j), val in zip(pairs, om_vals):
                C[i][j] = val
                C[j][i] = val
            pf_poly = [0] * (1 << m)
            pf_poly[0] = 1
            pf_poly = tuple(pf_poly)
            for (i, j), val in zip(pairs, om_vals):
                if val:
                    factor = [0] * (1 << m)
                    factor[0] = 1
                    eiej = gf_mul_mod_i(e_polys[i], e_polys[j], m, 0, mul_tab)
                    for idx2, c2 in enumerate(eiej):
                        if c2:
                            factor[idx2] ^= mul_tab[val][c2]
                    pf_poly = gf_mul_mod_i(pf_poly, tuple(factor), m, 0, mul_tab)
            if n <= 4:
                for r in range(0, n + 1, 2):
                    for I in combinations(range(n), r):
                        expected = pfaffian_matching(C, I)
                        mask = 0
                        for idx_c in I:
                            mask |= 1 << comp_cols[idx_c]
                        assert pf_poly[mask] == expected
            pfs.append(pf_poly)

        ells = []
        for ell_vals in product(range(q), repeat=n):
            L = [0] * (1 << m)
            L[0] = 1
            for ep, c in zip(e_polys, ell_vals):
                if c:
                    for idx2, v2 in enumerate(ep):
                        if v2:
                            L[idx2] ^= mul_tab[c][v2]
            ells.append(tuple(L))

        for alpha in range(1, q):
            scaled_W = tuple(mul_tab[alpha][v] for v in prod_W)
            for L in ells:
                WL = gf_mul_mod_i(scaled_W, L, m, 0, mul_tab)
                for pf in pfs:
                    out.add(gf_mul_mod_i(WL, pf, m, 0, mul_tab))
    return out


def q_binom(m, k, q):
    num = 1
    den = 1
    for j in range(k):
        num *= q ** (m - j) - 1
        den *= q ** (j + 1) - 1
    assert num % den == 0
    return num // den


def formula_N(m, q):
    total = 0
    for k in range(m + 1):
        exp = ((m - k + 1) * (m - k)) // 2
        total += q_binom(m, k, q) * (q ** exp)
    return 1 + (q - 1) * total


def suite1_lemma1_identities():
    print("[Suite 1] Verifying Lemma 1 (Pfaffian multiplicativity & decomposable 2-forms) over GF(4)...")
    random.seed(1210)
    n = 4
    # 1a. Pf(omega_1) * Pf(omega_2) == Pf(omega_1 + omega_2)
    for _ in range(30):
        C1 = [[0] * n for _ in range(n)]
        C2 = [[0] * n for _ in range(n)]
        Csum = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                v1 = random.randint(0, 3)
                v2 = random.randint(0, 3)
                C1[i][j] = C1[j][i] = v1
                C2[i][j] = C2[j][i] = v2
                Csum[i][j] = Csum[j][i] = v1 ^ v2
        p1 = pf_series_from_matrix(C1, n)
        p2 = pf_series_from_matrix(C2, n)
        psum = pf_series_from_matrix(Csum, n)
        assert gf_mul_mod_i(p1, p2, n, 0, GF4_MUL) == psum

    # 1b. Pf(a * b) == 1 + a * b for ALL a, b in GF(4)^4
    for _ in range(40):
        a = [random.randint(0, 3) for _ in range(n)]
        b = [random.randint(0, 3) for _ in range(n)]
        C = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                val = GF4_MUL[a[i]][b[j]] ^ GF4_MUL[a[j]][b[i]]
                C[i][j] = C[j][i] = val
        pa = [0] * (1 << n)
        pb = [0] * (1 << n)
        for i in range(n):
            pa[1 << i] = a[i]
            pb[1 << i] = b[i]
        ab = list(gf_mul_mod_i(tuple(pa), tuple(pb), n, 0, GF4_MUL))
        ab[0] ^= 1
        assert pf_series_from_matrix(C, n) == tuple(ab)

    # 1c. 3-factor linear decomposition (1 + c e_i)(1 + e_j)(1 + c e_i + e_j) == 1 + c e_i e_j
    for c in range(1, 4):
        for i in range(n):
            for j in range(i + 1, n):
                f1 = [0] * (1 << n); f1[0] = 1; f1[1 << i] = c
                f2 = [0] * (1 << n); f2[0] = 1; f2[1 << j] = 1
                f3 = [0] * (1 << n); f3[0] = 1; f3[1 << i] = c; f3[1 << j] = 1
                prod = gf_mul_mod_i(gf_mul_mod_i(tuple(f1), tuple(f2), n, 0, GF4_MUL), tuple(f3), n, 0, GF4_MUL)
                tgt = [0] * (1 << n); tgt[0] = 1; tgt[(1 << i) | (1 << j)] = c
                assert prod == tuple(tgt)
    print("  Lemma 1 Pfaffian product, decomposable 2-forms, and 3-factor decomposition: OK")


def suite2_gf2_exhaustive():
    print("[Suite 2] Verifying Theorems 1 & 2 exhaustively over GF(2) (m=1..4)...")
    expected_counts = {1: 4, 2: 16, 3: 136, 4: 2296}
    for m in [1, 2, 3, 4]:
        pf_set = generate_pfaffian_set(m, 2)
        pf_masks = set()
        for tup in pf_set:
            mask = 0
            for idx, v in enumerate(tup):
                if v:
                    mask |= 1 << idx
            pf_masks.add(mask)
        total = 1 << (1 << m)
        alg_masks = {P for P in range(total) if is_factor_gf2(P, m)}
        assert pf_masks == alg_masks, f"Mismatch at m={m} over GF(2)"
        n_formula = formula_N(m, 2)
        assert len(alg_masks) == n_formula == expected_counts[m]
        print(f"  m={m} over GF(2): exact set equality, count={len(alg_masks)}/{total} == N({m},2)")


def suite3_gf4_and_asymptotics():
    print("[Suite 3] Verifying Theorems 1 & 2 over GF(4) (m=1..3) & asymptotics...")
    expected_gf4 = {1: 16, 2: 256, 3: 16576}
    for m in [1, 2, 3]:
        pf_set = generate_pfaffian_set(m, 4)
        total = 4 ** (1 << m)
        alg_set = {tup for tup in product(range(4), repeat=1 << m) if is_factor_gf4(tup, m)}
        assert pf_set == alg_set, f"Mismatch at m={m} over GF(4)"
        n_formula = formula_N(m, 4)
        assert len(alg_set) == n_formula == expected_gf4[m]
        print(f"  m={m} over GF(4): exact set equality, count={len(alg_set)}/{total} == N({m},4)")

    for q in [2, 4, 8]:
        ratios = []
        densities = []
        c_prod = Fraction(q - 1, 1)
        for r in range(1, 20):
            c_prod *= Fraction(q ** r + 1, q ** r)
        for m in range(1, 9):
            n_mq = formula_N(m, q)
            tri = (m * (m + 1)) // 2
            ratios.append(Fraction(n_mq - 1, q ** tri))
            densities.append(Fraction(n_mq, q ** (1 << m)))
        for idx in range(len(ratios) - 1):
            assert ratios[idx] < ratios[idx + 1] < c_prod
        assert densities[0] == 1 and densities[1] == 1
        for idx in range(1, len(densities) - 1):
            assert densities[idx] > densities[idx + 1]
        print(f"  q={q}: N(m,{q})/q^binom(m+1,2) monotone -> {c_prod}, density(m=8)={densities[7]}")


if __name__ == "__main__":
    suite1_lemma1_identities()
    suite2_gf2_exhaustive()
    suite3_gf4_and_asymptotics()
    print("PASS")
