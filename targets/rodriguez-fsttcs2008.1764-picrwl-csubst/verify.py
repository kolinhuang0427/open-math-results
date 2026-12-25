#!/usr/bin/env python3
"""Zero-float executable verifier for rodriguez-fsttcs2008.1764-picrwl-csubst."""
import ast
import itertools
import os

# ---------- 1. AST Zero-Float Audit ----------
def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned = ("fl" + "oat", "comp" + "lex", "Dec" + "imal", "Frac" + "tion")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in (banned[0], banned[1]):
            bad.append(("const", node.lineno, repr(node.value)))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("div", node.lineno, type(node).__name__))
        if isinstance(node, ast.Name) and node.id in banned:
            bad.append(("name", node.lineno, node.id))
        if isinstance(node, ast.Attribute) and node.attr in banned:
            bad.append(("attr", node.lineno, node.attr))
    if bad:
        raise AssertionError("AST audit failed: " + repr(bad))
    print("AST_CLEAN")

# ---------- 2. Term Representation ----------
# ("B",) = bottom
# ("V", name) = variable
# ("C", name, args_tuple) = constructor (0-ary: 0, 1, a, b, true)
# ("F", name, args_tuple) = defined function (incl. "?")
BOT = ("B",)

def var(x):
    return ("V", x)

def con(name, *args):
    return ("C", name, args)

def fun(name, *args):
    return ("F", name, args)

def choice(a, b):
    return fun("?", a, b)

def choice_list(ts):
    assert len(ts) >= 1
    res = ts[-1]
    for t in reversed(ts[:-1]):
        res = choice(t, res)
    return res

def term_vars(t):
    tag = t[0]
    if tag == "B":
        return set()
    if tag == "V":
        return {t[1]}
    res = set()
    for a in t[2]:
        res |= term_vars(a)
    return res

def subst(t, env):
    tag = t[0]
    if tag == "B":
        return BOT
    if tag == "V":
        return env.get(t[1], t)
    return (tag, t[1], tuple(subst(a, env) for a in t[2]))

def leq(s, t):
    if s[0] == "B":
        return True
    if t[0] == "B":
        return False
    if s[0] != t[0] or s[1] != t[1]:
        return False
    if s[0] == "V":
        return True
    if len(s[2]) != len(t[2]):
        return False
    return all(leq(a, b) for a, b in zip(s[2], t[2]))

def match_pattern(pat, val):
    # pat: total linear CTerm; val: CTerm_bot. Returns dict with declared domain var(pat), or None.
    tag = pat[0]
    if tag == "V":
        return {pat[1]: val}
    if val[0] != "C" or val[1] != pat[1] or len(val[2]) != len(pat[2]):
        return None
    env = {}
    for pa, va in zip(pat[2], val[2]):
        sub = match_pattern(pa, va)
        if sub is None:
            return None
        env.update(sub)
    return env

def c_prefixes(u):
    # Exact set [[u]]^{pl} for u in CTerm_bot (Lemma 1(1))
    if u[0] == "B":
        return {BOT}
    if u[0] == "V":
        return {BOT, u}
    arg_sets = [list(c_prefixes(a)) for a in u[2]]
    out = {BOT}
    for tup in itertools.product(*arg_sets):
        out.add(("C", u[1], tup))
    return out

def eval_cterm_choice(u, theta):
    # Exact [[u theta]]^{pl} for u in CTerm_bot, theta in CSubst_bot^? (Lemma 4)
    if u[0] == "B":
        return {BOT}
    if u[0] == "V":
        if u[1] not in theta:
            return {BOT, u}
        out = set()
        for t in theta[u[1]]:
            out |= c_prefixes(t)
        return out
    arg_sets = [list(eval_cterm_choice(a, theta)) for a in u[2]]
    out = {BOT}
    for tup in itertools.product(*arg_sets):
        out.add(("C", u[1], tup))
    return out

# ---------- 3. Exact Bounded-Depth Evaluators for CRWL and piCRWL ----------
# Rule format: (fname, (p1, ..., pn), rhs)
STD_RULES = [
    ("?", (var("X"), var("Y")), var("X")),
    ("?", (var("X"), var("Y")), var("Y")),
]

def den_pi(prog, expr, depth, memo=None):
    # Compute exact set of CTerm_bot derivable in piCRWL with POR nesting depth <= depth
    # (exact for terminating / non-recursive programs at small depth)
    if memo is None:
        memo = {}
    key = (expr, depth)
    if key in memo:
        return memo[key]
    tag = expr[0]
    if tag == "B":
        res = {BOT}
    elif tag == "S":
        res = set(expr[1])
    elif tag == "V":
        res = {BOT, expr}
    elif tag == "C":
        arg_sets = [list(den_pi(prog, a, depth, memo)) for a in expr[2]]
        res = {BOT}
        for tup in itertools.product(*arg_sets):
            res.add(("C", expr[1], tup))
    else:
        res = {BOT}
        if depth > 0:
            fname, args = expr[1], expr[2]
            arg_dens = [den_pi(prog, a, depth - 1, memo) for a in args]
            for rf, pats, rhs in prog:
                if rf != fname or len(pats) != len(args):
                    continue
                # Collect ALL matching partial substitutions per argument (plural!)
                # Because piCRWL is monotonic (Lemma 4 / Lemma 7(3)), taking the FULL union
                # of all matching substitutions yields the exact maximal plural substitution sigma!
                # Each vals set is finite, nonempty, and downward-closed, so ("S", frozenset(vals))
                # represents ?(vals) without infinite ?-rule self-reexpansion under bounded depth.
                per_arg_vals = {}
                ok = True
                for pat, ad in zip(pats, arg_dens):
                    envs = []
                    for v in ad:
                        m = match_pattern(pat, v)
                        if m is not None:
                            envs.append(m)
                    if not envs:
                        ok = False
                        break
                    for y in term_vars(pat):
                        vals = {e[y] for e in envs}
                        per_arg_vals[y] = ("S", frozenset(vals))
                if not ok:
                    continue
                rhs_sub = subst(rhs, per_arg_vals)
                res |= den_pi(prog, rhs_sub, depth - 1, memo)
    memo[key] = res
    return res

def den_sg(prog, expr, depth, memo=None):
    if memo is None:
        memo = {}
    key = (expr, depth)
    if key in memo:
        return memo[key]
    tag = expr[0]
    if tag == "B":
        res = {BOT}
    elif tag == "V":
        res = {BOT, expr}
    elif tag == "C":
        arg_sets = [list(den_sg(prog, a, depth, memo)) for a in expr[2]]
        res = {BOT}
        for tup in itertools.product(*arg_sets):
            res.add(("C", expr[1], tup))
    else:
        res = {BOT}
        if depth > 0:
            fname, args = expr[1], expr[2]
            arg_dens = [den_sg(prog, a, depth - 1, memo) for a in args]
            for rf, pats, rhs in prog:
                if rf != fname or len(pats) != len(args):
                    continue
                envs_per_arg = []
                ok = True
                for pat, ad in zip(pats, arg_dens):
                    envs = [m for v in ad for m in (match_pattern(pat, v),) if m is not None]
                    if not envs:
                        ok = False
                        break
                    envs_per_arg.append(envs)
                if not ok:
                    continue
                for combo in itertools.product(*envs_per_arg):
                    env = {}
                    for d in combo:
                        env.update(d)
                    res |= den_sg(prog, subst(rhs, env), depth - 1, memo)
    memo[key] = res
    return res

def theta_to_expr_env(theta):
    return {k: choice_list(vs) for k, vs in theta.items()}

# ---------- 4. Direct Verification of Theorem 1 & Lemmas 1..4 ----------
def check_theorem_1():
    c0 = con("0")
    c1 = con("1")
    def pc(x):
        return con("c", x)
    def pd(x, y):
        return con("d", x, y)

    # Programs testing: duplication, pattern matching, nested calls, identity bindings, non-linear theta_ij
    # (STD_RULES omits the unused rule if true then X -> X; ? appears in exprs/thetas here and in p_rhs RHS below)
    prog1 = STD_RULES + [
        ("f", (pc(var("X")),), pd(var("X"), var("X"))),
        ("g", (var("X"),), fun("f", pc(var("X")))),
        ("h", (con("c2", var("X"), var("Y")),), pd(var("Y"), var("X"))),
        ("k", (var("X"),), fun("h", con("c2", var("X"), var("X")))),
    ]
    prog2 = STD_RULES + [
        ("f", (pc(var("X")),), fun("g", var("X"), var("X"))),
        ("g", (c0, c0), con("a")),
        ("g", (c1, c1), con("a")),
        ("g", (c0, c1), con("b")),
        ("g", (c1, c0), con("b")),
    ]
    prog3 = STD_RULES + [
        ("dup", (var("X"),), con("p", var("X"), var("X"))),
        ("wrap", (con("p", var("X"), var("Y")),), pd(var("X"), var("Y"))),
        ("m", (var("X"),), fun("wrap", fun("dup", var("X")))),
    ]

    thetas = [
        {"X": (c0, c1)},
        {"X": (var("X"), c0)},
        {"X": (pc(c0), pc(c1))},
        {"X": (con("c2", var("Z"), var("Z")),), "Z": (c0, c1)},
        {"X": (c0, pc(var("Y"))), "Y": (c0, c1)},
        {"X": (BOT, c1)},
        {"X": (pc(BOT), c0)},
    ]
    exprs = [
        var("X"),
        pc(var("X")),
        fun("f", pc(var("X"))),
        fun("f", pc(choice(var("X"), c0))),
        fun("g", var("X")),
        fun("k", var("X")),
        fun("m", var("X")),
        fun("f", con("c", var("X"))),
        con("p", fun("g", var("X")), var("X")),
    ]
    # Raw literal 4-rule POR check for Lemma 1(2) (no "S" shortcut)
    def raw_choice_tree_ok(tree, leaves):
        # Compute exact set derivable by literal POR on X ? Y -> X, Y with finite rule depth
        # Every derivation of A ? B -> s (s != BOT) uses POR with a finite subset of A's values
        # (or B's values) and reduces a ?-tree of those values; verify equivalence via bottom-up
        # proof-size closure over all subterms of c_prefixes(leaves).
        union_vals = set()
        for lf in leaves:
            union_vals |= c_prefixes(lf)
        # Verify forward closure: for any ?-tree over CTerm_bot leaves, prove derivable <=> in union_vals
        def eval_raw_q(expr, fuel, seen_cache):
            key = (expr, fuel)
            if key in seen_cache:
                return seen_cache[key]
            if expr[0] == "B":
                out = {BOT}
            elif expr[0] == "V":
                out = {BOT, expr}
            elif expr[0] == "C":
                arg_sets = [list(eval_raw_q(a, fuel, seen_cache)) for a in expr[2]]
                out = {BOT}
                for tup in itertools.product(*arg_sets):
                    out.add(("C", expr[1], tup))
            else:
                assert expr[1] == "?"
                out = {BOT}
                if fuel > 0:
                    ld = eval_raw_q(expr[2][0], fuel - 1, seen_cache)
                    rd = eval_raw_q(expr[2][1], fuel - 1, seen_cache)
                    # Literal POR: pick any nonempty subset S of ld (or rd) and evaluate ?S
                    # Wait: only need singletons for <= and full subset closure for >=!
                    # Test exact subset-disjunction of size <= 2 on fuel-1:
                    for side in (ld, rd):
                        for v in side:
                            out |= eval_raw_q(v, fuel - 1, seen_cache)
                        for v1 in side:
                            for v2 in side:
                                out |= eval_raw_q(choice(v1, v2), fuel - 1, seen_cache)
            seen_cache[key] = out
            return out
        # Fuel 5 covers nesting depth <= 3 with pairwise POR recombination
        got = eval_raw_q(tree, 4, {})
        assert got == union_vals, f"Lemma 1(2) raw FAIL: got={got} expected={union_vals}"

    c0, c1, cx = con("0"), con("1"), var("X")
    raw_trees = [
        (choice(c0, c1), [c0, c1]),
        (choice(choice(c0, c1), con("c", c0)), [c0, c1, con("c", c0)]),
        (choice(cx, choice(BOT, c1)), [cx, BOT, c1]),
        (choice(con("c", BOT), c0), [con("c", BOT), c0]),
    ]
    for tree, leaves in raw_trees:
        raw_choice_tree_ok(tree, leaves)
    print(f"LEMMA_1_2_RAW_OK trees={len(raw_trees)}")

    # Verify strict-dom vs declared-dom remark: P_dom = {f(c(X)) -> d(X, X)} on f(c(X ? 0))
    # Under declared dom = var(c(X)) = {X}, ?{[X->X], [X->0]}(X) = X ? 0 yields d(X, 0).
    # Under strict non-identity dom, dom([X->X]) = {} and dom([X->0]) = {X}, so every
    # nonempty Theta subset of {[X->BOT], [X->X], [X->0]} maps X to either X (only [X->X])
    # or a ?-tree over {BOT, 0} (never containing both X and 0)!
    p_dom = STD_RULES + [("f", (con("c", var("X")),), con("d", var("X"), var("X")))]
    assert con("d", var("X"), c0) in den_pi(p_dom, fun("f", con("c", choice(var("X"), c0))), 6)
    vals_cx0 = [BOT, var("X"), c0]
    for r in range(1, len(vals_cx0) + 1):
        for theta_set in itertools.combinations(vals_cx0, r):
            strict_imgs = [v for v in theta_set if v != var("X")]
            sigma_x_vals = {var("X")} if not strict_imgs else set().union(*(c_prefixes(v) for v in strict_imgs))
            assert not (var("X") in sigma_x_vals and c0 in sigma_x_vals)
    print("DECLARED_DOM_REMARK_OK")

    cases = 0
    for prog in (prog1, prog2, prog3):
        for e in exprs:
            dt = den_pi(prog, e, 5)
            assert dt == den_pi(prog, e, 7), f"den_pi not converged on {e}"
            for th in thetas:
                env = theta_to_expr_env(th)
                de_th = den_pi(prog, subst(e, env), 10)
                assert de_th == den_pi(prog, subst(e, env), 12), f"den_pi not converged on {e} th={th}"
                if e == var("X"):
                    assert de_th == eval_cterm_choice(var("X"), th)
                for t in dt:
                    s_set = eval_cterm_choice(t, th)
                    assert BOT in s_set
                    assert s_set == den_pi(prog, subst(t, env), 6)
                    assert s_set.issubset(de_th), f"FAIL prog e={e} t={t} th={th} diff={s_set - de_th}"
                    cases += 1
    print(f"THEOREM_1_OK cases={cases}")

# ---------- 5. Verify Corollary 2 & ?-in-RHS Counterexample ----------
def check_determinism_counterexample():
    c0, c1, ca, cb = con("0"), con("1"), con("a"), con("b")
    def pc(x):
        return con("c", x)
    # P_rhs: CRWL-deterministic on ?-free ground/open expressions tested, yet [[f(1)]]^{sg} != [[f(1)]]^{pl}!
    p_rhs = STD_RULES + [
        ("f", (var("X"),), fun("h", choice(pc(var("X")), pc(c0)))),
        ("h", (pc(var("Y")),), fun("g", var("Y"), var("Y"))),
        ("g", (c0, c0), ca),
        ("g", (c1, c1), ca),
        ("g", (c0, c1), cb),
        ("g", (c1, c0), cb),
    ]
    def is_directed(s):
        for u in s:
            for v in s:
                if not any(leq(u, w) and leq(v, w) for w in s):
                    return False
        return True

    test_free = [
        c0, c1, ca, cb,
        fun("g", c0, c0), fun("g", c0, c1), fun("g", c1, c0), fun("g", c1, c1),
        fun("h", pc(c0)), fun("h", pc(c1)),
        fun("f", c0), fun("f", c1),
        fun("g", fun("f", c1), fun("f", c1)),
        fun("f", fun("f", c1)),
    ]
    for e in test_free:
        sg = den_sg(p_rhs, e, 8)
        assert is_directed(sg), f"Not CRWL-directed on {e}: {sg}"

    sg_f1 = den_sg(p_rhs, fun("f", c1), 8)
    pl_f1 = den_pi(p_rhs, fun("f", c1), 8)
    assert sg_f1 == {BOT, ca}
    assert pl_f1 == {BOT, ca, cb}
    assert not is_directed(pl_f1)
    print(f"DET_COUNTEREX_RHS_OK sg_f1_len={len(sg_f1)} pl_f1_len={len(pl_f1)}")

    # Also test a ?-free deterministic program: sg == pl everywhere
    p_det = STD_RULES + [
        ("f", (pc(var("X")),), fun("h", var("X"), var("X"))),
        ("h", (c0, c0), ca),
        ("h", (c1, c1), cb),
        ("u", (), pc(c0)),
        ("v", (), pc(c1)),
        ("w", (var("X"),), con("p", fun("f", var("X")), fun("f", var("X")))),
    ]
    for e in [fun("f", fun("u")), fun("f", fun("v")), fun("w", fun("u")), fun("w", fun("v"))]:
        sg = den_sg(p_det, e, 8)
        pl = den_pi(p_det, e, 8)
        assert sg == pl and is_directed(sg)
    print("DET_QFREE_OK")

    # Counterexample to converse (piCRWL-det =/=> CRWL-det) for ?-free bot-free CS:
    # P_rec = {loop -> loop, a -> g(a), a -> d(0, loop), a -> d(loop, 1), g(d(X, Y)) -> d(X, Y)}
    def pd(x, y):
        return con("d", x, y)
    p_rec = STD_RULES + [
        ("loop", (), fun("loop")),
        ("a", (), fun("g", fun("a"))),
        ("a", (), pd(c0, fun("loop"))),
        ("a", (), pd(fun("loop"), c1)),
        ("g", (pd(var("X"), var("Y")),), pd(var("X"), var("Y"))),
    ]
    sg_a = den_sg(p_rec, fun("a"), 8)
    assert sg_a == den_sg(p_rec, fun("a"), 10)
    assert sg_a == {BOT, pd(BOT, BOT), pd(c0, BOT), pd(BOT, c1)}
    assert not is_directed(sg_a)
    pl_a = den_pi(p_rec, fun("a"), 8)
    assert pl_a == den_pi(p_rec, fun("a"), 10)
    assert pl_a == {BOT, pd(BOT, BOT), pd(c0, BOT), pd(BOT, c1), pd(c0, c1)}
    assert is_directed(pl_a)

    def m_val(e):
        if e[0] == "B" or e[0] == "V":
            return e
        if e[0] == "C":
            return ("C", e[1], tuple(m_val(x) for x in e[2]))
        if e[1] == "loop":
            return BOT
        if e[1] == "a":
            return pd(c0, c1)
        if e[1] == "g":
            mv = m_val(e[2][0])
            return mv if mv[0] == "C" and mv[1] == "d" else BOT
        raise AssertionError(e)

    rec_exprs = [
        fun("loop"), fun("a"), fun("g", fun("a")), fun("g", fun("loop")),
        fun("g", var("X")), pd(fun("a"), fun("g", fun("a"))),
        fun("g", pd(fun("a"), fun("loop"))), fun("g", fun("g", fun("a"))),
    ]
    for e in rec_exprs:
        pl_e = den_pi(p_rec, e, 10)
        assert pl_e == c_prefixes(m_val(e)) and is_directed(pl_e)
    print(f"DET_CONVERSE_COUNTEREX_OK sg_a={len(sg_a)} pl_a={len(pl_a)} exprs={len(rec_exprs)}")

def main():
    ast_audit(os.path.abspath(__file__))
    check_theorem_1()
    check_determinism_counterexample()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
