#!/usr/bin/env python3
"""Exact zero-float mechanical verifier for PROOF.md on
Grohe-Schweikardt (arXiv:cs/0502047v3) FO^k succinctness.

Checks:
1. Self-audit: no floating-point literals or float() calls in this file.
2. Exact fixed-width Stockmeyer encoding nu_j(n) and length bound L_j <= 5 * T_{j-1}^2.
3. Self-synchronizing binary code c: A_q -> {0,1}+ (equal length 6 for c(0), c(1),
   unique '11' block-start delimiter, exact unique decodability, fixed total length
   under arbitrary edge-bit flips).
4. Exact AST construction, variable-count audit, size audit, and semantic evaluation
   of the FO^3(A_q) and FO^4(A_q) and FO^{t+2}({0,1}) formulas (equal_j, inc_j,
   all0_j, all1_j, ok_local, ok_j, ok_hypergraph, is_kclique, and binary translation).
5. Exact AST construction, 4-variable audit, and semantic evaluation of the FO^4(<)
   distance delta_K(x,y) and bit-extraction beta_{r,i} formulas used in Proposition 3.
6. Exact integer-arithmetic (Fraction/int) verification of Theorem 1's parameter
   inequalities, worst-pair lemma, and p-biased derivative-Parseval & symmetrization
   identities.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from fractions import Fraction
import itertools
import math
from pathlib import Path
import sys
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Exact integer helpers
# ---------------------------------------------------------------------------

def tower(h: int) -> int:
    val = 1
    for _ in range(h):
        val = 1 << val
    return val


def nu_length(j: int) -> int:
    length = 2  # L_0 = |<_0 >_0|
    for i in range(1, j + 1):
        length = 2 + tower(i - 1) * (length + 1)
    return length


# ---------------------------------------------------------------------------
# 2. First-order logic AST (syntax tree, exact size & variable set)
# ---------------------------------------------------------------------------

class Formula:
    def size(self) -> int:
        raise NotImplementedError

    def all_vars(self) -> FrozenSet[str]:
        raise NotImplementedError

    def free_vars(self) -> FrozenSet[str]:
        raise NotImplementedError

    def rename(self, mapping: Dict[str, str]) -> "Formula":
        raise NotImplementedError

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        raise NotImplementedError


@dataclass(frozen=True)
class Eq(Formula):
    x: str
    y: str

    def size(self) -> int:
        return 1

    def all_vars(self) -> FrozenSet[str]:
        return frozenset((self.x, self.y))

    def free_vars(self) -> FrozenSet[str]:
        return frozenset((self.x, self.y))

    def rename(self, m: Dict[str, str]) -> Formula:
        return Eq(m.get(self.x, self.x), m.get(self.y, self.y))

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        return env[self.x] == env[self.y]


@dataclass(frozen=True)
class Lt(Formula):
    x: str
    y: str

    def size(self) -> int:
        return 1

    def all_vars(self) -> FrozenSet[str]:
        return frozenset((self.x, self.y))

    def free_vars(self) -> FrozenSet[str]:
        return frozenset((self.x, self.y))

    def rename(self, m: Dict[str, str]) -> Formula:
        return Lt(m.get(self.x, self.x), m.get(self.y, self.y))

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        return env[self.x] < env[self.y]


@dataclass(frozen=True)
class Pred(Formula):
    name: str
    x: str

    def size(self) -> int:
        return 1

    def all_vars(self) -> FrozenSet[str]:
        return frozenset((self.x,))

    def free_vars(self) -> FrozenSet[str]:
        return frozenset((self.x,))

    def rename(self, m: Dict[str, str]) -> Formula:
        return Pred(self.name, m.get(self.x, self.x))

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        return env[self.x] in preds[self.name]


@dataclass(frozen=True)
class Not(Formula):
    sub: Formula

    def size(self) -> int:
        return 1 + self.sub.size()

    def all_vars(self) -> FrozenSet[str]:
        return self.sub.all_vars()

    def free_vars(self) -> FrozenSet[str]:
        return self.sub.free_vars()

    def rename(self, m: Dict[str, str]) -> Formula:
        return Not(self.sub.rename(m))

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        return not self.sub.eval(n, preds, env)


@dataclass(frozen=True)
class And(Formula):
    left: Formula
    right: Formula

    def size(self) -> int:
        return 1 + self.left.size() + self.right.size()

    def all_vars(self) -> FrozenSet[str]:
        return self.left.all_vars() | self.right.all_vars()

    def free_vars(self) -> FrozenSet[str]:
        return self.left.free_vars() | self.right.free_vars()

    def rename(self, m: Dict[str, str]) -> Formula:
        return And(self.left.rename(m), self.right.rename(m))

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        return self.left.eval(n, preds, env) and self.right.eval(n, preds, env)


@dataclass(frozen=True)
class Or(Formula):
    left: Formula
    right: Formula

    def size(self) -> int:
        return 1 + self.left.size() + self.right.size()

    def all_vars(self) -> FrozenSet[str]:
        return self.left.all_vars() | self.right.all_vars()

    def free_vars(self) -> FrozenSet[str]:
        return self.left.free_vars() | self.right.free_vars()

    def rename(self, m: Dict[str, str]) -> Formula:
        return Or(self.left.rename(m), self.right.rename(m))

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        return self.left.eval(n, preds, env) or self.right.eval(n, preds, env)


@dataclass(frozen=True)
class Exists(Formula):
    x: str
    sub: Formula

    def size(self) -> int:
        return 1 + self.sub.size()

    def all_vars(self) -> FrozenSet[str]:
        return frozenset((self.x,)) | self.sub.all_vars()

    def free_vars(self) -> FrozenSet[str]:
        return self.sub.free_vars() - frozenset((self.x,))

    def rename(self, m: Dict[str, str]) -> Formula:
        return Exists(m.get(self.x, self.x), self.sub.rename(m))

    def eval(self, n: int, preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> bool:
        old = env.get(self.x)
        for v in range(n):
            env[self.x] = v
            if self.sub.eval(n, preds, env):
                if old is None:
                    del env[self.x]
                else:
                    env[self.x] = old
                return True
        if old is None:
            del env[self.x]
        else:
            env[self.x] = old
        return False


def Forall(x: str, sub: Formula) -> Formula:
    return Not(Exists(x, Not(sub)))


def Imp(a: Formula, b: Formula) -> Formula:
    return Or(Not(a), b)


def Iff(a: Formula, b: Formula) -> Formula:
    return And(Imp(a, b), Imp(b, a))


def conj(fs: Sequence[Formula], default_var: str = "x0") -> Formula:
    if not fs:
        return Eq(default_var, default_var)
    res = fs[0]
    for f in fs[1:]:
        res = And(res, f)
    return res


def disj(fs: Sequence[Formula], default_var: str = "x0") -> Formula:
    if not fs:
        return Not(Eq(default_var, default_var))
    res = fs[0]
    for f in fs[1:]:
        res = Or(res, f)
    return res


def string_to_struct(seq: Sequence[str], alphabet: Sequence[str]) -> Tuple[int, Dict[str, FrozenSet[int]]]:
    pos: Dict[str, Set[int]] = {sym: set() for sym in alphabet}
    for i, sym in enumerate(seq):
        assert sym in pos, f"unknown symbol {sym}"
        pos[sym].add(i)
    return len(seq), {k: frozenset(v) for k, v in pos.items()}


def _is_no_between(f: Formula, a: str, b: str) -> bool:
    if isinstance(f, Not) and isinstance(f.sub, Exists):
        z = f.sub.x
        s = f.sub.sub
        if z != a and z != b and isinstance(s, And):
            if s.left == Lt(a, z) and s.right == Lt(z, b):
                return True
    return False


def _bounds(f: Formula, x: str, lo: int, hi: int, cset: Optional[FrozenSet[int]], preds: Dict[str, FrozenSet[int]], env: Dict[str, int]) -> Tuple[int, int, Optional[FrozenSet[int]]]:
    """Return (lo, hi, cset) such that any v with f[x:=v] True satisfies lo <= v <= hi and (cset is None or v in cset)."""
    if lo > hi or (cset is not None and not cset):
        return (1, 0, frozenset())
    if isinstance(f, Pred) and f.x == x:
        ps = preds[f.name]
        return (lo, hi, ps if cset is None else (cset & ps))
    if isinstance(f, Eq):
        if f.x == x and f.y != x:
            v = env[f.y]
            return (max(lo, v), min(hi, v), cset)
        if f.y == x and f.x != x:
            v = env[f.x]
            return (max(lo, v), min(hi, v), cset)
    if isinstance(f, Lt):
        if f.x == x and f.y != x:
            return (lo, min(hi, env[f.y] - 1), cset)
        if f.y == x and f.x != x:
            return (max(lo, env[f.x] + 1), hi, cset)
        if f.x == x and f.y == x:
            return (1, 0, frozenset())
    if isinstance(f, And):
        lo, hi, cset = _bounds(f.left, x, lo, hi, cset, preds, env)
        lo, hi, cset = _bounds(f.right, x, lo, hi, cset, preds, env)
        if isinstance(f.left, Lt) and _is_no_between(f.right, f.left.x, f.left.y):
            if f.left.y == x and f.left.x != x:
                v = env[f.left.x] + 1
                lo, hi = max(lo, v), min(hi, v)
            elif f.left.x == x and f.left.y != x:
                v = env[f.left.y] - 1
                lo, hi = max(lo, v), min(hi, v)
        return (lo, hi, cset)
    if isinstance(f, Not):
        if isinstance(f.sub, Not):
            return _bounds(f.sub.sub, x, lo, hi, cset, preds, env)
        if isinstance(f.sub, Or):
            lo, hi, cset = _bounds(Not(f.sub.left), x, lo, hi, cset, preds, env)
            return _bounds(Not(f.sub.right), x, lo, hi, cset, preds, env)
        if isinstance(f.sub, Exists):
            # is_min / is_max
            z = f.sub.x
            if f.sub.sub == Lt(z, x) and z != x:
                return (max(lo, 0), min(hi, 0), cset)
    return (lo, hi, cset)


def fast_eval(f: Formula, n: int, preds: Dict[str, FrozenSet[int]], env: Optional[Dict[str, int]] = None) -> bool:
    if env is None:
        env = {}
    if isinstance(f, Eq):
        return env[f.x] == env[f.y]
    if isinstance(f, Lt):
        return env[f.x] < env[f.y]
    if isinstance(f, Pred):
        return env[f.x] in preds[f.name]
    if isinstance(f, Not):
        return not fast_eval(f.sub, n, preds, env)
    if isinstance(f, And):
        if isinstance(f.left, Lt) and _is_no_between(f.right, f.left.x, f.left.y):
            return env[f.left.y] == env[f.left.x] + 1
        return fast_eval(f.left, n, preds, env) and fast_eval(f.right, n, preds, env)
    if isinstance(f, Or):
        return fast_eval(f.left, n, preds, env) or fast_eval(f.right, n, preds, env)
    if isinstance(f, Exists):
        lo, hi, cset = _bounds(f.sub, f.x, 0, n - 1, None, preds, env)
        if lo > hi:
            return False
        old = env.get(f.x)
        if cset is not None:
            it = (v for v in sorted(cset) if lo <= v <= hi)
        else:
            it = range(lo, hi + 1)
        for v in it:
            env[f.x] = v
            if fast_eval(f.sub, n, preds, env):
                if old is None:
                    env.pop(f.x, None)
                else:
                    env[f.x] = old
                return True
        if old is None:
            env.pop(f.x, None)
        else:
            env[f.x] = old
        return False
    raise TypeError(f)


# ---------------------------------------------------------------------------
# 3. Stockmeyer encoding nu_j(n) and binary code c: A_q -> {0,1}+
# ---------------------------------------------------------------------------

def alphabet_Aq(q: int) -> List[str]:
    syms = ["0", "1"]
    for j in range(q + 1):
        syms.append(f"<{j}")
        syms.append(f">{j}")
    syms.append("#")
    syms.append("$")
    return syms


def encode_nu(j: int, val: int) -> List[str]:
    assert 0 <= val < tower(j)
    if j == 0:
        return ["<0", ">0"]
    out = [f"<{j}"]
    width = tower(j - 1)
    for i in range(width):
        out.extend(encode_nu(j - 1, i))
        out.append("1" if ((val >> i) & 1) else "0")
    out.append(f">{j}")
    return out


def encode_hypergraph(q: int, r: int, edges: Set[Tuple[int, ...]]) -> List[str]:
    v = tower(q)
    out: List[str] = []
    for tup in itertools.combinations(range(v), r):
        out.append("$")
        for u in tup:
            out.extend(encode_nu(q, u))
            out.append("#")
        out.append("1" if tup in edges else "0")
    return out


def binary_code_map(q: int) -> Dict[str, str]:
    cmap: Dict[str, str] = {"0": "110010", "1": "110100"}
    tags = [s for s in alphabet_Aq(q) if s not in ("0", "1")]
    for idx, sym in enumerate(tags, start=1):
        cmap[sym] = "11" + ("0" * (idx + 2))
    return cmap


def encode_binary(seq: Sequence[str], cmap: Dict[str, str]) -> str:
    return "".join(cmap[s] for s in seq)


def decode_binary(bits: str, cmap: Dict[str, str]) -> List[str]:
    rev = {v: k for k, v in cmap.items()}
    starts = [i for i in range(len(bits) - 1) if bits[i] == "1" and bits[i + 1] == "1"]
    assert starts and starts[0] == 0
    out: List[str] = []
    for idx, st in enumerate(starts):
        en = starts[idx + 1] if idx + 1 < len(starts) else len(bits)
        tok = bits[st:en]
        assert tok in rev, f"bad token {tok}"
        out.append(rev[tok])
    return out


# ---------------------------------------------------------------------------
# 4. FO formulas over A_q (3 vars for nu, 4 vars for ok_hypergraph, t+2 for clique)
# ---------------------------------------------------------------------------

def pick_unused(pool: Sequence[str], used: Sequence[str]) -> str:
    uset = set(used)
    for v in pool:
        if v not in uset:
            return v
    raise RuntimeError(f"no unused variable in {pool} outside {used}")


def f_succ(x: str, y: str, z: str) -> Formula:
    return And(Lt(x, y), Not(Exists(z, And(Lt(x, z), Lt(z, y)))))


def f_is_min(x: str, y: str) -> Formula:
    return Not(Exists(y, Lt(y, x)))


def f_is_max(x: str, y: str) -> Formula:
    return Not(Exists(y, Lt(x, y)))


def f_in_block(j: int, x: str, u: str, z: str) -> Formula:
    """u is a <_{j-1} inside the <_j ... >_j block starting at x."""
    return And(
        And(Lt(x, u), Pred(f"<{j-1}", u)),
        Not(Exists(z, And(And(Lt(x, z), Lt(z, u)), Pred(f">{j}", z)))),
    )


def f_has_bit(j_sub: int, bit_sym: str, u: str, y: str, z: str) -> Formula:
    """u starts a <_{j_sub} block whose immediately following bit symbol is bit_sym."""
    first_close = And(
        And(Lt(u, y), Pred(f">{j_sub}", y)),
        Not(Exists(z, And(And(Lt(u, z), Lt(z, y)), Pred(f">{j_sub}", z)))),
    )
    bit_check = Exists(z, And(f_succ(y, z, u), Pred(bit_sym, z)))
    return Exists(y, And(first_close, bit_check))


def f_equal(j: int, x: str, y: str, z: str) -> Formula:
    if j == 0:
        return Eq(x, x)
    inner = Imp(
        f_equal(j - 1, z, x, y),
        Iff(f_has_bit(j - 1, "1", z, x, y), f_has_bit(j - 1, "1", x, z, y)),
    )
    return Forall(z, Imp(f_in_block(j, x, z, y), Forall(x, Imp(f_in_block(j, y, x, z), inner))))


def f_all_bit(j: int, bit_sym: str, x: str, y: str, z: str) -> Formula:
    if j == 0:
        return Eq(x, x)
    return Forall(z, Imp(f_in_block(j, x, z, y), f_has_bit(j - 1, bit_sym, z, x, y)))


def f_all1_before(j: int, u: str, y: str, z: str) -> Formula:
    """Every <_{j-1} to the left of u with no <_j between them has bit 1."""
    cond = And(
        And(Lt(y, u), Pred(f"<{j-1}", y)),
        Not(Exists(z, And(And(Lt(y, z), Lt(z, u)), Pred(f"<{j}", z)))),
    )
    return Forall(y, Imp(cond, f_has_bit(j - 1, "1", y, z, u)))


def f_inc(j: int, x: str, y: str, z: str) -> Formula:
    assert j >= 1
    not_max = Exists(z, And(f_in_block(j, x, z, y), f_has_bit(j - 1, "0", z, x, y)))
    b_z = f_has_bit(j - 1, "1", z, x, y)
    b_x = f_has_bit(j - 1, "1", x, z, y)
    a1b = f_all1_before(j, z, x, y)
    bit_rel = Iff(b_x, Or(And(a1b, Not(b_z)), And(Not(a1b), b_z)))
    match = Forall(
        z,
        Imp(
            f_in_block(j, x, z, y),
            Forall(x, Imp(f_in_block(j, y, x, z), Imp(f_equal(j - 1, z, x, y), bit_rel))),
        ),
    )
    return And(not_max, match)


def f_next_sym_in(x: str, syms: Sequence[str], y: str, z: str) -> Formula:
    return Exists(y, And(f_succ(x, y, z), disj([Pred(s, y) for s in syms], y)))


def f_prev_sym_in(x: str, syms: Sequence[str], y: str, z: str) -> Formula:
    return Exists(y, And(f_succ(y, x, z), disj([Pred(s, y) for s in syms], y)))


def f_next_occ(x: str, y: str, sym: str, z: str) -> Formula:
    return And(And(Lt(x, y), Pred(sym, y)), Not(Exists(z, And(And(Lt(x, z), Lt(z, y)), Pred(sym, z)))))


def f_ok_nu_all(q: int, x: str = "x0", y: str = "x1", z: str = "x2") -> Formula:
    clauses: List[Formula] = []
    # Local 2-symbol transitions
    clauses.append(Forall(x, Imp(f_is_min(x, y), Pred("$", x))))
    clauses.append(Forall(x, Imp(f_is_max(x, y), And(Or(Pred("0", x), Pred("1", x)), f_prev_sym_in(x, ["#"], y, z)))))
    clauses.append(Forall(x, Imp(Pred("$", x), f_next_sym_in(x, [f"<{q}"], y, z))))
    for j in range(1, q + 1):
        clauses.append(Forall(x, Imp(Pred(f"<{j}", x), f_next_sym_in(x, [f"<{j-1}"], y, z))))
    clauses.append(Forall(x, Imp(Pred("<0", x), f_next_sym_in(x, [">0"], y, z))))
    for j in range(q):
        clauses.append(Forall(x, Imp(Pred(f">{j}", x), f_next_sym_in(x, ["0", "1"], y, z))))
    clauses.append(Forall(x, Imp(Pred(f">{q}", x), f_next_sym_in(x, ["#"], y, z))))
    clauses.append(Forall(x, Imp(Pred("#", x), f_next_sym_in(x, [f"<{q}", "0", "1"], y, z))))
    for j in range(q):
        # >j -> (0|1) -> (<j or >{j+1})
        clauses.append(
            Forall(
                x,
                Imp(
                    And(Or(Pred("0", x), Pred("1", x)), f_prev_sym_in(x, [f">{j}"], y, z)),
                    f_next_sym_in(x, [f"<{j}", f">{j+1}"], y, z),
                ),
            )
        )
    # # -> (0|1) -> ($ or max)
    clauses.append(
        Forall(
            x,
            Imp(
                And(Or(Pred("0", x), Pred("1", x)), f_prev_sym_in(x, ["#"], y, z)),
                Or(f_is_max(x, y), f_next_sym_in(x, ["$"], y, z)),
            ),
        )
    )
    # Exact allowed predecessors for non-min symbols
    clauses.append(Forall(x, Imp(Pred("<0", x), f_prev_sym_in(x, ["<1", "0", "1"], y, z))))
    clauses.append(Forall(x, Imp(Pred(">0", x), f_prev_sym_in(x, ["<0"], y, z))))
    for j in range(1, q):
        clauses.append(Forall(x, Imp(Pred(f"<{j}", x), f_prev_sym_in(x, [f"<{j+1}", "0", "1"], y, z))))
    clauses.append(Forall(x, Imp(Pred(f"<{q}", x), f_prev_sym_in(x, ["$", "#"], y, z))))
    for j in range(1, q + 1):
        clauses.append(Forall(x, Imp(Pred(f">{j}", x), f_prev_sym_in(x, ["0", "1"], y, z))))
    clauses.append(Forall(x, Imp(Pred("#", x), f_prev_sym_in(x, [f">{q}"], y, z))))
    clauses.append(Forall(x, Imp(Or(Pred("0", x), Pred("1", x)), f_prev_sym_in(x, ["#"] + [f">{j}" for j in range(q)], y, z))))
    clauses.append(Forall(x, Imp(And(Not(f_is_min(x, y)), Pred("$", x)), f_prev_sym_in(x, ["0", "1"], y, z))))
    # Counter checks for j = 1..q (for j=1, T_0=1 so <1 <0 >0 (0|1) >1)
    for j in range(1, q + 1):
        # First <_{j-1} right after <_j is all 0
        clauses.append(
            Forall(x, Imp(Pred(f"<{j}", x), Exists(y, And(f_succ(x, y, z), f_all_bit(j - 1, "0", y, x, z)))))
        )
        # Last <_{j-1} immediately preceding >_j (inside same <_j..>_j block) is all 1
        last_cond = And(
            And(Pred(f"<{j-1}", x), Pred(f">{j}", y)),
            And(Lt(x, y), Not(Exists(z, And(And(Lt(x, z), Lt(z, y)), Or(Pred(f"<{j-1}", z), Pred(f"<{j}", z)))))),
        )
        clauses.append(Forall(x, Forall(y, Imp(last_cond, f_all_bit(j - 1, "1", x, y, z)))))
        # Consecutive <_{j-1} inside same <_j..>_j block
        consec = And(
            And(Pred(f"<{j-1}", x), Pred(f"<{j-1}", y)),
            And(Lt(x, y), Not(Exists(z, And(And(Lt(x, z), Lt(z, y)), Or(Pred(f"<{j-1}", z), Pred(f">{j}", z)))))),
        )
        if j == 1:
            clauses.append(Forall(x, Forall(y, Not(consec))))
        else:
            clauses.append(Forall(x, Forall(y, Imp(consec, f_inc(j - 1, x, y, z)))))
    return conj(clauses, x)


def f_slot(q: int, a: int, u: str, z: str, w: str) -> Formula:
    """z is the a-th <_q (1-indexed) inside the $-record starting at u (3 vars)."""
    assert a >= 1
    if a == 1:
        return And(f_succ(u, z, w), Pred(f"<{q}", z))
    next_in_rec = And(
        f_next_occ(w, z, f"<{q}", u),
        Not(Exists(u, And(And(Lt(w, u), Lt(u, z)), Pred("$", u)))),
    )
    return Exists(w, And(f_slot(q, a - 1, u, w, z), next_in_rec))


def f_rel_vert(q: int, rel_kind: str, a: int, b: int, u: str, v: str, z: str, w: str, aux_b: Optional[str] = None) -> Formula:
    """Applies equal_q or inc_q to slot a of u and slot b of v (4 vars)."""
    if rel_kind == "eq":
        core = f_equal(q, z, w, u)
    else:
        assert rel_kind == "inc"
        core = f_inc(q, z, w, u)
    if aux_b is None:
        assert u != v, "pass distinct aux_b when u == v"
        aux_b = u
    assert aux_b not in (v, w) and z not in (u, v) and w not in (u, v, z)
    return Exists(z, And(f_slot(q, a, u, z, w), Exists(w, And(f_slot(q, b, v, w, aux_b), core))))


def f_slot_all(q: int, bit_sym: str, a: int, u: str, z: str, w: str) -> Formula:
    return Exists(z, And(f_slot(q, a, u, z, w), f_all_bit(q, bit_sym, z, u, w)))


def f_edge_bit1(q: int, r: int, u: str, z: str, w: str, p: str) -> Formula:
    """The $-record starting at u has edge bit 1 after its r-th <_q block and #."""
    close_q = f_next_occ(z, w, f">{q}", p)
    hash_then_1 = Exists(p, And(f_succ(w, p, z), And(Pred("#", p), Exists(w, And(f_succ(p, w, z), Pred("1", w))))))
    return Exists(z, And(f_slot(q, r, u, z, w), Exists(w, And(close_q, hash_then_1))))


def f_ok_hypergraph(q: int, r: int) -> Formula:
    x, y, z, w = "x0", "x1", "x2", "x3"
    clauses: List[Formula] = [f_ok_nu_all(q, x, y, z)]
    # Every $-record has exactly r occurrences of <_q
    has_r = Exists(z, f_slot(q, r, x, z, w))
    no_r1 = Not(Exists(z, f_slot(q, r + 1, x, z, w)))
    clauses.append(Forall(x, Imp(Pred("$", x), And(has_r, no_r1))))
    # First record is (0, 1, ..., r-1)
    first_c = [f_slot_all(q, "0", 1, x, z, w)] + [f_rel_vert(q, "inc", i, i + 1, x, x, z, w, y) for i in range(1, r)]
    clauses.append(Forall(x, Imp(f_is_min(x, y), conj(first_c, x))))
    # Last record is (V-r, ..., V-1)
    is_last_rec = And(Pred("$", x), Not(Exists(y, And(Lt(x, y), Pred("$", y)))))
    last_c = [f_slot_all(q, "1", r, x, z, w)] + [f_rel_vert(q, "inc", i, i + 1, x, x, z, w, y) for i in range(1, r)]
    clauses.append(Forall(x, Imp(is_last_rec, conj(last_c, x))))
    # Consecutive records x < y are consecutive in lex order
    pivot_cases: List[Formula] = []
    for p in range(1, r + 1):
        pc: List[Formula] = []
        # Suffix p+1..r of x is (V-(r-p), ..., V-1)
        if p < r:
            pc.append(f_slot_all(q, "1", r, x, z, w))
            for i in range(p + 1, r):
                pc.append(f_rel_vert(q, "inc", i, i + 1, x, x, z, w, y))
            pc.append(Not(f_rel_vert(q, "inc", p, p + 1, x, x, z, w, y)))
        else:
            pc.append(Not(f_slot_all(q, "1", r, x, z, w)))
        # Prefix 1..p-1 unchanged
        for i in range(1, p):
            pc.append(f_rel_vert(q, "eq", i, i, x, y, z, w))
        # Pivot incremented
        pc.append(f_rel_vert(q, "inc", p, p, x, y, z, w))
        # Suffix p+1..r of y is v'_p+1, v'_p+2, ...
        for i in range(p, r):
            pc.append(f_rel_vert(q, "inc", i, i + 1, y, y, z, w, x))
        pivot_cases.append(conj(pc, x))
    consec_rec = f_next_occ(x, y, "$", z)
    clauses.append(Forall(x, Imp(Pred("$", x), Forall(y, Imp(consec_rec, disj(pivot_cases, x))))))
    return conj(clauses, x)


def f_has_k_edges_clique(q: int, r: int, k_edges: int) -> Formula:
    """Tests whether H contains a (k_edges * r)-hyperclique using max(4, k_edges + 1) variables
    (which equals k_edges + 1 for all k_edges >= 3)."""
    assert k_edges >= 2
    pool = [f"x{i}" for i in range(max(4, k_edges + 1))]
    evars = pool[:k_edges]
    fvar = pool[k_edges]
    clauses: List[Formula] = [Pred("$", e) for e in evars]
    for i in range(k_edges):
        for j in range(i + 1, k_edges):
            z = pick_unused(pool, [evars[i], evars[j]])
            w = pick_unused(pool, [evars[i], evars[j], z])
            for a in range(1, r + 1):
                for b in range(1, r + 1):
                    clauses.append(Not(f_rel_vert(q, "eq", a, b, evars[i], evars[j], z, w)))
    slots = [(i, a) for i in range(k_edges) for a in range(1, r + 1)]
    for subset in itertools.combinations(slots, r):
        fz = pick_unused(pool, [fvar])
        fw = pick_unused(pool, [fvar, fz])
        fp = pick_unused(pool, [fvar, fz, fw])
        sub_c = [Pred("$", fvar), f_edge_bit1(q, r, fvar, fz, fw, fp)]
        for i, a in subset:
            z = pick_unused(pool, [evars[i], fvar])
            w = pick_unused(pool, [evars[i], fvar, z])
            sub_c.append(disj([f_rel_vert(q, "eq", a, b, evars[i], fvar, z, w) for b in range(1, r + 1)], fvar))
        clauses.append(Exists(fvar, conj(sub_c, fvar)))
    body = conj(clauses, evars[0])
    for e in reversed(evars):
        body = Exists(e, body)
    return body


# ---------------------------------------------------------------------------
# 5. Binary-alphabet translation (FO^k(A_q) -> FO^k({0,1}), k >= 3)
# ---------------------------------------------------------------------------

def f_bin_start(x: str, y: str, z: str) -> Formula:
    return And(Pred("B1", x), Exists(y, And(f_succ(x, y, z), Pred("B1", y))))


def f_bin_exact_token(tok: str, x: str, y: str, z: str) -> Formula:
    """Checks that starting at x (a '11'-start), the next len(tok) bits match tok,
    and either x+len(tok)-1 is max or x+len(tok) is a '11'-start. Uses 3 vars."""
    assert tok.startswith("110") and tok.endswith("0")

    def tail(idx: int, cur: str, nxt: str, aux: str) -> Formula:
        if idx == len(tok):
            return Or(f_is_max(cur, nxt), Exists(nxt, And(f_succ(cur, nxt, aux), f_bin_start(nxt, cur, aux))))
        bit_pred = "B1" if tok[idx] == "1" else "B0"
        return Exists(nxt, And(And(f_succ(cur, nxt, aux), Pred(bit_pred, nxt)), tail(idx + 1, nxt, cur, aux)))

    return And(Pred("B1", x), tail(1, x, y, z))


def translate_to_binary(phi: Formula, q: int, pool: Sequence[str]) -> Formula:
    assert len(pool) >= 3
    cmap = binary_code_map(q)
    token_cache: Dict[Tuple[str, str], Formula] = {}

    def get_tok(sym: str, x: str) -> Formula:
        key = (sym, x)
        if key not in token_cache:
            y = pick_unused(pool, [x])
            z = pick_unused(pool, [x, y])
            token_cache[key] = f_bin_exact_token(cmap[sym], x, y, z)
        return token_cache[key]

    def tr(f: Formula) -> Formula:
        if isinstance(f, (Eq, Lt)):
            return f
        if isinstance(f, Pred):
            return get_tok(f.name, f.x)
        if isinstance(f, Not):
            return Not(tr(f.sub))
        if isinstance(f, And):
            return And(tr(f.left), tr(f.right))
        if isinstance(f, Or):
            return Or(tr(f.left), tr(f.right))
        if isinstance(f, Exists):
            y = pick_unused(pool, [f.x])
            z = pick_unused(pool, [f.x, y])
            return Exists(f.x, And(f_bin_start(f.x, y, z), tr(f.sub)))
        raise TypeError(f)

    x, y, z = pool[0], pool[1], pool[2]
    starts_at_min = Forall(x, Imp(f_is_min(x, y), f_bin_start(x, y, z)))
    all_valid = Forall(x, Imp(f_bin_start(x, y, z), disj([get_tok(s, x) for s in alphabet_Aq(q)], x)))
    return And(And(starts_at_min, all_valid), tr(phi))


# ---------------------------------------------------------------------------
# 6. FO^4(<) distance and bit-extraction formulas (Proposition 3)
# ---------------------------------------------------------------------------

def fo4_delta(k: int, x: str, y: str, z: str, u: str) -> Formula:
    """|x - y| = k in FO^4(<)."""
    if k == 0:
        return Eq(x, y)
    if k == 1:
        return Or(f_succ(x, y, z), f_succ(y, x, z))
    if k % 2 == 0:
        m = k // 2
        return And(
            Not(Eq(x, y)),
            Exists(z, Forall(u, Imp(Or(Eq(u, x), Eq(u, y)), fo4_delta(m, z, u, x, y)))),
        )
    return Exists(
        z,
        And(
            And(fo4_delta(1, x, z, y, u), Or(And(Lt(x, z), Lt(z, y)), And(Lt(y, z), Lt(z, x)))),
            fo4_delta(k - 1, z, y, x, u),
        ),
    )


def fo4_ge(k: int, x: str, y: str, z: str, u: str) -> Formula:
    """y - x >= k in FO^4(<)."""
    return Exists(z, And(And(Or(Lt(x, z), Eq(x, z)), Or(Lt(z, y), Eq(z, y))), fo4_delta(k, x, z, y, u)))


def fo4_bit(j: int, i: int, x: str, y: str, z: str, u: str) -> Formula:
    """0 <= y - x < 2^{j+1} and bit i of (y - x) is 1, in FO^4(<)."""
    assert j >= i >= 0
    if j == i:
        return And(fo4_ge(1 << i, x, y, z, u), Not(fo4_ge(1 << (i + 1), x, y, z, u)))
    p2 = 1 << j
    stay = And(Not(fo4_ge(p2, x, y, z, u)), Eq(z, x))
    step = And(And(fo4_ge(p2, x, y, z, u), Lt(x, z)), fo4_delta(p2, x, z, y, u))
    return Exists(z, And(Or(stay, step), fo4_bit(j - 1, i, z, y, x, u)))


def fo4_beta(r_bits: int, i: int) -> Formula:
    """Sentence holding on A_N iff N < 2^{r_bits+1} and bit i of N is 1."""
    return Exists(
        "x0",
        Exists(
            "x1",
            And(And(f_is_min("x0", "x2"), f_is_max("x1", "x2")), fo4_bit(r_bits, i, "x0", "x1", "x2", "x3")),
        ),
    )


# ---------------------------------------------------------------------------
# 7. Exact tests
# ---------------------------------------------------------------------------

def test_no_floats() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"float name at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")
    print("[OK] AST zero-float audit passed (no float literals, float(), or '/').")


def test_stockmeyer_lengths_and_code() -> None:
    for j in range(1, 5):
        lj = nu_length(j)
        tj1 = tower(j - 1)
        assert lj <= 5 * tj1 * tj1, (j, lj, tj1)
    assert (1 << 16) >= 16 * 16 + 1
    # Check nu_j exact length for j = 0, 1, 2, 3
    for j in range(4):
        for val in range(tower(j)):
            s = encode_nu(j, val)
            assert len(s) == nu_length(j)
    # Check binary code for q = 1, 2, 3
    for q in (1, 2, 3):
        cmap = binary_code_map(q)
        assert len(cmap["0"]) == 6 and len(cmap["1"]) == 6
        assert max(len(tok) for tok in cmap.values()) == 2 * q + 8
        assert len(set(cmap.values())) == len(cmap)
        for tok in cmap.values():
            assert tok.startswith("110") and tok.endswith("0")
            ones_pairs = [i for i in range(len(tok) - 1) if tok[i : i + 2] == "11"]
            assert ones_pairs == [0], tok
        # Round-trip decode on a hypergraph string
        if q == 2:
            r = 2
            w_empty = encode_binary(encode_hypergraph(q, r, set()), cmap)
            w_full = encode_binary(encode_hypergraph(q, r, set(itertools.combinations(range(4), 2))), cmap)
            assert len(w_empty) == len(w_full)
            diffs = [i for i in range(len(w_empty)) if w_empty[i] != w_full[i]]
            assert len(diffs) == 2 * math.comb(4, 2)
            assert decode_binary(w_empty, cmap) == encode_hypergraph(q, r, set())
            assert decode_binary(w_full, cmap) == encode_hypergraph(q, r, set(itertools.combinations(range(4), 2)))
    print("[OK] Stockmeyer lengths and self-synchronizing binary code verified.")


def test_stockmeyer_formulas() -> None:
    # Check equal_j, inc_j, all0_j, all1_j for q = 2 (V = 4) and q = 1 (V = 2)
    for q in (1, 2):
        aq = alphabet_Aq(q)
        eq_f = f_equal(q, "x0", "x1", "x2")
        inc_f = f_inc(q, "x0", "x1", "x2")
        a0_f = f_all_bit(q, "0", "x0", "x1", "x2")
        a1_f = f_all_bit(q, "1", "x0", "x1", "x2")
        assert len(eq_f.all_vars()) <= 3
        assert len(inc_f.all_vars()) <= 3
        assert len(a0_f.all_vars()) <= 3
        assert len(a1_f.all_vars()) <= 3
        v = tower(q)
        for m in range(v):
            sm = encode_nu(q, m)
            n_m, p_m = string_to_struct(sm, aq)
            assert fast_eval(a0_f, n_m, p_m, {"x0": 0}) == (m == 0)
            assert fast_eval(a1_f, n_m, p_m, {"x0": 0}) == (m == v - 1)
            for k in range(v):
                sk = encode_nu(q, k)
                comb = sm + ["#"] + sk
                nc, pc = string_to_struct(comb, aq)
                pos_k = len(sm) + 1
                assert fast_eval(eq_f, nc, pc, {"x0": 0, "x1": pos_k}) == (m == k)
                assert fast_eval(inc_f, nc, pc, {"x0": 0, "x1": pos_k}) == (k == m + 1)
                if q == 1:
                    assert eq_f.eval(nc, pc, {"x0": 0, "x1": pos_k}) == (m == k)
                    assert inc_f.eval(nc, pc, {"x0": 0, "x1": pos_k}) == (k == m + 1)
    # Check sizes grow polynomially for q = 1..6 (r = 2, k_edges = 2? use ok_hypergraph r=2 and k_edges=3)
    ok_sizes: List[int] = []
    for q in range(1, 7):
        ok_f = f_ok_hypergraph(q, 2)
        assert len(ok_f.all_vars()) <= 4
        assert ok_f.free_vars() == frozenset()
        ok_sizes.append(ok_f.size())
    # Exact quadratic growth: third differences vanish for q >= 2
    d1 = [ok_sizes[i + 1] - ok_sizes[i] for i in range(len(ok_sizes) - 1)]
    d2 = [d1[i + 1] - d1[i] for i in range(len(d1) - 1)]
    d3 = [d2[i + 1] - d2[i] for i in range(len(d2) - 1)]
    assert d3[1:] == [0] * (len(d3) - 1), f"expected exact quadratic growth for q>=2, got {ok_sizes}, d3={d3}"
    prev_ok = ok_sizes[4]
    # Check hypergraph formula & clique formula on q = 1 (V = 2, r = 1) and q = 1 (V = 2, r = 2)
    # Wait: test ok_hypergraph on q = 2, r = 2 (V = 4, 6 edges) for empty graph + mutations!
    q, r = 2, 2
    aq = alphabet_Aq(q)
    ok_h = f_ok_hypergraph(q, r)
    assert len(ok_h.all_vars()) <= 4
    w0 = encode_hypergraph(q, r, {(0, 1), (2, 3)})
    n0, p0 = string_to_struct(w0, aq)
    assert fast_eval(ok_h, n0, p0, {}) is True
    # Mutations: drop a symbol, swap two records, change first vertex to 1, duplicate record, change last bit's tag
    bad_list = [
        w0[1:],
        w0[:-1],
        w0 + ["0"],
        w0 + w0,
    ]
    # Single-symbol deletion at 10 positions
    for idx in range(0, len(w0), max(1, len(w0) // 10)):
        bad_list.append(w0[:idx] + w0[idx + 1 :])
    # Flip a counter bit inside the first nu_2(0) -> turns (0,1) into (1,1)
    rec0_end = w0.index("$", 1)
    rec0 = w0[:rec0_end]
    rec1_end = w0.index("$", rec0_end + 1)
    rec1 = w0[rec0_end:rec1_end]
    bad_list.append(rec1 + rec0 + w0[rec1_end:])  # swapped order
    bad_list.append(w0[rec0_end:])  # missing first record
    # Replace one vertex bit in nu_2(0)
    mut = list(w0)
    first_zero = mut.index("0")
    mut[first_zero] = "1"
    bad_list.append(mut)
    for bw in bad_list:
        nb, pb = string_to_struct(bw, aq)
        assert fast_eval(ok_h, nb, pb, {}) is False, f"accepted bad string of len {nb}"
    # Check binary translation size is exact cubic (4th differences vanish for q >= 2) and var count <= k_edges + 1
    for k_edges in (3, 4):
        pool = [f"x{i}" for i in range(k_edges + 1)]
        bsizes: List[int] = []
        for qq in range(1, 7):
            ck = f_has_k_edges_clique(qq, 2, k_edges)
            assert len(ck.all_vars()) <= k_edges + 1
            assert ck.free_vars() == frozenset()
            bck = translate_to_binary(And(f_ok_hypergraph(qq, 2), ck), qq, pool)
            assert len(bck.all_vars()) <= k_edges + 1
            assert bck.free_vars() == frozenset()
            bsizes.append(bck.size())
        diffs = bsizes
        for _ in range(4):
            diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
        assert diffs[1:] == [0] * (len(diffs) - 1), f"expected exact cubic growth, got {bsizes}, d4={diffs}"
    # Evaluate ok_hypergraph(q=1, r=1) and r=2 on binary strings
    cmap1 = binary_code_map(1)
    ok_bin = translate_to_binary(f_ok_hypergraph(1, 2), 1, ["x0", "x1", "x2", "x3"])
    assert len(ok_bin.all_vars()) <= 4
    for edges in (set(), {(0, 1)}):
        bits = encode_binary(encode_hypergraph(1, 2, edges), cmap1)
        nb, pb = string_to_struct(["B1" if ch == "1" else "B0" for ch in bits], ["B0", "B1"])
        assert fast_eval(ok_bin, nb, pb, {}) is True
    # Flip a non-edge bit in binary string -> must reject
    bits0 = list(encode_binary(encode_hypergraph(1, 2, set()), cmap1))
    for idx in (0, 1, 2, 5, 10, len(bits0) - 1):
        mb = list(bits0)
        mb[idx] = "0" if mb[idx] == "1" else "1"
        nb, pb = string_to_struct(["B1" if ch == "1" else "B0" for ch in mb], ["B0", "B1"])
        assert fast_eval(ok_bin, nb, pb, {}) is False, f"binary accepted flip at {idx}"
    # Semantic check of f_has_k_edges_clique on q=2, r=1, k_edges=3 (V=4, tests 3-subset of 1-uniform hypergraph)
    ck1 = f_has_k_edges_clique(2, 1, 3)
    assert len(ck1.all_vars()) <= 4
    for subset_size in (0, 1, 2, 3, 4):
        for comb in itertools.combinations(range(4), subset_size):
            edges = {(u,) for u in comb}
            w = encode_hypergraph(2, 1, edges)
            nw, pw = string_to_struct(w, aq)
            got = fast_eval(ck1, nw, pw, {})
            assert got == (subset_size >= 3), (comb, got)
    # Semantic check of f_has_k_edges_clique on q=2, r=2, k_edges=2 (V=4, K_4 in 2-uniform graphs)
    ck4 = f_has_k_edges_clique(2, 2, 2)
    assert len(ck4.all_vars()) <= 4
    all_e = set(itertools.combinations(range(4), 2))
    w_k4 = encode_hypergraph(2, 2, all_e)
    nk4, pk4 = string_to_struct(w_k4, aq)
    assert fast_eval(ck4, nk4, pk4, {}) is True
    for rem in sorted(all_e):
        w_sub = encode_hypergraph(2, 2, all_e - {rem})
        ns, ps = string_to_struct(w_sub, aq)
        assert fast_eval(ck4, ns, ps, {}) is False
    print(f"[OK] Stockmeyer FO formulas verified (ok_hypergraph(q=5,r=2) size={prev_ok}).")


def test_fo4_bit_extraction() -> None:
    empty_preds: Dict[str, FrozenSet[int]] = {}
    # Check delta_K for K = 0..10 on A_10 (universe 0..10, size 11)
    for k in range(11):
        df = fo4_delta(k, "x0", "x1", "x2", "x3")
        assert len(df.all_vars()) <= 4
        assert df.free_vars() <= frozenset(("x0", "x1"))
        for a in range(11):
            for b in range(11):
                assert df.eval(11, empty_preds, {"x0": a, "x1": b}) == (abs(a - b) == k), (k, a, b)
    # Check beta_{2, i} for i = 0, 1, 2 on A_N for N = 0..10 (2^{2+1} = 8)
    for i in range(3):
        bf = fo4_beta(2, i)
        assert len(bf.all_vars()) <= 4
        assert bf.free_vars() == frozenset()
        for n_val in range(11):
            expected = (n_val < 8) and (((n_val >> i) & 1) == 1)
            assert bf.eval(n_val + 1, empty_preds, {}) == expected, (i, n_val)
    # Check polynomial size O(r^2) for beta_{r, 0} up to r = 12
    sizes = [fo4_beta(r_bits, 0).size() for r_bits in range(1, 13)]
    assert sizes[-1] < 20000
    print(f"[OK] FO^4(<) delta_K and beta_{{r,i}} verified (beta_{{12,0}} size={sizes[-1]}).")


def test_theorem1_parameters_and_fourier() -> None:
    # 1. Verify explicit r(t) for t = 3..10 in exact rational/integer arithmetic:
    # Need c_r * b^{r/(r-1)} * (1+xi)^{-1/(r-1)} * (t+1) >= t + 1/2
    # where c_r = ((r-1)/r) * r^{-1/(r-1)}.
    # Raising to (r-1): (r-1)^{r-1} * b^r * (t+1)^{r-1} >= r^r * (1+xi) * (t + 1/2)^{r-1}.
    # Also need gamma = (b / (r*(1+xi)))^{1/(r-1)} >= (r+1)/((t+1)*r),
    # i.e. b * (t+1)^{r-1} * r^{r-2} >= (1+xi) * (r+1)^{r-1}.
    chosen = {}
    for t in range(3, 11):
        b = Fraction(10 * (t + 1) - 1, 10 * (t + 1))
        one_plus_xi = Fraction(10 * (t + 1) + 1, 10 * (t + 1))
        target = Fraction(2 * t + 1, 2)
        found = None
        for r in range(3, 2000):
            lhs = ((r - 1) ** (r - 1)) * (b ** r) * ((t + 1) ** (r - 1))
            rhs = (r ** r) * one_plus_xi * (target ** (r - 1))
            if lhs >= rhs:
                g_lhs = b * ((t + 1) ** (r - 1)) * (r ** (r - 2))
                g_rhs = one_plus_xi * ((r + 1) ** (r - 1))
                if g_lhs >= g_rhs:
                    found = r
                    break
        assert found is not None, f"no r found for t={t}"
        chosen[t] = found

    # 1b. Verify worst-pair inequality F(a1) + F(a2) - F(c) >= F(s_*) exhaustively for r=3, s_*=7
    r_w, s_w = 3, 7
    ln_inv_p = Fraction(1, math.comb(s_w - 1, r_w - 1))
    ln_inv_lam = Fraction(1)
    def F_wp(a: int) -> Fraction:
        return a * ln_inv_lam - math.comb(a, r_w) * ln_inv_p
    for a1 in range(s_w + 1):
        for a2 in range(s_w + 1):
            for c_int in range(min(a1, a2) + 1):
                if a1 + a2 - c_int > s_w:
                    assert F_wp(a1) + F_wp(a2) - F_wp(c_int) >= F_wp(s_w)
    # with p = 1/3 (note sqrt(p(1-p)) cancels in squared form!).
    # E_p[(Delta_J g)^2] = (p(1-p))^{-|J|} * sum_{S >= J} (hat g_p(S))^2
    # where hat g_p(S)^2 = (E_p[g * prod_{e in S} (x_e - p)])^2 / (p(1-p))^{|S|}.
    p = Fraction(1, 3)
    q_prob = Fraction(2, 3)
    pq = p * q_prob

    def mu_p(bits: Tuple[int, ...]) -> Fraction:
        res = Fraction(1)
        for bit in bits:
            res *= p if bit else q_prob
        return res

    # Test several Boolean functions on 3 vars (including majority, AND-of-OR, parity)
    funcs = [
        lambda x: 1 if sum(x) >= 2 else 0,
        lambda x: (x[0] & x[1]) | (x[2] & (1 - x[0])),
        lambda x: x[0] ^ x[1] ^ x[2],
        lambda x: x[0] & x[1] & x[2],
    ]
    domain = list(itertools.product((0, 1), repeat=3))
    subsets = [frozenset(s) for k in range(4) for s in itertools.combinations(range(3), k)]
    for g in funcs:
        hat_sq: Dict[FrozenSet[int], Fraction] = {}
        for s_set in subsets:
            tot = Fraction(0)
            for x in domain:
                prod = Fraction(1)
                for e in s_set:
                    prod *= Fraction(x[e]) - p
                tot += mu_p(x) * g(x) * prod
            hat_sq[s_set] = (tot * tot) * (pq ** (-len(s_set)))
        # Parseval
        lhs_p = sum(mu_p(x) * (g(x) * g(x)) for x in domain)
        assert lhs_p == sum(hat_sq.values())
        # Derivative-Parseval for all J
        for j_set in subsets:
            def delta_j(x: Tuple[int, ...], js: FrozenSet[int] = j_set) -> int:
                acc = 0
                jlist = sorted(js)
                for sub in itertools.product((0, 1), repeat=len(jlist)):
                    y = list(x)
                    zeros = 0
                    for idx, val in zip(jlist, sub):
                        y[idx] = val
                        if val == 0:
                            zeros += 1
                    acc += (-1 if (zeros & 1) else 1) * g(tuple(y))
                return acc

            lhs_d = sum(mu_p(x) * (delta_j(x) ** 2) for x in domain)
            rhs_d = (pq ** (-len(j_set))) * sum(hat_sq[s_set] for s_set in subsets if j_set <= s_set)
            assert lhs_d == rhs_d

        # Symmetrization identity E_Z[hat{f^Z}(U)^2] = sum_{S >= U} 2^{-|S|} hat_sq[S]
        # Compute directly over all pairs (z0, z1) in domain x domain
        for u_set in subsets:
            sym_sum = Fraction(0)
            for z0 in domain:
                w0 = mu_p(z0)
                for z1 in domain:
                    w01 = w0 * mu_p(z1)
                    # hat{f^Z}(U) = (1/8) * sum_y f(Z^y) * prod_{e in U} (2*y_e - 1)
                    coeff = Fraction(0)
                    for y in domain:
                        zy = tuple(z1[e] if y[e] else z0[e] for e in range(3))
                        sgn = 1
                        for e in u_set:
                            sgn *= 2 * y[e] - 1
                        coeff += Fraction(g(zy) * sgn, 8)
                    sym_sum += w01 * coeff * coeff
            rhs_s = sum(Fraction(1, 1 << len(s_set)) * hat_sq[s_set] for s_set in subsets if u_set <= s_set)
            assert sym_sum == rhs_s

    print(f"[OK] Exact integer hyperclique parameters verified: r(t)={chosen}; Fourier identities verified.")


def main() -> None:
    test_no_floats()
    test_stockmeyer_lengths_and_code()
    test_stockmeyer_formulas()
    test_fo4_bit_extraction()
    test_theorem1_parameters_and_fourier()
    print("PASS")


if __name__ == "__main__":
    main()
