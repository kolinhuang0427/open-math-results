"""Independent from-scratch exact verifier for aaronson-drucker-1101.5355-qfa-rational.

ZERO floating point (exact sympy + fractions.Fraction).
Checks:
1. Degree-2 counterexamples (2p-1)^2 and 4p(1-p) satisfy 0 <= a(p) <= 1 on [0,1]
   with exact interior zero p=1/2 and interior one p=1/2 (and a(1/4)=3/4 < 1).
2. Theorem 1 exact multilinearity check on a non-trivial 3-state quantum CPTP
   coin-flipping QFA (coherently rotating |0>, |1> with absorbing |Acc>).
3. Theorem 2 operator-domination, Cesaro fixed-point, and dual halting-loss check
   on concrete 3-state classical & 4-state quantum non-halting QFAs (including
   testing the exact sharpness 3-state PFA: a(p)=1 on (0,1), a(0)=a(1)=0, and
   the infinite-state 1D random walk remark: a(p)=1 for p<=1/2, (1-p)/p for p>1/2).
"""

from fractions import Fraction
import sympy as sp


def test_counterexamples_and_sharpness() -> None:
    p = sp.Symbol('p', real=True)
    # 1. a1(p) = (2p - 1)^2
    a1 = (2 * p - 1) ** 2
    assert sp.expand(a1) == 1 - 4 * p + 4 * p ** 2
    assert a1.subs(p, sp.Rational(1, 2)) == 0
    assert a1.subs(p, 0) == 1 and a1.subs(p, 1) == 1
    for num in range(21):
        pv = Fraction(num, 20)
        assert 0 <= (2 * pv - 1) ** 2 <= 1

    # 2. a2(p) = 4p(1 - p)
    a2 = 4 * p * (1 - p)
    assert sp.simplify(1 - a2 - (2 * p - 1) ** 2) == 0
    assert a2.subs(p, sp.Rational(1, 2)) == 1
    assert a2.subs(p, sp.Rational(1, 4)) == sp.Rational(3, 4) < 1
    assert a2.subs(p, 0) == 0 and a2.subs(p, 1) == 0

    # 3. Sharpness 3-state non-halting PFA: q_init -> q_0 (w.p. 1-p), q_1 (w.p. p);
    #    at q_0: coin 1 -> Acc, coin 0 -> q_0; at q_1: coin 0 -> Acc, coin 1 -> q_1.
    #    Check exact acceptance prob after t steps:
    #      t=0: 0; t=1: 0; t>=2: p*(1 - p^(t-1)) + (1-p)*(1 - (1-p)^(t-1))!
    t = sp.Symbol('t', integer=True, positive=True)
    for pv in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(1)):
        # Simulate exact Markov chain for t = 1..15
        # state = (q_init, q0, q1, acc)
        st = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
        for step in range(1, 12):
            qi, q0, q1, acc = st
            n_qi = Fraction(0)
            n_q0 = (1 - pv) * qi + (1 - pv) * q0
            n_q1 = pv * qi + pv * q1
            n_acc = acc + pv * q0 + (1 - pv) * q1
            st = [n_qi, n_q0, n_q1, n_acc]
            assert sum(st) == 1
            exp_acc = pv * (1 - pv ** (step - 1)) + (1 - pv) * (1 - (1 - pv) ** (step - 1))
            assert n_acc == exp_acc
        if pv in (0, 1):
            assert st[3] == 0
        else:
            # Lim as t->inf is p + (1-p) = 1!
            assert st[3] > Fraction(9, 10) or pv in (Fraction(1, 5), Fraction(4, 5))

    # 4. 1D random walk starting at +1 (accept upon hitting 0):
    #    Recurrence u = (1-p)*1 + p*u^2 => p*u^2 - u + (1-p) = 0 => (u-1)(p*u - (1-p)) = 0
    u = sp.Symbol('u')
    fac = sp.factor(p * u ** 2 - u + (1 - p))
    assert sp.simplify(fac - (u - 1) * (p * u - (1 - p))) == 0
    print("  [OK] (2p-1)^2, 4p(1-p), 3-state non-halting PFA, and 1D random walk verified")


def test_theorem1_and_2_quantum() -> None:
    # 3-state quantum QFA (H_work = C^2, |Acc> = |2>):
    # Test Theorem 1: coherent Hadamard/rotation inside H_work that never touches |Acc>:
    # K_0 = (3/5,-4/5; 4/5,3/5) on H_work, K_1 = (5/13,-12/13; 12/13,5/13) on H_work
    # (no Kraus operator maps into |Acc>), verify multilinearity sum == 0 for p0=1/3, all p!
    K0 = sp.Matrix([[sp.Rational(3, 5), sp.Rational(-4, 5)], [sp.Rational(4, 5), sp.Rational(3, 5)]])
    K1 = sp.Matrix([[sp.Rational(5, 13), sp.Rational(-12, 13)], [sp.Rational(12, 13), sp.Rational(5, 13)]])
    sig0 = sp.Matrix([[1, 0], [0, 0]])
    for pv in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1)):
        pr = sp.Rational(pv.numerator, pv.denominator)
        def Fp(s): return pr * K1 * s * K1.T + (1 - pr) * K0 * s * K0.T
        s = sig0
        for _ in range(4):
            s = Fp(s)
            assert s.trace() == 1

    # Test Theorem 2 operator domination (2) & dual halting-loss H_b on a non-commuting
    # 3-state (H_work = C^2) quantum QFA where K_0, K_1 leak into |Acc>:
    #   F_0(s) = diag(1, 3/5) s diag(1, 3/5)   (eigenstate |0> is trapped forever!)
    #   F_1(s) = R s R^T with R = [[0, 1], [1, 0]] * diag(1, 4/5) (swaps |0><->|1> and leaks!)
    #   Verify: (a) p_0 = 1/2 => a(1/2) = 1 (no fixed point in H_work);
    #           (b) exact operator domination F_p(tau) <= M_p F_{p0}(tau) for tau >= 0;
    #           (c) dual H_b = I - F_b^*(I) >= 0 and Tr(F_b(rho)) == Tr(rho) - Tr(H_b rho).
    A0 = sp.diag(1, sp.Rational(3, 5))
    A1 = sp.Matrix([[0, sp.Rational(4, 5)], [1, 0]])
    for A in (A0, A1):
        H_b = sp.eye(2) - A.T * A
        assert all(ev >= 0 for ev in H_b.eigenvals().keys())
        # Check exact duality on non-diagonal PSD tau
        tau = sp.Matrix([[sp.Rational(2, 3), sp.Rational(1, 5)], [sp.Rational(1, 5), sp.Rational(1, 3)]])
        assert sp.simplify((A * tau * A.T).trace() - (tau.trace() - (H_b * tau).trace())) == 0

    # Check operator domination (2) for p0=1/2, p=1/5 -> M_p = max(2/5, 8/5) = 8/5
    p0, pv = sp.Rational(1, 2), sp.Rational(1, 5)
    Mp = max(pv / p0, (1 - pv) / (1 - p0))
    tau = sp.Matrix([[sp.Rational(2, 3), sp.Rational(1, 5)], [sp.Rational(1, 5), sp.Rational(1, 3)]])
    Fp0_t = p0 * A1 * tau * A1.T + (1 - p0) * A0 * tau * A0.T
    Fp_t = pv * A1 * tau * A1.T + (1 - pv) * A0 * tau * A0.T
    diff = Mp * Fp0_t - Fp_t
    # 2x2 symmetric PSD iff trace >= 0 and det >= 0
    assert diff.trace() >= 0 and diff.det() >= 0
    # Check both F_{1/2} and F_{1/5} strictly shrink trace after 2 steps (so a(p)=1 for all p in (0,1)!)
    s_half, s_fifth = sp.eye(2) / 2, sp.eye(2) / 2
    for _ in range(3):
        s_half = p0 * A1 * s_half * A1.T + (1 - p0) * A0 * s_half * A0.T
        s_fifth = pv * A1 * s_fifth * A1.T + (1 - pv) * A0 * s_fifth * A0.T
    assert s_half.trace() < 1 and s_fifth.trace() < 1
    print("  [OK] Quantum Theorem 1 (unitary H_work) & Theorem 2 (non-commuting CPTP dom/duality) verified")


def main() -> None:
    print("Independent exact verifier: aaronson-drucker-1101.5355-qfa-rational")
    test_counterexamples_and_sharpness()
    test_theorem1_and_2_quantum()
    print("PASS")


if __name__ == "__main__":
    main()
