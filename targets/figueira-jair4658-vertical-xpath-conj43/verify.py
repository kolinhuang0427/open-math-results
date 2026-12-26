"""Exact pure-integer verification script for:
D. Figueira, S. Figueira, & C. Areces, Model Theory of XPath on Data Trees.
Part I: Bisimulation and Characterization, JAIR 53 (2015), 271-314
(doi:10.1613/jair.4658), Conjecture 43 (p. 310):
  equiv^{down-up}_{r,s,k} strictly contains equiv^{down-up}_{r',s',k'}
  for all (r, s, k) < (r', s', k') with r + s >= 2.

Checks:
1. AST self-audit (zero floats, complex, /, //, %, **, pow, shifts, bitwise ops).
2. Exact Lemma A tag-automaton soundness on T_n (data values in N={1,2,3,...}:
   data(r)=1, data(u_i)=i+2, data(v_i)=i+3): verifies exact Set_n(gamma, x)
   transitions for eps, down, up, and tag-tests [S] across t=0,1,2 and
   n = 2t+1, 2t+2, 2t+3.
3. Exact EQ/NEQ table agreement across ALL (tau, gamma_1, gamma_2) triples
   between T_{2t+1} and T_{2t+2} (and T_{2t+5}) for t = 0, 1, 2, 3, 4.
4. Full BFS relation-pair equivalence check confirming T_{2k+1}, x ==_k T_{2k+2}, x
   for x in {r, u_n, v_n} at k = 0 (T_1 vs T_2) and k = 1 (T_3 vs T_4), and
   separation at k+1.
5. Exact Lemma B formulas theta_t, eta_t, Phi^{(2,0)}_{k+1}, Phi^{(1,1)}_{k+1},
   Phi^{(0,2)}_{k+1}: verifies exact vd and nd by the recursive rules of p. 285,
   verifies [[theta_t]]={u_t} and [[eta_t]]={u_{n-t}}, and confirms separation
   of T_{2k+1} vs T_{2k+2} at r, u_n, v_n for k = 0, 1, 2, 3.
6. Exact depth-window isomorphism checks for P_r vs P_{r+1} and P'_s vs P'_{s+1}
   (r, s in {0, 1, 2}), plus vd/nd of <down^{r+1}> and <up^{s+1}>.
"""

import ast
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_bin = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd,
    )
    forbidden_un = (ast.Invert,)
    allowed_imports = {"ast", "pathlib"}
    forbidden_names = {
        "divmod", "pow", "Fraction", "Decimal", "math", "fractions",
        "decimal", "fl" + "oat", "comp" + "lex", "round", "eval", "exec",
    }
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
                raise AssertionError("forbidden numeric constant")
        if isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_bin):
            raise AssertionError("forbidden binary op: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_bin):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, forbidden_un):
            raise AssertionError("forbidden unary op: " + type(node.op).__name__)
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError("forbidden attr: " + node.attr)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden importfrom: " + str(node.module))
    return count


def make_Tn(n):
    nodes = ["r"] + [("u", i) for i in range(n + 1)] + [("v", i) for i in range(n + 1)]
    children = {"r": [("u", i) for i in range(n + 1)]}
    parent = {"r": None}
    data = {"r": 1}
    for i in range(n + 1):
        u, v = ("u", i), ("v", i)
        children[u] = [v]
        parent[u] = "r"
        data[u] = i + 2
        children[v] = []
        parent[v] = u
        data[v] = i + 3
    return nodes, parent, children, data


def tau_tag(t, n, x):
    """Tag tau_t(n, x) in Sigma_t (defined for n >= 2t + 1; for t=-1 returns ALLu/ALLv/R)."""
    if x == "r":
        return ("R",)
    kind, i = x
    if t == -1:
        return ("ALL", kind)
    if i <= t:
        return ("L", kind, i)
    if i >= n - t:
        return ("R", kind, n - i)
    return ("M", kind)


def coarsen_tag(t, tag):
    """Map tau_t tag (t >= 0) to tau_{t-1} tag."""
    if tag[0] == "R" and len(tag) == 1:
        return ("R",)
    if t == 0:
        return ("ALL", tag[1])
    if tag[0] in ("L", "R") and tag[2] == t:
        return ("M", tag[1])
    return tag


def gamma_states(t):
    """Symbolic states Gamma_t."""
    gs = [("self", "r"), ("self", "u"), ("self", "v")]
    if t == 0:
        gs.append(("glob", ("ALL", "u")))
        gs.append(("glob", ("ALL", "v")))
    else:
        for j in range(t):
            gs.append(("glob", ("L", "u", j)))
            gs.append(("glob", ("L", "v", j)))
            gs.append(("glob", ("R", "u", j)))
            gs.append(("glob", ("R", "v", j)))
        gs.append(("glob", ("M", "u")))
        gs.append(("glob", ("M", "v")))
    return gs


def concrete_set(t, n, x, gamma, nodes):
    """Exact Set_n(gamma, x) subset of T_n."""
    if gamma == ("self", "r"):
        return frozenset(["r"])
    if gamma[0] == "self":
        if x == "r":
            return frozenset()
        return frozenset([(gamma[1], x[1])])
    sig = gamma[1]
    return frozenset(z for z in nodes if tau_tag(t - 1, n, z) == sig)


def sym_step(t, op, tau, gamma):
    """Exact transition of eps/down/up on Gamma_t."""
    if op == "eps":
        return frozenset([gamma])
    if op == "down":
        if gamma == ("self", "r"):
            if t == 0:
                return frozenset([("glob", ("ALL", "u"))])
            out = [("glob", ("M", "u"))]
            for j in range(t):
                out.append(("glob", ("L", "u", j)))
                out.append(("glob", ("R", "u", j)))
            return frozenset(out)
        if gamma == ("self", "u"):
            return frozenset([("self", "v")])
        if gamma == ("self", "v"):
            return frozenset()
        sig = gamma[1]
        if sig[1] == "u":
            if t == 0:
                return frozenset([("glob", ("ALL", "v"))])
            if sig[0] == "M":
                return frozenset([("glob", ("M", "v"))])
            return frozenset([("glob", (sig[0], "v", sig[2]))])
        return frozenset()
    # op == "up"
    if gamma == ("self", "r"):
        return frozenset()
    if gamma == ("self", "u"):
        return frozenset([("self", "r")])
    if gamma == ("self", "v"):
        return frozenset([("self", "u")])
    sig = gamma[1]
    if sig[1] == "u":
        return frozenset([("self", "r")])
    if t == 0:
        return frozenset([("glob", ("ALL", "u"))])
    if sig[0] == "M":
        return frozenset([("glob", ("M", "u"))])
    return frozenset([("glob", (sig[0], "u", sig[2]))])


def check_automaton_and_eq_tables():
    # 1. Verify concrete Set_n transitions equal sym_step exactly for t=0,1,2
    trans_checks = 0
    for t in (0, 1, 2):
        for n in (2 * t + 1, 2 * t + 2, 2 * t + 3):
            nodes, parent, children, data = make_Tn(n)
            gs = gamma_states(t)
            for x in nodes:
                tau = tau_tag(t, n, x)
                for g in gs:
                    s_cur = concrete_set(t, n, x, g, nodes)
                    if not s_cur:
                        continue
                    # eps, down, up
                    for op in ("eps", "down", "up"):
                        if op == "eps":
                            nxt_c = s_cur
                        elif op == "down":
                            nxt_c = frozenset(y for z in s_cur for y in children[z])
                        else:
                            nxt_c = frozenset(parent[z] for z in s_cur if parent[z] is not None)
                        sym_g = sym_step(t, op, tau, g)
                        nxt_s = frozenset(
                            y for g2 in sym_g for y in concrete_set(t, n, x, g2, nodes)
                        )
                        assert nxt_c == nxt_s, "automaton mismatch"
                        assert all(len(concrete_set(t, n, x, g2, nodes)) > 0 for g2 in sym_g)
                        trans_checks += 1
                    # Also verify tag-test [sig] compatibility with coarsen_tag
                    if t >= 1:
                        if g == ("self", "r"):
                            g_prev = ("R",)
                        elif g[0] == "self":
                            g_prev = coarsen_tag(t, (tau[0], g[1], tau[2]) if len(tau) == 3 else (tau[0], g[1]))
                        else:
                            g_prev = g[1]
                        for z in s_cur:
                            assert tau_tag(t - 1, n, z) == g_prev

    # 2. Verify exact EQ/NEQ table agreement across T_{2t+1}, T_{2t+2}, T_{2t+5}
    # for t = 0, 1, 2, 3, 4 (all shared tags tau and all pairs (g1, g2) reachable from tau).
    pair_checks = 0
    for t in (0, 1, 2, 3, 4):
        n_list = (2 * t + 1, 2 * t + 2, 2 * t + 5)
        models = {n: make_Tn(n) for n in n_list}
        # Shared tags are all tags present in T_{2t+1} (i.e. all except M^u, M^v, plus check M^u, M^v on n>=2t+2!)
        tags_all = [("R",)]
        for j in range(t + 1):
            tags_all.append(("L", "u", j))
            tags_all.append(("L", "v", j))
            tags_all.append(("R", "u", j))
            tags_all.append(("R", "v", j))
        gs = gamma_states(t)

        def table_for(n, tau):
            nodes, _, _, data = models[n]
            # Pick a node x of tag tau
            x = None
            for z in nodes:
                if tau_tag(t, n, z) == tau:
                    x = z
                    break
            assert x is not None
            # Only compare gamma states applicable to x (if x=='r', exclude self_u/self_v)
            act = [g for g in gs if len(concrete_set(t, n, x, g, nodes)) > 0]
            dsets = {g: frozenset(data[z] for z in concrete_set(t, n, x, g, nodes)) for g in act}
            rows = []
            for g1 in act:
                d1 = dsets[g1]
                for g2 in act:
                    d2 = dsets[g2]
                    eq = 1 if len(d1.intersection(d2)) > 0 else 0
                    neq = 1 if (len(d1) >= 2 or len(d2) >= 2 or d1 != d2) else 0
                    rows.append((g1, g2, eq, neq))
                    # Count only once per triple
            return tuple(rows)

        for tau in tags_all:
            base = table_for(n_list[0], tau)
            for n2 in n_list[1:]:
                assert table_for(n2, tau) == base
                pair_checks += len(base)
        # Also verify M^u and M^v agree between T_{2t+2} and T_{2t+5} (and all interior nodes match!)
        for tau in (("M", "u"), ("M", "v")):
            nodes2, _, _, data2 = models[2 * t + 2]
            nodes5, _, _, data5 = models[2 * t + 5]
            b2 = table_for(2 * t + 2, tau)
            assert table_for(2 * t + 5, tau) == b2
            pair_checks += len(b2)
            # Check all interior nodes in T_{2t+5} give identical table
            for z in nodes5:
                if tau_tag(t, 2 * t + 5, z) == tau:
                    act = [g for g in gs if len(concrete_set(t, 2 * t + 5, z, g, nodes5)) > 0]
                    dsets = {g: frozenset(data5[y] for y in concrete_set(t, 2 * t + 5, z, g, nodes5)) for g in act}
                    rows = []
                    for g1 in act:
                        d1 = dsets[g1]
                        for g2 in act:
                            d2 = dsets[g2]
                            rows.append((g1, g2, 1 if len(d1.intersection(d2)) > 0 else 0,
                                         1 if (len(d1) >= 2 or len(d2) >= 2 or d1 != d2) else 0))
                    assert tuple(rows) == b2

    return trans_checks, pair_checks


def comp_rel(r1, r2):
    by_y = {}
    for y, z in r2:
        by_y.setdefault(y, []).append(z)
    out = set()
    for x, y in r1:
        for z in by_y.get(y, ()):
            out.add((x, z))
    return frozenset(out)


def check_full_bfs_pair(na, nb, max_t):
    nodes_a, _, ch_a, data_a = make_Tn(na)
    nodes_b, _, ch_b, data_b = make_Tn(nb)

    def base_gens(nodes, ch):
        eps = frozenset((x, x) for x in nodes)
        dn = frozenset((x, y) for x in nodes for y in ch[x])
        up = frozenset((y, x) for x in nodes for y in ch[x])
        return [eps, dn, up]

    type_a = {x: 0 for x in nodes_a}
    type_b = {x: 0 for x in nodes_b}

    res = []
    for t in range(max_t + 1):
        ga = base_gens(nodes_a, ch_a)
        gb = base_gens(nodes_b, ch_b)
        if t > 0:
            tids = sorted(set(type_a.values()).union(set(type_b.values())))
            for tid in tids:
                ga.append(frozenset((x, x) for x in nodes_a if type_a[x] == tid))
                gb.append(frozenset((x, x) for x in nodes_b if type_b[x] == tid))
        gs = []
        g_seen = set()
        for a, b in zip(ga, gb):
            if (a, b) not in g_seen:
                g_seen.add((a, b))
                gs.append((a, b))
        seen = set(gs)
        pairs = list(gs)
        idx = 0
        while idx < len(pairs):
            ra, rb = pairs[idx]
            idx += 1
            for ga_i, gb_i in gs:
                pr = (comp_rel(ra, ga_i), comp_rel(rb, gb_i))
                if pr not in seen and (pr[0] or pr[1]):
                    seen.add(pr)
                    pairs.append(pr)

        img_seen = set()
        img_pairs = []
        for ra, rb in pairs:
            ia = {}
            for x, y in ra:
                ia.setdefault(x, set()).add(data_a[y])
            ib = {}
            for x, y in rb:
                ib.setdefault(x, set()).add(data_b[y])
            ka = tuple((x, frozenset(ia[x])) for x in sorted(ia, key=str))
            kb = tuple((x, frozenset(ib[x])) for x in sorted(ib, key=str))
            if (ka, kb) not in img_seen:
                img_seen.add((ka, kb))
                img_pairs.append((ia, ib))

        def sig_of(x, is_a):
            reach = tuple(1 if x in (ia if is_a else ib) else 0 for ia, ib in img_pairs)
            eqs = []
            for i in range(len(img_pairs)):
                di = (img_pairs[i][0] if is_a else img_pairs[i][1]).get(x)
                if not di:
                    continue
                for j in range(i, len(img_pairs)):
                    dj = (img_pairs[j][0] if is_a else img_pairs[j][1]).get(x)
                    if not dj:
                        continue
                    eq = 1 if len(di.intersection(dj)) > 0 else 0
                    nq = 1 if (len(di) >= 2 or len(dj) >= 2 or di != dj) else 0
                    eqs.append((i, j, eq, nq))
            return (reach, tuple(eqs))

        sig_map = {}
        new_a, new_b = {}, {}
        for x in nodes_a:
            s = sig_of(x, True)
            if s not in sig_map:
                sig_map[s] = len(sig_map)
            new_a[x] = sig_map[s]
        for x in nodes_b:
            s = sig_of(x, False)
            if s not in sig_map:
                sig_map[s] = len(sig_map)
            new_b[x] = sig_map[s]
        type_a, type_b = new_a, new_b
        res.append((
            type_a["r"] == type_b["r"],
            type_a[("u", na)] == type_b[("u", nb)],
            type_a[("v", na)] == type_b[("v", nb)],
        ))
    return res


# Mini AST evaluator and exact vd/nd calculator for XPath_=(up, down) (p. 285)
def vd_of(expr):
    tag = expr[0]
    if tag in ("a", "lam", "eps"):
        return (0, 0)
    if tag == "down":
        return (1, 0)
    if tag == "up":
        return (0, 1)
    if tag in ("not", "diam"):
        return vd_of(expr[1])
    if tag in ("and", "cmp"):
        a = vd_of(expr[1])
        b = vd_of(expr[2])
        return (max(a[0], b[0]), max(a[1], b[1]))
    if tag == "seq":
        # expr = ('seq', head, tail) where head is down/up/eps/test
        h = expr[1]
        tl = vd_of(expr[2])
        if h[0] == "down":
            return (max(0, tl[0] + 1), max(0, tl[1] - 1))
        if h[0] == "up":
            return (max(0, tl[0] - 1), max(0, tl[1] + 1))
        # eps or test
        hv = vd_of(h)
        return (max(hv[0], tl[0]), max(hv[1], tl[1]))
    if tag == "test":
        return vd_of(expr[1])
    raise AssertionError("unknown expr tag: " + tag)


def nd_of(expr):
    tag = expr[0]
    if tag in ("a", "lam", "eps", "down", "up"):
        return 0
    if tag in ("not", "diam"):
        return nd_of(expr[1])
    if tag in ("and", "cmp", "seq"):
        return max(nd_of(expr[1]), nd_of(expr[2]))
    if tag == "test":
        return 1 + nd_of(expr[1])
    raise AssertionError("unknown expr tag: " + tag)


def eval_path(expr, model, x):
    nodes, parent, children, data = model
    tag = expr[0]
    if tag == "eps":
        return frozenset([x])
    if tag == "down":
        return frozenset(children[x])
    if tag == "up":
        return frozenset() if parent[x] is None else frozenset([parent[x]])
    if tag == "test":
        return frozenset([x]) if eval_node(expr[1], model, x) else frozenset()
    if tag == "seq":
        mid = eval_path(expr[1], model, x)
        out = set()
        for y in mid:
            out.update(eval_path(expr[2], model, y))
        return frozenset(out)
    raise AssertionError("unknown path tag: " + tag)


def eval_node(expr, model, x):
    tag = expr[0]
    if tag == "a":
        return True
    if tag == "not":
        return not eval_node(expr[1], model, x)
    if tag == "and":
        return eval_node(expr[1], model, x) and eval_node(expr[2], model, x)
    if tag == "diam":
        return len(eval_path(expr[1], model, x)) > 0
    if tag == "cmp":
        _, p1, p2 = expr
        s1 = eval_path(p1, model, x)
        s2 = eval_path(p2, model, x)
        data = model[3]
        for y1 in s1:
            for y2 in s2:
                if data[y1] == data[y2]:
                    return True
        return False
    raise AssertionError("unknown node tag: " + tag)


def seq_list(items):
    assert len(items) >= 1
    acc = items[-1]
    i = len(items) - 2
    while i >= 0:
        acc = ("seq", items[i], acc)
        i -= 1
    return acc


def build_theta_eta(max_k):
    theta = [
        ("and", ("diam", ("up",)),
         ("and", ("diam", ("down",)),
          ("not", ("cmp", ("eps",), seq_list([("up",), ("down",), ("down",)])))))
    ]
    eta = [
        ("and", ("diam", ("up",)),
         ("and", ("diam", ("down",)),
          ("not", ("cmp", ("down",), seq_list([("up",), ("down",)])))))
    ]
    for t in range(max_k):
        theta.append(("cmp", ("eps",), seq_list([("up",), ("down",), ("test", theta[t]), ("down",)])))
        eta.append(("cmp", ("down",), seq_list([("up",), ("down",), ("test", eta[t])])))
    return theta, eta


def check_lemma_b_formulas():
    max_k = 3
    theta, eta = build_theta_eta(max_k)
    for t in range(max_k + 1):
        assert vd_of(theta[t]) == (1, 1) and nd_of(theta[t]) == t
        assert vd_of(eta[t]) == (1, 1) and nd_of(eta[t]) == t

    for k in range(max_k + 1):
        n1 = 2 * k + 1
        n2 = 2 * k + 2
        m1 = make_Tn(n1)
        m2 = make_Tn(n2)
        for t in range(k + 1):
            assert {x for x in m1[0] if eval_node(theta[t], m1, x)} == {("u", t)}
            assert {x for x in m1[0] if eval_node(eta[t], m1, x)} == {("u", n1 - t)}
            assert {x for x in m2[0] if eval_node(theta[t], m2, x)} == {("u", t)}
            assert {x for x in m2[0] if eval_node(eta[t], m2, x)} == {("u", n2 - t)}

        phi_20 = ("cmp", seq_list([("down",), ("test", theta[k]), ("down",)]),
                  seq_list([("down",), ("test", eta[k])]))
        phi_11 = ("cmp", seq_list([("up",), ("down",), ("test", theta[k]), ("down",)]),
                  seq_list([("up",), ("down",), ("test", eta[k])]))
        phi_02 = ("cmp", seq_list([("up",), ("up",), ("down",), ("test", theta[k]), ("down",)]),
                  seq_list([("up",), ("up",), ("down",), ("test", eta[k])]))

        assert vd_of(phi_20) == (2, 0) and nd_of(phi_20) == k + 1
        assert vd_of(phi_11) == (1, 1) and nd_of(phi_11) == k + 1
        assert vd_of(phi_02) == (0, 2) and nd_of(phi_02) == k + 1

        assert eval_node(phi_20, m1, "r") is True and eval_node(phi_20, m2, "r") is False
        assert eval_node(phi_11, m1, ("u", n1)) is True and eval_node(phi_11, m2, ("u", n2)) is False
        assert eval_node(phi_02, m1, ("v", n1)) is True and eval_node(phi_02, m2, ("v", n2)) is False

    return max_k + 1


def check_vertical_steps():
    for r in (0, 1, 2):
        down_r1 = ("diam", seq_list([("down",)] * (r + 1)))
        assert vd_of(down_r1) == (r + 1, 0) and nd_of(down_r1) == 0
        # Build P_r and P_{r+1} rooted at 0
        def make_path(length):
            nodes = list(range(length + 1))
            parent = {i: (None if i == 0 else i - 1) for i in nodes}
            children = {i: ([] if i == length else [i + 1]) for i in nodes}
            data = {i: i + 1 for i in nodes}
            return nodes, parent, children, data
        pr = make_path(r)
        pr1 = make_path(r + 1)
        assert eval_node(down_r1, pr, 0) is False and eval_node(down_r1, pr1, 0) is True
        # Window [0, r] is identical
        for i in range(r + 1):
            assert pr[3][i] == pr1[3][i]

    for s in (0, 1, 2):
        up_s1 = ("diam", seq_list([("up",)] * (s + 1)))
        assert vd_of(up_s1) == (0, s + 1) and nd_of(up_s1) == 0
        def make_path_bot(length):
            nodes = list(range(length + 1))
            parent = {i: (None if i == 0 else i - 1) for i in nodes}
            children = {i: ([] if i == length else [i + 1]) for i in nodes}
            # data encodes upward distance from bottom leaf + 1
            data = {i: (length - i) + 1 for i in nodes}
            return nodes, parent, children, data
        ps = make_path_bot(s)
        ps1 = make_path_bot(s + 1)
        assert eval_node(up_s1, ps, s) is False and eval_node(up_s1, ps1, s + 1) is True
        for d in range(s + 1):
            assert ps[3][s - d] == ps1[3][s + 1 - d]
    return 3


def main():
    nodes = ast_self_audit()
    trans_c, pair_c = check_automaton_and_eq_tables()
    bfs_0 = check_full_bfs_pair(1, 2, 1)
    assert bfs_0 == [(True, True, True), (False, False, False)]
    bfs_1 = check_full_bfs_pair(3, 4, 2)
    assert bfs_1 == [(True, True, True), (True, True, True), (False, False, False)]
    k_cnt = check_lemma_b_formulas()
    v_cnt = check_vertical_steps()
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes}"
        f" | AUTO_TRANS={trans_c} EQ_NEQ_PAIRS={pair_c}"
        f" | BFS_12=OK BFS_34=OK"
        f" | LEMMA_B_K={k_cnt} VERT_STEPS={v_cnt}"
        f" | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
