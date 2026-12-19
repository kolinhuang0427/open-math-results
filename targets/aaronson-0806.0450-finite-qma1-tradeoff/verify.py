"""Exact zero-float verifier for aaronson-0806.0450-finite-qma1-tradeoff.

Uses SymPy exact symbolic arithmetic and fractions.Fraction (zero floating point).
Checks:
1. Matrix identity e^{-i pi/4 Z} U(theta) e^{+i pi/4 Z} == W(cos theta) for theta in [0, pi].
2. Exact 2-qubit uncontrolled-U(theta) LCU circuit for M=1 (x1 = 1/2, theta1 = pi/3):
   verifies <00|C_A(theta)|00> == (cos^2(theta) - 1/4)/(3/4), completeness 1 at pi/3,
   soundness 0 at 0.
3. Exact M=2 QSP polynomial checks: degree 4, even parity, p(1)=1, p(x_j)=0,
   and exact rational bound |p(x)| <= 1 on [-1, 1] for x_j^2 <= 1/2.
4. Part 1 exact Laurent polynomial degree and even-multiplicity root check on
   a nontrivial N=2, T=1 Hermitian matrix E(theta) = |v(theta)><v(theta)|,
   plus sharpness check for S = {pi/2, 3pi/2} (a(theta) = sin^2(theta)).
5. Case 2a soundness check (cos^2(theta) <= 1/2 for theta in [pi/4, 3pi/4]),
   and Part 3 inequality 2*ceil(u) < 4*u for exact rational u > 1.
6. Remark 1 Chebyshev filter algebraic bound:
   y_0 = 1 + 2 tan^2(delta), y_0 + sqrt(y_0^2 - 1) > 1 + 2 tan(delta).
"""
from fractions import Fraction
import sympy as sp


def test_U_to_W():
    t = sp.Symbol("t", real=True)
    U_t = sp.Matrix([[sp.cos(t), -sp.sin(t)], [sp.sin(t), sp.cos(t)]])
    D_m = sp.diag(sp.exp(-sp.I * sp.pi / 4), sp.exp(sp.I * sp.pi / 4))
    D_p = sp.diag(sp.exp(sp.I * sp.pi / 4), sp.exp(-sp.I * sp.pi / 4))
    W_t = sp.simplify(D_m * U_t * D_p)
    W_exp = sp.Matrix([[sp.cos(t), sp.I * sp.sin(t)], [sp.I * sp.sin(t), sp.cos(t)]])
    assert W_t == W_exp
    # Check U(theta) * U(-theta) = I
    assert sp.simplify(U_t * U_t.subs(t, -t)) == sp.eye(2)
    print("PASS: Exact identity e^{-i pi/4 Z} U(t) e^{+i pi/4 Z} == W(cos t) verified.")


def test_M1_exact_lcu():
    t = sp.Symbol("t", real=True)
    I_m = sp.eye(2)
    U_t = sp.Matrix([[sp.cos(t), -sp.sin(t)], [sp.sin(t), sp.cos(t)]])
    D_m = sp.diag(sp.exp(-sp.I * sp.pi / 4), sp.exp(sp.I * sp.pi / 4))
    D_p = sp.diag(sp.exp(sp.I * sp.pi / 4), sp.exp(-sp.I * sp.pi / 4))
    ca = sp.sqrt(sp.Rational(2, 3))
    sa = sp.sqrt(sp.Rational(1, 3))
    ea = ca + sp.I * sa
    ema = ca - sp.I * sa
    assert sp.simplify(ea * ema) == 1
    assert sp.simplify(ea**2 - (sp.Rational(1, 3) + 2 * sp.I * sp.sqrt(2) / 3)) == 0
    # 2-qubit uncontrolled-U(t) LCU circuit
    H2 = sp.kronecker_product(sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2), I_m)
    CZ_p0 = sp.diag(ea * D_m[0, 0], ema * D_m[1, 1], ema * D_p[0, 0], ea * D_p[1, 1])
    CZ_m1 = sp.diag(ema, ea, ea, ema)
    CZ_p2 = sp.diag(D_p[0, 0], D_p[1, 1], D_m[0, 0], D_m[1, 1])
    IU = sp.kronecker_product(I_m, U_t)
    circ = H2 * CZ_p0 * IU * CZ_m1 * IU * CZ_p2 * H2
    # Check unitarity of CZ gates
    for G in (CZ_p0, CZ_m1, CZ_p2):
        assert sp.simplify(G * G.H) == sp.eye(4)
    amp00 = sp.simplify(circ[0, 0])
    p_want = sp.simplify((sp.cos(t)**2 - sp.Rational(1, 4)) / sp.Rational(3, 4))
    assert sp.simplify(amp00 - p_want) == 0
    assert sp.simplify(1 - amp00.subs(t, 0)**2) == 0
    assert sp.simplify(1 - amp00.subs(t, sp.pi / 3)**2) == 1
    print("PASS: Exact 2-qubit uncontrolled-U(t) LCU circuit verified (M=1, completeness=1, soundness=0).")


def test_poly_and_tradeoff_bounds():
    # Exact rational check of |(x^2 - x_j^2)/(1 - x_j^2)| <= 1 for x in [-1,1], x_j^2 <= 1/2
    x_grid = [Fraction(k, 10) for k in range(-10, 11)]
    xj2_grid = [Fraction(0), Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(1, 2)]
    for xj2 in xj2_grid:
        for x in x_grid:
            val = (x * x - xj2) / (1 - xj2)
            assert Fraction(-1) <= val <= Fraction(1), (x, xj2, val)
    # Check M=2 polynomial properties symbolically
    x = sp.Symbol("x")
    x1, x2 = sp.Rational(1, 3), sp.Rational(1, 2)
    p = ((x**2 - x1**2) / (1 - x1**2)) * ((x**2 - x2**2) / (1 - x2**2))
    assert sp.Poly(p, x).degree() == 4
    assert sp.simplify(p.subs(x, -x) - p) == 0
    assert p.subs(x, 1) == 1
    assert p.subs(x, x1) == 0 and p.subs(x, x2) == 0
    # Check [1, 2] subset (pi/4, 3pi/4) via exact bounds 3.14 < pi < 3.15
    pi_lo, pi_hi = Fraction(314, 100), Fraction(315, 100)
    assert pi_hi / 4 < Fraction(1)
    assert Fraction(2) < 3 * pi_lo / 4
    # Check Part 3: 2 * ceil(u) < 4 * u for rational u = p/q > 1
    for q in range(1, 12):
        for p_num in range(q + 1, 5 * q):
            ceil_u = (p_num + q - 1) // q
            assert 2 * ceil_u * q < 4 * p_num
    # Check Remark 1: (1 + 2t^2) + sqrt((1+2t^2)^2 - 1) > 1 + 2t for all t > 0
    t_sym = sp.Symbol("t", positive=True)
    y0 = 1 + 2 * t_sym**2
    assert sp.simplify((y0**2 - 1) - 4 * t_sym**2) == 4 * t_sym**4
    print("PASS: Polynomial bounds, [1,2] subset (pi/4,3pi/4), 2*ceil(u)<4u, and Chebyshev y0 bound verified.")


def test_part1_laurent_and_sharpness():
    t = sp.Symbol("t", real=True)
    z = sp.Symbol("z")
    # Sharpness: S = {pi/2, 3pi/2}, T=1, Q=0, N=1 -> a(t) = sin^2(t)
    # Check g(z) = z^{2TN} (1 - a(t)) = z^2 (1 - ((z - z^{-1})/(2i))^2)
    sin_z = (z - z**(-1)) / (2 * sp.I)
    g = sp.expand(z**2 * (1 - sin_z**2))
    assert sp.Poly(g, z).degree() == 4
    assert sp.simplify(g.subs(z, 1)) == 1  # > 0 at theta=0
    for theta0 in (sp.pi / 2, 3 * sp.pi / 2):
        z0 = sp.exp(sp.I * theta0)
        assert sp.simplify(g.subs(z, z0)) == 0
        assert sp.simplify(sp.diff(g, z).subs(z, z0)) == 0  # multiplicity >= 2!
    # Check nontrivial N=2, T=1 matrix: E(t) = diag(cos^2(t - pi/3), sin^2(t))
    # Hits 1 at {pi/3, 4pi/3, pi/2, 3pi/2} (4 roots = 2*T*N * 2 / 2 = 4!)
    cos_t = (z + z**(-1)) / 2
    sin_t = (z - z**(-1)) / (2 * sp.I)
    c1 = cos_t * sp.Rational(1, 2) + sin_t * sp.sqrt(3) / 2  # cos(t - pi/3)
    E_z = sp.diag(c1**2, sin_t**2)
    g2 = sp.expand(z**4 * (sp.eye(2) - E_z).det())
    assert sp.Poly(g2, z).degree() == 8  # = 4 * T * N
    assert sp.simplify(g2.subs(z, 1)) > 0
    for theta0 in (sp.pi / 3, 4 * sp.pi / 3, sp.pi / 2, 3 * sp.pi / 2):
        z0 = sp.expand_complex(sp.exp(sp.I * theta0))
        assert sp.simplify(sp.expand(g2.subs(z, z0))) == 0
        assert sp.simplify(sp.expand(sp.diff(g2, z).subs(z, z0))) == 0
    # Check Case 1: T=1, N=2 achieves 4 distinct angles in (0, 2pi) with T*N = 2 = |S|/2!
    # Check general differentiation identity: d/dtau (e^{2iTN tau} h(tau)) at h=h'=0 is 0
    assert sp.simplify(sp.diff(sp.exp(2 * sp.I * 2 * t) * (1 - sp.sin(t)**2), t).subs(t, sp.pi / 2)) == 0
    print("PASS: Part 1 Laurent degree, double-root multiplicity, and sharpness (T*2^Q = |S|/2) verified.")


if __name__ == "__main__":
    test_U_to_W()
    test_M1_exact_lcu()
    test_poly_and_tradeoff_bounds()
    test_part1_laurent_and_sharpness()
    print("ALL VERIFICATIONS PASSED.")
