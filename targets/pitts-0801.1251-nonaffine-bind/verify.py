#!/usr/bin/env python3
r"""Exact zero-float verifier for Pitts & Shinwell (2008), Example 5.11 (exa:conjecture).

Implements the FreshML abstract machine from arXiv:0801.1251 / LMCS 4(1:4) (2008),
Figures fig:lans, fig:typr, fig:trar, fig:exaoa:
1. Exact AST, typing checker, capture-avoiding variable substitution, non-capturing
   atom renaming, and all 9 transition rules (with eq, lt, ord, card observations).
2. Verifies eq. (21): <[a', a], Id o (x. x ()), v'{a'/a}> terminates in 6 steps at (),
   while <[a', a], Id o (x. x ()), v{a'/a}> self-loops on v ().
3. Verifies Lemma 1: for all non-empty states of length 1..4 and all d in s \ {s[0]},
   v'_d u deterministically reaches v () in exactly 5 steps (which self-loops).
4. Implements the binder-indexed relation |>_{c0, B} exactly and tests Lemma 2
   (reflexivity, monotonicity, closed-value substitution, fresh-atom renaming),
   Lemma 3 (inversion at B = empty), and Proposition 4 (lockstep simulation) across
   adversarial contexts (including nested «a»(«a»v'), «a»(«b»v'), «b»(«a»v'),
   swap-style rebinding, and extra non-affine observations lt/card).
"""

from dataclasses import dataclass
from typing import Tuple, Union, FrozenSet, Dict, List, Optional

# ---------------------------------------------------------------------------
# Types (fig:lans)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class TUnit:
    pass

@dataclass(frozen=True)
class TAtm:
    pass

@dataclass(frozen=True)
class TNat:
    pass

@dataclass(frozen=True)
class TProd:
    t1: "Ty"
    t2: "Ty"

@dataclass(frozen=True)
class TFun:
    t1: "Ty"
    t2: "Ty"

@dataclass(frozen=True)
class TBnd:
    t: "Ty"

Ty = Union[TUnit, TAtm, TNat, TProd, TFun, TBnd]

UNIT = TUnit()
ATM = TAtm()
NAT = TNat()
UNIT_TO_UNIT = TFun(UNIT, UNIT)

# ---------------------------------------------------------------------------
# Syntax (fig:lans)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Var:
    name: str

@dataclass(frozen=True)
class UnitVal:
    pass

@dataclass(frozen=True)
class Atom:
    name: str

@dataclass(frozen=True)
class Pair:
    v1: "Expr"
    v2: "Expr"

@dataclass(frozen=True)
class Con:
    ctor: str  # "Zero" or "Succ"
    v: "Expr"

@dataclass(frozen=True)
class Fun:
    fname: str
    xname: str
    body: "Expr"

@dataclass(frozen=True)
class Bind:
    v1: "Expr"
    v2: "Expr"

@dataclass(frozen=True)
class Let:
    xname: str
    e1: "Expr"
    e2: "Expr"

@dataclass(frozen=True)
class Fst:
    v: "Expr"

@dataclass(frozen=True)
class Snd:
    v: "Expr"

@dataclass(frozen=True)
class App:
    v1: "Expr"
    v2: "Expr"

@dataclass(frozen=True)
class MatchNat:
    v: "Expr"
    z0: str
    ez: "Expr"
    y: str
    es: "Expr"

@dataclass(frozen=True)
class Fresh:
    pass

@dataclass(frozen=True)
class Unbind:
    v: "Expr"

@dataclass(frozen=True)
class Obs:
    op: str  # "eq", "lt", "ord", "card"
    args: Tuple["Expr", ...]

Expr = Union[
    Var, UnitVal, Atom, Pair, Con, Fun, Bind,
    Let, Fst, Snd, App, MatchNat, Fresh, Unbind, Obs,
]

@dataclass(frozen=True)
class Frame:
    xname: str
    body: Expr

Stk = Tuple[Frame, ...]  # left = bottom (Id = ()), right = top

VAL_TYPES = (Var, UnitVal, Atom, Pair, Con, Fun, Bind)

def is_val(e: Expr) -> bool:
    if isinstance(e, (Var, UnitVal, Atom, Fun)):
        return True
    if isinstance(e, Pair):
        return is_val(e.v1) and is_val(e.v2)
    if isinstance(e, Con):
        return is_val(e.v)
    if isinstance(e, Bind):
        return is_val(e.v1) and is_val(e.v2)
    return False

def rep_nat(m: int) -> Expr:
    assert m >= 0
    cur: Expr = Con("Zero", UnitVal())
    for _ in range(m):
        cur = Con("Succ", cur)
    return cur

# ---------------------------------------------------------------------------
# Free variables, atoms, fresh var gen, capture-avoiding subst, atom rename
# ---------------------------------------------------------------------------

def fv(e: Expr) -> FrozenSet[str]:
    if isinstance(e, Var):
        return frozenset({e.name})
    if isinstance(e, (UnitVal, Atom, Fresh)):
        return frozenset()
    if isinstance(e, (Pair, Bind, App)):
        return fv(e.v1) | fv(e.v2)
    if isinstance(e, (Con, Fst, Snd, Unbind)):
        return fv(e.v)
    if isinstance(e, Fun):
        return fv(e.body) - {e.fname, e.xname}
    if isinstance(e, Let):
        return fv(e.e1) | (fv(e.e2) - {e.xname})
    if isinstance(e, MatchNat):
        return fv(e.v) | (fv(e.ez) - {e.z0}) | (fv(e.es) - {e.y})
    if isinstance(e, Obs):
        acc: FrozenSet[str] = frozenset()
        for a in e.args:
            acc = acc | fv(a)
        return acc
    raise TypeError(e)

def fv_stk(stk: Stk) -> FrozenSet[str]:
    acc: FrozenSet[str] = frozenset()
    for fr in stk:
        acc = acc | (fv(fr.body) - {fr.xname})
    return acc

def atoms(e: Expr) -> FrozenSet[str]:
    if isinstance(e, Atom):
        return frozenset({e.name})
    if isinstance(e, (Var, UnitVal, Fresh)):
        return frozenset()
    if isinstance(e, (Pair, Bind, App)):
        return atoms(e.v1) | atoms(e.v2)
    if isinstance(e, (Con, Fst, Snd, Unbind)):
        return atoms(e.v)
    if isinstance(e, Fun):
        return atoms(e.body)
    if isinstance(e, Let):
        return atoms(e.e1) | atoms(e.e2)
    if isinstance(e, MatchNat):
        return atoms(e.v) | atoms(e.ez) | atoms(e.es)
    if isinstance(e, Obs):
        acc: FrozenSet[str] = frozenset()
        for a in e.args:
            acc = acc | atoms(a)
        return acc
    raise TypeError(e)

def atoms_stk(stk: Stk) -> FrozenSet[str]:
    acc: FrozenSet[str] = frozenset()
    for fr in stk:
        acc = acc | atoms(fr.body)
    return acc

def fresh_var(avoid: FrozenSet[str], base: str) -> str:
    if base not in avoid:
        return base
    i = 0
    while f"{base}_{i}" in avoid:
        i += 1
    return f"{base}_{i}"

def rename_var(e: Expr, old: str, new: str) -> Expr:
    if old == new:
        return e
    return subst(e, {old: Var(new)})

def subst(e: Expr, env: Dict[str, Expr]) -> Expr:
    if not env:
        return e
    if isinstance(e, Var):
        return env.get(e.name, e)
    if isinstance(e, (UnitVal, Atom, Fresh)):
        return e
    if isinstance(e, Pair):
        return Pair(subst(e.v1, env), subst(e.v2, env))
    if isinstance(e, Bind):
        return Bind(subst(e.v1, env), subst(e.v2, env))
    if isinstance(e, App):
        return App(subst(e.v1, env), subst(e.v2, env))
    if isinstance(e, Con):
        return Con(e.ctor, subst(e.v, env))
    if isinstance(e, Fst):
        return Fst(subst(e.v, env))
    if isinstance(e, Snd):
        return Snd(subst(e.v, env))
    if isinstance(e, Unbind):
        return Unbind(subst(e.v, env))
    if isinstance(e, Obs):
        return Obs(e.op, tuple(subst(a, env) for a in e.args))
    if isinstance(e, Fun):
        env2 = {k: v for k, v in env.items() if k != e.fname and k != e.xname}
        if not env2:
            return e
        used: FrozenSet[str] = frozenset(env2.keys()) | fv(e.body)
        for val in env2.values():
            used = used | fv(val)
        fn, xn, body = e.fname, e.xname, e.body
        avoid_vals: FrozenSet[str] = frozenset()
        for val in env2.values():
            avoid_vals = avoid_vals | fv(val)
        if fn in avoid_vals:
            nfn = fresh_var(used | {fn, xn}, fn)
            body = rename_var(body, fn, nfn)
            fn = nfn
            used = used | {fn}
        if xn in avoid_vals or xn == fn:
            nxn = fresh_var(used | {fn, xn}, xn)
            body = rename_var(body, xn, nxn)
            xn = nxn
        return Fun(fn, xn, subst(body, env2))
    if isinstance(e, Let):
        e1 = subst(e.e1, env)
        env2 = {k: v for k, v in env.items() if k != e.xname}
        if not env2:
            return Let(e.xname, e1, e.e2)
        avoid_vals = frozenset()
        for val in env2.values():
            avoid_vals = avoid_vals | fv(val)
        xn, e2 = e.xname, e.e2
        if xn in avoid_vals:
            nxn = fresh_var(avoid_vals | fv(e2) | frozenset(env2.keys()), xn)
            e2 = rename_var(e2, xn, nxn)
            xn = nxn
        return Let(xn, e1, subst(e2, env2))
    if isinstance(e, MatchNat):
        v = subst(e.v, env)
        ez_env = {k: val for k, val in env.items() if k != e.z0}
        es_env = {k: val for k, val in env.items() if k != e.y}
        z0, ez = e.z0, e.ez
        if ez_env:
            avz: FrozenSet[str] = frozenset()
            for val in ez_env.values():
                avz = avz | fv(val)
            if z0 in avz:
                nz0 = fresh_var(avz | fv(ez) | frozenset(ez_env.keys()), z0)
                ez = rename_var(ez, z0, nz0)
                z0 = nz0
            ez = subst(ez, ez_env)
        y, es = e.y, e.es
        if es_env:
            avs: FrozenSet[str] = frozenset()
            for val in es_env.values():
                avs = avs | fv(val)
            if y in avs:
                ny = fresh_var(avs | fv(es) | frozenset(es_env.keys()), y)
                es = rename_var(es, y, ny)
                y = ny
            es = subst(es, es_env)
        return MatchNat(v, z0, ez, y, es)
    raise TypeError(e)

def rename_atom(e: Expr, old: str, new: str) -> Expr:
    """Non-capture-avoiding atom renaming e{new/old} (fig:trar)."""
    if isinstance(e, Atom):
        return Atom(new) if e.name == old else e
    if isinstance(e, (Var, UnitVal, Fresh)):
        return e
    if isinstance(e, Pair):
        return Pair(rename_atom(e.v1, old, new), rename_atom(e.v2, old, new))
    if isinstance(e, Bind):
        return Bind(rename_atom(e.v1, old, new), rename_atom(e.v2, old, new))
    if isinstance(e, App):
        return App(rename_atom(e.v1, old, new), rename_atom(e.v2, old, new))
    if isinstance(e, Con):
        return Con(e.ctor, rename_atom(e.v, old, new))
    if isinstance(e, Fst):
        return Fst(rename_atom(e.v, old, new))
    if isinstance(e, Snd):
        return Snd(rename_atom(e.v, old, new))
    if isinstance(e, Unbind):
        return Unbind(rename_atom(e.v, old, new))
    if isinstance(e, Obs):
        return Obs(e.op, tuple(rename_atom(a, old, new) for a in e.args))
    if isinstance(e, Fun):
        return Fun(e.fname, e.xname, rename_atom(e.body, old, new))
    if isinstance(e, Let):
        return Let(e.xname, rename_atom(e.e1, old, new), rename_atom(e.e2, old, new))
    if isinstance(e, MatchNat):
        return MatchNat(
            rename_atom(e.v, old, new),
            e.z0, rename_atom(e.ez, old, new),
            e.y, rename_atom(e.es, old, new),
        )
    raise TypeError(e)

def rename_atom_stk(stk: Stk, old: str, new: str) -> Stk:
    return tuple(Frame(fr.xname, rename_atom(fr.body, old, new)) for fr in stk)

def alpha_eq(e1: Expr, e2: Expr, m1: Tuple[Tuple[str, int], ...] = (), m2: Tuple[Tuple[str, int], ...] = (), depth: int = 0) -> bool:
    if type(e1) is not type(e2):
        return False
    if isinstance(e1, Var):
        assert isinstance(e2, Var)
        d1 = dict(m1).get(e1.name)
        d2 = dict(m2).get(e2.name)
        if d1 is not None or d2 is not None:
            return d1 == d2
        return e1.name == e2.name
    if isinstance(e1, (UnitVal, Fresh)):
        return True
    if isinstance(e1, Atom):
        assert isinstance(e2, Atom)
        return e1.name == e2.name
    if isinstance(e1, (Pair, Bind, App)):
        return alpha_eq(e1.v1, e2.v1, m1, m2, depth) and alpha_eq(e1.v2, e2.v2, m1, m2, depth)
    if isinstance(e1, Con):
        return e1.ctor == e2.ctor and alpha_eq(e1.v, e2.v, m1, m2, depth)
    if isinstance(e1, (Fst, Snd, Unbind)):
        return alpha_eq(e1.v, e2.v, m1, m2, depth)
    if isinstance(e1, Obs):
        return e1.op == e2.op and len(e1.args) == len(e2.args) and all(
            alpha_eq(a, b, m1, m2, depth) for a, b in zip(e1.args, e2.args)
        )
    if isinstance(e1, Fun):
        # Match simultaneous binding (f, x) with f != x
        if e1.fname == e1.xname or e2.fname == e2.xname:
            return False
        nm1 = m1 + ((e1.fname, depth), (e1.xname, depth + 1))
        nm2 = m2 + ((e2.fname, depth), (e2.xname, depth + 1))
        return alpha_eq(e1.body, e2.body, nm1, nm2, depth + 2)
    if isinstance(e1, Let):
        return alpha_eq(e1.e1, e2.e1, m1, m2, depth) and alpha_eq(
            e1.e2, e2.e2, m1 + ((e1.xname, depth),), m2 + ((e2.xname, depth),), depth + 1
        )
    if isinstance(e1, MatchNat):
        return (
            alpha_eq(e1.v, e2.v, m1, m2, depth)
            and alpha_eq(e1.ez, e2.ez, m1 + ((e1.z0, depth),), m2 + ((e2.z0, depth),), depth + 1)
            and alpha_eq(e1.es, e2.es, m1 + ((e1.y, depth),), m2 + ((e2.y, depth),), depth + 1)
        )
    raise TypeError(e1)

def alpha_eq_stk(s1: Stk, s2: Stk) -> bool:
    if len(s1) != len(s2):
        return False
    return all(
        alpha_eq(f1.body, f2.body, ((f1.xname, 0),), ((f2.xname, 0),), 1)
        for f1, f2 in zip(s1, s2)
    )

# ---------------------------------------------------------------------------
# Type checker (fig:typr)
# ---------------------------------------------------------------------------

def infer_type(gamma: Dict[str, Ty], e: Expr, hints: Optional[Dict[Fun, Ty]] = None) -> Ty:
    if isinstance(e, Var):
        assert e.name in gamma, f"unbound var {e.name}"
        return gamma[e.name]
    if isinstance(e, UnitVal):
        return UNIT
    if isinstance(e, Atom):
        return ATM
    if isinstance(e, Pair):
        return TProd(infer_type(gamma, e.v1, hints), infer_type(gamma, e.v2, hints))
    if isinstance(e, Con):
        t = infer_type(gamma, e.v, hints)
        if e.ctor == "Zero":
            assert t == UNIT
            return NAT
        if e.ctor == "Succ":
            assert t == NAT
            return NAT
        raise AssertionError(f"unknown ctor {e.ctor}")
    if isinstance(e, Bind):
        assert infer_type(gamma, e.v1, hints) == ATM
        return TBnd(infer_type(gamma, e.v2, hints))
    if isinstance(e, Fun):
        assert hints is not None and e in hints, f"need type annotation for {e}"
        ft = hints[e]
        assert isinstance(ft, TFun)
        assert e.fname != e.xname
        g2 = dict(gamma)
        g2[e.fname] = ft
        g2[e.xname] = ft.t1
        assert infer_type(g2, e.body, hints) == ft.t2
        return ft
    if isinstance(e, Let):
        t1 = infer_type(gamma, e.e1, hints)
        g2 = dict(gamma)
        g2[e.xname] = t1
        return infer_type(g2, e.e2, hints)
    if isinstance(e, Fst):
        t = infer_type(gamma, e.v, hints)
        assert isinstance(t, TProd)
        return t.t1
    if isinstance(e, Snd):
        t = infer_type(gamma, e.v, hints)
        assert isinstance(t, TProd)
        return t.t2
    if isinstance(e, App):
        t1 = infer_type(gamma, e.v1, hints)
        t2 = infer_type(gamma, e.v2, hints)
        assert isinstance(t1, TFun) and t1.t1 == t2
        return t1.t2
    if isinstance(e, MatchNat):
        assert infer_type(gamma, e.v, hints) == NAT
        gz = dict(gamma)
        gz[e.z0] = UNIT
        tz = infer_type(gz, e.ez, hints)
        gs = dict(gamma)
        gs[e.y] = NAT
        ts = infer_type(gs, e.es, hints)
        assert tz == ts
        return tz
    if isinstance(e, Fresh):
        return ATM
    if isinstance(e, Unbind):
        t = infer_type(gamma, e.v, hints)
        assert isinstance(t, TBnd)
        return TProd(ATM, t.t)
    if isinstance(e, Obs):
        expected = {"eq": 2, "lt": 2, "ord": 1, "card": 0}[e.op]
        assert len(e.args) == expected
        for a in e.args:
            assert infer_type(gamma, a, hints) == ATM
        return NAT
    raise TypeError(e)

def check_stk(gamma: Dict[str, Ty], stk: Stk, t_in: Ty, hints: Optional[Dict[Fun, Ty]] = None) -> Ty:
    cur = t_in
    for fr in reversed(stk):
        g2 = dict(gamma)
        g2[fr.xname] = cur
        cur = infer_type(g2, fr.body, hints)
    return cur

# ---------------------------------------------------------------------------
# Distinguished values v and v'_d (Example 5.11 / exa:conjecture)
# ---------------------------------------------------------------------------

V = Fun("f", "x", App(Var("f"), Var("x")))

def v_prime(d: str) -> Fun:
    return Fun(
        "f",
        "x",
        Let(
            "z",
            Obs("ord", (Atom(d),)),
            MatchNat(Var("z"), "z0", UnitVal(), "y", App(V, UnitVal())),
        ),
    )

def is_v(e: Expr) -> bool:
    return isinstance(e, Fun) and alpha_eq(e, V)

def match_v_prime(e: Expr) -> Optional[str]:
    if not isinstance(e, Fun):
        return None
    if not isinstance(e.body, Let):
        return None
    if not isinstance(e.body.e1, Obs):
        return None
    if e.body.e1.op != "ord" or len(e.body.e1.args) != 1:
        return None
    arg = e.body.e1.args[0]
    if not isinstance(arg, Atom):
        return None
    if alpha_eq(e, v_prime(arg.name)):
        return arg.name
    return None

# ---------------------------------------------------------------------------
# Observations (fig:exaoa) and transition relation (fig:trar)
# ---------------------------------------------------------------------------

State = Tuple[str, ...]

def eval_obs(op: str, s: State, args: Tuple[str, ...]) -> int:
    for a in args:
        assert a in s, f"atom {a} not in state {s}"
    if op == "eq":
        assert len(args) == 2
        return 0 if args[0] == args[1] else 1
    if op == "lt":
        assert len(args) == 2
        return 0 if s.index(args[0]) < s.index(args[1]) else 1
    if op == "ord":
        assert len(args) == 1
        return s.index(args[0])
    if op == "card":
        assert len(args) == 0
        return len(s)
    raise AssertionError(f"unknown obs {op}")

@dataclass(frozen=True)
class Config:
    s: State
    stk: Stk
    e: Expr

def step(cfg: Config, fresh_counter: int) -> Tuple[Optional[Config], int, Optional[int]]:
    """Return (next_config_or_None_if_terminal, new_fresh_counter, rule_id)."""
    s, stk, e = cfg.s, cfg.stk, cfg.e
    assert len(set(s)) == len(s)
    assert (atoms(e) | atoms_stk(stk)).issubset(set(s))
    if is_val(e):
        if not stk:
            return None, fresh_counter, None  # terminal
        fr = stk[-1]
        return Config(s, stk[:-1], subst(fr.body, {fr.xname: e})), fresh_counter, 1
    if isinstance(e, Let):
        return Config(s, stk + (Frame(e.xname, e.e2),), e.e1), fresh_counter, 2
    if isinstance(e, MatchNat):
        assert isinstance(e.v, Con)
        if e.v.ctor == "Zero":
            return Config(s, stk, subst(e.ez, {e.z0: e.v.v})), fresh_counter, 3
        assert e.v.ctor == "Succ"
        return Config(s, stk, subst(e.es, {e.y: e.v.v})), fresh_counter, 3
    if isinstance(e, Fst):
        assert isinstance(e.v, Pair)
        return Config(s, stk, e.v.v1), fresh_counter, 4
    if isinstance(e, Snd):
        assert isinstance(e.v, Pair)
        return Config(s, stk, e.v.v2), fresh_counter, 5
    if isinstance(e, App):
        assert isinstance(e.v1, Fun)
        return Config(s, stk, subst(e.v1.body, {e.v1.fname: e.v1, e.v1.xname: e.v2})), fresh_counter, 6
    if isinstance(e, Fresh):
        while f"f{fresh_counter}" in s:
            fresh_counter += 1
        na = f"f{fresh_counter}"
        return Config(s + (na,), stk, Atom(na)), fresh_counter + 1, 7
    if isinstance(e, Unbind):
        assert isinstance(e.v, Bind) and isinstance(e.v.v1, Atom)
        while f"f{fresh_counter}" in s:
            fresh_counter += 1
        na = f"f{fresh_counter}"
        return Config(s + (na,), stk, Pair(Atom(na), rename_atom(e.v.v2, e.v.v1.name, na))), fresh_counter + 1, 8
    if isinstance(e, Obs):
        arg_names = tuple(a.name for a in e.args)  # type: ignore[union-attr]
        assert all(isinstance(a, Atom) for a in e.args)
        m = eval_obs(e.op, s, arg_names)
        return Config(s, stk, rep_nat(m)), fresh_counter, 9
    raise AssertionError(f"stuck config {cfg}")

def run(cfg: Config, max_steps: int = 200) -> Tuple[str, int, Config]:
    """Return ('term'|'loop'|'limit', steps, final_config)."""
    seen: Dict[Config, int] = {}
    fc = 0
    cur = cfg
    for t in range(max_steps):
        if cur in seen:
            return "loop", t - seen[cur], cur
        seen[cur] = t
        nxt, fc, _ = step(cur, fc)
        if nxt is None:
            return "term", t, cur
        cur = nxt
    return "limit", max_steps, cur

# ---------------------------------------------------------------------------
# Binder-indexed relation |>_{c0, B} (Section 3 of PROOF.md)
# ---------------------------------------------------------------------------

def rel_expr(c0: str, B: FrozenSet[str], e1: Expr, e2: Expr) -> bool:
    """Decides e1 |>_{c0, B} e2 (modulo alpha-equivalence of bound variables)."""
    # Distinguished value rule: v'_d |>_{c0, B} v when d in B or d != c0
    if is_v(e2):
        d = match_v_prime(e1)
        if d is not None and (d in B or d != c0):
            return True
    if type(e1) is not type(e2):
        return False
    if isinstance(e1, Var):
        return e1.name == e2.name
    if isinstance(e1, (UnitVal, Fresh)):
        return True
    if isinstance(e1, Atom):
        return e1.name == e2.name
    if isinstance(e1, (Pair, App)):
        return rel_expr(c0, B, e1.v1, e2.v1) and rel_expr(c0, B, e1.v2, e2.v2)
    if isinstance(e1, Con):
        return e1.ctor == e2.ctor and rel_expr(c0, B, e1.v, e2.v)
    if isinstance(e1, (Fst, Snd, Unbind)):
        return rel_expr(c0, B, e1.v, e2.v)
    if isinstance(e1, Obs):
        return e1.op == e2.op and len(e1.args) == len(e2.args) and all(
            rel_expr(c0, B, a, b) for a, b in zip(e1.args, e2.args)
        )
    if isinstance(e1, Bind):
        # Clause 1: <<d>>u |>_{c0, B} <<d>>u' if u |>_{c0, B u {d}} u'
        if isinstance(e1.v1, Atom) and isinstance(e2.v1, Atom) and e1.v1.name == e2.v1.name:
            if rel_expr(c0, B | {e1.v1.name}, e1.v2, e2.v2):
                return True
        # Clause 2: <<u1>>u2 |>_{c0, B} <<u1'>>u2' if u1 |>_{c0, B} u1' and u2 |>_{c0, B} u2'
        return rel_expr(c0, B, e1.v1, e2.v1) and rel_expr(c0, B, e1.v2, e2.v2)
    if isinstance(e1, Fun):
        if e1.fname == e1.xname or e2.fname == e2.xname:
            return False
        avoid = fv(e1.body) | fv(e2.body) | {e1.fname, e1.xname, e2.fname, e2.xname}
        cf = fresh_var(avoid, "cf")
        cx = fresh_var(avoid | {cf}, "cx")
        b1 = subst(e1.body, {e1.fname: Var(cf), e1.xname: Var(cx)})
        b2 = subst(e2.body, {e2.fname: Var(cf), e2.xname: Var(cx)})
        return rel_expr(c0, B, b1, b2)
    if isinstance(e1, Let):
        if not rel_expr(c0, B, e1.e1, e2.e1):
            return False
        avoid = fv(e1.e2) | fv(e2.e2) | {e1.xname, e2.xname}
        cx = fresh_var(avoid, "cx")
        return rel_expr(c0, B, rename_var(e1.e2, e1.xname, cx), rename_var(e2.e2, e2.xname, cx))
    if isinstance(e1, MatchNat):
        if not rel_expr(c0, B, e1.v, e2.v):
            return False
        avz = fv(e1.ez) | fv(e2.ez) | {e1.z0, e2.z0}
        cz = fresh_var(avz, "cz")
        avs = fv(e1.es) | fv(e2.es) | {e1.y, e2.y}
        cy = fresh_var(avs, "cy")
        return rel_expr(c0, B, rename_var(e1.ez, e1.z0, cz), rename_var(e2.ez, e2.z0, cz)) and rel_expr(
            c0, B, rename_var(e1.es, e1.y, cy), rename_var(e2.es, e2.y, cy)
        )
    raise TypeError(e1)

def rel_stk(c0: str, B: FrozenSet[str], s1: Stk, s2: Stk) -> bool:
    if len(s1) != len(s2):
        return False
    for f1, f2 in zip(s1, s2):
        avoid = fv(f1.body) | fv(f2.body) | {f1.xname, f2.xname}
        cx = fresh_var(avoid, "cx")
        if not rel_expr(c0, B, rename_var(f1.body, f1.xname, cx), rename_var(f2.body, f2.xname, cx)):
            return False
    return True

# ---------------------------------------------------------------------------
# Helpers for building adversarial FreshML contexts
# ---------------------------------------------------------------------------

def seq_let(x: str, e1: Expr, e2: Expr) -> Expr:
    return Let(x, e1, e2)

def let_unbind(a_var: str, x_var: str, target: Expr, body: Expr) -> Expr:
    # fig:unrfe: let <<a_var>>x_var = target in body
    return Let(
        "_u0", target,
        Let("_u1", Unbind(Var("_u0")),
            Let(a_var, Fst(Var("_u1")),
                Let(x_var, Snd(Var("_u1")), body))),
    )

def swap_atm_expr(c: Expr, d: Expr, z: Expr) -> Expr:
    # eq. (82): if eq z c then d else if eq z d then c else z
    return Let(
        "_sc", c,
        Let("_sd", d,
            Let("_sz", z,
                Let("_t1", Obs("eq", (Var("_sz"), Var("_sc"))),
                    MatchNat(Var("_t1"), "_z1", Var("_sd"), "_y1",
                             Let("_t2", Obs("eq", (Var("_sz"), Var("_sd"))),
                                 MatchNat(Var("_t2"), "_z2", Var("_sc"), "_y2", Var("_sz"))))))))

def make_hints(extra: Optional[Dict[Fun, Ty]] = None) -> Dict[Fun, Ty]:
    h: Dict[Fun, Ty] = {V: UNIT_TO_UNIT}
    if extra:
        h.update(extra)
    return h

# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def check_typing_and_eq21() -> None:
    vp_a = v_prime("a")
    vp_ap = v_prime("a'")
    hints = make_hints({vp_a: UNIT_TO_UNIT, vp_ap: UNIT_TO_UNIT})
    assert infer_type({}, V, hints) == UNIT_TO_UNIT
    assert infer_type({}, vp_a, hints) == UNIT_TO_UNIT
    assert infer_type({}, Bind(Atom("a"), V), hints) == TBnd(UNIT_TO_UNIT)
    assert infer_type({}, Bind(Atom("a"), vp_a), hints) == TBnd(UNIT_TO_UNIT)
    assert fv(V) == frozenset() and atoms(V) == frozenset()
    assert fv(vp_a) == frozenset() and atoms(vp_a) == frozenset({"a"})

    s_wit: State = ("a'", "a")
    stk_wit: Stk = (Frame("x", App(Var("x"), UnitVal())),)
    assert check_stk({}, stk_wit, UNIT_TO_UNIT, hints) == UNIT
    assert atoms_stk(stk_wit) == frozenset()

    # v{a'/a} = v diverges via 1-step self-loop after stack pop
    res_v, period_v, cfg_v = run(Config(s_wit, stk_wit, rename_atom(V, "a", "a'")))
    assert res_v == "loop" and period_v == 1 and cfg_v == Config(s_wit, (), App(V, UnitVal()))

    # v'{a'/a} = v'_{a'} terminates in exactly 6 steps at ()
    res_vp, steps_vp, cfg_vp = run(Config(s_wit, stk_wit, rename_atom(vp_a, "a", "a'")))
    assert res_vp == "term" and steps_vp == 6 and cfg_vp == Config(s_wit, (), UnitVal())
    print("EQ21_AND_TYPING_OK v=loop(1) vp=term(6)")

def check_lemma1_divergence() -> None:
    checked = 0
    for length in (1, 2, 3, 4):
        s: State = tuple(f"a{i}" for i in range(length))
        c0 = s[0]
        # Verify v u loops in 1 step
        for u in (UnitVal(), Atom(c0), V):
            st, period, end = run(Config(s, (), App(V, u)))
            assert st == "loop" and period == 1 and end == Config(s, (), App(V, u))
            checked += 1
        # Verify v'_d u takes exactly 5 deterministic steps to v () for every d in s \ {c0}
        for d in s[1:]:
            vp_d = v_prime(d)
            for u in (UnitVal(), Atom(c0)):
                cur = Config(s, (Frame("r", Var("r")),), App(vp_d, u))
                fc = 0
                rules = []
                for _ in range(5):
                    nxt, fc, rid = step(cur, fc)
                    assert nxt is not None and rid is not None
                    rules.append(rid)
                    cur = nxt
                assert rules == [6, 2, 9, 1, 3], rules
                assert cur == Config(s, (Frame("r", Var("r")),), App(V, UnitVal()))
                nxt, fc, rid = step(cur, fc)
                assert nxt == cur and rid == 6
                checked += 1
        # Contrast: at d = c0, v'_{c0} u terminates in 5 steps (under empty stack)
        st0, steps0, end0 = run(Config(s, (), App(v_prime(c0), UnitVal())))
        assert st0 == "term" and steps0 == 5 and end0 == Config(s, (), UnitVal())
        checked += 1
    print(f"LEMMA1_DIVERGENCE_OK cases={checked}")

def check_lemma2_and_lemma3() -> None:
    vp_a = v_prime("a")
    vp_b = v_prime("b")
    vp_c = v_prime("c")
    vp_a_alpha = Fun(
        "g", "w",
        Let("q", Obs("ord", (Atom("a"),)),
            MatchNat(Var("q"), "u0", UnitVal(), "u1", App(Fun("h", "t", App(Var("h"), Var("t"))), UnitVal()))),
    )
    assert alpha_eq(vp_a, vp_a_alpha)
    assert match_v_prime(vp_a_alpha) == "a"

    # Negative check: v'_a is NOT related to v at c0="a", B={}
    assert not rel_expr("a", frozenset(), vp_a, V)
    # Positive check: v'_a IS related to v at c0="a", B={"a"}, and at c0="b", B={}
    assert rel_expr("a", frozenset({"a"}), vp_a, V)
    assert rel_expr("b", frozenset(), vp_a, V)
    # Nested binders
    nested_terms = [
        (Bind(Atom("a"), vp_a), Bind(Atom("a"), V), True),
        (Bind(Atom("a"), Bind(Atom("a"), vp_a)), Bind(Atom("a"), Bind(Atom("a"), V)), True),
        (Bind(Atom("a"), Bind(Atom("b"), vp_a)), Bind(Atom("a"), Bind(Atom("b"), V)), True),
        (Bind(Atom("b"), Bind(Atom("a"), vp_a)), Bind(Atom("b"), Bind(Atom("a"), V)), True),
        (Bind(Atom("b"), vp_a), Bind(Atom("b"), V), False),  # c0="a", a not bound!
        (Bind(Var("x"), vp_a), Bind(Var("x"), V), False),    # non-atom binder cannot shield "a"
        (Bind(Var("x"), vp_b), Bind(Var("x"), V), True),     # b != c0 always allowed
        (Bind(Atom("a"), Pair(vp_a_alpha, vp_b)), Bind(Atom("a"), Pair(V, V)), True),
        (Bind(Atom("a"), Fun("f", "x", Bind(Var("x"), vp_a))), Bind(Atom("a"), Fun("f", "x", Bind(Var("x"), V))), True),
        (Bind(Atom("a"), Fun("f", "x", App(vp_a, Var("x")))), Bind(Atom("a"), Fun("f", "x", App(V, Var("x")))), True),
        (Pair(vp_a, vp_b), Pair(V, V), False),
    ]
    for t1, t2, expected in nested_terms:
        assert rel_expr("a", frozenset(), t1, t2) is expected, (t1, t2, expected)

    # Lemma 2(1): reflexivity
    samples = [V, vp_a, vp_b, Bind(Atom("a"), vp_a), Bind(Var("x"), Pair(vp_b, Atom("c"))), Obs("ord", (Atom("a"),))]
    for t in samples:
        assert rel_expr("a", frozenset(), t, t)
        assert rel_expr("a", frozenset({"a"}), t, t)

    # Lemma 2(2): monotonicity
    for c0 in ("a", "b"):
        for t1, t2, _ in nested_terms:
            if rel_expr(c0, frozenset(), t1, t2):
                assert rel_expr(c0, frozenset({"a"}), t1, t2)
                assert rel_expr(c0, frozenset({"a", "b"}), t1, t2)

    # Lemma 2(3): closed-value substitution
    closed_pairs = [
        (vp_b, V),
        (Bind(Atom("a"), vp_a), Bind(Atom("a"), V)),
        (Bind(Atom("a"), Bind(Atom("b"), vp_a)), Bind(Atom("a"), Bind(Atom("b"), V))),
        (UnitVal(), UnitVal()),
        (Atom("a"), Atom("a")),
    ]
    host_pairs = [
        (Bind(Var("y"), Pair(Var("y"), vp_a)), Bind(Var("y"), Pair(Var("y"), V)), frozenset({"a"})),
        (Let("y", UnitVal(), Var("y")), Let("y", UnitVal(), Var("y")), frozenset()),
        (Fun("g", "z", App(Var("y"), Var("z"))), Fun("g", "z", App(Var("y"), Var("z"))), frozenset()),
        (Bind(Atom("a"), Var("y")), Bind(Atom("a"), Var("y")), frozenset()),
        (Bind(Var("y"), Var("y")), Bind(Var("y"), Var("y")), frozenset()),
        (MatchNat(Var("m"), "z0", Var("y"), "k", Pair(Var("y"), Var("k"))),
         MatchNat(Var("m"), "z0", Var("y"), "k", Pair(Var("y"), Var("k"))), frozenset()),
    ]
    sub_tests = 0
    for h1, h2, B in host_pairs:
        assert rel_expr("a", B, h1, h2)
        for w1, w2 in closed_pairs:
            assert rel_expr("a", frozenset(), w1, w2)
            assert rel_expr("a", B, subst(h1, {"y": w1}), subst(h2, {"y": w2}))
            sub_tests += 1

    # Lemma 2(4): non-capturing renaming to any fresh a' != c0
    ren_tests = 0
    ren_pairs = [
        (Bind(Atom("a"), vp_a), Bind(Atom("a"), V), frozenset()),
        (Bind(Atom("a"), Bind(Atom("a"), vp_a)), Bind(Atom("a"), Bind(Atom("a"), V)), frozenset()),
        (Bind(Atom("a"), Bind(Atom("b"), vp_a)), Bind(Atom("a"), Bind(Atom("b"), V)), frozenset()),
        (Bind(Atom("b"), Bind(Atom("a"), vp_a)), Bind(Atom("b"), Bind(Atom("a"), V)), frozenset()),
        (vp_a, V, frozenset({"a"})),
        (vp_b, V, frozenset()),
        (vp_c, V, frozenset()),
        (Bind(Atom("a"), Pair(vp_a, vp_b)), Bind(Atom("a"), Pair(V, V)), frozenset()),
    ]
    for t1, t2, B in ren_pairs:
        assert rel_expr("a", B, t1, t2)
        for c in ("a", "b", "c"):
            for ap in ("b", "c", "f0", "f1"):  # all != "a" = c0
                assert rel_expr("a", B - {c}, rename_atom(t1, c, ap), rename_atom(t2, c, ap))
                ren_tests += 1

    # Lemma 3: negative check on atom mismatch & binder mismatch
    assert not rel_expr("a", frozenset(), Atom("a"), Atom("b"))
    assert not rel_expr("a", frozenset(), Bind(Atom("a"), V), Bind(Atom("b"), V))
    assert not rel_expr("a", frozenset(), vp_a, UnitVal())
    print(f"LEMMA2_AND_LEMMA3_OK sub_tests={sub_tests} ren_tests={ren_tests}")

def simulate_pair(label: str, s: State, stk: Stk, e_vp: Expr, e_v: Expr, max_steps: int = 80) -> Tuple[str, int]:
    """Run lockstep simulation (Prop 4) between (s, stk, e_vp) and (s, stk, e_v)."""
    c0 = s[0]
    assert rel_stk(c0, frozenset(), stk, stk)
    assert rel_expr(c0, frozenset(), e_vp, e_v)
    cfg1 = Config(s, stk, e_vp)
    cfg2 = Config(s, stk, e_v)
    fc1 = fc2 = 0
    for t in range(max_steps):
        assert cfg1.s == cfg2.s and cfg1.s[0] == c0
        assert rel_stk(c0, frozenset(), cfg1.stk, cfg2.stk), f"{label} stk fail at {t}"
        assert rel_expr(c0, frozenset(), cfg1.e, cfg2.e), f"{label} expr fail at {t}: {cfg1.e} vs {cfg2.e}"
        # Special case: distinguished application v'_d w2 vs v w2' (both diverge!)
        if isinstance(cfg1.e, App) and isinstance(cfg2.e, App) and is_v(cfg2.e.v1):
            d = match_v_prime(cfg1.e.v1)
            if d is not None:
                assert d in cfg1.s and d != c0
                # Confirm cfg1 reaches v () in 5 steps and loops; cfg2 loops in 1 step
                st1, p1, _ = run(cfg1)
                st2, p2, _ = run(cfg2)
                assert st1 == "loop" and p1 == 1 and st2 == "loop" and p2 == 1
                return "both_diverge", t
        nxt1, fc1, r1 = step(cfg1, fc1)
        nxt2, fc2, r2 = step(cfg2, fc2)
        if nxt1 is None or nxt2 is None:
            assert nxt1 is None and nxt2 is None
            return "both_term", t
        assert r1 == r2, f"{label} rule mismatch {r1} vs {r2} at step {t}"
        cfg1, cfg2 = nxt1, nxt2
    raise AssertionError(f"{label} exceeded max_steps={max_steps}")

def check_adversarial_simulations() -> None:
    # 1. Direct unbind and call (s=[a] and s=[b, a])
    stk_unbind_call: Stk = (
        Frame("z", let_unbind("u", "g", Var("z"), App(Var("g"), UnitVal()))),
    )
    # 2. Unbind, inspect ord/lt/card of fresh atom, then call g ()
    stk_obs_call: Stk = (
        Frame("z", let_unbind("u", "g", Var("z"),
            Let("o", Obs("ord", (Var("u"),)),
                Let("c", Obs("card", ()),
                    MatchNat(Var("o"), "z0", UnitVal(), "k",
                        MatchNat(Var("c"), "z1", UnitVal(), "k2", App(Var("g"), UnitVal()))))))),
    )
    # 3. Unbind, rebind with fresh atom u, unbind AGAIN, call second g2 ()
    stk_rebind_unbind: Stk = (
        Frame("z", let_unbind("u", "g", Var("z"),
            let_unbind("u2", "g2", Bind(Var("u"), Var("g")),
                Let("lt", Obs("lt", (Var("u"), Var("u2"))),
                    MatchNat(Var("lt"), "z0", App(Var("g2"), UnitVal()), "k", UnitVal()))))),
    )
    # 4. Unbind, rebind with c0=a, unbind AGAIN, call g2 ()
    stk_rebind_c0_unbind: Stk = (
        Frame("z", let_unbind("u", "g", Var("z"),
            let_unbind("u2", "g2", Bind(Atom("a"), Var("g")),
                App(Var("g2"), UnitVal())))),
    )
    # 5. Double-bind outer a over inner a, unbind both, call g2 ()
    stk_double_unbind: Stk = (
        Frame("z", let_unbind("u1", "b1", Var("z"),
            let_unbind("u2", "g2", Var("b1"), App(Var("g2"), UnitVal())))),
    )
    # 6. Swap atom-binding tag (swap a u on <<a>>v'), then unbind and call
    stk_swap_rebind: Stk = (
        Frame("z", let_unbind("u", "g", Var("z"),
            Let("sw", swap_atm_expr(Atom("a"), Var("u"), Var("u")),
                let_unbind("u2", "g2", Bind(Var("sw"), Var("g")),
                    Let("eq", Obs("eq", (Var("u2"), Atom("a"))),
                        MatchNat(Var("eq"), "z0", UnitVal(), "k", App(Var("g2"), UnitVal()))))))),
    )
    # 7. Unbind, branch on ord u == 0 (never taken, returns () otherwise!)
    stk_ord_branch: Stk = (
        Frame("z", let_unbind("u", "g", Var("z"),
            Let("o", Obs("ord", (Var("u"),)),
                MatchNat(Var("o"), "z0", App(Var("g"), UnitVal()), "k", UnitVal())))),
    )
    # 8. Wrap g in a closure, allocate a fresh atom, then unbind <<f>>closure and invoke
    stk_closure_fresh: Stk = (
        Frame("z", let_unbind("u", "g", Var("z"),
            Let("fn", Fun("f", "w", App(Var("g"), Var("w"))),
                Let("r", Fresh(),
                    let_unbind("u2", "fn2", Bind(Var("r"), Var("fn")),
                        App(Var("fn2"), UnitVal())))))),
    )

    vp_a = v_prime("a")
    tests = [
        ("s=[a] unbind_call", ("a",), stk_unbind_call, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
        ("s=[b,a] unbind_call", ("b", "a"), stk_unbind_call, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
        ("s=[a] obs_call", ("a",), stk_obs_call, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
        ("s=[b,a] obs_call", ("b", "a"), stk_obs_call, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
        ("s=[a] rebind_unbind", ("a",), stk_rebind_unbind, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
        ("s=[a] rebind_c0_unbind", ("a",), stk_rebind_c0_unbind, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
        ("s=[a] double_aa", ("a",), stk_double_unbind, Bind(Atom("a"), Bind(Atom("a"), vp_a)), Bind(Atom("a"), Bind(Atom("a"), V)), "both_diverge"),
        ("s=[a,b] double_ab", ("a", "b"), stk_double_unbind, Bind(Atom("a"), Bind(Atom("b"), vp_a)), Bind(Atom("a"), Bind(Atom("b"), V)), "both_diverge"),
        ("s=[a,b] double_ba", ("a", "b"), stk_double_unbind, Bind(Atom("b"), Bind(Atom("a"), vp_a)), Bind(Atom("b"), Bind(Atom("a"), V)), "both_diverge"),
        ("s=[a] swap_rebind", ("a",), stk_swap_rebind, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
        ("s=[a] ord_branch_term", ("a",), stk_ord_branch, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_term"),
        ("s=[a] closure_fresh", ("a",), stk_closure_fresh, Bind(Atom("a"), vp_a), Bind(Atom("a"), V), "both_diverge"),
    ]
    for label, s, stk, e1, e2, expected in tests:
        outcome, steps = simulate_pair(label, s, stk, e1, e2)
        assert outcome == expected, (label, outcome, expected)
    print(f"ADVERSARIAL_SIM_OK cases={len(tests)}")

def main() -> None:
    check_typing_and_eq21()
    check_lemma1_divergence()
    check_lemma2_and_lemma3()
    check_adversarial_simulations()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
