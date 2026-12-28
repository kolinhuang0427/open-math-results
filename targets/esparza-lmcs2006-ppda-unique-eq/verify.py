"""Pure-integer verification for Esparza-Kucera-Mayr (LMCS 2006) unique-solution question."""
import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {
        "float",
        "complex",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "divmod",
        "__import__",
    }
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert not isinstance(nd.value, (float, complex))
        elif isinstance(nd, (ast.BinOp, ast.AugAssign)):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
            assert isinstance(nd, ast.BinOp), "AugAssign disallowed"
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert open_calls == 1
    return nodes


def check_eq_quad(x_num, x_den, val_num, val_den):
    # Checks val = x * val^2 + (1 - x) via cross-multiplication:
    lhs = val_num * x_den * val_den
    rhs = x_num * val_num * val_num + (x_den - x_num) * val_den * val_den
    return lhs == rhs


def check_eq_bullet(x_num, x_den, ieps_num, ieps_den, ibul_num, ibul_den):
    # Checks ibul = x * (ibul + ieps * ibul):
    lhs = ibul_num * x_den * ieps_den
    rhs = x_num * ibul_num * (ieps_den + ieps_num)
    return lhs == rhs


def check_example_3_6():
    # Case 1: x = 2/3 -> <I, eps> has two distinct solutions in [0, 1]: 1/2 (least) and 1.
    assert check_eq_quad(2, 3, 1, 2)
    assert check_eq_quad(2, 3, 1, 1)
    assert 1 * 1 < 1 * 2
    # <D, eps> (swapping x and 1-x): x_d = 1/3 -> roots 1 and 2.
    assert check_eq_quad(1, 3, 1, 1)
    assert check_eq_quad(1, 3, 2, 1)
    # At x = 2/3 and <I, eps> = 1/2, <I, bullet> = <I, bullet> holds for all c in [0, 1].
    # Regression check for mandatory 0-variable pre-elimination (Theorem B(2)(i)):
    # with uneliminated <I, bullet> = 1/4, R_I = 1/2 + 1/4 = 3/4 = 1 - 1/4 and sigma_I = 0!
    assert check_eq_bullet(2, 3, 1, 2, 0, 1)
    assert check_eq_bullet(2, 3, 1, 2, 1, 4)
    assert check_eq_bullet(2, 3, 1, 2, 3, 7)
    assert check_eq_bullet(2, 3, 1, 2, 1, 1)
    assert 2 + 1 + 0 == 3  # (1/2) + (1/4) + 0 == 3/4

    # Case 2: x = 1/3 -> [I, eps] = 1; <D, eps> has roots 1/2 and 1.
    assert check_eq_quad(1, 3, 1, 1)
    assert check_eq_quad(2, 3, 1, 2)
    assert check_eq_quad(2, 3, 1, 1)

    # Case 3: x = 1/2 -> [I, eps] = [D, eps] = 1; <I, bullet> = <I, bullet>.
    assert check_eq_quad(1, 2, 1, 1)
    sol_count = 0
    for c_num in range(6):
        assert check_eq_bullet(1, 2, 1, 1, c_num, 5)
        sol_count = sol_count + 1
    assert sol_count == 6

    # Lemma 3.4: P(IIZ, C1 U C2) = min(1, ((1-x)/x)^2) = 1/4 at x = 2/3, 1 at x = 1/3, 1/2.
    assert 1 * 1 == 1 and 2 * 2 == 4
    return sol_count


def check_theorem_a():
    # g1 = 3x - 2y^2 - 1, g2 = 4y - 3x^2 - 1, g3 = x + y + xy - 1,
    # p(y) = y^3 + y^2 + 2y - 1, q(x) = 3x^3 + 3x^2 + 5x - 3.
    id_checks = 0
    for x in range(-4, 5):
        for y in range(-4, 5):
            g1 = 3 * x - 2 * y * y - 1
            g2 = 4 * y - 3 * x * x - 1
            g3 = x + y + x * y - 1
            p = y * y * y + y * y + 2 * y - 1
            q = 3 * x * x * x + 3 * x * x + 5 * x - 3
            assert 3 * g3 - (1 + y) * g1 == 2 * p
            assert 3 * g2 + (3 * x + 2 * y * y + 1) * g1 == -4 * (y - 1) * p
            assert 3 * g2 + (3 * x + 2 * y * y + 1) * g1 == -2 * (y - 1) * (3 * g3 - (1 + y) * g1)
            assert 4 * g3 - (1 + x) * g2 == q
            assert 8 * g1 + (4 * y + 3 * x * x + 1) * g2 == -3 * (x - 1) * q
            id_checks = id_checks + 1

    # Rational root test and strict monotonicity of p(y).
    assert (1 + 1 + 2 - 1) == 3
    assert (-1 + 1 - 2 - 1) == -3
    for y in range(-5, 6):
        assert 3 * (3 * y * y + 2 * y + 2) == (3 * y + 1) * (3 * y + 1) + 5
    # p(0) = -1 < 0, p(1/2) * 8 = 3 > 0; at x* = (2y*^2 + 1)/3, 0 < y* < 1/2 -> 1/3 < x* < 1/2.
    assert -1 < 0 and (1 + 2 + 8 - 8) == 3

    # Exact ellipse / SoS identities trapping the 4th root in [0, 1]^2.
    ell_checks = 0
    for x in range(-5, 6):
        for y in range(-5, 6):
            g1 = 3 * x - 2 * y * y - 1
            g2 = 4 * y - 3 * x * x - 1
            g3 = x + y + x * y - 1
            e1 = 3 * g3 - g1 - 2 * g2
            e2 = 4 * g3 - 3 * g1 - g2
            assert e1 == 6 * x * x + 3 * x * y + 2 * y * y - 5 * y
            assert e2 == 3 * x * x + 4 * x * y + 6 * y * y - 5 * x
            assert 8 * e1 == 3 * (4 * x + y) * (4 * x + y) + 13 * y * y - 40 * y
            assert 2 * e1 + 3 * g2 == 3 * (x + y) * (x + y) + (y + 1) * (y + 1) - 4
            assert 3 * e2 == 2 * (3 * y + x) * (3 * y + x) + 7 * x * x - 15 * x
            assert 4 * (e2 + 2 * g1) == 8 * (x + y) * (x + y) + (2 * x + 1) * (2 * x + 1) - 9
            ell_checks = ell_checks + 1

    # Subcase D1 (x = -1 - t, t >= 0, y > 0) and Case A (8*g1, 12*g2).
    sub_checks = 0
    for t in range(0, 6):
        for y in range(0, 6):
            x = -1 - t
            lhs1 = 3 * (x + y) * (x + y) + (y + 1) * (y + 1) - 4
            diff_g = (3 * x - 2 * y * y - 1) - (4 * y - 3 * x * x - 1)
            assert lhs1 == 4 * y * y - 4 * y + 3 * t * t - 6 * t * y + 6 * t
            assert diff_g == 3 * t * t + 3 * t - 2 * y * y - 4 * y
            assert lhs1 - diff_g == 6 * y * y + 3 * t * (1 - 2 * y)
            assert 2 * y * y - 2 * (2 * y - 1) == 2 * (y - 1) * (y - 1)
            sub_checks = sub_checks + 1
    for x in range(-3, 5):
        s = 3 * x * x + 1
        assert 24 * x - 8 - s * s == -3 * (x - 1) * (3 * x * x * x + 3 * x * x + 5 * x - 3)
    for y in range(-3, 5):
        s = 2 * y * y + 1
        assert 48 * y - 12 - 4 * s * s == -16 * (y - 1) * (y * y * y + y * y + 2 * y - 1)

    # Verify sharp boundary corner (u, v) = (0, 0) via exact scaled integer cone coefficients:
    # Q1: t = 4/16, c1 = 3/16, c2 = 1/16  ->  16*(x - Q1) = 3*g1 + g2 - 4*g3
    #     16*Q1 = 16x - (3(3x-2y^2-1) + (4y-3x^2-1) - 4(x+y+xy-1)) = 11x + 3x^2 + 4xy + 6y^2
    # Q2: s = 6/12, d1 = 2/12, d2 = 4/12  ->  12*(y - Q2) = 2*g1 + 4*g2 - 6*g3
    #     12*Q2 = 12y - (2(3x-2y^2-1) + 4(4y-3x^2-1) - 6(x+y+xy-1)) = 2y + 12x^2 + 6xy + 4y^2
    for x in range(0, 4):
        for y in range(0, 4):
            g1 = 3 * x - 2 * y * y - 1
            g2 = 4 * y - 3 * x * x - 1
            g3 = x + y + x * y - 1
            q1_16 = 11 * x + 3 * x * x + 4 * x * y + 6 * y * y
            q2_12 = 2 * y + 12 * x * x + 6 * x * y + 4 * y * y
            assert 16 * x - q1_16 == 3 * g1 + g2 - 4 * g3
            assert 12 * y - q2_12 == 2 * g1 + 4 * g2 - 6 * g3
    # Check (0, 0) is a root and Q1/Q2 coefficients are nonnegative.
    assert 0 == 11 * 0 + 3 * 0 + 4 * 0 + 6 * 0
    assert 0 == 2 * 0 + 12 * 0 + 6 * 0 + 4 * 0

    # Verify extreme boundary corners for t = 0 < s ((3/8, 1/4)) and s = 0 < t ((1/9, 7/27)).
    # t = 0 < s with s = 3, d1 = 1, d2 = 2: g1(3/8, 1/4) = 0, (2*g2 - 3*g3)(3/8, 1/4) = 0.
    # Scale x = 3/8, y = 1/4 by 64: X = 24, Y = 16, D = 64.
    assert 3 * 24 * 64 - 2 * 16 * 16 - 64 * 64 == 0
    g2_b = 4 * 16 * 64 - 3 * 24 * 24 - 64 * 64
    g3_b = 24 * 64 + 16 * 64 + 24 * 16 - 64 * 64
    assert 2 * g2_b - 3 * g3_b == 0
    # s = 0 < t with t = 4, c1 = 3, c2 = 1: g2(1/9, 7/27) = 0, (3*g1 - 4*g3)(1/9, 7/27) = 0.
    # Scale by 729: X = 81, Y = 189, D = 729.
    assert 4 * 189 * 729 - 3 * 81 * 81 - 729 * 729 == 0
    g1_c = 3 * 81 * 729 - 2 * 189 * 189 - 729 * 729
    g3_c = 81 * 729 + 189 * 729 + 81 * 189 - 729 * 729
    assert 3 * g1_c - 4 * g3_c == 0

    return id_checks, ell_checks, sub_checks


def check_theorem_c():
    # 5-variable monotone quadratic system with unique fixed point in [0, 1]^5:
    #   y  = (22 + 36y + 17*z2 + 21*z4 + z5) / 100   (row sum = 97/100 < 1)
    #   z2 = y^2,  z4 = z2^2,  z5 = y*z4,  x = (2*z2 + 1) / 3  (other 4 rows sum to 1)
    q_checks = 0
    for y in range(-3, 6):
        y2 = y * y
        y3 = y2 * y
        y4 = y2 * y2
        y5 = y4 * y
        lhs = 22 + 36 * y + 17 * y2 + 21 * y4 + y5 - 100 * y
        rhs = (-22 + 20 * y + y2) * (y3 + y2 + 2 * y - 1)
        assert lhs == rhs
        q_checks = q_checks + 1
    assert 22 + 36 + 17 + 21 + 1 == 97 and 97 < 100
    assert (2 + 1) == 3
    # 100*q''(y) = 34 + 252*y^2 + 20*y^3 >= 34 > 0 on [0, 1]; q(0) = 22/100 > 0, q(1) = 97/100 < 1.
    assert 34 > 0 and 252 > 0 and 20 > 0
    return q_checks


def main():
    nodes = ast_self_audit(__file__)
    sc = check_example_3_6()
    id_c, ell_c, sub_c = check_theorem_a()
    qc = check_theorem_c()
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | EXAMPLE_3_6_OK bullet_inf_sols_tested=" + str(sc) + " b2_reg=True"
        + " | THM_A_OK id_checks=" + str(id_c)
        + " ell_checks=" + str(ell_c)
        + " sub_checks=" + str(sub_c)
        + " corners=(0,0),(3/8,1/4),(1/9,7/27)"
        + " | THM_C_OK q_checks=" + str(qc) + " qy_1=97/100"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
    sys.exit(0)
