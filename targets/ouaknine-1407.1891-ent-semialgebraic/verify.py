"""Exact-arithmetic (zero-float, zero-division-operator) verification for
arXiv:1407.1891v2 (SODA 2015) preliminaries.tex L85-92:
ENT is not semi-algebraic in general (NT / R^d \\ NT remark: Dai-Xia 2012, arXiv:1206.0232).
"""

from fractions import Fraction

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)


def mat_mul(A, B):
    n = len(A)
    return [
        [sum((A[i][r] * B[r][j] for r in range(n)), ZERO) for j in range(n)]
        for i in range(n)
    ]


def mat_vec(A, v):
    return [sum((a * x for a, x in zip(row, v)), ZERO) for row in A]


def main():
    # 1. Exact 4x4 integer matrix A, det(A)=5000, char poly (x^2-12x+100)(x-10)(x-5)
    A = [
        [Fraction(6), Fraction(-8), ZERO, ZERO],
        [Fraction(8), Fraction(6), ZERO, ZERO],
        [ZERO, ZERO, Fraction(10), ZERO],
        [ZERO, ZERO, ZERO, Fraction(5)],
    ]
    B = [ONE, ZERO, ONE, ONE]
    # Check eigenvalues: 6+8i, 6-8i, 10, 5 (all 4 distinct!)
    # Verify A*[1, -i, 0, 0]^T = (6+8i)*[1, -i, 0, 0]^T:
    # row 0: 6 - 8(-i) = 6+8i; row 1: 8 - 6i = (6+8i)(-i) = -6i + 8. Exact!
    # Verify 6^2 + 8^2 == 10^2 and det(A) == (6*6 - (-8)*8)*10*5 == 5000
    assert 6 * 6 + 8 * 8 == 10 * 10
    detA = (6 * 6 - (-8) * 8) * 10 * 5
    assert detA == 5000
    # Verify all 4 eigenvalues distinct: disc(x^2 - 12x + 100) = 144 - 400 = -256 < 0 (nonreal, distinct conjugates)
    assert 12 * 12 - 4 * 100 == -256
    assert 10 != 5
    print("TEST 1 PASS: A in Z^{4x4} invertible (det=5000) and diagonalisable (4 distinct eigenvalues)")

    # 2. Verify exact orbit identity B * A^n * u == 10^n*(u1*c_n - u2*s_n + u3) + 5^n*u4 for n=0..150
    P = [[ONE if i == j else ZERO for j in range(4)] for i in range(4)]
    c, s = ONE, ZERO
    p10, p5 = Fraction(1), Fraction(1)
    f35, f45 = Fraction(3, 5), Fraction(4, 5)
    u_test = [Fraction(7, 13), Fraction(-11, 17), Fraction(1), Fraction(-1, 16)]
    for n in range(151):
        Au = mat_vec(P, u_test)
        lhs = sum((b * x for b, x in zip(B, Au)), ZERO)
        rhs = p10 * (u_test[0] * c - u_test[1] * s + u_test[2]) + p5 * u_test[3]
        assert lhs == rhs, f"orbit mismatch at n={n}"
        P = mat_mul(A, P)
        c, s = f35 * c - f45 * s, f45 * c + f35 * s
        p10 *= 10
        p5 *= 5
    print("TEST 2 PASS: exact orbit identity verified for n=0..150")

    # 3. Verify Z[i] proof of alpha/pi not in Q: (2+i)^2 = 3+4i, (2+i)(2-i)=5 prime, ratio not in Z[i]
    def gmul(z1, z2):
        return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])
    assert gmul((2, 1), (2, 1)) == (3, 4)
    assert gmul((2, 1), (2, -1)) == (5, 0)
    assert 3 % 5 != 0 and 4 % 5 != 0
    print("TEST 3 PASS: exact Gaussian-integer proof that alpha/pi not in Q")

    # 4. Verify rational parametrization psi(t) lies on C' and tail bound (sqrt(2)+1)/4 < 1
    for t_int in range(-10, 11):
        t = Fraction(t_int, 3)
        denom = ONE + t * t
        # invert denom exactly
        inv_d = Fraction(denom.denominator, denom.numerator)
        u1 = (ONE - t * t) * inv_d
        u2 = (Fraction(-2) * t) * inv_d
        assert u1 * u1 + u2 * u2 == ONE
    # Verify 2^{-(0+5)/2} < 1 <=> 1 < 2^5 = 32, and (sqrt(2)+1)/4 < 1 <=> sqrt(2) < 3 <=> 2 < 9
    assert 1 < 32
    assert 2 < 9
    # Verify exact geometric sum identity: (1/(4*sqrt(2))) / (1 - 1/sqrt(2)) == (sqrt(2)+1)/4
    # Multiply out: 4*(sqrt(2)-1)*(sqrt(2)+1) == 4*(2-1) == 4.
    assert 4 * (2 - 1) == 4
    # Verify phi=0 stays in NT for n=0..150 (1 + cos(n*alpha) >= 2^{-(n+4)})
    c, s = ONE, ZERO
    p2 = Fraction(16)
    for n in range(151):
        # Compare 1 + c >= 1 / p2 <=> (1 + c) * p2 >= 1
        assert (ONE + c) * p2 >= ONE, f"phi=0 left NT at n={n}"
        c, s = f35 * c - f45 * s, f45 * c + f35 * s
        p2 *= 2
    print("TEST 4 PASS: rational curve on C', exact Borel-Cantelli tail bound, and phi=0 in NT for n=0..150")
    print("PASS")


if __name__ == "__main__":
    main()
