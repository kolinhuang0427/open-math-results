#!/usr/bin/env python3
"""Exact zero-float verifier for the refutation of the Frobenius-variety
question in Delgado-Garcia-Sanchez-Rosales (arXiv:1304.6552v1, main.tex:264).

Counterexample: S* = <5, 6, 7, 8> = (1/3)<5, 8>.
Verifies:
  1) Exact equality S* == {0,5,6,7,8} U [10, inf), gaps == {1,2,3,4,9},
     F(S*) == 9, minimal generators == {5,6,7,8} (embedding dimension 4 != 2).
  2) Exact Toms decomposition S* == (1/3)<5, 8> with pairwise coprime
     (3, 5, 8), and exact proportionally modular representation S(8, 40, 3).
  3) Irreducibility: for every gap x in {1,2,3,4,9}, adding x to S* and
     closing under addition forces 9 into the oversemigroup (so S* cannot be
     T1 cap T2 for any T1, T2 strictly containing S*).
  4) Leaf property: no minimal generator of S* exceeds F(S*) = 9 (so no
     numerical semigroup T has T U {F(T)} == S*).
"""

from __future__ import annotations

from math import gcd


def close_semigroup(seeds: set[int], lim: int) -> set[int]:
    in_s = [False] * (lim + 1)
    in_s[0] = True
    for g in seeds:
        if 0 < g <= lim:
            in_s[g] = True
    for i in range(lim + 1):
        if in_s[i]:
            for g in seeds:
                if g > 0 and i + g <= lim:
                    in_s[i + g] = True
    return {x for x in range(lim + 1) if in_s[x]}


def main() -> None:
    lim = 120
    s_star = close_semigroup({5, 6, 7, 8}, lim)
    expected = {0, 5, 6, 7, 8} | set(range(10, lim + 1))
    assert s_star == expected, f"Mismatch: {s_star ^ expected}"

    gaps = sorted(set(range(lim + 1)) - s_star)
    assert gaps == [1, 2, 3, 4, 9], f"Unexpected gaps: {gaps}"
    frob = gaps[-1]
    assert frob == 9

    # Minimal generators of S*
    min_gens = []
    for x in sorted(s_star):
        if x == 0:
            continue
        if not any((x - y) in s_star and y in s_star for y in min_gens if y < x):
            min_gens.append(x)
    assert min_gens == [5, 6, 7, 8], f"Unexpected min_gens: {min_gens}"
    assert len(min_gens) == 4 and len(min_gens) != 2

    # Leaf property: no minimal generator exceeds F(S*) = 9
    assert all(g <= frob for g in min_gens)
    # Also directly check removing any single element m in [10, 40] breaks closure
    for m in range(10, 41):
        assert any((m - g) in s_star and (m - g) > 0 for g in min_gens)

    # Toms decomposition: S* = (1/3) <5, 8>
    L, q1, m1 = 3, 5, 8
    assert gcd(q1, m1) == 1 and gcd(L, q1) == 1 and gcd(L, m1) == 1
    s58 = close_semigroup({q1, m1}, L * lim)
    # Check Frobenius number of <5, 8> is 27
    assert 27 not in s58 and all(z in s58 for z in range(28, L * lim + 1))
    toms_div = {x for x in range(lim + 1) if (L * x) in s58}
    assert toms_div == s_star, f"Toms mismatch: {toms_div ^ s_star}"

    # Side remark: S* = S(8, 40, 3)
    pm = {x for x in range(lim + 1) if (8 * x) % 40 <= 3 * x}
    assert pm == s_star, f"PM mismatch: {pm ^ s_star}"

    # Irreducibility: every proper oversemigroup of S* contains 9 (and S* is symmetric)
    for x in gaps:
        over = close_semigroup(s_star | {x}, 20)
        assert 9 in over, f"Adding gap {x} failed to produce 9!"
        if x != frob:
            assert (frob - x) in s_star

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
