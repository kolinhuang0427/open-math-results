"""Exact pure-stdlib mechanical verification for PROOF.md
(targets/fghz03-0312209-bqnc0-gap-and-space: Fenner-Green-Homer-Zhang 2003/2005).

Uses strictly int, Fraction, itertools, collections, dataclasses, and integer math.
Zero float, zero complex, zero '/', zero '**', zero pow(), zero random, zero 3rd-party.
"""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
import math


# =============================================================================
# 0. Exact integer / rational / Q(sqrt(2), i) arithmetic helpers
# =============================================================================

def int_pow(base: int, exp: int) -> int:
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def frac_pow(f: Fraction, exp: int) -> Fraction:
    assert exp >= 0
    return Fraction(int_pow(f.numerator, exp), int_pow(f.denominator, exp))


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    assert b.numerator != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def frac_inv(b: Fraction) -> Fraction:
    assert b.numerator != 0
    return Fraction(b.denominator, b.numerator)


def sign_qsqrt2(a: Fraction, b: Fraction) -> int:
    """Exact sign of a + b*sqrt(2) in {-1, 0, +1}."""
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    # Opposite signs: compare a^2 with 2*b^2
    a2 = a * a
    two_b2 = 2 * b * b
    if a2 == two_b2:
        return 0
    if a > 0:
        return 1 if a2 > two_b2 else -1
    return 1 if two_b2 > a2 else -1


@dataclass(frozen=True)
class QSqrt2:
    """Exact element a + b*sqrt(2) of Q(sqrt(2))."""
    a: Fraction
    b: Fraction

    def __add__(self, o: "QSqrt2") -> "QSqrt2":
        return QSqrt2(self.a + o.a, self.b + o.b)

    def __sub__(self, o: "QSqrt2") -> "QSqrt2":
        return QSqrt2(self.a - o.a, self.b - o.b)

    def __mul__(self, o: "QSqrt2") -> "QSqrt2":
        return QSqrt2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def pow_int(self, exp: int) -> "QSqrt2":
        res = QSqrt2(Fraction(1), Fraction(0))
        base = self
        e = exp
        while e > 0:
            if e & 1:
                res = res * base
            base = base * base
            e >>= 1
        return res

    def cmp_ge(self, o: "QSqrt2") -> bool:
        d = self - o
        return sign_qsqrt2(d.a, d.b) >= 0

    def cmp_le(self, o: "QSqrt2") -> bool:
        d = self - o
        return sign_qsqrt2(d.a, d.b) <= 0

    def cmp_gt(self, o: "QSqrt2") -> bool:
        d = self - o
        return sign_qsqrt2(d.a, d.b) > 0


@dataclass(frozen=True)
class QSqrt2I:
    """Exact element (a + b*sqrt(2)) + i*(c + d*sqrt(2)) of Q(sqrt(2), i)."""
    a: Fraction
    b: Fraction
    c: Fraction
    d: Fraction

    def __add__(self, o: "QSqrt2I") -> "QSqrt2I":
        return QSqrt2I(self.a + o.a, self.b + o.b, self.c + o.c, self.d + o.d)

    def __sub__(self, o: "QSqrt2I") -> "QSqrt2I":
        return QSqrt2I(self.a - o.a, self.b - o.b, self.c - o.c, self.d - o.d)

    def __mul__(self, o: "QSqrt2I") -> "QSqrt2I":
        # (re1 + i*im1)(re2 + i*im2) = (re1*re2 - im1*im2) + i*(re1*im2 + im1*re2)
        r1 = QSqrt2(self.a, self.b)
        i1 = QSqrt2(self.c, self.d)
        r2 = QSqrt2(o.a, o.b)
        i2 = QSqrt2(o.c, o.d)
        re = r1 * r2 - i1 * i2
        im = r1 * i2 + i1 * r2
        return QSqrt2I(re.a, re.b, im.a, im.b)

    def norm_sq(self) -> QSqrt2:
        r = QSqrt2(self.a, self.b)
        im = QSqrt2(self.c, self.d)
        return r * r + im * im

    def conj(self) -> "QSqrt2I":
        return QSqrt2I(self.a, self.b, -self.c, -self.d)


Z0 = QSqrt2I(Fraction(0), Fraction(0), Fraction(0), Fraction(0))
Z1 = QSqrt2I(Fraction(1), Fraction(0), Fraction(0), Fraction(0))
ZM1 = QSqrt2I(Fraction(-1), Fraction(0), Fraction(0), Fraction(0))
ZI = QSqrt2I(Fraction(0), Fraction(0), Fraction(1), Fraction(0))
INV_SQRT2 = QSqrt2I(Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0))
M_INV_SQRT2 = QSqrt2I(Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(0))
T_PHASE = QSqrt2I(Fraction(0), Fraction(1, 2), Fraction(0), Fraction(1, 2))


def make_pythag_ry(m_param: int) -> list:
    """Exact unitary single-qubit rotation [[a, -b], [b, a]] scaled by 1/c for Pythagorean triple."""
    a = m_param * m_param - 1
    b = 2 * m_param
    c = m_param * m_param + 1
    assert a * a + b * b == c * c
    ca = QSqrt2I(Fraction(a, c), Fraction(0), Fraction(0), Fraction(0))
    cb = QSqrt2I(Fraction(b, c), Fraction(0), Fraction(0), Fraction(0))
    mcb = QSqrt2I(Fraction(-b, c), Fraction(0), Fraction(0), Fraction(0))
    return [[ca, mcb], [cb, ca]]


GATE_1Q = {
    "I": [[Z1, Z0], [Z0, Z1]],
    "X": [[Z0, Z1], [Z1, Z0]],
    "Z": [[Z1, Z0], [Z0, ZM1]],
    "H": [[INV_SQRT2, INV_SQRT2], [INV_SQRT2, M_INV_SQRT2]],
    "S": [[Z1, Z0], [Z0, ZI]],
    "T": [[Z1, Z0], [Z0, T_PHASE]],
    "RY5": make_pythag_ry(5),         # P(1) = (10/26)^2 = 25/169
    "RY3": make_pythag_ry(3),         # P(1) = (6/10)^2 = 9/25
    "RY50000": make_pythag_ry(50000), # P(1) ~ 1.6e-9 < tau(K=2)
    "RY1000000": make_pythag_ry(1000000), # P(1) ~ 4e-12 < tau(K=3)
    "RY_TINY": make_pythag_ry(1000000000), # P(1) ~ 4e-18 < tau(K=4)
}

GATE_2Q = {
    "CNOT": [
        [Z1, Z0, Z0, Z0],
        [Z0, Z1, Z0, Z0],
        [Z0, Z0, Z0, Z1],
        [Z0, Z0, Z1, Z0],
    ],
    "CZ": [
        [Z1, Z0, Z0, Z0],
        [Z0, Z1, Z0, Z0],
        [Z0, Z0, Z1, Z0],
        [Z0, Z0, Z0, ZM1],
    ],
}


def verify_unitarity(mat: list) -> None:
    dim = len(mat)
    for i in range(dim):
        for j in range(dim):
            acc = Z0
            for k in range(dim):
                acc = acc + mat[k][i].conj() * mat[k][j]
            expected = Z1 if i == j else Z0
            assert acc == expected, f"Non-unitary at ({i},{j}): {acc}"


# =============================================================================
# 1. Exact Depth-d Quantum Circuit Simulator & Dependency Graph
# =============================================================================

@dataclass(frozen=True)
class QuantumCircuit:
    num_qubits: int
    layers: tuple  # tuple of layers; each layer is tuple of (gate_name, qubits_tuple)
    outputs: tuple # sorted tuple of output qubit indices

    def validate(self) -> None:
        for layer in self.layers:
            used = set()
            for gname, qs in layer:
                for q in qs:
                    assert 0 <= q < self.num_qubits
                    assert q not in used, f"Overlapping gate on qubit {q}"
                    used.add(q)
                if len(qs) == 1:
                    assert gname in GATE_1Q
                elif len(qs) == 2:
                    assert gname in GATE_2Q
                else:
                    raise AssertionError("Only 1- and 2-qubit gates supported")

    def simulate_state(self, x_bits: tuple) -> list:
        """Exact state vector in Q(sqrt(2), i) on 2^m basis states."""
        m = self.num_qubits
        dim = 1 << m
        init_idx = 0
        for i, bit in enumerate(x_bits):
            if bit:
                init_idx |= (1 << i)
        state = [Z0] * dim
        state[init_idx] = Z1

        for layer in self.layers:
            for gname, qs in layer:
                if len(qs) == 1:
                    q0 = qs[0]
                    u = GATE_1Q[gname]
                    bit0 = 1 << q0
                    new_state = list(state)
                    for s in range(dim):
                        if (s & bit0) == 0:
                            s1 = s | bit0
                            v0 = state[s]
                            v1 = state[s1]
                            new_state[s] = u[0][0] * v0 + u[0][1] * v1
                            new_state[s1] = u[1][0] * v0 + u[1][1] * v1
                    state = new_state
                else:
                    q0, q1 = qs
                    u = GATE_2Q[gname]
                    b0 = 1 << q0
                    b1 = 1 << q1
                    new_state = list(state)
                    for s in range(dim):
                        if (s & b0) == 0 and (s & b1) == 0:
                            s00 = s
                            s01 = s | b1
                            s10 = s | b0
                            s11 = s | b0 | b1
                            vec = [state[s00], state[s01], state[s10], state[s11]]
                            idxs = [s00, s01, s10, s11]
                            for r_i in range(4):
                                acc = Z0
                                for c_i in range(4):
                                    if u[r_i][c_i] != Z0 and vec[c_i] != Z0:
                                        acc = acc + u[r_i][c_i] * vec[c_i]
                                new_state[idxs[r_i]] = acc
                    state = new_state
        return state

    def marginal_prob(self, state: list, target_dict: dict) -> QSqrt2:
        """Exact marginal probability Pr[y_q = target_dict[q] for all q in target_dict]."""
        acc = QSqrt2(Fraction(0), Fraction(0))
        items = list(target_dict.items())
        for s, amp in enumerate(state):
            if amp == Z0:
                continue
            ok = True
            for q, val in items:
                if ((s >> q) & 1) != val:
                    ok = False
                    break
            if ok:
                acc = acc + amp.norm_sq()
        return acc

    def backward_light_cone(self, q: int) -> set:
        cone = {q}
        for layer in reversed(self.layers):
            new_cone = set(cone)
            for _, qs in layer:
                if any(u in cone for u in qs):
                    for u in qs:
                        new_cone.add(u)
            cone = new_cone
        return cone

    def dependency_graph(self) -> list:
        """Return sorted adjacency lists on 0..len(outputs)-1."""
        cones = [self.backward_light_cone(q) for q in self.outputs]
        n_out = len(self.outputs)
        adj = [[] for _ in range(n_out)]
        for i in range(n_out):
            for j in range(i + 1, n_out):
                if cones[i] & cones[j]:
                    adj[i].append(j)
                    adj[j].append(i)
        return adj


# =============================================================================
# 2. Check 1: Lemma 2.2 (Lagrange Inversion) & Theorem 1 (Liouville Decision)
# =============================================================================

def poly_eval_frac(coeffs: list, x: Fraction) -> Fraction:
    res = Fraction(0)
    xp = Fraction(1)
    for c in coeffs:
        res = res + c * xp
        xp = xp * x
    return res


def lagrange_approx(coeffs: list, r0: Fraction, K_trunc: int) -> Fraction:
    """Exact rational Lagrange inversion series for a root near r0 (Lemma 2.2)."""
    d = len(coeffs) - 1
    t = [Fraction(0)] * (d + 1)
    for i in range(d + 1):
        for s in range(i + 1):
            t[s] = t[s] + coeffs[i] * math.comb(i, s) * frac_pow(r0, i - s)
    f_r0 = t[0]
    fp_r0 = t[1]
    assert fp_r0 != 0
    b = [Fraction(0)] * (d + 1)
    for s in range(2, d + 1):
        b[s] = frac_div(t[s], fp_r0)
    z0 = frac_div(-f_r0, fp_r0)

    def gen_tuples(s_idx: int, rem: int):
        if s_idx == d - 1:
            if rem % s_idx == 0:
                yield (rem // s_idx,)
            return
        max_j = rem // s_idx
        for j in range(max_j + 1):
            for rest in gen_tuples(s_idx + 1, rem - s_idx * j):
                yield (j,) + rest

    y_sum = Fraction(0)
    for k in range(1, K_trunc + 1):
        ck = Fraction(0)
        if d == 1:
            ck = Fraction(1) if k == 1 else Fraction(0)
        else:
            for js in gen_tuples(1, k - 1):
                J = sum(js)
                multinom = math.factorial(k + J - 1) // math.factorial(k - 1)
                denom_j = 1
                for j in js:
                    denom_j = denom_j * math.factorial(j)
                assert multinom % denom_j == 0
                coeff = multinom // denom_j
                if J & 1:
                    coeff = -coeff
                prod_b = Fraction(1)
                for s_minus_1, j in enumerate(js):
                    prod_b = prod_b * frac_pow(b[s_minus_1 + 2], j)
                ck = ck + coeff * prod_b
            ck = ck * Fraction(1, k)
        y_sum = y_sum + ck * frac_pow(z0, k)
    return r0 + y_sum


def check_1_algebra_lagrange_liouville() -> None:
    for gname, mat in GATE_1Q.items():
        verify_unitarity(mat)
    for gname, mat in GATE_2Q.items():
        verify_unitarity(mat)

    # Test Lemma 2.2 on quadratic, cubic, and quartic algebraic numbers (including nearest-integer rounding)
    # 1. sqrt(2) - 1 > 0: x^2 + 2x - 1 = 0, and 1 - sqrt(2) < 0: x^2 - 2x - 1 = 0
    v1 = lagrange_approx([Fraction(-1), Fraction(2), Fraction(1)], Fraction(41, 100), 25)
    assert abs(poly_eval_frac([Fraction(-1), Fraction(2), Fraction(1)], v1)) < Fraction(1, int_pow(10, 40))
    # Verify exact Lemma 2.2 nearest-integer rounding a = floor((2^(B+1)*N_all + Q_all) / (2*Q_all))
    # for both positive (sqrt(2) - 1) and negative (1 - sqrt(2)) roots at B = 16
    B_round = 16
    scale_r = 1 << B_round
    for poly_c, r0_c, exact_root in [
        ([Fraction(-1), Fraction(2), Fraction(1)], Fraction(41, 100), QSqrt2(Fraction(-1), Fraction(1))),
        ([Fraction(-1), Fraction(-2), Fraction(1)], Fraction(-41, 100), QSqrt2(Fraction(1), Fraction(-1))),
    ]:
        v_trunc = lagrange_approx(poly_c, r0_c, B_round + 2)
        n_all = v_trunc.numerator
        q_all = v_trunc.denominator
        a_round = ((2 * scale_r) * n_all + q_all) // (2 * q_all)
        v_dyad = Fraction(a_round, scale_r)
        assert abs(v_dyad - v_trunc) <= Fraction(1, 2 * scale_r)
        diff_root = QSqrt2(v_dyad, Fraction(0)) - exact_root
        if sign_qsqrt2(diff_root.a, diff_root.b) < 0:
            diff_root = QSqrt2(-diff_root.a, -diff_root.b)
        assert diff_root.cmp_le(QSqrt2(Fraction(9, 16 * scale_r), Fraction(0)))
    # 2. Real root of x^3 + x - 1 = 0
    v2 = lagrange_approx([Fraction(-1), Fraction(1), Fraction(0), Fraction(1)], Fraction(68, 100), 25)
    assert abs(poly_eval_frac([Fraction(-1), Fraction(1), Fraction(0), Fraction(1)], v2)) < Fraction(1, int_pow(10, 40))
    # 3. Root of irreducible quartic x^4 - 4x^2 + 2 = 0 (sqrt(2 - sqrt(2)))
    v3 = lagrange_approx([Fraction(2), Fraction(0), Fraction(-4), Fraction(0), Fraction(1)], Fraction(765, 1000), 20)
    assert abs(poly_eval_frac([Fraction(2), Fraction(0), Fraction(-4), Fraction(0), Fraction(1)], v3)) < Fraction(1, int_pow(10, 45))

    # Test Theorem 1 Liouville separation + dyadic decision rule on Q(sqrt(2)) product Pi = (v_a)^n1 * (v_b)^n2
    # Take v_a = (2 + sqrt(2))/4 = cos^2(pi/8) (from H-T-H on |0>) and v_b = (2 - sqrt(2))/4 = sin^2(pi/8)
    # Note v_a * v_b = (4 - 2)/16 = 1/8 exactly!
    va = QSqrt2(Fraction(1, 2), Fraction(1, 4))
    vb = QSqrt2(Fraction(1, 2), Fraction(-1, 4))
    assert va * vb == QSqrt2(Fraction(1, 8), Fraction(0))
    # Exact circuit producing va = (2+sqrt(2))/4: H -> T -> H on |0>
    c_hth = QuantumCircuit(1, ((("H", (0,)),), (("T", (0,)),), (("H", (0,)),)), (0,))
    st_hth = c_hth.simulate_state((0,))
    p0_hth = c_hth.marginal_prob(st_hth, {0: 0})
    assert p0_hth == va, f"Expected {va}, got {p0_hth}"

    # Verify Liouville decision rule on BOTH equality Pi = (1-t)^D and strict inequality Pi < (1-t)^D
    # Compute sqrt(2) via Lagrange on x^2 - 2 = 0 near 141/100
    # Here r = 2, M = 4 (4*va = 2 + sqrt(2), 4*vb = 2 - sqrt(2), |sigma(4*v)| <= 4 = H0)
    M_scale = 4
    H0 = 4
    for n1, n2, D, t_frac in [
        (3, 3, 3, Fraction(1, 2)),         # Pi = (1/8)^3 = 1/512 < (1/2)^3 = 1/8 -> REJECT
        (1, 1, 3, Fraction(1, 2)),         # Pi = 1/8 == (1/2)^3 = 1/8 -> BOUNDARY ACCEPT!
        (2, 1, 3, Fraction(1, 2)),         # Pi = va/8 ~ 0.10669 < 1/8 -> REJECT
        (3, 0, 2, Fraction(1, 5)),         # va^3 ~ 0.62196 < (4/5)^2 = 0.64 -> REJECT
        (2, 0, 2, Fraction(1, 5)),         # va^2 ~ 0.72855 >= 0.64 -> ACCEPT
        (0, 0, 1, Fraction(1, 2)),         # S = 0 (O = empty): Pi = 1 >= (1/2)^1 -> ACCEPT
    ]:
        S = n1 + n2
        q_den = t_frac.denominator
        B0 = 2 * (D * (q_den + 1).bit_length() + S * (H0 + M_scale + 1).bit_length() + 1)
        B1 = B0 + (S + 1).bit_length() + 3
        sqrt2_approx = lagrange_approx([Fraction(-2), Fraction(0), Fraction(1)], Fraction(141, 100), B1 + 4)
        va_tilde = Fraction(1, 2) + Fraction(1, 4) * sqrt2_approx
        vb_tilde = Fraction(1, 2) - Fraction(1, 4) * sqrt2_approx
        # Nearest-integer rounding to 2^(-B1) (Lemma 2.2)
        scale = 1 << B1
        va_dyad = Fraction(((2 * scale) * va_tilde.numerator + va_tilde.denominator) // (2 * va_tilde.denominator), scale)
        vb_dyad = Fraction(((2 * scale) * vb_tilde.numerator + vb_tilde.denominator) // (2 * vb_tilde.denominator), scale)
        pi_tilde = frac_pow(va_dyad, n1) * frac_pow(vb_dyad, n2)
        rhs = frac_pow(Fraction(1) - t_frac, D)
        thresh = rhs - Fraction(1, 1 << (B0 + 2))
        algo_accept = (pi_tilde >= thresh)
        # Exact ground truth in Q(sqrt(2))
        pi_exact = va.pow_int(n1) * vb.pow_int(n2)
        truth_accept = pi_exact.cmp_ge(QSqrt2(rhs, Fraction(0)))
        assert algo_accept == truth_accept, f"Liouville decision mismatch for {(n1, n2, D, t_frac)}"
        # Also verify Liouville separation when pi_exact != rhs
        if pi_exact != QSqrt2(rhs, Fraction(0)):
            diff_q = pi_exact - QSqrt2(rhs, Fraction(0))
            if sign_qsqrt2(diff_q.a, diff_q.b) < 0:
                diff_q = QSqrt2(-diff_q.a, -diff_q.b)
            assert diff_q.cmp_gt(QSqrt2(Fraction(1, 1 << B0), Fraction(0)))
    print("[Check 1] Exact Q(sqrt(2),i) algebra, Lemma 2.2 Lagrange inversion, and Theorem 1 Liouville decision: PASS")


# =============================================================================
# 3. Check 2: Lemma 3.1 Coloring-Free Two-Sided Product Inequality & Tightness
# =============================================================================

def check_2_product_inequality() -> None:
    circuits = []
    # (a) Depth-2 Bell + CNOT chain on 4 qubits, all outputs
    circuits.append(("BellChain4", QuantumCircuit(
        4,
        ((("H", (0,)), ("H", (2,))), (("CNOT", (0, 1)), ("CNOT", (2, 3)))),
        (0, 1, 2, 3),
    ), (0, 0, 0, 0)))
    # (b) Depth-3 Clifford+T entangled circuit with traced-out ancillas (irrational probs in Q(sqrt(2))!)
    circuits.append(("CliffordT_NonClean5", QuantumCircuit(
        5,
        (
            (("H", (0,)), ("H", (1,)), ("RY5", (2,)), ("H", (3,)), ("RY3", (4,))),
            (("T", (0,)), ("CNOT", (1, 2)), ("CZ", (3, 4))),
            (("CNOT", (0, 1)), ("H", (2,)), ("CNOT", (3, 4))),
        ),
        (0, 1, 2, 4), # qubit 3 traced out!
    ), (0, 1, 0, 0, 1)))
    # (c) Depth-3 cycle dependency graph on 4 output qubits + 2 ancillas
    circuits.append(("CycleDep6", QuantumCircuit(
        6,
        (
            (("RY5", (0,)), ("RY5", (1,)), ("RY5", (2,)), ("RY5", (3,)), ("H", (4,)), ("H", (5,))),
            (("CNOT", (0, 1)), ("CNOT", (2, 3)), ("CNOT", (4, 5))),
            (("CZ", (1, 2)), ("CNOT", (3, 4)), ("CZ", (5, 0))),
        ),
        (0, 1, 2, 3),
    ), (0, 0, 0, 0, 0, 0)))
    # (d) Depth-2 circuit with a zero-probability output (X gate)
    circuits.append(("ZeroProb3", QuantumCircuit(
        3,
        ((("H", (0,)), ("X", (2,))), (("CNOT", (0, 1)),)),
        (0, 1, 2),
    ), (0, 0, 0)))
    # (e) Depth-2 exact acceptance = 1 (EQNC^0 example)
    circuits.append(("ExactAccept4", QuantumCircuit(
        4,
        ((("H", (0,)), ("H", (2,))), (("H", (0,)), ("H", (2,)), ("CNOT", (1, 3)))),
        (0, 1, 2, 3),
    ), (0, 0, 0, 0)))
    # (f) Tightness witness for UPPER BOUND P_all = Pi^(1/D):
    #     Bell pair (|00> + |11>)/sqrt(2) on 2 outputs (D = 2): P_0 = 1/2, P_1 = 1/2, Pi = 1/4, P_all = 1/2 = Pi^(1/2)!
    circuits.append(("TightUpper_Bell2", QuantumCircuit(
        2,
        ((("H", (0,)),), (("CNOT", (0, 1)),)),
        (0, 1),
    ), (0, 0)))
    # (g) Tightness witness for LOWER BOUND P_all = 1 - D*(1 - Pi^(1/D)):
    #     (|01> + |10>)/sqrt(2) with RY3: apply RY3 on q0, CNOT(0,1), X on q1 -> cos|01> + sin|10>?
    #     Even simpler: (|00> + |01> + |10>)/sqrt(3) or Bell state |01> + |10> has P(00)=0 = 1 - 2*(1 - 1/2)!
    circuits.append(("TightLower_AntiBell2", QuantumCircuit(
        2,
        ((("H", (0,)), ("X", (1,))), (("CNOT", (0, 1)),)),
        (0, 1),
    ), (0, 0)))

    tight_upper_seen = False
    tight_lower_seen = False
    for name, circ, x_bits in circuits:
        circ.validate()
        st = circ.simulate_state(x_bits)
        adj = circ.dependency_graph()
        delta = max((len(nb) for nb in adj), default=0)
        D_exact = delta + 1
        d = len(circ.layers)
        D_bound = int_pow(2, 2 * d)
        assert D_exact <= D_bound

        p_all = circ.marginal_prob(st, {q: 0 for q in circ.outputs})
        pi = QSqrt2(Fraction(1), Fraction(0))
        for q in circ.outputs:
            pq = circ.marginal_prob(st, {q: 0})
            pi = pi * pq

        for D in (D_exact, D_bound):
            # Upper bound: P_all^D <= Pi
            assert p_all.pow_int(D).cmp_le(pi), f"Upper bound failed on {name}, D={D}"
            # Lower bound: 1 - D*(1 - Pi^(1/D)) <= P_all  <=>  Pi^(1/D) <= 1 - (1 - P_all)/D
            one = QSqrt2(Fraction(1), Fraction(0))
            inv_D = QSqrt2(Fraction(1, D), Fraction(0))
            lhs_base = one - (one - p_all) * inv_D
            if lhs_base.cmp_ge(QSqrt2(Fraction(0), Fraction(0))):
                assert pi.cmp_le(lhs_base.pow_int(D)), f"Lower bound failed on {name}, D={D}"
            else:
                # 1 - D*(1 - Pi^(1/D)) <= 1 - D < P_all automatically when 1 - (1 - P_all)/D < 0
                assert p_all.cmp_ge(QSqrt2(Fraction(0), Fraction(0)))

        if name == "TightUpper_Bell2":
            assert D_exact == 2 and p_all.pow_int(2) == pi
            tight_upper_seen = True
        if name == "TightLower_AntiBell2":
            one = QSqrt2(Fraction(1), Fraction(0))
            inv_D = QSqrt2(Fraction(1, 2), Fraction(0))
            lhs_base = one - (one - p_all) * inv_D
            assert D_exact == 2 and lhs_base.pow_int(2) == pi
            tight_lower_seen = True

    assert tight_upper_seen and tight_lower_seen
    print(f"[Check 2] Lemma 3.1 coloring-free product inequality & tightness ({len(circuits)} circuits): PASS")


# =============================================================================
# 4. Check 3: Lemma 4.1 Connected Subgraph Counting Bound
# =============================================================================

def count_connected_containing(adj: list, u: int, s: int) -> int:
    n = len(adj)
    cnt = 0
    for comb in combinations(range(n), s):
        if u not in comb:
            continue
        cset = set(comb)
        seen = {u}
        stack = [u]
        while stack:
            v = stack.pop()
            for w in adj[v]:
                if w in cset and w not in seen:
                    seen.add(w)
                    stack.append(w)
        if len(seen) == s:
            cnt += 1
    return cnt


def check_3_connected_subgraph_bound() -> None:
    e_lo = Fraction(27182818, 10000000) # strictly < e
    for K in range(1, 9):
        for s in range(1, 11):
            # Exact Fuss-Catalan identity: C(K*s, s) / ((K-1)*s + 1) == C(K*s, s-1) / s
            lhs_num = math.comb(K * s, s)
            lhs_den = (K - 1) * s + 1
            assert lhs_num % lhs_den == 0
            fc = lhs_num // lhs_den
            rhs_num = math.comb(K * s, s - 1)
            assert rhs_num % s == 0
            assert fc == rhs_num // s
            assert Fraction(fc) <= frac_pow(e_lo * K, s - 1)

    # Check directly on concrete bounded-degree graphs
    sample_graphs = [
        [[1], [0, 2], [1, 3], [2, 4], [3]],                           # P5 (K=2)
        [[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]],                     # C5 (K=2)
        [[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]],                 # K4 (K=3)
        [[3, 4, 5], [3, 4, 5], [3, 4, 5], [0, 1, 2], [0, 1, 2], [0, 1, 2]], # K3,3 (K=3)
    ]
    for adj in sample_graphs:
        K = max(len(nb) for nb in adj)
        for u in range(len(adj)):
            for s in range(1, len(adj) + 1):
                ns = count_connected_containing(adj, u, s)
                fc = math.comb(K * s, s - 1) // s
                assert ns <= fc
    print("[Check 3] Lemma 4.1 connected subgraph Fuss-Catalan / (eK)^(s-1) bound: PASS")


# =============================================================================
# 5. Check 4: Lemma 4.2 (Penrose) & Lemma 5.2 (Chromatic + Kronecker Ursell)
# =============================================================================

def is_connected_graph(n: int, edges: list) -> bool:
    if n <= 1:
        return True
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == n


def psi_direct_fast(n: int, edges: list) -> int:
    """Exact connected-subgraph sum sum_{E' conn} (-1)^|E'|."""
    if n == 1:
        return 1
    m = len(edges)
    if m < n - 1:
        return 0
    total = 0
    for sz in range(n - 1, m + 1):
        sign = 1 if (sz & 1) == 0 else -1
        for sub in combinations(edges, sz):
            if is_connected_graph(n, sub):
                total += sign
    return total


def psi_penrose_with_tree_count(n: int, edges: list) -> tuple:
    """Exact Penrose formula (-1)^(n-1) * |{T spanning tree : F(T) = empty}| and |T(H)| (Lemma 4.2)."""
    if n == 1:
        return (1, 1)
    m = len(edges)
    if m < n - 1:
        return (0, 0)
    num_trees = 0
    count_zero_F = 0
    for tree_edges in combinations(edges, n - 1):
        if not is_connected_graph(n, tree_edges):
            continue
        num_trees += 1
        # BFS distances and parents from root 0 in tree T
        adj_t = [[] for _ in range(n)]
        for u, v in tree_edges:
            adj_t[u].append(v)
            adj_t[v].append(u)
        dist = [-1] * n
        parent = [-1] * n
        dist[0] = 0
        q = [0]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            for w in adj_t[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    parent[w] = u
                    q.append(w)
        tset = set(tree_edges)
        has_F_edge = False
        for e in edges:
            if e in tset:
                continue
            u, v = e
            du, dv = dist[u], dist[v]
            if du == dv:
                has_F_edge = True
                break
            if du == dv - 1 and u > parent[v]:
                has_F_edge = True
                break
            if dv == du - 1 and v > parent[u]:
                has_F_edge = True
                break
        if not has_F_edge:
            count_zero_F += 1
    psi_val = count_zero_F if ((n - 1) & 1) == 0 else -count_zero_F
    return (psi_val, num_trees)


def chromatic_kronecker(n: int, edges: list, k: int) -> int:
    adj_mask = [0] * n
    for u, v in edges:
        adj_mask[u] |= (1 << v)
        adj_mask[v] |= (1 << u)
    # Precompute which subsets of [n] are independent sets
    indep = [False] * (1 << n)
    indep[0] = True
    for mask in range(1, 1 << n):
        lsb = mask & -mask
        v = lsb.bit_length() - 1
        rest = mask ^ lsb
        if indep[rest] and (adj_mask[v] & rest) == 0:
            indep[mask] = True
    B = n * n + 1
    mask_B = (1 << B) - 1
    total = 0
    for A_mask in range(1 << n):
        a_sz = A_mask.bit_count()
        c_s = [0] * (n + 1)
        sub = A_mask
        while True:
            if indep[sub]:
                c_s[sub.bit_count()] += 1
            if sub == 0:
                break
            sub = (sub - 1) & A_mask
        val = 0
        for s in range(n + 1):
            val += c_s[s] << (s * B)
        val_k = int_pow(val, k)
        coeff_r = (val_k >> (n * B)) & mask_B
        if ((n - a_sz) & 1) == 0:
            total += coeff_r
        else:
            total -= coeff_r
    return total


def psi_via_chromatic_kronecker(n: int, edges: list) -> int:
    rfact = math.factorial(n)
    num = 0
    for k in range(1, n + 1):
        pk = chromatic_kronecker(n, edges, k)
        term = (rfact // k) * math.comb(n, k) * pk
        if ((k - 1) & 1) == 0:
            num += term
        else:
            num -= term
    assert num % rfact == 0
    return num // rfact


def check_4_penrose_and_chromatic_kronecker() -> None:
    total_graphs = 0
    for n in range(1, 6):
        all_e = list(combinations(range(n), 2))
        m = len(all_e)
        fact_prev = math.factorial(n - 1)
        for gmask in range(1 << m):
            edges = [all_e[i] for i in range(m) if (gmask >> i) & 1]
            d1 = psi_direct_fast(n, edges)
            d2, num_trees = psi_penrose_with_tree_count(n, edges)
            d3 = psi_via_chromatic_kronecker(n, edges)
            assert d1 == d2 == d3, f"Mismatch n={n}, edges={edges}: {d1}, {d2}, {d3}"
            signed = d1 if ((n - 1) & 1) == 0 else -d1
            assert 0 <= signed <= min(num_trees, fact_prev)
            total_graphs += 1
    assert total_graphs == 1 + 2 + 8 + 64 + 1024
    print(f"[Check 4] Lemma 4.2 Penrose (|psi| <= min(|T(H)|,(r-1)!)) & Lemma 5.2 chromatic-Kronecker across ALL {total_graphs} labeled graphs (n=1..5): PASS")


# =============================================================================
# 6. Check 5: Lemma 5.1 Canonical Bijections (Nested-DFS Clusters & Forests A)
# =============================================================================

def all_connected_subsets(adj: list, max_size: int) -> list:
    n = len(adj)
    res = []
    for sz in range(1, max_size + 1):
        for comb in combinations(range(n), sz):
            s = set(comb)
            seen = {comb[0]}
            stack = [comb[0]]
            while stack:
                u = stack.pop()
                for w in adj[u]:
                    if w in s and w not in seen:
                        seen.add(w)
                        stack.append(w)
            if len(seen) == sz:
                res.append(comb)
    return res


def polymers_incompatible(g1: tuple, g2: tuple, adj_sets: list) -> bool:
    s2 = set(g2)
    for u in g1:
        if u in s2:
            return True
        for w in adj_sets[u]:
            if w in s2:
                return True
    return False


def brute_clusters(adj: list, M: int) -> set:
    adj_sets = [set(nb) for nb in adj]
    polys = all_connected_subsets(adj, M)
    results = set()

    def dfs(curr_list: list, curr_size: int, start_idx: int) -> None:
        if curr_list:
            r = len(curr_list)
            seen = {0}
            st = [0]
            while st:
                i = st.pop()
                for j in range(r):
                    if j not in seen and polymers_incompatible(curr_list[i], curr_list[j], adj_sets):
                        seen.add(j)
                        st.append(j)
            if len(seen) == r:
                results.add(tuple(sorted(curr_list)))
        for idx in range(start_idx, len(polys)):
            p = polys[idx]
            if curr_size + len(p) <= M:
                curr_list.append(p)
                dfs(curr_list, curr_size + len(p), idx)
                curr_list.pop()

    dfs([], 0, 0)
    return results


def bracket_scan_state(code: tuple, pos: int) -> tuple:
    """Recover (cur_poly, in_spawn_phase, p_prev, j_prev, a_cur) at step pos via O(log M)-bit bracket scans (Lemma 5.1(2))."""
    # 1. Active polymer cur_poly (0-indexed): scan backward for unmatched SPAWN
    depth = 0
    t_poly = -1
    for s in range(pos - 1, -1, -1):
        op = code[s][0]
        if op == "END" or op == "BACK":
            depth += 1
        else:
            if depth > 0:
                depth -= 1
            elif op == "SPAWN":
                t_poly = s
                break
    cur_poly = 0
    for s in range(t_poly + 1):
        if code[s][0] == "SPAWN":
            cur_poly += 1

    # 2. Opening position t_open of current vertex frame: scan backward for first unmatched IN/SPAWN
    depth = 0
    t_open = -1
    for s in range(pos - 1, -1, -1):
        op = code[s][0]
        if op == "END" or op == "BACK":
            depth += 1
        else:
            if depth == 0:
                t_open = s
                break
            depth -= 1

    # 3. Forward scan from t_open + 1 to pos - 1 for direct children (at relative depth 0)
    depth = 0
    in_spawn = True
    p_prev = -1
    j_prev = 0
    for s in range(t_open + 1, pos):
        op = code[s][0]
        if depth == 0:
            if op == "SPAWN":
                p_prev = code[s][1]
                depth = 1
            elif op == "IN":
                in_spawn = False
                j_prev = code[s][1]
                depth = 1
            else:
                raise AssertionError("Unmatched closing symbol in balanced prefix")
        else:
            if op == "SPAWN" or op == "IN":
                depth += 1
            else:
                depth -= 1

    # 4. Number of polymers created so far (1-based count = len(poly_verts))
    a_cur = 1
    for s in range(pos):
        if code[s][0] == "SPAWN":
            a_cur += 1
    return (cur_poly, in_spawn, p_prev, j_prev, a_cur)


def decode_and_verify_canonical_cluster(adj: list, v0: int, code: tuple, M: int):
    poly_verts = [[v0]]
    cur_u = v0
    cur_poly = 0
    walk_stack = []
    total_verts = 1
    in_spawn_phase = [True]
    last_spawn_port = [-1]
    last_in_port = [0]
    spawn_checks = []
    in_checks = []

    for pos, sym in enumerate(code):
        assert bracket_scan_state(code, pos) == (
            cur_poly, in_spawn_phase[-1], last_spawn_port[-1], last_in_port[-1], len(poly_verts)
        )
        op = sym[0]
        if op == "SPAWN":
            p = sym[1]
            if not in_spawn_phase[-1] or p < last_spawn_port[-1] or p > len(adj[cur_u]):
                return None
            target = cur_u if p == 0 else adj[cur_u][p - 1]
            if target < v0:
                return None
            total_verts += 1
            if total_verts > M:
                return None
            new_poly = len(poly_verts)
            p_lo = 0 if last_spawn_port[-1] == -1 else last_spawn_port[-1]
            spawn_checks.append((cur_u, p_lo, p, new_poly, new_poly - 1))
            last_spawn_port[-1] = p
            rev_p = 0 if p == 0 else (adj[target].index(cur_u) + 1)
            walk_stack.append(("SPAWN", rev_p, cur_poly))
            poly_verts.append([target])
            cur_u = target
            cur_poly = new_poly
            in_spawn_phase.append(True)
            last_spawn_port.append(-1)
            last_in_port.append(0)
        elif op == "END":
            if not walk_stack or walk_stack[-1][0] != "SPAWN":
                return None
            if in_spawn_phase[-1]:
                p_lo = 0 if last_spawn_port[-1] == -1 else last_spawn_port[-1]
                spawn_checks.append((cur_u, p_lo, len(adj[cur_u]) + 1, None, len(poly_verts) - 1))
            in_checks.append((cur_u, cur_poly, last_in_port[-1] + 1, len(adj[cur_u]) + 1, set(poly_verts[cur_poly])))
            _, rev_p, parent_poly = walk_stack.pop()
            in_spawn_phase.pop()
            last_spawn_port.pop()
            last_in_port.pop()
            cur_u = cur_u if rev_p == 0 else adj[cur_u][rev_p - 1]
            cur_poly = parent_poly
        elif op == "IN":
            j = sym[1]
            if j < 1 or j > len(adj[cur_u]):
                return None
            if in_spawn_phase[-1]:
                p_lo = 0 if last_spawn_port[-1] == -1 else last_spawn_port[-1]
                spawn_checks.append((cur_u, p_lo, len(adj[cur_u]) + 1, None, len(poly_verts) - 1))
                in_spawn_phase[-1] = False
            if j <= last_in_port[-1]:
                return None
            target = adj[cur_u][j - 1]
            if target < v0 or target in poly_verts[cur_poly]:
                return None
            total_verts += 1
            if total_verts > M:
                return None
            in_checks.append((cur_u, cur_poly, last_in_port[-1] + 1, j, set(poly_verts[cur_poly])))
            last_in_port[-1] = j
            rev_j = adj[target].index(cur_u) + 1
            walk_stack.append(("IN", rev_j, cur_poly))
            poly_verts[cur_poly].append(target)
            cur_u = target
            in_spawn_phase.append(True)
            last_spawn_port.append(-1)
            last_in_port.append(0)
        elif op == "BACK":
            if not walk_stack or walk_stack[-1][0] != "IN":
                return None
            if in_spawn_phase[-1]:
                p_lo = 0 if last_spawn_port[-1] == -1 else last_spawn_port[-1]
                spawn_checks.append((cur_u, p_lo, len(adj[cur_u]) + 1, None, len(poly_verts) - 1))
            in_checks.append((cur_u, cur_poly, last_in_port[-1] + 1, len(adj[cur_u]) + 1, set(poly_verts[cur_poly])))
            _, rev_j, parent_poly = walk_stack.pop()
            in_spawn_phase.pop()
            last_spawn_port.pop()
            last_in_port.pop()
            cur_u = adj[cur_u][rev_j - 1]
            cur_poly = parent_poly
        else:
            return None

    if walk_stack:
        return None
    assert bracket_scan_state(code, len(code)) == (
        cur_poly, in_spawn_phase[-1], last_spawn_port[-1], last_in_port[-1], len(poly_verts)
    )
    if in_spawn_phase[-1]:
        p_lo = 0 if last_spawn_port[-1] == -1 else last_spawn_port[-1]
        spawn_checks.append((cur_u, p_lo, len(adj[cur_u]) + 1, None, len(poly_verts) - 1))
    in_checks.append((cur_u, cur_poly, last_in_port[-1] + 1, len(adj[cur_u]) + 1, set(poly_verts[cur_poly])))

    polys_sorted = [tuple(sorted(vs)) for vs in poly_verts]
    r = len(polys_sorted)

    for b in range(1, r):
        if v0 in polys_sorted[b] and polys_sorted[b] < polys_sorted[0]:
            return None
    for u, pid, j_lo, j_hi, visited_before in in_checks:
        pset = set(polys_sorted[pid])
        for j in range(j_lo, j_hi):
            nb = adj[u][j - 1]
            if nb in pset and nb not in visited_before:
                return None
    for u, p_lo, p_hi, spawned_pid, max_poly_before in spawn_checks:
        for p in range(p_lo, p_hi):
            target = u if p == 0 else adj[u][p - 1]
            for b in range(max_poly_before + 1, r):
                if target in polys_sorted[b]:
                    return None
        if spawned_pid is not None:
            target = u if p_hi == 0 else adj[u][p_hi - 1]
            for b in range(spawned_pid + 1, r):
                if target in polys_sorted[b] and polys_sorted[b] < polys_sorted[spawned_pid]:
                    return None

    return tuple(sorted(polys_sorted))


def enumerate_canonical_clusters(adj: list, M: int) -> Counter:
    n = len(adj)
    found = Counter()
    for v0 in range(n):
        def rec(code, cur_u, cur_poly, walk_stack, poly_verts, total_verts, in_spawn_phase, last_spawn_port, last_in_port):
            if not walk_stack:
                dec = decode_and_verify_canonical_cluster(adj, v0, tuple(code), M)
                if dec is not None:
                    found[dec] += 1
            if in_spawn_phase[-1] and total_verts < M:
                start_p = max(0, last_spawn_port[-1])
                for p in range(start_p, len(adj[cur_u]) + 1):
                    target = cur_u if p == 0 else adj[cur_u][p - 1]
                    if target < v0:
                        continue
                    rev_p = 0 if p == 0 else (adj[target].index(cur_u) + 1)
                    old_lsp = last_spawn_port[-1]
                    last_spawn_port[-1] = p
                    new_poly = len(poly_verts)
                    code.append(("SPAWN", p))
                    walk_stack.append(("SPAWN", rev_p, cur_poly))
                    poly_verts.append([target])
                    in_spawn_phase.append(True)
                    last_spawn_port.append(-1)
                    last_in_port.append(0)
                    rec(code, target, new_poly, walk_stack, poly_verts, total_verts + 1, in_spawn_phase, last_spawn_port, last_in_port)
                    last_in_port.pop()
                    last_spawn_port.pop()
                    in_spawn_phase.pop()
                    poly_verts.pop()
                    walk_stack.pop()
                    code.pop()
                    last_spawn_port[-1] = old_lsp
            if total_verts < M:
                for j in range(last_in_port[-1] + 1, len(adj[cur_u]) + 1):
                    target = adj[cur_u][j - 1]
                    if target < v0 or target in poly_verts[cur_poly]:
                        continue
                    rev_j = adj[target].index(cur_u) + 1
                    old_isp = in_spawn_phase[-1]
                    old_lip = last_in_port[-1]
                    in_spawn_phase[-1] = False
                    last_in_port[-1] = j
                    code.append(("IN", j))
                    walk_stack.append(("IN", rev_j, cur_poly))
                    poly_verts[cur_poly].append(target)
                    in_spawn_phase.append(True)
                    last_spawn_port.append(-1)
                    last_in_port.append(0)
                    rec(code, target, cur_poly, walk_stack, poly_verts, total_verts + 1, in_spawn_phase, last_spawn_port, last_in_port)
                    last_in_port.pop()
                    last_spawn_port.pop()
                    in_spawn_phase.pop()
                    poly_verts[cur_poly].pop()
                    walk_stack.pop()
                    code.pop()
                    last_in_port[-1] = old_lip
                    in_spawn_phase[-1] = old_isp
            if walk_stack:
                top_op, rev_p, parent_poly = walk_stack.pop()
                saved_isp = in_spawn_phase.pop()
                saved_lsp = last_spawn_port.pop()
                saved_lip = last_in_port.pop()
                next_u = cur_u if rev_p == 0 else adj[cur_u][rev_p - 1]
                code.append(("END",) if top_op == "SPAWN" else ("BACK",))
                rec(code, next_u, parent_poly, walk_stack, poly_verts, total_verts, in_spawn_phase, last_spawn_port, last_in_port)
                code.pop()
                last_in_port.append(saved_lip)
                last_spawn_port.append(saved_lsp)
                in_spawn_phase.append(saved_isp)
                walk_stack.append((top_op, rev_p, parent_poly))

        rec([], v0, 0, [], [[v0]], 1, [True], [-1], [0])
    return found


def brute_attachments(adj: list, bad_list: list, ell: int) -> set:
    n = len(adj)
    bad_set = set(bad_list)
    good_list = [v for v in range(n) if v not in bad_set]
    res = {()}
    for s in range(1, min(ell, len(good_list)) + 1):
        for comb in combinations(good_list, s):
            tset = set(comb)
            # Check every connected component of G[tset] has an edge to bad_set
            unseen = set(tset)
            ok = True
            while unseen:
                start = next(iter(unseen))
                comp = {start}
                st = [start]
                unseen.remove(start)
                touches_bad = False
                while st:
                    u = st.pop()
                    for w in adj[u]:
                        if w in bad_set:
                            touches_bad = True
                        elif w in unseen:
                            unseen.remove(w)
                            comp.add(w)
                            st.append(w)
                if not touches_bad:
                    ok = False
                    break
            if ok:
                res.add(comb)
    return res


def enumerate_canonical_forest_attachments(adj: list, bad_list: list, ell: int) -> Counter:
    """Port-stack canonical DFS forest enumerator for A (Lemma 5.1(3))."""
    bad_set = set(bad_list)
    found = Counter()
    if not bad_list:
        found[()] = 1
        return found

    def verify_forest_code(code: tuple):
        cur_root_idx = 0
        cur_u = bad_list[0]
        port_stack = [] # (rev_port, fwd_port)
        visited_T = []
        visited_set = set()
        last_port = [0]
        checks = []

        for sym in code:
            if sym == 0:
                checks.append((cur_u, last_port[-1] + 1, len(adj[cur_u]) + 1, set(visited_set)))
                if port_stack:
                    rev_j, _ = port_stack.pop()
                    last_port.pop()
                    cur_u = adj[cur_u][rev_j - 1]
                else:
                    cur_root_idx += 1
                    if cur_root_idx < len(bad_list):
                        cur_u = bad_list[cur_root_idx]
                        last_port = [0]
                    else:
                        cur_u = -1
            else:
                if cur_u == -1 or sym < 1 or sym > len(adj[cur_u]) or sym <= last_port[-1]:
                    return None
                nb = adj[cur_u][sym - 1]
                if nb in bad_set or nb in visited_set:
                    return None
                if len(visited_T) >= ell:
                    return None
                checks.append((cur_u, last_port[-1] + 1, sym, set(visited_set)))
                last_port[-1] = sym
                rev_j = adj[nb].index(cur_u) + 1
                port_stack.append((rev_j, sym))
                visited_T.append(nb)
                visited_set.add(nb)
                cur_u = nb
                last_port.append(0)
        if cur_root_idx != len(bad_list) or port_stack:
            return None
        for u, j_lo, j_hi, vis_before in checks:
            for j in range(j_lo, j_hi):
                nb = adj[u][j - 1]
                if nb in visited_set and nb not in vis_before:
                    return None
        return tuple(sorted(visited_T))

    def rec(code, root_idx, cur_u, port_stack, vis_set, last_port):
        if root_idx == len(bad_list):
            dec = verify_forest_code(tuple(code))
            if dec is not None:
                found[dec] += 1
            return
        # Push forward port j
        if len(vis_set) < ell:
            for j in range(last_port[-1] + 1, len(adj[cur_u]) + 1):
                nb = adj[cur_u][j - 1]
                if nb in bad_set or nb in vis_set:
                    continue
                old_lp = last_port[-1]
                last_port[-1] = j
                rev_j = adj[nb].index(cur_u) + 1
                code.append(j)
                port_stack.append((rev_j, j))
                vis_set.add(nb)
                last_port.append(0)
                rec(code, root_idx, nb, port_stack, vis_set, last_port)
                last_port.pop()
                vis_set.remove(nb)
                port_stack.pop()
                code.pop()
                last_port[-1] = old_lp
        # Pop (symbol 0)
        code.append(0)
        if port_stack:
            rev_j, fwd_j = port_stack.pop()
            saved_lp = last_port.pop()
            rec(code, root_idx, adj[cur_u][rev_j - 1], port_stack, vis_set, last_port)
            last_port.append(saved_lp)
            port_stack.append((rev_j, fwd_j))
        else:
            next_idx = root_idx + 1
            next_u = bad_list[next_idx] if next_idx < len(bad_list) else -1
            rec(code, next_idx, next_u, port_stack, vis_set, [0])
        code.pop()

    rec([], 0, bad_list[0], [], set(), [0])
    return found


def check_5_canonical_bijections() -> None:
    graphs = {
        "P4": [[1], [0, 2], [1, 3], [2]],
        "C4": [[1, 3], [0, 2], [1, 3], [0, 2]],
        "K3_plus_tail": [[1, 2], [0, 2], [0, 1, 3], [2]],
        "K4": [[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]],
    }
    total_checked = 0
    for name, adj in graphs.items():
        for M in range(1, 5):
            expected = brute_clusters(adj, M)
            found = enumerate_canonical_clusters(adj, M)
            assert set(found.keys()) == expected, f"Cluster bijection fail on {name} M={M}"
            assert all(cnt == 1 for cnt in found.values())
            total_checked += len(expected)

    # Forest attachment bijection (disconnected bad sets!)
    forest_tests = [
        ([[1], [0, 2], [1, 3], [2, 4], [3]], [0, 4], 3),
        ([[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]], [0, 2], 3),
        ([[1, 2], [0, 2], [0, 1, 3], [2]], [0, 3], 2),
    ]
    forest_checked = 0
    for adj, bad_list, ell in forest_tests:
        exp_a = brute_attachments(adj, bad_list, ell)
        fnd_a = enumerate_canonical_forest_attachments(adj, bad_list, ell)
        assert set(fnd_a.keys()) == exp_a
        assert all(cnt == 1 for cnt in fnd_a.values())
        forest_checked += len(exp_a)

    print(f"[Check 5] Lemma 5.1 canonical nested-DFS cluster ({total_checked} clusters) & forest ({forest_checked} sets) bijections: PASS")


# =============================================================================
# 7. Check 6: Lemmas 4.3-4.4 & Theorems 2-3 End-to-End on Entangled Circuits
# =============================================================================

def exact_ln_bracket(p: Fraction, terms: int = 30) -> tuple:
    """Exact rational lower/upper bracket for ln(p) when p in (1/2, 1]: ln(1 - u) = -sum_{k>=1} u^k/k."""
    assert Fraction(1, 2) < p <= Fraction(1)
    u = Fraction(1) - p
    if u == 0:
        return (Fraction(0), Fraction(0))
    s = Fraction(0)
    uk = u
    for k in range(1, terms + 1):
        s = s - uk * Fraction(1, k)
        uk = uk * u
    # Tail magnitude <= u^(terms+1) / ((terms+1)*(1-u))
    tail = frac_div(uk, Fraction(terms + 1) * p)
    return (s - tail, s)


def exact_exp_rational(x: Fraction, terms: int = 24) -> Fraction:
    """Exact rational Taylor approximation of exp(x) for x in [-2, 0]."""
    assert Fraction(-2) <= x <= Fraction(0)
    res = Fraction(0)
    xk = Fraction(1)
    fact = 1
    for k in range(terms + 1):
        res = res + xk * Fraction(1, fact)
        xk = xk * x
        fact = fact * (k + 1)
    return res


def check_6_cluster_expansion_and_end_to_end() -> None:
    # Part A: Verify Kotecky-Preiss inequality (4.3) and C(K) < 11*(21*K)^K for K=1..12
    e_hi = Fraction(27182819, 10000000) # strictly > e
    e2_hi = e_hi * e_hi
    e3_hi = e2_hi * e_hi
    for K in range(1, 13):
        tau = frac_pow(Fraction(1, 64 * (K + 1) * (K + 1)), K + 1)
        q = frac_div(e3_hi * K, Fraction(64 * (K + 1) * (K + 1)))
        assert q < Fraction(1, 12)
        kp_lhs_bound = Fraction(K + 1) * frac_div(e2_hi, Fraction(64 * (K + 1) * (K + 1))) * frac_inv(Fraction(1) - q)
        assert kp_lhs_bound < Fraction(1), f"KP failed at K={K}"
        # Vertex-pinned C(K) bound: sum_{s=1}^{K+1} (eK)^{s-1} e^{2s} + tail
        head = Fraction(0)
        for s in range(1, K + 2):
            head = head + frac_pow(e_hi * K, s - 1) * frac_pow(e2_hi, s)
        tail_first = e2_hi * frac_pow(e3_hi * K, K) * q
        tail = frac_div(tail_first, Fraction(1) - q)
        c_bound = head + tail
        claimed = Fraction(11) * int_pow(21 * K, K)
        assert c_bound < claimed, f"C(K) bound failed at K={K}"

    # Part B: Build a genuine entangled depth-3 quantum circuit on 6 qubits (5 outputs, 1 traced-out ancilla)
    # with BOTH bad qubits (q0, q1 via RY3/CNOT -> P(1) > tau) AND good qubits (q2, q3, q4 via RY_TINY/CNOT -> P(1) <= tau)
    # entangled with each other AND with the bad qubits!
    # Output qubits: (0, 1, 2, 3, 4); qubit 5 is a non-output entangled ancilla!
    circ = QuantumCircuit(
        6,
        (
            (("RY3", (0,)), ("RY_TINY", (1,)), ("RY_TINY", (2,)), ("RY_TINY", (3,)), ("RY_TINY", (4,)), ("RY_TINY", (5,))),
            (("CNOT", (0, 1)), ("CNOT", (2, 3)), ("CNOT", (4, 5))),
            (("CZ", (1, 2)), ("CNOT", (3, 4))),
        ),
        (0, 1, 2, 3, 4),
    )
    circ.validate()
    st = circ.simulate_state((0, 0, 0, 0, 0, 0))
    adj = circ.dependency_graph()
    K = max(len(nb) for nb in adj)
    assert K >= 2
    tau = frac_pow(Fraction(1, 64 * (K + 1) * (K + 1)), K + 1)
    # Note: all gates in circ are rational (RY3, RY50000, CNOT, CZ), so every probability is exact Fraction!
    def exact_prob(tdict: dict) -> Fraction:
        res = circ.marginal_prob(st, tdict)
        assert res.b == 0
        return res.a

    p_exact_all = exact_prob({q: 0 for q in circ.outputs})
    # Note: RY3 gives P(1) = 9/25 = 0.36 -> P(0) = 16/25 = 0.64, which is STRICTLY INSIDE (0.2, 0.7),
    # completely OUTSIDE FGHZ03's depth-3 gap (1/2, 1 - 2^-7 = 127/128)!
    assert Fraction(1, 5) < p_exact_all < Fraction(7, 10)

    p1 = [exact_prob({q: 1}) for q in circ.outputs]
    bad = [i for i in range(len(circ.outputs)) if p1[i] > tau]
    good = [i for i in range(len(circ.outputs)) if p1[i] <= tau]
    assert len(bad) > 0 and len(good) > 0, f"Expected both bad and good: p1={p1}, tau={tau}"

    # 1. Verify exact inclusion-exclusion identity (4.5) with ZERO error!
    adj_sets = [set(nb) for nb in adj]
    all_A = brute_attachments(adj, bad, len(good))
    ie_sum = Fraction(0)
    for T0 in all_A:
        t0_set = set(T0)
        closed_nb = set(bad) | t0_set
        for u in list(closed_nb):
            closed_nb |= adj_sets[u]
        T0_prime = [i for i in range(len(circ.outputs)) if i not in closed_nb]
        tdict_bt = {circ.outputs[i]: 0 for i in bad}
        for i in T0:
            tdict_bt[circ.outputs[i]] = 1
        p_bt = exact_prob(tdict_bt)
        p_tp = exact_prob({circ.outputs[i]: 0 for i in T0_prime}) if T0_prime else Fraction(1)
        term = p_bt * p_tp
        if (len(T0) & 1) == 1:
            ie_sum = ie_sum - term
        else:
            ie_sum = ie_sum + term
    assert ie_sum == p_exact_all, f"IE identity mismatch: {ie_sum} != {p_exact_all}"

    # 2. Verify exact polymer partition identity P(0_G) = Z(G) AND vertex-pinned cluster expansion convergence!
    # Build induced graph on good vertices (relabeled 0..len(good)-1)
    g_map = {orig: idx for idx, orig in enumerate(good)}
    g_adj = [[g_map[w] for w in adj[orig] if w in g_map] for orig in good]
    for nb in g_adj:
        nb.sort()
    g_adj_sets = [set(nb) for nb in g_adj]
    p_good_exact = exact_prob({circ.outputs[i]: 0 for i in good})

    # Exact polymer model Z(G)
    all_polys = all_connected_subsets(g_adj, len(good))
    poly_w = {}
    for g in all_polys:
        p1_g = exact_prob({circ.outputs[good[u]]: 1 for u in g})
        poly_w[g] = -p1_g if (len(g) & 1) == 1 else p1_g
    z_sum = Fraction(1)
    for r_sz in range(1, len(all_polys) + 1):
        for comb in combinations(all_polys, r_sz):
            compat = True
            for i in range(r_sz):
                for j in range(i + 1, r_sz):
                    if polymers_incompatible(comb[i], comb[j], g_adj_sets):
                        compat = False
                        break
                if not compat:
                    break
            if compat:
                prod_w = Fraction(1)
                for g in comb:
                    prod_w = prod_w * poly_w[g]
                z_sum = z_sum + prod_w
    assert z_sum == p_good_exact, f"Polymer partition mismatch: {z_sum} != {p_good_exact}"

    # Truncated cluster expansion L_M(G) using our canonical nested-DFS enumerator & chromatic-Kronecker psi(H)!
    ln_lo, ln_hi = exact_ln_bracket(p_good_exact, terms=12)
    sum_p1_good = sum(p1[i] for i in good)
    e_lo = Fraction(27182818, 10000000)
    prev_err = None
    for M in (1, 2, 3):
        clusters = enumerate_canonical_clusters(g_adj, M)
        L_M = Fraction(0)
        for ms in clusters:
            r = len(ms)
            # Build incompatibility graph H on 0..r-1
            h_edges = []
            for i in range(r):
                for j in range(i + 1, r):
                    if polymers_incompatible(ms[i], ms[j], g_adj_sets):
                        h_edges.append((i, j))
            psi_val = psi_via_chromatic_kronecker(r, h_edges)
            mults = Counter(ms)
            denom = 1
            for m_cnt in mults.values():
                denom = denom * math.factorial(m_cnt)
            prod_w = Fraction(1)
            for g in ms:
                prod_w = prod_w * poly_w[g]
            L_M = L_M + Fraction(psi_val, denom) * prod_w
        # Upper bound on |ln P(0_G) - L_M| using bracket [ln_lo, ln_hi]
        err_hi = max(abs(ln_lo - L_M), abs(ln_hi - L_M))
        vp_bound = Fraction(11) * int_pow(21 * K, K) * sum_p1_good * frac_inv(frac_pow(e_lo, M + 1))
        assert err_hi <= vp_bound, f"Vertex-pinned bound failed at M={M}: {err_hi} > {vp_bound}"
        if prev_err is not None:
            assert err_hi <= prev_err
        prev_err = err_hi

    # 3. End-to-end execution of Algorithm 2 (with truncated |T0| <= 2 and cluster order M = 2)
    #    estimating p_exact_all (~ 0.64) to additive error < 10^-6!
    est = Fraction(0)
    fnd_A = enumerate_canonical_forest_attachments(adj, bad, ell=2)
    for T0 in fnd_A:
        t0_set = set(T0)
        closed_nb = set(bad) | t0_set
        for u in list(closed_nb):
            closed_nb |= adj_sets[u]
        T0_prime = [i for i in range(len(circ.outputs)) if i not in closed_nb]
        tdict_bt = {circ.outputs[i]: 0 for i in bad}
        for i in T0:
            tdict_bt[circ.outputs[i]] = 1
        p_bt = exact_prob(tdict_bt)
        if not T0_prime:
            p_tp_est = Fraction(1)
        else:
            tp_map = {orig: idx for idx, orig in enumerate(T0_prime)}
            tp_adj = [[tp_map[w] for w in adj[orig] if w in tp_map] for orig in T0_prime]
            for nb in tp_adj:
                nb.sort()
            tp_adj_sets = [set(nb) for nb in tp_adj]
            tp_clusters = enumerate_canonical_clusters(tp_adj, 2)
            L_tp = Fraction(0)
            for ms in tp_clusters:
                r = len(ms)
                h_edges = []
                for i in range(r):
                    for j in range(i + 1, r):
                        if polymers_incompatible(ms[i], ms[j], tp_adj_sets):
                            h_edges.append((i, j))
                psi_val = psi_via_chromatic_kronecker(r, h_edges)
                mults = Counter(ms)
                denom = 1
                for m_cnt in mults.values():
                    denom = denom * math.factorial(m_cnt)
                prod_w = Fraction(1)
                for g in ms:
                    p1_g = exact_prob({circ.outputs[T0_prime[u]]: 1 for u in g})
                    w_g = -p1_g if (len(g) & 1) == 1 else p1_g
                    prod_w = prod_w * w_g
                L_tp = L_tp + Fraction(psi_val, denom) * prod_w
            L_clamped = L_tp if L_tp <= 0 else Fraction(0)
            p_tp_est = exact_exp_rational(L_clamped, terms=12)
        term = p_bt * p_tp_est
        est = est - term if (len(T0) & 1) == 1 else est + term
    if est < 0:
        est = Fraction(0)
    if est > 1:
        est = Fraction(1)
    assert abs(est - p_exact_all) < Fraction(1, 1000000), f"End-to-end error too large: {abs(est - p_exact_all)}"
    print("[Check 6] Lemmas 4.3-4.4 & Theorems 2-3 (KP bounds, exact IE, polymer Z(G), vertex-pinned L_M, end-to-end estimator): PASS")


# =============================================================================
# 8. Check 7: Theorem 4 (Amplification & Padding Injectivity) & Proposition 5
# =============================================================================

def check_7_depth_barrier_and_uniformity() -> None:
    # 1. Verify Hoeffding amplification bound e^(-R/18) < 2^(-(2*D_amp + 1)) for R = 60*(c1+1)*log2(m)
    #    Equivalently: 2^(2*(c1+1)*log2(m) + 1) < e^(R/18)
    e_lo = Fraction(27182818, 10000000)
    # Note e^(60/18) = e^(10/3) > (2.7182818)^3 * 1 > 20 > 8 = 2^3!
    # Check exact rational inequality: (e_lo)^10 > 2^14 (since e^(10/3) > 2^(14/3) > 2^3)
    assert frac_pow(e_lo, 10) > Fraction(int_pow(2, 14))
    for c1 in (1, 2, 3):
        for log2_m in (4, 6, 10):
            D_amp = (c1 + 1) * log2_m
            R = 60 * (c1 + 1) * log2_m
            # Compare 2^(2*D_amp + 1) vs e^(R/18) -> raise both to 3rd power: 2^(6*D_amp + 3) vs e^(R/6)
            assert R % 6 == 0
            lhs = Fraction(int_pow(2, 6 * D_amp + 3))
            rhs = frac_pow(e_lo, R // 6)
            assert lhs < rhs

    # 2. Verify injectivity and DLOGTIME decoding of n_gamma(m) = 2^ceil(m^gamma) + m (gamma = 1/2, m >= 17)
    seen_n = set()
    for m in range(17, 250):
        # ceil(sqrt(m))
        r = math.isqrt(m)
        k = r if r * r == m else r + 1
        assert (1 << k) > m
        n_val = (1 << k) + m
        assert n_val not in seen_n
        seen_n.add(n_val)
        # Recover (k, m) solely from binary length of n_val
        k_rec = n_val.bit_length() - 1
        m_rec = n_val - (1 << k_rec)
        assert k_rec == k and m_rec == m

    # 2b. Verify Theorem 4(b)(2) padding n(m) = 2^{k(m)} + m for slowly growing d(n) = floor(log2 log2 n) + g(n)
    #     with g(n) = floor(log2(max(1, floor(log2 log2 n)))) -> infinity, c3 = 2, c0 = 2
    def d_slow(n_val: int) -> int:
        lg1 = n_val.bit_length() - 1         # floor(log2 n)
        lg2 = lg1.bit_length() - 1 if lg1 >= 1 else 0  # floor(log2 log2 n)
        g_val = lg2.bit_length() - 1 if lg2 >= 1 else 0
        return lg2 + g_val

    def ceil_log2(x: int) -> int:
        assert x >= 1
        return (x - 1).bit_length()

    c0_pad = 2

    def pad_pred(k_cand: int, m_cand: int) -> bool:
        if k_cand < 1:
            return False
        if (1 << k_cand) <= m_cand * m_cand:
            return False
        return d_slow((1 << k_cand) + m_cand) >= ceil_log2(m_cand) + c0_pad

    seen_n2 = set()
    for m_val in range(2, 201):
        k_val = 1
        while not pad_pred(k_val, m_val):
            k_val += 1
        n_val = (1 << k_val) + m_val
        assert n_val not in seen_n2, f"n(m) collision at m={m_val}"
        seen_n2.add(n_val)
        # Verify unique recovery (k_rec, m_rec) and two-point L-minimality test
        k_rec = n_val.bit_length() - 1
        m_rec = n_val - (1 << k_rec)
        assert k_rec == k_val and m_rec == m_val
        assert pad_pred(k_rec, m_rec) and not pad_pred(k_rec - 1, m_rec)
        # Non-image neighbors with same m_val fail the two-point minimality test
        assert not (pad_pred(k_rec + 1, m_rec) and not pad_pred(k_rec, m_rec))
        if k_rec >= 2:
            assert not (pad_pred(k_rec - 1, m_rec) and not pad_pred(k_rec - 2, m_rec))
        # Check monotonicity of d_slow around n_val
        d_cur = d_slow(n_val)
        assert d_slow(n_val - 1) <= d_cur <= d_slow(n_val + 1)
    sorted_n2 = sorted(seen_n2)
    for idx in range(1, len(sorted_n2)):
        assert d_slow(sorted_n2[idx - 1]) <= d_slow(sorted_n2[idx])

    # 3. Verify Proposition 5 depth-1 single-output tally-language EQNC^0 construction
    for bit_in_tally in (0, 1):
        gate = "I" if bit_in_tally == 1 else "X"
        c_tally = QuantumCircuit(4, (((gate, (3,)),),), (3,))
        c_tally.validate()
        for x_bits in ((0, 0, 0), (1, 0, 1), (1, 1, 1)):
            st = c_tally.simulate_state(x_bits + (0,))
            p = c_tally.marginal_prob(st, {3: 0})
            assert p == QSqrt2(Fraction(bit_in_tally), Fraction(0))

    print("[Check 7] Theorem 4 amplification/padding injectivity (n_gamma & n(m)) & Proposition 5 tally EQNC^0 construction: PASS")


def main() -> None:
    check_1_algebra_lagrange_liouville()
    check_2_product_inequality()
    check_3_connected_subgraph_bound()
    check_4_penrose_and_chromatic_kronecker()
    check_5_canonical_bijections()
    check_6_cluster_expansion_and_end_to_end()
    check_7_depth_barrier_and_uniformity()
    print("PASS")


if __name__ == "__main__":
    main()
