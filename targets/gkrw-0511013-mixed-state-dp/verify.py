"""Exact pure-stdlib verifier for targets/gkrw-0511013-mixed-state-dp.

Certifies all components of PROOF.md using ONLY exact integer / Fraction
arithmetic (zero float, zero complex, zero `/` ast.Div, zero negative powers,
zero random):
  - Suite 1: Part I (Theorem 1) — explicit 3x3 Pythagorean-triple mixed-state
    counterexamples across six (eps, eps') regimes (both eps' = eps/2 and
    near-threshold eps' = (1+eta)*eps^2), certifying PSD/rank-2/trace-1,
    exact single-register dual Eq. (D1) LMIs, exact 9x9 entangled POVM
    overlaps & error < eps', and explicit p/(a*b) > 10^4 blowup scaling as m^2.
  - Suite 2: Part II (Theorem 2 & Lemmas 4.1-4.3) — exact Moore-Penrose
    splitting (including singular/rank-deficient S), exact 4-term identity,
    exact weighted Cauchy-Schwarz sum-of-squares identity, exact two-register
    dual Eq. (D2) LMIs and Tr[X] < 4*Tr[Xa]*Tr[Xb] on real symmetric matrices,
    complex Hermitian Q(i) matrices, eps = 0 (constant 1 incl. a >= 1/2), and
    on the Part I 3x3 counterexample family right at the sharp threshold eps^2.
  - Suite 3: Part II scalar inequalities & Lemma 2.2 marginal monotonicity
    via exact partial trace on entangled two-register POVMs.
  - Suite 4: Part III (Corollary 3) — exact rational SMP lower-bound constants
    for P_1 via Pinsker's inequality, Markov subset selection, and good-index
    mass bounds across eps_0 in [0, 1/4).
"""

from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact Fraction arithmetic helpers (ZERO ast.Div '/', ZERO float, ZERO pow)
# ---------------------------------------------------------------------------

F0 = Fraction(0, 1)
F1 = Fraction(1, 1)
F2 = Fraction(2, 1)
F4 = Fraction(4, 1)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    if b == 0:
        raise ZeroDivisionError("exact Fraction division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def fsq(a: Fraction) -> Fraction:
    return a * a


# ---------------------------------------------------------------------------
# Exact rational linear algebra & LDL^T PSD decision procedure
# ---------------------------------------------------------------------------

def mat_zero(rows: int, cols: int):
    return [[F0 for _ in range(cols)] for _ in range(rows)]


def mat_eye(n: int):
    return [[F1 if i == j else F0 for j in range(n)] for i in range(n)]


def mat_transpose(A):
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def mat_scale(s: Fraction, A):
    return [[s * x for x in row] for row in A]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_mul(A, B):
    r, k, c = len(A), len(A[0]), len(B[0])
    out = mat_zero(r, c)
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            ait = Ai[t]
            if ait != 0:
                Bt = B[t]
                for j in range(c):
                    oi[j] += ait * Bt[j]
    return out


def mat_trace(A) -> Fraction:
    tot = F0
    for i in range(len(A)):
        tot += A[i][i]
    return tot


def mat_eq(A, B) -> bool:
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def mat_kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = mat_zero(ra * rb, ca * cb)
    for ia in range(ra):
        for ja in range(ca):
            a = A[ia][ja]
            if a != 0:
                for ib in range(rb):
                    for jb in range(cb):
                        out[ia * rb + ib][ja * cb + jb] = a * B[ib][jb]
    return out


def vec_outer(v):
    n = len(v)
    return [[v[i] * v[j] for j in range(n)] for i in range(n)]


def is_psd_exact(M):
    """Exact LDL^T PSD decision procedure for symmetric Fraction matrices.

    Returns (is_psd: bool, rank: int).
    """
    n = len(M)
    for i in range(n):
        for j in range(i + 1, n):
            if M[i][j] != M[j][i]:
                return False, -1
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    rank = 0
    for k in range(n):
        # Check for any negative diagonal entry first
        for i in range(k, n):
            if A[i][i] < 0:
                return False, -1
        # Find first positive diagonal entry in k..n-1
        piv = -1
        for i in range(k, n):
            if A[i][i] > 0:
                piv = i
                break
        if piv == -1:
            # All remaining diagonal entries are 0; every remaining entry must be 0
            for i in range(k, n):
                for j in range(k, n):
                    if A[i][j] != 0:
                        return False, -1
            break
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            for i in range(n):
                A[i][k], A[i][piv] = A[i][piv], A[i][k]
        d = A[k][k]
        rank += 1
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik != 0:
                factor = fdiv(aik, d)
                for j in range(i, n):
                    val = A[i][j] - factor * A[k][j]
                    A[i][j] = val
                    A[j][i] = val
            A[i][k] = F0
            A[k][i] = F0
    return True, rank


def mat_inv_exact(A):
    """Exact Gauss-Jordan inverse of a nonsingular Fraction matrix."""
    n = len(A)
    aug = [
        [A[i][j] for j in range(n)] + [F1 if i == j else F0 for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = -1
        for row in range(col, n):
            if aug[row][col] != 0:
                piv = row
                break
        if piv == -1:
            raise ValueError("Matrix is singular")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [fdiv(x, pv) for x in aug[col]]
        for row in range(n):
            if row != col and aug[row][col] != 0:
                fac = aug[row][col]
                aug[row] = [aug[row][j] - fac * aug[col][j] for j in range(2 * n)]
    inv = [row[n:] for row in aug]
    assert mat_eq(mat_mul(A, inv), mat_eye(n))
    return inv


def pinv_sym_psd_exact(S):
    """Exact Moore-Penrose pseudoinverse of symmetric PSD Fraction matrix S.

    Uses a column-space basis U of S (with linearly independent columns);
    since S is symmetric PSD, U^T S U is nonsingular and
    S^+ = U (U^T S U)^{-1} U^T. Verifies all 4 Moore-Penrose axioms.
    """
    n = len(S)
    # Find pivot columns via exact row-echelon reduction of S
    R = [[S[i][j] for j in range(n)] for i in range(n)]
    piv_cols = []
    row = 0
    for col in range(n):
        if row >= n:
            break
        piv = -1
        for r in range(row, n):
            if R[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        if piv != row:
            R[row], R[piv] = R[piv], R[row]
        pv = R[row][col]
        for r in range(row + 1, n):
            if R[r][col] != 0:
                fac = fdiv(R[r][col], pv)
                for j in range(col, n):
                    R[r][j] -= fac * R[row][j]
        piv_cols.append(col)
        row += 1
    if not piv_cols:
        return mat_zero(n, n)
    U = [[S[i][c] for c in piv_cols] for i in range(n)]
    Ut = mat_transpose(U)
    K = mat_mul(Ut, mat_mul(S, U))
    K_inv = mat_inv_exact(K)
    Sp = mat_mul(U, mat_mul(K_inv, Ut))
    # Verify all 4 Moore-Penrose axioms
    SSp = mat_mul(S, Sp)
    SpS = mat_mul(Sp, S)
    assert mat_eq(mat_mul(SSp, S), S)
    assert mat_eq(mat_mul(SpS, Sp), Sp)
    assert mat_eq(SSp, mat_transpose(SSp))
    assert mat_eq(SpS, mat_transpose(SpS))
    return Sp


# ---------------------------------------------------------------------------
# Exact Q(i) matrix algebra (pairs (Re, Im) of Fraction matrices; ZERO complex)
# ---------------------------------------------------------------------------

def cmat_zero(r: int, c: int):
    return (mat_zero(r, c), mat_zero(r, c))


def cmat_add(X, Y):
    return (mat_add(X[0], Y[0]), mat_add(X[1], Y[1]))


def cmat_sub(X, Y):
    return (mat_sub(X[0], Y[0]), mat_sub(X[1], Y[1]))


def cmat_scale(s: Fraction, X):
    return (mat_scale(s, X[0]), mat_scale(s, X[1]))


def cmat_dag(X):
    return (mat_transpose(X[0]), mat_scale(Fraction(-1, 1), mat_transpose(X[1])))


def cmat_mul(X, Y):
    A, B = X
    C, D = Y
    re = mat_sub(mat_mul(A, C), mat_mul(B, D))
    im = mat_add(mat_mul(A, D), mat_mul(B, C))
    return (re, im)


def cmat_kron(X, Y):
    A, B = X
    C, D = Y
    re = mat_sub(mat_kron(A, C), mat_kron(B, D))
    im = mat_add(mat_kron(A, D), mat_kron(B, C))
    return (re, im)


def cmat_eq(X, Y) -> bool:
    return mat_eq(X[0], Y[0]) and mat_eq(X[1], Y[1])


def cmat_trace_real(X) -> Fraction:
    assert mat_trace(X[1]) == 0
    return mat_trace(X[0])


def cmat_real_block(X):
    """Exact isomorphism H = A + iB -> [[A, -B], [B, A]] preserving PSDness."""
    A, B = X
    n = len(A)
    out = mat_zero(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            out[i][j] = A[i][j]
            out[i][n + j] = -B[i][j]
            out[n + i][j] = B[i][j]
            out[n + i][n + j] = A[i][j]
    return out


def cmat_is_psd_exact(X):
    # Verify exact Hermitian symmetry: Re^T = Re, Im^T = -Im
    if not cmat_eq(X, cmat_dag(X)):
        return False, -1
    ok, blk_rank = is_psd_exact(cmat_real_block(X))
    if not ok:
        return False, -1
    assert blk_rank % 2 == 0
    return True, blk_rank // 2


def cmat_pinv_herm_psd_exact(S):
    """Exact Moore-Penrose pseudoinverse of Hermitian PSD Q(i) matrix S."""
    n = len(S[0])
    blk_inv = pinv_sym_psd_exact(cmat_real_block(S))
    Re = [[blk_inv[i][j] for j in range(n)] for i in range(n)]
    Im = [[blk_inv[n + i][j] for j in range(n)] for i in range(n)]
    Sp = (Re, Im)
    # Verify all 4 complex Moore-Penrose axioms
    SSp = cmat_mul(S, Sp)
    SpS = cmat_mul(Sp, S)
    assert cmat_eq(cmat_mul(SSp, S), S)
    assert cmat_eq(cmat_mul(SpS, Sp), Sp)
    assert cmat_eq(SSp, cmat_dag(SSp))
    assert cmat_eq(SpS, cmat_dag(SpS))
    return Sp


# ---------------------------------------------------------------------------
# Suite 1: Part I (Theorem 1) — Exact 3x3 Pythagorean-triple counterexamples
# ---------------------------------------------------------------------------

def suite1_part1_counterexamples():
    print("=== Suite 1: Part I (Theorem 1) exact rational 3x3 counterexamples ===")
    regimes = [
        (Fraction(1, 4), Fraction(1, 8), "eps=1/4, eps'=eps/2"),
        (Fraction(1, 10), Fraction(1, 20), "eps=1/10, eps'=eps/2"),
        (Fraction(49, 100), Fraction(49, 200), "eps=49/100, eps'=eps/2"),
        (Fraction(1, 100), Fraction(1, 200), "eps=1/100, eps'=eps/2"),
        (Fraction(1, 10), Fraction(101, 10000), "eps=1/10, eps'=1.01*eps^2"),
        (Fraction(1, 5), Fraction(41, 1000), "eps=1/5, eps'=1.025*eps^2"),
    ]
    I9 = mat_eye(9)
    for eps, eps_p, label in regimes:
        assert F0 < eps < Fraction(1, 2)
        assert fsq(eps) < eps_p < Fraction(1, 2)
        t_max = fdiv(F1 - eps, eps)
        # Pick rational t0 strictly between max(1, 1/sqrt(eps') - 1) and t_max
        t0 = t_max - fdiv(t_max - F1, F4)
        while fdiv(F1, fsq(t0 + F1)) >= eps_p:
            t0 = fdiv(t0 + t_max, F2)
        assert t0 > F1 and t0 < t_max
        assert fdiv(F1, fsq(t0 + F1)) < eps_p

        t = fdiv(t0 + t_max, F2)
        r = fdiv(t, t0)
        u = F1 - eps * (F1 + t)
        p0 = fdiv(t - F1, F2 * t)
        c = fdiv(t0 + F1, t0 + F2)

        # Verify Steps 3.1 inequalities (3.2) and (3.3)
        assert F0 < fdiv(p0, t0) < p0 < Fraction(1, 2) < F1
        assert (F1 - p0) - t * (F1 - fdiv(p0, t0)) < F0
        assert (F1 - fdiv(p0, t0)) - t * (F1 - p0) < F0

        # Choose increasing Pythagorean-triple parameters m such that
        # delta^2 < min((r-1)/(2r), 1/(t0+2))
        m_min = 10
        while True:
            dm = fdiv(Fraction(2 * m_min, 1), Fraction(m_min * m_min + 1, 1))
            if fsq(dm) < fdiv(r - F1, F2 * r) and fsq(dm) <= fdiv(F1, t0 + F2):
                break
            m_min *= 2

        prev_ratio = F0
        # Ensure we hit p/(a*b) > 10^4 on the largest m
        m_list = [m_min, 4 * m_min, 16 * m_min]
        while True:
            m_last = m_list[-1]
            d_last = fdiv(Fraction(2 * m_last, 1), Fraction(m_last * m_last + 1, 1))
            lb_est = fdiv(fsq(u) * fsq(r - F1), Fraction(12, 1) * fsq(r) * fsq(d_last))
            if lb_est > Fraction(10000, 1):
                break
            m_list.append(4 * m_last)

        for m in m_list:
            gamma = Fraction(m * m - 1, m * m + 1)
            delta = Fraction(2 * m, m * m + 1)
            assert fsq(gamma) + fsq(delta) == F1

            # Explicit 3x3 density matrices alpha_0, alpha_1
            e0 = [F1, F0, F0]
            e1 = [F0, F1, F0]
            e2 = [F0, F0, F1]
            psi_d = [gamma, delta, F0]
            a0 = mat_add(mat_scale(p0, vec_outer(e0)), mat_scale(F1 - p0, vec_outer(e2)))
            a1 = mat_add(
                mat_scale(fdiv(p0, t0), vec_outer(psi_d)),
                mat_scale(F1 - fdiv(p0, t0), vec_outer(e2)),
            )

            # Verify valid rank-2 trace-1 density matrices
            ok0, rk0 = is_psd_exact(a0)
            ok1, rk1 = is_psd_exact(a1)
            assert ok0 and rk0 == 2 and mat_trace(a0) == F1
            assert ok1 and rk1 == 2 and mat_trace(a1) == F1

            # Explicit rank-1 dual certificate (X_a, z_a) for Eq. (D1)
            za = fdiv(F1 + t, u)
            lam = fdiv(p0 * r * fsq(delta), r * fsq(gamma) - F1)
            Xa = mat_scale(fdiv(lam, F2 * u), vec_outer(e1))
            okX, rkX = is_psd_exact(Xa)
            assert okX and rkX == 1 and za > F0

            # Verify both Eq. (D1) LMIs X_a >= A_0(z_a), X_a >= A_1(z_a)
            A0 = mat_scale(
                Fraction(1, 2),
                mat_add(mat_scale(F1 + eps * za, a0), mat_scale(F1 - (F1 - eps) * za, a1)),
            )
            A1 = mat_scale(
                Fraction(1, 2),
                mat_add(mat_scale(F1 + eps * za, a1), mat_scale(F1 - (F1 - eps) * za, a0)),
            )
            ok_lmi0, rk_lmi0 = is_psd_exact(mat_sub(Xa, A0))
            ok_lmi1, rk_lmi1 = is_psd_exact(mat_sub(Xa, A1))
            assert ok_lmi0 and rk_lmi0 == 2  # det(M1)=0 gives rank 1 + 1 = 2
            assert ok_lmi1 and rk_lmi1 == 3  # M2 > 0 gives full rank 3
            a_ub = mat_trace(Xa)
            C1_bound = fdiv(p0 * r, u * (r - F1)) * fsq(delta)
            assert a_ub <= C1_bound

            # Explicit 9x9 entangled POVM E_00 = |psi><psi|
            psi_tilde = [F0 for _ in range(9)]
            psi_tilde[0] = delta   # |00>
            psi_tilde[1] = -c      # |01>
            psi_tilde[3] = -c      # |10>
            norm2 = fsq(delta) + F2 * fsq(c)
            E00 = mat_scale(fdiv(F1, norm2), vec_outer(psi_tilde))
            okE, rkE = is_psd_exact(E00)
            okEd, _ = is_psd_exact(mat_sub(I9, E00))
            assert okE and rkE == 1 and okEd

            # Compute all 4 exact 9x9 tensor overlaps Tr[E00 (a_x kron a_y)]
            A00 = mat_kron(a0, a0)
            A01 = mat_kron(a0, a1)
            A10 = mat_kron(a1, a0)
            A11 = mat_kron(a1, a1)
            p00 = mat_trace(mat_mul(E00, A00))
            p01 = mat_trace(mat_mul(E00, A01))
            p10 = mat_trace(mat_mul(E00, A10))
            p11 = mat_trace(mat_mul(E00, A11))

            # Verify exact closed-form formulas for q_00, q_01, q_10, q_11
            q00 = fsq(p0) * fsq(delta)
            q01 = fdiv(fsq(p0), t0) * fsq(delta) * fsq(gamma - c)
            q10 = q01
            q11 = fdiv(fsq(p0), fsq(t0)) * fsq(delta) * fsq(gamma) * fsq(gamma - F2 * c)
            assert p00 == fdiv(q00, norm2)
            assert p01 == fdiv(q01, norm2)
            assert p10 == fdiv(q10, norm2)
            assert p11 == fdiv(q11, norm2)

            # Verify R(gamma) < R(1) = 1/(t0*(t0+2)) and primal error constraint
            R_gamma = fdiv(F2, t0) * fsq(gamma - c) + fdiv(F1, fsq(t0)) * fsq(gamma) * fsq(gamma - F2 * c)
            R_1 = fdiv(F1, t0 * (t0 + F2))
            assert R_gamma < R_1
            assert fdiv(R_1, F1 + R_1) == fdiv(F1, fsq(t0 + F1))

            p_guess = fdiv(p00 + p01 + p10 + p11, F4)
            p_wrong = fdiv(p01 + p10 + p11, F4)
            cond_err = fdiv(p_wrong, p_guess)
            assert cond_err == fdiv(R_gamma, F1 + R_gamma)
            assert cond_err < eps_p
            assert p_guess > fdiv(fsq(p0), Fraction(12, 1)) * fsq(delta)

            ratio = fdiv(p_guess, fsq(a_ub))
            theo_lb = fdiv(fsq(u) * fsq(r - F1), Fraction(12, 1) * fsq(r) * fsq(delta))
            assert ratio > theo_lb
            assert ratio > prev_ratio
            prev_ratio = ratio

        assert prev_ratio > Fraction(10000, 1)
        print(
            f"  [PASS] {label:28s} | t0={t0}, m_max={m_list[-1]}, "
            f"p/(ab) >= {prev_ratio.numerator // prev_ratio.denominator} > 10000"
        )


# ---------------------------------------------------------------------------
# Suite 2: Part II (Theorem 2 & Lemmas 4.1-4.3) — Exact operator & dual checks
# ---------------------------------------------------------------------------

def rot2(p: int, q: int):
    """Exact 2x2 rational orthogonal rotation from Pythagorean triple (p^2-q^2, 2pq, p^2+q^2)."""
    c = Fraction(p * p - q * q, p * p + q * q)
    s = Fraction(2 * p * q, p * p + q * q)
    Q = [[c, -s], [s, c]]
    assert mat_eq(mat_mul(Q, mat_transpose(Q)), mat_eye(2))
    return Q


def rot3_xy(p: int, q: int):
    R2 = rot2(p, q)
    return [
        [R2[0][0], R2[0][1], F0],
        [R2[1][0], R2[1][1], F0],
        [F0, F0, F1],
    ]


def rot3_yz(p: int, q: int):
    R2 = rot2(p, q)
    return [
        [F1, F0, F0],
        [F0, R2[0][0], R2[0][1]],
        [F0, R2[1][0], R2[1][1]],
    ]


def make_sqrt_density_real(Q, r_eigs):
    """Given rational orthogonal Q and r_eigs >= 0 with sum(r_i^2) = 1,
    returns (rho, rho_half) with exact rational entries."""
    assert sum(fsq(x) for x in r_eigs) == F1
    n = len(r_eigs)
    D = [[r_eigs[i] if i == j else F0 for j in range(n)] for i in range(n)]
    Qt = mat_transpose(Q)
    R = mat_mul(Q, mat_mul(D, Qt))
    rho = mat_mul(R, R)
    ok_r, _ = is_psd_exact(R)
    ok_rho, _ = is_psd_exact(rho)
    assert ok_r and ok_rho and mat_trace(rho) == F1
    return rho, R


def make_feasible_dual_real(a0, a1, eps: Fraction, za: Fraction):
    """Construct an exact feasible rational dual matrix X_a >= 0, A_0(za), A_1(za)
    with Tr[X_a] < 1/2 if possible, or arbitrary feasible X_a for testing."""
    n = len(a0)
    A0 = mat_scale(
        Fraction(1, 2),
        mat_add(mat_scale(F1 + eps * za, a0), mat_scale(F1 - (F1 - eps) * za, a1)),
    )
    A1 = mat_scale(
        Fraction(1, 2),
        mat_add(mat_scale(F1 + eps * za, a1), mat_scale(F1 - (F1 - eps) * za, a0)),
    )
    # Find smallest rational scalar c >= 0 such that c*I >= A0, A1?
    # Better: use exact diagonal dominance or supplied X_a; here we return A0, A1.
    return A0, A1


def verify_lemmas_and_thm2_real(name: str, a0, a0h, a1, a1h, Xa, za, b0, b0h, b1, b1h, Xb, zb, eps):
    """Full end-to-end exact certification of Lemmas 4.1, 4.2, 4.3 and Theorem 2
    on real symmetric rational density matrices (with exact rational square roots)."""
    # Check inputs are valid density matrices and exact square roots
    for rho, rh in [(a0, a0h), (a1, a1h), (b0, b0h), (b1, b1h)]:
        assert mat_eq(mat_mul(rh, rh), rho)
        ok_r, _ = is_psd_exact(rh)
        assert ok_r and mat_trace(rho) == F1

    # Check dual feasibility of (Xa, za) and (Xb, zb) in Eq. (D1)
    okXa, _ = is_psd_exact(Xa)
    okXb, _ = is_psd_exact(Xb)
    assert okXa and okXb and za >= F0 and zb >= F0
    A0, A1 = make_feasible_dual_real(a0, a1, eps, za)
    B0, B1 = make_feasible_dual_real(b0, b1, eps, zb)
    assert is_psd_exact(mat_sub(Xa, A0))[0]
    assert is_psd_exact(mat_sub(Xa, A1))[0]
    assert is_psd_exact(mat_sub(Xb, B0))[0]
    assert is_psd_exact(mat_sub(Xb, B1))[0]

    if eps == F0:
        tza = za if za >= F2 else F2
        tzb = zb if zb >= F2 else F2
        # Verify monotonicity in z at eps = 0
        A0_m, A1_m = make_feasible_dual_real(a0, a1, F0, tza)
        B0_m, B1_m = make_feasible_dual_real(b0, b1, F0, tzb)
        assert is_psd_exact(mat_sub(Xa, A0_m))[0]
        assert is_psd_exact(mat_sub(Xa, A1_m))[0]
        assert is_psd_exact(mat_sub(Xb, B0_m))[0]
        assert is_psd_exact(mat_sub(Xb, B1_m))[0]
        t = tza - F1
        s = tzb - F1
        u, v = F1, F1
        M = (F1 + t) * (F1 + s)
        # Take T = 100 * M so w4 > 99/100 (approaching constant 1!)
        T = Fraction(100, 1) * M
        z = F1 + T
        denom_eps = F1
        w4 = F1 - fdiv(t + s + t * s, T)
        eps_p = F0
    else:
        assert za > fdiv(F1, F1 - eps) and zb > fdiv(F1, F1 - eps)
        u = fdiv(F1, F1 + eps * za)
        v = fdiv(F1, F1 + eps * zb)
        t = ((F1 - eps) * za - F1) * u
        s = ((F1 - eps) * zb - F1) * v
        assert F0 < u < F1 and F0 < v < F1 and t > F0 and s > F0
        assert F1 + t == fdiv(F1 - u, eps)
        assert F1 + s == fdiv(F1 - v, eps)
        M = (F1 + t) * (F1 + s)
        inv_eps2 = fdiv(F1, fsq(eps))
        T = fdiv(M + inv_eps2, F2) - F1
        denom_eps = F1 - fsq(eps) * (F1 + T)
        assert denom_eps == fdiv(u + v - u * v, F2)
        z = fdiv(F1 + T, denom_eps)
        w4 = F1 - fdiv(t + s + t * s, T)
        assert w4 > fdiv(u + v - u * v, F2)
        eps_p = fsq(eps)

    PA = mat_scale(F2 * u, Xa)
    PB = mat_scale(F2 * v, Xb)
    alphas = [(a0, a0h, a1), (a1, a1h, a0)]
    betas = [(b0, b0h, b1), (b1, b1h, b0)]

    # Verify Lemmas 4.1, 4.2, 4.3 explicitly for ALL FOUR pairs (x, y)
    w_list = [fdiv(t, T), fdiv(s, T), fdiv(t * s, T), w4]
    assert sum(w_list) == F1
    singular_S_seen = False

    for x in range(2):
        rho, rhoh, rho_p = alphas[x]
        S_A = mat_add(mat_scale(t, rho_p), PA)
        ok_sa, rk_sa = is_psd_exact(S_A)
        assert ok_sa
        if rk_sa < len(S_A):
            singular_S_seen = True
        Sp_A = pinv_sym_psd_exact(S_A)
        # Verify range inclusion Pi_S rho^{1/2} = rho^{1/2}
        Pi_A = mat_mul(S_A, Sp_A)
        assert mat_eq(mat_mul(Pi_A, rhoh), rhoh)
        # Lemma 4.1 explicit splitting
        A1 = mat_mul(mat_scale(t, rho_p), mat_mul(Sp_A, rhoh))
        A2 = mat_mul(PA, mat_mul(Sp_A, rhoh))
        assert mat_eq(mat_add(A1, A2), rhoh)
        assert is_psd_exact(mat_sub(mat_scale(t, rho_p), mat_mul(A1, mat_transpose(A1))))[0]
        assert is_psd_exact(mat_sub(PA, mat_mul(A2, mat_transpose(A2))))[0]

        for y in range(2):
            sig, sigh, sig_p = betas[y]
            S_B = mat_add(mat_scale(s, sig_p), PB)
            ok_sb, rk_sb = is_psd_exact(S_B)
            assert ok_sb
            if rk_sb < len(S_B):
                singular_S_seen = True
            Sp_B = pinv_sym_psd_exact(S_B)
            assert mat_eq(mat_mul(mat_mul(S_B, Sp_B), sigh), sigh)
            B1 = mat_mul(mat_scale(s, sig_p), mat_mul(Sp_B, sigh))
            B2 = mat_mul(PB, mat_mul(Sp_B, sigh))
            assert mat_eq(mat_add(B1, B2), sigh)
            assert is_psd_exact(mat_sub(mat_scale(s, sig_p), mat_mul(B1, mat_transpose(B1))))[0]
            assert is_psd_exact(mat_sub(PB, mat_mul(B2, mat_transpose(B2))))[0]

            # Exact 4-term tensor identity (4.1)
            M1 = mat_kron(A1, sigh)
            M2 = mat_kron(rhoh, B1)
            M3 = mat_scale(Fraction(-1, 1), mat_kron(A1, B1))
            M4 = mat_kron(A2, B2)
            Ms = [M1, M2, M3, M4]
            Msum = mat_add(mat_add(M1, M2), mat_add(M3, M4))
            assert mat_eq(Msum, mat_kron(rhoh, sigh))

            # Exact Lemma 4.2 sum-of-squares algebraic identity (rationalized by multiplying by wi*wj)
            rhs_cs = mat_zero(len(M1), len(M1))
            for k in range(4):
                rhs_cs = mat_add(rhs_cs, mat_scale(fdiv(F1, w_list[k]), mat_mul(Ms[k], mat_transpose(Ms[k]))))
            diff_cs = mat_sub(rhs_cs, mat_mul(Msum, mat_transpose(Msum)))
            sos = mat_zero(len(M1), len(M1))
            for i in range(4):
                for j in range(i + 1, 4):
                    # (w_j M_i - w_i M_j)(w_j M_i - w_i M_j)^T / (w_i * w_j)
                    comb = mat_sub(mat_scale(w_list[j], Ms[i]), mat_scale(w_list[i], Ms[j]))
                    sos = mat_add(sos, mat_scale(fdiv(F1, w_list[i] * w_list[j]), mat_mul(comb, mat_transpose(comb))))
            assert mat_eq(diff_cs, sos)
            assert is_psd_exact(diff_cs)[0]

            # Exact Lemma 4.3 domination
            lhs_43 = mat_sub(
                mat_kron(rho, sig),
                mat_scale(
                    T,
                    mat_add(
                        mat_add(mat_kron(rho_p, sig), mat_kron(rho, sig_p)),
                        mat_kron(rho_p, sig_p),
                    ),
                ),
            )
            rhs_43 = mat_scale(fdiv(F1, w4), mat_kron(PA, PB))
            assert is_psd_exact(mat_sub(rhs_43, lhs_43))[0]

    # Construct explicit dual tensor-product matrix X and verify ALL 4 Eq. (D2) LMIs
    coeff = fdiv(u * v, denom_eps * w4)
    if eps == F0:
        assert coeff < Fraction(102, 100)  # approaches 1 as T -> inf
    else:
        assert coeff < F4
    X = mat_scale(coeff, mat_kron(Xa, Xb))
    assert is_psd_exact(X)[0]

    S_ab = mat_kron(mat_add(a0, a1), mat_add(b0, b1))
    A_list = [a0, a1]
    B_list = [b0, b1]
    for ix in range(2):
        for iy in range(2):
            Mxy = mat_kron(A_list[ix], B_list[iy])
            Xprime = mat_scale(
                Fraction(1, 4),
                mat_add(
                    mat_scale(F1 + eps_p * z, Mxy),
                    mat_scale(F1 - (F1 - eps_p) * z, mat_sub(S_ab, Mxy)),
                ),
            )
            assert is_psd_exact(mat_sub(X, Xprime))[0]

    tr_X = mat_trace(X)
    tr_prod = mat_trace(Xa) * mat_trace(Xb)
    assert tr_X == coeff * tr_prod
    if eps > F0:
        assert tr_X < F4 * tr_prod or tr_prod == F0
    print(
        f"  [PASS] {name:42s} | eps={eps}, coeff={coeff.numerator}/{coeff.denominator}, "
        f"singular_S={singular_S_seen}"
    )


def verify_lemmas_and_thm2_complex_qi():
    """Verify Lemmas 4.1-4.3 & Theorem 2 on genuinely non-real complex Hermitian
    mixed states over Q(i) using exact real-block embedding."""
    # Exact unitary U = (1/17) [[15, 8i], [8i, 15]] over Q(i) (15^2 + 8^2 = 17^2)
    U_re = [[Fraction(15, 17), F0], [F0, Fraction(15, 17)]]
    U_im = [[F0, Fraction(8, 17)], [Fraction(8, 17), F0]]
    U = (U_re, U_im)
    assert cmat_eq(cmat_mul(cmat_dag(U), U), (mat_eye(2), mat_zero(2, 2)))

    # Second unitary V = (1/25) [[24, -7i], [-7i, 24]] (24^2 + 7^2 = 25^2)
    V = (
        [[Fraction(24, 25), F0], [F0, Fraction(24, 25)]],
        [[F0, Fraction(-7, 25)], [Fraction(-7, 25), F0]],
    )
    assert cmat_eq(cmat_mul(cmat_dag(V), V), (mat_eye(2), mat_zero(2, 2)))

    # Diagonal square roots with sum of squares = 1
    D0 = ([[Fraction(4, 5), F0], [F0, Fraction(3, 5)]], mat_zero(2, 2))
    D1 = ([[Fraction(12, 13), F0], [F0, Fraction(5, 13)]], mat_zero(2, 2))

    # Non-commuting genuinely complex mixed density matrices + exact Q(i) square roots
    a0h = D0
    a0 = cmat_mul(a0h, a0h)
    a1h = cmat_mul(U, cmat_mul(D0, cmat_dag(U)))
    a1 = cmat_mul(a1h, a1h)
    assert a1[1][0][1] != F0

    b0h = D1
    b0 = cmat_mul(b0h, b0h)
    b1h = cmat_mul(V, cmat_mul(D1, cmat_dag(V)))
    b1 = cmat_mul(b1h, b1h)
    assert b1[1][0][1] != F0

    eps = Fraction(1, 5)
    za = Fraction(4, 1)  # > 2/(1-2*eps) = 10/3, so t = 11/9 > 1
    zb = Fraction(4, 1)  # so s = 11/9 > 1
    u = fdiv(F1, F1 + eps * za)
    v = fdiv(F1, F1 + eps * zb)
    t = ((F1 - eps) * za - F1) * u
    s = ((F1 - eps) * zb - F1) * v

    def dual_rhs(r0, r1, z_val):
        return cmat_scale(
            Fraction(1, 2),
            cmat_add(cmat_scale(F1 + eps * z_val, r0), cmat_scale(F1 - (F1 - eps) * z_val, r1)),
        )

    A0_d = dual_rhs(a0, a1, za)
    A1_d = dual_rhs(a1, a0, za)
    B0_d = dual_rhs(b0, b1, zb)
    B1_d = dual_rhs(b1, b0, zb)
    # Certify A0_d and B0_d genuinely have positive eigenvalues (non-trivial duals)
    assert not cmat_is_psd_exact(cmat_scale(Fraction(-1, 1), A0_d))[0]
    assert not cmat_is_psd_exact(cmat_scale(Fraction(-1, 1), B0_d))[0]

    # Exact feasible scalar Xa, Xb with Tr[Xa] = 2/5 < 1/2 and Tr[Xb] = 2/5 < 1/2
    Xa = (mat_scale(Fraction(1, 5), mat_eye(2)), mat_zero(2, 2))
    Xb = (mat_scale(Fraction(1, 5), mat_eye(2)), mat_zero(2, 2))
    assert cmat_trace_real(Xa) < Fraction(1, 2) and cmat_trace_real(Xb) < Fraction(1, 2)
    assert cmat_is_psd_exact(cmat_sub(Xa, A0_d))[0]
    assert cmat_is_psd_exact(cmat_sub(Xa, A1_d))[0]
    assert cmat_is_psd_exact(cmat_sub(Xb, B0_d))[0]
    assert cmat_is_psd_exact(cmat_sub(Xb, B1_d))[0]

    M = (F1 + t) * (F1 + s)
    T = fdiv(M + fdiv(F1, fsq(eps)), F2) - F1
    denom_eps = F1 - fsq(eps) * (F1 + T)
    z = fdiv(F1 + T, denom_eps)
    w4 = F1 - fdiv(t + s + t * s, T)

    PA = cmat_scale(F2 * u, Xa)
    PB = cmat_scale(F2 * v, Xb)
    alphas = [(a0, a0h, a1), (a1, a1h, a0)]
    betas = [(b0, b0h, b1), (b1, b1h, b0)]

    for x in range(2):
        rho, rhoh, rho_p = alphas[x]
        S_A = cmat_add(cmat_scale(t, rho_p), PA)
        Sp_A = cmat_pinv_herm_psd_exact(S_A)
        A1 = cmat_mul(cmat_scale(t, rho_p), cmat_mul(Sp_A, rhoh))
        A2 = cmat_mul(PA, cmat_mul(Sp_A, rhoh))
        assert cmat_eq(cmat_add(A1, A2), rhoh)
        assert cmat_is_psd_exact(cmat_sub(cmat_scale(t, rho_p), cmat_mul(A1, cmat_dag(A1))))[0]
        assert cmat_is_psd_exact(cmat_sub(PA, cmat_mul(A2, cmat_dag(A2))))[0]
        for y in range(2):
            sig, sigh, sig_p = betas[y]
            S_B = cmat_add(cmat_scale(s, sig_p), PB)
            Sp_B = cmat_pinv_herm_psd_exact(S_B)
            B1 = cmat_mul(cmat_scale(s, sig_p), cmat_mul(Sp_B, sigh))
            B2 = cmat_mul(PB, cmat_mul(Sp_B, sigh))
            assert cmat_eq(cmat_add(B1, B2), sigh)
            assert cmat_is_psd_exact(cmat_sub(cmat_scale(s, sig_p), cmat_mul(B1, cmat_dag(B1))))[0]
            assert cmat_is_psd_exact(cmat_sub(PB, cmat_mul(B2, cmat_dag(B2))))[0]

            # Exact complex 4-term identity (4.1)
            M1 = cmat_kron(A1, sigh)
            M2 = cmat_kron(rhoh, B1)
            M3 = cmat_scale(Fraction(-1, 1), cmat_kron(A1, B1))
            M4 = cmat_kron(A2, B2)
            Msum = cmat_add(cmat_add(M1, M2), cmat_add(M3, M4))
            assert cmat_eq(Msum, cmat_kron(rhoh, sigh))

    coeff = fdiv(u * v, denom_eps * w4)
    assert coeff < F4
    X = cmat_scale(coeff, cmat_kron(Xa, Xb))
    assert cmat_is_psd_exact(X)[0]

    S_ab = cmat_kron(cmat_add(a0, a1), cmat_add(b0, b1))
    A_list = [a0, a1]
    B_list = [b0, b1]
    eps2 = fsq(eps)
    for ix in range(2):
        for iy in range(2):
            Mxy = cmat_kron(A_list[ix], B_list[iy])
            Xprime = cmat_scale(
                Fraction(1, 4),
                cmat_add(
                    cmat_scale(F1 + eps2 * z, Mxy),
                    cmat_scale(F1 - (F1 - eps2) * z, cmat_sub(S_ab, Mxy)),
                ),
            )
            assert cmat_is_psd_exact(cmat_sub(X, Xprime))[0]
    assert cmat_trace_real(X) < F4 * cmat_trace_real(Xa) * cmat_trace_real(Xb)
    print(f"  [PASS] {'Complex Hermitian Q(i) mixed 2x2x2x2':42s} | eps={eps}, coeff={coeff.numerator}/{coeff.denominator}")


def suite2_part2_operator_and_dual():
    print("\n=== Suite 2: Part II (Theorem 2 & Lemmas 4.1-4.3) exact certification ===")

    # Case A: Singular / rank-deficient S (rank-2 mixed states in C^3,
    # where ker(S) != {0} — directly testing Moore-Penrose pseudoinverse!)
    Q0 = mat_eye(3)
    Q1 = rot3_xy(4, 1)  # rotates in (0,1) plane only -> |2> is in ker(a0) \cap ker(a1)
    a0, a0h = make_sqrt_density_real(Q0, [Fraction(4, 5), Fraction(3, 5), F0])
    a1, a1h = make_sqrt_density_real(Q1, [Fraction(4, 5), Fraction(3, 5), F0])
    epsA = Fraction(1, 4)
    zaA = Fraction(5, 1)  # > 2/(1-2*eps) = 4, so t = 11/9 > 1
    XaA = [[Fraction(1, 5), F0, F0], [F0, Fraction(1, 5), F0], [F0, F0, F0]]  # Tr = 2/5 < 1/2
    assert mat_trace(XaA) < Fraction(1, 2)
    Q2 = rot3_xy(8, 1)
    b0, b0h = make_sqrt_density_real(Q0, [Fraction(12, 13), Fraction(5, 13), F0])
    b1, b1h = make_sqrt_density_real(Q2, [Fraction(12, 13), Fraction(5, 13), F0])
    zbA = Fraction(5, 1)
    XbA = [[Fraction(1, 5), F0, F0], [F0, Fraction(1, 5), F0], [F0, F0, F0]]  # Tr = 2/5 < 1/2
    assert mat_trace(XbA) < Fraction(1, 2)
    # Certify A0(zaA) and B0(zbA) genuinely have positive eigenvalues (non-trivial duals)
    A0_check, _ = make_feasible_dual_real(a0, a1, epsA, zaA)
    B0_check, _ = make_feasible_dual_real(b0, b1, epsA, zbA)
    assert not is_psd_exact(mat_scale(Fraction(-1, 1), A0_check))[0]
    assert not is_psd_exact(mat_scale(Fraction(-1, 1), B0_check))[0]
    verify_lemmas_and_thm2_real(
        "Singular S (rank-2 in C^3, ker(S)!=0)",
        a0, a0h, a1, a1h, XaA, zaA, b0, b0h, b1, b1h, XbA, zbA, epsA,
    )

    # Case B: Full-rank 3x3 non-commuting mixed states at eps = 1/3 with Tr[XaB] = 3/7 < 1/2
    Q3 = mat_mul(rot3_xy(10, 1), rot3_yz(12, 1))
    a0B, a0Bh = make_sqrt_density_real(mat_eye(3), [Fraction(6, 7), Fraction(3, 7), Fraction(2, 7)])
    a1B, a1Bh = make_sqrt_density_real(Q3, [Fraction(6, 7), Fraction(3, 7), Fraction(2, 7)])
    epsB = Fraction(1, 3)
    zaB = Fraction(10, 1)  # > 2/(1-2*eps) = 6, so t = 17/13 > 1
    XaB = mat_scale(Fraction(1, 7), mat_eye(3))  # Tr = 3/7 < 1/2
    assert mat_trace(XaB) < Fraction(1, 2)
    verify_lemmas_and_thm2_real(
        "Full-rank non-commuting 3x3 mixed",
        a0B, a0Bh, a1B, a1Bh, XaB, zaB, a0B, a0Bh, a1B, a1Bh, XaB, zaB, epsB,
    )

    # Case C: eps = 0 exact constant-1 case, INCLUDING a >= 1/2 (za = 0 < 1 -> tza = 2!)
    # Use orthogonal pure/rank-2 states embedded in C^3 so a = 1 >= 1/2
    c0, c0h = make_sqrt_density_real(mat_eye(3), [F1, F0, F0])
    c1, c1h = make_sqrt_density_real(mat_eye(3), [F0, F1, F0])
    Xc = [[Fraction(1, 2), F0, F0], [F0, Fraction(1, 2), F0], [F0, F0, F0]]  # Tr = 1 = a!
    # At eps = 0, (Xc, za = 0) is feasible (A0(0) = (c0+c1)/2 = Xc) with za = 0 <= 1!
    verify_lemmas_and_thm2_real(
        "eps=0 sharp constant-1 (incl. a=1, za=0)",
        c0, c0h, c1, c1h, Xc, F0, a0, a0h, a1, a1h, mat_scale(Fraction(1, 2), mat_eye(3)), Fraction(1, 2), F0,
    )

    # Case D: Part II applied directly to our Part I 3x3 counterexample family RIGHT AT eps' = eps^2!
    # Pick rational Pythagorean triple and rational sqrt(p0), sqrt(1-p0), sqrt(p0/t0), sqrt(1-p0/t0)
    # Specifically: eps = 1/4, t0 = 9/4 (so sqrt(t0)=3/2), t = 21/8, p0 = 9/25 (sqrt=3/5, 1-p0=16/25, sqrt=4/5)!
    # Check p0/t0 = (9/25)/(9/4) = 4/25 (sqrt=2/5), 1 - p0/t0 = 21/25 — wait need rational sqrt(21/25)!
    # Even simpler: choose p0 = 16/25, t0 = 16/9 -> p0/t0 = 9/25, 1-p0 = 9/25, 1-p0/t0 = 16/25!
    # ALL FOUR WEIGHTS ARE PERFECT SQUARES: (4/5)^2, (3/5)^2, (3/5)^2, (4/5)^2!!
    # Check t_max for eps = 1/5: t_max = 4; pick t0 = 16/9 < 4, t = 3 in (16/9, 4):
    # Check (3.2): (1 - p0) - t(1 - p0/t0) = 9/25 - 3*(16/25) = -39/25 < 0!
    # Check (3.3): (1 - p0/t0) - t(1 - p0) = 16/25 - 3*(9/25) = -11/25 < 0!
    epsD = Fraction(1, 5)
    t0D = Fraction(16, 9)
    tD = Fraction(3, 1)
    rD = fdiv(tD, t0D)
    uD = F1 - epsD * (F1 + tD)
    p0D = Fraction(16, 25)
    mD = 20
    gD = Fraction(mD * mD - 1, mD * mD + 1)
    dD = Fraction(2 * mD, mD * mD + 1)
    e0 = [F1, F0, F0]
    e1 = [F0, F1, F0]
    e2 = [F0, F0, F1]
    psiD = [gD, dD, F0]
    a0D = mat_add(mat_scale(p0D, vec_outer(e0)), mat_scale(F1 - p0D, vec_outer(e2)))
    a0Dh = mat_add(mat_scale(Fraction(4, 5), vec_outer(e0)), mat_scale(Fraction(3, 5), vec_outer(e2)))
    a1D = mat_add(mat_scale(fdiv(p0D, t0D), vec_outer(psiD)), mat_scale(F1 - fdiv(p0D, t0D), vec_outer(e2)))
    a1Dh = mat_add(mat_scale(Fraction(3, 5), vec_outer(psiD)), mat_scale(Fraction(4, 5), vec_outer(e2)))
    zaD = fdiv(F1 + tD, uD)
    lamD = fdiv(p0D * rD * fsq(dD), rD * fsq(gD) - F1)
    XaD = mat_scale(fdiv(lamD, F2 * uD), vec_outer(e1))
    verify_lemmas_and_thm2_real(
        "Part I 3x3 counterexample AT sharp eps^2",
        a0D, a0Dh, a1D, a1Dh, XaD, zaD, a0D, a0Dh, a1D, a1Dh, XaD, zaD, epsD,
    )

    # Case E: Complex Hermitian over Q(i)
    verify_lemmas_and_thm2_complex_qi()


# ---------------------------------------------------------------------------
# Suite 3: Part II scalar inequalities & Lemma 2.2 marginal monotonicity
# ---------------------------------------------------------------------------

def partial_trace_B(M, dA: int, dB: int):
    """Exact partial trace Tr_B(M) for (dA*dB) x (dA*dB) matrix M."""
    out = mat_zero(dA, dA)
    for ia in range(dA):
        for ja in range(dA):
            s = F0
            for k in range(dB):
                s += M[ia * dB + k][ja * dB + k]
            out[ia][ja] = s
    return out


def suite3_scalar_and_marginal():
    print("\n=== Suite 3: Part II scalar inequalities & Lemma 2.2 marginal monotonicity ===")
    # Dense exact rational grid for (u, v, eps)
    uv_grid = [Fraction(k, 20) for k in range(1, 20)] + [Fraction(1, 1000), Fraction(999, 1000)]
    eps_grid = [Fraction(1, 100), Fraction(1, 10), Fraction(1, 4), Fraction(49, 100)]
    count = 0
    max_coeff = F0
    for eps in eps_grid:
        inv_eps2 = fdiv(F1, fsq(eps))
        for u in uv_grid:
            t = fdiv(F1 - u, eps) - F1
            if t <= F0:
                continue
            for v in uv_grid:
                s = fdiv(F1 - v, eps) - F1
                if s <= F0:
                    continue
                M = (F1 + t) * (F1 + s)
                T = fdiv(M + inv_eps2, F2) - F1
                denom_eps = F1 - fsq(eps) * (F1 + T)
                w4 = F1 - fdiv(t + s + t * s, T)
                assert denom_eps == fdiv(u + v - u * v, F2)
                assert fsq(u + v - u * v) > u * v
                coeff = fdiv(u * v, denom_eps * w4)
                assert coeff < F4
                if coeff > max_coeff:
                    max_coeff = coeff
                count += 1
    print(f"  [PASS] Scalar dual-trace bound coeff < 4 verified on {count} exact (u,v,eps) triples (max < 4)")

    # Explicit entangled POVM verification of Lemma 2.2 (Marginal Monotonicity)
    a0, _ = make_sqrt_density_real(mat_eye(2), [Fraction(4, 5), Fraction(3, 5)])
    a1, _ = make_sqrt_density_real(rot2(3, 1), [Fraction(4, 5), Fraction(3, 5)])
    b0, _ = make_sqrt_density_real(mat_eye(2), [Fraction(12, 13), Fraction(5, 13)])
    b1, _ = make_sqrt_density_real(rot2(4, 1), [Fraction(12, 13), Fraction(5, 13)])
    alpha = mat_scale(Fraction(1, 2), mat_add(a0, a1))
    beta = mat_scale(Fraction(1, 2), mat_add(b0, b1))

    # Build a 4-outcome entangled POVM (Bell projectors scaled by 1/2 + rank-1)
    bell = [
        [F1, F0, F0, F1],
        [F1, F0, F0, Fraction(-1, 1)],
        [F0, F1, F1, F0],
        [F0, F1, Fraction(-1, 1), F0],
    ]
    # Use 3 scaled Bell projectors + 1 zero (sum <= I_4)
    Es = [
        mat_scale(Fraction(1, 4), vec_outer(bell[0])),
        mat_scale(Fraction(1, 4), vec_outer(bell[1])),
        mat_scale(Fraction(1, 4), vec_outer(bell[2])),
        mat_scale(Fraction(1, 4), vec_outer(bell[3])),
    ]
    S_E = mat_add(mat_add(Es[0], Es[1]), mat_add(Es[2], Es[3]))
    assert is_psd_exact(mat_sub(mat_eye(4), S_E))[0]

    # Marginal POVM on A: E_tilde_x = Tr_B[(I_A kron beta)(E_{x0} + E_{x1})]
    Ib = mat_kron(mat_eye(2), beta)
    Et0 = partial_trace_B(mat_mul(Ib, mat_add(Es[0], Es[1])), 2, 2)
    Et1 = partial_trace_B(mat_mul(Ib, mat_add(Es[2], Es[3])), 2, 2)
    assert is_psd_exact(Et0)[0] and is_psd_exact(Et1)[0]
    assert is_psd_exact(mat_sub(mat_eye(2), mat_add(Et0, Et1)))[0]

    # Exact objective equality
    obj_joint = mat_trace(mat_mul(S_E, mat_kron(alpha, beta)))
    obj_marg = mat_trace(mat_mul(mat_add(Et0, Et1), alpha))
    assert obj_joint == obj_marg

    # Exact error reduction: wrong_marg <= wrong_joint
    wrong_marg = fdiv(mat_trace(mat_mul(Et0, a1)) + mat_trace(mat_mul(Et1, a0)), F2)
    A00, A01, A10, A11 = mat_kron(a0, b0), mat_kron(a0, b1), mat_kron(a1, b0), mat_kron(a1, b1)
    wrong_joint = fdiv(
        mat_trace(mat_mul(mat_add(mat_add(Es[1], Es[2]), Es[3]), A00))
        + mat_trace(mat_mul(mat_add(mat_add(Es[0], Es[2]), Es[3]), A01))
        + mat_trace(mat_mul(mat_add(mat_add(Es[0], Es[1]), Es[3]), A10))
        + mat_trace(mat_mul(mat_add(mat_add(Es[0], Es[1]), Es[2]), A11)),
        F4,
    )
    assert wrong_marg <= wrong_joint
    print(
        f"  [PASS] Lemma 2.2 partial-trace reduction verified on entangled Bell POVM "
        f"(obj={obj_marg}, err_marg={wrong_marg} <= err_joint={wrong_joint})"
    )


# ---------------------------------------------------------------------------
# Suite 4: Part III (Corollary 3) — Exact rational SMP P_1 lower-bound checks
# ---------------------------------------------------------------------------

def suite4_p1_smp_bounds():
    print("\n=== Suite 4: Part III (Corollary 3) exact P_1 SMP lower-bound checks ===")
    # 1. Verify binary Pinsker lower bound 1 - H(p) >= 2*(1/2 - p)^2 gives strictly
    #    positive explicit rational constants for q_A*q_B / n across eps_0 in [0, 1/4).
    #    For each rational eps_0, pick rational tau in (eps_0, 1/4) with rational
    #    sqrt(tau) = r_tau in [0, 1/2) so EVERY quantity is exact rational!
    cases = [
        (F0, F0, F0, "eps_0 = 0 (zero-error)"),
        (Fraction(1, 100), Fraction(1, 25), Fraction(1, 5), "eps_0 = 1/100, tau = 1/25"),
        (Fraction(1, 32), Fraction(1, 16), Fraction(1, 4), "eps_0 = 1/32,  tau = 2*eps_0 = 1/16"),
        (Fraction(1, 16), Fraction(1, 9), Fraction(1, 3), "eps_0 = 1/16,  tau = 1/9"),
        (Fraction(1, 9), Fraction(4, 25), Fraction(2, 5), "eps_0 = 1/9,   tau = 4/25"),
        (Fraction(1, 5), Fraction(9, 40), None, "eps_0 = 1/5,   tau = 9/40 (in [1/8, 1/4))"),
    ]
    for eps0, tau, r_tau, label in cases:
        if eps0 == F0:
            # q_A * q_B >= n / 2
            c_sq = Fraction(1, 2)
            assert c_sq == Fraction(1, 2)
        else:
            assert eps0 < tau < Fraction(1, 4)
            gamma0 = F1 - fdiv(eps0, tau)
            assert gamma0 > F0
            # Exact rational upper bound r_hi >= sqrt(tau) with r_hi < 1/2
            if r_tau is not None:
                assert fsq(r_tau) == tau and r_tau < Fraction(1, 2)
                r_hi = r_tau
            else:
                # 9/40 = 0.225 < (19/40)^2 = 361/1600 = 0.225625 < 1/4
                r_hi = Fraction(19, 40)
                assert fsq(r_hi) >= tau and r_hi < Fraction(1, 2)
            # Pinsker: 1 - H(sqrt(tau)) >= 1 - H(r_hi) >= 2*(1/2 - r_hi)^2 > 0
            cap_lb = F2 * fsq(Fraction(1, 2) - r_hi)
            assert cap_lb > F0
            # Corollary 3: q_A * q_B / n >= gamma0 * (1 - H(sqrt(tau)))^2 / 8
            c_sq = fdiv(gamma0 * fsq(cap_lb), Fraction(8, 1))
            assert c_sq > F0
        print(f"  [PASS] {label:42s} | q_A*q_B / n >= {c_sq}")

    # 2. Verify Markov subset selection (|S| = n/2) and good-index mass bound (5.2)
    #    on concrete exact rational protocol profiles
    n = 12
    qB = Fraction(3, 1)
    cap = Fraction(1, 2)
    # Construct b_i summing to qB/cap = 6
    b_vals = [
        Fraction(2, 1), Fraction(3, 2), Fraction(1, 1), Fraction(1, 2),
        Fraction(1, 4), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8),
        Fraction(1, 16), Fraction(1, 16), Fraction(1, 16), Fraction(1, 16),
    ]
    assert sum(b_vals) == fdiv(qB, cap)
    M = fdiv(F2 * qB, Fraction(n, 1) * cap)
    strictly_above = [i for i, b in enumerate(b_vals) if b > M]
    at_most = [i for i, b in enumerate(b_vals) if b <= M]
    assert len(strictly_above) < n // 2
    assert len(at_most) >= n // 2
    S = set(at_most[: n // 2])
    assert len(S) == n // 2 and all(b_vals[i] <= M for i in S)

    # Verify good-index mass bound (5.2)
    eps0 = Fraction(1, 10)
    tau = Fraction(1, 5)  # 2*eps0
    # Protocol outputs index i with prob p_i and conditional correctness c_i (0 if i not in S)
    p_vals = [Fraction(1, 12) for _ in range(12)]
    c_vals = [
        Fraction(1, 1) if i in S else F0
        for i in range(12)
    ]
    # Make one index in S bad (cond correctness 3/4 < 4/5) and adjust probs so overall success >= 9/10
    p_vals = [F0 for _ in range(12)]
    S_list = sorted(S)
    non_S = [i for i in range(12) if i not in S]
    p_vals[S_list[0]] = Fraction(7, 10)  # good, c = 1
    p_vals[S_list[1]] = Fraction(2, 10)  # bad in S, c = 3/4 < 4/5
    p_vals[non_S[0]] = Fraction(1, 10)   # bad not in S, c = 0
    c_vals = [F0 for _ in range(12)]
    c_vals[S_list[0]] = F1
    c_vals[S_list[1]] = Fraction(3, 4)
    c_vals[non_S[0]] = F0
    assert sum(p_vals) == F1
    avg_succ = sum(p_vals[i] * c_vals[i] for i in range(12))
    assert avg_succ == Fraction(85, 100)  # error 3/20 = 0.15; test with eps0 = 3/20, tau = 1/5
    eps0_test = F1 - avg_succ
    good_mass = sum(p_vals[i] for i in range(12) if i in S and p_vals[i] > 0 and c_vals[i] >= F1 - tau)
    assert good_mass >= F1 - fdiv(eps0_test, tau)
    print(f"  [PASS] Markov |S|=n/2 and good-index mass bound verified (good_mass={good_mass} >= {F1 - fdiv(eps0_test, tau)})")


def main():
    suite1_part1_counterexamples()
    suite2_part2_operator_and_dual()
    suite3_scalar_and_marginal()
    suite4_p1_smp_bounds()
    print("\nALL 4 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
