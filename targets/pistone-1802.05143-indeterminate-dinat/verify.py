#!/usr/bin/env python3
"""Exact zero-float verification of the lambda-calculus core of PROOF.md for
Paolo Pistone, 'On completeness and parametricity in the realizability
semantics of System F', LMCS 15(4:6)2019 (arXiv:1802.05143v5).

Implements an exact pure lambda-calculus kernel (de Bruijn / alpha-equivalence,
capture-avoiding substitution, beta-reduction, eta-reduction, beta-eta
normalization, Pistone's H_sigma / K_sigma, the Reader encoding Q_i, and the
normal-form map theta*) and verifies:
1. Exact reduction nf_beta(t[Q/f]) =_alpha theta*(t) and strict beta-eta
   normality of theta*(t) on a suite of System F terms.
2. Separation theta*(A) !=_alpha theta*(B) for non-beta-eta-dinatural terms
   (including Remark 6.11, p. 6:41, higher-order non-positive types, and 2 free type
   variables f_1(f_2 x) vs f_2(f_1 x)).
3. Agreement theta*(A) =_alpha theta*(B) for beta-eta-dinatural terms
   (Church numerals c_0..c_4 and eta-equivalent lambda y. f_1 y vs f_1).
4. Necessity of the padding m > size(A) + size(B): the beta-eta-normal terms
   A = lambda w y. y (w y) and B = f_1 collide at m = 0 and separate at
   m > size(A) + size(B) (leading-lambda counts 2 vs 2 + m).
"""


# ---------------------------------------------------------------------------
# AST for pure lambda terms:
#   ("var", name)
#   ("lam", param, body)
#   ("app", fn, arg)
# ---------------------------------------------------------------------------

def Var(x):
    return ("var", x)


def Lam(x, b):
    return ("lam", x, b)


def App(f, a):
    return ("app", f, a)


def Apps(f, *args):
    res = f
    for a in args:
        res = App(res, a)
    return res


def Lams(params, body):
    res = body
    for p in reversed(params):
        res = Lam(p, res)
    return res


def fv(t):
    tag = t[0]
    if tag == "var":
        return {t[1]}
    if tag == "lam":
        return fv(t[2]) - {t[1]}
    return fv(t[1]) | fv(t[2])


def all_vars(t):
    tag = t[0]
    if tag == "var":
        return {t[1]}
    if tag == "lam":
        return {t[1]} | all_vars(t[2])
    return all_vars(t[1]) | all_vars(t[2])


def size(t):
    tag = t[0]
    if tag == "var":
        return 1
    if tag == "lam":
        return 1 + size(t[2])
    return 1 + size(t[1]) + size(t[2])


def fresh(base, avoid):
    if base not in avoid:
        return base
    k = 0
    while f"{base}_{k}" in avoid:
        k += 1
    return f"{base}_{k}"


def subst(t, x, s):
    """Capture-avoiding substitution t[s / x]."""
    tag = t[0]
    if tag == "var":
        return s if t[1] == x else t
    if tag == "lam":
        p, b = t[1], t[2]
        if p == x:
            return t
        fvs = fv(s)
        if p in fvs:
            np = fresh(p, fv(b) | fvs | {x})
            b = subst(b, p, Var(np))
            return Lam(np, subst(b, x, s))
        return Lam(p, subst(b, x, s))
    return App(subst(t[1], x, s), subst(t[2], x, s))


def multi_subst(t, mapping):
    """Simultaneous capture-avoiding substitution."""
    tag = t[0]
    if tag == "var":
        return mapping.get(t[1], t)
    if tag == "lam":
        p, b = t[1], t[2]
        sub_map = {k: v for k, v in mapping.items() if k != p}
        fvs = set()
        for v in sub_map.values():
            fvs |= fv(v)
        if p in fvs:
            np = fresh(p, fv(b) | fvs | set(sub_map.keys()))
            b = subst(b, p, Var(np))
            return Lam(np, multi_subst(b, sub_map))
        return Lam(p, multi_subst(b, sub_map))
    return App(multi_subst(t[1], mapping), multi_subst(t[2], mapping))


def to_debruijn(t, env=()):
    tag = t[0]
    if tag == "var":
        name = t[1]
        if name in env:
            return ("bvar", env.index(name))
        return ("fvar", name)
    if tag == "lam":
        return ("lam", to_debruijn(t[2], (t[1],) + env))
    return ("app", to_debruijn(t[1], env), to_debruijn(t[2], env))


def alpha_eq(t1, t2):
    return to_debruijn(t1) == to_debruijn(t2)


def beta_step(t):
    """Leftmost-outermost single beta step. Returns (new_t, changed)."""
    tag = t[0]
    if tag == "var":
        return t, False
    if tag == "lam":
        nb, ch = beta_step(t[2])
        return Lam(t[1], nb), ch
    f, a = t[1], t[2]
    if f[0] == "lam":
        return subst(f[2], f[1], a), True
    nf, ch = beta_step(f)
    if ch:
        return App(nf, a), True
    na, ch = beta_step(a)
    return App(f, na), ch


def eta_step(t):
    """Single eta-reduction step anywhere. Returns (new_t, changed)."""
    tag = t[0]
    if tag == "var":
        return t, False
    if tag == "lam":
        p, b = t[1], t[2]
        if b[0] == "app" and b[2] == Var(p) and p not in fv(b[1]):
            return b[1], True
        nb, ch = eta_step(b)
        return Lam(p, nb), ch
    nf, ch = eta_step(t[1])
    if ch:
        return App(nf, t[2]), True
    na, ch = eta_step(t[2])
    return App(t[1], na), ch


def is_beta_normal(t):
    _, ch = beta_step(t)
    return not ch


def is_eta_normal(t):
    _, ch = eta_step(t)
    return not ch


def norm_beta(t, limit=500):
    cur = t
    for _ in range(limit):
        nxt, ch = beta_step(cur)
        if not ch:
            return cur
        cur = nxt
    raise RuntimeError("beta normalization did not terminate")


def norm_beta_eta(t, limit=500):
    cur = t
    for _ in range(limit):
        nxt, ch = beta_step(cur)
        if ch:
            cur = nxt
            continue
        nxt, ch = eta_step(cur)
        if ch:
            cur = nxt
            continue
        return cur
    raise RuntimeError("beta-eta normalization did not terminate")


# ---------------------------------------------------------------------------
# System F types & Pistone's H_sigma, K_sigma
#   ("tvar", name)
#   ("arr", dom, cod)
#   ("all", tvar, body)
# ---------------------------------------------------------------------------

def TVar(z):
    return ("tvar", z)


def Arr(a, b):
    return ("arr", a, b)


def All(z, b):
    return ("all", z, b)


def f_name(z):
    return f"f_{z}"


def arrow_comb(T, U):
    # (T => U) = lambda x. lambda y. U (x (T y))
    return Lam("x", Lam("y", App(U, App(Var("x"), App(T, Var("y"))))))


def H_term(ty):
    tag = ty[0]
    if tag == "tvar":
        return Lam("x", App(Var(f_name(ty[1])), Var("x")))
    if tag == "arr":
        return arrow_comb(K_term(ty[1]), H_term(ty[2]))
    return subst(H_term(ty[2]), f_name(ty[1]), Lam("x", Var("x")))


def K_term(ty):
    tag = ty[0]
    if tag == "tvar":
        return Lam("x", Var("x"))
    if tag == "arr":
        return arrow_comb(H_term(ty[1]), K_term(ty[2]))
    return subst(K_term(ty[2]), f_name(ty[1]), Lam("x", Var("x")))


# ---------------------------------------------------------------------------
# Reader encoding Q_i and exact normal-form image theta*
# ---------------------------------------------------------------------------

def make_Q(fvars, i_idx, m):
    g_names = [f"g_{k}" for k in range(len(fvars))]
    h_names = [f"h_{k}" for k in range(m)]
    gh = g_names + h_names
    body = App(Var(g_names[i_idx]), Apps(Var("z"), *(Var(v) for v in gh)))
    return Lam("z", Lams(gh, body))


def flatten_app(t):
    args = []
    cur = t
    while cur[0] == "app":
        args.append(cur[2])
        cur = cur[1]
    args.reverse()
    return cur, args


def theta_star(t, fvars, m):
    """Exact normal-form image theta*(t) from Step 3 of PROOF.md."""
    fset = set(fvars)
    g_names = [f"g_{k}" for k in range(len(fvars))]
    h_names = [f"h_{k}" for k in range(m)]
    gh = g_names + h_names
    avoid = all_vars(t) | fset | set(gh) | {"z"}

    def go(node):
        if node[0] == "var":
            v = node[1]
            if v in fset:
                idx = fvars.index(v)
                return Lam("z", Lams(gh, App(Var(g_names[idx]), Apps(Var("z"), *(Var(w) for w in gh)))))
            return node
        if node[0] == "lam":
            p, b = node[1], node[2]
            if p in fset or p in gh or p == "z":
                np = fresh(p, avoid)
                avoid.add(np)
                b = subst(b, p, Var(np))
                p = np
            return Lam(p, go(b))
        head, args = flatten_app(node)
        assert head[0] == "var", f"expected beta-normal term, got head {head}"
        if head[1] in fset:
            assert len(args) == 1, f"expected f_i applied to 1 arg, got {len(args)}"
            idx = fvars.index(head[1])
            u_star = go(args[0])
            return Lams(gh, App(Var(g_names[idx]), Apps(u_star, *(Var(w) for w in gh))))
        return Apps(head, *(go(a) for a in args))

    return go(t)


def check_theta_properties(t, fvars, m, label):
    q_map = {fv_name: make_Q(fvars, i, m) for i, fv_name in enumerate(fvars)}
    ts = theta_star(t, fvars, m)
    assert is_beta_normal(ts), f"{label}: theta* not beta-normal"
    assert is_eta_normal(ts), f"{label}: theta* not eta-normal"
    assert fv(ts) == fv(t) - set(fvars), f"{label}: FV mismatch"
    nb = norm_beta(multi_subst(t, q_map))
    assert alpha_eq(nb, ts), f"{label}: nf_beta(theta(t)) != theta*(t)"
    return ts


def main():
    # 1. Remark 6.11 (p. 6:41): M = lambda x y. x y at (forall Y. Y -> Y) -> (Z -> Z)
    ty_rem = Arr(All("Y", Arr(TVar("Y"), TVar("Y"))), Arr(TVar("Z"), TVar("Z")))
    M_rem = Lam("x", Lam("y", App(Var("x"), Var("y"))))
    A1 = norm_beta_eta(App(H_term(ty_rem), M_rem))
    B1 = norm_beta_eta(App(K_term(ty_rem), M_rem))
    assert not alpha_eq(A1, B1)
    m1 = size(A1) + size(B1) + 1
    tsA1 = check_theta_properties(A1, ["f_Z"], m1, "rem_6_11_A")
    tsB1 = check_theta_properties(B1, ["f_Z"], m1, "rem_6_11_B")
    assert not alpha_eq(tsA1, tsB1)

    # 2. Higher-order non-positive term: M = lambda x y. x (x y)
    M_dbl = Lam("x", Lam("y", App(Var("x"), App(Var("x"), Var("y")))))
    A2 = norm_beta_eta(App(H_term(ty_rem), M_dbl))
    B2 = norm_beta_eta(App(K_term(ty_rem), M_dbl))
    assert not alpha_eq(A2, B2)
    m2 = size(A2) + size(B2) + 1
    assert not alpha_eq(
        check_theta_properties(A2, ["f_Z"], m2, "dbl_A"),
        check_theta_properties(B2, ["f_Z"], m2, "dbl_B"),
    )

    # 3. Non-positive callback term: (forall W. ((W->W)->W)->W) -> (Z->Z)
    ty_cb = Arr(All("W", Arr(Arr(Arr(TVar("W"), TVar("W")), TVar("W")), TVar("W"))), Arr(TVar("Z"), TVar("Z")))
    M_cb = Lam("x", Lam("y", App(Var("x"), Lam("h", App(Var("h"), Var("y"))))))
    A3 = norm_beta_eta(App(H_term(ty_cb), M_cb))
    B3 = norm_beta_eta(App(K_term(ty_cb), M_cb))
    assert not alpha_eq(A3, B3)
    m3 = size(A3) + size(B3) + 1
    assert not alpha_eq(
        check_theta_properties(A3, ["f_Z"], m3, "cb_A"),
        check_theta_properties(B3, ["f_Z"], m3, "cb_B"),
    )

    # 4. Church numerals c_0..c_4 at Nat = forall Z. (Z -> Z) -> (Z -> Z)
    #    Test before setting f_Z := id (i.e. at (Z -> Z) -> (Z -> Z)) — all dinatural!
    ty_nat_body = Arr(Arr(TVar("Z"), TVar("Z")), Arr(TVar("Z"), TVar("Z")))
    for k in range(5):
        body = Var("y")
        for _ in range(k):
            body = App(Var("x"), body)
        ck = Lam("x", Lam("y", body))
        Ak = norm_beta_eta(App(H_term(ty_nat_body), ck))
        Bk = norm_beta_eta(App(K_term(ty_nat_body), ck))
        assert alpha_eq(Ak, Bk)
        mk = size(Ak) + size(Bk) + 1
        assert alpha_eq(
            check_theta_properties(Ak, ["f_Z"], mk, f"church_{k}_A"),
            check_theta_properties(Bk, ["f_Z"], mk, f"church_{k}_B"),
        )

    # 5. Two free type variables Z1, Z2:
    #    (a) Order swap f_1(f_2 x) vs f_2(f_1 x) separated by distinct g_0, g_1
    t_12 = Lam("x", App(Var("f_1"), App(Var("f_2"), Var("x"))))
    t_21 = Lam("x", App(Var("f_2"), App(Var("f_1"), Var("x"))))
    m_12 = size(t_12) + size(t_21) + 1
    # Note: for typing validity with distinct X_1, Y_1, X_2, Y_2, also test valid
    # 2-variable non-positive term (forall W. W -> W) -> (Z1 -> Z2 -> Z1)
    # and unapplied f_1, f_2!
    ty_2v = Arr(All("W", Arr(TVar("W"), TVar("W"))), Arr(TVar("Z1"), Arr(TVar("Z2"), TVar("Z1"))))
    M_2v = Lam("x", Lam("a", Lam("b", App(Var("x"), Var("a")))))
    A5 = norm_beta_eta(App(H_term(ty_2v), M_2v))
    B5 = norm_beta_eta(App(K_term(ty_2v), M_2v))
    assert not alpha_eq(A5, B5)
    m5 = size(A5) + size(B5) + 1
    assert not alpha_eq(
        check_theta_properties(A5, ["f_Z1", "f_Z2"], m5, "2var_A"),
        check_theta_properties(B5, ["f_Z1", "f_Z2"], m5, "2var_B"),
    )
    # Also test unapplied f_Z1, f_Z2 directly in norm_beta(multi_subst(...))
    u_app_1 = Lam("k", Apps(Var("k"), Var("f_Z1"), Var("f_Z2")))
    u_app_2 = Lam("k", Apps(Var("k"), Var("f_Z2"), Var("f_Z1")))
    mu = size(u_app_1) + size(u_app_2) + 1
    assert not alpha_eq(
        check_theta_properties(u_app_1, ["f_Z1", "f_Z2"], mu, "unapp_1"),
        check_theta_properties(u_app_2, ["f_Z1", "f_Z2"], mu, "unapp_2"),
    )
    # Check distinct g_0, g_1 directly on raw Q substitution for f_1(f_2 x) vs f_2(f_1 x)
    q_map_2 = {"f_1": make_Q(["f_1", "f_2"], 0, m_12), "f_2": make_Q(["f_1", "f_2"], 1, m_12)}
    assert not alpha_eq(
        norm_beta(multi_subst(t_12, q_map_2)),
        norm_beta(multi_subst(t_21, q_map_2)),
    )

    # 6. Eta-equivalent boundary: lambda y. f_Z y vs f_Z (same theta* image!)
    e1 = Lam("y", App(Var("f_Z"), Var("y")))
    e2 = Var("f_Z")
    assert alpha_eq(norm_beta_eta(e1), norm_beta_eta(e2))
    me = size(e1) + size(e2) + 1
    assert alpha_eq(
        check_theta_properties(e1, ["f_Z"], me, "eta_1"),
        check_theta_properties(e2, ["f_Z"], me, "eta_2"),
    )

    # 7. Padding necessity witness: beta-eta-normal A = lambda w y. y (w y), B = f_Z
    #    Collide at m = 0; separate at m = size(A) + size(B) + 1 (leading lambdas 2 vs 2 + m)!
    def lead_lams(t):
        return 1 + lead_lams(t[2]) if t[0] == "lam" else 0

    pA = Lam("w", Lam("y", App(Var("y"), App(Var("w"), Var("y")))))
    pB = Var("f_Z")
    assert is_beta_normal(pA) and is_eta_normal(pA)
    assert is_beta_normal(pB) and is_eta_normal(pB)
    assert not alpha_eq(pA, pB)
    q0 = {"f_Z": make_Q(["f_Z"], 0, 0)}
    assert alpha_eq(norm_beta(multi_subst(pA, q0)), norm_beta(multi_subst(pB, q0)))
    mp = size(pA) + size(pB) + 1
    ts_pA = check_theta_properties(pA, ["f_Z"], mp, "pad_A")
    ts_pB = check_theta_properties(pB, ["f_Z"], mp, "pad_B")
    assert lead_lams(ts_pA) == 2 and lead_lams(ts_pB) == 2 + mp
    assert not alpha_eq(ts_pA, ts_pB)

    print(
        "ALL CHECKS PASSED: rem_6_11, dbl, cb, church_0..4, 2var, unapplied, "
        "order_swap, eta_boundary, padding_necessity"
    )


if __name__ == "__main__":
    main()
