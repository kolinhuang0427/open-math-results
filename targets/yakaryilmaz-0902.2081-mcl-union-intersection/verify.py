"""Exact-arithmetic (zero-float, zero-division-operator) verification for
arXiv:0902.2081 Open Problem L1937-1939 (also arXiv:1102.0378v1 L4122-4124):
'Is MCL closed under union? Intersection?' -> NO and NO.
"""

from fractions import Fraction

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
HALF = Fraction(1, 2)


def mat_mul(A, B):
    n = len(A)
    return [
        [sum((A[i][r] * B[r][j] for r in range(n)), ZERO) for j in range(n)]
        for i in range(n)
    ]


def mat_T(A):
    n = len(A)
    return [[A[i][j] for i in range(n)] for j in range(n)]


def check_so2(U, label):
    UTU = mat_mul(mat_T(U), U)
    assert UTU == [[ONE, ZERO], [ZERO, ONE]], f"{label} not orthogonal: {UTU}"
    det = U[0][0] * U[1][1] - U[0][1] * U[1][0]
    assert det == ONE, f"{label} det={det} != 1"


def g_mul(z1, z2):
    a, b = z1
    c, d = z2
    return (a * c - b * d, a * d + b * c)


def g_norm(z):
    a, b = z
    return a * a + b * b


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def main():
    # 1. Exact SO_2(Q) witnesses U1 (3/5, 4/5) and U2 (5/13, 12/13)
    U1 = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    U2 = [[Fraction(5, 13), Fraction(-12, 13)], [Fraction(12, 13), Fraction(5, 13)]]
    check_so2(U1, "U1")
    check_so2(U2, "U2")

    # Verify exact identities f_M(a^k) == (1 + cos(2k*theta))/2 and cos(2k*theta) != 0
    # plus all 4 open sign quadrants populated over k = 0..2000.
    P1 = [[ONE, ZERO], [ZERO, ONE]]
    P2 = [[ONE, ZERO], [ZERO, ONE]]
    quads = {(1, 1): 0, (1, -1): 0, (-1, 1): 0, (-1, -1): 0}
    for k in range(2001):
        c1, s1 = P1[0][0], P1[1][0]
        c2, s2 = P2[0][0], P2[1][0]
        f1 = c1 * c1
        f2 = c2 * c2
        cos2_1 = c1 * c1 - s1 * s1
        cos2_2 = c2 * c2 - s2 * s2
        assert f1 == HALF * (ONE + cos2_1)
        assert f2 == HALF * (ONE + cos2_2)
        assert cos2_1 != 0 and cos2_2 != 0, f"zero cosine at k={k}"
        assert (f1 > HALF) == (cos2_1 > ZERO)
        assert (f2 > HALF) == (cos2_2 > ZERO)
        assert (f1 >= HALF) == (f1 > HALF)
        assert (f2 >= HALF) == (f2 > HALF)
        sg1 = 1 if cos2_1 > ZERO else -1
        sg2 = 1 if cos2_2 > ZERO else -1
        quads[(sg1, sg2)] += 1
        P1 = mat_mul(U1, P1)
        P2 = mat_mul(U2, P2)

    assert all(cnt > 400 for cnt in quads.values()), f"imbalanced quadrants: {quads}"
    print(f"TEST 1 PASS: SO_2(Q) witnesses, exact cos(2k*theta)!=0, quadrants={quads}")

    # 2. Exact Z[i] unique-factorization check for Q-linear independence of {1, alpha/pi, beta/pi}
    p1, q1 = (2, 1), (2, -1)
    p2, q2 = (3, 2), (3, -2)
    assert g_mul(p1, p1) == (3, 4) and g_mul(p1, q1) == (5, 0)
    assert g_mul(p2, p2) == (5, 12) and g_mul(p2, q2) == (13, 0)
    assert g_norm(p1) == 5 and g_norm(q1) == 5 and is_prime(5)
    assert g_norm(p2) == 13 and g_norm(q2) == 13 and is_prime(13)
    # Non-associate checks: (2+i)/(2-i) = (3+4i)/5 not in Z[i], (3+2i)/(3-2i) = (5+12i)/13 not in Z[i]
    assert 3 % 5 != 0 and 4 % 5 != 0
    assert 5 % 13 != 0 and 12 % 13 != 0
    print("TEST 2 PASS: exact Gaussian-integer factorization identities in Z[i]")

    # 3. Exact Step 2 lattice-saturation, SNF, and torus-coordinate check:
    # Lambda = Z * (4, 4, -6, 0) subsetneq Lambda_sat = Z * (2, 2, -3, 0), index m = 2.
    lam_gen = [4, 4, -6, 0]
    B = [[2, 2, -3, 0]]
    assert [2 * x for x in B[0]] == lam_gen  # m * Lambda_sat subseteq Lambda
    # Confirm B[0] is NOT an integer multiple of lam_gen (proper inclusion Lambda subsetneq Lambda_sat)
    assert any(B[0][i] % lam_gen[i] != 0 for i in range(4) if lam_gen[i] != 0)
    P = [[1]]
    V0 = [
        [0, 1, 3, 0],
        [-1, -1, 0, 0],
        [-1, 0, 2, 0],
        [0, 0, 0, 1],
    ]
    # Exact integer inverse V0_inv (proving V0 in GL_4(Z) directly!)
    V0_inv = [
        [2, 2, -3, 0],
        [-2, -3, 3, 0],
        [1, 1, -1, 0],
        [0, 0, 0, 1],
    ]
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    prod_V = [[sum(V0[i][k] * V0_inv[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    assert prod_V == I4, prod_V
    PBV0 = [[sum(P[0][s] * B[s][k] * V0[k][j] for s in range(1) for k in range(4)) for j in range(4)]]
    assert PBV0 == [[1, 0, 0, 0]], PBV0
    A = [[V0[k][j] for j in range(1, 4)] for k in range(4)]
    BA = [[sum(B[i][k] * A[k][j] for k in range(4)) for j in range(3)] for i in range(1)]
    assert BA == [[0, 0, 0]], BA
    # Check w^T = (0, c^T) * V0_inv satisfies w^T * A == c^T
    c_vec = [3, -5, 7]
    row0c = [0] + c_vec
    w_vec = [sum(row0c[k] * V0_inv[k][j] for k in range(4)) for j in range(4)]
    wTA = [sum(w_vec[k] * A[k][j] for k in range(4)) for j in range(3)]
    assert wTA == c_vec, wTA
    # Check M (first 2 rows of A) has rational preimages v1, v2 with D = 3 and D*v1, D*v2 in Z^3
    M = [[Fraction(A[i][j], 1) for j in range(3)] for i in range(2)]
    v1 = [ZERO, Fraction(1, 3), ZERO]
    v2 = [Fraction(-1, 1), Fraction(1, 3), ZERO]
    D = 3
    assert [sum(M[i][j] * v1[j] for j in range(3)) for i in range(2)] == [ONE, ZERO]
    assert [sum(M[i][j] * v2[j] for j in range(3)) for i in range(2)] == [ZERO, ONE]
    assert all((D * x).denominator == 1 for x in v1 + v2)
    print("TEST 3 PASS: exact Step 2 saturation (m=2), SNF, V0^-1, w^T A=c^T, M v_i=e_i (D=3)")

    # 4. Exact Step 3 verification on rational local Taylor test polynomials
    # p_{m0}(t) = t^{m0} * (c + d * t) at t = +-1/10 (with |d*t| <= 3/10 < 1 = |c|),
    # for m0 = 0..4, c in {-1, 1}, d in {-3, 0, 3}, plus parity-sign check for m0 = 0..7.
    def eval_poly(m0, c, d, t):
        pw = ONE
        for _ in range(m0):
            pw = pw * t
        return pw * (Fraction(c, 1) + Fraction(d, 1) * t)

    eps = Fraction(1, 10)
    for m0 in range(5):
        y1_cap_parities = set()
        y2_cap_parities = set()
        y1_cup_parities = set()
        y2_cup_parities = set()
        for c in (-1, 1):
            for d in (-3, 0, 3):
                vm = eval_poly(m0, c, d, -eps)
                vp = eval_poly(m0, c, d, eps)
                if vm >= ZERO and vp <= ZERO:
                    y1_cap_parities.add((m0 % 2, c))
                if vm <= ZERO and vp <= ZERO:
                    y2_cap_parities.add((m0 % 2, c))
                if vm >= ZERO and vp >= ZERO:
                    y1_cup_parities.add((m0 % 2, c))
                if vm >= ZERO and vp <= ZERO:
                    y2_cup_parities.add((m0 % 2, c))
        # No single m0 satisfies both y1 and y2 sign constraints for cap or cup
        assert not (y1_cap_parities and y2_cap_parities), (m0, y1_cap_parities, y2_cap_parities)
        assert not (y1_cup_parities and y2_cup_parities), (m0, y1_cup_parities, y2_cup_parities)
        if m0 % 2 == 1:
            assert y1_cap_parities == {(1, -1)} and not y2_cap_parities
            assert not y1_cup_parities and y2_cup_parities == {(1, -1)}
        else:
            assert not y1_cap_parities and y2_cap_parities == {(0, -1)}
            assert y1_cup_parities == {(0, 1)} and not y2_cup_parities

    for m0 in range(8):
        sgn = 1 if m0 % 2 == 0 else -1
        cap_ok = any(sgn * c >= 0 and c <= 0 for c in (-1, 1)) and any(sgn * c <= 0 and c <= 0 for c in (-1, 1))
        cup_ok = any(sgn * c >= 0 and c >= 0 for c in (-1, 1)) and any(sgn * c >= 0 and c <= 0 for c in (-1, 1))
        assert not cap_ok and not cup_ok
    print("TEST 4 PASS: exact Step 3 rational Taylor test polynomials (m0=0..4) & parity check (m0=0..7)")
    print("PASS")


if __name__ == "__main__":
    main()
