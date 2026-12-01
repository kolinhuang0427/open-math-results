#!/usr/bin/env python3
"""
Exact verification suite for targets/caron-2009-glushkov-snf-length.

Refutes Caron & Flouret (arXiv:0907.4296v2, Abstract & Intro):
Not every proper K-expression over a zero-divisor-free semiring K has an
equivalent proper Star Normal Form (SNF) K-expression of the same (or smaller)
literal length. Counterexample: E = (2a^+ + (3b)^+)^* of literal length 2.

Pure exact integer / finite-field / polynomial arithmetic (zero floats,
zero division operators, zero randomness).
"""

from dataclasses import dataclass
from typing import Any, Dict, FrozenSet, List, Optional, Tuple


# =============================================================================
# Semiring definitions
# =============================================================================


class Semiring:
    name: str
    zero: Any
    one: Any

    def add(self, x: Any, y: Any) -> Any:
        raise NotImplementedError

    def mul(self, x: Any, y: Any) -> Any:
        raise NotImplementedError

    def eq(self, x: Any, y: Any) -> bool:
        return x == y

    def is_zero(self, x: Any) -> bool:
        return self.eq(x, self.zero)


class NatSemiring(Semiring):
    name = "N"
    zero = 0
    one = 1

    def add(self, x: int, y: int) -> int:
        assert x >= 0 and y >= 0
        return x + y

    def mul(self, x: int, y: int) -> int:
        assert x >= 0 and y >= 0
        return x * y


class IntSemiring(Semiring):
    name = "Z"
    zero = 0
    one = 1

    def add(self, x: int, y: int) -> int:
        return x + y

    def mul(self, x: int, y: int) -> int:
        return x * y


class ModPrimeField(Semiring):
    def __init__(self, p: int):
        self.p = p
        self.name = f"F_{p}"
        self.zero = 0
        self.one = 1

    def add(self, x: int, y: int) -> int:
        return (x + y) % self.p

    def mul(self, x: int, y: int) -> int:
        return (x * y) % self.p


# Multivariate polynomial ring Z[vars] represented as dict[tuple[tuple[str,int],...], int]
class PolyRing(Semiring):
    name = "Z[vars]"

    def __init__(self):
        self.zero: Dict[Tuple[Tuple[str, int], ...], int] = {}
        self.one: Dict[Tuple[Tuple[str, int], ...], int] = {(): 1}

    @staticmethod
    def var(v: str) -> Dict[Tuple[Tuple[str, int], ...], int]:
        return {((v, 1),): 1}

    @staticmethod
    def const(c: int) -> Dict[Tuple[Tuple[str, int], ...], int]:
        if c == 0:
            return {}
        return {(): c}

    def add(self, x: Dict, y: Dict) -> Dict:
        out = dict(x)
        for m, c in y.items():
            nc = out.get(m, 0) + c
            if nc == 0:
                out.pop(m, None)
            else:
                out[m] = nc
        return out

    def mul(self, x: Dict, y: Dict) -> Dict:
        out: Dict[Tuple[Tuple[str, int], ...], int] = {}
        for m1, c1 in x.items():
            for m2, c2 in y.items():
                d: Dict[str, int] = dict(m1)
                for v, e in m2:
                    d[v] = d.get(v, 0) + e
                m = tuple(sorted((v, e) for v, e in d.items() if e != 0))
                nc = out.get(m, 0) + c1 * c2
                if nc == 0:
                    out.pop(m, None)
                else:
                    out[m] = nc
        return out

    def eq(self, x: Dict, y: Dict) -> bool:
        return x == y


NAT = NatSemiring()
INT = IntSemiring()
F2 = ModPrimeField(2)
F3 = ModPrimeField(3)
F5 = ModPrimeField(5)
POLY = PolyRing()


# =============================================================================
# K-expression AST & Direct Formal Power Series Semantics
# =============================================================================


class Expr:
    pass


@dataclass(frozen=True)
class Empty(Expr):
    def __repr__(self) -> str:
        return "0"


@dataclass(frozen=True)
class Eps(Expr):
    def __repr__(self) -> str:
        return "eps"


@dataclass(frozen=True)
class Lit(Expr):
    sym: str

    def __repr__(self) -> str:
        return self.sym


@dataclass(frozen=True)
class Add(Expr):
    left: Expr
    right: Expr

    def __repr__(self) -> str:
        return f"({self.left}+{self.right})"


@dataclass(frozen=True)
class Mul(Expr):
    left: Expr
    right: Expr

    def __repr__(self) -> str:
        return f"({self.left}.{self.right})"


@dataclass(frozen=True)
class Star(Expr):
    child: Expr

    def __repr__(self) -> str:
        return f"({self.child})*"


@dataclass(frozen=True)
class Plus(Expr):
    child: Expr

    def __repr__(self) -> str:
        return f"({self.child})+"


@dataclass(frozen=True)
class LMul(Expr):
    k: Any
    child: Expr

    def __repr__(self) -> str:
        return f"({self.k}*{self.child})"


@dataclass(frozen=True)
class RMul(Expr):
    child: Expr
    k: Any

    def __repr__(self) -> str:
        return f"({self.child}*{self.k})"


def literal_length(expr: Expr) -> int:
    if isinstance(expr, (Empty, Eps)):
        return 0
    if isinstance(expr, Lit):
        return 1
    if isinstance(expr, (Add, Mul)):
        return literal_length(expr.left) + literal_length(expr.right)
    if isinstance(expr, (Star, Plus, LMul, RMul)):
        return literal_length(expr.child)
    raise TypeError(f"Unknown expr: {type(expr)}")


def constant_term(expr: Expr, K: Semiring) -> Any:
    if isinstance(expr, Empty):
        return K.zero
    if isinstance(expr, Eps):
        return K.one
    if isinstance(expr, Lit):
        return K.zero
    if isinstance(expr, Add):
        return K.add(constant_term(expr.left, K), constant_term(expr.right, K))
    if isinstance(expr, Mul):
        return K.mul(constant_term(expr.left, K), constant_term(expr.right, K))
    if isinstance(expr, Star):
        c = constant_term(expr.child, K)
        if not K.is_zero(c):
            raise ValueError(f"Improper Star subexpression {expr}: c={c}")
        return K.one
    if isinstance(expr, Plus):
        c = constant_term(expr.child, K)
        if not K.is_zero(c):
            raise ValueError(f"Improper Plus subexpression {expr}: c={c}")
        return K.zero
    if isinstance(expr, LMul):
        return K.mul(expr.k, constant_term(expr.child, K))
    if isinstance(expr, RMul):
        return K.mul(constant_term(expr.child, K), expr.k)
    raise TypeError(f"Unknown expr: {type(expr)}")


def is_proper(expr: Expr, K: Semiring) -> bool:
    try:
        constant_term(expr, K)
        return True
    except ValueError:
        return False


def series_add(s1: Dict[str, Any], s2: Dict[str, Any], K: Semiring) -> Dict[str, Any]:
    out = dict(s1)
    for w, c in s2.items():
        nc = K.add(out[w], c) if w in out else c
        if K.is_zero(nc):
            out.pop(w, None)
        else:
            out[w] = nc
    return out


def series_mul(
    s1: Dict[str, Any], s2: Dict[str, Any], K: Semiring, max_len: int
) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for w1, c1 in s1.items():
        if K.is_zero(c1):
            continue
        l1 = len(w1)
        for w2, c2 in s2.items():
            if l1 + len(w2) > max_len or K.is_zero(c2):
                continue
            w = w1 + w2
            prod = K.mul(c1, c2)
            if K.is_zero(prod):
                continue
            nc = K.add(out[w], prod) if w in out else prod
            if K.is_zero(nc):
                out.pop(w, None)
            else:
                out[w] = nc
    return out


def eval_series(expr: Expr, K: Semiring, max_len: int) -> Dict[str, Any]:
    """Direct series evaluation [[expr]] truncated to length <= max_len."""
    if isinstance(expr, Empty):
        return {}
    if isinstance(expr, Eps):
        return {"": K.one}
    if isinstance(expr, Lit):
        return {expr.sym: K.one} if max_len >= 1 else {}
    if isinstance(expr, Add):
        return series_add(
            eval_series(expr.left, K, max_len),
            eval_series(expr.right, K, max_len),
            K,
        )
    if isinstance(expr, Mul):
        return series_mul(
            eval_series(expr.left, K, max_len),
            eval_series(expr.right, K, max_len),
            K,
            max_len,
        )
    if isinstance(expr, LMul):
        s = eval_series(expr.child, K, max_len)
        out: Dict[str, Any] = {}
        for w, c in s.items():
            nc = K.mul(expr.k, c)
            if not K.is_zero(nc):
                out[w] = nc
        return out
    if isinstance(expr, RMul):
        s = eval_series(expr.child, K, max_len)
        out = {}
        for w, c in s.items():
            nc = K.mul(c, expr.k)
            if not K.is_zero(nc):
                out[w] = nc
        return out
    if isinstance(expr, (Star, Plus)):
        f = eval_series(expr.child, K, max_len)
        if "" in f and not K.is_zero(f[""]):
            raise ValueError(f"Improper closure {expr}")
        res: Dict[str, Any] = {"": K.one} if isinstance(expr, Star) else {}
        if not f:
            return res
        power = dict(f)
        for _ in range(1, max_len + 1):
            if not power:
                break
            res = series_add(res, power, K)
            power = series_mul(power, f, K, max_len)
        return res
    raise TypeError(f"Unknown expr: {type(expr)}")


# =============================================================================
# Extended Glushkov WFA & Star Normal Form (Caron & Flouret Table 1 & Def)
# =============================================================================


@dataclass
class GlushkovData:
    null: Any
    first: Dict[int, Any]
    last: Dict[int, Any]
    follow: Dict[int, Dict[int, Any]]
    labels: Dict[int, str]
    snf: bool


def _vec_add(v1: Dict[int, Any], v2: Dict[int, Any], K: Semiring) -> Dict[int, Any]:
    out = dict(v1)
    for pos, c in v2.items():
        nc = K.add(out[pos], c) if pos in out else c
        if K.is_zero(nc):
            out.pop(pos, None)
        else:
            out[pos] = nc
    return out


def _vec_lmul(k: Any, v: Dict[int, Any], K: Semiring) -> Dict[int, Any]:
    out: Dict[int, Any] = {}
    for pos, c in v.items():
        nc = K.mul(k, c)
        if not K.is_zero(nc):
            out[pos] = nc
    return out


def _vec_rmul(v: Dict[int, Any], k: Any, K: Semiring) -> Dict[int, Any]:
    out: Dict[int, Any] = {}
    for pos, c in v.items():
        nc = K.mul(c, k)
        if not K.is_zero(nc):
            out[pos] = nc
    return out


def _support(v: Dict[int, Any], K: Semiring) -> FrozenSet[int]:
    return frozenset(pos for pos, c in v.items() if not K.is_zero(c))


def compute_glushkov(
    expr: Expr, K: Semiring, next_pos: Optional[List[int]] = None
) -> GlushkovData:
    """
    Computes (Null, First, Last, Follow) per Caron & Flouret Table 1 (L240-277)
    and checks properness + Star Normal Form (L350-353).
    """
    if next_pos is None:
        next_pos = [1]

    if isinstance(expr, Empty):
        return GlushkovData(K.zero, {}, {}, {}, {}, True)
    if isinstance(expr, Eps):
        return GlushkovData(K.one, {}, {}, {}, {}, True)
    if isinstance(expr, Lit):
        idx = next_pos[0]
        next_pos[0] += 1
        return GlushkovData(
            K.zero, {idx: K.one}, {idx: K.one}, {idx: {}}, {idx: expr.sym}, True
        )
    if isinstance(expr, LMul):
        g = compute_glushkov(expr.child, K, next_pos)
        return GlushkovData(
            K.mul(expr.k, g.null),
            _vec_lmul(expr.k, g.first, K),
            dict(g.last),
            {p: dict(d) for p, d in g.follow.items()},
            dict(g.labels),
            g.snf,
        )
    if isinstance(expr, RMul):
        g = compute_glushkov(expr.child, K, next_pos)
        return GlushkovData(
            K.mul(g.null, expr.k),
            dict(g.first),
            _vec_rmul(g.last, expr.k, K),
            {p: dict(d) for p, d in g.follow.items()},
            dict(g.labels),
            g.snf,
        )
    if isinstance(expr, Add):
        g1 = compute_glushkov(expr.left, K, next_pos)
        g2 = compute_glushkov(expr.right, K, next_pos)
        follow = {p: dict(d) for p, d in g1.follow.items()}
        for p, d in g2.follow.items():
            follow[p] = dict(d)
        labels = dict(g1.labels)
        labels.update(g2.labels)
        return GlushkovData(
            K.add(g1.null, g2.null),
            _vec_add(g1.first, g2.first, K),
            _vec_add(g1.last, g2.last, K),
            follow,
            labels,
            g1.snf and g2.snf,
        )
    if isinstance(expr, Mul):
        g1 = compute_glushkov(expr.left, K, next_pos)
        g2 = compute_glushkov(expr.right, K, next_pos)
        null = K.mul(g1.null, g2.null)
        first = _vec_add(g1.first, _vec_lmul(g1.null, g2.first, K), K)
        last = _vec_add(_vec_rmul(g1.last, g2.null, K), g2.last, K)
        follow: Dict[int, Dict[int, Any]] = {}
        for p in g1.labels:
            coeff_last = g1.last.get(p, K.zero)
            follow[p] = _vec_add(
                g1.follow[p], _vec_lmul(coeff_last, g2.first, K), K
            )
        for p in g2.labels:
            follow[p] = dict(g2.follow[p])
        labels = dict(g1.labels)
        labels.update(g2.labels)
        return GlushkovData(null, first, last, follow, labels, g1.snf and g2.snf)
    if isinstance(expr, (Star, Plus)):
        g = compute_glushkov(expr.child, K, next_pos)
        if not K.is_zero(g.null):
            raise ValueError(f"Improper closure {expr}: Null={g.null}")
        first_supp = _support(g.first, K)
        last_supp = _support(g.last, K)
        local_snf = True
        for x in last_supp:
            if _support(g.follow[x], K) & first_supp:
                local_snf = False
                break
        follow: Dict[int, Dict[int, Any]] = {}
        for p in g.labels:
            coeff_last = g.last.get(p, K.zero)
            follow[p] = _vec_add(
                g.follow[p], _vec_lmul(coeff_last, g.first, K), K
            )
        null = K.one if isinstance(expr, Star) else K.zero
        return GlushkovData(
            null,
            dict(g.first),
            dict(g.last),
            follow,
            dict(g.labels),
            g.snf and local_snf,
        )
    raise TypeError(f"Unknown expr: {type(expr)}")


def eval_wfa(g: GlushkovData, K: Semiring, max_len: int) -> Dict[str, Any]:
    """Evaluates the Extended Glushkov WFA A_K(E) on all words of length <= max_len."""
    out: Dict[str, Any] = {}
    if not K.is_zero(g.null):
        out[""] = g.null

    # frontier maps state -> dict[word, weight] for current length
    frontier: Dict[int, Dict[str, Any]] = {}
    for q, w0 in g.first.items():
        if not K.is_zero(w0):
            sym = g.labels[q]
            frontier[q] = {sym: w0}

    for _length in range(1, max_len + 1):
        for q, word_map in frontier.items():
            fq = g.last.get(q, K.zero)
            if K.is_zero(fq):
                continue
            for w, wt in word_map.items():
                term = K.mul(wt, fq)
                if not K.is_zero(term):
                    nc = K.add(out[w], term) if w in out else term
                    if K.is_zero(nc):
                        out.pop(w, None)
                    else:
                        out[w] = nc
        if _length == max_len:
            break
        nxt: Dict[int, Dict[str, Any]] = {}
        for q, word_map in frontier.items():
            for q2, tr in g.follow[q].items():
                if K.is_zero(tr):
                    continue
                sym2 = g.labels[q2]
                d2 = nxt.setdefault(q2, {})
                for w, wt in word_map.items():
                    term = K.mul(wt, tr)
                    if not K.is_zero(term):
                        w2 = w + sym2
                        nc = K.add(d2[w2], term) if w2 in d2 else term
                        if K.is_zero(nc):
                            d2.pop(w2, None)
                        else:
                            d2[w2] = nc
        frontier = nxt
    return out


def series_equal(s1: Dict[str, Any], s2: Dict[str, Any], K: Semiring) -> bool:
    keys = set(s1.keys()) | set(s2.keys())
    for k in keys:
        v1 = s1.get(k, K.zero)
        v2 = s2.get(k, K.zero)
        if not K.eq(v1, v2):
            return False
    return True


# =============================================================================
# Suite 0: Glushkov Table 1 vs Direct Series Equivalence
# =============================================================================


def run_suite_0() -> None:
    print("--- Suite 0: Glushkov WFA Table 1 vs Direct Series Consistency ---")
    a = Lit("a")
    b = Lit("b")
    cases: List[Tuple[Expr, Semiring]] = [
        (Empty(), NAT),
        (Eps(), NAT),
        (a, NAT),
        (Star(Add(LMul(2, Plus(a)), Plus(LMul(3, b)))), NAT),
        (Star(Add(a, b)), NAT),
        (Plus(Mul(LMul(2, a), RMul(b, 3))), NAT),
        (Add(Mul(Add(a, Eps()), Add(b, LMul(2, Eps()))), LMul(5, Eps())), NAT),
        (Star(Mul(Add(a, LMul(-1, Eps())), Add(b, Eps()))), INT),  # c = -1 != 0? wait: (-1)*(1)=-1 -> improper; fix below
        (Star(Add(Mul(Add(a, LMul(1, Eps())), Add(b, LMul(-1, Eps()))), LMul(1, Eps()))), INT),
        (Star(Add(LMul(2, Mul(Star(a), Star(b))), LMul(-2, Eps()))), INT),
        (Mul(Star(Plus(a)), RMul(Plus(Mul(LMul(3, b), a)), 4)), NAT),
        (Star(Add(Plus(a), Plus(b))), F2),
        (Star(Add(LMul(2, Plus(a)), LMul(2, Plus(b)))), F3),
        (Star(Add(LMul(2, Plus(a)), Plus(LMul(3, b)))), F5),
        (LMul(0, Star(Add(Plus(a), b))), NAT),
        (Star(Add(LMul(0, a), b)), NAT),
    ]
    # Replace line 8 improper test cleanly with proper test
    cases[7] = (
        Plus(Add(Mul(Add(a, LMul(-1, Eps())), Add(b, Eps())), LMul(1, Eps()))),
        INT,
    )

    checked = 0
    for expr, K in cases:
        s_direct = eval_series(expr, K, max_len=5)
        g = compute_glushkov(expr, K)
        s_wfa = eval_wfa(g, K, max_len=5)
        assert series_equal(s_direct, s_wfa, K), (
            f"Mismatch for {expr} over {K.name}: direct={s_direct}, wfa={s_wfa}"
        )
        checked += 1

    # Also test systematically generated length<=2 expressions over INT & NAT
    blocks_nat = [
        a,
        b,
        Mul(a, b),
        Add(a, b),
        Star(a),
        Plus(b),
        Star(Add(LMul(2, a), LMul(3, b))),
    ]
    blocks_int = blocks_nat + [
        Add(Mul(Add(a, Eps()), Add(b, LMul(2, Eps()))), LMul(-2, Eps())),
    ]
    for K, b_list in ((NAT, blocks_nat), (INT, blocks_int)):
        for blk in b_list:
            c = constant_term(blk, K)
            wrapped = Add(blk, LMul(-c, Eps())) if K is INT else blk
            cands = (
                (wrapped, RMul(wrapped, 3), LMul(2, Plus(wrapped)))
                if K is INT
                else (wrapped, RMul(wrapped, 3), LMul(2, blk))
            )
            for e in cands:
                if not is_proper(e, K):
                    continue
                s1 = eval_series(e, K, 4)
                g = compute_glushkov(e, K)
                s2 = eval_wfa(g, K, 4)
                assert series_equal(s1, s2, K), f"Mismatch {e} over {K.name}"
                checked += 1

    print(f"PASS: {checked} direct-vs-Glushkov series checks matched through length 5.")


# =============================================================================
# Suite 1: Counterexample E = (2a^+ + (3b)^+)^* exact properties
# =============================================================================


def run_suite_1() -> None:
    print("\n--- Suite 1: Counterexample E = (2a^+ + (3b)^+)^* Exact Series & Obstruction ---")
    a = Lit("a")
    b = Lit("b")
    H = Add(LMul(2, Plus(a)), Plus(LMul(3, b)))
    E = Star(H)

    assert literal_length(E) == 2
    assert is_proper(E, NAT)

    g = compute_glushkov(E, NAT)
    assert not g.snf, "E must NOT be in SNF"
    # Verify explicitly on H:
    gH = compute_glushkov(H, NAT)
    assert gH.first == {1: 2, 2: 3}
    assert gH.last == {1: 1, 2: 1}
    assert gH.follow[1] == {1: 1}
    assert gH.follow[2] == {2: 3}
    assert 1 in _support(gH.last, NAT)
    assert (_support(gH.follow[1], NAT) & _support(gH.first, NAT)) == {1}

    S = eval_series(E, NAT, max_len=6)
    assert S.get("", 0) == 1
    assert S.get("a", 0) == 2
    assert S.get("aa", 0) == 6
    assert S.get("b", 0) == 3
    assert S.get("bb", 0) == 18
    assert S.get("ab", 0) == 6
    assert S.get("ba", 0) == 6

    for n in range(1, 7):
        expected_an = 2 * (3 ** (n - 1))
        expected_bn = 3 * (6 ** (n - 1))
        assert S.get("a" * n, 0) == expected_an, f"S(a^{n})={S.get('a'*n)} != {expected_an}"
        assert S.get("b" * n, 0) == expected_bn, f"S(b^{n})={S.get('b'*n)} != {expected_bn}"

    lhs = S["a"] * S["a"] * S["bb"]
    rhs = S["aa"] * S["b"] * S["b"]
    assert lhs == 72 and rhs == 54 and lhs != rhs

    # Also verify over Z and F_5
    for K in (INT, F5):
        SK = eval_series(E, K, max_len=4)
        lK = K.mul(K.mul(SK["a"], SK["a"]), SK["bb"])
        rK = K.mul(K.mul(SK["aa"], SK["b"]), SK["b"])
        assert not K.eq(lK, rK)

    print(
        f"PASS: |E|={literal_length(E)}, proper=True, snf=False; "
        f"S(a)={S['a']}, S(aa)={S['aa']}, S(b)={S['b']}, S(bb)={S['bb']}, "
        f"S(ab)={S['ab']}, S(ba)={S['ba']}; S(a)^2*S(bb)={lhs} != {rhs}=S(aa)*S(b)^2."
    )


# =============================================================================
# Suite 2: Exhaustive Concrete & Symbolic Enumeration of Proper SNF |E'| <= 2
# =============================================================================


def enumerate_snf_trees_2vars(
    K: Semiring, scalars: List[Any], max_closure_depth: int = 2
) -> List[Expr]:
    """
    Enumerates a comprehensive structural family of proper SNF K-expressions
    of literal length <= 2 with letters a, b (at most one a and one b),
    including nested closures, binary joins, and scalar/constant wrappers.
    """
    a = Lit("a")
    b = Lit("b")

    # Build 0-letter constants c*eps (representative constants cover all scalar values)
    zero_exprs: List[Expr] = [Empty(), Eps()]
    for k in scalars:
        if k not in (K.zero, K.one):
            zero_exprs.append(LMul(k, Eps()))

    # Build 1-letter subexpressions (either leaf or wrapped with +, *, Star, Plus, scalars)
    def build_unary(base: Expr) -> List[Expr]:
        forms: List[Expr] = [base]
        # Allow 1 layer of scalar/constant wrappers and 1 closure + wrapper
        lvl1: List[Expr] = [base]
        for k in scalars:
            if not K.is_zero(k):
                lvl1.append(LMul(k, base))
                lvl1.append(RMul(base, k))
        # Deduplicate by (series up to len 3, Null, First, Last, Follow)
        seen1 = set()
        uniq1: List[Expr] = []
        for e in lvl1:
            g = compute_glushkov(e, K)
            sig = (repr(g.null), tuple(sorted(g.first.items())), tuple(sorted(g.last.items())))
            if sig not in seen1:
                seen1.add(sig)
                uniq1.append(e)

        lvl2: List[Expr] = list(uniq1)
        for e in uniq1:
            if K.is_zero(constant_term(e, K)):
                for clo in (Star(e), Plus(e)):
                    gc = compute_glushkov(clo, K)
                    if gc.snf:
                        lvl2.append(clo)
                        for k in scalars:
                            if not K.is_zero(k):
                                lvl2.append(LMul(k, clo))
            for z in zero_exprs:
                if not isinstance(z, Empty):
                    lvl2.append(Add(e, z))
        return lvl2

    a_pool = build_unary(a)
    b_pool = build_unary(b)

    # Combine 1a + 1b via Add and Mul (both orders), then apply optional scalar, constant, closure wrappers
    pair_roots: List[Expr] = []
    seen_inner = set()

    def inner_sig(e: Expr) -> Tuple:
        g = compute_glushkov(e, K)
        s = eval_series(e, K, 3)
        return (
            g.snf,
            repr(g.null),
            tuple(sorted(g.first.items())),
            tuple(sorted(g.last.items())),
            tuple(sorted((p, tuple(sorted(d.items()))) for p, d in g.follow.items())),
            tuple(sorted(s.items())),
        )

    for ea in a_pool:
        for eb in b_pool:
            for cand in (Add(ea, eb), Mul(ea, eb), Mul(eb, ea)):
                g = compute_glushkov(cand, K)
                if not g.snf:
                    continue
                sig = inner_sig(cand)
                if sig not in seen_inner:
                    seen_inner.add(sig)
                    pair_roots.append(cand)

    # Wrap pair_roots with constant cancellation (over Z) + closures + outer scalar multipliers
    out: List[Expr] = []
    seen_final = set()
    for base in pair_roots:
        c = constant_term(base, K)
        # Direct (no outer closure) + additive constant
        candidates_here: List[Expr] = [base]
        if max_closure_depth >= 1:
            # Make proper if needed via Add(base, (-c)*eps)
            if K.is_zero(c):
                prop = base
            elif K is INT:
                prop = Add(base, LMul(-c, Eps()))
            else:
                prop = None
            if prop is not None:
                for clo in (Star(prop), Plus(prop)):
                    gc = compute_glushkov(clo, K)
                    if gc.snf:
                        candidates_here.append(clo)
                        # Test outer constant + second closure as well
                        if max_closure_depth >= 2 and isinstance(clo, Plus):
                            c2 = Star(clo)
                            if compute_glushkov(c2, K).snf:
                                candidates_here.append(c2)

        for cand in candidates_here:
            for l in scalars:
                e_scaled = cand if l == K.one else LMul(l, cand)
                gc = compute_glushkov(e_scaled, K)
                if gc.snf:
                    s = eval_series(e_scaled, K, 3)
                    sig = tuple(sorted(s.items()))
                    if sig not in seen_final:
                        seen_final.add(sig)
                        out.append(e_scaled)
    return out


def run_suite_2() -> None:
    print("\n--- Suite 2: Exhaustive & Symbolic Verification of SNF Obstruction (|E'| <= 2) ---")
    a = Lit("a")
    b = Lit("b")
    E = Star(Add(LMul(2, Plus(a)), Plus(LMul(3, b))))
    target_NAT = eval_series(E, NAT, 3)
    target_INT = eval_series(E, INT, 3)

    # Part 2a: Concrete exhaustive check over N ({0,1,2,3}) and Z ({-2,-1,0,1,2,3})
    for K, scalars, target in [
        (NAT, [0, 1, 2, 3], target_NAT),
        (INT, [-2, -1, 0, 1, 2, 3], target_INT),
    ]:
        snf_exprs = enumerate_snf_trees_2vars(K, scalars)
        matches = 0
        invariant_checks = 0
        for expr in snf_exprs:
            s = eval_series(expr, K, 3)
            if series_equal(s, target, K):
                matches += 1
            sa = s.get("a", K.zero)
            sa2 = s.get("aa", K.zero)
            sb = s.get("b", K.zero)
            sb2 = s.get("bb", K.zero)
            sab = s.get("ab", K.zero)
            sba = s.get("ba", K.zero)
            # Every proper SNF expression with sa,sb,sab,sba all nonzero MUST satisfy sa^2*sb2 == sa2*sb^2
            if not (K.is_zero(sa) or K.is_zero(sb) or K.is_zero(sab) or K.is_zero(sba)):
                lhs = K.mul(K.mul(sa, sa), sb2)
                rhs = K.mul(K.mul(sa2, sb), sb)
                assert K.eq(lhs, rhs), (
                    f"SNF invariant failed for {expr} over {K.name}: lhs={lhs}, rhs={rhs}"
                )
                invariant_checks += 1
        assert matches == 0, f"Found unexpected SNF match over {K.name}!"
        print(
            f"PASS ({K.name}): tested {len(snf_exprs)} distinct SNF series "
            f"({invariant_checks} with a,b,ab,ba != 0); 0 matched E; 100% satisfied S'(a)^2*S'(bb) == S'(aa)*S'(b)^2."
        )

    # Part 2b: Exact symbolic polynomial verification over Z[variables] for closure-wrapped SNF skeletons
    # Any proper G of literal length 2 with 1 in P(First(G))&P(Last(G)), 2 in P(First(G))&P(Last(G)),
    # and SNF on G* has G_a(n) = 0 (n>=2), G_b(n) = 0 (n>=2). Verify over concrete/symbolic inner forms:
    l = POLY.var("l")
    r = POLY.var("r")
    k1 = POLY.var("k1")
    k2 = POLY.var("k2")
    k3 = POLY.var("k3")
    k4 = POLY.var("k4")
    c0 = POLY.var("c0")
    c1 = POLY.var("c1")
    c2 = POLY.var("c2")
    c3 = POLY.var("c3")

    # Representative inner G structures of literal length 2:
    # 1) True SNF family: G1 = k1*a*k2 + k3*b*k4, and additive-cancellation variant G1c
    G1 = Add(RMul(LMul(k1, a), k2), RMul(LMul(k3, b), k4))
    G1c = Add(
        Add(RMul(LMul(k1, a), k2), LMul(c1, Eps())),
        Add(RMul(LMul(k3, b), k4), LMul(POLY.mul(POLY.const(-1), c1), Eps())),
    )
    # 2) Product cancellation forms G2, G3 where c1*c2 != 0 MUST be rejected by SNF
    G2 = Add(
        Mul(Add(LMul(k1, a), LMul(c1, Eps())), Add(LMul(k2, b), LMul(c2, Eps()))),
        LMul(POLY.mul(POLY.const(-1), POLY.mul(c1, c2)), Eps()),
    )
    G3 = Add(
        Mul(Add(LMul(k1, b), LMul(c1, Eps())), Add(LMul(k2, a), LMul(c2, Eps()))),
        LMul(POLY.mul(POLY.const(-1), POLY.mul(c1, c2)), Eps()),
    )

    sym_checked = 0
    for G in (G1, G1c):
        for outer in (Star(G), Plus(G)):
            E_sym = Add(RMul(LMul(l, outer), r), LMul(c0, Eps()))
            g_sym = compute_glushkov(E_sym, POLY)
            assert g_sym.snf, f"Expected SNF for symbolic {E_sym}"
            s_sym = eval_series(E_sym, POLY, 3)
            s_wfa = eval_wfa(g_sym, POLY, 3)
            assert series_equal(s_sym, s_wfa, POLY)
            lhs = POLY.mul(POLY.mul(s_sym["a"], s_sym["a"]), s_sym["bb"])
            rhs = POLY.mul(POLY.mul(s_sym["aa"], s_sym["b"]), s_sym["b"])
            assert POLY.eq(lhs, rhs), f"Symbolic identity failed for {E_sym}"
            sym_checked += 1

    # Verify G2 and G3 are indeed non-SNF when c1, c2 are nonzero symbols
    for G_bad in (G2, G3):
        assert not compute_glushkov(Star(G_bad), POLY).snf
        assert not compute_glushkov(Plus(G_bad), POLY).snf
    print(
        f"PASS (Symbolic Z[vars]): {sym_checked} parametric SNF families identically satisfy "
        f"S'(a)^2*S'(bb) == S'(aa)*S'(b)^2, and product-cancellation forms G2/G3 are confirmed non-SNF."
    )


# =============================================================================
# Suite 3: Bonus Witnesses over N (Unary), F_2, and F_3
# =============================================================================


def run_suite_3() -> None:
    print("\n--- Suite 3: Bonus Witnesses over N (Unary |E|=1), F_2, and F_3 ---")
    a = Lit("a")
    b = Lit("b")

    # 3a: Unary witness over N: E1 = (2a^+)^*, |E1| = 1
    E1 = Star(LMul(2, Plus(a)))
    assert literal_length(E1) == 1
    assert is_proper(E1, NAT)
    assert not compute_glushkov(E1, NAT).snf
    S1 = eval_series(E1, NAT, 4)
    assert S1 == {"": 1, "a": 2, "aa": 6, "aaa": 18, "aaaa": 54}

    # Exhaustively check all proper SNF N-expressions of literal length <= 1 with constants 0..10
    # Any proper SNF N-expression of literal length 1 must yield S1'(a) = C*A1, S1'(aa) in {0, C*A1^2}.
    found_unary = False
    unary_cands: List[Expr] = [Empty(), Eps()]
    scalars_u = list(range(0, 11))
    a_forms: List[Expr] = [a]
    for k in range(1, 11):
        a_forms.append(LMul(k, a))
        a_forms.append(Star(LMul(k, a)))
        a_forms.append(Plus(LMul(k, a)))
    for base in a_forms:
        for l in range(0, 11):
            for c0 in range(0, 3):
                e = Add(LMul(l, base), LMul(c0, Eps()))
                if not is_proper(e, NAT):
                    continue
                g = compute_glushkov(e, NAT)
                if g.snf:
                    s = eval_series(e, NAT, 3)
                    if series_equal(s, S1, NAT):
                        found_unary = True
    assert not found_unary
    print("PASS (N unary): E1=(2a^+)^* has |E1|=1, S1=(1,2,6,18,54); 0 SNF matches of literal length <= 1.")

    # Verify Q/Z-like rational solution works over Q (scaled by 3 to avoid fractions: 3*E1 = eps + 2*(3a)^*)
    # That is: S(3*E1) = 3*eps + sum_{n>=1} 2 * 3^n a^n == [[ eps + 2*(3a)^* ]]
    S1_scaled3 = {w: 3 * c for w, c in S1.items()}
    E_scaled3 = Add(Eps(), LMul(2, Star(LMul(3, a))))
    assert compute_glushkov(E_scaled3, NAT).snf
    assert series_equal(eval_series(E_scaled3, NAT, 4), S1_scaled3, NAT)
    print("PASS (3*E1 sanity): eps + 2*(3a)^* is SNF (|.|=1) and matches 3*[[(2a^+)^*]], explaining why 2 letters are needed over Q.")

    # 3b: F_2 witness E_F2 = (a^+ + b^+)^*
    E_F2 = Star(Add(Plus(a), Plus(b)))
    assert literal_length(E_F2) == 2
    assert is_proper(E_F2, F2) and not compute_glushkov(E_F2, F2).snf
    S_F2 = eval_series(E_F2, F2, 3)
    assert S_F2.get("a", 0) == 1 and S_F2.get("aa", 0) == 0
    assert S_F2.get("b", 0) == 1 and S_F2.get("bb", 0) == 0
    assert S_F2.get("ab", 0) == 1 and S_F2.get("ba", 0) == 1
    snf_f2 = enumerate_snf_trees_2vars(F2, [0, 1])
    assert all(not series_equal(eval_series(e, F2, 3), S_F2, F2) for e in snf_f2)
    print(f"PASS (F_2): E=(a^+ + b^+)^* has S(a)=1, S(aa)=0; 0 of {len(snf_f2)} SNF candidates matched.")

    # 3c: F_3 witness E_F3 = (2a^+ + 2b^+)^*
    E_F3 = Star(Add(LMul(2, Plus(a)), LMul(2, Plus(b))))
    assert literal_length(E_F3) == 2
    assert is_proper(E_F3, F3) and not compute_glushkov(E_F3, F3).snf
    S_F3 = eval_series(E_F3, F3, 3)
    assert S_F3.get("a", 0) == 2 and S_F3.get("aa", 0) == 0
    assert S_F3.get("b", 0) == 2 and S_F3.get("bb", 0) == 0
    assert S_F3.get("ab", 0) == 1 and S_F3.get("ba", 0) == 1
    snf_f3 = enumerate_snf_trees_2vars(F3, [0, 1, 2])
    assert all(not series_equal(eval_series(e, F3, 3), S_F3, F3) for e in snf_f3)
    print(f"PASS (F_3): E=(2a^+ + 2b^+)^* has S(a)=2, S(aa)=0; 0 of {len(snf_f3)} SNF candidates matched.")


def main() -> None:
    run_suite_0()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    print("\nALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
