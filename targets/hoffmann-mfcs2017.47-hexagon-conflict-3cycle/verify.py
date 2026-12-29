"""Zero-float exact-integer verifier for targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle."""

import ast
from pathlib import Path

ALLOWED_IMPORTS = {"ast", "pathlib"}
BANNED_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "eval",
    "exec",
    "compile",
    "__import__",
    "pow",
    "divmod",
    "round",
}


def ast_self_audit() -> None:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ALLOWED_IMPORTS, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in ALLOWED_IMPORTS, f"disallowed from-import: {node.module}"
        elif isinstance(node, ast.Name):
            assert node.id not in BANNED_NAMES, f"disallowed name: {node.id}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), (
                f"disallowed constant: {node.value!r}"
            )
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow, ast.MatMult)):
            raise AssertionError(f"disallowed operator: {type(node).__name__}")
    print("AST_SELF_AUDIT=PASS")


def igcd(a: int, b: int) -> int:
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b != 0:
        a, b = b, a % b
    return a


def exact_div(num: int, den: int) -> int:
    assert den != 0 and num % den == 0
    q = 0
    sign = 1
    if num < 0:
        num = -num
        sign = -sign
    if den < 0:
        den = -den
        sign = -sign
    # Exact integer division without / or // using binary long division
    shift = 0
    while (den << shift) <= num:
        shift += 1
    while shift > 0:
        shift -= 1
        sub = den << shift
        if num >= sub:
            num -= sub
            q |= 1 << shift
    assert num == 0
    return q if sign > 0 else -q


def norm_rat(num: int, den: int) -> tuple[int, int]:
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    g = igcd(num, den)
    return (exact_div(num, g), exact_div(den, g))


def orient(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_seg(a: tuple[int, int], b: tuple[int, int], p: tuple[int, int]) -> bool:
    if orient(a, b, p) != 0:
        return False
    return (
        min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def proper_cross(
    a: tuple[int, int],
    b: tuple[int, int],
    c: tuple[int, int],
    d: tuple[int, int],
) -> bool:
    o1 = orient(a, b, c)
    o2 = orient(a, b, d)
    o3 = orient(c, d, a)
    o4 = orient(c, d, b)
    return (o1 * o2 < 0) and (o3 * o4 < 0)


def seg_intersection(
    a: tuple[int, int],
    b: tuple[int, int],
    c: tuple[int, int],
    d: tuple[int, int],
) -> tuple[tuple[int, int], tuple[int, int]]:
    # Solve a + t*(b - a) = c + u*(d - c) with exact integer cross-products.
    dx1, dy1 = b[0] - a[0], b[1] - a[1]
    dx2, dy2 = d[0] - c[0], d[1] - c[1]
    den = dx1 * dy2 - dy1 * dx2
    assert den != 0
    num_t = (c[0] - a[0]) * dy2 - (c[1] - a[1]) * dx2
    x = norm_rat(a[0] * den + num_t * dx1, den)
    y = norm_rat(a[1] * den + num_t * dy1, den)
    return (x, y)


def pt_in_poly(p: tuple[int, int], poly: tuple[int, ...], pts: dict[int, tuple[int, int]]) -> int:
    # Returns 1 (strictly inside), 0 (on boundary), -1 (strictly outside).
    x, y = p
    inside = False
    n = len(poly)
    for i in range(n):
        a = pts[poly[i]]
        b = pts[poly[(i + 1) % n]]
        if on_seg(a, b, p):
            return 0
        if (a[1] > y) != (b[1] > y):
            lhs = (x - a[0]) * (b[1] - a[1])
            rhs = (y - a[1]) * (b[0] - a[0])
            if b[1] > a[1]:
                if lhs < rhs:
                    inside = not inside
            else:
                if lhs > rhs:
                    inside = not inside
    return 1 if inside else -1


def ekey(u: int, v: int) -> tuple[int, int]:
    return (u, v) if u < v else (v, u)


def rot3(p: tuple[int, int]) -> tuple[int, int]:
    return (-p[1], p[0] - p[1])


def verify_geometry_and_saturation() -> tuple[list[tuple[int, ...]], list[set[int]]]:
    pts: dict[int, tuple[int, int]] = {
        0: (4, 0),
        1: (8, 1),
        2: (12, 0),
        3: (0, 4),
        4: (-1, 7),
        5: (0, 12),
        6: (-4, -4),
        7: (-7, -8),
        8: (-12, -12),
    }

    # Check exact order-3 symmetry T(x, y) = (-y, x - y).
    for i in range(3):
        assert rot3(pts[i]) == pts[i + 3]
        assert rot3(pts[i + 3]) == pts[i + 6]
        assert rot3(pts[i + 6]) == pts[i]
    assert len(set(pts.values())) == 9

    # Strict general position: no 3 of the 9 vertices collinear.
    col_count = 0
    for i in range(9):
        for j in range(i + 1, 9):
            for k in range(j + 1, 9):
                if orient(pts[i], pts[j], pts[k]) == 0:
                    col_count += 1
    assert col_count == 0, f"found {col_count} collinear triples"

    hexs: list[tuple[int, ...]] = [
        (0, 1, 2, 5, 4, 3),
        (3, 4, 5, 8, 7, 6),
        (6, 7, 8, 2, 1, 0),
    ]
    hex_sets = [set(h) for h in hexs]

    bd_edges: set[tuple[int, int]] = set()
    cr_triples: list[set[tuple[int, int]]] = []
    cr_edges: set[tuple[int, int]] = set()
    for h in hexs:
        for i in range(6):
            bd_edges.add(ekey(h[i], h[(i + 1) % 6]))
        triple = {ekey(h[i], h[i + 3]) for i in range(3)}
        assert len(triple) == 3
        cr_triples.append(triple)
        cr_edges |= triple

    assert len(bd_edges) == 12
    assert len(cr_edges) == 9
    assert bd_edges.isdisjoint(cr_edges)
    edges = sorted(bd_edges | cr_edges)
    assert len(edges) == 21

    # No non-incident vertex lies on any edge.
    for u, v in edges:
        for w in range(9):
            if w != u and w != v:
                assert not on_seg(pts[u], pts[v], pts[w]), f"vertex {w} on edge {(u, v)}"

    # Check all pairs of edges for crossings, touches, and overlaps.
    cross_count = {e: 0 for e in edges}
    cross_pairs: list[tuple[tuple[int, int], tuple[int, int]]] = []
    cross_points: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for i in range(len(edges)):
        e1 = edges[i]
        a, b = pts[e1[0]], pts[e1[1]]
        for j in range(i + 1, len(edges)):
            e2 = edges[j]
            c, d = pts[e2[0]], pts[e2[1]]
            shared = set(e1) & set(e2)
            if shared:
                assert not proper_cross(a, b, c, d)
                # No collinear overlap (already guaranteed by col_count == 0).
                continue
            assert not on_seg(a, b, c) and not on_seg(a, b, d)
            assert not on_seg(c, d, a) and not on_seg(c, d, b)
            if proper_cross(a, b, c, d):
                cross_pairs.append((e1, e2))
                cross_count[e1] += 1
                cross_count[e2] += 1
                cross_points.add(seg_intersection(a, b, c, d))

    assert len(cross_pairs) == 9, f"expected 9 crossings, got {len(cross_pairs)}"
    assert len(cross_points) == 9, f"expected 9 distinct crossing points, got {len(cross_points)}"
    for e in bd_edges:
        assert cross_count[e] == 0, f"boundary edge {e} crossed {cross_count[e]} times"
    for e in cr_edges:
        assert cross_count[e] == 2, f"crossing edge {e} crossed {cross_count[e]} times"

    # Crossings occur strictly within each of the 3 triples.
    expected_cross_pairs = set()
    for tr in cr_triples:
        tl = sorted(tr)
        for i in range(3):
            for j in range(i + 1, 3):
                p1, p2 = tl[i], tl[j]
                expected_cross_pairs.add((p1, p2) if p1 < p2 else (p2, p1))
    assert set(cross_pairs) == expected_cross_pairs

    # Verify each hexagon is a simple CCW polygon, contains its crossing edges strictly inside,
    # excludes all other vertices strictly outside, and has no boundary-crossing with other hexagons.
    pts2 = {k: (2 * v[0], 2 * v[1]) for k, v in pts.items()}
    areas: list[int] = []
    for hi, h in enumerate(hexs):
        signed_area2 = 0
        for i in range(6):
            p, q = pts[h[i]], pts[h[(i + 1) % 6]]
            signed_area2 += p[0] * q[1] - q[0] * p[1]
        assert signed_area2 == 128, f"hexagon {hi} twice-area={signed_area2}"
        areas.append(signed_area2)
        for i in range(6):
            a, b = pts[h[i]], pts[h[(i + 1) % 6]]
            for j in range(i + 1, 6):
                if j == i + 1 or (i == 0 and j == 5):
                    continue
                c, d = pts[h[j]], pts[h[(j + 1) % 6]]
                assert not proper_cross(a, b, c, d)
        for i in range(3):
            u, v = h[i], h[i + 3]
            mid = (pts[u][0] + pts[v][0], pts[u][1] + pts[v][1])
            assert pt_in_poly(mid, h, pts2) == 1, f"crossing edge {(u, v)} midpoint not inside h{hi + 1}"
        for w in range(9):
            if w not in hex_sets[hi]:
                assert pt_in_poly(pts[w], h, pts) == -1, f"vertex {w} not strictly outside h{hi + 1}"

    # Verify pairwise and triple vertex intersections (Observation 5) and Lemma 20.
    for i in range(3):
        for j in range(i + 1, 3):
            inter = hex_sets[i] & hex_sets[j]
            assert len(inter) == 3 and len(inter) <= 5
    assert len(hex_sets[0] & hex_sets[1] & hex_sets[2]) == 0
    for mask in range(1, 8):
        sub_size = 0
        verts: set[int] = set()
        for i in range(3):
            if (mask >> i) & 1:
                sub_size += 1
                verts |= hex_sets[i]
        assert len(verts) >= 2 * sub_size + 2

    # Drawing saturation: BFS over the 20 regions (T_in, T_out, and 18 outer cells of h1, h2, h3).
    regions: dict[object, set[int]] = {
        "T_in": {0, 3, 6},
        "T_out": {2, 5, 8},
    }
    edge_to_regs: dict[tuple[int, int], list[object]] = {}
    for e in (ekey(0, 3), ekey(3, 6), ekey(6, 0)):
        edge_to_regs.setdefault(e, []).append("T_in")
    for e in (ekey(2, 5), ekey(5, 8), ekey(8, 2)):
        edge_to_regs.setdefault(e, []).append("T_out")
    for hi, h in enumerate(hexs):
        for i in range(6):
            u, v = h[i], h[(i + 1) % 6]
            ek = ekey(u, v)
            reg_id = (hi, ek)
            regions[reg_id] = {u, v}
            edge_to_regs.setdefault(ek, []).append(reg_id)
    assert len(regions) == 20
    assert all(len(rs) == 2 for rs in edge_to_regs.values())

    edge_set = set(edges)
    non_edges = [(u, v) for u in range(9) for v in range(u + 1, 9) if (u, v) not in edge_set]
    assert len(non_edges) == 15
    for simple_mode in (True, False):
        for u, v in non_edges:
            starts = [r for r, vs in regions.items() if u in vs]
            goals = {r for r, vs in regions.items() if v in vs}
            dist: dict[object, int] = {r: 0 for r in starts}
            queue = list(starts)
            head = 0
            reachable = False
            while head < len(queue):
                r = queue[head]
                head += 1
                if r in goals:
                    reachable = True
                    break
                if dist[r] == 2:
                    continue
                for e, rs in edge_to_regs.items():
                    if r not in rs:
                        continue
                    if simple_mode and (u in e or v in e):
                        continue
                    for r2 in rs:
                        if r2 != r and r2 not in dist:
                            dist[r2] = dist[r] + 1
                            queue.append(r2)
            assert not reachable, f"non-edge {(u, v)} insertable (simple={simple_mode})"

    print(
        f"VERIFY_GEOMETRY=PASS vertices=9 edges=21 collinear=0 crossings=9 "
        f"distinct_pts=9 areas={areas} non_edges_saturated=15"
    )
    return hexs, hex_sets


def verify_conflict_cycles(hex_sets: list[set[int]]) -> None:
    total_injective = 0
    has_2cycle = 0
    only_3cycle = 0
    cycle_free = 0

    for v1 in sorted(hex_sets[0]):
        for v2 in sorted(hex_sets[1]):
            if v2 == v1:
                continue
            for v3 in sorted(hex_sets[2]):
                if v3 == v1 or v3 == v2:
                    continue
                total_injective += 1
                assigned = (v1, v2, v3)
                # Build full conflict digraph K: 5 arcs per hexagon toward f(h_i).
                arcs: set[tuple[int, int]] = set()
                arc_list: list[tuple[int, int]] = []
                for hi in range(3):
                    target = assigned[hi]
                    for u in sorted(hex_sets[hi]):
                        if u == target:
                            continue
                        assert u != target
                        arc = (u, target)
                        assert arc not in arcs, f"parallel arc {arc} for f={assigned}"
                        arcs.add(arc)
                        arc_list.append(arc)
                assert len(arc_list) == 15

                found_2 = False
                for a, b in arcs:
                    if a < b and (b, a) in arcs:
                        found_2 = True
                        break

                found_3 = False
                for a in range(9):
                    for b in range(9):
                        if b == a or (a, b) not in arcs:
                            continue
                        for c in range(9):
                            if c == a or c == b:
                                continue
                            if (b, c) in arcs and (c, a) in arcs:
                                found_3 = True
                                break
                        if found_3:
                            break
                    if found_3:
                        break

                if found_2:
                    has_2cycle += 1
                elif found_3:
                    only_3cycle += 1
                else:
                    cycle_free += 1

    assert total_injective == 162
    assert has_2cycle == 108
    assert only_3cycle == 54
    assert cycle_free == 0
    print(
        f"VERIFY_CONFLICT_CYCLES=PASS total={total_injective} "
        f"has_2cycle={has_2cycle} only_3cycle={only_3cycle} cycle_free={cycle_free}"
    )


def main() -> None:
    ast_self_audit()
    _, hex_sets = verify_geometry_and_saturation()
    verify_conflict_cycles(hex_sets)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
