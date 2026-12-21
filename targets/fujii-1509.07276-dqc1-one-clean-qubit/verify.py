#!/usr/bin/env python3
"""
Exact zero-float, zero-division, zero-pow, pure-stdlib verifier for:
  Fujii-Kobayashi-Morimae-Nishimura-Tamate-Tani (arXiv:1509.07276v1,
  ICALP 2016 LIPIcs 55:13:1-13:14, doi:10.4230/LIPIcs.ICALP.2016.13),
  Section 9 (Conclusion), Open Problem 1 (both one-sided and two-sided exponential
  error reduction using a single clean qubit).

All quantum amplitudes and density-matrix entries are represented in the exact
cyclotomic field Q(zeta_8) (zeta_8 = exp(i*pi/4), zeta_8^4 = -1, sqrt(2) = zeta_8 - zeta_8^3,
i = zeta_8^2) using fractions.Fraction tuples (ZERO floats, ZERO '/', ZERO '**').

Verifies:
  1. Exact {H, T, CNOT} algebraic identities: T X T^dag X = A = exp(-i*pi/4 Z),
     A X A^dag X = -i Z, exact 15-gate S-free {H, T, T^dag, CNOT} Toffoli (CCX;
     33 gates over {H, T, CNOT} via T^dag = T^7), and exact
     4-Toffoli Barenco C^3-X using 1 borrowed dirty ancilla (all 32 states).
  2. Exhaustive verification of the Barenco dirty-ancilla V-ladder F_j computing
     target ^= [AND_{i<j}(I_i != 00) AND (I_j == 00)] across ALL 2^(3j) basis
     states for j = 1..5 (up to 32,768 states), restoring all dirty ancillas.
  3. Exact full-Hilbert-space density-matrix simulation of C_T(V) (T=2, 7 qubits,
     dim=128) in Q(zeta_8) on concrete 2-clean-qubit circuits V:
       (3A) exact perfect completeness (p_rej=0, non-trivial H_perp) -> p_acc^(1) == 1;
       (3B) exact perfect soundness (p_acc=0, non-trivial H_perp) -> p_acc^(1)(C'_T) == 0;
       (3C) concrete NON-COMMUTING V ([Pi_0, Pi_1] != 0) coupling H_0 and H_perp via
            exact Pythagorean Givens rotations (both YES and NO regimes) -> exact
            verification of Lemma 2 (Frobenius projection rounding), Lemma 3
            (commutator Frobenius bound), and Theorem 2 (exact final acceptance
            probabilities vs 1 - 4T*sqrt(eps) and (3/4)^T + 4T*sqrt(eps)).
  4. Exact parameter-choice inequalities (3/4)^T < 2^{-(p+1)} and
     (4T)^2 * 2^{-q} <= 2^{-2(p+1)} for p = 1..200 in pure integer arithmetic.
"""

from fractions import Fraction
import itertools


# =============================================================================
# Exact Cyclotomic Field Q(zeta_8): c0 + c1*w + c2*w^2 + c3*w^3, w^4 = -1
# Note: i = w^2, sqrt(2) = w - w^3, 1/sqrt(2) = (w - w^3)/2, conj(w) = -w^3.
# =============================================================================
F0 = Fraction(0)
F1 = Fraction(1)
F_HALF = Fraction(1, 2)


class Cyc8:
    __slots__ = ("c0", "c1", "c2", "c3")

    def __init__(self, c0=F0, c1=F0, c2=F0, c3=F0):
        self.c0 = c0 if isinstance(c0, Fraction) else Fraction(c0)
        self.c1 = c1 if isinstance(c1, Fraction) else Fraction(c1)
        self.c2 = c2 if isinstance(c2, Fraction) else Fraction(c2)
        self.c3 = c3 if isinstance(c3, Fraction) else Fraction(c3)

    def __add__(self, o):
        return Cyc8(self.c0 + o.c0, self.c1 + o.c1, self.c2 + o.c2, self.c3 + o.c3)

    def __sub__(self, o):
        return Cyc8(self.c0 - o.c0, self.c1 - o.c1, self.c2 - o.c2, self.c3 - o.c3)

    def __neg__(self):
        return Cyc8(-self.c0, -self.c1, -self.c2, -self.c3)

    def __mul__(self, o):
        a0, a1, a2, a3 = self.c0, self.c1, self.c2, self.c3
        b0, b1, b2, b3 = o.c0, o.c1, o.c2, o.c3
        return Cyc8(
            a0 * b0 - a1 * b3 - a2 * b2 - a3 * b1,
            a0 * b1 + a1 * b0 - a2 * b3 - a3 * b2,
            a0 * b2 + a1 * b1 + a2 * b0 - a3 * b3,
            a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0,
        )

    def conj(self):
        # conj(1)=1, conj(w)=-w^3, conj(w^2)=-w^2, conj(w^3)=-w
        return Cyc8(self.c0, -self.c3, -self.c2, -self.c1)

    def norm_sq_real(self):
        # |z|^2 = z * conj(z) is in Q(sqrt(2)) = c0 + c1*(w - w^3) with c2 == 0, c1 + c3 == 0.
        # Returns (r0, r1) representing r0 + r1 * sqrt(2) (both exact Fractions).
        p = self * self.conj()
        assert p.c2 == F0 and p.c1 == -p.c3, f"Not real in Q(sqrt(2)): {p}"
        return (p.c0, p.c1)

    def __eq__(self, o):
        return (
            self.c0 == o.c0
            and self.c1 == o.c1
            and self.c2 == o.c2
            and self.c3 == o.c3
        )

    def __repr__(self):
        return f"Cyc8({self.c0}, {self.c1}, {self.c2}, {self.c3})"


C0 = Cyc8(F0)
C1 = Cyc8(F1)
CI = Cyc8(F0, F0, F1, F0)  # i = w^2
CMI = Cyc8(F0, F0, -F1, F0)  # -i
CW = Cyc8(F0, F1, F0, F0)  # w = exp(i*pi/4)
CWD = Cyc8(F0, F0, F0, -F1)  # w^{-1} = -w^3 = exp(-i*pi/4)
CINV_SQRT2 = Cyc8(F0, F_HALF, F0, -F_HALF)  # 1/sqrt(2) = (w - w^3)/2


def mat_mul(A, B):
    n = len(A)
    out = [[C0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        oi = out[i]
        for k in range(n):
            aik = Ai[k]
            if aik == C0:
                continue
            Bk = B[k]
            for j in range(n):
                if Bk[j] != C0:
                    oi[j] = oi[j] + aik * Bk[j]
    return out


def mat_dag(A):
    n = len(A)
    return [[A[j][i].conj() for j in range(n)] for i in range(n)]


def mat_sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def mat_eye(n):
    return [[C1 if i == j else C0 for j in range(n)] for i in range(n)]


def leq_qsqrt2(r0, r1, rhs):
    """Exact check r0 + r1 * sqrt(2) <= rhs for Fractions r0, r1, rhs (ZERO floats!)."""
    diff = rhs - r0  # check r1 * sqrt(2) <= diff
    if r1 == F0:
        return diff >= F0
    if r1 > F0:
        return diff >= F0 and (2 * r1 * r1 <= diff * diff)
    # r1 < 0: r1*sqrt(2) < 0, so holds iff diff >= 0 or (diff < 0 and |diff| <= |r1|*sqrt(2))
    return diff >= F0 or (diff * diff <= 2 * r1 * r1)


def geq_qsqrt2(r0, r1, rhs):
    """Exact check r0 + r1 * sqrt(2) >= rhs for Fractions r0, r1, rhs (ZERO floats!)."""
    return leq_qsqrt2(-r0, -r1, -rhs)


def mat_fro_sq(A):
    # Returns exact (r0, r1) for ||A||_F^2 = r0 + r1*sqrt(2)
    r0, r1 = F0, F0
    for row in A:
        for z in row:
            if z != C0:
                a0, a1 = z.norm_sq_real()
                r0 += a0
                r1 += a1
    return (r0, r1)


def apply_1q(state, nq, q, U2):
    """Apply 2x2 Cyc8 unitary U2 to qubit q (0 = MSB) of length-2^nq state vector."""
    bit = 1 << (nq - 1 - q)
    dim = 1 << nq
    u00, u01 = U2[0][0], U2[0][1]
    u10, u11 = U2[1][0], U2[1][1]
    out = list(state)
    for idx in range(dim):
        if (idx & bit) == 0:
            j = idx | bit
            a, b = state[idx], state[j]
            out[idx] = u00 * a + u01 * b
            out[j] = u10 * a + u11 * b
    return out


def apply_cnot(state, nq, ctrl, tgt):
    cbit = 1 << (nq - 1 - ctrl)
    tbit = 1 << (nq - 1 - tgt)
    dim = 1 << nq
    out = list(state)
    for idx in range(dim):
        if (idx & cbit) and (idx & tbit) == 0:
            j = idx | tbit
            out[idx], out[j] = state[j], state[idx]
    return out


# Standard {H, T, CNOT} 2x2 matrices
G_H = [[CINV_SQRT2, CINV_SQRT2], [CINV_SQRT2, -CINV_SQRT2]]
G_T = [[C1, C0], [C0, CW]]
G_TD = [[C1, C0], [C0, CWD]]
G_X = [[C0, C1], [C1, C0]]
G_Z = [[C1, C0], [C0, -C1]]
G_A = [[CWD, C0], [C0, CW]]  # exp(-i*pi/4 * Z)
G_AD = [[CW, C0], [C0, CWD]]


def apply_toffoli_htc(state, nq, c1, c2, tgt):
    """Exact 15-gate S-free {H, T, T^dag, CNOT} Toffoli (2H+6CNOT+4T+3T^dag; 33 gates over {H, T, CNOT} via T^dag=T^7; S-free simplification of Nielsen & Chuang Fig. 4.9's 16-gate circuit), 0 ancillas."""
    s = apply_1q(state, nq, tgt, G_H)
    s = apply_cnot(s, nq, c2, tgt)
    s = apply_1q(s, nq, tgt, G_TD)
    s = apply_cnot(s, nq, c1, tgt)
    s = apply_1q(s, nq, tgt, G_T)
    s = apply_cnot(s, nq, c2, tgt)
    s = apply_1q(s, nq, tgt, G_TD)
    s = apply_cnot(s, nq, c1, tgt)
    s = apply_1q(s, nq, c2, G_T)
    s = apply_1q(s, nq, tgt, G_T)
    s = apply_1q(s, nq, tgt, G_H)
    s = apply_cnot(s, nq, c1, c2)
    s = apply_1q(s, nq, c1, G_T)
    s = apply_1q(s, nq, c2, G_TD)
    s = apply_cnot(s, nq, c1, c2)
    return s


# =============================================================================
# TEST 1: Exact {H, T, CNOT} commutator, Toffoli, and Barenco C^3-X identities
# =============================================================================
def test_1_gate_identities():
    # T X T^dag X == A == exp(-i*pi/4 Z), T^dag X T X == A^dag
    assert mat_mul(mat_mul(G_T, G_X), mat_mul(G_TD, G_X)) == G_A
    assert mat_mul(mat_mul(G_TD, G_X), mat_mul(G_T, G_X)) == G_AD
    # A X A^dag X == -i Z
    comm = mat_mul(mat_mul(G_A, G_X), mat_mul(G_AD, G_X))
    assert comm == [[CMI, C0], [C0, CI]]
    # H * (-i Z) * H |0> = -i |1> and H * I * H |0> = |0>
    h_comm_h = mat_mul(mat_mul(G_H, comm), G_H)
    assert h_comm_h[0][0] == C0 and h_comm_h[1][0] == CMI
    assert mat_mul(G_H, G_H) == mat_eye(2)
    # T^4 = Z, H T^4 H = X, T^7 = T^dag
    t2 = mat_mul(G_T, G_T)
    t4 = mat_mul(t2, t2)
    t7 = mat_mul(mat_mul(t4, t2), G_T)
    assert t4 == G_Z and mat_mul(mat_mul(G_H, t4), G_H) == G_X and t7 == G_TD

    # Exact 15-gate S-free {H, T, T^dag, CNOT} Toffoli (33 gates over {H, T, CNOT}) on ALL 8 basis states
    for bits in range(8):
        st = [C1 if i == bits else C0 for i in range(8)]
        out = apply_toffoli_htc(st, 3, 0, 1, 2)
        c1, c2, t = (bits >> 2) & 1, (bits >> 1) & 1, bits & 1
        want_idx = (c1 << 2) | (c2 << 1) | (t ^ (c1 & c2))
        want = [C1 if i == want_idx else C0 for i in range(8)]
        assert out == want, (bits, out, want)

    # Exact 4-Toffoli Barenco C^3-X using 1 borrowed dirty ancilla (qubit 3) on ALL 32 states
    for bits in range(32):
        st = [C1 if i == bits else C0 for i in range(32)]
        # Controls: 0, 1, 2; dirty ancilla: 3; target: 4
        s = apply_toffoli_htc(st, 5, 0, 1, 3)
        s = apply_toffoli_htc(s, 5, 3, 2, 4)
        s = apply_toffoli_htc(s, 5, 0, 1, 3)
        s = apply_toffoli_htc(s, 5, 3, 2, 4)
        c1 = (bits >> 4) & 1
        c2 = (bits >> 3) & 1
        c3 = (bits >> 2) & 1
        anc = (bits >> 1) & 1
        tgt = bits & 1
        want_idx = (c1 << 4) | (c2 << 3) | (c3 << 2) | (anc << 1) | (tgt ^ (c1 & c2 & c3))
        want = [C1 if i == want_idx else C0 for i in range(32)]
        assert s == want, (bits, s, want)

    print("[TEST 1] {H, T, CNOT} commutator A=T X T^dag X, 15-gate {H,T,T^dag,CNOT} Toffoli (33 over {H,T,CNOT}), 4-Toffoli dirty C^3-X OK")


# =============================================================================
# TEST 2: Exhaustive Barenco dirty-ancilla V-ladder verification (j = 1..5)
# =============================================================================
def test_2_vladder():
    def toggle_not00(st, ctrl, i1, i2, tgt):
        st[tgt] ^= st[ctrl]
        if st[ctrl] == 1 and st[i1] == 0 and st[i2] == 0:
            st[tgt] ^= 1

    def toggle_eq00(st, ctrl, i1, i2, tgt):
        if st[ctrl] == 1 and st[i1] == 0 and st[i2] == 0:
            st[tgt] ^= 1

    def toggle_base_not00(st, i1, i2, tgt):
        st[tgt] ^= 1
        if st[i1] == 0 and st[i2] == 0:
            st[tgt] ^= 1

    def apply_Fj(st, j, I_pairs, anc, tgt):
        r = j - 1
        if r == 0:
            i1, i2 = I_pairs[0]
            if st[i1] == 0 and st[i2] == 0:
                st[tgt] ^= 1
            return
        # W_tgt
        toggle_eq00(st, anc[r - 1], I_pairs[r][0], I_pairs[r][1], tgt)
        # U_down
        for k in range(r - 1, 0, -1):
            toggle_not00(st, anc[k - 1], I_pairs[k][0], I_pairs[k][1], anc[k])
        toggle_base_not00(st, I_pairs[0][0], I_pairs[0][1], anc[0])
        # U_up
        for k in range(1, r):
            toggle_not00(st, anc[k - 1], I_pairs[k][0], I_pairs[k][1], anc[k])
        # W_tgt
        toggle_eq00(st, anc[r - 1], I_pairs[r][0], I_pairs[r][1], tgt)
        # U_down
        for k in range(r - 1, 0, -1):
            toggle_not00(st, anc[k - 1], I_pairs[k][0], I_pairs[k][1], anc[k])
        toggle_base_not00(st, I_pairs[0][0], I_pairs[0][1], anc[0])
        # U_up
        for k in range(1, r):
            toggle_not00(st, anc[k - 1], I_pairs[k][0], I_pairs[k][1], anc[k])

    for j in range(1, 6):
        r = j - 1
        nq = 2 * j + r + 1
        I_pairs = [(2 * k, 2 * k + 1) for k in range(j)]
        anc = [2 * j + k for k in range(r)]
        tgt = nq - 1
        for bits in itertools.product((0, 1), repeat=nq):
            st = list(bits)
            apply_Fj(st, j, I_pairs, anc, tgt)
            want_flip = (
                1
                if (
                    all((bits[2 * k] | bits[2 * k + 1]) == 1 for k in range(r))
                    and bits[2 * r] == 0
                    and bits[2 * r + 1] == 0
                )
                else 0
            )
            exp = list(bits)
            exp[tgt] ^= want_flip
            assert st == exp, (j, bits, st, exp)
    print("[TEST 2] Barenco dirty-ancilla V-ladder F_j (j=1..5, up to 32,768 states): 100% exact & dirty ancillas restored OK")


# =============================================================================
# TEST 3: Exact full-Hilbert-space density-matrix simulation of C_T(V) (T=2, 7 qubits)
#         and direct verification of Lemmas 2, 3 & Theorem 2 on non-commuting mixed V!
# =============================================================================
def build_block_unitary_givens(c_rat, s_rat, mode):
    """
    Build an exact 8x8 unitary V on 3 qubits (I = 2 indicator qubits, M = 1 work qubit;
    output qubit = qubit 0, so |0> = accept on indices 0..3, |1> = reject on indices 4..7).
    H_0 = span{|0>, |1>} (I == 00, dim d = 2), H_perp = span{|2>, ..., |7>} (dim 6).
    c_rat^2 + s_rat^2 == 1 (exact rational Pythagorean pair!).
    - mode == "EXACT_YES": V maps H_0 strictly into accept {|0>..|3>} (p_rej == 0),
      while applying nontrivial mixing on H_perp.
    - mode == "EXACT_NO": V maps H_0 strictly into reject {|4>..|7>} (p_acc == 0),
      while applying nontrivial mixing on H_perp.
    - mode == "NOISY_YES": V couples |0> (in H_0) with |4> (in H_perp, reject) and
      |1> (in H_0) with |5> (in H_perp, reject) via rotation [[c, -s], [s, c]],
      plus mixes |2>,|3> with |6>,|7> inside H_perp!
      Then p_rej(V) = s^2 (exact!) and [Pi_0, Pi_1] != 0!
    - mode == "NOISY_NO": V swaps |0><->|4>, |1><->|5> first, then applies rotation
      [[c, -s], [s, c]] on (|0>, |4>) and (|1>, |5>), plus mixes H_perp!
      Then p_acc(V) = s^2 (exact!) and [Pi_0, Pi_1] != 0!
    """
    assert c_rat * c_rat + s_rat * s_rat == F1
    cc = Cyc8(c_rat)
    cs = Cyc8(s_rat)
    V = mat_eye(8)
    # Always apply a nontrivial Hadamard-like mix inside H_perp between accept {2,3} and reject {6,7}
    # so H_perp is genuinely non-trivial and mixed!
    V[2][2] = CINV_SQRT2
    V[2][6] = CINV_SQRT2
    V[6][2] = CINV_SQRT2
    V[6][6] = -CINV_SQRT2
    V[3][3] = Cyc8(Fraction(3, 5))
    V[3][7] = Cyc8(Fraction(-4, 5))
    V[7][3] = Cyc8(Fraction(4, 5))
    V[7][7] = Cyc8(Fraction(3, 5))

    if mode == "EXACT_YES":
        # Swap |0> with |1> inside H_0 (stays in accept {0,1}!)
        V[0][0] = C0
        V[0][1] = C1
        V[1][0] = C1
        V[1][1] = C0
    elif mode == "EXACT_NO":
        # Swap |0> <-> |4> and |1> <-> |5> (maps H_0 strictly into reject {4,5}!)
        for a, b in ((0, 4), (1, 5)):
            V[a][a] = C0
            V[b][b] = C0
            V[a][b] = C1
            V[b][a] = C1
    elif mode == "NOISY_YES":
        # Rotate (0, 4) and (1, 5) by (c, s): |0> -> c|0> + s|4> (accept prob c^2, rej prob s^2!)
        for a, b in ((0, 4), (1, 5)):
            V[a][a] = cc
            V[a][b] = -cs
            V[b][a] = cs
            V[b][b] = cc
    elif mode == "NOISY_NO":
        # |0> -> s|0> + c|4>, |4> -> -c|0> + s|4> (accept prob s^2, rej prob c^2!)
        for a, b in ((0, 4), (1, 5)):
            V[a][a] = cs
            V[a][b] = -cc
            V[b][a] = cc
            V[b][b] = cs
    else:
        raise ValueError(mode)

    # Verify V is strictly unitary!
    assert mat_mul(mat_dag(V), V) == mat_eye(8)
    return V


def exact_p_acc_C2(V, complement_mode=False):
    """
    Compute the EXACT 1-clean-qubit acceptance probability of C_2(V) (or C'_2(V) when
    complement_mode=True) over Q(zeta_8) on 1 clean qubit q + 2 dirty 3-qubit blocks
    B_1, B_2 (total 7 qubits, Hilbert space dim 128), averaging over all 64 initial
    computational basis states |z1, z2> of (B_1, B_2) — exact mixed state (I_8/8)^2!
    Note: Barenco dirty ancillas D_anc are acted on as exact identity by F_j (proved
    exhaustively in Test 2), so factoring out D_anc is mathematically identical.
    """
    # If complement_mode: replace V by (X_out \otimes I) V, and flip q at the end!
    if complement_mode:
        Xout = [[C0] * 8 for _ in range(8)]
        for idx in range(8):
            Xout[idx ^ 4][idx] = C1
        V_eff = mat_mul(Xout, V)
    else:
        V_eff = V
    Vd = mat_dag(V_eff)

    # Precompute 16x16 U_B = (I_q \otimes V^dag) CNOT_{out -> q} (I_q \otimes V) on (q, B_j)
    # Basis index for (q, b): (q << 3) | b, where out is MSB of b (bit 2 of b, i.e. b >= 4).
    # First compute Pi_1 = V^dag |1><1|_out V (8x8)
    P_rej_out = [[C1 if (i == j and i >= 4) else C0 for j in range(8)] for i in range(8)]
    Pi1 = mat_mul(Vd, mat_mul(P_rej_out, V_eff))
    assert mat_mul(Pi1, Pi1) == Pi1  # exact projection!

    # Build 16x16 U_B = Pi_1 \otimes X_q + (I_8 - Pi_1) \otimes I_q
    UB = [[C0] * 16 for _ in range(16)]
    for b_out in range(8):
        for b_in in range(8):
            p = Pi1[b_out][b_in]
            i_minus_p = (C1 if b_out == b_in else C0) - p
            # Same q
            UB[b_out][b_in] = i_minus_p
            UB[8 + b_out][8 + b_in] = i_minus_p
            # Flipped q
            UB[b_out][8 + b_in] = p
            UB[8 + b_out][b_in] = p
    assert mat_mul(mat_dag(UB), UB) == mat_eye(16)

    # Helper to apply 16x16 UB to (q, B_1) or (q, B_2) on a 128-dim state vector
    # 7-bit index: (q << 6) | (b1 << 3) | b2
    def apply_UB_block1(st):
        out = [C0] * 128
        for b2 in range(8):
            for qb1_out in range(16):
                q_o = qb1_out >> 3
                b1_o = qb1_out & 7
                idx_o = (q_o << 6) | (b1_o << 3) | b2
                acc = C0
                row = UB[qb1_out]
                for qb1_in in range(16):
                    coeff = row[qb1_in]
                    if coeff == C0:
                        continue
                    q_i = qb1_in >> 3
                    b1_i = qb1_in & 7
                    val = st[(q_i << 6) | (b1_i << 3) | b2]
                    if val != C0:
                        acc = acc + coeff * val
                out[idx_o] = acc
        return out

    def apply_UB_block2(st):
        out = [C0] * 128
        for b1 in range(8):
            for qb2_out in range(16):
                q_o = qb2_out >> 3
                b2_o = qb2_out & 7
                idx_o = (q_o << 6) | (b1 << 3) | b2_o
                acc = C0
                row = UB[qb2_out]
                for qb2_in in range(16):
                    coeff = row[qb2_in]
                    if coeff == C0:
                        continue
                    q_i = qb2_in >> 3
                    b2_i = qb2_in & 7
                    val = st[(q_i << 6) | (b1 << 3) | b2_i]
                    if val != C0:
                        acc = acc + coeff * val
                out[idx_o] = acc
        return out

    def apply_UA_ctrl(st, block_idx, dagger=False):
        # Applies A (or A^dag) to q iff (block_idx==1 and b1 < 2) or (block_idx==2 and b1 >= 2 and b2 < 2)
        ph0 = CW if dagger else CWD
        ph1 = CWD if dagger else CW
        out = list(st)
        for idx in range(128):
            if out[idx] == C0:
                continue
            q = idx >> 6
            b1 = (idx >> 3) & 7
            b2 = idx & 7
            cond = (b1 < 2) if block_idx == 1 else (b1 >= 2 and b2 < 2)
            if cond:
                out[idx] = out[idx] * (ph0 if q == 0 else ph1)
        return out

    # Average acceptance probability over all 64 basis states (b1, b2) of the maximally mixed blocks!
    total_acc_r0 = F0
    total_acc_r1 = F0
    for b1 in range(8):
        for b2 in range(8):
            # Initial state: |+>_q |b1> |b2>
            st = [C0] * 128
            st[(0 << 6) | (b1 << 3) | b2] = CINV_SQRT2
            st[(1 << 6) | (b1 << 3) | b2] = CINV_SQRT2
            # Step j=1: U_{A,1} U_{B,1} U_{A,1}^dag U_{B,1}^dag
            st = apply_UB_block1(st)
            st = apply_UA_ctrl(st, 1, dagger=True)
            st = apply_UB_block1(st)
            st = apply_UA_ctrl(st, 1, dagger=False)
            # Step j=2: ctrl-U_{A,2} U_{B,2} ctrl-U_{A,2}^dag U_{B,2}^dag
            st = apply_UB_block2(st)
            st = apply_UA_ctrl(st, 2, dagger=True)
            st = apply_UB_block2(st)
            st = apply_UA_ctrl(st, 2, dagger=False)
            # Final H_q (and X_q if complement_mode)
            st = apply_1q(st, 7, 0, G_H)
            if complement_mode:
                st = apply_1q(st, 7, 0, G_X)
            # Sum |amp|^2 on q == 0 (indices 0..63)
            for idx in range(64):
                if st[idx] != C0:
                    r0, r1 = st[idx].norm_sq_real()
                    total_acc_r0 += r0
                    total_acc_r1 += r1
    return (total_acc_r0 * Fraction(1, 64), total_acc_r1 * Fraction(1, 64)), Pi1, UB


def test_3_mixed_state_simulation():
    # (3A) Exact perfect completeness (p_rej == 0, non-trivial H_perp)
    V_yes = build_block_unitary_givens(F1, F0, "EXACT_YES")
    (p_acc_yes_0, p_acc_yes_1), _, _ = exact_p_acc_C2(V_yes, complement_mode=False)
    assert p_acc_yes_0 == F1 and p_acc_yes_1 == F0, (p_acc_yes_0, p_acc_yes_1)

    # (3B) Exact perfect soundness (p_acc == 0, non-trivial H_perp)
    V_no = build_block_unitary_givens(F1, F0, "EXACT_NO")
    (p_acc_no_0, p_acc_no_1), _, _ = exact_p_acc_C2(V_no, complement_mode=True)
    assert p_acc_no_0 == F0 and p_acc_no_1 == F0, (p_acc_no_0, p_acc_no_1)

    # (3C) Concrete NON-COMMUTING two-sided error V via exact Pythagorean triple (2499, 100, 2501):
    #   c = 2499/2501, s = 100/2501 => eps = (100/2501)^2, sqrt(eps) = 100/2501 (EXACT RATIONAL!)
    c_rat = Fraction(2499, 2501)
    s_rat = Fraction(100, 2501)
    eps = s_rat * s_rat
    sqrt_eps = s_rat
    d = 2  # rank(Pi_0) = 2^m = 2

    # --- NOISY YES ---
    V_ny = build_block_unitary_givens(c_rat, s_rat, "NOISY_YES")
    (p_ny_0, p_ny_1), Pi1_ny, UB_ny = exact_p_acc_C2(V_ny, complement_mode=False)
    Pi0 = [[C1 if (i == j and i < 2) else C0 for j in range(8)] for i in range(8)]
    assert mat_mul(Pi0, Pi1_ny) != mat_mul(Pi1_ny, Pi0)
    tr_Pi0_Pi1 = (Pi1_ny[0][0] + Pi1_ny[1][1]).c0
    assert tr_Pi0_Pi1 == Fraction(d) * eps
    bound_yes = F1 - Fraction(8) * sqrt_eps
    assert geq_qsqrt2(p_ny_0, p_ny_1, bound_yes), ((p_ny_0, p_ny_1), bound_yes)

    # --- NOISY NO ---
    V_nn = build_block_unitary_givens(c_rat, s_rat, "NOISY_NO")
    (p_nn_0, p_nn_1), Pi1_nn, UB_nn = exact_p_acc_C2(V_nn, complement_mode=False)
    assert mat_mul(Pi0, Pi1_nn) != mat_mul(Pi1_nn, Pi0)
    tr_Pi0_I_minus_Pi1 = (C1 - Pi1_nn[0][0] + C1 - Pi1_nn[1][1]).c0
    assert tr_Pi0_I_minus_Pi1 == Fraction(d) * eps
    # Verify Lemma 2 & Lemma 3 explicitly on the NOISY_YES instance:
    Pi1_tilde = [list(row) for row in Pi1_ny]
    for i in range(2):
        for j in range(8):
            Pi1_tilde[i][j] = C0
            Pi1_tilde[j][i] = C0
    Pi1_tilde[4][4] = C1
    Pi1_tilde[5][5] = C1
    assert mat_mul(Pi1_tilde, Pi1_tilde) == Pi1_tilde
    assert mat_mul(Pi0, Pi1_tilde) == mat_mul(Pi1_tilde, Pi0)
    fro_pi_0, fro_pi_1 = mat_fro_sq(mat_sub(Pi1_ny, Pi1_tilde))
    assert leq_qsqrt2(fro_pi_0, fro_pi_1, Fraction(3 * d) * eps)

    # Compute exact K - K_tilde Frobenius norm (Lemma 3: ||K - K_tilde||_F^2 <= 64*d*eps)
    UB_tilde = [[C0] * 16 for _ in range(16)]
    for bo in range(8):
        for bi in range(8):
            p = Pi1_tilde[bo][bi]
            ip = (C1 if bo == bi else C0) - p
            UB_tilde[bo][bi] = ip
            UB_tilde[8 + bo][8 + bi] = ip
            UB_tilde[bo][8 + bi] = p
            UB_tilde[8 + bo][bi] = p
    UA = mat_eye(16)
    for b in range(2):
        UA[b][b] = CWD
        UA[8 + b][8 + b] = CW
    UAd = mat_dag(UA)
    K_real = mat_mul(mat_mul(UA, UB_ny), mat_mul(UAd, UB_ny))
    K_ideal = mat_mul(mat_mul(UA, UB_tilde), mat_mul(UAd, UB_tilde))
    assert K_ideal == mat_eye(16)
    fro_K_0, fro_K_1 = mat_fro_sq(mat_sub(K_real, K_ideal))
    assert leq_qsqrt2(fro_K_0, fro_K_1, Fraction(64 * d) * eps)

    # Verify Theorem 2 NO bound: p_acc^(1)(C_2(V_nn)) <= (3/4)^2 + 4*T*sqrt(eps)
    bound_no = Fraction(9, 16) + Fraction(8) * sqrt_eps
    assert leq_qsqrt2(p_nn_0, p_nn_1, bound_no), ((p_nn_0, p_nn_1), bound_no)

    print(
        f"[TEST 3] Exact Q(zeta_8) 7-qubit mixed-state C_2(V): "
        f"EXACT_YES={p_acc_yes_0}, EXACT_NO={p_acc_no_0}, "
        f"NOISY_YES=({p_ny_0})+({p_ny_1})*sqrt(2) >= {bound_yes}, "
        f"NOISY_NO=({p_nn_0})+({p_nn_1})*sqrt(2) <= {bound_no}, "
        f"Lemma 2 ||dPi||_F^2 <= 3*d*eps, Lemma 3 ||dK||_F^2 <= 64*d*eps OK"
    )


# =============================================================================
# TEST 4: Exact pure-integer parameter bounds for p = 1..200
# =============================================================================
def test_4_parameters():
    for p in range(1, 201):
        T = 3 * p + 3
        # ceil(log2(8*T)) via bit_length (pure integer!)
        k_log = (8 * T - 1).bit_length()
        q = 2 * p + 2 * k_log + 2
        # Check (3/4)^T < 2^{-(p+1)}  <=>  3^T * 2^(p+1) < 4^T = 2^(2T)
        lhs_t = 1
        for _ in range(T):
            lhs_t *= 3
        assert (lhs_t << (p + 1)) < (1 << (2 * T)), (p, T)
        # Check (4*T)^2 * 2^{-q} <= 2^{-2*(p+1)}  <=>  (4*T)^2 * 2^(2p+2) <= 2^q
        assert ((4 * T) * (4 * T)) << (2 * p + 2) <= (1 << q), (p, T, q)
    print("[TEST 4] Exact integer parameter bounds verified for all p = 1..200 OK")


def main():
    test_1_gate_identities()
    test_2_vladder()
    test_3_mixed_state_simulation()
    test_4_parameters()
    print("PASS")


if __name__ == "__main__":
    main()
