"""Pure-integer, AST-audited verifier for habib-dmtcs269-p4-indiff-2sweep.

Verifies the 7-vertex, 9-edge prime P4-indifference interval graph G7:
1. Adjacency from minimal integer interval representation on [1, 5].
2. Connectedness, C4-freeness, and primality (all 119 subsets of size 2..6).
3. Exact enumeration of all 4 induced P4s, all 20 P4-indifference orderings,
   and Corollary 3's acyclic relation extending to (0, 1, 2, 3, 4, 5, 6).
4. Exhaustive enumeration of all 38 Lex-BFS orderings (every start vertex
   and every tie-breaking choice): 0 of 38 are P4-indifference orderings.
5. Concrete 2-sweep Lex-BFS+ failures from every start vertex 0..6.
"""

import ast
import sys


def ast_self_audit(path):
    """Ensure zero floats, divisions, mods, powers, shifts, or bitwise ops."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_nodes = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, forbidden_nodes):
            raise AssertionError("forbidden operator: " + type(node).__name__)
    return node_count


def intervals_overlap(iv_a, iv_b):
    a1, a2 = iv_a
    b1, b2 = iv_b
    if a2 < b1 or b2 < a1:
        return False
    if a1 <= b1 and b2 <= a2:
        return False
    if b1 <= a1 and a2 <= b2:
        return False
    return True


def interval_included(iv_a, iv_b):
    return iv_b[0] <= iv_a[0] and iv_a[1] <= iv_b[1] and iv_a != iv_b


def build_adj(ivs):
    n = len(ivs)
    adj = [[0] * n for _ in range(n)]
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if not (ivs[i][1] < ivs[j][0] or ivs[j][1] < ivs[i][0]):
                adj[i][j] = 1
                adj[j][i] = 1
                edges.append((i, j))
    return adj, edges


def is_minimal_rep(ivs, adj_ref):
    max_pt = 0
    for _, b in ivs:
        if b > max_pt:
            max_pt = b
    for p in range(1, max_pt + 1):
        new_ivs = []
        valid = True
        for a, b in ivs:
            na = a - 1 if a > p else a
            nb = b - 1 if b >= p else b
            if na > nb:
                valid = False
                break
            new_ivs.append((na, nb))
        if valid:
            adj_new, _ = build_adj(new_ivs)
            if adj_new == adj_ref:
                return False, max_pt
    return True, max_pt


def is_connected(adj):
    n = len(adj)
    seen = [False] * n
    stack = [0]
    seen[0] = True
    count = 1
    while stack:
        u = stack.pop()
        for v in range(n):
            if adj[u][v] == 1 and not seen[v]:
                seen[v] = True
                stack.append(v)
                count += 1
    return count == n


def is_c4_free(adj):
    n = len(adj)
    for a in range(n):
        for b in range(n):
            if b <= a or adj[a][b] == 0:
                continue
            for c in range(n):
                if c <= a or c == b or adj[b][c] == 0 or adj[a][c] == 1:
                    continue
                for d in range(n):
                    if d <= b or d == a or d == c:
                        continue
                    if adj[c][d] == 1 and adj[d][a] == 1 and adj[b][d] == 0:
                        return False
    return True


def is_prime(adj):
    n = len(adj)
    checked = 0

    def dfs_subsets(idx, chosen):
        nonlocal checked
        if idx == n:
            sz = len(chosen)
            if sz < 2 or sz >= n:
                return True
            checked += 1
            in_m = [False] * n
            for v in chosen:
                in_m[v] = True
            is_module = True
            for x in range(n):
                if in_m[x]:
                    continue
                adj_cnt = 0
                for v in chosen:
                    adj_cnt += adj[x][v]
                if adj_cnt != 0 and adj_cnt != sz:
                    is_module = False
                    break
            if is_module:
                return False
            return True
        if not dfs_subsets(idx + 1, chosen):
            return False
        return dfs_subsets(idx + 1, chosen + [idx])

    ok = dfs_subsets(0, [])
    return ok, checked


def find_all_p4s(adj):
    n = len(adj)
    p4s = []
    for a in range(n):
        for b in range(n):
            if b == a or adj[a][b] == 0:
                continue
            for c in range(n):
                if c == a or c == b or adj[b][c] == 0 or adj[a][c] == 1:
                    continue
                for d in range(n):
                    if d == a or d == b or d == c:
                        continue
                    if adj[c][d] == 1 and adj[a][d] == 0 and adj[b][d] == 0 and a < d:
                        p4s.append((a, b, c, d))
    return p4s


def is_p4_indiff_order(order, p4s):
    n = len(order)
    pos = [0] * n
    for i, v in enumerate(order):
        pos[v] = i
    for a, b, c, d in p4s:
        pa = pos[a]
        pb = pos[b]
        pc = pos[c]
        pd = pos[d]
        inc = pa < pb < pc < pd
        dec = pa > pb > pc > pd
        if not (inc or dec):
            return False, (a, b, c, d)
    return True, None


def count_valid_p4_indiff_orders(n, p4s):
    used = [False] * n
    order = []
    valid_orders = []

    def bt():
        if len(order) == n:
            ok, _ = is_p4_indiff_order(order, p4s)
            if ok:
                valid_orders.append(tuple(order))
            return
        for v in range(n):
            if not used[v]:
                used[v] = True
                order.append(v)
                bt()
                order.pop()
                used[v] = False

    bt()
    return valid_orders


def verify_cor3_relation(ivs):
    n = len(ivs)
    edges = []
    for x in range(n):
        for y in range(n):
            if x == y:
                continue
            ix = ivs[x]
            iy = ivs[y]
            cond1 = intervals_overlap(ix, iy) and ix[0] < iy[0]
            cond2 = False
            if interval_included(ix, iy):
                for z in range(n):
                    if ivs[z][0] > ix[1] and intervals_overlap(ivs[z], iy):
                        cond2 = True
                        break
            cond3 = False
            if interval_included(iy, ix):
                for z in range(n):
                    if ivs[z][1] < iy[0] and intervals_overlap(ivs[z], ix):
                        cond3 = True
                        break
            if cond1 or cond2 or cond3:
                edges.append((x, y))
    acyclic = all(x < y for x, y in edges)
    return edges, acyclic


def all_lbfs_orderings(adj, start):
    n = len(adj)
    results = []

    def dfs(rem, labels, order):
        if not rem:
            results.append(tuple(order))
            return
        if not order:
            cands = [start]
        else:
            best = labels[rem[0]]
            for x in rem[1:]:
                if labels[x] > best:
                    best = labels[x]
            cands = [x for x in rem if labels[x] == best]
        weight = n - len(order)
        for v in cands:
            next_rem = [x for x in rem if x != v]
            next_labels = list(labels)
            for u in next_rem:
                if adj[v][u] == 1:
                    next_labels[u] = next_labels[u] + (weight,)
            dfs(next_rem, next_labels, order + [v])

    empty_labels = [() for _ in range(n)]
    dfs(list(range(n)), empty_labels, [])
    return results


def lbfs_with_priority(adj, start, prio):
    n = len(adj)
    labels = [() for _ in range(n)]
    rem = list(range(n))
    order = []
    for step in range(n):
        if step == 0:
            chosen = start
        else:
            chosen = rem[0]
            best_key = (labels[chosen], prio[chosen])
            for x in rem[1:]:
                key = (labels[x], prio[x])
                if key > best_key:
                    best_key = key
                    chosen = x
        order.append(chosen)
        rem = [x for x in rem if x != chosen]
        weight = n - step
        for u in rem:
            if adj[chosen][u] == 1:
                labels[u] = labels[u] + (weight,)
    return tuple(order)


def main():
    node_count = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(node_count))

    ivs = [(2, 2), (1, 1), (1, 3), (2, 5), (3, 4), (4, 4), (5, 5)]
    n = len(ivs)
    adj, edges = build_adj(ivs)
    expected_edges = [
        (0, 2),
        (0, 3),
        (1, 2),
        (2, 3),
        (2, 4),
        (3, 4),
        (3, 5),
        (3, 6),
        (4, 5),
    ]
    assert edges == expected_edges, "edge mismatch"
    conn = is_connected(adj)
    c4f = is_c4_free(adj)
    prime, checked_subsets = is_prime(adj)
    min_rep, max_pt = is_minimal_rep(ivs, adj)
    assert conn and c4f and prime and min_rep
    assert checked_subsets == 119 and max_pt == 5
    print(
        "G7_STRUCTURE_OK n="
        + str(n)
        + " m="
        + str(len(edges))
        + " connected="
        + str(conn)
        + " c4_free="
        + str(c4f)
        + " prime="
        + str(prime)
        + " min_rep="
        + str(min_rep)
        + " max_pt="
        + str(max_pt)
    )

    p4s = find_all_p4s(adj)
    expected_p4s = [(0, 2, 4, 5), (1, 2, 3, 5), (1, 2, 3, 6), (1, 2, 4, 5)]
    assert p4s == expected_p4s, "P4 list mismatch"
    ok_id, _ = is_p4_indiff_order(tuple(range(n)), p4s)
    assert ok_id
    valid_orders = count_valid_p4_indiff_orders(n, p4s)
    first_verts = sorted(set(o[0] for o in valid_orders))
    assert len(valid_orders) == 20 and first_verts == [0, 1, 5, 6]
    cor3_edges, cor3_acyclic = verify_cor3_relation(ivs)
    expected_cor3 = [(0, 2), (1, 2), (2, 3), (2, 4), (3, 5), (3, 6), (4, 5)]
    assert cor3_edges == expected_cor3 and cor3_acyclic
    print(
        "P4_AND_COR3_OK num_p4="
        + str(len(p4s))
        + " num_valid_orders="
        + str(len(valid_orders))
        + " cor3_edges="
        + str(len(cor3_edges))
        + " cor3_acyclic="
        + str(cor3_acyclic)
    )

    total_lbfs = 0
    valid_lbfs = 0
    for s in range(n):
        orders = all_lbfs_orderings(adj, s)
        for o in orders:
            total_lbfs += 1
            ok, _ = is_p4_indiff_order(o, p4s)
            if ok:
                valid_lbfs += 1
    assert total_lbfs == 38 and valid_lbfs == 0
    print(
        "ALL_LBFS_FAIL_OK total_lbfs="
        + str(total_lbfs)
        + " valid_p4_indiff_lbfs="
        + str(valid_lbfs)
        + " first_vertices="
        + str(first_verts)
    )

    # Check concrete 2-sweep Lex-BFS+ witnesses from every start vertex s=0..6
    expected_witnesses = [
        ((0, 2, 3, 4, 1, 5, 6), (6, 3, 5, 4, 2, 0, 1), (1, 2, 3, 5)),
        ((1, 2, 0, 3, 4, 5, 6), (6, 3, 5, 4, 2, 0, 1), (1, 2, 3, 5)),
        ((2, 0, 3, 4, 1, 5, 6), (6, 3, 5, 4, 2, 0, 1), (1, 2, 3, 5)),
        ((3, 0, 2, 4, 5, 6, 1), (1, 2, 4, 3, 0, 5, 6), (0, 2, 4, 5)),
        ((4, 2, 3, 5, 0, 1, 6), (6, 3, 0, 2, 4, 5, 1), (1, 2, 3, 5)),
        ((5, 3, 4, 2, 0, 6, 1), (1, 2, 0, 3, 4, 5, 6), (0, 2, 4, 5)),
        ((6, 3, 0, 2, 4, 5, 1), (1, 2, 4, 3, 0, 5, 6), (0, 2, 4, 5)),
    ]
    neg_idx = [-x for x in range(n)]
    for s in range(n):
        o1 = lbfs_with_priority(adj, s, neg_idx)
        pos1 = [0] * n
        for idx, v in enumerate(o1):
            pos1[v] = idx
        o2 = lbfs_with_priority(adj, o1[n - 1], pos1)
        ok2, bad_p4 = is_p4_indiff_order(o2, p4s)
        assert not ok2
        exp_o1, exp_o2, exp_bad = expected_witnesses[s]
        assert o1 == exp_o1 and o2 == exp_o2 and bad_p4 == exp_bad
    print("TWO_SWEEP_LBFSP_WITNESSES_OK starts_checked=7 all_failed=True")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
