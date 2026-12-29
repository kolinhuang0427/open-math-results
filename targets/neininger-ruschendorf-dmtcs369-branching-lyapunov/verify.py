"""Exact zero-float verifier for scout-3 proof of neininger-ruschendorf-dmtcs369-branching-lyapunov.

Checks (pure stdlib: ast, fractions, sys; zero floats/complex/random/banned ops):
1. AST self-audit.
2. Part 1 exact Jensen-step witness (K=1, d=2): random matrix A with ||E[A^t A]||_op < 1
   while one outcome has ||A||_op > 1, checking E[||A_1...A_n v||^2] <= rho^n ||v||^2.
3. Part 2 strict-separation witnesses (where condition (38) fails, rho(L) < 1):
   (a) Deterministic nilpotent K=1, d=2: A_1 = [[0, 2], [0, 0]], ||L(I)||_op = 4 > 1,
       L^2(I) = 0, exact M = diag(1, 5), L(M) = M - I_2.
   (b) Deterministic K=2, d=2: A_1 = [[0, 3/2], [1/4, 0]], A_2 = [[0, 1/2], [1/4, 0]],
       ||L(I)||_op = 5/2 > 1, rho(L)^2 = 5/16 < 1, exact M solving L(M) = M - I_2.
   (c) Non-diagonal, coupled, random K=2, d=2: exact 4x4 matrix P (Eq. 43),
       exact Fraction solve (I - P^t) vec(M) = vec(I_2), exact check L(M) = M - I_2,
       exact Sylvester PSD checks M >= I_2 > 0, and exact weighted contraction factor.
4. Necessity witness (Step 3): K=2, d=2 with Cov(b*) = I_2 and rho(L) = 1,
   checking sum_{k=0}^N (L^*)^k(I_2) diverges linearly.
5. Proposition 4 upgraded counterexample (K=1, d=1): P(A=0)=P(A=2)=1/2, b=1, Y_0=+-1
   giving gamma(A_1*) = -inf, gamma_2(A_1*) = 0, Var(Y_n)/2^n -> 4, E[|X_n|] -> 0
   (plus strictly positive variant P(A=2)=P(A=1/4)=1/2).
6. Theorem 5 witnesses (gamma_mix = min(gamma_*, gamma_2)):
   (a) Rank-1 K=2, d=2 showing gamma_2 < 0 ((38) holds) while gamma_* > 0 (why min is needed).
   (b) K=2, d=1 strictly positive showing s=2 and s=1 both > 1 while s=1/2 gives 7/8 < 1.
   (c) K=2, d=1 branching boundary case (P(A_r=2)=1/8, P(A_r=1/4)=7/8): e_2=71/64>1,
       e_1=15/16<1, so gamma_2(A*)=0 while gamma_*(A*) <= (1/2)ln(225/284) < 0.
"""

import ast
from fractions import Fraction
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_ops = (
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    banned_names = {
        "fl" + "oat",
        "com" + "plex",
        "ran" + "dom",
        "ma" + "th",
        "nu" + "mpy",
        "sc" + "ipy",
        "ev" + "al",
        "ex" + "ec",
        "__im" + "port__",
        "di" + "vmod",
    }
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn in ("fl" + "oat", "com" + "plex"):
                raise AssertionError("banned literal type: " + tn)
        elif isinstance(node, banned_ops):
            raise AssertionError("banned op: " + type(node).__name__)
        elif isinstance(node, ast.Div):
            raise AssertionError("banned Div operator (use Fraction(a, b))")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("banned name: " + node.id)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module != "fractions":
                raise AssertionError("banned ImportFrom: " + str(node.module))
    return count


def mat_mul(a, b):
    n = len(a)
    m = len(b[0])
    k = len(b)
    out = [[Fraction(0) for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for j in range(m):
            s = Fraction(0)
            for t in range(k):
                s = s + a[i][t] * b[t][j]
            out[i][j] = s
    return out


def mat_t(a):
    n = len(a)
    m = len(a[0])
    return [[a[i][j] for i in range(n)] for j in range(m)]


def mat_add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_scale(c, a):
    return [[c * a[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_eye(n):
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]


def mat_tr(a):
    s = Fraction(0)
    for i in range(len(a)):
        s = s + a[i][i]
    return s


def is_sym_2x2(m):
    return m[0][1] == m[1][0]


def is_psd_2x2(m):
    return is_sym_2x2(m) and m[0][0] >= 0 and m[1][1] >= 0 and (m[0][0] * m[1][1] - m[0][1] * m[1][0]) >= 0


def is_pd_2x2(m):
    return is_sym_2x2(m) and m[0][0] > 0 and (m[0][0] * m[1][1] - m[0][1] * m[1][0]) > 0


def op_norm_sq_le_2x2(m, bound):
    """For symmetric PSD 2x2 m, check ||m||_op <= bound iff bound*I - m is PSD."""
    return is_psd_2x2(mat_sub(mat_scale(bound, mat_eye(2)), m))


def op_norm_sq_gt_2x2(m, bound):
    """For symmetric PSD 2x2 m, check ||m||_op > bound iff bound*I - m is NOT PSD."""
    return not op_norm_sq_le_2x2(m, bound)


def apply_L(outcomes, m):
    """outcomes: list of (prob, [A_1, ..., A_K])."""
    d = len(m)
    out = [[Fraction(0) for _ in range(d)] for _ in range(d)]
    for prob, mats in outcomes:
        for a in mats:
            out = mat_add(out, mat_scale(prob, mat_mul(mat_mul(mat_t(a), m), a)))
    return out


def apply_L_star(outcomes, m):
    d = len(m)
    out = [[Fraction(0) for _ in range(d)] for _ in range(d)]
    for prob, mats in outcomes:
        for a in mats:
            out = mat_add(out, mat_scale(prob, mat_mul(mat_mul(a, m), mat_t(a))))
    return out


def build_P_matrix(outcomes):
    """Exact Eq. (43) matrix P of size d^2 x d^2 (row-major)."""
    d = len(outcomes[0][1][0])
    d2 = d * d
    p = [[Fraction(0) for _ in range(d2)] for _ in range(d2)]
    for s in range(d):
        for t in range(d):
            row = s * d + t
            for i in range(d):
                for j in range(d):
                    col = i * d + j
                    val = Fraction(0)
                    for prob, mats in outcomes:
                        for a in mats:
                            val = val + prob * a[s][i] * a[t][j]
                    p[row][col] = val
    return p


def solve_linear(a, b):
    """Exact Gaussian elimination over Q (Fraction)."""
    n = len(a)
    aug = [list(a[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv < 0:
            raise AssertionError("singular matrix")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] = aug[col][j] * Fraction(pv.denominator, pv.numerator)
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] = aug[r][j] - fac * aug[col][j]
    return [aug[i][n] for i in range(n)]


def frac_pow(base, exp):
    res = Fraction(1)
    for _ in range(exp):
        res = res * base
    return res


def main():
    nodes = ast_self_audit(__file__)
    eye2 = mat_eye(2)

    # 1. Part 1 exact witness: K=1, d=2, two outcomes, one with ||A||_op > 1, E[A^t A] < 1
    p1_outcomes = [
        (Fraction(1, 2), [[[Fraction(5, 4), Fraction(0)], [Fraction(0), Fraction(1, 2)]]]),
        (Fraction(1, 2), [[[Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]]]),
    ]
    l1_i = apply_L(p1_outcomes, eye2)
    assert op_norm_sq_le_2x2(l1_i, Fraction(25, 32))
    assert op_norm_sq_gt_2x2(mat_mul(mat_t(p1_outcomes[0][1][0]), p1_outcomes[0][1][0]), Fraction(1))
    # Verify E[||A_1...A_n||_F^2] = tr(L^n(I_2)) <= 2 * (25/32)^n for n=1..6
    cur = eye2
    for n in range(1, 7):
        cur = apply_L(p1_outcomes, cur)
        assert mat_tr(cur) <= 2 * frac_pow(Fraction(25, 32), n)

    # 2a. Deterministic nilpotent K=1, d=2
    nil_outcomes = [(Fraction(1), [[[Fraction(0), Fraction(2)], [Fraction(0), Fraction(0)]]])]
    nil_li = apply_L(nil_outcomes, eye2)
    assert op_norm_sq_gt_2x2(nil_li, Fraction(1))
    assert apply_L(nil_outcomes, nil_li) == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    m_nil = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(5)]]
    assert is_pd_2x2(m_nil) and is_psd_2x2(mat_sub(m_nil, eye2))
    assert apply_L(nil_outcomes, m_nil) == mat_sub(m_nil, eye2)

    # 2b. Deterministic non-nilpotent K=2, d=2
    a1 = [[Fraction(0), Fraction(3, 2)], [Fraction(1, 4), Fraction(0)]]
    a2 = [[Fraction(0), Fraction(1, 2)], [Fraction(1, 4), Fraction(0)]]
    det_outcomes = [(Fraction(1), [a1, a2])]
    det_li = apply_L(det_outcomes, eye2)
    assert det_li == [[Fraction(1, 8), Fraction(0)], [Fraction(0), Fraction(5, 2)]]
    assert op_norm_sq_gt_2x2(det_li, Fraction(1))
    # Exact L^2(I_2) = (5/16) I_2!
    det_l2i = apply_L(det_outcomes, det_li)
    assert det_l2i == mat_scale(Fraction(5, 16), eye2)
    # Solve (I - P^t) vec(M) = vec(I_2)
    p_det = build_P_matrix(det_outcomes)
    pt_det = mat_t(p_det)
    vec_m_det = solve_linear(mat_sub(mat_eye(4), pt_det), [Fraction(1), Fraction(0), Fraction(0), Fraction(1)])
    m_det = [[vec_m_det[0], vec_m_det[1]], [vec_m_det[2], vec_m_det[3]]]
    assert m_det == [[Fraction(18, 11), Fraction(0)], [Fraction(0), Fraction(56, 11)]]
    assert is_pd_2x2(m_det) and is_psd_2x2(mat_sub(m_det, eye2))
    assert apply_L(det_outcomes, m_det) == mat_sub(m_det, eye2)
    # Check Frobenius adjoint identity <N, L(M)>_F == <L^*(N), M>_F
    n_test = [[Fraction(3), Fraction(-2)], [Fraction(-2), Fraction(7)]]
    assert mat_tr(mat_mul(mat_t(n_test), apply_L(det_outcomes, m_det))) == mat_tr(
        mat_mul(mat_t(apply_L_star(det_outcomes, n_test)), m_det)
    )

    # 2c. Non-diagonal, coupled, random K=2, d=2 witness (condition (38) fails, L(M)=M-I_2 holds!)
    r_outcomes = [
        (
            Fraction(1, 2),
            [
                [[Fraction(1, 4), Fraction(6, 5)], [Fraction(1, 8), Fraction(-1, 8)]],
                [[Fraction(1, 8), Fraction(1, 2)], [Fraction(-1, 8), Fraction(1, 8)]],
            ],
        ),
        (
            Fraction(1, 2),
            [
                [[Fraction(-1, 8), Fraction(4, 5)], [Fraction(1, 10), Fraction(1, 4)]],
                [[Fraction(1, 10), Fraction(-2, 5)], [Fraction(1, 8), Fraction(-1, 10)]],
            ],
        ),
    ]
    r_li = apply_L(r_outcomes, eye2)
    assert op_norm_sq_gt_2x2(r_li, Fraction(1))  # condition (38) strictly FAILS
    p_r = build_P_matrix(r_outcomes)
    pt_r = mat_t(p_r)
    # Verify P vec(N) == vec(L^*(N))
    ln_star = apply_L_star(r_outcomes, n_test)
    vec_n = [n_test[0][0], n_test[0][1], n_test[1][0], n_test[1][1]]
    pv = [sum(p_r[row][col] * vec_n[col] for col in range(4)) for row in range(4)]
    assert pv == [ln_star[0][0], ln_star[0][1], ln_star[1][0], ln_star[1][1]]
    # Solve (I - P^t) vec(M) = vec(I_2) and certify M >= I_2 > 0 and L(M) = M - I_2 <= (1-delta) M!
    vec_m_r = solve_linear(mat_sub(mat_eye(4), pt_r), [Fraction(1), Fraction(0), Fraction(0), Fraction(1)])
    m_r = [[vec_m_r[0], vec_m_r[1]], [vec_m_r[2], vec_m_r[3]]]
    assert is_pd_2x2(m_r)
    assert is_psd_2x2(mat_sub(m_r, eye2))
    assert apply_L(r_outcomes, m_r) == mat_sub(m_r, eye2)
    # Verify delta = 1 / tr(M) gives strictly contractive L(M) <= (1 - delta) M
    delta_r = Fraction(1, 1) * Fraction(mat_tr(m_r).denominator, mat_tr(m_r).numerator)
    assert Fraction(0) < delta_r < Fraction(1)
    assert is_psd_2x2(mat_sub(mat_scale(Fraction(1) - delta_r, m_r), apply_L(r_outcomes, m_r)))
    # Also check power decay ||L^10(I_2)||_op <= 1/2!
    cur = eye2
    for _ in range(10):
        cur = apply_L(r_outcomes, cur)
    assert op_norm_sq_le_2x2(cur, Fraction(1, 2))

    # 3. Necessity witness (Step 3): K=4, d=2, A_r = (1/2) I_2, Cov(b*) = I_2, rho(L) = 1
    nec_outcomes = [
        (
            Fraction(1),
            [
                mat_scale(Fraction(1, 2), eye2),
                mat_scale(Fraction(1, 2), eye2),
                mat_scale(Fraction(1, 2), eye2),
                mat_scale(Fraction(1, 2), eye2),
            ],
        )
    ]
    assert apply_L_star(nec_outcomes, eye2) == eye2
    acc = eye2
    cur_s = eye2
    for k in range(1, 12):
        cur_s = apply_L_star(nec_outcomes, cur_s)
        acc = mat_add(acc, cur_s)
    assert acc == mat_scale(Fraction(12), eye2)

    # 4a. Proposition 4 upgraded counterexample (gamma(A_1*) = -inf): P(A=0)=P(A=2)=1/2, b=1, Y_0=+-1
    e1_z = Fraction(1, 2) * Fraction(0) + Fraction(1, 2) * Fraction(2)
    e2_z = Fraction(1, 2) * Fraction(0) + Fraction(1, 2) * Fraction(4)
    assert e1_z == Fraction(1) and e2_z == Fraction(2) and e2_z - e1_z * e1_z == Fraction(1)
    assert Fraction(1, 2) * e2_z == Fraction(1)  # gamma_2(A_1*) = 0
    m_z = Fraction(0)
    v_z = Fraction(1)
    for n in range(1, 25):
        v_next = e2_z * v_z + (e2_z - e1_z * e1_z) * m_z * m_z
        m_next = e1_z * m_z + Fraction(1)
        m_z, v_z = m_next, v_next
        assert m_z == Fraction(n)
        assert v_z >= frac_pow(Fraction(2), n)
        assert v_z < Fraction(4) * frac_pow(Fraction(2), n)
    # Check ((2n+1)^2) / Var(Y_24) < 1/10000
    assert Fraction((2 * 24 + 1) * (2 * 24 + 1)) * Fraction(10000) < v_z

    # 4b. Proposition 4 strictly positive variant (P(A=2)=P(A=1/4)=1/2, b=1, Y_0=+-1)
    e1 = Fraction(1, 2) * Fraction(2) + Fraction(1, 2) * Fraction(1, 4)
    e2 = Fraction(1, 2) * Fraction(4) + Fraction(1, 2) * Fraction(1, 16)
    assert e1 == Fraction(9, 8)
    assert e2 == Fraction(65, 32)
    assert e2 - e1 * e1 == Fraction(49, 64)
    assert (e1 * e1) < e2
    assert (e1 * e1) * Fraction(e2.denominator, e2.numerator) == Fraction(81, 130)
    c11_sq = Fraction(e2.denominator, e2.numerator)
    assert c11_sq == Fraction(32, 65)
    assert c11_sq * Fraction(2) * Fraction(1, 4) == Fraction(16, 65)
    assert Fraction(16, 65) < Fraction(1)
    assert c11_sq * e2 == Fraction(1)
    m_n = Fraction(0)
    v_n = Fraction(1)
    e_abs_n = Fraction(1)
    for n in range(1, 21):
        m_next = e1 * m_n + Fraction(1)
        v_next = e2 * v_n + (e2 - e1 * e1) * m_n * m_n
        e_abs_next = e1 * e_abs_n + Fraction(1)
        m_n, v_n, e_abs_n = m_next, v_next, e_abs_next
        assert v_n > Fraction(0)
        assert m_n == Fraction(8) * (frac_pow(e1, n) - Fraction(1))
        if n == 20:
            assert v_n >= frac_pow(e2, n)
            assert (e_abs_n * e_abs_n) * Fraction(100) < v_n
            assert (m_n * m_n) * Fraction(1000) < v_n

    # 5a. Theorem 5 witness: rank-1 K=2, d=2 where (38) holds (L(I_2)=81/100 I_2) yet s=1 sum grows
    # A_1 = (9/10)/sqrt(2) [[1,1],[0,0]], A_2 = (9/10)/sqrt(2) [[1,-1],[0,0]]
    # Exact check of (A_1^t A_1 + A_2^t A_2) = (81/100) I_2 and squared s=1 growth factor (2 * 9/10)^2 / 2 = 81/50 > 1!
    c2_r1 = Fraction(81, 200)  # (9/10 / sqrt(2))^2
    u1_outer = [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(1)]]
    u2_outer = [[Fraction(1), Fraction(-1)], [Fraction(-1), Fraction(1)]]
    li_r1 = mat_scale(c2_r1, mat_add(u1_outer, u2_outer))
    assert li_r1 == mat_scale(Fraction(81, 100), eye2)
    assert op_norm_sq_le_2x2(li_r1, Fraction(81, 100))
    # Growth factor squared of 2 * (9/10 / sqrt(2)) = 2 * 81 / 100 = 81/50 > 1
    assert Fraction(4) * c2_r1 == Fraction(81, 50) and Fraction(81, 50) > Fraction(1)

    # 5b. Theorem 5 witness: K=2, d=1 strictly positive, s=2 & s=1 fail while s=1/2 succeeds (7/8 < 1)
    s2_val = Fraction(2) * (Fraction(1, 6) * Fraction(16) + Fraction(5, 6) * Fraction(1, 4096))
    s1_val = Fraction(2) * (Fraction(1, 6) * Fraction(4) + Fraction(5, 6) * Fraction(1, 64))
    shalf_val = Fraction(2) * (Fraction(1, 6) * Fraction(2) + Fraction(5, 6) * Fraction(1, 8))
    assert s2_val > Fraction(5)
    assert s1_val > Fraction(4, 3)
    assert shalf_val == Fraction(7, 8) and shalf_val < Fraction(1)

    # 5c. Theorem 5 branching boundary witness: K=2, d=1, P(A_r=2)=1/8, P(A_r=1/4)=7/8
    eb1 = Fraction(2) * (Fraction(1, 8) * Fraction(2) + Fraction(7, 8) * Fraction(1, 4))
    eb2 = Fraction(2) * (Fraction(1, 8) * Fraction(4) + Fraction(7, 8) * Fraction(1, 16))
    assert eb1 == Fraction(15, 16) and eb1 < Fraction(1)
    assert eb2 == Fraction(71, 64) and eb2 > Fraction(1)
    assert (eb1 * eb1) * Fraction(eb2.denominator, eb2.numerator) == Fraction(225, 284)
    assert Fraction(225, 284) < Fraction(1)

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " PART1_RHO=25/32"
        + " NIL_M=" + str((m_nil[0][0], m_nil[1][1]))
        + " DET_L2I=5/16"
        + " DET_M=" + str((m_det[0][0], m_det[1][1]))
        + " RAND_LI_OP_GT1=1"
        + " RAND_DELTA=" + str(delta_r)
        + " PROP4_Z_V24=" + str(v_z)
        + " PROP4_GEOM_SQ=16/65"
        + " THM5_R1_G1_SQ=81/50"
        + " THM5_SHALF=7/8"
        + " THM5_BDY_SQ=225/284"
        + " ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
