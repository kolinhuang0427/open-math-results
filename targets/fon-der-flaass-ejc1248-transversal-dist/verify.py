"""Exact pure-integer verifier for Fon-Der-Flaass (E-JC 1996, #R24) f(n) <= 2^n - 1 disproof.

Verifies:
  1. AST self-audit (no float, complex, Decimal, Fraction, Div, FloorDiv, Pow,
     eval, exec, compile, __import__, decimal, fractions, math, cmath, random).
  2. Matroid independent-set axioms (I1, I2, I3) on all 2^6 = 64 subsets of U
     in GF(2)^3 and all 2^9 = 512 subsets of the disjoint parallel-copy version.
  3. Exact enumeration of all 24 tuples in V1 x V2 x V3 (12 independent, 12 dependent),
     matching the 12-row adjacency table in COUNTEREXAMPLE.md.
  4. Exact BFS all-pairs distances: 1 connected component of size 12, distance layers
     L0..L9, exact diameter 9, dist(t0, t9) = 9 > 7 = 2^3 - 1, and identical isomorphism
     on the 9-element pairwise-disjoint parallel-copy system.
"""

import ast
from collections import deque
from pathlib import Path


def ast_self_audit(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    allowed_imports = {"ast", "collections", "pathlib"}
    banned_names = {"float", "complex", "Decimal", "Fraction", "eval", "exec", "compile", "__import__"}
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


def gf2_rank(vecs) -> int:
    rows = []
    for v in vecs:
        x = (v[0] << 2) | (v[1] << 1) | v[2]
        for r in rows:
            msb = r.bit_length() - 1
            if (x >> msb) & 1:
                x ^= r
        if x != 0:
            rows.append(x)
            rows.sort(reverse=True)
    return len(rows)


def is_indep_gf2(vecs) -> bool:
    return gf2_rank(vecs) == len(vecs)


def check_matroid_axioms(ground_vecs) -> int:
    m = len(ground_vecs)
    indep_masks = set()
    for mask in range(1 << m):
        sub = [ground_vecs[i] for i in range(m) if (mask >> i) & 1]
        if is_indep_gf2(sub):
            indep_masks.add(mask)
    # I1: empty set independent
    assert 0 in indep_masks
    # I2: hereditary
    for mask in indep_masks:
        for i in range(m):
            if (mask >> i) & 1:
                assert (mask ^ (1 << i)) in indep_masks
    # I3: augmentation
    for a in indep_masks:
        sa = a.bit_count()
        for b in indep_masks:
            if sa < b.bit_count():
                diff = b & ~a
                found = False
                for i in range(m):
                    if (diff >> i) & 1:
                        if (a | (1 << i)) in indep_masks:
                            found = True
                            break
                assert found, (a, b)
    return len(indep_masks)


def det3_mod2(u, v, w) -> int:
    d = (
        u[0] * (v[1] * w[2] - v[2] * w[1])
        - u[1] * (v[0] * w[2] - v[2] * w[0])
        + u[2] * (v[0] * w[1] - v[1] * w[0])
    )
    return d & 1


def bfs_distances(verts, adj, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def max_finite_dist(v1, v2, v3):
    verts = [
        (i, j, k)
        for i, x in enumerate(v1)
        for j, y in enumerate(v2)
        for k, z in enumerate(v3)
        if det3_mod2(x, y, z) == 1
    ]
    adj = {}
    for u in verts:
        adj[u] = [
            v
            for v in verts
            if ((u[0] == v[0]) + (u[1] == v[1]) + (u[2] == v[2])) == 2
        ]
    best = 0
    best_pair = None
    for s in verts:
        dist = bfs_distances(verts, adj, s)
        for t, d in dist.items():
            if d > best:
                best = d
                best_pair = (s, t)
    return verts, adj, best, best_pair


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    pts = {
        "a": (1, 0, 0),
        "b": (1, 1, 0),
        "c": (0, 0, 1),
        "d": (0, 1, 1),
        "e": (1, 0, 1),
        "f": (1, 1, 1),
    }
    ground = [pts[k] for k in ("a", "b", "c", "d", "e", "f")]
    v1_names = ["a", "b"]
    v2_names = ["c", "d", "e"]
    v3_names = ["c", "d", "e", "f"]
    v1 = [pts[k] for k in v1_names]
    v2 = [pts[k] for k in v2_names]
    v3 = [pts[k] for k in v3_names]

    # Suite 1: matroid axioms on U (6 elements) and disjoint parallel-copy U_disj (9 elements).
    ind6 = check_matroid_axioms(ground)
    ground_disj = v1 + v2 + v3
    ind9 = check_matroid_axioms(ground_disj)
    # Rado's condition (1) on all subsets X of {1, 2, 3}.
    sets = [v1, v2, v3]
    for mask in range(1, 8):
        union_vecs = []
        k_sz = 0
        for idx in range(3):
            if (mask >> idx) & 1:
                union_vecs.extend(sets[idx])
                k_sz += 1
        assert gf2_rank(union_vecs) >= k_sz
    print(f"SUITE1_OK indep_U6={ind6} indep_U9_disj={ind9} rado_all_subsets=PASS")

    # Suite 2: exact enumeration of all 24 tuples and verification of 12-row table.
    verts, adj, diam, pair = max_finite_dist(v1, v2, v3)
    assert len(verts) == 12
    assert diam == 9

    dep_repeat = 0
    dep_sum0 = 0
    for i, x in enumerate(v1):
        for j, y in enumerate(v2):
            for k, z in enumerate(v3):
                indep_det = det3_mod2(x, y, z) == 1
                indep_rk = is_indep_gf2([x, y, z])
                assert indep_det == indep_rk
                if not indep_det:
                    if x == y or x == z or y == z:
                        dep_repeat += 1
                    else:
                        assert (x[0] ^ y[0] ^ z[0], x[1] ^ y[1] ^ z[1], x[2] ^ y[2] ^ z[2]) == (0, 0, 0)
                        dep_sum0 += 1
    assert dep_repeat == 6 and dep_sum0 == 6

    expected_table = {
        "t0": (("a", "d", "e"), {"t1"}),
        "t1": (("a", "d", "c"), {"t0", "t2"}),
        "t2": (("b", "d", "c"), {"t1", "t3a", "t3b"}),
        "t3a": (("b", "d", "f"), {"t2", "t4"}),
        "t3b": (("b", "e", "c"), {"t2", "t4"}),
        "t4": (("b", "e", "f"), {"t3a", "t3b", "t5"}),
        "t5": (("a", "e", "f"), {"t4", "t6a", "t6b"}),
        "t6a": (("a", "c", "f"), {"t5", "t7"}),
        "t6b": (("a", "e", "d"), {"t5", "t7"}),
        "t7": (("a", "c", "d"), {"t6a", "t6b", "t8"}),
        "t8": (("b", "c", "d"), {"t7", "t9"}),
        "t9": (("b", "c", "e"), {"t8"}),
    }
    tuple_to_label = {val[0]: lab for lab, val in expected_table.items()}
    assert len(tuple_to_label) == 12
    for u in verts:
        named = (v1_names[u[0]], v2_names[u[1]], v3_names[u[2]])
        assert named in tuple_to_label
        lab = tuple_to_label[named]
        nbr_labels = {
            tuple_to_label[(v1_names[v[0]], v2_names[v[1]], v3_names[v[2]])]
            for v in adj[u]
        }
        assert nbr_labels == expected_table[lab][1], (lab, nbr_labels)
    print(f"SUITE2_OK total_tuples=24 indep=12 dep_repeat={dep_repeat} dep_sum0={dep_sum0} table_rows=12")

    # Suite 3: connectivity, distance layers from t0, and exact bound violation 9 > 7.
    t0 = (v1_names.index("a"), v2_names.index("d"), v3_names.index("e"))
    t9 = (v1_names.index("b"), v2_names.index("c"), v3_names.index("e"))
    dist0 = bfs_distances(verts, adj, t0)
    assert len(dist0) == 12  # single connected component
    layers = {}
    for u, d in dist0.items():
        lab = tuple_to_label[(v1_names[u[0]], v2_names[u[1]], v3_names[u[2]])]
        layers.setdefault(d, set()).add(lab)
    expected_layers = {
        0: {"t0"},
        1: {"t1"},
        2: {"t2"},
        3: {"t3a", "t3b"},
        4: {"t4"},
        5: {"t5"},
        6: {"t6a", "t6b"},
        7: {"t7"},
        8: {"t8"},
        9: {"t9"},
    }
    assert layers == expected_layers
    assert dist0[t9] == 9
    assert pair in ((t0, t9), (t9, t0))
    # Verify no edge skips a layer or stays inside a layer.
    for u in verts:
        for v in adj[u]:
            diff = dist0[u] - dist0[v]
            assert diff == 1 or diff == -1
    # Check 2^3 - 1 = 7 via integer loop (avoid pow operator).
    bound = 1
    for _ in range(3):
        bound = bound * 2
    bound = bound - 1
    assert bound == 7 and dist0[t9] > bound

    # Verify disjoint parallel-copy graph: exact edge-for-edge isomorphism + direct all-pairs BFS.
    d1 = [0, 1]
    d2 = [2, 3, 4]
    d3 = [5, 6, 7, 8]
    phi = {(i, j, k): (d1[i], d2[j], d3[k]) for i in range(2) for j in range(3) for k in range(4)}
    verts_disj = [
        (d1[i], d2[j], d3[k])
        for i, x in enumerate(v1)
        for j, y in enumerate(v2)
        for k, z in enumerate(v3)
        if is_indep_gf2([x, y, z])
    ]
    assert verts_disj == [phi[u] for u in verts]
    assert len(verts_disj) == 12
    adj_disj = {
        u: [v for v in verts_disj if ((u[0] == v[0]) + (u[1] == v[1]) + (u[2] == v[2])) == 2]
        for u in verts_disj
    }
    # Exact edge-for-edge isomorphism under phi.
    for u in verts:
        assert set(adj_disj[phi[u]]) == {phi[v] for v in adj[u]}
    # Direct all-pairs BFS diameter = 9 and single component on verts_disj.
    diam_disj = 0
    for s in verts_disj:
        ds = bfs_distances(verts_disj, adj_disj, s)
        assert len(ds) == 12
        for d in ds.values():
            if d > diam_disj:
                diam_disj = d
    assert diam_disj == 9
    dist0_disj = bfs_distances(verts_disj, adj_disj, phi[t0])
    assert dist0_disj[phi[t9]] == 9
    print(f"SUITE3_OK components=1 size=12 dist_t0_t9={dist0[t9]} diam_disj={diam_disj} dist_disj={dist0_disj[phi[t9]]} bound_2n_minus_1={bound}")

    # Suite 4: verify every single-element deletion from V2 or V3 lowers max dist below 9.
    for r in range(len(v2)):
        _, _, dsub, _ = max_finite_dist(v1, v2[:r] + v2[r + 1 :], v3)
        assert dsub < 9
    for r in range(len(v3)):
        _, _, dsub, _ = max_finite_dist(v1, v2, v3[:r] + v3[r + 1 :])
        assert dsub < 9
    print("SUITE4_OK drop_element_strictly_below_9=PASS")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
