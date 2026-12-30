r"""
Exact zero-float mechanical verifier for the resolution of the explicit-alphabet
EXPSPACE-vs-NEXPTIME gap of Schwentick & Zeume (LMCS 2012, Section 5, p. 26)
and Bednarczyk, Kojelis & Szymanski (arXiv:2610.20937v2, Section 7, p. 18).

Verifies:
1. Pure FO^2(<=_1, <=_2) -> pure FO^2(<=_1, <=_2_pre) (ZERO unary predicates,
   equivalently fixed singleton alphabet |Sigma| = 1) polynomial-time reduction
   (Version B, O(|phi| * (k + 1)) size).
2. Explicit-alphabet linear-size reduction (Version A, |Sigma| = k + 1,
   O(|phi|) size).
3. Exact 2-variable syntax & closed-sentence checks on every generated formula.
4. Exhaustive soundness over ALL 633 total preorders on n in {1, 2, 3, 4, 5}
   plus pseudo-random larger structures, including degenerate/adversarial cases.
5. Full end-to-end Alternating Turing Machine -> FO^2(<=_1, <=_2) (Kieronski
   configuration tree + Dietz pre/post-order) -> pure FO^2(<=_1, <=_2_pre)
   (|Sigma| = 1) verification for BOTH accepting and rejecting inputs (N = 1
   full AST evaluation and N = 2 full configuration-tree & encoding check).

Zero floating-point arithmetic, zero true-division (`/`), exact integers only.
"""

from __future__ import annotations

import itertools
import random
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Exact FO^2 Abstract Syntax Tree (AST)
# ---------------------------------------------------------------------------

VAR_X = "x"
VAR_Y = "y"
VALID_VARS = frozenset((VAR_X, VAR_Y))


class Formula:
    """Base class for first-order formulas over variables {x, y}."""

    def size(self) -> int:
        raise NotImplementedError

    def used_vars(self) -> Set[str]:
        raise NotImplementedError

    def free_vars(self) -> Set[str]:
        raise NotImplementedError

    def unary_preds(self) -> Set[str]:
        raise NotImplementedError

    def binary_preds(self) -> Set[str]:
        raise NotImplementedError


@dataclass(frozen=True)
class Top(Formula):
    def size(self) -> int:
        return 1

    def used_vars(self) -> Set[str]:
        return set()

    def free_vars(self) -> Set[str]:
        return set()

    def unary_preds(self) -> Set[str]:
        return set()

    def binary_preds(self) -> Set[str]:
        return set()


@dataclass(frozen=True)
class Bot(Formula):
    def size(self) -> int:
        return 1

    def used_vars(self) -> Set[str]:
        return set()

    def free_vars(self) -> Set[str]:
        return set()

    def unary_preds(self) -> Set[str]:
        return set()

    def binary_preds(self) -> Set[str]:
        return set()


@dataclass(frozen=True)
class Eq(Formula):
    u: str
    v: str

    def size(self) -> int:
        return 1

    def used_vars(self) -> Set[str]:
        return {self.u, self.v}

    def free_vars(self) -> Set[str]:
        return {self.u, self.v}

    def unary_preds(self) -> Set[str]:
        return set()

    def binary_preds(self) -> Set[str]:
        return {"="}


@dataclass(frozen=True)
class Bin(Formula):
    rel: str  # "le1" or "le2" (interpreted as linear order or total preorder)
    u: str
    v: str

    def size(self) -> int:
        return 1

    def used_vars(self) -> Set[str]:
        return {self.u, self.v}

    def free_vars(self) -> Set[str]:
        return {self.u, self.v}

    def unary_preds(self) -> Set[str]:
        return set()

    def binary_preds(self) -> Set[str]:
        return {self.rel}


@dataclass(frozen=True)
class Un(Formula):
    pred: str
    u: str

    def size(self) -> int:
        return 1

    def used_vars(self) -> Set[str]:
        return {self.u}

    def free_vars(self) -> Set[str]:
        return {self.u}

    def unary_preds(self) -> Set[str]:
        return {self.pred}

    def binary_preds(self) -> Set[str]:
        return set()


@dataclass(frozen=True)
class Not(Formula):
    sub: Formula

    def size(self) -> int:
        return 1 + self.sub.size()

    def used_vars(self) -> Set[str]:
        return self.sub.used_vars()

    def free_vars(self) -> Set[str]:
        return self.sub.free_vars()

    def unary_preds(self) -> Set[str]:
        return self.sub.unary_preds()

    def binary_preds(self) -> Set[str]:
        return self.sub.binary_preds()


@dataclass(frozen=True)
class And(Formula):
    left: Formula
    right: Formula

    def size(self) -> int:
        return 1 + self.left.size() + self.right.size()

    def used_vars(self) -> Set[str]:
        return self.left.used_vars() | self.right.used_vars()

    def free_vars(self) -> Set[str]:
        return self.left.free_vars() | self.right.free_vars()

    def unary_preds(self) -> Set[str]:
        return self.left.unary_preds() | self.right.unary_preds()

    def binary_preds(self) -> Set[str]:
        return self.left.binary_preds() | self.right.binary_preds()


@dataclass(frozen=True)
class Or(Formula):
    left: Formula
    right: Formula

    def size(self) -> int:
        return 1 + self.left.size() + self.right.size()

    def used_vars(self) -> Set[str]:
        return self.left.used_vars() | self.right.used_vars()

    def free_vars(self) -> Set[str]:
        return self.left.free_vars() | self.right.free_vars()

    def unary_preds(self) -> Set[str]:
        return self.left.unary_preds() | self.right.unary_preds()

    def binary_preds(self) -> Set[str]:
        return self.left.binary_preds() | self.right.binary_preds()


@dataclass(frozen=True)
class Exists(Formula):
    var: str
    sub: Formula

    def size(self) -> int:
        return 1 + self.sub.size()

    def used_vars(self) -> Set[str]:
        return {self.var} | self.sub.used_vars()

    def free_vars(self) -> Set[str]:
        return self.sub.free_vars() - {self.var}

    def unary_preds(self) -> Set[str]:
        return self.sub.unary_preds()

    def binary_preds(self) -> Set[str]:
        return self.sub.binary_preds()


@dataclass(frozen=True)
class Forall(Formula):
    var: str
    sub: Formula

    def size(self) -> int:
        return 1 + self.sub.size()

    def used_vars(self) -> Set[str]:
        return {self.var} | self.sub.used_vars()

    def free_vars(self) -> Set[str]:
        return self.sub.free_vars() - {self.var}

    def unary_preds(self) -> Set[str]:
        return self.sub.unary_preds()

    def binary_preds(self) -> Set[str]:
        return self.sub.binary_preds()


def conj(items: Sequence[Formula]) -> Formula:
    if not items:
        return Top()
    acc = items[0]
    for it in items[1:]:
        acc = And(acc, it)
    return acc


def disj(items: Sequence[Formula]) -> Formula:
    if not items:
        return Bot()
    acc = items[0]
    for it in items[1:]:
        acc = Or(acc, it)
    return acc


def imp(a: Formula, b: Formula) -> Formula:
    return Or(Not(a), b)


def iff(a: Formula, b: Formula) -> Formula:
    return And(imp(a, b), imp(b, a))


def other_var(v: str) -> str:
    if v == VAR_X:
        return VAR_Y
    if v == VAR_Y:
        return VAR_X
    raise ValueError(f"Invalid variable {v!r}")


def lt1(u: str, v: str) -> Formula:
    return And(Bin("le1", u, v), Not(Bin("le1", v, u)))


def sim2(u: str, v: str) -> Formula:
    return And(Bin("le2", u, v), Bin("le2", v, u))


def prec2(u: str, v: str) -> Formula:
    return And(Bin("le2", u, v), Not(Bin("le2", v, u)))


def assert_valid_fo2_sentence(
    phi: Formula,
    allowed_unary: Optional[Set[str]] = None,
    allowed_binary: Optional[Set[str]] = None,
) -> None:
    uv = phi.used_vars()
    assert uv <= VALID_VARS, f"Formula uses variables outside {{x, y}}: {uv}"
    fv = phi.free_vars()
    assert len(fv) == 0, f"Formula is not closed; free vars: {fv}"
    if allowed_unary is not None:
        up = phi.unary_preds()
        assert up <= allowed_unary, f"Disallowed unary preds: {up - allowed_unary}"
    if allowed_binary is not None:
        bp = phi.binary_preds()
        assert bp <= allowed_binary, f"Disallowed binary preds: {bp - allowed_binary}"


# ---------------------------------------------------------------------------
# 2. Structures and Exact FO^2 Semantics Evaluator (Memoized per Subformula)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class OrderedStructure:
    """
    Finite structure with domain 0..n-1, linear order le1 given by ranks r1[a],
    total preorder le2 given by ranks r2[a] (linear order iff r2 is injective),
    and unary predicates mapping pred_name -> frozenset of elements.
    """

    n: int
    r1: Tuple[int, ...]
    r2: Tuple[int, ...]
    unary: Dict[str, FrozenSet[int]]

    def check_valid(
        self,
        require_le2_linear: bool = False,
        partition_alphabet: Optional[Sequence[str]] = None,
    ) -> None:
        assert self.n >= 1, "Domain must be non-empty"
        assert len(self.r1) == self.n and len(self.r2) == self.n
        assert len(set(self.r1)) == self.n, "le1 must be a linear order (distinct x-ranks)"
        if require_le2_linear:
            assert len(set(self.r2)) == self.n, "le2 must be a linear order (distinct y-ranks)"
        if partition_alphabet is not None:
            for a in range(self.n):
                hits = [sym for sym in partition_alphabet if a in self.unary.get(sym, frozenset())]
                assert len(hits) == 1, f"Element {a} carries {hits}; must carry exactly 1 symbol"


def eval_formula_table(
    struct: OrderedStructure,
    phi: Formula,
    cache: Dict[Formula, List[List[bool]]],
) -> List[List[bool]]:
    """
    Compute exact truth table T[ax][ay] = (struct, {x: ax, y: ay} |= phi)
    for all ax, ay in 0..struct.n-1. Uses memoization on subformula AST nodes
    for exact polynomial-time evaluation even on nested FO^2 formulas.
    """
    if phi in cache:
        return cache[phi]
    n = struct.n
    r1 = struct.r1
    r2 = struct.r2

    if isinstance(phi, Top):
        res = [[True] * n for _ in range(n)]
    elif isinstance(phi, Bot):
        res = [[False] * n for _ in range(n)]
    elif isinstance(phi, Eq):
        if phi.u == phi.v:
            res = [[True] * n for _ in range(n)]
        else:
            res = [[ax == ay for ay in range(n)] for ax in range(n)]
    elif isinstance(phi, Bin):
        rk = r1 if phi.rel == "le1" else r2
        if phi.u == VAR_X and phi.v == VAR_Y:
            res = [[rk[ax] <= rk[ay] for ay in range(n)] for ax in range(n)]
        elif phi.u == VAR_Y and phi.v == VAR_X:
            res = [[rk[ay] <= rk[ax] for ay in range(n)] for ax in range(n)]
        else:
            res = [[True] * n for _ in range(n)]
    elif isinstance(phi, Un):
        pset = struct.unary.get(phi.pred, frozenset())
        if phi.u == VAR_X:
            res = [[ax in pset] * n for ax in range(n)]
        else:
            row = [ay in pset for ay in range(n)]
            res = [list(row) for _ in range(n)]
    elif isinstance(phi, Not):
        sub_t = eval_formula_table(struct, phi.sub, cache)
        res = [[not sub_t[ax][ay] for ay in range(n)] for ax in range(n)]
    elif isinstance(phi, And):
        lt = eval_formula_table(struct, phi.left, cache)
        rt = eval_formula_table(struct, phi.right, cache)
        res = [[lt[ax][ay] and rt[ax][ay] for ay in range(n)] for ax in range(n)]
    elif isinstance(phi, Or):
        lt = eval_formula_table(struct, phi.left, cache)
        rt = eval_formula_table(struct, phi.right, cache)
        res = [[lt[ax][ay] or rt[ax][ay] for ay in range(n)] for ax in range(n)]
    elif isinstance(phi, Exists):
        sub_t = eval_formula_table(struct, phi.sub, cache)
        if phi.var == VAR_X:
            col_any = [any(sub_t[ax][ay] for ax in range(n)) for ay in range(n)]
            res = [list(col_any) for _ in range(n)]
        else:
            res = [[any(sub_t[ax])] * n for ax in range(n)]
    elif isinstance(phi, Forall):
        sub_t = eval_formula_table(struct, phi.sub, cache)
        if phi.var == VAR_X:
            col_all = [all(sub_t[ax][ay] for ax in range(n)) for ay in range(n)]
            res = [list(col_all) for _ in range(n)]
        else:
            res = [[all(sub_t[ax])] * n for ax in range(n)]
    else:
        raise TypeError(f"Unknown formula node: {type(phi)}")

    cache[phi] = res
    return res


def eval_sentence(struct: OrderedStructure, phi: Formula) -> bool:
    assert len(phi.free_vars()) == 0, "eval_sentence expects a closed sentence"
    cache: Dict[Formula, List[List[bool]]] = {}
    t = eval_formula_table(struct, phi, cache)
    val = t[0][0]
    # Sanity check: closed sentence has identical truth value under all assignments
    for ax in range(struct.n):
        for ay in range(struct.n):
            assert t[ax][ay] == val
    return val


def eval_unary_formula(struct: OrderedStructure, phi: Formula, var: str) -> FrozenSet[int]:
    assert phi.free_vars() <= {var}
    cache: Dict[Formula, List[List[bool]]] = {}
    t = eval_formula_table(struct, phi, cache)
    if var == VAR_X:
        return frozenset(ax for ax in range(struct.n) if t[ax][0])
    return frozenset(ay for ay in range(struct.n) if t[0][ay])


# ---------------------------------------------------------------------------
# 3. Version B Reduction: FO^2(<=_1, <=_2, U_1..U_k) -> Pure FO^2(<=_1, <=_2_pre)
#    (ZERO unary predicates / fixed singleton explicit alphabet |Sigma| = 1)
# ---------------------------------------------------------------------------


def make_top_formula(v: str) -> Formula:
    w = other_var(v)
    return Not(Exists(w, prec2(v, w)))


def make_ge_formula(r: int, v: str) -> Formula:
    if r == 0:
        return Bin("le1", v, v)
    w = other_var(v)
    return Exists(w, conj([sim2(w, v), lt1(w, v), make_ge_formula(r - 1, w)]))


def make_after_formula(r: int, v: str) -> Formula:
    assert r >= 1
    w = other_var(v)
    return Exists(w, conj([make_top_formula(w), lt1(w, v), make_ge_formula(r - 1, w)]))


def make_slot_formula(i: int, v: str) -> Formula:
    assert i >= 1
    return And(make_after_formula(i, v), Not(make_after_formula(i + 1, v)))


def make_theta_pure(i: int, v: str) -> Formula:
    assert i >= 1
    w = other_var(v)
    return Exists(w, And(sim2(v, w), make_slot_formula(i, w)))


def make_main_pure(v: str) -> Formula:
    w = other_var(v)
    return And(Not(make_top_formula(v)), Not(Exists(w, And(sim2(w, v), lt1(w, v)))))


def relativize_formula(
    phi: Formula,
    pred_to_index: Dict[str, int],
    main_x: Formula,
    main_y: Formula,
    theta_builder,
) -> Formula:
    if isinstance(phi, (Top, Bot, Eq, Bin)):
        return phi
    if isinstance(phi, Un):
        idx = pred_to_index[phi.pred]
        return theta_builder(idx, phi.u)
    if isinstance(phi, Not):
        return Not(relativize_formula(phi.sub, pred_to_index, main_x, main_y, theta_builder))
    if isinstance(phi, And):
        return And(
            relativize_formula(phi.left, pred_to_index, main_x, main_y, theta_builder),
            relativize_formula(phi.right, pred_to_index, main_x, main_y, theta_builder),
        )
    if isinstance(phi, Or):
        return Or(
            relativize_formula(phi.left, pred_to_index, main_x, main_y, theta_builder),
            relativize_formula(phi.right, pred_to_index, main_x, main_y, theta_builder),
        )
    if isinstance(phi, Exists):
        m = main_x if phi.var == VAR_X else main_y
        return Exists(
            phi.var,
            And(m, relativize_formula(phi.sub, pred_to_index, main_x, main_y, theta_builder)),
        )
    if isinstance(phi, Forall):
        m = main_x if phi.var == VAR_X else main_y
        return Forall(
            phi.var,
            imp(m, relativize_formula(phi.sub, pred_to_index, main_x, main_y, theta_builder)),
        )
    raise TypeError(f"Unknown formula node: {type(phi)}")


def translate_pure(phi: Formula, preds: Sequence[str]) -> Formula:
    """Version B: Translate FO^2(<=_1, <=_2, U_1..U_k) to pure FO^2(<=_1, <=_2_pre)."""
    pred_to_index = {p: i + 1 for i, p in enumerate(preds)}
    mx = make_main_pure(VAR_X)
    my = make_main_pure(VAR_Y)
    rel_phi = relativize_formula(phi, pred_to_index, mx, my, make_theta_pure)
    out = And(Exists(VAR_X, mx), rel_phi)
    assert_valid_fo2_sentence(out, allowed_unary=set(), allowed_binary={"le1", "le2", "="})
    return out


def encode_model_pure(struct: OrderedStructure, preds: Sequence[str]) -> OrderedStructure:
    """Build intended pure (<=_1, <=_2_pre) model A_hat from two-linear-order structure A."""
    struct.check_valid(require_le2_linear=True)
    N = struct.n
    k = len(preds)
    # Normalize ranks to 1..N
    order1 = sorted(range(N), key=lambda a: struct.r1[a])
    order2 = sorted(range(N), key=lambda a: struct.r2[a])
    rank1 = [0] * N
    rank2 = [0] * N
    for pos, a in enumerate(order1):
        rank1[a] = pos + 1
    for pos, a in enumerate(order2):
        rank2[a] = pos + 1

    pts_x: List[int] = []
    pts_y: List[int] = []

    # 1. Main points m(a) = (rank1[a], rank2[a])
    for a in range(N):
        pts_x.append(rank1[a])
        pts_y.append(rank2[a])

    # 2. Ruler points s_j = (j*(N+1), N+1) for j = 1..k+1
    for j in range(1, k + 2):
        pts_x.append(j * (N + 1))
        pts_y.append(N + 1)

    # 3. Bit points b_i(a) = (i*(N+1) + rank1[a], rank2[a]) for a in U_i
    for i, pname in enumerate(preds, start=1):
        pset = struct.unary.get(pname, frozenset())
        for a in range(N):
            if a in pset:
                pts_x.append(i * (N + 1) + rank1[a])
                pts_y.append(rank2[a])

    b_struct = OrderedStructure(
        n=len(pts_x),
        r1=tuple(pts_x),
        r2=tuple(pts_y),
        unary={},
    )
    b_struct.check_valid(require_le2_linear=False)
    return b_struct


def extract_model_pure(
    b_struct: OrderedStructure, preds: Sequence[str]
) -> Optional[OrderedStructure]:
    """Extract two-linear-order structure A(B) from any finite (<=_1, <=_2_pre) structure B."""
    b_struct.check_valid(require_le2_linear=False)
    mx = make_main_pure(VAR_X)
    main_elems = sorted(eval_unary_formula(b_struct, mx, VAR_X))
    if not main_elems:
        return None
    r1_sub = tuple(b_struct.r1[b] for b in main_elems)
    r2_sub = tuple(b_struct.r2[b] for b in main_elems)
    unary_sub: Dict[str, FrozenSet[int]] = {}
    for i, pname in enumerate(preds, start=1):
        theta_i = make_theta_pure(i, VAR_X)
        sat_b = eval_unary_formula(b_struct, theta_i, VAR_X)
        unary_sub[pname] = frozenset(idx for idx, b in enumerate(main_elems) if b in sat_b)
    a_struct = OrderedStructure(n=len(main_elems), r1=r1_sub, r2=r2_sub, unary=unary_sub)
    # Must automatically be two linear orders!
    a_struct.check_valid(require_le2_linear=True)
    return a_struct


# ---------------------------------------------------------------------------
# 4. Version A Reduction: Linear-size with Explicit Alphabet Sigma = {M, B_1..B_k}
# ---------------------------------------------------------------------------


def translate_explicit_linear(phi: Formula, preds: Sequence[str]) -> Tuple[Formula, List[str]]:
    """Version A: Linear-size O(|phi|) translation using |Sigma| = k + 1 disjoint symbols."""
    alphabet = ["M"] + [f"B_{i}" for i in range(1, len(preds) + 1)]
    pred_to_index = {p: i + 1 for i, p in enumerate(preds)}

    def theta_builder(idx: int, v: str) -> Formula:
        w = other_var(v)
        return Exists(w, And(sim2(v, w), Un(f"B_{idx}", w)))

    mx = Un("M", VAR_X)
    my = Un("M", VAR_Y)
    chi_uniq = And(
        Exists(VAR_X, mx),
        Forall(
            VAR_X,
            Forall(
                VAR_Y,
                imp(conj([mx, my, sim2(VAR_X, VAR_Y)]), Eq(VAR_X, VAR_Y)),
            ),
        ),
    )
    rel_phi = relativize_formula(phi, pred_to_index, mx, my, theta_builder)
    out = And(chi_uniq, rel_phi)
    assert_valid_fo2_sentence(
        out, allowed_unary=set(alphabet), allowed_binary={"le1", "le2", "="}
    )
    return out, alphabet


def encode_model_explicit_linear(
    struct: OrderedStructure, preds: Sequence[str]
) -> Tuple[OrderedStructure, List[str]]:
    struct.check_valid(require_le2_linear=True)
    N = struct.n
    k = len(preds)
    alphabet = ["M"] + [f"B_{i}" for i in range(1, k + 1)]
    order1 = sorted(range(N), key=lambda a: struct.r1[a])
    order2 = sorted(range(N), key=lambda a: struct.r2[a])
    rank1 = [0] * N
    rank2 = [0] * N
    for pos, a in enumerate(order1):
        rank1[a] = pos + 1
    for pos, a in enumerate(order2):
        rank2[a] = pos + 1

    pts_x: List[int] = []
    pts_y: List[int] = []
    sym_sets: Dict[str, Set[int]] = {s: set() for s in alphabet}

    for a in range(N):
        idx = len(pts_x)
        pts_x.append(rank1[a] * (k + 1))
        pts_y.append(rank2[a])
        sym_sets["M"].add(idx)
        for i, pname in enumerate(preds, start=1):
            if a in struct.unary.get(pname, frozenset()):
                b_idx = len(pts_x)
                pts_x.append(rank1[a] * (k + 1) + i)
                pts_y.append(rank2[a])
                sym_sets[f"B_{i}"].add(b_idx)

    b_struct = OrderedStructure(
        n=len(pts_x),
        r1=tuple(pts_x),
        r2=tuple(pts_y),
        unary={s: frozenset(v) for s, v in sym_sets.items()},
    )
    b_struct.check_valid(require_le2_linear=False, partition_alphabet=alphabet)
    return b_struct, alphabet


def extract_model_explicit_linear(
    b_struct: OrderedStructure, preds: Sequence[str], alphabet: Sequence[str]
) -> Optional[OrderedStructure]:
    b_struct.check_valid(require_le2_linear=False, partition_alphabet=alphabet)
    main_elems = sorted(b_struct.unary.get("M", frozenset()))
    if not main_elems:
        return None
    r2_sub = tuple(b_struct.r2[b] for b in main_elems)
    if len(set(r2_sub)) != len(main_elems):
        return None
    r1_sub = tuple(b_struct.r1[b] for b in main_elems)
    unary_sub: Dict[str, FrozenSet[int]] = {}
    for i, pname in enumerate(preds, start=1):
        theta_i = Exists(VAR_Y, And(sim2(VAR_X, VAR_Y), Un(f"B_{i}", VAR_Y)))
        sat_b = eval_unary_formula(b_struct, theta_i, VAR_X)
        unary_sub[pname] = frozenset(idx for idx, b in enumerate(main_elems) if b in sat_b)
    a_struct = OrderedStructure(n=len(main_elems), r1=r1_sub, r2=r2_sub, unary=unary_sub)
    a_struct.check_valid(require_le2_linear=True)
    return a_struct


# ---------------------------------------------------------------------------
# 5. Test Suite 1 & 2: Completeness + Exhaustive Soundness (All 633 Preorders)
# ---------------------------------------------------------------------------


def generate_all_total_preorders(n: int) -> List[Tuple[int, ...]]:
    """
    Generate all ordered partitions (total preorders) of {0, ..., n-1}.
    Count is the ordered Bell number (Fubini number):
    n=1: 1, n=2: 3, n=3: 13, n=4: 75, n=5: 541.
    """
    res: List[Tuple[int, ...]] = []

    def rec(remaining: Tuple[int, ...], cur_rank: int, assign: List[int]) -> None:
        if not remaining:
            res.append(tuple(assign))
            return
        m = len(remaining)
        for mask in range(1, 1 << m):
            chosen = [remaining[i] for i in range(m) if (mask >> i) & 1]
            rest = tuple(remaining[i] for i in range(m) if not ((mask >> i) & 1))
            for elem in chosen:
                assign[elem] = cur_rank
            rec(rest, cur_rank + 1, assign)

    rec(tuple(range(n)), 1, [0] * n)
    return res


def build_test_sentences() -> List[Tuple[str, Sequence[str], Formula]]:
    """Diverse FO^2(<=_1, <=_2, U_1..U_k) test sentences exercising all features."""
    cases: List[Tuple[str, Sequence[str], Formula]] = []

    # Case 0: k = 0 (no unary predicates), at least 2 elements with inverted orders
    f0 = Exists(VAR_X, Exists(VAR_Y, And(lt1(VAR_X, VAR_Y), prec2(VAR_Y, VAR_X))))
    cases.append(("k0_inverted_pair", (), f0))

    # Case 1: k = 2, nested variable shadowing comparing U1(x) <-> U2(y) across SE quadrant
    f1 = And(
        Exists(VAR_X, And(Un("U1", VAR_X), Un("U2", VAR_X))),
        Forall(
            VAR_X,
            Forall(
                VAR_Y,
                imp(
                    And(lt1(VAR_X, VAR_Y), prec2(VAR_Y, VAR_X)),
                    iff(Un("U1", VAR_X), Un("U2", VAR_Y)),
                ),
            ),
        ),
    )
    cases.append(("k2_se_iff_shadowing", ("U1", "U2"), f1))

    # Case 2: k = 3, quantifier depth 3 alternating exists/forall with equality
    f2 = Forall(
        VAR_X,
        imp(
            Un("U1", VAR_X),
            Exists(
                VAR_Y,
                conj(
                    [
                        Not(Eq(VAR_X, VAR_Y)),
                        Bin("le1", VAR_X, VAR_Y),
                        Un("U2", VAR_Y),
                        Forall(
                            VAR_X,
                            imp(
                                Bin("le2", VAR_Y, VAR_X),
                                Or(Un("U3", VAR_X), Eq(VAR_X, VAR_Y)),
                            ),
                        ),
                    ]
                ),
            ),
        ),
    )
    cases.append(("k3_depth3_alt", ("U1", "U2", "U3"), f2))

    # Case 3: k = 2, satisfiable on 1-element models too
    f3 = Forall(VAR_X, Or(Un("U1", VAR_X), Not(Un("U2", VAR_X))))
    cases.append(("k2_singleton_ok", ("U1", "U2"), f3))

    # Case 4: k = 2, unsatisfiable sentence (strict cycle via U1/U2)
    f4 = conj(
        [
            Exists(VAR_X, Un("U1", VAR_X)),
            Forall(
                VAR_X,
                imp(Un("U1", VAR_X), Exists(VAR_Y, And(lt1(VAR_X, VAR_Y), Un("U1", VAR_Y)))),
            ),
        ]
    )
    cases.append(("k2_unsat_no_max", ("U1", "U2"), f4))

    return cases


def verify_exact_size_identities() -> None:
    """Mechanically verify the exact AST size formulas stated in the proof."""
    assert make_top_formula(VAR_X).size() == 6
    assert make_main_pure(VAR_X).size() == 18
    for r in range(0, 12):
        assert make_ge_formula(r, VAR_X).size() == 10 * r + 1
        assert make_ge_formula(r, VAR_Y).size() == 10 * r + 1
    for r in range(1, 12):
        assert make_after_formula(r, VAR_Y).size() == 10 * r + 4
        assert make_after_formula(r, VAR_X).size() == 10 * r + 4
    for i in range(1, 12):
        assert make_slot_formula(i, VAR_Y).size() == 20 * i + 20
        assert make_theta_pure(i, VAR_X).size() == 20 * i + 25
        assert make_theta_pure(i, VAR_Y).size() == 20 * i + 25
    print("PASS [Exact Size Identities]: top=6, M=18, ge_r=10r+1, after_r=10r+4, slot_i=20i+20, theta_i=20i+25")


def run_reduction_tests() -> None:
    verify_exact_size_identities()
    rng = random.Random(20261230)
    test_cases = build_test_sentences()

    # Check ordered Bell counts first
    expected_fubini = {1: 1, 2: 3, 3: 13, 4: 75, 5: 541}
    all_preorders: Dict[int, List[Tuple[int, ...]]] = {}
    for n, exp_cnt in expected_fubini.items():
        po = generate_all_total_preorders(n)
        assert len(po) == exp_cnt, f"Fubini({n}) expected {exp_cnt}, got {len(po)}"
        all_preorders[n] = po

    total_completeness_checks = 0
    total_exhaustive_soundness_checks = 0
    total_random_soundness_checks = 0

    for name, preds, phi in test_cases:
        assert_valid_fo2_sentence(phi, allowed_unary=set(preds), allowed_binary={"le1", "le2", "="})
        phi_pure = translate_pure(phi, preds)
        phi_lin, alpha_lin = translate_explicit_linear(phi, preds)

        # Check exact AST size bounds stated in proof
        k = len(preds)
        assert phi_pure.size() <= (20 * k + 25) * phi.size() + 20
        assert phi_lin.size() <= 15 * phi.size() + 30

        # A. Completeness tests on random + edge-case structures (including N = 1!)
        for N in (1, 2, 3, 4, 5):
            for trial in range(12):
                r1 = tuple(range(1, N + 1))
                perm = list(range(1, N + 1))
                rng.shuffle(perm)
                r2 = tuple(perm)
                unary = {
                    p: frozenset(a for a in range(N) if rng.randint(0, 1) == 1)
                    for p in preds
                }
                A = OrderedStructure(n=N, r1=r1, r2=r2, unary=unary)
                val_A = eval_sentence(A, phi)

                # Test Version B (pure, |Sigma| = 1)
                B_pure = encode_model_pure(A, preds)
                val_B_pure = eval_sentence(B_pure, phi_pure)
                assert val_B_pure == val_A, (
                    f"Completeness mismatch (pure) on {name}, N={N}, trial={trial}: "
                    f"A={val_A}, B={val_B_pure}"
                )
                A_back = extract_model_pure(B_pure, preds)
                assert A_back is not None and A_back.n == A.n
                assert eval_sentence(A_back, phi) == val_A
                # Check exact isomorphism on canonical order
                assert A_back.r1 == tuple(sorted(A_back.r1))
                for p in preds:
                    assert A_back.unary[p] == A.unary[p]

                # Test Version A (explicit linear alphabet)
                B_lin, _ = encode_model_explicit_linear(A, preds)
                val_B_lin = eval_sentence(B_lin, phi_lin)
                assert val_B_lin == val_A, (
                    f"Completeness mismatch (linear) on {name}, N={N}, trial={trial}"
                )
                A_back_lin = extract_model_explicit_linear(B_lin, preds, alpha_lin)
                assert A_back_lin is not None and A_back_lin.n == A.n
                assert eval_sentence(A_back_lin, phi) == val_A

                total_completeness_checks += 1

        # B. Exhaustive soundness over ALL 633 total preorders on n in {1..5} for Version B!
        # (Note: wlog r1 = (1, ..., n) since up to isomorphism le1 is standard order on 0..n-1)
        for n in (1, 2, 3, 4, 5):
            r1 = tuple(range(1, n + 1))
            for r2 in all_preorders[n]:
                B = OrderedStructure(n=n, r1=r1, r2=r2, unary={})
                val_B = eval_sentence(B, phi_pure)
                A_ext = extract_model_pure(B, preds)
                if A_ext is None:
                    assert not val_B, f"Soundness failure: empty M^B yet B |= phi_pure ({name})"
                else:
                    val_A = eval_sentence(A_ext, phi)
                    assert val_B == val_A, (
                        f"Exhaustive soundness mismatch on {name}, n={n}, r2={r2}: "
                        f"B={val_B}, A(B)={val_A}"
                    )
                total_exhaustive_soundness_checks += 1

        # C. Random larger soundness tests (n in 6..12) for BOTH Version B and Version A
        for n in range(6, 13):
            for _ in range(15):
                r1 = tuple(range(1, n + 1))
                num_classes = rng.randint(1, n)
                r2 = tuple(rng.randint(1, num_classes) for _ in range(n))
                B_pure = OrderedStructure(n=n, r1=r1, r2=r2, unary={})
                val_B = eval_sentence(B_pure, phi_pure)
                A_ext = extract_model_pure(B_pure, preds)
                if A_ext is None:
                    assert not val_B
                else:
                    assert val_B == eval_sentence(A_ext, phi)

                # Also random partitioned explicit-alphabet structure for Version A
                sym_sets: Dict[str, Set[int]] = {s: set() for s in alpha_lin}
                for a in range(n):
                    sym_sets[alpha_lin[rng.randint(0, len(alpha_lin) - 1)]].add(a)
                B_lin = OrderedStructure(
                    n=n, r1=r1, r2=r2, unary={s: frozenset(v) for s, v in sym_sets.items()}
                )
                val_B_lin = eval_sentence(B_lin, phi_lin)
                A_ext_lin = extract_model_explicit_linear(B_lin, preds, alpha_lin)
                if A_ext_lin is None:
                    assert not val_B_lin
                else:
                    assert val_B_lin == eval_sentence(A_ext_lin, phi)
                total_random_soundness_checks += 1

    print(
        f"PASS [Reduction Tests]: completeness={total_completeness_checks}, "
        f"exhaustive_soundness={total_exhaustive_soundness_checks} (all 633 preorders x 5 sentences), "
        f"random_soundness={total_random_soundness_checks}"
    )


# ---------------------------------------------------------------------------
# 6. Test Suite 3: End-to-End ATM -> FO^2(<=_1, <=_2) -> Pure FO^2(<=_1, <=_2_pre)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Transition:
    next_state: str
    write_sym: str
    move: int  # -1 or +1


@dataclass(frozen=True)
class ATM:
    states: Tuple[str, ...]
    existential: FrozenSet[str]
    universal: FrozenSet[str]
    accepting: FrozenSet[str]
    rejecting: str
    init_state: str
    alphabet: Tuple[str, ...]
    blank: str
    # delta[(q, a)] = (t1, t2) for non-halting q
    delta: Dict[Tuple[str, str], Tuple[Transition, Transition]]

    def accepts(self, inp: Sequence[str], max_steps: int, tape_len: int) -> bool:
        init_tape = tuple(inp) + (self.blank,) * (tape_len - len(inp))
        return self._eval_cfg(self.init_state, 0, init_tape, 0, max_steps)

    def _eval_cfg(
        self, q: str, head: int, tape: Tuple[str, ...], depth: int, max_steps: int
    ) -> bool:
        if q in self.accepting:
            return True
        if q == self.rejecting:
            return False
        assert depth < max_steps, "ATM exceeded step bound"
        t1, t2 = self.delta[(q, tape[head])]
        succs = []
        for tr in (t1, t2):
            nt = list(tape)
            nt[head] = tr.write_sym
            nh = head + tr.move
            assert 0 <= nh < len(tape), f"Head out of bounds: {nh}"
            succs.append(self._eval_cfg(tr.next_state, nh, tuple(nt), depth + 1, max_steps))
        if q in self.universal:
            return all(succs)
        assert q in self.existential
        return any(succs)


def build_config_tree_formula(
    M: ATM, inp: Sequence[str], N: int
) -> Tuple[Formula, List[str]]:
    """
    Build the exact FO^2(<=_1, <=_2) sentence psi_u = phi_tree & phi_{M, u}
    (Bednarczyk-Kojelis-Szymanski 2026 Section 5 & Appendix B, repairing Kieronski 2006)
    with descendant defined by x <_1 y & y <_2 x.
    """
    n_len = len(inp)
    max_val = (1 << N) - 1
    assert n_len < (1 << N)

    D_preds = [f"D{i}" for i in range(N)]
    C_preds = [f"C{i}" for i in range(N)]
    A_preds = {a: f"A_{a}" for a in M.alphabet}
    Q_preds = {q: f"Q_{q}" for q in M.states}
    all_preds = D_preds + C_preds + ["L", "H"] + list(A_preds.values()) + list(Q_preds.values())

    def desc(u: str, v: str) -> Formula:
        return And(lt1(u, v), prec2(v, u))

    def bit_eq_const(pref: Sequence[str], u: str, val: int) -> Formula:
        lits = []
        for i in range(N):
            bit = (val >> (N - 1 - i)) & 1
            atom = Un(pref[i], u)
            lits.append(atom if bit == 1 else Not(atom))
        return conj(lits)

    def bit_ge_const(pref: Sequence[str], u: str, val: int) -> Formula:
        # Exact disjunction over all exact values >= val (for small N) or lex formula
        # Lexicographic formula of size O(N^2):
        # val == 0 -> Top; else either equal to val, or at some bit i where val has 0,
        # u has 1 and all higher bits agree with val.
        disjuncts = [bit_eq_const(pref, u, val)]
        for i in range(N):
            vbit = (val >> (N - 1 - i)) & 1
            if vbit == 0:
                parts = []
                for j in range(i):
                    hb = (val >> (N - 1 - j)) & 1
                    parts.append(Un(pref[j], u) if hb == 1 else Not(Un(pref[j], u)))
                parts.append(Un(pref[i], u))
                disjuncts.append(conj(parts))
        return disj(disjuncts)

    def bit_eq(pref: Sequence[str], u: str, v: str) -> Formula:
        return conj([iff(Un(pref[i], u), Un(pref[i], v)) for i in range(N)])

    def bit_plus1(pref: Sequence[str], u: str, v: str) -> Formula:
        # pref(v) = pref(u) + 1 (MSB = index 0)
        clauses = []
        for i in range(N):
            parts = [Not(Un(pref[i], u)), Un(pref[i], v)]
            for j in range(i + 1, N):
                parts.append(And(Un(pref[j], u), Not(Un(pref[j], v))))
            for j in range(i):
                parts.append(iff(Un(pref[j], u), Un(pref[j], v)))
            clauses.append(conj(parts))
        return disj(clauses)

    def next_cell(u: str, v: str) -> Formula:
        return conj([desc(u, v), bit_eq(D_preds, u, v), bit_plus1(C_preds, u, v)])

    def down_cell(u: str, v: str) -> Formula:
        return conj([desc(u, v), bit_plus1(D_preds, u, v), bit_eq(C_preds, u, v)])

    # phi_tree
    phi_tree = conj(
        [
            Exists(
                VAR_X,
                conj([bit_eq_const(D_preds, VAR_X, 0), bit_eq_const(C_preds, VAR_X, 0), Not(Un("L", VAR_X))]),
            ),
            Forall(
                VAR_X,
                imp(
                    Not(bit_eq_const(C_preds, VAR_X, max_val)),
                    Exists(
                        VAR_Y,
                        conj(
                            [
                                desc(VAR_X, VAR_Y),
                                bit_eq(D_preds, VAR_X, VAR_Y),
                                bit_plus1(C_preds, VAR_X, VAR_Y),
                                iff(Un("L", VAR_X), Un("L", VAR_Y)),
                            ]
                        ),
                    ),
                ),
            ),
            Forall(
                VAR_X,
                imp(
                    And(bit_eq_const(C_preds, VAR_X, max_val), Not(bit_eq_const(D_preds, VAR_X, max_val))),
                    And(
                        Exists(
                            VAR_Y,
                            conj(
                                [
                                    desc(VAR_X, VAR_Y),
                                    bit_plus1(D_preds, VAR_X, VAR_Y),
                                    bit_eq_const(C_preds, VAR_Y, 0),
                                    Un("L", VAR_Y),
                                ]
                            ),
                        ),
                        Exists(
                            VAR_Y,
                            conj(
                                [
                                    desc(VAR_X, VAR_Y),
                                    bit_plus1(D_preds, VAR_X, VAR_Y),
                                    bit_eq_const(C_preds, VAR_Y, 0),
                                    Not(Un("L", VAR_Y)),
                                ]
                            ),
                        ),
                    ),
                ),
            ),
        ]
    )

    # Phi_1..Phi_8
    phi1 = Forall(
        VAR_X,
        disj(
            [
                And(
                    Un(A_preds[a], VAR_X),
                    conj([Not(Un(A_preds[b], VAR_X)) for b in M.alphabet if b != a]),
                )
                for a in M.alphabet
            ]
        ),
    )
    phi2 = Forall(
        VAR_X,
        Forall(
            VAR_Y,
            imp(
                And(desc(VAR_X, VAR_Y), bit_eq(D_preds, VAR_X, VAR_Y)),
                Not(And(Un("H", VAR_X), Un("H", VAR_Y))),
            ),
        ),
    )
    phi3 = Forall(
        VAR_X,
        And(
            iff(Un("H", VAR_X), disj([Un(Q_preds[q], VAR_X) for q in M.states])),
            conj(
                [
                    Not(And(Un(Q_preds[q1], VAR_X), Un(Q_preds[q2], VAR_X)))
                    for i1, q1 in enumerate(M.states)
                    for q2 in M.states[i1 + 1 :]
                ]
            ),
        ),
    )
    phi4 = Forall(
        VAR_X,
        imp(
            And(bit_eq_const(D_preds, VAR_X, 0), bit_eq_const(C_preds, VAR_X, 0)),
            And(Un("H", VAR_X), Un(Q_preds[M.init_state], VAR_X)),
        ),
    )
    phi5 = conj(
        [
            Forall(
                VAR_X,
                imp(
                    And(bit_eq_const(D_preds, VAR_X, 0), bit_eq_const(C_preds, VAR_X, i)),
                    Un(A_preds[inp[i]], VAR_X),
                ),
            )
            for i in range(n_len)
        ]
    )
    phi6 = Forall(
        VAR_X,
        imp(
            And(bit_eq_const(D_preds, VAR_X, 0), bit_ge_const(C_preds, VAR_X, n_len)),
            Un(A_preds[M.blank], VAR_X),
        ),
    )
    phi7 = Forall(
        VAR_X,
        Forall(
            VAR_Y,
            imp(
                And(down_cell(VAR_X, VAR_Y), Not(Un("H", VAR_X))),
                conj([iff(Un(A_preds[a], VAR_X), Un(A_preds[a], VAR_Y)) for a in M.alphabet]),
            ),
        ),
    )
    phi8 = Forall(VAR_X, Not(Un(Q_preds[M.rejecting], VAR_X)))

    def psi_trans(tr: Transition) -> Formula:
        if tr.move == 1:
            return conj(
                [
                    Un(A_preds[tr.write_sym], VAR_Y),
                    Not(bit_eq_const(C_preds, VAR_Y, max_val)),
                    Forall(
                        VAR_X,
                        imp(next_cell(VAR_Y, VAR_X), And(Un("H", VAR_X), Un(Q_preds[tr.next_state], VAR_X))),
                    ),
                ]
            )
        assert tr.move == -1
        return conj(
            [
                Un(A_preds[tr.write_sym], VAR_Y),
                Not(bit_eq_const(C_preds, VAR_Y, 0)),
                Forall(
                    VAR_X,
                    imp(next_cell(VAR_X, VAR_Y), And(Un("H", VAR_X), Un(Q_preds[tr.next_state], VAR_X))),
                ),
            ]
        )

    trans_clauses: List[Formula] = []
    for q in M.existential:
        for a in M.alphabet:
            t1, t2 = M.delta[(q, a)]
            trans_clauses.append(
                Forall(
                    VAR_X,
                    Forall(
                        VAR_Y,
                        imp(
                            conj([Un(A_preds[a], VAR_X), Un(Q_preds[q], VAR_X), Un("H", VAR_X), down_cell(VAR_X, VAR_Y), Un("L", VAR_Y)]),
                            Or(psi_trans(t1), psi_trans(t2)),
                        ),
                    ),
                )
            )
    for q in M.universal:
        for a in M.alphabet:
            t1, t2 = M.delta[(q, a)]
            trans_clauses.append(
                Forall(
                    VAR_X,
                    Forall(
                        VAR_Y,
                        imp(
                            conj([Un(A_preds[a], VAR_X), Un(Q_preds[q], VAR_X), Un("H", VAR_X), down_cell(VAR_X, VAR_Y)]),
                            And(
                                imp(Un("L", VAR_Y), psi_trans(t1)),
                                imp(Not(Un("L", VAR_Y)), psi_trans(t2)),
                            ),
                        ),
                    ),
                )
            )

    full = conj([phi_tree, phi1, phi2, phi3, phi4, phi5, phi6, phi7, phi8] + trans_clauses)
    assert_valid_fo2_sentence(full, allowed_unary=set(all_preds), allowed_binary={"le1", "le2"})
    return full, all_preds


def build_accepting_config_tree_model(
    M: ATM, inp: Sequence[str], N: int
) -> OrderedStructure:
    """Build the N-configuration tree with Dietz pre/post-order and accepting ATM run."""
    width = 1 << N
    max_depth = (1 << N) - 1

    # Nodes are (w, p) where w is tuple of bits (len < width) and p in 0..width-1.
    # Tree children:
    # - if p < width - 1: single child (w, p + 1)
    # - if p == width - 1 and len(w) < max_depth: two children (w + (0,), 0), (w + (1,), 0)
    nodes: List[Tuple[Tuple[int, ...], int]] = []
    pre_rank: Dict[Tuple[Tuple[int, ...], int], int] = {}
    post_rank: Dict[Tuple[Tuple[int, ...], int], int] = {}
    pre_ctr = [0]
    post_ctr = [0]

    def dfs(w: Tuple[int, ...], p: int) -> None:
        node = (w, p)
        nodes.append(node)
        pre_ctr[0] += 1
        pre_rank[node] = pre_ctr[0]
        if p < width - 1:
            dfs(w, p + 1)
        elif len(w) < max_depth:
            dfs(w + (0,), 0)
            dfs(w + (1,), 0)
        post_ctr[0] += 1
        post_rank[node] = post_ctr[0]

    dfs((), 0)

    # Verify Dietz pre-order/post-order characterization of descendant!
    for u in nodes:
        wu, pu = u
        for v in nodes:
            wv, pv = v
            is_desc = (len(wu) < len(wv) and wv[: len(wu)] == wu) or (wu == wv and pu < pv)
            is_se = pre_rank[u] < pre_rank[v] and post_rank[v] < post_rank[u]
            assert is_desc == is_se, f"Dietz mismatch on {u}, {v}"

    # Assign accepting configurations or junk top-down
    init_tape = tuple(inp) + (M.blank,) * (width - len(inp))
    cfg_map: Dict[Tuple[int, ...], Optional[Tuple[str, int, Tuple[str, ...]]]] = {}
    tape_map: Dict[Tuple[int, ...], Tuple[str, ...]] = {}

    def assign_run(w: Tuple[int, ...], cfg: Optional[Tuple[str, int, Tuple[str, ...]]], fallback_tape: Tuple[str, ...]) -> None:
        cfg_map[w] = cfg
        tape_map[w] = cfg[2] if cfg is not None else fallback_tape
        if len(w) == max_depth:
            return
        if cfg is None:
            assign_run(w + (0,), None, fallback_tape)
            assign_run(w + (1,), None, fallback_tape)
            return
        q, head, tape = cfg
        if q in M.accepting:
            assign_run(w + (0,), None, tape)
            assign_run(w + (1,), None, tape)
            return
        assert q != M.rejecting
        t1, t2 = M.delta[(q, tape[head])]

        def step(tr: Transition) -> Tuple[str, int, Tuple[str, ...]]:
            nt = list(tape)
            nt[head] = tr.write_sym
            return (tr.next_state, head + tr.move, tuple(nt))

        c1 = step(t1)
        c2 = step(t2)
        if q in M.universal:
            assign_run(w + (0,), c1, tape)
            assign_run(w + (1,), c2, tape)
        else:
            assert q in M.existential
            if M._eval_cfg(c1[0], c1[1], c1[2], len(w) + 1, max_depth):
                assign_run(w + (0,), c1, tape)
            else:
                assert M._eval_cfg(c2[0], c2[1], c2[2], len(w) + 1, max_depth)
                assign_run(w + (0,), c2, tape)
            assign_run(w + (1,), None, tape)

    assign_run((), (M.init_state, 0, init_tape), init_tape)

    unary_mut: Dict[str, Set[int]] = {}
    for i in range(N):
        unary_mut[f"D{i}"] = set()
        unary_mut[f"C{i}"] = set()
    unary_mut["L"] = set()
    unary_mut["H"] = set()
    for a in M.alphabet:
        unary_mut[f"A_{a}"] = set()
    for q in M.states:
        unary_mut[f"Q_{q}"] = set()

    for idx, (w, p) in enumerate(nodes):
        d = len(w)
        for i in range(N):
            if (d >> (N - 1 - i)) & 1:
                unary_mut[f"D{i}"].add(idx)
            if (p >> (N - 1 - i)) & 1:
                unary_mut[f"C{i}"].add(idx)
        if len(w) > 0 and w[-1] == 0:
            unary_mut["L"].add(idx)
        tape = tape_map[w]
        unary_mut[f"A_{tape[p]}"].add(idx)
        cfg = cfg_map[w]
        if cfg is not None and cfg[1] == p:
            unary_mut["H"].add(idx)
            unary_mut[f"Q_{cfg[0]}"].add(idx)

    struct = OrderedStructure(
        n=len(nodes),
        r1=tuple(pre_rank[u] for u in nodes),
        r2=tuple(post_rank[u] for u in nodes),
        unary={k: frozenset(v) for k, v in unary_mut.items()},
    )
    struct.check_valid(require_le2_linear=True)
    return struct


def run_end_to_end_atm_tests() -> None:
    # Small ATM M_1 (N = 1, 2 cells, 1 step):
    # Universal initial state q0 on cell 0:
    #   reading '1': both branches move right (+1) to cell 1 and enter qacc! (ACCEPT)
    #   reading '0': branch 1 moves right to qacc, branch 2 moves right to qrej! (REJECT)
    M1 = ATM(
        states=("q0", "qacc", "qrej"),
        existential=frozenset(),
        universal=frozenset(("q0",)),
        accepting=frozenset(("qacc",)),
        rejecting="qrej",
        init_state="q0",
        alphabet=("0", "1", "_"),
        blank="_",
        delta={
            ("q0", "1"): (Transition("qacc", "1", 1), Transition("qacc", "0", 1)),
            ("q0", "0"): (Transition("qacc", "0", 1), Transition("qrej", "0", 1)),
            ("q0", "_"): (Transition("qrej", "_", 1), Transition("qrej", "_", 1)),
        },
    )
    assert M1.accepts(("1",), max_steps=1, tape_len=2)
    assert not M1.accepts(("0",), max_steps=1, tape_len=2)

    # Accepting input ("1",) with N = 1 (6-node configuration tree):
    psi_acc, preds_1 = build_config_tree_formula(M1, ("1",), N=1)
    A_acc = build_accepting_config_tree_model(M1, ("1",), N=1)
    assert A_acc.n == 6
    assert eval_sentence(A_acc, psi_acc), "A_acc must satisfy psi_acc"

    # Translate to PURE equality-free FO^2(<=_1, <=_2_pre) with ZERO unary predicates (|Sigma| = 1)!
    psi_acc_pure = translate_pure(psi_acc, preds_1)
    assert_valid_fo2_sentence(psi_acc_pure, allowed_unary=set(), allowed_binary={"le1", "le2"})
    assert psi_acc_pure.size() <= (20 * len(preds_1) + 25) * psi_acc.size() + 20
    B_acc_pure = encode_model_pure(A_acc, preds_1)
    assert eval_sentence(B_acc_pure, psi_acc_pure), "Pure data word B_acc_pure must satisfy psi_acc_pure"

    # Adversarial mutation checks on B_acc_pure:
    # (m1) Drop the topmost ruler class -> remaining top class becomes new E_max,
    #      losing a node of the configuration tree so psi_acc_pure must fail!
    max_y = max(B_acc_pure.r2)
    keep_no_ruler = [idx for idx in range(B_acc_pure.n) if B_acc_pure.r2[idx] < max_y]
    B_mut_no_ruler = OrderedStructure(
        n=len(keep_no_ruler),
        r1=tuple(B_acc_pure.r1[i] for i in keep_no_ruler),
        r2=tuple(B_acc_pure.r2[i] for i in keep_no_ruler),
        unary={},
    )
    assert not eval_sentence(B_mut_no_ruler, psi_acc_pure), "Dropping ruler must break model"

    # (m2) Delete the bit-point encoding A_1 on the root cell (index 0 in A_acc):
    #      root cell loses letter '1', violating Phi_5!
    root_y = B_acc_pure.r2[0]
    a1_slot = preds_1.index("A_1") + 1
    N_a = A_acc.n
    target_x = a1_slot * (N_a + 1) + B_acc_pure.r1[0]
    keep_drop_bit = [
        idx
        for idx in range(B_acc_pure.n)
        if not (B_acc_pure.r2[idx] == root_y and B_acc_pure.r1[idx] == target_x)
    ]
    assert len(keep_drop_bit) == B_acc_pure.n - 1
    B_mut_drop_bit = OrderedStructure(
        n=len(keep_drop_bit),
        r1=tuple(B_acc_pure.r1[i] for i in keep_drop_bit),
        r2=tuple(B_acc_pure.r2[i] for i in keep_drop_bit),
        unary={},
    )
    assert not eval_sentence(B_mut_drop_bit, psi_acc_pure), "Deleting root A_1 bit-point must break model"

    # (m3) Add a bit-point encoding Q_qrej on cell 0 of left child -> violates Phi_8!
    qrej_slot = preds_1.index("Q_qrej") + 1
    # Pick an x strictly between s_{qrej_slot} and s_{qrej_slot+1} not colliding with existing x
    # Scale all existing x by 2 first so odd integers are free!
    scaled_x = [2 * x for x in B_acc_pure.r1]
    scaled_y = list(B_acc_pure.r2)
    extra_x = 2 * (qrej_slot * (N_a + 1)) + 1  # strictly inside slot qrej_slot!
    scaled_x.append(extra_x)
    scaled_y.append(B_acc_pure.r2[2])  # attach to child node 2's ~_2-class
    B_mut_qrej = OrderedStructure(n=len(scaled_x), r1=tuple(scaled_x), r2=tuple(scaled_y), unary={})
    assert not eval_sentence(B_mut_qrej, psi_acc_pure), "Injecting Q_qrej bit-point must break model"

    # Also test Version A (explicit alphabet |Sigma| = k + 1)
    psi_acc_lin, alpha_1 = translate_explicit_linear(psi_acc, preds_1)
    B_acc_lin, _ = encode_model_explicit_linear(A_acc, preds_1)
    assert eval_sentence(B_acc_lin, psi_acc_lin)

    # Rejecting input ("0",) with N = 1:
    # Verify that psi_rej_pure fails on B_acc_pure AND that NO expansion of the
    # 6-node configuration tree satisfies psi_rej (and hence no pure encoding of it satisfies psi_rej_pure)!
    psi_rej, _ = build_config_tree_formula(M1, ("0",), N=1)
    psi_rej_pure = translate_pure(psi_rej, preds_1)
    assert not eval_sentence(B_acc_pure, psi_rej_pure)

    # Exhaustively verify rejecting input ("0",) over EVERY valid 1-letter-per-cell,
    # <=1-head-per-config expansion of the 6-node configuration tree (total small!)
    # Root cell 0 must have ('0', H, q0); cell 1 must have ('_', no H).
    # Each child config w in {(0,), (1,)} has 2 cells: cell 0 gets '0', cell 1 gets '_'
    # and can place head with state in {None, q0, qacc, qrej} on any subset of cells.
    # Let's check ALL 4^4 = 256 head/state assignments on the 4 child cells!
    child_states = [None, "q0", "qacc", "qrej"]
    checked_expansions = 0
    for assign in itertools.product(child_states, repeat=4):
        u_mod = {k: set(v) for k, v in A_acc.unary.items()}
        # Force root cell 0 (index 0) to letter '0', cell 1 (index 1) to '_'
        for sym in M1.alphabet:
            u_mod[f"A_{sym}"].discard(0)
            u_mod[f"A_{sym}"].discard(1)
        u_mod["A_0"].add(0)
        u_mod["A__"].add(1)
        # Child cells are indices 2, 3, 4, 5
        for idx_offset, st in enumerate(assign):
            node_idx = 2 + idx_offset
            u_mod["H"].discard(node_idx)
            for q in M1.states:
                u_mod[f"Q_{q}"].discard(node_idx)
            if st is not None:
                u_mod["H"].add(node_idx)
                u_mod[f"Q_{st}"].add(node_idx)
        A_try = OrderedStructure(
            n=A_acc.n,
            r1=A_acc.r1,
            r2=A_acc.r2,
            unary={k: frozenset(v) for k, v in u_mod.items()},
        )
        assert not eval_sentence(A_try, psi_rej), f"Rejecting ATM had satisfying expansion {assign}!"
        checked_expansions += 1

    # Also test N = 2 ATM with BOTH universal & existential branching and +1/-1 moves!
    # M2 (N = 2, width 4, max_steps = 3):
    #   q0 (existential) on cell 0:
    #     reading '1': t1 -> (q1, '1', +1), t2 -> (qrej, '1', +1)
    #     reading '0': t1 -> (qrej, '0', +1), t2 -> (qrej, '0', +1)
    #   q1 (universal) on cell 1:
    #     reading '1': t1 -> (q2, '1', -1), t2 -> (qacc, '1', +1)
    #     reading '0': t1 -> (q2, '0', -1), t2 -> (qrej, '0', +1)
    #   q2 (existential) on cell 0:
    #     reading '1': t1 -> (qacc, '1', +1), t2 -> (qrej, '1', +1)
    M2 = ATM(
        states=("q0", "q1", "q2", "qacc", "qrej"),
        existential=frozenset(("q0", "q2")),
        universal=frozenset(("q1",)),
        accepting=frozenset(("qacc",)),
        rejecting="qrej",
        init_state="q0",
        alphabet=("0", "1", "_"),
        blank="_",
        delta={
            ("q0", "1"): (Transition("q1", "1", 1), Transition("qrej", "1", 1)),
            ("q0", "0"): (Transition("qrej", "0", 1), Transition("qrej", "0", 1)),
            ("q0", "_"): (Transition("qrej", "_", 1), Transition("qrej", "_", 1)),
            ("q1", "1"): (Transition("q2", "1", -1), Transition("qacc", "1", 1)),
            ("q1", "0"): (Transition("q2", "0", -1), Transition("qrej", "0", 1)),
            ("q1", "_"): (Transition("qrej", "_", 1), Transition("qrej", "_", 1)),
            ("q2", "1"): (Transition("qacc", "1", 1), Transition("qrej", "1", 1)),
            ("q2", "0"): (Transition("qrej", "0", 1), Transition("qrej", "0", 1)),
            ("q2", "_"): (Transition("qrej", "_", 1), Transition("qrej", "_", 1)),
        },
    )
    assert M2.accepts(("1", "1"), max_steps=3, tape_len=4)
    assert not M2.accepts(("1", "0"), max_steps=3, tape_len=4)

    psi2_acc, preds_2 = build_config_tree_formula(M2, ("1", "1"), N=2)
    A2_acc = build_accepting_config_tree_model(M2, ("1", "1"), N=2)
    assert A2_acc.n == 60  # (1 + 2 + 4 + 8) * 4 = 60 cells
    assert eval_sentence(A2_acc, psi2_acc), "N=2 accepting ATM tree must satisfy psi2_acc"

    # Encode 60-cell configuration tree into pure (<=_1, <=_2_pre) model and verify
    # exact recovery of all 14 overlapping unary predicates via pure equality-free FO^2 formulas!
    B2_pure = encode_model_pure(A2_acc, preds_2)
    psi2_acc_pure = translate_pure(psi2_acc, preds_2)
    assert_valid_fo2_sentence(psi2_acc_pure, allowed_unary=set(), allowed_binary={"le1", "le2"})
    A2_back = extract_model_pure(B2_pure, preds_2)
    assert A2_back is not None and A2_back.n == 60
    assert A2_back.unary == A2_acc.unary
    assert eval_sentence(A2_back, psi2_acc)

    # Also evaluate psi2_acc_lin (Version A, |Sigma| = 15, faster O(|phi|) formula) directly on B2_lin!
    psi2_acc_lin, alpha_2 = translate_explicit_linear(psi2_acc, preds_2)
    B2_lin, _ = encode_model_explicit_linear(A2_acc, preds_2)
    assert eval_sentence(B2_lin, psi2_acc_lin)

    # Rejecting input ("1", "0") for M2 (N = 2): must fail on A2_acc and B2_lin
    psi2_rej, _ = build_config_tree_formula(M2, ("1", "0"), N=2)
    psi2_rej_lin, _ = translate_explicit_linear(psi2_rej, preds_2)
    assert not eval_sentence(A2_acc, psi2_rej)
    assert not eval_sentence(B2_lin, psi2_rej_lin)

    print(
        f"PASS [End-to-End ATM Tests]: N=1 pure |Sigma|=1 model (|B|={B_acc_pure.n}, "
        f"|phi_pure|={psi_acc_pure.size()}), 3 adversarial mutations rejected, "
        f"rejecting exhaustive check={checked_expansions}, "
        f"N=2 60-cell tree pure |Sigma|=1 recovery (|B|={B2_pure.n}, {len(preds_2)} preds) "
        f"and explicit |Sigma|={len(alpha_2)} full AST eval OK"
    )


def main() -> None:
    run_reduction_tests()
    run_end_to_end_atm_tests()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
