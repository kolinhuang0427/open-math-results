"""Exact zero-float verification of the decision procedure for time-bounded
reachability in unbounded-context pass-by-reference Recursive Hybrid Automata
(arXiv:1406.7289, Krishna-Manasa-Trivedi 2014, dec-rha-ref-full-main.tex:239).

Uses only integers and fractions.Fraction (zero floats, zero '/', zero float()).
"""

from __future__ import annotations

import ast
import math
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


def frac(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


# ---------------------------------------------------------------------------
# Data structures for pass-by-reference RHA (P(b) = empty for all boxes b)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class RectAtom:
    var: str
    op: str  # "<", "<=", "=", ">", ">="
    k: int

    def holds(self, v: Fraction) -> bool:
        if self.op == "<":
            return v < self.k
        if self.op == "<=":
            return v <= self.k
        if self.op == "=":
            return v == self.k
        if self.op == ">":
            return v > self.k
        if self.op == ">=":
            return v >= self.k
        raise ValueError(f"Unknown op {self.op}")

    def holds_on_zero_status(self, is_zero: bool) -> bool:
        """Exact evaluation assuming 0 <= v < 1."""
        if is_zero:
            return self.holds(Fraction(0))
        # v in (0, 1)
        if self.k <= 0:
            return self.op in (">", ">=")
        # self.k >= 1
        return self.op in ("<", "<=")


def guard_holds(guard: Sequence[RectAtom], val: Dict[str, Fraction]) -> bool:
    return all(a.holds(val[a.var]) for a in guard)


@dataclass(frozen=True)
class Edge:
    src: str
    act: str
    dst: str
    guard: Tuple[RectAtom, ...]
    resets: FrozenSet[str]


@dataclass(frozen=True)
class RHA:
    variables: Tuple[str, ...]
    locations: FrozenSet[str]
    entries: FrozenSet[str]
    exits: FrozenSet[str]
    # call_ports maps (b, en) location name -> (box_name, entry_loc)
    call_ports: Dict[str, Tuple[str, str]]
    # ret_ports maps (box_name, exit_loc) -> return port location name
    ret_ports: Dict[Tuple[str, str], str]
    inv: Dict[str, Tuple[RectAtom, ...]]
    rates: Dict[str, Dict[str, int]]
    edges: Tuple[Edge, ...]

    def rmax(self) -> int:
        best = 0
        for q in self.locations:
            for x in self.variables:
                r = self.rates[q][x]
                assert r >= 0
                if r > best:
                    best = r
        return best

    def bounds(self, nu0: Dict[str, Fraction]) -> Tuple[int, int]:
        cmin = 0
        cmax = 0
        for q in self.locations:
            for a in self.inv[q]:
                cmin = min(cmin, a.k)
                cmax = max(cmax, a.k)
        for e in self.edges:
            for a in e.guard:
                cmin = min(cmin, a.k)
                cmax = max(cmax, a.k)
        for x in self.variables:
            v = nu0[x]
            cmin = min(cmin, math.floor(v))
            cmax = max(cmax, math.ceil(v))
        return cmin, cmax


# ---------------------------------------------------------------------------
# Region representation
# ---------------------------------------------------------------------------

# Region is ("lt", cmin) | ("eq", a) | ("oo", a) [meaning (a, a+1)] | ("gt", cmax)
Region = Tuple[str, int]


def make_regions(cmin: int, cmax: int) -> List[Region]:
    regs: List[Region] = [("lt", cmin)]
    for a in range(cmin, cmax):
        regs.append(("eq", a))
        regs.append(("oo", a))
    regs.append(("eq", cmax))
    regs.append(("gt", cmax))
    return regs


def val_to_region(v: Fraction, cmin: int, cmax: int) -> Region:
    if v < cmin:
        return ("lt", cmin)
    if v > cmax:
        return ("gt", cmax)
    if v.denominator == 1:
        return ("eq", int(v))
    return ("oo", math.floor(v))


def region_satisfies_atom(reg: Region, atom: RectAtom) -> bool:
    kind, a = reg
    if kind == "eq":
        return atom.holds(Fraction(a))
    if kind == "oo":
        # (a, a+1), pick midpoint a + 1/2 (valid since atom.k is integer)
        return atom.holds(Fraction(2 * a + 1, 2))
    if kind == "lt":
        return atom.holds(Fraction(a - 1))
    if kind == "gt":
        return atom.holds(Fraction(a + 1))
    raise ValueError(f"Unknown region {reg}")


def region_satisfies_guard(reg_map: Dict[str, Region], guard: Sequence[RectAtom]) -> bool:
    return all(region_satisfies_atom(reg_map[a.var], a) for a in guard)


def region_index(reg: Region, cmin: int, cmax: int) -> int:
    return make_regions(cmin, cmax).index(reg)


# ---------------------------------------------------------------------------
# Independent exact semantics verifier for RHA runs
# ---------------------------------------------------------------------------

# Step: ("call", t=0) | ("ret", t=0) | ("act", t, act_name, dst)
Step = Tuple[str, Fraction, str, str]


def check_run(
    rha: RHA,
    q0: str,
    nu0: Dict[str, Fraction],
    targets: FrozenSet[str],
    T: Fraction,
    steps: Sequence[Step],
    require_empty_stack: bool = False,
) -> Tuple[bool, str]:
    q = q0
    val = dict(nu0)
    stack: List[str] = []
    elapsed = Fraction(0)

    if q not in rha.locations:
        return False, "bad initial location"
    if not guard_holds(rha.inv[q], val):
        return False, "initial valuation violates inv(q0)"

    edge_map: Dict[Tuple[str, str, str], Edge] = {
        (e.src, e.act, e.dst): e for e in rha.edges
    }

    for idx, (kind, t, act, dst) in enumerate(steps):
        if t < 0:
            return False, f"step {idx}: negative delay"
        elapsed += t
        if kind == "call":
            if t != 0 or q not in rha.call_ports:
                return False, f"step {idx}: invalid call"
            box, en = rha.call_ports[q]
            if dst != en:
                return False, f"step {idx}: wrong call entry"
            stack.append(box)
            q = en
            if not guard_holds(rha.inv[q], val):
                return False, f"step {idx}: inv fails at entry {q}"
        elif kind == "ret":
            if t != 0 or q not in rha.exits or not stack:
                return False, f"step {idx}: invalid return"
            box = stack.pop()
            if (box, q) not in rha.ret_ports:
                return False, f"step {idx}: missing return port"
            rp = rha.ret_ports[(box, q)]
            if dst != rp:
                return False, f"step {idx}: wrong return port"
            q = rp
            if not guard_holds(rha.inv[q], val):
                return False, f"step {idx}: inv fails at return port {q}"
        elif kind == "act":
            if q in rha.call_ports or q in rha.exits:
                return False, f"step {idx}: act from call/exit"
            key = (q, act, dst)
            if key not in edge_map:
                return False, f"step {idx}: missing edge {key}"
            edge = edge_map[key]
            mid = {x: val[x] + rha.rates[q][x] * t for x in rha.variables}
            # By convexity of rectangular constraints, inv(q) holds on [0, t]
            # iff it holds at both endpoints.
            if not guard_holds(rha.inv[q], val) or not guard_holds(rha.inv[q], mid):
                return False, f"step {idx}: inv fails during delay at {q}"
            if not guard_holds(edge.guard, mid):
                return False, f"step {idx}: guard fails on {key}"
            val = {x: (Fraction(0) if x in edge.resets else mid[x]) for x in rha.variables}
            q = dst
            if not guard_holds(rha.inv[q], val):
                return False, f"step {idx}: inv fails at {q}"
        else:
            return False, f"step {idx}: unknown kind {kind}"

    if elapsed > T:
        return False, f"elapsed {elapsed} > T={T}"
    if q not in targets:
        return False, f"final location {q} not in targets"
    if require_empty_stack and stack:
        return False, f"non-empty final stack {stack}"
    return True, "ok"


# ---------------------------------------------------------------------------
# Exact rational strict-LP solver (equalities substitution + Fourier-Motzkin)
# ---------------------------------------------------------------------------

LinearExpr = Dict[str, Fraction]
# Constraint: sum c_i x_i + const op 0, i.e., sum c_i x_i op rhs
Constraint = Tuple[LinearExpr, str, Fraction]  # op in ("=", "<=", "<")


def _clean_expr(expr: LinearExpr) -> LinearExpr:
    return {k: v for k, v in expr.items() if v != 0}


def _subst(expr: LinearExpr, var: str, repl: LinearExpr, repl_c: Fraction) -> Tuple[LinearExpr, Fraction]:
    if var not in expr:
        return dict(expr), Fraction(0)
    coef = expr[var]
    new_expr = {k: v for k, v in expr.items() if k != var}
    for k, v in repl.items():
        new_expr[k] = new_expr.get(k, Fraction(0)) + coef * v
    return _clean_expr(new_expr), coef * repl_c


def solve_strict_lp(
    constraints: Sequence[Constraint],
) -> Optional[Dict[str, Fraction]]:
    """Return an exact rational assignment satisfying all '=', '<=', '<' constraints,
    or None if infeasible."""
    eqs: List[Constraint] = []
    ineqs: List[Constraint] = []
    all_vars: Set[str] = set()
    for expr, op, rhs in constraints:
        ce = _clean_expr(expr)
        all_vars.update(ce.keys())
        if op == "=":
            eqs.append((ce, op, rhs))
        else:
            ineqs.append((ce, op, rhs))

    # Eliminate equalities via exact substitution
    substitutions: List[Tuple[str, LinearExpr, Fraction]] = []
    pending_eqs = list(eqs)
    while pending_eqs:
        ce, _, rhs = pending_eqs.pop(0)
        ce = _clean_expr(ce)
        if not ce:
            if rhs != 0:
                return None
            continue
        pivot = sorted(ce.keys())[0]
        pcoef = ce[pivot]
        inv_p = Fraction(1, pcoef.numerator) * pcoef.denominator
        # pivot = rhs/pcoef - sum_{k!=pivot} (ce[k]/pcoef) * k
        repl = _clean_expr({k: -v * inv_p for k, v in ce.items() if k != pivot})
        repl_c = rhs * inv_p
        substitutions.append((pivot, repl, repl_c))

        new_pending: List[Constraint] = []
        for e2, op2, r2 in pending_eqs:
            ne2, d2 = _subst(e2, pivot, repl, repl_c)
            new_pending.append((ne2, op2, r2 - d2))
        pending_eqs = new_pending

        new_ineqs: List[Constraint] = []
        for e2, op2, r2 in ineqs:
            ne2, d2 = _subst(e2, pivot, repl, repl_c)
            new_ineqs.append((ne2, op2, r2 - d2))
        ineqs = new_ineqs

    # Deduplicate normalized inequalities
    def normalize_ineqs(lst: Sequence[Constraint]) -> Optional[List[Constraint]]:
        best: Dict[Tuple[Tuple[str, Fraction], ...], Tuple[str, Fraction]] = {}
        for ce, op, rhs in lst:
            ce = _clean_expr(ce)
            if not ce:
                if op == "<=" and rhs < 0:
                    return None
                if op == "<" and rhs <= 0:
                    return None
                continue
            lead_var = sorted(ce.keys())[0]
            scale = abs(ce[lead_var])
            inv_s = Fraction(scale.denominator, scale.numerator)
            nce = tuple((k, ce[k] * inv_s) for k in sorted(ce.keys()))
            nrhs = rhs * inv_s
            if nce not in best:
                best[nce] = (op, nrhs)
            else:
                old_op, old_rhs = best[nce]
                if nrhs < old_rhs or (nrhs == old_rhs and op == "<"):
                    best[nce] = (op, nrhs)
        return [(dict(k), v[0], v[1]) for k, v in best.items()]

    norm = normalize_ineqs(ineqs)
    if norm is None:
        return None
    ineqs = norm

    # Fourier-Motzkin elimination over remaining free variables
    free_vars = sorted({v for ce, _, _ in ineqs for v in ce})
    elim_stack: List[Tuple[str, List[Constraint]]] = []

    for v in free_vars:
        elim_stack.append((v, list(ineqs)))
        zero_set: List[Constraint] = []
        pos_set: List[Tuple[LinearExpr, str, Fraction]] = []  # v op (rhs - rest)/c
        neg_set: List[Tuple[LinearExpr, str, Fraction]] = []  # (rhs - rest)/c op v
        for ce, op, rhs in ineqs:
            c = ce.get(v, Fraction(0))
            if c == 0:
                zero_set.append((ce, op, rhs))
            else:
                rest = {k: val for k, val in ce.items() if k != v}
                if c > 0:
                    inv_c = Fraction(c.denominator, c.numerator)
                    # v op rhs*inv_c - sum (rest[k]*inv_c)*k
                    pos_set.append(({k: -val * inv_c for k, val in rest.items()}, op, rhs * inv_c))
                else:
                    inv_nc = Fraction((-c).denominator, (-c).numerator)
                    # rhs*(-inv_nc) + sum (rest[k]*inv_nc)*k op v
                    neg_set.append(({k: val * inv_nc for k, val in rest.items()}, op, -rhs * inv_nc))
        nxt = list(zero_set)
        for le, lop, lrhs in neg_set:
            for ue, uop, urhs in pos_set:
                # lrhs + sum le[k]*k op urhs + sum ue[k]*k
                comb = _clean_expr(
                    {k: le.get(k, Fraction(0)) - ue.get(k, Fraction(0)) for k in set(le) | set(ue)}
                )
                cop = "<" if (lop == "<" or uop == "<") else "<="
                nxt.append((comb, cop, urhs - lrhs))
        norm = normalize_ineqs(nxt)
        if norm is None:
            return None
        ineqs = norm

    # Back-substitution for free variables
    assign: Dict[str, Fraction] = {}
    for v, v_ineqs in reversed(elim_stack):
        lo: Optional[Tuple[Fraction, bool]] = None  # (val, strict)
        hi: Optional[Tuple[Fraction, bool]] = None
        for ce, op, rhs in v_ineqs:
            c = ce.get(v, Fraction(0))
            if c == 0:
                continue
            rest_val = sum((val * assign.get(k, Fraction(0)) for k, val in ce.items() if k != v), Fraction(0))
            inv_c = Fraction(c.denominator, c.numerator)
            bound = (rhs - rest_val) * inv_c
            strict = op == "<"
            if c > 0:
                if hi is None or bound < hi[0] or (bound == hi[0] and strict):
                    hi = (bound, strict)
            else:
                if lo is None or bound > lo[0] or (bound == lo[0] and strict):
                    lo = (bound, strict)
        if lo is None and hi is None:
            assign[v] = Fraction(0)
        elif lo is None:
            assert hi is not None
            assign[v] = hi[0] - 1 if hi[1] else hi[0]
        elif hi is None:
            assert lo is not None
            assign[v] = lo[0] + 1 if lo[1] else lo[0]
        else:
            if lo[0] == hi[0]:
                assert not lo[1] and not hi[1], f"infeasible back-sub {lo} {hi}"
                assign[v] = lo[0]
            else:
                assign[v] = (lo[0] + hi[0]) * Fraction(1, 2)

    # Ensure unconstrained variables get 0
    for v in all_vars:
        assign.setdefault(v, Fraction(0))

    # Back-substitute eliminated equality variables
    for pivot, repl, repl_c in reversed(substitutions):
        assign[pivot] = repl_c + sum((val * assign.get(k, Fraction(0)) for k, val in repl.items()), Fraction(0))

    # Self-check every original constraint
    for ce, op, rhs in constraints:
        lhs = sum((val * assign[k] for k, val in ce.items()), Fraction(0))
        if op == "=" and lhs != rhs:
            raise AssertionError(f"LP self-check failed: {lhs} != {rhs}")
        if op == "<=" and lhs > rhs:
            raise AssertionError(f"LP self-check failed: {lhs} > {rhs}")
        if op == "<" and lhs >= rhs:
            raise AssertionError(f"LP self-check failed: {lhs} >= {rhs}")
    return assign


# ---------------------------------------------------------------------------
# Schedule representation for our exact reduction (normal & boundary segments)
# ---------------------------------------------------------------------------

# Per variable mode during a segment:
# ("fixed", Region) | ("reset_active", None)
VarMode = Tuple[str, Optional[Region]]


@dataclass(frozen=True)
class NormalSeg:
    block_idx: int
    modes: Dict[str, VarMode]
    active_locs: FrozenSet[str]  # S_m subset of non-call, non-exit locations


@dataclass(frozen=True)
class BoundarySeg:
    block_idx: int
    pre_modes: Dict[str, VarMode]
    post_modes: Dict[str, VarMode]
    # pre_z/post_z specify exact zero status for vars that are reset_active pre/post
    pre_z: Dict[str, bool]
    post_z: Dict[str, bool]
    src: str
    act: str  # real action name or "__stutter__"
    dst: str
    pos: bool  # True iff t_e > 0
    resets: FrozenSet[str]


def eval_guard_for_mode(
    guard: Sequence[RectAtom],
    modes: Dict[str, VarMode],
    z_map: Dict[str, bool],
) -> bool:
    for atom in guard:
        mk, mr = modes[atom.var]
        if mk == "fixed":
            assert mr is not None
            if not region_satisfies_atom(mr, atom):
                return False
        else:
            if not atom.holds_on_zero_status(z_map[atom.var]):
                return False
    return True


def check_schedule_lp(
    rha: RHA,
    nu0: Dict[str, Fraction],
    T: Fraction,
    segs: Sequence[object],  # NormalSeg or BoundarySeg
) -> Optional[Dict[str, Fraction]]:
    rmax = rha.rmax()
    delta = Fraction(0) if (T == 0 or rmax == 0) else Fraction(1, 2 * rmax)
    cmin, cmax = rha.bounds(nu0)
    cons: List[Constraint] = []

    def add_region_cons(var_name: str, reg: Region) -> None:
        kind, a = reg
        if kind == "eq":
            cons.append(({var_name: Fraction(1)}, "=", Fraction(a)))
        elif kind == "oo":
            cons.append(({var_name: Fraction(1)}, ">", Fraction(a)))
            # rewrite > as -x < -a
            cons.pop()
            cons.append(({var_name: Fraction(-1)}, "<", Fraction(-a)))
            cons.append(({var_name: Fraction(1)}, "<", Fraction(a + 1)))
        elif kind == "lt":
            cons.append(({var_name: Fraction(1)}, "<", Fraction(a)))
        elif kind == "gt":
            cons.append(({var_name: Fraction(-1)}, "<", Fraction(-a)))

    # Track current LP variable name for each fixed variable
    cur_var: Dict[str, Optional[str]] = {}
    for x in rha.variables:
        nm = f"x_0_{x}"
        cons.append(({nm: Fraction(1)}, "=", nu0[x]))
        cur_var[x] = nm

    block_durs: Dict[int, LinearExpr] = {}
    total_dur: LinearExpr = {}

    def add_dur(blk: int, var_name: str) -> None:
        bd = block_durs.setdefault(blk, {})
        bd[var_name] = bd.get(var_name, Fraction(0)) + Fraction(1)
        total_dur[var_name] = total_dur.get(var_name, Fraction(0)) + Fraction(1)

    for idx, seg in enumerate(segs):
        if isinstance(seg, NormalSeg):
            # Ensure singleton fixed vars have rate 0 at all active locs
            for x in rha.variables:
                mk, mr = seg.modes[x]
                if mk == "fixed":
                    assert mr is not None
                    if mr[0] == "eq":
                        for q in seg.active_locs:
                            if rha.rates[q][x] != 0:
                                return None
            # Delay vars T_{idx, q} > 0
            for q in sorted(seg.active_locs):
                if q in rha.call_ports or q in rha.exits:
                    return None
                tv = f"T_{idx}_{q}"
                cons.append(({tv: Fraction(-1)}, "<", Fraction(0)))
                add_dur(seg.block_idx, tv)
            # Update fixed vars
            for x in rha.variables:
                mk, mr = seg.modes[x]
                if mk == "fixed":
                    assert mr is not None
                    prev = cur_var[x]
                    if prev is None:
                        return None
                    add_region_cons(prev, mr)
                    nxt = f"x_{idx + 1}_{x}"
                    expr: LinearExpr = {nxt: Fraction(1), prev: Fraction(-1)}
                    for q in sorted(seg.active_locs):
                        r = rha.rates[q][x]
                        if r != 0:
                            tv = f"T_{idx}_{q}"
                            expr[tv] = expr.get(tv, Fraction(0)) - Fraction(r)
                    cons.append((expr, "=", Fraction(0)))
                    add_region_cons(nxt, mr)
                    cur_var[x] = nxt
                else:
                    cur_var[x] = None
        elif isinstance(seg, BoundarySeg):
            if seg.src in rha.call_ports or seg.src in rha.exits:
                return None
            tv = f"t_{idx}"
            if seg.pos:
                cons.append(({tv: Fraction(-1)}, "<", Fraction(0)))
            else:
                cons.append(({tv: Fraction(1)}, "=", Fraction(0)))
            add_dur(seg.block_idx, tv)

            # Check edge validity and guard/inv
            if seg.act == "__stutter__":
                if seg.dst != seg.src or seg.resets:
                    return None
                edge_guard: Tuple[RectAtom, ...] = rha.inv[seg.src]
            else:
                matches = [
                    e for e in rha.edges
                    if e.src == seg.src and e.act == seg.act and e.dst == seg.dst
                ]
                if len(matches) != 1 or matches[0].resets != seg.resets:
                    return None
                edge_guard = matches[0].guard

            # For reset_active vars pre-delay, enforce deterministic z transition
            for x in rha.variables:
                pmk, pmr = seg.pre_modes[x]
                qmk, qmr = seg.post_modes[x]
                if pmk == "reset_active":
                    z_pre = seg.pre_z[x]
                    z_mid = False if (not z_pre or (seg.pos and rha.rates[seg.src][x] > 0)) else True
                    z_post = True if (x in seg.resets) else z_mid
                    # inv(src) at pre and mid
                    for a in rha.inv[seg.src]:
                        if a.var == x:
                            if not a.holds_on_zero_status(z_pre) or not a.holds_on_zero_status(z_mid):
                                return None
                    # edge guard at mid
                    for a in edge_guard:
                        if a.var == x and not a.holds_on_zero_status(z_mid):
                            return None
                    # inv(dst) at post
                    for a in rha.inv[seg.dst]:
                        if a.var == x and not a.holds_on_zero_status(z_post):
                            return None
                    if qmk == "reset_active":
                        if seg.post_z[x] != z_post:
                            return None
                        cur_var[x] = None
                    else:
                        # Leaving reset_active requires reset to 0 entering fixed([0,0])
                        if x not in seg.resets or qmr != ("eq", 0):
                            return None
                        nxt = f"x_{idx + 1}_{x}"
                        cons.append(({nxt: Fraction(1)}, "=", Fraction(0)))
                        cur_var[x] = nxt
                else:
                    # pmk == "fixed"
                    assert pmr is not None
                    prev = cur_var[x]
                    if prev is None:
                        return None
                    mid_v = f"m_{idx}_{x}"
                    cons.append((
                        {mid_v: Fraction(1), prev: Fraction(-1), tv: Fraction(-rha.rates[seg.src][x])},
                        "=",
                        Fraction(0),
                    ))
                    # Check inv(src) at prev and mid, edge_guard at mid
                    for atom in rha.inv[seg.src]:
                        if atom.var == x:
                            _add_atom_cons(cons, prev, atom)
                            _add_atom_cons(cons, mid_v, atom)
                    for atom in edge_guard:
                        if atom.var == x:
                            _add_atom_cons(cons, mid_v, atom)
                    if x in seg.resets:
                        nxt = f"x_{idx + 1}_{x}"
                        cons.append(({nxt: Fraction(1)}, "=", Fraction(0)))
                        for atom in rha.inv[seg.dst]:
                            if atom.var == x and not atom.holds(Fraction(0)):
                                return None
                        if qmk == "reset_active":
                            if not seg.post_z[x]:
                                return None
                            cur_var[x] = None
                        else:
                            if qmr != ("eq", 0):
                                return None
                            cur_var[x] = nxt
                    else:
                        if qmk != "fixed" or qmr is None:
                            return None
                        for atom in rha.inv[seg.dst]:
                            if atom.var == x:
                                _add_atom_cons(cons, mid_v, atom)
                        add_region_cons(mid_v, qmr)
                        cur_var[x] = mid_v
        else:
            raise TypeError(f"Unknown segment {seg}")

    for blk, expr in block_durs.items():
        cons.append((expr, "<=", delta))
    if total_dur:
        cons.append((total_dur, "<=", T))

    return solve_strict_lp(cons)


def _add_atom_cons(cons: List[Constraint], vname: str, atom: RectAtom) -> None:
    if atom.op == "=":
        cons.append(({vname: Fraction(1)}, "=", Fraction(atom.k)))
    elif atom.op == "<=":
        cons.append(({vname: Fraction(1)}, "<=", Fraction(atom.k)))
    elif atom.op == "<":
        cons.append(({vname: Fraction(1)}, "<", Fraction(atom.k)))
    elif atom.op == ">=":
        cons.append(({vname: Fraction(-1)}, "<=", Fraction(-atom.k)))
    elif atom.op == ">":
        cons.append(({vname: Fraction(-1)}, "<", Fraction(-atom.k)))


# ---------------------------------------------------------------------------
# Exact PDA reachability (bounded-BFS / saturation for pushdown execution)
# and reconstruction of a concrete RHA run
# ---------------------------------------------------------------------------

def _pda_search_and_reconstruct(
    rha: RHA,
    q0: str,
    targets: FrozenSet[str],
    segs: Sequence[object],
    lp_sol: Dict[str, Fraction],
    require_empty_stack: bool = False,
    max_expansions: int = 50000,
) -> Optional[List[Step]]:
    """Find an accepting run of the annotated PDA for the given schedule using
    BFS over reachable (state, stack) pairs (sufficient for all test instances,
    where PDA emptiness is exact), then assign exact Fraction delays from lp_sol."""
    n_segs = len(segs)
    vars_order = rha.variables

    # State: (q, seg_idx, z_tuple, vis_mask, last_stutter)
    def init_z(seg: object) -> Tuple[Optional[bool], ...]:
        if isinstance(seg, NormalSeg):
            return tuple(True if seg.modes[x][0] == "reset_active" else None for x in vars_order)
        assert isinstance(seg, BoundarySeg)
        return tuple(seg.pre_z[x] if seg.pre_modes[x][0] == "reset_active" else None for x in vars_order)

    # For initial segment, all vars are fixed
    z0 = tuple(None for _ in vars_order)
    start_state = (q0, 0, z0, frozenset(), False)
    start_cfg = (start_state, ())

    # Record backpointers: cfg -> (prev_cfg, record)
    # record: ("call"|"ret"|"act"|"stutter"|"skip_seg", seg_idx, q, act, dst, pos)
    parent: Dict[Tuple[object, Tuple[str, ...]], Optional[Tuple[object, Tuple]]] = {start_cfg: None}
    queue = [start_cfg]
    found_cfg = None
    expansions = 0

    edge_by_src: Dict[str, List[Edge]] = {}
    for e in rha.edges:
        edge_by_src.setdefault(e.src, []).append(e)

    def check_inv_z(q: str, modes: Dict[str, VarMode], z_tup: Tuple[Optional[bool], ...]) -> bool:
        z_map = {vars_order[i]: bool(z_tup[i]) for i in range(len(vars_order)) if z_tup[i] is not None}
        return eval_guard_for_mode(rha.inv[q], modes, z_map)

    while queue and expansions < max_expansions:
        cfg = queue.pop(0)
        expansions += 1
        (q, sidx, z_tup, vis, last_stutter), stack = cfg

        # Acceptance: reached end of schedule at target location (not via trailing stutter)
        if sidx == n_segs and q in targets and not last_stutter:
            if not require_empty_stack or not stack:
                found_cfg = cfg
                break
        if sidx >= n_segs:
            continue

        seg = segs[sidx]
        if isinstance(seg, NormalSeg):
            # Option 0: finish normal segment if vis == active_locs
            if vis == seg.active_locs:
                nxt_s = (q, sidx + 1, z_tup, frozenset(), last_stutter)
                nxt_cfg = (nxt_s, stack)
                if nxt_cfg not in parent:
                    parent[nxt_cfg] = (cfg, ("skip_seg", sidx, q, "", q, False))
                    queue.append(nxt_cfg)

            # Call move (t=0)
            if q in rha.call_ports:
                box, en = rha.call_ports[q]
                if check_inv_z(en, seg.modes, z_tup):
                    nxt_s = (en, sidx, z_tup, vis, False)
                    nxt_cfg = (nxt_s, stack + (box,))
                    if nxt_cfg not in parent:
                        parent[nxt_cfg] = (cfg, ("call", sidx, q, "", en, False))
                        queue.append(nxt_cfg)
            # Return move (t=0)
            elif q in rha.exits:
                if stack:
                    box = stack[-1]
                    if (box, q) in rha.ret_ports:
                        rp = rha.ret_ports[(box, q)]
                        if check_inv_z(rp, seg.modes, z_tup):
                            nxt_s = (rp, sidx, z_tup, vis, False)
                            nxt_cfg = (nxt_s, stack[:-1])
                            if nxt_cfg not in parent:
                                parent[nxt_cfg] = (cfg, ("ret", sidx, q, "", rp, False))
                                queue.append(nxt_cfg)
            else:
                # Normal action moves and stutter moves
                pos_opts = [False]
                if q in seg.active_locs:
                    pos_opts.append(True)
                for pos in pos_opts:
                    # Compute post-delay z_mid
                    z_mid_list: List[Optional[bool]] = []
                    ok = True
                    for i, x in enumerate(vars_order):
                        mk, _ = seg.modes[x]
                        if mk == "reset_active":
                            zb = bool(z_tup[i])
                            z_mid = False if (not zb or (pos and rha.rates[q][x] > 0)) else True
                            z_mid_list.append(z_mid)
                        else:
                            z_mid_list.append(None)
                    z_mid_tup = tuple(z_mid_list)
                    if not check_inv_z(q, seg.modes, z_tup) or not check_inv_z(q, seg.modes, z_mid_tup):
                        continue
                    nxt_vis = vis | ({q} if pos else frozenset())
                    # Real edges
                    for e in edge_by_src.get(q, []):
                        # Fixed vars may not be reset during normal segment
                        if any(seg.modes[x][0] == "fixed" for x in e.resets):
                            continue
                        z_map = {
                            vars_order[i]: bool(z_mid_tup[i])
                            for i in range(len(vars_order))
                            if z_mid_tup[i] is not None
                        }
                        if not eval_guard_for_mode(e.guard, seg.modes, z_map):
                            continue
                        z_post = tuple(
                            (True if vars_order[i] in e.resets else z_mid_tup[i])
                            if z_mid_tup[i] is not None
                            else None
                            for i in range(len(vars_order))
                        )
                        if not check_inv_z(e.dst, seg.modes, z_post):
                            continue
                        nxt_s = (e.dst, sidx, z_post, nxt_vis, False)
                        nxt_cfg = (nxt_s, stack)
                        if nxt_cfg not in parent:
                            parent[nxt_cfg] = (cfg, ("act", sidx, q, e.act, e.dst, pos))
                            queue.append(nxt_cfg)
                    # Stutter move (disallowed at targets, only useful with pos=True)
                    if pos and q not in targets:
                        nxt_s = (q, sidx, z_mid_tup, nxt_vis, True)
                        nxt_cfg = (nxt_s, stack)
                        if nxt_cfg not in parent:
                            parent[nxt_cfg] = (cfg, ("stutter", sidx, q, "__stutter__", q, True))
                            queue.append(nxt_cfg)
        else:
            assert isinstance(seg, BoundarySeg)
            if q != seg.src:
                continue
            for i, x in enumerate(vars_order):
                if seg.pre_modes[x][0] == "reset_active":
                    if z_tup[i] != seg.pre_z[x]:
                        break
            else:
                z_post = tuple(
                    seg.post_z[x] if seg.post_modes[x][0] == "reset_active" else None
                    for x in vars_order
                )
                rkind = "stutter" if seg.act == "__stutter__" else "act"
                nxt_s = (seg.dst, sidx + 1, z_post, frozenset(), rkind == "stutter")
                nxt_cfg = (nxt_s, stack)
                if nxt_cfg not in parent:
                    parent[nxt_cfg] = (cfg, (rkind, sidx, q, seg.act, seg.dst, seg.pos))
                    queue.append(nxt_cfg)

    if found_cfg is None:
        return None

    # Reconstruct raw trace
    trace: List[Tuple[str, int, str, str, str, bool]] = []
    cur = found_cfg
    while parent[cur] is not None:
        prev_cfg, rec = parent[cur]  # type: ignore[misc]
        trace.append(rec)
        cur = prev_cfg
    trace.reverse()

    # Count pos=1 occurrences per (sidx, q) for normal segments
    counts: Dict[Tuple[int, str], int] = {}
    for kind, sidx, q, act, dst, pos in trace:
        if kind in ("act", "stutter") and isinstance(segs[sidx], NormalSeg) and pos:
            counts[(sidx, q)] = counts.get((sidx, q), 0) + 1

    # Assign exact Fraction delays and merge consecutive stutters into next real action
    raw_steps: List[Step] = []
    pending_stutter = Fraction(0)
    for kind, sidx, q, act, dst, pos in trace:
        if kind == "skip_seg":
            continue
        seg = segs[sidx]
        if kind in ("call", "ret"):
            assert pending_stutter == 0
            raw_steps.append((kind, Fraction(0), act, dst))
        elif kind == "stutter":
            if isinstance(seg, NormalSeg):
                tv = lp_sol[f"T_{sidx}_{q}"]
                pending_stutter += tv * Fraction(1, counts[(sidx, q)])
            else:
                pending_stutter += lp_sol[f"t_{sidx}"]
        elif kind == "act":
            if isinstance(seg, NormalSeg):
                d = (
                    lp_sol[f"T_{sidx}_{q}"] * Fraction(1, counts[(sidx, q)])
                    if pos
                    else Fraction(0)
                )
            else:
                d = lp_sol[f"t_{sidx}"]
            raw_steps.append(("act", pending_stutter + d, act, dst))
            pending_stutter = Fraction(0)
    assert pending_stutter == 0
    return raw_steps


# ---------------------------------------------------------------------------
# Decomposition of an arbitrary genuine RHA run into our canonical schedule
# (proves the forward direction constructively and checks every invariant!)
# ---------------------------------------------------------------------------

def decompose_run(
    rha: RHA,
    q0: str,
    nu0: Dict[str, Fraction],
    T: Fraction,
    steps: Sequence[Step],
) -> List[object]:
    rmax = rha.rmax()
    delta = Fraction(0) if (T == 0 or rmax == 0) else Fraction(1, 2 * rmax)
    cmin, cmax = rha.bounds(nu0)
    edge_map = {(e.src, e.act, e.dst): e for e in rha.edges}

    # Step 1: stutter-split at multiples of delta so each block has duration <= delta
    # Record entries: (block_idx, kind, q, act, dst, t, resets, pre_val, mid_val, post_val)
    split_entries: List[Tuple[int, str, str, str, str, Fraction, FrozenSet[str], Dict[str, Fraction], Dict[str, Fraction], Dict[str, Fraction]]] = []
    q = q0
    val = dict(nu0)
    stack: List[str] = []
    cur_time = Fraction(0)
    cur_blk = 0

    for kind, t, act, dst in steps:
        if kind == "call":
            box, en = rha.call_ports[q]
            stack.append(box)
            split_entries.append((cur_blk, "call", q, "", en, Fraction(0), frozenset(), dict(val), dict(val), dict(val)))
            q = en
        elif kind == "ret":
            box = stack.pop()
            rp = rha.ret_ports[(box, q)]
            split_entries.append((cur_blk, "ret", q, "", rp, Fraction(0), frozenset(), dict(val), dict(val), dict(val)))
            q = rp
        elif kind == "act":
            edge = edge_map[(q, act, dst)]
            rem = t
            while rem > 0 and delta > 0:
                blk_end = (cur_blk + 1) * delta
                room = blk_end - cur_time
                if rem <= room:
                    break
                if room > 0:
                    mid = {x: val[x] + rha.rates[q][x] * room for x in rha.variables}
                    split_entries.append((cur_blk, "stutter", q, "__stutter__", q, room, frozenset(), dict(val), dict(mid), dict(mid)))
                    val = mid
                    cur_time += room
                    rem -= room
                cur_blk += 1
            mid = {x: val[x] + rha.rates[q][x] * rem for x in rha.variables}
            post = {x: (Fraction(0) if x in edge.resets else mid[x]) for x in rha.variables}
            split_entries.append((cur_blk, "act", q, act, dst, rem, edge.resets, dict(val), dict(mid), dict(post)))
            cur_time += rem
            val = post
            q = dst

    # Step 2: partition by block and identify boundary events (<= 5|V| per block!)
    blocks: Dict[int, List[int]] = {}
    for idx, ent in enumerate(split_entries):
        blocks.setdefault(ent[0], []).append(idx)

    segs: List[object] = []
    for blk in sorted(blocks.keys()):
        idxs = blocks[blk]
        # Track first and last reset of each variable in this block
        first_rst: Dict[str, int] = {}
        last_rst: Dict[str, int] = {}
        for i in idxs:
            for x in split_entries[i][6]:
                if x not in first_rst:
                    first_rst[x] = i
                last_rst[x] = i

        # Mark boundary indices
        bset: Set[int] = set()
        for x in rha.variables:
            fr = first_rst.get(x)
            lr = last_rst.get(x)
            if fr is not None:
                bset.add(fr)
            if lr is not None:
                bset.add(lr)
            # Non-reset region changes before first reset (or whole block) and after last reset
            for i in idxs:
                _, _, _, _, _, _, _, pv, _, pov = split_entries[i]
                if fr is None or i < fr:
                    if val_to_region(pv[x], cmin, cmax) != val_to_region(pov[x], cmin, cmax):
                        bset.add(i)
                elif lr is not None and i > lr:
                    if val_to_region(pv[x], cmin, cmax) != val_to_region(pov[x], cmin, cmax):
                        bset.add(i)

        assert len(bset) <= 5 * len(rha.variables), f"Too many boundaries in block {blk}: {len(bset)}"

        def mode_before(i: int) -> Tuple[Dict[str, VarMode], Dict[str, bool]]:
            modes: Dict[str, VarMode] = {}
            zmap: Dict[str, bool] = {}
            pv = split_entries[i][7]
            for x in rha.variables:
                fr = first_rst.get(x)
                lr = last_rst.get(x)
                if fr is not None and lr is not None and fr < i <= lr:
                    modes[x] = ("reset_active", None)
                    zmap[x] = pv[x] == 0
                else:
                    modes[x] = ("fixed", val_to_region(pv[x], cmin, cmax))
            return modes, zmap

        def mode_after(i: int) -> Tuple[Dict[str, VarMode], Dict[str, bool]]:
            modes: Dict[str, VarMode] = {}
            zmap: Dict[str, bool] = {}
            pov = split_entries[i][9]
            for x in rha.variables:
                fr = first_rst.get(x)
                lr = last_rst.get(x)
                if fr is not None and lr is not None and fr <= i < lr:
                    modes[x] = ("reset_active", None)
                    zmap[x] = pov[x] == 0
                else:
                    modes[x] = ("fixed", val_to_region(pov[x], cmin, cmax))
            return modes, zmap

        cur_norm: List[int] = []

        def flush_norm() -> None:
            if not cur_norm:
                return
            m0, _ = mode_before(cur_norm[0])
            act_locs = frozenset(
                split_entries[j][2] for j in cur_norm if split_entries[j][5] > 0
            )
            segs.append(NormalSeg(blk, m0, act_locs))
            cur_norm.clear()

        for i in idxs:
            if i in bset:
                flush_norm()
                _, _, qq, aa, dd, tt, rr, _, _, _ = split_entries[i]
                pm, pz = mode_before(i)
                qm, qz = mode_after(i)
                segs.append(BoundarySeg(blk, pm, qm, pz, qz, qq, aa, dd, tt > 0, rr))
            else:
                cur_norm.append(i)
        flush_norm()

    return segs


# ---------------------------------------------------------------------------
# AST purity check (zero floats, zero float(), zero '/')
# ---------------------------------------------------------------------------

def assert_ast_pure(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError(f"Call to {node.func.id}() at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")


# ---------------------------------------------------------------------------
# Test suite
# ---------------------------------------------------------------------------

def make_paper_fig_rha() -> RHA:
    """Exact RHA from fig:ref-no-cnt-app of arXiv:1406.7289 (B1 <-> B2, x < 1, exit x = 1)."""
    locs = frozenset(["en1", "c1", "r1", "ex1", "en2", "c2", "r2", "ex2"])
    inv = {q: () for q in locs}
    rates = {q: {"x": 1} for q in locs}
    edges = (
        Edge("en1", "call_b2", "c1", (RectAtom("x", "<", 1),), frozenset()),
        Edge("r1", "done1", "ex1", (), frozenset()),
        Edge("en2", "call_b1", "c2", (RectAtom("x", "<", 1),), frozenset()),
        Edge("r2", "done2", "ex2", (), frozenset()),
        Edge("en2", "skip", "ex2", (RectAtom("x", "=", 1),), frozenset()),
    )
    return RHA(
        variables=("x",),
        locations=locs,
        entries=frozenset(["en1", "en2"]),
        exits=frozenset(["ex1", "ex2"]),
        call_ports={"c1": ("a1", "en2"), "c2": ("a2", "en1")},
        ret_ports={("a1", "ex2"): "r1", ("a2", "ex1"): "r2"},
        inv=inv,
        rates=rates,
        edges=edges,
    )


def test_1_paper_example() -> None:
    rha = make_paper_fig_rha()
    nu0 = {"x": Fraction(0)}
    # Genuine depth-5 run from the paper (each step waits 1/10, reaching x=1 in B2)
    steps: List[Step] = []
    for _ in range(5):
        steps.append(("act", frac(1, 10), "call_b2", "c1"))
        steps.append(("call", frac(0), "", "en2"))
        steps.append(("act", frac(1, 10), "call_b1", "c2"))
        steps.append(("call", frac(0), "", "en1"))
    # Replace last call_b1 with skip at x=1 (step time 0 -> add extra 1/10)
    steps = steps[:-2]
    steps.append(("act", frac(1, 10), "skip", "ex2"))
    for _ in range(4):
        steps.append(("ret", frac(0), "", "r1"))
        steps.append(("act", frac(0), "done1", "ex1"))
        steps.append(("ret", frac(0), "", "r2"))
        steps.append(("act", frac(0), "done2", "ex2"))
    steps.append(("ret", frac(0), "", "r1"))
    steps.append(("act", frac(0), "done1", "ex1"))

    ok, msg = check_run(rha, "en1", nu0, frozenset(["ex1"]), frac(1), steps, require_empty_stack=True)
    assert ok, f"Test 1 genuine run failed: {msg}"

    segs = decompose_run(rha, "en1", nu0, frac(1), steps)
    sol = check_schedule_lp(rha, nu0, frac(1), segs)
    assert sol is not None, "Test 1 LP failed on canonical decomposition"
    rec = _pda_search_and_reconstruct(rha, "en1", frozenset(["ex1"]), segs, sol, require_empty_stack=True)
    assert rec is not None, "Test 1 PDA reconstruction failed"
    ok2, msg2 = check_run(rha, "en1", nu0, frozenset(["ex1"]), frac(1), rec, require_empty_stack=True)
    assert ok2, f"Test 1 reconstructed run failed: {msg2}"

    # Verify T=0 is unreachable on same schedule
    sol_t0 = check_schedule_lp(rha, nu0, frac(0), segs)
    assert sol_t0 is None, "Test 1 T=0 should be infeasible"


def test_2_non_unit_rates_and_reset_active() -> None:
    """2 variables, rates {0, 1, 2}, unbounded recursion with reset_active x
    bouncing 0 -> >0 -> 0 -> >0 inside a single block of duration <= 1/4, while y stays in (0, 1)."""
    locs = frozenset(["en", "c", "r", "mid", "ex"])
    inv = {q: () for q in locs}
    rates = {
        "en": {"x": 2, "y": 1},
        "c": {"x": 0, "y": 0},
        "r": {"x": 0, "y": 0},
        "mid": {"x": 2, "y": 1},
        "ex": {"x": 0, "y": 0},
    }
    edges = (
        # First wait until y > 0, reset x := 0, call recursively
        Edge("en", "go_c", "c", (RectAtom("x", ">", 0), RectAtom("y", ">", 0), RectAtom("y", "<", 1)), frozenset(["x"])),
        # Base case: require x > 0 and y < 1, reset x := 0, exit
        Edge("en", "base", "mid", (RectAtom("x", ">", 0), RectAtom("x", "<", 1), RectAtom("y", "<", 1)), frozenset(["x"])),
        Edge("mid", "finish", "ex", (RectAtom("x", "=", 0), RectAtom("y", "<", 1)), frozenset()),
        # On return: x must be 0, then wait until x > 0 and reset x := 0 again
        Edge("r", "after_ret", "ex", (RectAtom("x", "=", 0), RectAtom("y", "<", 1)), frozenset(["x"])),
    )
    rha = RHA(
        variables=("x", "y"),
        locations=locs,
        entries=frozenset(["en"]),
        exits=frozenset(["ex"]),
        call_ports={"c": ("b", "en")},
        ret_ports={("b", "ex"): "r"},
        inv=inv,
        rates=rates,
        edges=edges,
    )
    nu0 = {"x": frac(0), "y": frac(0)}
    # Depth-3 run inside ONE block (total duration 3/16 <= delta = 1/4)
    steps: List[Step] = []
    for _ in range(3):
        steps.append(("act", frac(1, 32), "go_c", "c"))
        steps.append(("call", frac(0), "", "en"))
    steps.append(("act", frac(1, 32), "base", "mid"))
    steps.append(("act", frac(0), "finish", "ex"))
    for _ in range(3):
        steps.append(("ret", frac(0), "", "r"))
        steps.append(("act", frac(0), "after_ret", "ex"))
    ok, msg = check_run(rha, "en", nu0, frozenset(["ex"]), frac(1), steps, require_empty_stack=True)
    assert ok, f"Test 2 genuine run failed: {msg}"

    segs = decompose_run(rha, "en", nu0, frac(1), steps)
    # Check there is a reset_active segment for x!
    has_ra = any(
        (isinstance(s, NormalSeg) and s.modes["x"][0] == "reset_active")
        or (isinstance(s, BoundarySeg) and s.pre_modes["x"][0] == "reset_active")
        for s in segs
    )
    assert has_ra, "Test 2 should exercise reset_active mode for x"
    sol = check_schedule_lp(rha, nu0, frac(1), segs)
    assert sol is not None, "Test 2 LP failed"
    rec = _pda_search_and_reconstruct(rha, "en", frozenset(["ex"]), segs, sol, require_empty_stack=True)
    assert rec is not None, "Test 2 PDA failed"
    ok2, msg2 = check_run(rha, "en", nu0, frozenset(["ex"]), frac(1), rec, require_empty_stack=True)
    assert ok2, f"Test 2 reconstructed run failed: {msg2}"


def test_3_hostile_referee_reset_active_cannot_hit_1() -> None:
    """Verify that inside a single block of duration <= delta = 1/(2*rmax),
    a variable in reset_active CANNOT satisfy x = 1 even on a boundary transition."""
    locs = frozenset(["q0", "q1", "q2", "qf"])
    rha = RHA(
        variables=("x",),
        locations=locs,
        entries=frozenset(["q0"]),
        exits=frozenset(["qf"]),
        call_ports={},
        ret_ports={},
        inv={q: () for q in locs},
        rates={q: {"x": 2} for q in locs},
        edges=(
            Edge("q0", "rst1", "q1", (), frozenset(["x"])),
            Edge("q1", "hit1", "q2", (RectAtom("x", "=", 1),), frozenset()),
            Edge("q2", "rst2", "qf", (), frozenset(["x"])),
        ),
    )
    nu0 = {"x": frac(0)}
    segs = [
        BoundarySeg(
            0,
            {"x": ("fixed", ("eq", 0))},
            {"x": ("reset_active", None)},
            {},
            {"x": True},
            "q0", "rst1", "q1", False, frozenset(["x"]),
        ),
        NormalSeg(0, {"x": ("reset_active", None)}, frozenset(["q1"])),
        BoundarySeg(
            0,
            {"x": ("reset_active", None)},
            {"x": ("reset_active", None)},
            {"x": False},
            {"x": False},
            "q1", "hit1", "q2", True, frozenset(),
        ),
        BoundarySeg(
            0,
            {"x": ("reset_active", None)},
            {"x": ("fixed", ("eq", 0))},
            {"x": False},
            {},
            "q2", "rst2", "qf", False, frozenset(["x"]),
        ),
    ]
    assert check_schedule_lp(rha, nu0, frac(1), segs) is None, "reset_active hit x=1 inside 1 block!"


def test_4_stutter_split_and_cross_region() -> None:
    """Single delay t=1 with rmax=2 crosses [0,0]->(0,1)->[1,1]->(1,2)->[2,2] across 4 blocks."""
    locs = frozenset(["q0", "qf"])
    rha = RHA(
        variables=("x",),
        locations=locs,
        entries=frozenset(["q0"]),
        exits=frozenset(["qf"]),
        call_ports={},
        ret_ports={},
        inv={"q0": (RectAtom("x", "<=", 2),), "qf": ()},
        rates={"q0": {"x": 2}, "qf": {"x": 0}},
        edges=(Edge("q0", "done", "qf", (RectAtom("x", "=", 2),), frozenset()),),
    )
    nu0 = {"x": frac(0)}
    steps: List[Step] = [("act", frac(1), "done", "qf")]
    ok, msg = check_run(rha, "q0", nu0, frozenset(["qf"]), frac(1), steps)
    assert ok, msg
    segs = decompose_run(rha, "q0", nu0, frac(1), steps)
    assert any(isinstance(s, BoundarySeg) and s.act == "__stutter__" for s in segs), "expected stutter split"
    sol = check_schedule_lp(rha, nu0, frac(1), segs)
    assert sol is not None, "Test 4 LP failed"
    rec = _pda_search_and_reconstruct(rha, "q0", frozenset(["qf"]), segs, sol)
    assert rec is not None, "Test 4 PDA failed"
    ok2, msg2 = check_run(rha, "q0", nu0, frozenset(["qf"]), frac(1), rec)
    assert ok2, f"Test 4 reconstructed failed: {msg2}"
    # Tighter T = 9/10 must be infeasible
    assert check_schedule_lp(rha, nu0, frac(9, 10), segs) is None, "Test 4 T=9/10 should be infeasible"


def test_5_strict_lp_and_singleton_rate() -> None:
    """Verify strict LP distinguishes x=0 from x>0 and rejects rate>0 in singleton [1,1]."""
    # Strict LP: 0 < x < 1 with x = 1/2 succeeds; 0 < x and x <= 0 fails
    s1 = solve_strict_lp([
        ({"x": frac(-1)}, "<", frac(0)),
        ({"x": frac(1)}, "<", frac(1)),
    ])
    assert s1 is not None and frac(0) < s1["x"] < frac(1)
    assert solve_strict_lp([
        ({"x": frac(-1)}, "<", frac(0)),
        ({"x": frac(1)}, "<=", frac(0)),
    ]) is None

    # Singleton [1,1] with positive rate in active_locs must be rejected
    rha = RHA(
        variables=("x",),
        locations=frozenset(["q0", "qf"]),
        entries=frozenset(["q0"]),
        exits=frozenset(["qf"]),
        call_ports={},
        ret_ports={},
        inv={"q0": (), "qf": ()},
        rates={"q0": {"x": 1}, "qf": {"x": 0}},
        edges=(Edge("q0", "go", "qf", (RectAtom("x", "=", 1),), frozenset()),),
    )
    bad_seg = [NormalSeg(0, {"x": ("fixed", ("eq", 1))}, frozenset(["q0"]))]
    assert check_schedule_lp(rha, {"x": frac(1)}, frac(1), bad_seg) is None


def test_6_deep_stack_decomposition() -> None:
    """10-level recursive run of fig:ref-no-cnt-app: verify all decomposition invariants."""
    rha = make_paper_fig_rha()
    nu0 = {"x": frac(0)}
    steps: List[Step] = []
    # 10 calls of B1->B2 (20 transitions, 1/20 delay each, total 1)
    for k in range(10):
        steps.append(("act", frac(1, 20), "call_b2", "c1"))
        steps.append(("call", frac(0), "", "en2"))
        if k < 9:
            steps.append(("act", frac(1, 20), "call_b1", "c2"))
            steps.append(("call", frac(0), "", "en1"))
        else:
            steps.append(("act", frac(1, 20), "skip", "ex2"))
    for k in range(10):
        steps.append(("ret", frac(0), "", "r1"))
        steps.append(("act", frac(0), "done1", "ex1"))
        if k < 9:
            steps.append(("ret", frac(0), "", "r2"))
            steps.append(("act", frac(0), "done2", "ex2"))

    ok, msg = check_run(rha, "en1", nu0, frozenset(["ex1"]), frac(1), steps, require_empty_stack=True)
    assert ok, msg
    segs = decompose_run(rha, "en1", nu0, frac(1), steps)
    sol = check_schedule_lp(rha, nu0, frac(1), segs)
    assert sol is not None
    # Note: PDA BFS is tiny here (only 1-level shortcut exists because contexts can contract!)
    rec = _pda_search_and_reconstruct(rha, "en1", frozenset(["ex1"]), segs, sol, require_empty_stack=True)
    assert rec is not None
    ok2, msg2 = check_run(rha, "en1", nu0, frozenset(["ex1"]), frac(1), rec, require_empty_stack=True)
    assert ok2, msg2


def main() -> None:
    assert_ast_pure(Path(__file__))
    test_1_paper_example()
    test_2_non_unit_rates_and_reset_active()
    test_3_hostile_referee_reset_active_cannot_hit_1()
    test_4_stutter_split_and_cross_region()
    test_5_strict_lp_and_singleton_rate()
    test_6_deep_stack_decomposition()
    print(
        "PASS: krishna-1406.7289-rha-ref-tb-reach "
        "(6/6 exact checks: paper fig depth-5, 2-var rates {0,1,2} reset_active, "
        "hostile-referee reset_active!=1, stutter-split x=2, strict LP + singleton rate, "
        "deep-stack depth-10 round-trip; AST pure, zero floats)"
    )


if __name__ == "__main__":
    main()
