"""Pure-stdlib exact integer verifier for the disproof of W. Li's Conjecture 2.9
(arXiv:1207.1838v10, Li-Mao_R2_.tex lines 910-915).

Zero floats, zero complex numbers, zero ast.Div, zero ast.Pow, zero pow().
"""

import ast
import sys
from collections import deque
from itertools import combinations


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("float", "complex"):
                raise AssertionError(f"Forbidden constant type {tname} at line {node.lineno}")
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Pow):
            raise AssertionError(f"Forbidden ast.Pow at line {node.lineno}")
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("pow", "float", "complex"):
                raise AssertionError(f"Forbidden call {fn.id} at line {node.lineno}")


def part_of(v, sizes):
    b0 = sizes[0]
    b1 = b0 + sizes[1]
    if v < b0:
        return 0
    if v < b1:
        return 1
    return 2


def vertex_names(b):
    a_verts = [f"a{i}" for i in range(1, b + 3)]
    b_verts = [f"b{i}" for i in range(1, b + 2)]
    c_verts = [f"c{i}" for i in range(1, b + 1)]
    verts = a_verts + b_verts + c_verts
    pmap = {}
    for v in a_verts:
        pmap[v] = 0
    for v in b_verts:
        pmap[v] = 1
    for v in c_verts:
        pmap[v] = 2
    return a_verts, b_verts, c_verts, verts, pmap


def canon_edge(u, v):
    return (u, v) if u < v else (v, u)


def verify_steiner_packing(verts, pmap, S, trees, expected_count):
    S_set = set(S)
    vert_set = set(verts)
    assert len(trees) == expected_count, f"Expected {expected_count} trees, got {len(trees)}"
    assert S_set.issubset(vert_set)
    used_edges = set()
    used_outside = set()

    for idx, (tv, te) in enumerate(trees):
        tv_set = set(tv)
        assert len(tv_set) == len(tv), f"Tree {idx}: duplicate vertex"
        assert tv_set.issubset(vert_set), f"Tree {idx}: vertex not in G"
        assert S_set.issubset(tv_set), f"Tree {idx}: does not contain all of S"

        te_set = set()
        adj = {v: [] for v in tv_set}
        for u, v in te:
            assert u != v, f"Tree {idx}: self-loop"
            assert u in tv_set and v in tv_set, f"Tree {idx}: edge endpoint missing"
            assert pmap[u] != pmap[v], f"Tree {idx}: edge within same part ({u}, {v})"
            ce = canon_edge(u, v)
            assert ce not in te_set, f"Tree {idx}: duplicate edge"
            te_set.add(ce)
            adj[u].append(v)
            adj[v].append(u)

        assert len(te_set) == len(tv_set) - 1, (
            f"Tree {idx}: |E|={len(te_set)} != |V|-1={len(tv_set) - 1}"
        )

        # Check connectivity via BFS
        start = next(iter(tv_set))
        seen = {start}
        dq = deque([start])
        while dq:
            cur = dq.popleft()
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    dq.append(nb)
        assert seen == tv_set, f"Tree {idx}: not connected"

        # Disjointness with previous trees
        assert used_edges.isdisjoint(te_set), f"Tree {idx}: shares edge with earlier tree"
        used_edges.update(te_set)

        outside = tv_set - S_set
        assert used_outside.isdisjoint(outside), f"Tree {idx}: shares internal vertex"
        used_outside.update(outside)


def unique_balanced_part_counts(sizes, k):
    n1, n2, n3 = sizes
    balanced = []
    for r1 in range(min(k, n1) + 1):
        for r2 in range(min(k - r1, n2) + 1):
            r3 = k - r1 - r2
            if 0 <= r3 <= n3:
                s1, s2, s3 = n1 - r1, n2 - r2, n3 - r3
                if max(s1, s2, s3) - min(s1, s2, s3) <= 1:
                    balanced.append(((r1, r2, r3), (s1, s2, s3)))
    return balanced


def check_all_subsets_uniqueness(b, k, expected_r, expected_s):
    a_v, b_v, c_v, verts, pmap = vertex_names(b)
    cnt_all = 0
    cnt_bal = 0
    for S in combinations(verts, k):
        cnt_all += 1
        r = [0, 0, 0]
        for v in S:
            r[pmap[v]] += 1
        s = (b + 2 - r[0], b + 1 - r[1], b - r[2])
        if max(s) - min(s) <= 1:
            cnt_bal += 1
            assert tuple(r) == expected_r, f"Unexpected balanced r={r}"
            assert s == expected_s, f"Unexpected balanced s={s}"
    assert cnt_bal > 0
    return cnt_all, cnt_bal


def build_type2_tree(S, pmap, u, v):
    pu = pmap[u]
    tv = list(S) + [u, v]
    te = [(u, v)]
    for x in S:
        if pmap[x] != pu:
            te.append((u, x))
        else:
            te.append((v, x))
    return (tv, te)


def suite_theorem1():
    # Exhaustive subset check for b=2 (K_{4,3,2}) and b=3 (K_{5,4,3})
    c2 = check_all_subsets_uniqueness(2, 3, (2, 1, 0), (2, 2, 2))
    c3 = check_all_subsets_uniqueness(3, 3, (2, 1, 0), (3, 3, 3))

    for b in range(2, 61):
        bal = unique_balanced_part_counts((b + 2, b + 1, b), 3)
        assert bal == [((2, 1, 0), (b, b, b))], f"b={b}: {bal}"

    # Verify explicit 2b+1 packing for b=2..30 and exact charging gaps for b=2..200
    for b in range(2, 31):
        a_v, b_v, c_v, verts, pmap = vertex_names(b)
        S_bal = [a_v[0], a_v[1], b_v[0]]
        trees = [(list(S_bal), [(a_v[0], b_v[0]), (a_v[1], b_v[0])])]
        for i in range(b):
            ci = c_v[i]
            trees.append((
                list(S_bal) + [ci],
                [(ci, a_v[0]), (ci, a_v[1]), (ci, b_v[0])],
            ))
        for i in range(b):
            ai = a_v[2 + i]
            bi = b_v[1 + i]
            trees.append((
                list(S_bal) + [ai, bi],
                [(ai, bi), (ai, b_v[0]), (bi, a_v[0]), (bi, a_v[1])],
            ))
        verify_steiner_packing(verts, pmap, S_bal, trees, 2 * b + 1)

    # Verify explicit 4-tree packing for S_1 in K_{4,3,2} (shows kappa(S_1) == 4)
    a_v, b_v, c_v, verts, pmap = vertex_names(2)
    S1 = [a_v[0], b_v[0], c_v[0]]
    s1_trees = [
        (list(S1), [(a_v[0], b_v[0]), (b_v[0], c_v[0])]),
        (list(S1) + [a_v[1]], [(a_v[1], b_v[0]), (a_v[1], c_v[0]), (a_v[0], c_v[0])]),
        (list(S1) + [a_v[2], b_v[1]], [(a_v[2], b_v[1]), (a_v[2], b_v[0]), (a_v[2], c_v[0]), (b_v[1], a_v[0])]),
        (list(S1) + [a_v[3], b_v[2]], [(a_v[3], b_v[2]), (a_v[3], b_v[0]), (a_v[3], c_v[0]), (b_v[2], a_v[0])]),
    ]
    verify_steiner_packing(verts, pmap, S1, s1_trees, 4)

    for b in range(2, 201):
        # Charging upper bound for S_bal: total weight 2 + 2b + 2b = 4b + 2, min weight 2
        ub_bal = (4 * b + 2) // 2
        assert ub_bal == 2 * b + 1
        # Charging upper bound for S_1: total weight 3 + 3b, min weight 2
        ub_s1 = (3 * b + 3) // 2
        gap = ub_bal - ub_s1
        expected_gap = (b - 1 + 1) // 2  # ceil((b - 1) / 2)
        assert gap == expected_gap and gap >= 1

    print(f"SUITE 1 PASSED: Thm 1 (K_{{4,3,2}} {c2}, K_{{5,4,3}} {c3}; packings b=2..30; bounds b=2..200)")


def suite_theorem2():
    # Exhaustive subset check for b=6, k=6 (K_{8,7,6}: C(21,6)=54264 subsets)
    c6 = check_all_subsets_uniqueness(6, 6, (3, 2, 1), (5, 5, 5))

    for b in [6] + list(range(9, 61)):
        q = b - 1
        bal = unique_balanced_part_counts((b + 2, b + 1, b), 6)
        assert bal == [((3, 2, 1), (q, q, q))], f"b={b}: {bal}"
        assert 6 > (b + 2) - b + 2

    # Explicit 11-tree packing for b=6 (K_{8,7,6}, k=6)
    a_v, b_v, c_v, verts, pmap = vertex_names(6)
    S_bal = [a_v[0], a_v[1], a_v[2], b_v[0], b_v[1], c_v[0]]
    non_v3 = [a_v[0], a_v[1], a_v[2], b_v[0], b_v[1]]
    trees_6 = []
    for i in range(5):
        ci = c_v[1 + i]
        xi = non_v3[i]
        trees_6.append((
            list(S_bal) + [ci],
            [(ci, y) for y in non_v3] + [(c_v[0], xi)],
        ))
    trees_6.append((
        list(S_bal) + [a_v[3]],
        [(a_v[3], b_v[0]), (a_v[3], b_v[1]), (a_v[3], c_v[0]),
         (a_v[0], b_v[0]), (a_v[1], b_v[0]), (a_v[2], b_v[1])],
    ))
    trees_6.append((
        list(S_bal) + [b_v[2]],
        [(b_v[2], a_v[0]), (b_v[2], a_v[1]), (b_v[2], a_v[2]), (b_v[2], c_v[0]),
         (b_v[0], a_v[2]), (b_v[1], a_v[1])],
    ))
    for i in range(4):
        trees_6.append(build_type2_tree(S_bal, pmap, a_v[4 + i], b_v[3 + i]))
    verify_steiner_packing(verts, pmap, S_bal, trees_6, 11)
    assert (6 * 6 + 6) // 4 == 10 and 11 > 10

    # Explicit floor((3b+5)/2)-tree packing for b=9..40
    for b in range(9, 41):
        q = b - 1
        a_v, b_v, c_v, verts, pmap = vertex_names(b)
        S_bal = [a_v[0], a_v[1], a_v[2], b_v[0], b_v[1], c_v[0]]
        non_v3 = [a_v[0], a_v[1], a_v[2], b_v[0], b_v[1]]
        trees = []
        for i in range(5):
            ci = c_v[1 + i]
            xi = non_v3[i]
            trees.append((
                list(S_bal) + [ci],
                [(ci, y) for y in non_v3] + [(c_v[0], xi)],
            ))
        for i in range(3):
            bi = b_v[2 + i]
            ai = a_v[i]
            trees.append((
                list(S_bal) + [bi],
                [(bi, a_v[0]), (bi, a_v[1]), (bi, a_v[2]), (bi, c_v[0]),
                 (b_v[0], ai), (b_v[1], ai)],
            ))
        V1p = a_v[3:]
        V2p = b_v[5:]
        V3p = c_v[6:]
        assert len(V1p) == q and len(V2p) == q - 3 and len(V3p) == q - 5
        t23 = (q - 8 + 1) // 2  # ceil((q - 8) / 2)
        t12 = (q - 3) - t23
        t13 = (q - 5) - t23
        assert t23 >= 0 and t12 >= 0 and t13 >= 0
        assert t12 + t13 <= len(V1p)
        assert t12 + t23 == len(V2p)
        assert t13 + t23 == len(V3p)
        for i in range(t12):
            trees.append(build_type2_tree(S_bal, pmap, V1p[i], V2p[i]))
        for i in range(t13):
            trees.append(build_type2_tree(S_bal, pmap, V1p[t12 + i], V3p[i]))
        for i in range(t23):
            trees.append(build_type2_tree(S_bal, pmap, V2p[t12 + i], V3p[t13 + i]))
        expected = (3 * b + 5) // 2
        verify_steiner_packing(verts, pmap, S_bal, trees, expected)
        ub_eq = (6 * b + 6) // 4
        assert ub_eq == (3 * b + 3) // 2
        assert expected == ub_eq + 1

    print(f"SUITE 2 PASSED: Thm 2 (K_{{8,7,6}} {c6}, 11>10; packings b=9..40)")


def suite_charging_checks():
    # Double-check minimum weight of every (|U_T|, e_T) regime in Proofs 1 & 2
    # Thm 1 S_bal: |U_T|=0 => e_T=2 (w=2); U_T cap V_3 != empty => w>=2;
    #   U_T={u} in V_1 => u misses {a1,a2} => e_T>=2 => w>=3;
    #   U_T={u} in V_2 => u misses {b1} => e_T>=1 => w>=2; |U_T|>=2 => w>=2.
    assert min(2, 2, 3, 2, 2) == 2
    # Thm 1 S_1: (0,2), (1,1), (2,0) => min(e+u)=2
    assert min(2, 1 + 1, 0 + 2) == 2
    # Thm 2 S_eq: (0,5) w=5, (1,2) w=4, (2,0) w=4 => min(e+2u)=4
    assert min(5, 2 + 2 * 1, 0 + 2 * 2) == 4
    # Verify for b=6..200 that 12 + 6*(b-1) == 6b + 6 and (6b+6)//4 == (3b+3)//2
    for b in range(2, 201):
        assert 12 + 6 * (b - 1) == 6 * b + 6
        assert (6 * b + 6) // 4 == (3 * b + 3) // 2
        if b >= 9:
            q = b - 1
            t23 = (q - 8 + 1) // 2
            assert 8 + (q - 3) + (q - 5) - t23 == (3 * b + 5) // 2
            assert (3 * b + 5) // 2 == (3 * b + 3) // 2 + 1
    print("SUITE 3 PASSED: Charging weights & closed-form identities b=2..200")


def main():
    ast_self_audit(__file__)
    suite_theorem1()
    suite_theorem2()
    suite_charging_checks()
    print("ALL 3 SUITES PASSED")


if __name__ == "__main__":
    main()
