#!/usr/bin/env python3
"""
Exact-arithmetic verification of the core algebraic, operator-theoretic,
and reduction lemmas in PROOF.md for targets/ambainis-watrous-9911009-2qcfa-langs.

Strict purity: uses only Python stdlib int, fractions.Fraction, and math.isqrt.
Zero floating-point, complex literals, division operator '/', negative powers,
or randomness. Every matrix identity is verified with exact equality over Q(i).
"""
from fractions import Fraction
from math import isqrt

F0 = Fraction(0, 1)
F1 = Fraction(1, 1)
F2 = Fraction(2, 1)


# ----------------------------------------------------------------------
# Exact Fraction and Gaussian-rational Q(i) arithmetic (no '/' operator)
# ----------------------------------------------------------------------
def fdiv(a, b):
    assert b != F0, "Division by zero in Fraction"
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def q(re, im=F0):
    return (re if isinstance(re, Fraction) else Fraction(re, 1),
            im if isinstance(im, Fraction) else Fraction(im, 1))


Q0 = q(0, 0)
Q1 = q(1, 0)
QI = q(0, 1)


def qadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def qsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def qneg(a):
    return (-a[0], -a[1])


def qmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qconj(a):
    return (a[0], -a[1])


def qnorm2(a):
    return a[0] * a[0] + a[1] * a[1]


def qinv(a):
    n2 = qnorm2(a)
    assert n2 != F0, "Division by zero in Q(i)"
    return (fdiv(a[0], n2), fdiv(-a[1], n2))


def qdiv(a, b):
    return qmul(a, qinv(b))


def qscale(c, a):
    return (c * a[0], c * a[1])


def qpow(a, k):
    assert k >= 0
    res = Q1
    base = a
    exp = k
    while exp > 0:
        if exp & 1:
            res = qmul(res, base)
        base = qmul(base, base)
        exp >>= 1
    return res


# Exact matrix helpers over Q(i)
def qzeros(m, n):
    return [[Q0 for _ in range(n)] for _ in range(m)]


def qeye(n):
    return [[Q1 if i == j else Q0 for j in range(n)] for i in range(n)]


def qmatmul(A, B):
    m, k, n = len(A), len(B), len(B[0])
    out = qzeros(m, n)
    for i in range(m):
        for t in range(k):
            ait = A[i][t]
            if ait == Q0:
                continue
            for j in range(n):
                btj = B[t][j]
                if btj != Q0:
                    out[i][j] = qadd(out[i][j], qmul(ait, btj))
    return out


def qmatvec(A, v):
    m, n = len(A), len(v)
    out = [Q0 for _ in range(m)]
    for i in range(m):
        acc = Q0
        for j in range(n):
            if A[i][j] != Q0 and v[j] != Q0:
                acc = qadd(acc, qmul(A[i][j], v[j]))
        out[i] = acc
    return out


def qdot(u, v):
    acc = Q0
    for a, b in zip(u, v):
        if a != Q0 and b != Q0:
            acc = qadd(acc, qmul(a, b))
    return acc


def qsolve_multi(A, rhs_cols):
    """Solve A x_k = rhs_cols[k] for all k simultaneously with exact Q(i) elimination."""
    n = len(A)
    k = len(rhs_cols)
    M = [list(A[i]) + [rhs_cols[c][i] for c in range(k)] for i in range(n)]
    width = n + k
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if M[r][col] != Q0:
                piv = r
                break
        assert piv != -1, f"Singular matrix at column {col}"
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        inv_p = qinv(M[col][col])
        row_c = M[col]
        for j in range(col, width):
            if row_c[j] != Q0:
                row_c[j] = qmul(row_c[j], inv_p)
        nz_cols = [j for j in range(col + 1, width) if row_c[j] != Q0]
        for r in range(n):
            if r != col and M[r][col] != Q0:
                f = M[r][col]
                row_r = M[r]
                row_r[col] = Q0
                for j in nz_cols:
                    row_r[j] = qsub(row_r[j], qmul(f, row_c[j]))
    return [[M[i][n + c] for i in range(n)] for c in range(k)]


def qsolve(A, b):
    return qsolve_multi(A, [b])[0]


def qdet(A):
    n = len(A)
    M = [list(A[i]) for i in range(n)]
    det = Q1
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if M[r][col] != Q0:
                piv = r
                break
        if piv == -1:
            return Q0
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            det = qneg(det)
        p = M[col][col]
        det = qmul(det, p)
        inv_p = qinv(p)
        for r in range(col + 1, n):
            if M[r][col] != Q0:
                f = qmul(M[r][col], inv_p)
                for j in range(col + 1, n):
                    if M[col][j] != Q0:
                        M[r][j] = qsub(M[r][j], qmul(f, M[col][j]))
    return det


def qkron(A, B):
    ra, ca, rb, cb = len(A), len(A[0]), len(B), len(B[0])
    out = qzeros(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            for k in range(rb):
                for l in range(cb):
                    out[i * rb + k][j * cb + l] = qmul(A[i][j], B[k][l])
    return out


def pyth_rot(a, b, c):
    """Exact 2x2 real orthogonal matrix [[a/c, -b/c], [b/c, a/c]] with a^2+b^2=c^2."""
    assert a * a + b * b == c * c
    ca, cb = Fraction(a, c), Fraction(b, c)
    return [[q(ca), q(-cb)], [q(cb), q(ca)]]


def pyth_projectors(a, b, c):
    """Exact orthogonal rank-1 projectors P0, P1 in the basis of pyth_rot(a, b, c)."""
    U = pyth_rot(a, b, c)
    P0 = [[qmul(U[i][0], qconj(U[j][0])) for j in range(2)] for i in range(2)]
    P1 = [[qmul(U[i][1], qconj(U[j][1])) for j in range(2)] for i in range(2)]
    return P0, P1


def add_kraus_block(M, s_to, s_from, K, prob_weight=F1):
    """Add prob_weight * (K kron K^*) into the (s_to, s_from) 4x4 superoperator block."""
    Kc = [[qconj(x) for x in row] for row in K]
    KK = qkron(K, Kc)
    for i in range(4):
        for j in range(4):
            M[s_to * 4 + i][s_from * 4 + j] = qadd(
                M[s_to * 4 + i][s_from * 4 + j],
                qscale(prob_weight, KK[i][j]),
            )


def add_halt_effect(vec, s_from, P, prob_weight=F1):
    """Add prob_weight * Tr(P rho) into functional vec: Tr(P rho) = sum_{a,b} P_{ab} rho_{ba}."""
    for a in range(2):
        for b in range(2):
            idx = s_from * 4 + b * 2 + a
            vec[idx] = qadd(vec[idx], qscale(prob_weight, P[a][b]))


def rational_sqrt_ceil(x, scale=10 ** 12):
    """Exact rational upper bound B >= sqrt(x) for x >= 0 (using integer isqrt)."""
    assert x >= F0
    if x == F0:
        return F0
    # Compute ceiling of sqrt(x) * scale via integer isqrt:
    # We want integer k such that (k / scale)^2 >= x = p / q  <=>  k^2 * q >= p * scale^2
    p = x.numerator * (scale * scale)
    den = x.denominator
    # ceil(p / den)
    t = (p + den - 1) // den
    k = isqrt(t)
    while k * k * den < p:
        k += 1
    B = Fraction(k, scale)
    assert B * B >= x
    return B


def exact_2x2_trace_norm_upper(M):
    """
    Exact rational upper bound B >= ||M||_1 for 2x2 matrix M over Q(i), certified by
    ||M||_1^2 = Tr(M^dag M) + 2 |det(M)| <= T + 2 * sqrt_ceil(|det(M)|^2) <= B^2.
    """
    T = qnorm2(M[0][0]) + qnorm2(M[0][1]) + qnorm2(M[1][0]) + qnorm2(M[1][1])
    detM = qsub(qmul(M[0][0], M[1][1]), qmul(M[0][1], M[1][0]))
    D2 = qnorm2(detM)
    det_hi = rational_sqrt_ceil(D2)
    sq_hi = T + F2 * det_hi
    B = rational_sqrt_ceil(sq_hi)
    # Double-certify algebraically: T <= B^2 and 4 * D2 <= (B^2 - T)^2
    assert T <= B * B
    diff = B * B - T
    assert Fraction(4, 1) * D2 <= diff * diff
    return B


def verify_exact_2x2_unitary_svd_norm(U, s1, s2, V):
    """Construct X = U diag(s1, s2) V^dag (s1, s2 >= 0); its EXACT trace norm is s1 + s2."""
    assert s1 >= F0 and s2 >= F0
    S = [[q(s1), Q0], [Q0, q(s2)]]
    Vh = [[qconj(V[j][i]) for j in range(2)] for i in range(2)]
    X = qmatmul(qmatmul(U, S), Vh)
    return X, s1 + s2


# ----------------------------------------------------------------------
# CHECK 1: Lemma 1 (Exact virtual-tape reduction L_ge -> L_balanced)
# ----------------------------------------------------------------------
def check_lemma1():
    def is_balanced(w):
        h = 0
        for ch in w:
            h += 1 if ch == "(" else -1
            if h < 0:
                return False
        return h == 0

    for n in range(1, 21):
        for m in range(1, 21):
            v = "(" * n + ")" * m + "(" * m + ")" * n
            assert is_balanced(v) == (n >= m), f"v(a^{n}b^{m}) membership mismatch"

    # Build a concrete 2-classical-state, 1-qubit 2QCFA M_bal with unitaries,
    # projective measurements, AND stationary moves (d = 0) over Q(i).
    c_bal = 2
    D_bal = c_bal * 4
    bal_ops = {}

    for sym in ["^", "(", ")", "$"]:
        Em, E0, Ep = qzeros(D_bal, D_bal), qzeros(D_bal, D_bal), qzeros(D_bal, D_bal)
        Eacc, Erej = [Q0] * D_bal, [Q0] * D_bal
        if sym == "^":
            # s=0: unitary U(3,4,5), move right to s=0
            add_kraus_block(Ep, 0, 0, pyth_rot(3, 4, 5))
            # s=1: measure in (5,12,13) basis -> outcome 0 moves right to s=0, outcome 1 accepts
            P0, P1 = pyth_projectors(5, 12, 13)
            add_kraus_block(Ep, 0, 1, P0)
            add_halt_effect(Eacc, 1, P1)
        elif sym == "$":
            # s=0: measure in (3,4,5) basis -> outcome 0 moves left to s=1, outcome 1 rejects
            P0, P1 = pyth_projectors(3, 4, 5)
            add_kraus_block(Em, 1, 0, P0)
            add_halt_effect(Erej, 0, P1)
            # s=1: unitary U(8,15,17), move left to s=1
            add_kraus_block(Em, 1, 1, pyth_rot(8, 15, 17))
        elif sym == "(":
            # s=0: unitary U(5,12,13), move right to s=0
            add_kraus_block(Ep, 0, 0, pyth_rot(5, 12, 13))
            # s=1: measure in (3,4,5) basis -> outcome 0 stationary (d=0!) to s=0, outcome 1 left to s=1
            P0, P1 = pyth_projectors(3, 4, 5)
            add_kraus_block(E0, 0, 1, P0)
            add_kraus_block(Em, 1, 1, P1)
        elif sym == ")":
            # s=0: measure in (8,15,17) basis -> outcome 0 right to s=0, outcome 1 left to s=1
            P0, P1 = pyth_projectors(8, 15, 17)
            add_kraus_block(Ep, 0, 0, P0)
            add_kraus_block(Em, 1, 0, P1)
            # s=1: unitary U(7,24,25), move left to s=1
            add_kraus_block(Em, 1, 1, pyth_rot(7, 24, 25))
        bal_ops[sym] = (Em, E0, Ep, Eacc, Erej)

    # Construct M_ge with classical states S x {FWD, REV} (4 states, D_ge = 16)
    c_ge = 2 * c_bal
    D_ge = c_ge * 4
    ge_ops = {}
    for sym in ["^", "a", "b", "$"]:
        Em, E0, Ep = qzeros(D_ge, D_ge), qzeros(D_ge, D_ge), qzeros(D_ge, D_ge)
        Eacc, Erej = [Q0] * D_ge, [Q0] * D_ge
        if sym == "$":
            # Midpoint bounce: apply I, flip FWD <-> REV, move left (d_r = -1)
            I2 = qeye(2)
            for s in range(c_bal):
                add_kraus_block(Em, c_bal + s, s, I2)
                add_kraus_block(Em, s, c_bal + s, I2)
        else:
            v_fwd = {"^": "^", "a": "(", "b": ")"}[sym]
            bm, b0, bp, bacc, brej = bal_ops[v_fwd]
            for i in range(D_bal):
                Eacc[i] = qadd(Eacc[i], bacc[i])
                Erej[i] = qadd(Erej[i], brej[i])
                for j in range(D_bal):
                    Em[i][j] = qadd(Em[i][j], bm[i][j])
                    E0[i][j] = qadd(E0[i][j], b0[i][j])
                    Ep[i][j] = qadd(Ep[i][j], bp[i][j])
            v_rev = {"^": "$", "b": "(", "a": ")"}[sym]
            bm, b0, bp, bacc, brej = bal_ops[v_rev]
            for i in range(D_bal):
                Eacc[D_bal + i] = qadd(Eacc[D_bal + i], bacc[i])
                Erej[D_bal + i] = qadd(Erej[D_bal + i], brej[i])
                for j in range(D_bal):
                    # Reverse head direction in REV mode: d_r = -d_v
                    Ep[D_bal + i][D_bal + j] = qadd(Ep[D_bal + i][D_bal + j], bm[i][j])
                    E0[D_bal + i][D_bal + j] = qadd(E0[D_bal + i][D_bal + j], b0[i][j])
                    Em[D_bal + i][D_bal + j] = qadd(Em[D_bal + i][D_bal + j], bp[i][j])
        ge_ops[sym] = (Em, E0, Ep, Eacc, Erej)

    def exact_run(tape, ops_map, D):
        N = len(tape)
        M = qeye(N * D)
        acc = [Q0] * (N * D)
        rej = [Q0] * (N * D)
        for j, ch in enumerate(tape):
            em, e0, ep, eacc, erej = ops_map[ch]
            for r in range(D):
                acc[j * D + r] = eacc[r]
                rej[j * D + r] = erej[r]
                for col in range(D):
                    M[j * D + r][j * D + col] = qsub(M[j * D + r][j * D + col], e0[r][col])
                    if j > 0:
                        M[(j - 1) * D + r][j * D + col] = qsub(M[(j - 1) * D + r][j * D + col], em[r][col])
                    if j < N - 1:
                        M[(j + 1) * D + r][j * D + col] = qsub(M[(j + 1) * D + r][j * D + col], ep[r][col])
        u0 = [Q0] * (N * D)
        u0[0] = Q1  # start at cell 0, state 0, |0><0|
        u = qsolve(M, u0)
        pacc = qdot(acc, u)
        prej = qdot(rej, u)
        assert pacc[1] == F0 and prej[1] == F0
        assert pacc[0] + prej[0] == F1  # exact halting probability 1
        exp_steps = F0
        c_states = D // 4
        for j in range(N):
            for s in range(c_states):
                tr_js = qadd(u[j * D + s * 4 + 0], u[j * D + s * 4 + 3])
                assert tr_js[1] == F0
                exp_steps += tr_js[0]
        return pacc[0], exp_steps

    for n, m in [(1, 2), (2, 1), (2, 2), (3, 2)]:
        vtape = ["^"] + ["("] * n + [")"] * m + ["("] * m + [")"] * n + ["$"]
        rtape = ["^"] + ["a"] * n + ["b"] * m + ["$"]
        p_bal, t_bal = exact_run(vtape, bal_ops, D_bal)
        p_ge, t_ge = exact_run(rtape, ge_ops, D_ge)
        assert p_bal == p_ge, f"Exact p_acc mismatch at ({n},{m}): {p_bal} != {p_ge}"
        assert t_bal <= t_ge <= F2 * t_bal, f"Step bound failed at ({n},{m}): {t_ge} vs {t_bal}"

    print("[PASS] Lemma 1: Exact virtual-tape reduction over Q(i) (p_bal == p_ge exact, t_ge <= 2*t_bal)")


# ----------------------------------------------------------------------
# CHECK 2 & 3: Lemma 2 (Trace-norm contractivity, damping, singular pencil)
#              and Lemma 3 (Exact boundary-flux decoupling & contraction)
# ----------------------------------------------------------------------
def check_lemmas2_and_3():
    c = 3
    D = c * 4

    def make_ops(sym):
        Em, E0, Ep = qzeros(D, D), qzeros(D, D), qzeros(D, D)
        Eacc, Erej = [Q0] * D, [Q0] * D
        if sym == "a":
            # States 0 <-> 1 form a 2-cell periodic oscillator (pencil IDENTICALLY singular at eta=0!)
            add_kraus_block(Ep, 1, 0, pyth_rot(3, 4, 5))
            add_kraus_block(Em, 0, 1, pyth_rot(3, -4, 5))
            # State 2: projective measurement + stay/move/accept/reject
            P0, P1 = pyth_projectors(5, 12, 13)
            add_kraus_block(Ep, 2, 2, P0, Fraction(1, 2))
            add_kraus_block(Em, 2, 2, P0, Fraction(1, 2))
            add_kraus_block(E0, 2, 2, P1, Fraction(2, 5))
            add_kraus_block(Em, 2, 2, P1, Fraction(3, 10))
            add_halt_effect(Eacc, 2, P1, Fraction(1, 5))
            add_halt_effect(Erej, 2, P1, Fraction(1, 10))
        elif sym == "b":
            P0, P1 = pyth_projectors(3, 4, 5)
            for s in range(3):
                add_kraus_block(Ep, (s + 1) % 3, s, P0, Fraction(1, 2))
                add_kraus_block(Em, s, s, P0, Fraction(1, 2))
                add_kraus_block(E0, s, s, P1, Fraction(2, 5))
                add_kraus_block(Em, (s + 2) % 3, s, P1, Fraction(3, 10))
                add_halt_effect(Eacc, s, P1, Fraction(1, 5))
                add_halt_effect(Erej, s, P1, Fraction(1, 10))
        elif sym == "^":
            I2 = qeye(2)
            U = pyth_rot(3, 4, 5)
            for s in range(3):
                add_kraus_block(Ep, 2, s, U, Fraction(7, 10))
                add_kraus_block(E0, s, s, I2, Fraction(1, 5))
                add_halt_effect(Eacc, s, I2, Fraction(1, 10))
        elif sym == "$":
            I2 = qeye(2)
            U = pyth_rot(5, 12, 13)
            for s in range(3):
                add_kraus_block(Em, 2, s, U, Fraction(4, 5))
                add_halt_effect(Eacc, s, I2, Fraction(1, 10))
                add_halt_effect(Erej, s, I2, Fraction(1, 10))
        return Em, E0, Ep, Eacc, Erej

    El, Ea, Eb, Er = make_ops("^"), make_ops("a"), make_ops("b"), make_ops("$")

    # 2a. Exact verification of Lemma 2(1) on non-Hermitian X with exact rational trace norms
    unit_phases = [
        q(Fraction(3, 5), Fraction(4, 5)),
        q(Fraction(-5, 13), Fraction(12, 13)),
        q(Fraction(8, 17), Fraction(-15, 17)),
        q(Fraction(0, 1), Fraction(1, 1)),
    ]
    # Build non-Hermitian block-diagonal test operator X = X_0 (+) X_1 (+) X_2 with exact trace norm
    U1, V1 = pyth_rot(3, 4, 5), pyth_rot(5, 12, 13)
    U2, V2 = pyth_rot(8, 15, 17), pyth_rot(7, 24, 25)
    # Include complex phase factor i on V2 to make X genuinely non-Hermitian and complex!
    V2c = [[qmul(QI, x) for x in row] for row in V2]
    X0, n0 = verify_exact_2x2_unitary_svd_norm(U1, Fraction(3, 1), Fraction(1, 2), V1)
    X1, n1 = verify_exact_2x2_unitary_svd_norm(U2, Fraction(2, 1), Fraction(1, 3), V2c)
    X2, n2 = verify_exact_2x2_unitary_svd_norm(V1, Fraction(5, 2), Fraction(1, 4), U1)
    norm_X = n0 + n1 + n2
    X_vec = [X0[0][0], X0[0][1], X0[1][0], X0[1][1],
             X1[0][0], X1[0][1], X1[1][0], X1[1][1],
             X2[0][0], X2[0][1], X2[1][0], X2[1][1]]

    for Em, E0, Ep, _, _ in [Ea, Eb]:
        for z in unit_phases:
            zconj = qconj(z)
            # Phi(X) = E0(X) + z^* Ep(X) + z Em(X)
            Y0 = qmatvec(E0, X_vec)
            Yp = qmatvec(Ep, X_vec)
            Ym = qmatvec(Em, X_vec)
            Y = [qadd(Y0[i], qadd(qmul(zconj, Yp[i]), qmul(z, Ym[i]))) for i in range(D)]
            upper_Y = F0
            for s in range(c):
                Ms = [[Y[s * 4 + 0], Y[s * 4 + 1]], [Y[s * 4 + 2], Y[s * 4 + 3]]]
                upper_Y += exact_2x2_trace_norm_upper(Ms)
            assert upper_Y <= norm_X, f"Trace-norm contractivity bound failed: {upper_Y} > {norm_X}"

    # 2b. Verify pencil singularity at eta=0 vs exact non-singularity on |z|=1 at eta=1/5
    Em_a, E0_a, Ep_a, _, _ = Ea
    for eta_test, expect_zero in [(F0, True), (Fraction(1, 5), False)]:
        one_m = F1 - eta_test
        ImE0 = [[qsub(Q1 if i == j else Q0, qscale(one_m, E0_a[i][j])) for j in range(D)] for i in range(D)]
        eye_cols = [[Q1 if i == j else Q0 for i in range(D)] for j in range(D)]
        cols = qsolve_multi(ImE0, eye_cols)
        Fa = [[cols[j][i] for j in range(D)] for i in range(D)]
        A_a = [[qscale(one_m, x) for x in row] for row in qmatmul(Fa, Ep_a)]
        B_a = [[qscale(one_m, x) for x in row] for row in qmatmul(Fa, Em_a)]
        for z in unit_phases:
            z2 = qmul(z, z)
            P_z = [[qadd(qsub(qmul(z2, B_a[i][j]), z if i == j else Q0), A_a[i][j])
                    for j in range(D)] for i in range(D)]
            dval = qdet(P_z)
            if expect_zero:
                assert dval == Q0, f"Expected singular eta=0 pencil, got det={dval}"
            else:
                assert dval != Q0, f"Expected regular eta>0 pencil on |z|=1, got det=0"

    # 2c & 3. Exact damping bound (Lemma 2(3)) & exact boundary-flux decoupling (Lemma 3)
    n, m = 2, 2
    N = n + m + 2
    ops = [El] + [Ea] * n + [Eb] * m + [Er]

    def build_global(eta_val, tape_ops):
        one_m = F1 - eta_val
        M = qeye(N * D)
        acc = [Q0] * (N * D)
        for j in range(N):
            em, e0, ep, eacc, _ = tape_ops[j]
            for r in range(D):
                acc[j * D + r] = eacc[r]
                for col in range(D):
                    M[j * D + r][j * D + col] = qsub(M[j * D + r][j * D + col], qscale(one_m, e0[r][col]))
                    if j > 0:
                        M[(j - 1) * D + r][j * D + col] = qsub(M[(j - 1) * D + r][j * D + col], qscale(one_m, em[r][col]))
                    if j < N - 1:
                        M[(j + 1) * D + r][j * D + col] = qsub(M[(j + 1) * D + r][j * D + col], qscale(one_m, ep[r][col]))
        return M, acc

    eta = Fraction(1, 5)
    one_m = F1 - eta
    Mglob, acc_glob = build_global(eta, ops)
    u_init = [Q0] * (N * D)
    u_init[2 * 4 + 0] = Q1
    u_glob = qsolve(Mglob, u_init)
    p_glob = qdot(acc_glob, u_glob)
    assert p_glob[1] == F0

    # Check exact damping bound 0 <= p_0 - p_eta <= eta * E[tau] on a halting Eb-only tape
    ops_halt = [El] + [Eb] * (n + m) + [Er]
    def solve_halt_tape(eta_val):
        M, acc = build_global(eta_val, ops_halt)
        u = qsolve(M, u_init)
        pacc = qdot(acc, u)
        assert pacc[1] == F0
        etau = F0
        for j in range(N):
            for s in range(c):
                tr_js = qadd(u[j * D + s * 4 + 0], u[j * D + s * 4 + 3])
                assert tr_js[1] == F0
                etau += tr_js[0]
        return pacc[0], etau

    p0_exact, E_tau_exact = solve_halt_tape(F0)
    p_eta_exact, _ = solve_halt_tape(eta)
    assert F0 <= p0_exact - p_eta_exact <= eta * E_tau_exact

    # Lemma 3: Exact boundary-flux decoupling at cut (n, n+1) via simultaneous solves
    NL = n + 1
    ML = [[Mglob[i][j] for j in range(NL * D)] for i in range(NL * D)]
    accL = acc_glob[: NL * D]
    rhs_L = [u_init[: NL * D]]
    for col in range(D):
        v = [Q0] * (NL * D)
        v[n * D + col] = Q1
        rhs_L.append(v)
    sols_L = qsolve_multi(ML, rhs_L)
    uL0 = sols_L[0]
    r0 = [qscale(one_m, x) for x in qmatvec(Ea[2], uL0[n * D : (n + 1) * D])]
    alpha_a = qdot(accL, uL0)

    R_a = qzeros(D, D)
    beta_a = [Q0] * D
    for col in range(D):
        sol = sols_L[col + 1]
        col_r = [qscale(one_m, x) for x in qmatvec(Ea[2], sol[n * D : (n + 1) * D])]
        for i in range(D):
            R_a[i][col] = col_r[i]
        beta_a[col] = qdot(accL, sol)

    NR = m + 1
    MR = [[Mglob[NL * D + i][NL * D + j] for j in range(NR * D)] for i in range(NR * D)]
    accR = acc_glob[NL * D :]
    rhs_R = []
    for col in range(D):
        v = [Q0] * (NR * D)
        v[col] = Q1
        rhs_R.append(v)
    sols_R = qsolve_multi(MR, rhs_R)
    L_b = qzeros(D, D)
    beta_b = [Q0] * D
    for col in range(D):
        sol = sols_R[col]
        col_l = [qscale(one_m, x) for x in qmatvec(Eb[0], sol[:D])]
        for i in range(D):
            L_b[i][col] = col_l[i]
        beta_b[col] = qdot(accR, sol)

    # Verify exact contraction bounds ||R_a(X)||_1 <= (1-eta)||X||_1 and ||L_b(X)||_1 <= (1-eta)||X||_1
    for mat in [R_a, L_b]:
        Y = qmatvec(mat, X_vec)
        upper_Y = F0
        for s in range(c):
            Ms = [[Y[s * 4 + 0], Y[s * 4 + 1]], [Y[s * 4 + 2], Y[s * 4 + 3]]]
            upper_Y += exact_2x2_trace_norm_upper(Ms)
        assert upper_Y <= one_m * norm_X, f"Flux contraction failed: {upper_Y} > {one_m * norm_X}"

    LR = qmatmul(L_b, R_a)
    IminusLR = [[qsub(Q1 if i == j else Q0, LR[i][j]) for j in range(D)] for i in range(D)]
    ell = qsolve(IminusLR, qmatvec(L_b, r0))
    r_flux = [qadd(r0[i], qmatvec(R_a, ell)[i]) for i in range(D)]
    p_coup = qadd(alpha_a, qadd(qdot(beta_a, ell), qdot(beta_b, r_flux)))
    assert p_coup == p_glob, f"Boundary-flux decoupling mismatch: {p_coup} != {p_glob}"

    print("[PASS] Lemmas 2 & 3: Exact trace-norm contractivity, singular-to-regular pencil, damping bound, flux decoupling (== 0)")


# ----------------------------------------------------------------------
# CHECK 4: Lemma 4 (Exact Weierstrass 4x4 system + interior geometric sum at eta=1/5)
# ----------------------------------------------------------------------
def check_lemma4():
    # At eta = 1/5, 1 - eta = 4/5, so 1 - (1 - eta)^2 = 9/25 = (3/5)^2!
    # Hence Gambler's Ruin roots are EXACT rationals z_- = 1/2, z_+ = 2!
    # Coupled D=2 system over Q(i):
    #   state 0: symmetric random walk (1/2 right, 1/2 left)
    #   state 1: right-moving irrational-angle unitary phase (3+4i)/5 with weight 4/5
    #            and stationary coupling 1/10 into state 0 (singular B_a -> nilpotent N_infty!)
    eta = Fraction(1, 5)
    om = F1 - eta  # 4/5
    phase = q(Fraction(3, 5), Fraction(4, 5))  # (3+4i)/5, |phase|=1, irrational angle by Niven's theorem
    w1 = Fraction(4, 5)
    coup = Fraction(1, 10)
    eacc0, eacc1 = Fraction(1, 50), Fraction(1, 20)
    el_p = Fraction(9, 10)
    el_acc = Fraction(1, 10)

    n = 10
    D = 2
    NL = n + 1
    Mfull = qeye(NL * D)
    acc_full = [Q0] * (NL * D)
    acc_full[0], acc_full[1] = q(el_acc), q(el_acc)

    Em = [[q(Fraction(1, 2)), Q0], [Q0, Q0]]
    Ep = [[q(Fraction(1, 2)), Q0], [Q0, qscale(w1, phase)]]
    E0 = [[Q0, q(coup)], [Q0, Q0]]
    El_p = [[q(el_p), Q0], [Q0, q(el_p)]]

    for j in range(NL):
        if j == 0:
            for r in range(D):
                for c in range(D):
                    Mfull[D + r][c] = qsub(Mfull[D + r][c], qscale(om, El_p[r][c]))
        else:
            acc_full[j * D + 0], acc_full[j * D + 1] = q(eacc0), q(eacc1)
            for r in range(D):
                for c in range(D):
                    Mfull[j * D + r][j * D + c] = qsub(Mfull[j * D + r][j * D + c], qscale(om, E0[r][c]))
                    Mfull[(j - 1) * D + r][j * D + c] = qsub(Mfull[(j - 1) * D + r][j * D + c], qscale(om, Em[r][c]))
                    if j < n:
                        Mfull[(j + 1) * D + r][j * D + c] = qsub(Mfull[(j + 1) * D + r][j * D + c], qscale(om, Ep[r][c]))

    b0 = [q(Fraction(3, 10), Fraction(1, 10)), q(Fraction(7, 10), Fraction(-1, 5))]
    ell = [q(Fraction(2, 5), Fraction(1, 5)), q(Fraction(1, 5), Fraction(0, 1))]
    rhs_full = [Q0] * (NL * D)
    rhs_full[0], rhs_full[1] = b0[0], b0[1]
    rhs_full[n * D + 0], rhs_full[n * D + 1] = ell[0], ell[1]
    u_full = qsolve(Mfull, rhs_full)
    tot_acc_full = qdot(acc_full, u_full)

    # Exact Weierstrass decomposition over Q(i)
    zm = q(Fraction(1, 2))
    zp_inv = q(Fraction(1, 2))  # z_+ = 2, so z_+^{-1} = 1/2
    mu1 = qscale(om * w1, phase)
    # Particular solution factor gamma for state 0 driven by state 1:
    # (1 - (1-eta)/2 * (mu1^{-1} + mu1)) * gamma = (1-eta) * coup
    denom_g = qsub(Q1, qscale(fdiv(om, F2), qadd(qinv(mu1), mu1)))
    gamma = qdiv(q(om * coup), denom_g)

    def u_basis(j, col):
        if col == 0:
            return (qpow(zm, j - 1), Q0)
        if col == 1:
            u1 = qpow(mu1, j - 1) if j < n else Q0
            u0 = qmul(gamma, qpow(mu1, j - 1))
            return (u0, u1)
        if col == 2:
            return (qpow(zp_inv, n - j), Q0)
        if col == 3:
            return (Q0, Q1 if j == n else Q0)

    Ca = qzeros(4, 4)
    for col in range(4):
        u1, u2 = u_basis(1, col), u_basis(2, col)
        unm1, un = u_basis(n - 1, col), u_basis(n, col)
        # Cell 1 (after eliminating cell 0):
        # u1[0] - om*coup*u1[1] - om^2*el_p*(1/2)*u1[0] - om*(1/2)*u2[0]
        Ca[0][col] = qsub(
            qsub(qsub(u1[0], qscale(om * coup, u1[1])),
                 qscale(om * om * el_p * Fraction(1, 2), u1[0])),
            qscale(om * Fraction(1, 2), u2[0]),
        )
        Ca[1][col] = u1[1]
        # Cell n:
        Ca[2][col] = qsub(qsub(un[0], qscale(om * coup, un[1])), qscale(om * Fraction(1, 2), unm1[0]))
        Ca[3][col] = qsub(un[1], qmul(mu1, unm1[1]))

    rhs_Ca = [qscale(om * el_p, b0[0]), qscale(om * el_p, b0[1]), ell[0], ell[1]]
    x_sol = qsolve(Ca, rhs_Ca)

    # Check exact cell-by-cell recovery of u_1..u_n
    for j in range(1, n + 1):
        u0_w = Q0
        u1_w = Q0
        for col in range(4):
            b0_j, b1_j = u_basis(j, col)
            u0_w = qadd(u0_w, qmul(x_sol[col], b0_j))
            u1_w = qadd(u1_w, qmul(x_sol[col], b1_j))
        assert u0_w == u_full[j * D + 0], f"u_{j}[0] mismatch"
        assert u1_w == u_full[j * D + 1], f"u_{j}[1] mismatch"

    # Check exact closed-form geometric-sum interior acceptance (Equation 13)
    sum_zm = qdiv(qmul(zm, qsub(Q1, qpow(zm, n - 1))), qsub(Q1, zm))
    sum_zp = qdiv(qsub(Q1, qpow(zp_inv, n - 1)), qsub(Q1, zp_inv))
    sum_mu0 = qmul(gamma, qdiv(qmul(mu1, qsub(Q1, qpow(mu1, n - 1))), qsub(Q1, mu1)))
    sum_mu1 = qdiv(qmul(mu1, qsub(Q1, qpow(mu1, n - 2))), qsub(Q1, mu1))  # j=2..n-1

    sum_u2n_0 = qadd(qadd(qmul(x_sol[0], sum_zm), qmul(x_sol[1], sum_mu0)), qmul(x_sol[2], sum_zp))
    sum_u2n_1 = qadd(qmul(x_sol[1], sum_mu1), x_sol[3])

    u1_0 = Q0
    u1_1 = Q0
    for col in range(4):
        b0_1, b1_1 = u_basis(1, col)
        u1_0 = qadd(u1_0, qmul(x_sol[col], b0_1))
        u1_1 = qadd(u1_1, qmul(x_sol[col], b1_1))
    u0_0 = qadd(b0[0], qscale(om * Fraction(1, 2), u1_0))
    u0_1 = b0[1]

    tot_acc_weier = qadd(
        qadd(qscale(el_acc, u0_0), qscale(el_acc, u0_1)),
        qadd(qscale(eacc0, qadd(u1_0, sum_u2n_0)), qscale(eacc1, qadd(u1_1, sum_u2n_1))),
    )
    assert tot_acc_weier == tot_acc_full, f"Exact geometric-sum acceptance mismatch: {tot_acc_weier} != {tot_acc_full}"
    print("[PASS] Lemma 4: Exact Weierstrass 4x4 system + geometric-sum interior acceptance over Q(i) (== 0)")


# ----------------------------------------------------------------------
# CHECK 5: Corollary 3 weighted degree & L_eq / Freivalds sanity checks
# ----------------------------------------------------------------------
def check_cor3_and_litmus():
    # 5a. Verify weighted homogeneous degree deg_wt(n^i m^j) = i + 2j under m = lam * n^2
    # For any polynomial P(n, m) = sum c_{i,j} n^i m^j, substituting m = lam * n^2 groups
    # terms strictly by d = i + 2j, giving P(n, lam*n^2) = sum_d n^d * P_d(lam).
    coeffs = {(0, 0): Fraction(1, 1), (2, 0): Fraction(3, 1), (0, 1): Fraction(-5, 1),
              (1, 1): Fraction(7, 1), (3, 0): Fraction(2, 1), (1, 2): Fraction(11, 1)}
    for n in [3, 5, 7]:
        for lam in [Fraction(3, 4), Fraction(3, 2)]:
            m = lam * n * n
            lhs = sum(c * (n ** i) * (m ** j) for (i, j), c in coeffs.items())
            by_d = {}
            for (i, j), c in coeffs.items():
                d = i + 2 * j
                by_d[d] = by_d.get(d, F0) + c * (lam ** j)
            rhs = sum((n ** d) * val for d, val in by_d.items())
            assert lhs == rhs

    # 5b. Litmus test: Ambainis-Watrous L_eq exact formula with rational-sin^2 surrogate
    # Using z = (3+4i)/5: |(z^n * z^{-m} - z^{-n} * z^m)/(2i)|^2 = sin^2((n-m)*theta) is exact rational!
    z = q(Fraction(3, 5), Fraction(4, 5))
    c_aw = Fraction(1, 4)
    for n, m in [(50, 35), (50, 65), (50, 50)]:
        if n >= m:
            zd = qpow(z, n - m)
        else:
            zd = qpow(qconj(z), m - n)
        sin2 = zd[1] * zd[1]
        p_aw = fdiv(c_aw, c_aw + Fraction((n + m + 1) * (n + m + 1), 1) * sin2)
        if n == m:
            assert p_aw == F1
        else:
            # Off diagonal, generic sin^2 > 0 gives O(1/n^2) -> 0 on BOTH sides of lambda=1
            assert p_aw < Fraction(1, 100)

    # 5c. Litmus test: Freivalds 2PFA for L_ge collapses under subexponential damping eta = 2^{-k}
    # Take n = 100, k = 10 (eta = 2^{-10} = 1/1024 >> 2^{-100})
    n_f = 100
    eta_f = Fraction(1, 1 << 10)
    om_f = F1 - eta_f
    for m_f in [70, 130]:
        surv = om_f ** (n_f + m_f)
        pa = Fraction(1, 1 << m_f) * surv
        pr = Fraction(1, 1 << n_f) * surv
        pdie = F1 - surv
        p_damped = fdiv(pa, pa + pr + pdie)
        assert p_damped < Fraction(1, 1 << 50)

    print("[PASS] Corollary 3 & Litmus tests: Weighted-degree identity, L_eq continuity, Freivalds damping collapse")


if __name__ == "__main__":
    check_lemma1()
    check_lemmas2_and_3()
    check_lemma4()
    check_cor3_and_litmus()
    print("PASS")
