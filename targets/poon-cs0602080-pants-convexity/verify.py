import ast
import sys

# Pure-integer, zero-float, zero-division verification of the 6-point
# counterexample disproving Poon-Thite (EuroCG 2006, arXiv:cs/0602080, Sec. 6):
# "Are the cycles in a shortest (non-crossing) pants decomposition always convex?"

SCALE = 1000000

# Precomputed floor(SCALE * sqrt(d)) witnesses for every squared Euclidean
# distance d appearing in P or in the strictly disjoint integer polygons.
SQRT_WITNESSES = {
    2: 1414213,
    100010000: 10000499987,
    100091252: 10004561559,
    109000000: 10440306508,
    109026002: 10441551704,
    109106026: 10445382999,
    109192085: 10449501662,
    147010000: 12124768039,
    196000000: 14000000000,
    196168036: 14006000000,
    196336144: 14012000000,
    228010000: 15100000000,
    325000000: 18027756377,
    325220068: 18033858932,
    389000000: 19723082923,
    400000000: 20000000000,
    674000000: 25961509971,
}

# 6 punctures in general position (integer coordinates, no 3 collinear).
POINTS = (
    (-10000, 0),      # 0: a (bottom-left of trapezoid)
    (-7000, 10000),   # 1: b (top-left of trapezoid)
    (10000, 0),       # 2: c (bottom-right of trapezoid)
    (7000, 10000),    # 3: d (top-right of trapezoid)
    (0, 100),         # 4: q (strictly inside trapezoid conv(a,b,c,d))
    (0, -15000),      # 5: r (strictly below trapezoid)
)

# 5 strictly disjoint CCW simple integer polygons in E^2 \ POINTS realizing
# the non-convex pants decomposition tree (((0,1),(2,3)),(4,5)).
POLY_CA = ((-10000, -1), (-6999, 10000), (-7000, 10001), (-10001, 0))
POLY_CB = ((10000, -1), (10001, 0), (7000, 10001), (6999, 10000))
POLY_C2 = ((-1, -15000), (0, -15001), (1, -15000), (1, 100), (0, 101), (-1, 100))
POLY_C1 = ((-10004, -2), (0, 104), (10004, -2), (7003, 10003), (-7003, 10003))
POLY_C0 = ((-10008, -3), (0, -15005), (10008, -3), (7006, 10006), (-7006, 10006))

# Touching-limit cycles (with multiplicity 2 for 2-point segments).
IDEAL_CYCLES = (
    (0, 1),          # C_A (2-pt)
    (2, 3),          # C_B (2-pt)
    (4, 5),          # C_2 (2-pt)
    (0, 4, 2, 3, 1), # C_1 (non-convex simple pentagon)
    (0, 5, 2, 3, 1), # C_0 (convex hull pentagon)
)


def fail(msg):
    raise SystemExit("FAIL: " + msg)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    forbidden_calls = {"pow", "divmod", "round", "eval", "exec", "compile", "__import__", "float", "complex"}
    nodes = 0
    seen_imports = []
    seen_binops = set()
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    fail("disallowed import: " + alias.name)
                seen_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            fail("ImportFrom disallowed")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                fail("float/complex literal disallowed")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, forbidden_binops):
                fail("disallowed BinOp: " + type(node.op).__name__)
            seen_binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, forbidden_binops):
                fail("disallowed AugAssign: " + type(node.op).__name__)
            seen_binops.add(type(node.op).__name__)
        elif isinstance(node, ast.Assert):
            fail("assert statement disallowed")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                fail("disallowed call: " + node.func.id)
    return nodes, sorted(set(seen_imports)), sorted(seen_binops)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def dist_sq(a, b):
    dx = a[0] - b[0]
    dy = a[1] - b[1]
    return dx * dx + dy * dy


def verify_sqrt_witnesses():
    s2 = SCALE * SCALE
    for d in sorted(SQRT_WITNESSES.keys()):
        w = SQRT_WITNESSES[d]
        if w < 0:
            fail("negative sqrt witness")
        target = s2 * d
        if w * w > target:
            fail("sqrt witness too large for " + str(d))
        if (w + 1) * (w + 1) < target:
            fail("sqrt witness too small for " + str(d))
        if (w + 1) * (w + 1) == target:
            fail("sqrt witness not maximal floor for " + str(d))
    return len(SQRT_WITNESSES)


def dist_low(a, b):
    d = dist_sq(a, b)
    if d == 0:
        return 0
    if d not in SQRT_WITNESSES:
        fail("missing sqrt witness for " + str(d))
    return SQRT_WITNESSES[d]


def dist_up(a, b):
    d = dist_sq(a, b)
    if d == 0:
        return 0
    if d not in SQRT_WITNESSES:
        fail("missing sqrt witness for " + str(d))
    w = SQRT_WITNESSES[d]
    if w * w == SCALE * SCALE * d:
        return w
    return w + 1


def poly_perim_up(poly):
    total = 0
    m = len(poly)
    i = 0
    while i < m:
        j = i + 1
        if j == m:
            j = 0
        total = total + dist_up(poly[i], poly[j])
        i = i + 1
    return total


def shoelace_2x(poly):
    acc = 0
    m = len(poly)
    i = 0
    while i < m:
        j = i + 1
        if j == m:
            j = 0
        acc = acc + (poly[i][0] * poly[j][1] - poly[j][0] * poly[i][1])
        i = i + 1
    return acc


def on_segment(a, b, p):
    if cross(a, b, p) != 0:
        return False
    minx = a[0] if a[0] <= b[0] else b[0]
    maxx = a[0] if a[0] >= b[0] else b[0]
    miny = a[1] if a[1] <= b[1] else b[1]
    maxy = a[1] if a[1] >= b[1] else b[1]
    return minx <= p[0] <= maxx and miny <= p[1] <= maxy


def seg_cross_or_touch(a, b, c, d):
    c1 = cross(a, b, c)
    c2 = cross(a, b, d)
    c3 = cross(c, d, a)
    c4 = cross(c, d, b)
    if c1 * c2 < 0 and c3 * c4 < 0:
        return True
    if on_segment(a, b, c) or on_segment(a, b, d):
        return True
    if on_segment(c, d, a) or on_segment(c, d, b):
        return True
    return False


def check_simple_ccw_polygon(name, poly):
    m = len(poly)
    if m < 3:
        fail(name + " has fewer than 3 vertices")
    if len(set(poly)) != m:
        fail(name + " has duplicate vertices")
    if shoelace_2x(poly) <= 0:
        fail(name + " is not strictly CCW")
    i = 0
    while i < m:
        ni = i + 1
        if ni == m:
            ni = 0
        pi = i - 1
        if pi < 0:
            pi = m - 1
        # Check adjacent edges do not fold back onto each other.
        if cross(poly[pi], poly[i], poly[ni]) == 0:
            if on_segment(poly[pi], poly[i], poly[ni]) or on_segment(poly[i], poly[ni], poly[pi]):
                fail(name + " adjacent edge reversal")
        j = i + 2
        while j < m:
            if i == 0 and j == m - 1:
                j = j + 1
                continue
            nj = j + 1
            if nj == m:
                nj = 0
            if seg_cross_or_touch(poly[i], poly[ni], poly[j], poly[nj]):
                fail(name + " self-intersects or touches")
            j = j + 1
        i = i + 1


def point_strictly_inside_poly(p, poly):
    m = len(poly)
    i = 0
    while i < m:
        j = i + 1
        if j == m:
            j = 0
        if on_segment(poly[i], poly[j], p):
            fail("point lies on polygon boundary")
        i = i + 1
    # Division-free half-open horizontal ray casting to (+inf, p[1]).
    inside = False
    i = 0
    while i < m:
        j = i + 1
        if j == m:
            j = 0
        a = poly[i]
        b = poly[j]
        if a[1] != b[1]:
            if a[1] < b[1]:
                lo = a
                hi = b
            else:
                lo = b
                hi = a
            if lo[1] <= p[1] < hi[1]:
                # Intersection x > p[0] iff p is strictly left of lo -> hi.
                if cross(lo, hi, p) > 0:
                    inside = not inside
        i = i + 1
    return inside


def polys_boundary_disjoint(a, b):
    ma = len(a)
    mb = len(b)
    i = 0
    while i < ma:
        ni = i + 1
        if ni == ma:
            ni = 0
        j = 0
        while j < mb:
            nj = j + 1
            if nj == mb:
                nj = 0
            if seg_cross_or_touch(a[i], a[ni], b[j], b[nj]):
                return False
            j = j + 1
        i = i + 1
    return True


def check_strictly_inside(name_in, poly_in, name_out, poly_out):
    if not polys_boundary_disjoint(poly_in, poly_out):
        fail(name_in + " touches or crosses " + name_out)
    for v in poly_in:
        if not point_strictly_inside_poly(v, poly_out):
            fail(name_in + " not strictly inside " + name_out)


def check_strictly_exterior(name_a, poly_a, name_b, poly_b):
    if not polys_boundary_disjoint(poly_a, poly_b):
        fail(name_a + " touches or crosses " + name_b)
    for v in poly_a:
        if point_strictly_inside_poly(v, poly_b):
            fail(name_a + " vertex inside " + name_b)
    for v in poly_b:
        if point_strictly_inside_poly(v, poly_a):
            fail(name_b + " vertex inside " + name_a)


def convex_hull(pts):
    sp = sorted(set(pts))
    if len(sp) <= 2:
        return tuple(sp)
    lo = []
    for p in sp:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    hi = []
    for p in reversed(sp):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return tuple(lo[:-1] + hi[:-1])


def hull_perim_low(pts):
    h = convex_hull(pts)
    m = len(h)
    if m <= 1:
        return 0
    if m == 2:
        d = dist_low(h[0], h[1])
        return d + d
    total = 0
    i = 0
    while i < m:
        j = i + 1
        if j == m:
            j = 0
        total = total + dist_low(h[i], h[j])
        i = i + 1
    return total


def strictly_inside_convex_ccw(p, hull):
    m = len(hull)
    if m < 3:
        return False
    i = 0
    while i < m:
        j = i + 1
        if j == m:
            j = 0
        if cross(hull[i], hull[j], p) <= 0:
            return False
        i = i + 1
    return True


def choose_subsets(seq, k):
    if k == 0:
        return [()]
    if k > len(seq):
        return []
    out = []
    n = len(seq)
    i = 0
    while i <= n - k:
        head = seq[i]
        for tail in choose_subsets(seq[i + 1 :], k - 1):
            out.append((head,) + tail)
        i = i + 1
    return out


def all_full_binary_trees(items):
    if len(items) == 1:
        return [items[0]]
    first = items[0]
    rest = items[1:]
    res = []
    r = 0
    while r < len(rest):
        for left_rest in choose_subsets(rest, r):
            left = (first,) + left_rest
            right = tuple(x for x in rest if x not in left_rest)
            left_trees = all_full_binary_trees(left)
            right_trees = all_full_binary_trees(right)
            for tl in left_trees:
                for tr in right_trees:
                    res.append((tl, tr))
        r = r + 1
    return res


def collect_internal_subsets(tree):
    if isinstance(tree, int):
        return (tree,), []
    ls, lin = collect_internal_subsets(tree[0])
    rs, rin = collect_internal_subsets(tree[1])
    me = tuple(sorted(ls + rs))
    return me, lin + rin + [me]


def fmt_tree(tree):
    if isinstance(tree, int):
        return str(tree)
    return "(" + fmt_tree(tree[0]) + "," + fmt_tree(tree[1]) + ")"


def main():
    nodes, imports, binops = ast_self_audit(sys.argv[0])
    w_count = verify_sqrt_witnesses()

    n = len(POINTS)
    if n != 6:
        fail("expected 6 points")
    if len(set(POINTS)) != n:
        fail("duplicate points")

    # Check strictly general position (no 3 points collinear).
    triples = choose_subsets((0, 1, 2, 3, 4, 5), 3)
    if len(triples) != 20:
        fail("expected 20 triples")
    for a, b, c in triples:
        if cross(POINTS[a], POINTS[b], POINTS[c]) == 0:
            fail("collinear triple found")

    # Verify point 4 lies strictly inside conv({0, 1, 2, 3}).
    trap_hull = convex_hull((POINTS[0], POINTS[1], POINTS[2], POINTS[3]))
    if len(trap_hull) != 4:
        fail("trapezoid hull should have 4 vertices")
    if not strictly_inside_convex_ccw(POINTS[4], trap_hull):
        fail("point 4 not strictly inside trapezoid")
    if strictly_inside_convex_ccw(POINTS[5], trap_hull):
        fail("point 5 should be outside trapezoid")

    # Verify the 5 strictly disjoint simple CCW polygons.
    polys = (
        ("CA", POLY_CA, (0, 1)),
        ("CB", POLY_CB, (2, 3)),
        ("C2", POLY_C2, (4, 5)),
        ("C1", POLY_C1, (0, 1, 2, 3)),
        ("C0", POLY_C0, (0, 1, 2, 3, 4, 5)),
    )
    for name, poly, expected in polys:
        check_simple_ccw_polygon(name, poly)
        got = tuple(i for i in range(n) if point_strictly_inside_poly(POINTS[i], poly))
        if got != expected:
            fail(name + " enclosed wrong points: " + str(got))

    # Verify C1 is strictly non-convex at vertex 1 = (0, 104).
    if cross(POLY_C1[0], POLY_C1[1], POLY_C1[2]) >= 0:
        fail("C1 vertex 1 is not strictly reflex")

    # Verify exact nesting and pairwise disjointness (all 10 pairs).
    check_strictly_inside("CA", POLY_CA, "C1", POLY_C1)
    check_strictly_inside("CB", POLY_CB, "C1", POLY_C1)
    check_strictly_inside("CA", POLY_CA, "C0", POLY_C0)
    check_strictly_inside("CB", POLY_CB, "C0", POLY_C0)
    check_strictly_inside("C1", POLY_C1, "C0", POLY_C0)
    check_strictly_inside("C2", POLY_C2, "C0", POLY_C0)
    check_strictly_exterior("CA", POLY_CA, "CB", POLY_CB)
    check_strictly_exterior("CA", POLY_CA, "C2", POLY_C2)
    check_strictly_exterior("CB", POLY_CB, "C2", POLY_C2)
    check_strictly_exterior("C1", POLY_C1, "C2", POLY_C2)

    # Compute exact upper bounds on strictly disjoint NC realization.
    p_ca = poly_perim_up(POLY_CA)
    p_cb = poly_perim_up(POLY_CB)
    p_c2 = poly_perim_up(POLY_C2)
    p_c1 = poly_perim_up(POLY_C1)
    p_c0 = poly_perim_up(POLY_C0)
    nc_disjoint_inner_up = p_ca + p_cb + p_c2 + p_c1
    nc_disjoint_total_up = nc_disjoint_inner_up + p_c0

    # Compute exact upper bounds on touching-limit NC realization.
    ideal_inner_up = 0
    ideal_c0_up = 0
    for idx, cyc in enumerate(IDEAL_CYCLES):
        pts = tuple(POINTS[k] for k in cyc)
        if len(pts) == 2:
            d = dist_up(pts[0], pts[1])
            lp = d + d
        else:
            lp = poly_perim_up(pts)
        if idx < 4:
            ideal_inner_up = ideal_inner_up + lp
        else:
            ideal_c0_up = lp
    ideal_total_up = ideal_inner_up + ideal_c0_up

    # Verify ideal C1 is simple and strictly reflex at point 4.
    check_simple_ccw_polygon("IDEAL_C1", tuple(POINTS[k] for k in IDEAL_CYCLES[3]))
    if cross(POINTS[0], POINTS[4], POINTS[2]) >= 0:
        fail("ideal C1 not strictly reflex at point 4")

    # Precompute convex hull validity and perimeter lower bound for all 63
    # nonempty subsets of {0,1,2,3,4,5}.
    hull_ok = {}
    hull_lb = {}
    k = 1
    while k <= n:
        for sub in choose_subsets((0, 1, 2, 3, 4, 5), k):
            sub_pts = tuple(POINTS[i] for i in sub)
            if k <= 2:
                hull_ok[sub] = True
                hull_lb[sub] = hull_perim_low(sub_pts)
            else:
                h = convex_hull(sub_pts)
                if len(h) < 3:
                    fail("degenerate hull for non-collinear subset")
                ok = True
                for i in range(n):
                    if i not in sub and strictly_inside_convex_ccw(POINTS[i], h):
                        ok = False
                        break
                hull_ok[sub] = ok
                hull_lb[sub] = hull_perim_low(sub_pts)
        k = k + 1

    # Enumerate ALL 945 full rooted binary trees on 6 leaves.
    trees = all_full_binary_trees((0, 1, 2, 3, 4, 5))
    if len(trees) != 945:
        fail("expected 945 binary trees, got " + str(len(trees)))

    relaxed_valid = 0
    best_inner_low = None
    best_total_low = None
    best_tree = None
    root_set = (0, 1, 2, 3, 4, 5)
    root_lb = hull_lb[root_set]

    for t in trees:
        me, internals = collect_internal_subsets(t)
        if me != root_set or len(internals) != 5:
            fail("bad internal node list")
        ok = True
        inner_sum = 0
        for s in internals:
            if not hull_ok[s]:
                ok = False
                break
            if s != root_set:
                inner_sum = inner_sum + hull_lb[s]
        if not ok:
            continue
        relaxed_valid = relaxed_valid + 1
        total_sum = inner_sum + root_lb
        if best_inner_low is None or inner_sum < best_inner_low:
            best_inner_low = inner_sum
            best_total_low = total_sum
            best_tree = t

    if relaxed_valid != 570:
        fail("expected 570 relaxed valid trees, got " + str(relaxed_valid))

    gap_disjoint_inner = best_inner_low - nc_disjoint_inner_up
    gap_disjoint_total = best_total_low - nc_disjoint_total_up
    gap_ideal_total = best_total_low - ideal_total_up

    if gap_disjoint_inner <= 0:
        fail("disjoint inner bound failed")
    if gap_disjoint_total <= 0:
        fail("disjoint total bound failed")
    if gap_ideal_total <= 0:
        fail("ideal total bound failed")

    # Verify exact ratio lower bounds via pure integer multiplication:
    # best_total_low * 10000 > ideal_total_up * 10041 (i.e., ratio > 1.0041)
    # best_total_low * 10000 > nc_disjoint_total_up * 10036 (i.e., ratio > 1.0036)
    if best_total_low * 10000 <= ideal_total_up * 10041:
        fail("ideal ratio <= 1.0041")
    if best_total_low * 10000 <= nc_disjoint_total_up * 10036:
        fail("disjoint ratio <= 1.0036")

    print(
        "AST_SELF_AUDIT=PASS"
        + " nodes=" + str(nodes)
        + " imports=" + str(imports)
        + " binops=" + str(binops)
    )
    print(
        "WITNESSES=" + str(w_count)
        + " SCALE=" + str(SCALE)
        + " TREES_ALL=" + str(len(trees))
        + " TREES_RELAXED_VALID=" + str(relaxed_valid)
        + " COLLINEAR_TRIPLES=0"
    )
    print(
        "NC_DISJOINT_INNER_UP=" + str(nc_disjoint_inner_up)
        + " NC_DISJOINT_TOTAL_UP=" + str(nc_disjoint_total_up)
        + " IDEAL_TOTAL_UP=" + str(ideal_total_up)
    )
    print(
        "MIN_CVX_INNER_LOW=" + str(best_inner_low)
        + " MIN_CVX_TOTAL_LOW=" + str(best_total_low)
        + " BEST_CVX_TREE=" + fmt_tree(best_tree)
    )
    print(
        "GAP_DISJOINT_INNER=" + str(gap_disjoint_inner)
        + " GAP_DISJOINT_TOTAL=" + str(gap_disjoint_total)
        + " GAP_IDEAL_TOTAL=" + str(gap_ideal_total)
    )
    print("RATIO_IDEAL_GT_1_0041=PASS RATIO_DISJOINT_GT_1_0036=PASS")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
