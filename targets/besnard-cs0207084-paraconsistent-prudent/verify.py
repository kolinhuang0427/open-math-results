"""Pure-integer, zero-float, zero-division, zero-modulo, zero-bitwise AST-audited
verifier for the Pi_2^p-completeness reduction settling all six `in Pi_2^p`
entries of Table 1 (p. 14) of arXiv:cs/0207084v1 (Besnard-Schaub-Tompits-Woltran):
  - T_0: |-_p^±, |-_ph^±  (and |-_p, |-_ph)
  - T_1: |-_p, |-_ph
  - T_2: |-_p, |-_ph
"""

import ast
import sys


def audit_self():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "sys"}
    seen_imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                seen_imports.add(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float) or isinstance(node.value, complex):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("Disallowed bitwise Invert")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in (
                "float", "complex", "divmod", "pow", "round",
                "eval", "exec", "compile", "__import__", "getattr",
            ):
                raise AssertionError("Disallowed call: " + node.func.id)
    if seen_imports != allowed_imports:
        raise AssertionError("Unexpected imports: " + str(seen_imports))
    print("AST_AUDIT_OK nodes=" + str(nodes))


# Formula AST helpers:
#   ('var', name), ('not', f), ('and', f1, f2), ('or', f1, f2)
def v(name):
    return ("var", name)


def neg(f):
    return ("not", f)


def conj(a, b):
    return ("and", a, b)


def disj(a, b):
    return ("or", a, b)


def equiv(a, b):
    return conj(disj(neg(a), b), disj(a, neg(b)))


def eval_f(f, env):
    op = f[0]
    if op == "var":
        return env[f[1]]
    if op == "not":
        return 0 if eval_f(f[1], env) else 1
    if op == "and":
        if not eval_f(f[1], env):
            return 0
        return eval_f(f[2], env)
    if eval_f(f[1], env):
        return 1
    return eval_f(f[2], env)


# Exact CNF conversion for fast pure-Python DPLL SAT solving (zero external libs!)
def tseitin_clauses(f, counter, out_clauses):
    # Returns literal (varname, pol) representing formula f, appending CNF clauses
    op = f[0]
    if op == "var":
        return (f[1], 1)
    if op == "not":
        a, p = tseitin_clauses(f[1], counter, out_clauses)
        return (a, 0 if p else 1)
    la = tseitin_clauses(f[1], counter, out_clauses)
    lb = tseitin_clauses(f[2], counter, out_clauses)
    t = "__t" + str(counter[0])
    counter[0] = counter[0] + 1
    nt = (t, 0)
    pt = (t, 1)
    nla = (la[0], 0 if la[1] else 1)
    nlb = (lb[0], 0 if lb[1] else 1)
    if op == "and":
        out_clauses.append((nt, la))
        out_clauses.append((nt, lb))
        out_clauses.append((pt, nla, nlb))
    else:
        out_clauses.append((pt, nla))
        out_clauses.append((pt, nlb))
        out_clauses.append((nt, la, lb))
    return pt


def formulas_to_cnf(formulas):
    counter = [0]
    clauses = []
    for f in formulas:
        lit = tseitin_clauses(f, counter, clauses)
        clauses.append((lit,))
    return clauses, counter[0]


def dpll(clauses, assign):
    # Pure-Python DPLL with unit propagation; assign is dict var -> 0/1
    cur = dict(assign)
    changed = True
    while changed:
        changed = False
        for cl in clauses:
            sat = False
            unassigned = None
            ucount = 0
            for var, pol in cl:
                if var in cur:
                    if cur[var] == pol:
                        sat = True
                        break
                else:
                    unassigned = (var, pol)
                    ucount = ucount + 1
            if sat:
                continue
            if ucount == 0:
                return None
            if ucount == 1:
                cur[unassigned[0]] = unassigned[1]
                changed = True
    # Pick first unassigned variable in an unsatisfied clause
    pick = None
    for cl in clauses:
        sat = False
        cl_pick = None
        for var, pol in cl:
            if var in cur:
                if cur[var] == pol:
                    sat = True
                    break
            elif cl_pick is None:
                cl_pick = var
        if not sat and cl_pick is not None:
            pick = cl_pick
            break
    if pick is None:
        return cur
    cur[pick] = 1
    res = dpll(clauses, cur)
    if res is not None:
        return res
    cur[pick] = 0
    return dpll(clauses, cur)


def is_sat_formulas(formulas):
    clauses, _ = formulas_to_cnf(formulas)
    return dpll(clauses, {}) is not None


def entails_formulas(prems, concl):
    return not is_sat_formulas(list(prems) + [neg(concl)])


def eval_qbf_2(xs, ys, theta):
    # Exact brute-force evaluation of ∀X ∃Y theta(X, Y)
    nx = len(xs)
    ny = len(ys)

    def rec_y(idx, env):
        if idx == ny:
            return eval_f(theta, env)
        env[ys[idx]] = 0
        if rec_y(idx + 1, env):
            return 1
        env[ys[idx]] = 1
        return rec_y(idx + 1, env)

    def rec_x(idx, env):
        if idx == nx:
            return rec_y(0, env)
        env[xs[idx]] = 0
        if not rec_x(idx + 1, env):
            return 0
        env[xs[idx]] = 1
        return rec_x(idx + 1, env)

    return rec_x(0, {})


def collect_polarities(f, pol, pols):
    op = f[0]
    if op == "var":
        pols.setdefault(f[1], set()).add(pol)
        return
    if op == "not":
        collect_polarities(f[1], 0 if pol else 1, pols)
        return
    collect_polarities(f[1], pol, pols)
    collect_polarities(f[2], pol, pols)


def sign_formula(f, pol, bipolar, ctr, occs):
    op = f[0]
    if op == "var":
        a = f[1]
        if a in bipolar:
            idx = ctr[0]
            ctr[0] = ctr[0] + 1
            vn = a + ("+" if pol else "-") + "_" + str(idx)
        else:
            vn = a + ("+" if pol else "-")
        lst = occs.setdefault(a, [])
        if (pol, vn) not in lst:
            lst.append((pol, vn))
        return v(vn)
    if op == "not":
        return sign_formula(f[1], 0 if pol else 1, bipolar, ctr, occs)
    if op == "and":
        l = sign_formula(f[1], pol, bipolar, ctr, occs)
        r = sign_formula(f[2], pol, bipolar, ctr, occs)
        return conj(l, r) if pol else disj(l, r)
    l = sign_formula(f[1], pol, bipolar, ctr, occs)
    r = sign_formula(f[2], pol, bipolar, ctr, occs)
    return disj(l, r) if pol else conj(l, r)


def build_reduction(xs, theta):
    # W = {s, ¬s ∨ (θ ∧ z ∧ g)} ∪ {p_i, q_i, ¬p_i ∨ x_i, ¬q_i ∨ ¬x_i}
    th_zg = conj(conj(theta, v("z")), v("g"))
    W = [v("s"), disj(neg(v("s")), th_zg)]
    for i in range(len(xs)):
        xi = xs[i]
        pi = "p" + str(i)
        qi = "q" + str(i)
        W.append(v(pi))
        W.append(v(qi))
        W.append(disj(neg(v(pi)), v(xi)))
        W.append(disj(neg(v(qi)), neg(v(xi))))
    return W


def build_theory(mode, W):
    # Per cs/0207084v1 p. 7, W_I^± indexes occurrences of atom a ONLY when a has
    # complementary occurrences in W; single-polarity atoms stay unindexed (a+, a-).
    pols = {}
    for f in W:
        collect_polarities(f, 1, pols)
    bipolar = {a for a, ps in pols.items() if len(ps) == 2} if mode != "T0" else set()
    ctr = [0]
    occs = {}
    V = [sign_formula(f, 1, bipolar, ctr, occs) for f in W]
    # Defaults: list of (atom, tag, j_formula, c_formula)
    defaults = []
    for a in sorted(occs.keys()):
        lst = occs[a]
        pos = [vn for pol, vn in lst if pol == 1]
        neg_l = [vn for pol, vn in lst if pol == 0]
        if mode == "T0" or a not in bipolar:
            vp = a + "+"
            vm = a + "-"
            jf = equiv(v(vp), neg(v(vm)))
            cf = conj(equiv(v(a), v(vp)), equiv(neg(v(a)), v(vm)))
            tag = "pair" if mode == "T0" else "single"
            defaults.append((a, tag, jf, cf))
        elif mode == "T1":
            for vp in pos:
                for vm in neg_l:
                    cf = conj(equiv(v(a), v(vp)), equiv(neg(v(a)), v(vm)))
                    defaults.append((a, "pair:" + vp + ":" + vm, cf, cf))
        else:  # T2
            for vp in pos:
                cf = equiv(v(a), v(vp))
                defaults.append((a, "pos:" + vp, cf, cf))
            for vm in neg_l:
                cf = equiv(neg(v(a)), v(vm))
                defaults.append((a, "neg:" + vm, cf, cf))
    return V, defaults, occs


def enumerate_all_mcs(V, defaults, use_j=False):
    # Exact enumeration of ALL maximal consistent subsets of defaults wrt V
    # via core-guided branching with explicit maximality filtering (no early exit).
    n = len(defaults)
    base_cnf, next_ctr = formulas_to_cnf(V)
    counter = [next_ctr]
    all_clauses = list(base_cnf)
    acts = []
    for i in range(n):
        f = defaults[i][2] if use_j else defaults[i][3]
        an = "__act" + str(i)
        acts.append(an)
        lit = tseitin_clauses(f, counter, all_clauses)
        all_clauses.append(((an, 0), lit))

    def sat_subset(chosen):
        assign = {}
        for idx in chosen:
            assign[acts[idx]] = 1
        return dpll(all_clauses, assign) is not None

    def shrink_core(must, opt):
        cur = list(opt)
        for j in range(len(cur)):
            x = cur[j]
            if x is None:
                continue
            test = must + [y for y in cur if y is not None and y != x]
            if not sat_subset(test):
                cur[j] = None
        return [y for y in cur if y is not None]

    mcs_set = set()

    def dfs_exact(inc, rem, excl):
        if sat_subset(inc + rem):
            full = inc + rem
            for e in excl:
                if sat_subset(full + [e]):
                    return
            mcs_set.add(frozenset(full))
            return
        core = shrink_core(inc, rem)
        forced = list(inc)
        cur_rem = list(rem)
        cur_excl = list(excl)
        for c in core:
            nr = [x for x in cur_rem if x != c]
            dfs_exact(forced, nr, cur_excl + [c])
            if sat_subset(forced + [c]):
                forced = forced + [c]
                cur_rem = nr
            else:
                return

    dfs_exact([], list(range(n)), [])
    free_exact = set(range(n))
    for m in mcs_set:
        free_exact.intersection_update(m)
    return sorted(free_exact), mcs_set


def compute_hierarchic_mcs(V, defaults, rank_fn, num_levels):
    # Direct Definition 5 (p. 8) + Theorem 5 (p. 9) evaluation of hierarchic
    # extensions: E_1 = V, E_{n+1} is an extension of (D_n, E_n) for n = 1..num_levels.
    blocks = [[] for _ in range(num_levels)]
    for idx in range(len(defaults)):
        atom = defaults[idx][0]
        r = rank_fn(atom)
        assert 1 <= r <= num_levels
        blocks[r - 1].append(idx)
    frontier = {(frozenset(), tuple(V))}
    level_gen_sets = []
    for lvl in range(num_levels):
        blk_idx = blocks[lvl]
        blk_defs = [defaults[i] for i in blk_idx]
        nxt = set()
        seen_gens = set()
        for gen_so_far, base_fs in frontier:
            _, mcs_c = enumerate_all_mcs(list(base_fs), blk_defs, use_j=False)
            _, mcs_j = enumerate_all_mcs(list(base_fs), blk_defs, use_j=True)
            assert mcs_c == mcs_j
            for local_m in mcs_c:
                added = frozenset(blk_idx[i] for i in local_m)
                new_gen = gen_so_far.union(added)
                if new_gen not in seen_gens:
                    seen_gens.add(new_gen)
                    new_base = tuple(base_fs) + tuple(defaults[i][3] for i in sorted(added))
                    nxt.add((new_gen, new_base))
        frontier = nxt
        level_gen_sets.append(seen_gens)
    return level_gen_sets


def build_c_star(mode, xs, ys, alpha, defaults, occs):
    # Exact C^* from Claims 1 & 2 of PROOF.md!
    x_set = set(xs)
    y_set = set(ys + ["z", "g"])
    p_map = {}
    q_map = {}
    for i in range(len(xs)):
        p_map["p" + str(i)] = alpha[i]
        q_map["q" + str(i)] = alpha[i]
    c_star = set()
    for idx in range(len(defaults)):
        a, tag, _, _ = defaults[idx]
        if a in x_set or a in y_set:
            c_star.add(idx)
        elif a in p_map:
            if p_map[a] == 1:
                c_star.add(idx)
            elif mode == "T2" and tag.startswith("pos:"):
                c_star.add(idx)
        elif a in q_map:
            if q_map[a] == 0:
                c_star.add(idx)
            elif mode == "T2" and tag.startswith("pos:"):
                c_star.add(idx)
        elif a == "s":
            if mode == "T2" and tag.startswith("pos:"):
                c_star.add(idx)
    return c_star


def verify_claims_on_c_star(mode, xs, ys, alpha, V, defaults, occs):
    c_star = build_c_star(mode, xs, ys, alpha, defaults, occs)
    # Claim 1: V ∪ c(C^*) is consistent (and explicitly check M_0 from PROOF.md!)
    m0 = {}
    m0["s"] = 1
    for pol, vn in occs["s"]:
        m0[vn] = 1
    for a in ys + ["z", "g"]:
        m0[a] = 0
        m0[a + "+"] = 0
        m0[a + "-"] = 1
        for pol, vn in occs.get(a, []):
            m0[vn] = 0 if pol == 1 else 1
    for i in range(len(xs)):
        xi = xs[i]
        ai = alpha[i]
        m0[xi] = ai
        for pol, vn in occs[xi]:
            m0[vn] = ai if pol == 1 else (0 if ai else 1)
        pi = "p" + str(i)
        m0[pi] = 1
        for pol, vn in occs[pi]:
            m0[vn] = 1 if pol == 1 else (0 if ai else 1)
        qi = "q" + str(i)
        m0[qi] = 1
        for pol, vn in occs[qi]:
            m0[vn] = 1 if pol == 1 else ai
    for f in V:
        assert eval_f(f, m0) == 1
    for idx in c_star:
        assert eval_f(defaults[idx][3], m0) == 1
    # Check M_0 falsifies g and g^+
    assert m0["g"] == 0
    for pol, vn in occs["g"]:
        assert m0[vn] == 0

    # Claim 2: V ∪ c(C^* ∪ {d}) and V ∪ j(C^* ∪ {d}) are UNSAT for EVERY d not in C^*!
    base_fs = list(V) + [defaults[idx][3] for idx in c_star]
    base_js = list(V) + [defaults[idx][2] for idx in c_star]
    for idx in range(len(defaults)):
        if idx not in c_star:
            assert not is_sat_formulas(base_fs + [defaults[idx][3]]), (
                "Claim 2 (c) failed for " + str(defaults[idx][:2]) + " in " + mode
            )
            assert not is_sat_formulas(base_js + [defaults[idx][2]]), (
                "Claim 2 (j) failed for " + str(defaults[idx][:2]) + " in " + mode
            )
    return c_star


def find_counterexample_alpha(xs, ys, theta):
    nx = len(xs)
    ny = len(ys)

    def check_alpha(alpha):
        env = {}
        for i in range(nx):
            env[xs[i]] = alpha[i]

        def rec_y(idx):
            if idx == ny:
                return eval_f(theta, env)
            env[ys[idx]] = 0
            if rec_y(idx + 1):
                return 1
            env[ys[idx]] = 1
            return rec_y(idx + 1)

        return rec_y(0)

    def rec_x(idx, cur):
        if idx == nx:
            if not check_alpha(cur):
                return list(cur)
            return None
        r = rec_x(idx + 1, cur + [0])
        if r is not None:
            return r
        return rec_x(idx + 1, cur + [1])

    return rec_x(0, [])


def run_suite():
    # 1-variable-X suite: full exact MCS enumeration on T_0, T_1, T_2!
    # Includes literal x / ¬x with unused y, mono-polarity multi-occurrence y (y∨y, ¬y∨¬y),
    # and m=0 (empty Y) as direct B2/N7 regression checks.
    suite1 = [
        ("x∧y", ["x"], ["y"], conj(v("x"), v("y")), 0),
        ("x≠y", ["x"], ["y"], conj(disj(v("x"), v("y")), disj(neg(v("x")), neg(v("y")))), 1),
        ("x", ["x"], ["y"], v("x"), 0),
        ("¬x", ["x"], ["y"], neg(v("x")), 0),
        ("x∨¬x", ["x"], ["y"], disj(v("x"), neg(v("x"))), 1),
        ("(x∧y)∨(¬x∧¬y)", ["x"], ["y"], disj(conj(v("x"), v("y")), conj(neg(v("x")), neg(v("y")))), 1),
        ("y∨y", ["x"], ["y"], disj(v("y"), v("y")), 1),
        ("x∧(¬y∨¬y)", ["x"], ["y"], conj(v("x"), disj(neg(v("y")), neg(v("y")))), 0),
        ("m0:x", ["x"], [], v("x"), 0),
    ]
    total_checks = 0
    hier_checks = 0
    for name, xs, ys, theta, expected in suite1:
        assert eval_qbf_2(xs, ys, theta) == expected
        W = build_reduction(xs, theta)
        alpha = find_counterexample_alpha(xs, ys, theta)
        assert (alpha is None) == (expected == 1)
        for mode in ("T0", "T1", "T2"):
            V, defaults, occs = build_theory(mode, W)
            # Single-polarity g and z must stay unindexed in W_I^± for all r
            assert occs["g"] == [(1, "g+")], name + " " + mode + " g indexed"
            assert occs["z"] == [(1, "z+")], name + " " + mode + " z indexed"
            if name == "y∨y":
                assert occs["y"] == [(1, "y+")], mode + " y∨y must stay unindexed"
                assert len([d for d in defaults if d[0] == "y"]) == 1
            if name == "x∧(¬y∨¬y)":
                assert occs["y"] == [(0, "y-")], mode + " ¬y∨¬y must stay unindexed"
                assert len([d for d in defaults if d[0] == "y"]) == 1
            if mode in ("T1", "T2"):
                # Single-polarity defaults have j != c (form (1)); bipolar have j == c (forms (3)-(4))
                for a, tag, jf, cf in defaults:
                    if tag == "single":
                        assert jf != cf
                    else:
                        assert jf == cf
            free_idx, mcs_set = enumerate_all_mcs(V, defaults, use_j=False)
            assert len(mcs_set) >= 1
            # Verify j(C) and c(C) yield the exact same MCS family on ALL of T_0, T_1, T_2
            free_j, mcs_set_j = enumerate_all_mcs(V, defaults, use_j=True)
            assert free_j == free_idx and mcs_set_j == mcs_set
            free_set = set(free_idx)
            # Check D_r[g] and D_r[z] always in Free (and non-empty singletons)
            g_idx = [i for i in range(len(defaults)) if defaults[i][0] == "g"]
            z_idx = [i for i in range(len(defaults)) if defaults[i][0] == "z"]
            assert len(g_idx) == 1 and g_idx[0] in free_set
            assert len(z_idx) == 1 and z_idx[0] in free_set
            # Check D_r[s] ⊆ Free iff expected == 1
            s_idx = [i for i in range(len(defaults)) if defaults[i][0] == "s"]
            if expected == 1:
                for i in s_idx:
                    assert i in free_set
            else:
                assert any(i not in free_set for i in s_idx)
                c_star = verify_claims_on_c_star(mode, xs, ys, alpha, V, defaults, occs)
                assert free_set.issubset(c_star)
                assert frozenset(c_star) in mcs_set
            # Check exact entailment of g (and g^+ for T_0)
            prems = list(V) + [defaults[i][3] for i in free_idx]
            ent_u = entails_formulas(prems, v("g"))
            assert ent_u == (expected == 1), name + " " + mode + " unsigned"
            if mode == "T0":
                ent_s = entails_formulas(prems, v("g+"))
                assert ent_s == (expected == 1), name + " T0 signed"
            # Verify Definition 5 hierarchic extensions under constant ranking rho ≡ 1
            # across 3 levels (D_1 = D_r, D_2 = D_3 = ∅) equal ordinary extensions identically
            levels = compute_hierarchic_mcs(V, defaults, lambda _a: 1, 3)
            assert levels[0] == mcs_set
            assert levels[1] == mcs_set
            assert levels[2] == mcs_set
            hier_checks = hier_checks + 1
            total_checks = total_checks + 1
    print("SUITE_1VAR_EXACT_MCS_OK cases=" + str(total_checks))

    # 2-variable-X suite: exact MCS on T_0 (plus hierarchic rho ≡ 1), and Claims 1-2 on T_0, T_1, T_2
    suite2 = [
        (
            "2var_TRUE",
            ["x1", "x2"],
            ["y"],
            conj(
                disj(disj(v("x1"), v("x2")), v("y")),
                disj(disj(neg(v("x1")), neg(v("x2"))), neg(v("y"))),
            ),
            1,
        ),
        (
            "2var_FALSE",
            ["x1", "x2"],
            ["y"],
            conj(
                disj(disj(v("x1"), neg(v("x2"))), v("y")),
                disj(disj(v("x1"), neg(v("x2"))), neg(v("y"))),
            ),
            0,
        ),
    ]
    checked2 = 0
    for name, xs, ys, theta, expected in suite2:
        assert eval_qbf_2(xs, ys, theta) == expected
        W = build_reduction(xs, theta)
        alpha = find_counterexample_alpha(xs, ys, theta)
        # Full exact MCS on T_0
        V0, d0, oc0 = build_theory("T0", W)
        assert oc0["g"] == [(1, "g+")] and oc0["z"] == [(1, "z+")]
        f0, mcs0 = enumerate_all_mcs(V0, d0, use_j=False)
        f0j, mcs0j = enumerate_all_mcs(V0, d0, use_j=True)
        assert f0 == f0j and mcs0 == mcs0j
        f0_set = set(f0)
        assert all(i in f0_set for i in range(len(d0)) if d0[i][0] in ("g", "z"))
        levels0 = compute_hierarchic_mcs(V0, d0, lambda _a: 1, 2)
        assert levels0[0] == mcs0 and levels0[1] == mcs0
        hier_checks = hier_checks + 1
        p0 = list(V0) + [d0[i][3] for i in f0]
        assert entails_formulas(p0, v("g")) == (expected == 1)
        assert entails_formulas(p0, v("g+")) == (expected == 1)
        checked2 = checked2 + 1
        # On FALSE case, explicitly verify Claims 1 & 2 (C^* is an MCS!) on T_0, T_1, T_2
        if expected == 0:
            for mode in ("T0", "T1", "T2"):
                Vm, dm, ocm = build_theory(mode, W)
                c_star = verify_claims_on_c_star(mode, xs, ys, alpha, Vm, dm, ocm)
                assert len(c_star) < len(dm)
                if mode == "T0":
                    assert frozenset(c_star) in mcs0
                checked2 = checked2 + 1
    print("SUITE_2VAR_OK checks=" + str(checked2))

    # Non-trivial 2-level ranking sanity check: rho(s) = 1, rho(other) = 2 on invalid x
    # strictly filters out the ordinary MCS omitting delta_s, confirming compute_hierarchic_mcs
    # actually distinguishes ranking levels.
    Wx = build_reduction(["x"], v("x"))
    Vx, dx, _ = build_theory("T0", Wx)
    _, ord_mcs_x = enumerate_all_mcs(Vx, dx, use_j=False)
    hier_2lvl = compute_hierarchic_mcs(Vx, dx, lambda a: 1 if a == "s" else 2, 2)
    assert hier_2lvl[1].issubset(ord_mcs_x)
    assert len(hier_2lvl[1]) < len(ord_mcs_x)
    print("HIERARCHIC_CONST_RANK_OK rho=1 verified=" + str(hier_checks) + " nontrivial_2lvl_strict=True")


def main():
    audit_self()
    run_suite()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
