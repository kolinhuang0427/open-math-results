#!/usr/bin/env python3
"""Exact zero-float verifier for counterexample to Cyras & Toni (arXiv:1603.08714, NMR 2016, §4.2, line 963).

Conjecture: assuming Contraposition, ABA+ frameworks fulfil Principle I for all remaining semantics
(<$-complete, <$-preferred, <$-grounded, <$-ideal).

Counterexample: flat 4-assumption path P_4 (a-b-c-d) with either
  (1) partial order <=_1 whose strict part is a < d, or
  (2) total preorder <=_2 given by a ~ b < c ~ d.
In both cases, {a} and {d} are both <-complete extensions while a < d (E_0 = empty), violating Principle I.

No floating-point arithmetic is used anywhere.
"""

from __future__ import annotations

import itertools
import sys


def verify_case(name: str, le_pairs: set[tuple[str, str]], expect_total: bool) -> None:
    asms = ["a", "b", "c", "d"]
    # Rules: path a - b - c - d (all heads are fresh symbols neg_x outside asms => flat)
    rules: list[tuple[frozenset[str], str]] = [
        (frozenset({"a"}), "b"),
        (frozenset({"b"}), "a"),
        (frozenset({"b"}), "c"),
        (frozenset({"c"}), "b"),
        (frozenset({"c"}), "d"),
        (frozenset({"d"}), "c"),
    ]
    rule_set = set(rules)

    # 1. Flatness: all rule heads are "neg_<x>" not in asms (guaranteed by construction)
    # 2. Exact-leaf Axiom of Contraposition (matching Example `example:fundamental`, line 548)
    for A, beta in rule_set:
        for alpha in A:
            contrap = ((A - {alpha}) | {beta}, alpha)
            assert contrap in rule_set, f"Contraposition failed for ({A}, {beta}) at {alpha}"

    # 3. Check preorder axioms (reflexive, transitive; optionally total)
    for x in asms:
        assert (x, x) in le_pairs, f"Not reflexive at {x}"
    for x in asms:
        for y in asms:
            for z in asms:
                if (x, y) in le_pairs and (y, z) in le_pairs:
                    assert (x, z) in le_pairs, f"Not transitive: {x}<= {y} <= {z}"
    if expect_total:
        for x in asms:
            for y in asms:
                assert (x, y) in le_pairs or (y, x) in le_pairs, f"Not total: {x}, {y}"

    # Strict part <
    lt = {(x, y) for (x, y) in le_pairs if (y, x) not in le_pairs}
    assert ("a", "d") in lt

    # 4. All subsets and exact <-attack relation (Definition `definition:<-attack`, line 368)
    all_sets = [frozenset(s) for k in range(len(asms) + 1) for s in itertools.combinations(asms, k)]

    def pattracks(X: frozenset[str], Y: frozenset[str]) -> bool:
        # Normal: exists A' |- neg(b) with A' <= X, b in Y, forall a' in A': not (a' < b)
        for A, b in rules:
            if b in Y and A <= X and not any((a, b) in lt for a in A):
                return True
        # Reverse: exists B' |- neg(a) with B' <= Y, a in X, exists b' in B': b' < a
        for B, a in rules:
            if a in X and B <= Y and any((b, a) in lt for b in B):
                return True
        return False

    att = {X: {Y for Y in all_sets if pattracks(X, Y)} for X in all_sets}
    cf = {X for X in all_sets if X not in att[X]}

    def defends(E: frozenset[str], x: str) -> bool:
        sx = frozenset({x})
        return all(B in att[E] for B in all_sets if sx in att[B])

    adm = {E for E in cf if all(defends(E, x) for x in E)}
    comp = {E for E in adm if all(x in E for x in asms if defends(E, x))}
    pref = {E for E in adm if not any(E < F for F in adm)}
    stab = {E for E in cf if all(frozenset({x}) in att[E] for x in asms if x not in E)}
    grd = {E for E in comp if not any(F < E for F in comp)}
    ideal_cands = {E for E in adm if all(E <= P for P in pref)}
    ideal = {E for E in ideal_cands if not any(E < F for F in ideal_cands)}

    # Check exact expected extension families
    want_comp = {
        frozenset(),
        frozenset({"a"}),
        frozenset({"d"}),
        frozenset({"a", "c"}),
        frozenset({"a", "d"}),
        frozenset({"b", "d"}),
    }
    want_pref = {frozenset({"a", "c"}), frozenset({"a", "d"}), frozenset({"b", "d"})}
    assert comp == want_comp, f"{name}: comp={comp}"
    assert pref == want_pref, f"{name}: pref={pref}"
    assert stab == want_pref, f"{name}: stab={stab}"
    assert grd == {frozenset()}, f"{name}: grd={grd}"
    assert ideal == {frozenset()}, f"{name}: ideal={ideal}"

    # 5. Explicitly verify Principle I holds for <-stable, <-grounded, <-ideal, <-preferred
    #    and FAILS for <-complete at E_0 = empty, E = {d}, E' = {a}, a < d!
    def check_principle_i(exts: set[frozenset[str]]) -> list[tuple[frozenset[str], frozenset[str], str, str]]:
        viols = []
        for E in exts:
            for Ep in exts:
                d1 = E - Ep
                d2 = Ep - E
                if len(d1) == 1 and len(d2) == 1:
                    alpha = next(iter(d1))
                    alpha_p = next(iter(d2))
                    if (alpha_p, alpha) in lt:
                        viols.append((E, Ep, alpha_p, alpha))
        return viols

    assert check_principle_i(stab) == []
    assert check_principle_i(grd) == []
    assert check_principle_i(ideal) == []
    assert check_principle_i(pref) == []
    comp_viols = check_principle_i(comp)
    assert (frozenset({"d"}), frozenset({"a"}), "a", "d") in comp_viols
    print(f"[OK] {name}: Principle I violated for <-complete by E={{d}}, E'={{a}} with a < d (total={expect_total})")


def main() -> int:
    asms = ["a", "b", "c", "d"]
    # (1) Partial order <=_1: reflexive closure of {(a, d)}
    le1 = {(x, x) for x in asms} | {("a", "d")}
    verify_case("P4 with partial order a < d", le1, expect_total=False)

    # (2) Total preorder <=_2: a ~ b < c ~ d
    le2 = {(x, y) for x in asms for y in asms if not (x in {"c", "d"} and y in {"a", "b"})}
    verify_case("P4 with total preorder a ~ b < c ~ d", le2, expect_total=True)

    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
