import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    banned_names = {
        "eval", "exec", "compile", "__import__", "float", "complex",
        "pow", "input", "breakpoint", "globals", "locals", "vars",
    }
    banned_attrs = {
        "system", "popen", "urlopen", "Request", "socket", "randint",
        "random", "sqrt", "exp", "log", "truediv",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                fconsts += 1
            elif isinstance(node.value, complex):
                cconsts += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    open_calls += 1
                elif node.func.id in banned_names:
                    bad_names += 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in banned_attrs:
                    bad_attr += 1
    assert imports == {"ast", "sys"}, imports
    for forbidden in ("Div", "FloorDiv", "Mod", "Pow"):
        assert forbidden not in binops and forbidden not in augops, (
            forbidden, binops, augops
        )
    assert fconsts == 0 and cconsts == 0, (fconsts, cconsts)
    assert open_calls == 1 and bad_attr == 0 and bad_names == 0
    print(
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} "
        f"binops={sorted(binops)} augops={sorted(augops)} unops={sorted(unops)} "
        f"fconsts={fconsts} cconsts={cconsts} open_calls={open_calls} "
        f"bad_attr={bad_attr} bad_names={bad_names}"
    )


def all_perms(n):
    out = []
    used = [False] * (n + 1)
    buf = [0] * n

    def gen(d):
        if d == n:
            out.append(tuple(buf))
            return
        v = 1
        while v <= n:
            if not used[v]:
                used[v] = True
                buf[d] = v
                gen(d + 1)
                used[v] = False
            v += 1

    gen(0)
    return out


def check_lemma1():
    ok = 0
    for p in all_perms(3):
        x, y, z = p
        btw = (x < y < z) or (z < y < x)
        nb1 = not ((y < x < z) or (z < x < y))
        nb2 = not ((x < z < y) or (y < z < x))
        assert btw == (nb1 and nb2)
        ok += 1
    assert ok == 6


def build_drawing(n, btw_triples):
    nb = []
    for u, v, w in btw_triples:
        assert len({u, v, w}) == 3
        nb.append((v, w, u))
        nb.append((u, v, w))
    m = len(nb)
    w_right = 20 * m + 10

    verts = []
    vid = {}
    edges = []

    def add_v(x, y0, tag):
        idx = len(verts)
        verts.append((x, y0, tag))
        key = (x, y0)
        assert key not in vid, f"dup vertex {key}"
        vid[key] = idx
        return idx

    def add_e(u, v, orient):
        if orient == "H":
            assert verts[u][1] == verts[v][1] and verts[u][0] != verts[v][0]
        else:
            assert verts[u][0] == verts[v][0] and verts[u][1] != verts[v][1]
        edges.append((u, v, orient))

    # Left caps: pair (2t, 2t+1) at x = -t
    cur_end = {}
    cur_end[1] = add_v(0, 1, ("track", 1))
    t = 1
    while 2 * t + 1 <= n:
        v_top = add_v(-t, 2 * t, ("track", 2 * t))
        v_bot = add_v(-t, 2 * t + 1, ("track", 2 * t + 1))
        add_e(v_top, v_bot, "V")
        cur_end[2 * t] = v_top
        cur_end[2 * t + 1] = v_bot
        t += 1
    if 2 * t <= n:
        cur_end[2 * t] = add_v(0, 2 * t, ("track", 2 * t))

    # Gadgets B_i and mirror B'_i
    i = 1
    while i <= m:
        a, b, c = nb[i - 1]
        xi = 20 * i - 10
        cl = add_v(xi - 5, c, ("track", c))
        add_e(cur_end[c], cl, "H")
        q1l = add_v(xi - 5, n + 1, ("Q1", i))
        q1r = add_v(xi - 2, n + 1, ("Q1", i))
        add_e(cl, q1l, "V")
        add_e(q1l, q1r, "H")
        pl = add_v(xi - 2, n + 2, ("P", i))
        pm = add_v(xi, n + 2, ("P", i))
        pr = add_v(xi + 2, n + 2, ("P", i))
        add_e(q1r, pl, "V")
        add_e(pl, pm, "H")
        add_e(pm, pr, "H")
        q2l = add_v(xi + 2, n + 1, ("Q2", i))
        q2r = add_v(xi + 5, n + 1, ("Q2", i))
        add_e(pr, q2l, "V")
        add_e(q2l, q2r, "H")
        cr = add_v(xi + 5, c, ("track", c))
        add_e(q2r, cr, "V")

        bl = add_v(xi - 1, b, ("track", b))
        add_e(cur_end[b], bl, "H")
        dl = add_v(xi - 1, n + 1, ("D", i))
        dr = add_v(xi + 1, n + 1, ("D", i))
        add_e(bl, dl, "V")
        add_e(dl, dr, "H")
        ar = add_v(xi + 1, a, ("track", a))
        add_e(dr, ar, "V")

        al = add_v(xi, a, ("track", a))
        add_e(cur_end[a], al, "H")
        br = add_v(xi, b, ("track", b))
        add_e(al, br, "V")

        cur_end[a] = ar
        cur_end[b] = br
        cur_end[c] = cr

        xpi = 20 * i
        bl2 = add_v(xpi - 1, b, ("track", b))
        add_e(cur_end[b], bl2, "H")
        dl2 = add_v(xpi - 1, n + 1, ("Dp", i))
        dr2 = add_v(xpi + 1, n + 1, ("Dp", i))
        add_e(bl2, dl2, "V")
        add_e(dl2, dr2, "H")
        ar2 = add_v(xpi + 1, a, ("track", a))
        add_e(dr2, ar2, "V")

        al2 = add_v(xpi, a, ("track", a))
        add_e(cur_end[a], al2, "H")
        br2 = add_v(xpi, b, ("track", b))
        add_e(al2, br2, "V")

        cur_end[a] = ar2
        cur_end[b] = br2
        i += 1

    # Right caps: pair (2t-1, 2t) at x = w_right + t
    t = 1
    while 2 * t <= n:
        v1 = add_v(w_right + t, 2 * t - 1, ("track", 2 * t - 1))
        v2 = add_v(w_right + t, 2 * t, ("track", 2 * t))
        add_e(cur_end[2 * t - 1], v1, "H")
        add_e(cur_end[2 * t], v2, "H")
        add_e(v1, v2, "V")
        t += 1
    if 2 * t - 1 <= n:
        vf = add_v(w_right, 2 * t - 1, ("track", 2 * t - 1))
        add_e(cur_end[2 * t - 1], vf, "H")

    return verts, edges, nb


def is_simple_path(n_verts, edges):
    adj = [[] for _ in range(n_verts)]
    for u, v, _ in edges:
        adj[u].append(v)
        adj[v].append(u)
    deg1 = [i for i in range(n_verts) if len(adj[i]) == 1]
    deg2 = [i for i in range(n_verts) if len(adj[i]) == 2]
    if len(deg1) != 2 or len(deg1) + len(deg2) != n_verts:
        return False
    seen = {deg1[0]}
    stack = [deg1[0]]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n_verts and len(edges) == n_verts - 1


def check_valid_drawing(verts, edges, ys):
    nv = len(verts)
    xs = [v[0] for v in verts]
    pts = set()
    i = 0
    while i < nv:
        pt = (xs[i], ys[i])
        if pt in pts:
            return False
        pts.add(pt)
        i += 1
    h_edges = []
    v_edges = []
    for u, v, orient in edges:
        if orient == "H":
            if ys[u] != ys[v] or xs[u] == xs[v]:
                return False
            x1, x2 = (xs[u], xs[v]) if xs[u] < xs[v] else (xs[v], xs[u])
            h_edges.append((u, v, x1, x2, ys[u]))
        else:
            if xs[u] != xs[v] or ys[u] == ys[v]:
                return False
            y1, y2 = (ys[u], ys[v]) if ys[u] < ys[v] else (ys[v], ys[u])
            v_edges.append((u, v, xs[u], y1, y2))
    for u, v, x1, x2, y in h_edges:
        w = 0
        while w < nv:
            if w != u and w != v and ys[w] == y and x1 <= xs[w] <= x2:
                return False
            w += 1
    for u, v, x, y1, y2 in v_edges:
        w = 0
        while w < nv:
            if w != u and w != v and xs[w] == x and y1 <= ys[w] <= y2:
                return False
            w += 1
    i = 0
    while i < len(h_edges):
        _, _, a1, a2, ay = h_edges[i]
        j = i + 1
        while j < len(h_edges):
            _, _, b1, b2, by = h_edges[j]
            if ay == by and max(a1, b1) < min(a2, b2):
                return False
            j += 1
        i += 1
    i = 0
    while i < len(v_edges):
        _, _, ax, a1, a2 = v_edges[i]
        j = i + 1
        while j < len(v_edges):
            _, _, bx, b1, b2 = v_edges[j]
            if ax == bx and max(a1, b1) < min(a2, b2):
                return False
            j += 1
        i += 1
    return True


def build_h_units(verts, edges):
    nv = len(verts)
    parent = list(range(nv))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for u, v, orient in edges:
        if orient == "H":
            union(u, v)

    groups = {}
    i = 0
    while i < nv:
        r = find(i)
        if r not in groups:
            groups[r] = []
        groups[r].append(i)
        i += 1
    units = []
    u_of_v = [0] * nv
    for _, vs in groups.items():
        uid = len(units)
        xmin = min(verts[w][0] for w in vs)
        xmax = max(verts[w][0] for w in vs)
        units.append((xmin, xmax, vs))
        for w in vs:
            u_of_v[w] = uid
    return units, u_of_v


def can_compact_exact(verts, edges, k):
    units, u_of_v = build_h_units(verts, edges)
    nu = len(units)
    neq = [set() for _ in range(nu)]
    i = 0
    while i < nu:
        a1, a2, _ = units[i]
        j = i + 1
        while j < nu:
            b1, b2, _ = units[j]
            if max(a1, b1) <= min(a2, b2):
                neq[i].add(j)
                neq[j].add(i)
            j += 1
        i += 1
    at_x = {}
    v_idx = 0
    while v_idx < len(verts):
        x = verts[v_idx][0]
        if x not in at_x:
            at_x[x] = []
        uid = u_of_v[v_idx]
        if uid not in at_x[x]:
            at_x[x].append(uid)
        v_idx += 1
    v_constraints = []
    for u, v, orient in edges:
        if orient == "V":
            uu, uv = u_of_v[u], u_of_v[v]
            neq[uu].add(uv)
            neq[uv].add(uu)
            others = [w for w in at_x[verts[u][0]] if w != uu and w != uv]
            if others:
                v_constraints.append((uu, uv, others))

    order = sorted(range(nu), key=lambda idx: (units[idx][0], -len(neq[idx])))
    assign = [0] * nu

    def bt(pos):
        if pos == nu:
            for uu, uv, others in v_constraints:
                y1, y2 = assign[uu], assign[uv]
                lo, hi = (y1, y2) if y1 < y2 else (y2, y1)
                for w in others:
                    if lo < assign[w] < hi:
                        return False
            return True
        u = order[pos]
        forbidden = set()
        for nb_u in neq[u]:
            if assign[nb_u] != 0:
                forbidden.add(assign[nb_u])
        r = 1
        while r <= k:
            if r not in forbidden:
                assign[u] = r
                ok = True
                for uu, uv, others in v_constraints:
                    y1, y2 = assign[uu], assign[uv]
                    if y1 != 0 and y2 != 0:
                        lo, hi = (y1, y2) if y1 < y2 else (y2, y1)
                        for w in others:
                            yw = assign[w]
                            if yw != 0 and lo < yw < hi:
                                ok = False
                                break
                    if not ok:
                        break
                if ok and bt(pos + 1):
                    return True
                assign[u] = 0
            r += 1
        return False

    if bt(0):
        ys = [assign[u_of_v[i]] for i in range(len(verts))]
        assert check_valid_drawing(verts, edges, ys)
        return True
    return False


def build_solution_ys(verts, nb, pi):
    n = len(pi)
    ys = []
    for _, _, tag in verts:
        kind, val = tag
        if kind == "track":
            ys.append(pi[val])
        elif kind == "P":
            c = nb[val - 1][2]
            ys.append(pi[c])
        else:
            ys.append(n + 1)
    return ys


def main():
    ast_self_audit(__file__)
    check_lemma1()

    instances = [
        ("yes_n3", 3, [(1, 2, 3)], {1: 1, 2: 2, 3: 3}),
        ("no_n3_cycle", 3, [(1, 2, 3), (2, 3, 1)], None),
        ("yes_n4_unsorted", 4, [(1, 4, 2), (4, 2, 3)], {1: 1, 4: 2, 2: 3, 3: 4}),
        ("no_n4_conflict", 4, [(1, 2, 3), (2, 3, 4), (1, 4, 2)], None),
        ("yes_n4_pair", 4, [(3, 1, 4), (1, 4, 2)], {3: 1, 1: 2, 4: 3, 2: 4}),
    ]
    checked_yes = 0
    checked_no = 0
    for name, n, btw, sol_pi in instances:
        verts, edges, nb = build_drawing(n, btw)
        assert is_simple_path(len(verts), edges), name
        y0 = [v[1] for v in verts]
        assert check_valid_drawing(verts, edges, y0), name
        assert len(set(y0)) == n + 2, name
        assert not can_compact_exact(verts, edges, n), name
        res = can_compact_exact(verts, edges, n + 1)
        if sol_pi is not None:
            assert res, name
            ys = build_solution_ys(verts, nb, sol_pi)
            assert len(set(ys)) == n + 1
            assert check_valid_drawing(verts, edges, ys), name
            checked_yes += 1
        else:
            assert not res, name
            checked_no += 1

    # Constructive check for odd n=5 and even n=6
    btw5 = [(2, 5, 1), (5, 1, 4), (1, 4, 3)]
    pi5 = {2: 1, 5: 2, 1: 3, 4: 4, 3: 5}
    v5, e5, nb5 = build_drawing(5, btw5)
    assert is_simple_path(len(v5), e5)
    assert check_valid_drawing(v5, e5, [v[1] for v in v5])
    ys5 = build_solution_ys(v5, nb5, pi5)
    assert len(set(ys5)) == 6 and check_valid_drawing(v5, e5, ys5)

    btw6 = [(3, 6, 1), (6, 1, 5), (1, 5, 2), (5, 2, 4)]
    pi6 = {3: 1, 6: 2, 1: 3, 5: 4, 2: 5, 4: 6}
    v6, e6, nb6 = build_drawing(6, btw6)
    assert is_simple_path(len(v6), e6)
    assert check_valid_drawing(v6, e6, [v[1] for v in v6])
    ys6 = build_solution_ys(v6, nb6, pi6)
    assert len(set(ys6)) == 7 and check_valid_drawing(v6, e6, ys6)

    # Exhaustively verify single gadget B_1 uniqueness across all 24 perms (n=4, k=5)
    segs = {
        "j4": (-6, 6),
        "aL": (-6, 0), "aR": (1, 6),
        "bL": (-6, -1), "bR": (0, 6),
        "D": (-1, 1),
        "cL": (-6, -5), "Q1": (-5, -2), "P": (-2, 2), "Q2": (2, 5), "cR": (5, 6),
    }
    gverts = [
        (-5, "cL", "Q1"), (-2, "Q1", "P"), (-1, "bL", "D"), (0, "aL", "bR"),
        (1, "D", "aR"), (2, "P", "Q2"), (5, "Q2", "cR"),
    ]
    all_n = ["aL", "bL", "cL", "j4", "Q1", "P", "D", "Q2", "aR", "bR", "cR"]
    neq_g = set()
    i = 0
    while i < len(all_n):
        j = i + 1
        while j < len(all_n):
            u, v = all_n[i], all_n[j]
            if max(segs[u][0], segs[v][0]) <= min(segs[u][1], segs[v][1]):
                neq_g.add((u, v))
                neq_g.add((v, u))
            j += 1
        i += 1
    for _, u, v in gverts:
        neq_g.add((u, v))
        neq_g.add((v, u))
    extras = ["Q1", "P", "D", "Q2", "aR", "bR", "cR"]
    ok_perms = 0
    for p in all_perms(4):
        asgn = {"aL": p[0], "bL": p[1], "cL": p[2], "j4": p[3]}
        sols = []

        def dfs(idx):
            if idx == len(extras):
                ya, yb, yc = asgn["aL"], asgn["bR"], asgn["P"]
                if min(ya, yb) < yc < max(ya, yb):
                    return
                sols.append(dict(asgn))
                return
            nm = extras[idx]
            r = 1
            while r <= 5:
                good = True
                for oth, ro in asgn.items():
                    if ro == r and (nm, oth) in neq_g:
                        good = False
                        break
                if good:
                    asgn[nm] = r
                    dfs(idx + 1)
                    del asgn[nm]
                r += 1

        dfs(0)
        lo, hi = (p[0], p[1]) if p[0] < p[1] else (p[1], p[0])
        expect_ok = not (lo < p[2] < hi)
        if expect_ok:
            assert len(sols) == 1
            s = sols[0]
            assert s["Q1"] == 5 and s["D"] == 5 and s["Q2"] == 5
            assert s["P"] == p[2] and s["aR"] == p[0] and s["bR"] == p[1] and s["cR"] == p[2]
            ok_perms += 1
        else:
            assert len(sols) == 0
    assert ok_perms == 16

    print(
        f"BES12_VERIFY_OK lemma1_6/6 yes={checked_yes} no={checked_no} "
        f"odd_n5=PASS even_n6=PASS gadget_n4_k5=24/24(ok=16,fail=8) ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
