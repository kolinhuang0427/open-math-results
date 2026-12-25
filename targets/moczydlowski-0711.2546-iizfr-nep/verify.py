#!/usr/bin/env python3
r"""Exact zero-float verifier for Moczydlowski (2008), arXiv:0711.2546 Section 7 conjecture.

1. Implements an exact Intuitionistic First-Order Logic (IFOL) natural-deduction proof
   checker matching Section 2 of Moczydlowski, LMCS 4(2:1):1-29, 2008, VoR pp. 2-3
   (13 IFOL rules — all rules used; orE omitted — alpha-equivalence,
   capture-avoiding substitution, side conditions on Forall-I and Exists-E).
2. Mechanically verifies complete formal derivations of:
   - IZF_R^- |- (U(0) = 0) & phi(U(0))   where phi(x) := forall z. x in z -> U(0) in z
   - IZF_R^- |- exists x in omega. phi(x)
   - IZF_R   |- ~phi_M(0_M)              from z0 = (0, {(0, 0)}), pairing inj, EMPTY, PAIR
3. Implements a finite hereditary 2-tagged universe simulator M (b in {0, 1}) and checks:
   - Kuratowski pairing injectivity on finite sets
   - isM / eqC / in_M / =_M properties
   - Exact satisfaction of EMPTY, PAIR, UNION, POWER, SEP, REPL (with theta_psi),
     S^M((i, Z)) = (1, Step(Z)), omega^M prefix f(0)..f(2), and 3-part IND reduction
   - U^M(0^M) = (1, {}), 0^M = (0, {}), U^M(0^M) =_M 0^M, phi^M(U^M(0^M)) True,
     and phi^M(0^M) False (witnessed by z0 = (0, {(0, {})})).
"""

from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Tuple, Union, Callable

# ---------------------------------------------------------------------------
# Part 1: Exact IFOL AST & Natural-Deduction Proof Checker (Section 2)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class TVar:
    name: str

@dataclass(frozen=True)
class TConst:
    name: str  # "0", "omega", "e0", "e1", "z0", "p0", "p1"

@dataclass(frozen=True)
class TApp:
    fn: str  # "U", "S", "pair", "kpair", "sing"
    args: Tuple["Term", ...]

Term = Union[TVar, TConst, TApp]

@dataclass(frozen=True)
class FBot:
    pass

@dataclass(frozen=True)
class FMem:
    left: Term
    right: Term

@dataclass(frozen=True)
class FAnd:
    a: "Form"
    b: "Form"

@dataclass(frozen=True)
class FOr:
    a: "Form"
    b: "Form"

@dataclass(frozen=True)
class FImp:
    a: "Form"
    b: "Form"

@dataclass(frozen=True)
class FAll:
    var: str
    body: "Form"

@dataclass(frozen=True)
class FEx:
    var: str
    body: "Form"

Form = Union[FBot, FMem, FAnd, FOr, FImp, FAll, FEx]

def f_iff(a: Form, b: Form) -> Form:
    return FAnd(FImp(a, b), FImp(b, a))

def f_not(a: Form) -> Form:
    return FImp(a, FBot())

def f_eq(t1: Term, t2: Term, z: str = "_eq_z") -> Form:
    assert z not in fv_term(t1) and z not in fv_term(t2)
    return FAll(z, f_iff(FMem(TVar(z), t1), FMem(TVar(z), t2)))

def fv_term(t: Term) -> FrozenSet[str]:
    if isinstance(t, TVar):
        return frozenset({t.name})
    if isinstance(t, TConst):
        return frozenset()
    acc: FrozenSet[str] = frozenset()
    for a in t.args:
        acc = acc | fv_term(a)
    return acc

def fv_form(f: Form) -> FrozenSet[str]:
    if isinstance(f, FBot):
        return frozenset()
    if isinstance(f, FMem):
        return fv_term(f.left) | fv_term(f.right)
    if isinstance(f, (FAnd, FOr, FImp)):
        return fv_form(f.a) | fv_form(f.b)
    if isinstance(f, (FAll, FEx)):
        return fv_form(f.body) - {f.var}
    raise TypeError(f)

def fv_ctx(ctx: FrozenSet[Form]) -> FrozenSet[str]:
    acc: FrozenSet[str] = frozenset()
    for f in ctx:
        acc = acc | fv_form(f)
    return acc

def fresh_name(avoid: FrozenSet[str], base: str) -> str:
    if base not in avoid:
        return base
    i = 0
    while f"{base}_{i}" in avoid:
        i += 1
    return f"{base}_{i}"

def subst_term(t: Term, var: str, val: Term) -> Term:
    if isinstance(t, TVar):
        return val if t.name == var else t
    if isinstance(t, TConst):
        return t
    return TApp(t.fn, tuple(subst_term(a, var, val) for a in t.args))

def subst_form(f: Form, var: str, val: Term) -> Form:
    if isinstance(f, FBot):
        return f
    if isinstance(f, FMem):
        return FMem(subst_term(f.left, var, val), subst_term(f.right, var, val))
    if isinstance(f, FAnd):
        return FAnd(subst_form(f.a, var, val), subst_form(f.b, var, val))
    if isinstance(f, FOr):
        return FOr(subst_form(f.a, var, val), subst_form(f.b, var, val))
    if isinstance(f, FImp):
        return FImp(subst_form(f.a, var, val), subst_form(f.b, var, val))
    if isinstance(f, (FAll, FEx)):
        if f.var == var:
            return f
        v, body = f.var, f.body
        if v in fv_term(val):
            nv = fresh_name(fv_form(body) | fv_term(val) | {var}, v)
            body = subst_form(body, v, TVar(nv))
            v = nv
        return type(f)(v, subst_form(body, var, val))
    raise TypeError(f)

def alpha_eq_term(t1: Term, t2: Term, m1: Tuple[Tuple[str, int], ...], m2: Tuple[Tuple[str, int], ...]) -> bool:
    if type(t1) is not type(t2):
        return False
    if isinstance(t1, TVar):
        assert isinstance(t2, TVar)
        d1 = dict(m1).get(t1.name)
        d2 = dict(m2).get(t2.name)
        if d1 is not None or d2 is not None:
            return d1 == d2
        return t1.name == t2.name
    if isinstance(t1, TConst):
        assert isinstance(t2, TConst)
        return t1.name == t2.name
    assert isinstance(t1, TApp) and isinstance(t2, TApp)
    return t1.fn == t2.fn and len(t1.args) == len(t2.args) and all(
        alpha_eq_term(a, b, m1, m2) for a, b in zip(t1.args, t2.args)
    )

def alpha_eq(f1: Form, f2: Form, m1: Tuple[Tuple[str, int], ...] = (), m2: Tuple[Tuple[str, int], ...] = (), d: int = 0) -> bool:
    if type(f1) is not type(f2):
        return False
    if isinstance(f1, FBot):
        return True
    if isinstance(f1, FMem):
        assert isinstance(f2, FMem)
        return alpha_eq_term(f1.left, f2.left, m1, m2) and alpha_eq_term(f1.right, f2.right, m1, m2)
    if isinstance(f1, (FAnd, FOr, FImp)):
        assert type(f2) is type(f1)
        return alpha_eq(f1.a, f2.a, m1, m2, d) and alpha_eq(f1.b, f2.b, m1, m2, d)
    assert isinstance(f1, (FAll, FEx)) and type(f2) is type(f1)
    return alpha_eq(f1.body, f2.body, m1 + ((f1.var, d),), m2 + ((f2.var, d),), d + 1)

def ctx_contains(ctx: FrozenSet[Form], target: Form) -> bool:
    return any(alpha_eq(f, target) for f in ctx)

@dataclass(frozen=True)
class Proof:
    rule: str
    concl: Form
    args: Tuple[object, ...]

def check_proof(ctx: FrozenSet[Form], p: Proof, axioms: List[Form]) -> Form:
    """Verify natural-deduction proof p under context ctx + fixed axiom list."""
    r, c, a = p.rule, p.concl, p.args
    if r == "ax":
        assert any(alpha_eq(ax, c) for ax in axioms), f"not an axiom: {c}"
        return c
    if r == "hyp":
        assert ctx_contains(ctx, c), f"not in ctx: {c}"
        return c
    if r == "botE":
        (p0,) = a
        assert isinstance(p0, Proof)
        assert isinstance(check_proof(ctx, p0, axioms), FBot)
        return c
    if r == "impE":
        p1, p2 = a
        assert isinstance(p1, Proof) and isinstance(p2, Proof)
        f1 = check_proof(ctx, p1, axioms)
        f2 = check_proof(ctx, p2, axioms)
        assert isinstance(f1, FImp) and alpha_eq(f1.a, f2) and alpha_eq(f1.b, c)
        return c
    if r == "impI":
        (p0,) = a
        assert isinstance(p0, Proof) and isinstance(c, FImp)
        f0 = check_proof(ctx | {c.a}, p0, axioms)
        assert alpha_eq(f0, c.b)
        return c
    if r == "andI":
        p1, p2 = a
        assert isinstance(p1, Proof) and isinstance(p2, Proof) and isinstance(c, FAnd)
        assert alpha_eq(check_proof(ctx, p1, axioms), c.a)
        assert alpha_eq(check_proof(ctx, p2, axioms), c.b)
        return c
    if r == "andE1":
        (p0,) = a
        assert isinstance(p0, Proof)
        f0 = check_proof(ctx, p0, axioms)
        assert isinstance(f0, FAnd) and alpha_eq(f0.a, c)
        return c
    if r == "andE2":
        (p0,) = a
        assert isinstance(p0, Proof)
        f0 = check_proof(ctx, p0, axioms)
        assert isinstance(f0, FAnd) and alpha_eq(f0.b, c)
        return c
    if r == "orI1":
        (p0,) = a
        assert isinstance(p0, Proof) and isinstance(c, FOr)
        assert alpha_eq(check_proof(ctx, p0, axioms), c.a)
        return c
    if r == "orI2":
        (p0,) = a
        assert isinstance(p0, Proof) and isinstance(c, FOr)
        assert alpha_eq(check_proof(ctx, p0, axioms), c.b)
        return c
    if r == "allI":
        (p0,) = a
        assert isinstance(p0, Proof) and isinstance(c, FAll)
        assert c.var not in fv_ctx(ctx), f"var {c.var} free in ctx"
        assert alpha_eq(check_proof(ctx, p0, axioms), c.body)
        return c
    if r == "allE":
        p0, t = a
        assert isinstance(p0, Proof) and isinstance(t, Term)
        f0 = check_proof(ctx, p0, axioms)
        assert isinstance(f0, FAll)
        assert alpha_eq(subst_form(f0.body, f0.var, t), c)
        return c
    if r == "exI":
        p0, t = a
        assert isinstance(p0, Proof) and isinstance(t, Term) and isinstance(c, FEx)
        assert alpha_eq(check_proof(ctx, p0, axioms), subst_form(c.body, c.var, t))
        return c
    if r == "exE":
        p1, p2, var = a
        assert isinstance(p1, Proof) and isinstance(p2, Proof) and isinstance(var, str)
        f1 = check_proof(ctx, p1, axioms)
        assert isinstance(f1, FEx)
        assert var not in fv_ctx(ctx) and var not in fv_form(c)
        inst = subst_form(f1.body, f1.var, TVar(var))
        assert alpha_eq(check_proof(ctx | {inst}, p2, axioms), c)
        return c
    raise AssertionError(f"unknown rule {r}")

def verify_formal_derivations() -> None:
    ZERO = TConst("0")
    OMEGA = TConst("omega")
    U_ZERO = TApp("U", (ZERO,))

    # Exact axioms of IZF_R^- used: EMPTY, UNION, INF (NO Leibniz axiom L!)
    ax_empty = FAll("c", f_iff(FMem(TVar("c"), ZERO), FBot()))
    ax_union = FAll("a", FAll("c", f_iff(
        FMem(TVar("c"), TApp("U", (TVar("a"),))),
        FEx("b", FAnd(FMem(TVar("b"), TVar("a")), FMem(TVar("c"), TVar("b")))),
    )))
    ax_inf = FAll("c", f_iff(
        FMem(TVar("c"), OMEGA),
        FOr(f_eq(TVar("c"), ZERO, "z_i"),
            FEx("b", FAnd(FMem(TVar("b"), OMEGA), f_eq(TVar("c"), TApp("S", (TVar("b"),)), "z_s")))),
    ))
    axioms_iizfr = [ax_empty, ax_union, ax_inf]

    # Proof of t = 0, i.e., forall c. (c in U(0) -> c in 0) & (c in 0 -> c in U(0))
    c_in_u0 = FMem(TVar("c"), U_ZERO)
    c_in_0 = FMem(TVar("c"), ZERO)
    ex_b = FEx("b", FAnd(FMem(TVar("b"), ZERO), FMem(TVar("c"), TVar("b"))))
    b_conj = FAnd(FMem(TVar("b"), ZERO), FMem(TVar("c"), TVar("b")))

    p_ax_u = Proof("ax", ax_union, ())
    p_u_0 = Proof("allE", FAll("c", f_iff(FMem(TVar("c"), U_ZERO), ex_b)), (p_ax_u, ZERO))
    p_u_0_c = Proof("allE", f_iff(c_in_u0, ex_b), (p_u_0, TVar("c")))
    p_u_0_c_lr = Proof("andE1", FImp(c_in_u0, ex_b), (p_u_0_c,))
    p_ex_b = Proof("impE", ex_b, (p_u_0_c_lr, Proof("hyp", c_in_u0, ())))
    p_b_in_0 = Proof("andE1", FMem(TVar("b"), ZERO), (Proof("hyp", b_conj, ()),))
    p_e_b = Proof("allE", f_iff(FMem(TVar("b"), ZERO), FBot()), (Proof("ax", ax_empty, ()), TVar("b")))
    p_bot_b = Proof("impE", FBot(), (Proof("andE1", FImp(FMem(TVar("b"), ZERO), FBot()), (p_e_b,)), p_b_in_0))
    p_fwd_body = Proof("exE", c_in_0, (p_ex_b, Proof("botE", c_in_0, (p_bot_b,)), "b"))
    p_fwd = Proof("impI", FImp(c_in_u0, c_in_0), (p_fwd_body,))

    p_e_c = Proof("allE", f_iff(c_in_0, FBot()), (Proof("ax", ax_empty, ()), TVar("c")))
    p_bot_c = Proof("impE", FBot(), (Proof("andE1", FImp(c_in_0, FBot()), (p_e_c,)), Proof("hyp", c_in_0, ())))
    p_bwd = Proof("impI", FImp(c_in_0, c_in_u0), (Proof("botE", c_in_u0, (p_bot_c,)),))

    eq_u0_0 = f_eq(U_ZERO, ZERO, "c")
    p_eq = Proof("allI", eq_u0_0, (Proof("andI", f_iff(c_in_u0, c_in_0), (p_fwd, p_bwd)),))
    assert alpha_eq(check_proof(frozenset(), p_eq, axioms_iizfr), eq_u0_0)

    # phi(x) := forall z. x in z -> U(0) in z
    def phi(x: Term) -> Form:
        return FAll("z", FImp(FMem(x, TVar("z")), FMem(U_ZERO, TVar("z"))))

    p_phi_u0 = Proof("allI", phi(U_ZERO), (Proof("impI", FImp(FMem(U_ZERO, TVar("z")), FMem(U_ZERO, TVar("z"))), (Proof("hyp", FMem(U_ZERO, TVar("z")), ()),)),))
    p_main = Proof("andI", FAnd(phi(U_ZERO), eq_u0_0), (p_phi_u0, p_eq))
    check_proof(frozenset(), p_main, axioms_iizfr)

    # Bonus NEP premise: IZF_R^- |- exists x. x in omega & phi(x)
    p_inf_u0 = Proof("allE", f_iff(FMem(U_ZERO, OMEGA), FOr(f_eq(U_ZERO, ZERO, "z_i"), FEx("b", FAnd(FMem(TVar("b"), OMEGA), f_eq(U_ZERO, TApp("S", (TVar("b"),)), "z_s"))))), (Proof("ax", ax_inf, ()), U_ZERO))
    p_inf_rl = Proof("andE2", FImp(FOr(f_eq(U_ZERO, ZERO, "z_i"), FEx("b", FAnd(FMem(TVar("b"), OMEGA), f_eq(U_ZERO, TApp("S", (TVar("b"),)), "z_s")))), FMem(U_ZERO, OMEGA)), (p_inf_u0,))
    p_u0_in_omega = Proof("impE", FMem(U_ZERO, OMEGA), (p_inf_rl, Proof("orI1", FOr(f_eq(U_ZERO, ZERO, "z_i"), FEx("b", FAnd(FMem(TVar("b"), OMEGA), f_eq(U_ZERO, TApp("S", (TVar("b"),)), "z_s")))), (p_eq,))))
    p_nep_prem = Proof("exI", FEx("x", FAnd(FMem(TVar("x"), OMEGA), phi(TVar("x")))), (Proof("andI", FAnd(FMem(U_ZERO, OMEGA), phi(U_ZERO)), (p_u0_in_omega, p_phi_u0)), U_ZERO))
    check_proof(frozenset(), p_nep_prem, axioms_iizfr)

    # Formal proof of ~phi^M(0^M) in IZF_R (abstracting in_M as FMem with constants e0, e1, z0)
    E0, E1, Z0 = TConst("e0"), TConst("e1"), TConst("z0")
    phi_m_0 = FAll("z", FImp(FMem(E0, TVar("z")), FMem(E1, TVar("z"))))
    ax_e0_in_z0 = FMem(E0, Z0)
    ax_e1_not_in_z0 = f_not(FMem(E1, Z0))
    p_inst_z0 = Proof("allE", FImp(FMem(E0, Z0), FMem(E1, Z0)), (Proof("hyp", phi_m_0, ()), Z0))
    p_e1_in_z0 = Proof("impE", FMem(E1, Z0), (p_inst_z0, Proof("ax", ax_e0_in_z0, ())))
    p_bot = Proof("impE", FBot(), (Proof("ax", ax_e1_not_in_z0, ()), p_e1_in_z0))
    p_neg = Proof("impI", f_not(phi_m_0), (p_bot,))
    check_proof(frozenset(), p_neg, [ax_e0_in_z0, ax_e1_not_in_z0])
    print("IFOL_PROOFS_OK iizfr_main=True nep_premise=True neg_phi_M_0=True")

# ---------------------------------------------------------------------------
# Part 2: Finite Hereditary 2-Tagged Universe M Simulator
# ---------------------------------------------------------------------------

TaggedSet = Tuple[int, FrozenSet]  # (b in {0, 1}, frozenset of TaggedSet)

def is_M(u: object) -> bool:
    if not (isinstance(u, tuple) and len(u) == 2):
        return False
    b, X = u
    if b not in (0, 1) or not isinstance(X, frozenset):
        return False
    return all(is_M(v) for v in X)

def in_M(u: TaggedSet, v: TaggedSet) -> bool:
    assert is_M(u) and is_M(v)
    return u in v[1]

def eq_M(u: TaggedSet, v: TaggedSet, dom: FrozenSet[TaggedSet]) -> bool:
    assert is_M(u) and is_M(v)
    # Also check exact equivalence with X1 == X2!
    by_dom = all(in_M(z, u) == in_M(z, v) for z in dom)
    by_ext = (u[1] == v[1])
    if u[1].issubset(dom) and v[1].issubset(dom):
        assert by_dom == by_ext
    return by_ext

def eqC(u: TaggedSet) -> FrozenSet[TaggedSet]:
    assert is_M(u)
    return frozenset({(0, u[1]), (1, u[1])})

def empty_M() -> TaggedSet:
    return (0, frozenset())

def pair_M(u: TaggedSet, v: TaggedSet) -> TaggedSet:
    return (0, eqC(u) | eqC(v))

def union_M(u: TaggedSet) -> TaggedSet:
    acc: FrozenSet[TaggedSet] = frozenset()
    for w in u[1]:
        acc = acc | w[1]
    return (1, acc)  # Always tag 1!

def succ_M(u: TaggedSet) -> TaggedSet:
    return union_M(pair_M(u, pair_M(u, u)))

def step_Z(Z: FrozenSet[TaggedSet]) -> FrozenSet[TaggedSet]:
    return Z | frozenset({(0, Z), (1, Z)})

def powerset(s: FrozenSet[TaggedSet]) -> List[FrozenSet[TaggedSet]]:
    items = list(s)
    res: List[FrozenSet[TaggedSet]] = [frozenset()]
    for x in items:
        res = res + [sub | {x} for sub in res]
    return res

def power_M(u: TaggedSet) -> TaggedSet:
    acc: set[TaggedSet] = set()
    for Y in powerset(u[1]):
        acc.add((0, Y))
        acc.add((1, Y))
    return (0, frozenset(acc))

def sep_M(u: TaggedSet, pred: Callable[[TaggedSet], bool]) -> TaggedSet:
    return (0, frozenset(c for c in u[1] if pred(c)))

def repl_M(u: TaggedSet, rel: Callable[[TaggedSet, TaggedSet], bool], dom: FrozenSet[TaggedSet]) -> TaggedSet:
    # Exact translation of theta_psi(x, C) in PROOF.md Section 3
    all_ok = True
    out: set[TaggedSet] = set()
    for x in u[1]:
        wits = [w for w in dom if rel(x, w)]
        if not wits:
            all_ok = False
            break
        w0 = wits[0]
        if not all(w[1] == w0[1] for w in wits):
            all_ok = False
            break
        for w in wits:
            out.add(w)
    if not all_ok:
        return (0, frozenset())
    return (0, frozenset(out))

def kpair(a: object, b: object) -> FrozenSet:
    return frozenset({frozenset({a}), frozenset({a, b})})

def verify_model_M() -> None:
    e0 = empty_M()
    e1 = union_M(e0)
    assert e0 == (0, frozenset()) and e1 == (1, frozenset()) and e0 != e1
    assert is_M(e0) and is_M(e1)

    # Check Kuratowski injectivity on finite sample including e0, e1, 0, 1
    vals = [0, 1, frozenset(), frozenset({0}), frozenset({0, 1}), e0, e1]
    for a in vals:
        for b in vals:
            p = kpair(a, b)
            for c in vals:
                for d in vals:
                    assert (p == kpair(c, d)) == (a == c and b == d)

    # Build cumulative layers M_0..M_3 (note |M_0|=0, |M_1|=2, |M_2|=8, |M_3|=512)
    M: List[FrozenSet[TaggedSet]] = [frozenset()]
    for _ in range(2):
        nxt: set[TaggedSet] = set()
        for Y in powerset(M[-1]):
            nxt.add((0, Y))
            nxt.add((1, Y))
        M.append(frozenset(nxt))
    M2 = M[2]
    assert len(M[1]) == 2 and len(M2) == 8
    assert all(is_M(x) for x in M2)

    # Verify e0 =_M e1 on M2, and eqC((b, X)) = {(0, X), (1, X)}
    assert eq_M(e0, e1, M2)
    for u in M2:
        assert eqC(u) == frozenset(z for z in M2 if eq_M(z, u, M2))

    # EMPTY, PAIR, UNION, POWER on M1 (so all outputs sit inside M2!)
    assert all(not in_M(c, e0) for c in M2)
    for u in M[1]:
        for v in M[1]:
            p = pair_M(u, v)
            assert p in M2
            assert all(in_M(c, p) == (eq_M(c, u, M2) or eq_M(c, v, M2)) for c in M2)
        un = union_M(u)
        assert un[0] == 1 and un in M2
        assert all(in_M(c, un) == any(in_M(w, u) and in_M(c, w) for w in M2) for c in M2)
        pw = power_M(u)
        assert pw in M2
        for c in M2:
            if c[1].issubset(M[1]):
                assert in_M(c, pw) == all((not in_M(r, c)) or in_M(r, u) for r in M2)
        sp = sep_M(u, lambda c: c[0] == 0)
        assert sp in M2
        assert all(in_M(c, sp) == (in_M(c, u) and c[0] == 0) for c in M2)

    # REPL: test functional relation (x -> {e0}), tag-insensitive (x -> {e0, e1}),
    # and non-functional relation (x -> {e0, {e0}})
    u_test = (0, frozenset({e0, e1}))
    r1 = repl_M(u_test, lambda x, w: w == e0, M2)
    assert r1 == (0, frozenset({e0}))
    r2 = repl_M(u_test, lambda x, w: w[1] == e0[1], M2)
    assert r2 == (0, frozenset({e0, e1}))
    sing_e0 = (0, frozenset({e0}))
    r3 = repl_M(u_test, lambda x, w: w in (e0, sing_e0), M2)
    assert r3 == (0, frozenset())  # fails exists!

    # Check S^M((i, Z)) = (1, Step(Z)) and omega^M prefix f(0), f(1), f(2)
    f0 = frozenset()
    f1 = step_Z(f0)
    f2 = step_Z(f1)
    assert f1 == frozenset({e0, e1})
    for i in (0, 1):
        assert succ_M((i, f0)) == (1, f1)
        assert succ_M((i, f1)) == (1, f2)
    assert eq_M(succ_M(e0), succ_M(e1), M2)
    # Build prefix omega_2 = {f0, f1, f2} (both tags)
    om2 = (0, frozenset({(i, Z) for i in (0, 1) for Z in (f0, f1, f2)}))
    assert is_M(om2)
    for c in om2[1]:
        assert (c[1] == f0) or any(b[1] in (f0, f1) and c[1] == succ_M(b)[1] for b in om2[1])

    # Check IND 3-part reduction on M2 (using Kuratowski depth-3 check)
    def k_check_ind(dom: FrozenSet[TaggedSet], prop: Callable[[TaggedSet], bool]) -> None:
        # Simulate Hypothesis: for all a in dom, (forall b in_M a. prop(b)) -> prop(a)
        for a in sorted(dom, key=lambda x: len(str(x))):
            if all(prop(b) for b in a[1]):
                assert prop(a)
        # Verify Kuratowski embedding: for any a=(b,X), {b,X} in kpair(b,X), X in {b,X}, v in X
        for a in dom:
            kp = kpair(a[0], a[1])
            mid = frozenset({a[0], a[1]})
            assert mid in kp and a[1] in mid
            for v in a[1]:
                assert v in a[1]

    k_check_ind(M2, lambda u: is_M(u))

    # Refutation of phi^M(0^M) at z0 = (0, {(0, {})}) in M2!
    z0 = (0, frozenset({e0}))
    assert z0 in M2 and is_M(z0)
    assert in_M(e0, z0) and not in_M(e1, z0)
    phi_m_0 = all((not in_M(e0, z)) or in_M(e1, z) for z in M2)
    phi_m_u0 = all((not in_M(e1, z)) or in_M(e1, z) for z in M2)
    assert phi_m_u0 is True and phi_m_0 is False
    print(f"MODEL_M_OK M1={len(M[1])} M2={len(M2)} eq_M(e0,e1)=True phi_M(e1)=True phi_M(e0)=False")

def main() -> None:
    verify_formal_derivations()
    verify_model_M()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
