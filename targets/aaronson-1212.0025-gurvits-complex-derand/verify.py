"""Exact pure-stdlib verifier for PROOF.md (targets/aaronson-1212.0025-gurvits-complex-derand).

Verifies all exact algebraic, combinatorial, and algorithmic results in PROOF.md:
  1. Lemma 1.1: Exact 2nd/4th moment computation for Steinhaus variables (E[W^4] <= 9 E[W^2]^2).
  2. Lemma 1.2: Exact isometric embedding A^H A + B^2 = I, h(x)^2 = 2(n - ||Ax||_1), 1-Lipschitzness.
  3. Theorem 1 & Corollaries 1.1-1.2: Exact permanent, S(A) = n(1 - h_inf(A)), Frobenius distance
     bounds to P_n, and sharp exponential decay bounds on diverse unitary/contraction families.
  4. Lemma 2.3: Exact Barvinok DP vs exact Ryser permanent for diagonal + rank-r over Q[i].
  5. Lemma 2.4: Exact rational Sylvester + greedy power-iteration low-rank splitting with strict
     Frobenius descent and exact operator-norm certification delta^2 I - E2^H E2 > 0.
  6. Theorem 2: End-to-end deterministic Gaussian-rational permanent approximation algorithm.

Strictly pure stdlib: ZERO float, ZERO complex, ZERO ast.Div, ZERO negative ast.Pow.
"""

import itertools
import math
from collections import defaultdict
from fractions import Fraction


def fdiv(a, b):
    """Exact Fraction division without using the / operator."""
    assert b != 0
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def rat_sqrt_bounds(x, scale_bits=30):
    """Return exact Fractions (lo, hi) with lo <= sqrt(x) <= hi and hi - lo <= 2^{-scale_bits}."""
    fx = x if isinstance(x, Fraction) else Fraction(x)
    assert fx >= 0
    if fx == 0:
        return Fraction(0), Fraction(0)
    p = fx.numerator
    q = fx.denominator
    D = 1 << scale_bits
    rad = p * q * D * D
    m = math.isqrt(rad)
    den = q * D
    lo = Fraction(m, den)
    hi = lo if m * m == rad else Fraction(m + 1, den)
    assert lo * lo <= fx <= hi * hi
    return lo, hi


def rat_sqrt_dyadic_upper(x, tol_ratio):
    """Return a small-denominator dyadic Fraction y = m / 2^k with sqrt(x) <= y <= tol_ratio * sqrt(x)."""
    fx = x if isinstance(x, Fraction) else Fraction(x)
    assert fx > 0 and tol_ratio > 1
    p = fx.numerator
    q = fx.denominator
    k = 0
    while True:
        shift2 = 1 << (2 * k)
        s = math.isqrt((p * shift2) // q)
        m = s if s * s * q == p * shift2 else s + 1
        y = Fraction(m, 1 << k)
        assert y * y >= fx
        # Check y^2 <= tol_ratio^2 * fx
        if y * y <= tol_ratio * tol_ratio * fx:
            return y
        k += 1


def rat_round_dyadic(x, b_bits):
    """Round Fraction x to the nearest multiple of 2^{-b_bits}."""
    fx = x if isinstance(x, Fraction) else Fraction(x)
    scale = 1 << b_bits
    num = fx.numerator * scale
    den = fx.denominator
    # Nearest integer to num / den (ties to +inf)
    q, r = divmod(num, den)
    if 2 * r >= den:
        q += 1
    return Fraction(q, scale)


def rat_exp_lower(x, terms=25):
    """Exact rational lower bound for exp(x) when x >= 0 via truncated Taylor series."""
    fx = x if isinstance(x, Fraction) else Fraction(x)
    assert fx >= 0
    s = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        s += term
        term = fdiv(term * fx, Fraction(k + 1))
    return s


def rat_exp_upper(x, terms=25):
    """Exact rational upper bound for exp(x) when 0 <= x < terms."""
    fx = x if isinstance(x, Fraction) else Fraction(x)
    assert fx >= 0
    s = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        s += term
        term = fdiv(term * fx, Fraction(k + 1))
    # Remainder <= term * 1 / (1 - x / (terms + 1))
    assert fx < terms + 1
    rem_factor = fdiv(Fraction(terms + 1), Fraction(terms + 1) - fx)
    return s + term * rem_factor


class QC:
    """Exact Gaussian rational re + i * im with re, im in fractions.Fraction."""

    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, other):
        if not isinstance(other, QC):
            other = QC(other)
        return QC(self.re + other.re, self.im + other.im)

    def __sub__(self, other):
        if not isinstance(other, QC):
            other = QC(other)
        return QC(self.re - other.re, self.im - other.im)

    def __neg__(self):
        return QC(-self.re, -self.im)

    def __mul__(self, other):
        if not isinstance(other, QC):
            other = QC(other)
        return QC(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def conj(self):
        return QC(self.re, -self.im)

    def abs2(self):
        return self.re * self.re + self.im * self.im

    def is_zero(self):
        return self.re == 0 and self.im == 0

    def __eq__(self, other):
        if not isinstance(other, QC):
            other = QC(other)
        return self.re == other.re and self.im == other.im

    def __repr__(self):
        return f"QC({self.re}, {self.im})"


QC0 = QC(0, 0)
QC1 = QC(1, 0)


def qc_div(a, b):
    """Exact division a / b in Q[i] without using /."""
    d = b.abs2()
    assert d != 0
    num = a * b.conj()
    return QC(fdiv(num.re, d), fdiv(num.im, d))


def mat_mul(A, B):
    m = len(A)
    k = len(B)
    p = len(B[0])
    out = [[QC0 for _ in range(p)] for _ in range(m)]
    for i in range(m):
        for j in range(p):
            s = QC0
            for t in range(k):
                if not A[i][t].is_zero() and not B[t][j].is_zero():
                    s = s + A[i][t] * B[t][j]
            out[i][j] = s
    return out


def mat_vec(A, v):
    m = len(A)
    k = len(v)
    res = []
    for i in range(m):
        s = QC0
        for j in range(k):
            if not A[i][j].is_zero() and not v[j].is_zero():
                s = s + A[i][j] * v[j]
        res.append(s)
    return res


def mat_conj_T(A):
    m = len(A)
    n = len(A[0])
    return [[A[i][j].conj() for i in range(m)] for j in range(n)]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_eye(n):
    return [[QC1 if i == j else QC0 for j in range(n)] for i in range(n)]


def mat_fro2(A):
    s = Fraction(0)
    for row in A:
        for val in row:
            s += val.abs2()
    return s


def vec_norm2(v):
    s = Fraction(0)
    for val in v:
        s += val.abs2()
    return s


def mat_pow(A, p):
    n = len(A)
    res = mat_eye(n)
    base = A
    exp = p
    while exp > 0:
        if exp & 1:
            res = mat_mul(res, base)
        exp >>= 1
        if exp > 0:
            base = mat_mul(base, base)
    return res


def is_hermitian_pd(M):
    """Exact Sylvester / LDL^H criterion: True iff Hermitian matrix M > 0."""
    n = len(M)
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    for k in range(n):
        piv = A[k][k]
        assert piv.im == 0, f"Non-real diagonal in Hermitian matrix: {piv}"
        if piv.re <= 0:
            return False
        for i in range(k + 1, n):
            factor = qc_div(A[i][k], piv)
            if factor.is_zero():
                continue
            for j in range(k + 1, n):
                A[i][j] = A[i][j] - factor * A[k][j]
    return True


def is_op_norm_lt(A, delta):
    """Exact test of ||A||_2 < delta via delta^2 I - A^H A > 0."""
    n = len(A)
    H = mat_mul(mat_conj_T(A), A)
    d2 = delta * delta
    M = [[(QC(d2, 0) - H[i][j]) if i == j else (-H[i][j]) for j in range(n)] for i in range(n)]
    return is_hermitian_pd(M)


def ryser_qc(A):
    """Exact permanent of an n x n matrix over Q[i] via Ryser's formula."""
    n = len(A)
    if n == 0:
        return QC1
    total = QC0
    for mask in range(1, 1 << n):
        cols = [j for j in range(n) if (mask >> j) & 1]
        prod = QC1
        for i in range(n):
            s = QC0
            for j in cols:
                s = s + A[i][j]
            prod = prod * s
            if prod.is_zero():
                break
        if (n - len(cols)) & 1:
            total = total - prod
        else:
            total = total + prod
    return total


def per_diag_plus_lowrank_qc(d, U, V):
    """Exact permanent of diag(d) + U @ V^T over Q[i] via Lemma 2.3 (Barvinok DP)."""
    q = len(d)
    r = len(U[0]) if q > 0 else 0
    if r == 0:
        prod = QC1
        for di in d:
            prod = prod * di
        return prod
    zero = (0,) * r
    dp = {(zero, zero): QC1}
    for i in range(q):
        di = d[i]
        ui = U[i]
        vi = V[i]
        ndp = defaultdict(lambda: QC0)
        for (a, b), val in dp.items():
            if val.is_zero():
                continue
            if not di.is_zero():
                ndp[(a, b)] = ndp[(a, b)] + val * di
            for p in range(r):
                if ui[p].is_zero():
                    continue
                na = a[:p] + (a[p] + 1,) + a[p + 1:]
                for s in range(r):
                    if vi[s].is_zero():
                        continue
                    nb = b[:s] + (b[s] + 1,) + b[s + 1:]
                    ndp[(na, nb)] = ndp[(na, nb)] + val * ui[p] * vi[s]
        dp = ndp
    ans = QC0
    for (a, b), val in dp.items():
        if a == b:
            mult = 1
            for c in a:
                mult *= math.factorial(c)
            ans = ans + val * QC(mult, 0)
    return ans


def per_submatrix_I_plus_lowrank_qc(U, V, S_set, T_set):
    """Exact Per((I_n + U @ V^T)[bar_S, bar_T]) via Lemma 2.3."""
    n = len(U)
    bar_S = [i for i in range(n) if i not in S_set]
    bar_T = [j for j in range(n) if j not in T_set]
    common = [i for i in bar_S if i in bar_T]
    only_S = [i for i in bar_S if i not in common]
    only_T = [j for j in bar_T if j not in common]
    row_order = common + only_S
    col_order = common + only_T
    q = len(row_order)
    d = [QC1 if idx < len(common) else QC0 for idx in range(q)]
    U_sub = [U[i] for i in row_order]
    V_sub = [V[j] for j in col_order]
    return per_diag_plus_lowrank_qc(d, U_sub, V_sub)


# =============================================================================
# CHECK 1: Lemma 1.1 (Exact 2nd and 4th moments of W = |Y|^2 - ||r||_2^2)
# =============================================================================
def verify_lemma_1_1():
    print("[1/6] Verifying Lemma 1.1 (Complex Steinhaus 2nd/4th moment inequality)...")
    test_vectors = [
        [QC(1, 0), QC(1, 0)],
        [QC(3, 0), QC(4, 0)],
        [QC(1, 2), QC(3, -1), QC(-2, 1)],
        [QC(1, 0), QC(1, 0), QC(1, 0), QC(1, 0)],
        [QC(10, 0), QC(1, 1), QC(0, 1), QC(-1, 0)],
        [QC(2, 1), QC(-1, 3), QC(1, -1), QC(0, 2), QC(1, 0)],
    ]
    for r in test_vectors:
        n = len(r)
        # Exact polynomial representation of W = sum_{j != k} a_j conj(a_k) X_j conj(X_k)
        # Represent Laurent monomial as tuple of exponents (e_0, ..., e_{n-1}) summing to 0.
        W_poly = defaultdict(lambda: QC0)
        for j in range(n):
            for k in range(n):
                if j == k:
                    continue
                exp = [0] * n
                exp[j] += 1
                exp[k] -= 1
                key = tuple(exp)
                W_poly[key] = W_poly[key] + r[j] * r[k].conj()
        # W^2
        W2_poly = defaultdict(lambda: QC0)
        for k1, v1 in W_poly.items():
            for k2, v2 in W_poly.items():
                key = tuple(k1[t] + k2[t] for t in range(n))
                W2_poly[key] = W2_poly[key] + v1 * v2
        zero_key = (0,) * n
        EW2_qc = W2_poly[zero_key]
        assert EW2_qc.im == 0
        EW2 = EW2_qc.re
        # Check exact formula ||r||_2^4 - ||r||_4^4
        norm2_sq = sum((a.abs2() for a in r), Fraction(0))
        norm4_4 = sum((a.abs2() * a.abs2() for a in r), Fraction(0))
        max_sq = max(a.abs2() for a in r)
        assert EW2 == norm2_sq * norm2_sq - norm4_4
        assert EW2 >= norm2_sq * (norm2_sq - max_sq)
        # Exact constant term of W^4 = sum_{k} W2[k] * W2[-k]
        EW4_qc = QC0
        for k1, v1 in W2_poly.items():
            neg_k1 = tuple(-c for c in k1)
            if neg_k1 in W2_poly:
                EW4_qc = EW4_qc + v1 * W2_poly[neg_k1]
        assert EW4_qc.im == 0
        EW4 = EW4_qc.re
        assert EW4 <= 9 * EW2 * EW2, f"Failed E[W^4] <= 9 E[W^2]^2: {EW4} vs {9*EW2*EW2}"
    print("      PASS (all 6 complex rational vectors verified exactly).")


# =============================================================================
# CHECK 2: Lemma 1.2 (Isometric embedding, h(x)^2 = 2(n - ||Ax||_1), 1-Lipschitz)
# =============================================================================
def verify_lemma_1_2():
    print("[2/6] Verifying Lemma 1.2 (Isometric embedding & 1-Lipschitz energy h)...")
    # Contraction A with exact rational PSD square root B = (I - A^H A)^{1/2}
    # Take A = diag(3/5, 4/5, 3/5) * U where U is a 3x3 rational unitary (Pythagorean block + 1)
    U = [
        [QC(Fraction(3, 5), 0), QC(Fraction(4, 5), 0), QC0],
        [QC(Fraction(-4, 5), 0), QC(Fraction(3, 5), 0), QC0],
        [QC0, QC0, QC(0, 1)],
    ]
    D = [
        [QC(Fraction(3, 5), 0), QC0, QC0],
        [QC0, QC(Fraction(3, 5), 0), QC0],
        [QC0, QC0, QC(Fraction(4, 5), 0)],
    ]
    A = mat_mul(U, D)  # A^H A = diag(9/25, 9/25, 16/25), so B = diag(4/5, 4/5, 3/5)
    B = [
        [QC(Fraction(4, 5), 0), QC0, QC0],
        [QC0, QC(Fraction(4, 5), 0), QC0],
        [QC0, QC0, QC(Fraction(3, 5), 0)],
    ]
    n = 3
    # Verify A^H A + B^H B = I_3 exactly
    lhs_id = mat_add(mat_mul(mat_conj_T(A), A), mat_mul(mat_conj_T(B), B))
    assert lhs_id == mat_eye(n)

    # Check exact identity h(x)^2 = 2(n - ||Ax||_1) and 1-Lipschitzness on 4th-root torus points
    roots4 = [QC(1, 0), QC(-1, 0), QC(0, 1), QC(0, -1)]
    pts = list(itertools.product(roots4, repeat=n))
    h_bounds = []
    for x in pts:
        x_vec = list(x)
        Ax = mat_vec(A, x_vec)
        Bx = mat_vec(B, x_vec)
        bx2 = vec_norm2(Bx)
        ax2 = vec_norm2(Ax)
        assert ax2 + bx2 == Fraction(n)
        # Compute exact interval bounds on |Ax_i| and verify h(x)^2 == 2(n - ||Ax||_1)
        l1_lo = Fraction(0)
        l1_hi = Fraction(0)
        diff2_lo = Fraction(0)
        diff2_hi = Fraction(0)
        for yi in Ax:
            lo, hi = rat_sqrt_bounds(yi.abs2(), 40)
            l1_lo += lo
            l1_hi += hi
            # (|yi| - 1)^2 = |yi|^2 - 2|yi| + 1
            diff2_lo += yi.abs2() - 2 * hi + 1
            diff2_hi += yi.abs2() - 2 * lo + 1
        h2_lo = bx2 + diff2_lo
        h2_hi = bx2 + diff2_hi
        rhs_lo = 2 * (Fraction(n) - l1_hi)
        rhs_hi = 2 * (Fraction(n) - l1_lo)
        assert h2_lo == rhs_lo and h2_hi == rhs_hi
        h_lo, _ = rat_sqrt_bounds(max(Fraction(0), h2_lo), 40)
        _, h_hi = rat_sqrt_bounds(h2_hi, 40)
        h_bounds.append((x_vec, h_lo, h_hi))

    # Check 1-Lipschitzness |h(x) - h(y)| <= ||x - y||_2 on pairs
    for idx1 in range(0, len(h_bounds), 5):
        x1, lo1, hi1 = h_bounds[idx1]
        for idx2 in range(idx1 + 1, len(h_bounds), 7):
            x2, lo2, hi2 = h_bounds[idx2]
            diff = [x1[t] - x2[t] for t in range(n)]
            d2 = vec_norm2(diff)
            # Lower bound on |h(x1) - h(x2)| must be <= sqrt(d2)
            gap = max(Fraction(0), lo1 - hi2, lo2 - hi1)
            assert gap * gap <= d2
    print("      PASS (exact isometric identity and 1-Lipschitzness verified).")


# =============================================================================
# CHECK 3: Theorem 1 & Corollaries 1.1-1.2 on diverse exact contractions
# =============================================================================
def householder_qc(n):
    """Exact rational Householder unitary I_n - (2/n) J_n."""
    c = Fraction(2, n)
    return [[QC(1 - c, 0) if i == j else QC(-c, 0) for j in range(n)] for i in range(n)]


def verify_theorem_1():
    print("[3/6] Verifying Theorem 1 & Corollaries 1.1-1.2 (Structure Theorem & Frobenius)...")
    # Rational upper bound for pi^3 / 2: pi < 31416/10000 => pi^3/2 < 1551/100
    # So C_self > 1 / 4800 is certified strictly.
    C_cert = Fraction(1, 4800)
    e_hi = rat_exp_upper(Fraction(1), 20)
    sqrt2_lo, sqrt2_hi = rat_sqrt_bounds(Fraction(2), 30)

    matrices = []
    # (a) Householder reflections n = 3, 4, 5, 6
    for n in [3, 4, 5, 6]:
        matrices.append((f"Householder_{n}", householder_qc(n), True))
    # (b) Block-diagonal Pythagorean orthogonal (3/5, 4/5) x 2 and x 3
    for k in [2, 3]:
        n = 2 * k
        M = [[QC0 for _ in range(n)] for _ in range(n)]
        for b in range(k):
            i = 2 * b
            M[i][i] = QC(Fraction(3, 5), 0)
            M[i][i + 1] = QC(Fraction(4, 5), 0)
            M[i + 1][i] = QC(Fraction(-4, 5), 0)
            M[i + 1][i + 1] = QC(Fraction(3, 5), 0)
        matrices.append((f"PythagBlock_{n}", M, True))
    # (c) Hadamard H_4 / 2 (unitary)
    h4 = [
        [1, 1, 1, 1],
        [1, -1, 1, -1],
        [1, 1, -1, -1],
        [1, -1, -1, 1],
    ]
    H4 = [[QC(Fraction(h4[i][j], 2), 0) for j in range(4)] for i in range(4)]
    matrices.append(("Hadamard_4", H4, True))
    # (d) Complex DFT F_4 / 2 (unitary, entries in {+-1/2, +-i/2})
    w4 = [QC(1, 0), QC(0, 1), QC(-1, 0), QC(0, -1)]
    F4 = [[w4[(i * j) % 4] * QC(Fraction(1, 2), 0) for j in range(4)] for i in range(4)]
    matrices.append(("DFT_4", F4, True))
    # (e) Rank-2 rational reflection I_6 - 2(v1 v1^T + v2 v2^T) with orthogonal rational unit vectors
    # v1 = (1/2, 1/2, 1/2, 1/2, 0, 0), v2 = (1/2, -1/2, 0, 0, 1/2, 1/2) -> wait v1.v2 = 0!
    v1 = [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)]
    v2 = [Fraction(1, 2), Fraction(-1, 2), Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 2)]
    R2 = mat_eye(6)
    for i in range(6):
        for j in range(6):
            R2[i][j] = R2[i][j] - QC(2 * (v1[i] * v1[j] + v2[i] * v2[j]), 0)
    matrices.append(("Rank2Refl_6", R2, True))
    # (f) Non-unitary contraction (3/4) I_5 + (1/20) J_5 (doubly stochastic, ||A||_2 = 1)
    DS5 = [[QC(Fraction(4, 5), 0) if i == j else QC(Fraction(1, 20), 0) for j in range(5)] for i in range(5)]
    matrices.append(("DoublyStoch_5", DS5, False))
    # (g) Non-normal upper-triangular contraction [[3/5, 16/25], [0, 3/5]]? Check norm:
    # Earlier: alpha^2 = 1 - beta => beta = 9/25, alpha = 4/5! ||[[4/5, 9/25], [0, 4/5]]||_2 = 1!
    NN4 = [[QC0 for _ in range(4)] for _ in range(4)]
    for b in [0, 2]:
        NN4[b][b] = QC(Fraction(4, 5), 0)
        NN4[b][b + 1] = QC(Fraction(9, 25), 0)
        NN4[b + 1][b + 1] = QC(Fraction(4, 5), 0)
    matrices.append(("NonNormal_4", NN4, False))

    for name, A, is_unitary in matrices:
        n = len(A)
        if is_unitary:
            assert mat_mul(mat_conj_T(A), A) == mat_eye(n), f"{name} not unitary"
        else:
            # Verify ||A||_2 <= 1 + 10^{-6} (in fact <= 1) via strict Sylvester on (1 + eps)^2 I - A^H A
            assert is_op_norm_lt(A, Fraction(1000001, 1000000)), f"{name} not contraction"

        per_val = ryser_qc(A)
        per_sq = per_val.abs2()

        # Compute exact interval [S_lo, S_hi] for S(A) = sum_i (1 - ||r_i||_inf)
        S_lo = Fraction(0)
        S_hi = Fraction(0)
        for i in range(n):
            rmax2 = max(a.abs2() for a in A[i])
            lo, hi = rat_sqrt_bounds(rmax2, 30)
            S_lo += Fraction(1) - hi
            S_hi += Fraction(1) - lo

        # Verify Theorem 1: |Per(A)|^2 <= e * exp(-2 C_cert S_lo), i.e., |Per(A)|^2 * exp(2 C_cert S_lo) <= e
        exp_lb = rat_exp_lower(2 * C_cert * S_lo, 20)
        assert per_sq * exp_lb <= e_hi, f"Theorem 1 failed on {name}"

        # Verify Corollary 1.2 (Prefactor-1): |Per(A)|^2 * exp(2 * c_* * S_lo) <= 1 with c_* = 10^{-19}
        # In fact check even much stronger c = 1/10!
        exp_strong = rat_exp_lower(fdiv(S_lo, Fraction(5)), 20)
        assert per_sq * exp_strong <= Fraction(1), f"Strong prefactor-1 failed on {name}"

        # Verify Corollary 1.1: Frobenius distance to P_n
        # Construct canonicalization D_0 A P_0
        G = [i for i in range(n) if max(a.abs2() for a in A[i]) > Fraction(1, 2)]
        pi = {}
        used = set()
        for i in G:
            j_best = max(range(n), key=lambda j: A[i][j].abs2())
            assert j_best not in used
            pi[i] = j_best
            used.add(j_best)
        rem_cols = [j for j in range(n) if j not in used]
        idx_r = 0
        for i in range(n):
            if i not in pi:
                pi[i] = rem_cols[idx_r]
                idx_r += 1
        # Exact upper bound on ||A - P||_F^2 = sum_i ((1 - |a_{i,pi(i)}|)^2 + ||r_i||_2^2 - |a_{i,pi(i)}|^2)
        frob_hi = Fraction(0)
        for i in range(n):
            row2 = sum((a.abs2() for a in A[i]), Fraction(0))
            diag2 = A[i][pi[i]].abs2()
            d_lo, _ = rat_sqrt_bounds(diag2, 30)
            # (1 - |a|)^2 + row2 - |a|^2 = 1 + row2 - 2|a|
            frob_hi += Fraction(1) + row2 - 2 * d_lo
        assert frob_hi <= 2 * (Fraction(3) + sqrt2_hi) * S_hi + Fraction(1, 1 << 20), f"Cor 1.1 upper failed on {name}"
        if is_unitary:
            # Verify min_{Q in P_n} ||U - Q||_F^2 >= 2 S(U) on the constructed Q (and by Corollary 1.1 for all Q)
            frob_lo = Fraction(0)
            for i in range(n):
                diag2 = A[i][pi[i]].abs2()
                _, d_hi = rat_sqrt_bounds(diag2, 30)
                frob_lo += Fraction(2) - 2 * d_hi
            assert frob_lo + Fraction(1, 1 << 20) >= 2 * S_lo, f"Cor 1.1 lower failed on {name}"

    print(f"      PASS (all {len(matrices)} exact unitary & contraction matrices verified).")


# =============================================================================
# CHECK 4: Lemma 2.3 (Exact Barvinok DP vs Exact Ryser over Q[i])
# =============================================================================
def verify_lemma_2_3():
    print("[4/6] Verifying Lemma 2.3 (Exact Barvinok DP vs Exact Ryser over Q[i])...")
    cases = [
        (3, 1, [QC(1, 0), QC(0, 0), QC(2, -1)]),
        (4, 1, [QC(1, 0), QC(1, 0), QC(0, 0), QC(-1, 2)]),
        (4, 2, [QC(1, 0), QC(0, 0), QC(1, 0), QC(0, 0)]),
        (5, 2, [QC(1, 0), QC(1, 0), QC(1, 0), QC(0, 0), QC(2, 1)]),
        (6, 1, [QC(1, 0), QC(1, 0), QC(1, 0), QC(0, 0), QC(1, 0), QC(0, 0)]),
    ]
    for q, r, d in cases:
        U = [
            [QC(Fraction((i * 3 + a * 5 + 1) % 7 - 3, 4), Fraction((i + a * 2) % 5 - 2, 3)) for a in range(r)]
            for i in range(q)
        ]
        V = [
            [QC(Fraction((j * 2 + a * 3 + 2) % 7 - 3, 5), Fraction((j * 4 - a) % 5 - 2, 4)) for a in range(r)]
            for j in range(q)
        ]
        M = [[(d[i] if i == j else QC0) for j in range(q)] for i in range(q)]
        for i in range(q):
            for j in range(q):
                s = QC0
                for a in range(r):
                    s = s + U[i][a] * V[j][a]
                M[i][j] = M[i][j] + s
        p_ryser = ryser_qc(M)
        p_dp = per_diag_plus_lowrank_qc(d, U, V)
        assert p_ryser == p_dp, f"DP mismatch for q={q}, r={r}: {p_ryser} vs {p_dp}"
    print(f"      PASS (all {len(cases)} exact Gaussian-rational (q, r) cases matched identically).")


# =============================================================================
# CHECK 5: Lemma 2.4 (Exact Deterministic Rational Greedy Low-Rank Split)
# =============================================================================
def greedy_low_rank_split_qc(E, B, delta):
    """Exact implementation of Lemma 2.4 over Q[i]."""
    n = len(E)
    eta = fdiv(delta * delta, 64 * B)
    # b1 = ceil(log2(4 * sqrt(n) / eta))
    _, sqn_hi = rat_sqrt_bounds(Fraction(n), 15)
    thresh = fdiv(4 * sqn_hi, eta)
    b1 = 0
    while (1 << b1) < thresh:
        b1 += 1
    p = (4 * n - 1).bit_length()  # ceil(log2(4n))
    assert (9 ** p) >= 4 * n * (4 ** p)

    R = [[E[i][j] for j in range(n)] for i in range(n)]
    U_cols = []
    V_cols = []
    descents = []

    while not is_op_norm_lt(R, delta):
        fro_before = mat_fro2(R)
        H = mat_mul(mat_conj_T(R), R)
        W = mat_pow(H, p)
        best_num = Fraction(-1)
        best_den = Fraction(1)
        best_w = None
        for j in range(n):
            wj = [W[i][j] for i in range(n)]
            den = vec_norm2(wj)
            if den == 0:
                continue
            Rwj = mat_vec(R, wj)
            num = vec_norm2(Rwj)
            # Compare num / den > best_num / best_den via cross-multiplication
            if num * best_den > best_num * den:
                best_num = num
                best_den = den
                best_w = wj
        assert best_w is not None
        assert 2 * best_num > delta * delta * best_den

        # Rational approximation Nw with |Nw - ||w||_2| <= (eta/4) ||w||_2
        w_norm2 = best_den
        # Choose scale_bits so 2^{-scale_bits} <= (eta/4) * sqrt(w_norm2)
        w_lo_rough, _ = rat_sqrt_bounds(w_norm2, 10)
        if w_lo_rough == 0:
            # Handle very small norm by scaling bits dynamically
            sb = 10
            while True:
                w_lo_rough, _ = rat_sqrt_bounds(w_norm2, sb)
                if w_lo_rough > 0:
                    break
                sb += 10
        target_err = fdiv(eta * w_lo_rough, Fraction(4))
        sb = 10
        while Fraction(1, 1 << sb) > target_err:
            sb += 5
        _, Nw = rat_sqrt_bounds(w_norm2, sb)

        v_tilde = [
            QC(
                rat_round_dyadic(fdiv(best_w[i].re, Nw), b1),
                rat_round_dyadic(fdiv(best_w[i].im, Nw), b1),
            )
            for i in range(n)
        ]
        Rv = mat_vec(R, v_tilde)
        u_tilde = [
            QC(rat_round_dyadic(Rv[i].re, b1), rat_round_dyadic(Rv[i].im, b1))
            for i in range(n)
        ]
        U_cols.append(u_tilde)
        # Note E1 = sum u_tilde v_tilde^H = U V^T where V_col = conj(v_tilde)
        V_cols.append([val.conj() for val in v_tilde])

        # Recompute R = E - sum u_s v_s^H cleanly
        R_new = [[E[i][j] for j in range(n)] for i in range(n)]
        for s_idx in range(len(U_cols)):
            us = U_cols[s_idx]
            vs = V_cols[s_idx]
            for i in range(n):
                for j in range(n):
                    R_new[i][j] = R_new[i][j] - us[i] * vs[j]
        fro_after = mat_fro2(R_new)
        assert fro_after <= fro_before - fdiv(delta * delta, Fraction(4)), (
            f"Descent failed: {fro_before} -> {fro_after}"
        )
        descents.append((fro_before, fro_after))
        R = R_new

    r = len(U_cols)
    U_mat = [[U_cols[a][i] for a in range(r)] for i in range(n)]
    V_mat = [[V_cols[a][j] for a in range(r)] for j in range(n)]
    E1 = [[E[i][j] - R[i][j] for j in range(n)] for i in range(n)]
    assert mat_add(E1, R) == E
    assert mat_fro2(R) <= B
    assert mat_fro2(E1) <= 4 * B
    assert r * delta * delta <= 4 * B
    return U_mat, V_mat, E1, R, descents


def verify_lemma_2_4():
    print("[5/6] Verifying Lemma 2.4 (Deterministic rational greedy low-rank split)...")
    # Test 1: Householder I_5 - (2/5) J_5 + small rational complex skew-Hermitian perturbation
    n = 5
    E_house = [[QC(Fraction(-2, n), 0) for _ in range(n)] for _ in range(n)]
    # Add tiny skew-Hermitian perturbation K with ||K||_2 < 1/40
    K = [[QC0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            val = QC(Fraction(1, 200), Fraction(1, 300)) if (i + j) % 2 == 0 else QC(Fraction(-1, 250), Fraction(1, 200))
            K[i][j] = val
            K[j][i] = -val.conj()
    E = mat_add(E_house, K)
    B = max(Fraction(1), mat_fro2(E))
    delta = Fraction(1, 20)
    U1, V1, E1, E2, descents = greedy_low_rank_split_qc(E, B, delta)
    r = len(U1[0])
    assert r == 1, f"Expected rank 1 for Householder + tiny noise, got {r}"
    assert is_op_norm_lt(E2, delta)

    # Test 2: Rank-2 rational reflection E = -2(v1 v1^T + v2 v2^T) + tiny perturbation (n=6)
    v1 = [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)]
    v2 = [Fraction(1, 2), Fraction(-1, 2), Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 2)]
    E_r2 = [[QC(-2 * (v1[i] * v1[j] + v2[i] * v2[j]), 0) for j in range(6)] for i in range(6)]
    E_r2[0][5] = E_r2[0][5] + QC(Fraction(1, 100), Fraction(1, 100))
    E_r2[5][0] = E_r2[5][0] - QC(Fraction(1, 100), Fraction(-1, 100))
    B2 = max(Fraction(1), mat_fro2(E_r2))
    U2, V2, E1_2, E2_2, desc2 = greedy_low_rank_split_qc(E_r2, B2, delta)
    r2 = len(U2[0])
    assert r2 == 2, f"Expected rank 2 for Rank-2 reflection + tiny noise, got {r2}"
    assert is_op_norm_lt(E2_2, delta)
    print(f"      PASS (Householder+noise r={r}, Rank2Refl+noise r={r2}, strict Frobenius descent & Sylvester verified).")


# =============================================================================
# CHECK 6: Theorem 2 (End-to-End Deterministic Algorithm over Q[i])
# =============================================================================
def estimate_op_norm_upper_qc(A, eps):
    """Exact Stage 1 of Theorem 2: Sylvester binary search returning rational T
    with ||A||_2 < T <= (1 + eps/(16n)) ||A||_2."""
    n = len(A)
    H = mat_mul(mat_conj_T(A), A)
    tr_H = sum((H[i][i].re for i in range(n)), Fraction(0))
    assert tr_H > 0
    lo = fdiv(tr_H, Fraction(n))
    hi = tr_H + Fraction(1, 1 << 20)  # strictly > tr(H) >= ||A||_2^2
    # Wait: ensure hi I - H > 0 strictly
    while not is_hermitian_pd(
        [[(QC(hi, 0) - H[i][j]) if i == j else (-H[i][j]) for j in range(n)] for i in range(n)]
    ):
        hi = hi * 2
    # Binary search until hi <= (1 + eps/(32n)) * lo
    tol_ratio = Fraction(1) + fdiv(eps, Fraction(32 * n))
    while hi > lo * tol_ratio:
        mid = fdiv(lo + hi, Fraction(2))
        M_mid = [[(QC(mid, 0) - H[i][j]) if i == j else (-H[i][j]) for j in range(n)] for i in range(n)]
        if is_hermitian_pd(M_mid):
            hi = mid
        else:
            lo = mid
    # Small-denominator dyadic rational upper bound T >= sqrt(hi) within factor tol_ratio
    T = rat_sqrt_dyadic_upper(hi, tol_ratio)
    assert is_op_norm_lt(A, T)
    return T


def canonicalize_rational_qc(A0, eps):
    """Exact Stage 3 of Theorem 2: returns (A_tilde, det_D_tilde)."""
    n = len(A0)
    G = [i for i in range(n) if max(a.abs2() for a in A0[i]) > Fraction(1, 2)]
    pi = {}
    used = set()
    for i in G:
        j_best = max(range(n), key=lambda j: A0[i][j].abs2())
        assert j_best not in used
        pi[i] = j_best
        used.add(j_best)
    rem_cols = [j for j in range(n) if j not in used]
    idx = 0
    for i in range(n):
        if i not in pi:
            pi[i] = rem_cols[idx]
            idx += 1

    # Permute columns so (A0 P)_{i, i} = A0[i][pi[i]]
    A_perm = [[A0[i][pi[j]] for j in range(n)] for i in range(n)]
    tol_ratio = Fraction(1) + fdiv(eps, Fraction(16 * n))
    d_tilde = []
    det_D = QC1
    for i in range(n):
        zi = A_perm[i][i]
        if zi.is_zero():
            di = QC1
        else:
            mi = rat_sqrt_dyadic_upper(zi.abs2(), tol_ratio)
            di = QC(fdiv(zi.re, mi), fdiv(-zi.im, mi))
        d_tilde.append(di)
        det_D = det_D * di
    A_tilde = [[d_tilde[i] * A_perm[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        assert A_tilde[i][i].im == 0
        assert Fraction(0) <= A_tilde[i][i].re <= Fraction(1)
    assert is_op_norm_lt(A_tilde, Fraction(1))
    return A_tilde, det_D


def deterministic_gurvits_end_to_end(A, eps, S_cutoff_override=None, M_trunc=3):
    """Run all 4 stages of Theorem 2 over Q[i]."""
    n = len(A)
    # Stage 1: Spectral norm T
    T = estimate_op_norm_upper_qc(A, eps)
    A0 = [[QC(fdiv(A[i][j].re, T), fdiv(A[i][j].im, T)) for j in range(n)] for i in range(n)]
    assert is_op_norm_lt(A0, Fraction(1))

    # Stage 2: Structure-theorem check
    S_est = Fraction(0)
    for i in range(n):
        rmax2 = max(a.abs2() for a in A0[i])
        rho_i, _ = rat_sqrt_bounds(rmax2, 20)
        S_est += Fraction(1) - rho_i
    if S_cutoff_override is not None and S_est > S_cutoff_override:
        return QC0, T, "cutoff"

    # Stage 3: Exact rational canonicalization
    A_tilde, det_D = canonicalize_rational_qc(A0, eps)
    E = mat_sub(A_tilde, mat_eye(n))
    B = max(Fraction(1), mat_fro2(E))

    # Stage 4: Greedy low-rank split + Exact Barvinok DP + Ryser Cauchy series
    delta = Fraction(1, 20)
    U1, V1, E1, E2, _ = greedy_low_rank_split_qc(E, B, delta)
    p_tilde = QC0
    for m in range(min(M_trunc, n) + 1):
        bm = QC0
        for S in itertools.combinations(range(n), m):
            S_set = set(S)
            for T_idx in itertools.combinations(range(n), m):
                T_set = set(T_idx)
                sub_E2 = [[E2[i][j] for j in T_idx] for i in S]
                c_st = ryser_qc(sub_E2)
                if c_st.is_zero():
                    continue
                b_bar = per_submatrix_I_plus_lowrank_qc(U1, V1, S_set, T_set)
                bm = bm + c_st * b_bar
        p_tilde = p_tilde + bm

    # Scale back: p_hat = T^n * det(D_tilde)^{-1} * p_tilde
    Tn = Fraction(1)
    for _ in range(n):
        Tn *= T
    p_hat = qc_div(p_tilde * QC(Tn, 0), det_D)
    return p_hat, T, f"active(r={len(U1[0])},M={M_trunc})"


def verify_theorem_2():
    print("[6/6] Verifying Theorem 2 (End-to-End Deterministic Algorithm over Q[i])...")
    eps = Fraction(1, 100)

    # Case A: Scaled, permuted, complex-phased 6x6 Householder * small unitary perturbation (||A||_2 = 2)
    # Unit vector v = (1/3, 1/3, 1/3, 1/3, 1/3, 2/3) has ||v||_2^2 = 1; I_6 - 2 v v^T has 5 diagonal entries 7/9 > 1/sqrt(2)
    # and 1 diagonal entry 1/9 <= 1/sqrt(2), exercising BOTH G and [n]\G in canonicalization!
    n = 6
    v = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(2, 3)]
    H6v = [[QC(1 - 2 * v[i] * v[j], 0) if i == j else QC(-2 * v[i] * v[j], 0) for j in range(n)] for i in range(n)]
    assert mat_mul(mat_conj_T(H6v), H6v) == mat_eye(n)
    t = Fraction(1, 200)
    c_rot = fdiv(1 - t * t, 1 + t * t)
    s_rot = fdiv(2 * t, 1 + t * t)
    U_small = mat_eye(n)
    for b in [0, 2, 4]:
        U_small[b][b] = QC(c_rot, 0)
        U_small[b][b + 1] = QC(0, s_rot)
        U_small[b + 1][b] = QC(0, s_rot)
        U_small[b + 1][b + 1] = QC(c_rot, 0)
    assert mat_mul(mat_conj_T(U_small), U_small) == mat_eye(n)
    perm = [2, 0, 4, 1, 5, 3]
    phases = [
        QC(1, 0),
        QC(0, 1),
        QC(-1, 0),
        QC(0, -1),
        QC(Fraction(3, 5), Fraction(4, 5)),
        QC(Fraction(5, 13), Fraction(-12, 13)),
    ]
    U_prod = mat_mul(H6v, U_small)
    A_caseA = [[phases[i] * U_prod[i][perm[j]] * QC(2, 0) for j in range(n)] for i in range(n)]
    exact_A = ryser_qc(A_caseA)
    est_A, T_A, mode_A = deterministic_gurvits_end_to_end(A_caseA, eps, M_trunc=2)
    err2_A = (est_A - exact_A).abs2()
    bound2_A = eps * eps * Fraction(1 << (2 * n))
    assert err2_A <= bound2_A, f"Case A error too large: {err2_A} > {bound2_A}"
    print(f"      Case A (Permuted+Phased Complex Unitary*2, n=6, {mode_A}): exact err^2 <= eps^2 ||A||^(2n) PASS")

    # Case B: Subunitary non-normal complex contraction near P_n (n=4, ||A||_2 <= 1)
    U_s4 = mat_eye(4)
    U_s4[0][0] = QC(c_rot, 0)
    U_s4[0][1] = QC(s_rot, 0)
    U_s4[1][0] = QC(-s_rot, 0)
    U_s4[1][1] = QC(c_rot, 0)
    U_s4[2][2] = QC(c_rot, 0)
    U_s4[2][3] = QC(0, s_rot)
    U_s4[3][2] = QC(0, s_rot)
    U_s4[3][3] = QC(c_rot, 0)
    D_sub = [
        [QC(Fraction(19, 20), 0), QC0, QC0, QC0],
        [QC0, QC(Fraction(19, 20), 0), QC0, QC0],
        [QC0, QC0, QC(Fraction(9, 10), 0), QC0],
        [QC0, QC0, QC0, QC(Fraction(19, 20), 0)],
    ]
    A_caseB = mat_mul(D_sub, U_s4)
    A_caseB[0][2] = QC(Fraction(1, 50), Fraction(-1, 50))
    exact_B = ryser_qc(A_caseB)
    est_B, T_B, mode_B = deterministic_gurvits_end_to_end(A_caseB, eps, M_trunc=2)
    err2_B = (est_B - exact_B).abs2()
    ratio_B = Fraction(1) + fdiv(eps, Fraction(16 * 4))
    norm_lb_B = fdiv(T_B, ratio_B)
    norm_lb_2n = Fraction(1)
    for _ in range(2 * 4):
        norm_lb_2n *= norm_lb_B
    assert err2_B <= eps * eps * norm_lb_2n, f"Case B error too large"
    print(f"      Case B (Subunitary complex contraction, n=4, {mode_B}): exact err^2 <= eps^2 ||A||^(2n) PASS")

    # Case C: Large-S cutoff branch (DFT_4 / 2 has Per = 0 and S = 2)
    w4 = [QC(1, 0), QC(0, 1), QC(-1, 0), QC(0, -1)]
    F4 = [[w4[(i * j) % 4] * QC(Fraction(1, 2), 0) for j in range(4)] for i in range(4)]
    exact_C = ryser_qc(F4)
    assert exact_C.is_zero()
    est_C_cut, _, mode_C_cut = deterministic_gurvits_end_to_end(F4, eps, S_cutoff_override=Fraction(1))
    assert est_C_cut == exact_C
    print(f"      Case C (DFT_4 large-S cutoff, n=4, {mode_C_cut}): exact err = 0 PASS")


def main():
    verify_lemma_1_1()
    verify_lemma_1_2()
    verify_theorem_1()
    verify_lemma_2_3()
    verify_lemma_2_4()
    verify_theorem_2()
    print("\nPASS")


if __name__ == "__main__":
    main()
