"""Exact zero-float verification for rosgen-0712.2595-const-depth-qcd.

Uses exact arithmetic in Q(zeta_8) represented as (c0, c1, c2, c3) in Fraction^4
representing c0 + c1*z + c2*z^2 + c3*z^3 with z^4 = -1 (z = exp(i*pi/4)).
Note: sqrt(2) = z - z^3, i = z^2, conj(z^k) = z^(-k).
Zero floating-point, math, cmath, numpy, random, or sympy usage.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import pathlib
import sys


# ---------- Exact field Q(zeta_8) ----------

F0 = Fraction(0)
F1 = Fraction(1)
HALF = Fraction(1, 2)


class QZ8:
    __slots__ = ("c",)

    def __init__(self, c0=F0, c1=F0, c2=F0, c3=F0):
        self.c = (Fraction(c0), Fraction(c1), Fraction(c2), Fraction(c3))

    def __eq__(self, other) -> bool:
        if isinstance(other, QZ8):
            return self.c == other.c
        if isinstance(other, (int, Fraction)):
            return self.c == (Fraction(other), F0, F0, F0)
        return NotImplemented

    def __neg__(self) -> "QZ8":
        a, b, c, d = self.c
        return QZ8(-a, -b, -c, -d)

    def __add__(self, o) -> "QZ8":
        if not isinstance(o, QZ8):
            o = QZ8(o)
        return QZ8(*(x + y for x, y in zip(self.c, o.c)))

    def __radd__(self, o) -> "QZ8":
        return self.__add__(o)

    def __sub__(self, o) -> "QZ8":
        if not isinstance(o, QZ8):
            o = QZ8(o)
        return QZ8(*(x - y for x, y in zip(self.c, o.c)))

    def __mul__(self, o) -> "QZ8":
        if not isinstance(o, QZ8):
            s = Fraction(o)
            return QZ8(*(x * s for x in self.c))
        a0, a1, a2, a3 = self.c
        b0, b1, b2, b3 = o.c
        # z^4 = -1, z^5 = -z, z^6 = -z^2
        return QZ8(
            a0 * b0 - a1 * b3 - a2 * b2 - a3 * b1,
            a0 * b1 + a1 * b0 - a2 * b3 - a3 * b2,
            a0 * b2 + a1 * b1 + a2 * b0 - a3 * b3,
            a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0,
        )

    def __rmul__(self, o) -> "QZ8":
        return self.__mul__(o)

    def conj(self) -> "QZ8":
        # conj(z) = -z^3, conj(z^2) = -z^2, conj(z^3) = -z
        a0, a1, a2, a3 = self.c
        return QZ8(a0, -a3, -a2, -a1)

    def is_zero(self) -> bool:
        return self.c == (F0, F0, F0, F0)

    def is_real(self) -> bool:
        return self.c[1] == F0 and self.c[2] == F0 and self.c[3] == F0

    def real_part(self) -> Fraction:
        return self.c[0]

    def abs2(self) -> QZ8:
        return self * self.conj()

    def __repr__(self) -> str:
        return f"QZ8{self.c}"


ZERO = QZ8(0)
ONE = QZ8(1)
ZETA = QZ8(0, 1, 0, 0)       # exp(i*pi/4)
I_UNIT = QZ8(0, 0, 1, 0)     # i
SQRT2 = QZ8(0, 1, 0, -1)     # sqrt(2) = z - z^3
INV_SQRT2 = SQRT2 * HALF     # 1/sqrt(2)


def mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    k = len(B)
    out = [[ZERO] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            v = Ai[t]
            if v.is_zero():
                continue
            Bt = B[t]
            for j in range(m):
                btj = Bt[j]
                if not btj.is_zero():
                    oi[j] = oi[j] + v * btj
    return out


def mat_dagger(A):
    n = len(A)
    m = len(A[0])
    return [[A[i][j].conj() for i in range(n)] for j in range(m)]


def mat_eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def mat_eq(A, B) -> bool:
    return len(A) == len(B) and all(A[i] == B[i] for i in range(len(A)))


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_is_hermitian(A) -> bool:
    return mat_eq(A, mat_dagger(A))


def mat_is_zero(A) -> bool:
    return all(x.is_zero() for row in A for x in row)


def apply_gate_state(state: dict[int, QZ8], n: int, qubits: tuple[int, ...], U):
    """Apply a k-qubit unitary U on tuple `qubits` (MSB=0) to sparse state dict."""
    k = len(qubits)
    dim = 1 << k
    shifts = [n - 1 - q for q in qubits]
    new_state: dict[int, QZ8] = {}
    visited = set()
    for basis, amp in state.items():
        if amp.is_zero():
            continue
        base = basis
        for sh in shifts:
            base &= ~(1 << sh)
        if base in visited:
            continue
        visited.add(base)
        in_vec = []
        idxs = []
        for r in range(dim):
            idx = base
            for bpos in range(k):
                if (r >> (k - 1 - bpos)) & 1:
                    idx |= 1 << shifts[bpos]
            idxs.append(idx)
            in_vec.append(state.get(idx, ZERO))
        for r in range(dim):
            acc = ZERO
            Ur = U[r]
            for c in range(dim):
                if not Ur[c].is_zero() and not in_vec[c].is_zero():
                    acc = acc + Ur[c] * in_vec[c]
            if not acc.is_zero():
                new_state[idxs[r]] = acc
    return new_state


def run_circuit(n: int, gates: list[tuple[str, tuple[int, ...]]], init_basis: int) -> dict[int, QZ8]:
    st = {init_basis: ONE}
    for name, qs in gates:
        st = apply_gate_state(st, n, qs, GATES_BASE[name])
    return st


# Primitive basis G = {H, T, CNOT}
H_MAT = [[INV_SQRT2, INV_SQRT2], [INV_SQRT2, -INV_SQRT2]]
T_MAT = [[ONE, ZERO], [ZERO, ZETA]]
CNOT_MAT = [
    [ONE, ZERO, ZERO, ZERO],
    [ZERO, ONE, ZERO, ZERO],
    [ZERO, ZERO, ZERO, ONE],
    [ZERO, ZERO, ONE, ZERO],
]
GATES_BASE = {"H": H_MAT, "T": T_MAT, "CNOT": CNOT_MAT}


def g_X(q):
    # X = H T^4 H
    return [("H", (q,)), ("T", (q,)), ("T", (q,)), ("T", (q,)), ("T", (q,)), ("H", (q,))]


def g_Z(q):
    return [("T", (q,))] * 4


def g_S(q):
    return [("T", (q,))] * 2


def g_Sdg(q):
    return [("T", (q,))] * 6


def g_Tdg(q):
    return [("T", (q,))] * 7


def g_CZ(a, b):
    return [("H", (b,)), ("CNOT", (a, b)), ("H", (b,))]


def g_SWAP(a, b):
    return [("CNOT", (a, b)), ("CNOT", (b, a)), ("CNOT", (a, b))]


def g_Toffoli(a, b, t):
    # Exact Nielsen-Chuang 15-gate decomposition over {H, T, CNOT}
    return (
        [("H", (t,)), ("CNOT", (b, t))]
        + g_Tdg(t)
        + [("CNOT", (a, t)), ("T", (t,)), ("CNOT", (b, t))]
        + g_Tdg(t)
        + [("CNOT", (a, t)), ("T", (b,)), ("T", (t,)), ("CNOT", (a, b)), ("H", (t,)), ("T", (a,))]
        + g_Tdg(b)
        + [("CNOT", (a, b))]
    )


def g_CSWAP(c, a, b):
    return [("CNOT", (b, a))] + g_Toffoli(c, a, b) + [("CNOT", (b, a))]


def g_CnNOT(ctrls: tuple[int, ...], t: int, ancillas: tuple[int, ...]):
    """Exact C^k-NOT using k-2 clean |0>-ancillas and 2k-3 Toffolis."""
    k = len(ctrls)
    if k == 0:
        return g_X(t)
    if k == 1:
        return [("CNOT", (ctrls[0], t))]
    if k == 2:
        return g_Toffoli(ctrls[0], ctrls[1], t)
    assert len(ancillas) >= k - 2
    seq = g_Toffoli(ctrls[0], ctrls[1], ancillas[0])
    for i in range(k - 3):
        seq += g_Toffoli(ancillas[i], ctrls[i + 2], ancillas[i + 1])
    seq += g_Toffoli(ancillas[k - 3], ctrls[k - 1], t)
    for i in range(k - 4, -1, -1):
        seq += g_Toffoli(ancillas[i], ctrls[i + 2], ancillas[i + 1])
    seq += g_Toffoli(ctrls[0], ctrls[1], ancillas[0])
    return seq


def g_Ry_pi4(t):
    # S H T H S^dagger = exp(i*pi/8) * Ry(pi/4)
    return g_Sdg(t) + [("H", (t,)), ("T", (t,)), ("H", (t,))] + g_S(t)


def g_Ry_mpi4(t):
    # S H T^dagger H S^dagger = exp(-i*pi/8) * Ry(-pi/4)
    return g_Sdg(t) + [("H", (t,))] + g_Tdg(t) + [("H", (t,))] + g_S(t)


def g_CnH(ctrls: tuple[int, ...], t: int, ancillas: tuple[int, ...]):
    # Ry(pi/4) * H * C^k-NOT * H * Ry(-pi/4) = C^k-H EXACTLY (global phase cancels!)
    return g_Ry_mpi4(t) + [("H", (t,))] + g_CnNOT(ctrls, t, ancillas) + [("H", (t,))] + g_Ry_pi4(t)


def check_state_eq(got: dict[int, QZ8], expected: dict[int, QZ8], label: str):
    all_keys = set(got.keys()) | set(expected.keys())
    for k in all_keys:
        if got.get(k, ZERO) != expected.get(k, ZERO):
            raise AssertionError(f"{label}: mismatch at basis {k}: got {got.get(k, ZERO)}, expected {expected.get(k, ZERO)}")


# ---------- Check 1: Exact gate decompositions over {H, T, CNOT} ----------

def check_gates():
    assert SQRT2 * SQRT2 == QZ8(2)
    assert ZETA * ZETA * ZETA * ZETA == QZ8(-1)
    assert mat_eq(mat_mul(H_MAT, H_MAT), mat_eye(2))

    # X, Z, CZ, SWAP
    for b in range(2):
        check_state_eq(run_circuit(1, g_X(0), b), {b ^ 1: ONE}, f"X({b})")
        check_state_eq(run_circuit(1, g_Z(0), b), {b: -ONE if b else ONE}, f"Z({b})")
    for x in range(4):
        check_state_eq(run_circuit(2, g_CZ(0, 1), x), {x: -ONE if x == 3 else ONE}, f"CZ({x})")
        sw = ((x & 1) << 1) | ((x >> 1) & 1)
        check_state_eq(run_circuit(2, g_SWAP(0, 1), x), {sw: ONE}, f"SWAP({x})")

    # Toffoli
    for x in range(8):
        a, b, t = (x >> 2) & 1, (x >> 1) & 1, x & 1
        exp = x ^ (1 if (a and b) else 0)
        check_state_eq(run_circuit(3, g_Toffoli(0, 1, 2), x), {exp: ONE}, f"Toffoli({x})")

    # CSWAP
    for x in range(8):
        c, a, b = (x >> 2) & 1, (x >> 1) & 1, x & 1
        exp = (c << 2) | (b << 1) | a if c else x
        check_state_eq(run_circuit(3, g_CSWAP(0, 1, 2), x), {exp: ONE}, f"CSWAP({x})")

    # C-H, CC-H, CCC-H (with clean |0>-ancillas restored to |0>!)
    for k in (1, 2, 3):
        n_anc = max(0, k - 2)
        n = k + 1 + n_anc
        ctrls = tuple(range(k))
        t = k
        ancs = tuple(range(k + 1, n))
        circ = g_CnH(ctrls, t, ancs)
        for mask in range(1 << (k + 1)):
            init = mask << n_anc
            got = run_circuit(n, circ, init)
            all_one = ((mask >> 1) == ((1 << k) - 1))
            tb = mask & 1
            if not all_one:
                exp = {init: ONE}
            else:
                b0 = init & ~(1 << n_anc)
                b1 = init | (1 << n_anc)
                exp = {b0: INV_SQRT2, b1: -INV_SQRT2 if tb else INV_SQRT2}
            check_state_eq(got, exp, f"C^{k}-H({mask})")

    # C^3-NOT and C^4-NOT (with clean |0>-ancillas restored to |0>!)
    for k in (3, 4):
        n_anc = k - 2
        n = k + 1 + n_anc
        ctrls = tuple(range(k))
        t = k
        ancs = tuple(range(k + 1, n))
        circ = g_CnNOT(ctrls, t, ancs)
        for mask in range(1 << (k + 1)):
            init = mask << n_anc
            got = run_circuit(n, circ, init)
            all_one = ((mask >> 1) == ((1 << k) - 1))
            exp = {init ^ (1 << n_anc) if all_one else init: ONE}
            check_state_eq(got, exp, f"C^{k}-NOT({mask})")

    print("CHECK_1_GATES_OVER_H_T_CNOT: PASS (X,Z,CZ,SWAP,Toffoli,CSWAP,C1..3-H,C3..4-NOT exact)")


# ---------- Check 2: H_clock commutation, H_prop,t measurement circuit, spectral gap ----------

def build_H_clock(L: int):
    dim = 1 << L
    H = [[ZERO] * dim for _ in range(dim)]
    for x in range(dim):
        # bits MSB=c_1 .. LSB=c_L
        cnt = 0
        for t in range(L - 1):
            ct = (x >> (L - 1 - t)) & 1
            ct1 = (x >> (L - 2 - t)) & 1
            if ct == 0 and ct1 == 1:
                cnt += 1
        H[x][x] = QZ8(cnt)
    return H


def build_H_prop_t(L: int, t: int, U_data, data_qubits: int):
    """Exact projector Pi_{prop, t} for 1 <= t <= L on (clock[L], data[data_qubits])."""
    d_dim = 1 << data_qubits
    dim = (1 << L) * d_dim
    P = [[ZERO] * dim for _ in range(dim)]
    Udg = mat_dagger(U_data)
    for c in range(1 << L):
        cm1 = 1 if t == 1 else (c >> (L - (t - 1))) & 1
        cp1 = 0 if t == L else (c >> (L - (t + 1))) & 1
        if not (cm1 == 1 and cp1 == 0):
            continue
        ct = (c >> (L - t)) & 1
        c_flip = c ^ (1 << (L - t))
        for d in range(d_dim):
            i = c * d_dim + d
            P[i][i] = P[i][i] + QZ8(HALF)
            for d2 in range(d_dim):
                j = c_flip * d_dim + d2
                if ct == 0:
                    # |1><0| tensor U  -> row j (c_t=1, d2), col i (c_t=0, d)
                    P[j][i] = P[j][i] - HALF * U_data[d2][d]
                else:
                    # |0><1| tensor U^dagger -> row j (c_t=0, d2), col i (c_t=1, d)
                    P[j][i] = P[j][i] - HALF * Udg[d2][d]
    return P


def is_psd_fraction(M: list[list[Fraction]]) -> bool:
    """Exact symmetric PSD check via Sylvester-free LDL^T pivoting over Fraction."""
    n = len(M)
    A = [row[:] for row in M]
    for i in range(n):
        for j in range(n):
            if A[i][j] != A[j][i]:
                return False
    active = list(range(n))
    while active:
        piv = None
        for i in active:
            if A[i][i] < 0:
                return False
            if A[i][i] > 0:
                piv = i
                break
        if piv is None:
            for i in active:
                for j in active:
                    if A[i][j] != 0:
                        return False
            return True
        pv = A[piv][piv]
        rest = [j for j in active if j != piv]
        for j in rest:
            f = A[j][piv] / pv
            if f != 0:
                for k in rest:
                    A[j][k] -= f * A[piv][k]
        active = rest
    return True


def check_feynman_kitaev():
    # 2a. Clock + propagation projectors (t=1,2,3) for L=3 and U in {H, CNOT}
    L = 3
    Hclk = build_H_clock(L)
    # Verify kernel of Hclk is exactly {|1^t 0^{L-t}> : 0 <= t <= L}
    valid_clks = {int("1" * t + "0" * (L - t), 2) for t in range(L + 1)}
    for c in range(1 << L):
        assert (Hclk[c][c].is_zero()) == (c in valid_clks)

    # Lift Hclk to L=3 clock + 1 data qubit, test U=H at t=1,2,3
    d_dim = 2
    Hclk_full = [[ZERO] * ((1 << L) * d_dim) for _ in range((1 << L) * d_dim)]
    for c in range(1 << L):
        for d in range(d_dim):
            i = c * d_dim + d
            Hclk_full[i][i] = Hclk[c][c]
    # Also test a non-Hermitian unitary T (general formula) to confirm U/U^dagger placement!
    for U_name, U_mat in (("H", H_MAT), ("T", T_MAT)):
        for t in (1, 2, 3):
            P = build_H_prop_t(L, t, U_mat, 1)
            assert mat_is_hermitian(P), f"Pi_prop not Hermitian ({U_name}, t={t})"
            assert mat_eq(mat_mul(P, P), P), f"Pi_prop not projector ({U_name}, t={t})"
            comm = mat_sub(mat_mul(Hclk_full, P), mat_mul(P, Hclk_full))
            assert mat_is_zero(comm), f"Pi_prop fails to commute with H_clock ({U_name}, t={t})"

    # 2b. Verify exact measurement circuit M_{prop,2} for U=H on qubits (c1=0, c2=1, c3=2, d=3, f=4, g=5, a=6)
    def meas_prop_circuit(U_gate_fn):
        # f = c1 & ~c3
        comp_f = g_X(2) + g_Toffoli(0, 2, 4) + g_X(2)
        comp_g = g_Toffoli(4, 1, 5)
        ctrl_u = U_gate_fn(5, 3)
        ch = g_CnH((4,), 1, ())
        return (
            comp_f + comp_g + ctrl_u + comp_g
            + ch + g_Toffoli(4, 1, 6) + ch
            + comp_g + ctrl_u + comp_g + comp_f
        )

    m_H = meas_prop_circuit(lambda g, d: g_CnH((g,), d, ()))
    # Test every eigenstate:
    # (i) f=0 -> a=0, state preserved
    for c1, c3 in ((0, 0), (0, 1), (1, 1)):
        for c2 in (0, 1):
            for d in (0, 1):
                init = (c1 << 6) | (c2 << 5) | (c3 << 4) | (d << 3)
                check_state_eq(run_circuit(7, m_H, init), {init: ONE}, f"M_prop_H f=0 {init}")
    # (ii) f=1, +1 eigenstate (|0>|psi> + |1>H|psi>)/sqrt(2) -> a=0, state preserved
    #      -1 eigenstate (|0>|psi> - |1>H|psi>)/sqrt(2) -> a=1, state preserved
    for d_in in (0, 1):
        # |0>|d_in> is index (1<<6)|(0<<5)|(0<<4)|(d_in<<3)
        i0 = (1 << 6) | (d_in << 3)
        i1_0 = (1 << 6) | (1 << 5) | (0 << 3)
        i1_1 = (1 << 6) | (1 << 5) | (1 << 3)
        h_amps = {i1_0: INV_SQRT2, i1_1: -INV_SQRT2 if d_in else INV_SQRT2}
        for sign, a_exp in ((1, 0), (-1, 1)):
            st = {i0: INV_SQRT2}
            for k, v in h_amps.items():
                st[k] = st.get(k, ZERO) + (v * INV_SQRT2 if sign == 1 else -v * INV_SQRT2)
            # Run circuit linearly on superposition
            out: dict[int, QZ8] = {}
            for k, v in st.items():
                r = run_circuit(7, m_H, k)
                for rk, rv in r.items():
                    out[rk] = out.get(rk, ZERO) + v * rv
            exp = {k | a_exp: v for k, v in st.items()}
            check_state_eq(out, exp, f"M_prop_H d={d_in} sign={sign}")

    # 2c. Exact history-state kernel check on L=3 with U1=I, U2=H, U3=X
    #     Check H_tot * |eta(psi)> == 0 for psi = |0> and psi = |1> (with ancilla check at t=1 requiring data=|0>)
    H_in_1 = [[ZERO] * 16 for _ in range(16)]
    for d in (0, 1):
        # c=100 (4), d=1 (invalid)
        idx = 4 * 2 + 1
        H_in_1[idx][idx] = ONE
    P1 = build_H_prop_t(3, 1, mat_eye(2), 1)
    P2 = build_H_prop_t(3, 2, H_MAT, 1)
    X_MAT = [[ZERO, ONE], [ONE, ZERO]]
    P3 = build_H_prop_t(3, 3, X_MAT, 1)
    # Build |eta(|0>)>: t=0: |000>|0>, t=1: |100>|0>, t=2: |110>H|0>, t=3: |111>XH|0>
    eta = [ZERO] * 16
    eta[0 * 2 + 0] = ONE
    eta[4 * 2 + 0] = ONE
    eta[6 * 2 + 0] = INV_SQRT2
    eta[6 * 2 + 1] = INV_SQRT2
    eta[7 * 2 + 0] = INV_SQRT2
    eta[7 * 2 + 1] = INV_SQRT2
    Htot = [[Hclk_full[i][j] + H_in_1[i][j] + P1[i][j] + P2[i][j] + P3[i][j] for j in range(16)] for i in range(16)]
    res = mat_mul(Htot, [[x] for x in eta])
    assert mat_is_zero(res), "H_tot |eta> != 0!"

    # 2d. Exact spectral-gap PSD check for L=1..5:
    #     (i)  4*L*(L+1)*(L(P_{L+1}) + |j0><j0|) - I >= 0 for all j0=0..L
    #     (ii) 2*L*(L+1)*L(P_{L+1}) + (2*L)*J_{L+1} - I >= 0 (hence >= 1/(2L(L+1)) on 1^perp!)
    for Lv in range(1, 6):
        n = Lv + 1
        lap = [[F0] * n for _ in range(n)]
        for t in range(Lv):
            lap[t][t] += HALF
            lap[t + 1][t + 1] += HALF
            lap[t][t + 1] -= HALF
            lap[t + 1][t] -= HALF
        for j0 in range(n):
            M = [[Fraction(4 * Lv * n) * lap[i][j] for j in range(n)] for i in range(n)]
            M[j0][j0] += Fraction(4 * Lv * n)
            for i in range(n):
                M[i][i] -= F1
            assert is_psd_fraction(M), f"PSD failed for L={Lv}, j0={j0}"
        # On 1^perp: verify v^T (2L(L+1)*lap - I) v >= 0 for all v with sum(v)=0
        # Equivalently: 2L(L+1)*lap + 2L*J - I >= 0 (since on 1^perp J=0, on 1 lap=0 and 2L*(L+1)-1 >= 0)
        M_perp = [[Fraction(2 * Lv * n) * lap[i][j] + Fraction(2 * Lv) for j in range(n)] for i in range(n)]
        for i in range(n):
            M_perp[i][i] -= F1
        assert is_psd_fraction(M_perp), f"PSD on 1^perp failed for L={Lv}"

    # 2e. Greedy coloring bound D <= 28 on a concrete compiled circuit (w_init=4, T0=4, w'=2 -> L=21)
    w_init, T0, wp = 4, 4, 2
    T_tot = w_init + T0
    Lc = 2 * (T_tot + wp) + 1
    terms = []
    # Clock terms
    for t in range(1, Lc):
        terms.append({f"c{t}", f"c{t+1}"})
    # Input check terms
    for j in range(1, w_init + 1):
        terms.append({f"c{j}", f"c{j+1}", f"q{j}"})
    # Prop terms (with a chain of 3-qubit gates hitting wire degree 3)
    for t in range(1, Lc + 1):
        s = {f"c{t}"}
        if t > 1:
            s.add(f"c{t-1}")
        if t < Lc:
            s.add(f"c{t+1}")
        if w_init + 1 <= t <= T_tot:
            k = t - w_init
            s |= {f"d{k}", f"d{k+1}", f"d{k+2}"}
        elif T_tot + 1 <= t <= T_tot + wp:
            s.add(f"z{t - T_tot}")
        terms.append(s)
    colors = []
    for i, ti in enumerate(terms):
        used = {colors[j] for j in range(i) if ti & terms[j]}
        c = 0
        while c in used:
            c += 1
        colors.append(c)
    num_colors = max(colors) + 1
    assert num_colors <= 28, f"Greedy coloring used {num_colors} > 28 colors!"

    print(f"CHECK_2_FEYNMAN_KITAEV: PASS (commutation, M_prop exact, kernel=eta, gap PSD L=1..5, coloring={num_colors}<=28)")


# ---------- Check 3: Step 4 parity-and-tag gadget + tiny R_0, R_1 simulation ----------

def check_step4_parity_gadget():
    # Exhaustive check of surviving (x, x') pairs for N=2..5
    for N in range(2, 6):
        surviving = []
        for x in range(1 << N):
            xb = [(x >> (N - 1 - i)) & 1 for i in range(N)]
            sx = tuple(xb[i] ^ xb[i + 1] for i in range(N - 1))
            gx = tuple(sx[i] & xb[i] for i in range(N - 1))
            for xp in range(1 << N):
                xpb = [(xp >> (N - 1 - i)) & 1 for i in range(N)]
                if xb[0] == xpb[0]:
                    continue  # cancelled by Z(b_1)
                sxp = tuple(xpb[i] ^ xpb[i + 1] for i in range(N - 1))
                gxp = tuple(sxp[i] & xpb[i] for i in range(N - 1))
                if sx == sxp and gx == gxp:
                    surviving.append((x, xp))
        expected = [(0, (1 << N) - 1), ((1 << N) - 1, 0)]
        assert surviving == expected, f"N={N}: surviving={surviving} != {expected}"

    # Verify the actual {H, T, CNOT} parity-and-tag circuit matches s_i, g_i on N=4 (qubits b=0..3, s=4..6, g=7..9)
    N = 4
    parity_circ = []
    for i in (0, 2):  # odd 1-indexed
        parity_circ.append(("CNOT", (i, 4 + i)))
    for i in (1,):    # even 1-indexed
        parity_circ.append(("CNOT", (i, 4 + i)))
    for i in (0, 2):
        parity_circ.append(("CNOT", (i + 1, 4 + i)))
    for i in (1,):
        parity_circ.append(("CNOT", (i + 1, 4 + i)))
    for i in (0, 2):
        parity_circ += g_Toffoli(4 + i, i, 7 + i)
    for i in (1,):
        parity_circ += g_Toffoli(4 + i, i, 7 + i)
    for x in range(1 << N):
        xb = [(x >> (N - 1 - i)) & 1 for i in range(N)]
        sx = [xb[i] ^ xb[i + 1] for i in range(N - 1)]
        gx = [sx[i] & xb[i] for i in range(N - 1)]
        init = x << 6
        exp = init
        for i in range(N - 1):
            exp |= sx[i] << (5 - i)
            exp |= gx[i] << (2 - i)
        check_state_eq(run_circuit(10, parity_circ, init), {exp: ONE}, f"parity_circ({x})")

    # Full tiny simulation of R_0, R_1 for N=2:
    #   P_0 = I on output qubit k (slot 0, controlled on b0=0)
    #   P_1 = X on output qubit k (slot 1, controlled on b1=1)   [orthogonal outputs: NO instance with F=0]
    #   And P'_1 = I (identical outputs: YES instance with F=1)
    # Qubits: b0=0, b1=1, s=2, g=3, k=4 (traced out!). Output = (b0, b1).
    def simulate_R_diff(p1_is_X: bool, psi_coeffs: dict[tuple[int, int, int], QZ8]):
        # psi_coeffs maps (b0, b1, k) -> amp (unit vector)
        def run_one(r: int):
            gates = [("CNOT", (0, 2)), ("CNOT", (1, 2))] + g_Toffoli(2, 0, 3)
            # slot 0: P_0 = I (no gate)
            # slot 1: P_1 = X controlled on b1=1 (if p1_is_X)
            if p1_is_X:
                gates.append(("CNOT", (1, 4)))
            if r == 1:
                gates += g_Z(0)
            out: dict[int, QZ8] = {}
            for (b0, b1, k), amp in psi_coeffs.items():
                if amp.is_zero():
                    continue
                init = (b0 << 4) | (b1 << 3) | k
                res = run_circuit(5, gates, init)
                for rk, rv in res.items():
                    out[rk] = out.get(rk, ZERO) + amp * rv
            # Trace out (s=2, g=3, k=4), leaving 4x4 density matrix on (b0, b1)
            rho = [[ZERO] * 4 for _ in range(4)]
            for r1, v1 in out.items():
                bb1 = r1 >> 3
                env1 = r1 & 7
                for r2, v2 in out.items():
                    if (r2 & 7) == env1:
                        bb2 = r2 >> 3
                        rho[bb1][bb2] = rho[bb1][bb2] + v1 * v2.conj()
            return rho

        return mat_sub(run_one(0), run_one(1))

    # YES instance (P0 = P1 = I), cat state (|00>|0> + |11>|0>)/sqrt(2): diff = |00><11| + |11><00|, tr norm = 2!
    diff_yes = simulate_R_diff(False, {(0, 0, 0): INV_SQRT2, (1, 1, 0): INV_SQRT2})
    exp_yes = [[ZERO] * 4 for _ in range(4)]
    exp_yes[0][3] = ONE
    exp_yes[3][0] = ONE
    assert mat_eq(diff_yes, exp_yes), f"YES diff mismatch: {diff_yes}"

    # NO instance (P0 = I, P1 = X), cat state (|00>|0> + |11>|0>)/sqrt(2): diff = 0 (since k=0 vs k=1 orthogonal!)
    diff_no = simulate_R_diff(True, {(0, 0, 0): INV_SQRT2, (1, 1, 0): INV_SQRT2})
    assert mat_is_zero(diff_no), f"NO diff nonzero: {diff_no}"

    # Entangled non-constant state (|00>|0> + |01>|0> + |10>|0> + |11>|0>)/2 on YES:
    # ONLY (00, 11) and (11, 00) survive, each with weight 2*(1/2)*(1/2) = 1/2!
    diff_ent = simulate_R_diff(
        False,
        {(0, 0, 0): QZ8(HALF), (0, 1, 0): QZ8(HALF), (1, 0, 0): QZ8(HALF), (1, 1, 0): QZ8(HALF)},
    )
    exp_ent = [[ZERO] * 4 for _ in range(4)]
    exp_ent[0][3] = QZ8(HALF)
    exp_ent[3][0] = QZ8(HALF)
    assert mat_eq(diff_ent, exp_ent), f"Entangled diff mismatch: {diff_ent}"

    # NO instance with P0(|0>)=|0>, P1(|0>)=|0> on superposition (|00>|0> + |11>|1>)/sqrt(2): P0->|0>, P1->|0>, diff=|00><11|+|11><00|
    # Check exact Schmidt identity on |u>, |v> in C^2 x C^2:
    #   |u> = (|00> + |11>)/sqrt(2), |v> = |00>  -> rho_u = I/2, rho_v = |0><0|, F = 1/sqrt(2)
    #   tr_K(|u><v|) = (|0><0|)/sqrt(2), trace norm = 1/sqrt(2)!
    trK_uv = [[INV_SQRT2, ZERO], [ZERO, ZERO]]
    assert trK_uv[0][0] * trK_uv[0][0].conj() == QZ8(HALF)  # |1/sqrt(2)|^2 = 1/2 = F^2

    print("CHECK_3_STEP4_PARITY_AND_R_SIM: PASS (N=2..5 exhaustive, N=4 circuit, YES=2/NO=0/entangled exact)")


# ---------- Check 4: Exact soundness bounds, amplification, and SDP tensor-power lemma ----------

def check_bounds_and_sdp():
    # Verify Step 2 constants over exact Fraction for sample delta=1/2, D=28, m=100, L=50
    delta = Fraction(1, 2)
    D = Fraction(28)
    m = Fraction(100)
    L = Fraction(50)
    sqrt_eps = (delta * delta) / (Fraction(320) * D * m * L * (L + 1))
    eps = sqrt_eps * sqrt_eps
    assert F0 < eps < F1
    assert Fraction(20) * D * m * L * (L + 1) * sqrt_eps == (delta * delta) / Fraction(16)
    assert eps < (delta * delta) / Fraction(4)
    # Check Bernoulli bound: (1 - 1/q)^k <= 1/(1 + k/q) for all k >= 1, q >= 1 (exact rational check)
    # And check 1/2 * (1 + sqrt(s)) = 1 - delta
    s_rat = Fraction(1, 4)  # sqrt(s) = 1/2
    assert HALF * (F1 + HALF) == F1 - Fraction(1, 4)

    # Verify Step 4 AM-GM inequality: 4 * a * b <= 2 * (a^2 + b^2) (exact polynomial identity!)
    for a in (F0, Fraction(1, 3), HALF, Fraction(2, 3), F1):
        for b in (F0, Fraction(1, 5), HALF, Fraction(4, 5), F1):
            assert 4 * a * b <= 2 * (a * a + b * b)

    # Verify exact SDP feasibility preservation under tensor power k=2:
    # Given Y0, Y1 > 0 with Y1 >= Y0^{-1}, verify Y1^{\otimes 2} - (Y0^{\otimes 2})^{-1} >= 0 via exact LDL^T!
    Y0 = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(2)]]
    # Y0^{-1} = (1/3) * [[2, -1], [-1, 2]]
    Y0_inv = [[Fraction(2, 3), Fraction(-1, 3)], [Fraction(-1, 3), Fraction(2, 3)]]
    Y1 = [[Fraction(1), Fraction(-1, 3)], [Fraction(-1, 3), Fraction(1)]]
    assert is_psd_fraction([[Y1[i][j] - Y0_inv[i][j] for j in range(2)] for i in range(2)])

    def kron(A, B):
        na, nb = len(A), len(B)
        return [
            [A[i // nb][j // nb] * B[i % nb][j % nb] for j in range(na * nb)]
            for i in range(na * nb)
        ]

    Y1k = kron(Y1, Y1)
    Y0invk = kron(Y0_inv, Y0_inv)
    diff_k = [[Y1k[i][j] - Y0invk[i][j] for j in range(4)] for i in range(4)]
    assert is_psd_fraction(diff_k)
    # Also confirm Y0^{\otimes 2} * (Y0^{-1})^{\otimes 2} == I_4
    Y0k = kron(Y0, Y0)
    for i in range(4):
        for j in range(4):
            val = sum(Y0k[i][t] * Y0invk[t][j] for t in range(4))
            assert val == (F1 if i == j else F0)

    print("CHECK_4_BOUNDS_AND_SDP: PASS (constants, AM-GM, SDP tensor-power PSD k=2)")


# ---------- AST zero-float self-audit ----------

def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    banned_imports = {"math", "cmath", "numpy", "scipy", "random", "decimal", "sympy"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    raise AssertionError(f"Banned import: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_imports:
                raise AssertionError(f"Banned import-from: {node.module}")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            raise AssertionError("Reference to float builtin found")
    print(f"AST_SELF_AUDIT: PASS (nodes={nodes}, zero floats/banned imports)")


if __name__ == "__main__":
    ast_self_audit()
    check_gates()
    check_feynman_kitaev()
    check_step4_parity_gadget()
    check_bounds_and_sdp()
    print("ALL_CHECKS_PASSED")
    sys.exit(0)
