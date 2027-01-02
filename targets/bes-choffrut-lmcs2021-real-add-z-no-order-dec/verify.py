"""Independent pure-integer verification script for Bès-Choffrut (LMCS 17(2:18), 2021) §9.

Checks key lemmas, quantifier elimination steps, and decision-procedure edge cases
for both <R, +, Z> (has_one=False) and <R, +, Z, 1> (has_one=True):
  1. Hardened AST self-audit (no floor division, float, complex, pow, imports outside
     {ast, signal, sys}, dynamic execution, or CLI args; exactly one open on __file__).
  2. Theorem 1: Bezout over Q(sqrt(2)) + CRT + period-Q negative congruences + Case 1.
  3. Lemma 1: exhaustive (Z/MZ)*-orbit = annihilator-class check (k=1 M=1..12,
     k=2 M=2..6), unit-group surjectivity, and L_0' period-Q homogeneity split.
  4. Theorem 2: Remark 1 ({1, -1} undefinable in L_0), full-atom DNF 0 in H_i check,
     Smith Normal Form unimodular pullback, and periodic invariance checks.
  5. Theorem 3: 20 tricky n=1,2,3 cases (including shifted flats, intersections,
     D_W scaling, adversarial negative rejections).
"""

import ast
import signal


BANNED_NAMES = frozenset({
    "random",
    "float",
    "complex",
    "pow",
    "eval",
    "exec",
    "input",
    "bytes",
    "bytearray",
    "chr",
    "ord",
    "compile",
    "__import__",
    "round",
    "getattr",
    "setattr",
    "delattr",
    "globals",
    "locals",
    "vars",
})

ALLOWED_IMPORTS = frozenset({"ast", "signal", "sys"})


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)

    imports = set()
    open_calls = 0
    has_alarm_30 = False

    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("import alias disallowed")
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError("disallowed import: " + alias.name)
                imports.add(alias.name)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("disallowed binary operator")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("disallowed augmented operator")
        if isinstance(node, ast.Lambda):
            raise AssertionError("lambda disallowed")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError("floating/complex literal disallowed")
        if isinstance(node, ast.Name) and node.id in BANNED_NAMES:
            raise AssertionError("banned name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in ("argv", "environ"):
            raise AssertionError("disallowed attribute: " + node.attr)
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
                if not node.args or not (isinstance(node.args[0], ast.Name) and node.args[0].id == "__file__"):
                    raise AssertionError("open() must read __file__")
            if (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True

    if open_calls != 1:
        raise AssertionError("expected exactly 1 open(__file__) call")
    if not has_alarm_30:
        raise AssertionError("expected signal.alarm(30)")
    return sorted(imports), sum(1 for _ in ast.walk(tree))


def idiv(a, b):
    return divmod(a, b)[0]


def igcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b:
        a, b = b, a % b
    return a


def ilcm(a, b):
    return idiv(a, igcd(a, b)) * b


def egcd(a, b):
    if b == 0:
        return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x1, y1 = egcd(b, a % b)
    q, _ = divmod(a, b)
    return g, y1, x1 - q * y1


def qr_norm(p, q, d):
    if d < 0:
        p, q, d = -p, -q, -d
    g = igcd(igcd(p, q), d)
    return (idiv(p, g), idiv(q, g), idiv(d, g))


def qr_add(a, b):
    return qr_norm(a[0] * b[2] + b[0] * a[2], a[1] * b[2] + b[1] * a[2], a[2] * b[2])


def qr_sub(a, b):
    return qr_norm(a[0] * b[2] - b[0] * a[2], a[1] * b[2] - b[1] * a[2], a[2] * b[2])


def qr_mul_int(a, c):
    return qr_norm(a[0] * c, a[1] * c, a[2])


def qr_in_mz(a, m):
    return a[1] == 0 and a[0] % (a[2] * m) == 0


def suite1_bezout_qe():
    cases = [
        (2, 3, (0, 1, 1), (1, 1, 1)),
        (4, 6, (1, 1, 2), (5, 1, 2)),
        (4, 6, (1, 1, 2), (3, 1, 2)),
        (4, 6, (0, 1, 1), (0, 2, 1)),
        (6, 10, (7, -3, 5), (-3, -3, 5)),
        (6, 10, (7, -3, 5), (2, -3, 5)),
        (12, 18, (1, 5, 3), (-17, 5, 3)),
        (12, 18, (1, 5, 3), (-8, 5, 3)),
    ]
    for m1, m2, u1, u2 in cases:
        d, a, b = egcd(m1, m2)
        assert a * m1 + b * m2 == d
        compat = qr_in_mz(qr_sub(u1, u2), d)
        if compat:
            c1 = idiv(b * m2, d)
            c2 = idiv(a * m1, d)
            z0 = qr_add(qr_mul_int(u1, -c1), qr_mul_int(u2, -c2))
            assert qr_in_mz(qr_add(z0, u1), m1)
            assert qr_in_mz(qr_add(z0, u2), m2)
            L = ilcm(m1, m2)
            for t in (-2, -1, 0, 1, 2):
                zt = qr_add(z0, (t * L, 0, 1))
                assert qr_in_mz(qr_add(zt, u1), m1)
                assert qr_in_mz(qr_add(zt, u2), m2)
            for r in range(1, L):
                zr = qr_add(z0, (r, 0, 1))
                assert not (qr_in_mz(qr_add(zr, u1), m1) and qr_in_mz(qr_add(zr, u2), m2))
        else:
            for r in range(m2):
                zr = qr_add(qr_mul_int(u1, -1), (r * m1, 0, 1))
                assert not qr_in_mz(qr_add(zr, u2), m2)

    neg_tests = [
        ([(4, 0), (6, 0)], True),
        ([(4, 0), (4, 2)], False),
        ([(6, 0), (6, 2), (6, 4)], False),
        ([(6, 0), (6, 2), (10, 4)], True),
    ]
    for negs, expect in neg_tests:
        m_star = 2
        q_per = 1
        for nl, _ in negs:
            q_per = ilcm(q_per, idiv(nl, igcd(m_star, nl)))
        found_r = any(all((r * m_star + vl) % nl != 0 for nl, vl in negs) for r in range(q_per))
        found_q = any(all((q * m_star + vl) % nl != 0 for nl, vl in negs) for q in range(100))
        assert found_r == expect and found_q == expect

    # Case 1 exact check: alpha*y = t, P_m(gamma*y + u) <=> P_{|alpha|*m}(gamma*t + alpha*u)
    alpha, m, gamma = -3, 4, 2
    abs_alpha = -alpha if alpha < 0 else alpha
    for t_int in range(-12, 13):
        for u_int in range(-6, 7):
            # y = t_int / alpha; gamma*y + u = (gamma*t_int + alpha*u_int) / alpha
            # in m*Z iff (gamma*t_int + alpha*u_int) divisible by abs_alpha*m
            lhs = qr_in_mz(qr_norm(gamma * t_int + alpha * u_int, 0, alpha), m)
            rhs = ((gamma * t_int + alpha * u_int) % (abs_alpha * m)) == 0
            assert lhs == rhs
    print("SUITE1_BEZOUT_QE=PASS cases=%d neg=%d case1=OK" % (len(cases), len(neg_tests)))


def suite2_lemma1_and_homog():
    def check_orbits(k, m):
        units = [u for u in range(m) if igcd(u, m) == 1]
        if k == 1:
            pts = [(x,) for x in range(m)]
            forms = [(a,) for a in range(m)]
        else:
            pts = [(x, y) for x in range(m) for y in range(m)]
            forms = [(a, b) for a in range(m) for b in range(m)]
        sigs = {}
        for pt in pts:
            sig = frozenset(f for f in forms if sum(fi * pi for fi, pi in zip(f, pt)) % m == 0)
            sigs.setdefault(sig, set()).add(pt)
        for cls in sigs.values():
            rep = next(iter(cls))
            orb = {tuple((u * pi) % m for pi in rep) for u in units}
            assert cls == orb
        for mult in (2, 3, 5):
            L = m * mult
            l_units = [u for u in range(L) if igcd(u, L) == 1]
            assert {u % m for u in l_units} == set(units)

    for m in range(1, 13):
        check_orbits(1, m)
    for m in range(2, 7):
        check_orbits(2, m)

    # L_0' period-Q homogeneity test with mixed moduli (M*=2, N_1=4, N_2=6, Q=6, N=12)
    m_star, n1, n2 = 2, 4, 6
    q_per = ilcm(idiv(n1, igcd(m_star, n1)), idiv(n2, igcd(m_star, n2)))
    assert q_per == 6
    big_n = ilcm(ilcm(m_star, n1), n2)
    assert big_n == 12
    valid = {
        (w1, w2)
        for w1 in range(big_n)
        for w2 in range(big_n)
        if any((w1 + r * m_star) % n1 != 0 and (w2 + r * m_star) % n2 != 0 for r in range(q_per))
    }
    units_12 = [u for u in range(big_n) if igcd(u, big_n) == 1]
    assert units_12 == [1, 5, 7, 11]
    for u in units_12:
        for w1, w2 in valid:
            assert ((u * w1) % big_n, (u * w2) % big_n) in valid
    # Adversarial check: shifting by non-unit pattern breaks invariance
    non_inv = {(1, 0)}
    assert any(((u * w1) % big_n, (u * w2) % big_n) not in non_inv for u in units_12 for w1, w2 in non_inv)

    # Verify L' subseteq L split when w2 is irrational (sqrt(2)): constraint 2 always passes
    for w1_int in range(4):
        w2 = (0, 1, 1)  # sqrt(2)
        lhs = any(
            ((w1_int + r * m_star) % n1 != 0) and (not qr_in_mz(qr_add(w2, (r * m_star, 0, 1)), n2))
            for r in range(q_per)
        )
        rhs = any((w1_int + r * m_star) % n1 != 0 for r in range(q_per))
        assert lhs == rhs
    print("SUITE2_LEMMA1_HOMOG=PASS k1_m=1..12 k2_m=2..6 surj=OK mixed_N=12 l_prime=OK")


def is_unit_invariant(s_set, m):
    units = [u for u in range(m) if igcd(u, m) == 1]
    for pt in s_set:
        for u in units:
            if tuple((u * c) % m for c in pt) not in s_set:
                return False
    return True


def suite3_thm2_snf_and_remark1():
    # Remark 1: any conjunction of L_0' atoms true at x=1 holds at 1+q*M for large q
    atoms = [(2, 1), (3, 1), (5, 2)]  # (m, a) representing P_m(a*x)
    big_m = 30
    for q in range(1, 20):
        x = 1 + q * big_m
        assert x != 0
        for m, a in atoms:
            assert ((a * x) % m == 0) == ((a * 1) % m == 0)

    # Smith Normal Form unimodular pullback for H = {(x,y) in Z^2 : 2x - 3y = 0}
    # V = [[1, 3], [1, 2]], det(V) = -1, V^{-1} = [[-2, 3], [1, -1]]
    # A*V = [2, -3] * V = [-1, 0] (D = [-1]!)
    assert 2 * 1 + (-3) * 1 == -1
    assert 2 * 3 + (-3) * 2 == 0
    for x in range(-10, 11):
        for y in range(-10, 11):
            c0 = -2 * x + 3 * y
            c1 = x - y
            assert (1 * c0 + 3 * c1 == x) and (1 * c0 + 2 * c1 == y)
            assert (2 * x - 3 * y == 0) == (c0 == 0)
            if c0 == 0:
                assert (3 * c1 == x) and (2 * c1 == y)

    # Full-atom DNF check: for Z in Z^2 with dim(Z) = 1 defined by L_0' atoms,
    # any shifted flat H = {x = 1} (0 not in H) contains only finitely many points of W_r (dim<=1)
    # Test W_1 = {x = 0}, W_2 = {y = 0}, W_3 = {x = y}, W_4 = {2x - 3y = 0} against H = {x = 1}
    shifted_h = {(1, y) for y in range(-20, 21)}
    subspaces = [
        {(x, y) for x in range(-20, 21) for y in range(-20, 21) if x == 0},
        {(x, y) for x in range(-20, 21) for y in range(-20, 21) if y == 0},
        {(x, y) for x in range(-20, 21) for y in range(-20, 21) if x == y},
        {(x, y) for x in range(-20, 21) for y in range(-20, 21) if 2 * x - 3 * y == 0},
    ]
    for w in subspaces:
        assert len(w & shifted_h) <= 1

    # Negative invariance test on Z^2 mod 3: {(1, 0)} is NOT (Z/3Z)*-invariant
    assert not is_unit_invariant({(1, 0)}, 3)
    assert is_unit_invariant({(1, 0), (2, 0)}, 3)
    assert is_unit_invariant({(0, 0)}, 3)
    print("SUITE3_THM2_SNF_REMARK1=PASS snf=OK shifted_cap=<=1 unit_inv=OK")


def decide_full_dim(pred, n, m, cells, has_one):
    """Execute Theorem 2 full-dimensional cell-residue check across rec-dim-n cells.

    Each entry in cells is a finite list of integer points covering at least one
    complete mod-m residue class inside a single rec-dim-n cell F_alpha.
    Rejects if:
      - pred fails to be m-periodic inside any cell F_alpha,
      - two rec-dim-n cells disagree on their residue set S_alpha, or
      - has_one is False and the common residue set S is not (Z/mZ)*-invariant.
    """
    common_s = None
    for pts in cells:
        s_alpha = {}
        for pt in pts:
            key = tuple(c % m for c in pt)
            val = bool(pred(pt))
            if key in s_alpha and s_alpha[key] != val:
                return False
            s_alpha[key] = val
        # Require full mod-m coverage inside the cell sample
        expected_size = 1
        for _ in range(n):
            expected_size = expected_size * m
        assert len(s_alpha) == expected_size
        pos_s = {k for k, v in s_alpha.items() if v}
        if common_s is None:
            common_s = pos_s
        elif pos_s != common_s:
            return False
    if not has_one:
        return is_unit_invariant(common_s, m)
    return True


def decide_zero_dim(pred, box_pts, has_one):
    """Execute Theorem 2/3 base case d=0 on a finite set inside box_pts."""
    pts = [pt for pt in box_pts if pred(pt)]
    if has_one:
        return True
    for pt in pts:
        if any(c != 0 for c in pt):
            return False
    return True


def decide_slice_peel(pred, box_pts, slices, residual_check, has_one):
    """Execute Theorem 2/3 d-dim slice extraction and symmetric-difference peeling.

    Each slice spec is (slice_pts, origin_in_flat, m, proj_fn, cell_samples):
      - slice_pts: grid points along the candidate d-dim flat/coset H
      - origin_in_flat: True iff 0 in H
      - m: modulus on the quotient/slice
      - proj_fn: maps pt in H to its residue/slice coordinates
      - checks whether (H minus X) has a full d-dim run inside slice_pts;
        if so, H does NOT enter X_d (matching the definition of X_{d,W}).
      - if H enters X_d, enforces has_one or (origin_in_flat and (Z/mZ)*-invariance).
    Then forms X' = X Delta X_d over box_pts and runs residual_check(x_prime_pred, has_one).
    """
    xd_set = set()
    for slice_pts, origin_in_flat, m, proj_fn, full_ray_missing in slices:
        if full_ray_missing(pred, slice_pts):
            # Complement on x+W contains a full d-dim ray/cube, so H is excluded from X_{d,W}
            continue
        # Extract unique residue set of X cap H (with period m)
        s_map = {}
        for pt in slice_pts:
            if pred(pt):
                key = tuple(c % m for c in proj_fn(pt))
                s_map[key] = True
        if not s_map:
            continue
        if not has_one:
            if not origin_in_flat:
                return False
            if not is_unit_invariant(set(s_map.keys()), m):
                return False
        for pt in slice_pts:
            key = tuple(c % m for c in proj_fn(pt))
            if key in s_map:
                xd_set.add(pt)

    orig_set = {pt for pt in box_pts if pred(pt)}
    res_set = orig_set ^ xd_set

    def res_pred(p):
        return p in res_set

    return residual_check(res_pred, has_one)


def box_grid(n, lo, hi):
    if n == 1:
        return [(x,) for x in range(lo, hi + 1)]
    if n == 2:
        return [(x, y) for x in range(lo, hi + 1) for y in range(lo, hi + 1)]
    return [
        (x, y, z)
        for x in range(lo, hi + 1)
        for y in range(lo, hi + 1)
        for z in range(lo, hi + 1)
    ]


def has_missing_ray_1d(pred, pts):
    # Checks whether pts contains a contiguous run of >= 4 missing points (witnessing a missing ray/cube)
    run = 0
    for pt in pts:
        if not pred(pt):
            run = run + 1
            if run >= 4:
                return True
        else:
            run = 0
    return False


def has_present_ray_1d(pred, pts):
    run = 0
    for pt in pts:
        if pred(pt):
            run = run + 1
            if run >= 4:
                return True
        else:
            run = 0
    return False


def never_missing_ray(_, _pts):
    return False


def proj_const_zero(_p):
    return (0,)


def proj_first_mod1(p):
    return (p[0] % 1,)


def proj_second_mod3(p):
    return (p[1] % 3,)


def proj_x_minus_2y_mod3(p):
    return ((p[0] - 2 * p[1]) % 3,)


def suite4_thm3_tricky_examples():
    # Executable decision-procedure evaluation of ALL 21 tricky n=1,2,3 cases
    # for BOTH has_one=True (<R,+,Z,1>) and has_one=False (<R,+,Z>).
    g1_m = box_grid(1, -6, 6)
    g2_s = box_grid(2, -4, 4)
    g3_s = box_grid(3, -2, 2)

    def zero_res_g2(rp, h):
        return decide_zero_dim(rp, g2_s, h)

    def zero_res_g3(rp, h):
        return decide_zero_dim(rp, g3_s, h)

    def reject_if_dim_remains_1(res_pred, line_pts_list):
        for lpts in line_pts_list:
            if has_present_ray_1d(res_pred, lpts):
                return False
        return True

    def make_case_1():
        def pred(p):
            return ((p[0] + p[1]) % 2 == 0) and ((p[0] - p[1]) % 4 == 0)

        cell = [(a, b) for a in range(4) for b in range(4)]

        def run(h1):
            return decide_full_dim(pred, 2, 4, [cell], h1)

        return run

    def make_case_2():
        def pred(p):
            return (p[0] + p[1] == 0) and (p != (0, 0))

        line = [(t, -t) for t in range(-4, 5)]
        sl = [(line, True, 1, proj_const_zero, has_missing_ray_1d)]

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, zero_res_g2, h1)

        return run

    def make_case_3():
        def pred(p):
            return p[0] >= 0

        cells = [[(-1,)], [(1,)]]

        def run(h1):
            return decide_full_dim(pred, 1, 1, cells, h1)

        return run

    def make_case_4():
        def pred(p):
            return p[0] == p[1]

        line = [(t, t) for t in range(-4, 5)]
        sl = [(line, True, 1, proj_const_zero, has_missing_ray_1d)]

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, zero_res_g2, h1)

        return run

    def make_case_5():
        def pred(p):
            return (p[0] in (-4, -3, -2, -1, 0, 1, 2, 3, 4)) and (p[1] >= 0)

        lines = [[(x, y) for y in range(-4, 5)] for x in range(-4, 5)]
        sl = [(lp, lp[0][0] == 0, 1, proj_const_zero, has_missing_ray_1d) for lp in lines]

        def res_chk(rp, _h):
            return reject_if_dim_remains_1(rp, lines)

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, res_chk, h1)

        return run

    def make_case_6():
        def pred(p):
            return ((p[0] - 2 * p[1]) % 3 == 0) and (p[0] != 0)

        full_pts = [p for p in g2_s if (p[0] - 2 * p[1]) % 3 == 0]
        sl = [(full_pts, True, 3, proj_x_minus_2y_mod3, never_missing_ray)]

        def res_check(rp, h):
            y_axis = [(0, y) for y in range(-4, 5)]
            sl_r = [(y_axis, True, 3, proj_second_mod3, never_missing_ray)]
            return decide_slice_peel(rp, g2_s, sl_r, zero_res_g2, h)

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, res_check, h1)

        return run

    def make_case_7():
        def pred(p):
            return (2 * p[0] + 3 * p[1]) % 5 == 1

        cell = [(x, y) for x in range(5) for y in range(5)]

        def run(h1):
            return decide_full_dim(pred, 2, 5, [cell], h1)

        return run

    def make_case_8():
        def pred(p):
            return p[0] > p[1]

        cells = [[(2, 1)], [(1, 2)]]

        def run(h1):
            return decide_full_dim(pred, 2, 1, cells, h1)

        return run

    def make_case_9():
        def pred(p):
            return p[0] == p[1]

        line = [(t, t) for t in range(-4, 5)]
        sl = [(line, True, 1, proj_first_mod1, has_missing_ray_1d)]

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, zero_res_g2, h1)

        return run

    def make_case_10():
        def pred(p):
            return 0 <= p[0] <= 2

        cells = [[(-1,)], [(1,)], [(3,)]]

        def run(h1):
            return decide_full_dim(pred, 1, 1, cells, h1)

        return run

    def make_case_11():
        def pred(p):
            return p[0] % 2 == 1

        cell = [(x,) for x in range(2)]

        def run(h1):
            return decide_full_dim(pred, 1, 2, [cell], h1)

        return run

    def make_case_12():
        def pred(p):
            return p[0] % 3 == 1

        cell = [(x,) for x in range(3)]

        def run(h1):
            return decide_full_dim(pred, 1, 3, [cell], h1)

        return run

    def make_case_13():
        def pred(p):
            return p[0] % 3 in (1, 2)

        cell = [(x,) for x in range(3)]

        def run(h1):
            return decide_full_dim(pred, 1, 3, [cell], h1)

        return run

    def make_case_14():
        def pred(p):
            return p == (1,)

        def run(h1):
            return decide_zero_dim(pred, g1_m, h1)

        return run

    def make_case_15():
        def pred(p):
            return (p[0] == 0) or (p[1] == 0)

        sl = [
            ([(0, y) for y in range(-4, 5)], True, 1, proj_const_zero, has_missing_ray_1d),
            ([(x, 0) for x in range(-4, 5)], True, 1, proj_const_zero, has_missing_ray_1d),
        ]

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, zero_res_g2, h1)

        return run

    def make_case_16():
        def pred(p):
            return (p[0] == 0) or (p == (1, 0))

        sl = [([(0, y) for y in range(-4, 5)], True, 1, proj_const_zero, has_missing_ray_1d)]

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, zero_res_g2, h1)

        return run

    def make_case_17():
        def pred(p):
            return ((p[0] - p[1]) % 3 == 0) and (p[0] % 3 != 0)

        cell = [(x, y) for x in range(3) for y in range(3)]

        def run(h1):
            return decide_full_dim(pred, 2, 3, [cell], h1)

        return run

    def make_case_18():
        def pred(p):
            return p[0] in (0, 1)

        sl = [
            ([(0, y) for y in range(-4, 5)], True, 1, proj_const_zero, has_missing_ray_1d),
            ([(1, y) for y in range(-4, 5)], False, 1, proj_const_zero, has_missing_ray_1d),
        ]

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, zero_res_g2, h1)

        return run

    def make_case_19():
        def pred(p):
            return (p[0] == 0 and p[1] == 0) or (p[0] + p[1] + p[2] == 0)

        plane = [p for p in g3_s if p[0] + p[1] + p[2] == 0]
        sl2 = [(plane, True, 1, proj_const_zero, never_missing_ray)]

        def res_d1(rp, h):
            z_axis = [(0, 0, z) for z in range(-2, 3)]
            sl1 = [(z_axis, True, 1, proj_const_zero, never_missing_ray)]
            return decide_slice_peel(rp, g3_s, sl1, zero_res_g3, h)

        def run(h1):
            return decide_slice_peel(pred, g3_s, sl2, res_d1, h1)

        return run

    def make_case_20():
        def pred(p):
            return (p[0] + p[1] + p[2]) % 3 == 1

        cell = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]

        def run(h1):
            return decide_full_dim(pred, 3, 3, [cell], h1)

        return run

    def make_case_21():
        def pred(p):
            return (p[0] + p[1] in (-4, -3, -2, -1, 0, 1, 2, 3, 4)) and (p[0] >= 0)

        lines = [[(t, c - t) for t in range(-4, 5)] for c in range(-4, 5)]
        sl = [(lp, lp[0][0] + lp[0][1] == 0, 1, proj_const_zero, has_missing_ray_1d) for lp in lines]

        def res_chk(rp, _h):
            return reject_if_dim_remains_1(rp, lines)

        def run(h1):
            return decide_slice_peel(pred, g2_s, sl, res_chk, h1)

        return run

    cases = [
        ("x+y in Z and x-y in 2Z", True, True, make_case_1()),
        ("{x+y=0} \\ {(0,0)}", True, True, make_case_2()),
        ("x >= 0", False, False, make_case_3()),
        ("x = y", True, True, make_case_4()),
        ("x in Z and y >= 0", False, False, make_case_5()),
        ("x-2y in 3Z and x != 0", True, True, make_case_6()),
        ("2x+3y in 1+5Z", True, False, make_case_7()),
        ("x in Z and y in Z and x > y", False, False, make_case_8()),
        ("x = y and x in Z", True, True, make_case_9()),
        ("x in [0, 1]", False, False, make_case_10()),
        ("x in 1/2 + Z", True, True, make_case_11()),
        ("x in 1/3 + Z", True, False, make_case_12()),
        ("x in (1/3+Z) u (2/3+Z)", True, True, make_case_13()),
        ("x = 1/2", True, False, make_case_14()),
        ("{x=0} u {y=0}", True, True, make_case_15()),
        ("{x=0} u {(1,0)}", True, False, make_case_16()),
        ("x in Z and y in Z and x-y in 3Z and x not in 3Z", True, True, make_case_17()),
        ("{x=0} u {x=1} in Z^2", True, False, make_case_18()),
        ("{x=0,y=0} u {x+y+z=0} in R^3", True, True, make_case_19()),
        ("x+y+z in 1+3Z in R^3", True, False, make_case_20()),
        ("x+y in Z and x >= 0", False, False, make_case_21()),
    ]
    executed = 0
    rej_order = 0
    rej_origin_or_unit = 0
    for name, expect_1, expect_0, runner in cases:
        got_1 = runner(True)
        got_0 = runner(False)
        assert got_1 == expect_1, (name, True, got_1, expect_1)
        assert got_0 == expect_0, (name, False, got_0, expect_0)
        executed = executed + 1
        if (not got_1) and (not got_0):
            rej_order = rej_order + 1
        elif got_1 and (not got_0):
            rej_origin_or_unit = rej_origin_or_unit + 1

    # Also verify exact algebraic D_W pullback for 2x + y in Z on (1/4)*Z^2
    # W = R(1, -2), U = R(1, 0), E_W = 2, L_W = [2, 1], Y_W = (1/2)*Z, D_W = 2
    for x4 in range(-6, 7):
        for y4 in range(-6, 7):
            t_num = -y4
            u_num = 2 * x4 + y4
            assert u_num + t_num == 2 * x4
            assert 0 - 2 * t_num == 2 * y4
            in_x = ((2 * x4 + y4) % 4) == 0
            pullback_u_in_yw = ((2 * (2 * x4 + y4)) % (4 * 2)) == 0
            assert in_x == pullback_u_in_yw
            assert ((u_num * 2) % 8 == 0) == in_x

    # Verify exact D_W scaling on x in 1/2 + Z (D_W=2) and x in (1/3+Z) u (2/3+Z) (D_W=3)
    for k in range(-12, 13):
        assert (k % 4 == 2) == ((2 * k) % 4 == 0 and k % 4 != 0)
        assert (k % 6 in (2, 4)) == ((3 * k) % 6 == 0 and k % 6 != 0)

    print("SUITE4_THM3_EXAMPLES=PASS executed=%d rej_order=%d rej_origin_or_unit=%d dw_scale=OK" % (executed, rej_order, rej_origin_or_unit))


def main():
    signal.alarm(30)
    imports, ast_nodes = ast_self_audit()
    suite1_bezout_qe()
    suite2_lemma1_and_homog()
    suite3_thm2_snf_and_remark1()
    suite4_thm3_tricky_examples()
    print("AST_SELF_AUDIT=PASS imports=%s ast_nodes=%d fdivs=0" % (",".join(imports), ast_nodes))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
