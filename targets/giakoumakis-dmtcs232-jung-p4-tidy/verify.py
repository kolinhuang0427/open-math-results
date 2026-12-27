"""Pure-integer clean-room verification of the exact bottom-up IFF
characterization of Jung P4-tidy graphs (Giakoumakis, Roussel, and Thuillier,
DMTCS Vol. 1 (1997), pp. 17-41, Problem p. 39).

Purity contract:
- imports: ast, sys only
- arithmetic: Add, Sub, Mult only (zero floats, divisions, mods, powers, shifts, or bitwise ops)
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_augops = (ast.Add, ast.Sub)
    allowed_unops = (ast.Not, ast.USub)
    banned_names = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex constant forbidden")
        elif isinstance(node, ast.BinOp) and not isinstance(node.op, allowed_binops):
            raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and not isinstance(node.op, allowed_augops):
            raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and not isinstance(node.op, allowed_unops):
            raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Attribute) and node.attr == "open":
            raise AssertionError("Attribute open forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_names:
                raise AssertionError("Banned call: " + node.func.id)
            if node.func.id == "open":
                open_calls += 1
    imp_list = sorted(imports)
    if imp_list != ["ast", "sys"]:
        raise AssertionError("Unexpected imports: " + repr(imp_list))
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open call, got " + str(open_calls))
    return imp_list, nodes, open_calls


def div2_floor(x):
    q = 0
    while x >= 2:
        x -= 2
        q += 1
    return q


def ceil2(x):
    return div2_floor(x + 1)


def make_graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return n, [tuple(sorted(s)) for s in adj]


def disjoint_union(g1, g2):
    n1, a1 = g1
    n2, a2 = g2
    edges = []
    for u in range(n1):
        for v in a1[u]:
            if u < v:
                edges.append((u, v))
    for u in range(n2):
        for v in a2[u]:
            if u < v:
                edges.append((u + n1, v + n1))
    return make_graph(n1 + n2, edges)


def join_graphs(g1, g2):
    n1, a1 = g1
    n2, a2 = g2
    edges = []
    for u in range(n1):
        for v in a1[u]:
            if u < v:
                edges.append((u, v))
    for u in range(n2):
        for v in a2[u]:
            if u < v:
                edges.append((u + n1, v + n1))
    for u in range(n1):
        for v in range(n2):
            edges.append((u, v + n1))
    return make_graph(n1 + n2, edges)


def build_spider_h1(kind, sub, l):
    n = 2 * l + (1 if sub >= 2 else 0)
    edges = []
    for i in range(l):
        for j in range(i + 1, l):
            edges.append((i, j))
    for i in range(l):
        if kind == "urchin":
            edges.append((l + i, i))
        else:
            for j in range(l):
                if j != i:
                    edges.append((l + i, j))
    kp = list(range(l))
    ex = 2 * l
    if sub == 2:
        for u in range(l):
            if kind == "urchin":
                if u == 0:
                    edges.append((ex, u))
            else:
                if u != 0:
                    edges.append((ex, u))
    elif sub == 3:
        edges.append((l, ex))
        for u in range(l):
            if kind == "urchin":
                if u == 0:
                    edges.append((ex, u))
            else:
                if u != 0:
                    edges.append((ex, u))
    elif sub == 4:
        kp.append(ex)
        edges.append((0, ex))
        for u in range(l):
            if u != 0:
                edges.append((ex, u))
        if kind == "urchin":
            edges.append((ex, l))
        else:
            for i in range(1, l):
                edges.append((ex, l + i))
    elif sub == 5:
        kp.append(ex)
        for u in range(l):
            if u != 0:
                edges.append((ex, u))
        if kind == "urchin":
            edges.append((ex, l))
        else:
            for i in range(1, l):
                edges.append((ex, l + i))
    return make_graph(n, edges), tuple(kp)


def op2(h1_pair, h2):
    (n1, a1), kp = h1_pair
    if h2 is None:
        return n1, a1
    n2, a2 = h2
    edges = []
    for u in range(n1):
        for v in a1[u]:
            if u < v:
                edges.append((u, v))
    for u in range(n2):
        for v in a2[u]:
            if u < v:
                edges.append((u + n1, v + n1))
    for u in kp:
        for v in range(n2):
            edges.append((u, v + n1))
    return make_graph(n1 + n2, edges)


def count_components(adj, active):
    unseen = set(active)
    cc = 0
    while unseen:
        cc += 1
        start = unseen.pop()
        stack = [start]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
    return cc


def exact_scat(g):
    n, adj = g
    is_complete = True
    for u in range(n):
        if len(adj[u]) != n - 1:
            is_complete = False
            break
    if is_complete:
        return -n
    best = None
    rem = []

    def rec(i, k_removed):
        nonlocal best
        if i == n:
            if not rem:
                return
            cc = count_components(adj, rem)
            if cc >= 2:
                val = cc - k_removed
                if best is None or val > best:
                    best = val
            return
        rec(i + 1, k_removed + 1)
        rem.append(i)
        rec(i + 1, k_removed)
        rem.pop()

    rec(0, 0)
    return best


def exact_path_cover_possible(n, adj, k_lim, forced):
    all_v = frozenset(range(n))
    f_list = list(forced)
    f0 = f_list[0] if len(f_list) >= 1 else -1
    f1 = f_list[1] if len(f_list) >= 2 else -1
    memo = {}

    def fflag(v, d0, d1):
        return (1 if (d0 or v == f0) else 0), (1 if (d1 or v == f1) else 0)

    def ok_end(d0, d1):
        return (f0 < 0 or d0 == 1) and (f1 < 0 or d1 == 1)

    def dfs(rem, cur, rem_k, d0, d1):
        if not rem:
            nd0, nd1 = fflag(cur, d0, d1)
            return ok_end(nd0, nd1)
        key = (rem, cur, rem_k, d0, d1)
        if key in memo:
            return False
        if cur >= 0:
            for w in adj[cur]:
                if w in rem:
                    if dfs(rem - {w}, w, rem_k, d0, d1):
                        return True
            if rem_k > 0:
                nd0, nd1 = fflag(cur, d0, d1)
                for w in rem:
                    sd0, sd1 = fflag(w, nd0, nd1)
                    if dfs(rem - {w}, w, rem_k - 1, sd0, sd1):
                        return True
        else:
            if rem_k > 0:
                for w in rem:
                    sd0, sd1 = fflag(w, d0, d1)
                    if dfs(rem - {w}, w, rem_k - 1, sd0, sd1):
                        return True
        memo[key] = True
        return False

    return dfs(all_v, -1, k_lim, 0, 0)


def exact_ham(g):
    n, adj = g
    if n < 3:
        return False
    all_v = frozenset(range(n))
    adj0 = set(adj[0])
    memo = set()

    def dfs(rem, cur):
        if not rem:
            return cur in adj0
        key = (rem, cur)
        if key in memo:
            return False
        for w in adj[cur]:
            if w in rem:
                if dfs(rem - {w}, w):
                    return True
        memo.add(key)
        return False

    return dfs(all_v - {0}, 0)


def exact_ham_path_xy(n, adj, x, y):
    all_v = frozenset(range(n))
    memo = set()

    def dfs(rem, cur):
        if not rem:
            return cur == y
        key = (rem, cur)
        if key in memo:
            return False
        for w in adj[cur]:
            if w in rem:
                if dfs(rem - {w}, w):
                    return True
        memo.add(key)
        return False

    return dfs(all_v - {x}, x)


def exact_min_cov(n, adj, forced, lo=1):
    k = lo
    while k <= n:
        if exact_path_cover_possible(n, adj, k, forced):
            return k
        k += 1
    raise AssertionError("unreachable")


def exact_tuple(g, vertex_reps=None, pair_reps=None):
    n, adj = g
    s = exact_scat(g)
    r = exact_min_cov(n, adj, (), 1)
    vs = list(range(n)) if vertex_reps is None else vertex_reps
    r1 = r
    for x in vs:
        val = exact_min_cov(n, adj, (x,), r)
        if val > r1:
            r1 = val
    if n == 1:
        r2 = 1
        hc = True
    else:
        ps = (
            [(i, j) for i in range(n) for j in range(i + 1, n)]
            if pair_reps is None
            else pair_reps
        )
        r2 = r1
        for x, y in ps:
            val = exact_min_cov(n, adj, (x, y), r1)
            if val > r2:
                r2 = val
        hc = True
        for x, y in ps:
            if not exact_ham_path_xy(n, adj, x, y):
                hc = False
                break
        if hc != (r2 == 1):
            raise AssertionError("hc vs r2==1 mismatch")
    hm = exact_ham(g)
    jung = (r == max(1, s)) and (s != 0 or hm) and (s >= 0 or hc)
    return (n, s, r, r1, r2, hm, hc, jung)


def is_jung_from_tuple(t):
    _, s, r, _, _, hm, hc = t
    return (r == max(1, s)) and (s != 0 or hm) and (s >= 0 or hc)


def spider_pair_reps(kind, sub, l, h2):
    g = op2(build_spider_h1(kind, sub, l), h2)
    n, _ = g
    n1 = 2 * l + (1 if sub >= 2 else 0)
    keep = set()
    for v in (0, 1, 2):
        if v < l:
            keep.add(v)
            keep.add(l + v)
    if sub >= 2:
        keep.add(2 * l)
    for v in range(n1, n):
        keep.add(v)
    kl = sorted(keep)
    vs = list(kl)
    ps = [(kl[i], kl[j]) for i in range(len(kl)) for j in range(i + 1, len(kl))]
    return g, vs, ps


def eval_leaf():
    return (1, -1, 1, 1, 1, False, True)


def eval_parallel(ts):
    n = sum(t[0] for t in ts)
    s = sum(max(1, t[1]) for t in ts)
    r = sum(t[2] for t in ts)
    d1 = [t[3] - t[2] for t in ts]
    d2 = [t[4] - t[2] for t in ts]
    r1 = r + max(d1)
    best_r2_inc = max(d2)
    for i in range(len(ts)):
        for j in range(i + 1, len(ts)):
            cand = d1[i] + d1[j]
            if cand > best_r2_inc:
                best_r2_inc = cand
    r2 = r + best_r2_inc
    return (n, s, r, r1, r2, False, False)


def eval_series(ts):
    total_n = sum(t[0] for t in ts)
    s = max(t[1] - (total_n - t[0]) for t in ts)
    r = max([1] + [t[2] - (total_n - t[0]) for t in ts])
    hm = (total_n >= 3) and all(t[2] <= (total_n - t[0]) for t in ts)
    r1_terms = [r]
    r2_terms = []
    for t in ts:
        ni, ri, r1i, r2i = t[0], t[2], t[3], t[4]
        oi = total_n - ni
        r1_terms.append(r1i - oi)
        r1_terms.append(ri - oi + 1)
        if ni >= 2:
            r2_terms.append(r2i - oi)
        r2_terms.append(r1i - oi + 1)
        if oi >= 2:
            r2_terms.append(ri - oi + 2)
    r1 = max(r1_terms)
    r2 = max([r1] + r2_terms)
    hc = (total_n >= 2) and (r2 == 1)
    return (total_n, s, r, r1, r2, hm, hc)


def eval_case32(kind, sub, l, t2):
    n1 = 2 * l + (1 if sub >= 2 else 0)
    if t2 is None:
        n = n1
        if kind == "urchin":
            if sub in (1, 3):
                return (n, 1, ceil2(l), ceil2(l + 1), 1 + ceil2(l), False, False)
            if sub == 2:
                return (n, 2, ceil2(l + 1), 2 + ceil2(l - 1), 2 + ceil2(l), False, False)
            if sub == 4:
                r2 = 2 if l == 2 else max(3, ceil2(l + 1))
                return (n, 1, div2_floor(l), max(2, ceil2(l)), r2, False, False)
            if sub == 5:
                r2 = 3 if l == 2 else max(3, ceil2(l + 1))
                return (n, 1, div2_floor(l), max(2, ceil2(l)), r2, False, False)
        else:
            if sub in (1, 3):
                return (n, 0, 1, 1, 2, True, False)
            if sub == 2:
                return (n, 1, 1, 2, 3, False, False)
            if sub in (4, 5):
                if l == 3:
                    return (n, 0, 1, 1, 2, True, False)
                return (n, -1, 1, 1, 1, True, True)
    n2, s2, p = t2[0], t2[1], t2[2]
    n = n1 + n2
    if kind == "urchin":
        if sub in (1, 3):
            return (
                n,
                max(1, s2),
                max(p, ceil2(l)),
                max(p + 1, ceil2(l + 1)),
                max(p + 2, 1 + ceil2(l)),
                False,
                False,
            )
        if sub == 2:
            return (
                n,
                max(1, s2) + 1,
                max(p + 1, ceil2(l + 1)),
                max(p + 2, 2 + ceil2(l - 1)),
                max(p + 3, 2 + ceil2(l)),
                False,
                False,
            )
        if sub in (4, 5):
            r2 = max(p + 1, 2) if l == 2 else max(p + 1, 3, ceil2(l + 1))
            return (
                n,
                max(1, s2 - 1),
                max(1, p - 1, div2_floor(l)),
                max(p, 2, ceil2(l)),
                r2,
                False,
                False,
            )
    else:
        if sub in (1, 3):
            return (n, max(1, s2), p, p + 1, p + 2, False, False)
        if sub == 2:
            return (n, max(1, s2) + 1, p + 1, p + 2, p + 3, False, False)
        if sub in (4, 5):
            s = max(1, s2) - 1
            r = max(1, p - 1)
            r1 = max(1, p)
            r2 = max(2, p + 1)
            hm = p == 1
            return (n, s, r, r1, r2, hm, False)
    raise AssertionError("invalid case32")


def main():
    imp_list, nodes, open_calls = ast_self_audit(sys.argv[0])
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(imp_list)
        + " binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] open_calls="
        + str(open_calls)
        + " nodes="
        + str(nodes)
    )

    k1 = make_graph(1, [])
    k2 = make_graph(2, [(0, 1)])
    s2 = make_graph(2, [])
    k3 = make_graph(3, [(0, 1), (1, 2), (0, 2)])
    p3 = make_graph(3, [(0, 1), (1, 2)])
    s3 = make_graph(3, [])
    p4 = make_graph(4, [(0, 1), (1, 2), (2, 3)])
    c4 = make_graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    p5 = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4)])
    co_p5 = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4)])
    c5 = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    bull = make_graph(5, [(0, 1), (1, 2), (2, 0), (0, 3), (1, 4)])
    sun3 = make_graph(6, [(0, 1), (1, 2), (2, 0), (0, 3), (1, 4), (2, 5)])
    k1_k2 = disjoint_union(k1, k2)
    k2_k2 = disjoint_union(k2, k2)
    p3_k1 = disjoint_union(p3, k1)
    k1_k3 = disjoint_union(k1, k3)

    base = [
        ("K1", k1),
        ("K2", k2),
        ("S2", s2),
        ("K3", k3),
        ("P3", p3),
        ("S3", s3),
        ("P4", p4),
        ("C4", c4),
        ("P5", p5),
        ("coP5", co_p5),
        ("C5", c5),
        ("bull", bull),
        ("3-sun", sun3),
        ("K1+K2", k1_k2),
        ("K2+K2", k2_k2),
        ("P3+K1", p3_k1),
        ("K1+K3", k1_k3),
    ]
    base_map = dict(base)
    base_t = {}
    for name, g in base:
        base_t[name] = exact_tuple(g)[:7]

    # Explicit checks of Case 3.1 errata fixes (s(coP5) == s(C5) == 0) and leaf
    assert eval_leaf() == base_t["K1"]
    assert base_t["P5"] == (5, 1, 1, 2, 3, False, False)
    assert base_t["coP5"] == (5, 0, 1, 1, 2, True, False)
    assert base_t["C5"] == (5, 0, 1, 1, 2, True, False)
    assert base_t["3-sun"] == (6, 1, 2, 2, 3, False, False)
    # Explicit check of Case 1/2 swap erratum: s(K2 + K2) == 2 and rho(K2 v K2) == 1
    assert eval_parallel([base_t["K2"], base_t["K2"]]) == (4, 2, 2, 2, 2, False, False)
    assert eval_series([base_t["K2"], base_t["K2"]]) == (4, -4, 1, 1, 1, True, True)

    u2_ok = 0
    s2_ok = 0
    for i in range(len(base)):
        n1_name, g1 = base[i]
        t1 = base_t[n1_name]
        for j in range(i, len(base)):
            n2_name, g2 = base[j]
            t2 = base_t[n2_name]
            if g1[0] + g2[0] > 7:
                continue
            gu = disjoint_union(g1, g2)
            assert eval_parallel([t1, t2]) == exact_tuple(gu)[:7]
            u2_ok += 1
            gs = join_graphs(g1, g2)
            assert eval_series([t1, t2]) == exact_tuple(gs)[:7]
            s2_ok += 1

    triples = [
        ("K1", "K1", "K1"),
        ("S2", "K1", "K1"),
        ("P3", "K1", "K1"),
        ("S3", "K1", "K2"),
        ("P3+K1", "K1", "K1"),
        ("K2", "K2", "K1"),
        ("S2", "S2", "K1"),
        ("P3", "K1", "K2"),
        ("S2", "K1", "K2"),
        ("C4", "K1", "K1"),
        ("S3", "S2", "K1"),
        ("K1+K2", "K1", "K1"),
        ("K1+K2", "S2", "K1"),
        ("K1+K2", "K2", "K1"),
        ("P4", "K1", "K1"),
        ("K3", "K1", "K1"),
        ("S3", "K1", "K1"),
        ("K1+K3", "K1", "K1"),
        ("K2+K2", "K1", "K1"),
        ("P3+K1", "S2", "K1"),
        ("P3+K1", "K2", "K1"),
        ("C4", "S2", "K1"),
        ("P3", "S2", "S2"),
        ("P3", "K2", "K2"),
    ]
    u3_ok = 0
    s3_ok = 0
    for a, b, c in triples:
        ga, gb, gc = base_map[a], base_map[b], base_map[c]
        ta, tb, tc = base_t[a], base_t[b], base_t[c]
        gu = disjoint_union(disjoint_union(ga, gb), gc)
        assert eval_parallel([ta, tb, tc]) == exact_tuple(gu)[:7]
        u3_ok += 1
        gs = join_graphs(join_graphs(ga, gb), gc)
        assert eval_series([ta, tb, tc]) == exact_tuple(gs)[:7]
        s3_ok += 1

    h2_cands = [
        ("empty", None, None),
        ("K1", k1, base_t["K1"]),
        ("K2", k2, base_t["K2"]),
        ("S2", s2, base_t["S2"]),
        ("K3", k3, base_t["K3"]),
        ("P3", p3, base_t["P3"]),
        ("S3", s3, base_t["S3"]),
        ("K1+K2", k1_k2, base_t["K1+K2"]),
        ("P3+K1", p3_k1, base_t["P3+K1"]),
    ]
    c32_ok = 0
    for kind in ("urchin", "starfish"):
        l_vals = (2, 3, 4) if kind == "urchin" else (3, 4)
        for sub in (1, 2, 3, 4, 5):
            for l in l_vals:
                n1 = 2 * l + (1 if sub >= 2 else 0)
                for h2_name, h2_g, h2_t in h2_cands:
                    n2 = 0 if h2_g is None else h2_g[0]
                    tot = n1 + n2
                    allow = (
                        (tot <= 8)
                        or (tot == 9 and h2_g is None)
                        or (tot == 9 and l == 3 and h2_name in ("K1", "K2", "S2"))
                    )
                    if not allow:
                        continue
                    g, vs, ps = spider_pair_reps(kind, sub, l, h2_g)
                    pred = eval_case32(kind, sub, l, h2_t)
                    act = exact_tuple(g, vertex_reps=vs, pair_reps=ps)[:7]
                    assert pred == act, (kind, sub, l, h2_name, pred, act)
                    c32_ok += 1

    # Explicit witnesses for omitted subcases 3.2.1.5 / 3.2.2.5 and non-Jung children
    t_sun3 = base_t["3-sun"]
    t_sun3_k1 = eval_series([t_sun3, eval_leaf()])
    w_u4_empty = eval_case32("urchin", 4, 2, None)
    w_u5_empty = eval_case32("urchin", 5, 2, None)
    assert w_u4_empty[4] == 2 and w_u5_empty[4] == 3
    w_u4_sun3 = eval_case32("urchin", 4, 2, t_sun3)
    w_u5_sun3 = eval_case32("urchin", 5, 2, t_sun3)
    w_s4_sun3 = eval_case32("starfish", 4, 3, t_sun3)
    w_s5_sun3 = eval_case32("starfish", 5, 3, t_sun3)
    w_s4_sun3k1 = eval_case32("starfish", 4, 3, t_sun3_k1)
    w_s5_sun3k1 = eval_case32("starfish", 5, 3, t_sun3_k1)
    w_s5_l4 = eval_case32("starfish", 5, 4, None)
    assert is_jung_from_tuple(w_u4_sun3) is True
    assert is_jung_from_tuple(w_u5_sun3) is True
    assert is_jung_from_tuple(w_s4_sun3) is False
    assert is_jung_from_tuple(w_s5_sun3) is False
    assert is_jung_from_tuple(w_s4_sun3k1) is True
    assert is_jung_from_tuple(w_s5_sun3k1) is True
    assert is_jung_from_tuple(w_s5_l4) is True

    # Direct witness Hamiltonian path in urchin(l=2, sub=5) °2 3-sun (11 vertices)
    g_u5_s3 = op2(build_spider_h1("urchin", 5, 2), sun3)
    wit = [3, 1, 8, 5, 6, 9, 0, 2, 4, 10, 7]
    assert len(wit) == 11 and len(set(wit)) == 11
    adj_u5_s3 = g_u5_s3[1]
    for i in range(10):
        assert wit[i + 1] in adj_u5_s3[wit[i]]

    # Direct witness Hamiltonian cycle in starfish(l=3, sub=5) °2 (3-sun v K1) (14 vertices)
    g_s5_s3k1 = op2(build_spider_h1("starfish", 5, 3), join_graphs(sun3, k1))
    cyc = [6, 10, 7, 8, 11, 13, 9, 12, 2, 3, 1, 5, 0, 4]
    assert len(cyc) == 14 and len(set(cyc)) == 14
    adj_s5_s3k1 = g_s5_s3k1[1]
    for i in range(14):
        nxt = i + 1 if i + 1 < 14 else 0
        assert cyc[nxt] in adj_s5_s3k1[cyc[i]]

    # 4 nested multi-level composition checks
    nest1_g = join_graphs(op2(build_spider_h1("starfish", 1, 3), None), k1)
    assert eval_series([eval_case32("starfish", 1, 3, None), eval_leaf()]) == exact_tuple(nest1_g)[:7]
    nest2_g = disjoint_union(op2(build_spider_h1("urchin", 5, 2), k2), k1)
    assert eval_parallel([eval_case32("urchin", 5, 2, base_t["K2"]), eval_leaf()]) == exact_tuple(nest2_g)[:7]
    nest3_g = join_graphs(op2(build_spider_h1("urchin", 4, 2), k1), k2)
    assert eval_series([eval_case32("urchin", 4, 2, eval_leaf()), base_t["K2"]]) == exact_tuple(nest3_g)[:7]
    g4, vs4, ps4 = spider_pair_reps("urchin", 5, 2, join_graphs(s2, k1))
    nest4_t = eval_case32("urchin", 5, 2, eval_series([base_t["S2"], eval_leaf()]))
    assert nest4_t == exact_tuple(g4, vertex_reps=vs4, pair_reps=ps4)[:7]

    print(
        "CLEAN_GIAKOUMAKIS97_JUNG_P4TIDY_OK base=17 u2="
        + str(u2_ok)
        + " s2="
        + str(s2_ok)
        + " u3="
        + str(u3_ok)
        + " s3="
        + str(s3_ok)
        + " c32="
        + str(c32_ok)
        + " nested=4"
    )
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
