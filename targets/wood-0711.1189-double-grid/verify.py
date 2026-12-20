"""Independent exact verifier for targets/wood-0711.1189-double-grid.

Pure stdlib, zero float, zero complex, zero ast.Div, zero ast.Pow / pow.
Checks K_6 minor in P_4 x P_3 x P_2, K_7 minor in P_4 x P_4 x P_2,
K_7 minor in P_5 x P_4 x P_2, K_6 minor in P_5 x P_3 x P_2,
Wood's K_{m+2} baseline construction, and AST hygiene.
"""

import ast
import pathlib
import sys


def ast_self_audit(path: str) -> None:
    src = pathlib.Path(path).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad.append(f"ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Pow):
            bad.append(f"ast.Pow at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append(f"float/complex literal at line {node.lineno}")
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("pow", "float", "complex"):
                bad.append(f"call {fn.id} at line {node.lineno}")
            elif isinstance(fn, ast.Attribute) and fn.attr == "pow":
                bad.append(f"attr .pow at line {node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "pathlib", "sys"):
                    bad.append(f"unexpected import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            bad.append(f"unexpected from-import at line {node.lineno}")
    assert not bad, "AST audit failed: " + "; ".join(bad)


def l1_dist(u, v) -> int:
    return abs(u[0] - v[0]) + abs(u[1] - v[1]) + abs(u[2] - v[2])


def check_witness(name: str, n: int, m: int, k: int, layers, explicit_paths=None, explicit_edges=None) -> None:
    assert n >= m >= 2, f"{name}: must satisfy n >= m >= 2"
    assert k > m + 2, f"{name}: expected k > m + 2, got k={k}, m={m}"
    assert len(layers) == 2, f"{name}: must have 2 layers"
    branch = [[] for _ in range(k)]
    seen_verts = set()
    for z in range(2):
        assert len(layers[z]) == m, f"{name}: layer {z} must have {m} rows"
        for y in range(m):
            assert len(layers[z][y]) == n, f"{name}: layer {z} row {y} must have {n} cols"
            for x in range(n):
                c = layers[z][y][x]
                v = (x, y, z)
                assert v not in seen_verts
                seen_verts.add(v)
                if c == -1:
                    continue
                assert isinstance(c, int) and 0 <= c < k, f"{name}: bad label {c} at {v}"
                branch[c].append(v)

    assert len(seen_verts) == 2 * n * m
    # Verify nonemptiness and disjointness
    union = set()
    for c in range(k):
        assert len(branch[c]) > 0, f"{name}: empty branch set {c}"
        for v in branch[c]:
            assert v not in union, f"{name}: duplicate vertex {v}"
            union.add(v)

    # Verify BFS connectivity inside induced subgraph of P_n x P_m x P_2
    for c in range(k):
        bset = set(branch[c])
        start = branch[c][0]
        visited = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            x, y, z = u
            for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                w = (x + dx, y + dy, z + dz)
                if w in bset and w not in visited:
                    visited.add(w)
                    stack.append(w)
        assert len(visited) == len(bset), f"{name}: branch set {c} is disconnected"

    # Optional: verify explicit path orderings quoted in PROOF.md
    if explicit_paths is not None:
        assert len(explicit_paths) == k
        for c in range(k):
            pth = explicit_paths[c]
            assert len(pth) == len(branch[c]), f"{name}: path length mismatch for B_{c}"
            assert set(pth) == set(branch[c]), f"{name}: path vertices mismatch for B_{c}"
            for idx in range(len(pth) - 1):
                assert l1_dist(pth[idx], pth[idx + 1]) == 1, f"{name}: non-edge in path B_{c}"

    # Verify all k*(k-1)//2 pairwise adjacencies
    edge_pairs = 0
    for i in range(k):
        si = set(branch[i])
        for j in range(i + 1, k):
            sj = set(branch[j])
            found = False
            for u in si:
                x, y, z = u
                for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                    if (x + dx, y + dy, z + dz) in sj:
                        found = True
                        break
                if found:
                    break
            assert found, f"{name}: missing edge between B_{i} and B_{j}"
            edge_pairs += 1
    expected_pairs = (k * (k - 1)) // 2
    assert edge_pairs == expected_pairs

    # Optional: verify explicit edge table quoted in PROOF.md
    if explicit_edges is not None:
        assert len(explicit_edges) == expected_pairs
        seen_pairs = set()
        for i, j, u, v in explicit_edges:
            assert 0 <= i < j < k
            assert (i, j) not in seen_pairs
            seen_pairs.add((i, j))
            assert u in set(branch[i]), f"{name}: {u} not in B_{i}"
            assert v in set(branch[j]), f"{name}: {v} not in B_{j}"
            assert l1_dist(u, v) == 1, f"{name}: ({u}, {v}) not adjacent"

    print(f"[PASS] {name}: K_{k}-minor in P_{n} x P_{m} x P_2 ({k} > {m + 2} = m+2), "
          f"sizes={[len(b) for b in branch]}, used={len(union)}/{2 * n * m}, edges={edge_pairs}/{expected_pairs}")


def check_wood_lower_bound(m: int) -> None:
    # Sanity check Wood's K_{m+2} construction in P_m x P_m x P_2:
    # C_0, C_1 on z=0; R_0, R_1 on z=1; (R_i U C_i) for i=2..m-1.
    # For vertices in both R_i and C_i (i >= 2), assign to B_i; for (x, y, z) in C_x (x<2) or R_y (y<2)...
    # Wood's exact branch sets are disjoint by restricting C_i to {(i,y,0): y in [m]} and R_j to {(x,j,1): x in [m]}.
    n = m
    branch = [[] for _ in range(m + 2)]
    # 0=C_0, 1=C_1, 2=R_0, 3=R_1, 4..m+1 = C_i U R_i for i=2..m-1
    for y in range(m):
        branch[0].append((0, y, 0))
        branch[1].append((1, y, 0))
    for x in range(m):
        branch[2].append((x, 0, 1))
        branch[3].append((x, 1, 1))
    for i in range(2, m):
        b = branch[i + 2]
        for y in range(m):
            b.append((i, y, 0))
        for x in range(m):
            b.append((x, i, 1))
    k = m + 2
    seen = set()
    for c in range(k):
        assert branch[c]
        for v in branch[c]:
            assert v not in seen
            seen.add(v)
        bset = set(branch[c])
        st = [branch[c][0]]
        vis = {st[0]}
        while st:
            x, y, z = st.pop()
            for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                w = (x + dx, y + dy, z + dz)
                if w in bset and w not in vis:
                    vis.add(w)
                    st.append(w)
        assert len(vis) == len(bset)
    pairs = 0
    for i in range(k):
        si = set(branch[i])
        for j in range(i + 1, k):
            sj = set(branch[j])
            assert any(
                (u[0] + dx, u[1] + dy, u[2] + dz) in sj
                for u in si
                for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
            ), f"Wood baseline m={m}: missing ({i},{j})"
            pairs += 1
    assert pairs == (k * (k - 1)) // 2
    print(f"[PASS] Wood baseline P_{m} x P_{m} x P_2: K_{k}-minor verified ({pairs} edges)")


def main() -> None:
    ast_self_audit(__file__)
    print("[PASS] AST self-audit spotless (zero float/complex/Div/Pow/pow/external imports)")

    # Theorem 1: K_7 in square double-grid P_4 x P_4 x P_2
    layers_44 = [
        [
            [0, 0, 0, 5],
            [0, 1, 5, 5],
            [0, 0, 2, 3],
            [3, 3, 3, 3],
        ],
        [
            [4, 4, 4, 4],
            [3, 1, 2, 6],
            [3, 6, 2, 6],
            [3, 6, 6, 6],
        ],
    ]
    paths_44 = [
        [(2, 0, 0), (1, 0, 0), (0, 0, 0), (0, 1, 0), (0, 2, 0), (1, 2, 0)],
        [(1, 1, 0), (1, 1, 1)],
        [(2, 2, 0), (2, 2, 1), (2, 1, 1)],
        [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 3, 0), (1, 3, 0), (2, 3, 0), (3, 3, 0), (3, 2, 0)],
        [(0, 0, 1), (1, 0, 1), (2, 0, 1), (3, 0, 1)],
        [(3, 0, 0), (3, 1, 0), (2, 1, 0)],
        [(1, 2, 1), (1, 3, 1), (2, 3, 1), (3, 3, 1), (3, 2, 1), (3, 1, 1)],
    ]
    edges_44 = [
        (0, 1, (0, 1, 0), (1, 1, 0)),
        (0, 2, (1, 2, 0), (2, 2, 0)),
        (0, 3, (0, 1, 0), (0, 1, 1)),
        (0, 4, (0, 0, 0), (0, 0, 1)),
        (0, 5, (2, 0, 0), (3, 0, 0)),
        (0, 6, (1, 2, 0), (1, 2, 1)),
        (1, 2, (1, 1, 1), (2, 1, 1)),
        (1, 3, (1, 1, 1), (0, 1, 1)),
        (1, 4, (1, 1, 1), (1, 0, 1)),
        (1, 5, (1, 1, 0), (2, 1, 0)),
        (1, 6, (1, 1, 1), (1, 2, 1)),
        (2, 3, (2, 2, 0), (3, 2, 0)),
        (2, 4, (2, 1, 1), (2, 0, 1)),
        (2, 5, (2, 1, 1), (2, 1, 0)),
        (2, 6, (2, 1, 1), (3, 1, 1)),
        (3, 4, (0, 1, 1), (0, 0, 1)),
        (3, 5, (3, 2, 0), (3, 1, 0)),
        (3, 6, (0, 2, 1), (1, 2, 1)),
        (4, 5, (3, 0, 1), (3, 0, 0)),
        (4, 6, (3, 0, 1), (3, 1, 1)),
        (5, 6, (3, 1, 0), (3, 1, 1)),
    ]
    check_witness("Theorem 1 (square)", 4, 4, 7, layers_44, paths_44, edges_44)

    # Theorem 2: K_6 in minimal rectangular double-grid P_4 x P_3 x P_2
    layers_43 = [
        [
            [0, 3, 3, 5],
            [0, 1, 3, 5],
            [0, 2, 2, 5],
        ],
        [
            [5, 5, 5, 5],
            [-1, 1, 3, 3],
            [0, 4, 4, 4],
        ],
    ]
    paths_43 = [
        [(0, 0, 0), (0, 1, 0), (0, 2, 0), (0, 2, 1)],
        [(1, 1, 0), (1, 1, 1)],
        [(1, 2, 0), (2, 2, 0)],
        [(1, 0, 0), (2, 0, 0), (2, 1, 0), (2, 1, 1), (3, 1, 1)],
        [(1, 2, 1), (2, 2, 1), (3, 2, 1)],
        [(0, 0, 1), (1, 0, 1), (2, 0, 1), (3, 0, 1), (3, 0, 0), (3, 1, 0), (3, 2, 0)],
    ]
    edges_43 = [
        (0, 1, (0, 1, 0), (1, 1, 0)),
        (0, 2, (0, 2, 0), (1, 2, 0)),
        (0, 3, (0, 0, 0), (1, 0, 0)),
        (0, 4, (0, 2, 1), (1, 2, 1)),
        (0, 5, (0, 0, 0), (0, 0, 1)),
        (1, 2, (1, 1, 0), (1, 2, 0)),
        (1, 3, (1, 1, 0), (2, 1, 0)),
        (1, 4, (1, 1, 1), (1, 2, 1)),
        (1, 5, (1, 1, 1), (1, 0, 1)),
        (2, 3, (2, 2, 0), (2, 1, 0)),
        (2, 4, (1, 2, 0), (1, 2, 1)),
        (2, 5, (2, 2, 0), (3, 2, 0)),
        (3, 4, (2, 1, 1), (2, 2, 1)),
        (3, 5, (1, 0, 0), (1, 0, 1)),
        (4, 5, (3, 2, 1), (3, 2, 0)),
    ]
    check_witness("Theorem 2 (minimal)", 4, 3, 6, layers_43, paths_43, edges_43)

    # Remark: independent K_7 in P_5 x P_4 x P_2 and K_6 in P_5 x P_3 x P_2
    layers_54 = [
        [
            [0, 5, 5, 5, 5],
            [0, 1, 5, 3, 5],
            [0, 3, 2, 3, 5],
            [0, 3, 3, 3, 3],
        ],
        [
            [4, 4, 4, 4, 4],
            [4, 1, 1, 6, 4],
            [4, 4, 2, 6, 5],
            [0, 0, 0, 6, 6],
        ],
    ]
    check_witness("Remark (5x4x2)", 5, 4, 7, layers_54)

    layers_53 = [
        [
            [0, 3, 3, 3, 2],
            [0, 1, 3, 3, 2],
            [0, 2, 2, 2, 2],
        ],
        [
            [0, 5, 5, 5, 5],
            [-1, 1, 1, 3, 4],
            [0, 0, 4, 4, 4],
        ],
    ]
    check_witness("Remark (5x3x2)", 5, 3, 6, layers_53)

    # Wood's baseline construction for m=2,3,4
    for m in (2, 3, 4):
        check_wood_lower_bound(m)

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.exit(main())
