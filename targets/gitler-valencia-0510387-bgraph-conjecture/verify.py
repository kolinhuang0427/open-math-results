"""Zero-float, pure-stdlib verifier for targets/gitler-valencia-0510387-bgraph-conjecture.

Run: .venv/bin/python -B -W error -u targets/gitler-valencia-0510387-bgraph-conjecture/verify.py
"""

import ast
import itertools


def ast_self_audit(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "itertools"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed import-from: {node.module}"
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Disallowed ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Pow):
            raise AssertionError(f"Disallowed ast.Pow at line {node.lineno}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"pow", "float", "complex"}:
                raise AssertionError(f"Disallowed call {node.func.id} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in {"float", "complex"}, f"Disallowed {tname} literal at line {node.lineno}"
        elif isinstance(node, ast.Name) and node.id in {"float", "complex"}:
            raise AssertionError(f"Disallowed name {node.id} at line {node.lineno}")


def adj_from_edges(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < v < n, f"Invalid edge {(u, v)}"
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def edges_from_adj(n: int, adj: list[int]) -> list[tuple[int, int]]:
    return [(i, j) for i in range(n) for j in range(i + 1, n) if (adj[i] >> j) & 1]


def is_connected(n: int, adj: list[int]) -> bool:
    seen = 1
    stack = [0]
    while stack:
        u = stack.pop()
        rem = adj[u] & ~seen
        while rem:
            b = rem & -rem
            seen |= b
            stack.append(b.bit_length() - 1)
            rem ^= b
    return seen == (1 << n) - 1


def is_clique(adj: list[int], verts: tuple[int, ...]) -> bool:
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            if not ((adj[verts[i]] >> verts[j]) & 1):
                return False
    return True


def is_stable(adj: list[int], verts: tuple[int, ...]) -> bool:
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            if (adj[verts[i]] >> verts[j]) & 1:
                return False
    return True


def omega_e_exact(n: int, adj: list[int]) -> int:
    edges = edges_from_adj(n, adj)
    assert edges, "Graph has no edges"
    k = 2
    while True:
        next_k = k + 1
        all_ok = True
        for u, v in edges:
            cn = adj[u] & adj[v]
            cn_list = [x for x in range(n) if (cn >> x) & 1]
            if len(cn_list) < next_k - 2:
                all_ok = False
                break
            found = False
            for sub in itertools.combinations(cn_list, next_k - 2):
                if is_clique(adj, sub):
                    found = True
                    break
            if not found:
                all_ok = False
                break
        if all_ok:
            k = next_k
        else:
            return k


def stable_sets_of_size(n: int, adj: list[int], r: int) -> list[tuple[int, ...]]:
    return [sub for sub in itertools.combinations(range(n), r) if is_stable(adj, sub)]


def suite_theorem_1() -> tuple[list[tuple[int, ...]], list[tuple[int, int]]]:
    print("=== Suite 1: Theorem 1 (11-vertex B-graph G and 4-uniform hypergraph H) ===")
    n = 11
    hyperedges: list[tuple[int, ...]] = [
        (0, 5, 9, 10),
        (1, 3, 6, 8),
        (1, 3, 7, 8),
        (1, 4, 6, 8),
        (2, 3, 6, 10),
        (2, 3, 9, 10),
        (2, 4, 5, 9),
        (2, 5, 9, 10),
    ]
    assert len(set(hyperedges)) == 8
    covered_v = set()
    edge_set: set[tuple[int, int]] = set()
    for e in hyperedges:
        assert len(e) == 4 and len(set(e)) == 4
        assert all(0 <= x < n for x in e)
        covered_v.update(e)
        for p, q in itertools.combinations(sorted(e), 2):
            edge_set.add((p, q))
    assert covered_v == set(range(n)), "Isolated vertex in H"

    listed_edges = [
        (0, 5), (0, 9), (0, 10),
        (1, 3), (1, 4), (1, 6), (1, 7), (1, 8),
        (2, 3), (2, 4), (2, 5), (2, 6), (2, 9), (2, 10),
        (3, 6), (3, 7), (3, 8), (3, 9), (3, 10),
        (4, 5), (4, 6), (4, 8), (4, 9),
        (5, 9), (5, 10),
        (6, 8), (6, 10),
        (7, 8),
        (9, 10),
    ]
    assert sorted(listed_edges) == sorted(edge_set) and len(listed_edges) == 29
    adj = adj_from_edges(n, listed_edges)
    assert all(adj[i] != 0 for i in range(n)), "Isolated vertex in G"
    assert is_connected(n, adj), "G not connected"

    # Check exact omega_e(G) = 4
    oe = omega_e_exact(n, adj)
    assert oe == 4, f"Expected omega_e=4, got {oe}"
    assert adj[0].bit_count() == 3

    # Check 3-clique partition Q1, Q2, T3
    q1, q2, t3 = (0, 5, 9, 10), (1, 3, 7, 8), (2, 4, 6)
    assert is_clique(adj, q1) and is_clique(adj, q2) and is_clique(adj, t3)
    assert set(q1) | set(q2) | set(t3) == set(range(n))
    assert len(q1) + len(q2) + len(t3) == n

    # Check exact alpha(G) = 3 and all 9 maximum stable sets (and zero 4-stable sets)
    ind3 = stable_sets_of_size(n, adj, 3)
    ind4 = stable_sets_of_size(n, adj, 4)
    assert len(ind3) == 9 and len(ind4) == 0
    # Verify exact hypergraph stability equivalence on all 3- and 4-subsets
    for r in (3, 4):
        for sub in itertools.combinations(range(n), r):
            h_stab = all(len(set(sub) & set(e)) <= 1 for e in hyperedges)
            assert h_stab == is_stable(adj, sub)

    # Check explicit 6-triple cover
    cert = [(0, 1, 2), (0, 2, 8), (0, 3, 4), (4, 7, 10), (5, 6, 7), (6, 7, 9)]
    for m in cert:
        assert m in ind3
        assert all(len(set(m) & set(e)) <= 1 for e in hyperedges)
    assert set().union(*cert) == set(range(n))
    assert set().union(*ind3) == set(range(n))

    alpha = 3
    sigma_v = 3
    assert oe * sigma_v == 12 > n
    assert 4 * sigma_v == 12 > n
    print(f"  G: n={n}, |E|=29, connected=True, min_deg={min(a.bit_count() for a in adj)}")
    print(f"  H: n={n}, |E_H|=8, 4-uniform, no isolated vertices, 2-section(H)=G")
    print(f"  omega_e(G)={oe}, alpha={alpha}, sigma_v={sigma_v}, |ind3|=9, |ind4|=0, 6-set cover PASS")
    print(f"  omega_e(G)*sigma_v(G) = r*sigma_v(H) = {oe * sigma_v} > {n} = |V|  [BOTH CONJECTURES REFUTED]")
    return hyperedges, listed_edges


def suite_disjoint_union(hyperedges: list[tuple[int, ...]], base_edges: list[tuple[int, int]]) -> None:
    print("=== Suite 2: Corollary (disjoint unions G^t and H^t for t=2, 3) ===")
    base_n = 11
    for t in (2, 3):
        n = base_n * t
        edges: list[tuple[int, int]] = []
        hedges: list[tuple[int, ...]] = []
        for c in range(t):
            off = base_n * c
            for u, v in base_edges:
                edges.append((u + off, v + off))
            for e in hyperedges:
                hedges.append(tuple(x + off for x in e))
        adj = adj_from_edges(n, edges)
        assert all(adj[i] != 0 for i in range(n))
        assert omega_e_exact(n, adj) == 4
        # Verify 3t-clique partition and explicit cover of all 11t vertices by 3t-stable sets
        cert_base = [(0, 1, 2), (0, 2, 8), (0, 3, 4), (4, 7, 10), (5, 6, 7), (6, 7, 9)]
        covered = set()
        for c in range(t):
            for m_local in cert_base:
                full_m: list[int] = []
                for c2 in range(t):
                    off2 = base_n * c2
                    chosen = m_local if c2 == c else cert_base[0]
                    full_m.extend(x + off2 for x in chosen)
                assert len(full_m) == 3 * t
                assert is_stable(adj, tuple(full_m))
                assert all(len(set(full_m) & set(e)) <= 1 for e in hedges)
                covered.update(full_m)
        assert covered == set(range(n))
        # Exact 3t-clique partition proof that alpha <= 3t
        cliques = []
        for c in range(t):
            off = base_n * c
            cliques.extend([
                (0 + off, 5 + off, 9 + off, 10 + off),
                (1 + off, 3 + off, 7 + off, 8 + off),
                (2 + off, 4 + off, 6 + off),
            ])
        assert len(cliques) == 3 * t
        for cl in cliques:
            assert is_clique(adj, cl)
        assert sum(len(cl) for cl in cliques) == n
        assert set().union(*cliques) == set(range(n))
        assert 4 * (3 * t) > n
        print(f"  t={t}: n={n}, omega_e=r=4, alpha=sigma_v={3 * t}, 4*sigma_v={12 * t} > {n} (gap={t})")


def suite_remark_g9() -> None:
    print("=== Suite 3: Remark (9-vertex connected B-graph G_9 failing 'Furthermore' on 8/8 max stable sets) ===")
    n = 9
    edges = [
        (0, 3), (0, 4), (0, 8),
        (1, 4), (1, 5), (1, 7), (1, 8),
        (2, 5), (2, 6),
        (3, 6), (3, 7), (3, 8),
        (4, 8),
        (5, 6), (5, 7), (5, 8),
        (6, 7), (6, 8),
    ]
    adj = adj_from_edges(n, edges)
    assert all(adj[i] != 0 for i in range(n))
    assert is_connected(n, adj)
    oe = omega_e_exact(n, adj)
    assert oe == 3
    ind3 = stable_sets_of_size(n, adj, 3)
    ind4 = stable_sets_of_size(n, adj, 4)
    assert len(ind3) == 8 and len(ind4) == 0
    assert set().union(*ind3) == set(range(n))

    for m in ind3:
        rest = [x for x in range(n) if x not in m]
        found_cover = False
        for p0 in itertools.combinations(rest, 2):
            if not is_clique(adj, (m[0], p0[0], p0[1])):
                continue
            rem1 = [x for x in rest if x not in p0]
            for p1 in itertools.combinations(rem1, 2):
                if not is_clique(adj, (m[1], p1[0], p1[1])):
                    continue
                p2 = tuple(x for x in rem1 if x not in p1)
                if is_clique(adj, (m[2], p2[0], p2[1])):
                    found_cover = True
                    break
            if found_cover:
                break
        assert not found_cover, f"Unexpected triangle cover for {m}"
    print(f"  G_9: n={n}, |E|=18, omega_e=alpha=sigma_v=3, 8/8 max stable sets fail disjoint K_3 cover")


def suite_controls() -> None:
    print("=== Suite 4: Positive controls (K_4 and K_4 disjoint union K_4) ===")
    adj1 = adj_from_edges(4, list(itertools.combinations(range(4), 2)))
    assert omega_e_exact(4, adj1) == 4
    assert len(stable_sets_of_size(4, adj1, 1)) == 4 and len(stable_sets_of_size(4, adj1, 2)) == 0
    edges2 = list(itertools.combinations(range(4), 2)) + list(itertools.combinations(range(4, 8), 2))
    adj2 = adj_from_edges(8, edges2)
    assert omega_e_exact(8, adj2) == 4
    ind2 = stable_sets_of_size(8, adj2, 2)
    assert len(ind2) == 16 and len(stable_sets_of_size(8, adj2, 3)) == 0
    assert set().union(*ind2) == set(range(8))
    print("  K_4: 4*1=4<=4; K_4 + K_4: 4*2=8<=8 [PASS]")


def main() -> None:
    ast_self_audit(__file__)
    print("AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow)")
    hyperedges, base_edges = suite_theorem_1()
    suite_disjoint_union(hyperedges, base_edges)
    suite_remark_g9()
    suite_controls()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
