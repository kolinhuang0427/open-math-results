"""Exact zero-float, zero-division SymPy verification for PROOF.md:
Theorem 1: dc(Q_{3,0}) = 7  (arXiv:2611.03554v1, Sections 7.1-7.2 and Section 20)
Corollary 2: 7 <= dc(Q_{3,1}) <= 8.

All computations are exact over Z[variables] (zero floats, zero '/' operators, zero Groebner bases).
"""
import sympy as sp


def c2_of(A):
    """Exact polynomial c_2(A) = sum_{i < j} (A[i,i]*A[j,j] - A[i,j]*A[j,i]) (no division!)."""
    n = A.rows
    total = sp.Integer(0)
    for i in range(n):
        for j in range(i + 1, n):
            total += A[i, i] * A[j, j] - A[i, j] * A[j, i]
    return sp.expand(total)


def p2_cross(M1, v1, ES, M2=None, v2=None):
    """Coefficient of t in P_2(M1 + t*ES)*v1 (plus M2/v2 cross term) when tr(ES) = 0:
    Note [t] c_2(A + t*ES) = tr(A)*tr(ES) - tr(A*ES) = -tr(A*ES) (exact, no division!)."""
    res = (M1 * ES + ES * M1 - sp.trace(M1) * ES - sp.trace(M1 * ES) * sp.eye(5)) * v1
    if M2 is not None:
        res += (M2 * ES + ES * M2 - sp.trace(M2) * ES - sp.trace(M2 * ES) * sp.eye(5)) * v2
    return sp.expand(res)


def mat5(prefix):
    return sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"{prefix}{i}{j}"))


def verify_upper_bounds_and_corollary():
    x1, x2, x3 = sp.symbols("x1 x2 x3")
    s11, s22, s33, s12, s13, s23 = sp.symbols("s11 s22 s33 s12 s13 s23")
    u1, u2, u3, v1, v2, v3, z = sp.symbols("u1 u2 u3 v1 v2 v3 z")
    x = sp.Matrix([x1, x2, x3])
    S = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
    u = sp.Matrix([u1, u2, u3])
    v = sp.Matrix([v1, v2, v3])
    Q30 = sp.expand((x.T * S * x)[0, 0])
    Q31 = sp.expand(z * Q30 - (x.T * u)[0, 0] * (v.T * x)[0, 0])

    # Explicit 7x7 matrix M_7 for Q_{3,0} (Section 7.1, k=0)
    M7 = sp.zeros(7, 7)
    M7[0, 1:4] = x.T
    M7[1:4, 1:4] = sp.eye(3)
    M7[1:4, 4:7] = S
    M7[4:7, 0] = x
    M7[4:7, 4:7] = sp.eye(3)
    assert sp.expand(M7.det() - Q30) == 0, "M7 det mismatch"

    # Explicit 8x8 matrix M_8 for Q_{3,1} (Section 7.1, k=1) and specialization
    M8 = sp.zeros(8, 8)
    M8[0:7, 0:7] = M7
    M8[1:4, 7] = u
    M8[7, 4:7] = v.T
    M8[7, 7] = z
    assert sp.expand(M8.det() - Q31) == 0, "M8 det mismatch"
    assert sp.expand(Q31.subs({u1: 0, u2: 0, u3: 0, v1: 0, v2: 0, v3: 0, z: 1}) - Q30) == 0


def verify_lemma1_adjugate_identity():
    """Verify (I + E)*(I + (c1*I - E) + P2(E) - E*P2(E) + E^2*P2(E)) = (1 + c1 + c2)*I
    modulo Cayley-Hamilton E^5 - c1*E^4 + c2*E^3 = 0 (univariate polynomial identity!)."""
    lam, c1, c2 = sp.symbols("lam c1 c2")
    p2 = lam**2 - c1 * lam + c2
    adj_poly = 1 + (c1 - lam) + p2 - lam * p2 + lam**2 * p2
    prod = sp.expand((1 + lam) * adj_poly - (1 + c1 + c2))
    ch = lam**5 - c1 * lam**4 + c2 * lam**3
    assert sp.expand(prod - ch) == 0, f"Adjugate identity mismatch: {prod - ch}"


def verify_lemma2_stabilizer_shift():
    """Verify the unipotent shift x^T Delta(x) x === 0 used in Lemma 2 (t = 2)."""
    x1, x2, x3, alpha, beta = sp.symbols("x1 x2 x3 alpha beta")
    x = sp.Matrix([x1, x2, x3])
    Delta = sp.Matrix([
        [-2 * alpha * x2, alpha * x1 + beta * x2, 0],
        [alpha * x1 + beta * x2, -2 * beta * x1, 0],
        [0, 0, 0],
    ])
    assert sp.expand((x.T * Delta * x)[0, 0]) == 0


def verify_lemma5_ruling_conjugations():
    """Verify Ruling 1 and Ruling 2 conjugations onto F_3 and P * F_3^T * P (Lemma 5(c))."""
    beta, a, b, v, u, lam = sp.symbols("beta a b v u lam")
    F3 = sp.Matrix([
        [0, beta, 0, a, b],
        [0, 0, 0, 0, a],
        [0, 0, 0, 0, v],
        [0, 0, 0, 0, -beta],
        [0, 0, 0, 0, 0],
    ])
    assert sp.expand(F3 * F3) == sp.zeros(5, 5)

    # Ruling 1: u = -lam*beta, d = a + lam*v
    B_R1 = sp.Matrix([
        [0, beta, -lam * beta, a, b],
        [0, 0, 0, 0, a + lam * v],
        [0, 0, 0, 0, v],
        [0, 0, 0, 0, -beta],
        [0, 0, 0, 0, 0],
    ])
    assert sp.expand(B_R1 * B_R1) == sp.zeros(5, 5)
    G = sp.eye(5) - lam * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (1, 2) else 0)
    Ginv = sp.eye(5) + lam * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (1, 2) else 0)
    assert sp.expand(G * Ginv) == sp.eye(5)
    assert sp.expand(G * B_R1 * Ginv - F3) == sp.zeros(5, 5)

    # Ruling 2: v = -lam*beta, d = a + lam*u
    B_R2 = sp.Matrix([
        [0, beta, u, a, b],
        [0, 0, 0, 0, a + lam * u],
        [0, 0, 0, 0, -lam * beta],
        [0, 0, 0, 0, -beta],
        [0, 0, 0, 0, 0],
    ])
    assert sp.expand(B_R2 * B_R2) == sp.zeros(5, 5)
    H = sp.eye(5) - lam * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (2, 3) else 0)
    Hinv = sp.eye(5) + lam * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (2, 3) else 0)
    assert sp.expand(H * Hinv) == sp.eye(5)
    P = sp.Matrix(5, 5, lambda i, j: 1 if i + j == 4 else 0)
    F3_rev = sp.expand(P * (F3.T) * P).subs({beta: -beta, v: u})
    assert sp.expand((H * B_R2 * Hinv).subs(a, a - lam * u) - F3_rev) == sp.zeros(5, 5)


def verify_prop6_case_A():
    """Verify det(S + W) = det(S) + w^T S w and the diagonal-slice contradiction for d_S = 0."""
    s11, s22, s33, s12, s13, s23 = sp.symbols("s11 s22 s33 s12 s13 s23")
    w1, w2, w3 = sp.symbols("w1 w2 w3")
    S = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
    W = sp.Matrix([[0, w3, -w2], [-w3, 0, w1], [w2, -w1, 0]])
    w = sp.Matrix([w1, w2, w3])
    assert sp.expand((S + W).det() - (S.det() + (w.T * S * w)[0, 0])) == 0

    # Diagonal slice s12 = s13 = s23 = 0:
    c = [[sp.Symbol(f"c{k}_{i}") for i in range(3)] for k in range(3)]
    Sdiag = sp.diag(s11, s22, s33)
    wdiag = sp.Matrix([c[k][0] * s11 + c[k][1] * s22 + c[k][2] * s33 for k in range(3)])
    P = sp.Poly(sp.expand(Sdiag.det() + (wdiag.T * Sdiag * wdiag)[0, 0]), s11, s22, s33)
    assert P.coeff_monomial((3, 0, 0)) == c[0][0] ** 2
    assert P.coeff_monomial((0, 3, 0)) == c[1][1] ** 2
    assert P.coeff_monomial((0, 0, 3)) == c[2][2] ** 2
    sub0 = {c[0][0]: 0, c[1][1]: 0, c[2][2]: 0}
    for mon, sym in [
        ((1, 2, 0), c[0][1]), ((1, 0, 2), c[0][2]),
        ((2, 1, 0), c[1][0]), ((0, 1, 2), c[1][2]),
        ((2, 0, 1), c[2][0]), ((0, 2, 1), c[2][1]),
    ]:
        assert P.coeff_monomial(mon).subs(sub0) == sym ** 2
    sub1 = {c[k][i]: 0 for k in range(3) for i in range(3)}
    assert P.coeff_monomial((1, 1, 1)).subs(sub1) == 1


def verify_prop7_case_B():
    """Verify Subcase B-I Type 1 (general K_3) and Type 2 (k13=k23=0) cross-term equations,
    plus Subcase B-II row-3 identity."""
    s23, s33 = sp.symbols("s23 s33")
    a1, a2, a3, p12, p13, u0, u1, u2, m1, m2 = sp.symbols("a1 a2 a3 p12 p13 u0 u1 u2 m1 m2")
    wR33, wT33, wR34, wT34, wR43, wT43 = sp.symbols("wR33 wT33 wR34 wT34 wR43 wT43")

    X, P, Q = mat5("X"), mat5("P"), mat5("Q")
    X[4, 0] = a1; X[4, 1] = a2; X[4, 2] = a3
    X[3, 0] = 0;  X[3, 1] = 0;  X[3, 2] = 1
    P[4, 0] = 0;  P[4, 1] = 0;  P[4, 2] = 0
    P[3, 0] = 2 - p12 * a1; P[3, 1] = -p12 * a2; P[3, 2] = -p12 * a3
    Q[4, 0] = 0;  Q[4, 1] = 0;  Q[4, 2] = 0
    Q[3, 0] = -p13 * a1; Q[3, 1] = 2 - p13 * a2; Q[3, 2] = -p13 * a3

    # --- Type 1: A(w) = (u0, u1, u2)^T * (2*s23, s33, 0), tr(D)=0 ---
    EW1 = sp.zeros(5, 5)
    for i, ui in enumerate([u0, u1, u2]):
        EW1[i, 0] = 2 * ui * s23
        EW1[i, 1] = ui * s33
    for i in range(3):
        for j in [3, 4]:
            EW1[i, j] = sp.Symbol(f"r{i}{j}") * s23 + sp.Symbol(f"t{i}{j}") * s33
    EW1[3, 3] = wR33 * s23 + wT33 * s33
    EW1[3, 4] = wR34 * s23 + wT34 * s33
    EW1[4, 3] = wR43 * s23 + wT43 * s33
    EW1[4, 4] = -EW1[3, 3]
    tr1 = sp.trace(EW1)

    def coeff1(M, j, mon):
        expr = (M * EW1 + EW1 * M - sp.trace(M) * EW1 - tr1 * M)[3, j]
        return sp.Poly(sp.expand(expr), s23, s33).coeff_monomial(mon)

    assert sp.expand(coeff1(X, 0, (1, 0)) - (a1 * wR34 + 2 * u2)) == 0
    assert sp.expand(coeff1(X, 0, (0, 1)) - (a1 * wT34)) == 0
    assert sp.expand(coeff1(X, 1, (1, 0)) - (a2 * wR34)) == 0
    assert sp.expand(coeff1(X, 1, (0, 1)) - (a2 * wT34 + u2)) == 0
    assert sp.expand(coeff1(X, 2, (1, 0)) - (a3 * wR34 - 2 * u0 + wR33)) == 0
    assert sp.expand(coeff1(X, 2, (0, 1)) - (a3 * wT34 - u1 + wT33)) == 0
    assert sp.expand(coeff1(P, 1, (0, 1)).subs(u2, 0) - ((2 - a1 * p12) * u0 - a2 * p12 * wT33)) == 0
    assert sp.expand(coeff1(Q, 0, (1, 0)).subs(u2, 0) - (-a1 * p13 * wR33 + (4 - 2 * a2 * p13) * u1)) == 0

    # --- Type 2: A(w) = (-s33, 2*s23, m1*s23 + m2*s33)^T * (0, 1, 0), tr(D)=0 ---
    # First check u(w)^T K_3 = (2*s23, s33, 0) and (K_3*delta)^T A(w) delta = x3*(2*x2*s23 + x3*s33):
    x2_s, x3_s, s11_s = sp.symbols("x2_s x3_s s11_s")
    K3_t2 = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
    u_t2 = sp.Matrix([-s33, 2 * s23, m1 * s23 + m2 * s33])
    v0_t2 = sp.Matrix([0, 1, 0])
    delta_t2 = sp.Matrix([x2_s, x3_s, s11_s])
    assert sp.expand(u_t2.T * K3_t2) == sp.Matrix([[2 * s23, s33, 0]])
    assert sp.expand(((K3_t2 * delta_t2).T * (u_t2 * v0_t2.T) * delta_t2)[0, 0] - x3_s * (2 * x2_s * s23 + x3_s * s33)) == 0
    EW2 = sp.zeros(5, 5)
    EW2[0, 1] = -s33
    EW2[1, 1] = 2 * s23
    EW2[2, 1] = m1 * s23 + m2 * s33
    for i in range(3):
        for j in [3, 4]:
            EW2[i, j] = sp.Symbol(f"r{i}{j}") * s23 + sp.Symbol(f"t{i}{j}") * s33
    EW2[3, 3] = wR33 * s23 + wT33 * s33
    EW2[3, 4] = wR34 * s23 + wT34 * s33
    EW2[4, 3] = wR43 * s23 + wT43 * s33
    EW2[4, 4] = -EW2[3, 3]
    tr2 = sp.trace(EW2)

    def coeff2(M, j, mon):
        expr = (M * EW2 + EW2 * M - sp.trace(M) * EW2 - tr2 * M)[3, j]
        return sp.Poly(sp.expand(expr), s23, s33).coeff_monomial(mon)

    assert sp.expand(coeff2(P, 1, (0, 1)) - (a1 * p12 - a2 * p12 * wT33 - a3 * m2 * p12 - 2)) == 0
    assert sp.expand(coeff2(P, 2, (0, 1)) - (-a3 * p12 * wT33)) == 0
    assert sp.expand(coeff2(X, 2, (0, 1)) - (a3 * wT34 + wT33)) == 0
    assert sp.expand(coeff2(Q, 1, (0, 1)).subs(wT33, 0) - p13 * (a1 - a3 * m2)) == 0
    assert sp.expand(coeff2(Q, 1, (1, 0)).subs(p13, 0) - 2 * wR33) == 0
    assert sp.expand(coeff2(P, 0, (1, 0)).subs(wR33, 0) - (2 * a1 * p12 - 4)) == 0
    assert sp.expand(coeff2(X, 0, (1, 0)) - a1 * wR34) == 0
    assert sp.expand(coeff2(X, 2, (1, 0)).subs({wR34: 0, wR33: 0}) - (-2)) == 0


def verify_prop8_case_4a():
    """Verify Subcases (4a-ii) and (4a-i) (Form 1 and Form 2)."""
    # --- (4a-ii) ---
    x1, x2, x3, alpha, beta, k02, k03, k12, k23 = sp.symbols("x1 x2 x3 alpha beta k02 k03 k12 k23")
    k13 = -beta * k12
    K4 = sp.Matrix([
        [0, 0, k02, k03],
        [0, 0, k12, k13],
        [-k02, -k12, 0, k23],
        [-k03, -k13, -k23, 0],
    ])
    e0 = sp.Matrix([1, 0, 0, 0])
    e3 = sp.Matrix([0, 0, 0, 1])
    P0x = sp.Matrix([x1, x2, x3, 0])
    v1 = sp.Matrix([0, 1, 0, -alpha])
    v2 = sp.Matrix([0, 0, 1, -beta])
    # Check [tau * x * S'] for M1 = e0*v1^T and M2 = e0*v2^T:
    M1 = e0 * v1.T
    M2 = e0 * v2.T
    eq1 = sp.expand(((K4 * e3).T * M1 * P0x + (K4 * P0x).T * M1 * e3)[0, 0])
    eq2 = sp.expand(((K4 * e3).T * M2 * P0x + (K4 * P0x).T * M2 * e3)[0, 0])
    assert sp.Poly(eq1, x1, x2, x3).coeff_monomial((0, 1, 0)) == k03
    assert sp.Poly(eq2, x1, x2, x3).coeff_monomial((0, 0, 1)) == k03 - beta * k02

    # --- (4a-i) Form 1 ---
    # Check conjugation G = I_5 - u2 * e4^T fixes b, maps e4 + u2 -> e4, and preserves c4(0, S)|_{H_S} = 0:
    u2_0, u2_1, u2_2 = sp.symbols("u2_0 u2_1 u2_2")
    e3_5 = sp.Matrix([0, 0, 0, 1, 0])
    e4_5 = sp.Matrix([0, 0, 0, 0, 1])
    u2_vec = sp.Matrix([u2_0, u2_1, u2_2, 0, 0])
    G_f1 = sp.eye(5) - u2_vec * e4_5.T
    G_f1_inv = sp.eye(5) + u2_vec * e4_5.T
    assert sp.expand(G_f1 * G_f1_inv) == sp.eye(5)
    assert sp.expand(G_f1 * (e4_5 + u2_vec)) == e4_5
    assert sp.expand(G_f1 * e3_5) == e3_5
    s12, s13, s22, s23, s33, w1, k01, s11 = sp.symbols("s12 s13 s22 s23 s33 w1 k01 s11")
    assert sp.expand(G_f1 * sp.Matrix([x1, x2, x3, s11, 0])) == sp.Matrix([x1, x2, x3, s11, 0])
    X, S = mat5("X"), mat5("S")
    ES1 = sp.zeros(5, 5)
    ES1[3, 0] = 2 * s12; ES1[3, 1] = s22;      ES1[3, 2] = s23 + w1
    ES1[4, 0] = 2 * s13; ES1[4, 1] = s23 - w1; ES1[4, 2] = s33
    e0_5 = sp.Matrix([1, 0, 0, 0, 0])
    vx = p2_cross(X, e0_5, ES1)
    assert vx[1, 0] == 2 * X[1, 3] * s12 + 2 * X[1, 4] * s13
    assert vx[2, 0] == 2 * X[2, 3] * s12 + 2 * X[2, 4] * s13
    comb_x = sp.expand((X[1, 0] * vx[3, 0] + X[2, 0] * vx[4, 0]).subs({s12: 0, s13: 0}))
    assert comb_x == X[1, 0] ** 2 * s22 + 2 * X[1, 0] * X[2, 0] * s23 + X[2, 0] ** 2 * s33
    subs_x1 = {X[1, 3]: 0, X[1, 4]: 0, X[2, 3]: 0, X[2, 4]: 0, X[1, 0]: 0, X[2, 0]: 0}
    vxs = p2_cross(X.subs(subs_x1), e3_5, ES1, S, e0_5)
    comb_s = sp.expand((S[1, 0] * vxs[3, 0] + S[2, 0] * vxs[4, 0]).subs({s12: 0, s13: 0}))
    assert comb_s == S[1, 0] ** 2 * s22 + 2 * S[1, 0] * S[2, 0] * s23 + S[2, 0] ** 2 * s33
    b_f1 = x1 * e0_5 + s11 * e3_5
    c_f1 = sp.Matrix([0, -k01 * x1 - s11, -k02 * x1, 0, 0])
    subs_all1 = {**subs_x1, S[1, 0]: 0, S[2, 0]: 0}
    q_f1 = sp.Poly(sp.expand((c_f1.T * (x1 * X + s11 * S).subs(subs_all1) * b_f1)[0, 0]), x1, s11)
    assert q_f1.coeff_monomial((2, 1)) == 0

    # --- (4a-i) Form 2 ---
    g2, g3 = sp.symbols("g2 g3")
    Y, Z = mat5("Y"), mat5("Z")
    ES2 = sp.zeros(5, 5)
    ES2[4, 1] = 2 * s12; ES2[4, 2] = 2 * s13
    ES2[0, 1] = s22 - 2 * g2 * s12; ES2[0, 2] = s23 + w1 - 2 * g2 * s13
    ES2[3, 1] = s23 - w1 - 2 * g3 * s12; ES2[3, 2] = s33 - 2 * g3 * s13
    e1_5 = sp.Matrix([0, 1, 0, 0, 0])
    e2_5 = sp.Matrix([0, 0, 1, 0, 0])
    vx2 = p2_cross(X, e0_5, ES2)
    assert vx2[4, 0] == 2 * X[1, 0] * s12 + 2 * X[2, 0] * s13
    vxs2 = p2_cross(X, e3_5, ES2, S, e0_5)
    assert sp.expand(vxs2[4, 0] - (2 * (S[1, 0] + X[1, 3]) * s12 + 2 * (S[2, 0] + X[2, 3]) * s13)) == 0
    c_f2 = sp.Matrix([0, -x1, -s11, 0, x1])
    q_f2 = sp.Poly(sp.expand((c_f2.T * (x1 * X + s11 * S) * b_f1)[0, 0]), x1, s11)
    assert q_f2.coeff_monomial((3, 0)) == -X[1, 0] + X[4, 0]
    subs_f2 = {X[1, 0]: 0, X[2, 0]: 0, X[4, 0]: 0, S[1, 0]: -X[1, 3]}
    assert q_f2.coeff_monomial((2, 1)).subs(subs_f2) == S[4, 0] + X[4, 3]
    v_x1x3 = p2_cross(X.subs(subs_f2), e2_5, ES2, Z, e0_5)
    assert sp.Poly(v_x1x3[4, 0], s12, s13, s22, s23, s33).coeff_monomial((0, 0, 0, 0, 1)) == X[4, 3]
    v_s11x2 = p2_cross(S, e1_5, ES2, Y, e3_5)[4, 0].subs({s12: 0, s13: 0})
    v_s11x3 = p2_cross(S, e2_5, ES2, Z, e3_5)[4, 0].subs({s12: 0, s13: 0})
    comb_f2 = sp.expand(S[4, 0] * v_s11x2 + S[4, 3] * v_s11x3)
    assert comb_f2 == S[4, 0] ** 2 * s22 + 2 * S[4, 0] * S[4, 3] * s23 + S[4, 3] ** 2 * s33


def verify_prop9_case_4b():
    """Verify Subcase 4b-ii exact identities leading to B20*k13 = -1 vs B20 = 0."""
    x1, x2, s12, s13, ell, s23, s33 = sp.symbols("x1 x2 s12 s13 ell s23 s33")
    a, b0, c0, k12, k13, g1, g4, uR3, uT3 = sp.symbols("a b0 c0 k12 k13 g1 g4 uR3 uT3")
    X, P, Q, A, B = mat5("X"), mat5("P"), mat5("Q"), mat5("A"), mat5("B")
    X[4, 0] = 0; X[4, 1] = 0; X[4, 2] = 1; X[4, 3] = 0
    P[4, 0] = 2; P[4, 1] = 0; P[4, 2] = 0; P[4, 3] = 0
    Q[4, 0] = 0; Q[4, 1] = 2; Q[4, 2] = 0; Q[4, 3] = 0

    # Step 1: x1*s23 and x1*s33 force uR[0:3] = uT[0:3] = 0
    uR = [sp.Symbol(f"uR{i}") for i in range(4)]
    uT = [sp.Symbol(f"uT{i}") for i in range(4)]
    R_gen = sp.zeros(5, 5); R_gen[3, 0] = 2
    T_gen = sp.zeros(5, 5); T_gen[3, 1] = 1
    for i in range(4):
        R_gen[i, 4] = uR[i]
        T_gen[i, 4] = uT[i]
    for W_g, us in [(R_gen, uR), (T_gen, uT)]:
        cross = sp.expand(X * W_g + W_g * X - sp.trace(X) * W_g)
        for i in range(3):
            assert cross[i, 2] == us[i]

    # Step 2: With uR[0:3] = uT[0:3] = 0, verify M[0:3, 3] = 0, X10 = Q10 = 0, P10 = -2*uT3
    R = sp.zeros(5, 5); R[3, 0] = 2; R[3, 4] = uR3
    T = sp.zeros(5, 5); T[3, 1] = 1; T[3, 4] = uT3
    for M in [X, P, Q]:
        cR = sp.expand(M * R + R * M - sp.trace(M) * R - sp.trace(M * R) * sp.eye(5))
        cT = sp.expand(M * T + T * M - sp.trace(M) * T - sp.trace(M * T) * sp.eye(5))
        assert cR[1, 0] == 2 * M[1, 3]
        assert cR[2, 0] == 2 * M[2, 3]
        assert cT[0, 1] == M[0, 3]
        if M is P:
            assert cT[3, 0] == P[1, 0] + 2 * uT3
        else:
            assert cT[3, 0] == M[1, 0]

    # Step 3: [s23] and [s33] of P2(E)*b on (x2, ell, s23, s33)
    b_s = sp.Matrix([x2, 0, 0, ell, 0])
    pR = p2_cross(x2 * A + ell * B, b_s, R)
    pT = p2_cross(x2 * A + ell * B, b_s, T)
    for row, idx in [(1, 1), (2, 2), (4, 4)]:
        poly = sp.Poly(pR[row, 0], x2, ell)
        assert poly.coeff_monomial((2, 0)) == 2 * A[idx, 3]
        assert poly.coeff_monomial((1, 1)) == 2 * B[idx, 3]
    subs_ab = {A[1, 3]: 0, A[2, 3]: 0, A[4, 3]: 0, B[1, 3]: 0, B[2, 3]: 0, B[4, 3]: 0}
    pT_row3 = sp.Poly(sp.expand(pT[3, 0].subs(subs_ab)), x2, ell)
    assert pT_row3.coeff_monomial((2, 0)) == A[1, 0] + A[4, 0] * uT3
    assert pT_row3.coeff_monomial((1, 1)) == B[1, 0] + B[4, 0] * uT3

    # Step 4: c^T E b - Q on (x1, x2, s12, s13, ell)
    subs4 = {**subs_ab,
        X[0, 3]: 0, X[1, 3]: 0, X[2, 3]: 0, X[1, 0]: 0,
        P[0, 3]: 0, P[1, 3]: 0, P[2, 3]: 0, P[1, 0]: -2 * uT3,
        Q[0, 3]: 0, Q[1, 3]: 0, Q[2, 3]: 0, Q[1, 0]: 0,
        A[1, 0]: -uT3 * A[4, 0], B[1, 0]: -uT3 * B[4, 0],
    }
    c5 = sp.Matrix([0, -k12 * x2 - ell, -k13 * x2, 0, x1 + g1 * x2 + g4 * ell])
    E5 = (x1 * X + s12 * P + s13 * Q + x2 * A + ell * B).subs(subs4)
    target = 2 * x1 * x2 * s12 + x2 ** 2 * (ell - a * x1 - b0 * s12 - c0 * s13)
    diff = sp.Poly(sp.expand((c5.T * E5 * b_s)[0, 0] - target), x1, x2, s12, s13, ell)
    assert diff.coeff_monomial((1, 1, 0, 0, 1)) == B[4, 0]
    assert diff.coeff_monomial((0, 1, 1, 0, 1)) == 2 * g4 + 2 * uT3
    assert diff.coeff_monomial((0, 2, 0, 0, 1)).subs({B[4, 0]: 0, g4: -uT3}) == -B[2, 0] * k13 - 1

    # Step 5: Row 4 of P2(x1*X + x2*A + ell*B)*(x2*e0 + ell*e3) = 0
    subs5 = {**subs4, B[4, 0]: 0, B[1, 0]: 0}
    Ex = (x1 * X + x2 * A + ell * B).subs(subs5)
    tr_x = sp.trace(Ex)
    c2_x = c2_of(Ex)
    p2_row4 = sp.expand(((Ex * Ex - tr_x * Ex) * b_s + c2_x * b_s)[4, 0])
    p4 = sp.Poly(p2_row4, x1, x2, ell)
    assert p4.coeff_monomial((2, 1, 0)) == X[2, 0]
    assert p4.coeff_monomial((1, 1, 1)) == B[2, 0] + B[4, 2] * X[2, 0]


def verify_prop10_case_5a():
    """Verify Form 3 (F_3 and F_3^T), (5a-1B), and (5a-1A) Cases (i) and (ii)."""
    # --- Form 3: F_3 and F_3^T ---
    beta, a, b, v = sp.symbols("beta a b v")
    F3 = sp.Matrix([
        [0, beta, 0, a, b],
        [0, 0, 0, 0, a],
        [0, 0, 0, 0, v],
        [0, 0, 0, 0, -beta],
        [0, 0, 0, 0, 0],
    ])
    k = [[0] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(i + 1, 5):
            sym = sp.Symbol(f"k{i}{j}")
            k[i][j] = sym
            k[j][i] = -sym
    K = sp.Matrix(k)
    K_a = K.subs({k[0][1]: 0, k[0][2]: 0, k[0][3]: 0})
    S_a = sp.expand(-(K_a * F3 + (K_a * F3).T))
    assert S_a[0:4, 0:4] == sp.zeros(4, 4)
    K_b = K.subs({k[1][4]: 0, k[2][4]: 0, k[3][4]: 0})
    S_b = sp.expand(-(K_b * F3.T + (K_b * F3.T).T))
    assert S_b[1:5, 1:5] == sp.zeros(4, 4)

    # --- (5a-1B) ---
    a3, a4, b3_c, b4_c, c0_sh = sp.symbols("a3 a4 b3_c b4_c c0_sh")
    u1 = sp.Matrix([0, 1, 0, a3, a4])
    u2 = sp.Matrix([0, 0, 0, b3_c, b4_c])
    # Verify shear G_sh = I_5 - c0_sh * e0 * e1^T maps (c0_sh, 1, 0, a3, a4) -> u1 and dual (G_sh^T)^{-1} fixes e1, e2:
    G_sh = sp.eye(5) - c0_sh * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (0, 1) else 0)
    G_sh_t_inv = sp.eye(5) + c0_sh * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (1, 0) else 0)
    assert sp.expand(G_sh.T * G_sh_t_inv) == sp.eye(5)
    assert sp.expand(G_sh * sp.Matrix([c0_sh, 1, 0, a3, a4])) == u1
    assert sp.expand(G_sh_t_inv * sp.Matrix([0, 1, 0, 0, 0])) == sp.Matrix([0, 1, 0, 0, 0])
    assert sp.expand(G_sh_t_inv * sp.Matrix([0, 0, 1, 0, 0])) == sp.Matrix([0, 0, 1, 0, 0])
    K_1b = K.subs({k[3][4]: 0, k[1][3]: 0, k[1][4]: 0})
    assert (K_1b * u1)[1] == 0 and (K_1b * u2)[1] == 0

    # --- (5a-1A) Contragredient conjugation G = diag(1, g, (g^T)^{-1}) preserves K for ALL g in GL_2(C) ---
    g11, g12, g21, g22, k01, k02, k12 = sp.symbols("g11 g12 g21 g22 k01 k02 k12")
    g_mat = sp.Matrix([[g11, g12], [g21, g22]])
    adj_g = sp.Matrix([[g22, -g12], [-g21, g11]])
    det_g = sp.expand(g11 * g22 - g12 * g21)
    assert sp.expand(g_mat * adj_g - det_g * sp.eye(2)) == sp.zeros(2, 2)
    # Use denominator-free scalings G_num = det_g * G and G_inv_num = det_g * G^{-1} (zero '/' operators):
    G_num = sp.zeros(5, 5)
    G_num[0, 0] = det_g
    G_num[1:3, 1:3] = det_g * g_mat
    G_num[3:5, 3:5] = adj_g.T
    G_inv_num = sp.zeros(5, 5)
    G_inv_num[0, 0] = det_g
    G_inv_num[1:3, 1:3] = adj_g
    G_inv_num[3:5, 3:5] = det_g * g_mat.T
    assert sp.expand(G_num * G_inv_num - det_g ** 2 * sp.eye(5)) == sp.zeros(5, 5)
    K_5a = sp.Matrix([
        [0, k01, k02, 0, 0],
        [-k01, 0, k12, -1, 0],
        [-k02, -k12, 0, 0, -1],
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
    ])
    # det_g^2 * (G^T)^{-1} K G^{-1} = G_inv_num^T * K_5a * G_inv_num:
    K_5a_tr = sp.expand(G_inv_num.T * K_5a * G_inv_num)
    assert K_5a_tr[0, 3] == 0 and K_5a_tr[0, 4] == 0 and K_5a_tr[3, 4] == 0
    assert K_5a_tr[3, 0] == 0 and K_5a_tr[4, 0] == 0 and K_5a_tr[4, 3] == 0
    assert sp.expand(K_5a_tr[1:3, 3:5] + det_g ** 2 * sp.eye(2)) == sp.zeros(2, 2)
    assert sp.expand(K_5a_tr[3:5, 1:3] - det_g ** 2 * sp.eye(2)) == sp.zeros(2, 2)
    assert sp.expand(K_5a_tr + K_5a_tr.T) == sp.zeros(5, 5)
    # Check that (G * M * G^{-1})_{1:3, 0} = g * M_{1:3, 0} (scaled by det_g^2):
    M_gen = mat5("M")
    M_conj_num = sp.expand(G_num * M_gen * G_inv_num)
    assert sp.expand(M_conj_num[1:3, 0] - det_g ** 2 * g_mat * M_gen[1:3, 0]) == sp.zeros(2, 1)

    # --- (5a-1A) Verify equation (dagger) at x2 = x3 = 0, S' = 0 ---
    x1, b3, b4, p3, p4 = sp.symbols("x1 b3 b4 p3 p4")
    s12, s13, s22, s23, s33, w1 = sp.symbols("s12 s13 s22 s23 s33 w1")
    X, Y, Z, B3, B4 = mat5("X"), mat5("Y"), mat5("Z"), mat5("B3"), mat5("B4")
    e0 = sp.Matrix([1, 0, 0, 0, 0])
    e1 = sp.Matrix([0, 1, 0, 0, 0])
    e2 = sp.Matrix([0, 0, 1, 0, 0])
    e3 = sp.Matrix([0, 0, 0, 1, 0])
    e4 = sp.Matrix([0, 0, 0, 0, 1])
    b_dag = x1 * e0 + b3 * e3 + b4 * e4
    c_dag = K_5a * b_dag
    q_dag = sp.Poly(sp.expand((c_dag.T * (x1 * X + b3 * B3 + b4 * B4) * b_dag)[0, 0]), x1, b3, b4)
    assert sp.expand(q_dag.coeff_monomial((2, 1, 0)) - (-X[1, 0] - k01 * (X[1, 3] + B3[1, 0]) - k02 * (X[2, 3] + B3[2, 0]))) == 0
    assert sp.expand(q_dag.coeff_monomial((2, 0, 1)) - (-X[2, 0] - k01 * (X[1, 4] + B4[1, 0]) - k02 * (X[2, 4] + B4[2, 0]))) == 0

    # --- (5a-1A) Case (i): l_rel = s12, X10 = X20 = 0 ---
    ES_i = sp.zeros(5, 5)
    ES_i[3, 1] = s22; ES_i[3, 2] = s23 + w1
    ES_i[4, 0] = 2 * s13; ES_i[4, 1] = s23 - w1; ES_i[4, 2] = s33
    vXX_raw = p2_cross(X, e0, ES_i)
    assert sp.expand((X[1, 0] * vXX_raw[3, 0] + X[2, 0] * vXX_raw[4, 0]).subs(s13, 0)) == (
        X[1, 0] ** 2 * s22 + 2 * X[1, 0] * X[2, 0] * s23 + X[2, 0] ** 2 * s33
    )
    X_i = X.subs({X[1, 0]: 0, X[2, 0]: 0})
    vXX_i = p2_cross(X_i, e0, ES_i)
    assert vXX_i[1, 0] == 2 * X[1, 4] * s13 and vXX_i[2, 0] == 2 * X[2, 4] * s13
    X_i2 = X_i.subs({X[1, 4]: 0, X[2, 4]: 0})
    vXX_i2 = p2_cross(X_i2, e0, ES_i)
    assert sp.expand(vXX_i2[0, 0] - (-X[1, 3] * s22 - X[2, 3] * (s23 + w1))) == 0
    vXB4_i = p2_cross(X_i2, e4, ES_i, B4, e0)
    r3_b4 = vXB4_i[3, 0].subs(s13, 0)
    r4_b4 = sp.expand(vXB4_i[4, 0].subs(s13, 0) - vXX_i2[0, 0])
    assert sp.expand(B4[1, 0] * r3_b4 + B4[2, 0] * r4_b4) == (
        B4[1, 0] ** 2 * s22 + 2 * B4[1, 0] * B4[2, 0] * s23 + B4[2, 0] ** 2 * s33
    )
    vXB3_i = p2_cross(X_i2, e3, ES_i, B3, e0)
    r3_b3 = sp.expand(vXB3_i[3, 0].subs(s13, 0) - vXX_i2[0, 0])
    r4_b3 = vXB3_i[4, 0].subs(s13, 0)
    u3 = B3[1, 0] + X[1, 3]
    v3 = B3[2, 0] + X[2, 3]
    assert sp.expand(u3 * r3_b3 + v3 * r4_b3) == sp.expand(u3 ** 2 * s22 + 2 * u3 * v3 * s23 + v3 ** 2 * s33)

    # --- (5a-1A) Case (ii): l_rel = s22 + c12*s12 + c13*s13, w1 = s23 + w12*s12 + w13*s13 ---
    c12, c13, w12, w13, q3, q4 = sp.symbols("c12 c13 w12 w13 q3 q4")
    x2 = sp.Symbol("x2")
    ES_ii = sp.zeros(5, 5)
    ES_ii[3, 0] = 2 * s12; ES_ii[3, 1] = -c12 * s12 - c13 * s13; ES_ii[3, 2] = 2 * s23 + w12 * s12 + w13 * s13
    ES_ii[4, 0] = 2 * s13; ES_ii[4, 1] = -w12 * s12 - w13 * s13; ES_ii[4, 2] = s33

    # Verify all pure (s23, s33) & (s12, s13) zeros used in Case (ii):
    def get_m(vec, r, mon):
        return sp.Poly(vec[r, 0], s12, s13, s23, s33).coeff_monomial(mon)

    assert get_m(p2_cross(X, e0, ES_ii), 0, (0, 0, 1, 0)) == -2 * X[2, 3]
    assert get_m(p2_cross(X, e0, ES_ii), 0, (0, 0, 0, 1)) == -X[2, 4]
    assert get_m(p2_cross(X, e0, ES_ii), 4, (0, 0, 0, 1)) == X[2, 0]
    assert get_m(p2_cross(Y, e1, ES_ii), 1, (0, 0, 1, 0)) == -2 * Y[2, 3]
    assert get_m(p2_cross(Y, e1, ES_ii), 1, (0, 0, 0, 1)) == -Y[2, 4]
    assert get_m(p2_cross(Y, e1, ES_ii), 4, (0, 0, 0, 1)) == Y[2, 1]
    assert get_m(p2_cross(X, e1, ES_ii, Y, e0), 4, (0, 0, 0, 1)) == X[2, 1] + Y[2, 0]
    for M, bm in [(B3, e3), (B4, e4)]:
        assert get_m(p2_cross(X, bm, ES_ii, M, e0), 0, (0, 0, 1, 0)) == -2 * M[2, 3]
        assert get_m(p2_cross(X, bm, ES_ii, M, e0), 0, (0, 0, 0, 1)) == -M[2, 4]
        assert get_m(p2_cross(X, bm, ES_ii, M, e0), 3, (0, 0, 1, 0)).subs({X[2, 4]: 0}) == 2 * M[2, 0]
        assert get_m(p2_cross(Y, bm, ES_ii, M, e1), 3, (0, 0, 1, 0)).subs({Y[2, 4]: 0}) == 2 * M[2, 1]

    subs_z = {
        X[2, 0]: 0, X[2, 1]: -Y[2, 0], X[2, 3]: 0, X[2, 4]: 0,
        Y[2, 1]: 0, Y[2, 3]: 0, Y[2, 4]: 0,
        B3[2, 0]: 0, B3[2, 1]: 0, B3[2, 3]: 0, B3[2, 4]: 0,
        B4[2, 0]: 0, B4[2, 1]: 0, B4[2, 3]: 0, B4[2, 4]: 0,
    }
    assert get_m(p2_cross(X.subs(subs_z), e0, ES_ii), 1, (1, 0, 0, 0)) == 2 * X[1, 3]
    assert get_m(p2_cross(X.subs(subs_z), e0, ES_ii), 1, (0, 1, 0, 0)) == 2 * X[1, 4]
    assert get_m(p2_cross(Y.subs(subs_z), e1, ES_ii), 1, (1, 0, 0, 0)) == -2 * Y[0, 3]
    assert get_m(p2_cross(Y.subs(subs_z), e1, ES_ii), 1, (0, 1, 0, 0)) == -2 * Y[0, 4]
    for M, bm in [(B3, e3), (B4, e4)]:
        assert get_m(p2_cross(X.subs(subs_z), bm, ES_ii, M.subs(subs_z), e0), 1, (1, 0, 0, 0)) == 2 * M[1, 3]
        assert get_m(p2_cross(X.subs(subs_z), bm, ES_ii, M.subs(subs_z), e0), 1, (0, 1, 0, 0)) == 2 * M[1, 4]
        assert get_m(p2_cross(Y.subs(subs_z), bm, ES_ii, M.subs(subs_z), e1), 1, (1, 0, 0, 0)) == -2 * M[0, 3]
        assert get_m(p2_cross(Y.subs(subs_z), bm, ES_ii, M.subs(subs_z), e1), 1, (0, 1, 0, 0)) == -2 * M[0, 4]

    subs_z2 = {**subs_z,
        X[1, 3]: 0, X[1, 4]: 0, Y[0, 3]: 0, Y[0, 4]: 0,
        B3[1, 3]: 0, B3[1, 4]: 0, B3[0, 3]: 0, B3[0, 4]: 0,
        B4[1, 3]: 0, B4[1, 4]: 0, B4[0, 3]: 0, B4[0, 4]: 0,
    }
    x1, x2, b3, b4 = sp.symbols("x1 x2 b3 b4")
    bv = sp.Matrix([x1, x2, 0, b3, b4])
    cv = sp.Matrix([k01 * x2, -k01 * x1 - b3, -k02 * x1 - k12 * x2 - b4, x2, 0])
    Ev = (x1 * X + x2 * Y + b3 * B3 + b4 * B4).subs(subs_z2)
    tgt = x1 ** 2 * (p3 * b3 + p4 * b4) + x2 ** 2 * (q3 * b3 + q4 * b4)
    pq = sp.Poly(sp.expand((cv.T * Ev * bv)[0, 0] - tgt), x1, x2, b3, b4)
    assert pq.coeff_monomial((1, 0, 2, 0)) == -B3[1, 0]
    assert pq.coeff_monomial((1, 0, 1, 1)) == -B4[1, 0]
    assert pq.coeff_monomial((2, 0, 0, 1)).subs(B4[1, 0], 0) == -p4
    assert pq.coeff_monomial((2, 0, 1, 0)).subs(B3[1, 0], 0) == -X[1, 0] - p3
    assert pq.coeff_monomial((3, 0, 0, 0)) == -X[1, 0] * k01
    assert pq.coeff_monomial((2, 1, 0, 0)).subs(k01, 0) == X[3, 0]
    assert pq.coeff_monomial((1, 1, 0, 1)).subs(k01, 0) == B4[3, 0] + X[3, 4]
    assert pq.coeff_monomial((0, 1, 0, 2)) == B4[3, 4]
    assert pq.coeff_monomial((0, 2, 0, 1)).subs(k01, 0) == B4[3, 1] + Y[3, 4] - q4

    # [x2*x3*S'] and [x1*x3*S'] at s33 give Y34 = 0 and X34 = 0:
    assert get_m(p2_cross(Y.subs(subs_z2), e2, ES_ii, Z, e1), 3, (0, 0, 0, 1)) == Y[3, 4]
    assert get_m(p2_cross(X.subs(subs_z2), e2, ES_ii, Z, e0), 3, (0, 0, 0, 1)) == X[3, 4]

    # Finally Row 3 of P2(x1*X + b4*B4)*(x1*e0 + b4*e4) at x1^2*b4 collapses to B4[3,1]*X[1,0] = 0:
    subs_fin = {**subs_z2,
        B4[1, 0]: 0, B4[3, 4]: 0, X[3, 0]: 0, X[3, 4]: 0, B4[3, 0]: 0,
    }
    Exb = (x1 * X + b4 * B4).subs(subs_fin)
    tr_xb = sp.trace(Exb)
    c2_xb = c2_of(Exb)
    p2_r3 = sp.expand(((Exb * Exb - tr_xb * Exb) * (x1 * e0 + b4 * e4) + c2_xb * (x1 * e0 + b4 * e4))[3, 0])
    assert sp.Poly(p2_r3, x1, b4).coeff_monomial((2, 1)) == B4[3, 1] * X[1, 0]


if __name__ == "__main__":
    verify_upper_bounds_and_corollary()
    verify_lemma1_adjugate_identity()
    verify_lemma2_stabilizer_shift()
    verify_lemma5_ruling_conjugations()
    verify_prop6_case_A()
    verify_prop7_case_B()
    verify_prop8_case_4a()
    verify_prop9_case_4b()
    verify_prop10_case_5a()
    print("PASS: all exact symbolic identities for dc(Q_{3,0}) = 7 and 7 <= dc(Q_{3,1}) <= 8 verified")
