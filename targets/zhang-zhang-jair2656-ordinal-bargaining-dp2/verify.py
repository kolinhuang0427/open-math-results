import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = set()
    augops = set()
    unops = set()
    open_calls = 0
    banned = []
    banned_bin = ("Div", "FloorDiv", "Mod", "Pow", "LShift", "RShift", "BitOr", "BitXor", "BitAnd")
    banned_calls = (
        "eval",
        "exec",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "compile",
        "globals",
        "locals",
        "vars",
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            banned.append(("ImportFrom", str(node.module)))
        elif isinstance(node, ast.BinOp):
            op = type(node.op).__name__
            binops.add(op)
            if op in banned_bin:
                banned.append(("BinOp", op))
        elif isinstance(node, ast.AugAssign):
            op = type(node.op).__name__
            augops.add(op)
            if op in banned_bin:
                banned.append(("AugAssign", op))
        elif isinstance(node, ast.UnaryOp):
            op = type(node.op).__name__
            unops.add(op)
            if op == "Invert":
                banned.append(("UnaryOp", op))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                banned.append(("Float", node.value))
            elif isinstance(node.value, complex):
                banned.append(("Complex", node.value))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    open_calls = open_calls + 1
                elif node.func.id in banned_calls:
                    banned.append(("Call", node.func.id))
            elif isinstance(node.func, ast.Attribute) and node.func.attr == "open":
                banned.append(("AttrOpen", node.func.attr))
    assert sorted(set(imports)) == ["ast", "sys"], f"bad imports: {imports}"
    assert open_calls == 1, f"bad open_calls: {open_calls}"
    assert not banned, f"banned AST nodes: {banned}"
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(set(imports))} "
        f"binops={sorted(binops)} augops={sorted(augops)} unops={sorted(unops)} "
        f"open_calls={open_calls} nodes={sum(1 for _ in ast.walk(tree))}"
    )


# Pure-int formula AST:
# ("const", 0 or 1), ("var", name), ("not", f), ("and", f1, f2), ("or", f1, f2), ("imp", f1, f2), ("iff", f1, f2)
def val_f(f, env):
    tag = f[0]
    if tag == "const":
        return f[1]
    if tag == "var":
        return env[f[1]]
    if tag == "not":
        return 1 - val_f(f[1], env)
    if tag == "and":
        return 1 if (val_f(f[1], env) == 1 and val_f(f[2], env) == 1) else 0
    if tag == "or":
        return 1 if (val_f(f[1], env) == 1 or val_f(f[2], env) == 1) else 0
    if tag == "imp":
        return 1 if (val_f(f[1], env) == 0 or val_f(f[2], env) == 1) else 0
    if tag == "iff":
        return 1 if val_f(f[1], env) == val_f(f[2], env) else 0
    raise ValueError(f"unknown tag: {tag}")


def all_envs(var_names):
    envs = [{}]
    for v in var_names:
        nxt = []
        for e in envs:
            e0 = dict(e)
            e0[v] = 0
            e1 = dict(e)
            e1[v] = 1
            nxt.append(e0)
            nxt.append(e1)
        envs = nxt
    return envs


def all_subsets(items):
    subs = [()]
    for x in items:
        nxt = []
        for s in subs:
            nxt.append(s)
            nxt.append(s + (x,))
        subs = nxt
    return subs


def vars_of(f):
    tag = f[0]
    if tag == "const":
        return set()
    if tag == "var":
        return {f[1]}
    if tag == "not":
        return vars_of(f[1])
    return vars_of(f[1]).union(vars_of(f[2]))


def envs_for(formulas):
    vs = set()
    for f in formulas:
        vs.update(vars_of(f))
    return all_envs(sorted(vs))


def is_consistent(formulas, envs=None):
    if envs is not None:
        for e in envs:
            ok = True
            for f in formulas:
                if val_f(f, e) == 0:
                    ok = False
                    break
            if ok:
                return True
        return False
    # Exact variable-connected-component decomposition
    f_vars = [vars_of(f) for f in formulas]
    used = [False] * len(formulas)
    for i in range(len(formulas)):
        if used[i]:
            continue
        comp_f = [formulas[i]]
        comp_v = set(f_vars[i])
        used[i] = True
        changed = True
        while changed:
            changed = False
            for j in range(len(formulas)):
                if not used[j] and comp_v.intersection(f_vars[j]):
                    used[j] = True
                    comp_f.append(formulas[j])
                    comp_v.update(f_vars[j])
                    changed = True
        comp_envs = all_envs(sorted(comp_v))
        sat = False
        for e in comp_envs:
            ok = True
            for f in comp_f:
                if val_f(f, e) == 0:
                    ok = False
                    break
            if ok:
                sat = True
                break
        if not sat:
            return False
    return True


def entails(premises, conclusion, envs=None):
    use_envs = envs_for(tuple(premises) + (conclusion,)) if envs is None else envs
    for e in use_envs:
        all_p = True
        for p in premises:
            if val_f(p, e) == 0:
                all_p = False
                break
        if all_p and val_f(conclusion, e) == 0:
            return False
    return True


def check_lc_all_subsets(levels, envs=None):
    # Checks Def. 1 (LC) for ALL subsets including n = 0 (no tautologies)
    ranked = []
    level_of = {}
    for idx, lv in enumerate(levels):
        for f in lv:
            ranked.append((idx, f))
            level_of[f] = idx
    all_items = [pair[1] for pair in ranked]
    use_envs = envs_for(all_items) if envs is None else envs
    for sub in all_subsets(all_items):
        for _, psi in ranked:
            if entails(sub, psi, use_envs):
                if not sub:
                    return False
                ok = False
                for phi in sub:
                    if level_of[psi] <= level_of[phi]:
                        ok = True
                        break
                if not ok:
                    return False
    return True


def check_lc_2level(levels, envs=None):
    assert len(levels) == 2
    for psi in levels[1]:
        if entails(levels[0], psi, envs):
            return False
    for f in levels[0] + levels[1]:
        if entails((), f, envs):
            return False
    return True


def union_unique(a, b):
    out = list(a)
    seen = set(a)
    for x in b:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return tuple(out)


def prefix_union(levels, k):
    out = []
    for i in range(k):
        if i < len(levels):
            for f in levels[i]:
                out.append(f)
    return tuple(out)


def is_deal(D1, D2, L1, L2, envs=None):
    X1 = prefix_union(L1, len(L1))
    X2 = prefix_union(L2, len(L2))
    s1 = set(D1)
    s2 = set(D2)
    sX1 = set(X1)
    sX2 = set(X2)
    if not s1.issubset(sX1) or not s2.issubset(sX2):
        return False
    inter = sX1.intersection(sX2)
    if not inter.issubset(s1) or not inter.issubset(s2):
        return False
    if not is_consistent(union_unique(D1, D2), envs):
        return False
    for k in range(1, len(L1) + 1):
        pref = set(prefix_union(L1, k))
        d1_le = tuple(f for f in D1 if f in pref)
        for psi in L1[k - 1]:
            if psi not in s1:
                if is_consistent(union_unique(d1_le + (psi,), D2), envs):
                    return False
    for k in range(1, len(L2) + 1):
        pref = set(prefix_union(L2, k))
        d2_le = tuple(f for f in D2 if f in pref)
        for psi in L2[k - 1]:
            if psi not in s2:
                if is_consistent(union_unique(d2_le + (psi,), D1), envs):
                    return False
    return True


def enumerate_deals(L1, L2, envs=None):
    X1 = prefix_union(L1, len(L1))
    X2 = prefix_union(L2, len(L2))
    sX2 = set(X2)
    inter = tuple(f for f in X1 if f in sX2)
    s_inter = set(inter)
    free1 = tuple(f for f in X1 if f not in s_inter)
    free2 = tuple(f for f in X2 if f not in s_inter)
    deals = []

    def gen_sub1(idx, cur1):
        if not is_consistent(cur1, envs):
            return
        if idx == len(free1):
            gen_sub2(0, cur1, inter)
            return
        gen_sub1(idx + 1, cur1)
        gen_sub1(idx + 1, cur1 + (free1[idx],))

    def gen_sub2(idx, D1, cur2):
        if not is_consistent(union_unique(D1, cur2), envs):
            return
        if idx == len(free2):
            if is_deal(D1, cur2, L1, L2, envs):
                deals.append((D1, cur2))
            return
        gen_sub2(idx + 1, D1, cur2)
        gen_sub2(idx + 1, D1, cur2 + (free2[idx],))

    gen_sub1(0, inter)
    return deals


def core_level_lemma2(L1, L2, envs=None):
    X1 = prefix_union(L1, len(L1))
    X2 = prefix_union(L2, len(L2))
    inter = tuple(f for f in X1 if f in set(X2))
    max_m = max(len(L1), len(L2))
    best = 0
    for k in range(0, max_m + 1):
        c = union_unique(union_unique(prefix_union(L1, k), prefix_union(L2, k)), inter)
        if is_consistent(c, envs):
            best = k
    return best


def compute_solution(L1, L2, envs=None):
    deals = enumerate_deals(L1, L2, envs)
    k_lem = core_level_lemma2(L1, L2, envs)
    max_m = max(len(L1), len(L2))
    k_def = 0
    for k in range(0, max_m + 1):
        p1 = set(prefix_union(L1, k))
        p2 = set(prefix_union(L2, k))
        found = False
        for D1, D2 in deals:
            if p1.issubset(set(D1)) and p2.issubset(set(D2)):
                found = True
                break
        if found:
            k_def = k
    assert k_lem == k_def, f"Lemma 2 mismatch: {k_lem} vs {k_def}"
    phi1 = set(prefix_union(L1, k_lem))
    phi2 = set(prefix_union(L2, k_lem))
    gamma = [(D1, D2) for (D1, D2) in deals if phi1.issubset(set(D1)) and phi2.issubset(set(D2))]
    assert gamma, "gamma(G) must be non-empty"
    X1 = prefix_union(L1, len(L1))
    X2 = prefix_union(L2, len(L2))
    F1 = tuple(f for f in X1 if all(f in set(D1) for (D1, _) in gamma))
    F2 = tuple(f for f in X2 if all(f in set(D2) for (_, D2) in gamma))
    return deals, k_lem, gamma, F1, F2


def dp2_check(L1, L2, S1, S2, envs=None):
    # L1 (Sigma_2^p): S1 <= X1, S2 <= X2, and for each phi in X_i \ S_i exists (D1, D2) in gamma with phi not in D_i
    # L2 (Pi_2^p):    for all (D1, D2) in gamma, S1 <= D1 and S2 <= D2
    X1 = prefix_union(L1, len(L1))
    X2 = prefix_union(L2, len(L2))
    k_star = core_level_lemma2(L1, L2, envs)
    phi1 = set(prefix_union(L1, k_star))
    phi2 = set(prefix_union(L2, k_star))
    deals = enumerate_deals(L1, L2, envs)
    gamma = [(D1, D2) for (D1, D2) in deals if phi1.issubset(set(D1)) and phi2.issubset(set(D2))]
    l1_ok = set(S1).issubset(set(X1)) and set(S2).issubset(set(X2))
    if l1_ok:
        for phi in X1:
            if phi not in set(S1):
                if not any(phi not in set(D1) for (D1, _) in gamma):
                    l1_ok = False
                    break
    if l1_ok:
        for phi in X2:
            if phi not in set(S2):
                if not any(phi not in set(D2) for (_, D2) in gamma):
                    l1_ok = False
                    break
    l2_ok = True
    for D1, D2 in gamma:
        if not set(S1).issubset(set(D1)) or not set(S2).issubset(set(D2)):
            l2_ok = False
            break
    return l1_ok, l2_ok


def single_formula_pi2(L1, L2, player, phi, envs=None):
    k_star = core_level_lemma2(L1, L2, envs)
    phi1 = set(prefix_union(L1, k_star))
    phi2 = set(prefix_union(L2, k_star))
    deals = enumerate_deals(L1, L2, envs)
    gamma = [(D1, D2) for (D1, D2) in deals if phi1.issubset(set(D1)) and phi2.issubset(set(D2))]
    for D1, D2 in gamma:
        target = D1 if player == 1 else D2
        if phi not in set(target):
            return False
    return True


def build_dp2_gadget(q1_vars_u, q1_vars_e, phi1, q2_vars_e, q2_vars_u, phi2):
    p = ("var", "p")
    s1 = ("var", "s1")
    a1 = ("var", "a1")
    t1 = ("var", "t1")
    x0 = ("var", "x0")
    s2 = ("var", "s2")
    a2 = ("var", "a2")
    t2 = ("var", "t2")
    y0 = ("var", "y0")

    psi1 = ("and", t1, ("imp", ("and", a1, s1), ("imp", x0, phi1)))
    psi2 = ("and", t2, ("imp", ("and", a2, s2), ("imp", y0, ("not", phi2))))

    xs = [x0] + [("var", v) for v in q1_vars_u]
    ys = [y0] + [("var", v) for v in q2_vars_e]

    L1 = [
        (p,),
        tuple(xs + [s1, a1] + ys + [s2, a2]),
    ]
    L2 = [
        (psi1, psi2),
        tuple([("not", v) for v in xs] + [("not", s1)] + [("not", v) for v in ys] + [("not", s2)]),
    ]
    target_S1 = (p, a1)
    target_S2 = (psi1, psi2)
    return L1, L2, target_S1, target_S2, a1, a2


def val_ae_qbf(u_vars, e_vars, mat):
    u_envs = all_envs(u_vars)
    e_envs = all_envs(e_vars)
    for ue in u_envs:
        found = False
        for ee in e_envs:
            e = dict(ue)
            e.update(ee)
            if val_f(mat, e) == 1:
                found = True
                break
        if not found:
            return False
    return True


def val_ea_qbf(e_vars, u_vars, mat):
    return not val_ae_qbf(e_vars, u_vars, ("not", mat))


# Pure-int PRNG without %, //, or bitwise ops
def lcg_next(state):
    s = state * 17 + 13
    while s >= 256:
        s = s - 256
    return s


def pick_index(state, n):
    state = lcg_next(state)
    r = state
    while r >= n:
        r = r - n
    return state, r


def make_formula_pool(var_names):
    pool = []
    for v in var_names:
        pool.append(("var", v))
        pool.append(("not", ("var", v)))
    for i in range(len(var_names)):
        for j in range(i + 1, len(var_names)):
            vi = ("var", var_names[i])
            vj = ("var", var_names[j])
            pool.append(("and", vi, vj))
            pool.append(("or", vi, vj))
            pool.append(("imp", vi, vj))
    return pool


def main():
    audit_line = ast_self_audit(__file__)
    print(audit_line)

    # 1. DP_2-hardness gadget across (T,T), (T,F), (F,T), (F,F), plus UNSAT matrix (U,T), (U,F)
    q1_cases = [
        ("T", ["x1"], ["w1"], ("iff", ("var", "x1"), ("var", "w1"))),
        ("F", ["x1"], ["w1"], ("and", ("var", "x1"), ("not", ("var", "w1")))),
        ("U", ["x1"], ["w1"], ("const", 0)),
    ]
    q2_cases = [
        ("T", ["y1"], ["z1"], ("imp", ("var", "z1"), ("var", "y1"))),
        ("F", ["y1"], ["z1"], ("iff", ("var", "y1"), ("var", "z1"))),
    ]

    summary = []
    for n1, u1, e1, m1 in q1_cases:
        for n2, e2, u2, m2 in q2_cases:
            v1 = val_ae_qbf(u1, e1, m1)
            v2 = val_ea_qbf(e2, u2, m2)
            assert (n1 == "T") == v1
            assert (n2 == "T") == v2
            L1, L2, S1, S2, a1, a2 = build_dp2_gadget(u1, e1, m1, e2, u2, m2)
            assert is_consistent(prefix_union(L1, 2))
            assert is_consistent(prefix_union(L2, 2))
            assert not set(prefix_union(L1, 2)).intersection(set(prefix_union(L2, 2)))
            assert check_lc_2level(L1)
            assert check_lc_2level(L2)
            deals, k_star, gamma, F1, F2 = compute_solution(L1, L2)
            assert k_star == 1
            assert 1 <= len(gamma) <= len(deals)
            assert (a1 in set(F1)) == v1
            assert (a2 in set(F1)) == (not v2)
            assert set(F2) == set(S2)
            exact_match = (set(F1) == set(S1)) and (set(F2) == set(S2))
            assert exact_match == (v1 and v2)
            l1_ok, l2_ok = dp2_check(L1, L2, S1, S2)
            assert (l1_ok and l2_ok) == exact_match
            assert l1_ok == v2 and l2_ok == v1
            assert single_formula_pi2(L1, L2, 1, a1) == v1
            assert single_formula_pi2(L1, L2, 1, a2) == (not v2)
            summary.append(f"{n1}{n2}:d={len(deals)},g={len(gamma)},L1={1 if l1_ok else 0},L2={1 if l2_ok else 0}")

    # 2. Empty-variable QBF edge cases: X = W = Y = Z = empty, phi_i in {0, 1}, full all-subset (LC) for n >= 0
    empty_ok = 0
    for c1 in (0, 1):
        for c2 in (0, 1):
            L1e, L2e, S1e, S2e, a1e, a2e = build_dp2_gadget([], [], ("const", c1), [], [], ("const", c2))
            assert is_consistent(prefix_union(L1e, 2))
            assert is_consistent(prefix_union(L2e, 2))
            assert check_lc_all_subsets(L1e)
            assert check_lc_all_subsets(L2e)
            _, ke, _, F1e, F2e = compute_solution(L1e, L2e)
            assert ke == 1
            assert (a1e in set(F1e)) == (c1 == 1)
            assert (a2e in set(F1e)) == (c2 == 0)
            assert set(F2e) == set(S2e)
            l1e, l2e = dp2_check(L1e, L2e, S1e, S2e)
            assert l1e == (c2 == 1) and l2e == (c1 == 1)
            assert (l1e and l2e) == (c1 == 1 and c2 == 1)
            empty_ok = empty_ok + 1

    # 3. Single-gadget all-subset (LC) for n >= 0 on both c1 in {0, 1}
    g1_ok = 0
    for c1 in (0, 1):
        g1_L1 = [(("var", "p"),), (("var", "x0"), ("var", "s1"), ("var", "a1"))]
        g1_psi1 = ("and", ("var", "t1"), ("imp", ("and", ("var", "a1"), ("var", "s1")), ("imp", ("var", "x0"), ("const", c1))))
        g1_L2 = [(g1_psi1,), (("not", ("var", "x0")), ("not", ("var", "s1")))]
        assert check_lc_all_subsets(g1_L1)
        assert check_lc_all_subsets(g1_L2)
        _, g1_k, _, g1_F1, g1_F2 = compute_solution(g1_L1, g1_L2)
        assert g1_k == 1
        assert (g1_F1 == (("var", "p"), ("var", "a1"))) == (c1 == 1)
        assert (g1_F1 == (("var", "p"),)) == (c1 == 0)
        assert g1_F2 == (g1_psi1,)
        assert single_formula_pi2(g1_L1, g1_L2, 1, ("var", "a1")) == (c1 == 1)
        g1_ok = g1_ok + 1

    # 4. Def. 2 condition 3 subtlety: D_i^{<=k} + {psi} + D_{-i} vs D_i + {psi} + D_{-i}
    sub_L1 = [(("var", "p"),), (("var", "a"),), (("var", "b"),)]
    imp_f = ("imp", ("and", ("var", "a"), ("var", "b")), ("var", "c"))
    sub_L2 = [(imp_f,), (("not", ("var", "c")),)]
    sub_envs = all_envs(["p", "a", "b", "c"])
    assert is_consistent(prefix_union(sub_L1, 3), sub_envs)
    assert is_consistent(prefix_union(sub_L2, 2), sub_envs)
    assert check_lc_all_subsets(sub_L1, sub_envs)
    assert check_lc_all_subsets(sub_L2, sub_envs)
    bad_D1 = (("var", "p"), ("var", "b"))
    bad_D2 = (imp_f, ("not", ("var", "c")))
    assert is_consistent(union_unique(bad_D1, bad_D2), sub_envs)
    assert not is_consistent(union_unique(bad_D1 + (("var", "a"),), bad_D2), sub_envs)
    assert is_consistent(union_unique((("var", "p"), ("var", "a")), bad_D2), sub_envs)
    assert not is_deal(bad_D1, bad_D2, sub_L1, sub_L2, sub_envs)
    sub_deals, sub_k, sub_gamma, _, _ = compute_solution(sub_L1, sub_L2, sub_envs)
    assert sub_k == 2 and len(sub_gamma) == 1 and len(sub_deals) == 2

    # 5. Edge cases: empty game m1=m2=0, consistent X1 u X2 (k=M), non-empty X1 cap X2, S_i not subset of X_i, S_i empty
    d0, k0, g0, f10, f20 = compute_solution([], [])
    assert k0 == 0 and d0 == [((), ())] and g0 == [((), ())] and f10 == () and f20 == ()
    assert dp2_check([], [], (), ()) == (True, True)
    assert dp2_check([], [], (("var", "z"),), ()) == (False, False)

    ec1_L1 = [(("var", "p"),), (("var", "q"),)]
    ec1_L2 = [(("var", "p"),), (("var", "r"),)]
    ec1_envs = all_envs(["p", "q", "r"])
    d_ec1, k_ec1, _, f1_ec1, f2_ec1 = compute_solution(ec1_L1, ec1_L2, ec1_envs)
    assert k_ec1 == 2 and len(d_ec1) == 1 and set(f1_ec1) == set(prefix_union(ec1_L1, 2))
    assert dp2_check(ec1_L1, ec1_L2, f1_ec1, f2_ec1, ec1_envs) == (True, True)
    assert dp2_check(ec1_L1, ec1_L2, f1_ec1 + (("var", "z"),), f2_ec1, ec1_envs) == (False, False)

    ec2_L1 = [(("var", "p"),), (("var", "q"),), (("var", "r"),)]
    ec2_L2 = [(("var", "s"),), (("not", ("var", "r")),), (("var", "q"),)]
    ec2_envs = all_envs(["p", "q", "r", "s"])
    d_ec2, k_ec2, _, f1_ec2, f2_ec2 = compute_solution(ec2_L1, ec2_L2, ec2_envs)
    assert k_ec2 == 2 and len(d_ec2) == 2
    assert ("var", "q") in set(f1_ec2) and ("var", "q") in set(f2_ec2)
    assert dp2_check(ec2_L1, ec2_L2, f1_ec2, f2_ec2, ec2_envs) == (True, True)
    assert dp2_check(ec2_L1, ec2_L2, (), (), ec2_envs) == (False, True)

    # 6. 40 deterministic random 1-3 level finite consistent games (pure-int LCG)
    pool = make_formula_pool(["a", "b", "c"])
    r_envs = all_envs(["a", "b", "c"])
    state = 42
    rand_checked = 0
    while rand_checked < 40:
        state, m1 = pick_index(state, 3)
        m1 = m1 + 1
        state, m2 = pick_index(state, 3)
        m2 = m2 + 1
        levels = []
        ok_both = True
        for _ in range(2):
            lv_list = []
            used_set = set()
            chosen_so_far = ()
            m_cur = m1 if len(levels) == 0 else m2
            for _k in range(m_cur):
                state, sz = pick_index(state, 3)
                cur = []
                tries = 0
                while len(cur) < sz and tries < 10:
                    tries = tries + 1
                    state, idx = pick_index(state, len(pool))
                    cand = pool[idx]
                    if cand in used_set:
                        continue
                    if is_consistent(chosen_so_far + tuple(cur) + (cand,), r_envs):
                        cur.append(cand)
                        used_set.add(cand)
                lv_list.append(tuple(cur))
                chosen_so_far = chosen_so_far + tuple(cur)
            levels.append(lv_list)
        if not ok_both:
            continue
        rL1, rL2 = levels[0], levels[1]
        _, _, _, rF1, rF2 = compute_solution(rL1, rL2, r_envs)
        rX1 = prefix_union(rL1, len(rL1))
        rX2 = prefix_union(rL2, len(rL2))
        assert dp2_check(rL1, rL2, rF1, rF2, r_envs) == (True, True)
        # Test S = empty, S = X, and S1 not subset of X1
        assert dp2_check(rL1, rL2, (), (), r_envs) == (len(rF1) == 0 and len(rF2) == 0, True)
        assert dp2_check(rL1, rL2, rX1, rX2, r_envs) == (True, len(rF1) == len(rX1) and len(rF2) == len(rX2))
        assert dp2_check(rL1, rL2, rF1 + (("var", "z"),), rF2, r_envs) == (False, False)
        for phi in rX1:
            assert single_formula_pi2(rL1, rL2, 1, phi, r_envs) == (phi in set(rF1))
        for phi in rX2:
            assert single_formula_pi2(rL1, rL2, 2, phi, r_envs) == (phi in set(rF2))
        rand_checked = rand_checked + 1

    print(
        f"JAIR2656_DP2_VERIFY_OK gadget_cases={len(summary)} "
        f"results=[{','.join(summary)}] "
        f"empty_var_qbf={empty_ok}/4 g1_lc_n0={g1_ok}/2 "
        f"def2_cond3_subtlety=PASS(deals={len(sub_deals)},gamma={len(sub_gamma)},k={sub_k}) "
        f"edge_empty_m0=PASS edge_consistent_k2=PASS edge_nonempty_inter=PASS "
        f"random_games={rand_checked} ALL_CHECKS_PASSED"
    )
    sys.exit(0)


if __name__ == "__main__":
    main()
