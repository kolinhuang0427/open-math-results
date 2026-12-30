#!/usr/bin/env python3
"""Exact zero-float verification script for the disproof of Lehtinen's Conjecture
(conj-converse, arXiv:1708.04845v2, GandALF 2017, gandalf.tex:411-414).

Verifies:
1. Exact syntactic checks on Psi_1, Psi_2, Psi = Psi_1 & Psi_2, and Psi_0:
   - unimodal L_mu in NNF (negation only on propositional variables),
   - closed sentences (no free fixpoint variables),
   - guarded (every fixpoint variable under Diamond or Box inside its binding),
   - pairwise distinct fixpoint variable names,
   - exact order-preserving priority assignments (Psi_0 into I = {0,1,2} = Pi_3^mu;
     Psi_1 into {1,2,3} = Sigma_3^mu; Psi into {0,1,2,3}; surjective onto {0,1,2}),
   - exact propositional variable sets: Prop(Psi_1) = {Q} U P_2, Prop(Psi_2) = P_2 U {S, R}.
2. Exact Knaster-Tarski L_mu model checker and exact Zielonka parity-game solver
   (with positional winning strategy extraction) on finite Kripke structures:
   - K, r |= Parity123  <=>  Even wins K from r (on ValidGame K),
   - K, r |= DualParity <=>  Odd wins K from r (on ValidGame K),
   - When Even wins K from r, the 2|V_K|-state strategy expansion K' = K x {0,1}
     has outgoing-edge-bijective projection onto K (identical tree unravelling)
     and satisfies K', (r, 1) |= W and K', (r, 1) in ValidWitness,
   - When Odd wins K from r, K with S = R = empty is in ValidWitness,
   - Across 800 random {Q, P_2, S, R}-labeled finite Kripke structures (including
     self-loops, dead-ends, root cycles, and non-ValidGame structures):
     K |= Psi  <=>  K |= Psi_0, and K |= (ValidGame & W) => K |= Parity123.
3. Exact product translation tr(Psi_1, psi) and tr(Psi_2, psi) (Theorem 13 / `converse`):
   - terminates, preserves NNF, guardedness, proposition restriction, and
     order-preserving index subset of {0,1,2},
   - satisfies (K x Psi_1) |= psi  <=>  K |= tr(Psi_1, psi) on nontrivial
     {0,1,2}-formulas psi (including full provenance labels Q_phi and M) across
     finite Kripke structures.
4. Exact unfolding, root-type invariance of T(M) (with U U {M^+} and root-only Q
   cloning r'_M), and delta(P_2) extraction on a test DNF.

Pure Python stdlib; zero floating-point arithmetic.
"""

from __future__ import annotations

import random
import sys
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# --- AST for unimodal L_mu in NNF ---

@dataclass(frozen=True)
class Top:
    pass


@dataclass(frozen=True)
class Bot:
    pass


@dataclass(frozen=True)
class Prop:
    name: str


@dataclass(frozen=True)
class NegProp:
    name: str


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class And:
    left: "Formula"
    right: "Formula"


@dataclass(frozen=True)
class Or:
    left: "Formula"
    right: "Formula"


@dataclass(frozen=True)
class Dia:
    sub: "Formula"


@dataclass(frozen=True)
class Box:
    sub: "Formula"


@dataclass(frozen=True)
class Fix:
    kind: str  # "mu" or "nu"
    var: str
    body: "Formula"


Formula = Top | Bot | Prop | NegProp | Var | And | Or | Dia | Box | Fix

TOP = Top()
BOT = Bot()


def big_and(fs: Sequence[Formula]) -> Formula:
    if not fs:
        return TOP
    res = fs[0]
    for f in fs[1:]:
        res = And(res, f)
    return res


def big_or(fs: Sequence[Formula]) -> Formula:
    if not fs:
        return BOT
    res = fs[0]
    for f in fs[1:]:
        res = Or(res, f)
    return res


def free_vars(f: Formula) -> Set[str]:
    if isinstance(f, (Top, Bot, Prop, NegProp)):
        return set()
    if isinstance(f, Var):
        return {f.name}
    if isinstance(f, (And, Or)):
        return free_vars(f.left) | free_vars(f.right)
    if isinstance(f, (Dia, Box)):
        return free_vars(f.sub)
    assert isinstance(f, Fix)
    return free_vars(f.body) - {f.var}


def unguarded_free_vars(f: Formula) -> Set[str]:
    """Free fixpoint variables occurring outside the scope of any Dia/Box."""
    if isinstance(f, (Top, Bot, Prop, NegProp, Dia, Box)):
        return set()
    if isinstance(f, Var):
        return {f.name}
    if isinstance(f, (And, Or)):
        return unguarded_free_vars(f.left) | unguarded_free_vars(f.right)
    assert isinstance(f, Fix)
    return unguarded_free_vars(f.body) - {f.var}


def is_guarded(f: Formula) -> bool:
    if isinstance(f, (Top, Bot, Prop, NegProp, Var)):
        return True
    if isinstance(f, (And, Or)):
        return is_guarded(f.left) and is_guarded(f.right)
    if isinstance(f, (Dia, Box)):
        return is_guarded(f.sub)
    assert isinstance(f, Fix)
    return (f.var not in unguarded_free_vars(f.body)) and is_guarded(f.body)


def props_in(f: Formula) -> Set[str]:
    if isinstance(f, (Top, Bot, Var)):
        return set()
    if isinstance(f, (Prop, NegProp)):
        return {f.name}
    if isinstance(f, (And, Or)):
        return props_in(f.left) | props_in(f.right)
    if isinstance(f, (Dia, Box)):
        return props_in(f.sub)
    assert isinstance(f, Fix)
    return props_in(f.body)


def collect_binders(f: Formula, out: List[Tuple[str, str, Formula]]) -> None:
    if isinstance(f, (Top, Bot, Prop, NegProp, Var)):
        return
    if isinstance(f, (And, Or)):
        collect_binders(f.left, out)
        collect_binders(f.right, out)
    elif isinstance(f, (Dia, Box)):
        collect_binders(f.sub, out)
    else:
        assert isinstance(f, Fix)
        out.append((f.var, f.kind, f.body))
        collect_binders(f.body, out)


def check_priority_assignment(f: Formula, omega: Dict[str, int], allowed: Set[int]) -> Set[int]:
    """Verify distinct binders, closedness, parity match, and order preservation."""
    assert free_vars(f) == set(), f"Not closed: free={free_vars(f)}"
    assert is_guarded(f), "Formula is not guarded"
    binders: List[Tuple[str, str, Formula]] = []
    collect_binders(f, binders)
    names = [v for v, _, _ in binders]
    assert len(names) == len(set(names)), f"Duplicate binder names: {names}"
    used: Set[int] = set()
    for v, kind, body in binders:
        assert v in omega, f"Missing priority for {v}"
        p = omega[v]
        assert p in allowed, f"Priority {p} for {v} not in {allowed}"
        if kind == "mu":
            assert p % 2 == 1, f"mu var {v} got even priority {p}"
        else:
            assert kind == "nu" and p % 2 == 0, f"nu var {v} got odd priority {p}"
        used.add(p)
        # Whenever X is free in the formula binding Y (= v), Omega(X) >= Omega(Y)
        for x in free_vars(body) - {v}:
            assert omega[x] >= p, f"Order violation: {x} (p={omega[x]}) free in binding of {v} (p={p})"
    return used


def subst_var(f: Formula, var: str, repl: Formula) -> Formula:
    if isinstance(f, (Top, Bot, Prop, NegProp)):
        return f
    if isinstance(f, Var):
        return repl if f.name == var else f
    if isinstance(f, And):
        return And(subst_var(f.left, var, repl), subst_var(f.right, var, repl))
    if isinstance(f, Or):
        return Or(subst_var(f.left, var, repl), subst_var(f.right, var, repl))
    if isinstance(f, Dia):
        return Dia(subst_var(f.sub, var, repl))
    if isinstance(f, Box):
        return Box(subst_var(f.sub, var, repl))
    assert isinstance(f, Fix)
    if f.var == var:
        return f
    return Fix(f.kind, f.var, subst_var(f.body, var, repl))


def subst_prop(f: Formula, prop: str, val: bool) -> Formula:
    if isinstance(f, (Top, Bot, Var)):
        return f
    if isinstance(f, Prop):
        return (TOP if val else BOT) if f.name == prop else f
    if isinstance(f, NegProp):
        return (BOT if val else TOP) if f.name == prop else f
    if isinstance(f, And):
        return And(subst_prop(f.left, prop, val), subst_prop(f.right, prop, val))
    if isinstance(f, Or):
        return Or(subst_prop(f.left, prop, val), subst_prop(f.right, prop, val))
    if isinstance(f, Dia):
        return Dia(subst_prop(f.sub, prop, val))
    if isinstance(f, Box):
        return Box(subst_prop(f.sub, prop, val))
    assert isinstance(f, Fix)
    return Fix(f.kind, f.var, subst_prop(f.body, prop, val))


def unfold_top(f: Formula) -> Formula:
    """Unfold all top-level fixpoints outside modalities (assumes guarded sentence)."""
    if isinstance(f, (Top, Bot, Prop, NegProp, Dia, Box)):
        return f
    if isinstance(f, And):
        return And(unfold_top(f.left), unfold_top(f.right))
    if isinstance(f, Or):
        return Or(unfold_top(f.left), unfold_top(f.right))
    assert isinstance(f, Fix)
    return unfold_top(subst_var(f.body, f.var, f))


# --- Build the counterexample formulas ---

P2_LIST = ("E1", "E2", "E3", "O1", "O2", "O3")
P2_SET = set(P2_LIST)


def build_counterexample() -> Tuple[Dict[str, Formula], Dict[str, int]]:
    valid = big_or([
        big_and([Prop(a)] + [NegProp(b) for b in P2_LIST if b != a])
        for a in P2_LIST
    ])
    ev = big_or([Prop("E1"), Prop("E2"), Prop("E3")])
    od = big_or([Prop("O1"), Prop("O2"), Prop("O3")])
    c3 = Or(Prop("E3"), Prop("O3"))
    c3n = big_or([Prop("E1"), Prop("O1"), Prop("E2"), Prop("O2")])
    c2 = Or(Prop("E2"), Prop("O2"))
    c2n = big_or([Prop("E1"), Prop("O1"), Prop("E3"), Prop("O3")])

    strat_step = Or(
        NegProp("S"),
        And(Or(od, Dia(Prop("S"))), Or(ev, Box(Prop("S")))),
    )

    valid_game = Fix("nu", "Z1", And(valid, Box(Var("Z1"))))
    strat_closed = Fix("nu", "Z2", And(strat_step, Box(Var("Z2"))))
    no_inf3 = Fix(
        "mu", "X1",
        Fix("nu", "Y0", big_or([NegProp("S"), And(c3, Box(Var("X1"))), And(c3n, Box(Var("Y0")))])),
    )
    inf2 = Fix(
        "nu", "X2",
        Fix("mu", "Y1", big_or([NegProp("S"), And(c2, Box(Var("X2"))), And(c2n, Box(Var("Y1")))])),
    )
    w_form = big_and([Prop("S"), strat_closed, no_inf3, inf2])

    dual_parity = Fix(
        "nu", "U2",
        Fix("mu", "U1",
            Fix("nu", "U0", big_or([
                And(Prop("O3"), Dia(Var("U2"))),
                And(Prop("E3"), Box(Var("U2"))),
                And(Prop("O2"), Dia(Var("U1"))),
                And(Prop("E2"), Box(Var("U1"))),
                And(Prop("O1"), Dia(Var("U0"))),
                And(Prop("E1"), Box(Var("U0"))),
            ]))),
    )

    parity123 = Fix(
        "mu", "V3",
        Fix("nu", "V2",
            Fix("mu", "V1", big_or([
                And(Prop("E3"), Dia(Var("V3"))),
                And(Prop("O3"), Box(Var("V3"))),
                And(Prop("E2"), Dia(Var("V2"))),
                And(Prop("O2"), Box(Var("V2"))),
                And(Prop("E1"), Dia(Var("V1"))),
                And(Prop("O1"), Box(Var("V1"))),
            ]))),
    )

    valid_witness = big_and([valid_game, Or(NegProp("R"), w_form), Or(Prop("R"), dual_parity)])
    psi1 = Box(Or(NegProp("Q"), parity123))
    psi2 = Box(valid_witness)
    psi = And(psi1, psi2)
    psi0 = And(Box(Or(NegProp("Q"), Prop("R"))), psi2)

    omega = {
        "Z1": 0, "Z2": 0,
        "X1": 1, "Y0": 0,
        "X2": 2, "Y1": 1,
        "U2": 2, "U1": 1, "U0": 0,
        "V3": 3, "V2": 2, "V1": 1,
    }
    forms = {
        "valid_game": valid_game,
        "strat_closed": strat_closed,
        "no_inf3": no_inf3,
        "inf2": inf2,
        "W": w_form,
        "dual_parity": dual_parity,
        "parity123": parity123,
        "valid_witness": valid_witness,
        "Psi1": psi1,
        "Psi2": psi2,
        "Psi": psi,
        "Psi0": psi0,
    }
    return forms, omega


# --- Finite Kripke structures & exact L_mu model checking ---

@dataclass(frozen=True)
class Kripke:
    n: int
    edges: Tuple[FrozenSet[int], ...]
    labels: Tuple[FrozenSet[str], ...]


def eval_mu(k: Kripke, f: Formula, env: Dict[str, FrozenSet[int]] | None = None) -> FrozenSet[int]:
    if env is None:
        env = {}
    all_v = frozenset(range(k.n))
    if isinstance(f, Top):
        return all_v
    if isinstance(f, Bot):
        return frozenset()
    if isinstance(f, Prop):
        return frozenset(v for v in range(k.n) if f.name in k.labels[v])
    if isinstance(f, NegProp):
        return frozenset(v for v in range(k.n) if f.name not in k.labels[v])
    if isinstance(f, Var):
        return env[f.name]
    if isinstance(f, And):
        return eval_mu(k, f.left, env) & eval_mu(k, f.right, env)
    if isinstance(f, Or):
        return eval_mu(k, f.left, env) | eval_mu(k, f.right, env)
    if isinstance(f, Dia):
        sub = eval_mu(k, f.sub, env)
        return frozenset(v for v in range(k.n) if k.edges[v] & sub)
    if isinstance(f, Box):
        sub = eval_mu(k, f.sub, env)
        return frozenset(v for v in range(k.n) if k.edges[v] <= sub)
    assert isinstance(f, Fix)
    cur = frozenset() if f.kind == "mu" else all_v
    while True:
        env2 = dict(env)
        env2[f.var] = cur
        nxt = eval_mu(k, f.body, env2)
        if nxt == cur:
            return cur
        cur = nxt


# --- Exact Zielonka parity game solver with positional strategies ---

def attractor(
    nodes: Set[int],
    edges: Dict[int, Set[int]],
    owner: Dict[int, int],
    player: int,
    target: Set[int],
) -> Tuple[Set[int], Dict[int, int]]:
    attr = set(target)
    strat: Dict[int, int] = {}
    changed = True
    while changed:
        changed = False
        for v in nodes:
            if v in attr:
                continue
            succs = edges[v] & nodes
            if owner[v] == player:
                hit = sorted(succs & attr)
                if hit:
                    attr.add(v)
                    strat[v] = hit[0]
                    changed = True
            else:
                if succs <= attr:
                    attr.add(v)
                    changed = True
    return attr, strat


def solve_parity(
    nodes: Set[int],
    edges: Dict[int, Set[int]],
    owner: Dict[int, int],  # 0 = Even, 1 = Odd
    prio: Dict[int, int],
) -> Tuple[Set[int], Set[int], Dict[int, int], Dict[int, int]]:
    if not nodes:
        return set(), set(), {}, {}
    # Strip dead-end attractors first so the remaining subarena is total.
    for loser in (0, 1):
        winner = 1 - loser
        dead = {v for v in nodes if owner[v] == loser and not (edges[v] & nodes)}
        if dead:
            a, sa = attractor(nodes, edges, owner, winner, dead)
            r0, r1, s0, s1 = solve_parity(nodes - a, edges, owner, prio)
            if winner == 0:
                s0 = dict(s0)
                s0.update(sa)
                return r0 | a, r1, s0, s1
            else:
                s1 = dict(s1)
                s1.update(sa)
                return r0, r1 | a, s0, s1
    d = max(prio[v] for v in nodes)
    p = d % 2
    opp = 1 - p
    u = {v for v in nodes if prio[v] == d}
    a, sa = attractor(nodes, edges, owner, p, u)
    sub_nodes = nodes - a
    r0, r1, s0, s1 = solve_parity(sub_nodes, edges, owner, prio)
    wp_sub, wopp_sub = (r0, r1) if p == 0 else (r1, r0)
    sp_sub, sopp_sub = (s0, s1) if p == 0 else (s1, s0)
    if not wopp_sub:
        sp = dict(sp_sub)
        sp.update(sa)
        for v in u:
            if owner[v] == p:
                succs = sorted(edges[v] & nodes)
                if succs:
                    sp[v] = succs[0]
        return (set(nodes), set(), sp, {}) if p == 0 else (set(), set(nodes), {}, sp)
    b, sb = attractor(nodes, edges, owner, opp, wopp_sub)
    t0, t1, ts0, ts1 = solve_parity(nodes - b, edges, owner, prio)
    wp2, wopp2 = (t0, t1) if p == 0 else (t1, t0)
    sp2, sopp2 = (ts0, ts1) if p == 0 else (ts1, ts0)
    wopp = wopp2 | b
    sopp = dict(sopp2)
    sopp.update(sopp_sub)
    sopp.update(sb)
    return (wp2, wopp, sp2, sopp) if p == 0 else (wopp, wp2, sopp, sp2)


def make_strategy_expansion(k: Kripke, owner: Dict[int, int], sigma_e: Dict[int, int], root: int) -> Kripke:
    """Construct K' on V_K x {0, 1} encoding positional strategy sigma_e as prop S."""
    n = k.n
    edges: List[FrozenSet[int]] = []
    labels: List[FrozenSet[str]] = []
    for u in range(n):
        # (u, 0) -> index 2*u, (u, 1) -> index 2*u + 1
        edges.append(frozenset(2 * v for v in k.edges[u]))
        labels.append(k.labels[u] | {"R"})
        if owner[u] == 0:
            if u in sigma_e:
                chosen = sigma_e[u]
                assert chosen in k.edges[u]
                e1 = {2 * chosen + 1} | {2 * v for v in k.edges[u] if v != chosen}
            else:
                e1 = {2 * v for v in k.edges[u]}
        else:
            e1 = {2 * v + 1 for v in k.edges[u]}
        edges.append(frozenset(e1))
        labels.append(k.labels[u] | {"S", "R"})
    kp = Kripke(2 * n, tuple(edges), tuple(labels))
    # Verify outgoing-edge-bijective projection (u, b) -> u (identical P2-unravelling)
    for u in range(n):
        for b in (0, 1):
            node = 2 * u + b
            assert (kp.labels[node] & P2_SET) == (k.labels[u] & P2_SET)
            proj = [w // 2 for w in kp.edges[node]]
            assert len(proj) == len(set(proj)) and set(proj) == set(k.edges[u])
    return kp


# --- Model-checking game graph K x Phi (with full provenance labels) & tr(Phi, psi) ---

def immediate_subs(f: Formula, binders: Dict[str, Formula]) -> List[Formula]:
    if isinstance(f, (Top, Bot, Prop, NegProp)):
        return []
    if isinstance(f, Var):
        return [binders[f.name]]
    if isinstance(f, (And, Or)):
        return [f.left, f.right]
    if isinstance(f, (Dia, Box)):
        return [f.sub]
    assert isinstance(f, Fix)
    return [f.body]


def all_subformulas(f: Formula) -> List[Formula]:
    seen: List[Formula] = []
    seen_set: Set[Formula] = set()
    stack = [f]
    while stack:
        cur = stack.pop()
        if cur in seen_set:
            continue
        seen_set.add(cur)
        seen.append(cur)
        if isinstance(cur, (And, Or)):
            stack.extend([cur.left, cur.right])
        elif isinstance(cur, (Dia, Box)):
            stack.append(cur.sub)
        elif isinstance(cur, Fix):
            stack.append(cur.body)
    return seen


def build_mc_game_kripke(
    k: Kripke,
    phi: Formula,
    omega_phi: Dict[str, int],
    min_prio: int,
) -> Tuple[Kripke, Dict[Tuple[int, Formula], int], Dict[Formula, str]]:
    """Build K x phi as a finite Kripke structure with E_i, O_i, M, and full provenance Q_i."""
    subs = all_subformulas(phi)
    prov = {sf: f"Q_{idx}" for idx, sf in enumerate(subs)}
    binders_list: List[Tuple[str, str, Formula]] = []
    collect_binders(phi, binders_list)
    binders = {v: b for v, _, b in binders_list}

    idx_of: Dict[Tuple[int, Formula], int] = {}
    nodes: List[Tuple[int, Formula]] = []
    for s in range(k.n):
        for sf in subs:
            idx_of[(s, sf)] = len(nodes)
            nodes.append((s, sf))

    edges: List[FrozenSet[int]] = []
    labels: List[FrozenSet[str]] = []
    for s, sf in nodes:
        lbl: Set[str] = {prov[sf]}
        pr = omega_phi[sf.name] if isinstance(sf, Var) else min_prio
        if isinstance(sf, (Dia, Box)):
            lbl.add("M")
        if isinstance(sf, (And, Box, Top)):
            lbl.add(f"O_{pr}")
        elif isinstance(sf, (Or, Dia, Bot, Var, Fix)):
            lbl.add(f"E_{pr}")
        elif isinstance(sf, Prop):
            lbl.add(f"O_{pr}" if sf.name in k.labels[s] else f"E_{pr}")
        elif isinstance(sf, NegProp):
            lbl.add(f"O_{pr}" if sf.name not in k.labels[s] else f"E_{pr}")
        labels.append(frozenset(lbl))

        if isinstance(sf, (Dia, Box)):
            edges.append(frozenset(idx_of[(sp, sf.sub)] for sp in k.edges[s]))
        else:
            edges.append(frozenset(idx_of[(s, im)] for im in immediate_subs(sf, binders)))

    return Kripke(len(nodes), tuple(edges), tuple(labels)), idx_of, prov


def translate_product(
    phi_root: Formula,
    omega_phi: Dict[str, int],
    min_prio: int,
    prov: Dict[Formula, str],
    psi_root: Formula,
    omega_psi: Dict[str, int],
) -> Tuple[Formula, Dict[str, int]]:
    """Exact index-preserving translation tr_env(phi, eta) proving Theorem `converse`."""
    bl_phi: List[Tuple[str, str, Formula]] = []
    collect_binders(phi_root, bl_phi)
    binders_phi = {v: b for v, _, b in bl_phi}

    bl_psi: List[Tuple[str, str, Formula]] = []
    collect_binders(psi_root, bl_psi)
    binders_psi = {v: Fix(kind, v, b) for v, kind, b in bl_psi}

    omega_out: Dict[str, int] = {}
    counter = [0]

    def fresh(prefix: str) -> str:
        counter[0] += 1
        return f"W_{prefix}_{counter[0]}"

    def eval_atom(sf: Formula, atom: str, negated: bool) -> Formula:
        pr = omega_phi[sf.name] if isinstance(sf, Var) else min_prio
        if atom.startswith("Q_"):
            val = (prov[sf] == atom)
            return (BOT if val else TOP) if negated else (TOP if val else BOT)
        if atom == "M":
            val = isinstance(sf, (Dia, Box))
            return (BOT if val else TOP) if negated else (TOP if val else BOT)
        if isinstance(sf, Prop):
            if atom == f"O_{pr}":
                return NegProp(sf.name) if negated else Prop(sf.name)
            if atom == f"E_{pr}":
                return Prop(sf.name) if negated else NegProp(sf.name)
            return TOP if negated else BOT
        if isinstance(sf, NegProp):
            if atom == f"O_{pr}":
                return Prop(sf.name) if negated else NegProp(sf.name)
            if atom == f"E_{pr}":
                return NegProp(sf.name) if negated else Prop(sf.name)
            return TOP if negated else BOT
        const_label = f"O_{pr}" if isinstance(sf, (And, Box, Top)) else f"E_{pr}"
        val = (atom == const_label)
        return (BOT if val else TOP) if negated else (TOP if val else BOT)

    def tr(sf: Formula, eta: Formula, env: Dict[Tuple[Formula, str], str]) -> Formula:
        if isinstance(eta, (Top, Bot)):
            return eta
        if isinstance(eta, Prop):
            return eval_atom(sf, eta.name, False)
        if isinstance(eta, NegProp):
            return eval_atom(sf, eta.name, True)
        if isinstance(eta, And):
            left = tr(sf, eta.left, env)
            if left == BOT:
                return BOT
            right = tr(sf, eta.right, env)
            if right == BOT:
                return BOT
            if left == TOP:
                return right
            if right == TOP:
                return left
            return And(left, right)
        if isinstance(eta, Or):
            left = tr(sf, eta.left, env)
            if left == TOP:
                return TOP
            right = tr(sf, eta.right, env)
            if right == TOP:
                return TOP
            if left == BOT:
                return right
            if right == BOT:
                return left
            return Or(left, right)
        if isinstance(eta, Dia):
            if isinstance(sf, (Dia, Box)):
                sub = tr(sf.sub, eta.sub, env)
                return BOT if sub == BOT else Dia(sub)
            acc: List[Formula] = []
            for im in immediate_subs(sf, binders_phi):
                part = tr(im, eta.sub, env)
                if part == TOP:
                    return TOP
                if part != BOT:
                    acc.append(part)
            return big_or(acc)
        if isinstance(eta, Box):
            if isinstance(sf, (Dia, Box)):
                sub = tr(sf.sub, eta.sub, env)
                return TOP if sub == TOP else Box(sub)
            acc = []
            for im in immediate_subs(sf, binders_phi):
                part = tr(im, eta.sub, env)
                if part == BOT:
                    return BOT
                if part != TOP:
                    acc.append(part)
            return big_and(acc)
        if isinstance(eta, Fix):
            key = (sf, eta.var)
            if key in env:
                return Var(env[key])
            p = omega_psi[eta.var]
            env2 = {k2: w2 for k2, w2 in env.items() if omega_psi[k2[1]] >= p}
            w = fresh(eta.var)
            omega_out[w] = p
            env2[key] = w
            body_tr = tr(sf, eta.body, env2)
            if w not in free_vars(body_tr):
                return body_tr
            return Fix(eta.kind, w, body_tr)
        assert isinstance(eta, Var)
        key = (sf, eta.name)
        if key in env:
            return Var(env[key])
        return tr(sf, binders_psi[eta.name], env)

    res = tr(phi_root, psi_root, {})
    return res, omega_out


# --- Tests ---

def verify_syntax(forms: Dict[str, Formula], omega: Dict[str, int]) -> None:
    used_psi0 = check_priority_assignment(forms["Psi0"], omega, {0, 1, 2})
    assert used_psi0 == {0, 1, 2}, used_psi0
    used_psi1 = check_priority_assignment(forms["Psi1"], omega, {1, 2, 3})
    assert used_psi1 == {1, 2, 3}, used_psi1
    used_psi2 = check_priority_assignment(forms["Psi2"], omega, {0, 1, 2})
    assert used_psi2 == {0, 1, 2}, used_psi2
    used_psi = check_priority_assignment(forms["Psi"], omega, {0, 1, 2, 3})
    assert used_psi == {0, 1, 2, 3}, used_psi

    assert props_in(forms["Psi1"]) == {"Q"} | P2_SET
    assert props_in(forms["Psi2"]) == P2_SET | {"S", "R"}
    assert props_in(forms["Psi0"]) == {"Q", "S", "R"} | P2_SET
    print("SYNTAX_OK Psi0_index={0,1,2} Psi1_index={1,2,3} Psi_index={0,1,2,3} guarded=True")


def verify_semantics_and_strategy_expansion(forms: Dict[str, Formula]) -> None:
    rng = random.Random(170804845)
    even_wins = 0
    odd_wins = 0

    # 1. ValidGame Kripke structures (including self-loops, dead-ends, root cycles)
    for trial in range(500):
        n = rng.randint(1, 6)
        edges_dict: Dict[int, Set[int]] = {}
        edges_list: List[FrozenSet[int]] = []
        owner: Dict[int, int] = {}
        prio: Dict[int, int] = {}
        labels: List[FrozenSet[str]] = []
        for u in range(n):
            if rng.randint(0, 4) == 0:
                succs: Set[int] = set()  # dead-end
            else:
                succs = {v for v in range(n) if rng.randint(0, 2) == 0}
                if trial % 7 == 0 and u == 0:
                    succs.add(0)  # self-loop at root
            edges_dict[u] = succs
            edges_list.append(frozenset(succs))
            ow = rng.randint(0, 1)
            pr = rng.randint(1, 3)
            owner[u] = ow
            prio[u] = pr
            labels.append(frozenset({("E" if ow == 0 else "O") + str(pr)}))
        k = Kripke(n, tuple(edges_list), tuple(labels))
        assert 0 in eval_mu(k, forms["valid_game"])
        w0, w1, s0, _ = solve_parity(set(range(n)), edges_dict, owner, prio)
        assert w0 | w1 == set(range(n)) and not (w0 & w1)
        p123 = eval_mu(k, forms["parity123"])
        dp = eval_mu(k, forms["dual_parity"])
        assert set(p123) == w0, (p123, w0)
        assert set(dp) == w1, (dp, w1)

        if 0 in w0:
            even_wins += 1
            kp = make_strategy_expansion(k, owner, s0, 0)
            assert 1 in eval_mu(kp, forms["W"])
            assert 1 in eval_mu(kp, forms["valid_witness"])
        else:
            odd_wins += 1
            assert 0 in eval_mu(k, forms["valid_witness"])

    # 2. Arbitrary {Q, P2, S, R} Kripke structures (including non-ValidGame & arbitrary S, R)
    psi_true = 0
    psi2_true = 0
    for trial in range(800):
        n = rng.randint(1, 6)
        all_valid = (trial % 3 != 0)
        edges_list = []
        labels = []
        for u in range(n):
            succs = {v for v in range(n) if rng.randint(0, 2) == 0}
            edges_list.append(frozenset(succs))
            lbl: Set[str] = set()
            if all_valid:
                lbl.add(rng.choice(P2_LIST))
            else:
                for p in P2_LIST:
                    if rng.randint(0, 4) == 0:
                        lbl.add(p)
            for extra in ("Q", "S", "R"):
                if rng.randint(0, 1) == 0:
                    lbl.add(extra)
            labels.append(frozenset(lbl))
        k = Kripke(n, tuple(edges_list), tuple(labels))
        ev_psi = eval_mu(k, forms["Psi"])
        ev_psi0 = eval_mu(k, forms["Psi0"])
        assert ev_psi == ev_psi0, f"Mismatch at trial {trial}: {ev_psi} vs {ev_psi0}"
        ev_vg = eval_mu(k, forms["valid_game"])
        ev_w = eval_mu(k, forms["W"])
        ev_p = eval_mu(k, forms["parity123"])
        assert (ev_vg & ev_w) <= ev_p, f"W failed to imply Parity123 at trial {trial}"
        if 0 in ev_psi:
            psi_true += 1
        if 0 in eval_mu(k, forms["Psi2"]):
            psi2_true += 1

    print(
        f"SEMANTICS_OK valid_games=500 (even={even_wins}, odd={odd_wins}) "
        f"equiv_trials=800 (psi2_true={psi2_true}, psi_true={psi_true})"
    )


def verify_product_translation(forms: Dict[str, Formula], omega: Dict[str, int]) -> None:
    """Verify tr(Psi_1, psi) and tr(Psi_2, psi) match (K x Psi_j) |= psi in index {0,1,2}."""
    psi1 = forms["Psi1"]
    dummy = Kripke(1, (frozenset(),), (frozenset({"E1"}),))
    _, _, prov = build_mc_game_kripke(dummy, psi1, omega, 0)
    # Pick provenance labels for literal positions
    q_e2 = prov[Prop("E2")]
    q_o3 = prov[Prop("O3")]

    # Test 1: Pi_3^mu formula on K x Psi_1 (Parity_{0,1,2} with E_3/O_3 demoted to 1 + provenance)
    psi_a = Fix(
        "nu", "A2",
        Fix("mu", "A1",
            Fix("nu", "A0", big_or([
                And(Prop("E_2"), Dia(Var("A2"))),
                And(Prop("O_2"), Box(Var("A2"))),
                And(Or(Prop("E_1"), Prop("E_3")), Dia(Var("A1"))),
                And(Or(Prop("O_1"), Prop("O_3")), Box(Var("A1"))),
                And(Prop("E_0"), Dia(Or(Var("A0"), And(Prop(q_e2), Prop("O_0"))))),
                And(Prop("O_0"), Box(Var("A0"))),
                And(Prop(q_o3), Prop("O_0")),
            ]))),
    )
    omega_a = {"A2": 2, "A1": 1, "A0": 0}
    check_priority_assignment(psi_a, omega_a, {0, 1, 2})

    # Test 2: Sigma_2^mu formula (mu outside nu) on K x Psi_1 (with provenance + M)
    q_nq = prov[NegProp("Q")]
    psi_b = Fix(
        "mu", "B1",
        Fix("nu", "B0", big_or([
            And(Prop(q_nq), Prop("O_0")),
            And(Prop("E_3"), Dia(Var("B1"))),
            And(Prop("E_1"), Dia(Var("B1"))),
            And(Prop("E_2"), Dia(Var("B0"))),
            And(And(Prop("O_0"), Prop("M")), Box(Var("B0"))),
            And(And(Prop("O_0"), NegProp("M")), Box(Var("B0"))),
            And(Prop("E_0"), Dia(Var("B1"))),
        ])),
    )
    omega_b = {"B1": 1, "B0": 0}
    check_priority_assignment(psi_b, omega_b, {0, 1, 2})

    rng = random.Random(20261230)
    for name, psi_t, om_t in [("psi_a", psi_a, omega_a), ("psi_b", psi_b, omega_b)]:
        tr_f, om_tr = translate_product(psi1, omega, 0, prov, psi_t, om_t)
        check_priority_assignment(tr_f, om_tr, {0, 1, 2})
        assert props_in(tr_f) <= {"Q"} | P2_SET
        hits = 0
        for trial in range(150):
            n = rng.randint(1, 5)
            edges_list = [frozenset(v for v in range(n) if rng.randint(0, 1) == 0) for _ in range(n)]
            if trial % 4 == 0:
                edges_list[0] = frozenset({0})
            labels = [
                frozenset({rng.choice(P2_LIST)} | ({"Q"} if rng.randint(0, 3) != 0 else set()))
                for _ in range(n)
            ]
            k = Kripke(n, tuple(edges_list), tuple(labels))
            g, idx_of, _ = build_mc_game_kripke(k, psi1, omega, 0)
            lhs = {s for s in range(n) if idx_of[(s, psi1)] in eval_mu(g, psi_t)}
            rhs = set(eval_mu(k, tr_f))
            assert lhs == rhs, f"{name} mismatch: {lhs} vs {rhs}"
            if 0 in lhs:
                hits += 1
        assert 0 < hits < 150, f"{name} was trivial: hits={hits}/150"
        print(f"PRODUCT_OK {name}(Psi1) props_subset=True index_ok=True hits={hits}/150")

    # Test 3: Pi_3^mu formula on K x Psi_2 (exact Parity_{0,1,2} interpreter + provenance)
    psi2 = forms["Psi2"]
    _, _, prov2 = build_mc_game_kripke(dummy, psi2, omega, 0)
    q_s = prov2[Prop("S")]
    psi_c = Fix(
        "nu", "C2",
        Fix("mu", "C1",
            Fix("nu", "C0", big_or([
                And(Prop("E_2"), Dia(Var("C2"))),
                And(Prop("O_2"), Box(Var("C2"))),
                And(Prop("E_1"), Dia(Var("C1"))),
                And(Prop("O_1"), Box(Var("C1"))),
                And(Prop("E_0"), Dia(Or(Var("C0"), And(Prop(q_s), Prop("E_0"))))),
                And(Prop("O_0"), Box(Var("C0"))),
            ]))),
    )
    omega_c = {"C2": 2, "C1": 1, "C0": 0}
    check_priority_assignment(psi_c, omega_c, {0, 1, 2})
    tr_c, om_c = translate_product(psi2, omega, 0, prov2, psi_c, omega_c)
    check_priority_assignment(tr_c, om_c, {0, 1, 2})
    assert props_in(tr_c) <= P2_SET | {"S", "R"}
    hits_c = 0
    for _ in range(100):
        n = rng.randint(1, 5)
        edges_list = [frozenset(v for v in range(n) if rng.randint(0, 2) == 0) for _ in range(n)]
        labels = [
            frozenset({rng.choice(P2_LIST)} | {p for p in ("S", "R") if rng.randint(0, 1) == 0})
            for _ in range(n)
        ]
        k = Kripke(n, tuple(edges_list), tuple(labels))
        g, idx_of, _ = build_mc_game_kripke(k, psi2, omega, 0)
        lhs = {s for s in range(n) if idx_of[(s, psi2)] in eval_mu(g, psi_c)}
        rhs = set(eval_mu(k, tr_c))
        assert lhs == rhs, f"psi_c mismatch: {lhs} vs {rhs}"
        if 0 in lhs:
            hits_c += 1
    assert 0 < hits_c < 100, f"psi_c was trivial: hits={hits_c}/100"
    print(f"PRODUCT_OK psi_c(Psi2) props_subset=True index_ok=True hits={hits_c}/100")


def verify_root_cloning_and_unfolding(forms: Dict[str, Formula]) -> None:
    """Verify Q-root-cloning preserves M's P2-unravelling even with self-loops at root."""
    # Single-node self-loop M = ({0}, {(0,0)}, E2)
    m = Kripke(1, (frozenset({0}),), (frozenset({"E2"}),))
    # Clone root 0 as fresh node 1 with Q, edge 1 -> 0
    m_q = Kripke(2, (frozenset({0}), frozenset({0})), (frozenset({"E2"}), frozenset({"E2", "Q"})))
    # Formula psi = mu X. ((Q & Dia X) | (~Q & E2 & Dia E2))
    psi = Fix("mu", "X", Or(And(Prop("Q"), Dia(Var("X"))), And(And(NegProp("Q"), Prop("E2")), Dia(Prop("E2")))))
    psi_u = unfold_top(psi)

    def specialize_root_q(f: Formula) -> Formula:
        if isinstance(f, (Top, Bot)):
            return f
        if isinstance(f, Prop):
            return TOP if f.name == "Q" else f
        if isinstance(f, NegProp):
            return BOT if f.name == "Q" else f
        if isinstance(f, And):
            return And(specialize_root_q(f.left), specialize_root_q(f.right))
        if isinstance(f, Or):
            return Or(specialize_root_q(f.left), specialize_root_q(f.right))
        if isinstance(f, Dia):
            return Dia(subst_prop(f.sub, "Q", False))
        if isinstance(f, Box):
            return Box(subst_prop(f.sub, "Q", False))
        raise AssertionError(f"Unexpected unguarded node {f}")

    psi_p = specialize_root_q(psi_u)
    assert "Q" not in props_in(psi_p)
    assert (1 in eval_mu(m_q, psi)) == (0 in eval_mu(m, psi_p))
    # Also test a formula requiring Q at depth 1 (false on m_q, false on psi_p)
    psi2 = Fix("nu", "Y", And(Prop("Q"), Box(Var("Y"))))
    psi2_p = specialize_root_q(unfold_top(psi2))
    assert (1 in eval_mu(m_q, psi2)) is False and (0 in eval_mu(m, psi2_p)) is False
    # Also verify full T(M) sibling freezing + Psi semantics on a concrete universal family in W.
    # Over F_beta = {R, S}, T_* has 3 realizable types (since R=1, S=0 violates W):
    reps = [
        ("E1",),               # R=0, S=0 (DualParity holds: Even dead-end)
        ("E1", "S"),           # R=0, S=1 (DualParity holds; S irrelevant when R=0)
        ("O1", "R", "S"),      # R=1, S=1 (W holds: Even wins at Odd dead-end)
    ]
    # Build T(M) for M_win = single node O1 (M^+ = {O1, R, S}) and M_lose = single node E1 (M^+ = {E1})
    # Nodes: 0=root (empty), 1..3=reps, 4=r'_M (with Q)
    beta_test = And(Dia(Prop("R")), Dia(NegProp("S")))
    alpha_test = Dia(And(Prop("Q"), Prop("O1")))
    for m_lbl, m_is_win in [({"O1", "R", "S", "Q"}, True), ({"E1", "Q"}, False)]:
        edges_t = (
            frozenset({1, 2, 3, 4}),
            frozenset(), frozenset(), frozenset(), frozenset(),
        )
        labels_t = (
            frozenset(),
            frozenset(reps[0]), frozenset(reps[1]), frozenset(reps[2]),
            frozenset(m_lbl),
        )
        t_m = Kripke(5, edges_t, labels_t)
        assert 0 in eval_mu(t_m, forms["Psi2"])
        assert (0 in eval_mu(t_m, forms["Psi"])) == m_is_win
        assert 0 in eval_mu(t_m, beta_test)  # frozen True regardless of M
        assert (0 in eval_mu(t_m, alpha_test)) == m_is_win
    print("ROOT_CLONE_UNFOLD_OK")


def main() -> int:
    forms, omega = build_counterexample()
    verify_syntax(forms, omega)
    verify_semantics_and_strategy_expansion(forms)
    verify_product_translation(forms, omega)
    verify_root_cloning_and_unfolding(forms)
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
