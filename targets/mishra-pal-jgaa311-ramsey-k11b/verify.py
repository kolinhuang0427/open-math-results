#!/usr/bin/env python3
"""Finite-check sanity verifier for Mishra & Pal (JGAA 2013, §4, p. 685) Conjecture 1:
R'(1,1,b) >= 2b for all integers b >= 3.

Scope: finite pure-integer sanity checks only (zero floats, zero true-divisions,
zero forbidden imports). Checks the paper's b=3 and b=4 examples, the explicit
simple 2-(6,3,2) design showing R'(1,1,3) = 7, the b=2 boundary, the inductive
circulant+matching construction for b=3..30 (with exhaustive K_{1,1,b} triple
enumeration for b<=7 and handshaking-parity checks for even b=4..30), Case-2
cyclic-gap disjointness for even b=4..200, and the arithmetic divisibility
conditions for the Dehon (1983) design-theory context remark for b=3..200.
The proof for all integers b >= 3 is the analytical proof in PROOF.md.
"""
from __future__ import annotations

import ast
import itertools
import pathlib


FORBIDDEN_IMPORTS = {"numpy", "scipy", "sympy", "math", "random", "fractions", "decimal"}
FORBIDDEN_NAMES = {"float", "complex", "eval", "exec", "compile", "__import__"}
FORBIDDEN_ATTRS = {"truediv", "from_float"}


def ast_self_audit(path: pathlib.Path) -> str:
    """Confirm zero floats, zero complex literals, zero true-division, and safe imports."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    imports: list[str] = []
    binops: set[str] = set()
    augops: set[str] = set()
    unops: set[str] = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts += 1
            elif tname == "complex":
                cconsts += 1
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if isinstance(node.op, ast.Div):
                raise AssertionError(f"true division '/' found at line {node.lineno}")
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            if isinstance(node.op, ast.Div):
                raise AssertionError(f"true division '/=' found at line {node.lineno}")
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    raise AssertionError(f"forbidden import {alias.name!r} at line {node.lineno}")
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            root = mod.split(".")[0]
            if root in FORBIDDEN_IMPORTS:
                raise AssertionError(f"forbidden import from {mod!r} at line {node.lineno}")
            imports.append(mod)
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                bad_names += 1
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS:
                bad_attrs += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
    assert fconsts == 0 and cconsts == 0
    assert bad_names == 0 and bad_attrs == 0 and open_calls == 0
    assert "Div" not in binops and "Div" not in augops
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(set(imports))} "
        f"binops={sorted(binops)} augops={sorted(augops)} unops={sorted(unops)} "
        f"fconsts={fconsts} cconsts={cconsts} open_calls={open_calls} "
        f"bad_names={bad_names} bad_attrs={bad_attrs} nodes={nodes}"
    )


def codegrees(n: int, edges: set[tuple[int, int, int]]) -> dict[tuple[int, int], int]:
    cd: dict[tuple[int, int], int] = {(u, v): 0 for u in range(n) for v in range(u + 1, n)}
    for a, b, c in edges:
        assert 0 <= a < b < c < n
        cd[(a, b)] += 1
        cd[(a, c)] += 1
        cd[(b, c)] += 1
    return cd


def verify_hypergraph(n: int, edges: set[tuple[int, int, int]], b: int) -> None:
    assert n == 2 * b - 1
    for e in edges:
        assert len(e) == 3 and e[0] < e[1] < e[2] and 0 <= e[0] and e[2] < n
    cd = codegrees(n, edges)
    assert len(cd) == n * (n - 1) // 2
    for pair, deg in cd.items():
        comp_deg = (n - 2) - deg
        assert deg in (b - 2, b - 1), f"b={b} pair={pair} deg={deg}"
        assert comp_deg in (b - 2, b - 1), f"b={b} pair={pair} comp_deg={comp_deg}"
        assert deg < b and comp_deg < b
    assert sum(cd.values()) == 3 * len(edges)


def base_g3() -> set[tuple[int, int, int]]:
    return {tuple(sorted((i, (i + 1) % 5, (i + 2) % 5))) for i in range(5)}


def complement_edges(n: int, edges: set[tuple[int, int, int]]) -> set[tuple[int, int, int]]:
    return set(itertools.combinations(range(n), 3)) - edges


def extend_step(b: int, edges_b: set[tuple[int, int, int]]) -> set[tuple[int, int, int]]:
    """Construct G_{b+1} on 2b+1 vertices from G_b on 2b-1 vertices."""
    n = 2 * b - 1
    x, y = n, n + 1
    cd = codegrees(n, edges_b)
    if b % 2 == 1:
        k = (b - 1) // 2
        assert 1 <= k and 2 * k == b - 1 < n
        h_edges: set[tuple[int, int]] = set()
        for u in range(n):
            for j in range(1, k + 1):
                a, c = u, (u + j) % n
                if a > c:
                    a, c = c, a
                h_edges.add((a, c))
        deg_h = [0] * n
        for a, c in h_edges:
            deg_h[a] += 1
            deg_h[c] += 1
        assert all(d == b - 1 for d in deg_h)
        s_set = set(range(b - 1))
        assert len(s_set) == b - 1
        new_edges = set(edges_b)
        for u in range(n):
            for v in range(u + 1, n):
                if (u, v) in h_edges:
                    new_edges.add((u, v, x))
                else:
                    new_edges.add((u, v, y))
        for u in s_set:
            new_edges.add((u, x, y))
        return new_edges
    else:
        assert b >= 4
        target_pair = next((p for p, d in cd.items() if d == b - 1), None)
        if target_pair is None:
            edges_b = complement_edges(n, edges_b)
            cd = codegrees(n, edges_b)
            target_pair = next((p for p, d in cd.items() if d == b - 1), None)
        assert target_pair is not None
        w2_orig, w1_orig = target_pair
        others = [v for v in range(n) if v not in (w2_orig, w1_orig)]
        new_labels = [v for v in range(n) if v not in (0, b - 1)]
        phi = {w2_orig: 0, w1_orig: b - 1}
        for old_v, new_v in zip(others, new_labels):
            phi[old_v] = new_v
        assert len(set(phi.values())) == n and set(phi.keys()) == set(range(n))
        relabeled = {tuple(sorted((phi[a], phi[c], phi[d]))) for a, c, d in edges_b}
        cd_rel = codegrees(n, relabeled)
        assert cd_rel[(0, b - 1)] == b - 1

        m = (b - 2) // 2
        assert 1 <= m and 2 * m == b - 2 < n
        c_edges: set[tuple[int, int]] = set()
        for u in range(n):
            for j in range(1, m + 1):
                a, c = u, (u + j) % n
                if a > c:
                    a, c = c, a
                c_edges.add((a, c))
        matching: set[tuple[int, int]] = {(i, i + b - 1) for i in range(1, b)}
        assert len(matching) == b - 1
        assert c_edges.isdisjoint(matching)
        assert (0, b - 1) not in c_edges and (0, b - 1) not in matching
        covered: set[int] = set()
        for a, c in matching:
            assert a not in covered and c not in covered
            covered.add(a)
            covered.add(c)
        assert covered == set(range(1, n))

        h_edges = c_edges | matching
        deg_h = [0] * n
        for a, c in h_edges:
            deg_h[a] += 1
            deg_h[c] += 1
        assert deg_h[0] == b - 2
        assert all(deg_h[u] == b - 1 for u in range(1, n))

        s_set = set(range(b - 2)) | {b - 1}
        assert len(s_set) == b - 1 and 0 in s_set and (b - 1) in s_set

        new_edges = set(relabeled)
        for u in range(n):
            for v in range(u + 1, n):
                if (u, v) == (0, b - 1):
                    continue
                if (u, v) in h_edges:
                    new_edges.add((u, v, x))
                else:
                    new_edges.add((u, v, y))
        for u in s_set:
            new_edges.add((u, x, y))
        return new_edges


def verify_paper_examples() -> None:
    # Mishra-Pal Fig. 3 (b=3, n=5)
    e3 = {(1, 2, 3), (1, 2, 4), (1, 3, 5), (2, 4, 5), (3, 4, 5)}
    e3_0 = {(a - 1, c - 1, d - 1) for a, c, d in e3}
    verify_hypergraph(5, e3_0, 3)
    # Mishra-Pal E for R'(1,1,4) > 6 (n=6, max codegree <= 3 in G and G')
    e4 = {
        (1, 2, 4), (1, 3, 5), (1, 3, 6), (1, 4, 5), (1, 4, 6),
        (1, 5, 6), (2, 3, 4), (2, 3, 5), (2, 3, 6), (2, 4, 5),
    }
    e4_0 = {(a - 1, c - 1, d - 1) for a, c, d in e4}
    cd4 = codegrees(6, e4_0)
    assert all(d <= 3 and 4 - d <= 3 for d in cd4.values())
    # Explicit simple 2-(6,3,2) design showing R'(1,1,3) = 7 (with Theorem 8)
    des: set[tuple[int, int, int]] = set()
    for i in range(5):
        des.add(tuple(sorted((i, (i + 1) % 5, 5))))
        des.add(tuple(sorted((i, (i + 1) % 5, (i + 3) % 5))))
    assert len(des) == 10
    assert set(codegrees(6, des).values()) == {2}
    assert set(codegrees(6, complement_edges(6, des)).values()) == {2}


def verify_exhaustive_k11b_free(n: int, edges: set[tuple[int, int, int]], b: int) -> None:
    verts = list(range(n))
    comp = complement_edges(n, edges)
    for u, v in itertools.combinations(verts, 2):
        rem = [w for w in verts if w != u and w != v]
        for c_set in itertools.combinations(rem, b):
            triples = [tuple(sorted((u, v, w))) for w in c_set]
            assert not all(t in edges for t in triples), f"K_{{1,1,{b}}} in G"
            assert not all(t in comp for t in triples), f"K_{{1,1,{b}}} in G'"


def dehon_conditions(v: int, lam: int) -> bool:
    return (
        1 <= lam <= v - 2
        and (lam * (v - 1)) % 2 == 0
        and (lam * v * (v - 1)) % 6 == 0
    )


def main() -> None:
    audit_line = ast_self_audit(pathlib.Path(__file__))
    print(audit_line)
    verify_paper_examples()
    print("PAPER_EXAMPLES_OK b=3_fig3 b=4_n6 exact_R113_eq_7")

    verify_hypergraph(3, set(), 2)
    verify_exhaustive_k11b_free(3, set(), 2)

    g = base_g3()
    max_b = 30
    exhaustive_max_b = 7
    even_parity_checks = 0
    for b in range(3, max_b + 1):
        n = 2 * b - 1
        verify_hypergraph(n, g, b)
        if b <= exhaustive_max_b:
            verify_exhaustive_k11b_free(n, g, b)
        if b % 2 == 0:
            assert ((2 * b - 1) * (b - 1)) % 2 == 1
            even_parity_checks += 1
        if b < max_b:
            g = extend_step(b, g)

    print(f"INDUCTION_VERIFIED b=3..{max_b} (exhaustive_K11b_b<=7, even_parity_checks={even_parity_checks})")

    for b in range(4, 202, 2):
        n = 2 * b - 1
        m = (b - 2) // 2
        forbidden = set(range(1, m + 1)) | {n - j for j in range(1, m + 1)}
        assert len(forbidden) == 2 * m and 0 not in forbidden
        assert (b - 1) not in forbidden and (n - (b - 1)) not in forbidden
        assert 2 <= b - 1 <= n
    print("CASE2_GAP_DISJOINTNESS_VERIFIED even_b=4..200")

    for b in range(3, 201):
        assert dehon_conditions(2 * b - 1, b - 1) == (b % 3 in (1, 2))
        assert dehon_conditions(2 * b, b - 1) == (b % 2 == 1)
        if b % 6 == 0:
            assert dehon_conditions(2 * b - 2, b - 2)
    print("DEHON_DIVISIBILITY_CHECKED b=3..200 ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
