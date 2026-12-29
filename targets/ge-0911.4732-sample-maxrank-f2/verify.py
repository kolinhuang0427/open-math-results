#!/usr/bin/env python3
"""Exact, stdlib-only, zero-float verifier for ge-0911.4732-sample-maxrank-f2.

Verifies every self-contained lemma in notes/n3-atk-5-proof.md:
  - Lemma 1: Edmonds matroid intersection on (K_1, K_2), dual minimizer (R*, C*),
             r_max = (m - |R*|) + (n - |C*|) + rk(Q[R*, C*]), and deterministic
             self-reduction completion x* with rk(A(x*)) = r_max.
  - Lemma 2: Invertible normal form S_R Q[R*, C*] S_C = diag(I_{r0}, 0), and
             exact Cartesian factorization C_A^max = S_1 x S_2 x F^{P_3}.
  - Lemma 3: Rank identity rk(H(y)) = k + rk(F(y)), matroid axioms for M' and N'
             (including loops, coloops, parallel elements), and exact bijection
             Phi: S -> B(M') cap B(N').
  - Lemma 4: Exact Fraction verification of lazy-chain detailed balance,
             exact uniformity of pi_{t, z}(. | T = U' \\ S), dyadic-rounding TV
             bound, and FPRAS error/median-of-5 arithmetic.
  - Prop. C: Exact bijection {S : det_2(A[S, S]) = 1} <-> B([I_m | A]) cap B(P_m),
             showing Weighted-MaxNPS_2 in P.
  - Bonus:   Over F_3 (q = 3), confirming the -U^T sign and ground set size 3k.

No floating-point literals, no float() calls, no math imports, no third-party imports.
Every `/` in this file operates strictly on exact `fractions.Fraction` objects.
"""

from collections import deque
from fractions import Fraction
from itertools import combinations
import random
import sys


# ---------------------------------------------------------------------------
# Exact linear algebra over F_2 (bitmask-accelerated) and F_p (small prime p)
# ---------------------------------------------------------------------------

def popcount(x):
    """Exact popcount compatible with Python 3.6+."""
    return bin(x).count("1")


def rk2_rows(row_masks):
    """Exact rank over F_2 given a list of nonnegative integer bitmasks."""
    basis = {}
    for v in row_masks:
        x = v
        while x:
            lsb = x & -x
            b = basis.get(lsb)
            if b is None:
                basis[lsb] = x
                break
            x ^= b
    return len(basis)


def rk2_mat(mat, m, n):
    """Exact rank over F_2 of an m x n 0/1 matrix."""
    if m == 0 or n == 0:
        return 0
    masks = []
    for i in range(m):
        v = 0
        row = mat[i]
        for j in range(n):
            if row[j]:
                v |= 1 << j
        masks.append(v)
    return rk2_rows(masks)


def det2_mat(mat, n):
    """Exact determinant over F_2 (returns 0 or 1)."""
    if n == 0:
        return 1
    return 1 if rk2_mat(mat, n, n) == n else 0


def indep2_cols(col_masks):
    """Return True iff the given F_2 column bitmasks are linearly independent."""
    return rk2_rows(col_masks) == len(col_masks)


def normal_form_f2(M, nr, nc):
    """Find invertible S_R (nr x nr) and S_C (nc x nc) over F_2 such that
    S_R * M * S_C = diag(I_r, 0). Returns (r, S_R, S_C).
    """
    A = [row[:] for row in M]
    SR = [[1 if i == j else 0 for j in range(nr)] for i in range(nr)]
    SC = [[1 if i == j else 0 for j in range(nc)] for i in range(nc)]
    r = 0
    while r < nr and r < nc:
        pr = -1
        pc = -1
        for i in range(r, nr):
            for j in range(r, nc):
                if A[i][j]:
                    pr, pc = i, j
                    break
            if pr != -1:
                break
        if pr == -1:
            break
        if pr != r:
            A[r], A[pr] = A[pr], A[r]
            SR[r], SR[pr] = SR[pr], SR[r]
        if pc != r:
            for i in range(nr):
                A[i][r], A[i][pc] = A[i][pc], A[i][r]
            for i in range(nc):
                SC[i][r], SC[i][pc] = SC[i][pc], SC[i][r]
        # Eliminate column r in all other rows
        for i in range(nr):
            if i != r and A[i][r]:
                for j in range(nc):
                    A[i][j] ^= A[r][j]
                for j in range(nr):
                    SR[i][j] ^= SR[r][j]
        # Eliminate row r in all other columns
        for j in range(nc):
            if j != r and A[r][j]:
                for i in range(nr):
                    A[i][j] ^= A[i][r]
                for i in range(nc):
                    SC[i][j] ^= SC[i][r]
        r += 1
    return r, SR, SC


def mul_f2(A, B, nr, mid, nc):
    """Exact matrix product A (nr x mid) * B (mid x nc) over F_2."""
    out = [[0] * nc for _ in range(nr)]
    for i in range(nr):
        ai = A[i]
        oi = out[i]
        for k in range(mid):
            if ai[k]:
                bk = B[k]
                for j in range(nc):
                    oi[j] ^= bk[j]
    return out


# ---------------------------------------------------------------------------
# Lemma 1: Edmonds matroid intersection on (K_1, K_2) for partial matrix A
# ---------------------------------------------------------------------------

def edmonds_max_rank_f2(A, m, n):
    """Deterministic polynomial-time Edmonds matroid intersection on (K_1, K_2).

    A is m x n with entries in {0, 1, -1} (-1 denotes an indeterminate '*').
    Ground set E = C_0 (indices 0..n-1) union P (indices n..n+s-1).
    K_1 = linear matroid of [Q | D_R] over F_2.
    K_2 = partition matroid with parts E_j = {j} union {(i, j) in P}, cap 1.

    Returns (r_max, R_star, C_star, X_star, P).
    """
    P = []
    Q = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if A[i][j] == -1:
                P.append((i, j))
            else:
                Q[i][j] = A[i][j]
    s = len(P)
    N = n + s

    # Column masks for K_1 = Mat([Q | D_R])
    col_masks = [0] * N
    part_of = [0] * N
    for j in range(n):
        v = 0
        for i in range(m):
            if Q[i][j]:
                v |= 1 << i
        col_masks[j] = v
        part_of[j] = j
    for idx, (i, j) in enumerate(P):
        col_masks[n + idx] = 1 << i
        part_of[n + idx] = j

    in_X = [False] * N

    while True:
        X = [e for e in range(N) if in_X[e]]
        X_size = len(X)
        # Build incremental basis for X
        used_part = [False] * n
        for e in X:
            used_part[part_of[e]] = True

        # Precompute K_1 independence of X + x and X - y + x
        X_masks = [col_masks[e] for e in X]
        S1 = []
        S2 = []
        adj = [[] for _ in range(N)]

        # Precompute rank basis for X - y for each y in X
        for x in range(N):
            if in_X[x]:
                continue
            if indep2_cols(X_masks + [col_masks[x]]):
                S1.append(x)
            else:
                for y in X:
                    sub = [col_masks[e] for e in X if e != y]
                    sub.append(col_masks[x])
                    if indep2_cols(sub):
                        adj[y].append(x)
            if not used_part[part_of[x]]:
                S2.append(x)
            else:
                px = part_of[x]
                for y in X:
                    if part_of[y] == px:
                        adj[x].append(y)

        # BFS from S1 to S2
        in_S2 = [False] * N
        for x in S2:
            in_S2[x] = True
        parent = [-2] * N
        q = deque()
        for x in S1:
            parent[x] = -1
            q.append(x)

        target = -1
        while q:
            u = q.popleft()
            if in_S2[u]:
                target = u
                break
            for v in adj[u]:
                if parent[v] == -2:
                    parent[v] = u
                    q.append(v)

        if target == -1:
            # Z = reachable from S1; U = E \ Z minimizes rk_1(U) + rk_2(E \ U)
            in_U = [parent[e] == -2 for e in range(N)]
            C_star = []
            for j in range(n):
                all_in = in_U[j]
                if all_in:
                    for idx, (i, jj) in enumerate(P):
                        if jj == j and not in_U[n + idx]:
                            all_in = False
                            break
                if all_in:
                    C_star.append(j)
            C_set = set(C_star)
            I_bad = set()
            for i, j in P:
                if j in C_set:
                    I_bad.add(i)
            R_star = [i for i in range(m) if i not in I_bad]
            return X_size, R_star, C_star, X, P

        # Augment along shortest path from S1 to target
        cur = target
        while cur != -1:
            in_X[cur] = not in_X[cur]
            cur = parent[cur]


def find_max_completion_f2(A, m, n, r_max):
    """Deterministic s-step self-reduction computing x* with rk_2(A(x*)) = r_max."""
    B = [row[:] for row in A]
    P = [(i, j) for i in range(m) for j in range(n) if A[i][j] == -1]
    x_star = []
    for i, j in P:
        B[i][j] = 0
        r0, _, _, _, _ = edmonds_max_rank_f2(B, m, n)
        if r0 == r_max:
            x_star.append(0)
        else:
            B[i][j] = 1
            x_star.append(1)
    assert rk2_mat(B, m, n) == r_max
    return tuple(x_star), B


# ---------------------------------------------------------------------------
# Lemma 3 helpers: matroid construction and exact enumeration
# ---------------------------------------------------------------------------

def build_matroid_pair_f2(M0, u_list, v_list, d, a):
    """Build (k, W_masks, C_masks) for F(y) = M0 + sum_t y_t v_t u_t^T (d x a).

    U' = {c_{t, 0}, c_{t, 1} : 0 <= t < k} indexed as 2*t + bit (size 2*k).
    H(y) = [[M0, V diag(y)], [U^T, I_k]] (over F_2, -U^T = U^T), size (d+k) x (a+k).
    """
    k = len(u_list)
    W_masks = []
    for l in range(a):
        mask = 0
        for row in range(d):
            if M0[row][l]:
                mask |= 1 << row
        for t in range(k):
            if u_list[t][l]:
                mask |= 1 << (d + t)
        W_masks.append(mask)

    C_masks = []
    for t in range(k):
        base = 1 << (d + t)
        C_masks.append(base)  # c_{t, 0}
        v_mask = base
        vt = v_list[t]
        for row in range(d):
            if vt[row]:
                v_mask |= 1 << row
        C_masks.append(v_mask)  # c_{t, 1}
    return k, W_masks, C_masks


def check_matroid_axioms_exhaustive(N, indep_fn):
    """Verify all three matroid independence axioms on a ground set of size N."""
    assert indep_fn(0), "empty set not independent"
    indep_sets = []
    is_indep = [False] * (1 << N)
    for mask in range(1 << N):
        ok = indep_fn(mask)
        is_indep[mask] = ok
        if ok:
            indep_sets.append(mask)
    # Hereditary
    for mask in indep_sets:
        sub = mask
        while sub:
            bit = sub & -sub
            assert is_indep[mask ^ bit], "hereditary failed"
            sub ^= bit
    # Augmentation
    for I in indep_sets:
        ci = popcount(I)
        for J in indep_sets:
            if ci < popcount(J):
                diff = J & ~I
                found = False
                while diff:
                    bit = diff & -diff
                    if is_indep[I | bit]:
                        found = True
                        break
                    diff ^= bit
                assert found, "augmentation failed"
    return max(popcount(m) for m in indep_sets)


def check_full_pipeline_f2(A, m, n, check_axioms=False, enum_all_k_subsets=False):
    """Run complete verification of Lemmas 1, 2, 3 on partial matrix A over F_2."""
    P = [(i, j) for i in range(m) for j in range(n) if A[i][j] == -1]
    s = len(P)
    P_pos = {e: idx for idx, e in enumerate(P)}
    Q = [[0 if A[i][j] == -1 else A[i][j] for j in range(n)] for i in range(m)]

    # Lemma 1
    r_max, R_star, C_star, X_star, P_ed = edmonds_max_rank_f2(A, m, n)
    assert P_ed == P
    R_set = set(R_star)
    C_set = set(C_star)
    for i in R_star:
        for j in C_star:
            assert A[i][j] != -1, "P intersects R* x C*"
    Q_RC = [[Q[i][j] for j in C_star] for i in R_star]
    r0_rk = rk2_mat(Q_RC, len(R_star), len(C_star))
    a = m - len(R_star)
    b = n - len(C_star)
    assert r_max == a + b + r0_rk, "dual bound mismatch"

    # Brute-force reference over all 2^s completions
    bf_max = -1
    bf_set = set()
    B_tmp = [row[:] for row in Q]
    for mask in range(1 << s):
        for t, (i, j) in enumerate(P):
            B_tmp[i][j] = (mask >> t) & 1
        rk = rk2_mat(B_tmp, m, n)
        if rk > bf_max:
            bf_max = rk
            bf_set = {mask}
        elif rk == bf_max:
            bf_set.add(mask)
    assert r_max == bf_max, f"r_max {r_max} != bf_max {bf_max}"

    # Explicit completion x*
    x_star, _ = find_max_completion_f2(A, m, n, r_max)
    x_star_mask = sum(bit << t for t, bit in enumerate(x_star))
    assert x_star_mask in bf_set

    # Lemma 2
    r0, SR, SC = normal_form_f2(Q_RC, len(R_star), len(C_star))
    assert r0 == r0_rk
    assert det2_mat(SR, len(R_star)) == 1
    assert det2_mat(SC, len(C_star)) == 1
    prod = mul_f2(mul_f2(SR, Q_RC, len(R_star), len(R_star), len(C_star)),
                  SC, len(R_star), len(C_star), len(C_star))
    for i in range(len(R_star)):
        for j in range(len(C_star)):
            want = 1 if (i == j and i < r0) else 0
            assert prod[i][j] == want

    rp = len(R_star) - r0
    cp = len(C_star) - r0
    assert a <= cp and b <= rp

    R_bar = [i for i in range(m) if i not in R_set]
    C_bar = [j for j in range(n) if j not in C_set]
    R_idx = {i: idx for idx, i in enumerate(R_star)}
    C_idx = {j: idx for idx, j in enumerate(C_star)}
    Rbar_idx = {i: idx for idx, i in enumerate(R_bar)}
    Cbar_idx = {j: idx for idx, j in enumerate(C_bar)}

    P1 = [e for e in P if e[0] in Rbar_idx and e[1] in C_idx]
    P2 = [e for e in P if e[0] in R_idx and e[1] in Cbar_idx]
    P3 = [e for e in P if e[0] in Rbar_idx and e[1] in Cbar_idx]
    assert len(P1) + len(P2) + len(P3) == s

    # Factor 1: F1(y) = Y_2(y)^T in F_2^{cp x a}
    SC_prime = [[SC[r][r0 + c] for c in range(cp)] for r in range(len(C_star))]
    Q_Rbar_C = [[Q[i][j] for j in C_star] for i in R_bar]
    Y2_0 = mul_f2(Q_Rbar_C, SC_prime, a, len(C_star), cp)
    M0_1 = [[Y2_0[c][r] for c in range(a)] for r in range(cp)]
    u1 = []
    v1 = []
    for i, j in P1:
        uv = [0] * a
        uv[Rbar_idx[i]] = 1
        u1.append(uv)
        v1.append(SC_prime[C_idx[j]][:])

    # Factor 2: F2(y) = X_2(y) in F_2^{rp x b}
    SR_prime = [[SR[r0 + r][c] for c in range(len(R_star))] for r in range(rp)]
    Q_R_Cbar = [[Q[i][j] for j in C_bar] for i in R_star]
    M0_2 = mul_f2(SR_prime, Q_R_Cbar, rp, len(R_star), b)
    u2 = []
    v2 = []
    for i, j in P2:
        uv = [0] * b
        uv[Cbar_idx[j]] = 1
        u2.append(uv)
        v2.append([SR_prime[r][R_idx[i]] for r in range(rp)])

    def eval_factor_and_matroid(M0, u_list, v_list, d, cols, P_sub):
        k = len(P_sub)
        S_valid = set()
        k2, W_masks, C_masks = build_matroid_pair_f2(M0, u_list, v_list, d, cols)
        assert k2 == k
        # W itself must be independent
        assert indep2_cols(W_masks), "W not independent"

        for ymask in range(1 << k):
            # Evaluate F(y)
            Fy = [row[:] for row in M0]
            for t in range(k):
                if (ymask >> t) & 1:
                    vt = v_list[t]
                    ut = u_list[t]
                    for r in range(d):
                        if vt[r]:
                            for c in range(cols):
                                if ut[c]:
                                    Fy[r][c] ^= 1
            rkF = rk2_mat(Fy, d, cols)
            # Check Lemma 3 rank identity rk(H(y)) = k + rk(F(y))
            H_cols = W_masks + [C_masks[2 * t + ((ymask >> t) & 1)] for t in range(k)]
            rkH = rk2_rows(H_cols)
            assert rkH == k + rkF, f"rkH {rkH} != k+rkF {k + rkF}"
            if rkF == cols:
                S_valid.add(ymask)

        # Check x* restricted to P_sub is in S_valid
        ystar_mask = sum(x_star[P_pos[e]] << t for t, e in enumerate(P_sub))
        assert ystar_mask in S_valid

        def is_indep_Mprime(bmask):
            if popcount(bmask) > k:
                return False
            cols_sel = W_masks[:]
            x = bmask
            idx = 0
            while x:
                if x & 1:
                    cols_sel.append(C_masks[idx])
                x >>= 1
                idx += 1
            return indep2_cols(cols_sel)

        def is_indep_Nprime(bmask):
            for t in range(k):
                if ((bmask >> (2 * t)) & 3) == 3:
                    return False
            return True

        # Matroid axiom exhaustive check on small k
        if check_axioms and k <= 4:
            rkM = check_matroid_axioms_exhaustive(2 * k, is_indep_Mprime)
            rkN = check_matroid_axioms_exhaustive(2 * k, is_indep_Nprime)
            assert rkM == k and rkN == k

        # Exact enumeration of ALL C(2k, k) subsets of U'
        if enum_all_k_subsets and k <= 6:
            expected_bases = set()
            for ym in S_valid:
                bm = 0
                for t in range(k):
                    bm |= 1 << (2 * t + ((ym >> t) & 1))
                expected_bases.add(bm)
            got_bases = set()
            for comb in combinations(range(2 * k), k):
                bm = 0
                for pos in comb:
                    bm |= 1 << pos
                if is_indep_Nprime(bm) and is_indep_Mprime(bm):
                    got_bases.add(bm)
            assert got_bases == expected_bases

        return S_valid

    S1 = eval_factor_and_matroid(M0_1, u1, v1, cp, a, P1)
    S2 = eval_factor_and_matroid(M0_2, u2, v2, rp, b, P2)

    # Check exact Cartesian product on ALL 2^s assignments
    assert len(bf_set) == len(S1) * len(S2) * (1 << len(P3))
    for mask in range(1 << s):
        m1 = sum(((mask >> P_pos[e]) & 1) << t for t, e in enumerate(P1))
        m2 = sum(((mask >> P_pos[e]) & 1) << t for t, e in enumerate(P2))
        assert (mask in bf_set) == ((m1 in S1) and (m2 in S2))
    return r_max, len(bf_set), len(P1), len(P2), len(P3), a, b, r0


# ---------------------------------------------------------------------------
# F_p (q = 3) verification of -U^T sign and Lemmas 1-3
# ---------------------------------------------------------------------------

def rk_fp(mat, nr, nc, p):
    if nr == 0 or nc == 0:
        return 0
    A = [[x % p for x in row] for row in mat]
    r = 0
    for c in range(nc):
        piv = -1
        for i in range(r, nr):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        for j in range(c, nc):
            A[r][j] = (A[r][j] * inv) % p
        for i in range(nr):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                for j in range(c, nc):
                    A[i][j] = (A[i][j] - fac * A[r][j]) % p
        r += 1
    return r


def check_lemma3_f3(trials=120):
    rng = random.Random(202603)
    p = 3
    checked = 0
    for _ in range(trials):
        a = rng.randint(1, 3)
        d = rng.randint(a, 4)
        k = rng.randint(1, 4)
        M0 = [[rng.randrange(p) for _ in range(a)] for _ in range(d)]
        u_list = [[rng.randrange(p) for _ in range(a)] for _ in range(k)]
        v_list = [[rng.randrange(p) for _ in range(d)] for _ in range(k)]

        # Construct H columns over F_3 with -U^T
        W_cols = []
        for l in range(a):
            col = [M0[r][l] for r in range(d)] + [(-u_list[t][l]) % p for t in range(k)]
            W_cols.append(col)
        C_cols = []
        for t in range(k):
            for alpha in range(p):
                col = [(alpha * v_list[t][r]) % p for r in range(d)] + [1 if r == t else 0 for r in range(k)]
                C_cols.append(col)

        valid_count = 0
        for code in range(p ** k):
            y = []
            tmp = code
            for _ in range(k):
                y.append(tmp % p)
                tmp //= p
            Fy = [row[:] for row in M0]
            for t in range(k):
                if y[t]:
                    for r in range(d):
                        for c in range(a):
                            Fy[r][c] = (Fy[r][c] + y[t] * v_list[t][r] * u_list[t][c]) % p
            rkF = rk_fp(Fy, d, a, p)
            H_cols = W_cols + [C_cols[p * t + y[t]] for t in range(k)]
            # Transpose to rows for rk_fp
            H_rows = [[H_cols[j][i] for j in range(a + k)] for i in range(d + k)]
            rkH = rk_fp(H_rows, d + k, a + k, p)
            assert rkH == k + rkF
            if rkF == a:
                valid_count += 1
        checked += 1
    return checked


# ---------------------------------------------------------------------------
# Lemma 4: Exact Fraction checks on lazy chain & dyadic rounding & arithmetic
# ---------------------------------------------------------------------------

def check_lemma4_exact():
    # Instance with a loop, a coloop, and parallel elements in M'
    # Take k = 2, N = 4, U' = {0, 1, 2, 3}, pairs {0,1} and {2,3}.
    # Case A: k = 2, M' has bases {{0,2},{1,2},{1,3}} (parallel-free, 3 common bases)
    # Case B: k = 2, M' has bases {{0,2},{0,3}} (0 coloop, 1 loop, {2,3} parallel -> 2 common bases)
    # Case C: k = 3, M' from a real 3x3 matrix with s = 3
    test_cases = [
        (2, {0b0101, 0b0110, 0b1010}, [3, -2, 1, -4]),
        (2, {0b0101, 0b1001}, [-5, 7, 0, 2]),
        (2, {0b0101}, [2, -1, 1, -2]),
    ]
    # Add Case C from explicit rank-deficient 4x4 matrix with a=2, b=0, k=3
    A_ex = [
        [-1, -1, 1, 0],
        [0, 1, -1, 1],
        [1, 1, 0, 0],
        [1, 1, 0, 0],
    ]
    check_full_pipeline_f2(A_ex, 4, 4, check_axioms=True, enum_all_k_subsets=True)

    # Also build Case C directly: k=2, M' = uniform matroid U_{2,4} (all 6 pairs -> 4 common bases)
    u24 = {(1 << i) | (1 << j) for i, j in combinations(range(4), 2)}
    test_cases.append((2, u24, [1, 2, -1, -3]))

    for k, BM, k_exps in test_cases:
        N = 2 * k
        full = (1 << N) - 1
        # N' bases: pick one from each pair {2t, 2t+1}
        BN = set()
        for ym in range(1 << k):
            bm = 0
            for t in range(k):
                bm |= 1 << (2 * t + ((ym >> t) & 1))
            BN.add(bm)
        # nu supported on BN* = {full ^ B : B in BN}
        BN_dual = {full ^ B for B in BN}
        common = BM & BN
        assert len(common) >= 1

        t_pen = Fraction(1, 256 * N * N)
        step_ratio = Fraction(32 * N + 1, 32 * N)
        z = [step_ratio ** ke for ke in k_exps]

        def z_prod(mask):
            val = Fraction(1, 1)
            for u in range(N):
                if (mask >> u) & 1:
                    val *= z[u]
            return val

        states = [(S, T) for S in sorted(BM) for T in sorted(BN_dual)]
        weights = {}
        Z = Fraction(0, 1)
        for S, T in states:
            ov = popcount(S & T)
            w = (t_pen ** ov) * z_prod(S) * z_prod(T)
            weights[(S, T)] = w
            Z += w
        pi = {st: weights[st] / Z for st in states}

        # Exact uniformity conditioned on T = U' \ S
        comp_probs = [pi[(S, full ^ S)] for S in sorted(common)]
        assert all(cp == comp_probs[0] for cp in comp_probs)
        assert comp_probs[0] == z_prod(full) / Z
        for S, T in states:
            if (S ^ T) == full:
                assert S in common

        # Exact lazy discrete-time chain transition probabilities
        P_trans = {st: {} for st in states}
        for st in states:
            S, T = st
            row = P_trans[st]
            def add_prob(nxt, pr):
                if pr != 0:
                    row[nxt] = row.get(nxt, Fraction(0, 1)) + pr
            # Pick u in S
            for u in range(N):
                if not ((S >> u) & 1):
                    continue
                p_pick = Fraction(1, N)
                p_act = Fraction(1, 2) if ((T >> u) & 1) else t_pen / 2
                add_prob(st, p_pick * (1 - p_act))
                Sm = S ^ (1 << u)
                denom = Fraction(0, 1)
                cands = []
                for v in range(N):
                    if not ((Sm >> v) & 1):
                        Snew = Sm | (1 << v)
                        if Snew in BM:
                            denom += z[v]
                            cands.append((v, Snew))
                assert denom > 0
                for v, Snew in cands:
                    add_prob((Snew, T), p_pick * p_act * (z[v] / denom))
            # Pick u in T
            for u in range(N):
                if not ((T >> u) & 1):
                    continue
                p_pick = Fraction(1, N)
                p_act = Fraction(1, 2) if ((S >> u) & 1) else t_pen / 2
                add_prob(st, p_pick * (1 - p_act))
                Tm = T ^ (1 << u)
                denom = Fraction(0, 1)
                cands = []
                for v in range(N):
                    if not ((Tm >> v) & 1):
                        Tnew = Tm | (1 << v)
                        if Tnew in BN_dual:
                            denom += z[v]
                            cands.append((v, Tnew))
                assert denom > 0
                for v, Tnew in cands:
                    add_prob((S, Tnew), p_pick * p_act * (z[v] / denom))
            assert sum(row.values(), Fraction(0, 1)) == Fraction(1, 1)

        # Detailed balance
        for st1 in states:
            for st2, pr12 in P_trans[st1].items():
                pr21 = P_trans[st2].get(st1, Fraction(0, 1))
                assert pi[st1] * pr12 == pi[st2] * pr21

    # Check common-denominator integer scaling for z_v
    N = 6
    k_exps = [4, -3, 0, 5, -2, 1]
    Lz = max(abs(x) for x in k_exps)
    Mz = (32 * N) ** Lz * (32 * N + 1) ** Lz
    sr = Fraction(32 * N + 1, 32 * N)
    for ke in k_exps:
        scaled = (32 * N + 1) ** (Lz + ke) * (32 * N) ** (Lz - ke)
        assert Fraction(scaled, Mz) == sr ** ke

    # Check exact dyadic rounding bound on sample integer weight distributions
    def ceil_div(num, den):
        return (num + den - 1) // den

    for weights_int in [[3, 0, 5, 2], [1, 1, 1], [7, 13, 0, 0, 19]]:
        L = len(weights_int)
        D = sum(weights_int)
        for r_bit in [4, 6, 8]:
            M2 = 1 << r_bit
            c_prev = 0
            tv2 = Fraction(0, 1)
            for a_l in weights_int:
                c_cur = c_prev + a_l
                n_l = ceil_div(M2 * c_cur, D) - ceil_div(M2 * c_prev, D)
                if a_l == 0:
                    assert n_l == 0
                phat = Fraction(n_l, M2)
                ptrue = Fraction(a_l, D)
                diff = abs(phat - ptrue)
                assert diff < Fraction(1, M2)
                tv2 += diff
                c_prev = c_cur
            assert tv2 < Fraction(L, M2)

    # Check FPRAS median-of-5 and (1 +/- eps/3)^2 bounds (pure integer binomial)
    def binom(nn, kk):
        res = 1
        for ii in range(1, kk + 1):
            res = res * (nn - ii + 1) // ii
        return res

    p_fail_5 = sum(Fraction(binom(5, j) * (3 ** (5 - j)), 4 ** 5) for j in range(3, 6))
    assert p_fail_5 == Fraction(53, 512)
    assert p_fail_5 < Fraction(1, 8)
    for num in range(1, 101):
        eps = Fraction(num, 100)
        assert (1 - eps * Fraction(1, 3)) ** 2 >= 1 - eps
        assert (1 + eps * Fraction(1, 3)) ** 2 <= 1 + eps

    return len(test_cases)


# ---------------------------------------------------------------------------
# Proposition C: Weighted-MaxNPS_2 in P bijection check
# ---------------------------------------------------------------------------

def check_maxnps2_bijection():
    rng = random.Random(20261229)
    total = 0
    for m in range(1, 6):
        reps = 16 if m <= 2 else (60 if m <= 4 else 40)
        for _ in range(reps):
            A = [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]
            # Columns of [I_m | A]: e_i = 1<<i (idx 2*i), f_i = col i of A (idx 2*i+1)
            cols = []
            for i in range(m):
                cols.append(1 << i)
                fi = 0
                for r in range(m):
                    if A[r][i]:
                        fi |= 1 << r
                cols.append(fi)
            for smask in range(1 << m):
                S = [i for i in range(m) if (smask >> i) & 1]
                sub = [[A[r][c] for c in S] for r in S]
                d = det2_mat(sub, len(S))
                basis_cols = [cols[2 * i + ((smask >> i) & 1)] for i in range(m)]
                is_b = 1 if indep2_cols(basis_cols) else 0
                assert d == is_b
            total += 1
    return total


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    # 1. Exhaustive all 2x2 (3^4 = 81), 2x3 (729), 3x2 (729), 3x3 (19683)
    exh_counts = {}
    for m, n in [(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2), (3, 3)]:
        total = 3 ** (m * n)
        vals = (-1, 0, 1)
        for code in range(total):
            tmp = code
            A = []
            for _ in range(m):
                row = []
                for _ in range(n):
                    row.append(vals[tmp % 3])
                    tmp //= 3
                A.append(row)
            check_full_pipeline_f2(
                A, m, n,
                check_axioms=(m * n <= 4),
                enum_all_k_subsets=(m * n <= 6),
            )
        exh_counts[f"{m}x{n}"] = total

    # 2. All-* closed-form checks (GL(r, F_2) / full-rank formula)
    all_star_checked = []
    for m, n in [(1, 1), (1, 3), (3, 1), (2, 2), (2, 3), (3, 2), (2, 4), (3, 3)]:
        A = [[-1] * n for _ in range(m)]
        rm, cnt, *_ = check_full_pipeline_f2(A, m, n, check_axioms=(m * n <= 4), enum_all_k_subsets=(m * n <= 6))
        lo = min(m, n)
        hi = max(m, n)
        expected = 1
        for i in range(lo):
            expected *= (1 << hi) - (1 << i)
        assert rm == lo and cnt == expected
        all_star_checked.append((m, n, rm, cnt))

    # 3. Handcrafted adversarial rank-deficient matrices with r0>0, a>0, b>0, P1,P2,P3 all nonempty
    adv_matrices = [
        # 5x5 with R={0,1,2}, C={0,1,2}, r0=1, r'=2, c'=2, a=2, b=2 -> r_max=5 (or drop to 4)
        (4, 4, [
            [1, 1, 0, -1],
            [1, 1, 0, -1],
            [0, 0, 0, 1],
            [-1, -1, 1, -1],
        ]),
        (5, 5, [
            [1, 0, 1, 0, -1],
            [0, 1, 1, 0, -1],
            [1, 1, 0, 0, -1],
            [0, 0, 0, 0, 1],
            [-1, -1, 0, 1, -1],
        ]),
        (5, 6, [
            [1, 1, 0, 0, 0, -1],
            [1, 1, 0, 0, 0, -1],
            [0, 0, 1, 1, 0, 0],
            [0, 0, 1, 1, 0, -1],
            [-1, -1, -1, 0, 1, -1],
        ]),
        # Parallel element (v_t = 0) with r0=1, a=1, b=1, P1,P2,P3 all nonempty:
        # R={0,1,2}, C={0,1,2}, Q[R,C]=diag(1,0,0), star (3,0) has v_t=0,
        # Q[3,2]=0 so star (3,1) must be 1 (or (3,2) 1), etc.
        (4, 4, [
            [1, 0, 0, -1],
            [0, 0, 0, -1],
            [0, 0, 0, 0],
            [-1, -1, 0, -1],
        ]),
        # Force R={0,1,2}, C={0,1,2} uniquely with r0=1, a=1, b=1, v_t=0 in P1:
        (5, 5, [
            [1, 0, 0, 0, 0],
            [0, 1, 0, 0, -1],
            [0, 0, 0, 0, -1],
            [0, 0, 0, 0, 0],
            [-1, 0, -1, -1, -1],
        ]),
        # Zero-star (s = 0) rank-deficient
        (4, 5, [
            [1, 0, 1, 1, 0],
            [0, 1, 1, 0, 1],
            [1, 1, 0, 1, 1],
            [0, 0, 0, 0, 0],
        ]),
    ]
    adv_stats = []
    for m, n, A in adv_matrices:
        res = check_full_pipeline_f2(A, m, n, check_axioms=True, enum_all_k_subsets=True)
        adv_stats.append((m, n, res))

    # 4. Random matrices across 1 <= m, n <= 6 (s <= 10)
    rng = random.Random(9114732)
    rand_total = 0
    rand_both_factors = 0
    rand_all_three_P = 0
    rand_strictly_def = 0
    while rand_total < 4000:
        m = rng.randint(1, 6)
        n = rng.randint(1, 6)
        s = rng.randint(0, min(10, m * n))
        A = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        positions = [(i, j) for i in range(m) for j in range(n)]
        rng.shuffle(positions)
        for i, j in positions[:s]:
            A[i][j] = -1
        rm, cnt, k1, k2, k3, a, b, r0 = check_full_pipeline_f2(
            A, m, n,
            check_axioms=(rand_total < 600),
            enum_all_k_subsets=(rand_total < 1500),
        )
        rand_total += 1
        if a > 0 and b > 0:
            rand_both_factors += 1
        if k1 > 0 and k2 > 0 and k3 > 0 and r0 > 0:
            rand_all_three_P += 1
        if rm < min(m, n):
            rand_strictly_def += 1

    # Also test specifically biased sparse-star structured 5x5 / 6x6 to hit lots of a>0, b>0, r0>0, P1,P2,P3>0
    struct_total = 0
    struct_both = 0
    struct_all3 = 0
    for _ in range(500):
        m = rng.randint(4, 6)
        n = rng.randint(4, 6)
        r_sz = rng.randint(2, m - 1)
        c_sz = rng.randint(2, n - 1)
        R = set(rng.sample(range(m), r_sz))
        C = set(rng.sample(range(n), c_sz))
        # Build low-rank constant Q[R, C]
        rk_t = rng.randint(1, min(r_sz, c_sz) - 1) if min(r_sz, c_sz) >= 2 else 0
        U = [[rng.randint(0, 1) for _ in range(rk_t)] for _ in range(m)]
        V = [[rng.randint(0, 1) for _ in range(n)] for _ in range(rk_t)]
        A = mul_f2(U, V, m, rk_t, n)
        # Put stars ONLY outside R x C
        out_pos = [(i, j) for i in range(m) for j in range(n) if not (i in R and j in C)]
        s = rng.randint(1, min(10, len(out_pos)))
        for i, j in rng.sample(out_pos, s):
            A[i][j] = -1
        rm, cnt, k1, k2, k3, a, b, r0 = check_full_pipeline_f2(
            A, m, n, check_axioms=(struct_total < 150), enum_all_k_subsets=(struct_total < 300)
        )
        struct_total += 1
        if a > 0 and b > 0:
            struct_both += 1
        if k1 > 0 and k2 > 0 and k3 > 0 and r0 > 0:
            struct_all3 += 1

    # 5. F_3 bonus, Lemma 4 exact Fraction, Proposition C MaxNPS_2
    f3_checked = check_lemma3_f3(120)
    l4_checked = check_lemma4_exact()
    maxnps_checked = check_maxnps2_bijection()

    print("PASS")
    print(f"exhaustive_f2={exh_counts} total={sum(exh_counts.values())}")
    print(f"all_star_f2={all_star_checked}")
    print(f"adversarial_f2={len(adv_stats)} stats={adv_stats}")
    print(f"random_f2={rand_total} strictly_rank_def={rand_strictly_def} both_ab={rand_both_factors} all3P_and_r0={rand_all_three_P}")
    print(f"structured_f2={struct_total} both_ab={struct_both} all3P_and_r0={struct_all3}")
    print(f"lemma3_f3_checked={f3_checked}")
    print(f"lemma4_exact_fraction_cases={l4_checked}")
    print(f"propC_maxnps2_bijection_cases={maxnps_checked}")


if __name__ == "__main__":
    main()
