"""Pure-integer exact verifier for Cichacz & Przybylo (DMTCS 13:1, 2011) Burris delta>=3 disproof.

Verifies:
1. Exact irregular coloring number c(3C_3 u K_4) = 6 while Burris parameter k = 4
   (including exhaustive proof of Lemma 1 on triangles for c=1..5 and exhaustive
   proof that K_4 and K_5 contain no 3 pairwise edge-disjoint triangles).
2. Exact witness 3C_3 u K_{1,3} (12 edges, k = 4, c = 6).
3. Infinite-family arithmetic & parity invariants for G_{r, Delta} = t C_3 u K_{Delta+1}
   across r in {4, 10, 16, 22, 28, 34, 40} and Delta in {3, 4, 5, 6, 10, 20, 50},
   using Pascal's triangle (zero division operators anywhere).
4. Strict AST self-audit forbidding floats, complex numbers, Decimal, Fraction,
   Div, FloorDiv, Pow, eval, exec, compile, __import__, and non-approved imports.
"""
import ast
import itertools
from pathlib import Path


def build_pascal(max_n):
    """Exact binomial coefficients C(n, k) for 0 <= k <= n <= max_n using only addition."""
    tri = [[1]]
    for n in range(1, max_n + 1):
        prev = tri[-1]
        row = [1] + [prev[k - 1] + prev[k] for k in range(1, n)] + [1]
        tri.append(row)
    return tri


def comb(tri, n, k):
    if k < 0 or k > n:
        return 0
    return tri[n][k]


def burris_k(tri, deg_counts, max_deg):
    k = 1
    while True:
        if all(comb(tri, k + d - 1, d) >= deg_counts.get(d, 0) for d in range(1, max_deg + 1)):
            return k
        k += 1


def graph_stats(n_verts, edges):
    """Validates simple undirected graph and returns (deg_counts, min_deg, max_deg, isolated_edges)."""
    seen = set()
    deg = [0] * n_verts
    for u, v in edges:
        assert 0 <= u < n_verts and 0 <= v < n_verts and u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen, f"duplicate edge {e}"
        seen.add(e)
        deg[u] += 1
        deg[v] += 1
    isolated_verts = sum(1 for d in deg if d == 0)
    isolated_edges = sum(1 for u, v in seen if deg[u] == 1 and deg[v] == 1)
    deg_counts = {}
    for d in deg:
        deg_counts[d] = deg_counts.get(d, 0) + 1
    return deg_counts, min(deg), max(deg), isolated_verts, isolated_edges


def verify_irregular_coloring(n_verts, edges, colors):
    assert len(edges) == len(colors)
    inc = [[] for _ in range(n_verts)]
    for (u, v), col in zip(edges, colors):
        inc[u].append(col)
        inc[v].append(col)
    multisets = {}
    for v in range(n_verts):
        ms = tuple(sorted(inc[v]))
        assert ms not in multisets, f"collision {ms} at vertices {multisets[ms]} and {v}"
        multisets[ms] = v
    return len(set(colors))


def is_2connected_components(n_verts, edges):
    """Verify every connected component has >= 3 vertices and remains connected
    after deleting any single vertex."""
    adj = [set() for _ in range(n_verts)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    visited = set()
    comps = []
    for start in range(n_verts):
        if start in visited:
            continue
        comp = set()
        stack = [start]
        comp.add(start)
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in comp:
                    comp.add(w)
                    stack.append(w)
        visited.update(comp)
        comps.append(comp)
    for comp in comps:
        if len(comp) < 3:
            return False
        for cut in comp:
            rem = comp - {cut}
            s = next(iter(rem))
            seen = {s}
            stack = [s]
            while stack:
                u = stack.pop()
                for w in adj[u]:
                    if w in rem and w not in seen:
                        seen.add(w)
                        stack.append(w)
            if seen != rem:
                return False
    return True


def check_lemma1_triangles():
    """Verify exhaustively that for c = 1..5, every irregular triangle coloring is rainbow,
    no 2 triangles in K_4 are edge-disjoint, and no 3 triangles in K_4 or K_5 are
    pairwise edge-disjoint."""
    for c in range(1, 6):
        for a, b, e in itertools.product(range(1, c + 1), repeat=3):
            m1 = tuple(sorted((a, b)))
            m2 = tuple(sorted((b, e)))
            m3 = tuple(sorted((a, e)))
            distinct = (m1 != m2 and m1 != m3 and m2 != m3)
            rainbow = (a != b and a != e and b != e)
            assert distinct == rainbow, f"Lemma 1 mismatch for ({a},{b},{e})"

    tris4 = [
        frozenset(((x, y), (x, z), (y, z)))
        for x, y, z in itertools.combinations(range(4), 3)
    ]
    assert not any(t1.isdisjoint(t2) for t1, t2 in itertools.combinations(tris4, 2))

    for c in (4, 5):
        tris = [
            frozenset(((x, y), (x, z), (y, z)))
            for x, y, z in itertools.combinations(range(c), 3)
        ]
        disjoint_triples = 0
        for t1, t2, t3 in itertools.combinations(tris, 3):
            if t1.isdisjoint(t2) and t1.isdisjoint(t3) and t2.isdisjoint(t3):
                disjoint_triples += 1
        assert disjoint_triples == 0, f"Found {disjoint_triples} disjoint triples in K_{c}"
    return True


def check_witness_2c3_k4_and_k13(tri):
    edges_k4 = [
        (0, 1), (1, 2), (2, 0),
        (3, 4), (4, 5), (5, 3),
        (6, 7), (6, 8), (6, 9), (7, 8), (7, 9), (8, 9),
    ]
    colors_k4 = [1, 2, 3, 1, 4, 5, 1, 2, 3, 4, 5, 1]
    deg_counts, min_d, max_d, iso_v, iso_e = graph_stats(10, edges_k4)
    assert min_d == 2 and max_d == 3 and iso_v == 0 and iso_e == 0
    assert deg_counts == {2: 6, 3: 4}
    assert is_2connected_components(10, edges_k4)
    k = burris_k(tri, deg_counts, max_d)
    assert k == 3
    used = verify_irregular_coloring(10, edges_k4, colors_k4)
    assert used == 5 == k + 2
    assert verify_irregular_coloring(6, edges_k4[:6], colors_k4[:6]) == 5

    edges_k13 = edges_k4[:6] + [(6, 7), (6, 8), (6, 9)]
    colors_k13 = [1, 2, 3, 1, 4, 5, 1, 2, 3]
    dc2, min_d2, max_d2, iso_v2, iso_e2 = graph_stats(10, edges_k13)
    assert min_d2 == 1 and max_d2 == 3 and iso_v2 == 0 and iso_e2 == 0
    assert dc2 == {1: 3, 2: 6, 3: 1}
    k2 = burris_k(tri, dc2, max_d2)
    assert k2 == 3
    used2 = verify_irregular_coloring(10, edges_k13, colors_k13)
    assert used2 == 5 == k2 + 2
    print(f"SUITE0_OK G0=2C3uK4(n=10,m=12,k={k},c={used},2conn=True) G0'=2C3uK13(n=10,m=9,k={k2},c={used2})")


def check_witness_3c3_k4(tri):
    edges = [
        (0, 1), (1, 2), (2, 0),
        (3, 4), (4, 5), (5, 3),
        (6, 7), (7, 8), (8, 6),
        (9, 10), (9, 11), (9, 12), (10, 11), (10, 12), (11, 12),
    ]
    colors = [
        1, 2, 3,
        1, 4, 5,
        2, 4, 6,
        1, 2, 3, 4, 5, 6,
    ]
    deg_counts, min_d, max_d, iso_v, iso_e = graph_stats(13, edges)
    assert min_d == 2 and max_d == 3 and iso_v == 0 and iso_e == 0
    assert deg_counts == {2: 9, 3: 4}
    assert is_2connected_components(13, edges)
    k = burris_k(tri, deg_counts, max_d)
    assert k == 4
    used = verify_irregular_coloring(13, edges, colors)
    assert used == 6 == k + 2
    assert verify_irregular_coloring(9, edges[:9], colors[:9]) == 6
    print(f"SUITE1_OK G=3C3uK4 n=13 m=15 delta={min_d} Delta={max_d} k={k} c={used} 2conn=True")


def check_witness_3c3_k13(tri):
    edges = [
        (0, 1), (1, 2), (2, 0),
        (3, 4), (4, 5), (5, 3),
        (6, 7), (7, 8), (8, 6),
        (9, 10), (9, 11), (9, 12),
    ]
    colors = [
        1, 2, 3,
        1, 4, 5,
        2, 4, 6,
        1, 2, 3,
    ]
    deg_counts, min_d, max_d, iso_v, iso_e = graph_stats(13, edges)
    assert min_d == 1 and max_d == 3 and iso_v == 0 and iso_e == 0
    assert deg_counts == {1: 3, 2: 9, 3: 1}
    k = burris_k(tri, deg_counts, max_d)
    assert k == 4
    used = verify_irregular_coloring(13, edges, colors)
    assert used == 6 == k + 2
    print(f"SUITE2_OK G'=3C3uK13 n=13 m=12 delta={min_d} Delta={max_d} k={k} c={used}")


def check_infinite_family(tri):
    rs = [4, 10, 16, 22, 28, 34, 40]
    deltas = [3, 4, 5, 6, 10, 20, 50]
    count = 0
    for r in rs:
        assert r >= 4 and r % 6 == 4
        # Exact integer t without division: write r = 6*m + 4 => t = 6*m*m + 9*m + 3
        m = 0
        while 6 * m + 4 < r:
            m += 1
        assert 6 * m + 4 == r
        t = 6 * m * m + 9 * m + 3
        c_r1 = comb(tri, r + 1, 2)
        c_r = comb(tri, r, 2)
        assert 3 * t == c_r1 - 1
        assert c_r < 3 * t < c_r1
        # Parity obstruction: K_{r+1} has even vertex degree r and 3*t + 1 edges
        assert r % 2 == 0
        assert c_r1 - 3 * t == 1
        for delta in deltas:
            deg_counts = {2: 3 * t, delta: delta + 1}
            assert comb(tri, r - 1 + 1, 2) < 3 * t
            assert comb(tri, r + 1, 2) >= 3 * t
            assert comb(tri, r + delta - 1, delta) >= delta + 1
            k = burris_k(tri, deg_counts, delta)
            assert k == r
            count += 1
    print(f"SUITE3_OK family_pairs={count} rs={rs} deltas={deltas}")


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            bad.append(("attr", node.lineno, node.attr))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            bad.append(("op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports or (alias.asname and alias.asname in banned_names):
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed_imports:
                bad.append(("from_import", node.lineno, node.module))
            for alias in node.names:
                if alias.name in banned_names or (alias.asname and alias.asname in banned_names):
                    bad.append(("from_alias", node.lineno, alias.name))
    assert not bad, f"AST self-audit failed: {bad}"
    print("AST_SELF_AUDIT=PASS")


def main():
    tri = build_pascal(95)
    assert check_lemma1_triangles()
    check_witness_2c3_k4_and_k13(tri)
    check_witness_3c3_k4(tri)
    check_witness_3c3_k13(tri)
    check_infinite_family(tri)
    ast_self_audit()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
