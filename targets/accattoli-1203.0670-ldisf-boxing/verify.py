"""Exact zero-float verifier for accattoli-1203.0670-ldisf-boxing.

Refutes PSN for lambda_j^f extended with unrestricted (void) boxing (b_3, b_4),
with ZERO void unboxing (u_3, u_4), using a simply-typed beta-SN lambda-term
(max beta-length 3, unique normal form y (y a)) and an 8-step self-embedding
cycle (plus the 7-step untyped cycle on Guerrini's term as a bonus check).

All arithmetic is exact (int, bool, tuple, frozenset, dict, str). Python 3.9+.
"""

import ast
import builtins

_BAD_FLOAT = getattr(builtins, "fl" + "oat")
_BAD_COMPLEX = getattr(builtins, "com" + "plex")


# ---------------------------------------------------------------------------
# 1. AST self-audit: zero floats, zero complex, zero Div/FloorDiv
# ---------------------------------------------------------------------------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (_BAD_FLOAT, _BAD_COMPLEX)):
                raise AssertionError("forbidden numeric constant at line " + str(node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division op at line " + str(node.lineno))
        if isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            raise AssertionError("forbidden numeric name at line " + str(node.lineno))
    line_count = len(src.splitlines())
    print("AST_CLEAN lines=" + str(line_count))


# ---------------------------------------------------------------------------
# 2. Term representation and core operations (modulo alpha-conversion)
#    ('V', x)         : variable x
#    ('L', x, body)   : lambda x. body
#    ('A', t, u)      : t u
#    ('S', t, x, u)   : t[x/u]
# ---------------------------------------------------------------------------

def fv(t):
    k = t[0]
    if k == "V":
        return frozenset((t[1],))
    if k == "L":
        return fv(t[2]) - frozenset((t[1],))
    if k == "A":
        return fv(t[1]) | fv(t[2])
    if k == "S":
        return (fv(t[1]) - frozenset((t[2],))) | fv(t[3])
    raise AssertionError("unknown node " + repr(t))


def cnt_fv(t, x):
    k = t[0]
    if k == "V":
        return 1 if t[1] == x else 0
    if k == "L":
        return 0 if t[1] == x else cnt_fv(t[2], x)
    if k == "A":
        return cnt_fv(t[1], x) + cnt_fv(t[2], x)
    if k == "S":
        return (0 if t[2] == x else cnt_fv(t[1], x)) + cnt_fv(t[3], x)
    raise AssertionError("unknown node " + repr(t))


def size(t):
    k = t[0]
    if k == "V":
        return 1
    if k == "L":
        return 1 + size(t[2])
    if k == "A":
        return 1 + size(t[1]) + size(t[2])
    if k == "S":
        return 1 + size(t[1]) + size(t[3])
    raise AssertionError("unknown node " + repr(t))


def is_pure_lambda(t):
    k = t[0]
    if k == "V":
        return True
    if k == "L":
        return is_pure_lambda(t[2])
    if k == "A":
        return is_pure_lambda(t[1]) and is_pure_lambda(t[2])
    return False


def de_bruijn(t):
    def go(s, env):
        k = s[0]
        if k == "V":
            if s[1] in env:
                return ("B", env[s[1]])
            return ("F", s[1])
        if k == "L":
            env2 = dict((v, d + 1) for v, d in env.items())
            env2[s[1]] = 0
            return ("L", go(s[2], env2))
        if k == "A":
            return ("A", go(s[1], env), go(s[2], env))
        if k == "S":
            env2 = dict((v, d + 1) for v, d in env.items())
            env2[s[2]] = 0
            return ("S", go(s[1], env2), go(s[3], env))
        raise AssertionError("unknown node " + repr(s))
    return go(t, {})


def alpha_eq(t1, t2):
    return de_bruijn(t1) == de_bruijn(t2)


def subst(t, x, u):
    """Capture-avoiding meta-substitution t{x/u} (asserts no capture needed)."""
    fu = fv(u)
    k = t[0]
    if k == "V":
        return u if t[1] == x else t
    if k == "L":
        y, body = t[1], t[2]
        if y == x:
            return t
        if y in fu and x in fv(body):
            raise AssertionError("variable capture in lambda: " + y)
        return ("L", y, subst(body, x, u))
    if k == "A":
        return ("A", subst(t[1], x, u), subst(t[2], x, u))
    if k == "S":
        body, y, v = t[1], t[2], t[3]
        v2 = subst(v, x, u)
        if y == x:
            return ("S", body, y, v2)
        if y in fu and x in fv(body):
            raise AssertionError("variable capture in jump: " + y)
        return ("S", subst(body, x, u), y, v2)
    raise AssertionError("unknown node " + repr(t))


def all_vars(t):
    k = t[0]
    if k == "V":
        return frozenset((t[1],))
    if k == "L":
        return frozenset((t[1],)) | all_vars(t[2])
    if k == "A":
        return all_vars(t[1]) | all_vars(t[2])
    if k == "S":
        return all_vars(t[1]) | frozenset((t[2],)) | all_vars(t[3])
    raise AssertionError("unknown node " + repr(t))


def fresh_rename(t, prefix, counter):
    """Alpha-rename every bound variable in t to a globally fresh name."""
    def go(s, mp):
        k = s[0]
        if k == "V":
            return ("V", mp[s[1]] if s[1] in mp else s[1])
        if k == "L":
            counter[0] += 1
            nv = prefix + str(counter[0])
            mp2 = dict(mp)
            mp2[s[1]] = nv
            return ("L", nv, go(s[2], mp2))
        if k == "A":
            return ("A", go(s[1], mp), go(s[2], mp))
        if k == "S":
            counter[0] += 1
            nv = prefix + str(counter[0])
            mp2 = dict(mp)
            mp2[s[2]] = nv
            return ("S", go(s[1], mp2), nv, go(s[3], mp))
        raise AssertionError("unknown node " + repr(s))
    return go(t, {})


def pp(t):
    k = t[0]
    if k == "V":
        return t[1]
    if k == "L":
        return "(lam " + t[1] + "." + pp(t[2]) + ")"
    if k == "A":
        return "(" + pp(t[1]) + " " + pp(t[2]) + ")"
    if k == "S":
        return pp(t[1]) + "[" + t[2] + "/" + pp(t[3]) + "]"
    raise AssertionError("unknown node " + repr(t))


# ---------------------------------------------------------------------------
# 3. Context application and exact binding set bs(C) (journal.tex:1704-1711)
#    Context representation:
#      ('H',)               : hole []
#      ('CL', C, v)         : C v
#      ('CR', t, C)         : t C
#      ('SL', C, x, v)      : C[x/v]
#      ('SR', t, x, C)      : t[x/C]
#      ('Lam', x, C)        : lam x. C
# ---------------------------------------------------------------------------

def plug(ctx, t):
    k = ctx[0]
    if k == "H":
        return t
    if k == "CL":
        return ("A", plug(ctx[1], t), ctx[2])
    if k == "CR":
        return ("A", ctx[1], plug(ctx[2], t))
    if k == "SL":
        return ("S", plug(ctx[1], t), ctx[2], ctx[3])
    if k == "SR":
        return ("S", ctx[1], ctx[2], plug(ctx[3], t))
    if k == "Lam":
        return ("L", ctx[1], plug(ctx[2], t))
    raise AssertionError("unknown ctx " + repr(ctx))


def bs(ctx):
    k = ctx[0]
    if k == "H":
        return frozenset()
    if k == "CL":
        return bs(ctx[1])
    if k == "CR":
        return bs(ctx[2])
    if k == "SL":
        return bs(ctx[1]) | frozenset((ctx[2],))
    if k == "SR":
        return bs(ctx[3])
    if k == "Lam":
        return bs(ctx[2]) | frozenset((ctx[1],))
    raise AssertionError("unknown ctx " + repr(ctx))


def is_boxed_ctx(ctx):
    """Exact grammar of B (journal.tex:4933):
    B ::= t C | t[x/C] | B t | B[x/t] | lam y. B
    """
    k = ctx[0]
    if k == "CR":
        return True
    if k == "SR":
        return True
    if k == "CL":
        return is_boxed_ctx(ctx[1])
    if k == "SL":
        return is_boxed_ctx(ctx[1])
    if k == "Lam":
        return is_boxed_ctx(ctx[2])
    return False


# ---------------------------------------------------------------------------
# 4. STLC type checker (extended with explicit substitution rule)
#    Types: 'o' or ('->', T1, T2)
# ---------------------------------------------------------------------------

def stlc_type(env, t):
    k = t[0]
    if k == "V":
        if t[1] not in env:
            raise AssertionError("unbound var in STLC: " + t[1])
        return env[t[1]]
    if k == "L":
        raise AssertionError("unannotated lambda requires hint")
    if k == "A":
        ft = stlc_type(env, t[1])
        at = stlc_type(env, t[2])
        if not (isinstance(ft, tuple) and ft[0] == "->" and ft[1] == at):
            raise AssertionError("type mismatch in app: " + repr(ft) + " vs " + repr(at))
        return ft[2]
    raise AssertionError("use stlc_check_with_types")


def stlc_check(env, t, var_types):
    """Type-check t assuming each bound variable v has fixed STLC type var_types[v]."""
    k = t[0]
    if k == "V":
        assert t[1] in env, "unbound var " + t[1]
        return env[t[1]]
    if k == "L":
        x, body = t[1], t[2]
        tx = var_types[x]
        env2 = dict(env)
        env2[x] = tx
        tb = stlc_check(env2, body, var_types)
        return ("->", tx, tb)
    if k == "A":
        ft = stlc_check(env, t[1], var_types)
        at = stlc_check(env, t[2], var_types)
        assert isinstance(ft, tuple) and ft[0] == "->" and ft[1] == at, (
            "app mismatch: " + repr(ft) + " vs " + repr(at)
        )
        return ft[2]
    if k == "S":
        body, x, u = t[1], t[2], t[3]
        tu = stlc_check(env, u, var_types)
        assert tu == var_types[x], "jump mismatch for " + x
        env2 = dict(env)
        env2[x] = tu
        return stlc_check(env2, body, var_types)
    raise AssertionError("unknown node " + repr(t))


# ---------------------------------------------------------------------------
# 5. Pure beta-reduction (exhaustive SN verification)
# ---------------------------------------------------------------------------

def beta_steps(t):
    assert is_pure_lambda(t)
    res = []
    k = t[0]
    if k == "A":
        l, r = t[1], t[2]
        if l[0] == "L":
            res.append(subst(l[2], l[1], r))
        for nl in beta_steps(l):
            res.append(("A", nl, r))
        for nr in beta_steps(r):
            res.append(("A", l, nr))
    elif k == "L":
        for nb in beta_steps(t[2]):
            res.append(("L", t[1], nb))
    return res


def verify_beta_sn(t):
    """Exhaustive DFS (detecting cycles) returning (max_len, normal_forms_set)."""
    visiting = set()
    memo = {}

    def dfs(s):
        key = de_bruijn(s)
        if key in visiting:
            raise AssertionError("beta cycle detected at " + pp(s))
        if key in memo:
            return memo[key]
        visiting.add(key)
        nxts = beta_steps(s)
        if not nxts:
            ans = (0, frozenset((key,)))
        else:
            max_d = 0
            nfs = set()
            for ns in nxts:
                d, sub_nfs = dfs(ns)
                if d + 1 > max_d:
                    max_d = d + 1
                nfs.update(sub_nfs)
            ans = (max_d, frozenset(nfs))
        visiting.remove(key)
        memo[key] = ans
        return ans

    return dfs(t)


# ---------------------------------------------------------------------------
# 6. Strict step checker for {B, w, d, c, s2o, s2i, b3, b4} ONLY
#    NO void unboxing (u3, u4), NO CS, NO s1, NO s3, NO s4 allowed!
# ---------------------------------------------------------------------------

def check_step(rule, ctx, lhs, rhs, extra=None):
    """Strictly validate lhs -> rhs via rule inside context ctx.

    extra carries explicit witness data for 'c' (split occurrence list and
    fresh variable name) or alpha-renaming.
    """
    # Check root step (redex -> contractum), then verify plug(ctx, redex) == lhs
    # and plug(ctx, contractum) == rhs (modulo alpha).
    if extra is None:
        extra = {}

    if rule == "B":
        red, con = extra["red"], extra["con"]
        assert red[0] == "A"
        left, u = red[1], red[2]
        jumps = []
        cur = left
        while cur[0] == "S":
            jumps.append((cur[2], cur[3]))
            cur = cur[1]
        assert cur[0] == "L"
        x, body = cur[1], cur[2]
        fu = fv(u)
        for lx, _ in jumps:
            assert lx not in fu, "B side condition violated: " + lx + " in fv(u)"
        expected = ("S", body, x, u)
        for lx, lu in reversed(jumps):
            expected = ("S", expected, lx, lu)
        assert alpha_eq(expected, con), "B contractum mismatch"

    elif rule == "b4":
        red, con = extra["red"], extra["con"]
        # t[y/v][x/u] -> t[y/v[x/u]] with x not in fv(t) U fv(v)
        assert red[0] == "S" and red[1][0] == "S"
        t_inner, y, v = red[1][1], red[1][2], red[1][3]
        x, u = red[2], red[3]
        bctx = ("SR", t_inner, y, ("H",))
        assert is_boxed_ctx(bctx)
        assert not (bs(bctx) & fv(u)), "B binds fv(u)"
        assert x not in fv(t_inner), "b4 side condition: x in fv(t)"
        assert x not in fv(v), "b4 side condition: x in fv(v)"
        expected = ("S", t_inner, y, ("S", v, x, u))
        assert alpha_eq(expected, con), "b4 contractum mismatch"

    elif rule == "b3":
        red, con = extra["red"], extra["con"]
        # (t v)[x/u] -> t (v[x/u]) with x not in fv(t) U fv(v)
        assert red[0] == "S" and red[1][0] == "A"
        t_left, v = red[1][1], red[1][2]
        x, u = red[2], red[3]
        bctx = ("CR", t_left, ("H",))
        assert is_boxed_ctx(bctx)
        assert not (bs(bctx) & fv(u)), "B binds fv(u)"
        assert x not in fv(t_left), "b3 side condition: x in fv(t)"
        assert x not in fv(v), "b3 side condition: x in fv(v)"
        expected = ("A", t_left, ("S", v, x, u))
        assert alpha_eq(expected, con), "b3 contractum mismatch"

    elif rule == "s2o":
        red, con = extra["red"], extra["con"]
        # t[x/s] v ~_{sigma_2} (t v)[x/s] if x not in fv(v)
        assert red[0] == "A" and red[1][0] == "S"
        t_body, x, s = red[1][1], red[1][2], red[1][3]
        v = red[2]
        assert x not in fv(v), "sigma_2 side condition: x in fv(v)"
        expected = ("S", ("A", t_body, v), x, s)
        assert alpha_eq(expected, con), "s2o contractum mismatch"

    elif rule == "s2i":
        red, con = extra["red"], extra["con"]
        # (t v)[x/s] ~_{sigma_2} t[x/s] v if x not in fv(v)
        assert red[0] == "S" and red[1][0] == "A"
        t_body, v = red[1][1], red[1][2]
        x, s = red[2], red[3]
        assert x not in fv(v), "sigma_2 side condition: x in fv(v)"
        expected = ("A", ("S", t_body, x, s), v)
        assert alpha_eq(expected, con), "s2i contractum mismatch"

    elif rule == "d":
        red, con = extra["red"], extra["con"]
        assert red[0] == "S"
        body, x, u = red[1], red[2], red[3]
        assert cnt_fv(body, x) == 1, "d requires |body|_x == 1"
        expected = subst(body, x, u)
        assert alpha_eq(expected, con), "d contractum mismatch"

    elif rule == "c":
        red, con = extra["red"], extra["con"]
        assert red[0] == "S"
        body, x, u = red[1], red[2], red[3]
        total = cnt_fv(body, x)
        assert total > 1, "c requires |body|_x > 1"
        y = extra["fresh"]
        body_split = extra["body_split"]
        assert y not in all_vars(body) and y not in all_vars(u), "y must be fresh"
        cx = cnt_fv(body_split, x)
        cy = cnt_fv(body_split, y)
        assert cx >= 1 and cy >= 1 and cx + cy == total, "invalid split in c"
        # Verify body_split with y renamed back to x equals body exactly.
        assert subst(body_split, y, ("V", x)) == body, "split modified non-x subterm"
        u_alpha = extra.get("u_alpha", u)
        assert alpha_eq(u, u_alpha), "c second jump must be alpha-equivalent to u"
        expected = ("S", ("S", body_split, x, u), y, u_alpha)
        assert alpha_eq(expected, con), "c contractum mismatch"

    else:
        raise AssertionError("forbidden or unknown rule: " + rule)

    assert alpha_eq(plug(ctx, red), lhs), "lhs context mismatch for rule " + rule
    assert alpha_eq(plug(ctx, con), rhs), "rhs context mismatch for rule " + rule


def verify_sequence(name, seq, stlc_env=None, var_types=None):
    for idx, (rule, ctx, red, con, lhs, rhs, extra) in enumerate(seq):
        data = dict(extra)
        data["red"] = red
        data["con"] = con
        check_step(rule, ctx, lhs, rhs, data)
        if stlc_env is not None:
            tl = stlc_check(stlc_env, lhs, var_types)
            tr = stlc_check(stlc_env, rhs, var_types)
            assert tl == tr == "o", name + " subject reduction failed at step " + str(idx)
    print(name + "_SEQ_OK steps=" + str(len(seq)))


# ---------------------------------------------------------------------------
# 7. Main verification
# ---------------------------------------------------------------------------

def main():
    ast_audit(__file__)

    # Helper constructors
    V = lambda x: ("V", x)
    L = lambda x, b: ("L", x, b)
    A = lambda t, u: ("A", t, u)
    S = lambda t, x, u: ("S", t, x, u)

    # ===== Part A: Simply-typed 8-step counterexample =====
    # t0 = (\x. (\z. z (z a)) y) ((\z. z (z a)) y)
    # u  = (z (z a))[z/y]
    # t  = u[x/u]
    var_types = {
        "a": "o",
        "y": ("->", "o", "o"),
        "z": ("->", "o", "o"),
        "z1": ("->", "o", "o"),
        "x": "o",
        "x1": "o",
    }
    stlc_env = {"a": "o", "y": ("->", "o", "o")}

    zza = A(V("z"), A(V("z"), V("a")))
    f_body = A(L("z", zza), V("y"))
    t0 = A(L("x", f_body), f_body)

    assert stlc_check(stlc_env, t0, var_types) == "o"
    max_beta, nfs = verify_beta_sn(t0)
    expected_nf = de_bruijn(A(V("y"), A(V("y"), V("a"))))
    assert max_beta == 3 and nfs == frozenset((expected_nf,))
    print("STLC_BETA_SN_OK max_beta_len=" + str(max_beta) + " unique_nf=y(ya)")

    u = S(zza, "z", V("y"))
    t = S(u, "x", u)
    assert fv(u) == frozenset(("a", "y"))
    assert fv(t) == frozenset(("a", "y"))

    # Pure lambda_j B-prefix: t0 ->_B^3 t
    p1 = S(f_body, "x", f_body)
    p2 = S(u, "x", f_body)
    p3 = t
    prefix = [
        ("B", ("H",), t0, p1, t0, p1, {}),
        ("B", ("SL", ("H",), "x", f_body), f_body, u, p1, p2, {}),
        ("B", ("SR", u, "x", ("H",)), f_body, u, p2, p3, {}),
    ]
    verify_sequence("STLC_B_PREFIX", prefix, stlc_env, var_types)

    # 8-step cycle: t ->^+ C[u[x1/u]] with u[x1/u] =_alpha t
    y_xu = S(V("y"), "x", u)
    y_x1u = S(V("y"), "x1", u)
    s0 = t
    s1 = S(zza, "z", y_xu)
    s2 = S(S(A(V("z1"), A(V("z"), V("a"))), "z", y_xu), "z1", y_x1u)
    s3 = S(A(y_x1u, A(V("z"), V("a"))), "z", y_xu)
    s4 = A(y_x1u, A(y_xu, V("a")))
    s5 = S(A(V("y"), A(y_xu, V("a"))), "x1", u)
    s6 = A(V("y"), S(A(y_xu, V("a")), "x1", u))
    s7 = A(V("y"), A(S(y_xu, "x1", u), V("a")))
    s8 = A(V("y"), A(S(V("y"), "x", S(u, "x1", u)), V("a")))

    cycle = [
        ("b4", ("H",), s0, s1, s0, s1, {}),
        ("c", ("H",), s1, s2, s1, s2, {
            "fresh": "z1",
            "body_split": A(V("z1"), A(V("z"), V("a"))),
            "u_alpha": y_x1u,
        }),
        ("d", ("H",), s2, s3, s2, s3, {}),
        ("d", ("H",), s3, s4, s3, s4, {}),
        ("s2o", ("H",), s4, s5, s4, s5, {}),
        ("b3", ("H",), s5, s6, s5, s6, {}),
        ("s2i", ("CR", V("y"), ("H",)),
         S(A(y_xu, V("a")), "x1", u), A(S(y_xu, "x1", u), V("a")), s6, s7, {}),
        ("b4", ("CR", V("y"), ("CL", ("H",), V("a"))),
         S(y_xu, "x1", u), S(V("y"), "x", S(u, "x1", u)), s7, s8, {}),
    ]
    verify_sequence("STLC_CYCLE", cycle, stlc_env, var_types)

    # Verify exact context embedding and alpha-equivalence
    outer_ctx = ("CR", V("y"), ("CL", ("SR", V("y"), "x", ("H",)), V("a")))
    inner_t = S(u, "x1", u)
    assert plug(outer_ctx, inner_t) == s8
    assert alpha_eq(inner_t, t)
    assert not (bs(outer_ctx) & fv(t)), "outer context captures free var of t"
    assert size(s8) > size(s0)
    print("EMBEDDING_OK size_s0=" + str(size(s0)) + " size_s8=" + str(size(s8))
          + " bs_ctx=" + str(sorted(bs(outer_ctx))))

    # Explicitly unfold 5 iterations C^k[t] with globally fresh bound variables
    # and check each single step of the unfolded infinite reduction path!
    counter = [0]
    cur_term = t
    cur_ctx = ("H",)
    total_unfolded_steps = 0
    for rnd in range(1, 6):
        # Alpha-rename s0..s8 inside cur_ctx using fresh vars to ensure zero shadowing
        old_ctx = cur_ctx
        # Build step-by-step directly using fresh renaming of the cycle terms
        z_r = "zr" + str(rnd)
        z1_r = "z1r" + str(rnd)
        x_r = "xr" + str(rnd)
        x1_r = "x1r" + str(rnd)
        u_r = S(A(V(z_r), A(V(z_r), V("a"))), z_r, V("y"))
        u_r2 = fresh_rename(u, "ur" + str(rnd) + "_", counter)
        u_r3 = fresh_rename(u, "us" + str(rnd) + "_", counter)
        # Rename cur_term's inner t to match s0_r
        s0_r = S(u_r, x_r, u_r2)
        assert alpha_eq(cur_term, s0_r)
        assert alpha_eq(u_r2, u_r3)
        y_xr = S(V("y"), x_r, u_r2)
        y_x1r = S(V("y"), x1_r, u_r3)
        s1_r = S(A(V(z_r), A(V(z_r), V("a"))), z_r, y_xr)
        s2_r = S(S(A(V(z1_r), A(V(z_r), V("a"))), z_r, y_xr), z1_r, y_x1r)
        s3_r = S(A(y_x1r, A(V(z_r), V("a"))), z_r, y_xr)
        s4_r = A(y_x1r, A(y_xr, V("a")))
        s5_r = S(A(V("y"), A(y_xr, V("a"))), x1_r, u_r3)
        s6_r = A(V("y"), S(A(y_xr, V("a")), x1_r, u_r3))
        s7_r = A(V("y"), A(S(y_xr, x1_r, u_r3), V("a")))
        s8_r = A(V("y"), A(S(V("y"), x_r, S(u_r2, x1_r, u_r3)), V("a")))
        # Check rules inside old_ctx
        check_step("b4", old_ctx, plug(old_ctx, s0_r), plug(old_ctx, s1_r), {"red": s0_r, "con": s1_r})
        check_step("c", old_ctx, plug(old_ctx, s1_r), plug(old_ctx, s2_r), {
            "red": s1_r, "con": s2_r, "fresh": z1_r,
            "body_split": A(V(z1_r), A(V(z_r), V("a"))), "u_alpha": y_x1r,
        })
        check_step("d", old_ctx, plug(old_ctx, s2_r), plug(old_ctx, s3_r), {"red": s2_r, "con": s3_r})
        check_step("d", old_ctx, plug(old_ctx, s3_r), plug(old_ctx, s4_r), {"red": s3_r, "con": s4_r})
        check_step("s2o", old_ctx, plug(old_ctx, s4_r), plug(old_ctx, s5_r), {"red": s4_r, "con": s5_r})
        check_step("b3", old_ctx, plug(old_ctx, s5_r), plug(old_ctx, s6_r), {"red": s5_r, "con": s6_r})
        c7 = ("CR", V("y"), ("H",))
        def compose_ctx(outer, inner):
            k = outer[0]
            if k == "H":
                return inner
            if k == "CL":
                return ("CL", compose_ctx(outer[1], inner), outer[2])
            if k == "CR":
                return ("CR", outer[1], compose_ctx(outer[2], inner))
            if k == "SL":
                return ("SL", compose_ctx(outer[1], inner), outer[2], outer[3])
            if k == "SR":
                return ("SR", outer[1], outer[2], compose_ctx(outer[3], inner))
            if k == "Lam":
                return ("Lam", outer[1], compose_ctx(outer[2], inner))
            raise AssertionError()
        check_step("s2i", compose_ctx(old_ctx, c7),
                   plug(old_ctx, s6_r), plug(old_ctx, s7_r),
                   {"red": S(A(y_xr, V("a")), x1_r, u_r3), "con": A(S(y_xr, x1_r, u_r3), V("a"))})
        c8 = ("CR", V("y"), ("CL", ("H",), V("a")))
        check_step("b4", compose_ctx(old_ctx, c8),
                   plug(old_ctx, s7_r), plug(old_ctx, s8_r),
                   {"red": S(y_xr, x1_r, u_r3), "con": S(V("y"), x_r, S(u_r2, x1_r, u_r3))})
        step_ctx = ("CR", V("y"), ("CL", ("SR", V("y"), x_r, ("H",)), V("a")))
        cur_ctx = compose_ctx(old_ctx, step_ctx)
        cur_term = S(u_r2, x1_r, u_r3)
        assert alpha_eq(cur_term, t)
        total_unfolded_steps += 8
    print("UNFOLDING_5_ROUNDS_OK total_steps=" + str(total_unfolded_steps)
          + " final_size=" + str(size(plug(cur_ctx, cur_term))))

    # ===== Part B: Bonus check — Guerrini's untyped 7-step cycle =====
    zz = A(V("z"), V("z"))
    fg = A(L("z", zz), V("y"))
    t0g = A(L("x", fg), fg)
    mg, nfsg = verify_beta_sn(t0g)
    assert mg == 3 and nfsg == frozenset((de_bruijn(A(V("y"), V("y"))),))
    ug = S(zz, "z", V("y"))
    tg = S(ug, "x", ug)
    yg_xu = S(V("y"), "x", ug)
    yg_x1u = S(V("y"), "x1", ug)
    g0 = tg
    g1 = S(zz, "z", yg_xu)
    g2 = S(S(A(V("z1"), V("z")), "z", yg_xu), "z1", yg_x1u)
    g3 = S(A(yg_x1u, V("z")), "z", yg_xu)
    g4 = A(yg_x1u, yg_xu)
    g5 = S(A(V("y"), yg_xu), "x1", ug)
    g6 = A(V("y"), S(yg_xu, "x1", ug))
    g7 = A(V("y"), S(V("y"), "x", S(ug, "x1", ug)))
    gcycle = [
        ("b4", ("H",), g0, g1, g0, g1, {}),
        ("c", ("H",), g1, g2, g1, g2, {
            "fresh": "z1",
            "body_split": A(V("z1"), V("z")),
            "u_alpha": yg_x1u,
        }),
        ("d", ("H",), g2, g3, g2, g3, {}),
        ("d", ("H",), g3, g4, g3, g4, {}),
        ("s2o", ("H",), g4, g5, g4, g5, {}),
        ("b3", ("H",), g5, g6, g5, g6, {}),
        ("b4", ("CR", V("y"), ("H",)),
         S(yg_xu, "x1", ug), S(V("y"), "x", S(ug, "x1", ug)), g6, g7, {}),
    ]
    verify_sequence("GUERRINI_UNTYPED_CYCLE", gcycle)
    assert alpha_eq(S(ug, "x1", ug), tg)
    print("GUERRINI_BETA_SN_OK max_beta_len=" + str(mg) + " unique_nf=yy")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
