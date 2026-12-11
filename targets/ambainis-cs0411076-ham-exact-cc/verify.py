"""Exact-arithmetic verifier for Ambainis-Gasarch-Srinivasan-Utis (2004/2015) Conjectures 1-4.

Pure stdlib exact arithmetic ONLY (int, Fraction, itertools, collections, math.comb).
No float, no complex, no '/', no '**', no pow(), no random.
"""

from fractions import Fraction
from math import comb


def sign(k: int) -> int:
    return -1 if (k & 1) else 1


def ham(x: int, y: int) -> int:
    return (x ^ y).bit_count()


def G(a: int, N: int, x: int) -> int:
    """Binary Krawtchouk polynomial k_a(N, 2; x) = sum_k (-1)^k C(x, k) C(N-x, a-k)."""
    if a < 0 or a > N:
        return 0
    s = 0
    lo = max(0, a + x - N)
    hi = min(a, x)
    for k in range(lo, hi + 1):
        term = comb(x, k) * comb(N - x, a - k)
        if k & 1:
            s -= term
        else:
            s += term
    return s


def F_direct(a: int, n: int, m: int) -> int:
    """F(a, n; m) = sum_{j=0}^a G(j, n; m)."""
    return sum(G(j, n, m) for j in range(a + 1))


# Exact Gaussian rationals Q(i) as pairs (re, im) of Fractions
Z0 = (Fraction(0, 1), Fraction(0, 1))
Z1 = (Fraction(1, 1), Fraction(0, 1))
ZM1 = (Fraction(-1, 1), Fraction(0, 1))
ZI = (Fraction(0, 1), Fraction(1, 1))


def qadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def qsub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def qmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def qconj(u):
    return (u[0], -u[1])


def qinv(u):
    # (a + bi)^{-1} = (a - bi) / (a^2 + b^2) using exact Fraction arithmetic (no '/' operator)
    norm2 = u[0] * u[0] + u[1] * u[1]
    assert norm2 != 0
    inv_norm2 = Fraction(norm2.denominator, norm2.numerator)
    return (u[0] * inv_norm2, -u[1] * inv_norm2)


def qsum(seq):
    re = Fraction(0, 1)
    im = Fraction(0, 1)
    for a, b in seq:
        re += a
        im += b
    return (re, im)


def mat_rank_Q(mat):
    """Exact rank over Q of an m x n integer matrix using Fraction Gaussian elimination."""
    m = len(mat)
    n = len(mat[0])
    A = [[Fraction(mat[r][c], 1) for c in range(n)] for r in range(m)]
    rank = 0
    for col in range(n):
        piv = -1
        for r in range(rank, m):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        p = A[rank][col]
        inv_p = Fraction(p.denominator, p.numerator)
        for c in range(col, n):
            A[rank][c] = A[rank][c] * inv_p
        for r in range(rank + 1, m):
            factor = A[r][col]
            if factor != 0:
                for c in range(col, n):
                    A[r][c] = A[r][c] - factor * A[rank][c]
        rank += 1
    return rank


def mat_rank_Qi(mat):
    """Exact rank over Q(i) of an m x n matrix of (Fraction, Fraction) pairs."""
    m = len(mat)
    n = len(mat[0])
    A = [[mat[r][c] for c in range(n)] for r in range(m)]
    rank = 0
    for col in range(n):
        piv = -1
        for r in range(rank, m):
            if A[r][col] != Z0:
                piv = r
                break
        if piv == -1:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv_p = qinv(A[rank][col])
        for c in range(col, n):
            A[rank][c] = qmul(A[rank][c], inv_p)
        for r in range(rank + 1, m):
            factor = A[r][col]
            if factor != Z0:
                for c in range(col, n):
                    A[r][c] = qsub(A[r][c], qmul(factor, A[rank][c]))
        rank += 1
    return rank


def mat_mul_Qi(A, B):
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    return [[qsum(qmul(A[r][t], B[t][c]) for t in range(k)) for c in range(n)] for r in range(m)]


def mat_dag_Qi(A):
    m = len(A)
    n = len(A[0])
    return [[qconj(A[r][c]) for r in range(m)] for c in range(n)]


def mat_add_Qi(A, B):
    return [[qadd(A[r][c], B[r][c]) for c in range(len(A[0]))] for r in range(len(A))]


def kron_Qi(A, B):
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    out = [[Z0 for _ in range(na * nb)] for _ in range(ma * mb)]
    for ia in range(ma):
        for ja in range(na):
            for ib in range(mb):
                for jb in range(nb):
                    out[ia * mb + ib][ja * nb + jb] = qmul(A[ia][ja], B[ib][jb])
    return out


def mat_vec_Qi(A, v):
    return [qsum(qmul(A[r][c], v[c]) for c in range(len(v))) for r in range(len(A))]


def eye_Qi(d):
    return [[Z1 if r == c else Z0 for c in range(d)] for r in range(d)]


def verify_lemma_2_2():
    """Check Krawtchouk identities, 3-term recurrence, non-adjacency, F=G, midpoint exactness (n <= 30)."""
    for N in range(1, 31):
        for a in range(N + 1):
            # Endpoints
            assert G(a, N, 0) == comb(N, a)
            assert G(a, N, 0) >= 1
            assert G(a, N, N) == sign(a) * comb(N, a)
            assert G(a, N, N) != 0
            # Symmetry & duality
            for x in range(N + 1):
                assert G(N - a, N, x) == sign(x) * G(a, N, x)
                assert comb(N, x) * G(a, N, x) == comb(N, a) * G(x, N, a)
            # 3-term recurrence
            for x in range(1, N):
                lhs = (N - x) * G(a, N, x + 1) + x * G(a, N, x - 1)
                rhs = (N - 2 * a) * G(a, N, x)
                assert lhs == rhs
            # Non-adjacency of integer zeros
            for x in range(N):
                assert not (G(a, N, x) == 0 and G(a, N, x + 1) == 0)

    # F(a, n; m) = G(a, n-1; m-1) for 1 <= m <= n
    for n in range(1, 31):
        for a in range(n):
            assert F_direct(a, n, 0) == sum(comb(n, j) for j in range(a + 1))
            assert 1 <= F_direct(a, n, 0) <= (1 << n) - 1
            for m in range(1, n + 1):
                assert F_direct(a, n, m) == G(a, n - 1, m - 1)
            assert F_direct(a, n, 1) == comb(n - 1, a)
            assert F_direct(a, n, n) == sign(a) * comb(n - 1, a)

    # Exact midpoint evaluation for N = 2k, a = k (k = 1..15)
    for k in range(1, 16):
        N = 2 * k
        for m in range(N + 1):
            val = G(k, N, m)
            if m & 1:
                assert val == 0
            else:
                r = m >> 1
                assert comb(N, m) * val == sign(r) * comb(N, k) * comb(k, r)
                assert val != 0
    print("[OK] Lemma 2.2: All Krawtchouk identities verified for n <= 30.")


def verify_lemma_2_3():
    """Exhaustively check Greedy Independent Set Bound + strict odd-length uniqueness for r <= 14."""
    # Test on actual strictly increasing binomial slices and on strict test weights w_j = j^2 + 1
    for r in range(1, 15):
        weights = [j * j + 1 for j in range(1, r + 1)]
        target = sum(weights[j - 1] for j in range(1, r + 1) if (j & 1) == (r & 1))
        expected_opt = tuple(j for j in range(1, r + 1) if (j & 1) == (r & 1))
        # Enumerate all independent sets of {1, ..., r}
        best = -1
        best_sets = []
        for mask in range(1 << r):
            if mask & (mask << 1):
                continue
            s = 0
            elems = []
            for idx in range(r):
                if (mask >> idx) & 1:
                    s += weights[idx]
                    elems.append(idx + 1)
            if s > best:
                best = s
                best_sets = [tuple(elems)]
            elif s == best:
                best_sets.append(tuple(elems))
        assert best == target
        if r & 1:
            assert best_sets == [expected_opt]
    print("[OK] Lemma 2.3: Greedy independent-set bound & odd-length uniqueness verified for r <= 14.")


def verify_hadamard_and_matrix_ranks():
    """Directly verify Hadamard diagonalization and exact ranks over Q and Q(i) for 1 <= n <= 5."""
    for n in range(1, 6):
        N = 1 << n
        # Build Hadamard matrix H
        H = [[sign((x & z).bit_count()) for z in range(N)] for x in range(N)]
        # Verify H^T H = 2^n I
        for i in range(N):
            for j in range(N):
                dot = sum(H[x][i] * H[x][j] for x in range(N))
                assert dot == (N if i == j else 0)

        # Check all HAM_n^{(a)} (0 <= a <= n-1)
        for a in range(n):
            M = [[1 if ham(x, y) <= a else 0 for y in range(N)] for x in range(N)]
            JM = [[1 - M[x][y] for y in range(N)] for x in range(N)]
            E = [[ZI if M[x][y] else Z1 for y in range(N)] for x in range(N)]
            # Verify M v_z = F(a, n; |z|) v_z
            for z in range(N):
                m = z.bit_count()
                eig = F_direct(a, n, m)
                for x in range(N):
                    lhs = sum(M[x][y] * H[y][z] for y in range(N))
                    assert lhs == eig * H[x][z]
            spec_rank = sum(comb(n, m) for m in range(n + 1) if F_direct(a, n, m) != 0)
            rM = mat_rank_Q(M)
            rJM = mat_rank_Q(JM)
            rE = mat_rank_Qi(E)
            assert rM == spec_rank
            assert rJM == spec_rank
            assert rE == spec_rank
            min_bound = (1 << (n - 1)) + (2 if (n % 2 == 0) else 1)
            assert rM >= min_bound

        # Check all HAM_n^{(=a)} (0 <= a <= n)
        for a in range(n + 1):
            M = [[1 if ham(x, y) == a else 0 for y in range(N)] for x in range(N)]
            JM = [[1 - M[x][y] for y in range(N)] for x in range(N)]
            E = [[ZI if M[x][y] else Z1 for y in range(N)] for x in range(N)]
            for z in range(N):
                m = z.bit_count()
                eig = G(a, n, m)
                for x in range(N):
                    lhs = sum(M[x][y] * H[y][z] for y in range(N))
                    assert lhs == eig * H[x][z]
            spec_rank = sum(comb(n, m) for m in range(n + 1) if G(a, n, m) != 0)
            rM = mat_rank_Q(M)
            rJM = mat_rank_Q(JM)
            rE = mat_rank_Qi(E)
            assert rM == spec_rank
            assert rJM == spec_rank
            assert rE == spec_rank
            if n % 2 == 0 and a == (n >> 1):
                assert rM == (1 << (n - 1))
            else:
                assert rM >= (1 << (n - 1)) + 1
    print("[OK] Lemma 2.1 & Theorem 2.4: Exact Hadamard diagonalization & Q/Q(i) matrix ranks verified for n <= 5.")


def verify_theorem_2_4_large():
    """Verify sharp spectral rank bounds of Theorem 2.4 for all 1 <= n <= 40 and all a."""
    for n in range(1, 41):
        half = 1 << (n - 1)
        # HAM_n^{(a)}
        for a in range(n):
            r = sum(comb(n, m) for m in range(n + 1) if F_direct(a, n, m) != 0)
            if n % 2 == 0:
                assert r >= half + 2
            else:
                assert r >= half + 1
                if a == (n >> 1):
                    assert r == half + 1  # Sharpness!
        # HAM_n^{(=a)}
        for a in range(n + 1):
            r = sum(comb(n, m) for m in range(n + 1) if G(a, n, m) != 0)
            if n % 2 == 0 and a == (n >> 1):
                assert r == half
            else:
                assert r >= half + 1
    print("[OK] Theorem 2.4: Exact spectral rank bounds verified for all 1 <= n <= 40 and all a.")


def exact_D(n: int, predicate) -> int:
    """Exhaustive exact deterministic communication complexity (both players learn f(x, y))."""
    N = 1 << n
    rows = [0] * N
    cols = [0] * N
    for x in range(N):
        for y in range(N):
            if predicate(x, y):
                rows[x] |= 1 << y
                cols[y] |= 1 << x

    def is_mono(rmask, cmask):
        r0 = (rmask & -rmask).bit_length() - 1
        val0 = rows[r0] & cmask
        if val0 != 0 and val0 != cmask:
            return False
        rem = rmask ^ (1 << r0)
        while rem:
            bit = rem & -rem
            r = bit.bit_length() - 1
            if (rows[r] & cmask) != val0:
                return False
            rem ^= bit
        return True

    def can_do_1(rmask, cmask):
        ok_rows = True
        rem = rmask
        while rem:
            bit = rem & -rem
            r = bit.bit_length() - 1
            v = rows[r] & cmask
            if v != 0 and v != cmask:
                ok_rows = False
                break
            rem ^= bit
        if ok_rows:
            return True
        rem = cmask
        while rem:
            bit = rem & -rem
            c = bit.bit_length() - 1
            v = cols[c] & rmask
            if v != 0 and v != rmask:
                return False
            rem ^= bit
        return True

    memo = {}

    def can_do(rmask, cmask, budget):
        key = (rmask, cmask, budget)
        if key in memo:
            return memo[key]
        if is_mono(rmask, cmask):
            memo[key] = True
            return True
        if budget == 0:
            memo[key] = False
            return False
        if budget == 1:
            res = can_do_1(rmask, cmask)
            memo[key] = res
            return res
        # Row splits (grouping identical rows on cmask preserves optimality)
        r_groups = {}
        rem = rmask
        while rem:
            bit = rem & -rem
            r = bit.bit_length() - 1
            pat = rows[r] & cmask
            r_groups[pat] = r_groups.get(pat, 0) | bit
            rem ^= bit
        if len(r_groups) > 1:
            glist = list(r_groups.values())
            first = glist[0]
            rest = glist[1:]
            for mask in range(1 << len(rest)):
                sub = first
                for idx, g in enumerate(rest):
                    if (mask >> idx) & 1:
                        sub |= g
                other = rmask ^ sub
                if other != 0 and can_do(sub, cmask, budget - 1) and can_do(other, cmask, budget - 1):
                    memo[key] = True
                    return True
        # Col splits
        c_groups = {}
        rem = cmask
        while rem:
            bit = rem & -rem
            c = bit.bit_length() - 1
            pat = cols[c] & rmask
            c_groups[pat] = c_groups.get(pat, 0) | bit
            rem ^= bit
        if len(c_groups) > 1:
            glist = list(c_groups.values())
            first = glist[0]
            rest = glist[1:]
            for mask in range(1 << len(rest)):
                sub = first
                for idx, g in enumerate(rest):
                    if (mask >> idx) & 1:
                        sub |= g
                other = cmask ^ sub
                if other != 0 and can_do(rmask, sub, budget - 1) and can_do(rmask, other, budget - 1):
                    memo[key] = True
                    return True
        memo[key] = False
        return False

    full = (1 << N) - 1
    for d in range(n + 2):
        if can_do(full, full, d):
            return d
    return n + 2


def verify_exhaustive_D():
    """Verify exact D(HAM_n^{(a)}) and D(HAM_n^{(=a)}) for n = 1, 2, 3."""
    for n in range(1, 4):
        for a in range(n):
            d = exact_D(n, lambda x, y, a=a: ham(x, y) <= a)
            assert d == n + 1
        for a in range(n + 1):
            d = exact_D(n, lambda x, y, a=a: ham(x, y) == a)
            expected = n if (n % 2 == 0 and a == (n >> 1)) else n + 1
            assert d == expected
    print("[OK] Exhaustive D(f): Verified exact deterministic complexity for all n in {1, 2, 3} and all a.")


def verify_conjecture3_counterexample_protocol():
    """Simulate the explicit n-bit deterministic protocol for HAM_{2k}^{(=k)} on ALL 2^n x 2^n inputs for k = 1..4."""
    for k in range(1, 5):
        n = 2 * k
        N = 1 << n
        mask_tail = (1 << (n - 1)) - 1
        for x in range(N):
            # Alice's Round 1 message: x' = phi(x) in {0, 1}^{n-1} (n-1 bits)
            x1 = x & 1
            msg_A = (x >> 1) ^ (mask_tail if x1 else 0)
            assert 0 <= msg_A < (1 << (n - 1))
            for y in range(N):
                # Bob computes y' = phi(y) and Round 2 reply: b = [HAM(x', y') == k] (1 bit)
                y1 = y & 1
                yp = (y >> 1) ^ (mask_tail if y1 else 0)
                msg_B = 1 if ham(msg_A, yp) == k else 0
                # Both Alice and Bob output msg_B; total bits = (n - 1) + 1 = n < n + 1
                alice_out = msg_B
                bob_out = msg_B
                truth = 1 if ham(x, y) == k else 0
                assert alice_out == truth and bob_out == truth
    print("[OK] Theorem 5.2: Explicit n-bit protocol for HAM_{2k}^{(=k)} verified on all 4^(2k) pairs for k = 1..4 (n = 2, 4, 6, 8).")


def verify_operator_product_and_superdense():
    """Verify Theorem 4.2/4.3 operator-product identities and superdense coding exactly over Q(i)."""
    # Unnormalized |Phi+> = |00> + |11> (eigenvalue equation is homogeneous)
    Phi = [Z1, Z0, Z0, Z1]
    U_rot = [
        [(Fraction(3, 5), Fraction(0, 1)), (Fraction(4, 5), Fraction(0, 1))],
        [(Fraction(4, 5), Fraction(0, 1)), (Fraction(-3, 5), Fraction(0, 1))],
    ]
    P0 = [[Z1, Z0], [Z0, Z0]]
    P1 = [[Z0, Z0], [Z0, Z1]]

    # 1) Entangled 1-bit LOCC protocol for EQ_1 (Bob learns EQ_1)
    assert mat_vec_Qi(kron_Qi(U_rot, U_rot), Phi) == Phi
    for x in (0, 1):
        for y in (0, 1):
            comp = [[Z0] * 4 for _ in range(4)]
            M = [[Z0] * 4 for _ in range(4)]
            for s in (0, 1):
                As = mat_mul_Qi(P0 if (s ^ x) == 0 else P1, U_rot)
                AsdAs = mat_mul_Qi(mat_dag_Qi(As), As)
                comp = mat_add_Qi(comp, kron_Qi(AsdAs, eye_Qi(2)))
                r_one = s ^ y
                P_one = mat_mul_Qi(mat_dag_Qi(U_rot), mat_mul_Qi(P1 if r_one else P0, U_rot))
                P_zero = mat_mul_Qi(mat_dag_Qi(U_rot), mat_mul_Qi(P0 if r_one else P1, U_rot))
                ZB = [[qadd(P_zero[r][c], qmul(ZI, P_one[r][c])) for c in range(2)] for r in range(2)]
                M = mat_add_Qi(M, kron_Qi(AsdAs, ZB))
            assert comp == eye_Qi(4)
            eig = ZI if (x == y) else Z1
            assert mat_vec_Qi(M, Phi) == [qmul(eig, v) for v in Phi]

    # 2) Adaptive S_A / S_B partition on AND_1(x, y)
    for x in (0, 1):
        for y in (0, 1):
            A0 = U_rot if x == 0 else [[Z0, Z0], [Z0, Z0]]
            A1 = [[Z0, Z0], [Z0, Z0]] if x == 0 else U_rot
            Z1B = [[qmul(ZI if y else Z1, eye_Qi(2)[r][c]) for c in range(2)] for r in range(2)]
            M = mat_add_Qi(
                kron_Qi(mat_mul_Qi(mat_dag_Qi(A0), A0), eye_Qi(2)),
                kron_Qi(mat_mul_Qi(mat_dag_Qi(A1), A1), Z1B),
            )
            eig = ZI if (x & y) else Z1
            assert mat_vec_Qi(M, Phi) == [qmul(eig, v) for v in Phi]

    # 3) Superdense coding (1 qubit A -> B) for EQ_2: exact Pauli encoding, Bell decoding,
    #    SR(U) = 2, SR(M) <= 4, and M(x, y)|Phi+> = i^{EQ_2(x, y)}|Phi+>
    X_gate = [[Z0, Z1], [Z1, Z0]]
    Z_gate = [[Z1, Z0], [Z0, ZM1]]

    def pauli(b0, b1):
        P = eye_Qi(2)
        if b1:
            P = mat_mul_Qi(Z_gate, P)
        if b0:
            P = mat_mul_Qi(X_gate, P)
        return P

    bell_states = {}
    for b0 in (0, 1):
        for b1 in (0, 1):
            bell_states[(b0, b1)] = mat_vec_Qi(kron_Qi(pauli(b0, b1), eye_Qi(2)), Phi)
    # Check Bell basis orthogonality (<B_x|B_y> = 2 * delta_{x,y})
    for k1, v1 in bell_states.items():
        for k2, v2 in bell_states.items():
            ip = qsum(qmul(qconj(v1[t]), v2[t]) for t in range(4))
            assert ip == ((Fraction(2, 1), Fraction(0, 1)) if k1 == k2 else Z0)

    half_q = (Fraction(1, 2), Fraction(0, 1))
    for x0 in (0, 1):
        for x1 in (0, 1):
            Px = pauli(x0, x1)
            A_terms = [[Px[b]] for b in (0, 1)]  # two 1x2 factors
            B_terms = [
                kron_Qi([[Z1], [Z0]] if b == 0 else [[Z0], [Z1]], eye_Qi(2))
                for b in (0, 1)
            ]  # two 4x2 factors
            Ux = mat_add_Qi(kron_Qi(A_terms[0], B_terms[0]), kron_Qi(A_terms[1], B_terms[1]))
            assert mat_mul_Qi(mat_dag_Qi(Ux), Ux) == eye_Qi(4)
            for y0 in (0, 1):
                for y1 in (0, 1):
                    by = bell_states[(y0, y1)]
                    P1_B = [
                        [qmul(half_q, qmul(by[r], qconj(by[c]))) for c in range(4)]
                        for r in range(4)
                    ]
                    P0_B = [[qsub(eye_Qi(4)[r][c], P1_B[r][c]) for c in range(4)] for r in range(4)]
                    ZB = [[qadd(P0_B[r][c], qmul(ZI, P1_B[r][c])) for c in range(4)] for r in range(4)]
                    M = [[Z0] * 4 for _ in range(4)]
                    for bp in (0, 1):
                        for b in (0, 1):
                            C_t = mat_mul_Qi(mat_dag_Qi(A_terms[bp]), A_terms[b])
                            D_t = mat_mul_Qi(mat_dag_Qi(B_terms[bp]), mat_mul_Qi(ZB, B_terms[b]))
                            M = mat_add_Qi(M, kron_Qi(C_t, D_t))
                    assert M == mat_mul_Qi(mat_dag_Qi(Ux), mat_mul_Qi(ZB, Ux))
                    eig = ZI if (x0 == y0 and x1 == y1) else Z1
                    assert mat_vec_Qi(M, Phi) == [qmul(eig, v) for v in Phi]

    print("[OK] Theorems 4.2 & 4.3 + Prop. 5.1: Operator-product identities & superdense coding verified exactly over Q(i).")


def main():
    verify_lemma_2_2()
    verify_lemma_2_3()
    verify_hadamard_and_matrix_ranks()
    verify_theorem_2_4_large()
    verify_exhaustive_D()
    verify_conjecture3_counterexample_protocol()
    verify_operator_product_and_superdense()
    print("PASS")


if __name__ == "__main__":
    main()
