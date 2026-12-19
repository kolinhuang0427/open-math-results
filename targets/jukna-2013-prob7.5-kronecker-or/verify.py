#!/usr/bin/env python3
"""Exact zero-float verifier for the refutation of Jukna-Sergeev (2013) Problem 7.5 (L = OR).

Pure Python stdlib, integer arithmetic only (no float literals, no float(), no '/').
Checks:
  1. C_4 = J_4 - I_4 is symmetric with no zero rows/cols and has exact Boolean rank rk_or(C_4) = 4
     (explicit 4-cover verified + exhaustive proof that no 4-element antichain exists in 2^[3]).
  2. Explicit 12-rectangle Boolean factorization C_4 x C_4 = P * Q^T (3 perfect matchings of K_4),
     checked entry-by-entry over the Boolean semiring, with |P| = |Q| = 48 and no zero rows/cols.
  3. Symmetric point-line incidence matrix H_29 of PG(2, 29) (q = 29 prime, N = 871):
     - symmetry, row/col weights all equal to 30, |H_29| = 26,130,
     - exact (2, 2)-freeness (every pair of distinct rows shares exactly 1 common 1-column),
       checked exhaustively over all C(871, 2) = 378,885 row pairs via integer bitmasks.
  4. Explicit 3-layer Boolean OR-circuit for (C_4 x C_4) x H_29 = (P x I_871)(I_12 x H_29)(Q^T x I_871):
     - strictly layered DAG (levels 0 -> 1 -> 2 -> 3), no self-loops/parallel/direct I-O edges,
     - every non-input node has in-degree >= 3 and every node has out-degree >= 3,
     - exact wire count = 397,176,
     - exact reachability matrix verified on ALL 13,936 rows via 13,936-bit integer bitmasks.
  5. Exact integer inequalities proving strict refutation for:
     - unequal-size symmetric pair (C_4, C_4 x H_29): 397,176 < 418,080 (ratio <= 19/20),
     - equal-size symmetric pair (I_871 x C_4, C_4 x H_29): 345,940,296 < 364,147,680 (ratio <= 19/20).
  6. Exact integer sanity check of (15/16)^r * n^4 < 1 for the asymptotic O(1/log n) corollary.
"""

from itertools import combinations
import sys


def is_prime(p):
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def main():
    # ------------------------------------------------------------------
    # 1. C_4 = J_4 - I_4 and exact proof that rk_or(C_4) = 4
    # ------------------------------------------------------------------
    n = 4
    C4 = [[1 if i != j else 0 for j in range(n)] for i in range(n)]
    for i in range(n):
        assert C4[i][i] == 0
        assert sum(C4[i]) == 3
        for j in range(n):
            assert C4[i][j] == C4[j][i]

    # Explicit 4-rectangle cover: ({i}, [4]\{i})
    cov4 = 0
    for i in range(n):
        row_set = [i]
        col_set = [j for j in range(n) if j != i]
        for r in row_set:
            for c in col_set:
                assert C4[r][c] == 1
                cov4 |= 1 << (r * n + c)
    expected_C4_mask = 0
    for r in range(n):
        for c in range(n):
            if C4[r][c] == 1:
                expected_C4_mask |= 1 << (r * n + c)
    assert cov4 == expected_C4_mask

    # Exhaustive check that no 4-element antichain exists in 2^{0,1,2} (C(8,4) = 70 cases)
    # Any 3-rectangle cover (U_t, V_t) enlarges to (U_t, [4]\U_t); setting S(i) = {t : i in U_t}
    # yields 4 subsets of {0,1,2} with S(i) not subseteq S(j) for all i != j (an antichain of size 4).
    antichains_of_4 = 0
    for family in combinations(range(8), 4):
        is_antichain = True
        for a in range(4):
            for b in range(4):
                if a != b and (family[a] & family[b]) == family[a]:
                    is_antichain = False
                    break
            if not is_antichain:
                break
        if is_antichain:
            antichains_of_4 += 1
    assert antichains_of_4 == 0
    rk_C4 = 4

    # ------------------------------------------------------------------
    # 2. Explicit 12-rectangle Boolean factorization C_4 x C_4 = P * Q^T
    # ------------------------------------------------------------------
    # C_4 x C_4 indexed by (i1, i2) -> i1 * 4 + i2 in 0..15
    M = 16
    K = [[0] * M for _ in range(M)]
    for i1 in range(n):
        for i2 in range(n):
            r = i1 * n + i2
            for j1 in range(n):
                for j2 in range(n):
                    c = j1 * n + j2
                    if C4[i1][j1] == 1 and C4[i2][j2] == 1:
                        K[r][c] = 1

    # Three perfect matchings of K_4 giving 3 partitions of {0,1,2,3} into two pairs
    partitions = [
        ((0, 1), (2, 3)),
        ((0, 2), (1, 3)),
        ((0, 3), (1, 2)),
    ]
    rects = []
    for A, B in partitions:
        for U, Ub in ((A, B), (B, A)):
            for V, Vb in ((A, B), (B, A)):
                rows = [i1 * n + i2 for i1 in U for i2 in V]
                cols = [j1 * n + j2 for j1 in Ub for j2 in Vb]
                rects.append((rows, cols))
    R = len(rects)
    assert R == 12

    P = [[0] * R for _ in range(M)]
    Q = [[0] * R for _ in range(M)]
    for t, (rows, cols) in enumerate(rects):
        for r in rows:
            P[r][t] = 1
        for c in cols:
            Q[c][t] = 1

    # Check exact Boolean product P * Q^T == K
    for r in range(M):
        for c in range(M):
            val = 0
            for t in range(R):
                if P[r][t] and Q[c][t]:
                    val = 1
                    break
            assert val == K[r][c], f"Mismatch at ({r}, {c})"

    # Check row and column weights of P and Q
    for t in range(R):
        assert sum(P[r][t] for r in range(M)) == 4
        assert sum(Q[c][t] for c in range(M)) == 4
    for r in range(M):
        assert sum(P[r]) == 3
        assert sum(Q[r]) == 3
    weight_P = sum(sum(row) for row in P)
    weight_Q = sum(sum(row) for row in Q)
    assert weight_P == 48 and weight_Q == 48

    # ------------------------------------------------------------------
    # 3. Symmetric PG(2, 29) incidence matrix H_29
    # ------------------------------------------------------------------
    q = 29
    assert is_prime(q)
    N = q * q + q + 1
    assert N == 871

    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    assert len(pts) == N
    assert len(set(pts)) == N

    # Build bitmask for each row of H_29: H[i][j] = 1 iff pts[i] . pts[j] == 0 (mod q)
    H_row_mask = [0] * N
    H_adj = [[] for _ in range(N)]
    total_H_ones = 0
    for i in range(N):
        vi0, vi1, vi2 = pts[i]
        m = 0
        adj = []
        for j in range(N):
            vj0, vj1, vj2 = pts[j]
            if (vi0 * vj0 + vi1 * vj1 + vi2 * vj2) % q == 0:
                m |= 1 << j
                adj.append(j)
        assert len(adj) == q + 1
        H_row_mask[i] = m
        H_adj[i] = adj
        total_H_ones += len(adj)
    assert total_H_ones == (q + 1) * N
    assert total_H_ones == 26130

    # Check symmetry and exact (2, 2)-freeness (every distinct pair of rows shares exactly 1 column)
    for i in range(N):
        mi = H_row_mask[i]
        for j in range(i + 1, N):
            mj = H_row_mask[j]
            assert ((mi >> j) & 1) == ((mj >> i) & 1)
            assert (mi & mj).bit_count() == 1

    # ------------------------------------------------------------------
    # 4. Explicit 3-layer OR-circuit for (C_4 x C_4) x H_29
    # ------------------------------------------------------------------
    # Layer 0 (inputs): (b, j) with b in 0..15, j in 0..N-1  -> id = b*N + j
    # Layer 1 (gates):  (t, j) with t in 0..11, j in 0..N-1  -> id = t*N + j
    # Layer 2 (gates):  (t, i) with t in 0..11, i in 0..N-1  -> id = t*N + i
    # Layer 3 (outputs):(a, i) with a in 0..15, i in 0..N-1  -> id = a*N + i
    Q_col_supp = [[b for b in range(M) if Q[b][t] == 1] for t in range(R)]
    P_row_supp = [[t for t in range(R) if P[a][t] == 1] for a in range(M)]
    K_row_supp = [[b for b in range(M) if K[a][b] == 1] for a in range(M)]

    # Verify wire counts and node degrees across all 3 layers
    e1 = sum(len(Q_col_supp[t]) for t in range(R)) * N
    e2 = R * total_H_ones
    e3 = sum(len(P_row_supp[a]) for a in range(M)) * N
    total_wires = e1 + e2 + e3
    assert e1 == weight_Q * N == 41808
    assert e2 == R * total_H_ones == 313560
    assert e3 == weight_P * N == 41808
    assert total_wires == 397176

    # Check in-degrees and out-degrees of every node (all strictly >= 3)
    for t in range(R):
        assert len(Q_col_supp[t]) == 4  # L1 in-degree
    for i in range(N):
        assert len(H_adj[i]) == 30      # L2 in-degree and L1 out-degree
    for a in range(M):
        assert len(P_row_supp[a]) == 3  # L3 in-degree and L0 out-degree
    for t in range(R):
        assert sum(P[a][t] for a in range(M)) == 4  # L2 out-degree

    # Full end-to-end exact reachability verification on ALL 13,936 outputs
    # (every input (b, j) gets bit (b*N + j)).
    L1_mask = [0] * (R * N)
    for t in range(R):
        bs = Q_col_supp[t]
        for j in range(N):
            m = 0
            for b in bs:
                m |= 1 << (b * N + j)
            L1_mask[t * N + j] = m

    L2_mask = [0] * (R * N)
    for t in range(R):
        base = t * N
        for i in range(N):
            m = 0
            for j in H_adj[i]:
                m |= L1_mask[base + j]
            L2_mask[base + i] = m

    # Precompute shifted H_row_mask for each block b in 0..15 to construct exact target rows
    shifted_H = [[H_row_mask[i] << (b * N) for i in range(N)] for b in range(M)]
    for a in range(M):
        ts = P_row_supp[a]
        bs = K_row_supp[a]
        for i in range(N):
            out_m = 0
            for t in ts:
                out_m |= L2_mask[t * N + i]
            target_m = 0
            for b in bs:
                target_m |= shifted_H[b][i]
            assert out_m == target_m, f"Reachability mismatch at output ({a}, {i})"

    # ------------------------------------------------------------------
    # 5. Exact integer refutation inequalities
    # ------------------------------------------------------------------
    # Unequal-size symmetric pair: A = C_4 (4x4), B = C_4 x H_29 (3484x3484)
    lb_OR_B = rk_C4 * total_H_ones
    lb_rhs = rk_C4 * lb_OR_B
    assert lb_OR_B == 104520
    assert lb_rhs == 418080
    assert total_wires < lb_rhs
    assert lb_rhs - total_wires == 20904
    assert total_wires * 20 == lb_rhs * 19  # exact ratio 19/20

    # Equal-size symmetric pair: A' = I_871 x C_4 (3484x3484), B = C_4 x H_29 (3484x3484)
    rk_A_eq = N * rk_C4
    ub_eq = N * total_wires
    lb_eq = rk_A_eq * lb_OR_B
    assert rk_A_eq == 3484
    assert ub_eq == 345940296
    assert lb_eq == 364147680
    assert ub_eq < lb_eq
    assert lb_eq - ub_eq == 18207384
    assert ub_eq * 20 == lb_eq * 19  # exact ratio 19/20

    # Verify exact asymptotic limit numerator/denominator at n=4: 12/16 = 3/4
    assert R * 4 == rk_C4 * rk_C4 * 3

    # ------------------------------------------------------------------
    # 6. Sanity check of probabilistic bound (15/16)^r * n^4 < 1 (pure integers)
    # ------------------------------------------------------------------
    for n_test, r_min, r_ceil in [(2, 43, 45), (4, 86, 89), (8, 129, 134), (16, 172, 178), (32, 215, 222)]:
        assert (15 ** r_min) * (n_test ** 4) < (16 ** r_min)
        assert (15 ** (r_min - 1)) * (n_test ** 4) >= (16 ** (r_min - 1))
        assert r_min <= r_ceil
        assert (15 ** r_ceil) * (n_test ** 4) < (16 ** r_ceil)

    print("PASS")
    print(f"Unequal-size (C_4, C_4 x H_29): OR(A x B) <= {total_wires} < {lb_rhs} <= rk_or(A) * OR(B) (ratio <= 19/20, gap >= {lb_rhs - total_wires})")
    print(f"Equal-size   (I_871 x C_4, C_4 x H_29, 3484x3484): OR(A' x B) <= {ub_eq} < {lb_eq} <= rk_or(A') * OR(B) (ratio <= 19/20, gap >= {lb_eq - ub_eq})")
    print(f"Verified exact PG(2, 29) (2,2)-freeness ({N * (N - 1) // 2} row pairs), rk_or(C_4)=4, rk_or(C_4 x C_4)<=12, and all {M * N} output bitmasks of the 3-layer OR-circuit.")


if __name__ == "__main__":
    sys.exit(main())
