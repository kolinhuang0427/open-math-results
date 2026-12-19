"""Independent zero-float verifier for Kullmann-Zhao (arXiv:1408.0629v5)
Question que:maxvdegns — exact value maxvdeg(MU'_{delta=k}) = 4 for all k >= 2 —
in targets/kullmann-1408.0629-maxvdegns/PROOF.md.

Written strictly from 1408.0629v5 L2062-2085 and PROOF.md without reading the
author's verify.py or scratch notes. Pure Python stdlib (zero floats, zero ast.Div).
"""

from __future__ import annotations

import ast
from itertools import product
import sys
from typing import Dict, FrozenSet, List, Set


def sat_eval(clauses: List[FrozenSet[int]], assign: Dict[int, bool]) -> bool:
    for cl in clauses:
        ok = False
        for lit in cl:
            val = assign[abs(lit)]
            if (lit > 0 and val) or (lit < 0 and not val):
                ok = True
                break
        if not ok:
            return False
    return True


def is_sat_exhaustive(clauses: List[FrozenSet[int]], vars_set: Set[int]) -> bool:
    vs = sorted(vars_set)
    for bits in product((False, True), repeat=len(vs)):
        if sat_eval(clauses, dict(zip(vs, bits))):
            return True
    return False


def build_Fk(k: int) -> List[FrozenSet[int]]:
    assert k >= 2
    r = k - 1
    clauses: List[FrozenSet[int]] = [frozenset(-v for v in range(1, 2 * r + 1))]
    for i in range(1, r + 1):
        a, b = 2 * i - 1, 2 * i
        clauses.append(frozenset({a, b}))
        clauses.append(frozenset({-a, b}))
        clauses.append(frozenset({-b, a}))
    return clauses


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)

    for k in range(2, 26):
        r = k - 1
        F = build_Fk(k)
        # Distinct, non-empty, clash-free
        assert len(set(F)) == len(F) == 3 * r + 1 == 3 * k - 2
        vars_all: Set[int] = set()
        ld: Dict[int, int] = {}
        for cl in F:
            assert cl
            for lit in cl:
                assert -lit not in cl
                vars_all.add(abs(lit))
                ld[lit] = ld.get(lit, 0) + 1
        assert vars_all == set(range(1, 2 * r + 1))
        assert len(F) - len(vars_all) == k
        for v in vars_all:
            assert ld[v] == 2 and ld[-v] == 2

        # Explicit witness assignments for all 3k - 2 deletions
        ones = {v: True for v in vars_all}
        assert sat_eval(F[1:], ones)
        for i in range(1, r + 1):
            a, b = 2 * i - 1, 2 * i
            for target_cl, patch in (
                (frozenset({a, b}), {a: False, b: False}),
                (frozenset({-a, b}), {a: True, b: False}),
                (frozenset({-b, a}), {a: False, b: True}),
            ):
                asg = dict(ones)
                asg.update(patch)
                sub = [cl for cl in F if cl != target_cl]
                assert sat_eval(sub, asg)
            # VMU witness: drop all clauses containing a (or b)
            sub_v = [cl for cl in F if a not in cl and -a not in cl]
            assert sat_eval(sub_v, {v: True for v in vars_all if v != a})

        # Exhaustive truth-table UNSAT + full deletion SAT check for k = 2..7 (n <= 12)
        if k <= 7:
            assert not is_sat_exhaustive(F, vars_all)
            for idx in range(len(F)):
                sub = F[:idx] + F[idx + 1 :]
                assert is_sat_exhaustive(sub, vars_all)

        # Remark 1 check for k == 3 (non-hitting, non-saturated)
        if k == 3:
            p1, p2 = frozenset({1, 2}), frozenset({3, 4})
            assert all(-lit not in p2 for lit in p1)
            F_aug = [frozenset({1, 2, -3}) if cl == p1 else cl for cl in F]
            assert not is_sat_exhaustive(F_aug, vars_all)

    print("PASS: zero-float/zero-Div check OK; F_k verified k=2..25 (ld=2, vd=4, delta=k, MU+VMU witnesses), exhaustive_SAT_UNSAT k=2..7, remark1_k3=OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
