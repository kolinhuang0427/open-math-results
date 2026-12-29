import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float) or isinstance(node.value, complex):
                raise AssertionError("forbidden numeric constant")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("forbidden bitwise Invert")
    if imports != {"ast", "sys"}:
        raise AssertionError("unexpected imports: " + repr(sorted(imports)))
    print("AST_AUDIT_OK nodes=" + str(node_count))


def make_graph():
    return set(), {}, {}


def add_edge(A, out_e, in_e, u, v):
    if u == v:
        raise AssertionError("self-loop on " + str(u))
    A.add(u)
    A.add(v)
    if u not in out_e:
        out_e[u] = set()
    if v not in out_e:
        out_e[v] = set()
    if u not in in_e:
        in_e[u] = set()
    if v not in in_e:
        in_e[v] = set()
    out_e[u].add(v)
    in_e[v].add(u)


def check_asymmetric(A, out_e, in_e):
    for u in A:
        if u in out_e[u]:
            raise AssertionError("reflexive edge at " + str(u))
        for v in out_e[u]:
            if u in out_e[v]:
                raise AssertionError("symmetric pair " + str(u) + " " + str(v))
            if u not in in_e[v]:
                raise AssertionError("in_e mismatch")


def upward_covers(in_e, x, y, out_e, S):
    if y not in out_e[x]:
        return False
    iy = in_e[y]
    for z in S:
        if z in in_e[x] and z not in iy:
            return False
    return True


def downward_covers(out_e, x, y, S):
    if y not in out_e[x]:
        return False
    ex = out_e[x]
    for z in S:
        if z in out_e[y] and z not in ex:
            return False
    return True


def is_ucs(A, out_e, in_e, B):
    for x in B:
        for y in B:
            if x != y and upward_covers(in_e, x, y, out_e, B):
                return False
    for y in A:
        if y in B:
            continue
        S = set(B)
        S.add(y)
        covered = False
        for x in B:
            if upward_covers(in_e, x, y, out_e, S):
                covered = True
                break
        if not covered:
            return False
    return True


def is_dcs(A, out_e, B):
    for x in B:
        for y in B:
            if x != y and downward_covers(out_e, x, y, B):
                return False
    for y in A:
        if y in B:
            continue
        S = set(B)
        S.add(y)
        covered = False
        for x in B:
            if downward_covers(out_e, x, y, S):
                covered = True
                break
        if not covered:
            return False
    return True


def all_subsets(items):
    res = [[]]
    for item in items:
        nxt = []
        for s in res:
            nxt.append(s)
            nxt.append(s + [item])
        res = nxt
    return res


def all_bitstrings(n):
    res = [[]]
    i = 0
    while i < n:
        nxt = []
        for b in res:
            nxt.append(b + [0])
            nxt.append(b + [1])
        res = nxt
        i += 1
    return res


def cart_product(lists):
    res = [[]]
    for lst in lists:
        nxt = []
        for acc in res:
            for item in lst:
                nxt.append(acc + [item])
        res = nxt
    return res


def eval_cnf(xs, ys, clauses):
    for cl in clauses:
        sat = False
        for kind, idx, sg in cl:
            val = xs[idx] if kind == "x" else ys[idx]
            if (sg == 1 and val == 1) or (sg == -1 and val == 0):
                sat = True
                break
        if not sat:
            return False
    return True


def eval_qbf_sigma2(n_x, n_y, clauses):
    for xs in all_bitstrings(n_x):
        all_unsat = True
        for ys in all_bitstrings(n_y):
            if eval_cnf(xs, ys, clauses):
                all_unsat = False
                break
        if all_unsat:
            return True, xs
    return False, None


def verify_lemmas_ab():
    # Lemma A: C4 all UCS
    A, out_e, in_e = make_graph()
    nodes4 = ["0", "1", "2", "3"]
    add_edge(A, out_e, in_e, "0", "1")
    add_edge(A, out_e, in_e, "1", "2")
    add_edge(A, out_e, in_e, "2", "3")
    add_edge(A, out_e, in_e, "3", "0")
    found_u = []
    for sub in all_subsets(nodes4):
        B = set(sub)
        if is_ucs(A, out_e, in_e, B):
            found_u.append(sorted(sub))
    found_u.sort()
    expected_u = [["0", "1", "2", "3"], ["0", "2"], ["1", "3"]]
    assert found_u == expected_u, "Lemma A mismatch: " + repr(found_u)

    # Lemma B: D6 all DCS under all 4 subsets of externally covered {p, pb}
    A6, out6, in6 = make_graph()
    nodes6 = ["p", "pb", "pp", "pbp", "ppp", "pbpp"]
    d_edges = [
        ("p", "pb"), ("pb", "pp"), ("pp", "pbp"),
        ("pbp", "ppp"), ("ppp", "pbpp"), ("pbpp", "p"),
        ("p", "pp"), ("pp", "ppp"), ("ppp", "p"),
        ("pb", "pbp"), ("pbp", "pbpp"), ("pbpp", "pb"),
    ]
    for u, v in d_edges:
        add_edge(A6, out6, in6, u, v)
    check_asymmetric(A6, out6, in6)
    expected_d = [
        sorted(["p", "pb", "pbp", "pbpp", "pp", "ppp"]),
        sorted(["p", "pp", "ppp"]),
        sorted(["pb", "pbp", "pbpp"]),
    ]
    expected_d.sort()
    for ext in [[], ["p"], ["pb"], ["p", "pb"]]:
        ext_set = set(ext)
        found_d = []
        for sub in all_subsets(nodes6):
            B = set(sub)
            ok = True
            for x in B:
                for y in B:
                    if x != y and downward_covers(out6, x, y, B):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            for y in A6:
                if y in B:
                    continue
                S = set(B)
                S.add(y)
                cov = False
                for x in B:
                    if downward_covers(out6, x, y, S):
                        cov = True
                        break
                if not cov and y in ext_set:
                    has_out = False
                    for z in out6[y]:
                        if z in B:
                            has_out = True
                            break
                    if not has_out:
                        cov = True
                if not cov:
                    ok = False
                    break
            if ok:
                found_d.append(sorted(sub))
        found_d.sort()
        assert found_d == expected_d, "Lemma B mismatch ext=" + repr(ext)
    print("LEMMAS_AB_OK c4_ucs=3 d6_dcs=3 ext_cases=4")


def build_mcu_graph(n_x, n_y, clauses):
    A, out_e, in_e = make_graph()
    add_edge(A, out_e, in_e, "a1", "a2")
    add_edge(A, out_e, in_e, "a2", "a3")
    add_edge(A, out_e, in_e, "a3", "a1")
    for i in range(n_x):
        si = str(i)
        x, xb, xp, xbp = "x" + si, "xb" + si, "xp" + si, "xbp" + si
        add_edge(A, out_e, in_e, x, xb)
        add_edge(A, out_e, in_e, xb, xp)
        add_edge(A, out_e, in_e, xp, xbp)
        add_edge(A, out_e, in_e, xbp, x)
    for j in range(n_y):
        sj = str(j)
        u, ub, up, ubp = "u" + sj, "ub" + sj, "up" + sj, "ubp" + sj
        add_edge(A, out_e, in_e, u, ub)
        add_edge(A, out_e, in_e, ub, up)
        add_edge(A, out_e, in_e, up, ubp)
        add_edge(A, out_e, in_e, ubp, u)
    add_edge(A, out_e, in_e, "u0", "w1")
    add_edge(A, out_e, in_e, "ub0", "w2")
    add_edge(A, out_e, in_e, "w1", "d")
    add_edge(A, out_e, in_e, "w2", "d")
    for r in range(len(clauses)):
        sr = str(r)
        e, ep = "e" + sr, "ep" + sr
        add_edge(A, out_e, in_e, "a1", e)
        add_edge(A, out_e, in_e, "a1", ep)
        ymap = {}
        for kind, idx, sg in clauses[r]:
            if kind == "x":
                lit = ("x" if sg == 1 else "xb") + str(idx)
                add_edge(A, out_e, in_e, lit, e)
                add_edge(A, out_e, in_e, lit, ep)
            else:
                ymap[idx] = sg
        for j in range(n_y):
            sj = str(j)
            u, ub = "u" + sj, "ub" + sj
            if j in ymap:
                if ymap[j] == 1:
                    add_edge(A, out_e, in_e, u, e)
                    add_edge(A, out_e, in_e, u, ep)
                    add_edge(A, out_e, in_e, e, ub)
                    add_edge(A, out_e, in_e, ep, ub)
                else:
                    add_edge(A, out_e, in_e, ub, e)
                    add_edge(A, out_e, in_e, ub, ep)
                    add_edge(A, out_e, in_e, e, u)
                    add_edge(A, out_e, in_e, ep, u)
            else:
                add_edge(A, out_e, in_e, e, u)
                add_edge(A, out_e, in_e, ep, ub)
    check_asymmetric(A, out_e, in_e)
    assert len(A) == 6 + 4 * n_x + 4 * n_y + 2 * len(clauses)
    return A, out_e, in_e


def build_mcd_graph(n_x, n_y, clauses, include_buggy_ba):
    A, out_e, in_e = make_graph()
    for i in range(n_x):
        si = str(i)
        p, pb = "p" + si, "pb" + si
        pp, pbp = "pp" + si, "pbp" + si
        ppp, pbpp = "ppp" + si, "pbpp" + si
        for a, b in [
            (p, pb), (pb, pp), (pp, pbp),
            (pbp, ppp), (ppp, pbpp), (pbpp, p),
            (p, pp), (pp, ppp), (ppp, p),
            (pb, pbp), (pbp, pbpp), (pbpp, pb),
        ]:
            add_edge(A, out_e, in_e, a, b)
    A1 = set()
    for j in range(n_y):
        sj = str(j)
        u, ub = "u" + sj, "ub" + sj
        up, ubp = "up" + sj, "ubp" + sj
        upp, ubpp = "upp" + sj, "ubpp" + sj
        z, zp, zpp = "z" + sj, "zp" + sj, "zpp" + sj
        for v in [u, ub, up, ubp, upp, ubpp, z, zp, zpp]:
            A1.add(v)
        for a, b in [
            (u, ub), (ub, up), (up, ubp),
            (ubp, upp), (upp, ubpp), (ubpp, u),
            (u, up), (up, upp), (upp, u),
            (ub, ubp), (ubp, ubpp), (ubpp, ub),
        ]:
            add_edge(A, out_e, in_e, a, b)
        add_edge(A, out_e, in_e, zp, z)
        add_edge(A, out_e, in_e, z, u)
        add_edge(A, out_e, in_e, zpp, z)
        add_edge(A, out_e, in_e, z, ub)
        add_edge(A, out_e, in_e, zp, u)
        add_edge(A, out_e, in_e, zpp, ub)
        add_edge(A, out_e, in_e, "d", z)
    A2 = set()
    for r in range(len(clauses)):
        A2.add("y" + str(r))
    A12 = set(A1)
    A12.update(A2)
    for a in A12:
        ah = a + "_h"
        if include_buggy_ba:
            add_edge(A, out_e, in_e, "b", a)
        add_edge(A, out_e, in_e, "b", ah)
        add_edge(A, out_e, in_e, a, ah)
        add_edge(A, out_e, in_e, ah, "d")
    for r in range(len(clauses)):
        sr = str(r)
        yr = "y" + sr
        wr = "w" + sr
        add_edge(A, out_e, in_e, "d", yr)
        add_edge(A, out_e, in_e, "b", wr)
        add_edge(A, out_e, in_e, wr, yr)
        for kind, idx, sg in clauses[r]:
            if kind == "x":
                lit = ("p" if sg == 1 else "pb") + str(idx)
                add_edge(A, out_e, in_e, wr, lit)
            else:
                lit = ("u" if sg == 1 else "ub") + str(idx)
                add_edge(A, out_e, in_e, lit, yr)
    add_edge(A, out_e, in_e, "c", "d")
    check_asymmetric(A, out_e, in_e)
    assert len(A) == 3 + 6 * n_x + 18 * n_y + 3 * len(clauses)
    return A, out_e, in_e, A1, A2


def verify_c412_defect_and_repair():
    # Minimal Construction 4.12 on UNSAT (y0) & (~y0)
    cls = [[("y", 0, 1)], [("y", 0, -1)]]
    A_bug, out_bug, _, _, _ = build_mcd_graph(0, 1, cls, True)
    assert not is_dcs(A_bug, out_bug, A_bug), "expected buggy b->a to break DCS(A)"
    A_fix, out_fix, _, _, _ = build_mcd_graph(0, 1, cls, False)
    assert is_dcs(A_fix, out_fix, A_fix), "expected repaired C4.12 A to be DCS"
    # Also verify no proper subset without d works on repaired UNSAT
    # Here b, c, zp0, zpp0 must be in every DCS; C_u0 has 3 options; if d not in M then z0, y0, y1, ah not in M
    for c_opt in [["u0", "up0", "upp0"], ["ub0", "ubp0", "ubpp0"], ["u0", "ub0", "up0", "ubp0", "upp0", "ubpp0"]]:
        for z_in in [False, True]:
            B = {"b", "c", "zp0", "zpp0"}
            for v in c_opt:
                B.add(v)
            if z_in:
                B.add("z0")
            assert not is_dcs(A_fix, out_fix, B)
    print("C412_DEFECT_AND_REPAIR_OK buggy_A_dcs=False fixed_A_dcs=True")


def verify_theorems_1_and_2():
    cases = [
        ("T1_x0y0_ny0", 1, 1, [[("x", 0, 1), ("y", 0, 1)], [("y", 0, -1)]]),
        ("F1_eq", 1, 1, [[("x", 0, 1), ("y", 0, 1)], [("x", 0, -1), ("y", 0, -1)]]),
        ("T2_x0_or_both", 1, 1, [[("x", 0, 1), ("y", 0, 1)], [("x", 0, 1), ("y", 0, -1)]]),
        ("F2_y0_forced", 1, 1, [[("x", 0, 1), ("y", 0, 1)], [("x", 0, -1), ("y", 0, 1)]]),
        ("T3_pure_unsat", 1, 1, [[("y", 0, 1)], [("y", 0, -1)]]),
        ("F3_pure_y_unit", 1, 1, [[("x", 0, 1), ("y", 0, 1)], [("y", 0, 1)]]),
        ("F4_2y_sat", 1, 2, [[("x", 0, 1), ("y", 0, 1)], [("x", 0, -1), ("y", 0, 1)], [("y", 0, 1), ("y", 1, 1)]]),
        ("T4_2y_unsat", 1, 2, [[("x", 0, -1), ("y", 0, 1)], [("x", 0, 1), ("y", 0, 1)], [("y", 0, -1), ("x", 0, -1)]]),
        ("T5_absent_y1", 1, 2, [[("x", 0, 1), ("y", 0, 1)], [("y", 0, -1)]]),
        ("T6_2x2y_blocker", 2, 2, [
            [("x", 0, 1), ("y", 0, 1)],
            [("x", 1, 1), ("y", 0, -1)],
            [("x", 0, -1), ("y", 1, 1)],
            [("x", 1, -1), ("y", 1, -1)],
        ]),
        ("F5_2x2y_always_sat", 2, 2, [
            [("x", 0, 1), ("x", 1, 1), ("y", 0, 1)],
            [("x", 0, -1), ("x", 1, 1), ("y", 0, -1)],
            [("x", 0, 1), ("x", 1, -1), ("y", 1, 1)],
            [("x", 0, -1), ("x", 1, -1), ("y", 1, -1)],
        ]),
        ("T7_3cnf_2x2y", 2, 2, [
            [("x", 0, 1), ("x", 1, 1), ("y", 0, 1)],
            [("x", 0, 1), ("y", 0, -1), ("y", 1, 1)],
            [("x", 0, 1), ("y", 0, -1), ("y", 1, -1)],
            [("x", 1, -1), ("y", 0, 1), ("y", 1, -1)],
            [("x", 1, 1), ("y", 0, 1), ("y", 1, 1)],
        ]),
    ]

    bf_u_count = 0
    bf_d_count = 0
    for name, nx, ny, cls in cases:
        q_ans, _ = eval_qbf_sigma2(nx, ny, cls)

        # Theorem 1: MCu-MEMBER
        Au, out_u, in_u = build_mcu_graph(nx, ny, cls)
        mcu_ans = False
        for xs in all_bitstrings(nx):
            Mx = {"a1", "a2", "a3"}
            for i in range(nx):
                si = str(i)
                if xs[i] == 1:
                    Mx.add("x" + si)
                    Mx.add("xp" + si)
                else:
                    Mx.add("xb" + si)
                    Mx.add("xbp" + si)
            Cy = set()
            for j in range(ny):
                sj = str(j)
                for pfx in ["u", "ub", "up", "ubp"]:
                    Cy.add(pfx + sj)
            Eu = set()
            for r in range(len(cls)):
                x_sat = False
                for kind, idx, sg in cls[r]:
                    if kind == "x" and ((sg == 1 and xs[idx] == 1) or (sg == -1 and xs[idx] == 0)):
                        x_sat = True
                        break
                if not x_sat:
                    Eu.add("e" + str(r))
                    Eu.add("ep" + str(r))
            M = set(Mx)
            M.update(Cy)
            M.update(Eu)
            M.update({"w1", "w2", "d"})
            assert is_ucs(Au, out_u, in_u, M), "MCu M_alpha not UCS on " + name
            has_sub = False
            for ys in all_bitstrings(ny):
                if eval_cnf(xs, ys, cls):
                    Mp = set(Mx)
                    for j in range(ny):
                        sj = str(j)
                        if ys[j] == 1:
                            Mp.add("u" + sj)
                            Mp.add("up" + sj)
                        else:
                            Mp.add("ub" + sj)
                            Mp.add("ubp" + sj)
                    Mp.add("w2" if ys[0] == 1 else "w1")
                    assert Mp < M and is_ucs(Au, out_u, in_u, Mp), "MCu Mp failed on " + name
                    has_sub = True
                    break
            if not has_sub:
                mcu_ans = True
        assert mcu_ans == q_ans, "MCu mismatch on " + name

        # Full component-level brute force on small MCu instances (and test single e_r)
        if nx == 1 and ny <= 2 and len(cls) <= 3:
            cx_opts = [{"x0", "xp0"}, {"xb0", "xbp0"}, {"x0", "xb0", "xp0", "xbp0"}]
            cy_opts = []
            for j in range(ny):
                sj = str(j)
                cy_opts.append([
                    {"u" + sj, "up" + sj},
                    {"ub" + sj, "ubp" + sj},
                    {"u" + sj, "ub" + sj, "up" + sj, "ubp" + sj},
                ])
            e_opts = []
            for r in range(len(cls)):
                sr = str(r)
                e_opts.append([set(), {"e" + sr, "ep" + sr}])
            w_opts = [set(s) for s in all_subsets(["w1", "w2", "d"])]
            all_u = []
            for cx in cx_opts:
                for cys in cart_product(cy_opts):
                    for es in cart_product(e_opts):
                        for ws in w_opts:
                            B = {"a1", "a2", "a3"}
                            B.update(cx)
                            B.update(ws)
                            for s in cys:
                                B.update(s)
                            for s in es:
                                B.update(s)
                            if is_ucs(Au, out_u, in_u, B):
                                all_u.append(B)
            bf_d = False
            for B in all_u:
                if "d" not in B:
                    continue
                is_min = True
                for C in all_u:
                    if C < B:
                        is_min = False
                        break
                if is_min:
                    bf_d = True
                    break
            assert bf_d == q_ans, "MCu BF mismatch on " + name
            # Also verify twin property on a sample UCS: toggling e0 alone breaks UCS
            sample_B = set(all_u[0])
            if "e0" in sample_B:
                sample_B.remove("e0")
                assert not is_ucs(Au, out_u, in_u, sample_B)
            else:
                sample_B.add("e0")
                if "ep0" in sample_B:
                    sample_B.remove("ep0")
                assert not is_ucs(Au, out_u, in_u, sample_B)
            bf_u_count += 1

        # Theorem 2: MCd-MEMBER
        Ad, out_d, in_d, A1, A2 = build_mcd_graph(nx, ny, cls, False)
        Ah = set()
        for a in A1.union(A2):
            Ah.add(a + "_h")
        Wall = set()
        for r in range(len(cls)):
            Wall.add("w" + str(r))
        mcd_ans = False
        for xs in all_bitstrings(nx):
            Mx = {"b", "c"}
            for j in range(ny):
                sj = str(j)
                Mx.add("zp" + sj)
                Mx.add("zpp" + sj)
            for i in range(nx):
                si = str(i)
                if xs[i] == 1:
                    Mx.add("p" + si)
                    Mx.add("pp" + si)
                    Mx.add("ppp" + si)
                else:
                    Mx.add("pb" + si)
                    Mx.add("pbp" + si)
                    Mx.add("pbpp" + si)
            Wsat = set()
            for r in range(len(cls)):
                for kind, idx, sg in cls[r]:
                    if kind == "x" and ((sg == 1 and xs[idx] == 1) or (sg == -1 and xs[idx] == 0)):
                        Wsat.add("w" + str(r))
                        break
            M = set(Mx)
            M.add("d")
            M.update(A1)
            M.update(A2)
            M.update(Ah)
            M.update(Wall)
            assert is_dcs(Ad, out_d, M), "MCd M_alpha not DCS on " + name
            has_sub = False
            for ys in all_bitstrings(ny):
                if eval_cnf(xs, ys, cls):
                    Mp = set(Mx)
                    Mp.update(Wsat)
                    for j in range(ny):
                        sj = str(j)
                        if ys[j] == 1:
                            Mp.add("u" + sj)
                            Mp.add("up" + sj)
                            Mp.add("upp" + sj)
                        else:
                            Mp.add("ub" + sj)
                            Mp.add("ubp" + sj)
                            Mp.add("ubpp" + sj)
                    assert Mp < M and is_dcs(Ad, out_d, Mp), "MCd Mp failed on " + name
                    has_sub = True
                    break
            if not has_sub:
                mcd_ans = True
        assert mcd_ans == q_ans, "MCd mismatch on " + name

        # Full component-level brute force on small MCd instances (nx=1, ny=1, len(cls)=2)
        if nx == 1 and ny == 1 and len(cls) == 2:
            # Forced undominated: b, c, zp0, zpp0.
            # D0 has 3 options; C_u0 has 3 options; rest is {d, z0, y0, y1, w0, w1} + Ah (11? No, Ah has 11! Split by d!)
            d_opts = [
                {"p0", "pp0", "ppp0"},
                {"pb0", "pbp0", "pbpp0"},
                {"p0", "pb0", "pp0", "pbp0", "ppp0", "pbpp0"},
            ]
            c_opts = [
                {"u0", "up0", "upp0"},
                {"ub0", "ubp0", "ubpp0"},
                {"u0", "ub0", "up0", "ubp0", "upp0", "ubpp0"},
            ]
            all_d = []
            base_fixed = {"b", "c", "zp0", "zpp0"}
            # Case d in B: by Forcing Claim, A1 | A2 | Ah | Wall must be in B! Check only those + d_opts
            for dp in d_opts:
                B = set(base_fixed)
                B.update(dp)
                B.add("d")
                B.update(A1)
                B.update(A2)
                B.update(Ah)
                B.update(Wall)
                if is_dcs(Ad, out_d, B):
                    all_d.append(B)
            # Case d not in B: ah cannot be in B (covered by b); check ALL subsets of {z0, y0, y1, w0, w1}
            free_nd = ["z0", "y0", "y1", "w0", "w1"]
            for dp in d_opts:
                for cp in c_opts:
                    for sub in all_subsets(free_nd):
                        B = set(base_fixed)
                        B.update(dp)
                        B.update(cp)
                        B.update(sub)
                        if is_dcs(Ad, out_d, B):
                            all_d.append(B)
            bf_d = False
            for B in all_d:
                if "d" not in B:
                    continue
                is_min = True
                for C in all_d:
                    if C < B:
                        is_min = False
                        break
                if is_min:
                    bf_d = True
                    break
            assert bf_d == q_ans, "MCd BF mismatch on " + name
            # Sanity: verify removing any single ah from M_alpha breaks DCS
            for ah in sorted(Ah):
                Bt = set(base_fixed)
                Bt.update({"p0", "pp0", "ppp0", "d"})
                Bt.update(A1)
                Bt.update(A2)
                Bt.update(Ah)
                Bt.update(Wall)
                Bt.remove(ah)
                assert not is_dcs(Ad, out_d, Bt)
            bf_d_count += 1

    print("THEOREMS_1_2_OK cases=" + str(len(cases)) + " bf_mcu=" + str(bf_u_count) + " bf_mcd=" + str(bf_d_count))


def verify_theorem_3():
    # Pure add/sub/mult LCG using exact subtraction wrap (mod 2^31 via manual threshold)
    MOD = 2147483648  # 2^31

    def step(s):
        v = s * 1664525 + 1013904223
        while v >= 16 * MOD:
            v -= 16 * MOD
        while v >= MOD:
            v -= MOD
        return v

    def rand_bit(s):
        s = step(s)
        # compare to half MOD (no division/shift)
        return s, (1 if s >= 1073741824 else 0)

    def check_graph(nodes, edges_list, stats):
        A = set(nodes)
        out_e = {}
        in_e = {}
        for v in nodes:
            out_e[v] = set()
            in_e[v] = set()
        for u, v in edges_list:
            add_edge(A, out_e, in_e, u, v)
        subs = [set(s) for s in all_subsets(nodes)]

        # Upward
        all_u = [B for B in subs if is_ucs(A, out_e, in_e, B)]
        mins_u = []
        for B in all_u:
            ok = True
            for C in all_u:
                if C < B:
                    ok = False
                    break
            if ok:
                mins_u.append(B)
        uniq_u = len(mins_u) == 1
        e_u = len(all_u) > 0
        if e_u:
            U_u = set(A)
            for x in list(A):
                in_all = True
                for B in all_u:
                    if x not in B:
                        in_all = False
                        break
                if not in_all:
                    U_u.remove(x)
            pred_u = is_ucs(A, out_e, in_e, U_u)
            if not is_ucs(A, out_e, in_e, A):
                stats["A_not_ucs"] += 1
        else:
            pred_u = False
        assert uniq_u == pred_u
        if uniq_u:
            stats["uniq_u"] += 1
        else:
            stats["multi_u"] += 1

        # Downward
        all_d = [B for B in subs if is_dcs(A, out_e, B)]
        mins_d = []
        for B in all_d:
            ok = True
            for C in all_d:
                if C < B:
                    ok = False
                    break
            if ok:
                mins_d.append(B)
        uniq_d = len(mins_d) == 1
        e_d = len(all_d) > 0
        if e_d:
            U_d = set(A)
            for x in list(A):
                in_all = True
                for B in all_d:
                    if x not in B:
                        in_all = False
                        break
                if not in_all:
                    U_d.remove(x)
            pred_d = is_dcs(A, out_e, U_d)
        else:
            pred_d = False
            stats["no_dcs"] += 1
        assert uniq_d == pred_d
        if uniq_d:
            stats["uniq_d"] += 1
        elif e_d:
            stats["multi_d"] += 1

    stats = {"uniq_u": 0, "multi_u": 0, "uniq_d": 0, "multi_d": 0, "no_dcs": 0, "A_not_ucs": 0}

    # ALL 3^3 = 27 dominance graphs on 3 vertices
    pairs3 = [(0, 1), (0, 2), (1, 2)]
    choices = [0, 1, 2]
    count3 = 0
    for c0 in choices:
        for c1 in choices:
            for c2 in choices:
                cs = [c0, c1, c2]
                es = []
                for k in range(3):
                    a, b = pairs3[k]
                    if cs[k] == 1:
                        es.append((a, b))
                    elif cs[k] == 2:
                        es.append((b, a))
                check_graph([0, 1, 2], es, stats)
                count3 += 1
    assert count3 == 27

    # 200 deterministic dominance graphs on 4 and 5 vertices (120 on n=4, 80 on n=5)
    seed = 424242
    for t in range(200):
        n = 4 if t < 120 else 5
        nodes = list(range(n))
        es = []
        for i in range(n):
            for j in range(i + 1, n):
                seed, b1 = rand_bit(seed)
                seed, b2 = rand_bit(seed)
                if b1 == 1 and b2 == 0:
                    es.append((i, j))
                elif b1 == 0 and b2 == 1:
                    es.append((j, i))
        check_graph(nodes, es, stats)

    # Explicit multi-minimal graphs (C4, D6, C4 + isolated vertex, C4 + edge (4, 5), D6 + isolated vertex)
    check_graph([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0)], stats)
    check_graph(
        [0, 1, 2, 3, 4, 5],
        [
            (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0),
            (0, 2), (2, 4), (4, 0), (1, 3), (3, 5), (5, 1),
        ],
        stats,
    )
    check_graph([0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 3), (3, 0)], stats)
    check_graph(
        [0, 1, 2, 3, 4, 5],
        [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5)],
        stats,
    )
    check_graph(
        [0, 1, 2, 3, 4, 5, 6],
        [
            (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0),
            (0, 2), (2, 4), (4, 0), (1, 3), (3, 5), (5, 1),
        ],
        stats,
    )
    assert stats["multi_u"] >= 4, "expected multi_u >= 4, got " + str(stats["multi_u"])
    assert stats["multi_d"] >= 2, "expected multi_d >= 2, got " + str(stats["multi_d"])

    print(
        "THEOREM_3_UNIQUE_THETA2P_OK graphs=232"
        + " uniq_u=" + str(stats["uniq_u"])
        + " multi_u=" + str(stats["multi_u"])
        + " uniq_d=" + str(stats["uniq_d"])
        + " multi_d=" + str(stats["multi_d"])
        + " no_dcs=" + str(stats["no_dcs"])
        + " A_not_ucs=" + str(stats["A_not_ucs"])
    )


def main():
    ast_audit(sys.argv[0])
    verify_lemmas_ab()
    verify_c412_defect_and_repair()
    verify_theorems_1_and_2()
    verify_theorem_3()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
