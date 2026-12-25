"""Exact pure-integer verifier for Clark-Suen-Dunning (E-JC 2000, #R58) gamma(15, 6) = 4.

Verifies:
  1. AST self-audit (no float, complex, Decimal, Fraction, Div, FloorDiv, Pow,
     eval, exec, compile, __import__, decimal, fractions, math, cmath, random).
  2. Construction of G = C_9 + 3 false-twin pairs (15 vertices, 45 edges, 6-regular,
     simple, connected), exact adjacency list, and automorphism sigma (order 9 on C_9, cycling twin pairs).
  3. Exhaustive check over all 15 singletons, 105 pairs, and 455 triples confirming
     no dominating set of size <= 3, plus explicit check that {0, 1, 3, 6} dominates G.
  4. Proof-step checks (|N[w] cap C| = 1 on C_9, Case 0 cosets, Case 2 intersections)
     and exact integer verification of the self-contained upper bounds gamma(15, 6) <= 4
     and gamma(15, 7) <= 3.
"""

import ast
from collections import deque
from pathlib import Path


def ast_self_audit(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    allowed_imports = {"ast", "collections", "pathlib"}
    banned_names = {"float", "complex", "Decimal", "Fraction", "eval", "exec", "compile", "__import__", "pow"}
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
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    raise AssertionError(f"Unlisted import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            mod_root = (node.module or "").split(".")[0]
            if mod_root not in allowed_imports:
                raise AssertionError(f"Unlisted import-from {node.module!r} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names:
                    raise AssertionError(f"Banned imported symbol {alias.name!r} at line {node.lineno}")


def ceil_quot(num: int, den: int) -> int:
    """Exact ceil(num / den) for num >= 0, den > 0 without Div/FloorDiv."""
    q = 0
    while q * den < num:
        q += 1
    return q


def build_graph():
    n = 15
    adj = [0] * n

    def add_edge(u: int, v: int) -> None:
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    for i in range(9):
        add_edge(i, (i + 1) % 9)
    a_cls = (0, 3, 6)
    b_cls = (1, 4, 7)
    c_cls = (2, 5, 8)
    for t in (9, 10):
        for v in a_cls + b_cls:
            add_edge(t, v)
    for t in (11, 12):
        for v in b_cls + c_cls:
            add_edge(t, v)
    for t in (13, 14):
        for v in c_cls + a_cls:
            add_edge(t, v)
    return n, adj, a_cls, b_cls, c_cls


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    n, adj, a_cls, b_cls, c_cls = build_graph()
    full = (1 << n) - 1

    # Suite 1: simple, connected, 6-regular, 45 edges, exact adjacency list, automorphism sigma.
    deg_sum = 0
    for u in range(n):
        assert ((adj[u] >> u) & 1) == 0  # irreflexive
        for v in range(n):
            assert ((adj[u] >> v) & 1) == ((adj[v] >> u) & 1)  # symmetric
        d = adj[u].bit_count()
        assert d == 6
        deg_sum += d
    assert deg_sum == 90  # 2 * 45 edges

    # BFS connectivity from vertex 0.
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in range(n):
            if ((adj[u] >> v) & 1) and v not in seen:
                seen.add(v)
                q.append(v)
    assert len(seen) == n

    expected_adj = {
        0: {1, 8, 9, 10, 13, 14},
        1: {0, 2, 9, 10, 11, 12},
        2: {1, 3, 11, 12, 13, 14},
        3: {2, 4, 9, 10, 13, 14},
        4: {3, 5, 9, 10, 11, 12},
        5: {4, 6, 11, 12, 13, 14},
        6: {5, 7, 9, 10, 13, 14},
        7: {6, 8, 9, 10, 11, 12},
        8: {7, 0, 11, 12, 13, 14},
        9: {0, 1, 3, 4, 6, 7},
        10: {0, 1, 3, 4, 6, 7},
        11: {1, 2, 4, 5, 7, 8},
        12: {1, 2, 4, 5, 7, 8},
        13: {0, 2, 3, 5, 6, 8},
        14: {0, 2, 3, 5, 6, 8},
    }
    for u in range(n):
        nbrs = {v for v in range(n) if (adj[u] >> v) & 1}
        assert nbrs == expected_adj[u], (u, nbrs)

    sigma = {i: (i + 1) % 9 for i in range(9)}
    sigma.update({9: 11, 11: 13, 13: 9, 10: 12, 12: 14, 14: 10})
    assert len(set(sigma.values())) == n
    for u in range(n):
        # sigma has order 9 on C_9 and order 3 on twin pairs (so sigma^3 fixes pairs, sigma^9 = id).
        cur = u
        for _ in range(9):
            cur = sigma[cur]
        assert cur == u
        for v in range(n):
            assert ((adj[u] >> v) & 1) == ((adj[sigma[u]] >> sigma[v]) & 1)
    assert sigma[sigma[sigma[0]]] != 0  # exact order is 9, not a proper divisor
    print("SUITE1_OK n=15 edges=45 reg=6 connected=True sigma_order9=PASS")

    # Suite 2: exhaustive domination check over sizes 1, 2, 3 and witness size 4.
    closed = [adj[u] | (1 << u) for u in range(n)]
    dom1 = 0
    for i in range(n):
        if closed[i] == full:
            dom1 += 1
    dom2 = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (closed[i] | closed[j]) == full:
                dom2 += 1
    dom3 = 0
    for i in range(n):
        ci = closed[i]
        for j in range(i + 1, n):
            cij = ci | closed[j]
            for k in range(j + 1, n):
                if (cij | closed[k]) == full:
                    dom3 += 1
    assert dom1 == 0 and dom2 == 0 and dom3 == 0
    witness = (0, 1, 3, 6)
    cov = 0
    for w in witness:
        cov |= closed[w]
    assert cov == full
    print(f"SUITE2_OK dom1={dom1} dom2={dom2} dom3={dom3} witness_4={witness}")

    # Suite 3: proof-step checks for Cases 0, 1, 2, 3.
    c_mask = (1 << 2) | (1 << 5) | (1 << 8)
    for w in range(9):
        assert (closed[w] & c_mask).bit_count() == 1
    c9_mask = (1 << 9) - 1
    c9_dom3 = []
    for i in range(9):
        for j in range(i + 1, 9):
            for k in range(j + 1, 9):
                if ((closed[i] | closed[j] | closed[k]) & c9_mask) == c9_mask:
                    c9_dom3.append((i, j, k))
    assert set(c9_dom3) == {a_cls, b_cls, c_cls}
    # Check pair intersections of A U B, B U C, C U A.
    ab = set(a_cls) | set(b_cls)
    bc = set(b_cls) | set(c_cls)
    ca = set(c_cls) | set(a_cls)
    assert (bc & ca) == set(c_cls)
    assert (ab & bc & ca) == set()
    print("SUITE3_OK case1_size=1 case0_cosets=3 case2_intersections=PASS")

    # Suite 4: self-contained greedy double-counting upper bounds gamma(15,6)<=4 & gamma(15,7)<=3.
    # For delta = 6: |U1| <= 8, average over 14, then over 13.
    for u1 in range(9):
        c2 = ceil_quot(7 * u1, 14)
        u2 = u1 - c2 if u1 > c2 else 0
        assert u2 <= 4
        c3 = ceil_quot(7 * u2, 13)
        u3 = u2 - c3 if u2 > c3 else 0
        assert u3 <= 1
    # For delta = 7: n*delta = 105 is odd, so some v1 has deg >= 8, giving |U1| <= 6, |U2| <= 2, |U3| = 0.
    for u1 in range(7):
        c2 = ceil_quot(8 * u1, 14)
        u2 = u1 - c2 if u1 > c2 else 0
        assert u2 <= 2
        c3 = ceil_quot(8 * u2, 13)
        u3 = u2 - c3 if u2 > c3 else 0
        assert u3 == 0
    print("SUITE4_OK upper_bound_15_6<=4 upper_bound_15_7<=3")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
