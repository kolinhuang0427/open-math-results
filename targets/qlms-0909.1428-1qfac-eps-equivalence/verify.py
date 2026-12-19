#!/usr/bin/env python3
"""
Exact zero-float verification of the algebraic identities, SCC telescoping,
realification, restriction-of-scalars Vandermonde diagonalization, and rational
counterexample families in targets/qlms-0909.1428-1qfac-eps-equivalence/PROOF.md.
Uses only exact Python int, Fraction, and sympy rationals/algebraics.
"""
from fractions import Fraction
import sympy as sp


def realify(M):
    """Embed complex matrix X + iY into [[X, -Y], [Y, X]]."""
    X = M.applyfunc(sp.re)
    Y = M.applyfunc(sp.im)
    return sp.Matrix.vstack(
        sp.Matrix.hstack(X, -Y),
        sp.Matrix.hstack(Y, X),
    )


def verify_realification_and_vandermonde():
    print("=== 1. Realification homomorphism & Vandermonde block diagonalization ===")
    # Test on exact 2x2 unitary matrices over Q(i)
    A = sp.Matrix([[sp.Rational(3, 5), sp.Rational(4, 5) * sp.I],
                   [sp.Rational(4, 5) * sp.I, sp.Rational(3, 5)]])
    B = sp.Matrix([[sp.Rational(1, 1) * (sp.Rational(5, 13) + sp.Rational(12, 13) * sp.I), 0],
                   [0, sp.Rational(3, 5) - sp.Rational(4, 5) * sp.I]])
    assert (A.H * A).applyfunc(sp.expand) == sp.eye(2) and (B.H * B).applyfunc(sp.expand) == sp.eye(2)
    rA, rB = realify(A), realify(B)
    assert rA.T * rA == sp.eye(4) and rB.T * rB == sp.eye(4)
    assert realify(A * B) == rA * rB
    assert realify(A.H) == rA.T
    # Check probability preservation ||P W |psi>||^2 == ||realify(P) realify(W) real(psi)||^2
    psi = sp.Matrix([sp.Rational(3, 5) + sp.Rational(0, 1) * sp.I, sp.Rational(4, 5) * sp.I])
    P = sp.Matrix([[1, 0], [0, 0]])
    p_c = sp.simplify(((P * A * psi).H * (P * A * psi))[0])
    psi_r = sp.Matrix([sp.re(psi[0]), sp.re(psi[1]), sp.im(psi[0]), sp.im(psi[1])])
    p_r = sp.simplify(((realify(P) * rA * psi_r).T * (realify(P) * rA * psi_r))[0])
    assert p_c == p_r
    print("  Verified realify is an exact orthogonal algebra homomorphism preserving probabilities!")

    # Test Vandermonde simultaneous diagonalization for L = Q(sqrt(2)), D = 2, matrix size m = 2
    s2 = sp.sqrt(2)
    # Regular rep rho(a + b*sqrt(2)) = [[a, 2b], [b, a]] (basis {1, sqrt(2)})
    def rho_mat(M_entries):
        # M_entries: 2x2 matrix of pairs (a, b) representing a + b*sqrt(2)
        m = len(M_entries)
        # Basis order: (basis_idx_of_L) x (vec_idx_of_m), matching V \otimes I_m!
        R = sp.zeros(2 * m, 2 * m)
        for i in range(m):
            for j in range(m):
                a, b = M_entries[i][j]
                R[i, j] = a
                R[i, m + j] = 2 * b
                R[m + i, j] = b
                R[m + i, m + j] = a
        return R

    M_ab = [[(sp.Rational(1, 2), sp.Rational(1, 3)), (sp.Rational(2, 5), sp.Rational(-1, 7))],
            [(sp.Rational(3, 4), sp.Rational(1, 5)), (sp.Rational(-1, 3), sp.Rational(1, 2))]]
    R = rho_mat(M_ab)
    # V = [[1, sqrt(2)], [1, -sqrt(2)]], P = V \otimes I_2
    V = sp.Matrix([[1, s2], [1, -s2]])
    P_blk = sp.kronecker_product(V, sp.eye(2))
    diag_R = (P_blk * R * P_blk.inv()).applyfunc(sp.simplify)
    M1 = sp.Matrix([[a + b * s2 for (a, b) in row] for row in M_ab])
    M2 = sp.Matrix([[a - b * s2 for (a, b) in row] for row in M_ab])
    expected = sp.diag(M1, M2).applyfunc(sp.simplify)
    assert (diag_R - expected).applyfunc(sp.simplify) == sp.zeros(4, 4)
    print("  Verified exact Vandermonde diagonalization P * rho(M) * P^{-1} = diag(sigma_1(M), sigma_2(M))!")


def verify_scc_telescoping():
    print("\n=== 2. Lemma 1: Exact SCC telescoping identity (left-multiplication order) ===")
    # 3-vertex SCC C = {0, 1, 2}, base s* = 0, edges with exact non-commuting matrices in U(2) over Q(i)
    U_list = [
        sp.Matrix([[sp.Rational(3, 5), sp.Rational(4, 5)], [-sp.Rational(4, 5), sp.Rational(3, 5)]]),
        sp.Matrix([[sp.Rational(5, 13), sp.Rational(12, 13) * sp.I], [sp.Rational(12, 13) * sp.I, sp.Rational(5, 13)]]),
        sp.Matrix([[sp.Rational(0, 1), sp.I], [1, sp.Rational(0, 1)]]),
        sp.Matrix([[sp.Rational(4, 5), -sp.Rational(3, 5) * sp.I], [-sp.Rational(3, 5) * sp.I, sp.Rational(4, 5)]]),
        sp.Matrix([[sp.Rational(12, 13), sp.Rational(5, 13)], [-sp.Rational(5, 13), sp.Rational(12, 13)]]),
    ]
    for U in U_list:
        assert (U.H * U).applyfunc(sp.expand) == sp.eye(2)
    edges = [(0, 1, U_list[0]), (1, 2, U_list[1]), (2, 0, U_list[2]), (0, 2, U_list[3]), (2, 1, U_list[4])]
    # Spanning paths: alpha_0=[], alpha_1=[e0], alpha_2=[e0, e1]; beta_0=[], beta_1=[e1, e2], beta_2=[e2]
    A = {
        0: sp.eye(2),
        1: U_list[0],
        2: U_list[1] * U_list[0],
    }
    B = {
        0: sp.eye(2),
        1: U_list[2] * U_list[1],
        2: U_list[2],
    }
    gam = {u: B[u] * A[u] for u in [0, 1, 2]}
    g_e = {(u, v): B[v] * W * A[u] for (u, v, W) in edges}
    # Check edge factorization W(e) == A_v * gam_v^{-1} * g_e * A_u^{-1} (using unitary inv = .H!)
    for (u, v, W) in edges:
        rhs = (A[v] * gam[v].H * g_e[(u, v)] * A[u].H).applyfunc(sp.expand)
        assert (rhs - W).applyfunc(sp.expand) == sp.zeros(2, 2)
    # Check arbitrary multi-edge path 1 -> 2 -> 0 -> 2 -> 1 -> 2
    seq = [(1, 2, U_list[1]), (2, 0, U_list[2]), (0, 2, U_list[3]), (2, 1, U_list[4]), (1, 2, U_list[1])]
    W_path = sp.eye(2)
    for _, _, W in seq:
        W_path = (W * W_path).applyfunc(sp.expand)
    prod = sp.eye(2)
    for (u, v, _) in seq:
        prod = ((gam[v].H * g_e[(u, v)]) * prod).applyfunc(sp.expand)
    rhs_path = (A[2] * prod * A[1].H).applyfunc(sp.expand)
    assert (rhs_path - W_path).applyfunc(sp.expand) == sp.zeros(2, 2)
    # Check converse coset identity K_{s*,s*} B_u == K_{s*,s*} A_u^{-1} (B_u = gam_u * A_u^{-1})
    for u in [0, 1, 2]:
        assert (gam[u] * A[u].H - B[u]).applyfunc(sp.expand) == sp.zeros(2, 2)
    print("  Verified exact edge factorization, 5-edge path telescoping, and coset B_u = gamma_u A_u^{-1}!")


def verify_theorem2_structural_examples():
    print("\n=== 3. Theorem 2: Non-transitivity & rational Pythagorean cutoff counterexample ===")
    # 1. Non-transitivity for arbitrary rational eps in (0, 1)
    for eps in [Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)]:
        p1, p2, p3 = Fraction(0), eps, min(Fraction(1), 2 * eps)
        assert abs(p1 - p2) <= eps and abs(p2 - p3) <= eps and abs(p1 - p3) > eps
    # Distinct-language non-transitivity at eps = 1/2:
    # A1: U_a = X, |psi0> = |0>, P_a = |0><0| => p1(a^m) = 1 if m even else 0
    # A2: U_a = I, |psi0> = (1, 1)/sqrt(2), P_a = |0><0| => p2(a^m) = 1/2
    # A3: U_a = X, |psi0> = |1>, P_a = |0><0| => p3(a^m) = 0 if m even else 1
    for m in range(6):
        p1 = Fraction(1 if m % 2 == 0 else 0)
        p2 = Fraction(1, 2)
        p3 = Fraction(0 if m % 2 == 0 else 1)
        assert abs(p1 - p2) <= Fraction(1, 2) and abs(p2 - p3) <= Fraction(1, 2)
        assert abs(p1 - p3) == 1 > Fraction(1, 2)
    print("  Verified non-transitivity for eps in {1/10, 1/3, 1/2, 4/5} & distinct-language eps=1/2!")

    # 2. Purely rational Pythagorean rotation R_t for arbitrary (eps, M)
    for eps, M in [(Fraction(1, 2), 10), (Fraction(1, 10), 25), (Fraction(1, 100), 5)]:
        # Choose integer t >= 3 with 2t/(t^2+1) <= sqrt(eps)/M <=> 4*t^2*M^2 <= eps*(t^2+1)^2
        t = 3
        while 4 * t * t * M * M > eps * (t * t + 1) ** 2:
            t += 1
        c = Fraction(t * t - 1, t * t + 1)
        s = Fraction(2 * t, t * t + 1)
        assert c * c + s * s == 1
        assert Fraction(4, 5) <= c < 1  # strictly outside {0, +-1/2, +-1} => Niven => irrational angle/pi!
        assert c not in {Fraction(0), Fraction(1, 2), Fraction(-1, 2), Fraction(1), Fraction(-1)}
        R = sp.Matrix([[sp.Rational(c.numerator, c.denominator), -sp.Rational(s.numerator, s.denominator)],
                       [sp.Rational(s.numerator, s.denominator), sp.Rational(c.numerator, c.denominator)]])
        assert R.T * R == sp.eye(2) and R.det() == 1
        # Exact rational check p1(a^m) = (R^m)[1, 0]^2 <= eps for ALL 0 <= m <= M!
        vec = sp.Matrix([1, 0])
        for m in range(M + 1):
            pm = vec[1] ** 2
            assert pm <= sp.Rational(eps.numerator, eps.denominator), f"m={m}: {pm} > {eps}"
            vec = R * vec
        # Also verify exact upper bound sin^2(m*th) <= m^2 * s^2 <= eps
        assert (M * M * s * s) <= eps
    print("  Verified rational Pythagorean R_t is in SO(2,Q), avoids Niven set, and stays <= eps on m=0..M!")


if __name__ == "__main__":
    verify_realification_and_vandermonde()
    verify_scc_telescoping()
    verify_theorem2_structural_examples()
    print("\nALL CHECKS PASSED. PASS")
