"""Exact zero-float verifier for targets/aichholzer-dmtcs525-interior-ncpm/.

Verifies the infinite counterexample family (n >= 4, 2n vertices, k = 2n - 3
strictly interior vertices, |E(H_n)| = k + 1 = 2n - 2 removed edges) refuting
Conjecture 1 of Aichholzer et al. (DMTCS 12:1, 2010, pp. 75-86).

Pure exact integer arithmetic only (+, -, *); zero float/complex/Decimal/
Fraction, zero division/floor-division/modulo/power/bitwise/shift operations.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    allowed_imports = {"ast", "sys"}
    banned_binops = (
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
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    banned_const_types = {"float", "complex"}

    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden import-from: " + str(node.module))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError("forbidden binop at line " + str(node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_binops):
            raise AssertionError("forbidden augassign at line " + str(node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("forbidden name at line " + str(node.lineno) + ": " + node.id)
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in banned_const_types:
            raise AssertionError("forbidden constant at line " + str(node.lineno))
    return count


def orient(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def strict_cross(p1, p2, p3, p4):
    o1 = orient(p1, p2, p3)
    o2 = orient(p1, p2, p4)
    o3 = orient(p3, p4, p1)
    o4 = orient(p3, p4, p2)
    return (o1 * o2 < 0) and (o3 * o4 < 0)


def build_instance(n):
    assert n >= 4
    m = 2 * n - 2
    cycle = [(2 * j, 4 * j * (m - 1 - j)) for j in range(m)]
    x = (m - 1, 4 * m - 7)
    y = (m - 1, 4 * m * m + 1)
    pts = cycle + [x, y]
    # Forbidden edges: boundary cycle of C (indices 0..m-1)
    forbidden = set()
    for j in range(m):
        u = j
        v = j + 1 if j + 1 < m else 0
        if u > v:
            u, v = v, u
        forbidden.add((u, v))
    return m, pts, forbidden


def verify_geometry(n):
    m, pts, forbidden = build_instance(n)
    total = len(pts)
    assert total == 2 * n
    assert len(set(pts)) == total
    assert len(forbidden) == m
    assert m == 2 * n - 2

    idx_x = m
    idx_y = m + 1
    x = pts[idx_x]
    y = pts[idx_y]

    # 1. Strict general position (check all triples)
    for i in range(total):
        for j in range(i + 1, total):
            for k in range(j + 1, total):
                assert orient(pts[i], pts[j], pts[k]) != 0

    # 2. Lemma 1 closed-form identities
    for a in range(m):
        for b in range(a + 1, m):
            s_ab = 2 * (a * b + (m - 1 - a) * (m - 1 - b))
            assert orient(pts[a], pts[b], x) == 2 * (b - a) * ((4 * m - 7) - s_ab)
            assert orient(pts[a], pts[b], y) == 2 * (b - a) * ((4 * m * m + 1) - s_ab)
            for d in range(b + 1, m):
                assert orient(pts[a], pts[b], pts[d]) == -8 * (b - a) * (d - a) * (d - b)
        assert orient(x, y, pts[a]) == (4 * m * m - 4 * m + 8) * (m - 1 - 2 * a)

    # 3. Strictly convex CW order on C
    for j in range(m):
        j1 = j + 1 if j + 1 < m else 0
        j2 = j1 + 1 if j1 + 1 < m else 0
        assert orient(pts[j], pts[j1], pts[j2]) < 0

    # 4. Convex hull is CCW triangle (C_0, C_{m-1}, y); k = 2n - 3 strictly interior points
    c0 = pts[0]
    cm1 = pts[m - 1]
    assert orient(c0, cm1, y) > 0
    interior_count = 0
    for idx in range(total):
        if idx in (0, m - 1, idx_y):
            continue
        p = pts[idx]
        assert orient(c0, cm1, p) > 0
        assert orient(cm1, y, p) > 0
        assert orient(y, c0, p) > 0
        interior_count += 1
    assert interior_count == 2 * n - 3
    assert interior_count >= n - 2
    assert len(forbidden) == interior_count + 1

    # 5. Lemma 3: x strictly inside C and x C_j strictly crosses ear chord C_{j-1} C_{j+1}
    for j in range(m):
        j_prev = j - 1 if j > 0 else m - 1
        j_next = j + 1 if j + 1 < m else 0
        assert orient(pts[j], pts[j_next], x) < 0
        assert orient(pts[j_prev], pts[j_next], pts[j]) > 0
        assert orient(pts[j_prev], pts[j_next], x) < 0
        assert orient(x, pts[j], pts[j_prev]) > 0
        assert orient(x, pts[j], pts[j_next]) < 0
        assert strict_cross(x, pts[j], pts[j_prev], pts[j_next])

    return m, pts, forbidden


def count_all_matchings_bruteforce(pts, forbidden):
    total_pm = 0
    nc_all = 0
    nc_avoid = 0

    def dfs(rem, used, avoids):
        nonlocal total_pm, nc_all, nc_avoid
        if not rem:
            total_pm += 1
            if avoids:
                nc_avoid += 1
            nc_all += 1
            return
        a = rem[0]
        for pos in range(1, len(rem)):
            b = rem[pos]
            e = (a, b) if a < b else (b, a)
            # Check crossing only against used edges
            ok = True
            for u, v in used:
                if strict_cross(pts[a], pts[b], pts[u], pts[v]):
                    ok = False
                    break
            next_rem = rem[1:pos] + rem[pos + 1:]
            if ok:
                dfs(next_rem, used + [e], avoids and (e not in forbidden))
            else:
                # Still count total_pm accurately without further crossing checks
                count_only_total(next_rem)

    def count_only_total(rem):
        nonlocal total_pm
        if not rem:
            total_pm += 1
            return
        for pos in range(1, len(rem)):
            count_only_total(rem[1:pos] + rem[pos + 1:])

    dfs(list(range(len(pts))), [], True)
    return total_pm, nc_all, nc_avoid


def exists_nc_avoiding(pts, forbidden):
    def dfs(rem, used):
        if not rem:
            return used
        a = rem[0]
        for pos in range(1, len(rem)):
            b = rem[pos]
            e = (a, b) if a < b else (b, a)
            if e in forbidden:
                continue
            ok = True
            for u, v in used:
                if strict_cross(pts[a], pts[b], pts[u], pts[v]):
                    ok = False
                    break
            if ok:
                res = dfs(rem[1:pos] + rem[pos + 1:], used + [e])
                if res is not None:
                    return res
        return None

    return dfs(list(range(len(pts))), [])


def main():
    ast_nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(ast_nodes))

    # Exhaustive verification for n = 4 (2n = 8) and n = 5 (2n = 10)
    m4, pts4, f4 = verify_geometry(4)
    tot4, nc4, av4 = count_all_matchings_bruteforce(pts4, f4)
    assert tot4 == 105
    assert av4 == 0
    print("EXHAUSTIVE_N4_OK total_pm=" + str(tot4) + " nc_all=" + str(nc4) + " nc_avoid=" + str(av4))

    m5, pts5, f5 = verify_geometry(5)
    tot5, nc5, av5 = count_all_matchings_bruteforce(pts5, f5)
    assert tot5 == 945
    assert av5 == 0
    print("EXHAUSTIVE_N5_OK total_pm=" + str(tot5) + " nc_all=" + str(nc5) + " nc_avoid=" + str(av5))

    # Exhaustive avoiding-matching search for n = 6 (2n = 12)
    m6, pts6, f6 = verify_geometry(6)
    surv6 = exists_nc_avoiding(pts6, f6)
    assert surv6 is None
    print("BACKTRACK_N6_OK m=" + str(m6) + " nc_avoid=0")

    # Sanity check: removing any m - 1 = k edges of H_4 leaves a non-crossing perfect matching
    for skip in sorted(f4):
        reduced = set(f4)
        reduced.remove(skip)
        assert exists_nc_avoiding(pts4, reduced) is not None
    print("MINIMALITY_H4_OK removed_each_edge_leaves_ncpm=True")

    # Geometry, Lemma 1, convexity, hull, and Lemma 3 ear-crossing for n = 4..20
    for n in range(7, 21):
        verify_geometry(n)
    print("FAMILY_GEOMETRY_OK n_range=4..20")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
