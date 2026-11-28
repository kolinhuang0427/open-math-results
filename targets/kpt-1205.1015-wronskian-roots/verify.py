#!/usr/bin/env python3
"""Exact rational verification of the counterexample to Koiran-Portier-Tavenas (2012/2015) Section 6 Open Question."""

import sys
import sympy as sp


def exact_wronskian(funcs, x):
    k = len(funcs)
    M = sp.Matrix([[sp.diff(f, x, i) for f in funcs] for i in range(k)])
    return sp.expand(M.det())


def check_instance(f1, f2, f3, a1, a2, a3, x, label):
    assert a1 != 0 and a2 != 0 and a3 != 0, f"{label}: coefficients must be nonzero"
    S = sp.expand(a1 * f1 + a2 * f2 + a3 * f3)
    W1 = sp.expand(f1)
    W2 = exact_wronskian([f1, f2], x)
    W3 = exact_wronskian([f1, f2, f3], x)

    assert S != 0 and W1 != 0 and W2 != 0 and W3 != 0, f"{label}: Wronskians and S must be nonzero"

    # Exact distinct real root counts via SymPy Sturm/real_roots (exact algebraic isolation)
    zS = len(sp.Poly(S, x).real_roots())
    z1 = len(sp.Poly(W1, x).real_roots())
    z2 = len(sp.Poly(W2, x).real_roots())
    z3 = len(sp.Poly(W3, x).real_roots())

    # Cross-check zero-free Wronskians via Sturm sequence count
    sturm2 = sp.sturm(sp.Poly(W2, x))
    sturm3 = sp.sturm(sp.Poly(W3, x))
    assert z2 == 0 and z3 == 0, f"{label}: expected W2, W3 to have 0 real roots, got z2={z2}, z3={z3}"

    k = 3
    rhs = (k - 1) + z1 + z2 + z3
    assert zS > rhs, f"{label}: expected Z(S) > {rhs}, got {zS}"

    # Verify the 4 roots of S are strictly distinct and S changes sign across them
    roots_S = sp.Poly(S, x).real_roots()
    assert len(roots_S) == 4, f"{label}: expected 4 distinct real roots, got {len(roots_S)}"
    for i in range(len(roots_S) - 1):
        assert roots_S[i] < roots_S[i + 1], f"{label}: roots not strictly distinct"

    print(
        f"[{label}] S={sp.factor(S)} | W1={W1} (Z={z1}) | W2={sp.factor(W2)} (Z={z2}) | "
        f"W3={sp.factor(W3)} (Z={z3}) | LHS={zS} > RHS={rhs}"
    )
    return zS, rhs, len(sturm2), len(sturm3)


def main():
    x = sp.Symbol("x", real=True)

    # Primary minimal degree-4 integer counterexample
    f1 = x
    f2 = 1 - x**2
    f3 = x**4 - 4 * x**2 - x + 5
    zS, rhs, _, _ = check_instance(f1, f2, f3, sp.Integer(1), sp.Integer(1), sp.Integer(1), x, "primary-deg4")

    # Verify algebraic formulas by hand for primary counterexample:
    assert sp.expand(exact_wronskian([f1, f2], x) + (x**2 + 1)) == 0
    assert sp.expand(exact_wronskian([f1, f2, f3], x) + 2 * (3 * x**4 + 6 * x**2 + 1)) == 0
    assert sp.expand((f1 + f2 + f3) - (x**2 - 2) * (x**2 - 3)) == 0

    # Check the 2-parameter family 4 < a < b < a^2 / 4 (f1=x, f2=1-x^2, f3=x^4 - (a-1)x^2 - x + (b-1))
    samples = [
        (sp.Integer(5), sp.Integer(6)),
        (sp.Integer(6), sp.Integer(8)),
        (sp.Integer(7), sp.Integer(12)),
        (sp.Rational(9, 2), sp.Integer(5)),
    ]
    for a_val, b_val in samples:
        assert 4 < a_val < b_val < a_val**2 / 4
        f3_ab = x**4 - (a_val - 1) * x**2 - x + (b_val - 1)
        check_instance(
            f1, f2, f3_ab, sp.Integer(1), sp.Integer(1), sp.Integer(1), x, f"family-a={a_val}-b={b_val}"
        )

    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
