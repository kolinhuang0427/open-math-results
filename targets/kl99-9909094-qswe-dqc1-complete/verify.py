"""Exact pure-stdlib verification suite for Knill-Laflamme (1999) DQC1-completeness
and Fujii et al. (2016) inverse-polynomial error reduction.

Strictly uses exact integer / Fraction / Gaussian-rational arithmetic:
ZERO float, ZERO complex, ZERO ast.Div (/), ZERO ast.Pow (**), ZERO pow(), ZERO random.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import comb, factorial, isqrt
import sys
from typing import List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Exact arithmetic primitives (no /, no **, no pow, no float, no complex)
# ---------------------------------------------------------------------------


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    if b == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ipow_int(base: int, exp: int) -> int:
    if exp < 0:
        raise ValueError("negative integer exponent")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def ipow_frac(base: Fraction, exp: int) -> Fraction:
    if exp < 0:
        raise ValueError("negative Fraction exponent")
    return Fraction(ipow_int(base.numerator, exp), ipow_int(base.denominator, exp))


def ceil_frac(x: Fraction) -> int:
    q, r = divmod(x.numerator, x.denominator)
    return q + (1 if r > 0 else 0)


def ceil_isqrt_frac(x: Fraction) -> int:
    """Exact smallest integer r >= 0 with r^2 >= x (for x >= 0)."""
    if x <= 0:
        return 0
    # Want smallest integer r with r^2 * den >= num, i.e., r^2 >= ceil(x)
    c = ceil_frac(x)
    r = isqrt(c)
    if r * r < c:
        r += 1
    assert r * r * x.denominator >= x.numerator
    assert (r - 1) * (r - 1) * x.denominator < x.numerator
    return r


def cos_interval(x: Fraction, pairs: int = 8) -> Tuple[Fraction, Fraction]:
    """Certified exact rational interval [lo, hi] containing cos(x) for |x| <= 2."""
    ax = -x if x < 0 else x
    # Reduce modulo 2*pi not needed when |x| <= 2; assert domain for monotone alternating tail
    assert ax <= Fraction(2, 1), f"|x|={ax} > 2"
    x2 = ax * ax
    s = Fraction(0, 1)
    term = Fraction(1, 1)
    lo = Fraction(0, 1)
    hi = Fraction(0, 1)
    for k in range(2 * pairs + 1):
        if k > 0:
            term = fdiv(term * x2, Fraction((2 * k - 1) * (2 * k), 1))
        if k & 1:
            s -= term
            lo = s
        else:
            s += term
            hi = s
    assert lo <= hi
    return lo, hi


def sin_interval(x: Fraction, pairs: int = 8) -> Tuple[Fraction, Fraction]:
    """Certified exact rational interval [lo, hi] containing sin(x) for |x| <= 2."""
    neg = x < 0
    ax = -x if neg else x
    assert ax <= Fraction(2, 1), f"|x|={ax} > 2"
    x2 = ax * ax
    s = Fraction(0, 1)
    term = ax
    lo = Fraction(0, 1)
    hi = Fraction(0, 1)
    for k in range(2 * pairs + 1):
        if k > 0:
            term = fdiv(term * x2, Fraction((2 * k) * (2 * k + 1), 1))
        if k & 1:
            s -= term
            lo = s
        else:
            s += term
            hi = s
    assert lo <= hi
    if neg:
        return -hi, -lo
    return lo, hi


def floor_dyadic(x: Fraction, shift: int) -> Fraction:
    scale = 1 << shift
    scaled = x * scale
    q, _ = divmod(scaled.numerator, scaled.denominator)
    out = Fraction(q, scale)
    assert out <= x
    return out


def ceil_dyadic(x: Fraction, shift: int) -> Fraction:
    scale = 1 << shift
    scaled = x * scale
    q, r = divmod(scaled.numerator, scaled.denominator)
    if r > 0:
        q += 1
    out = Fraction(q, scale)
    assert out >= x
    return out


def sin_cos_any_interval(
    x: Fraction, shift: int = 160
) -> Tuple[Tuple[Fraction, Fraction], Tuple[Fraction, Fraction]]:
    """Certified exact rational intervals for (sin(x), cos(x)) for ANY rational x via halving."""
    ax = -x if x < 0 else x
    # First round ax outward to a dyadic rational with exact error bound <= 2^{-shift}:
    ax_d = floor_dyadic(ax, shift)
    ex = ax - ax_d
    assert Fraction(0, 1) <= ex <= Fraction(1, 1 << shift)
    halvings = 0
    u = ax_d
    while u > Fraction(1, 1):
        u = Fraction(u.numerator, u.denominator * 2)
        halvings += 1
    s_lo, s_hi = sin_interval(u)
    c_lo, c_hi = cos_interval(u)
    s_lo = floor_dyadic(s_lo, shift)
    s_hi = ceil_dyadic(s_hi, shift)
    c_lo = floor_dyadic(c_lo, shift)
    c_hi = ceil_dyadic(c_hi, shift)
    # Apply double-angle formulas halvings times using certified outward-rounded interval arithmetic:
    for _ in range(halvings):
        s2_cands = [2 * a * b for a in (s_lo, s_hi) for b in (c_lo, c_hi)]
        ns_lo = max(Fraction(-1, 1), floor_dyadic(min(s2_cands), shift))
        ns_hi = min(Fraction(1, 1), ceil_dyadic(max(s2_cands), shift))
        c2_lo = min(c_lo * c_lo, c_hi * c_hi) if (c_lo > 0 or c_hi < 0) else Fraction(0, 1)
        c2_hi = max(c_lo * c_lo, c_hi * c_hi)
        s2_lo = min(s_lo * s_lo, s_hi * s_hi) if (s_lo > 0 or s_hi < 0) else Fraction(0, 1)
        s2_hi = max(s_lo * s_lo, s_hi * s_hi)
        nc_lo = max(Fraction(-1, 1), floor_dyadic(c2_lo - s2_hi, shift))
        nc_hi = min(Fraction(1, 1), ceil_dyadic(c2_hi - s2_lo, shift))
        s_lo, s_hi, c_lo, c_hi = ns_lo, ns_hi, nc_lo, nc_hi
    # Propagate |sin(ax) - sin(ax_d)| <= ex and |cos(ax) - cos(ax_d)| <= ex (1-Lipschitz):
    s_lo = max(Fraction(-1, 1), s_lo - ex)
    s_hi = min(Fraction(1, 1), s_hi + ex)
    c_lo = max(Fraction(-1, 1), c_lo - ex)
    c_hi = min(Fraction(1, 1), c_hi + ex)
    if x < 0:
        return (-s_hi, -s_lo), (c_lo, c_hi)
    return (s_lo, s_hi), (c_lo, c_hi)


# ---------------------------------------------------------------------------
# Exact Gaussian rationals Q(i) and exact matrix algebra
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GFrac:
    re: Fraction
    im: Fraction = Fraction(0, 1)

    def __add__(self, other: GFrac) -> GFrac:
        return GFrac(self.re + other.re, self.im + other.im)

    def __sub__(self, other: GFrac) -> GFrac:
        return GFrac(self.re - other.re, self.im - other.im)

    def __neg__(self) -> GFrac:
        return GFrac(-self.re, -self.im)

    def __mul__(self, other: GFrac) -> GFrac:
        return GFrac(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def conj(self) -> GFrac:
        return GFrac(self.re, -self.im)

    def norm2(self) -> Fraction:
        return self.re * self.re + self.im * self.im

    def scale_frac(self, f: Fraction) -> GFrac:
        return GFrac(self.re * f, self.im * f)


G0 = GFrac(Fraction(0, 1), Fraction(0, 1))
G1 = GFrac(Fraction(1, 1), Fraction(0, 1))
GM1 = GFrac(Fraction(-1, 1), Fraction(0, 1))
GI = GFrac(Fraction(0, 1), Fraction(1, 1))
GMI = GFrac(Fraction(0, 1), Fraction(-1, 1))

Mat = List[List[GFrac]]
RMat = List[List[Fraction]]


def mat_eye(n: int) -> Mat:
    return [[G1 if i == j else G0 for j in range(n)] for i in range(n)]


def mat_add(A: Mat, B: Mat) -> Mat:
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def mat_scale(c: GFrac, A: Mat) -> Mat:
    return [[c * x for x in row] for row in A]


def mat_mul(A: Mat, B: Mat) -> Mat:
    n = len(A)
    m = len(B[0])
    p = len(B)
    out: Mat = [[G0 for _ in range(m)] for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        oi = out[i]
        for k in range(p):
            aik = Ai[k]
            if aik == G0:
                continue
            Bk = B[k]
            for j in range(m):
                bkj = Bk[j]
                if bkj != G0:
                    oi[j] = oi[j] + aik * bkj
    return out


def mat_dag(A: Mat) -> Mat:
    n = len(A)
    m = len(A[0])
    return [[A[j][i].conj() for j in range(n)] for i in range(m)]


def mat_kron(A: Mat, B: Mat) -> Mat:
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out: Mat = [[G0 for _ in range(ca * cb)] for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            aij = A[i][j]
            if aij == G0:
                continue
            for k in range(rb):
                for l in range(cb):
                    bkl = B[k][l]
                    if bkl != G0:
                        out[i * rb + k][j * cb + l] = aij * bkl
    return out


def mat_trace(A: Mat) -> GFrac:
    acc = G0
    for i in range(len(A)):
        acc = acc + A[i][i]
    return acc


def mat_eq(A: Mat, B: Mat) -> bool:
    return A == B


I2: Mat = [[G1, G0], [G0, G1]]
PX: Mat = [[G0, G1], [G1, G0]]
PY: Mat = [[G0, GMI], [GI, G0]]
PZ: Mat = [[G1, G0], [G0, GM1]]
PAULIS: List[Mat] = [PX, PY, PZ]
P_MAP = {"I": I2, "X": PX, "Y": PY, "Z": PZ}


def pauli_str(s: str) -> Mat:
    M: Mat = [[G1]]
    for ch in s:
        M = mat_kron(M, P_MAP[ch])
    return M


def tilde_pauli(s: str) -> Mat:
    ny = s.count("Y")
    # (-i)^ny
    fac = [G1, GMI, GM1, GI][ny % 4]
    return mat_scale(fac, pauli_str(s))


def exp_i_pauli(cos_t: Fraction, sin_t: Fraction, op: Mat) -> Mat:
    """Exact cos(t) I + i sin(t) op for Hermitian involution op."""
    n = len(op)
    return mat_add(mat_scale(GFrac(cos_t), mat_eye(n)), mat_scale(GFrac(Fraction(0, 1), sin_t), op))


def exp_real_tilde(cos_t: Fraction, sin_t: Fraction, ts: Mat) -> Mat:
    """Exact cos(t) I + sin(t) ts for real skew-symmetric ts with ts^2 = -I."""
    n = len(ts)
    return mat_add(mat_scale(GFrac(cos_t), mat_eye(n)), mat_scale(GFrac(sin_t), ts))


def bloch_matrix_su2(W: Mat) -> RMat:
    """Exact 3x3 Bloch matrix R_{ij} = (1/2) tr(sigma_i W sigma_j W^dag)."""
    Wd = mat_dag(W)
    R: RMat = [[Fraction(0, 1) for _ in range(3)] for _ in range(3)]
    half = Fraction(1, 2)
    for j in range(3):
        out = mat_mul(mat_mul(W, PAULIS[j]), Wd)
        for i in range(3):
            tr = mat_trace(mat_mul(PAULIS[i], out))
            assert tr.im == 0
            R[i][j] = tr.re * half
    return R


def rmat_mul(A: RMat, B: RMat) -> RMat:
    n = len(A)
    return [
        [sum((A[i][k] * B[k][j] for k in range(n)), Fraction(0, 1)) for j in range(n)]
        for i in range(n)
    ]


def rmat_vec(A: RMat, v: Sequence[Fraction]) -> List[Fraction]:
    n = len(A)
    return [sum((A[i][k] * v[k] for k in range(n)), Fraction(0, 1)) for i in range(n)]


def rmat_pow_exact(A: RMat, exp: int) -> RMat:
    n = len(A)
    res: RMat = [[Fraction(1, 1) if i == j else Fraction(0, 1) for j in range(n)] for i in range(n)]
    base = A
    e = exp
    while e > 0:
        if e & 1:
            res = rmat_mul(res, base)
        base = rmat_mul(base, base)
        e >>= 1
    return res


def round_dyadic(x: Fraction, shift: int) -> Tuple[Fraction, Fraction]:
    """Round x to nearest k / 2^shift, returning (rounded, abs_error)."""
    scale = 1 << shift
    scaled = x * scale
    q, r = divmod(scaled.numerator, scaled.denominator)
    if 2 * r >= scaled.denominator:
        q += 1
    approx = Fraction(q, scale)
    err = x - approx
    if err < 0:
        err = -err
    return approx, err


def rmat_inf_norm(A: RMat) -> Fraction:
    return max(sum((abs(x) for x in row), Fraction(0, 1)) for row in A)


def rmat_pow_certified(A: RMat, exp: int, shift: int = 160) -> Tuple[RMat, Fraction]:
    """Certified matrix power A^exp with rigorous l_inf error bound, pure Fraction."""
    n = len(A)

    def round_mat(M: RMat) -> Tuple[RMat, Fraction]:
        out: RMat = [[Fraction(0, 1) for _ in range(n)] for _ in range(n)]
        max_row_err = Fraction(0, 1)
        for i in range(n):
            rerr = Fraction(0, 1)
            for j in range(n):
                val, e = round_dyadic(M[i][j], shift)
                out[i][j] = val
                rerr += ceil_dyadic(e, shift)
            if rerr > max_row_err:
                max_row_err = rerr
        return out, max_row_err

    res: RMat = [[Fraction(1, 1) if i == j else Fraction(0, 1) for j in range(n)] for i in range(n)]
    res_err = Fraction(0, 1)
    base, base_err = round_mat(A)

    def mul_cert(
        M1: RMat, e1: Fraction, M2: RMat, e2: Fraction
    ) -> Tuple[RMat, Fraction]:
        # ||M1 M2 - M1_ex M2_ex||_inf <= ||M1||_inf * e2 + e1 * (||M2||_inf + e2) + r_err
        prod_raw = rmat_mul(M1, M2)
        prod, r_err = round_mat(prod_raw)
        n1 = rmat_inf_norm(M1)
        n2 = rmat_inf_norm(M2)
        tot_err = ceil_dyadic(n1 * e2 + e1 * (n2 + e2) + r_err, shift)
        return prod, tot_err

    e = exp
    while e > 0:
        if e & 1:
            res, res_err = mul_cert(res, res_err, base, base_err)
        base, base_err = mul_cert(base, base_err, base, base_err)
        e >>= 1
    return res, res_err


# ---------------------------------------------------------------------------
# Suite 1: Lemmas 2.2, 2.3, 2.4 (Z-symmetrization, W_theta exact formulas, bound < gamma^2)
# ---------------------------------------------------------------------------


def suite1_commutator_identities() -> None:
    # Test Lemma 2.2 on arbitrary exact rational SU(2) quaternions (v0^2 + vx^2 + vy^2 + vz^2 = 1)
    # Use Euler four-square unit vectors (a, b, c, d) / norm
    quads = [
        (3, 4, 0, 0, 5),
        (1, 2, 2, 0, 3),
        (2, 3, 6, 0, 7),
        (1, 2, 2, 4, 5),   # 1+4+4+16 = 25 = 5^2
        (2, 4, 5, 6, 9),   # 4+16+25+36 = 81 = 9^2
        (1, 2, 4, 10, 11), # 1+4+16+100 = 121 = 11^2
        (1, 1, 1, 1, 2),
        (3, 2, 6, 0, 7),
    ]
    for a, b, c_i, d, denom in quads:
        assert a * a + b * b + c_i * c_i + d * d == denom * denom
        v0 = Fraction(a, denom)
        vx = Fraction(b, denom)
        vy = Fraction(c_i, denom)
        vz = Fraction(d, denom)
        W = mat_add(
            mat_scale(GFrac(v0), I2),
            mat_add(
                mat_scale(GFrac(Fraction(0, 1), vx), PX),
                mat_add(
                    mat_scale(GFrac(Fraction(0, 1), vy), PY),
                    mat_scale(GFrac(Fraction(0, 1), vz), PZ),
                ),
            ),
        )
        lhs = mat_mul(W, mat_mul(PZ, mat_mul(W, PZ)))
        rhs = mat_add(
            mat_scale(GFrac(Fraction(1, 1) - 2 * vz * vz), I2),
            mat_add(
                mat_scale(GFrac(Fraction(0, 1), 2 * v0 * vz), PZ),
                mat_add(
                    mat_scale(GFrac(Fraction(0, 1), -2 * vz * vy), PX),
                    mat_scale(GFrac(Fraction(0, 1), 2 * vz * vx), PY),
                ),
            ),
        )
        assert mat_eq(lhs, rhs), "Lemma 2.2 failed"

    # Test Lemma 2.3 (eq. 6) and Lemma 2.4 (eq. 7) on exact Pythagorean s = 2r/(r^2+1), c = (r^2-1)/(r^2+1)
    # and exact Pythagorean eigenphases (c_phi, s_phi) paired with (c_phi, -s_phi) (symmetric spectrum!)
    phi_triples = [
        (Fraction(1, 1), Fraction(0, 1)),
        (Fraction(-1, 1), Fraction(0, 1)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(-5, 13), Fraction(12, 13)),
        (Fraction(8, 17), Fraction(15, 17)),
        (Fraction(7, 25), Fraction(24, 25)),
    ]
    for r in (9, 15, 26, 40):
        s = Fraction(2 * r, r * r + 1)
        c = Fraction(r * r - 1, r * r + 1)
        assert s * s + c * c == 1 and s <= Fraction(1, 4)
        gamma = 8 * s * s * c * c

        # Accumulate symmetric spectrum Bloch matrix over paired (+phi, -phi)
        R_sum: RMat = [[Fraction(0, 1) for _ in range(3)] for _ in range(3)]
        mu_sum = Fraction(0, 1)
        count = 0
        for cp, sp_pos in phi_triples:
            for sp in (sp_pos, -sp_pos):
                A1 = PX
                A2 = mat_add(mat_scale(GFrac(sp), PX), mat_scale(GFrac(cp), PY))
                E1p = exp_i_pauli(c, s, A1)
                E1m = exp_i_pauli(c, -s, A1)
                E2p = exp_i_pauli(c, s, A2)
                E2m = exp_i_pauli(c, -s, A2)
                P = mat_mul(E1p, E2p)
                K = mat_mul(P, mat_mul(PZ, mat_mul(P, PZ)))
                W = mat_mul(K, mat_mul(PZ, mat_mul(K, PZ)))

                # Verify exact closed form (6):
                k0 = Fraction(1, 1) - 2 * ipow_frac(s, 4) * cp * cp
                kz = -2 * s * s * (c * c - s * s * sp) * cp
                w0_f = Fraction(1, 1) - 2 * kz * kz
                wz_f = (
                    -4 * s * s * c * c * cp
                    + 4 * ipow_frac(s, 4) * cp * sp
                    + 8 * ipow_frac(s, 6) * (c * c - s * s * sp) * ipow_frac(cp, 3)
                )
                w0_m = fdiv(mat_trace(W).re, Fraction(2, 1))
                wx_m = fdiv(mat_trace(mat_mul(PX, W)).im, Fraction(2, 1))
                wy_m = fdiv(mat_trace(mat_mul(PY, W)).im, Fraction(2, 1))
                wz_m = fdiv(mat_trace(mat_mul(PZ, W)).im, Fraction(2, 1))
                assert w0_m == w0_f
                assert wz_m == wz_f
                wperp2_f = (
                    128
                    * c * c
                    * ipow_frac(s, 10)
                    * ipow_frac(cp, 4)
                    * ipow_frac(c * c - s * s * sp, 2)
                    * (Fraction(1, 1) + sp)
                )
                assert wx_m * wx_m + wy_m * wy_m == wperp2_f
                assert wx_m * wx_m + wy_m * wy_m <= 256 * ipow_frac(s, 10)
                assert abs(wz_m) <= 4 * s * s

                RW = bloch_matrix_su2(W)
                for i in range(3):
                    for j in range(3):
                        R_sum[i][j] += RW[i][j]
                mu_sum += cp
                count += 1

        R_bar: RMat = [[fdiv(R_sum[i][j], Fraction(count, 1)) for j in range(3)] for i in range(3)]
        mu = fdiv(mu_sum, Fraction(count, 1))
        # Certified interval check for ||R_bar - R_Z(gamma * mu)||_F^2 <= (52 s^4)^2 < gamma^4
        c_lo, c_hi = cos_interval(gamma * mu)
        s_lo, s_hi = sin_interval(gamma * mu)
        # Upper bound on each squared entry difference:
        def max_diff2(val: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
            d1 = abs(val - lo)
            d2 = abs(val - hi)
            d = d1 if d1 > d2 else d2
            return d * d

        frob2_ub = (
            max_diff2(R_bar[0][0], c_lo, c_hi)
            + max_diff2(R_bar[1][1], c_lo, c_hi)
            + max_diff2(R_bar[0][1], -s_hi, -s_lo)
            + max_diff2(R_bar[1][0], s_lo, s_hi)
            + R_bar[0][2] * R_bar[0][2]
            + R_bar[2][0] * R_bar[2][0]
            + R_bar[1][2] * R_bar[1][2]
            + R_bar[2][1] * R_bar[2][1]
            + (R_bar[2][2] - Fraction(1, 1)) * (R_bar[2][2] - Fraction(1, 1))
        )
        bound_s = ipow_frac(52 * ipow_frac(s, 4), 2)
        bound_g = ipow_frac(gamma, 4)
        assert frob2_ub <= bound_s < bound_g, f"Lemma 2.4 bound failed for r={r}"
    print("[PASS] Suite 1: Lemmas 2.2, 2.3 (eq. 6), and 2.4 (||R_bar - R_Z||_F < 52 s^4 < gamma^2) verified exactly.")


# ---------------------------------------------------------------------------
# Suite 2: Full 8x8 density-matrix verification of Lemma 2.1, eq. (5), and partial trace
# ---------------------------------------------------------------------------


def suite2_full_multiqubit_W() -> None:
    # Build an explicit entangling exact Gaussian-rational 2-qubit unitary V!
    # V = (exp(i a1 Y) x exp(i a2 Z)) @ CNOT12 @ (exp(i a3 X) x exp(i a4 Y)) @ CZ12
    # with exact Pythagorean angles:
    def rot1(cos_v: Fraction, sin_v: Fraction, P: Mat) -> Mat:
        return exp_i_pauli(cos_v, sin_v, P)

    CNOT12: Mat = [
        [G1, G0, G0, G0],
        [G0, G1, G0, G0],
        [G0, G0, G0, G1],
        [G0, G0, G1, G0],
    ]
    CZ12: Mat = [
        [G1, G0, G0, G0],
        [G0, G1, G0, G0],
        [G0, G0, G1, G0],
        [G0, G0, G0, GM1],
    ]
    V = mat_mul(
        mat_kron(rot1(Fraction(3, 5), Fraction(4, 5), PY), rot1(Fraction(5, 13), Fraction(12, 13), PZ)),
        mat_mul(
            CNOT12,
            mat_mul(
                mat_kron(rot1(Fraction(8, 17), Fraction(15, 17), PX), rot1(Fraction(7, 25), Fraction(24, 25), PY)),
                CZ12,
            ),
        ),
    )
    Vd = mat_dag(V)
    I4 = mat_eye(4)
    assert mat_eq(mat_mul(V, Vd), I4), "V not unitary"

    # Lemma 2.1: exact p(G) vs normalized trace of U' = V^dag Z_1 V Z_1
    proj0 = [[G1, G0], [G0, G0]]
    proj1 = [[G0, G0], [G0, G1]]
    rho_init = mat_kron(proj0, mat_scale(GFrac(Fraction(1, 2)), I2))
    rho_out = mat_mul(V, mat_mul(rho_init, Vd))
    p_G_g = mat_trace(mat_mul(mat_kron(proj1, I2), rho_out))
    assert p_G_g.im == 0
    p_G = p_G_g.re
    Z1 = mat_kron(PZ, I2)
    U_prime = mat_mul(Vd, mat_mul(Z1, mat_mul(V, Z1)))
    mu_g = fdiv(mat_trace(U_prime).re, Fraction(4, 1))
    assert mat_trace(U_prime).im == 0
    assert mu_g == Fraction(1, 1) - 2 * p_G, "Lemma 2.1 trace identity failed"
    assert mat_eq(mat_mul(Z1, mat_mul(U_prime, Z1)), mat_dag(U_prime)), "Lemma 2.1 spectral symmetry failed"

    # Build 8x8 operators on (A, q1, q2) and verify simplified 2-CZ formula (5) EXACTLY!
    r = 26
    s = Fraction(2 * r, r * r + 1)
    c = Fraction(r * r - 1, r * r + 1)
    gamma = 8 * s * s * c * c

    CZ_A1 = mat_add(mat_kron(proj0, I4), mat_kron(proj1, Z1))
    # Verify exact Pauli-rotation decompositions of CZ_{A,1} and CZ_{A,1}^dag in Q(i):
    # CZ = e^{-i pi/4} e^{i pi/4 Z_A} e^{i pi/4 Z_1} e^{-i pi/4 Z_A Z_1}
    #    = (1/4) (1 - i) (I + i Z_A) (I + i Z_1) (I - i Z_A Z_1)
    # and CZ^dag = CZ = (1/4) (1 + i) (I - i Z_A) (I - i Z_1) (I + i Z_A Z_1).
    I8 = mat_eye(8)
    ZA_8 = mat_kron(PZ, I4)
    Z1_8 = mat_kron(I2, Z1)
    ZAZ1_8 = mat_kron(PZ, Z1)
    cz_decomp_1 = mat_scale(
        GFrac(Fraction(1, 4), Fraction(-1, 4)),
        mat_mul(
            mat_add(I8, mat_scale(GI, ZA_8)),
            mat_mul(mat_add(I8, mat_scale(GI, Z1_8)), mat_add(I8, mat_scale(GMI, ZAZ1_8))),
        ),
    )
    cz_decomp_2 = mat_scale(
        GFrac(Fraction(1, 4), Fraction(1, 4)),
        mat_mul(
            mat_add(I8, mat_scale(GMI, ZA_8)),
            mat_mul(mat_add(I8, mat_scale(GMI, Z1_8)), mat_add(I8, mat_scale(GI, ZAZ1_8))),
        ),
    )
    assert mat_eq(cz_decomp_1, CZ_A1), "First CZ Pauli-rotation decomposition failed"
    assert mat_eq(cz_decomp_2, CZ_A1), "Second (adjoint) CZ Pauli-rotation decomposition failed"
    # Verify e^{-i (pi/4) Y} |0> = |+> via (I - i Y) |0> = |0> + |1> and det(e^{-i pi/4 Y}) = 1:
    R_y_scaled = mat_add(I2, mat_scale(GMI, PY))
    assert R_y_scaled[0][0] == G1 and R_y_scaled[1][0] == G1
    assert R_y_scaled[0][0] * R_y_scaled[1][1] - R_y_scaled[0][1] * R_y_scaled[1][0] == GFrac(Fraction(2, 1))
    V_full = mat_kron(I2, V)
    Vd_full = mat_kron(I2, Vd)
    XA = mat_kron(PX, I4)
    XA_Z1 = mat_kron(PX, Z1)
    YA_Z1 = mat_kron(PY, Z1)

    A1 = XA
    A2 = mat_mul(CZ_A1, mat_mul(Vd_full, mat_mul(YA_Z1, mat_mul(V_full, CZ_A1))))
    # Also verify A2 == C_hat^dag (Y_A x I_4) C_hat:
    C_hat = mat_mul(Vd_full, mat_mul(CZ_A1, mat_mul(V_full, CZ_A1)))
    assert mat_eq(A2, mat_mul(mat_dag(C_hat), mat_mul(mat_kron(PY, I4), C_hat)))

    E1p = exp_i_pauli(c, s, A1)
    E1m = exp_i_pauli(c, -s, A1)
    E2p = exp_i_pauli(c, s, A2)
    E2m = exp_i_pauli(c, -s, A2)
    K_op = mat_mul(E1p, mat_mul(E2p, mat_mul(E1m, E2m)))
    K2_op = mat_mul(E1m, mat_mul(E2m, mat_mul(E1p, E2p)))
    W_unsimp = mat_mul(K_op, K2_op)

    W_simp = exp_i_pauli(c, s, XA)
    for factor in (
        CZ_A1,
        Vd_full, exp_i_pauli(c, s, YA_Z1), V_full,
        exp_i_pauli(c, -s, XA_Z1),
        Vd_full, exp_i_pauli(c, -s, YA_Z1), V_full,
        exp_i_pauli(c, -s, XA_Z1),
        Vd_full, exp_i_pauli(c, -s, YA_Z1), V_full,
        exp_i_pauli(c, s, XA_Z1),
        Vd_full, exp_i_pauli(c, s, YA_Z1), V_full,
        CZ_A1,
    ):
        W_simp = mat_mul(W_simp, factor)
    assert mat_eq(W_unsimp, W_simp), "Simplified 2-CZ circuit (5) mismatch!"

    # Compute exact partial trace over R (I_4 / 4) to get exact 3x3 Bloch matrix R_bar:
    W_dag = mat_dag(W_simp)
    I4_norm = mat_scale(GFrac(Fraction(1, 4)), I4)
    R_bar: RMat = [[Fraction(0, 1) for _ in range(3)] for _ in range(3)]
    for j in range(3):
        rho_in = mat_kron(PAULIS[j], I4_norm)
        rho_out = mat_mul(W_simp, mat_mul(rho_in, W_dag))
        # Partial trace over 4-dim R:
        rho_A: Mat = [[G0, G0], [G0, G0]]
        for a in range(2):
            for b in range(2):
                acc = G0
                for k in range(4):
                    acc = acc + rho_out[4 * a + k][4 * b + k]
                rho_A[a][b] = acc
        for i in range(3):
            tr = mat_trace(mat_mul(PAULIS[i], rho_A))
            assert tr.im == 0
            R_bar[i][j] = tr.re * Fraction(1, 2)

    # Verify Lemma 2.4 bound ||R_bar - R_Z(gamma * mu)||_F^2 < gamma^4 on this genuine entangling V!
    c_lo, c_hi = cos_interval(gamma * mu_g)
    s_lo, s_hi = sin_interval(gamma * mu_g)

    def max_d2(val: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
        d = max(abs(val - lo), abs(val - hi))
        return d * d

    frob2_ub = (
        max_d2(R_bar[0][0], c_lo, c_hi)
        + max_d2(R_bar[1][1], c_lo, c_hi)
        + max_d2(R_bar[0][1], -s_hi, -s_lo)
        + max_d2(R_bar[1][0], s_lo, s_hi)
        + R_bar[0][2] * R_bar[0][2]
        + R_bar[2][0] * R_bar[2][0]
        + R_bar[1][2] * R_bar[1][2]
        + R_bar[2][1] * R_bar[2][1]
        + (R_bar[2][2] - Fraction(1, 1)) * (R_bar[2][2] - Fraction(1, 1))
    )
    assert frob2_ub < ipow_frac(gamma, 4), "Lemma 2.4 failed on entangling 2-qubit circuit"
    print(f"[PASS] Suite 2: Full 8x8 density-matrix check of Lemma 2.1, eq. (5), and Lemma 2.4 (mu={mu_g}) passed.")


# ---------------------------------------------------------------------------
# Suite 3: End-to-end exact overlapping binary search (Theorem 1) with adversarial oracle
# ---------------------------------------------------------------------------


def bloch_bar_for_spectrum(
    weighted_phis: Sequence[Tuple[Fraction, Fraction, Fraction]],
    s: Fraction,
    c: Fraction,
) -> RMat:
    """Exact averaged Bloch matrix R_bar for a weighted symmetric spectrum {(weight, cos_phi, sin_phi)}."""
    R_bar: RMat = [[Fraction(0, 1) for _ in range(3)] for _ in range(3)]
    for wt, cp, sp in weighted_phis:
        # Exact Pauli coords of W_theta(phi) from Lemma 2.3:
        p0 = c * c - s * s * sp
        px = c * s * (Fraction(1, 1) + sp)
        py = c * s * cp
        pz = -s * s * cp
        k0 = Fraction(1, 1) - 2 * pz * pz
        kx = -2 * pz * py
        ky = 2 * pz * px
        kz = 2 * p0 * pz
        w0 = Fraction(1, 1) - 2 * kz * kz
        wx = -2 * kz * ky
        wy = 2 * kz * kx
        wz = 2 * k0 * kz
        # Exact SO(3) Bloch matrix (3):
        RW = [
            [
                w0 * w0 + wx * wx - wy * wy - wz * wz,
                2 * wx * wy + 2 * w0 * wz,
                2 * wx * wz - 2 * w0 * wy,
            ],
            [
                2 * wx * wy - 2 * w0 * wz,
                w0 * w0 - wx * wx + wy * wy - wz * wz,
                2 * wy * wz + 2 * w0 * wx,
            ],
            [
                2 * wx * wz + 2 * w0 * wy,
                2 * wy * wz - 2 * w0 * wx,
                w0 * w0 - wx * wx - wy * wy + wz * wz,
            ],
        ]
        for i in range(3):
            for j in range(3):
                R_bar[i][j] += wt * RW[i][j]
    return R_bar


def suite3_overlapping_binary_search() -> None:
    # Adversarial maximal-variance spectrum: weight (1+mu)/2 at phi=0 (cos=+1), weight (1-mu)/2 at phi=pi (cos=-1)
    # Plus a mixed non-binary symmetric spectrum: 2/5 at (+3/5, +-4/5), 3/10 at (-5/13, +-12/13), 3/10 at (-1, 0).
    spec2 = [
        (Fraction(1, 5), Fraction(3, 5), Fraction(4, 5)),
        (Fraction(1, 5), Fraction(3, 5), Fraction(-4, 5)),
        (Fraction(3, 20), Fraction(-5, 13), Fraction(12, 13)),
        (Fraction(3, 20), Fraction(-5, 13), Fraction(-12, 13)),
        (Fraction(3, 10), Fraction(-1, 1), Fraction(0, 1)),
    ]
    mu2 = sum((w * cp for w, cp, _ in spec2), Fraction(0, 1))
    test_cases = [
        (
            "adversarial_max_var_pos",
            Fraction(17, 1000),
            [
                (Fraction(1017, 2000), Fraction(1, 1), Fraction(0, 1)),
                (Fraction(983, 2000), Fraction(-1, 1), Fraction(0, 1)),
            ],
        ),
        ("mixed_symmetric_neg", mu2, spec2),
    ]

    for label, mu_true, spec in test_cases:
        assert sum((w for w, _, _ in spec), Fraction(0, 1)) == 1
        assert sum((w * cp for w, cp, _ in spec), Fraction(0, 1)) == mu_true
        assert sum((w * cp * sp for w, cp, sp in spec), Fraction(0, 1)) == 0

        # Run 12 iterations of Theorem 1 overlapping binary search with TWO adversarial oracle policies
        # (in the gray zone |r_y| < 1/2, policy=0 forces +1, policy=1 forces -1!)
        for gray_policy in (+1, -1):
            mu_hat = Fraction(0, 1)
            W = Fraction(1, 1)
            for t in range(12):
                assert mu_hat - W <= mu_true <= mu_hat + W, f"Invariant broken at t={t}"
                r_t = ceil_isqrt_frac(fdiv(Fraction(640, 1), W))
                assert r_t >= 26
                s_t = Fraction(2 * r_t, r_t * r_t + 1)
                c_t = Fraction(r_t * r_t - 1, r_t * r_t + 1)
                gamma_t = 8 * s_t * s_t * c_t * c_t
                assert fdiv(W, Fraction(30, 1)) <= gamma_t <= fdiv(W, Fraction(20, 1)), "Eq. (9) failed"
                N_t = ceil_frac(fdiv(Fraction(1571, 1000), gamma_t * W))

                R_bar = bloch_bar_for_spectrum(spec, s_t, c_t)
                if t == 0:
                    # Exact unrounded Fraction matrix power + cross-check with certified interval matpow
                    RN = rmat_pow_exact(R_bar, N_t)
                    RN_cert, cert_err = rmat_pow_certified(R_bar, N_t, shift=160)
                    for ii in range(3):
                        for jj in range(3):
                            assert abs(RN[ii][jj] - RN_cert[ii][jj]) <= cert_err
                    rn_err = Fraction(0, 1)
                else:
                    # Certified dyadic-rational interval matrix power (160-bit precision)
                    RN, rn_err = rmat_pow_certified(R_bar, N_t, shift=160)

                # Apply to initial Bloch vector (1, 0, 0)^T:
                vx = RN[0][0]
                vy = RN[1][0]
                # Apply shift R_Z(-N_t * gamma_t * mu_hat):
                # y' = sin(-shift)*vx + cos(-shift)*vy = -sin(shift)*vx + cos(shift)*vy
                shift_ang = N_t * gamma_t * mu_hat
                (ss_lo, ss_hi), (cc_lo, cc_hi) = sin_cos_any_interval(shift_ang)
                # Certified interval for y' accounting for both trig interval and rn_err:
                cands = [
                    -sv * x + cv * y
                    for sv in (ss_lo, ss_hi)
                    for cv in (cc_lo, cc_hi)
                    for x in (vx - rn_err, vx + rn_err)
                    for y in (vy - rn_err, vy + rn_err)
                ]
                ry_lo = min(cands)
                ry_hi = max(cands)

                diff = mu_true - mu_hat
                half_W = Fraction(W.numerator, W.denominator * 2)
                if diff >= half_W:
                    # Theorem 1 guarantees 2 p_amp - 1 = r_y > 0.625 > 1/2!
                    assert ry_lo > Fraction(625, 1000), f"Margin failed (+): {ry_lo}"
                    ans = +1
                elif diff <= -half_W:
                    assert ry_hi < Fraction(-625, 1000), f"Margin failed (-): {ry_hi}"
                    ans = -1
                else:
                    # Gray zone: if promise happens to hold, oracle must respect it; else adversarial!
                    if ry_lo >= Fraction(1, 2):
                        ans = +1
                    elif ry_hi <= Fraction(-1, 2):
                        ans = -1
                    else:
                        ans = gray_policy

                quarter_W = Fraction(W.numerator, W.denominator * 4)
                if ans == +1:
                    mu_hat = mu_hat + quarter_W
                else:
                    mu_hat = mu_hat - quarter_W
                W = Fraction(W.numerator * 3, W.denominator * 4)

            assert mu_hat - W <= mu_true <= mu_hat + W
            assert W == ipow_frac(Fraction(3, 4), 12)
    print("[PASS] Suite 3: 12-iteration exact/certified overlapping binary search verified under both adversarial gray-zone policies.")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 4.2 (Appendix A real encoding) & Lemma 4.3 (Clifford weight reduction)
# ---------------------------------------------------------------------------


def suite4_real_encoding_and_weight_reduction() -> None:
    # Lemma 4.2: verify on ALL 16 two-qubit Pauli strings (both odd & even # of Ys)!
    cos_a = Fraction(4, 5)
    sin_a = Fraction(3, 5)
    U_orig = mat_eye(4)
    U_real = mat_eye(8)
    for tup in product("IXYZ", repeat=2):
        s = "".join(tup)
        P = pauli_str(s)
        # G = exp(-i (alpha/2) sigma_s) = cos(a) I - i sin(a) sigma_s
        G = exp_i_pauli(cos_a, -sin_a, P)
        # Expected Appendix A real matrix: I_0 x Re(G) - i Y_0 x Im(G)
        ReG = [[GFrac(cell.re) for cell in row] for row in G]
        ImG = [[GFrac(cell.im) for cell in row] for row in G]
        Gr_expected = mat_add(mat_kron(I2, ReG), mat_scale(GMI, mat_kron(PY, ImG)))
        # Formula from Lemma 4.2:
        ny = s.count("Y")
        if ny % 2 == 1:
            sgn = 1 if ((ny - 1) // 2) % 2 == 0 else -1
            Gr = exp_real_tilde(cos_a, sgn * sin_a, tilde_pauli("I" + s))
        else:
            sgn = -1 if (ny // 2) % 2 == 0 else 1
            Gr = exp_real_tilde(cos_a, sgn * sin_a, tilde_pauli("Y" + s))
        assert mat_eq(Gr, Gr_expected), f"Lemma 4.2 failed on {s}"
        # Check Gr is purely real and orthogonal:
        for row in Gr:
            for cell in row:
                assert cell.im == 0
        assert mat_eq(mat_mul(Gr, mat_dag(Gr)), mat_eye(8))
        U_orig = mat_mul(G, U_orig)
        U_real = mat_mul(Gr, U_real)

    assert fdiv(mat_trace(U_real).re, Fraction(8, 1)) == fdiv(mat_trace(U_orig).re, Fraction(4, 1))
    assert mat_trace(U_real).im == 0

    # Lemma 4.3: exhaustive verification on ALL 29 two- and three-qubit odd-Y Paulis of weight >= 2!
    # Note: e^{pi/4 tilde_c} = (I + tilde_c)/sqrt(2), so conjugation U_c A U_c^dag = (1/2)(I + tilde_c) A (I - tilde_c)
    # is PURELY RATIONAL (no sqrt(2) needed!).
    tested = 0
    cos_b = Fraction(5, 13)
    sin_b = Fraction(12, 13)
    for n in (2, 3):
        dim = 1 << n
        In = mat_eye(dim)
        half = GFrac(Fraction(1, 2))
        for tup in product("IXYZ", repeat=n):
            s = "".join(tup)
            wt = sum(1 for ch in s if ch != "I")
            if s.count("Y") % 2 != 1 or wt < 2:
                continue
            y_pos = [i for i, ch in enumerate(s) if ch == "Y"]
            xz_pos = [i for i, ch in enumerate(s) if ch in ("X", "Z")]
            c_list = ["I"] * n
            if xz_pos:
                p, q = y_pos[0], xz_pos[0]
                c_list[p] = "Y"
                c_list[q] = "Z" if s[q] == "X" else "X"
            else:
                p, q = y_pos[0], y_pos[1]
                c_list[p], c_list[q] = "X", "Y"
            c_str = "".join(c_list)
            Tc = tilde_pauli(c_str)
            Ts = tilde_pauli(s)
            # Check anticommutation:
            assert mat_eq(mat_add(mat_mul(Tc, Ts), mat_mul(Ts, Tc)), mat_scale(G0, In))
            # Exact rational conjugation U_c^dag Ts U_c = (1/2)(I - Tc) Ts (I + Tc)
            IpTc = mat_add(In, Tc)
            ImTc = mat_add(In, mat_scale(GM1, Tc))
            target = mat_scale(half, mat_mul(ImTc, mat_mul(Ts, IpTc)))
            found = None
            for tup2 in product("IXYZ", repeat=n):
                ns = "".join(tup2)
                if ns.count("Y") % 2 == 1:
                    Tn = tilde_pauli(ns)
                    if mat_eq(target, Tn):
                        found = (ns, 1)
                        break
                    if mat_eq(target, mat_scale(GM1, Tn)):
                        found = (ns, -1)
                        break
            assert found is not None, f"No reduced odd-Y Pauli found for {s}"
            new_s, sgn = found
            assert sum(1 for ch in new_s if ch != "I") == wt - 1
            # Verify U_c exp(sgn * beta * tilde_{new_s}) U_c^dag == exp(beta * tilde_s) in exact Q!
            lhs = mat_scale(half, mat_mul(IpTc, mat_mul(exp_real_tilde(cos_b, sgn * sin_b, tilde_pauli(new_s)), ImTc)))
            rhs = exp_real_tilde(cos_b, sin_b, Ts)
            assert mat_eq(lhs, rhs), f"Clifford reduction failed for {s}"
            tested += 1
    assert tested == 29
    print(f"[PASS] Suite 4: Lemma 4.2 (all 16 2-qubit Paulis) and Lemma 4.3 (all {tested} 2/3-qubit odd-Y Paulis) verified exactly.")


# ---------------------------------------------------------------------------
# Suite 5: Lemma 4.4 (SO(4) = SU(2)_L x SU(2)_R, Z[i] irrationality) & Lemma 4.5 (exact QSWE)
# ---------------------------------------------------------------------------


def gf2_rank(rows: Sequence[Sequence[int]]) -> int:
    mat = [list(r) for r in rows]
    m = len(mat)
    n = len(mat[0]) if m else 0
    rank = 0
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if mat[r][col] & 1:
                piv = r
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        for r in range(m):
            if r != rank and (mat[r][col] & 1):
                for c in range(col, n):
                    mat[r][c] ^= mat[rank][c]
        rank += 1
    return rank


def verify_qswe_circuit(n: int, gate_strings: Sequence[str], expect_equal: bool = True) -> None:
    """Verify eq. (2) and Lemma 4.5 for positive (4,3) gates G_k = (3 I + 4 tilde_sigma_{b_k})/5."""
    M = len(gate_strings)
    dim = 1 << n
    # Build H0 (Z-bits, n x M) and H1 (X-bits, n x M)
    H0 = [[0 for _ in range(M)] for _ in range(n)]
    H1 = [[0 for _ in range(M)] for _ in range(n)]
    U = mat_eye(dim)
    for k, gs in enumerate(gate_strings):
        assert gs.count("Y") % 2 == 1
        for q, ch in enumerate(gs):
            H0[q][k] = 1 if ch in ("Z", "Y") else 0
            H1[q][k] = 1 if ch in ("X", "Y") else 0
        Gk = exp_real_tilde(Fraction(3, 5), Fraction(4, 5), tilde_pauli(gs))
        U = mat_mul(Gk, U)

    tr_norm_g = fdiv(mat_trace(U).re, Fraction(dim, 1))
    assert mat_trace(U).im == 0

    # C = H0^T H1 mod 2 (M x M)
    C = [
        [sum(H0[q][i] * H1[q][j] for q in range(n)) & 1 for j in range(M)]
        for i in range(M)
    ]
    for i in range(M):
        assert C[i][i] == 1

    # Direct exact integer QSWE sum S([C; C^T], lwtr(C), 4, 3):
    S_val = 0
    for mask in range(1 << M):
        a = [(mask >> i) & 1 for i in range(M)]
        ok_C = all((sum(C[i][j] * a[j] for j in range(M)) & 1) == 0 for i in range(M))
        ok_CT = all((sum(C[j][i] * a[j] for j in range(M)) & 1) == 0 for i in range(M))
        if ok_C and ok_CT:
            qform = 0
            for i in range(M):
                if a[i]:
                    for j in range(i):
                        if a[j] and C[i][j]:
                            qform ^= 1
            wt = sum(a)
            term = ipow_int(4, wt) * ipow_int(3, M - wt)
            S_val += -term if qform else term

    qswe_norm = Fraction(S_val, ipow_int(5, M))
    if expect_equal:
        assert gf2_rank(H0) == n and gf2_rank(H1) == n
        assert qswe_norm == tr_norm_g, f"QSWE mismatch: {qswe_norm} vs {tr_norm_g}"
    else:
        assert gf2_rank(H0) < n or gf2_rank(H1) < n
        assert qswe_norm != tr_norm_g, "Expected rank-deficient mismatch!"


def suite5_so4_and_qswe() -> None:
    # 1. Lemma 4.4: exact SU(2)_L x SU(2)_R commutation and quaternion relations on 2 qubits
    L = [tilde_pauli("IY"), tilde_pauli("YX"), tilde_pauli("YZ")]
    R = [tilde_pauli("YI"), tilde_pauli("XY"), tilde_pauli("ZY")]
    I4 = mat_eye(4)
    mI4 = mat_scale(GM1, I4)
    for a in range(3):
        assert mat_eq(mat_mul(L[a], L[a]), mI4)
        assert mat_eq(mat_mul(R[a], R[a]), mI4)
        for b in range(3):
            assert mat_eq(mat_mul(L[a], R[b]), mat_mul(R[b], L[a]))
    # L_0 L_1 = -L_2 (cyclic), R_0 R_1 = -R_2 (cyclic):
    assert mat_eq(mat_mul(L[0], L[1]), mat_scale(GM1, L[2]))
    assert mat_eq(mat_mul(L[1], L[2]), mat_scale(GM1, L[0]))
    assert mat_eq(mat_mul(L[2], L[0]), mat_scale(GM1, L[1]))
    assert mat_eq(mat_mul(R[0], R[1]), mat_scale(GM1, R[2]))
    assert mat_eq(mat_mul(R[1], R[2]), mat_scale(GM1, R[0]))
    assert mat_eq(mat_mul(R[2], R[0]), mat_scale(GM1, R[1]))

    # 2. Exact Gaussian-integer verification for irrationality of arccos(3/5)/pi and arccos(4/5)/pi:
    p_plus = GFrac(Fraction(2, 1), Fraction(1, 1))
    p_minus = GFrac(Fraction(2, 1), Fraction(-1, 1))
    assert p_plus * p_minus == GFrac(Fraction(5, 1))
    assert p_plus * p_plus == GFrac(Fraction(3, 1), Fraction(4, 1))
    assert GI * p_minus * p_minus == GFrac(Fraction(4, 1), Fraction(3, 1))
    # Verify (3 + 4i)^m != 5^m and (4 + 3i)^m != 5^m for 1 <= m <= 40:
    z34 = GFrac(Fraction(3, 5), Fraction(4, 5))
    z43 = GFrac(Fraction(4, 5), Fraction(3, 5))
    cur34 = G1
    cur43 = G1
    for _ in range(40):
        cur34 = cur34 * z34
        cur43 = cur43 * z43
        assert cur34 != G1 and cur43 != G1

    # 3. Lemma 4.5: exact QSWE-to-trace identity on 2-qubit (M=6, M=8) and 3-qubit (M=9) full-rank circuits
    verify_qswe_circuit(2, ["IY", "YI", "XY", "YX", "ZY", "YZ"], expect_equal=True)
    verify_qswe_circuit(2, ["IY", "YX", "YZ", "YI", "XY", "ZY", "IY", "YI"], expect_equal=True)
    verify_qswe_circuit(3, ["YII", "IYI", "IIY", "XYI", "IYZ", "ZYI", "YIX", "IXY", "YYY"], expect_equal=True)

    # 4. Counterexample demonstrating necessity of full-rank padding:
    # Two qubits, gates ["XY", "XY"]: H0 = [[0,0],[1,1]] (rank 1 < 2!), H1 = [[1,1],[1,1]] (rank 1 < 2!),
    # C = [[1,1],[1,1]], so a=(1,1) has Ca=0, C^T a=0 AND H0 a=0, H1 a=0; try ["IY", "XY"]:
    # For ["IY", "XY"]: H0 = [[0,0],[1,1]] (rank 1), H1 = [[0,1],[1,1]] (rank 2).
    # C = H0^T H1 = [[1,1],[1,1]]: a=(1,1) satisfies Ca=0 and C^T a=0, yet H1 a = (1, 0)^T != 0!
    verify_qswe_circuit(2, ["IY", "XY"], expect_equal=False)
    print("[PASS] Suite 5: Lemma 4.4 (SO(4) splitting, Z[i] irrationality) & Lemma 4.5 (exact QSWE + rank counterexample) verified.")


# ---------------------------------------------------------------------------
# Suite 6: Lemma 5.1 (U_sim on 5/6 qubits) & Lemma 5.2 (exact dyadic Fourier coeffs of A_K)
# ---------------------------------------------------------------------------


def suite6_qlogp_and_binomial_poly() -> None:
    # 1. Lemma 5.1: exact 3-qubit circuit Q_x (k=2 clean, w=1 mixed), 5-qubit U_sim (32x32), 6-qubit C_A(U_sim) (64x64)
    def rot1(cv: Fraction, sv: Fraction, P: Mat) -> Mat:
        return exp_i_pauli(cv, sv, P)

    CNOT: Mat = [[G1, G0, G0, G0], [G0, G1, G0, G0], [G0, G0, G0, G1], [G0, G0, G1, G0]]
    # Q_x on (Q0, Q1, R): entangles all 3 qubits
    Qx = mat_mul(
        mat_kron(rot1(Fraction(3, 5), Fraction(4, 5), PY), mat_kron(rot1(Fraction(5, 13), Fraction(12, 13), PX), I2)),
        mat_mul(
            mat_kron(CNOT, I2),
            mat_mul(
                mat_kron(I2, CNOT),
                mat_kron(rot1(Fraction(8, 17), Fraction(15, 17), PX), mat_kron(I2, rot1(Fraction(4, 5), Fraction(3, 5), PY))),
            ),
        ),
    )
    Qxd = mat_dag(Qx)
    assert mat_eq(mat_mul(Qx, Qxd), mat_eye(8))

    # Exact p_acc(Q_x): |00><00| x (I/2), measuring Q0 = |0>
    proj0 = [[G1, G0], [G0, G0]]
    proj00 = mat_kron(proj0, proj0)
    rho_in = mat_kron(proj00, mat_scale(GFrac(Fraction(1, 2)), I2))
    P0_out = mat_kron(proj0, mat_eye(4))
    p_acc_g = mat_trace(mat_mul(P0_out, mat_mul(Qx, mat_mul(rho_in, Qxd))))
    assert p_acc_g.im == 0
    p_acc = p_acc_g.re

    # Build 5-qubit C = CNOT(Q0->E0) CNOT(Q1->E1) on (Q0, Q1, R, E0, E1):
    C5: Mat = [[G0 for _ in range(32)] for _ in range(32)]
    for idx in range(32):
        q0 = (idx >> 4) & 1
        q1 = (idx >> 3) & 1
        r0 = (idx >> 2) & 1
        e0 = (idx >> 1) & 1
        e1 = idx & 1
        nidx = (q0 << 4) | (q1 << 3) | (r0 << 2) | ((e0 ^ q0) << 1) | (e1 ^ q1)
        C5[nidx][idx] = G1

    Z_q0 = mat_kron(PZ, mat_eye(16))
    Qx_full = mat_kron(Qx, mat_eye(4))
    Qxd_full = mat_kron(Qxd, mat_eye(4))
    U_sim = mat_mul(C5, mat_mul(Qxd_full, mat_mul(Z_q0, Qx_full)))
    tr_sim_g = mat_trace(U_sim)
    assert tr_sim_g.im == 0
    tr_sim_norm = fdiv(tr_sim_g.re, Fraction(32, 1))
    expected_mu = Fraction(1, 4) * (2 * p_acc - Fraction(1, 1))
    assert tr_sim_norm == expected_mu, f"Lemma 5.1(1) failed: {tr_sim_norm} vs {expected_mu}"
    assert mat_eq(mat_mul(C5, mat_mul(U_sim, C5)), mat_dag(U_sim)), "Lemma 5.1(2) failed"

    # Verify eq. (13) on 6 qubits (64x64): C_A(U_sim) == CCX * (I_A x Qx^dag) * CZ_{A,Q0} * (I_A x Qx)
    # Check action on all 64 basis vectors (fast & exact without full 64x64 triple matmul):
    I32 = mat_eye(32)
    proj1 = [[G0, G0], [G0, G1]]
    CA_direct = mat_add(mat_kron(proj0, I32), mat_kron(proj1, U_sim))
    CA_C = mat_add(mat_kron(proj0, I32), mat_kron(proj1, C5))
    CZ_AQ0 = mat_add(mat_kron(proj0, I32), mat_kron(proj1, Z_q0))
    CA_circuit = mat_mul(CA_C, mat_mul(mat_kron(I2, Qxd_full), mat_mul(CZ_AQ0, mat_kron(I2, Qx_full))))
    assert mat_eq(CA_direct, CA_circuit), "Lemma 5.1(3) controlled-U_sim circuit failed!"

    # 2. Lemma 5.2: exact dyadic rational Fourier coefficients of A_K(e^{i psi}) for K = 1..7
    # Using t(psi) = (z + 2 + z^-1)/4 and 1 - t(psi) = (-z + 2 - z^-1)/4
    def poly_mul(p: List[int], q: List[int]) -> List[int]:
        out = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q):
                    out[i + j] += a * b
        return out

    def poly_pow(p: List[int], e: int) -> List[int]:
        res = [1]
        base = p
        while e > 0:
            if e & 1:
                res = poly_mul(res, base)
            base = poly_mul(base, base)
            e >>= 1
        return res

    for K in range(1, 8):
        NH = 2 * K - 1
        # Numerator of 4^NH * A_K(z) in powers z^{-NH} .. z^{+NH} (shifted by +NH -> degree 2*NH):
        num_coeffs = [0] * (2 * NH + 1)
        for j in range(K, 2 * K):
            bc = comb(NH, j)
            p_term = poly_mul(poly_pow([1, 2, 1], j), poly_pow([-1, 2, -1], NH - j))
            assert len(p_term) == 2 * NH + 1
            for idx, val in enumerate(p_term):
                num_coeffs[idx] += bc * val
        denom = ipow_int(4, NH)
        zetas = [Fraction(c_v, denom) for c_v in num_coeffs]
        # Exact even symmetry zeta_{-ell} == zeta_ell:
        for ell in range(NH + 1):
            assert zetas[NH - ell] == zetas[NH + ell], f"Asymmetry at K={K}, ell={ell}"
        # Parseval norm <= 1:
        assert sum((z * z for z in zetas), Fraction(0, 1)) <= 1
        # Exact evaluation at rational unit-circle points z = (cp, sp) -> e^{i psi}:
        for cp, sp in [
            (Fraction(1, 1), Fraction(0, 1)),
            (Fraction(3, 5), Fraction(4, 5)),
            (Fraction(0, 1), Fraction(1, 1)),
            (Fraction(-3, 5), Fraction(4, 5)),
            (Fraction(-1, 1), Fraction(0, 1)),
        ]:
            z = GFrac(cp, sp)
            z_inv = z.conj()
            val = GFrac(zetas[NH])
            zk = G1
            zk_inv = G1
            for ell in range(1, NH + 1):
                zk = zk * z
                zk_inv = zk_inv * z_inv
                val = val + (zk + zk_inv).scale_frac(zetas[NH + ell])
            assert val.im == 0
            t_pt = fdiv(Fraction(1, 1) + cp, Fraction(2, 1))
            direct = sum(
                (comb(NH, j) * ipow_frac(t_pt, j) * ipow_frac(Fraction(1, 1) - t_pt, NH - j) for j in range(K, 2 * K)),
                Fraction(0, 1),
            )
            assert val.re == direct and Fraction(0, 1) <= val.re <= Fraction(1, 1)
    print("[PASS] Suite 6: Lemma 5.1 (5/6-qubit U_sim & C_A(U_sim)) and Lemma 5.2 (exact dyadic Fourier A_K) verified.")


# ---------------------------------------------------------------------------
# Suite 7: Strict self-AST purity check
# ---------------------------------------------------------------------------


def suite7_ast_purity() -> None:
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    banned_imports = {"random", "numpy", "scipy", "sympy", "decimal", "cmath", "mpmath"}
    banned_calls = {"float", "complex", "pow"}
    violations: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"line {node.lineno}: forbidden numeric literal {type(node.value).__name__}")
        elif isinstance(node, ast.Div):
            violations.append(f"line {getattr(node, 'lineno', '?')}: forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            violations.append(f"line {getattr(node, 'lineno', '?')}: forbidden ast.Pow (**)")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    violations.append(f"line {node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                violations.append(f"line {node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                violations.append(f"line {node.lineno}: forbidden call {node.func.id}()")
    assert not violations, "AST purity violations:\n" + "\n".join(violations)
    print("[PASS] Suite 7: Self-AST purity check passed (0 violations).")


def main() -> int:
    suite1_commutator_identities()
    suite2_full_multiqubit_W()
    suite3_overlapping_binary_search()
    suite4_real_encoding_and_weight_reduction()
    suite5_so4_and_qswe()
    suite6_qlogp_and_binomial_poly()
    suite7_ast_purity()
    print("\nALL 7/7 EXACT VERIFICATION SUITES PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
