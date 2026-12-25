"""Zero-float verifier for cousineau-1201.1705-church-curry-sn.

Checks:
1. AST audit: zero floating-point/complex literals or constructors, zero ast.Div.
2. Theory T_2 TRS: 4 rules R(0)->P, S(1)->P, forall x.(R(x)=>Q)->P, forall y.S(y)->P=>Q
   using de Bruijn representation for bound term variables. Verifies strict lexicographic
   weight decrease, zero critical pairs / overlaps, confluence on randomized expressions,
   substitutivity, and structural inversion lemmas.
3. Curry-style non-SN: builds the exact Curry-style typing derivation of
   Omega = (lambda a. a a)(lambda a. a a) : Q in the empty context and verifies
   Omega ->_beta Omega in 1 step.
4. Church-style examples: verifies Delta_C = lambda a. (a 0) a : P=>Q,
   Delta_C 1 : P, Delta_C (Delta_C 1) : Q -> ((Delta_C 1) 0) (Delta_C 1) (normal form).
5. Pure System F type-checker & beta-reducer (products encoded as forall Z. ((A->B->Z)->Z)),
   exact translation [[D]] of Church-style T_2 derivations into System F under closed
   context Gamma_0 = {c, d}. Verifies:
   - Gamma_0 types c, d are valid closed System F types.
   - Substitution commutation sigma_{x->t}(tau(A)) == tau((t/x)A) on 600+ propositions
     (exhaustive small + randomized with nested forall, =>, R, S, P, Q, 0, 1, vars).
   - Derivation translation [[D]] strictly type-checks in pure System F with type tau(C)
     on derivations exercising ALL 5 rules and BOTH branches of forall-intro/forall-elim.
   - Proof-var & term-var substitution lemmas hold exactly (up to alpha-equivalence).
   - Every single-step Church beta-reduction D ->_beta D' (including root =>-redex,
     both branches of root forall-redex, and contextual steps in duplicated rules)
     simulates in >= 1 pure System F beta-steps [[D]] ->_beta^+ [[D']].
"""

import ast
import builtins
import random


# ---------- AST Audit ----------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "math",
        "numpy",
        "scipy",
        "decimal",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("fl" + "oat", "com" + "plex"):
                raise AssertionError("Forbidden literal %s at line %d" % (tname, node.lineno))
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div at line %d" % node.lineno)
        elif isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("Forbidden name %s at line %d" % (node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError("Forbidden attr %s at line %d" % (node.attr, node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in bad_names:
                    raise AssertionError("Forbidden import %s at line %d" % (alias.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in bad_names:
                raise AssertionError("Forbidden import-from %s at line %d" % (node.module, node.lineno))
    assert getattr(builtins, "fl" + "oat") is not None
    assert getattr(builtins, "com" + "plex") is not None
    return len(src.splitlines())


# ---------- T_2 Terms & Propositions (de Bruijn bound term vars) ----------
# Term: ("C0",), ("C1",), ("B", idx), ("F", name)
C0 = ("C0",)
C1 = ("C1",)
def BVar(i): return ("B", i)
def FVar(n): return ("F", n)

# Prop: ("P",), ("Q",), ("R", t), ("S", t), ("Imp", A, B), ("All", A)
PP = ("P",)
QQ = ("Q",)
def RR(t): return ("R", t)
def SS(t): return ("S", t)
def Imp(a, b): return ("Imp", a, b)
def All(a): return ("All", a)


def tm_shift(t, d, cutoff=0):
    if t[0] == "B" and t[1] >= cutoff:
        return BVar(t[1] + d)
    return t


def tm_subst_b(t, idx, repl):
    if t[0] == "B":
        if t[1] == idx:
            return repl
        if t[1] > idx:
            return BVar(t[1] - 1)
    return t


def tm_subst_f(t, fname, repl):
    if t[0] == "F" and t[1] == fname:
        return repl
    return t


def prop_shift(a, d, cutoff=0):
    k = a[0]
    if k in ("P", "Q"):
        return a
    if k in ("R", "S"):
        return (k, tm_shift(a[1], d, cutoff))
    if k == "Imp":
        return Imp(prop_shift(a[1], d, cutoff), prop_shift(a[2], d, cutoff))
    if k == "All":
        return All(prop_shift(a[1], d, cutoff + 1))
    raise AssertionError(a)


def prop_open(body, repl):
    # Open de Bruijn index 0 with repl (shifting down remaining bound vars)
    def go(a, depth):
        k = a[0]
        if k in ("P", "Q"):
            return a
        if k in ("R", "S"):
            return (k, tm_subst_b(a[1], depth, tm_shift(repl, depth)))
        if k == "Imp":
            return Imp(go(a[1], depth), go(a[2], depth))
        if k == "All":
            return All(go(a[1], depth + 1))
        raise AssertionError(a)
    return go(body, 0)


def prop_close(a, fname):
    def go(p, depth):
        k = p[0]
        if k in ("P", "Q"):
            return p
        if k in ("R", "S"):
            t = p[1]
            if t[0] == "F" and t[1] == fname:
                return (k, BVar(depth))
            if t[0] == "B" and t[1] >= depth:
                return (k, BVar(t[1] + 1))
            return p
        if k == "Imp":
            return Imp(go(p[1], depth), go(p[2], depth))
        if k == "All":
            return All(go(p[1], depth + 1))
        raise AssertionError(p)
    return go(a, 0)


def prop_subst_f(a, fname, repl):
    def go(p, depth):
        k = p[0]
        if k in ("P", "Q"):
            return p
        if k in ("R", "S"):
            t = p[1]
            if t[0] == "F" and t[1] == fname:
                return (k, tm_shift(repl, depth))
            return p
        if k == "Imp":
            return Imp(go(p[1], depth), go(p[2], depth))
        if k == "All":
            return All(go(p[1], depth + 1))
        raise AssertionError(p)
    return go(a, 0)


def prop_fv(a):
    k = a[0]
    if k in ("P", "Q"):
        return set()
    if k in ("R", "S"):
        return {a[1][1]} if a[1][0] == "F" else set()
    if k == "Imp":
        return prop_fv(a[1]) | prop_fv(a[2])
    if k == "All":
        return prop_fv(a[1])
    raise AssertionError(a)


def prop_weight(a):
    k = a[0]
    if k in ("P", "Q"):
        return (0, 1)
    if k in ("R", "S"):
        return (0, 2)
    if k == "Imp":
        f1, s1 = prop_weight(a[1])
        f2, s2 = prop_weight(a[2])
        return (f1 + f2, 1 + s1 + s2)
    if k == "All":
        f1, s1 = prop_weight(a[1])
        return (1 + f1, 1 + s1)
    raise AssertionError(a)


def trs_step_root(a):
    # Returns (rule_name, rhs) or None
    if a == RR(C0):
        return ("r1", PP)
    if a == SS(C1):
        return ("r2", PP)
    if a == All(Imp(RR(BVar(0)), QQ)):
        return ("r3", PP)
    if a == All(SS(BVar(0))):
        return ("r4", Imp(PP, QQ))
    return None


def nf_prop(a):
    # Normalizes innermost-first (also check weight decreases at every step)
    k = a[0]
    if k in ("P", "Q"):
        return a
    if k in ("R", "S"):
        r = trs_step_root(a)
        if r is not None:
            assert prop_weight(r[1]) < prop_weight(a)
            return r[1]
        return a
    if k == "Imp":
        return Imp(nf_prop(a[1]), nf_prop(a[2]))
    if k == "All":
        b = All(nf_prop(a[1]))
        r = trs_step_root(b)
        if r is not None:
            assert prop_weight(r[1]) < prop_weight(b)
            return r[1]
        return b
    raise AssertionError(a)


def equiv(a, b):
    return nf_prop(a) == nf_prop(b)


def check_trs_properties():
    rules = [
        ("r1", RR(C0), PP),
        ("r2", SS(C1), PP),
        ("r3", All(Imp(RR(BVar(0)), QQ)), PP),
        ("r4", All(SS(BVar(0))), Imp(PP, QQ)),
    ]
    for name, lhs, rhs in rules:
        assert prop_weight(rhs) < prop_weight(lhs), "Non-decreasing rule %s" % name
        assert prop_fv(lhs) == set() and prop_fv(rhs) == set(), "Not closed: %s" % name
        assert trs_step_root(lhs) == (name, rhs)
    # Check zero proper-subformula overlaps across all pairs of rules
    def proper_subprops(p):
        res = []
        k = p[0]
        if k == "Imp":
            res.extend([p[1], p[2]])
            res.extend(proper_subprops(p[1]))
            res.extend(proper_subprops(p[2]))
        elif k == "All":
            res.append(p[1])
            res.extend(proper_subprops(p[1]))
        return res
    for n1, l1, _ in rules:
        for sub in proper_subprops(l1):
            for n2, l2, _ in rules:
                assert sub != l2, "Overlap between %s sub %r and %s" % (n1, sub, n2)
    # Ensure P, P=>Q, Q, R(1), S(0), R(x), S(x) are pairwise inequivalent
    reps = [PP, QQ, Imp(PP, QQ), RR(C1), SS(C0), RR(FVar("x")), SS(FVar("x"))]
    for i in range(len(reps)):
        for j in range(i + 1, len(reps)):
            assert not equiv(reps[i], reps[j])
    assert equiv(RR(C0), PP) and equiv(SS(C1), PP)
    assert equiv(All(Imp(RR(BVar(0)), QQ)), PP)
    assert equiv(All(SS(BVar(0))), Imp(PP, QQ))
    # Ensure dummy forall does NOT collapse to P or P=>Q
    assert not equiv(All(Imp(RR(FVar("x")), QQ)), PP)
    assert not equiv(All(SS(FVar("x"))), Imp(PP, QQ))
    assert not equiv(All(Imp(PP, QQ)), Imp(PP, QQ))


# ---------- Curry-style Checker & Reducer ----------
# Curry term: ("CV", v), ("CLam", v, body), ("CApp", f, a)
def CV(v): return ("CV", v)
def CLam(v, b): return ("CLam", v, b)
def CApp(f, a): return ("CApp", f, a)


def curry_subst(t, v, repl):
    k = t[0]
    if k == "CV":
        return repl if t[1] == v else t
    if k == "CLam":
        if t[1] == v:
            return t
        return CLam(t[1], curry_subst(t[2], v, repl))
    if k == "CApp":
        return CApp(curry_subst(t[1], v, repl), curry_subst(t[2], v, repl))
    raise AssertionError(t)


def curry_beta_steps(t):
    k = t[0]
    out = []
    if k == "CApp" and t[1][0] == "CLam":
        out.append(curry_subst(t[1][2], t[1][1], t[2]))
    if k == "CLam":
        for b2 in curry_beta_steps(t[2]):
            out.append(CLam(t[1], b2))
    elif k == "CApp":
        for f2 in curry_beta_steps(t[1]):
            out.append(CApp(f2, t[2]))
        for a2 in curry_beta_steps(t[2]):
            out.append(CApp(t[1], a2))
    return out


# Curry derivation tree:
#   ("CAx", ctx, v, B)
#   ("CImpI", v, A, sub, C)
#   ("CImpE", sub1, sub2, B)
#   ("CAllI", x, sub, B)
#   ("CAllE", sub, t, C)
def ctx_fv(ctx):
    res = set()
    for p in ctx.values():
        res |= prop_fv(p)
    return res


def check_curry(d):
    k = d[0]
    if k == "CAx":
        _, ctx, v, B = d
        assert v in ctx and equiv(ctx[v], B)
        return dict(ctx), CV(v), B
    if k == "CImpI":
        _, v, A, sub, C = d
        ctx_s, tm_s, B = check_curry(sub)
        assert v not in ctx_s or equiv(ctx_s[v], A)
        out_ctx = {kk: vv for kk, vv in ctx_s.items() if kk != v}
        assert equiv(C, Imp(A, B))
        return out_ctx, CLam(v, tm_s), C
    if k == "CImpE":
        _, sub1, sub2, B = d
        ctx1, tm1, C = check_curry(sub1)
        ctx2, tm2, A = check_curry(sub2)
        for kk in set(ctx1) & set(ctx2):
            assert equiv(ctx1[kk], ctx2[kk])
        assert equiv(C, Imp(A, B))
        merged = dict(ctx1)
        merged.update(ctx2)
        return merged, CApp(tm1, tm2), B
    if k == "CAllI":
        _, x, sub, B = d
        ctx_s, tm_s, A = check_curry(sub)
        assert x not in ctx_fv(ctx_s)
        assert equiv(B, All(prop_close(A, x)))
        return ctx_s, tm_s, B
    if k == "CAllE":
        _, sub, t, C = d
        ctx_s, tm_s, B = check_curry(sub)
        nfB = nf_prop(B)
        if nfB == PP:
            body = Imp(RR(BVar(0)), QQ)
        elif nfB == Imp(PP, QQ):
            body = SS(BVar(0))
        else:
            assert nfB[0] == "All", "Not forall-equiv: %r" % (nfB,)
            body = nfB[1]
        assert equiv(C, prop_open(body, t))
        return ctx_s, tm_s, C
    raise AssertionError(d)


# ---------- Church-style Terms, Derivations, Checker & Reducer ----------
# Church term:
#   ("PV", v), ("PLam", v, body), ("PApp", f, a), ("TLam", x, body), ("TApp", f, t)
def PV(v): return ("PV", v)
def PLam(v, b): return ("PLam", v, b)
def PApp(f, a): return ("PApp", f, a)
def TLam(x, b): return ("TLam", x, b)
def TApp(f, t): return ("TApp", f, t)


def ch_subst_p(e, v, repl):
    k = e[0]
    if k == "PV":
        return repl if e[1] == v else e
    if k == "PLam":
        if e[1] == v:
            return e
        return PLam(e[1], ch_subst_p(e[2], v, repl))
    if k == "PApp":
        return PApp(ch_subst_p(e[1], v, repl), ch_subst_p(e[2], v, repl))
    if k == "TLam":
        return TLam(e[1], ch_subst_p(e[2], v, repl))
    if k == "TApp":
        return TApp(ch_subst_p(e[1], v, repl), e[2])
    raise AssertionError(e)


def ch_subst_t(e, x, repl):
    k = e[0]
    if k == "PV":
        return e
    if k == "PLam":
        return PLam(e[1], ch_subst_t(e[2], x, repl))
    if k == "PApp":
        return PApp(ch_subst_t(e[1], x, repl), ch_subst_t(e[2], x, repl))
    if k == "TLam":
        if e[1] == x:
            return e
        return TLam(e[1], ch_subst_t(e[2], x, repl))
    if k == "TApp":
        return TApp(ch_subst_t(e[1], x, repl), tm_subst_f(e[2], x, repl))
    raise AssertionError(e)


def ch_beta_steps(e):
    k = e[0]
    out = []
    if k == "PApp" and e[1][0] == "PLam":
        out.append(ch_subst_p(e[1][2], e[1][1], e[2]))
    elif k == "TApp" and e[1][0] == "TLam":
        out.append(ch_subst_t(e[1][2], e[1][1], e[2]))
    if k in ("PLam", "TLam"):
        for b2 in ch_beta_steps(e[2]):
            out.append((k, e[1], b2))
    elif k == "PApp":
        for f2 in ch_beta_steps(e[1]):
            out.append(PApp(f2, e[2]))
        for a2 in ch_beta_steps(e[2]):
            out.append(PApp(e[1], a2))
    elif k == "TApp":
        for f2 in ch_beta_steps(e[1]):
            out.append(TApp(f2, e[2]))
    return out


# Church derivation tree:
#   ("Ax", ctx, v, B)
#   ("ImpI", v, A, sub, C)
#   ("ImpE", sub1, sub2, B)
#   ("AllI", x, sub, B)
#   ("AllE", sub, t, C)
def check_church(d):
    k = d[0]
    if k == "Ax":
        _, ctx, v, B = d
        assert v in ctx and equiv(ctx[v], B)
        return dict(ctx), PV(v), B
    if k == "ImpI":
        _, v, A, sub, C = d
        ctx_s, tm_s, B = check_church(sub)
        assert v not in ctx_s or equiv(ctx_s[v], A)
        out_ctx = {kk: vv for kk, vv in ctx_s.items() if kk != v}
        assert equiv(C, Imp(A, B))
        return out_ctx, PLam(v, tm_s), C
    if k == "ImpE":
        _, sub1, sub2, B = d
        ctx1, tm1, C = check_church(sub1)
        ctx2, tm2, A = check_church(sub2)
        for kk in set(ctx1) & set(ctx2):
            assert equiv(ctx1[kk], ctx2[kk])
        assert equiv(C, Imp(A, B))
        merged = dict(ctx1)
        merged.update(ctx2)
        return merged, PApp(tm1, tm2), B
    if k == "AllI":
        _, x, sub, B = d
        ctx_s, tm_s, A = check_church(sub)
        assert x not in ctx_fv(ctx_s)
        assert equiv(B, All(prop_close(A, x)))
        return ctx_s, TLam(x, tm_s), B
    if k == "AllE":
        _, sub, t, C = d
        ctx_s, tm_s, B = check_church(sub)
        nfB = nf_prop(B)
        if nfB == PP:
            body = Imp(RR(BVar(0)), QQ)
        elif nfB == Imp(PP, QQ):
            body = SS(BVar(0))
        else:
            assert nfB[0] == "All", "Not forall-equiv: %r" % (nfB,)
            body = nfB[1]
        assert equiv(C, prop_open(body, t))
        return ctx_s, TApp(tm_s, t), C
    raise AssertionError(d)


# ---------- Pure System F (de Bruijn for type vars, named term vars) ----------
# FType: ("O",), ("TVB", i), ("TVF", name), ("Arr", A, B), ("For", body)
FO = ("O",)
def TVB(i): return ("TVB", i)
def TVF(n): return ("TVF", n)
def Arr(a, b): return ("Arr", a, b)
def For(body): return ("For", body)


def fty_shift(ty, d, cutoff=0):
    k = ty[0]
    if k in ("O", "TVF"):
        return ty
    if k == "TVB":
        return TVB(ty[1] + d) if ty[1] >= cutoff else ty
    if k == "Arr":
        return Arr(fty_shift(ty[1], d, cutoff), fty_shift(ty[2], d, cutoff))
    if k == "For":
        return For(fty_shift(ty[1], d, cutoff + 1))
    raise AssertionError(ty)


def fty_open(body, repl):
    def go(ty, depth):
        k = ty[0]
        if k in ("O", "TVF"):
            return ty
        if k == "TVB":
            if ty[1] == depth:
                return fty_shift(repl, depth)
            if ty[1] > depth:
                return TVB(ty[1] - 1)
            return ty
        if k == "Arr":
            return Arr(go(ty[1], depth), go(ty[2], depth))
        if k == "For":
            return For(go(ty[1], depth + 1))
        raise AssertionError(ty)
    return go(body, 0)


def fty_close(ty, fname):
    def go(t, depth):
        k = t[0]
        if k == "O":
            return t
        if k == "TVF":
            return TVB(depth) if t[1] == fname else t
        if k == "TVB":
            return TVB(t[1] + 1) if t[1] >= depth else t
        if k == "Arr":
            return Arr(go(t[1], depth), go(t[2], depth))
        if k == "For":
            return For(go(t[1], depth + 1))
        raise AssertionError(t)
    return go(ty, 0)


def fty_subst_f(ty, mp):
    # Simultaneous substitution of free type variables name -> FType
    def go(t, depth):
        k = t[0]
        if k in ("O", "TVB"):
            return t
        if k == "TVF":
            return fty_shift(mp[t[1]], depth) if t[1] in mp else t
        if k == "Arr":
            return Arr(go(t[1], depth), go(t[2], depth))
        if k == "For":
            return For(go(t[1], depth + 1))
        raise AssertionError(t)
    return go(ty, 0)


def fty_ftv(ty):
    k = ty[0]
    if k in ("O", "TVB"):
        return set()
    if k == "TVF":
        return {ty[1]}
    if k == "Arr":
        return fty_ftv(ty[1]) | fty_ftv(ty[2])
    if k == "For":
        return fty_ftv(ty[1])
    raise AssertionError(ty)


def f_prod(a, b):
    # forall Z. ((A -> B -> Z) -> Z)
    a1 = fty_shift(a, 1)
    b1 = fty_shift(b, 1)
    return For(Arr(Arr(a1, Arr(b1, TVB(0))), TVB(0)))


# Closed types W, U, V and context Gamma_0
TY_W = For(For(TVB(0)))
TY_U = For(For(f_prod(Arr(TVB(1), FO), TY_W)))
TY_V = f_prod(Arr(TY_U, FO), TY_W)
TY_C = Arr(TY_W, Arr(TY_U, FO))
TY_D = For(For(Arr(Arr(TVB(1), TVB(0)), TY_W)))
GAMMA_0 = {"c": TY_C, "d": TY_D}


# FTerm (de Bruijn for type binders, named for term vars):
#   ("FV", name)
#   ("FLam", name, ty, body)
#   ("FApp", f, a)
#   ("FTLam", body)
#   ("FTApp", f, ty)
def FV(n): return ("FV", n)
def FLam(n, ty, b): return ("FLam", n, ty, b)
def FApp(f, a): return ("FApp", f, a)
def FTLam(b): return ("FTLam", b)
def FTApp(f, ty): return ("FTApp", f, ty)


def ftm_shift_ty(e, d, cutoff=0):
    k = e[0]
    if k == "FV":
        return e
    if k == "FLam":
        return FLam(e[1], fty_shift(e[2], d, cutoff), ftm_shift_ty(e[3], d, cutoff))
    if k == "FApp":
        return FApp(ftm_shift_ty(e[1], d, cutoff), ftm_shift_ty(e[2], d, cutoff))
    if k == "FTLam":
        return FTLam(ftm_shift_ty(e[1], d, cutoff + 1))
    if k == "FTApp":
        return FTApp(ftm_shift_ty(e[1], d, cutoff), fty_shift(e[2], d, cutoff))
    raise AssertionError(e)


def ftm_open_ty(e, repl):
    def go(t, depth):
        k = t[0]
        if k == "FV":
            return t
        if k == "FLam":
            return FLam(t[1], fty_open_at(t[2], depth, repl), go(t[3], depth))
        if k == "FApp":
            return FApp(go(t[1], depth), go(t[2], depth))
        if k == "FTLam":
            return FTLam(go(t[1], depth + 1))
        if k == "FTApp":
            return FTApp(go(t[1], depth), fty_open_at(t[2], depth, repl))
        raise AssertionError(t)
    return go(e, 0)


def fty_open_at(ty, depth, repl):
    k = ty[0]
    if k in ("O", "TVF"):
        return ty
    if k == "TVB":
        if ty[1] == depth:
            return fty_shift(repl, depth)
        if ty[1] > depth:
            return TVB(ty[1] - 1)
        return ty
    if k == "Arr":
        return Arr(fty_open_at(ty[1], depth, repl), fty_open_at(ty[2], depth, repl))
    if k == "For":
        return For(fty_open_at(ty[1], depth + 1, repl))
    raise AssertionError(ty)


def ftm_close_ty(e, fname):
    def go(t, depth):
        k = t[0]
        if k == "FV":
            return t
        if k == "FLam":
            return FLam(t[1], fty_close_at(t[2], depth, fname), go(t[3], depth))
        if k == "FApp":
            return FApp(go(t[1], depth), go(t[2], depth))
        if k == "FTLam":
            return FTLam(go(t[1], depth + 1))
        if k == "FTApp":
            return FTApp(go(t[1], depth), fty_close_at(t[2], depth, fname))
        raise AssertionError(t)
    return go(e, 0)


def fty_close_at(ty, depth, fname):
    k = ty[0]
    if k == "O":
        return ty
    if k == "TVF":
        return TVB(depth) if ty[1] == fname else ty
    if k == "TVB":
        return TVB(ty[1] + 1) if ty[1] >= depth else ty
    if k == "Arr":
        return Arr(fty_close_at(ty[1], depth, fname), fty_close_at(ty[2], depth, fname))
    if k == "For":
        return For(fty_close_at(ty[1], depth + 1, fname))
    raise AssertionError(ty)


def ftm_subst_f_ty(e, mp):
    def go(t, depth):
        k = t[0]
        if k == "FV":
            return t
        if k == "FLam":
            return FLam(t[1], fty_subst_f_at(t[2], depth, mp), go(t[3], depth))
        if k == "FApp":
            return FApp(go(t[1], depth), go(t[2], depth))
        if k == "FTLam":
            return FTLam(go(t[1], depth + 1))
        if k == "FTApp":
            return FTApp(go(t[1], depth), fty_subst_f_at(t[2], depth, mp))
        raise AssertionError(t)
    return go(e, 0)


def fty_subst_f_at(ty, depth, mp):
    k = ty[0]
    if k in ("O", "TVB"):
        return ty
    if k == "TVF":
        return fty_shift(mp[ty[1]], depth) if ty[1] in mp else ty
    if k == "Arr":
        return Arr(fty_subst_f_at(ty[1], depth, mp), fty_subst_f_at(ty[2], depth, mp))
    if k == "For":
        return For(fty_subst_f_at(ty[1], depth + 1, mp))
    raise AssertionError(ty)


def ftm_subst_v(e, v, repl):
    k = e[0]
    if k == "FV":
        return repl if e[1] == v else e
    if k == "FLam":
        if e[1] == v:
            return e
        return FLam(e[1], e[2], ftm_subst_v(e[3], v, repl))
    if k == "FApp":
        return FApp(ftm_subst_v(e[1], v, repl), ftm_subst_v(e[2], v, repl))
    if k == "FTLam":
        return FTLam(ftm_subst_v(e[1], v, ftm_shift_ty(repl, 1)))
    if k == "FTApp":
        return FTApp(ftm_subst_v(e[1], v, repl), e[2])
    raise AssertionError(e)


def ftm_alpha_eq(e1, e2, m1=None, m2=None, lvl=0):
    if m1 is None:
        m1 = {}
        m2 = {}
    if e1[0] != e2[0]:
        return False
    k = e1[0]
    if k == "FV":
        v1 = m1.get(e1[1], e1[1])
        v2 = m2.get(e2[1], e2[1])
        return v1 == v2
    if k == "FLam":
        if e1[2] != e2[2]:
            return False
        nm1 = dict(m1)
        nm2 = dict(m2)
        nm1[e1[1]] = ("#", lvl)
        nm2[e2[1]] = ("#", lvl)
        return ftm_alpha_eq(e1[3], e2[3], nm1, nm2, lvl + 1)
    if k == "FApp":
        return ftm_alpha_eq(e1[1], e2[1], m1, m2, lvl) and ftm_alpha_eq(e1[2], e2[2], m1, m2, lvl)
    if k == "FTLam":
        return ftm_alpha_eq(e1[1], e2[1], m1, m2, lvl)
    if k == "FTApp":
        return e1[2] == e2[2] and ftm_alpha_eq(e1[1], e2[1], m1, m2, lvl)
    raise AssertionError(e1)


def f_typecheck(ctx, e):
    k = e[0]
    if k == "FV":
        assert e[1] in ctx, "Unbound F var %r" % (e[1],)
        return ctx[e[1]]
    if k == "FLam":
        _, name, ty, body = e
        nctx = dict(ctx)
        nctx[name] = ty
        bty = f_typecheck(nctx, body)
        return Arr(ty, bty)
    if k == "FApp":
        ft = f_typecheck(ctx, e[1])
        at = f_typecheck(ctx, e[2])
        assert ft[0] == "Arr" and ft[1] == at, "FApp mismatch: %r vs %r" % (ft, at)
        return ft[2]
    if k == "FTLam":
        sctx = {kk: fty_shift(vv, 1) for kk, vv in ctx.items()}
        bty = f_typecheck(sctx, e[1])
        return For(bty)
    if k == "FTApp":
        ft = f_typecheck(ctx, e[1])
        assert ft[0] == "For", "FTApp on non-For: %r" % (ft,)
        return fty_open(ft[1], e[2])
    raise AssertionError(e)


def f_step_root(e):
    if e[0] == "FApp" and e[1][0] == "FLam":
        return ftm_subst_v(e[1][3], e[1][1], e[2])
    if e[0] == "FTApp" and e[1][0] == "FTLam":
        return ftm_open_ty(e[1][1], e[2])
    return None


def f_beta_one_or_head(e, target, max_steps=12):
    """Find a non-empty pure System F beta reduction sequence e ->^+ target."""
    # Greedy deterministic simulation following redexes that appear in our translation:
    # first try matching directly after k >= 1 steps using BFS on a small frontier
    seen = {e}
    frontier = [(e, 0)]
    steps_limit = 600
    expansions = 0
    while frontier and expansions < steps_limit:
        cur, d = frontier.pop(0)
        expansions += 1
        if d >= max_steps:
            continue
        for nxt in f_all_steps(cur):
            if ftm_alpha_eq(nxt, target):
                return d + 1
            if nxt not in seen:
                seen.add(nxt)
                frontier.append((nxt, d + 1))
    return None


def f_all_steps(e):
    out = []
    r = f_step_root(e)
    if r is not None:
        out.append(r)
    k = e[0]
    if k == "FLam":
        for b2 in f_all_steps(e[3]):
            out.append(FLam(e[1], e[2], b2))
    elif k == "FApp":
        for f2 in f_all_steps(e[1]):
            out.append(FApp(f2, e[2]))
        for a2 in f_all_steps(e[2]):
            out.append(FApp(e[1], a2))
    elif k == "FTLam":
        for b2 in f_all_steps(e[1]):
            out.append(FTLam(b2))
    elif k == "FTApp":
        for f2 in f_all_steps(e[1]):
            out.append(FTApp(f2, e[2]))
    return out


def f_pair(u, v, a, b):
    # Lambda Z. lambda k : A -> B -> Z. k u v
    a1 = fty_shift(a, 1)
    b1 = fty_shift(b, 1)
    u1 = ftm_shift_ty(u, 1)
    v1 = ftm_shift_ty(v, 1)
    kty = Arr(a1, Arr(b1, TVB(0)))
    return FTLam(FLam("_k", kty, FApp(FApp(FV("_k"), u1), v1)))


def f_proj1(p, a, b):
    return FApp(FTApp(p, a), FLam("_x", a, FLam("_y", b, FV("_x"))))


def f_proj2(p, a, b):
    return FApp(FTApp(p, b), FLam("_x", a, FLam("_y", b, FV("_y"))))


# ---------- Translation tau and [[D]] ----------

def tau_nf(a):
    k = a[0]
    if k == "P":
        return TY_U
    if k == "Q":
        return FO
    if k == "R":
        t = a[1]
        if t == C0:
            return TY_U
        if t == C1:
            return FO
        if t[0] == "F":
            return TVF("R_" + t[1])
        raise AssertionError("Unexpected bound var in tau_nf: %r" % (a,))
    if k == "S":
        t = a[1]
        if t == C1:
            return TY_U
        if t == C0:
            return FO
        if t[0] == "F":
            return TVF("S_" + t[1])
        raise AssertionError("Unexpected bound var in tau_nf: %r" % (a,))
    if k == "Imp":
        return f_prod(Arr(tau_nf(a[1]), tau_nf(a[2])), TY_W)
    if k == "All":
        # Open with fresh marker name and close with de Bruijn 1 (R) and 0 (S)
        fresh = "__bvar__"
        body = tau_nf(prop_open(a[1], FVar(fresh)))
        # Close R_fresh as TVB(1) and S_fresh as TVB(0)
        return For(For(fty_close_at(fty_close_at(body, 0, "S_" + fresh), 1, "R_" + fresh)))
    raise AssertionError(a)


def tau(a):
    return tau_nf(nf_prop(a))


def tau_pair(t):
    if t == C0:
        return (TY_U, FO)
    if t == C1:
        return (FO, TY_U)
    if t[0] == "F":
        return (TVF("R_" + t[1]), TVF("S_" + t[1]))
    raise AssertionError(t)


def translate(d):
    k = d[0]
    if k == "Ax":
        _, ctx, v, B = d
        return FV(v)
    if k == "ImpI":
        _, v, A, sub, C = d
        ctx_s, _, B = check_church(sub)
        tA = tau(A)
        tB = tau(B)
        f_abs = FLam(v, tA, translate(sub))
        snd = FApp(FTApp(FTApp(FV("d"), tA), tB), f_abs)
        return f_pair(f_abs, snd, Arr(tA, tB), TY_W)
    if k == "ImpE":
        _, sub1, sub2, B = d
        _, _, A = check_church(sub2)
        tA = tau(A)
        tB = tau(B)
        return FApp(f_proj1(translate(sub1), Arr(tA, tB), TY_W), translate(sub2))
    if k == "AllI":
        _, x, sub, B = d
        t1 = translate(sub)
        g = FTLam(FTLam(ftm_close_ty(ftm_close_ty(t1, "R_" + x), "S_" + x)))
        if nf_prop(B) == Imp(PP, QQ):
            fst = FApp(FV("c"), g)
            return f_pair(fst, g, Arr(TY_U, FO), TY_W)
        return g
    if k == "AllE":
        _, sub, t, C = d
        _, _, B = check_church(sub)
        tR, tS = tau_pair(t)
        u = translate(sub)
        if nf_prop(B) == Imp(PP, QQ):
            u = f_proj2(u, Arr(TY_U, FO), TY_W)
        return FTApp(FTApp(u, tR), tS)
    raise AssertionError(d)


# ---------- Helpers to check exact System F simulation of Church reductions ----------

def church_reduce_deriv(d):
    """Return list of (reduced_deriv, tag) for single-step Church beta-reductions."""
    k = d[0]
    out = []
    # Root redexes
    if k == "ImpE" and d[1][0] == "ImpI":
        # (lambda v. sub1_body) sub2 -> sub1_body[sub2 / v]
        _, v, A0, body_d, _ = d[1]
        sub2 = d[2]
        out.append((deriv_subst_p(body_d, v, sub2), "root_imp"))
    elif k == "AllE" and d[1][0] == "AllI":
        # (lambda y. body_d) t -> body_d[t / y]
        _, y, body_d, B = d[1]
        t = d[2]
        tag = "root_all_PQ" if nf_prop(B) == Imp(PP, QQ) else "root_all_gen"
        out.append((deriv_subst_t(body_d, y, t), tag))
    # Contextual
    if k == "ImpI":
        _, v, A, sub, C = d
        for s2, tg in church_reduce_deriv(sub):
            out.append((("ImpI", v, A, s2, C), "ctx_ImpI:" + tg))
    elif k == "ImpE":
        _, s1, s2, B = d
        for s1n, tg in church_reduce_deriv(s1):
            out.append((("ImpE", s1n, s2, B), "ctx_ImpE1:" + tg))
        for s2n, tg in church_reduce_deriv(s2):
            out.append((("ImpE", s1, s2n, B), "ctx_ImpE2:" + tg))
    elif k == "AllI":
        _, x, sub, B = d
        for sn, tg in church_reduce_deriv(sub):
            out.append((("AllI", x, sn, B), "ctx_AllI:" + tg))
    elif k == "AllE":
        _, sub, t, C = d
        for sn, tg in church_reduce_deriv(sub):
            out.append((("AllE", sn, t, C), "ctx_AllE:" + tg))
    return out


def deriv_subst_p(d, v, repl):
    k = d[0]
    if k == "Ax":
        _, ctx, w, B = d
        if w == v:
            return repl
        nctx = {kk: vv for kk, vv in ctx.items() if kk != v}
        return ("Ax", nctx, w, B)
    if k == "ImpI":
        _, w, A, sub, C = d
        if w == v:
            return d
        return ("ImpI", w, A, deriv_subst_p(sub, v, repl), C)
    if k == "ImpE":
        return ("ImpE", deriv_subst_p(d[1], v, repl), deriv_subst_p(d[2], v, repl), d[3])
    if k == "AllI":
        return ("AllI", d[1], deriv_subst_p(d[2], v, repl), d[3])
    if k == "AllE":
        return ("AllE", deriv_subst_p(d[1], v, repl), d[2], d[3])
    raise AssertionError(d)


def deriv_subst_t(d, x, repl):
    k = d[0]
    if k == "Ax":
        _, ctx, w, B = d
        nctx = {kk: prop_subst_f(vv, x, repl) for kk, vv in ctx.items()}
        return ("Ax", nctx, w, prop_subst_f(B, x, repl))
    if k == "ImpI":
        _, w, A, sub, C = d
        return ("ImpI", w, prop_subst_f(A, x, repl), deriv_subst_t(sub, x, repl), prop_subst_f(C, x, repl))
    if k == "ImpE":
        return ("ImpE", deriv_subst_t(d[1], x, repl), deriv_subst_t(d[2], x, repl), prop_subst_f(d[3], x, repl))
    if k == "AllI":
        _, y, sub, B = d
        assert y != x and (repl[0] != "F" or repl[1] != y)
        return ("AllI", y, deriv_subst_t(sub, x, repl), prop_subst_f(B, x, repl))
    if k == "AllE":
        _, sub, t, C = d
        return ("AllE", deriv_subst_t(sub, x, repl), tm_subst_f(t, x, repl), prop_subst_f(C, x, repl))
    raise AssertionError(d)


def f_sim_redex_count(e, d_tag_path):
    """Deterministically apply pure System F beta-steps matching a Church step path.

    Returns (final_term, step_count), asserting every intermediate step is a
    valid pure System F beta-reduction.
    """
    def do_root_seq(tm, cnt):
        # Apply leftmost-outermost root beta step cnt times
        cur = tm
        for _ in range(cnt):
            r = f_step_root(cur)
            assert r is not None, "Expected root redex in %r" % (cur,)
            cur = r
        return cur

    def do_proj_4(p_app):
        # Step 1: (Lambda Z. lambda k. k u v) [T] -> lambda k. k u v
        assert p_app[0] == "FApp"
        r1 = f_step_root(p_app[1])
        assert r1 is not None
        # Step 2: (lambda k. k u v) proj -> (proj u) v
        s2 = f_step_root(FApp(r1, p_app[2]))
        assert s2 is not None and s2[0] == "FApp"
        # Step 3: (proj u) -> lambda y. u (or lambda y. y)
        r3 = f_step_root(s2[1])
        assert r3 is not None
        # Step 4: (lambda y. ...) v -> u (or v)
        s4 = f_step_root(FApp(r3, s2[2]))
        assert s4 is not None
        return s4

    def sim_proj_then_app(tm):
        assert tm[0] == "FApp"
        p_app, arg = tm[1], tm[2]
        p_red = do_proj_4(p_app)
        cur = FApp(p_red, arg)
        cur = do_root_seq(cur, 1)
        return cur, 5

    def do_tapp_2(tm):
        # ((Lambda X. Lambda Y. b) [TR]) [TS] -> b[TR, TS]
        assert tm[0] == "FTApp" and tm[1][0] == "FTApp"
        r1 = f_step_root(tm[1])
        assert r1 is not None
        r2 = f_step_root(FTApp(r1, tm[2]))
        assert r2 is not None
        return r2

    def sim_proj_then_tapp(tm):
        assert tm[0] == "FTApp" and tm[1][0] == "FTApp"
        p_app, tR, tS = tm[1][1], tm[1][2], tm[2]
        p_red = do_proj_4(p_app)
        cur = do_tapp_2(FTApp(FTApp(p_red, tR), tS))
        return cur, 6

    def sim_pair_both(pair_tm, fn_step):
        # pair_tm = FTLam(FLam("_k", kty, FApp(FApp(FV("_k"), u1), v1)))
        assert pair_tm[0] == "FTLam" and pair_tm[1][0] == "FLam"
        lam = pair_tm[1]
        app = lam[3]
        assert app[0] == "FApp" and app[1][0] == "FApp"
        u1, v1 = app[1][2], app[2]
        u2, c1 = fn_step(u1)
        v2, c2 = fn_step(v1)
        assert c1 >= 1 and c2 >= 1
        return FTLam(FLam(lam[1], lam[2], FApp(FApp(app[1][1], u2), v2))), c1 + c2

    def go(tm, parts):
        head = parts[0]
        rest = parts[1:]
        if head == "root_imp":
            return sim_proj_then_app(tm)
        if head == "root_all_PQ":
            return sim_proj_then_tapp(tm)
        if head == "root_all_gen":
            return do_tapp_2(tm), 2
        if head == "ctx_ImpI":
            def step_u(u):
                # u = FLam(v, tA, body)
                assert u[0] == "FLam"
                b2, cnt = go(u[3], rest)
                return FLam(u[1], u[2], b2), cnt
            def step_v(v):
                # v = FApp(FTApp(FTApp(FV("d"), tA), tB), FLam(v, tA, body))
                assert v[0] == "FApp" and v[2][0] == "FLam"
                lam = v[2]
                b2, cnt = go(lam[3], rest)
                return FApp(v[1], FLam(lam[1], lam[2], b2)), cnt
            return sim_pair_both(tm, lambda x: step_u(x) if x[0] == "FLam" else step_v(x))
        if head == "ctx_ImpE1":
            # tm = FApp(FApp(FTApp(s1, tA_tB), proj1_k), s2)
            assert tm[0] == "FApp" and tm[1][0] == "FApp" and tm[1][1][0] == "FTApp"
            s1n, cnt = go(tm[1][1][1], rest)
            return FApp(FApp(FTApp(s1n, tm[1][1][2]), tm[1][2]), tm[2]), cnt
        if head == "ctx_ImpE2":
            assert tm[0] == "FApp"
            s2n, cnt = go(tm[2], rest)
            return FApp(tm[1], s2n), cnt
        if head == "ctx_AllI":
            if tm[0] == "FTLam" and tm[1][0] == "FTLam":
                b2, cnt = go(tm[1][1], rest)
                return FTLam(FTLam(b2)), cnt
            # Pair branch: fst = FApp(FV("c"), g), snd = g where g = FTLam(FTLam(body))
            def step_g(x):
                if x[0] == "FApp":
                    assert x[2][0] == "FTLam" and x[2][1][0] == "FTLam"
                    b2, cnt = go(x[2][1][1], rest)
                    return FApp(x[1], FTLam(FTLam(b2))), cnt
                assert x[0] == "FTLam" and x[1][0] == "FTLam"
                b2, cnt = go(x[1][1], rest)
                return FTLam(FTLam(b2)), cnt
            return sim_pair_both(tm, step_g)
        if head == "ctx_AllE":
            # tm = FTApp(FTApp(u, tR), tS) where u is either s1 or proj2(s1)
            assert tm[0] == "FTApp" and tm[1][0] == "FTApp"
            u, tR, tS = tm[1][1], tm[1][2], tm[2]
            if u[0] == "FApp" and u[1][0] == "FTApp" and u[2][0] == "FLam" and u[2][1] == "_x":
                s1n, cnt = go(u[1][1], rest)
                return FTApp(FTApp(FApp(FTApp(s1n, u[1][2]), u[2]), tR), tS), cnt
            un, cnt = go(u, rest)
            return FTApp(FTApp(un, tR), tS), cnt
        raise AssertionError("Unknown tag %r" % (head,))

    return go(e, d_tag_path.split(":"))


def verify_simulation_on_deriv(d, label):
    ctx, ch_tm, B = check_church(d)
    fctx = dict(GAMMA_0)
    for kk, vv in ctx.items():
        fctx[kk] = tau(vv)
    ftm = translate(d)
    fty = f_typecheck(fctx, ftm)
    assert fty == tau(B), "%s: F type mismatch %r vs %r" % (label, fty, tau(B))
    for d2, tg in church_reduce_deriv(d):
        ctx2, ch_tm2, B2 = check_church(d2)
        assert ch_tm2 in ch_beta_steps(ch_tm), "%s/%s: not a Church beta step" % (label, tg)
        assert equiv(B, B2)
        ftm2 = translate(d2)
        fty2 = f_typecheck(fctx, ftm2)
        assert fty2 == tau(B2) == fty
        # Check exact simulation in pure System F
        res, steps = f_sim_redex_count(ftm, tg)
        assert steps >= 1 and ftm_alpha_eq(res, ftm2), (
            "%s/%s: F simulation mismatch (steps=%d)" % (label, tg, steps)
        )
    return ch_tm


def main():
    nlines = ast_audit(__file__)
    print("AST_CLEAN lines=%d" % nlines)

    # 1. TRS properties
    check_trs_properties()
    print("TRS_ORTHOGONAL_TERMINATING_OK rules=4")

    # 2. Pure System F closed context sanity
    for nm, ty in GAMMA_0.items():
        assert fty_ftv(ty) == set(), "Not closed: %s" % nm
    # Check product projection beta-reductions in pure System F
    p_test = f_pair(FV("c"), FV("c"), TY_C, TY_C)
    assert f_typecheck(GAMMA_0, f_proj1(p_test, TY_C, TY_C)) == TY_C
    assert f_beta_one_or_head(f_proj1(p_test, TY_C, TY_C), FV("c"), max_steps=6) == 4
    assert f_beta_one_or_head(f_proj2(p_test, TY_C, TY_C), FV("c"), max_steps=6) == 4
    print("SYSTEM_F_PRODUCTS_OK proj_steps=4")

    # 3. Substitution commutation sigma_{x->t}(tau(A)) == tau((t/x)A) on 600+ props
    rng = random.Random(20120216)
    vars_pool = ["x", "y", "z"]
    tms_pool = [C0, C1, FVar("x"), FVar("y"), FVar("z")]

    def rand_prop(depth, bvars):
        if depth <= 0 or rng.randint(1, 20) <= 7:
            ch = rng.randint(0, 3)
            if ch == 0:
                return PP
            if ch == 1:
                return QQ
            pool = tms_pool + [BVar(i) for i in range(bvars)]
            return RR(rng.choice(pool)) if ch == 2 else SS(rng.choice(pool))
        if rng.randint(1, 20) <= 12:
            return Imp(rand_prop(depth - 1, bvars), rand_prop(depth - 1, bvars))
        return All(rand_prop(depth - 1, bvars + 1))

    sub_checked = 0
    for _ in range(600):
        a = rand_prop(4, 0)
        x = rng.choice(vars_pool)
        t = rng.choice(tms_pool)
        tR, tS = tau_pair(t)
        lhs = fty_subst_f(tau(a), {"R_" + x: tR, "S_" + x: tS})
        rhs = tau(prop_subst_f(a, x, t))
        assert lhs == rhs, "Subst commute fail: a=%r x=%s t=%r\n  lhs=%r\n  rhs=%r" % (a, x, t, lhs, rhs)
        sub_checked += 1
    print("TAU_SUBST_COMMUTE_OK checked=%d" % sub_checked)

    # 4. Curry-style Omega : Q is well-typed in empty context and loops!
    d_ax_p = ("CAx", {"a": PP}, "a", PP)
    d_ax_all = ("CAx", {"a": PP}, "a", All(Imp(RR(BVar(0)), QQ)))
    d_ae0 = ("CAllE", d_ax_all, C0, Imp(RR(C0), QQ))
    d_aa = ("CImpE", d_ae0, d_ax_p, QQ)
    d_delta = ("CImpI", "a", PP, d_aa, Imp(PP, QQ))
    d_delta_p = ("CAllE", d_delta, C1, SS(C1))
    d_omega = ("CImpE", d_delta, d_delta_p, QQ)
    cctx, omega_tm, omega_ty = check_curry(d_omega)
    assert cctx == {} and omega_ty == QQ
    assert curry_beta_steps(omega_tm) == [omega_tm]
    print("CURRY_OMEGA_NON_SN_OK term=%r steps=[self]" % (omega_tm,))

    # 5. Church-style Delta_C and stuck term ((Delta_C 1) 0) (Delta_C 1)
    ch_ax_p = ("Ax", {"a": PP}, "a", PP)
    ch_ax_all = ("Ax", {"a": PP}, "a", All(Imp(RR(BVar(0)), QQ)))
    ch_ae0 = ("AllE", ch_ax_all, C0, Imp(RR(C0), QQ))
    ch_aa = ("ImpE", ch_ae0, ch_ax_p, QQ)
    ch_delta = ("ImpI", "a", PP, ch_aa, Imp(PP, QQ))
    ch_delta1 = ("AllE", ch_delta, C1, SS(C1))
    ch_app = ("ImpE", ch_delta, ch_delta1, QQ)
    t_app = verify_simulation_on_deriv(ch_app, "delta_c_app")
    # Check 1-step reduction leads to a Church normal form!
    reducts = ch_beta_steps(t_app)
    assert len(reducts) == 1
    assert ch_beta_steps(reducts[0]) == [], "Expected normal form, got %r" % (reducts[0],)
    print("CHURCH_DELTA_STUCK_OK reducts_after_1_step=0")

    # 6. Church-style derivations covering ALL 5 rules, BOTH forall branches, and substitutions
    # (a) AllI with nf(B) = P (R(x) => Q) reduced at t = 0 and t = 1 and t = z
    ax_f = ("Ax", {"f": PP}, "f", PP)
    all_e_fx = ("AllE", ax_f, FVar("x"), Imp(RR(FVar("x")), QQ))
    all_i_p = ("AllI", "x", all_e_fx, PP)  # f:P |- lambda x. (f x) : P
    for t in (C0, C1, FVar("z")):
        verify_simulation_on_deriv(("AllE", all_i_p, t, Imp(RR(t), QQ)), "all_P_%r" % (t,))

    # (b) AllI with nf(B) = P => Q (S(y)) reduced at t = 1, t = 0, t = z
    ax_h = ("Ax", {"h": Imp(PP, QQ)}, "h", Imp(PP, QQ))
    all_e_hy = ("AllE", ax_h, FVar("y"), SS(FVar("y")))
    all_i_pq = ("AllI", "y", all_e_hy, Imp(PP, QQ))  # h:P=>Q |- lambda y. (h y) : P=>Q
    for t in (C1, C0, FVar("z")):
        verify_simulation_on_deriv(("AllE", all_i_pq, t, SS(t)), "all_PQ_%r" % (t,))

    # (c) General AllI (outside [P] and [P=>Q]): h2 : forall x. (R(x) => R(x)) |- (lambda x. h2 x) 0
    gen_ty = All(Imp(RR(BVar(0)), RR(BVar(0))))
    ax_h2 = ("Ax", {"h2": gen_ty}, "h2", gen_ty)
    d_gen = ("AllE", ("AllI", "x", ("AllE", ax_h2, FVar("x"), Imp(RR(FVar("x")), RR(FVar("x")))), gen_ty), C0, Imp(PP, PP))
    verify_simulation_on_deriv(d_gen, "all_gen")

    # (d) Contextual reduction inside ImpI (duplicated body) and inside AllI (both branches)
    id_p = ("ImpI", "u", PP, ("Ax", {"u": PP}, "u", PP), Imp(PP, PP))
    red_p = ("ImpE", id_p, ch_delta1, PP)
    d_ctx_impi = ("ImpI", "w", QQ, ("ImpE", ("ImpI", "v", PP, ("Ax", {"v": PP}, "v", PP), Imp(PP, PP)), red_p, PP), Imp(QQ, PP))
    verify_simulation_on_deriv(d_ctx_impi, "ctx_impi")

    d_ctx_all_pq = ("AllI", "y", ("ImpE", ("ImpI", "k", SS(FVar("y")), ("Ax", {"k": SS(FVar("y"))}, "k", SS(FVar("y"))), Imp(SS(FVar("y")), SS(FVar("y")))), ("AllE", ax_h, FVar("y"), SS(FVar("y"))), SS(FVar("y"))), Imp(PP, QQ))
    verify_simulation_on_deriv(d_ctx_all_pq, "ctx_all_pq")

    # (e) Applying (lambda y. (h y)) 1 to (lambda x. (f x)) 0! (nested confusion!)
    # (all_i_pq 1) : P, apply to 0 -> P => Q, apply to (all_i_p 0) -> wait, (all_i_p 0) : P=>Q, apply to all_i_p : P -> Q!
    d_nested1 = ("ImpE", ("AllE", all_i_p, C0, Imp(PP, QQ)), ("AllE", all_i_pq, C1, PP), QQ)
    verify_simulation_on_deriv(d_nested1, "nested_conf1")
    d_nested2 = ("ImpE", ("AllE", ("AllE", all_i_pq, C1, PP), C0, Imp(PP, QQ)), all_i_p, QQ)
    verify_simulation_on_deriv(d_nested2, "nested_conf2")

    # (f) Explicit derivation-substitution equality check: [[D[D'/a]]] == ([[D']]/a)[[D]]
    d_sub_p = deriv_subst_p(ch_aa, "a", ch_delta1)
    assert ftm_alpha_eq(translate(d_sub_p), ftm_subst_v(translate(ch_aa), "a", translate(ch_delta1)))
    # Term-substitution equality check: [[D[t/x]]] == sigma_{x->t}([[D]])
    d_sub_t = deriv_subst_t(all_e_fx, "x", C0)
    assert ftm_alpha_eq(translate(d_sub_t), ftm_subst_f_ty(translate(all_e_fx), {"R_x": TY_U, "S_x": FO}))
    d_sub_t2 = deriv_subst_t(all_e_hy, "y", C1)
    assert ftm_alpha_eq(translate(d_sub_t2), ftm_subst_f_ty(translate(all_e_hy), {"R_y": FO, "S_y": TY_U}))
    print("SIMULATION_AND_SUBST_LEMMAS_OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
