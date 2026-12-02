#!/usr/bin/env python3
"""Exact verifier for Davies (2017, arXiv:1705.07150) Open Problem 3."""

import ast
from math import comb, factorial, gcd
from pathlib import Path


def ast_purity_check(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "random":
            raise AssertionError(f"random reference at line {node.lineno}")


def monoid_closure(a: list[int], b: list[int]) -> set[tuple[int, ...]]:
    n = len(a)
    id_t = tuple(range(n))
    gens = (tuple(a), tuple(b))
    seen = {id_t}
    queue = [id_t]
    idx = 0
    while idx < len(queue):
        cur = queue[idx]
        idx += 1
        for g in gens:
            nxt = tuple(g[cur[i]] for i in range(n))
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def verify_suite_1_small_cases() -> None:
    # V_n^d generators from arXiv:1705.07150v2 L247-273 (0-indexed)
    small = [
        (2, [1, 0], [0, 0], 4),
        (3, [1, 2, 0], [0, 0, 2], 24),
        (4, [1, 2, 3, 0], [0, 0, 3, 2], 176),
        (5, [1, 2, 3, 4, 0], [0, 0, 3, 4, 2], 2110),
        (6, [1, 2, 3, 4, 5, 0], [0, 3, 0, 4, 5, 1], 32262),
    ]
    for n, a, b, expected_size in small:
        M = monoid_closure(a, b)
        assert len(M) == expected_size, f"n={n}: got {len(M)} != {expected_size}"
        assert len(M) > (n - 1) ** n
        # Strongly connected -> accessible from 0 and co-accessible for any nonempty F
        for p in range(n):
            reach_p = {m[p] for m in M}
            assert len(reach_p) == n
    print("Suite 1 PASS: V_2^1..V_6^2 sizes (4, 24, 176, 2110, 32262) > (n-1)^n and strongly connected.")


def choose_lm(n: int) -> tuple[int, int]:
    if n % 2 == 1:
        l = (n - 1) // 2
    elif n % 4 == 0:
        l = n // 2 - 1
    else:
        l = n // 2 - 2
    m = n - l
    assert 2 <= l < m and gcd(l, m) == 1 and m >= 4
    return l, m


def verify_suite_2_medium_n_and_u_gens() -> None:
    # Check exact U_{2,5} (n=7) generators from 1705.07150 L226-235
    alpha_25 = [1, 0, 3, 4, 5, 6, 2]
    beta_25 = [2, 1, 2, 3, 4, 5, 0]
    M25 = monoid_closure(alpha_25, beta_25)
    assert len(M25) == 610871 > 6 ** 7
    for p in range(7):
        assert len({m[p] for m in M25}) == 7

    # Check exact U_{3,4} (n=7) with beta = [3, 1, 2, 3, 4, 5, 0]
    alpha_34 = [1, 2, 0, 4, 5, 6, 3]
    beta_34 = [3, 1, 2, 3, 4, 5, 0]
    M34 = monoid_closure(alpha_34, beta_34)
    assert len(M34) == 607285 > 6 ** 7

    # Exact integer inequality n^n - E1_ub - E2_ub > (n-1)^n for n = 7..13
    for n in range(7, 14):
        l, m = choose_lm(n)
        e1_ub = n * ((n - 1) ** m) + comb(n, 2) * (2 ** l) * ((n - 2) ** m)
        if l >= 3:
            e1_ub += (n ** l) * ((n - 3) ** m)
        e2_ub = sum(((-1) ** j) * comb(4, j) * ((n - j) ** n) for j in range(5))
        assert (n ** n) - e1_ub - e2_ub > (n - 1) ** n, f"Failed at n={n}"
    print("Suite 2 PASS: U_{2,5}=610871, U_{3,4}=607285, and exact integer bound |U_{l,m}| > (n-1)^n for n=7..13.")


def exp_neg_scaled(x_num: int, x_den: int, max_k_even: int, scale: int) -> tuple[int, int]:
    """Return integer (lo, hi) such that lo <= scale * exp(-x_num/x_den) <= hi."""
    assert max_k_even % 2 == 0 and max_k_even * x_den >= x_num
    # Term k is (-1)^k * (x_num^k * scale) / (x_den^k * k!)
    # Check scale divisible by x_den^max_k_even * max_k_even!
    partial_odd = 0
    partial_even = 0
    for k in range(max_k_even + 1):
        denom = (x_den ** k) * factorial(k)
        assert scale % denom == 0, f"Scale not divisible by denom at k={k}"
        term = ((-1) ** k) * (x_num ** k) * (scale // denom)
        if k <= max_k_even - 1:
            partial_odd += term
        partial_even += term
    assert partial_odd <= partial_even
    return partial_odd, partial_even


def verify_suite_3_universal_algebraic_bounds() -> None:
    # 1. Discrete convexity check (Lemma 1): (x^2 - x + 1)*(x + 1)^2 - x^4 == x^3 + x + 1 > 0
    for x in range(2, 51):
        lhs = (x * x - x + 1) * ((x + 1) ** 2) - (x ** 4)
        assert lhs == x ** 3 + x + 1 > 0
    # 2. (n / (n - 1))^n <= n^2 for n = 2..100
    for n in range(2, 101):
        assert n ** n <= (n * n) * ((n - 1) ** n)
    # 3. Exact scaled integer Taylor verification for all n >= 14:
    # Choose common integer denominator D divisible by 2^12 * 15! * 26 * 22
    D = (2 ** 12) * factorial(15) * 26 * 22
    e1_lo, e1_hi = exp_neg_scaled(1, 1, 10, D)
    _, e2_hi = exp_neg_scaled(2, 1, 12, D)
    e3_lo, _ = exp_neg_scaled(3, 1, 14, D)
    _, e4_hi = exp_neg_scaled(4, 1, 15 + 1, D)
    _, e32_hi = exp_neg_scaled(3, 2, 12, D)

    # Numerator of total upper bound over D:
    # (1 - 4*(25/26)*e1_lo/D + 6*e2_hi/D - 4*(13/22)*e3_lo/D + e4_hi/D) + e32_hi/D + e1_hi/D + 1/196 + 16/2744
    # Multiply through by 14^3 = 2744 so everything is an exact integer:
    M = 2744
    e2_scaled = D - 4 * 25 * (e1_lo // 26) + 6 * e2_hi - 4 * 13 * (e3_lo // 22) + e4_hi
    total_num = M * (e2_scaled + e32_hi + e1_hi) + (14 + 16) * D
    assert total_num < M * D, f"Failed universal n>=14 bound: {total_num} >= {M * D}"
    # Also confirm < 9/10 of M*D:
    assert 10 * total_num < 9 * M * D
    print("Suite 3 PASS: Discrete convexity (Lemma 1) and universal n>=14 exact bound (< 9/10 < 1) verified.")


def main() -> None:
    ast_purity_check(Path(__file__).resolve())
    print("Suite 0 PASS: verify.py AST purity check clean (no floats, true divisions, float(), or random).")
    verify_suite_1_small_cases()
    verify_suite_2_medium_n_and_u_gens()
    verify_suite_3_universal_algebraic_bounds()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
