"""Exact zero-float verifier for Zhou & Zhang (JAIR 40, 2011) WPE & PE proofs.

Imports strictly limited to `ast` and `sys`. Uses pure exact integer/boolean
arithmetic with zero floats, division, modulo, exponentiation, shifts, or
bitwise operations.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# AST purity self-audit
# ---------------------------------------------------------------------------

def audit_self(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    bad = []
    banned_binops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift,
                     ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd)
    banned_unary = (ast.Invert,)
    banned_calls = {"pow", "round", "divmod", "eval", "exec", "compile",
                    "__import__", "float"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                imports.append(a.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(str(node.module))
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float_const", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            bad.append((type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_binops):
            bad.append(("Aug_" + type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unary):
            bad.append((type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad.append(("call_" + node.func.id, node.lineno))
    assert sorted(imports) == ["ast", "sys"], f"Unexpected imports: {imports}"
    assert not bad, f"AST audit violations: {bad}"
    return imports


# ---------------------------------------------------------------------------
# Propositional formulas over {CONST, VAR, NOT, IMP} with AND/OR/IFF sugar
# ---------------------------------------------------------------------------

def C(val):
    return ("CONST", bool(val))


def V(name):
    return ("VAR", name)


def N(a):
    return ("NOT", a)


def IMP(a, b):
    return ("IMP", a, b)


def OR(*args):
    if not args:
        return C(False)
    cur = args[0]
    for nxt in args[1:]:
        cur = ("OR", cur, nxt)
    return cur


def AND(*args):
    if not args:
        return C(True)
    cur = args[0]
    for nxt in args[1:]:
        cur = ("AND", cur, nxt)
    return cur


def IFF(a, b):
    return ("IFF", a, b)


def eval_f(f, env):
    op = f[0]
    if op == "CONST":
        return f[1]
    if op == "VAR":
        return env[f[1]]
    if op == "NOT":
        return not eval_f(f[1], env)
    if op == "IMP":
        return (not eval_f(f[1], env)) or eval_f(f[2], env)
    if op == "AND":
        return eval_f(f[1], env) and eval_f(f[2], env)
    if op == "OR":
        return eval_f(f[1], env) or eval_f(f[2], env)
    if op == "IFF":
        return eval_f(f[1], env) == eval_f(f[2], env)
    raise ValueError(op)


def atoms_of(f):
    op = f[0]
    if op == "CONST":
        return set()
    if op == "VAR":
        return {f[1]}
    if op == "NOT":
        return atoms_of(f[1])
    return atoms_of(f[1]).union(atoms_of(f[2]))


def all_tuples(n):
    if n == 0:
        return [()]
    prev = all_tuples(n - 1)
    out = []
    for t in prev:
        out.append(t + (0,))
        out.append(t + (1,))
    return out


def env_from_tuple(u, vals):
    env = {}
    for i in range(len(u)):
        env[u[i]] = (vals[i] == 1)
    return env


def two_pow(k):
    res = 1
    for _ in range(k):
        res = res * 2
    return res


# ---------------------------------------------------------------------------
# Exact prime implicant computation (pure tuple Quine-McCluskey + Def. 2 ref)
# ---------------------------------------------------------------------------

def cube_to_frozenset(u, cube):
    items = []
    for i in range(len(u)):
        if cube[i] == 0:
            items.append((u[i], False))
        elif cube[i] == 1:
            items.append((u[i], True))
    return frozenset(items)


def cube_matches(cube, minterm):
    for i in range(len(cube)):
        c = cube[i]
        if c != -1 and c != minterm[i]:
            return False
    return True


def prime_implicants_qm(gamma_list, F, universe):
    """Compute exact PI(Gamma, F) via Prop. 1 and tuple Quine-McCluskey."""
    u = sorted(universe)
    n = len(u)
    g_minterms = []
    cur = set()
    for mt in all_tuples(n):
        env = env_from_tuple(u, mt)
        gs = True
        for g in gamma_list:
            if not eval_f(g, env):
                gs = False
                break
        if gs:
            g_minterms.append(mt)
            if eval_f(F, env):
                cur.add(mt)
        else:
            cur.add(mt)
    if not g_minterms:
        return []
    primes = set()
    while cur:
        nxt = set()
        used = set()
        for cube in cur:
            for i in range(n):
                if cube[i] == 0:
                    mate = cube[:i] + (1,) + cube[i + 1:]
                    if mate in cur:
                        nxt.add(cube[:i] + (-1,) + cube[i + 1:])
                        used.add(cube)
                        used.add(mate)
        for cube in cur:
            if cube not in used:
                primes.add(cube)
        cur = nxt
    pis = []
    for cube in primes:
        ok = False
        for mt in g_minterms:
            if cube_matches(cube, mt):
                ok = True
                break
        if ok:
            pis.append(cube_to_frozenset(u, cube))
    return pis


def prime_implicants_def2(gamma_list, F, universe):
    """Direct naive Definition 2 implementation for cross-checking QM."""
    u = sorted(universe)
    n = len(u)
    g_models = []
    f_vals = []
    for mt in all_tuples(n):
        env = env_from_tuple(u, mt)
        gs = True
        for g in gamma_list:
            if not eval_f(g, env):
                gs = False
                break
        if gs:
            g_models.append(mt)
            f_vals.append(eval_f(F, env))

    def cons_and_ent(cube):
        seen = False
        for idx in range(len(g_models)):
            if cube_matches(cube, g_models[idx]):
                seen = True
                if not f_vals[idx]:
                    return True, False
        return seen, seen

    def enum_cubes(pos, prefix):
        if pos == n:
            return [prefix]
        out = []
        for v in (-1, 0, 1):
            out.extend(enum_cubes(pos + 1, prefix + (v,)))
        return out

    pis = []
    for cube in enum_cubes(0, ()):
        cons, ent = cons_and_ent(cube)
        if not (cons and ent):
            continue
        minimal = True
        for i in range(n):
            if cube[i] != -1:
                sub = cube[:i] + (-1,) + cube[i + 1:]
                sc, se = cons_and_ent(sub)
                if sc and se:
                    minimal = False
                    break
        if minimal:
            pis.append(cube_to_frozenset(u, cube))
    return pis


def neg_lits(s):
    return frozenset((v, not val) for v, val in s)


def check_wpe(gamma, P, Q):
    u = set(atoms_of(P)).union(atoms_of(Q))
    for g in gamma:
        u.update(atoms_of(g))
    pip = prime_implicants_qm(gamma, P, u)
    if not pip:
        return False, pip, []
    piq = prime_implicants_qm(gamma, Q, u)
    for p in pip:
        hit = False
        for q in piq:
            if p.intersection(q):
                hit = True
                break
        if not hit:
            return False, pip, piq
    return True, pip, piq


def check_pe(gamma, P, Q):
    u = set(atoms_of(P)).union(atoms_of(Q))
    for g in gamma:
        u.update(atoms_of(g))
    pip = prime_implicants_qm(gamma, P, u)
    if not pip:
        return False, pip, []
    piq = prime_implicants_qm(gamma, Q, u)
    for p in pip:
        hit = False
        for q in piq:
            if p.intersection(q) and not p.intersection(neg_lits(q)):
                hit = True
                break
        if not hit:
            return False, pip, piq
    return True, pip, piq


# ---------------------------------------------------------------------------
# Exact QBF evaluators
# ---------------------------------------------------------------------------

def all_envs(vars_list):
    if not vars_list:
        return [{}]
    rest = all_envs(vars_list[1:])
    v = vars_list[0]
    out = []
    for r in rest:
        e0 = dict(r)
        e0[v] = False
        out.append(e0)
        e1 = dict(r)
        e1[v] = True
        out.append(e1)
    return out


def eval_2qbf(X, Y, A):
    for sx in all_envs(X):
        ok = True
        for sy in all_envs(Y):
            env = dict(sx)
            env.update(sy)
            if not eval_f(A, env):
                ok = False
                break
        if ok:
            return True
    return False


def eval_3qbf(X, Y, Z, A):
    for sx in all_envs(X):
        found_y = False
        for sy in all_envs(Y):
            all_z = True
            for sz in all_envs(Z):
                env = dict(sx)
                env.update(sy)
                env.update(sz)
                if not eval_f(A, env):
                    all_z = False
                    break
            if all_z:
                found_y = True
                break
        if not found_y:
            return False
    return True


# ---------------------------------------------------------------------------
# Theorem 2 (PE) and Theorem 1 (WPE) reductions
# ---------------------------------------------------------------------------

def build_pe(X, Y, Z, A, drop_g2=False, drop_zall_p=False,
             drop_z0=False, drop_z00=False):
    Xp = [x + "_p" for x in X]
    a = "a_sel"
    w = "w_dum"
    Zstar = list(Z)
    if not drop_z0:
        Zstar.append("z_0")
    if not drop_z00:
        Zstar.append("z_00")
    K = AND(*[IFF(V(X[i]), V(Xp[i])) for i in range(len(X))])
    Zall = AND(*[V(z) for z in Zstar])
    T = OR(*[V(z) for z in Zstar])
    F = OR(*[N(V(z)) for z in Zstar])
    gamma = [N(AND(V(a), A, V(w), T))]
    if not drop_g2:
        gamma.append(N(AND(V(a), K, Zall, V(w))))
    if drop_zall_p:
        P = AND(V(a), K)
    else:
        P = AND(V(a), K, Zall)
    Q = OR(AND(V(a), A, V(w), N(T)), AND(N(V(a)), F))
    return gamma, P, Q, Zstar, Xp, a, w


def build_wpe_component(idx, X, Y, A, U, V_, B, drop_negb=False, no_pad_y=False):
    b = "b_" + str(idx)
    Yp = list(Y)
    if not no_pad_y:
        pad = 0
        while len(Yp) < 2:
            Yp.append("yp_" + str(idx) + "_" + str(pad))
            pad = pad + 1
    Vp = list(V_) + ["v0_" + str(idx)]
    Tv = OR(*[V(v) for v in Vp])
    Fv = OR(*[N(V(v)) for v in Vp])
    g = [N(AND(V(b), B, Tv))]
    Pj = AND(V(b), A)
    if drop_negb:
        Dj = AND(V(b), B, N(Tv))
    else:
        Dj = OR(AND(V(b), B, N(Tv)), AND(N(V(b)), Fv))
    Tj = AND(OR(*[V(y) for y in Yp]), OR(*[N(V(y)) for y in Yp]))
    return b, Yp, Vp, g, Pj, Dj, Tj


def build_wpe(pairs, drop_T=False, drop_negb=False, no_pad_y=False):
    gamma = []
    P_disj = [V("b_0")]
    Q_disj = [V("b_0")]
    for idx in range(len(pairs)):
        X, Y, A, U, V_, B = pairs[idx]
        _, _, _, g, Pj, Dj, Tj = build_wpe_component(
            idx + 1, X, Y, A, U, V_, B, drop_negb=drop_negb, no_pad_y=no_pad_y
        )
        gamma.extend(g)
        P_disj.append(Pj)
        Q_disj.append(Dj)
        if not drop_T:
            Q_disj.append(Tj)
    return gamma, OR(*P_disj), OR(*Q_disj)


# ---------------------------------------------------------------------------
# Verification sections
# ---------------------------------------------------------------------------

def verify_qm_against_def2():
    vs = ["x", "y", "z"]
    tests = [
        ("empty_T", [], C(True)),
        ("empty_F", [], C(False)),
        ("empty_clause", [], OR(V("x"), N(V("y")))),
        ("empty_xor", [], IFF(V("x"), V("y"))),
        ("bg_unsat", [C(False)], V("x")),
        ("bg_entails", [V("x")], OR(V("x"), V("y"))),
        ("bg_impl", [IMP(V("x"), V("y"))], V("y")),
        ("bg_block", [N(AND(V("x"), V("y"), V("z")))],
         OR(AND(V("x"), V("y"), N(V("z"))), AND(N(V("x")), N(V("z"))))),
    ]
    for name, g, F in tests:
        u = set(atoms_of(F))
        for gg in g:
            u.update(atoms_of(gg))
        r_qm = set(prime_implicants_qm(g, F, u))
        r_d2 = set(prime_implicants_def2(g, F, u))
        assert r_qm == r_d2, f"QM!=Def2 on {name}: {r_qm} vs {r_d2}"
    # Also check Theorem 2 / Lemma 1(3) irrelevant atom invariance
    r1 = set(prime_implicants_qm([IMP(V("x"), V("y"))], V("y"), {"x", "y"}))
    r2 = set(prime_implicants_qm([IMP(V("x"), V("y"))], V("y"), {"x", "y", "z"}))
    assert r1 == r2
    print("CHECK 1 PASS: QM matches Def. 2 on 8/8 cases + irrelevant-atom check")


def verify_pe_suite():
    pe_tests = [
        ("T_const", [], [], [], C(True)),
        ("F_const", [], [], [], C(False)),
        ("no_X_true", [], ["y1"], ["z1"], OR(V("y1"), V("z1"))),
        ("no_X_false", [], ["y1"], ["z1"], IFF(V("y1"), V("z1"))),
        ("no_Y_true", ["x1"], [], ["z1"], OR(V("x1"), N(V("x1")), V("z1"))),
        ("no_Y_false", ["x1"], [], ["z1"], OR(V("x1"), N(V("z1")))),
        ("no_Z_true", ["x1"], ["y1"], [], IFF(V("x1"), V("y1"))),
        ("no_Z_false", ["x1"], ["y1"], [], AND(V("x1"), V("y1"))),
        ("taut_X", ["x1"], ["y1"], ["z1"], OR(V("x1"), N(V("x1")))),
        ("need_Z_false", ["x1"], ["y1"], ["z1"],
         OR(AND(V("x1"), V("y1")), AND(N(V("x1")), V("z1")))),
        ("eq_XZ_false", ["x1"], [], ["z1"], IFF(V("x1"), V("z1"))),
        ("eq_YZ_false", ["x1"], ["y1"], ["z1"], IFF(V("y1"), V("z1"))),
        ("A_x_and_z", ["x1"], ["y1"], ["z1"], AND(V("x1"), V("z1"))),
        ("A_nx_or_yz", ["x1"], ["y1"], ["z1"],
         OR(N(V("x1")), AND(V("y1"), V("z1")))),
        ("A_3qbf_false_subtle", ["x1"], ["y1"], ["z1"],
         OR(AND(V("x1"), V("y1"), N(V("z1"))),
            AND(N(V("x1")), N(V("y1")), V("z1")))),
        ("killer_2x2y1z", ["x1", "x2"], ["y1", "y2"], ["z1"],
         OR(AND(V("x1"), N(V("x2")), N(V("y1"))),
            AND(V("x1"), V("x2"),
                OR(AND(V("y1"), V("z1")), AND(N(V("y1")), V("y2")))),
            N(V("x1")))),
        ("A_2x1y1z_false", ["x1", "x2"], ["y1"], ["z1"],
         OR(AND(V("x1"), V("y1")),
            AND(N(V("x1")), V("x2"), V("z1")),
            AND(N(V("x1")), N(V("x2")), N(V("y1"))))),
        ("fail_only_at_all_true_Z", ["x1"], ["y1"], ["z1"],
         OR(AND(V("x1"), N(V("z1"))),
            AND(N(V("x1")), V("y1")))),
        ("fail_only_at_all_false_Z", ["x1"], ["y1"], ["z1"],
         OR(AND(V("x1"), V("z1")),
            AND(N(V("x1")), V("y1")))),
        ("singleton_gamma_equiv", ["x1"], ["y1"], ["z1"],
         OR(AND(V("x1"), V("y1")), AND(N(V("x1")), N(V("y1"))))),
    ]
    n_true = 0
    n_false = 0
    for name, X, Y, Z, A in pe_tests:
        truth = eval_3qbf(X, Y, Z, A)
        if truth:
            n_true = n_true + 1
        else:
            n_false = n_false + 1
        g, P, Q, Zstar, Xp, a, w = build_pe(X, Y, Z, A)
        got, pip, piq = check_pe(g, P, Q)
        assert got == truth, f"PE mismatch on {name}: truth={truth} got={got}"
        # Verify Claim 1 EXACTLY
        expected_pip = set()
        for sx in all_envs(X):
            items = [(a, True)]
            for i in range(len(X)):
                items.append((X[i], sx[X[i]]))
                items.append((Xp[i], sx[X[i]]))
            for z in Zstar:
                items.append((z, True))
            expected_pip.add(frozenset(items))
        assert set(pip) == expected_pip, f"Claim 1 mismatch on {name}"
        assert len(pip) == two_pow(len(X))
        # Verify Claim 2 structural properties on every matching pi'
        zset = set(Zstar)
        for p in pip:
            for q in piq:
                if p.intersection(q) and not p.intersection(neg_lits(q)):
                    assert (a, True) in q, f"a not in matching q on {name}"
                    assert (w, False) not in q, f"~w in matching q on {name}"
                    for lit_v, _ in q:
                        assert lit_v not in zset, f"Z* atom in matching q on {name}"
        # Also verify singleton Gamma = {g[0] & g[1]} gives identical result
        if name == "singleton_gamma_equiv":
            gs_got, gs_pip, gs_piq = check_pe([AND(g[0], g[1])], P, Q)
            assert gs_got == got and set(gs_pip) == set(pip) and set(gs_piq) == set(piq)
    print(f"CHECK 2 PASS: PE 20/20 cases (true={n_true}, false={n_false}), Claims 1-2 exact")


def verify_wpe_suite():
    # First check Lemma 4 (LEPR gadget) and Lemma 5 (PI(Gamma_j, b_j & A_j)) directly
    l4_cases = [
        ("B_true", [], [], C(True)),
        ("B_false", [], [], C(False)),
        ("B_u", ["u1"], ["v1"], V("u1")),
        ("B_v", ["u1"], ["v1"], V("v1")),
        ("B_iff", ["u1"], ["v1"], IFF(V("u1"), V("v1"))),
        ("B_u1_or_v1", ["u1"], ["v1"], OR(V("u1"), V("v1"))),
        ("B_u_no_v", ["u1"], [], V("u1")),
        ("B_v_no_u", [], ["v1"], V("v1")),
        ("B_2u_1v", ["u1", "u2"], ["v1"],
         OR(AND(V("u1"), V("u2")), AND(N(V("u1")), V("v1")))),
    ]
    for name, U, V_, B in l4_cases:
        truth = eval_2qbf(U, V_, B)
        b, _, _, g, _, Dj, _ = build_wpe_component(1, [], [], C(True), U, V_, B)
        u = set(atoms_of(Dj)).union(atoms_of(g[0]))
        pi_d = prime_implicants_qm(g, Dj, u)
        has_b = any((b, True) in p for p in pi_d)
        assert has_b == truth, f"Lemma 4 mismatch on {name}: truth={truth} has_b={has_b}"

    l5_cases = [
        ("A_true", [], [], C(True)),
        ("A_false", [], [], C(False)),
        ("A_x", ["x1"], ["y1"], V("x1")),
        ("A_y", ["x1"], ["y1"], V("y1")),
        ("A_x_or_y", ["x1"], ["y1"], OR(V("x1"), V("y1"))),
        ("A_iff", ["x1"], ["y1"], IFF(V("x1"), V("y1"))),
    ]
    for name, X, Y, A in l5_cases:
        b, _, _, g, Pj, _, _ = build_wpe_component(1, X, Y, A, ["u1"], ["v1"], V("u1"))
        u = set(atoms_of(Pj)).union(atoms_of(g[0]))
        lhs = set(prime_implicants_qm(g, Pj, u))
        rhs = set(frozenset(set(p).union({(b, True)})) for p in prime_implicants_qm([], A, atoms_of(A)))
        assert lhs == rhs, f"Lemma 5 mismatch on {name}: {lhs} vs {rhs}"

    # Now full-universe WPE end-to-end checks (0-pair, 1-pair, and 2-pair)
    wpe_cases = [
        ("empty_m0", []),
        ("T_to_T", [(["x1"], ["y1"], V("x1"), ["u1"], ["v1"], V("u1"))]),
        ("T_to_F", [(["x1"], ["y1"], V("x1"), ["u1"], ["v1"], V("v1"))]),
        ("F_to_F", [(["x1"], ["y1"], V("y1"), ["u1"], ["v1"], V("v1"))]),
        ("F_to_T", [(["x1"], ["y1"], V("y1"), ["u1"], ["v1"], V("u1"))]),
        ("const_T_to_F", [([], [], C(True), [], [], C(False))]),
        ("const_F_to_F", [([], [], C(False), [], [], C(False))]),
        ("const_T_to_T", [([], [], C(True), [], [], C(True))]),
        ("const_F_to_T", [([], [], C(False), [], [], C(True))]),
        ("or_to_iff", [(["x1"], ["y1"], OR(V("x1"), V("y1")), ["u1"], ["v1"], IFF(V("u1"), V("v1")))]),
        ("x_and_y_to_F", [(["x1"], ["y1"], AND(V("x1"), V("y1")), ["u1"], ["v1"], C(False))]),
        ("2pair_TtoT_and_TtoF", [
            (["x1"], [], V("x1"), ["u1"], [], V("u1")),
            ([], ["y2"], C(True), [], [], C(False)),
        ]),
        ("2pair_TtoT_and_FtoF", [
            (["x1"], [], V("x1"), ["u1"], [], V("u1")),
            ([], ["y2"], V("y2"), [], [], C(False)),
        ]),
        ("2pair_TtoF_and_TtoT", [
            ([], [], C(True), [], [], C(False)),
            (["x2"], [], V("x2"), ["u2"], [], V("u2")),
        ]),
        ("2pair_FtoF_and_FtoF", [
            (["x1"], ["y1"], IFF(V("x1"), V("y1")), [], [], C(False)),
            ([], ["y2"], V("y2"), [], [], C(False)),
        ]),
    ]
    wt = 0
    wf = 0
    for name, pairs in wpe_cases:
        truth = True
        for X, Y, A, U, V_, B in pairs:
            if eval_2qbf(X, Y, A) and not eval_2qbf(U, V_, B):
                truth = False
                break
        if truth:
            wt = wt + 1
        else:
            wf = wf + 1
        g, P, Q = build_wpe(pairs)
        got, pip, piq = check_wpe(g, P, Q)
        assert got == truth, f"WPE mismatch on {name}: truth={truth} got={got}"
    # Verify singleton Gamma equivalence on a 2-pair FALSE instance
    g2, P2, Q2 = build_wpe([
        (["x1"], [], V("x1"), ["u1"], [], V("u1")),
        ([], ["y2"], C(True), [], [], C(False)),
    ])
    got_s, _, _ = check_wpe([AND(g2[0], g2[1])], P2, Q2)
    assert got_s is False
    # Verify L(T_j) = Y'_j u -Y'_j for |Y'_j| = 2 and 3
    for m in (2, 3):
        ys = ["y" + str(i) for i in range(m)]
        Tm = AND(OR(*[V(y) for y in ys]), OR(*[N(V(y)) for y in ys]))
        pi_t = prime_implicants_qm([], Tm, set(ys))
        lit_union = set()
        for p in pi_t:
            lit_union.update(p)
        expected_lits = set()
        for y in ys:
            expected_lits.add((y, False))
            expected_lits.add((y, True))
        assert lit_union == expected_lits
    print(f"CHECK 3 PASS: WPE Lemmas 4-5 (9+6), full WPE 15/15 (true={wt}, false={wf}), L(T_j) exact")


def verify_lex_max_lemma():
    """Exhaustively verify Lemma 2 (IMP-2QBF reduction) for q=2 and q=3."""
    for q in (2, 3):
        histories = all_tuples(q)
        num_h = len(histories)
        # Check every complete binary oracle decision tree of depth q
        num_internal = num_h - 1
        oracle_configs = all_tuples(num_internal)
        # Test a balanced spread of acceptance vectors (all singletons, parity, inverted, all-0, all-1)
        acc_vecs = [tuple(0 for _ in range(num_h)), tuple(1 for _ in range(num_h))]
        for idx in range(num_h):
            acc_vecs.append(tuple(1 if i == idx else 0 for i in range(num_h)))
            acc_vecs.append(tuple(0 if i == idx else 1 for i in range(num_h)))
        checked = 0
        for o_bits in oracle_configs:
            # Map node index (1-based heap indexing) to its oracle answer
            def query_ans(hist, t):
                # Node index for prefix hist[:t] starting at 1
                node = 1
                for s in range(t):
                    node = node * 2 + hist[s]
                return o_bits[node - 1]

            # Find unique true history h*
            h_star_idx = 0
            node = 1
            h_star = ()
            for _ in range(q):
                ans = o_bits[node - 1]
                h_star = h_star + (ans,)
                node = node * 2 + ans
            for i in range(num_h):
                if histories[i] == h_star:
                    h_star_idx = i
                    break

            def is_valid(hist):
                for t in range(q):
                    if hist[t] == 1 and query_ans(hist, t) == 0:
                        return False
                return True

            # Verify Lex-Max Claim directly
            assert is_valid(h_star)
            for j in range(h_star_idx + 1, num_h):
                assert not is_valid(histories[j])

            # Verify IMP-2QBF equals acc[h_star_idx] for every acceptance vector
            for acc in acc_vecs:
                imp_val = True
                for j in range(num_h):
                    if acc[j] == 0 and is_valid(histories[j]):
                        any_higher = False
                        for k in range(j + 1, num_h):
                            if is_valid(histories[k]):
                                any_higher = True
                                break
                        if not any_higher:
                            imp_val = False
                            break
                assert imp_val == (acc[h_star_idx] == 1)
                checked = checked + 1
        print(f"CHECK 4 PASS (q={q}): Lex-Max + IMP-2QBF verified across {checked} (tree, acc) pairs")


def verify_negative_mutations():
    # Mutation 1: PE without Gamma's 2nd blocking formula breaks Claim 1 and returns FALSE on a TRUE 3-QBF
    X, Y, Z = ["x1", "x2"], ["y1", "y2"], ["z1"]
    A = OR(AND(V("x1"), N(V("x2")), N(V("y1"))),
           AND(V("x1"), V("x2"), OR(AND(V("y1"), V("z1")), AND(N(V("y1")), V("y2")))),
           AND(N(V("x1")), N(V("y1"))))
    assert eval_3qbf(X, Y, Z, A) is True
    gm, Pm, Qm, _, _, _, _ = build_pe(X, Y, Z, A, drop_g2=True)
    got_m, _, _ = check_pe(gm, Pm, Qm)
    assert got_m is False, "Expected drop_g2 mutation to return FALSE on TRUE 3-QBF"

    # Mutation 2: PE without Z_all in P gives false positive when pi'={x1, w, ~z1} avoids a
    A2 = OR(AND(V("x1"), N(V("z1"))), AND(N(V("x1")), V("y1")))
    assert eval_3qbf(["x1"], ["y1"], ["z1"], A2) is False
    gm2, Pm2, Qm2, _, _, _, _ = build_pe(["x1"], ["y1"], ["z1"], A2, drop_zall_p=True)
    got_m2, _, _ = check_pe(gm2, Pm2, Qm2)
    assert got_m2 is True, "Expected drop_zall_p mutation to give false positive"

    # Mutation 3: PE without dummy Z-vars fails when forall-Z fails ONLY at Z=(1,)
    assert eval_3qbf([], [], ["z1"], N(V("z1"))) is False
    gm3, Pm3, Qm3, _, _, _, _ = build_pe(
        [], [], ["z1"], N(V("z1")), drop_z0=True, drop_z00=True
    )
    got_m3, _, _ = check_pe(gm3, Pm3, Qm3)
    assert got_m3 is True, "Expected drop_z0+drop_z00 mutation to fail when A fails only at Z=1"

    # Mutation 4: PE without dummy Z-vars fails when forall-Z fails ONLY at Z=(1,1)
    assert eval_3qbf([], [], ["z1", "z2"], N(AND(V("z1"), V("z2")))) is False
    gm4, Pm4, Qm4, _, _, _, _ = build_pe(
        [], [], ["z1", "z2"], N(AND(V("z1"), V("z2"))), drop_z0=True, drop_z00=True
    )
    got_m4, _, _ = check_pe(gm4, Pm4, Qm4)
    assert got_m4 is True, "Expected drop_z0+drop_z00 mutation to fail when A fails only at Z=11"

    # Mutation 5: WPE without T_j fails on F->F with A=y1 (Psi=false, Theta=false => TRUE; mutated FALSE)
    gm5, Pm5, Qm5 = build_wpe([(["x1"], ["y1"], V("y1"), ["u1"], ["v1"], V("v1"))], drop_T=True)
    got_m5, _, _ = check_wpe(gm5, Pm5, Qm5)
    assert got_m5 is False, "Expected drop_T mutation to fail on F->F"

    # Mutation 6: WPE without Y-padding (|Y|=1) fails on F->F with A=y1
    gm6, Pm6, Qm6 = build_wpe([(["x1"], ["y1"], V("y1"), ["u1"], ["v1"], V("v1"))], no_pad_y=True)
    got_m6, _, _ = check_wpe(gm6, Pm6, Qm6)
    assert got_m6 is False, "Expected no_pad_y mutation to fail on F->F"

    # Mutation 7: WPE without (~b_j & F_{V'_j}) in D_j leaks b_j via {b_j, ~v1} on T->F
    gm7, Pm7, Qm7 = build_wpe([([], [], C(True), [], ["v1"], N(V("v1")))], drop_negb=True)
    got_m7, _, _ = check_wpe(gm7, Pm7, Qm7)
    assert got_m7 is True, "Expected drop_negb mutation to give false positive on T->F"

    print("CHECK 5 PASS: All 7/7 negative gadget mutations caught as expected")


def main():
    imports = audit_self(sys.argv[0])
    print(f"AST AUDIT PASS: imports={imports}")
    verify_qm_against_def2()
    verify_pe_suite()
    verify_wpe_suite()
    verify_lex_max_lemma()
    verify_negative_mutations()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
