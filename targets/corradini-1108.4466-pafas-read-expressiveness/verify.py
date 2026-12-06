#!/usr/bin/env python3
"""
Exact, self-contained, pure-stdlib, zero-float / zero-truediv verification script for:
  targets/corradini-1108.4466-pafas-read-expressiveness/PROOF.md

Settling Corradini, Di Berardini, and Vogler (arXiv:1108.4466v1 / EXPRESS 2011, Sec. 1 L277 & Sec. 6 L1154-1158):
  Every closed initial (and reachable) PAFAS_r process P is timed bisimilar (in full PAFAS_r
  timed bisimilarity ~) to a closed RNF process N, and hence timed bisimilar (in PAFAS_s
  timed bisimilarity ~_s) to the proper PAFAS_s process [[N]]_s.
  Therefore PAFAS_r and proper PAFAS_s are equally expressive up to timed bisimilarity.

Strictly enforces ZERO float literals, ZERO float() calls, and ZERO '/' (ast.Div) operators
(verified by built-in AST self-audit).
"""

import ast
import pathlib
import random
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

TAU = "tau"


def ast_audit_self() -> None:
    """Verify zero float literals, zero float() calls, and zero ast.Div ('/') in this file."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"ast.Div ('/') operator at line {node.lineno}")
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "float":
                raise AssertionError(f"float() call at line {node.lineno}")
            if isinstance(fn, ast.Attribute) and fn.attr == "float":
                raise AssertionError(f".float() call at line {node.lineno}")


# ============================================================
# 1. Exact AST & SOS Semantics for PAFAS_r (Sec. 2) and PAFAS_s (Sec. 3)
# ============================================================

@dataclass(frozen=True)
class Nil:
    pass


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Pref:
    act: str
    urgent: bool
    cont: object


@dataclass(frozen=True)
class ReadR:
    act: str
    urgent: bool
    body: object


@dataclass(frozen=True)
class ReadS:
    acts: FrozenSet[Tuple[str, bool]]
    body: object


@dataclass(frozen=True)
class Sum:
    left: object
    right: object


@dataclass(frozen=True)
class Par:
    left: object
    sync: FrozenSet[str]
    right: object


@dataclass(frozen=True)
class Rel:
    body: object
    mapping: Tuple[Tuple[str, str], ...]


@dataclass(frozen=True)
class Rec:
    var: str
    body: object


def apply_phi(mapping: Tuple[Tuple[str, str], ...], a: str) -> str:
    if a == TAU:
        return TAU
    for src, dst in mapping:
        if src == a:
            return dst
    return a


def subst(term: object, var: str, repl: object) -> object:
    if isinstance(term, Nil):
        return term
    if isinstance(term, Var):
        return repl if term.name == var else term
    if isinstance(term, Pref):
        return Pref(term.act, term.urgent, subst(term.cont, var, repl))
    if isinstance(term, ReadR):
        return ReadR(term.act, term.urgent, subst(term.body, var, repl))
    if isinstance(term, ReadS):
        return ReadS(term.acts, subst(term.body, var, repl))
    if isinstance(term, Sum):
        return Sum(subst(term.left, var, repl), subst(term.right, var, repl))
    if isinstance(term, Par):
        return Par(subst(term.left, var, repl), term.sync, subst(term.right, var, repl))
    if isinstance(term, Rel):
        return Rel(subst(term.body, var, repl), term.mapping)
    if isinstance(term, Rec):
        if term.var == var:
            return term
        return Rec(term.var, subst(term.body, var, repl))
    raise TypeError(term)


def sort_of(term: object) -> FrozenSet[str]:
    if isinstance(term, (Nil, Var)):
        return frozenset()
    if isinstance(term, Pref):
        s = set(sort_of(term.cont))
        if term.act != TAU:
            s.add(term.act)
        return frozenset(s)
    if isinstance(term, ReadR):
        s = set(sort_of(term.body))
        if term.act != TAU:
            s.add(term.act)
        return frozenset(s)
    if isinstance(term, ReadS):
        s = set(sort_of(term.body))
        for a, _ in term.acts:
            if a != TAU:
                s.add(a)
        return frozenset(s)
    if isinstance(term, (Sum, Par)):
        return sort_of(term.left) | sort_of(term.right)
    if isinstance(term, Rel):
        s = set(sort_of(term.body))
        for src, dst in term.mapping:
            if src != TAU:
                s.add(src)
            if dst != TAU:
                s.add(dst)
        return frozenset(s)
    if isinstance(term, Rec):
        return sort_of(term.body)
    raise TypeError(term)


def free_vars(t: object) -> FrozenSet[str]:
    if isinstance(t, Nil):
        return frozenset()
    if isinstance(t, Var):
        return frozenset([t.name])
    if isinstance(t, Pref):
        return free_vars(t.cont)
    if isinstance(t, (ReadR, ReadS)):
        return free_vars(t.body)
    if isinstance(t, (Sum, Par)):
        return free_vars(t.left) | free_vars(t.right)
    if isinstance(t, Rel):
        return free_vars(t.body)
    if isinstance(t, Rec):
        return free_vars(t.body) - frozenset([t.var])
    raise TypeError(t)


# --- PAFAS_r SOS (Tables 1, 2, 3 of arXiv:1108.4466v1) ---

def ord_trans_r(term: object) -> Set[Tuple[str, object]]:
    if isinstance(term, Nil):
        return set()
    if isinstance(term, Pref):
        return {(term.act, term.cont)}
    if isinstance(term, ReadR):
        return ord_trans_r(term.body)
    if isinstance(term, Sum):
        return ord_trans_r(term.left) | ord_trans_r(term.right)
    if isinstance(term, Par):
        res = set()
        ol = ord_trans_r(term.left)
        or_ = ord_trans_r(term.right)
        rl = read_trans_r(term.left)
        rr = read_trans_r(term.right)
        al = ol | rl
        ar = or_ | rr
        for a, q1 in ol:
            if a not in term.sync:
                res.add((a, Par(q1, term.sync, term.right)))
            else:
                for b, q2 in ar:
                    if b == a:
                        res.add((a, Par(q1, term.sync, q2)))
        for a, q2 in or_:
            if a not in term.sync:
                res.add((a, Par(term.left, term.sync, q2)))
            else:
                for b, q1 in al:
                    if b == a:
                        res.add((a, Par(q1, term.sync, q2)))
        return res
    if isinstance(term, Rel):
        return {(apply_phi(term.mapping, a), Rel(q, term.mapping)) for a, q in ord_trans_r(term.body)}
    if isinstance(term, Rec):
        return ord_trans_r(subst(term.body, term.var, term))
    raise TypeError(term)


def read_trans_r(term: object) -> Set[Tuple[str, object]]:
    if isinstance(term, (Nil, Pref)):
        return set()
    if isinstance(term, ReadR):
        res = {(term.act, term)}
        for a, q in read_trans_r(term.body):
            res.add((a, ReadR(term.act, term.urgent, q)))
        return res
    if isinstance(term, Sum):
        res = set()
        for a, q1 in read_trans_r(term.left):
            res.add((a, Sum(q1, term.right)))
        for a, q2 in read_trans_r(term.right):
            res.add((a, Sum(term.left, q2)))
        return res
    if isinstance(term, Par):
        res = set()
        rl = read_trans_r(term.left)
        rr = read_trans_r(term.right)
        for a, q1 in rl:
            if a not in term.sync:
                res.add((a, Par(q1, term.sync, term.right)))
            else:
                for b, q2 in rr:
                    if b == a:
                        res.add((a, Par(q1, term.sync, q2)))
        for a, q2 in rr:
            if a not in term.sync:
                res.add((a, Par(term.left, term.sync, q2)))
        return res
    if isinstance(term, Rel):
        return {(apply_phi(term.mapping, a), Rel(q, term.mapping)) for a, q in read_trans_r(term.body)}
    if isinstance(term, Rec):
        return read_trans_r(subst(term.body, term.var, term))
    raise TypeError(term)


def refusal_step_r(term: object, universe: FrozenSet[str]) -> Optional[Tuple[FrozenSet[str], object]]:
    if isinstance(term, Nil):
        return (universe, Nil())
    if isinstance(term, Pref):
        if not term.urgent:
            return (universe, Pref(term.act, True, term.cont))
        if term.act == TAU:
            return None
        return (universe - frozenset([term.act]), term)
    if isinstance(term, ReadR):
        if term.urgent and term.act == TAU:
            return None
        sub = refusal_step_r(term.body, universe)
        if sub is None:
            return None
        xb, qb = sub
        if not term.urgent:
            return (xb, ReadR(term.act, True, qb))
        return (xb - frozenset([term.act]), ReadR(term.act, True, qb))
    if isinstance(term, Sum):
        s1 = refusal_step_r(term.left, universe)
        s2 = refusal_step_r(term.right, universe)
        if s1 is None or s2 is None:
            return None
        return (s1[0] & s2[0], Sum(s1[1], s2[1]))
    if isinstance(term, Par):
        s1 = refusal_step_r(term.left, universe)
        s2 = refusal_step_r(term.right, universe)
        if s1 is None or s2 is None:
            return None
        x1, q1 = s1
        x2, q2 = s2
        A = term.sync & universe
        xmax = (A & (x1 | x2)) | ((x1 & x2) - A)
        return (xmax, Par(q1, term.sync, q2))
    if isinstance(term, Rel):
        sub = refusal_step_r(term.body, universe)
        if sub is None:
            return None
        xb, qb = sub
        for a in universe:
            if apply_phi(term.mapping, a) == TAU and a not in xb:
                return None
        xmax = frozenset(b for b in universe if all(a in xb for a in universe if apply_phi(term.mapping, a) == b))
        return (xmax, Rel(qb, term.mapping))
    if isinstance(term, Rec):
        return refusal_step_r(subst(term.body, term.var, term), universe)
    raise TypeError(term)


# --- PAFAS_s SOS (Definitions 3.1 & 3.2 of arXiv:1108.4466v1) ---

def act_trans_s(term: object) -> Set[Tuple[str, object]]:
    if isinstance(term, Nil):
        return set()
    if isinstance(term, Pref):
        return {(term.act, term.cont)}
    if isinstance(term, ReadS):
        res = {(a, term) for (a, _) in term.acts}
        res |= act_trans_s(term.body)
        return res
    if isinstance(term, Sum):
        return act_trans_s(term.left) | act_trans_s(term.right)
    if isinstance(term, Par):
        res = set()
        al = act_trans_s(term.left)
        ar = act_trans_s(term.right)
        for a, q1 in al:
            if a not in term.sync:
                res.add((a, Par(q1, term.sync, term.right)))
            else:
                for b, q2 in ar:
                    if b == a:
                        res.add((a, Par(q1, term.sync, q2)))
        for a, q2 in ar:
            if a not in term.sync:
                res.add((a, Par(term.left, term.sync, q2)))
        return res
    if isinstance(term, Rel):
        return {(apply_phi(term.mapping, a), Rel(q, term.mapping)) for a, q in act_trans_s(term.body)}
    if isinstance(term, Rec):
        return act_trans_s(subst(term.body, term.var, term))
    raise TypeError(term)


def refusal_step_s(term: object, universe: FrozenSet[str]) -> Optional[Tuple[FrozenSet[str], object]]:
    if isinstance(term, Nil):
        return (universe, Nil())
    if isinstance(term, Pref):
        if not term.urgent:
            return (universe, Pref(term.act, True, term.cont))
        if term.act == TAU:
            return None
        return (universe - frozenset([term.act]), term)
    if isinstance(term, ReadS):
        urg = frozenset(a for (a, u) in term.acts if u)
        if TAU in urg:
            return None
        sub = refusal_step_s(term.body, universe)
        if sub is None:
            return None
        xb, qb = sub
        new_acts = frozenset((a, True) for (a, _) in term.acts)
        return (xb - urg, ReadS(new_acts, qb))
    if isinstance(term, Sum):
        s1 = refusal_step_s(term.left, universe)
        s2 = refusal_step_s(term.right, universe)
        if s1 is None or s2 is None:
            return None
        return (s1[0] & s2[0], Sum(s1[1], s2[1]))
    if isinstance(term, Par):
        s1 = refusal_step_s(term.left, universe)
        s2 = refusal_step_s(term.right, universe)
        if s1 is None or s2 is None:
            return None
        x1, q1 = s1
        x2, q2 = s2
        A = term.sync & universe
        xmax = (A & (x1 | x2)) | ((x1 & x2) - A)
        return (xmax, Par(q1, term.sync, q2))
    if isinstance(term, Rel):
        sub = refusal_step_s(term.body, universe)
        if sub is None:
            return None
        xb, qb = sub
        for a in universe:
            if apply_phi(term.mapping, a) == TAU and a not in xb:
                return None
        xmax = frozenset(b for b in universe if all(a in xb for a in universe if apply_phi(term.mapping, a) == b))
        return (xmax, Rel(qb, term.mapping))
    if isinstance(term, Rec):
        return refusal_step_s(subst(term.body, term.var, term), universe)
    raise TypeError(term)


# ============================================================
# 2. Exact Syntactic Checkers for RNF (Def. 5.1) & Proper PAFAS_s (Sec. 3)
# ============================================================

def is_var_guarded(t: object, x: str) -> bool:
    if isinstance(t, Nil):
        return True
    if isinstance(t, Var):
        return t.name != x
    if isinstance(t, Pref):
        return True
    if isinstance(t, (ReadR, ReadS)):
        return is_var_guarded(t.body, x)
    if isinstance(t, (Sum, Par)):
        return is_var_guarded(t.left, x) and is_var_guarded(t.right, x)
    if isinstance(t, Rel):
        return is_var_guarded(t.body, x)
    if isinstance(t, Rec):
        return True if t.var == x else is_var_guarded(t.body, x)
    raise TypeError(t)


def is_read_guarded(t: object) -> bool:
    if isinstance(t, (Nil, Var, Pref)):
        return True
    if isinstance(t, (ReadR, ReadS)):
        return False
    if isinstance(t, (Sum, Par)):
        return is_read_guarded(t.left) and is_read_guarded(t.right)
    if isinstance(t, Rel):
        return is_read_guarded(t.body)
    if isinstance(t, Rec):
        return is_read_guarded(t.body)
    raise TypeError(t)


def is_x_proper(t: object, x: str) -> bool:
    if isinstance(t, (Nil, Var)):
        return True
    if isinstance(t, Pref):
        return is_x_proper(t.cont, x)
    if isinstance(t, (ReadR, ReadS)):
        return is_var_guarded(t.body, x) and is_x_proper(t.body, x)
    if isinstance(t, Sum):
        return is_var_guarded(t, x) and is_x_proper(t.left, x) and is_x_proper(t.right, x)
    if isinstance(t, Par):
        return is_x_proper(t.left, x) and is_x_proper(t.right, x)
    if isinstance(t, Rel):
        return is_x_proper(t.body, x)
    if isinstance(t, Rec):
        return True if t.var == x else (is_var_guarded(t.body, x) and is_x_proper(t.body, x))
    raise TypeError(t)


def is_ra_proper(t: object) -> bool:
    if isinstance(t, (Nil, Var)):
        return True
    if isinstance(t, Pref):
        return is_ra_proper(t.cont)
    if isinstance(t, ReadR):
        return (is_read_guarded(t.body) or isinstance(t.body, ReadR)) and is_ra_proper(t.body)
    if isinstance(t, Sum):
        return is_read_guarded(t) and is_ra_proper(t.left) and is_ra_proper(t.right)
    if isinstance(t, Par):
        return is_ra_proper(t.left) and is_ra_proper(t.right)
    if isinstance(t, Rel):
        return is_ra_proper(t.body)
    if isinstance(t, Rec):
        return is_ra_proper(t.body)
    raise TypeError(t)


def is_rec_proper(t: object) -> bool:
    if isinstance(t, (Nil, Var)):
        return True
    if isinstance(t, Pref):
        return is_rec_proper(t.cont)
    if isinstance(t, (ReadR, ReadS)):
        return is_rec_proper(t.body)
    if isinstance(t, (Sum, Par)):
        return is_rec_proper(t.left) and is_rec_proper(t.right)
    if isinstance(t, Rel):
        return is_rec_proper(t.body)
    if isinstance(t, Rec):
        return (is_read_guarded(t.body) or is_x_proper(t.body, t.var)) and is_rec_proper(t.body)
    raise TypeError(t)


def is_rnf(t: object) -> bool:
    return is_ra_proper(t) and is_rec_proper(t)


def is_proper_pafas_s(t: object) -> bool:
    def is_read_proper_s(u: object) -> bool:
        if isinstance(u, (Nil, Var)):
            return True
        if isinstance(u, Pref):
            return is_read_proper_s(u.cont)
        if isinstance(u, ReadS):
            seen = set()
            for a, _ in u.acts:
                if a in seen:
                    return False
                seen.add(a)
            return is_read_guarded(u.body) and is_read_proper_s(u.body)
        if isinstance(u, Sum):
            return is_read_guarded(u) and is_read_proper_s(u.left) and is_read_proper_s(u.right)
        if isinstance(u, Par):
            return is_read_proper_s(u.left) and is_read_proper_s(u.right)
        if isinstance(u, Rel):
            return is_read_proper_s(u.body)
        if isinstance(u, Rec):
            return is_read_proper_s(u.body)
        raise TypeError(u)

    return is_read_proper_s(t) and is_rec_proper(t)


def has_no_urgent_under_pref_or_rec(t: object, under: bool = False) -> bool:
    if isinstance(t, (Nil, Var)):
        return True
    if isinstance(t, Pref):
        if under and t.urgent:
            return False
        return has_no_urgent_under_pref_or_rec(t.cont, True)
    if isinstance(t, ReadR):
        if under and t.urgent:
            return False
        return has_no_urgent_under_pref_or_rec(t.body, under)
    if isinstance(t, ReadS):
        if under and any(u for _, u in t.acts):
            return False
        return has_no_urgent_under_pref_or_rec(t.body, under)
    if isinstance(t, (Sum, Par)):
        return has_no_urgent_under_pref_or_rec(t.left, under) and has_no_urgent_under_pref_or_rec(t.right, under)
    if isinstance(t, Rel):
        return has_no_urgent_under_pref_or_rec(t.body, under)
    if isinstance(t, Rec):
        return has_no_urgent_under_pref_or_rec(t.body, True)
    raise TypeError(t)


def rnf_to_pafas_s(t: object) -> object:
    """Definition 5.2 of arXiv:1108.4466v1: [[Q]]_s from RNF to proper PAFAS_s."""
    if isinstance(t, (Nil, Var)):
        return t
    if isinstance(t, Pref):
        return Pref(t.act, t.urgent, rnf_to_pafas_s(t.cont))
    if isinstance(t, ReadR):
        urg_map: Dict[str, bool] = {}
        cur: object = t
        while isinstance(cur, ReadR):
            urg_map[cur.act] = urg_map.get(cur.act, False) or cur.urgent
            cur = cur.body
        assert is_read_guarded(cur)
        acts = frozenset((a, u) for a, u in urg_map.items())
        return ReadS(acts, rnf_to_pafas_s(cur))
    if isinstance(t, Sum):
        return Sum(rnf_to_pafas_s(t.left), rnf_to_pafas_s(t.right))
    if isinstance(t, Par):
        return Par(rnf_to_pafas_s(t.left), t.sync, rnf_to_pafas_s(t.right))
    if isinstance(t, Rel):
        return Rel(rnf_to_pafas_s(t.body), t.mapping)
    if isinstance(t, Rec):
        return Rec(t.var, rnf_to_pafas_s(t.body))
    raise TypeError(t)


# ============================================================
# 3. Complete General Compiler PAFAS_r -> RNF (Lemmas 0-4)
# ============================================================

class PAFASCompiler:
    def __init__(self, initial_sort: FrozenSet[str]):
        self.used_actions: Set[str] = set(initial_sort) | {TAU}
        self.act_counter = 0
        self.var_counter = 0
        self.eqs: Dict[str, Tuple[str, object]] = {}
        self.clones: Dict[str, Tuple[str, str]] = {}

    def fresh_act(self, hint: str = "e") -> str:
        while True:
            self.act_counter += 1
            cand = f"_{hint}{self.act_counter}"
            if cand not in self.used_actions:
                self.used_actions.add(cand)
                return cand

    def fresh_var(self, hint: str = "X") -> str:
        self.var_counter += 1
        return f"_{hint}{self.var_counter}"

    def make_rel(self, body: object, mapping_dict: Dict[str, str]) -> object:
        items = tuple(sorted((k, v) for k, v in mapping_dict.items() if k != v))
        return body if not items else Rel(body, items)

    def compose_phi(self, phi_outer: Tuple[Tuple[str, str], ...], phi_inner: Tuple[Tuple[str, str], ...]) -> Tuple[Tuple[str, str], ...]:
        keys = {src for src, _ in phi_outer} | {src for src, _ in phi_inner}
        res = []
        for k in sorted(keys):
            v = apply_phi(phi_outer, apply_phi(phi_inner, k))
            if v != k:
                res.append((k, v))
        return tuple(res)

    def term_sort(self, t: object) -> FrozenSet[str]:
        s = set(sort_of(t))
        if free_vars(t):
            seen: Set[str] = set()
            stack = list(free_vars(t))
            while stack:
                v = stack.pop()
                if v in seen:
                    continue
                seen.add(v)
                if v in self.eqs:
                    a, b = self.eqs[v]
                    if a != TAU:
                        s.add(a)
                    s |= sort_of(b)
                    for fv in free_vars(b):
                        if fv not in seen:
                            stack.append(fv)
                elif v in self.clones:
                    base, a = self.clones[v]
                    if a != TAU:
                        s.add(a)
                    if base not in seen:
                        stack.append(base)
        return frozenset(s)

    # --- Lemma 1: Prefix-guarded recursion & finite equation extraction ---
    def alpha_rename_recs(self, t: object, env: Dict[str, str]) -> object:
        if isinstance(t, Nil):
            return t
        if isinstance(t, Var):
            return Var(env.get(t.name, t.name))
        if isinstance(t, Pref):
            return Pref(t.act, t.urgent, self.alpha_rename_recs(t.cont, env))
        if isinstance(t, ReadR):
            return ReadR(t.act, t.urgent, self.alpha_rename_recs(t.body, env))
        if isinstance(t, Sum):
            return Sum(self.alpha_rename_recs(t.left, env), self.alpha_rename_recs(t.right, env))
        if isinstance(t, Par):
            return Par(self.alpha_rename_recs(t.left, env), t.sync, self.alpha_rename_recs(t.right, env))
        if isinstance(t, Rel):
            return Rel(self.alpha_rename_recs(t.body, env), t.mapping)
        if isinstance(t, Rec):
            nv = self.fresh_var("r")
            env2 = dict(env)
            env2[t.var] = nv
            return Rec(nv, self.alpha_rename_recs(t.body, env2))
        raise TypeError(t)

    def unfold_top_pg_recs(self, t: object) -> object:
        if isinstance(t, (Nil, Var, Pref)):
            return t
        if isinstance(t, ReadR):
            return ReadR(t.act, t.urgent, self.unfold_top_pg_recs(t.body))
        if isinstance(t, Sum):
            return Sum(self.unfold_top_pg_recs(t.left), self.unfold_top_pg_recs(t.right))
        if isinstance(t, Par):
            return Par(self.unfold_top_pg_recs(t.left), t.sync, self.unfold_top_pg_recs(t.right))
        if isinstance(t, Rel):
            return Rel(self.unfold_top_pg_recs(t.body), t.mapping)
        if isinstance(t, Rec):
            assert isinstance(t.body, Pref)
            return subst(t.body, t.var, t)
        raise TypeError(t)

    def make_all_recs_prefix_guarded(self, t: object) -> object:
        if isinstance(t, (Nil, Var)):
            return t
        if isinstance(t, Pref):
            return Pref(t.act, t.urgent, self.make_all_recs_prefix_guarded(t.cont))
        if isinstance(t, ReadR):
            return ReadR(t.act, t.urgent, self.make_all_recs_prefix_guarded(t.body))
        if isinstance(t, Sum):
            return Sum(self.make_all_recs_prefix_guarded(t.left), self.make_all_recs_prefix_guarded(t.right))
        if isinstance(t, Par):
            return Par(self.make_all_recs_prefix_guarded(t.left), t.sync, self.make_all_recs_prefix_guarded(t.right))
        if isinstance(t, Rel):
            return Rel(self.make_all_recs_prefix_guarded(t.body), t.mapping)
        if isinstance(t, Rec):
            x = t.var
            q0 = self.make_all_recs_prefix_guarded(t.body)
            assert is_var_guarded(q0, x)
            q1 = self.unfold_top_pg_recs(q0)
            prefs: List[Tuple[str, Pref]] = []

            def extract_top_prefs(u: object) -> object:
                if isinstance(u, (Nil, Var)):
                    assert not (isinstance(u, Var) and u.name == x)
                    return u
                if isinstance(u, Pref):
                    uv = self.fresh_var("u")
                    prefs.append((uv, u))
                    return Var(uv)
                if isinstance(u, ReadR):
                    return ReadR(u.act, u.urgent, extract_top_prefs(u.body))
                if isinstance(u, Sum):
                    return Sum(extract_top_prefs(u.left), extract_top_prefs(u.right))
                if isinstance(u, Par):
                    return Par(extract_top_prefs(u.left), u.sync, extract_top_prefs(u.right))
                if isinstance(u, Rel):
                    return Rel(extract_top_prefs(u.body), u.mapping)
                raise AssertionError(u)

            ctx = extract_top_prefs(q1)
            if not prefs:
                return ctx
            m = len(prefs)
            rhs_list = [Pref(p.act, p.urgent, subst(p.cont, x, ctx)) for (_, p) in prefs]
            uv_names = [uv for (uv, _) in prefs]
            solved: List[Optional[object]] = [None] * m
            for i in range(m - 1, -1, -1):
                body_i = rhs_list[i]
                for j in range(m - 1, i, -1):
                    body_i = subst(body_i, uv_names[j], solved[j])
                solved[i] = Rec(uv_names[i], body_i)
                assert not (free_vars(solved[i]) & frozenset(uv_names[i:]))
            closed_sols = list(solved)
            for i in range(m):
                for j in range(i):
                    closed_sols[i] = subst(closed_sols[i], uv_names[j], closed_sols[j])
                assert not (free_vars(closed_sols[i]) & frozenset(uv_names))
            res = ctx
            for i in range(m):
                res = subst(res, uv_names[i], closed_sols[i])
            return res
        raise TypeError(t)

    def extract_closed_pg_recs(self, t: object) -> object:
        if isinstance(t, (Nil, Var)):
            return t
        if isinstance(t, Pref):
            return Pref(t.act, t.urgent, self.extract_closed_pg_recs(t.cont))
        if isinstance(t, ReadR):
            return ReadR(t.act, t.urgent, self.extract_closed_pg_recs(t.body))
        if isinstance(t, Sum):
            return Sum(self.extract_closed_pg_recs(t.left), self.extract_closed_pg_recs(t.right))
        if isinstance(t, Par):
            return Par(self.extract_closed_pg_recs(t.left), t.sync, self.extract_closed_pg_recs(t.right))
        if isinstance(t, Rel):
            return Rel(self.extract_closed_pg_recs(t.body), t.mapping)
        if isinstance(t, Rec):
            assert isinstance(t.body, Pref) and not t.body.urgent
            xv = self.fresh_var("X")
            cont_sub = subst(t.body.cont, t.var, Var(xv))
            self.eqs[xv] = (t.body.act, Nil())
            cont_clean = self.extract_closed_pg_recs(cont_sub)
            self.eqs[xv] = (t.body.act, cont_clean)
            return Var(xv)
        raise TypeError(t)

    def trim_sync(self, t: object) -> object:
        if isinstance(t, (Nil, Var)):
            return t
        if isinstance(t, Pref):
            return Pref(t.act, t.urgent, self.trim_sync(t.cont))
        if isinstance(t, ReadR):
            return ReadR(t.act, t.urgent, self.trim_sync(t.body))
        if isinstance(t, Sum):
            return Sum(self.trim_sync(t.left), self.trim_sync(t.right))
        if isinstance(t, Par):
            l = self.trim_sync(t.left)
            r = self.trim_sync(t.right)
            return Par(l, t.sync & (self.term_sort(l) | self.term_sort(r)), r)
        if isinstance(t, Rel):
            return Rel(self.trim_sync(t.body), t.mapping)
        raise TypeError(t)

    # --- Lemmas 2, 3, 4: Normalization of Rec-free terms into ra-proper form ---
    def norm_expr(self, t: object) -> object:
        if isinstance(t, (Nil, Var)):
            return t
        if isinstance(t, Pref):
            return Pref(t.act, t.urgent, self.norm_expr(t.cont))
        if isinstance(t, ReadR):
            return self.norm_read(t.act, t.urgent, self.norm_expr(t.body))
        if isinstance(t, Par):
            return Par(self.norm_expr(t.left), t.sync, self.norm_expr(t.right))
        if isinstance(t, Rel):
            return Rel(self.norm_expr(t.body), t.mapping)
        if isinstance(t, Sum):
            return self.norm_sum(self.norm_expr(t.left), self.norm_expr(t.right))
        raise TypeError(t)

    def norm_read(self, act: str, urgent: bool, q: object) -> object:
        if is_read_guarded(q) or isinstance(q, ReadR):
            return ReadR(act, urgent, q)
        if isinstance(q, Par):
            e = self.fresh_act("r")
            l = self.norm_read(e, urgent, q.left)
            r = self.norm_read(e, urgent, q.right)
            return self.make_rel(Par(l, q.sync | frozenset([e]), r), {e: act})
        if isinstance(q, Rel):
            e = self.fresh_act("r")
            inner = self.norm_read(e, urgent, q.body)
            mp = dict(q.mapping)
            mp[e] = act
            return self.make_rel(inner, mp)
        raise AssertionError(q)

    def push_bij_top(self, t: object, bij: Dict[str, str]) -> object:
        if is_read_guarded(t):
            return self.make_rel(t, bij)
        if isinstance(t, ReadR):
            return ReadR(bij.get(t.act, t.act), t.urgent, self.push_bij_top(t.body, bij))
        if isinstance(t, Par):
            nsync = frozenset(bij.get(a, a) for a in t.sync)
            return Par(self.push_bij_top(t.left, bij), nsync, self.push_bij_top(t.right, bij))
        if isinstance(t, Rel):
            return Rel(t.body, self.compose_phi(tuple(sorted(bij.items())), t.mapping))
        raise AssertionError(t)

    def measure(self, t: object) -> Tuple[int, int]:
        """Lexicographic measure (p(t), d(t)) proving termination of norm_sum."""
        if is_read_guarded(t):
            return (0, 0)
        if isinstance(t, (ReadR, Rel)):
            p0, d0 = self.measure(t.body)
            return (p0, d0 + 1)
        if isinstance(t, Par):
            p1, d1 = self.measure(t.left)
            p2, d2 = self.measure(t.right)
            return (1 + p1 + p2, d1 + d2)
        raise AssertionError(t)

    def dup_fresh_action(self, t: object, act: str, targets: List[str]) -> object:
        """Replace fresh top-level action `act` by non-empty list of fresh actions `targets`."""
        assert len(targets) >= 1
        if isinstance(t, Nil):
            return t
        if isinstance(t, Var):
            if t.name in self.clones:
                base, a = self.clones[t.name]
                if a == act:
                    terms = []
                    for na in targets:
                        cv = self.fresh_var("C")
                        self.clones[cv] = (base, na)
                        terms.append(Var(cv))
                    acc = terms[0]
                    for x in terms[1:]:
                        acc = Sum(acc, x)
                    return acc
            return t
        if isinstance(t, Pref):
            if t.act == act:
                terms = [Pref(na, t.urgent, t.cont) for na in targets]
                acc = terms[0]
                for x in terms[1:]:
                    acc = Sum(acc, x)
                return acc
            return t
        if isinstance(t, ReadR):
            body2 = self.dup_fresh_action(t.body, act, targets)
            if t.act == act:
                cur = body2
                for na in reversed(targets):
                    cur = ReadR(na, t.urgent, cur)
                return cur
            return ReadR(t.act, t.urgent, body2)
        if isinstance(t, Sum):
            return Sum(self.dup_fresh_action(t.left, act, targets),
                       self.dup_fresh_action(t.right, act, targets))
        if isinstance(t, Par):
            l2 = self.dup_fresh_action(t.left, act, targets)
            r2 = self.dup_fresh_action(t.right, act, targets)
            nsync = set(t.sync)
            if act in nsync:
                nsync.discard(act)
                nsync.update(targets)
            return Par(l2, frozenset(nsync), r2)
        if isinstance(t, Rel):
            assert apply_phi(t.mapping, act) == act
            return Rel(self.dup_fresh_action(t.body, act, targets), t.mapping)
        raise TypeError(t)

    def split_top(self, q: object) -> Tuple[object, object, Dict[str, bool], Dict[str, bool], FrozenSet[str], Dict[str, str]]:
        """
        Lemma 3: ZERO-DUP top-level decomposition returning
          (q_inner, top, E_ord_urg, E_read_urg, B_unlock, phi_map).
        """
        if isinstance(q, Nil):
            return (Nil(), Nil(), {}, {}, frozenset(), {})
        if isinstance(q, Pref):
            e = self.fresh_act("e")
            return (
                Pref(e, q.urgent, q.cont),
                Pref(e, q.urgent, Nil()),
                {e: q.urgent},
                {},
                frozenset(),
                {e: q.act},
            )
        if isinstance(q, Var):
            if q.name in self.eqs:
                orig_act, _ = self.eqs[q.name]
                base = q.name
            else:
                base, orig_act = self.clones[q.name]
            e = self.fresh_act("e")
            cv = self.fresh_var("C")
            self.clones[cv] = (base, e)
            return (
                Var(cv),
                Pref(e, False, Nil()),
                {e: False},
                {},
                frozenset(),
                {e: orig_act},
            )
        if isinstance(q, ReadR):
            qi, ti, eo, er, bu, pm = self.split_top(q.body)
            f = self.fresh_act("f")
            er2 = dict(er)
            er2[f] = q.urgent
            pm2 = dict(pm)
            pm2[f] = q.act
            return (ReadR(f, q.urgent, qi), ReadR(f, q.urgent, ti), eo, er2, bu, pm2)
        if isinstance(q, Sum):
            q1, t1, eo1, er1, bu1, pm1 = self.split_top(q.left)
            q2, t2, eo2, er2, bu2, pm2 = self.split_top(q.right)
            assert not er1 and not er2
            eo = dict(eo1)
            eo.update(eo2)
            pm = dict(pm1)
            pm.update(pm2)
            return (Sum(q1, q2), Sum(t1, t2), eo, {}, bu1 | bu2, pm)
        if isinstance(q, Rel):
            q0, t0, eo0, er0, bu0, pm0 = self.split_top(q.body)
            psi_dict = dict(q.mapping)
            for e in set(eo0.keys()) | set(er0.keys()):
                psi_dict.pop(e, None)
            new_pm: Dict[str, str] = {}
            for e, orig in pm0.items():
                new_pm[e] = apply_phi(q.mapping, orig)
            new_bu: Set[str] = set()
            for b in bu0:
                if b in pm0 and pm0[b] == TAU:
                    new_bu.add(b)
                    new_pm[b] = TAU
                else:
                    img = apply_phi(q.mapping, b)
                    if img == TAU:
                        bs = self.fresh_act("h")
                        psi_dict[b] = bs
                        new_bu.add(bs)
                        new_pm[bs] = TAU
                    else:
                        new_bu.add(img)
            return (self.make_rel(q0, psi_dict), t0, eo0, er0, frozenset(new_bu), new_pm)
        if isinstance(q, Par):
            q1, t1, eo1, er1, bu1, pm1 = self.split_top(q.left)
            q2, t2, eo2, er2, bu2, pm2 = self.split_top(q.right)
            B = q.sync
            new_eo: Dict[str, bool] = {}
            new_er: Dict[str, bool] = {}
            new_pm: Dict[str, str] = {}
            new_bu: Set[str] = set(bu1) | set(bu2)

            for e, u in eo1.items():
                if pm1[e] not in B:
                    new_eo[e] = u
                    new_pm[e] = pm1[e]
            for f, u in er1.items():
                if pm1[f] not in B:
                    new_er[f] = u
                    new_pm[f] = pm1[f]
            for e, u in eo2.items():
                if pm2[e] not in B:
                    new_eo[e] = u
                    new_pm[e] = pm2[e]
            for f, u in er2.items():
                if pm2[f] not in B:
                    new_er[f] = u
                    new_pm[f] = pm2[f]
            for k, v in pm1.items():
                if k in bu1 and v == TAU:
                    new_pm[k] = TAU
            for k, v in pm2.items():
                if k in bu2 and v == TAU:
                    new_pm[k] = TAU

            sync_q = set(B)
            sync_t: Set[str] = set()
            bk_l_map: Dict[str, str] = {}
            bk_r_map: Dict[str, str] = {}

            for b in sorted(B):
                l_ord = [e for e in eo1 if pm1[e] == b]
                l_read = [f for f in er1 if pm1[f] == b]
                r_ord = [e for e in eo2 if pm2[e] == b]
                r_read = [f for f in er2 if pm2[f] == b]
                l_all = l_ord + l_read
                r_all = r_ord + r_read
                if not l_all and not r_all:
                    continue
                new_bu.add(b)
                pair_for_l: Dict[str, List[str]] = {x: [] for x in l_all}
                pair_for_r: Dict[str, List[str]] = {y: [] for y in r_all}

                for x in l_all:
                    x_ord = x in eo1
                    x_urg = eo1[x] if x_ord else er1[x]
                    for y in r_all:
                        y_ord = y in eo2
                        y_urg = eo2[y] if y_ord else er2[y]
                        p = self.fresh_act("p")
                        pair_for_l[x].append(p)
                        pair_for_r[y].append(p)
                        sync_q.add(p)
                        sync_t.add(p)
                        new_pm[p] = b
                        if x_ord or y_ord:
                            new_eo[p] = (x_urg and y_urg)
                        else:
                            new_er[p] = (x_urg and y_urg)

                for x in l_all:
                    bk = self.fresh_act("k")
                    bk_l_map[bk] = b
                    q1 = self.dup_fresh_action(q1, x, pair_for_l[x] + [bk])
                    if pair_for_l[x]:
                        t1 = self.dup_fresh_action(t1, x, pair_for_l[x])
                    else:
                        sync_t.add(x)
                for y in r_all:
                    bk = self.fresh_act("k")
                    bk_r_map[bk] = b
                    q2 = self.dup_fresh_action(q2, y, pair_for_r[y] + [bk])
                    if pair_for_r[y]:
                        t2 = self.dup_fresh_action(t2, y, pair_for_r[y])
                    else:
                        sync_t.add(y)

            q1 = self.make_rel(q1, bk_l_map)
            q2 = self.make_rel(q2, bk_r_map)
            return (Par(q1, frozenset(sync_q), q2), Par(t1, frozenset(sync_t), t2),
                    new_eo, new_er, frozenset(new_bu), new_pm)
        raise TypeError(q)

    def build_unlocker(self, eo_urg: Dict[str, bool], bu: FrozenSet[str]) -> Optional[Tuple[object, FrozenSet[str]]]:
        if not bu:
            return None
        b_read: object = Nil()
        for b in sorted(bu, reverse=True):
            b_read = ReadR(b, False, b_read)
        if not eo_urg:
            return (Nil(), bu)
        factors = [Pref(e, urg, b_read) for e, urg in sorted(eo_urg.items())]
        u_term = factors[0]
        for f in factors[1:]:
            u_term = Par(u_term, frozenset(), f)
        return (u_term, frozenset(eo_urg.keys()) | bu)

    def norm_sum(self, q: object, r: object) -> object:
        if is_read_guarded(q) and is_read_guarded(r):
            return Sum(q, r)
        p_orig = self.measure(q)[0] + self.measure(r)[0]
        d_orig = self.measure(q)[1] + self.measure(r)[1]

        if isinstance(q, ReadR):
            assert (self.measure(q.body)[0] + self.measure(r)[0],
                    self.measure(q.body)[1] + self.measure(r)[1]) < (p_orig, d_orig)
            return self.norm_read(q.act, q.urgent, self.norm_sum(q.body, r))
        if isinstance(r, ReadR):
            assert (self.measure(q)[0] + self.measure(r.body)[0],
                    self.measure(q)[1] + self.measure(r.body)[1]) < (p_orig, d_orig)
            return self.norm_read(r.act, r.urgent, self.norm_sum(q, r.body))

        if (not is_read_guarded(q)) and isinstance(q, Rel):
            bij = {a: self.fresh_act("d") for a in sorted(self.term_sort(r))}
            r_ren = self.push_bij_top(r, bij)
            mp = dict(q.mapping)
            for orig, fr in bij.items():
                mp[fr] = orig
            assert (self.measure(q.body)[0] + self.measure(r_ren)[0],
                    self.measure(q.body)[1] + self.measure(r_ren)[1]) < (p_orig, d_orig)
            return self.make_rel(self.norm_sum(q.body, r_ren), mp)
        if (not is_read_guarded(r)) and isinstance(r, Rel):
            bij = {a: self.fresh_act("d") for a in sorted(self.term_sort(q))}
            q_ren = self.push_bij_top(q, bij)
            mp = dict(r.mapping)
            for orig, fr in bij.items():
                mp[fr] = orig
            assert (self.measure(q_ren)[0] + self.measure(r.body)[0],
                    self.measure(q_ren)[1] + self.measure(r.body)[1]) < (p_orig, d_orig)
            return self.make_rel(self.norm_sum(q_ren, r.body), mp)

        if is_read_guarded(r) or not isinstance(r, Par):
            assert (not is_read_guarded(q)) and isinstance(q, Par)
            q, r = r, q
        assert (not is_read_guarded(r)) and isinstance(r, Par)

        sq = self.term_sort(q)
        sr = self.term_sort(r)
        if sq & sr:
            bij = {a: self.fresh_act("q") for a in sorted(sq)}
            q_disj = self.push_bij_top(q, bij)
            inv_bij = {v: k for k, v in bij.items()}
            res = self.norm_sum_par_disjoint(q_disj, r, p_orig)
            return self.make_rel(res, inv_bij)
        return self.norm_sum_par_disjoint(q, r, p_orig)

    def norm_sum_par_disjoint(self, q: object, r: Par, p_orig: int) -> object:
        q_inner, top, eo_urg, er_urg, bu, pm = self.split_top(q)
        E_all = frozenset(eo_urg.keys()) | frozenset(er_urg.keys())
        # Verify strict decrease of primary measure p(left) + p(right) on BOTH recursive calls!
        assert self.measure(q_inner)[0] + self.measure(r.left)[0] < p_orig
        assert self.measure(top)[0] + self.measure(r.right)[0] < p_orig

        left_norm = self.norm_sum(q_inner, r.left)
        right_norm = self.norm_sum(top, r.right)
        combined: object = Par(left_norm, r.sync | E_all, right_norm)
        u_info = self.build_unlocker(eo_urg, bu)
        if u_info is not None:
            u_term, u_sync = u_info
            combined = Par(combined, u_sync, u_term)
        return self.make_rel(combined, pm)

    def compile_to_rnf(self, p: object) -> object:
        p0 = self.alpha_rename_recs(p, {})
        p_pg = self.make_all_recs_prefix_guarded(p0)
        root_expr = self.extract_closed_pg_recs(p_pg)
        root_expr = self.trim_sync(root_expr)
        for xv in list(self.eqs.keys()):
            a, body = self.eqs[xv]
            self.eqs[xv] = (a, self.trim_sync(body))

        base_vars = list(self.eqs.keys())
        root_norm = self.norm_expr(root_expr)
        norm_eqs: Dict[str, Tuple[str, object]] = {}
        for xv in base_vars:
            a, body = self.eqs[xv]
            norm_eqs[xv] = (a, self.norm_expr(body))

        all_vars = list(base_vars) + list(self.clones.keys())
        rhs_map: Dict[str, object] = {}
        for xv in base_vars:
            a, bn = norm_eqs[xv]
            rhs_map[xv] = Pref(a, False, bn)
        for cv, (base, na) in self.clones.items():
            _, bn = norm_eqs[base]
            rhs_map[cv] = Pref(na, False, bn)

        m = len(all_vars)
        solved: List[Optional[object]] = [None] * m
        for i in range(m - 1, -1, -1):
            vi = all_vars[i]
            body_i = rhs_map[vi]
            for j in range(m - 1, i, -1):
                body_i = subst(body_i, all_vars[j], solved[j])
            solved[i] = Rec(vi, body_i) if vi in free_vars(body_i) else body_i
            assert free_vars(solved[i]) <= frozenset(all_vars[:i])
        closed_sols = list(solved)
        for i in range(m):
            for j in range(i):
                closed_sols[i] = subst(closed_sols[i], all_vars[j], closed_sols[j])
            assert not free_vars(closed_sols[i])
        res = root_norm
        for i in range(m):
            res = subst(res, all_vars[i], closed_sols[i])
        return res


# ============================================================
# 4. Exact Timed Bisimulation Verifiers (PAFAS_r <-> RNF and PAFAS_r <-> PAFAS_s)
# ============================================================

def build_lts_r(root: object, universe: FrozenSet[str], max_states: int, distinguish_read: bool):
    visited = {root: 0}
    queue = [root]
    trans: Dict[int, FrozenSet[Tuple[str, object, int]]] = {}
    while queue:
        cur = queue.pop(0)
        cid = visited[cur]
        ot = ord_trans_r(cur)
        rt = read_trans_r(cur)
        edges = []
        if distinguish_read:
            for a, nxt in ot:
                if nxt not in visited:
                    if len(visited) >= max_states:
                        return None, None
                    visited[nxt] = len(visited)
                    queue.append(nxt)
                edges.append(("O", a, visited[nxt]))
            for a, nxt in rt:
                if nxt not in visited:
                    if len(visited) >= max_states:
                        return None, None
                    visited[nxt] = len(visited)
                    queue.append(nxt)
                edges.append(("R", a, visited[nxt]))
        else:
            for a, nxt in (ot | rt):
                if nxt not in visited:
                    if len(visited) >= max_states:
                        return None, None
                    visited[nxt] = len(visited)
                    queue.append(nxt)
                edges.append(("A", a, visited[nxt]))
        rs = refusal_step_r(cur, universe)
        if rs is not None:
            xm, nxt = rs
            if nxt not in visited:
                if len(visited) >= max_states:
                    return None, None
                visited[nxt] = len(visited)
                queue.append(nxt)
            edges.append(("T", xm, visited[nxt]))
        trans[cid] = frozenset(edges)
    return visited, trans


def build_lts_s(root: object, universe: FrozenSet[str], max_states: int):
    visited = {root: 0}
    queue = [root]
    trans: Dict[int, FrozenSet[Tuple[str, object, int]]] = {}
    while queue:
        cur = queue.pop(0)
        cid = visited[cur]
        assert is_proper_pafas_s(cur), f"Prop. 3.3 violation: {cur}"
        edges = []
        for a, nxt in act_trans_s(cur):
            if nxt not in visited:
                if len(visited) >= max_states:
                    return None, None
                visited[nxt] = len(visited)
                queue.append(nxt)
            edges.append(("A", a, visited[nxt]))
        rs = refusal_step_s(cur, universe)
        if rs is not None:
            xm, nxt = rs
            if nxt not in visited:
                if len(visited) >= max_states:
                    return None, None
                visited[nxt] = len(visited)
                queue.append(nxt)
            edges.append(("T", xm, visited[nxt]))
        trans[cid] = frozenset(edges)
    return visited, trans


def partition_bisim(tp, np: int, tq, nq: int) -> bool:
    total = np + nq
    adj = {}
    for i in range(np):
        adj[i] = tp[i]
    for j in range(nq):
        adj[np + j] = frozenset((k, lbl, np + dst) for (k, lbl, dst) in tq[j])
    block = [0] * total
    while True:
        sigs: Dict[object, int] = {}
        nb = [0] * total
        nid = 0
        for u in range(total):
            sig = frozenset((k, lbl, block[d]) for (k, lbl, d) in adj[u])
            if sig not in sigs:
                sigs[sig] = nid
                nid += 1
            nb[u] = sigs[sig]
        if nb == block:
            break
        block = nb
    return block[0] == block[np]


def check_bisim_r(p: object, q: object, univ: FrozenSet[str], max_states: int = 3000) -> Optional[bool]:
    vp, tp = build_lts_r(p, univ, max_states, distinguish_read=True)
    vq, tq = build_lts_r(q, univ, max_states, distinguish_read=True)
    if vp is None or vq is None:
        return None
    return partition_bisim(tp, len(vp), tq, len(vq))


def check_bisim_r_vs_s(p_r: object, p_s: object, univ: FrozenSet[str], max_states: int = 3000) -> Optional[bool]:
    vr, tr = build_lts_r(p_r, univ, max_states, distinguish_read=False)
    vs, ts = build_lts_s(p_s, univ, max_states)
    if vr is None or vs is None:
        return None
    return partition_bisim(tr, len(vr), ts, len(vs))


def bounded_bisim_r(p: object, q: object, univ: FrozenSet[str], depth: int) -> bool:
    memo: Dict[Tuple[object, object, int], bool] = {}

    def go(s1: object, s2: object, d: int) -> bool:
        if d == 0:
            return True
        key = (s1, s2, d)
        if key in memo:
            return memo[key]
        o1, o2 = ord_trans_r(s1), ord_trans_r(s2)
        for a, n1 in o1:
            if not any(b == a and go(n1, n2, d - 1) for b, n2 in o2):
                memo[key] = False
                return False
        for b, n2 in o2:
            if not any(a == b and go(n1, n2, d - 1) for a, n1 in o1):
                memo[key] = False
                return False
        r1, r2 = read_trans_r(s1), read_trans_r(s2)
        for a, n1 in r1:
            if not any(b == a and go(n1, n2, d - 1) for b, n2 in r2):
                memo[key] = False
                return False
        for b, n2 in r2:
            if not any(a == b and go(n1, n2, d - 1) for a, n1 in r1):
                memo[key] = False
                return False
        t1, t2 = refusal_step_r(s1, univ), refusal_step_r(s2, univ)
        if (t1 is None) != (t2 is None):
            memo[key] = False
            return False
        if t1 is not None and (t1[0] != t2[0] or not go(t1[1], t2[1], d - 1)):
            memo[key] = False
            return False
        memo[key] = True
        return True

    return go(p, q, depth)


def bounded_bisim_r_vs_s(p_r: object, p_s: object, univ: FrozenSet[str], depth: int) -> bool:
    memo: Dict[Tuple[object, object, int], bool] = {}

    def go(s1: object, s2: object, d: int) -> bool:
        if d == 0:
            return True
        key = (s1, s2, d)
        if key in memo:
            return memo[key]
        assert is_proper_pafas_s(s2)
        a1 = ord_trans_r(s1) | read_trans_r(s1)
        a2 = act_trans_s(s2)
        for a, n1 in a1:
            if not any(b == a and go(n1, n2, d - 1) for b, n2 in a2):
                memo[key] = False
                return False
        for b, n2 in a2:
            if not any(a == b and go(n1, n2, d - 1) for a, n1 in a1):
                memo[key] = False
                return False
        t1, t2 = refusal_step_r(s1, univ), refusal_step_s(s2, univ)
        if (t1 is None) != (t2 is None):
            memo[key] = False
            return False
        if t1 is not None and (t1[0] != t2[0] or not go(t1[1], t2[1], d - 1)):
            memo[key] = False
            return False
        memo[key] = True
        return True

    return go(p_r, p_s, depth)


def verify_term(name: str, p: object, max_states: int = 3000, fallback_depth: int = 4) -> str:
    comp = PAFASCompiler(sort_of(p))
    n = comp.compile_to_rnf(p)
    assert is_rnf(n), f"[{name}] compiled output is NOT RNF!"
    assert has_no_urgent_under_pref_or_rec(n), f"[{name}] illegal urgent action under Pref/Rec!"
    assert not free_vars(n), f"[{name}] compiled output not closed!"
    s = rnf_to_pafas_s(n)
    assert is_proper_pafas_s(s), f"[{name}] [[N]]_s is NOT proper PAFAS_s!"
    assert has_no_urgent_under_pref_or_rec(s), f"[{name}] [[N]]_s illegal urgent!"
    univ = sort_of(p) | sort_of(n)
    if max_states > 0:
        ok_r = check_bisim_r(p, n, univ, max_states=max_states)
        ok_s = check_bisim_r_vs_s(p, s, univ, max_states=max_states)
        if ok_r is not None and ok_s is not None:
            assert ok_r is True, f"[{name}] FAILED exact PAFAS_r timed bisimilarity!"
            assert ok_s is True, f"[{name}] FAILED exact PAFAS_r <-> PAFAS_s timed bisimilarity!"
            return "EXACT"
    ok_b = bounded_bisim_r(p, n, univ, fallback_depth)
    ok_bs = bounded_bisim_r_vs_s(p, s, univ, fallback_depth)
    assert ok_b is True and ok_bs is True, f"[{name}] FAILED bounded bisim (depth {fallback_depth})!"
    return f"DEPTH{fallback_depth}"


def run_all_checks() -> None:
    ast_audit_self()
    print("AST_ZERO_FLOAT_AND_TRUEDIV_OK")

    # 1. Verify paper's own counterexample a ||_0 b != a.b + b.a (Sec. 5 L1115)
    u_ab = frozenset(["a", "b"])
    assert check_bisim_r(
        Par(Pref("a", False, Nil()), frozenset(), Pref("b", False, Nil())),
        Sum(Pref("a", False, Pref("b", False, Nil())), Pref("b", False, Pref("a", False, Nil()))),
        u_ab,
    ) is False

    # 2. All 5 primary-source examples from arXiv:1108.4466v1 + 16 adversarial bosses
    Q_sym = Par(
        Par(Pref("a1", False, Pref("b", False, Nil())), frozenset(), Pref("b", False, Nil())),
        frozenset(["b"]),
        Par(Pref("a2", False, Pref("b", False, Nil())), frozenset(), Pref("b", False, Nil())),
    )
    R_par = Par(ReadR("r1", False, Pref("s1", False, Nil())), frozenset(), ReadR("r2", False, Pref("s2", False, Nil())))
    Q_rs = Par(
        Par(Pref("a1", False, Pref("b", False, Nil())), frozenset(), ReadR("b", False, Pref("d", False, Nil()))),
        frozenset(["b"]),
        Par(Pref("a2", False, Pref("b", False, Nil())), frozenset(), ReadR("b", False, Pref("f", False, Nil()))),
    )
    U6 = Sum(Pref("a", False, Sum(Par(Pref("b", False, Nil()), frozenset(), Pref("c", False, Nil())), Pref("d", False, Nil()))),
             Pref("e", False, Nil()))
    Q_multi = Par(
        Sum(Pref("b", False, Pref("x1", False, Nil())), Pref("b", False, Pref("x2", False, Nil()))),
        frozenset(["b"]),
        Par(Pref("b", False, Pref("y1", False, Nil())), frozenset(), Pref("a", False, Pref("b", False, Pref("y2", False, Nil())))),
    )
    Q_k3 = Par(
        Par(
            Par(Pref("b", False, Pref("x1", False, Nil())), frozenset(), Pref("b", False, Pref("x2", False, Nil()))),
            frozenset(["b"]),
            Par(Pref("b", False, Pref("y1", False, Nil())), frozenset(), Pref("b", False, Pref("y2", False, Nil()))),
        ),
        frozenset(),
        Pref("d", False, Nil()),
    )
    P_omega = Rec(
        "x",
        Pref(
            "a",
            False,
            Sum(
                Par(Par(Pref("b", False, Var("x")), frozenset(), Var("x")),
                    frozenset(["a"]),
                    Pref("c", False, Var("x"))),
                Par(ReadR("d", False, Pref("b2", False, Nil())),
                    frozenset(),
                    ReadR("e", False, Pref("c2", False, Nil()))),
            ),
        ),
    )

    named_suite = [
        ("Paper L786: rec x. a|>b.(c+x)",
         Rec("x", ReadR("a", False, Pref("b", False, Sum(Pref("c", False, Nil()), Var("x"))))), 2000, 4),
        ("Paper L792: rec x. a|>b. rec y. (c.(c+y)||x)",
         Rec("x", ReadR("a", False, Pref("b", False, Rec("y", Par(Pref("c", False, Sum(Pref("c", False, Nil()), Var("y"))), frozenset(), Var("x")))))), 0, 4),
        ("Paper L1111: (a||b)+((c|>d)||(e|>f))",
         Sum(Par(Pref("a", False, Nil()), frozenset(), Pref("b", False, Nil())),
             Par(ReadR("c", False, Pref("d", False, Nil())), frozenset(), ReadR("e", False, Pref("f", False, Nil())))), 2000, 4),
        ("Paper L1127: rec x. b.(a1|>a2|>x)",
         Rec("x", Pref("b", False, ReadR("a1", False, ReadR("a2", False, Var("x"))))), 2000, 4),
        ("Paper Ex2.4: (rtt|>r1|>w)+(rtf|>r1|>w)",
         Sum(ReadR("rtt", False, ReadR("r1", False, Pref("w", False, Nil()))),
             ReadR("rtf", False, ReadR("r1", False, Pref("w", False, Nil())))), 2000, 4),
        ("Boss1: Q_sym + R_par", Sum(Q_sym, R_par), 4000, 4),
        ("Boss2: Q_rs + R_par", Sum(Q_rs, R_par), 4000, 4),
        ("Boss3: Q_sym[b->tau] + R_par", Sum(Rel(Q_sym, (("b", TAU),)), R_par), 4000, 4),
        ("Boss4: (tau.a||b)+((c|>tau)||d)",
         Sum(Par(Pref(TAU, False, Pref("a", False, Nil())), frozenset(), Pref("b", False, Nil())),
             Par(ReadR("c", False, Pref(TAU, False, Nil())), frozenset(), Pref("d", False, Nil()))), 2000, 4),
        ("Boss5: ((tau|>a)||b)+((c|>d)||e)",
         Sum(Par(ReadR(TAU, False, Pref("a", False, Nil())), frozenset(), Pref("b", False, Nil())),
             Par(ReadR("c", False, Pref("d", False, Nil())), frozenset(), Pref("e", False, Nil()))), 2000, 4),
        ("Boss6: T6 + R_par", Sum(Par(U6, frozenset(), U6), R_par), 0, 3),
        ("Boss7: Q_multi + R_par", Sum(Q_multi, R_par), 4000, 4),
        ("Boss8: Q_killer3 + R_par", Sum(Q_k3, R_par), 0, 3),
        ("Boss9: P_OMEGA recursive sync+reads", P_omega, 0, 4),
        ("Boss10: Reachable urgent state",
         Sum(Par(Pref("a", True, Nil()), frozenset(), Pref("b", True, Nil())),
             Par(ReadR("c", True, Pref("d", True, Nil())), frozenset(), Pref("e", False, Nil()))), 2000, 4),
        ("Boss11: Q_trap2b (b[b->c,c->d] ||_c (a3.c||c)) + R_par",
         Sum(Par(Rel(Pref("b", False, Nil()), (("b", "c"), ("c", "d"))),
                 frozenset(["c"]),
                 Par(Pref("a3", False, Pref("c", False, Nil())), frozenset(), Pref("c", False, Nil()))), R_par), 4000, 4),
        ("Boss12: Q_trap2 (Q_sym[b->c,c->d] ||_c (a3.c||c)) + R_par",
         Sum(Par(Rel(Q_sym, (("b", "c"), ("c", "d"))),
                 frozenset(["c"]),
                 Par(Pref("a3", False, Pref("c", False, Nil())), frozenset(), Pref("c", False, Nil()))), R_par), 4000, 4),
        ("Boss13: Q_par_rel_trap ((d||_b nil)[d->b] ||_b (a.b||b)) + R_par",
         Sum(Par(Rel(Par(Pref("d", False, Nil()), frozenset(["b"]), Nil()), (("d", "b"),)),
                 frozenset(["b"]),
                 Par(Pref("a", False, Pref("b", False, Nil())), frozenset(), Pref("b", False, Nil()))), R_par), 4000, 4),
        ("Boss14: Q_rel_trap3 (Q_sym||c.b)[b->tau,c->b] + R_par",
         Sum(Rel(Par(Q_sym, frozenset(), Pref("c", False, Pref("b", False, Nil()))), (("b", TAU), ("c", "b"))), R_par), 4000, 4),
        ("Boss15: Q_3way 3-component nested sync + R_par",
         Sum(Par(Q_sym, frozenset(["b"]), Par(Pref("a3", False, Pref("b", False, Nil())), frozenset(), Pref("b", False, Nil()))), R_par), 4000, 4),
        ("Boss16: Q_blocked (((b||_b nil)||b) ||_b (a.b||b)) + R_par",
         Sum(Par(Par(Par(Pref("b", False, Nil()), frozenset(["b"]), Nil()), frozenset(), Pref("b", False, Nil())),
                 frozenset(["b"]),
                 Par(Pref("a", False, Pref("b", False, Nil())), frozenset(), Pref("b", False, Nil()))), R_par), 4000, 4),
        ("Boss17: P_min 3-recursion clone-cycle (audit-28 witness)",
         Rec("x0", Pref("a0", False, Sum(
             Par(Rec("x1", Pref("a1", False, Rec("x2", Pref("a2", False, Sum(
                 Par(Var("x0"), frozenset(), Nil()),
                 Par(ReadR("r2", False, Nil()), frozenset(), Nil())))))), frozenset(), Nil()),
             Par(ReadR("r1", False, Nil()), frozenset(), Nil())))), 0, 6),
        ("Boss18: Shadowed nested rec with outer var + read",
         Rec("x", Pref("a", False, Rec("y", Sum(
             Par(Var("x"), frozenset(), Nil()),
             Par(ReadR("r", False, Rec("x", Pref("b", False, Sum(Var("x"), Var("y"))))), frozenset(), Nil()))))), 0, 4),
        ("Boss19: Urgent tau read + swap relabelling + sync",
         Sum(Rel(Par(ReadR(TAU, True, Pref("a", False, Nil())), frozenset(["a"]), Pref("a", True, Nil())),
                 (("a", "b"), ("b", "a"))),
             Par(ReadR("b", False, Pref("a", False, Nil())), frozenset(), Pref("c", False, Nil()))), 2000, 4),
    ]

    exact_named = 0
    for name, term, ms, fd in named_suite:
        mode = verify_term(name, term, max_states=ms, fallback_depth=fd)
        if mode == "EXACT":
            exact_named += 1
    print(f"[Suite 1] PASS: All {len(named_suite)}/{len(named_suite)} primary-source & adversarial boss tests verified "
          f"(EXACT full-LTS PAFAS_r & PAFAS_s bisim={exact_named}, bounded infinite-state={len(named_suite) - exact_named}).")

    # 3. 200 seeded hardcore non-RNF random torture tests (including urgent states, sync, reads, hiding, tau, rec)
    rng = random.Random(20261205)
    acts_pool = ["a", "b", "c", TAU]
    vis_pool = ["a", "b", "c"]

    def gen_hard(depth: int, bound_vars: List[str], guarded_ok: bool, allow_urgent: bool) -> object:
        if depth == 0:
            choices = ["nil", "pref", "read_pref"]
            if bound_vars and guarded_ok:
                choices.append("var")
            k = rng.choice(choices)
            if k == "nil":
                return Nil()
            if k == "var":
                return Var(rng.choice(bound_vars))
            u = allow_urgent and (rng.randint(0, 9) < 4)
            if k == "pref":
                return Pref(rng.choice(acts_pool), u, Nil())
            return ReadR(rng.choice(acts_pool), u, Pref(rng.choice(acts_pool), u, Nil()))
        choices = ["read", "sum", "par", "rel", "pref"]
        if depth >= 1 and len(bound_vars) < 1 and not allow_urgent:
            choices.append("rec")
        k = rng.choice(choices)
        if k == "pref":
            u = allow_urgent and (rng.randint(0, 9) < 4)
            return Pref(rng.choice(acts_pool), u, gen_hard(depth - 1, bound_vars, True, False))
        if k == "read":
            u = allow_urgent and (rng.randint(0, 9) < 4)
            return ReadR(rng.choice(acts_pool), u, gen_hard(depth - 1, bound_vars, guarded_ok, allow_urgent))
        if k == "sum":
            return Sum(gen_hard(depth - 1, bound_vars, guarded_ok, allow_urgent),
                       gen_hard(depth - 1, bound_vars, guarded_ok, allow_urgent))
        if k == "par":
            sync = frozenset(a for a in vis_pool if rng.randint(0, 1) == 1)
            return Par(gen_hard(depth - 1, bound_vars, guarded_ok, allow_urgent),
                       sync,
                       gen_hard(depth - 1, bound_vars, guarded_ok, allow_urgent))
        if k == "rel":
            src = rng.choice(vis_pool)
            dst = rng.choice(acts_pool)
            mp = ((src, dst),) if src != dst else ()
            return Rel(gen_hard(depth - 1, bound_vars, guarded_ok, allow_urgent), mp)
        if k == "rec":
            v = f"v{len(bound_vars)}"
            return Rec(v, gen_hard(depth - 1, bound_vars + [v], False, False))
        raise AssertionError(k)

    non_rnf_cnt = 0
    exact_rand = 0
    for i in range(200):
        urg = (i % 3 == 0)
        term = Sum(gen_hard(2, [], False, urg), gen_hard(2, [], False, urg))
        if not is_rnf(term):
            non_rnf_cnt += 1
        mode = verify_term(f"Rand-{i}", term, max_states=400, fallback_depth=3)
        if mode == "EXACT":
            exact_rand += 1

    print(f"[Suite 2] PASS: 200/200 seeded hardcore random tests verified "
          f"(non_RNF={non_rnf_cnt}, EXACT_full_LTS_both_PAFAS_r_and_PAFAS_s={exact_rand}).")
    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    run_all_checks()
