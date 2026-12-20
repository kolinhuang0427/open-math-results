"""Exact pure-stdlib verifier for targets/garcia-armas-0912.0684-catalan-hankel-inv.

Checks:
  1. AST self-audit (no float, complex, ast.Div, ast.Pow, or pow()).
  2. Theorem 1: exact H_2^{(2)} for a_m = 1/C_m, determinant -3/700, inverse
     [[-50/3, 140/3], [140/3, -350/3]], matrix product equals I_2, and all
     four entries are non-integers with exact v_3 = -1.
  3. Theorem 2: closed-form inverse (1) matches exact rational inversion of
     H_2^{(k)} for all k = 0..500, satisfies H_2^{(k)} * inv = I_2, and
     non-integrality iff k + 1 has all base-3 digits in {0, 1} with units
     digit 0 (in which case all four entries have exact v_3 = -1).
  4. Exact infinite-family check for k = 3^r - 1 (r = 1..6) and mixed subsets
     S = {1, 2}, {1, 3}, {2, 3}, {1, 2, 3}.
  5. Remark check: reciprocal even central binomial H_2^{(k)}(b) closed form
     and integrality for all k = 0..200.
"""

import ast
import math
import sys
from fractions import Fraction


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Disallowed constant {node.value!r} at line {node.lineno}")
        if isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError(f"Disallowed operator {type(node).__name__} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex"):
            raise AssertionError(f"Disallowed call {node.func.id} at line {node.lineno}")


def exact_div(a, b):
    q, r = divmod(a, b)
    assert r == 0, f"Inexact division: {a} / {b}"
    return q


def catalan(m):
    return exact_div(math.comb(2 * m, m), m + 1)


def v3_rational(x):
    assert x != 0
    num = abs(x.numerator)
    den = abs(x.denominator)
    v = 0
    while num % 3 == 0:
        num = exact_div(num, 3)
        v += 1
    while den % 3 == 0:
        den = exact_div(den, 3)
        v -= 1
    return v


def base3_digits(n):
    assert n > 0
    digs = []
    while n > 0:
        n, r = divmod(n, 3)
        digs.append(r)
    return digs


def mat2_mul(A, B):
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def mat2_inv(M):
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    assert det != 0
    inv_det = Fraction(det.denominator, det.numerator)
    return det, [
        [M[1][1] * inv_det, -M[0][1] * inv_det],
        [-M[1][0] * inv_det, M[0][0] * inv_det],
    ]


def test_theorem_1():
    assert catalan(2) == 2
    assert catalan(3) == 5
    assert catalan(4) == 14
    H = [
        [Fraction(1, catalan(2)), Fraction(1, catalan(3))],
        [Fraction(1, catalan(3)), Fraction(1, catalan(4))],
    ]
    det, inv = mat2_inv(H)
    assert det == Fraction(-3, 700), f"det={det}"
    expected = [
        [Fraction(-50, 3), Fraction(140, 3)],
        [Fraction(140, 3), Fraction(-350, 3)],
    ]
    assert inv == expected, f"inv={inv}"
    assert mat2_mul(H, inv) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    assert mat2_mul(inv, H) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    for r in range(2):
        for c in range(2):
            assert inv[r][c].denominator == 3
            assert v3_rational(inv[r][c]) == -1
    print("SUITE 1 PASSED: Theorem 1 minimal CE (n=2, k=2) exact.")


def test_theorem_2():
    fail_ks = []
    for k in range(501):
        ck = catalan(k)
        ck1 = catalan(k + 1)
        # Verify recurrence (2): (k+2)*C_{k+1} = 2*(2k+1)*C_k
        assert (k + 2) * ck1 == 2 * (2 * k + 1) * ck
        # Verify matrix H_2^{(k)} and exact inverse (1)
        H = [
            [Fraction(1, ck), Fraction(1, ck1)],
            [Fraction(1, ck1), Fraction(1, catalan(k + 2))],
        ]
        det, inv = mat2_inv(H)
        expected_det = Fraction(-3 * (k + 2), 4 * (2 * k + 1) * (2 * k + 1) * (2 * k + 3) * ck * ck)
        assert det == expected_det, f"det mismatch at k={k}"
        formula_inv = [
            [Fraction(-ck * (k + 3) * (2 * k + 1), 3), Fraction(2 * ck * (2 * k + 1) * (2 * k + 3), 3)],
            [Fraction(2 * ck * (2 * k + 1) * (2 * k + 3), 3), Fraction(-2 * ck1 * (2 * k + 1) * (2 * k + 3), 3)],
        ]
        assert inv == formula_inv, f"formula mismatch at k={k}"
        assert mat2_mul(H, inv) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]

        # Check equivalence of (1), (2), (3), and Kummer carry count
        not_int = any(inv[r][c].denominator != 1 for r in range(2) for c in range(2))
        all_v3_neg1 = all(v3_rational(inv[r][c]) == -1 for r in range(2) for c in range(2))
        digs = base3_digits(k + 1)
        cond3 = (digs[0] == 0) and all(d in (0, 1) for d in digs)
        assert not_int == cond3, f"cond mismatch at k={k}: {not_int} vs {cond3}"
        if not_int:
            assert all_v3_neg1, f"expected all v3=-1 at k={k}: {inv}"
            fail_ks.append(k)
        else:
            assert all(inv[r][c].denominator == 1 for r in range(2) for c in range(2))

        # Verify v3(C_k) == carries(k+k in base 3) - v3(k+1)
        x = k
        carry = 0
        carries = 0
        while x > 0 or carry > 0:
            x, d = divmod(x, 3)
            s = 2 * d + carry
            carry = 1 if s >= 3 else 0
            carries += carry
        v3_kp1 = 0
        y = k + 1
        while y % 3 == 0:
            y = exact_div(y, 3)
            v3_kp1 += 1
        assert carries - v3_kp1 == v3_rational(Fraction(ck)), f"Kummer mismatch at k={k}"

    assert fail_ks[:15] == [2, 8, 11, 26, 29, 35, 38, 80, 83, 89, 92, 107, 110, 116, 119]
    print(f"SUITE 2 PASSED: Theorem 2 verified for all k=0..500 ({len(fail_ks)} failures).")


def test_infinite_family_samples():
    subsets = [
        (1,), (2,), (3,), (4,), (5,), (6,),
        (1, 2), (1, 3), (2, 3), (1, 2, 3),
    ]
    for S in subsets:
        kp1 = 0
        for e in S:
            t = 1
            for _ in range(e):
                t *= 3
            kp1 += t
        k = kp1 - 1
        ck = catalan(k)
        ck1 = catalan(k + 1)
        H = [
            [Fraction(1, ck), Fraction(1, ck1)],
            [Fraction(1, ck1), Fraction(1, catalan(k + 2))],
        ]
        _, inv = mat2_inv(H)
        assert mat2_mul(H, inv) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        for r in range(2):
            for c in range(2):
                assert v3_rational(inv[r][c]) == -1, f"S={S}, k={k}, inv={inv}"
    print(f"SUITE 3 PASSED: {len(subsets)} subsets incl. k=3^r-1 (r=1..6) all have v_3=-1 on all 4 entries.")


def test_remark_central_binomial():
    for k in range(201):
        b0 = Fraction(1, math.comb(2 * k, k))
        b1 = Fraction(1, math.comb(2 * k + 2, k + 1))
        b2 = Fraction(1, math.comb(2 * k + 4, k + 2))
        H = [[b0, b1], [b1, b2]]
        det, inv = mat2_inv(H)
        expected_det = Fraction(-(k + 1), 4 * (2 * k + 1) * (2 * k + 1) * (2 * k + 3)) * b0 * b0
        assert det == expected_det
        ck = catalan(k)
        cbk = math.comb(2 * k, k)
        formula_inv = [
            [Fraction(-cbk * (k + 2) * (2 * k + 1)), Fraction(2 * cbk * (2 * k + 1) * (2 * k + 3))],
            [Fraction(2 * cbk * (2 * k + 1) * (2 * k + 3)), Fraction(-4 * ck * (2 * k + 1) * (2 * k + 1) * (2 * k + 3))],
        ]
        assert inv == formula_inv, f"binom mismatch at k={k}"
        assert mat2_mul(H, inv) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    print("SUITE 4 PASSED: Remark central-binomial H_2^{(k)} integral for all k=0..200.")


def main():
    ast_self_audit(__file__)
    print("AST SELF-AUDIT PASSED: zero float/complex/Div/Pow/pow.")
    test_theorem_1()
    test_theorem_2()
    test_infinite_family_samples()
    test_remark_central_binomial()
    print("ALL 4 SUITES PASSED.")


if __name__ == "__main__":
    main()
    sys.exit(0)
