import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    complex_consts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    nodes = 0
    banned_names = {
        "__import__",
        "eval",
        "exec",
        "compile",
        "getattr",
        "setattr",
        "delattr",
        "complex",
        "random",
    }
    for n in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(n, ast.Import):
            for a in n.names:
                imports.add(a.name)
        elif isinstance(n, ast.ImportFrom):
            imports.add(str(n.module))
        elif isinstance(n, ast.BinOp):
            binops.add(type(n.op).__name__)
        elif isinstance(n, ast.AugAssign):
            augops.add(type(n.op).__name__)
        elif isinstance(n, ast.UnaryOp):
            unops.add(type(n.op).__name__)
        elif isinstance(n, ast.Constant):
            if type(n.value).__name__ == "float":
                fconsts = fconsts + 1
            elif type(n.value).__name__ == "complex":
                complex_consts = complex_consts + 1
        elif isinstance(n, ast.Name):
            if n.id == "open":
                open_calls = open_calls + 1
            if n.id in banned_names:
                bad_names = bad_names + 1
        elif isinstance(n, ast.Attribute):
            if n.attr == "open":
                bad_attr = bad_attr + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert sorted(binops) == ["Add", "Sub"], binops
    assert sorted(augops) == [], augops
    assert sorted(unops) == ["Not"], unops
    assert fconsts == 0, fconsts
    assert complex_consts == 0, complex_consts
    assert open_calls == 1, open_calls
    assert bad_attr == 0, bad_attr
    assert bad_names == 0, bad_names
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(complex_consts)
        + " open_calls=" + str(open_calls)
        + " bad_attr=" + str(bad_attr)
        + " bad_names=" + str(bad_names)
        + " nodes=" + str(nodes)
    )


def all_tuples(k, vals):
    out = [()]
    for _ in range(k):
        nxt = []
        for t in out:
            for v in vals:
                nxt.append(t + (v,))
        out = nxt
    return out


# Term representation: ("c", val) or ("v", var_name)
# Literal representation: (pred_name, tuple_of_terms) representing ~pred_name(...)
# psi-form: (main_lits_tuple, var_names_tuple, exceptions_tuple_of_substs)
# Each exception subst is a tuple of (var_name, const_val) pairs.
def subst_lit(lit, env):
    pred, args = lit
    out = []
    for kind, val in args:
        if kind == "c":
            out.append(val)
        else:
            out.append(env[val])
    return (pred, tuple(out))


def exc_matches(env, exceptions):
    for exc in exceptions:
        hit = True
        for v, c in exc:
            if env[v] != c:
                hit = False
                break
        if hit:
            return True
    return False


def check_initial_consistent(A_I, Psi_I, C_in):
    for (lits, vlist, excs) in Psi_I:
        for tup in all_tuples(len(vlist), C_in):
            env = {vlist[i]: tup[i] for i in range(len(vlist))}
            if exc_matches(env, excs):
                continue
            if all(subst_lit(lit, env) in A_I for lit in lits):
                return False
    return True


def check_c1_consistent_poly(A_I, Psi_I):
    # For C = 1, consistency holds iff no single ground atom in A_I matches any psi_r in Psi_I
    for (lits, vlist, excs) in Psi_I:
        assert len(lits) == 1
        pred, args = lits[0]
        for (ap, avals) in A_I:
            if ap != pred or len(avals) != len(args):
                continue
            env = {}
            ok = True
            for pos in range(len(args)):
                kind, val = args[pos]
                if kind == "c":
                    if val != avals[pos]:
                        ok = False
                        break
                else:
                    if val in env and env[val] != avals[pos]:
                        ok = False
                        break
                    env[val] = avals[pos]
            if ok and not exc_matches(env, excs):
                return False
    return True


def semantic_entails_psi(A_I, Psi_I, T_t, F_t, goal_psi, C_in):
    g_lits, g_vars, g_excs = goal_psi
    max_c = max(C_in) if C_in else 0
    fresh = tuple(max_c + 1 + i for i in range(len(g_vars)))
    dom = tuple(C_in) + fresh
    for tup in all_tuples(len(g_vars), dom):
        sig = {g_vars[i]: tup[i] for i in range(len(g_vars))}
        if exc_matches(sig, g_excs):
            continue
        S = set(subst_lit(lit, sig) for lit in g_lits)
        if len(S.intersection(F_t)) > 0:
            continue
        S0 = S.difference(T_t)
        target_atoms = A_I.union(S0)
        covered = False
        for (lits, vlist, excs) in Psi_I:
            for rtup in all_tuples(len(vlist), dom):
                tau = {vlist[i]: rtup[i] for i in range(len(vlist))}
                if exc_matches(tau, excs):
                    continue
                if all(subst_lit(lit, tau) in target_atoms for lit in lits):
                    covered = True
                    break
            if covered:
                break
        if not covered:
            return False
    return True


def generic_sigma_entails_e0(A_I, Psi_I, goal_psi, C_in):
    # For E = 0, L = 0, test single injective fresh sigma* : V(goal) -> {c_1..c_V}
    g_lits, g_vars, g_excs = goal_psi
    assert len(g_excs) == 0
    max_c = max(C_in) if C_in else 0
    fresh = tuple(max_c + 1 + i for i in range(len(g_vars)))
    sig_star = {g_vars[i]: fresh[i] for i in range(len(g_vars))}
    dom = tuple(C_in) + fresh
    S_star = set(subst_lit(lit, sig_star) for lit in g_lits)
    target_atoms = A_I.union(S_star)
    for (lits, vlist, excs) in Psi_I:
        assert len(excs) == 0
        for rtup in all_tuples(len(vlist), dom):
            tau = {vlist[i]: rtup[i] for i in range(len(vlist))}
            if all(subst_lit(lit, tau) in target_atoms for lit in lits):
                return True
    return False


def build_qbf_instance(s, k, r, clauses, use_e0_guards):
    # Limited-form Psi_I (all predicates distinct in psi_Phi!) and fixed-length goal_psi (E=0).
    # If use_e0_guards is True, uses E=0 everywhere with auxiliary B_i(x_i) predicates (Row 2b).
    # If False, uses E<=2 domain guards psi_i on X_i (Row 4).
    A_I = set()
    for j in range(s):
        A_I.add(("NegZ_" + str(j), (0, 1)))
        A_I.add(("NegZ_" + str(j), (1, 0)))
    for m in range(r):
        A_I.add(("NegY_" + str(m), (0, 1)))
        A_I.add(("NegY_" + str(m), (1, 0)))
    for l_idx, cl in enumerate(clauses):
        pred = "Sat_" + str(l_idx)
        for vals in all_tuples(3, (0, 1)):
            sat = False
            for pos in range(3):
                _, _, pol = cl[pos]
                if vals[pos] == pol:
                    sat = True
            if sat:
                A_I.add((pred, vals))

    Psi_I = []
    for i in range(k):
        vn = "x_" + str(i)
        if use_e0_guards:
            Psi_I.append(((("B_" + str(i), (("v", vn),)),), (vn,), ()))
        else:
            Psi_I.append(((("X_" + str(i), (("v", vn),)),), (vn,), (((vn, 0),), ((vn, 1),))))

    phi_lits = []
    phi_vars = []
    for i in range(k):
        vn = "x_" + str(i)
        phi_lits.append(("X_" + str(i), (("v", vn),)))
        phi_vars.append(vn)
    for j in range(s):
        vz = "z_" + str(j)
        vzb = "zb_" + str(j)
        phi_lits.append(("Z_" + str(j), (("v", vz),)))
        phi_lits.append(("NegZ_" + str(j), (("v", vz), ("v", vzb))))
        phi_vars.append(vz)
        phi_vars.append(vzb)
    for m in range(r):
        vy = "y_" + str(m)
        vyb = "yb_" + str(m)
        phi_lits.append(("NegY_" + str(m), (("v", vy), ("v", vyb))))
        phi_vars.append(vy)
        phi_vars.append(vyb)
    for l_idx, cl in enumerate(clauses):
        args = tuple(("v", vk + "_" + str(idx)) for (vk, idx, _) in cl)
        phi_lits.append(("Sat_" + str(l_idx), args))

    preds = [p for (p, _) in phi_lits]
    assert len(preds) == len(set(preds))
    Psi_I.append((tuple(phi_lits), tuple(phi_vars), ()))

    g_lits = []
    g_vars = []
    for i in range(k):
        vn = "x_" + str(i)
        g_lits.append(("X_" + str(i), (("v", vn),)))
        if use_e0_guards:
            g_lits.append(("B_" + str(i), (("v", vn),)))
        g_vars.append(vn)
    for j in range(s):
        g_lits.append(("Z_" + str(j), (("c", 0),)))
        g_lits.append(("Z_" + str(j), (("c", 1),)))
    goal_psi = (tuple(g_lits), tuple(g_vars), ())
    # Assert every exception in Psi_I and goal_psi obeys declared bound
    if use_e0_guards:
        assert all(len(ex) == 0 for (_, _, ex) in Psi_I)
        assert len(goal_psi[2]) == 0
    else:
        assert all(len(ex) <= 2 for (_, _, ex) in Psi_I)
    return (A_I, Psi_I, goal_psi)


def eval_clauses(z, x, y, clauses):
    env = {}
    for j in range(len(z)):
        env[("z", j)] = z[j]
    for i in range(len(x)):
        env[("x", i)] = x[i]
    for m in range(len(y)):
        env[("y", m)] = y[m]
    for cl in clauses:
        ok = False
        for (vk, idx, pol) in cl:
            if env[(vk, idx)] == pol:
                ok = True
                break
        if not ok:
            return False
    return True


def eval_qbf3(s, k, r, clauses):
    for z in all_tuples(s, (0, 1)):
        all_x = True
        for x in all_tuples(k, (0, 1)):
            ex_y = False
            for y in all_tuples(r, (0, 1)):
                if eval_clauses(z, x, y, clauses):
                    ex_y = True
                    break
            if not ex_y:
                all_x = False
                break
        if all_x:
            return True
    return False


def check_row4_update_and_sem(s, k, r, clauses, z_choice):
    A_I, Psi_I, goal_psi = build_qbf_instance(s, k, r, clauses, False)
    T_t = set(("Z_" + str(j), (1 - z_choice[j],)) for j in range(s))
    new_Psi = []
    for (lits, vlist, excs) in Psi_I:
        extra = list(excs)
        if len(lits) > 1:
            for j in range(s):
                extra.append((("z_" + str(j), 1 - z_choice[j]),))
        new_Psi.append((lits, vlist, tuple(extra)))
    A_updated = A_I.union(T_t)
    sem_ok = semantic_entails_psi(A_I, Psi_I, T_t, set(), goal_psi, (0, 1))
    res_lits = [("X_" + str(i), (("v", "x_" + str(i)),)) for i in range(k)]
    res_lits = res_lits + [("Z_" + str(j), (("c", z_choice[j]),)) for j in range(s)]
    res_goal = (tuple(res_lits), tuple("x_" + str(i) for i in range(k)), ())
    syn_ok = semantic_entails_psi(A_updated, new_Psi, set(), set(), res_goal, (0, 1))
    assert sem_ok == syn_ok, (z_choice, sem_ok, syn_ok)
    return sem_ok


def check_row2b_e0(s, k, r, clauses, z_choice):
    A_I, Psi_I, goal_psi = build_qbf_instance(s, k, r, clauses, True)
    assert check_initial_consistent(A_I, Psi_I, (0, 1)) is True
    T_t = set()
    for i in range(k):
        T_t.add(("B_" + str(i), (0,)))
        T_t.add(("B_" + str(i), (1,)))
    for j in range(s):
        T_t.add(("Z_" + str(j), (1 - z_choice[j],)))
    return semantic_entails_psi(A_I, Psi_I, T_t, set(), goal_psi, (0, 1))


def check_row2a_e0_l0():
    # 1. 3-COL on C_3, C_4, K_4 (A_I = empty, E = 0, L = 0, binary Edge)
    k3_edges = ((0, 1), (1, 0), (1, 2), (2, 1), (0, 2), (2, 0))
    def is_3col(n, edges):
        for col in all_tuples(n, (0, 1, 2)):
            if all((col[u], col[v]) in k3_edges for (u, v) in edges):
                return True
        return False
    assert is_3col(3, ((0, 1), (1, 2), (2, 0))) is True
    assert is_3col(4, ((0, 1), (1, 2), (2, 3), (3, 0))) is True
    assert is_3col(4, ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))) is False
    # 2. Verify generic sigma* matches full semantic_entails_psi even with non-empty A_I!
    # A_I = {P(0, 1)}; Psi_I = {[~P(x, y) v ~Q(y, z)]}; goal = [~Q(u, v)] (False) vs [~P(0, 1) v ~Q(u, v)] (True)
    A_I = {("P", (0, 1))}
    Psi_I = [((("P", (("v", "x"), ("v", "y"))), ("Q", (("v", "y"), ("v", "z")))), ("x", "y", "z"), ())]
    g_false = ((("Q", (("v", "u"), ("v", "v"))),), ("u", "v"), ())
    g_true = ((("P", (("c", 0), ("c", 1))), ("Q", (("c", 1), ("v", "v")))), ("v",), ())
    # Also test variable-only goal subsumed by A_I + S*
    g_sub = ((("Q", (("c", 1), ("v", "u"))),), ("u",), ())
    for g, exp in ((g_false, False), (g_true, True), (g_sub, True)):
        full = semantic_entails_psi(A_I, Psi_I, set(), set(), g, (0, 1))
        gen = generic_sigma_entails_e0(A_I, Psi_I, g, (0, 1))
        assert full == gen == exp, (g, full, gen, exp)
    return 6


def check_row3_c1():
    # C = 1, E <= 3, limited-form, 0-step 3-DNF TAUT over {0, 1, 2}^3 (2 = fresh constant)
    def in_psi(d, excs):
        for exc in excs:
            hit = True
            for (i, c) in exc:
                if d[i] != c:
                    hit = False
                    break
            if hit:
                return False
        return True

    def build_sok(k, terms):
        sok = [(((i, 0),), ((i, 1),)) for i in range(k)]
        for term in terms:
            sok.append(tuple(((idx, 1 - b),) for (idx, b) in term))
        return sok

    def entails_goal(k, sok):
        cov = 0
        for d in all_tuples(k, (0, 1, 2)):
            if any(in_psi(d, excs) for excs in sok):
                cov = cov + 1
        return (cov == 27, cov)

    full_3 = [((0, b0), (1, b1), (2, b2)) for b0 in (0, 1) for b1 in (0, 1) for b2 in (0, 1)]
    t2 = [
        ((0, 0), (1, 0), (2, 0)),
        ((0, 0), (1, 0), (2, 1)),
        ((0, 0), (1, 1), (2, 0)),
        ((0, 0), (1, 1), (2, 1)),
        ((0, 1), (0, 1), (0, 1)),
    ]
    f1 = [t for t in full_3 if t != ((0, 1), (1, 1), (2, 1))]
    f2 = [t for t in full_3 if t != ((0, 0), (1, 1), (2, 0)) and t != ((0, 1), (1, 0), (2, 1))]
    res = []
    for name, terms, exp in (("T1", full_3, True), ("T2", t2, True), ("F1", f1, False), ("F2", f2, False)):
        sok = build_sok(3, terms)
        assert max(len(ex) for ex in sok) == 3
        ok, cov = entails_goal(3, sok)
        assert ok == exp
        res.append((name, ok, cov))

    # Check P-time C=1 consistency checker on both consistent and inconsistent A_I
    psi_c1 = [((("P", (("v", "x"), ("v", "y"))),), ("x", "y"), ((("x", 0),), (("y", 1),)))]
    assert check_c1_consistent_poly({("P", (0, 0))}, psi_c1) is True
    assert check_c1_consistent_poly({("P", (1, 0))}, psi_c1) is False

    # DP 2x2 grid check (independent SAT + 3-DNF TAUT)
    def dp_ok(terms, sat_clauses):
        ok_d, _ = entails_goal(3, build_sok(3, terms))
        ok_s = any(
            all(any(a[i] == b for (i, b) in cl) for cl in sat_clauses)
            for a in all_tuples(2, (0, 1))
        )
        return ok_d and ok_s

    sat_y = (((0, 1), (1, 1)), ((0, 0), (1, 0)))
    sat_n = (((0, 1),), ((0, 0),))
    assert dp_ok(t2, sat_y) is True
    assert dp_ok(t2, sat_n) is False
    assert dp_ok(f1, sat_y) is False
    assert dp_ok(f1, sat_n) is False
    return res


def check_row1_v0_strips():
    def strips_sat(n, clauses):
        for assign in all_tuples(n, (0, 1)):
            sat_set = set()
            for j, cl in enumerate(clauses):
                for (i, b) in cl:
                    if assign[i] == b:
                        sat_set.add(j)
            if len(sat_set) == len(clauses):
                return True
        return False
    assert strips_sat(2, (((0, 1), (1, 1), (0, 1)), ((0, 0), (1, 0), (0, 0)))) is True
    assert strips_sat(1, (((0, 1), (0, 1), (0, 1)), ((0, 0), (0, 0), (0, 0)))) is False
    return 2


def main():
    audit = ast_self_audit(sys.argv[0])
    r1 = check_row1_v0_strips()
    r2a = check_row2a_e0_l0()
    r3 = check_row3_c1()

    # QBF_{2, forall} (s=0, k=1, r=1)
    q2_t = [(("x", 0, 1), ("y", 0, 0), ("x", 0, 1)), (("x", 0, 0), ("y", 0, 1), ("x", 0, 0))]
    q2_f = [(("x", 0, 1), ("x", 0, 1), ("x", 0, 1)), (("y", 0, 1), ("y", 0, 1), ("y", 0, 1))]
    q2_out = []
    for name, cl, exp in (("Q2T", q2_t, True), ("Q2F", q2_f, False)):
        A_I, Psi_I, goal_psi = build_qbf_instance(0, 1, 1, cl, False)
        assert check_initial_consistent(A_I, Psi_I, (0, 1)) is True
        r4_ok = semantic_entails_psi(A_I, Psi_I, set(), set(), goal_psi, (0, 1))
        r2b_ok = check_row2b_e0(0, 1, 1, cl, ())
        bf = eval_qbf3(0, 1, 1, cl)
        assert r4_ok == r2b_ok == bf == exp, (name, r4_ok, r2b_ok, bf, exp)
        q2_out.append((name, r4_ok, r2b_ok))

    # QBF_{3, exists} (s=1, k=1, r=1):
    # Q3T1: (z0 | x0 | y0) & (z0 | ~x0 | ~y0) (TRUE for both z0=0 and z0=1)
    # Q3T2: (~z0) & (x0 == y0) (TRUE only for z0=0)
    # Q3F1: (x0) (FALSE for all z0)
    # Q3F2: (z0 == x0) (FALSE for all z0)
    q3_cases = (
        ("Q3T1", [(("z", 0, 1), ("x", 0, 1), ("y", 0, 1)), (("z", 0, 1), ("x", 0, 0), ("y", 0, 0))], True),
        ("Q3T2", [(("z", 0, 0), ("z", 0, 0), ("z", 0, 0)), (("x", 0, 1), ("y", 0, 0), ("x", 0, 1)), (("x", 0, 0), ("y", 0, 1), ("x", 0, 0))], True),
        ("Q3F1", [(("x", 0, 1), ("x", 0, 1), ("x", 0, 1))], False),
        ("Q3F2", [(("z", 0, 1), ("x", 0, 0), ("z", 0, 1)), (("z", 0, 0), ("x", 0, 1), ("z", 0, 0))], False),
    )
    q3_out = []
    for name, cl, exp in q3_cases:
        per_r4 = []
        per_r2b = []
        for b0 in (0, 1):
            ok4 = check_row4_update_and_sem(1, 1, 1, cl, (b0,))
            ok2b = check_row2b_e0(1, 1, 1, cl, (b0,))
            inner = all(any(eval_clauses((b0,), x, y, cl) for y in all_tuples(1, (0, 1))) for x in all_tuples(1, (0, 1)))
            assert ok4 == ok2b == inner
            per_r4.append(1 if ok4 else 0)
            per_r2b.append(1 if ok2b else 0)
        assert (1 in per_r4) == (1 in per_r2b) == eval_qbf3(1, 1, 1, cl) == exp
        q3_out.append((name, exp, tuple(per_r4)))

    # QBF_{3, exists} (s=2, k=1, r=1)
    q3_s2 = [
        (("z", 0, 1), ("z", 1, 0), ("z", 0, 1)),
        (("z", 0, 0), ("z", 1, 1), ("z", 0, 0)),
        (("z", 0, 1), ("x", 0, 1), ("y", 0, 1)),
        (("z", 1, 0), ("x", 0, 0), ("y", 0, 0)),
    ]
    s2_r4 = []
    s2_r2b = []
    for z in all_tuples(2, (0, 1)):
        ok4 = check_row4_update_and_sem(2, 1, 1, q3_s2, z)
        ok2b = check_row2b_e0(2, 1, 1, q3_s2, z)
        inner = all(any(eval_clauses(z, x, y, q3_s2) for y in all_tuples(1, (0, 1))) for x in all_tuples(1, (0, 1)))
        assert ok4 == ok2b == inner
        s2_r4.append(1 if ok4 else 0)
        s2_r2b.append(1 if ok2b else 0)
    assert s2_r4 == s2_r2b == [1, 0, 0, 1]

    print(
        audit
        + " | PSIPLAN06_VERIFY_OK"
        + " r1=" + str(r1)
        + " r2a=" + str(r2a)
        + " r3=" + str(r3)
        + " q2=" + str(q2_out)
        + " q3=" + str(q3_out)
        + " s2=" + str(s2_r4)
        + " e0_match=True"
        + " ALL_CHECKS_PASSED"
    )


main()
