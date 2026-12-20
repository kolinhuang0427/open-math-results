"""Pure-stdlib exact verifier disproving Florek's 3-cycle conjecture
(arXiv:1206.5467v1, Section 1):
  Every tournament T has a vertex of minimum out-degree belonging to
  delta+(T) arc-disjoint 3-cycles.

Verifies the infinite family T_{5m+5} for m = 2..10 (including exact T_15)
and the tightened 14-vertex instance T_14, checking:
  1. Valid tournament (exactly one arc per unordered pair, no loops).
  2. Unique minimum out-degree vertex v = 0 with delta+(T) = 2m + 1.
  3. Complete enumeration of ALL directed 3-cycles through v = 0, confirming
     every 3-cycle uses an arc (y, 0) with y in B_1, so max arc-disjoint count
     <= |B_1| = m + 2 < 2m + 1 = delta+(T), and exhibiting m + 2 arc-disjoint
     3-cycles.

Zero float, zero complex, zero ast.Div, zero ast.Pow, zero pow().
"""

import ast


def build_family(m):
    a_verts = list(range(1, 2 * m + 2))
    b1_start = 2 * m + 2
    b1_verts = list(range(b1_start, b1_start + m + 2))
    b2_start = b1_start + m + 2
    b2_verts = list(range(b2_start, b2_start + 2 * m + 1))
    n = 5 * m + 5
    arcs = set()
    for a in a_verts:
        arcs.add((0, a))
    for b in b1_verts + b2_verts:
        arcs.add((b, 0))
    for a in a_verts:
        for b1 in b1_verts:
            arcs.add((a, b1))
    for b2 in b2_verts:
        for a in a_verts:
            arcs.add((b2, a))
    for b1 in b1_verts:
        for b2 in b2_verts:
            arcs.add((b1, b2))
    sz_a = 2 * m + 1
    for i in range(sz_a):
        for r in range(1, m + 1):
            arcs.add((a_verts[i], a_verts[(i + r) % sz_a]))
    for part in (b1_verts, b2_verts):
        for i in range(len(part)):
            for j in range(i + 1, len(part)):
                arcs.add((part[i], part[j]))
    return n, arcs, a_verts, b1_verts, b2_verts


def build_t14():
    a_verts = [1, 2, 3, 4, 5]
    b1_verts = [6, 7, 8, 9]
    b2_verts = [10, 11, 12, 13]
    arcs = set()
    for a in a_verts:
        arcs.add((0, a))
    for b in b1_verts + b2_verts:
        arcs.add((b, 0))
    for a in a_verts:
        for b1 in b1_verts:
            arcs.add((a, b1))
    for b2 in b2_verts:
        for a in a_verts:
            arcs.add((b2, a))
    for b1 in b1_verts:
        for b2 in b2_verts:
            arcs.add((b1, b2))
    for i in range(5):
        for r in (1, 2):
            arcs.add((a_verts[i], a_verts[(i + r) % 5]))
    for u, w in ((6, 7), (7, 8), (8, 9), (9, 6), (6, 8), (7, 9)):
        arcs.add((u, w))
    for i in range(4):
        for j in range(i + 1, 4):
            arcs.add((b2_verts[i], b2_verts[j]))
    return 14, arcs, a_verts, b1_verts, b2_verts


def verify_instance(label, n, arcs, a_verts, b1_verts, expected_delta):
    assert len(arcs) * 2 == n * (n - 1), f"{label}: bad arc count"
    for u in range(n):
        assert (u, u) not in arcs, f"{label}: self-loop at {u}"
        for w in range(u + 1, n):
            has_uw = (u, w) in arcs
            has_wu = (w, u) in arcs
            assert has_uw != has_wu, f"{label}: invalid pair ({u},{w})"

    outd = [0] * n
    for u, _ in arcs:
        outd[u] += 1
    dmin = min(outd)
    assert dmin == expected_delta, f"{label}: delta+={dmin} != {expected_delta}"
    min_verts = [u for u in range(n) if outd[u] == dmin]
    assert min_verts == [0], f"{label}: min_verts={min_verts} not unique [0]"

    # Enumerate every directed 3-cycle containing vertex 0: (0 -> x -> y -> 0)
    c3 = []
    for x in range(1, n):
        if (0, x) not in arcs:
            continue
        for y in range(1, n):
            if y == x:
                continue
            if (x, y) in arcs and (y, 0) in arcs:
                c3.append((0, x, y))
    b1_set = set(b1_verts)
    assert len(c3) == len(a_verts) * len(b1_verts), f"{label}: unexpected 3-cycle count"
    in_arcs = set()
    for _, _, y in c3:
        assert y in b1_set, f"{label}: 3-cycle escaped B1 via y={y}"
        in_arcs.add((y, 0))
    assert len(in_arcs) == len(b1_verts) < expected_delta

    # Verify an explicit witness of |B1| arc-disjoint 3-cycles through 0
    used_arcs = set()
    for idx, y in enumerate(b1_verts):
        x = a_verts[idx]
        cyc_arcs = ((0, x), (x, y), (y, 0))
        for e in cyc_arcs:
            assert e in arcs and e not in used_arcs
            used_arcs.add(e)
    return outd, len(c3), len(in_arcs)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.Div, ast.Pow)), f"forbidden op {type(node).__name__}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), (
                f"forbidden constant {type(node.value).__name__}"
            )
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("pow", "float", "complex", "eval", "exec"), (
                f"forbidden call {node.func.id}"
            )
    print("AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)")


if __name__ == "__main__":
    for m in range(2, 11):
        n, arcs, av, b1v, _ = build_family(m)
        outd, nc3, bound = verify_instance(f"T_{n}(m={m})", n, arcs, av, b1v, 2 * m + 1)
        if m == 2:
            print(f"T_15: PASS outd={outd} delta+=5 min_verts=[0] #c3(0)={nc3} max_disjoint={bound}")
    print("FAMILY_T_{5m+5}: PASS (m=2..10, delta+=2m+1, unique min vertex 0, max_disjoint=m+2)")

    n14, arcs14, av14, b1v14, _ = build_t14()
    outd14, nc3_14, bound14 = verify_instance("T_14", n14, arcs14, av14, b1v14, 5)
    print(f"T_14: PASS outd={outd14} delta+=5 min_verts=[0] #c3(0)={nc3_14} max_disjoint={bound14}")

    ast_audit(__file__)
