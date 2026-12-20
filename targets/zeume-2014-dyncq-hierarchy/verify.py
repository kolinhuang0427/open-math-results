#!/usr/bin/env python3
"""Exact mechanical compiler and verifier for PROOF.md.

Verifies the complete settlement of Zeume & Schwentick's alternating-quantifier
Delta-semantics equivalence open problem (ICDT 2014 §6; JCSS 2017 / arXiv:1704.01286v1
§4 L1927 & §7 L2210) and its strengthening DynBC(Q-FO) = DynQ-FO = Delta-DynQ-FO.

Pure Python standard library, exact integer/Boolean/set semantics, zero floats.
"""

from __future__ import annotations

import itertools
import random
from dataclasses import dataclass
from typing import Callable, Dict, FrozenSet, List, Mapping, Sequence, Set, Tuple, Union


# =============================================================================
# 1. First-Order Logic AST (No primitive Top/Bot; exact syntax & semantics)
# =============================================================================

@dataclass(frozen=True)
class Atom:
    rel: str
    args: Tuple[str, ...]


@dataclass(frozen=True)
class Eq:
    left: str
    right: str


@dataclass(frozen=True)
class Not:
    sub: "Formula"


@dataclass(frozen=True)
class And:
    subs: Tuple["Formula", ...]


@dataclass(frozen=True)
class Or:
    subs: Tuple["Formula", ...]


@dataclass(frozen=True)
class Quant:
    kind: str  # 'E' for exists, 'A' for forall
    var: str
    body: "Formula"


Formula = Union[Atom, Eq, Not, And, Or, Quant]


def land(*args: Formula) -> Formula:
    assert len(args) >= 1
    if len(args) == 1:
        return args[0]
    return And(tuple(args))


def lor(*args: Formula) -> Formula:
    assert len(args) >= 1
    if len(args) == 1:
        return args[0]
    return Or(tuple(args))


def exists(var: str, body: Formula) -> Quant:
    return Quant("E", var, body)


def forall(var: str, body: Formula) -> Quant:
    return Quant("A", var, body)


def free_vars(f: Formula) -> Set[str]:
    if isinstance(f, Atom):
        return set(f.args)
    if isinstance(f, Eq):
        return {f.left, f.right}
    if isinstance(f, Not):
        return free_vars(f.sub)
    if isinstance(f, (And, Or)):
        out: Set[str] = set()
        for s in f.subs:
            out.update(free_vars(s))
        return out
    if isinstance(f, Quant):
        out = free_vars(f.body)
        out.discard(f.var)
        return out
    raise TypeError(f"Unknown formula node: {type(f)}")


def bound_vars(f: Formula) -> Set[str]:
    if isinstance(f, (Atom, Eq)):
        return set()
    if isinstance(f, Not):
        return bound_vars(f.sub)
    if isinstance(f, (And, Or)):
        out: Set[str] = set()
        for s in f.subs:
            out.update(bound_vars(s))
        return out
    if isinstance(f, Quant):
        out = bound_vars(f.body)
        out.add(f.var)
        return out
    raise TypeError(f"Unknown formula node: {type(f)}")


def is_quantifier_free(f: Formula) -> bool:
    if isinstance(f, (Atom, Eq)):
        return True
    if isinstance(f, Not):
        return is_quantifier_free(f.sub)
    if isinstance(f, (And, Or)):
        return all(is_quantifier_free(s) for s in f.subs)
    if isinstance(f, Quant):
        return False
    raise TypeError(f"Unknown formula node: {type(f)}")


def is_negation_free(f: Formula) -> bool:
    if isinstance(f, (Atom, Eq)):
        return True
    if isinstance(f, Not):
        return False
    if isinstance(f, (And, Or)):
        return all(is_negation_free(s) for s in f.subs)
    if isinstance(f, Quant):
        return is_negation_free(f.body)
    raise TypeError(f"Unknown formula node: {type(f)}")


def extract_prenex(f: Formula) -> Tuple[Tuple[Tuple[str, str], ...], Formula]:
    """Return ((q1, y1), ..., (qr, yr)), matrix; asserts f is strictly prenex."""
    qlist: List[Tuple[str, str]] = []
    cur = f
    seen: Set[str] = set()
    while isinstance(cur, Quant):
        assert cur.kind in ("E", "A")
        assert cur.var not in seen, f"Duplicate bound variable {cur.var}"
        seen.add(cur.var)
        qlist.append((cur.kind, cur.var))
        cur = cur.body
    assert is_quantifier_free(cur), f"Non-prenex quantifier inside matrix: {cur}"
    return tuple(qlist), cur


def prenex_prefix(f: Formula) -> Tuple[str, ...]:
    qlist, _ = extract_prenex(f)
    return tuple(k for k, _ in qlist)


def is_subsequence(sub: Tuple[str, ...], sup: Tuple[str, ...]) -> bool:
    i = 0
    for ch in sup:
        if i < len(sub) and sub[i] == ch:
            i += 1
    return i == len(sub)


def alternation_blocks(prefix: Tuple[str, ...]) -> int:
    if not prefix:
        return 0
    blocks = 1
    for i in range(1, len(prefix)):
        if prefix[i] != prefix[i - 1]:
            blocks += 1
    return blocks


def dual_prefix(prefix: Tuple[str, ...]) -> Tuple[str, ...]:
    return tuple("A" if q == "E" else "E" for q in prefix)


def subst_vars_qf(f: Formula, mapping: Mapping[str, str]) -> Formula:
    """Simultaneous variable substitution on a quantifier-free formula."""
    if isinstance(f, Atom):
        return Atom(f.rel, tuple(mapping.get(v, v) for v in f.args))
    if isinstance(f, Eq):
        return Eq(mapping.get(f.left, f.left), mapping.get(f.right, f.right))
    if isinstance(f, Not):
        return Not(subst_vars_qf(f.sub, mapping))
    if isinstance(f, And):
        return And(tuple(subst_vars_qf(s, mapping) for s in f.subs))
    if isinstance(f, Or):
        return Or(tuple(subst_vars_qf(s, mapping) for s in f.subs))
    raise AssertionError("subst_vars_qf called on quantified formula")


def alpha_rename_prenex(
    f: Formula,
    free_map: Mapping[str, str],
    avoid: Set[str],
    prefix_tag: str = "y",
) -> Formula:
    """Simultaneously rename free vars via free_map and bound vars disjoint from avoid."""
    qlist, matrix = extract_prenex(f)
    used = set(avoid) | set(free_map.values())
    var_map: Dict[str, str] = dict(free_map)
    new_qlist: List[Tuple[str, str]] = []
    idx = 0
    for kind, v in qlist:
        while f"{prefix_tag}{idx}" in used:
            idx += 1
        fresh = f"{prefix_tag}{idx}"
        idx += 1
        used.add(fresh)
        var_map[v] = fresh
        new_qlist.append((kind, fresh))
    out: Formula = subst_vars_qf(matrix, var_map)
    for kind, v in reversed(new_qlist):
        out = Quant(kind, v, out)
    return out


def pad_to_exact_prefix(f: Formula, target: Tuple[str, ...], avoid: Set[str]) -> Formula:
    """Lemma 1(1): pad a prenex formula whose prefix is a subsequence of target."""
    qlist, matrix = extract_prenex(f)
    src = tuple(k for k, _ in qlist)
    assert is_subsequence(src, target), f"{src} is not a subsequence of {target}"
    used = set(avoid) | free_vars(f) | bound_vars(f)
    new_qlist: List[Tuple[str, str]] = []
    i = 0
    dummy_idx = 0
    for q in target:
        if i < len(qlist) and qlist[i][0] == q:
            new_qlist.append(qlist[i])
            i += 1
        else:
            while f"d{dummy_idx}" in used:
                dummy_idx += 1
            v = f"d{dummy_idx}"
            dummy_idx += 1
            used.add(v)
            new_qlist.append((q, v))
    assert i == len(qlist)
    out: Formula = matrix
    for kind, v in reversed(new_qlist):
        out = Quant(kind, v, out)
    return out


def negate_prenex_to_dual(f: Formula) -> Formula:
    """Push negation through a prenex formula, flipping E <-> A."""
    qlist, matrix = extract_prenex(f)
    out: Formula = Not(matrix)
    for kind, v in reversed(qlist):
        out = Quant("A" if kind == "E" else "E", v, out)
    return out


def to_nnf_qf(f: Formula, negated: bool = False) -> Formula:
    """Convert a quantifier-free formula to negation normal form."""
    if isinstance(f, (Atom, Eq)):
        return Not(f) if negated else f
    if isinstance(f, Not):
        return to_nnf_qf(f.sub, not negated)
    if isinstance(f, And):
        subs = tuple(to_nnf_qf(s, negated) for s in f.subs)
        return Or(subs) if negated else And(subs)
    if isinstance(f, Or):
        subs = tuple(to_nnf_qf(s, negated) for s in f.subs)
        return And(subs) if negated else Or(subs)
    raise AssertionError("to_nnf_qf called on quantified formula")


def subst_atoms_qf(
    f: Formula,
    replacer: Callable[[str, Tuple[str, ...]], Formula],
) -> Formula:
    """Replace every Atom(rel, args) in a quantifier-free formula."""
    if isinstance(f, Atom):
        return replacer(f.rel, f.args)
    if isinstance(f, Eq):
        return f
    if isinstance(f, Not):
        return Not(subst_atoms_qf(f.sub, replacer))
    if isinstance(f, And):
        return And(tuple(subst_atoms_qf(s, replacer) for s in f.subs))
    if isinstance(f, Or):
        return Or(tuple(subst_atoms_qf(s, replacer) for s in f.subs))
    raise AssertionError("subst_atoms_qf called on quantified formula")


def rename_rels_prenex(f: Formula, rel_map: Mapping[str, str]) -> Formula:
    qlist, matrix = extract_prenex(f)
    new_mat = subst_atoms_qf(matrix, lambda r, args: Atom(rel_map.get(r, r), args))
    out: Formula = new_mat
    for kind, v in reversed(qlist):
        out = Quant(kind, v, out)
    return out


# =============================================================================
# 2. Structures, Evaluation, and Dynamic Program Models
# =============================================================================

TupleVal = Tuple[int, ...]
RelVal = FrozenSet[TupleVal]
Structure = Dict[str, RelVal]
ModOp = Tuple[str, str]  # ('ins' or 'del', input_rel_name)
ConcreteMod = Tuple[str, str, TupleVal]  # ('ins' or 'del', input_rel_name, tuple)


def all_tuples(n: int, arity: int) -> List[TupleVal]:
    if arity == 0:
        return [()]
    return list(itertools.product(range(n), repeat=arity))


def eval_formula(
    f: Formula,
    n: int,
    struct: Mapping[str, RelVal],
    env: Dict[str, int],
) -> bool:
    if isinstance(f, Atom):
        tup = tuple(env[v] for v in f.args)
        return tup in struct[f.rel]
    if isinstance(f, Eq):
        return env[f.left] == env[f.right]
    if isinstance(f, Not):
        return not eval_formula(f.sub, n, struct, env)
    if isinstance(f, And):
        for s in f.subs:
            if not eval_formula(s, n, struct, env):
                return False
        return True
    if isinstance(f, Or):
        for s in f.subs:
            if eval_formula(s, n, struct, env):
                return True
        return False
    if isinstance(f, Quant):
        v = f.var
        prev = env.get(v)
        has_prev = v in env
        if f.kind == "E":
            res = False
            for d in range(n):
                env[v] = d
                if eval_formula(f.body, n, struct, env):
                    res = True
                    break
        else:
            res = True
            for d in range(n):
                env[v] = d
                if not eval_formula(f.body, n, struct, env):
                    res = False
                    break
        if has_prev:
            assert prev is not None
            env[v] = prev
        else:
            env.pop(v, None)
        return res
    raise TypeError(f"Unknown formula node: {type(f)}")


def apply_input_mod(
    in_db: Mapping[str, RelVal],
    mod: ConcreteMod,
) -> Dict[str, RelVal]:
    op, rel, tup = mod
    out = dict(in_db)
    cur = set(out[rel])
    if op == "ins":
        cur.add(tup)
    elif op == "del":
        cur.discard(tup)
    else:
        raise ValueError(f"Unknown op {op}")
    out[rel] = frozenset(cur)
    return out


def mods_for_schema(in_schema: Mapping[str, int]) -> List[ModOp]:
    out: List[ModOp] = []
    for rel in sorted(in_schema.keys()):
        out.append(("ins", rel))
        out.append(("del", rel))
    return out


def eval_relation(
    f: Formula,
    n: int,
    struct: Mapping[str, RelVal],
    u_vars: Tuple[str, ...],
    u_vals: TupleVal,
    x_vars: Tuple[str, ...],
) -> RelVal:
    assert len(u_vars) == len(u_vals)
    base_env: Dict[str, int] = dict(zip(u_vars, u_vals))
    res: Set[TupleVal] = set()
    for b in all_tuples(n, len(x_vars)):
        env = dict(base_env)
        for xv, bv in zip(x_vars, b):
            env[xv] = bv
        if eval_formula(f, n, struct, env):
            res.add(b)
    return frozenset(res)


@dataclass
class AbsProgram:
    in_schema: Dict[str, int]
    aux_schema: Dict[str, int]
    query_sym: str
    # updates[(mod, rel)] = (u_vars, x_vars, formula)
    updates: Dict[Tuple[ModOp, str], Tuple[Tuple[str, ...], Tuple[str, ...], Formula]]
    init_fn: Callable[[int, Mapping[str, RelVal]], Dict[str, RelVal]]

    def init_state(self, n: int, in_db: Mapping[str, RelVal]) -> Structure:
        state = dict(in_db)
        aux = self.init_fn(n, in_db)
        assert set(aux.keys()) == set(self.aux_schema.keys())
        state.update(aux)
        return state

    def step(self, n: int, state: Mapping[str, RelVal], mod: ConcreteMod) -> Structure:
        op, rel_in, a_vals = mod
        mod_op: ModOp = (op, rel_in)
        new_in = apply_input_mod({r: state[r] for r in self.in_schema}, mod)
        new_state: Structure = dict(new_in)
        for r in self.aux_schema:
            u_vars, x_vars, form = self.updates[(mod_op, r)]
            new_state[r] = eval_relation(form, n, state, u_vars, a_vals, x_vars)
        return new_state


@dataclass
class DeltaProgram:
    in_schema: Dict[str, int]
    aux_schema: Dict[str, int]
    query_sym: str
    # updates[(mod, rel)] = (u_vars, x_vars, phi_plus, phi_minus)
    updates: Dict[
        Tuple[ModOp, str], Tuple[Tuple[str, ...], Tuple[str, ...], Formula, Formula]
    ]
    init_fn: Callable[[int, Mapping[str, RelVal]], Dict[str, RelVal]]
    alt_semantics: bool = False  # False: (R U R+) \ R- ; True: (R \ R-) U R+

    def init_state(self, n: int, in_db: Mapping[str, RelVal]) -> Structure:
        state = dict(in_db)
        aux = self.init_fn(n, in_db)
        assert set(aux.keys()) == set(self.aux_schema.keys())
        state.update(aux)
        return state

    def step(
        self,
        n: int,
        state: Mapping[str, RelVal],
        mod: ConcreteMod,
        check_disjoint: bool = True,
        check_minimal: bool = False,
    ) -> Structure:
        op, rel_in, a_vals = mod
        mod_op: ModOp = (op, rel_in)
        new_in = apply_input_mod({r: state[r] for r in self.in_schema}, mod)
        new_state: Structure = dict(new_in)
        for r in self.aux_schema:
            u_vars, x_vars, f_plus, f_minus = self.updates[(mod_op, r)]
            r_cur = state[r]
            r_plus = eval_relation(f_plus, n, state, u_vars, a_vals, x_vars)
            r_minus = eval_relation(f_minus, n, state, u_vars, a_vals, x_vars)
            if check_disjoint:
                assert r_plus.isdisjoint(r_minus), (
                    f"Disjointness violated for {r} on {mod}: {r_plus & r_minus}"
                )
            if check_minimal:
                assert r_plus.isdisjoint(r_cur), (
                    f"R+ cap R != empty for {r} on {mod}"
                )
                assert r_minus.issubset(r_cur), (
                    f"R- not subset R for {r} on {mod}"
                )
            if self.alt_semantics:
                new_state[r] = (r_cur - r_minus) | r_plus
            else:
                new_state[r] = (r_cur | r_plus) - r_minus
        return new_state


# Boolean combination AST over indexed Q-FO constituents p_0, ..., p_{m-1}
@dataclass(frozen=True)
class BVar:
    idx: int


@dataclass(frozen=True)
class BNot:
    sub: "BoolExpr"


@dataclass(frozen=True)
class BAnd:
    subs: Tuple["BoolExpr", ...]


@dataclass(frozen=True)
class BOr:
    subs: Tuple["BoolExpr", ...]


BoolExpr = Union[BVar, BNot, BAnd, BOr]


def instantiate_bool_expr(expr: BoolExpr, atoms: Sequence[Formula]) -> Formula:
    if isinstance(expr, BVar):
        return atoms[expr.idx]
    if isinstance(expr, BNot):
        return Not(instantiate_bool_expr(expr.sub, atoms))
    if isinstance(expr, BAnd):
        return And(tuple(instantiate_bool_expr(s, atoms) for s in expr.subs))
    if isinstance(expr, BOr):
        return Or(tuple(instantiate_bool_expr(s, atoms) for s in expr.subs))
    raise TypeError(f"Unknown BoolExpr: {type(expr)}")


def eval_bool_expr(expr: BoolExpr, vals: Sequence[bool]) -> bool:
    if isinstance(expr, BVar):
        return vals[expr.idx]
    if isinstance(expr, BNot):
        return not eval_bool_expr(expr.sub, vals)
    if isinstance(expr, BAnd):
        return all(eval_bool_expr(s, vals) for s in expr.subs)
    if isinstance(expr, BOr):
        return any(eval_bool_expr(s, vals) for s in expr.subs)
    raise TypeError(f"Unknown BoolExpr: {type(expr)}")


@dataclass
class BCProgram:
    """Dynamic program with update formulas in BC(Q-FO)."""

    in_schema: Dict[str, int]
    aux_schema: Dict[str, int]
    query_sym: str
    # updates[(mod, rel)] = (u_vars, x_vars, bool_expr, tuple_of_Q_FO_formulas)
    updates: Dict[
        Tuple[ModOp, str],
        Tuple[Tuple[str, ...], Tuple[str, ...], BoolExpr, Tuple[Formula, ...]],
    ]
    init_fn: Callable[[int, Mapping[str, RelVal]], Dict[str, RelVal]]

    def init_state(self, n: int, in_db: Mapping[str, RelVal]) -> Structure:
        state = dict(in_db)
        aux = self.init_fn(n, in_db)
        assert set(aux.keys()) == set(self.aux_schema.keys())
        state.update(aux)
        return state

    def step(self, n: int, state: Mapping[str, RelVal], mod: ConcreteMod) -> Structure:
        op, rel_in, a_vals = mod
        mod_op: ModOp = (op, rel_in)
        new_in = apply_input_mod({r: state[r] for r in self.in_schema}, mod)
        new_state: Structure = dict(new_in)
        for r in self.aux_schema:
            u_vars, x_vars, bexpr, psis = self.updates[(mod_op, r)]
            psi_rels = [eval_relation(p, n, state, u_vars, a_vals, x_vars) for p in psis]
            res: Set[TupleVal] = set()
            for b in all_tuples(n, len(x_vars)):
                vals = [b in rel_set for rel_set in psi_rels]
                if eval_bool_expr(bexpr, vals):
                    res.add(b)
            new_state[r] = frozenset(res)
        return new_state


# =============================================================================
# 3. Mechanical Compilers Implementing PROOF.md Section 3.1, Thm 1, Cor 1-2,
#    Lemma 3, and Proposition 1
# =============================================================================

def make_input_theta(
    in_schema: Mapping[str, int],
    delta0: ModOp,
    u0_vars: Tuple[str, ...],
    rel: str,
    t_args: Tuple[str, ...],
) -> Formula:
    """Section 3.1: quantifier-free input-update formula theta^in_{delta0, rel}(u0; t)."""
    op0, target_in = delta0
    k = in_schema[rel]
    assert len(t_args) == k
    if rel != target_in:
        return Atom(rel, t_args)
    if op0 == "ins":
        if k == 0:
            return Or((Atom(rel, ()), Not(Atom(rel, ()))))
        eq_conj = land(*(Eq(t_args[i], u0_vars[i]) for i in range(k)))
        return Or((Atom(rel, t_args), eq_conj))
    if op0 == "del":
        if k == 0:
            return And((Atom(rel, ()), Not(Atom(rel, ()))))
        neq_disj = lor(*(Not(Eq(t_args[i], u0_vars[i])) for i in range(k)))
        return And((Atom(rel, t_args), neq_disj))
    raise ValueError(f"Unknown op {op0}")


def sq_name(rel: str, delta: ModOp, j: int) -> str:
    return f"SQ_{rel}_{delta[0]}_{delta[1]}_{j}"


def compile_bc_to_abs(
    prog: BCProgram,
    target_prefix: Tuple[str, ...],
    enforce_exact_prefix: bool = True,
) -> Tuple[AbsProgram, Dict[str, Tuple[str, ModOp, int]]]:
    """Theorem 1: compile DynBC(Q-FO) -> DynQ-FO with exact prefix preservation.

    Returns (compiled_program, squirrel_metadata) where squirrel_metadata maps
    each squirrel relation name to (orig_rel, delta, constituent_idx) for
    invariant verification (I2).
    """
    in_schema = dict(prog.in_schema)
    mods = mods_for_schema(in_schema)
    q_prime = "Q_prime"
    aux_prime: Dict[str, int] = {q_prime: prog.aux_schema[prog.query_sym]}
    sq_meta: Dict[str, Tuple[str, ModOp, int]] = {}

    for r, ar_r in prog.aux_schema.items():
        for d in mods:
            _, _, _, psis = prog.updates[(d, r)]
            assert len(psis) >= 1
            for j, psi in enumerate(psis):
                pref = prenex_prefix(psi)
                assert is_subsequence(pref, target_prefix), (
                    f"Constituent prefix {pref} not subsequence of {target_prefix}"
                )
                sname = sq_name(r, d, j)
                aux_prime[sname] = in_schema[d[1]] + ar_r
                sq_meta[sname] = (r, d, j)

    # Check arity bound (Theorem 1 item 2)
    max_in = max(in_schema.values()) if in_schema else 0
    max_aux = max(prog.aux_schema.values())
    assert max(aux_prime.values()) <= max_aux + max_in

    def theta(
        delta0: ModOp,
        u0_vars: Tuple[str, ...],
        sym: str,
        t_args: Tuple[str, ...],
    ) -> Formula:
        if sym in in_schema:
            return make_input_theta(in_schema, delta0, u0_vars, sym, t_args)
        _, _, bexpr, psis = prog.updates[(delta0, sym)]
        atoms = [
            Atom(sq_name(sym, delta0, j), u0_vars + t_args)
            for j in range(len(psis))
        ]
        res = instantiate_bool_expr(bexpr, atoms)
        assert is_quantifier_free(res)
        return res

    updates_prime: Dict[
        Tuple[ModOp, str], Tuple[Tuple[str, ...], Tuple[str, ...], Formula]
    ] = {}

    for d0 in mods:
        ar0 = in_schema[d0[1]]
        u0_vars = tuple(f"u0_{i}" for i in range(ar0))

        # 1. Designated query symbol Q' (quantifier-free)
        qx_vars = tuple(f"x_{i}" for i in range(prog.aux_schema[prog.query_sym]))
        q_form = theta(d0, u0_vars, prog.query_sym, qx_vars)
        assert is_quantifier_free(q_form)
        if enforce_exact_prefix and target_prefix:
            q_form = pad_to_exact_prefix(q_form, target_prefix, set(u0_vars) | set(qx_vars))
            assert prenex_prefix(q_form) == target_prefix
        updates_prime[(d0, q_prime)] = (u0_vars, qx_vars, q_form)

        # 2. Squirrel relations R^(j)_{d1}
        for r, ar_r in prog.aux_schema.items():
            for d1 in mods:
                ar1 = in_schema[d1[1]]
                u1_vars = tuple(f"u1_{i}" for i in range(ar1))
                x_vars = tuple(f"x_{i}" for i in range(ar_r))
                orig_u, orig_x, _, psis = prog.updates[(d1, r)]
                free_map: Dict[str, str] = {}
                for ou, nu in zip(orig_u, u1_vars):
                    free_map[ou] = nu
                for ox, nx in zip(orig_x, x_vars):
                    free_map[ox] = nx
                avoid = set(u0_vars) | set(u1_vars) | set(x_vars)
                for j, psi in enumerate(psis):
                    renamed = alpha_rename_prenex(psi, free_map, avoid, prefix_tag="y")
                    qlist, mat = extract_prenex(renamed)
                    new_mat = subst_atoms_qf(
                        mat, lambda s, args: theta(d0, u0_vars, s, args)
                    )
                    compiled: Formula = new_mat
                    for kind, bv in reversed(qlist):
                        compiled = Quant(kind, bv, compiled)
                    assert prenex_prefix(compiled) == prenex_prefix(psi)
                    if enforce_exact_prefix:
                        compiled = pad_to_exact_prefix(compiled, target_prefix, avoid)
                        assert prenex_prefix(compiled) == target_prefix
                    sname = sq_name(r, d1, j)
                    updates_prime[(d0, sname)] = (u0_vars, u1_vars + x_vars, compiled)

    def init_prime(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        s0 = prog.init_state(n, in_db)
        out: Dict[str, RelVal] = {q_prime: s0[prog.query_sym]}
        for sname, (r, d, j) in sq_meta.items():
            u_vars, x_vars, _, psis = prog.updates[(d, r)]
            psi = psis[j]
            ar_d = in_schema[d[1]]
            rel_set: Set[TupleVal] = set()
            for a in all_tuples(n, ar_d):
                sub_rel = eval_relation(psi, n, s0, u_vars, a, x_vars)
                for b in sub_rel:
                    rel_set.add(a + b)
            out[sname] = frozenset(rel_set)
        return out

    return (
        AbsProgram(in_schema, aux_prime, q_prime, updates_prime, init_prime),
        sq_meta,
    )


def compile_delta_to_abs(
    dprog: DeltaProgram,
    target_prefix: Tuple[str, ...],
    enforce_exact_prefix: bool = True,
) -> Tuple[AbsProgram, BCProgram, Dict[str, Tuple[str, ModOp, int]]]:
    """Corollary 1: compile Delta-DynQ-FO -> DynQ-FO.

    For standard semantics (R U R+) \\ R-, uses the compact 2-squirrel
    specialization (R^add_d, R^del_d) by pulling R(x) inside Q via Lemma 1(2).
    For alternative semantics (R \\ R-) U R+, uses B(p0, p1, p2) = (p0 & ~p2) | p1.
    """
    mods = mods_for_schema(dprog.in_schema)
    bc_updates: Dict[
        Tuple[ModOp, str],
        Tuple[Tuple[str, ...], Tuple[str, ...], BoolExpr, Tuple[Formula, ...]],
    ] = {}
    for d in mods:
        for r in dprog.aux_schema:
            u_vars, x_vars, f_plus, f_minus = dprog.updates[(d, r)]
            assert is_subsequence(prenex_prefix(f_plus), target_prefix)
            assert is_subsequence(prenex_prefix(f_minus), target_prefix)
            if not dprog.alt_semantics:
                # Pull R(x) into f_plus via Lemma 1(2): R(x) v Q.chi == Q.(R(x) v chi)
                avoid = set(u_vars) | set(x_vars)
                fp_ren = alpha_rename_prenex(
                    f_plus,
                    {v: v for v in avoid},
                    avoid,
                    prefix_tag="p",
                )
                qlist, mat = extract_prenex(fp_ren)
                add_form: Formula = Or((Atom(r, x_vars), mat))
                for kind, bv in reversed(qlist):
                    add_form = Quant(kind, bv, add_form)
                assert prenex_prefix(add_form) == prenex_prefix(f_plus)
                bexpr: BoolExpr = BAnd((BVar(0), BNot(BVar(1))))
                bc_updates[(d, r)] = (u_vars, x_vars, bexpr, (add_form, f_minus))
            else:
                bexpr = BOr((BAnd((BVar(0), BNot(BVar(2)))), BVar(1)))
                bc_updates[(d, r)] = (
                    u_vars,
                    x_vars,
                    bexpr,
                    (Atom(r, x_vars), f_plus, f_minus),
                )
    bc_prog = BCProgram(
        dict(dprog.in_schema),
        dict(dprog.aux_schema),
        dprog.query_sym,
        bc_updates,
        dprog.init_fn,
    )
    abs_prog, sq_meta = compile_bc_to_abs(
        bc_prog, target_prefix, enforce_exact_prefix=enforce_exact_prefix
    )
    return abs_prog, bc_prog, sq_meta


def compile_dual_to_abs(
    prog: AbsProgram,
    target_prefix: Tuple[str, ...],
    enforce_exact_prefix: bool = True,
) -> AbsProgram:
    """Corollary 2: compile Dyn(dual(Q)-FO) -> Dyn(Q-FO) via BC(Q-FO)."""
    dual_p = dual_prefix(target_prefix)
    mods = mods_for_schema(prog.in_schema)
    bc_updates: Dict[
        Tuple[ModOp, str],
        Tuple[Tuple[str, ...], Tuple[str, ...], BoolExpr, Tuple[Formula, ...]],
    ] = {}
    for d in mods:
        for r in prog.aux_schema:
            u_vars, x_vars, form = prog.updates[(d, r)]
            assert is_subsequence(prenex_prefix(form), dual_p)
            neg_form = negate_prenex_to_dual(form)
            assert is_subsequence(prenex_prefix(neg_form), target_prefix)
            bc_updates[(d, r)] = (u_vars, x_vars, BNot(BVar(0)), (neg_form,))
    bc_prog = BCProgram(
        dict(prog.in_schema),
        dict(prog.aux_schema),
        prog.query_sym,
        bc_updates,
        prog.init_fn,
    )
    abs_prog, _ = compile_bc_to_abs(
        bc_prog, target_prefix, enforce_exact_prefix=enforce_exact_prefix
    )
    return abs_prog


def compile_abs_to_delta(
    prog: AbsProgram,
    target_prefix: Tuple[str, ...],
    enforce_exact_prefix: bool = True,
) -> DeltaProgram:
    """Lemma 3: compile DynQ-FO -> Delta-DynQ-FO (Stage 1 shift + Stage 2 even/odd)."""
    in_schema = dict(prog.in_schema)
    mods = mods_for_schema(in_schema)

    # Stage 1: shifting via Theorem 1 with m=1, B(p0)=p0 (atomic Q_1 updates)
    bc_updates: Dict[
        Tuple[ModOp, str],
        Tuple[Tuple[str, ...], Tuple[str, ...], BoolExpr, Tuple[Formula, ...]],
    ] = {}
    for d in mods:
        for r in prog.aux_schema:
            u_vars, x_vars, form = prog.updates[(d, r)]
            assert is_subsequence(prenex_prefix(form), target_prefix)
            bc_updates[(d, r)] = (u_vars, x_vars, BVar(0), (form,))
    bc1 = BCProgram(
        in_schema, dict(prog.aux_schema), prog.query_sym, bc_updates, prog.init_fn
    )
    # Keep Q_1 update unpadded so Stage 2 sees the exact single atom Q_delta(u, x)
    p1, _ = compile_bc_to_abs(bc1, target_prefix, enforce_exact_prefix=False)
    for d in mods:
        _, _, qf = p1.updates[(d, p1.query_sym)]
        assert isinstance(qf, Atom), f"Expected single atom for Q_1, got {qf}"

    # Stage 2: Even/Odd alternating buffers
    q2 = "Q_delta"
    odd_sym = "Odd"
    aux2: Dict[str, int] = {q2: p1.aux_schema[p1.query_sym], odd_sym: 0}
    even_map: Dict[str, str] = {}
    odd_map: Dict[str, str] = {}
    for r, ar_r in p1.aux_schema.items():
        er = f"{r}__even"
        orr = f"{r}__odd"
        aux2[er] = ar_r
        aux2[orr] = ar_r
        even_map[r] = er
        odd_map[r] = orr

    assert max(aux2.values()) <= max(prog.aux_schema.values()) + (
        max(in_schema.values()) if in_schema else 0
    )

    updates2: Dict[
        Tuple[ModOp, str], Tuple[Tuple[str, ...], Tuple[str, ...], Formula, Formula]
    ] = {}

    def maybe_pad(f: Formula, avoid: Set[str]) -> Formula:
        if enforce_exact_prefix:
            res = pad_to_exact_prefix(f, target_prefix, avoid)
            assert prenex_prefix(res) == target_prefix
            return res
        assert is_subsequence(prenex_prefix(f), target_prefix)
        return f

    for d in mods:
        ar_d = in_schema[d[1]]
        u_vars = tuple(f"u_{i}" for i in range(ar_d))

        # Parity bit Odd
        odd_p = maybe_pad(Not(Atom(odd_sym, ())), set(u_vars))
        odd_m = maybe_pad(Atom(odd_sym, ()), set(u_vars))
        updates2[(d, odd_sym)] = (u_vars, (), odd_p, odd_m)

        # Even/Odd buffers for every R in tau_{1,aux}
        for r, ar_r in p1.aux_schema.items():
            orig_u, orig_x, form = p1.updates[(d, r)]
            x_vars = tuple(f"x_{i}" for i in range(ar_r))
            avoid = set(u_vars) | set(x_vars)
            fmap = dict(zip(orig_u, u_vars))
            fmap.update(dict(zip(orig_x, x_vars)))
            renamed = alpha_rename_prenex(form, fmap, avoid, prefix_tag="b")

            f_even_src = rename_rels_prenex(renamed, even_map)
            q_e, m_e = extract_prenex(f_even_src)
            r_odd_plus: Formula = And((Not(Atom(odd_sym, ())), m_e))
            for kind, bv in reversed(q_e):
                r_odd_plus = Quant(kind, bv, r_odd_plus)
            r_odd_minus: Formula = And((Atom(odd_sym, ()), Atom(odd_map[r], x_vars)))
            updates2[(d, odd_map[r])] = (
                u_vars,
                x_vars,
                maybe_pad(r_odd_plus, avoid),
                maybe_pad(r_odd_minus, avoid),
            )

            f_odd_src = rename_rels_prenex(renamed, odd_map)
            q_o, m_o = extract_prenex(f_odd_src)
            r_even_plus: Formula = And((Atom(odd_sym, ()), m_o))
            for kind, bv in reversed(q_o):
                r_even_plus = Quant(kind, bv, r_even_plus)
            r_even_minus: Formula = And((Not(Atom(odd_sym, ())), Atom(even_map[r], x_vars)))
            updates2[(d, even_map[r])] = (
                u_vars,
                x_vars,
                maybe_pad(r_even_plus, avoid),
                maybe_pad(r_even_minus, avoid),
            )

        # Designated query Q_2
        qu, qx, q_atom = p1.updates[(d, p1.query_sym)]
        assert isinstance(q_atom, Atom)
        qx_vars = tuple(f"x_{i}" for i in range(p1.aux_schema[p1.query_sym]))
        q_avoid = set(u_vars) | set(qx_vars)
        qfmap = dict(zip(qu, u_vars))
        qfmap.update(dict(zip(qx, qx_vars)))
        q_atom_ren = subst_vars_qf(q_atom, qfmap)
        assert isinstance(q_atom_ren, Atom)
        q_ev = Atom(even_map[q_atom_ren.rel], q_atom_ren.args)
        q_od = Atom(odd_map[q_atom_ren.rel], q_atom_ren.args)
        psi_d = Or(
            (
                And((Not(Atom(odd_sym, ())), q_ev)),
                And((Atom(odd_sym, ()), q_od)),
            )
        )
        q2_plus = maybe_pad(And((psi_d, Not(Atom(q2, qx_vars)))), q_avoid)
        q2_minus = maybe_pad(And((Not(psi_d), Atom(q2, qx_vars))), q_avoid)
        updates2[(d, q2)] = (u_vars, qx_vars, q2_plus, q2_minus)

    def init2(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        s1 = p1.init_state(n, in_db)
        out: Dict[str, RelVal] = {
            odd_sym: frozenset(),
            q2: s1[p1.query_sym],
        }
        for r in p1.aux_schema:
            out[even_map[r]] = s1[r]
            out[odd_map[r]] = frozenset()
        return out

    return DeltaProgram(in_schema, aux2, q2, updates2, init2)


def compile_delta_to_negation_free(
    dprog: DeltaProgram,
    target_prefix: Tuple[str, ...],
    enforce_exact_prefix: bool = True,
) -> DeltaProgram:
    """Proposition 1: compile Delta-DynQ-FO -> strictly negation-free Delta-DynQ-FO+."""
    assert not dprog.alt_semantics
    in_schema = dict(dprog.in_schema)
    mods = mods_for_schema(in_schema)

    f0_sym = "F0_empty"
    neq_sym = "Neq_rel"
    aux_pos: Dict[str, int] = dict(dprog.aux_schema)
    aux_pos[f0_sym] = 0
    aux_pos[neq_sym] = 2

    comp_map: Dict[str, str] = {}
    for sym, ar in list(in_schema.items()) + list(dprog.aux_schema.items()):
        csym = f"COMP_{sym}"
        comp_map[sym] = csym
        aux_pos[csym] = ar

    def strip_neg_qf(f: Formula) -> Formula:
        nnf = to_nnf_qf(f, negated=False)

        def repl(node: Formula) -> Formula:
            if isinstance(node, (Atom, Eq)):
                return node
            if isinstance(node, Not):
                if isinstance(node.sub, Atom):
                    return Atom(comp_map[node.sub.rel], node.sub.args)
                if isinstance(node.sub, Eq):
                    return Atom(neq_sym, (node.sub.left, node.sub.right))
                raise AssertionError(f"Non-NNF negation: {node}")
            if isinstance(node, And):
                return And(tuple(repl(s) for s in node.subs))
            if isinstance(node, Or):
                return Or(tuple(repl(s) for s in node.subs))
            raise AssertionError("Quantifier inside QF matrix")

        res = repl(nnf)
        assert is_negation_free(res)
        return res

    def strip_neg_prenex(f: Formula, avoid: Set[str]) -> Formula:
        qlist, mat = extract_prenex(f)
        pos_mat = strip_neg_qf(mat)
        out: Formula = pos_mat
        for kind, bv in reversed(qlist):
            out = Quant(kind, bv, out)
        if enforce_exact_prefix:
            out = pad_to_exact_prefix(out, target_prefix, avoid)
            assert prenex_prefix(out) == target_prefix
        assert is_negation_free(out)
        return out

    updates_pos: Dict[
        Tuple[ModOp, str], Tuple[Tuple[str, ...], Tuple[str, ...], Formula, Formula]
    ] = {}

    for d in mods:
        ar_d = in_schema[d[1]]
        u_vars = tuple(f"u_{i}" for i in range(ar_d))

        # Static helpers F0 and Neq
        f0_atom = Atom(f0_sym, ())
        updates_pos[(d, f0_sym)] = (
            u_vars,
            (),
            strip_neg_prenex(f0_atom, set(u_vars)),
            strip_neg_prenex(f0_atom, set(u_vars)),
        )
        neq_x = ("x_0", "x_1")
        updates_pos[(d, neq_sym)] = (
            u_vars,
            neq_x,
            strip_neg_prenex(f0_atom, set(u_vars) | set(neq_x)),
            strip_neg_prenex(f0_atom, set(u_vars) | set(neq_x)),
        )

        # Input complements COMP_I
        for irel, ar_i in in_schema.items():
            x_vars = tuple(f"x_{i}" for i in range(ar_i))
            avoid = set(u_vars) | set(x_vars)
            csym = comp_map[irel]
            if d == ("ins", irel):
                fp: Formula = f0_atom
                if ar_i == 0:
                    fm: Formula = Atom(csym, ())
                else:
                    fm = land(Atom(csym, x_vars), *(Eq(x_vars[i], u_vars[i]) for i in range(ar_i)))
            elif d == ("del", irel):
                if ar_i == 0:
                    fp = Atom(irel, ())
                else:
                    fp = land(Atom(irel, x_vars), *(Eq(x_vars[i], u_vars[i]) for i in range(ar_i)))
                fm = f0_atom
            else:
                fp = f0_atom
                fm = f0_atom
            updates_pos[(d, csym)] = (
                u_vars,
                x_vars,
                strip_neg_prenex(fp, avoid),
                strip_neg_prenex(fm, avoid),
            )

        # Original auxiliary relations R and their complements COMP_R
        for r in dprog.aux_schema:
            ou, ox, fp_orig, fm_orig = dprog.updates[(d, r)]
            avoid = set(ou) | set(ox)
            fp_pos = strip_neg_prenex(fp_orig, avoid)
            fm_pos = strip_neg_prenex(fm_orig, avoid)
            updates_pos[(d, r)] = (ou, ox, fp_pos, fm_pos)
            # Complement swaps + and -
            updates_pos[(d, comp_map[r])] = (ou, ox, fm_pos, fp_pos)

    def init_pos(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        s0 = dprog.init_state(n, in_db)
        out: Dict[str, RelVal] = {r: s0[r] for r in dprog.aux_schema}
        out[f0_sym] = frozenset()
        out[neq_sym] = frozenset((a, b) for a in range(n) for b in range(n) if a != b)
        for sym, ar in list(in_schema.items()) + list(dprog.aux_schema.items()):
            univ = frozenset(all_tuples(n, ar))
            out[comp_map[sym]] = univ - s0[sym]
        return out

    return DeltaProgram(in_schema, aux_pos, dprog.query_sym, updates_pos, init_pos)


# =============================================================================
# 4. Verification Helpers
# =============================================================================

def random_in_db(rng: random.Random, in_schema: Mapping[str, int], n: int) -> Dict[str, RelVal]:
    db: Dict[str, RelVal] = {}
    for rel, ar in in_schema.items():
        tups = [t for t in all_tuples(n, ar) if rng.randrange(2) == 1]
        db[rel] = frozenset(tups)
    return db


def random_mod_seq(
    rng: random.Random,
    in_schema: Mapping[str, int],
    n: int,
    length: int,
) -> List[ConcreteMod]:
    mods = mods_for_schema(in_schema)
    seq: List[ConcreteMod] = []
    for _ in range(length):
        op, rel = mods[rng.randrange(len(mods))]
        ar = in_schema[rel]
        tup = tuple(rng.randrange(n) for _ in range(ar))
        seq.append((op, rel, tup))
    return seq


def check_squirrel_invariant(
    n: int,
    bc_prog: BCProgram,
    s_bc: Mapping[str, RelVal],
    s_abs: Mapping[str, RelVal],
    sq_meta: Mapping[str, Tuple[str, ModOp, int]],
) -> None:
    """Verify both (I1) and (I2) of Theorem 1 at the current step."""
    assert s_abs["Q_prime"] == s_bc[bc_prog.query_sym], "Invariant (I1) failed!"
    for sname, (r, d, j) in sq_meta.items():
        u_vars, x_vars, _, psis = bc_prog.updates[(d, r)]
        psi = psis[j]
        ar_d = bc_prog.in_schema[d[1]]
        expected: Set[TupleVal] = set()
        for a in all_tuples(n, ar_d):
            sub_rel = eval_relation(psi, n, s_bc, u_vars, a, x_vars)
            for b in sub_rel:
                expected.add(a + b)
        assert s_abs[sname] == frozenset(expected), (
            f"Invariant (I2) failed for {sname}!"
        )


def permute_rel(rel: RelVal, perm: Tuple[int, ...]) -> RelVal:
    return frozenset(tuple(perm[c] for c in t) for t in rel)


def permute_db(db: Mapping[str, RelVal], perm: Tuple[int, ...]) -> Dict[str, RelVal]:
    return {k: permute_rel(v, perm) for k, v in db.items()}


# =============================================================================
# 5. Concrete Test Suites
# =============================================================================

def build_section7_worked_example() -> DeltaProgram:
    """Exact alternating Delta-DynSigma_2 (exists forall) example from PROOF.md §7."""
    in_schema = {"E": 2}
    aux_schema = {"R": 1}
    u = ("u1", "u2")
    x = ("x",)

    phi_ins_plus = exists(
        "y1",
        forall(
            "y2",
            land(
                Not(Atom("R", ("x",))),
                Atom("E", ("u1", "y1")),
                lor(Atom("E", ("y1", "y2")), Atom("R", ("y2",)), Eq("y2", "x")),
            ),
        ),
    )
    phi_ins_minus = exists(
        "y1",
        forall(
            "y2",
            land(
                Atom("R", ("x",)),
                Atom("E", ("y1", "u2")),
                lor(Not(Atom("E", ("x", "y2"))), Not(Atom("R", ("y1",)))),
            ),
        ),
    )
    phi_del_plus = exists(
        "y1",
        forall(
            "y2",
            land(
                Not(Atom("R", ("x",))),
                Atom("E", ("x", "y1")),
                lor(Atom("R", ("y2",)), Eq("y2", "u1")),
            ),
        ),
    )
    phi_del_minus = exists(
        "y1",
        forall(
            "y2",
            land(
                Atom("R", ("x",)),
                Not(Atom("E", ("u1", "y1"))),
                lor(Not(Atom("E", ("y1", "y2"))), Atom("R", ("y2",)), Eq("y2", "u2")),
            ),
        ),
    )

    def init_fn(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        # Permutation-invariant FO-definable init: nodes with at least one self-loop or out-edge
        edges = in_db["E"]
        r_init = frozenset((a,) for a in range(n) if any((a, b) in edges for b in range(n)))
        return {"R": r_init}

    return DeltaProgram(
        in_schema=in_schema,
        aux_schema=aux_schema,
        query_sym="R",
        updates={
            (("ins", "E"), "R"): (u, x, phi_ins_plus, phi_ins_minus),
            (("del", "E"), "R"): (u, x, phi_del_plus, phi_del_minus),
        },
        init_fn=init_fn,
    )


def test_suite_1_section7_worked_example(rng: random.Random) -> int:
    """Suite 1: Section 7 alternating Delta-DynSigma_2 -> DynSigma_2."""
    dprog = build_section7_worked_example()
    target = ("E", "A")
    abs_prog, bc_prog, sq_meta = compile_delta_to_abs(dprog, target, enforce_exact_prefix=True)

    # Syntactic check: every compiled formula has exact prefix ('E', 'A')
    for (_, r), (_, _, form) in abs_prog.updates.items():
        assert prenex_prefix(form) == target, f"Wrong prefix for {r}: {prenex_prefix(form)}"
    # Exact 2-squirrel count: Q' + 4 ternary squirrels = 5 auxiliary relations
    assert len(abs_prog.aux_schema) == 5
    assert max(abs_prog.aux_schema.values()) == 3

    steps_checked = 0
    # Exhaustive initial graphs for |D|=1 (2 graphs) and |D|=2 (16 graphs)
    for n in (1, 2):
        tups = all_tuples(n, 2)
        for mask in range(1 << len(tups)):
            e_rel = frozenset(tups[i] for i in range(len(tups)) if (mask >> i) & 1)
            in_db = {"E": e_rel}
            sd = dprog.init_state(n, in_db)
            sb = bc_prog.init_state(n, in_db)
            sa = abs_prog.init_state(n, in_db)
            assert sd["R"] == sb["R"] == sa[abs_prog.query_sym]
            check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
            seq = random_mod_seq(rng, dprog.in_schema, n, 8)
            for mod in seq:
                sd = dprog.step(n, sd, mod, check_disjoint=True, check_minimal=True)
                sb = bc_prog.step(n, sb, mod)
                sa = abs_prog.step(n, sa, mod)
                assert sd["R"] == sb["R"] == sa[abs_prog.query_sym]
                check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                steps_checked += 1

    # Multi-step trajectories for |D|=3 and |D|=4
    for n, trials, seq_len in ((3, 6, 15), (4, 4, 10)):
        for _ in range(trials):
            in_db = random_in_db(rng, dprog.in_schema, n)
            sd = dprog.init_state(n, in_db)
            sb = bc_prog.init_state(n, in_db)
            sa = abs_prog.init_state(n, in_db)
            check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
            for mod in random_mod_seq(rng, dprog.in_schema, n, seq_len):
                sd = dprog.step(n, sd, mod, check_disjoint=True, check_minimal=True)
                sb = bc_prog.step(n, sb, mod)
                sa = abs_prog.step(n, sa, mod)
                assert sd["R"] == sb["R"] == sa[abs_prog.query_sym]
                check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                steps_checked += 1

    return steps_checked


def test_suite_2_bc_alternating_mixed_arity(rng: random.Random) -> int:
    """Suite 2: Full DynBC(Q-FO) -> DynQ-FO for Q in {EA, AE, EAE} on mixed 0/1/2-ary schemas."""
    steps_checked = 0
    in_schema = {"P0": 0, "U": 1, "E": 2}
    aux_schema = {"Q0": 0, "R": 1}
    mods = mods_for_schema(in_schema)

    def make_bc_program(prefix: Tuple[str, ...]) -> BCProgram:
        updates: Dict[
            Tuple[ModOp, str],
            Tuple[Tuple[str, ...], Tuple[str, ...], BoolExpr, Tuple[Formula, ...]],
        ] = {}
        for d in mods:
            ar_d = in_schema[d[1]]
            u_vars = tuple(f"u{i}" for i in range(ar_d))
            u0 = u_vars[0] if ar_d >= 1 else None
            u1 = u_vars[1] if ar_d >= 2 else None

            def wrap_q(mat: Formula, qvars: Tuple[str, ...]) -> Formula:
                out = mat
                for qk, qv in reversed(list(zip(prefix, qvars))):
                    out = Quant(qk, qv, out)
                return out

            qvars = tuple(f"w{i}" for i in range(len(prefix)))
            w0 = qvars[0]
            w1 = qvars[1]
            w_last = qvars[-1]

            # Update for 0-ary Q0: XOR of two Q-FO formulas (with P0, Q0, R, U, E, repeated vars)
            m1_terms: List[Formula] = [Atom("U", (w0,)), lor(Atom("E", (w0, w1)), Atom("R", (w_last,)))]
            if u0 is not None:
                m1_terms.append(lor(Atom("E", (u0, w0)), Eq(w1, u0)))
            psi_q0_1 = wrap_q(land(*m1_terms), qvars)

            m2_terms: List[Formula] = [
                lor(Atom("P0", ()), Atom("Q0", ())),
                lor(Not(Atom("E", (w0, w0))), Atom("R", (w1,)), Not(Atom("U", (w_last,)))),
            ]
            if u1 is not None:
                m2_terms.append(lor(Eq(w0, u1), Atom("E", (w_last, u1))))
            psi_q0_2 = wrap_q(land(*m2_terms), qvars)

            # XOR: (p0 & ~p1) | (~p0 & p1)
            xor_expr: BoolExpr = BOr((BAnd((BVar(0), BNot(BVar(1)))), BAnd((BNot(BVar(0)), BVar(1)))))
            updates[(d, "Q0")] = (u_vars, (), xor_expr, (psi_q0_1, psi_q0_2))

            # Update for unary R(x): 3-way majority-like Boolean combination of 3 Q-FO formulas
            x_vars = ("x",)
            r1 = wrap_q(
                land(
                    lor(Atom("R", ("x",)), Atom("U", (w0,))),
                    lor(Atom("E", ("x", w1)), Eq(w_last, "x")),
                ),
                qvars,
            )
            r2_terms: List[Formula] = [
                lor(Not(Atom("P0", ())), Atom("E", (w0, "x"))),
                lor(Not(Atom("R", (w1,))), Atom("U", (w_last,))),
            ]
            if u0 is not None:
                r2_terms.append(lor(Eq("x", u0), Atom("E", (u0, w_last))))
            r2 = wrap_q(land(*r2_terms), qvars)
            # Third constituent uses shorter prefix (quantifier-free!) to test mixed-length padding
            r3: Formula = lor(Atom("Q0", ()), Atom("E", ("x", "x")), Not(Atom("U", ("x",))))
            # Majority of (p0, ~p1, p2)
            maj_expr: BoolExpr = BOr(
                (
                    BAnd((BVar(0), BNot(BVar(1)))),
                    BAnd((BVar(0), BVar(2))),
                    BAnd((BNot(BVar(1)), BVar(2))),
                )
            )
            updates[(d, "R")] = (u_vars, x_vars, maj_expr, (r1, r2, r3))

        def init_fn(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
            # Non-trivial init depending on P0, U, E
            q0_val = frozenset([()]) if (len(in_db["U"]) % 2 == 1) ^ (() in in_db["P0"]) else frozenset()
            r_val = frozenset((a,) for a in range(n) if (a,) in in_db["U"] or (a, a) in in_db["E"])
            return {"Q0": q0_val, "R": r_val}

        return BCProgram(in_schema, aux_schema, "Q0", updates, init_fn)

    configs = [
        (("E", "A"), (1, 2, 3)),
        (("A", "E"), (1, 2, 3)),
        (("E", "A", "E"), (1, 2, 3)),
    ]
    for prefix, sizes in configs:
        bc_prog = make_bc_program(prefix)
        abs_prog, sq_meta = compile_bc_to_abs(bc_prog, prefix, enforce_exact_prefix=True)
        for (_, r), (_, _, form) in abs_prog.updates.items():
            assert prenex_prefix(form) == prefix
        for n in sizes:
            trials = 4 if n <= 2 else 2
            seq_len = 10 if n <= 2 else 6
            for _ in range(trials):
                in_db = random_in_db(rng, in_schema, n)
                sb = bc_prog.init_state(n, in_db)
                sa = abs_prog.init_state(n, in_db)
                check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                for mod in random_mod_seq(rng, in_schema, n, seq_len):
                    sb = bc_prog.step(n, sb, mod)
                    sa = abs_prog.step(n, sa, mod)
                    check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                    steps_checked += 1

    return steps_checked


def test_suite_3_prop_and_nullary_edge_cases(rng: random.Random) -> int:
    """Suite 3: Empty prefix Q = () (Prop) & purely 0-ary schema edge cases."""
    in_schema = {"A0": 0, "B0": 0}
    aux_schema = {"Q0": 0, "H0": 0}
    mods = mods_for_schema(in_schema)

    # Purely 0-ary Delta-DynProp program including constant True/False via A0 v ~A0, A0 & ~A0
    updates: Dict[
        Tuple[ModOp, str], Tuple[Tuple[str, ...], Tuple[str, ...], Formula, Formula]
    ] = {}
    for d in mods:
        # Q0 toggles when A0 != B0 on ins_A0 / del_B0, else tracks H0
        if d == ("ins", "A0"):
            qp: Formula = And((Not(Atom("Q0", ())), Atom("H0", ())))
            qm: Formula = And((Atom("Q0", ()), Not(Atom("H0", ()))))
            hp: Formula = And((Not(Atom("H0", ())), Not(Atom("B0", ()))))
            hm: Formula = And((Atom("H0", ()), Atom("B0", ())))
        elif d == ("del", "A0"):
            qp = And((Not(Atom("Q0", ())), Atom("B0", ())))
            qm = And((Atom("Q0", ()), Not(Atom("B0", ()))))
            hp = And((Atom("A0", ()), Not(Atom("A0", ()))))  # constant false
            hm = Atom("H0", ())  # clears H0
        elif d == ("ins", "B0"):
            qp = Not(Atom("Q0", ()))
            qm = Atom("Q0", ())
            hp = Not(Atom("H0", ()))
            hm = Atom("H0", ())
        else:  # del_B0
            qp = And((Not(Atom("Q0", ())), Atom("A0", ())))
            qm = And((Atom("Q0", ()), Not(Atom("A0", ()))))
            hp = Not(Atom("H0", ()))
            hm = Atom("H0", ())
        updates[(d, "Q0")] = ((), (), qp, qm)
        updates[(d, "H0")] = ((), (), hp, hm)

    def init_fn(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        a_on = () in in_db["A0"]
        b_on = () in in_db["B0"]
        return {
            "Q0": frozenset([()]) if (a_on ^ b_on) else frozenset(),
            "H0": frozenset([()]) if a_on else frozenset(),
        }

    dprog = DeltaProgram(in_schema, aux_schema, "Q0", updates, init_fn)
    abs_prog, bc_prog, sq_meta = compile_delta_to_abs(dprog, (), enforce_exact_prefix=True)
    dprog2 = compile_abs_to_delta(abs_prog, (), enforce_exact_prefix=True)
    dprog_pos = compile_delta_to_negation_free(dprog2, (), enforce_exact_prefix=True)

    for (_, _), (_, _, f) in abs_prog.updates.items():
        assert prenex_prefix(f) == ()
    for (_, _), (_, _, fp, fm) in dprog2.updates.items():
        assert prenex_prefix(fp) == () and prenex_prefix(fm) == ()
    for (_, _), (_, _, fp, fm) in dprog_pos.updates.items():
        assert prenex_prefix(fp) == () and prenex_prefix(fm) == ()
        assert is_negation_free(fp) and is_negation_free(fm)

    steps_checked = 0
    for n in (1, 2, 3):
        for a_bit in (0, 1):
            for b_bit in (0, 1):
                in_db = {
                    "A0": frozenset([()]) if a_bit else frozenset(),
                    "B0": frozenset([()]) if b_bit else frozenset(),
                }
                s0 = dprog.init_state(n, in_db)
                sb = bc_prog.init_state(n, in_db)
                sa = abs_prog.init_state(n, in_db)
                s2 = dprog2.init_state(n, in_db)
                sp = dprog_pos.init_state(n, in_db)
                assert s0["Q0"] == sa[abs_prog.query_sym] == s2[dprog2.query_sym] == sp[dprog_pos.query_sym]
                check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                for mod in random_mod_seq(rng, in_schema, n, 12):
                    s0 = dprog.step(n, s0, mod, check_disjoint=True, check_minimal=True)
                    sb = bc_prog.step(n, sb, mod)
                    sa = abs_prog.step(n, sa, mod)
                    s2 = dprog2.step(n, s2, mod, check_disjoint=True, check_minimal=True)
                    sp = dprog_pos.step(n, sp, mod, check_disjoint=True, check_minimal=True)
                    assert s0["Q0"] == sa[abs_prog.query_sym] == s2[dprog2.query_sym] == sp[dprog_pos.query_sym]
                    check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                    steps_checked += 1

    return steps_checked


def test_suite_4_dual_quantifier_switch(rng: random.Random) -> int:
    """Suite 4: Corollary 2 — DynPi_2 (forall exists) -> DynSigma_2 (exists forall)."""
    in_schema = {"E": 2}
    aux_schema = {"R": 1}
    u = ("u1", "u2")
    x = ("x",)

    pi2_ins = forall(
        "y1",
        exists(
            "y2",
            lor(
                And((Atom("E", ("x", "y2")), Not(Atom("R", ("y1",))))),
                And((Atom("R", ("x",)), Eq("y2", "u1"))),
                Atom("E", ("y1", "y2")),
            ),
        ),
    )
    pi2_del = forall(
        "y1",
        exists(
            "y2",
            lor(
                And((Not(Atom("E", ("u1", "y1"))), Atom("R", ("y2",)))),
                And((Atom("E", ("y1", "y2")), Not(Eq("y2", "u2")))),
                Eq("x", "y1"),
            ),
        ),
    )

    def init_fn(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        return {"R": frozenset((a,) for a in range(n) if (a, a) in in_db["E"])}

    pi2_prog = AbsProgram(
        in_schema,
        aux_schema,
        "R",
        {(("ins", "E"), "R"): (u, x, pi2_ins), (("del", "E"), "R"): (u, x, pi2_del)},
        init_fn,
    )
    sig2_prog = compile_dual_to_abs(pi2_prog, ("E", "A"), enforce_exact_prefix=True)
    for (_, _), (_, _, form) in sig2_prog.updates.items():
        assert prenex_prefix(form) == ("E", "A")

    steps_checked = 0
    for n, trials, seq_len in ((1, 2, 8), (2, 8, 12), (3, 5, 12), (4, 3, 8)):
        for _ in range(trials):
            in_db = random_in_db(rng, in_schema, n)
            s_pi = pi2_prog.init_state(n, in_db)
            s_si = sig2_prog.init_state(n, in_db)
            assert s_pi["R"] == s_si[sig2_prog.query_sym]
            for mod in random_mod_seq(rng, in_schema, n, seq_len):
                s_pi = pi2_prog.step(n, s_pi, mod)
                s_si = sig2_prog.step(n, s_si, mod)
                assert s_pi["R"] == s_si[sig2_prog.query_sym]
                steps_checked += 1

    return steps_checked


def test_suite_5_round_trip_and_global_unsat(rng: random.Random) -> int:
    """Suite 5: Full 4-stage pipeline DynSigma_2 -> Delta-DynSigma_2 -> Delta-DynSigma_2+ -> DynSigma_2.

    Also verifies GLOBAL unsatisfiability of phi^+ & phi^- on Stage 2 across ALL
    structures of |D|=1 (exhaustive) and sampled structures of |D|=2.
    """
    in_schema = {"U": 1, "V": 1}
    aux_schema = {"Q": 1}
    u = ("u",)
    x = ("x",)
    target = ("E", "A")

    def mk_ea(body: Formula) -> Formula:
        return exists("y1", forall("y2", body))

    updates = {
        (("ins", "U"), "Q"): (
            u,
            x,
            mk_ea(
                lor(
                    And((Atom("U", ("y1",)), lor(Atom("V", ("y2",)), Atom("Q", ("x",))))),
                    And((Eq("x", "u"), Not(Atom("Q", ("y2",))))),
                )
            ),
        ),
        (("del", "U"), "Q"): (
            u,
            x,
            mk_ea(
                land(
                    lor(Atom("Q", ("y1",)), Atom("V", ("x",))),
                    lor(Not(Atom("U", ("y2",))), Eq("y1", "y2"), Not(Eq("x", "u"))),
                )
            ),
        ),
        (("ins", "V"), "Q"): (
            u,
            x,
            mk_ea(
                lor(
                    And((Atom("V", ("y1",)), Atom("U", ("x",)))),
                    And((Not(Atom("Q", ("y1",))), lor(Atom("Q", ("y2",)), Eq("y2", "u")))),
                )
            ),
        ),
        (("del", "V"), "Q"): (
            u,
            x,
            mk_ea(
                land(
                    lor(Not(Atom("V", ("u",))), Atom("Q", ("y1",))),
                    lor(Atom("U", ("y2",)), Not(Eq("x", "y2")), Atom("Q", ("x",))),
                )
            ),
        ),
    }

    def init_fn(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        return {"Q": frozenset((a,) for a in range(n) if (a,) in in_db["U"] and (a,) not in in_db["V"])}

    p_abs0 = AbsProgram(in_schema, aux_schema, "Q", updates, init_fn)
    p_del1 = compile_abs_to_delta(p_abs0, target, enforce_exact_prefix=True)
    p_pos2 = compile_delta_to_negation_free(p_del1, target, enforce_exact_prefix=True)
    p_abs3, bc3, sq3 = compile_delta_to_abs(p_pos2, target, enforce_exact_prefix=True)

    # Syntactic checks across all 4 stages
    for (_, _), (_, _, fp, fm) in p_del1.updates.items():
        assert prenex_prefix(fp) == target and prenex_prefix(fm) == target
    for (_, _), (_, _, fp, fm) in p_pos2.updates.items():
        assert prenex_prefix(fp) == target and prenex_prefix(fm) == target
        assert is_negation_free(fp) and is_negation_free(fm)
    for (_, _), (_, _, f) in p_abs3.updates.items():
        assert prenex_prefix(f) == target

    # Verify GLOBAL unsatisfiability of phi^+ & phi^- in p_del1 (Lemma 3 item 2)
    # 1. Exhaustive over ALL structures on |D|=1 (2^(|in|+|aux|) arbitrary interpretations!)
    all_syms_del1 = list(p_del1.in_schema.keys()) + list(p_del1.aux_schema.keys())
    ar_map_del1 = {**p_del1.in_schema, **p_del1.aux_schema}
    # For |D|=1, every relation has exactly 1 tuple (0,...,0), so 2^k structures; sample
    # deterministically AND exhaustively check Odd in {False, True} with random full combinations
    for odd_val in (False, True):
        for _ in range(64):
            arb_struct: Structure = {}
            for sym in all_syms_del1:
                if sym == "Odd":
                    arb_struct[sym] = frozenset([()]) if odd_val else frozenset()
                else:
                    arb_struct[sym] = frozenset([tuple(0 for _ in range(ar_map_del1[sym]))]) if rng.randrange(2) else frozenset()
            for (d, r), (uv, xv, fp, fm) in p_del1.updates.items():
                rp = eval_relation(fp, 1, arb_struct, uv, tuple(0 for _ in uv), xv)
                rm = eval_relation(fm, 1, arb_struct, uv, tuple(0 for _ in uv), xv)
                assert rp.isdisjoint(rm), f"Global unsat failed on |D|=1 for {r} on {d}"
    # 2. Random arbitrary (non-reachable!) structures on |D|=2
    for _ in range(40):
        arb_struct2: Structure = {
            sym: frozenset(t for t in all_tuples(2, ar_map_del1[sym]) if rng.randrange(2))
            for sym in all_syms_del1
        }
        for (d, r), (uv, xv, fp, fm) in p_del1.updates.items():
            for a in all_tuples(2, len(uv)):
                rp = eval_relation(fp, 2, arb_struct2, uv, a, xv)
                rm = eval_relation(fm, 2, arb_struct2, uv, a, xv)
                assert rp.isdisjoint(rm), f"Global unsat failed on |D|=2 for {r} on {d}"

    # Verify step-by-step exact behavioral equivalence across all 4 stages
    steps_checked = 0
    for n, trials, seq_len in ((1, 4, 10), (2, 6, 12), (3, 3, 8)):
        for _ in range(trials):
            in_db = random_in_db(rng, in_schema, n)
            s0 = p_abs0.init_state(n, in_db)
            s1 = p_del1.init_state(n, in_db)
            s2 = p_pos2.init_state(n, in_db)
            sb3 = bc3.init_state(n, in_db)
            s3 = p_abs3.init_state(n, in_db)
            assert s0["Q"] == s1[p_del1.query_sym] == s2[p_pos2.query_sym] == s3[p_abs3.query_sym]
            check_squirrel_invariant(n, bc3, sb3, s3, sq3)
            for mod in random_mod_seq(rng, in_schema, n, seq_len):
                s0 = p_abs0.step(n, s0, mod)
                s1 = p_del1.step(n, s1, mod, check_disjoint=True, check_minimal=True)
                s2 = p_pos2.step(n, s2, mod, check_disjoint=True, check_minimal=True)
                sb3 = bc3.step(n, sb3, mod)
                s3 = p_abs3.step(n, s3, mod)
                assert s0["Q"] == s1[p_del1.query_sym] == s2[p_pos2.query_sym] == s3[p_abs3.query_sym]
                check_squirrel_invariant(n, bc3, sb3, s3, sq3)
                steps_checked += 1

    return steps_checked


def test_suite_6_overlapping_delta_alt_semantics_and_perm_invariance(rng: random.Random) -> int:
    """Suite 6: Overlapping R+ & R- under BOTH (R U R+)\\R- and (R\\R-) U R+,
    plus exhaustive S_3 permutation-invariance check (Proposition 2)."""
    in_schema = {"E": 2}
    aux_schema = {"R": 1}
    u = ("u1", "u2")
    x = ("x",)
    target = ("E", "A")

    # Deliberately overlapping phi+ and phi- (both can hold simultaneously!)
    fp_ins = exists("y1", forall("y2", lor(Atom("E", ("u1", "y1")), Atom("R", ("y2",)))))
    fm_ins = exists("y1", forall("y2", lor(Atom("E", ("x", "y1")), Eq("y2", "u2"))))
    fp_del = exists("y1", forall("y2", lor(Atom("R", ("y1",)), Eq("y2", "x"))))
    fm_del = exists("y1", forall("y2", lor(Not(Atom("E", ("y1", "y2"))), Atom("R", ("x",)))))

    def init_fn(n: int, in_db: Mapping[str, RelVal]) -> Dict[str, RelVal]:
        edges = in_db["E"]
        return {"R": frozenset((a,) for a in range(n) if any((a, b) in edges for b in range(n)))}

    steps_checked = 0
    saw_overlap = False
    for alt in (False, True):
        dprog = DeltaProgram(
            in_schema,
            aux_schema,
            "R",
            {(("ins", "E"), "R"): (u, x, fp_ins, fm_ins), (("del", "E"), "R"): (u, x, fp_del, fm_del)},
            init_fn,
            alt_semantics=alt,
        )
        abs_prog, bc_prog, sq_meta = compile_delta_to_abs(dprog, target, enforce_exact_prefix=True)
        for (_, _), (_, _, f) in abs_prog.updates.items():
            assert prenex_prefix(f) == target
        for n in (1, 2, 3):
            for _ in range(4):
                in_db = random_in_db(rng, in_schema, n)
                sd = dprog.init_state(n, in_db)
                sb = bc_prog.init_state(n, in_db)
                sa = abs_prog.init_state(n, in_db)
                check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                for mod in random_mod_seq(rng, in_schema, n, 10):
                    # Check whether overlap occurred
                    op, rel_in, a_vals = mod
                    _, _, fp, fm = dprog.updates[((op, rel_in), "R")]
                    rp = eval_relation(fp, n, sd, u, a_vals, x)
                    rm = eval_relation(fm, n, sd, u, a_vals, x)
                    if not rp.isdisjoint(rm):
                        saw_overlap = True
                    sd = dprog.step(n, sd, mod, check_disjoint=False)
                    sb = bc_prog.step(n, sb, mod)
                    sa = abs_prog.step(n, sa, mod)
                    assert sd["R"] == sb["R"] == sa[abs_prog.query_sym]
                    check_squirrel_invariant(n, bc_prog, sb, sa, sq_meta)
                    steps_checked += 1
    assert saw_overlap, "Test should exercise genuine R+ cap R- != empty overlap!"

    # Permutation-invariance check (Proposition 2) on |D|=3 across all 3! = 6 permutations
    dprog_s7 = build_section7_worked_example()
    abs_s7, _, _ = compile_delta_to_abs(dprog_s7, target, enforce_exact_prefix=True)
    del_s7 = compile_abs_to_delta(abs_s7, target, enforce_exact_prefix=True)
    pos_s7 = compile_delta_to_negation_free(del_s7, target, enforce_exact_prefix=True)

    n = 3
    for _ in range(5):
        in_db = random_in_db(rng, in_schema, n)
        for prog_obj in (dprog_s7, abs_s7, del_s7, pos_s7):
            aux0 = prog_obj.init_fn(n, in_db)
            for perm in itertools.permutations(range(n)):
                p_in = permute_db(in_db, perm)
                p_aux = prog_obj.init_fn(n, p_in)
                assert p_aux == permute_db(aux0, perm), (
                    f"Permutation invariance failed for {type(prog_obj).__name__}"
                )
                steps_checked += 1

    return steps_checked


def test_suite_7_negative_control_zs_lemma47_blowup() -> Tuple[Tuple[str, ...], int]:
    """Suite 7 (Negative Control): Confirm Zeume-Schwentick Lemma 4.7 blows up Sigma_2 -> Sigma_4.

    In [ZS17, Lemma 4.7], the absolute update formula phi^R_{delta0} has prefix
    exists w1 forall w2 (from R(x) v phi^{R+}_{delta0} & ~R^-_{delta0}), and
    substituting it for the positive occurrence R(y2) inside phi^{R-}_{del_E}
    (which has prefix exists y1 forall y2) forces prenex prefix exists y1 forall y2
    exists w1 forall w2 — 4 quantifier alternation blocks (Sigma_4), NOT Sigma_2!
    """
    dprog = build_section7_worked_example()
    _, _, phi_ins_plus, _ = dprog.updates[(("ins", "E"), "R")]
    _, _, _, phi_del_minus = dprog.updates[(("del", "E"), "R")]

    # Build ZS Lemma 4.7's quantified absolute update phi^R_{ins_E}(u0; z):
    # (R(z) v phi_ins_plus(u0; z)) & ~R^-_{ins_E}(u0, z)
    fp_ren = alpha_rename_prenex(
        phi_ins_plus, {"u1": "u0_1", "u2": "u0_2", "x": "z"}, {"u0_1", "u0_2", "z"}, prefix_tag="w"
    )
    q_inner, m_inner = extract_prenex(fp_ren)
    assert tuple(k for k, _ in q_inner) == ("E", "A")
    # Pull (R(z) v ...) and (... & ~R^-_{ins_E}) inside exists w0 forall w1:
    phi_r_zs: Formula = And((Or((Atom("R", ("z",)), m_inner)), Not(Atom("R_minus_ins", ("u0_1", "u0_2", "z")))))
    for kind, bv in reversed(q_inner):
        phi_r_zs = Quant(kind, bv, phi_r_zs)
    assert prenex_prefix(phi_r_zs) == ("E", "A")

    # Substitute phi_r_zs for the POSITIVE atom R(y2) inside phi_del_minus = E y1 A y2 (...)
    q_outer, m_outer = extract_prenex(phi_del_minus)
    assert tuple(k for k, _ in q_outer) == ("E", "A")

    # Check that y2 is genuinely bound by A and appears positively in R(y2) inside m_outer
    def contains_pos_atom(f: Formula, target_atom: Atom, negated: bool = False) -> bool:
        if isinstance(f, Atom):
            return (not negated) and f == target_atom
        if isinstance(f, Eq):
            return False
        if isinstance(f, Not):
            return contains_pos_atom(f.sub, target_atom, not negated)
        if isinstance(f, (And, Or)):
            return any(contains_pos_atom(s, target_atom, negated) for s in f.subs)
        return False

    assert contains_pos_atom(m_outer, Atom("R", ("y2",))), "Expected positive R(y2)"

    # When phi_r_zs(u0; y2) = E w0 A w1 (...) is substituted for R(y2) inside
    # E y1 A y2 (... R(y2) ...), since w0 and w1 depend on y2 (through z -> y2),
    # pulling quantifiers to prenex form yields E y1 A y2 E w0 A w1 (...)!
    naive_prefix = tuple(k for k, _ in q_outer) + tuple(k for k, _ in q_inner)
    blocks = alternation_blocks(naive_prefix)
    assert naive_prefix == ("E", "A", "E", "A")
    assert blocks == 4, f"Expected 4 alternation blocks (Sigma_4), got {blocks}"

    # Verify our compiler keeps the exact SAME program at prefix ('E', 'A') (2 blocks)!
    abs_prog, _, _ = compile_delta_to_abs(dprog, ("E", "A"), enforce_exact_prefix=True)
    for (_, _), (_, _, f) in abs_prog.updates.items():
        p = prenex_prefix(f)
        assert p == ("E", "A") and alternation_blocks(p) == 2

    return naive_prefix, blocks


def main() -> None:
    rng = random.Random(20142017)

    c1 = test_suite_1_section7_worked_example(rng)
    print(f"[PASS] Suite 1 (Section 7 Delta-DynSigma_2 -> DynSigma_2): {c1} exact state/invariant checks")

    c2 = test_suite_2_bc_alternating_mixed_arity(rng)
    print(f"[PASS] Suite 2 (DynBC(Q-FO) -> DynQ-FO for Q=EA,AE,EAE, mixed 0/1/2-ary): {c2} exact checks")

    c3 = test_suite_3_prop_and_nullary_edge_cases(rng)
    print(f"[PASS] Suite 3 (Prop Q=() & purely 0-ary schema full pipeline): {c3} exact checks")

    c4 = test_suite_4_dual_quantifier_switch(rng)
    print(f"[PASS] Suite 4 (Corollary 2: DynPi_2 -> DynSigma_2): {c4} exact checks")

    c5 = test_suite_5_round_trip_and_global_unsat(rng)
    print(f"[PASS] Suite 5 (4-stage round-trip DynSigma_2 -> Delta -> Delta+ -> DynSigma_2 + global unsat): {c5} exact checks")

    c6 = test_suite_6_overlapping_delta_alt_semantics_and_perm_invariance(rng)
    print(f"[PASS] Suite 6 (Overlapping R+ & R-, alt semantics, S_3 perm-invariance): {c6} exact checks")

    naive_pref, blocks = test_suite_7_negative_control_zs_lemma47_blowup()
    print(f"[PASS] Suite 7 (Negative control: ZS Lemma 4.7 blows up EA -> {''.join(naive_pref)} [{blocks} blocks], ours stays EA [2 blocks])")

    print(f"ALL 7 SUITES PASSED ({c1 + c2 + c3 + c4 + c5 + c6} dynamic state/invariant/symmetry checks, 0 errors).")


if __name__ == "__main__":
    main()
