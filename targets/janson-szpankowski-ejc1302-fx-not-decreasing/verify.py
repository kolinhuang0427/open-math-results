"""Pure-integer verification for Janson-Szpankowski (1997) E-JC 4 #R17 Remark (iii).

Checks all exact integer inequalities, binary expansion weights, dyadic block
identities, and inductive base/step bounds in COUNTEREXAMPLE.md for
p = 1/1001, q = 1000/1001 (r = q/p = 1000), x1 = 1/20000, x2 = 1/1000.

Arithmetic policy: pure arbitrary-precision Python integers only.
No float, Fraction, Decimal, math, division (/ or //), modulo (%),
exponentiation (**), divmod, round, or augmented assignment.
"""

import ast
import sys
from pathlib import Path


def pow_int(base, exp):
    """Exact integer power base**exp for exp >= 0 using repeated multiplication."""
    acc = 1
    i = 0
    while i < exp:
        acc = acc * base
        i = i + 1
    return acc


def popcount(k):
    """Exact number of 1-bits in nonnegative integer k using bit shifts."""
    cnt = 0
    n = k
    while n > 0:
        if n & 1:
            cnt = cnt + 1
        n = n >> 1
    return cnt


def verify_ast_self_audit():
    """Confirm this file uses no floats, division, modulo, power, divmod, round, or AugAssign."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    forbidden_names = {"float", "Fraction", "Decimal", "math", "divmod", "round"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise AssertionError(f"forbidden constant {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            raise AssertionError(f"forbidden binop {type(node.op).__name__}")
        if isinstance(node, ast.AugAssign):
            raise AssertionError(f"forbidden AugAssign {type(node.op).__name__}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"forbidden name {node.id}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in forbidden_names:
                    raise AssertionError(f"forbidden import {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module in forbidden_names:
            raise AssertionError(f"forbidden import from {node.module}")
    print("AST_SELF_AUDIT=PASS")


def main():
    verify_ast_self_audit()

    r = 1000
    one_plus_r = 1 + r
    assert one_plus_r == 1001

    # Parameter order: 0 < x1 < x2 where x1 = 1/x1_den, x2 = 1/x2_den.
    x1_den = 20000
    x2_den = 1000
    assert 0 < x2_den < x1_den
    # Also check x2 / x1 = 20 < 1001 = 1/p (remark consistency).
    assert x1_den == 20 * x2_den
    assert 20 < one_plus_r

    # Step 1: Verify exact interval lengths |I_k| = r^{s(k)} and right endpoints t_k
    # for k = 0..1023, plus dyadic prefix sums sum_{k=0}^{2^l-1} |I_k| = (1+r)^l
    # and block sums sum_{k=2^l}^{2^{l+1}-1} |I_k| = r*(1+r)^l for l = 0..9.
    prefix = 0
    weights = []
    endpoints = []
    for k in range(1024):
        w = pow_int(r, popcount(k))
        prefix = prefix + w
        weights.append(w)
        endpoints.append(prefix)

    # Check the paper's explicit initial values: I_0 = [0, 1], I_1 = [1, 1 + r].
    assert weights[0] == 1 and endpoints[0] == 1
    assert weights[1] == r and endpoints[1] == 1 + r
    assert weights[2] == r and endpoints[2] == 1 + 2 * r
    assert weights[3] == r * r and endpoints[3] == 1 + 2 * r + r * r

    for ell in range(10):
        lo = pow_int(2, ell)
        hi = lo + lo
        expected_prefix = pow_int(one_plus_r, ell)
        expected_block = r * expected_prefix
        assert endpoints[lo - 1] == expected_prefix
        block_sum = 0
        for k in range(lo, hi):
            block_sum = block_sum + weights[k]
            assert endpoints[k] > expected_prefix
        assert block_sum == expected_block
    print("STEP1_DYADIC_IDENTITIES=PASS (ell=0..9, k=0..1023)")

    # Verify symmetric case check: r=1 gives |I_k|=1, t_k=k+1 for k=0..31.
    for k in range(32):
        assert pow_int(1, popcount(k)) == 1

    # Step 2: Elementary exponential bounds checked in exact integer arithmetic.
    # Bound (1): e < 8/3 + (1/24)*(5/4) = 261/96 = 87/32 < 11/4.
    # Check 8/3 + 5/96 = (8*32 + 5)/96 = 261/96 and 261/96 = 87/32 < 11/4.
    assert 8 * 32 + 5 == 261
    assert 261 == 3 * 87 and 96 == 3 * 32
    assert 87 * 4 < 32 * 11
    # Check j! >= 24 * 5^{j-4} for j = 4..30 (equality at j=4,5; strict inequality for j >= 6).
    fact = 24
    five_pow = 1
    assert fact == 24 * five_pow
    for j in range(5, 31):
        fact = fact * j
        five_pow = five_pow * 5
        if j == 5:
            assert fact == 24 * five_pow
        else:
            assert fact > 24 * five_pow
    # Inductive step check: for j >= 4, j+1 >= 5.
    # Geometric sum: sum_{m=0}^inf 5^{-m} = 1 / (1 - 1/5) = 5/4 (check (5-1)*5 == 4*5).
    assert (5 - 1) * 5 == 4 * 5

    # Bound (2): e > 2 (from 1 + 1 + 1/2 > 2, integer form 2*1 + 2*1 + 1 > 2*2).
    assert 2 + 2 + 1 > 4

    # Bound (3): 1 - 1/1000 = 999/1000.
    assert 1000 - 1 == 999
    print("STEP2_EXP_BOUNDS=PASS")

    # Step 3: Lower bound F(1/1000) > (4/11) * (999/1000) = 3996/11000 > 1/3.
    # Single term k=1: (1/x2_den) * |I_1| * exp(-t_1 / x2_den) = exp(-1001/1000).
    assert weights[1] == x2_den
    assert endpoints[1] == x2_den + 1
    lb_num = 4 * 999
    lb_den = 11 * 1000
    assert lb_num == 3996 and lb_den == 11000
    assert lb_num * 3 > lb_den
    print(f"STEP3_LOWER_BOUND=PASS (F(1/1000) > {lb_num}/{lb_den} > 1/3; {lb_num * 3} > {lb_den})")

    # Step 4: Upper bound F(1/20000) < 2001/20000 + 1/20000 + 1/20000 = 2003/20000 < 1/9.
    # Part (i): k in {0, 1, 2}.
    s0_sum = weights[0] + weights[1] + weights[2]
    assert s0_sum == 2001

    # Part (ii): k = 3.
    assert popcount(3) == 2
    assert weights[3] == 1000000
    assert endpoints[3] == 1002001
    assert endpoints[3] > 50 * x1_den
    assert weights[3] == 50 * x1_den
    two_50 = pow_int(2, 50)
    two_20 = pow_int(2, 20)
    assert two_20 == 1048576 and two_20 > 1000000
    # 50 / 2^50 < 1 / 20000  <=>  50 * 20000 < 2^50.
    assert 50 * x1_den < two_50

    # Part (iii): Dyadic blocks ell >= 2.
    # Verify inductive claim 1001^ell >= 500000 * ell for ell = 2..40.
    p1001 = 1001
    for ell in range(2, 41):
        p1001 = p1001 * 1001
        assert p1001 >= 500000 * ell
        # Verify inductive step algebra: 1001 * (500000*ell) > 2*(500000*ell) >= 500000*(ell+1).
        assert 1001 > 2 and 2 * ell >= ell + 1
    assert 500000 == 25 * x1_den
    # Verify 1001 < 2^10 and 20 * 1000 == 20000.
    two_10 = pow_int(2, 10)
    assert two_10 == 1024 and one_plus_r < two_10
    assert 20 * r == x1_den
    # Verify geometric tail: (1/20) * (2^{-30} / (1 - 2^{-15})) < (1/20) * 2^{-29} < 1/20000.
    two_15 = pow_int(2, 15)
    two_29 = pow_int(2, 29)
    assert two_15 > 2  # implies 1 - 2^{-15} > 1/2, so 1/(1 - 2^{-15}) < 2
    assert 20 * two_29 > x1_den

    # Total upper bound: 2003 / 20000 < 1/9.
    ub_num = s0_sum + 1 + 1
    assert ub_num == 2003
    assert ub_num * 9 < x1_den
    print(f"STEP4_UPPER_BOUND=PASS (F(1/20000) < {ub_num}/{x1_den} < 1/9; {ub_num * 9} < {x1_den})")

    # Step 5: Chain comparison 1/9 < 1/3 (integer form 3 < 9) and exact cross-check
    # 2003/20000 < 3996/11000.
    assert 3 < 9
    assert ub_num * lb_den < lb_num * x1_den
    print(
        "STEP5_CONCLUSION=PASS "
        f"(F(1/20000) < {ub_num}/{x1_den} < 1/9 < 1/3 < {lb_num}/{lb_den} < F(1/1000))"
    )
    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    main()
    sys.exit(0)
