"""Zero-float, pure-stdlib verifier for the disproof of Porta Mana's Conjecture 2
(arXiv:1105.3238v1, Chapter 4, conj:ep) via the rhombic dodecahedron RD (14 vertices)
and the 11-simplex Delta_11 (12 vertices).

Runs strictly with integer arithmetic (zero float, zero complex, zero ast.Div, zero pow).
"""

import ast
import inspect
import sys

# 14 vertices of the rhombic dodecahedron RD = conv(V) subset R^3
V_RD = [
    (-1, -1, -1),
    (-1, -1, 1),
    (-1, 1, -1),
    (-1, 1, 1),
    (1, -1, -1),
    (1, -1, 1),
    (1, 1, -1),
    (1, 1, 1),
    (2, 0, 0),
    (-2, 0, 0),
    (0, 2, 0),
    (0, -2, 0),
    (0, 0, 2),
    (0, 0, -2),
]

# 12 x 6 binary matrix A defining the simplicial refinement from Delta_11
A = [
    (0, 0, 0, 0, 0, 0),  # e_1
    (0, 0, 0, 0, 1, 1),  # e_2
    (0, 0, 0, 1, 0, 1),  # e_3
    (0, 0, 1, 0, 1, 0),  # e_4
    (0, 1, 0, 0, 0, 0),  # e_5
    (0, 1, 1, 1, 0, 0),  # e_6
    (1, 0, 0, 0, 1, 1),  # e_7
    (1, 0, 1, 1, 1, 1),  # e_8
    (1, 1, 0, 1, 0, 1),  # e_9
    (1, 1, 1, 0, 1, 0),  # e_10
    (1, 1, 1, 1, 0, 0),  # e_11
    (1, 1, 1, 1, 1, 1),  # e_12
]

# 1-indexed pairs (r, s) such that p^(v) = (e_r + e_s) / 2 maps to v
PAIRS = [
    (3, 5),    # (-1, -1, -1)
    (4, 5),    # (-1, -1,  1)
    (3, 7),    # (-1,  1, -1)
    (4, 7),    # (-1,  1,  1)
    (6, 9),    # ( 1, -1, -1)
    (6, 10),   # ( 1, -1,  1)
    (8, 9),    # ( 1,  1, -1)
    (8, 10),   # ( 1,  1,  1)
    (11, 12),  # ( 2,  0,  0)
    (1, 2),    # (-2,  0,  0)
    (7, 8),    # ( 0,  2,  0)
    (5, 6),    # ( 0, -2,  0)
    (4, 10),   # ( 0,  0,  2)
    (3, 9),    # ( 0,  0, -2)
]

# Coefficients (a, b, c, d) representing 4 * w(x,y,z) = a*x + b*y + c*z + d
EXT_FORMS_4 = [
    (0, 0, 0, 0),
    (0, 0, 0, 4),
    (1, 1, 0, 2),
    (1, -1, 0, 2),
    (1, 0, 1, 2),
    (1, 0, -1, 2),
    (0, 1, 1, 2),
    (0, 1, -1, 2),
    (-1, -1, 0, 2),
    (-1, 1, 0, 2),
    (-1, 0, -1, 2),
    (-1, 0, 1, 2),
    (0, -1, -1, 2),
    (0, -1, 1, 2),
]


def four_iota(v):
    x, y, z = v
    return (2 + x + y, 2 + x - y, 2 + x + z, 2 + x - z, 2 + y + z, 2 + y - z)


def two_pi_of_four_u(u4):
    # Given u4 = 4*u, returns 4*pi(u) = (8*(u1+u2-1), 8*(u1-u2), 8*(u3-u4))
    # = (2*(u4_1 + u4_2 - 4), 2*(u4_1 - u4_2), 2*(u4_3 - u4_4))
    return (2 * (u4[0] + u4[1] - 4), 2 * (u4[0] - u4[1]), 2 * (u4[2] - u4[3]))


def det_int(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    # Bareiss fraction-free exact integer determinant
    m = [list(row) for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = -1
            for i in range(k + 1, n):
                if m[i][k] != 0:
                    swap = i
                    break
            if swap == -1:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        pivot = m[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * pivot - m[i][k] * m[k][j]) // prev_pivot
            m[i][k] = 0
        prev_pivot = pivot
    return sign * m[n - 1][n - 1]


def check_suite_1_rd():
    assert len(V_RD) == 14
    assert len(set(V_RD)) == 14
    # Every vertex satisfies |x|+|y|<=2, |x|+|z|<=2, |y|+|z|<=2
    for x, y, z in V_RD:
        assert abs(x) + abs(y) <= 2
        assert abs(x) + abs(z) <= 2
        assert abs(y) + abs(z) <= 2
    # Each vertex uniquely maximizes a linear functional over V_RD
    for v in V_RD:
        vx, vy, vz = v
        if abs(vx) == 2 or abs(vy) == 2 or abs(vz) == 2:
            func = v
        else:
            func = v
        vals = [func[0] * x + func[1] * y + func[2] * z for x, y, z in V_RD]
        mx = max(vals)
        winners = [V_RD[i] for i, val in enumerate(vals) if val == mx]
        assert winners == [v], (v, winners)
    # 3D affine span check
    mat3 = [(V_RD[8][0] - 0, V_RD[8][1], V_RD[8][2]),
            (V_RD[10][0], V_RD[10][1], V_RD[10][2]),
            (V_RD[12][0], V_RD[12][1], V_RD[12][2])]
    assert det_int(mat3) == 8
    print("Suite 1 PASS: RD has 14 strictly extreme points and dimension 3")


def check_suite_2_forms():
    assert len(EXT_FORMS_4) == 14
    assert len(set(EXT_FORMS_4)) == 14
    # Every generator lies in [0, 1] on all 14 vertices of RD (0 <= 4*w(v) <= 4)
    for a, b, c, d in EXT_FORMS_4:
        for x, y, z in V_RD:
            val = a * x + b * y + c * z + d
            assert 0 <= val <= 4, (a, b, c, d, x, y, z, val)
    # Verify exact correspondence with 0, 1, iota_j, 1 - iota_j
    assert EXT_FORMS_4[0] == (0, 0, 0, 0)
    assert EXT_FORMS_4[1] == (0, 0, 0, 4)
    for j in range(6):
        w = EXT_FORMS_4[2 + j]
        wc = EXT_FORMS_4[8 + j]
        assert (w[0] + wc[0], w[1] + wc[1], w[2] + wc[2], w[3] + wc[3]) == (0, 0, 0, 4)
        for v in V_RD:
            assert w[0] * v[0] + w[1] * v[1] + w[2] * v[2] + w[3] == four_iota(v)[j]
    # Check each of the 14 forms is strictly extreme in O_RD via dual separating functional
    # Using sum_{v in V_RD} s_v * 4*w(v) uniquely maximized over EXT_FORMS_4
    for idx, f0 in enumerate(EXT_FORMS_4):
        # Compute functional (4*f0) . (a,b,c,d - (0,0,0,2)) except for constant 0, 1
        if idx == 0:
            weights = (0, 0, 0, -1)
        elif idx == 1:
            weights = (0, 0, 0, 1)
        else:
            weights = (f0[0], f0[1], f0[2], 0)
        scores = [sum(weights[k] * f[k] for k in range(4)) for f in EXT_FORMS_4]
        mx = max(scores)
        winners = [i for i, sc in enumerate(scores) if sc == mx]
        assert winners == [idx], (idx, winners)
    print("Suite 2 PASS: All 14 generators of O_RD lie in [0,1] and are strictly extreme")


def check_suite_3_refinement():
    assert len(A) == 12
    assert len(set(A)) == 12
    assert len(A) < len(V_RD)
    # Binary entries and complement symmetry
    for t in range(12):
        assert len(A[t]) == 6
        for j in range(6):
            assert A[t][j] in (0, 1)
            assert A[t][j] + A[11 - t][j] == 1
    # Check left inverse pi o iota = id on all 14 vertices (scaled by 4)
    for v in V_RD:
        assert two_pi_of_four_u(four_iota(v)) == (4 * v[0], 4 * v[1], 4 * v[2])
    # Check f(p^(v)) = v: 2*(a_r + a_s) = 4*iota(v)
    assert len(PAIRS) == 14
    for i, (r, s) in enumerate(PAIRS):
        assert 1 <= r <= 12 and 1 <= s <= 12 and r != s
        lhs = tuple(2 * (A[r - 1][j] + A[s - 1][j]) for j in range(6))
        rhs = four_iota(V_RD[i])
        assert lhs == rhs, (i, r, s, lhs, rhs)
    # Verify exact column identity c_3 + c_6 == c_4 + c_5 and matching iota_3 + iota_6 == iota_4 + iota_5
    for t in range(12):
        assert A[t][2] + A[t][5] == A[t][3] + A[t][4], (t, A[t])
    for v in V_RD:
        fi = four_iota(v)
        assert fi[2] + fi[5] == fi[3] + fi[4], (v, fi)
    # Check rank([1_12, c_1, ..., c_5]) == 6 via exact 6x6 Bareiss determinant
    m_full = [(1,) + A[t][:5] for t in range(12)]
    found_nonzero = False
    for r0 in range(12):
        for r1 in range(r0 + 1, 12):
            for r2 in range(r1 + 1, 12):
                for r3 in range(r2 + 1, 12):
                    for r4 in range(r3 + 1, 12):
                        for r5 in range(r4 + 1, 12):
                            d = det_int([m_full[r0], m_full[r1], m_full[r2], m_full[r3], m_full[r4], m_full[r5]])
                            if d != 0:
                                found_nonzero = True
                                print("  6x6 minor", (r0, r1, r2, r3, r4, r5), "det =", d)
                                break
                        if found_nonzero: break
                    if found_nonzero: break
                if found_nonzero: break
            if found_nonzero: break
        if found_nonzero: break
    assert found_nonzero, "rank([1, c1..c5]) < 6!"
    # Check exact compatibility on all 14 x 14 pairs (p^(v), omega_m):
    # 2 * (omega_m . (e_r + e_s)) == 4 * (g(omega_m) . v)
    omegas = [
        (0,) * 12,
        (1,) * 12,
    ]
    for j in range(6):
        omegas.append(tuple(A[t][j] for t in range(12)))
    for j in range(6):
        omegas.append(tuple(1 - A[t][j] for t in range(12)))
    assert len(omegas) == 14
    for m, om in enumerate(omegas):
        assert all(x in (0, 1) for x in om)
        fa, fb, fc, fd = EXT_FORMS_4[m]
        for i, (r, s) in enumerate(PAIRS):
            vx, vy, vz = V_RD[i]
            lhs = 2 * (om[r - 1] + om[s - 1])
            rhs = fa * vx + fb * vy + fc * vz + fd
            assert lhs == rhs, (m, i, lhs, rhs)
            assert 0 <= lhs <= 4
    # Check no pure vertex e_t of Delta_11 lies in D_f (i.e., pi(a_t) violates RD or iota(pi(a_t)) != a_t)
    for t in range(12):
        u4 = tuple(4 * x for x in A[t])
        v4 = two_pi_of_four_u(u4)
        # Either iota(v4/4) != a_t OR v4/4 outside RD
        in_slice = (four_iota_scaled(v4) == tuple(4 * u for u in u4))
        in_rd = (abs(v4[0]) + abs(v4[1]) <= 8 and abs(v4[0]) + abs(v4[2]) <= 8 and abs(v4[1]) + abs(v4[2]) <= 8)
        assert not (in_slice and in_rd), (t, A[t], v4)
    print("Suite 3 PASS: 12-vertex simplicial refinement satisfies Conditions I-IV and 12 < 14")


def four_iota_scaled(v4):
    x4, y4, z4 = v4
    return (8 + x4 + y4, 8 + x4 - y4, 8 + x4 + z4, 8 + x4 - z4, 8 + y4 + z4, 8 + y4 - z4)


def check_suite_4_ast_purity():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"forbidden literal {node.value!r}"
        if isinstance(node, ast.Div):
            raise AssertionError("forbidden ast.Div")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("float", "complex", "pow"), f"forbidden call {node.func.id}"
        if isinstance(node, ast.Pow):
            raise AssertionError("forbidden ast.Pow")
    print("Suite 4 PASS: AST purity audit clean (zero float/complex/Div/Pow)")


def main():
    check_suite_1_rd()
    check_suite_2_forms()
    check_suite_3_refinement()
    check_suite_4_ast_purity()
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    main()
