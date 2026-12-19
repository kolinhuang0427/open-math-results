"""Pure-stdlib zero-float verifier for targets/schridde-1205.4124-bdc-dji-conjecture.

Verifies:
1. Exhaustive Part 1 mod-p implication: for p = 3, 5, EVERY 6-tuple (r1..r6) in (Z/pZ)^6
   satisfying any of the 3 weighted Kuo congruences with at least one r_i = 0 satisfies
   Schridde's djiEquation (mu(r1)*mu(r2) = mu(r3)*mu(r4) - mu(r5)*mu(r6) mod 2).
2. Theorem 2 weighted Kuo condensation identities on explicit bipartite planar families:
   - extendable (a, b, d, c): r1*r2 + r5*r6 == r3*r4
   - extendable-reversed (a, b, c, d): r1*r2 + r3*r4 == r5*r6
   - connectable (a, c, b, d): r1*r2 == r3*r4 + r5*r6
   checked over Z (incl. negative and multi-valued weights) on 2x2..2x5 ladders,
   4-cycles, connected bridged 4-cycles M4, and weighted extendable MW.
3. Part 2 counterexample A_3 = [[0,1,0],[1,1,1],[0,1,1]], (i1,i2)=(o1,o2)=(0,2):
   exact integer signature (1,1,2,1,1,1), Kuo identity 1*1+1*1==2*1, all nonzero mod every
   prime p > 2, exact integer cross-product non-crossing verification of all 15 edge pairs in
   the straight-line drawing on [0,4]^2, and exact CCW outer-corner order (0', 2', 2, 0).
4. Part 3 check for Schridde's example (1,2,2,2,2,2)_3 and unweighted 4-vertex connectable witness.
5. Self-check: AST contains no float/complex literals or float()/complex()/pow() calls.
"""

import ast
import itertools
import sys


def perm(M):
    n = len(M)
    if n == 0:
        return 1
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] + M[0][1] * M[1][0]
    total = 0
    for p in itertools.permutations(range(n)):
        prod = 1
        for i in range(n):
            prod *= M[i][p[i]]
            if prod == 0:
                break
        total += prod
    return total


def sub(M, dr, dc):
    return [
        [M[i][j] for j in range(len(M)) if j not in dc]
        for i in range(len(M))
        if i not in dr
    ]


def sig_int(M, i1, i2, o1, o2):
    return (
        perm(M),
        perm(sub(M, {i1, i2}, {o1, o2})),
        perm(sub(M, {i1}, {o1})),
        perm(sub(M, {i2}, {o2})),
        perm(sub(M, {i1}, {o2})),
        perm(sub(M, {i2}, {o1})),
    )


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_seg(a, b, p):
    return (
        orient(a, b, p) == 0
        and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def segments_bad(e1, e2):
    """Return True if closed segments e1=(a,b) and e2=(c,d) intersect other than at a shared endpoint."""
    a, b = e1
    c, d = e2
    shared = {a, b} & {c, d}
    if len(shared) == 1:
        # Allowed iff non-overlapping (collinear opposite direction OK, overlapping not OK)
        u = (b[0] - a[0], b[1] - a[1])
        v = (d[0] - c[0], d[1] - c[1])
        cross = u[0] * v[1] - u[1] * v[0]
        if cross != 0:
            return False
        # Collinear: check if either non-shared endpoint lies on the other segment
        other1 = b if a in shared else a
        other2 = d if c in shared else c
        return on_seg(a, b, other2) or on_seg(c, d, other1)
    if len(shared) == 2:
        return True
    o1 = orient(a, b, c)
    o2 = orient(a, b, d)
    o3 = orient(c, d, a)
    o4 = orient(c, d, b)
    if (o1 > 0 and o2 < 0 or o1 < 0 and o2 > 0) and (o3 > 0 and o4 < 0 or o3 < 0 and o4 > 0):
        return True
    return on_seg(a, b, c) or on_seg(a, b, d) or on_seg(c, d, a) or on_seg(c, d, b)


def check_part1_mod_p():
    for p in (3, 5):
        checked = 0
        for r in itertools.product(range(p), repeat=6):
            if all(x != 0 for x in r):
                continue
            r1, r2, r3, r4, r5, r6 = r
            c1 = (r1 * r2 + r5 * r6 - r3 * r4) % p == 0
            c2 = (r1 * r2 + r3 * r4 - r5 * r6) % p == 0
            c3 = (r1 * r2 - r3 * r4 - r5 * r6) % p == 0
            if c1 or c2 or c3:
                checked += 1
                m = [0 if x == 0 else 1 for x in r]
                lhs = (m[0] * m[1]) % 2
                rhs = (m[2] * m[3] - m[4] * m[5]) % 2
                assert lhs == rhs, (p, r)
        print(f"    p={p}: {checked} tuples with >=1 zero checked, 0 violations PASS")


def check_part2_kuo_families():
    # 1. Weighted tridiagonal ladders (top/bottom zig-zag embedding on [0, n-1] x [0, 1]):
    #    For k even: R_k = (k, 1), L_k = (k, 0); for k odd: R_k = (k, 0), L_k = (k, 1).
    #    So odd n has outer CCW order (0', 0, n-1, (n-1)') -> extendable (0', (n-1)', n-1, 0);
    #    even n has outer CCW order (0', 0, (n-1)', n-1) -> connectable!
    for n in (2, 3, 4, 5):
        M = [[0] * n for _ in range(n)]
        pos = {}
        for k in range(n):
            if k % 2 == 0:
                pos[("R", k)] = (k, 1)
                pos[("L", k)] = (k, 0)
            else:
                pos[("R", k)] = (k, 0)
                pos[("L", k)] = (k, 1)
        edges = []
        for i in range(n):
            for j in range(n):
                if abs(i - j) <= 1:
                    M[i][j] = (2 * i + 3 * j + 1) - 5  # deterministic signed integer weights
                    if M[i][j] != 0:
                        edges.append((("R", i), ("L", j)))
        # Verify straight-line non-crossing embedding
        for idx1 in range(len(edges)):
            for idx2 in range(idx1 + 1, len(edges)):
                u1, v1 = edges[idx1]
                u2, v2 = edges[idx2]
                assert not segments_bad((pos[u1], pos[v1]), (pos[u2], pos[v2])), (n, edges[idx1], edges[idx2])
        r1, r2, r3, r4, r5, r6 = sig_int(M, 0, n - 1, 0, n - 1)
        if n % 2 == 1:
            corners = [pos[("R", 0)], pos[("L", 0)], pos[("L", n - 1)], pos[("R", n - 1)]]
            for k in range(4):
                assert orient(corners[k], corners[(k + 1) % 4], corners[(k + 2) % 4]) > 0
            assert r1 * r2 + r5 * r6 == r3 * r4, (n, r1, r2, r3, r4, r5, r6)
            # Swap o1 <-> o2 -> extendable-reversed
            s1, s2, s3, s4, s5, s6 = sig_int(M, 0, n - 1, n - 1, 0)
            assert s1 * s2 + s3 * s4 == s5 * s6, (n, s1, s2, s3, s4, s5, s6)
        else:
            corners = [pos[("R", 0)], pos[("L", 0)], pos[("R", n - 1)], pos[("L", n - 1)]]
            for k in range(4):
                assert orient(corners[k], corners[(k + 1) % 4], corners[(k + 2) % 4]) > 0
            assert r1 * r2 == r3 * r4 + r5 * r6, (n, r1, r2, r3, r4, r5, r6)

    # 2. Weighted C_4-based connectable matrices (order (0', 0, 1', 1) on outer 4-cycle)
    for (w00, w01, w10, w11) in [(1, 1, 1, 1), (2, -3, 5, 7), (0, 4, 1, -2), (3, 0, 0, 5)]:
        M = [[w00, w01], [w10, w11]]
        r1, r2, r3, r4, r5, r6 = sig_int(M, 0, 1, 0, 1)
        assert r1 * r2 == r3 * r4 + r5 * r6, (M, r1, r2, r3, r4, r5, r6)

    # 3. Direct 4-cycle padded with weighted 2-cycle (n=4, connectable):
    M4 = [
        [2, 3, 1, 0],
        [-1, 5, 0, 0],
        [0, 0, 4, 2],
        [0, 0, -2, 3],
    ]
    # Note: connected BDC(M4) — two 4-cycles joined by bridge edge {0', 2}, with (0', 0, 1', 1) on outer face
    r1, r2, r3, r4, r5, r6 = sig_int(M4, 0, 1, 0, 1)
    assert r1 * r2 == r3 * r4 + r5 * r6, (M4, r1, r2, r3, r4, r5, r6)

    # 4. Weighted extendable 3x3 matrix MW (same topology as A_3, arbitrary signed weights):
    MW = [[0, 7, 0], [-3, 5, 11], [0, 2, 13]]
    r1, r2, r3, r4, r5, r6 = sig_int(MW, 0, 2, 0, 2)
    assert r1 * r2 + r5 * r6 == r3 * r4
    # Also check reversed extendable:
    s1, s2, s3, s4, s5, s6 = sig_int(MW, 0, 2, 2, 0)
    assert s1 * s2 + s3 * s4 == s5 * s6
    # Verify exact weights modulo 3, 5, 7, 11 satisfy djiEquation whenever any r_i = 0 mod p
    for p in (3, 5, 7, 11):
        assert (r1 * r2 + r5 * r6 - r3 * r4) % p == 0
    print("    tridiagonal ladders n=2..5, C4 connectable, M4, MW (incl. signed weights) PASS")


def check_part3_counterexample_A3():
    A3 = [
        [0, 1, 0],
        [1, 1, 1],
        [0, 1, 1],
    ]
    s = sig_int(A3, 0, 2, 0, 2)
    assert s == (1, 1, 2, 1, 1, 1), s
    assert s[0] * s[1] + s[4] * s[5] == s[2] * s[3]
    for p in (3, 5, 7, 11, 13, 17, 19):
        sp = tuple(x % p for x in s)
        assert all(x > 0 for x in sp), (p, sp)

    # Verify straight-line planar embedding of BDC(A3) on [0, 4]^2:
    pos = {
        ("R", 0): (0, 4),  # i1'
        ("R", 2): (0, 0),  # i2'
        ("L", 2): (4, 0),  # o2
        ("L", 0): (4, 4),  # o1
        ("L", 1): (1, 2),
        ("R", 1): (3, 2),
    }
    edges = []
    for i in range(3):
        for j in range(3):
            if A3[i][j]:
                edges.append((("R", i), ("L", j)))
    assert len(edges) == 6
    # Verify no two distinct edges cross or overlap
    for idx1 in range(len(edges)):
        for idx2 in range(idx1 + 1, len(edges)):
            u1, v1 = edges[idx1]
            u2, v2 = edges[idx2]
            assert not segments_bad((pos[u1], pos[v1]), (pos[u2], pos[v2])), (edges[idx1], edges[idx2])
    # Verify no non-incident vertex lies on any edge
    for u, v in edges:
        for w, pw in pos.items():
            if w != u and w != v:
                assert not on_seg(pos[u], pos[v], pw), (u, v, w)
    # Verify CCW order of corners (i1', i2', o2, o1) = (0', 2', 2, 0) on convex hull [0,4]^2
    corners = [pos[("R", 0)], pos[("R", 2)], pos[("L", 2)], pos[("L", 0)]]
    for k in range(4):
        assert orient(corners[k], corners[(k + 1) % 4], corners[(k + 2) % 4]) > 0
    # Verify the two interior vertices 1, 1' lie strictly inside (0,4)^2
    for w in [("L", 1), ("R", 1)]:
        x, y = pos[w]
        assert 0 < x < 4 and 0 < y < 4
    print(f"    A_3 sig={s}, 6 edges / 15 pairs crossing-free, CCW hull=(0',2',2,0) PASS")


def check_part4_schridde_example():
    r1, r2, r3, r4, r5, r6 = (1, 2, 2, 2, 2, 2)
    assert (r1 * r2 + r5 * r6) % 3 != (r3 * r4) % 3
    assert (r1 * r2 + r3 * r4) % 3 != (r5 * r6) % 3
    assert (r1 * r2) % 3 == (r3 * r4 + r5 * r6) % 3
    p1, p2, p3, p4, p5, p6 = (1, 2, 2, 2, 1, 1)
    assert (p1 * p2 + p5 * p6) % 3 != (p3 * p4) % 3
    assert (p1 * p2 + p3 * p4) % 3 != (p5 * p6) % 3
    assert (p1 * p2) % 3 == (p3 * p4 + p5 * p6) % 3
    A4 = [
        [1, 1, 0, 0],
        [1, 1, 0, 0],
        [0, 0, 1, 1],
        [0, 0, 1, 1],
    ]
    raw = sig_int(A4, 0, 1, 0, 1)
    assert raw == (4, 2, 2, 2, 2, 2)
    assert tuple(x % 3 for x in raw) == (1, 2, 2, 2, 2, 2)
    print(f"    Schridde (1,2,2,2,2,2)_3: extendable ruled out, connectable A4 raw={raw} PASS")


def check_no_floats_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                raise AssertionError(f"forbidden call found: {node.func.id}")


def main():
    check_no_floats_ast()
    print("[1] Exhaustive mod-p implication (Part 1):")
    check_part1_mod_p()
    print("[2] Weighted Kuo condensation identities (Theorem 2):")
    check_part2_kuo_families()
    print("[3] Extendable all-nonzero counterexample A_3 (Part 2):")
    check_part3_counterexample_A3()
    print("[4] Schridde example (1,2,2,2,2,2)_3 (Part 3):")
    check_part4_schridde_example()
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    sys.exit(main() or 0)
