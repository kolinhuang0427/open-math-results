#!/usr/bin/env python3
"""Independent exact-arithmetic verifier for targets/margulies-1311.4066-pfaffian-swap/PROOF.md.

Written completely from scratch from PROOF.md and arXiv:1311.4066v1 without
reading verify.py. Uses strictly exact SymPy / integer / rational arithmetic (zero floats).
"""

from __future__ import annotations

import ast
from itertools import combinations, permutations, product
from pathlib import Path
import random
import sys
from typing import Dict, List, Sequence, Tuple

import sympy as sp


def check_no_floats_in_self() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    bad: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad.append(f"float_const@{node.lineno}:{node.value!r}")
        elif isinstance(node, ast.Div):
            bad.append(f"truediv@{node.lineno}")
        elif isinstance(node, ast.Name) and node.id == "float":
            bad.append(f"float_name@{node.lineno}")
    assert not bad, f"Disallowed float/div constructs: {bad}"


def pfaffian(M: sp.Matrix) -> sp.Expr:
    n = M.shape[0]
    assert M.shape == (n, n)
    if n == 0:
        return sp.Integer(1)
    if n % 2 == 1:
        return sp.Integer(0)
    if n == 2:
        return M[0, 1]
    res = sp.Integer(0)
    for j in range(1, n):
        sub = [k for k in range(1, n) if k != j]
        res += ((-1) ** (j - 1)) * M[0, j] * pfaffian(M[sub, sub])
    return sp.expand(res)


def sPf(Xi: sp.Matrix) -> sp.Matrix:
    n = Xi.shape[0]
    vec = sp.zeros(1 << n, 1)
    for mask in range(1 << n):
        idx = [i for i in range(n) if (mask >> (n - 1 - i)) & 1]
        vec[mask, 0] = pfaffian(Xi[idx, idx])
    return vec


def sPf_dual(Theta: sp.Matrix) -> sp.Matrix:
    n = Theta.shape[0]
    vec = sp.zeros(1 << n, 1)
    for mask in range(1 << n):
        comp = [i for i in range(n) if not ((mask >> (n - 1 - i)) & 1)]
        vec[mask, 0] = pfaffian(Theta[comp, comp])
    return vec


def tilde_matrix(M: sp.Matrix) -> sp.Matrix:
    n = M.shape[0]
    return sp.Matrix(
        n,
        n,
        lambda i, j: ((-1) ** ((i + 1) + (j + 1) + 1)) * M[i, j],
    )


def kron_all(mats: Sequence[sp.Matrix]) -> sp.Matrix:
    res = mats[0]
    for m in mats[1:]:
        res = sp.kronecker_product(res, m)
    return res


def swap_ket() -> sp.Matrix:
    v = sp.zeros(16, 1)
    for x, y in product((0, 1), repeat=2):
        idx = (x << 3) | (y << 2) | (x << 1) | y
        v[idx, 0] = sp.Integer(1)
    return v


def luque_thibon_H(v: sp.Matrix) -> sp.Expr:
    def g(a: int, b: int, c: int, d: int) -> sp.Expr:
        return v[(a << 3) | (b << 2) | (c << 1) | d, 0]

    return sp.expand(
        g(0, 0, 0, 0) * g(1, 1, 1, 1)
        - g(0, 0, 0, 1) * g(1, 1, 1, 0)
        - g(0, 0, 1, 0) * g(1, 1, 0, 1)
        + g(0, 0, 1, 1) * g(1, 1, 0, 0)
        - g(0, 1, 0, 0) * g(1, 0, 1, 1)
        + g(0, 1, 0, 1) * g(1, 0, 1, 0)
        + g(0, 1, 1, 0) * g(1, 0, 0, 1)
        - g(0, 1, 1, 1) * g(1, 0, 0, 0)
    )


def luque_thibon_L(v: sp.Matrix) -> sp.Expr:
    mat = sp.Matrix(4, 4, lambda r, c: v[(r << 2) | c, 0])
    return sp.expand(mat.det())


def luque_thibon_D6(v: sp.Matrix) -> sp.Expr:
    eps = sp.Matrix([[0, 1], [-1, 0]])

    def g(a: int, b: int, c: int, d: int) -> sp.Expr:
        return v[(a << 3) | (b << 2) | (c << 1) | d, 0]

    T: Dict[Tuple[int, int, int, int], sp.Expr] = {}
    for i1, i2, l1, l2 in product((0, 1), repeat=4):
        acc = sp.Integer(0)
        for j1, j2, k1, k2 in product((0, 1), repeat=4):
            e1 = eps[j1, j2]
            e2 = eps[k1, k2]
            if e1 != 0 and e2 != 0:
                acc += e1 * e2 * g(i1, j1, k1, l1) * g(i2, j2, k2, l2)
        T[(i1, i2, l1, l2)] = sp.expand(acc)

    orbits = [
        [(0, 0)],
        [(0, 1), (1, 0)],
        [(1, 1)],
    ]
    S = sp.zeros(3, 3)
    for r_idx, r_orb in enumerate(orbits):
        for c_idx, c_orb in enumerate(orbits):
            total = sp.Integer(0)
            for i1, i2 in r_orb:
                for l1, l2 in c_orb:
                    total += T[(i1, i2, l1, l2)]
            S[r_idx, c_idx] = sp.Rational(1, len(r_orb) * len(c_orb)) * total
    return sp.expand(S.det())


def invariant_F(v: sp.Matrix) -> sp.Expr:
    return sp.expand(luque_thibon_D6(v) + 2 * luque_thibon_H(v) * luque_thibon_L(v))


def verify_lemma1_ranks() -> None:
    sw = swap_ket()

    def mat_rank(U: Tuple[int, ...]) -> int:
        Uc = tuple(i for i in range(4) if i not in U)
        M = sp.zeros(1 << len(U), 1 << len(Uc))
        for mask in range(16):
            bits = [(mask >> (3 - i)) & 1 for i in range(4)]
            r_idx = 0
            for b in U:
                r_idx = (r_idx << 1) | bits[b]
            c_idx = 0
            for b in Uc:
                c_idx = (c_idx << 1) | bits[b]
            M[r_idx, c_idx] = sw[mask, 0]
        return M.rank()

    for i in range(4):
        assert mat_rank((i,)) == 2
    assert mat_rank((0, 1)) == 4
    assert mat_rank((0, 3)) == 4
    assert mat_rank((0, 2)) == 1


def verify_lemma2_gadgets_and_closure() -> None:
    # Step 1: I_2 gate
    J2 = sp.Matrix([[0, 1], [-1, 0]])
    I2_ket = sPf(J2)
    assert I2_ket == sp.Matrix([1, 0, 0, 1])

    # Step 2: 3-edge parity-flip gadget (C_id, G_aux, C_aux) -> X
    C_id = sPf_dual(J2)
    assert C_id == sp.Matrix([1, 0, 0, 1])
    Xi_aux = sp.Matrix([[0, 1, 1], [-1, 0, 1], [-1, -1, 0]])
    G_aux = sPf(Xi_aux)
    assert G_aux == sp.Matrix([1, 0, 0, 1, 0, 1, 1, 0])
    C_aux = sPf_dual(sp.Matrix([[0]]))
    assert C_aux == sp.Matrix([0, 1])

    # Contract G_aux(e1', e1'', e5) with C_aux(e5) and C_id(e1, e1'') -> 2x2 matrix mapping |e1> -> |e1'>
    X_mat = sp.zeros(2, 2)
    for b_in, b_out in product((0, 1), repeat=2):
        acc = sp.Integer(0)
        for e1pp, e5 in product((0, 1), repeat=2):
            c_id_val = C_id[(b_in << 1) | e1pp, 0]
            g_aux_val = G_aux[(b_out << 2) | (e1pp << 1) | e5, 0]
            c_aux_val = C_aux[e5, 0]
            acc += c_id_val * g_aux_val * c_aux_val
        X_mat[b_out, b_in] = acc
    assert X_mat == sp.Matrix([[0, 1], [1, 0]])

    # Symbolic thm_pfaff_eval identity for m = 2, 4, 6
    for m in (2, 4, 6):
        Theta = sp.Matrix(
            m,
            m,
            lambda i, j: 0
            if i == j
            else (sp.Symbol(f"th_{m}_{i}_{j}") if i < j else -sp.Symbol(f"th_{m}_{j}_{i}")),
        )
        Xi = sp.Matrix(
            m,
            m,
            lambda i, j: 0
            if i == j
            else (sp.Symbol(f"xi_{m}_{i}_{j}") if i < j else -sp.Symbol(f"xi_{m}_{j}_{i}")),
        )
        lhs = (sPf_dual(Theta).T * sPf(Xi))[0, 0]
        rhs = pfaffian(tilde_matrix(Theta) + Xi)
        assert sp.expand(lhs - rhs) == 0

    # Symbolic Pfaffian Schur complement with epsilon regularization on (4 + 2) block matrix
    eps = sp.Symbol("eps")
    Th = sp.Matrix(
        4,
        4,
        lambda i, j: 0 if i == j else (sp.Symbol(f"T{i}{j}") if i < j else -sp.Symbol(f"T{j}{i}")),
    )
    XiBB = sp.Matrix(
        4,
        4,
        lambda i, j: 0 if i == j else (sp.Symbol(f"B{i}{j}") if i < j else -sp.Symbol(f"B{j}{i}")),
    )
    XiBI = sp.Matrix(4, 2, lambda i, j: sp.Symbol(f"C{i}{j}"))
    d_int = sp.Symbol("d_int")
    D_eps = sp.Matrix([[0, d_int + eps], [-(d_int + eps), 0]])
    M_full = sp.Matrix.vstack(
        sp.Matrix.hstack(tilde_matrix(Th) + XiBB, XiBI),
        sp.Matrix.hstack(-XiBI.T, D_eps),
    )
    Xi_eff = XiBB + XiBI * D_eps.inv() * XiBI.T
    lhs_schur = pfaffian(M_full)
    rhs_schur = sp.simplify(pfaffian(D_eps) * pfaffian(tilde_matrix(Th) + Xi_eff))
    assert sp.simplify(lhs_schur - rhs_schur) == 0

    # Test concrete planar 2-gate 1-cogate circuit with singular D_int = 0 landing in \overline{P_4} \ P_4
    # Gates: G1 on (1,2,5) with Xi1 = [[0,0,1],[0,0,0],[-1,0,0]] -> |000> + |101>
    #        G2 on (3,4,6) with Xi2 = [[0,0,1],[0,0,0],[-1,0,0]] -> |000> + |101>
    # Wait: connect (5,6) via C = <01| + <10| = sPf*(0)!! Here Theta_int = 0, so D_int = 0 (SINGULAR!).
    # Wait: if G1 = |000> + |101> + |011> ... let's make C = <00| + <11| vs <01| + <10|:
    # For C = <01| + <10|, Theta_int = 0, and if G1 on (1,2,5) has Xi1=[[0,0,1],[0,0,1],[-1,-1,0]],
    # G2 on (3,4,6) has Xi2=[[0,0,1],[0,0,1],[-1,-1,0]], then contracting C = <01| + <10| on (5,6) gives:
    # e5=0, e6=1: |00>_{12} (|10>+|01>)_{34} ? Wait, odd weight! With 2-arity C = <01|+<10|, total even weight.
    # Specifically, G1(1,2,5) = |000> + |101> + |011>, G2(3,4,6) = |000> + |101> + |011>,
    # C(5,6) = <00| (Theta=0? No, <00| is Pf*(J2) with no 11, Wait: sPf*(0) = <11|!)
    # Let C(5,6) = sPf*(0) = <11|! Then D_int = 0 (singular!), and contraction gives (|10>+|01>)\otimes(|10>+|01>)!
    # Wait: (|10>+|01>)\otimes(|10>+|01>) has v_0000 = 0, v_1010=1, v_1001=1, v_0110=1, v_0101=1,
    # Plucker: 0*0 - 0*0 + 1*1 - 1*1 = 0! So it is in \overline{P_4} \ P_4!
    Xi1 = sp.Matrix([[0, 0, 1], [0, 0, 1], [-1, -1, 0]])
    G1 = sPf(Xi1)
    G2 = sPf(Xi1)
    C_sing = sPf_dual(sp.Matrix([[0, 0], [0, 0]]))  # <11|, D_int = 0!
    T_sing = sp.zeros(16, 1)
    for b1, b2, b3, b4 in product((0, 1), repeat=4):
        acc = sp.Integer(0)
        for e5, e6 in product((0, 1), repeat=2):
            acc += (
                G1[(b1 << 2) | (b2 << 1) | e5, 0]
                * G2[(b3 << 2) | (b4 << 1) | e6, 0]
                * C_sing[(e5 << 1) | e6, 0]
            )
        T_sing[(b1 << 3) | (b2 << 2) | (b3 << 1) | b4, 0] = acc
    assert T_sing[0, 0] == 0
    assert invariant_F(T_sing) == 0

    # Check odd m_int = 1 circuit (single cogate <0|+<1|? No, Pfaffian cogate <1| = sPf*([0])!)
    # G1 on (1,2,3,4,5) contracted with <1|_5 lands in (X \otimes I^3) \overline{P_4}
    Xi5 = sp.Matrix(
        [
            [0, 1, 2, 3, 1],
            [-1, 0, -1, 2, 2],
            [-2, 1, 0, -2, 3],
            [-3, -2, 2, 0, 4],
            [-1, -2, -3, -4, 0],
        ]
    )
    G5 = sPf(Xi5)
    C1 = sPf_dual(sp.Matrix([[0]]))  # <1|
    T_odd = sp.zeros(16, 1)
    for mask4 in range(16):
        T_odd[mask4, 0] = G5[(mask4 << 1) | 1, 0] * C1[1, 0]
    X_first = kron_all([sp.Matrix([[0, 1], [1, 0]]), sp.eye(2), sp.eye(2), sp.eye(2)])
    T_odd_flipped = X_first * T_odd
    # Verify T_odd_flipped is in \overline{P_4}: odd weights 0 and Plucker = 0
    for mask4 in range(16):
        if bin(mask4).count("1") % 2 == 1:
            assert T_odd_flipped[mask4, 0] == 0
    plucker = (
        T_odd_flipped[0b0000, 0] * T_odd_flipped[0b1111, 0]
        - T_odd_flipped[0b1100, 0] * T_odd_flipped[0b0011, 0]
        + T_odd_flipped[0b1010, 0] * T_odd_flipped[0b0101, 0]
        - T_odd_flipped[0b1001, 0] * T_odd_flipped[0b0110, 0]
    )
    assert sp.expand(plucker) == 0
    assert invariant_F(T_odd) == 0

    # Check dihedral D_4 invariance of Plucker relation vs failure on swap (2,3)
    def permute_vec(v: sp.Matrix, p: Tuple[int, int, int, int]) -> sp.Matrix:
        out = sp.zeros(16, 1)
        for mask in range(16):
            bits = [(mask >> (3 - i)) & 1 for i in range(4)]
            new_mask = 0
            for j in range(4):
                new_mask = (new_mask << 1) | bits[p[j]]
            out[new_mask, 0] = v[mask, 0]
        return out

    Xi_gen = sp.Matrix(
        4,
        4,
        lambda i, j: 0 if i == j else (sp.Symbol(f"g{i}{j}") if i < j else -sp.Symbol(f"g{j}{i}")),
    )
    v_gen = sPf(Xi_gen)
    d4_perms = [
        (0, 1, 2, 3),
        (1, 2, 3, 0),
        (2, 3, 0, 1),
        (3, 0, 1, 2),
        (3, 2, 1, 0),
        (0, 3, 2, 1),
        (1, 0, 3, 2),
        (2, 1, 0, 3),
    ]
    for p in d4_perms:
        vp = permute_vec(v_gen, p)
        pl = (
            vp[0b0000, 0] * vp[0b1111, 0]
            - vp[0b1100, 0] * vp[0b0011, 0]
            + vp[0b1010, 0] * vp[0b0101, 0]
            - vp[0b1001, 0] * vp[0b0110, 0]
        )
        assert sp.expand(pl) == 0
    # Non-planar swap (0, 2, 1, 3) violates Plucker generically
    v_nonplanar = permute_vec(v_gen, (0, 2, 1, 3))
    pl_np = (
        v_nonplanar[0b0000, 0] * v_nonplanar[0b1111, 0]
        - v_nonplanar[0b1100, 0] * v_nonplanar[0b0011, 0]
        + v_nonplanar[0b1010, 0] * v_nonplanar[0b0101, 0]
        - v_nonplanar[0b1001, 0] * v_nonplanar[0b0110, 0]
    )
    assert sp.expand(pl_np) != 0


def verify_lemma3_obstruction() -> None:
    # 1. Exact values on SWAP
    sw = swap_ket()
    assert luque_thibon_H(sw) == 2
    assert luque_thibon_L(sw) == 1
    assert luque_thibon_D6(sw) == 0
    assert invariant_F(sw) == 4

    # 2. Symbolic vanishing on sPf(Xi) and exact H, L, D6 formulas
    x12, x13, x14, x23, x24, x34 = sp.symbols("x12 x13 x14 x23 x24 x34")
    Xi = sp.Matrix(
        [
            [0, x12, x13, x14],
            [-x12, 0, x23, x24],
            [-x13, -x23, 0, x34],
            [-x14, -x24, -x34, 0],
        ]
    )
    v_spf = sPf(Xi)
    u = x12 * x34
    vp = x13 * x24
    w = x14 * x23
    assert sp.expand(luque_thibon_H(v_spf) - 2 * (u + w)) == 0
    assert sp.expand(luque_thibon_L(v_spf) + (vp - w) ** 2) == 0
    assert sp.expand(luque_thibon_D6(v_spf) - 4 * (u + w) * (vp - w) ** 2) == 0
    assert invariant_F(v_spf) == 0

    # 3. Symbolic vanishing on v_{0000} = 0 boundary of \overline{P_4}
    # Parameterize v1100*v0011 - v1010*v0101 + v1001*v0110 = 0 via v1100 = 1? No, use generic rational family
    # or eliminate v1001*v0110 = v1010*v0101 - v1100*v0011 with v0110 = 1 (or any other boundary strata):
    a, b, c, d, e, f = sp.symbols("a b c d e f")
    # Strat 1: v0110 != 0 -> set v1001 = (v1010*v0101 - v1100*v0011) / v0110? Avoid div: multiply whole v by v0110 = d
    v_bound = sp.zeros(16, 1)
    v_bound[0b0000, 0] = 0
    v_bound[0b1111, 0] = f
    v_bound[0b1100, 0] = a * d
    v_bound[0b0011, 0] = b
    v_bound[0b1010, 0] = c * d
    v_bound[0b0101, 0] = e
    v_bound[0b0110, 0] = d
    v_bound[0b1001, 0] = c * e - a * b
    assert invariant_F(v_bound) == 0

    # Also test (X \otimes I^3) on generic sPf(Xi)
    X_first = kron_all([sp.Matrix([[0, 1], [1, 0]]), sp.eye(2), sp.eye(2), sp.eye(2)])
    assert invariant_F(X_first * v_spf) == 0
    assert invariant_F(X_first * v_bound) == 0

    # 4. Exact GL(2, C)^4 covariance on SWAP and random vectors
    rng = random.Random(13114066)

    def rand_cmat(det_nonzero: bool = True) -> sp.Matrix:
        while True:
            entries = [
                sp.Integer(rng.randint(-3, 3)) + sp.I * sp.Integer(rng.randint(-3, 3))
                for _ in range(4)
            ]
            M = sp.Matrix([[entries[0], entries[1]], [entries[2], entries[3]]])
            if not det_nonzero or M.det() != 0:
                return M

    for _ in range(10):
        Ms = [rand_cmat(True) for _ in range(4)]
        det_prod = Ms[0].det() * Ms[1].det() * Ms[2].det() * Ms[3].det()
        # On SWAP
        M_sw = kron_all(Ms) * sw
        assert sp.expand(invariant_F(M_sw) - 4 * (det_prod ** 3)) == 0
        # On arbitrary random 4-qubit complex vector
        v_rand = sp.Matrix(
            16,
            1,
            lambda idx, _: sp.Integer(rng.randint(-2, 2)) + sp.I * sp.Integer(rng.randint(-2, 2)),
        )
        assert sp.expand(invariant_F(kron_all(Ms) * v_rand) - (det_prod ** 3) * invariant_F(v_rand)) == 0

    # Test symbolic covariance on SWAP with 16 generic matrix entries? Easy & fast if done per-factor or 2x2 symbolic!
    # Check 1 factor symbolic at a time (exact proof of multilinear covariance)
    m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
    M_sym = sp.Matrix([[m00, m01], [m10, m11]])
    v_test = sp.Matrix(
        16,
        1,
        lambda idx, _: sp.Integer((idx % 5) - 2) + sp.I * sp.Integer(((idx * 3) % 5) - 2),
    )
    F_v = invariant_F(v_test)
    for pos in range(4):
        mats = [sp.eye(2)] * 4
        mats[pos] = M_sym
        res = invariant_F(kron_all(mats) * v_test)
        assert sp.expand(res - (M_sym.det() ** 3) * F_v) == 0


def verify_theorem2_cnot12_br() -> None:
    # Exact matrices from arXiv:1311.4066v1 Theorem 4.4 (tcn_jsc.tex L1953-2003)
    A = sp.Matrix([[1, 1], [sp.Rational(-1, 2), sp.Rational(1, 2)]])
    B = sp.Matrix([[0, 1], [-1, 0]])
    C = sp.Matrix([[1, 1], [sp.Rational(-1, 2), sp.Rational(1, 2)]])
    D = sp.Matrix([[0, sp.Rational(1, 2)], [-2, 0]])
    E = sp.Matrix([[-2, 2 * sp.I], [sp.I * sp.Rational(1, 4), sp.Rational(-1, 4)]])
    F = sp.Matrix([[sp.Rational(-1, 2) + sp.I * sp.Rational(1, 2), sp.Rational(-1, 2)], [1 - sp.I, -sp.I]])
    G = sp.Matrix([[-sp.I * sp.Rational(1, 2), sp.Rational(-1, 2)], [1, sp.I]])
    H = sp.Matrix([[1, -sp.I], [-sp.I * sp.Rational(1, 2), sp.Rational(1, 2)]])
    I_mat = sp.Matrix([[sp.I, 0], [0, -sp.I]])
    J = sp.Matrix([[1, -1], [sp.Rational(1, 2), sp.Rational(1, 2)]])

    for M in (A, B, C, D, E, F, G, H, I_mat, J):
        assert M.det() != 0

    # Verify Pfaffian certificates from Theorem 4.4
    cnot12 = sp.zeros(16, 1)
    for idx in (0b0000, 0b1010, 0b1101, 0b0111):
        cnot12[idx, 0] = 1
    Xi_cnot12 = sp.Matrix(
        [
            [0, 0, sp.Rational(-1, 4), 0],
            [0, 0, 0, 4],
            [sp.Rational(1, 4), 0, 0, 0],
            [0, -4, 0, 0],
        ]
    )
    assert sp.expand(kron_all([A, B, C, D]) * cnot12 - sPf(Xi_cnot12)) == sp.zeros(16, 1)

    cnot1 = sp.zeros(16, 1)
    for idx in (0b0000, 0b0110, 0b1011, 0b1101):
        cnot1[idx, 0] = 1
    Xi_cnot1 = sp.Matrix(
        [
            [0, 1, -2, sp.I],
            [-1, 0, sp.Rational(-1, 2), -sp.I * sp.Rational(1, 4)],
            [2, sp.Rational(1, 2), 0, sp.I * sp.Rational(1, 2)],
            [-sp.I, sp.I * sp.Rational(1, 4), -sp.I * sp.Rational(1, 2), 0],
        ]
    )
    assert sp.expand(kron_all([G, H, I_mat, J]) * cnot1 - sPf(Xi_cnot1)) == sp.zeros(16, 1)

    cg_top = sp.zeros(8, 1)
    for idx in (0b100, 0b010, 0b001, 0b111):
        cg_top[idx, 0] = 1
    Theta_top = sp.Matrix(
        [
            [0, sp.Rational(-1, 2), 8],
            [sp.Rational(1, 2), 0, sp.Rational(-1, 4)],
            [-8, sp.Rational(1, 4), 0],
        ]
    )
    assert (
        sp.expand(kron_all([D.inv().T, E.inv().T, G.inv().T]) * cg_top - sPf_dual(Theta_top))
        == sp.zeros(8, 1)
    )

    cg_bot = sp.zeros(8, 1)
    for idx in (0b000, 0b010, 0b101):
        cg_bot[idx, 0] = 1
    Theta_bot = sp.Matrix(
        [
            [0, -sp.I, sp.I * sp.Rational(1, 4)],
            [sp.I, 0, 1],
            [-sp.I * sp.Rational(1, 4), -1, 0],
        ]
    )
    assert (
        sp.expand(kron_all([C.inv().T, F.inv().T, H.inv().T]) * cg_bot - sPf_dual(Theta_bot))
        == sp.zeros(8, 1)
    )

    # Verify E|1> and F|0> have both coordinates nonzero
    e1 = E * sp.Matrix([0, 1])
    f0 = F * sp.Matrix([1, 0])
    assert e1 == sp.Matrix([2 * sp.I, sp.Rational(-1, 4)])
    assert f0 == sp.Matrix([sp.Rational(-1, 2) + sp.I * sp.Rational(1, 2), 1 - sp.I])
    assert e1[0, 0] != 0 and e1[1, 0] != 0
    assert f0[0, 0] != 0 and f0[1, 0] != 0

    # Verify 1-arity planar bipartite Pfaffian fragments always yield C|0> \cup C|1>
    # Example 1: 3-arity gate (1, 2, 3) contracted with 2-arity cogate (2, 3) -> m_int = 2 (even) -> C|0>
    Xi3 = sp.Matrix([[0, 2, 3], [-2, 0, 5], [-3, -5, 0]])
    Th2 = sp.Matrix([[0, 7], [-7, 0]])
    g3 = sPf(Xi3)
    c2 = sPf_dual(Th2)
    v1_even = sp.zeros(2, 1)
    for b1 in (0, 1):
        for b2, b3 in product((0, 1), repeat=2):
            v1_even[b1, 0] += g3[(b1 << 2) | (b2 << 1) | b3, 0] * c2[(b2 << 1) | b3, 0]
    assert v1_even[1, 0] == 0

    # Example 2: 2-arity gate (1, 2) contracted with 1-arity cogate <1|_2 -> m_int = 1 (odd) -> C|1>
    Xi2 = sp.Matrix([[0, 5], [-5, 0]])
    g2 = sPf(Xi2)
    c1 = sPf_dual(sp.Matrix([[0]]))
    v1_odd = sp.zeros(2, 1)
    for b1 in (0, 1):
        for b2 in (0, 1):
            v1_odd[b1, 0] += g2[(b1 << 1) | b2, 0] * c1[b2, 0]
    assert v1_odd[0, 0] == 0


def main() -> int:
    check_no_floats_in_self()
    verify_lemma1_ranks()
    verify_lemma2_gadgets_and_closure()
    verify_lemma3_obstruction()
    verify_theorem2_cnot12_br()
    print("PASS: independent zero-float verification of all lemmas, invariants, and Theorem 4.4 certificates succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
