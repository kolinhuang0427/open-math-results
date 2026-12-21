"""Exact-arithmetic verification for mueller-1108.0556-maximality.

Verifies computational checks for Conjecture 7.2 (Maximality Conjecture, p. 33)
of Fritz Mueller, arXiv:1108.0556v3 / LMCS 8(4:7):1-39, 2012:
  1. Theorem A (verbatim partial pre: no rule for pre 0):
     - M_0 = pre 0 gets stuck (evaluates to None = bot), strictly below 0.
     - M_1 = pre and N_1 = lam x. if x then 0 else pre x satisfy f <= g
       (uncurried stable order) and f != g across all pairs in {bot, 0..5}.
  2. Theorem B (Lemma 1(3) pre-safety of 0-completed case_k macro):
     - For k = 0..5 and every v = 0..8, comp(case_k v N_0..N_k) reduces to
       N_v (if v <= k) or 0 (if v > k) under partial pre (no pre 0 encountered).
  3. Concrete higher-order grade-2 game-term test of Lemma 1(3)-(4):
     - Game term A of type (iota -> iota) -> iota with bot branches;
       comp(A) replaces bot by Z^tau and case_k by 0-completed macro;
       for pre-free Y,bot-free M : ((iota -> iota) -> iota) -> iota,
       M(comp(A)) reduces to a numeral under partial pre, and A <= comp(A)
       on tested finite functions.

Uses pure integer arithmetic (zero floats, zero '/' or '//').
"""


# Term AST tuples:
#   ("bot",)
#   ("num", int)
#   ("var", str)
#   ("lam", str, body)
#   ("app", fn, arg)
#   ("suc",)
#   ("pre",)
#   ("if",)  (curried: app(app(app(("if",), cond), t_br), e_br))


def subst(term, var, val):
    tag = term[0]
    if tag in ("bot", "num", "suc", "pre", "if"):
        return term
    if tag == "var":
        return val if term[1] == var else term
    if tag == "lam":
        if term[1] == var:
            return term
        return ("lam", term[1], subst(term[2], var, val))
    if tag == "app":
        return ("app", subst(term[1], var, val), subst(term[2], var, val))
    raise AssertionError(f"unknown tag: {tag}")


def eval_cbn(term, total_pre=False, fuel=5000):
    """Exact call-by-name evaluator to numeral (int) or None (bot/stuck)."""
    steps = 0

    def whnf(t):
        nonlocal steps
        while True:
            steps += 1
            if steps > fuel:
                return ("bot",)
            tag = t[0]
            if tag in ("bot", "num", "lam", "suc", "pre", "if"):
                return t
            if tag == "app":
                fn = whnf(t[1])
                arg = t[2]
                ft = fn[0]
                if ft == "bot":
                    return ("bot",)
                if ft == "lam":
                    t = subst(fn[2], fn[1], arg)
                    continue
                if ft == "suc":
                    v = whnf(arg)
                    return ("num", v[1] + 1) if v[0] == "num" else ("bot",)
                if ft == "pre":
                    v = whnf(arg)
                    if v[0] != "num":
                        return ("bot",)
                    if v[1] >= 1:
                        return ("num", v[1] - 1)
                    if total_pre:
                        return ("num", 0)
                    return ("bot",)
                if ft == "app":
                    # Partial application of "if": if c, or if c e1
                    fn2 = fn[1]
                    if fn2[0] == "app" and fn2[1][0] == "if":
                        c = whnf(fn2[2])
                        if c[0] != "num":
                            return ("bot",)
                        t = fn[2] if c[1] == 0 else arg
                        continue
                # Store partial application of "if" as thunk tuple
                if ft == "if":
                    return ("app", ("if",), arg)
                return ("app", fn, arg)
            raise AssertionError(f"cannot eval: {t}")

    res = whnf(term)
    return res[1] if res[0] == "num" else None


def app(*terms):
    res = terms[0]
    for a in terms[1:]:
        res = ("app", res, a)
    return res


def lam(var, body):
    return ("lam", var, body)


def pre_pow(r, expr):
    res = expr
    for _ in range(r):
        res = app(("pre",), res)
    return res


def raw_case(k, expr, branches):
    """Literal macro expansion of case_k expr b_0 ... b_k (fallback bot)."""
    assert len(branches) == k + 1
    res = ("bot",)
    for r in range(k, -1, -1):
        res = app(("if",), pre_pow(r, expr), branches[r], res)
    return res


def comp_case(k, expr, branches):
    """0-completed macro expansion of case_k expr b_0 ... b_k."""
    assert len(branches) == k + 1
    res = ("num", 0)
    for r in range(k, -1, -1):
        res = app(("if",), pre_pow(r, expr), branches[r], res)
    return res


def ext_le(a, b):
    """Extensional order on flat domain N_bot (None = bot)."""
    return a is None or a == b


def ext_glb(a, b):
    """Extensional glb on flat domain N_bot."""
    return a if a == b else None


def verify_theorem_a():
    # M_0 = pre 0
    m0 = app(("pre",), ("num", 0))
    assert eval_cbn(m0, total_pre=False) is None
    assert eval_cbn(("num", 0), total_pre=False) == 0
    # Under total_pre, pre 0 -> 0
    assert eval_cbn(m0, total_pre=True) == 0

    # M_1 = pre, N_1 = lam x. if x then 0 else pre x
    m1 = ("pre",)
    n1 = lam("x", app(("if",), ("var", "x"), ("num", 0), app(("pre",), ("var", "x"))))
    dom = [None, 0, 1, 2, 3, 4, 5]
    val_f = {}
    val_g = {}
    for x in dom:
        arg = ("bot",) if x is None else ("num", x)
        val_f[x] = eval_cbn(app(m1, arg), total_pre=False)
        val_g[x] = eval_cbn(app(n1, arg), total_pre=False)
    assert val_f[None] is None and val_f[0] is None and val_f[1] == 0 and val_f[5] == 4
    assert val_g[None] is None and val_g[0] == 0 and val_g[1] == 0 and val_g[5] == 4
    # Verify Definition 3.10 / Proposition 3.11: for all x <= y, f(x) = f(y) /\ g(x)
    for x in dom:
        for y in dom:
            if ext_le(x, y):
                assert val_f[x] == ext_glb(val_f[y], val_g[x])
    assert val_f[0] != val_g[0]


    # Verify mutual interdefinability: N_1 under partial pre matches pre under total pre
    for x in dom:
        arg = ("bot",) if x is None else ("num", x)
        assert val_g[x] == eval_cbn(app(m1, arg), total_pre=True)


def verify_case_comp_presafe():
    for k in range(6):
        branches = [("num", 10 + r) for r in range(k + 1)]
        for v in range(9):
            term = comp_case(k, ("num", v), branches)
            got = eval_cbn(term, total_pre=False)
            expected = 10 + v if v <= k else 0
            assert got == expected, f"k={k}, v={v}: got {got}, expected {expected}"


def verify_higher_order_example():
    # A : (iota -> iota) -> iota = lam f. case_2 (f 0) (case_2 (f 1) 0 bot 2) bot bot
    # Note: raw_case uses literal bot fallback; comp(A) replaces bot by 0 and uses comp_case.
    inner_a = raw_case(2, app(("var", "f"), ("num", 1)), [("num", 0), ("bot",), ("num", 2)])
    a_term = lam("f", raw_case(2, app(("var", "f"), ("num", 0)), [inner_a, ("bot",), ("bot",)]))
    inner_b = comp_case(2, app(("var", "f"), ("num", 1)), [("num", 0), ("num", 0), ("num", 2)])
    b_term = lam("f", comp_case(2, app(("var", "f"), ("num", 0)), [inner_b, ("num", 0), ("num", 0)]))

    # M : ((iota -> iota) -> iota) -> iota (Y, bot, pre-free)
    # M = lam g. if (g (lam x. if x then 0 else suc 0)) then 2 else 1
    arg_fn = lam("x", app(("if",), ("var", "x"), ("num", 0), app(("suc",), ("num", 0))))
    m_term = lam("g", app(("if",), app(("var", "g"), arg_fn), ("num", 2), ("num", 1)))

    # A fed to M diverges (bot); comp(A) fed to M converges to 2 (under partial pre!)
    assert eval_cbn(app(m_term, a_term), total_pre=False) is None
    assert eval_cbn(app(m_term, b_term), total_pre=False) == 2

    # Check A(h) <= B(h) on all partial functions h : {0, 1} -> {bot, 0, 1, 2}
    vals = [None, 0, 1, 2]
    fns = []
    for v0 in vals:
        for v1 in vals:
            b0 = ("bot",) if v0 is None else ("num", v0)
            b1 = ("bot",) if v1 is None else ("num", v1)
            fn = lam("x", app(("if",), ("var", "x"), b0, b1))
            fns.append(((v0, v1), fn))
    eval_a = {k: eval_cbn(app(a_term, fn), total_pre=False) for k, fn in fns}
    eval_b = {k: eval_cbn(app(b_term, fn), total_pre=False) for k, fn in fns}
    for k1, _ in fns:
        for k2, _ in fns:
            if ext_le(k1[0], k2[0]) and ext_le(k1[1], k2[1]):
                assert eval_a[k1] == ext_glb(eval_a[k2], eval_b[k1])


def main():
    verify_theorem_a()
    verify_case_comp_presafe()
    verify_higher_order_example()
    print("PASS")


if __name__ == "__main__":
    main()
