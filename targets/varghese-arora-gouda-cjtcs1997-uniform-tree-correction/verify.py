import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    banned = {
        "float",
        "complex",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "divmod",
        "__import__",
    }
    open_calls = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("bad import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            if type(node.op).__name__ not in ("Add", "Sub", "Mult"):
                raise AssertionError("bad binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.UnaryOp):
            if type(node.op).__name__ not in ("Not", "USub"):
                raise AssertionError("bad unop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("bad constant type")
        elif isinstance(node, ast.Name) and node.id in banned:
            raise AssertionError("banned name: " + node.id)
        elif isinstance(node, ast.Attribute) and node.attr in banned.union({"open"}):
            raise AssertionError("banned attr: " + node.attr)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls.append(node.lineno)
    if len(open_calls) != 1:
        raise AssertionError("expected 1 open call")
    return nodes


def peeling_heights(adj):
    n = len(adj)
    if n == 1:
        return (0,), 0
    alive = set(range(n))
    layer = [0] * n
    k = 0
    while alive:
        leaves = []
        for u in alive:
            deg = 0
            for v in adj[u]:
                if v in alive:
                    deg = deg + 1
            if deg <= 1:
                leaves.append(u)
        for u in leaves:
            layer[u] = k
            alive.remove(u)
        if alive:
            k = k + 1
    return tuple(layer), k


def kpbg_target(u, h_state, adj, cap):
    if len(adj[u]) <= 1:
        return 0
    vals = sorted([h_state[v] for v in adj[u]], reverse=True)
    nxt = 1 + vals[1]
    if nxt > cap:
        return cap
    return nxt


def all_tuples(size, vals):
    res = [()]
    for _ in range(size):
        nxt = []
        for t in res:
            for v in vals:
                nxt.append(t + (v,))
        res = nxt
    return res


def check_kpbg_exhaustive(adj, cap):
    n = len(adj)
    true_h, r_val = peeling_heights(adj)
    assert cap >= r_val
    states = all_tuples(n, list(range(cap + 1)))
    fps = []
    adj_s = {}
    for s in states:
        outs = []
        for u in range(n):
            t = kpbg_target(u, s, adj, cap)
            if t != s[u]:
                ns = list(s)
                ns[u] = t
                outs.append(tuple(ns))
        if not outs:
            fps.append(s)
        adj_s[s] = outs
    assert fps == [true_h], "bad fps: " + str(fps) + " want " + str(true_h)
    color = {}
    for start in states:
        if color.get(start, 0) != 0:
            continue
        stack = [(start, 0)]
        color[start] = 1
        while stack:
            cur, idx = stack[-1]
            if idx < len(adj_s[cur]):
                stack[-1] = (cur, idx + 1)
                nxt = adj_s[cur][idx]
                c = color.get(nxt, 0)
                if c == 1:
                    raise AssertionError("central cycle found: " + str((cur, nxt)))
                if c == 0:
                    color[nxt] = 1
                    stack.append((nxt, 0))
            else:
                color[cur] = 2
                stack.pop()
    max_sync_r = 0
    for s in states:
        cur = s
        steps = 0
        while cur != true_h:
            cur = tuple(kpbg_target(u, cur, adj, cap) for u in range(n))
            steps = steps + 1
            assert steps <= r_val + 1, "sync exceeded R+1"
        if steps > max_sync_r:
            max_sync_r = steps
    return r_val, max_sync_r, len(states)


def compute_parent(u, h_st, r_st, adj):
    gt = [v for v in adj[u] if h_st[v] > h_st[u]]
    if len(gt) == 1:
        return gt[0]
    eq = [v for v in adj[u] if h_st[v] == h_st[u]]
    if not gt and len(eq) == 1:
        v = eq[0]
        if r_st[u] == 0 and r_st[v] == 1:
            return v
    return None


def arc_consistency_exact(adj, root, dom, edge_pred):
    """Compute bottom-up A_u, top-down B_u using 1-hop p/d, and match brute-force L'."""
    n = len(adj)
    parent = [None] * n
    deg = [len(adj[u]) for u in range(n)]
    children = [[] for _ in range(n)]
    order = [root]
    seen = {root}
    idx = 0
    while idx < len(order):
        u = order[idx]
        idx = idx + 1
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                parent[v] = u
                children[u].append(v)
                order.append(v)

    a_sets = [set() for _ in range(n)]
    for u in reversed(order):
        acc = set()
        for x in dom:
            ok = True
            for w in children[u]:
                found = False
                for y in a_sets[w]:
                    if edge_pred(y, x, parent[w] is None, parent[u] is None, deg[w], deg[u]):
                        found = True
                        break
                if not found:
                    ok = False
                    break
            if ok:
                acc.add(x)
        a_sets[u] = acc

    b_sets = [set() for _ in range(n)]
    for u in order:
        if parent[u] is None:
            b_sets[u] = set(a_sets[u])
        else:
            p = parent[u]
            acc = set()
            for x in a_sets[u]:
                for y in b_sets[p]:
                    if edge_pred(x, y, parent[u] is None, parent[p] is None, deg[u], deg[p]):
                        acc.add(x)
                        break
            b_sets[u] = acc

    proj = [set() for _ in range(n)]
    lprime = []
    for assign in all_tuples(n, dom):
        ok = True
        for u in range(n):
            if parent[u] is not None:
                p = parent[u]
                if not edge_pred(assign[u], assign[p], parent[u] is None, parent[p] is None, deg[u], deg[p]):
                    ok = False
                    break
        if ok:
            lprime.append(assign)
            for u in range(n):
                proj[u].add(assign[u])

    assert lprime, "empty L'"
    for u in range(n):
        assert b_sets[u] == proj[u], "B_u mismatch at " + str(u) + ": " + str(b_sets[u]) + " vs " + str(proj[u])
    return parent, children, a_sets, b_sets, len(lprime)


def correct_enabled(u, loc_ok, p, d, b_set, x, edge_pred):
    """Exact Correct_u guard including transient (exists a in B_u : (a, x_v) in L_{u,v})."""
    if not loc_ok or not b_set[u] or p[u] is None:
        return False
    v = p[u]
    if x[u] not in b_set[u] or x[v] not in b_set[v]:
        return False
    if edge_pred(x[u], x[v], p[u] is None, p[v] is None, d[u], d[v]):
        return False
    return any(edge_pred(val, x[v], p[u] is None, p[v] is None, d[u], d[v]) for val in b_set[u])


def simulate_tpp(adj, cap, dom, edge_pred, init_h, init_r, init_p, init_d, init_a, init_b, init_x, normal_step_fn=None):
    """Simulate 7-variable uniform T++ in interleaved (central) order with strictly 1-hop reads."""
    n = len(adj)
    h = list(init_h)
    r = list(init_r)
    p = list(init_p)
    d = list(init_d)
    a_set = [frozenset(s) for s in init_a]
    b_set = [frozenset(s) for s in init_b]
    x = list(init_x)

    def exp_ab(u):
        ch_u = [v for v in adj[u] if p[v] == u]
        ea = set()
        for val in dom:
            ok = True
            for w in ch_u:
                if not any(edge_pred(y, val, p[w] is None, p[u] is None, d[w], d[u]) for y in a_set[w]):
                    ok = False
                    break
            if ok:
                ea.add(val)
        if p[u] is None:
            eb = set(ea)
        else:
            pu = p[u]
            eb = {val for val in ea if any(edge_pred(val, y, p[u] is None, p[pu] is None, d[u], d[pu]) for y in b_set[pu])}
        return frozenset(ea), frozenset(eb), ch_u

    def local_ok(u):
        if d[u] != len(adj[u]):
            return False
        if h[u] != kpbg_target(u, h, adj, cap):
            return False
        gt = [v for v in adj[u] if h[v] > h[u]]
        eq = [v for v in adj[u] if h[v] == h[u]]
        if not gt and len(eq) == 1 and r[u] == r[eq[0]]:
            return False
        if p[u] != compute_parent(u, h, r, adj):
            return False
        ea, eb, _ = exp_ab(u)
        return a_set[u] == ea and b_set[u] == eb

    def in_lprime():
        true_h, _ = peeling_heights(adj)
        if tuple(h) != true_h:
            return False
        roots = [u for u in range(n) if p[u] is None]
        if len(roots) != 1:
            return False
        for u in range(n):
            if not local_ok(u):
                return False
            if x[u] not in b_set[u]:
                return False
            if p[u] is not None:
                v = p[u]
                if not edge_pred(x[u], x[v], p[u] is None, p[v] is None, d[u], d[v]):
                    return False
        return True

    _, r_val = peeling_heights(adj)
    max_rounds = 4 * r_val + 12
    t_lp = None
    for rnd in range(1, max_rounds + 1):
        for u in range(n):
            d[u] = len(adj[u])
            h[u] = kpbg_target(u, h, adj, cap)
            gt = [v for v in adj[u] if h[v] > h[u]]
            eq = [v for v in adj[u] if h[v] == h[u]]
            if not gt and len(eq) == 1 and r[u] == r[eq[0]]:
                r[u] = 1 - r[u]
            p[u] = compute_parent(u, h, r, adj)
            ea, eb, ch_u = exp_ab(u)
            a_set[u] = ea
            b_set[u] = eb
            loc = local_ok(u)
            if loc and b_set[u]:
                if x[u] not in b_set[u]:
                    x[u] = sorted(b_set[u])[0]
                elif correct_enabled(u, loc, p, d, b_set, x, edge_pred):
                    v = p[u]
                    cands = [val for val in sorted(b_set[u]) if edge_pred(val, x[v], p[u] is None, p[v] is None, d[u], d[v])]
                    x[u] = cands[0]
                elif normal_step_fn is not None:
                    if all(x[v] in b_set[v] for v in adj[u]):
                        if all(
                            edge_pred(x[u], x[v], p[u] is None, p[v] is None, d[u], d[v])
                            if p[u] == v
                            else edge_pred(x[v], x[u], p[v] is None, p[u] is None, d[v], d[u])
                            for v in adj[u]
                        ):
                            nx = normal_step_fn(u, x, p, ch_u)
                            if nx is not None:
                                x[u] = nx
        if t_lp is None and in_lprime():
            t_lp = rnd
            break
    assert t_lp is not None, "failed to reach L' in " + str(max_rounds) + " rounds"
    assert t_lp <= 4 * r_val + 9, "exceeded 4R+9: " + str(t_lp) + " > " + str(4 * r_val + 9)
    return t_lp, h, r, p, b_set, x


def reset_pred(xc, xp, root_c, root_p, deg_c, deg_p):
    mc, bc = xc
    mp, bp = xp
    if mp != "reset":
        return mc != "reset" and bc == bp
    return (mc != "reset" and bc != bp) or (bc == bp)


def reset_normal(u, x, p_arr, ch_u):
    mu, bu = x[u]
    if mu == "normal" and any(x[w][0] == "init" for w in ch_u):
        return ("init", bu)
    if mu == "init" and p_arr[u] is None:
        return ("reset", 1 - bu)
    if mu != "reset" and p_arr[u] is not None:
        mp, bp = x[p_arr[u]]
        if mp == "reset" and bp != bu:
            return ("reset", 1 - bu)
    if mu == "reset" and all(x[w][0] == "normal" and x[w][1] == bu for w in ch_u):
        return ("normal", bu)
    return None


def main():
    nodes = ast_self_audit(sys.argv[0])

    # 1. Exhaustive KPBG94 verification (central acyclicity + unique fixed point + sync <= R+1)
    p1 = [[]]
    p2 = [[1], [0]]
    p3 = [[1], [0, 2], [1]]
    p4 = [[1], [0, 2], [1, 3], [2]]
    p5 = [[1], [0, 2], [1, 3], [2, 4], [3]]
    k13 = [[1, 2, 3], [0], [0], [0]]
    ext1 = [[1], [0, 2, 4, 5], [1, 3], [2], [1], [1]]
    ext2 = [[1], [0, 2, 5], [1, 3], [2, 4], [3], [1]]
    kpbg_ok = 0
    total_states = 0
    for adj, cap in [(p1, 1), (p2, 2), (p3, 2), (p4, 3), (p5, 3), (k13, 2), (ext1, 2), (ext2, 2)]:
        _, _, st_cnt = check_kpbg_exhaustive(adj, cap)
        kpbg_ok = kpbg_ok + 1
        total_states = total_states + st_cnt

    # 2. Exhaustive 1-bit BreakTie check on all 4 bicenter rank pairs
    for r1 in (0, 1):
        for r2 in (0, 1):
            rr = [r1, r2]
            if rr[0] == rr[1]:
                rr[0] = 1 - rr[0]
            assert rr[0] != rr[1]
            assert (compute_parent(0, [0, 0], rr, p2) is None) != (compute_parent(1, [0, 0], rr, p2) is None)

    # 3. Exact arc-consistency A_u, B_u == brute-force L' projection
    def chain_pred(xc, xp, root_c, root_p, deg_c, deg_p):
        return (xc, xp) in ((0, 1), (1, 2), (2, 3))

    def asym_root_deg_pred(xc, xp, root_c, root_p, deg_c, deg_p):
        if root_p:
            return (xc, xp) in ((0, 2), (1, 2), (2, 3))
        if deg_c == 1:
            return (xc, xp) in ((0, 0), (1, 1), (0, 1))
        return (xc, xp) in ((0, 1), (1, 2), (2, 2))

    ac_checks = 0
    for adj, root, dom, pred in [
        (p1, 0, [0, 1], chain_pred),
        (p5, 2, [0, 1, 2, 3], chain_pred),
        (p4, 1, [0, 1, 2, 3], chain_pred),
        (p4, 2, [0, 1, 2, 3], chain_pred),
        (ext1, 1, [0, 1, 2, 3], chain_pred),
        (ext2, 2, [0, 1, 2, 3], chain_pred),
        (ext2, 2, [0, 1, 2, 3], asym_root_deg_pred),
    ]:
        arc_consistency_exact(adj, root, dom, pred)
        ac_checks = ac_checks + 1

    # 4. Transient Correct_u empty-effect guard test (before tau_B)
    def eq_pred(xc, xp, root_c, root_p, deg_c, deg_p):
        return xc == xp

    assert not correct_enabled(
        u=0,
        loc_ok=True,
        p=[1, None],
        d=[1, 1],
        b_set=[frozenset((0,)), frozenset((1,))],
        x=[0, 1],
        edge_pred=eq_pred,
    )
    # When B_0 contains a valid match (0 and 1), Correct_u IS enabled
    assert correct_enabled(
        u=0,
        loc_ok=True,
        p=[1, None],
        d=[1, 1],
        b_set=[frozenset((0, 1)), frozenset((1,))],
        x=[0, 1],
        edge_pred=eq_pred,
    )

    # 5. End-to-end 7-variable T++ simulation from corrupted states (incl. cyclic p_u)
    def col2_pred(xc, xp, root_c, root_p, deg_c, deg_p):
        return xc != xp

    t1, _, _, _, _, x1 = simulate_tpp(
        p4, 3, [0, 1], col2_pred,
        init_h=[3, 3, 3, 3], init_r=[1, 1, 1, 1], init_p=[1, 2, 3, 0], init_d=[9, 9, 9, 9],
        init_a=[[], [0], [], [1]], init_b=[[0], [], [1], []], init_x=[0, 0, 0, 0],
    )
    assert x1[0] != x1[1] and x1[1] != x1[2] and x1[2] != x1[3]

    t2, _, _, _, _, x2 = simulate_tpp(
        p5, 4, [0, 1, 2, 3], chain_pred,
        init_h=[4, 0, 0, 4, 4], init_r=[0, 0, 0, 0, 0], init_p=[None, None, 1, 2, 3], init_d=[0, 0, 0, 0, 0],
        init_a=[[3], [3], [0], [0], [3]], init_b=[[3], [3], [0], [0], [3]], init_x=[3, 3, 0, 0, 3],
    )
    assert x2[0] < x2[1] and x2[1] < x2[2] and x2[3] < x2[2] and x2[4] < x2[3]

    reset_dom = [("init", 0), ("init", 1), ("normal", 0), ("normal", 1), ("reset", 0), ("reset", 1)]
    t3, _, _, _, _, _ = simulate_tpp(
        p4, 3, reset_dom, reset_pred,
        init_h=[3, 3, 0, 3], init_r=[0, 1, 1, 0], init_p=[None, 0, 3, None], init_d=[5, 5, 5, 5],
        init_a=[[], [], [("reset", 0)], []], init_b=[[("reset", 1)]] * 4,
        init_x=[("reset", 0), ("normal", 1), ("reset", 1), ("init", 0)],
        normal_step_fn=reset_normal,
    )
    t4, _, _, p_r2, _, _ = simulate_tpp(
        ext2, 3, reset_dom, reset_pred,
        init_h=[3, 0, 0, 3, 3, 3], init_r=[1, 1, 1, 1, 1, 1], init_p=[None] * 6, init_d=[0] * 6,
        init_a=[[]] * 6, init_b=[[]] * 6,
        init_x=[("reset", 0), ("normal", 1), ("init", 0), ("reset", 1), ("normal", 0), ("init", 1)],
        normal_step_fn=reset_normal,
    )
    # Full reset wave on stabilized ext2 (root=2), preserving L_{u,p_u} after every move
    root2 = [u for u in range(6) if p_r2[u] is None][0]
    assert root2 == 2
    ch2 = [[v for v in ext2[u] if p_r2[v] == u] for u in range(6)]
    xr = [("normal", 0)] * 6
    xr[0] = ("init", 0)
    saw_reset = set()
    for _ in range(30):
        for u in range(6):
            nx = reset_normal(u, xr, p_r2, ch2[u])
            if nx is not None:
                xr[u] = nx
                if nx[0] == "reset":
                    saw_reset.add(u)
            if p_r2[u] is not None:
                v = p_r2[u]
                assert reset_pred(xr[u], xr[v], p_r2[u] is None, p_r2[v] is None, len(ext2[u]), len(ext2[v]))
        if len(saw_reset) == 6 and all(m == "normal" and b == 1 for m, b in xr):
            break
    assert len(saw_reset) == 6 and all(m == "normal" and b == 1 for m, b in xr)

    # 6. Simultaneous distributed daemon impossibility on K_2 (2-coloring, all 16 deterministic 2-state rules)
    for mask in range(16):
        rem = mask
        tbl = {}
        for me in (0, 1):
            for nb in (0, 1):
                half = 0
                while half + half + 1 < rem:
                    half = half + 1
                tbl[(me, nb)] = rem - (half + half)
                rem = half
        s0, s1 = 0, 0
        for _ in range(10):
            ns0 = tbl[(s0, s1)]
            ns1 = tbl[(s1, s0)]
            s0, s1 = ns0, ns1
            assert s0 == s1

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " | KPBG_TREES="
        + str(kpbg_ok)
        + " KPBG_STATES="
        + str(total_states)
        + " | AC_CHECKS="
        + str(ac_checks)
        + " | TRANSIENT_GUARD_OK=1 | TPP_ROUNDS="
        + str(t1)
        + ","
        + str(t2)
        + ","
        + str(t3)
        + ","
        + str(t4)
        + " | RESET_WAVE_OK=1 K2_SYNC_RULES_FAIL=16 | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
