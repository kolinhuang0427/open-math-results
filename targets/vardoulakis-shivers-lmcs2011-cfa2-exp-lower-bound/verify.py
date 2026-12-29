"""Pure-integer verification for Vardoulakis & Shivers (LMCS 2011) CFA2 lower bounds."""
import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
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
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert not isinstance(nd.value, (float, complex))
        elif isinstance(nd, (ast.BinOp, ast.AugAssign)):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
            assert isinstance(nd, ast.BinOp), "AugAssign disallowed"
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert open_calls == 1
    return nodes


def check_sec55_exponents():
    def mul(a, b):
        return (a[0] + b[0], a[1] + b[1], a[2] + b[2])

    heap = (0, 1, 0)
    frame = (0, 1, 0)
    uapply = (1, 1, 1)
    capply = (1, 0, 1)
    state = mul(capply, mul(frame, heap))
    assert state == (1, 2, 1)
    seen = mul(uapply, state)
    assert seen == (2, 3, 2)
    tcallers = mul((1, 0, 0), mul(state, state))
    assert tcallers == (3, 4, 2)
    per_iter = mul(tcallers, seen)
    assert per_iter == (5, 7, 4)
    total = mul(seen, per_iter)
    assert total == (7, 10, 6)

    checked = 0
    for n in range(1, 7):
        e_state = 2 * n * n + n
        e_seen = 3 * n * n + 2 * n
        e_tc = 4 * n * n + 2 * n
        e_iter = e_tc + e_seen
        e_tot = e_seen + e_iter
        assert e_state == n * n + n * n + n
        assert e_seen == (n * n + n) + e_state
        assert e_iter == 7 * n * n + 4 * n
        assert e_tot == 10 * n * n + 6 * n
        checked = checked + 1
    return checked


def check_dube_splitting():
    expected = 1
    counts = []
    for n in range(1, 7):
        expected = expected * 2
        frames = [()]
        for _i in range(n):
            nxt = []
            for fr in frames:
                nxt.append(fr + ("lam3",))
                nxt.append(fr + ("lam4",))
            frames = nxt
        assert len(frames) == expected
        assert len(set(frames)) == expected
        counts.append(len(frames))
    assert counts == [2, 4, 8, 16, 32, 64]
    return counts


def validate_and_analyze_ast(root_ulam, max_arity):
    """Validate finite acyclic alphatized Fig. 1 / multi-arg CPS AST and compute Def. 1.1 LV/S?/H?."""
    assert isinstance(root_ulam, tuple) and root_ulam[0] == "ulam"
    labels = set()
    bound_vars = set()
    ulams = {}
    clams = {}
    lv_of = {}
    heap_sites = set()
    heap_vars = set()
    ast_max_arity = [0]

    def add_label(lbl):
        assert isinstance(lbl, str) and lbl not in labels, "duplicate label: " + str(lbl)
        labels.add(lbl)

    def add_bound(v):
        assert isinstance(v, str) and v not in bound_vars, "non-alphatized var: " + str(v)
        bound_vars.add(v)

    def walk_uexp(expr, site_lbl, lv, vscope, kscope):
        kind = expr[0]
        if kind == "ulam":
            walk_ulam(expr, vscope, kscope)
        elif kind == "var":
            v = expr[1]
            assert v in vscope, "unbound var: " + str(v)
            if v not in lv:
                heap_sites.add((site_lbl, v))
                heap_vars.add(v)
        else:
            raise AssertionError("invalid user expr (no first-class continuations): " + str(expr))

    def walk_cexp(expr, kscope):
        kind = expr[0]
        if kind == "kvar":
            assert expr[1] in kscope, "unbound kvar: " + str(expr[1])
        elif kind == "halt":
            pass
        else:
            raise AssertionError("invalid cont expr: " + str(expr))

    def walk_call(call, lv, vscope, kscope):
        kind = call[0]
        if kind == "ucall":
            _, clbl, fn_e, arg_es, q_e = call
            add_label(clbl)
            lv_of[clbl] = lv
            assert isinstance(arg_es, tuple) and 1 <= len(arg_es) <= max_arity
            if len(arg_es) > ast_max_arity[0]:
                ast_max_arity[0] = len(arg_es)
            walk_uexp(fn_e, clbl, lv, vscope, kscope)
            for ae in arg_es:
                walk_uexp(ae, clbl, lv, vscope, kscope)
            if q_e[0] == "clam":
                _, qlbl, qparam, qbody = q_e
                add_label(qlbl)
                add_bound(qparam)
                clams[qlbl] = q_e
                lv_of[qlbl] = lv
                walk_call(qbody, lv.union({qparam}), vscope.union({qparam}), kscope)
            else:
                walk_cexp(q_e, kscope)
        elif kind == "ccall":
            _, clbl, q_e, arg_e = call
            add_label(clbl)
            lv_of[clbl] = lv
            walk_uexp(arg_e, clbl, lv, vscope, kscope)
            if q_e[0] == "clam":
                _, qlbl, qparam, qbody = q_e
                add_label(qlbl)
                add_bound(qparam)
                clams[qlbl] = q_e
                lv_of[qlbl] = lv
                walk_call(qbody, lv.union({qparam}), vscope.union({qparam}), kscope)
            else:
                walk_cexp(q_e, kscope)
        else:
            raise AssertionError("invalid call: " + str(call))

    def walk_ulam(node, outer_vscope, outer_kscope):
        _, ulbl, params, kparam, body = node
        add_label(ulbl)
        assert isinstance(params, tuple) and 1 <= len(params) <= max_arity
        if len(params) > ast_max_arity[0]:
            ast_max_arity[0] = len(params)
        for p in params:
            add_bound(p)
        add_bound(kparam)
        ulams[ulbl] = node
        new_lv = frozenset(params)
        new_vscope = outer_vscope.union(params)
        # Fig. 1 (p. 3) no-first-class-control constraint: only kparam may appear free in body.
        new_kscope = frozenset({kparam})
        walk_call(body, new_lv, new_vscope, new_kscope)

    walk_ulam(root_ulam, frozenset(), frozenset())
    return ulams, clams, lv_of, heap_vars, heap_sites, ast_max_arity[0]


def frozen_map(d):
    items = []
    for k in sorted(d.keys()):
        items.append((k, tuple(sorted(d[k]))))
    return tuple(items)


def map_get(fm, key):
    for k, v in fm:
        if k == key:
            return v
    raise KeyError(key)


def map_set(fm, key, val_tuple):
    d = dict(fm)
    d[key] = val_tuple
    return frozen_map(d)


def map_join(fm, key, val_tuple):
    d = dict(fm)
    cur = set(d.get(key, ()))
    for x in val_tuple:
        cur.add(x)
    d[key] = tuple(sorted(cur))
    return frozen_map(d)


def run_cfa2(root_ulam, max_arity, entry_args, stack_filter, global_heap):
    ulams, clams, lv_of, heap_vars, heap_sites, ast_max_arity = validate_and_analyze_ast(
        root_ulam, max_arity
    )
    entry_label = root_ulam[1]
    g_heap = {}

    def g_heap_join(var, val_tuple):
        cur = g_heap.get(var)
        if cur is None:
            new_v = tuple(sorted(set(val_tuple)))
            g_heap[var] = new_v
            return True
        s = set(cur)
        old_len = len(s)
        for x in val_tuple:
            s.add(x)
        if len(s) > old_len:
            g_heap[var] = tuple(sorted(s))
            return True
        return False

    def eval_u(expr, site_lbl, tf, h):
        if expr[0] == "ulam":
            return (expr[1],)
        v = expr[1]
        if v in lv_of[site_lbl]:
            return map_get(tf, v)
        if global_heap:
            return g_heap[v]
        return map_get(h, v)

    def run_pass():
        g_changed = [False]
        init_state = ("uapply", entry_label, entry_args, ())
        seen = set()
        work = []
        summary_by_entry = {}
        callers = {}
        tcallers = {}
        final_states = set()

        def propagate(s1, s2):
            edge = (s1, s2)
            if edge not in seen:
                seen.add(edge)
                work.append(edge)

        def do_update(s1, s2, s3, s4):
            _, call2, tf2, _ = s2
            _, call2_lbl, fn_e, _, q_e = call2
            _, call4, tf4, h4 = s4
            _, call4_lbl, _, arg4 = call4
            dhat = eval_u(arg4, call4_lbl, tf4, h4)
            tf = tf2
            if stack_filter and fn_e[0] == "var" and fn_e[1] in lv_of[call2_lbl]:
                tf = map_set(tf2, fn_e[1], (s3[1],))
            ret_state = ("capply", q_e[1], dhat, tf, h4)
            propagate(s1, ret_state)

        propagate(init_state, init_state)
        while len(work) > 0:
            s1, s2 = work.pop()
            kind = s2[0]
            if kind == "uapply":
                _, ulabel, dhats, h = s2
                _, _, params, _, body = ulams[ulabel]
                assert len(params) == len(dhats)
                tf_d = {}
                h_next = h
                i = 0
                while i < len(params):
                    p = params[i]
                    dv = dhats[i]
                    tf_d[p] = dv
                    if p in heap_vars:
                        if global_heap:
                            if g_heap_join(p, dv):
                                g_changed[0] = True
                        else:
                            h_next = map_join(h_next, p, dv)
                    i = i + 1
                s3 = (body[0], body, frozen_map(tf_d), h_next)
                propagate(s1, s3)
            elif kind == "capply":
                _, clabel, dhat, tf, h = s2
                _, _, param, body = clams[clabel]
                tf_next = map_set(tf, param, dhat)
                h_next = h
                if param in heap_vars:
                    if global_heap:
                        if g_heap_join(param, dhat):
                            g_changed[0] = True
                    else:
                        h_next = map_join(h_next, param, dhat)
                s3 = (body[0], body, tf_next, h_next)
                propagate(s1, s3)
            elif kind == "ucall":
                _, call, tf, h = s2
                _, call_lbl, fn_e, arg_es, q_e = call
                fn_vals = eval_u(fn_e, call_lbl, tf, h)
                arg_vals = tuple(eval_u(ae, call_lbl, tf, h) for ae in arg_es)
                if q_e[0] == "clam":
                    for ul in fn_vals:
                        s3 = ("uapply", ul, arg_vals, h)
                        propagate(s3, s3)
                        lst = callers.get(s3)
                        if lst is None:
                            lst = []
                            callers[s3] = lst
                        tup = (s1, s2)
                        if tup not in lst:
                            lst.append(tup)
                        for ss2 in summary_by_entry.get(s3, ()):
                            do_update(s1, s2, s3, ss2)
                else:
                    assert q_e[0] in ("kvar", "halt")
                    for ul in fn_vals:
                        s3 = ("uapply", ul, arg_vals, h)
                        propagate(s3, s3)
                        lst = tcallers.get(s3)
                        if lst is None:
                            lst = []
                            tcallers[s3] = lst
                        tup = (s1, s2)
                        if tup not in lst:
                            lst.append(tup)
                        for ss2 in summary_by_entry.get(s3, ()):
                            propagate(s1, ss2)
            elif kind == "ccall":
                _, call, tf, h = s2
                _, call_lbl, q_e, arg_e = call
                if q_e[0] == "clam":
                    # Fig. 8 L6 Inner-CEval: ((lambda_gamma(u) body) arg_e).
                    dhat = eval_u(arg_e, call_lbl, tf, h)
                    propagate(s1, ("capply", q_e[1], dhat, tf, h))
                elif q_e[0] == "halt" or q_e[0] == "kvar":
                    if s1 == init_state:
                        dhat = eval_u(arg_e, call_lbl, tf, h)
                        h_out = frozen_map(g_heap) if global_heap else h
                        final_states.add(("halt", dhat, h_out))
                    else:
                        slist = summary_by_entry.get(s1)
                        if slist is None:
                            slist = []
                            summary_by_entry[s1] = slist
                        if s2 not in slist:
                            slist.append(s2)
                            for cs1, cs2 in callers.get(s1, ()):
                                do_update(cs1, cs2, s1, s2)
                            for ts1, _ in tcallers.get(s1, ()):
                                propagate(ts1, s2)
                else:
                    raise AssertionError("unexpected ccall q: " + str(q_e))
            else:
                raise AssertionError("unexpected state kind: " + kind)
        return final_states, seen, g_changed[0]

    final_states, seen, changed = run_pass()
    while global_heap and changed:
        final_states, seen, changed = run_pass()
    return final_states, seen, heap_vars, heap_sites, ast_max_arity


def build_3sat_unary_cps(num_vars, clauses):
    """Build finite acyclic alphatized strictly-unary Fig. 1 CPS AST for 3-SAT."""
    counter = [0]

    def fresh_lbl(prefix):
        counter[0] = counter[0] + 1
        return prefix + "_" + str(counter[0])

    def seq_call(fn_e, arg_e, bind_var, cont_call):
        cl = ("clam", fresh_lbl("cl"), bind_var, cont_call)
        return ("ucall", fresh_lbl("uc"), fn_e, (arg_e,), cl)

    def let_ulam(bind_var, ulam_node, cont_call):
        cl = ("clam", fresh_lbl("icl"), bind_var, cont_call)
        return ("ccall", fresh_lbl("ic"), cl, ulam_node)

    lam_d = ("ulam", "lam_d", ("u_d",), "k_d", ("ccall", fresh_lbl("c"), ("kvar", "k_d"), ("var", "u_d")))
    lam_d2 = (
        "ulam",
        "lam_d2",
        ("u_d2",),
        "k_d2",
        ("ccall", fresh_lbl("c"), ("kvar", "k_d2"), ("var", "u_d2")),
    )
    lam_ok = ("ulam", "lam_ok", ("u_ok",), "k_ok", ("ccall", fresh_lbl("c"), ("kvar", "k_ok"), lam_d2))
    lam_omega = (
        "ulam",
        "lam_omega",
        ("u_om",),
        "k_om",
        ("ucall", fresh_lbl("c"), ("var", "u_om"), (("var", "u_om"),), ("kvar", "k_om")),
    )
    lam_clos = ("ulam", "lam_clos", ("d_cl",), "k_cl", ("ccall", fresh_lbl("c"), ("kvar", "k_cl"), ("var", "f_m")))
    lam_merger = ("ulam", "lam_merger", ("f_m",), "k_m", ("ccall", fresh_lbl("c"), ("kvar", "k_m"), lam_clos))

    body = ("ccall", fresh_lbl("final"), ("kvar", "k_top"), ("var", "v_d"))
    idx = len(clauses) - 1
    while idx >= 0:
        c = clauses[idx]
        tag = str(idx)
        qvars = ["q_" + tag + "_0", "q_" + tag + "_1", "q_" + tag + "_2"]
        x1 = "x1_" + tag
        n12 = "n12_" + tag
        n123 = "n123_" + tag
        o123 = "o123_" + tag
        chk = "chk_" + tag
        body = seq_call(("var", chk), ("var", chk), "ig_c_" + tag, body)
        body = seq_call(("var", o123), ("var", "v_omega"), chk, body)
        body = seq_call(("var", n123), ("var", "v_ok"), o123, body)
        body = seq_call(("var", qvars[2]), ("var", n12), n123, body)
        body = seq_call(("var", qvars[1]), ("var", x1), n12, body)
        body = seq_call(("var", qvars[0]), ("var", "v_ok"), x1, body)
        r = 2
        while r >= 0:
            lit = c[r]
            if lit > 0:
                src_v = "x_" + str(lit)
            else:
                src_v = "nx_" + str(0 - lit)
            body = seq_call(("var", "v_d"), ("var", src_v), qvars[r], body)
            r = r - 1
        idx = idx - 1

    i = num_vars
    while i >= 1:
        body = seq_call(("var", "x_" + str(i)), ("var", "v_ok"), "nx_" + str(i), body)
        i = i - 1
    i = num_vars
    while i >= 1:
        body = seq_call(("var", "x_" + str(i)), ("var", "v_d"), "sp_" + str(i), body)
        i = i - 1
    i = num_vars
    while i >= 1:
        body = seq_call(("var", "clos"), ("var", "v_d"), "x_" + str(i), body)
        i = i - 1
    body = seq_call(("var", "v_merger"), ("var", "v_d"), "clos", body)
    body = seq_call(("var", "v_merger"), ("var", "v_ok"), "ig_m", body)
    body = let_ulam("v_merger", lam_merger, body)
    body = let_ulam("v_omega", lam_omega, body)
    body = let_ulam("v_ok", lam_ok, body)
    body = let_ulam("v_d", lam_d, body)
    return ("ulam", "lam_top", ("arg_top",), "k_top", body)


def build_alt_machine_multiarg(b_10_acc, b_11_acc):
    """Build finite acyclic alphatized multi-arg CPS AST with H? = empty (5-param self-passing)."""
    counter = [0]

    def fresh_lbl(prefix):
        counter[0] = counter[0] + 1
        return prefix + "_" + str(counter[0])

    def seq_call(fn_e, arg_es, bind_var, cont_call):
        cl = ("clam", fresh_lbl("cl"), bind_var, cont_call)
        return ("ucall", fresh_lbl("uc"), fn_e, arg_es, cl)

    def let_ulam(bind_var, ulam_node, cont_call):
        cl = ("clam", fresh_lbl("icl"), bind_var, cont_call)
        return ("ccall", fresh_lbl("ic"), cl, ulam_node)

    def tf_not(x, t_v, f_v, out_v, cont):
        return seq_call(("var", x), (("var", f_v), ("var", t_v)), out_v, cont)

    def tf_or(x, y, t_v, out_v, cont):
        return seq_call(("var", x), (("var", t_v), ("var", y)), out_v, cont)

    def tf_and(x, y, f_v, out_v, cont):
        return seq_call(("var", x), (("var", y), ("var", f_v)), out_v, cont)

    lam_T = ("ulam", "lam_T", ("t_a", "f_a"), "k_ta", ("ccall", fresh_lbl("c"), ("kvar", "k_ta"), ("var", "t_a")))
    lam_F = ("ulam", "lam_F", ("t_b", "f_b"), "k_tb", ("ccall", fresh_lbl("c"), ("kvar", "k_tb"), ("var", "f_b")))

    lit11_l = ("var", "T_l" if b_11_acc else "F_l")
    lit10_l = ("var", "T_l" if b_10_acc else "F_l")
    leaf_body = seq_call(
        ("var", "lq0"),
        (lit11_l, lit10_l),
        "lres",
        ("ccall", fresh_lbl("c"), ("kvar", "k_lf"), ("var", "lres")),
    )
    lam_leaf = ("ulam", "lam_leaf", ("s_l", "lf_l", "nd_l", "T_l", "F_l", "lq1", "lq0"), "k_lf", leaf_body)

    node_tail = ("ccall", fresh_lbl("c"), ("kvar", "k_nd"), ("var", "nres"))
    node_body = tf_not(
        "nq0",
        "T_n",
        "F_n",
        "c0_0",
        seq_call(
            ("var", "s_n"),
            (("var", "s_n"), ("var", "lf_n"), ("var", "nd_n"), ("var", "T_n"), ("var", "F_n"), ("var", "nq0"), ("var", "c0_0")),
            "r0",
            seq_call(
                ("var", "s_n"),
                (("var", "s_n"), ("var", "lf_n"), ("var", "nd_n"), ("var", "T_n"), ("var", "F_n"), ("var", "T_n"), ("var", "nq0")),
                "r1",
                tf_and(
                    "r0",
                    "r1",
                    "F_n",
                    "rand",
                    tf_or(
                        "r0",
                        "r1",
                        "T_n",
                        "ror",
                        seq_call(
                            ("var", "nq0"),
                            (("var", "ror"), ("var", "rand")),
                            "nres",
                            node_tail,
                        ),
                    ),
                ),
            ),
        ),
    )
    lam_node = ("ulam", "lam_node", ("s_n", "lf_n", "nd_n", "T_n", "F_n", "nq1", "nq0"), "k_nd", node_body)

    step_body = seq_call(
        ("var", "q1"),
        (("var", "lf_s"), ("var", "nd_s")),
        "disp",
        (
            "ucall",
            fresh_lbl("uc"),
            ("var", "disp"),
            (("var", "s_s"), ("var", "lf_s"), ("var", "nd_s"), ("var", "T_s"), ("var", "F_s"), ("var", "q1"), ("var", "q0")),
            ("kvar", "k_st"),
        ),
    )
    lam_step = ("ulam", "lam_step", ("s_s", "lf_s", "nd_s", "T_s", "F_s", "q1", "q0"), "k_st", step_body)

    top_body = seq_call(
        ("var", "v_step"),
        (("var", "v_step"), ("var", "v_leaf"), ("var", "v_node"), ("var", "v_T"), ("var", "v_F"), ("var", "v_F"), ("var", "v_F")),
        "ans",
        ("ccall", fresh_lbl("top"), ("kvar", "k_top"), ("var", "ans")),
    )
    top_body = let_ulam("v_step", lam_step, top_body)
    top_body = let_ulam("v_node", lam_node, top_body)
    top_body = let_ulam("v_leaf", lam_leaf, top_body)
    top_body = let_ulam("v_F", lam_F, top_body)
    top_body = let_ulam("v_T", lam_T, top_body)
    return ("ulam", "lam_top", ("arg_top",), "k_top", top_body)


def build_alt3_machine_multiarg(b0_acc, b1_acc, b2_acc):
    """Build finite acyclic alphatized 3-leaf alternating machine computing (b0 OR b1) AND b2 with H? = empty."""
    counter = [0]

    def fresh_lbl(prefix):
        counter[0] = counter[0] + 1
        return prefix + "_" + str(counter[0])

    def seq_call(fn_e, arg_es, bind_var, cont_call):
        cl = ("clam", fresh_lbl("cl"), bind_var, cont_call)
        return ("ucall", fresh_lbl("uc"), fn_e, arg_es, cl)

    def let_ulam(bind_var, ulam_node, cont_call):
        cl = ("clam", fresh_lbl("icl"), bind_var, cont_call)
        return ("ccall", fresh_lbl("ic"), cl, ulam_node)

    def tf_not(x, t_v, f_v, out_v, cont):
        return seq_call(("var", x), (("var", f_v), ("var", t_v)), out_v, cont)

    def tf_or(x, y, t_v, out_v, cont):
        return seq_call(("var", x), (("var", t_v), ("var", y)), out_v, cont)

    def tf_and(x, y, f_v, out_v, cont):
        return seq_call(("var", x), (("var", y), ("var", f_v)), out_v, cont)

    lam_T = ("ulam", "lam_T", ("t_a", "f_a"), "k_ta", ("ccall", fresh_lbl("c"), ("kvar", "k_ta"), ("var", "t_a")))
    lam_F = ("ulam", "lam_F", ("t_b", "f_b"), "k_tb", ("ccall", fresh_lbl("c"), ("kvar", "k_tb"), ("var", "f_b")))

    lit0 = ("var", "T_l" if b0_acc else "F_l")
    lit1 = ("var", "T_l" if b1_acc else "F_l")
    lit2 = ("var", "T_l" if b2_acc else "F_l")
    leaf_body = seq_call(
        ("var", "lq0"),
        (lit1, lit0),
        "b01",
        seq_call(
            ("var", "lq1"),
            (lit2, ("var", "b01")),
            "lres",
            ("ccall", fresh_lbl("c"), ("kvar", "k_lf"), ("var", "lres")),
        ),
    )
    lam_leaf = ("ulam", "lam_leaf", ("s_l", "lf_l", "nd_l", "T_l", "F_l", "lq2", "lq1", "lq0"), "k_lf", leaf_body)

    node_tail = ("ccall", fresh_lbl("c"), ("kvar", "k_nd"), ("var", "nres"))
    node_body = tf_not(
        "nq0",
        "T_n",
        "F_n",
        "not_q0",
        seq_call(
            ("var", "s_n"),
            (("var", "s_n"), ("var", "lf_n"), ("var", "nd_n"), ("var", "T_n"), ("var", "F_n"), ("var", "nq0"), ("var", "F_n"), ("var", "not_q0")),
            "r0",
            seq_call(
                ("var", "s_n"),
                (("var", "s_n"), ("var", "lf_n"), ("var", "nd_n"), ("var", "T_n"), ("var", "F_n"), ("var", "T_n"), ("var", "not_q0"), ("var", "nq0")),
                "r1",
                tf_and(
                    "r0",
                    "r1",
                    "F_n",
                    "rand",
                    tf_or(
                        "r0",
                        "r1",
                        "T_n",
                        "ror",
                        seq_call(
                            ("var", "nq0"),
                            (("var", "ror"), ("var", "rand")),
                            "nres",
                            node_tail,
                        ),
                    ),
                ),
            ),
        ),
    )
    lam_node = ("ulam", "lam_node", ("s_n", "lf_n", "nd_n", "T_n", "F_n", "nq2", "nq1", "nq0"), "k_nd", node_body)

    step_body = seq_call(
        ("var", "q2"),
        (("var", "lf_s"), ("var", "nd_s")),
        "disp",
        (
            "ucall",
            fresh_lbl("uc"),
            ("var", "disp"),
            (("var", "s_s"), ("var", "lf_s"), ("var", "nd_s"), ("var", "T_s"), ("var", "F_s"), ("var", "q2"), ("var", "q1"), ("var", "q0")),
            ("kvar", "k_st"),
        ),
    )
    lam_step = ("ulam", "lam_step", ("s_s", "lf_s", "nd_s", "T_s", "F_s", "q2", "q1", "q0"), "k_st", step_body)

    top_body = seq_call(
        ("var", "v_step"),
        (("var", "v_step"), ("var", "v_leaf"), ("var", "v_node"), ("var", "v_T"), ("var", "v_F"), ("var", "v_F"), ("var", "v_F"), ("var", "v_F")),
        "ans",
        ("ccall", fresh_lbl("top"), ("kvar", "k_top"), ("var", "ans")),
    )
    top_body = let_ulam("v_step", lam_step, top_body)
    top_body = let_ulam("v_node", lam_node, top_body)
    top_body = let_ulam("v_leaf", lam_leaf, top_body)
    top_body = let_ulam("v_F", lam_F, top_body)
    top_body = let_ulam("v_T", lam_T, top_body)
    return ("ulam", "lam_top", ("arg_top",), "k_top", top_body)


def assert_zero_heap_and_singletons(seen):
    for edge in seen:
        for st in edge:
            kind = st[0]
            if kind == "uapply":
                _, _, dhats, h = st
                assert h == ()
                for dv in dhats:
                    assert len(dv) == 1
            elif kind == "capply":
                _, _, dhat, tf, h = st
                assert h == () and len(dhat) == 1
                for _, dv in tf:
                    assert len(dv) == 1
            else:
                _, _, tf, h = st
                assert h == ()
                for _, dv in tf:
                    assert len(dv) == 1


def main():
    nodes = ast_self_audit(__file__)
    n_exp = check_sec55_exponents()
    counts = check_dube_splitting()
    init_arg = (("lam_in",),)

    sat_clauses = [(1, 2, 3), (-1, -2, 3), (-1, 2, -3), (1, -2, -3)]
    pr1 = build_3sat_unary_cps(3, sat_clauses)
    fin1, seen1, hv1, hs1, ma1 = run_cfa2(pr1, 1, init_arg, True, False)
    fin1_gh, _, hv1_gh, _, _ = run_cfa2(pr1, 1, init_arg, True, True)
    assert ma1 == 1 and len(fin1) == 1 and len(fin1_gh) == 1
    assert hv1 == {"f_m"} and hv1_gh == {"f_m"} and len(hs1) == 1
    assert fin1 == fin1_gh

    unsat1 = [(1, 1, 1), (-1, -1, 2), (-1, -1, -2)]
    pr2 = build_3sat_unary_cps(2, unsat1)
    fin2, seen2, hv2, hs2, ma2 = run_cfa2(pr2, 1, init_arg, True, False)
    fin2_gh, _, _, _, _ = run_cfa2(pr2, 1, init_arg, True, True)
    fin2_ns, _, _, _, _ = run_cfa2(pr2, 1, init_arg, False, False)
    assert ma2 == 1 and len(fin2) == 0 and len(fin2_gh) == 0 and len(fin2_ns) == 1
    assert hv2 == {"f_m"} and len(hs2) == 1

    unsat2 = [(1, 2, 2), (-1, 2, 2), (1, -2, -2), (-1, -2, -2)]
    pr3 = build_3sat_unary_cps(2, unsat2)
    fin3, _, hv3, hs3, ma3 = run_cfa2(pr3, 1, init_arg, True, False)
    fin3_gh, _, _, _, _ = run_cfa2(pr3, 1, init_arg, True, True)
    assert ma3 == 1 and len(fin3) == 0 and len(fin3_gh) == 0
    assert hv3 == {"f_m"} and len(hs3) == 1

    unsat3 = [
        (1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3),
        (-1, 2, 3), (-1, 2, -3), (-1, -2, 3), (-1, -2, -3),
    ]
    pr4 = build_3sat_unary_cps(3, unsat3)
    fin4, _, hv4, hs4, ma4 = run_cfa2(pr4, 1, init_arg, True, False)
    fin4_gh, _, _, _, _ = run_cfa2(pr4, 1, init_arg, True, True)
    assert ma4 == 1 and len(fin4) == 0 and len(fin4_gh) == 0
    assert hv4 == {"f_m"} and len(hs4) == 1

    alt_res = []
    alt_nosf = []
    alt_gh = []
    for b10 in (False, True):
        for b11 in (False, True):
            pra = build_alt_machine_multiarg(b10, b11)
            fina, sa, hva, hsa, _ = run_cfa2(pra, 7, init_arg, True, False)
            fin_ns, sns, hv_ns, hs_ns, _ = run_cfa2(pra, 7, init_arg, False, False)
            fin_gh, sgh, hv_gh, hs_gh, _ = run_cfa2(pra, 7, init_arg, True, True)
            assert len(hva) == 0 and len(hsa) == 0
            assert len(hv_ns) == 0 and len(hs_ns) == 0
            assert len(hv_gh) == 0 and len(hs_gh) == 0
            assert_zero_heap_and_singletons(sa)
            assert_zero_heap_and_singletons(sns)
            assert_zero_heap_and_singletons(sgh)
            assert len(fina) == 1 and len(fin_ns) == 1 and len(fin_gh) == 1
            got = list(fina)[0][1]
            got_ns = list(fin_ns)[0][1]
            got_gh = list(fin_gh)[0][1]
            expected = ("lam_T",) if (b10 and (b10 or b11)) else ("lam_F",)
            assert got == expected and got_ns == expected and got_gh == expected
            alt_res.append(got[0])
            alt_nosf.append(got_ns[0])
            alt_gh.append(got_gh[0])
    assert alt_res == alt_nosf == alt_gh == ["lam_F", "lam_F", "lam_T", "lam_T"]

    alt3_res = []
    alt3_nosf = []
    alt3_gh = []
    for b0 in (False, True):
        for b1 in (False, True):
            for b2 in (False, True):
                prb = build_alt3_machine_multiarg(b0, b1, b2)
                finb, sb, hvb, hsb, _ = run_cfa2(prb, 8, init_arg, True, False)
                finb_ns, sb_ns, hvb_ns, hsb_ns, _ = run_cfa2(prb, 8, init_arg, False, False)
                finb_gh, sb_gh, hvb_gh, hsb_gh, _ = run_cfa2(prb, 8, init_arg, True, True)
                assert len(hvb) == 0 and len(hsb) == 0
                assert len(hvb_ns) == 0 and len(hsb_ns) == 0
                assert len(hvb_gh) == 0 and len(hsb_gh) == 0
                assert_zero_heap_and_singletons(sb)
                assert_zero_heap_and_singletons(sb_ns)
                assert_zero_heap_and_singletons(sb_gh)
                assert len(finb) == 1 and len(finb_ns) == 1 and len(finb_gh) == 1
                got = list(finb)[0][1]
                got_ns = list(finb_ns)[0][1]
                got_gh = list(finb_gh)[0][1]
                expected = ("lam_T",) if ((b0 or b1) and b2) else ("lam_F",)
                assert got == expected and got_ns == expected and got_gh == expected
                alt3_res.append(got[0])
                alt3_nosf.append(got_ns[0])
                alt3_gh.append(got_gh[0])
    assert alt3_res == alt3_nosf == alt3_gh == [
        "lam_F", "lam_F", "lam_F", "lam_T", "lam_F", "lam_T", "lam_F", "lam_T",
    ]

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | CFA2_BOUNDS_OK n_checked=" + str(n_exp)
        + " dube_frames=" + str(counts)
    )
    print(
        "CLEAN_VS11_CFA2_LB_OK"
        + " UNARY_3SAT_SAT fin=" + str(len(fin1)) + " gheap=" + str(len(fin1_gh))
        + " max_arity=" + str(ma1) + " heap=" + str(sorted(hv1)) + " seen=" + str(len(seen1))
        + " | UNARY_3SAT_UNSAT1 fin=" + str(len(fin2)) + " gheap=" + str(len(fin2_gh))
        + " no_sf=" + str(len(fin2_ns)) + " seen=" + str(len(seen2))
        + " | UNARY_3SAT_UNSAT2 fin=" + str(len(fin3)) + " gheap=" + str(len(fin3_gh))
        + " | UNARY_3SAT_UNSAT3 fin=" + str(len(fin4)) + " gheap=" + str(len(fin4_gh))
        + " | MULTI_ALT_ZERO_HEAP=" + str(alt_res)
        + " no_stack_filter=" + str(alt_nosf)
        + " gheap=" + str(alt_gh)
        + " | MULTI_ALT3_ZERO_HEAP=" + str(alt3_res)
        + " singletons=OK"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
    sys.exit(0)
