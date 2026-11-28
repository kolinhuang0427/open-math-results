#!/usr/bin/env python3
"""Independent exact verifier for targets/sheshadri-2611.03554-open/.

Written directly from arXiv:2611.03554v1 (main.tex, construction_guide.tex,
forbidden_value.tex, factoriality.tex, kernel_degree.tex) and PROOF.md
without reading verify.py.
Uses zero floating-point arithmetic (pure int, sp.Rational, and SymPy over QQ/ZZ).
"""

import ast
import pathlib
import re
import sympy as sp

ROOT = pathlib.Path(__file__).resolve().parents[3]
SRC_DIR = ROOT / "tools/.arxiv_cache/eprint/2611.03554v1"
TARGET_MD = ROOT / "targets/sheshadri-2611.03554-open/TARGET.md"
PROOF_MD = ROOT / "targets/sheshadri-2611.03554-open/PROOF.md"


# ---------------------------------------------------------------------------
# 1. Primary Source & Compiled Numbering Verification
# ---------------------------------------------------------------------------

def check_primary_source() -> None:
    target = TARGET_MD.read_text()
    proof = PROOF_MD.read_text()

    assert "n+2\\le\\dc(Q_{3,n-3})\\le n+4." in target
    assert "the values $5$, $6$, and $7$." in target
    assert "\\operatorname{dc}(Q_{3,0}) = 7" in proof

    if not SRC_DIR.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return

    main_tex = SRC_DIR.joinpath("main.tex").read_text()
    forb_tex = SRC_DIR.joinpath("forbidden_value.tex").read_text()

    # Verify verbatim quotes in TARGET.md
    q_main = (
        "\\section{Open questions}\\label{sec:questions}\n\n"
        "The exact complexities of the forms in Theorem~\\ref{thm:intro-gap}\n"
        "remain undetermined. Even the padded odd-skew family with starting\n"
        "size three leaves the interval\n"
        "\\[\n"
        " n+2\\le\\dc(Q_{3,n-3})\\le n+4.\n"
        "\\]"
    )
    assert q_main in main_tex
    q_forb = (
        "The factoriality argument in Section~\\ref{sec:factorial} strengthens\n"
        "this conclusion: every representation has corank one at \\emph{every}\n"
        "zero, and its cokernel is globally free of rank one. The exact\n"
        "complexity of $Q_{3,0}$ remains undetermined; the bounds above leave\n"
        "the values $5$, $6$, and $7$."
    )
    assert q_forb in forb_tex

    # Check compiled section & proposition numbering by expanding \input
    def expand(fn: str) -> str:
        txt = SRC_DIR.joinpath(fn).read_text()
        return re.sub(r"\\input\{([^}]+)\}", lambda m: expand(m.group(1) + ".tex"), txt)

    full = expand("main.tex")
    sec = 0
    thm = 0
    sec_labels: dict[str, int] = {}
    thm_labels: dict[str, str] = {}
    for line in full.splitlines():
        m = re.match(r"\s*\\section(\*?)\{([^}]*)\}(?:\s*\\label\{([^}]*)\})?", line)
        if m and not m.group(1):
            sec += 1
            thm = 0
            if m.group(3):
                sec_labels[m.group(3)] = sec
        m_lab = re.match(r"\s*\\label\{([^}]*)\}", line)
        if m_lab and m_lab.group(1).startswith("sec:"):
            sec_labels[m_lab.group(1)] = sec
        m2 = re.match(
            r"\s*\\begin\{(theorem|lemma|proposition|corollary|definition)\}(?:\[[^\]]*\])?(?:\s*\\label\{([^}]*)\})?",
            line,
        )
        if m2:
            thm += 1
            if m2.group(2):
                thm_labels[m2.group(2)] = f"{sec}.{thm}"

    assert sec_labels["sec:dc"] == 7
    assert sec_labels["sec:questions"] == 20
    assert thm_labels["prop:cubic-regularity"] == "7.3"
    assert thm_labels["thm:degree"] == "4.1"
    assert thm_labels["thm:universal-form"] == "5.1"
    assert thm_labels["cor:odd-regularity"] == "5.3"
    print("[PASS] Primary source arXiv:2611.03554v1 quotes & compiled numbering (Sec 7, Prop 7.3, Sec 20) verified.")


# ---------------------------------------------------------------------------
# 2. Section 1, Corollary 2, Lemma 1, Lemma 2, Lemma 5 Algebraic Identities
# ---------------------------------------------------------------------------

def sym3(s11, s22, s33, s12, s13, s23):
    return sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])


def c_poly_coeffs(A: sp.Matrix) -> list:
    """Return [c0, c1, c2, c3, c4, c5] for det(I_5 + t*A) = sum c_k t^k via Faddeev traces."""
    t1 = A.trace()
    A2 = A * A
    t2 = A2.trace()
    A3 = A2 * A
    t3 = A3.trace()
    A4 = A3 * A
    t4 = A4.trace()
    A5 = A4 * A
    t5 = A5.trace()
    c0 = sp.Integer(1)
    c1 = t1
    c2 = sp.Rational(1, 2) * (c1 * t1 - t2)
    c3 = sp.Rational(1, 3) * (c2 * t1 - c1 * t2 + t3)
    c4 = sp.Rational(1, 4) * (c3 * t1 - c2 * t2 + c1 * t3 - t4)
    c5 = sp.Rational(1, 5) * (c4 * t1 - c3 * t2 + c2 * t3 - c1 * t4 + t5)
    return [c0, c1, c2, c3, c4, c5]


def P2_mat(A: sp.Matrix) -> sp.Matrix:
    c1 = A.trace()
    c2 = sp.Rational(1, 2) * (c1**2 - (A * A).trace())
    return A * A - c1 * A + c2 * sp.eye(A.rows)


def check_core_identities() -> None:
    x1, x2, x3 = sp.symbols("x1 x2 x3")
    s11, s22, s33, s12, s13, s23 = sp.symbols("s11 s22 s33 s12 s13 s23")
    x = sp.Matrix([x1, x2, x3])
    S = sym3(s11, s22, s33, s12, s13, s23)
    Q30 = sp.expand((x.T * S * x)[0, 0])

    # Section 1.1: M_7 upper bound
    M7 = sp.Matrix.vstack(
        sp.Matrix.hstack(sp.zeros(1, 1), x.T, sp.zeros(1, 3)),
        sp.Matrix.hstack(sp.zeros(3, 1), sp.eye(3), S),
        sp.Matrix.hstack(x, sp.zeros(3, 3), sp.eye(3)),
    )
    assert sp.expand(M7.det() - Q30) == 0

    # Corollary 2: M_8 upper bound for Q_{3,1} and z=1, u=v=0 specialization
    u1, u2, u3, v1, v2, v3, z_s = sp.symbols("u1 u2 u3 v1 v2 v3 z_s")
    u_vec = sp.Matrix([u1, u2, u3])
    v_vec = sp.Matrix([v1, v2, v3])
    M8 = sp.Matrix.vstack(
        sp.Matrix.hstack(sp.zeros(1, 1), x.T, sp.zeros(1, 3), sp.zeros(1, 1)),
        sp.Matrix.hstack(sp.zeros(3, 1), sp.eye(3), S, u_vec),
        sp.Matrix.hstack(x, sp.zeros(3, 3), sp.eye(3), sp.zeros(3, 1)),
        sp.Matrix.hstack(sp.zeros(1, 1), sp.zeros(1, 3), v_vec.T, sp.Matrix([[z_s]])),
    )
    Q31 = sp.expand(z_s * Q30 - (x.T * u_vec)[0, 0] * (v_vec.T * x)[0, 0])
    assert sp.expand(M8.det() - Q31) == 0
    assert sp.expand(Q31.subs({u1: 0, u2: 0, u3: 0, v1: 0, v2: 0, v3: 0, z_s: 1}) - Q30) == 0

    # Lemma 1: adj(I_5 + E) Cayley-Hamilton identity under c3 = c4 = c5 = 0
    # Test on explicit rank-2/nilpotent/tr-only 5x5 matrices and symbolically on E = matrix(5,5)
    E_syms = sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"e_{i}_{j}"))
    c_list = c_poly_coeffs(E_syms)
    c1_E, c2_E = c_list[1], c_list[2]
    P2_E = P2_mat(E_syms)
    approx_adj = sp.eye(5) + (c1_E * sp.eye(5) - E_syms) + P2_E - E_syms * P2_E + (E_syms * E_syms) * P2_E
    lhs = sp.expand((sp.eye(5) + E_syms) * approx_adj)
    # Exact remainder is (1 + c1 + c2)*I_5 + E^3 * P2(E) = det(I+E)I_5 + c3*... wait:
    # Exact identity: (I + E)*(...) = (1 + c1 + c2)*I_5 + (E^5 - c1*E^4 + c2*E^3)
    rem = sp.expand((1 + c1_E + c2_E) * sp.eye(5) + E_syms**3 * P2_E)
    assert lhs == rem

    # Lemma 2 (t = 2): Stab(Q30) shift x^T Delta(x) x == 0
    al, be = sp.symbols("al be")
    Delta = sp.Matrix([[-2 * al * x2, al * x1 + be * x2, 0], [al * x1 + be * x2, -2 * be * x1, 0], [0, 0, 0]])
    assert sp.expand((x.T * Delta * x)[0, 0]) == 0

    # Lemma 5(c): Ruling 1 and Ruling 2 conjugations onto F_3 and P * F_3^T * P
    lam, b_p, a_p, v_p, beta_p, apd = sp.symbols("lam b_p a_p v_p beta_p apd")
    # F_3 matrix in PROOF.md L151
    F3_mat = sp.Matrix([
        [0, beta_p, 0, a_p, b_p],
        [0, 0, 0, 0, a_p],
        [0, 0, 0, 0, v_p],
        [0, 0, 0, 0, -beta_p],
        [0, 0, 0, 0, 0],
    ])
    assert F3_mat * F3_mat == sp.zeros(5, 5)
    # Ruling 1: u = -lam*beta, d = a + lam*v, where B11=[[0,beta],[0,0]], B12=[[u],[0]], B23=[0,v], B13=[[a,b],[0,d]], B33=-B11
    u_r1 = -lam * beta_p
    d_r1 = a_p + lam * v_p
    R1 = sp.Matrix([
        [0, beta_p, u_r1, a_p, b_p],
        [0, 0, 0, 0, d_r1],
        [0, 0, 0, 0, v_p],
        [0, 0, 0, 0, -beta_p],
        [0, 0, 0, 0, 0],
    ])
    G_r1 = sp.eye(5) - lam * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (1, 2) else 0)
    assert sp.expand(G_r1 * R1 * G_r1.inv() - F3_mat) == sp.zeros(5, 5)

    # Ruling 2: v = -lam*beta, d = a + lam*u
    v_r2 = -lam * beta_p
    d_r2 = a_p + lam * u_r1 * 0  # use fresh u_p
    u_p = sp.symbols("u_p")
    d_r2 = a_p + lam * u_p
    R2 = sp.Matrix([
        [0, beta_p, u_p, a_p, b_p],
        [0, 0, 0, 0, d_r2],
        [0, 0, 0, 0, v_r2],
        [0, 0, 0, 0, -beta_p],
        [0, 0, 0, 0, 0],
    ])
    H_r2 = sp.eye(5) - lam * sp.Matrix(5, 5, lambda i, j: 1 if (i, j) == (2, 3) else 0)
    P_rev = sp.Matrix(5, 5, lambda i, j: 1 if i + j == 4 else 0)
    conj_r2 = sp.expand(P_rev * H_r2 * R2 * H_r2.inv() * P_rev)
    # Check conj_r2 lies in F_3^T: specifically equals F3_mat.T at (beta_p -> -beta_p, a_p -> a_p+lam*u_p? Let's check exact parameters!)
    F3_T_check = F3_mat.T.subs({beta_p: -beta_p, a_p: a_p, v_p: u_p, b_p: b_p})
    # Actually check conj_r2 has ONLY entries matching F3_mat.T pattern:
    assert conj_r2 == sp.Matrix([
        [0, 0, 0, 0, 0],
        [-beta_p, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [d_r2, 0, 0, 0, 0],
        [b_p, d_r2, u_p, beta_p, 0],
    ])

    print("[PASS] Section 1.1, Corollary 2, Lemma 1, Lemma 2, and Lemma 5 identities verified.")


# ---------------------------------------------------------------------------
# 3. Propositions 6–10: Independent Symbolic Verification of All Five Branches
# ---------------------------------------------------------------------------

def poly_coeffs_dict(expr, vars_list: list) -> dict:
    p = sp.Poly(sp.expand(expr), *vars_list, domain=sp.QQ)
    return p.as_dict()


def extract_all_zero_equations(mat_or_expr, elim_vars: list) -> list:
    """Given a Matrix or expr that must vanish identically in elim_vars, extract all scalar coefficients."""
    eqs = []
    items = list(mat_or_expr) if isinstance(mat_or_expr, sp.MatrixBase) else [mat_or_expr]
    for item in items:
        ex = sp.expand(item)
        if ex == 0:
            continue
        p = sp.Poly(ex, *elim_vars)
        eqs.extend(p.coeffs())
    return eqs


def check_prop_6_case_a() -> None:
    s11, s22, s33, s12, s13, s23 = sp.symbols("s11 s22 s33 s12 s13 s23")
    w1, w2, w3 = sp.symbols("w1 w2 w3")
    S = sym3(s11, s22, s33, s12, s13, s23)
    W = sp.Matrix([[0, w3, -w2], [-w3, 0, w1], [w2, -w1, 0]])
    w_vec = sp.Matrix([w1, w2, w3])
    assert sp.expand((S + W).det() - (S.det() + (w_vec.T * S * w_vec)[0, 0])) == 0
    diag_det = sp.expand((sym3(s11, s22, s33, 0, 0, 0) + W).det())
    assert diag_det == sp.expand(s11 * s22 * s33 + s11 * w1**2 + s22 * w2**2 + s33 * w3**2)


def check_prop_7_case_b() -> None:
    x1, x2, x3, s11, s12, s13, s22, s23, s33 = sp.symbols("x1 x2 x3 s11 s12 s13 s22 s23 s33")
    delta = sp.Matrix([x2, x3, s11])
    # Symbolic verification of Subcase B-II bilinear cross-terms & Subcase B-I Type 1 and Type 2
    # General linear matrices on W (w = (s22, s23, s33)) and X, P, Q:
    # Check Type 1 (common column u = (u0, u1, u2)^T) and Type 2 (common row v0 = (0, 1, 0)^T)
    a1, a2, a3, p12, p13 = sp.symbols("a1 a2 a3 p12 p13")
    u0, u1, u2 = sp.symbols("u0 u1 u2")
    wR33, wR34, wR43, wT33, wT34, wT43 = sp.symbols("wR33 wR34 wR43 wT33 wT34 wT43")

    # Helper: create generic 5x5 matrix with prefix name
    def gen5(pref: str) -> sp.Matrix:
        return sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"{pref}_{i}_{j}"))

    # Subcase B-II: row 3 of E0(z0) is (2*s12, 2*s13, x1, e33, e34)
    # Evaluate row 3 of (M * EW + EW * M - tr(M)*EW - tW*M)[:, 0:3]
    EW = gen5("EW")
    for j in range(3):
        EW[3, j] = 0
    EW[4, 0], EW[4, 1], EW[4, 2] = sp.symbols("r5_0 r5_1 r5_2")
    g_w = EW[3, 4]
    h_w = sp.trace(EW) - EW[3, 3]
    # For M in {P, Q, X}: M[3, 0:3] = (2,0,0), (0,2,0), (0,0,1)
    for name, row3_M in [("P", [2, 0, 0]), ("Q", [0, 2, 0]), ("X", [0, 0, 1])]:
        M = gen5(name)
        for j in range(3):
            M[3, j] = row3_M[j]
        cross = sp.expand((M * EW + EW * M - sp.trace(M) * EW - sp.trace(EW) * M)[3, 0:3])
        # Verify exact formulas L197-199!
        if name == "P":
            # 2*EW[0, 0:3] + g_w*M[4, 0:3] + M[3,4]*EW[4, 0:3] - 2*h_w*e0^T == 0
            expected = sp.Matrix([[2 * EW[0, 0] + g_w * M[4, 0] + M[3, 4] * EW[4, 0] - 2 * h_w,
                                   2 * EW[0, 1] + g_w * M[4, 1] + M[3, 4] * EW[4, 1],
                                   2 * EW[0, 2] + g_w * M[4, 2] + M[3, 4] * EW[4, 2]]])
            assert sp.expand(cross - expected) == sp.zeros(1, 3)
        elif name == "Q":
            expected = sp.Matrix([[2 * EW[1, 0] + g_w * M[4, 0] + M[3, 4] * EW[4, 0],
                                   2 * EW[1, 1] + g_w * M[4, 1] + M[3, 4] * EW[4, 1] - 2 * h_w,
                                   2 * EW[1, 2] + g_w * M[4, 2] + M[3, 4] * EW[4, 2]]])
            assert sp.expand(cross - expected) == sp.zeros(1, 3)
        else:
            expected = sp.Matrix([[EW[2, 0] + g_w * M[4, 0] + M[3, 4] * EW[4, 0],
                                   EW[2, 1] + g_w * M[4, 1] + M[3, 4] * EW[4, 1],
                                   EW[2, 2] + g_w * M[4, 2] + M[3, 4] * EW[4, 2] - h_w]])
            assert sp.expand(cross - expected) == sp.zeros(1, 3)

    # Subcase B-I Type 1: verify cross-term equations L214-216 directly
    # Build E0 = x1*X + s12*P + s13*Q + s23*R + s33*T with c50 = p12*s12 + p13*s13 (since s22=0 on W0)
    # Actually on ZB: E0[4, 0:3] = x1*(a1, a2, a3), E0[3, 0:3] = (2*s12, 2*s13, x1) - (p12*s12+p13*s13)*(a1,a2,a3)
    X_m, P_m, Q_m = gen5("X"), gen5("P"), gen5("Q")
    for M, d_s12, d_s13, d_x1 in [(X_m, 0, 0, 1), (P_m, 1, 0, 0), (Q_m, 0, 1, 0)]:
        c5_M = p12 * d_s12 + p13 * d_s13
        M[4, 0], M[4, 1], M[4, 2] = d_x1 * a1, d_x1 * a2, d_x1 * a3
        M[3, 0] = 2 * d_s12 - c5_M * a1
        M[3, 1] = 2 * d_s13 - c5_M * a2
        M[3, 2] = d_x1 - c5_M * a3

    # Build EW0 = s23*R + s33*T for Type 1
    R1 = sp.zeros(5, 5)
    T1 = sp.zeros(5, 5)
    R1[0, 0], R1[1, 0], R1[2, 0] = 2 * u0, 2 * u1, 2 * u2
    T1[0, 1], T1[1, 1], T1[2, 1] = u0, u1, u2
    # Fill top-right 3x2 blocks symbolically (unused by row 3 of cross[:, 0:3]? Wait: M[3, 3:5] multiplies EW0[3:5, 0:3]=0, and EW0[3, 0:3]=0, wait EW0[3, 3:5] multiplies M[3:5, 0:3]!)
    R1[3, 3], R1[3, 4], R1[4, 3], R1[4, 4] = wR33, wR34, wR43, -wR33
    T1[3, 3], T1[3, 4], T1[4, 3], T1[4, 4] = wT33, wT34, wT43, -wT33
    EW1 = s23 * R1 + s33 * T1
    t_EW1 = 2 * u0 * s23 + u1 * s33  # tr(EW1) since tr(D) = 0

    def row3_cross(M, EW, tr_ew):
        return sp.expand((M * EW + EW * M - sp.trace(M) * EW - tr_ew * M)[3, 0:3])

    cX = row3_cross(X_m, EW1, t_EW1)
    cP = row3_cross(P_m, EW1, t_EW1)
    cQ = row3_cross(Q_m, EW1, t_EW1)
    assert sp.Poly(cX[0, 0], s23, s33).coeff_monomial((1, 0)) == a1 * wR34 + 2 * u2
    assert sp.Poly(cX[0, 0], s23, s33).coeff_monomial((0, 1)) == a1 * wT34
    assert sp.Poly(cX[0, 1], s23, s33).coeff_monomial((1, 0)) == a2 * wR34
    assert sp.Poly(cX[0, 1], s23, s33).coeff_monomial((0, 1)) == a2 * wT34 + u2
    # After u2 = 0:
    cX0 = cX.subs(u2, 0)
    assert sp.expand(sp.Poly(cX0[0, 2], s23, s33).coeff_monomial((1, 0)) - (a3 * wR34 - 2 * u0 + wR33)) == 0
    assert sp.expand(sp.Poly(cX0[0, 2], s23, s33).coeff_monomial((0, 1)) - (a3 * wT34 - u1 + wT33)) == 0
    assert sp.expand(sp.Poly(cP.subs(u2, 0)[0, 1], s23, s33).coeff_monomial((0, 1)) - ((2 - a1 * p12) * u0 - a2 * p12 * wT33)) == 0
    assert sp.expand(sp.Poly(cQ.subs(u2, 0)[0, 0], s23, s33).coeff_monomial((1, 0)) - (-a1 * p13 * wR33 + (4 - 2 * a2 * p13) * u1)) == 0

    # Subcase B-I Type 2: A(w) = (-s33, 2*s23, m1*s23 + m2*s33)^T * (0, 1, 0)
    m1, m2 = sp.symbols("m1 m2")
    R2 = sp.zeros(5, 5)
    T2 = sp.zeros(5, 5)
    R2[1, 1], R2[2, 1] = 2, m1
    T2[0, 1], T2[2, 1] = -1, m2
    R2[3, 3], R2[3, 4], R2[4, 3], R2[4, 4] = wR33, wR34, wR43, -wR33
    T2[3, 3], T2[3, 4], T2[4, 3], T2[4, 4] = wT33, wT34, wT43, -wT33
    EW2 = s23 * R2 + s33 * T2
    t_EW2 = 2 * s23
    cX2 = row3_cross(X_m, EW2, t_EW2)
    cP2 = row3_cross(P_m, EW2, t_EW2)
    cQ2 = row3_cross(Q_m, EW2, t_EW2)
    assert sp.expand(sp.Poly(cP2[0, 1], s23, s33).coeff_monomial((0, 1)) - (p12 * (a1 - a2 * wT33 - a3 * m2) - 2)) == 0
    assert sp.expand(sp.Poly(cP2[0, 2], s23, s33).coeff_monomial((0, 1)) - (-a3 * p12 * wT33)) == 0
    assert sp.expand(sp.Poly(cX2[0, 2], s23, s33).coeff_monomial((0, 1)) - (a3 * wT34 + wT33)) == 0
    # Substitute wT33 = 0, then p13 = 0, then wR33 = 0, then wR34 = 0:
    assert sp.expand(sp.Poly(cQ2[0, 1], s23, s33).coeff_monomial((0, 1)).subs(wT33, 0) - p13 * (a1 - a3 * m2)) == 0
    assert sp.expand(sp.Poly(cQ2[0, 1], s23, s33).coeff_monomial((1, 0)).subs(p13, 0) - 2 * wR33) == 0
    assert sp.expand(sp.Poly(cP2[0, 0], s23, s33).coeff_monomial((1, 0)).subs(wR33, 0) - (2 * a1 * p12 - 4)) == 0
    assert sp.expand(sp.Poly(cX2[0, 0], s23, s33).coeff_monomial((1, 0)) - a1 * wR34) == 0
    assert sp.expand(sp.Poly(cX2[0, 2], s23, s33).coeff_monomial((1, 0)) - (a3 * wR34 + wR33 - 2)) == 0

    print("[PASS] Propositions 6 & 7 (Cases A & B) symbolic checks verified.")


def check_prop_8_case_4a() -> None:
    x1, x2, x3, s11, s12, s13, s22, s23, s33 = sp.symbols("x1 x2 x3 s11 s12 s13 s22 s23 s33")
    w1, k01, k02, k03, k12, k13, k23 = sp.symbols("w1 k01 k02 k03 k12 k13 k23")
    al, be, tau = sp.symbols("al be tau")

    # Subcase (4a-ii) L242-246
    K4 = sp.Matrix([[0, 0, k02, k03], [0, 0, k12, -be * k12], [-k02, -k12, 0, k23], [-k03, be * k12, -k23, 0]])
    v1 = sp.Matrix([0, 1, 0, -al])
    v2 = sp.Matrix([0, 0, 1, -be])
    e0 = sp.Matrix([1, 0, 0, 0])
    e3 = sp.Matrix([0, 0, 0, 1])
    P0 = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 0]])
    x_vec = sp.Matrix([x1, x2, x3])
    for M_a, expected_poly in [
        (e0 * v1.T, k03 * x2 - al * k02 * x3),
        (e0 * v2.T, (k03 - be * k02) * x3),
    ]:
        expr = sp.expand(((K4 * e3).T * M_a * (P0 * x_vec) + (K4 * P0 * x_vec).T * M_a * e3)[0, 0])
        assert sp.expand(expr - expected_poly) == 0

    # Subcase (4a-i) Form 1 (L255-260)
    c_f1 = sp.Matrix([
        k01 * x2 + k02 * x3,
        -k01 * x1 + k12 * x3 - s11,
        -k02 * x1 - k12 * x2,
        x2,
        x3,
    ])
    b_f1 = sp.Matrix([x1, x2, x3, s11, 0])
    assert sp.expand((b_f1.T * c_f1)[0, 0]) == 0
    X = sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"X_{i}_{j}"))
    S11 = sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"S11_{i}_{j}"))
    ES = sp.zeros(5, 5)
    ES[3, 0], ES[3, 1], ES[3, 2] = 2 * s12, s22, s23 + w1
    ES[4, 0], ES[4, 1], ES[4, 2] = 2 * s13, s23 - w1, s33
    E_tot = x1 * X + s11 * S11 + ES
    p2b = sp.expand(P2_mat(E_tot) * b_f1)
    # Extract [x1^2 * S'] in rows 1, 2
    for row in (1, 2):
        # coeff of x1^2 in p2b[row, 0] restricted to (s12, s13, s22, s23, s33)
        c_x12 = sp.Poly(p2b[row, 0], x1, x2, x3, s11).coeff_monomial((2, 0, 0, 0))
        assert sp.Poly(c_x12, s12, s13, s22, s23, s33).coeff_monomial((1, 0, 0, 0, 0)) == 2 * X[row, 3]
        assert sp.Poly(c_x12, s12, s13, s22, s23, s33).coeff_monomial((0, 1, 0, 0, 0)) == 2 * X[row, 4]
    # Zero out X13, X14, X23, X24
    sub_x = {X[1, 3]: 0, X[1, 4]: 0, X[2, 3]: 0, X[2, 4]: 0}
    p2b_sub = p2b.subs(sub_x)
    # [x1^2 * S'] in rows 3, 4 mod (s12, s13)
    for row, exp_expr in [
        (3, X[1, 0] * s22 + X[2, 0] * (s23 + w1)),
        (4, X[1, 0] * (s23 - w1) + X[2, 0] * s33),
    ]:
        c_x12 = sp.Poly(p2b_sub[row, 0], x1, x2, x3, s11).coeff_monomial((2, 0, 0, 0)).subs({s12: 0, s13: 0})
        assert sp.expand(c_x12 - exp_expr) == 0
    # Set X10 = X20 = 0
    sub_x.update({X[1, 0]: 0, X[2, 0]: 0})
    p2b_sub2 = p2b.subs(sub_x)
    for row, exp_expr in [
        (3, S11[1, 0] * s22 + S11[2, 0] * (s23 + w1)),
        (4, S11[1, 0] * (s23 - w1) + S11[2, 0] * s33),
    ]:
        c_x1s11 = sp.Poly(p2b_sub2[row, 0], x1, x2, x3, s11).coeff_monomial((1, 0, 0, 1)).subs({s12: 0, s13: 0})
        assert sp.expand(c_x1s11 - exp_expr) == 0
    sub_x.update({S11[1, 0]: 0, S11[2, 0]: 0})
    # Check x1^2 s11 in (II) vanishes!
    ii_f1 = sp.expand((c_f1.T * E_tot.subs(sub_x) * b_f1)[0, 0].subs({x2: 0, x3: 0, s12: 0, s13: 0, s22: 0, s23: 0, s33: 0}))
    assert sp.Poly(ii_f1, x1, s11).coeff_monomial((2, 1)) == 0

    # Subcase (4a-i) Form 2 (L262-270)
    g2, g3 = sp.symbols("g2 g3")
    c_f2 = sp.Matrix([
        x2,
        -x1 + k12 * x3,
        -k12 * x2 - s11,
        x3,
        x1 + g2 * x2 + g3 * x3,
    ])
    assert sp.expand((b_f1.T * c_f2)[0, 0]) == 0
    Y = sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"Y_{i}_{j}"))
    Z = sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"Z_{i}_{j}"))
    ES2 = sp.zeros(5, 5)
    ES2[4, 1], ES2[4, 2] = 2 * s12, 2 * s13
    ES2[0, 1], ES2[0, 2] = s22 - 2 * g2 * s12, s23 + w1 - 2 * g2 * s13
    ES2[3, 1], ES2[3, 2] = s23 - w1 - 2 * g3 * s12, s33 - 2 * g3 * s13
    E_tot2 = x1 * X + x2 * Y + x3 * Z + s11 * S11 + ES2
    p2b2 = sp.expand(P2_mat(E_tot2) * b_f1)
    ii_f2 = sp.expand((c_f2.T * E_tot2 * b_f1)[0, 0])
    # Extract [x1^2 S'] in row 4 -> X10 = X20 = 0
    r4_x12 = sp.Poly(p2b2[4, 0], x1, x2, x3, s11).coeff_monomial((2, 0, 0, 0))
    assert sp.Poly(r4_x12, s12, s13).coeff_monomial((1, 0)) == 2 * X[1, 0]
    assert sp.Poly(r4_x12, s12, s13).coeff_monomial((0, 1)) == 2 * X[2, 0]
    # [x1^3] in (II) -> X40 = 0
    assert sp.Poly(ii_f2, x1, x2, x3, s11).coeff_monomial((3, 0, 0, 0)) == X[4, 0] - X[1, 0]
    sub2 = {X[1, 0]: 0, X[2, 0]: 0, X[4, 0]: 0}
    # [x1 s11 S'] in row 4
    r4_x1s11 = sp.Poly(p2b2[4, 0].subs(sub2), x1, x2, x3, s11).coeff_monomial((1, 0, 0, 1))
    assert sp.expand(sp.Poly(r4_x1s11, s12, s13).coeff_monomial((1, 0)) - 2 * (S11[1, 0] + X[1, 3])) == 0
    assert sp.expand(sp.Poly(r4_x1s11, s12, s13).coeff_monomial((0, 1)) - 2 * (S11[2, 0] + X[2, 3])) == 0
    sub2.update({S11[1, 0]: -X[1, 3], S11[2, 0]: -X[2, 3]})
    # [x1^2 s11] in (II) == 1
    assert sp.expand(sp.Poly(ii_f2.subs(sub2), x1, x2, x3, s11).coeff_monomial((2, 0, 0, 1)) - (S11[4, 0] + X[4, 3])) == 0
    # [x1 x3 S'] in row 4 at s33 -> X43 == 0
    r4_x1x3 = sp.Poly(p2b2[4, 0].subs(sub2), x1, x2, x3, s11).coeff_monomial((1, 0, 1, 0))
    assert sp.Poly(r4_x1x3, s12, s13, s22, s23, s33).coeff_monomial((0, 0, 0, 0, 1)) == X[4, 3]
    # [s11 x2 S'] and [s11 x3 S'] in row 4 mod (s12, s13)
    r4_s11x2 = sp.Poly(p2b2[4, 0].subs(sub2), x1, x2, x3, s11).coeff_monomial((0, 1, 0, 1)).subs({s12: 0, s13: 0})
    r4_s11x3 = sp.Poly(p2b2[4, 0].subs(sub2), x1, x2, x3, s11).coeff_monomial((0, 0, 1, 1)).subs({s12: 0, s13: 0})
    assert sp.expand(r4_s11x2 - (S11[4, 0] * s22 + S11[4, 3] * (s23 - w1))) == 0
    assert sp.expand(r4_s11x3 - (S11[4, 0] * (s23 + w1) + S11[4, 3] * s33)) == 0

    print("[PASS] Proposition 8 (Case (4a)) symbolic checks verified.")


def check_prop_9_case_4b() -> None:
    x1, x2, x3, s11, s12, s13, ell, s23, s33 = sp.symbols("x1 x2 x3 s11 s12 s13 ell s23 s33")
    a_c, b0, c0, uR3, uT3 = sp.symbols("a_c b0 c0 uR3 uT3")
    k12, k13, k23, g1, g2, g3, g4 = sp.symbols("k12 k13 k23 g1 g2 g3 g4")
    s22 = ell - a_c * x1 - b0 * s12 - c0 * s13
    Q30_sub = sp.expand(
        s11 * x1**2 + s22 * x2**2 + s33 * x3**2 + 2 * s12 * x1 * x2 + 2 * s13 * x1 * x3 + 2 * s23 * x2 * x3
    )
    b_4b = sp.Matrix([x2, x3, s11, ell, 0])
    c_4b = sp.Matrix([
        k12 * x3 + k13 * s11,
        -k12 * x2 + k23 * s11 - ell,
        -k13 * x2 - k23 * x3,
        x3,
        x1 + g1 * x2 + g2 * x3 + g3 * s11 + g4 * ell,
    ])
    assert sp.expand((b_4b.T * c_4b)[0, 0]) == 0

    # Subcase 4b-ii steps 1-5 (L297-304)
    def gen5(pref: str) -> sp.Matrix:
        return sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"{pref}_{i}_{j}"))

    X, P, Q, A, B = gen5("X"), gen5("P"), gen5("Q"), gen5("A"), gen5("B")
    R, T = gen5("R"), gen5("T")
    C_s11, D_x3 = gen5("C"), gen5("D")
    for M, dx1, ds12, ds13 in [(X, 1, 0, 0), (P, 0, 1, 0), (Q, 0, 0, 1), (R, 0, 0, 0), (T, 0, 0, 0)]:
        M[4, 0], M[4, 1], M[4, 2], M[4, 3] = 2 * ds12, 2 * ds13, dx1, 0
    # Step 1 (L297): On W = span(s23, s33), E0[0:3, 0:4] == 0, R[3,0:4]=(2,0,0,0), T[3,0:4]=(0,1,0,0),
    # and t(w) = d(w) == 0 on W (L294), so R[4,4] = T[4,4] = 0.
    R_step1 = R.copy()
    T_step1 = T.copy()
    for i in range(3):
        for j in range(4):
            R_step1[i, j] = 0
            T_step1[i, j] = 0
    R_step1[3, 0], R_step1[3, 1], R_step1[3, 2], R_step1[3, 3], R_step1[4, 4] = 2, 0, 0, 0, 0
    T_step1[3, 0], T_step1[3, 1], T_step1[3, 2], T_step1[3, 3], T_step1[4, 4] = 0, 1, 0, 0, 0
    E_step1 = x1 * X + s23 * R_step1 + s33 * T_step1
    P2_step1 = sp.expand((E_step1 * E_step1 - sp.trace(E_step1) * E_step1)[:, 0:4])
    for r_i in range(3):
        c_p2 = sp.Poly(P2_step1[r_i, 2], x1, s23, s33)
        assert sp.expand(c_p2.coeff_monomial((1, 1, 0)) - R_step1[r_i, 4]) == 0
        assert sp.expand(c_p2.coeff_monomial((1, 0, 1)) - T_step1[r_i, 4]) == 0
    # After Step 1: R and T have only row 3 nonzero
    R = sp.zeros(5, 5)
    T = sp.zeros(5, 5)
    R[3, 0], R[3, 4] = 2, uR3
    T[3, 1], T[3, 4] = 1, uT3

    # Step 2: M*R + R*M - tr(M)*R - tr(R)*M[:, 0:4] == 0 and same for T
    sub_4b: dict = {}
    for M in (X, P, Q):
        c_T = sp.expand((M * T + T * M - sp.trace(M) * T - sp.trace(T) * M)[:, 0:4])
        # Rows 0..2, col 3 gives M[0:3, 3] * T[3, 1]? Wait: col 1 gives M[0:3, 3] = 0!
        for r_i in range(3):
            assert sp.expand(c_T[r_i, 1] - M[r_i, 3]) == 0
            sub_4b[M[r_i, 3]] = 0
        # Row 3, col 1 gives M[1, 0]*uT3? Let's extract directly from c_T[3, 0] with M[0:3,3]=0!
    X0 = X.subs(sub_4b)
    P0 = P.subs(sub_4b)
    Q0 = Q.subs(sub_4b)
    for M, eq_val in [(X0, 0), (Q0, 0), (P0, -2 * uT3)]:
        c_T30 = sp.expand((M * T + T * M - sp.trace(M) * T - sp.trace(T) * M)[3, 0])
        # T[3, 0] = 0, T[3, 1] = 1, T[3, 4] = uT3 -> c_T[3, 0] = M[1, 0] + uT3 * M[4, 0] = M[1, 0] + uT3*(2*ds12)
        assert sp.expand(c_T30 - (M[1, 0] - eq_val)) == 0
        sub_4b[M[1, 0]] = eq_val

    # Step 3: on (x2, ell, s23, s33), [s23] in rows 1,2,4 and [s33] in row 3 of P2(E)*b
    E_step3 = x2 * A + ell * B + s23 * R + s33 * T
    b_step3 = sp.Matrix([x2, 0, 0, ell, 0])
    p2b_3 = sp.expand(P2_mat(E_step3) * b_step3)
    for row in (1, 2, 4):
        c_s23 = sp.Poly(p2b_3[row, 0], s23, s33).coeff_monomial((1, 0))
        # Must vanish for all x2, ell -> check coeff of x2^2 and x2*ell!
        assert sp.Poly(c_s23, x2, ell).coeff_monomial((2, 0)) == 2 * A[row, 3]
        assert sp.Poly(c_s23, x2, ell).coeff_monomial((1, 1)) == 2 * B[row, 3]
        sub_4b[A[row, 3]] = 0
        sub_4b[B[row, 3]] = 0
    # [s33] in row 3 with A[1,3]=B[1,3]=A[2,3]=B[2,3]=A[4,3]=B[4,3]=0:
    p2b_3s = sp.expand(P2_mat(E_step3.subs(sub_4b)) * b_step3)
    c_s33_r3 = sp.Poly(p2b_3s[3, 0], s23, s33).coeff_monomial((0, 1))
    assert sp.expand(sp.Poly(c_s33_r3, x2, ell).coeff_monomial((2, 0)) - (A[1, 0] + uT3 * A[4, 0])) == 0
    assert sp.expand(sp.Poly(c_s33_r3, x2, ell).coeff_monomial((1, 1)) - (B[1, 0] + uT3 * B[4, 0])) == 0
    sub_4b[A[1, 0]] = -uT3 * A[4, 0]
    sub_4b[B[1, 0]] = -uT3 * B[4, 0]

    # Step 4: (II) on (x1, x2, s12, s13, ell) (with x3=0, s11=0, s23=0, s33=0)
    E_step4 = (x1 * X + x2 * A + s12 * P + s13 * Q + ell * B).subs(sub_4b)
    b_step4 = sp.Matrix([x2, 0, 0, ell, 0])
    c_step4 = c_4b.subs({x3: 0, s11: 0})
    ii_4 = sp.expand((c_step4.T * E_step4 * b_step4)[0, 0] - Q30_sub.subs({x3: 0, s11: 0, s23: 0, s33: 0}))
    ii_4p = sp.Poly(ii_4, x1, x2, s12, s13, ell)
    assert sp.expand(ii_4p.coeff_monomial((1, 1, 0, 0, 1)) - B[4, 0]) == 0
    sub_4b[B[4, 0]] = 0
    sub_4b[B[1, 0]] = 0
    assert sp.expand(ii_4p.coeff_monomial((0, 1, 1, 0, 1)) - (2 * g4 + 2 * uT3)) == 0
    sub_4b[g4] = -uT3
    assert sp.expand(ii_4p.coeff_monomial((0, 2, 0, 0, 1)).subs(sub_4b) - (-B[2, 0] * k13 - 1)) == 0

    # Step 5: row 4 of P2(x1*X + x2*A + ell*B) * (x2*e0 + ell*e3) == 0
    E_step5 = (x1 * X + x2 * A + ell * B).subs(sub_4b)
    b_step5 = sp.Matrix([x2, 0, 0, ell, 0])
    r4_5 = sp.Poly(sp.expand((P2_mat(E_step5) * b_step5)[4, 0]), x1, x2, ell)
    assert sp.expand(r4_5.coeff_monomial((2, 1, 0)) - X[2, 0]) == 0
    assert sp.expand(r4_5.coeff_monomial((1, 1, 1)) - (B[2, 0] + B[4, 2] * X[2, 0])) == 0

    print("[PASS] Proposition 9 (Case (4b)) symbolic checks verified.")


def check_prop_10_case_5a() -> None:
    # 1. Form 3: verify F_3 and F_3^T killer block identities (L319-320)
    k_syms = [[sp.Symbol(f"k_{i}_{j}") for j in range(5)] for i in range(5)]
    K_gen = sp.Matrix(5, 5, lambda i, j: 0 if i == j else (k_syms[i][j] if i < j else -k_syms[j][i]))
    b_p, v_p, a_p, beta_p = sp.symbols("b_p v_p a_p beta_p")
    F3_mat = sp.Matrix([
        [0, beta_p, 0, a_p, b_p],
        [0, 0, 0, 0, a_p],
        [0, 0, 0, 0, v_p],
        [0, 0, 0, 0, -beta_p],
        [0, 0, 0, 0, 0],
    ])
    S_F3 = sp.expand((-K_gen * F3_mat - (-K_gen * F3_mat).T).subs({k_syms[0][1]: 0, k_syms[0][2]: 0, k_syms[0][3]: 0}))
    assert S_F3[0:4, 0:4] == sp.zeros(4, 4)
    S_F3T = sp.expand((-K_gen * F3_mat.T - (-K_gen * F3_mat.T).T).subs({k_syms[1][4]: 0, k_syms[2][4]: 0, k_syms[3][4]: 0}))
    assert S_F3T[1:5, 1:5] == sp.zeros(4, 4)

    # 2. Form 1 (5a-1A) Cases (i) and (ii) (L327-343)
    x1, x2, x3, b3, b4 = sp.symbols("x1 x2 x3 b3 b4")
    s12, s13, s22, s23, s33 = sp.symbols("s12 s13 s22 s23 s33")
    w1, p3, p4, q3, q4 = sp.symbols("w1 p3 p4 q3 q4")
    k01, k02, k12 = sp.symbols("k01 k02 k12")
    c12, c13, w12, w13 = sp.symbols("c12 c13 w12 w13")

    b_5a = sp.Matrix([x1, x2, x3, b3, b4])
    c_5a = sp.Matrix([
        k01 * x2 + k02 * x3,
        -k01 * x1 + k12 * x3 - b3,
        -k02 * x1 - k12 * x2 - b4,
        x2,
        x3,
    ])
    assert sp.expand((b_5a.T * c_5a)[0, 0]) == 0

    def gen5(pref: str) -> sp.Matrix:
        return sp.Matrix(5, 5, lambda i, j: sp.Symbol(f"{pref}_{i}_{j}"))

    # 2a. Contragredient conjugation G = diag(1, g, (g^T)^{-1}) preserving K in (5a-1A) (L335-336)
    g11, g12, g21, g22 = sp.symbols("g11 g12 g21 g22")
    g2 = sp.Matrix([[g11, g12], [g21, g22]])
    g2T_inv = g2.T.inv()
    G_contra = sp.diag(1, g2, g2T_inv)
    K_5a = sp.Matrix([
        [0, k01, k02, 0, 0],
        [-k01, 0, k12, -1, 0],
        [-k02, -k12, 0, 0, -1],
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
    ])
    K_conj = sp.simplify((G_contra.T.inv()) * K_5a * G_contra.inv())
    assert K_conj[0, 3] == 0 and K_conj[0, 4] == 0 and K_conj[3, 4] == 0
    assert K_conj[1:3, 3:5] == -sp.eye(2)
    assert K_conj[3:5, 1:3] == sp.eye(2)
    assert sp.simplify(K_conj + K_conj.T) == sp.zeros(5, 5)

    # 2b. Verify L329 (dagger) and Case (i) (L335)
    X, Y, Z, B3, B4 = gen5("X"), gen5("Y"), gen5("Z"), gen5("B3"), gen5("B4")
    s11_expr = p3 * b3 + p4 * b4
    E_dagger = x1 * X + b3 * B3 + b4 * B4
    b_dagger = sp.Matrix([x1, 0, 0, b3, b4])
    c_dagger = c_5a.subs({x2: 0, x3: 0})
    ii_dagger = sp.Poly(sp.expand((c_dagger.T * E_dagger * b_dagger)[0, 0] - s11_expr * x1**2), x1, b3, b4)
    assert sp.expand(ii_dagger.coeff_monomial((2, 1, 0)) - (-X[1, 0] - k01 * (X[1, 3] + B3[1, 0]) - k02 * (X[2, 3] + B3[2, 0]) - p3)) == 0
    assert sp.expand(ii_dagger.coeff_monomial((2, 0, 1)) - (-X[2, 0] - k01 * (X[1, 4] + B4[1, 0]) - k02 * (X[2, 4] + B4[2, 0]) - p4)) == 0

    # Case (i): l_rel = s12 -> on Z_B, s11 = s12 = 0; s13, s22, s23, s33 free
    ES_i = sp.zeros(5, 5)
    ES_i[3, 0], ES_i[3, 1], ES_i[3, 2] = 0, s22, s23 + w1
    ES_i[4, 0], ES_i[4, 1], ES_i[4, 2] = 2 * s13, s23 - w1, s33
    E_i = x1 * X + b3 * B3 + b4 * B4 + ES_i
    p2_i = sp.expand(P2_mat(E_i) * b_dagger)
    # [x1^2 S'] in rows 1,2,3,4,0
    p2_i_x12 = [sp.Poly(p2_i[r, 0], x1, b3, b4).coeff_monomial((2, 0, 0)) for r in range(5)]
    assert sp.expand(p2_i_x12[1] - 2 * X[1, 4] * s13) == 0
    assert sp.expand(p2_i_x12[2] - 2 * X[2, 4] * s13) == 0
    assert sp.expand(p2_i_x12[3].subs(s13, 0) - (X[1, 0] * s22 + X[2, 0] * (s23 + w1))) == 0
    assert sp.expand(p2_i_x12[4].subs(s13, 0) - (X[1, 0] * (s23 - w1) + X[2, 0] * s33)) == 0
    # Substitute X10=X20=X14=X24=0 -> row 0 gives -X13*s22 - X23*(s23 + w1)
    sub_i = {X[1, 0]: 0, X[2, 0]: 0, X[1, 4]: 0, X[2, 4]: 0}
    p2_i_s = sp.expand(P2_mat(E_i.subs(sub_i)) * b_dagger)
    r0_x12 = sp.Poly(p2_i_s[0, 0], x1, b3, b4).coeff_monomial((2, 0, 0))
    assert sp.expand(r0_x12 - (-X[1, 3] * s22 - X[2, 3] * (s23 + w1))) == 0
    # [x1 b4 S'] rows 3, 4 mod s13
    r3_x1b4 = sp.Poly(p2_i_s[3, 0], x1, b3, b4).coeff_monomial((1, 0, 1)).subs(s13, 0)
    r4_x1b4 = sp.Poly(p2_i_s[4, 0], x1, b3, b4).coeff_monomial((1, 0, 1)).subs(s13, 0)
    assert sp.expand(r3_x1b4 - (B4[1, 0] * s22 + B4[2, 0] * (s23 + w1))) == 0
    assert sp.expand((r4_x1b4 - r0_x12) - (B4[1, 0] * (s23 - w1) + B4[2, 0] * s33)) == 0
    # [x1 b3 S'] rows 3, 4 mod s13 (and subtract r0_x12 from row 3)
    r3_x1b3 = sp.Poly(p2_i_s[3, 0], x1, b3, b4).coeff_monomial((1, 1, 0)).subs(s13, 0)
    r4_x1b3 = sp.Poly(p2_i_s[4, 0], x1, b3, b4).coeff_monomial((1, 1, 0)).subs(s13, 0)
    u3_expr, v3_expr = X[1, 3] + B3[1, 0], X[2, 3] + B3[2, 0]
    assert sp.expand((r3_x1b3 - r0_x12) - (u3_expr * s22 + v3_expr * (s23 + w1))) == 0
    assert sp.expand(r4_x1b3 - (u3_expr * (s23 - w1) + v3_expr * s33)) == 0

    # 2c. Case (ii): l_rel = q3*b3 + q4*b4 = s22 + c12*s12 + c13*s13, s11 = p3*b3 + p4*b4
    # On Z_B: s22 = -c12*s12 - c13*s13, w1 = s23 + w12*s12 + w13*s13
    ES_ii = sp.zeros(5, 5)
    ES_ii[3, 0], ES_ii[3, 1], ES_ii[3, 2] = 2 * s12, -c12 * s12 - c13 * s13, 2 * s23 + w12 * s12 + w13 * s13
    ES_ii[4, 0], ES_ii[4, 1], ES_ii[4, 2] = 2 * s13, -w12 * s12 - w13 * s13, s33
    E_ii = x1 * X + x2 * Y + x3 * Z + b3 * B3 + b4 * B4 + ES_ii
    b_ii_full = sp.Matrix([x1, x2, x3, b3, b4])
    b_ii = sp.Matrix([x1, x2, 0, b3, b4])
    # Extract ALL L338 vanishings directly from P2(E_ii)*b_ii (x3=0 slice)
    p2_ii = sp.expand(P2_mat(E_ii.subs(x3, 0)) * b_ii)
    # Solve the linear system from ALL pure s23, s33 coefficients of p2_ii[0..4]:
    pure_s23_s33_eqs = []
    for r in range(5):
        poly_r = sp.Poly(p2_ii[r, 0], x1, x2, b3, b4)
        for mon, expr in poly_r.terms():
            ps = sp.Poly(expr, s12, s13, s23, s33)
            for s_mon in [(0, 0, 1, 0), (0, 0, 0, 1)]:
                c_val = ps.coeff_monomial(s_mon)
                if c_val != 0:
                    pure_s23_s33_eqs.append(c_val)
    # Verify that sub_ii_eqs (with row-1 s12/s13 terms below) zeroes all pure_s23_s33_eqs AND row-1 s12/s13 terms of [x2^2],[x1 bi],[x2 bi]!
    sub_ii_eqs = {
        X[2, 0]: 0, X[2, 3]: 0, X[2, 4]: 0,
        Y[2, 0]: -X[2, 1], Y[2, 1]: 0, Y[2, 3]: 0, Y[2, 4]: 0,
        X[1, 3]: 0, X[1, 4]: 0,
        Y[0, 3]: 0, Y[0, 4]: 0,
        B3[2, 0]: 0, B3[2, 1]: 0, B3[2, 3]: 0, B3[2, 4]: 0,
        B4[2, 0]: 0, B4[2, 1]: 0, B4[2, 3]: 0, B4[2, 4]: 0,
        B3[0, 3]: 0, B3[0, 4]: 0, B3[1, 3]: 0, B3[1, 4]: 0,
        B4[0, 3]: 0, B4[0, 4]: 0, B4[1, 3]: 0, B4[1, 4]: 0,
    }
    # Verify the pure_s23_s33_eqs uniquely force ALL 16 level-2/row-2 variables in L338:
    sol_pure = sp.solve(pure_s23_s33_eqs, [
        X[2, 0], X[2, 3], X[2, 4], Y[2, 0], Y[2, 1], Y[2, 3], Y[2, 4],
        B3[2, 0], B3[2, 1], B3[2, 3], B3[2, 4], B4[2, 0], B4[2, 1], B4[2, 3], B4[2, 4],
    ], dict=True)
    assert len(sol_pure) == 1
    for var_k in [X[2, 0], X[2, 3], X[2, 4], Y[2, 1], Y[2, 3], Y[2, 4],
                  B3[2, 0], B3[2, 1], B3[2, 3], B3[2, 4], B4[2, 0], B4[2, 1], B4[2, 3], B4[2, 4]]:
        assert sol_pure[0][var_k] == 0
    assert sp.expand(sol_pure[0][Y[2, 0]] + X[2, 1]) == 0
    # Verify row 1 of [x1^2 S'], [x2^2 S'], [x1 b_i S'], [x2 b_i S'] at s12, s13 (after substituting sol_pure[0]) forces Y03..B4_14 == 0:
    p2_ii_r1 = sp.expand(P2_mat(E_ii.subs(x3, 0).subs(sol_pure[0])) * b_ii)[1, 0]
    p2_ii_r1_poly = sp.Poly(p2_ii_r1, x1, x2, b3, b4)
    r1_s12_s13_eqs = []
    for mon in [(2, 0, 0, 0), (0, 2, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1)]:
        expr = p2_ii_r1_poly.coeff_monomial(mon)
        ps = sp.Poly(expr, s12, s13, s23, s33)
        r1_s12_s13_eqs.append(ps.coeff_monomial((1, 0, 0, 0)))
        r1_s12_s13_eqs.append(ps.coeff_monomial((0, 1, 0, 0)))
    sol_r1 = sp.solve(r1_s12_s13_eqs, [
        X[1, 3], X[1, 4], Y[0, 3], Y[0, 4],
        B3[0, 3], B3[0, 4], B3[1, 3], B3[1, 4],
        B4[0, 3], B4[0, 4], B4[1, 3], B4[1, 4],
    ], dict=True)
    assert len(sol_r1) == 1
    assert all(val == 0 for val in sol_r1[0].values())

    # Verify L343: [x2 x3 S'] and [x1 x3 S'] in row 3 at s33 give Y[3,4]=0 and X[3,4]=0
    p2_ii_full = sp.expand(P2_mat(E_ii.subs(sub_ii_eqs)) * b_ii_full)
    r3_full = sp.Poly(p2_ii_full[3, 0], x1, x2, x3, b3, b4)
    r3_x2x3_s33 = sp.Poly(r3_full.coeff_monomial((0, 1, 1, 0, 0)), s12, s13, s23, s33).coeff_monomial((0, 0, 0, 1))
    r3_x1x3_s33 = sp.Poly(r3_full.coeff_monomial((1, 0, 1, 0, 0)), s12, s13, s23, s33).coeff_monomial((0, 0, 0, 1))
    assert sp.expand(r3_x2x3_s33 - Y[3, 4]) == 0
    assert sp.expand(r3_x1x3_s33 - X[3, 4]) == 0

    # Also check row 3 of P2(x1*X + b4*B4)*(x1*e0 + b4*e4) at x1^2*b4 with X30=X34=B4_30=B4_34=0 (L343),
    # WITHOUT mutating shared X or B4 in place!
    sub_last = {
        X[2, 0]: 0, X[2, 3]: 0, X[2, 4]: 0,
        X[3, 0]: 0, X[3, 4]: 0,
        B4[1, 0]: 0, B4[2, 0]: 0, B4[2, 3]: 0, B4[2, 4]: 0, B4[3, 0]: 0, B4[3, 4]: 0,
        X[1, 3]: 0, X[1, 4]: 0, B4[1, 3]: 0, B4[1, 4]: 0,
    }
    E_last = (x1 * X + b4 * B4).subs(sub_last)
    b_last = sp.Matrix([x1, 0, 0, 0, b4])
    r3_last = sp.Poly(sp.expand((P2_mat(E_last) * b_last)[3, 0]), x1, b4)
    assert sp.expand(r3_last.coeff_monomial((2, 1))) == B4[3, 1] * X[1, 0]

    # Check (II) equations L339-342 with all Case (ii) vanishings (B4 is unmutated!)
    s22_expr = q3 * b3 + q4 * b4
    Q30_ii = sp.expand(s11_expr * x1**2 + s22_expr * x2**2 + 2 * s12 * x1 * x2)
    E_pure = (x1 * X + x2 * Y + b3 * B3 + b4 * B4).subs(sub_ii_eqs)
    c_pure = c_5a.subs(x3, 0)
    ii_pure = sp.Poly(sp.expand((c_pure.T * E_pure * b_ii)[0, 0] - Q30_ii.subs(s12, 0)), x1, x2, b3, b4)
    assert sp.expand(ii_pure.coeff_monomial((1, 0, 2, 0)) + B3[1, 0]) == 0
    assert sp.expand(ii_pure.coeff_monomial((1, 0, 1, 1)) + B4[1, 0]) == 0
    sub_b10 = {B3[1, 0]: 0, B4[1, 0]: 0}
    assert sp.expand(ii_pure.coeff_monomial((2, 0, 0, 1)).subs(sub_b10) + p4) == 0
    assert sp.expand(ii_pure.coeff_monomial((2, 0, 1, 0)).subs(sub_b10) - (-X[1, 0] - p3)) == 0
    assert sp.expand(ii_pure.coeff_monomial((3, 0, 0, 0)).subs(sub_b10) + k01 * X[1, 0]) == 0
    sub_ii2 = dict(sub_ii_eqs)
    sub_ii2.update({B3[1, 0]: 0, B4[1, 0]: 0, p4: 0, k01: 0})
    ii_pure2 = sp.Poly(sp.expand((c_pure.subs(k01, 0).T * E_pure.subs(sub_ii2) * b_ii)[0, 0] - Q30_ii.subs({s12: 0, p4: 0})), x1, x2, b3, b4)
    assert sp.expand(ii_pure2.coeff_monomial((2, 1, 0, 0)) - X[3, 0]) == 0
    assert sp.expand(ii_pure2.coeff_monomial((1, 1, 0, 1)) - (B4[3, 0] + X[3, 4])) == 0
    assert sp.expand(ii_pure2.coeff_monomial((0, 1, 0, 2)) - B4[3, 4]) == 0
    assert sp.expand(ii_pure2.coeff_monomial((0, 2, 0, 1)) - (B4[3, 1] + Y[3, 4] - q4)) == 0

    print("[PASS] Proposition 10 (Case (5a)) symbolic checks verified.")


def check_ast_zero_float() -> None:
    tree = ast.parse(pathlib.Path(__file__).read_text())
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            # Allow Path / str on ROOT/SRC_DIR/TARGET_MD/PROOF_MD lines only
            divs.append(node.lineno)
    assert not floats, f"Float literals found at lines {floats}"
    assert not float_calls, f"float() calls found at lines {float_calls}"
    # Check that all '/' in file are strictly Path joins (lines <= 20)
    assert all(ln <= 20 for ln in divs), f"Unexpected '/' divisions at lines {divs}"
    print("[PASS] AST zero-float & zero-numeric-division check passed.")


if __name__ == "__main__":
    check_primary_source()
    check_core_identities()
    check_prop_6_case_a()
    check_prop_7_case_b()
    check_prop_8_case_4a()
    check_prop_9_case_4b()
    check_prop_10_case_5a()
    check_ast_zero_float()
    print("PASS")
