"""Exact pure-integer verification for planken-jair3509-snowball-sep-ordering.

Checks (zero floats, zero divisions, zero modulo, zero exponentiation, zero shifts, zero bitwise ops):
1. Running-intersection property (RIP) and exactness of Snowball-Separators (Algorithm 6, p. 364)
   against Floyd-Warshall on:
   - the 4-clique, 26-vertex chordal graph (root c0 gives 502 ops, greedy largest-separator-first
     gives 702, mid gives 782; note c2 is a strict subset of c3, so we verify p_v = 0 handling too),
   - a strictly maximal 4-clique, 26-vertex variant (c3_max = c3 minus {14}, sep(c2, c3_max) = 9,
     so p_v >= 1 on every directed edge in both orientations).
2. Exact star-clique-tree exchange identity across 162 parameter tuples:
   cost(A, B) - cost(B, A) == p_A * p_B * (s_B - s_A).
3. Two-pass O(m^2) Lawler-Sidney all-roots algorithm (storing only (W, P, I) triples during the
   DP and reconstructing the winning order once for best_root) matches exhaustive brute force
   over ALL roots and ALL valid traversals for BOTH objectives:
   - M0: exact Algorithm 6 inner-loop count sum p_u * s_u * (|V_visited_before(u)| - s_u)
   - M1: Section 3.3 alternative objective sum s_u * |V_visited_before(u)|
   Tested on: single-clique m=1, empty-separator disconnected case (s=0), the strictly maximal
   4-clique chordal graph (p_v >= 1 both ways), the non-maximal 4-clique witness (with p_v = 0),
   and 6 diverse maximal 5- and 6-clique trees (star, path, branched trees, and equal-ratio ties).
"""

import ast
import sys


INF = 1000000000


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = []
    augops = []
    unops = []
    banned = (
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
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned binop: " + type(node.op).__name__)
            binops.append(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, banned):
                raise AssertionError("banned augassign: " + type(node.op).__name__)
            augops.append(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("banned unop: Invert")
            unops.append(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow", "divmod", "round"):
                raise AssertionError("banned call: " + node.func.id)
    return nodes, sorted(set(imports)), sorted(set(binops)), sorted(set(augops)), sorted(set(unops))


def floyd_warshall(n, edges):
    dist = [[INF for _ in range(n)] for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(n):
                if dk[j] != INF and dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    return dist


def check_clique_tree_rip(cliques, tree_edges, n):
    adj = [[] for _ in range(len(cliques))]
    for a, b in tree_edges:
        adj[a].append(b)
        adj[b].append(a)
    for v in range(n):
        present = {i for i, cl in enumerate(cliques) if v in cl}
        if not present:
            raise AssertionError("vertex missing from clique tree")
        start = next(iter(present))
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w in present and w not in seen:
                    seen.add(w)
                    stack.append(w)
        if seen != present:
            raise AssertionError("running intersection property failed")


def run_snowball_sep_order(n, ppc_dist, cliques, adj, root, order):
    dist = [[INF for _ in range(n)] for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for cl in cliques:
        for i in cl:
            for j in cl:
                dist[i][j] = ppc_dist[i][j]
    visited = set(cliques[root])
    seen_nodes = {root}
    ops = 0
    for c in order:
        p = -1
        for nb in adj[c]:
            if nb in seen_nodes:
                if p != -1:
                    raise AssertionError("invalid traversal: multiple visited neighbors")
                p = nb
        if p == -1:
            raise AssertionError("invalid traversal: parent not visited")
        v_new = cliques[c] - cliques[p]
        v_sep = cliques[c].intersection(cliques[p])
        v_other = visited - cliques[c]
        for i in v_new:
            for j in v_sep:
                for k in v_other:
                    ops = ops + 1
                    if dist[i][j] != INF and dist[j][k] != INF and dist[i][j] + dist[j][k] < dist[i][k]:
                        dist[i][k] = dist[i][j] + dist[j][k]
                    if dist[k][j] != INF and dist[j][i] != INF and dist[k][j] + dist[j][i] < dist[k][i]:
                        dist[k][i] = dist[k][j] + dist[j][i]
        visited.update(cliques[c])
        seen_nodes.add(c)
    return dist, ops


def star_cost(root_size, leaves):
    visited = root_size
    total = 0
    for new_sz, sep_sz in leaves:
        other = visited - sep_sz
        total = total + new_sz * sep_sz * other
        visited = visited + new_sz
    return total


def merge_sorted_triples(a, b):
    # Each block is (W, P, I) with P > 0; sorted non-increasing W/P by cross-multiplication.
    out = []
    i = 0
    j = 0
    na = len(a)
    nb = len(b)
    while i < na and j < nb:
        if a[i][0] * b[j][1] >= b[j][0] * a[i][1]:
            out.append(a[i])
            i = i + 1
        else:
            out.append(b[j])
            j = j + 1
    while i < na:
        out.append(a[i])
        i = i + 1
    while j < nb:
        out.append(b[j])
        j = j + 1
    return out


def prepend_triple(node_w, node_p, child_blocks):
    cur_w = node_w
    cur_p = node_p
    cur_i = node_w * node_p
    idx = 0
    n = len(child_blocks)
    while idx < n and cur_w * child_blocks[idx][1] <= child_blocks[idx][0] * cur_p:
        cw, cp, ci = child_blocks[idx]
        cur_i = cur_i + ci + cur_p * cw
        cur_w = cur_w + cw
        cur_p = cur_p + cp
        idx = idx + 1
    return [(cur_w, cur_p, cur_i)] + child_blocks[idx:]


def merge_sorted_with_nodes(a, b):
    out = []
    i = 0
    j = 0
    na = len(a)
    nb = len(b)
    while i < na and j < nb:
        if a[i][0] * b[j][1] >= b[j][0] * a[i][1]:
            out.append(a[i])
            i = i + 1
        else:
            out.append(b[j])
            j = j + 1
    while i < na:
        out.append(a[i])
        i = i + 1
    while j < nb:
        out.append(b[j])
        j = j + 1
    return out


def prepend_with_nodes(node_id, node_w, node_p, child_blocks):
    cur_w = node_w
    cur_p = node_p
    cur_nodes = [node_id]
    idx = 0
    n = len(child_blocks)
    while idx < n and cur_w * child_blocks[idx][1] <= child_blocks[idx][0] * cur_p:
        cw, cp, cn = child_blocks[idx]
        cur_w = cur_w + cw
        cur_p = cur_p + cp
        cur_nodes = cur_nodes + cn
        idx = idx + 1
    return [(cur_w, cur_p, cur_nodes)] + child_blocks[idx:]


def blocks_schedule_cost(root_size, blocks):
    t = root_size
    total = 0
    for cw, cp, ci in blocks:
        total = total + ci + t * cw
        t = t + cp
    return total


def edge_params(sizes, seps, u, v, mode, require_pos_p):
    s_uv = seps[(u, v)]
    p_v = sizes[v] - s_uv
    if require_pos_p:
        assert p_v > 0
    else:
        assert p_v >= 0
    if mode == 0:
        w_v = p_v * s_uv
        off_v = p_v * s_uv * (p_v + s_uv)
    else:
        w_v = s_uv
        off_v = s_uv * p_v
    return w_v, p_v, off_v


def score_traversal(sizes, seps, adj, root, order, mode):
    visited = {root}
    v_count = sizes[root]
    ops = 0
    for u in order:
        p = -1
        for nb in adj[u]:
            if nb in visited:
                assert p == -1
                p = nb
        assert p != -1
        s_u = seps[(p, u)]
        new_u = sizes[u] - s_u
        if mode == 0:
            ops = ops + new_u * s_u * (v_count - s_u)
        else:
            ops = ops + s_u * v_count
        v_count = v_count + new_u
        visited.add(u)
    return ops


def reconstruct_order_for_root(sizes, seps, adj, root, mode, require_pos_p):
    m = len(sizes)
    parent = [-1 for _ in range(m)]
    children = [[] for _ in range(m)]
    bfs = [root]
    idx = 0
    while idx < len(bfs):
        u = bfs[idx]
        idx = idx + 1
        for v in adj[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            children[u].append(v)
            bfs.append(v)
    dp_n = {}
    for k in range(m - 1, 0, -1):
        v = bfs[k]
        u = parent[v]
        merged = []
        for c in children[v]:
            merged = merge_sorted_with_nodes(merged, dp_n[(v, c)])
        w_v, p_v, _ = edge_params(sizes, seps, u, v, mode, require_pos_p)
        dp_n[(u, v)] = prepend_with_nodes(v, w_v, p_v, merged)
    root_merged = []
    for c in children[root]:
        root_merged = merge_sorted_with_nodes(root_merged, dp_n[(root, c)])
    order = []
    for blk in root_merged:
        order = order + blk[2]
    return order


def solve_all_roots_om2(sizes, seps, adj, mode, require_pos_p=True):
    m = len(sizes)
    if m == 1:
        return 0, 0, []
    parent = [-1 for _ in range(m)]
    children = [[] for _ in range(m)]
    bfs = [0]
    idx = 0
    while idx < len(bfs):
        u = bfs[idx]
        idx = idx + 1
        for v in adj[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            children[u].append(v)
            bfs.append(v)
    dp = {}
    sub_const = {}
    # Pass 1: bottom-up for (parent[v], v), storing only (W, P, I) triples.
    for k in range(m - 1, 0, -1):
        v = bfs[k]
        u = parent[v]
        merged = []
        c_sum = 0
        for c in children[v]:
            merged = merge_sorted_triples(merged, dp[(v, c)])
            c_sum = c_sum + sub_const[(v, c)]
        w_v, p_v, off_v = edge_params(sizes, seps, u, v, mode, require_pos_p)
        dp[(u, v)] = prepend_triple(w_v, p_v, merged)
        sub_const[(u, v)] = c_sum + off_v
    # Pass 2: top-down prefix/suffix merges for all roots and child directions.
    best_ops = -1
    best_root = -1
    for v in bfs:
        nbs = adj[v]
        d = len(nbs)
        pref = [[] for _ in range(d + 1)]
        total_const = 0
        for i in range(d):
            nb = nbs[i]
            pref[i + 1] = merge_sorted_triples(pref[i], dp[(v, nb)])
            total_const = total_const + sub_const[(v, nb)]
        suff = [[] for _ in range(d + 1)]
        for i in range(d - 1, -1, -1):
            suff[i] = merge_sorted_triples(dp[(v, nbs[i])], suff[i + 1])
        ops_v = blocks_schedule_cost(sizes[v], pref[d]) - total_const
        if best_ops == -1 or ops_v < best_ops:
            best_ops = ops_v
            best_root = v
        for i in range(d):
            c = nbs[i]
            if c == parent[v]:
                continue
            excl = merge_sorted_triples(pref[i], suff[i + 1])
            w_v, p_v, off_v = edge_params(sizes, seps, c, v, mode, require_pos_p)
            dp[(c, v)] = prepend_triple(w_v, p_v, excl)
            sub_const[(c, v)] = (total_const - sub_const[(v, c)]) + off_v
    best_order = reconstruct_order_for_root(sizes, seps, adj, best_root, mode, require_pos_p)
    assert score_traversal(sizes, seps, adj, best_root, best_order, mode) == best_ops
    return best_ops, best_root, best_order


def brute_force_all_roots(sizes, seps, adj, mode):
    m = len(sizes)
    best_ops = -1
    for r in range(m):
        def dfs(visited, v_count, acc):
            nonlocal best_ops
            if len(visited) == m:
                if best_ops == -1 or acc < best_ops:
                    best_ops = acc
                return
            for u in range(m):
                if u in visited:
                    continue
                p = -1
                for nb in adj[u]:
                    if nb in visited:
                        p = nb
                        break
                if p == -1:
                    continue
                s_u = seps[(p, u)]
                new_u = sizes[u] - s_u
                if mode == 0:
                    step = new_u * s_u * (v_count - s_u)
                else:
                    step = s_u * v_count
                nxt_v = set(visited)
                nxt_v.add(u)
                dfs(nxt_v, v_count + new_u, acc + step)
        dfs({r}, sizes[r], 0)
    return best_ops


def make_seps(edge_sep_list):
    seps = {}
    for u, v, s in edge_sep_list:
        seps[(u, v)] = s
        seps[(v, u)] = s
    return seps


def main():
    nodes, imports, binops, augops, unops = ast_self_audit(sys.argv[0])

    # 1. Exact 4-clique, 26-vertex chordal graph with RIP & Floyd-Warshall APSP match.
    c0 = {0, 1, 2, 3}
    c1 = {0, 1, 2}.union(set(range(4, 14)))
    c2 = {0, 1}.union(set(range(14, 22)))
    c3 = {0, 1}.union(set(range(14, 22))).union(set(range(22, 26)))
    cliques = [c0, c1, c2, c3]
    tree_edges = [(0, 1), (0, 2), (2, 3)]
    adj1 = [[1, 2], [0], [0, 3], [2]]
    n = 26
    check_clique_tree_rip(cliques, tree_edges, n)

    edges = []
    for cl in cliques:
        lst = sorted(cl)
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                u = lst[a]
                v = lst[b]
                edges.append((u, v, 3 + (v - u)))
                edges.append((v, u, 5 + (v - u)))
    edges.append((0, 1, -1))
    edges.append((1, 0, 4))
    fw = floyd_warshall(n, edges)
    for i in range(n):
        assert fw[i][i] >= 0

    d_g, ops_g = run_snowball_sep_order(n, fw, cliques, adj1, 0, [1, 2, 3])
    d_m, ops_m = run_snowball_sep_order(n, fw, cliques, adj1, 0, [2, 1, 3])
    d_o, ops_o = run_snowball_sep_order(n, fw, cliques, adj1, 0, [2, 3, 1])
    assert d_g == fw and d_m == fw and d_o == fw
    assert (ops_o, ops_g, ops_m) == (502, 702, 782)

    sizes1 = [4, 13, 10, 14]
    seps1 = make_seps([(0, 1, 3), (0, 2, 2), (2, 3, 10)])
    # Non-maximal witness (c2 subset of c3 => p_2 = 0 when entering from c3).
    ops1_m0, r1_m0, ord1_m0 = solve_all_roots_om2(sizes1, seps1, adj1, 0, False)
    assert ops1_m0 == brute_force_all_roots(sizes1, seps1, adj1, 0)
    d_best, ops_best = run_snowball_sep_order(n, fw, cliques, adj1, r1_m0, ord1_m0)
    assert d_best == fw and ops_best == ops1_m0 and ops1_m0 == 438 and r1_m0 == 2
    ops1_m1, r1_m1, _ = solve_all_roots_om2(sizes1, seps1, adj1, 1, False)
    assert ops1_m1 == brute_force_all_roots(sizes1, seps1, adj1, 1)
    assert ops1_m1 == 176 and r1_m1 == 0

    # Strictly maximal 4-clique chordal graph (c3_max drops vertex 14; p_v >= 1 both ways).
    c3_max = {0, 1}.union(set(range(15, 26)))
    cliques_max = [c0, c1, c2, c3_max]
    check_clique_tree_rip(cliques_max, tree_edges, n)
    sizes_max = [4, 13, 10, 13]
    seps_max = make_seps([(0, 1, 3), (0, 2, 2), (2, 3, 9)])
    opsm_r0_opt = score_traversal(sizes_max, seps_max, adj1, 0, [2, 3, 1], 0)
    opsm_r0_grd = score_traversal(sizes_max, seps_max, adj1, 0, [1, 2, 3], 0)
    assert opsm_r0_opt < opsm_r0_grd
    opsm_m0, rm_m0, ordm_m0 = solve_all_roots_om2(sizes_max, seps_max, adj1, 0, True)
    assert opsm_m0 == brute_force_all_roots(sizes_max, seps_max, adj1, 0)
    opsm_m1, rm_m1, _ = solve_all_roots_om2(sizes_max, seps_max, adj1, 1, True)
    assert opsm_m1 == brute_force_all_roots(sizes_max, seps_max, adj1, 1)
    edges_max = []
    for cl in cliques_max:
        lst = sorted(cl)
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                u = lst[a]
                v = lst[b]
                edges_max.append((u, v, 3 + (v - u)))
                edges_max.append((v, u, 5 + (v - u)))
    fw_max = floyd_warshall(n, edges_max)
    d_max_best, ops_max_best = run_snowball_sep_order(n, fw_max, cliques_max, adj1, rm_m0, ordm_m0)
    assert d_max_best == fw_max and ops_max_best == opsm_m0

    # 2. Star-clique-tree exact exchange law across 162 parameter tuples.
    star_checks = 0
    for r in (3, 5):
        for na in (1, 2, 4):
            for sa in (1, 2, 3):
                for nb in (1, 3, 5):
                    for sb in (1, 2, 3):
                        if sa <= r and sb <= r:
                            lhs = star_cost(r, [(na, sa), (nb, sb)]) - star_cost(r, [(nb, sb), (na, sa)])
                            rhs = na * nb * (sb - sa)
                            assert lhs == rhs
                            star_checks = star_checks + 1
    assert star_checks == 162

    # 3. Edge cases: m=1 single clique and empty-separator (s=0) two-clique forest/edge.
    assert solve_all_roots_om2([5], {}, [[]], 0) == (0, 0, [])
    assert solve_all_roots_om2([5], {}, [[]], 1) == (0, 0, [])
    assert solve_all_roots_om2([3, 4], make_seps([(0, 1, 0)]), [[1], [0]], 0)[0] == 0
    assert solve_all_roots_om2([3, 4], make_seps([(0, 1, 0)]), [[1], [0]], 1)[0] == 0

    # 4. Six diverse 5- and 6-clique trees (star, path, branched, equal-ratio ties).
    cases = [
        ([5, 7, 8, 6, 9], [(0, 1, 3), (0, 2, 2), (0, 3, 4), (0, 4, 1)]),
        ([4, 6, 8, 10, 7], [(0, 1, 2), (1, 2, 5), (2, 3, 1), (3, 4, 6)]),
        ([5, 9, 8, 12, 11, 7], [(0, 1, 2), (0, 2, 4), (1, 3, 7), (1, 4, 1), (2, 5, 6)]),
        ([10, 12, 15, 9, 14, 11], [(0, 1, 8), (1, 2, 3), (1, 3, 7), (2, 4, 9), (3, 5, 2)]),
        ([6, 8, 7, 10, 9, 12], [(0, 1, 5), (0, 2, 2), (0, 3, 4), (2, 4, 6), (4, 5, 8)]),
        ([6, 6, 6, 8, 6], [(0, 1, 2), (0, 2, 2), (2, 3, 4), (1, 4, 3)]),
    ]
    checked0 = []
    checked1 = []
    for sz, el in cases:
        m = len(sz)
        adj = [[] for _ in range(m)]
        for u, v, _ in el:
            adj[u].append(v)
            adj[v].append(u)
        sp = make_seps(el)
        a0, r0, _ = solve_all_roots_om2(sz, sp, adj, 0)
        b0 = brute_force_all_roots(sz, sp, adj, 0)
        assert a0 == b0
        checked0.append((m, a0, r0))
        a1, r1c, _ = solve_all_roots_om2(sz, sp, adj, 1)
        b1 = brute_force_all_roots(sz, sp, adj, 1)
        assert a1 == b1
        checked1.append((m, a1, r1c))

    print(
        "CLEAN_PLANKEN12_SNOWBALL_ORD_OK AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " binops="
        + str(binops)
        + " augops="
        + str(augops)
        + " unops="
        + str(unops)
        + " | RIP_OK=True APSP_MATCH=True STAR_CHECKS="
        + str(star_checks)
        + " | PLANKEN4_R0=(502,702,782) BEST_M0="
        + str(ops1_m0)
        + "(r="
        + str(r1_m0)
        + ",ord="
        + str(ord1_m0)
        + ") BEST_M1="
        + str(ops1_m1)
        + "(r="
        + str(r1_m1)
        + ") | MAX4_R0=("
        + str(opsm_r0_opt)
        + ","
        + str(opsm_r0_grd)
        + ") BEST_M0="
        + str(opsm_m0)
        + "(r="
        + str(rm_m0)
        + ") BEST_M1="
        + str(opsm_m1)
        + "(r="
        + str(rm_m1)
        + ") | M1_S0_OK=True | M0="
        + str(checked0)
        + " | M1="
        + str(checked1)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
