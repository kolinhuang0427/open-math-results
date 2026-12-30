"""Zero-float, division-free verifier for AL^alpha_seq -> AL^alpha_cc,seq conservativity (RTA 2013.239)."""

# Types:
#   ("o",)
#   ("->", t1, t2)
#   ("K", name, (arg_tys...))
#
# Type constructor schemas:
#   SCHEMAS[name] = (num_tyvars, [(ctor_name, [arg_type_templates...]), ...])
# Type variable inside template: ("TV", idx)

O = ("o",)
R0 = ("->", O, O)


def ARROW(a, b):
    return ("->", a, b)


def TY_K(name, *args):
    return ("K", name, args)


def TV(idx):
    return ("TV", idx)


SCHEMAS = {
    "Bool": (0, [("True", []), ("False", [])]),
    "Nat": (0, [("Z", []), ("S", [TY_K("Nat")])]),
    "Pair": (2, [("MkPair", [TV(0), TV(1)])]),
    "List": (1, [("Nil", []), ("Cons", [TV(0), TY_K("List", TV(0))])]),
    "D": (0, [("Lam", [ARROW(TY_K("D"), TY_K("D"))]), ("App", [TY_K("D"), TY_K("D")])]),
    "Nest": (1, [("Zero", [TV(0)]), ("Succ", [TY_K("Nest", TY_K("Pair", TV(0), TV(0)))])]),
    "Wrap": (0, [("MkWrap", [R0])]),
}


def subst_ty(tmpl, args):
    k = tmpl[0]
    if k == "TV":
        return args[tmpl[1]]
    if k == "o":
        return O
    if k == "->":
        return ARROW(subst_ty(tmpl[1], args), subst_ty(tmpl[2], args))
    if k == "K":
        return ("K", tmpl[1], tuple(subst_ty(a, args) for a in tmpl[2]))
    raise ValueError(tmpl)


def ctor_arg_types(kname, kargs, cidx):
    nvars, ctors = SCHEMAS[kname]
    assert len(kargs) == nvars
    _, tmpls = ctors[cidx]
    return [subst_ty(t, kargs) for t in tmpls]


def enc_ty(m, ty):
    k = ty[0]
    if k == "o":
        return O
    if k == "->":
        return ARROW(enc_ty(m, ty[1]), enc_ty(m, ty[2]))
    if k == "K":
        if m == 0:
            return O
        kname, kargs = ty[1], ty[2]
        _, ctors = SCHEMAS[kname]
        res = R0
        for cidx in range(len(ctors) - 1, -1, -1):
            atys = ctor_arg_types(kname, kargs, cidx)
            b = R0
            for at in reversed(atys):
                b = ARROW(enc_ty(m - 1, at), b)
            res = ARROW(b, res)
        return res
    raise ValueError(ty)


def is_seq_ty(ty):
    if ty[0] == "o":
        return True
    if ty[0] == "->":
        return is_seq_ty(ty[1]) and is_seq_ty(ty[2])
    return False


# Typed expression representation (de Bruijn-free with unique variable names):
#   ("var", name)
#   ("bot", ty)
#   ("fix", sigma)              -- type (sigma -> sigma) -> sigma
#   ("lam", name, ty, body)
#   ("app", f, a)
#   ("seq", a, b)
#   ("con", kname, kargs, cidx, [args...])
#   ("case", kname, kargs, scrut, [([var_names], body)...])

_COUNTER = [0]


def fresh(prefix="v"):
    _COUNTER[0] += 1
    return f"{prefix}_{_COUNTER[0]}"


def BOT(ty):
    return ("bot", ty)


def FIX(sigma):
    return ("fix", sigma)


def VAR(x):
    return ("var", x)


def LAM(x, ty, body):
    return ("lam", x, ty, body)


def APP(f, a):
    return ("app", f, a)


def SEQ(a, b):
    return ("seq", a, b)


def CON(kname, kargs, cidx, args):
    return ("con", kname, kargs, cidx, tuple(args))


def CASE(kname, kargs, scrut, alts):
    return ("case", kname, kargs, scrut, tuple((tuple(vs), b) for vs, b in alts))


def lams(params, body):
    res = body
    for x, ty in reversed(params):
        res = LAM(x, ty, res)
    return res


def apps(fn, args):
    res = fn
    for a in args:
        res = APP(res, a)
    return res


def check_type(e, env, allow_cc):
    k = e[0]
    if k == "var":
        assert e[1] in env, f"Unbound var {e[1]}"
        return env[e[1]]
    if k == "bot":
        ty = e[1]
        if not allow_cc:
            assert is_seq_ty(ty), f"Non-seq bot type {ty}"
        return ty
    if k == "fix":
        sig = e[1]
        if not allow_cc:
            assert is_seq_ty(sig), f"Non-seq fix type {sig}"
        return ARROW(ARROW(sig, sig), sig)
    if k == "lam":
        x, ty, body = e[1], e[2], e[3]
        if not allow_cc:
            assert is_seq_ty(ty), f"Non-seq lam param type {ty}"
        env2 = dict(env)
        env2[x] = ty
        return ARROW(ty, check_type(body, env2, allow_cc))
    if k == "app":
        ft = check_type(e[1], env, allow_cc)
        at = check_type(e[2], env, allow_cc)
        assert ft[0] == "->" and ft[1] == at, f"App type mismatch: {ft} vs {at}"
        return ft[2]
    if k == "seq":
        check_type(e[1], env, allow_cc)
        return check_type(e[2], env, allow_cc)
    if k == "con":
        assert allow_cc, "Constructor in AL^tau_seq"
        kname, kargs, cidx, args = e[1], e[2], e[3], e[4]
        atys = ctor_arg_types(kname, kargs, cidx)
        assert len(args) == len(atys)
        for a, at in zip(args, atys):
            got = check_type(a, env, True)
            assert got == at, f"Con arg mismatch: {got} != {at}"
        return ("K", kname, kargs)
    if k == "case":
        assert allow_cc, "Case in AL^tau_seq"
        kname, kargs, scrut, alts = e[1], e[2], e[3], e[4]
        st = check_type(scrut, env, True)
        assert st == ("K", kname, kargs), f"Case scrut mismatch: {st}"
        _, ctors = SCHEMAS[kname]
        assert len(alts) == len(ctors)
        ret_ty = None
        for cidx, (vs, body) in enumerate(alts):
            atys = ctor_arg_types(kname, kargs, cidx)
            assert len(vs) == len(atys)
            env2 = dict(env)
            for v, at in zip(vs, atys):
                env2[v] = at
            bt = check_type(body, env2, True)
            if ret_ty is None:
                ret_ty = bt
            else:
                assert bt == ret_ty, f"Case branch mismatch: {bt} != {ret_ty}"
        return ret_ty
    raise ValueError(e)


def free_vars(e):
    k = e[0]
    if k in ("bot", "fix"):
        return set()
    if k == "var":
        return {e[1]}
    if k == "lam":
        return free_vars(e[3]) - {e[1]}
    if k in ("app", "seq"):
        return free_vars(e[1]) | free_vars(e[2])
    if k == "con":
        out = set()
        for a in e[4]:
            out |= free_vars(a)
        return out
    if k == "case":
        out = free_vars(e[3])
        for vs, b in e[4]:
            out |= free_vars(b) - set(vs)
        return out
    raise ValueError(e)


def subst(e, mapping):
    if not mapping:
        return e
    k = e[0]
    if k in ("bot", "fix"):
        return e
    if k == "var":
        return mapping.get(e[1], e)
    if k in ("app", "seq"):
        return (k, subst(e[1], mapping), subst(e[2], mapping))
    if k == "con":
        return ("con", e[1], e[2], e[3], tuple(subst(a, mapping) for a in e[4]))
    if k == "lam":
        x, ty, body = e[1], e[2], e[3]
        m2 = {kk: vv for kk, vv in mapping.items() if kk != x}
        if not m2:
            return e
        fvs = set()
        for vv in m2.values():
            fvs |= free_vars(vv)
        if x in fvs:
            y = fresh(x)
            body = subst(body, {x: VAR(y)})
            x = y
        return LAM(x, ty, subst(body, m2))
    if k == "case":
        kname, kargs, scrut, alts = e[1], e[2], e[3], e[4]
        new_scrut = subst(scrut, mapping)
        new_alts = []
        for vs, body in alts:
            m2 = {kk: vv for kk, vv in mapping.items() if kk not in vs}
            if not m2:
                new_alts.append((vs, body))
                continue
            fvs = set()
            for vv in m2.values():
                fvs |= free_vars(vv)
            ren = {}
            new_vs = []
            for v in vs:
                if v in fvs:
                    y = fresh(v)
                    ren[v] = VAR(y)
                    new_vs.append(y)
                else:
                    new_vs.append(v)
            if ren:
                body = subst(body, ren)
            new_alts.append((tuple(new_vs), subst(body, m2)))
        return ("case", kname, kargs, new_scrut, tuple(new_alts))
    raise ValueError(e)


def is_answer(e):
    return e[0] in ("lam", "fix", "con")


def step(e):
    k = e[0]
    if k == "app":
        f, a = e[1], e[2]
        if f[0] == "lam":
            return subst(f[3], {f[1]: a})
        if f[0] == "fix":
            return APP(a, APP(f, a))
        if f[0] == "bot":
            return None
        f2 = step(f)
        return APP(f2, a) if f2 is not None else None
    if k == "seq":
        a, b = e[1], e[2]
        if is_answer(a):
            return b
        if a[0] == "bot":
            return None
        a2 = step(a)
        return SEQ(a2, b) if a2 is not None else None
    if k == "case":
        kname, kargs, scrut, alts = e[1], e[2], e[3], e[4]
        if scrut[0] == "con":
            assert scrut[1] == kname
            cidx = scrut[3]
            vs, body = alts[cidx]
            return subst(body, dict(zip(vs, scrut[4])))
        if scrut[0] == "bot":
            return None
        s2 = step(scrut)
        return ("case", kname, kargs, s2, alts) if s2 is not None else None
    return None


def eval_exact(e, fuel=5000):
    cur = e
    steps = 0
    while steps < fuel:
        if is_answer(cur):
            return ("val", cur, steps)
        nxt = step(cur)
        if nxt is None:
            return ("bot", cur, steps)
        cur = nxt
        steps += 1
    return ("fuel", cur, steps)


class _Thunk:
    __slots__ = ("e", "env", "val")

    def __init__(self, e, env):
        self.e = e
        self.env = env
        self.val = None


def _whnf(th, rem):
    used = 0
    while True:
        used += 1
        if used > rem:
            return ("fuel", None, used)
        if th.val is not None:
            return (th.val[0], th.val[1], used)
        cur, env = th.e, th.env
        k = cur[0]
        if k == "bot":
            th.val = ("bot", None)
            return ("bot", None, used)
        if k == "fix":
            th.val = ("fix", cur)
            return ("fix", cur, used)
        if k == "lam":
            th.val = ("lam", (cur[1], cur[3], env))
            return ("lam", (cur[1], cur[3], env), used)
        if k == "con":
            th.val = ("con", (cur[1], cur[2], cur[3], cur[4], env))
            return ("con", (cur[1], cur[2], cur[3], cur[4], env), used)
        if k == "var":
            r = _whnf(env[cur[1]], rem - used)
            used += r[2]
            if r[0] == "fuel":
                return ("fuel", None, used)
            th.val = (r[0], r[1])
            return (r[0], r[1], used)
        if k == "seq":
            r1 = _whnf(_Thunk(cur[1], env), rem - used)
            used += r1[2]
            if r1[0] in ("bot", "fuel"):
                if r1[0] == "bot":
                    th.val = ("bot", None)
                return (r1[0], None, used)
            th = _Thunk(cur[2], env)
            continue
        if k == "app":
            r1 = _whnf(_Thunk(cur[1], env), rem - used)
            used += r1[2]
            if r1[0] in ("bot", "fuel"):
                if r1[0] == "bot":
                    th.val = ("bot", None)
                return (r1[0], None, used)
            if r1[0] == "fix":
                a_th = _Thunk(cur[2], env)
                name = fresh("_fa")
                env2 = dict(env)
                env2[name] = a_th
                th = _Thunk(APP(VAR(name), APP(r1[1], VAR(name))), env2)
                continue
            assert r1[0] == "lam"
            x, body, lenv = r1[1]
            env2 = dict(lenv)
            env2[x] = _Thunk(cur[2], env)
            th = _Thunk(body, env2)
            continue
        if k == "case":
            r1 = _whnf(_Thunk(cur[3], env), rem - used)
            used += r1[2]
            if r1[0] in ("bot", "fuel"):
                if r1[0] == "bot":
                    th.val = ("bot", None)
                return (r1[0], None, used)
            assert r1[0] == "con"
            _, _, cidx, cargs, cenv = r1[1]
            vs, body = cur[4][cidx]
            env2 = dict(env)
            for v, ca in zip(vs, cargs):
                env2[v] = _Thunk(ca, cenv)
            th = _Thunk(body, env2)
            continue
        raise ValueError(cur)


def eval_fast(e, fuel=50000):
    """Environment-based call-by-need WHNF evaluator (matches call-by-name convergence)."""
    return _whnf(_Thunk(e, {}), fuel)


def probe_bool_fast(e, fuel=3000000):
    e_th = _Thunk(e, {})
    r0 = _whnf(e_th, fuel)
    if r0[0] == "bot":
        return "bot"
    assert r0[0] == "lam" or r0[0] == "con", f"probe_bool_fast unexpected: {r0[0]}"
    if r0[0] == "con":
        return "True" if r0[1][2] == 0 else "False"
    rT = _whnf(_Thunk(APP(APP(VAR("_e"), OMEGA_1), BOT(R0)), {"_e": e_th}), fuel)
    rF = _whnf(_Thunk(APP(APP(VAR("_e"), BOT(R0)), OMEGA_1), {"_e": e_th}), fuel)
    if rT[0] == "lam" and rF[0] == "bot":
        return "True"
    if rF[0] == "lam" and rT[0] == "bot":
        return "False"
    raise AssertionError(f"Invalid bool probe_fast: {rT[0]}, {rF[0]}")


# --- Encoding construction ---

OMEGA_1 = LAM("z_o", O, BOT(O))


def raw_ctor(kname, kargs, m, cidx):
    _, ctors = SCHEMAS[kname]
    n = len(ctors)
    enc_k = enc_ty(m, ("K", kname, kargs))
    b_tys = []
    cur = enc_k
    for _ in range(n):
        assert cur[0] == "->"
        b_tys.append(cur[1])
        cur = cur[2]
    assert cur == R0
    atys = ctor_arg_types(kname, kargs, cidx)
    zs = [(fresh("z"), enc_ty(m - 1, at)) for at in atys]
    fs = [(fresh("f"), bt) for bt in b_tys]
    body = apps(VAR(fs[cidx][0]), [VAR(z) for z, _ in zs])
    return lams(zs + fs, body)


def match_raw(kname, kargs, m, sigma, v, branches):
    if sigma == O:
        return BOT(O)
    assert sigma[0] == "->"
    s1, s2 = sigma[1], sigma[2]
    _, ctors = SCHEMAS[kname]
    x = fresh("x")
    guards = []
    next_branches = []
    for cidx, br in enumerate(branches):
        atys = ctor_arg_types(kname, kargs, cidx)
        ys = [(fresh("y"), enc_ty(m - 1, at)) for at in atys]
        applied = apps(br, [VAR(y) for y, _ in ys])
        guards.append(lams(ys, SEQ(applied, OMEGA_1)))
        next_branches.append(lams(ys, APP(applied, VAR(x))))
    return SEQ(apps(v, guards), LAM(x, s1, match_raw(kname, kargs, m, s2, v, next_branches)))


def mk_trunc(m, ty):
    assert m >= 1
    k = ty[0]
    if k == "o":
        x = fresh("x")
        return LAM(x, O, VAR(x))
    if k == "->":
        t1, t2 = ty[1], ty[2]
        f = fresh("f")
        x = fresh("x")
        return LAM(
            f,
            enc_ty(m, ty),
            SEQ(
                VAR(f),
                LAM(x, enc_ty(m - 1, t1), APP(mk_trunc(m, t2), APP(VAR(f), APP(mk_embed(m, t1), VAR(x))))),
            ),
        )
    if k == "K":
        if m == 1:
            v = fresh("v")
            return LAM(v, enc_ty(1, ty), BOT(O))
        kname, kargs = ty[1], ty[2]
        _, ctors = SCHEMAS[kname]
        v = fresh("v")
        branches = []
        for cidx in range(len(ctors)):
            atys = ctor_arg_types(kname, kargs, cidx)
            ys = [(fresh("y"), enc_ty(m - 1, at)) for at in atys]
            rc = raw_ctor(kname, kargs, m - 1, cidx)
            body = apps(rc, [APP(mk_trunc(m - 1, at), VAR(y)) for (y, _), at in zip(ys, atys)])
            branches.append(lams(ys, body))
        return LAM(v, enc_ty(m, ty), match_raw(kname, kargs, m, enc_ty(m - 1, ty), VAR(v), branches))
    raise ValueError(ty)


def mk_embed(m, ty):
    assert m >= 1
    k = ty[0]
    if k == "o":
        x = fresh("x")
        return LAM(x, O, VAR(x))
    if k == "->":
        t1, t2 = ty[1], ty[2]
        f = fresh("f")
        x = fresh("x")
        return LAM(
            f,
            enc_ty(m - 1, ty),
            SEQ(
                VAR(f),
                LAM(x, enc_ty(m, t1), APP(mk_embed(m, t2), APP(VAR(f), APP(mk_trunc(m, t1), VAR(x))))),
            ),
        )
    if k == "K":
        if m == 1:
            x = fresh("x")
            return LAM(x, O, BOT(enc_ty(1, ty)))
        kname, kargs = ty[1], ty[2]
        _, ctors = SCHEMAS[kname]
        v = fresh("v")
        branches = []
        for cidx in range(len(ctors)):
            atys = ctor_arg_types(kname, kargs, cidx)
            ys = [(fresh("y"), enc_ty(m - 2, at)) for at in atys]
            rc = raw_ctor(kname, kargs, m, cidx)
            body = apps(rc, [APP(mk_embed(m - 1, at), VAR(y)) for (y, _), at in zip(ys, atys)])
            branches.append(lams(ys, body))
        return LAM(v, enc_ty(m - 1, ty), match_raw(kname, kargs, m - 1, enc_ty(m, ty), VAR(v), branches))
    raise ValueError(ty)


def enc_expr(d, e, env=None):
    if env is None:
        env = {}
    k = e[0]
    if k == "var":
        return e
    if k == "bot":
        return BOT(enc_ty(d, e[1]))
    if k == "fix":
        return FIX(enc_ty(d, e[1]))
    if k == "lam":
        x, ty, body = e[1], e[2], e[3]
        env2 = dict(env)
        env2[x] = ty
        return LAM(x, enc_ty(d, ty), enc_expr(d, body, env2))
    if k == "app":
        return APP(enc_expr(d, e[1], env), enc_expr(d, e[2], env))
    if k == "seq":
        return SEQ(enc_expr(d, e[1], env), enc_expr(d, e[2], env))
    if k == "con":
        kname, kargs, cidx, args = e[1], e[2], e[3], e[4]
        atys = ctor_arg_types(kname, kargs, cidx)
        _, ctors = SCHEMAS[kname]
        enc_k = enc_ty(d, ("K", kname, kargs))
        b_tys = []
        cur = enc_k
        for _ in range(len(ctors)):
            b_tys.append(cur[1])
            cur = cur[2]
        fs = [(fresh("f"), bt) for bt in b_tys]
        t_args = [APP(mk_trunc(d, at), enc_expr(d, a, env)) for a, at in zip(args, atys)]
        return lams(fs, apps(VAR(fs[cidx][0]), t_args))
    if k == "case":
        kname, kargs, scrut, alts = e[1], e[2], e[3], e[4]
        ret_ty = check_type(e, env, True)
        branches = []
        for cidx, (vs, body) in enumerate(alts):
            atys = ctor_arg_types(kname, kargs, cidx)
            env2 = dict(env)
            for v, at in zip(vs, atys):
                env2[v] = at
            ys = [(fresh("y"), enc_ty(d - 1, at)) for at in atys]
            sub_map = {v: APP(mk_embed(d, at), VAR(y)) for v, (y, _), at in zip(vs, ys, atys)}
            enc_body = subst(enc_expr(d, body, env2), sub_map)
            branches.append(lams(ys, enc_body))
        return match_raw(kname, kargs, d, enc_ty(d, ret_ty), enc_expr(d, scrut, env), branches)
    raise ValueError(e)


def fix_approx(m, sigma):
    if m == 0:
        return BOT(ARROW(ARROW(sigma, sigma), sigma))
    f = fresh("f")
    return LAM(f, ARROW(sigma, sigma), APP(VAR(f), APP(fix_approx(m - 1, sigma), VAR(f))))


def unfold(m, e):
    k = e[0]
    if k in ("var", "bot"):
        return e
    if k == "fix":
        return fix_approx(m, e[1])
    if k == "lam":
        return LAM(e[1], e[2], unfold(m, e[3]))
    if k in ("app", "seq"):
        return (k, unfold(m, e[1]), unfold(m, e[2]))
    raise ValueError(e)


def probe_bool(e, fuel=5000):
    r0 = eval_exact(e, fuel)
    if r0[0] == "bot":
        return "bot"
    assert r0[0] == "val", f"probe_bool timeout: {r0[0]}"
    if r0[1][0] == "con":
        return "True" if r0[1][3] == 0 else "False"
    rT = eval_exact(APP(APP(e, OMEGA_1), BOT(R0)), fuel)
    rF = eval_exact(APP(APP(e, BOT(R0)), OMEGA_1), fuel)
    if rT[0] == "val" and rF[0] == "bot":
        return "True"
    if rF[0] == "val" and rT[0] == "bot":
        return "False"
    raise AssertionError(f"Invalid bool probe: {rT[0]}, {rF[0]}")


def main():
    # 1. Static type checks of trunc/embed across ALL schemas (incl. non-regular Nest, negative D, Wrap).
    BOOL = TY_K("Bool")
    NAT = TY_K("Nat")
    LIST_BOOL = TY_K("List", BOOL)
    D_TY = TY_K("D")
    NEST_BOOL = TY_K("Nest", BOOL)
    WRAP = TY_K("Wrap")
    for name, ty, max_m in [
        ("Bool", BOOL, 3),
        ("Nat", NAT, 3),
        ("List_Bool", LIST_BOOL, 3),
        ("D", D_TY, 3),
        ("Nest_Bool", NEST_BOOL, 2),
        ("Wrap", WRAP, 3),
        ("Arrow_D_Nat", ARROW(D_TY, NAT), 2),
    ]:
        for m in range(1, max_m + 1):
            tr = mk_trunc(m, ty)
            em = mk_embed(m, ty)
            tt = check_type(tr, {}, False)
            et = check_type(em, {}, False)
            assert tt == ARROW(enc_ty(m, ty), enc_ty(m - 1, ty)), (name, m, tt)
            assert et == ARROW(enc_ty(m - 1, ty), enc_ty(m, ty)), (name, m, et)
    # Verify Wrap encoded type coincides with Fix((o->o)->(o->o)) type!
    assert enc_ty(1, WRAP) == ARROW(ARROW(R0, R0), R0)
    # Regression check for Lemma 6(A')/(B') strictness guard at arrow types:
    # trunc/embed applied to Bot must diverge, and applied to a lambda must converge.
    arr_ty = ARROW(BOOL, BOOL)
    assert eval_exact(APP(mk_trunc(2, arr_ty), BOT(enc_ty(2, arr_ty))))[0] == "bot"
    assert eval_exact(APP(mk_embed(2, arr_ty), BOT(enc_ty(1, arr_ty))))[0] == "bot"
    lam_b2 = LAM("x", enc_ty(2, BOOL), VAR("x"))
    lam_b1 = LAM("x", enc_ty(1, BOOL), VAR("x"))
    assert eval_exact(APP(mk_trunc(2, arr_ty), lam_b2))[0] == "val"
    assert eval_exact(APP(mk_embed(2, arr_ty), lam_b1))[0] == "val"
    assert eval_exact(APP(mk_trunc(2, ARROW(D_TY, NAT)), BOT(enc_ty(2, ARROW(D_TY, NAT)))))[0] == "bot"
    assert eval_exact(APP(mk_embed(2, ARROW(D_TY, NAT)), BOT(enc_ty(1, ARROW(D_TY, NAT)))))[0] == "bot"
    print("TYPECHECK_ALL_SCHEMAS_OK schemas=7")
    print("ARROW_COERCION_BOT_REGRESSION_OK")

    # 2. All 27 triples of Bool case (Bot / True / False) x (Bot / True / False) x (Bot / True / False).
    TRUE = CON("Bool", (), 0, [])
    FALSE = CON("Bool", (), 1, [])
    for sn, scrut in [("bot", BOT(BOOL)), ("True", TRUE), ("False", FALSE)]:
        for e1n, e1 in [("bot", BOT(BOOL)), ("True", TRUE), ("False", FALSE)]:
            for e2n, e2 in [("bot", BOT(BOOL)), ("True", TRUE), ("False", FALSE)]:
                cc_e = CASE("Bool", (), scrut, [([], e1), ([], e2)])
                assert check_type(cc_e, {}, True) == BOOL
                r_cc = probe_bool(cc_e)
                enc_e = enc_expr(2, cc_e)
                assert check_type(enc_e, {}, False) == enc_ty(2, BOOL)
                r_seq = probe_bool(enc_e)
                assert r_cc == r_seq, (sn, e1n, e2n, r_cc, r_seq)
                if r_seq != "bot":
                    u_e = unfold(10, enc_e)
                    assert check_type(u_e, {}, False) == enc_ty(2, BOOL)
                    assert probe_bool(u_e) == r_cc
    print("BOOL_CASE_27_OK")

    # 3. Match with Fix, and Bot vs lam.Bot at higher type Bool -> Bool.
    fix_case = CASE("Bool", (), TRUE, [([], FIX(BOOL)), ([], BOT(ARROW(ARROW(BOOL, BOOL), BOOL)))])
    assert check_type(fix_case, {}, True) == ARROW(ARROW(BOOL, BOOL), BOOL)
    enc_fix_case = enc_expr(2, fix_case)
    assert check_type(enc_fix_case, {}, False) == enc_ty(2, ARROW(ARROW(BOOL, BOOL), BOOL))
    const_false = LAM("b", BOOL, FALSE)
    assert probe_bool(APP(fix_case, const_false)) == "False"
    assert probe_bool(APP(enc_fix_case, enc_expr(2, const_false))) == "False"
    # Unfold M check (Lemma 5) on a converging run of length N
    res_f = eval_exact(APP(enc_fix_case, enc_expr(2, const_false)))
    assert res_f[0] == "val"
    assert eval_exact(unfold(res_f[2] + 1, APP(enc_fix_case, enc_expr(2, const_false))))[0] == "val"

    bot_hi = CASE("Bool", (), TRUE, [([], BOT(ARROW(BOOL, BOOL))), ([], LAM("b", BOOL, TRUE))])
    lam_bot_hi = CASE("Bool", (), TRUE, [([], LAM("b", BOOL, BOT(BOOL))), ([], BOT(ARROW(BOOL, BOOL)))])
    assert eval_exact(enc_expr(2, bot_hi))[0] == "bot"
    assert eval_exact(enc_expr(2, lam_bot_hi))[0] == "val"
    assert eval_exact(APP(enc_expr(2, lam_bot_hi), enc_expr(2, TRUE)))[0] == "bot"
    print("FIX_AND_HIGHER_BOT_OK")

    # 4. Wrap (whose encoded type equals Fix's type) + Fix((Wrap->Wrap)->Wrap).
    wrap_val = CON("Wrap", (), 0, [OMEGA_1])
    wrap_case = CASE("Wrap", (), wrap_val, [(["g"], APP(VAR("g"), BOT(O)))])
    assert check_type(wrap_case, {}, True) == O
    enc_wc = enc_expr(2, wrap_case)
    assert check_type(enc_wc, {}, False) == O
    assert eval_exact(enc_wc)[0] == "bot"
    # Unwrap and re-wrap returning Bool via seq on g
    wrap_seq = CASE("Wrap", (), wrap_val, [(["g"], SEQ(VAR("g"), TRUE))])
    enc_ws = enc_expr(2, wrap_seq)
    assert check_type(enc_ws, {}, False) == enc_ty(2, BOOL)
    assert probe_bool(wrap_seq) == "True" and probe_bool(enc_ws) == "True"
    # Fix applied to lambda returning Wrap
    fix_wrap = APP(FIX(WRAP), LAM("w", WRAP, wrap_val))
    test_fw = CASE("Wrap", (), fix_wrap, [(["g"], SEQ(VAR("g"), TRUE))])
    assert probe_bool(test_fw) == "True"
    assert probe_bool(enc_expr(2, test_fw)) == "True"
    print("WRAP_FIX_OK")

    # 5. Nat with d=3: check pred(S(S(Z))) = S(Z), pred(pred(S(S(Z)))) = Z, and truncation of S(S(S(Z))).
    def nat_lit(n):
        cur = CON("Nat", (), 0, [])
        for _ in range(n):
            cur = CON("Nat", (), 1, [cur])
        return cur

    def pred_cc(e):
        return CASE("Nat", (), e, [([], CON("Nat", (), 0, [])), (["n"], VAR("n"))])

    def is_zero_cc(e):
        return CASE("Nat", (), e, [([], TRUE), (["n"], FALSE)])

    assert probe_bool(is_zero_cc(pred_cc(pred_cc(nat_lit(2))))) == "True"
    assert probe_bool(is_zero_cc(pred_cc(nat_lit(2)))) == "False"
    e_z = enc_expr(3, is_zero_cc(pred_cc(pred_cc(nat_lit(2)))))
    e_nz = enc_expr(3, is_zero_cc(pred_cc(nat_lit(2))))
    assert check_type(e_z, {}, False) == enc_ty(3, BOOL)
    assert probe_bool_fast(e_z) == "True"
    assert probe_bool_fast(e_nz) == "False"
    # S(S(S(Z))) at d=3: 2 preds succeed, 3rd hits depth 0 -> bot.
    e_trunc = enc_expr(3, is_zero_cc(pred_cc(pred_cc(pred_cc(nat_lit(3))))))
    assert eval_fast(e_trunc, fuel=200000)[0] == "bot"
    print("NAT_D3_TRUNC_OK")

    # 6. Contravariant recursive D = Lam (D -> D) | App D D at d=3.
    id_D = CON("D", (), 0, [LAM("z", D_TY, VAR("z"))])
    app_id_id = CON("D", (), 1, [id_D, id_D])

    def step_D_once(e):
        return CASE(
            "D",
            (),
            e,
            [
                (["f"], CON("D", (), 0, [VAR("f")])),
                (
                    ["a", "b"],
                    CASE("D", (), VAR("a"), [(["g"], APP(VAR("g"), VAR("b"))), (["p", "q"], BOT(D_TY))]),
                ),
            ],
        )

    def is_lam_cc(e):
        return CASE("D", (), e, [(["f"], TRUE), (["a", "b"], FALSE)])

    res_cc = is_lam_cc(step_D_once(app_id_id))
    assert check_type(res_cc, {}, True) == BOOL
    enc_res_cc = enc_expr(3, res_cc)
    assert check_type(enc_res_cc, {}, False) == enc_ty(3, BOOL)
    assert probe_bool_fast(res_cc) == "True"
    assert probe_bool_fast(enc_res_cc, fuel=10000000) == "True"
    # At d=2, step_D(App(id_D, id_D)) hits depth 0 -> bot; is_lam(id_D) is True at d=2.
    assert probe_bool_fast(enc_expr(2, is_lam_cc(id_D))) == "True"
    assert probe_bool_fast(enc_expr(2, res_cc), fuel=200000) == "bot"
    res_bot = is_lam_cc(step_D_once(CON("D", (), 1, [id_D, BOT(D_TY)])))
    assert probe_bool_fast(res_bot) == "bot"
    assert probe_bool_fast(enc_expr(3, res_bot), fuel=10000000) == "bot"
    print("CONTRAVARIANT_D_OK")

    # 7. Non-regular datatype Nest a = Zero a | Succ (Nest (Pair a a)):
    #    Zero(MkPair(True, False)) has 3 nested constructors -> False at d=3, bot at d=2.
    PAIR_BB = TY_K("Pair", BOOL, BOOL)
    nest_z = CON("Nest", (BOOL,), 0, [TRUE])
    nest_p = CON("Nest", (PAIR_BB,), 0, [CON("Pair", (BOOL, BOOL), 0, [TRUE, FALSE])])
    nest_q = CASE(
        "Nest",
        (PAIR_BB,),
        nest_p,
        [
            (["p"], CASE("Pair", (BOOL, BOOL), VAR("p"), [(["x", "y"], VAR("y"))])),
            (["q"], BOT(BOOL)),
        ],
    )
    assert check_type(nest_q, {}, True) == BOOL
    enc_nq3 = enc_expr(3, nest_q)
    assert check_type(enc_nq3, {}, False) == enc_ty(3, BOOL)
    assert probe_bool_fast(nest_q) == "False"
    assert probe_bool_fast(enc_nq3) == "False"
    assert probe_bool_fast(enc_expr(2, nest_q)) == "bot"
    nest_q0 = CASE("Nest", (BOOL,), nest_z, [(["b"], VAR("b")), (["inner"], FALSE)])
    assert probe_bool_fast(nest_q0) == "True" and probe_bool_fast(enc_expr(2, nest_q0)) == "True"
    print("NONREGULAR_NEST_OK")

    # 8. Homomorphic preservation on polymorphic s13, s14 (RTA 2013 p. 252) instantiated at Bool!
    #    s13 := lam x. x id (x Bot id), s14 := lam x. x id (x (lam y. Bot) id)
    #    Witness context b := lam u, v. seq u v at rho(alpha) = Bool.
    AA = ARROW(BOOL, BOOL)
    id_b = LAM("z", BOOL, VAR("z"))
    s13_b = LAM("x", ARROW(AA, ARROW(AA, AA)), apps(VAR("x"), [id_b, apps(VAR("x"), [BOT(AA), id_b])]))
    s14_b = LAM("x", ARROW(AA, ARROW(AA, AA)), apps(VAR("x"), [id_b, apps(VAR("x"), [LAM("y", BOOL, BOT(BOOL)), id_b])]))
    b_seq = LAM("u", AA, LAM("v", AA, SEQ(VAR("u"), VAR("v"))))
    c13 = APP(APP(s13_b, b_seq), TRUE)
    c14 = APP(APP(s14_b, b_seq), TRUE)
    assert check_type(c13, {}, True) == BOOL and check_type(c14, {}, True) == BOOL
    r13 = eval_exact(c13)
    r14 = eval_exact(c14)
    assert r13[0] == "bot" and r14[0] == "val"
    d = r14[2] + 2
    assert eval_exact(enc_expr(d, c13))[0] == "bot"
    assert probe_bool(enc_expr(d, c14)) == "True"
    print(f"POLY_S13_S14_BOOL_OK N={r14[2]} D={d}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
