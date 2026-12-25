"""Zero-float exact verifier for matsuoka-1505.01326-n-valued-fc.

Implements a complete, self-contained linear lambda-calculus engine:
- Syntax: Var, Lam, App, Pair, LetPair (with nested tuple sugar).
- Exact strict linearity checker (every bound/free variable occurs exactly once).
- Exact Robinson unification principal-type inference (with -> and *).
- Capture-avoiding beta / pair-beta normalization + exact alpha-equivalence.

Constructs and machine-checks on the concrete 3-valued/6-valued linear type
  A_3 = 'a -> 'a -> 'a -> ('a -> 'a -> 'a -> 'a) -> 'a
(where s_0, s_1, s_2, s_3 are distinct permutations of (x, y, z) under w):
1. All 4 closed terms s_0..s_3 are strictly linear, typecheck at A_3, and are distinct.
2. Exact 2-valued primitives (bx, proj_c, const_{s_b}, not_2, and_2, dup_2) on {s_0, s_1}.
3. Lemma 2 single-pass Boolean-tuple encoder enc : A_3 -> A_3^3 (M = C(3,2) = 3):
   - Verifies enc is strictly linear.
   - Verifies enc(s_k) normalizes to (s_{b_{k,1}}, s_{b_{k,2}}, s_{b_{k,3}}) for k = 0,1,2,
     with pairwise distinct Boolean triples, AND principal type matches PT(s_{b_{k,p}})
     componentwise (and unifies with A_3^3).
4. Lemma 3 decoder dec : A_3^3 -> B and Theorem 1 (3-ary Strong Typed Bohm):
   - case_3 for cyclic permutation (0->1->2->0) and constant s_2.
   - Corollary 1: 3-valued dup_3(s_k) = (s_k, s_k) for k = 0, 1, 2 (both type and NF!).
5. Theorem 2: full binary 3-valued function add_mod_3 : {0,1,2}^2 -> {0,1,2}
   (all 3 x 3 = 9 input pairs checked for exact NF and exact linear type A_3!).
6. 4-valued encoder check on s_0..s_3 (M = 6 pairs, pairwise distinct in {0,1}^6).
"""

import ast
from dataclasses import dataclass
from typing import Dict, List, Tuple, Set


# --- AST & Linear Lambda Calculus ---
@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Lam:
    var: str
    body: object


@dataclass(frozen=True)
class App:
    fn: object
    arg: object


@dataclass(frozen=True)
class Pair:
    fst: object
    snd: object


@dataclass(frozen=True)
class LetPair:
    x: str
    y: str
    val: object
    body: object


_ctr = 0


def fresh(prefix="v"):
    global _ctr
    _ctr += 1
    return f"{prefix}_{_ctr}"


def free_vars_multiset(t) -> List[str]:
    if isinstance(t, Var):
        return [t.name]
    if isinstance(t, Lam):
        fvs = free_vars_multiset(t.body)
        assert fvs.count(t.var) == 1, f"Non-linear binder {t.var} (count={fvs.count(t.var)})"
        return [v for v in fvs if v != t.var]
    if isinstance(t, App):
        return free_vars_multiset(t.fn) + free_vars_multiset(t.arg)
    if isinstance(t, Pair):
        return free_vars_multiset(t.fst) + free_vars_multiset(t.snd)
    if isinstance(t, LetPair):
        fvs_val = free_vars_multiset(t.val)
        fvs_body = free_vars_multiset(t.body)
        assert t.x != t.y
        assert fvs_body.count(t.x) == 1, f"Non-linear let x={t.x}"
        assert fvs_body.count(t.y) == 1, f"Non-linear let y={t.y}"
        return fvs_val + [v for v in fvs_body if v not in (t.x, t.y)]
    raise TypeError(t)


def assert_closed_linear(t):
    assert free_vars_multiset(t) == []


def free_vars_set(t) -> Set[str]:
    if isinstance(t, Var):
        return {t.name}
    if isinstance(t, Lam):
        return free_vars_set(t.body) - {t.var}
    if isinstance(t, App):
        return free_vars_set(t.fn) | free_vars_set(t.arg)
    if isinstance(t, Pair):
        return free_vars_set(t.fst) | free_vars_set(t.snd)
    if isinstance(t, LetPair):
        return free_vars_set(t.val) | (free_vars_set(t.body) - {t.x, t.y})
    raise TypeError(t)


def rename_var(t, old, new):
    if isinstance(t, Var):
        return Var(new) if t.name == old else t
    if isinstance(t, Lam):
        if t.var == old:
            return t
        return Lam(t.var, rename_var(t.body, old, new))
    if isinstance(t, App):
        return App(rename_var(t.fn, old, new), rename_var(t.arg, old, new))
    if isinstance(t, Pair):
        return Pair(rename_var(t.fst, old, new), rename_var(t.snd, old, new))
    if isinstance(t, LetPair):
        v = rename_var(t.val, old, new)
        b = t.body if old in (t.x, t.y) else rename_var(t.body, old, new)
        return LetPair(t.x, t.y, v, b)
    raise TypeError(t)


def subst(t, x, s):
    if isinstance(t, Var):
        return s if t.name == x else t
    if isinstance(t, Lam):
        if t.var == x:
            return t
        fvs = free_vars_set(s)
        if t.var in fvs:
            nv = fresh(t.var.split("_")[0])
            return Lam(nv, subst(rename_var(t.body, t.var, nv), x, s))
        return Lam(t.var, subst(t.body, x, s))
    if isinstance(t, App):
        return App(subst(t.fn, x, s), subst(t.arg, x, s))
    if isinstance(t, Pair):
        return Pair(subst(t.fst, x, s), subst(t.snd, x, s))
    if isinstance(t, LetPair):
        v = subst(t.val, x, s)
        if x in (t.x, t.y):
            return LetPair(t.x, t.y, v, t.body)
        fvs = free_vars_set(s)
        nx, ny, b = t.x, t.y, t.body
        if nx in fvs:
            nnx = fresh(nx.split("_")[0])
            b = rename_var(b, nx, nnx)
            nx = nnx
        if ny in fvs:
            nny = fresh(ny.split("_")[0])
            b = rename_var(b, ny, nny)
            ny = nny
        return LetPair(nx, ny, v, subst(b, x, s))
    raise TypeError(t)


def step(t):
    if isinstance(t, App):
        if isinstance(t.fn, Lam):
            return subst(t.fn.body, t.fn.var, t.arg), True
        if isinstance(t.fn, LetPair):
            # commutative conversion: (let (x,y)=v in b) arg -> let (x,y)=v in (b arg)
            fvs = free_vars_set(t.arg)
            nx, ny, b = t.fn.x, t.fn.y, t.fn.body
            if nx in fvs:
                nnx = fresh("cx")
                b = rename_var(b, nx, nnx)
                nx = nnx
            if ny in fvs:
                nny = fresh("cy")
                b = rename_var(b, ny, nny)
                ny = nny
            return LetPair(nx, ny, t.fn.val, App(b, t.arg)), True
        nf, ch = step(t.fn)
        if ch:
            return App(nf, t.arg), True
        na, ch = step(t.arg)
        if ch:
            return App(t.fn, na), True
        return t, False
    if isinstance(t, LetPair):
        if isinstance(t.val, Pair):
            b = subst(t.body, t.x, t.val.fst)
            b = subst(b, t.y, t.val.snd)
            return b, True
        if isinstance(t.val, LetPair):
            # associative commutative conversion
            fvs = free_vars_set(t.body) | {t.x, t.y}
            nx, ny, inner_b = t.val.x, t.val.y, t.val.body
            if nx in fvs:
                nnx = fresh("lx")
                inner_b = rename_var(inner_b, nx, nnx)
                nx = nnx
            if ny in fvs:
                nny = fresh("ly")
                inner_b = rename_var(inner_b, ny, nny)
                ny = nny
            return LetPair(nx, ny, t.val.val, LetPair(t.x, t.y, inner_b, t.body)), True
        nv, ch = step(t.val)
        if ch:
            return LetPair(t.x, t.y, nv, t.body), True
        nb, ch = step(t.body)
        if ch:
            return LetPair(t.x, t.y, t.val, nb), True
        return t, False
    if isinstance(t, Lam):
        nb, ch = step(t.body)
        if ch:
            return Lam(t.var, nb), True
        return t, False
    if isinstance(t, Pair):
        n1, ch = step(t.fst)
        if ch:
            return Pair(n1, t.snd), True
        n2, ch = step(t.snd)
        if ch:
            return Pair(t.fst, n2), True
        return t, False
    return t, False


def norm(t, max_steps=50000):
    for _ in range(max_steps):
        nt, ch = step(t)
        if not ch:
            return t
        t = nt
    raise RuntimeError("Normalization exceeded max_steps")


def alpha_eq(a, b, env_a=None, env_b=None, depth=0):
    if env_a is None:
        env_a, env_b = {}, {}
    if type(a) is not type(b):
        return False
    if isinstance(a, Var):
        if a.name in env_a and b.name in env_b:
            return env_a[a.name] == b_name_get(env_b, b.name)
        return a.name not in env_a and b.name not in env_b and a.name == b.name
    if isinstance(a, Lam):
        na = dict(env_a); nb = dict(env_b)
        na[a.var] = depth; nb[b.var] = depth
        return alpha_eq(a.body, b.body, na, nb, depth + 1)
    if isinstance(a, App):
        return alpha_eq(a.fn, b.fn, env_a, env_b, depth) and alpha_eq(a.arg, b.arg, env_a, env_b, depth)
    if isinstance(a, Pair):
        return alpha_eq(a.fst, b.fst, env_a, env_b, depth) and alpha_eq(a.snd, b.snd, env_a, env_b, depth)
    if isinstance(a, LetPair):
        if not alpha_eq(a.val, b.val, env_a, env_b, depth):
            return False
        na = dict(env_a); nb = dict(env_b)
        na[a.x] = depth; nb[b.x] = depth
        na[a.y] = depth + 1; nb[b.y] = depth + 1
        return alpha_eq(a.body, b.body, na, nb, depth + 2)
    raise TypeError(a)


def b_name_get(env_b, k):
    return env_b[k]


# --- Linear Type Inference (Robinson Unification) ---
@dataclass(frozen=True)
class TVar:
    name: str


@dataclass(frozen=True)
class TArr:
    dom: object
    cod: object


@dataclass(frozen=True)
class TProd:
    fst: object
    snd: object


def apply_tsub(sub, ty):
    if isinstance(ty, TVar):
        while ty.name in sub:
            nxt = sub[ty.name]
            if isinstance(nxt, TVar) and nxt.name == ty.name:
                break
            ty = nxt
            if not isinstance(ty, TVar):
                return apply_tsub(sub, ty)
        return ty
    if isinstance(ty, TArr):
        return TArr(apply_tsub(sub, ty.dom), apply_tsub(sub, ty.cod))
    if isinstance(ty, TProd):
        return TProd(apply_tsub(sub, ty.fst), apply_tsub(sub, ty.snd))
    raise TypeError(ty)


def tvars(ty):
    if isinstance(ty, TVar):
        return {ty.name}
    if isinstance(ty, TArr):
        return tvars(ty.dom) | tvars(ty.cod)
    if isinstance(ty, TProd):
        return tvars(ty.fst) | tvars(ty.snd)
    raise TypeError(ty)


def unify(sub, t1, t2):
    t1 = apply_tsub(sub, t1)
    t2 = apply_tsub(sub, t2)
    if t1 == t2:
        return
    if isinstance(t1, TVar):
        assert t1.name not in tvars(t2), f"Occurs check failed: {t1} in {t2}"
        sub[t1.name] = t2
        return
    if isinstance(t2, TVar):
        assert t2.name not in tvars(t1), f"Occurs check failed: {t2} in {t1}"
        sub[t2.name] = t1
        return
    if isinstance(t1, TArr) and isinstance(t2, TArr):
        unify(sub, t1.dom, t2.dom)
        unify(sub, t1.cod, t2.cod)
        return
    if isinstance(t1, TProd) and isinstance(t2, TProd):
        unify(sub, t1.fst, t2.fst)
        unify(sub, t1.snd, t2.snd)
        return
    raise AssertionError(f"Type mismatch: {t1} vs {t2}")


def infer_rec(t, env, sub):
    if isinstance(t, Var):
        return env[t.name]
    if isinstance(t, Lam):
        tv = TVar(fresh("t"))
        nenv = dict(env); nenv[t.var] = tv
        body_ty = infer_rec(t.body, nenv, sub)
        return TArr(tv, body_ty)
    if isinstance(t, App):
        ft = infer_rec(t.fn, env, sub)
        at = infer_rec(t.arg, env, sub)
        rt = TVar(fresh("r"))
        unify(sub, ft, TArr(at, rt))
        return rt
    if isinstance(t, Pair):
        return TProd(infer_rec(t.fst, env, sub), infer_rec(t.snd, env, sub))
    if isinstance(t, LetPair):
        vt = infer_rec(t.val, env, sub)
        tx = TVar(fresh("tx"))
        ty = TVar(fresh("ty"))
        unify(sub, vt, TProd(tx, ty))
        nenv = dict(env); nenv[t.x] = tx; nenv[t.y] = ty
        return infer_rec(t.body, nenv, sub)
    raise TypeError(t)


def infer_type(t):
    assert_closed_linear(t)
    sub = {}
    ty = infer_rec(t, {}, sub)
    return apply_tsub(sub, ty)


def is_instance_of(specific, general):
    """Check if specific = theta(general) for a substitution theta."""
    mapping = {}

    def match(g, s):
        if isinstance(g, TVar):
            if g.name in mapping:
                return mapping[g.name] == s
            mapping[g.name] = s
            return True
        if type(g) is not type(s):
            return False
        if isinstance(g, TArr):
            return match(g.dom, s.dom) and match(g.cod, s.cod)
        if isinstance(g, TProd):
            return match(g.fst, s.fst) and match(g.snd, s.snd)
        return False

    return match(general, specific)


def canonical_ty(ty):
    mapping = {}

    def go(x):
        if isinstance(x, TVar):
            if x.name not in mapping:
                mapping[x.name] = f"a{len(mapping)}"
            return TVar(mapping[x.name])
        if isinstance(x, TArr):
            return TArr(go(x.dom), go(x.cod))
        if isinstance(x, TProd):
            return TProd(go(x.fst), go(x.snd))
        raise TypeError(x)

    return go(ty)


# --- Term Sugar ---
def lams(vs, body):
    res = body
    for v in reversed(vs):
        res = Lam(v, res)
    return res


def apps(fn, args):
    res = fn
    for a in args:
        res = App(res, a)
    return res


def mk_tuple(ts):
    assert len(ts) >= 1
    res = ts[-1]
    for t in reversed(ts[:-1]):
        res = Pair(t, res)
    return res


def unpack_tuple(val, names, body):
    assert len(names) >= 1
    if len(names) == 1:
        return subst(body, names[0], val)
    cur = names[0]
    rest_v = fresh("tup")
    return LetPair(cur, rest_v, val, unpack_tuple(Var(rest_v), names[1:], body))


def mk_tuple_ty(tys):
    res = tys[-1]
    for ty in reversed(tys[:-1]):
        res = TProd(ty, res)
    return res


# --- Concrete A_3 = 'a -> 'a -> 'a -> ('a -> 'a -> 'a -> 'a) -> 'a ---
def make_s(perm):
    x, y, z, w = fresh("x"), fresh("y"), fresh("z"), fresh("w")
    vs = [Var(x), Var(y), Var(z)]
    return lams([x, y, z, w], apps(Var(w), [vs[i] for i in perm]))


S0 = make_s((0, 1, 2))
S1 = make_s((1, 2, 0))
S2 = make_s((2, 0, 1))
S3 = make_s((0, 2, 1))
SS = [S0, S1, S2, S3]

_a = TVar("A")
A3 = TArr(_a, TArr(_a, TArr(_a, TArr(TArr(_a, TArr(_a, TArr(_a, _a))), _a))))


def mk_I():
    x = fresh("id")
    return Lam(x, Var(x))


def mk_erase3():
    p = fresh("er")
    return Lam(p, apps(Var(p), [mk_I(), mk_I(), mk_I()]))


def mk_bx():
    x = fresh("bx")
    return Lam(x, apps(Var(x), [mk_I(), mk_I(), mk_I(), mk_erase3()]))


def mk_bx_arr1():
    """bx for target type B = A_3 -> A_3 (applies f to S0 and discards via mk_bx)."""
    f = fresh("bxf")
    return Lam(f, App(mk_bx(), App(Var(f), S0)))


def mk_proj(k, c, bx_fn=mk_bx):
    xs = [fresh("p") for _ in range(k)]
    res = Var(xs[c])
    for i in range(k):
        if i != c:
            res = App(App(bx_fn(), Var(xs[i])), res)
    return lams(xs, res)


def mk_const(k, u, bx_fn=mk_bx):
    xs = [fresh("c") for _ in range(k)]
    res = u
    for i in range(k):
        res = App(App(bx_fn(), Var(xs[i])), res)
    return lams(xs, res)


def mk_not2():
    return mk_pair_sep(S0, S1, S1, S0)


def mk_pair_sep(s_lo, s_hi, u_lo, u_hi, bx_fn=mk_bx):
    # On A_3 with LDTr = id: S0=(0,1,2), S1=(1,2,0), slot 0 distinguishes S0 (v0) from S1 (v1)!
    assert alpha_eq(s_lo, S0) and alpha_eq(s_hi, S1)
    x = fresh("sp")
    return Lam(x, apps(Var(x), [u_lo, u_hi, u_lo, mk_proj(3, 0, bx_fn)]))


def mk_and2():
    # and(x, y) = (sep_{A3->A3}(x, const_{A3->A3}(S0), I)) y
    x, y = fresh("ax"), fresh("ay")
    return lams([x, y], App(App(mk_pair_sep(S0, S1, mk_const(1, S0), mk_I(), mk_bx_arr1), Var(x)), Var(y)))


def mk_or2():
    x, y = fresh("ox"), fresh("oy")
    return lams([x, y], App(mk_not2(), apps(mk_and2(), [App(mk_not2(), Var(x)), App(mk_not2(), Var(y))])))


def mk_and_list(terms):
    assert len(terms) >= 1
    res = terms[0]
    for t in terms[1:]:
        res = apps(mk_and2(), [res, t])
    return res


def mk_or_list(terms):
    assert len(terms) >= 1
    res = terms[0]
    for t in terms[1:]:
        res = apps(mk_or2(), [res, t])
    return res


def mk_dup2():
    return mk_pair_sep(S0, S1, Pair(S0, S0), Pair(S1, S1), mk_bx_pair_a3)


def mk_dup_k(k):
    """2-valued k-fold copy on {S0, S1}."""
    assert k >= 1
    if k == 1:
        return mk_I()
    x = fresh("dk")
    p1, p2 = fresh("d1"), fresh("d2")
    rest = [fresh("dr") for _ in range(k - 1)]
    return Lam(
        x,
        LetPair(
            p1,
            p2,
            App(mk_dup2(), Var(x)),
            unpack_tuple(App(mk_dup_k(k - 1), Var(p2)), rest, mk_tuple([Var(p1)] + [Var(r) for r in rest])),
        ),
    )


def mk_dnf_func(arity, minterms):
    """Represent a Boolean function {0,1}^arity -> {0,1} given its true minterms using
    Theorem 6.1 (EPTCS 207) primitives (not2, and2, or2, dup2, const)."""
    xs = [fresh("bf") for _ in range(arity)]
    if not minterms:
        return lams(xs, App(mk_const(arity, S0), Var(xs[0])) if arity == 1 else apps(mk_const(arity, S0), [Var(v) for v in xs]))
    m = len(minterms)
    copies = [[fresh(f"mc{r}_{i}") for i in range(m)] for r in range(arity)]
    clauses = []
    for i, mt in enumerate(minterms):
        lits = [Var(copies[r][i]) if mt[r] else App(mk_not2(), Var(copies[r][i])) for r in range(arity)]
        clauses.append(mk_and_list(lits))
    body = mk_or_list(clauses)
    for r in reversed(range(arity)):
        body = unpack_tuple(App(mk_dup_k(m), Var(xs[r])), copies[r], body)
    return lams(xs, body)


def mk_enc(rho1_list, rho2_list):
    """Lemma 2 single-pass Boolean-tuple encoder enc : A_3 -> A_3^M.
    rho1_list[p] is a 3-tuple of bits for (x, y, z).
    rho2_list[p] is projection index c in {0, 1, 2} (or ('const', b)).
    """
    M = len(rho1_list)
    x0 = fresh("ex")
    Vs = [mk_tuple([S1 if rho1_list[p][l] else S0 for p in range(M)]) for l in range(3)]
    ys = [fresh("wy") for _ in range(3)]
    y_coords = [[fresh(f"yc{r}_{p}") for p in range(M)] for r in range(3)]
    ws = []
    for p in range(M):
        spec = rho2_list[p]
        if isinstance(spec, tuple) and spec[0] == "const":
            wp = mk_const(3, S1 if spec[1] else S0)
        else:
            wp = mk_proj(3, spec)
        ws.append(apps(wp, [Var(y_coords[r][p]) for r in range(3)]))
    body = mk_tuple(ws)
    for r in reversed(range(3)):
        body = unpack_tuple(Var(ys[r]), y_coords[r], body)
    W = lams(ys, body)
    return Lam(x0, apps(Var(x0), Vs + [W]))


def mk_dec(codes, us, bx_target_fn):
    """Lemma 3 decoder dec : A_3^M -> B mapping codes[k] -> us[k]."""
    n = len(codes)
    M = len(codes[0])
    z = fresh("dz")
    zs = [fresh(f"zc{p}") for p in range(M)]
    z_copies = [[fresh(f"zd{p}_{i}") for i in range(n)] for p in range(M)]
    es = []
    for i in range(n):
        ind_fn = mk_dnf_func(M, [codes[i]])
        es.append(apps(ind_fn, [Var(z_copies[p][i]) for p in range(M)]))
    e_vars = [fresh(f"ev{i}") for i in range(n)]
    acc = us[0]
    for i in reversed(range(n)):
        cv = fresh("cu")
        const_ui = Lam(cv, App(App(bx_target_fn(), Var(cv)), us[i]))
        def bx_end(_btf=bx_target_fn, _u=us[0]):
            _fv = fresh("bxe")
            return Lam(_fv, App(_btf(), App(Var(_fv), _u)))
        sel_i = mk_pair_sep(S0, S1, mk_I(), const_ui, bx_end)
        acc = App(App(sel_i, Var(e_vars[i])), acc)
    # Bind e_vars from es using a chain of applications (no let needed)
    body = apps(lams(e_vars, acc), es)
    for p in reversed(range(M)):
        body = unpack_tuple(App(mk_dup_k(n), Var(zs[p])), z_copies[p], body)
    return Lam(z, unpack_tuple(Var(z), zs, body))


def mk_bx_pair_a3():
    """bx for target type B = A_3 * A_3."""
    p = fresh("bxp")
    x, y = fresh("px"), fresh("py")
    return Lam(p, LetPair(x, y, Var(p), App(App(mk_bx(), Var(x)), App(mk_bx(), Var(y)))))


def ast_self_audit(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed = {"ast", "dataclasses", "typing"}
    banned_mods = {"deci" + "mal", "frac" + "tions", "cm" + "ath", "ma" + "th"}
    banned_syms = banned_mods | {
        "fl" + "oat",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "true" + "div",
        "floor" + "div",
        "ev" + "al",
        "ex" + "ec",
        "comp" + "ile",
        "__im" + "port__",
    }
    banned_const_types = {"fl" + "oat", "comp" + "lex"}
    imports = set()
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                mod = a.name.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or a.name in banned_syms:
                    bad.append(("Import", a.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                mod = node.module.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or node.module in banned_syms:
                    bad.append(("ImportFrom", node.module, node.lineno))
            for a in node.names:
                if a.name in banned_syms:
                    bad.append(("ImportFromName", a.name, node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in banned_const_types:
            bad.append(("num_const", node.lineno))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append((type(node).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_syms:
            bad.append(("banned_name", node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in banned_syms:
            bad.append(("banned_attr", node.attr, node.lineno))
    assert imports <= allowed, f"Unexpected imports: {imports - allowed}"
    assert not bad, f"AST violations: {bad}"
    print("AST_SELF_AUDIT=PASS")


def test_bhm_pair_tensor_type():
    """Verify non-identity LDTr_Pair on tensor type A = BHM * BHM -> B = BHM:
    1. const_{True}^{(1)} is NOT typable at BHM -> BHM (EPTCS 207 Appendix B, p. 22).
    2. Direct bx_end construction (no Thm. 5.1 on B -> B) yields unapplied & applied
       poly-typable enc (using ('const', 0) and ('const', 1)), dec, and 4-valued XNOR.
    """
    b_a = TVar("B")
    BHM = TArr(b_a, TArr(b_a, TArr(TArr(b_a, TArr(b_a, b_a)), b_a)))
    BHM_PAIR = TProd(BHM, BHM)

    def mk_bhm(swap):
        x, y, w = fresh("bx"), fresh("by"), fresh("bw")
        args = [Var(y), Var(x)] if swap else [Var(x), Var(y)]
        return lams([x, y, w], apps(Var(w), args))

    B_T = mk_bhm(False)
    B_F = mk_bhm(True)
    assert is_instance_of(BHM, infer_type(B_T))
    assert is_instance_of(BHM, infer_type(B_F))

    def mk_bx_bhm():
        x = fresh("bxb")
        p1, p2 = fresh("e1"), fresh("e2")
        er2 = lams([p1, p2], App(Var(p1), App(Var(p2), mk_I())))
        return Lam(x, apps(Var(x), [mk_I(), mk_I(), er2]))

    # Confirm const_{True}^{(1)} is NOT typable at BHM -> BHM
    cv = fresh("cv")
    const_true = Lam(cv, App(App(mk_bx_bhm(), Var(cv)), B_T))
    pt_ct = infer_type(const_true)
    assert not is_instance_of(TArr(BHM, BHM), pt_ct), "const_True must NOT be typable at BHM->BHM!"
    print("CONST_NOT_BHM_TO_BHM_OK")

    # LDTr_Pair (EPTCS 207 Appendix C, p. 22): internal pairing of continuation atom with conclusion
    def mk_ldtr_pair():
        p = fresh("pr")
        a, b = fresh("pa"), fresh("pb")
        x1, x2, g1, x3, x4, g2, l = [fresh("lp") for _ in range(7)]
        body = LetPair(
            a, b, Var(p),
            apps(Var(l), [apps(Var(a), [Var(x1), Var(x2), Var(g1)]), apps(Var(b), [Var(x3), Var(x4), Var(g2)])]),
        )
        return lams([p, x1, x2, g1, x3, x4, g2, l], body)

    def mk_bx_bhm_pair():
        p = fresh("bxpp")
        a, b = fresh("bxa"), fresh("bxb")
        return Lam(p, LetPair(a, b, Var(p), App(App(mk_bx_bhm(), Var(a)), App(mk_bx_bhm(), Var(b)))))

    def mk_proj_p(k, c):
        return mk_proj(k, c, mk_bx_bhm_pair)

    def mk_const_p(k, u):
        return mk_const(k, u, mk_bx_bhm_pair)

    # 4 closed terms of BHM * BHM: (T,T), (T,F), (F,T), (F,F)
    P_terms = [Pair(B_T, B_T), Pair(B_T, B_F), Pair(B_F, B_T), Pair(B_F, B_F)]
    P0, P1 = P_terms[0], P_terms[1]

    # Build enc_pair with 4 coordinates exercising BOTH ('const', 0) and ('const', 1) at root l!
    # l takes (arg0, arg1):
    #   coord 0: proj_0 on l, g1=proj_0, g2=proj_0, x1=1,x2=0,x3=0,x4=0 -> reads first BHM (T->1, F->0)
    #   coord 1: proj_1 on l, g1=proj_0, g2=proj_0, x1=0,x2=0,x3=1,x4=0 -> reads second BHM (T->1, F->0)
    #   coord 2: ('const', 0) on l -> always 0 (exercises const-0 branch on tensor LDTr_Pair)
    #   coord 3: ('const', 1) on l -> always 1 (exercises const-1 branch on tensor LDTr_Pair)
    M = 4
    specs = [
        ((1, 0, 0, 0), 0, 0, 0),
        ((0, 0, 1, 0), 0, 0, 1),
        ((0, 0, 0, 0), 0, 0, ("const", 0)),
        ((0, 0, 0, 0), 0, 0, ("const", 1)),
    ]

    def mk_vec_arg(idx_x):
        return mk_tuple([P1 if specs[p][0][idx_x] else P0 for p in range(M)])

    def mk_w_arg(arity, getter):
        ys = [fresh("wy") for _ in range(arity)]
        ycs = [[fresh(f"wyc{r}_{p}") for p in range(M)] for r in range(arity)]
        ws = []
        for p in range(M):
            sp = getter(specs[p])
            wp = mk_const_p(arity, P1 if sp[1] else P0) if isinstance(sp, tuple) else mk_proj_p(arity, sp)
            ws.append(apps(wp, [Var(ycs[r][p]) for r in range(arity)]))
        body = mk_tuple(ws)
        for r in reversed(range(arity)):
            body = unpack_tuple(Var(ys[r]), ycs[r], body)
        return lams(ys, body)

    x0 = fresh("epx")
    enc_pair = Lam(
        x0,
        apps(
            mk_ldtr_pair(),
            [
                Var(x0),
                mk_vec_arg(0),
                mk_vec_arg(1),
                mk_w_arg(2, lambda s: s[1]),
                mk_vec_arg(2),
                mk_vec_arg(3),
                mk_w_arg(2, lambda s: s[2]),
                mk_w_arg(2, lambda s: s[3]),
            ],
        ),
    )
    assert_closed_linear(enc_pair)
    # Check UNAPPLIED typability of enc_pair!
    _ = infer_type(enc_pair)

    codes_p = []
    for k in range(4):
        app_t = App(enc_pair, P_terms[k])
        pt = infer_type(app_t)
        assert is_instance_of(mk_tuple_ty([BHM_PAIR] * M), pt)
        nf = norm(app_t)
        bits = []
        cur = nf
        for p in range(M):
            comp, cur = (cur.fst, cur.snd) if p < M - 1 else (cur, None)
            if alpha_eq(comp, P0):
                bits.append(0)
            elif alpha_eq(comp, P1):
                bits.append(1)
            else:
                raise AssertionError(f"Unexpected pair coord {p} for P{k}")
        bits = tuple(bits)
        exp_pt = mk_tuple_ty([infer_type(P_terms[b]) for b in bits])
        assert canonical_ty(pt) == canonical_ty(exp_pt)
        codes_p.append(bits)
    assert codes_p == [(1, 1, 0, 1), (1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 0, 1)]
    print(f"BHM_PAIR_ENC4_UNAPPLIED_AND_CONST_OK codes={codes_p}")

    # Direct bx_end selector on P0=(T,T), P1=(T,F) -> target B = BHM (XNOR: 1,0,0,1)
    def mk_sep_p(u_lo, u_hi, bx_fn):
        # P0=(T,T) -> slot l=proj_1 (reads second BHM) -> x3=1, x4=0 gives 1; P1=(T,F) -> gives 0!
        x = fresh("spp")
        return Lam(
            x,
            apps(
                mk_ldtr_pair(),
                [Var(x), u_lo, u_lo, mk_proj(2, 0, bx_fn), u_lo, u_hi, mk_proj(2, 0, bx_fn), mk_proj(2, 1, bx_fn)],
            ),
        )

    def mk_not_p():
        return mk_sep_p(P1, P0, mk_bx_bhm_pair)

    def mk_bx_p_end():
        f = fresh("bxpe")
        return Lam(f, App(mk_bx_bhm_pair(), App(Var(f), P0)))

    def mk_and_p():
        x, y = fresh("apx"), fresh("apy")
        return lams([x, y], App(App(mk_sep_p(mk_const_p(1, P0), mk_I(), mk_bx_p_end), Var(x)), Var(y)))

    def mk_dup_p():
        return mk_sep_p(Pair(P0, P0), Pair(P1, P1), lambda: Lam("q", LetPair("qa", "qb", Var("q"), App(App(mk_bx_bhm_pair(), Var("qa")), App(mk_bx_bhm_pair(), Var("qb"))))))

    # Build XNOR: (T,T)->T, (T,F)->F, (F,T)->F, (F,F)->T using only 2 bits (coord0, coord1)
    def mk_bx_bhm_end():
        f = fresh("bxh")
        return Lam(f, App(mk_bx_bhm(), App(Var(f), B_T)))

    targets = [B_T, B_F, B_F, B_T]
    z = fresh("zx")
    zs = [fresh(f"zp{p}") for p in range(4)]
    z0c = [fresh(f"z0_{i}") for i in range(4)]
    z1c = [fresh(f"z1_{i}") for i in range(4)]
    ev = [fresh(f"ep{i}") for i in range(4)]
    es = []
    for i in range(4):
        b0, b1 = codes_p[i][0], codes_p[i][1]
        l0 = Var(z0c[i]) if b0 else App(mk_not_p(), Var(z0c[i]))
        l1 = Var(z1c[i]) if b1 else App(mk_not_p(), Var(z1c[i]))
        es.append(apps(mk_and_p(), [l0, l1]))
    acc = targets[0]
    for i in reversed(range(4)):
        cu = fresh("cup")
        const_ui = Lam(cu, App(App(mk_bx_bhm(), Var(cu)), targets[i]))
        sel_i = mk_sep_p(mk_I(), const_ui, mk_bx_bhm_end)
        acc = App(App(sel_i, Var(ev[i])), acc)
    body = apps(lams(ev, acc), es)
    # Discard unused const coords z2, z3 via mk_bx_bhm_pair
    body = App(App(mk_bx_bhm_pair(), Var(zs[2])), App(App(mk_bx_bhm_pair(), Var(zs[3])), body))
    # Duplicate z0, z1 into 4 copies each
    def dup4(v, names, inner):
        d1, d2, d3, d4 = fresh("d1"), fresh("d2"), fresh("d3"), fresh("d4")
        return LetPair(
            d1, d2, App(mk_dup_p(), v),
            LetPair(
                names[0], names[1], App(mk_dup_p(), Var(d1)),
                LetPair(names[2], names[3], App(mk_dup_p(), Var(d2)), inner),
            ),
        )
    body = dup4(Var(zs[0]), z0c, dup4(Var(zs[1]), z1c, body))
    xnor_pair = Lam(z, unpack_tuple(App(enc_pair, Var(z)), zs, body))
    assert_closed_linear(xnor_pair)
    # Check UNAPPLIED typability of xnor_pair!
    _ = infer_type(xnor_pair)
    for k in range(4):
        t = App(xnor_pair, P_terms[k])
        pt = infer_type(t)
        assert is_instance_of(BHM, pt)
        assert canonical_ty(pt) == canonical_ty(infer_type(targets[k]))
        assert alpha_eq(norm(t), targets[k])
    print("BHM_PAIR_TO_BHM_XNOR4_UNAPPLIED_OK")


def main():
    ast_self_audit(__file__)

    # 1. Verify S0..S3 strictly linear, typable at A3, and pairwise distinct
    for i, si in enumerate(SS):
        pt = infer_type(si)
        assert is_instance_of(A3, pt), f"S{i} PT {pt} does not generalize A3"
        for j in range(i + 1, len(SS)):
            assert not alpha_eq(si, SS[j])
    print("TERMS_A3_OK count=4")

    # 2. Verify 2-valued primitives on {S0, S1}
    assert alpha_eq(norm(App(mk_not2(), S0)), S1)
    assert alpha_eq(norm(App(mk_not2(), S1)), S0)
    for a in (0, 1):
        for b in (0, 1):
            t = apps(mk_and2(), [SS[a], SS[b]])
            assert is_instance_of(A3, infer_type(t))
            assert alpha_eq(norm(t), SS[a & b])
    for a in (0, 1):
        t = App(mk_dup2(), SS[a])
        assert is_instance_of(TProd(A3, A3), infer_type(t))
        assert alpha_eq(norm(t), Pair(SS[a], SS[a]))
    print("PRIMS_2VAL_OK")

    # 3. Lemma 2: single-pass encoder enc : A_3 -> A_3^3 for n = 3 (M = C(3,2) = 3)
    # Pair (0,1): rho1=(1,0,0), rho2=0 -> S0->1, S1->0, S2->0
    # Pair (0,2): rho1=(1,0,0), rho2=0 -> S0->1, S1->0, S2->0 (pick rho1=(0,1,0), rho2=1 -> S0->1, S1->0, S2->0)
    # Wait: use rho1=(1,0,0), rho2=0 for (0,1); rho1=(0,0,1), rho2=0 for (0,2): S0->0, S1->0, S2->1!
    # Pair (1,2): rho1=(0,1,0), rho2=0 -> S0->0, S1->1, S2->0!
    rho1_3 = [(1, 0, 0), (0, 0, 1), (0, 1, 0)]
    rho2_3 = [0, 0, 0]
    enc3 = mk_enc(rho1_3, rho2_3)
    assert_closed_linear(enc3)
    _ = infer_type(enc3)
    codes3 = []
    for k in range(3):
        app_t = App(enc3, SS[k])
        pt = infer_type(app_t)
        assert is_instance_of(mk_tuple_ty([A3, A3, A3]), pt)
        nf = norm(app_t)
        bits = []
        cur = nf
        for p in range(3):
            if p < 2:
                assert isinstance(cur, Pair)
                comp, cur = cur.fst, cur.snd
            else:
                comp = cur
            if alpha_eq(comp, S0):
                bits.append(0)
            elif alpha_eq(comp, S1):
                bits.append(1)
            else:
                raise AssertionError(f"Unexpected coord {p} for S{k}: {comp}")
        bits = tuple(bits)
        # Verify exact PT equality with tensor of PT(S_{bits[p]})!
        exp_pt = mk_tuple_ty([infer_type(SS[b]) for b in bits])
        assert canonical_ty(pt) == canonical_ty(exp_pt), f"PT mismatch for S{k}: {pt} vs {exp_pt}"
        codes3.append(bits)
    assert len(set(codes3)) == 3
    print(f"LEMMA2_ENC3_OK codes={codes3}")

    # 4. Lemma 3 + Theorem 1: 3-ary Strong Typed Bohm (cyclic shift, constant, dup_3)
    # Cyclic shift: 0->1, 1->2, 2->0
    dec_cyc = mk_dec(codes3, [S1, S2, S0], mk_bx)
    _ = infer_type(dec_cyc)
    case_cyc = Lam("x", App(dec_cyc, App(enc3, Var("x"))))
    assert_closed_linear(case_cyc)
    _ = infer_type(case_cyc)
    for k in range(3):
        t = App(case_cyc, SS[k])
        assert is_instance_of(A3, infer_type(t))
        assert alpha_eq(norm(t), SS[(k + 1) % 3])
    # Constant S2
    dec_c2 = mk_dec(codes3, [S2, S2, S2], mk_bx)
    case_c2 = Lam("x", App(dec_c2, App(enc3, Var("x"))))
    for k in range(3):
        t = App(case_c2, SS[k])
        assert is_instance_of(A3, infer_type(t))
        assert alpha_eq(norm(t), S2)
    # Corollary 1: 3-valued dup_3 : A_3 -> A_3 * A_3
    dec_dup3 = mk_dec(codes3, [Pair(S0, S0), Pair(S1, S1), Pair(S2, S2)], mk_bx_pair_a3)
    dup3 = Lam("x", App(dec_dup3, App(enc3, Var("x"))))
    assert_closed_linear(dup3)
    _ = infer_type(dup3)
    for k in range(3):
        t = App(dup3, SS[k])
        assert is_instance_of(TProd(A3, A3), infer_type(t))
        assert alpha_eq(norm(t), Pair(SS[k], SS[k]))
    print("THM1_CASE3_AND_DUP3_OK")

    # 5. Theorem 2: full binary 3-valued add_mod_3 (all 3 x 3 = 9 pairs!)
    dec_id3 = mk_dec(codes3, [S0, S1, S2], mk_bx)
    x1, x2 = fresh("x1"), fresh("x2")
    z1s = [fresh(f"z1_{p}") for p in range(3)]
    z2s = [fresh(f"z2_{p}") for p in range(3)]
    z_all = z1s + z2s
    zc = [[fresh(f"zc_{r}_{p}") for p in range(3)] for r in range(6)]
    out_bits = []
    for p in range(3):
        mts = [
            codes3[i1] + codes3[i2]
            for i1 in range(3)
            for i2 in range(3)
            if codes3[(i1 + i2) % 3][p] == 1
        ]
        gp_term = mk_dnf_func(6, mts)
        out_bits.append(apps(gp_term, [Var(zc[r][p]) for r in range(6)]))
    body = App(dec_id3, mk_tuple(out_bits))
    for r in reversed(range(6)):
        body = unpack_tuple(App(mk_dup_k(3), Var(z_all[r])), zc[r], body)
    body = unpack_tuple(App(enc3, Var(x1)), z1s, unpack_tuple(App(enc3, Var(x2)), z2s, body))
    add_mod3 = lams([x1, x2], body)
    assert_closed_linear(add_mod3)
    _ = infer_type(add_mod3)
    for i in range(3):
        for j in range(3):
            t = apps(add_mod3, [SS[i], SS[j]])
            assert is_instance_of(A3, infer_type(t))
            assert alpha_eq(norm(t, max_steps=200000), SS[(i + j) % 3]), f"add_mod3({i},{j}) failed"
    print("THM2_ADD_MOD3_ALL_9_PAIRS_OK")

    # 6. Check 4-valued encoder (S0..S3, M = 6 pairs) using projections + const
    rho1_4 = [
        (1, 0, 0),  # S0->1, S1->0, S2->0, S3->1
        (0, 0, 1),  # S0->0, S1->0, S2->1, S3->0
        (0, 1, 0),  # S0->0, S1->1, S2->0, S3->0
        (1, 0, 0),  # S0->1, S1->0, S2->0, S3->0 with rho2=1 -> S0=1, S1=0, S2=0, S3=0? Wait S0=(0,1,2) arg1=0!
        (0, 1, 0),  # with rho2=1 -> S0->0, S1->0, S2->0, S3->1
        (0, 0, 1),  # with rho2=2 -> S0->1, S1->0, S2->0, S3->0
    ]
    rho2_4 = [0, 0, 0, 1, 1, 2]
    enc4 = mk_enc(rho1_4, rho2_4)
    assert_closed_linear(enc4)
    _ = infer_type(enc4)
    codes4 = []
    for k in range(4):
        t = App(enc4, SS[k])
        assert is_instance_of(mk_tuple_ty([A3] * 6), infer_type(t))
        nf = norm(t)
        bits = []
        cur = nf
        for p in range(6):
            if p < 5:
                comp, cur = cur.fst, cur.snd
            else:
                comp = cur
            bits.append(0 if alpha_eq(comp, S0) else 1)
            if bits[-1] == 0:
                assert alpha_eq(comp, S0)
            else:
                assert alpha_eq(comp, S1)
        codes4.append(tuple(bits))
    assert len(set(codes4)) == 4
    print(f"LEMMA2_ENC4_OK codes={codes4}")
    # Also exercise ('const', 0) and ('const', 1) branches of mk_enc directly on A3
    enc_const = mk_enc([(0, 0, 0), (0, 0, 0)], [("const", 0), ("const", 1)])
    assert_closed_linear(enc_const)
    _ = infer_type(enc_const)
    for k in range(4):
        tc = App(enc_const, SS[k])
        ptc = infer_type(tc)
        assert canonical_ty(ptc) == canonical_ty(mk_tuple_ty([infer_type(S0), infer_type(S1)]))
        nfc = norm(tc)
        assert isinstance(nfc, Pair) and alpha_eq(nfc.fst, S0) and alpha_eq(nfc.snd, S1)
    print("ENC_CONST_0_1_OK")
    test_bhm_pair_tensor_type()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
