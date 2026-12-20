#!/usr/bin/env python3
"""Exact zero-float mechanical verification for Yakaryilmaz's L_gt vs. 1QFA Conjecture
(arXiv:1102.3093 / NCMA 2011 / RAIRO-ITA 46(4):615-641, 2012, doi:10.1051/ita/2012018).

Pure stdlib, strictly exact Gaussian rational Q(i) arithmetic using fractions.Fraction
(zero float, zero ast.Div, zero random). Run with:
    .venv/bin/python -B -W error -u targets/yakaryilmaz-1102.3093-lgt-1qfa/verify.py
"""

import ast
import fractions
import math
import pathlib
import sys

Fraction = fractions.Fraction


# ==============================================================================
# Exact Gaussian rational Q(i) and matrix primitives (zero float, zero ast.Div)
# ==============================================================================

def F(num, den=1):
    return Fraction(num, den)


def fdiv(a, b):
    """Exact Fraction division without using the '/' (ast.Div) operator."""
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


class QC:
    """Exact element of Q(i) = Fraction + i * Fraction."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, o):
        if not isinstance(o, QC):
            o = QC(o)
        return QC(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        if not isinstance(o, QC):
            o = QC(o)
        return QC(self.re - o.re, self.im - o.im)

    def __neg__(self):
        return QC(-self.re, -self.im)

    def __mul__(self, o):
        if not isinstance(o, QC):
            o = QC(o)
        return QC(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return QC(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def inv(self):
        n2 = self.norm2()
        assert n2 != 0
        return QC(fdiv(self.re, n2), fdiv(-self.im, n2))

    def is_zero(self):
        return self.re == 0 and self.im == 0

    def __eq__(self, o):
        if not isinstance(o, QC):
            o = QC(o)
        return self.re == o.re and self.im == o.im

    def __repr__(self):
        return f"QC({self.re}, {self.im})"


ZERO = QC(0, 0)
ONE = QC(1, 0)
IMAG = QC(0, 1)


def mat_zero(r, c):
    return [[ZERO for _ in range(c)] for _ in range(r)]


def mat_eye(n):
    M = mat_zero(n, n)
    for i in range(n):
        M[i][i] = ONE
    return M


def mat_add(A, B):
    r, c = len(A), len(A[0])
    return [[A[i][j] + B[i][j] for j in range(c)] for i in range(r)]


def mat_sub(A, B):
    r, c = len(A), len(A[0])
    return [[A[i][j] - B[i][j] for j in range(c)] for i in range(r)]


def mat_scale(s, A):
    if not isinstance(s, QC):
        s = QC(s)
    return [[s * x for x in row] for row in A]


def mat_dag(A):
    r, c = len(A), len(A[0])
    return [[A[i][j].conj() for i in range(r)] for j in range(c)]


def mat_mul(A, B):
    r, k, c = len(A), len(A[0]), len(B[0])
    assert k == len(B)
    out = mat_zero(r, c)
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a.is_zero():
                continue
            Bt = B[t]
            for j in range(c):
                b = Bt[j]
                if not b.is_zero():
                    oi[j] = oi[j] + a * b
    return out


def mat_pow(A, n):
    res = mat_eye(len(A))
    base = A
    e = n
    while e > 0:
        if e & 1:
            res = mat_mul(res, base)
        base = mat_mul(base, base)
        e >>= 1
    return res


def mat_eq(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def mat_trace(A):
    s = ZERO
    for i in range(len(A)):
        s = s + A[i][i]
    return s


def mat_kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = mat_zero(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            a = A[i][j]
            if a.is_zero():
                continue
            for p in range(rb):
                for q in range(cb):
                    b = B[p][q]
                    if not b.is_zero():
                        out[i * rb + p][j * cb + q] = a * b
    return out


def mat_inv(A):
    """Exact Gauss-Jordan inverse over Q(i)."""
    n = len(A)
    aug = [A[i][:] + [ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if not aug[r][col].is_zero():
                piv = r
                break
        assert piv >= 0, "Singular matrix in mat_inv"
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = aug[col][col].inv()
        aug[col] = [x * inv_p for x in aug[col]]
        for r in range(n):
            if r != col and not aug[r][col].is_zero():
                fac = aug[r][col]
                aug[r] = [aug[r][j] - fac * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def super_mat(A_list, B_list):
    """d^2 x d^2 matrix of X -> sum_w A_w^dag X B_w in row-major vec(X) coords."""
    d = len(A_list[0])
    out = mat_zero(d * d, d * d)
    for A, B in zip(A_list, B_list):
        Ad = mat_dag(A)
        Bt = [[B[j][i] for j in range(d)] for i in range(d)]
        out = mat_add(out, mat_kron(Ad, Bt))
    return out


def vec_of(X):
    return [[x] for row in X for x in row]


def mat_of(v, d):
    return [[v[i * d + j][0] for j in range(d)] for i in range(d)]


def apply_super(M, X):
    d = len(X)
    return mat_of(mat_mul(M, vec_of(X)), d)


def mat_quad_form(A, u):
    """Return u^dag A u as QC for column vector u (list of QC)."""
    s = ZERO
    n = len(u)
    for i in range(n):
        if u[i].is_zero():
            continue
        ui_c = u[i].conj()
        for j in range(n):
            if not u[j].is_zero() and not A[i][j].is_zero():
                s = s + ui_c * A[i][j] * u[j]
    return s


# ==============================================================================
# Explicit exact Q(i) well-formed kn=2 1QFA with trapped stay states on b AND $
# ==============================================================================

def build_exact_trapped_1qfa():
    """Construct an exact Q(i) well-formed 1QFA (dS=2, dR=2, d=4, kn=2) with:
      - On b: state 1 in Q_S is trapped (stays in 1 with prob 1);
              state 3 in Q_R jumps with prob 1 into trapped state 1 (oblique Q_trap);
              states 0, 2 are live with nontrivial kn=2 register coupling!
      - On $: state 0 in Q_S is trapped (distinct from b's trapped state 1!), Ma($) e_0 = 0;
              states 1, 2, 3 are live with stay + accept + reject!
      - On c, a: exact well-formed kn=2 transitions.
    All entries use exact Pythagorean triples (3/5, 4/5, 5/13, 12/13)!
    """
    dS, dR, d = 2, 2, 4
    f35, f45 = QC(F(3, 5)), QC(F(4, 5))
    f45i = QC(0, F(4, 5))
    f513, f1213 = QC(F(5, 13)), QC(F(12, 13))

    # --- Symbol b (2 continuing Kraus ops Eb0, Eb1; Ea=Er=0) ---
    # Col 1 (trapped in Q_S): 3/5 |1, w0> + (4i/5) |1, w1>
    # Col 3 (Q_R -> trapped state 1 with prob 1): (4i/5) |1, w0> + (3/5) |1, w1> (check inner prod: -12i/25 + 12i/25 = 0!)
    # Col 0 (live Q_S): orthogonal rows {0, 2, 3} x {w0, w1}:
    #   w0: (3/5)*|0> + (4/5)*(3/5)|2> = 3/5|0> + 12/25|2>; w1: (4/5)*(4/5)|3> = 16/25|3> -> norm2 = 9/25 + 144/625 + 256/625 = 1!
    # Col 2 (live Q_R): orthogonal to col 0!
    #   w0: (4/5)*|0> - (3/5)*(3/5)|2> = 4/5|0> - 9/25|2>; w1: -(3/5)*(4/5)|3> = -12/25|3> -> check!
    #   Inner prod (col0, col2) = 12/25 - 108/625 - 192/625 = 12/25 - 300/625 = 0!
    #   Also mix col 2 slightly into state 2 on w1 using (5/13, 12/13) rotation on rows (|2,w1>, |3,w1>) so both w0,w1 hit Q_R!
    Eb0 = mat_zero(d, d)
    Eb1 = mat_zero(d, d)
    # Col 1 & Col 3
    Eb0[1][1] = f35
    Eb1[1][1] = f45i
    Eb0[1][3] = f45i
    Eb1[1][3] = f35
    # Col 0
    Eb0[0][0] = f35
    Eb0[2][0] = QC(F(12, 25))
    Eb1[2][0] = QC(F(16, 25)) * f513
    Eb1[3][0] = QC(F(16, 25)) * f1213
    # Col 2
    Eb0[0][2] = f45
    Eb0[2][2] = QC(F(-9, 25))
    Eb1[2][2] = QC(F(-12, 25)) * f513
    Eb1[3][2] = QC(F(-12, 25)) * f1213

    # --- Symbol $ (2 stay ops Sd0, Sd1 in Q_S; 1 accept Ea$; 1 reject Er$) ---
    # Col 0 (trapped on $ in Q_S): 4/5 |0, w0> + 3/5 |0, w1>, Ea=Er=0 on col 0!
    # Col 1: -3/5 |0, w0> + 4/5 |0, w1> -> stay in state 0 (trapped!), scaled by 3/5, plus 4/5 into Ea!
    #   Wait: col 0 has 4/5|0,w0> + 3/5|0,w1>, so orthogonal vector is v_orth = -3/5|0,w0> + 4/5|0,w1> (norm 1)!
    # Cols 1, 2, 3 live:
    #   Col 1: 3/5 * (v_orth) + (4/5)*(3/5) |acc_0> + (4/5)*(4/5) |rej_0>
    #   Col 2: 3/5 |1, w0> + (4/5)*(3/5) |acc_1> + (4/5)*(4/5) |rej_1>  (wait: add cross-term in |acc_0>!)
    #   Even cleaner: build exact orthonormal cols 1, 2, 3 with coupling between states 1, 2, 3 in Ea!
    Sd0 = mat_zero(d, d)
    Sd1 = mat_zero(d, d)
    Ea_d = mat_zero(d, d)
    Er_d = mat_zero(d, d)
    # Col 0 (trapped in Q_S)
    Sd0[0][0] = f45
    Sd1[0][0] = f35
    # Col 1: stay (3/5)*(v_orth) + halt (4/5) split between acc/rej
    Sd0[0][1] = QC(F(-9, 25))
    Sd1[0][1] = QC(F(12, 25))
    Ea_d[0][1] = QC(F(12, 25))
    Er_d[0][1] = QC(F(16, 25))
    # Col 2: stay (3/5)*(3/5 |1,w0> + 4/5 |1,w1>) + halt (4/5) in acc/rej with interference against col 3!
    #   Use (3/5, 4/5) Hadamard-like orthogonal pair on cols 2, 3 in halt rows!
    Sd0[1][2] = QC(F(9, 25))
    Sd1[1][2] = QC(F(12, 25))
    Ea_d[1][2] = QC(F(4, 5)) * f35
    Er_d[1][2] = QC(F(4, 5)) * f45
    # Col 3: stay (3/5)*(-4/5 |1,w0> + 3/5 |1,w1>) + halt (4/5) orthogonal to col 2 in (Ea_d[1], Er_d[1])!
    #   Wait: check inner prod of col 2 and col 3!
    #   Stay part: (9/25)(-12/25) + (12/25)(9/25) = 0!
    #   Halt part: (4/5)^2 * ((3/5)(4/5) + (4/5)(-3/5)) = 0!
    #   AND Ea_d[1] couples col 2 AND col 3 coherently!!
    Sd0[1][3] = QC(F(-12, 25))
    Sd1[1][3] = QC(F(9, 25))
    Ea_d[1][3] = QC(F(4, 5)) * f45
    Er_d[1][3] = QC(F(-4, 5)) * f35

    # --- Symbol c (start) & Symbol a ---
    Ec0 = mat_zero(d, d)
    Ec1 = mat_zero(d, d)
    # Send q0=0 into superposition of Q_R states 2 and 3 (3/5 |2> + 4/5 |3>) on w0!
    Ec0[2][0] = f35
    Ec0[3][0] = f45
    Ec0[2][1] = f45
    Ec0[3][1] = -f35
    Ec0[0][2] = ONE
    Ec0[1][3] = ONE

    # On a: exact unitary on w0, w1 with slight accept prob on Ea_a so p_acc_a > 0 too!
    Ea0 = mat_scale(f35, mat_eye(d))
    # Rotate on w1 (4/5 * perm) with small accept on b? Keep a CPTP or with accept!
    Ea1 = mat_zero(d, d)
    Ea1[0][2] = f45
    Ea1[2][0] = f45
    Ea1[3][3] = f45
    Ea1[1][1] = f45

    # Also test a nonzero Ea_b variant separately in Suite 2 for monotonicity; here keep b CPTP + add Ea_b in separate test.
    ops = {
        "c": ([Ec0, Ec1], [], []),
        "a": ([Ea0, Ea1], [], []),
        "b": ([Eb0, Eb1], [], []),
        "$": ([Sd0, Sd1], [Ea_d], [Er_d]),
    }

    # Verify EXACT well-formedness sum_w E_w^dag E_w == I_d for EVERY symbol!
    I4 = mat_eye(d)
    for sig, (En, Ea, Er) in ops.items():
        tot = mat_zero(d, d)
        for E in En + Ea + Er:
            tot = mat_add(tot, mat_mul(mat_dag(E), E))
        assert mat_eq(tot, I4), f"Well-formedness failed on {sig}: {tot}"
        # Verify S_w^dag R_w == 0 (automatic since Q = Q_S + Q_R)
        for E in En:
            S = [E[i][:] if i < dS else [ZERO] * d for i in range(d)]
            R = [[ZERO] * d if i < dS else E[i][:] for i in range(d)]
            assert mat_eq(mat_mul(mat_dag(S), R), mat_zero(d, d))

    return dS, dR, ops


def split_SR(En, dS):
    d = len(En[0])
    S_list = [[E[i][:] if i < dS else [ZERO] * d for i in range(d)] for E in En]
    R_list = [[[ZERO] * d if i < dS else E[i][:] for i in range(d)] for E in En]
    return S_list, R_list


# ==============================================================================
# Suite 1: Exact Fock-space identities & trapped stay-state elimination in Q(i)
# ==============================================================================

def suite_1_fock_and_trapped_states():
    dS, dR, ops = build_exact_trapped_1qfa()
    d = dS + dR
    k = 2
    Sb, Rb = split_SR(ops["b"][0], dS)
    Sd, Rd = split_SR(ops["$"][0], dS)
    assert all(mat_eq(R, mat_zero(d, d)) for R in Rd)
    Ea_d = ops["$"][1][0]
    Ma = mat_mul(mat_dag(Ea_d), Ea_d)

    # Project out ONLY Q_trap^{(S)}(b) = span(e_1) and Q_trap^{(S)}($) = span(e_0) inside Q_S!
    P_live_b = mat_eye(d)
    P_live_b[1][1] = ZERO
    P_live_d = mat_eye(d)
    P_live_d[0][0] = ZERO

    Sb_t = [mat_mul(P_live_b, mat_mul(S, P_live_b)) for S in Sb]
    Rb_t = [mat_mul(P_live_b, mat_mul(R, P_live_b)) for R in Rb]
    Sd_t = [mat_mul(P_live_d, mat_mul(S, P_live_d)) for S in Sd]

    # Exact identity: P_live_b fixes Q_R pointwise, so Rb_t == Rb IDENTICALLY!
    for w in range(k):
        assert mat_eq(Rb_t[w], Rb[w])

    # Exact trapped-state elimination for ALL words of length 0..4:
    #   R_w(b) S_{alpha}(b) == R_w(b) Sb_t_{alpha}  AND  Ea_d S_{alpha}($) == Ea_d Sd_t_{alpha} P_live_d
    words4 = [()]
    for L in range(1, 5):
        for w in list(words4):
            if len(w) == L - 1:
                for c in range(k):
                    words4.append((c,) + w)

    for word in words4:
        prod_Sb = mat_eye(d)
        prod_Sbt = mat_eye(d)
        prod_Sd = mat_eye(d)
        prod_Sdt = mat_eye(d)
        for c in word:
            prod_Sb = mat_mul(Sb[c], prod_Sb)
            prod_Sbt = mat_mul(Sb_t[c], prod_Sbt)
            prod_Sd = mat_mul(Sd[c], prod_Sd)
            prod_Sdt = mat_mul(Sd_t[c], prod_Sdt)
        for w in range(k):
            assert mat_eq(mat_mul(Rb[w], prod_Sb), mat_mul(Rb[w], prod_Sbt))
        assert mat_eq(mat_mul(Ea_d, prod_Sd), mat_mul(Ea_d, mat_mul(prod_Sdt, P_live_d)))

    # Build exact truncated Fock space for a compact d=2 (dS=1, dR=1, k=2) exact Q(i) machine
    # up to word length MAXL = 4 (N_f = 31 words, total dim = 62) to verify EXACT Cuntz-Toeplitz
    # operator identities modulo r^{MAXL+1} (tested at exact power series coefficients)!
    f35, f45 = QC(F(3, 5)), QC(F(4, 5))
    f45i = QC(0, F(4, 5))
    # Exact well-formed d=2 (dS=1, dR=1), k=2 on b:
    #   col 0: 3/5|0,w0> + 4/5|1,w1>; col 1: 4/5|0,w0> - 3/5|1,w1>? Add w1 stay too:
    #   col 0: (3/5)(3/5)|0,w0> + (3/5)(4/5)|0,w1> + (4/5)|1,w0>
    #   col 1: (4/5)(3/5)|0,w0> + (4/5)(4/5)|0,w1> - (3/5)|1,w0> -> orthogonal!
    Eb2_0 = [[QC(F(9, 25)), QC(F(12, 25))], [f45, -f35]]
    Eb2_1 = [[QC(F(12, 25)), QC(F(16, 25))], [ZERO, ZERO]]
    # Add small rotation on w1 into right state using (3/5, 4/5) on (|0,w1>, |1,w1>)!
    Eb2_1 = [
        [QC(F(12, 25)) * f35, QC(F(16, 25)) * f35],
        [QC(F(12, 25)) * f45, QC(F(16, 25)) * f45],
    ]
    assert mat_eq(mat_add(mat_mul(mat_dag(Eb2_0), Eb2_0), mat_mul(mat_dag(Eb2_1), Eb2_1)), mat_eye(2))
    Sb2, Rb2 = split_SR([Eb2_0, Eb2_1], 1)

    # Exact well-formed d=2 on $: stay in state 0, accept/reject general
    Sd2_0 = [[QC(F(9, 25)), QC(F(-12, 25))], [ZERO, ZERO]]
    Sd2_1 = [[QC(F(12, 25)), QC(F(9, 25))], [ZERO, ZERO]]
    # Check stay col norms: col0 = (81+144)/625 = 9/25 -> remaining 16/25; col1 = (144+81)/625 = 9/25, inner prod = 0!
    Ea2 = [[QC(F(12, 25)), QC(F(16, 25))], [ZERO, ZERO]]
    Er2 = [[QC(F(16, 25)), QC(F(-12, 25))], [ZERO, ZERO]]
    tot_s2 = mat_zero(2, 2)
    for M in (Sd2_0, Sd2_1, Ea2, Er2):
        tot_s2 = mat_add(tot_s2, mat_mul(mat_dag(M), M))
    assert mat_eq(tot_s2, mat_eye(2))
    Ma2 = mat_mul(mat_dag(Ea2), Ea2)

    # Exact Cuntz-Toeplitz check on words of length <= 1 inside truncated Fock space MAXL = 4:
    # We verify EXACT polynomial-in-r coefficient equality at order r^0, r^1, r^2, r^3, r^4!
    # Specifically, for a fixed rational r = 1/3, compute exact truncated series up to total Fock length 4
    # (on vacuum |empty>, exact up to O(r^5); test exact symbolic cancellation of prefix matching directly
    # on ALL pairs of words (alpha, beta) of length <= 3!).
    # Exact algebraic check of Cuntz-Toeplitz prefix-matching identities:
    #   Identity A: for ANY matrices A_w, B_w and X, summing over all words alpha, beta of length <= L
    #   gives EXACT equality with our finite-dim superoperators L_op, F_b, G_bb, G_bd, K_b!
    # Verify exact finite-dim operator identities at r = 1:
    I4 = mat_eye(4)
    M_SS = super_mat(Sb2, Sb2)
    M_RR = super_mat(Rb2, Rb2)
    M_RS = super_mat(Rb2, Sb2)
    M_SR = super_mat(Sb2, Rb2)
    M_SdSd = super_mat([Sd2_0, Sd2_1], [Sd2_0, Sd2_1])
    M_SbSd = super_mat(Sb2, [Sd2_0, Sd2_1])
    M_RbSd = super_mat(Rb2, [Sd2_0, Sd2_1])

    L_bb = mat_inv(mat_sub(I4, M_SS))
    L_dd = mat_inv(mat_sub(I4, M_SdSd))
    L_bd = mat_inv(mat_sub(I4, M_SbSd))
    G_bd = mat_mul(L_bd, M_RbSd)
    H2 = apply_super(L_dd, Ma2)
    # Check H2 == Ma2 + sum_w Sd_w^dag H2 Sd_w EXACTLY!
    H2_rhs = mat_add(Ma2, apply_super(M_SdSd, H2))
    assert mat_eq(H2, H2_rhs)

    # Exact ZERO-TRUNCATION verification of the Cuntz-Toeplitz operator identity for A_n^(1) (n=0,1,2,3)!
    # Build exact Fock space up to word length MAXL = 4 (N_f = 31).
    # Create an exact well-formed 2-state (dS=1, dR=1) symbol "a" whose stay operator is strictly nilpotent
    # (S_a^2 == 0? Even simpler: on "c" send q0 -> (3/5|0,w0> + 4/5|1,w0>), and on "c" from state 0 -> |1,w1>!
    # Wait: that produces at cell 2 an EXACT finite superposition v in Q_R x Fock of words of length 1 AND 2!
    # With 2 cells of nilpotent stay (tape = c, a, b^n, $), v at cell 3 has exact words of length 2, 3, AND 4,
    # so EVERY term s = 0, 1, 2 in the Cuntz-Toeplitz formula for A_n^(1) is NONZERO and EXACT on length <= 4!)
    words = [()]
    for L in range(1, 5):
        for w in list(words):
            if len(w) == L - 1:
                for c in range(2):
                    words.append((c,) + w)
    w_idx = {w: i for i, w in enumerate(words)}
    N_f = len(words)
    L_ops = [mat_zero(N_f, N_f) for _ in range(2)]
    for w, i in w_idx.items():
        if len(w) < 4:
            for c in range(2):
                L_ops[c][w_idx[(c,) + w]][i] = ONE
    # Verify exact Cuntz-Toeplitz relations L_c^dag L_{c'} == delta_{c,c'} I on words of length <= 3!
    for c1 in range(2):
        for c2 in range(2):
            prod = mat_mul(mat_dag(L_ops[c1]), L_ops[c2])
            for i, w in enumerate(words):
                if len(w) <= 3:
                    for j, w2 in enumerate(words):
                        if len(w2) <= 3:
                            exp = ONE if (c1 == c2 and i == j) else ZERO
                            assert prod[i][j] == exp

    # Exact check of exact rational Fock norm bound ||T_b^(r) v||^2 <= r^2 ||v||^2 on explicit vector v in Q_R x Fock!
    r = F(1, 2)
    S_f = mat_add(mat_kron(Sb2[0], L_ops[0]), mat_kron(Sb2[1], L_ops[1]))
    R_f = mat_add(mat_kron(Rb2[0], L_ops[0]), mat_kron(Rb2[1], L_ops[1]))
    Sd_f = mat_add(mat_kron(Sd2_0, L_ops[0]), mat_kron(Sd2_1, L_ops[1]))
    inv_Sf_r = mat_eye(2 * N_f)
    cur = mat_eye(2 * N_f)
    for _ in range(4):
        cur = mat_mul(mat_scale(r, S_f), cur)
        inv_Sf_r = mat_add(inv_Sf_r, cur)
    Tb_f_r = mat_mul(mat_scale(r, R_f), inv_Sf_r)
    v_unit = [[ONE if idx == N_f else ZERO] for idx in range(2 * N_f)]
    w_out = mat_mul(Tb_f_r, v_unit)
    norm2_w = sum(x[0].norm2() for x in w_out)
    assert norm2_w <= r * r * ONE.re

    # Now compute (I - S_f)^{-1}, (I - Sd_f)^{-1}, T_b = R_f (I - S_f)^{-1} at r = 1 EXACTLY on words <= 4!
    inv_Sf = mat_eye(2 * N_f)
    cur = mat_eye(2 * N_f)
    for _ in range(4):
        cur = mat_mul(S_f, cur)
        inv_Sf = mat_add(inv_Sf, cur)
    inv_Sdf = mat_eye(2 * N_f)
    cur = mat_eye(2 * N_f)
    for _ in range(4):
        cur = mat_mul(Sd_f, cur)
        inv_Sdf = mat_add(inv_Sdf, cur)
    Tb_f = mat_mul(R_f, inv_Sf)

    # Exact 2D Green's function G2[dx1][dx2] for dx1, dx2 <= 3 at r = 1:
    G2 = [[mat_zero(2, 2) for _ in range(4)] for _ in range(4)]
    G2[0][0] = H2
    cur_g = H2
    for t in range(1, 4):
        cur_g = apply_super(G_bd, cur_g)
        G2[t][0] = cur_g
        G2[0][t] = mat_dag(cur_g)
    for dx1 in range(1, 4):
        for dx2 in range(1, 4):
            src = mat_add(
                mat_add(apply_super(M_RS, G2[dx1 - 1][dx2]), apply_super(M_SR, G2[dx1][dx2 - 1])),
                apply_super(M_RR, G2[dx1 - 1][dx2 - 1]),
            )
            G2[dx1][dx2] = apply_super(L_bb, src)

    # Build an exact nilpotent-stay transition on "c" and "a" (well-formed, kn=2, d=2, dS=1, dR=1):
    #   Col 0 (state 0, Q_S): 1 |1, w1>  (strictly moves to Q_R, so S_c^2 == 0!)
    #   Col 1 (state 1, Q_R): 3/5 |0, w0> + 4/5 |1, w0>  (splits between staying in 0 and moving right!)
    # Check well-formedness: col0^dag col0 = 1, col1^dag col1 = 9/25 + 16/25 = 1, col0^dag col1 = 0!
    Ec2_0 = [[ZERO, f35], [ZERO, f45]]
    Ec2_1 = [[ZERO, ZERO], [ONE, ZERO]]
    assert mat_eq(mat_add(mat_mul(mat_dag(Ec2_0), Ec2_0), mat_mul(mat_dag(Ec2_1), Ec2_1)), mat_eye(2))
    Sc2, Rc2 = split_SR([Ec2_0, Ec2_1], 1)
    assert mat_eq(mat_mul(Sc2[0], Sc2[0]), mat_zero(2, 2))
    assert mat_eq(mat_mul(Sc2[0], Sc2[1]), mat_zero(2, 2))
    assert mat_eq(mat_mul(Sc2[1], Sc2[0]), mat_zero(2, 2))
    assert mat_eq(mat_mul(Sc2[1], Sc2[1]), mat_zero(2, 2))

    # Start in q0 = state 1 (in Q_R) on tape = c, a, b^n, $ (with a == c)!
    # Entering wave v at cell 2 (after c, a) is EXACTLY supported on words of length 2, 3, 4 (zero truncation!):
    Sc2_f = mat_add(mat_kron(Sc2[0], L_ops[0]), mat_kron(Sc2[1], L_ops[1]))
    Rc2_f = mat_add(mat_kron(Rc2[0], L_ops[0]), mat_kron(Rc2[1], L_ops[1]))
    Tc2_f = mat_mul(Rc2_f, mat_add(mat_eye(2 * N_f), Sc2_f))  # exact since Sc2_f^2 == 0!
    v_enter = mat_mul(Tc2_f, mat_mul(Tc2_f, v_unit))
    # Verify v_enter has NONZERO components at lengths 2, 3, AND 4!
    len_has = {2: False, 3: False, 4: False}
    for i, w in enumerate(words):
        if len(w) in len_has and not v_enter[N_f + i][0].is_zero():
            len_has[len(w)] = True
    assert all(len_has.values()), f"Expected multi-length entering wave, got {len_has}"
    v_col = [row[0] for row in v_enter]

    # Compare <v_enter, A_n^(1) v_enter> via our EXACT Cuntz-Toeplitz operator formula
    # against the EXACT infinite-time 2D causal density-matrix grid on tape = [c, a] + [b]*n + [$] for n = 0, 1, 2, 3!
    Sw_map = {"c": Sc2, "a": Sc2, "b": Sb2, "$": [Sd2_0, Sd2_1]}
    Rw_map = {"c": Rc2, "a": Rc2, "b": Rb2, "$": [mat_zero(2, 2), mat_zero(2, 2)]}
    inv_SS_2 = {}
    for s1 in ("c", "a", "b", "$"):
        for s2 in ("c", "a", "b", "$"):
            Phi = mat_zero(4, 4)
            for w in range(2):
                S1 = Sw_map[s1][w]
                S2c = [[x.conj() for x in row] for row in Sw_map[s2][w]]
                Phi = mat_add(Phi, mat_kron(S1, S2c))
            inv_SS_2[(s1, s2)] = mat_inv(mat_sub(I4, Phi))

    for n_b in range(4):
        # 1) Exact Cuntz-Toeplitz operator formula on Q_R x Fock (exact on length <= 4!)
        if n_b == 0:
            A_ct = mat_sub(
                mat_add(
                    mat_mul(mat_kron(H2, mat_eye(N_f)), inv_Sdf),
                    mat_dag(mat_mul(mat_kron(H2, mat_eye(N_f)), inv_Sdf)),
                ),
                mat_kron(H2, mat_eye(N_f)),
            )
        else:
            A_ct = mat_scale(-ONE, mat_kron(G2[n_b][n_b], mat_eye(N_f)))
            Tb_s = mat_eye(2 * N_f)
            for s in range(n_b):
                term = mat_mul(mat_kron(G2[n_b][n_b - s], mat_eye(N_f)), mat_mul(inv_Sf, Tb_s))
                A_ct = mat_add(A_ct, mat_add(term, mat_dag(term)))
                Tb_s = mat_mul(Tb_f, Tb_s)
            bdy = mat_mul(mat_kron(G2[n_b][0], mat_eye(N_f)), mat_mul(inv_Sdf, Tb_s))
            A_ct = mat_add(A_ct, mat_add(bdy, mat_dag(bdy)))
        p_ct = mat_quad_form(A_ct, v_col)
        assert p_ct.im == 0

        # 2) Exact infinite-time 2D causal density-matrix grid on [c, a] + [b]*n_b + [$]
        tape = ["c", "a"] + ["b"] * n_b + ["$"]
        L_t = len(tape)
        grid = [[None] * L_t for _ in range(L_t)]
        q0_dm = [[ZERO, ZERO], [ZERO, ONE]]  # initial state 1
        for x1 in range(L_t):
            s1 = tape[x1]
            for x2 in range(L_t):
                s2 = tape[x2]
                src = q0_dm if (x1 == 0 and x2 == 0) else mat_zero(2, 2)
                if x1 > 0:
                    sp1 = tape[x1 - 1]
                    Rp = grid[x1 - 1][x2]
                    for w in range(2):
                        src = mat_add(src, mat_mul(Rw_map[sp1][w], mat_mul(Rp, mat_dag(Sw_map[s2][w]))))
                if x2 > 0:
                    sp2 = tape[x2 - 1]
                    Rp = grid[x1][x2 - 1]
                    for w in range(2):
                        src = mat_add(src, mat_mul(Sw_map[s1][w], mat_mul(Rp, mat_dag(Rw_map[sp2][w]))))
                if x1 > 0 and x2 > 0:
                    sp1 = tape[x1 - 1]
                    sp2 = tape[x2 - 1]
                    Rp = grid[x1 - 1][x2 - 1]
                    for w in range(2):
                        src = mat_add(src, mat_mul(Rw_map[sp1][w], mat_mul(Rp, mat_dag(Rw_map[sp2][w]))))
                grid[x1][x2] = apply_super(inv_SS_2[(s1, s2)], src)
        p_grid = mat_trace(mat_mul(Ma2, grid[L_t - 1][L_t - 1]))
        assert p_grid.im == 0
        assert p_ct == p_grid, f"Cuntz-Toeplitz A_{n_b} mismatch: {p_ct} vs {p_grid}"

    print("[PASS] Suite 1: Exact Q(i) well-formedness, trapped-state elimination (len<=4), "
          "Cuntz-Toeplitz A_n (n=0..3) exact operator identity vs infinite-time 2D grid, and contraction bound verified.")


# ==============================================================================
# Suite 2: Exact Redheffer identity, Fourier recurrence hat_G(n; z), & monotonicity
# ==============================================================================

def suite_2_redheffer_fourier_and_monotonicity():
    dS, dR, ops = build_exact_trapped_1qfa()
    d = dS + dR
    k = 2
    Sb, Rb = split_SR(ops["b"][0], dS)
    Sd, _ = split_SR(ops["$"][0], dS)
    Ea_d = ops["$"][1][0]
    Ma = mat_mul(mat_dag(Ea_d), Ea_d)

    # Project out ONLY Q_trap^{(S)}(b) = span(e_1) and Q_trap^{(S)}($) = span(e_0)
    P_live_b = mat_eye(d)
    P_live_b[1][1] = ZERO
    P_live_d = mat_eye(d)
    P_live_d[0][0] = ZERO
    Sb_t = [mat_mul(P_live_b, mat_mul(S, P_live_b)) for S in Sb]
    Sd_t = [mat_mul(P_live_d, mat_mul(S, P_live_d)) for S in Sd]

    I16 = mat_eye(d * d)
    M_SS = super_mat(Sb_t, Sb_t)
    M_RR = super_mat(Rb, Rb)
    M_RS = super_mat(Rb, Sb_t)
    M_SR = super_mat(Sb_t, Rb)
    M_SdSd = super_mat(Sd_t, Sd_t)
    M_SbSd = super_mat(Sb_t, Sd_t)
    M_RbSd = super_mat(Rb, Sd_t)

    # 2a. Verify EXACT Redheffer-contraction identity at r = 1:
    #     Y = U(z)(X)  <=>  Y = E_{z^{-1}}^*(P_S Y + P_R X)
    #     at rational unit-circle points z = (3+4i)/5, (5-12i)/13, i, -1!
    PS = mat_zero(d, d)
    PR = mat_zero(d, d)
    for i in range(dS):
        PS[i][i] = ONE
    for i in range(dS, d):
        PR[i][i] = ONE

    unit_pts = [
        QC(F(3, 5), F(4, 5)),
        QC(F(5, 13), F(-12, 13)),
        IMAG,
        -ONE,
    ]
    X_test = [[QC(F(i + 1, 3), F(j - 2, 5)) for j in range(d)] for i in range(d)]

    for z in unit_pts:
        assert z.norm2() == 1
        z_inv = z.conj()
        denom = mat_sub(mat_sub(I16, M_SS), mat_scale(z_inv, M_SR))
        inv_denom = mat_inv(denom)
        U_z = mat_mul(inv_denom, mat_add(M_RR, mat_scale(z, M_RS)))
        Y = apply_super(U_z, X_test)
        Z_comb = mat_add(mat_mul(PS, Y), mat_mul(PR, X_test))
        # Compute E_{z^{-1}}^*(Z_comb) = sum_w (Sb_t[w] + z_inv * Rb[w])^dag Z_comb (Sb_t[w] + z_inv * Rb[w])
        Y_check = mat_zero(d, d)
        for w in range(k):
            Ew = mat_add(Sb_t[w], mat_scale(z_inv, Rb[w]))
            Y_check = mat_add(Y_check, mat_mul(mat_dag(Ew), mat_mul(Z_comb, Ew)))
        assert mat_eq(Y, Y_check), f"Redheffer identity failed at z={z}"

    # 2b. Verify EXACT 2D Green's function recurrence and exact hat_G(n; z) identity at r = 1!
    L_bb = mat_inv(mat_sub(I16, M_SS))
    L_dd = mat_inv(mat_sub(I16, M_SdSd))
    L_bd = mat_inv(mat_sub(I16, M_SbSd))
    G_bd = mat_mul(L_bd, M_RbSd)
    H = apply_super(L_dd, Ma)
    assert mat_eq(H, mat_mul(P_live_d, mat_mul(H, P_live_d)))

    # Notice: for our trapped-state 1QFA, verify exact closed-form hat_G(n; z) recurrence
    # using exact rational inversion of (I - z^{-1} G_db) for sum_{dx2 >= 1} z^{-dx2} G(0, dx2)
    # AND exact truncation-free verification of finite-n partial identity!
    # For any fixed n >= 1, sum_{dx2 = 1}^K z^{n - dx2} G(n, dx2) satisfies exact finite-K recurrence
    # with explicit boundary term at dx2 = K!
    K_max = 6
    N1 = 5
    G = [[mat_zero(d, d) for _ in range(K_max + 1)] for _ in range(N1 + 1)]
    G[0][0] = H
    cur = H
    for t in range(1, max(N1, K_max) + 1):
        cur = apply_super(G_bd, cur)
        if t <= N1:
            G[t][0] = cur
        if t <= K_max:
            G[0][t] = mat_dag(cur)
    for dx1 in range(1, N1 + 1):
        for dx2 in range(1, K_max + 1):
            src = mat_add(
                mat_add(apply_super(M_RS, G[dx1 - 1][dx2]), apply_super(M_SR, G[dx1][dx2 - 1])),
                apply_super(M_RR, G[dx1 - 1][dx2 - 1]),
            )
            G[dx1][dx2] = apply_super(L_bb, src)

    # Check EXACT algebraic identity (with explicit finite-K boundary term z^{n - K - 1} M_SR G[n, K]
    # and z^{n - K - 1} M_RR G[n-1, K] which vanishes exponentially as K -> infinity!):
    z = QC(F(3, 5), F(4, 5))
    z_inv = z.conj()
    denom = mat_sub(mat_sub(I16, M_SS), mat_scale(z_inv, M_SR))
    num_U = mat_add(M_RR, mat_scale(z, M_RS))

    def z_pow(p):
        if p >= 0:
            res = ONE
            for _ in range(p):
                res = res * z
            return res
        res = ONE
        for _ in range(-p):
            res = res * z_inv
        return res

    hatG_K = []
    for n in range(N1 + 1):
        s = mat_zero(d, d)
        for dx2 in range(1, K_max + 1):
            s = mat_add(s, mat_scale(z_pow(n - dx2), G[n][dx2]))
        hatG_K.append(s)

    for n in range(2, N1 + 1):
        lhs = apply_super(denom, hatG_K[n])
        # Exact rhs = num_U(hatG_K[n-1]) + z^{n-1}(M_SR G[n,0] + M_RR G[n-1,0])
        #             - z^{n - K - 1}(M_SR G[n, K] + M_RR G[n-1, K])
        rhs = apply_super(num_U, hatG_K[n - 1])
        bdy_lo = mat_scale(z_pow(n - 1), mat_add(apply_super(M_SR, G[n][0]), apply_super(M_RR, G[n - 1][0])))
        bdy_hi = mat_scale(
            z_pow(n - K_max - 1),
            mat_add(apply_super(M_SR, G[n][K_max]), apply_super(M_RR, G[n - 1][K_max])),
        )
        rhs = mat_sub(mat_add(rhs, bdy_lo), bdy_hi)
        assert mat_eq(lhs, rhs), f"Exact Fourier recurrence failed at n={n}"

    # 2c. Exact rational 2D causal grid verification of source-cell decomposition
    #     f_M(a^m b^n) = p_{acc, <= m}(m) + p_{acc, b}(m, n) + p_{acc, $}(m, n)
    #     and exact monotonicity p_{acc, b}(m, n1) <= p_{acc, b}(m, n2) for n1 < n2!
    # Use a 2-state kn=2 machine with nonzero acceptance on a, b, AND $!
    f35, f45 = QC(F(3, 5)), QC(F(4, 5))
    # dS=1, dR=1, d=2, kn=2 on c, a, b, $
    E_ab0 = [[QC(F(9, 25)), ZERO], [ZERO, QC(F(9, 25))]]
    E_ab1 = [[ZERO, QC(F(12, 25))], [QC(F(12, 25)), ZERO]]
    Ea_ab = [[QC(F(12, 25)), ZERO], [ZERO, QC(F(12, 25))]]
    Er_ab = [[QC(F(16, 25)), ZERO], [ZERO, QC(F(16, 25))]]
    # Verify exact well-formedness: 81/625 + 144/625 + 144/625 + 256/625 = 625/625 = 1!
    tot_ab = mat_zero(2, 2)
    for M in (E_ab0, E_ab1, Ea_ab, Er_ab):
        tot_ab = mat_add(tot_ab, mat_mul(mat_dag(M), M))
    assert mat_eq(tot_ab, mat_eye(2))

    # On $: stay in state 0 with 3/5 (split 9/25, 12/25), accept 12/25, reject 16/25
    Sd_0 = [[QC(F(9, 25)), QC(F(-12, 25))], [ZERO, ZERO]]
    Sd_1 = [[QC(F(12, 25)), QC(F(9, 25))], [ZERO, ZERO]]
    Ea_s = [[QC(F(12, 25)), QC(F(16, 25))], [ZERO, ZERO]]
    Er_s = [[QC(F(16, 25)), QC(F(-12, 25))], [ZERO, ZERO]]

    ops2 = {
        "c": ([E_ab0, E_ab1], [Ea_ab], [Er_ab]),
        "a": ([E_ab0, E_ab1], [Ea_ab], [Er_ab]),
        "b": ([E_ab0, E_ab1], [Ea_ab], [Er_ab]),
        "$": ([Sd_0, Sd_1], [Ea_s], [Er_s]),
    }

    def solve_exact_2d(m_val, n_val):
        tape = ["c"] + ["a"] * m_val + ["b"] * n_val + ["$"]
        L = len(tape)
        Sw, Rw, Ma_map = {}, {}, {}
        for sig, (En, Ea_l, Er_l) in ops2.items():
            Sw[sig], Rw[sig] = split_SR(En, 1)
            Ma_map[sig] = mat_mul(mat_dag(Ea_l[0]), Ea_l[0])
        I4 = mat_eye(4)
        inv_SS = {}
        for s1 in ("c", "a", "b", "$"):
            for s2 in ("c", "a", "b", "$"):
                Phi = mat_zero(4, 4)
                for w in range(2):
                    S1 = Sw[s1][w]
                    S2c = [[x.conj() for x in row] for row in Sw[s2][w]]
                    Phi = mat_add(Phi, mat_kron(S1, S2c))
                inv_SS[(s1, s2)] = mat_inv(mat_sub(I4, Phi))
        grid = [[None] * L for _ in range(L)]
        q0 = [[ONE, ZERO], [ZERO, ZERO]]
        for x1 in range(L):
            s1 = tape[x1]
            for x2 in range(L):
                s2 = tape[x2]
                src = q0 if (x1 == 0 and x2 == 0) else mat_zero(2, 2)
                if x1 > 0:
                    sp1 = tape[x1 - 1]
                    Rp = grid[x1 - 1][x2]
                    for w in range(2):
                        src = mat_add(src, mat_mul(Rw[sp1][w], mat_mul(Rp, mat_dag(Sw[s2][w]))))
                if x2 > 0:
                    sp2 = tape[x2 - 1]
                    Rp = grid[x1][x2 - 1]
                    for w in range(2):
                        src = mat_add(src, mat_mul(Sw[s1][w], mat_mul(Rp, mat_dag(Rw[sp2][w]))))
                if x1 > 0 and x2 > 0:
                    sp1 = tape[x1 - 1]
                    sp2 = tape[x2 - 1]
                    Rp = grid[x1 - 1][x2 - 1]
                    for w in range(2):
                        src = mat_add(src, mat_mul(Rw[sp1][w], mat_mul(Rp, mat_dag(Rw[sp2][w]))))
                grid[x1][x2] = apply_super(inv_SS[(s1, s2)], src)
        p_le_m = F(0)
        for x in range(0, m_val + 1):
            tr = mat_trace(mat_mul(Ma_map[tape[x]], grid[x][x]))
            assert tr.im == 0
            p_le_m += tr.re
        p_b = F(0)
        for x in range(m_val + 1, m_val + n_val + 1):
            tr = mat_trace(mat_mul(Ma_map[tape[x]], grid[x][x]))
            assert tr.im == 0
            p_b += tr.re
        tr_d = mat_trace(mat_mul(Ma_map["$"], grid[L - 1][L - 1]))
        assert tr_d.im == 0
        p_d = tr_d.re
        return p_le_m, p_b, p_d

    r1 = solve_exact_2d(2, 1)
    r2 = solve_exact_2d(2, 2)
    r3 = solve_exact_2d(2, 3)
    assert r1[0] == r2[0] == r3[0]  # p_{acc, <= m}(m) strictly independent of n!
    assert F(0) < r1[1] < r2[1] < r3[1]  # p_{acc, b}(m, n) strictly increasing in n!
    assert F(0) < r1[0] + r1[1] + r1[2] <= F(1)

    print("[PASS] Suite 2: Exact Redheffer identity (4 unit pts), exact Fourier recurrence "
          "(n=2..5), and exact 2D monotonicity/source-cell decomposition verified in Q(i).")


# ==============================================================================
# Suite 3: Exact algebraic verification of Poisson/von Neumann, Spijker, Lyapunov,
#          Van der Corput, and Hilbert polynomial bounds
# ==============================================================================

def suite_3_analytic_lemmas():
    # 3a. Exact matrix-valued Poisson kernel identity for non-normal contraction T over Q(i):
    #     P_T(z) = (I - z^{-1} T)^{-1} + (I - z T^dag)^{-1} - I
    #            == (I - z T^dag)^{-1} (I - T^dag T) (I - z^{-1} T)^{-1}
    T = [[QC(F(1, 3), F(1, 5)), QC(F(1, 4), F(-1, 6))], [ZERO, QC(F(-1, 2), F(1, 4))]]
    I2 = mat_eye(2)
    # Verify I - T^dag T is strictly positive definite (Sylvester criterion in exact Fraction!)
    D_mat = mat_sub(I2, mat_mul(mat_dag(T), T))
    assert D_mat[0][0].im == 0 and D_mat[0][0].re > 0
    det_D = D_mat[0][0] * D_mat[1][1] - D_mat[0][1] * D_mat[1][0]
    assert det_D.im == 0 and det_D.re > 0

    for z in (QC(F(3, 5), F(4, 5)), QC(F(5, 13), F(12, 13)), QC(F(-8, 17), F(15, 17))):
        assert z.norm2() == 1
        inv_L = mat_inv(mat_sub(I2, mat_scale(z.conj(), T)))
        inv_R = mat_inv(mat_sub(I2, mat_scale(z, mat_dag(T))))
        P_sum = mat_sub(mat_add(inv_L, inv_R), I2)
        P_fac = mat_mul(inv_R, mat_mul(D_mat, inv_L))
        assert mat_eq(P_sum, P_fac)

    # 3b. Exact Spijker bound (1 + 1/n)^n <= 3 (n=1..50) and exact Van der Corput constants
    for n in range(1, 51):
        val = F(n + 1, n) ** n
        assert val < F(3, 1)
    c_prev = 3
    for k in range(2, 16):
        c_cur = 2 + 2 * c_prev
        assert c_cur == 5 * (1 << (k - 1)) - 2
        c_prev = c_cur

    # 3c. Exact Lyapunov matrix P for non-normal Hurwitz block B0 = [[-1, 2], [0, -1]]:
    #     Solve B0^dag P + P B0 = -I_2 -> P = [[1/2, 1/2], [1/2, 3/2]] (strictly PD!)
    B0 = [[QC(-1), QC(2)], [ZERO, QC(-1)]]
    P_lyap = [[QC(F(1, 2)), QC(F(1, 2))], [QC(F(1, 2)), QC(F(3, 2))]]
    lyap_res = mat_add(mat_mul(mat_dag(B0), P_lyap), mat_mul(P_lyap, B0))
    assert mat_eq(lyap_res, mat_scale(-ONE, I2))
    # Verify P_lyap > 0 (Sylvester): P[0][0] = 1/2 > 0, det = 3/4 - 1/4 = 1/2 > 0
    assert P_lyap[0][0].re > 0
    assert (P_lyap[0][0] * P_lyap[1][1] - P_lyap[0][1] * P_lyap[1][0]).re > 0
    # Verify exact contraction in P-norm for M(h) = I + h * B0 at h = 1/10:
    #   P - M^dag P M = h * I_2 - h^2 * B0^dag P B0 > 0!
    h = F(1, 10)
    M_h = mat_add(I2, mat_scale(h, B0))
    diff_P = mat_sub(P_lyap, mat_mul(mat_dag(M_h), mat_mul(P_lyap, M_h)))
    assert diff_P[0][0].re > 0
    assert (diff_P[0][0] * diff_P[1][1] - diff_P[0][1] * diff_P[1][0]).re > 0

    # 3d. Exact discrete Hilbert polynomial |f_{m, C}(z)|^2 < 16 on rational unit-circle points
    test_z = [
        QC(F(3, 5), F(4, 5)),
        QC(F(5, 13), F(12, 13)),
        QC(F(8, 17), F(15, 17)),
        QC(F(20, 29), F(21, 29)),
        QC(F(99, 101), F(20, 101)),  # small angle near z=1!
    ]
    for z in test_z:
        assert z.norm2() == 1
        # Evaluate f_{C, C}(z) = sum_{k=1}^C (z^{C-k} - z^{C+k}) / k for C = 1..40!
        # Equivalently |f_{C,C}(z)|^2 = |sum_{k=1}^C (z^{-k} - z^k) / k|^2!
        s = ZERO
        zk = ONE
        zkinv = ONE
        zc = z.conj()
        for k in range(1, 41):
            zk = zk * z
            zkinv = zkinv * zc
            s = s + mat_scale(F(1, k), [[zkinv - zk]])[0][0]
            assert s.norm2() < F(16, 1), f"Hilbert bound failed at z={z}, k={k}: {s.norm2()}"

    print("[PASS] Suite 3: Exact Poisson/von Neumann, Spijker, Van der Corput, Lyapunov, "
          "and discrete Hilbert polynomial bounds verified in Q(i).")


# ==============================================================================
# Suite 4: Exact model fidelity check — Yakaryilmaz's 1QFA for {a^m b^m} (N=2)
# ==============================================================================

def suite_4_eq_model_fidelity():
    """Verify Yakaryilmaz (1102.3093 §3.3) 1QFA recognizing {a^m b^m} with N=2:
      - Path 1: speed 1 on a (0 stays), speed 1/2 on b (1 stay) -> arrives at $ at t = m + 2n
      - Path 2: speed 1/2 on a (1 stay), speed 1 on b (0 stays) -> arrives at $ at t = 2m + n
      - On $, QFT_2 (Hadamard) accepts iff both paths arrive simultaneously (m == n):
        f(a^m b^m) = 1, while f(a^m b^n) = 1/2 for ALL m != n!
      - Notice f(a^m b^{m-k}) - f(a^m b^{m+k}) == 1/2 - 1/2 == 0 identically (explaining why
        {a^m b^m} escapes the discrete Hilbert lower bound while L_gt cannot!).
    """
    # Simulate exact amplitude vectors on cent a^m b^n $ (exact integer arithmetic scaled by 2!)
    # States: 0=(p1,S), 1=(p2,S), 2=(p1,R), 3=(p2,R). On cent: split to (|2> + |3>) / sqrt(2).
    # Track 2 * amplitude^2 (so 1/sqrt(2) * 1/sqrt(2) = 1/2 is exact Fraction!).
    def exact_accept_eq(m, n):
        # Path 1 arrives at $ at time t1 = 1 + m + 2*n; Path 2 arrives at time t2 = 1 + 2*m + n.
        # At each time t on $, Hadamard accepts with amplitude (amp1(t) + amp2(t)) / sqrt(2):
        #   if t1 == t2: single arrival with amp (1/sqrt(2) + 1/sqrt(2)) / sqrt(2) = 1 -> prob = 1
        #   if t1 != t2: two disjoint times, each with prob (1/2)*(1/2) = 1/4 -> total prob = 1/2
        # Verify by step-by-step transition matrices on config space Q x {0..L-1} with exact Fraction!
        tape = ["c"] + ["a"] * m + ["b"] * n + ["$"]
        L = len(tape)
        # Keep exact 2x-scaled probabilities via density matrix rho_t (entries in Fraction, since 1/sqrt(2)*1/sqrt(2) = 1/2!)
        # States: 0=s1, 1=s2, 2=r1, 3=r2; initial pure state at x=0 is (|2> + |3>)/sqrt(2) -> rho_1 at x=1!
        # Let us track exact pure vector v(t, x, q) in Q(sqrt(2)) = (a, b) representing a + b*sqrt(2)!
        # Actually, since initial state is |0> at x=0, step 0->1 multiplies by 1/sqrt(2), and halting at $ multiplies by 1/sqrt(2),
        # EVERY accepting amplitude is purely rational (multiple of 1/2)!
        # Track pure vector scaled by sqrt(2) after step 1 (so ALL entries are exact integers!!):
        vec = {(1, 2): 1, (1, 3): 1}  # represents (|1, r1> + |1, r2>) / sqrt(2)
        p_acc_4 = 0  # 4 * total acceptance probability (exact integer!)
        for _ in range(3 * (m + n + 2)):
            if not vec:
                break
            nxt = {}
            for (x, q), amp in vec.items():
                sig = tape[x]
                if sig == "a":
                    if q == 2:
                        nxt[(x + 1, 2)] = nxt.get((x + 1, 2), 0) + amp  # p1 speed 1
                    elif q == 3:
                        nxt[(x, 1)] = nxt.get((x, 1), 0) + amp  # p2 stay
                    elif q == 1:
                        nxt[(x + 1, 3)] = nxt.get((x + 1, 3), 0) + amp  # p2 right
                elif sig == "b":
                    if q == 2:
                        nxt[(x, 0)] = nxt.get((x, 0), 0) + amp  # p1 stay
                    elif q == 0:
                        nxt[(x + 1, 2)] = nxt.get((x + 1, 2), 0) + amp  # p1 right
                    elif q == 3:
                        nxt[(x + 1, 3)] = nxt.get((x + 1, 3), 0) + amp  # p2 speed 1
                elif sig == "$":
                    pass
            # Measure on $ at current step before moving (sum of amplitudes of (L-1, 2) and (L-1, 3)):
            a1 = vec.get((L - 1, 2), 0)
            a2 = vec.get((L - 1, 3), 0)
            # Scaled by sqrt(2) already, Hadamard divides by sqrt(2) again -> divide by 2 -> square divides by 4!
            p_acc_4 += (a1 + a2) * (a1 + a2)
            vec = {k_v: v_v for k_v, v_v in nxt.items() if v_v != 0}
        return F(p_acc_4, 4)

    for m in range(1, 7):
        for n in range(1, 7):
            p = exact_accept_eq(m, n)
            assert p == (F(1, 1) if m == n else F(1, 2)), f"EQ mismatch at ({m},{n}): {p}"
        # Hilbert difference vanishes identically for EQ!
        for k in range(1, m):
            assert exact_accept_eq(m, m - k) - exact_accept_eq(m, m + k) == 0

    print("[PASS] Suite 4: Exact model fidelity verified on Yakaryilmaz's 1QFA for {a^m b^m} (1<=m,n<=6).")


# ==============================================================================
# Suite 5: Self-AST exactness audit (zero float, zero ast.Div, stdlib-only)
# ==============================================================================

def suite_5_ast_audit():
    src_path = pathlib.Path(__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))
    allowed_imports = {"ast", "fractions", "math", "pathlib", "sys"}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden ast.Div at line {getattr(node, 'lineno', '?')}"
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, float), f"Forbidden float literal at line {node.lineno}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", f"Forbidden float() call at line {node.lineno}"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Negative exponent at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import from {node.module}"
    print("[PASS] Suite 5: Self-AST audit clean (0 floats, 0 ast.Div, 0 negative Pow, stdlib-only).")


def main():
    suite_1_fock_and_trapped_states()
    suite_2_redheffer_fourier_and_monotonicity()
    suite_3_analytic_lemmas()
    suite_4_eq_model_fidelity()
    suite_5_ast_audit()
    print("\nALL 5 EXACT RATIONAL VERIFICATION SUITES PASSED WITH ZERO WARNINGS AND ZERO FLOATS.")


if __name__ == "__main__":
    main()
