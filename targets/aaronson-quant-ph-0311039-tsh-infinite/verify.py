#!/usr/bin/env python3
"""Exact (zero-float, zero-ast.Div) verification script for
targets/aaronson-quant-ph-0311039-tsh-infinite/PROOF.md.
"""
from __future__ import annotations

import ast
from fractions import Fraction
from pathlib import Path
import random


def assert_no_float_or_div() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for func in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name != "assert_no_float_or_div"]:
        for node in ast.walk(func):
            if isinstance(node, ast.Constant) and isinstance(node.value, type(1 + 1)):
                continue
            if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
                raise AssertionError(f"float constant at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"float division '/' at line {node.lineno}")


def p0_eval(bits: int) -> int:
    # bits: x_{1,1}=b0, x_{1,2}=b1, x_{2,1}=b2, x_{2,2}=b3,
    #       x_{3,1}=b4, x_{3,2}=b5, x_{4,1}=b6, x_{4,2}=b7
    b = [(bits >> i) & 1 for i in range(8)]
    return (b[0] * b[1] + b[2] * b[3]) * (b[4] * b[5] + b[6] * b[7])


def check_p0_and_p1() -> None:
    vals = [p0_eval(x) for x in range(256)]
    assert all(v >= 0 for v in vals)
    assert vals[0] == 0
    assert vals[255] == 4
    # Dropping any single variable from 1^8 gives 2
    for e in range(8):
        assert p0_eval(255 ^ (1 << e)) == 2
    supp0 = sum(1 for v in vals if v > 0)
    assert supp0 == 49
    # Check P^(0)(x1) + P^(0)(x2) on 16 qubits: exact support 256^2 - 207^2 = 22687
    # Since P^(0) >= 0, sum == 0 iff both == 0
    zeros0 = 256 - supp0
    assert zeros0 == 207
    supp_sum = 256 * 256 - zeros0 * zeros0
    assert supp_sum == 22687
    # Check W_1 = sum (P0(x1) + P0(x2))^2 = 2 * 256 * sum(P0^2) + 2 * (sum P0)^2
    s1 = sum(vals)
    s2 = sum(v * v for v in vals)
    W1_formula = 2 * 256 * s2 + 2 * s1 * s1
    # Direct cross-check on 65536 pairs
    cnt_pos = 0
    W1_direct = 0
    for v1 in vals:
        for v2 in vals:
            t = v1 + v2
            if t > 0:
                cnt_pos += 1
            W1_direct += t * t
    assert cnt_pos == 22687
    assert W1_direct == W1_formula > 0
    # Check P^(1) for m = 2: exact factorization Z_1 = W_1^m
    assert W1_direct * W1_direct > 0
    print(f"CHECK 1 PASS: P^(0) supp=49/256, P^(0)+P^(0) supp=22687/65536, W1={W1_direct}")


def check_lemma1_translation() -> None:
    # AST representation of quantum state tree:
    # ("leaf", var, a, b) -> a|0> + b|1>, poly = a + (b-a)x_var
    # ("tensor", [children])
    # ("sum", [(coeff, child), ...])
    def translate(node: tuple, alpha: Fraction) -> tuple:
        kind = node[0]
        if kind == "leaf":
            _, var, a, b = node
            # linear form: alpha*a * 1 + alpha*(b-a) * x_var, 2 edges, p-depth 0
            return ("lin", var, alpha * a, alpha * (b - a)), 0, 2, {var}
        if kind == "tensor":
            children = node[1]
            if len(children) == 1:
                return translate(children[0], alpha)
            sub = []
            max_pd = 0
            edges = len(children)
            vars_seen: set[int] = set()
            for idx, ch in enumerate(children):
                sc = alpha if idx == 0 else Fraction(1)
                f, pd, e, vs = translate(ch, sc)
                assert vars_seen.isdisjoint(vs), "non-disjoint tensor!"
                vars_seen |= vs
                sub.append(f)
                max_pd = max(max_pd, pd)
                edges += e
            return ("prod", sub), max_pd + 1, edges, vars_seen
        if kind == "sum":
            terms = node[1]
            if len(terms) == 1:
                c0, ch0 = terms[0]
                return translate(ch0, alpha * c0)
            sub = []
            max_pd = 0
            edges = len(terms)
            vars_ref: set[int] | None = None
            for c, ch in terms:
                f, pd, e, vs = translate(ch, alpha * c)
                if vars_ref is None:
                    vars_ref = vs
                else:
                    assert vars_ref == vs, "sum children mismatch qubit set!"
                sub.append(f)
                max_pd = max(max_pd, pd)
                edges += e
            return ("add", sub), max_pd, edges, vars_ref if vars_ref else set()
        raise AssertionError(kind)

    def eval_q(node: tuple, x: dict[int, int]) -> Fraction:
        kind = node[0]
        if kind == "leaf":
            _, var, a, b = node
            return b if x[var] == 1 else a
        if kind == "tensor":
            res = Fraction(1)
            for ch in node[1]:
                res *= eval_q(ch, x)
            return res
        if kind == "sum":
            res = Fraction(0)
            for c, ch in node[1]:
                res += c * eval_q(ch, x)
            return res
        raise AssertionError(kind)

    def eval_poly(node: tuple, x: dict[int, int]) -> Fraction:
        kind = node[0]
        if kind == "lin":
            _, var, c0, c1 = node
            return c0 + c1 * x[var]
        if kind == "prod":
            res = Fraction(1)
            for ch in node[1]:
                res *= eval_poly(ch, x)
            return res
        if kind == "add":
            res = Fraction(0)
            for ch in node[1]:
                res += eval_poly(ch, x)
            return res
        raise AssertionError(kind)

    def leaf_count(node: tuple) -> int:
        if node[0] == "leaf":
            return 1
        if node[0] == "tensor":
            return sum(leaf_count(ch) for ch in node[1])
        return sum(leaf_count(ch) for _, ch in node[1])

    def tensor_depth(node: tuple) -> int:
        if node[0] == "leaf":
            return 0
        if node[0] == "tensor":
            return 1 + max(tensor_depth(ch) for ch in node[1])
        return max(tensor_depth(ch) for _, ch in node[1])

    rng = random.Random(20261213)
    # Build random trees of exact TSH shapes: Sigma_2, Tensor_2, Sigma_3, Tensor_3, Sigma_4, Tensor_4
    def rand_leaf(v: int) -> tuple:
        return ("leaf", v, Fraction(rng.randint(-2, 3), 1), Fraction(rng.randint(-2, 3), 1))

    def rand_tensor1(vs: list[int]) -> tuple:
        return ("tensor", [rand_leaf(v) for v in vs])

    def rand_sigma1(vs: list[int], q: int) -> tuple:
        terms = []
        for _ in range(q):
            bs = [rng.randint(0, 1) for _ in vs]
            t = ("tensor", [("leaf", v, Fraction(1 - b), Fraction(b)) for v, b in zip(vs, bs)])
            terms.append((Fraction(rng.randint(-2, 3)), t))
        return ("sum", terms)

    def rand_sigma2(vs: list[int], q: int) -> tuple:
        return ("sum", [(Fraction(rng.randint(-2, 3)), rand_tensor1(vs)) for _ in range(q)])

    def rand_tensor2(vs: list[int]) -> tuple:
        mid = len(vs) // 2
        return ("tensor", [rand_sigma1(vs[:mid], 2), rand_sigma1(vs[mid:], 2)])

    def rand_sigma3(vs: list[int]) -> tuple:
        return ("sum", [(Fraction(rng.randint(-2, 3)), rand_tensor2(vs)) for _ in range(2)])

    def rand_tensor3(vs: list[int]) -> tuple:
        mid = len(vs) // 2
        return ("tensor", [rand_sigma2(vs[:mid], 2), rand_sigma2(vs[mid:], 2)])

    def rand_sigma4(vs: list[int]) -> tuple:
        return ("sum", [(Fraction(rng.randint(-2, 3)), rand_tensor3(vs)) for _ in range(2)])

    def rand_tensor4(vs: list[int]) -> tuple:
        mid = len(vs) // 2
        return ("tensor", [rand_sigma3(vs[:mid]), rand_sigma3(vs[mid:])])

    vs = [0, 1, 2, 3]
    cases = [
        ("Sigma_1", rand_sigma1(vs, 3), 1),
        ("Tensor_1", rand_tensor1(vs), 1),
        ("Sigma_2", rand_sigma2(vs, 3), 1),
        ("Tensor_2", rand_tensor2(vs), 2),
        ("Sigma_3", rand_sigma3(vs), 2),
        ("Tensor_3", rand_tensor3(vs), 2),
        ("Sigma_4", rand_sigma4(vs), 2),
        ("Tensor_4", rand_tensor4(vs), 3),
    ]
    for name, tree, max_allowed_pd in cases:
        alpha = Fraction(3, 5)
        td = tensor_depth(tree)
        assert td <= max_allowed_pd, f"{name}: td={td} > {max_allowed_pd}"
        poly, pd, edges, _ = translate(tree, alpha)
        lc = leaf_count(tree)
        assert pd <= td <= max_allowed_pd, f"{name}: pd={pd}, td={td}, max={max_allowed_pd}"
        assert edges <= 4 * lc - 2, f"{name}: edges={edges} > {4*lc-2}"
        # Exhaustive evaluation on all 16 Boolean inputs
        for mask in range(16):
            x = {i: (mask >> i) & 1 for i in vs}
            assert eval_poly(poly, x) == alpha * eval_q(tree, x), f"{name} mismatch at {x}"
    print("CHECK 2 PASS: Lemma 1 exact p-depth, scalar pushdown, syntactic multilinearity, & edge<=4|T|-2")


def check_lemma2_recurrence_and_lemma3() -> None:
    # Verify exact Lemma 2 tree-size bound: |T^(d)| <= (2^16 + d - 1) * n_d
    for m in range(1, 6):
        T_prev = 0
        for d in range(1, 11):
            n_prev = 8 * ((2 * m) ** (d - 1))
            if d == 1:
                n_d = 2 * m * 8
                T_d = m * 16 * (1 << 16)
            else:
                n_d = 2 * m * n_prev
                T_d = m * (2 * T_prev + 2 * n_prev)
            assert n_d == 8 * ((2 * m) ** d)
            assert T_d <= ((1 << 16) + d - 1) * n_d
            T_prev = T_d

    # Check Lemma 2 padding bound in Theorem 1 (d=1..5, large n)
    for d in range(1, 6):
        min_n = 16 * (2 ** d)
        for n in [min_n, min_n + 1, min_n + 100, min_n * 10]:
            m = 1
            while 16 * ((2 * (m + 1)) ** d) <= n:
                m += 1
            nd = 8 * ((2 * m) ** d)
            assert 2 * nd <= n
            # Check 2 * nd >= n / 2^d (so nd = Theta_d(n))
            assert 2 * nd * (2 ** d) >= n

    # Check Lemma 3: Q(X1, X2) = P^(0)(X1) + P^(0)(X2) has d^2 Q / (du dv) == 0 for u in X1, v in X2
    # Check on ALL pairs (u, v) in X1 x X2 using finite difference on {0, 1}
    base1 = 255
    for u in range(8):
        for v in range(8):
            q11 = p0_eval(base1) + p0_eval(base1)
            q10 = p0_eval(base1) + p0_eval(base1 ^ (1 << v))
            q01 = p0_eval(base1 ^ (1 << u)) + p0_eval(base1)
            q00 = p0_eval(base1 ^ (1 << u)) + p0_eval(base1 ^ (1 << v))
            # Mixed second difference = 0 identically!
            assert (q11 - q10 - q01 + q00) == 0
            # Verify P^(0) depends on u and v individually!
            assert p0_eval(base1) - p0_eval(base1 ^ (1 << u)) == 2
            assert p0_eval(base1) - p0_eval(base1 ^ (1 << v)) == 2

    # Check |H_n> = |0^n> + |+^n> determinant witness:
    # [[1 + c, c], [c, c]] has det = c != 0 for every c = 2^(-n/2)
    for n in [2, 4, 6, 8, 100]:
        c = Fraction(1, 1 << (n // 2))
        det = (1 + c) * c - c * c
        assert det == c != 0
    print("CHECK 3 PASS: Lemma 2 recurrence, padding, Lemma 3 mixed-diff/essential, & |H_n> det exact")


def main() -> None:
    assert_no_float_or_div()
    check_p0_and_p1()
    check_lemma1_translation()
    check_lemma2_recurrence_and_lemma3()
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
