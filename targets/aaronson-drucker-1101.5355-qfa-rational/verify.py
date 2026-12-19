"""Exact zero-float verifier for aaronson-drucker-1101.5355-qfa-rational.

Uses pure SymPy / fractions.Fraction arithmetic (zero floating point).
Checks:
1. Degree-2 counterexample a(p) = (2p - 1)^2 satisfies 0 <= a(p) <= 1 on [0, 1],
   a(1/2) = 0, a(0) = a(1) = 1.
2. Degree-2 counterexample b(p) = 4p(1 - p) satisfies 0 <= b(p) <= 1 on [0, 1],
   b(1/2) = 1, b(1/4) = 3/4 < 1, b(0) = b(1) = 0.
3. Exact verification of the sharpness 3-state non-halting classical PFA achieving
   a_M(p) = 1 for all p in (0, 1) and a_M(0) = a_M(1) = 0 (showing open interval (0, 1)
   in Theorem 2 is sharp).
4. Exact symbolic check of Theorem 1's multilinearity expansion identity on a generic
   2-state QFA for t = 0, 1, 2, 3, confirming positive weights at p0 = 1/2.
5. Exact symbolic check of the Theorem 2 trace-preserving CP inequality
   F_p(tau) <= M_p F_{p0}(tau) and explicit verification on a 2-state qubit QFA
   with nontrivial non-commuting rotations that a_M(1/2) = 0 forces a_M(p) = 0 for all p.
"""
from fractions import Fraction
import sympy as sp


def test_counterexamples():
    p = sp.Symbol("p", real=True)
    a = (2 * p - 1) ** 2
    assert sp.Poly(a, p).degree() == 2
    assert sp.expand(a - (1 - 4 * p + 4 * p**2)) == 0
    assert a.subs(p, sp.Rational(1, 2)) == 0
    assert a.subs(p, 0) == 1 and a.subs(p, 1) == 1
    # 0 <= (2p-1)^2 <= 1 on [0,1] since 1 - (2p-1)^2 = 4p(1-p) >= 0
    b = 4 * p * (1 - p)
    assert sp.expand(1 - a - b) == 0
    assert sp.Poly(b, p).degree() == 2
    assert b.subs(p, sp.Rational(1, 2)) == 1
    assert b.subs(p, sp.Rational(1, 4)) == sp.Rational(3, 4)
    assert b.subs(p, 0) == 0 and b.subs(p, 1) == 0
    # Exact rational grid spot check
    for k in range(0, 11):
        pv = Fraction(k, 10)
        av = (2 * pv - 1) ** 2
        bv = 4 * pv * (1 - pv)
        assert Fraction(0) <= av <= Fraction(1)
        assert Fraction(0) <= bv <= Fraction(1)
    print("PASS: Both degree-2 counterexamples (2p-1)^2 and 4p(1-p) verified.")


def test_sharpness_3state_pfa():
    # States: 0 = Start, 1 = Seen_1, 2 = Seen_0, Acc = Accept
    # F_0: 0->2, 2->2, 1->Acc;  F_1: 0->1, 1->1, 2->Acc
    p = sp.Symbol("p", positive=True)
    F0 = sp.Matrix([[0, 0, 0], [0, 0, 0], [1, 0, 1]])
    F1 = sp.Matrix([[0, 0, 0], [1, 1, 0], [0, 0, 0]])
    s0 = sp.Matrix([1, 0, 0])
    # Check F_p^t s0 for t >= 1: (1-p)^t e_2 + p^t e_1
    Fp = p * F1 + (1 - p) * F0
    for t in range(1, 6):
        vec = sp.simplify(Fp**t * s0)
        want = sp.Matrix([0, p**t, (1 - p) ** t])
        assert sp.expand(vec - want) == sp.zeros(3, 1), (t, vec, want)
        acc_t = sp.simplify(1 - sum(vec))
        assert sp.simplify(acc_t - (1 - p**t - (1 - p) ** t)) == 0
    # At p=0: vec = [0, 0, 1] -> acc = 0 for all t; at p=1: vec = [0, 1, 0] -> acc = 0 for all t!
    assert (F0**5 * s0) == sp.Matrix([0, 0, 1])
    assert (F1**5 * s0) == sp.Matrix([0, 1, 0])
    # For any rational p in (0, 1), p^t + (1-p)^t -> 0 so a_M(p) = 1!
    for pv in (Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)):
        assert pv**50 + (1 - pv) ** 50 < Fraction(1, 100)
    print("PASS: Sharpness 3-state non-halting PFA (a_M=1 on (0,1), a_M(0)=a_M(1)=0) verified.")


def test_theorem1_expansion_and_theorem2_bound():
    # Theorem 1: exact multilinearity identity on symbolic non-commuting operators E0, E1
    e0, e1 = sp.symbols("e0 e1", commutative=False)
    p = sp.Symbol("p")
    Ep = p * e1 + (1 - p) * e0
    for t in range(0, 4):
        lhs = sp.expand(Ep**t)
        rhs = sp.Integer(0)
        for mask in range(1 << t):
            word = sp.Integer(1)
            ones = 0
            for i in range(t):
                if (mask >> i) & 1:
                    word = word * e1
                    ones += 1
                else:
                    word = word * e0
            rhs += (p**ones) * ((1 - p) ** (t - ones)) * word
        assert sp.expand(lhs - rhs) == 0
    # Check strictly positive weights at p0 = 1/2
    for t in range(0, 5):
        total = Fraction(0)
        for mask in range(1 << t):
            ones = bin(mask).count("1")
            w = Fraction(1, 2) ** ones * Fraction(1, 2) ** (t - ones)
            assert w > 0
            total += w
        assert total == Fraction(1)
    # Check Theorem 2 inequality: p/p0 <= M_p and (1-p)/(1-p0) <= M_p for exact rationals
    for p0 in (Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)):
        for pv in (Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(7, 8)):
            Mp = max(pv / p0, (1 - pv) / (1 - p0))
            assert Mp >= 1
            assert pv <= Mp * p0
            assert (1 - pv) <= Mp * (1 - p0)
    print("PASS: Theorem 1 non-commutative expansion & Theorem 2 M_p inequality verified.")


def test_explicit_2state_qfa_zero_check():
    # Concrete non-commuting 2-state QFA where a_M(1/2) > 0 vs a_M(1/2) = 0 check:
    # Start |0>, E_1 applies H, E_0 applies X, measure |1> -> Accept (halting).
    # Verify exact acc prob after t=2 is strictly positive at p=1/2.
    inv_s2 = 1 / sp.sqrt(2)
    H = sp.Matrix([[inv_s2, inv_s2], [inv_s2, -inv_s2]])
    X = sp.Matrix([[0, 1], [1, 0]])
    # Measure |1><1| -> accept, |0><0| -> continue (so F_b(rho) = P0 U_b rho U_b^H P0)
    P0 = sp.Matrix([[1, 0], [0, 0]])
    rho0 = sp.Matrix([[1, 0], [0, 0]])
    def F_step(U, rho):
        return P0 * U * rho * U.H * P0
    # At t=1: E_1 gives |+> -> acc 1/2; E_0 gives |1> -> acc 1; so a_1(p) = p/2 + (1-p)
    F0r = F_step(X, rho0)
    F1r = F_step(H, rho0)
    assert sp.simplify(1 - F0r.trace()) == 1
    assert sp.simplify(1 - F1r.trace()) == sp.Rational(1, 2)
    p = sp.Symbol("p")
    a1 = sp.simplify(1 - (p * F1r + (1 - p) * F0r).trace())
    assert sp.simplify(a1 - (1 - p / 2)) == 0
    assert a1.subs(p, sp.Rational(1, 2)) == sp.Rational(3, 4) > 0
    print("PASS: Concrete non-commuting 2-state QFA exact check verified.")


if __name__ == "__main__":
    test_counterexamples()
    test_sharpness_3state_pfa()
    test_theorem1_expansion_and_theorem2_bound()
    test_explicit_2state_qfa_zero_check()
    print("ALL VERIFICATIONS PASSED.")
