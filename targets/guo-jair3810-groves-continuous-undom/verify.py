"""Exact zero-float, pure-integer (+, -, *) verifier for guo-jair3810-groves-continuous-undom."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod", "float", "complex", "Decimal", "Fraction"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    banned_aug = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError(f"banned binop: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_aug):
            raise AssertionError(f"banned augassign: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                raise AssertionError(f"banned call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in banned_calls:
                raise AssertionError(f"banned attr call: {node.func.attr}")
    return nodes


def add_aff(p, q):
    return (p[0] + q[0], p[1] + q[1], p[2] + q[2])


def h_scaled(t, scale):
    # Scale coordinate t in [0, 1] by `scale` (even integer S = 2*M).
    # Returns S * h(t) = |6*t - 3*S| - S.
    val = 6 * t - 3 * scale
    if val < 0:
        val = -val
    return val - scale


def r_scaled(a, b, scale):
    d = a - b
    if d < 0:
        d = -d
    return -h_scaled(d, scale)


def abs_int(x):
    return -x if x < 0 else x


def sort3(x, y, z):
    if x < y:
        x, y = y, x
    if y < z:
        y, z = z, y
    if x < y:
        x, y = y, x
    return x, y, z


def gcd_sub(a, b):
    # Pure-integer subtraction-only helper unused by arithmetic checks; avoid any % or //.
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    return a, b


def sigma_num_den(t):
    # sigma(t) = 1/2 + t / (2 * (1 + |t|)) = (1 + |t| + t) / (2 * (1 + |t|))
    a = abs_int(t)
    return 1 + a + t, 2 * (1 + a)


def r_rat_num_den(na, da, nb, db):
    # Returns (num, den) for r(na/da, nb/db) = 1 - |6|na/da - nb/db| - 3|
    # with den = da * db > 0.
    den = da * db
    diff = abs_int(na * db - nb * da)
    inner = abs_int(6 * diff - 3 * den)
    return den - inner, den


def sum3_r_rat_num(na, da, nb, db, nt, dt):
    # Numerator of r(a, b) + r(t, a) + r(t, b) over common positive denominator (da*db*dt)^2.
    # Use direct exact cross-multiplication over den = da * db * dt.
    n1, d1 = r_rat_num_den(na, da, nb, db)  # d1 = da*db
    n2, d2 = r_rat_num_den(nt, dt, na, da)  # d2 = dt*da
    n3, d3 = r_rat_num_den(nt, dt, nb, db)  # d3 = dt*db
    # Multiply by da*db*dt: n1*dt + n2*db + n3*da
    return n1 * dt + n2 * db + n3 * da, da * db * dt


def verify_symbolic_regions():
    # Exact affine formulas for h(t) = |6t - 3| - 1:
    #   lo (0 <= t <= 1/2): 2 - 6t
    #   hi (1/2 <= t <= 1): -4 + 6t
    h_lo_u = (2, -6, 0)
    h_hi_u = (-4, 6, 0)
    h_lo_v = (2, 0, -6)
    h_hi_v = (-4, 0, 6)
    h_lo_s = (2, -6, -6)
    h_hi_s = (-4, 6, 6)

    regions = [
        (add_aff(add_aff(h_lo_u, h_lo_v), h_lo_s), [(0, 0), (1, 0), (0, 1)], (6, -12, -12)),
        (add_aff(add_aff(h_lo_u, h_lo_v), h_hi_s), [(1, 0), (0, 1), (1, 1)], (0, 0, 0)),
        (add_aff(add_aff(h_hi_u, h_lo_v), h_hi_s), [(1, 0), (2, 0), (1, 1)], (-6, 12, 0)),
        (add_aff(add_aff(h_lo_u, h_hi_v), h_hi_s), [(0, 1), (0, 2), (1, 1)], (-6, 0, 12)),
    ]
    for aff, verts2, expected in regions:
        assert aff == expected, (aff, expected)
        for u2, v2 in verts2:
            val2 = 2 * aff[0] + aff[1] * u2 + aff[2] * v2
            assert val2 >= 0, (aff, u2, v2, val2)
    all_verts = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2)]
    for u2, v2 in all_verts:
        val = h_scaled(u2, 2) + h_scaled(v2, 2) + h_scaled(u2 + v2, 2)
        assert val >= 0
    return len(regions)


def verify_symbolic_tightness():
    # Subcase A: d <= 1/2, b <= 1/2, t* = b + 1/2.
    for d2 in (0, 1):
        u2 = 1 - d2
        v2 = d2
        assert 0 <= u2 <= 1 and 0 <= v2 <= 1 and u2 + v2 == 1
        assert h_scaled(u2, 2) + h_scaled(v2, 2) + h_scaled(u2 + v2, 2) == 0
    # Subcase B: d <= 1/2, b > 1/2, t* = a - 1/2.
    for d2 in (0, 1):
        u2 = d2
        v2 = 1 - d2
        assert 0 <= u2 <= 1 and 0 <= v2 <= 1 and u2 + v2 == 1
        assert h_scaled(u2, 2) + h_scaled(v2, 2) + h_scaled(u2 + v2, 2) == 0
    # Subcase C: d > 1/2, t* = b + 1/2.
    for d2 in (1, 2):
        u2 = d2 - 1
        v2 = 1
        assert 0 <= u2 <= 1 and 0 <= v2 <= 1 and 1 <= u2 + v2 <= 2
        assert h_scaled(u2, 2) + h_scaled(v2, 2) + h_scaled(u2 + v2, 2) == 0
    assert add_aff(add_aff((-1, 6, 0), (2, -6, 0)), (-1, 0, 0)) == (0, 0, 0)
    assert add_aff(add_aff((5, -6, 0), (-1, 0, 0)), (-4, 6, 0)) == (0, 0, 0)
    return 3


def verify_grids():
    scales = [2, 4, 6, 12, 20]
    checked_profiles = 0
    checked_pairs = 0
    for scale in scales:
        half = 0
        while 2 * half < scale:
            half += 1
        assert 2 * half == scale

        # Check Theorem 1 (D={0,1}, v_i=d*theta_i) and Remark 1 (1-D facility location) VCG == 0 and non-deficit.
        for x in range(scale + 1):
            for y in range(scale + 1):
                for z in range(scale + 1):
                    checked_profiles += 1
                    # Theorem 1: D={0,1}, v_i(d,theta_i)=d*theta_i, f=1 (and f=0 at (0,0,0)).
                    w0 = 0
                    w1 = x + y + z
                    assert w1 >= w0
                    f_opt = 1 if w1 > 0 else 0
                    assert max(0, y + z) - f_opt * (y + z) == 0
                    assert max(0, x + z) - f_opt * (x + z) == 0
                    assert max(0, x + y) - f_opt * (x + y) == 0
                    # Non-deficit and collective dominance by r' == 0.
                    hi, mid, lo = sort3(x, y, z)
                    s = r_scaled(y, z, scale) + r_scaled(x, z, scale) + r_scaled(x, y, scale)
                    assert s <= 0
                    assert s == -(h_scaled(hi - mid, scale) + h_scaled(mid - lo, scale) + h_scaled(hi - lo, scale))

                    # Remark 1: 1-D facility location median uniquely maximizes W(d) and VCG_i == 0.
                    w_mid = -(abs_int(mid - x) + abs_int(mid - y) + abs_int(mid - z))
                    assert w_mid == -(hi - lo)
                    for d in range(scale + 1):
                        if d != mid:
                            wd = -(abs_int(d - x) + abs_int(d - y) + abs_int(d - z))
                            assert wd < w_mid
                    assert -abs_int(y - z) - (-(abs_int(mid - y) + abs_int(mid - z))) == 0
                    assert -abs_int(x - z) - (-(abs_int(mid - x) + abs_int(mid - z))) == 0
                    assert -abs_int(x - y) - (-(abs_int(mid - x) + abs_int(mid - y))) == 0

        # Witness of strict collective domination at (0, 0, 0): sum r = -6*scale < 0.
        assert 3 * r_scaled(0, 0, scale) == -6 * scale
        assert -6 * scale < 0
        # Witness that VCG does not individually dominate r: r(0, 1/2) = +scale > 0.
        assert r_scaled(0, half, scale) == scale
        assert scale > 0

        # Verify tightness witness t* for every (a, b) in {0..scale}^2.
        for a in range(scale + 1):
            for b in range(scale + 1):
                checked_pairs += 1
                hi, lo = (a, b) if a >= b else (b, a)
                d = hi - lo
                if d <= half:
                    t = lo + half if lo <= half else hi - half
                else:
                    t = lo + half
                assert 0 <= t <= scale
                assert r_scaled(a, b, scale) + r_scaled(t, a, scale) + r_scaled(t, b, scale) == 0

    return scales, checked_profiles, checked_pairs


def verify_remarks():
    dom_points = 0
    # Remark 1 witness: t_i(theta) = (1/2)*median(theta) is strategy-proof and non-Groves on 1-D facility location.
    # Multiply utilities by 2 so all arithmetic is integer: 2*u_i(d, th_i) = -2*|d - th_i| - d.
    for a in range(9):
        for b in range(a, 9):
            for th in range(9):
                _, d_true, _ = sort3(th, a, b)
                u_true = -2 * abs_int(d_true - th) - d_true
                for rep in range(9):
                    _, d_rep, _ = sort3(rep, a, b)
                    u_rep = -2 * abs_int(d_rep - th) - d_rep
                    assert u_true >= u_rep
                    dom_points += 1
    # Depends on theta_1: median(0, 0, 1) = 0 != 1 = median(1, 0, 1).
    assert sort3(0, 0, 1)[1] != sort3(1, 0, 1)[1]

    # Remark 2: sigma(t) = 1/2 + t/(2*(1+|t|)) maps R strictly monotonically into (0, 1).
    ts = [-100, -5, -1, 0, 1, 5, 100]
    for i in range(len(ts)):
        num, den = sigma_num_den(ts[i])
        assert 0 < num < den
        if i + 1 < len(ts):
            num2, den2 = sigma_num_den(ts[i + 1])
            assert num * den2 < num2 * den

    # Remark 2: verify inf is -6 (NOT 0!) at (a,b)=(0,0), t=0, and sup -> 0 as t -> -inf:
    n0, d0 = sigma_num_den(0)
    num000, den000 = sum3_r_rat_num(n0, d0, n0, d0, n0, d0)
    assert num000 == -6 * den000
    nm, dm = sigma_num_den(-10000)
    num_lim, den_lim = sum3_r_rat_num(n0, d0, n0, d0, nm, dm)
    # Exact value -6 / 10001
    assert num_lim * 10001 == -6 * den_lim
    # Remark 2 boundary subcase min(sigma(a), sigma(b)) = 1/2 < max: (a, b) = (0, 1), t* = -1 attains 0!
    n1, d1 = sigma_num_den(1)
    nt, dt = sigma_num_den(-1)
    num_bd, den_bd = sum3_r_rat_num(n0, d0, n1, d1, nt, dt)
    assert num_bd == 0 and den_bd > 0

    # Remark 2 exact attainment check across all (a, b) in {-3, -1, 0, 1, 3}^2 (except (0, 0)):
    # Verify non-deficit across all triples and exact zero for each (a, b) != (0, 0).
    small_r = [-3, -1, 0, 1, 3]
    for a in small_r:
        na, da = sigma_num_den(a)
        for b in small_r:
            nb, db = sigma_num_den(b)
            for t in small_r:
                nt, dt = sigma_num_den(t)
                ns, ds = sum3_r_rat_num(na, da, nb, db, nt, dt)
                assert ns <= 0 and ds > 0
            if a == 0 and b == 0:
                continue
            # Put s1 >= s2; compute exact s* = s2 + 1/2 if s2 < 1/2 else s1 - 1/2 (note d = s1-s2 > 1/2 forces s2 < 1/2).
            if na * db >= nb * da:
                n_hi, d_hi, n_lo, d_lo = na, da, nb, db
            else:
                n_hi, d_hi, n_lo, d_lo = nb, db, na, da
            if 2 * n_lo < d_lo:
                ns_num, ns_den = 2 * n_lo + d_lo, 2 * d_lo
            else:
                ns_num, ns_den = 2 * n_hi - d_hi, 2 * d_hi
            assert 0 < ns_num < ns_den
            nz, dz = sum3_r_rat_num(na, da, nb, db, ns_num, ns_den)
            assert nz == 0 and dz > 0
            dom_points += 1

    # Also verify limit coordinate at (sigma(a), sigma(b)) = (1/2, 1/2): H(0, 1/2) = 0.
    assert h_scaled(0, 2) + h_scaled(1, 2) + h_scaled(1, 2) == 0

    # Remark 3 (n = 2): if f(y) >= g(x) for all x, y and every row/column has a tight entry, then f == g is constant.
    for f0 in range(-3, 4):
        for f1 in range(-3, 4):
            for g0 in range(-3, 4):
                for g1 in range(-3, 4):
                    fs = [f0, f1]
                    gs = [g0, g1]
                    all_ge = all(f >= g for f in fs for g in gs)
                    row_tight = all(any(f == g for g in gs) for f in fs)
                    col_tight = all(any(f == g for f in fs) for g in gs)
                    if all_ge and row_tight and col_tight:
                        assert f0 == f1 == g0 == g1
                        dom_points += 1
    return dom_points


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    regs = verify_symbolic_regions()
    print(f"SYMBOLIC_NONNEG_OK regions={regs}")

    subs = verify_symbolic_tightness()
    print(f"SYMBOLIC_TIGHT_OK subcases={subs}")

    scales, profs, pairs = verify_grids()
    print(f"GRIDS_OK scales={scales} checked_profiles={profs} checked_pairs={pairs}")

    dom_pts = verify_remarks()
    print(f"REMARKS_AND_N2_OK checks={dom_pts}")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
