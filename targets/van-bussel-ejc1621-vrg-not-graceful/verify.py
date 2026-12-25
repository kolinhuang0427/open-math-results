"""Exact pure-integer verifier for Van Bussel (E-JC 2002, #R4) Section 5.3 Question disproof.

Verifies:
  1. AST self-audit (import allowlist {"ast", "pathlib"}; no float, complex, Decimal,
     Fraction, math, cmath, decimal, fractions, Div, FloorDiv, Pow, pow, eval, exec,
     compile, __import__).
  2. Structural properties of G = K_4 -- K_4 (two K_4 cliques joined by a single bridge):
     simple, connected, 8 vertices, 13 edges, degrees (3,3,3,4,4,3,3,3), disjoint closed
     neighborhoods for vertices 0 and 5.
  3. Direct check of the VRG labelling f = (1, 10, 13, 0, 8, 1, 6, 12).
  4. Positive controls for the backtracking solver (K_4, K_3--K_3, K_4--K_3).
  5. Two independent uncapped exact exhaustive symmetry-reduced searches proving G has
     0 proper graceful labellings (Reduction A: swap + clique sorting; Reduction B:
     label complement f -> 13 - f + clique sorting).
"""

import ast
from pathlib import Path


def ast_self_audit(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    allowed_imports = {"ast", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "math", "cmath", "decimal", "fractions",
        "eval", "exec", "compile", "__import__", "pow",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Banned literal {node.value!r} at line {node.lineno}")
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Banned operator {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(f"Banned attribute {node.attr!r} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    raise AssertionError(f"Unlisted import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in allowed_imports:
                raise AssertionError(f"Unlisted import-from {node.module!r} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names:
                    raise AssertionError(f"Banned imported symbol {alias.name!r} at line {node.lineno}")


def build_adj(n: int, edges):
    seen = set()
    adj = [[] for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        key = (u, v) if u < v else (v, u)
        assert key not in seen
        seen.add(key)
        adj[u].append(v)
        adj[v].append(u)
    return adj


def is_connected(n: int, adj) -> bool:
    vis = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                stack.append(w)
    return len(vis) == n


def check_edge_bijection(edges, lab) -> None:
    m = len(edges)
    for x in lab:
        assert 0 <= x <= m
    diffs = []
    for u, v in edges:
        d = lab[u] - lab[v]
        diffs.append(-d if d < 0 else d)
    assert sorted(diffs) == list(range(1, m + 1))


def search_graceful(n: int, edges, order, bounds_fn, stop_on_first: bool = False):
    """Uncapped exact backtracking for proper graceful labellings under lossless bounds."""
    m = len(edges)
    adj = build_adj(n, edges)
    used_v = [False] * (m + 1)
    used_e = [False] * (m + 1)
    lab = [-1] * n
    nodes = [0]
    sols = []

    def bt(idx: int) -> bool:
        nodes[0] += 1
        if idx == n:
            check_edge_bijection(edges, lab)
            assert len(set(lab)) == n
            sols.append(lab[:])
            return stop_on_first
        u = order[idx]
        lo, hi = bounds_fn(u, lab, m)
        for x in range(lo, hi + 1):
            if used_v[x]:
                continue
            ok = True
            added = []
            for w in adj[u]:
                lw = lab[w]
                if lw != -1:
                    d = x - lw
                    if d < 0:
                        d = -d
                    if d == 0 or used_e[d]:
                        ok = False
                        break
                    used_e[d] = True
                    added.append(d)
            if ok:
                lab[u] = x
                used_v[x] = True
                stop = bt(idx + 1)
                used_v[x] = False
                lab[u] = -1
                if stop:
                    for d in added:
                        used_e[d] = False
                    return True
            for d in added:
                used_e[d] = False
        return False

    bt(0)
    return nodes[0], sols


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    n = 8
    edges = [
        (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        (4, 5), (4, 6), (4, 7), (5, 6), (5, 7), (6, 7),
        (3, 4),
    ]
    assert len(edges) == 13
    adj = build_adj(n, edges)
    assert is_connected(n, adj)
    degs = [len(adj[u]) for u in range(n)]
    assert degs == [3, 3, 3, 4, 4, 3, 3, 3]
    closed_0 = {0} | set(adj[0])
    closed_5 = {5} | set(adj[5])
    assert closed_0.isdisjoint(closed_5)
    print(f"SUITE1_OK n={n} m={len(edges)} degs={degs} connected=True disjoint_0_5=True")

    # Suite 2: verify the explicit VRG labelling.
    f_vrg = [1, 10, 13, 0, 8, 1, 6, 12]
    assert len(f_vrg) == n
    check_edge_bijection(edges, f_vrg)
    repeated = [x for x in range(14) if f_vrg.count(x) > 1]
    assert repeated == [1] and f_vrg[0] == 1 and f_vrg[5] == 1
    print(f"SUITE2_OK f_vrg={f_vrg} repeated_label={repeated} edge_labels=1..13")

    # Suite 3: positive controls confirming the backtracking solver finds proper graceful labellings.
    def no_bounds(_u, _lab, m):
        return 0, m

    controls = [
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("K3--K3", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (2, 3)]),
        ("K4--K3", 7, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (3, 4), (4, 5), (4, 6), (5, 6)]),
    ]
    ctrl_out = []
    for name, cn, cedges in controls:
        _, sols = search_graceful(cn, cedges, list(range(cn)), no_bounds, stop_on_first=True)
        assert len(sols) == 1
        ctrl_out.append((name, sols[0]))
    print(f"SUITE3_OK controls={ctrl_out}")

    # Suite 4: Reduction A (swap + clique sorting: f(3)<f(4), f(0)<f(1)<f(2), f(5)<f(6)<f(7)).
    def bounds_a(u, lab, m):
        if u == 4:
            return lab[3] + 1, m
        if u == 1:
            return lab[0] + 1, m
        if u == 2:
            return lab[1] + 1, m
        if u == 6:
            return lab[5] + 1, m
        if u == 7:
            return lab[6] + 1, m
        return 0, m

    nodes_a, sols_a = search_graceful(n, edges, [3, 4, 0, 1, 2, 5, 6, 7], bounds_a, stop_on_first=False)
    assert len(sols_a) == 0

    # Suite 5: Reduction B (complement symmetry f->13-f: f(3)<=6, f(0)<f(1)<f(2), f(5)<f(6)<f(7)).
    def bounds_b(u, lab, m):
        if u == 3:
            return 0, 6
        if u == 1:
            return lab[0] + 1, m
        if u == 2:
            return lab[1] + 1, m
        if u == 6:
            return lab[5] + 1, m
        if u == 7:
            return lab[6] + 1, m
        return 0, m

    nodes_b, sols_b = search_graceful(n, edges, [3, 0, 1, 2, 4, 5, 6, 7], bounds_b, stop_on_first=False)
    assert len(sols_b) == 0
    print(f"SUITE4_5_OK redA_nodes={nodes_a} redA_sols=0 redB_nodes={nodes_b} redB_sols=0")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
