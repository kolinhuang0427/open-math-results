"""Pure-integer algebraic verification script for Aichholzer et al. (JGAA 2015) Conjecture 1.

Scope disclaimer: This script verifies ONLY finite pure-integer polynomial identities,
rational-grid curvature inequalities, rational quadrangle witnesses, and the unrestricted-domain
non-convexity witness (via exact rational intersection y = -43/122 < 0). It is NOT a formal
proof (e.g., Lean 4) of the continuous/topological theorem in `PROOF.md`.
"""

import ast
import pathlib


def verify_ast_clean():
    src = pathlib.Path(__file__).read_text()
    tree = ast.parse(src)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    banned_binops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    banned_names = {"float", "complex", "Fraction", "Decimal", "math", "cmath", "eval", "exec"}
    banned_attrs = {"sqrt", "sin", "cos", "tan", "acos", "asin", "atan", "atan2", "pi", "e"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module)
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if isinstance(node.op, banned_binops):
                raise AssertionError(f"banned binop: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            if isinstance(node.op, banned_binops):
                raise AssertionError(f"banned augop: {type(node.op).__name__}")
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts += 1
            elif type(node.value).__name__ == "complex":
                cconsts += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad_names += 1
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            bad_attrs += 1
    assert sorted(imports) == ["ast", "pathlib"], imports
    assert fconsts == 0 and cconsts == 0 and open_calls == 0
    assert bad_names == 0 and bad_attrs == 0
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} "
        f"binops={sorted(binops)} augops={sorted(augops)} unops={sorted(unops)} "
        f"fconsts={fconsts} cconsts={cconsts} open_calls={open_calls} "
        f"bad_names={bad_names} bad_attrs={bad_attrs} nodes={nodes}"
    )


def verify_mobius_discriminant_identity():
    cnt = 0
    for d in (1, 2, 3):
        for xn in (-3, -1, 0, 1, 2, 4):
            for yn in (-2, 0, 1, 3):
                for st, ct in ((0, 1), (1, 0), (3, 4), (-5, 12), (8, -15)):
                    nt = st * st + ct * ct
                    for sp, cp in ((0, 1), (1, 0), (4, 3), (-12, 5), (-7, -24)):
                        np_ = sp * sp + cp * cp
                        aq = st * np_
                        bq = st * ((2 * xn - d) * cp + 2 * yn * sp) + d * ct * sp
                        cq = st * (xn * xn + yn * yn - xn * d) + d * yn * ct
                        g = (d - 2 * xn) * st * sp + 2 * yn * st * cp + d * ct * cp
                        lhs = bq * bq - 4 * aq * cq
                        rhs = d * d * nt * np_ - g * g
                        assert lhs == rhs, (d, xn, yn, st, ct, sp, cp, lhs, rhs)
                        cnt += 1
    # Verify G = 2 * st * H_b(O_a; p) (clearing 2*st*d):
    for d in (1, 2, 5):
        for xn, yn in ((-4, 3), (1, -2), (3, 7)):
            for st, ct in ((1, 0), (3, 4), (-5, 12)):
                for sp, cp in ((0, 1), (5, -12), (-3, 4)):
                    lhs = sp * (d * st - 2 * st * xn) - cp * (-d * ct - 2 * st * yn)
                    rhs = (d - 2 * xn) * st * sp + 2 * yn * st * cp + d * ct * cp
                    assert lhs == rhs
    return cnt


def verify_svd_and_lambda_bounds():
    cnt = 0
    for d in (1, 2, 3):
        for u in range(-7, 8):
            for v in range(-5, 6):
                au = -u if u < 0 else u
                a_val = (au + d) * (au + d) + v * v
                b_val = (au - d) * (au - d) + v * v
                assert a_val + b_val == 2 * (u * u + v * v + d * d)
                assert a_val - b_val == 4 * d * au
                lhs = 4 * a_val * b_val - (a_val + b_val - 4 * d * d) * (a_val + b_val - 4 * d * d)
                rhs = 16 * d * d * v * v
                assert lhs == rhs, (d, u, v, lhs, rhs)
                if v == 0 and au <= d:
                    assert a_val + b_val - 4 * d * d <= 0
                if v == 0 and au > d:
                    assert (au + d) - (au - d) == 2 * d
                    assert (au + d) + (au - d) == 2 * au > 2 * d
                cnt += 1
    return cnt


def verify_curvature_positivity():
    checked = 0
    case1 = 0
    case2 = 0
    case3 = 0
    d = 5
    dd = d * d
    for l1 in range(1, 16):
        m = l1 * d
        mm = m * m
        for l2 in range(1, l1 + 1):
            if l1 - l2 > d or l1 + l2 <= d:
                continue
            for xn in range(-d + 1, d + 1):
                yn = dd - l2 * xn
                if yn <= -m or yn >= m:
                    continue
                xm = l1 * xn
                f_sc = l1 * xm * (mm - yn * yn) + l2 * yn * (mm - xm * xm)
                assert f_sc > 0, (l1, l2, xn, yn, f_sc)
                checked += 1
                if xm >= 0 and yn >= 0:
                    case1 += 1
                elif xm < 0:
                    case2 += 1
                    s = -xm
                    assert 0 < s < m and yn > 0
                    assert l1 * yn == d * m + l2 * s
                    gap = l2 * (m - s) - l1 * (m - yn)
                    assert gap == m * (d - (l1 - l2))
                    assert gap >= 0
                    assert l1 * (yn - s) == d * m - (l1 - l2) * s
                    assert l1 * (yn - s) >= d * (m - s) > 0
                    assert f_sc == l2 * (m - s) * m * (yn - s) + s * (m + yn) * gap
                else:
                    case3 += 1
                    r = -yn
                    assert 0 < r < m and xm > 0
                    if xm == m:
                        assert f_sc == l1 * m * (mm - r * r) > 0
                    else:
                        gap = l1 * (m - r) - l2 * (m - xm)
                        assert gap == m * (d + (l1 - l2))
                        assert gap > 0
                        assert l2 * (xm - r) == d * m + (l1 - l2) * r
                        assert l2 * (xm - r) > 0
                        assert f_sc == l1 * (m - r) * m * (xm - r) + r * (m + xm) * gap
    assert checked > 500 and case1 > 0 and case2 > 0 and case3 > 0
    return (checked, case1, case2, case3)


def verify_mode_minus_minus_identity():
    cnt = 0
    for c1 in (1, 2, 3):
        for c2 in (1, 2, 4):
            for u_a in (-4, -2, 0, 1, 3):
                for u_b in (-3, -1, 1, 2, 4):
                    for u_d in (-3, 0, 2, 5):
                        pr, pi = c1 * u_a, -c1
                        qr, qi = c1 * u_b, -c1
                        rr, ri = c2 * u_d, -c2
                        ar, ai = pr - qr, qi - pi
                        br, bi = pr - rr, pi - ri
                        cr, ci = qr * rr + qi * ri, qi * rr - qr * ri
                        abr, abi = ar * br - ai * bi, ar * bi + ai * br
                        lhs = abr * ci + abi * cr
                        rhs = (
                            c1
                            * c1
                            * c2
                            * (u_a - u_b)
                            * ((c2 - c1) * (u_d * u_d + 1) + c1 * (u_a - u_d) * (u_b - u_d))
                        )
                        assert lhs == rhs, (c1, c2, u_a, u_b, u_d, lhs, rhs)
                        cnt += 1
    contra = 0
    for c1 in (1, 2, 3):
        for c2 in (1, 2, 3):
            for u_a in (-3, -1):
                for u_b in (0, 1):
                    for u_c in (1, 2):
                        for u_d in (3, 4):
                            if not (u_a < u_b <= u_c < u_d):
                                continue
                            f1 = (c1 - c2) * (u_a * u_a + 1) + c2 * (u_c - u_a) * (u_d - u_a)
                            f2 = (c2 - c1) * (u_d * u_d + 1) + c1 * (u_a - u_d) * (u_b - u_d)
                            assert f1 > 0 or f2 > 0
                            contra += 1
    return (cnt, contra)


def verify_mode_plus_minus_intercept():
    cnt = 0
    for t in range(1, 9):
        for w in range(1, 9):
            if t == w:
                continue
            xc = -2 * t * (1 + w * w)
            yc = 2 * t * t * (1 + w * w)
            xd = 2 * w * (1 + t * t)
            yd = 2 * w * w * (1 + t * t)
            scale = (1 + t * t) * (1 + w * w)
            lhs = (xd - xc) * (-yc) * (t - w)
            rhs = (yd - yc) * (2 * t * w * scale - xc * (t - w))
            assert lhs == rhs, (t, w, lhs, rhs)
            assert (yc - yd) == 2 * (t - w) * (t + w)
            if t > w:
                assert yc > yd and 2 * t * w * scale * (t - w) > 0
            else:
                assert yc < yd and 2 * t * w * scale * (t - w) < 0
            cnt += 1
    rcnt = 0
    for tn, td in ((1, 3), (1, 2), (2, 3), (3, 2), (5, 2)):
        for wn, wd in ((1, 5), (1, 3), (1, 2), (4, 3)):
            if tn * wn >= td * wd or tn * wd == wn * td:
                continue
            sc_c = td * (wd * wd + wn * wn)
            sc_d = wd * (td * td + tn * tn)
            xc = -2 * tn * sc_c * td * wd
            yc = 2 * tn * tn * (wd * wd + wn * wn) * td * wd
            xd = 2 * wn * sc_d * td * wd
            yd = 2 * wn * wn * (td * td + tn * tn) * td * wd
            xq_num = 2 * tn * wn * td * wd * (td * td + tn * tn) * (wd * wd + wn * wn)
            xq_den = tn * wd - wn * td
            assert (xd - xc) * (-yc) * xq_den == (yd - yc) * (xq_num - xc * xq_den)
            assert (yc - yd) == 2 * td * wd * (tn * wd - wn * td) * (tn * wd + wn * td)
            rcnt += 1
    return (cnt, rcnt)


def verify_rational_quad_examples():
    # 1. Unit square A=(0,0), B=(1,0), C=(1,1), D=(0,1):
    #    z = -1 + 0i, u = 3, v = 0 => L1 = 2, L2 = 1 (concyclic).
    #    Verify G(0, 0) = +1, G(pi/2, pi/2) = +1, G(-pi/2, pi/2) = -1 (scaled by 2):
    assert 3 * 1 * 1 + 0 + 1 * (-1) == 2
    assert 3 * 1 * 1 + 0 + (-1) * 1 == 2
    assert 3 * (-1) * 1 + 0 + 1 * 1 == -2

    # 2. Exact unrestricted-domain non-convexity witness on rectangle 2 x 1/2:
    #    A=(0,0), B=(2,0), C=(2,1/2), D=(0,1/2); half-chord = 1, height h = 1/2.
    #    Fix alpha = -pi + eps1 with tan(eps1/2) = 1/10 (in (-pi, 0)):
    #      cot(eps1) = (100 - 1)/20 = 99/20, csc(eps1) = (100 + 1)/20 = 101/20.
    #      C_a has center (1, -99/20), radius R_a = 101/20; arc AB(alpha) = C_a ∩ {y <= 0}.
    assert (10 * 10 - 1) == 99 and (10 * 10 + 1) == 101 and (2 * 10) == 20
    #    Verify A=(0,0) and B=(2,0) lie on C_a (scaled by 20: (X-20)^2 + (Y+99)^2 == 101^2):
    assert (0 - 20) * (0 - 20) + (0 + 99) * (0 + 99) == 101 * 101
    assert (40 - 20) * (40 - 20) + (0 + 99) * (0 + 99) == 101 * 101

    #    p1: beta1 = pi - delta1, tan(delta1/2) = 1/20 (outside B_2, negative corner angles at C,D):
    #      cot(delta1) = 399/40, csc(delta1) = 401/40.
    #      C_b1 has center (1, 1/2 - 399/40) = (1, -379/40), radius R_b1 = 401/40.
    assert (20 * 20 - 1) == 399 and (20 * 20 + 1) == 401 and (2 * 20) == 40
    #      Verify C=(2, 1/2) and D=(0, 1/2) lie on C_b1 (scaled by 40: C'=(80,20), D'=(0,20)):
    assert (80 - 40) * (80 - 40) + (20 + 379) * (20 + 379) == 401 * 401
    assert (0 - 40) * (0 - 40) + (20 + 379) * (20 + 379) == 401 * 401
    #      Center distance d1 = 181/40 < 199/40 = R_b1 - R_a => C_a strictly inside C_b1 (DISJOINT):
    ya1, ra1 = -198, 202
    yb1, rb1 = -379, 401
    d1 = ya1 - yb1
    assert d1 == 181 and rb1 - ra1 == 199 and d1 < rb1 - ra1

    #    p3: beta3 = eps1, tan(eps1/2) = 1/10 (inside B_2 since 1/10 < 1 => beta3 < pi/2):
    #      C_b3 has center (1, 1/2 + 99/20) = (1, 109/20), radius R_b3 = 101/20.
    #      Verify C=(2, 1/2) and D=(0, 1/2) lie on C_b3 (scaled by 20: C'=(40,10), D'=(0,10)):
    assert (40 - 20) * (40 - 20) + (10 - 109) * (10 - 109) == 101 * 101
    assert (0 - 20) * (0 - 20) + (10 - 109) * (10 - 109) == 101 * 101
    #      Center distance d3 = 208/20 > 202/20 = R_a + R_b3 => externally separated (DISJOINT):
    ya3, ra3 = -99, 101
    yb3, rb3 = 109, 101
    d3 = yb3 - ya3
    assert d3 == 208 and ra3 + rb3 == 202 and d3 > ra3 + rb3

    #    p2: beta2 = pi - delta2, tan(delta2/2) = 1/5 (exact (5, 12, 13) triple):
    #      Check strict angle ordering beta3 < beta2 < beta1:
    #        tan(eps1/2) = 1/10 < 1 => eps1 < pi/2;
    #        tan(delta1/2) = 1/20 < 1/5 = tan(delta2/2) < 1 => delta1 < delta2 < pi/2
    #        => pi/2 < pi - delta2 < pi - delta1, i.e., beta3 < pi/2 < beta2 < beta1!
    assert 1 < 10 and 1 * 5 < 1 * 20 and 1 < 5
    #      cot(delta2) = (25 - 1)/10 = 12/5 = 48/20, csc(delta2) = (25 + 1)/10 = 13/5 = 52/20.
    #      C_b2 has center (1, 1/2 - 12/5) = (1, -19/10) = (1, -38/20), radius R_b2 = 52/20.
    assert (5 * 5 - 1) == 24 and (5 * 5 + 1) == 26 and (2 * 5) == 10
    assert 24 * 2 == 48 and 26 * 2 == 52
    assert 10 - 48 == -38
    #      Verify C'=(40,10) and D'=(0,10) lie on C_b2' (center (20, -38), radius 52):
    assert (40 - 20) * (40 - 20) + (10 + 38) * (10 + 38) == 52 * 52
    assert (0 - 20) * (0 - 20) + (10 + 38) * (10 + 38) == 52 * 52
    #      Exact radical-axis y-coordinate of C_a' ∩ C_b2' (scaled by 20):
    #        (Y + 99)^2 - (Y + 38)^2 = 101^2 - 52^2  <=>  61 * (2Y + 137) = 7497  <=>  Y = -430/61.
    #      Check in exact integers (scale all coords by 20*61 = 1220):
    #        center_a'' = (1220, -6039), R_a'' = 6161
    #        center_b2'' = (1220, -2318), R_b2'' = 3172
    #        Y'' = -430 (i.e. y = -430/1220 = -43/122 < 0!)
    ya_pp, ra_pp = -99 * 61, 101 * 61
    yb_pp, rb_pp = -38 * 61, 52 * 61
    y_pp = -430
    assert (101 * 101 - 52 * 52) == 7497
    assert 61 * (2 * y_pp + 137 * 61) == 7497 * 61
    dx_sq_a = ra_pp * ra_pp - (y_pp - ya_pp) * (y_pp - ya_pp)
    dx_sq_b = rb_pp * rb_pp - (y_pp - yb_pp) * (y_pp - yb_pp)
    assert dx_sq_a == dx_sq_b == 6497040 and dx_sq_a > 0
    #      Strict arc membership on BOTH open circular arcs:
    #        arc AB(alpha) = C_a ∩ {y <= 0}; arc CD(beta2) = C_b2 ∩ {y <= 1/2} (since beta2 in (0, pi)).
    #        At y'' = -430: y'' < 0 (strictly inside open arc AB) AND y'' < 610 (strictly inside open arc CD)!
    assert y_pp < 0 and y_pp < 10 * 61
    return "SQUARE_G_OK RECT_UNRESTRICTED_CE_OK"


def main():
    ast_line = verify_ast_clean()
    disc_cnt = verify_mobius_discriminant_identity()
    svd_cnt = verify_svd_and_lambda_bounds()
    curv = verify_curvature_positivity()
    mm = verify_mode_minus_minus_identity()
    pm = verify_mode_plus_minus_intercept()
    ex = verify_rational_quad_examples()
    print(ast_line)
    print(f"MOBIUS_DISC_ID_OK cases={disc_cnt}")
    print(f"SVD_LAMBDA_BOUNDS_OK cases={svd_cnt}")
    print(f"CURVATURE_F_POS_OK checked={curv[0]} c1={curv[1]} c2={curv[2]} c3={curv[3]}")
    print(f"MODE_MM_ID_OK ids={mm[0]} contras={mm[1]}")
    print(f"MODE_PM_INTERCEPT_OK ints={pm[0]} rats={pm[1]}")
    print(f"RATIONAL_EXAMPLES_OK {ex} ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
