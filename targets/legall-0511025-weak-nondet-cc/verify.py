"""
Exact pure-stdlib verification for targets/legall-0511025-weak-nondet-cc:
Super-polynomial (stretched-exponential) separation between classical
nondeterministic communication complexity N(f) and quantum weakly
nondeterministic communication complexity Q_w(f) for the total Boolean
function family GEQ_{p, d, k'}.

Uses ONLY exact int / Fraction arithmetic (and exact Q(sqrt(2)) pairs of
Fractions for the 25-dimensional coherent exact-Grover unitary simulation).
Zero floats, zero complex numbers, zero '/' operators, zero negative powers,
zero randomness.
"""

from fractions import Fraction
from itertools import combinations, product
import math


# ---------------------------------------------------------------------------
# Exact integer utilities
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = math.isqrt(n)
    d = 3
    while d <= r:
        if n % d == 0:
            return False
        d += 2
    return True


def next_prime(n: int) -> int:
    x = max(2, n)
    while not is_prime(x):
        x += 1
    return x


def ceil_log2(n: int) -> int:
    assert n >= 1
    if n == 1:
        return 0
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


# ---------------------------------------------------------------------------
# Exact quadratic number field Q(sqrt(2)): elements a + b * sqrt(2)
# ---------------------------------------------------------------------------

class QSqrt2:
    __slots__ = ("a", "b")

    def __init__(self, a: Fraction | int, b: Fraction | int = 0) -> None:
        self.a = a if isinstance(a, Fraction) else Fraction(a)
        self.b = b if isinstance(b, Fraction) else Fraction(b)

    def __add__(self, other: "QSqrt2") -> "QSqrt2":
        return QSqrt2(self.a + other.a, self.b + other.b)

    def __sub__(self, other: "QSqrt2") -> "QSqrt2":
        return QSqrt2(self.a - other.a, self.b - other.b)

    def __neg__(self) -> "QSqrt2":
        return QSqrt2(-self.a, -self.b)

    def __mul__(self, other: "QSqrt2") -> "QSqrt2":
        return QSqrt2(
            self.a * other.a + 2 * self.b * other.b,
            self.a * other.b + self.b * other.a,
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, QSqrt2):
            return NotImplemented
        return self.a == other.a and self.b == other.b

    def __repr__(self) -> str:
        return f"QSqrt2({self.a}, {self.b})"


Q0 = QSqrt2(0, 0)
Q1 = QSqrt2(1, 0)
Q2 = QSqrt2(2, 0)


# ---------------------------------------------------------------------------
# Tree status evaluation for G_{p, d}
# ---------------------------------------------------------------------------

def node_status(arr: tuple[int, ...], p: int, d: int) -> int:
    """Return status in {0, 1, -1} (0=VALID-0, 1=VALID-1, -1=INVALID)."""
    L = p + 1
    assert len(arr) == L ** d
    if d == 0:
        return arr[0]
    chunk = L ** (d - 1)
    children = [
        node_status(arr[j * chunk : (j + 1) * chunk], p, d - 1)
        for j in range(L)
    ]
    if any(st == -1 for st in children):
        return -1
    w = sum(children)
    if w == 0:
        return 0
    if w == p:
        return 1
    return -1


def eval_G(arr: tuple[int, ...], p: int, d: int) -> int:
    """G_{p, d}(V) = 0 iff root is VALID-1, else 1."""
    return 0 if node_status(arr, p, d) == 1 else 1


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2 (Weight Threshold) & Bertrand / Parameter Bounds
# ---------------------------------------------------------------------------

def suite_1_weight_threshold() -> None:
    print("[Suite 1] Verifying Lemma 2 weight threshold and Bertrand parameter bounds...")
    for d in range(1, 31):
        p = next_prime(2 * d)
        assert 2 * d <= p <= 4 * d, (d, p)
        b = ceil_log2(p + 1)
        assert (1 << (b - 1)) < p + 1 <= (1 << b)
        if d >= 2:
            assert p >= 5
            assert b >= 3
            # Verify b <= 5 * log2(d)  <=>  2^b <= d^5
            assert (1 << b) <= d ** 5, (d, p, b)
            # Verify p + 1 <= 5*d < 8*d
            assert p + 1 <= 5 * d < 8 * d
            # Verify ceil_log2(d + 1) <= d * b and ceil_log2(2*d + 1) <= d * b
            assert ceil_log2(d + 1) <= d * b
            assert ceil_log2(2 * d + 1) <= d * b
            # Verify m_r <= r*b + 1 for all 1 <= r <= d
            for r in range(1, d + 1):
                m_r = ceil_log2((p + 1) ** r + 1)
                assert m_r <= r * b + 1
                if r <= d - 1:
                    assert m_r <= d * b

        # Exact Lemma 2 check for d <= 20
        if d <= 20:
            # Bernoulli check: (p / (p+1))^d >= (d+1) / (2d+1) > 1/2
            rel_d = Fraction(p ** d, (p + 1) ** d)
            assert rel_d >= Fraction(d + 1, 2 * d + 1) > Fraction(1, 2)
            for r in range(1, d + 1):
                gamma_sq = Fraction((p + 1) ** r, 2 * (p ** r))
                assert Fraction(1, 2) < gamma_sq <= Fraction(2 * d + 1, 2 * d + 2) < 1
                beta_sq = Fraction(1) - gamma_sq
                assert beta_sq > 0
                # Exact normalization check: beta_r^2 + (p+1)^r * (1/(2*p^r)) == 1
                assert beta_sq + (p + 1) ** r * Fraction(1, 2 * (p ** r)) == 1
    print("  PASS: All weight thresholds and parameter inequalities verified exactly.")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 3 & Theorem 3 (Pure Padded DJ Protocol, Exact Fractions)
# ---------------------------------------------------------------------------

def padded_dj_inner_product(bits: tuple[int, ...], p: int, r: int) -> Fraction:
    """
    Exact rational inner product <psi_r | O_v | psi_r> for Lemma 3(2).
    Computed directly from the padded state probabilities beta_r^2 and alpha_r^2.
    """
    L = p + 1
    assert len(bits) == L ** r
    alpha_sq = Fraction(1, 2 * (p ** r))
    beta_sq = Fraction(1) - (L ** r) * alpha_sq
    assert beta_sq > 0
    signed_sum = sum(-1 if x else 1 for x in bits)
    ip = beta_sq + alpha_sq * signed_sum
    # Verify exact closed form 1 - W(v) / p^r
    W = sum(bits)
    assert ip == Fraction(1) - Fraction(W, p ** r)
    return ip


def suite_2_pure_padded_dj() -> None:
    print("[Suite 2] Exhaustively verifying Lemma 3 & Theorem 3 (Pure Padded DJ)...")

    # Case (p=2, d=1): all 2^3 = 8 inputs
    for bits in product((0, 1), repeat=3):
        g = eval_G(bits, 2, 1)
        ip = padded_dj_inner_product(bits, 2, 1)
        prob_valid0 = ip * ip
        if g == 0:
            # Soundness: r=0 outputs 1 iff T_1 returns 0 -> prob = prob_valid0 == 0
            assert prob_valid0 == 0
            # r=1 leaf scan: weight must be in {0, 2}
            assert sum(bits) in (0, 2)
        else:
            # Completeness: either r=0 (V=0) or r=1 (w not in {0, 2})
            if sum(bits) == 0:
                assert prob_valid0 == 1
            else:
                assert sum(bits) not in (0, 2)

    # Case (p=5, d=1): all 2^6 = 64 inputs
    for bits in product((0, 1), repeat=6):
        g = eval_G(bits, 5, 1)
        ip = padded_dj_inner_product(bits, 5, 1)
        prob_valid0 = ip * ip
        if g == 0:
            assert prob_valid0 == 0
            assert sum(bits) in (0, 5)
        else:
            if sum(bits) == 0:
                assert prob_valid0 == 1
            else:
                assert sum(bits) not in (0, 5)

    # Case (p=3, d=2): note (3/4)^2 = 9/16 > 1/2 so Lemma 3 holds cleanly!
    # Exhaustive check over ALL 2^16 = 65,536 inputs!
    p, L = 3, 4
    zeros = 0
    ones = 0
    for bits in product((0, 1), repeat=16):
        blocks = [bits[4 * i : 4 * (i + 1)] for i in range(4)]
        st_blocks = [node_status(b, p, 1) for b in blocks]
        g = eval_G(bits, p, 2)
        ip_root = padded_dj_inner_product(bits, p, 2)
        prob_root_valid0 = ip_root * ip_root
        if g == 0:
            zeros += 1
            # Lemma 1(1): exact weight p^2 = 9
            assert sum(bits) == 9
            # Proof r=0 (claiming root VALID-0) accepts with exact prob 0
            assert prob_root_valid0 == 0
            # Proof r=1, any leaf block i: w(i) in {0, 3} -> outputs 0
            for b in blocks:
                assert sum(b) in (0, p)
            # Proof r=2 (root): T_1 on every block is exact 0 or 1, sum in {0, 3}
            u_vals = []
            for b in blocks:
                ip_b = padded_dj_inner_product(b, p, 1)
                assert ip_b in (Fraction(0), Fraction(1))
                u_vals.append(0 if ip_b == 1 else 1)
            assert sum(u_vals) == p
        else:
            ones += 1
            # Completeness: witness proof gives exact acceptance probability 1
            if sum(bits) == 0:
                assert prob_root_valid0 == 1
            elif any(st == -1 for st in st_blocks):
                i = next(idx for idx, st in enumerate(st_blocks) if st == -1)
                assert sum(blocks[i]) not in (0, p)
            else:
                u_vals = []
                for b in blocks:
                    ip_b = padded_dj_inner_product(b, p, 1)
                    assert ip_b in (Fraction(0), Fraction(1))
                    u_vals.append(0 if ip_b == 1 else 1)
                assert sum(u_vals) not in (0, p)
    assert zeros == 4 * (4 ** 3) == 256
    assert ones == 65536 - 256 == 65280

    # Higher-depth sanity check: (p=5, d=2) and (p=7, d=3) valid-0 and valid-1 trees
    def make_valid1(p_val: int, d_val: int, zero_path: list[int]) -> tuple[int, ...]:
        if d_val == 0:
            return (1,)
        L_val = p_val + 1
        out: list[int] = []
        z_idx = zero_path[0]
        for j in range(L_val):
            if j == z_idx:
                out.extend([0] * (L_val ** (d_val - 1)))
            else:
                out.extend(make_valid1(p_val, d_val - 1, zero_path[1:]))
        return tuple(out)

    for (pv, dv) in ((5, 2), (7, 3)):
        Lv = pv + 1
        all_zero = (0,) * (Lv ** dv)
        assert eval_G(all_zero, pv, dv) == 1
        assert padded_dj_inner_product(all_zero, pv, dv) == Fraction(1)
        v1 = make_valid1(pv, dv, [0] * dv)
        assert eval_G(v1, pv, dv) == 0
        assert sum(v1) == pv ** dv
        assert padded_dj_inner_product(v1, pv, dv) == Fraction(0)

    print(
        "  PASS: Pure Padded DJ verified exhaustively on all 65,536 (p=3,d=2), "
        "64 (p=5,d=1), 8 (p=2,d=1) inputs + higher-depth trees."
    )


# ---------------------------------------------------------------------------
# Suite 3: Lemma 4, Lemma 5, Theorem 4 (Exact 25-dim Coherent Grover in Q(sqrt(2)))
# ---------------------------------------------------------------------------

def suite_3_coherent_exact_grover() -> None:
    print("[Suite 3] Exhaustively verifying Lemma 4, Lemma 5 & Theorem 4 in exact Q(sqrt(2))...")

    # Parameters for p=3, L=4, d=2:
    # T_3 = ceil(pi / (4 * asin(1/2))) = ceil(1.5) = 2
    # theta* = pi / 8, so sin^2(theta*) = (2 - sqrt(2))/4 = QSqrt2(1/2, -1/4)
    # lambda_3^2 = 4 * sin^2(theta*) = 2 - sqrt(2) = QSqrt2(2, -1)
    # mu_3^2 = 1 - lambda_3^2 = sqrt(2) - 1 = QSqrt2(-1, 1)
    # Weight vector w_out = [mu_3^2, lam^2/4, lam^2/4, lam^2/4, lam^2/4] in Q(sqrt(2))
    # Weight vector w_in  = [beta_1^2, 1/6, 1/6, 1/6, 1/6] = [1/3, 1/6, 1/6, 1/6, 1/6] in Q
    #
    # Similarity-transformed state representation:
    # Let D = diag(sqrt(w_out[o] * w_in[i])).
    # Any ket |Psi> = sum_{o, i} v[o, i] * sqrt(w_out[o] * w_in[i]) |o, i>
    # is stored purely as v[o, i] in Q(sqrt(2))!
    # Initial state |Phi_0> (x) |psi_1> has v[o, i] = 1 for all o, i.
    # Weighted inner product <Psi1 | Psi2> = sum_{o, i} w_out[o] * w_in[i] * v1[o, i] * v2[o, i].
    # Operators in the similarity-transformed basis:
    #   - O_{(v, j)}: flips sign of v[j+1, k+1] where block[j][k] == 1.
    #   - I - 2 |psi_1><psi_1| on inner (for o >= 1):
    #       ip_in(o) = sum_{i=0..4} w_in[i] * v[o, i]
    #       v_new[o, i] = v[o, i] - 2 * ip_in(o).
    #   - 2 |Phi_0><Phi_0| - I on outer:
    #       ip_out(i) = sum_{o=0..4} w_out[o] * v[o, i]
    #       v_new[o, i] = 2 * ip_out(i) - v[o, i].
    #   - Prob of measuring |Phi_0> on outer:
    #       sum_{i=0..4} w_in[i] * (sum_{o=0..4} w_out[o] * v[o, i])^2.

    w_out = [
        QSqrt2(-1, 1),                      # mu^2 = sqrt(2) - 1
        QSqrt2(Fraction(1, 2), Fraction(-1, 4)),  # (2 - sqrt(2)) / 4
        QSqrt2(Fraction(1, 2), Fraction(-1, 4)),
        QSqrt2(Fraction(1, 2), Fraction(-1, 4)),
        QSqrt2(Fraction(1, 2), Fraction(-1, 4)),
    ]
    w_in = [
        QSqrt2(Fraction(1, 3), 0),          # beta_1^2 = 1/3
        QSqrt2(Fraction(1, 6), 0),          # 1 / (2 * 3) = 1/6
        QSqrt2(Fraction(1, 6), 0),
        QSqrt2(Fraction(1, 6), 0),
        QSqrt2(Fraction(1, 6), 0),
    ]
    assert sum(w_out, Q0) == Q1
    assert sum(w_in, Q0) == Q1

    def apply_W_v(v: list[list[QSqrt2]], blocks: list[tuple[int, ...]]) -> list[list[QSqrt2]]:
        # 1. Controlled O_{(v, j)}
        v1 = [list(row) for row in v]
        for j in range(4):
            o = j + 1
            b = blocks[j]
            for k in range(4):
                if b[k]:
                    v1[o][k + 1] = -v1[o][k + 1]
        # 2. Controlled (I - 2 |psi_1><psi_1|) on inner
        v2 = [list(row) for row in v1]
        for j in range(4):
            o = j + 1
            ip_in = Q0
            for i in range(5):
                ip_in = ip_in + w_in[i] * v1[o][i]
            two_ip = Q2 * ip_in
            for i in range(5):
                v2[o][i] = v1[o][i] - two_ip
        # 3. Controlled O_{(v, j)} again (uncomputation)
        v3 = [list(row) for row in v2]
        for j in range(4):
            o = j + 1
            b = blocks[j]
            for k in range(4):
                if b[k]:
                    v3[o][k + 1] = -v3[o][k + 1]
        return v3

    def apply_U_Phi(v: list[list[QSqrt2]]) -> list[list[QSqrt2]]:
        out = [[Q0] * 5 for _ in range(5)]
        for i in range(5):
            ip_out = Q0
            for o in range(5):
                ip_out = ip_out + w_out[o] * v[o][i]
            two_ip = Q2 * ip_out
            for o in range(5):
                out[o][i] = two_ip - v[o][i]
        return out

    def run_coherent_grover_r2_exact(blocks: list[tuple[int, ...]], check_disentangled: bool = False) -> QSqrt2:
        v = [[Q1] * 5 for _ in range(5)]
        for _ in range(2):  # T_3 = 2
            v = apply_W_v(v, blocks)
            if check_disentangled:
                # Inner register must be completely disentangled in |psi_1>,
                # meaning for every outer o, v[o][0] == v[o][1] == ... == v[o][4]!
                for o in range(5):
                    for i in range(1, 5):
                        assert v[o][i] == v[o][0], (o, i, v[o])
            v = apply_U_Phi(v)
        # Check exact norm preservation == 1
        norm_sq = Q0
        for o in range(5):
            for i in range(5):
                norm_sq = norm_sq + w_out[o] * w_in[i] * v[o][i] * v[o][i]
        assert norm_sq == Q1
        # Exact acceptance probability of measuring |Phi_0> on outer
        prob = Q0
        for i in range(5):
            amp = Q0
            for o in range(5):
                amp = amp + w_out[o] * v[o][i]
            prob = prob + w_in[i] * amp * amp
        return prob

    def run_grover_r1_exact(block: tuple[int, ...]) -> QSqrt2:
        v = [Q1] * 5
        for _ in range(2):  # T_3 = 2
            v = [v[0]] + [(-v[j + 1] if block[j] == 0 else v[j + 1]) for j in range(4)]
            ip = Q0
            for o in range(5):
                ip = ip + w_out[o] * v[o]
            two_ip = Q2 * ip
            v = [two_ip - v[o] for o in range(5)]
        ip = Q0
        for o in range(5):
            ip = ip + w_out[o] * v[o]
        return ip * ip

    # Exhaustive check of Theorem 4 across ALL 65,536 binary matrices for p=3, d=2!
    p = 3
    zero_cnt = 0
    one_cnt = 0
    for bits in product((0, 1), repeat=16):
        blocks = [bits[4 * i : 4 * (i + 1)] for i in range(4)]
        st_blocks = [node_status(b, p, 1) for b in blocks]
        g = eval_G(bits, p, 2)

        if g == 0:
            zero_cnt += 1
            # Mode 0: exact prob 0
            assert padded_dj_inner_product(bits, p, 2) == 0
            # Mode (2, A): all 3-child witnesses (j1, j2, j3) with j2 != j3 give 0
            u = [0 if padded_dj_inner_product(b, p, 1) == 1 else 1 for b in blocks]
            for j1 in range(4):
                for j2 in range(4):
                    for j3 in range(j2 + 1, 4):
                        assert not (u[j1] == 1 and u[j2] == 0 and u[j3] == 0)
            # Mode (2, B): Step A (u[0]) AND Step B (full 25-dim exact coherent Grover) == 0
            prob_2b = run_coherent_grover_r2_exact(blocks, check_disentangled=True)
            assert prob_2b == Q0
            # Mode (1, A) and Mode (1, B) for every leaf block i
            for b in blocks:
                for j1 in range(4):
                    for j2 in range(4):
                        for j3 in range(j2 + 1, 4):
                            assert not (b[j1] == 1 and b[j2] == 0 and b[j3] == 0)
                if b[0] == 1:
                    assert run_grover_r1_exact(b) == Q0
                else:
                    # Step A outputs 0 deterministically, so c_A AND c_B == 0
                    assert sum(b) == 0 or sum(b) == p
        else:
            one_cnt += 1
            if sum(bits) == 0:
                assert padded_dj_inner_product(bits, p, 2) == 1
            elif any(st == -1 for st in st_blocks):
                i = next(idx for idx, st in enumerate(st_blocks) if st == -1)
                b = blocks[i]
                if sum(b) == 4:
                    assert b[0] == 1 and run_grover_r1_exact(b) == Q1
                else:
                    j1 = b.index(1)
                    zs = [idx for idx, val in enumerate(b) if val == 0]
                    assert len(zs) >= 2 and b[j1] == 1 and b[zs[0]] == 0 and b[zs[1]] == 0
            else:
                u = [0 if padded_dj_inner_product(b, p, 1) == 1 else 1 for b in blocks]
                if sum(u) == 4:
                    assert u[0] == 1
                    assert run_coherent_grover_r2_exact(blocks, check_disentangled=True) == Q1
                else:
                    j1 = u.index(1)
                    zs = [idx for idx, val in enumerate(u) if val == 0]
                    assert len(zs) >= 2 and u[j1] == 1 and u[zs[0]] == 0 and u[zs[1]] == 0

    assert zero_cnt == 256 and one_cnt == 65280

    # Also verify exact symbolic 2D Grover rotation identity <Phi_0 | G^t | Phi_0> = T_t(cos(2*theta))
    # using exact polynomial Chebyshev arithmetic over Z[c] (representing cos(2*theta) = c):
    # Recurrence: a_0 = 1, a_1 = c, a_{t+1} = 2*c*a_t - a_{t-1}.
    def poly_add(p1: list[int], p2: list[int]) -> list[int]:
        n = max(len(p1), len(p2))
        return [(p1[i] if i < len(p1) else 0) + (p2[i] if i < len(p2) else 0) for i in range(n)]

    def poly_sub(p1: list[int], p2: list[int]) -> list[int]:
        n = max(len(p1), len(p2))
        return [(p1[i] if i < len(p1) else 0) - (p2[i] if i < len(p2) else 0) for i in range(n)]

    def poly_mul_2c(p1: list[int]) -> list[int]:
        return [0] + [2 * x for x in p1]

    # Verify Chebyshev polynomials T_0..T_12 match explicit matrix powers of [[c, -s],[s, c]]
    # using s^2 = 1 - c^2: G^t = [[T_t(c), -s*U_{t-1}(c)], [s*U_{t-1}(c), T_t(c)]].
    T_polys: list[list[int]] = [[1], [0, 1]]
    U_polys: list[list[int]] = [[1], [0, 2]]
    for t in range(2, 13):
        T_polys.append(poly_sub(poly_mul_2c(T_polys[-1]), T_polys[-2]))
        U_polys.append(poly_sub(poly_mul_2c(U_polys[-1]), U_polys[-2]))
    # Check determinant identity T_t(c)^2 + (1 - c^2) * U_{t-1}(c)^2 == 1 for t = 1..12!
    def poly_mul(p1: list[int], p2: list[int]) -> list[int]:
        res = [0] * (len(p1) + len(p2) - 1)
        for i, a in enumerate(p1):
            for j, b in enumerate(p2):
                res[i + j] += a * b
        return res

    for t in range(1, 13):
        lhs = poly_add(
            poly_mul(T_polys[t], T_polys[t]),
            poly_mul([1, 0, -1], poly_mul(U_polys[t - 1], U_polys[t - 1])),
        )
        while len(lhs) > 1 and lhs[-1] == 0:
            lhs.pop()
        assert lhs == [1], (t, lhs)
    # Check exact vanishing at special roots: T_1(0) = 0, T_2(sqrt(2)/2) = 0, T_3(sqrt(3)/2) = 0
    assert T_polys[1][0] == 0
    # T_2(c) = 2*c^2 - 1; at c^2 = 1/2 gives 0
    assert T_polys[2] == [-1, 0, 2]
    # T_3(c) = 4*c^3 - 3*c = c*(4*c^2 - 3); at c^2 = 3/4 gives 0
    assert T_polys[3] == [0, -3, 0, 4]

    print(
        "  PASS: Full 25-dim coherent exact-Grover protocol verified in exact Q(sqrt(2)) "
        "on all 65,536 inputs (zero error, exact disentanglement) + Chebyshev identities."
    )


# ---------------------------------------------------------------------------
# Suite 4: Theorem 5 (Telescoping Mod-p BSW Polynomial & Exact Q-Independence)
# ---------------------------------------------------------------------------

def eval_U_poly(bits: tuple[int, ...], p: int, r: int) -> int:
    """Evaluate U^{(r)}_{a, v}(b) on subtree bits (length (p+1)^r)."""
    L = p + 1
    assert len(bits) == L ** r
    if r == 0:
        return bits[0]
    chunk = L ** (r - 1)
    # Product over s_1 in {0, 1} (1-based {1, 2}) of (1 - U^{(r-1)} on child s_1)
    prod_val = 1
    for s1 in (0, 1):
        u_child = eval_U_poly(bits[s1 * chunk : (s1 + 1) * chunk], p, r - 1)
        prod_val *= (1 - u_child)
    return 1 - prod_val


def eval_F_mod_p(bits: tuple[int, ...], p: int, d: int) -> int:
    """Evaluate F_a(b) mod p on disagreement array bits (length (p+1)^d)."""
    L = p + 1
    assert len(bits) == L ** d
    prod_val = 1
    for r in range(1, d + 1):
        sub_len = L ** r
        child_len = L ** (r - 1)
        num_nodes = L ** (d - r)
        for v_idx in range(num_nodes):
            sub = bits[v_idx * sub_len : (v_idx + 1) * sub_len]
            s_val = sum(
                eval_U_poly(sub[j * child_len : (j + 1) * child_len], p, r - 1)
                for j in range(L)
            )
            for c in range(1, p):
                prod_val = (prod_val * (c - s_val)) % p
    return prod_val


def suite_4_bsw_polynomial() -> None:
    print("[Suite 4] Verifying Theorem 5 (telescoping variable count, mod-p orthogonality, exact Q-rank)...")

    # 1. Exact telescoping sum check
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        for d in range(1, 11):
            lhs = sum(((p + 1) ** (d - r)) * (p - 1) * (2 ** (r - 1)) for r in range(1, d + 1))
            rhs = (p + 1) ** d - (2 ** d)
            assert lhs == rhs, (p, d, lhs, rhs)

    # 2. Exhaustive Claim 5.1 & Claim 5.2 checks
    for (p, d) in ((2, 1), (5, 1), (3, 2)):
        M = (p + 1) ** d
        for bits in product((0, 1), repeat=M):
            st = node_status(bits, p, d)
            u_val = eval_U_poly(bits, p, d)
            assert u_val in (0, 1)
            if st in (0, 1):
                assert u_val == st
            g = eval_G(bits, p, d)
            f_mod = eval_F_mod_p(bits, p, d)
            if sum(bits) == 0:
                assert g == 1 and f_mod != 0
            elif g == 1:
                assert f_mod == 0

    # 3. Full symbolic multivariate polynomial expansion & reduction modulo prod(X_x - t)
    #    over Q (exact Fractions!) for (p=2, d=1, q=3) and (p=3, d=1, q=3)!
    def uni_poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
        res = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, ca in enumerate(a):
            for j, cb in enumerate(b):
                res[i + j] += ca * cb
        return res

    def build_eps_poly(a_val: int, q_val: int) -> list[Fraction]:
        # eps_a(X) = 1 - prod_{t != a} (X - t) / (a - t)
        prod_p = [Fraction(1)]
        for t in range(q_val):
            if t == a_val:
                continue
            denom = a_val - t
            prod_p = uni_poly_mul(prod_p, [Fraction(-t, denom), Fraction(1, denom)])
        res = [-c for c in prod_p]
        res[0] += Fraction(1)
        # Verify eps_a(b) == delta(a, b)
        for b_val in range(q_val):
            val = sum(res[e] * (b_val ** e) for e in range(len(res)))
            assert val == (0 if a_val == b_val else 1)
        return res

    def build_mod_reduction_table(q_val: int, max_deg: int) -> list[list[Fraction]]:
        # g(X) = prod_{t=0}^{q-1} (X - t), monic of degree q_val
        g_poly = [Fraction(1)]
        for t in range(q_val):
            g_poly = uni_poly_mul(g_poly, [Fraction(-t), Fraction(1)])
        assert len(g_poly) == q_val + 1 and g_poly[q_val] == 1
        table: list[list[Fraction]] = []
        for e in range(max_deg + 1):
            if e < q_val:
                row = [Fraction(0)] * q_val
                row[e] = Fraction(1)
                table.append(row)
            else:
                # X^e = X * X^{e-1} mod g(X)
                prev = table[e - 1]
                shifted = [Fraction(0)] + prev  # length q_val + 1
                lead = shifted[q_val]
                row = [shifted[i] - lead * g_poly[i] for i in range(q_val)]
                table.append(row)
        return table

    def mv_mul_reduced(
        p1: dict[tuple[int, ...], Fraction],
        p2: dict[tuple[int, ...], Fraction],
        red_tab: list[list[Fraction]],
        M_vars: int,
    ) -> dict[tuple[int, ...], Fraction]:
        out: dict[tuple[int, ...], Fraction] = {}
        for m1, c1 in p1.items():
            if c1 == 0:
                continue
            for m2, c2 in p2.items():
                if c2 == 0:
                    continue
                coeff = c1 * c2
                # Add exponents coordinatewise and reduce any exp >= q
                exps = [m1[idx] + m2[idx] for idx in range(M_vars)]
                # Expand reduced factors across coordinates that exceeded q-1
                terms: list[tuple[list[int], Fraction]] = [([0] * M_vars, coeff)]
                for idx in range(M_vars):
                    e = exps[idx]
                    if e < len(red_tab[0]):
                        for t_exp, _ in terms:
                            t_exp[idx] = e
                    else:
                        new_terms: list[tuple[list[int], Fraction]] = []
                        red_row = red_tab[e]
                        for t_exp, t_c in terms:
                            for new_e, r_c in enumerate(red_row):
                                if r_c != 0:
                                    cp = list(t_exp)
                                    cp[idx] = new_e
                                    new_terms.append((cp, t_c * r_c))
                        terms = new_terms
                for t_exp, t_c in terms:
                    key = tuple(t_exp)
                    out[key] = out.get(key, Fraction(0)) + t_c
                    if out[key] == 0:
                        del out[key]
        return out

    def rank_over_Q(vectors: list[dict[tuple[int, ...], Fraction]]) -> int:
        # Exact Gaussian elimination over Q (Fraction)
        basis: dict[tuple[int, ...], dict[tuple[int, ...], Fraction]] = {}
        for vec in vectors:
            cur = dict(vec)
            while cur:
                piv = min(cur.keys())
                if piv in basis:
                    bvec = basis[piv]
                    factor = cur[piv]
                    for k, bv in bvec.items():
                        cur[k] = cur.get(k, Fraction(0)) - factor * bv
                        if cur[k] == 0:
                            del cur[k]
                else:
                    inv = Fraction(1, 1)
                    # Divide cur by cur[piv] without using '/'
                    piv_val = cur[piv]
                    inv = Fraction(piv_val.denominator, piv_val.numerator)
                    basis[piv] = {k: v * inv for k, v in cur.items()}
                    break
        return len(basis)

    for (p_val, q_val) in ((2, 3), (3, 3)):
        M_vars = p_val + 1
        D_val = 2
        eps_polys = [build_eps_poly(a_v, q_val) for a_v in range(q_val)]
        red_tab = build_mod_reduction_table(q_val, (p_val - 1) * (q_val - 1) + q_val)

        # Build an explicit 1-monochromatic diagonal set A: fix first 2 coords to 0
        # (any two distinct elements agree on >= 2 coords, so disagreement weight <= M - 2 = p - 1 < p!)
        A_set = [
            (0, 0) + rest
            for rest in product(range(q_val), repeat=M_vars - 2)
        ]
        # Verify A_set x A_set is 1-monochromatic
        for a in A_set:
            for b in A_set:
                V = tuple(0 if a[i] == b[i] else 1 for i in range(M_vars))
                assert eval_G(V, p_val, 1) == 1

        # Symbolically construct reduced polynomials F'_a(X) for all a in A_set
        F_primes = []
        for a in A_set:
            poly: dict[tuple[int, ...], Fraction] = {(0,) * M_vars: Fraction(1)}
            for c_val in range(1, p_val):
                # factor = c_val - sum_{j=0}^{M-1} eps_{a_j}(X_j)
                fac: dict[tuple[int, ...], Fraction] = {(0,) * M_vars: Fraction(c_val)}
                for j in range(M_vars):
                    ep = eps_polys[a[j]]
                    for deg_e, coeff_e in enumerate(ep):
                        if coeff_e != 0:
                            key = tuple(deg_e if idx == j else 0 for idx in range(M_vars))
                            fac[key] = fac.get(key, Fraction(0)) - coeff_e
                            if fac[key] == 0:
                                del fac[key]
                poly = mv_mul_reduced(poly, fac, red_tab, M_vars)

            # Check Claim 5.3 + reduction: every monomial has <= M - D distinct variables
            for mon in poly:
                num_vars = sum(1 for e in mon if e > 0)
                assert num_vars <= M_vars - D_val
                assert all(0 <= e < q_val for e in mon)

            # Check exact evaluation matches F_a(b) mod p on all b in A_set
            for b in A_set:
                val = Fraction(0)
                for mon, coeff in poly.items():
                    term = coeff
                    for idx, e in enumerate(mon):
                        if e > 0:
                            term *= b[idx] ** e
                    val += term
                assert val.denominator == 1
                V = tuple(0 if a[i] == b[i] else 1 for i in range(M_vars))
                assert (val.numerator % p_val) == eval_F_mod_p(V, p_val, 1)
            F_primes.append(poly)

        rk = rank_over_Q(F_primes)
        bsw_dim = sum(((q_val - 1) ** i) * math.comb(M_vars, i) for i in range(M_vars - D_val + 1))
        assert rk == len(A_set) <= bsw_dim

    print("  PASS: Telescoping identity, mod-p orthogonality, and exact Q-linear independence verified.")


# ---------------------------------------------------------------------------
# Suite 5: Theorem 6 (Exact Binomial Tail Bound & Lower Bound on N)
# ---------------------------------------------------------------------------

def suite_5_binomial_lower_bound() -> None:
    print("[Suite 5] Verifying Theorem 6 (binomial tail bound and exact lower bound on N)...")

    # 1. Exact elementary factorial bound 3^D * D! > D^D for D = 2^d (d = 1..10)
    for d in range(1, 11):
        D = 1 << d
        assert (3 ** D) * math.factorial(D) > D ** D

    # 2. Exact full binomial sum check for d=2 (p=5, M=36, D=4) and d=3 (p=7, M=512, D=8)
    for d in (2, 3):
        p = next_prime(2 * d)
        b = ceil_log2(p + 1)
        k_prime = 2 * d * b
        L = p + 1
        M = L ** d
        D = 1 << d
        q = 1 << k_prime
        assert q >= M * M

        # Verify consecutive ratio t_{i+1} / t_i > 2 for all 0 <= i <= M - D - 1
        for i in range(M - D):
            assert (q - 1) * (M - i) > 2 * (i + 1)

        # Compute exact sum S = sum_{i=0}^{M-D} (q-1)^i * C(M, i)
        S = 0
        q_minus_1_pow = 1
        for i in range(M - D + 1):
            S += q_minus_1_pow * math.comb(M, i)
            q_minus_1_pow *= (q - 1)

        t_top = ((q - 1) ** (M - D)) * math.comb(M, D)
        assert S < 2 * t_top
        # Verify S < 2 * q^(M - D) * (3*M / D)^D  <=>  S * D^D < 2 * q^(M - D) * (3*M)^D
        assert S * (D ** D) < 2 * (q ** (M - D)) * ((3 * M) ** D)
        # Verify C^1 >= q^M / S > (1/2) * M^D  <=>  2 * q^M > S * M^D
        assert 2 * (q ** M) > S * (M ** D)
        # Verify N >= ceil(log2(q^M / S)) >= d * 2^d * floor_log2(p+1) - 1 and exact log2 bound
        # Specifically: q^M / S > M^D / 2 = (p+1)^{d * 2^d} / 2
        assert 2 * (q ** M) > S * ((p + 1) ** (d * D))

    # 3. Verify step-by-step inequalities of Theorem 6 for all d = 2..25
    for d in range(2, 26):
        p = next_prime(2 * d)
        b = ceil_log2(p + 1)
        k_prime = 2 * d * b
        M = (p + 1) ** d
        D = 1 << d
        q = 1 << k_prime
        assert M >= 9 and D >= 4 and M - D >= 5
        assert q >= M * M
        assert (M * M - 1) * (D + 1) > 2 * M
        assert q * D > 3 * M * M  # q*D / (3*M) > M

    print("  PASS: Exact binomial sums and Theorem 6 lower bound inequalities verified.")


# ---------------------------------------------------------------------------
# Suite 6: Theorems 1 & 2 (Explicit Constants and Crossover Verification)
# ---------------------------------------------------------------------------

def suite_6_explicit_constants() -> None:
    print("[Suite 6] Verifying Theorems 1 & 2 explicit constants and separation crossovers...")
    # Exact algebraic constant inequalities used in Section 6:
    assert 155 < 2 * (9 ** 2)          # 155 / 2 < 81 = 9^2
    assert 160 ** 2 < 30 ** 3          # 25600 < 27000  => 160^(2/3) < 30
    assert 520 ** 2 < 9 * (32 ** 3)    # 270400 < 294912 => (520/3)^(2/3) < 32

    first_super_quad_v1 = None
    first_super_quad_v2 = None
    first_super_cubic_v2 = None

    for d in range(2, 65):
        p = next_prime(2 * d)
        b = ceil_log2(p + 1)
        k_prime = 2 * d * b
        D = 1 << d

        # Exact integer upper bound on T_p:
        # T_p <= sqrt(p + 1) + 1 <= isqrt(p + 1) + 2; and we proved T_p <= 3 * sqrt(d).
        # Verify (sqrt(5*d) + 1)^2 <= (3*sqrt(d))^2  <=>  5*d + 1 + 2*sqrt(5*d) <= 9*d
        # <=> 2*sqrt(5*d) <= 4*d - 1 <=> 20*d <= (4*d - 1)^2 (exact integer check!).
        assert 20 * d <= (4 * d - 1) ** 2
        T_p_ub = math.isqrt(9 * d)  # floor(3 * sqrt(d)) >= T_p

        # Theorem 3 exact qubit upper bound (Version 1, pure padded DJ)
        Q1_ub = ceil_log2(d + 1) + d * b + 6 * (p + 1) * d * b
        assert Q1_ub <= (30 * d * d + 2 * d) * b <= 31 * d * d * b
        # Verify 31 * d^2 * b <= 155 * d^2 * log2(d)  <=>  2^b <= d^5 (already checked)
        assert (1 << b) <= d ** 5

        # Theorem 4 exact qubit upper bound (Version 2, coherent exact Grover)
        m_out = ceil_log2(p + 2)
        assert m_out <= b + 1
        # Mode 0, Mode (r, A), Mode (r, B) exact worst-case bounds:
        mode_0 = ceil_log2(2 * d + 1) + 2 * (d * b + 1 + k_prime)
        mode_A = ceil_log2(2 * d + 1) + (d + 2) * b + 6 * (d * b + k_prime)
        mode_B = ceil_log2(2 * d + 1) + d * b + 2 * (d * b + k_prime) + T_p_ub * 4 * (m_out + d * b + k_prime)
        Q2_ub = max(mode_0, mode_A, mode_B)
        # Verify Q2_ub <= 48 * d^(3/2) * b  <=>  Q2_ub^2 <= (48 * b)^2 * d^3
        assert Q2_ub * Q2_ub <= (48 * b) * (48 * b) * (d ** 3)
        # Also verify 8*d <= 6*d^(3/2)  <=>  64*d^2 <= 36*d^3
        assert 64 * d * d <= 36 * (d ** 3)
        # Proof length <= 4 * d * b
        proof_len = ceil_log2(2 * d + 1) + (d + 3) * b
        assert proof_len <= 4 * d * b
        QCMA_ub = Q2_ub + proof_len
        assert QCMA_ub * QCMA_ub <= (52 * b) * (52 * b) * (d ** 3)

        # Conservative exact integer lower bound on N(f_d):
        # N(f_d) >= d * 2^d * floor_log2(p + 1) - 1 > 2^d
        N_lb = d * D * floor_log2(p + 1) - 1
        assert N_lb > D

        if first_super_quad_v1 is None and N_lb > Q1_ub * Q1_ub:
            first_super_quad_v1 = (d, p, Q1_ub, N_lb)
        if first_super_quad_v2 is None and N_lb > Q2_ub * Q2_ub:
            first_super_quad_v2 = (d, p, Q2_ub, N_lb)
        if first_super_cubic_v2 is None and N_lb > Q2_ub ** 3:
            first_super_cubic_v2 = (d, p, Q2_ub, N_lb)

    assert first_super_quad_v1 is not None
    assert first_super_quad_v2 is not None
    assert first_super_cubic_v2 is not None
    print(f"  First N > Q_w^2 (Version 1, pure DJ):    d={first_super_quad_v1[0]}, p={first_super_quad_v1[1]}, Q_w<={first_super_quad_v1[2]}, N>={first_super_quad_v1[3]}")
    print(f"  First N > Q_w^2 (Version 2, coh Grover): d={first_super_quad_v2[0]}, p={first_super_quad_v2[1]}, Q_w<={first_super_quad_v2[2]}, N>={first_super_quad_v2[3]}")
    print(f"  First N > Q_w^3 (Version 2, coh Grover): d={first_super_cubic_v2[0]}, p={first_super_cubic_v2[1]}, Q_w<={first_super_cubic_v2[2]}, N>={first_super_cubic_v2[3]}")
    print("  PASS: All explicit constants and super-polynomial separation inequalities verified.")


# ---------------------------------------------------------------------------
# Suite 7: Corollary 3 (Exact 1-Certificate Complexity C^1(G_{p, d}, 0) = 2^d)
# ---------------------------------------------------------------------------

def suite_7_query_certificates() -> None:
    print("[Suite 7] Exhaustively verifying Corollary 3: C^1(G_{p, d}, 0) = 2^d...")
    for (p, d) in ((2, 1), (2, 2), (3, 1), (3, 2)):
        L = p + 1
        M = L ** d
        D = 1 << d

        # Generate all VALID-1 assignments
        def gen_valid1(d_rem: int) -> list[tuple[int, ...]]:
            if d_rem == 0:
                return [(1,)]
            sub_v1 = gen_valid1(d_rem - 1)
            sub_v0 = (0,) * (L ** (d_rem - 1))
            out: list[tuple[int, ...]] = []
            for z_idx in range(L):
                for choices in product(sub_v1, repeat=p):
                    full: list[int] = []
                    c_it = iter(choices)
                    for j in range(L):
                        if j == z_idx:
                            full.extend(sub_v0)
                        else:
                            full.extend(next(c_it))
                    out.append(tuple(full))
            return out

        valid1_list = gen_valid1(d)
        expected_cnt = L * ((L ** p) if d == 2 else 1) if False else (L if d == 1 else L * (L ** p))
        assert len(valid1_list) == expected_cnt

        # Check every subset T of size D - 1 fails to hit at least one VALID-1 assignment
        for T in combinations(range(M), D - 1):
            missed = any(all(v[idx] == 0 for idx in T) for v in valid1_list)
            assert missed, (p, d, T)

        # Check T = {0, 1}^d (1-based {1, 2}^d) of size D hits EVERY VALID-1 assignment
        T_star = []
        for tup in product((0, 1), repeat=d):
            flat = 0
            for coord in tup:
                flat = flat * L + coord
            T_star.append(flat)
        assert len(T_star) == D
        for v in valid1_list:
            assert any(v[idx] == 1 for idx in T_star)

    print("  PASS: Exact 1-certificate complexity C^1(G_{p, d}, 0) = 2^d verified exhaustively.")


# ---------------------------------------------------------------------------
# Suite 8: Section 7 (Goal B Boundary Checks: k'=1 Cosets & k=3, q=3 GF(2) Rank)
# ---------------------------------------------------------------------------

def suite_8_goal_b_remarks() -> None:
    print("[Suite 8] Verifying Section 7 remarks on Goal B (HEQ_{k, k'})...")
    # 1. Exact k'=1 coset partition for k=3 (M=7)
    H3 = set()
    for w in range(8):
        H3.add(tuple((w & i).bit_count() % 2 for i in range(1, 8)))
    assert len(H3) == 8
    # Partition F_2^7 into 16 cosets of H3
    seen: set[tuple[int, ...]] = set()
    cosets = 0
    for x in product((0, 1), repeat=7):
        if x not in seen:
            cosets += 1
            for h in H3:
                seen.add(tuple(x[i] ^ h[i] for i in range(7)))
    assert cosets == 16 and len(seen) == 128

    # 2. Fast exact GF(2) rank of Le Gall's f_a(b) at k=3, q=3 (2187 x 2187)
    # Build sparse offset list of size 1 + 7 * 2^4 = 113
    q = 3
    pow3 = [3 ** (6 - i) for i in range(7)]
    offsets: list[tuple[int, ...]] = [(0,) * 7]
    for h in H3:
        if sum(h) == 0:
            continue
        supp = [i for i, bit in enumerate(h) if bit == 1]
        for vals in product((1, 2), repeat=4):
            vec = [0] * 7
            for idx, val in zip(supp, vals):
                vec[idx] = val
            offsets.append(tuple(vec))
    assert len(offsets) == 113

    pts = list(product(range(q), repeat=7))
    basis: dict[int, int] = {}
    for a in pts:
        row = 0
        for d_vec in offsets:
            col_idx = 0
            for i in range(7):
                col_idx += ((a[i] + d_vec[i]) % 3) * pow3[i]
            row |= 1 << col_idx
        x = row
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
    rk_gf2 = len(basis)
    bsw_sum = sum((2 ** i) * math.comb(7, i) for i in range(5))
    assert rk_gf2 == 827 and bsw_sum == 939
    print(f"  PASS: k=3, k'=1 has 16 cosets (N >= 3); k=3, q=3 exact GF(2) rank = {rk_gf2} (BSW sum = {bsw_sum}).")


def main() -> None:
    suite_1_weight_threshold()
    suite_2_pure_padded_dj()
    suite_3_coherent_exact_grover()
    suite_4_bsw_polynomial()
    suite_5_binomial_lower_bound()
    suite_6_explicit_constants()
    suite_7_query_certificates()
    suite_8_goal_b_remarks()
    print("\nALL 8 EXACT VERIFICATION SUITES PASSED (0 errors, 100% exact int/Fraction arithmetic)!")


if __name__ == "__main__":
    main()
