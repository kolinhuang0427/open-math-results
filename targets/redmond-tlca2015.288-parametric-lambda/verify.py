import ast
import signal
import sys


def _ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_calls = {"eval", "exec", "input", "compile", "pow", "__import__"}
    forbidden_names = {"argv", "float", "complex", "divmod", "random"}
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports or alias.asname is not None:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError(f"Forbidden operator: {type(node).__name__}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Forbidden constant: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"Forbidden name: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr == "argv":
            raise AssertionError("Forbidden attribute: argv")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError(f"Forbidden call: {node.func.id}")
            if node.func.id == "open":
                open_calls += 1
    if open_calls != 1:
        raise AssertionError(f"Expected open_calls==1, got {open_calls}")
    return sum(1 for _ in ast.walk(tree))


# Pure lambda-calculus AST with integer variable IDs (0 = invalid, >= 1 = real var).
# Nodes are immutable tuples:
#   ("V", x)
#   ("A", f, a)
#   ("L", x, body)


_NEXT_VAR = 100000


def fresh():
    global _NEXT_VAR
    _NEXT_VAR += 1
    return _NEXT_VAR


def var(x):
    return ("V", x)


def app(f, a):
    return ("A", f, a)


def apps(f, *args):
    cur = f
    for a in args:
        cur = ("A", cur, a)
    return cur


def lam(x, body):
    return ("L", x, body)


def lams(xs, body):
    cur = body
    for x in reversed(xs):
        cur = ("L", x, cur)
    return cur


def size(t):
    tag = t[0]
    if tag == "V":
        return 1
    if tag == "A":
        return size(t[1]) + size(t[2])
    return 1 + size(t[2])


def free_occ(t, x):
    tag = t[0]
    if tag == "V":
        return 1 if t[1] == x else 0
    if tag == "A":
        return free_occ(t[1], x) + free_occ(t[2], x)
    if t[1] == x:
        return 0
    return free_occ(t[2], x)


def fv(t):
    tag = t[0]
    if tag == "V":
        return {t[1]}
    if tag == "A":
        return fv(t[1]) | fv(t[2])
    s = fv(t[2])
    s.discard(t[1])
    return s


def in_phi_lin(t):
    # Exact check of Redmond p. 299 Phi_lin:
    # Var subset Phi_lin; M,N in Phi_lin => MN in Phi_lin;
    # M in Phi_lin and x occurs free EXACTLY once in M => lam x. M in Phi_lin.
    tag = t[0]
    if tag == "V":
        return True
    if tag == "A":
        return in_phi_lin(t[1]) and in_phi_lin(t[2])
    return in_phi_lin(t[2]) and free_occ(t[2], t[1]) == 1


def degree_lin(t):
    if in_phi_lin(t):
        return 0
    if t[0] == "A":
        return degree_lin(t[1]) + degree_lin(t[2])
    return 1 + degree_lin(t[2])


def subst(t, x, s, s_fv=None):
    if s_fv is None:
        s_fv = fv(s)
    tag = t[0]
    if tag == "V":
        return s if t[1] == x else t
    if tag == "A":
        return ("A", subst(t[1], x, s, s_fv), subst(t[2], x, s, s_fv))
    y = t[1]
    body = t[2]
    if y == x:
        return t
    if y in s_fv:
        z = fresh()
        body_ren = subst(body, y, ("V", z), {z})
        return ("L", z, subst(body_ren, x, s, s_fv))
    return ("L", y, subst(body, x, s, s_fv))


def alpha_eq(t1, t2, env1=None, env2=None, lvl=0):
    if env1 is None:
        env1 = {}
        env2 = {}
    if t1[0] != t2[0]:
        return False
    tag = t1[0]
    if tag == "V":
        x1, x2 = t1[1], t2[1]
        in1 = x1 in env1
        in2 = x2 in env2
        if in1 != in2:
            return False
        if in1:
            return env1[x1] == env2[x2]
        return x1 == x2
    if tag == "A":
        return alpha_eq(t1[1], t2[1], env1, env2, lvl) and alpha_eq(t1[2], t2[2], env1, env2, lvl)
    n1 = dict(env1)
    n2 = dict(env2)
    n1[t1[1]] = lvl
    n2[t2[1]] = lvl
    return alpha_eq(t1[2], t2[2], n1, n2, lvl + 1)


def is_phi_lin_nf(t):
    tag = t[0]
    if tag == "V":
        return True
    if tag == "L":
        return is_phi_lin_nf(t[2])
    f, a = t[1], t[2]
    if f[0] == "L" and in_phi_lin(a):
        return False
    return is_phi_lin_nf(f) and is_phi_lin_nf(a)


def step_lin(t):
    # One small-step ->_{Phi_lin} reduction (leftmost), or None if in Phi_lin-NF.
    tag = t[0]
    if tag == "V":
        return None
    if tag == "L":
        r = step_lin(t[2])
        return ("L", t[1], r) if r is not None else None
    f, a = t[1], t[2]
    if f[0] == "L" and in_phi_lin(a):
        return subst(f[2], f[1], a)
    r = step_lin(f)
    if r is not None:
        return ("A", r, a)
    r = step_lin(a)
    if r is not None:
        return ("A", f, r)
    return None


def norm_small_step(t, limit=5000):
    cur = t
    steps = 0
    while steps < limit:
        nxt = step_lin(cur)
        if nxt is None:
            return cur, steps
        cur = nxt
        steps += 1
    raise AssertionError(f"Small-step exceeded limit {limit}")


def eval_cbv(t, stats):
    # Exact implementation of Redmond's CBV operational semantics M ||_V N
    # specialized to input-value set Phi_lin (tail-loop avoids Python stack limit).
    cur = t
    while True:
        spine = []
        while cur[0] == "A":
            spine.append(cur[2])
            cur = cur[1]
        spine.reverse()
        stats["steps"] += 1
        if stats["steps"] > 5000000:
            raise AssertionError("CBV step budget exceeded")
        if cur[0] == "V":
            args_nf = [eval_cbv(m, stats) for m in spine]
            res = cur
            for a in args_nf:
                res = ("A", res, a)
            return res
        if cur[0] == "L" and not spine:
            body_nf = eval_cbv(cur[2], stats)
            return ("L", cur[1], body_nf)
        # cur = ("L", x, P) with spine = [Q, M_2, ..., M_m]
        q = spine[0]
        rest = spine[1:]
        q_nf = eval_cbv(q, stats)
        if in_phi_lin(q_nf):
            stats["heads"] += 1
            nxt = subst(cur[2], cur[1], q_nf)
            for m in rest:
                nxt = ("A", nxt, m)
            cur = nxt
            continue
        # (block) rule: q_nf not in Phi_lin
        p_nf = eval_cbv(cur[2], stats)
        res = ("A", ("L", cur[1], p_nf), q_nf)
        for m in rest:
            res = ("A", res, eval_cbv(m, stats))
        return res


def eval_cbv_top(t):
    stats = {"heads": 0, "steps": 0}
    nf = eval_cbv(t, stats)
    if not is_phi_lin_nf(nf):
        raise AssertionError("CBV output not in Phi_lin-NF")
    return nf, stats


# Fresh-renamed builders for closed Phi_lin combinators (avoid variable reuse across copies).
def mk_I():
    x = fresh()
    return lam(x, var(x))


def mk_pair(a, b):
    p = fresh()
    return lam(p, apps(var(p), a, b))


def mk_unpair(vars_list, body):
    # lam t. t (lam v1 ... vk. body)
    t = fresh()
    return lam(t, app(var(t), lams(vars_list, body)))


def mk_tuple(items):
    p = fresh()
    return lam(p, apps(var(p), *items))


def mk_tt():
    x, y = fresh(), fresh()
    return lams([x, y], mk_pair(var(x), var(y)))


def mk_ff():
    x, y = fresh(), fresh()
    return lams([x, y], mk_pair(var(y), var(x)))


def mk_not_B():
    b, x, y = fresh(), fresh(), fresh()
    return lams([b, x, y], apps(var(b), var(y), var(x)))


def mk_erase_B():
    b, u, v = fresh(), fresh(), fresh()
    return lam(b, apps(var(b), mk_I(), mk_I(), lams([u, v], app(var(u), var(v)))))


def mk_copy_B():
    b, u, v = fresh(), fresh(), fresh()
    return lam(
        b,
        app(
            mk_unpair([u, v], mk_pair(var(u), app(mk_not_B(), var(v)))),
            apps(var(b), mk_tt(), mk_ff()),
        ),
    )


def mk_erase_Br(r):
    if r == 0:
        return mk_I()
    if r == 1:
        return mk_erase_B()
    vs = [fresh() for _ in range(r)]
    body = mk_I()
    for v in reversed(vs):
        body = app(app(mk_erase_B(), var(v)), body)
    return mk_unpair(vs, body)


def mk_if_r(r):
    # if_r b t1 t2 -> t1 if b=tt, t2 if b=ff (t1, t2 in Bool^r)
    b, t1, t2, u, v = fresh(), fresh(), fresh(), fresh(), fresh()
    return lams(
        [b, t1, t2],
        app(
            mk_unpair([u, v], app(app(mk_erase_Br(r), var(v)), var(u))),
            apps(var(b), var(t1), var(t2)),
        ),
    )


def mk_bool_tuple(bits):
    if len(bits) == 1:
        return mk_tt() if bits[0] else mk_ff()
    return mk_tuple([mk_tt() if b else mk_ff() for b in bits])


def mk_and_B():
    # and a b = (lam <u, v>. (erase_B v) u) (a b ff) — zero copy_B, strictly in Phi_lin!
    a, b, u, v = fresh(), fresh(), fresh(), fresh()
    return lams(
        [a, b],
        app(
            mk_unpair([u, v], app(app(mk_erase_B(), var(v)), var(u))),
            apps(var(a), var(b), mk_ff()),
        ),
    )


def mk_or_B():
    # or a b = (lam <u, v>. (erase_B v) u) (a tt b) — zero copy_B, strictly in Phi_lin!
    a, b, u, v = fresh(), fresh(), fresh(), fresh()
    return lams(
        [a, b],
        app(
            mk_unpair([u, v], app(app(mk_erase_B(), var(v)), var(u))),
            apps(var(a), mk_tt(), var(b)),
        ),
    )


def mk_xor_B():
    a, b, b1, b2 = fresh(), fresh(), fresh(), fresh()
    return lams(
        [a, b],
        app(
            mk_unpair([b1, b2], apps(mk_if_r(1), var(a), app(mk_not_B(), var(b1)), var(b2))),
            app(mk_copy_B(), var(b)),
        ),
    )


def mk_dup_k(k):
    # Maps a single Bool b to a k-tuple (b, ..., b) in Bool^k (k >= 1).
    if k == 1:
        return mk_I()
    b = fresh()
    u, v = fresh(), fresh()
    # Recursively split: copy b -> (u, v), recurse on v for k-1 copies.
    if k == 2:
        return mk_copy_B()
    vs = [fresh() for _ in range(k - 1)]
    return lam(
        b,
        app(
            mk_unpair(
                [u, v],
                app(
                    mk_unpair(vs, mk_tuple([var(u)] + [var(w) for w in vs])),
                    app(mk_dup_k(k - 1), var(v)),
                ),
            ),
            app(mk_copy_B(), var(b)),
        ),
    )


def mk_compile_bool_fn(k, r, table):
    # Universal compiler: ANY finite function {0,1}^k -> {0,1}^r
    # compiles to a CLOSED term in Phi_lin!
    # table maps k-tuple of ints in {0,1} to r-tuple of ints in {0,1}.
    if k == 0:
        return mk_bool_tuple(table[()])
    b1 = fresh()
    rest_vars = [fresh() for _ in range(k - 1)]
    sub0 = {bits[1:]: val for bits, val in table.items() if bits[0] == 0}
    sub1 = {bits[1:]: val for bits, val in table.items() if bits[0] == 1}
    if k == 1:
        t0 = mk_bool_tuple(sub0[()])
        t1 = mk_bool_tuple(sub1[()])
        return lam(b1, apps(mk_if_r(r), var(b1), t1, t0))
    # Copy each rest_var once into (p_i, q_i)
    p_vars = [fresh() for _ in range(k - 1)]
    q_vars = [fresh() for _ in range(k - 1)]
    fn1 = mk_compile_bool_fn(k - 1, r, sub1)
    fn0 = mk_compile_bool_fn(k - 1, r, sub0)
    core = apps(
        mk_if_r(r),
        var(b1),
        apps(fn1, *[var(p) for p in p_vars]),
        apps(fn0, *[var(q) for q in q_vars]),
    )
    for i in range(k - 2, -1, -1):
        core = app(mk_unpair([p_vars[i], q_vars[i]], core), app(mk_copy_B(), var(rest_vars[i])))
    return lams([b1] + rest_vars, core)


def mk_W_lin(bits):
    # Linear Church string W_lin = lam f x. f a_1 (f a_2 (... (f a_n x)...))
    # with a_i in {ff, tt} subset Phi_lin.
    f, x = fresh(), fresh()
    body = var(x)
    for bit in reversed(bits):
        a = mk_tt() if bit == 1 else mk_ff()
        body = apps(var(f), a, body)
    return lams([f, x], body)


def mk_iter_lin(coeffs, M_term, W_term):
    # coeffs = [a0, a1, ..., ad] representing Horner polynomial
    # P(n) = (((ad)*n + a_{d-1})*n + ...) * n + a0.
    # Zero weakening! Uses erase_B instead of K.
    a0 = coeffs[0]
    y = fresh()
    if len(coeffs) == 1:
        body = var(y)
        for _ in range(a0):
            body = app(M_term, body)
        return lam(y, body)
    a, z = fresh(), fresh()
    sub = mk_iter_lin(coeffs[1:], M_term, W_term)
    step_fn = lams([a, z], app(app(mk_erase_B(), var(a)), app(sub, var(z))))
    body = apps(W_term, step_fn, var(y))
    for _ in range(a0):
        body = app(M_term, body)
    return lam(y, body)


def mk_iter_n(M_term, W_term):
    # Exact n-times iterator: lam y. W_lin (lam a z. (erase_B a) (M z)) y
    a, z, y = fresh(), fresh(), fresh()
    step_fn = lams([a, z], app(app(mk_erase_B(), var(a)), app(M_term, var(z))))
    return lam(y, apps(W_term, step_fn, var(y)))


def mk_compose_iter(it1, it2):
    # lam y. it1 (it2 y)
    y = fresh()
    return lam(y, app(it1, app(it2, var(y))))


def is_tt(nf):
    # Closed normal form of tt = lam x y p. p x y
    return alpha_eq(nf, mk_tt())


def is_ff(nf):
    return alpha_eq(nf, mk_ff())


def is_I(nf):
    return alpha_eq(nf, mk_I())


def verify_phi_lin_axioms():
    # Test Conditions 1, 2, 3, Lemma 2, Theorem 3, and negative controls.
    x, y, z, w = 1, 2, 3, 4
    I_t = lam(x, var(x))
    K_t = lams([x, y], var(x))
    zero_t = lams([x, y, z], var(y))
    one_t = lams([x, y, z], var(z))
    D_t = lam(x, app(var(x), var(x)))
    dup_pair = lam(x, mk_pair(var(x), var(x)))
    assert_true(in_phi_lin(I_t), "I in Phi_lin")
    assert_true(in_phi_lin(mk_tt()), "tt in Phi_lin")
    assert_true(in_phi_lin(mk_ff()), "ff in Phi_lin")
    assert_true(in_phi_lin(mk_erase_B()), "erase_B in Phi_lin")
    assert_true(in_phi_lin(mk_copy_B()), "copy_B in Phi_lin")
    assert_true(in_phi_lin(mk_if_r(1)), "if_1 in Phi_lin")
    assert_true(in_phi_lin(mk_if_r(3)), "if_3 in Phi_lin")
    # Free variables MAY occur multiple times in Phi_lin (pseudo-linear)
    assert_true(in_phi_lin(app(var(x), var(x))), "x x in Phi_lin")
    # Negative controls: weakening / contraction rejected!
    assert_true(not in_phi_lin(K_t), "K rejected")
    assert_true(not in_phi_lin(zero_t), "zero rejected")
    assert_true(not in_phi_lin(one_t), "one rejected")
    assert_true(not in_phi_lin(D_t), "D rejected")
    assert_true(not in_phi_lin(dup_pair), "lam x.<x,x> rejected")
    # Literal p. 292 head-block control: (lam a. a) zero has 0 ->_{Phi_lin} steps!
    blocked = app(lam(w, var(w)), zero_t)
    assert_true(is_phi_lin_nf(blocked) and step_lin(blocked) is None, "zero is head-blocked")
    # Degree of W_lin <= 1 for all lengths 0..4
    for n in range(5):
        W = mk_W_lin([i % 2 for i in range(n)])
        dW = degree_lin(W)
        assert_true(dW <= 1, f"d(W_lin)={dW} <= 1 for n={n}")
    # Condition 2 & Lemma 2 checks
    players = [var(x), app(var(x), var(y)), mk_tt(), mk_ff(), mk_erase_B(), mk_I()]
    terms = [K_t, D_t, lam(x, app(K_t, var(x))), app(D_t, mk_I()), zero_t, mk_tt()]
    for P in terms:
        for Q in players:
            sub = subst(P, y, Q)
            assert_true(degree_lin(sub) == degree_lin(P), "Lemma 2 degree invariance")
            if in_phi_lin(P):
                assert_true(in_phi_lin(sub), "Cond 2 substitution closure")
    # Condition 3 + free-occ preservation + size drop by 2 on player redexes
    t_player = apps(mk_erase_B(), mk_tt())
    assert_true(in_phi_lin(t_player), "player term in Phi_lin")
    cur = t_player
    steps = 0
    while True:
        nxt = step_lin(cur)
        if nxt is None:
            break
        assert_true(in_phi_lin(nxt), "Cond 3 reduction closure")
        assert_true(size(nxt) == size(cur) - 2, "Player redex shrinks size by 2")
        cur = nxt
        steps += 1
    assert_true(is_I(cur) and steps == 7, f"erase_B(tt) -> I in 7 steps (got {steps})")
    # Check opponent redex strictly decreases degree_lin
    opp_term = app(D_t, mk_I())
    d0 = degree_lin(opp_term)
    nxt = step_lin(opp_term)
    assert_true(nxt is not None and degree_lin(nxt) < d0, "Opponent redex drops degree")
    # Open term free-occ preservation: (lam f. f x) (lam z. z x) in Phi_lin
    open_p = app(lam(w, app(var(w), var(x))), lam(z, app(var(z), var(x))))
    assert_true(in_phi_lin(open_p) and free_occ(open_p, x) == 2, "open player term")
    open_nxt = step_lin(open_p)
    assert_true(in_phi_lin(open_nxt) and free_occ(open_nxt, x) == 2, "focc preserved")
    return 1


def verify_boolean_primitives():
    assert_true(in_phi_lin(mk_not_B()), "not_B in Phi_lin")
    assert_true(in_phi_lin(mk_and_B()), "and_B in Phi_lin")
    assert_true(in_phi_lin(mk_or_B()), "or_B in Phi_lin")
    assert_true(in_phi_lin(mk_xor_B()), "xor_B in Phi_lin")
    assert_true(in_phi_lin(mk_dup_k(3)), "dup_3 in Phi_lin")
    # Check erase_B, copy_B, not_B, and_B, or_B, xor_B, if_1, and compile_bool_fn.
    for bval in (0, 1):
        b = mk_tt() if bval else mk_ff()
        nf, _ = eval_cbv_top(app(mk_erase_B(), b))
        assert_true(is_I(nf), "erase_B")
        nf_s, st_s = norm_small_step(app(mk_erase_B(), b))
        assert_true(alpha_eq(nf, nf_s) and st_s == 7, "erase_B CBV == small-step")
        nf_n, _ = eval_cbv_top(app(mk_not_B(), b))
        assert_true(is_ff(nf_n) if bval else is_tt(nf_n), "not_B")
        # copy_B yields pair (b, b)
        u, v = fresh(), fresh()
        nf_c, _ = eval_cbv_top(app(mk_copy_B(), b))
        p1, _ = eval_cbv_top(app(mk_unpair([u, v], app(app(mk_erase_B(), var(v)), var(u))), nf_c))
        u2, v2 = fresh(), fresh()
        p2, _ = eval_cbv_top(app(mk_unpair([u2, v2], app(app(mk_erase_B(), var(u2)), var(v2))), nf_c))
        assert_true((is_tt(p1) if bval else is_ff(p1)) and (is_tt(p2) if bval else is_ff(p2)), "copy_B")
    # Check all 2-input gates
    for a in (0, 1):
        for b in (0, 1):
            ta = mk_tt() if a else mk_ff()
            tb = mk_tt() if b else mk_ff()
            for fn, exp in [
                (mk_and_B(), a & b),
                (mk_or_B(), a | b),
                (mk_xor_B(), a ^ b),
            ]:
                nf, _ = eval_cbv_top(apps(fn, ta, tb))
                assert_true(is_tt(nf) if exp else is_ff(nf), "2-bit gate")
    # Check universal compiler on a 3->2 function (full adder: (sum, carry))
    fa_tbl = {}
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                s = a + b + c
                fa_tbl[(a, b, c)] = (s & 1, 1 if s >= 2 else 0)
    fa = mk_compile_bool_fn(3, 2, fa_tbl)
    assert_true(in_phi_lin(fa), "compiled full adder in Phi_lin")
    for (a, b, c), (es, ec) in fa_tbl.items():
        ta = mk_tt() if a else mk_ff()
        tb = mk_tt() if b else mk_ff()
        tc = mk_tt() if c else mk_ff()
        nf, _ = eval_cbv_top(apps(fa, ta, tb, tc))
        u, v = fresh(), fresh()
        rs, _ = eval_cbv_top(app(mk_unpair([u, v], app(app(mk_erase_B(), var(v)), var(u))), nf))
        u2, v2 = fresh(), fresh()
        rc, _ = eval_cbv_top(app(mk_unpair([u2, v2], app(app(mk_erase_B(), var(u2)), var(v2))), nf))
        assert_true((is_tt(rs) if es else is_ff(rs)) and (is_tt(rc) if ec else is_ff(rc)), "full adder")
    return 1


def verify_iter_horner():
    # Test P(n) = n^2 + 2n + 1 = ((1*n + 2)*n + 1) -> coeffs = [1, 2, 1].
    # Use M = lam t. pair(tt, t) applied to I; count nested pairs!
    def count_pairs(nf):
        k = 0
        cur = nf
        while cur[0] == "L" and cur[2][0] == "A" and cur[2][1][0] == "A":
            k += 1
            cur = cur[2][2]
        return k

    results = []
    for n in (0, 1, 2, 3):
        W = mk_W_lin([i % 2 for i in range(n)])
        t = fresh()
        M = lam(t, mk_pair(mk_tt(), var(t)))
        it = mk_iter_lin([1, 2, 1], M, W)
        assert_true(degree_lin(it) <= 9, f"Horner degree bounded (got {degree_lin(it)})")
        nf_it, _ = eval_cbv_top(it)
        assert_true(in_phi_lin(nf_it), "Iter normal form in Phi_lin")
        nf, _ = eval_cbv_top(app(nf_it, mk_I()))
        exp = n * n + 2 * n + 1
        got = count_pairs(nf)
        assert_true(got == exp, f"Horner P({n}): got {got} != {exp}")
        results.append(got)
    return results


# Concrete 4-state 2-way oblivious sweep TM deciding L = { w in {0,1}^* : w != "" and w[-1] == 1 }.
# States (2 bits): q0=(0,0), q1=(0,1), q_acc=(1,0), q_rej=(1,1).
# Symbols (2 bits): blank=(0,0), zero=(0,1), one=(1,0).
# Directions (2 bits): S=(0,0), R=(0,1), L=(1,0).
# Rules:
#   q0: blank -> (q1, 1, L) [writes 1 and moves LEFT!]; 0/1 -> (q0, sym, R)
#   q1: 1 -> (q_acc, 1, S); 0/blank -> (q_rej, sym, S)
#   q_acc, q_rej: absorbing (q, sym, S).
# Tape layout: [blank, w_1, ..., w_n, blank] (exact length N(n) = n + 2), head starts at cell 1.
# Time bound: P(n) = n + 2; head stays strictly in [0, n + 1] at every step!


def tm_delta_py(q, sym):
    if q == 0:
        if sym == 0:
            return (1, 2, 2)  # (q1, 1, L)
        return (0, sym, 1)    # (q0, sym, R)
    if q == 1:
        if sym == 2:
            return (2, 2, 0)  # (q_acc, 1, S)
        return (3, sym, 0)    # (q_rej, sym, S)
    return (q, sym, 0)


def tm_accept_py(bits):
    n = len(bits)
    P = n + 2
    tape = [0] + [1 if b == 0 else 2 for b in bits] + [0]
    pos = 1
    q = 0
    for _ in range(P):
        assert_true(0 <= pos < len(tape), f"TM head out of bounds: {pos}")
        q, wr, d = tm_delta_py(q, tape[pos])
        tape[pos] = wr
        if d == 1:
            pos += 1
        elif d == 2:
            pos -= 1
    return q == 2


def encode_sym(sym):
    # 0:blank=(0,0), 1:zero=(0,1), 2:one=(1,0)
    return ((sym >> 1) & 1, sym & 1)


def encode_q(q):
    return ((q >> 2) & 1, (q >> 1) & 1, q & 1)


def encode_dir(d):
    return ((d >> 1) & 1, d & 1)


# Compact gate-based builder for linear Boolean circuits over named wire IDs.
# Guarantees every input wire is used EXACTLY ONCE by tracking copy/erase automatically!
# Actually, writing a tiny linear circuit DSL (each gate emits fresh Phi_lin lambdas)
# is 30 lines, crystal clear, and 100x smaller than a 2^9 truth table!
class LinCircuit:
    def __init__(self, input_wires):
        self.inputs = list(input_wires)
        self.vars = {w: fresh() for w in input_wires}
        self.uses = {w: 0 for w in input_wires}
        self.pool = {}  # wire -> list of available fresh var ids
        for w, vid in self.vars.items():
            self.pool[w] = [vid]
        self.bindings = []  # list of (pat_vars, rhs_term)

    def _take(self, w):
        lst = self.pool[w]
        if len(lst) == 1:
            # Copy it so one remains? Track final use explicitly via clone().
            return lst.pop()
        return lst.pop()

    def clone(self, w):
        v = self.pool[w].pop()
        u1, u2 = fresh(), fresh()
        self.bindings.append(([u1, u2], app(mk_copy_B(), var(v))))
        self.pool[w].append(u2)
        return u1

    def take_last(self, w):
        assert_true(len(self.pool[w]) == 1, f"wire {w} has {len(self.pool[w])} copies")
        return self.pool[w].pop()

    def drop(self, w_var, body):
        return app(app(mk_erase_B(), var(w_var)), body)

    def let_b(self, rhs):
        u = fresh()
        self.bindings.append(([u], rhs))
        return u

    def gate(self, fn, *args):
        return self.let_b(apps(fn, *[var(a) for a in args]))

    def finish(self, out_expr, drop_vars):
        for w_name, lst in self.pool.items():
            assert_true(not lst, f"LinCircuit unconsumed wire {w_name}: {lst}")
        cur = out_expr
        for dv in drop_vars:
            cur = app(app(mk_erase_B(), var(dv)), cur)
        for pat, rhs in reversed(self.bindings):
            if len(pat) == 1:
                cur = app(lam(pat[0], cur), rhs)
            else:
                cur = app(mk_unpair(pat, cur), rhs)
        term = lams([self.vars[w] for w in self.inputs], cur)
        assert_true(in_phi_lin(term), "LinCircuit produced non-Phi_lin term")
        return term


def mk_delta_fn():
    # Closed Phi_lin term taking (q0, q1, s0, s1) and returning 6-tuple (q0', q1', ws0, ws1, d0, d1).
    # q0=(0,0), q1=(0,1), q_acc=(1,0), q_rej=(1,1); blank=(0,0), zero=(0,1), one=(1,0); S=(0,0), R=(0,1), L=(1,0).
    # q0' = q0 | is_q1; q1' = t_0_b | (is_q1 & ~s0); ws0 = t_0_b | s0; ws1 = ~t_0_b & s1; d0 = t_0_b; d1 = t_0_nz.
    c2 = LinCircuit(["q0", "q1", "s0", "s1"])
    is_q0 = c2.gate(mk_and_B(), c2.gate(mk_not_B(), c2.clone("q0")), c2.gate(mk_not_B(), c2.clone("q1")))
    is_q1 = c2.gate(mk_and_B(), c2.gate(mk_not_B(), c2.clone("q0")), c2.take_last("q1"))
    is_blank = c2.gate(mk_and_B(), c2.gate(mk_not_B(), c2.clone("s0")), c2.gate(mk_not_B(), c2.clone("s1")))
    c2.pool["_iq0"] = [is_q0]
    c2.pool["_iq1"] = [is_q1]
    c2.pool["_ib"] = [is_blank]
    t_0_b = c2.gate(mk_and_B(), c2.clone("_iq0"), c2.clone("_ib"))
    t_0_nz = c2.gate(mk_and_B(), c2.take_last("_iq0"), c2.gate(mk_not_B(), c2.take_last("_ib")))
    c2.pool["_t0b"] = [t_0_b]
    nq0 = c2.gate(mk_or_B(), c2.take_last("q0"), c2.clone("_iq1"))
    nq1 = c2.gate(
        mk_or_B(),
        c2.clone("_t0b"),
        c2.gate(mk_and_B(), c2.take_last("_iq1"), c2.gate(mk_not_B(), c2.clone("s0"))),
    )
    ws0 = c2.gate(mk_or_B(), c2.clone("_t0b"), c2.take_last("s0"))
    ws1 = c2.gate(mk_and_B(), c2.gate(mk_not_B(), c2.clone("_t0b")), c2.take_last("s1"))
    nd0 = c2.take_last("_t0b")
    nd1 = t_0_nz
    out = mk_tuple([var(nq0), var(nq1), var(ws0), var(ws1), var(nd0), var(nd1)])
    return c2.finish(out, [])


def mk_cell_step_R(delta_term):
    # State = 6-tuple (q0, q1, acted, carryR, moveL, delivL)
    # Cell  = 3-tuple (s0, s1, h)
    # Returns pair (State', Cell')
    c2 = LinCircuit(["q0", "q1", "acted", "carryR", "moveL", "delivL", "s0", "s1", "h"])
    trig = c2.gate(mk_and_B(), c2.clone("h"), c2.gate(mk_not_B(), c2.clone("acted")))
    c2.pool["_trig"] = [trig]
    dq0, dq1, ws0, ws1, d0, d1 = [fresh() for _ in range(6)]
    c2.bindings.append((
        [dq0, dq1, ws0, ws1, d0, d1],
        apps(delta_term, var(c2.clone("q0")), var(c2.clone("q1")), var(c2.clone("s0")), var(c2.clone("s1"))),
    ))
    c2.pool["_d0"] = [d0]
    is_R = c2.gate(mk_and_B(), c2.gate(mk_not_B(), c2.clone("_d0")), d1)
    is_L = c2.take_last("_d0")
    c2.pool["_isR"] = [is_R]
    nq0 = c2.gate(mk_if_r(1), c2.clone("_trig"), dq0, c2.take_last("q0"))
    nq1 = c2.gate(mk_if_r(1), c2.clone("_trig"), dq1, c2.take_last("q1"))
    ns0 = c2.gate(mk_if_r(1), c2.clone("_trig"), ws0, c2.take_last("s0"))
    ns1 = c2.gate(mk_if_r(1), c2.clone("_trig"), ws1, c2.take_last("s1"))
    n_acted = c2.gate(mk_or_B(), c2.take_last("acted"), c2.clone("_trig"))
    n_carryR = c2.gate(mk_and_B(), c2.clone("_trig"), c2.clone("_isR"))
    n_moveL = c2.gate(mk_if_r(1), c2.clone("_trig"), is_L, c2.take_last("moveL"))
    n_delivL = c2.take_last("delivL")
    nh = c2.gate(
        mk_if_r(1),
        c2.take_last("_trig"),
        c2.gate(mk_not_B(), c2.take_last("_isR")),
        c2.gate(mk_or_B(), c2.take_last("h"), c2.take_last("carryR")),
    )
    out = mk_pair(
        mk_tuple([var(nq0), var(nq1), var(n_acted), var(n_carryR), var(n_moveL), var(n_delivL)]),
        mk_tuple([var(ns0), var(ns1), var(nh)]),
    )
    return c2.finish(out, [])


def mk_cell_step_L():
    # State = 6-tuple (q0, q1, acted, carryR, moveL, delivL); Cell = (s0, s1, h)
    c = LinCircuit(["q0", "q1", "acted", "carryR", "moveL", "delivL", "s0", "s1", "h"])
    fire = c.gate(mk_and_B(), c.clone("h"), c.clone("moveL"))
    c.pool["_fire"] = [fire]
    n_moveL = c.gate(mk_and_B(), c.take_last("moveL"), c.gate(mk_not_B(), c.clone("_fire")))
    n_delivL = c.gate(mk_if_r(1), c.clone("_fire"), c.let_b(mk_tt()), c.let_b(mk_ff()))
    nh = c.gate(
        mk_if_r(1),
        c.take_last("_fire"),
        c.let_b(mk_ff()),
        c.gate(mk_or_B(), c.take_last("h"), c.take_last("delivL")),
    )
    out = mk_pair(
        mk_tuple([
            var(c.take_last("q0")),
            var(c.take_last("q1")),
            var(c.take_last("acted")),
            var(c.take_last("carryR")),
            var(n_moveL),
            var(n_delivL),
        ]),
        mk_tuple([var(c.take_last("s0")), var(c.take_last("s1")), var(nh)]),
    )
    return c.finish(out, [])


def mk_reset_state():
    # Clears (acted, carryR, moveL, delivL) -> (0, 0, 0, 0), keeps (q0, q1).
    vs = [fresh() for _ in range(6)]
    body = mk_tuple([var(vs[0]), var(vs[1]), mk_ff(), mk_ff(), mk_ff(), mk_ff()])
    for i in (2, 3, 4, 5):
        body = app(app(mk_erase_B(), var(vs[i])), body)
    return mk_unpair(vs, body)


def mk_step_R_cfg(cell_step_R):
    cfg = fresh()
    s, l, r = fresh(), fresh(), fresh()
    cell, r2 = fresh(), fresh()
    s_new, cell_new = fresh(), fresh()
    sv = [fresh() for _ in range(6)]
    cv = [fresh() for _ in range(3)]
    body = app(
        mk_unpair(
            [s_new, cell_new],
            mk_tuple([var(s_new), mk_pair(var(cell_new), var(l)), var(r2)]),
        ),
        app(
            mk_unpair(sv, app(mk_unpair(cv, apps(cell_step_R, *[var(x) for x in sv + cv])), var(cell))),
            var(s),
        ),
    )
    inner = app(mk_unpair([cell, r2], body), var(r))
    return lam(cfg, app(mk_unpair([s, l, r], inner), var(cfg)))


def mk_step_L_cfg(cell_step_L):
    cfg = fresh()
    s, l, r = fresh(), fresh(), fresh()
    cell, l2 = fresh(), fresh()
    s_new, cell_new = fresh(), fresh()
    sv = [fresh() for _ in range(6)]
    cv = [fresh() for _ in range(3)]
    body = app(
        mk_unpair(
            [s_new, cell_new],
            mk_tuple([var(s_new), var(l2), mk_pair(var(cell_new), var(r))]),
        ),
        app(
            mk_unpair(sv, app(mk_unpair(cv, apps(cell_step_L, *[var(x) for x in sv + cv])), var(cell))),
            var(s),
        ),
    )
    inner = app(mk_unpair([cell, l2], body), var(l))
    return lam(cfg, app(mk_unpair([s, l, r], inner), var(cfg)))


def mk_push_blank():
    r = fresh()
    return lam(r, mk_pair(mk_tuple([mk_ff(), mk_ff(), mk_ff()]), var(r)))


def mk_pop_erase_cell():
    r, cell, r2 = fresh(), fresh(), fresh()
    return lam(
        r,
        app(
            mk_unpair([cell, r2], app(app(mk_erase_Br(3), var(cell)), var(r2))),
            var(r),
        ),
    )


def mk_set_head_top():
    r, cell, r2, s0, s1, h = fresh(), fresh(), fresh(), fresh(), fresh(), fresh()
    return lam(
        r,
        app(
            mk_unpair(
                [cell, r2],
                app(
                    mk_unpair(
                        [s0, s1, h],
                        mk_pair(mk_tuple([var(s0), var(s1), app(app(mk_erase_B(), var(h)), mk_tt())]), var(r2)),
                    ),
                    var(cell),
                ),
            ),
            var(r),
        ),
    )


def mk_write_bits(W_term):
    # W_lin (lam a r. ((0, a, 0), r)) R   (0 -> (0,1)=zero, 1 -> (1,0)=one!)
    r, a, rr, a1, a2 = fresh(), fresh(), fresh(), fresh(), fresh()
    step_w = lams(
        [a, rr],
        app(
            mk_unpair(
                [a1, a2],
                mk_pair(mk_tuple([var(a1), app(mk_not_B(), var(a2)), mk_ff()]), var(rr)),
            ),
            app(mk_copy_B(), var(a)),
        ),
    )
    return lam(r, apps(W_term, step_w, var(r)))


def mk_accept_from_state():
    # q_acc = (1, 0) -> returns tt iff q == (1, 0), erases flags (2..5).
    c = LinCircuit(["q0", "q1", "acted", "carryR", "moveL", "delivL"])
    ans = c.gate(mk_and_B(), c.take_last("q0"), c.gate(mk_not_B(), c.take_last("q1")))
    out = c.finish(
        var(ans),
        [c.take_last("acted"), c.take_last("carryR"), c.take_last("moveL"), c.take_last("delivL")],
    )
    t = fresh()
    vs = [fresh() for _ in range(6)]
    return lam(t, app(mk_unpair(vs, apps(out, *[var(x) for x in vs])), var(t)))


def mk_tm_context_applied(bits):
    # Builds C[W_lin] for the concrete 4-state 2-way TM (P(n) = n + 2, N(n) = n + 2).
    # EVERY helper (swR, swL, popN, sweep, run, finish) evaluates inside lambda_{Phi_lin}!
    W = mk_W_lin(bits)
    delta = mk_delta_fn()
    cstepR = mk_cell_step_R(delta)
    cstepL = mk_cell_step_L()
    stepR = mk_step_R_cfg(cstepR)
    stepL = mk_step_L_cfg(cstepL)
    reset = mk_reset_state()
    push_b = mk_push_blank()
    pop_e = mk_pop_erase_cell()
    set_hd = mk_set_head_top()
    acc_fn = mk_accept_from_state()

    for name, term in [
        ("delta", delta), ("cstepR", cstepR), ("cstepL", cstepL),
        ("stepR", stepR), ("stepL", stepL), ("reset", reset),
        ("push_b", push_b), ("pop_e", pop_e), ("set_hd", set_hd),
        ("acc_fn", acc_fn),
    ]:
        assert_true(in_phi_lin(term), f"{name} in Phi_lin")

    # Tape = [blank, w_1, ..., w_n, blank] (length N(n) = n + 2); head starts at cell 1.
    swR = mk_iter_lin([2, 1], stepR, W)
    swL = mk_iter_lin([2, 1], stepL, W)
    popN = mk_iter_lin([2, 1], pop_e, W)

    v_swR, v_swL, v_pop, v_sw = fresh(), fresh(), fresh(), fresh()
    cfg_v, s_v, l_v, r_v = fresh(), fresh(), fresh(), fresh()
    init_state = mk_tuple([mk_ff(), mk_ff(), mk_ff(), mk_ff(), mk_ff(), mk_ff()])
    init_R = app(push_b, app(set_hd, app(mk_write_bits(W), app(push_b, mk_I()))))
    init_cfg = mk_tuple([init_state, mk_I(), init_R])
    sweep_body = app(
        mk_unpair([s_v, l_v, r_v], mk_tuple([app(reset, var(s_v)), var(l_v), var(r_v)])),
        app(var(v_swL), app(var(v_swR), var(cfg_v))),
    )
    sweep_lam = lam(cfg_v, sweep_body)
    fs, fl, fr = fresh(), fresh(), fresh()
    finish_body = mk_unpair(
        [fs, fl, fr],
        apps(app(var(fl), app(var(v_pop), var(fr))), app(acc_fn, var(fs))),
    )
    return apps(
        lams([v_swR, v_swL, v_pop],
             app(lam(v_sw, app(finish_body, app(mk_iter_lin([2, 1], var(v_sw), W), init_cfg))), sweep_lam)),
        swR,
        swL,
        popN,
    )


def assert_true(cond, msg):
    if not cond:
        raise AssertionError(msg)


def verify_tm_end_to_end():
    cases = [
        [],
        [0],
        [1],
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1],
        [0, 0, 1],
        [0, 1, 0],
        [1, 0, 1],
    ]
    # Check degree_lin is bounded and independent of |w| (constant across n=0..3).
    degs = []
    sizes = []
    outcomes = []
    total_heads = 0
    for bits in cases:
        exp = tm_accept_py(bits)
        # Double-check TM spec equals (n >= 1 and bits[0] == 0 and bits[-1] == 1)
        spec = (len(bits) >= 1 and bits[-1] == 1)
        assert_true(exp == spec, f"TM ref mismatch on {bits}")
        term = mk_tm_context_applied(bits)
        degs.append(degree_lin(term))
        sizes.append(size(term))
        nf, stats = eval_cbv_top(term)
        total_heads += stats["heads"]
        if exp:
            assert_true(is_tt(nf), f"Expected tt on {bits}, got non-tt")
        else:
            assert_true(is_ff(nf), f"Expected ff on {bits}, got non-ff")
        outcomes.append(1 if exp else 0)
    # Degree is 0 for W_lin at len==1 (so lower), and identical constant for all len != 1!
    assert_true(degs[0] == degs[3] == degs[7], f"Degree varied for n!=1: {degs}")
    assert_true(degs[1] <= degs[0], f"Expected n=1 deg <= n!=1 deg: {degs}")
    # Check linear size growth: s(n+1) - s(n) is constant (all W_lin occurrences add a constant per bit).
    # Verify exact delta for lengths 0, 1, 2, 3 (indices 0, 1, 3, 7).
    s0, s1, s2, s3 = sizes[0], sizes[1], sizes[3], sizes[7]
    assert_true(s1 - s0 == s2 - s1 == s3 - s2, f"Non-linear size growth: {(s0, s1, s2, s3)}")
    return len(cases), max(degs), (s0, s1, s2, s3), total_heads, outcomes


def main():
    signal.alarm(30)
    ast_nodes = _ast_self_audit()
    verify_phi_lin_axioms()
    verify_boolean_primitives()
    horner = verify_iter_horner()
    tm_n, tm_deg, tm_sizes, tm_heads, tm_out = verify_tm_end_to_end()
    print(
        f"ALL_CHECKS_PASSED ast_nodes={ast_nodes} "
        f"horner={horner} tm_cases={tm_n} tm_deg={tm_deg} "
        f"tm_sizes={tm_sizes} tm_heads={tm_heads} tm_out={tm_out}"
    )


if __name__ == "__main__":
    main()
