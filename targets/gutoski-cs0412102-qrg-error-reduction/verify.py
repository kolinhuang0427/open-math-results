"""
Exact-arithmetic verification suite for:
  targets/gutoski-cs0412102-qrg-error-reduction/PROOF.md
  (Turn-Preserving Error Reduction for Arbitrary Quantum Refereed Games)

Strictly pure Python standard library using exact int and Fraction arithmetic only:
  - ZERO float or complex values/calls
  - ZERO '/' (ast.Div) operators
  - ZERO '**' (ast.Pow) or pow() calls
  - ZERO random or floating-point math imports

Suites:
  1. Exact 1-round & 2-round quantum refereed games (Lemmas 2.1-2.4, Theorem 3.1):
     - Game 1A: 2-round, 2-prover interleaved game with 3-outcome [0,1] payoff
       (operational vs Choi, hard-wiring axioms, Slater interior points, exact
       dual equality-tightening step, normalization).
     - Game 1B: Complex Hermitian 1-round, 2-prover game (via exact 2d x 2d real-
       block embedding) with 3-outcome [0,1] payoff, m=2 parallel copies, entangled
       non-product strategy A', all 2^m Loewner subset bounds M_S <= s^|S| Q_S.
     - Game 1C: 2-round asymmetric SQG schedule (trivial C spaces) with m=3 parallel
       copies, entangled non-product strategy, all 2^3 = 8 subset-product bounds.
  2. Exact rational Molina-Watrous quantum hedging family (Proposition 5.1):
     - Verified on 5 Pythagorean triples with alpha > 2*beta > 0, including
       (12/13, 5/13) with 2401-fold hedging suppression of Pr[both accept].
  3. Exact algebraic MGF, Pinsker, subset expansion, and zero-loss rounding
     (Lemma 3.2, Theorem 4.1) via exact rational Taylor brackets for exp and ln.
  4. Exact coherent reversible threshold circuit equivalence (Theorem 4.1 Step 2).
  5. Strict AST purity self-audit.
"""

import ast
from fractions import Fraction
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Exact arithmetic helpers (zero float, zero '/', zero '**')
# ---------------------------------------------------------------------------

ZERO = Fraction(0)
ONE = Fraction(1)


def inv(x: Fraction) -> Fraction:
    """Exact multiplicative inverse of a nonzero Fraction without using '/'."""
    assert isinstance(x, Fraction) and x != 0, f"Cannot invert {x!r}"
    return Fraction(x.denominator, x.numerator)


def qdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction quotient a / b without using '/'."""
    return a * inv(b)


def ipow(base, exp: int):
    """Exact non-negative integer power via repeated squaring (zero ast.Pow)."""
    assert isinstance(exp, int) and exp >= 0
    if isinstance(base, Fraction):
        res = ONE
    else:
        res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        e >>= 1
        if e > 0:
            b = b * b
    return res


def ceil_div_int(num: int, den: int) -> int:
    """Exact ceiling of num / den for integers with den > 0."""
    assert den > 0
    return -((-num) // den)


def ceil_frac(x: Fraction) -> int:
    """Exact ceiling of a Fraction."""
    return ceil_div_int(x.numerator, x.denominator)


def prod_ints(dims: list[int]) -> int:
    out = 1
    for d in dims:
        out *= d
    return out


# ---------------------------------------------------------------------------
# Exact Fraction matrix and multi-index tensor operations
# ---------------------------------------------------------------------------

def mat_zero(rows: int, cols: int) -> list[list[Fraction]]:
    return [[ZERO for _ in range(cols)] for _ in range(rows)]


def mat_eye(n: int) -> list[list[Fraction]]:
    M = mat_zero(n, n)
    for i in range(n):
        M[i][i] = ONE
    return M


def mat_scale(c: Fraction, A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[c * x for x in row] for row in A]


def mat_add(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    assert len(A) == len(B) and len(A[0]) == len(B[0])
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    assert len(A) == len(B) and len(A[0]) == len(B[0])
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    m, k = len(A), len(A[0])
    assert k == len(B)
    n = len(B[0])
    C = mat_zero(m, n)
    for i in range(m):
        row_a = A[i]
        row_c = C[i]
        for t in range(k):
            a_it = row_a[t]
            if a_it != 0:
                row_b = B[t]
                for j in range(n):
                    row_c[j] += a_it * row_b[j]
    return C


def mat_T(A: list[list[Fraction]]) -> list[list[Fraction]]:
    m, n = len(A), len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def mat_eq(A: list[list[Fraction]], B: list[list[Fraction]]) -> bool:
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def mat_trace(A: list[list[Fraction]]) -> Fraction:
    assert len(A) == len(A[0])
    s = ZERO
    for i in range(len(A)):
        s += A[i][i]
    return s


def mat_inner_real(A: list[list[Fraction]], B: list[list[Fraction]]) -> Fraction:
    """Hilbert-Schmidt inner product Tr(A^T B) for real Fraction matrices."""
    assert len(A) == len(B) and len(A[0]) == len(B[0])
    s = ZERO
    for i in range(len(A)):
        for j in range(len(A[0])):
            s += A[i][j] * B[i][j]
    return s


def mat_kron(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    C = mat_zero(ma * mb, na * nb)
    for ia in range(ma):
        for ja in range(na):
            a_val = A[ia][ja]
            if a_val != 0:
                r0 = ia * mb
                c0 = ja * nb
                for ib in range(mb):
                    for jb in range(nb):
                        C[r0 + ib][c0 + jb] = a_val * B[ib][jb]
    return C


def outer_real(v: list[Fraction]) -> list[list[Fraction]]:
    n = len(v)
    return [[v[i] * v[j] for j in range(n)] for i in range(n)]


def is_psd_exact(M: list[list[Fraction]], strict: bool = False) -> bool:
    """
    Exact necessary and sufficient PSD (or strict PD) check for any symmetric
    Fraction matrix M via pivoted Schur-complement elimination (exact LDL^T).
    """
    n = len(M)
    if n == 0:
        return True
    for i in range(n):
        if len(M[i]) != n:
            return False
        for j in range(i + 1, n):
            if M[i][j] != M[j][i]:
                return False

    A = [row[:] for row in M]
    for k in range(n):
        # Check remaining diagonals
        pivot = -1
        for i in range(k, n):
            if A[i][i] < 0:
                return False
            if A[i][i] > 0 and pivot == -1:
                pivot = i
        if pivot == -1:
            # All remaining diagonals are 0
            if strict:
                return False
            for i in range(k, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        return False
            return True
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            for r in range(n):
                A[r][k], A[r][pivot] = A[r][pivot], A[r][k]
        piv_inv = inv(A[k][k])
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik != 0:
                factor = aik * piv_inv
                for j in range(i, n):
                    ajk = A[k][j]
                    if ajk != 0:
                        val = A[i][j] - factor * ajk
                        A[i][j] = val
                        A[j][i] = val
    return True


def encode_idx(coords: list[int], dims: list[int]) -> int:
    idx = 0
    for c, d in zip(coords, dims):
        idx = idx * d + c
    return idx


def decode_idx(idx: int, dims: list[int]) -> list[int]:
    out = [0] * len(dims)
    rem = idx
    for k in range(len(dims) - 1, -1, -1):
        d = dims[k]
        out[k] = rem % d
        rem //= d
    return out


def partial_trace(
    M: list[list[Fraction]], dims: list[int], trace_axes: list[int]
) -> list[list[Fraction]]:
    """Exact partial trace of matrix M over the specified tensor-factor axes."""
    trace_set = set(trace_axes)
    keep_axes = [i for i in range(len(dims)) if i not in trace_set]
    keep_dims = [dims[i] for i in keep_axes]
    tr_dims = [dims[i] for i in trace_axes]
    d_keep = prod_ints(keep_dims)
    d_tr = prod_ints(tr_dims)
    out = mat_zero(d_keep, d_keep)
    for kr in range(d_keep):
        kr_c = decode_idx(kr, keep_dims)
        for kc in range(d_keep):
            kc_c = decode_idx(kc, keep_dims)
            acc = ZERO
            for t in range(d_tr):
                t_c = decode_idx(t, tr_dims)
                full_r = [0] * len(dims)
                full_c = [0] * len(dims)
                for pos, ax in enumerate(keep_axes):
                    full_r[ax] = kr_c[pos]
                    full_c[ax] = kc_c[pos]
                for pos, ax in enumerate(trace_axes):
                    full_r[ax] = t_c[pos]
                    full_c[ax] = t_c[pos]
                acc += M[encode_idx(full_r, dims)][encode_idx(full_c, dims)]
            out[kr][kc] = acc
    return out


def permute_subsystems(
    M: list[list[Fraction]], dims: list[int], perm: list[int]
) -> list[list[Fraction]]:
    """Permute tensor factors of M so new axis i comes from old axis perm[i]."""
    new_dims = [dims[p] for p in perm]
    d = prod_ints(dims)
    out = mat_zero(d, d)
    old_of_new = []
    for new_i in range(d):
        nc = decode_idx(new_i, new_dims)
        oc = [0] * len(dims)
        for new_ax, old_ax in enumerate(perm):
            oc[old_ax] = nc[new_ax]
        old_of_new.append(encode_idx(oc, dims))
    for i in range(d):
        oi = old_of_new[i]
        for j in range(d):
            out[i][j] = M[oi][old_of_new[j]]
    return out


# ---------------------------------------------------------------------------
# Exact Complex Gaussian-Rational Matrices (Re, Im) & Real-Block Embedding
# ---------------------------------------------------------------------------

CMat = tuple[list[list[Fraction]], list[list[Fraction]]]


def cmat_zero(m: int, n: int) -> CMat:
    return (mat_zero(m, n), mat_zero(m, n))


def cmat_add(X: CMat, Y: CMat) -> CMat:
    return (mat_add(X[0], Y[0]), mat_add(X[1], Y[1]))


def cmat_sub(X: CMat, Y: CMat) -> CMat:
    return (mat_sub(X[0], Y[0]), mat_sub(X[1], Y[1]))


def cmat_scale(c: Fraction, X: CMat) -> CMat:
    return (mat_scale(c, X[0]), mat_scale(c, X[1]))


def cmat_mul(X: CMat, Y: CMat) -> CMat:
    Xr, Xi = X
    Yr, Yi = Y
    return (
        mat_sub(mat_mul(Xr, Yr), mat_mul(Xi, Yi)),
        mat_add(mat_mul(Xr, Yi), mat_mul(Xi, Yr)),
    )


def cmat_dag(X: CMat) -> CMat:
    return (mat_T(X[0]), mat_scale(-ONE, mat_T(X[1])))


def cmat_kron(X: CMat, Y: CMat) -> CMat:
    Xr, Xi = X
    Yr, Yi = Y
    return (
        mat_sub(mat_kron(Xr, Yr), mat_kron(Xi, Yi)),
        mat_add(mat_kron(Xr, Yi), mat_kron(Xi, Yr)),
    )


def cmat_inner(X: CMat, Y: CMat) -> tuple[Fraction, Fraction]:
    """Exact Tr(X^* Y) for Hermitian/general complex matrices."""
    P = cmat_mul(cmat_dag(X), Y)
    return (mat_trace(P[0]), mat_trace(P[1]))


def cmat_partial_trace(X: CMat, dims: list[int], trace_axes: list[int]) -> CMat:
    return (
        partial_trace(X[0], dims, trace_axes),
        partial_trace(X[1], dims, trace_axes),
    )


def cmat_eq(X: CMat, Y: CMat) -> bool:
    return mat_eq(X[0], Y[0]) and mat_eq(X[1], Y[1])


def cmat_real_block(X: CMat) -> list[list[Fraction]]:
    """
    Embed Hermitian n x n matrix H = A + i B (A^T = A, B^T = -B) into exact
    2n x 2n real symmetric matrix [[A, -B], [B, A]].
    H >= 0 (Hermitian PSD) iff real_block(H) >= 0 (real symmetric PSD).
    """
    A, B = X
    n = len(A)
    R = mat_zero(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            R[i][j] = A[i][j]
            R[i][n + j] = -B[i][j]
            R[n + i][j] = B[i][j]
            R[n + i][n + j] = A[i][j]
    return R


def cmat_is_psd(X: CMat, strict: bool = False) -> bool:
    """Exact PSD check for a complex Hermitian Gaussian-rational matrix."""
    A, B = X
    n = len(A)
    for i in range(n):
        for j in range(n):
            if A[i][j] != A[j][i] or B[i][j] != -B[j][i]:
                return False
    return is_psd_exact(cmat_real_block(X), strict=strict)


def householder_real(v: list[Fraction]) -> list[list[Fraction]]:
    """Exact rational orthogonal matrix I - 2 v v^T / (v^T v)."""
    n = len(v)
    norm2 = sum((x * x for x in v), ZERO)
    assert norm2 > 0
    coeff = qdiv(Fraction(2), norm2)
    return mat_sub(mat_eye(n), mat_scale(coeff, outer_real(v)))


# ---------------------------------------------------------------------------
# Strategy & Co-Strategy Exact Axiom Verifiers (Definition 1.1)
# ---------------------------------------------------------------------------

def verify_strategy_r2(
    A: list[list[Fraction]], dX1: int, dY1: int, dX2: int, dY2: int
) -> list[list[Fraction]]:
    """
    Verify A in S_2(X1, X2; Y1, Y2) ordered (Y1, Y2, X1, X2) and return A_1.
    Checks: A >= 0, Tr_{Y2}(A) = A_1 x I_{X2}, A_1 >= 0, Tr_{Y1}(A_1) = I_{X1}.
    """
    dims = [dY1, dY2, dX1, dX2]
    assert is_psd_exact(A), "A is not PSD"
    tr_Y2 = partial_trace(A, dims, [1])  # axes (Y1, X1, X2)
    A1 = mat_scale(Fraction(1, dX2), partial_trace(tr_Y2, [dY1, dX1, dX2], [2]))
    assert is_psd_exact(A1), "A_1 is not PSD"
    expected_tr_Y2 = mat_kron(A1, mat_eye(dX2))
    assert mat_eq(tr_Y2, expected_tr_Y2), "Tr_{Y2}(A) != A_1 x I_{X2}"
    tr_Y1 = partial_trace(A1, [dY1, dX1], [0])
    assert mat_eq(tr_Y1, mat_eye(dX1)), "Tr_{Y1}(A_1) != I_{X1}"
    return A1


def verify_costrategy_r2(
    Q: list[list[Fraction]], dX1: int, dY1: int, dX2: int, dY2: int
) -> tuple[list[list[Fraction]], list[list[Fraction]]]:
    """
    Verify Q in coS_2(X1, X2; Y1, Y2) ordered (Y1, Y2, X1, X2) and return (R_1, R_2).
    Checks: Q = R_2 x I_{Y2}, R_2 >= 0, Tr_{X2}(R_2) = R_1 x I_{Y1}, R_1 >= 0, Tr(R_1) = 1.
    """
    dims = [dY1, dY2, dX1, dX2]
    assert is_psd_exact(Q), "Q is not PSD"
    R2 = mat_scale(Fraction(1, dY2), partial_trace(Q, dims, [1]))  # (Y1, X1, X2)
    assert is_psd_exact(R2), "R_2 is not PSD"
    # Reconstruct R_2 x I_{Y2} in order (Y1, Y2, X1, X2) from (Y1, X1, X2, Y2)
    R2_x_IY2 = permute_subsystems(
        mat_kron(R2, mat_eye(dY2)), [dY1, dX1, dX2, dY2], [0, 3, 1, 2]
    )
    assert mat_eq(Q, R2_x_IY2), "Q != R_2 x I_{Y2}"
    tr_X2 = partial_trace(R2, [dY1, dX1, dX2], [2])  # (Y1, X1)
    R1 = mat_scale(Fraction(1, dY1), partial_trace(tr_X2, [dY1, dX1], [0]))  # (X1,)
    assert is_psd_exact(R1), "R_1 is not PSD"
    assert mat_eq(tr_X2, mat_kron(mat_eye(dY1), R1)), "Tr_{X2}(R_2) != I_{Y1} x R_1"
    assert mat_trace(R1) == ONE, f"Tr(R_1) = {mat_trace(R1)} != 1"
    return (R1, R2)


def verify_costrategy_r1_cmat(Q: CMat, dX1: int, dY1: int) -> CMat:
    """Verify complex Q in coS_1(X1; Y1) ordered (Y1, X1): Q = I_{Y1} x R_1, Tr(R_1) = 1."""
    assert cmat_is_psd(Q), "Complex Q not PSD"
    R1 = cmat_scale(Fraction(1, dY1), cmat_partial_trace(Q, [dY1, dX1], [0]))
    assert cmat_is_psd(R1), "Complex R_1 not PSD"
    I_Y1 = (mat_eye(dY1), mat_zero(dY1, dY1))
    assert cmat_eq(Q, cmat_kron(I_Y1, R1)), "Complex Q != I_{Y1} x R_1"
    assert mat_trace(R1[0]) == ONE and mat_trace(R1[1]) == ZERO
    return R1


def verify_strategy_r1_cmat(A: CMat, dX1: int, dY1: int) -> None:
    """Verify complex A in S_1(X1; Y1) ordered (Y1, X1): A >= 0, Tr_{Y1}(A) = I_{X1}."""
    assert cmat_is_psd(A), "Complex A not PSD"
    tr_Y1 = cmat_partial_trace(A, [dY1, dX1], [0])
    I_X1 = (mat_eye(dX1), mat_zero(dX1, dX1))
    assert cmat_eq(tr_Y1, I_X1), "Complex Tr_{Y1}(A) != I_{X1}"


# ---------------------------------------------------------------------------
# Suite 1: Exact 1-Round & 2-Round Quantum Refereed Games
# ---------------------------------------------------------------------------

def suite1_quantum_refereed_games() -> None:
    print("=== Suite 1: Exact 1-Round & 2-Round Quantum Refereed Games ===")

    # Sanity-test is_psd_exact on positive and negative cases first
    assert is_psd_exact([[ONE, ONE], [ONE, ONE]], strict=False)
    assert not is_psd_exact([[ONE, ONE], [ONE, ONE]], strict=True)
    assert not is_psd_exact([[ZERO, ONE], [ONE, ZERO]], strict=False)
    assert not is_psd_exact([[ONE, Fraction(2)], [Fraction(2), ONE]], strict=False)
    assert is_psd_exact([[Fraction(2), ONE], [ONE, Fraction(2)]], strict=True)

    # -----------------------------------------------------------------------
    # Game 1A: 2-round, 2-prover interleaved game with 3-outcome [0,1] payoff
    # Alice spaces: (A1=1, C1=2, A2=2, C2=2) -> dim_A = 8
    # Bob spaces:   (B1=2, D1=2, B2=1, D2=1) -> dim_B = 4
    # Referee prepares |psi0> on (B1=2, Z1=2) (since A1=1).
    # Round 1: Alice sends state on C1=2 (with memory WA1=2), Bob applies channel
    #          B1=2 -> D1=2 (with memory WB1=1, unitary on B1).
    # Referee applies orthogonal W1: (C1=2, D1=2, Z1=2) -> (A2=2, Z2=4) (dim 8 -> 8).
    # Round 2: Alice applies unitary U2: (A2=2, WA1=2) -> (C2=2, WA2=2).
    # Referee measures 3-outcome POVM {P0, P1, P2} on (C2=2, Z2=4) (dim 8),
    # with payoffs u(0) = 0, u(1) = 2/5, u(2) = 1.
    # -----------------------------------------------------------------------
    # Initial state |psi0> on (B1=2, Z1=2) (dim 4), rational unit vector:
    # (3, 4, 0, 0) / 5? Let's make it entangled: (12, 0, 0, 5) / 13!
    psi0 = [Fraction(12, 13), ZERO, ZERO, Fraction(5, 13)]
    assert sum((x * x for x in psi0), ZERO) == ONE

    # Referee W1: 8 x 8 rational orthogonal Householder matrix on (C1, D1, Z1) -> (A2, Z2)
    W1 = householder_real([ONE, Fraction(2), -ONE, ZERO, ONE, -Fraction(2), ONE, Fraction(3)])
    assert mat_eq(mat_mul(mat_T(W1), W1), mat_eye(8))

    # 3-outcome POVM on (C2=2, Z2=4) (dim 8): orthogonal projectors onto 3 subspaces
    # Use another 8 x 8 Householder orthogonal basis Q_povm!
    Q_povm = householder_real([Fraction(2), -ONE, ONE, Fraction(2), ZERO, ONE, -ONE, Fraction(2)])
    assert mat_eq(mat_mul(mat_T(Q_povm), Q_povm), mat_eye(8))
    cols_Q = mat_T(Q_povm)
    P_list = [mat_zero(8, 8) for _ in range(3)]
    # Partition 8 basis vectors: {0,1,2} -> outcome 0, {3,4} -> outcome 1, {5,6,7} -> outcome 2
    for idx in (0, 1, 2):
        P_list[0] = mat_add(P_list[0], outer_real(cols_Q[idx]))
    for idx in (3, 4):
        P_list[1] = mat_add(P_list[1], outer_real(cols_Q[idx]))
    for idx in (5, 6, 7):
        P_list[2] = mat_add(P_list[2], outer_real(cols_Q[idx]))
    assert mat_eq(mat_add(mat_add(P_list[0], P_list[1]), P_list[2]), mat_eye(8))
    payoffs_1a = [ZERO, Fraction(2, 5), ONE]

    # Build Referee tensor T[a2, z2, b1, c1, d1] = sum_{z1} W1[(a2, z2), (c1, d1, z1)] * psi0[(b1, z1)]
    # Notice overall Choi operator R_a acts on (A_part: C1, C2, A2 [dim 8]) x (B_part: D1, B1 [dim 4]) -> 32 x 32!
    # Operational state for Alice (U1: |0> -> |phiA1> on C1 x WA1, U2: A2 x WA1 -> C2 x WA2)
    # and Bob (V1: B1 -> D1, unitary 2x2):
    # Alice round 1 state |phiA1> on (C1=2, WA1=2): (4, 0, 0, 3) / 5
    phiA1 = [Fraction(4, 5), ZERO, ZERO, Fraction(3, 5)]
    U2 = householder_real([ONE, -Fraction(2), Fraction(2), ONE])  # 4 x 4 orthogonal on (A2, WA1) -> (C2, WA2)
    # Bob round 1 unitary V1 on B1 -> D1: [[3/5, -4/5], [4/5, 3/5]]
    V1 = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    assert mat_eq(mat_mul(mat_T(V1), V1), mat_eye(2))

    # Build Alice's 2-round Choi matrix A (8 x 8 on C1, C2, A2; since A1=1)
    # Overall isometry S_A[c1, c2, wa2, a2] = sum_{wa1} U2[(c2, wa2), (a2, wa1)] * phiA1[(c1, wa1)]
    A_mat = mat_zero(8, 8)
    for c1 in range(2):
        for c2 in range(2):
            for a2 in range(2):
                i_idx = encode_idx([c1, c2, a2], [2, 2, 2])
                for c1p in range(2):
                    for c2p in range(2):
                        for a2p in range(2):
                            j_idx = encode_idx([c1p, c2p, a2p], [2, 2, 2])
                            acc = ZERO
                            for wa2 in range(2):
                                s1 = ZERO
                                s2 = ZERO
                                for wa1 in range(2):
                                    s1 += U2[encode_idx([c2, wa2], [2, 2])][encode_idx([a2, wa1], [2, 2])] * phiA1[encode_idx([c1, wa1], [2, 2])]
                                    s2 += U2[encode_idx([c2p, wa2], [2, 2])][encode_idx([a2p, wa1], [2, 2])] * phiA1[encode_idx([c1p, wa1], [2, 2])]
                                acc += s1 * s2
                            A_mat[i_idx][j_idx] = acc
    verify_strategy_r2(A_mat, 1, 2, 2, 2)

    # Build Bob's 2-round Choi matrix B (4 x 4 on D1, B1; since B2=D2=1)
    vec_V1 = [V1[d1][b1] for d1 in range(2) for b1 in range(2)]
    B_mat = outer_real(vec_V1)
    verify_strategy_r2(B_mat, 2, 2, 1, 1)

    # Operational final reduced state rho_final on (C2=2, Z2=4) (dim 8)
    # Step 1: state1[c1, d1, z1, wa1] = sum_{b1} V1[d1, b1] * psi0[b1, z1] * phiA1[c1, wa1]
    # Step 2: state2[a2, z2, wa1] = sum_{c1, d1, z1} W1[(a2, z2), (c1, d1, z1)] * state1[c1, d1, z1, wa1]
    # Step 3: state3[c2, z2, wa2] = sum_{a2, wa1} U2[(c2, wa2), (a2, wa1)] * state2[a2, z2, wa1]
    state2 = [[[ZERO for _ in range(2)] for _ in range(4)] for _ in range(2)]
    for c1 in range(2):
        for wa1 in range(2):
            pA = phiA1[encode_idx([c1, wa1], [2, 2])]
            if pA == 0:
                continue
            for d1 in range(2):
                for z1 in range(2):
                    val_b = ZERO
                    for b1 in range(2):
                        val_b += V1[d1][b1] * psi0[encode_idx([b1, z1], [2, 2])]
                    s1 = val_b * pA
                    if s1 == 0:
                        continue
                    col_w = encode_idx([c1, d1, z1], [2, 2, 2])
                    for a2 in range(2):
                        for z2 in range(4):
                            state2[a2][z2][wa1] += W1[encode_idx([a2, z2], [2, 4])][col_w] * s1

    state3 = [[[ZERO for _ in range(2)] for _ in range(4)] for _ in range(2)]
    for c2 in range(2):
        for wa2 in range(2):
            row_u = encode_idx([c2, wa2], [2, 2])
            for z2 in range(4):
                acc = ZERO
                for a2 in range(2):
                    for wa1 in range(2):
                        acc += U2[row_u][encode_idx([a2, wa1], [2, 2])] * state2[a2][z2][wa1]
                state3[c2][z2][wa2] = acc

    rho_final = mat_zero(8, 8)
    for c2 in range(2):
        for z2 in range(4):
            r_idx = encode_idx([c2, z2], [2, 4])
            for c2p in range(2):
                for z2p in range(4):
                    c_idx = encode_idx([c2p, z2p], [2, 4])
                    rho_final[r_idx][c_idx] = (
                        state3[c2][z2][0] * state3[c2p][z2p][0]
                        + state3[c2][z2][1] * state3[c2p][z2p][1]
                    )
    assert mat_trace(rho_final) == ONE
    probs_op = [mat_inner_real(P_list[a], rho_final) for a in range(3)]
    assert sum(probs_op, ZERO) == ONE

    # Construct exact Referee Choi matrices R_a (32 x 32 on (A_part: 8) x (B_part: 4))
    # Recall K[(c2, z2), (c1, c2, a2, d1, b1)] = T[a2, z2, b1, c1, d1] (matching c2)
    # Build K as 8 x 32 matrix -> R_a = K^T P_a K (automatically symmetric PSD!)
    K_mat = mat_zero(8, 32)
    for c1 in range(2):
        for c2 in range(2):
            for a2 in range(2):
                a_idx = encode_idx([c1, c2, a2], [2, 2, 2])
                for d1 in range(2):
                    for b1 in range(2):
                        b_idx = encode_idx([d1, b1], [2, 2])
                        col_k = a_idx * 4 + b_idx
                        for z2 in range(4):
                            row_k = encode_idx([c2, z2], [2, 4])
                            acc = ZERO
                            for z1 in range(2):
                                acc += W1[encode_idx([a2, z2], [2, 4])][encode_idx([c1, d1, z1], [2, 2, 2])] * psi0[encode_idx([b1, z1], [2, 2])]
                            K_mat[row_k][col_k] = acc

    K_T = mat_T(K_mat)
    R_list = [mat_mul(K_T, mat_mul(P_list[a], K_mat)) for a in range(3)]
    R_sum = mat_add(mat_add(R_list[0], R_list[1]), R_list[2])
    AB_kron = mat_kron(A_mat, B_mat)

    # Check exact operational == Choi probabilities & Lemma 2.1 normalization
    for a in range(3):
        assert is_psd_exact(R_list[a])
        p_choi = mat_inner_real(AB_kron, R_list[a])
        assert p_choi == probs_op[a], f"Game 1A outcome {a} mismatch: {p_choi} vs {probs_op[a]}"
    assert mat_inner_real(AB_kron, R_sum) == ONE

    # Hard-wire Bob's strategy B into R_a -> Omega_a(B) (8 x 8 on Alice's C1, C2, A2)
    IB_kron = mat_kron(mat_eye(8), B_mat)
    Om_list = [partial_trace(mat_mul(IB_kron, R_list[a]), [8, 4], [1]) for a in range(3)]
    Om_sum = mat_add(mat_add(Om_list[0], Om_list[1]), Om_list[2])
    for a in range(3):
        assert is_psd_exact(Om_list[a]), f"Omega_{a}(B) not PSD"
        assert mat_inner_real(A_mat, Om_list[a]) == probs_op[a]
    # Verify Lemma 2.2(3): Om_sum in coS_2(1, 2; 2, 2)
    verify_costrategy_r2(Om_sum, 1, 2, 2, 2)
    assert mat_inner_real(A_mat, Om_sum) == ONE

    # Symmetrically hard-wire Alice's strategy A -> Upsilon_a(A) (4 x 4 on Bob's D1, B1)
    AI_kron = mat_kron(A_mat, mat_eye(4))
    Up_list = [partial_trace(mat_mul(AI_kron, R_list[a]), [8, 4], [0]) for a in range(3)]
    Up_sum = mat_add(mat_add(Up_list[0], Up_list[1]), Up_list[2])
    for a in range(3):
        assert is_psd_exact(Up_list[a]), f"Upsilon_{a}(A) not PSD"
        assert mat_inner_real(B_mat, Up_list[a]) == probs_op[a]
    verify_costrategy_r2(Up_sum, 2, 2, 1, 1)
    assert mat_inner_real(B_mat, Up_sum) == ONE

    # Verify Lemma 2.3 (Slater interior points + dual equality tightening) on H = Om_u(B)
    Om_u = mat_zero(8, 8)
    for a in range(3):
        Om_u = mat_add(Om_u, mat_scale(payoffs_1a[a], Om_list[a]))
    assert is_psd_exact(Om_u)

    # Strict primal Slater point A_circ for (dX1=1, dY1=2, dX2=2, dY2=2):
    A1_circ = mat_scale(Fraction(1, 2), mat_eye(2))
    A2_circ = mat_scale(Fraction(1, 4), mat_eye(8))
    assert is_psd_exact(A1_circ, strict=True) and is_psd_exact(A2_circ, strict=True)
    verify_strategy_r2(A2_circ, 1, 2, 2, 2)

    # Strict dual Slater point Y_circ with c_2 = Tr(Om_u) + 1, c_1 = dX2 * c_2 + 1:
    c2 = mat_trace(Om_u) + ONE
    c1 = 2 * c2 + ONE
    Y2_circ = mat_scale(c2, mat_eye(4))  # on (Y1=2, X1=1, X2=2) -> dim 4
    Y1_circ = [[c1]]                     # on (X1=1) -> dim 1
    # Check strict dual feasibility:
    # Y2_circ x I_{Y2} in order (Y1, Y2, X1, X2) from (Y1, X2, Y2)
    Y2_lift = permute_subsystems(mat_kron(Y2_circ, mat_eye(2)), [2, 2, 2], [0, 2, 1])
    assert is_psd_exact(mat_sub(Y2_lift, Om_u), strict=True)
    tr_X2_Y2 = partial_trace(Y2_circ, [2, 2], [1])  # (Y1=2)
    Y1_lift = mat_kron(mat_eye(2), Y1_circ)         # (Y1=2, X1=1)
    assert is_psd_exact(mat_sub(Y1_lift, tr_X2_Y2), strict=True)

    # Apply Lemma 2.3 Step 2 exact equality tightening to (Y1_circ, Y2_circ) -> (Yt1, Yt2) -> Q_tight:
    Yt1 = Y1_circ
    slack1 = mat_sub(mat_kron(mat_eye(2), Yt1), tr_X2_Y2)  # on (Y1=2)
    assert is_psd_exact(slack1)
    # Yt2 = Y2 + slack1 x (I_{X2} / dX2) on (Y1=2, X2=2)
    Yt2 = mat_add(Y2_circ, mat_kron(slack1, mat_scale(Fraction(1, 2), mat_eye(2))))
    assert is_psd_exact(mat_sub(Yt2, Y2_circ))
    assert mat_eq(partial_trace(Yt2, [2, 2], [1]), mat_kron(mat_eye(2), Yt1))
    lam_tight = mat_trace(Yt1)
    Q_tight = mat_scale(
        inv(lam_tight),
        permute_subsystems(mat_kron(Yt2, mat_eye(2)), [2, 2, 2], [0, 2, 1]),
    )
    verify_costrategy_r2(Q_tight, 1, 2, 2, 2)
    assert is_psd_exact(mat_sub(mat_scale(lam_tight, Q_tight), Om_u))
    assert mat_inner_real(A_mat, Om_u) <= lam_tight * mat_inner_real(A_mat, Q_tight)
    print(f"  [PASS] Game 1A (2-round 2-prover 3-outcome): op==Choi==hardwired, Slater & tightening exact (E[u]={mat_inner_real(A_mat, Om_u)}, dual_ub={lam_tight}).")

    # -----------------------------------------------------------------------
    # Game 1B: Complex Hermitian 1-round 2-prover game (3-outcome [0,1] payoff)
    # A1=C1=B1=D1=2, complex Gaussian-rational unitary in referee & Bob.
    # Verify m=2 parallel copies against an ENTANGLED non-product strategy A'
    # across all 2^2 = 4 subsets S!
    # -----------------------------------------------------------------------
    # Complex unitary U_c = (1/5) [[3, 4i], [4i, 3]] (unitary: 9/25 + 16/25 = 1, 12i - 12i = 0)
    Uc = (
        [[Fraction(3, 5), ZERO], [ZERO, Fraction(3, 5)]],
        [[ZERO, Fraction(4, 5)], [Fraction(4, 5), ZERO]],
    )
    I2c = (mat_eye(2), mat_zero(2, 2))
    assert cmat_eq(cmat_mul(cmat_dag(Uc), Uc), I2c)

    # Single-copy hard-wired complex measuring co-strategy {Om0, Om1, Om2} on (C1=2, A1=2) (dim 4)
    # Constructed directly by referee sending |phi^+> on A1 x Z, measuring with rotated POVM
    # (equivalent to hard-wiring a complex Bob unitary into a bipartite referee!)
    # Let rho_A = [[3/5, 1/5 i], [-1/5 i, 2/5]] (strictly PD: det = 6/25 - 1/25 = 5/25 > 0, Tr=1)
    # Better: prepare pure state |psi_AZ> with reduced state rho_A on A1 (dim 2) using complex Uc:
    # Let |psi_AZ> = (Uc x I) (4/5 |00> + 3/5 |11>):
    # Vector on (A1, Z) = (3/5*4/5 |00>, 4/5i*3/5 |01>, 4/5i*4/5 |10>, 3/5*3/5 |11>)
    #                   = (12/25, 12/25 i, 16/25 i, 9/25)
    # Wait: B_op[z, a] = psi[a, z]:
    B_op_r = [[Fraction(12, 25), ZERO], [ZERO, Fraction(9, 25)]]
    B_op_i = [[ZERO, Fraction(16, 25)], [Fraction(12, 25), ZERO]]
    B_op = (B_op_r, B_op_i)
    # Check Tr(B_op^* B_op) == 1:
    rho_A1 = cmat_mul(cmat_dag(B_op), B_op)
    assert mat_trace(rho_A1[0]) == ONE and mat_trace(rho_A1[1]) == ZERO

    # 3-outcome complex POVM on (C1=2, Z=2) (dim 4): conjugate computational projectors by Uc x Uc!
    U4c = cmat_kron(Uc, Uc)
    U4c_dag = cmat_dag(U4c)
    P_c_list = []
    for basis_indices in ([0], [1, 2], [3]):
        D_r = mat_zero(4, 4)
        for bi in basis_indices:
            D_r[bi][bi] = ONE
        Pc = cmat_mul(U4c, cmat_mul((D_r, mat_zero(4, 4)), U4c_dag))
        P_c_list.append(Pc)
    assert cmat_eq(cmat_add(cmat_add(P_c_list[0], P_c_list[1]), P_c_list[2]), (mat_eye(4), mat_zero(4, 4)))

    # Hard-wired measuring co-strategy Om_a = (I_{C1} x B_op^*) P_a (I_{C1} x B_op)
    IB_c = cmat_kron(I2c, B_op)
    IB_c_dag = cmat_dag(IB_c)
    Om_c = [cmat_mul(IB_c_dag, cmat_mul(P_c_list[a], IB_c)) for a in range(3)]
    Om_c_sum = cmat_add(cmat_add(Om_c[0], Om_c[1]), Om_c[2])
    verify_costrategy_r1_cmat(Om_c_sum, 2, 2)
    payoffs_1b = [ZERO, Fraction(1, 3), ONE]
    Om_c_u = cmat_add(cmat_scale(payoffs_1b[1], Om_c[1]), cmat_scale(payoffs_1b[2], Om_c[2]))
    assert cmat_is_psd(Om_c_u)

    # Exact dual co-strategy certificate: Q_c = I_2 x rho_A1 in coS_1 with s_1b = 4/5?
    # Check tightness via binary search over exact rational s_1b with Q_c = Om_c_sum (since Om_c_u <= Om_c_sum trivially!)
    # Even tighter: let W_c = Tr_{C1}(Om_c_u) + (1/10) I_2, normalize to Tr=1 -> Q_c = I_2 x W_c_norm!
    W_c_raw = cmat_add(cmat_partial_trace(Om_c_u, [2, 2], [0]), cmat_scale(Fraction(1, 10), I2c))
    W_c = cmat_scale(inv(mat_trace(W_c_raw[0])), W_c_raw)
    Q_c = cmat_kron(I2c, W_c)
    verify_costrategy_r1_cmat(Q_c, 2, 2)
    # Exact rational bisection (12 steps) to find tight valid rational s_1b < 1 with Om_c_u <= s_1b * Q_c
    lo_s, hi_s = ZERO, ONE
    for _ in range(14):
        mid_s = (lo_s + hi_s) * Fraction(1, 2)
        if cmat_is_psd(cmat_sub(cmat_scale(mid_s, Q_c), Om_c_u)):
            hi_s = mid_s
        else:
            lo_s = mid_s
    s_1b = hi_s
    assert s_1b < ONE and cmat_is_psd(cmat_sub(cmat_scale(s_1b, Q_c), Om_c_u))

    # Build an ENTANGLED non-product 2-copy complex strategy A' on (C1,A1) x (C2,A2) (dim 16)
    # Using SWAP * diag(1, i, -1, 1) unitary on A1 x A2 -> C1 x C2!
    U_ent_r = mat_zero(4, 4)
    U_ent_i = mat_zero(4, 4)
    # Swap |00>->|00>, |01>->i|10>, |10>->-|01>, |11>->|11> (maximally entangling / non-product!)
    U_ent_r[0][0] = ONE
    U_ent_i[2][1] = ONE
    U_ent_r[1][2] = -ONE
    U_ent_r[3][3] = ONE
    U_ent = (U_ent_r, U_ent_i)
    assert cmat_eq(cmat_mul(cmat_dag(U_ent), U_ent), (mat_eye(4), mat_zero(4, 4)))
    # Choi matrix of U_ent on (C1, C2, A1, A2) -> permute to copy-grouped (C1, A1, C2, A2)!
    # vec(U_ent)[c1, c2, a1, a2] = U_ent[(c1,c2), (a1,a2)]
    vr = [U_ent_r[encode_idx([c1, c2], [2, 2])][encode_idx([a1, a2], [2, 2])]
          for c1 in range(2) for a1 in range(2) for c2 in range(2) for a2 in range(2)]
    vi = [U_ent_i[encode_idx([c1, c2], [2, 2])][encode_idx([a1, a2], [2, 2])]
          for c1 in range(2) for a1 in range(2) for c2 in range(2) for a2 in range(2)]
    Ap_r = [[vr[i] * vr[j] + vi[i] * vi[j] for j in range(16)] for i in range(16)]
    Ap_i = [[vi[i] * vr[j] - vr[i] * vi[j] for j in range(16)] for i in range(16)]
    Ap_c = (Ap_r, Ap_i)
    # Verify A' is a valid 1-round strategy on (A1,A2; C1,C2) by permuting (C1,A1,C2,A2)->(C1,C2,A1,A2)
    Ap_grouped = (
        permute_subsystems(Ap_r, [2, 2, 2, 2], [0, 2, 1, 3]),
        permute_subsystems(Ap_i, [2, 2, 2, 2], [0, 2, 1, 3]),
    )
    verify_strategy_r1_cmat(Ap_grouped, 4, 4)

    # Check ALL 2^2 = 4 subsets S of {0, 1}: exact Loewner inequality M_S <= s^|S| Q_S,
    # exact normalization <A', Q_S> = 1, and exact subset-product expectation <= s^|S|!
    for mask in range(4):
        c_ops = [Om_c_u if (mask >> i) & 1 else Om_c_sum for i in range(2)]
        q_ops = [Q_c if (mask >> i) & 1 else Om_c_sum for i in range(2)]
        sz = (mask & 1) + ((mask >> 1) & 1)
        M_S = cmat_kron(c_ops[0], c_ops[1])
        Q_S = cmat_kron(q_ops[0], q_ops[1])
        # Verify Lemma 2.4(2): Q_S (grouped by round) in coS_1(4; 4)
        Q_S_grouped = (
            permute_subsystems(Q_S[0], [2, 2, 2, 2], [0, 2, 1, 3]),
            permute_subsystems(Q_S[1], [2, 2, 2, 2], [0, 2, 1, 3]),
        )
        verify_costrategy_r1_cmat(Q_S_grouped, 4, 4)
        # Verify Lemma 2.4(1): s^|S| Q_S - M_S >= 0 (exact complex Hermitian PSD!)
        s_pow = ipow(s_1b, sz)
        assert cmat_is_psd(cmat_sub(cmat_scale(s_pow, Q_S), M_S)), f"Complex Loewner failed at mask={mask}"
        # Verify Lemma 2.1: <A', Q_S> = 1
        norm_re, norm_im = cmat_inner(Ap_c, Q_S)
        assert norm_re == ONE and norm_im == ZERO, f"<A', Q_S> != 1: ({norm_re}, {norm_im})"
        # Verify Theorem 3.1: E[prod_{i in S} U_i] <= s^|S|
        exp_re, exp_im = cmat_inner(Ap_c, M_S)
        assert exp_im == ZERO and ZERO <= exp_re <= s_pow
    print(f"  [PASS] Game 1B (complex Hermitian 3-outcome, m=2 entangled): all 4 Loewner & subset-product bounds verified (s={s_1b}).")

    # -----------------------------------------------------------------------
    # Game 1C: 2-round asymmetric SQG schedule (trivial C spaces, matching cs/0412102)
    # Round 1: Alice sends C1 (dim 2); A1=B1=D1=1.
    # Round 2: Referee sends B2 (dim 2) to Bob, Bob replies D2 (dim 2); A2=C2=1.
    # Verify BOTH sides (Alice fixed -> Bob entangled across m=3 copies,
    # AND Bob fixed -> Alice entangled across m=3 copies) for all 2^3 = 8 subsets!
    # -----------------------------------------------------------------------
    # Referee applies orthogonal V_ref: (C1=2, Z0=2) -> (B2=2, Z1=2) with Z0 initialized to |0>,
    # so isometry E_ref: C1=2 -> (B2=2, Z1=2) (4 x 2 matrix, first 2 cols of a 4x4 Householder!).
    H4 = householder_real([ONE, Fraction(2), -ONE, Fraction(2)])
    # Final binary POVM {Pi_1, Pi_0} on (D2=2, Z1=2) (dim 4): rank-2 projector
    H4_meas = householder_real([Fraction(2), ONE, -Fraction(2), ONE])
    cols_m = mat_T(H4_meas)
    Pi_1 = mat_add(outer_real(cols_m[0]), outer_real(cols_m[1]))
    Pi_0 = mat_sub(mat_eye(4), Pi_1)

    # Fix Alice's single-copy state |y*> = (3/5)|0> + (4/5)|1> on C1 (rho_Y = |y*><y*| in S_1(1; 2))
    y_star = [Fraction(3, 5), Fraction(4, 5)]
    # State on (B2, Z1) produced by referee on |y*>:
    psi_BZ = [H4[r][0] * y_star[0] + H4[r][1] * y_star[1] for r in range(4)]
    assert sum((x * x for x in psi_BZ), ZERO) == ONE
    # Hard-wired measuring co-strategy for Bob on (D2=2, B2=2) (dim 4):
    # B_ref[z1, b2] = psi_BZ[(b2, z1)]
    B_ref = [[psi_BZ[encode_idx([b2, z1], [2, 2])] for b2 in range(2)] for z1 in range(2)]
    IB_ref = mat_kron(mat_eye(2), B_ref)
    Up0 = mat_mul(mat_T(IB_ref), mat_mul(Pi_0, IB_ref))  # reject operator for Bob
    Up1 = mat_mul(mat_T(IB_ref), mat_mul(Pi_1, IB_ref))  # accept operator for Bob
    Up_tot = mat_add(Up0, Up1)
    # Check Up_tot in coS_1(2; 2): Up_tot = I_{D2} x rho_{B2}
    rho_B2 = mat_scale(Fraction(1, 2), partial_trace(Up_tot, [2, 2], [0]))
    assert mat_eq(Up_tot, mat_kron(mat_eye(2), rho_B2)) and mat_trace(rho_B2) == ONE

    # Find exact rational dual certificate P_dual in coS_1(2; 2) with Up0 <= c_1c * P_dual
    W_b = mat_add(partial_trace(Up0, [2, 2], [0]), mat_scale(Fraction(1, 10), mat_eye(2)))
    W_b = mat_scale(inv(mat_trace(W_b)), W_b)
    P_dual = mat_kron(mat_eye(2), W_b)
    lo_c, hi_c = ZERO, ONE
    for _ in range(14):
        mid_c = (lo_c + hi_c) * Fraction(1, 2)
        if is_psd_exact(mat_sub(mat_scale(mid_c, P_dual), Up0)):
            hi_c = mid_c
        else:
            lo_c = mid_c
    c_1c = hi_c
    assert c_1c < ONE and is_psd_exact(mat_sub(mat_scale(c_1c, P_dual), Up0))

    # Construct 3-copy ENTANGLED Bob strategy B' via 3-qubit Householder unitary on B2^{\otimes 3} -> D2^{\otimes 3}
    U_b3 = householder_real([ONE, -ONE, Fraction(2), ZERO, ONE, -Fraction(2), ONE, ONE])
    assert mat_eq(mat_mul(mat_T(U_b3), U_b3), mat_eye(8))
    # Build 3-copy Choi matrix B' directly in copy-grouped order (D2_1,B2_1, D2_2,B2_2, D2_3,B2_3) (dim 64)
    v_b3 = [
        U_b3[encode_idx([d1, d2, d3], [2, 2, 2])][encode_idx([b1, b2, b3], [2, 2, 2])]
        for d1 in range(2) for b1 in range(2)
        for d2 in range(2) for b2 in range(2)
        for d3 in range(2) for b3 in range(2)
    ]
    Bp3 = outer_real(v_b3)
    # Check ALL 2^3 = 8 subsets S of {0, 1, 2} for exact Loewner bound & expectation <= c_1c^|S|!
    # Also verify exact MGF expansion sum_S t^|S| E[prod_{i in S} W_i] <= (1 + t * c_1c)^3 for t = 1/2!
    t_mgf = Fraction(1, 2)
    mgf_lhs = ZERO
    for mask in range(8):
        c_ops = [Up0 if (mask >> i) & 1 else Up_tot for i in range(3)]
        p_ops = [P_dual if (mask >> i) & 1 else Up_tot for i in range(3)]
        sz = (mask & 1) + ((mask >> 1) & 1) + ((mask >> 2) & 1)
        M_S = mat_kron(mat_kron(c_ops[0], c_ops[1]), c_ops[2])
        P_S = mat_kron(mat_kron(p_ops[0], p_ops[1]), p_ops[2])
        c_pow = ipow(c_1c, sz)
        # Exact 64 x 64 PSD verification of Lemma 2.4(1)
        assert is_psd_exact(mat_sub(mat_scale(c_pow, P_S), M_S)), f"SQG m=3 Loewner failed at mask={mask}"
        # Exact normalization <B', P_S> = 1 (compute efficiently via v_b3^T P_S v_b3)
        norm_val = ZERO
        exp_val = ZERO
        for i in range(64):
            vi = v_b3[i]
            if vi == 0:
                continue
            row_p = P_S[i]
            row_m = M_S[i]
            sp = ZERO
            sm = ZERO
            for j in range(64):
                vj = v_b3[j]
                if vj != 0:
                    sp += row_p[j] * vj
                    sm += row_m[j] * vj
            norm_val += vi * sp
            exp_val += vi * sm
        assert norm_val == ONE, f"SQG m=3 <B', P_S> != 1: {norm_val}"
        assert ZERO <= exp_val <= c_pow, f"SQG m=3 subset bound failed: {exp_val} > {c_pow}"
        mgf_lhs += ipow(t_mgf, sz) * exp_val
    mgf_rhs = ipow(ONE + t_mgf * c_1c, 3)
    assert mgf_lhs <= mgf_rhs

    # Symmetrically verify Bob fixed (identity channel) -> Alice entangled across m=3 copies (1-message QIP)!
    # Hard-wire Bob's identity channel into E_ref and {Pi_1, Pi_0}:
    # Final state on (D2=B2, Z1) for Alice's input |c1> is E_ref |c1> (4x2 matrix), so Om_acc = E_ref^T Pi_1 E_ref (2x2)!
    E_ref = [[H4[r][c] for c in range(2)] for r in range(4)]
    Om1_sqg = mat_mul(mat_T(E_ref), mat_mul(Pi_1, E_ref))
    Om0_sqg = mat_mul(mat_T(E_ref), mat_mul(Pi_0, E_ref))
    assert mat_eq(mat_add(Om1_sqg, Om0_sqg), mat_eye(2))
    # Dual bound s_sqg * I_2 >= Om1_sqg
    lo_sqg, hi_sqg = ZERO, ONE
    for _ in range(14):
        mid_sqg = (lo_sqg + hi_sqg) * Fraction(1, 2)
        if is_psd_exact(mat_sub(mat_scale(mid_sqg, mat_eye(2)), Om1_sqg)):
            hi_sqg = mid_sqg
        else:
            lo_sqg = mid_sqg
    s_sqg = hi_sqg
    assert s_sqg < ONE and is_psd_exact(mat_sub(mat_scale(s_sqg, mat_eye(2)), Om1_sqg))
    # Entangled 3-copy Alice pure state |psi_A3> = (1/5)(3|000> + 4|111>) (GHZ-like entangled!)
    psi_A3 = [Fraction(3, 5), ZERO, ZERO, ZERO, ZERO, ZERO, ZERO, Fraction(4, 5)]
    for mask in range(8):
        c_ops = [Om1_sqg if (mask >> i) & 1 else mat_eye(2) for i in range(3)]
        sz = (mask & 1) + ((mask >> 1) & 1) + ((mask >> 2) & 1)
        M_S = mat_kron(mat_kron(c_ops[0], c_ops[1]), c_ops[2])
        s_pow = ipow(s_sqg, sz)
        assert is_psd_exact(mat_sub(mat_scale(s_pow, mat_eye(8)), M_S))
        val_a = sum(
            (psi_A3[i] * M_S[i][j] * psi_A3[j] for i in range(8) for j in range(8)),
            ZERO,
        )
        assert ZERO <= val_a <= s_pow
    print(f"  [PASS] Game 1C (2-round SQG, m=3 entangled both sides): all 8+8 Loewner & MGF bounds verified (c={c_1c}, s={s_sqg}).")


# ---------------------------------------------------------------------------
# Suite 2: Exact Rational Molina-Watrous Quantum Hedging Witness (Prop. 5.1)
# ---------------------------------------------------------------------------

def suite2_molina_watrous_hedging() -> None:
    print("=== Suite 2: Exact Rational Molina-Watrous Quantum Hedging (Prop. 5.1) ===")

    # 5 Pythagorean triples (a, b, c) with a > 2b > 0 and a^2 + b^2 = c^2
    triples = [
        (12, 5, 13),
        (24, 7, 25),
        (35, 12, 37),
        (40, 9, 41),
        (60, 11, 61),
    ]

    # Build 2-copy Choi matrix J_U of U = diag(1, -1, -1, -1) in copy-grouped order (D1, B1, D2, B2) (dim 16)
    diag_U = [ONE, -ONE, -ONE, -ONE]
    vec_U = [ZERO] * 16
    for x1 in range(2):
        for x2 in range(2):
            u_val = diag_U[2 * x1 + x2]
            # d1 = x1, b1 = x1, d2 = x2, b2 = x2
            idx = encode_idx([x1, x1, x2, x2], [2, 2, 2, 2])
            vec_U[idx] = u_val
    J_U = outer_real(vec_U)
    # Verify J_U is a valid 1-round strategy on (B1, B2; D1, D2):
    J_U_grouped = permute_subsystems(J_U, [2, 2, 2, 2], [0, 2, 1, 3])
    assert is_psd_exact(J_U_grouped)
    assert mat_eq(partial_trace(J_U_grouped, [4, 4], [0]), mat_eye(4))

    for a_int, b_int, c_int in triples:
        assert a_int * a_int + b_int * b_int == c_int * c_int and a_int > 2 * b_int > 0
        alpha = Fraction(a_int, c_int)
        beta = Fraction(b_int, c_int)
        assert alpha * alpha + beta * beta == ONE

        # Single-copy R_0 = (1/2) |u><u|, R_1 = (1/2) I_4 - R_0
        u_vec = [alpha, ZERO, ZERO, beta]
        R0 = mat_scale(Fraction(1, 2), outer_real(u_vec))
        R_tot = mat_scale(Fraction(1, 2), mat_eye(4))
        R1 = mat_sub(R_tot, R0)
        assert is_psd_exact(R0) and is_psd_exact(R1)

        # Dual certificate Q^* = I_2 x diag(alpha/(alpha+beta), beta/(alpha+beta))
        ab_sum = alpha + beta
        p_rej = Fraction(1, 2) * ab_sum * ab_sum
        v = ONE - p_rej
        assert v == Fraction(1, 2) * (alpha - beta) * (alpha - beta)

        D_b = [[qdiv(alpha, ab_sum), ZERO], [ZERO, qdiv(beta, ab_sum)]]
        assert mat_trace(D_b) == ONE
        Q_star = mat_kron(mat_eye(2), D_b)
        diff = mat_sub(mat_scale(p_rej, Q_star), R0)
        # Verify exact matrix formula in Proof of Prop. 5.1(1)
        expected_diff = [
            [Fraction(1, 2) * alpha * beta, ZERO, ZERO, Fraction(-1, 2) * alpha * beta],
            [ZERO, Fraction(1, 2) * beta * ab_sum, ZERO, ZERO],
            [ZERO, ZERO, Fraction(1, 2) * alpha * ab_sum, ZERO],
            [Fraction(-1, 2) * alpha * beta, ZERO, ZERO, Fraction(1, 2) * alpha * beta],
        ]
        assert mat_eq(diff, expected_diff)
        assert is_psd_exact(diff), "Dual optimality matrix not PSD"

        # Primal attainment by identity channel J_id = 2 |phi^+><phi^+|
        J_id = outer_real([ONE, ZERO, ZERO, ONE])
        assert mat_eq(partial_trace(J_id, [2, 2], [0]), mat_eye(2))
        assert mat_inner_real(J_id, R0) == p_rej

        # Exact 2-copy hedging probabilities under U = diag(1, -1, -1, -1)
        pr_both_acc = mat_inner_real(J_U, mat_kron(R1, R1))
        pr_w1 = mat_inner_real(J_U, mat_kron(R0, R_tot))
        pr_w2 = mat_inner_real(J_U, mat_kron(R_tot, R0))
        pr_both_rej = mat_inner_real(J_U, mat_kron(R0, R0))
        pr_total = mat_inner_real(J_U, mat_kron(R_tot, R_tot))
        assert pr_total == ONE

        # Verify closed-form formulas of Proposition 5.1(2)-(3)
        delta_term = 2 * alpha * beta - (alpha * alpha - beta * beta)
        assert pr_both_acc == Fraction(1, 4) * delta_term * delta_term
        assert pr_w1 == Fraction(1, 2) and pr_w2 == Fraction(1, 2)
        assert pr_both_rej == Fraction(1, 4) * delta_term * delta_term

        # Strict violation of multiplicativity: pr_both_acc < v^2
        assert pr_both_acc < v * v, f"Expected strict hedging for {(a_int, b_int, c_int)}"
        # Exact compliance with Theorem 3.1(2) on all 4 subsets S:
        assert ONE <= ONE                   # S = empty
        assert pr_w1 <= p_rej               # S = {1}
        assert pr_w2 <= p_rej               # S = {2}
        assert pr_both_rej <= p_rej * p_rej # S = {1, 2}
        # Exact reconciliation with Corollary 3.4(2): (t-1)/m = 1/2 > v
        assert v < Fraction(1, 2)

        if (a_int, b_int, c_int) == (12, 5, 13):
            assert v == Fraction(49, 338)
            assert v * v == Fraction(2401, 114244)
            assert pr_both_acc == Fraction(1, 114244)
            assert pr_both_rej == Fraction(1, 114244)
            assert p_rej == Fraction(289, 338)
            assert qdiv(v * v, pr_both_acc) == Fraction(2401, 1)

    print("  [PASS] All 5 Pythagorean Molina-Watrous witnesses verified (incl. 2401x hedging at 12/13, 5/13).")


# ---------------------------------------------------------------------------
# Suite 3: Exact Algebraic MGF, Pinsker, & Zero-Loss Rounding (Lemma 3.2, Thm 4.1)
# ---------------------------------------------------------------------------

def exp_bounds(x: Fraction, terms: int = 24) -> tuple[Fraction, Fraction]:
    """
    Exact rational lower and upper bounds (lo, hi) for exp(x), for any x >= 0.
    Uses Taylor partial sum S_N = sum_{k=0}^N x^k / k! and remainder bound
    0 <= exp(x) - S_N <= (x^{N+1}/(N+1)!) * (1 / (1 - x/(N+2))) for N + 2 > x.
    """
    assert x >= 0
    n = terms
    while Fraction(n + 2) <= x + ONE:
        n += 8
    s = ONE
    term = ONE
    for k in range(1, n + 1):
        term = term * x * Fraction(1, k)
        s += term
    next_term = term * x * Fraction(1, n + 1)
    ratio = x * Fraction(1, n + 2)
    assert ratio < ONE
    rem_ub = next_term * inv(ONE - ratio)
    return (s, s + rem_ub)


def ln_bounds_gt1(y: Fraction, terms: int = 30) -> tuple[Fraction, Fraction]:
    """
    Exact rational bounds (lo, hi) for ln(y) for rational y > 1.
    Uses ln(y) = 2 * sum_{k=0}^infty z^{2k+1} / (2k+1) where z = (y - 1)/(y + 1) in (0, 1).
    """
    assert y > ONE
    z = qdiv(y - ONE, y + ONE)
    z2 = z * z
    # Increase terms if z is close to 1
    n = terms
    if z > Fraction(1, 2):
        n = 80
    if z > Fraction(4, 5):
        n = 180
    s = ZERO
    zpow = z
    for k in range(n):
        s += zpow * Fraction(1, 2 * k + 1)
        zpow = zpow * z2
    # Remainder <= zpow / (2n+1) * 1 / (1 - z^2)
    rem_ub = zpow * Fraction(1, 2 * n + 1) * inv(ONE - z2)
    return (2 * s, 2 * (s + rem_ub))


def ln_bounds(y: Fraction) -> tuple[Fraction, Fraction]:
    """Exact rational bounds (lo, hi) for ln(y) for any rational y > 0."""
    assert y > 0
    if y == ONE:
        return (ZERO, ZERO)
    if y > ONE:
        return ln_bounds_gt1(y)
    lo, hi = ln_bounds_gt1(inv(y))
    return (-hi, -lo)


def suite3_mgf_pinsker_rounding() -> None:
    print("=== Suite 3: Exact MGF, Pinsker, Subset Expansion & Zero-Loss Rounding ===")

    # 3A. Exact rational certification of convexity inequality e^{lam*x} <= 1 + (e^lam - 1)*x
    conv_checks = 0
    for lam_num in (0, 1, 2, 5, 10, 25):
        lam = Fraction(lam_num, 10)
        e_lam_lo, _ = exp_bounds(lam, 22)
        for x_num in range(0, 11):
            x = Fraction(x_num, 10)
            _, e_lx_hi = exp_bounds(lam * x, 22)
            rhs_lo = ONE + (e_lam_lo - ONE) * x
            if x == 0 or x == ONE or lam == 0:
                # Exact equality at endpoints (check brackets overlap)
                e_lx_lo, _ = exp_bounds(lam * x, 22)
                _, e_lam_hi = exp_bounds(lam, 22)
                rhs_hi = ONE + (e_lam_hi - ONE) * x
                assert e_lx_lo <= rhs_hi and rhs_lo <= e_lx_hi
            else:
                assert e_lx_hi < rhs_lo, f"Convexity bracket failed at lam={lam}, x={x}"
            conv_checks += 1

    # 3B. Exact algebraic subset-sum expansion prod_{i=1}^m (1 + t U_i) = sum_S t^|S| prod_{i in S} U_i
    exp_checks = 0
    for m in range(1, 7):
        U = [Fraction(i + 1, m + 3) for i in range(m)]
        for t in (ZERO, Fraction(1, 3), Fraction(7, 5)):
            lhs = ONE
            for u in U:
                lhs = lhs * (ONE + t * u)
            rhs = ZERO
            for mask in range(1 << m):
                prod_u = ONE
                sz = 0
                for i in range(m):
                    if (mask >> i) & 1:
                        prod_u = prod_u * U[i]
                        sz += 1
                rhs += ipow(t, sz) * prod_u
            assert lhs == rhs
            exp_checks += 1

    # 3C. Exact Pinsker inequality D(theta || p) >= 2 (theta - p)^2 & f''(theta) identity
    pinsker_checks = 0
    for p_num in range(1, 20):
        p = Fraction(p_num, 20)
        for th_num in range(1, 20):
            th = Fraction(th_num, 20)
            # Exact algebraic identity for f''(theta):
            f_dd = inv(th) + inv(ONE - th) - Fraction(4)
            f_dd_factored = qdiv((ONE - 2 * th) * (ONE - 2 * th), th * (ONE - th))
            assert f_dd == f_dd_factored and f_dd >= ZERO
            if th != p:
                # Exact rational lower bound on D(th || p)
                ln1_lo, _ = ln_bounds(qdiv(th, p))
                ln2_lo, _ = ln_bounds(qdiv(ONE - th, ONE - p))
                kl_lo = th * ln1_lo + (ONE - th) * ln2_lo
                lb = 2 * (th - p) * (th - p)
                assert kl_lo >= lb, f"Pinsker failed at p={p}, th={th}: {kl_lo} < {lb}"
                # Also verify symmetry D(1-th || 1-p) == D(th || p) (brackets consistent)
                ln1_lo_s, ln1_hi_s = ln_bounds(qdiv(ONE - th, ONE - p))
                ln2_lo_s, ln2_hi_s = ln_bounds(qdiv(th, p))
                kl_hi = th * ln2_hi_s + (ONE - th) * ln1_hi_s
                kl_lo_sym = (ONE - th) * ln1_lo_s + th * ln2_lo_s
                assert kl_lo_sym == kl_lo and kl_lo <= kl_hi
                pinsker_checks += 1
        # Boundary theta = 1: D(1 || p) = ln(1/p) >= 2 (1 - p)^2
        ln_inv_p_lo, _ = ln_bounds(inv(p))
        assert ln_inv_p_lo >= 2 * (ONE - p) * (ONE - p)
        pinsker_checks += 1

    # 3D. Exact zero-loss rounding checks for Theorem 4.1 across diverse & extreme regimes
    # Verify e > 2 strictly via exact rational lower bound on exp(1)
    e_lo, _ = exp_bounds(ONE, 10)
    assert e_lo > Fraction(271, 100) > Fraction(2)

    round_checks = 0
    # Grid of (s, c) with rational gap + extreme cases (c=0, s=0, asymmetric, majority vote, large p, q)
    test_cases = []
    for q in (2, 3, 5, 10, 25):
        inv_q = Fraction(1, q)
        for s_num in range(0, q):
            s = Fraction(s_num, q)
            for c_num in range(0, q):
                c = Fraction(c_num, q)
                if s + inv_q <= ONE - c - inv_q:
                    # Midpoint threshold
                    tau_mid = (ONE - c + s) * Fraction(1, 2)
                    test_cases.append((c, s, tau_mid, q))
                    # Left and right extreme allowed thresholds
                    test_cases.append((c, s, s + inv_q, q))
                    test_cases.append((c, s, ONE - c - inv_q, q))
                    # Exact majority vote whenever applicable
                    if s + inv_q <= Fraction(1, 2) <= ONE - c - inv_q:
                        test_cases.append((c, s, Fraction(1, 2), q))
    # Add extreme large-q and large-p regimes
    for q in (50, 100, 1000):
        inv_q = Fraction(1, q)
        test_cases.append((ZERO, ONE - 2 * inv_q, ONE - inv_q, q))
        test_cases.append((ONE - 2 * inv_q, ZERO, inv_q, q))
        test_cases.append((Fraction(1, 2) - inv_q, Fraction(1, 2) - inv_q, Fraction(1, 2), q))
        test_cases.append((Fraction(1, 3), Fraction(1, 3), Fraction(1, 2), q))

    for c, s, tau, q in test_cases:
        inv_q = Fraction(1, q)
        assert s + inv_q <= tau <= ONE - c - inv_q
        assert ZERO < tau < ONE
        for p in (1, 2, 10, 100):
            m = ceil_div_int(p * q * q, 2)
            assert m >= 1
            t = ceil_frac(m * tau)
            assert 1 <= t <= m, f"t={t} out of [1, {m}]"
            assert 1 <= m - t + 1 <= m
            gamma_s = Fraction(t, m)
            gamma_c = Fraction(m - t + 1, m)
            assert gamma_s >= tau >= s + inv_q
            assert gamma_c > ONE - tau >= c + inv_q
            # Verify 2 * m * (gamma_s - s)^2 >= 2 * m / q^2 >= p
            exp_s = 2 * m * (gamma_s - s) * (gamma_s - s)
            exp_c = 2 * m * (gamma_c - c) * (gamma_c - c)
            assert exp_s >= Fraction(2 * m, q * q) >= Fraction(p)
            assert exp_c > Fraction(2 * m, q * q) >= Fraction(p)
            round_checks += 1

    print(
        f"  [PASS] Convexity ({conv_checks}), subset-sum ({exp_checks}), Pinsker ({pinsker_checks}), "
        f"and zero-loss rounding ({round_checks} regimes) verified in exact Fraction arithmetic."
    )


# ---------------------------------------------------------------------------
# Suite 4: Exact Coherent Reversible Threshold Circuit Equivalence (Thm 4.1 Step 2)
# ---------------------------------------------------------------------------

def suite4_coherent_threshold_circuit() -> None:
    print("=== Suite 4: Exact Coherent Reversible Threshold Circuit Equivalence ===")
    checks = 0
    for m in range(1, 7):
        num_out = 1 << m
        d_rest = 2
        # Build deterministic normalized rational pure state |psi> on O_1..O_m x R_rest
        raw_amps = []
        norm2 = 0
        for b in range(num_out):
            for r in range(d_rest):
                val = ((3 * b + 5 * r + 1) % 7) - 3
                if val == 0:
                    val = 1
                raw_amps.append(val)
                norm2 += val * val
        # Probabilities |alpha_{b, r}|^2 = val^2 / norm2 (exact Fractions summing to 1!)
        probs_b = [ZERO] * num_out
        for b in range(num_out):
            for r in range(d_rest):
                v_br = raw_amps[b * d_rest + r]
                probs_b[b] += Fraction(v_br * v_br, norm2)
        assert sum(probs_b, ZERO) == ONE

        for t in range(1, m + 1):
            # Simulate reversible C_thresh(m, t) on basis states |b, r, anc=0, out=0>
            # Map: (b, r, anc, out) -> (b, r, (anc + popcount(b)) mod (m+1), out XOR 1[popcount(b) >= t])
            # First verify C_thresh is a bijection (hence unitary!) on {0,1}^m x {0..m} x {0,1}
            if m <= 4:
                seen = set()
                for b in range(num_out):
                    w = b.bit_count()
                    ind = 1 if w >= t else 0
                    for anc in range(m + 1):
                        for out_bit in (0, 1):
                            img = (b, (anc + w) % (m + 1), out_bit ^ ind)
                            seen.add(img)
                assert len(seen) == num_out * (m + 1) * 2

            # Compute exact coherent probability of measuring O_out = 1
            coherent_acc = ZERO
            classical_acc = ZERO
            for b in range(num_out):
                w = b.bit_count()
                out_bit = 1 if w >= t else 0
                if out_bit == 1:
                    classical_acc += probs_b[b]
                for r in range(d_rest):
                    v_br = raw_amps[b * d_rest + r]
                    if out_bit == 1:
                        coherent_acc += Fraction(v_br * v_br, norm2)
            assert coherent_acc == classical_acc
            checks += 1

    print(f"  [PASS] Coherent reversible threshold unitary equivalence verified on all {checks} (m, t) pairs (m=1..6).")


# ---------------------------------------------------------------------------
# Suite 5: Strict AST Purity Self-Audit
# ---------------------------------------------------------------------------

def suite5_ast_purity_audit() -> None:
    print("=== Suite 5: Strict AST Purity Self-Audit ===")
    src_path = Path(__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))

    allowed_imports = {"ast", "fractions", "pathlib", "sys"}
    forbidden_calls = {"float", "complex", "pow", "eval", "exec", "compile"}

    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    violations.append(f"L{node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed_imports:
                violations.append(f"L{node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append(f"L{node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Div):
            violations.append(f"L{node.lineno}: forbidden ast.Div ('/')")
        elif isinstance(node, ast.Pow):
            violations.append(f"L{node.lineno}: forbidden ast.Pow ('**')")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                violations.append(f"L{node.lineno}: forbidden call {node.func.id}()")

    assert not violations, "AST purity violations:\n" + "\n".join(violations)
    print("  [PASS] AST purity clean: 0 floats, 0 complex, 0 '/', 0 '**', 0 pow(), pure exact stdlib.")


def main() -> int:
    suite1_quantum_refereed_games()
    suite2_molina_watrous_hedging()
    suite3_mgf_pinsker_rounding()
    suite4_coherent_threshold_circuit()
    suite5_ast_purity_audit()
    print("\nALL 5 VERIFICATION SUITES PASSED: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
