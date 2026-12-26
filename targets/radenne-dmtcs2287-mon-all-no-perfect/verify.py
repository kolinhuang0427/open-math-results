"""Exact integer verifier for the 12-hexagon counterexample to Radenne's
monochromatic-to-perfect tiling question (DMTCS proc. AA, 2001, p. 298).

Pure exact-integer arithmetic only: zero floats, zero /, //, %, **, <<, >>,
divmod, pow, round, Fraction, or Decimal. Allowed imports: ast, sys.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_names = {
        "pow", "round", "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__", "divmod",
    }
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"disallowed import-from: {node.module}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, banned_ops), f"banned op: {type(node.op).__name__}"
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, f"banned name: {node.id}"
        elif isinstance(node, ast.Attribute):
            assert node.attr not in banned_names, f"banned attr: {node.attr}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"disallowed constant type: {type(node.value).__name__}"
            )


DIRS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
BAR_DIRS = ((1, 0), (0, 1), (1, -1))
COLOR_NAMES = ("a", "b", "c")


def mod3(x):
    while x < 0:
        x += 3
    while x >= 3:
        x -= 3
    return x


def cell_color(cell):
    return mod3(cell[0] - cell[1])


def is_adjacent(u, v):
    return (v[0] - u[0], v[1] - u[1]) in DIRS


def corners_of(q, r):
    # Dual vertices of the hexagon (q, r) in CCW order:
    # (0, q, r) is the corner shared by {(q, r), (q+1, r), (q, r+1)}
    # (1, q, r) is the corner shared by {(q, r), (q-1, r), (q, r-1)}
    return (
        (0, q, r),
        (1, q, r + 1),
        (0, q - 1, r),
        (1, q, r),
        (0, q, r - 1),
        (1, q + 1, r),
    )


def prev6(i):
    return 5 if i == 0 else i - 1


def is_connected(cells):
    if not cells:
        return True
    start = min(cells)
    vis = {start}
    stack = [start]
    while stack:
        q, r = stack.pop()
        for dq, dr in DIRS:
            nb = (q + dq, r + dr)
            if nb in cells and nb not in vis:
                vis.add(nb)
                stack.append(nb)
    return len(vis) == len(cells)


def check_domain_properties(dom):
    assert len(dom) == 12
    # Check 180-degree rotational symmetry (q, r) -> (4 - q, 7 - r).
    for q, r in dom:
        assert (4 - q, 7 - r) in dom
        assert cell_color((4 - q, 7 - r)) == mod3(-cell_color((q, r)))

    # Check proper 3-coloring on all adjacent pairs inside D.
    for u in dom:
        for dq, dr in DIRS:
            v = (u[0] + dq, u[1] + dr)
            if v in dom:
                assert cell_color(u) != cell_color(v)

    # Check exact color counts (4, 4, 4).
    counts = [0, 0, 0]
    for c in dom:
        counts[cell_color(c)] += 1
    assert counts == [4, 4, 4]

    # Check connectedness and 2-vertex-connectedness (no cut-cell).
    assert is_connected(dom)
    for skip in dom:
        assert is_connected(dom - {skip}), f"cut-cell found: {skip}"

    # Check no holes (exterior in bounding box connected and contains all non-D cells).
    qs = [q for q, _ in dom]
    rs = [r for _, r in dom]
    q0, q1 = min(qs) - 1, max(qs) + 1
    r0, r1 = min(rs) - 1, max(rs) + 1
    ext = {(q0, r0)}
    stack = [(q0, r0)]
    while stack:
        q, r = stack.pop()
        for dq, dr in DIRS:
            nq, nr = q + dq, r + dr
            if q0 <= nq <= q1 and r0 <= nr <= r1 and (nq, nr) not in dom and (nq, nr) not in ext:
                ext.add((nq, nr))
                stack.append((nq, nr))
    for q in range(q0, q1 + 1):
        for r in range(r0, r1 + 1):
            if (q, r) not in dom:
                assert (q, r) in ext, f"hole cell found: {(q, r)}"

    # Check boundary consists of a single simple cycle (30 edges, 30 vertices).
    bdy_edges = []
    bdy_adj = {}
    for q, r in dom:
        cs = corners_of(q, r)
        for i in range(6):
            dq, dr = DIRS[i]
            nb = (q + dq, r + dr)
            if nb not in dom:
                u = cs[prev6(i)]
                v = cs[i]
                bdy_edges.append((u, v))
                bdy_adj.setdefault(u, []).append(v)
                bdy_adj.setdefault(v, []).append(u)
    assert len(bdy_edges) == 30
    assert len(bdy_adj) == 30
    for v, nbs in bdy_adj.items():
        assert len(nbs) == 2, f"boundary vertex {v} has degree {len(nbs)}"
    v0 = min(bdy_adj.keys())
    vis = {v0}
    stack = [v0]
    while stack:
        u = stack.pop()
        for w in bdy_adj[u]:
            if w not in vis:
                vis.add(w)
                stack.append(w)
    assert len(vis) == len(bdy_adj)


def check_triangle_tile(cells):
    assert len(cells) == 3
    a, b, c = cells
    assert is_adjacent(a, b) and is_adjacent(b, c) and is_adjacent(a, c)
    assert {cell_color(a), cell_color(b), cell_color(c)} == {0, 1, 2}


def check_bar_tile(cells, expected_col):
    assert len(cells) == 3
    s = sorted(cells)
    p0, p1, p2 = s
    d1 = (p1[0] - p0[0], p1[1] - p0[1])
    d2 = (p2[0] - p1[0], p2[1] - p1[1])
    assert d1 == d2 and d1 in BAR_DIRS
    assert cell_color(p1) == expected_col
    assert {cell_color(p0), cell_color(p1), cell_color(p2)} == {0, 1, 2}


def enumerate_tilings(dom, mode):
    # mode == "perfect" (triangles only), "all" (all 5 tiles), or 0/1/2 (i-monochromatic).
    tile_set = set()
    for q, r in sorted(dom):
        for t in (
            ((q, r), (q + 1, r), (q, r + 1)),
            ((q, r), (q - 1, r), (q, r - 1)),
        ):
            ts = tuple(sorted(t))
            if all(x in dom for x in ts):
                check_triangle_tile(ts)
                tile_set.add(("T", -1, ts))
        if mode != "perfect":
            for dq, dr in BAR_DIRS:
                bs = tuple(sorted(((q - dq, r - dr), (q, r), (q + dq, r + dr))))
                if all(x in dom for x in bs):
                    bc = cell_color((q, r))
                    check_bar_tile(bs, bc)
                    if mode == "all" or bc == mode:
                        tile_set.add(("B", bc, bs))

    all_tiles = sorted(tile_set)
    dom_list = sorted(dom)
    tbc = {c: [] for c in dom_list}
    for it in all_tiles:
        for c in it[2]:
            tbc[c].append(it)

    sols = []
    chosen = []

    def backtrack(covered):
        if len(covered) == len(dom_list):
            sols.append(tuple(sorted(chosen)))
            return
        # Pick uncovered cell with fewest compatible remaining tiles.
        best_cands = None
        for c in dom_list:
            if c in covered:
                continue
            cands = [it for it in tbc[c] if all(x not in covered for x in it[2])]
            if not cands:
                return
            if best_cands is None or len(cands) < len(best_cands):
                best_cands = cands
                if len(best_cands) == 1:
                    break
        for it in best_cands:
            for x in it[2]:
                covered.add(x)
            chosen.append(it)
            backtrack(covered)
            chosen.pop()
            for x in it[2]:
                covered.remove(x)

    backtrack(set())
    return sorted(set(sols))


def check_explicit_monochromatic_and_proof(dom):
    explicit = {
        0: (
            ("T", -1, ((0, 5), (0, 6), (1, 5))),
            ("T", -1, ((3, 2), (4, 1), (4, 2))),
            ("B", 0, ((0, 4), (1, 4), (2, 4))),
            ("B", 0, ((2, 3), (3, 3), (4, 3))),
        ),
        1: (
            ("T", -1, ((1, 4), (1, 5), (2, 4))),
            ("T", -1, ((3, 3), (4, 2), (4, 3))),
            ("B", 1, ((0, 4), (0, 5), (0, 6))),
            ("B", 1, ((2, 3), (3, 2), (4, 1))),
        ),
        2: (
            ("T", -1, ((0, 4), (0, 5), (1, 4))),
            ("T", -1, ((2, 3), (3, 2), (3, 3))),
            ("B", 2, ((0, 6), (1, 5), (2, 4))),
            ("B", 2, ((4, 1), (4, 2), (4, 3))),
        ),
    }
    for col in (0, 1, 2):
        covered = set()
        n_bars = 0
        for kind, bc, cells in explicit[col]:
            assert all(x in dom for x in cells)
            if kind == "T":
                check_triangle_tile(cells)
            else:
                assert bc == col
                check_bar_tile(cells, col)
                n_bars += 1
            for x in cells:
                assert x not in covered, f"overlap at {x}"
                covered.add(x)
        assert covered == dom and n_bars == 2

        sols = enumerate_tilings(dom, col)
        assert len(sols) == 1
        assert sols[0] == tuple(sorted(explicit[col]))

    # Check all general tilings are even (2 or 4 bars, zero odd tilings).
    all_sols = enumerate_tilings(dom, "all")
    assert len(all_sols) == 10
    bar_counts = {}
    for s in all_sols:
        nb = sum(1 for it in s if it[0] == "B")
        assert nb in (2, 4), f"unexpected bar count {nb}"
        bar_counts[nb] = bar_counts.get(nb, 0) + 1
    assert bar_counts == {2: 9, 4: 1}

    # Check the 2-line forced-triangle overlap at (0, 5) and symmetric (4, 2).
    for pair_a, pair_b, overlap in (
        ((0, 4), (0, 6), (0, 5)),
        ((4, 1), (4, 3), (4, 2)),
    ):
        nbs_a = [(pair_a[0] + dq, pair_a[1] + dr) for dq, dr in DIRS if (pair_a[0] + dq, pair_a[1] + dr) in dom]
        nbs_b = [(pair_b[0] + dq, pair_b[1] + dr) for dq, dr in DIRS if (pair_b[0] + dq, pair_b[1] + dr) in dom]
        assert len(nbs_a) == 2 and is_adjacent(nbs_a[0], nbs_a[1])
        assert len(nbs_b) == 2 and is_adjacent(nbs_b[0], nbs_b[1])
        assert overlap in nbs_a and overlap in nbs_b

    # Exhaustively confirm no perfect tiling exists.
    assert enumerate_tilings(dom, "perfect") == []


def main():
    ast_self_audit(__file__)
    dom = {
        (0, 4), (0, 5), (0, 6),
        (1, 4), (1, 5),
        (2, 3), (2, 4),
        (3, 2), (3, 3),
        (4, 1), (4, 2), (4, 3),
    }
    check_domain_properties(dom)
    check_explicit_monochromatic_and_proof(dom)
    print("AST_AUDIT=PASS")
    print("DOMAIN_CELLS=12 COLORS=(4,4,4) TWO_CONNECTED=TRUE SIMPLE_DISK=TRUE BDY_LEN=30")
    print("GENERAL_TILINGS=10 BAR_COUNTS={2:9,4:1} ALL_EVEN=TRUE")
    print("MON_A=1(2_BARS) MON_B=1(2_BARS) MON_C=1(2_BARS) PERFECT_TILINGS=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
