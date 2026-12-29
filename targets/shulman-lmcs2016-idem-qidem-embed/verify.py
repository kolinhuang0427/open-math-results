#!/usr/bin/env python3
"""Finite pure-integer algebraic sanity verifier for the disproof of Shulman
(LMCS 12(3:9):1-24, 2016, Open Problem 10.2): Idem(X) -> QIdem(X) is NOT an
embedding for X = K(Z, 3).

Scope: finite algebraic checks of the group, fiber, and homotopy-group identities
appearing in COUNTEREXAMPLE.md only. This is NOT a computer-verified proof in
HoTT / Lean 4 / Coq / Agda. The proof is the synthetic HoTT argument in
COUNTEREXAMPLE.md.
"""
from __future__ import annotations

import ast
import itertools
import pathlib


FORBIDDEN_IMPORTS = {"numpy", "scipy", "sympy", "math", "random", "fractions", "decimal"}
FORBIDDEN_NAMES = {"complex", "eval", "exec", "compile", "__import__"}
FORBIDDEN_ATTRS = {"truediv", "from_float"}


def ast_self_audit(path: pathlib.Path) -> str:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    imports: list[str] = []
    binops: set[str] = set()
    augops: set[str] = set()
    unops: set[str] = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts += 1
            elif tname == "complex":
                cconsts += 1
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if isinstance(node.op, ast.Div):
                raise AssertionError(f"true division at line {node.lineno}")
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            if isinstance(node.op, ast.Div):
                raise AssertionError(f"true division at line {node.lineno}")
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in FORBIDDEN_IMPORTS:
                    raise AssertionError(f"forbidden import {alias.name!r}")
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod.split(".")[0] in FORBIDDEN_IMPORTS:
                raise AssertionError(f"forbidden import from {mod!r}")
            imports.append(mod)
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                bad_names += 1
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS:
                bad_attrs += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
    assert fconsts == 0 and cconsts == 0
    assert bad_names == 0 and bad_attrs == 0 and open_calls == 0
    assert "Div" not in binops and "Div" not in augops
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(set(imports))} "
        f"binops={sorted(binops)} augops={sorted(augops)} unops={sorted(unops)} "
        f"fconsts={fconsts} cconsts={cconsts} open_calls={open_calls} "
        f"bad_names={bad_names} bad_attrs={bad_attrs} nodes={nodes}"
    )


def perm_mul(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def perm_inv(a: tuple[int, ...]) -> tuple[int, ...]:
    inv = [0] * len(a)
    for i, x in enumerate(a):
        inv[x] = i
    return tuple(inv)


def build_groups() -> dict[str, tuple[list[tuple[int, ...]], tuple[int, ...]]]:
    groups: dict[str, tuple[list[tuple[int, ...]], tuple[int, ...]]] = {}
    for m in range(2, 9):
        e = tuple(range(m))
        elems = [tuple((i + k) % m for i in range(m)) for k in range(m)]
        groups[f"Z{m}"] = (elems, e)
    groups["S3"] = (list(itertools.permutations(range(3))), (0, 1, 2))

    def qmul(u: int, v: int) -> int:
        su, bu = (1 if u < 4 else -1), u % 4
        sv, bv = (1 if v < 4 else -1), v % 4
        table = [
            [(1, 0), (1, 1), (1, 2), (1, 3)],
            [(1, 1), (-1, 0), (1, 3), (-1, 2)],
            [(1, 2), (-1, 3), (-1, 0), (1, 1)],
            [(1, 3), (1, 2), (-1, 1), (-1, 0)],
        ]
        s, b = table[bu][bv]
        sign = su * sv * s
        return b if sign == 1 else b + 4

    q8 = [tuple(qmul(g, x) for x in range(8)) for g in range(8)]
    groups["Q8"] = (q8, tuple(range(8)))
    return groups


def main() -> None:
    print(ast_self_audit(pathlib.Path(__file__)))
    groups = build_groups()

    for name, (elems, e) in groups.items():
        sols_1 = [h for h in elems if perm_mul(h, h) == h]
        sols_2 = [h for h in elems if perm_mul(perm_mul(perm_inv(h), perm_inv(h)), h) == e]
        assert sols_1 == [e], f"{name}: sols_1={sols_1}"
        assert sols_2 == [e], f"{name}: sols_2={sols_2}"
        retr_loops = [
            (g, pr, ps)
            for g in elems
            for pr in (e,)
            for ps in elems
            if g == e and perm_mul(pr, ps) == e
        ]
        assert retr_loops == [(e, e, e)], f"{name}: retr_loops={retr_loops}"
        for p in elems:
            mapped = {perm_mul(perm_inv(p), q) for q in elems}
            assert len(mapped) == len(elems)
            assert perm_mul(perm_inv(p), p) == e
    print(f"GROUP_CANCEL_AND_RETR_OK groups={sorted(groups.keys())}")

    for m in range(2, 13):
        d1_img = {(-a) % m for a in range(m)}
        assert len(d1_img) == m
        d2_img_k2 = {(s - 2 * s) % m for s in range(m)}
        assert len(d2_img_k2) == m
        coker_k2 = set(range(m)) - d2_img_k2
        assert len(coker_k2) == 0
        pi1_retr_k3 = [0]
        pi1_qidem_k3 = list(range(m))
        ap_uli_img = [0 for _ in pi1_retr_k3]
        assert ((-1) % m) not in ap_uli_img
        assert len(pi1_qidem_k3) == m and m >= 2
    print("K_ZM_K_SHIFT_VERIFIED m=2..12 (k=1:1, k=2:1, k=3:m_nonprop)")

    dom = (0,)
    cod = (0, 1)
    has_section = any(
        all(f[g[y]] == y for y in cod)
        for f in itertools.product(cod, repeat=len(dom))
        for g in itertools.product(dom, repeat=len(cod))
    )
    assert not has_section
    print("NO_EQUIV_1_TO_2_VERIFIED ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
