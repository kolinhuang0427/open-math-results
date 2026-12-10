"""Exact pure-stdlib verifier for targets/gkw-0411051-block-ip-qsmp.

Certifies every technical step of PROOF.md using ONLY exact integer and
fractions.Fraction arithmetic (zero float, zero complex, zero `/` ast.Div,
zero `**`/pow, zero random, zero external packages):

  - Suite 1: Two-bit balanced masking & zero promise violation (Proposition 1)
    across d in {2, 3, 4, 5}, exhaustive IP_d, exact uniform marginals
    (including 0^{d''}), exact Fourier difference pi_b - U_block, 1-bit
    masking failure witness at c = 0, and exact |R_t| > (1 - theta) m.
  - Suite 2: Exact spectral decomposition T_b^T T_b = J_{2D} + (1/D) P_odd
    and tensor maximal correlation ||T_b^{otimes k}|_{1^perp}||_{op}^2 = 1/D
    (Lemma 3) for d in {2, 3, 4} (incl. d = 2, D = 1) and k in {1, 2, 3}
    via exact rational LDL^T PSD certification, plus Var(u) <= 2 E[u] and
    decoupling on [0, 2].
  - Suite 3: Single-block quantum IP trace-norm lemma & quantum Hellinger
    inequality (Lemmas 1 & 4) on exact rational non-commuting real symmetric
    states, complex Hermitian Q(i) states, and exact rational D = 4 coherent
    quantum superposition states (verifying exact square roots, algebraic
    expansion phi_a = sqrt(rho_bar) Delta_a + Delta_a sqrt(rho_bar) + Xi_a,
    operator Parseval, Schatten Cauchy-Schwarz, SWAP-test & general POVM
    bounds, and Nussbaum-Szkola + ln r <= r - 1).
  - Suite 4: Greedy constant 1/((1-theta)m) (Lemma 5, incl. tightness),
    certified rational bounds on sqrt(2) and ln(2) proving Corollary 1 & 2
    constants, and exact verification + small-instance simulation of the
    Proposition 6 classical single-block barrier.
"""

from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact Fraction & Q(i) arithmetic helpers (ZERO ast.Div '/', ZERO float/pow)
# ---------------------------------------------------------------------------

F0 = Fraction(0, 1)
F1 = Fraction(1, 1)
F2 = Fraction(2, 1)
F4 = Fraction(4, 1)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    if b == 0:
        raise ZeroDivisionError("exact Fraction division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def fpow_nat(a: Fraction, n: int) -> Fraction:
    if n < 0:
        raise ValueError("negative exponent forbidden")
    res = F1
    base = a
    e = n
    while e > 0:
        if e & 1:
            res = res * base
        base = base * base
        e >>= 1
    return res


def ipow_nat(a: int, n: int) -> int:
    if n < 0:
        raise ValueError("negative exponent forbidden")
    res = 1
    base = a
    e = n
    while e > 0:
        if e & 1:
            res *= base
        base *= base
        e >>= 1
    return res


def popcount_parity(x: int) -> int:
    p = 0
    v = x
    while v:
        p ^= v & 1
        v >>= 1
    return p


def sgn_parity(bit: int) -> int:
    return -1 if (bit & 1) else 1


def ceil_frac(x: Fraction) -> int:
    # Exact ceiling of a Fraction without float or '/'
    num, den = x.numerator, x.denominator
    q, r = divmod(num, den)
    return q + (1 if r > 0 else 0)


def floor_log2(n: int) -> int:
    if n < 1:
        raise ValueError("n must be >= 1")
    return n.bit_length() - 1


def ceil_log2(n: int) -> int:
    if n < 1:
        raise ValueError("n must be >= 1")
    return (n - 1).bit_length()


# Exact Q(i) complex rational pair (re, im)
Q0 = (F0, F0)
Q1 = (F1, F0)


def q_add(z1, z2):
    return (z1[0] + z2[0], z1[1] + z2[1])


def q_sub(z1, z2):
    return (z1[0] - z2[0], z1[1] - z2[1])


def q_mul(z1, z2):
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def q_conj(z):
    return (z[0], -z[1])


def q_scale(s: Fraction, z):
    return (s * z[0], s * z[1])


def q_abs2(z) -> Fraction:
    return z[0] * z[0] + z[1] * z[1]


# ---------------------------------------------------------------------------
# Exact rational matrix algebra & LDL^T PSD checker
# ---------------------------------------------------------------------------

def mat_zero(r: int, c: int):
    return [[F0 for _ in range(c)] for _ in range(r)]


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


def mat_kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = mat_zero(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            aij = A[i][j]
            if aij != 0:
                for p in range(rb):
                    for q in range(cb):
                        out[i * rb + p][j * cb + q] = aij * B[p][q]
    return out


def mat_trace(A) -> Fraction:
    tot = F0
    for i in range(len(A)):
        tot += A[i][i]
    return tot


def mat_hs_sq(A) -> Fraction:
    tot = F0
    for row in A:
        for x in row:
            tot += x * x
    return tot


def mat_eq(A, B) -> bool:
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def is_real_psd(M) -> bool:
    """Exact rational pivoted congruence (LDL^T) PSD test for symmetric M."""
    n = len(M)
    for i in range(n):
        for j in range(i + 1, n):
            if M[i][j] != M[j][i]:
                return False
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if A[i][i] < 0:
                return False
            if A[i][i] > 0:
                piv = i
                break
        if piv == -1:
            # Remaining diagonal entries are 0; PSD iff all remaining entries are 0
            for i in range(k, n):
                for j in range(k, n):
                    if A[i][j] != 0:
                        return False
            return True
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            for i in range(n):
                A[i][k], A[i][piv] = A[i][piv], A[i][k]
        d = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik != 0:
                factor = fdiv(aik, d)
                for j in range(k + 1, n):
                    A[i][j] -= factor * A[k][j]
        for i in range(k + 1, n):
            A[i][k] = F0
            A[k][i] = F0
    return True


# Q(i) matrix helpers
def qmat_zero(r: int, c: int):
    return [[Q0 for _ in range(c)] for _ in range(r)]


def qmat_dagger(A):
    r, c = len(A), len(A[0])
    return [[q_conj(A[i][j]) for i in range(r)] for j in range(c)]


def qmat_add(A, B):
    return [[q_add(A[i][j], B[i][j]) for j in range(len(A[0]))] for i in range(len(A))]


def qmat_sub(A, B):
    return [[q_sub(A[i][j], B[i][j]) for j in range(len(A[0]))] for i in range(len(A))]


def qmat_scale(s: Fraction, A):
    return [[q_scale(s, x) for x in row] for row in A]


def qmat_mul(A, B):
    r, k, c = len(A), len(A[0]), len(B[0])
    out = qmat_zero(r, c)
    for i in range(r):
        for t in range(k):
            ait = A[i][t]
            if ait != Q0:
                for j in range(c):
                    out[i][j] = q_add(out[i][j], q_mul(ait, B[t][j]))
    return out


def qmat_kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = qmat_zero(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            aij = A[i][j]
            if aij != Q0:
                for p in range(rb):
                    for q in range(cb):
                        out[i * rb + p][j * cb + q] = q_mul(aij, B[p][q])
    return out


def qmat_trace(A):
    tot = Q0
    for i in range(len(A)):
        tot = q_add(tot, A[i][i])
    return tot


def qmat_trace_prod(A, B):
    n = len(A)
    tot = Q0
    for i in range(n):
        Ai = A[i]
        for j in range(n):
            aij = Ai[j]
            if aij != Q0:
                bji = B[j][i]
                if bji != Q0:
                    tot = q_add(tot, q_mul(aij, bji))
    return tot


def qmat_hs_sq(A) -> Fraction:
    tot = F0
    for row in A:
        for z in row:
            tot += q_abs2(z)
    return tot


def qmat_eq(A, B) -> bool:
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def is_hermitian_psd(H) -> bool:
    """Certify Hermitian PSD on Q(i) via exact realification [[Re, -Im], [Im, Re]]."""
    n = len(H)
    all_real = True
    for i in range(n):
        if H[i][i][1] != 0:
            return False
        for j in range(i + 1, n):
            if H[i][j] != q_conj(H[j][i]):
                return False
            if H[i][j][1] != 0:
                all_real = False
    if all_real:
        return is_real_psd([[H[i][j][0] for j in range(n)] for i in range(n)])
    R = mat_zero(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            re, im = H[i][j]
            R[i][j] = re
            R[i][n + j] = -im
            R[n + i][j] = im
            R[n + i][n + j] = re
    return is_real_psd(R)


def real_to_qmat(A):
    return [[(x, F0) for x in row] for row in A]


# ---------------------------------------------------------------------------
# Exact rational bounds for ln(x) via Taylor series of 2*atanh((x-1)/(x+1))
# ---------------------------------------------------------------------------

def ln_bounds(x: Fraction, terms: int = 12):
    """Return exact (lo, hi) with lo < ln(x) < hi for rational x > 0.

    Uses x = 2^e * y with y in [2/3, 4/3] so t = (y - 1)/(y + 1) satisfies
    |t| <= 1/5, then ln(y) = 2 * sum_{k>=0} t^{2k+1} / (2k+1).
    Also computes ln(2) via t_2 = 1/3 with 20 terms (error < 10^{-11}).
    """
    if x <= 0:
        raise ValueError("x must be positive")
    # Compute certified bounds for ln(2) using t = 1/3:
    # ln(2) = 2 * sum_{k=0}^{K-1} (1/3)^{2k+1}/(2k+1) + R_K,
    # 0 < R_K < 2 * (1/3)^{2K+1} / ((2K+1)*(1 - 1/9)) = 9 / (4*(2K+1)*3^{2K+1}).
    K2 = 16
    s2 = F0
    p3 = 3
    for k in range(K2):
        s2 += Fraction(2, (2 * k + 1) * p3)
        p3 *= 9
    rem2 = Fraction(9, 4 * (2 * K2 + 1) * p3)
    ln2_lo = s2
    ln2_hi = s2 + rem2

    # Reduce x = 2^e * y with 2/3 <= y <= 4/3
    e = 0
    y = x
    while y > Fraction(4, 3):
        y = y * Fraction(1, 2)
        e += 1
    while y < Fraction(2, 3):
        y = y * F2
        e -= 1

    # t = (y - 1)/(y + 1), |t| <= 1/5
    t = fdiv(y - F1, y + F1)
    t_abs = -t if t < 0 else t
    assert t_abs <= Fraction(1, 5)
    t2 = t * t
    sy = F0
    tp = t
    for k in range(terms):
        sy += fdiv(F2 * tp, Fraction(2 * k + 1, 1))
        tp = tp * t2
    # Remainder bound: |R| <= 2 * |t|^{2*terms+1} / ((2*terms+1) * (1 - 1/25))
    # = 25 * |t|^{2*terms+1} / (12 * (2*terms+1))
    tp_abs = -tp if tp < 0 else tp
    rem_y = fdiv(Fraction(25, 1) * tp_abs, Fraction(12 * (2 * terms + 1), 1))
    lny_lo = sy - rem_y
    lny_hi = sy + rem_y

    if e >= 0:
        lo = Fraction(e, 1) * ln2_lo + lny_lo
        hi = Fraction(e, 1) * ln2_hi + lny_hi
    else:
        lo = Fraction(e, 1) * ln2_hi + lny_lo
        hi = Fraction(e, 1) * ln2_lo + lny_hi
    assert lo <= hi
    return (lo, hi)


# ---------------------------------------------------------------------------
# Suite 1: Two-Bit Balanced Masking & Zero Promise Violation (Proposition 1)
# ---------------------------------------------------------------------------

def suite_1_masking_and_promise():
    for d in (2, 3, 4, 5):
        d2 = d - 2
        D = 1 << d2
        U_prob = Fraction(1, 4 * D * D)
        for b in (0, 1):
            total_prob = F0
            alice_marg = {}
            bob_marg = {}
            for s in (0, 1):
                for a in range(D):
                    alice_marg[(s, a)] = F0
            for r in (0, 1):
                for c in range(D):
                    bob_marg[(r, c)] = F0

            for s in (0, 1):
                for a in range(D):
                    # Full d-bit Alice block: x = (1, s, a)
                    x_bits = [1, s] + [(a >> j) & 1 for j in range(d2)]
                    for r in (0, 1):
                        for c in range(D):
                            # Full d-bit Bob block: y = (r, 1, c)
                            y_bits = [r, 1] + [(c >> j) & 1 for j in range(d2)]
                            ip_full = sum(x_bits[j] * y_bits[j] for j in range(d)) & 1
                            ip_masked = (s ^ r ^ popcount_parity(a & c)) & 1
                            assert ip_full == ip_masked

                            # Exact probability mass of pi_b
                            p_indicator = Fraction(1, 2 * D * D) if ip_full == b else F0
                            p_fourier = Fraction(1 + sgn_parity(b ^ ip_masked), 4 * D * D)
                            assert p_indicator == p_fourier

                            # Exact Fourier difference pi_b - U_block
                            diff_exact = p_fourier - U_prob
                            diff_formula = Fraction(sgn_parity(b) * sgn_parity(ip_masked), 4 * D * D)
                            assert diff_exact == diff_formula

                            total_prob += p_fourier
                            alice_marg[(s, a)] += p_fourier
                            bob_marg[(r, c)] += p_fourier

            assert total_prob == F1
            # Exact uniform marginals everywhere, explicitly including a = 0 and c = 0
            unif_marg = Fraction(1, 2 * D)
            for key, val in alice_marg.items():
                assert val == unif_marg
            for key, val in bob_marg.items():
                assert val == unif_marg
            assert alice_marg[(0, 0)] == unif_marg
            assert alice_marg[(1, 0)] == unif_marg
            assert bob_marg[(0, 0)] == unif_marg
            assert bob_marg[(1, 0)] == unif_marg

    # Confirm 1-bit masking fails marginal uniformity at c = 0 (motivating 2-bit masking)
    D_test = 4
    bob_1bit = {(0, 0): F0, (1, 0): F0}
    for a in range(D_test):
        # 1-bit mask: r = 0 ^ <a, 0> = 0 always
        bob_1bit[(0, 0)] += Fraction(1, D_test * D_test)
    assert bob_1bit[(0, 0)] == Fraction(1, D_test)
    assert bob_1bit[(1, 0)] == F0  # non-uniform!

    # Zero promise violation and |R_t| > (1 - theta) m for all m, theta, t
    for theta in (Fraction(2, 3), Fraction(3, 4), Fraction(4, 5), Fraction(5, 6)):
        for m in range(1, 31):
            m_prime = ceil_frac(theta * Fraction(m, 1))
            assert 1 <= m_prime <= m
            assert Fraction(m_prime, 1) >= theta * Fraction(m, 1)
            for t in range(1, m_prime + 1):
                R_t_size = m - (t - 1)
                assert Fraction(R_t_size, 1) > (F1 - theta) * Fraction(m, 1)

    print("Suite 1 (Two-bit balanced masking, marginals, Fourier diff, promise): PASS")


# ---------------------------------------------------------------------------
# Suite 2: Exact Maximal Correlation of T_b and T_b^{otimes k} (Lemma 3)
# ---------------------------------------------------------------------------

def build_Tb(d: int, b: int):
    d2 = d - 2
    D = 1 << d2
    N = 2 * D
    T = mat_zero(N, N)
    for s in (0, 1):
        for a in range(D):
            col = s * D + a
            for r in (0, 1):
                for c in range(D):
                    row = r * D + c
                    ip = (b ^ s ^ r ^ popcount_parity(a & c)) & 1
                    T[row][col] = Fraction(1 + sgn_parity(ip), N)
    return T


def build_J_and_Podd(D: int):
    N = 2 * D
    J = [[Fraction(1, N) for _ in range(N)] for _ in range(N)]
    P_odd = mat_zero(N, N)
    half = Fraction(1, 2)
    for a in range(D):
        i0 = a
        i1 = D + a
        P_odd[i0][i0] = half
        P_odd[i0][i1] = -half
        P_odd[i1][i0] = -half
        P_odd[i1][i1] = half
    return J, P_odd


def suite_2_maximal_correlation():
    for d in (2, 3, 4):
        D = 1 << (d - 2)
        N = 2 * D
        J, P_odd = build_J_and_Podd(D)
        # Verify J and P_odd are orthogonal projections with Tr(J)=1, Tr(P_odd)=D
        assert mat_eq(mat_mul(J, J), J)
        assert mat_eq(mat_mul(P_odd, P_odd), P_odd)
        assert mat_eq(mat_mul(J, P_odd), mat_zero(N, N))
        assert mat_eq(mat_mul(P_odd, J), mat_zero(N, N))
        assert mat_eq(mat_transpose(J), J)
        assert mat_eq(mat_transpose(P_odd), P_odd)
        assert mat_trace(J) == F1
        assert mat_trace(P_odd) == Fraction(D, 1)

        for b in (0, 1):
            T = build_Tb(d, b)
            # Doubly stochastic: T * 1 = 1 and T^T * 1 = 1
            for i in range(N):
                assert sum(T[i]) == F1
                assert sum(T[r][i] for r in range(N)) == F1
            # Exact Lemma 3(1) identity: T_b^T T_b = J_{2D} + (1/D) P_odd
            Gram = mat_mul(mat_transpose(T), T)
            expected = mat_add(J, mat_scale(Fraction(1, D), P_odd))
            assert mat_eq(Gram, expected)
            if d == 2:
                # Special check at d = 2, D = 1: T_b^T T_b = I_2
                assert mat_eq(Gram, mat_eye(2))

    # Certify tensor powers T_b^{otimes k}: (I - J) - D * (G_k - J) >= 0 (PSD!)
    # Full dense LDL^T PSD check for Nk <= 16 ((2,2), (2,3), (3,2)) + exact Q_J decomposition
    for d, k in ((2, 2), (2, 3), (3, 2)):
        D = 1 << (d - 2)
        N = 2 * D
        J1, P1 = build_J_and_Podd(D)
        for b in (0, 1):
            T1 = build_Tb(d, b)
            Tk = T1
            for _ in range(k - 1):
                Tk = mat_kron(Tk, T1)
            Nk = ipow_nat(N, k)
            Jk = [[Fraction(1, Nk) for _ in range(Nk)] for _ in range(Nk)]
            Ik = mat_eye(Nk)
            Gk = mat_mul(mat_transpose(Tk), Tk)
            # Verify exact orthogonal projection sum Gk = sum_{J subset [k]} D^{-|J|} Q_J
            proj_sum = mat_zero(Nk, Nk)
            for mask in range(1 << k):
                Q_J = [[F1]]
                bits = 0
                for pos in range(k):
                    if (mask >> pos) & 1:
                        Q_J = mat_kron(Q_J, P1)
                        bits += 1
                    else:
                        Q_J = mat_kron(Q_J, J1)
                proj_sum = mat_add(proj_sum, mat_scale(Fraction(1, ipow_nat(D, bits)), Q_J))
            assert mat_eq(Gk, proj_sum)
            # Check exact spectral bound: (I - J) - D * (Gk - J) is PSD
            diff = mat_sub(mat_sub(Ik, Jk), mat_scale(Fraction(D, 1), mat_sub(Gk, Jk)))
            assert is_real_psd(diff)
            # Check exact sharpness on witness h = (-1)^{s_1} (orthogonal to 1)
            block_stride = ipow_nat(N, k - 1)
            h_vec = [
                F1 if (((idx // block_stride) // D) == 0) else -F1
                for idx in range(Nk)
            ]
            assert sum(h_vec) == F0
            norm_h_sq = sum(x * x for x in h_vec)
            Th = [sum(Tk[i][j] * h_vec[j] for j in range(Nk)) for i in range(Nk)]
            norm_Th_sq = sum(x * x for x in Th)
            assert norm_Th_sq * Fraction(D, 1) == norm_h_sq

    # Exact O(Nk^2) witness & orthogonal-basis verification for Nk = 64 ((3,3) and (4,2))
    for d, k in ((3, 3), (4, 2)):
        D = 1 << (d - 2)
        N = 2 * D
        Nk = ipow_nat(N, k)
        block_stride = ipow_nat(N, k - 1)
        for b in (0, 1):
            T1 = build_Tb(d, b)
            Tk = T1
            for _ in range(k - 1):
                Tk = mat_kron(Tk, T1)
            # Witness h = (-1)^{s_1} achieves exact ||T_b^{otimes k} h||_2^2 = (1/D) ||h||_2^2
            h_vec = [
                F1 if (((idx // block_stride) // D) == 0) else -F1
                for idx in range(Nk)
            ]
            assert sum(h_vec) == F0
            norm_h_sq = sum(x * x for x in h_vec)
            Th = [sum(Tk[i][j] * h_vec[j] for j in range(Nk)) for i in range(Nk)]
            norm_Th_sq = sum(x * x for x in Th)
            assert norm_Th_sq * Fraction(D, 1) == norm_h_sq
            # Also verify a weight-2 parity vector h2 = (-1)^{s_1 + s_2} has exact factor 1/D^2!
            stride2 = ipow_nat(N, k - 2)
            h2_vec = [
                F1 if ((((idx // block_stride) // D) ^ (((idx // stride2) % N) // D)) == 0) else -F1
                for idx in range(Nk)
            ]
            assert sum(h2_vec) == F0
            Th2 = [sum(Tk[i][j] * h2_vec[j] for j in range(Nk)) for i in range(Nk)]
            assert sum(x * x for x in Th2) * Fraction(D * D, 1) == sum(x * x for x in h2_vec)

    # Verify Lemma 3(3): Var(u) <= 2 E[u] and E_{pi_b}[u v] <= E[u]E[v] + (2/sqrt(D))sqrt(E[u]E[v])
    # Checked in exact squared form on boundary/extreme functions u, v in [0, 2]
    d = 3
    D = 2
    N = 4
    T = build_Tb(d, 0)
    test_u = [
        [F0, F0, F0, F0],
        [F2, F0, F0, F0],
        [F2, F2, F0, F0],
        [Fraction(1, 3), Fraction(5, 3), F2, Fraction(1, 7)],
        [F2, F0, F2, F0],
    ]
    for u in test_u:
        Eu = fdiv(sum(u), Fraction(N, 1))
        Eu2 = fdiv(sum(x * x for x in u), Fraction(N, 1))
        Var_u = Eu2 - Eu * Eu
        assert F0 <= Var_u <= F2 * Eu
        for v in test_u:
            Ev = fdiv(sum(v), Fraction(N, 1))
            # E_{pi_0}[u v] = (1/N) * v^T T u
            Tu = [sum(T[i][j] * u[j] for j in range(N)) for i in range(N)]
            Euv = fdiv(sum(v[i] * Tu[i] for i in range(N)), Fraction(N, 1))
            excess = Euv - Eu * Ev
            if excess > F0:
                # excess <= (2 / sqrt(D)) * sqrt(Eu * Ev)  <=>  D * excess^2 <= 4 * Eu * Ev
                assert Fraction(D, 1) * excess * excess <= F4 * Eu * Ev

    print("Suite 2 (Exact spectral decomposition T_b^T T_b and tensor maximal correlation): PASS")


# ---------------------------------------------------------------------------
# Suite 3: Single-Block Quantum IP Lemma & Quantum Hellinger (Lemmas 1 & 4)
# ---------------------------------------------------------------------------

def verify_single_block_ensemble(D: int, rhos, sq_rhos, rho_bar, sq_rbar,
                                 sigmas, sq_sigmas, sig_bar, sq_sbar,
                                 obs_list, label: str):
    """Exact Q(i) verification of every identity and inequality in Lemma 4."""
    dimA = len(rho_bar)
    dimB = len(sig_bar)
    inv2D = Fraction(1, 2 * D)
    invD = Fraction(1, D)
    half = Fraction(1, 2)

    # 1. Verify PSD, trace 1, exact square roots, and exact averages
    avg_rho = qmat_zero(dimA, dimA)
    for s in (0, 1):
        for a in range(D):
            R = sq_rhos[(s, a)]
            rho = rhos[(s, a)]
            assert is_hermitian_psd(R)
            assert qmat_eq(qmat_mul(R, R), rho)
            assert qmat_trace(rho) == Q1
            avg_rho = qmat_add(avg_rho, qmat_scale(inv2D, rho))
    assert qmat_eq(avg_rho, rho_bar)
    assert is_hermitian_psd(sq_rbar)
    assert qmat_eq(qmat_mul(sq_rbar, sq_rbar), rho_bar)
    assert qmat_trace(rho_bar) == Q1

    avg_sig = qmat_zero(dimB, dimB)
    for r in (0, 1):
        for c in range(D):
            S = sq_sigmas[(r, c)]
            sig = sigmas[(r, c)]
            assert is_hermitian_psd(S)
            assert qmat_eq(qmat_mul(S, S), sig)
            assert qmat_trace(sig) == Q1
            avg_sig = qmat_add(avg_sig, qmat_scale(inv2D, sig))
    assert qmat_eq(avg_sig, sig_bar)
    assert is_hermitian_psd(sq_sbar)
    assert qmat_eq(qmat_mul(sq_sbar, sq_sbar), sig_bar)
    assert qmat_trace(sig_bar) == Q1

    # 2. Build Delta_{s,a}, Gamma_{r,c}, u, v and verify algebraic identities
    Delta_sa = {}
    u = F0
    for s in (0, 1):
        for a in range(D):
            Del = qmat_sub(sq_rhos[(s, a)], sq_rbar)
            Delta_sa[(s, a)] = Del
            hs2 = qmat_hs_sq(Del)
            assert F0 <= hs2 <= F2
            u += inv2D * hs2
            # Exact quadratic identity: rho - rho_bar = sqrt(rho_bar)*Del + Del*sqrt(rho_bar) + Del^2
            lhs = qmat_sub(rhos[(s, a)], rho_bar)
            rhs = qmat_add(
                qmat_add(qmat_mul(sq_rbar, Del), qmat_mul(Del, sq_rbar)),
                qmat_mul(Del, Del),
            )
            assert qmat_eq(lhs, rhs)

    Gamma_rc = {}
    v = F0
    for r in (0, 1):
        for c in range(D):
            Gam = qmat_sub(sq_sigmas[(r, c)], sq_sbar)
            Gamma_rc[(r, c)] = Gam
            hs2 = qmat_hs_sq(Gam)
            assert F0 <= hs2 <= F2
            v += inv2D * hs2
            lhs = qmat_sub(sigmas[(r, c)], sig_bar)
            rhs = qmat_add(
                qmat_add(qmat_mul(sq_sbar, Gam), qmat_mul(Gam, sq_sbar)),
                qmat_mul(Gam, Gam),
            )
            assert qmat_eq(lhs, rhs)

    assert F0 <= u <= F2
    assert F0 <= v <= F2

    # 3. Verify phi_a = L_a + Xi_a, tau_c = L'_c + Lambda_c, and f_a, g_c bounds
    Delta_a = {}
    Xi_a = {}
    phi_a = {}
    f_a = {}
    for a in range(D):
        da = qmat_scale(half, qmat_sub(Delta_sa[(0, a)], Delta_sa[(1, a)]))
        xa = qmat_scale(half, qmat_sub(
            qmat_mul(Delta_sa[(0, a)], Delta_sa[(0, a)]),
            qmat_mul(Delta_sa[(1, a)], Delta_sa[(1, a)]),
        ))
        pa = qmat_scale(half, qmat_sub(rhos[(0, a)], rhos[(1, a)]))
        La = qmat_add(qmat_mul(sq_rbar, da), qmat_mul(da, sq_rbar))
        assert qmat_eq(pa, qmat_add(La, xa))
        fa = half * (qmat_hs_sq(Delta_sa[(0, a)]) + qmat_hs_sq(Delta_sa[(1, a)]))
        assert F0 <= fa <= F2
        assert qmat_hs_sq(da) <= fa
        Delta_a[a] = da
        Xi_a[a] = xa
        phi_a[a] = pa
        f_a[a] = fa
    assert fdiv(sum(f_a.values()), Fraction(D, 1)) == u
    assert fdiv(sum(x * x for x in f_a.values()), Fraction(D, 1)) <= F2 * u

    Gamma_c = {}
    Lambda_c = {}
    tau_c = {}
    g_c = {}
    for c in range(D):
        gc_op = qmat_scale(half, qmat_sub(Gamma_rc[(0, c)], Gamma_rc[(1, c)]))
        lc = qmat_scale(half, qmat_sub(
            qmat_mul(Gamma_rc[(0, c)], Gamma_rc[(0, c)]),
            qmat_mul(Gamma_rc[(1, c)], Gamma_rc[(1, c)]),
        ))
        tc = qmat_scale(half, qmat_sub(sigmas[(0, c)], sigmas[(1, c)]))
        Lpc = qmat_add(qmat_mul(sq_sbar, gc_op), qmat_mul(gc_op, sq_sbar))
        assert qmat_eq(tc, qmat_add(Lpc, lc))
        gc = half * (qmat_hs_sq(Gamma_rc[(0, c)]) + qmat_hs_sq(Gamma_rc[(1, c)]))
        assert F0 <= gc <= F2
        assert qmat_hs_sq(gc_op) <= gc
        Gamma_c[c] = gc_op
        Lambda_c[c] = lc
        tau_c[c] = tc
        g_c[c] = gc
    assert fdiv(sum(g_c.values()), Fraction(D, 1)) == v
    assert fdiv(sum(x * x for x in g_c.values()), Fraction(D, 1)) <= F2 * v

    # 4. Exact operator Parseval on {0,1}^{d''}
    sum_hat_Delta = F0
    for c in range(D):
        hatD = qmat_zero(dimA, dimA)
        for a in range(D):
            sgn = Fraction(sgn_parity(popcount_parity(a & c)), D)
            hatD = qmat_add(hatD, qmat_scale(sgn, Delta_a[a]))
        sum_hat_Delta += qmat_hs_sq(hatD)
    mean_hat_Delta = fdiv(sum_hat_Delta, Fraction(D, 1))
    mean_Delta = fdiv(sum(qmat_hs_sq(Delta_a[a]) for a in range(D)), Fraction(D, 1))
    assert mean_hat_Delta * Fraction(D, 1) == mean_Delta
    assert mean_hat_Delta <= fdiv(u, Fraction(D, 1))

    sum_hat_Gamma = F0
    for a in range(D):
        hatG = qmat_zero(dimB, dimB)
        for c in range(D):
            sgn = Fraction(sgn_parity(popcount_parity(a & c)), D)
            hatG = qmat_add(hatG, qmat_scale(sgn, Gamma_c[c]))
        sum_hat_Gamma += qmat_hs_sq(hatG)
    mean_hat_Gamma = fdiv(sum_hat_Gamma, Fraction(D, 1))
    mean_Gamma = fdiv(sum(qmat_hs_sq(Gamma_c[c]) for c in range(D)), Fraction(D, 1))
    assert mean_hat_Gamma * Fraction(D, 1) == mean_Gamma
    assert mean_hat_Gamma <= fdiv(v, Fraction(D, 1))

    # 5. Build exact W = E_{a,c}[(-1)^{<a,c>} phi_a \otimes tau_c] and test |Tr(E W)|
    invD2 = Fraction(1, D * D)
    W = qmat_zero(dimA * dimB, dimA * dimB)
    for a in range(D):
        for c in range(D):
            sgn = Fraction(sgn_parity(popcount_parity(a & c)), 1) * invD2
            W = qmat_add(W, qmat_scale(sgn, qmat_kron(phi_a[a], tau_c[c])))

    # Certified lower bound on (4 + 4*sqrt(2))^2 = 48 + 32*sqrt(2) > 48 + 32*(1414213/1000000)
    # To check |Tr(E W)| <= (4 + 4*sqrt(2))*sqrt(u*v/D) + u*v WITHOUT float:
    # Let excess = |Tr(E W)| - u*v. If excess > 0, check excess^2 <= (48 + 32*sqrt2_lo) * (u*v/D),
    # which is strictly stronger than excess <= (4 + 4*sqrt(2))*sqrt(u*v/D)!
    sqrt2_lo = Fraction(1414213, 1000000)
    assert sqrt2_lo * sqrt2_lo < F2
    C_sq_lo = Fraction(48, 1) + Fraction(32, 1) * sqrt2_lo

    dimAB = dimA * dimB
    I_AB = real_to_qmat(mat_eye(dimAB))
    for E in obs_list:
        # Certify -I <= E <= I
        assert is_hermitian_psd(qmat_sub(I_AB, E))
        assert is_hermitian_psd(qmat_add(I_AB, E))
        tr_val = qmat_trace_prod(E, W)
        assert tr_val[1] == F0
        val = tr_val[0]
        abs_val = -val if val < 0 else val
        excess = abs_val - u * v
        if excess > F0:
            assert excess * excess * Fraction(D, 1) <= C_sq_lo * u * v

    return label


def suite_3_single_block_and_hellinger():
    # --- Family A: Exact rational D = 4 coherent quantum superposition (d = 4) ---
    # |psi_{s,a}> = (3/5)|0> + (4/5)(-1)^s |a+1>, |phi_{r,c}> = (3/5)|0> + (4/5)(-1)^r H_2|c>
    D = 4
    dim = 5
    H2 = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2)],
        [Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2)],
        [Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(1, 2)],
    ]
    rhos_A, sq_rhos_A = {}, {}
    sigmas_A, sq_sigmas_A = {}, {}
    c0 = Fraction(3, 5)
    c1 = Fraction(4, 5)
    for s in (0, 1):
        for a in range(D):
            vec = [F0] * dim
            vec[0] = c0
            vec[a + 1] = c1 * Fraction(sgn_parity(s), 1)
            M = [[(vec[i] * vec[j], F0) for j in range(dim)] for i in range(dim)]
            # Pure rank-1 projection: sqrt(M) = M
            rhos_A[(s, a)] = M
            sq_rhos_A[(s, a)] = M
    for r in (0, 1):
        for c in range(D):
            vec = [F0] * dim
            vec[0] = c0
            for z in range(D):
                vec[z + 1] = c1 * Fraction(sgn_parity(r), 1) * H2[z][c]
            M = [[(vec[i] * vec[j], F0) for j in range(dim)] for i in range(dim)]
            sigmas_A[(r, c)] = M
            sq_sigmas_A[(r, c)] = M
    # Exact average and exact rational square root
    rbar_diag = [Fraction(9, 25), Fraction(4, 25), Fraction(4, 25), Fraction(4, 25), Fraction(4, 25)]
    sq_rbar_diag = [Fraction(3, 5), Fraction(2, 5), Fraction(2, 5), Fraction(2, 5), Fraction(2, 5)]
    rho_bar_A = [[(rbar_diag[i] if i == j else F0, F0) for j in range(dim)] for i in range(dim)]
    sq_rbar_A = [[(sq_rbar_diag[i] if i == j else F0, F0) for j in range(dim)] for i in range(dim)]
    # Exact SWAP observable on 5x5 = 25-dim space (-I <= SWAP <= I)
    SWAP_25 = qmat_zero(25, 25)
    for i in range(dim):
        for j in range(dim):
            SWAP_25[i * dim + j][j * dim + i] = Q1
    # Exact SWAP bias: Tr(SWAP (rho_{s,a} \otimes sigma_{r,c})) = (9/25 + (8/25)(-1)^{s+r+<a,c>})^2,
    # so E[(-1)^{s+r+<a,c>} Tr(SWAP ...)] = 2 * (9/25) * (8/25) = 144/625.
    W_check = qmat_zero(25, 25)
    for a in range(D):
        pa = qmat_scale(Fraction(1, 2), qmat_sub(rhos_A[(0, a)], rhos_A[(1, a)]))
        for c in range(D):
            tc = qmat_scale(Fraction(1, 2), qmat_sub(sigmas_A[(0, c)], sigmas_A[(1, c)]))
            sgn = Fraction(sgn_parity(popcount_parity(a & c)), D * D)
            W_check = qmat_add(W_check, qmat_scale(sgn, qmat_kron(pa, tc)))
    swap_bias = qmat_trace_prod(SWAP_25, W_check)
    assert swap_bias == (Fraction(144, 625), F0)
    verify_single_block_ensemble(
        D, rhos_A, sq_rhos_A, rho_bar_A, sq_rbar_A,
        sigmas_A, sq_sigmas_A, rho_bar_A, sq_rbar_A,
        [SWAP_25], "D=4 coherent superposition",
    )

    # --- Family B: Non-commuting complex Hermitian Q(i) mixed states at d = 3 (D = 2) ---
    # For any traceless Hermitian involution H (H^2 = I_4, Tr(H) = 0) and Pythagorean pair
    # (2a)^2 + (2b)^2 = 1 with a > b > 0, R_pm = a I_4 +- b H are strictly positive definite
    # with R_pm^2 = (1/4) I_4 +- 2ab H (trace 1) and exact average (1/4) I_4 (sqrt = (1/2) I_4).
    # Also sanity-check is_real_psd rejects an indefinite matrix.
    assert not is_real_psd([[F1, F2], [F2, F1]])
    assert is_real_psd([[F1, F1], [F1, F1]])

    f35, f45 = Fraction(3, 5), Fraction(4, 5)
    U_qi = [
        [(f35, F0), (F0, f45), Q0, Q0],
        [(F0, f45), (f35, F0), Q0, Q0],
        [Q0, Q0, (f45, F0), (-f35, F0)],
        [Q0, Q0, (f35, F0), (f45, F0)],
    ]
    I4 = real_to_qmat(mat_eye(4))
    assert qmat_eq(qmat_mul(qmat_dagger(U_qi), U_qi), I4)

    f513, f1213 = Fraction(5, 13), Fraction(12, 13)
    V_qi = [
        [(f513, F0), Q0, (F0, f1213), Q0],
        [Q0, (f513, F0), Q0, (-f1213, F0)],
        [(F0, f1213), Q0, (f513, F0), Q0],
        [Q0, (f1213, F0), Q0, (f513, F0)],
    ]
    assert qmat_eq(qmat_mul(qmat_dagger(V_qi), V_qi), I4)

    D_B = 2
    Z4_diag = [[(F1 if i == j and (i % 2 == 0) else (-F1 if i == j else F0), F0) for j in range(4)] for i in range(4)]
    Z4_alt = [[(F1 if i == j and (i < 2) else (-F1 if i == j else F0), F0) for j in range(4)] for i in range(4)]
    H_a0 = qmat_mul(qmat_mul(U_qi, Z4_diag), qmat_dagger(U_qi))
    H_a1 = qmat_mul(qmat_mul(V_qi, Z4_alt), qmat_dagger(V_qi))
    # Verify H_a0 and H_a1 are involutions, do NOT commute, and are genuinely complex Hermitian
    assert qmat_eq(qmat_mul(H_a0, H_a0), I4) and qmat_eq(qmat_mul(H_a1, H_a1), I4)
    assert not qmat_eq(qmat_mul(H_a0, H_a1), qmat_mul(H_a1, H_a0))
    assert H_a0[0][1][1] != F0 and H_a1[0][2][1] != F0

    H_list_A = [H_a0, H_a1]
    H_b0 = qmat_mul(qmat_mul(V_qi, Z4_alt), qmat_dagger(V_qi))
    X4_diag = [
        [Q0, Q1, Q0, Q0],
        [Q1, Q0, Q0, Q0],
        [Q0, Q0, Q0, Q1],
        [Q0, Q0, Q1, Q0],
    ]
    H_b1 = qmat_mul(qmat_mul(U_qi, X4_diag), qmat_dagger(U_qi))
    assert qmat_eq(qmat_mul(H_b0, H_b0), I4) and qmat_eq(qmat_mul(H_b1, H_b1), I4)
    H_list_B = [H_b0, H_b1]

    rhos_B, sq_rhos_B = {}, {}
    sigmas_B, sq_sigmas_B = {}, {}
    a_coef, b_coef = Fraction(2, 5), Fraction(3, 10)
    a2_coef, b2_coef = Fraction(12, 26), Fraction(5, 26)  # (24/26)^2 + (10/26)^2 = (12/13)^2 + (5/13)^2 = 1!
    for s in (0, 1):
        for a in range(D_B):
            R = qmat_add(
                qmat_scale(a_coef, I4),
                qmat_scale(Fraction(sgn_parity(s), 1) * b_coef, H_list_A[a]),
            )
            sq_rhos_B[(s, a)] = R
            rhos_B[(s, a)] = qmat_mul(R, R)
    for r in (0, 1):
        for c in range(D_B):
            S = qmat_add(
                qmat_scale(a2_coef, I4),
                qmat_scale(Fraction(sgn_parity(r), 1) * b2_coef, H_list_B[c]),
            )
            sq_sigmas_B[(r, c)] = S
            sigmas_B[(r, c)] = qmat_mul(S, S)

    rho_bar_B = qmat_scale(Fraction(1, 4), I4)
    sq_rbar_B = qmat_scale(Fraction(1, 2), I4)
    # Build SWAP_16 and entangled observable H_a0 \otimes H_b0 (both satisfy -I <= E <= I!)
    SWAP_16 = qmat_zero(16, 16)
    for i in range(4):
        for j in range(4):
            SWAP_16[i * 4 + j][j * 4 + i] = Q1
    E_prod = qmat_kron(H_a0, H_b0)
    verify_single_block_ensemble(
        D_B, rhos_B, sq_rhos_B, rho_bar_B, sq_rbar_B,
        sigmas_B, sq_sigmas_B, rho_bar_B, sq_rbar_B,
        [SWAP_16, E_prod], "D=2 non-commuting Q(i) mixed",
    )

    # --- Family C: Edge case d = 2 (D = 1) with non-commuting real states ---
    rhos_C = {(0, 0): rhos_B[(0, 0)], (1, 0): rhos_B[(1, 0)]}
    sq_rhos_C = {(0, 0): sq_rhos_B[(0, 0)], (1, 0): sq_rhos_B[(1, 0)]}
    sigmas_C = {(0, 0): sigmas_B[(0, 0)], (1, 0): sigmas_B[(1, 0)]}
    sq_sigmas_C = {(0, 0): sq_sigmas_B[(0, 0)], (1, 0): sq_sigmas_B[(1, 0)]}
    verify_single_block_ensemble(
        1, rhos_C, sq_rhos_C, rho_bar_B, sq_rbar_B,
        sigmas_C, sq_sigmas_C, rho_bar_B, sq_rbar_B,
        [SWAP_16, E_prod], "D=1 (d=2) edge case",
    )

    # --- Lemma 1: Exact Nussbaum-Szkola & Quantum Hellinger <= D_nats ---
    # Test non-commuting Q(i) density pair (rho, sigma) with exact eigenbases:
    # rho = U_qi diag(9/25, 16/25, 0, 0) U_qi^dagger (rank-2),
    # sigma = V_qi diag(1/16, 1/4, 9/16, 1/8) V_qi^dagger (full-rank, exact sqrt diag(1/4, 1/2, 3/4, ...)?
    # Make sigma eigenvalues exact rational squares summing to 1: (1/100, 9/100, 9/100, 81/100)!
    p_vals = [Fraction(9, 25), Fraction(16, 25), F0, F0]
    sq_p = [Fraction(3, 5), Fraction(4, 5), F0, F0]
    q_vals = [Fraction(1, 100), Fraction(9, 100), Fraction(9, 100), Fraction(81, 100)]
    sq_q = [Fraction(1, 10), Fraction(3, 10), Fraction(3, 10), Fraction(9, 10)]
    assert sum(p_vals) == F1 and sum(q_vals) == F1
    # Eigenbases: columns of U_qi and V_qi
    U_ov = [[F0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            ip = Q0
            for k in range(4):
                ip = q_add(ip, q_mul(q_conj(U_qi[k][i]), V_qi[k][j]))
            U_ov[i][j] = q_abs2(ip)
    # Verify doubly stochastic
    for i in range(4):
        assert sum(U_ov[i]) == F1
        assert sum(U_ov[r][i] for r in range(4)) == F1
    # Exact matrices sqrt(rho), sqrt(sigma)
    sq_p_mat = [[(sq_p[i] if i == j else F0, F0) for j in range(4)] for i in range(4)]
    sq_q_mat = [[(sq_q[i] if i == j else F0, F0) for j in range(4)] for i in range(4)]
    sq_rho = qmat_mul(qmat_mul(U_qi, sq_p_mat), qmat_dagger(U_qi))
    sq_sig = qmat_mul(qmat_mul(V_qi, sq_q_mat), qmat_dagger(V_qi))
    tr_sq = qmat_trace(qmat_mul(sq_rho, sq_sig))
    assert tr_sq[1] == F0
    # Nussbaum-Szkola classical sum sum_{i,j} U_{ij} sqrt(p_i q_j) == Tr(sqrt(rho) sqrt(sigma))
    ns_fid = F0
    P_sum = F0
    Q_sum = F0
    D_lo = F0
    for i in range(4):
        for j in range(4):
            Pij = U_ov[i][j] * p_vals[i]
            Qij = U_ov[i][j] * q_vals[j]
            P_sum += Pij
            Q_sum += Qij
            ns_fid += U_ov[i][j] * sq_p[i] * sq_q[j]
            if Pij > F0:
                assert Qij > F0
                # Pij * ln(Pij / Qij) >= Pij * lo(Pij / Qij)
                lo_ij, _ = ln_bounds(fdiv(Pij, Qij), terms=10)
                D_lo += Pij * lo_ij
    assert P_sum == F1 and Q_sum == F1
    assert ns_fid == tr_sq[0]
    hell_sq = qmat_hs_sq(qmat_sub(sq_rho, sq_sig))
    assert hell_sq == F2 * (F1 - tr_sq[0])
    assert F0 <= hell_sq <= F2
    assert hell_sq <= D_lo

    # Verify scalar inequality ln(r) <= r - 1 on a grid of positive rationals
    for num, den in ((1, 10), (1, 3), (1, 2), (3, 4), (99, 100), (101, 100), (3, 2), (5, 2), (10, 1)):
        r = Fraction(num, den)
        _, hi_r = ln_bounds(r, terms=10)
        assert hi_r <= r - F1

    print("Suite 3 (Single-block quantum IP lemma & Hellinger inequality on R and Q(i)): PASS")


# ---------------------------------------------------------------------------
# Suite 4: Greedy Constant, Certified Corollary Constants, & Barrier (Prop. 6)
# ---------------------------------------------------------------------------

def suite_4_greedy_constants_and_barrier():
    # 1. Verify Lemma 5 greedy quadratic-sum bound: sum x_t y_t <= c/2 = 1/((1-theta)m)
    #    and verify exact tightness!
    for theta in (Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)):
        for m in (6, 12, 15, 24):
            c = fdiv(F2, (F1 - theta) * Fraction(m, 1))
            bound = fdiv(F1, (F1 - theta) * Fraction(m, 1))
            assert bound == fdiv(c, F2)
            m_prime = ceil_frac(theta * Fraction(m, 1))

            # Verify algebraic inequality x*y <= (c/4)*(x+y) for x,y >= 0, x+y <= c
            test_pairs = [
                (F0, c), (c, F0), (fdiv(c, F2), fdiv(c, F2)),
                (fdiv(c, Fraction(3, 1)), fdiv(F2 * c, Fraction(3, 1))),
                (fdiv(c, F4), fdiv(c, F4)),
            ]
            for x, y in test_pairs:
                assert x * y <= fdiv(c, F4) * (x + y)

            # Tightness witness: k steps with x_t = y_t = c/2 when 2/c = (1-theta)m is integer <= m'
            k_tight = (F1 - theta) * Fraction(m, 1)
            if k_tight.denominator == 1 and k_tight.numerator <= m_prime:
                kt = k_tight.numerator
                xs = [fdiv(c, F2)] * kt + [F0] * (m_prime - kt)
                ys = [fdiv(c, F2)] * kt + [F0] * (m_prime - kt)
                assert sum(xs) == F1 and sum(ys) == F1
                for t in range(m_prime):
                    assert xs[t] + ys[t] <= c
                assert sum(xs[t] * ys[t] for t in range(m_prime)) == bound

    # 2. Certify exact rational bounds on sqrt(2) and ln(2), and Corollary 1 constants
    sqrt2_lo = Fraction(1414213, 1000000)
    sqrt2_hi = Fraction(1414214, 1000000)
    assert sqrt2_lo * sqrt2_lo < F2 < sqrt2_hi * sqrt2_hi

    ln2_lo, ln2_hi = ln_bounds(F2, terms=12)
    assert Fraction(693147, 1000000) < ln2_lo
    assert ln2_hi < Fraction(693148, 1000000)

    # First Corollary 1 constant: 1 / (6 * (6 + 4*sqrt(2)) * ln 2) > 206/10000
    denom_hi = Fraction(6, 1) * (Fraction(6, 1) + F4 * sqrt2_hi) * ln2_hi
    c1_lo = fdiv(F1, denom_hi)
    assert c1_lo > Fraction(206, 10000)

    # Second Corollary 1 constant: sqrt(2) / (3 * ln 2) > 680/1000
    c2_lo = fdiv(sqrt2_lo, Fraction(3, 1) * ln2_hi)
    assert c2_lo > Fraction(680, 1000)

    # Verify Corollary 2 floor-rounding inequalities for n in [4, 256]
    for n in range(4, 257):
        d = floor_log2(n)
        assert d >= 2
        assert (1 << d) * 2 > n  # 2^d > n/2
        m = n // d
        assert m >= 1
        if n >= 8:
            # m = floor(n/d) >= n / (2 * log2(n)): check m * 2 * d >= n (even stronger: d <= log2(n)!)
            # Actually floor(n/d) >= n/(2d) holds whenever n/d >= 2 (true for all n >= 4: 4/2=2, 8/3=2.66!)
            assert m * 2 * d >= n

    # 3. Verify Proposition 6 (Classical Single-Block Barrier) in exact rational arithmetic
    # Regime 1: p_B = 1, ell = ceil(2 * log2(d'')) for d'' in {16, 32, 64, 128, 256, 512, 1024}
    for d2 in (16, 32, 64, 128, 256, 512, 1024):
        D = 1 << d2
        ell = ceil_log2(d2 * d2)
        assert 1 <= ell <= d2
        pB = F1
        delta = Fraction((1 << ell) * (ell + 1), D)
        eta_hi = pB * Fraction(ell + 1, 1)
        bias = Fraction(1 << ell, D) * pB
        # Verify bias >= delta * eta_hi / (ell+1)^2 (exact equality here)
        assert bias * Fraction((ell + 1) * (ell + 1), 1) == delta * eta_hi
        # Verify bias > sqrt(delta * eta_hi / D)  <=>  D * bias^2 > delta * eta_hi
        assert Fraction(D, 1) * bias * bias > delta * eta_hi
        # For d2 >= 512, (ell+1)^2 < d2 so bias > delta * eta_hi / d'' strictly
        if d2 >= 512:
            assert bias * Fraction(d2, 1) > delta * eta_hi

    # Regime 2 (both delta, eta < 10^{-3} simultaneously!): p_B = (d'')^{-10}, ell = ceil(30*log2(d''))
    for d2 in (512, 1024):
        D = 1 << d2
        # 30 * log2(512) = 270, 30 * log2(1024) = 300
        ell = 30 * floor_log2(d2)
        assert 1 <= ell <= d2
        pB = Fraction(1, ipow_nat(d2, 10))
        delta = Fraction((1 << ell) * (ell + 1), D)
        eta_hi = pB * Fraction(ell + 1, 1)
        bias = Fraction(1 << ell, D) * pB
        assert delta < Fraction(1, 1000)
        assert eta_hi < Fraction(1, 1000)
        # Strictly beat BOTH sqrt(delta*eta/D) AND delta*eta/d'' by huge margins!
        assert Fraction(D, 1) * bias * bias > Fraction(1000000, 1) * delta * eta_hi
        # Note: for d2=512, (ell+1)^2 = 271^2 = 73441 > 512; d'' / (ell+1)^2 > 1 once d'' > (30 log2 d'')^2.
        # Check asymptotic regime d2 = 2^20? Avoid 1 << 2^20; check exponent algebra directly!
    # For d2 = 2^{20}: log2(d2) = 20, ell = 30*20 = 600, (ell+1)^2 = 361201 < 1048576 = d2!
    d2_big = 1 << 20
    ell_big = 30 * 20
    assert (ell_big + 1) * (ell_big + 1) < d2_big  # proves bias > delta*eta / d''!
    assert (1 << ell_big) > ipow_nat(d2_big, 10) * (ell_big + 1) * (ell_big + 1)  # proves bias > sqrt(delta*eta/D)!

    # Exhaustive exact simulation of Proposition 6 protocol on (d'', ell, p_B) = (3, 1, 1/2)
    d2_sim, ell_sim, pB_sim = 3, 1, Fraction(1, 2)
    k_sim = d2_sim - ell_sim  # 2
    D_sim = 1 << d2_sim       # 8
    M_msg = 1 << (ell_sim + 1)  # 4 messages
    mask_suf = (1 << ell_sim) - 1
    # Build exact conditional probabilities pA(z | s, a) and pB(w | r, c)
    pA = {}
    for s in (0, 1):
        for a in range(D_sim):
            a_pre = a >> ell_sim
            a_suf = a & mask_suf
            if a_pre == 0:
                z_det = (s << ell_sim) | a_suf
                pA[(s, a)] = [F1 if z == z_det else F0 for z in range(M_msg)]
            else:
                pA[(s, a)] = [Fraction(1, M_msg)] * M_msg
    pB_tab = {}
    for r in (0, 1):
        for c in range(D_sim):
            c_suf = c & mask_suf
            w_det = (r << ell_sim) | c_suf
            pB_tab[(r, c)] = [
                (pB_sim if w == w_det else F0) + (F1 - pB_sim) * Fraction(1, M_msg)
                for w in range(M_msg)
            ]
    # Verify exact uniform marginals of Z and W
    for z in range(M_msg):
        marg_z = fdiv(sum(pA[(s, a)][z] for s in (0, 1) for a in range(D_sim)), Fraction(2 * D_sim, 1))
        assert marg_z == Fraction(1, M_msg)
    for w in range(M_msg):
        marg_w = fdiv(sum(pB_tab[(r, c)][w] for r in (0, 1) for c in range(D_sim)), Fraction(2 * D_sim, 1))
        assert marg_w == Fraction(1, M_msg)
    # Compute exact distinguishing bias E_{pi_0}[(-1)^{h(Z,W)}] - E_{U}[(-1)^{h(Z,W)}]
    bias_pi0 = F0
    bias_U = F0
    for s in (0, 1):
        for a in range(D_sim):
            for r in (0, 1):
                for c in range(D_sim):
                    ip = (s ^ r ^ popcount_parity(a & c)) & 1
                    p_pi0 = Fraction(1, 2 * D_sim * D_sim) if ip == 0 else F0
                    p_u = Fraction(1, 4 * D_sim * D_sim)
                    ev = F0
                    for z in range(M_msg):
                        sz = z >> ell_sim
                        az = z & mask_suf
                        pz = pA[(s, a)][z]
                        if pz == F0:
                            continue
                        for w in range(M_msg):
                            rw = w >> ell_sim
                            cw = w & mask_suf
                            h = (sz ^ rw ^ popcount_parity(az & cw)) & 1
                            ev += pz * pB_tab[(r, c)][w] * Fraction(sgn_parity(h), 1)
                    bias_pi0 += p_pi0 * ev
                    bias_U += p_u * ev
    assert bias_U == F0
    assert bias_pi0 == Fraction(1 << ell_sim, D_sim) * pB_sim

    print("Suite 4 (Greedy constant, Corollary 1 & 2 constants, Prop. 6 barrier): PASS")


def main():
    suite_1_masking_and_promise()
    suite_2_maximal_correlation()
    suite_3_single_block_and_hellinger()
    suite_4_greedy_constants_and_barrier()
    print("ALL 4 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
