"""Exact pure-integer verification of PROOF.md for Erde-Walters (2016) Question 4.

Verifies with zero floating-point, division, or exponentiation operators:
1. Self-audit of this file's AST (pure integer, allowed imports only).
2. Proposition 1 (T*(2) = 2) over a dense rational grid of Turn-1 Breaker moves b1.
3. Symbolic monomial expansion of Delta, exponent uniqueness 2^a + 2^b, and exact
   coefficient bound <= d*(n - 1) <= B - 1 in Lemma 1 and Theorem 2(3).
4. Exhaustive verification of Theorem 2 (injectivity, line distinctness, exact n points
   per line, and zero triple intersections outside P) for (n, d) in
   {(2, 5), (3, 3), (3, 4), (4, 3)}.
5. Parabola non-collinearity, explicit integer horizontal shift R* avoiding an
   adversarial prior history S_prev of size t*(t - 1) for (n, d) = (2, 5), and
   adversarial Turn-32 Breaker play leaving >= 16 Breaker-free lines.
"""

import ast


def ast_self_audit(filepath: str) -> None:
    """Reject floating-point, division, exponentiation, dynamic execution, and non-integer modules."""
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=filepath)

    allowed_imports = {"ast"}
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "math",
        "cmath",
        "numpy",
        "scipy",
        "mpmath",
        "fractions",
        "decimal",
    }
    forbidden_calls = {
        "float",
        "complex",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "pow",
        "divmod",
    }
    forbidden_attrs = {"truediv", "floordiv", "pow"}
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Pow)

    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    violations.append(f"forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed_imports:
                violations.append(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                violations.append(f"forbidden constant: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, forbidden_ops):
                violations.append(f"forbidden operator: {type(node.op).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                violations.append(f"forbidden name: {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_attrs:
                violations.append(f"forbidden attr: {node.attr}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                violations.append(f"forbidden call: {node.func.id}")

    assert not violations, f"AST self-audit failed: {violations}"


def int_pow(base: int, exp: int) -> int:
    """Exact nonnegative integer power by repeated multiplication."""
    assert exp >= 0
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def two_pow(r: int) -> int:
    """Compute 2^r by repeated doubling."""
    res = 1
    for _ in range(r):
        res = res + res
    return res


def y_values(B: int, d: int) -> list[int]:
    """Compute y_r = B^(2^r) for r = 0, ..., d - 1 by repeated squaring."""
    ys = []
    cur = B
    for _ in range(d):
        ys.append(cur)
        cur = cur * cur
    return ys


def tuples_of_length(n: int, length: int) -> list[tuple[int, ...]]:
    """All tuples in {0, ..., n - 1}^length without external imports."""
    res: list[tuple[int, ...]] = [()]
    for _ in range(length):
        nxt: list[tuple[int, ...]] = []
        for t in res:
            for digit in range(n):
                nxt.append(t + (digit,))
        res = nxt
    return res


# ---------------------------------------------------------------------------
# 1. Exact check of Proposition 1: T*(2) = 2
# ---------------------------------------------------------------------------
def on_line_rat_int(
    px: int, qx: int, py: int, qy: int, x1: int, y1: int, x2: int, y2: int
) -> bool:
    """Exact check whether rational point (px/qx, py/qy) lies on line through integer points (x1, y1), (x2, y2).

    Condition: (px/qx - x1)*(y2 - y1) == (py/qy - y1)*(x2 - x1),
    cleared by positive integer qx*qy:
      qy*(px - qx*x1)*(y2 - y1) == qx*(py - qy*y1)*(x2 - x1).
    """
    lhs = qy * (px - qx * x1) * (y2 - y1)
    rhs = qx * (py - qy * y1) * (x2 - x1)
    return lhs == rhs


def verify_n2_exact() -> None:
    """Test Maker's Turn-2 strategy from Proposition 1 over 2,688 rational Breaker moves b1 != (0, 0)."""
    checked = 0
    for qx in (1, 2, 3, 4):
        for qy in (1, 2, 3, 4):
            for px in range(-6, 7):
                for py in range(-6, 7):
                    if px == 0 and py == 0:
                        continue
                    # Pick s1 in {1, 2} with b1 not on {Y = s1*X}
                    s1 = None
                    for cand in (1, 2):
                        if not on_line_rat_int(px, qx, py, qy, 0, 0, 1, cand):
                            s1 = cand
                            break
                    assert s1 is not None, "b1 lay on both Y=X and Y=2X"
                    m2 = (1, s1)

                    # Pick s2 in {3, 4} with b1 not on {Y = s2*X}
                    s2 = None
                    for cand in (3, 4):
                        if not on_line_rat_int(px, qx, py, qy, 0, 0, 1, cand):
                            s2 = cand
                            break
                    assert s2 is not None, "b1 lay on both Y=3X and Y=4X"

                    # Pick m3 in {(1, s2), (2, 2*s2)} with b1 not on line m2-m3
                    q1 = (1, s2)
                    q2 = (2, 2 * s2)
                    m3 = None
                    for cand_pt in (q1, q2):
                        if not on_line_rat_int(
                            px, qx, py, qy, m2[0], m2[1], cand_pt[0], cand_pt[1]
                        ):
                            m3 = cand_pt
                            break
                    assert m3 is not None, "b1 lay on both m2-q1 and m2-q2"

                    m1 = (0, 0)
                    # Check m1, m2, m3 non-collinear (determinant != 0)
                    det = m2[0] * m3[1] - m2[1] * m3[0]
                    assert det != 0, "triangle degenerated"
                    # Check b1 distinct from m1, m2, m3 and misses all 3 sidelines
                    assert not on_line_rat_int(px, qx, py, qy, m1[0], m1[1], m2[0], m2[1])
                    assert not on_line_rat_int(px, qx, py, qy, m1[0], m1[1], m3[0], m3[1])
                    assert not on_line_rat_int(px, qx, py, qy, m2[0], m2[1], m3[0], m3[1])
                    checked += 1

    print(f"TEST 1 (Proposition 1, T*(2)=2): checked={checked} rational b1 points OK")


# ---------------------------------------------------------------------------
# 2. Symbolic expansion of Delta, exponent uniqueness, and coefficient bound
# ---------------------------------------------------------------------------
def add_poly(poly: dict[tuple[int, int], int], a: int, b: int, coeff: int) -> None:
    """Add coeff * y_a * y_b to polynomial dictionary (canonical key min(a,b), max(a,b))."""
    key = (a, b) if a <= b else (b, a)
    poly[key] = poly.get(key, 0) + coeff


def verify_symbolic_delta() -> None:
    """Verify exact closed-form monomial expansion of Delta, exponent uniqueness, and coeff bound <= d*(n-1)."""
    # Check exponent uniqueness 2^a + 2^b for 0 <= a <= b < d up to d = 12
    for d in range(2, 13):
        exps = set()
        for a in range(d):
            ea = two_pow(a)
            for b in range(a, d):
                e = ea + two_pow(b)
                assert e not in exps, f"duplicate exponent 2^{a} + 2^{b}"
                exps.add(e)
        expected_pairs = (d * (d + 1))
        assert 2 * len(exps) == expected_pairs

    # Check exact polynomial identity and worst-case coefficient bound for 3 <= d <= 7, n in {2, 3, 4}
    cases = 0
    for d in range(3, 8):
        for n in (2, 3, 4):
            B = d * n
            assert d * (n - 1) <= B - 1
            for i in range(d):
                for j in range(i + 1, d):
                    for k in range(j + 1, d):
                        # Adversarial extremal tuple (maximizing mixed coefficients)
                        c = [0 if r == i else (0 if r == k else (n - 1)) for r in range(d)]
                        c1 = [0 if r == j else (n - 1 if r == k else 0) for r in range(d)]
                        c2 = [0 if r == k else (n - 1 if r == i else 0) for r in range(d)]
                        # Also test a second varied pattern
                        patterns = [
                            (c, c1, c2),
                            (
                                [0 if r == i else (r % n) for r in range(d)],
                                [0 if r == j else ((r + 1) % n) for r in range(d)],
                                [0 if r == k else ((2 * r + 1) % n) for r in range(d)],
                            ),
                        ]
                        for vec_c, vec_c1, vec_c2 in patterns:
                            # Direct expansion of Delta = (y_k - y_j)*C_i + (y_i - y_k)*C_j + (y_j - y_i)*C_k
                            direct: dict[tuple[int, int], int] = {}
                            for r in range(d):
                                cr = vec_c[r]
                                c1r = vec_c1[r]
                                c2r = vec_c2[r]
                                # cr*(y_i - y_r)*(y_k - y_j)
                                add_poly(direct, i, k, cr)
                                add_poly(direct, i, j, -cr)
                                add_poly(direct, r, k, -cr)
                                add_poly(direct, r, j, cr)
                                # c1r*(y_j - y_r)*(y_i - y_k)
                                add_poly(direct, j, i, c1r)
                                add_poly(direct, j, k, -c1r)
                                add_poly(direct, r, i, -c1r)
                                add_poly(direct, r, k, c1r)
                                # c2r*(y_k - y_r)*(y_j - y_i)
                                add_poly(direct, k, j, c2r)
                                add_poly(direct, k, i, -c2r)
                                add_poly(direct, r, j, -c2r)
                                add_poly(direct, r, i, c2r)

                            # Closed-form expansion from PROOF.md Section 3.2
                            closed: dict[tuple[int, int], int] = {}
                            for r in range(d):
                                if r in (i, j, k):
                                    continue
                                add_poly(closed, r, k, vec_c1[r] - vec_c[r])
                                add_poly(closed, r, j, vec_c[r] - vec_c2[r])
                                add_poly(closed, r, i, vec_c2[r] - vec_c1[r])
                            add_poly(closed, i, i, vec_c2[i] - vec_c1[i])
                            add_poly(closed, j, j, vec_c[j] - vec_c2[j])
                            add_poly(closed, k, k, vec_c1[k] - vec_c[k])

                            alpha_ij = -(vec_c2[i] - vec_c1[i]) - (vec_c[j] - vec_c2[j]) + (vec_c1[k] - vec_c[k])
                            alpha_ik = -(vec_c2[i] - vec_c1[i]) + (vec_c[j] - vec_c2[j]) - (vec_c1[k] - vec_c[k])
                            alpha_jk = (vec_c2[i] - vec_c1[i]) - (vec_c[j] - vec_c2[j]) - (vec_c1[k] - vec_c[k])
                            for r in range(d):
                                if r in (i, j, k):
                                    continue
                                alpha_ij += vec_c1[r] - vec_c[r]
                                alpha_ik += vec_c[r] - vec_c2[r]
                                alpha_jk += vec_c2[r] - vec_c1[r]
                            add_poly(closed, i, j, alpha_ij)
                            add_poly(closed, i, k, alpha_ik)
                            add_poly(closed, j, k, alpha_jk)

                            all_keys = set(direct.keys()) | set(closed.keys())
                            for key in all_keys:
                                v_dir = direct.get(key, 0)
                                v_cls = closed.get(key, 0)
                                assert v_dir == v_cls, f"mismatch at {key}: {v_dir} vs {v_cls}"
                                assert -d * (n - 1) <= v_dir <= d * (n - 1), (
                                    f"coeff {v_dir} exceeded d*(n-1)={d*(n-1)}"
                                )
                                assert -(B - 1) <= v_dir <= B - 1
                            cases += 1

    print(f"TEST 2 (Symbolic Delta & bounds): verified={cases} cases, max_d=7 OK")


# ---------------------------------------------------------------------------
# 3. Exhaustive check of Theorem 2 (Projected Hypercube Theorem)
# ---------------------------------------------------------------------------
def build_projected_hypercube(n: int, d: int):
    """Build P and L for Projected Hypercube Theorem with B = d * n."""
    B = d * n
    ys = y_values(B, d)
    pts_map: dict[tuple[int, int], tuple[int, ...]] = {}
    for x in tuples_of_length(n, d):
        px = 0
        py = 0
        for r in range(d):
            px += x[r]
            py += x[r] * ys[r]
        assert (px, py) not in pts_map, "pi not injective"
        pts_map[(px, py)] = x

    expected_p = int_pow(n, d)
    assert len(pts_map) == expected_p

    # Lines grouped by direction i: each entry is (c_tuple, C_ic)
    lines_by_dir: list[list[tuple[tuple[int, ...], int]]] = []
    seen_lines: set[tuple[int, int]] = set()
    base_tuples = tuples_of_length(n, d - 1)
    for i in range(d):
        yi = ys[i]
        dir_lines = []
        for sub in base_tuples:
            c = sub[:i] + (0,) + sub[i:]
            C_ic = 0
            for r in range(d):
                if r != i:
                    C_ic += c[r] * (yi - ys[r])
            assert (yi, C_ic) not in seen_lines, "duplicate line in L"
            seen_lines.add((yi, C_ic))
            # Check exact incidence of pi(L_{i,c})
            for s in range(n):
                x = c[:i] + (s,) + c[i + 1 :]
                px = 0
                py = 0
                for r in range(d):
                    px += x[r]
                    py += x[r] * ys[r]
                assert (px, py) in pts_map
                assert yi * px - py == C_ic
            dir_lines.append((c, C_ic))
        lines_by_dir.append(dir_lines)

    expected_l = d * int_pow(n, d - 1)
    assert len(seen_lines) == expected_l
    return B, ys, pts_map, lines_by_dir


def verify_projected_hypercube(n: int, d: int) -> None:
    """Exhaustively check Claims 1, 2, 3 and exact |ell cap P| = n for (n, d)."""
    B, ys, pts_map, lines_by_dir = build_projected_hypercube(n, d)

    # Verify every line in L contains EXACTLY n points of P (no accidental extra points)
    for i in range(d):
        yi = ys[i]
        for _, C_ic in lines_by_dir[i]:
            cnt = 0
            for px, py in pts_map:
                if yi * px - py == C_ic:
                    cnt += 1
            assert cnt == n, f"line had {cnt} points of P instead of {n}"

    # Check ALL direction-distinct triples (i < j < k)
    triples_checked = 0
    hits_in_p = 0
    hits_outside_p = 0

    for i in range(d):
        yi = ys[i]
        for j in range(i + 1, d):
            yj = ys[j]
            D = yj - yi
            assert D > 0
            for k in range(j + 1, d):
                yk = ys[k]
                w1 = yk - yj
                w2 = yi - yk
                w3 = yj - yi
                for c1, C1 in lines_by_dir[i]:
                    for c2, C2 in lines_by_dir[j]:
                        # Scaled intersection point of ell_1 and ell_2:
                        # D*X = C2 - C1, D*Y = yi*C2 - yj*C1
                        DX = C2 - C1
                        DY = yi * C2 - yj * C1
                        base_delta = w1 * C1 + w2 * C2
                        for c3, C3 in lines_by_dir[k]:
                            triples_checked += 1
                            if base_delta + w3 * C3 == 0:
                                # Verify witness w in Q matches Claim 3's exact coordinates
                                ok_coords = True
                                w_list = []
                                for r in range(d):
                                    if r == i:
                                        if c2[i] != c3[i]:
                                            ok_coords = False
                                        w_list.append(c2[i])
                                    elif r == j:
                                        if c1[j] != c3[j]:
                                            ok_coords = False
                                        w_list.append(c1[j])
                                    elif r == k:
                                        if c1[k] != c2[k]:
                                            ok_coords = False
                                        w_list.append(c1[k])
                                    else:
                                        if not (c1[r] == c2[r] == c3[r]):
                                            ok_coords = False
                                        w_list.append(c1[r])
                                if ok_coords:
                                    wx = 0
                                    wy = 0
                                    for r in range(d):
                                        wx += w_list[r]
                                        wy += w_list[r] * ys[r]
                                    if (wx, wy) in pts_map and D * wx == DX and D * wy == DY:
                                        hits_in_p += 1
                                    else:
                                        hits_outside_p += 1
                                else:
                                    hits_outside_p += 1

    # Expected number of concurrent triples inside P: |P| * C(d, 3)
    # Check 6 * hits_in_p == |P| * d * (d - 1) * (d - 2) without division
    expected_6_hits = len(pts_map) * d * (d - 1) * (d - 2)
    assert hits_outside_p == 0, f"found {hits_outside_p} triple intersections outside P!"
    assert 6 * hits_in_p == expected_6_hits, (
        f"6*hits_in_p={6*hits_in_p} != {expected_6_hits}"
    )
    print(
        f"TEST 3 (Theorem 2, n={n}, d={d}, B={B}): "
        f"|P|={len(pts_map)} |L|={d * int_pow(n, d - 1)} "
        f"triples={triples_checked} hits_in_P={hits_in_p} hits_outside_P={hits_outside_p} OK"
    )


# ---------------------------------------------------------------------------
# 4. Parabola non-collinearity, shift R* selection, and Turn-32 simulation
# ---------------------------------------------------------------------------
def verify_strategy_simulation() -> None:
    """Verify parabola non-collinearity and full Turn-32 deployment for n=2, d=5, t=32."""
    # (a) Parabola non-collinearity for x in {1, ..., 40}
    parab_triples = 0
    for x1 in range(1, 41):
        y1 = x1 * x1
        for x2 in range(x1 + 1, 41):
            y2 = x2 * x2
            for x3 in range(x2 + 1, 41):
                y3 = x3 * x3
                # Twice signed triangle area must be nonzero
                area2 = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
                assert area2 != 0
                parab_triples += 1
    assert parab_triples == 9880

    # (b) Explicit horizontal shift R* for n = 2, d = 5, t = 32
    n, d = 2, 5
    t = int_pow(n, d)
    assert t == 32
    _, ys, pts_map, lines_by_dir = build_projected_hypercube(n, d)
    all_lines = []
    for i in range(d):
        yi = ys[i]
        for _, C_ic in lines_by_dir[i]:
            all_lines.append((yi, C_ic))
    assert len(all_lines) == 80

    # Simulate turns 1..31: Maker plays 496 points on parabola; Breaker plays 496 adversarial
    # rational points (px/qx, py/qy), including points lying directly on unshifted lines of L!
    # Represent each point as exact integer quadruple (px, qx, py, qy) with qx > 0, qy > 0.
    s_prev: list[tuple[int, int, int, int]] = []
    # Maker's 496 points on parabola (1..496)
    for x in range(1, 497):
        s_prev.append((x, 1, x * x, 1))
    # Breaker's 496 adversarial points:
    # First 80 points directly hit lines of L at shifts R = 0, 1, 2, ...
    for idx in range(496):
        yi, C_ic = all_lines[idx % len(all_lines)]
        r_target = idx % 10
        # Place integer point (r_target, -C_ic) on ell + (r_target, 0):
        # check yi*(r_target - r_target) - (-C_ic) == C_ic!
        # Add fractional offset on some points: x = (2*r_target + 1)/2, y = (yi - 2*C_ic)/2
        if idx % 2 == 0:
            s_prev.append((r_target, 1, -C_ic, 1))
        else:
            s_prev.append((2 * r_target + 1, 2, yi - 2 * C_ic, 2))
    assert len(s_prev) == t * (t - 1)  # 992

    # Find smallest integer R* >= 0 such that NO line ell + (R*, 0) meets ANY point of s_prev.
    # Point (px/qx, py/qy) lies on {yi*(X - R) - Y = C_ic} iff:
    #   qy * yi * (px - qx * R) - qx * py == qx * qy * C_ic
    #   <=> qx * qy * yi * R == qy * yi * px - qx * py - qx * qy * C_ic.
    max_bound = len(all_lines) * len(s_prev)
    R_star = None
    for R_cand in range(max_bound + 1):
        bad = False
        for yi, C_ic in all_lines:
            for px, qx, py, qy in s_prev:
                if qy * yi * (px - qx * R_cand) - qx * py == qx * qy * C_ic:
                    bad = True
                    break
            if bad:
                break
        if not bad:
            R_star = R_cand
            break

    assert R_star is not None and 0 <= R_star <= max_bound
    # Verify all 80 shifted lines miss every point of s_prev, and P' misses s_prev
    shifted_lines = [(yi, C_ic + yi * R_star) for yi, C_ic in all_lines]
    shifted_pts = {(px + R_star, py) for px, py in pts_map}
    for yi, C_shift in shifted_lines:
        for px, qx, py, qy in s_prev:
            assert qy * yi * px - qx * py != qx * qy * C_shift
    for px, py in shifted_pts:
        for spx, sqx, spy, sqy in s_prev:
            assert not (spx == sqx * px and spy == sqy * py)

    # Simulate an adversarial Turn-32 Breaker choosing 32 distinct rational intersection points
    # in Q^2 \ P' where each point hits 2 lines of L' (maximizing Breaker's damage!).
    breaker_pts: list[tuple[int, int, int]] = []  # (DX, DY, D) representing (DX/D, DY/D)
    hit_line_indices: set[int] = set()
    for a in range(len(shifted_lines)):
        if len(breaker_pts) == t:
            break
        if a in hit_line_indices:
            continue
        ya, Ca = shifted_lines[a]
        for b in range(a + 1, len(shifted_lines)):
            if b in hit_line_indices:
                continue
            yb, Cb = shifted_lines[b]
            if ya == yb:
                continue
            D = yb - ya
            DX = Cb - Ca
            DY = ya * Cb - yb * Ca
            # Check (DX/D, DY/D) is NOT in P'
            in_p_prime = False
            for px, py in shifted_pts:
                if D * px == DX and D * py == DY:
                    in_p_prime = True
                    break
            if in_p_prime:
                continue
            # Check this point is distinct from previous Breaker points
            dup = False
            for oDX, oDY, oD in breaker_pts:
                if DX * oD == oDX * D and DY * oD == oDY * D:
                    dup = True
                    break
            if dup:
                continue
            # Verify this point lies on AT MOST 2 lines of L' (exact count == 2 here!)
            inc = []
            for idx, (yl, Cl) in enumerate(shifted_lines):
                if yl * DX - DY == D * Cl:
                    inc.append(idx)
            assert len(inc) == 2 and inc == [a, b]
            breaker_pts.append((DX, DY, D))
            hit_line_indices.add(a)
            hit_line_indices.add(b)
            break

    assert len(breaker_pts) == t
    surviving = len(shifted_lines) - len(hit_line_indices)
    assert surviving == 16  # 80 - 2*32 = 16 = 2^(2*2)
    print(
        f"TEST 4 (Strategy & shift simulation, n=2, t=32): "
        f"parab_triples={parab_triples} R*={R_star} (<= {max_bound}) "
        f"breaker_hits={len(hit_line_indices)} surviving_lines={surviving} OK"
    )


def main() -> None:
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT: OK")
    verify_n2_exact()
    verify_symbolic_delta()
    for n, d in ((2, 5), (3, 3), (3, 4), (4, 3)):
        verify_projected_hypercube(n, d)
    verify_strategy_simulation()
    print("PASS")


if __name__ == "__main__":
    main()
