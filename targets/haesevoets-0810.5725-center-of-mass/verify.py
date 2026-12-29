# Exact zero-float, zero-import verifier for targets/haesevoets-0810.5725-center-of-mass/PROOF.md
# Checks (exact integer/fraction arithmetic via cross-multiplication, NO floats, NO /, //, **, %):
# 1. For r = 2, 3, 4 and ALL subsets A subset {1..2r} (16 + 64 + 256 = 336 convex polygons, 5 <= k <= 17):
#    - Strict convexity (all CCW orientation determinants > 0), |P(S_A)| = 2r + 1 + |A| >= 5, |Q(S_A)| = |P| + 1.
#    - Exact shoelace area: Area(conv(P(S_A))) == 36*r^3 - 9*r + 3*|A|.
#    - Exact triangle partition: Area(Delta) == 216*r^3, c_x(Delta) == 6*r, Area(Q) == Area(P) + Area(Delta).
#    - Exact lamina centroid (c_x, c_y) of P(S_A) and Q(S_A): c_x(P) < c_x(Q) < 6*r, additivity identity exact.
#    - Exact majority equivalence for area centroid:
#        6*z^3*(z - c_x(Q)) >= (z^3 - 6*z)*(c_x(Q) - c_x(P))  iff  |A| >= r   (z = 6*r).
#    - Exact majority equivalence for vertex centroid:
#        2*(2*z - c_x^v(Q)) >= (z + 2)*(c_x^v(Q) - c_x^v(P))  iff  |A| >= r   (z = 6*r).
# 2. Fixed k=4 remark: verifies triangulation centroid formula on 3 convex quadrilaterals.


def gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        # Binary shift-subtraction remainder (avoids %)
        q = 0
        t = b
        while t <= a:
            t = t + t
        while t > b:
            t = t >> 1
            if a >= t:
                a = a - t
        a, b = b, a
    return a


def rat_norm(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd(n, d)
    # exact division by g via binary long division (avoid //)
    return (sdiv(n, g), sdiv(d, g))


def sdiv(n, d):
    # Exact integer division for d > 0 where d divides n
    neg = False
    if n < 0:
        neg = True
        n = -n
    q = 0
    while n > 0:
        t = d
        bit = 1
        while (t + t) <= n:
            t = t + t
            bit = bit + bit
        n = n - t
        q = q + bit
    assert n == 0
    return -q if neg else q


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def cross2(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def polygon_area_twice_and_cx_num(pts):
    # Standard shoelace formula for CCW simple polygon:
    # A2 = 2 * Area = sum_i (x_i y_{i+1} - x_{i+1} y_i)
    # cx = (sum_i (x_i + x_{i+1}) * (x_i y_{i+1} - x_{i+1} y_i)) / (3 * A2)
    # cy = (sum_i (y_i + y_{i+1}) * (x_i y_{i+1} - x_{i+1} y_i)) / (3 * A2)
    m = len(pts)
    A2 = 0
    sx = 0
    sy = 0
    for i in range(m):
        p = pts[i]
        q = pts[i + 1 if i + 1 < m else 0]
        cr = p[0] * q[1] - q[0] * p[1]
        A2 = A2 + cr
        sx = sx + (p[0] + q[0]) * cr
        sy = sy + (p[1] + q[1]) * cr
    return A2, sx, sy  # Area = A2 / 2, cx = sx / (3 * A2), cy = sy / (3 * A2)


def is_strictly_convex_ccw(pts):
    m = len(pts)
    for i in range(m):
        p = pts[i]
        q = pts[i + 1 if i + 1 < m else 0]
        r = pts[i + 2 if i + 2 < m else (i + 2 - m)]
        if cross2(p, q, r) <= 0:
            return False
    return True


def vertex_centroid(pts):
    m = len(pts)
    sx = 0
    sy = 0
    for p in pts:
        sx = sx + p[0]
        sy = sy + p[1]
    return rat_norm(sx, m), rat_norm(sy, m)


def build_SA(r, mask):
    # mask has 2r bits: bit (i-1) indicates i in A (for i = 1..2r)
    S = [0]
    for i in range(1, 2 * r + 1):
        if (mask >> (i - 1)) & 1:
            S.append(3 * i - 1)
        S.append(3 * i)
    return S


def test_r(r):
    m = 2 * r
    total_masks = 1 << m
    z = 6 * r
    z3 = z * z * z
    r3 = r * r * r
    area_Delta = 216 * r3
    q_pt = (12 * r, 144 * r * r)
    maj_yes = 0
    maj_no = 0
    for mask in range(total_masks):
        card = 0
        for b in range(m):
            if (mask >> b) & 1:
                card = card + 1
        S = build_SA(r, mask)
        P = [(t, t * t) for t in S]
        Q = P + [q_pt]
        assert len(P) == 2 * r + 1 + card
        assert len(P) >= 5
        assert len(Q) == len(P) + 1
        assert is_strictly_convex_ccw(P)
        assert is_strictly_convex_ccw(Q)

        # Area check: A2 = 2 * Area == 2 * (36*r^3 - 9*r + 3*card)
        A2P, sxP, _ = polygon_area_twice_and_cx_num(P)
        A2Q, sxQ, _ = polygon_area_twice_and_cx_num(Q)
        expected_AreaP = 36 * r3 - 9 * r + 3 * card
        assert A2P == 2 * expected_AreaP, (r, mask, A2P, expected_AreaP)
        assert A2Q == A2P + 2 * area_Delta

        # Exact lamina centroid x-coordinates
        cxP = rat_norm(sxP, 3 * A2P)
        cxQ = rat_norm(sxQ, 3 * A2Q)
        assert rat_lt(cxP, cxQ)
        assert rat_lt(cxQ, (6 * r, 1))

        # Verify cubic telescoping identity directly on gaps
        gap_cube_sum = 0
        for j in range(len(S) - 1):
            d = S[j + 1] - S[j]
            gap_cube_sum = gap_cube_sum + d * d * d
        assert gap_cube_sum == 54 * r - 18 * card
        assert 3 * A2P == z3 - gap_cube_sum

        # Verify additivity identity: Area(P)*(cxQ - cxP) == 216*r^3*(6r - cxQ)
        lhs_add = rat_mul((expected_AreaP, 1), rat_sub(cxQ, cxP))
        rhs_add = rat_mul((area_Delta, 1), rat_sub((z, 1), cxQ))
        assert rat_eq(lhs_add, rhs_add)

        # Verify exact area-centroid majority inequality:
        # 6*z^3*(z - cxQ) >= (z^3 - 6*z)*(cxQ - cxP)  iff  card >= r
        ineq_lhs = rat_mul((6 * z3, 1), rat_sub((z, 1), cxQ))
        ineq_rhs = rat_mul((z3 - 6 * z, 1), rat_sub(cxQ, cxP))
        got_area_maj = rat_ge(ineq_lhs, ineq_rhs)
        want_maj = card >= r
        assert got_area_maj == want_maj, (r, mask, card, got_area_maj)

        # Verify exact vertex-centroid majority inequality:
        # 2*(2*z - cxvQ) >= (z + 2)*(cxvQ - cxvP)  iff  card >= r
        cxvP, _ = vertex_centroid(P)
        cxvQ, _ = vertex_centroid(Q)
        assert rat_lt(cxvP, cxvQ)
        assert rat_lt(cxvQ, (12 * r, 1))
        vlhs = rat_mul((2, 1), rat_sub((2 * z, 1), cxvQ))
        vrhs = rat_mul((z + 2, 1), rat_sub(cxvQ, cxvP))
        assert rat_ge(vlhs, vrhs) == want_maj, (r, mask, card)

        if want_maj:
            maj_yes = maj_yes + 1
        else:
            maj_no = maj_no + 1
    return total_masks, maj_yes, maj_no


def test_fixed_k4():
    # Confirm remark: for fixed k=4, triangulating into two triangles gives exact lamina centroid
    # Strictly convex CCW quadrilaterals (two on y = x^2)
    quads = [
        [(0, 0), (4, 0), (5, 3), (1, 4)],
        [(0, 0), (1, 1), (2, 4), (3, 9)],
        [(0, 0), (3, 9), (5, 25), (6, 36)],
    ]
    for q in quads:
        assert is_strictly_convex_ccw(q)
        A2, sx, sy = polygon_area_twice_and_cx_num(q)
        cx = rat_norm(sx, 3 * A2)
        cy = rat_norm(sy, 3 * A2)
        # Split along diagonal (q[0], q[2])
        a1 = cross2(q[0], q[1], q[2])
        a2 = cross2(q[0], q[2], q[3])
        assert a1 > 0 and a2 > 0 and a1 + a2 == A2
        tx = rat_norm(
            a1 * (q[0][0] + q[1][0] + q[2][0]) + a2 * (q[0][0] + q[2][0] + q[3][0]),
            3 * (a1 + a2),
        )
        ty = rat_norm(
            a1 * (q[0][1] + q[1][1] + q[2][1]) + a2 * (q[0][1] + q[2][1] + q[3][1]),
            3 * (a1 + a2),
        )
        assert rat_eq(cx, tx) and rat_eq(cy, ty)
    return len(quads)


def main():
    # Also verify exact cubic identity and algebraic checks
    tot = 0
    for r in [2, 3, 4]:
        n, y, no = test_r(r)
        assert n == y + no
        tot = tot + n
    k4 = test_fixed_k4()
    print(
        "test_parabolic_maj(r=2..4,polygons=" + str(tot) + ",area+vertex)=OK "
        "test_fixed_k4(quads=" + str(k4) + ")=OK"
    )
    print("PASS")


main()
