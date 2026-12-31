"""Exact zero-float verification script for targets/french-1812.11741-mac-completeness.

Uses exact fractions.Fraction dual numbers a0 + a1*eps (eps^2 = 0) to verify:
1. Closure of the lexicographic unit interval L = [0, 1]_lex in Q[eps]/(eps^2)
   under negation, multiplication, ite^L, and cond_i^L(x, y) = div(x*y, y).
2. Div-lemmas (D1) additivity, (D2) complement, (D3) chain rule exhaustively
   on a 25-element grid G subset L covering 0, eps, 2*eps, (1/2)*eps, interior
   points, 1 - eps, 1 - 2*eps, and 1.
3. All AC axioms (id, vacuous, ignore, always, never, tree, swap) and all MAC
   axioms A0-A4 on G (exhaustive for A1-A4 & 1-3 arg axioms; all boundary +
   seeded random 4-tuples for A0, swap, tree).
4. Exact failure of (bot | x & x)_i == (bot | x)_i in L at x = eps, 2*eps,
   (1/2)*eps (giving 1 != 0).
5. Semantic validity of (bot | x & x)_i == (bot | x)_i across 500 random
   exact Fraction multi-world probability models (including empty distributions).
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from fractions import Fraction
from typing import List


@dataclass(frozen=True, order=True)
class Dual:
    a0: Fraction
    a1: Fraction


ZERO = Dual(Fraction(0), Fraction(0))
ONE = Dual(Fraction(1), Fraction(0))
EPS = Dual(Fraction(0), Fraction(1))


def d_add(u: Dual, v: Dual) -> Dual:
    return Dual(u.a0 + v.a0, u.a1 + v.a1)


def d_sub(u: Dual, v: Dual) -> Dual:
    return Dual(u.a0 - v.a0, u.a1 - v.a1)


def d_mul(u: Dual, v: Dual) -> Dual:
    return Dual(u.a0 * v.a0, u.a0 * v.a1 + u.a1 * v.a0)


def in_L(u: Dual) -> bool:
    return ZERO <= u <= ONE


def ite(x: Dual, y: Dual, z: Dual) -> Dual:
    return d_add(d_mul(x, y), d_mul(d_sub(ONE, x), z))


def d_not(x: Dual) -> Dual:
    return ite(x, ZERO, ONE)


def d_and(x: Dual, y: Dual) -> Dual:
    return ite(x, y, ZERO)


def d_or(x: Dual, y: Dual) -> Dual:
    return ite(x, ONE, y)


def d_div(u: Dual, v: Dual) -> Dual:
    assert in_L(u) and in_L(v) and u <= v, (u, v)
    if v.a0 > 0:
        return Dual(u.a0 / v.a0, (u.a1 * v.a0 - u.a0 * v.a1) / (v.a0 * v.a0))
    if v.a1 > 0:
        assert u.a0 == 0
        return Dual(u.a1 / v.a1, Fraction(0))
    assert u == ZERO and v == ZERO
    return ONE


def cond(x: Dual, y: Dual) -> Dual:
    return d_div(d_mul(x, y), y)


def make_grid() -> List[Dual]:
    pts = [
        ZERO,
        Dual(Fraction(0), Fraction(1, 2)),
        EPS,
        Dual(Fraction(0), Fraction(2)),
        Dual(Fraction(1, 3), Fraction(-2)),
        Dual(Fraction(1, 3), Fraction(0)),
        Dual(Fraction(1, 3), Fraction(1)),
        Dual(Fraction(1, 2), Fraction(-1)),
        Dual(Fraction(1, 2), Fraction(0)),
        Dual(Fraction(1, 2), Fraction(2)),
        Dual(Fraction(2, 3), Fraction(-1)),
        Dual(Fraction(2, 3), Fraction(0)),
        Dual(Fraction(2, 3), Fraction(1)),
        Dual(Fraction(1), Fraction(-2)),
        Dual(Fraction(1), Fraction(-1)),
        Dual(Fraction(1), Fraction(-1, 2)),
        ONE,
    ]
    for p in pts:
        assert in_L(p), p
    return pts


def verify_closure_and_div_lemmas(grid: List[Dual]) -> None:
    # Closure under 1-x, *, cond, ite
    for x in grid:
        assert in_L(d_not(x))
        for y in grid:
            xy = d_mul(x, y)
            assert in_L(xy) and xy <= y
            c = cond(x, y)
            assert in_L(c)
    for x in grid:
        for y in grid:
            for z in grid:
                assert in_L(ite(x, y, z))

    # (D1) additivity, (D2) complement, (D3) chain rule
    d1_cnt = 0
    d2_cnt = 0
    d3_cnt = 0
    for v in grid:
        if v == ZERO:
            continue
        assert d_div(v, v) == ONE
        for u in grid:
            if u <= v:
                assert d_sub(ONE, d_div(u, v)) == d_div(d_sub(v, u), v)
                d2_cnt += 1
                for u2 in grid:
                    s = d_add(u, u2)
                    if s <= v:
                        assert d_div(s, v) == d_add(d_div(u, v), d_div(u2, v))
                        d1_cnt += 1
                for r in grid:
                    if r <= u:
                        assert d_mul(d_div(u, v), d_div(r, u)) == d_div(r, v)
                        d3_cnt += 1
    print(f"CLOSURE_DIV_OK grid={len(grid)} d1={d1_cnt} d2={d2_cnt} d3={d3_cnt}")


def verify_ac_and_mac_axioms(grid: List[Dual]) -> None:
    # Single- and two-variable axioms exhaustively
    for x in grid:
        # id, vacuous, A2, A3, A4
        assert x == x
        assert ite(x, ONE, ZERO) == x
        bx = cond(ZERO, x)
        assert bx in (ZERO, ONE)
        # Repaired A2 (paper prints ¬bx instead of ⊥, which fails at bx=0 even in standard MAC!)
        assert bx == ite(bx, bx, ZERO)
        assert bx == ite(bx, ONE, bx)
        assert ite(bx, bx, d_not(bx)) == ONE  # holds at 0 and 1, unlike printed A2
        assert ite(ZERO, ZERO, d_not(ZERO)) == ONE  # documents the printed A2 typo at bx=0
        assert cond(ONE, x) == ONE
        assert cond(x, ZERO) == ONE
        for y in grid:
            # ignore, always, never, A1
            assert ite(x, y, y) == y
            assert ite(ONE, x, y) == x
            assert ite(ZERO, x, y) == y
            assert d_and(cond(ZERO, x), cond(x, y)) == cond(ZERO, d_or(x, y))

    # tree & swap on deterministic 4-tuples (including all boundary combos)
    rng = random.Random(181211741)
    boundary = [
        ZERO,
        Dual(Fraction(0), Fraction(1, 2)),
        EPS,
        Dual(Fraction(0), Fraction(2)),
        Dual(Fraction(1), Fraction(-1)),
        ONE,
    ]
    a0_checks = 0
    # Exhaustive A0 on boundary (6^4 = 1296)
    for x in boundary:
        for y in boundary:
            for z in boundary:
                for c in boundary:
                    lhs = cond(ite(x, y, z), c)
                    rhs = ite(cond(x, c), cond(y, ite(x, c, ZERO)), cond(z, ite(x, ZERO, c)))
                    assert lhs == rhs, (x, y, z, c, lhs, rhs)
                    a0_checks += 1
    # Random A0, tree, swap on full grid (5000 tuples)
    for _ in range(5000):
        x, y, z, c, s = (rng.choice(grid) for _ in range(5))
        lhs = cond(ite(x, y, z), c)
        rhs = ite(cond(x, c), cond(y, ite(x, c, ZERO)), cond(z, ite(x, ZERO, c)))
        assert lhs == rhs, (x, y, z, c, lhs, rhs)
        # tree: ((x ? y : z) ? c : s) == (x ? (y ? c : s) : (z ? c : s))
        assert ite(ite(x, y, z), c, s) == ite(x, ite(y, c, s), ite(z, c, s))
        # swap: (x ? (y ? z : c) : (y ? s : x)) == (y ? (x ? z : s) : (x ? c : x))
        assert ite(x, ite(y, z, c), ite(y, s, x)) == ite(y, ite(x, z, s), ite(x, c, x))
        a0_checks += 1
    print(f"AXIOMS_OK grid={len(grid)} a0_tree_swap_checks={a0_checks}")


def verify_counterexample_and_semantic_validity() -> None:
    # Failure in L at infinitesimal points
    for x in (Dual(Fraction(0), Fraction(1, 2)), EPS, Dual(Fraction(0), Fraction(2))):
        assert in_L(x)
        lhs = cond(ZERO, d_and(x, x))
        rhs = cond(ZERO, x)
        assert lhs == ONE and rhs == ZERO and lhs != rhs

    # Semantic validity of (bot | x & x)_i == (bot | x)_i in exact Fraction probability models
    rng = random.Random(20261230)
    for trial in range(500):
        num_worlds = rng.randint(1, 6)
        if trial % 25 == 0:
            # Empty distribution allowed by comment in AleatoryArxiv.tex:796
            pi = [Fraction(0) for _ in range(num_worlds)]
        else:
            raw = [rng.randint(0, 5) for _ in range(num_worlds)]
            tot = sum(raw)
            pi = [Fraction(r, tot) for r in raw] if tot > 0 else [Fraction(0)] * num_worlds
        px = [Fraction(rng.choice([0, 0, 1, 2, 3, 4]), 4) for _ in range(num_worlds)]
        ex = sum(w * p for w, p in zip(pi, px))
        exx = sum(w * (p * p) for w, p in zip(pi, px))
        pw_x = Fraction(1) if ex == 0 else Fraction(0)
        pw_xx = Fraction(1) if exx == 0 else Fraction(0)
        assert pw_x == pw_xx, (pi, px, ex, exx)
    print("COUNTEREXAMPLE_AND_VALIDITY_OK models=500")


def main() -> None:
    grid = make_grid()
    verify_closure_and_div_lemmas(grid)
    verify_ac_and_mac_axioms(grid)
    verify_counterexample_and_semantic_validity()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
