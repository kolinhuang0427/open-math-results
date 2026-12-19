"""Independent from-scratch exact-arithmetic verifier for QLMS (arXiv:0909.1428v5 §6):
Decidability and structural consequences of epsilon-equivalence for 1QFACs.

Written directly from main.tex ll. 487-530, 1527 and PROOF.md without reading
verify.py. Strictly zero floating point: pure int, Fraction, and exact sympy.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Tuple

import sympy as sp


def mat_mul_sp(A: sp.Matrix, B: sp.Matrix) -> sp.Matrix:
    return sp.expand(A * B)


def test_lemma1_scc_telescoping() -> None:
    """Verify Lemma 1 exact telescoping & left-multiplication identities on a 4-state SCC."""
    I = sp.I
    # Exact unitary matrices in U(2) over Q(i)
    U_a = sp.Matrix([[sp.Rational(3, 5), sp.Rational(-4, 5)], [sp.Rational(4, 5), sp.Rational(3, 5)]])
    U_b = sp.Matrix([[sp.Rational(5, 13), I * sp.Rational(12, 13)], [I * sp.Rational(12, 13), sp.Rational(5, 13)]])
    U_c = sp.Matrix([[0, 1], [I, 0]])
    U_d = sp.Matrix([[I, 0], [0, -1]])
    U_e = sp.Matrix([[sp.Rational(8, 17), sp.Rational(-15, 17) * I], [-sp.Rational(15, 17) * I, sp.Rational(8, 17)]])
    for U in (U_a, U_b, U_c, U_d, U_e):
        assert sp.simplify(U.H * U - sp.eye(2)) == sp.zeros(2)

    # 4-state SCC: 0->1 (U_a), 1->2 (U_b), 2->3 (U_c), 3->0 (U_d), plus chord 1->3 (U_e), loop 2->2 (U_a)
    edges: Dict[Tuple[int, str, int], sp.Matrix] = {
        (0, "a", 1): U_a,
        (1, "b", 2): U_b,
        (2, "c", 3): U_c,
        (3, "d", 0): U_d,
        (1, "e", 3): U_e,
        (2, "l", 2): U_a,
    }
    # Base vertex s* = 0; spanning paths alpha_u (0 -> u) and beta_u (u -> 0)
    alpha = {0: [], 1: [(0, "a", 1)], 2: [(0, "a", 1), (1, "b", 2)], 3: [(0, "a", 1), (1, "b", 2), (2, "c", 3)]}
    beta = {0: [], 1: [(1, "b", 2), (2, "c", 3), (3, "d", 0)], 2: [(2, "c", 3), (3, "d", 0)], 3: [(3, "d", 0)]}

    def word_W(path: List[Tuple[int, str, int]]) -> sp.Matrix:
        W = sp.eye(2)
        for e in path:
            W = edges[e] * W  # left-multiplied!
        return sp.expand(W)

    A = {u: word_W(alpha[u]) for u in range(4)}
    B = {u: word_W(beta[u]) for u in range(4)}
    gamma = {u: sp.expand(B[u] * A[u]) for u in range(4)}
    g = {e: sp.expand(B[e[2]] * edges[e] * A[e[0]]) for e in edges}

    # Check W(e) = A_v * (gamma_v^-1 * g_e) * A_u^-1
    for e, W_e in edges.items():
        u, _, v = e
        rhs = sp.expand(A[v] * gamma[v].inv() * g[e] * A[u].inv())
        assert sp.simplify(W_e - rhs) == sp.zeros(2)

    # Check arbitrary path u=1 -> 3 -> 0 -> 1 -> 2 -> 2 -> 3
    path = [(1, "e", 3), (3, "d", 0), (0, "a", 1), (1, "b", 2), (2, "l", 2), (2, "c", 3)]
    W_path = word_W(path)
    prod = sp.eye(2)
    for e in path:
        prod = (gamma[e[2]].inv() * g[e]) * prod
    rhs_path = sp.expand(A[3] * prod * A[1].inv())
    assert sp.simplify(W_path - rhs_path) == sp.zeros(2)

    # Check reverse direction path beta_u + ell + alpha_v gives A_v * k * B_u
    ell = [(0, "a", 1), (1, "e", 3), (3, "d", 0)]
    u, v = 2, 1
    k = word_W(ell)
    full = beta[u] + ell + alpha[v]
    assert sp.simplify(word_W(full) - sp.expand(A[v] * k * B[u])) == sp.zeros(2)
    print("  [OK] Lemma 1 exact left-multiplied SCC telescoping identities PASS")


def iota(M: sp.Matrix) -> sp.Matrix:
    X = sp.re(M)
    Y = sp.im(M)
    return sp.BlockMatrix([[X, -Y], [Y, X]]).as_explicit()


def test_step2_realification_and_vandermonde() -> None:
    # 1. Realification homomorphism, transpose = adjoint, norm preservation
    M1 = sp.Matrix([[sp.Rational(3, 5), sp.Rational(4, 5) * sp.I], [sp.Rational(4, 5) * sp.I, sp.Rational(3, 5)]])
    M2 = sp.Matrix([[sp.Rational(5, 13) * sp.I, sp.Rational(12, 13)], [-sp.Rational(12, 13), sp.Rational(5, 13) * sp.I]])
    assert sp.simplify(iota(M1 * M2) - iota(M1) * iota(M2)) == sp.zeros(4)
    assert sp.simplify(iota(M1.H) - iota(M1).T) == sp.zeros(4)
    assert sp.simplify(iota(M1).T * iota(M1) - sp.eye(4)) == sp.zeros(4)
    # Check J_4 commutation characterizes image of iota
    J4 = sp.BlockMatrix([[sp.zeros(2), -sp.eye(2)], [sp.eye(2), sp.zeros(2)]]).as_explicit()
    assert sp.simplify(J4 * iota(M1) - iota(M1) * J4) == sp.zeros(4)
    # Check probability preservation for projective measurement
    psi = sp.Matrix([sp.Rational(1, 2), sp.sqrt(3) / 2])
    psi_r = sp.Matrix([sp.re(psi[0]), sp.re(psi[1]), sp.im(psi[0]), sp.im(psi[1])])
    P_a = sp.Matrix([[1, 0], [0, 0]])
    w_psi = M1 * psi
    prob_c = sp.simplify((P_a * w_psi).H * (P_a * w_psi))[0]
    w_psi_r = iota(M1) * psi_r
    prob_r = sp.simplify((iota(P_a) * w_psi_r).T * (iota(P_a) * w_psi_r))[0]
    assert sp.simplify(prob_c - prob_r) == 0

    # 2. Restriction of scalars + Vandermonde block diagonalization over Q(alpha), alpha = 2^(1/3) (D=3)
    # Build rho(M) on C^D otimes C^2 (D x D grid of 2 x 2 blocks!)
    alpha = sp.cbrt(2)
    omega = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
    roots = [alpha, alpha * omega, alpha * omega**2]  # sigma_1 = id, sigma_2, sigma_3
    V = sp.Matrix([[r**k for k in range(3)] for r in roots])
    P = sp.kronecker_product(V, sp.eye(2))

    # Matrix M = M0 + alpha*M1 + alpha^2*M2 in GL_2(Q(alpha))
    M0 = sp.Matrix([[1, 2], [0, 1]])
    M1_q = sp.Matrix([[0, -1], [3, 1]])
    M2_q = sp.Matrix([[1, 0], [-1, 2]])
    blocks_M = [M0, M1_q, M2_q]
    # Multiplication by alpha^k on basis [1, alpha, alpha^2]: alpha^3 = 2
    # rho(M)_{r, c} is the 2x2 coeff of alpha^r in (sum_k alpha^k M_k) * alpha^c
    rho_M = sp.zeros(6, 6)
    for c in range(3):
        for k in range(3):
            exp = c + k
            mult = 1
            if exp >= 3:
                exp -= 3
                mult = 2
            for r_i in range(2):
                for c_i in range(2):
                    rho_M[exp * 2 + r_i, c * 2 + c_i] += mult * blocks_M[k][r_i, c_i]
    # P is invertible (distinct roots => nonzero Vandermonde det) and P*rho_M == expected*P
    assert sp.simplify(V.det()) != 0
    expected = sp.diag(*[M0 + r * M1_q + r**2 * M2_q for r in roots])
    assert sp.simplify(P * rho_M - expected * P) == sp.zeros(6, 6)
    print("  [OK] Step 2 realification + Vandermonde P*rho(M)*P^{-1} (D=3, Q(cbrt(2))) PASS")


def mat_pow_frac(M: List[List[Fraction]], exp: int) -> List[List[Fraction]]:
    res = [[Fraction(1 if i == j else 0) for j in range(2)] for i in range(2)]
    base = [row[:] for row in M]
    e = exp
    while e > 0:
        if e & 1:
            res = [
                [res[i][0] * base[0][j] + res[i][1] * base[1][j] for j in range(2)]
                for i in range(2)
            ]
        base = [
            [base[i][0] * base[0][j] + base[i][1] * base[1][j] for j in range(2)]
            for i in range(2)
        ]
        e >>= 1
    return res


def test_theorem2_exact() -> None:
    # Part 1: non-transitivity for rational eps in (0, 1)
    for eps in (Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(9, 10)):
        p1, p2, p3 = Fraction(0), eps, min(Fraction(1), 2 * eps)
        assert abs(p1 - p2) <= eps and abs(p2 - p3) <= eps and abs(p1 - p3) > eps

    # Part 1 distinct-language variant at eps = 1/2: U_a = X
    X = sp.Matrix([[0, 1], [1, 0]])
    psi0 = sp.Matrix([1, 0])
    psi_half = sp.Matrix([1 / sp.sqrt(2), 1 / sp.sqrt(2)])
    for m in range(6):
        xm = X**m
        p1 = int((xm * psi0)[0] ** 2)
        p2 = sp.Rational(1, 2)
        p3 = int((xm * psi0)[1] ** 2)
        assert abs(p1 - p2) == sp.Rational(1, 2) and abs(p2 - p3) == sp.Rational(1, 2) and abs(p1 - p3) == 1

    # Part 2: rational Pythagorean rotation R_t in SO(2, Q)
    for M, eps in [(1, Fraction(1, 2)), (2, Fraction(1, 4)), (3, Fraction(1, 9)), (5, Fraction(1, 4))]:
        # Choose integer t >= 3 with 2t/(t^2+1) <= sqrt(eps)/M (PROOF.md l. 98 uses t = ceil(2M/sqrt(eps)) + 3 >= 6)
        t = 3
        while 4 * t * t * M * M > eps * ((t * t + 1) ** 2):
            t += 1
        den = Fraction(t * t + 1)
        R = [
            [Fraction(t * t - 1) / den, Fraction(-2 * t) / den],
            [Fraction(2 * t) / den, Fraction(t * t - 1) / den],
        ]
        # Verify orthogonality and det = 1
        assert R[0][0] ** 2 + R[1][0] ** 2 == 1
        assert R[0][0] * R[1][1] - R[0][1] * R[1][0] == 1
        cos_t = R[0][0]
        assert Fraction(4, 5) <= cos_t < 1  # equals 4/5 at t=3; strictly > 4/5 for t>=4 (and l. 98 gives t>=6)
        # Check exact p_1(a^m, a) <= eps for all 0 <= m <= M
        cur = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        for m in range(M + 1):
            p_acc = cur[1][0] ** 2
            assert p_acc <= eps, (M, eps, t, m, p_acc)
            cur = [
                [cur[i][0] * R[0][j] + cur[i][1] * R[1][j] for j in range(2)]
                for i in range(2)
            ]
        # Find an explicit L > M where p_1(a^L, a) > eps!
        m = M + 1
        found = False
        while m <= 500:
            p_acc = cur[1][0] ** 2
            if p_acc > eps:
                found = True
                break
            cur = [
                [cur[i][0] * R[0][j] + cur[i][1] * R[1][j] for j in range(2)]
                for i in range(2)
            ]
            m += 1
        assert found, (M, eps, t)
    print("  [OK] Theorem 2(1) non-transitivity & Theorem 2(2) rational SO(2,Q) cutoff counterexamples PASS")


def main() -> None:
    print("Running check-1 independent verifier for QLMS (arXiv:0909.1428v5 §6)...")
    test_lemma1_scc_telescoping()
    test_step2_realification_and_vandermonde()
    test_theorem2_exact()
    print("PASS")


if __name__ == "__main__":
    main()
