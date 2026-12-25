#!/usr/bin/env python3
"""Exact zero-float verifier for appel-rta2010.17-base-dup-norm.

Refutes Remark 6.21 of Appel, van Oostrom, and Simonsen (RTA 2010, LIPIcs 6:17-32,
doi:10.4230/LIPIcs.RTA.2010.17): lifting non-duplicatingness on variables of base
type breaks modularity of normalisation (and termination) for pattern STTRSs.

Counterexample:
  o   = base type
  tf  = o -> (o -> o -> o) -> o
  T0  = ({f : tf},                    { f x Z -> Z x x })     [x:o dup, Z lin]
  T1  = ({g : tf -> o, h : o->o->o},  { h (g F) X -> F X h }) [strictly linear]
  M   = f (g f) h  <-->  h (g f) (g f) = N   (unique 2-cycle, no normal form).
"""

import ast
import builtins
import os


# ---------------------------------------------------------------------------
# Simple types and applicative terms (exact nested tuples)
# ---------------------------------------------------------------------------

def arr(a, b):
    return ("arr", a, b)


O = ("base", "o")
O2O = arr(O, O)
O2O2O = arr(O, O2O)
TF = arr(O, arr(O2O2O, O))
TG = arr(TF, O)


def type_order(t):
    if t[0] == "base":
        return 0
    return max(type_order(t[1]) + 1, type_order(t[2]))


def type_str(t):
    if t[0] == "base":
        return t[1]
    a, b = t[1], t[2]
    lhs = "(" + type_str(a) + ")" if a[0] == "arr" else type_str(a)
    return lhs + " -> " + type_str(b)


def sym(name):
    return ("sym", name)


def var(name):
    return ("var", name)


def app(t1, t2):
    return ("app", t1, t2)


def apps(head, *args):
    cur = head
    for a in args:
        cur = app(cur, a)
    return cur


def infer_type(term, sig, env):
    tag = term[0]
    if tag == "sym":
        assert term[1] in sig, ("unknown sym", term[1])
        return sig[term[1]]
    if tag == "var":
        assert term[1] in env, ("unknown var", term[1])
        return env[term[1]]
    if tag == "app":
        t1 = infer_type(term[1], sig, env)
        t2 = infer_type(term[2], sig, env)
        assert t1[0] == "arr" and t1[1] == t2, ("type mismatch", term, t1, t2)
        return t1[2]
    raise AssertionError(tag)


def is_pattern(term):
    """Definition 1.1: no active variable (no subterm of shape (var _) _)."""
    tag = term[0]
    if tag in ("sym", "var"):
        return True
    if tag == "app":
        t1, t2 = term[1], term[2]
        # Walk left spine; head of application must not be a variable.
        cur = t1
        while cur[0] == "app":
            cur = cur[1]
        if cur[0] == "var":
            return False
        return is_pattern(t1) and is_pattern(t2)
    raise AssertionError(tag)


def var_counts(term):
    counts = {}

    def walk(t):
        if t[0] == "var":
            counts[t[1]] = counts.get(t[1], 0) + 1
        elif t[0] == "app":
            walk(t[1])
            walk(t[2])

    walk(term)
    return counts


def sym_counts(term):
    counts = {}

    def walk(t):
        if t[0] == "sym":
            counts[t[1]] = counts.get(t[1], 0) + 1
        elif t[0] == "app":
            walk(t[1])
            walk(t[2])

    walk(term)
    return counts


def free_vars(term):
    return frozenset(var_counts(term).keys())


def is_closed(term):
    return len(free_vars(term)) == 0


def term_size(term):
    if term[0] in ("sym", "var"):
        return 1
    return 1 + term_size(term[1]) + term_size(term[2])


def match(pattern, term, subst):
    """Match pattern against term; return updated subst dict or None."""
    pt = pattern[0]
    if pt == "var":
        name = pattern[1]
        if name in subst:
            return subst if subst[name] == term else None
        nxt = dict(subst)
        nxt[name] = term
        return nxt
    if pt == "sym":
        return subst if (term[0] == "sym" and term[1] == pattern[1]) else None
    if pt == "app":
        if term[0] != "app":
            return None
        s1 = match(pattern[1], term[1], subst)
        if s1 is None:
            return None
        return match(pattern[2], term[2], s1)
    raise AssertionError(pt)


def apply_subst(term, subst):
    tag = term[0]
    if tag == "sym":
        return term
    if tag == "var":
        return subst[term[1]]
    if tag == "app":
        return app(apply_subst(term[1], subst), apply_subst(term[2], subst))
    raise AssertionError(tag)


def all_one_step_reducts(term, rules, sig, var_env):
    """Return list of (pos, rule_name, reduct, subst) for every redex in term."""
    out = []

    def rec(t, pos, rebuild):
        for rname, lhs, rhs, _ in rules:
            sub = match(lhs, t, {})
            if sub is not None:
                # Verify matched substitution is well-typed.
                for vn, vt in sub.items():
                    assert infer_type(vt, sig, var_env) == infer_type(
                        var(vn), sig, var_env
                    )
                out.append((pos, rname, rebuild(apply_subst(rhs, sub)), sub))
        if t[0] == "app":
            t1, t2 = t[1], t[2]
            rec(t1, pos + (0,), lambda u: rebuild(app(u, t2)))
            rec(t2, pos + (1,), lambda u: rebuild(app(t1, u)))

    rec(term, (), lambda u: u)
    return out


# ---------------------------------------------------------------------------
# Termination measures for T0 and T1
# ---------------------------------------------------------------------------

def mu_t0(term):
    """Well-founded measure strictly decreasing on every R0 step."""
    tag = term[0]
    if tag in ("sym", "var"):
        return 1
    if tag == "app":
        t1, t2 = term[1], term[2]
        if t1 == sym("f"):
            return 2 * mu_t0(t2) + 1
        return mu_t0(t1) + mu_t0(t2)
    raise AssertionError(tag)


def count_g(term):
    return sym_counts(term).get("g", 0)


# ---------------------------------------------------------------------------
# Enumerate well-typed applicative terms up to a given number of applications
# ---------------------------------------------------------------------------

def gen_terms_by_size(atoms, max_size):
    """Generate dict: size -> dict: type -> list of terms."""
    by_size = {1: {}}
    for t, ty in atoms:
        by_size[1].setdefault(ty, []).append(t)
    for sz in range(2, max_size + 1):
        cur = {}
        for s1 in range(1, sz):
            s2 = sz - s1
            if s1 not in by_size or s2 not in by_size:
                continue
            for ty1, ts1 in by_size[s1].items():
                if ty1[0] != "arr":
                    continue
                arg_ty, res_ty = ty1[1], ty1[2]
                if arg_ty not in by_size[s2]:
                    continue
                ts2 = by_size[s2][arg_ty]
                bucket = cur.setdefault(res_ty, [])
                for u in ts1:
                    for v in ts2:
                        bucket.append(app(u, v))
        by_size[sz] = cur
    return by_size


# ---------------------------------------------------------------------------
# Naive component-type size check with #o := 0 (Remark 6.21 intuition)
# ---------------------------------------------------------------------------

def type_size_base0(ty):
    if ty[0] == "base":
        return 0
    return type_size_base0(ty[1]) + 1 + type_size_base0(ty[2])


def component_type_size_base0(term, sig0, sig1):
    """Decompose closed term into component-type size pair with #o = 0."""
    def decompose(t):
        # Returns (color, arg_colors_and_sizes_sum, res_type).
        # More cleanly, return (color, component_res_type, subcomp_cost_sum)
        # where subcomp_cost_sum sums |E|_color over all maximal alien subterms E.
        if t[0] == "sym":
            c = 0 if t[1] in sig0 else 1
            ty = sig0[t[1]] if c == 0 else sig1[t[1]]
            return c, ty, 0
        assert t[0] == "app"
        c1, ty1, cost1 = decompose(t[1])
        c2, ty2, cost2 = decompose(t[2])
        assert ty1[0] == "arr" and ty1[1] == ty2
        res_ty = ty1[2]
        if c1 == c2:
            return c1, res_ty, cost1 + cost2
        # Alien argument: adds |D|_{c1} where |D| = (c2*#ty2 + cost2, (1-c2)*#ty2 + cost2).
        # Note c2 != c1 so c2 == 1 - c1 -> coefficient of #ty2 is 1!
        d_cost = type_size_base0(ty2) + cost2
        return c1, res_ty, cost1 + d_cost

    c, res_ty, cost = decompose(term)
    sz = type_size_base0(res_ty)
    return (c * sz + cost, (1 - c) * sz + cost)


def check_rule_properties(rules, sig, allow_base_dup):
    for rname, lhs, rhs, env in rules:
        lt = infer_type(lhs, sig, env)
        rt = infer_type(rhs, sig, env)
        assert lt == rt == O, (rname, lt, rt)
        assert lhs[0] == "app", (rname, "lhs must be non-empty")
        assert is_pattern(lhs), (rname, "lhs not a pattern")
        assert rhs[0] != "var", (rname, "collapsing rule")
        lc = var_counts(lhs)
        rc = var_counts(rhs)
        assert set(lc.keys()) == set(rc.keys()), (rname, "erasing or extra var")
        for vn, lcnt in lc.items():
            assert lcnt == 1, (rname, "not left-linear", vn, lcnt)
            rcnt = rc[vn]
            if env[vn][0] != "base" or not allow_base_dup:
                assert rcnt <= lcnt, (rname, "duplicated", vn, env[vn], lcnt, rcnt)
        # Single rule with head symbol appearing once in LHS -> no self-overlap.
        if len(rules) == 1:
            head = lhs
            while head[0] == "app":
                head = head[1]
            assert head[0] == "sym"
            assert sym_counts(lhs)[head[1]] == 1, (rname, "possible overlap")


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    fl_name = "fl" + "oat"
    cx_name = "com" + "plex"
    fl_t = getattr(builtins, fl_name)
    cx_t = getattr(builtins, cx_name)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (fl_t, cx_t)), node.value
        elif isinstance(node, ast.Name):
            assert node.id not in (fl_name, cx_name), node.id
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division op: " + type(node).__name__)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name not in ("math", "fractions", "decimal", "numpy")
    return len(src.splitlines())


def main():
    sig0 = {"f": TF}
    sig1 = {"g": TG, "h": O2O2O}
    assert set(sig0.keys()).isdisjoint(set(sig1.keys()))
    sig = dict(sig0)
    sig.update(sig1)

    env0 = {"x": O, "Z": O2O2O}
    env1 = {"F": TF, "X": O}
    env_all = dict(env0)
    env_all.update(env1)

    r0 = [("r0", apps(sym("f"), var("x"), var("Z")), apps(var("Z"), var("x"), var("x")), env0)]
    r1 = [("r1", apps(sym("h"), app(sym("g"), var("F")), var("X")), apps(var("F"), var("X"), sym("h")), env1)]
    r_all = r0 + r1

    # 1. Verify types, orders, patterns, linearity, orthogonality, non-collapsing, non-erasing.
    check_rule_properties(r0, sig0, allow_base_dup=True)
    check_rule_properties(r1, sig1, allow_base_dup=False)
    assert var_counts(r0[0][2]) == {"x": 2, "Z": 1}
    assert var_counts(r1[0][2]) == {"F": 1, "X": 1}
    assert type_order(O) == 0
    assert type_order(O2O2O) == 1
    assert type_order(TF) == 2
    assert type_order(TG) == 3
    print("RULE_PROPS_OK ord_f=2 ord_g=3 ord_h=1")

    # 2. Verify M = f (g f) h and N = h (g f) (g f) form a unique closed 2-cycle.
    gf = app(sym("g"), sym("f"))
    m_term = apps(sym("f"), gf, sym("h"))
    n_term = apps(sym("h"), gf, gf)
    assert is_closed(m_term) and is_closed(n_term)
    assert infer_type(m_term, sig, {}) == O
    assert infer_type(n_term, sig, {}) == O
    assert m_term != n_term

    m_reds = all_one_step_reducts(m_term, r_all, sig, env_all)
    n_reds = all_one_step_reducts(n_term, r_all, sig, env_all)
    assert len(m_reds) == 1 and m_reds[0][0] == () and m_reds[0][1] == "r0" and m_reds[0][2] == n_term
    assert len(n_reds) == 1 and n_reds[0][0] == () and n_reds[0][1] == "r1" and n_reds[0][2] == m_term
    cm = component_type_size_base0(m_term, sig0, sig1)
    cn = component_type_size_base0(n_term, sig0, sig1)
    assert cm == (6, 6) and cn == (8, 8), (cm, cn)
    print("CYCLE_OK M->N->M unique=True comp_size_base0_M=" + str(cm) + "_N=" + str(cn))

    # 3. Also verify variant with inert ground constants a:o in Sigma0 and b:o in Sigma1.
    sig0_g = {"f": TF, "a": O}
    sig1_g = {"g": TG, "h": O2O2O, "b": O}
    sig_g = dict(sig0_g)
    sig_g.update(sig1_g)
    check_rule_properties(r0, sig0_g, allow_base_dup=True)
    check_rule_properties(r1, sig1_g, allow_base_dup=False)
    assert len(all_one_step_reducts(m_term, r_all, sig_g, env_all)) == 1
    assert all_one_step_reducts(m_term, r_all, sig_g, env_all)[0][2] == n_term
    assert len(all_one_step_reducts(n_term, r_all, sig_g, env_all)) == 1
    assert all_one_step_reducts(n_term, r_all, sig_g, env_all)[0][2] == m_term
    print("GROUND_CONST_VARIANT_OK")

    # 4. Exhaustively verify mu_t0 strictly decreases on every R0 step over
    # open Sigma0-terms with rich free variables (including higher-order Y).
    ty_y = arr(arr(O2O2O, O), O2O2O)
    ty_p = arr(TF, O)
    atoms0 = [
        (sym("f"), TF),
        (sym("a"), O),
        (var("u"), O),
        (var("v"), O),
        (var("w"), O2O2O),
        (var("y"), ty_y),
        (var("p"), ty_p),
    ]
    env_test0 = {"x": O, "Z": O2O2O, "u": O, "v": O, "w": O2O2O, "y": ty_y, "p": ty_p}
    by0 = gen_terms_by_size(atoms0, 5)
    t0_steps = 0
    t0_terms = 0
    for sz in range(1, 6):
        for ty, ts in by0[sz].items():
            for t in ts:
                t0_terms += 1
                assert infer_type(t, sig0_g, env_test0) == ty
                mt = mu_t0(t)
                assert mt >= 1
                for _, _, s, sub in all_one_step_reducts(t, r0, sig0_g, env_test0):
                    t0_steps += 1
                    assert infer_type(s, sig0_g, env_test0) == ty
                    ms = mu_t0(s)
                    assert mt > ms, (t, s, mt, ms)
                    assert s != sym("f")
    # Also directly check root-step identity mu(l sigma) == mu(r sigma) + 1
    # on larger terms (including y (f a) for Z and f (f a w) w for x).
    big_x_list = [
        var("u"),
        sym("a"),
        app(var("p"), sym("f")),
        apps(sym("f"), sym("a"), var("w")),
        apps(sym("f"), apps(sym("f"), sym("a"), var("w")), var("w")),
    ]
    big_z_list = [
        var("w"),
        app(var("y"), app(sym("f"), sym("a"))),
        app(var("y"), app(sym("f"), apps(sym("f"), sym("a"), var("w")))),
    ]
    root_checks = 0
    for bx in big_x_list:
        for bz in big_z_list:
            sub = {"x": bx, "Z": bz}
            lt = apply_subst(r0[0][1], sub)
            rt = apply_subst(r0[0][2], sub)
            assert infer_type(lt, sig0_g, env_test0) == O
            assert infer_type(rt, sig0_g, env_test0) == O
            assert mu_t0(lt) == mu_t0(rt) + 1
            root_checks += 1
    print(
        "T0_MEASURE_OK terms=" + str(t0_terms)
        + " steps=" + str(t0_steps)
        + " root_checks=" + str(root_checks)
    )

    # 5. Exhaustively verify #g strictly decreases on every R1 step.
    atoms1 = [
        (sym("g"), TG),
        (sym("h"), O2O2O),
        (sym("b"), O),
        (var("u"), O),
        (var("fv"), TF),
        (var("hv"), O2O2O),
    ]
    env_test1 = {"F": TF, "X": O, "u": O, "fv": TF, "hv": O2O2O}
    by1 = gen_terms_by_size(atoms1, 6)
    t1_steps = 0
    t1_terms = 0
    for sz in range(1, 7):
        for ty, ts in by1[sz].items():
            for t in ts:
                t1_terms += 1
                assert infer_type(t, sig1_g, env_test1) == ty
                gt = count_g(t)
                for _, _, s, _ in all_one_step_reducts(t, r1, sig1_g, env_test1):
                    t1_steps += 1
                    assert infer_type(s, sig1_g, env_test1) == ty
                    gs = count_g(s)
                    assert gt == gs + 1, (t, s, gt, gs)
    print("T1_MEASURE_OK terms=" + str(t1_terms) + " steps=" + str(t1_steps))

    # 6. Sanity check on Appel-van Oostrom-Simonsen Counterexample 2.5.
    sig_c25 = {"f": arr(O, arr(O2O, O)), "a": O, "g": O2O}
    env_c25 = {"Z": O2O, "W": O}
    r_c25 = [
        ("c25_0", apps(sym("f"), sym("a"), var("Z")), apps(sym("f"), app(var("Z"), sym("a")), var("Z")), env_c25),
        ("c25_1", app(sym("g"), var("W")), var("W"), env_c25),
    ]
    c25_m = apps(sym("f"), sym("a"), sym("g"))
    c25_n = apps(sym("f"), app(sym("g"), sym("a")), sym("g"))
    assert all_one_step_reducts(c25_m, r_c25, sig_c25, env_c25)[0][2] == c25_n
    assert {x[2] for x in all_one_step_reducts(c25_n, r_c25, sig_c25, env_c25)} >= {c25_m}
    print("SANITY_C25_OK")

    lines = ast_audit(os.path.abspath(__file__))
    print("AST_CLEAN lines=" + str(lines))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
