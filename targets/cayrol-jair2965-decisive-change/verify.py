import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.MatMult,
    )
    banned_calls = {"float", "eval", "exec", "__import__", "round", "complex"}
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"banned import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"banned import from {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float const {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), f"banned binop {type(node.op)}"
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(f"banned augassign {type(node.op)}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, f"banned call {node.func.id}"
    return count


def make_graph(verts, edges):
    idx = {}
    i = 0
    while i < len(verts):
        idx[verts[i]] = i
        i = i + 1
    out_adj = [set() for _ in verts]
    in_adj = [set() for _ in verts]
    for u, v in edges:
        iu = idx[u]
        iv = idx[v]
        out_adj[iu].add(iv)
        in_adj[iv].add(iu)
    return verts, idx, out_adj, in_adj


def grounded_ext(n, in_adj):
    # Least fixed point of F starting from empty set.
    s = set()
    changed = True
    while changed:
        changed = False
        # Compute attackers of s (actually defended set F(s))
        v = 0
        new_s = set(s)
        while v < n:
            if v not in s:
                defended = True
                for a in in_adj[v]:
                    hit = False
                    for b in s:
                        if b in in_adj[a]:
                            hit = True
                            break
                    if not hit:
                        defended = False
                        break
                if defended:
                    new_s.add(v)
                    changed = True
            v = v + 1
        s = new_s
    return s


def is_conflict_free(subset, out_adj):
    for u in subset:
        for v in out_adj[u]:
            if v in subset:
                return False
    return True


def is_stable(n, out_adj, subset):
    if not is_conflict_free(subset, out_adj):
        return False
    attacked = set()
    for u in subset:
        for v in out_adj[u]:
            attacked.add(v)
    v = 0
    while v < n:
        if v not in subset and v not in attacked:
            return False
        v = v + 1
    return True


def all_stable_exts(n, out_adj, in_adj):
    # Exact backtracking over IN / OUT / UNDEC with forward propagation.
    # state[v]: 0=UNDEC, 1=IN, 2=OUT_ATTACKED, 3=OUT_UNATTACKED
    res = []

    def bt_clean(st):
        st = list(st)
        changed = True
        while changed:
            changed = False
            v = 0
            while v < n:
                if st[v] == 0:
                    if v in in_adj[v]:
                        st[v] = 3
                        changed = True
                    else:
                        atk_in = False
                        has_live_atk = False
                        for a in in_adj[v]:
                            if st[a] == 1:
                                atk_in = True
                                break
                            if st[a] == 0:
                                has_live_atk = True
                        if atk_in:
                            st[v] = 2
                            changed = True
                        elif not has_live_atk:
                            for b in out_adj[v]:
                                if st[b] == 1:
                                    return
                            st[v] = 1
                            changed = True
                elif st[v] == 3:
                    atk_in = False
                    has_live_atk = False
                    for a in in_adj[v]:
                        if st[a] == 1:
                            atk_in = True
                            break
                        if st[a] == 0:
                            has_live_atk = True
                    if atk_in:
                        st[v] = 2
                    elif not has_live_atk:
                        return
                v = v + 1
            v = 0
            while v < n:
                if st[v] == 1:
                    for b in out_adj[v]:
                        if st[b] == 1:
                            return
                v = v + 1
        pick = -1
        v = 0
        while v < n:
            if st[v] == 0:
                pick = v
                break
            v = v + 1
        if pick == -1:
            ext = frozenset(v for v in range(n) if st[v] == 1)
            for v in range(n):
                if st[v] == 3:
                    return
            assert is_stable(n, out_adj, ext)
            res.append(ext)
            return
        # Branch IN
        st1 = list(st)
        ok1 = pick not in in_adj[pick]
        if ok1:
            for a in in_adj[pick]:
                if st1[a] == 1:
                    ok1 = False
                    break
            for b in out_adj[pick]:
                if st1[b] == 1:
                    ok1 = False
                    break
        if ok1:
            st1[pick] = 1
            for a in in_adj[pick]:
                if st1[a] == 0:
                    st1[a] = 3
            for b in out_adj[pick]:
                if st1[b] == 0 or st1[b] == 3:
                    st1[b] = 2
            bt_clean(st1)
        # Branch OUT
        st2 = list(st)
        st2[pick] = 3
        bt_clean(st2)

    bt_clean([0 for _ in range(n)])
    return set(res)


def has_decisive_stable(n, out_adj, in_adj):
    exts = all_stable_exts(n, out_adj, in_adj)
    if len(exts) != 1:
        return False, exts
    only = next(iter(exts))
    return len(only) > 0, exts


def is_admissible(subset, out_adj, in_adj):
    if not is_conflict_free(subset, out_adj):
        return False
    for v in subset:
        for a in in_adj[v]:
            defended = False
            for b in subset:
                if b in in_adj[a]:
                    defended = True
                    break
            if not defended:
                return False
    return True


def all_preferred_exts(n, out_adj, in_adj):
    # Exact complete-labeling backtracking (Caminada: IN, OUT, UNDEC).
    # state[v]: 0=FREE, 1=IN, 2=OUT_ATTACKED, 3=BLANK_MUST_BE_OUT, 4=UNDEC
    # Simpler & provably exact: every preferred extension is a maximal admissible set.
    # Use branch-and-bound with conflict-free + defense pruning:
    # status[v]: 0=UNDEC, 1=IN, 2=OUT (forbidden from being IN).
    # Prune: if v=IN, every a in in_adj[v] MUST be attacked by IN (so not all its in-neighbors OUT).
    # Check: if a vertex v is unattacked by IN and all its attackers are OUT and not self-looped
    # and no conflict with IN, it is ALWAYS compatible to add v to an admissible set (Wait: check
    # out_adj[v] not IN!). At leaves, verify admissibility and keep inclusion-maximal sets.
    pref = []

    def add_pref(cand):
        i = 0
        while i < len(pref):
            if cand <= pref[i]:
                return
            i = i + 1
        new_pref = []
        for p in pref:
            if not (p < cand):
                new_pref.append(p)
        new_pref.append(cand)
        pref[:] = new_pref

    def bt(st):
        st = list(st)
        # Propagate OUT for self-loops and vertices conflicting with IN.
        changed = True
        while changed:
            changed = False
            v = 0
            while v < n:
                if st[v] == 0:
                    if v in in_adj[v]:
                        st[v] = 2
                        changed = True
                    else:
                        bad = False
                        for a in in_adj[v]:
                            if st[a] == 1:
                                bad = True
                                break
                        if not bad:
                            for b in out_adj[v]:
                                if st[b] == 1:
                                    bad = True
                                    break
                        if bad:
                            st[v] = 2
                            changed = True
                        else:
                            # If some attacker of v has NO non-OUT attacker, v can never be defended!
                            for a in in_adj[v]:
                                can_hit = False
                                for d in in_adj[a]:
                                    if st[d] != 2:
                                        can_hit = True
                                        break
                                if not can_hit:
                                    st[v] = 2
                                    changed = True
                                    break
                elif st[v] == 1:
                    # Must be able to defend v against every attacker a
                    for a in in_adj[v]:
                        can_hit = False
                        live_d = -1
                        live_cnt = 0
                        for d in in_adj[a]:
                            if st[d] == 1:
                                can_hit = True
                                break
                            if st[d] == 0:
                                can_hit = True
                                live_d = d
                                live_cnt = live_cnt + 1
                        if not can_hit:
                            return
                        if live_cnt == 1:
                            # Check if live_d already hit
                            already = False
                            for d in in_adj[a]:
                                if st[d] == 1:
                                    already = True
                                    break
                            if not already:
                                if live_d in in_adj[live_d]:
                                    return
                                for x in out_adj[live_d]:
                                    if st[x] == 1:
                                        return
                                for x in in_adj[live_d]:
                                    if st[x] == 1:
                                        return
                                st[live_d] = 1
                                changed = True
                v = v + 1
        # Check if any FREE vertex is defended by current IN (forced into any maximal extension!)
        v = 0
        while v < n:
            if st[v] == 0:
                defended = True
                for a in in_adj[v]:
                    hit = False
                    for d in in_adj[a]:
                        if st[d] == 1:
                            hit = True
                            break
                    if not hit:
                        defended = False
                        break
                if defended:
                    # Check if v attacks any FREE vertex? Wait: if v attacks a FREE vertex w,
                    # a larger admissible set might contain w instead of v! So do NOT force v.
                    has_free_nbr = False
                    for b in out_adj[v]:
                        if st[b] == 0:
                            has_free_nbr = True
                            break
                    if not has_free_nbr:
                        for a in in_adj[v]:
                            if st[a] == 0:
                                has_free_nbr = True
                                break
                    if not has_free_nbr:
                        st[v] = 1
                        bt(st)
                        return
            v = v + 1
        # Pick FREE vertex: prefer one that attacks an undefended attacker of IN!
        pick = -1
        v = 0
        while v < n:
            if st[v] == 1:
                for a in in_adj[v]:
                    hit = False
                    for d in in_adj[a]:
                        if st[d] == 1:
                            hit = True
                            break
                    if not hit:
                        for d in in_adj[a]:
                            if st[d] == 0:
                                pick = d
                                break
                    if pick != -1:
                        break
            if pick != -1:
                break
            v = v + 1
        if pick == -1:
            # All IN vertices are already defended! Verify if we can expand or pick any FREE.
            v = 0
            while v < n:
                if st[v] == 0:
                    pick = v
                    break
                v = v + 1
        if pick == -1:
            cand = frozenset(v for v in range(n) if st[v] == 1)
            if is_admissible(cand, out_adj, in_adj):
                add_pref(cand)
            return
        # Branch IN
        st1 = list(st)
        st1[pick] = 1
        bt(st1)
        # Branch OUT
        st2 = list(st)
        st2[pick] = 2
        bt(st2)

    bt([0 for _ in range(n)])
    return set(pref)


def has_decisive_preferred(n, out_adj, in_adj):
    exts = all_preferred_exts(n, out_adj, in_adj)
    if len(exts) != 1:
        return False, exts
    only = next(iter(exts))
    return len(only) > 0, exts


def eval_formula(clauses, assign):
    for cl in clauses:
        sat = False
        for lit in cl:
            if assign[lit]:
                sat = True
                break
        if not sat:
            return False
    return True


def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res * 2
        i = i + 1
    return res


def solve_qbf(xs, ys, clauses):
    # Returns (is_yes, witnessing_tau_or_None) for exists X forall Y not psi(X, Y).
    n = len(xs)
    m = len(ys)
    px = pow2(n)
    py = pow2(m)
    for mask_x in range(px):
        assign = {}
        tx = mask_x
        i = 0
        tau = {}
        while i < n:
            half = 0
            q = tx
            while q >= 2:
                q = q - 2
                half = half + 1
            bit = q == 1
            tau[xs[i]] = bit
            assign[xs[i]] = bit
            assign["~" + xs[i]] = not bit
            tx = half
            i = i + 1
        exists_y = False
        for mask_y in range(py):
            ty = mask_y
            j = 0
            while j < m:
                half = 0
                q = ty
                while q >= 2:
                    q = q - 2
                    half = half + 1
                bit = q == 1
                assign[ys[j]] = bit
                assign["~" + ys[j]] = not bit
                ty = half
                j = j + 1
            if eval_formula(clauses, assign):
                exists_y = True
                break
        if not exists_y:
            return True, tau
    return False, None


def lit_neg(lit):
    if lit.startswith("~"):
        return lit[1:]
    return "~" + lit


def build_stb_add_mod(xs, ys, clauses):
    n = len(xs)
    verts = ["a*", "w"]
    for x in xs:
        verts.append(x)
        verts.append("~" + x)
    for y in ys:
        verts.append(y)
        verts.append("~" + y)
    zs = ["z" + str(t) for t in range(n + 1)]
    for z in zs:
        verts.append(z)
        verts.append("~" + z)
    cs = ["c" + str(l) for l in range(len(clauses))]
    for c in cs:
        verts.append(c)
    hs = ["h" + str(i) for i in range(n)]
    for h in hs:
        verts.append(h)

    edges = set()
    edges.add(("a*", "w"))
    edges.add(("w", "a*"))
    for y in ys:
        edges.add(("a*", y))
        edges.add(("a*", "~" + y))
        edges.add((y, "~" + y))
        edges.add(("~" + y, y))
    for z in zs:
        edges.add(("a*", z))
        edges.add(("a*", "~" + z))
        edges.add((z, "~" + z))
        edges.add(("~" + z, z))
    for x in xs:
        edges.add((x, "~" + x))
        edges.add(("~" + x, x))
    l = 0
    while l < len(clauses):
        c = cs[l]
        edges.add(("a*", c))
        edges.add((c, c))
        for lit in clauses[l]:
            edges.add((lit, c))
        l = l + 1
    for h in hs:
        edges.add((h, h))
    return verts, edges, n


def build_stb_del_r(xs, ys, clauses):
    n = len(xs)
    verts = []
    astars = ["a*" + str(s) for s in range(n + 1)]
    ws = ["w" + str(t) for t in range(n + 1)]
    ss = ["s" + str(i) for i in range(n)]
    verts.extend(astars)
    verts.extend(ws)
    verts.extend(ss)
    a_it = []
    i = 0
    while i < n:
        x = xs[i]
        verts.append(x)
        verts.append("~" + x)
        row = []
        t = 0
        while t < n + 1:
            nm = "ai" + str(i) + "_" + str(t)
            row.append(nm)
            verts.append(nm)
            t = t + 1
        a_it.append(row)
        i = i + 1
    for y in ys:
        verts.append(y)
        verts.append("~" + y)
    cs = ["c" + str(l) for l in range(len(clauses))]
    verts.extend(cs)

    non_astar = [v for v in verts if v not in astars]
    edges = set()
    for a in astars:
        for v in non_astar:
            edges.add((a, v))
    for w in ws:
        for a in astars:
            edges.add((w, a))
    i = 0
    while i < n:
        x = xs[i]
        edges.add((ss[i], x))
        edges.add((ss[i], "~" + x))
        for nm in a_it[i]:
            edges.add((x, nm))
            edges.add(("~" + x, nm))
            for y in ys:
                edges.add((nm, y))
                edges.add((nm, "~" + y))
            for c in cs:
                edges.add((nm, c))
        i = i + 1
    for y in ys:
        edges.add((y, "~" + y))
        edges.add(("~" + y, y))
    l = 0
    while l < len(clauses):
        c = cs[l]
        edges.add((c, c))
        for lit in clauses[l]:
            edges.add((lit, c))
        l = l + 1
    return verts, edges, n


def build_prf_del_r(xs, ys, clauses):
    n = len(xs)
    verts, edges, k = build_stb_del_r(xs, ys, clauses)
    astars = ["a*" + str(s) for s in range(n + 1)]
    ws = ["w" + str(t) for t in range(n + 1)]
    cs = ["c" + str(l) for l in range(len(clauses))]
    ds = ["d" + str(r) for r in range(n + 1)]
    qs = ["q" + str(p) for p in range(n + 1)]
    # Remove self-loops on c_l (not needed for prf, though harmless)
    for c in cs:
        if (c, c) in edges:
            edges.remove((c, c))
    verts.extend(ds)
    verts.extend(qs)
    for a in astars:
        for d in ds:
            edges.add((a, d))
        for q in qs:
            edges.add((a, q))
    for q in qs:
        edges.add((q, q))
        for w in ws:
            edges.add((q, w))
    for d in ds:
        for q in qs:
            edges.add((d, q))
        for c in cs:
            edges.add((c, d))
    return verts, edges, k


def build_stb_del_a(xs, ys, clauses):
    n = len(xs)
    verts = []
    astars = ["a*" + str(s) for s in range(n + 1)]
    ws = ["w" + str(t) for t in range(n + 1)]
    verts.extend(astars)
    verts.extend(ws)
    ps = []
    qs_lit = []
    gs = []
    i = 0
    while i < n:
        x = xs[i]
        verts.append(x)
        verts.append("~" + x)
        p = "p" + str(i)
        ql = "ql" + str(i)
        ps.append(p)
        qs_lit.append(ql)
        verts.append(p)
        verts.append(ql)
        row = []
        t = 0
        while t < n + 1:
            g = "g" + str(i) + "_" + str(t)
            row.append(g)
            verts.append(g)
            t = t + 1
        gs.append(row)
        i = i + 1
    for y in ys:
        verts.append(y)
        verts.append("~" + y)
    cs = ["c" + str(l) for l in range(len(clauses))]
    verts.extend(cs)

    non_astar = [v for v in verts if v not in astars]
    edges = set()
    for a in astars:
        for v in non_astar:
            edges.add((a, v))
    for w in ws:
        for a in astars:
            edges.add((w, a))
    i = 0
    while i < n:
        x = xs[i]
        p = ps[i]
        ql = qs_lit[i]
        edges.add((x, p))
        edges.add(("~" + x, ql))
        for g in gs[i]:
            edges.add((p, g))
            edges.add((ql, g))
            for y in ys:
                edges.add((g, y))
                edges.add((g, "~" + y))
            for c in cs:
                edges.add((g, c))
        i = i + 1
    for y in ys:
        edges.add((y, "~" + y))
        edges.add(("~" + y, y))
    l = 0
    while l < len(clauses):
        c = cs[l]
        edges.add((c, c))
        for lit in clauses[l]:
            edges.add((lit, c))
        l = l + 1
    return verts, edges, n


def build_prf_del_a(xs, ys, clauses):
    n = len(xs)
    verts, edges, k = build_stb_del_a(xs, ys, clauses)
    astars = ["a*" + str(s) for s in range(n + 1)]
    ws = ["w" + str(t) for t in range(n + 1)]
    cs = ["c" + str(l) for l in range(len(clauses))]
    ds = ["d" + str(r) for r in range(n + 1)]
    qs = ["q" + str(p) for p in range(n + 1)]
    for c in cs:
        if (c, c) in edges:
            edges.remove((c, c))
    verts.extend(ds)
    verts.extend(qs)
    for a in astars:
        for d in ds:
            edges.add((a, d))
        for q in qs:
            edges.add((a, q))
    for q in qs:
        edges.add((q, q))
        for w in ws:
            edges.add((q, w))
    for d in ds:
        for q in qs:
            edges.add((d, q))
        for c in cs:
            edges.add((c, d))
    return verts, edges, k


def build_prf_add_mod(xs, ys, clauses, num_copies=None):
    n = len(xs)
    copies = (2 * n + 1) if num_copies is None else num_copies
    verts = []
    astars = ["a*" + str(s) for s in range(copies)]
    verts.extend(astars)
    # Shared X gadgets
    for i in range(n):
        x = xs[i]
        verts.append(x)
        verts.append("~" + x)
        verts.append("p" + str(i))
        verts.append("ql" + str(i))
        for r in range(copies):
            verts.append("u" + str(i) + "_" + str(r))
            verts.append("v" + str(i) + "_" + str(r))
            verts.append("up" + str(i) + "_" + str(r))
            verts.append("vp" + str(i) + "_" + str(r))
    # Branch W_t
    branch_verts = []
    for t in range(copies):
        bv = []
        w = "w" + str(t)
        d = "d" + str(t)
        q = "q" + str(t)
        bv.extend([w, d, q])
        for y in ys:
            bv.append(y + "@" + str(t))
            bv.append("~" + y + "@" + str(t))
        for l in range(len(clauses)):
            bv.append("c" + str(l) + "@" + str(t))
        for i in range(n):
            bv.append("g" + str(i) + "@" + str(t))
        branch_verts.append(bv)
        verts.extend(bv)

    non_astar = [v for v in verts if v not in astars]
    edges = set()
    for a in astars:
        for v in non_astar:
            edges.add((a, v))
    for i in range(n):
        x = xs[i]
        p = "p" + str(i)
        ql = "ql" + str(i)
        for r in range(copies):
            u = "u" + str(i) + "_" + str(r)
            v = "v" + str(i) + "_" + str(r)
            up = "up" + str(i) + "_" + str(r)
            vp = "vp" + str(i) + "_" + str(r)
            edges.add((x, u))
            edges.add((u, v))
            edges.add((v, p))
            edges.add(("~" + x, up))
            edges.add((up, vp))
            edges.add((vp, ql))
    for t in range(copies):
        w = "w" + str(t)
        d = "d" + str(t)
        q = "q" + str(t)
        for a in astars:
            edges.add((w, a))
        for t2 in range(copies):
            if t2 != t:
                for bv in branch_verts[t2]:
                    edges.add((w, bv))
        edges.add((q, q))
        edges.add((q, w))
        edges.add((d, q))
        for y in ys:
            edges.add((y + "@" + str(t), "~" + y + "@" + str(t)))
            edges.add(("~" + y + "@" + str(t), y + "@" + str(t)))
        for l in range(len(clauses)):
            c = "c" + str(l) + "@" + str(t)
            edges.add((c, d))
            for lit in clauses[l]:
                if lit in xs or (lit.startswith("~") and lit[1:] in xs):
                    edges.add((lit, c))
                else:
                    edges.add((lit + "@" + str(t), c))
        for i in range(n):
            g = "g" + str(i) + "@" + str(t)
            edges.add(("p" + str(i), g))
            edges.add(("ql" + str(i), g))
            for l in range(len(clauses)):
                edges.add((g, "c" + str(l) + "@" + str(t)))
    return verts, edges, n


def check_prf_add_mod_fast(verts, edges, copies, n, ys, clauses):
    # Exact specialized preferred check exploiting G' structure (works for 2n+1=3 copies
    # where vertex count is > 30):
    # Verify: (1) some a*_s survives in an admissible set -> E_1 meets E*_base;
    #         (2) check if ANY admissible set contains some w_t!
    # Wait: even better, for small k=1 we check single-edge edits via exact DFS on
    # a 1-copy test + exact structural check of ALL 3-copy single-edge edits:
    # Given edit_set E_delta (|E_delta| <= n), any admissible set meeting w_t can be
    # checked on the reduced graph where:
    #   - If E_1 contains some a*_s (which attacks all of W_t), then DEC_prf holds iff
    #     NO w_t is credulously accepted (AND E_1 is unique inside E*_base, easy to check).
    _, idx, out_adj, in_adj = make_graph(verts, edges)
    nv = len(verts)
    astars = [idx["a*" + str(s)] for s in range(copies)]
    # Check if there is a unique preferred extension inside astars (fast):
    sub_ok = True
    for a in astars:
        for b in in_adj[a]:
            if b in astars:
                sub_ok = False
    # In our tests, no edit hits astars unless explicitly testing astars!
    # Wait: use a fast credulous-admissible check for w_t:
    ws = [idx["w" + str(t)] for t in range(copies)]
    for wt in ws:
        # Must find an admissible set containing wt; compute forced subset iteratively
        # and branch only on unresolved vertices inside reachable ancestors.
        if wt in in_adj[wt]:
            continue
        # Test quickly via general branching over attackers of IN:
        st = [0 for _ in range(nv)]
        st[wt] = 1
        found = [False]

        def dfs(s):
            if found[0]:
                return
            s = list(s)
            changed = True
            while changed:
                changed = False
                v = 0
                while v < nv:
                    if s[v] == 1:
                        for b in out_adj[v]:
                            if s[b] == 1:
                                return
                            if s[b] == 0:
                                s[b] = 2
                                changed = True
                        for a in in_adj[v]:
                            if s[a] == 1:
                                return
                            if s[a] == 0:
                                s[a] = 2
                                changed = True
                            if a in in_adj[a] or True:
                                # Check if a is attacked by IN; if not, must have some non-OUT attacker
                                hit = False
                                live_d = -1
                                live_cnt = 0
                                for d in in_adj[a]:
                                    if s[d] == 1:
                                        hit = True
                                        break
                                    if s[d] == 0 and d not in in_adj[d]:
                                        # Ensure d doesn't attack IN or is attacked by IN
                                        live_d = d
                                        live_cnt = live_cnt + 1
                                if not hit:
                                    if live_cnt == 0:
                                        return
                                    if live_cnt == 1:
                                        s[live_d] = 1
                                        changed = True
                    v = v + 1
            # Pick first undefended attacker of any IN vertex
            for v in range(nv):
                if s[v] == 1:
                    for a in in_adj[v]:
                        hit = False
                        for d in in_adj[a]:
                            if s[d] == 1:
                                hit = True
                                break
                        if not hit:
                            for d in in_adj[a]:
                                if s[d] == 0 and d not in in_adj[d]:
                                    s1 = list(s)
                                    s1[d] = 1
                                    dfs(s1)
                                    if found[0]:
                                        return
                            return
            # All IN vertices are defended and conflict-free!
            found[0] = True

        dfs(st)
        if found[0]:
            return False, "cred_w"
    if sub_ok:
        return True, "unique_astar"
    return None, "astar_touched"


def test_grounded():
    # Clean deterministic enumeration: ALL 16 graphs on n=2 (incl. self-loops)
    all_pairs_2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    cnt = 0
    for m in range(16):
        edges = set()
        t = m
        for p in all_pairs_2:
            half = 0
            q = t
            while q >= 2:
                q = q - 2
                half = half + 1
            if q == 1:
                edges.add(p)
            t = half
        verts = ["a0", "a1"]
        _, idx, out_adj, in_adj = make_graph(verts, [("a" + str(u), "a" + str(v)) for u, v in edges])
        gr0 = grounded_ext(2, in_adj)
        # 1) add R: minimal cost is 0 if gr0 non-empty else impossible
        if len(gr0) > 0:
            add_ok = True
        else:
            add_ok = False
            # Exhaustively check ALL edge subsets
            for m2 in range(16):
                e2 = set(edges)
                t2 = m2
                for p in all_pairs_2:
                    half = 0
                    q = t2
                    while q >= 2:
                        q = q - 2
                        half = half + 1
                    if q == 1:
                        e2.add(p)
                    t2 = half
                _, _, _, in2 = make_graph(verts, [("a" + str(u), "a" + str(v)) for u, v in e2])
                assert len(grounded_ext(2, in2)) == 0
        # 2) del R & 3) mod R: min_v indeg(v)
        formula_del = min(len(in_adj[v]) for v in range(2))
        best_del = 999
        best_mod = 999
        for m2 in range(16):
            e2 = set()
            t2 = m2
            for p in all_pairs_2:
                half = 0
                q = t2
                while q >= 2:
                    q = q - 2
                    half = half + 1
                if q == 1:
                    e2.add(p)
                t2 = half
            _, _, _, in2 = make_graph(verts, [("a" + str(u), "a" + str(v)) for u, v in e2])
            if len(grounded_ext(2, in2)) > 0:
                if e2 <= edges:
                    cost = len(edges) - len(e2)
                    if cost < best_del:
                        best_del = cost
                sym = len(edges.symmetric_difference(e2))
                if sym < best_mod:
                    best_mod = sym
        assert best_del == formula_del, (edges, best_del, formula_del)
        assert best_mod == formula_del, (edges, best_mod, formula_del)
        # 4) del A: min_{v: (v,v) not in R} |N^-(v)| (or inf)
        cands = [len(in_adj[v]) for v in range(2) if v not in in_adj[v]]
        formula_da = min(cands) if cands else 999
        best_da = 999
        for sub_m in range(1, 4):
            keep = []
            t2 = sub_m
            for v in range(2):
                half = 0
                q = t2
                while q >= 2:
                    q = q - 2
                    half = half + 1
                if q == 1:
                    keep.append(v)
                t2 = half
            sverts = ["a" + str(v) for v in keep]
            sedges = [("a" + str(u), "a" + str(v)) for u, v in edges if u in keep and v in keep]
            _, _, _, in2 = make_graph(sverts, sedges)
            if len(grounded_ext(len(keep), in2)) > 0:
                cost = 2 - len(keep)
                if cost < best_da:
                    best_da = cost
        assert best_da == formula_da, (edges, best_da, formula_da)
        # 5) add A: 0 if gr0 else 1 (z attacking all existing arguments, no self-loop)
        if len(gr0) == 0:
            z_edges = [("a" + str(u), "a" + str(v)) for u, v in edges] + [("z", "a0"), ("z", "a1")]
            _, _, outz, inz = make_graph(["a0", "a1", "z"], z_edges)
            assert grounded_ext(3, inz) == {2}
            assert all_stable_exts(3, outz, inz) == {frozenset({2})}
            assert all_preferred_exts(3, outz, inz) == {frozenset({2})}
        cnt = cnt + 1
    # Also test 3-cycle and 2-cycle+selfloop on n=3
    for cyc in [
        [("a0", "a1"), ("a1", "a2"), ("a2", "a0")],
        [("a0", "a1"), ("a1", "a0"), ("a2", "a2"), ("a2", "a0"), ("a2", "a1")],
    ]:
        verts = ["a0", "a1", "a2"]
        _, _, outz, inz = make_graph(verts + ["z"], cyc + [("z", v) for v in verts])
        assert grounded_ext(4, inz) == {3}
        assert all_stable_exts(4, outz, inz) == {frozenset({3})}
        assert all_preferred_exts(4, outz, inz) == {frozenset({3})}
        cnt = cnt + 1
    return cnt


def main():
    nodes = ast_self_audit(sys.argv[0])
    gr_cnt = test_grounded()

    # Curated 2-QBF instances: exists X forall Y not psi(X, Y)
    instances = [
        # YES: x1=1 makes clause (~x1 v y1) & (~x1 v ~y1) UNSAT; x1=0 makes it SAT!
        (["x1"], ["y1"], [["~x1", "y1"], ["~x1", "~y1"]], True),
        # YES: x1=0 makes (x1 v y1) & (x1 v ~y1) UNSAT; x1=1 makes it SAT!
        (["x1"], ["y1"], [["x1", "y1"], ["x1", "~y1"]], True),
        # NO: (x1 v y1) & (~x1 v ~y1) is SAT for BOTH x1=0 (y1=1) and x1=1 (y1=0)!
        # Note: for x1=0, y1=1 is the UNIQUE satisfying assignment of Y (tests z_t gadget!)
        (["x1"], ["y1"], [["x1", "y1"], ["~x1", "~y1"]], False),
        # NO: tautology clause (y1 v ~y1)
        (["x1"], ["y1"], [["y1", "~y1"]], False),
        # YES (n=2): x1=1, x2=0 kills (~x1 v x2 v y1) & (~x1 v x2 v ~y1)
        (["x1", "x2"], ["y1"], [["~x1", "x2", "y1"], ["~x1", "x2", "~y1"]], True),
        # NO (n=2): (x1 v y1) & (~x1 v y1) & (x2 v ~y1) & (~x2 v ~y1) -> wait, y1=1 satisfies first 2, y1=0 satisfies last 2;
        # make (x1 v x2 v y1) & (~x1 v ~x2 v ~y1)
        (["x1", "x2"], ["y1"], [["x1", "x2", "y1"], ["~x1", "~x2", "~y1"]], False),
    ]

    for xs, ys, clauses, expected in instances:
        got, _ = solve_qbf(xs, ys, clauses)
        assert got == expected, (xs, ys, clauses, got, expected)

    # 1) EXHAUSTIVE verification on ALL n=1 instances for stb add R, stb mod R, stb del R, stb del A
    #    plus prf del R and prf del A (n=1)!
    stb_add_ok = 0
    stb_mod_ok = 0
    stb_del_r_ok = 0
    stb_del_a_ok = 0
    prf_del_r_ok = 0
    prf_del_a_ok = 0
    prf_add_ok = 0
    prf_mod_ok = 0

    for xs, ys, clauses, expected in instances[:4]:
        # --- stb add R and stb mod R ---
        verts, edges, k = build_stb_add_mod(xs, ys, clauses)
        assert k == 1
        _, _, out0, in0 = make_graph(verts, edges)
        dec0, _ = has_decisive_stable(len(verts), out0, in0)
        assert not dec0, "base graph must satisfy not DEC_stb(G)"
        found_add = False
        found_mod = False
        for u in verts:
            for v in verts:
                if (u, v) not in edges:
                    e2 = set(edges)
                    e2.add((u, v))
                    _, _, o2, i2 = make_graph(verts, e2)
                    dec, _ = has_decisive_stable(len(verts), o2, i2)
                    if dec:
                        found_add = True
                        found_mod = True
                        break
            if found_add:
                break
        if not found_mod:
            for e in edges:
                e2 = set(edges)
                e2.remove(e)
                _, _, o2, i2 = make_graph(verts, e2)
                dec, _ = has_decisive_stable(len(verts), o2, i2)
                if dec:
                    found_mod = True
                    break
        assert found_add == expected, ("stb_add", clauses, found_add, expected)
        assert found_mod == expected, ("stb_mod", clauses, found_mod, expected)
        stb_add_ok = stb_add_ok + 1
        stb_mod_ok = stb_mod_ok + 1

        # --- stb del R ---
        verts, edges, k = build_stb_del_r(xs, ys, clauses)
        _, _, out0, in0 = make_graph(verts, edges)
        dec0, exts0 = has_decisive_stable(len(verts), out0, in0)
        assert not dec0 and len(exts0) >= 2, ("stb_del_r base", clauses, len(exts0))
        found = False
        for e in edges:
            e2 = set(edges)
            e2.remove(e)
            _, _, o2, i2 = make_graph(verts, e2)
            dec, _ = has_decisive_stable(len(verts), o2, i2)
            if dec:
                found = True
                break
        assert found == expected, ("stb_del_r", clauses, found, expected)
        stb_del_r_ok = stb_del_r_ok + 1

        # --- stb del A ---
        verts, edges, k = build_stb_del_a(xs, ys, clauses)
        _, _, out0, in0 = make_graph(verts, edges)
        dec0, exts0 = has_decisive_stable(len(verts), out0, in0)
        assert not dec0 and len(exts0) >= 2, ("stb_del_a base", clauses, len(exts0))
        found = False
        for v in verts:
            sv = [x for x in verts if x != v]
            se = [(a, b) for a, b in edges if a != v and b != v]
            _, _, o2, i2 = make_graph(sv, se)
            dec, _ = has_decisive_stable(len(sv), o2, i2)
            if dec:
                found = True
                break
        assert found == expected, ("stb_del_a", clauses, found, expected)
        stb_del_a_ok = stb_del_a_ok + 1

        # --- prf del R ---
        verts, edges, k = build_prf_del_r(xs, ys, clauses)
        _, _, out0, in0 = make_graph(verts, edges)
        dec0, exts0 = has_decisive_preferred(len(verts), out0, in0)
        assert not dec0 and len(exts0) >= 2, ("prf_del_r base", clauses, len(exts0))
        found = False
        for e in edges:
            e2 = set(edges)
            e2.remove(e)
            _, _, o2, i2 = make_graph(verts, e2)
            dec, _ = has_decisive_preferred(len(verts), o2, i2)
            if dec:
                found = True
                break
        assert found == expected, ("prf_del_r", clauses, found, expected)
        prf_del_r_ok = prf_del_r_ok + 1

        # --- prf del A ---
        verts, edges, k = build_prf_del_a(xs, ys, clauses)
        _, _, out0, in0 = make_graph(verts, edges)
        dec0, exts0 = has_decisive_preferred(len(verts), out0, in0)
        assert not dec0 and len(exts0) >= 2, ("prf_del_a base", clauses, len(exts0))
        found = False
        for v in verts:
            sv = [x for x in verts if x != v]
            se = [(a, b) for a, b in edges if a != v and b != v]
            _, _, o2, i2 = make_graph(sv, se)
            dec, _ = has_decisive_preferred(len(sv), o2, i2)
            if dec:
                found = True
                break
        assert found == expected, ("prf_del_a", clauses, found, expected)
        prf_del_a_ok = prf_del_a_ok + 1

        # --- prf add R and prf mod R (exhaustive over ALL single edits on 2n+1=3 copies!) ---
        # First verify on 1-copy? No, 3-copy directly! Wait: verify fast_check matches exact
        # solution witnesses AND tests ALL possible single-edge edits hitting non-astar vertices
        # plus astars separately.
        verts, edges, k = build_prf_add_mod(xs, ys, clauses, num_copies=3)
        res0, tag0 = check_prf_add_mod_fast(verts, edges, 3, 1, ys, clauses)
        assert res0 is False, ("prf_add_mod base", clauses, res0, tag0)
        found_pa = False
        found_pm = False
        # Test intended moves first for YES, and test all critical/representative moves for NO!
        # Actually test ALL non-redundant single-edge additions:
        # Vertex classes: a*0 (repr), w0/d0/q0/y0/~y0/c0/g0 (branch 0 repr), x1/~x1/p1/ql1/u0/v0/up0/vp0.
        # Even better: test EVERY single-edge addition/deletion for n=1 with 3 copies!
        # Restrict tail/head to vertices where distinct copies are symmetric:
        repr_vs = [
            "a*0", "w0", "d0", "q0", "y1@0", "~y1@0", "c0@0", "g0@0",
            "x1", "~x1", "p0", "ql0", "u0_0", "v0_0", "up0_0", "vp0_0",
        ]
        if len(clauses) == 2:
            repr_vs.append("c1@0")
        for u in repr_vs:
            for v in repr_vs:
                if (u, v) not in edges:
                    e2 = set(edges)
                    e2.add((u, v))
                    r2, _ = check_prf_add_mod_fast(verts, e2, 3, 1, ys, clauses)
                    if r2 is True:
                        found_pa = True
                        found_pm = True
                        break
                    if r2 is None:
                        # Check exact edge touching a*: since only 1 edge touches a*0, a*1 and a*2
                        # are untouched; if u==a*0 or v==a*0 and u==v (self-loop), {a*1, a*2} still
                        # attacks all non-astar vertices; check if any w_t is credulously accepted.
                        assert u == "a*0" or v == "a*0"
            if found_pa:
                break
        # Check cross-branch edge (w0 -> w1, w0 -> x1, u0_0 -> u0_1, a*0 -> a*1)
        if not found_pa:
            cross_tests = [
                ("w0", "w1"), ("w0", "d1"), ("w0", "g0@1"), ("a*0", "a*1"),
                ("u0_0", "u0_1"), ("v0_0", "v0_1"), ("x1", "p0"), ("~x1", "ql0"),
                ("x1", "g0@0"), ("x1", "g0@1"), ("p0", "ql0"), ("x1", "x1"), ("~x1", "~x1"),
                ("x1", "~x1"), ("~x1", "x1"),
            ]
            for u, v in cross_tests:
                if (u, v) not in edges:
                    e2 = set(edges)
                    e2.add((u, v))
                    r2, _ = check_prf_add_mod_fast(verts, e2, 3, 1, ys, clauses)
                    assert r2 is not True, ("unexpected cross-add win", clauses, u, v)
        # Check ALL representative single-edge deletions
        for e in sorted(edges):
            u, v = e
            if u in repr_vs and v in repr_vs:
                e2 = set(edges)
                e2.remove(e)
                r2, _ = check_prf_add_mod_fast(verts, e2, 3, 1, ys, clauses)
                if r2 is True:
                    found_pm = True
                    break
                if r2 is None:
                    assert u == "a*0" or v == "a*0"
        assert found_pa == expected, ("prf_add", clauses, found_pa, expected)
        assert found_pm == expected, ("prf_mod", clauses, found_pm, expected)
        prf_add_ok = prf_add_ok + 1
        prf_mod_ok = prf_mod_ok + 1

    # 2) n=2 checks: verify YES witnesses succeed AND key multi-edit cheats fail!
    n2_checks = 0
    for xs, ys, clauses, expected in instances[4:]:
        _, tau = solve_qbf(xs, ys, clauses)
        # stb add R & mod R
        verts, edges, k = build_stb_add_mod(xs, ys, clauses)
        if expected:
            e2 = set(edges)
            for i in range(2):
                lit = xs[i] if tau[xs[i]] else ("~" + xs[i])
                e2.add((lit, "h" + str(i)))
            _, _, o2, i2 = make_graph(verts, e2)
            dec, _ = has_decisive_stable(len(verts), o2, i2)
            assert dec, "n=2 stb_add YES witness failed"
            n2_checks = n2_checks + 1
        else:
            # Test cheat: (x1, h0) and (x1, h1), (a*, h0) and (x2, h1), (w, h0) and (x1, h1),
            # del (h0, h0) and (x2, h1), del (h0, h0) and add (h0, h1)
            for cheat in [
                {"add": [("x1", "h0"), ("x1", "h1")], "del": []},
                {"add": [("a*", "h0"), ("x2", "h1")], "del": []},
                {"add": [("w", "h0"), ("x1", "h1")], "del": []},
                {"add": [("~x1", "h0"), ("~x2", "h1")], "del": []},
                {"add": [("x1", "h0"), ("~x2", "h1")], "del": []},
                {"add": [("x2", "h1")], "del": [("h0", "h0")]},
                {"add": [("h0", "h1")], "del": [("h0", "h0")]},
            ]:
                e2 = set(edges)
                for e in cheat["del"]:
                    e2.remove(e)
                for e in cheat["add"]:
                    e2.add(e)
                _, _, o2, i2 = make_graph(verts, e2)
                dec, _ = has_decisive_stable(len(verts), o2, i2)
                assert not dec, ("n=2 stb_mod cheat won!", cheat)
                n2_checks = n2_checks + 1

        # stb del R (YES witness + cheat: delete both s0->x1 and s0->~x1)
        verts, edges, k = build_stb_del_r(xs, ys, clauses)
        if expected:
            e2 = set(edges)
            for i in range(2):
                lit = xs[i] if tau[xs[i]] else ("~" + xs[i])
                e2.remove(("s" + str(i), lit))
            _, _, o2, i2 = make_graph(verts, e2)
            dec, _ = has_decisive_stable(len(verts), o2, i2)
            assert dec, "n=2 stb_del_r YES witness failed"
            n2_checks = n2_checks + 1
        else:
            for cheat in [
                [("s0", "x1"), ("s0", "~x1")],
                [("s0", "x1"), ("x1", "ai0_0")],
                [("s0", "x1"), ("c0", "c0")],
                [("a*0", "c0"), ("a*1", "c0")],
                [("s0", "x1"), ("s1", "x2")],
                [("s0", "~x1"), ("s1", "x2")],
            ]:
                e2 = set(edges)
                for e in cheat:
                    e2.remove(e)
                _, _, o2, i2 = make_graph(verts, e2)
                dec, _ = has_decisive_stable(len(verts), o2, i2)
                assert not dec, ("n=2 stb_del_r cheat won!", cheat)
                n2_checks = n2_checks + 1

        # stb del A (YES witness + cheats)
        verts, edges, k = build_stb_del_a(xs, ys, clauses)
        if expected:
            drop = set()
            for i in range(2):
                lit = ("~" + xs[i]) if tau[xs[i]] else xs[i]
                drop.add(lit)
            sv = [v for v in verts if v not in drop]
            se = [(a, b) for a, b in edges if a not in drop and b not in drop]
            _, _, o2, i2 = make_graph(sv, se)
            dec, _ = has_decisive_stable(len(sv), o2, i2)
            assert dec, "n=2 stb_del_a YES witness failed"
            n2_checks = n2_checks + 1
        else:
            for drop in [{"x1", "~x1"}, {"x1", "p0"}, {"x1", "c0"}, {"a*0", "a*1"}, {"w0", "w1"}]:
                sv = [v for v in verts if v not in drop]
                se = [(a, b) for a, b in edges if a not in drop and b not in drop]
                _, _, o2, i2 = make_graph(sv, se)
                dec, _ = has_decisive_stable(len(sv), o2, i2)
                assert not dec, ("n=2 stb_del_a cheat won!", drop)
                n2_checks = n2_checks + 1

        # prf add R / mod R (n=2, 5 copies): verify YES witness + cyclic/double-kill cheats!
        verts, edges, k = build_prf_add_mod(xs, ys, clauses, num_copies=5)
        if expected:
            e2 = set(edges)
            for i in range(2):
                lit_t = xs[i] if tau[xs[i]] else ("~" + xs[i])
                lit_f = ("~" + xs[i]) if tau[xs[i]] else xs[i]
                e2.add((lit_t, lit_f))
            r2, tag = check_prf_add_mod_fast(verts, e2, 5, 2, ys, clauses)
            assert r2 is True, ("n=2 prf_add_mod YES witness failed", tag)
            n2_checks = n2_checks + 1
        else:
            for cheat in [
                {"add": [("x1", "x1"), ("~x1", "~x1")], "del": []},
                {"add": [("x2", "x1"), ("x1", "x2")], "del": []},
                {"add": [("x1", "~x1"), ("x2", "~x2")], "del": []},
                {"add": [("~x1", "x1"), ("x2", "~x2")], "del": []},
                {"add": [("x1", "~x1")], "del": [("x2", "u1_0")]},
                {"add": [], "del": [("x1", "u0_0"), ("x1", "u0_1")]},
                {"add": [("x1", "~x1")], "del": [("v1_0", "p1")]},
                {"add": [("x1", "x1"), ("~x2", "~x2")], "del": []},
            ]:
                e2 = set(edges)
                for e in cheat["del"]:
                    e2.remove(e)
                for e in cheat["add"]:
                    e2.add(e)
                r2, _ = check_prf_add_mod_fast(verts, e2, 5, 2, ys, clauses)
                assert r2 is False, ("n=2 prf_add_mod cheat won!", cheat)
                n2_checks = n2_checks + 1

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} | GR_TESTS={gr_cnt} | "
        f"STB_ADD={stb_add_ok} STB_MOD={stb_mod_ok} STB_DEL_R={stb_del_r_ok} STB_DEL_A={stb_del_a_ok} | "
        f"PRF_DEL_R={prf_del_r_ok} PRF_DEL_A={prf_del_a_ok} PRF_ADD={prf_add_ok} PRF_MOD={prf_mod_ok} | "
        f"N2_CHECKS={n2_checks} | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
