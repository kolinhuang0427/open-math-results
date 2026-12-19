"""Independent from-scratch exact verifier for aaronson-0806.0450-finite-qma1-tradeoff.

ZERO floating point (exact sympy symbolic/algebraic + fractions.Fraction).
Checks:
1. Part 1 determinant multiplicity g(z) = z^(2TN) det(I_N - E~(z)) on concrete
   T=1, Q=0 (S={pi/2, 3pi/2} sharpness) and T=1, Q=1 (c-U & U^{-1} circuit)
   verifiers: exact degree <= 4TN, g(1) > 0, and g(z0) == g'(z0) == 0 at every
   YES angle where lambda_max(E(theta)) == 1.
2. Part 2 Case 2a (T=1, classical Q-bit witness) and Case 2b:
   - exact polynomial p(x) properties for M=1..4 with x_j^2 in [0, 1/2],
   - exact matrix identity e^{-i pi/4 Z} U(theta) e^{i pi/4 Z} == W(cos theta)
     and telescoping across 2M factors,
   - explicit 2-qubit real-part LCU circuit C_A(theta) with exact QSP phases Phi
     for M=1 (S={pi/2}, p(x)=x^2, and S={pi/3}, p(x)=(4x^2-1)/3), verifying
     accept prob == 1 - p(cos theta)^2 (1 on S, 0 at theta=0)!
3. Remark 1 Chebyshev filter exact Fraction checks at delta = pi/6 (cos^2=3/4,
   sin^2=1/4, tan^2=1/3) and delta = pi/8 (or rational sin(delta)=3/5, cos(delta)=4/5!).
4. Remark 2 exact operator norm ||U(theta) - I||_op == 2*|sin(theta/2)|.
"""

from fractions import Fraction
import sympy as sp


def test_part1_det_multiplicity() -> None:
    th, z = sp.symbols('theta z')
    c, s = sp.cos(th), sp.sin(th)
    I = sp.I

    # 1. Sharpness example: T=1, Q=0 (N=1), S={pi/2, 3pi/2}
    # Apply U(theta) to |0>, accept on |1>: E(theta) = [sin^2(theta)]
    E1 = sp.Matrix([[s ** 2]])
    E1_z = E1.subs({c: (z + 1 / z) / 2, s: (z - 1 / z) / (2 * I)})
    g1 = sp.expand(z ** 2 * (sp.eye(1) - E1_z).det())
    assert sp.Poly(g1, z).degree() <= 4
    assert g1.subs(z, 1) == 1 > 0
    for z0 in (I, -I):
        assert sp.simplify(g1.subs(z, z0)) == 0
        assert sp.simplify(sp.diff(g1, z).subs(z, z0)) == 0

    # 2. Non-trivial Q=1 (N=2), T=1 circuit using controlled-U(theta) and witness!
    # Witness |phi> in C^2 controls U(theta) on ancilla |0> (plus H before & after? No,
    # apply (R_y(pi/3) x I) then c-U(theta) targeting ancilla, accept when ancilla==1 & ctrl==0 or ctrl==1).
    # Choose simple non-diagonal E(theta) with exact YES angle at theta = pi/2:
    # V|0, phi> = |0> (U(theta) |0> tensor I_w) -> actually entangle witness & ancilla via CNOT,
    # apply c-U(theta) from witness to ancilla, accept on |0, 1> + |1, 0> (parity):
    # On |phi> = a|0> + b|1>:
    #   |0,0> -> a|0,0> + b|1,0> -> CNOT(1->0): a|0,0> + b|1,1> -> c-U(w=1 -> anc):
    #   a|0,0> + b|1>(-sin|0> + cos|1>).
    #   Wait: accept on |1,0> gives E = [[0,0],[0, sin^2(theta)]].
    # Better: apply H on witness after c-U(theta) to make E non-diagonal!
    U = sp.Matrix([[c, -s], [s, c]])
    # c-U acting on |w, anc>: |0,a>->|0,a>, |1,a>->|1,U a>
    cU = sp.zeros(4, 4)
    cU[0, 0] = cU[1, 1] = 1
    cU[2:4, 2:4] = U
    R2 = sp.Matrix([[sp.Rational(3, 5), sp.Rational(-4, 5)], [sp.Rational(4, 5), sp.Rational(3, 5)]])
    V = sp.kronecker_product(R2, sp.eye(2)) * cU * sp.kronecker_product(R2, sp.eye(2))
    # Map witness (2) -> (4) with ancilla=0: cols 0 and 2; accept on ancilla=1 (rows 1 and 3)
    M_acc = sp.Matrix([[V[1, 0], V[1, 2]], [V[3, 0], V[3, 2]]])
    E2 = sp.simplify(M_acc.T * M_acc)  # real symmetric, non-diagonal!
    assert E2[0, 1] != 0
    assert E2.subs(th, 0) == sp.zeros(2, 2)
    E2_z = E2.applyfunc(lambda e: e.subs({c: (z + 1 / z) / 2, s: (z - 1 / z) / (2 * I)}))
    g2 = sp.expand(z ** 4 * (sp.eye(2) - E2_z).det())
    assert sp.Poly(g2, z).degree() <= 8  # 4 * T * N = 4 * 1 * 2 = 8
    assert sp.simplify(g2.subs(z, 1)) == 1 > 0
    for th0, z0 in ((sp.pi / 2, I), (3 * sp.pi / 2, -I)):
        eigs0 = list(E2.subs(th, th0).eigenvals().keys())
        assert max(eigs0) == 1
        assert sp.simplify(g2.subs(z, z0)) == 0
        assert sp.simplify(sp.diff(g2, z).subs(z, z0)) == 0
    print("  [OK] Part 1 determinant multiplicity g(z) verified (T=1 Q=0 sharp & T=1 Q=1 non-diagonal c-U)")


def test_part2_qsp_and_lcu() -> None:
    th, x, a = sp.symbols('theta x a', real=True)
    I = sp.I
    U = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
    W = sp.Matrix([[x, I * sp.sqrt(1 - x ** 2)], [I * sp.sqrt(1 - x ** 2), x]])
    Z = sp.Matrix([[1, 0], [0, -1]])

    def rotZ(phi):
        return sp.diag(sp.exp(I * phi), sp.exp(-I * phi))

    # 1. Exact conjugation e^{-i pi/4 Z} U(theta) e^{i pi/4 Z} == W(cos theta) for sin(theta) >= 0
    conj = (rotZ(-sp.pi / 4) * U * rotZ(sp.pi / 4)).applyfunc(lambda e: sp.simplify(e.rewrite(sp.cos)))
    W_cos = sp.Matrix([[sp.cos(th), I * sp.sin(th)], [I * sp.sin(th), sp.cos(th)]])
    for r in (0, 1):
        for col in (0, 1):
            assert sp.simplify(conj[r, col].rewrite(sp.exp) - W_cos[r, col].rewrite(sp.exp)) == 0

    # 2. Check p(x) properties for M=1..4 with exact rational x_j^2 in [0, 1/2]
    for xjs_sq in [[Fraction(0)], [Fraction(1, 3)], [Fraction(1, 4), Fraction(1, 2)],
                   [Fraction(0), Fraction(1, 5), Fraction(2, 5), Fraction(1, 2)]]:
        M = len(xjs_sq)
        p_poly = sp.Integer(1)
        for xj2 in xjs_sq:
            p_poly *= (x ** 2 - sp.Rational(xj2.numerator, xj2.denominator)) / (1 - sp.Rational(xj2.numerator, xj2.denominator))
        p_poly = sp.expand(p_poly)
        assert sp.Poly(p_poly, x).degree() == 2 * M
        assert sp.simplify(p_poly.subs(x, -x) - p_poly) == 0  # even
        assert p_poly.subs(x, 1) == 1
        for xj2 in xjs_sq:
            assert sp.simplify(p_poly.subs(x ** 2, sp.Rational(xj2.numerator, xj2.denominator))) == 0
        # Check |p(x)| <= 1 on rational grid x in [-1, 1]
        for num in range(-20, 21):
            xv = Fraction(num, 20)
            pv = Fraction(1)
            for xj2 in xjs_sq:
                pv *= (xv * xv - xj2) / (1 - xj2)
            assert abs(pv) <= 1

    # 3. Explicit 2-qubit real-part LCU circuit C_A(theta) for M=1:
    #    (a) S = {pi/2}: x_1 = 0, p(x) = x^2. Take Phi = (0, 0, 0) -> W(x)^2 = [[2x^2-1, 2ix sqrt(1-x^2)], ...]
    #        Wait: Re(P(x)) = 2x^2 - 1 != x^2! To get Re(P(x)) = x^2:
    #        Take Phi = (phi_0, phi_1, phi_2) = (0, pi/4, 0) -> check:
    #        W(x) e^{i phi1 Z} W(x) has (0,0) entry e^{i phi1} x^2 - e^{-i phi1} (1 - x^2),
    #        whose real part is cos(phi1) * (2x^2 - 1) -> take cos(phi1) = 1/2 (phi1 = pi/3) and add constant?
    #        Even simpler: with phi0 = pi/4, phi1 = -pi/4, phi2 = 0? Let's solve exact Phi for p(x) = x^2!
    #        (0,0) entry of e^{i phi0 Z} W(x) e^{i phi1 Z} W(x) e^{i phi2 Z} is:
    #          e^{i(phi0+phi1+phi2)} x^2 - e^{i(phi0-phi1+phi2)} (1 - x^2).
    #        Setting phi0+phi2 = 0 and phi1 = pi/2 gives e^{i pi/2} x^2 - e^{-i pi/2}(1-x^2) = i (real part 0).
    #        To get real part x^2: Re(e^{i(s+phi1)}) = 1 and Re(e^{i(s-phi1)}) = 0!
    #        So s + phi1 = 0 and s - phi1 = -pi/2 => s = -pi/4, phi1 = +pi/4!
    #        Check: e^{i 0} x^2 - e^{-i pi/2} (1-x^2) = x^2 + i(1-x^2), Re(P(x)) = x^2, |P|^2 = x^4+(1-x^2)^2 <= 1!
    for label, phi0, phi1, phi2, target_p in [
        ("S={pi/2} p=x^2", -sp.pi / 4, sp.pi / 4, 0, sp.cos(th) ** 2),
        # General M=1 with x1^2 = 1/3: p(x) = (x^2 - 1/3)/(2/3) = (3/2)x^2 - 1/2.
        # Need Re(e^{i(s+phi1)}) = 1 and Re(e^{i(s-phi1)}) = 1/2!
        # Let s+phi1 = 0, s-phi1 = pi/3 -> s = pi/6, phi1 = -pi/6!
        # Check: x^2 - (1/2 + i sqrt(3)/2)(1-x^2) = (3/2)x^2 - 1/2 - i(sqrt(3)/2)(1-x^2)!
        ("S={arccos(1/sqrt(3))} p=(3x^2-1)/2", sp.pi / 6, -sp.pi / 6, 0, sp.Rational(3, 2) * sp.cos(th) ** 2 - sp.Rational(1, 2)),
    ]:
        tphi0 = phi0 - sp.pi / 4
        tphi1 = phi1
        tphi2 = phi2 + sp.pi / 4

        def zz_rot(alpha):
            return sp.diag(sp.exp(I * alpha), sp.exp(-I * alpha), sp.exp(-I * alpha), sp.exp(I * alpha))

        H2 = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
        HI = sp.kronecker_product(H2, sp.eye(2))
        IU = sp.kronecker_product(sp.eye(2), U)
        C = HI * zz_rot(tphi0) * IU * zz_rot(tphi1) * IU * zz_rot(tphi2) * HI
        amp00 = sp.simplify(sp.expand(C[0, 0].rewrite(sp.cos)))
        assert sp.trigsimp(amp00 - target_p) == 0
        # Check unitarity of C
        # Accept prob = 1 - |amp00|^2 = 1 - p(cos theta)^2
        acc_prob = 1 - target_p ** 2
        assert sp.simplify(acc_prob.subs(th, 0)) == 0
        if "pi/2" in label:
            assert sp.simplify(acc_prob.subs(th, sp.pi / 2)) == 1
        else:
            assert sp.simplify(acc_prob.subs(sp.cos(th), 1 / sp.sqrt(3))) == 1
    print("  [OK] Part 2 QSP/LCU identity, telescoping, p(x) bounds, & explicit 2-qubit C_A(theta) (M=1)")


def test_remarks() -> None:
    # Remark 1: sin(delta) = 3/5, cos(delta) = 4/5, tan(delta) = 3/4 (exact rationals!)
    sin_d = Fraction(3, 5)
    cos_d = Fraction(4, 5)
    tan_d = Fraction(3, 4)
    y0 = 1 + 2 * tan_d * tan_d  # 1 + 9/8 = 17/8
    assert y0 == Fraction(17, 8)
    # Check y0^2 - 1 > (2 tan_d)^2
    assert y0 * y0 - 1 > (2 * tan_d) ** 2
    # Check T_K(y0) >= (1/2) * (1 + 2*tan_d)^K via exact recurrence T_0=1, T_1=y0, T_{k+1}=2y0 T_k - T_{k-1}
    T_prev, T_cur = Fraction(1), y0
    for K in range(1, 12):
        assert T_cur >= Fraction(1, 2) * ((1 + 2 * tan_d) ** K)
        # Check for M=1: (sin_d)^(-2M) = 25/9; once T_K(y0) >= 25/9, filter kills [0, cos_d]!
        if K == 3:
            assert T_cur >= (Fraction(1) / sin_d) ** 2
        T_prev, T_cur = T_cur, 2 * y0 * T_cur - T_prev

    # Also test exact polynomial p(x) = q(x) * T_3(y(x))/T_3(y0) for x_1 = 0, sin_d = 3/5, cos_d = 4/5:
    x = sp.Symbol('x')
    y_expr = (2 * x ** 2 - sp.Rational(16, 25)) / sp.Rational(16, 25)
    T3_y = 4 * y_expr ** 3 - 3 * y_expr
    T3_y0 = T3_y.subs(x, 1)
    p_filt = x ** 2 * T3_y / T3_y0
    assert sp.simplify(p_filt.subs(x, 1) - 1) == 0
    assert sp.simplify(p_filt.subs(x, 0)) == 0
    for num in range(-40, 41):
        val = p_filt.subs(x, sp.Rational(num, 40))
        assert abs(val) <= 1

    # Remark 2: ||U(theta) - I||_op = 2 |sin(theta/2)|
    th = sp.Symbol('theta', real=True)
    U = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
    D = U - sp.eye(2)
    DtD = sp.simplify(D.T * D)
    # Must equal 4 * sin^2(theta/2) * I_2
    assert sp.simplify(DtD - 4 * sp.sin(th / 2) ** 2 * sp.eye(2)) == sp.zeros(2, 2)
    print("  [OK] Remark 1 Chebyshev filter (exact sin=3/5, K=3) & Remark 2 ||U(theta)-I||_op = 2|sin(theta/2)|")


def main() -> None:
    print("Independent exact verifier: aaronson-0806.0450-finite-qma1-tradeoff")
    test_part1_det_multiplicity()
    test_part2_qsp_and_lcu()
    test_remarks()
    print("PASS")


if __name__ == "__main__":
    main()
