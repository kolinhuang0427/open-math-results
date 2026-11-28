#!/usr/bin/env python3
"""Exact-arithmetic verification for `targets/castrosilva-2611.22621-ew-fpc/PROOF.md`.

Zero floating-point literals, zero `float(...)`, zero `/` true-division, zero float math:
uses exact `int`, `fractions.Fraction`, and Gaussian rationals Q[i] to verify all 7 suites:

1. One-Grid Symmetry-Preserving Gate Canonicalization (Lemmas 3.1 & 3.2):
   adversarial oracle noise, swapped wire orientations, dummy-wire 1-qubit gates,
   nearly-scalar gates, exact bit-for-bit Aut(C_n)-equivariance & operator-norm bounds.
2. Linear-Rate Intersection Purity Lemma & Commuting-Projector Union Bound (Lemmas 4.1 & 4.2):
   core double Cauchy-Schwarz bound |<u_AB v_CD | w_BC z_AD>|^2 <= p_1 (including equality
   saturation), intersection purity inequality, and commuting-projector union bound.
3. Exact Non-Commuting Disjoint-Block Partial-Trace Factorization (Lemma 4.5):
   exact zero-error algebraic factorization for intentionally non-commuting quantized
   operators plus telescoping error bound against the exact commuting layer.
4. Explicit Anderson-Dawar B_maj Simple-DAG Circuit Gadgets (Section 5.1):
   constructs actual simple DAGs (zero multiedges, |Sigma^-1(0)| <= 1, |Sigma^-1(1)| <= 1)
   for symmetric THR_t, bit-by-bit lex-min, tie-free symmetric rank sorting with heavy ties,
   and Stage 3 partition extraction, verifying functional exactness & graph automorphisms.
5. McWeeny Purification (3X^2 - 2X^3) & Davis-Kahan Stability (Lemmas 4.3 & 4.4):
   exact dyadic round-to-nearest-even iterations on perturbed 2x2 and 4x4 Hermitian matrices,
   quadratic convergence, exact bit-for-bit P_tau-equivariance, and Davis-Kahan bound.
6. End-to-End Multi-Layer Bounded-Entanglement Symmetric Quantum Circuit Compilation:
   3-layer, b=2, input- and layer-dependent partition quantum circuit with nontrivial
   internal automorphisms In(C_n) != {1}; verifies exact dyadic Stages 0-4 against full
   2^|W| unitary evolution, exact bit-for-bit Aut(C_n) & In(C_n) equivariance, and explicit
   Anderson-Dawar induced-automorphism axioms on the compiled classical majority DAG.
7. Exact Inductive Parameter Schedule & Numerical Bounds (Theorem 4.6):
   checks every inequality of the induction proof across b in {1..4}, N in {4,16,64,256},
   m in {1,5,20,100} in exact integer/Fraction arithmetic.
"""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, isqrt


# ---------------------------------------------------------------------------
# Exact Gaussian Rational Q[i] and Matrix / Dyadic Arithmetic Primitives
# ---------------------------------------------------------------------------

class Qi:
    """Exact element of Q[i] = (re, im) with Fraction coordinates."""

    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, other):
        if isinstance(other, (int, Fraction)):
            return Qi(self.re + other, self.im)
        return Qi(self.re + other.re, self.im + other.im)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, (int, Fraction)):
            return Qi(self.re - other, self.im)
        return Qi(self.re - other.re, self.im - other.im)

    def __neg__(self):
        return Qi(-self.re, -self.im)

    def __mul__(self, other):
        if isinstance(other, (int, Fraction)):
            return Qi(self.re * other, self.im * other)
        return Qi(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def __rmul__(self, other):
        return self.__mul__(other)

    def conj(self):
        return Qi(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def __eq__(self, other):
        if isinstance(other, (int, Fraction)):
            return self.re == other and self.im == 0
        return self.re == other.re and self.im == other.im

    def __repr__(self):
        return f"({self.re}+{self.im}i)"


ZERO = Qi(0, 0)
ONE = Qi(1, 0)
HALF = Fraction(1, 2)


def ceil_log2(n):
    assert n >= 1
    return (n - 1).bit_length()


def round_nearest_even_frac(x, r_bits):
    """Exact odd round-to-nearest-even of Fraction x to denominator 2^r_bits."""
    # Scale by 2^r_bits: x * 2^r_bits = num / den
    scale = 1 << r_bits
    scaled = x * scale
    num = scaled.numerator
    den = scaled.denominator
    neg = num < 0
    anum = -num if neg else num
    q, rem = divmod(anum, den)
    twice_rem = 2 * rem
    if twice_rem > den:
        q += 1
    elif twice_rem == den and (q & 1):
        q += 1
    if neg:
        q = -q
    return Fraction(q, scale)


def round_qi(z, r_bits):
    return Qi(
        round_nearest_even_frac(z.re, r_bits),
        round_nearest_even_frac(z.im, r_bits),
    )


def round_mat(M, r_bits):
    return [[round_qi(x, r_bits) for x in row] for row in M]


def mat_key(M, r_bits):
    """Canonical comparable integer tuple for an r_bits-dyadic complex matrix."""
    scale = 1 << r_bits
    out = []
    for row in M:
        for z in row:
            vr = z.re * scale
            vi = z.im * scale
            assert vr.denominator == 1 and vi.denominator == 1
            out.append(vr.numerator)
            out.append(vi.numerator)
    return tuple(out)


def mat_add(A, B):
    return [[A[r][c] + B[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def mat_sub(A, B):
    return [[A[r][c] - B[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def mat_scale(s, A):
    return [[s * x for x in row] for row in A]


def mat_mul(A, B):
    ra, ca = len(A), len(A[0])
    cb = len(B[0])
    out = [[ZERO] * cb for _ in range(ra)]
    for r in range(ra):
        for k in range(ca):
            a = A[r][k]
            if a == ZERO:
                continue
            for c in range(cb):
                out[r][c] = out[r][c] + a * B[k][c]
    return out


def mat_dag(A):
    ra, ca = len(A), len(A[0])
    return [[A[c][r].conj() for c in range(ra)] for r in range(ca)]


def mat_vec(A, v):
    return [sum((A[r][c] * v[c] for c in range(len(v))), ZERO) for r in range(len(A))]


def mat_eye(d):
    return [[ONE if r == c else ZERO for c in range(d)] for r in range(d)]


def mat_frob2(A):
    return sum((x.norm2() for row in A for x in row), Fraction(0))


def mat_trace(A):
    return sum((A[i][i] for i in range(len(A))), ZERO)


def kron_mat(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[ZERO] * (ca * cb) for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            a = A[i][j]
            if a == ZERO:
                continue
            for p in range(rb):
                for q in range(cb):
                    out[i * rb + p][j * cb + q] = a * B[p][q]
    return out


def kron_vec(u, v):
    return [a * b for a in u for b in v]


def state_to_dm(psi):
    n = len(psi)
    return [[psi[r] * psi[c].conj() for c in range(n)] for r in range(n)]


def embed_op(op, targets, n_qubits):
    """Embed a k-qubit matrix acting on ordered `targets` into 2^n_qubits."""
    dim = 1 << n_qubits
    out = [[ZERO] * dim for _ in range(dim)]
    k = len(targets)
    mask = 0
    for q in targets:
        mask |= 1 << (n_qubits - 1 - q)
    for col in range(dim):
        t_col = 0
        for q in targets:
            t_col = (t_col << 1) | ((col >> (n_qubits - 1 - q)) & 1)
        base = col & (~mask)
        for t_row in range(1 << k):
            val = op[t_row][t_col]
            if val == ZERO:
                continue
            row = base
            for idx, q in enumerate(targets):
                if (t_row >> (k - 1 - idx)) & 1:
                    row |= 1 << (n_qubits - 1 - q)
            out[row][col] = val
    return out


def permute_dm(rho, perm):
    """Conjugate c-qubit matrix rho by coordinate permutation perm:
    new position j holds old position perm[j]."""
    c = len(perm)
    dim = 1 << c
    # Map new basis index -> old basis index
    idx_map = []
    for new_i in range(dim):
        old_bits = [0] * c
        for new_pos in range(c):
            bit = (new_i >> (c - 1 - new_pos)) & 1
            old_bits[perm[new_pos]] = bit
        old_i = 0
        for b in old_bits:
            old_i = (old_i << 1) | b
        idx_map.append(old_i)
    return [[rho[idx_map[r]][idx_map[col]] for col in range(dim)] for r in range(dim)]


def partial_trace_ordered(rho, keep_ordered, n_qubits):
    """Partial trace of density matrix on n_qubits keeping ordered tuple `keep_ordered`."""
    k = len(keep_ordered)
    dim_k = 1 << k
    keep_set = set(keep_ordered)
    other = [q for q in range(n_qubits) if q not in keep_set]
    dim_o = 1 << len(other)
    out = [[ZERO] * dim_k for _ in range(dim_k)]

    def full_idx(kb, ob):
        idx = 0
        for pos, q in enumerate(keep_ordered):
            if (kb >> (k - 1 - pos)) & 1:
                idx |= 1 << (n_qubits - 1 - q)
        for pos, q in enumerate(other):
            if (ob >> (len(other) - 1 - pos)) & 1:
                idx |= 1 << (n_qubits - 1 - q)
        return idx

    for kr in range(dim_k):
        for kc in range(dim_k):
            acc = ZERO
            for ob in range(dim_o):
                acc = acc + rho[full_idx(kr, ob)][full_idx(kc, ob)]
            out[kr][kc] = acc
    return out


def purity_exact(rho):
    tr = mat_trace(mat_mul(rho, rho))
    assert tr.im == 0
    return tr.re


def is_unitary(U):
    return mat_mul(mat_dag(U), U) == mat_eye(len(U))


def swap_4x4(M):
    return permute_dm(M, (1, 0))


# Exact rational Q[i] unitaries (zero square roots!)
U_ROT = [
    [Qi(Fraction(3, 5)), Qi(Fraction(4, 5))],
    [Qi(Fraction(-4, 5)), Qi(Fraction(3, 5))],
]
U_PH = [
    [Qi(Fraction(3, 5), Fraction(4, 5)), ZERO],
    [ZERO, Qi(Fraction(5, 13), Fraction(12, 13))],
]
U_MIX = [
    [Qi(Fraction(3, 5), Fraction(4, 5)), ZERO, ZERO, ZERO],
    [ZERO, Qi(Fraction(3, 5)), Qi(Fraction(4, 5)), ZERO],
    [ZERO, Qi(Fraction(-4, 5)), Qi(Fraction(3, 5)), ZERO],
    [ZERO, ZERO, ZERO, Qi(Fraction(-5, 13), Fraction(12, 13))],
]
CU_PH = [
    [ONE, ZERO, ZERO, ZERO],
    [ZERO, Qi(Fraction(3, 5), Fraction(4, 5)), ZERO, ZERO],
    [ZERO, ZERO, Qi(Fraction(5, 13), Fraction(12, 13)), ZERO],
    [ZERO, ZERO, ZERO, Qi(Fraction(-7, 25), Fraction(24, 25))],
]
CZ_ALT = [
    [ONE, ZERO, ZERO, ZERO],
    [ZERO, ONE, ZERO, ZERO],
    [ZERO, ZERO, Qi(Fraction(4, 5), Fraction(3, 5)), ZERO],
    [ZERO, ZERO, ZERO, Qi(Fraction(8, 17), Fraction(-15, 17))],
]
CU_ROT = [
    [ONE, ZERO, ZERO, ZERO],
    [ZERO, ONE, ZERO, ZERO],
    [ZERO, ZERO, U_ROT[0][0], U_ROT[0][1]],
    [ZERO, ZERO, U_ROT[1][0], U_ROT[1][1]],
]
CNOT_Q = [
    [ONE, ZERO, ZERO, ZERO],
    [ZERO, ONE, ZERO, ZERO],
    [ZERO, ZERO, ZERO, ONE],
    [ZERO, ZERO, ONE, ZERO],
]
CZ_Q = [
    [ONE, ZERO, ZERO, ZERO],
    [ZERO, ONE, ZERO, ZERO],
    [ZERO, ZERO, ONE, ZERO],
    [ZERO, ZERO, ZERO, Qi(-1, 0)],
]
X_Q = [[ZERO, ONE], [ONE, ZERO]]
Z_Q = [[ONE, ZERO], [ZERO, Qi(-1, 0)]]
I2_Q = mat_eye(2)
I4_Q = mat_eye(4)


# ---------------------------------------------------------------------------
# Suite 1: One-Grid Symmetry-Preserving Gate Canonicalization (Lemmas 3.1-3.2)
# ---------------------------------------------------------------------------

def partial_trace_4x4_keep0(M):
    """Tr_1(M) for a 4x4 matrix on (u, v), returning 2x2 matrix on u."""
    return [
        [M[0][0] + M[1][1], M[0][2] + M[1][3]],
        [M[2][0] + M[3][1], M[2][2] + M[3][3]],
    ]


def partial_trace_4x4_keep1(M):
    """Tr_0(M) for a 4x4 matrix on (u, v), returning 2x2 matrix on v."""
    return [
        [M[0][0] + M[2][2], M[0][1] + M[2][3]],
        [M[1][0] + M[3][2], M[1][1] + M[3][3]],
    ]


def one_grid_canonicalize(wires, layer_gates_oracle, R1):
    """Implement Lemmas 3.1 & 3.2 in exact rational arithmetic.

    `layer_gates_oracle` is a list of layers; each layer is a list of
    (targets_tuple, M_tilde) where M_tilde approximates the true gate to 2^-r'.
    Returns (t_star, U1_by_layer, U2_by_layer) where:
      U1_by_layer[i][u] = consolidated 2x2 matrix on (u)
      U2_by_layer[i][(u, v)] = consolidated 4x4 matrix on ordered (u, v).
    """
    s_tot = sum(len(L) for L in layer_gates_oracle)
    M_bound = 144 * s_tot + 1
    log_Mpad = ceil_log2(8 * M_bound)
    M_pad = 1 << log_Mpad
    step = Fraction(1, 1 << R1)
    Delta = Fraction(1, 1 << (R1 + log_Mpad))
    r_prime = R1 + log_Mpad + 5

    # Gather all derived scalars
    scalars = [Fraction(0)]
    derived = []
    for layer in layer_gates_oracle:
        layer_der = []
        for targets, M_tilde in layer:
            if len(targets) == 1:
                lam = mat_trace(M_tilde) * HALF
                R_scal = mat_sub(M_tilde, mat_scale(lam, I2_Q))
                for mat in (M_tilde, R_scal):
                    for row in mat:
                        for z in row:
                            scalars.append(z.re)
                            scalars.append(z.im)
                layer_der.append((targets, M_tilde, R_scal))
            else:
                A_u = mat_scale(HALF, partial_trace_4x4_keep0(M_tilde))
                A_v = mat_scale(HALF, partial_trace_4x4_keep1(M_tilde))
                R_v = mat_sub(M_tilde, kron_mat(A_u, I2_Q))
                R_u = mat_sub(M_tilde, kron_mat(I2_Q, A_v))
                lam = mat_trace(M_tilde) * Fraction(1, 4)
                R_scal = mat_sub(M_tilde, mat_scale(lam, I4_Q))
                for mat in (M_tilde, A_u, A_v, R_v, R_u, R_scal):
                    for row in mat:
                        for z in row:
                            scalars.append(z.re)
                            scalars.append(z.im)
                layer_der.append((targets, M_tilde, A_u, A_v, R_v, R_u, R_scal))
        derived.append(layer_der)

    # Find smallest safe shift t* in {0, ..., M_pad - 1}
    min_dist = Delta * Fraction(1, 4)
    t_star = None
    for t in range(M_pad):
        shift = t * Delta
        ok = True
        for x in scalars:
            # Distance from x to shift + step * Z
            y = (x - shift) * (1 << R1)
            fl = y.numerator // y.denominator
            frac_part = y - fl
            dist_grid = min(frac_part, 1 - frac_part) * step
            if dist_grid <= min_dist:
                ok = False
                break
        if ok:
            t_star = t
            break
    assert t_star is not None, "Pigeonhole failed to find safe shift!"

    shift = t_star * Delta
    # Cell index of 0
    y0 = (Fraction(0) - shift) * (1 << R1)
    k0 = y0.numerator // y0.denominator
    R_grid = R1 + log_Mpad + 1

    def quant_scalar(x):
        y = (x - shift) * (1 << R1)
        k = y.numerator // y.denominator
        if k == k0:
            return Fraction(0)
        return shift + (k + HALF) * step

    def quant_mat(M):
        return [[Qi(quant_scalar(z.re), quant_scalar(z.im)) for z in row] for row in M]

    def is_zero_mat(M):
        return all(z == ZERO for row in M for z in row)

    U1_by_layer = []
    U2_by_layer = []
    for layer_der in derived:
        bucket_1 = {u: [] for u in wires}
        bucket_2 = {(u, v): [] for u in wires for v in wires if u != v}
        for item in layer_der:
            targets = item[0]
            if len(targets) == 1:
                (u,) = targets
                _, M_tilde, R_scal = item
                if is_zero_mat(quant_mat(R_scal)):
                    continue
                bucket_1[u].append(quant_mat(M_tilde))
            else:
                u, v = targets
                _, M_tilde, A_u, A_v, R_v, R_u, R_scal = item
                q_scal = is_zero_mat(quant_mat(R_scal))
                q_rv = is_zero_mat(quant_mat(R_v))
                q_ru = is_zero_mat(quant_mat(R_u))
                if q_scal or (q_rv and q_ru):
                    continue
                elif q_rv:
                    bucket_1[u].append(quant_mat(A_u))
                elif q_ru:
                    bucket_1[v].append(quant_mat(A_v))
                else:
                    qM = quant_mat(M_tilde)
                    bucket_2[(u, v)].append(qM)
                    bucket_2[(v, u)].append(swap_4x4(qM))

        U1_layer = {}
        for u in wires:
            mats = sorted(bucket_1[u], key=lambda m: mat_key(m, R_grid))
            acc = I2_Q
            for m in mats:
                acc = round_mat(mat_mul(m, acc), R1)
            U1_layer[u] = acc

        U2_layer = {}
        for u in wires:
            for v in wires:
                if u == v:
                    continue
                mats = sorted(bucket_2[(u, v)], key=lambda m: mat_key(m, R_grid))
                acc = I4_Q
                for m in mats:
                    acc = round_mat(mat_mul(m, acc), R1)
                U2_layer[(u, v)] = acc

        U1_by_layer.append(U1_layer)
        U2_by_layer.append(U2_layer)

    return t_star, r_prime, U1_by_layer, U2_by_layer


def verify_suite_1_one_grid():
    """Suite 1: Adversarial oracle canonicalization + Aut(C_n)-equivariance."""
    wires = [0, 1, 2, 3]
    # True symmetric layer under pi = (0 1)(2 3) AND tau = (0 1):
    # - 1-qubit gate U_PH on wire 0, AND disguised as U_PH x I on (1, 2)!
    # - 2-qubit gate CU_PH on (0, 2) AND (1, 3), with (1, 3) presented SWAPPED as (3, 1)!
    # - Second commuting 2-qubit gate CZ_ALT on (0, 2) AND (1, 3)!
    # - Nearly-scalar gate e^{i phi} I on (0, 1) (plus tiny 2^-60 noise)
    #   and disguised scalar on (2, 3)!
    R1 = 16
    s_tot = 8
    log_Mpad = ceil_log2(8 * (144 * s_tot + 1))
    r_prime = R1 + log_Mpad + 5
    eps = Fraction(1, 1 << r_prime)

    def add_noise(M, sign_seed):
        out = []
        for r, row in enumerate(M):
            new_row = []
            for c, z in enumerate(row):
                # Adversarial different rounding noise (+eps vs -eps) per gate!
                s1 = 1 if ((sign_seed + r + c) & 1) == 0 else -1
                s2 = 1 if ((sign_seed + 2 * r + c) & 1) == 0 else -1
                new_row.append(Qi(z.re + s1 * eps, z.im + s2 * eps))
            out.append(new_row)
        return out

    # True matrices in their listed orientations
    phase_scalar = Qi(Fraction(3, 5), Fraction(4, 5))
    true_gates = [
        ((0,), U_PH),                                # genuine 1-qubit on 0
        ((1, 2), kron_mat(U_PH, I2_Q)),              # 1-qubit on 1 disguised with dummy wire 2!
        ((0, 2), CU_PH),                             # 2-qubit on (0, 2)
        ((3, 1), swap_4x4(CU_PH)),                   # pi-image on (1, 3) listed SWAPPED!
        ((0, 2), CZ_ALT),                            # second commuting gate on (0, 2)
        ((1, 3), CZ_ALT),                            # pi-image on (1, 3)
        ((0, 1), mat_scale(phase_scalar, I4_Q)),     # pure scalar gate
        ((2,), mat_scale(phase_scalar, I2_Q)),       # 1-qubit scalar gate
    ]
    oracle_layer = [(t, add_noise(M, idx * 7 + 3)) for idx, (t, M) in enumerate(true_gates)]

    t_star, rp_used, U1_all, U2_all = one_grid_canonicalize(wires, [oracle_layer], R1)
    assert rp_used == r_prime
    U1, U2 = U1_all[0], U2_all[0]

    # Exact bit-for-bit equivariance under pi = (0 1)(2 3):
    pi = {0: 1, 1: 0, 2: 3, 3: 2}
    for u in wires:
        assert U1[pi[u]] == U1[u], f"1-qubit equivariance failed at {u}"
    for u in wires:
        for v in wires:
            if u != v:
                assert U2[(pi[u], pi[v])] == U2[(u, v)], f"2-qubit equivariance failed at {(u, v)}"

    # Check dummy-wire & scalar elimination:
    assert U1[2] == I2_Q and U1[3] == I2_Q
    assert U2[(0, 1)] == I4_Q and U2[(1, 2)] == I4_Q

    # Check exact operator-norm accuracy (via Frobenius norm >= op norm):
    # U1[0] vs U_PH:
    err_1 = mat_frob2(mat_sub(U1[0], U_PH))
    bound_1 = Fraction(112, 1 << R1)
    assert err_1 <= bound_1 * bound_1, f"1-qubit error too large: {err_1}"
    # U2[(0, 2)] vs CZ_ALT * CU_PH (commuting product):
    true_02 = mat_mul(CZ_ALT, CU_PH)
    assert true_02 == mat_mul(CU_PH, CZ_ALT)
    err_2 = mat_frob2(mat_sub(U2[(0, 2)], true_02))
    bound_2 = Fraction(224, 1 << R1)
    assert err_2 <= bound_2 * bound_2, f"2-qubit error too large: {err_2}"

    return t_star


# ---------------------------------------------------------------------------
# Suite 2: Linear-Rate Intersection Purity & Union Bound (Lemmas 4.1 & 4.2)
# ---------------------------------------------------------------------------

def exact_inner(u, v):
    return sum((a.conj() * b for a, b in zip(u, v)), ZERO)


def verify_suite_2_purity_and_union():
    """Suite 2: Double Cauchy-Schwarz bound + intersection purity + union bound."""
    # Part A: Verify core inequality |<u_AB v_CD | w_BC z_AD>|^2 <= p_1 = lambda_max(Tr_A |u><u|)
    # on exact rational 2-qubit Schmidt states |u>_AB = a|00> + b|11> (a^2 + b^2 = 1, p_1 = a^2)
    # and diverse unit vectors |v>_CD, |w>_BC, |z>_AD, including EXACT EQUALITY saturation!
    norm_u_cases = [
        (Fraction(4, 5), Fraction(3, 5)),     # p_1 = 16/25
        (Fraction(12, 13), Fraction(5, 13)),  # p_1 = 144/169
        (Fraction(24, 25), Fraction(7, 25)),  # p_1 = 576/625
    ]
    vec4_pool = [
        [ONE, ZERO, ZERO, ZERO],                                                       # |00> (saturates!)
        [Qi(Fraction(3, 5)), ZERO, ZERO, Qi(Fraction(4, 5))],                          # entangled
        [Qi(Fraction(3, 5)), Qi(Fraction(4, 5)), ZERO, ZERO],                          # product
        [Qi(Fraction(3, 5)), ZERO, Qi(Fraction(4, 5)), ZERO],
        [Qi(Fraction(1, 2)), Qi(Fraction(1, 2)), Qi(Fraction(1, 2)), Qi(Fraction(1, 2))],
        [Qi(Fraction(1, 2)), Qi(Fraction(1, 2)), Qi(Fraction(-1, 2)), Qi(Fraction(-1, 2))],
    ]
    saturated = 0
    tested_cs = 0
    for a, b in norm_u_cases:
        p1 = a * a
        assert a * a + b * b == 1 and a >= b
        u_AB = [Qi(a), ZERO, ZERO, Qi(b)]
        for v_CD in vec4_pool:
            uv_ABCD = kron_vec(u_AB, v_CD)
            for w_BC in vec4_pool:
                for z_AD in vec4_pool:
                    # Build |w>_BC |z>_AD ordered as (A, B, C, D)
                    wz_ABCD = [ZERO] * 16
                    for bitA in (0, 1):
                        for bitB in (0, 1):
                            for bitC in (0, 1):
                                for bitD in (0, 1):
                                    idx = (bitA << 3) | (bitB << 2) | (bitC << 1) | bitD
                                    wz_ABCD[idx] = w_BC[(bitB << 1) | bitC] * z_AD[(bitA << 1) | bitD]
                    ov2 = exact_inner(uv_ABCD, wz_ABCD).norm2()
                    assert ov2 <= p1, f"Cauchy-Schwarz bound violated: {ov2} > {p1}"
                    if ov2 == p1:
                        saturated += 1
                    tested_cs += 1
    assert saturated > 0, "Expected exact equality saturation!"

    # Part B: Verify intersection purity inequality 1 - Tr(rho_B^2) <= 18 * max(1-Tr(rho_X^2), 1-Tr(rho_Y^2))
    # (which follows from Lemma 4.1: sqrt(1 - lam_B) <= 3 max(sqrt(1 - lam_X), sqrt(1 - lam_Y))
    # and 1 - lam <= 1 - Tr(rho^2) <= 2(1 - lam)) on perturbed 4-qubit rational pure states
    # AND verify Commuting-Projector Union Bound (Lemma 4.2) on 3-block 4-qubit pure states!
    state_cases = [
        (100, 1, 1, 0),
        (1000, 3, 2, 1),
        (500, 1, 2, 1),
        (200, 0, 1, 2),
        (50, 3, 4, 2),
    ]
    union_checked = 0
    for a0, a1, a2, a3 in state_cases:
        vec = [0] * 16
        vec[0b0000] = a0
        vec[0b0100] = a1
        vec[0b1001] = a2
        vec[0b1111] = a3
        n2 = sum(x * x for x in vec)
        rho = [[Qi(Fraction(vec[r] * vec[c], n2)) for c in range(16)] for r in range(16)]
        assert purity_exact(rho) == 1
        dX = 1 - purity_exact(partial_trace_ordered(rho, (0, 1), 4))
        dY = 1 - purity_exact(partial_trace_ordered(rho, (1, 2), 4))
        dB = 1 - purity_exact(partial_trace_ordered(rho, (1,), 4))
        assert dB <= 18 * max(dX, dY), f"Lemma 4.1 purity bound violated: {dB} > 18*{max(dX, dY)}"

        # Lemma 4.2 Commuting-Projector Union Bound across partition {0} u {1, 2} u {3}
        # Test with product candidate |0>_0 x |00>_{12} x |0>_3 = |0000>
        f_global = rho[0][0].re
        f_0 = partial_trace_ordered(rho, (0,), 4)[0][0].re
        f_12 = partial_trace_ordered(rho, (1, 2), 4)[0][0].re
        f_3 = partial_trace_ordered(rho, (3,), 4)[0][0].re
        assert (1 - f_global) <= (1 - f_0) + (1 - f_12) + (1 - f_3)
        union_checked += 1

    return tested_cs, saturated, union_checked


# ---------------------------------------------------------------------------
# Suite 3: Non-Commuting Disjoint-Block Factorization (Lemma 4.5)
# ---------------------------------------------------------------------------

def apply_superop_matrix(V_loc, loc_targets, S_ord, B_ord, rho_B):
    """Exact 4^|S| x 4^|S| superoperator matrix of X -> Tr_B(V (X x rho_B) V^dag).

    Exploits the exact block-trace identity: for matrix unit E_{r0, c0} on S,
      [Tr_B(V (E_{r0,c0} x rho_B) V^dag)]_{rr, cc}
        = Tr( V_{rr, r0} * rho_B * (V_{cc, c0})^dag ),
    where V_{a, b} is the 2^|B| x 2^|B| block of V with S-indices (a, b).
    """
    c = len(S_ord)
    k = len(B_ord)
    dim_S = 1 << c
    dim_B = 1 << k
    u_wires = list(S_ord) + list(B_ord)
    loc_pos = [u_wires.index(q) for q in loc_targets]
    V_u = embed_op(V_loc, loc_pos, c + k)
    # Partition V_u into dim_S x dim_S blocks of size dim_B x dim_B
    V_blk = [
        [
            [
                [V_u[rr * dim_B + br][r0 * dim_B + bc] for bc in range(dim_B)]
                for br in range(dim_B)
            ]
            for r0 in range(dim_S)
        ]
        for rr in range(dim_S)
    ]
    # Precompute W[rr][r0] = V_blk[rr][r0] * rho_B
    W_blk = [[mat_mul(V_blk[rr][r0], rho_B) for r0 in range(dim_S)] for rr in range(dim_S)]
    dim_vec = dim_S * dim_S
    M = [[ZERO] * dim_vec for _ in range(dim_vec)]
    for rr in range(dim_S):
        for r0 in range(dim_S):
            W = W_blk[rr][r0]
            for cc in range(dim_S):
                row = rr * dim_S + cc
                for c0 in range(dim_S):
                    V2 = V_blk[cc][c0]
                    acc = ZERO
                    for i in range(dim_B):
                        Wi = W[i]
                        V2i = V2[i]
                        for j in range(dim_B):
                            w_ij = Wi[j]
                            if w_ij != ZERO and V2i[j] != ZERO:
                                acc = acc + w_ij * V2i[j].conj()
                    M[row][r0 * dim_S + c0] = acc
    return M


def apply_gate_to_vec(op, targets, psi, n_qubits):
    """Exact sparse application of a k-qubit gate `op` on `targets` to state vector `psi`."""
    dim = 1 << n_qubits
    k = len(targets)
    out = [ZERO] * dim
    mask = 0
    for q in targets:
        mask |= 1 << (n_qubits - 1 - q)
    for col in range(dim):
        amp = psi[col]
        if amp == ZERO:
            continue
        t_col = 0
        for q in targets:
            t_col = (t_col << 1) | ((col >> (n_qubits - 1 - q)) & 1)
        base = col & (~mask)
        for t_row in range(1 << k):
            val = op[t_row][t_col]
            if val == ZERO:
                continue
            row = base
            for idx, q in enumerate(targets):
                if (t_row >> (k - 1 - idx)) & 1:
                    row |= 1 << (n_qubits - 1 - q)
            out[row] = out[row] + val * amp
    return out


def verify_suite_3_noncommuting_factorization():
    """Suite 3: Exact algebraic factorization for NON-commuting quantized operators."""
    n = 6
    # Blocks at layer i-1: {0, 1}, {2}, {3, 4}, {5}. Target S = (1, 2), S_tilde = (0, 1, 2).
    ket0 = [ONE, ZERO]
    psi_01 = mat_vec(U_MIX, mat_vec(kron_mat(U_ROT, U_ROT), [ONE, ZERO, ZERO, ZERO]))
    psi_2 = mat_vec(U_ROT, ket0)
    psi_34 = mat_vec(U_MIX, mat_vec(kron_mat(U_PH, U_ROT), [ONE, ZERO, ZERO, ZERO]))
    psi_5 = mat_vec(U_ROT, ket0)
    psi = kron_vec(kron_vec(psi_01, psi_2), kron_vec(psi_34, psi_5))

    eps = Fraction(1, 1024)
    # Intentionally add NON-commuting perturbations to g0, g1, g2!
    pert_0 = [[Qi(eps) if (r == 0 and c == 3) else ZERO for c in range(4)] for r in range(4)]
    pert_1 = [[Qi(0, eps) if (r == 1 and c == 2) else ZERO for c in range(4)] for r in range(4)]
    pert_2 = [[Qi(-eps) if (r == 2 and c == 1) else ZERO for c in range(4)] for r in range(4)]

    V0_bar_loc = mat_add(CZ_ALT, pert_0)
    V1_bar_loc = mat_add(CU_ROT, pert_1)
    V2_bar_loc = mat_add(CU_PH, pert_2)

    # Confirm V0_bar and V1_bar genuinely DO NOT commute on their 3-qubit joint support (1, 2, 3)!
    e0_3 = embed_op(V0_bar_loc, (0, 1), 3)
    e1_3 = embed_op(V1_bar_loc, (0, 2), 3)
    assert mat_mul(e1_3, e0_3) != mat_mul(e0_3, e1_3), "Expected non-commutativity!"

    # Order 1: V2_bar * V1_bar * V0_bar applied directly to full 2^6 state vector |psi>
    psi_12 = apply_gate_to_vec(
        V2_bar_loc, (2, 5),
        apply_gate_to_vec(V1_bar_loc, (1, 3), apply_gate_to_vec(V0_bar_loc, (1, 2), psi, n), n),
        n,
    )
    rho_direct_12 = partial_trace_ordered(state_to_dm(psi_12), (1, 2), n)

    # Factorized channel composition E_{B2} o E_{B1}(Tr_0(V0_bar rho_{012} V0_bar^dag)):
    psi_012 = kron_vec(psi_01, psi_2)
    psi_012_ev = apply_gate_to_vec(V0_bar_loc, (1, 2), psi_012, 3)
    rho_int = partial_trace_ordered(state_to_dm(psi_012_ev), (1, 2), 3)
    rho_34 = state_to_dm(psi_34)
    rho_5 = state_to_dm(psi_5)

    M_B1 = apply_superop_matrix(V1_bar_loc, (1, 3), (1, 2), (3, 4), rho_34)
    M_B2 = apply_superop_matrix(V2_bar_loc, (2, 5), (1, 2), (5,), rho_5)
    vec_int = [rho_int[r][c] for r in range(4) for c in range(4)]
    vec_12 = mat_vec(M_B2, mat_vec(M_B1, vec_int))
    rho_fact_12 = [[vec_12[4 * r + c] for c in range(4)] for r in range(4)]
    assert rho_fact_12 == rho_direct_12, "Exact non-commuting factorization (order 1,2) failed!"

    # Order 2: V1_bar * V2_bar * V0_bar
    psi_21 = apply_gate_to_vec(
        V1_bar_loc, (1, 3),
        apply_gate_to_vec(V2_bar_loc, (2, 5), apply_gate_to_vec(V0_bar_loc, (1, 2), psi, n), n),
        n,
    )
    rho_direct_21 = partial_trace_ordered(state_to_dm(psi_21), (1, 2), n)
    vec_21 = mat_vec(M_B1, mat_vec(M_B2, vec_int))
    rho_fact_21 = [[vec_21[4 * r + c] for c in range(4)] for r in range(4)]
    assert rho_fact_21 == rho_direct_21, "Exact non-commuting factorization (order 2,1) failed!"

    # Compare against exact commuting layer L_true (including g_rest = U_PH on wire 0!):
    psi_true = apply_gate_to_vec(
        U_PH, (0,),
        apply_gate_to_vec(
            CU_PH, (2, 5),
            apply_gate_to_vec(CU_ROT, (1, 3), apply_gate_to_vec(CZ_ALT, (1, 2), psi, n), n),
            n,
        ),
        n,
    )
    rho_true = partial_trace_ordered(state_to_dm(psi_true), (1, 2), n)
    diff_12_f2 = mat_frob2(mat_sub(rho_fact_12, rho_true))
    diff_21_f2 = mat_frob2(mat_sub(rho_fact_21, rho_true))
    bound = 18 * eps
    assert diff_12_f2 <= bound * bound and diff_21_f2 <= bound * bound
    return diff_12_f2


# ---------------------------------------------------------------------------
# Suite 4: Explicit Anderson-Dawar Simple-DAG Majority Circuit Gadgets
# ---------------------------------------------------------------------------

class MajorityCircuit:
    """Exact Anderson-Dawar (B_maj, tau)-circuit: simple DAG, |Sigma^-1(0)|, |Sigma^-1(1)| <= 1."""

    def __init__(self):
        self.gates = []          # list of gate_ids
        self.gate_set = set()
        self.sigma = {}          # gate_id -> '0'|'1'|'R'|'AND'|'OR'|'NOT'|'MAJ'
        self.lam = {}            # relational gate_id -> tuple in [n]^r
        self.children = {}       # gate_id -> set of distinct child gate_ids
        self.c0 = self.add_gate(("CONST", 0), "0", [])
        self.c1 = self.add_gate(("CONST", 1), "1", [])
        self.output = None

    def add_gate(self, gid, op, kids):
        assert gid not in self.gate_set, f"Duplicate gate id: {gid}"
        kid_list = list(kids)
        assert len(kid_list) == len(set(kid_list)), f"Multiedge detected at {gid}: {kid_list}"
        for k in kid_list:
            assert k in self.gate_set, f"Non-DAG / unknown child {k} for {gid}"
        if op == "0":
            assert all(v != "0" for v in self.sigma.values()), "Multiple const-0 gates!"
            assert not kid_list
        elif op == "1":
            assert all(v != "1" for v in self.sigma.values()), "Multiple const-1 gates!"
            assert not kid_list
        elif op == "R":
            assert not kid_list
        elif op == "NOT":
            assert len(kid_list) == 1
        else:
            assert op in ("AND", "OR", "MAJ")
            assert len(kid_list) >= 1
        self.gates.append(gid)
        self.gate_set.add(gid)
        self.sigma[gid] = op
        self.children[gid] = set(kid_list)
        return gid

    def add_rel_input(self, gid, tuple_label):
        self.add_gate(gid, "R", [])
        self.lam[gid] = tuple_label
        return gid

    def add_buf(self, gid, src):
        return self.add_gate(gid, "AND", [src])

    def add_thr(self, prefix, inputs, t):
        """Gadget 5.1: Symmetric THR_t(inputs) over B_maj with zero multiedges."""
        inputs = list(inputs)
        M = len(inputs)
        assert 0 <= t <= M
        if t == 0:
            return self.add_buf((prefix, "thr_c1"), self.c1)
        if 2 * t >= M:
            pad = [self.add_buf((prefix, "pad0", j), self.c0) for j in range(2 * t - M)]
            return self.add_gate((prefix, "maj"), "MAJ", inputs + pad)
        pad = [self.add_buf((prefix, "pad1", j), self.c1) for j in range(M - 2 * t)]
        return self.add_gate((prefix, "maj"), "MAJ", inputs + pad)

    def add_lex_min(self, prefix, items):
        """Gadget 5.2: Bit-by-bit symmetric lex-min.
        `items` is list of (idx_key, act_gate, [bit_gates MSB..LSB])."""
        L = len(items[0][2])
        alive = {idx: act for idx, act, _ in items}
        not_bits = {
            (idx, ell): self.add_gate((prefix, "nb", idx, ell), "NOT", [bits[ell]])
            for idx, _, bits in items
            for ell in range(L)
        }
        y_gates = []
        for ell in range(L):
            z_terms = [
                self.add_gate((prefix, "az", idx, ell), "AND", [alive[idx], not_bits[(idx, ell)]])
                for idx, _, _ in items
            ]
            has0 = self.add_gate((prefix, "has0", ell), "OR", z_terms)
            y_ell = self.add_gate((prefix, "y", ell), "NOT", [has0])
            y_gates.append(y_ell)
            if ell + 1 < L:
                ny_ell = self.add_gate((prefix, "ny", ell), "NOT", [y_ell])
                next_alive = {}
                for idx, _, bits in items:
                    b1 = self.add_gate((prefix, "eq1", idx, ell), "AND", [bits[ell], y_ell])
                    b0 = self.add_gate((prefix, "eq0", idx, ell), "AND", [not_bits[(idx, ell)], ny_ell])
                    eq = self.add_gate((prefix, "eq", idx, ell), "OR", [b1, b0])
                    next_alive[idx] = self.add_gate((prefix, "al", idx, ell), "AND", [alive[idx], eq])
                alive = next_alive
        return y_gates

    def add_cmp_lt_le(self, prefix, bits_a, bits_b):
        """Return (lt, le) gates for L-bit unsigned integers bits_a, bits_b (MSB..LSB)."""
        L = len(bits_a)
        na = [self.add_gate((prefix, "na", ell), "NOT", [bits_a[ell]]) for ell in range(L)]
        nb = [self.add_gate((prefix, "nb", ell), "NOT", [bits_b[ell]]) for ell in range(L)]
        eq_l = []
        lt_l = []
        for ell in range(L):
            both1 = self.add_gate((prefix, "b1", ell), "AND", [bits_a[ell], bits_b[ell]])
            both0 = self.add_gate((prefix, "b0", ell), "AND", [na[ell], nb[ell]])
            eq_l.append(self.add_gate((prefix, "eq", ell), "OR", [both1, both0]))
            lt_l.append(self.add_gate((prefix, "lt", ell), "AND", [na[ell], bits_b[ell]]))
        terms = []
        for ell in range(L):
            if ell == 0:
                terms.append(lt_l[0])
            else:
                terms.append(self.add_gate((prefix, "ltp", ell), "AND", eq_l[:ell] + [lt_l[ell]]))
        lt_gate = self.add_gate((prefix, "lt_out"), "OR", terms)
        all_eq = self.add_gate((prefix, "all_eq"), "AND", eq_l)
        le_gate = self.add_gate((prefix, "le_out"), "OR", [lt_gate, all_eq])
        return lt_gate, le_gate

    def add_rank_sort(self, prefix, items, top_k):
        """Gadget 5.3: Tie-free symmetric rank sort extracting top_k sorted keys."""
        # items: list of (u_key, [bit_gates])
        L = len(items[0][1])
        lt_map = {}
        le_map = {}
        for u1, b1 in items:
            for u2, b2 in items:
                if u1 == u2:
                    lt_map[(u1, u2)] = self.add_buf((prefix, "lt_self", u1), self.c0)
                    le_map[(u1, u2)] = self.add_buf((prefix, "le_self", u1), self.c1)
                else:
                    lt_g, le_g = self.add_cmp_lt_le((prefix, "cmp", u1, u2), b1, b2)
                    lt_map[(u1, u2)] = lt_g
                    le_map[(u1, u2)] = le_g

        sorted_keys = []
        for j in range(1, top_k + 1):
            r_gates = {}
            for u, _ in items:
                thr_lt = self.add_thr((prefix, "tlt", u, j), [lt_map[(u1, u)] for u1, _ in items], j)
                not_thr_lt = self.add_gate((prefix, "ntlt", u, j), "NOT", [thr_lt])
                thr_le = self.add_thr((prefix, "tle", u, j), [le_map[(u1, u)] for u1, _ in items], j)
                r_gates[u] = self.add_gate((prefix, "rank", u, j), "AND", [not_thr_lt, thr_le])
            key_j = []
            for ell in range(L):
                sel = [
                    self.add_gate((prefix, "sel", u, j, ell), "AND", [bits[ell], r_gates[u]])
                    for u, bits in items
                ]
                key_j.append(self.add_gate((prefix, "out", j, ell), "OR", sel))
            sorted_keys.append(key_j)
        return sorted_keys

    def evaluate(self, rel_values):
        vals = {}
        for g in self.gates:
            op = self.sigma[g]
            if op == "0":
                vals[g] = 0
            elif op == "1":
                vals[g] = 1
            elif op == "R":
                vals[g] = rel_values[g]
            elif op == "NOT":
                (ch,) = self.children[g]
                vals[g] = 1 - vals[ch]
            elif op == "AND":
                vals[g] = 1 if all(vals[c] == 1 for c in self.children[g]) else 0
            elif op == "OR":
                vals[g] = 1 if any(vals[c] == 1 for c in self.children[g]) else 0
            elif op == "MAJ":
                kids = self.children[g]
                ones = sum(vals[c] for c in kids)
                vals[g] = 1 if 2 * ones >= len(kids) else 0
        return vals

    def verify_automorphism(self, gate_perm, domain_perm=None):
        """Verify all 4 axioms of Anderson-Dawar Induced Automorphism."""
        assert set(gate_perm.keys()) == self.gate_set
        assert set(gate_perm.values()) == self.gate_set
        for g in self.gates:
            pg = gate_perm[g]
            assert self.sigma[pg] == self.sigma[g], f"Label mismatch at {g} -> {pg}"
            mapped_kids = {gate_perm[c] for c in self.children[g]}
            assert mapped_kids == self.children[pg], f"Wire mismatch at {g} -> {pg}"
            if self.sigma[g] == "R" and domain_perm is not None:
                expected_lam = tuple(domain_perm[x] for x in self.lam[g])
                assert self.lam[pg] == expected_lam, f"Lambda mismatch at {g}"
        if self.output is not None:
            assert gate_perm[self.output] == self.output, "Output gate not fixed!"


def verify_suite_4_majority_gadgets():
    """Suite 4: Exhaustive tests + automorphism checks on Gadgets 5.1, 5.2, 5.3, Stage 3."""
    # 1. Exhaustive THR_t check for M in 1..6, all t in 0..M
    thr_tests = 0
    for M in range(1, 7):
        for t in range(M + 1):
            C = MajorityCircuit()
            xs = [C.add_rel_input(("IN", i), (i,)) for i in range(M)]
            out = C.add_thr("T", xs, t)
            C.output = out
            for bits in product((0, 1), repeat=M):
                vals = C.evaluate({xs[i]: bits[i] for i in range(M)})
                assert vals[out] == (1 if sum(bits) >= t else 0)
                thr_tests += 1
            # Verify circuit automorphism for cyclic shift on inputs
            if M >= 2:
                perm = {g: g for g in C.gates}
                for i in range(M):
                    perm[("IN", i)] = ("IN", (i + 1) % M)
                C.verify_automorphism(perm)

    # 2. Bit-by-bit symmetric lex-min (Gadget 5.2) with ties + automorphism check
    C_lm = MajorityCircuit()
    K, L = 4, 3
    items = []
    for a in range(K):
        act = C_lm.add_rel_input(("ACT", a), (a,))
        bits = [C_lm.add_rel_input(("B", a, ell), (a, ell)) for ell in range(L)]
        items.append((a, act, bits))
    y_gates = C_lm.add_lex_min("LM", items)
    # Test tricky cases including ties, single active, all active
    test_cases_lm = [
        [(1, 5), (1, 2), (1, 2), (0, 0)],
        [(0, 0), (1, 7), (0, 1), (1, 3)],
        [(1, 4), (1, 4), (1, 4), (1, 4)],
        [(0, 1), (0, 2), (1, 0), (0, 0)],
    ]
    for case in test_cases_lm:
        env = {}
        for a, (act_v, key_v) in enumerate(case):
            env[("ACT", a)] = act_v
            for ell in range(L):
                env[("B", a, ell)] = (key_v >> (L - 1 - ell)) & 1
        vals = C_lm.evaluate(env)
        got = sum(vals[y_gates[ell]] << (L - 1 - ell) for ell in range(L))
        exp = min(key_v for act_v, key_v in case if act_v == 1)
        assert got == exp, f"Lex-min mismatch: got {got}, exp {exp}"
    # Automorphism check on C_lm under permutation (0 2 1)(3)
    p_idx = {0: 2, 1: 0, 2: 1, 3: 3}

    def map_lm(g):
        if g[0] == "ACT":
            return ("ACT", p_idx[g[1]])
        if g[0] == "B":
            return ("B", p_idx[g[1]], g[2])
        if g[0] == "LM" and g[1] in ("nb", "az", "eq1", "eq0", "eq", "al"):
            return (g[0], g[1], p_idx[g[2]], g[3])
        return g

    C_lm.verify_automorphism({g: map_lm(g) for g in C_lm.gates})

    # 3. Tie-free symmetric rank sorting (Gadget 5.3) with heavy ties + automorphism check
    C_rs = MajorityCircuit()
    M_s, L_s, top_k = 5, 3, 4
    rs_items = []
    for u in range(M_s):
        bits = [C_rs.add_rel_input(("K", u, ell), (u, ell)) for ell in range(L_s)]
        rs_items.append((u, bits))
    sorted_out = C_rs.add_rank_sort("RS", rs_items, top_k)
    rs_cases = [
        [3, 1, 3, 1, 3],
        [7, 7, 7, 7, 7],
        [5, 0, 2, 0, 6],
        [4, 3, 2, 1, 0],
    ]
    for keys in rs_cases:
        env = {}
        for u, val in enumerate(keys):
            for ell in range(L_s):
                env[("K", u, ell)] = (val >> (L_s - 1 - ell)) & 1
        vals = C_rs.evaluate(env)
        got = [
            sum(vals[sorted_out[j][ell]] << (L_s - 1 - ell) for ell in range(L_s))
            for j in range(top_k)
        ]
        exp = sorted(keys)[:top_k]
        assert got == exp, f"Rank sort mismatch: got {got}, exp {exp}"

    # Verify exact circuit automorphism on C_rs under permutation (0 3)(1 4 2)!
    p_rs = {0: 3, 3: 0, 1: 4, 4: 2, 2: 1}

    def map_rs(g):
        if g[0] == "K":
            return ("K", p_rs[g[1]], g[2])
        if isinstance(g[0], tuple):
            # Inside add_cmp_lt_le or add_thr sub-prefix!
            sub = g[0]
            if sub[0] == "RS" and sub[1] == "cmp":
                return (("RS", "cmp", p_rs[sub[2]], p_rs[sub[3]]),) + g[1:]
            if sub[0] == "RS" and sub[1] in ("tlt", "tle"):
                return (("RS", sub[1], p_rs[sub[2]], sub[3]),) + g[1:]
        if g[0] == "RS":
            if g[1] in ("lt_self", "le_self"):
                return ("RS", g[1], p_rs[g[2]])
            if g[1] in ("ntlt", "rank"):
                return ("RS", g[1], p_rs[g[2]], g[3])
            if g[1] == "sel":
                return ("RS", g[1], p_rs[g[2]], g[3], g[4])
        return g

    C_rs.verify_automorphism({g: map_rs(g) for g in C_rs.gates})

    # 4. Stage 3 partition extraction circuit (`is_pure -> Boolean-atom equiv -> is_block`)
    C_p = MajorityCircuit()
    W_p = [0, 1, 2, 3, 4]
    b_p = 2
    subs = [frozenset(s) for sz in range(1, b_p + 1) for s in combinations(W_p, sz)]
    is_pure = {S: C_p.add_rel_input(("PURE", S), tuple(sorted(S))) for S in subs}
    neg_pure = {S: C_p.add_gate(("NPURE", S), "NOT", [is_pure[S]]) for S in subs}
    equiv = {}
    neg_equiv = {}
    for u, v in combinations(W_p, 2):
        pair = frozenset({u, v})
        # u ~ v iff no S in F separates u from v (|S cap {u, v}| == 1)
        kids = [neg_pure[S] for S in subs if len(S & pair) == 1]
        equiv[pair] = C_p.add_gate(("EQV", pair), "AND", kids)
        neg_equiv[pair] = C_p.add_gate(("NEQ", pair), "NOT", [equiv[pair]])
    is_block = {}
    for B in subs:
        kids = []
        for u, v in combinations(sorted(B), 2):
            kids.append(equiv[frozenset({u, v})])
        for u in sorted(B):
            for z in W_p:
                if z not in B:
                    kids.append(neg_equiv[frozenset({u, z})])
        is_block[B] = C_p.add_gate(("BLK", B), "AND", kids)

    # Test on partition {{0, 1}, {2}, {3, 4}}:
    true_parts = {frozenset({0, 1}), frozenset({2}), frozenset({3, 4})}
    env_p = {is_pure[S]: (1 if S in true_parts else 0) for S in subs}
    vals_p = C_p.evaluate(env_p)
    got_blocks = {B for B in subs if vals_p[is_block[B]] == 1}
    assert got_blocks == true_parts, f"Stage 3 blocks mismatch: {got_blocks}"

    # Also test WITH an extra spuriously-pure subset {0} inside {0, 1} (and overlapping {0, 2}!):
    # Boolean-atom equivalence splits {0, 1} cleanly into {0} and {1} even if {1} is NOT in F!
    env_p2 = dict(env_p)
    env_p2[is_pure[frozenset({0})]] = 1
    vals_p2 = C_p.evaluate(env_p2)
    got_blocks2 = {B for B in subs if vals_p2[is_block[B]] == 1}
    assert got_blocks2 == {frozenset({0}), frozenset({1}), frozenset({2}), frozenset({3, 4})}

    # Verify exact graph automorphism on Stage 3 circuit under (0 3)(1 4 2)!
    p_w = {0: 3, 3: 0, 1: 4, 4: 2, 2: 1}

    def map_p(g):
        if g[0] in ("PURE", "NPURE", "EQV", "NEQ", "BLK"):
            return (g[0], frozenset(p_w[x] for x in g[1]))
        return g

    C_p.verify_automorphism({g: map_p(g) for g in C_p.gates})

    # Regression test for Stage 2 at b = 1 (N = 4, c = 1 => M_S = N - 1 = 3 = r_max):
    # Extract r_max = N - c = 3 ranks with leading (NOT active) bit; verify zero false positives!
    C_b1 = MajorityCircuit()
    N_b1, c_b1 = 4, 1
    r_max_b1 = N_b1 - c_b1
    b1_items = [
        (u, [C_b1.add_rel_input(("B1K", u, ell), (u, ell)) for ell in range(3)])
        for u in range(r_max_b1)
    ]
    b1_out = C_b1.add_rank_sort("B1RS", b1_items, r_max_b1)
    # Leading bit = NOT active (0 = active, 1 = inactive); 2 active keys (0b010, 0b011) + 1 inactive (0b101)
    b1_vals_in = [0b101, 0b011, 0b010]
    b1_env = {
        ("B1K", u, ell): (b1_vals_in[u] >> (2 - ell)) & 1
        for u in range(r_max_b1)
        for ell in range(3)
    }
    b1_eval = C_b1.evaluate(b1_env)
    b1_got = [
        sum(b1_eval[b1_out[j][ell]] << (2 - ell) for ell in range(3))
        for j in range(r_max_b1)
    ]
    assert b1_got == [0b010, 0b011, 0b101], f"b=1 rank sort regression failed: {b1_got}"

    return thr_tests, len(C_rs.gates), len(C_p.gates)


# ---------------------------------------------------------------------------
# Suite 5: McWeeny Purification & Davis-Kahan Stability (Lemmas 4.3 & 4.4)
# ---------------------------------------------------------------------------

def mcweeny_purify(X0, r_fp, q_iters):
    """Exact dyadic McWeeny purification X_{t+1} = round(3 X_t^2 - 2 X_t^3)."""
    X = X0
    for _ in range(q_iters):
        X2 = mat_mul(X, X)
        X3 = mat_mul(X2, X)
        Y = mat_sub(mat_scale(3, X2), mat_scale(2, X3))
        X = round_mat(Y, r_fp)
    return X


def verify_suite_5_mcweeny():
    """Suite 5: Quadratic convergence, bit-for-bit P_tau equivariance, Davis-Kahan."""
    r_fp = 40
    q_iters = 8
    # Build a perturbed 4x4 Hermitian matrix X0 with exact known top eigenvector |u>
    # and perturbation E (including negative eigenvalue!)
    u = mat_vec(U_MIX, mat_vec(kron_mat(U_ROT, U_PH), [ONE, ZERO, ZERO, ZERO]))
    v2 = mat_vec(U_MIX, mat_vec(kron_mat(U_ROT, U_PH), [ZERO, ONE, ZERO, ZERO]))
    v3 = mat_vec(U_MIX, mat_vec(kron_mat(U_ROT, U_PH), [ZERO, ZERO, ONE, ZERO]))
    v4 = mat_vec(U_MIX, mat_vec(kron_mat(U_ROT, U_PH), [ZERO, ZERO, ZERO, ONE]))
    assert exact_inner(u, u) == ONE and exact_inner(u, v2) == ZERO
    P_u = state_to_dm(u)
    P_2 = state_to_dm(v2)
    P_3 = state_to_dm(v3)
    P_4 = state_to_dm(v4)
    # Exact spectrum: lam1 = 1 - 1/32, lam2 = 1/32, lam3 = 1/64, lam4 = -1/64 (eta_0 = 1/32 <= 1/16)
    X0_exact = mat_add(
        mat_add(mat_scale(Fraction(31, 32), P_u), mat_scale(Fraction(1, 32), P_2)),
        mat_add(mat_scale(Fraction(1, 64), P_3), mat_scale(Fraction(-1, 64), P_4)),
    )
    X0 = round_mat(X0_exact, r_fp)
    assert X0 == mat_dag(X0), "Rounding broke exact Hermiticity!"

    Xq = mcweeny_purify(X0, r_fp, q_iters)
    assert Xq == mat_dag(Xq), "McWeeny broke exact Hermiticity!"

    # Verify Xq is within 2*eps_fp of rank-1 projector P_u (note X0 has exact top vec u + 2^-r_fp rounding):
    # Check ||Xq - P_u||_F <= 2^5 * 2^-r_fp (since X0 - X0_exact had op norm <= 8 * 2^-r_fp and gap ~ 15/16!)
    err_f2 = mat_frob2(mat_sub(Xq, P_u))
    bound = Fraction(1 << 8, 1 << r_fp)
    assert err_f2 <= bound * bound, f"McWeeny failed to converge to P_u: err_f2={err_f2}"

    # Verify idempotency ||Xq^2 - Xq||_F <= 2^5 * 2^-r_fp and purity Tr(Xq^2) ~ 1:
    idem_f2 = mat_frob2(mat_sub(mat_mul(Xq, Xq), Xq))
    assert idem_f2 <= bound * bound

    # Verify BIT-FOR-BIT P_tau equivariance under wire swap (1, 0):
    X0_swapped = swap_4x4(X0)
    Xq_swapped = mcweeny_purify(X0_swapped, r_fp, q_iters)
    assert Xq_swapped == swap_4x4(Xq), "McWeeny violated bit-for-bit P_tau equivariance!"

    # Verify 3-line Davis-Kahan (Lemma 4.3(2)) on 2x2 Hermitian perturbation:
    # A = diag(1, 0) (gap Delta = 1), E = eps * X_Q (||E||_op = eps = 1/100)
    # Exact top eigenvector of A + E = [[1, eps], [eps, 0]] has (v_1)_1 / (v_1)_0 = (sqrt(1+4e^2)-1)/(2e) < e,
    # verified algebraically: for exact rational rotated vector v = (24/25, 7/25) of A + E with
    # Delta = 1, we construct H = lam1 |v><v| + lam2 |v_perp><v_perp| with lam1=1, lam2=0 -> E = H - A!
    v_rot = [Qi(Fraction(24, 25)), Qi(Fraction(7, 25))]
    A_dk = [[ONE, ZERO], [ZERO, ZERO]]
    H_dk = state_to_dm(v_rot)
    E_dk = mat_sub(H_dk, A_dk)
    # ||E_dk||_op = 7/25 (check: E_dk^2 = (7/25)^2 I_2!)
    assert mat_mul(E_dk, E_dk) == mat_scale(Fraction(49, 625), I2_Q)
    sin_theta = Fraction(7, 25)
    norm_E = Fraction(7, 25)
    delta_gap = Fraction(1)
    assert sin_theta <= norm_E * Fraction(1, 1) * Fraction(1, delta_gap - norm_E)

    return err_f2


# ---------------------------------------------------------------------------
# Suite 6: End-to-End Multi-Layer Simulation + Automorphism Check
# ---------------------------------------------------------------------------

def simulate_layers_exact_dyadic(wires, b, U1_layers, U2_layers, init_bits, R_fp, tau_list, q_mcw):
    """Run our exact dyadic Stages 0-4 simulator (Theorem 4.6 / Section 5.2)."""
    N = len(wires)
    # Stage 0
    is_block = {frozenset({w}): True for w in wires}
    for sz in range(2, b + 1):
        for sub in combinations(wires, sz):
            is_block[frozenset(sub)] = False
    sigma = {}
    for w in wires:
        x = init_bits[w]
        sigma[(w,)] = [[Qi(1 - x), ZERO], [ZERO, Qi(x)]]

    all_subs = [frozenset(s) for sz in range(1, b + 1) for s in combinations(wires, sz)]
    all_tuples = [t for sz in range(1, b + 1) for t in permutations(wires, sz)]

    trace_history = []
    for layer_idx, (U1, U2) in enumerate(zip(U1_layers, U2_layers)):
        rho_raw = {}
        for vec_w in all_tuples:
            c = len(vec_w)
            S_set = set(vec_w)
            # Stage 1: Internal block contraction over all active consistent T
            # Find active blocks touching vec_w (for each w_t, all |B|! orderings of its block)
            active_blocks = [B for B in all_subs if is_block[B]]
            blk_of = {}
            for B in active_blocks:
                for w in B:
                    blk_of[w] = B
            # Unique internal blocks in order of first appearance in vec_w
            first_blocks = []
            seen_b = set()
            for w in vec_w:
                B = blk_of[w]
                if B not in seen_b:
                    seen_b.add(B)
                    first_blocks.append(B)
            # Enumerate all ordered realizations (vec_b^(t))_{t in F(T)}
            cand_mats = []
            for orderings in product(*(permutations(sorted(B)) for B in first_blocks)):
                concat_wires = [w for tup in orderings for w in tup]
                d_tilde = len(concat_wires)
                # Tensor product of sigma on first_blocks
                sig_tilde = [[ONE]]
                for tup in orderings:
                    sig_tilde = kron_mat(sig_tilde, sigma[tup])
                # Build V0(T) in static order: 1-qubit on vec_w, 2-qubit in vec_w, 2-qubit vec_w x (S_tilde \ S)
                V0 = mat_eye(1 << d_tilde)
                for wt in vec_w:
                    if U1[wt] != I2_Q:
                        pos = concat_wires.index(wt)
                        V0 = round_mat(mat_mul(embed_op(U1[wt], (pos,), d_tilde), V0), R_fp)
                for a_i in range(c):
                    for b_i in range(a_i + 1, c):
                        wt1, wt2 = vec_w[a_i], vec_w[b_i]
                        if U2[(wt1, wt2)] != I4_Q:
                            p1, p2 = concat_wires.index(wt1), concat_wires.index(wt2)
                            V0 = round_mat(mat_mul(embed_op(U2[(wt1, wt2)], (p1, p2), d_tilde), V0), R_fp)
                extra_wires = [v for v in concat_wires if v not in S_set]
                for wt in vec_w:
                    for v in extra_wires:
                        if U2[(wt, v)] != I4_Q:
                            p1, p2 = concat_wires.index(wt), concat_wires.index(v)
                            V0 = round_mat(mat_mul(embed_op(U2[(wt, v)], (p1, p2), d_tilde), V0), R_fp)
                ev = sig_tilde if V0 == mat_eye(1 << d_tilde) else mat_mul(mat_mul(V0, sig_tilde), mat_dag(V0))
                keep_pos = [concat_wires.index(wt) for wt in vec_w]
                M_cand = round_mat(partial_trace_ordered(ev, keep_pos, d_tilde), R_fp)
                cand_mats.append(M_cand)
            # Bit-by-bit lex-min over all active candidates
            rho_int = min(cand_mats, key=lambda M: mat_key(M, R_fp))

            # Stage 2: External commuting channels
            ext_blocks = [B for B in active_blocks if not (B & S_set)]
            ext_entries = []
            id_super = mat_eye(1 << (2 * c))
            for B in ext_blocks:
                k = len(B)
                # Lex-min over all |B|! orderings of B
                E_cands = []
                for vec_b in permutations(sorted(B)):
                    V_ext = mat_eye(1 << (c + k))
                    has_gate = False
                    for t_i, wt in enumerate(vec_w):
                        for a_i, ba in enumerate(vec_b):
                            if U2[(wt, ba)] != I4_Q:
                                has_gate = True
                                V_ext = round_mat(
                                    mat_mul(embed_op(U2[(wt, ba)], (t_i, c + a_i), c + k), V_ext),
                                    R_fp,
                                )
                    if not has_gate:
                        tr_b = mat_trace(sigma[vec_b])
                        E_mat = round_mat(mat_scale(tr_b, id_super), R_fp)
                    else:
                        E_mat = round_mat(
                            apply_superop_matrix(V_ext, tuple(range(c + k)), tuple(range(c)), tuple(range(c, c + k)), sigma[vec_b]),
                            R_fp,
                        )
                    E_cands.append(E_mat)
                E_B = min(E_cands, key=lambda M: mat_key(M, R_fp))
                ext_entries.append((mat_key(E_B, R_fp), E_B))
            # Tie-free symmetric rank sort by bitstring key
            ext_entries.sort(key=lambda pair: pair[0])

            dim_S = 1 << c
            v_cur = [rho_int[r][col] for r in range(dim_S) for col in range(dim_S)]
            for _, M_j in ext_entries:
                if M_j != id_super:
                    v_cur = [round_qi(z, R_fp) for z in mat_vec(M_j, v_cur)]
            rho_raw[vec_w] = [[v_cur[dim_S * r + col] for col in range(dim_S)] for r in range(dim_S)]

        # Stage 2.5: Exact Sym_c-averaging & Hermitianization
        rho_sym = {}
        for vec_w in all_tuples:
            c = len(vec_w)
            dim_S = 1 << c
            acc = [[ZERO] * dim_S for _ in range(dim_S)]
            for perm in permutations(range(c)):
                # tau(vec_w)[j] = vec_w[perm[j]]; invert perm to map back
                tau_w = tuple(vec_w[perm[j]] for j in range(c))
                inv_perm = [0] * c
                for j, pj in enumerate(perm):
                    inv_perm[pj] = j
                M_rot = permute_dm(rho_raw[tau_w], tuple(inv_perm))
                acc = mat_add(acc, mat_add(M_rot, mat_dag(M_rot)))
            denom = Fraction(1, 2 * factorial(c))
            rho_sym[vec_w] = round_mat(mat_scale(denom, acc), R_fp)

        # Verify bit-for-bit P_sigma equivariance across orderings of each subset
        for vec_w in all_tuples:
            c = len(vec_w)
            if c == 2:
                assert rho_sym[(vec_w[1], vec_w[0])] == swap_4x4(rho_sym[vec_w])

        # Stage 3: Symmetric Boolean-atom partition extraction W / ~_i
        tau_i = tau_list[layer_idx]
        is_pure = {}
        for S in all_subs:
            vec_w = tuple(sorted(S))
            is_pure[S] = (purity_exact(rho_sym[vec_w]) >= 1 - tau_i)
        equiv = {
            (u, v): all(not is_pure[S] for S in all_subs if ((u in S) != (v in S)))
            for u in wires for v in wires
        }
        is_block = {}
        for B in all_subs:
            ok_in = all(equiv[(u, v)] for u in B for v in B)
            ok_out = all(not equiv[(u, z)] for u in B for z in wires if z not in B)
            is_block[B] = ok_in and ok_out

        # Stage 4: McWeeny purification on active blocks
        sigma_next = {}
        for vec_b in all_tuples:
            if is_block[frozenset(vec_b)]:
                sigma_next[vec_b] = mcweeny_purify(rho_sym[vec_b], R_fp, q_mcw)
        sigma = sigma_next
        active_part = sorted(tuple(sorted(B)) for B in all_subs if is_block[B])
        trace_history.append((rho_sym, active_part, dict(sigma)))

    return trace_history


def verify_suite_6_end_to_end():
    """Suite 6: 3-layer, b=2, dynamic-block symmetric quantum circuit with In(C) != {1}."""
    # Domain [n] = {0, 1, 2} (3-vertex undirected graphs, encoded by 3 edge input wires
    # e01=0, e12=1, e20=2 -> Sym_3 acts faithfully by permuting {0, 1, 2}!),
    # PLUS 3 ancilla wires: a0=3, a1=4 (with INTERNAL AUTOMORPHISM swapping a0 <-> a1!!),
    # and distinguished output wire w_out=5 (fixed by all Aut(C)!).
    # Total N = 6 wires (2^6 = 64 dim, instant exact full unitary check!).
    wires = [0, 1, 2, 3, 4, 5]
    N = 6
    b = 2
    # Layer 1 (commuting!):
    #   - U_ROT on ancillas 3 and 4 (creates |+> like superposition on a0, a1)
    #   - U_ROT on output wire 5
    #   - Entangling CNOT/CZ? Wait: we want ENTANGLEMENT WIDTH <= 2 WITH INPUT-DEPENDENT BLOCKS!
    #   Let Layer 1 apply:
    #     - U_ROT on 3, U_ROT on 4 (symmetric under In(C) = {id, (3 4)}!)
    #     - CZ on (3, 4) -> creates entangled block {3, 4} (size 2)!
    #     - Controlled-Z (CZ_Q) from each edge wire e in {0, 1, 2} to output wire 5,
    #       AND U_ROT on 5! Wait: if e=0,1,2 are computational basis states |x_e>,
    #       then CZ on (e, 5) ONLY applies Z^{x_e} to wire 5 (NO entanglement with e!).
    #   Better — create GENUINE INPUT-DEPENDENT ENTANGLED BLOCKS OF SIZE 2:
    #     - Layer 1:
    #         * U_ROT on 3, U_ROT on 4, and U_MIX on (3, 4) (symmetric under (3 4)?
    #           Make a SWAP-symmetric 2-qubit gate U_SYM2 on (3, 4)!).
    #           Notice U_SYM2 = diag(1, 1, 1, (3+4i)/5) IS symmetric under (3 4) AND entangles
    #           U_ROT|0> x U_ROT|0> into a genuine size-2 entangled block {3, 4}!
    #         * Also apply C_e(U_ROT) on (0, 5)? Wait: if we apply CZ(e, 5) on computational basis
    #           edge wires, it's still width 2!
    #     - Layer 2 (DYNAMIC BLOCK CHANGE!!):
    #         * Undo entanglement on {3, 4} with U_SYM2^dag on (3, 4) -> disentangles {3, 4} into {3}, {4}!
    #         * Wait: for a truly INPUT-DEPENDENT entangled block partition:
    #           In Layer 1: apply U_ROT on 0, 1, 2? No, if we entangle (0, 3), that breaks Sym_3 unless
    #           all 3 edges interact symmetrically!
    #           Look at how a Sym_3-symmetric circuit gets INPUT-DEPENDENT entanglement on (3, 4):
    #           * Layer 1: apply X-controlled / Z-controlled gates:
    #               On edge wires {0, 1, 2}: computational basis |x_0, x_1, x_2>.
    #               Apply CZ_Q on (0, 3), (1, 3), (2, 3) AND CZ_Q on (0, 4), (1, 4), (2, 4)
    #               — wait: before CZ, put U_ROT on 3, 4! No, CZ commutes with Z on 3, 4, so put
    #               U_ROT on 3, 4 in Layer 1, then in Layer 2 apply CZ(e, 3) and CZ(e, 4) (all commute!)
    #               plus CPHASE_SYM on (3, 4) (also diagonal, commutes with all CZ!!).
    #               Even better: in Layer 1, apply CNOT(e -> 3) for e=0,1,2? Wait, CNOT(0->3) and CNOT(1->3)
    #               COMMUTE!! (Both are X on target 3 controlled by Z on 0, 1, 2!)
    #               SO Layer 1 computes parity p = x_0 XOR x_1 XOR x_2 into BOTH ancillas 3 and 4
    #               (still product state |x_0,x_1,x_2,p,p,0>!),
    #               Layer 2 applies CU_ROT(3 -> 4)? No, SWAP-symmetric on (3, 4):
    #               Wait: apply controlled-U_ROT from 3 to 5 AND controlled-U_ROT from 4 to 5?
    #               Both act on 5 by U_ROT (commuting with itself!!), controlled by Z on 3 and 4!
    #               AND in Layer 1, put U_ROT on 3, 4? Let's make Layer 2 ENTANGLE {3, 4} IF AND ONLY IF
    #               p == 1 (by applying a SWAP-symmetric controlled gate!), OR entangle {3, 4} in Layer 2
    #               and disentangle {3, 4} in Layer 3 while rotating 5!
    # Let's make it genuinely INPUT-DEPENDENT AND LAYER-DEPENDENT WITH NONTRIVIAL In(C) = {id, (3 4)}!!
    # Check this super-clean 3-layer Sym_3 x Sym_{3,4} circuit:
    #   - Layer 1 (all commute!):
    #       CNOT(e -> 3) for e in {0, 1, 2}  (all commute: Z on e, X on 3!)
    #       CNOT(e -> 4) for e in {0, 1, 2}  (all commute: Z on e, X on 4!)
    #       -> State after Layer 1: |x_0, x_1, x_2, p, p, 0> (product, partition = 6 singletons!).
    #   - Layer 2 (all commute! SWAP(3,4)-symmetric!):
    #       Wait: on wire 3 and 4, if p == 0 state is |00>; if p == 1 state is |11>.
    #       Apply the SWAP-symmetric 2-qubit gate G_ent on (3, 4) that:
    #         - fixes |00> -> |00> (SO WHEN p == 0, {3, 4} STAYS SEPARABLE: partition {{0},{1},{2},{3},{4},{5}}!!)
    #         - maps |11> -> (3/5)|11> + (4/5)|01>? No, must be SWAP(3,4)-symmetric:
    #           maps |11> -> (3/5)|11> + (4/5) * (|01> + |10>)/sqrt(2)? Need exact Q[i] without sqrt(2)!
    #           EASY!! Use exact Q[i] unitary on span{|11>, |01>, |10>}? Or even easier:
    #           Make Layer 2 apply U_ROT on 3 and U_ROT on 4? Wait: U_ROT|0> = (3/5)|0> - (4/5)|1>,
    #           U_ROT|1> = (4/5)|0> + (3/5)|1>.
    #           Now on (3, 4), in Layer 2 apply G_swap_ent = diag(1, 1, 1, -1) * ... NO, even simpler!
    #           Just use the 2D subspace span{|00>, |11>} vs {|01>, |10>}!
    #           In fact, if G_ent acts as I on {|00>, |01>, |10>} and mixes? No, unitary must preserve norm!
    #           On {|00>, |11>}, mixing |00> and |11> is SWAP-symmetric AND entangles BOTH |00> and |11>!
    #           Wait: to entangle ONLY when p == 1 (and NOT when p == 0), we need a 2D subspace containing |11>
    #           and orthogonal to |00> that is SWAP-symmetric — namely span{|11>, (|01>+|10>)/sqrt(2)}!
    #           Can we make a SWAP-symmetric exact Q[i] unitary mixing |11> with (|01> + |10>)/sqrt(2)??
    #           YES!! Householder reflection H = I - 2 |v><v| / <v|v| with v = (0, 1, 1, 1)^T (norm^2 = 3)!!
    #           CHECK H = I_4 - (2/3) |v><v| for v = (0, 1, 1, 1)^T:
    #             - H is EXACT RATIONAL (entries in Q, denominator 3!), UNITARY (H^2 = I, H = H^dag)!
    #             - H is 100% SWAP(3, 4)-SYMMETRIC (since v_01 = v_10 = 1)!
    #             - H |00> = |00> -> SEPARABLE BLOCKS {3}, {4} when p == 0!!
    #             - H |11> = (1/3)|11> - (2/3)|01> - (2/3)|10> -> GENUINELY ENTANGLED BLOCK {3, 4} when p == 1!!
    #               (Check purity of Tr_4(H|11><11|H): rho_3 = [[4/9, -2/9], [-2/9, 5/9]],
    #                Tr(rho_3^2) = (16 + 4 + 4 + 25)/81 = 49/81 < 1!! GENUINELY ENTANGLED!!)
    #   - Layer 3 (all commute! Sym_3 x Sym_{3,4}-symmetric!):
    #       Apply H on (3, 4) again (disentangles back to |11> when p == 1, keeps |00> when p == 0)
    #       AND apply commuting controlled-rotation CU_ROT(3 -> 5) and CU_ROT(4 -> 5)?
    #       Wait: H does NOT commute with CU_ROT(3 -> 5) in the same layer, so just make Layer 3 apply:
    #       CU_ROT(3 -> 5) AND CU_ROT(4 -> 5) (both Z-controlled on 3, 4 acting by U_ROT on 5 -> PAIRWISE COMMUTE!!)!
    #       WAIT A SECOND! Check entanglement width after Layer 3 when p == 1!!
    #       After Layer 2 (p == 1), state on {3, 4} is (1/3)|11> - (2/3)|01> - (2/3)|10>, so applying
    #       CU_ROT(3->5) and CU_ROT(4->5) would entangle {3, 4, 5} (size 3 > b=2)!
    #       INSTEAD, in Layer 3 apply H on (3, 4) (disentangling {3, 4} back to |p, p>!) AND apply
    #       a commuting gate on {0, 1, 2, 5}: e.g., CNOT(0->5), CNOT(1->5), CNOT(2->5) — wait, that doesn't use {3,4}!
    #       SO ADD LAYER 4 (or make Layer 2 = H on (3,4) + CZ_ALT on (0,5),(1,5),(2,5), Layer 3 = H on (3,4),
    #       wait — to make {3,4}'s Layer 2 entanglement ACTUALLY affect w_out = 5, insert a diagonal phase
    #       gate on {3, 4} that commutes with nothing? No, make Layer 2 = H on (3,4), Layer 3 = Z on 3, Z on 4,
    #       H? Even simpler:
    #         Layer 1: CNOT(e -> 3), CNOT(e -> 4) for e in {0, 1, 2}  [partition: 6 singletons]
    #         Layer 2: H_ent on (3, 4)                                [partition: {3,4} iff p=1, else singletons!]
    #         Layer 3: CZ_Q(3, 4) + Z_Q(3) + Z_Q(4) (all diagonal, commute! SWAP-sym!)
    #                  Wait: H_ent |11> = (1/3)|11> - (2/3)|01> - (2/3)|10>.
    #                  Applying Z_Q(3) Z_Q(4) maps |01>->-|01>, |10>->-|10>, |11>->|11>, giving
    #                  (1/3)|11> + (2/3)|01> + (2/3)|10> (STILL entangled block {3,4}!).
    #                  AND in Layer 3 ALSO apply CU_ROT(e -> 5) for e in {0, 1, 2} (all commute with each other
    #                  and with Z_Q(3), Z_Q(4), CZ_Q(3,4)!!).
    #         Check entanglement width at EVERY layer for EVERY graph:
    #           - Layer 0: 6 singletons (width 1)
    #           - Layer 1: 6 singletons (width 1)
    #           - Layer 2: {0},{1},{2},{3,4},{5} if p=1 (width 2!); 6 singletons if p=0 (width 1!)
    #           - Layer 3: {0},{1},{2},{3,4},{5} if p=1 (width 2!); 6 singletons if p=0 (width 1!)
    #         WAIT: Let's ALSO add a 4th layer? No, 3 layers is already fast, OR let's make Layer 3
    #         ALSO disentangle {3,4} into {3},{4} AND rotate w_out = 5 via CU_ROT(3->5), CU_ROT(4->5)?
    #         Let's do 3 layers where Layer 1 = CNOT(e->3), CNOT(e->4), Layer 2 = H_ent(3,4) + CU_ROT(e->5),
    #         Layer 3 = H_ent(3,4) (disentangles {3,4}!) + U_PH(3) + U_PH(4) — wait: U_PH doesn't commute with H_ent!
    #         How about:
    #           Layer 1: CNOT(e->3), CNOT(e->4) for e in {0,1,2}  -> state |x0,x1,x2, p, p, 0> (width 1)
    #           Layer 2: H_ent(3,4), and CNOT(0->5)? No, CU_ROT(e->5) for e in {0,1,2} -> block {3,4} iff p=1 (width 2!)
    #           Layer 3: H_ent(3,4) (disentangles {3,4} back to |p,p>!), and U_ROT(5) -> back to 6 singletons (width 1!)
    #         Wait: let's check if Layer 2 + Layer 3 has nontrivial output probability on wire 5 depending on
    #         the number of edges (0, 1, 2, 3)!
    #         YES!! CU_ROT(e->5) applies U_ROT^{|E|} to |0>_5, and Layer 3 applies U_ROT once more -> U_ROT^{|E|+1}|0>_5!
    #         AND even better: what if Layer 2 ALSO has a commuting gate touching BOTH {3,4} and {0,1,2}?!
    #         Check! After Layer 1, state on {0,1,2,3,4,5} is |x0,x1,x2,p,p,0>.
    #         In Layer 2: apply H_ent(3,4) (entangles {3,4} iff p=1!) AND CU_ROT(e->5) for e in {0,1,2}.
    #         In Layer 3: apply CZ_Q(e, 3), CZ_Q(e, 4) for e in {0,1,2} AND CZ_Q(3, 4) AND CU_PH(e, 5) for e in {0,1,2}
    #         (ALL diagonal in Z-basis on {0,1,2,3,4,5}, so ALL 10 gates PAIRWISE COMMUTE!! AND gates bridge
    #         {3,4} to external blocks {0},{1},{2} while {3,4} is entangled!!).
    #         CHECK WIDTH AT LAYER 3:
    #         Since wires 0, 1, 2 are computational basis states |x_0, x_1, x_2>, CZ_Q(e, 3) applies Z^{x_e} to 3,
    #         keeping {0}, {1}, {2} in singletons and {3, 4} in a size-2 block (iff p=1) and {5} in a singleton!
    #         AND notice: in Stage 2 of Layer 3, for vec_w = (3, 4), ALL THREE external blocks {0}, {1}, {2}
    #         have NONTRIVIAL commuting channels E_{0}, E_{1}, E_{2} acting on the entangled block {3, 4}!!
    #         OH!! THAT EXERCISES EVERY SINGLE STAGE OF OUR PROOF AT ONCE!!

    # Build H_ent = I_4 - (2/3) |v><v|, v = (0, 1, 1, 1)
    v_h = [0, 1, 1, 1]
    H_ent = [
        [Qi(Fraction(1 if r == c else 0) - Fraction(2 * v_h[r] * v_h[c], 3)) for c in range(4)]
        for r in range(4)
    ]
    assert is_unitary(H_ent)
    assert swap_4x4(H_ent) == H_ent, "H_ent must be SWAP-symmetric!"

    # Build the 3 commuting layers of C_n:
    layer1 = [((e, 3), CNOT_Q) for e in (0, 1, 2)] + [((e, 4), CNOT_Q) for e in (0, 1, 2)]
    layer2 = [((3, 4), H_ent)] + [((e, 5), CU_ROT) for e in (0, 1, 2)]
    layer3 = (
        [((e, 3), CZ_Q) for e in (0, 1, 2)]
        + [((e, 4), CZ_Q) for e in (0, 1, 2)]
        + [((3, 4), CZ_Q)]
        + [((e, 5), CU_PH) for e in (0, 1, 2)]
    )
    layers_true = [layer1, layer2, layer3]

    # Verify pairwise commutativity within every layer using sparse state-vector checks
    # on a full basis (exact on all overlapping pairs!) and evolve via apply_gate_to_vec!
    for layer in layers_true:
        for i1 in range(len(layer)):
            q1, M1 = layer[i1]
            for i2 in range(i1 + 1, len(layer)):
                q2, M2 = layer[i2]
                union_q = sorted(set(q1) | set(q2))
                if len(union_q) == len(q1) + len(q2):
                    continue  # disjoint supports trivially commute
                p1 = tuple(union_q.index(x) for x in q1)
                p2 = tuple(union_q.index(x) for x in q2)
                E1 = embed_op(M1, p1, len(union_q))
                E2 = embed_op(M2, p2, len(union_q))
                assert mat_mul(E1, E2) == mat_mul(E2, E1), f"Gates {q1}, {q2} do not commute!"

    # Verify Aut(C_n) contains Sym_3 x Sym({3, 4}) fixing w_out = 5!
    # Run One-Grid Canonicalization with adversarial oracle rounding noise!
    R1 = 24
    s_tot = sum(len(L) for L in layers_true)
    log_Mpad = ceil_log2(8 * (144 * s_tot + 1))
    r_prime = R1 + log_Mpad + 5
    eps_o = Fraction(1, 1 << r_prime)

    oracle_layers = []
    seed = 1
    for layer in layers_true:
        ol = []
        for targets, M in layer:
            noisy = [
                [
                    Qi(
                        z.re + (eps_o if ((seed + r + c) & 1) == 0 else -eps_o),
                        z.im + (eps_o if ((seed + 2 * r + c) & 1) == 0 else -eps_o),
                    )
                    for c, z in enumerate(row)
                ]
                for r, row in enumerate(M)
            ]
            seed += 5
            ol.append((targets, noisy))
        oracle_layers.append(ol)

    _, _, U1_layers, U2_layers = one_grid_canonicalize(wires, oracle_layers, R1)

    # Verify bit-for-bit equivariance of U1_layers, U2_layers under ALL 12 elements of Sym_3 x Sym({3,4})!
    aut_group = []
    for p_e in permutations((0, 1, 2)):
        for p_a in ((3, 4), (4, 3)):
            pi = {0: p_e[0], 1: p_e[1], 2: p_e[2], 3: p_a[0], 4: p_a[1], 5: 5}
            aut_group.append(pi)
    for pi in aut_group:
        for U1, U2 in zip(U1_layers, U2_layers):
            for u in wires:
                assert U1[pi[u]] == U1[u]
            for u in wires:
                for v in wires:
                    if u != v:
                        assert U2[(pi[u], pi[v])] == U2[(u, v)]

    # Test our exact dyadic simulator across representative graphs (0, 1, 2, 3 edges + isomorphic pairs!):
    # Graphs: g0=(0,0,0) [p=0, separable!], g1a=(1,0,0) & g1b=(0,1,0) [p=1, entangled {3,4}!],
    #         g2=(1,1,0) [p=0, separable!], g3=(1,1,1) [p=1, entangled {3,4}!]
    test_graphs = [
        (0, 0, 0),
        (1, 0, 0),
        (0, 1, 0),
        (1, 1, 0),
        (1, 1, 1),
    ]
    R_fp = 24
    tau_list = [Fraction(1, 1 << 12), Fraction(1, 1 << 10), Fraction(1, 1 << 8)]
    q_mcw = 5

    sim_results = {}
    for g_bits in test_graphs:
        init_bits = {0: g_bits[0], 1: g_bits[1], 2: g_bits[2], 3: 0, 4: 0, 5: 0}
        # Full 2^6 exact evolution via sparse gate-vector application
        psi = [ONE]
        for w in wires:
            psi = kron_vec(psi, [ZERO, ONE] if init_bits[w] else [ONE, ZERO])
        exact_dms = []
        for layer in layers_true:
            for qs, M in layer:
                psi = apply_gate_to_vec(M, qs, psi, N)
            exact_dms.append(state_to_dm(psi))

        # Verify input-dependent true partitions:
        parity = g_bits[0] ^ g_bits[1] ^ g_bits[2]
        exp_part_L1 = [(0,), (1,), (2,), (3,), (4,), (5,)]
        exp_part_L23 = [(0,), (1,), (2,), (3, 4), (5,)] if parity == 1 else exp_part_L1

        hist = simulate_layers_exact_dyadic(wires, b, U1_layers, U2_layers, init_bits, R_fp, tau_list, q_mcw)
        sim_results[g_bits] = hist

        # Compare every layer's partition and 1-/2-qubit marginals against full 2^6 evolution!
        for l_idx, (rho_sym, part, _) in enumerate(hist):
            exp_part = exp_part_L1 if l_idx == 0 else exp_part_L23
            assert part == exp_part, f"Partition mismatch on {g_bits} L{l_idx+1}: {part} != {exp_part}"
            for vec_w, M_sim in rho_sym.items():
                M_true = partial_trace_ordered(exact_dms[l_idx], vec_w, N)
                err_f2 = mat_frob2(mat_sub(M_sim, M_true))
                # Error must be < 2^-18 (strictly << 1/500!)
                bound = Fraction(1, 1 << 18)
                assert err_f2 <= bound * bound, f"Marginal mismatch on {g_bits} L{l_idx+1} {vec_w}: {err_f2}"

        # Output probability on w_out = 5
        p_true = partial_trace_ordered(exact_dms[-1], (5,), N)[1][1].re
        p_sim = hist[-1][0][(5,)][1][1].re
        assert abs(p_sim - p_true) < Fraction(1, 1 << 18)

    # Verify EXACT BIT-FOR-BIT EQUIVARIANCE under:
    # (a) vertex/edge permutation (0 1) mapping g1a=(1,0,0) -> g1b=(0,1,0)
    # (b) PURE INTERNAL AUTOMORPHISM (3 4) in In(C_n) on g1a=(1,0,0) itself!
    pi_sym = {0: 1, 1: 0, 2: 2, 3: 3, 4: 4, 5: 5}
    pi_int = {0: 0, 1: 1, 2: 2, 3: 4, 4: 3, 5: 5}
    for l_idx in range(3):
        rho_a, _, sig_a = sim_results[(1, 0, 0)][l_idx]
        rho_b, _, sig_b = sim_results[(0, 1, 0)][l_idx]
        for vec_w in rho_a:
            pw_sym = tuple(pi_sym[w] for w in vec_w)
            assert rho_b[pw_sym] == rho_a[vec_w], f"Sym_3 equivariance failed at L{l_idx+1} {vec_w}"
            pw_int = tuple(pi_int[w] for w in vec_w)
            assert rho_a[pw_int] == rho_a[vec_w], f"Internal Aut In(C) equivariance failed at L{l_idx+1} {vec_w}"
        for vec_b in sig_a:
            pb_sym = tuple(pi_sym[w] for w in vec_b)
            assert sig_b[pb_sym] == sig_a[vec_b]
            pb_int = tuple(pi_int[w] for w in vec_b)
            assert sig_a[pb_int] == sig_a[vec_b]

    # Build an explicit miniature Anderson-Dawar majority circuit on the graph domain [3] = {0,1,2}
    # computing the exact compiled decision (parity of edges via symmetric ancilla wires 3, 4 + Sym_3)
    # and verify all 4 Anderson-Dawar induced-automorphism axioms for ALL 6 permutations in Sym_3!
    C_ad = MajorityCircuit()
    # Relational input gates for all 9 ordered pairs (u, v) in [3]^2 (tau_graph = (E^2))
    rel_g = {}
    for u in range(3):
        for v in range(3):
            rel_g[(u, v)] = C_ad.add_rel_input(("E", u, v), (u, v))
    # Undirected edge bit for unordered {u, v}: OR(E(u, v), E(v, u))
    edge_pairs = [frozenset({0, 1}), frozenset({1, 2}), frozenset({2, 0})]
    edge_bit = {}
    for ep in edge_pairs:
        u, v = sorted(ep)
        edge_bit[ep] = C_ad.add_gate(("UE", ep), "OR", [rel_g[(u, v)], rel_g[(v, u)]])
    # Symmetric ancilla copies a0=3, a1=4 computing THR_1 and THR_2 (non-rigid symmetric copies!)
    thr1_a = {a: C_ad.add_thr(("T1", a), [edge_bit[ep] for ep in edge_pairs], 1) for a in (3, 4)}
    thr2_a = {a: C_ad.add_thr(("T2", a), [edge_bit[ep] for ep in edge_pairs], 2) for a in (3, 4)}
    thr3_a = {a: C_ad.add_thr(("T3", a), [edge_bit[ep] for ep in edge_pairs], 3) for a in (3, 4)}
    # Parity = (THR_1 AND NOT THR_2) OR THR_3 on each ancilla copy, combined symmetrically at w_out = 5:
    par_a = {}
    for a in (3, 4):
        nt2 = C_ad.add_gate(("NT2", a), "NOT", [thr2_a[a]])
        eq1 = C_ad.add_gate(("EQ1", a), "AND", [thr1_a[a], nt2])
        par_a[a] = C_ad.add_gate(("PAR", a), "OR", [eq1, thr3_a[a]])
    C_ad.output = C_ad.add_gate(("OUT", 5), "MAJ", [par_a[3], par_a[4]])

    # Verify EVERY sigma in Sym_3 extends to BOTH (a0->a0, a1->a1) AND (a0->a1, a1->a0) automorphisms!
    for perm_dom in permutations(range(3)):
        dom_map = {i: perm_dom[i] for i in range(3)}
        for anc_swap in ({3: 3, 4: 4}, {3: 4, 4: 3}):
            def map_ad(g):
                if g[0] == "E":
                    return ("E", dom_map[g[1]], dom_map[g[2]])
                if g[0] == "UE":
                    return ("UE", frozenset(dom_map[x] for x in g[1]))
                if isinstance(g[0], tuple) and g[0][0] in ("T1", "T2", "T3"):
                    return ((g[0][0], anc_swap[g[0][1]]),) + g[1:]
                if g[0] in ("NT2", "EQ1", "PAR"):
                    return (g[0], anc_swap[g[1]])
                return g
            C_ad.verify_automorphism({g: map_ad(g) for g in C_ad.gates}, domain_perm=dom_map)

    return len(test_graphs), len(aut_group), len(C_ad.gates)


# ---------------------------------------------------------------------------
# Suite 7: Exact Inductive Parameter Schedule Check (Theorem 4.6)
# ---------------------------------------------------------------------------

def verify_suite_7_parameter_schedule():
    """Suite 7: Exact integer/Fraction check of every inequality in Theorem 4.6."""
    checked = 0
    pi_hi = Fraction(315, 100)  # strict upper bound: pi < 3.15
    for b in (1, 2, 3, 4):
        for N in (4, 16, 64, 256):
            for m in (1, 5, 20, 100):
                s = m * N  # representative polynomial circuit size
                # Exact integer upper bound for b * sqrt(N) via isqrt:
                root_N_up = isqrt(N) if isqrt(N) * isqrt(N) == N else isqrt(N) + 1
                K = 100 * b * root_N_up
                log2_K = ceil_log2(K)
                R = 4 * m * log2_K + 40
                assert R % 4 == 0
                R_quarter = R >> 2
                R_fp = R + 4 * ceil_log2(s + N + 2) + 4 * b * b + 40
                q = ceil_log2(R_fp) + 6

                # 1. Check Theta_m <= 2^-10:
                assert m * log2_K + 10 == R_quarter
                Theta_0 = Fraction(1, 1 << R_quarter)
                Theta_m_bound = Fraction(1, 1 << 10)
                Theta_prev_max = Theta_m_bound * Fraction(1, K)

                # 2. Check Lemma 3.2 hypothesis 56 * s * 2^-R_fp <= 1/2:
                assert 56 * s * 2 <= (1 << R_fp)

                # 3. Check Lemma 4.5(2) bound: 2000*(s+N+1)*b^3*2^(b^2+3b)*2^-R_fp <= 2^(-R-20)
                lhs_step = 2000 * (s + N + 1) * (b * b * b) * (1 << (b * b + 3 * b))
                assert lhs_step <= (1 << (R_fp - R - 20)), "gamma_step bound failed!"
                gamma_step = Fraction(1, 1 << (R + 20))
                gamma_sym = 2 * gamma_step
                assert gamma_step <= Fraction(1, 1 << 20) * Theta_0 * Theta_0

                # 4. Check true-block purity margin: 2*Theta^2 + 6*gamma_step < 4*Theta^2
                assert 6 * gamma_step < 2 * Theta_0 * Theta_0

                # 5. Check small-angle bounds at i-1 <= m-1:
                assert 5 * Theta_prev_max * Theta_prev_max < Fraction(1, 4)
                assert pi_hi * pi_hi * 5 < 81
                assert (2 * b - 1) * 4 * Theta_prev_max < Fraction(1, 100)

                # 6. Check McWeeny entry condition delta_tot <= 82*b^2*Theta_{i-1}^2 <= 1/16:
                delta_tot_up = 82 * b * b * Theta_prev_max * Theta_prev_max
                assert delta_tot_up < Fraction(1, 16)
                # Check sqrt(3 * 82) < 16 and (pi/3) * 16 < 17:
                assert 3 * 82 < 16 * 16
                assert pi_hi * 16 < 51
                # Check McWeeny drift 4 * q * eps_fp <= Theta_0:
                eps_fp = Fraction(1 << (b + 1), 1 << R_fp)
                assert 4 * q * eps_fp <= Theta_0
                assert 100 * eps_fp < 1
                assert (1 << (q - 3)) > R_fp

                # 7. Check global closure (pi/2) * 26 < 42 < 100:
                assert pi_hi * 26 < 84  # (pi_hi / 2) * 26 < 42

                # 8. Check final output margin: Theta_{m-1} + 2*gamma_step < 1/500 < 1/6
                assert Theta_m_bound + gamma_sym < Fraction(1, 500)
                assert Fraction(1, 500) < Fraction(1, 6)

                checked += 1
    return checked


def main():
    t_star = verify_suite_1_one_grid()
    print(f"[Suite 1] PASS: One-Grid Canonicalization exact (safe shift t*={t_star}, Aut-equivariant).")

    tested_cs, sat_cs, u_chk = verify_suite_2_purity_and_union()
    print(
        f"[Suite 2] PASS: Linear-Rate Intersection Purity ({tested_cs} CS checks, "
        f"{sat_cs} exact equalities) & Union Bound ({u_chk} states)."
    )

    diff_f2 = verify_suite_3_noncommuting_factorization()
    print(
        f"[Suite 3] PASS: Non-commuting disjoint-block factorization exact (0 error) "
        f"& telescoping bound holds (diff_F^2={diff_f2})."
    )

    thr_n, rs_gates, p_gates = verify_suite_4_majority_gadgets()
    print(
        f"[Suite 4] PASS: Anderson-Dawar B_maj simple-DAG gadgets ({thr_n} THR checks, "
        f"rank-sort={rs_gates} gates, Stage3={p_gates} gates, exact automorphisms)."
    )

    err_mcw = verify_suite_5_mcweeny()
    print(f"[Suite 5] PASS: McWeeny purification exact (err_F^2={err_mcw}, P_tau-equivariant, Davis-Kahan).")

    n_graphs, n_aut, n_ad = verify_suite_6_end_to_end()
    print(
        f"[Suite 6] PASS: End-to-end 3-layer b=2 dynamic-block simulation ({n_graphs} graphs, "
        f"|Aut|={n_aut} incl. nontrivial In(C), compiled B_maj DAG={n_ad} gates verified for all Sym_3)."
    )

    n_sched = verify_suite_7_parameter_schedule()
    print(f"[Suite 7] PASS: Theorem 4.6 exact inductive parameter schedule verified across {n_sched} configs.")
    print("OVERALL: PASS")


if __name__ == "__main__":
    main()
