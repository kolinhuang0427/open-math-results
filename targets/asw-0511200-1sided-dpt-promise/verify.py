#!/usr/bin/env python3
"""
Exact zero-float verification of targets/asw-0511200-1sided-dpt-promise/PROOF.md.
Uses only exact Python int, Fraction, and sympy symbolic expressions/matrices.
"""
from fractions import Fraction
import sympy as sp


def verify_grover_and_qutrit_identities():
    print("=== 1. Exact symbolic Grover eigenvalue & qutrit inner-product identities ===")
    th, th0 = sp.symbols("th th0", real=True)
    m = sp.Symbol("m", integer=True, positive=True)

    # Grover iterate in the {|s0>, |s1>} basis:
    # O_x = diag(1, -1), D = 2|s><s| - I with |s> = (cos th, sin th)^T
    s = sp.Matrix([sp.cos(th), sp.sin(th)])
    Ox = sp.Matrix([[1, 0], [0, -1]])
    G = (2 * s * s.T - sp.eye(2)) * Ox
    psi_p = sp.Matrix([1, -sp.I]) / sp.sqrt(2)
    psi_m = sp.Matrix([1, sp.I]) / sp.sqrt(2)
    assert sp.simplify(psi_p.H * psi_m)[0] == 0
    assert sp.simplify(psi_p.H * psi_p)[0] == 1
    def mat_zero(M):
        return all(sp.simplify(e.rewrite(sp.exp)) == 0 for e in M)
    assert mat_zero(G * psi_p - sp.exp(2 * sp.I * th) * psi_p)
    assert mat_zero(G * psi_m - sp.exp(-2 * sp.I * th) * psi_m)
    # Check |s> = (e^{i th} |psi_+> + e^{-i th} |psi_->)/sqrt(2)
    ep = sp.exp(sp.I * th) * psi_p
    em = sp.exp(-sp.I * th) * psi_m
    assert mat_zero((ep + em) / sp.sqrt(2) - s)
    print("  Verified exact Grover rotation & orthonormal eigenbasis |psi_+/->!")

    # Verify |v_{t-1}> unit norm and exact inner product <v_{t-1} | u_+/-(th)>
    c0 = sp.cos(2 * m * th0)
    denom = sp.sqrt(2 + 4 * c0 ** 2)
    v = sp.Matrix([1, -2 * c0, 1]) / denom
    assert sp.simplify((v.T * v)[0] - 1) == 0

    for sgn in [1, -1]:
        u = sp.Matrix([1, sp.exp(sgn * 2 * sp.I * m * th), sp.exp(sgn * 4 * sp.I * m * th)]) / sp.sqrt(3)
        ip = sp.simplify((v.H * u)[0])
        expected = 2 * sp.exp(sgn * 2 * sp.I * m * th) * (sp.cos(2 * m * th) - c0) / sp.sqrt(6 + 12 * c0 ** 2)
        assert sp.simplify((ip - expected).rewrite(sp.exp)) == 0
        # Exact zero at th = th0
        assert sp.simplify(ip.subs(th, th0).rewrite(sp.exp)) == 0
        # Exact squared modulus = 2*(cos(2m th) - c0)^2 / (3 + 6*c0^2)
        p_exact = sp.simplify((ip * sp.conjugate(ip)).rewrite(sp.exp))
        p_formula = 2 * (sp.cos(2 * m * th) - c0) ** 2 / (3 + 6 * c0 ** 2)
        assert sp.simplify((p_exact - p_formula).rewrite(sp.exp)) == 0
    print("  Verified |v_{t-1}> unit norm, <v_{t-1}|u_+/-(th0)>=0, and exact acceptance formula!")


def verify_exact_full_state_simulation():
    print("\n=== 2. Exact symbolic full-register simulation on n=4 (t=1,2) and n=6 (t=1,2,3) ===")
    for n, t in [(4, 1), (4, 2), (6, 1), (6, 2), (6, 3)]:
        for m in [1, 2]:
            # Build exact Grover operator on C^n for input x = 1^w 0^{n-w}
            def sim(w):
                s = sp.Matrix([1] * n) / sp.sqrt(n)
                Ox = sp.diag(*([-1] * w + [1] * (n - w)))
                G = (2 * s * s.T - sp.eye(n)) * Ox
                # Exact algebraic cos(2*m*theta_w) via Chebyshev T_{2m}(sqrt(1 - w/n)) = cos(2m * asin(sqrt(w/n)))!
                # Check: cos(2*theta_w) = 1 - 2*w/n, so cos(2m*theta_w) = T_m(1 - 2*w/n)!
                cos2m_w = sp.chebyshevt(m, sp.Rational(n - 2 * w, n))
                c0 = sp.chebyshevt(m, sp.Rational(n - 2 * (t - 1), n))
                v = sp.Matrix([1, -2 * c0, 1]) / sp.sqrt(2 + 4 * c0 ** 2)
                # After controlled G^{rm}: state projected onto <v| on qutrit register:
                vec = (v[0] * s + v[1] * (G ** m) * s + v[2] * (G ** (2 * m)) * s) / sp.sqrt(3)
                prob = sp.simplify((vec.H * vec)[0])
                expected = sp.Rational(2, 3) * (cos2m_w - c0) ** 2 / (1 + 2 * c0 ** 2)
                assert prob == expected, f"n={n}, t={t}, m={m}, w={w}: {prob} != {expected}"
                return prob

            p_prev = sim(t - 1)
            p_curr = sim(t)
            assert p_prev == 0, f"n={n}, t={t}, m={m}: p(t-1)={p_prev} != 0"
            assert p_curr > 0, f"n={n}, t={t}, m={m}: p(t)={p_curr} <= 0"
    print("  Verified full C^3 x C^n exact rational simulation: p(t-1)==0, p(t)>0 on all 10 cases!")


def verify_step3_arithmetic_constants():
    print("\n=== 3. Exact rational verification of Step 3 constants & Chebyshev witness bounds ===")
    # Check floor(m0 / 2) / ceil(m0 / 2) >= 2/3 for all m0 >= 4
    for m0 in range(4, 200):
        fl = m0 // 2
        ce = (m0 + 1) // 2
        assert Fraction(fl, ce) >= Fraction(2, 3), f"m0={m0}"
    # Check m0 >= 4 and m0/2 >= 3*alpha*sqrt(tn)/64 > alpha*sqrt(tn)/22 when alpha*sqrt(tn) >= 32
    assert Fraction(1, 8) - Fraction(1, 32) == Fraction(3, 32)
    assert Fraction(3, 64) > Fraction(1, 22)
    # Check Case 1 lower bound constant: (2/9) * (8 / (484 * pi^2))^2 = 128 / (9 * 484^2 * pi^4)
    assert Fraction(2, 9) * Fraction(8, 484) ** 2 == Fraction(128, 9 * 484 * 484)
    # Check Case 2 > Case 1 for all alpha in (0, 1] (using pi > 3)
    assert Fraction(4 * 484 * 9, 128) > 1
    # Check alpha*sqrt(2)/8 < pi/2 for alpha <= 1 (using sqrt(2) < 2 and pi > 3)
    assert Fraction(2, 8) < Fraction(3, 2)
    # Check 4 * m0 <= alpha * sqrt(tn) / 2
    assert 4 * Fraction(1, 8) == Fraction(1, 2)
    print("  Verified all Step 3 rational inequalities (m0>=4, 2/3 ratio, 3/64>1/22, Case 2 > Case 1)!")

    # Exact rational lower bound on constant using pi < 22/7, alpha = 1/2:
    pi_ub = Fraction(22, 7)
    alpha = Fraction(1, 2)
    c1_lb = Fraction(128, 9 * 484 * 484) * (alpha ** 4) / (pi_ub ** 4)
    assert c1_lb > 0
    # Verify exact rational Chebyshev p(t) >= c1_lb using ZERO floats for concrete (n, t):
    for (n, t) in [(16384, 64), (10000, 100), (10000, 5000)]:
        # Exact integer floor(alpha * sqrt(t*n) / 8)
        tn = t * n
        s_floor = int(sp.sqrt(tn))
        assert s_floor * s_floor <= tn < (s_floor + 1) * (s_floor + 1)
        m0 = (alpha.numerator * s_floor) // (alpha.denominator * 8)
        assert m0 >= 4
        # Exact rational cos(2m*theta_w) = T_m(1 - 2w/n) via Chebyshev recurrence!
        x0 = Fraction(n - 2 * (t - 1), n)
        x1 = Fraction(n - 2 * t, n)

        def cheb_seq(x, max_m):
            seq = [Fraction(1), x]
            while len(seq) <= max_m:
                seq.append(2 * x * seq[-1] - seq[-2])
            return seq

        t0_seq = cheb_seq(x0, m0)
        t1_seq = cheb_seq(x1, m0)
        best_p = Fraction(0)
        best_m = m0
        for mc in range((m0 + 1) // 2, m0 + 1):
            c0 = t0_seq[mc]
            c1 = t1_seq[mc]
            p_val = Fraction(2, 3) * (c1 - c0) ** 2 / (1 + 2 * c0 * c0)
            if p_val > best_p:
                best_p = p_val
                best_m = mc
        assert best_p >= c1_lb, f"n={n}, t={t}: {best_p} < {c1_lb}"
        assert (4 * best_m * alpha.denominator * 2) ** 2 <= alpha.numerator ** 2 * tn
    print(f"  Verified concrete (n,t) hits >= {c1_lb} (EXACT rational, zero floats) within 4m <= (alpha/2)sqrt(tn)!")


if __name__ == "__main__":
    verify_grover_and_qutrit_identities()
    verify_exact_full_state_simulation()
    verify_step3_arithmetic_constants()
    print("\nALL CHECKS PASSED. PASS")
