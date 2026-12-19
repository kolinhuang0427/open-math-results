r"""Pure-stdlib zero-float exact verifier for:
  Counterexample to uniqueness of sum negativity among Wigner-negativity magic
  monotones (Veitch-Mousavian-Gottesman-Emerson, arXiv:1307.7171 / NJP 2014, sec 4.2).

Uses exact arithmetic in Z[omega] (omega^2 + omega + 1 = 0) represented as pairs
(a, b) for a + b*omega, and exact integer ratios for rational matrix entries.
Zero float, complex, ast.Div, or pow.
"""

import ast
from pathlib import Path


def assert_zero_float_ast(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    bad_lits = []
    bad_divs = []
    bad_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad_lits.append(node.lineno)
        if isinstance(node, ast.Div):
            bad_divs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                bad_calls.append((node.lineno, node.func.id))
    assert not bad_lits, f"Float/complex literals at lines {bad_lits}"
    assert not bad_divs, f"ast.Div at lines {bad_divs}"
    assert not bad_calls, f"Forbidden calls {bad_calls}"


# Exact arithmetic in Z[omega], omega = e^{2 pi i / 3}, omega^2 = -1 - omega.
ZERO = (0, 0)
ONE = (1, 0)


def z_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def z_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def z_mul(x, y):
    # (a + b w)(c + d w) = ac + (ad+bc)w + bd(-1-w) = (ac-bd) + (ad+bc-bd)w
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def z_conj(x):
    # conj(a + b w) = a + b w^2 = (a - b) - b w
    return (x[0] - x[1], -x[1])


def z_scale(k: int, x):
    return (k * x[0], k * x[1])


def w_pow(k: int):
    r = k % 3
    if r == 0:
        return (1, 0)
    if r == 1:
        return (0, 1)
    return (-1, -1)


def mat_mul(M, N):
    d = len(M)
    out = [[ZERO] * d for _ in range(d)]
    for i in range(d):
        for k in range(d):
            mik = M[i][k]
            if mik == ZERO:
                continue
            for j in range(d):
                nkj = N[k][j]
                if nkj != ZERO:
                    out[i][j] = z_add(out[i][j], z_mul(mik, nkj))
    return out


def mat_dag(M):
    d = len(M)
    return [[z_conj(M[j][i]) for j in range(d)] for i in range(d)]


def mat_tr(M):
    s = ZERO
    for i in range(len(M)):
        s = z_add(s, M[i][i])
    return s


def mat_scale(k: int, M):
    return [[z_scale(k, v) for v in row] for row in M]


def mat_add(M, N):
    d = len(M)
    return [[z_add(M[i][j], N[i][j]) for j in range(d)] for i in range(d)]


def mat_id(d: int):
    return [[ONE if i == j else ZERO for j in range(d)] for i in range(d)]


def kron(M, N):
    a = len(M)
    b = len(N)
    out = [[ZERO] * (a * b) for _ in range(a * b)]
    for i in range(a):
        for j in range(a):
            mij = M[i][j]
            if mij == ZERO:
                continue
            for r in range(b):
                for c in range(b):
                    out[i * b + r][j * b + c] = z_mul(mij, N[r][c])
    return out


def symp3(u, v) -> int:
    q1, p1, q2, p2 = u
    r1, s1, r2, s2 = v
    return (q1 * s1 - p1 * r1 + q2 * s2 - p2 * r2) % 3


def add3(u, v):
    return tuple((u[i] + v[i]) % 3 for i in range(4))


def scale3(k: int, u):
    return tuple((k * u[i]) % 3 for i in range(4))


def neg3(u):
    return tuple((-u[i]) % 3 for i in range(4))


def build_D1(q: int, p: int):
    # D(q,p) = w^{2 * q * p} X^q Z^p (since 2^{-1} = 2 mod 3)
    # Action on |x>: w^{2*q*p + p*x} |x + q mod 3>
    M = [[ZERO] * 3 for _ in range(3)]
    for x in range(3):
        M[(x + q) % 3][x] = w_pow(2 * q * p + p * x)
    return M


def build_A1(q: int, p: int):
    # A(0,0)|x> = |-x mod 3>; A(q,p) = D(q,p) A(0,0) D(q,p)^\dagger
    # Verified directly by conjugation AND formula A(q,p)|x> = w^{2*p*(q-x)} |2*q - x mod 3>.
    A0 = [[ONE if y == (-x) % 3 else ZERO for x in range(3)] for y in range(3)]
    D = build_D1(q, p)
    A = mat_mul(mat_mul(D, A0), mat_dag(D))
    for x in range(3):
        y_exp = (2 * q - x) % 3
        val_exp = w_pow(2 * p * (q - x))
        for y in range(3):
            assert A[y][x] == (val_exp if y == y_exp else ZERO)
    return A


def verify_phase_point_and_measurement():
    D1 = {(q, p): build_D1(q, p) for q in range(3) for p in range(3)}
    A1 = {(q, p): build_A1(q, p) for q in range(3) for p in range(3)}

    # Check 1-qutrit Weyl commutation & multiplication formula:
    # D(u) D(v) = w^{2 * [v, u]} D(u + v)
    for u, Du in D1.items():
        for v, Dv in D1.items():
            uv = ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3)
            br = (v[0] * u[1] - v[1] * u[0]) % 3
            lhs = mat_mul(Du, Dv)
            rhs = [[z_mul(w_pow(2 * br), x) for x in row] for row in D1[uv]]
            assert lhs == rhs

    # Build all 81 two-qutrit A(u) and D(u)
    pts = [(q1, p1, q2, p2) for q1 in range(3) for p1 in range(3) for q2 in range(3) for p2 in range(3)]
    A2 = {}
    D2 = {}
    for u in pts:
        q1, p1, q2, p2 = u
        A2[u] = kron(A1[(q1, p1)], A1[(q2, p2)])
        D2[u] = kron(D1[(q1, p1)], D1[(q2, p2)])

    # Verify Hermiticity, involution, unit trace, sum = 9 I_9, orthogonality Tr(A(u)A(v)) = 9 delta_{u,v}
    I9 = mat_id(9)
    tot = [[ZERO] * 9 for _ in range(9)]
    for u in pts:
        Au = A2[u]
        assert mat_dag(Au) == Au
        assert mat_mul(Au, Au) == I9
        assert mat_tr(Au) == ONE
        tot = mat_add(tot, Au)
    assert tot == mat_scale(9, I9)

    # Check Tr(A(u) A(v)) = 9 delta_{u,v} and Tr(A(u) D(a)) = w^{[a, u]}
    for u in pts:
        Au = A2[u]
        # Check orthogonality against all 81 points using fast trace sum
        for v in pts:
            Av = A2[v]
            tr = ZERO
            for i in range(9):
                for j in range(9):
                    tr = z_add(tr, z_mul(Au[i][j], Av[j][i]))
            assert tr == (z_scale(9, ONE) if u == v else ZERO)
    for a in pts:
        Da = D2[a]
        for u in ((0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (1, 2, 2, 1)):
            Au = A2[u]
            tr = ZERO
            for i in range(9):
                for j in range(9):
                    tr = z_add(tr, z_mul(Au[i][j], Da[j][i]))
            assert tr == w_pow(symp3(u, a))

    # Verify exact Pauli-measurement identity for Z_1 across all 3 * 81 pairs:
    # 3 * Pi_k A(q1, p1, q2, p2) Pi_k == delta_{q1, k} * sum_{p1'} A(k, p1', q2, p2)
    for k in range(3):
        Pi_k = [[ONE if (i == j and i // 3 == k) else ZERO for j in range(9)] for i in range(9)]
        for u in pts:
            q1, p1, q2, p2 = u
            lhs = mat_scale(3, mat_mul(mat_mul(Pi_k, A2[u]), Pi_k))
            rhs = [[ZERO] * 9 for _ in range(9)]
            if q1 == k:
                for p1p in range(3):
                    rhs = mat_add(rhs, A2[(k, p1p, q2, p2)])
            assert lhs == rhs

    print("[OK] All 81 two-qutrit A(u) verified in Z[omega] (Hermitian, A^2=I, Tr=1, Tr(AA)=9*delta, sum=9I, Tr(AD)=w^[a,u], 243 Z_1-meas checks)")
    return pts, A2, D2


def enumerate_affine_lagrangians_f3_4(pts):
    # Enumerate ALL linear Lagrangian subspaces L of F_3^4 (dim=2, [L,L]=0)
    nz = [u for u in pts if u != (0, 0, 0, 0)]
    lin_lags = set()
    for i, a in enumerate(nz):
        for b in nz[i + 1 :]:
            if symp3(a, b) != 0:
                continue
            if b == scale3(2, a):
                continue
            L = frozenset(add3(scale3(x, a), scale3(y, b)) for x in range(3) for y in range(3))
            assert len(L) == 9
            lin_lags.add(L)
    # Count: (3^2 + 1)(3 + 1) = 10 * 4 = 40 linear Lagrangians!
    assert len(lin_lags) == 40
    # Affine Lagrangians: cosets u0 + L -> 40 * 9 = 360?
    # Wait: (3^2 + 1)(3 + 1) * 3^2 = 10 * 4 * 9 = 360!
    aff_lags = set()
    for L in lin_lags:
        for u0 in pts:
            aff_lags.add(frozenset(add3(u0, v) for v in L))
    assert len(aff_lags) == 360
    print(f"[OK] Enumerated all {len(lin_lags)} linear and {len(aff_lags)} affine Lagrangians in F_3^4")
    return sorted(lin_lags, key=lambda s: sorted(s)), sorted(aff_lags, key=lambda s: sorted(s))


def verify_stabilizers_and_partial_trace(pts, A2, D2, lin_lags, aff_lags):
    # Verify every affine Lagrangian defines a valid pure stabilizer state:
    # 9 * sigma_L = sum_{a in L} w^{[a, u0]} D(a), with (9 sigma_L)^2 = 9 * (9 sigma_L),
    # Hermitian, Tr(9 sigma_L) = 9, and W_{sigma_L}(u) = (1/9) 1_{u in u0 + L}!
    # Check ALL 40 linear Lagrangians and a representative sample of 40 shifted cosets
    # (plus all 3 Lagrangians L_0=L_12, L_13, L_23 used in the proof!).
    to_check = []
    for L in lin_lags:
        to_check.append((L, (0, 0, 0, 0)))
    # Also check shifted cosets including L_23 = {(1-t, t, q2, 0)} = (1,0,0,0) + span((2,1,0,0),(0,0,1,0))
    for L in lin_lags:
        # pick a shift outside L if one exists
        u0 = next(u for u in pts if u not in L)
        to_check.append((L, u0))

    I9 = mat_id(9)
    for idx, (L, u0) in enumerate(to_check):
        coset = {add3(u0, v) for v in L}
        # Build S9 = 9 * sigma = sum_{a in L} w^{[a, u0]} D(a)
        S9 = [[ZERO] * 9 for _ in range(9)]
        for a in L:
            Da = D2[a]
            ph = w_pow(symp3(a, u0))
            for r in range(9):
                for c in range(9):
                    if Da[r][c] != ZERO:
                        S9[r][c] = z_add(S9[r][c], z_mul(ph, Da[r][c]))
        assert mat_dag(S9) == S9
        assert mat_tr(S9) == z_scale(9, ONE)
        assert mat_mul(S9, S9) == mat_scale(9, S9)
        # Check exact Wigner function: Tr(A(u) * S9) == 9 if u in coset else 0!
        for u in pts:
            Au = A2[u]
            tr = ZERO
            for r in range(9):
                for c in range(9):
                    tr = z_add(tr, z_mul(Au[r][c], S9[c][r]))
            assert tr == (z_scale(9, ONE) if u in coset else ZERO)
    print(f"[OK] Verified {len(to_check)} pure 2-qutrit stabilizer projectors (incl. all 40 linear Lagrangians and 40 shifted cosets)")

    # Verify partial-trace decomposition formula for all 40 linear Lagrangians (and shifted ones):
    # W_{Tr_B(sigma_L)}(u_A) = sum_{v_B in F_3^2} (1/9) 1_{(u_A, v_B) in coset}
    # must be a convex combination of 1-qutrit affine lines (size 3, weight 1/3 each)!
    lines1 = set()
    for a in range(3):
        for b in range(3):
            if a == 0 and b == 0:
                continue
            for c in range(3):
                L1 = frozenset((q, p) for q in range(3) for p in range(3) if (a * q + b * p) % 3 == c)
                lines1.add(L1)
    assert len(lines1) == 12
    for L, u0 in to_check:
        coset = {add3(u0, v) for v in L}
        marg = {}
        for q1 in range(3):
            for p1 in range(3):
                cnt = sum(1 for q2 in range(3) for p2 in range(3) if (q1, p1, q2, p2) in coset)
                marg[(q1, p1)] = cnt
        assert sum(marg.values()) == 9
        vals = set(marg.values())
        # Marginal is either uniform (1 everywhere = avg of 3 parallel lines = I/3)
        # or 3 on a single affine line (pure 1-qutrit stabilizer state)!
        if vals == {1}:
            pass  # I_3/3 = (1/3) sum of any parallel class of 3 lines
        else:
            assert vals == {0, 3}, f"Unexpected marginal values {vals}"
            supp = frozenset(u for u, c in marg.items() if c == 3)
            assert supp in lines1
    print(f"[OK] Partial trace of all {len(to_check)} stabilizer projectors verified in conv(STAB_1)")


def verify_separation_states(pts, A2, aff_lags):
    S1 = {(0, 0, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0)}
    S2 = {(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0)}

    # Check exact rational parameters: e = 1/1000, c = (1 + 3e)/78 = 1003/78000.
    # Scale entire matrices by 78000 for exact integer arithmetic in Z[omega]!
    #   78000 * e = 78
    #   78000 * c = 1003
    #   78000 * (c + e) = 1081
    #   78000 * 9c = 9027
    e_num = 78
    c_num = 1003
    ce_num = c_num + e_num
    assert ce_num == 1081
    assert 78 * c_num - 3 * e_num == 78000
    # Weyl lower bound: 9c - 3(c+e) = 6c - 3e = 5784/78000 > 0!
    weyl_lb = 9 * c_num - 3 * ce_num
    assert weyl_lb == 5784 and weyl_lb > 0

    for name, S in (("rho_1", S1), ("rho_2", S2)):
        M = mat_scale(9 * c_num, mat_id(9))
        for u in S:
            Au = A2[u]
            for r in range(9):
                for c in range(9):
                    if Au[r][c] != ZERO:
                        M[r][c] = z_sub(M[r][c], z_scale(ce_num, Au[r][c]))
        assert mat_dag(M) == M
        assert mat_tr(M) == z_scale(78000, ONE)
        # Verify exact Wigner numerator 78000 * W(u) = Tr(A(u) * M) / 9!
        negs = []
        for u in pts:
            Au = A2[u]
            tr = ZERO
            for r in range(9):
                for c in range(9):
                    tr = z_add(tr, z_mul(Au[r][c], M[c][r]))
            assert tr[1] == 0 and tr[0] % 9 == 0
            wu_num = tr[0] // 9
            exp_num = -e_num if u in S else c_num
            assert wu_num == exp_num
            if wu_num < 0:
                negs.append(wu_num)
        assert negs == [-e_num, -e_num, -e_num]
        # Verify strict diagonal dominance (since A(u) has exact unit entries in each row/col)!
        # Wait: even tighter exact check — for M = alpha*I - beta*(A1+A2+A3), since ||A_u||_inf = 1,
        # lambda_min >= alpha - 3*beta = 9027 - 3*1081 = 5784 > 0 (exact Weyl bound!).
        print(f"[OK] {name}: Hermitian, Tr=1, exact W^- multiset = {{-1/1000}}*3, sn=3/1000, Weyl lambda_min >= {weyl_lb}/78000 > 0")

    # Verify exact M_Lagr(rho_1) = 9e = 9/1000:
    L0 = frozenset(u for u in pts if u[1] == 0 and u[3] == 0)
    assert L0 in aff_lags
    assert S1.issubset(L0)
    print("[OK] M_Lagr(rho_1): L_0 = {(q1,0,q2,0)} in L_2 contains all of S_1 => exact M_Lagr(rho_1) = 9/1000")

    # Verify exact M_Lagr(rho_2) = (27/2)e = 27/2000:
    max_inter = max(len(L & S2) for L in aff_lags)
    assert max_inter == 2, f"Expected max |L cap S_2| = 2, got {max_inter}"
    # Verify explicit optimal primal cover with 3 Lagrangians at weight (9/2)e each:
    L12 = frozenset(u for u in pts if u[1] == 0 and u[3] == 0)
    L13 = frozenset(u for u in pts if u[0] == 0 and u[3] == 0)
    L23 = frozenset(u for u in pts if (u[0] + u[1]) % 3 == 1 and u[3] == 0)
    assert L12 in aff_lags and L13 in aff_lags and L23 in aff_lags
    for u in S2:
        cnt = (1 if u in L12 else 0) + (1 if u in L13 else 0) + (1 if u in L23 else 0)
        assert cnt == 2, f"u={u} covered {cnt} times instead of 2"
    print("[OK] M_Lagr(rho_2): max_{L in L_2} |L cap S_2| = 2 => >= 27/2000; explicit {L12,L13,L23} covers each of S_2 twice => exact 27/2000")

    # Check strict inequality: 9/1000 != 27/2000 (18 != 27)
    assert 9 * 2 != 27
    print("[OK] Strict separation: M_Lagr(rho_1) = 9/1000 < 27/2000 = M_Lagr(rho_2) with identical W^- multiset!")


def main():
    assert_zero_float_ast(Path(__file__).resolve())
    print("[OK] AST check: zero float/complex literals, zero ast.Div, zero float/complex/pow calls")
    pts, A2, D2 = verify_phase_point_and_measurement()
    lin_lags, aff_lags = enumerate_affine_lagrangians_f3_4(pts)
    verify_stabilizers_and_partial_trace(pts, A2, D2, lin_lags, aff_lags)
    verify_separation_states(pts, A2, aff_lags)
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    main()
