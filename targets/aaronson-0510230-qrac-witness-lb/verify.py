"""Exact pure-stdlib verification for Aaronson's quantum (a, w) RAC lower bound.

Verifies all linear-algebraic, combinatorial, operator-inequality, and rational
constant claims in PROOF.md using ONLY exact `int` and `fractions.Fraction`
arithmetic (plus exact integer `math.comb` / `math.factorial`).

Zero `float`, zero `complex`, zero `/` (`ast.Div`), zero negative exponents,
and zero `random` are used anywhere in this script.
"""

from fractions import Fraction
import math


# =============================================================================
# 0. Exact Rational Matrix & Q(i) Real-Block Linear Algebra Utilities
# =============================================================================

ZERO = Fraction(0)
ONE = Fraction(1)


def mat_zero(rows: int, cols: int):
    return [[ZERO for _ in range(cols)] for _ in range(rows)]


def mat_eye(n: int):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def mat_add(A, B):
    r, c = len(A), len(A[0])
    return [[A[i][j] + B[i][j] for j in range(c)] for i in range(r)]


def mat_sub(A, B):
    r, c = len(A), len(A[0])
    return [[A[i][j] - B[i][j] for j in range(c)] for i in range(r)]


def mat_scale(s: Fraction, A):
    return [[s * x for x in row] for row in A]


def mat_T(A):
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def mat_mul(A, B):
    r, k, c = len(A), len(A[0]), len(B[0])
    assert k == len(B)
    out = mat_zero(r, c)
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a != ZERO:
                Bt = B[t]
                for j in range(c):
                    b = Bt[j]
                    if b != ZERO:
                        oi[j] += a * b
    return out


def mat_eq(A, B) -> bool:
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def mat_trace(A) -> Fraction:
    return sum((A[i][i] for i in range(len(A))), ZERO)


def mat_kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = mat_zero(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            a = A[i][j]
            if a != ZERO:
                for p in range(rb):
                    for q in range(cb):
                        b = B[p][q]
                        if b != ZERO:
                            out[i * rb + p][j * cb + q] = a * b
    return out


def is_symmetric(A) -> bool:
    n = len(A)
    if n != len(A[0]):
        return False
    for i in range(n):
        for j in range(i + 1, n):
            if A[i][j] != A[j][i]:
                return False
    return True


def is_psd_exact(A) -> bool:
    """Certify exact positive semidefiniteness of a rational symmetric matrix A
    via exact pivoted congruence elimination (LDL^T over Q).

    Returns True iff A == A^T and x^T A x >= 0 for all x in R^n.
    """
    n = len(A)
    if not is_symmetric(A):
        return False
    M = [row[:] for row in A]
    for k in range(n):
        # Find first positive diagonal pivot in M[k..n-1] (exact over Q)
        piv = -1
        for i in range(k, n):
            if M[i][i] < ZERO:
                return False
            if M[i][i] > ZERO:
                piv = i
                break
        if piv == -1:
            # All remaining diagonal entries are 0; PSD iff entire trailing block is 0
            for i in range(k, n):
                for j in range(k, n):
                    if M[i][j] != ZERO:
                        return False
            return True
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
            for row in M:
                row[k], row[piv] = row[piv], row[k]
        d = M[k][k]
        inv_d = Fraction(d.denominator, d.numerator)
        for i in range(k + 1, n):
            mik = M[i][k]
            if mik != ZERO:
                factor = mik * inv_d
                for j in range(i, n):
                    val = M[i][j] - factor * M[k][j]
                    M[i][j] = val
                    M[j][i] = val
                M[i][k] = ZERO
                M[k][i] = ZERO
    return True


# -----------------------------------------------------------------------------
# Exact Gaussian-rational Q(i) matrices represented as pairs (Re, Im) of
# rational matrices, with exact real-block embedding Phi(A + iB) = [[A, -B], [B, A]]
# -----------------------------------------------------------------------------

def c_zero(rows: int, cols: int):
    return (mat_zero(rows, cols), mat_zero(rows, cols))


def c_eye(n: int):
    return (mat_eye(n), mat_zero(n, n))


def c_add(X, Y):
    return (mat_add(X[0], Y[0]), mat_add(X[1], Y[1]))


def c_sub(X, Y):
    return (mat_sub(X[0], Y[0]), mat_sub(X[1], Y[1]))


def c_scale(s: Fraction, X):
    return (mat_scale(s, X[0]), mat_scale(s, X[1]))


def c_dag(X):
    return (mat_T(X[0]), mat_scale(-ONE, mat_T(X[1])))


def c_mul(X, Y):
    # (A + iB)(C + iD) = (AC - BD) + i(AD + BC)
    re = mat_sub(mat_mul(X[0], Y[0]), mat_mul(X[1], Y[1]))
    im = mat_add(mat_mul(X[0], Y[1]), mat_mul(X[1], Y[0]))
    return (re, im)


def c_eq(X, Y) -> bool:
    return mat_eq(X[0], Y[0]) and mat_eq(X[1], Y[1])


def c_outer(v_re, v_im):
    """Return |v><v| over Q(i) for column vector v = v_re + i v_im."""
    n = len(v_re)
    re = mat_zero(n, n)
    im = mat_zero(n, n)
    for i in range(n):
        for j in range(n):
            # (v_re[i] + i v_im[i])(v_re[j] - i v_im[j])
            re[i][j] = v_re[i] * v_re[j] + v_im[i] * v_im[j]
            im[i][j] = v_im[i] * v_re[j] - v_re[i] * v_im[j]
    return (re, im)


def c_real_block(X):
    """Exact real-block embedding Phi(A + iB) = [[A, -B], [B, A]].
    Preserves Hermitianity -> symmetry, PSD, products, and operator norm."""
    A, B = X
    r, c = len(A), len(A[0])
    out = mat_zero(2 * r, 2 * c)
    for i in range(r):
        for j in range(c):
            a, b = A[i][j], B[i][j]
            out[i][j] = a
            out[i][c + j] = -b
            out[r + i][j] = b
            out[r + i][c + j] = a
    return out


def c_is_psd(X) -> bool:
    """Certify Hermitian PSD over Q(i) via exact real-block LDL^T."""
    if not c_eq(X, c_dag(X)):
        return False
    return is_psd_exact(c_real_block(X))


def c_norm_sq_le(X, bound_sq: Fraction) -> bool:
    """Certify ||X||_inf^2 <= bound_sq over Q(i) via exact PSD check
    bound_sq * I - X^dag X >= 0."""
    cols = len(X[0][0])
    XdX = c_mul(c_dag(X), X)
    diff = c_sub(c_scale(bound_sq, c_eye(cols)), XdX)
    return c_is_psd(diff)


def c_kron(X, Y):
    # (A + iB) x (C + iD) = (A x C - B x D) + i(A x D + B x C)
    re = mat_sub(mat_kron(X[0], Y[0]), mat_kron(X[1], Y[1]))
    im = mat_add(mat_kron(X[0], Y[1]), mat_kron(X[1], Y[0]))
    return (re, im)


def c_trace(X):
    return (mat_trace(X[0]), mat_trace(X[1]))


def c_partial_trace_W(X, dB: int, dW: int):
    """Compute Tr_W(X) for operator X on H_B (dim dB) x H_W (dim dW)."""
    re = mat_zero(dB, dB)
    im = mat_zero(dB, dB)
    for b1 in range(dB):
        for b2 in range(dB):
            sr, si = ZERO, ZERO
            for w in range(dW):
                sr += X[0][b1 * dW + w][b2 * dW + w]
                si += X[1][b1 * dW + w][b2 * dW + w]
            re[b1][b2] = sr
            im[b1][b2] = si
    return (re, im)


def c_apply_M_on_slot(M, slot: int, k: int, dA: int, dW: int):
    """Construct M^(slot) on H_{A_0} x ... x H_{A_{k-1}} x H_W (dim dA^k * dW).
    Indices are encoded big-endian: (a_0, ..., a_{k-1}, w)."""
    dimA = dA ** k
    dim = dimA * dW
    re = mat_zero(dim, dim)
    im = mat_zero(dim, dim)
    stride = dA ** (k - 1 - slot)
    for idx_a in range(dimA):
        # Extract digit a_slot and base index with digit slot zeroed
        a_slot = (idx_a // stride) % dA
        base_a = idx_a - a_slot * stride
        for w_out in range(dW):
            row = idx_a * dW + w_out
            m_row = a_slot * dW + w_out
            for a_in in range(dA):
                col_a = base_a + a_in * stride
                for w_in in range(dW):
                    m_col = a_in * dW + w_in
                    vr = M[0][m_row][m_col]
                    vi = M[1][m_row][m_col]
                    if vr != ZERO or vi != ZERO:
                        col = col_a * dW + w_in
                        re[row][col] = vr
                        im[row][col] = vi
    return (re, im)


def c_reduce_psi(M, psi_re, psi_im, dA: int, dW: int):
    """Compute Q = (<psi| x I_W) M (|psi> x I_W) and K = M (|psi> x I_W)."""
    # Embed |psi> x I_W as (dA*dW) x dW matrix
    V_re = mat_zero(dA * dW, dW)
    V_im = mat_zero(dA * dW, dW)
    for a in range(dA):
        for w in range(dW):
            V_re[a * dW + w][w] = psi_re[a]
            V_im[a * dW + w][w] = psi_im[a]
    V = (V_re, V_im)
    K = c_mul(M, V)
    Q = c_mul(c_dag(V), K)
    return Q, K, V


def c_insert_slot(slot_pos: int, num_before: int, psi_re, psi_im, dA: int, dW: int):
    """Linear isometry iota : H_S -> H_{S U {new}} inserting |psi> at ordered
    position `slot_pos` among `num_before + 1` active A-registers (tensored with W)."""
    dim_in = (dA ** num_before) * dW
    dim_out = (dA ** (num_before + 1)) * dW
    re = mat_zero(dim_out, dim_in)
    im = mat_zero(dim_out, dim_in)
    right_len = num_before - slot_pos
    right_stride = dA ** right_len
    for idx_a in range(dA ** num_before):
        left_part = idx_a // right_stride
        right_part = idx_a % right_stride
        for w in range(dW):
            col = idx_a * dW + w
            for a_new in range(dA):
                pr, pi = psi_re[a_new], psi_im[a_new]
                if pr != ZERO or pi != ZERO:
                    out_a = (left_part * dA + a_new) * right_stride + right_part
                    row = out_a * dW + w
                    re[row][col] = pr
                    im[row][col] = pi
    return (re, im)


def lagrange_spectral_projector(H, distinct_eigs, threshold: Fraction):
    """Compute exact spectral projector P = 1(H >= threshold) over Q(i)
    via exact Lagrange interpolation on H's distinct rational eigenvalues."""
    n = len(H[0])
    I_n = c_eye(n)
    P = c_zero(n, n)
    for lam in distinct_eigs:
        if lam >= threshold:
            term = I_n
            denom = ONE
            for mu in distinct_eigs:
                if mu != lam:
                    diff_mat = c_sub(H, c_scale(mu, I_n))
                    term = c_mul(term, diff_mat)
                    denom *= (lam - mu)
            inv_denom = Fraction(denom.denominator, denom.numerator)
            P = c_add(P, c_scale(inv_denom, term))
    return P


# =============================================================================
# Suite 1: Exact Real-Block Embedding & LDL^T PSD Certifier Self-Test
# =============================================================================

def suite_1_psd_certifier():
    # Positive definite
    A_pd = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(2)]]
    assert is_psd_exact(A_pd)
    # Rank-deficient PSD (zero diagonal pivot + zero row)
    A_semi = [
        [Fraction(1), ZERO, Fraction(1)],
        [ZERO, ZERO, ZERO],
        [Fraction(1), ZERO, Fraction(1)],
    ]
    assert is_psd_exact(A_semi)
    # Zero diagonal pivot with nonzero off-diagonal -> indefinite -> NOT PSD
    A_indef = [[ZERO, ONE], [ONE, ZERO]]
    assert not is_psd_exact(A_indef)
    # Complex Hermitian PSD over Q(i): [[2, i], [-i, 2]] has eigs 1, 3
    C_psd = (
        [[Fraction(2), ZERO], [ZERO, Fraction(2)]],
        [[ZERO, ONE], [-ONE, ZERO]],
    )
    assert c_is_psd(C_psd)
    # [[1, 2i], [-2i, 1]] has eigs -1, 3 -> NOT PSD
    C_bad = (
        [[ONE, ZERO], [ZERO, ONE]],
        [[ZERO, Fraction(2)], [Fraction(-2), ZERO]],
    )
    assert not c_is_psd(C_bad)
    print("Suite 1 (Exact Q(i) real-block & LDL^T PSD certifier): PASS")


# =============================================================================
# Suite 2: Exact Register-Lifetime Factorization E_T = F_1 ... F_m & Norm Bound
# =============================================================================

def compute_E_T_direct(M, T, psi_re, psi_im, k: int, dA: int, dW: int):
    """Compute E_T = (<psi^k| x I_W) M^(t_1) ... M^(t_m) (|psi^k> x I_W) directly."""
    if len(T) == 0:
        return c_eye(dW)
    # Build |psi^k> x I_W of shape (dA^k * dW) x dW
    psi_k_re = [ONE]
    psi_k_im = [ZERO]
    for _ in range(k):
        new_re, new_im = [], []
        for x_r, x_i in zip(psi_k_re, psi_k_im):
            for p_r, p_i in zip(psi_re, psi_im):
                new_re.append(x_r * p_r - x_i * p_i)
                new_im.append(x_r * p_i + x_i * p_r)
        psi_k_re, psi_k_im = new_re, new_im
    dimA = dA ** k
    V_re = mat_zero(dimA * dW, dW)
    V_im = mat_zero(dimA * dW, dW)
    for a in range(dimA):
        for w in range(dW):
            V_re[a * dW + w][w] = psi_k_re[a]
            V_im[a * dW + w][w] = psi_k_im[a]
    V = (V_re, V_im)

    # Apply M^(t_m), ..., M^(t_1) sequentially to V (avoiding full dim x dim mults)
    # Actually dim <= 2^3 * 2 = 16, so matrix mult is instant!
    M_slots = {}
    cur = V
    for t in reversed(T):
        if t not in M_slots:
            M_slots[t] = c_apply_M_on_slot(M, t, k, dA, dW)
        cur = c_mul(M_slots[t], cur)
    return c_mul(c_dag(V), cur)


def compute_E_T_factorized(M, T, psi_re, psi_im, dA: int, dW: int, s: Fraction):
    """Explicitly construct F_1, ..., F_m from the 4-case register-lifetime proof
    in Lemma 1, certify each ||F_r||_inf^2 <= c_r^2 via exact LDL^T, and return
    F_1 F_2 ... F_m."""
    m = len(T)
    if m == 0:
        return c_eye(dW)

    Q, K, _ = c_reduce_psi(M, psi_re, psi_im, dA, dW)
    # Pre-certify ||Q|| <= s, ||K|| <= sqrt(s), ||K^dag|| <= sqrt(s), ||M|| <= 1
    assert c_norm_sq_le(Q, s * s)
    assert c_norm_sq_le(K, s)
    assert c_norm_sq_le(c_dag(K), s)
    assert c_norm_sq_le(M, ONE)

    D_T = sorted(set(T))
    first_pos = {i: T.index(i) + 1 for i in D_T}
    last_pos = {i: m - list(reversed(T)).index(i) for i in D_T}

    # Active register lists S_r (sorted) for r = 0..m
    S_sets = [
        sorted(i for i in D_T if first_pos[i] <= r < last_pos[i])
        for r in range(m + 1)
    ]
    assert S_sets[0] == [] and S_sets[m] == []

    factors = []
    prod_bound_sq = ONE
    for r in range(1, m + 1):
        i = T[r - 1]
        S_prev = S_sets[r - 1]
        S_curr = S_sets[r]
        li, ui = first_pos[i], last_pos[i]
        if r == li and r == ui:
            # Case 1 (singleton): S_prev == S_curr, F_r = I_{S_curr} x Q
            assert S_prev == S_curr
            F_r = c_kron(c_eye(dA ** len(S_curr)), Q)
            c_sq = s * s
        elif li < r and r == ui:
            # Case 2 (creation): S_prev == S_curr U {i}, F_r = M^(i) iota_i
            assert sorted(S_curr + [i]) == S_prev
            pos = S_prev.index(i)
            iota_i = c_insert_slot(pos, len(S_curr), psi_re, psi_im, dA, dW)
            M_i = c_apply_M_on_slot(M, pos, len(S_prev), dA, dW)
            F_r = c_mul(M_i, iota_i)
            c_sq = s
        elif r == li and r < ui:
            # Case 3 (annihilation): S_curr == S_prev U {i}, F_r = iota_i^dag M^(i)
            assert sorted(S_prev + [i]) == S_curr
            pos = S_curr.index(i)
            iota_i = c_insert_slot(pos, len(S_prev), psi_re, psi_im, dA, dW)
            M_i = c_apply_M_on_slot(M, pos, len(S_curr), dA, dW)
            F_r = c_mul(c_dag(iota_i), M_i)
            c_sq = s
        else:
            # Case 4 (intermediate): li < r < ui, S_prev == S_curr, F_r = M^(i)
            assert li < r < ui and S_prev == S_curr
            pos = S_curr.index(i)
            F_r = c_apply_M_on_slot(M, pos, len(S_curr), dA, dW)
            c_sq = ONE

        assert c_norm_sq_le(F_r, c_sq), f"Factor norm failed at r={r}, T={T}"
        factors.append(F_r)
        prod_bound_sq *= c_sq

    assert prod_bound_sq == (s * s) ** len(D_T)
    prod = factors[0]
    for F_r in factors[1:]:
        prod = c_mul(prod, F_r)
    return prod


def build_test_povms():
    """Construct exact non-commuting rational and Q(i) POVMs with certified 0 <= M <= I."""
    # 1. Real non-commuting rank-2 projector M_pyth on C^2_A x C^2_W (s = 1/5)
    #    |u0> = (5, 0, 6, 8) / sqrt(125), |u1> = (0, 0, 4, -3) / sqrt(25)
    u0_re = [Fraction(5), ZERO, Fraction(6), Fraction(8)]
    u1_re = [ZERO, ZERO, Fraction(4), Fraction(-3)]
    zeros4 = [ZERO, ZERO, ZERO, ZERO]
    M_pyth = c_add(
        c_scale(Fraction(1, 125), c_outer(u0_re, zeros4)),
        c_scale(Fraction(1, 25), c_outer(u1_re, zeros4)),
    )

    # 2. Complex Q(i) non-commuting rank-2 projector M_cplx on C^2_A x C^2_W (s = 1/5)
    #    |w0> = (5, 0, 6, 8i), |w1> = (0, 0, 4i, 3) -> <w0|w1> = 24i - 24i = 0!
    w0_re = [Fraction(5), ZERO, Fraction(6), ZERO]
    w0_im = [ZERO, ZERO, ZERO, Fraction(8)]
    w1_re = [ZERO, ZERO, ZERO, Fraction(3)]
    w1_im = [ZERO, ZERO, Fraction(4), ZERO]
    M_cplx = c_add(
        c_scale(Fraction(1, 125), c_outer(w0_re, w0_im)),
        c_scale(Fraction(1, 25), c_outer(w1_re, w1_im)),
    )

    # 3. Real non-commuting rank-2 projector M_third on C^2_A x C^2_W (s = 1/3 exact!)
    #    |v0> = (1, 0, 1, 1) / sqrt(3), |v1> = (0, 0, 1, -1) / sqrt(2)
    v0_re = [ONE, ZERO, ONE, ONE]
    v1_re = [ZERO, ZERO, ONE, -ONE]
    M_third = c_add(
        c_scale(Fraction(1, 3), c_outer(v0_re, zeros4)),
        c_scale(Fraction(1, 2), c_outer(v1_re, zeros4)),
    )

    # 4. Non-projective POVM over Q(i) with exact s = 1/3 (strictly non-projective: M^2 != M)
    #    M_nonproj = (1/2) M_third + (1/3) |0,1><0,1| + (1/2) M_cplx  (scaled by 2/3)
    e01_re = [ZERO, ONE, ZERO, ZERO]
    M_nonproj = c_add(
        c_scale(Fraction(1, 2), M_third),
        c_add(
            c_scale(Fraction(1, 3), c_outer(e01_re, zeros4)),
            c_scale(Fraction(1, 2), M_cplx),
        ),
    )
    # Note: for M_nonproj, <0|M_nonproj|0> = diag(1/6 + 1/10, 1/3) = diag(4/15, 1/3) <= (1/3) I_W!
    # Also M_nonproj <= (1/2)I + (1/3)|0,1><0,1| + (1/2)I; check exact M <= I via LDL^T!
    # Wait: (1/2)M_third + (1/2)M_cplx <= I, adding (1/3)|0,1><0,1| on the orthogonal |0,1>
    # subspace (since both M_third and M_cplx annihilate |0,1>!) keeps M_nonproj <= I!
    return [
        ("M_pyth (real non-commuting projector, s=1/5)", M_pyth, Fraction(1, 5), True),
        ("M_cplx (Q(i) non-commuting projector, s=1/5)", M_cplx, Fraction(1, 5), True),
        ("M_third (real non-commuting projector, s=1/3)", M_third, Fraction(1, 3), True),
        ("M_nonproj (Q(i) non-projective POVM, s=1/3)", M_nonproj, Fraction(1, 3), False),
    ]


def suite_2_register_lifetime_factorization():
    dA, dW = 2, 2
    psi0_re = [ONE, ZERO]
    psi0_im = [ZERO, ZERO]

    # Comprehensive tuples covering all 4 cases, interleaving, singletons, multi-collisions
    tuples_k2 = [(), (0,), (0, 0), (0, 1), (0, 1, 0), (0, 1, 0, 1), (0, 1, 1, 0), (1, 0, 1, 0, 1)]
    tuples_k3 = [(0, 1, 2), (0, 1, 0, 2, 1, 2), (0, 1, 2, 0, 1, 2), (2, 0, 1, 2, 0)]

    for name, M, s, is_proj in build_test_povms():
        # Certify 0 <= M <= I
        assert c_is_psd(M), f"{name}: M not PSD"
        assert c_is_psd(c_sub(c_eye(dA * dW), M)), f"{name}: I - M not PSD"
        # Certify M^2 <= M (and M^2 == M iff projector)
        M2 = c_mul(M, M)
        assert c_is_psd(c_sub(M, M2))
        if is_proj:
            assert c_eq(M2, M)
        else:
            assert not c_eq(M2, M)
        # Certify non-commutativity of M^(0) and M^(1)
        M0 = c_apply_M_on_slot(M, 0, 2, dA, dW)
        M1 = c_apply_M_on_slot(M, 1, 2, dA, dW)
        assert not c_eq(c_mul(M0, M1), c_mul(M1, M0)), f"{name}: unexpectedly commutes!"
        # Certify Q <= s I_W
        Q, _, _ = c_reduce_psi(M, psi0_re, psi0_im, dA, dW)
        assert c_is_psd(c_sub(c_scale(s, c_eye(dW)), Q))

        for k, tlist in [(2, tuples_k2), (3, tuples_k3)]:
            for T in tlist:
                E_dir = compute_E_T_direct(M, T, psi0_re, psi0_im, k, dA, dW)
                E_fac = compute_E_T_factorized(M, T, psi0_re, psi0_im, dA, dW, s)
                assert c_eq(E_dir, E_fac), f"Factorization mismatch on {name}, T={T}"
                d_cnt = len(set(T))
                assert c_norm_sq_le(E_dir, (s * s) ** d_cnt), f"Norm bound failed on {name}, T={T}"

    # Also test exact mixed-state purification reduction!
    # Mixed state rho = (9/25)|0><0| + (16/25)|1><1| on C^2_A, purified by
    # |psi_rho> = (3/5)|0,0> + (4/5)|1,1> in C^2_A x C^2_E (dim 4).
    # Build POVM M_mix on A x W where <0|M|0> = (1/5) I_W, <1|M|1> = (2/5) I_W (with off-diag),
    # Wait: use M_pyth rescaled by 1/2 so Tr_A(M (rho x I_W)) <= s_mix I_W!
    # Check for M_pyth: <0|M_pyth|0> = diag(1/5, 0), <1|M_pyth|1> <= I_W,
    # so for M_half = (1/2) M_pyth, Q_mix = (9/25)*diag(1/10, 0) + (16/25)*(1/2)<1|M_pyth|1> <= (1/2) I_W.
    M_pyth = build_test_povms()[0][1]
    M_half = c_scale(Fraction(1, 2), M_pyth)
    # Build M_tilde = M_half x I_E acting on (A x E) x W = dim 8:
    # Basis ordering (a, e, w): M_tilde_{(a1,e1,w1),(a2,e2,w2)} = delta_{e1,e2} M_half_{(a1,w1),(a2,w2)}
    dAE = 4
    Mt_re = mat_zero(dAE * dW, dAE * dW)
    Mt_im = mat_zero(dAE * dW, dAE * dW)
    for a1 in range(2):
        for a2 in range(2):
            for e in range(2):
                for w1 in range(2):
                    for w2 in range(2):
                        r_idx = (a1 * 2 + e) * 2 + w1
                        c_idx = (a2 * 2 + e) * 2 + w2
                        Mt_re[r_idx][c_idx] = M_half[0][a1 * 2 + w1][a2 * 2 + w2]
                        Mt_im[r_idx][c_idx] = M_half[1][a1 * 2 + w1][a2 * 2 + w2]
    M_tilde = (Mt_re, Mt_im)
    psi_mix_re = [Fraction(3, 5), ZERO, ZERO, Fraction(4, 5)]
    psi_mix_im = [ZERO, ZERO, ZERO, ZERO]
    # Verify Q_tilde == Tr_A(M_half (rho x I_W))
    Q_tilde, _, _ = c_reduce_psi(M_tilde, psi_mix_re, psi_mix_im, dAE, dW)
    Q0_h, _, _ = c_reduce_psi(M_half, [ONE, ZERO], [ZERO, ZERO], 2, 2)
    Q1_h, _, _ = c_reduce_psi(M_half, [ZERO, ONE], [ZERO, ZERO], 2, 2)
    Q_mix_direct = c_add(c_scale(Fraction(9, 25), Q0_h), c_scale(Fraction(16, 25), Q1_h))
    assert c_eq(Q_tilde, Q_mix_direct)
    s_mix = Fraction(1, 2)
    assert c_is_psd(c_sub(c_scale(s_mix, c_eye(dW)), Q_tilde))
    for T in [(), (0,), (0, 1), (0, 1, 0), (0, 1, 0, 1)]:
        E_dir = compute_E_T_direct(M_tilde, T, psi_mix_re, psi_mix_im, 2, dAE, dW)
        E_fac = compute_E_T_factorized(M_tilde, T, psi_mix_re, psi_mix_im, dAE, dW, s_mix)
        assert c_eq(E_dir, E_fac)
        assert c_norm_sq_le(E_dir, (s_mix * s_mix) ** len(set(T)))

    print("Suite 2 (Exact register-lifetime factorization & ||E_T|| <= s^|D(T)| on real/Q(i)/mixed): PASS")


# =============================================================================
# Suite 3: Exact Multinomial Generating Function & Chernoff Optimum Identity
# =============================================================================

def suite_3_multinomial_and_chernoff():
    # Verify sum_{T in [k]^m} s^{|D(T)|} == sum_{j=0}^k C(k, j) (1-s)^{k-j} s^j j^m
    # (= m! [alpha^m] (1 - s + s e^alpha)^k) by exhaustive enumeration!
    for s in [ZERO, Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)]:
        for k in range(1, 5):
            for m in range(0, 6):
                # Exhaustive enumeration of [k]^m
                total = ZERO
                num_tuples = k ** m
                for code in range(num_tuples):
                    seen = set()
                    x = code
                    for _ in range(m):
                        seen.add(x % k)
                        x //= k
                    d = len(seen)
                    total += ONE if d == 0 else (s ** d)
                # Closed-form Taylor coefficient m! [alpha^m] (1 - s + s e^alpha)^k
                closed = ZERO
                for j in range(0, k + 1):
                    coeff = Fraction(math.comb(k, j)) * ((ONE - s) ** (k - j)) * (s ** j)
                    j_pow = ONE if m == 0 else Fraction(j ** m)
                    closed += coeff * j_pow
                assert total == closed, f"Mismatch at s={s}, k={k}, m={m}"

    # Verify algebraic simplification of e^{-alpha* theta} (1 - s + s e^{alpha*})
    # at e^{alpha*} = theta(1-s)/(s(1-theta)):
    # Since theta may have denominator q, raise to integer power q and verify exact identity!
    for s, th in [
        (Fraction(1, 3), Fraction(1, 2)),
        (Fraction(1, 5), Fraction(1, 2)),
        (Fraction(1, 6), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(2, 3)),
        (Fraction(1, 5), Fraction(3, 4)),
    ]:
        assert ZERO < s < th < ONE
        # e^{alpha*} = (th * (1 - s)) / (s * (1 - th))
        num_ea = th * (ONE - s)
        den_ea = s * (ONE - th)
        e_alpha = num_ea * Fraction(den_ea.denominator, den_ea.numerator)
        assert e_alpha > ONE
        mgf = ONE - s + s * e_alpha
        # Verify mgf == (1 - s) / (1 - th)
        den_1mth = ONE - th
        expected_mgf = (ONE - s) * Fraction(den_1mth.denominator, den_1mth.numerator)
        assert mgf == expected_mgf
        # Verify (e^{-alpha* th} * mgf)^q == (s/th)^p * ((1-s)/(1-th))^{q-p} where th = p/q
        p, q = th.numerator, th.denominator
        lhs_pow_q = (Fraction(e_alpha.denominator, e_alpha.numerator) ** p) * (mgf ** q)
        s_over_th = s * Fraction(th.denominator, th.numerator)
        rhs_pow_q = (s_over_th ** p) * (expected_mgf ** (q - p))
        assert lhs_pow_q == rhs_pow_q
        assert lhs_pow_q < ONE

    # Specific exact values used in PROOF.md:
    # (s=1/3, th=1/2): e^{-2 D(1/2 || 1/3)} = 8/9
    # (s=1/6, th=1/2): e^{-2 D(1/2 || 1/6)} = 5/9
    # (s=1/5, th=1/2): e^{-2 D(1/2 || 1/5)} = 16/25
    assert Fraction(2, 3) * Fraction(4, 3) == Fraction(8, 9)
    assert Fraction(1, 3) * Fraction(5, 3) == Fraction(5, 9)
    assert Fraction(2, 5) * Fraction(8, 5) == Fraction(16, 25)
    print("Suite 3 (Exact multinomial generating function & Chernoff optimum): PASS")


# =============================================================================
# Suite 4: Exact Operator-Level Verification of Theorem 1 (Moments & Exact P_{>=1/2})
# =============================================================================

def suite_4_theorem1_exact_operators():
    dA, dW = 2, 2
    psi0_re, psi0_im = [ONE, ZERO], [ZERO, ZERO]

    # Part A: Exact moment operator inequalities for ALL test POVMs at k=2, m=0..5
    # Verify (sum_{T in [k]^m} s^|D(T)|) I_W - <0^k| S_k^m |0^k> >= 0 via exact LDL^T!
    for name, M, s, _ in build_test_povms():
        M0 = c_apply_M_on_slot(M, 0, 2, dA, dW)
        M1 = c_apply_M_on_slot(M, 1, 2, dA, dW)
        S2 = c_add(M0, M1)
        # V = |0,0> x I_W (dim 8 x 2)
        V_re = mat_zero(8, 2)
        V_im = mat_zero(8, 2)
        V_re[0][0] = ONE
        V_re[1][1] = ONE
        V = (V_re, V_im)

        Sk_pow = c_eye(8)
        for m in range(6):
            red = c_mul(c_dag(V), c_mul(Sk_pow, V))
            # Exact combinatorial upper bound sum_{j=0}^2 C(2,j)(1-s)^{2-j} s^j j^m
            bnd = ZERO
            for j in range(3):
                j_pow = ONE if m == 0 else Fraction(j ** m)
                bnd += Fraction(math.comb(2, j)) * ((ONE - s) ** (2 - j)) * (s ** j) * j_pow
            assert c_is_psd(c_sub(c_scale(bnd, c_eye(dW)), red)), (
                f"Moment PSD bound failed for {name}, m={m}"
            )
            Sk_pow = c_mul(Sk_pow, S2)

    # Part B: Exact spectral projector P_{>= 1/2} over Q and Q(i) for M_pyth & M_cplx at k=2!
    # Distinct exact eigenvalues of M_bar_2 = (M^(0) + M^(1))/2 are {0, 21/50, 29/50, 1}!
    eigs = [ZERO, Fraction(21, 50), Fraction(29, 50), ONE]
    theta = Fraction(1, 2)
    s = Fraction(1, 5)
    chernoff_k2 = Fraction(16, 25)  # e^{-2 D(1/2 || 1/5)} = 16/25 exact!

    for idx in [0, 1]:  # M_pyth (real) and M_cplx (Q(i))
        name, M, s_check, _ = build_test_povms()[idx]
        assert s_check == s
        M0 = c_apply_M_on_slot(M, 0, 2, dA, dW)
        M1 = c_apply_M_on_slot(M, 1, 2, dA, dW)
        M_bar = c_scale(Fraction(1, 2), c_add(M0, M1))
        I8 = c_eye(8)

        # Verify minimal polynomial prod_{lam in eigs} (M_bar - lam I) == 0 exactly!
        minpoly = I8
        for lam in eigs:
            minpoly = c_mul(minpoly, c_sub(M_bar, c_scale(lam, I8)))
        assert c_eq(minpoly, c_zero(8, 8)), f"{name}: minimal polynomial failed"

        # Compute exact spectral projector P = 1(M_bar >= 1/2)
        P = lagrange_spectral_projector(M_bar, eigs, theta)
        ImP = c_sub(I8, P)
        # Certify P is exact orthogonal spectral projector of M_bar for [1/2, 1]
        assert c_eq(P, c_dag(P))
        assert c_eq(c_mul(P, P), P)
        assert c_eq(c_mul(M_bar, P), c_mul(P, M_bar))
        assert c_is_psd(c_mul(P, c_mul(c_sub(M_bar, c_scale(theta, I8)), P)))
        assert c_is_psd(c_mul(ImP, c_mul(c_sub(c_scale(theta, I8), M_bar), ImP)))

        # Certify Theorem 1 completeness operator inequality: theta*I + (1-theta)*P - M_bar >= 0
        assert c_is_psd(c_sub(c_add(c_scale(theta, I8), c_scale(ONE - theta, P)), M_bar))

        # Certify completeness explicitly on |1,1> x |phi> where Tr(M(|1><1| x |phi><phi|)) = 4/5:
        # For M_pyth: |phi> = (3, 4)/5 has <1,phi|M_pyth|1,phi> = 4/5 -> comp >= (4/5 - 1/2)/(1/2) = 3/5!
        # For M_cplx: |phi> = (3, 4i)/5 has <1,phi|M_cplx|1,phi> = 4/5 -> comp >= 3/5!
        phi_re = [Fraction(3, 5), Fraction(4, 5)] if idx == 0 else [Fraction(3, 5), ZERO]
        phi_im = [ZERO, ZERO] if idx == 0 else [ZERO, Fraction(4, 5)]
        # Build |1,1> x |phi> in C^8 (slots 6, 7)
        v_yes_re = [ZERO] * 6 + phi_re
        v_yes_im = [ZERO] * 6 + phi_im
        state_yes = c_outer(v_yes_re, v_yes_im)
        tr_mbar_re, tr_mbar_im = c_trace(c_mul(M_bar, state_yes))
        assert tr_mbar_re == Fraction(4, 5) and tr_mbar_im == ZERO
        tr_p_re, tr_p_im = c_trace(c_mul(P, state_yes))
        assert tr_p_im == ZERO and tr_p_re >= Fraction(3, 5)

        # Certify Theorem 1 soundness: (<0,0| x I_W) P (|0,0> x I_W) <= (16/25) I_W!
        P_block0 = (
            [[P[0][i][j] for j in range(2)] for i in range(2)],
            [[P[1][i][j] for j in range(2)] for i in range(2)],
        )
        assert c_is_psd(c_sub(c_scale(chernoff_k2, c_eye(2)), P_block0))

    print("Suite 4 (Exact Theorem 1 moment bounds & non-commuting Q(i) spectral projector): PASS")


# =============================================================================
# Suite 5: Exact Verification of Lemma 2 (One-Shot Spectral Witness Elimination)
# =============================================================================

def suite_5_lemma2_spectral_elimination():
    # Construct an explicit entangled, non-diagonal projector P on H_B (dim 4) x H_W (dim 2)
    # whose reduced operator R = (1/2) Tr_W(P) has exact rational eigenvalues and is NOT diagonal!
    # Let H_B = C^4 with orthogonal basis {b0, b1, b2, b3} rotated by Hadamard H_2 x I_2:
    #   |e0> = (1, 1, 0, 0)/sqrt(2), |e1> = (1, -1, 0, 0)/sqrt(2),
    #   |e2> = (0, 0, 1, 1)/sqrt(2), |e3> = (0, 0, 1, -1)/sqrt(2).
    # Define P on C^4_B x C^2_W (dim 8) as an entangled rank-3 projector:
    #   |p0> = |e0> x |0>,
    #   |p1> = |e0> x |1>,
    #   |p2> = (3/5)|e1> x |0> + (4/5)|e2> x |1>   (entangled across B and W!).
    # Wait: compute R = (1/2) Tr_W(P)!
    #   Tr_W(|p0><p0| + |p1><p1|) = 2 |e0><e0|
    #   Tr_W(|p2><p2|) = (9/25)|e1><e1| + (16/25)|e2><e2|
    #   So R = |e0><e0| + (9/50)|e1><e1| + (8/25)|e2><e2| + 0 |e3><e3|!
    # Distinct exact rational eigenvalues of R: {0, 9/50, 8/25, 1}!
    # And R is non-diagonal in the computational basis of H_B!
    dB, dW = 4, 2
    z8 = [ZERO] * 8
    # |p0> = (1,0, 1,0, 0,0, 0,0) / sqrt(2)
    p0_re = [ONE, ZERO, ONE, ZERO, ZERO, ZERO, ZERO, ZERO]
    # |p1> = (0,1, 0,1, 0,0, 0,0) / sqrt(2)
    p1_re = [ZERO, ONE, ZERO, ONE, ZERO, ZERO, ZERO, ZERO]
    # |p2> = (3/5)(1,0,-1,0,0,0,0,0)/sqrt(2) + (4/5)(0,0,0,0,0,1,0,1)/sqrt(2)
    #      = (3,0, -3,0, 0,4, 0,4) / sqrt(50)
    p2_re = [Fraction(3), ZERO, Fraction(-3), ZERO, ZERO, Fraction(4), ZERO, Fraction(4)]
    P = c_add(
        c_scale(Fraction(1, 2), c_add(c_outer(p0_re, z8), c_outer(p1_re, z8))),
        c_scale(Fraction(1, 50), c_outer(p2_re, z8)),
    )
    # Certify P is a rank-3 projector (0 <= P <= I, P^2 == P, Tr(P) == 3)
    assert c_is_psd(P) and c_is_psd(c_sub(c_eye(8), P))
    assert c_eq(c_mul(P, P), P)
    assert c_trace(P) == (Fraction(3), ZERO)

    # Compute R = (1/2) Tr_W(P)
    R = c_scale(Fraction(1, dW), c_partial_trace_W(P, dB, dW))
    eigs_R = [ZERO, Fraction(9, 50), Fraction(8, 25), ONE]
    I4 = c_eye(4)
    minpoly_R = I4
    for lam in eigs_R:
        minpoly_R = c_mul(minpoly_R, c_sub(R, c_scale(lam, I4)))
    assert c_eq(minpoly_R, c_zero(4, 4))

    # Choose threshold tau = 1/5 (between 9/50 = 0.18 and 8/25 = 0.32!)
    tau = Fraction(1, 5)
    Pi = lagrange_spectral_projector(R, eigs_R, tau)
    ImPi = c_sub(I4, Pi)
    assert c_eq(Pi, c_dag(Pi)) and c_eq(c_mul(Pi, Pi), Pi)
    assert c_eq(c_mul(R, Pi), c_mul(Pi, R))
    assert c_is_psd(c_sub(R, c_scale(tau, Pi)))
    assert c_is_psd(c_sub(c_scale(tau, ImPi), c_mul(ImPi, c_mul(R, ImPi))))

    # Test 1 (YES case with MIXED state omega on H_B & exact purification in H_F x H_B!):
    # Let |Psi> = (3/5)|0>_F x |u_0>_B + (4/5)|1>_F x |u_1>_B where:
    #   |u_0> = (1, 0, 0, 0) = (|e0> + |e1>)/sqrt(2),
    #   |u_1> = (0, 0, 1, 0) = (|e2> + |e3>)/sqrt(2).
    # Then omega = (9/25)|0><0| + (16/25)|2><2| (mixed state!).
    # Witness |phi> = |1>_W:
    #   Tr(P (omega x |1><1|)) = (9/25)(1/2) + (16/25)(16/50) = 9/50 + 128/625 = 481/1250 = 0.3848!
    #Wait: check if eta >= dW * tau = 2/5 = 0.4! Let's take |Psi> = (4/5)|0>_F x |0>_B + (3/5)|1>_F x |2>_B:
    #   eta = (16/25)(1/2) + (9/25)(16/50) = 8/25 + 72/625 = 272/625 = 0.4352 > 2/5 = 0.4!
    omega_yes = c_add(
        c_scale(Fraction(16, 25), c_outer([ONE, ZERO, ZERO, ZERO], [ZERO] * 4)),
        c_scale(Fraction(9, 25), c_outer([ZERO, ZERO, ONE, ZERO], [ZERO] * 4)),
    )
    phi_yes = c_outer([ZERO, ONE], [ZERO, ZERO])
    eta_re, eta_im = c_trace(c_mul(P, c_kron(omega_yes, phi_yes)))
    assert eta_im == ZERO and eta_re == Fraction(272, 625)
    assert tau * dW <= eta_re  # 2/5 = 250/625 <= 272/625

    p_yes_re, p_yes_im = c_trace(c_mul(Pi, omega_yes))
    assert p_yes_im == ZERO
    # Verify exact Lemma 2 completeness: sqrt(p_yes) + sqrt(dW * tau) >= sqrt(eta)
    # Equivalent exact rational check (since p_yes >= 0, dW*tau >= 0, eta >= 0):
    # either p_yes + dW*tau >= eta, OR (eta - p_yes - dW*tau)^2 <= 4 * p_yes * (dW * tau)!
    dw_tau = Fraction(dW) * tau
    if p_yes_re + dw_tau < eta_re:
        lhs = (eta_re - p_yes_re - dw_tau) ** 2
        rhs = Fraction(4) * p_yes_re * dw_tau
        assert lhs <= rhs
    # Also directly verify the purification inequality on |Psi_-> in H_F (dim 2) x H_B (dim 4) x H_W (dim 2):
    # |Psi> = (4/5)|0>_F|0>_B + (3/5)|1>_F|2>_B (dim 8 vector)
    psi_F_re = [Fraction(4, 5), ZERO, ZERO, ZERO, ZERO, ZERO, Fraction(3, 5), ZERO]
    psi_F_im = [ZERO] * 8
    I2_ImPi = c_kron(c_eye(2), ImPi)
    # |Psi_-> = (I_F x (I - Pi)) |Psi>
    psi_col = ([[x] for x in psi_F_re], [[x] for x in psi_F_im])
    psi_minus_col = c_mul(I2_ImPi, psi_col)
    psi_minus_re = [row[0] for row in psi_minus_col[0]]
    psi_minus_im = [row[0] for row in psi_minus_col[1]]
    psi_minus_dm = c_outer(psi_minus_re, psi_minus_im)
    # Check <Psi_-, phi | (I_F x P) | Psi_-, phi> <= dW * <Psi_- | (I_F x R) | Psi_-> <= dW * tau
    lhs_pur, _ = c_trace(c_mul(c_kron(c_eye(2), P), c_kron(psi_minus_dm, phi_yes)))
    mid_pur, _ = c_trace(c_mul(c_kron(c_eye(2), R), psi_minus_dm))
    mid_pur *= Fraction(dW)
    assert ZERO <= lhs_pur <= mid_pur <= dw_tau

    # Test 2 (NO case with mixed state omega_no = (1/2)|e1><e1| + (1/2)|e3><e3|):
    # On |e1>, <e1|P|e1> = diag(9/25, 0) <= (9/25) I_W; on |e3>, <e3|P|e3> = 0.
    # So for ALL sigma, Tr(P (omega_no x sigma)) <= (9/50) = eps!
    e1_re = [ONE, -ONE, ZERO, ZERO]
    e3_re = [ZERO, ZERO, ONE, -ONE]
    omega_no = c_add(
        c_scale(Fraction(1, 4), c_outer(e1_re, [ZERO] * 4)),
        c_scale(Fraction(1, 4), c_outer(e3_re, [ZERO] * 4)),
    )
    assert c_trace(omega_no) == (ONE, ZERO)
    eps = Fraction(9, 50)
    # Verify exact soundness hypothesis Tr_B(P (omega_no x I_W)) <= eps I_W
    # Compute Q_no = Tr_B(P (omega_no x I_W)) = sum_{b1,b2} omega_no[b2,b1] P_{b1,*,b2,*}
    Q_no_re, Q_no_im = mat_zero(2, 2), mat_zero(2, 2)
    for w1 in range(2):
        for w2 in range(2):
            sr, si = ZERO, ZERO
            for b1 in range(4):
                for b2 in range(4):
                    # P_{(b1,w1),(b2,w2)} * omega_no_{b2,b1}
                    pr, pi = P[0][b1 * 2 + w1][b2 * 2 + w2], P[1][b1 * 2 + w1][b2 * 2 + w2]
                    or_, oi = omega_no[0][b2][b1], omega_no[1][b2][b1]
                    sr += pr * or_ - pi * oi
                    si += pr * oi + pi * or_
            Q_no_re[w1][w2] = sr
            Q_no_im[w1][w2] = si
    assert c_is_psd(c_sub(c_scale(eps, c_eye(2)), (Q_no_re, Q_no_im)))
    # Check Lemma 2 soundness: Tr(Pi omega_no) <= eps / tau
    p_no_re, p_no_im = c_trace(c_mul(Pi, omega_no))
    assert p_no_im == ZERO and p_no_re <= eps * Fraction(tau.denominator, tau.numerator)

    print("Suite 5 (Exact Lemma 2 spectral witness elimination on entangled P & mixed omega): PASS")


# =============================================================================
# Suite 6: Exact Constants for Corollary 1, Theorem 2, Lemma 3, and Theorem 3
# =============================================================================

def suite_6_constants_and_inequalities():
    # --- Corollary 1 (Tightened Lemma \ref{doubleamp}) ---
    p_bin9 = sum(
        (Fraction(math.comb(9, j)) * (Fraction(1, 3) ** j) * (Fraction(2, 3) ** (9 - j))
         for j in range(5, 10)),
        ZERO,
    )
    assert p_bin9 == Fraction(2851, 19683)
    assert p_bin9 < Fraction(1, 6)
    c1 = ONE - p_bin9
    assert c1 == Fraction(16832, 19683) and c1 > Fraction(5, 6)
    comp_cor1 = Fraction(2) * c1 - ONE
    assert comp_cor1 == Fraction(13981, 19683) and comp_cor1 > Fraction(2, 3)
    assert (Fraction(5, 9) ** 3) == Fraction(125, 729)
    assert Fraction(125, 729) < Fraction(1, 5)

    # --- Theorem 2 (Optimal De-Merlinization constants) ---
    assert (Fraction(8, 9) ** 6) == Fraction(262144, 531441)
    assert Fraction(262144, 531441) < Fraction(1, 2)
    for w in range(0, 51):
        k = 12 * (w + 10)
        # Check exact soundness bound 12 * 2^w * (8/9)^(k/2) < 3/256
        eps = Fraction(8, 9) ** (6 * (w + 10))
        pi_no_bnd = Fraction(12 * (2 ** w)) * eps
        assert pi_no_bnd < Fraction(3, 256), f"Failed at w={w}"
        assert 156 * (w + 10) <= 1560 * (w + 1)

    # Logical-OR of 13 independent copies:
    comp_13 = ONE - (Fraction(11, 12) ** 13)
    assert comp_13 > Fraction(2, 3)
    assert 3 * (11 ** 13) == 103568136431793 < 106993205379072 == (12 ** 13)
    sound_13_exact = ONE - ((ONE - Fraction(3, 256)) ** 13)
    sound_13_union = Fraction(13) * Fraction(3, 256)
    assert sound_13_exact < sound_13_union == Fraction(39, 256) < Fraction(1, 3)

    # --- Lemma 3 (Binary Pinsker derivative identity on rational grid) ---
    for num_u in range(0, 11):
        u = Fraction(num_u, 10)
        for num_v in range(1, 10):
            v = Fraction(num_v, 10)
            # g'(v) = -u/v + (1-u)/(1-v) + 4(u - v) == (v - u)(1 - 2v)^2 / (v(1 - v))
            inv_v = Fraction(v.denominator, v.numerator)
            omv = ONE - v
            inv_omv = Fraction(omv.denominator, omv.numerator)
            lhs = -u * inv_v + (ONE - u) * inv_omv + Fraction(4) * (u - v)
            rhs = (v - u) * ((ONE - Fraction(2) * v) ** 2) * inv_v * inv_omv
            assert lhs == rhs
            if v < u:
                assert lhs <= ZERO
            elif v > u:
                assert lhs >= ZERO
            else:
                assert lhs == ZERO

    # --- Theorem 3 (Direct Holevo + Telescoping + Pinsker constants) ---
    # Exact 4-term Taylor lower bound for e^{7/10} > 2 => ln 2 < 7/10
    e_7_10_lb = sum(
        (Fraction(7, 10) ** n) * Fraction(1, math.factorial(n))
        for n in range(4)
    )
    assert e_7_10_lb == Fraction(12013, 6000) and e_7_10_lb > Fraction(2)

    p1 = Fraction(1, 12)
    p0 = Fraction(3, 256)
    gap = p1 - p0
    assert gap == Fraction(55, 768)
    mi_lb = (gap ** 2) * Fraction(5, 7)
    assert mi_lb == Fraction(15125, 4128768)
    c_w10 = mi_lb * Fraction(1, 12)
    assert c_w10 == Fraction(15125, 49545216) and c_w10 > Fraction(1, 3276)
    c_w1 = c_w10 * Fraction(1, 10)
    assert c_w1 == Fraction(3025, 99090432) and c_w1 > Fraction(1, 32758)

    # Exact algebraic check of telescoping sum T_0 - T_N = sum_{i=1}^N (T_{i-1} - T_i)
    # on arbitrary rational table S(y) for N = 1..5
    for N in range(1, 6):
        # Deterministic synthetic rational entropy table S[length][prefix_int]
        S = {}
        for j in range(0, N + 1):
            S[j] = [Fraction((j + 1) * (y + 3), 7 * (j + 2)) for y in range(2 ** j)]
        T_0 = S[0][0]
        T_N = sum(S[N], ZERO) * Fraction(1, 2 ** N)
        tele_sum = ZERO
        for i in range(1, N + 1):
            inv_2im1 = Fraction(1, 2 ** (i - 1))
            for y in range(2 ** (i - 1)):
                chi_iy = S[i - 1][y] - Fraction(1, 2) * (S[i][2 * y] + S[i][2 * y + 1])
                tele_sum += inv_2im1 * chi_iy
        assert tele_sum == T_0 - T_N

    print("Suite 6 (Exact constants for Corollary 1, Theorem 2, Lemma 3, Theorem 3): PASS")


# =============================================================================
# Suite 7: Exact End-to-End Classical/Quantum (a, w) RAC Protocol Sanity Check
# =============================================================================

def suite_7_toy_rac_protocol():
    """Verify Aaronson's Theorem 4 classical (a, w) RAC construction on N=4, w=2:
    Split X = (x0, x1, x2, x3) into 2 blocks Y0=(x0,x1), Y1=(x2,x3) of length w=2.
    Encode each 2-bit block with the [3, 2, 2] parity-check code g(b0,b1) = (b0, b1, b0^b1),
    Wait: for distance >= 2/3 of length, use the 1st-order Reed-Muller / Hadamard code
    (3 nonzero linear functionals on F_2^2): g(b0,b1) = (b0, b1, b0^b1) has minimum
    weight 2 out of 3, so any two distinct Y != Y' disagree on EXACTLY 2/3 of positions!
    Alice sends (k in {0,1,2} uniform, g(Y0)_k, g(Y1)_k) -> 3*4 = 12 classical messages
    (a = 4 qubits/bits, w = 2 witness bits). Completeness = 1, Soundness = 1/3 EXACTLY!
    """
    def hadamard_code(b0: int, b1: int):
        return (b0, b1, b0 ^ b1)

    # Check exact pairwise distance of hadamard_code on {0,1}^2
    codewords = {
        (b0, b1): hadamard_code(b0, b1)
        for b0 in (0, 1)
        for b1 in (0, 1)
    }
    for y1, cw1 in codewords.items():
        for y2, cw2 in codewords.items():
            if y1 != y2:
                agreements = sum(1 for a, b in zip(cw1, cw2) if a == b)
                assert agreements == 1  # soundness = 1/3 exact!

    # Check completeness = 1 and soundness = 1/3 for all 16 strings X in {0,1}^4 and all i in {0,1,2,3}
    for x_int in range(16):
        X = [(x_int >> b) & 1 for b in range(4)]
        Y0 = (X[0], X[1])
        Y1 = (X[2], X[3])
        c0 = codewords[Y0]
        c1 = codewords[Y1]
        # Alice's message distribution: uniform over k in {0,1,2} of (k, c0[k], c1[k])
        for i in range(4):
            blk = i // 2
            pos_in_blk = i % 2
            max_acc = ZERO
            for w_int in range(4):
                W = (w_int & 1, (w_int >> 1) & 1)
                # Bob checks W[pos_in_blk] == 1 AND codewords[W][k] == (c0[k] if blk==0 else c1[k])
                if W[pos_in_blk] == 0:
                    acc = ZERO
                else:
                    target_cw = c0 if blk == 0 else c1
                    matches = sum(1 for k in range(3) if codewords[W][k] == target_cw[k])
                    acc = Fraction(matches, 3)
                if acc > max_acc:
                    max_acc = acc
            if X[i] == 1:
                assert max_acc == ONE
            else:
                assert max_acc == Fraction(1, 3)

    # Sanity check against Theorem 3 bound: a = 4 (ceil(log2(12))), w = 2, N = 4 -> a(w+1) = 12 > 4/32758!
    assert Fraction(4 * (2 + 1)) > Fraction(4, 32758)
    print("Suite 7 (Exact N=4, w=2 RAC protocol completeness=1, soundness=1/3 sanity check): PASS")


def main():
    suite_1_psd_certifier()
    suite_2_register_lifetime_factorization()
    suite_3_multinomial_and_chernoff()
    suite_4_theorem1_exact_operators()
    suite_5_lemma2_spectral_elimination()
    suite_6_constants_and_inequalities()
    suite_7_toy_rac_protocol()
    print("ALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
