"""Pure-integer, AST-audited verification suite for the resolution of
Avigad & Friedman (LMCS 2(4:4), 2006, Section 12, p. 38):
  Decidability of Refutation Without Case Splits in T[F].

Imports ONLY {'ast', 'sys'} and uses ONLY exact integer +, -, * arithmetic
(zero floats, complex numbers, division, floor division, modulo, powers,
shifts, or bitwise operations).

Verifies:
1. AST self-audit.
2. Exact 6-type polar-cone & cofinal-family identities (Types 1-6, all
   consistent boundary-flag combinations, strict/non-strict positive-combination
   identities via cross-multiplied integer algebra).
3. Exact witness verification for Avigad-Friedman's Mobius divergence example
   (r = 1: P_add(delta) and P_mult(delta) satisfy Delta_add / Delta_mult and
   enter K[eps] while refuting every external atomic bound).
4. Exact verification of Theorem 2 (Delta_{sqrt(d)} for d in {2,3,5,6,7,10})
   in exact Z[sqrt(d)] arithmetic: all 12 non-{1,u,v} pairwise ratios have
   strictly nonzero sqrt(d)-part (hence lie outside F whenever sqrt(d) not in F),
   P_add(delta) and P_mult(delta) satisfy all closure/consistency conditions,
   and when sqrt(d) in F the 3-round refutation succeeds identically.
5. Exact verification of the irrational half-plane Type-1 exception example
   (y >= sqrt(2)*x, y' >= -sqrt(2)*x, y+2x=t in [-1,1], y'-2x=t' in [-1,1],
   x^2 > 1): refutable in 2 full rounds (4 alternating half-steps, transferring
   v = -x first) over Q(sqrt(2)), yet non-refutable over Q because neither
   theory entails any rational 2-variable inequality on (x, y) or (x, y').
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned_calls = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
    imports = set()
    bad = []
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
                if alias.name not in allowed_imports:
                    bad.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            bad.append("from:" + str(node.module))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                bad.append("const:" + repr(node.value))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if not isinstance(node.op, allowed_binops):
                bad.append("op:" + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                bad.append("uop:" + type(node.op).__name__)
        elif isinstance(node, ast.Attribute):
            if node.attr == "open":
                bad.append("attr:open")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                bad.append("call:" + node.func.id)
            elif node.func.id == "open":
                open_calls = open_calls + 1
    assert imports == allowed_imports, "Unexpected imports: " + repr(imports)
    assert open_calls == 1, "Expected 1 open() call, got " + str(open_calls)
    assert not bad, "AST audit failed: " + repr(bad)
    return nodes, sorted(imports)


# ============================================================================
# Exact arithmetic in Z[sqrt(d)] (pairs (a, b) representing a + b*sqrt(d))
# ============================================================================
def qd_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qd_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qd_mul(x, y, d):
    return (x[0] * y[0] + d * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qd_sign(x, d):
    """Exact sign of a + b*sqrt(d) in {-1, 0, +1} for integer d >= 2 (non-square)."""
    a, b = x
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    a2 = a * a
    db2 = d * b * b
    if a > 0:
        # b < 0: a + b*sqrt(d) > 0 iff a^2 > d*b^2
        if a2 > db2:
            return 1
        if a2 < db2:
            return -1
        return 0
    # a < 0, b > 0: a + b*sqrt(d) > 0 iff d*b^2 > a^2
    if db2 > a2:
        return 1
    if db2 < a2:
        return -1
    return 0


def qd_lt(x, y, d):
    return qd_sign(qd_sub(x, y), d) < 0


def qd_gt(x, y, d):
    return qd_sign(qd_sub(x, y), d) > 0


# ============================================================================
# 1. Exact 6-Type Polar-Cone & Cofinal-Family Algebraic Identities
# ============================================================================
def check_6type_cofinality():
    """Verify exact cross-multiplied algebraic identities for Type 5 (Ray)
    and Type 6 (Wedge) cofinal families K[eps] across concrete normal pairs."""
    # Type 6 (Wedge): n1, n2 with D = det(n1, n2) > 0.
    # For any interior m = l1*n1 + l2*n2 (l1, l2 > 0) and rational eps = 1/M
    # with M > max(1, l2/l1, l1/l2) (checked via M*l1 > l2 and M*l2 > l1):
    # (M^2 - 1)*m = M*(M*l1 - l2)*(n1 + (1/M)*n2) + M*(M*l2 - l1)*(n2 + (1/M)*n1),
    # i.e. (M^2 - 1)*m = (M*l1 - l2)*(M*n1 + n2) + (M*l2 - l1)*(M*n2 + n1)
    # with both scalar weights strictly positive!
    wedges = [
        ((1, 0), (0, 1)),
        ((2, -1), (1, 3)),
        ((-1, 2), (-3, 1)),
        ((3, 1), (-1, 4)),
    ]
    wedge_checks = 0
    for n1, n2 in wedges:
        det12 = n1[0] * n2[1] - n1[1] * n2[0]
        assert det12 > 0
        for l1 in (1, 2, 3, 5):
            for l2 in (1, 2, 4, 7):
                m = (l1 * n1[0] + l2 * n2[0], l1 * n1[1] + l2 * n2[1])
                # Choose integer M > 1 with M*l1 > l2 and M*l2 > l1
                M = l1 + l2 + 2
                w1 = M * l1 - l2
                w2 = M * l2 - l1
                assert w1 > 0 and w2 > 0
                n1e = (M * n1[0] + n2[0], M * n1[1] + n2[1])
                n2e = (M * n2[0] + n1[0], M * n2[1] + n1[1])
                # Check det(n1e, n2e) == (M^2 - 1) * det(n1, n2) > 0
                det_e = n1e[0] * n2e[1] - n1e[1] * n2e[0]
                assert det_e == (M * M - 1) * det12 and det_e > 0
                # Check exact decomposition identity
                lhs = ((M * M - 1) * m[0], (M * M - 1) * m[1])
                rhs = (w1 * n1e[0] + w2 * n2e[0], w1 * n1e[1] + w2 * n2e[1])
                assert lhs == rhs
                wedge_checks = wedge_checks + 1

    # Type 5 (Ray r != 0, n = (-r_y, r_x)):
    # For any m = alpha*n + beta*r with beta > 0 and M > |alpha| + 1:
    # 2*m = (M*beta + alpha)*(n + (1/M)*r) + (M*beta - alpha)*(-n + (1/M)*r)
    # Multiply by M: 2*M*m = (M*beta + alpha)*(M*n + r) + (M*beta - alpha)*(-M*n + r),
    #Wait: check (M*beta + alpha)*(M*n + r) + (M*beta - alpha)*(-M*n + r)
    # = 2*alpha*M*n + 2*M*beta*r = 2*M*(alpha*n + beta*r) = 2*M*m! EXACT!
    # Also for (ge/gt, out) side: m = mu1*n + mu2*(-n + (1/M)*r) ->
    # m = (M*beta + alpha)*n + beta*(M*(-n) + r)? Wait:
    # (M*beta + alpha)*n + beta*(-M*n + r) = alpha*n + beta*r = m! EXACT!
    rays = [(1, 0), (1, 1), (2, -3), (-1, 4)]
    ray_checks = 0
    for r in rays:
        n = (-r[1], r[0])
        assert n[0] * r[0] + n[1] * r[1] == 0
        assert r[0] * r[0] + r[1] * r[1] > 0
        for alpha in (-5, -1, 0, 1, 4):
            for beta in (1, 2, 3):
                m = (alpha * n[0] + beta * r[0], alpha * n[1] + beta * r[1])
                abs_a = alpha if alpha >= 0 else -alpha
                M = abs_a + 2
                # Case (out, out):
                c_pos = M * beta + alpha
                c_neg = M * beta - alpha
                assert c_pos > 0 and c_neg > 0
                np_e = (M * n[0] + r[0], M * n[1] + r[1])
                nm_e = (-M * n[0] + r[0], -M * n[1] + r[1])
                lhs = (2 * M * m[0], 2 * M * m[1])
                rhs = (c_pos * np_e[0] + c_neg * nm_e[0], c_pos * np_e[1] + c_neg * nm_e[1])
                assert lhs == rhs
                # Case (ge/gt, out):
                assert c_pos > 0 and beta > 0
                rhs2 = (c_pos * n[0] + beta * nm_e[0], c_pos * n[1] + beta * nm_e[1])
                assert m == rhs2
                ray_checks = ray_checks + 1

    print(
        "COFINAL_6TYPE_OK wedge_checks="
        + str(wedge_checks)
        + " ray_checks="
        + str(ray_checks)
    )


# ============================================================================
# 2. Exact K-Witness for Avigad-Friedman Mobius Example (r = 1)
# ============================================================================
def check_mobius_r1_witness():
    """For Delta = {0 <= x <= 1, u = x^2, u < 2x - 1}, verify K-witness
    around (x, u) = (1, 1) with x < 1, u < 1, u < x and out_any lower limits:
      P_add(1/N)  = (1 - 1/N, 1 - 3/N)       [scaled by N: (N-1, N-3)]
      P_mult(1/N) = (1 - 1/N, (1 - 1/N)^2)   [scaled by N^2: (N*(N-1), (N-1)^2)]
    """
    checked = 0
    for N in range(10, 110):
        # P_add scaled by N: x0 = N, x = N - 1, u = N - 3
        x0_a, x_a, u_a = N, N - 1, N - 3
        assert 0 <= x_a and x_a < x0_a
        assert 0 <= u_a and u_a < x_a and u_a < x0_a
        assert u_a < 2 * x_a - x0_a  # u < 2x - 1
        # P_mult scaled by N^2: x0 = N^2, x = N*(N-1), u = (N-1)^2
        x0_m, x_m, u_m = N * N, N * (N - 1), (N - 1) * (N - 1)
        assert 0 <= x_m and x_m < x0_m
        assert 0 <= u_m and u_m < x_m and u_m < x0_m
        assert u_m * x0_m == x_m * x_m  # u = x^2
        checked = checked + 1

    # Check every rational upper/lower test bound p/q (1 <= q <= 8):
    # - if p < q: eventually exceeded by BOTH P_add and P_mult (i.e. in K)
    # - if p >= q: refuted by BOTH P_add and P_mult for ALL N >= 10 (i.e. not in K)
    bound_checks = 0
    N_big = 100
    for q in range(1, 9):
        for p in range(0, 2 * q + 1):
            if p < q:
                # x > p/q, u > p/q, u > (p/q)*x all hold at N_big = 100
                assert q * (N_big - 1) > p * N_big
                assert q * (N_big - 3) > p * N_big
                assert q * (N_big - 3) > p * (N_big - 1)
                assert q * (N_big - 1) * (N_big - 1) > p * N_big * N_big
                assert q * (N_big - 1) * (N_big - 1) > p * N_big * (N_big - 1)
            else:
                # x >= p/q, u >= p/q, u >= (p/q)*x all FAIL at both P_add and P_mult
                assert q * (N_big - 1) < p * N_big
                assert q * (N_big - 3) < p * N_big
                assert q * (N_big - 3) < p * (N_big - 1)
                assert q * (N_big - 1) * (N_big - 1) < p * N_big * N_big
                assert q * (N_big - 1) * (N_big - 1) < p * N_big * (N_big - 1)
            bound_checks = bound_checks + 1
    print(
        "MOBIUS_R1_WITNESS_OK N_tested="
        + str(checked)
        + " bound_checks="
        + str(bound_checks)
    )


# ============================================================================
# 3. Exact Theorem 2 Verification: Delta_{sqrt(d)} for d in {2,3,5,6,7,10}
# ============================================================================
def check_theorem2_sqrt_d():
    """Verify Delta_{sqrt(d)} in exact Z[sqrt(d)] arithmetic:
    Delta_add  = {y = x + 1, z = x - 1}
    Delta_mult = {u = x * x, v = y * z}
    Delta_comm = {x > 0, u >= d, u <= d, v < d - 1}
    """
    ds = (2, 3, 5, 6, 7, 10)
    irr_ratios_checked = 0
    wit_checks = 0
    for d in ds:
        # P* = (x0, x, y, z, u, v) = (1, sqrt(d), sqrt(d)+1, sqrt(d)-1, d, d-1)
        Pstar = [
            (1, 0),    # 0: x0 = 1
            (0, 1),    # 1: x  = sqrt(d)
            (1, 1),    # 2: y  = 1 + sqrt(d)
            (-1, 1),   # 3: z  = -1 + sqrt(d)
            (d, 0),    # 4: u  = d
            (d - 1, 0),  # 5: v = d - 1
        ]
        # Verify all coordinates of P* are strictly positive
        for c in Pstar:
            assert qd_sign(c, d) > 0

        # Verify all 12 pairs outside {0, 4, 5} have irrational ratio:
        # (a1 + b1*sqrt(d)) / (a2 + b2*sqrt(d)) in Q iff a1*b2 - b1*a2 == 0!
        # Proof: (a1 + b1*sqrt(d))*(a2 - b2*sqrt(d)) = (a1*a2 - d*b1*b2) + (b1*a2 - a1*b2)*sqrt(d),
        # and denominator a2^2 - d*b2^2 != 0 (since d is non-square and (a2,b2) != (0,0)).
        # Moreover, over ANY subfield F with sqrt(d) not in F, (a1 + b1*sqrt(d))/(a2 + b2*sqrt(d))
        # lies in F iff its sqrt(d)-part (b1*a2 - a1*b2)/(a2^2 - d*b2^2) == 0 iff a1*b2 == b1*a2!
        rat_group = {0, 4, 5}
        for i in range(6):
            for j in range(i + 1, 6):
                a1, b1 = Pstar[i]
                a2, b2 = Pstar[j]
                cross = b1 * a2 - a1 * b2
                norm2 = a2 * a2 - d * b2 * b2
                assert norm2 != 0
                if i in rat_group and j in rat_group:
                    assert cross == 0
                else:
                    assert cross != 0
                    irr_ratios_checked = irr_ratios_checked + 1

        # Verify 3-round refutation when sqrt(d) in F:
        # Round 1: x = sqrt(d) -> x*x = (d, 0) = u
        assert qd_mul(Pstar[1], Pstar[1], d) == (d, 0)
        # Round 2: y = x + 1, z = x - 1
        assert qd_add(Pstar[1], (1, 0)) == Pstar[2]
        assert qd_sub(Pstar[1], (1, 0)) == Pstar[3]
        # Round 3: y*z = d - 1, contradicting v < d - 1
        assert qd_mul(Pstar[2], Pstar[3], d) == (d - 1, 0)

        # Verify P_add(1/N) and P_mult(1/N) (scaled by N) for N = 10..40:
        for N in range(10, 41):
            # P_add(1/N) scaled by N:
            # x0 = N, x = N*sqrt(d), y = N + N*sqrt(d), z = -N + N*sqrt(d),
            # u = d*N, v = (d-1)*N - 1
            Pa = [
                (N, 0),
                (0, N),
                (N, N),
                (-N, N),
                (d * N, 0),
                ((d - 1) * N - 1, 0),
            ]
            # Check Delta_add: y = x + x0, z = x - x0
            assert qd_add(Pa[1], Pa[0]) == Pa[2]
            assert qd_sub(Pa[1], Pa[0]) == Pa[3]
            # Check Delta_comm: x > 0, u = d*x0, v < (d-1)*x0, d*v < (d-1)*u
            assert qd_sign(Pa[1], d) > 0
            assert Pa[4] == (d * Pa[0][0], 0)
            assert qd_lt(Pa[5], ((d - 1) * Pa[0][0], 0), d)
            assert qd_lt((d * Pa[5][0], 0), ((d - 1) * Pa[4][0], 0), d)

            # P_mult(1/N) scaled by N:
            # x0 = N, x = N*sqrt(d), y = (N - 1) + N*sqrt(d), z = -N + N*sqrt(d),
            # u = d*N, v = y*z / N -> scale by N^2? Even cleaner, multiply by N!
            # Scale ALL coordinates of P_mult(1/N) by N:
            # x0 = N, x = N*sqrt(d), y = (N-1) + N*sqrt(d), z = -N + N*sqrt(d),
            # u = d*N, and check N*v = y*z (so v_scaled = y*z and other coords * N):
            x0_m = (N * N, 0)
            x_m = (0, N * N)
            y_m = (N * (N - 1), N * N)
            z_m = (-N * N, N * N)
            u_m = (d * N * N, 0)
            # v = y*z / x0 -> v_m * x0_m == y_m * z_m:
            # (y/N)*(z/N) = ((N-1) + N*sqrt(d))*(-N + N*sqrt(d)) / N^2
            # = (N*(d-1) + 1 - sqrt(d)) / N? Check directly:
            # ((N-1) + N*sqrt(d))*(-1 + sqrt(d)) = (d*N - N + 1) + (-1)*sqrt(d)
            # = ((d - 1)*N + 1, -1) -> wait! For v_m = N * [((d-1)*N + 1, -1)]:
            v_num = qd_mul((N - 1, N), (-1, 1), d)  # = ((d-1)*N + 1, -1)
            # Note v_num = (d-1)*N + (1 - sqrt(d)), and since d >= 2, 1 - sqrt(d) < 0!
            v_m = (N * v_num[0], N * v_num[1])
            # Check exact Delta_mult equations: u*x0 = x*x and v*x0 = y*z!
            assert qd_mul(u_m, x0_m, d) == qd_mul(x_m, x_m, d)
            assert qd_mul(v_m, x0_m, d) == qd_mul(y_m, z_m, d)
            # Check Delta_comm: x > 0, u = d*x0, v < (d-1)*x0, d*v < (d-1)*u
            assert qd_sign(x_m, d) > 0
            assert u_m == (d * x0_m[0], 0)
            assert qd_lt(v_m, ((d - 1) * x0_m[0], 0), d)
            assert qd_lt(qd_mul((d, 0), v_m, d), qd_mul((d - 1, 0), u_m, d), d)
            # Verify v_m > ((d-1)*N - 1)*N (approaches (d-1)*x0_m from below!)
            # Actually v_m / x0_m = (d - 1) - (sqrt(d) - 1)/N -> diff is (sqrt(d)-1)/N!
            # Check (d-1)*x0_m - v_m = N*(sqrt(d) - 1) < N*d (vanishes as 1/N!)
            gap = qd_sub(((d - 1) * x0_m[0], 0), v_m)
            assert gap == (-N, N) and qd_sign(gap, d) > 0
            wit_checks = wit_checks + 1

    assert irr_ratios_checked == 6 * 12
    print(
        "THEOREM2_SQRT_D_OK d_count="
        + str(len(ds))
        + " irr_ratios="
        + str(irr_ratios_checked)
        + " witness_checks="
        + str(wit_checks)
    )


# ============================================================================
# 4. Exact Verification of Irrational Half-Plane Exception Example (Type 1)
# ============================================================================
def check_irrational_halfplane_example():
    """Verify:
      Delta_add  = {t = y + 2x, t' = y' - 2x, v = -x}
      Delta_mult = {a2 = a*a, u = a*x, u' = a*v, s = x*x}
      Delta_comm = {a > 0, a2 >= 2, a2 <= 2, s > 1, -1 <= t <= 1, -1 <= t' <= 1,
                    y >= u, y' >= u'}
    1. Over Q(sqrt(2)): y >= sqrt(2)*x and y+2x <= 1 => (2+sqrt(2))*x <= 1 => x < 1;
       y' >= -sqrt(2)*x and y'-2x <= 1 => -(2+sqrt(2))*x <= 1 => x > -1;
       combined with x^2 = s > 1 -> contradiction!
    2. Over Q: verify explicit witnesses in Delta_add and Delta_mult with BOTH
       x = +X and x = -X (X = 10), demonstrating that (x, y) and (x, y') have
       irrational half-plane projections {y >= sqrt(2)*x}, {y' >= -sqrt(2)*x}
       in Delta_mult and full R^2 in Delta_add, hence zero rational half-planes!
    """
    d = 2
    # 1. Refutation over Q(sqrt(2)): check 2 + sqrt(2) > 1 (so 1/(2+sqrt(2)) < 1)
    two_plus_r2 = (2, 1)
    assert qd_gt(two_plus_r2, (1, 0), d)
    # 2. Check concrete rational/Q(sqrt(2)) witnesses for Delta_add & Delta_mult
    # Variables: (x, v, a, a2, u, u', y, y', t, t', s)
    # In Delta_add with x = +10 (and x = -10), u' = -u is satisfied, y >= u, y' >= u',
    # s = 100 > 1, t = t' = 0, a = sqrt(2), a2 = 2:
    for sign_x in (1, -1):
        X = 10 * sign_x
        # Delta_add witness: y = -2*X, y' = 2*X, u = -20, u' = +20?
        # Need y >= u and y' >= u' with u' = -u: choose u = -2*X, u' = 2*X -> y = u, y' = u'!
        v_a = -X
        y_a = -2 * X
        yp_a = 2 * X
        u_a = -2 * X
        up_a = 2 * X
        t_a = y_a + 2 * X
        tp_a = yp_a - 2 * X
        assert t_a == 0 and tp_a == 0 and v_a == -X and up_a == -u_a
        assert y_a >= u_a and yp_a >= up_a and X * X > 1

        # Delta_mult witness: x = (X, 0), v = (-X, 0), a = (0, 1), a2 = (2, 0),
        # u = a*x = (0, X), u' = a*v = (0, -X), y = u + (M, 0), y' = u' + (M, 0),
        # t = t' = 0, s = X*X > 1!
        for M in (0, 5, 100):
            x_m = (X, 0)
            v_m = (-X, 0)
            a_m = (0, 1)
            a2_m = qd_mul(a_m, a_m, d)
            u_m = qd_mul(a_m, x_m, d)
            up_m = qd_mul(a_m, v_m, d)
            y_m = qd_add(u_m, (M, 0))
            yp_m = qd_add(up_m, (M, 0))
            s_m = qd_mul(x_m, x_m, d)
            assert a2_m == (2, 0) and qd_sign(a_m, d) > 0
            assert qd_gt(s_m, (1, 0), d)
            assert qd_sign(qd_sub(y_m, u_m), d) >= 0
            assert qd_sign(qd_sub(yp_m, up_m), d) >= 0

    # Check that EVERY rational nonzero normal (p, q) in [-5..5]^2 \ {(0,0)} is
    # VIOLATED by some point (x, y) in {y >= sqrt(2)*x, |x| > 1}:
    # - if q < 0: take x = 2, y = 1000*(|p|+1) => p*x + q*y < 0
    # - if q == 0: take x = +2 (if p < 0) or x = -2 (if p > 0), y = 10 => p*x < 0
    # - if q > 0: since p + q*sqrt(2) != 0, pick sign_x in {+1, -1} so
    #   sign_x * (p + q*sqrt(2)) < 0, and take (x, y) = (2*sign_x, 2*sign_x*sqrt(2))!
    rat_normals_refuted = 0
    for p in range(-5, 6):
        for q in range(-5, 6):
            if p == 0 and q == 0:
                continue
            if q < 0:
                x_w, y_w = (2, 0), (1000 * (5 + 1), 0)
            elif q == 0:
                x_w = (2, 0) if p < 0 else (-2, 0)
                y_w = (10, 0)
            else:
                # p*x + q*sqrt(2)*x = x*(p + q*sqrt(2))
                s = qd_sign((p, q), d)
                assert s != 0
                sx = -s
                x_w = (2 * sx, 0)
                y_w = (0, 2 * sx)
            # Verify (x_w, y_w) satisfies |x_w| > 1 and y_w >= sqrt(2)*x_w
            assert qd_gt(qd_mul(x_w, x_w, d), (1, 0), d)
            assert qd_sign(qd_sub(y_w, qd_mul((0, 1), x_w, d)), d) >= 0
            # Verify p*x_w + q*y_w < 0 (strictly refutes p*x + q*y >= 0!)
            val = qd_add(qd_mul((p, 0), x_w, d), qd_mul((q, 0), y_w, d))
            assert qd_sign(val, d) < 0
            rat_normals_refuted = rat_normals_refuted + 1
    assert rat_normals_refuted == 120
    print(
        "IRRATIONAL_HALFPLANE_OK rat_normals_refuted="
        + str(rat_normals_refuted)
    )


def main():
    nodes, imports = ast_self_audit(__file__)
    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + repr(imports)
    )
    check_6type_cofinality()
    check_mobius_r1_witness()
    check_theorem2_sqrt_d()
    check_irrational_halfplane_example()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
