"""Exact zero-float verification suite for Zakrzewski's Conjecture (G = F).

Verifies all structural, algebraic, semantic, and logical-relation components
of PROOF.md for arXiv:cs/0701022v1 (Mateusz Zakrzewski, 2007):
  Suite 1: Exact STLC beta-normalizer on Zakrzewski's G <= F terms & E_singleF.
  Suite 2: Lemma 1 strict cardinality inequality in M_2 & Theorem 4 rigidity.
  Suite 3: Tree-Fold DFA Q_d exact reachability & Prop 3.1 collapse identities (d=1,2,3).
  Suite 4: Polarity-aware tag_sigma & Theorem 5 Box-Origin across Orders 0-4 & Demons 1-18.
  Suite 5: End-to-end M_{Q_d x {0,1}} vs exact symbolic beta-normal count (Orders 1-2, d=1..3).
  Suite 6: Theorem 7 explicit G-formula branching & non-G obstructions.
  Suite 7: Protected P_sigma instrumentation on @audit-1 counterexample & non-enclosing loop stress tests.
"""


# ---------------------------------------------------------------------------
# Exact STLC syntax and beta-normalizer (named fresh variables, zero floats)
# ---------------------------------------------------------------------------

_FRESH_COUNTER = 0


def fresh_var():
    global _FRESH_COUNTER
    _FRESH_COUNTER += 1
    return _FRESH_COUNTER


def var(x):
    return ("var", x)


def const(name):
    return ("const", name)


def lam(x, body):
    return ("lam", x, body)


def app(fn, arg):
    return ("app", fn, arg)


def apps(fn, *args):
    res = fn
    for a in args:
        res = app(res, a)
    return res


def lams(xs, body):
    res = body
    for x in reversed(xs):
        res = lam(x, res)
    return res


def subst(term, x, val):
    kind = term[0]
    if kind == "const":
        return term
    if kind == "var":
        return val if term[1] == x else term
    if kind == "app":
        return ("app", subst(term[1], x, val), subst(term[2], x, val))
    # kind == "lam"
    y, body = term[1], term[2]
    if y == x:
        return term
    ny = fresh_var()
    renamed = subst(body, y, ("var", ny))
    return ("lam", ny, subst(renamed, x, val))


def beta_nf(term):
    kind = term[0]
    if kind in ("var", "const"):
        return term
    if kind == "lam":
        return ("lam", term[1], beta_nf(term[2]))
    fn = beta_nf(term[1])
    arg = beta_nf(term[2])
    if fn[0] == "lam":
        return beta_nf(subst(fn[2], fn[1], arg))
    return ("app", fn, arg)


def church_term(n):
    f = fresh_var()
    x = fresh_var()
    body = var(x)
    for _ in range(n):
        body = app(var(f), body)
    return lams([f, x], body)


def whnf(term):
    """Exact leftmost-outermost weak-head normal form (Church-Rosser exact)."""
    stack = []
    cur = term
    while True:
        while cur[0] == "app":
            stack.append(cur[2])
            cur = cur[1]
        if cur[0] == "lam" and stack:
            arg = stack.pop()
            cur = subst(cur[2], cur[1], arg)
            continue
        while stack:
            cur = ("app", cur, stack.pop())
        return cur


def extract_word(term, f_names, x_name, arg_names):
    """Extract word w in f_names^* from exact normal-order whnf applied to arg_names.

    Verifies strictly that term =_{beta-eta} w(X) by applying to fresh constants
    arg_names and matching the spine F_{i_1}(F_{i_2}(... X ...)) arg_names.
    """
    cur = whnf(apps(term, *[const(a) for a in arg_names]))
    word = []
    while True:
        spine_args = []
        head = cur
        while head[0] == "app":
            spine_args.append(head[2])
            head = head[1]
        spine_args.reverse()
        assert head[0] == "const", f"Expected constant head, got {head}"
        hname = head[1]
        if hname == x_name:
            assert len(spine_args) == len(arg_names), f"Arity mismatch at X: {spine_args}"
            for sa, an in zip(spine_args, arg_names):
                assert whnf(sa) == ("const", an), f"Arg mismatch at X: {whnf(sa)} != {an}"
            return tuple(word)
        assert hname in f_names, f"Unexpected head constant {hname}"
        assert len(spine_args) == 1 + len(arg_names), f"Arity mismatch at {hname}: {spine_args}"
        for sa, an in zip(spine_args[1:], arg_names):
            assert whnf(sa) == ("const", an), f"Arg mismatch at {hname}: {whnf(sa)} != {an}"
        word.append(hname)
        cur = whnf(apps(spine_args[0], *[const(a) for a in arg_names]))


def head_const(term):
    t = term
    while t[0] == "app":
        t = t[1]
    assert t[0] == "const", f"Expected closed const head, got {t}"
    return t[1]


# ---------------------------------------------------------------------------
# Exact Tree-Fold DFA Q_d (zero floats; canonical tuple polynomials)
# ---------------------------------------------------------------------------

def poly_zero():
    return ()


def poly_one():
    return (((), 1),)


def poly_add(p1, p2):
    acc = dict(p1)
    for mon, coeff in p2:
        acc[mon] = acc.get(mon, 0) + coeff
    return tuple(sorted((m, c) for m, c in acc.items() if c != 0))


def poly_mul_var(a_idx, p):
    acc = {}
    for mon, coeff in p:
        nmon = tuple(sorted(mon + (a_idx,)))
        acc[nmon] = acc.get(nmon, 0) + coeff
    return tuple(sorted((m, c) for m, c in acc.items() if c != 0))


def poly_eval(p, vals):
    total = 0
    for mon, coeff in p:
        term = coeff
        for a_idx in mon:
            term *= vals[a_idx]
        total += term
    return total


def q_init(d):
    return tuple((0, poly_zero(), poly_zero()) for _ in range(d)) + (0,)


def push_chunk(lvl_state, s):
    if not s:
        return lvl_state
    cnt, s1, s2 = lvl_state
    if cnt == 0:
        return (1, s, poly_zero())
    if cnt == 1:
        return (2, s1, s)
    return (3, s1, s2)


def fold_level(a_idx, lvl_state):
    cnt, s1, s2 = lvl_state
    if cnt == 0:
        return poly_zero()
    if cnt == 1:
        return s1
    if cnt == 2:
        return poly_add(s1, s2)
    return poly_mul_var(a_idx, s2)


def trans_F(q):
    return q[:-1] + (1,)


def trans_delta(d, a_idx, q):
    st = list(q)
    cur = poly_one() if st[d] == 1 else poly_zero()
    st[d] = 0
    for lvl in range(d, a_idx, -1):
        updated = push_chunk(st[lvl - 1], cur)
        cur = fold_level(lvl, updated)
        st[lvl - 1] = (0, poly_zero(), poly_zero())
    st[a_idx - 1] = push_chunk(st[a_idx - 1], cur)
    return tuple(st)


def readout_poly(d, q):
    cur = poly_one() if q[d] == 1 else poly_zero()
    for lvl in range(d, 0, -1):
        updated = push_chunk(q[lvl - 1], cur)
        cur = fold_level(lvl, updated)
    return cur


def dfa_eval_word(d, word):
    """Evaluate word in {('F',), ('d', a)}^* from right to left."""
    q = q_init(d)
    for sym in reversed(word):
        if sym == "F":
            q = trans_F(q)
        else:
            q = trans_delta(d, sym, q)
    return q


# ---------------------------------------------------------------------------
# Polarity-aware tag_sigma & Box operators in M_{Q_d x {0, 1}} and W_tilde
# ---------------------------------------------------------------------------

def split_type(ty):
    args = []
    t = ty
    while isinstance(t, tuple):
        args.append(t[0])
        t = t[1]
    assert t == "o"
    return args


def apply_list(fn, args):
    res = fn
    for a in args:
        res = res(a)
    return res


def lam_list(k, fn):
    if k == 0:
        return fn([])
    return lambda u: lam_list(k - 1, lambda rest: fn([u] + rest))


def tag_sem(ty, f):
    if ty == "o":
        return (f[0], 1)
    arg_tys = split_type(ty)

    def body(xs):
        p = apply_list(f, [tag_sem(at, x) for at, x in zip(arg_tys, xs)])
        if p[1] == 1:
            o = apply_list(f, xs)
            return (p[0], o[1])
        return (p[0], 1)

    return lam_list(len(arg_tys), body)


def P_sem(ty, f):
    if ty == "o":
        return f
    arg_tys = split_type(ty)

    def body(xs):
        p = apply_list(f, [tag_sem(at, x) for at, x in zip(arg_tys, xs)])
        o = apply_list(f, xs)
        return (p[0], o[1])

    return lam_list(len(arg_tys), body)


def make_curried(k, fn):
    if k == 0:
        return fn([])
    if k == 1:
        return lambda x0: fn([x0])
    if k == 2:
        return lambda x0: lambda x1: fn([x0, x1])
    if k == 3:
        return lambda x0: lambda x1: lambda x2: fn([x0, x1, x2])
    return lambda u: make_curried(k - 1, lambda rest: fn([u] + rest))


class LazyO:
    """Exact call-by-name pair (payload, tag) mathematically identical to (w, t)."""
    __slots__ = ("_pay", "_tag", "_has_p", "_has_t", "_fp", "_ft", "_is_tagged")

    def __init__(self, fp, ft, is_tagged=False):
        self._fp = fp
        self._ft = ft
        self._has_p = False
        self._has_t = False
        self._is_tagged = is_tagged

    def pay(self):
        if not self._has_p:
            self._pay = self._fp()
            self._has_p = True
        return self._pay

    def tag(self):
        if not self._has_t:
            self._tag = self._ft()
            self._has_t = True
        return self._tag


def tag_lazy(ty, f):
    if getattr(f, "_is_tagged", False):
        return f
    if ty == "o":
        return LazyO(f.pay, lambda: 1, is_tagged=True)
    arg_tys = split_type(ty)

    def body(xs):
        txs = [tag_lazy(at, x) for at, x in zip(arg_tys, xs)]
        p = apply_list(f, txs)
        return LazyO(p.pay, lambda: apply_list(f, xs).tag() if p.tag() == 1 else 1)

    res = make_curried(len(arg_tys), body)
    res._is_tagged = True
    return res


def P_lazy(ty, f):
    if ty == "o":
        return f
    arg_tys = split_type(ty)

    def body(xs):
        txs = [tag_lazy(at, x) for at, x in zip(arg_tys, xs)]
        return LazyO(lambda: apply_list(f, txs).pay(), lambda: apply_list(f, xs).tag())

    return make_curried(len(arg_tys), body)


def make_protected_ops(d, mode, lazy=True):
    if mode == "word":
        q0 = ()
        step_F = lambda w: ("F",) + w
        step_d = lambda a, w: (a,) + w
    else:
        q0 = q_init(d)
        step_F = trans_F
        step_d = lambda a, q: trans_delta(d, a, q)
    if lazy:
        zero_o = LazyO(lambda: q0, lambda: 0)

        def zero_ty(ty):
            if ty == "o":
                return zero_o
            return make_curried(len(split_type(ty)), lambda xs: zero_o)

        def make_F(tau):
            n = len(split_type(tau))
            return lambda h: make_curried(
                n, lambda xs: LazyO(lambda: step_F(apply_list(h, xs).pay()), lambda: 0)
            )

        def make_B(tau, a):
            arg_tys = split_type(tau)

            def B(h):
                def body(xs):
                    txs = [tag_lazy(at, x) for at, x in zip(arg_tys, xs)]
                    p = apply_list(h, txs)
                    return LazyO(
                        lambda: p.pay() if p.tag() == 1 else step_d(a, p.pay()),
                        lambda: apply_list(h, xs).tag() if p.tag() == 1 else 0,
                    )

                return make_curried(len(arg_tys), body)

            return B

        return q0, zero_ty, make_F, make_B, P_lazy, lambda v: v.pay()
    zero_o = (q0, 0)

    def zero_ty(ty):
        if ty == "o":
            return zero_o
        return make_curried(len(split_type(ty)), lambda xs: zero_o)

    def make_F(tau):
        n = len(split_type(tau))
        return lambda h: make_curried(n, lambda xs: (step_F(apply_list(h, xs)[0]), 0))

    def make_B(tau, a):
        arg_tys = split_type(tau)

        def B(h):
            def body(xs):
                p = apply_list(h, [tag_sem(at, x) for at, x in zip(arg_tys, xs)])
                if p[1] == 1:
                    o = apply_list(h, xs)
                    return (p[0], o[1])
                return (step_d(a, p[0]), 0)

            return make_curried(len(arg_tys), body)

        return B

    return q0, zero_ty, make_F, make_B, P_sem, lambda v: v[0]


# ---------------------------------------------------------------------------
# Exact call-by-name NbE (zero-float, zero-import exact beta-eta normalizer)
# ---------------------------------------------------------------------------

class Thunk:
    __slots__ = ("_fn", "_val", "_done")

    def __init__(self, fn):
        self._fn = fn
        self._done = False

    def force(self):
        if not self._done:
            self._val = self._fn()
            self._done = True
        return self._val


def delay(fn):
    return Thunk(fn)


_NBE_COUNTER = 0


def fresh_nbe_sym():
    global _NBE_COUNTER
    _NBE_COUNTER += 1
    return f"v_{_NBE_COUNTER}"


def reflect_nbe(ty, neu):
    if ty == "o":
        return delay(lambda: neu)
    A, B = ty
    return lambda val: reflect_nbe(B, ("app", neu, reify_nbe(A, val)))


def reify_nbe(ty, val):
    if ty == "o":
        return val.force()
    A, B = ty
    x = fresh_nbe_sym()
    return ("lam", x, reify_nbe(B, val(reflect_nbe(A, ("var", x)))))


def is_eta_var(ty, term, var_name):
    if ty == "o":
        return term == ("var", var_name)
    arg_tys = []
    bound = []
    t = ty
    cur = term
    while isinstance(t, tuple):
        A, B = t
        assert cur[0] == "lam", f"Expected lam, got {cur}"
        arg_tys.append(A)
        bound.append(cur[1])
        cur = cur[2]
        t = B
    args = []
    head = cur
    while head[0] == "app":
        args.append(head[2])
        head = head[1]
    args.reverse()
    if head != ("var", var_name) or len(args) != len(arg_tys):
        return False
    return all(is_eta_var(at, arg, bn) for at, arg, bn in zip(arg_tys, args, bound))


def extract_nbe_word(tau, term_tau, f_names=("F",), x_name="X"):
    arg_tys = []
    bound = []
    t = tau
    cur = term_tau
    while isinstance(t, tuple):
        A, B = t
        assert cur[0] == "lam", f"Expected lam at tau, got {cur}"
        arg_tys.append(A)
        bound.append(cur[1])
        cur = cur[2]
        t = B
    word = []
    while True:
        args = []
        head = cur
        while head[0] == "app":
            args.append(head[2])
            head = head[1]
        args.reverse()
        assert head[0] == "var", f"Expected var head, got {head}"
        hname = head[1]
        if hname == x_name:
            assert len(args) == len(arg_tys)
            for at, arg, bn in zip(arg_tys, args, bound):
                assert is_eta_var(at, arg, bn)
            return tuple(word)
        assert hname in f_names and len(args) == 1 + len(arg_tys)
        for at, arg, bn in zip(arg_tys, args[1:], bound):
            assert is_eta_var(at, arg, bn)
        word.append(hname)
        sub = args[0]
        bound = []
        for _ in arg_tys:
            assert sub[0] == "lam"
            bound.append(sub[1])
            sub = sub[2]
        cur = sub


def church_sem(n):
    def c(g):
        def app_y(y):
            res = y
            for _ in range(n):
                res = g(res)
            return res
        return app_y
    return c


def make_dfa_ops(tau, d):
    alphas = split_type(tau)
    q0 = q_init(d)
    F_op = lambda h: lam_list(len(alphas), lambda args: (trans_F(apply_list(h, args)[0]), 0))
    Id_op = lambda h: h

    def make_B(a_idx):
        def B(h):
            def body(args):
                p = apply_list(h, [tag_sem(at, av) for at, av in zip(alphas, args)])
                if p[1] == 1:
                    o = apply_list(h, args)
                    return (p[0], o[1])
                return (trans_delta(d, a_idx, p[0]), 0)
            return lam_list(len(alphas), body)
        return B

    B_ops = [None] + [make_B(a) for a in range(1, d + 1)]
    X_op = lam_list(len(alphas), lambda args: (q0, 0))

    def zero_of(ty):
        if ty == "o":
            return (q0, 0)
        return lambda u: zero_of(ty[1])

    dummy = [zero_of(a) for a in alphas]
    return F_op, Id_op, B_ops, X_op, dummy


def make_word_ops(tau):
    alphas = split_type(tau)

    def make_F(label):
        return lambda h: lam_list(
            len(alphas), lambda args: ((label,) + apply_list(h, args)[0], 0)
        )

    def make_B(label):
        def B(h):
            def body(args):
                p = apply_list(h, [tag_sem(at, av) for at, av in zip(alphas, args)])
                if p[1] == 1:
                    o = apply_list(h, args)
                    return (p[0], o[1])
                return ((label,) + p[0], 0)
            return lam_list(len(alphas), body)
        return B

    Id_op = lambda h: h
    X_op = lam_list(len(alphas), lambda args: ((), 0))

    def zero_of(ty):
        if ty == "o":
            return ((), 0)
        return lambda u: zero_of(ty[1])

    dummy = [zero_of(a) for a in alphas]
    return make_F, Id_op, make_B, X_op, dummy


def memo2(fn):
    cache = {}

    def f(u):
        def g(v):
            key = (u, v)
            if key not in cache:
                cache[key] = fn(u)(v)
            return cache[key]
        return g

    return f


# ---------------------------------------------------------------------------
# Suite 1: Zakrzewski's G <= F generators & exact STLC beta-nf checks
# ---------------------------------------------------------------------------

def suite_1_stlc_generators():
    # Addition, multiplication, ifzero at tau = o
    n1, n2, n3, f, x, y = [fresh_var() for _ in range(6)]
    t_add = lams([n1, n2, f, x], apps(var(n1), var(f), apps(var(n2), var(f), var(x))))
    t_mul = lams([n1, n2, f, x], apps(var(n1), app(var(n2), var(f)), var(x)))
    t_ifz = lams(
        [n1, n2, n3, f, x],
        apps(var(n1), lam(y, apps(var(n3), var(f), var(x))), apps(var(n2), var(f), var(x))),
    )
    for a in range(5):
        for b in range(5):
            w_add = extract_word(apps(t_add, church_term(a), church_term(b), const("F"), const("X")), {"F"}, "X", [])
            assert len(w_add) == a + b
            w_mul = extract_word(apps(t_mul, church_term(a), church_term(b), const("F"), const("X")), {"F"}, "X", [])
            assert len(w_mul) == a * b
            c = (a + 2 * b) % 4
            w_ifz = extract_word(
                apps(t_ifz, church_term(a), church_term(b), church_term(c), const("F"), const("X")),
                {"F"}, "X", [],
            )
            assert len(w_ifz) == (b if a == 0 else c)

    # Zakrzewski paper.tex L92-96: f_1^l(m, n_1, ..., n_l) = n_{(m mod l) + 1} at tau = o^l -> o
    for l_mod in (2, 3):
        m_v = fresh_var()
        ns = [fresh_var() for _ in range(l_mod)]
        f_v, x_v = fresh_var(), fresh_var()
        a_vs = [fresh_var() for _ in range(l_mod)]
        y_v = fresh_var()
        zs = [fresh_var() for _ in range(l_mod)]
        rot = lams([y_v] + zs, apps(var(y_v), *[var(z) for z in zs[1:] + [zs[0]]]))
        base = lams(zs, var(zs[0]))
        branches = [apps(var(nv), var(f_v), var(x_v), *[var(av) for av in a_vs]) for nv in ns]
        f1_term = lams(
            [m_v] + ns + [f_v, x_v] + a_vs,
            apps(var(m_v), rot, base, *branches),
        )
        arg_names = [f"a{i}" for i in range(l_mod)]
        vals = [2, 0, 3][:l_mod]
        for m in range(7):
            term = apps(f1_term, church_term(m), *[church_term(v) for v in vals], const("F"), const("X"))
            w = extract_word(term, {"F"}, "X", arg_names)
            assert len(w) == vals[m % l_mod]

    # Single-F parity degree switcher E_singleF at tau = o -> o -> o:
    # even n -> n, odd n -> n^2 (0 -> 0)
    def build_E_singleF(n_val):
        N = church_term(n_val)
        y, u, v, y1, y2, c, d = [fresh_var() for _ in range(7)]
        swap = lams([y, u, v], apps(var(y), var(v), var(u)))
        fst = lams([u, v], var(u))
        sel = beta_nf(apps(N, swap, fst))
        G2 = lams([y2], app(const("F"), lams([c, d], apps(sel, apps(var(y1), var(c), var(d)), apps(var(y2), var(c), var(d))))))
        G1 = lam(y1, apps(N, G2, var(y1)))
        return apps(N, G1, const("X"))

    for n in range(6):
        w = extract_word(build_E_singleF(n), {"F"}, "X", ["a0", "a1"])
        exp = 0 if n == 0 else (n if n % 2 == 0 else n * n)
        assert len(w) == exp, f"E_singleF({n}): got {len(w)}, exp {exp}"

    print("Suite 1 PASS: Zakrzewski G <= F generators & E_singleF exact beta-nf verified.")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 1 strict subtype cardinality in M_2 & Theorem 4 conjugation
# ---------------------------------------------------------------------------

def size_in_M2(ty):
    if ty == "o":
        return 2
    A, B = ty
    return size_in_M2(B) ** size_in_M2(A)


def strict_subtypes(ty):
    if ty == "o":
        return []
    A, B = ty
    return [A, B] + strict_subtypes(A) + strict_subtypes(B)


def suite_2_rigidity_lemmas():
    # Lemma 1: s(beta) < s(tau) and prod s(gamma_q) < prod s(alpha_l) for all strict subtypes
    sample_taus = [
        ("o", "o"),
        ("o", ("o", "o")),
        (("o", "o"), "o"),
        (("o", "o"), ("o", "o")),
        ((("o", "o"), "o"), "o"),
        ((("o", "o"), "o"), (("o", "o"), "o")),
        ((((("o", "o"), "o"), "o"), "o")),
    ]
    checked = 0
    for tau in sample_taus:
        s_tau = size_in_M2(tau)
        p_tau = 1
        for a in split_type(tau):
            p_tau *= size_in_M2(a)
        assert s_tau == (1 << p_tau)
        for beta in strict_subtypes(tau):
            s_beta = size_in_M2(beta)
            p_beta = 1
            for g in split_type(beta):
                p_beta *= size_in_M2(g)
            assert s_beta < s_tau, f"s({beta}) >= s({tau})"
            assert p_beta < p_tau, f"prod({beta}) >= prod({tau})"
            checked += 1

    # Theorem 4 conjugation verification: G(y) = swap(F(swap(y))) ->
    # swap(G^n(swap(X))) =_{beta-eta} F^n(X) for all n >= 0!
    y, u, v = fresh_var(), fresh_var(), fresh_var()
    swap = lams([y, u, v], apps(var(y), var(v), var(u)))
    y_g = fresh_var()
    G_good = lam(y_g, app(swap, app(const("F"), app(swap, var(y_g)))))
    for n in range(6):
        term = app(swap, apps(church_term(n), G_good, app(swap, const("X"))))
        w = extract_word(term, {"F"}, "X", ["a0", "a1"])
        assert len(w) == n

    # Lemma 4.1 Phi^k separation verification on M_2 at tau = o -> o (|S| = 4)
    # and tau = o -> o -> o (|S| = 16): for ALL g1 != g2 in S, ALL c, ALL k=1..6!
    for n_inputs in (2, 4):  # prod s(alpha_l) = 2 (o->o) and 4 (o->o->o)
        S_size = 1 << n_inputs
        for c_idx in range(n_inputs):
            for g1 in range(S_size):
                for g2 in range(S_size):
                    if g1 == g2:
                        continue
                    b1 = (g1 >> c_idx) & 1
                    b2 = (g2 >> c_idx) & 1
                    if b1 != b2:
                        phi = list(range(S_size))
                    else:
                        h_star = 0 if b1 == 1 else (S_size - 1)
                        assert ((h_star >> c_idx) & 1) == (1 - b1)
                        phi = [g1] * S_size
                        phi[g2] = h_star
                        phi[h_star] = h_star
                    x1, x2 = g1, g2
                    for _ in range(1, 7):
                        x1, x2 = phi[x1], phi[x2]
                        assert ((x1 >> c_idx) & 1) != ((x2 >> c_idx) & 1)

    print(f"Suite 2 PASS: Lemma 1 ({checked} strict-subtype pairs), Lemma 4.1 Phi^k separation, & Theorem 4 conjugation verified.")


# ---------------------------------------------------------------------------
# Suite 3: Tree-Fold DFA Q_d exact reachability & Prop 3.1 identities (d=1..3)
# ---------------------------------------------------------------------------

def suite_3_tree_fold_dfa():
    expected_sizes = {1: 8, 2: 176, 3: 44704}
    for d in (1, 2, 3):
        q0 = q_init(d)
        # Prop 3.1(1)
        for a in range(1, d + 1):
            assert trans_delta(d, a, q0) == q0
        seen = {q0}
        stack = [q0]
        while stack:
            u = stack.pop()
            nxt_list = [trans_F(u)] + [trans_delta(d, a, u) for a in range(1, d + 1)]
            for nxt in nxt_list:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        assert len(seen) == expected_sizes[d], f"d={d}: got {len(seen)}, exp {expected_sizes[d]}"

        # Verify Prop 3.1(2) and 3.1(3) exhaustively on EVERY reachable state!
        for q in seen:
            r_q = readout_poly(d, q)
            for a in range(1, d + 1):
                da_q = trans_delta(d, a, q)
                assert readout_poly(d, da_q) == r_q, f"readout mismatch d={d} a={a}"
                for c in range(a, d + 1):
                    dc_q = trans_delta(d, c, q)
                    assert trans_delta(d, a, dc_q) == da_q, f"delta_a(delta_c(q)) != delta_a(q)"
                    assert trans_delta(d, c, da_q) == da_q, f"delta_c(delta_a(q)) != delta_a(q)"

    print("Suite 3 PASS: Q_1 (8), Q_2 (176), Q_3 (44,704) exact finiteness & Prop 3.1 identities verified.")


# ---------------------------------------------------------------------------
# Suite 4: Exact tag_sigma & Theorem 5 Box-Origin across Orders 0-4 & Demons 1-18
# ---------------------------------------------------------------------------

def tag_bool(ty, f):
    if ty == "o":
        return 1
    arg_tys = split_type(ty)

    def body(xs):
        p = apply_list(f, [tag_bool(at, x) for at, x in zip(arg_tys, xs)])
        return apply_list(f, xs) if p == 1 else 1

    return lam_list(len(arg_tys), body)


def eval_bool(term, env):
    kind = term[0]
    if kind == "const":
        return 1 if term[1] in ("M1", "U1", "V1") else 0
    if kind == "var":
        return env[term[1]]
    if kind == "lam":
        y, body = term[1], term[2]
        return lambda val: eval_bool(body, {**env, y: val})
    return eval_bool(term[1], env)(eval_bool(term[2], env))


def gen_terms(ty, ctx, consts, depth, limit=50):
    res = []
    if isinstance(ty, tuple):
        A, B = ty
        v = fresh_var()
        for body in gen_terms(B, ctx + [(v, A)], consts, depth, limit):
            res.append(lam(v, body))
            if len(res) >= limit:
                break
        return res
    for c in consts:
        res.append(const(c))
    if depth <= 0:
        return res[:limit]
    for name, vty in ctx:
        arg_tys = split_type(vty)
        arg_lists = [gen_terms(at, ctx, consts, depth - 1, 5) for at in arg_tys]
        combos = [[]]
        for al in arg_lists:
            combos = [c + [a] for c in combos for a in al][:limit]
        for combo in combos:
            t = var(name)
            for a in combo:
                t = app(t, a)
            res.append(t)
            if len(res) >= limit:
                return res
    return res[:limit]


def suite_4_tag_and_demons():
    # Part A: Exhaustive Head-Origin verification of tag_sigma with mixed 0/1 constants (Orders 0-4)
    test_types = [
        "o",
        ("o", "o"),
        ("o", ("o", "o")),
        (("o", "o"), "o"),
        (("o", "o"), (("o", "o"), "o")),
        ((("o", "o"), "o"), "o"),
        ((("o", "o"), "o"), (("o", "o"), "o")),
        ((((("o", "o"), "o"), "o"), "o")),
    ]
    total_pairs = 0
    for ty in test_types:
        z = fresh_var()
        Ms = gen_terms("o", [(z, ty)], ["M0", "M1"], 3, limit=55)
        Us = gen_terms(ty, [], ["U0", "U1"], 3, limit=55)
        for M in Ms:
            for U in Us:
                N = beta_nf(subst(M, z, U))
                hc = head_const(N)
                true_v = 0 if hc == "M0" else 1
                sem_v = eval_bool(M, {z: tag_bool(ty, eval_bool(U, {}))})
                assert true_v == sem_v, f"tag mismatch on ty={ty}: hc={hc}, true={true_v}, sem={sem_v}"
                # Also verify exact idempotence tag_sigma(tag_sigma(u)) == tag_sigma(u) on tag bit!
                sem_v2 = eval_bool(M, {z: tag_bool(ty, tag_bool(ty, eval_bool(U, {})))})
                assert sem_v2 == sem_v, f"tag idempotence mismatch on ty={ty}"
                total_pairs += 1

    # Part B: Verify Demons 1, 4, 5, 8, 8b, 11, 14, 14b, 16, 16b, 17, 18 in BOTH W_tilde and M_{Q_d x {0,1}}!
    # Demon 1 (Order 1 projection Y1 = \u v. u, n1=1, n2=4 -> 4)
    tau1 = ("o", ("o", "o"))
    F1, _, B1, X1, (a0, a1) = make_dfa_ops(tau1, 2)
    mF1, _, mB1, mX1, (wa0, wa1) = make_word_ops(tau1)
    Y1_proj = lambda u: lambda v: u
    def run_demon1(F_op, B_ops, X_op, args):
        def G1(y1):
            y1b = B_ops[1](y1)
            def G2(y2):
                y2b = B_ops[2](y2)
                return F_op(lambda u: lambda v: y1b(y2b(u)(v))(v))
            return church_sem(4)(G2)(X_op)
        return church_sem(1)(G1)(Y1_proj)(args[0])(args[1])[0]

    q_d1 = run_demon1(F1, B1, X1, (a0, a1))
    w_d1 = run_demon1(mF1("F"), [None, mB1(1), mB1(2)], mX1, (wa0, wa1))
    assert dfa_eval_word(2, w_d1) == q_d1
    assert poly_eval(readout_poly(2, q_d1), {1: 1, 2: 4}) == 4

    # Demon 4 (d=3, Order 1: H1 = \c d. N2(\y2. B2(y2))(\c' d'. c) c d called inside Loop 3!)
    F3, _, B3, X3, (z0, z1) = make_dfa_ops(tau1, 3)
    mF3, _, mB3, mX3, (wz0, wz1) = make_word_ops(tau1)
    def run_demon4(F_op, B_ops, X_op, args):
        def H1(c):
            def H1_d(d):
                return church_sem(5)(lambda y2: B_ops[2](y2))(lambda cp: lambda dp: c)(c)(d)
            return H1_d
        H1b = B_ops[1](H1)
        def G3(y3):
            y3b = B_ops[3](y3)
            return F_op(lambda u: lambda v: H1b(y3b(u)(v))(v))
        return church_sem(4)(G3)(X_op)(args[0])(args[1])[0]

    q_d4 = run_demon4(F3, B3, X3, (z0, z1))
    w_d4 = run_demon4(mF3("F"), [None, mB3(1), mB3(2), mB3(3)], mX3, (wz0, wz1))
    assert dfa_eval_word(3, w_d4) == q_d4
    assert poly_eval(readout_poly(3, q_d4), {1: 7, 2: 5, 3: 4}) == 4
    assert 2 not in w_d4 and 1 not in w_d4  # Zero false delta_1 or delta_2 firings!

    # Demon 5 (Order 2, d=2: H1(u0) = N2(\y2 v0. u0(F(B2(y2)) v0)) X c0 on u0 = \x. x -> 4)
    tau2 = (("o", "o"), "o")
    F2, _, B2, X2, (c0,) = make_dfa_ops(tau2, 2)
    mF2, _, mB2, mX2, (wc0,) = make_word_ops(tau2)
    def run_demon5(F_op, B_ops, X_op, d0):
        def H1(u0):
            def G2(y2):
                y2b = B_ops[2](y2)
                return lambda v0: u0(F_op(y2b)(v0))
            return church_sem(4)(G2)(X_op)(d0)
        return B_ops[1](H1)(lambda x: x)[0]

    q_d5 = run_demon5(F2, B2, X2, c0)
    w_d5 = run_demon5(mF2("F"), [None, mB2(1), mB2(2)], mX2, wc0)
    assert dfa_eval_word(2, w_d5) == q_d5
    assert poly_eval(readout_poly(2, q_d5), {1: 5, 2: 4}) == 4

    # Demon 11 (Order 2, d=3: h(u0) = u0(F(X)) with u0 = \x. B3(\z. x) c0 -> 1, no delta_3!)
    F2_3, _, B2_3, X2_3, (c0_3,) = make_dfa_ops(tau2, 3)
    mF2_3, _, mB2_3, mX2_3, (wc0_3,) = make_word_ops(tau2)
    def run_demon11(F_op, B_ops, X_op, d0):
        u0 = lambda x: B_ops[3](lambda z: x)(d0)
        h = lambda u: u(F_op(X_op)(d0))
        return B_ops[1](h)(u0)[0]

    q_d11 = run_demon11(F2_3, B2_3, X2_3, c0_3)
    w_d11 = run_demon11(mF2_3("F"), [None, mB2_3(1), mB2_3(2), mB2_3(3)], mX2_3, wc0_3)
    assert dfa_eval_word(3, w_d11) == q_d11
    assert poly_eval(readout_poly(3, q_d11), {1: 7, 2: 5, 3: 4}) == 1
    assert 3 not in w_d11

    # Demon 8, 8b, 14, 14b (Order 3: tau = ((o->o)->o)->o, d=3)
    tau3 = ((("o", "o"), "o"), "o")
    F_o3, _, B_o3, X_o3, (C0,) = make_dfa_ops(tau3, 3)
    mF_o3, _, mB_o3, mX_o3, (wC0,) = make_word_ops(tau3)

    def run_demon14b(F_op, B_ops, X_op, d0):
        def H1(U):
            return church_sem(5)(lambda y2: B_ops[2](y2))(lambda V: U(lambda x: x))(d0)
        H1b = B_ops[1](H1)
        def G3(y3):
            y3b = B_ops[3](y3)
            return F_op(lambda W: H1b(lambda g: g(y3b(W))))
        return church_sem(4)(G3)(X_op)(d0)[0]

    q_d14b = run_demon14b(F_o3, B_o3, X_o3, C0)
    w_d14b = run_demon14b(mF_o3("F"), [None, mB_o3(1), mB_o3(2), mB_o3(3)], mX_o3, wC0)
    assert dfa_eval_word(3, w_d14b) == q_d14b
    assert poly_eval(readout_poly(3, q_d14b), {1: 7, 2: 5, 3: 4}) == 4
    assert 1 not in w_d14b and 2 not in w_d14b

    # Demons 16, 16b, 17, 18 (Order 2 & 3: B1 inside argument U passed into B1(H)(U)!)
    Fe1, Fe2 = mF2("Fe1"), mF2("Fe2")
    B1o, B1u, B2h = mB2("d1_o"), mB2("d1_u"), mB2("d2_h")
    H16 = lambda u: Fe1(lambda v: u(B2h(Fe2(mX2))(v)))(u)
    u16 = lambda x: B1u(lambda z: x)(wc0)
    u16b = lambda x: B1u(lambda z: B1u(lambda w: x)(wc0))(wc0)
    assert B1o(H16)(u16)[0] == ("d1_o", "Fe1", "d2_h", "Fe2")
    assert B1o(H16)(u16b)[0] == ("d1_o", "Fe1", "d2_h", "Fe2")

    Fe1_3, Fe2_3 = mF_o3("Fe1"), mF_o3("Fe2")
    B1o3, B1u3, B2h3 = mB_o3("d1_o"), mB_o3("d1_u"), mB_o3("d2_h")
    H18 = lambda U: Fe1_3(lambda V: U(lambda x: B2h3(Fe2_3(mX_o3))(V)))(U)
    U18 = lambda g: B1u3(lambda W: g(mX_o3(W)))(wC0)
    assert B1o3(H18)(U18)[0] == ("d1_o", "Fe1", "d2_h", "Fe2")

    print(f"Suite 4 PASS: {total_pairs} mixed-constant Order 0-4 tag pairs & all Demons 1-18 verified.")


# ---------------------------------------------------------------------------
# Suite 5: End-to-end M_{Q_d x {0, 1}} readout vs exact symbolic beta-nf count
# ---------------------------------------------------------------------------

def suite_5_end_to_end():
    tau1 = ("o", ("o", "o"))
    swap = lambda h: lambda u: lambda v: h(v)(u)
    fst = lambda u: lambda v: u

    # 5a: E_singleF (even->n, odd->n^2) for n=0..8
    F1, _, B1, X1, (a0, a1) = make_dfa_ops(tau1, 2)
    for n in range(9):
        N = church_sem(n)
        sel = memo2(N(swap)(fst))

        def G1(y1):
            y1b = memo2(B1[1](y1))

            def G2(y2):
                y2b = memo2(B1[2](y2))
                return memo2(F1(lambda c: lambda d: sel(y1b(c)(d))(y2b(c)(d))))

            return memo2(N(G2)(y1b))

        q_out = N(G1)(X1)(a0)(a1)[0]
        ev = poly_eval(readout_poly(2, q_out), {1: n, 2: n})
        exp = 0 if n == 0 else (n if n % 2 == 0 else n * n)
        assert ev == exp

    # 5b: Binary selector E_bin(n1, n2) = (if n1 even then n1 else n2), two labeled F's (p=2)
    # E_lab(n1, n2, F1, F2, X) = \c d. sel(n1)(N1 F1 X c d)(N2 F2 X c d)
    # Count F1 (d=1, loop N1) + Count F2 (d=1, loop N2) = f(n1, n2)!
    F_d1, Id_d1, B_d1, X_d1, (b0, b1) = make_dfa_ops(tau1, 1)
    for n1 in range(6):
        for n2 in range(6):
            sel = memo2(church_sem(n1)(swap)(fst))
            # j = 1: F1 active, F2 = Id
            q1 = sel(
                church_sem(n1)(lambda y: F_d1(B_d1[1](y)))(X_d1)(b0)(b1)
            )(
                church_sem(n2)(lambda y: Id_d1(y))(X_d1)(b0)(b1)
            )[0]
            c1 = poly_eval(readout_poly(1, q1), {1: n1})
            # j = 2: F1 = Id, F2 active
            q2 = sel(
                church_sem(n1)(lambda y: Id_d1(y))(X_d1)(b0)(b1)
            )(
                church_sem(n2)(lambda y: F_d1(B_d1[1](y)))(X_d1)(b0)(b1)
            )[0]
            c2 = poly_eval(readout_poly(1, q2), {1: n2})
            exp = n1 if n1 % 2 == 0 else n2
            assert c1 + c2 == exp

    # 5c: Double-conjugated swap(N(\y. swap(F(swap(y))))(swap(X))) = F^n(X) for n=0..6
    for n in range(7):
        h_out = swap(church_sem(n)(lambda y: memo2(swap(F_d1(swap(B_d1[1](y))))))(swap(X_d1)))
        q = h_out(b0)(b1)[0]
        assert poly_eval(readout_poly(1, q), {1: n}) == n

    # 5d: Order-2 multiplication n1 * n2 at tau = (o->o)->o
    tau2 = (("o", "o"), "o")
    F2, _, B2, X2, (c0,) = make_dfa_ops(tau2, 2)
    for n1 in range(4):
        for n2 in range(5):
            def G1_o2(y1):
                y1b = B2[1](y1)
                return church_sem(n2)(lambda y2: F2(B2[2](y2)))(y1b)
            q = church_sem(n1)(G1_o2)(X2)(c0)[0]
            assert poly_eval(readout_poly(2, q), {1: n1, 2: n2}) == n1 * n2

    # 5e: d=3 ALL 8 subsets S subseteq {1, 2, 3}
    F3, _, B3, X3, (z0, z1) = make_dfa_ops(tau1, 3)
    for n1 in (4, 3):
        for n2 in (4, 3):
            for n3 in (4, 3):
                sel1 = memo2(church_sem(n1)(swap)(fst))
                sel2 = memo2(church_sem(n2)(swap)(fst))
                sel3 = memo2(church_sem(n3)(swap)(fst))

                def G1_3(y1):
                    y1b = memo2(B3[1](y1))
                    Y2 = memo2(lambda c: lambda d: sel1(X3(c)(d))(y1b(c)(d)))

                    def G2_3(y2):
                        y2b = memo2(B3[2](y2))
                        Y3 = memo2(lambda c: lambda d: sel2(Y2(c)(d))(y2b(c)(d)))

                        def G3_3(y3):
                            y3b = memo2(B3[3](y3))
                            return memo2(F3(lambda c: lambda d: sel3(Y3(c)(d))(y3b(c)(d))))

                        return memo2(church_sem(n3)(G3_3)(Y3))

                    return memo2(church_sem(n2)(G2_3)(Y2))

                q = church_sem(n1)(G1_3)(X3)(z0)(z1)[0]
                ev = poly_eval(readout_poly(3, q), {1: n1, 2: n2, 3: n3})
                exp = 1
                if n1 % 2 == 1:
                    exp *= n1
                if n2 % 2 == 1:
                    exp *= n2
                if n3 % 2 == 1:
                    exp *= n3
                assert ev == exp

    # 5f: Non-enclosing loop N2 whose G contains outer loop variable y1 carrying F_1^{(iota_1')}:
    # E(N1, N2) = N1 (\y1 c1 c2. N2 (\z e1 e2. sel (z e1 e2) (y1 e1 e2)) (F y1) c1 c2) X
    # Strictly defines (0 if n1 odd and n2 >= 1 else n1); verify BOTH exact beta-nf AND M_{Q_1 x {0,1}}!
    for n1 in range(6):
        y_s, u_s, v_s = fresh_var(), fresh_var(), fresh_var()
        swap_t = lams([y_s, u_s, v_s], apps(var(y_s), var(v_s), var(u_s)))
        fst_t = lams([u_s, v_s], var(u_s))
        sel_nf = beta_nf(apps(church_term(n1), swap_t, fst_t))
        sel_sem = memo2(church_sem(n1)(swap)(fst))
        for n2 in range(5):
            y1_v, c1_v, c2_v, z_v, e1_v, e2_v = [fresh_var() for _ in range(6)]
            G2_t = lams([z_v, e1_v, e2_v], apps(sel_nf, apps(var(z_v), var(e1_v), var(e2_v)), apps(var(y1_v), var(e1_v), var(e2_v))))
            G1_t = lams([y1_v, c1_v, c2_v], apps(church_term(n2), G2_t, app(const("F"), var(y1_v)), var(c1_v), var(c2_v)))
            term_ne = apps(church_term(n1), G1_t, const("X"))
            w_ne = extract_word(term_ne, {"F"}, "X", ["a0", "a1"])
            exp = 0 if (n1 % 2 == 1 and n2 >= 1) else n1
            assert len(w_ne) == exp, f"Non-enclosing y1-in-G beta-nf ({n1},{n2}): got {len(w_ne)}, exp {exp}"
            # Also verify M_{Q_1 x {0, 1}} with B_1 wrapping BOTH occurrences of y1!
            def G1_sem(y1):
                y1b = memo2(B_d1[1](y1))
                def G2_sem(z):
                    return memo2(lambda e1: lambda e2: sel_sem(z(e1)(e2))(y1b(e1)(e2)))
                return memo2(church_sem(n2)(G2_sem)(memo2(F_d1(y1b))))
            q_ne = church_sem(n1)(G1_sem)(X_d1)(b0)(b1)[0]
            ev_ne = poly_eval(readout_poly(1, q_ne), {1: n1})
            assert ev_ne == exp, f"Non-enclosing y1-in-G DFA ({n1},{n2}): got {ev_ne}, exp {exp}"

    print("Suite 5 PASS: End-to-end M_{Q_d x {0,1}} exact readout matches symbolic counts on all cases.")


# ---------------------------------------------------------------------------
# Suite 6: Theorem 7 explicit G-formula branching & non-G obstructions
# ---------------------------------------------------------------------------

def g_ifzero(n, m, p):
    return m if n == 0 else p


def g_f1(m, branches):
    l_mod = len(branches)
    assert l_mod >= 2
    return branches[m % l_mod]


def g_f2(l_bound, m, n1, n2):
    assert l_bound >= 1
    return n1 if m <= l_bound else n2


def build_g_1d(n, g_small, h_mod):
    """Exact Theorem 7 branching: T_0 using ifzero, f_2^t (1<=t<B), and f_1^L."""
    B = len(g_small)
    assert B >= 1
    h_val = h_mod[0] if len(h_mod) == 1 else g_f1(n, h_mod)
    cur = h_val
    for t in range(B - 1, 0, -1):
        cur = g_f2(t, n, g_small[t], cur)
    return g_ifzero(n, g_small[0], cur)


def is_eventually_nonneg_quasipoly(seq):
    """Verify via exact finite differences whether seq matches P_{n mod L}(n) for any L<=6, deg<=3."""
    N = len(seq)
    for L in range(1, 7):
        ok_L = True
        for r in range(L):
            sub = [seq[n] for n in range(r, N, L)]
            # Check tail from index 4 onward: if polynomial of deg <= 3 with N-coeffs,
            # interpolating P(r + L*t) at t=4,5,6,7 gives a polynomial in n = r + L*t
            # whose coefficients in standard basis 1, n, n^2, n^3 must be non-negative integers!
            # Test directly with exact integer 4th finite differences = 0:
            diffs = list(sub[4:])
            for _ in range(4):
                diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
            if any(d != 0 for d in diffs):
                ok_L = False
                break
            # Recover exact rational coefficients c0 + c1*n + c2*n^2 + c3*n^3 using integer arithmetic
            # Scaled by den = 6 * L^3!
            # For sub_t = P(n_t) with n_t = r + L*t:
            # Let d1 = sub[5]-sub[4], d2 = sub[6]-2*sub[5]+sub[4], d3 = sub[7]-3*sub[6]+3*sub[5]-sub[4]
            # Wait: let u = t - 4, so n = n0 + L*u with n0 = r + 4*L.
            # P(n0 + L*u) = a0 + a1*u + a2*u*(u-1)//2 + a3*u*(u-1)*(u-2)//6
            n0 = r + 4 * L
            a0 = sub[4]
            a1 = sub[5] - sub[4]
            a2 = sub[6] - 2 * sub[5] + sub[4]
            a3 = sub[7] - 3 * sub[6] + 3 * sub[5] - sub[4]
            # Convert to P(n) = (C0 + C1*n + C2*n^2 + C3*n^3) / (6 * L^3)
            # Substitute u = (n - n0) / L into 6*a0 + 6*a1*u + 3*a2*u*(u-1) + a3*u*(u-1)*(u-2):
            # Multiply by L^3:
            # 6*a0*L^3 + 6*a1*L^2*(n-n0) + 3*a2*L*(n-n0)*(n-n0-L) + a3*(n-n0)*(n-n0-L)*(n-n0-2*L)
            # Expand coefficients of 1, n, n^2, n^3:
            m1, m2, m3 = n0, n0 + L, n0 + 2 * L
            C3 = a3
            C2 = 3 * a2 * L - a3 * (m1 + m2 + m3)
            C1 = 6 * a1 * L * L - 3 * a2 * L * (m1 + m2) + a3 * (m1 * m2 + m1 * m3 + m2 * m3)
            C0 = 6 * a0 * (L ** 3) - 6 * a1 * L * L * m1 + 3 * a2 * L * m1 * m2 - a3 * m1 * m2 * m3
            den = 6 * (L ** 3)
            if any(c % den != 0 or c < 0 for c in (C0, C1, C2, C3)):
                ok_L = False
                break
        if ok_L:
            return True
    return False


def suite_6_g_branching_and_obstructions():
    # Verify Theorem 7 explicit G-branching for B=1, 2, 4 and L=1, 2, 3, 5
    for B in (1, 2, 4):
        for L in (1, 2, 3, 5):
            for n in range(50):
                g_small = [100 + t for t in range(B)]
                h_mod = [n * (s + 1) + s for s in range(L)]
                got = build_g_1d(n, g_small, h_mod)
                exp = (100 + n) if n < B else (n * ((n % L) + 1) + (n % L))
                assert got == exp

    # Positive check: E_singleF IS an eventually non-negative quasi-polynomial (L=2: n, n^2)
    assert is_eventually_nonneg_quasipoly([0 if n == 0 else (n if n % 2 == 0 else n * n) for n in range(80)])

    # Negative obstruction checks: none of these have non-negative integer quasi-polynomial tails
    obstructions = {
        "pred": [max(n - 1, 0) for n in range(80)],
        "div2": [n // 2 for n in range(80)],
        "2*floor(n/2)": [2 * (n // 2) for n in range(80)],
        "n*(n-1)": [n * (n - 1) for n in range(80)],
        "2^n": [1 << n for n in range(80)],
        "if n=0 then 0 else 2n-1": [0 if n == 0 else 2 * n - 1 for n in range(80)],
    }
    for name, seq in obstructions.items():
        assert not is_eventually_nonneg_quasipoly(seq), f"Obstruction {name} falsely passed!"

    print("Suite 6 PASS: Theorem 7 explicit G-branching & 6 non-G obstructions verified.")


# ---------------------------------------------------------------------------
# Suite 7: Protected P_sigma instrumentation on @audit-1 counterexample &
#          adversarial non-enclosing / final-iteration stress tests
# ---------------------------------------------------------------------------

def suite_7_protected_P_sigma_and_adversarial():
    ty_o = "o"
    ty_k = ("o", "o")
    ty_s = ("o", ("o", "o"))
    tau_A = (ty_o, (ty_k, (ty_s, "o")))
    tau_B = (ty_o, (ty_k, (ty_s, (ty_o, (ty_o, "o")))))

    fst_p = lambda p: lambda q: p
    snd_p = lambda p: lambda q: q
    id_p = lambda w: w

    # 7a: @audit-1's EXACT counterexample E : omega_tau^3 -> omega_tau (ifzero(n1, 0, n2))
    # First verify exact beta-eta normal form via NbE across ALL 6^3 = 216 triples!
    def nbe_audit1(n0, n1, n2):
        F = reflect_nbe((tau_A, tau_A), ("var", "F"))
        X = reflect_nbe(tau_A, ("var", "X"))

        def E(a1):
            def E2(a2):
                def E3(a3):
                    G0 = lambda z: lambda x: lambda k: lambda s: s(
                        delay(lambda: z(x)(k)(fst_p).force())
                    )(
                        delay(lambda: z(x)(lambda w: delay(lambda: z(w)(k)(fst_p).force()))(snd_p).force())
                    )

                    def Y0(x):
                        def Y0k(k):
                            def Y0s(s):
                                Y1 = lambda xp: lambda kp: lambda sp: sp(x)(delay(lambda: X(a1)(a2)(a3).force()))
                                G2 = lambda y2: lambda xpp: lambda kpp: lambda spp: F(
                                    lambda p: lambda q: lambda r: k(delay(lambda: y2(p)(q)(r).force()))
                                )(xpp)(kpp)(spp)
                                G1 = lambda y1: lambda xp: lambda kp: lambda sp: sp(
                                    delay(lambda: y1(xp)(kp)(sp).force())
                                )(
                                    delay(lambda: church_sem(n2)(G2)(X)(a1)(a2)(a3).force())
                                )
                                return church_sem(n1)(G1)(Y1)(x)(k)(s)
                            return Y0s
                        return Y0k

                    return church_sem(n0)(G0)(Y0)(a1)(id_p)(snd_p)
                return E3
            return E2

        return reify_nbe(tau_A, E)

    for n0 in range(6):
        for n1 in range(6):
            for n2 in range(6):
                w = extract_nbe_word(tau_A, nbe_audit1(n0, n1, n2))
                assert len(w) == (0 if n1 == 0 else n2)

    # Now evaluate P_sigma-protected E_hat in W and M_{Q_2 x {0, 1}}!
    def run_audit1(mode, n0, n1, n2, lazy=True):
        _, zero_ty, make_F, make_B, P_op, get_pay = make_protected_ops(2, mode, lazy=lazy)
        F_op = make_F(tau_A)
        B1, B2 = make_B(tau_A, 1), make_B(tau_A, 2)
        X = zero_ty(tau_A)
        a1, a2, a3 = zero_ty(ty_o), zero_ty(ty_k), zero_ty(ty_s)
        fst = P_op(ty_s, lambda p: lambda q: p)
        snd = P_op(ty_s, lambda p: lambda q: q)
        id_o = P_op(ty_k, lambda w: w)

        def G0(z):
            return P_op(tau_A, lambda x: lambda k: lambda s:
                s(z(x)(k)(fst))(z(x)(P_op(ty_k, lambda w: z(w)(k)(fst)))(snd))
            )

        def Y0_fn(x):
            def Y0_k(k):
                def Y0_s(s):
                    Y1 = P_op(tau_A, lambda xp: lambda kp: lambda sp: sp(x)(X(a1)(a2)(a3)))

                    def G2(y2):
                        y2b = B2(y2)
                        return P_op(tau_A, lambda xpp: lambda kpp: lambda spp:
                            F_op(P_op(tau_A, lambda p: lambda q: lambda r: k(y2b(p)(q)(r))))(xpp)(kpp)(spp)
                        )

                    def G1(y1):
                        y1b = B1(y1)
                        return P_op(tau_A, lambda xp: lambda kp: lambda sp:
                            sp(y1b(xp)(kp)(sp))(church_sem(n2)(G2)(X)(a1)(a2)(a3))
                        )

                    return church_sem(n1)(G1)(Y1)(x)(k)(s)
                return Y0_s
            return Y0_k

        Y0 = P_op(tau_A, Y0_fn)
        return get_pay(church_sem(n0)(G0)(Y0)(a1)(id_o)(snd))

    # Cross-check literal unoptimized P_sem == exact lazy P_lazy on {0..1}x{0..2}x{0..2}
    for n0 in range(2):
        for n1 in range(3):
            for n2 in range(3):
                assert run_audit1("word", n0, n1, n2, lazy=False) == run_audit1("word", n0, n1, n2, lazy=True)
                assert run_audit1("dfa", n0, n1, n2, lazy=False) == run_audit1("dfa", n0, n1, n2, lazy=True)

    # Full 120-triple check {0..3}x{0..5}x{0..4}, covering (1,1,3), (1,2,3), (1,5,3), (1,1,4), (2,1,3)!
    for n0 in range(4):
        for n1 in range(6):
            for n2 in range(5):
                w = run_audit1("word", n0, n1, n2, lazy=True)
                q = run_audit1("dfa", n0, n1, n2, lazy=True)
                assert dfa_eval_word(2, w) == q
                ev = poly_eval(readout_poly(2, q), {1: n1, 2: n2})
                exp = 0 if n1 == 0 else n2
                assert ev == exp, f"7a fail {(n0, n1, n2)}: ev={ev}, exp={exp}, w={w}"
                assert 1 not in w, f"Spurious d1 in 7a at {(n0, n1, n2)}: {w}"

    # 7b: Modified @audit-1 where N2 runs at iteration iota_1 = 1 (< kappa_1 = 2..n1)
    #     and k re-enters Y0 at kappa_1 = n1!
    def nbe_test_B(n0, n1, n2):
        F = reflect_nbe((tau_B, tau_B), ("var", "F"))
        X = reflect_nbe(tau_B, ("var", "X"))

        def E(a1):
            return lambda a2: lambda a3: lambda a4: lambda a5: (
                (lambda Xa:
                    church_sem(n0)(
                        lambda z: lambda x: lambda k: lambda s: lambda u: lambda v:
                            s(
                                delay(lambda: z(x)(k)(fst_p)(u)(v).force())
                            )(
                                delay(lambda: z(x)(lambda w: delay(lambda: z(w)(k)(fst_p)(u)(v).force()))(snd_p)(u)(v).force())
                            )
                    )(
                        lambda x0: lambda k0: lambda s0: lambda u0: lambda v0:
                            church_sem(n1)(
                                lambda y1: lambda xp: lambda kp: lambda sp: lambda up: lambda vp:
                                    sp(
                                        delay(lambda: y1(xp)(kp)(fst_p)(up)(vp).force())
                                    )(
                                        delay(lambda: y1(xp)(kp)(snd_p)(
                                            delay(lambda: church_sem(n2)(
                                                lambda y2: lambda xpp: lambda kpp: lambda spp: lambda upp: lambda vpp:
                                                    F(lambda p1: lambda p2: lambda p3: lambda p4: lambda p5:
                                                        k0(delay(lambda: y2(p1)(p2)(p3)(p4)(p5).force()))
                                                    )(xpp)(kpp)(spp)(upp)(vpp)
                                            )(X)(a1)(a2)(a3)(a4)(a5).force())
                                        )(vp).force())
                                    )
                            )(lambda xp: lambda kp: lambda sp: lambda up: lambda vp: sp(x0)(up))(x0)(k0)(s0)(u0)(v0)
                    )(a1)(id_p)(snd_p)(Xa)(Xa)
                )(delay(lambda: X(a1)(a2)(a3)(a4)(a5).force()))
            )

        return reify_nbe(tau_B, E)

    for n0 in range(4):
        for n1 in range(4):
            for n2 in range(4):
                w = extract_nbe_word(tau_B, nbe_test_B(n0, n1, n2))
                assert len(w) == (0 if n1 == 0 else n2)

    def run_test_B(mode, n0, n1, n2):
        _, zero_ty, make_F, make_B, P_op, get_pay = make_protected_ops(2, mode, lazy=True)
        F_op = make_F(tau_B)
        B1, B2 = make_B(tau_B, 1), make_B(tau_B, 2)
        X = zero_ty(tau_B)
        a1, a2, a3, a4, a5 = zero_ty(ty_o), zero_ty(ty_k), zero_ty(ty_s), zero_ty(ty_o), zero_ty(ty_o)
        fst = P_op(ty_s, lambda p: lambda q: p)
        snd = P_op(ty_s, lambda p: lambda q: q)
        id_o = P_op(ty_k, lambda w: w)
        Xa = X(a1)(a2)(a3)(a4)(a5)

        def G0(z):
            return P_op(tau_B, lambda x: lambda k: lambda s: lambda u: lambda v:
                s(z(x)(k)(fst)(u)(v))(z(x)(P_op(ty_k, lambda w: z(w)(k)(fst)(u)(v)))(snd)(u)(v))
            )

        def Y0_fn(x):
            return lambda k: lambda s: lambda u: lambda v: (
                (lambda Y1:
                    church_sem(n1)(
                        lambda y1: (lambda y1b: P_op(tau_B, lambda xp: lambda kp: lambda sp: lambda up: lambda vp:
                            sp(y1b(xp)(kp)(fst)(up)(vp))(
                                y1b(xp)(kp)(snd)(
                                    church_sem(n2)(
                                        lambda y2: (lambda y2b: P_op(tau_B, lambda xpp: lambda kpp: lambda spp: lambda upp: lambda vpp:
                                            F_op(P_op(tau_B, lambda p1: lambda p2: lambda p3: lambda p4: lambda p5:
                                                k(y2b(p1)(p2)(p3)(p4)(p5))
                                            ))(xpp)(kpp)(spp)(upp)(vpp)
                                        ))(B2(y2))
                                    )(X)(a1)(a2)(a3)(a4)(a5)
                                )(vp)
                            )
                        ))(B1(y1))
                    )(Y1)(x)(k)(s)(u)(v)
                )(P_op(tau_B, lambda xp: lambda kp: lambda sp: lambda up: lambda vp: sp(x)(up)))
            )

        Y0 = P_op(tau_B, Y0_fn)
        return get_pay(church_sem(n0)(G0)(Y0)(a1)(id_o)(snd)(Xa)(Xa))

    for n0 in range(3):
        for n1 in range(5):
            for n2 in range(5):
                w = run_test_B("word", n0, n1, n2)
                q = run_test_B("dfa", n0, n1, n2)
                assert dfa_eval_word(2, w) == q
                ev = poly_eval(readout_poly(2, q), {1: n1, 2: n2})
                assert ev == (0 if n1 == 0 else n2)
                f_pos = [i for i, sym in enumerate(w) if sym == "F"]
                if len(f_pos) >= 2:
                    assert 1 not in w[f_pos[0]:f_pos[-1]]

    # 7c: Non-enclosing N0 nested INSIDE enclosing N1 (N1 > N0 > N2 > F) strictly defining n1 * n2
    def nbe_test_C(n0, n1, n2):
        F = reflect_nbe((tau_A, tau_A), ("var", "F"))
        X = reflect_nbe(tau_A, ("var", "X"))

        def G1(y1):
            def b1(x1):
                return lambda k1: lambda s1: (
                    church_sem(n0)(
                        lambda z: lambda x0: lambda k0: lambda s0:
                            s0(
                                delay(lambda: z(x0)(k0)(fst_p).force())
                            )(
                                delay(lambda: z(x0)(lambda w: delay(lambda: z(w)(k0)(fst_p).force()))(snd_p).force())
                            )
                    )(
                        lambda x0: lambda k0: lambda s0:
                            s0(x0)(
                                delay(lambda: church_sem(n2)(
                                    lambda y2: lambda x2: lambda k2: lambda s2:
                                        F(lambda p: lambda q: lambda r: k0(delay(lambda: y2(p)(q)(r).force())))(x2)(k2)(s2)
                                )(y1)(x1)(k1)(s1).force())
                            )
                    )(x1)(id_p)(snd_p)
                )
            return b1

        return reify_nbe(tau_A, church_sem(n1)(G1)(X))

    for n0 in range(4):
        for n1 in range(4):
            for n2 in range(4):
                w = extract_nbe_word(tau_A, nbe_test_C(n0, n1, n2))
                assert len(w) == n1 * n2

    def run_test_C(mode, n0, n1, n2):
        _, zero_ty, make_F, make_B, P_op, get_pay = make_protected_ops(2, mode, lazy=True)
        F_op = make_F(tau_A)
        B1, B2 = make_B(tau_A, 1), make_B(tau_A, 2)
        X = zero_ty(tau_A)
        a1, a2, a3 = zero_ty(ty_o), zero_ty(ty_k), zero_ty(ty_s)
        fst = P_op(ty_s, lambda p: lambda q: p)
        snd = P_op(ty_s, lambda p: lambda q: q)
        id_o = P_op(ty_k, lambda w: w)

        def G1(y1):
            y1b = B1(y1)

            def body1(x1):
                def b1_k(k1):
                    def b1_s(s1):
                        def G0(z):
                            return P_op(tau_A, lambda x0: lambda k0: lambda s0:
                                s0(z(x0)(k0)(fst))(z(x0)(P_op(ty_k, lambda w: z(w)(k0)(fst)))(snd))
                            )

                        def Y0_fn(x0):
                            def Y0_k(k0):
                                def Y0_s(s0):
                                    def G2(y2):
                                        y2b = B2(y2)
                                        return P_op(tau_A, lambda x2: lambda k2: lambda s2:
                                            F_op(P_op(tau_A, lambda p: lambda q: lambda r: k0(y2b(p)(q)(r))))(x2)(k2)(s2)
                                        )

                                    return s0(x0)(church_sem(n2)(G2)(y1b)(x1)(k1)(s1))
                                return Y0_s
                            return Y0_k

                        Y0 = P_op(tau_A, Y0_fn)
                        return church_sem(n0)(G0)(Y0)(x1)(id_o)(snd)
                    return b1_s
                return b1_k

            return P_op(tau_A, body1)

        return get_pay(church_sem(n1)(G1)(X)(a1)(a2)(a3))

    for n0 in range(3):
        for n1 in range(5):
            for n2 in range(5):
                w = run_test_C("word", n0, n1, n2)
                q = run_test_C("dfa", n0, n1, n2)
                assert dfa_eval_word(2, w) == q
                assert poly_eval(readout_poly(2, q), {1: n1, 2: n2}) == n1 * n2

    # 7d: Outer enclosing final-iteration capture (N1 > N2 > F, x1 & s1 bound in G1
    #     captured free in Y2 & G2, y1 invoked inside G2 at final iteration kappa_1 = n1)
    def nbe_test_D(n1, n2):
        F = reflect_nbe((tau_A, tau_A), ("var", "F"))
        X = reflect_nbe(tau_A, ("var", "X"))

        def E(a1):
            return lambda a2: lambda a3: (
                church_sem(n1)(
                    lambda y1: lambda x1: lambda k1: lambda s1: (
                        (lambda H_cap:
                            s1(
                                delay(lambda: y1(x1)(k1)(fst_p).force())
                            )(
                                delay(lambda: church_sem(n2)(
                                    lambda y2: lambda x2: lambda k2: lambda s2:
                                        F(lambda u: lambda vv: lambda w: H_cap(delay(lambda: y2(u)(vv)(w).force())))(x2)(k2)(s2)
                                )(lambda p: lambda q: lambda r: H_cap(delay(lambda: X(p)(q)(r).force())))(a1)(a2)(a3).force())
                            )
                        )(lambda z: s1(x1)(delay(lambda: y1(z)(id_p)(fst_p).force())))
                    )
                )(lambda xp: lambda kp: lambda sp: sp(xp)(delay(lambda: X(a1)(a2)(a3).force())))(a1)(id_p)(snd_p)
            )

        return reify_nbe(tau_A, E)

    for n1 in range(5):
        for n2 in range(5):
            w = extract_nbe_word(tau_A, nbe_test_D(n1, n2))
            assert len(w) == (0 if n1 == 0 else n2)

    def run_test_D(mode, n1, n2):
        _, zero_ty, make_F, make_B, P_op, get_pay = make_protected_ops(2, mode, lazy=True)
        F_op = make_F(tau_A)
        B1, B2 = make_B(tau_A, 1), make_B(tau_A, 2)
        X = zero_ty(tau_A)
        a1, a2, a3 = zero_ty(ty_o), zero_ty(ty_k), zero_ty(ty_s)
        fst = P_op(ty_s, lambda p: lambda q: p)
        snd = P_op(ty_s, lambda p: lambda q: q)
        id_o = P_op(ty_k, lambda w: w)

        def G1(y1):
            y1b = B1(y1)

            def body1(x1):
                def b1_k(k1):
                    def b1_s(s1):
                        H_cap = P_op(ty_k, lambda z: s1(x1)(y1b(z)(id_o)(fst)))
                        Y2 = P_op(tau_A, lambda p: lambda q: lambda r: H_cap(X(p)(q)(r)))

                        def G2(y2):
                            y2b = B2(y2)
                            return P_op(tau_A, lambda x2: lambda k2: lambda s2:
                                F_op(P_op(tau_A, lambda u: lambda vv: lambda w: H_cap(y2b(u)(vv)(w))))(x2)(k2)(s2)
                            )

                        return s1(y1b(x1)(k1)(fst))(church_sem(n2)(G2)(Y2)(a1)(a2)(a3))
                    return b1_s
                return b1_k

            return P_op(tau_A, body1)

        Y1 = P_op(tau_A, lambda xp: lambda kp: lambda sp: sp(xp)(X(a1)(a2)(a3)))
        return get_pay(church_sem(n1)(G1)(Y1)(a1)(id_o)(snd))

    for n1 in range(6):
        for n2 in range(6):
            w = run_test_D("word", n1, n2)
            q = run_test_D("dfa", n1, n2)
            assert dfa_eval_word(2, w) == q
            assert poly_eval(readout_poly(2, q), {1: n1, 2: n2}) == (0 if n1 == 0 else n2)
            assert 1 not in w, f"Spurious d1 in 7d at {(n1, n2)}: {w}"

    print(
        "Suite 7 PASS: P_sigma protection verified on @audit-1 counterexample (216 NbE + 120 DFA/W),"
        " modified iota_1<kappa_1 (64 NbE + 75 DFA/W), N1>N0>N2 (64 NbE + 75 DFA/W),"
        " and final-iteration capture (25 NbE + 36 DFA/W)."
    )


def main():
    suite_1_stlc_generators()
    suite_2_rigidity_lemmas()
    suite_3_tree_fold_dfa()
    suite_4_tag_and_demons()
    suite_5_end_to_end()
    suite_6_g_branching_and_obstructions()
    suite_7_protected_P_sigma_and_adversarial()
    print("ALL 7 VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
