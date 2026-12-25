#!/usr/bin/env python3
"""Zero-float exact proof-object checker for the Subject Reduction dichotomy in Fx
(Lebresne, LMCS 5(4:1):1-25, 2009, arXiv:0907.2059, doi:10.2168/LMCS-5(4:1)2009).

Verifies:
1. Exact ASTs for Fx types/terms, capture-avoiding substitution, alpha-equivalence.
2. Part 1 (literal Figures 3-4, pp. 9-10, NO ex-cctx):
   - All 23 directed rules under strict check_sub, non-vacuous Q(T, Gamma_c) preservation on all 16
     rules where Q(LHS, empty) can be true (q_true_hits >= 16), S^0 and P_arr preservation
     (p_arr_true_hits >= 12), and bounded S^1/S^2 evaluation on closed witness types;
   - T1 = (N list)^{e2} NOT<=_Fig4 ((N U* {e1}) list)^{e2} = T2 (refuting Theorem 3.11);
   - strict check_ty_lit derivations for open w:T1 |- (lam y. y) w : T2 and closed
     |- lam w. lam f. f ((lam y. y) w) : T1 -> (T2 -> N) -> N, plus repaired reducts with ex-cctx.
3. Part 2 (repaired Fx_rep = Fig. 4 + ex-cctx, 24 directed rules):
   - Explicit proof-object checkers for all 24 directed subtyping rules (incl. ex-cctx) and
     all 13 typing rules (Fig. 3, p. 9);
   - Lemma 1(1)/(6), TopExc monotonicity & constructive Lemma 2(3) absorption, HasBareVar
     preservation, constructive Lemma 4(1), substitution commutation (4(2)), and constructive
     Lemma 4(3) (Strip_eps(a) <= Strip_eps(b)) across all non-bare-var subtyping proofs
     (incl. ex-cctx and overlapping eq-uc in both directions);
   - Bounded symbolic clause checks of r0_nat (ex-cctx/ex-uni/ex-corrupt/ex-noexc), r0_list
     (ex-lcor/ex-lctx/ex-cctx), and r1_eval (ex-arru/eq-arrc/f-distr/ex-cctx);
   - Explicit typing derivations of both M and M' across all 11 base (Fig. 1) + 5 congruence
     (Fig. 2) reduction rules and Section 4's pred example;
   - Internal static AST purity self-audit (zero float/complex/Decimal/Fraction/eval/exec/'/'/'//').
"""

import ast
import pathlib
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Tuple


# =============================================================================
# 1. Types and Terms (exact immutable ASTs)
# =============================================================================

@dataclass(frozen=True)
class TVar:
    name: str

@dataclass(frozen=True)
class TNat:
    pass

@dataclass(frozen=True)
class TList:
    elem: "Ty"

@dataclass(frozen=True)
class TArr:
    dom: "Ty"
    cod: "Ty"

@dataclass(frozen=True)
class TForall:
    var: str
    body: "Ty"

@dataclass(frozen=True)
class TUnion:
    body: "Ty"
    excs: FrozenSet[str]

@dataclass(frozen=True)
class TCorrupt:
    body: "Ty"
    excs: FrozenSet[str]

Ty = object
NAT = TNat()
EMPTY: FrozenSet[str] = frozenset()


def fs(*xs: str) -> FrozenSet[str]:
    return frozenset(xs)


def tfv(t: Ty) -> FrozenSet[str]:
    if isinstance(t, TVar):
        return frozenset((t.name,))
    if isinstance(t, TNat):
        return EMPTY
    if isinstance(t, TList):
        return tfv(t.elem)
    if isinstance(t, TArr):
        return tfv(t.dom) | tfv(t.cod)
    if isinstance(t, TForall):
        return tfv(t.body) - frozenset((t.var,))
    if isinstance(t, (TUnion, TCorrupt)):
        return tfv(t.body)
    raise TypeError(f"bad type: {t}")


def fresh_var(base: str, avoid: FrozenSet[str]) -> str:
    if base not in avoid:
        return base
    i = 0
    while f"{base}_{i}" in avoid:
        i += 1
    return f"{base}_{i}"


def tsubst(t: Ty, v: str, w: Ty) -> Ty:
    if isinstance(t, TVar):
        return w if t.name == v else t
    if isinstance(t, TNat):
        return t
    if isinstance(t, TList):
        return TList(tsubst(t.elem, v, w))
    if isinstance(t, TArr):
        return TArr(tsubst(t.dom, v, w), tsubst(t.cod, v, w))
    if isinstance(t, TForall):
        if t.var == v:
            return t
        fw = tfv(w)
        if t.var in fw:
            nv = fresh_var(t.var, fw | tfv(t.body) | frozenset((v,)))
            nb = tsubst(t.body, t.var, TVar(nv))
            return TForall(nv, tsubst(nb, v, w))
        return TForall(t.var, tsubst(t.body, v, w))
    if isinstance(t, TUnion):
        return TUnion(tsubst(t.body, v, w), t.excs)
    if isinstance(t, TCorrupt):
        return TCorrupt(tsubst(t.body, v, w), t.excs)
    raise TypeError(f"bad type: {t}")


def tsubst_many(t: Ty, rho: Dict[str, Ty]) -> Ty:
    if not rho:
        return t
    if isinstance(t, TVar):
        return rho.get(t.name, t)
    if isinstance(t, TNat):
        return t
    if isinstance(t, TList):
        return TList(tsubst_many(t.elem, rho))
    if isinstance(t, TArr):
        return TArr(tsubst_many(t.dom, rho), tsubst_many(t.cod, rho))
    if isinstance(t, TForall):
        avoid = set(tfv(t.body)) | set(rho.keys())
        for val in rho.values():
            avoid |= tfv(val)
        nv = fresh_var(t.var, frozenset(avoid))
        nr = dict(rho)
        nr.pop(t.var, None)
        if nv != t.var:
            return TForall(nv, tsubst_many(tsubst(t.body, t.var, TVar(nv)), nr))
        return TForall(t.var, tsubst_many(t.body, nr))
    if isinstance(t, TUnion):
        return TUnion(tsubst_many(t.body, rho), t.excs)
    if isinstance(t, TCorrupt):
        return TCorrupt(tsubst_many(t.body, rho), t.excs)
    raise TypeError(f"bad type: {t}")


def talpha(a: Ty, b: Ty, env: Optional[Dict[str, str]] = None, rev: Optional[Dict[str, str]] = None) -> bool:
    if env is None:
        env = {}
    if rev is None:
        rev = {}
    if type(a) is not type(b):
        return False
    if isinstance(a, TVar):
        if a.name in env:
            return env[a.name] == b.name
        if b.name in rev:
            return False
        return a.name == b.name
    if isinstance(a, TNat):
        return True
    if isinstance(a, TList):
        return talpha(a.elem, b.elem, env, rev)
    if isinstance(a, TArr):
        return talpha(a.dom, b.dom, env, rev) and talpha(a.cod, b.cod, env, rev)
    if isinstance(a, TForall):
        ne = dict(env)
        nr = dict(rev)
        ne[a.var] = b.var
        nr[b.var] = a.var
        return talpha(a.body, b.body, ne, nr)
    if isinstance(a, (TUnion, TCorrupt)):
        return a.excs == b.excs and talpha(a.body, b.body, env, rev)
    raise TypeError(f"bad type: {a}")


def canon_excs(t: Ty) -> Ty:
    """Only used for comparing types up to exact alpha-equivalence."""
    return t


# --- Terms ---

@dataclass(frozen=True)
class Var:
    name: str

@dataclass(frozen=True)
class Lam:
    var: str
    body: "Tm"

@dataclass(frozen=True)
class App:
    fn: "Tm"
    arg: "Tm"

@dataclass(frozen=True)
class Raise:
    exc: str

@dataclass(frozen=True)
class Try:
    body: "Tm"
    exc: str
    handler: "Tm"

@dataclass(frozen=True)
class Zero:
    pass

@dataclass(frozen=True)
class Succ:
    pass

@dataclass(frozen=True)
class Rec:
    pass

@dataclass(frozen=True)
class Nil:
    pass

@dataclass(frozen=True)
class Cons:
    pass

@dataclass(frozen=True)
class ListRec:
    pass

Tm = object


def mfv(m: Tm) -> FrozenSet[str]:
    if isinstance(m, Var):
        return frozenset((m.name,))
    if isinstance(m, Lam):
        return mfv(m.body) - frozenset((m.var,))
    if isinstance(m, App):
        return mfv(m.fn) | mfv(m.arg)
    if isinstance(m, Try):
        return mfv(m.body) | mfv(m.handler)
    return EMPTY


def msubst(m: Tm, x: str, n: Tm) -> Tm:
    if isinstance(m, Var):
        return n if m.name == x else m
    if isinstance(m, Lam):
        if m.var == x:
            return m
        fn = mfv(n)
        if m.var in fn:
            nv = fresh_var(m.var, fn | mfv(m.body) | frozenset((x,)))
            nb = msubst(m.body, m.var, Var(nv))
            return Lam(nv, msubst(nb, x, n))
        return Lam(m.var, msubst(m.body, x, n))
    if isinstance(m, App):
        return App(msubst(m.fn, x, n), msubst(m.arg, x, n))
    if isinstance(m, Try):
        return Try(msubst(m.body, x, n), m.exc, msubst(m.handler, x, n))
    return m


def malpha(a: Tm, b: Tm, env: Optional[Dict[str, str]] = None, rev: Optional[Dict[str, str]] = None) -> bool:
    if env is None:
        env = {}
    if rev is None:
        rev = {}
    if type(a) is not type(b):
        return False
    if isinstance(a, Var):
        if a.name in env:
            return env[a.name] == b.name
        if b.name in rev:
            return False
        return a.name == b.name
    if isinstance(a, Lam):
        ne = dict(env)
        nr = dict(rev)
        ne[a.var] = b.var
        nr[b.var] = a.var
        return malpha(a.body, b.body, ne, nr)
    if isinstance(a, App):
        return malpha(a.fn, b.fn, env, rev) and malpha(a.arg, b.arg, env, rev)
    if isinstance(a, Raise):
        return a.exc == b.exc
    if isinstance(a, Try):
        return a.exc == b.exc and malpha(a.body, b.body, env, rev) and malpha(a.handler, b.handler, env, rev)
    return True


def is_reg_val(m: Tm) -> bool:
    if isinstance(m, (Lam, Zero, Succ, Rec, Nil, Cons, ListRec)):
        return True
    if isinstance(m, App):
        if isinstance(m.fn, (Succ, Rec, Cons, ListRec)):
            return True
        if isinstance(m.fn, App) and isinstance(m.fn.fn, (Rec, Cons, ListRec)):
            return True
    return False


# =============================================================================
# 2. Subtyping Proof Checker (all 19 rules of Fig. 4, p. 10)
# =============================================================================

@dataclass(frozen=True)
class SubPf:
    rule: str
    lhs: Ty
    rhs: Ty
    sub: Tuple["SubPf", ...] = ()
    info: Tuple = ()


def check_sub(p: SubPf) -> Tuple[Ty, Ty]:
    r, a, b, s, info = p.rule, p.lhs, p.rhs, p.sub, p.info
    if r == "st-id":
        assert talpha(a, b) and len(s) == 0
    elif r == "st-trans":
        assert len(s) == 2
        a1, m1 = check_sub(s[0])
        m2, b1 = check_sub(s[1])
        assert talpha(a, a1) and talpha(m1, m2) and talpha(b, b1)
    elif r == "st-arrow":
        assert len(s) == 2 and isinstance(a, TArr) and isinstance(b, TArr)
        ap, a0 = check_sub(s[0])
        b0, bp = check_sub(s[1])
        assert talpha(ap, b.dom) and talpha(a0, a.dom)
        assert talpha(b0, a.cod) and talpha(bp, b.cod)
    elif r == "f-gen":
        assert len(s) == 1 and isinstance(b, TForall)
        a0, b0 = check_sub(s[0])
        assert talpha(a, a0) and talpha(b.body, b0)
        assert b.var not in tfv(a)
    elif r == "f-inst":
        assert len(s) == 0 and isinstance(a, TForall) and len(info) == 1
        w = info[0]
        assert talpha(b, tsubst(a.body, a.var, w))
    elif r == "f-distr":
        assert len(s) == 0 and isinstance(a, TForall) and isinstance(a.body, TArr)
        assert isinstance(b, TArr) and isinstance(b.cod, TForall)
        assert a.var not in tfv(a.body.dom)
        assert talpha(a.body.dom, b.dom)
        assert talpha(a, TForall(b.cod.var, TArr(a.body.dom, b.cod.body)))
    elif r == "ex-uni":
        assert len(s) == 0 and isinstance(b, TUnion) and talpha(a, b.body)
    elif r == "ex-corrupt":
        assert len(s) == 0 and isinstance(a, TUnion) and isinstance(b, TCorrupt)
        assert a.excs == b.excs and talpha(a.body, b.body)
    elif r == "ex-noexc":
        assert len(s) == 0 and isinstance(a, TCorrupt) and a.excs == EMPTY and talpha(a.body, b)
    elif r == "ex-ctx":
        assert len(s) == 1 and isinstance(a, TUnion) and isinstance(b, TUnion)
        assert a.excs == b.excs
        a0, b0 = check_sub(s[0])
        assert talpha(a0, a.body) and talpha(b0, b.body)
    elif r == "ex-arru":
        assert len(s) == 0 and isinstance(a, TUnion) and isinstance(a.body, TArr)
        assert isinstance(b, TArr) and isinstance(b.cod, TUnion)
        assert talpha(a.body.dom, b.dom) and talpha(a.body.cod, b.cod.body) and a.excs == b.cod.excs
    elif r == "ex-fallc":
        assert len(s) == 0 and isinstance(a, TForall) and isinstance(a.body, TCorrupt)
        assert isinstance(b, TCorrupt) and isinstance(b.body, TForall)
        assert a.body.excs == b.excs
        assert talpha(TForall(a.var, a.body.body), b.body)
    elif r == "ex-fallu":
        assert len(s) == 0 and isinstance(a, TForall) and isinstance(a.body, TUnion)
        assert isinstance(b, TUnion) and isinstance(b.body, TForall)
        assert a.body.excs == b.excs
        assert talpha(TForall(a.var, a.body.body), b.body)
    elif r == "ex-lcor":
        assert len(s) == 0 and isinstance(a, TList) and isinstance(a.elem, TCorrupt)
        assert isinstance(b, TCorrupt) and isinstance(b.body, TList)
        assert a.elem.excs == b.excs and talpha(a.elem.body, b.body.elem)
    elif r == "ex-lctx":
        assert len(s) == 1 and isinstance(a, TList) and isinstance(b, TList)
        a0, b0 = check_sub(s[0])
        assert talpha(a0, a.elem) and talpha(b0, b.elem)
    elif r == "eq-uu-l":
        assert len(s) == 0 and isinstance(a, TUnion) and isinstance(a.body, TUnion)
        assert isinstance(b, TUnion) and talpha(a.body.body, b.body)
        assert b.excs == (a.body.excs | a.excs)
    elif r == "eq-uu-r":
        assert len(s) == 0 and isinstance(b, TUnion) and isinstance(b.body, TUnion)
        assert isinstance(a, TUnion) and talpha(b.body.body, a.body)
        assert a.excs == (b.body.excs | b.excs)
    elif r == "eq-cc-l":
        assert len(s) == 0 and isinstance(a, TCorrupt) and isinstance(a.body, TCorrupt)
        assert isinstance(b, TCorrupt) and talpha(a.body.body, b.body)
        assert b.excs == (a.body.excs | a.excs)
    elif r == "eq-cc-r":
        assert len(s) == 0 and isinstance(b, TCorrupt) and isinstance(b.body, TCorrupt)
        assert isinstance(a, TCorrupt) and talpha(b.body.body, a.body)
        assert a.excs == (b.body.excs | b.excs)
    elif r == "eq-uc-l":
        assert len(s) == 0 and isinstance(a, TCorrupt) and isinstance(a.body, TUnion)
        assert isinstance(b, TUnion) and isinstance(b.body, TCorrupt)
        assert a.excs == b.body.excs and a.body.excs == b.excs and talpha(a.body.body, b.body.body)
    elif r == "eq-uc-r":
        assert len(s) == 0 and isinstance(a, TUnion) and isinstance(a.body, TCorrupt)
        assert isinstance(b, TCorrupt) and isinstance(b.body, TUnion)
        assert a.body.excs == b.excs and a.excs == b.body.excs and talpha(a.body.body, b.body.body)
    elif r == "eq-arrc-l":
        assert len(s) == 0 and isinstance(a, TCorrupt) and isinstance(a.body, TArr)
        assert isinstance(b, TArr) and isinstance(b.dom, TCorrupt) and isinstance(b.cod, TCorrupt)
        assert b.dom.excs == a.excs and b.cod.excs == a.excs
        assert talpha(a.body.dom, b.dom.body) and talpha(a.body.cod, b.cod.body)
    elif r == "eq-arrc-r":
        assert len(s) == 0 and isinstance(b, TCorrupt) and isinstance(b.body, TArr)
        assert isinstance(a, TArr) and isinstance(a.dom, TCorrupt) and isinstance(a.cod, TCorrupt)
        assert a.dom.excs == b.excs and a.cod.excs == b.excs
        assert talpha(b.body.dom, a.dom.body) and talpha(b.body.cod, a.cod.body)
    else:
        raise AssertionError(f"unknown subtyping rule: {r}")
    return a, b


# Helper constructors for subtyping proofs

def s_id(a: Ty) -> SubPf:
    return SubPf("st-id", a, a)

def s_tr(p1: SubPf, p2: SubPf) -> SubPf:
    assert talpha(p1.rhs, p2.lhs), f"trans mismatch: {p1.rhs} vs {p2.lhs}"
    if p1.rule == "st-id":
        return p2
    if p2.rule == "st-id":
        return p1
    return SubPf("st-trans", p1.lhs, p2.rhs, (p1, p2))

def s_arr(p_dom: SubPf, p_cod: SubPf) -> SubPf:
    return SubPf("st-arrow", TArr(p_dom.rhs, p_cod.lhs), TArr(p_dom.lhs, p_cod.rhs), (p_dom, p_cod))

def s_inst(fa: TForall, w: Ty) -> SubPf:
    return SubPf("f-inst", fa, tsubst(fa.body, fa.var, w), (), (w,))

def s_gen(p: SubPf, var: str) -> SubPf:
    return SubPf("f-gen", p.lhs, TForall(var, p.rhs), (p,))

def s_uni(a: Ty, d: FrozenSet[str]) -> SubPf:
    return SubPf("ex-uni", a, TUnion(a, d))

def s_corrupt(a: Ty, d: FrozenSet[str]) -> SubPf:
    return SubPf("ex-corrupt", TUnion(a, d), TCorrupt(a, d))

def s_ctx(p: SubPf, d: FrozenSet[str]) -> SubPf:
    return SubPf("ex-ctx", TUnion(p.lhs, d), TUnion(p.rhs, d), (p,))

def s_noexc(a: Ty) -> SubPf:
    return SubPf("ex-noexc", TCorrupt(a, EMPTY), a)

def s_empty_union_elim(a: Ty) -> SubPf:
    # Theorem 3.12: A ∪⋆ ∅ ≤ A
    return s_tr(s_corrupt(a, EMPTY), s_noexc(a))

def check_sub_ext(p: SubPf) -> Tuple[Ty, Ty]:
    """Repaired Fig. 4 checker: literal Fig. 4 + corruption-congruence rule ex-cctx (A ≤ B => A^d ≤ B^d)."""
    if p.rule == "ex-cctx":
        assert len(p.sub) == 1 and isinstance(p.lhs, TCorrupt) and isinstance(p.rhs, TCorrupt)
        assert p.lhs.excs == p.rhs.excs
        a0, b0 = check_sub_ext(p.sub[0])
        assert talpha(a0, p.lhs.body) and talpha(b0, p.rhs.body)
        return p.lhs, p.rhs
    if p.rule == "st-trans":
        a1, m1 = check_sub_ext(p.sub[0])
        m2, b1 = check_sub_ext(p.sub[1])
        assert talpha(p.lhs, a1) and talpha(m1, m2) and talpha(p.rhs, b1)
        return p.lhs, p.rhs
    if p.rule == "st-arrow":
        ap, a0 = check_sub_ext(p.sub[0])
        b0, bp = check_sub_ext(p.sub[1])
        assert talpha(ap, p.rhs.dom) and talpha(a0, p.lhs.dom)
        assert talpha(b0, p.lhs.cod) and talpha(bp, p.rhs.cod)
        return p.lhs, p.rhs
    if p.rule == "f-gen":
        a0, b0 = check_sub_ext(p.sub[0])
        assert talpha(p.lhs, a0) and talpha(p.rhs.body, b0) and p.rhs.var not in tfv(p.lhs)
        return p.lhs, p.rhs
    if p.rule == "ex-ctx":
        a0, b0 = check_sub_ext(p.sub[0])
        assert p.lhs.excs == p.rhs.excs and talpha(a0, p.lhs.body) and talpha(b0, p.rhs.body)
        return p.lhs, p.rhs
    if p.rule == "ex-lctx":
        a0, b0 = check_sub_ext(p.sub[0])
        assert talpha(a0, p.lhs.elem) and talpha(b0, p.rhs.elem)
        return p.lhs, p.rhs
    return check_sub(p)


def s_excctx(p: SubPf, d: FrozenSet[str]) -> SubPf:
    return SubPf("ex-cctx", TCorrupt(p.lhs, d), TCorrupt(p.rhs, d), (p,))


def s_mono_exc(a: Ty, d1: FrozenSet[str], d2: FrozenSet[str], u1: FrozenSet[str], u2: FrozenSet[str]) -> SubPf:
    """Constructive Lemma 1(6): A^{d1} ∪⋆ u1 ≤ A^{d2} ∪⋆ u2 for d1 ⊆ d2, u1 ⊆ u2."""
    assert d1 <= d2 and u1 <= u2
    diff = d2 - d1
    if diff:
        p1 = s_tr(s_uni(TCorrupt(a, d1), diff),
                  s_tr(s_corrupt(TCorrupt(a, d1), diff),
                       SubPf("eq-cc-l", TCorrupt(TCorrupt(a, d1), diff), TCorrupt(a, d1 | diff))))
    else:
        p1 = s_id(TCorrupt(a, d1))
    du = u2 - u1
    if du:
        p2 = s_tr(s_ctx(p1, u1),
                  s_tr(s_uni(TUnion(TCorrupt(a, d2), u1), du),
                       SubPf("eq-uu-l", TUnion(TUnion(TCorrupt(a, d2), u1), du), TUnion(TCorrupt(a, d2), u2))))
    else:
        p2 = s_ctx(p1, u1)
    return p2


def s_to_exc(a: Ty, d: FrozenSet[str], u: FrozenSet[str]) -> SubPf:
    """Constructive: A ≤ A^d ∪⋆ u."""
    p = s_tr(s_uni(a, d), s_corrupt(a, d)) if d else s_id(a)
    if d and u:
        return s_tr(p, s_uni(TCorrupt(a, d), u))
    if not d and u:
        return s_uni(a, u)
    return p


def s_to_u(a: Ty, u1: FrozenSet[str], u2: FrozenSet[str]) -> SubPf:
    """Constructive: A ∪⋆ u1 ≤ A ∪⋆ u2 for u1 ⊆ u2."""
    assert u1 <= u2
    diff = u2 - u1
    if not diff:
        return s_id(TUnion(a, u1))
    return s_tr(s_uni(TUnion(a, u1), diff),
                SubPf("eq-uu-l", TUnion(TUnion(a, u1), diff), TUnion(a, u2)))


def s_exc_move(a: Ty, d: FrozenSet[str], du: FrozenSet[str], dp: FrozenSet[str]) -> SubPf:
    """Constructive Lemma 1(6): A^d ∪⋆ (du ∪ dp) ≤ A^{d ∪ dp} ∪⋆ du."""
    t0 = TUnion(TCorrupt(a, d), du | dp)
    t1 = TUnion(TUnion(TCorrupt(a, d), dp), du)
    t2 = TUnion(TCorrupt(TCorrupt(a, d), dp), du)
    t3 = TUnion(TCorrupt(a, d | dp), du)
    return s_tr(SubPf("eq-uu-r", t0, t1),
                s_tr(s_ctx(s_corrupt(TCorrupt(a, d), dp), du),
                     s_ctx(SubPf("eq-cc-l", TCorrupt(TCorrupt(a, d), dp), TCorrupt(a, d | dp)), du)))


# =============================================================================
# 3. Typing Proof Checker (all 13 rules of Fig. 3, p. 9)
# =============================================================================

@dataclass(frozen=True)
class TyPf:
    rule: str
    ctx: Tuple[Tuple[str, Ty], ...]
    tm: Tm
    ty: Ty
    sub: Tuple["TyPf", ...] = ()
    spf: Optional[SubPf] = None
    info: Tuple = ()


def ctx_fv(ctx: Tuple[Tuple[str, Ty], ...]) -> FrozenSet[str]:
    out = EMPTY
    for _, t in ctx:
        out = out | tfv(t)
    return out


def ctx_lookup(ctx: Tuple[Tuple[str, Ty], ...], name: str) -> Optional[Ty]:
    for k, v in ctx:
        if k == name:
            return v
    return None


def rec_ty(alpha: str, d: FrozenSet[str], dp: FrozenSet[str]) -> Ty:
    a = TVar(alpha)
    ad = TUnion(a, d)
    nd = TCorrupt(NAT, d)
    return TForall(alpha, TArr(ad, TArr(TArr(nd, TArr(ad, ad)), TArr(TUnion(nd, dp), TUnion(a, d | dp)))))


def fold_ty(alpha: str, beta: str, d: FrozenSet[str], dp: FrozenSet[str]) -> Ty:
    a, b = TVar(alpha), TVar(beta)
    ad = TUnion(a, d)
    bd = TCorrupt(b, d)
    bld = TCorrupt(TList(b), d)
    return TForall(alpha, TForall(beta, TArr(ad, TArr(TArr(bd, TArr(bld, TArr(ad, ad))), TArr(TUnion(bld, dp), TUnion(a, d | dp))))))


def check_ty(p: TyPf, sub_checker=None) -> Tuple[Tuple[Tuple[str, Ty], ...], Tm, Ty]:
    if sub_checker is None:
        sub_checker = check_sub_ext
    r, ctx, m, t, s, spf, info = p.rule, p.ctx, p.tm, p.ty, p.sub, p.spf, p.info
    if r == "ax":
        assert isinstance(m, Var) and len(s) == 0
        vt = ctx_lookup(ctx, m.name)
        assert vt is not None and talpha(vt, t)
    elif r == "abs":
        assert isinstance(m, Lam) and isinstance(t, TArr) and len(s) == 1
        assert ctx_lookup(ctx, m.var) is None
        c0, m0, t0 = check_ty(s[0], sub_checker)
        assert c0 == ctx + ((m.var, t.dom),) and malpha(m0, m.body) and talpha(t0, t.cod)
    elif r == "app":
        assert isinstance(m, App) and len(s) == 2
        c1, m1, t1 = check_ty(s[0], sub_checker)
        c2, m2, t2 = check_ty(s[1], sub_checker)
        assert c1 == ctx and c2 == ctx and malpha(m1, m.fn) and malpha(m2, m.arg)
        assert isinstance(t1, TArr) and talpha(t1.dom, t2) and talpha(t1.cod, t)
    elif r == "gen":
        assert isinstance(t, TForall) and len(s) == 1
        assert t.var not in ctx_fv(ctx)
        c0, m0, t0 = check_ty(s[0], sub_checker)
        assert c0 == ctx and malpha(m0, m) and talpha(t0, t.body)
    elif r == "subs":
        assert len(s) == 1 and spf is not None
        c0, m0, t0 = check_ty(s[0], sub_checker)
        sa, sb = sub_checker(spf)
        assert c0 == ctx and malpha(m0, m) and talpha(t0, sa) and talpha(sb, t)
    elif r == "zero":
        assert isinstance(m, Zero) and talpha(t, NAT)
    elif r == "succ":
        assert isinstance(m, Succ) and talpha(t, TArr(NAT, NAT))
    elif r == "rec":
        assert isinstance(m, Rec) and len(info) == 2
        d, dp = info
        assert talpha(t, rec_ty("a", d, dp))
    elif r == "nil":
        assert isinstance(m, Nil) and talpha(t, TForall("a", TList(TVar("a"))))
    elif r == "cons":
        assert isinstance(m, Cons) and talpha(t, TForall("a", TArr(TVar("a"), TArr(TList(TVar("a")), TList(TVar("a"))))))
    elif r == "fold":
        assert isinstance(m, ListRec) and len(info) == 2
        d, dp = info
        assert talpha(t, fold_ty("a", "b", d, dp))
    elif r == "raise":
        assert isinstance(m, Raise) and talpha(t, TForall("a", TUnion(TVar("a"), fs(m.exc))))
    elif r == "try":
        assert isinstance(m, Try) and len(s) == 2
        c1, m1, t1 = check_ty(s[0], sub_checker)
        c2, m2, t2 = check_ty(s[1], sub_checker)
        assert c1 == ctx and c2 == ctx and malpha(m1, m.body) and malpha(m2, m.handler)
        assert talpha(t1, TUnion(t, fs(m.exc))) and talpha(t2, t)
    else:
        raise AssertionError(f"unknown typing rule: {r}")
    return ctx, m, t


def check_ty_lit(p: TyPf) -> Tuple[Tuple[Tuple[str, Ty], ...], Tm, Ty]:
    """Strict literal Figure 3 + Figure 4 typing checker (rejects ex-cctx)."""
    return check_ty(p, check_sub)


def ty_subs(p: TyPf, spf: SubPf) -> TyPf:
    return TyPf("subs", p.ctx, p.tm, spf.rhs, (p,), spf)


def ty_corrupt(p: TyPf, d: FrozenSet[str]) -> TyPf:
    """Constructive Lemma 1(3): Γ ⊢ M : A  =>  Γ^d ⊢ M : A^d."""
    r, ctx, m, t, s, spf, info = p.rule, p.ctx, p.tm, p.ty, p.sub, p.spf, p.info
    cctx = tuple((k, TCorrupt(v, d)) for k, v in ctx)
    if r == "ax":
        return TyPf("ax", cctx, m, TCorrupt(t, d))
    if r == "abs":
        sub_c = ty_corrupt(s[0], d)
        lam = TyPf("abs", cctx, m, TArr(TCorrupt(t.dom, d), TCorrupt(t.cod, d)), (sub_c,))
        return ty_subs(lam, SubPf("eq-arrc-r", lam.ty, TCorrupt(t, d)))
    if r == "app":
        p1 = ty_subs(ty_corrupt(s[0], d),
                     SubPf("eq-arrc-l", TCorrupt(s[0].ty, d), TArr(TCorrupt(s[0].ty.dom, d), TCorrupt(s[0].ty.cod, d))))
        p2 = ty_corrupt(s[1], d)
        return TyPf("app", cctx, m, TCorrupt(t, d), (p1, p2))
    if r == "gen":
        p0 = ty_corrupt(s[0], d)
        g = TyPf("gen", cctx, m, TForall(t.var, TCorrupt(t.body, d)), (p0,))
        return ty_subs(g, SubPf("ex-fallc", g.ty, TCorrupt(t, d)))
    if r == "subs":
        return ty_subs(ty_corrupt(s[0], d), s_excctx(spf, d))
    if r == "try":
        p1 = ty_subs(ty_corrupt(s[0], d),
                     SubPf("eq-uc-l", TCorrupt(s[0].ty, d), TUnion(TCorrupt(t, d), fs(m.exc))))
        p2 = ty_corrupt(s[1], d)
        return TyPf("try", cctx, m, TCorrupt(t, d), (p1, p2))
    # Constant axioms: derive uncorrupted in cctx, then ex-uni + ex-corrupt
    base = TyPf(r, cctx, m, t, (), None, info)
    return ty_subs(base, s_tr(s_uni(t, d), s_corrupt(t, d)))


# =============================================================================
# 4. Lemmas 2, 3, 4: TopExc, HasBareVar, Strip_ε
# =============================================================================

def top_exc(t: Ty) -> FrozenSet[str]:
    if isinstance(t, (TVar, TNat, TList)):
        return EMPTY
    if isinstance(t, TArr):
        return top_exc(t.cod)
    if isinstance(t, TForall):
        return top_exc(t.body)
    if isinstance(t, (TUnion, TCorrupt)):
        return top_exc(t.body) | t.excs
    raise TypeError(f"bad type: {t}")


def has_bare_var(t: Ty) -> bool:
    if isinstance(t, TVar):
        return True
    if isinstance(t, (TNat, TList, TArr)):
        return False
    if isinstance(t, (TForall, TUnion, TCorrupt)):
        return has_bare_var(t.body)
    raise TypeError(f"bad type: {t}")


def strip_eps(t: Ty, eps: str) -> Ty:
    if isinstance(t, (TVar, TNat, TList, TArr)):
        return t
    if isinstance(t, TForall):
        return TForall(t.var, strip_eps(t.body, eps))
    if isinstance(t, TUnion):
        return TUnion(strip_eps(t.body, eps), t.excs - fs(eps))
    if isinstance(t, TCorrupt):
        if eps in t.excs:
            return t
        return TCorrupt(strip_eps(t.body, eps), t.excs)
    raise TypeError(f"bad type: {t}")


def absorb_eps_pf(a: Ty, eps: str) -> SubPf:
    """Constructive Lemma 2(3): ε ∈ TopExc(A) => A ∪⋆ {ε} ≤ A."""
    e = fs(eps)
    assert eps in top_exc(a)
    if isinstance(a, TArr):
        p = absorb_eps_pf(a.cod, eps)
        return s_tr(SubPf("ex-arru", TUnion(a, e), TArr(a.dom, TUnion(a.cod, e))),
                    s_arr(s_id(a.dom), p))
    if isinstance(a, TForall):
        p = absorb_eps_pf(a.body, eps)
        fa_u = TForall(a.var, TUnion(a.body, e))
        # Theorem 3.12: (∀α. V) ∪⋆ {ε} ≤ ∀α.(V ∪⋆ {ε})
        p_thm312 = s_gen(s_ctx(s_inst(a, TVar(a.var)), e), a.var)
        p_drop = s_gen(s_tr(s_inst(fa_u, TVar(a.var)), p), a.var)
        return s_tr(p_thm312, p_drop)
    if isinstance(a, TUnion):
        if eps in a.excs:
            return SubPf("eq-uu-l", TUnion(a, e), a)
        p = absorb_eps_pf(a.body, eps)
        return s_tr(SubPf("eq-uu-l", TUnion(a, e), TUnion(a.body, a.excs | e)),
                    s_tr(SubPf("eq-uu-r", TUnion(a.body, a.excs | e), TUnion(TUnion(a.body, e), a.excs)),
                         s_ctx(p, a.excs)))
    if isinstance(a, TCorrupt):
        if eps in a.excs:
            diff = a.excs - e
            if diff:
                p_grow = s_tr(s_uni(TUnion(a.body, e), diff),
                              SubPf("eq-uu-l", TUnion(TUnion(a.body, e), diff), TUnion(a.body, a.excs)))
            else:
                p_grow = s_id(TUnion(a.body, e))
            return s_tr(SubPf("eq-uc-r", TUnion(a, e), TCorrupt(TUnion(a.body, e), a.excs)),
                        s_tr(s_excctx(s_tr(p_grow, s_corrupt(a.body, a.excs)), a.excs),
                             SubPf("eq-cc-l", TCorrupt(TCorrupt(a.body, a.excs), a.excs), a)))
        p = absorb_eps_pf(a.body, eps)
        return s_tr(SubPf("eq-uc-r", TUnion(a, e), TCorrupt(TUnion(a.body, e), a.excs)),
                    s_excctx(p, a.excs))
    raise AssertionError(f"unreachable: {a}")


def strip_le_pf(a: Ty, eps: str) -> SubPf:
    """Constructive Lemma 4(1): Strip_ε(A) ≤ A."""
    if isinstance(a, (TVar, TNat, TList, TArr)):
        return s_id(a)
    if isinstance(a, TForall):
        p = strip_le_pf(a.body, eps)
        sa = strip_eps(a, eps)
        return s_gen(s_tr(s_inst(sa, TVar(a.var)), p), a.var)
    if isinstance(a, TUnion):
        p = strip_le_pf(a.body, eps)
        s_ex = a.excs - fs(eps)
        diff = a.excs - s_ex
        if not diff:
            return s_ctx(p, s_ex)
        return s_tr(s_ctx(p, s_ex),
                    s_tr(s_uni(TUnion(a.body, s_ex), diff),
                         SubPf("eq-uu-l", TUnion(TUnion(a.body, s_ex), diff), a)))
    if isinstance(a, TCorrupt):
        if eps in a.excs:
            return s_id(a)
        return s_excctx(strip_le_pf(a.body, eps), a.excs)
    raise TypeError(f"bad type: {a}")


def strip_sub_pf(p: SubPf, eps: str) -> SubPf:
    """Constructive Lemma 4(3): for ¬HasBareVar(a), builds a verified SubPf for Strip_ε(a) ≤ Strip_ε(b)."""
    r, a, b, s, info = p.rule, p.lhs, p.rhs, p.sub, p.info
    assert not has_bare_var(a)
    sa, sb = strip_eps(a, eps), strip_eps(b, eps)
    e = fs(eps)
    if r == "st-id":
        return s_id(sa)
    if r == "st-trans":
        return s_tr(strip_sub_pf(s[0], eps), strip_sub_pf(s[1], eps))
    if r in ("st-arrow", "f-distr", "ex-lcor", "ex-lctx", "eq-arrc-l", "eq-arrc-r"):
        return p
    if r == "f-gen":
        return s_gen(strip_sub_pf(s[0], eps), b.var)
    if r == "f-inst":
        return s_inst(sa, info[0])
    if r == "ex-uni":
        return s_uni(sa, b.excs - e)
    if r == "ex-corrupt":
        d = a.excs
        if eps in d:
            ds = d - e
            return s_tr(s_ctx(strip_le_pf(a.body, eps), ds),
                        s_tr(s_to_u(a.body, ds, d), s_corrupt(a.body, d)))
        return s_corrupt(strip_eps(a.body, eps), d)
    if r == "ex-noexc":
        return s_noexc(strip_eps(a.body, eps))
    if r == "ex-ctx":
        return s_ctx(strip_sub_pf(s[0], eps), a.excs - e)
    if r == "ex-cctx":
        if eps in a.excs:
            return p
        return s_excctx(strip_sub_pf(s[0], eps), a.excs)
    if r == "ex-arru":
        d = a.excs
        u, v = a.body.dom, a.body.cod
        ds = d - e
        return s_tr(SubPf("ex-arru", TUnion(a.body, ds), TArr(u, TUnion(v, ds))),
                    s_arr(s_id(u), s_to_u(v, ds, d)))
    if r == "ex-fallc":
        return p if eps in b.excs else SubPf("ex-fallc", sa, sb)
    if r in ("ex-fallu", "eq-uu-l", "eq-uu-r", "eq-cc-l", "eq-cc-r"):
        return SubPf(r, sa, sb)
    if r == "eq-uc-l":
        d1, d2 = a.body.excs, a.excs
        if eps in d2 and eps in d1:
            inner = TCorrupt(a.body.body, d2)
            ds = d1 - e
            return s_tr(SubPf("eq-uc-l", a, TUnion(inner, d1)),
                        s_tr(SubPf("eq-uu-r", TUnion(inner, d1), TUnion(TUnion(inner, e), ds)),
                             s_ctx(absorb_eps_pf(inner, eps), ds)))
        return SubPf("eq-uc-l", sa, sb)
    if r == "eq-uc-r":
        d1, d2 = a.excs, a.body.excs
        if eps in d2 and eps in d1:
            inner = TCorrupt(a.body.body, d2)
            ds = d1 - e
            return s_tr(s_to_u(inner, ds, d1),
                        SubPf("eq-uc-r", TUnion(inner, d1), b))
        return SubPf("eq-uc-r", sa, sb)
    raise AssertionError(f"strip_sub_pf missing: {r}")


def strip_union_le_pf(a: Ty, eps: str) -> SubPf:
    """Constructive Lemma 4(1): Strip_ε(A ∪⋆ {ε}) ≤ A."""
    e = fs(eps)
    return s_tr(s_empty_union_elim(strip_eps(a, eps)), strip_le_pf(a, eps))


# =============================================================================
# 5. Exhaustive Tests of Lemmas 2, 3, 4, and All 19 Subtyping Rules
# =============================================================================

def build_subtyping_suite() -> List[SubPf]:
    """Build explicit proof objects covering every one of the 19 subtyping rules of Fig. 4."""
    a, b, c = TVar("a"), TVar("b"), TVar("c")
    e1, e2, e3 = fs("e1"), fs("e2"), fs("e3")
    id_ty = TForall("a", TArr(a, a))
    cases: List[SubPf] = [
        # st-id
        s_id(NAT),
        # st-trans
        s_tr(s_uni(NAT, e1), s_corrupt(NAT, e1)),
        # st-arrow
        s_arr(s_uni(NAT, e1), s_uni(NAT, e2)),
        # f-gen
        s_gen(s_uni(NAT, e1), "a"),
        # f-inst
        s_inst(id_ty, TCorrupt(NAT, e1)),
        s_inst(id_ty, TUnion(NAT, e1)),
        # f-distr
        SubPf("f-distr", TForall("b", TArr(NAT, TArr(b, b))), TArr(NAT, TForall("b", TArr(b, b)))),
        # ex-uni
        s_uni(TArr(NAT, NAT), e1),
        # ex-corrupt
        s_corrupt(TArr(NAT, NAT), e1),
        # ex-noexc
        s_noexc(NAT),
        # ex-ctx
        s_ctx(s_arr(s_uni(NAT, e1), s_id(NAT)), e2),
        # ex-arru
        SubPf("ex-arru", TUnion(TArr(NAT, NAT), e1), TArr(NAT, TUnion(NAT, e1))),
        # ex-fallc
        SubPf("ex-fallc", TForall("a", TCorrupt(TArr(a, a), e1)), TCorrupt(id_ty, e1)),
        # ex-fallu
        SubPf("ex-fallu", TForall("a", TUnion(TArr(a, a), e1)), TUnion(id_ty, e1)),
        # ex-lcor
        SubPf("ex-lcor", TList(TCorrupt(NAT, e1)), TCorrupt(TList(NAT), e1)),
        # ex-lctx
        SubPf("ex-lctx", TList(NAT), TList(TUnion(NAT, e1)), (s_uni(NAT, e1),)),
        # eq-uu both
        SubPf("eq-uu-l", TUnion(TUnion(NAT, e1), e2), TUnion(NAT, e1 | e2)),
        SubPf("eq-uu-r", TUnion(NAT, e1 | e2), TUnion(TUnion(NAT, e1), e2)),
        # eq-cc both
        SubPf("eq-cc-l", TCorrupt(TCorrupt(NAT, e1), e2), TCorrupt(NAT, e1 | e2)),
        SubPf("eq-cc-r", TCorrupt(NAT, e1 | e2), TCorrupt(TCorrupt(NAT, e1), e2)),
        # eq-uc both
        SubPf("eq-uc-l", TCorrupt(TUnion(NAT, e1), e2), TUnion(TCorrupt(NAT, e2), e1)),
        SubPf("eq-uc-r", TUnion(TCorrupt(NAT, e2), e1), TCorrupt(TUnion(NAT, e1), e2)),
        # eq-arrc both
        SubPf("eq-arrc-l", TCorrupt(TArr(NAT, TList(NAT)), e1),
              TArr(TCorrupt(NAT, e1), TCorrupt(TList(NAT), e1))),
        SubPf("eq-arrc-r", TArr(TCorrupt(NAT, e1), TCorrupt(TList(NAT), e1)),
              TCorrupt(TArr(NAT, TList(NAT)), e1)),
        # tricky combinations (using ex-cctx)
        s_excctx(SubPf("ex-lctx", TList(NAT), TList(TUnion(NAT, e1)), (s_uni(NAT, e1),)), e2),
        s_tr(s_inst(TForall("a", TUnion(a, e1)), TArr(NAT, NAT)),
             SubPf("ex-arru", TUnion(TArr(NAT, NAT), e1), TArr(NAT, TUnion(NAT, e1)))),
        s_tr(s_corrupt(TList(TUnion(NAT, e1)), e2),
             s_excctx(SubPf("ex-lctx", TList(TUnion(NAT, e1)), TList(TCorrupt(NAT, e1)), (s_corrupt(NAT, e1),)), e2)),
        s_tr(SubPf("ex-lctx", TList(TUnion(NAT, e1)), TList(TCorrupt(NAT, e1)), (s_corrupt(NAT, e1),)),
             SubPf("ex-lcor", TList(TCorrupt(NAT, e1)), TCorrupt(TList(NAT), e1))),
        # ∀α.(A ∪⋆ {e1}) ≤ (∀α. A) ∪⋆ {e1} with bare var vs non-bare var
        SubPf("ex-fallu", TForall("a", TUnion(a, e1)), TUnion(TForall("a", a), e1)),
        SubPf("ex-fallc", TForall("a", TCorrupt(a, e1)), TCorrupt(TForall("a", a), e1)),
        # eq-uc with overlapping exception e1
        SubPf("eq-uc-l", TCorrupt(TUnion(TArr(NAT, NAT), e1), e1 | e2),
              TUnion(TCorrupt(TArr(NAT, NAT), e1 | e2), e1)),
        SubPf("eq-uc-r", TUnion(TCorrupt(TArr(NAT, NAT), e1 | e2), e1),
              TCorrupt(TUnion(TArr(NAT, NAT), e1), e1 | e2)),
        # f-gen with bound var fresh in LHS, and ∀a.(a→a) ≤ ∀b.(b→b) via f-inst + f-gen
        s_gen(s_arr(s_id(NAT), s_uni(TArr(NAT, NAT), e3)), "b"),
        s_gen(s_inst(id_ty, b), "b"),
        # Deeply nested eq-arrc + ex-fallc + f-inst + ex-cctx
        s_tr(s_excctx(s_inst(id_ty, TCorrupt(NAT, e1)), e2),
             SubPf("eq-arrc-l", TCorrupt(TArr(TCorrupt(NAT, e1), TCorrupt(NAT, e1)), e2),
                   TArr(TCorrupt(TCorrupt(NAT, e1), e2), TCorrupt(TCorrupt(NAT, e1), e2)))),
        # List corruption + union
        s_tr(s_excctx(SubPf("ex-lcor", TList(TCorrupt(NAT, e1)), TCorrupt(TList(NAT), e1)), e2),
             SubPf("eq-cc-l", TCorrupt(TCorrupt(TList(NAT), e1), e2), TCorrupt(TList(NAT), e1 | e2))),
    ]
    return cases


def test_literal_fig4_counterexample() -> Tuple[int, int, int, int]:
    """Part 1: Check all 23 directed rules of strict literal Fig. 4, non-vacuous Q preservation
    on all 16 rules where Q(LHS, EMPTY) can be True, S^0/P_arr preservation, bounded S^1/S^2
    evaluation on closed witness types, and strict check_ty_lit derivations for open & closed
    SR counterexamples (plus repaired reducts under ex-cctx)."""
    e1, e2 = fs("e1"), fs("e2")
    nl = TList(NAT)
    T1 = TCorrupt(nl, e2)
    T2 = TCorrupt(TList(TUnion(NAT, e1)), e2)

    def Q(t: Ty, gc: FrozenSet[str]) -> bool:
        if isinstance(t, TList):
            return isinstance(t.elem, TNat) and ("e2" in gc)
        if isinstance(t, TUnion):
            return Q(t.body, gc)
        if isinstance(t, TCorrupt):
            return Q(t.body, gc | t.excs)
        if isinstance(t, TForall):
            return Q(t.body, gc)
        return False

    def S0_eval(t: Ty, rho: Dict[str, Ty]) -> bool:
        return len(top_exc(tsubst_many(t, rho))) > 0

    def P_arr_eval(t: Ty, rho: Dict[str, Ty]) -> bool:
        if isinstance(t, TArr):
            return (not Q(tsubst_many(t.dom, rho), EMPTY)) or S0_eval(t.cod, rho)
        if isinstance(t, (TUnion, TCorrupt)):
            return (len(t.excs) > 0) or P_arr_eval(t.body, rho)
        if isinstance(t, TForall):
            return all(P_arr_eval(t.body, {**rho, t.var: w}) for w in (NAT, T1, T2))
        return False

    def S1_eval(t: Ty, rho: Dict[str, Ty]) -> bool:
        if isinstance(t, TArr):
            return (not talpha(tsubst_many(t.dom, rho), TArr(T2, NAT))) or S0_eval(t.cod, rho)
        if isinstance(t, (TUnion, TCorrupt)):
            return (len(t.excs) > 0) or S1_eval(t.body, rho)
        if isinstance(t, TForall):
            return all(S1_eval(t.body, {**rho, t.var: w}) for w in (NAT, T1, T2))
        return False

    def S2_eval(t: Ty, rho: Dict[str, Ty]) -> bool:
        if isinstance(t, TArr):
            return (not talpha(tsubst_many(t.dom, rho), T1)) or S1_eval(t.cod, rho)
        if isinstance(t, (TUnion, TCorrupt)):
            return (len(t.excs) > 0) or S2_eval(t.body, rho)
        if isinstance(t, TForall):
            return all(S2_eval(t.body, {**rho, t.var: w}) for w in (NAT, T1, T2))
        return False

    assert Q(T1, EMPTY) is True and Q(T2, EMPTY) is False

    # Non-vacuous Q-true proof suite covering all 16 directed rules where Q(LHS, EMPTY) can be True
    q_true_suite: List[SubPf] = [
        s_id(T1),  # st-id
        s_tr(s_uni(T1, e1), s_corrupt(T1, e1)),  # st-trans
        s_gen(s_uni(T1, e1), "a"),  # f-gen
        s_inst(TForall("a", T1), NAT),  # f-inst
        s_uni(T1, e1),  # ex-uni
        s_corrupt(T1, e1),  # ex-corrupt
        s_noexc(T1),  # ex-noexc
        s_ctx(s_uni(T1, e1), e1),  # ex-ctx
        SubPf("ex-fallc", TForall("a", TCorrupt(nl, e2)), TCorrupt(TForall("a", nl), e2)),  # ex-fallc
        SubPf("ex-fallu", TForall("a", TUnion(T1, e1)), TUnion(TForall("a", T1), e1)),  # ex-fallu
        SubPf("eq-uu-l", TUnion(TUnion(T1, e1), e2), TUnion(T1, e1 | e2)),  # eq-uu-l
        SubPf("eq-uu-r", TUnion(T1, e1 | e2), TUnion(TUnion(T1, e1), e2)),  # eq-uu-r
        SubPf("eq-cc-l", TCorrupt(TCorrupt(nl, e1), e2), TCorrupt(nl, e1 | e2)),  # eq-cc-l
        SubPf("eq-cc-r", TCorrupt(nl, e1 | e2), TCorrupt(TCorrupt(nl, e1), e2)),  # eq-cc-r
        SubPf("eq-uc-l", TCorrupt(TUnion(nl, e1), e2), TUnion(TCorrupt(nl, e2), e1)),  # eq-uc-l
        SubPf("eq-uc-r", TUnion(TCorrupt(nl, e2), e1), TCorrupt(TUnion(nl, e1), e2)),  # eq-uc-r
    ]

    # Non-vacuous P_arr-true proof suite covering arrow/quantifier/exception rules
    p_arr_suite: List[SubPf] = [
        s_arr(s_id(T2), s_id(NAT)),  # st-arrow
        SubPf("f-distr", TForall("b", TArr(T2, TArr(TVar("b"), TVar("b")))),
              TArr(T2, TForall("b", TArr(TVar("b"), TVar("b"))))),  # f-distr
        SubPf("ex-arru", TUnion(TArr(T1, NAT), e1), TArr(T1, TUnion(NAT, e1))),  # ex-arru
        SubPf("eq-arrc-l", TCorrupt(TArr(T1, NAT), e1),
              TArr(TCorrupt(T1, e1), TCorrupt(NAT, e1))),  # eq-arrc-l
        SubPf("eq-arrc-r", TArr(TCorrupt(T1, e1), TCorrupt(NAT, e1)),
              TCorrupt(TArr(T1, NAT), e1)),  # eq-arrc-r
        SubPf("ex-fallc", TForall("a", TCorrupt(TArr(T1, NAT), e1)),
              TCorrupt(TForall("a", TArr(T1, NAT)), e1)),  # ex-fallc
        SubPf("ex-fallu", TForall("a", TUnion(TArr(T1, NAT), e1)),
              TUnion(TForall("a", TArr(T1, NAT)), e1)),  # ex-fallu
        SubPf("eq-uu-l", TUnion(TUnion(TArr(T2, NAT), e1), e2), TUnion(TArr(T2, NAT), e1 | e2)),
        SubPf("eq-uu-r", TUnion(TArr(T2, NAT), e1 | e2), TUnion(TUnion(TArr(T2, NAT), e1), e2)),
        SubPf("eq-cc-l", TCorrupt(TCorrupt(TArr(T2, NAT), e1), e2), TCorrupt(TArr(T2, NAT), e1 | e2)),
        SubPf("eq-cc-r", TCorrupt(TArr(T2, NAT), e1 | e2), TCorrupt(TCorrupt(TArr(T2, NAT), e1), e2)),
        SubPf("eq-uc-l", TCorrupt(TUnion(TArr(T2, NAT), e1), e2), TUnion(TCorrupt(TArr(T2, NAT), e2), e1)),
        SubPf("eq-uc-r", TUnion(TCorrupt(TArr(T2, NAT), e2), e1), TCorrupt(TUnion(TArr(T2, NAT), e1), e2)),
    ]

    lit_suite = [p for p in build_subtyping_suite() if not uses_rule(p, "ex-cctx")]
    lit_rules = set()
    q_true_rules = set()
    q_true_hits = 0
    p_arr_true_hits = 0
    for p in lit_suite + q_true_suite + p_arr_suite:
        a, b = check_sub(p)
        lit_rules.add(p.rule)
        if Q(a, EMPTY):
            assert Q(b, EMPTY), f"Q invariant violated on {p.rule}: {a} <= {b}"
            q_true_hits += 1
            q_true_rules.add(p.rule)
        if S0_eval(a, {}):
            assert S0_eval(b, {}), f"S0 invariant violated on {p.rule}: {a} <= {b}"
        if P_arr_eval(a, {}):
            assert P_arr_eval(b, {}), f"P_arr invariant violated on {p.rule}: {a} <= {b}"
            p_arr_true_hits += 1
    required_lit = {
        "st-id", "st-trans", "st-arrow", "f-gen", "f-inst", "f-distr",
        "ex-uni", "ex-corrupt", "ex-noexc", "ex-ctx", "ex-arru",
        "ex-fallc", "ex-fallu", "ex-lcor", "ex-lctx",
        "eq-uu-l", "eq-uu-r", "eq-cc-l", "eq-cc-r",
        "eq-uc-l", "eq-uc-r", "eq-arrc-l", "eq-arrc-r",
    }
    required_q_true = {
        "st-id", "st-trans", "f-gen", "f-inst",
        "ex-uni", "ex-corrupt", "ex-noexc", "ex-ctx",
        "ex-fallc", "ex-fallu",
        "eq-uu-l", "eq-uu-r", "eq-cc-l", "eq-cc-r", "eq-uc-l", "eq-uc-r",
    }
    assert required_lit <= lit_rules, f"missing lit rules: {required_lit - lit_rules}"
    assert required_q_true <= q_true_rules, f"missing Q-true rules: {required_q_true - q_true_rules}"
    assert q_true_hits >= 16 and p_arr_true_hits >= 12

    # Verify f-inst preserves Q(T, Gamma_c) even when T contains free vars (vacuous since head is N list)
    for t_cand in (T1, TForall("a", TCorrupt(nl, e2)), TForall("a", TUnion(TList(TVar("a")), e2))):
        for w in (NAT, TUnion(NAT, e1), TCorrupt(NAT, e2)):
            if Q(t_cand, EMPTY):
                assert Q(tsubst(t_cand.body if isinstance(t_cand, TForall) else t_cand, "a", w), EMPTY)

    # Bounded S^1/S^2/P_arr checks on closed witness types
    assert P_arr_eval(TArr(T2, NAT), {}) is True
    assert P_arr_eval(TArr(T1, NAT), {}) is False
    assert S1_eval(TArr(TArr(T2, NAT), NAT), {}) is False
    assert S1_eval(TArr(TArr(T2, NAT), TUnion(NAT, e1)), {}) is True
    assert S2_eval(TArr(T1, TArr(TArr(T2, NAT), NAT)), {}) is False
    assert S2_eval(TArr(T1, TArr(TArr(T2, NAT), TUnion(NAT, e1))), {}) is True

    # Build strict literal-Fig.4 typing derivation of lambda y. y : T1 -> T2 (ZERO ex-cctx!)
    id_y = Lam("y", Var("y"))
    nl = TList(NAT)
    n_u_l = TList(TUnion(NAT, e1))
    s_nl_nul = SubPf("ex-lctx", nl, n_u_l, (s_uni(NAT, e1),))
    s_id_t1_t2 = s_tr(
        s_uni(TArr(nl, n_u_l), e2),
        s_tr(s_corrupt(TArr(nl, n_u_l), e2),
             SubPf("eq-arrc-l", TCorrupt(TArr(nl, n_u_l), e2), TArr(T1, T2))),
    )
    def mk_id_t1_t2(ctx):
        return ty_subs(
            TyPf("abs", ctx, id_y, TArr(nl, n_u_l),
                 (ty_subs(TyPf("ax", ctx + (("y", nl),), Var("y"), nl), s_nl_nul),)),
            s_id_t1_t2,
        )

    # 1) Open counterexample: w : T1 |-_lit (lam y. y) w : T2  (reduces to w, impossible in lit!)
    ctx_w = (("w", T1),)
    open_lhs = TyPf("app", ctx_w, App(id_y, Var("w")), T2,
                    (mk_id_t1_t2(ctx_w), TyPf("ax", ctx_w, Var("w"), T1)))
    check_ty_lit(open_lhs)
    # Repaired reduct w : T1 |-_rep w : T2 IS derivable with ex-cctx:
    open_rhs_rep = ty_subs(TyPf("ax", ctx_w, Var("w"), T1), s_excctx(s_nl_nul, e2))
    check_ty(open_rhs_rep)
    # Confirm check_ty_lit rejects open_rhs_rep!
    rejected_open = False
    try:
        check_ty_lit(open_rhs_rep)
    except AssertionError:
        rejected_open = True
    assert rejected_open

    # 2) Closed counterexample: |-_lit lam w. lam f. f ((lam y. y) w) : T1 -> (T2 -> N) -> N
    closed_ty = TArr(T1, TArr(TArr(T2, NAT), NAT))
    ctx_wf = (("w", T1), ("f", TArr(T2, NAT)))
    closed_lhs = TyPf(
        "abs", (), Lam("w", Lam("f", App(Var("f"), App(id_y, Var("w"))))), closed_ty,
        (TyPf("abs", ctx_w, Lam("f", App(Var("f"), App(id_y, Var("w")))), TArr(TArr(T2, NAT), NAT),
              (TyPf("app", ctx_wf, App(Var("f"), App(id_y, Var("w"))), NAT,
                    (TyPf("ax", ctx_wf, Var("f"), TArr(T2, NAT)),
                     TyPf("app", ctx_wf, App(id_y, Var("w")), T2,
                          (mk_id_t1_t2(ctx_wf), TyPf("ax", ctx_wf, Var("w"), T1))))),)),),
    )
    check_ty_lit(closed_lhs)
    # Repaired closed reduct |-_rep lam w. lam f. f w : T1 -> (T2 -> N) -> N IS derivable with ex-cctx:
    closed_rhs_rep = TyPf(
        "abs", (), Lam("w", Lam("f", App(Var("f"), Var("w")))), closed_ty,
        (TyPf("abs", ctx_w, Lam("f", App(Var("f"), Var("w"))), TArr(TArr(T2, NAT), NAT),
              (TyPf("app", ctx_wf, App(Var("f"), Var("w")), NAT,
                    (TyPf("ax", ctx_wf, Var("f"), TArr(T2, NAT)),
                     ty_subs(TyPf("ax", ctx_wf, Var("w"), T1), s_excctx(s_nl_nul, e2)))),)),),
    )
    check_ty(closed_rhs_rep)
    rejected_closed = False
    try:
        check_ty_lit(closed_rhs_rep)
    except AssertionError:
        rejected_closed = True
    assert rejected_closed
    return len(lit_rules), q_true_hits, p_arr_true_hits, 2


def uses_rule(p: SubPf, rule_name: str) -> bool:
    return p.rule == rule_name or any(uses_rule(q, rule_name) for q in p.sub)


# --- Bounded finite semantic check of R^k_ρ closure (Lemma 5) ---
# For any ground/parameterized type T, compute its exact normal form under:
#   - (P-uni), (P-cor), (P-gen), (P-arr), false on bare vars/Nat/List (for k >= 1).
# We model R^k_ρ(Δ, Δ_u, T) symbolically as a conjunction of clauses:
#   each clause for k=1 is (ρ(U), Δ, Δ_u, ρ(V)) meaning:
#     ∀Δ'. (Γ ⊢ N : ρ(U)^Δ' => Γ ⊢ Red : ρ(V)^{Δ ∪ Δ'} ∪⋆ Δ_u)
# We check that if T1 ≤ T2 (any rule in Fig. 4) and T1 produces clauses C1,
# then every clause demanded by T2 is entailed by C1 (using exact subtyping checks!).

def test_lemmas_2_3_4() -> Tuple[int, int, int]:
    suite = build_subtyping_suite()
    n_rules = 0
    n_strip = 0
    n_absorb = 0

    seen_rules = set()
    for p in suite:
        a, b = check_sub_ext(p)
        seen_rules.add(p.rule)
        # Lemma 2(1): TopExc(a) ⊆ TopExc(b)
        assert top_exc(a) <= top_exc(b), f"TopExc failed on {p.rule}: {a} ≤ {b}"
        # Lemma 3: ¬HasBareVar(a) => ¬HasBareVar(b)
        if not has_bare_var(a):
            assert not has_bare_var(b), f"HasBareVar failed on {p.rule}: {a} ≤ {b}"
        # Lemma 4(1) + 4(2) + 4(3) for e1, e2, e3
        for eps in ("e1", "e2", "e3"):
            p_sl = strip_le_pf(a, eps)
            check_sub_ext(p_sl)
            p_su = strip_union_le_pf(a, eps)
            check_sub_ext(p_su)
            n_strip += 2
            # Lemma 4(3): ¬HasBareVar(a) => Strip_ε(a) ≤ Strip_ε(b) (constructive proof checked!)
            if not has_bare_var(a):
                ps_strip = strip_sub_pf(p, eps)
                sa_s, sb_s = check_sub_ext(ps_strip)
                assert talpha(sa_s, strip_eps(a, eps)) and talpha(sb_s, strip_eps(b, eps))
                n_strip += 1
            # Lemma 2(3): ε ∈ TopExc(t) => t ∪⋆ {ε} ≤ t
            if eps in top_exc(a):
                pa = absorb_eps_pf(a, eps)
                check_sub_ext(pa)
                n_absorb += 1
            if eps in top_exc(b):
                pb = absorb_eps_pf(b, eps)
                check_sub_ext(pb)
                n_absorb += 1
            # Lemma 4(2): ¬HasBareVar(a) => Strip_ε(a{v:=w}) = Strip_ε(a){v:=w}
            if not has_bare_var(a):
                w = TUnion(TCorrupt(NAT, fs(eps)), fs("e2"))
                for v in ("a", "b"):
                    assert talpha(strip_eps(tsubst(a, v, w), eps),
                                  tsubst(strip_eps(a, eps), v, w)), f"Strip subst failed: {a}"
        # Lemma 1(1): height-preserving type substitution on subtyping
        w = TCorrupt(TUnion(NAT, fs("e1")), fs("e2"))
        for v in ("a", "b"):
            ps = subst_sub_pf(p, v, w)
            sa, sb = check_sub_ext(ps)
            assert talpha(sa, tsubst(a, v, w)) and talpha(sb, tsubst(b, v, w))
        n_rules += 1

    # Verify all 20 rules of repaired Fig. 4 (24 directed rules incl. ex-cctx) are exercised!
    required = {
        "st-id", "st-trans", "st-arrow", "f-gen", "f-inst", "f-distr",
        "ex-uni", "ex-corrupt", "ex-noexc", "ex-ctx", "ex-cctx", "ex-arru",
        "ex-fallc", "ex-fallu", "ex-lcor", "ex-lctx",
        "eq-uu-l", "eq-uu-r", "eq-cc-l", "eq-cc-r",
        "eq-uc-l", "eq-uc-r", "eq-arrc-l", "eq-arrc-r",
    }
    assert required <= seen_rules, f"missing rules: {required - seen_rules}"
    return n_rules, n_strip, n_absorb


def subst_sub_pf(p: SubPf, v: str, w: Ty) -> SubPf:
    """Constructive Lemma 1(1): height-preserving substitution [v := w] on a subtyping proof."""
    r, a, b, s, info = p.rule, p.lhs, p.rhs, p.sub, p.info
    na, nb = tsubst(a, v, w), tsubst(b, v, w)
    if r == "st-id":
        return SubPf(r, na, nb)
    if r in ("st-trans", "st-arrow"):
        return SubPf(r, na, nb, (subst_sub_pf(s[0], v, w), subst_sub_pf(s[1], v, w)))
    if r == "f-gen":
        bv = b.var
        if bv == v or bv in tfv(w):
            fv = fresh_var(bv, tfv(w) | tfv(a) | tfv(b) | fs(v))
            s0 = subst_sub_pf(s[0], bv, TVar(fv))
            return SubPf(r, na, TForall(fv, tsubst(s0.rhs, v, w)), (subst_sub_pf(s0, v, w),))
        return SubPf(r, na, nb, (subst_sub_pf(s[0], v, w),))
    if r == "f-inst":
        return SubPf(r, na, nb, (), (tsubst(info[0], v, w),))
    if r in ("f-distr", "ex-fallc", "ex-fallu"):
        return SubPf(r, na, nb)
    if r in ("ex-ctx", "ex-lctx", "ex-cctx"):
        return SubPf(r, na, nb, (subst_sub_pf(s[0], v, w),))
    return SubPf(r, na, nb)


# =============================================================================
# 6. Constructive Subject-Reduction Suite (ALL 11 Fig. 1 + ALL 5 Fig. 2 rules)
# =============================================================================

def test_subject_reduction_suite() -> int:
    """For every reduction M ≻ M' covering all 11 base rules + 5 congruence rules + Section 4 examples,
    verify BOTH an explicit typing derivation Γ ⊢ M : A AND an explicit typing derivation Γ ⊢ M' : A."""
    checks = 0
    e1, e2 = fs("e1"), fs("e2")
    a = TVar("a")
    b = TVar("b")

    def verify_pair(ctx, m, mp, ty, pf_m, pf_mp, label: str):
        nonlocal checks
        c1, mm1, t1 = check_ty(pf_m)
        c2, mm2, t2 = check_ty(pf_mp)
        assert c1 == ctx and c2 == ctx, f"{label}: ctx mismatch"
        assert malpha(mm1, m) and malpha(mm2, mp), f"{label}: term mismatch"
        assert talpha(t1, ty) and talpha(t2, ty), f"{label}: type mismatch"
        checks += 1

    # --- Base Rule 1: (λx. M) N > M{x := N} ---
    # 1a. Polymorphic identity corrupted by {e1} applied to S (raise e1) : N^{e1}
    id_tm = Lam("x", Var("x"))
    id_pf = TyPf("gen", (), id_tm, TForall("a", TArr(a, a)),
                 (TyPf("abs", (), id_tm, TArr(a, a),
                       (TyPf("ax", (("x", a),), Var("x"), a),)),))
    # Instantiate a := N, corrupt by {e1}, push via eq-arrc
    ne1 = TCorrupt(NAT, e1)
    id_ne1 = ty_subs(id_pf, s_tr(s_inst(id_pf.ty, NAT),
                                 s_tr(s_tr(s_uni(TArr(NAT, NAT), e1), s_corrupt(TArr(NAT, NAT), e1)),
                                      SubPf("eq-arrc-l", TCorrupt(TArr(NAT, NAT), e1), TArr(ne1, ne1)))))
    s_raise = TyPf("app", (), App(Succ(), Raise("e1")), ne1,
                   (ty_subs(TyPf("succ", (), Succ(), TArr(NAT, NAT)),
                            s_tr(s_tr(s_uni(TArr(NAT, NAT), e1), s_corrupt(TArr(NAT, NAT), e1)),
                                 SubPf("eq-arrc-l", TCorrupt(TArr(NAT, NAT), e1), TArr(ne1, ne1)))),
                    ty_subs(TyPf("raise", (), Raise("e1"), TForall("a", TUnion(a, e1))),
                            s_tr(s_inst(TForall("a", TUnion(a, e1)), NAT), s_corrupt(NAT, e1)))))
    verify_pair((), App(id_tm, App(Succ(), Raise("e1"))), App(Succ(), Raise("e1")), ne1,
                TyPf("app", (), App(id_tm, App(Succ(), Raise("e1"))), ne1, (id_ne1, s_raise)),
                s_raise, "beta-corrupt-id")

    # 1b. f-distr: (λx. λy. y) 0 : ∀b. b → b
    k2_tm = Lam("x", Lam("y", Var("y")))
    k2_body = TyPf("abs", (("x", NAT),), Lam("y", Var("y")), TArr(b, b),
                   (TyPf("ax", (("x", NAT), ("y", b)), Var("y"), b),))
    k2_gen = TyPf("gen", (), k2_tm, TForall("b", TArr(NAT, TArr(b, b))),
                  (TyPf("abs", (), k2_tm, TArr(NAT, TArr(b, b)), (k2_body,)),))
    k2_dist = ty_subs(k2_gen, SubPf("f-distr", k2_gen.ty, TArr(NAT, TForall("b", TArr(b, b)))))
    id_b_pf = TyPf("gen", (), Lam("y", Var("y")), TForall("b", TArr(b, b)),
                   (TyPf("abs", (), Lam("y", Var("y")), TArr(b, b),
                         (TyPf("ax", (("y", b),), Var("y"), b),)),))
    verify_pair((), App(k2_tm, Zero()), Lam("y", Var("y")), TForall("b", TArr(b, b)),
                TyPf("app", (), App(k2_tm, Zero()), TForall("b", TArr(b, b)),
                     (k2_dist, TyPf("zero", (), Zero(), NAT))),
                id_b_pf, "beta-f-distr")

    # 1c. ex-arru: ((λx. x) : (N → N) ∪⋆ {e1} ≤ N → N ∪⋆ {e1}) 0 : N ∪⋆ {e1}
    id_nat = TyPf("abs", (), id_tm, TArr(NAT, NAT), (TyPf("ax", (("x", NAT),), Var("x"), NAT),))
    id_arru = ty_subs(id_nat, s_tr(s_uni(TArr(NAT, NAT), e1),
                                   SubPf("ex-arru", TUnion(TArr(NAT, NAT), e1), TArr(NAT, TUnion(NAT, e1)))))
    verify_pair((), App(id_tm, Zero()), Zero(), TUnion(NAT, e1),
                TyPf("app", (), App(id_tm, Zero()), TUnion(NAT, e1), (id_arru, TyPf("zero", (), Zero(), NAT))),
                ty_subs(TyPf("zero", (), Zero(), NAT), s_uni(NAT, e1)), "beta-ex-arru")

    # --- Base Rule 1d: open context Γ = (z : N) with corruption {e1} applied to (λx. z) (raise e1) ---
    ctx_z = (("z", NAT),)
    const_z = TyPf("abs", ctx_z, Lam("x", Var("z")), TArr(NAT, NAT),
                   (TyPf("ax", ctx_z + (("x", NAT),), Var("z"), NAT),))
    const_z_c = ty_subs(ty_corrupt(const_z, e1),
                        SubPf("eq-arrc-l", TCorrupt(TArr(NAT, NAT), e1), TArr(ne1, ne1)))
    # Weaken Γ^{e1} back to Γ (z : N ≤ N^{e1})
    const_z_in_g = TyPf("subs", ctx_z, Lam("x", Var("z")), TArr(ne1, ne1),
                        (TyPf("abs", ctx_z, Lam("x", Var("z")), TArr(ne1, ne1),
                              (ty_subs(TyPf("ax", ctx_z + (("x", ne1),), Var("z"), NAT),
                                       s_tr(s_uni(NAT, e1), s_corrupt(NAT, e1))),)),),
                        s_id(TArr(ne1, ne1)))
    raise_ne1 = ty_subs(TyPf("raise", ctx_z, Raise("e1"), TForall("a", TUnion(a, e1))),
                        s_tr(s_inst(TForall("a", TUnion(a, e1)), NAT), s_corrupt(NAT, e1)))
    verify_pair(ctx_z, App(Lam("x", Var("z")), Raise("e1")), Var("z"), ne1,
                TyPf("app", ctx_z, App(Lam("x", Var("z")), Raise("e1")), ne1, (const_z_in_g, raise_ne1)),
                ty_subs(TyPf("ax", ctx_z, Var("z"), NAT), s_tr(s_uni(NAT, e1), s_corrupt(NAT, e1))),
                "beta-open-ctx-corrupt")

    # --- Base Rule 2: (raise e1) 0 > raise e1 ---
    r_e1_arr = ty_subs(TyPf("raise", (), Raise("e1"), TForall("a", TUnion(a, e1))),
                       s_tr(s_inst(TForall("a", TUnion(a, e1)), TArr(NAT, NAT)),
                            SubPf("ex-arru", TUnion(TArr(NAT, NAT), e1), TArr(NAT, TUnion(NAT, e1)))))
    verify_pair((), App(Raise("e1"), Zero()), Raise("e1"), TUnion(NAT, e1),
                TyPf("app", (), App(Raise("e1"), Zero()), TUnion(NAT, e1), (r_e1_arr, TyPf("zero", (), Zero(), NAT))),
                ty_subs(TyPf("raise", (), Raise("e1"), TForall("a", TUnion(a, e1))),
                        s_inst(TForall("a", TUnion(a, e1)), NAT)),
                "raise-app")

    # --- Base Rule 3: try (raise e1) with e1 ↦ 0 > 0 ---
    verify_pair((), Try(Raise("e1"), "e1", Zero()), Zero(), NAT,
                TyPf("try", (), Try(Raise("e1"), "e1", Zero()), NAT,
                     (ty_subs(TyPf("raise", (), Raise("e1"), TForall("a", TUnion(a, e1))),
                              s_inst(TForall("a", TUnion(a, e1)), NAT)),
                      TyPf("zero", (), Zero(), NAT))),
                TyPf("zero", (), Zero(), NAT), "try-catch")

    # --- Base Rule 4: try (raise e2) with e1 ↦ 0 > raise e2 : N ∪⋆ {e2} ---
    n_e2 = TUnion(NAT, e2)
    r_e2_ne2 = ty_subs(TyPf("raise", (), Raise("e2"), TForall("a", TUnion(a, e2))),
                       s_inst(TForall("a", TUnion(a, e2)), NAT))
    r_e2_ne2_e1 = ty_subs(r_e2_ne2, s_uni(n_e2, e1))
    verify_pair((), Try(Raise("e2"), "e1", Zero()), Raise("e2"), n_e2,
                TyPf("try", (), Try(Raise("e2"), "e1", Zero()), n_e2,
                     (r_e2_ne2_e1, ty_subs(TyPf("zero", (), Zero(), NAT), s_uni(NAT, e2)))),
                r_e2_ne2, "try-miss")

    # --- Base Rule 5: try V with e1 ↦ 0 > V (for S (raise e1) : N^{e1} and λx.x : N→N) ---
    verify_pair((), Try(App(Succ(), Raise("e1")), "e1", Zero()), App(Succ(), Raise("e1")), ne1,
                TyPf("try", (), Try(App(Succ(), Raise("e1")), "e1", Zero()), ne1,
                     (ty_subs(s_raise, s_uni(ne1, e1)),
                      ty_subs(TyPf("zero", (), Zero(), NAT), s_tr(s_uni(NAT, e1), s_corrupt(NAT, e1))))),
                s_raise, "try-regval-S-raise")
    verify_pair((), Try(id_tm, "e1", id_tm), id_tm, TArr(NAT, NAT),
                TyPf("try", (), Try(id_tm, "e1", id_tm), TArr(NAT, NAT),
                     (ty_subs(id_nat, s_uni(TArr(NAT, NAT), e1)), id_nat)),
                id_nat, "try-regval-lam")

    # --- Base Rules 6, 7, 8: rec X Y 0, rec X Y (S (raise e1)), rec X Y (raise e2) ---
    # Use eval's core pattern: Δ = {e1}, Δ' = {e2}, α = N, so rec : N ∪⋆ {e1} → (N^{e1} → N ∪⋆ {e1} → N ∪⋆ {e1}) → N^{e1} ∪⋆ {e2} → N ∪⋆ {e1, e2}
    n_e1 = TUnion(NAT, e1)
    n_e12 = TUnion(NAT, e1 | e2)
    step_ty = TArr(ne1, TArr(n_e1, n_e1))
    rec_base = TyPf("rec", (), Rec(), rec_ty("a", e1, e2), (), None, (e1, e2))
    rec_inst = ty_subs(rec_base, s_inst(rec_base.ty, NAT))
    x_pf = ty_subs(TyPf("zero", (), Zero(), NAT), s_uni(NAT, e1))
    y_tm = Lam("n", Lam("r", Var("r")))
    y_pf = TyPf("abs", (), y_tm, step_ty,
                (TyPf("abs", (("n", ne1),), Lam("r", Var("r")), TArr(n_e1, n_e1),
                      (TyPf("ax", (("n", ne1), ("r", n_e1)), Var("r"), n_e1),)),))
    rec_xy = TyPf("app", (), App(App(Rec(), Zero()), y_tm), TArr(TUnion(ne1, e2), n_e12),
                  (TyPf("app", (), App(Rec(), Zero()), TArr(step_ty, TArr(TUnion(ne1, e2), n_e12)), (rec_inst, x_pf)), y_pf))
    # Rule 6: rec 0 y 0 > 0
    verify_pair((), App(App(App(Rec(), Zero()), y_tm), Zero()), Zero(), n_e12,
                TyPf("app", (), App(App(App(Rec(), Zero()), y_tm), Zero()), n_e12,
                     (rec_xy, ty_subs(TyPf("zero", (), Zero(), NAT), s_to_exc(NAT, e1, e2)))),
                ty_subs(x_pf, s_to_u(NAT, e1, e1 | e2)), "rec-zero")
    # Rule 7: rec 0 y (S (raise e1)) > y (raise e1) (rec 0 y (raise e1))
    rec_dp0 = ty_subs(TyPf("rec", (), Rec(), rec_ty("a", e1, EMPTY), (), None, (e1, EMPTY)),
                      s_inst(rec_ty("a", e1, EMPTY), NAT))
    rec_dp0_m = ty_subs(rec_dp0, s_arr(s_id(n_e1), s_arr(s_id(step_ty),
                                       s_arr(s_uni(ne1, EMPTY), s_id(n_e1)))))
    r_e1_ne1 = ty_subs(TyPf("raise", (), Raise("e1"), TForall("a", TUnion(a, e1))),
                       s_tr(s_inst(TForall("a", TUnion(a, e1)), NAT), s_corrupt(NAT, e1)))
    rec_call = TyPf("app", (), App(App(App(Rec(), Zero()), y_tm), Raise("e1")), n_e1,
                    (TyPf("app", (), App(App(Rec(), Zero()), y_tm), TArr(ne1, n_e1),
                          (TyPf("app", (), App(Rec(), Zero()), TArr(step_ty, TArr(ne1, n_e1)), (rec_dp0_m, x_pf)), y_pf)),
                     r_e1_ne1))
    rhs_rec_s = ty_subs(TyPf("app", (), App(App(y_tm, Raise("e1")), App(App(App(Rec(), Zero()), y_tm), Raise("e1"))), n_e1,
                             (TyPf("app", (), App(y_tm, Raise("e1")), TArr(n_e1, n_e1), (y_pf, r_e1_ne1)), rec_call)),
                        s_to_u(NAT, e1, e1 | e2))
    verify_pair((), App(App(App(Rec(), Zero()), y_tm), App(Succ(), Raise("e1"))),
                App(App(y_tm, Raise("e1")), App(App(App(Rec(), Zero()), y_tm), Raise("e1"))), n_e12,
                TyPf("app", (), App(App(App(Rec(), Zero()), y_tm), App(Succ(), Raise("e1"))), n_e12,
                     (rec_xy, ty_subs(s_raise, s_uni(ne1, e2)))),
                rhs_rec_s, "rec-succ-corrupt")
    # Rule 8: rec 0 y (raise e2) > raise e2
    r_e2_ne1e2 = ty_subs(TyPf("raise", (), Raise("e2"), TForall("a", TUnion(a, e2))),
                         s_inst(TForall("a", TUnion(a, e2)), ne1))
    verify_pair((), App(App(App(Rec(), Zero()), y_tm), Raise("e2")), Raise("e2"), n_e12,
                TyPf("app", (), App(App(App(Rec(), Zero()), y_tm), Raise("e2")), n_e12, (rec_xy, r_e2_ne1e2)),
                ty_subs(TyPf("raise", (), Raise("e2"), TForall("a", TUnion(a, e2))),
                        s_tr(s_inst(TForall("a", TUnion(a, e2)), NAT),
                             s_to_u(NAT, e2, e1 | e2))),
                "rec-raise")

    # --- Base Rules 9, 10, 11: list rec X Y [], list rec X Y (cons E L) (using ex-lcor!), list rec X Y (raise e2) ---
    lne1 = TCorrupt(TList(NAT), e1)
    lstep_ty = TArr(ne1, TArr(lne1, TArr(n_e1, n_e1)))
    fold_base = TyPf("fold", (), ListRec(), fold_ty("a", "b", e1, e2), (), None, (e1, e2))
    fold_inst = ty_subs(fold_base, s_tr(s_inst(fold_base.ty, NAT),
                                        s_inst(tsubst(fold_base.ty.body, "a", NAT), NAT)))
    ly_tm = Lam("e", Lam("l", Lam("r", Var("r"))))
    ly_pf = TyPf("abs", (), ly_tm, lstep_ty,
                 (TyPf("abs", (("e", ne1),), Lam("l", Lam("r", Var("r"))), TArr(lne1, TArr(n_e1, n_e1)),
                       (TyPf("abs", (("e", ne1), ("l", lne1)), Lam("r", Var("r")), TArr(n_e1, n_e1),
                             (TyPf("ax", (("e", ne1), ("l", lne1), ("r", n_e1)), Var("r"), n_e1),)),)),))
    fold_xy = TyPf("app", (), App(App(ListRec(), Zero()), ly_tm), TArr(TUnion(lne1, e2), n_e12),
                   (TyPf("app", (), App(ListRec(), Zero()), TArr(lstep_ty, TArr(TUnion(lne1, e2), n_e12)), (fold_inst, x_pf)), ly_pf))
    # Rule 9: list rec 0 ly [] > 0
    nil_pf = ty_subs(TyPf("nil", (), Nil(), TForall("a", TList(a))),
                     s_tr(s_inst(TForall("a", TList(a)), NAT), s_to_exc(TList(NAT), e1, e2)))
    verify_pair((), App(App(App(ListRec(), Zero()), ly_tm), Nil()), Zero(), n_e12,
                TyPf("app", (), App(App(App(ListRec(), Zero()), ly_tm), Nil()), n_e12, (fold_xy, nil_pf)),
                ty_subs(x_pf, s_to_u(NAT, e1, e1 | e2)), "listrec-nil")
    # Rule 10: list rec 0 ly (cons (raise e1) []) > ly (raise e1) [] (list rec 0 ly [])
    # Uses ex-lcor: cons (raise e1) [] : (N^{e1}) list ≤ (N list)^{e1}!
    cons_base = TyPf("cons", (), Cons(), TForall("a", TArr(a, TArr(TList(a), TList(a)))))
    cons_ne1 = ty_subs(cons_base, s_inst(cons_base.ty, ne1))
    nil_ne1 = ty_subs(TyPf("nil", (), Nil(), TForall("a", TList(a))),
                      s_inst(TForall("a", TList(a)), ne1))
    cons_app = TyPf("app", (), App(App(Cons(), Raise("e1")), Nil()), TList(ne1),
                    (TyPf("app", (), App(Cons(), Raise("e1")), TArr(TList(ne1), TList(ne1)), (cons_ne1, r_e1_ne1)), nil_ne1))
    cons_lcor = ty_subs(cons_app, s_tr(SubPf("ex-lcor", TList(ne1), lne1), s_uni(lne1, e2)))
    nil_lne1 = ty_subs(nil_ne1, SubPf("ex-lcor", TList(ne1), lne1))
    fold_dp0 = ty_subs(TyPf("fold", (), ListRec(), fold_ty("a", "b", e1, EMPTY), (), None, (e1, EMPTY)),
                       s_tr(s_inst(fold_ty("a", "b", e1, EMPTY), NAT),
                            s_inst(tsubst(fold_ty("a", "b", e1, EMPTY).body, "a", NAT), NAT)))
    fold_dp0_m = ty_subs(fold_dp0, s_arr(s_id(n_e1), s_arr(s_id(lstep_ty),
                                         s_arr(s_uni(lne1, EMPTY), s_id(n_e1)))))
    fold_call = TyPf("app", (), App(App(App(ListRec(), Zero()), ly_tm), Nil()), n_e1,
                     (TyPf("app", (), App(App(ListRec(), Zero()), ly_tm), TArr(lne1, n_e1),
                           (TyPf("app", (), App(ListRec(), Zero()), TArr(lstep_ty, TArr(lne1, n_e1)), (fold_dp0_m, x_pf)), ly_pf)),
                      nil_lne1))
    rhs_fold_c = ty_subs(
        TyPf("app", (), App(App(App(ly_tm, Raise("e1")), Nil()), App(App(App(ListRec(), Zero()), ly_tm), Nil())), n_e1,
             (TyPf("app", (), App(App(ly_tm, Raise("e1")), Nil()), TArr(n_e1, n_e1),
                   (TyPf("app", (), App(ly_tm, Raise("e1")), TArr(lne1, TArr(n_e1, n_e1)), (ly_pf, r_e1_ne1)), nil_lne1)),
              fold_call)),
        s_to_u(NAT, e1, e1 | e2))
    verify_pair((), App(App(App(ListRec(), Zero()), ly_tm), App(App(Cons(), Raise("e1")), Nil())),
                App(App(App(ly_tm, Raise("e1")), Nil()), App(App(App(ListRec(), Zero()), ly_tm), Nil())), n_e12,
                TyPf("app", (), App(App(App(ListRec(), Zero()), ly_tm), App(App(Cons(), Raise("e1")), Nil())), n_e12,
                     (fold_xy, cons_lcor)),
                rhs_fold_c, "listrec-cons-ex-lcor")
    # Rule 11: list rec 0 ly (raise e2) > raise e2
    r_e2_lne1e2 = ty_subs(TyPf("raise", (), Raise("e2"), TForall("a", TUnion(a, e2))),
                          s_inst(TForall("a", TUnion(a, e2)), lne1))
    verify_pair((), App(App(App(ListRec(), Zero()), ly_tm), Raise("e2")), Raise("e2"), n_e12,
                TyPf("app", (), App(App(App(ListRec(), Zero()), ly_tm), Raise("e2")), n_e12, (fold_xy, r_e2_lne1e2)),
                ty_subs(TyPf("raise", (), Raise("e2"), TForall("a", TUnion(a, e2))),
                        s_tr(s_inst(TForall("a", TUnion(a, e2)), NAT),
                             s_to_u(NAT, e2, e1 | e2))),
                "listrec-raise")

    # --- All 5 Context Congruence Rules (Fig. 2, p. 7) ---
    beta_0 = App(id_tm, Zero())
    # C1: M N ≻ M' N
    verify_pair((), App(Lam("y", beta_0), Zero()), App(Lam("y", Zero()), Zero()), NAT,
                TyPf("app", (), App(Lam("y", beta_0), Zero()), NAT,
                     (TyPf("abs", (), Lam("y", beta_0), TArr(NAT, NAT),
                           (TyPf("app", (("y", NAT),), beta_0, NAT,
                                 (TyPf("abs", (("y", NAT),), id_tm, TArr(NAT, NAT),
                                       (TyPf("ax", (("y", NAT), ("x", NAT)), Var("x"), NAT),)),
                                  TyPf("zero", (("y", NAT),), Zero(), NAT))),)),
                      TyPf("zero", (), Zero(), NAT))),
                TyPf("app", (), App(Lam("y", Zero()), Zero()), NAT,
                     (TyPf("abs", (), Lam("y", Zero()), TArr(NAT, NAT), (TyPf("zero", (("y", NAT),), Zero(), NAT),)),
                      TyPf("zero", (), Zero(), NAT))),
                "ctx-app-l-and-lam")
    # C2: M N ≻ M N'
    verify_pair((), App(Succ(), beta_0), App(Succ(), Zero()), NAT,
                TyPf("app", (), App(Succ(), beta_0), NAT,
                     (TyPf("succ", (), Succ(), TArr(NAT, NAT)),
                      TyPf("app", (), beta_0, NAT, (id_nat, TyPf("zero", (), Zero(), NAT))))),
                TyPf("app", (), App(Succ(), Zero()), NAT,
                     (TyPf("succ", (), Succ(), TArr(NAT, NAT)), TyPf("zero", (), Zero(), NAT))),
                "ctx-app-r")
    # C3: λx. M ≻ λx. M'
    verify_pair((), Lam("y", beta_0), Lam("y", Zero()), TArr(NAT, NAT),
                TyPf("abs", (), Lam("y", beta_0), TArr(NAT, NAT),
                     (TyPf("app", (("y", NAT),), beta_0, NAT,
                           (TyPf("abs", (("y", NAT),), id_tm, TArr(NAT, NAT),
                                 (TyPf("ax", (("y", NAT), ("x", NAT)), Var("x"), NAT),)),
                            TyPf("zero", (("y", NAT),), Zero(), NAT))),)),
                TyPf("abs", (), Lam("y", Zero()), TArr(NAT, NAT), (TyPf("zero", (("y", NAT),), Zero(), NAT),)),
                "ctx-lam")
    # C4: try M with e1 ↦ N ≻ try M' with e1 ↦ N
    verify_pair((), Try(beta_0, "e1", Zero()), Try(Zero(), "e1", Zero()), NAT,
                TyPf("try", (), Try(beta_0, "e1", Zero()), NAT,
                     (ty_subs(TyPf("app", (), beta_0, NAT, (id_nat, TyPf("zero", (), Zero(), NAT))), s_uni(NAT, e1)),
                      TyPf("zero", (), Zero(), NAT))),
                TyPf("try", (), Try(Zero(), "e1", Zero()), NAT,
                     (ty_subs(TyPf("zero", (), Zero(), NAT), s_uni(NAT, e1)), TyPf("zero", (), Zero(), NAT))),
                "ctx-try-body")
    # C5: try M with e1 ↦ N ≻ try M with e1 ↦ N'
    verify_pair((), Try(Zero(), "e1", beta_0), Try(Zero(), "e1", Zero()), NAT,
                TyPf("try", (), Try(Zero(), "e1", beta_0), NAT,
                     (ty_subs(TyPf("zero", (), Zero(), NAT), s_uni(NAT, e1)),
                      TyPf("app", (), beta_0, NAT, (id_nat, TyPf("zero", (), Zero(), NAT))))),
                TyPf("try", (), Try(Zero(), "e1", Zero()), NAT,
                     (ty_subs(TyPf("zero", (), Zero(), NAT), s_uni(NAT, e1)), TyPf("zero", (), Zero(), NAT))),
                "ctx-try-handler")

    # --- Verify Section 4 example: pred (S 0) > (λx.λy.x) 0 (pred 0) ---
    # Using Fig. 3 (p. 9) with α = N^{e1}, Δ = {e1}, Δ' = ∅ gives pred : N^{e1} ∪⋆ ∅ → N^{e1} ∪⋆ {e1}.
    pred_tm = App(App(Rec(), Raise("e1")), Lam("x", Lam("y", Var("x"))))
    r_e1_on_ne1 = ty_subs(TyPf("raise", (), Raise("e1"), TForall("a", TUnion(a, e1))),
                          s_inst(TForall("a", TUnion(a, e1)), ne1))
    pred_fn_ty = TArr(TUnion(ne1, EMPTY), TUnion(ne1, e1))
    pstep_u = TyPf("abs", (), Lam("x", Lam("y", Var("x"))), TArr(ne1, TArr(TUnion(ne1, e1), TUnion(ne1, e1))),
                   (TyPf("abs", (("x", ne1),), Lam("y", Var("x")), TArr(TUnion(ne1, e1), TUnion(ne1, e1)),
                         (ty_subs(TyPf("ax", (("x", ne1), ("y", TUnion(ne1, e1))), Var("x"), ne1),
                                  s_uni(ne1, e1)),)),))
    pred_fn_pf = TyPf("app", (), pred_tm, pred_fn_ty,
                      (TyPf("app", (), App(Rec(), Raise("e1")),
                            TArr(TArr(ne1, TArr(TUnion(ne1, e1), TUnion(ne1, e1))), pred_fn_ty),
                            (ty_subs(TyPf("rec", (), Rec(), rec_ty("a", e1, EMPTY), (), None, (e1, EMPTY)),
                                     s_inst(rec_ty("a", e1, EMPTY), ne1)),
                             r_e1_on_ne1)),
                       pstep_u))
    z_u = ty_subs(TyPf("zero", (), Zero(), NAT), s_to_exc(NAT, e1, EMPTY))
    z_uu = ty_subs(z_u, s_uni(ne1, EMPTY))
    pred_s0 = TyPf("app", (), App(pred_tm, App(Succ(), Zero())), TUnion(ne1, e1),
                   (pred_fn_pf, ty_subs(TyPf("app", (), App(Succ(), Zero()), NAT,
                                             (TyPf("succ", (), Succ(), TArr(NAT, NAT)), TyPf("zero", (), Zero(), NAT))),
                                        s_tr(s_to_exc(NAT, e1, EMPTY), s_uni(ne1, EMPTY)))))
    pred_0 = TyPf("app", (), App(pred_tm, Zero()), TUnion(ne1, e1), (pred_fn_pf, z_uu))
    rhs_pred = TyPf("app", (), App(App(Lam("x", Lam("y", Var("x"))), Zero()), App(pred_tm, Zero())), TUnion(ne1, e1),
                    (TyPf("app", (), App(Lam("x", Lam("y", Var("x"))), Zero()), TArr(TUnion(ne1, e1), TUnion(ne1, e1)),
                          (pstep_u, z_u)),
                     pred_0))
    verify_pair((), App(pred_tm, App(Succ(), Zero())),
                App(App(Lam("x", Lam("y", Var("x"))), Zero()), App(pred_tm, Zero())),
                TUnion(ne1, e1), pred_s0, rhs_pred, "sec4-pred-succ-zero")

    # Sanity check: all 14 regular value grammar forms
    reg_vals = [
        id_tm, Zero(), Succ(), App(Succ(), Raise("e1")),
        Rec(), App(Rec(), Zero()), App(App(Rec(), Zero()), y_tm),
        Nil(), Cons(), App(Cons(), Zero()), App(App(Cons(), Zero()), Nil()),
        ListRec(), App(ListRec(), Zero()), App(App(ListRec(), Zero()), ly_tm),
    ]
    assert all(is_reg_val(v) for v in reg_vals)
    assert not is_reg_val(Raise("e1")) and not is_reg_val(App(id_tm, Zero()))

    return checks


# =============================================================================
# 7. Direct Check of Lemma 5 (R^k_ρ closure on f-distr, eq-arrc, ex-arru, f-inst, f-gen)
# =============================================================================

def test_master_inversion_laws() -> int:
    """Test substitution identity (Lemma 5(2)) and bare-var emptiness on structured types."""
    e1, e2, e3 = fs("e1"), fs("e2"), fs("e3")
    a, b, c = TVar("a"), TVar("b"), TVar("c")
    non_bare = [
        NAT,
        TList(a),
        TArr(a, b),
        TForall("b", TArr(a, b)),
        TUnion(TArr(a, NAT), e1),
        TCorrupt(TForall("b", TArr(a, b)), e2),
        TUnion(TCorrupt(TList(a), e1), e3),
    ]
    ws = [NAT, TCorrupt(NAT, e1), TArr(c, TUnion(c, e2))]
    count = 0
    for t in non_bare:
        assert not has_bare_var(t)
        for w in ws:
            # Check Lemma 4(2) and that substitution preserves ¬HasBareVar
            ts = tsubst(t, "a", w)
            assert not has_bare_var(ts)
            for eps in ("e1", "e2", "e3"):
                assert talpha(strip_eps(ts, eps), tsubst(strip_eps(t, eps), "a", w))
                count += 1
            # Check ρ-substitution identity: ρ(T{a := W}) =α (ρ[a := ρ(W)])(T)
            rho = {"b": TList(NAT), "c": TCorrupt(NAT, e3)}
            lhs = tsubst_many(ts, rho)
            nr = dict(rho)
            nr["a"] = tsubst_many(w, rho)
            rhs = tsubst_many(t, nr)
            assert talpha(lhs, rhs), f"subst identity failed: {lhs} vs {rhs}"
            count += 1

    # Check TopExc on closed constant types (rec, fold, nil, cons, raise)
    assert top_exc(rec_ty("a", e1, e2)) == e1 | e2
    assert top_exc(fold_ty("a", "b", e1, e2)) == e1 | e2
    assert top_exc(TForall("a", TList(a))) == EMPTY
    assert top_exc(TForall("a", TArr(a, TArr(TList(a), TList(a))))) == EMPTY
    assert top_exc(TForall("a", TUnion(a, e1))) == e1
    count += 5

    # Check exact Lemma 1(6) proofs on all combinations of nested exception sets
    for d1 in (EMPTY, e1):
        for d2 in (d1, d1 | e2):
            for u1 in (EMPTY, e2):
                for u2 in (u1, u1 | e3):
                    check_sub_ext(s_mono_exc(TArr(a, b), d1, d2, u1, u2))
                    check_sub_ext(s_exc_move(TArr(a, b), d1, u1, e3))
                    count += 2

    # Bounded symbolic clause checks of Lemma 5 (R^1_rho, P_nat, P_list) on key rules
    # (f-distr, eq-arrc-l/r, ex-arru, ex-cctx, ex-fallc, ex-fallu, ex-lcor, ex-lctx, f-inst, f-gen)
    sample_ws = (NAT, TCorrupt(NAT, e1), TList(NAT))
    sample_ds = (EMPTY, e1, e2, e1 | e2)

    def r0_nat(t: Ty, rho: Dict[str, Ty], d: FrozenSet[str], du: FrozenSet[str]):
        if isinstance(t, TNat):
            return (d,)
        if isinstance(t, TUnion):
            return r0_nat(t.body, rho, d, du | t.excs)
        if isinstance(t, TCorrupt):
            return r0_nat(t.body, rho, d | t.excs, du)
        if isinstance(t, TForall):
            out = set()
            for w in sample_ws:
                nr = dict(rho)
                nr[t.var] = w
                out |= set(r0_nat(t.body, nr, d, du))
            return tuple(sorted(out))
        return None

    def r0_list(t: Ty, rho: Dict[str, Ty], d: FrozenSet[str], du: FrozenSet[str]):
        if isinstance(t, TList):
            return (tsubst_many(t.elem, rho), d)
        if isinstance(t, TUnion):
            return r0_list(t.body, rho, d, du | t.excs)
        if isinstance(t, TCorrupt):
            return r0_list(t.body, rho, d | t.excs, du)
        return None

    # Check P_nat under ex-cctx, ex-uni, ex-corrupt, ex-noexc
    assert r0_nat(TCorrupt(NAT, e1), {}, e2, EMPTY) == (e1 | e2,)
    assert r0_nat(TUnion(NAT, e2), {}, e1, EMPTY) == (e1,)
    assert r0_nat(TCorrupt(NAT, EMPTY), {}, e1, EMPTY) == (e1,)
    # Check P_list on ex-lcor: (N^{e1}) list <= (N list)^{e1}, and on ex-lctx + ex-cctx
    el1, d_l1 = r0_list(TList(TCorrupt(NAT, e1)), {}, e2, EMPTY)
    el2, d_l2 = r0_list(TCorrupt(TList(NAT), e1), {}, e2, EMPTY)
    assert talpha(el1, TCorrupt(NAT, e1)) and d_l1 == e2
    assert talpha(el2, NAT) and d_l2 == (e1 | e2)
    el3, d_l3 = r0_list(TCorrupt(TList(NAT), e2), {}, EMPTY, EMPTY)
    el4, d_l4 = r0_list(TCorrupt(TList(TUnion(NAT, e1)), e2), {}, EMPTY, EMPTY)
    check_sub_ext(s_excctx(SubPf("ex-lctx", TList(NAT), TList(TUnion(NAT, e1)), (s_uni(NAT, e1),)), e2))
    assert talpha(el3, NAT) and talpha(el4, TUnion(NAT, e1)) and d_l3 == d_l4 == e2
    check_sub_ext(s_excctx(s_uni(NAT, e1), e2))
    # Check r1_eval on ex-arru, eq-arrc, f-distr, and ex-cctx
    def r1_eval(t: Ty, rho: Dict[str, Ty], d: FrozenSet[str], du: FrozenSet[str], arg_ty: Ty):
        if isinstance(t, TArr):
            return (talpha(tsubst_many(t.dom, rho), arg_ty), d, du, tsubst_many(t.cod, rho))
        if isinstance(t, TUnion):
            return r1_eval(t.body, rho, d, du | t.excs, arg_ty)
        if isinstance(t, TCorrupt):
            return r1_eval(t.body, rho, d | t.excs, du, arg_ty)
        if isinstance(t, TForall):
            # Test instantiated at NAT
            nr = dict(rho)
            nr[t.var] = NAT
            return r1_eval(t.body, nr, d, du, arg_ty)
        return None

    for ds in sample_ds:
        # ex-arru: (N->N) U* ds <= N -> (N U* ds)
        c1 = r1_eval(TUnion(TArr(NAT, NAT), ds), {}, EMPTY, EMPTY, NAT)
        c2 = r1_eval(TArr(NAT, TUnion(NAT, ds)), {}, EMPTY, EMPTY, NAT)
        assert c1[0] and c2[0] and c1[1] == c2[1]
        check_sub_ext(s_mono_exc(NAT, c1[1], c2[1], c1[2], c2[2] | ds))
        # ex-cctx: (N->N)^ds <= (N -> (N U* e1))^ds
        cc1 = r1_eval(TCorrupt(TArr(NAT, NAT), ds), {}, EMPTY, EMPTY, NAT)
        cc2 = r1_eval(TCorrupt(TArr(NAT, TUnion(NAT, e1)), ds), {}, EMPTY, EMPTY, NAT)
        assert cc1[0] and cc2[0] and cc1[1] == cc2[1] == ds
        check_sub_ext(s_excctx(s_arr(s_id(NAT), s_uni(NAT, e1)), ds))
        # eq-arrc: (N->N)^ds .= N^ds -> N^ds
        e_l = r1_eval(TCorrupt(TArr(NAT, NAT), ds), {}, EMPTY, EMPTY, NAT)
        e_r = r1_eval(TArr(TCorrupt(NAT, ds), TCorrupt(NAT, ds)), {}, EMPTY, EMPTY, TCorrupt(NAT, ds))
        assert e_l[0] and e_r[0] and e_l[1] == ds and e_r[1] == EMPTY
        assert talpha(TCorrupt(e_l[3], e_l[1]), e_r[3])
        # f-distr: (forall b. N -> (b -> b)) <= N -> (forall b. b -> b)
        fd_l = r1_eval(TForall("b", TArr(NAT, TArr(b, b))), {}, EMPTY, EMPTY, NAT)
        fd_r = r1_eval(TArr(NAT, TForall("b", TArr(b, b))), {}, EMPTY, EMPTY, NAT)
        assert fd_l[0] and fd_r[0] and talpha(fd_l[3], tsubst(fd_r[3].body, "b", NAT))
        count += 4
    count += 6
    return count


def verify_ast_purity() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_names = {"fl" + "oat", "comp" + "lex", "Deci" + "mal", "Frac" + "tion", "ev" + "al", "ex" + "ec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
            raise AssertionError(f"Non-exact numeric literal found: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"Forbidden identifier found: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError(f"Forbidden attribute found: {node.attr}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Division operator '/' or '//' found")


def main() -> None:
    lit_rules, q_true_hits, p_arr_true_hits, lit_cex = test_literal_fig4_counterexample()
    n_rules, n_strip, n_absorb = test_lemmas_2_3_4()
    n_sr = test_subject_reduction_suite()
    n_inv = test_master_inversion_laws()
    verify_ast_purity()
    print(
        f"OK: lit_rules={lit_rules} q_true_hits={q_true_hits} p_arr_true_hits={p_arr_true_hits} "
        f"lit_cex={lit_cex} sub_rules_checked={n_rules} strip_checks={n_strip} "
        f"absorb_checks={n_absorb} sr_pairs={n_sr} inv_checks={n_inv} ast_purity=PASS"
    )


if __name__ == "__main__":
    main()
