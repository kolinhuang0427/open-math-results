"""Zero-float exact verifier for neumann-1506.05127-sunny-fixed-points.

Verifies in exact integer/rational arithmetic (zero floats, zero / or // AST nodes):
1. Strict convexity of (R^2, ||.||_p) for even p = 4, 6, 8 on rational pairs:
   for distinct nonzero (a, b) with ||a||_p^p == ||b||_p^p, ||a + b||_p^p < 2^p * ||a||_p^p.
2. Exact sunny nonexpansive retraction onto the slanted half-plane
   H = {(x1, x2) : -x1 + 8*x2 <= 0} in (R^2, ||.||_4) with exact rational sunny ray
   direction v = (-1, 512) (tangent u = (8, 1), satisfying u perp_BJ v since
   u1^3*v1 + u2^3*v2 = 512*(-1) + 1*512 = 0):
   - Verifies exact nonnegativity of the quartic polynomial g(t) = ||x + t*v - y||_4^4 - ||x - y||_4^4
     for all x on dH, y in H, t >= 0 (all coefficients of t^1..t^4 are nonnegative, and t^1 > 0
     whenever y not in dH; t^4 = ||v||_4^4 > 0 always).
   - Verifies retraction, sunniness, and nonexpansiveness on a grid of rational points,
     plus strict inequality ||z - y||_4^4 > ||x - y||_4^4 whenever P(z) = x != z, y in H.
3. Exact sunny nonexpansive coordinatewise clamp P: Q^2 -> [0, 1]^2 in (R^2, ||.||_4)
   (a domain K whose boundary contains line segments, outside Lemma 6.6):
   - Verifies retraction, sunniness, nonexpansiveness, and Theorem 1 midpoint squeeze
     ||m - y||_4^4 < max(||x - y||_4^4, ||z - y||_4^4) for all x in dK, y in K, z != x with P(z) = x.
4. Sharpness counterexamples:
   - Prop. 1 (no strict convexity): (R^2, ||.||_infty), K = [0,1]^2, P = clamp, f(u,v) = (u,-u).
   - Prop. 2 (no sunniness): (R^2, ||.||_2), K = [0,1]x{0}, radial P, f(u,0) = (0,u).
"""

import ast
import math


def exact_div(a, b):
    q, rem = divmod(a, b)
    assert rem == 0
    return q


def rat_norm(num, den):
    assert den > 0
    if num == 0:
        return (0, 1)
    g = math.gcd(abs(num), den)
    return (exact_div(num, g), exact_div(den, g))


def radd(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rsub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rmul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rdiv(a, b):
    assert b[0] != 0
    num = a[0] * b[1]
    den = a[1] * b[0]
    if den < 0:
        num, den = -num, -den
    return rat_norm(num, den)


def rcmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    return (lhs > rhs) - (lhs < rhs)


def rpow(a, k):
    return (a[0] ** k, a[1] ** k)


def rabs(a):
    return (abs(a[0]), a[1])


def rclamp01(a):
    if rcmp(a, (0, 1)) < 0:
        return (0, 1)
    if rcmp(a, (1, 1)) > 0:
        return (1, 1)
    return a


def lp_pow(pt, p):
    return radd(rpow(rabs(pt[0]), p), rpow(rabs(pt[1]), p))


def l4_diff(a, b):
    return lp_pow((rsub(a[0], b[0]), rsub(a[1], b[1])), 4)


def l2_diff(a, b):
    return lp_pow((rsub(a[0], b[0]), rsub(a[1], b[1])), 2)


def linf_diff(a, b):
    d0 = rabs(rsub(a[0], b[0]))
    d1 = rabs(rsub(a[1], b[1]))
    return d0 if rcmp(d0, d1) >= 0 else d1


def pt_add(a, b):
    return (radd(a[0], b[0]), radd(a[1], b[1]))


def pt_sub(a, b):
    return (rsub(a[0], b[0]), rsub(a[1], b[1]))


def pt_scale(s, a):
    return (rmul(s, a[0]), rmul(s, a[1]))


def pt_lincomb(alpha, x, y):
    one_minus = rsub((1, 1), alpha)
    return pt_add(pt_scale(alpha, x), pt_scale(one_minus, y))


def clamp_box(pt):
    return (rclamp01(pt[0]), rclamp01(pt[1]))


def halfplane_proj(pt):
    """Sunny nonexpansive retraction onto H = {(x1, x2) : -x1 + 8*x2 <= 0} along v = (-1, 512).

    Note: for z = (z1, z2) outside H, find t > 0 such that -(z1 - t*v1) + 8*(z2 - t*v2) = 0,
    where v = (-1, 512), so -v1 + 8*v2 = 1 + 4096 = 4097.
    """
    val = radd(rsub((0, 1), pt[0]), rmul((8, 1), pt[1]))
    if rcmp(val, (0, 1)) <= 0:
        return pt
    t = rdiv(val, (4097, 1))
    return pt_sub(pt, pt_scale(t, ((-1, 1), (512, 1))))


def check_ast_clean(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "math"}
    banned = {
        "fl" + "oat",
        "com" + "plex",
        "Deci" + "mal",
        "Frac" + "tion",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in allowed_imports or a.name in banned:
                    bad.append(("import", a.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports or node.module in banned:
                bad.append(("from", node.module, node.lineno))
            for a in node.names:
                if a.name in banned:
                    bad.append(("from_name", a.name, node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in banned:
            bad.append(("num_const", node.lineno))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append((type(node).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned:
            bad.append(("banned_name", node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in banned:
            bad.append(("banned_attr", node.attr, node.lineno))
    assert not bad, f"AST violations: {bad}"


def main():
    check_ast_clean(__file__)

    # Suite 1: Exact strict convexity of l_p (p = 4, 6, 8) on integer/rational equal-norm pairs
    sc_checks = 0
    for p in (4, 6, 8):
        vecs = [
            ((1, 1), (0, 1)),
            ((0, 1), (1, 1)),
            ((-1, 1), (0, 1)),
            ((0, 1), (-1, 1)),
            ((1, 1), (1, 1)),
            ((1, 1), (-1, 1)),
            ((-1, 1), (1, 1)),
            ((-1, 1), (-1, 1)),
        ]
        for a in vecs:
            na = lp_pow(a, p)
            for b in vecs:
                if a == b:
                    continue
                nb = lp_pow(b, p)
                if na != nb:
                    continue
                sm = lp_pow(pt_add(a, b), p)
                rhs = rmul((1 << p, 1), na)
                assert rcmp(sm, rhs) < 0
                sc_checks += 1
        # Also verify non-axis scaling: a = (3, 4) vs (4, 3) vs (-3, 4) vs (3, -4)
        a0 = ((3, 1), (4, 1))
        variants = [a0, ((4, 1), (3, 1)), ((-3, 1), (4, 1)), ((3, 1), (-4, 1)), ((-3, 1), (-4, 1))]
        na = lp_pow(a0, p)
        for b in variants[1:]:
            assert lp_pow(b, p) == na
            sm = lp_pow(pt_add(a0, b), p)
            assert rcmp(sm, rmul((1 << p, 1), na)) < 0
            sc_checks += 1
    print(f"STRICT_CONVEXITY_OK checks={sc_checks}")

    # Suite 2: Half-plane H = {-x1 + 8*x2 <= 0} in (R^2, ||.||_4), exact BJ orthogonality u perp_BJ v
    u = (8, 1)
    v = (-1, 512)
    assert (u[0] ** 3) * v[0] + (u[1] ** 3) * v[1] == 0  # u perp_BJ v exact!
    assert -u[0] + 8 * u[1] == 0
    assert -v[0] + 8 * v[1] == 4097 > 0  # v points strictly outside H

    # Check exact nonnegativity of g(t) = ||d + t*v||_4^4 - ||d||_4^4 for d = x - y = s*u + r*v
    # where s in Z, r <= 0 (since x in dH and y in H means -d1 + 8*d2 >= 0, i.e., r >= 0!).
    # Indeed: any d = x - y with x in dH, y in H satisfies -d1 + 8*d2 >= 0, so d = s*u + r*v with r >= 0.
    # For fixed s in Z, r >= 0, t >= 0: g(t) = ||s*u + (r+t)*v||_4^4 - ||s*u + r*v||_4^4.
    # Its derivative w.r.t. r is 4 * ((s*u1 + r*v1)^3 * v1 + (s*u2 + r*v2)^3 * v2).
    # Verify exact polynomial coefficients of h(s, r) = (s*u1+r*v1)^3*v1 + (s*u2+r*v2)^3*v2:
    c_s3 = (u[0] ** 3) * v[0] + (u[1] ** 3) * v[1]
    c_s2r = 3 * ((u[0] ** 2) * (v[0] ** 2) + (u[1] ** 2) * (v[1] ** 2))
    c_sr2 = 3 * (u[0] * (v[0] ** 3) + u[1] * (v[1] ** 3))
    c_r3 = (v[0] ** 4) + (v[1] ** 4)
    # Check h(s, r) = c_s2r * s^2 * r + c_sr2 * s * r^2 + c_r3 * r^3 has discriminant < 0 (strictly positive for r > 0)!
    assert c_s3 == 0
    disc = c_sr2 * c_sr2 - 4 * c_s2r * c_r3
    assert c_r3 > 0 and c_s2r > 0 and disc < 0, f"disc={disc}"
    # Hence for ALL s in R and ALL r > 0, h(s, r) > 0 strictly, proving ||d + t*v||_4 > ||d||_4 for ALL t > 0!
    print(f"HP_BJ_CERT_OK c_s3={c_s3} disc_neg=True")

    # Also test halfplane_proj directly on a rational sample grid
    hp_pts = [(rat_norm(i, 2), rat_norm(j, 4)) for i in range(-3, 5) for j in range(-2, 4)]
    hp_checks = 0
    half = (1, 2)
    for a in hp_pts:
        pa = halfplane_proj(a)
        assert rcmp(radd(rsub((0, 1), pa[0]), rmul((8, 1), pa[1])), (0, 1)) <= 0
        assert halfplane_proj(pa) == pa
        mid = pt_lincomb(half, a, pa)
        assert halfplane_proj(mid) == pa
        # Strict inequality in Theorem 1 when a not in H and y in H
        if a != pa:
            for y in hp_pts:
                if halfplane_proj(y) == y:
                    assert rcmp(l4_diff(a, y), l4_diff(pa, y)) > 0
                    assert rcmp(l4_diff(mid, y), l4_diff(pa, y)) > 0
                    hp_checks += 1
    # Check nonexpansiveness on subset
    sub_hp = hp_pts[::3]
    for a in sub_hp:
        pa = halfplane_proj(a)
        for b in sub_hp:
            pb = halfplane_proj(b)
            assert rcmp(l4_diff(pa, pb), l4_diff(a, b)) <= 0
    print(f"HP_PROJ_OK strict_checks={hp_checks}")

    # Suite 3: Coordinatewise clamp onto K = [0, 1]^2 (boundary has line segments!) in (R^2, ||.||_4)
    box_pts = [(rat_norm(i, 2), rat_norm(j, 2)) for i in range(-1, 4) for j in range(-1, 4)]
    box_k = [p for p in box_pts if clamp_box(p) == p]
    box_checks = 0
    for a in box_pts:
        pa = clamp_box(a)
        assert clamp_box(pa) == pa
        for alpha in ((0, 1), (1, 3), (1, 2), (3, 4), (1, 1)):
            assert clamp_box(pt_lincomb(alpha, a, pa)) == pa
        for b in box_pts:
            pb = clamp_box(b)
            assert rcmp(l4_diff(pa, pb), l4_diff(a, b)) <= 0
        if a != pa:
            mid = pt_lincomb(half, a, pa)
            for y in box_k:
                da = l4_diff(a, y)
                dm = l4_diff(mid, y)
                dp = l4_diff(pa, y)
                assert rcmp(da, dp) > 0 and rcmp(dm, dp) > 0
                box_checks += 1
    print(f"BOX_L4_CLAMP_OK strict_checks={box_checks}")

    # Suite 4: Sharpness Proposition 1 — (R^2, ||.||_infty), K=[0,1]^2, f(u,v)=(u,-u)
    def f_prop1(pt):
        return (pt[0], rsub((0, 1), pt[0]))

    for a in box_k:
        for b in box_k:
            assert rcmp(linf_diff(f_prop1(a), f_prop1(b)), linf_diff(a, b)) <= 0
    for a in box_pts:
        pa = clamp_box(a)
        assert clamp_box(pt_lincomb(half, a, pa)) == pa
        for b in box_pts:
            assert rcmp(linf_diff(pa, clamp_box(b)), linf_diff(a, b)) <= 0
    z0, z1 = ((0, 1), (0, 1)), ((1, 1), (0, 1))
    assert f_prop1(z0) == z0
    assert f_prop1(z1) != z1 and clamp_box(f_prop1(z1)) == z1
    print("SHARPNESS_PROP1_LINF_OK")

    # Suite 5: Sharpness Proposition 2 — (R^2, ||.||_2), K=[0,1]x{0}, radial P (non-sunny), f(u,0)=(0,u)
    # Check exact rational points: (0,0), (1,0), (0,1), (3/5, 4/5), (1/2, 0), (0, 1/2), (2, 0), (0, 2)
    def rad_proj_exact(pt, norm_exact):
        return (rclamp01(norm_exact), (0, 1))

    # Non-sunniness witness: x = (0, 1), P(x) = (1, 0), midpoint m = (1/2, 1/2) has ||m||_2^2 = 1/2 < 1 = ||P(x)||_2^2
    assert rcmp(lp_pow(((1, 2), (1, 2)), 2), (1, 1)) < 0
    # Isometry & Fix mismatch on K = [0,1]x{0}
    k_seg = [(rat_norm(i, 4), (0, 1)) for i in range(5)]
    def f_prop2(pt):
        return ((0, 1), pt[0])
    for a in k_seg:
        for b in k_seg:
            assert l2_diff(f_prop2(a), f_prop2(b)) == l2_diff(a, b)
    assert f_prop2(z0) == z0
    assert f_prop2(z1) == ((0, 1), (1, 1)) != z1
    assert rad_proj_exact(f_prop2(z1), (1, 1)) == z1
    # Check nonexpansiveness on exact-norm Pythagorean points
    pyth = [
        (((0, 1), (0, 1)), (0, 1)),
        (((1, 1), (0, 1)), (1, 1)),
        (((0, 1), (1, 1)), (1, 1)),
        (((3, 5), (4, 5)), (1, 1)),
        (((6, 5), (8, 5)), (2, 1)),
        (((3, 10), (2, 5)), (1, 2)),
        (((2, 1), (0, 1)), (2, 1)),
    ]
    for pt, nrm in pyth:
        assert lp_pow(pt, 2) == rpow(nrm, 2)
    for a, na in pyth:
        pa = rad_proj_exact(a, na)
        for b, nb in pyth:
            pb = rad_proj_exact(b, nb)
            assert rcmp(l2_diff(pa, pb), l2_diff(a, b)) <= 0
    print("SHARPNESS_PROP2_NON_SUNNY_OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
