#!/usr/bin/env python3
"""
Exact zero-float verification for:
  targets/briquel-0902.2300-partial-permanent-many-one/PROOF.md

Suites:
  1. End-to-end exact many-one reduction (sigma, tau) using brute-force / DP
     evaluation directly on B_H = sigma(A) for n=0, all n=1 (2 matrices, N=2),
     and all n=2 (16 matrices, N=10, s=n^2=4).
  2. Verification of the exact matching-extension identity (Eq. 1):
       per*(B_H) == sum_{k=0}^n m_k(G) * F_{2s+1}^k * F_{2s+2}^{n-k}
     directly against full bipartite matching DP on B_H for n=3, s=2 (N=9) and
     n=4, s=3 (N=16), plus exact structured path-DP evaluation of B_H = sigma(A)
     and single-argument tau recovery for n=3, s=9 (N=30).
  3. Verification of all growth, Cassini, and disjoint-interval bounds
     (F_{2n^2+2} > n!, L_n <= U_n < L_{n+1}) for n = 1..25, plus boundary
     recoveries of tau(Y).
"""

import random
from itertools import product


def fib(k):
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a + b
    return a


def perm_exact(A):
    n = len(A)
    if n == 0:
        return 1
    dp = [0] * (1 << n)
    dp[0] = 1
    for i in range(n):
        nxt = [0] * (1 << n)
        for mask in range(1 << n):
            val = dp[mask]
            if val == 0:
                continue
            for j in range(n):
                if A[i][j] and not ((mask >> j) & 1):
                    nxt[mask | (1 << j)] += val
        dp = nxt
    return dp[(1 << n) - 1]


def partial_perm_by_k(B):
    """Return list [m_0, m_1, ..., m_N] of k-matching counts via exact row DP."""
    N = len(B)
    dp = [0] * (1 << N)
    dp[0] = 1
    for i in range(N):
        nxt = list(dp)
        for mask in range(1 << N):
            val = dp[mask]
            if val == 0:
                continue
            for j in range(N):
                if B[i][j] and not ((mask >> j) & 1):
                    nxt[mask | (1 << j)] += val
        dp = nxt
    by_k = [0] * (N + 1)
    for mask, cnt in enumerate(dp):
        if cnt:
            by_k[mask.bit_count()] += cnt
    return by_k


def partial_perm_exact(B):
    return sum(partial_perm_by_k(B))


def sigma_reduce(A, s=None):
    """Exact polynomial-time sigma(A) from PROOF.md."""
    n = len(A)
    if n == 0:
        return [[1]]
    if s is None:
        s = n * n
    N = n * (s + 1)
    B = [[0] * N for _ in range(N)]
    for i in range(n):
        for j in range(n):
            B[i][j] = A[i][j]
    for i in range(n):
        base = n + i * s
        B[i][base] = 1
        for step in range(1, s):
            row = base + (step - 1)
            B[row][base + (step - 1)] = 1
            B[row][base + step] = 1
        B[base + (s - 1)][base + (s - 1)] = 1
    return B


def tau_recover(Y):
    """Exact single-argument tau: N -> N from PROOF.md (receives ONLY Y)."""
    if Y == 2:
        return 1
    if Y < 3:
        return 0
    n = 1
    while True:
        f_next = fib(2 * ((n + 1) ** 2) + 2)
        L_next = f_next ** (n + 1)
        if Y < L_next:
            break
        n += 1
    s = n * n
    f_t1 = fib(2 * s + 1)
    f_t2 = fib(2 * s + 2)
    L_n = f_t2 ** n
    U_n = ((n + 1) ** n) * L_n
    if Y < L_n or Y > U_n:
        return 0
    return (Y * pow(f_t1, n, f_t2)) % f_t2


def suite1_exhaustive_small():
    print("[Suite 1] Testing exact (sigma, tau) on n=0, all n=1, and all n=2 matrices...")
    # n = 0
    B0 = sigma_reduce([])
    assert partial_perm_exact(B0) == 2
    assert tau_recover(2) == 1

    # All n = 1 matrices (2)
    for a00 in (0, 1):
        A = [[a00]]
        B = sigma_reduce(A)
        assert len(B) == 2
        Y = partial_perm_exact(B)
        assert tau_recover(Y) == perm_exact(A)

    # All n = 2 matrices (16), N = 10
    for bits in range(16):
        A = [[(bits >> 0) & 1, (bits >> 1) & 1], [(bits >> 2) & 1, (bits >> 3) & 1]]
        B = sigma_reduce(A)
        assert len(B) == 10
        Y = partial_perm_exact(B)
        rec = tau_recover(Y)
        true_p = perm_exact(A)
        assert rec == true_p, f"n=2 bits={bits}: tau(Y)={rec} != per(A)={true_p}"
    print("  n=0, all 2 (n=1, N=2), all 16 (n=2, N=10) exact match: OK")


def suite2_identity_and_n3():
    print("[Suite 2] Verifying Eq. (1) directly and testing full sigma/tau at n=3 (N=30)...")
    random.seed(2026)

    # Brute-force Eq. (1) verification on n=3, s=2 (N=9) and n=4, s=3 (N=16)
    for n, s in [(3, 2), (4, 3)]:
        f_t1 = fib(2 * s + 1)
        f_t2 = fib(2 * s + 2)
        for _ in range(5):
            A = [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]
            by_k = partial_perm_by_k(A)
            rhs = sum(by_k[k] * (f_t1 ** k) * (f_t2 ** (n - k)) for k in range(n + 1))
            B = sigma_reduce(A, s=s)
            lhs = partial_perm_exact(B)
            assert lhs == rhs, f"Eq. (1) mismatch n={n}, s={s}: {lhs} != {rhs}"
        print(f"  Eq. (1) verified directly against full {n*(s+1)}x{n*(s+1)} DP (n={n}, s={s}): OK")

    # Direct verification of B_H structure for n=3, s=9 (N=30):
    # Verify B_H decomposes outside [0..n-1]x[0..n-1] into n isolated paths of length 2s
    # and evaluate partial permanent directly from B_H via exact path-DP + G-DP
    n = 3
    s = 9
    for _ in range(8):
        A = [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]
        B = sigma_reduce(A)
        assert len(B) == 30
        # Verify structural adjacency of B outside top-left n x n directly from matrix entries
        for i in range(n):
            base = n + i * s
            # Check u_i (row i) connects only to base in extension cols
            ext_nbrs = [j for j in range(n, len(B)) if B[i][j] == 1]
            assert ext_nbrs == [base]
            # Check each path row base + r connects only within path i
            for r in range(s):
                row = base + r
                nbrs = [j for j in range(len(B)) if B[row][j] == 1]
                expected = [base + r] + ([base + r + 1] if r + 1 < s else [])
                assert nbrs == expected
        # Count matchings of path i via explicit 2-state transfer directly from B's submatrix
        by_k = partial_perm_by_k(A)
        # Count matchings of private path submatrix B_path (s x s) and (u_i + path) ((s+1) x s)
        def count_path_from_submatrix(rows_idx, cols_idx):
            # Transfer DP along alternating path vertices directly from B entries
            # Exact: enumerate all partial matchings in tiny tree? s=9 -> 19 vertices: DP on path order!
            # Order vertices: u_i (if included), c0, r0, c1, r1, ...
            seq = []
            if len(rows_idx) > len(cols_idx):
                seq.append(('L', rows_idx[0]))
                start_r = 1
            else:
                start_r = 0
            for idx in range(len(cols_idx)):
                seq.append(('R', cols_idx[idx]))
                seq.append(('L', rows_idx[start_r + idx]))
            # Verify consecutive vertices have edge in B and no other edges exist
            dp0, dp1 = 1, 0  # dp0: prev unmatched, dp1: prev matched
            for pos in range(len(seq)):
                if pos == 0:
                    dp0, dp1 = 1, 0
                    continue
                t_prev, i_prev = seq[pos - 1]
                t_cur, i_cur = seq[pos]
                has_edge = B[i_prev][i_cur] if t_prev == 'L' else B[i_cur][i_prev]
                assert has_edge == 1
                dp0, dp1 = dp0 + dp1, dp0
            return dp0 + dp1

        # Compute per*(B) directly from submatrices of B and verify tau recovers per(A)
        covered_cnt = count_path_from_submatrix(list(range(n, n + s)), list(range(n, n + s)))
        uncovered_cnt = count_path_from_submatrix([0] + list(range(n, n + s)), list(range(n, n + s)))
        assert covered_cnt == fib(2 * s + 1)
        assert uncovered_cnt == fib(2 * s + 2)
        Y = sum(by_k[k] * (covered_cnt ** k) * (uncovered_cnt ** (n - k)) for k in range(n + 1))
        assert tau_recover(Y) == perm_exact(A)
    print("  n=3 (N=30, s=9) full sigma/tau end-to-end exact match: OK")


def suite3_bounds_and_tau():
    print("[Suite 3] Checking Fibonacci/Cassini/disjointness bounds for n=1..25...")
    fact = 1
    prev_U = 2  # n=0 value
    for n in range(1, 26):
        fact *= n
        s = n * n
        f_t1 = fib(2 * s + 1)
        f_t2 = fib(2 * s + 2)
        # 1. F_{2n^2+2} > n!
        assert f_t2 > fact, f"F_{{2n^2+2}} <= n! at n={n}"
        # 2. Cassini: F_{2s+1}^2 % F_{2s+2} == 1
        assert (f_t1 * f_t1) % f_t2 == 1
        # 3. Interval disjointness: U_{n-1} < L_n <= U_n
        L_n = f_t2 ** n
        U_n = ((n + 1) ** n) * L_n
        assert prev_U < L_n <= U_n, f"Interval overlap at n={n}"
        prev_U = U_n

        # 4. Boundary tau tests for n <= 12
        if n <= 12:
            assert tau_recover(L_n) == 0  # m_n = 0 corresponds to Y = L_n + ... == 0 mod F_{t+2}
            # Simulate Y = L_n + 7 * F_{t+1}^n (valid residue 7 < n! if n >= 4)
            if n >= 4:
                Y_test = L_n + 7 * (f_t1 ** n)
                assert L_n <= Y_test <= U_n
                assert tau_recover(Y_test) == 7
            # Outside [L_n, U_n] -> returns 0 (note L_1 - 1 == 2 is the n=0 sentinel)
            assert tau_recover(U_n + 1) == 0
            if n >= 2:
                assert tau_recover(L_n - 1) == 0
    print("  All bounds, Cassini identities, and boundary tau checks for n=1..25: OK")


if __name__ == "__main__":
    suite1_exhaustive_small()
    suite2_identity_and_n3()
    suite3_bounds_and_tau()
    print("PASS")
