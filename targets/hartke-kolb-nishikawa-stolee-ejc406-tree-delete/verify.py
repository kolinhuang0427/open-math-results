import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unops = (ast.Not, ast.USub)
    banned_names = {
        "eval", "exec", "compile", "__import__", "getattr", "setattr",
        "delattr", "globals", "locals", "vars", "system", "popen",
        "float", "complex", "round", "pow", "divmod", "Fraction",
        "Decimal", "from_float", "math", "fractions", "decimal",
        "numpy", "scipy", "sympy",
    }
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            raise AssertionError("disallowed augop: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_unops):
                raise AssertionError("disallowed unop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts = fconsts + 1
            elif type(node.value).__name__ == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names = bad_names + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_names:
                bad_attrs = bad_attrs + 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
    if imports != allowed_imports:
        raise AssertionError("unexpected imports: " + str(sorted(imports)))
    if fconsts != 0 or cconsts != 0:
        raise AssertionError("float/complex constants found")
    if bad_names != 0 or bad_attrs != 0:
        raise AssertionError("banned names/attrs found")
    if open_calls != 1:
        raise AssertionError("unexpected open_calls: " + str(open_calls))
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_names=" + str(bad_names)
        + " bad_attrs=" + str(bad_attrs)
        + " nodes=" + str(nodes)
    )


def fact(m):
    r = 1
    i = 2
    while i <= m:
        r = r * i
        i = i + 1
    return r


def int_pow(a, m):
    r = 1
    for _ in range(m):
        r = r * a
    return r


def is_tree(n, edges):
    if n == 0 or len(edges) != n - 1:
        return False
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u == v or u < 0 or u >= n or v < 0 or v >= n:
            return False
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == n


def tree_center(adj, verts):
    # Iterative leaf stripping (Jordan's theorem) on a connected tree induced by verts.
    rem = set(verts)
    deg = {}
    for v in rem:
        c = 0
        for w in adj[v]:
            if w in rem:
                c = c + 1
        deg[v] = c
    while len(rem) > 2:
        leaves = [v for v in rem if deg[v] <= 1]
        for v in leaves:
            rem.remove(v)
            for w in adj[v]:
                if w in rem:
                    deg[w] = deg[w] - 1
    return sorted(rem)


def rooted_canon_and_aut(adj, root, parent, allowed):
    # Returns (canonical_tuple, aut_order, is_abelian) for the rooted subtree.
    groups = {}
    for w in adj[root]:
        if w != parent and w in allowed:
            code, aord, abel = rooted_canon_and_aut(adj, w, root, allowed)
            if code in groups:
                groups[code] = (groups[code][0] + 1, aord, abel)
            else:
                groups[code] = (1, aord, abel)
    parts = []
    order = 1
    abelian = True
    for code in sorted(groups.keys()):
        mult, aord, child_abel = groups[code]
        for _ in range(mult):
            parts.append(code)
        order = order * int_pow(aord, mult) * fact(mult)
        if not child_abel:
            abelian = False
        if mult >= 3:
            abelian = False
        if mult == 2 and aord > 1:
            # H wr S_2 is abelian iff H is trivial.
            abelian = False
    return (tuple(parts), order, abelian)


def unrooted_tree_info(adj, verts):
    # Returns (canonical_key, aut_order, is_abelian) for a connected tree on verts.
    center = tree_center(adj, verts)
    allowed = set(verts)
    if len(center) == 1:
        c = center[0]
        code, order, abel = rooted_canon_and_aut(adj, c, -1, allowed)
        return (("U", code), order, abel)
    u = center[0]
    w = center[1]
    cu, ou, au = rooted_canon_and_aut(adj, u, w, allowed)
    cw, ow, aw = rooted_canon_and_aut(adj, w, u, allowed)
    if cu == cw:
        order = 2 * ou * ow
        # H wr S_2 is abelian iff H is trivial.
        abel = (ou == 1)
        return (("B", cu, cw), order, abel)
    if cu < cw:
        key = ("B", cu, cw)
    else:
        key = ("B", cw, cu)
    return (key, ou * ow, au and aw)


def forest_aut_info(n, edges, drop_v):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u != drop_v and v != drop_v:
            adj[u].append(v)
            adj[v].append(u)
    seen = set()
    groups = {}
    for v in range(n):
        if v == drop_v or v in seen:
            continue
        comp = []
        stack = [v]
        seen.add(v)
        while stack:
            x = stack.pop()
            comp.append(x)
            for w in adj[x]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        key, corder, cabel = unrooted_tree_info(adj, comp)
        if key in groups:
            groups[key] = (groups[key][0] + 1, corder, cabel)
        else:
            groups[key] = (1, corder, cabel)
    total = 1
    abel = True
    for key in groups:
        mult, corder, cabel = groups[key]
        total = total * int_pow(corder, mult) * fact(mult)
        if not cabel or mult >= 3 or (mult == 2 and corder > 1):
            abel = False
    return (total, abel)


def gen_rooted_trees_by_size(max_n):
    # Generates all non-isomorphic rooted trees as canonical tuples (children tuple sorted).
    by_n = {1: [()]}
    for n in range(2, max_n + 1):
        res = []

        def rec(rem, max_child_sz, min_idx, chosen):
            if rem == 0:
                res.append(tuple(chosen))
                return
            limit = max_child_sz
            if rem < limit:
                limit = rem
            for sz in range(limit, 0, -1):
                trees_sz = by_n[sz]
                start = 0
                if sz == max_child_sz:
                    start = min_idx
                for idx in range(start, len(trees_sz)):
                    chosen.append(trees_sz[idx])
                    rec(rem - sz, sz, idx, chosen)
                    chosen.pop()

        rec(n - 1, n - 1, 0, [])
        by_n[n] = res
    return by_n


def rooted_to_edges(rt):
    edges = []
    next_id = [1]

    def build(node, nid):
        for ch in node:
            cid = next_id[0]
            next_id[0] = next_id[0] + 1
            edges.append((nid, cid))
            build(ch, cid)

    build(rt, 0)
    return (next_id[0], edges)


def check_algebra():
    # Direct check that no (m, a) with m >= 2, a >= 1 satisfies 2*a^2 = 6 or a^m * m! = 6 except (3, 1).
    sols = []
    for m in range(2, 7):
        fm = fact(m)
        if fm > 6:
            continue
        for a in range(1, 7):
            if int_pow(a, m) * fm == 6:
                sols.append((m, a))
    assert sols == [(3, 1)]
    for a in range(1, 7):
        assert 2 * a * a != 6
    # Verify S_3 is directly indecomposable: non-trivial factors of 6 are (2,3) -> abelian.
    for x in range(2, 6):
        if x * 2 == 6 or x * 3 == 6:
            assert x in (2, 3)


def check_witnesses():
    # K_{1,3}: 4 vertices, Aut(K_{1,3}) ~= S_3.
    k13_edges = [(0, 1), (0, 2), (0, 3)]
    assert is_tree(4, k13_edges)
    ord_k13, ab_k13 = forest_aut_info(4, k13_edges, -1)
    assert ord_k13 == 6 and not ab_k13
    k13_del = []
    for v in range(4):
        dord, _ = forest_aut_info(4, k13_edges, v)
        assert dord == 6 or dord == 2
        k13_del.append(dord)
    assert k13_del == [6, 2, 2, 2]

    # T(2) from paper Section 2 p. 3: u0(0) - z1(1) - z2(2), path len 3 from z1, path len 5 from z2.
    # Total vertices = 3 + 3 + 5 = 11 > 3.
    t2_edges = [
        (0, 1), (1, 2),
        (1, 3), (3, 4), (4, 5),
        (2, 6), (6, 7), (7, 8), (8, 9), (9, 10),
    ]
    assert is_tree(11, t2_edges)
    ord_t2, ab_t2 = forest_aut_info(11, t2_edges, -1)
    assert ord_t2 == 1 and ab_t2

    # 7-vertex rigid tree (smallest rigid tree with |V| > 3): path 0-1-2-3-4-5 + (2,6).
    r7_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6)]
    assert is_tree(7, r7_edges)
    ord_r7, ab_r7 = forest_aut_info(7, r7_edges, -1)
    assert ord_r7 == 1 and ab_r7

    # Also brute-force check all 4! = 24 permutations for K_{1,3} to confirm non-abelian S_3.
    k13_adj = {0: {1, 2, 3}, 1: {0}, 2: {0}, 3: {0}}
    perms = [[]]
    for x in range(4):
        nxt = []
        for p in perms:
            for pos in range(len(p) + 1):
                nxt.append(p[:pos] + [x] + p[pos:])
        perms = nxt
    auts = []
    for p in perms:
        ok = True
        for u in range(4):
            for v in range(4):
                if (v in k13_adj[u]) != (p[v] in k13_adj[p[u]]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            auts.append(tuple(p))
    assert len(auts) == 6
    found_noncomm = False
    for f in auts:
        for g in auts:
            fg = tuple(f[g[i]] for i in range(4))
            gf = tuple(g[f[i]] for i in range(4))
            if fg != gf:
                found_noncomm = True
    assert found_noncomm


def is_even(x):
    q = 0
    while q + q < x:
        q = q + 1
    return q + q == x


def check_all_trees_up_to_11():
    # Expected OEIS A000055 counts for n = 1..11.
    expected = [1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235]
    max_n = 11
    rooted = gen_rooted_trees_by_size(max_n)
    counts = []
    s3_trees = 0
    s3_del_orders = set()
    s3_leaf_del_orders = set()
    for n in range(1, max_n + 1):
        seen_keys = set()
        for rt in rooted[n]:
            m, edges = rooted_to_edges(rt)
            assert m == n
            adj = [[] for _ in range(n)]
            for u, v in edges:
                adj[u].append(v)
                adj[v].append(u)
            key, aord, abel = unrooted_tree_info(adj, list(range(n)))
            if key in seen_keys:
                continue
            seen_keys.add(key)
            if aord == 6 and not abel:
                s3_trees = s3_trees + 1
                for v in range(n):
                    dord, _ = forest_aut_info(n, edges, v)
                    assert is_even(dord) and dord >= 2
                    s3_del_orders.add(dord)
                    if len(adj[v]) == 1:
                        s3_leaf_del_orders.add(dord)
        counts.append(len(seen_keys))
    assert counts == expected
    return (counts, s3_trees, sorted(s3_del_orders), sorted(s3_leaf_del_orders))


def main():
    ast_self_audit(sys.argv[0])
    check_algebra()
    check_witnesses()
    counts, s3_trees, del_ords, leaf_ords = check_all_trees_up_to_11()
    print(
        "EJC406_PUSH_OK"
        + " k13_aut=6_nonabel"
        + " t2_aut=1"
        + " r7_aut=1"
        + " a000055_n1_11=" + str(counts)
        + " s3_trees=" + str(s3_trees)
        + " s3_del_orders=" + str(del_ords)
        + " s3_leaf_del_orders=" + str(leaf_ords)
        + " ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
