"""Zero-float exact verifier for targets/meyer-0912.0583-equal-superpos-query.

Checks:
1. Exact Q(sqrt(3)) computation (integer pairs (a, b) meaning a + b*sqrt(3)) of S_d and M_d
   for Z_7 with sigma = [e, (12), e, e, (132), (13), (23)].
2. Exact trace verification: Tr(M_0) = 14, Tr(M_d) = 0 for d=1..6, proving K = I_7 (P = 1)
   for the 1-qubit ancilla state (e_1|0> + e_2|1>)/sqrt(2), plus block-diagonality on u and V.
3. Exact algebraic verification of 7*G_d formula, the sum-of-squares identity
   49(|G_1|^2 + |G_2|^2 + |G_3|^2) = 147*t^2 + 6*sx^2 + 9*sy^2 + 6*sz^2,
   completing-the-square identity 153*t^2 - 12*t + 6 = 153*(t - 2/51)^2 + 98/17,
   and integer bound 49*51 < 50*50 yielding P_opt <= 356/357 < 1.
4. Exact group-averaging identity (1/|G|) sum_{g in G} rho_{g^{-1}y} = (1/|X|) sum_x rho_x
   for both regular (Z_7) and non-regular (S_3 on {0,1,2}) transitive actions, and exact
   Z_7 equivariance (g*c_a)(g*x) = c_a(x).
5. Exact refutation of Model C (ancilla-free C^X x C^R allowing query-response entanglement)
   for r >= 3 on G = X = Z_7 x Z_2, C = Z_7: distinctness, transitivity, equivariance,
   direct 42-dim (and 56-dim for r=4) Z[sqrt(3)] inner-product check K = I_7 (P = 1) for |Phi>,
   and S_d^{(4)} = S_d (+) 7*I_1 reducing equal-superposition queries to Theorem 2(2) (<= 356/357).
"""


# Exact Z[sqrt(3)] arithmetic: (a, b) represents a + b*sqrt(3)
def q_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q_mul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q_scale(k, x):
    return (k * x[0], k * x[1])


PERMS3 = (
    (0, 1, 2),  # 0: e
    (1, 0, 2),  # 1: (12)
    (2, 1, 0),  # 2: (13)
    (0, 2, 1),  # 3: (23)
    (1, 2, 0),  # 4: (123)
    (2, 0, 1),  # 5: (132)
)

SIGMA_Z7 = (0, 1, 0, 0, 5, 2, 3)


def perm_mat(p):
    m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for j, pj in enumerate(p):
        m[pj][j] = 1
    return m


def mat_mul_int(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_T_int(a):
    n = len(a)
    return [[a[j][i] for j in range(n)] for i in range(n)]


def test_z7_exact_matrices():
    n = 7
    pms = [perm_mat(PERMS3[idx]) for idx in SIGMA_Z7]
    # Scaled orthonormal basis of V: f1 = sqrt(6)*e1 = (sqrt(3), -sqrt(3), 0), f2 = sqrt(6)*e2 = (1, 1, -2)
    # and f0 = sqrt(6)*u = (sqrt(2), sqrt(2), sqrt(2))
    f1 = ((0, 1), (0, -1), (0, 0))
    f2 = ((1, 0), (1, 0), (-2, 0))
    f_basis = (f1, f2)
    ones = (1, 1, 1)

    expected_6M = [
        [[(42, 0), (0, 0)], [(0, 0), (42, 0)]],
        [[(-6, 0), (0, 0)], [(0, 12), (6, 0)]],
        [[(-6, 0), (0, -12)], [(0, 0), (6, 0)]],
        [[(12, 0), (0, 6)], [(0, -6), (-12, 0)]],
        [[(12, 0), (0, -6)], [(0, 6), (-12, 0)]],
        [[(-6, 0), (0, 0)], [(0, -12), (6, 0)]],
        [[(-6, 0), (0, 12)], [(0, 0), (6, 0)]],
    ]

    for d in range(n):
        sd = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for x in range(n):
            prod = mat_mul_int(mat_T_int(pms[x]), pms[(x - d) % n])
            for i in range(3):
                for j in range(3):
                    sd[i][j] += prod[i][j]
        # Verify u = (1,1,1)/sqrt(3) is an eigenvector with eigenvalue 7, and orthogonal to V
        su = [sum(sd[i][j] * ones[j] for j in range(3)) for i in range(3)]
        assert su == [7, 7, 7], f"S_{d} u != 7u: {su}"
        # Since S_d^T = S_{-d}, check ones^T S_d = [7,7,7] as well (gives <u|S_d|e_j>=0)
        us = [sum(ones[i] * sd[i][j] for i in range(3)) for j in range(3)]
        assert us == [7, 7, 7], f"u^T S_{d} != 7u^T: {us}"
        # Compute 6*M_d = F^T S_d F in Z[sqrt(3)]
        m6 = []
        for r in range(2):
            row = []
            for c in range(2):
                acc = (0, 0)
                for i in range(3):
                    for j in range(3):
                        acc = q_add(acc, q_mul(q_mul(f_basis[r][i], (sd[i][j], 0)), f_basis[c][j]))
                row.append(acc)
            m6.append(row)
        assert m6 == expected_6M[d], f"d={d}: got {m6}, expected {expected_6M[d]}"
        tr = q_add(m6[0][0], m6[1][1])
        if d == 0:
            assert tr == (84, 0)  # 6 * 14 = 84
        else:
            assert tr == (0, 0)
    # Check 6 * M_d matches exact M_d entries multiplied by 6
    # Verify M_4 = M_3^T, M_5 = M_2^T, M_6 = M_1^T
    for d in (1, 2, 3):
        a = expected_6M[d]
        b = expected_6M[7 - d]
        assert [[a[j][i] for j in range(2)] for i in range(2)] == b
    # Check equivariance of Z_7 concept class c_a(x) = (x - a) % 7
    for g in range(n):
        for a in range(n):
            for x in range(n):
                assert ((x + g) - (a + g)) % n == (x - a) % n
    # Verify exact Gram matrix K_{a,b} = (1/14) Tr(M_{(b-a)%7}) = delta_{a,b}
    for a in range(n):
        for b in range(n):
            d = (b - a) % n
            tr = q_add(expected_6M[d][0][0], expected_6M[d][1][1])
            assert tr == ((84, 0) if a == b else (0, 0))
    print("test_z7_exact_matrices PASS: all 7 M_d matrices & K = I_7 verified exactly in Z[sqrt(3)]")


def test_exact_separation_bound():
    """Verify 7*G_d formula, diagonal sum-of-squares identity, and 356/357 bound."""
    # Exact matrices M_d (from test_z7_exact_matrices, divided by 6)
    M = {
        1: [[(-1, 0), (0, 0)], [(0, 2), (1, 0)]],
        2: [[(-1, 0), (0, -2)], [(0, 0), (1, 0)]],
        3: [[(2, 0), (0, 1)], [(0, -1), (-2, 0)]],
    }
    # For arbitrary integer (t, sx, sy, sz), compute 2*Tr(rho_V M_d) = Tr((wI + sx*X + sy*Y + sz*Z) M_d)
    # Represent complex Z[sqrt(3)] as (real_pair, imag_pair)
    def c_add(u, v):
        return (q_add(u[0], v[0]), q_add(u[1], v[1]))

    def c_mul(u, v):
        return (
            q_sub(q_mul(u[0], v[0]), q_mul(u[1], v[1])),
            q_add(q_mul(u[0], v[1]), q_mul(u[1], v[0])),
        )

    def c_norm2(u):
        return q_add(q_mul(u[0], u[0]), q_mul(u[1], u[1]))

    # Check on a grid of integer tuples (t, w, sx, sy, sz) that 49*(|G_1|^2+|G_2|^2+|G_3|^2)
    # equals 147*t^2 + 6*sx^2 + 9*sy^2 + 6*sz^2 identically!
    expected_7Gd = {
        1: lambda t, sx, sy, sz: ((7 * t - sz, sx), (0, -sy)),
        2: lambda t, sx, sy, sz: ((7 * t - sz, -sx), (0, -sy)),
        3: lambda t, sx, sy, sz: ((7 * t + 2 * sz, 0), (0, sy)),
    }
    for t in (-2, 0, 1, 3):
        w = 5 - t
        for sx in (-2, 0, 1):
            for sy in (-1, 0, 2):
                for sz in (-2, 1, 3):
                    # 2*rho_V = [[w+sz, sx - i*sy], [sx + i*sy, w - sz]]
                    rho2 = [
                        [((w + sz, 0), (0, 0)), ((sx, 0), (-sy, 0))],
                        [((sx, 0), (sy, 0)), ((w - sz, 0), (0, 0))],
                    ]
                    sq_sum = (0, 0)
                    for d in (1, 2, 3):
                        tr2 = ((0, 0), (0, 0))
                        for i in range(2):
                            for j in range(2):
                                tr2 = c_add(tr2, c_mul(rho2[i][j], (M[d][j][i], (0, 0))))
                        # tr2 must be divisible by 2
                        assert tr2[0][0] % 2 == 0 and tr2[0][1] % 2 == 0
                        assert tr2[1][0] % 2 == 0 and tr2[1][1] % 2 == 0
                        # Compare 2*(7*G_d) = 14*t + tr2 against 2 * expected_7Gd[d]
                        want2 = (q_scale(2, expected_7Gd[d](t, sx, sy, sz)[0]),
                                 q_scale(2, expected_7Gd[d](t, sx, sy, sz)[1]))
                        got2 = c_add(((14 * t, 0), (0, 0)), tr2)
                        assert got2 == want2, f"Mismatch d={d}: got2={got2} want2={want2}"
                        sq_sum = q_add(sq_sum, c_norm2(expected_7Gd[d](t, sx, sy, sz)))
                    assert sq_sum == (147 * t * t + 6 * sx * sx + 9 * sy * sy + 6 * sz * sz, 0)

    # Verify completing-the-square identity scaled by 51*51 = 2601 (zero division!)
    # 2601 * (147*t^2 + 6*(1-t)^2) == 153 * (51*t - 2)^2 + 153 * 98
    for t_num in range(-10, 21):
        for t_den in (1, 3, 7, 51):
            # Scale t = t_num / t_den by t_den^2
            lhs = 2601 * (147 * t_num * t_num + 6 * (t_den - t_num) * (t_den - t_num))
            rhs = 153 * (51 * t_num - 2 * t_den) * (51 * t_num - 2 * t_den) + 153 * 98 * t_den * t_den
            assert lhs == rhs
    # Verify exact reduced constants:
    # 153 * 98 == 2601 * 98 / 17, i.e., 17 * 153 == 2601
    assert 17 * 153 == 2601
    # 3 * 17 * 49 * 2 == 98 * 51
    assert 98 * 51 == 3 * 17 * 49 * 2
    # 1 - 2/51 = 49/51, and 49/51 < (50/51)^2 <=> 49*51 < 50*50
    assert 51 - 2 == 49
    assert 49 * 51 == 2499
    assert 50 * 50 == 2500
    assert 49 * 51 < 50 * 50
    # 1 - (1 - 50/51)/7 = 356/357
    assert 7 * 51 == 357
    assert 357 - 1 == 356
    # Check Helstrom Frobenius identity: Tr(T^2) = 2*(1 - |G|^2) for T = |v0><v0| - |v1><v1|
    # (for any |v0>=(1,0), |v1>=(c,s) with c^2+s^2=1)
    for c, s in ((3, 4), (5, 12), (8, 15), (7, 24)):
        r2 = c * c + s * s
        # Scaled by r2: T = [[r2 - c^2, -c*s], [-c*s, -s^2]]
        t00, t01, t11 = r2 - c * c, -c * s, -s * s
        assert t00 + t11 == 0
        det = t00 * t11 - t01 * t01
        assert det == -(r2 * s * s)  # eigenvalues are +- sqrt(r2^2 - c^2*r2) = +- r2 * s
    print("test_exact_separation_bound PASS: exact polynomial & integer bound 356/357 < 1 verified")


def test_transitive_averaging():
    """Verify (1/|G|) sum_g rho_{g^{-1}y} = (1/|X|) sum_x rho_x on regular Z_7 and non-regular S_3."""
    # Regular Z_7
    weights = [11, 2, 0, 5, 13, 1, 7]
    total = sum(weights)
    for y in range(7):
        s = sum(weights[(y - g) % 7] for g in range(7))
        assert s == total  # |G|/|X| = 1
    # Non-regular S_3 acting transitively on {0, 1, 2} (|G|=6, |X|=3, stabilizer size 2)
    def inv(p):
        res = [0, 0, 0]
        for i, pi in enumerate(p):
            res[pi] = i
        return res
    weights3 = [3, 17, 29]
    total3 = sum(weights3)
    for y in range(3):
        s = sum(weights3[inv(p)[y]] for p in PERMS3)
        assert s == 2 * total3  # |G|/|X| = 6/3 = 2
    # Also check stabilizer size directly for every pair (x, y)
    for x in range(3):
        for y in range(3):
            cnt = sum(1 for p in PERMS3 if inv(p)[y] == x)
            assert cnt == 2
    print("test_transitive_averaging PASS: Z_7 (regular) and S_3 (non-regular) averaging exact")


def test_model_c_refutation():
    """Exact verification of Theorem 2(3): zero-ancilla C^14 x C^r refutation for r=3 and r=4."""
    n = 7
    # Check distinctness of concepts c_a(x, k) = (x - a) % 7 on X = Z_7 x Z_2
    concepts = [tuple((x - a) % n for x in range(n) for _ in range(2)) for a in range(n)]
    assert len(set(concepts)) == n
    # Check transitivity of G = Z_7 x Z_2 on X and C, and equivariance ((g,b).c_a)((g,b).(x,k)) = c_a(x,k)
    for g in range(n):
        for b in (0, 1):
            for a in range(n):
                for x in range(n):
                    for k in (0, 1):
                        assert ((x + g) % n - (a + g) % n) % n == (x - a) % n
                        assert ((k + b) % 2) in (0, 1)
    for x1 in range(n):
        for k1 in (0, 1):
            hits = sum(1 for g in range(n) for b in (0, 1) if (g % n, b % 2) == (x1, k1))
            assert hits == 1
    for a1 in range(n):
        hits = sum(1 for g in range(n) for b in (0, 1) if g % n == a1)
        assert hits == 2

    # Scaled orthonormal vectors in Z[sqrt(3)]^3: f1 = sqrt(6)*e1, f2 = sqrt(6)*e2
    f1 = ((0, 1), (0, -1), (0, 0))
    f2 = ((1, 0), (1, 0), (-2, 0))
    # Embed S_3 into S_r for r = 3 and r = 4 (fixing coordinate 3)
    for r in (3, 4):
        perms_r = [PERMS3[idx] + tuple(range(3, r)) for idx in SIGMA_Z7]
        f1_r = f1 + ((0, 0),) * (r - 3)
        f2_r = f2 + ((0, 0),) * (r - 3)
        # Verify <f_i, f_j> = 6 * delta_{i, j}
        for fi, fj, want in ((f1_r, f1_r, (6, 0)), (f2_r, f2_r, (6, 0)), (f1_r, f2_r, (0, 0))):
            ip = (0, 0)
            for t in range(r):
                ip = q_add(ip, q_mul(fi[t], fj[t]))
            assert ip == want
        # Build scaled output vectors v_a = sqrt(84) * O(c_a)|Phi> in Z[sqrt(3)]^(14*r)
        # |x, 0> carries f1_r and |x, 1> carries f2_r; P(sigma) sends |t> -> |sigma(t)>
        outputs = []
        for a in range(n):
            vec = []
            for x in range(n):
                p = perms_r[(x - a) % n]
                for fvec in (f1_r, f2_r):
                    out_block = [(0, 0)] * r
                    for t in range(r):
                        out_block[p[t]] = fvec[t]
                    vec.extend(out_block)
            assert len(vec) == 14 * r
            outputs.append(vec)
        # Verify exact Gram matrix <v_a | v_b> = 84 * delta_{a, b} (so K = I_7, P_opt = 1)
        for a in range(n):
            for b in range(n):
                ip = (0, 0)
                for idx in range(14 * r):
                    ip = q_add(ip, q_mul(outputs[a][idx], outputs[b][idx]))
                assert ip == ((84, 0) if a == b else (0, 0)), f"r={r} ({a},{b}): {ip}"
        # Verify equal-superposition Gram operator S_d^(r) splits as S_d (+) 7*I_{r-3}
        if r == 4:
            pms4 = []
            for p in perms_r:
                m = [[0] * 4 for _ in range(4)]
                for j, pj in enumerate(p):
                    m[pj][j] = 1
                pms4.append(m)
            for d in range(n):
                sd4 = [[0] * 4 for _ in range(4)]
                for x in range(n):
                    prod = mat_mul_int(mat_T_int(pms4[x]), pms4[(x - d) % n])
                    for i in range(4):
                        for j in range(4):
                            sd4[i][j] += prod[i][j]
                assert sd4[3] == [0, 0, 0, 7]
                assert [sd4[i][3] for i in range(4)] == [0, 0, 0, 7]
                # Also verify 14 * (1/14 sum_{x,k} P_a^T P_b) = 2 * S_{(b-a)%7}^(4)
                for a in range(n):
                    b = (a + d) % n
                    acc = [[0] * 4 for _ in range(4)]
                    for x in range(n):
                        for _ in (0, 1):
                            prod = mat_mul_int(mat_T_int(pms4[(x - a) % n]), pms4[(x - b) % n])
                            for i in range(4):
                                for j in range(4):
                                    acc[i][j] += prod[i][j]
                    assert acc == [[2 * sd4[i][j] for j in range(4)] for i in range(4)]
    print("test_model_c_refutation PASS: Z_7 x Z_2 zero-ancilla K = I_7 (r=3,4) & S_d^(4) = S_d (+) 7I_1 verified")


def main():
    test_z7_exact_matrices()
    test_exact_separation_bound()
    test_transitive_averaging()
    test_model_c_refutation()
    print("ALL VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
