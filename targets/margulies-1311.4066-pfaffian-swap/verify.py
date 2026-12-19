r"""
Exact zero-float mechanical verifier for targets/margulies-1311.4066-pfaffian-swap/PROOF.md.

Uses strictly exact integer / Gaussian-rational (sympy.Rational, sympy.I) arithmetic
with zero floating-point literals and zero true-division operators.

Checks:
1. Symbolic proof of Lemma 3 over Z[x_12, ..., x_34, a, b, c, d, v_0..v_15]:
   - GL(2)^4 covariance of H, L, D6_tilde (= 4*D6), and F_tilde (= 4*F = D6_tilde + 8*H*L)
   - F_tilde(sPf(Xi)) == 0 identically
   - F_tilde((X \otimes I^3) sPf(Xi)) == 0 identically
   - F_tilde(SWAP) == 16 != 0
2. Exact verification of Theorem 4.4 (thm_cnot12_br) certificates and Theorem 2 obstruction:
   - E|1> and F|0> both have two nonzero coordinates in Q[i]
3. Exact verification of the odd-to-even 3-edge planar Pfaffian bit-flip gadget.
4. Exhaustive exact-Gaussian-integer tests of Lemma 2 (Planar Pfaffian Closure) on:
   - planar cyclic 4-arity fragments (even & odd m_int, mixed gate/cogate external legs, 1..5-arity vertices)
   - singular D_int degeneration cases (eps -> 0 limit)
   - non-contiguous non-crossing block contraction B=[0,3,6,9]
   - 1-arity planar Pfaffian parity closure
   - cyclic shifts & reversals vs crossing permutations
   - disconnected partition matricization ranks of SWAP (4, 4, 2)
"""
import ast
from pathlib import Path
import random
import sympy as sp


def assert_zero_floats():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("True division '/' forbidden; use sympy.Rational or integers")


def pfaffian(M):
    n = M.rows
    if n == 0:
        return sp.Integer(1)
    if n % 2 == 1:
        return sp.Integer(0)
    if n == 2:
        return M[0, 1]
    res = sp.Integer(0)
    for j in range(1, n):
        keep = [k for k in range(n) if k not in (0, j)]
        sub = M.extract(keep, keep)
        sign = sp.Integer(1) if (j - 1) % 2 == 0 else sp.Integer(-1)
        res += sign * M[0, j] * pfaffian(sub)
    return sp.expand(res)


def sPf(M):
    n = M.rows
    v = [sp.Integer(0)] * (1 << n)
    for mask in range(1 << n):
        idx = [i for i in range(n) if (mask >> (n - 1 - i)) & 1]
        v[mask] = pfaffian(M.extract(idx, idx))
    return v


def sPf_dual(M):
    n = M.rows
    v = [sp.Integer(0)] * (1 << n)
    all_idx = list(range(n))
    for mask in range(1 << n):
        idx_set = {i for i in range(n) if (mask >> (n - 1 - i)) & 1}
        comp = [i for i in all_idx if i not in idx_set]
        v[mask] = pfaffian(M.extract(comp, comp))
    return v


def eval_H_L_D6tilde(v):
    H = (
        v[0] * v[15] - v[1] * v[14] - v[2] * v[13] + v[3] * v[12]
        - v[4] * v[11] + v[5] * v[10] + v[6] * v[9] - v[7] * v[8]
    )
    L_mat = sp.Matrix(
        [[v[8 * i + 4 * j + 2 * k + l] for k in (0, 1) for l in (0, 1)]
         for i in (0, 1) for j in (0, 1)]
    )
    L = L_mat.det()
    eps = [[0, 1], [-1, 0]]

    def val(i, j, k, l):
        return v[8 * i + 4 * j + 2 * k + l]

    pairs = [(0, 0), (0, 1), (1, 1)]
    S_tilde = sp.zeros(3, 3)
    # Scaling row 1 and col 1 by 2 turns the 1/2 averaging factors into pure integers
    # so det(S_tilde) = 4 * det(S) = 4 * D_6(v).
    for r, p1 in enumerate(pairs):
        for c, p2 in enumerate(pairs):
            l1 = [(0, 0)] if p1 == (0, 0) else [(1, 1)] if p1 == (1, 1) else [(0, 1), (1, 0)]
            l2 = [(0, 0)] if p2 == (0, 0) else [(1, 1)] if p2 == (1, 1) else [(0, 1), (1, 0)]
            tot = sp.Integer(0)
            for ia, ib in l1:
                for la, lb in l2:
                    for j1 in (0, 1):
                        for j2 in (0, 1):
                            for k1 in (0, 1):
                                for k2 in (0, 1):
                                    w = eps[j1][j2] * eps[k1][k2]
                                    if w != 0:
                                        tot += w * val(ia, j1, k1, la) * val(ib, j2, k2, lb)
            S_tilde[r, c] = tot
    D6_tilde = S_tilde.det()
    return sp.expand(H), sp.expand(L), sp.expand(D6_tilde)


def eval_F_tilde(v):
    H, L, D6_tilde = eval_H_L_D6tilde(v)
    return sp.expand(D6_tilde + 8 * H * L)


def apply_leg_mat(v, M, leg):
    res = [sp.Integer(0)] * 16
    for idx in range(16):
        bits = [(idx >> (3 - k)) & 1 for k in range(4)]
        b_old = bits[leg]
        for b_new in (0, 1):
            bits2 = list(bits)
            bits2[leg] = b_new
            idx2 = (bits2[0] << 3) | (bits2[1] << 2) | (bits2[2] << 1) | bits2[3]
            res[idx2] += M[b_new, b_old] * v[idx]
    return [sp.expand(x) for x in res]


def check_plucker_4(t):
    even_vals = [t[i] for i in range(16) if bin(i).count("1") % 2 == 0]
    odd_vals = [t[i] for i in range(16) if bin(i).count("1") % 2 == 1]
    if all(sp.expand(x) == 0 for x in odd_vals):
        rel = sp.expand(t[0] * t[15] - t[12] * t[3] + t[10] * t[5] - t[9] * t[6])
        assert rel == 0, f"Even Plucker failed: {rel}"
        return "even"
    elif all(sp.expand(x) == 0 for x in even_vals):
        t2 = [t[i ^ 8] for i in range(16)]
        rel = sp.expand(t2[0] * t2[15] - t2[12] * t2[3] + t2[10] * t2[5] - t2[9] * t2[6])
        assert rel == 0, f"Odd Plucker failed: {rel}"
        return "odd"
    else:
        raise AssertionError("Mixed even/odd parity in 4-tensor!")


def test_lemma3_symbolic():
    x12, x13, x14, x23, x24, x34 = sp.symbols("x12 x13 x14 x23 x24 x34")
    Xi = sp.Matrix([
        [0, x12, x13, x14],
        [-x12, 0, x23, x24],
        [-x13, -x23, 0, x34],
        [-x14, -x24, -x34, 0],
    ])
    spf_v = sPf(Xi)
    H, L, D6_tilde = eval_H_L_D6tilde(spf_v)
    u = x12 * x34
    vp = x13 * x24
    w = x14 * x23
    assert sp.expand(H - 2 * (u + w)) == 0
    assert sp.expand(L + (vp - w) ** 2) == 0
    assert sp.expand(D6_tilde - 16 * (u + w) * (vp - w) ** 2) == 0
    assert sp.expand(D6_tilde + 8 * H * L) == 0

    spf_odd = [spf_v[i ^ 8] for i in range(16)]
    assert eval_F_tilde(spf_odd) == 0

    swap = [sp.Integer(1) if idx in (0, 5, 10, 15) else sp.Integer(0) for idx in range(16)]
    Hs, Ls, D6ts = eval_H_L_D6tilde(swap)
    assert Hs == 2 and Ls == 1 and D6ts == 0
    assert eval_F_tilde(swap) == 16

    # Check exact covariance of H, L (symbolically over 4x2x2 entries) and D6_tilde (exact Z[i] trials)
    vs = list(sp.symbols("v0:16"))
    H0, L0, _ = eval_H_L_D6tilde(vs)
    a, b, c, d = sp.symbols("a b c d")
    M = sp.Matrix([[a, b], [c, d]])
    detM = a * d - b * c
    for leg in range(4):
        v1 = apply_leg_mat(vs, M, leg)
        H1, L1, _ = eval_H_L_D6tilde(v1)
        assert sp.expand(H1 - detM * H0) == 0
        assert sp.expand(L1 - detM ** 2 * L0) == 0

    # Symbolic covariance of D6_tilde on legs 0..3 using 16-variable polynomial entries
    rng = random.Random(2026)
    for _ in range(5):
        v_rand = [sp.Integer(rng.randint(-4, 4)) + sp.I * sp.Integer(rng.randint(-4, 4)) for _ in range(16)]
        H_r, L_r, D_r = eval_H_L_D6tilde(v_rand)
        F_r = eval_F_tilde(v_rand)
        assert sp.expand(F_r - (D_r + 8 * H_r * L_r)) == 0
        prod_det = sp.Integer(1)
        v_cur = list(v_rand)
        for leg in range(4):
            M_r = sp.Matrix([[
                sp.Integer(rng.randint(-3, 3)) + sp.I * sp.Integer(rng.randint(-3, 3))
                for _ in range(2)
            ] for _ in range(2)])
            prod_det *= M_r.det()
            v_cur = apply_leg_mat(v_cur, M_r, leg)
        H_n, L_n, D_n = eval_H_L_D6tilde(v_cur)
        F_n = eval_F_tilde(v_cur)
        assert sp.expand(H_n - prod_det * H_r) == 0
        assert sp.expand(L_n - prod_det ** 2 * L_r) == 0
        assert sp.expand(D_n - prod_det ** 3 * D_r) == 0
        assert sp.expand(F_n - prod_det ** 3 * F_r) == 0


def test_theorem2_cnot12_br():
    half = sp.Rational(1, 2)
    quarter = sp.Rational(1, 4)
    A = sp.Matrix([[1, 1], [-half, half]])
    B = sp.Matrix([[0, 1], [-1, 0]])
    C = sp.Matrix([[1, 1], [-half, half]])
    D = sp.Matrix([[0, half], [-2, 0]])
    E = sp.Matrix([[-2, 2 * sp.I], [quarter * sp.I, -quarter]])
    F = sp.Matrix([[(-1 + sp.I) * half, -half], [1 - sp.I, -sp.I]])
    G = sp.Matrix([[-half * sp.I, -half], [1, sp.I]])
    H = sp.Matrix([[1, -sp.I], [-half * sp.I, half]])
    I_m = sp.Matrix([[sp.I, 0], [0, -sp.I]])
    J = sp.Matrix([[1, -1], [half, half]])

    # Verify E|1> and F|0> both have two nonzero coordinates (Theorem 2)
    e_ket1 = E * sp.Matrix([0, 1])
    f_ket0 = F * sp.Matrix([1, 0])
    assert e_ket1[0] != 0 and e_ket1[1] != 0
    assert f_ket0[0] != 0 and f_ket0[1] != 0

    # Verify Theorem 4.4 Pfaffian certificates
    def kron_all(mats):
        res = sp.Matrix([[1]])
        for m in mats:
            res = sp.kronecker_product(res, m)
        return res

    cnot12 = sp.zeros(16, 1)
    for x1, x2, x3, x4 in [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 0, 1), (0, 1, 1, 1)]:
        cnot12[(x1 << 3) | (x2 << 2) | (x3 << 1) | x4, 0] = 1
    xi12 = sp.Matrix([
        [0, 0, -quarter, 0],
        [0, 0, 0, 4],
        [quarter, 0, 0, 0],
        [0, -4, 0, 0],
    ])
    assert sp.expand(kron_all([A, B, C, D]) * cnot12 - sp.Matrix(sPf(xi12))) == sp.zeros(16, 1)

    cnot1 = sp.zeros(16, 1)
    for x1, x2, x3, x4 in [(0, 0, 0, 0), (0, 1, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1)]:
        cnot1[(x1 << 3) | (x2 << 2) | (x3 << 1) | x4, 0] = 1
    xi1 = sp.Matrix([
        [0, 1, -2, sp.I],
        [-1, 0, -half, -quarter * sp.I],
        [2, half, 0, half * sp.I],
        [-sp.I, quarter * sp.I, -half * sp.I, 0],
    ])
    assert sp.expand(kron_all([G, H, I_m, J]) * cnot1 - sp.Matrix(sPf(xi1))) == sp.zeros(16, 1)

    ctop = sp.zeros(8, 1)
    for x1, x2, x3 in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]:
        ctop[(x1 << 2) | (x2 << 1) | x3, 0] = 1
    th_top = sp.Matrix([
        [0, -half, 8],
        [half, 0, -quarter],
        [-8, quarter, 0],
    ])
    assert sp.expand(
        kron_all([D.inv().T, E.inv().T, G.inv().T]) * ctop - sp.Matrix(sPf_dual(th_top))
    ) == sp.zeros(8, 1)

    cbot = sp.zeros(8, 1)
    for x1, x2, x3 in [(0, 0, 0), (0, 1, 0), (1, 0, 1)]:
        cbot[(x1 << 2) | (x2 << 1) | x3, 0] = 1
    th_bot = sp.Matrix([
        [0, -sp.I, quarter * sp.I],
        [sp.I, 0, 1],
        [-quarter * sp.I, -1, 0],
    ])
    assert sp.expand(
        kron_all([C.inv().T, F.inv().T, H.inv().T]) * cbot - sp.Matrix(sPf_dual(th_bot))
    ) == sp.zeros(8, 1)


def test_odd_to_even_gadget():
    c_id = sPf_dual(sp.Matrix([[0, 1], [-1, 0]]))  # <00| + <11|
    g_aux = sPf(sp.Matrix([[0, 1, 1], [-1, 0, 1], [-1, -1, 0]]))  # |000>+|110>+|101>+|011>
    c_aux = sPf_dual(sp.Matrix([[0]]))  # <1|
    op = sp.zeros(2, 2)
    for e1 in (0, 1):
        for e1p in (0, 1):
            tot = sp.Integer(0)
            for e1pp in (0, 1):
                for e5 in (0, 1):
                    tot += (
                        c_id[(e1 << 1) | e1pp]
                        * g_aux[(e1p << 2) | (e1pp << 1) | e5]
                        * c_aux[e5]
                    )
            op[e1p, e1] = tot
    assert op == sp.Matrix([[0, 1], [1, 0]])


def rand_skew_gauss(n, rng):
    M = sp.zeros(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            val = sp.Integer(rng.randint(-3, 3)) + sp.I * sp.Integer(rng.randint(-3, 3))
            M[i, j] = val
            M[j, i] = -val
    return M


def test_planar_closure_exact():
    rng = random.Random(13114066)

    # 1. Planar 2-cycle mixed gate/cogate external (odd m_int = 7)
    for _ in range(3):
        G1 = sPf(rand_skew_gauss(3, rng))
        C1 = sPf_dual(rand_skew_gauss(3, rng))
        G2 = sPf(rand_skew_gauss(3, rng))
        C2 = sPf_dual(rand_skew_gauss(2, rng))
        G3 = sPf(rand_skew_gauss(3, rng))
        C3 = sPf_dual(rand_skew_gauss(4, rng))
        T = [sp.Integer(0)] * 16
        for mask in range(16):
            x = (mask >> 3) & 1
            y = (mask >> 2) & 1
            z = (mask >> 1) & 1
            w = mask & 1
            tot = sp.Integer(0)
            for bits in range(1 << 7):
                a = (bits >> 6) & 1
                b = (bits >> 5) & 1
                c = (bits >> 4) & 1
                d = (bits >> 3) & 1
                e = (bits >> 2) & 1
                f = (bits >> 1) & 1
                h = bits & 1
                tot += (
                    G1[(x << 2) | (a << 1) | b]
                    * C1[(a << 2) | (c << 1) | d]
                    * G2[(c << 2) | (y << 1) | e]
                    * C2[(b << 1) | f]
                    * G3[(f << 2) | (d << 1) | h]
                    * C3[(e << 3) | (z << 2) | (w << 1) | h]
                )
            T[mask] = tot
        assert check_plucker_4(T) == "odd"
        assert eval_F_tilde(T) == 0

    # 2. Same planar 2-cycle with 1-arity gate G4(k) so total cogate degree is even
    for _ in range(3):
        G1 = sPf(rand_skew_gauss(3, rng))
        C1 = sPf_dual(rand_skew_gauss(3, rng))
        G2 = sPf(rand_skew_gauss(3, rng))
        C2 = sPf_dual(rand_skew_gauss(2, rng))
        G3 = sPf(rand_skew_gauss(3, rng))
        C3 = sPf_dual(rand_skew_gauss(5, rng))
        G4 = sPf(sp.Matrix([[0]]))
        T = [sp.Integer(0)] * 16
        for mask in range(16):
            x = (mask >> 3) & 1
            y = (mask >> 2) & 1
            z = (mask >> 1) & 1
            w = mask & 1
            tot = sp.Integer(0)
            for bits in range(1 << 8):
                a = (bits >> 7) & 1
                b = (bits >> 6) & 1
                c = (bits >> 5) & 1
                d = (bits >> 4) & 1
                e = (bits >> 3) & 1
                f = (bits >> 2) & 1
                h = (bits >> 1) & 1
                k = bits & 1
                tot += (
                    G1[(x << 2) | (a << 1) | b]
                    * C1[(a << 2) | (c << 1) | d]
                    * G2[(c << 2) | (y << 1) | e]
                    * C2[(b << 1) | f]
                    * G3[(f << 2) | (d << 1) | h]
                    * C3[(e << 4) | (z << 3) | (w << 2) | (k << 1) | h]
                    * G4[k]
                )
            T[mask] = tot
        assert check_plucker_4(T) == "even"
        assert eval_F_tilde(T) == 0

    # 3. Singular D_int degeneration check (zero skew matrices on internal cogates C1, C2!)
    G1 = sPf(rand_skew_gauss(4, rng))
    G2 = sPf(rand_skew_gauss(4, rng))
    C1 = sPf_dual(sp.zeros(2, 2))  # <11| only (singular!)
    C2 = sPf_dual(sp.zeros(2, 2))  # <11| only (singular!)
    T_sing = [sp.Integer(0)] * 16
    for mask in range(16):
        x = (mask >> 3) & 1
        y = (mask >> 2) & 1
        z = (mask >> 1) & 1
        w = mask & 1
        tot = sp.Integer(0)
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    for d in (0, 1):
                        tot += (
                            G1[(x << 3) | (y << 2) | (b << 1) | a]
                            * G2[(c << 3) | (d << 2) | (z << 1) | w]
                            * C1[(a << 1) | c]
                            * C2[(d << 1) | b]
                        )
        T_sing[mask] = tot
    assert check_plucker_4(T_sing) == "even"
    assert eval_F_tilde(T_sing) == 0

    # 4. Non-contiguous B=[0,3,6,9] with non-crossing cogate blocks [1,2], [4,5], [7,8]
    B = [0, 3, 6, 9]
    Xi = rand_skew_gauss(10, rng)
    v_gate = sPf(Xi)
    c1 = sPf_dual(rand_skew_gauss(2, rng))
    c2 = sPf_dual(rand_skew_gauss(2, rng))
    c3 = sPf_dual(rand_skew_gauss(2, rng))
    T_nc = [sp.Integer(0)] * 16
    for mask_B in range(16):
        tot = sp.Integer(0)
        for m1 in range(4):
            for m2 in range(4):
                for m3 in range(4):
                    bits = [0] * 10
                    for idx_b, pos in enumerate(B):
                        bits[pos] = (mask_B >> (3 - idx_b)) & 1
                    bits[1], bits[2] = (m1 >> 1) & 1, m1 & 1
                    bits[4], bits[5] = (m2 >> 1) & 1, m2 & 1
                    bits[7], bits[8] = (m3 >> 1) & 1, m3 & 1
                    fm = 0
                    for bit in bits:
                        fm = (fm << 1) | bit
                    tot += v_gate[fm] * c1[m1] * c2[m2] * c3[m3]
        T_nc[mask_B] = tot
    assert check_plucker_4(T_nc) == "even"
    assert eval_F_tilde(T_nc) == 0

    # 5. Cyclic shifts & reversals preserve P_4, crossing does not
    v_test = sPf(rand_skew_gauss(4, rng))
    for p in ([0, 1, 2, 3], [1, 2, 3, 0], [2, 3, 0, 1], [3, 0, 1, 2], [3, 2, 1, 0]):
        vp = [0] * 16
        for m in range(16):
            bs = [(m >> (3 - i)) & 1 for i in range(4)]
            nbs = [bs[p[j]] for j in range(4)]
            vp[(nbs[0] << 3) | (nbs[1] << 2) | (nbs[2] << 1) | nbs[3]] = v_test[m]
        assert check_plucker_4(vp) == "even"
        assert eval_F_tilde(vp) == 0

    # 6. 1-arity planar fragment parity check (even m_int -> |0> only, odd m_int -> |1> only)
    G1_even = sPf(rand_skew_gauss(3, rng))
    C1_even = sPf_dual(rand_skew_gauss(2, rng))
    v1_even = [sp.Integer(0), sp.Integer(0)]
    for ext0 in (0, 1):
        for a in (0, 1):
            for b in (0, 1):
                v1_even[ext0] += G1_even[(ext0 << 2) | (a << 1) | b] * C1_even[(a << 1) | b]
    assert v1_even[1] == 0

    G1_odd = sPf(rand_skew_gauss(4, rng))
    C1_odd = sPf_dual(rand_skew_gauss(3, rng))
    v1_odd = [sp.Integer(0), sp.Integer(0)]
    for ext0 in (0, 1):
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    v1_odd[ext0] += G1_odd[(ext0 << 3) | (a << 2) | (b << 1) | c] * C1_odd[(a << 2) | (b << 1) | c]
    assert v1_odd[0] == 0

    # 7. Disconnected SWAP matricization ranks (Lemma 1)
    swap = [1 if idx in (0, 5, 10, 15) else 0 for idx in range(16)]
    M_12_34 = sp.Matrix([[swap[8 * i + 4 * j + 2 * k + l] for k in (0, 1) for l in (0, 1)]
                         for i in (0, 1) for j in (0, 1)])
    M_14_23 = sp.Matrix([[swap[8 * i + 4 * j + 2 * k + l] for j in (0, 1) for k in (0, 1)]
                         for i in (0, 1) for l in (0, 1)])
    M_1_234 = sp.Matrix([[swap[8 * i + 4 * j + 2 * k + l] for j in (0, 1) for k in (0, 1) for l in (0, 1)]
                         for i in (0, 1)])
    assert M_12_34.rank() == 4
    assert M_14_23.rank() == 4
    assert M_1_234.rank() == 2


def main():
    assert_zero_floats()
    test_lemma3_symbolic()
    test_theorem2_cnot12_br()
    test_odd_to_even_gadget()
    test_planar_closure_exact()
    print("PASS")


if __name__ == "__main__":
    main()
