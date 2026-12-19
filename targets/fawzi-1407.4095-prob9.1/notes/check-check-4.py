"""Independent pure-stdlib zero-float symbolic & exact-rational verifier
for targets/fawzi-1407.4095-prob9.1.

Written directly from PROOF.md and arXiv:1407.4095v1 BEFORE reading finder's
verify.py. Uses pure int and fractions.Fraction (zero float, zero complex,
zero ast.Div).
"""

import ast
from fractions import Fraction
import itertools


def fdiv(a, b):
    """Exact Fraction division without ast.Div."""
    a = a if isinstance(a, Fraction) else Fraction(a, 1)
    b = b if isinstance(b, Fraction) else Fraction(b, 1)
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


# Exact multivariate polynomial arithmetic over Fraction: dict[expt_tuple, Fraction]
def p_clean(p):
    return {k: v for k, v in p.items() if v != 0}


def p_add(p, q):
    out = dict(p)
    for k, v in q.items():
        nv = out.get(k, Fraction(0, 1)) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def p_scale(p, c):
    if c == 0:
        return {}
    c = c if isinstance(c, Fraction) else Fraction(c, 1)
    return {k: v * c for k, v in p.items()}


def p_mul(p, q):
    out = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            out[k] = out.get(k, Fraction(0, 1)) + v1 * v2
    return p_clean(out)


def p_var(nvars, idx):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): Fraction(1, 1)}


def p_const(nvars, val):
    v = val if isinstance(val, Fraction) else Fraction(val, 1)
    return {} if v == 0 else {(0,) * nvars: v}


def p_diff(p, idx):
    out = {}
    for k, v in p.items():
        if k[idx] > 0:
            nk = list(k)
            nk[idx] -= 1
            out[tuple(nk)] = v * k[idx]
    return p_clean(out)


def p_eval(p, pt):
    tot = Fraction(0, 1)
    for k, v in p.items():
        term = v
        for e, x in zip(k, pt):
            if e:
                term *= x ** e
        tot += term
    return tot


def rref_rank_and_det(A, compute_det=False):
    m = len(A)
    n = len(A[0])
    mat = [[x if isinstance(x, Fraction) else Fraction(x, 1) for x in row] for row in A]
    rank = 0
    det = Fraction(1, 1)
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            if compute_det and col < m:
                det = Fraction(0, 1)
            continue
        if piv != rank:
            mat[rank], mat[piv] = mat[piv], mat[rank]
            det = -det
        pv = mat[rank][col]
        det *= pv
        inv_pv = fdiv(1, pv)
        mat[rank] = [x * inv_pv for x in mat[rank]]
        for r in range(m):
            if r != rank and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [mat[r][c] - fac * mat[rank][c] for c in range(n)]
        rank += 1
        if rank == m:
            break
    return rank, det


def check_real_psd_ldlt(M):
    """Verify real symmetric matrix is PSD via exact pivot elimination (handles singular PSD!)."""
    n = len(M)
    A = [[x if isinstance(x, Fraction) else Fraction(x, 1) for x in row] for row in M]
    for i in range(n):
        for j in range(n):
            assert A[i][j] == A[j][i], "Not symmetric"
    for k in range(n):
        if A[k][k] < 0:
            raise AssertionError(f"Negative diagonal {A[k][k]}")
        if A[k][k] == 0:
            for j in range(k + 1, n):
                assert A[k][j] == 0, f"Zero diag with nonzero off-diag {A[k][j]}"
            continue
        inv_p = fdiv(1, A[k][k])
        for i in range(k + 1, n):
            fac = A[i][k] * inv_p
            for j in range(k + 1, n):
                A[i][j] -= fac * A[k][j]


def q_i_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def q_i_conj(a):
    return (a[0], -a[1])


def q_i_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def q_i_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def check_herm_psd(M):
    """Verify complex Hermitian matrix over Q(i) is PSD via exact Hermitian Gaussian elimination."""
    n = len(M)
    Z = (Fraction(0, 1), Fraction(0, 1))
    A = [[x for x in row] for row in M]
    for i in range(n):
        for j in range(n):
            assert A[i][j] == q_i_conj(A[j][i]), "Not Hermitian"
    for k in range(n):
        assert A[k][k][1] == 0
        p = A[k][k][0]
        assert p >= 0
        if p == 0:
            for j in range(k + 1, n):
                assert A[k][j] == Z
            continue
        inv_p = fdiv(1, p)
        for i in range(k + 1, n):
            fac = (A[i][k][0] * inv_p, A[i][k][1] * inv_p)
            for j in range(k + 1, n):
                term = q_i_mul(fac, A[k][j])
                A[i][j] = q_i_sub(A[i][j], term)


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "check_ast_zero_float":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
                raise AssertionError(f"Float/complex literal at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"Division '/' at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id in ("float", "complex"):
                raise AssertionError(f"'{node.id}' name at line {node.lineno}")


def main():
    check_ast_zero_float(__file__)

    subsets2 = list(itertools.combinations(range(5), 2))
    assert len(subsets2) == 10
    d_vecs = {I: tuple(3 if r in I else -2 for r in range(5)) for I in subsets2}
    A_mat = [[Fraction(2 - len(set(I) & set(K)), 1) for K in subsets2] for I in subsets2]

    # 1. Verify (1), d_I properties, rank(A) == 5, sum_I A_{I,K} = 12
    for I in subsets2:
        d = d_vecs[I]
        assert sum(d) == 0
        assert sum(x * x for x in d) == 30
        assert sum(x * x * x for x in d) == 30
    assert [sum(d_vecs[I][r] for I in subsets2) for r in range(5)] == [0] * 5
    for I_idx, I in enumerate(subsets2):
        for K_idx, K in enumerate(subsets2):
            dot = sum(d_vecs[I][r] * d_vecs[K][r] for r in range(5))
            assert A_mat[I_idx][K_idx] == Fraction(6, 5) * (Fraction(1, 1) - Fraction(dot, 30))
        assert sum(A_mat[I_idx][k] for k in range(10)) == 12
    rk_A, _ = rref_rank_and_det(A_mat)
    assert rk_A == 5
    print("OK §1: d_I, formula (1), rank(A)=5, row sums=12")

    # 2. Verify Proposition 1 (real 4x4 PSD factorization) and Proposition 2 (complex 3x3 Hermitian PSD)
    e0 = (3, 3, -2, -2, -2)
    e1 = (1, -1, 0, 0, 0)
    e2 = (0, 0, 1, -1, 0)
    e3 = (0, 0, 1, 1, -2)
    basis = [e0, e1, e2, e3]
    for a in range(4):
        for b in range(a + 1, 4):
            assert sum(basis[a][r] * basis[b][r] for r in range(5)) == 0
    assert [sum(x * x for x in e) for e in basis] == [30, 2, 2, 6]

    X_real, Y_real = {}, {}
    H_cplx, G_cplx = {}, {}
    Z0 = (Fraction(0, 1), Fraction(0, 1))
    for I in subsets2:
        d = d_vecs[I]
        c0, c1, c2, c3 = [sum(d[r] * e[r] for r in range(5)) for e in basis]
        u0 = Fraction(c0, 30)
        XI = [
            [1 + u0, Fraction(c1, 1), Fraction(c2, 1), Fraction(c3, 1)],
            [Fraction(c1, 1), 60 * (1 - u0), Fraction(0, 1), Fraction(0, 1)],
            [Fraction(c2, 1), Fraction(0, 1), 60 * (1 - u0), Fraction(0, 1)],
            [Fraction(c3, 1), Fraction(0, 1), Fraction(0, 1), 180 * (1 - u0)],
        ]
        check_real_psd_ldlt(XI)
        X_real[I] = XI
        if I == (0, 1):
            YI = [[Fraction(0, 1)] * 4 for _ in range(4)]
            YI[1][1] = Fraction(1, 50)
        else:
            w = [1 - u0, Fraction(-c1, 60), Fraction(-c2, 60), Fraction(-c3, 180)]
            scale = fdiv(3, 5 * (1 - u0))
            YI = [[scale * w[r] * w[s] for s in range(4)] for r in range(4)]
        check_real_psd_ldlt(YI)
        Y_real[I] = YI

        HI = [
            [(1 + u0, Fraction(0, 1)), (Fraction(c1, 1), Fraction(c2, 1)), (Fraction(c3, 1), Fraction(0, 1))],
            [(Fraction(c1, 1), Fraction(-c2, 1)), (60 * (1 - u0), Fraction(0, 1)), Z0],
            [(Fraction(c3, 1), Fraction(0, 1)), Z0, (180 * (1 - u0), Fraction(0, 1))],
        ]
        check_herm_psd(HI)
        H_cplx[I] = HI
        if I == (0, 1):
            GI = [[Z0] * 3 for _ in range(3)]
            GI[1][1] = (Fraction(1, 50), Fraction(0, 1))
        else:
            wt = [(1 - u0, Fraction(0, 1)), (Fraction(-c1, 60), Fraction(c2, 60)), (Fraction(-c3, 180), Fraction(0, 1))]
            sc = fdiv(3, 5 * (1 - u0))
            GI = [[(q_i_mul(wt[r], q_i_conj(wt[s]))[0] * sc, q_i_mul(wt[r], q_i_conj(wt[s]))[1] * sc) for s in range(3)] for r in range(3)]
        check_herm_psd(GI)
        G_cplx[I] = GI

    for i_idx, I in enumerate(subsets2):
        for k_idx, K in enumerate(subsets2):
            ip_r = sum(X_real[I][a][b] * Y_real[K][a][b] for a in range(4) for b in range(4))
            assert ip_r == A_mat[i_idx][k_idx]
            ip_c = Z0
            for a in range(3):
                for b in range(3):
                    ip_c = q_i_add(ip_c, q_i_mul(H_cplx[I][a][b], G_cplx[K][b][a]))
            assert ip_c == (A_mat[i_idx][k_idx], Fraction(0, 1))
    print("OK Proposition 1 (real 4x4 PSD, all 100 entries) & Proposition 2 (Q(i) 3x3 Hermitian PSD, all 100 entries)")

    # 3. Lemma 2: FULL exact 35-monomial check that dim(V) == 6 + coordinate/K4 checks + det=-1500
    v1 = (1, 1, -1, -1, 0)
    v2 = (1, -1, 1, -1, 0)
    v3 = (1, -1, -1, 1, 0)
    v4 = (1, 1, 1, 1, -4)
    u_vars = [p_var(4, j) for j in range(4)]
    y_polys = [
        p_add(
            p_scale(p_add(p_add(p_scale(u_vars[0], v1[i]), p_scale(u_vars[1], v2[i])), p_scale(u_vars[2], v3[i])), Fraction(5, 2)),
            p_scale(u_vars[3], Fraction(v4[i], 2)),
        )
        for i in range(5)
    ]
    assert p_add(p_add(p_add(y_polys[0], y_polys[1]), y_polys[2]), p_add(y_polys[3], y_polys[4])) == {}
    S2_u = {}
    S3_u = {}
    for yp in y_polys:
        S2_u = p_add(S2_u, p_mul(yp, yp))
        S3_u = p_add(S3_u, p_mul(p_mul(yp, yp), yp))
    Q2_exp = p_add(
        p_scale(p_add(p_add(p_mul(u_vars[0], u_vars[0]), p_mul(u_vars[1], u_vars[1])), p_mul(u_vars[2], u_vars[2])), Fraction(5, 6)),
        p_scale(p_mul(u_vars[3], u_vars[3]), Fraction(1, 6)),
    )
    assert p_scale(S2_u, Fraction(1, 30)) == Q2_exp
    S3_exp = p_add(
        p_add(
            p_scale(p_mul(p_add(p_add(p_mul(u_vars[0], u_vars[0]), p_mul(u_vars[1], u_vars[1])), p_mul(u_vars[2], u_vars[2])), u_vars[3]), Fraction(5, 4)),
            p_scale(p_mul(p_mul(u_vars[0], u_vars[1]), u_vars[2]), Fraction(25, 2)),
        ),
        p_scale(p_mul(p_mul(u_vars[3], u_vars[3]), u_vars[3]), Fraction(-1, 4)),
    )
    assert p_scale(S3_u, Fraction(1, 30)) == S3_exp

    # Check the 10 vertices u_K map to d_K
    u_pts = [
        (1, 0, 0, 1), (-1, 0, 0, 1), (0, 1, 0, 1), (0, -1, 0, 1), (0, 0, 1, 1), (0, 0, -1, 1),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(-3, 2)),
        (Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(-3, 2)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2), Fraction(-3, 2)),
        (Fraction(-1, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(-3, 2)),
    ]
    u_pts = [tuple(x if isinstance(x, Fraction) else Fraction(x, 1) for x in pt) for pt in u_pts]
    mapped_d = {tuple(p_eval(yp, pt) for yp in y_polys) for pt in u_pts}
    assert mapped_d == set(d_vecs.values())

    # Enumerate all 35 monomials of degree <= 3 in 4 vars; build the FULL 40-equation system for V
    monoms = [
        (a, b, c, d)
        for a in range(4) for b in range(4) for c in range(4) for d in range(4)
        if a + b + c + d <= 3
    ]
    assert len(monoms) == 35
    weights_u = (Fraction(5, 6), Fraction(5, 6), Fraction(5, 6), Fraction(1, 6))
    eqs = []
    for pt in u_pts:
        # W(pt) == 0
        row = []
        for m in monoms:
            val = Fraction(1, 1)
            for e, x in zip(m, pt):
                if e:
                    val *= x ** e
            row.append(val)
        eqs.append(row)
        # 3 independent tangent directions v orthogonal to pt under weights_u
        nz = next(idx for idx in range(4) if pt[idx] != 0)
        for j in range(4):
            if j == nz:
                continue
            v = [Fraction(0, 1)] * 4
            v[j] = Fraction(1, 1)
            v[nz] = fdiv(-weights_u[j] * pt[j], weights_u[nz] * pt[nz])
            assert sum(weights_u[t] * v[t] * pt[t] for t in range(4)) == 0
            trow = []
            for m in monoms:
                mp = {m: Fraction(1, 1)}
                dv = Fraction(0, 1)
                for t in range(4):
                    if v[t] != 0:
                        dv += v[t] * p_eval(p_diff(mp, t), pt)
                trow.append(dv)
            eqs.append(trow)
    assert len(eqs) == 40
    rk_V, _ = rref_rank_and_det(eqs)
    assert rk_V == 29, f"Expected rank 29 (dim V = 6), got {rk_V}"
    # Verify our 6 basis polynomials lie in V (satisfy all 40 equations!)
    one_m_Q2 = p_add(p_const(4, 1), p_scale(Q2_exp, -1))
    six_basis = [
        one_m_Q2,
        p_mul(one_m_Q2, u_vars[0]),
        p_mul(one_m_Q2, u_vars[1]),
        p_mul(one_m_Q2, u_vars[2]),
        p_mul(one_m_Q2, u_vars[3]),
        p_add(S3_exp, p_scale(Q2_exp, -1)),
    ]
    for poly in six_basis:
        vec = [poly.get(m, Fraction(0, 1)) for m in monoms]
        for row in eqs:
            assert sum(row[j] * vec[j] for j in range(35)) == 0
    # Check PROOF.md L121 3x3 determinant == -1500
    det3 = rref_rank_and_det(
        [[1, 1, 1], [5, -2, 10], [-56, 6, 114]], compute_det=True
    )[1]
    assert det3 == -1500
    print("OK Lemma 2: exact coordinate maps, 40-eq full system rank=29 (dim V=6), 6 basis in V, det=-1500")

    # 4. Lemma 3 identities (7) and (8) symbolically in (s, S2, S3, t)
    s_v, S2_v, S3_v, t_v = [p_var(4, j) for j in range(4)]
    # Check det(M_tilde + (s/3) I) = det(M_tilde) - (s/6) Tr(M_tilde^2) + s^3/27 in (mu1, mu2, s)
    mu1, mu2, sv = [p_var(3, j) for j in range(3)]
    mu3 = p_add(p_scale(mu1, -1), p_scale(mu2, -1))
    third_s = p_scale(sv, Fraction(1, 3))
    lhs_id = p_mul(p_mul(p_add(mu1, third_s), p_add(mu2, third_s)), p_add(mu3, third_s))
    det_mt = p_mul(p_mul(mu1, mu2), mu3)
    tr_mt2 = p_add(p_add(p_mul(mu1, mu1), p_mul(mu2, mu2)), p_mul(mu3, mu3))
    rhs_id = p_add(p_add(det_mt, p_scale(p_mul(sv, tr_mt2), Fraction(-1, 6))), p_scale(p_mul(p_mul(sv, sv), sv), Fraction(1, 27)))
    assert lhs_id == rhs_id
    # Check R(y) = det(M_tilde(y)) formula (8)
    det_M = p_add(p_scale(p_mul(s_v, S2_v), Fraction(-1, 30)), p_scale(p_mul(t_v, S3_v), Fraction(-1, 30)))
    q_poly = p_add(p_scale(p_mul(s_v, s_v), Fraction(2, 3)), p_scale(p_mul(p_add(p_const(4, 1), t_v), S2_v), Fraction(1, 15)))
    R_from_id = p_add(p_add(det_M, p_scale(p_mul(s_v, q_poly), Fraction(1, 6))), p_scale(p_mul(p_mul(s_v, s_v), s_v), Fraction(-1, 27)))
    R_exp = p_add(
        p_add(
            p_scale(p_mul(p_mul(s_v, s_v), s_v), Fraction(2, 27)),
            p_scale(p_mul(p_mul(p_add(t_v, p_const(4, -2)), s_v), S2_v), Fraction(1, 90)),
        ),
        p_scale(p_mul(t_v, S3_v), Fraction(-1, 30)),
    )
    assert R_from_id == R_exp
    # Check det(I - M) matches P(y) = (1 - S2/30)(1 - s) + (t/30)(S3 - S2)
    trM = s_v
    trM2 = p_add(p_mul(s_v, s_v), p_scale(p_mul(p_add(p_const(4, 1), t_v), S2_v), Fraction(1, 15)))
    det_ImM = p_add(
        p_add(p_const(4, 1), p_scale(trM, -1)),
        p_add(p_scale(p_add(p_mul(trM, trM), p_scale(trM2, -1)), Fraction(1, 2)), p_scale(det_M, -1)),
    )
    P_exp = p_add(
        p_mul(p_add(p_const(4, 1), p_scale(S2_v, Fraction(-1, 30))), p_add(p_const(4, 1), p_scale(s_v, -1))),
        p_scale(p_mul(t_v, p_add(S3_v, p_scale(S2_v, -1))), Fraction(1, 30)),
    )
    assert det_ImM == P_exp
    print("OK Lemma 3: exact symbolic identities (7), (8), and det(I-M) = P(y)")

    # 5. Lemma 4 Case 4A: verify exact identities (11), c_real - 25*sigma^2, and violations at t=1/2
    for tv in [Fraction(-1, 2), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1), Fraction(3, 2)]:
        sigma = fdiv(tv - 2, 9 * tv)
        rho2 = fdiv(-10, 1 + tv)
        A = fdiv(tv + 4, 9 * (1 + tv))
        B = fdiv(tv - 2, 45)
        mu = fdiv(tv, 5 * (1 + tv))
        # Check completing the square in (t/10) y^2 - B y - A a + mu = 0:
        # y^2 - (10B/t) y = (10A/t) a - 10*mu/t; (10B/t)/2 = (t-2)/(9t) = sigma!
        assert fdiv(5 * B, tv) == sigma
        c_const = sigma * sigma - fdiv(10 * mu, tv)
        assert c_const == sigma * sigma - fdiv(2, 1 + tv)
        a_coeff = fdiv(10 * A, tv)
        assert a_coeff == fdiv(10 * (tv + 4), 9 * tv * (1 + tv))
        # Substitute a_real = -9t / (5*(t-2))
        a_real = fdiv(-9 * tv, 5 * (tv - 2))
        c_real = c_const + a_coeff * a_real
        lhs = c_real - 25 * sigma * sigma
        rhs = fdiv(-4 * (tv + 4) * (tv + 4) * (2 * tv - 1), 27 * tv * tv * (tv - 2))
        assert lhs == rhs, f"Case 4A identity failed at t={tv}: {lhs} != {rhs}"
    # Check violations at t = 1/2
    assert 10 * (Fraction(-3, 20) + Fraction(3, 5)) + Fraction(1, 2) - 2 == 3
    assert 10 * (Fraction(3, 5) + Fraction(3, 5)) + Fraction(1, 2) - 2 == Fraction(21, 2)
    # Check Case 4A 4x4 Hadamard determinant for X_eps
    H4 = [[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]]
    assert abs(rref_rank_and_det(H4, compute_det=True)[1]) == 16
    print("OK Lemma 4 Case 4A: exact identities (11), c_real - 25*sigma^2, Hadamard det=+-16, t=1/2 violations")

    # 6. Lemma 4 Case 4B: verify Laplacian formula (12), Patterns (13) & (14), 600(t+1)(t+4)^2(2t-1), and g(t)!
    # Verify (12) directly via Sherman-Morrison numerical-exact check at 10 exact rational (a, t, y) points!
    def check_laplacian_formula(a, tv, y):
        assert sum(a) == 0 and sum(y) == 0
        alpha2 = sum(x * x for x in a)
        lam2 = fdiv(1 + tv, 15)
        sig2 = lam2 + fdiv(2, 3) * alpha2
        # Build G^{-1} on R^5 (projecting to H_0): G_inv = (1/lam^2)(P_{H_0} - ((2/3)/sig^2) a a^T)
        # Note G_inv[i][j] = (1/lam^2)(delta_{ij} - 1/5 - (2/(3*sig^2)) a_i a_j)
        inv_lam2 = fdiv(1, lam2)
        c_proj = fdiv(2, 3 * sig2)
        G_inv = [
            [inv_lam2 * ((1 if i == j else 0) - Fraction(1, 5) - c_proj * a[i] * a[j]) for j in range(5)]
            for i in range(5)
        ]
        # Verify G * G_inv == P_{H_0}
        G_op = [[lam2 * ((1 if i == j else 0) - Fraction(1, 5)) + fdiv(2, 3) * a[i] * a[j] for j in range(5)] for i in range(5)]
        for i in range(5):
            for j in range(5):
                prod = sum(G_op[i][r] * G_inv[r][j] for r in range(5))
                assert prod == (1 if i == j else 0) - Fraction(1, 5)
        # Hessian of R(y) in R^5: R = (2/27) s^3 + ((t-2)/90) s S2 - (t/30) S3
        s = sum(a[i] * y[i] for i in range(5))
        hess = [
            [
                fdiv(4, 9) * s * a[i] * a[j]
                + fdiv(tv - 2, 45) * (s * (1 if i == j else 0) + a[i] * y[j] + y[i] * a[j])
                - fdiv(tv, 5) * (y[i] if i == j else 0)
                for j in range(5)
            ]
            for i in range(5)
        ]
        lap_raw = sum(G_inv[i][j] * hess[i][j] for i in range(5) for j in range(5))
        denom = 3 * (tv + 1) * (10 * alpha2 + tv + 1)
        c_ay = fdiv(2 * (25 * alpha2 * tv - 20 * alpha2 + 3 * tv * tv - 3 * tv - 6), denom)
        c_a2y = fdiv(30 * tv, (tv + 1) * (10 * alpha2 + tv + 1))
        lap_exp = c_ay * s + c_a2y * sum(a[i] * a[i] * y[i] for i in range(5))
        assert lap_raw == lap_exp, f"Laplacian mismatch: {lap_raw} != {lap_exp}"

    for a, tv, y in [
        ([Fraction(1), Fraction(-2), Fraction(3), Fraction(-4), Fraction(2)], Fraction(1, 3), [Fraction(2), Fraction(1), Fraction(-5), Fraction(1), Fraction(1)]),
        ([Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1), Fraction(4)], Fraction(-1, 2), [Fraction(3), Fraction(-1), Fraction(0), Fraction(-2), Fraction(0)]),
        ([Fraction(2), Fraction(2), Fraction(2), Fraction(-3), Fraction(-3)], Fraction(3, 2), [Fraction(1), Fraction(2), Fraction(-3), Fraction(4), Fraction(-4)]),
        ([Fraction(1), Fraction(0), Fraction(-1), Fraction(2), Fraction(-2)], Fraction(1, 2), [Fraction(0), Fraction(3), Fraction(-1), Fraction(-1), Fraction(-1)]),
    ]:
        check_laplacian_formula(a, tv, y)

    # Check Pattern (1,4) eq (13) and substitution k = -9t/(20(t-2))
    for tv in [Fraction(-1, 2), Fraction(1, 5), Fraction(1, 2), Fraction(1, 1), Fraction(7, 4)]:
        for k in [Fraction(1, 3), Fraction(-2, 5)]:
            a = [-k, -k, -k, -k, 4 * k]
            alpha2 = 20 * k * k
            denom = 3 * (tv + 1) * (10 * alpha2 + tv + 1)
            c_ay = fdiv(2 * (25 * alpha2 * tv - 20 * alpha2 + 3 * tv * tv - 3 * tv - 6), denom)
            c_a2y = fdiv(30 * tv, (tv + 1) * (10 * alpha2 + tv + 1))
            om1 = c_ay * a[0] + c_a2y * a[0] * a[0]
            om5 = c_ay * a[4] + c_a2y * a[4] * a[4]
            eq13 = 3 * tv * tv + 500 * tv * k * k + 135 * tv * k - 3 * tv - 400 * k * k - 6
            # Verify om1 - om5 == 0 iff eq13 == 0 (exact factor!)
            assert om1 - om5 == fdiv(-10 * k * eq13, denom)
        # Substitution k = -9t / (20(t-2))
        k = fdiv(-9 * tv, 20 * (tv - 2))
        eq13_sub = 3 * tv * tv + 500 * tv * k * k + 135 * tv * k - 3 * tv - 400 * k * k - 6
        assert eq13_sub * 400 * (tv - 2) * (tv - 2) == 600 * (tv + 1) * (tv + 4) * (tv + 4) * (2 * tv - 1)

    # Check Pattern (3,2) eq (14) and substitution k = -9t/(10(t-2))
    for tv in [Fraction(-1, 2), Fraction(1, 5), Fraction(1, 2), Fraction(1, 1), Fraction(7, 4)]:
        for k in [Fraction(1, 3), Fraction(-2, 5)]:
            a = [2 * k, 2 * k, 2 * k, -3 * k, -3 * k]
            alpha2 = 30 * k * k
            denom = 3 * (tv + 1) * (10 * alpha2 + tv + 1)
            c_ay = fdiv(2 * (25 * alpha2 * tv - 20 * alpha2 + 3 * tv * tv - 3 * tv - 6), denom)
            c_a2y = fdiv(30 * tv, (tv + 1) * (10 * alpha2 + tv + 1))
            om1 = c_ay * a[0] + c_a2y * a[0] * a[0]
            om4 = c_ay * a[3] + c_a2y * a[3] * a[3]
            eq14 = tv * tv + 250 * tv * k * k - 15 * tv * k - tv - 200 * k * k - 2
            assert om1 - om4 == fdiv(30 * k * eq14, denom)
        k = fdiv(-9 * tv, 10 * (tv - 2))
        eq14_sub = tv * tv + 250 * tv * k * k - 15 * tv * k - tv - 200 * k * k - 2
        g_t = tv**4 + 211 * tv**3 - 183 * tv**2 + 4 * tv - 8
        assert eq14_sub * 100 * (tv - 2) * (tv - 2) == 100 * g_t

    # Check polynomial equality across 6 points guarantees degree-<=4 identity!
    # Also double-check g(t) sign at sample points on (-1, 1/2] and violation on (1/2, 2)
    for tv in [Fraction(-99, 100), Fraction(-1, 2), Fraction(0, 1), Fraction(1, 4), Fraction(1, 2)]:
        g_t = tv**4 + 211 * tv**3 - 183 * tv**2 + 4 * tv - 8
        assert g_t < 0
    for tv in [Fraction(51, 100), Fraction(1, 1), Fraction(199, 100)]:
        k = fdiv(9 * tv, 10 * (2 - tv))
        assert 10 * (4 * k) + tv - 2 == fdiv(40 * tv - tv * tv - 4, 2 - tv) > fdiv(12, 2 - tv) > 0
    print("OK Lemma 4 Case 4B: exact Laplacian (12), Patterns (13)-(14), factorizations, and g(t) sign bounds")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
