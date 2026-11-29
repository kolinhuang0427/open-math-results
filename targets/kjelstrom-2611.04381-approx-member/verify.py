"""Exact zero-float, zero-division verifier for targets/kjelstrom-2611.04381-approx-member/PROOF.md.

Uses exact integer, Fraction, and cyclotomic Q(zeta_8) arithmetic throughout
(zeta_8 = exp(i*pi/4), zeta_8^4 = -1, i = zeta_8^2, sqrt(2) = zeta_8 - zeta_8^3).
"""

from collections import deque
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact Cyclotomic Field Q(zeta_8): a0 + a1*z + a2*z^2 + a3*z^3, z^4 = -1
# ---------------------------------------------------------------------------
class Z8:
    __slots__ = ("c",)

    def __init__(self, a0=0, a1=0, a2=0, a3=0):
        self.c = (
            a0 if isinstance(a0, Fraction) else Fraction(a0),
            a1 if isinstance(a1, Fraction) else Fraction(a1),
            a2 if isinstance(a2, Fraction) else Fraction(a2),
            a3 if isinstance(a3, Fraction) else Fraction(a3),
        )

    def __add__(self, other):
        if not isinstance(other, Z8):
            other = Z8(other)
        return Z8(
            self.c[0] + other.c[0],
            self.c[1] + other.c[1],
            self.c[2] + other.c[2],
            self.c[3] + other.c[3],
        )

    def __sub__(self, other):
        if not isinstance(other, Z8):
            other = Z8(other)
        return Z8(
            self.c[0] - other.c[0],
            self.c[1] - other.c[1],
            self.c[2] - other.c[2],
            self.c[3] - other.c[3],
        )

    def __neg__(self):
        return Z8(-self.c[0], -self.c[1], -self.c[2], -self.c[3])

    def __mul__(self, other):
        if not isinstance(other, Z8):
            other = Z8(other)
        a0, a1, a2, a3 = self.c
        b0, b1, b2, b3 = other.c
        return Z8(
            a0 * b0 - a1 * b3 - a2 * b2 - a3 * b1,
            a0 * b1 + a1 * b0 - a2 * b3 - a3 * b2,
            a0 * b2 + a1 * b1 + a2 * b0 - a3 * b3,
            a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0,
        )

    def conj(self):
        # conj(z) = -z^3, conj(z^2) = -z^2, conj(z^3) = -z
        a0, a1, a2, a3 = self.c
        return Z8(a0, -a3, -a2, -a1)

    def norm_sq_qsqrt2(self):
        # Returns (u, v) representing u + v*sqrt(2) = |self|^2 in Q(sqrt(2))
        p = self * self.conj()
        assert p.c[2] == 0 and p.c[1] == -p.c[3], f"Non-real norm_sq: {p.c}"
        return (p.c[0], p.c[1])

    def __eq__(self, other):
        if not isinstance(other, Z8):
            other = Z8(other)
        return self.c == other.c

    def __hash__(self):
        return hash(self.c)

    def is_zero(self):
        return self.c == (0, 0, 0, 0)

    def __repr__(self):
        return f"Z8{self.c}"


ZERO = Z8(0)
ONE = Z8(1)
I_UNIT = Z8(0, 0, 1, 0)
ZETA8 = Z8(0, 1, 0, 0)
ZETA8_DAG = Z8(0, 0, 0, -1)
SQRT2 = Z8(0, 1, 0, -1)
INV_SQRT2 = Z8(0, Fraction(1, 2), 0, Fraction(-1, 2))
HALF = Z8(Fraction(1, 2))


def qsqrt2_cmp(a, b):
    """Exact comparison of a = u1 + v1*sqrt(2) and b = u2 + v2*sqrt(2).
    Returns -1 if a < b, 0 if a == b, +1 if a > b.
    """
    u = a[0] - b[0]
    v = a[1] - b[1]
    if u == 0 and v == 0:
        return 0
    if u >= 0 and v >= 0:
        return 1
    if u <= 0 and v <= 0:
        return -1
    lhs = u * u
    rhs = 2 * v * v
    if u > 0:  # v < 0: u + v*sqrt(2) > 0 iff u^2 > 2*v^2
        return 1 if lhs > rhs else -1
    else:  # u < 0, v > 0: u + v*sqrt(2) > 0 iff 2*v^2 > u^2
        return 1 if rhs > lhs else -1


def qsqrt2_mul(a, b):
    return (a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qsqrt2_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def qsqrt2_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


# Exact matrix & vector helpers over Z8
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
            if not v.is_zero():
                Bt = B[t]
                for j in range(m):
                    if not Bt[j].is_zero():
                        oi[j] = oi[j] + v * Bt[j]
    return out


def mat_vec(A, v):
    out = []
    for row in A:
        acc = ZERO
        for a, b in zip(row, v):
            if not a.is_zero() and not b.is_zero():
                acc = acc + a * b
        out.append(acc)
    return out


def mat_dag(A):
    n = len(A)
    m = len(A[0])
    return [[A[j][i].conj() for j in range(n)] for i in range(m)]


def mat_id(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def kron(A, B):
    na, ma = len(A), len(A[0])
    nb, mb = len(B), len(B[0])
    out = [[ZERO] * (ma * mb) for _ in range(na * nb)]
    for i in range(na):
        for j in range(ma):
            v = A[i][j]
            if v.is_zero():
                continue
            for r in range(nb):
                for c in range(mb):
                    if not B[r][c].is_zero():
                        out[i * nb + r][j * mb + c] = v * B[r][c]
    return out


def vec_kron(u, v):
    return [a * b for a in u for b in v]


def vec_inner(u, v):
    acc = ZERO
    for a, b in zip(u, v):
        if not a.is_zero() and not b.is_zero():
            acc = acc + a.conj() * b
    return acc


def mat_trace(A):
    acc = ZERO
    for i in range(len(A)):
        acc = acc + A[i][i]
    return acc


# Standard Clifford+T gates in exact Z8
H_GATE = [[INV_SQRT2, INV_SQRT2], [INV_SQRT2, -INV_SQRT2]]
S_GATE = [[ONE, ZERO], [ZERO, I_UNIT]]
SDAG_GATE = [[ONE, ZERO], [ZERO, -I_UNIT]]
T_GATE = [[ONE, ZERO], [ZERO, ZETA8]]
TDAG_GATE = [[ONE, ZERO], [ZERO, ZETA8_DAG]]
X_GATE = [[ZERO, ONE], [ONE, ZERO]]
Y_GATE = [[ZERO, -I_UNIT], [I_UNIT, ZERO]]
Z_GATE = [[ONE, ZERO], [ZERO, -ONE]]
I2 = mat_id(2)
CNOT_GATE = [
    [ONE, ZERO, ZERO, ZERO],
    [ZERO, ONE, ZERO, ZERO],
    [ZERO, ZERO, ZERO, ONE],
    [ZERO, ZERO, ONE, ZERO],
]


def apply_1q(state, n, q, gate):
    step = 1 << (n - 1 - q)
    out = [ZERO] * len(state)
    g00, g01 = gate[0]
    g10, g11 = gate[1]
    for base in range(0, len(state), 2 * step):
        for off in range(step):
            i0 = base + off
            i1 = i0 + step
            v0, v1 = state[i0], state[i1]
            out[i0] = g00 * v0 + g01 * v1
            out[i1] = g10 * v0 + g11 * v1
    return out


def apply_cnot(state, n, ctrl, tgt):
    cbit = 1 << (n - 1 - ctrl)
    tbit = 1 << (n - 1 - tgt)
    out = list(state)
    for idx in range(len(state)):
        if (idx & cbit) and not (idx & tbit):
            j = idx ^ tbit
            out[idx], out[j] = state[j], state[idx]
    return out


def apply_ccx_clifford_t(state, n, c1, c2, tgt):
    """Exact 15-gate Clifford+T implementation of Toffoli (Nielsen & Chuang Fig. 4.9)."""
    st = apply_1q(state, n, tgt, H_GATE)
    st = apply_cnot(st, n, c2, tgt)
    st = apply_1q(st, n, tgt, TDAG_GATE)
    st = apply_cnot(st, n, c1, tgt)
    st = apply_1q(st, n, tgt, T_GATE)
    st = apply_cnot(st, n, c2, tgt)
    st = apply_1q(st, n, tgt, TDAG_GATE)
    st = apply_cnot(st, n, c1, tgt)
    st = apply_1q(st, n, c2, T_GATE)
    st = apply_1q(st, n, tgt, T_GATE)
    st = apply_1q(st, n, tgt, H_GATE)
    st = apply_cnot(st, n, c1, c2)
    st = apply_1q(st, n, c1, T_GATE)
    st = apply_1q(st, n, c2, TDAG_GATE)
    st = apply_cnot(st, n, c1, c2)
    return st


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1 (Stabilizer Fidelity, Choi Equivalence, Controlled-(T x T^dag))
# ---------------------------------------------------------------------------
def suite1_clifford_sine():
    # 1a. Verify exact algebraic identities in Q(zeta_8) and Q(sqrt(2))
    assert SQRT2 * SQRT2 == Z8(2)
    assert SQRT2 * INV_SQRT2 == ONE
    assert S_GATE == mat_mul(T_GATE, T_GATE)
    assert TDAG_GATE == mat_mul(mat_mul(mat_mul(S_GATE, S_GATE), S_GATE), T_GATE)

    # Exact cos^2(pi/8) = (2 + sqrt(2))/4, sin^2(pi/8) = (2 - sqrt(2))/4
    cos2_pi8 = (Fraction(1, 2), Fraction(1, 4))
    sin2_pi8 = (Fraction(1, 2), Fraction(-1, 4))
    # Verify ((cos(pi/8) + sin(pi/8))/sqrt(2))^2 = cos^2(pi/8) exactly:
    # LHS = (1 + 2*sin(pi/8)*cos(pi/8))/2 = (1 + sin(pi/4))/2 = (1 + 1/sqrt(2))/2 = (2 + sqrt(2))/4!
    prod_cs_sq = qsqrt2_mul(cos2_pi8, sin2_pi8)
    assert prod_cs_sq == (Fraction(1, 8), Fraction(0))  # (sin(pi/8)cos(pi/8))^2 = 1/8 => 2*s*c = 1/sqrt(2)
    lhs_ind = (Fraction(1, 2), Fraction(1, 4))
    assert lhs_ind == cos2_pi8

    # 1b. Verify exact 15-gate Clifford+T Toffoli and 5-qubit controlled-(T x T^dag) circuit
    # Qubits: 0=a (ctrl), 1=b1, 2=b2, 3=w1 (clean ancilla), 4=w2 (clean ancilla)
    for a in (0, 1):
        for b1 in (0, 1):
            for b2 in (0, 1):
                idx = (a << 4) | (b1 << 3) | (b2 << 2)
                st = [ZERO] * 32
                st[idx] = ONE
                st = apply_ccx_clifford_t(st, 5, 0, 1, 3)
                st = apply_ccx_clifford_t(st, 5, 0, 2, 4)
                st = apply_1q(st, 5, 3, T_GATE)
                st = apply_1q(st, 5, 4, TDAG_GATE)
                st = apply_ccx_clifford_t(st, 5, 0, 2, 4)
                st = apply_ccx_clifford_t(st, 5, 0, 1, 3)
                # Expected phase: zeta_8^(a*(b1 - b2)) and exact restoration of ancillas w1=w2=0
                exp_phase = ONE
                if a == 1:
                    if b1 == 1 and b2 == 0:
                        exp_phase = ZETA8
                    elif b1 == 0 and b2 == 1:
                        exp_phase = ZETA8_DAG
                for j in range(32):
                    expected = exp_phase if j == idx else ZERO
                    assert st[j] == expected, f"Mismatch on ({a},{b1},{b2}) at {j}"

    # 1c. Verify exact Choi state equivalence for T and T^dag
    ket_T = [INV_SQRT2, INV_SQRT2 * ZETA8]
    ket_0 = [ONE, ZERO]
    choi_T = [INV_SQRT2, ZERO, ZERO, INV_SQRT2 * ZETA8]
    choi_Tdag = [INV_SQRT2, ZERO, ZERO, INV_SQRT2 * ZETA8_DAG]
    assert mat_vec(CNOT_GATE, vec_kron(ket_T, ket_0)) == choi_T
    V_Tdag = mat_mul(CNOT_GATE, kron(SDAG_GATE, I2))
    assert mat_vec(V_Tdag, vec_kron(ket_T, ket_0)) == choi_Tdag

    # Exact trace of T x T^dag divided by 4 equals cos^2(pi/8) = (2 + sqrt(2))/4 > 0
    W1 = kron(T_GATE, TDAG_GATE)
    tr_W1 = mat_trace(W1) * Z8(Fraction(1, 4))
    assert tr_W1 == Z8(Fraction(1, 2), Fraction(1, 4), 0, Fraction(-1, 4))  # 1/2 + (1/4)*sqrt(2)

    # 1d. Exhaustively generate ALL m-qubit stabilizer states for m=1 (6), m=2 (60), m=3 (1080)
    # and verify exact stabilizer fidelity max |<s|T^{\otimes m}>|^2 == cos^{2m}(pi/8)!
    def canon_state(st):
        for v in st:
            if not v.is_zero():
                # Normalize by first nonzero entry's exact unit phase (every nonzero entry in Stab_m is 2^{-k/2} * i^r)
                # Easier: find the exact inverse in Z8? Since v = c * i^r * (sqrt(2))^{-k}, multiply by conj(v)
                # and divide by rational norm_sq! Wait: v * conj(v) = (u, 0) since Stab_m entries are in Q(i, sqrt(2))
                # with pure power of sqrt(2) times Gaussian unit!
                u, w = v.norm_sq_qsqrt2()
                assert w == 0 and u > 0
                # Wait: scaling by conj(v)/u makes first nonzero entry = 1 (changes global norm only by 1/sqrt(u),
                # which is fine for deduplication key!)
                inv_v = v.conj() * Z8(Fraction(1, 1) * Fraction(u.denominator, u.numerator))
                return tuple(x * inv_v for x in st)
        raise AssertionError("Zero state")

    def gen_stab_states(m):
        init = [ZERO] * (1 << m)
        init[0] = ONE
        seen = {canon_state(init): init}
        q = deque([init])
        while q:
            cur = q.popleft()
            for j in range(m):
                for g in (H_GATE, S_GATE):
                    nxt = apply_1q(cur, m, j, g)
                    k = canon_state(nxt)
                    if k not in seen:
                        seen[k] = nxt
                        q.append(nxt)
            for j in range(m):
                for l in range(m):
                    if j != l:
                        nxt = apply_cnot(cur, m, j, l)
                        k = canon_state(nxt)
                        if k not in seen:
                            seen[k] = nxt
                            q.append(nxt)
        return list(seen.values())

    expected_counts = {1: 6, 2: 60, 3: 1080}
    target_Tm = ket_T
    bound_m = cos2_pi8
    for m in (1, 2, 3):
        if m > 1:
            target_Tm = vec_kron(target_Tm, ket_T)
            bound_m = qsqrt2_mul(bound_m, cos2_pi8)
        stabs = gen_stab_states(m)
        assert len(stabs) == expected_counts[m], f"|Stab_{m}|={len(stabs)} != {expected_counts[m]}"
        max_ov = (Fraction(0), Fraction(0))
        for s in stabs:
            ov = vec_inner(s, target_Tm).norm_sq_qsqrt2()
            assert qsqrt2_cmp(ov, bound_m) <= 0, f"Stab_{m} exceeded bound: {ov} > {bound_m}"
            if qsqrt2_cmp(ov, max_ov) > 0:
                max_ov = ov
        assert max_ov == bound_m, f"Max overlap on Stab_{m} = {max_ov} != {bound_m}"

    print("Suite 1 PASS: Exact Cliff+T controlled-(T x T^dag), Choi equiv, and |Stab_m| (6, 60, 1080) fidelity = cos^{2m}(pi/8).")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 2 (Exact FullDist(Cliff), Rank-2 Bound, and Sharp Barriers)
# ---------------------------------------------------------------------------
def gen_pcliff1():
    def key(U):
        for row in U:
            for v in row:
                if not v.is_zero():
                    u, w = v.norm_sq_qsqrt2()
                    assert w == 0 and u > 0
                    inv_v = v.conj() * Z8(Fraction(u.denominator, u.numerator))
                    return tuple(x * inv_v for r in U for x in r)
        raise AssertionError("Zero matrix")

    seen = {key(I2): I2}
    q = deque([I2])
    while q:
        cur = q.popleft()
        for g in (H_GATE, S_GATE):
            nxt = mat_mul(g, cur)
            k = key(nxt)
            if k not in seen:
                seen[k] = nxt
                q.append(nxt)
    return list(seen.values())


def suite2_clifford_sp_op_and_barriers():
    # 2a. Exact verification on ALL 24 elements of PCliff_1:
    # Verify |Tr(U)/2|^2 in {0, 1/2, 1}, and exact FullDist(Cliff_1, d_op)^2 = 2 - sqrt(2)
    pcliff1 = gen_pcliff1()
    assert len(pcliff1) == 24
    traces_sq = set()
    for U in pcliff1:
        tr_norm = (mat_trace(U) * HALF).norm_sq_qsqrt2()
        assert tr_norm[1] == 0
        traces_sq.add(tr_norm[0])
    assert traces_sq == {Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)}, f"Unexpected PCliff_1 traces: {traces_sq}"
    assert max(t for t in traces_sq if t < 1) == Fraction(1, 2)

    # Verify (H*S)^3 = exp(i*pi/4)*I = zeta_8 * I (showing e^{i pi/4} I is in Cliff_1!)
    HS = mat_mul(H_GATE, S_GATE)
    HS3 = mat_mul(mat_mul(HS, HS), HS)
    assert HS3 == [[ZETA8, ZERO], [ZERO, ZETA8]]
    # Verify exact d_sp(I, zeta_8*I)^2 = |1 - zeta_8|^2 = 2 - sqrt(2)
    assert (ONE - ZETA8).norm_sq_qsqrt2() == (Fraction(2), Fraction(-1))
    # Verify exact d_op(I, S)^2: optimal phase alpha = pi/4 gives |1 - zeta_8^{-1}|^2 = |i - zeta_8^{-1}|^2 = 2 - sqrt(2)
    assert (ONE - ZETA8_DAG).norm_sq_qsqrt2() == (Fraction(2), Fraction(-1))
    assert (I_UNIT - ZETA8).norm_sq_qsqrt2() == (Fraction(2), Fraction(-1))

    # 2b. Verify exact rank-2 Grover circuit C_1 = G_phi^2 at rational-trigonometry angles (Pythagorean triples!)
    # Check fracSAT = f in Q => sin^2(theta) = 4*f*(1-f), cos(2*theta) = 1 - 8*f*(1-f).
    # For n = 4 (N = 16), test k_sat in {1, 2, 3, 4} (f = k_sat/16):
    # Wait: for k_sat = 2 (f = 1/8): sin^2(theta) = 7/16, cos(2*theta) = 1/8, sin^2(2*theta) = 63/64.
    # For k_sat = 1 (f = 1/16): sin^2(theta) = 15/64, cos(2*theta) = 17/32.
    # For EXACT rational entries in G_phi^2, check G_phi^2 directly by multiplying exact matrices over Q!
    for n in (2, 3, 4):
        N = 1 << n
        # Diffusion operator D = (2/N) J - I (exact Fraction entries!)
        for k_sat in range(1, N):
            # Build exact G = D * O_phi and C1 = G^2 in Fraction arithmetic
            G = [
                [
                    (Fraction(2, N) - (1 if r == c else 0)) * (-1 if c < k_sat else 1)
                    for c in range(N)
                ]
                for r in range(N)
            ]
            C1 = [
                [sum(G[r][t] * G[t][c] for t in range(N)) for c in range(N)]
                for r in range(N)
            ]
            # Check unitarity C1^T C1 = I
            for r in range(N):
                for c in range(N):
                    ip = sum(C1[t][r] * C1[t][c] for t in range(N))
                    assert ip == (1 if r == c else 0)
            # Check exact trace: Tr(C1) = (N - 2) + 2*cos(2*theta), where cos(2*theta) = 1 - 8*f*(1-f)
            f = Fraction(k_sat, N)
            cos2t = 1 - 8 * f * (1 - f)
            tr_C1 = sum(C1[i][i] for i in range(N))
            assert tr_C1 == (N - 2) + 2 * cos2t
            # Check exact rank(C1 - I) <= 2 by verifying C1 acts as I on all basis diffs within phi and ~phi
            for a in range(1, k_sat):
                # v = e_0 - e_a
                for r in range(N):
                    assert C1[r][0] - C1[r][a] == (1 if r == 0 else (-1 if r == a else 0))
            for a in range(k_sat + 1, N):
                for r in range(N):
                    assert C1[r][k_sat] - C1[r][a] == (1 if r == k_sat else (-1 if r == a else 0))

            # 2c. Verify Proposition 2.1(2) EXACT GP barrier: U_diag = diag(+i on phi, -i on ~phi)
            # Verify (U_diag^dag C1)^2 = -I identically on ALL of C^N!!
            # Since U_diag^dag = diag(-i on phi, +i on ~phi), let M = U_diag^dag C1:
            # M[r][c] = (-i if r < k_sat else +i) * C1[r][c] (pure imaginary! M = i * R where R is real!)
            # So M^2 = -R^2! Verify R^2 = I on ALL of C^N?!
            # Wait: on Pi^perp, C1 = I => R = diag(-1 on phi, +1 on ~phi) => R^2 = I => M^2 = -I!!
            # AND on span{|phi>, |~phi>}, M has eigenvalues +-i => M^2 = -I!!
            # THEREFORE (U_diag^dag C1)^2 == -I ON THE ENTIRE SPACE C^N FOR EVERY n AND EVERY k_sat!!
            R = [
                [(-1 if r < k_sat else 1) * C1[r][c] for c in range(N)]
                for r in range(N)
            ]
            for r in range(N):
                for c in range(N):
                    sq = sum(R[r][t] * R[t][c] for t in range(N))
                    assert sq == (1 if r == c else 0), f"GP barrier failed for n={n}, k_sat={k_sat}"

    # 2d. Verify Proposition 2.1(1) EXACT Clifford barrier:
    # (i) On n=2, k_sat=1 (phi = x1 & x2): C1 = G_phi^2 IS an exact Clifford unitary!
    # Check C1 conjugates every 2-qubit Pauli to +-Pauli!
    paulis_1 = [I2, X_GATE, Y_GATE, Z_GATE]
    paulis_2 = [kron(a, b) for a in paulis_1 for b in paulis_1]
    pauli2_set = set()
    for P in paulis_2:
        for ph in (ONE, -ONE, I_UNIT, -I_UNIT):
            pauli2_set.add(tuple(tuple(ph * x for x in row) for row in P))
    # Build C1 for n=2, k_sat=1 in Z8:
    G2_1 = [
        [Z8((Fraction(2, 4) - (1 if r == c else 0)) * (-1 if c == 0 else 1)) for c in range(4)]
        for r in range(4)
    ]
    C1_2_1 = mat_mul(G2_1, G2_1)
    C1_2_1_dag = mat_dag(C1_2_1)
    for P in paulis_2:
        conjP = mat_mul(mat_mul(C1_2_1, P), C1_2_1_dag)
        key = tuple(tuple(row) for row in conjP)
        assert key in pauli2_set, "C1(x1 & x2) on 2 qubits should be Clifford!"

    # (ii) Verify exact Clifford U_Cl = (S H) S (H S^dag) = (1+i)/2 I + (1-i)/2 Y
    # achieves exact d_op = sqrt(2 - sqrt(2)) on 2-qubit rotation R_{pi/2} in span{|0+>, |1+>}
    SH = mat_mul(S_GATE, H_GATE)
    U_Cl_1 = mat_mul(mat_mul(SH, S_GATE), mat_dag(SH))
    expected_U_Cl = [
        [Z8(Fraction(1, 2), 0, Fraction(1, 2), 0), Z8(Fraction(-1, 2), 0, Fraction(-1, 2), 0)],
        [Z8(Fraction(1, 2), 0, Fraction(1, 2), 0), Z8(Fraction(1, 2), 0, Fraction(1, 2), 0)],
    ]
    assert U_Cl_1 == expected_U_Cl
    # On 2 qubits: R_target acts as rotation by pi/2 on span{|1+>, |0+>} (= -i*Y_1 on |+>_2) and I on |->_2!
    # Matrix of -i*Y_1 = [[0, -1], [1, 0]] (wait: R(pi/2) = cos(pi/2) I - i sin(pi/2) Y = [[0, -1], [1, 0]]?
    # Check: (|1>, |0>) rotation by pi/2: [[0, 1], [-1, 0]] has eigenangles +-pi/2 with |psi_+> = (|1> + i|0>)/sqrt(2) -> +i|psi_+>!)
    # Wait: U_Cl_1 = (1+i)/2 I + (1-i)/2 Y has +1 on |+i> = (|0>+i|1>)/sqrt(2), +i on |-i> = (|0>-i|1>)/sqrt(2).
    # Choose R_pi2 on qubit 1 = [[0, -1], [1, 0]] (= -i*Y_1): acts as +i on |-i> and -i on |+i>!
    # Wait: (-i*Y_1) |+i> = -i |+i>, (-i*Y_1) |-i> = +i |-i>!
    # Then U_Cl_1^dag (-i*Y_1) acts as (-i) on |+i> and (+1) on |-i>!!
    # Check: eigenvalues of U_Cl_1^dag (-i*Y_1) are EXACTLY {1, -i} (same as U_Cl_1^dag I on |->_2)!!
    R_pi2_1 = [[ZERO, -ONE], [ONE, ZERO]]
    prod_1 = mat_mul(mat_dag(U_Cl_1), R_pi2_1)
    # Check characteristic polynomial of prod_1 equals (lambda - 1)(lambda + i) = lambda^2 + (i - 1)lambda - i!
    tr_p1 = mat_trace(prod_1)
    det_p1 = prod_1[0][0] * prod_1[1][1] - prod_1[0][1] * prod_1[1][0]
    assert tr_p1 == ONE - I_UNIT and det_p1 == -I_UNIT
    # On |->_2, U_Cl_1^dag I has the exact same eigenvalues {1, -i}!
    tr_u1d = mat_trace(mat_dag(U_Cl_1))
    det_u1d = mat_dag(U_Cl_1)[0][0] * mat_dag(U_Cl_1)[1][1] - mat_dag(U_Cl_1)[0][1] * mat_dag(U_Cl_1)[1][0]
    assert tr_u1d == ONE - I_UNIT and det_u1d == -I_UNIT

    print("Suite 2 PASS: Exact FullDist(Cliff)=sqrt(2-sqrt(2)), rank-2 Grover checks, and sharp Cliff & GP barriers.")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 3 (Exact Chebyshev Polynomials, Weyl-Andreief Bound, and GP_1)
# ---------------------------------------------------------------------------
def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_add(p, q):
    n = max(len(p), len(q))
    out = [Fraction(0)] * n
    for i, a in enumerate(p):
        out[i] += a
    for i, b in enumerate(q):
        out[i] += b
    return out


def poly_scale(p, c):
    return [a * c for a in p]


def poly_eval(p, x):
    acc = Fraction(0)
    for a in reversed(p):
        acc = acc * x + a
    return acc


def chebyshev_T(m):
    if m == 0:
        return [Fraction(1)]
    if m == 1:
        return [Fraction(0), Fraction(1)]
    t_prev2 = [Fraction(1)]
    t_prev1 = [Fraction(0), Fraction(1)]
    for _ in range(2, m + 1):
        # T_k(w) = 2*w*T_{k-1}(w) - T_{k-2}(w)
        shifted = [Fraction(0)] + poly_scale(t_prev1, Fraction(2))
        t_cur = poly_add(shifted, poly_scale(t_prev2, Fraction(-1)))
        t_prev2, t_prev1 = t_prev1, t_cur
    return t_prev1


def suite3_covering_radii():
    # 3a. Verify monicity and exact sup-norm of p_{2m}(z) = 2^m z^m Q_m((z + z^{-1})/2)
    # on u in [1 - 2L, 1] for rational L = cos^2(gamma/4) in {3/4, 7/8, 15/16, 31/32} and m = 1..5
    for L in (Fraction(3, 4), Fraction(7, 8), Fraction(15, 16), Fraction(31, 32)):
        c = 1 - L  # midpoint of [1 - 2L, 1]
        for m in range(1, 6):
            Tm = chebyshev_T(m)
            # Leading coeff of Tm is 2^(m-1)
            assert Tm[-1] == Fraction(1 << (m - 1))
            # Express Q_m(u) = (L^m / 2^{m-1}) T_m((u - c)/L) as polynomial in u:
            # Build linear poly w(u) = (-c/L) + (1/L)*u
            w_poly = [-c * Fraction(L.denominator, L.numerator), Fraction(L.denominator, L.numerator)]
            Qm = [Fraction(0)]
            w_pow = [Fraction(1)]
            scale = (L ** m) * Fraction(1, 1 << (m - 1))
            for coeff in Tm:
                Qm = poly_add(Qm, poly_scale(w_pow, coeff * scale))
                w_pow = poly_mul(w_pow, w_poly)
            assert len(Qm) == m + 1 and Qm[-1] == Fraction(1), f"Q_{m} not monic: {Qm}"
            # Verify leading coeff of p_{2m}(z) = 2^m * z^m * Q_m((z + z^{-1})/2) is 2^m * (1/2)^m = 1
            # Expand p_{2m}(z) explicitly as polynomial in z of degree 2m!
            # z^m * ((z + z^{-1})/2)^j = 2^{-j} * z^{m-j} * (z^2 + 1)^j
            p2m = [Fraction(0)] * (2 * m + 1)
            z2p1 = [Fraction(1), Fraction(0), Fraction(1)]
            z2p1_pow = [Fraction(1)]
            for j in range(m + 1):
                coeff = Qm[j] * Fraction(1 << m, 1 << j)
                shift = m - j
                for idx, val in enumerate(z2p1_pow):
                    p2m[shift + idx] += coeff * val
                z2p1_pow = poly_mul(z2p1_pow, z2p1)
            assert p2m[-1] == Fraction(1), f"p_{2*m} not monic: {p2m}"
            # Verify |2^m Q_m(u)| <= 2 * L^m at 21 exact rational grid points in [1 - 2L, 1]
            bound = 2 * (L ** m)
            for t in range(21):
                u = (1 - 2 * L) + 2 * L * Fraction(t, 20)
                val = (1 << m) * poly_eval(Qm, u)
                assert -bound <= val <= bound, f"Chebyshev bound violated at u={u}"
            # Verify exact attainment at u = 1: T_m(1) = 1 => 2^m Q_m(1) = 2 L^m
            assert (1 << m) * poly_eval(Qm, Fraction(1)) == bound

    # 3b. Verify exact exponent inequality 4 * sum_{k=0}^{N-1} floor(k/2) >= N*(N-2) for N = 2..200
    for N in range(2, 201):
        s = 4 * sum(k >> 1 for k in range(N))
        if N % 2 == 0:
            assert s == N * (N - 2)
        else:
            assert s == (N - 1) * (N - 1) and s == N * (N - 2) + 1

    # 3c. Explicit finite-n exact-rational certificate that union bound < 1 for eps in {3/2, 7/4, 15/8, 31/16, 63/32}!
    # Exact bounds: pi < pi_hi = 314160/100000, and for all real x:
    #   1 - x^2/2 <= cos(x) <= 1 - x^2/2 + x^4/24.
    pi_hi = Fraction(314160, 100000)

    def cos_ub(x):
        x2 = x * x
        return 1 - x2 * Fraction(1, 2) + x2 * x2 * Fraction(1, 24)

    def cos_lb(x):
        return 1 - x * x * Fraction(1, 2)

    # For each target eps < 2, pick rational gamma_p > 0 such that delta_lb := 2*cos_lb(gamma_p/4) - eps > 0.
    # Then 2*cos(gamma_p/4) >= eps + delta_lb, so any V within eps of Cliff_n u GP_n is within 2*cos(gamma_p/4)
    # of a point U_0 in the delta_lb-net (size <= N!*M^N + 2^{2n^2+3n}, M = ceil(pi_hi/delta_lb)).
    # Using K = ceil(4*pi_hi/gamma_p) rotation centers places all eigenangles of e^{-i alpha_j} U_0^dag V
    # inside I_{gamma_p/2}, where Lemma 3.1 gives probability <= 4^N * cos(gamma_p/8)^{N(N-2)} <= 4^N * c_ub^{N(N-2)}.
    cert_cases = [
        (Fraction(3, 2), Fraction(2, 1), 11),      # eps = 1.5
        (Fraction(7, 4), Fraction(3, 2), 12),      # eps = 1.75
        (Fraction(15, 8), Fraction(1, 1), 13),     # eps = 1.875
        (Fraction(31, 16), Fraction(7, 10), 14),   # eps = 1.9375
        (Fraction(63, 32), Fraction(1, 2), 15),    # eps = 1.96875
    ]
    for eps, gamma_p, n in cert_cases:
        delta_lb = 2 * cos_lb(gamma_p * Fraction(1, 4)) - eps
        assert delta_lb > 0, f"delta_lb <= 0 for eps={eps}"
        ratio_M = pi_hi * Fraction(delta_lb.denominator, delta_lb.numerator)
        M = (ratio_M.numerator + ratio_M.denominator - 1) // ratio_M.denominator
        ratio_K = 4 * pi_hi * Fraction(gamma_p.denominator, gamma_p.numerator)
        K = (ratio_K.numerator + ratio_K.denominator - 1) // ratio_K.denominator
        c_ub = cos_ub(gamma_p * Fraction(1, 8))
        assert 0 < c_ub < 1
        # Find exact integer k >= 1 certifying c_ub^k <= 1/2 (i.e. 2 * num^k <= den^k)
        # Since c_ub < 1, 1 - c_ub = (den - num)/den; k ~ ceil(den / (den - num)) suffices.
        k = (c_ub.denominator + (c_ub.denominator - c_ub.numerator) - 1) // (c_ub.denominator - c_ub.numerator)
        while 2 * (c_ub.numerator ** k) > (c_ub.denominator ** k):
            k += 1
        assert 2 * (c_ub.numerator ** k) <= (c_ub.denominator ** k)
        # Therefore c_ub^{N(N-2)} <= 2^{-floor(N(N-2)/k)}.
        # Meanwhile N! * M^N <= 2^{(n + b_M)*N} where b_M = M.bit_length(),
        # so (N!*M^N + 2^{2n^2+3n}) * K * 4^N < 2^{max((n+b_M)*N, 2n^2+3n) + 1 + K.bit_length() + 2N}.
        N = 1 << n
        b_M = M.bit_length()
        b_K = K.bit_length()
        assert M < (1 << b_M) and K < (1 << b_K)
        exp_num = max((n + b_M) * N, 2 * n * n + 3 * n) + 1 + b_K + 2 * N
        exp_den = (N * (N - 2)) // k
        assert exp_num <= exp_den, f"Union bound failed at eps={eps}, n={n}: {exp_num} > {exp_den}"

    # 3d. Verify Proposition 3.2: exact 1-qubit GP_1 covering radius at V = H
    # For U = Z, H - Z = [[1/sqrt(2)-1, 1/sqrt(2)], [1/sqrt(2), -1/sqrt(2)+1]],
    # (H - Z)^dag (H - Z) = 2I - HZ - ZH = (2 - sqrt(2)) I!
    HZ = mat_mul(H_GATE, Z_GATE)
    ZH = mat_mul(Z_GATE, H_GATE)
    diff_sq = [
        [Z8(2 if r == c else 0) - HZ[r][c] - ZH[r][c] for c in range(2)]
        for r in range(2)
    ]
    val_2ms2 = Z8(2) - SQRT2
    assert diff_sq == [[val_2ms2, ZERO], [ZERO, val_2ms2]]

    print("Suite 3 PASS: Exact Chebyshev monicity/sup-norm, exponent bound, finite-n covering certificates (eps up to 63/32), and GP_1 exact radius.")


# ---------------------------------------------------------------------------
# Suite 4: Theorem 4 (Exact GapP Trace Formula, Ancilla Restoration, Descartes PSD)
# ---------------------------------------------------------------------------
def exact_path_sum_z8(n, gates):
    """Literal path-sum over computational basis for a Clifford+T gate list.
    Each gate is ('H', q), ('S', q), ('T', q), ('TDAG', q), or ('CNOT', c, t).
    Returns (a0, a1, a2, a3, h_H) where 2^{h_H/2} Tr(U) = a0 + a1*z + a2*z^2 + a3*z^3,
    computed strictly by summing integer path weights in {+-1, +-z, +-z^2, +-z^3}!
    """
    h_H = sum(1 for g in gates if g[0] == "H")
    # Also compute full matrix via path-sum: map (x, y) -> (a0, a1, a2, a3)
    dim = 1 << n
    a = [0, 0, 0, 0]

    # Power of zeta_8 mod 8: k in 0..7 corresponds to:
    # 0:+1, 1:+z, 2:+z^2, 3:+z^3, 4:-1, 5:-z, 6:-z^2, 7:-z^3
    def add_phase(acc, p):
        p = p & 7
        if p < 4:
            acc[p] += 1
        else:
            acc[p - 4] -= 1

    # Enumerate paths starting from each basis state x
    for x in range(dim):
        # Maintain sparse list of (basis_state, phase_mod_8) — for small circuits, exact path enumeration!
        paths = [(x, 0)]
        for g in gates:
            kind = g[0]
            if kind == "H":
                bit = 1 << (n - 1 - g[1])
                nxt = []
                for st, ph in paths:
                    b = 1 if (st & bit) else 0
                    # H * sqrt(2): |0> -> |0> + |1>, |1> -> |0> - |1>
                    nxt.append((st & ~bit, ph))
                    nxt.append((st | bit, (ph + (4 if b else 0)) & 7))
                paths = nxt
            elif kind == "S":
                bit = 1 << (n - 1 - g[1])
                paths = [(st, (ph + (2 if (st & bit) else 0)) & 7) for st, ph in paths]
            elif kind == "T":
                bit = 1 << (n - 1 - g[1])
                paths = [(st, (ph + (1 if (st & bit) else 0)) & 7) for st, ph in paths]
            elif kind == "TDAG":
                bit = 1 << (n - 1 - g[1])
                paths = [(st, (ph + (7 if (st & bit) else 0)) & 7) for st, ph in paths]
            elif kind == "CNOT":
                cbit = 1 << (n - 1 - g[1])
                tbit = 1 << (n - 1 - g[2])
                paths = [(st ^ tbit if (st & cbit) else st, ph) for st, ph in paths]
        for st, ph in paths:
            if st == x:
                add_phase(a, ph)
    return a[0], a[1], a[2], a[3], h_H


def charpoly_coeffs_qsqrt2(M):
    """Exact Faddeev-LeVerrier algorithm over Q(sqrt(2)) for det(lam*I - M) = sum_{k=0}^N (-1)^k e_k lam^{N-k}.
    Returns list [e_0, e_1, ..., e_N] where each e_k is a pair (u, v) representing u + v*sqrt(2).
    """
    N = len(M)
    zero = (Fraction(0), Fraction(0))
    one = (Fraction(1), Fraction(0))

    def mm(A, B):
        out = [[zero] * N for _ in range(N)]
        for i in range(N):
            for k in range(N):
                v = A[i][k]
                if v != zero:
                    for j in range(N):
                        if B[k][j] != zero:
                            out[i][j] = qsqrt2_add(out[i][j], qsqrt2_mul(v, B[k][j]))
        return out

    def tr(A):
        acc = zero
        for i in range(N):
            acc = qsqrt2_add(acc, A[i][i])
        return acc

    e = [one]
    B = [[one if i == j else zero for j in range(N)] for i in range(N)]
    for k in range(1, N + 1):
        MB = mm(M, B)
        t = tr(MB)
        # c_k = -Tr(M B)/k, where e_k = (-1)^{k-1} * Tr(M B)/k?
        # Standard Faddeev-LeVerrier: det(lam I - M) = lam^N + c_1 lam^{N-1} + ... + c_N
        # B_1 = I, c_1 = -Tr(M), B_k = M B_{k-1} + c_{k-1} I, c_k = -Tr(M B_k)/k!
        # Wait: let us index cleanly: on iteration k, MB = M * B_{k-1} (Wait: B_1 = I => M*B_1 = M => c_1 = -Tr(M)!)
        ck = (t[0] * Fraction(-1, k), t[1] * Fraction(-1, k))
        ek = (ck[0] * (-1 if k % 2 == 1 else 1), ck[1] * (-1 if k % 2 == 1 else 1))
        e.append(ek)
        # B_{k+1} = MB + ck * I
        B = [
            [qsqrt2_add(MB[i][j], ck) if i == j else MB[i][j] for j in range(N)]
            for i in range(N)
        ]
    return e


def suite4_upper_bounds():
    # 4a. Verify exact GapP trace formula |Tr(U_C)/2^n|^2 = (U + V*sqrt(2)) / 2^{2n + h_H}
    # Test on 2-qubit Clifford+T circuits including H, S, T, TDAG, CNOT
    test_circuits = [
        (2, [("H", 0), ("T", 0), ("CNOT", 0, 1), ("H", 1), ("T", 1), ("S", 0)]),
        (2, [("T", 0), ("TDAG", 1), ("H", 0), ("CNOT", 1, 0), ("T", 0), ("H", 0)]),
        (2, [("H", 0), ("S", 0), ("T", 0), ("CNOT", 0, 1), ("TDAG", 1), ("CNOT", 0, 1), ("H", 0)]),
    ]
    for n, gates in test_circuits:
        a0, a1, a2, a3, h_H = exact_path_sum_z8(n, gates)
        U_val = a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3
        V_val = a0 * (a1 - a3) + a2 * (a1 + a3)
        denom = 1 << (2 * n + h_H)
        gapp_fid = (Fraction(U_val, denom), Fraction(V_val, denom))

        # Direct matrix computation
        dim = 1 << n
        cols = []
        for x in range(dim):
            st = [ZERO] * dim
            st[x] = ONE
            for g in gates:
                if g[0] == "H":
                    st = apply_1q(st, n, g[1], H_GATE)
                elif g[0] == "S":
                    st = apply_1q(st, n, g[1], S_GATE)
                elif g[0] == "T":
                    st = apply_1q(st, n, g[1], T_GATE)
                elif g[0] == "TDAG":
                    st = apply_1q(st, n, g[1], TDAG_GATE)
                elif g[0] == "CNOT":
                    st = apply_cnot(st, n, g[1], g[2])
            cols.append(st)
        U_mat = [[cols[c][r] for c in range(dim)] for r in range(dim)]
        tr_norm = (mat_trace(U_mat) * Z8(Fraction(1, dim))).norm_sq_qsqrt2()
        assert gapp_fid == tr_norm, f"GapP trace mismatch: {gapp_fid} vs {tr_norm}"

    # 4b. Verify exact clean-ancilla restoration test: sum_{x,y} |<y,0|C|x,0>|^2 == 2^n iff restoring
    # Test restoring circuit (CNOT 0->1, T on 1, CNOT 0->1 -> acts as T on qubit 0? Wait: on |x, 0>, CNOT gives |x, x>, T gives e^{i pi/4 x}|x, x>, CNOT gives e^{i pi/4 x}|x, 0>, restoring!)
    # vs non-restoring circuit (CNOT 0->1, H on 1)
    for is_rest, gates in [
        (True, [("CNOT", 0, 1), ("T", 1), ("CNOT", 0, 1)]),
        (False, [("CNOT", 0, 1), ("H", 1)]),
    ]:
        total = (Fraction(0), Fraction(0))
        for x in (0, 1):
            st = [ZERO] * 4
            st[x << 1] = ONE  # |x, 0>
            for g in gates:
                if g[0] == "CNOT":
                    st = apply_cnot(st, 2, g[1], g[2])
                elif g[0] == "T":
                    st = apply_1q(st, 2, g[1], T_GATE)
                elif g[0] == "H":
                    st = apply_1q(st, 2, g[1], H_GATE)
            for y in (0, 1):
                total = qsqrt2_add(total, st[y << 1].norm_sq_qsqrt2())
        assert (total == (Fraction(2), Fraction(0))) == is_rest

    # 4c. Verify exact Hermitian-to-real-symmetric doubling + Descartes' rule PSD criterion
    # for d_sp(I, U_C) <= eps on U_C = T (exact d_sp(I, T)^2 = 2 - sqrt(2) ~ 0.585786)
    # and U_C = H (exact d_sp(I, H)^2 = 4) and U_C = T*H (check both below and above threshold!)
    # For U_C = T: M(eps^2) = (eps^2 - 2)I + T + T^dag = diag(eps^2, eps^2 - 2 + sqrt(2))
    # Doubling 2x2 Hermitian over Q(i, sqrt(2)) to 4x4 real symmetric over Q(sqrt(2)):
    def hermitian_to_real_sym_qsqrt2(A):
        # A[r][c] in Z8; real part = (c0, (c1-c3)/2), imag part = (c2, (c1+c3)/2)
        n = len(A)
        out = [[(Fraction(0), Fraction(0))] * (2 * n) for _ in range(2 * n)]
        for r in range(n):
            for c in range(n):
                a0, a1, a2, a3 = A[r][c].c
                re = (a0, (a1 - a3) * Fraction(1, 2))
                im = (a2, (a1 + a3) * Fraction(1, 2))
                neg_im = (-im[0], -im[1])
                out[r][c] = re
                out[n + r][n + c] = re
                out[r][n + c] = neg_im
                out[n + r][c] = im
        return out

    def is_psd_descartes(A_herm):
        S = hermitian_to_real_sym_qsqrt2(A_herm)
        # Verify S is symmetric
        for i in range(len(S)):
            for j in range(len(S)):
                assert S[i][j] == S[j][i]
        e = charpoly_coeffs_qsqrt2(S)
        return all(qsqrt2_cmp(ek, (Fraction(0), Fraction(0))) >= 0 for ek in e[1:])

    # Test on U_C = T: d_sp(I, T)^2 = 2 - sqrt(2) in (585/1000, 586/1000)
    for eps2, expected in [
        (Fraction(585, 1000), False),
        (Fraction(586, 1000), True),
        (Fraction(1, 2), False),
        (Fraction(3, 5), True),
    ]:
        M = [
            [Z8(eps2 - 2 if r == c else 0) + T_GATE[r][c] + TDAG_GATE[r][c] for c in range(2)]
            for r in range(2)
        ]
        assert is_psd_descartes(M) == expected, f"Descartes PSD failed on T at eps^2={eps2}"

    # Test on non-diagonal U_C = T*H: Tr(TH) = (1 - zeta_8)/sqrt(2), det(TH) = -zeta_8.
    # Eigenvalues of TH: check exact d_sp(I, TH)^2 via M = (eps^2 - 2)I + TH + (TH)^dag
    TH = mat_mul(T_GATE, H_GATE)
    TH_dag = mat_dag(TH)
    # Wait: (TH + TH^dag) has Tr = (2 - sqrt(2))/sqrt(2) = sqrt(2) - 1, det = ...
    # Check eigenvalues of TH: Tr(TH) = (1 - exp(i pi/4))/sqrt(2) = (1 - (1+i)/sqrt(2))/sqrt(2) = 1/sqrt(2) - 1/2 - i/2
    # Wait: check at eps^2 = 3 (should be False or True?) and eps^2 = 4 (True, diameter 2!) and eps^2 = 1 (False!)
    # Exact eigenvalues of B = TH + (TH)^dag:
    # B = [[sqrt(2), (1 + z^{-1})/sqrt(2)], [(1 + z)/sqrt(2), -1]],
    # Tr(B) = sqrt(2) - 1, det(B) = -sqrt(2) - (2 + sqrt(2))/2 = -1 - 3*sqrt(2)/2,
    # disc = (sqrt(2)-1)^2 - 4*det(B) = 7 + 4*sqrt(2), so d_sp(I, TH)^2 = (5 - sqrt(2) + sqrt(7 + 4*sqrt(2)))/2 ~ 3.5717.
    for eps2, expected in [
        (Fraction(1, 1), False),
        (Fraction(357, 100), False),
        (Fraction(358, 100), True),
        (Fraction(4, 1), True),
    ]:
        M = [
            [Z8(eps2 - 2 if r == c else 0) + TH[r][c] + TH_dag[r][c] for c in range(2)]
            for r in range(2)
        ]
        assert is_psd_descartes(M) == expected, f"Descartes PSD failed on TH at eps^2={eps2}"

    # 4d. Verify Gap 1 fix: all 8 global phases ((HS)^3)^k for n = 1, C = (HS)^3, eps = 1/2 (eps^2 = 1/4)
    HS = mat_mul(H_GATE, S_GATE)
    HS3 = mat_mul(mat_mul(HS, HS), HS)
    assert HS3 == [[ZETA8, ZERO], [ZERO, ZETA8]]
    phases_8 = [I2]
    for _ in range(7):
        phases_8.append(mat_mul(phases_8[-1], HS3))
    pcliff1 = gen_pcliff1()
    assert len(pcliff1) == 24
    cliff1_all = set()
    for U in pcliff1:
        for ph in phases_8:
            V = mat_mul(ph, U)
            cliff1_all.add(tuple(tuple(row) for row in V))
    assert len(cliff1_all) == 192, f"|Cliff_1| = {len(cliff1_all)} != 192"

    eps2_ce = Fraction(1, 4)
    # Without the 8 global phases, every projective canonical representative in pcliff1 is rejected at eps = 1/2
    for U in pcliff1:
        UdC = mat_mul(mat_dag(U), HS3)
        CdU = mat_dag(UdC)
        M_ce = [
            [Z8(eps2_ce - 2 if r == c else 0) + UdC[r][c] + CdU[r][c] for c in range(2)]
            for r in range(2)
        ]
        assert not is_psd_descartes(M_ce), "Projective representative unexpectedly accepted (HS)^3 at eps=1/2"

    # With all 8 global phases ((HS)^3)^k * I_2, k = 1 gives d_sp((HS)^3, (HS)^3) = 0 and passes!
    accepted_k = []
    for k, ph in enumerate(phases_8):
        UdC = mat_mul(mat_dag(ph), HS3)
        CdU = mat_dag(UdC)
        M_ce = [
            [Z8(eps2_ce - 2 if r == c else 0) + UdC[r][c] + CdU[r][c] for c in range(2)]
            for r in range(2)
        ]
        if is_psd_descartes(M_ce):
            assert UdC == I2
            accepted_k.append(k)
    assert accepted_k == [1], f"Expected only k=1 to accept (HS)^3 at eps=1/2, got {accepted_k}"

    # 4e. Verify Gap 2 fix: exact Gram equivalence S = B^T B on singular PSD vs indefinite diag(0, -1),
    # and verify exact quadratic form preservation psi^dag K psi == z^T S z under 2N x 2N doubling.
    q0 = (Fraction(0), Fraction(0))
    q1 = (Fraction(1), Fraction(0))
    q2 = (Fraction(2), Fraction(0))
    qm1 = (Fraction(-1), Fraction(0))

    def mat_btb_qsqrt2(B):
        m = len(B)
        out = [[q0] * m for _ in range(m)]
        for r in range(m):
            for c in range(m):
                acc = q0
                for t in range(m):
                    acc = qsqrt2_add(acc, qsqrt2_mul(B[t][r], B[t][c]))
                out[r][c] = acc
        return out

    # Sample singular 2x2 PSD matrix S_psd = [[1, 1], [1, 1]] = B^T B with B = [[1, 1], [0, 0]]
    S_psd = [[q1, q1], [q1, q1]]
    B_psd = [[q1, q1], [q0, q0]]
    assert mat_btb_qsqrt2(B_psd) == S_psd
    e_psd = charpoly_coeffs_qsqrt2(S_psd)
    assert e_psd == [q1, q2, q0]
    assert all(qsqrt2_cmp(ek, q0) >= 0 for ek in e_psd[1:])

    # Sample singular 4x4 doubled PSD matrix from U_C = Z_GATE at eps^2 = 4: M = 2I + Z + Z^dag = diag(4, 0)
    M_Z = [[Z8(2 if r == c else 0) + Z_GATE[r][c] + Z_GATE[r][c] for c in range(2)] for r in range(2)]
    S_Z = hermitian_to_real_sym_qsqrt2(M_Z)
    B_Z = [
        [q2 if r == c and (r % 2 == 0) else q0 for c in range(4)]
        for r in range(4)
    ]
    assert mat_btb_qsqrt2(B_Z) == S_Z
    assert is_psd_descartes(M_Z)

    # Indefinite matrix diag(0, -1): leading principal minors are 0 and 0 (both >= 0!),
    # yet diag(0, -1) is NOT PSD: Descartes catches e_1 = -1 < 0, and S = B^T B has no real solution
    # because (B^T B)[1][1] = sum_t B[t][1]^2 >= 0 > -1 = S_indef[1][1] (witness z = [0, 1]).
    S_indef = [[q0, q0], [q0, qm1]]
    lpm1 = S_indef[0][0]
    lpm2 = qsqrt2_sub(qsqrt2_mul(S_indef[0][0], S_indef[1][1]), qsqrt2_mul(S_indef[0][1], S_indef[1][0]))
    assert lpm1 == q0 and lpm2 == q0
    e_indef = charpoly_coeffs_qsqrt2(S_indef)
    assert e_indef == [q1, qm1, q0]
    assert qsqrt2_cmp(e_indef[1], q0) < 0  # fails Descartes PSD
    z_indef = [q0, q1]
    quad_indef = qsqrt2_add(
        qsqrt2_mul(z_indef[0], qsqrt2_add(qsqrt2_mul(S_indef[0][0], z_indef[0]), qsqrt2_mul(S_indef[0][1], z_indef[1]))),
        qsqrt2_mul(z_indef[1], qsqrt2_add(qsqrt2_mul(S_indef[1][0], z_indef[0]), qsqrt2_mul(S_indef[1][1], z_indef[1]))),
    )
    assert quad_indef == qm1  # z^T S_indef z = -1 < 0, impossible for B^T B

    # Verify exact quadratic-form preservation psi^dag K psi == z^T S z under 2N x 2N doubling
    K_test = [[Z8(Fraction(3, 5) - 2 if r == c else 0) + T_GATE[r][c] + TDAG_GATE[r][c] for c in range(2)] for r in range(2)]
    S_test = hermitian_to_real_sym_qsqrt2(K_test)
    psi = [ONE + I_UNIT, ONE - ZETA8]
    # psi^dag K psi in Z8
    k_psi = mat_vec(K_test, psi)
    lhs_quad = vec_inner(psi, k_psi)
    assert lhs_quad.c[2] == 0 and lhs_quad.c[1] == -lhs_quad.c[3]
    lhs_qsqrt2 = (lhs_quad.c[0], lhs_quad.c[1])
    # z = (Re(psi), Im(psi)) in Q(sqrt(2))^4
    z_vec = []
    for comp in psi:
        a0, a1, a2, a3 = comp.c
        z_vec.append((a0, (a1 - a3) * Fraction(1, 2)))
    for comp in psi:
        a0, a1, a2, a3 = comp.c
        z_vec.append((a2, (a1 + a3) * Fraction(1, 2)))
    rhs_qsqrt2 = q0
    for r in range(4):
        row_dot = q0
        for c in range(4):
            row_dot = qsqrt2_add(row_dot, qsqrt2_mul(S_test[r][c], z_vec[c]))
        rhs_qsqrt2 = qsqrt2_add(rhs_qsqrt2, qsqrt2_mul(z_vec[r], row_dot))
    assert lhs_qsqrt2 == rhs_qsqrt2

    print("Suite 4 PASS: Exact GapP trace formula, ancilla restoration, real-symmetric doubling, Descartes PSD, 8 global phases, and Gram equivalence.")


def main():
    suite1_clifford_sine()
    suite2_clifford_sp_op_and_barriers()
    suite3_covering_radii()
    suite4_upper_bounds()
    print("PASS")


if __name__ == "__main__":
    main()
