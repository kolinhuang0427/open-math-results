"""Exact pure-stdlib verifier for PROOF.md of Buhrman-van Dam (quant-ph/9903035, CCC 1999).

Uses strictly Python standard-library exact integer and Fraction arithmetic (zero floating point,
zero ast.Div, zero ast.Pow, zero pow(), zero random, zero third-party packages).

Mechanically verifies:
  1. Theorem 3(b) & Corollary 4.1: Exact 6-integer dual SDP certificate for Q_E(MP_7) = 3:
       - Signed cyclic shift symmetry S D_i S^T = D_{i+1}, S Y1 S^T = Y1, S(D_i o Y2)S^T = D_{i+1} o Y2
       - Exact inner products <Y1, D_i> = 1/5000 (all i=0..7) and sum|W| = 1
       - Centrosymmetric 4x4 block-diagonalization P, Q of 10^5(Y2 - Y1) + exact integer Bareiss minors
       - Direct exact Bareiss PD check on all 17 matrices (W - Y2, D_i o Y2 - Y1, D_i o Y1 - Y0)
       - Analytic Schur-complement proof for Y0 (C = 250000) and tightness via exact 2-query primal for MP_6
  2. Theorem 1(a) & Theorem 2(c): End-to-end exact rational construction & execution of OSP(k=2, N=6):
       - Fejer-Riesz rational SOS factorization + exact 4-square witnesses -> Psi_0, Psi_1, Psi_2 in Q^{2NW}
       - Pure-stdlib Extended Euclidean Algorithm in Q[T]/(T^6 - (-1)^ell) -> V_1, V_2 in O(2NW, Q)
       - Exact matrix-level verification: V_ell^T = V_ell and V_ell^2 = I over exact integers
       - Exact simulation of V_2 G_j V_1 G_j |Psi_0> on all j = 0..5: P(x=j) = P(x=j+6) = 1/2
  3. Theorem 1(b): End-to-end exact rational construction & execution of nontrivial even-support MP(k=3, N=10):
       - Nontrivial Q_3(z) = Q_{3,even}(z^2) != 1 -> |Psi_3> supported strictly on even positions x in {0,2,4,6,8}
       - Pure-stdlib Extended Euclidean Algorithm in Q[T]/(T^10 - (-1)^ell) -> V_1, V_2, V_3 in O(2NW, Q)
       - Exact symmetry, exact algebraic involution identity r(T) d(T^{-1})^T d(T) = 2, exact V_ell^2 = I
       - Exact simulation on all j = 0..9: P(x == j mod 2) = 1
  4. Theorem 2(c): Exact Fejer-Riesz rational SOS certificates for:
       - OSP(k=3, N=56) -> FP_{||}^{NP[55]} subseteq FEQP_Q^{NP[4]}
       - MP(k=3, N=86)  -> P_{||}^{NP[85]} subseteq EQP_Q^{NP[3]} (strictly beating optimal k=3 OSP N=56!)
  5. Theorem 2(b), Theorem 3(a,c), Corollary 4.2 & 4.3 supporting exact algebraic checks:
       - MP_3 exact k=1 lower bound eps*(3,1) = 1/2 and non-adaptive M <= 2q bound
       - Odd-Hilbert Adversary inequality W_0(N) > (N/2) ln N for all N = 2..120 (exact Taylor proof)
         and exact rational inequality 5/3 - ln 5 > 0, 1 - ln 2 > 0
       - Census + 1-query Bernstein-Vazirani exact algebraic correctness and rational (H otimes H) transform
         verified exhaustively over all 2^M inputs for M = 1..4
       - Composed k=6 gadget (N = 56 * 86 = 4816) strictly exceeding the BQP_{1/3, ||}^{NP[63]} threshold
  6. Built-in strict AST purity self-audit.
"""

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Pure exact Fraction/int arithmetic helpers (ZERO ast.Div, ZERO ast.Pow)
# ---------------------------------------------------------------------------


def frac_div(a, b):
    """Exact Fraction division a / b without using ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    assert fb != 0, "Division by zero"
    return fa * Fraction(fb.denominator, fb.numerator)


def int_pow(base, exp):
    """Exact integer exponentiation without ast.Pow or pow()."""
    assert isinstance(base, int) and isinstance(exp, int) and exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def frac_pow(base, exp):
    """Exact Fraction exponentiation without ast.Pow or pow()."""
    assert isinstance(exp, int) and exp >= 0
    res = Fraction(1, 1)
    b = base if isinstance(base, Fraction) else Fraction(base, 1)
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def exact_bareiss_minors(A_int):
    """
    Exact integer Bareiss fraction-free computation of all leading principal minors
    Delta_1, ..., Delta_n of an n x n symmetric integer matrix A_int.
    Raises AssertionError if not symmetric or if any leading principal minor <= 0.
    """
    n = len(A_int)
    for i in range(n):
        for j in range(n):
            assert A_int[i][j] == A_int[j][i], f"Asymmetry at ({i},{j})"
    M = [row[:] for row in A_int]
    prev = 1
    minors = []
    for k in range(n):
        piv = M[k][k]
        assert piv > 0, f"Non-positive leading principal minor at k={k}: {piv}"
        minors.append(piv)
        for i in range(k + 1, n):
            Mi = M[i]
            Mik = Mi[k]
            Mk = M[k]
            for j in range(k + 1, n):
                num = piv * Mi[j] - Mik * Mk[j]
                assert num % prev == 0, "Bareiss exact divisibility violated"
                Mi[j] = num // prev
        prev = piv
    return minors


def exact_bareiss_pd_frac(A_frac):
    """Exact strict PD test for a symmetric Fraction matrix via LCM clearing + Bareiss."""
    n = len(A_frac)
    lcm = 1
    for i in range(n):
        for j in range(n):
            assert A_frac[i][j] == A_frac[j][i]
            lcm = math.lcm(lcm, A_frac[i][j].denominator)
    A_int = [[(A_frac[i][j].numerator * (lcm // A_frac[i][j].denominator)) for j in range(n)] for i in range(n)]
    return exact_bareiss_minors(A_int)


# ---------------------------------------------------------------------------
# Pure-stdlib exact Q[T] polynomial ring arithmetic (for Theorem 1 lifting)
# ---------------------------------------------------------------------------


def poly_trim(p):
    """Strip trailing zeros from list representation p[d] = coeff of T^d in Q[T]."""
    res = list(p)
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [Fraction(0, 1)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    return poly_trim(out)


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [Fraction(0, 1)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] -= b[i]
    return poly_trim(out)


def poly_mul(a, b):
    if not a or not b:
        return []
    out = [Fraction(0, 1)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj != 0:
                out[i + j] += ai * bj
    return poly_trim(out)


def poly_divmod(a, b):
    """Exact polynomial division in Q[T]: returns (q, r) with a = q*b + r, deg(r) < deg(b)."""
    b = poly_trim(b)
    assert b, "Polynomial division by zero"
    r = poly_trim(a)
    db = len(b) - 1
    lb = b[-1]
    if len(r) - 1 < db:
        return [], r
    q = [Fraction(0, 1)] * (len(r) - db)
    while r and len(r) - 1 >= db:
        shift = len(r) - 1 - db
        factor = frac_div(r[-1], lb)
        q[shift] = factor
        for i in range(db + 1):
            r[shift + i] -= factor * b[i]
        r = poly_trim(r)
    return poly_trim(q), r


def poly_gcdex(a, b):
    """Extended Euclidean algorithm in Q[T]: returns (s, t, g) with s*a + t*b = g, g monic."""
    old_r, r = poly_trim(a), poly_trim(b)
    old_s, s = [Fraction(1, 1)], []
    old_t, t = [], [Fraction(1, 1)]
    while r:
        q, rem = poly_divmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, poly_sub(old_s, poly_mul(q, s))
        old_t, t = t, poly_sub(old_t, poly_mul(q, t))
    assert old_r, "gcdex(0, 0)"
    lead = old_r[-1]
    inv_lead = frac_div(Fraction(1, 1), lead)
    g = [c * inv_lead for c in old_r]
    s_out = [c * inv_lead for c in old_s]
    t_out = [c * inv_lead for c in old_t]
    return poly_trim(s_out), poly_trim(t_out), poly_trim(g)


def poly_mod_tn(p, N, sgn):
    """Exact reduction of p(T) modulo (T^N - sgn) where sgn in {+1, -1}."""
    out = [Fraction(0, 1)] * N
    for deg, c in enumerate(p):
        if c == 0:
            continue
        q_cnt = deg // N
        rem = deg % N
        if sgn == -1 and (q_cnt & 1):
            out[rem] -= c
        else:
            out[rem] += c
    return poly_trim(out)


def poly_mul_mod_tn(a, b, N, sgn):
    return poly_mod_tn(poly_mul(a, b), N, sgn)


# ---------------------------------------------------------------------------
# Embedded compact exact certificates (all pure integers)
# ---------------------------------------------------------------------------

# 1. Exact 6-integer dual SDP certificate for Q_E(MP_7) = 3 (Theorem 3(b) & Cor 4.1)
MP7_Q_DENOM = 100000
MP7_W_LAGS = {1: 3781, 3: -2469, 5: -2469, 7: 3781}  # circulant on Z/8
MP7_Y1_TOEP = [
    -10912, 3881, 5434, -682, 0, 682, -5434, -3881
]  # negacyclic Toeplitz (|a-b| = 0..7)
MP7_ALPHA = Fraction(1, 6000)
MP7_C_TIGHT = 5000
MP7_C_ANALYTIC = 250000

# 2. Exact Fejer-Riesz rational SOS certificates for OSP(2,6), nontrivial MP(3,10),
#    OSP(3,56), and MP(3,86) (Theorem 1 & Theorem 2(c))
OSP6_CERT = {
    "N": 6,
    "P_den": 1000,
    "p_int": [803, 254, 265, 161, -76, -415],
    "sq": {
        "r1": [0, 40664, 2248, 1840],
        "r2": [8, 17392, 184, 696],
        "r3": [0, 704, 60, 28],
        "r4": [0, 32048, 1280, 536],
        "r5": [0, 7960, 488, 16],
        "delta": [0, 5276, 368, 220],
    },
}

MP10_CERT = {
    "N": 10,
    "Q_den": 100,
    "a1_int": [29, 11, 5, -1, 0],
    "b2_int": [20, 10],
    "a3_int": [20, 10],
    "p1": {"N": 10, "P_den": 200, "p_int": [138, 74, 55, 46, 33, 25, 9, -4, -31, -74]},
    "p2": {"N": 10, "P_den": 200, "p_int": [168, 31, 32, 6, 15, -1, -11, 2, -17, 35]},
    "p3e": {"N": 5, "P_den": 100, "p_int": [76, 22, 13, 0, 0]},
    "sq1": {
        "r1": [0, 840, 232, 24], "r2": [0, 1464, 120, 48], "r3": [0, 344, 40, 8],
        "r4": [0, 904, 128, 80], "r5": [0, 372, 40, 4], "r6": [0, 1720, 40, 0],
        "r7": [0, 640, 100, 20], "r8": [8, 944, 168, 24], "r9": [0, 244, 20, 8],
        "delta": [0, 10608, 1080, 1544],
    },
    "sq2": {
        "r1": [0, 1464, 120, 48], "r2": [0, 1208, 144, 0], "r3": [0, 1720, 40, 0],
        "r4": [0, 2160, 232, 24], "r5": [0, 648, 136, 40], "r6": [0, 30, 10, 0],
        "r7": [0, 2376, 168, 80], "r8": [0, 1512, 184, 0], "r9": [0, 30, 10, 0],
        "delta": [0, 5868, 476, 0],
    },
    "sq3e": {
        "r1": [0, 452, 64, 40], "r2": [0, 122, 10, 4], "delta": [0, 8312, 284, 300],
    },
}

OSP56_CERT = {
    "N": 56,
    "Q_den": 10000,
    "a_int": [
        7926, 5217, 3760, 2835, 2197, 1605, 1175, 760, 410, 82, -195, -469, -698, -916,
        -1107, -1285, -1433, -1575, -1692, -1798, -1885, -1963, -2021, -2073, -2110, -2137, -2151, -2159,
    ],
    "p1": {
        "N": 56, "P_den": 100000,
        "p_int": [
            37202, 41709, 27330, 19401, 15397, 15242, 13158, 12820, 12087, 11831, 10875, 10774,
            10000, 9553, 8872, 8510, 7670, 7285, 6610, 6123, 5451, 5077, 4407, 3996, 3446, 3048,
            2425, 2134, 1520, 1163, 592, 291, -405, -637, -1325, -1631, -2376, -2595, -3509, -3785,
            -4709, -5121, -6330, -6633, -8177, -8740, -10429, -11034, -13516, -13884, -16734,
            -17638, -21239, -20210, -28814, -23075,
        ],
    },
    "p2": {
        "N": 56, "P_den": 100000,
        "p_int": [
            68287, 18784, 13660, 8720, 5143, 5346, 2339, 1915, 658, -64, -1469, -1598, -2875,
            -3284, -3948, -4292, -5107, -5083, -5603, -5714, -5969, -5885, -6143, -5817, -5821,
            -5611, -5470, -5038, -4991, -4499, -4306, -3985, -3808, -3301, -3331, -2926, -2851,
            -2575, -2600, -2057, -2306, -1923, -1815, -1415, -1658, -668, -876, -94, 442, 1860,
            1608, 5209, 6202, 9806, 22235, 58034,
        ],
    },
}

MP86_CERT = {
    "N": 86,
    "Q_den": 100000,
    "a1_int": [
        74577, 59474, 54363, 43761, 38523, 32396, 28053, 23434, 19601, 16093, 13139, 10021, 7576,
        4958, 3022, 705, -1000, -2904, -4353, -5996, -7308, -8667, -9763, -10973, -11924, -12956,
        -13713, -14642, -15286, -16057, -16565, -17228, -17663, -18177, -18499, -18924, -19172,
        -19480, -19605, -19850, -19893, -20035, -19961,
    ],
    "b2_int": [
        25018, 4060, -2101, -4904, -5267, -5163, -4413, -3737, -2885, -2225, -1540, -1054, -588,
        -299, -32, 85, 198, 187, 194, 107, 56,
    ],
    "a3_int": [
        -41486, 30073, -7505, -18052, -1712, -40425, 13388, -28361, 31681, -3871, 30970, 7039,
        5604, 1801, -23227, -2126, -29558, 6515, -10457, 17513, 12302,
    ],
    "p1": {
        "N": 86, "P_den": 1000000,
        "p_int": [
            376796, 264556, 172911, 226373, 164197, 163335, 151881, 146650, 135373, 128260, 120949,
            121590, 108158, 109708, 99649, 102292, 92018, 91935, 86183, 85585, 79448, 78030, 73494,
            73384, 66932, 67172, 61655, 62550, 56202, 56402, 51845, 51675, 46763, 46044, 42305,
            41891, 36921, 36773, 32311, 32680, 27104, 27327, 22811, 22772, 17755, 17166, 13295,
            12576, 7705, 7094, 2668, 2514, -3410, -3348, -8648, -8661, -14863, -15366, -20338,
            -21376, -27417, -28529, -33988, -34795, -42662, -42701, -50355, -50264, -60223, -60447,
            -68628, -70390, -80644, -83259, -91949, -94890, -110277, -110660, -128037, -126057,
            -158396, -153681, -186146, -189211, -260853, -306498,
        ],
    },
    "p2": {
        "N": 86, "P_den": 1000000,
        "p_int": [
            640726, 119987, 228684, 93612, 113692, 66219, 61831, 53963, 26063, 42493, 4950, 33264,
            -9225, 21841, -15541, 11008, -19479, 435, -20846, -8025, -22938, -14603, -24999, -19059,
            -27343, -22968, -29218, -25973, -30760, -29094, -31367, -31573, -32376, -33520, -32740,
            -34751, -33883, -35336, -34479, -35473, -35405, -35588, -35752, -35308, -35960, -35260,
            -35513, -34945, -34976, -34574, -33620, -33910, -32738, -32702, -31241, -31103, -30064,
            -29227, -27953, -27142, -25178, -25659, -20996, -23390, -16363, -21000, -10866, -16364,
            -6287, -10035, -317, -1541, 6397, 7419, 18172, 17606, 34674, 27980, 60606, 47303, 90578,
            82537, 132776, 186572, 159898, 581973,
        ],
    },
    "p3e": {
        "N": 43, "P_den": 1000000,
        "p_int": [
            683350, -43088, 88825, -20177, -74700, -20215, -136440, 10198, -94101, 66882, -7496,
            79893, 34477, 16899, 9632, -71126, -17294, -98651, 5125, -30792, 62992, 49605, 70373,
            62481, -7776, -11940, -95213, -65994, -78813, -29075, 62155, 49663, 189378, 31133,
            164309, -122364, 27149, -239367, -35004, -129193, 33777, 159652, -486603,
        ],
    },
}


# ---------------------------------------------------------------------------
# Verification Section 1: Exact Dual SDP Certificate for Q_E(MP_7) = 3
# ---------------------------------------------------------------------------


def verify_mp7_dual_certificate():
    N = 8
    Q = MP7_Q_DENOM

    # Build W, Y2, Y1 scaled by Q
    W_int = [[MP7_W_LAGS.get((a - b) % N, 0) for b in range(N)] for a in range(N)]
    Y2_int = [[W_int[a][b] - (1 if a == b else 0) for b in range(N)] for a in range(N)]
    Y1_int = [[MP7_Y1_TOEP[abs(a - b)] for b in range(N)] for a in range(N)]

    # Verify parity support and exact L1 norm of W
    for a in range(N):
        for b in range(N):
            if (a + b) % 2 == 0:
                assert W_int[a][b] == 0
    sum_abs_W = sum(abs(W_int[a][b]) for a in range(N) for b in range(N))
    assert sum_abs_W == Q, f"sum|Q*W| = {sum_abs_W} != {Q}"

    # Verify W - Y2 == (1/Q) I_8 >> 0
    for a in range(N):
        for b in range(N):
            assert W_int[a][b] - Y2_int[a][b] == (1 if a == b else 0)

    # Build D_i matrices (i = 0..7) and signed cyclic shift S
    D_int = []
    for i in range(N):
        s = [1] * N if i == 0 else [1 if j < i else -1 for j in range(N)]
        D_int.append([[s[a] * s[b] for b in range(N)] for a in range(N)])

    S = [[0] * N for _ in range(N)]
    for j in range(N - 1):
        S[j + 1][j] = 1
    S[0][N - 1] = -1

    def conj_S(M):
        # Compute S M S^T
        tmp = [[sum(S[a][k] * M[k][b] for k in range(N)) for b in range(N)] for a in range(N)]
        return [[sum(tmp[a][k] * S[b][k] for k in range(N)) for b in range(N)] for a in range(N)]

    # Verify signed cyclic shift identities for ALL i = 0..7
    assert conj_S(Y1_int) == Y1_int, "Y1 not negacyclic"
    for i in range(N):
        assert conj_S(D_int[i]) == D_int[(i + 1) % N]
        DiY2 = [[D_int[i][a][b] * Y2_int[a][b] for b in range(N)] for a in range(N)]
        Di1Y2 = [[D_int[(i + 1) % N][a][b] * Y2_int[a][b] for b in range(N)] for a in range(N)]
        assert conj_S(DiY2) == Di1Y2

    # Verify exact inner products <Q*Y1, D_i> == 20 (so <Y1, D_i> == 1/5000) for ALL i = 0..7
    for i in range(N):
        ip = sum(Y1_int[a][b] * D_int[i][a][b] for a in range(N) for b in range(N))
        assert ip == 20, f"<Q*Y1, D_{i}> = {ip} != 20"

    # Verify centrosymmetric 4x4 block-diagonalization of Q*(Y2 - Y1)
    M_int = [[Y2_int[a][b] - Y1_int[a][b] for b in range(N)] for a in range(N)]
    h = 4
    A_blk = [[M_int[a][b] for b in range(h)] for a in range(h)]
    B_blk = [[M_int[a][h + b] for b in range(h)] for a in range(h)]
    for a in range(h):
        for b in range(h):
            assert M_int[h + a][h + b] == A_blk[h - 1 - a][h - 1 - b]
            assert M_int[h + a][b] == B_blk[h - 1 - a][h - 1 - b]
    P_blk = [[A_blk[a][b] + B_blk[a][h - 1 - b] for b in range(h)] for a in range(h)]
    Q_blk = [[A_blk[a][b] - B_blk[a][h - 1 - b] for b in range(h)] for a in range(h)]
    minors_P = exact_bareiss_minors(P_blk)
    minors_Q = exact_bareiss_minors(Q_blk)
    assert minors_P == [18573, 115674924, 492461488576, 427720893509]
    assert minors_Q == [3249, 15062282, 115409146918, 485662580797]

    # Direct full 8x8 Bareiss check on all 8 matrices (D_i o Y2 - Y1)
    for i in range(N):
        mat_i = [[D_int[i][a][b] * Y2_int[a][b] - Y1_int[a][b] for b in range(N)] for a in range(N)]
        exact_bareiss_minors(mat_i)

    # Verify Y0 = (alpha / 64) J_8 - C (I_8 - J_8 / 8) for both tight C=5000 and analytic C=250000
    Y1_frac = [[Fraction(Y1_int[a][b], Q) for b in range(N)] for a in range(N)]
    # Verify Frobenius norm bound ||Y1||_F^2 < 1 used in the 3-line analytic proof
    frob_sq = sum(Y1_frac[a][b] * Y1_frac[a][b] for a in range(N) for b in range(N))
    assert frob_sq < Fraction(1, 1), f"||Y1||_F^2 = {frob_sq} >= 1"
    for C_val in (MP7_C_TIGHT, MP7_C_ANALYTIC):
        Y0_frac = [
            [
                MP7_ALPHA * Fraction(1, N * N)
                - Fraction(C_val, 1) * (Fraction(1 if a == b else 0, 1) - Fraction(1, N))
                for b in range(N)
            ]
            for a in range(N)
        ]
        assert sum(Y0_frac[a][b] for a in range(N) for b in range(N)) == MP7_ALPHA
        for i in range(N):
            mat_i = [[D_int[i][a][b] * Y1_frac[a][b] - Y0_frac[a][b] for b in range(N)] for a in range(N)]
            exact_bareiss_pd_frac(mat_i)

    # Sharpness check: verify BVD99's exact 2-query primal algorithm on MP_6 (M=6, N=7) gives exact error 0!
    # Query 1: Deutsch parity on bits x_2 and x_5 (indices 2 and 5 in 1..6):
    #   j in {0,1,5,6} -> x_2 ^ x_5 = 0 -> residual active bits {1, 6}, parity x_1 ^ x_6 (1 Deutsch query!)
    #   j in {2,3,4}   -> x_2 ^ x_5 = 1 -> residual active bits {3, 4}, parity x_3 ^ x_4 (1 Deutsch query!)
    for j in range(7):
        x = [0] + [1 if idx <= j else 0 for idx in range(1, 7)]
        q1_bit = x[2] ^ x[5]
        out = (x[3] ^ x[4]) if q1_bit == 1 else (x[1] ^ x[6])
        assert out == (j % 2), f"BVD99 MP_6 failed at j={j}"

    print("[PASS] Check 1: Q_E(MP_7)=3 exact 6-integer dual certificate (17 PD checks + 4x4 minors + MP_6 sharpness)")


# ---------------------------------------------------------------------------
# Verification Sections 2 & 3: Exact Fejer-Riesz SOS + Q[T] Householder Lifting
# ---------------------------------------------------------------------------


def verify_fejer_riesz_sos(q_rat, p_int, P_den):
    """
    Verify over Q that R(z) = Q(z) - P_tilde(z) P_tilde(z^{-1}) satisfies
    rho_0 > 2 * sum_{r=1}^{N-1} |rho_r|, returning (rhos, delta).
    """
    N = len(q_rat)
    assert len(p_int) == N
    P2 = P_den * P_den
    rhos = []
    for r in range(N):
        ac = sum(p_int[j] * p_int[j + r] for j in range(N - r))
        rhos.append(q_rat[r] - Fraction(ac, P2))
    tail = 2 * sum(abs(rhos[r]) for r in range(1, N))
    delta = rhos[0] - tail
    assert delta > 0, f"Fejer-Riesz SOS margin <= 0: {delta}"
    return rhos, delta


def build_sos_rows_from_fejer_riesz(q_rat, p_int, P_den, sq_witnesses):
    """
    Construct exact rational matrix rows R_rows (W x N) representing polynomial rows P_w(z)
    such that sum_w P_w(z) P_w(z^{-1}) == (1/2) Q(z) identically in Q[z, z^{-1}],
    using the exact identity:
      (1/2) Q(z) = (1/2)|P_tilde(z)|^2 + sum_{r=1}^{N-1} (|rho_r|/2)|1 + sgn(rho_r) z^r|^2 + (delta/2)|1|^2
    and verifying every embedded 4-square witness exactly over Z!
    """
    N = len(q_rat)
    rhos, delta = verify_fejer_riesz_sos(q_rat, p_int, P_den)

    def unpack_4sq(val, witness_key):
        assert val > 0
        w = sq_witnesses[witness_key]
        assert len(w) == 4
        assert sum(v * v for v in w) == val.numerator * val.denominator
        return [Fraction(v, val.denominator) for v in w if v != 0]

    rows = []
    # (1/2) |P_tilde(z)|^2 = (1/2)^2 |P_tilde|^2 + (1/2)^2 |P_tilde|^2
    p_rat = [Fraction(v, 2 * P_den) for v in p_int]
    rows.append(p_rat[:])
    rows.append(p_rat[:])

    # Residual rank-1 squares (|rho_r|/2) |1 + sgn(rho_r) z^r|^2
    for r in range(1, N):
        if rhos[r] == 0:
            continue
        sgn = 1 if rhos[r] > 0 else -1
        coeffs = unpack_4sq(abs(rhos[r]) * Fraction(1, 2), f"r{r}")
        for c in coeffs:
            row = [Fraction(0, 1)] * N
            row[0] = c
            row[r] = sgn * c
            rows.append(row)

    # Constant residual (delta/2) |1|^2
    for c in unpack_4sq(delta * Fraction(1, 2), "delta"):
        row = [Fraction(0, 1)] * N
        row[0] = c
        rows.append(row)

    # Verify exact polynomial identity: sum_w P_w(z) P_w(z^{-1}) == (1/2) Q(z) for all lags r=0..N-1!
    for r in range(N):
        lhs = sum(row[j] * row[j + r] for row in rows for j in range(N - r))
        assert lhs == q_rat[r] * Fraction(1, 2), f"SOS identity mismatch at r={r}"
    return rows


def build_V_ring_pure(Phi, Psi, N, W, ell):
    """
    Pure-stdlib construction of the exact symmetric rational orthogonal transition
    matrix V_ell in O(2NW, Q) via Extended Euclidean inversion in Q[T]/(T^N - (-1)^ell).
    """
    sgn = 1 if (ell % 2 == 0) else -1
    mod_poly = [Fraction(-sgn, 1)] + [Fraction(0, 1)] * (N - 1) + [Fraction(1, 1)]

    def vec_poly(vec):
        return poly_trim(vec[:N])

    def rev_poly(vec):
        out = [Fraction(0, 1)] * N
        out[0] = vec[0]
        for x in range(1, N):
            out[N - x] = sgn * vec[x]
        return poly_trim(out)

    u_p = [vec_poly([Phi[x][w] for x in range(N)]) for w in range(W)]
    v_p = [vec_poly([Psi[x][w] for x in range(N)]) for w in range(W)]
    u_r = [rev_poly([Phi[x][w] for x in range(N)]) for w in range(W)]
    v_r = [rev_poly([Psi[x][w] for x in range(N)]) for w in range(W)]

    su = []
    sv = []
    uv = []
    for w in range(W):
        su = poly_add(su, poly_mul_mod_tn(u_p[w], u_r[w], N, sgn))
        sv = poly_add(sv, poly_mul_mod_tn(v_p[w], v_r[w], N, sgn))
        uv = poly_add(uv, poly_mul_mod_tn(u_p[w], v_r[w], N, sgn))
    assert su == sv, f"Ring norm matching failed at step {ell}"
    assert uv == [], f"Parity-clock orthogonality failed at step {ell}"

    r_poly, _, g = poly_gcdex(su, mod_poly)
    assert g == [Fraction(1, 1)], f"su not invertible mod T^{N}-({sgn})"
    r_poly = poly_mod_tn(r_poly, N, sgn)
    assert poly_mul_mod_tn(r_poly, su, N, sgn) == [Fraction(1, 1)]

    d_p = [poly_sub(u_p[w], v_p[w]) for w in range(W)]
    d_r = [poly_sub(u_r[w], v_r[w]) for w in range(W)]
    dd = []
    for w in range(W):
        dd = poly_add(dd, poly_mul_mod_tn(d_p[w], d_r[w], N, sgn))
    # Exact algebraic involution identity r(T) d(T^{-1})^T d(T) == 2 mod (T^N - sgn)
    assert poly_mul_mod_tn(r_poly, dd, N, sgn) == [Fraction(2, 1)]

    # Reconstruct circulant blocks C[0..2N-1] (W x W Fraction matrices)
    C = [[[Fraction(0, 1)] * W for _ in range(W)] for _ in range(2 * N)]
    half = Fraction(1, 2)
    for a in range(W):
        if not d_p[a]:
            continue
        rd_a = poly_mul_mod_tn(r_poly, d_p[a], N, sgn)
        for b in range(W):
            if not d_r[b]:
                continue
            prod = poly_mul_mod_tn(rd_a, d_r[b], N, sgn)
            for deg, val in enumerate(prod):
                if val != 0:
                    hv = val * half
                    C[deg][a][b] -= hv
                    C[deg + N][a][b] -= sgn * hv
    for a in range(W):
        C[0][a][a] += Fraction(1, 1)

    # Verify exact symmetry C[d][a][b] == C[-d][b][a]
    for d in range(2 * N):
        dm = (-d) % (2 * N)
        for a in range(W):
            for b in range(W):
                assert C[d][a][b] == C[dm][b][a]
    return C


def apply_F_pure(psi, j, N, W):
    out = [[Fraction(0, 1)] * W for _ in range(2 * N)]
    for x in range(2 * N):
        sgn = (-1 if x < j else 1) if x < N else (1 if (x - N) < j else -1)
        for w in range(W):
            out[x][w] = sgn * psi[x][w]
    return out


def apply_V_pure(C, psi, N, W):
    """Exact matrix-vector product over Q using LCM-cleared arbitrary-precision Python ints."""
    lcmC = 1
    for d in range(2 * N):
        for a in range(W):
            for b in range(W):
                lcmC = math.lcm(lcmC, C[d][a][b].denominator)
    lcmP = 1
    for y in range(2 * N):
        for b in range(W):
            lcmP = math.lcm(lcmP, psi[y][b].denominator)
    C_int = [
        [[C[d][a][b].numerator * (lcmC // C[d][a][b].denominator) for b in range(W)] for a in range(W)]
        for d in range(2 * N)
    ]
    psi_int = [
        [psi[y][b].numerator * (lcmP // psi[y][b].denominator) for b in range(W)]
        for y in range(2 * N)
    ]
    scale = lcmC * lcmP
    out = []
    for x in range(2 * N):
        row_acc = [0] * W
        for y in range(2 * N):
            Cd = C_int[(x - y) % (2 * N)]
            py = psi_int[y]
            nz = [b for b in range(W) if py[b] != 0]
            if not nz:
                continue
            for a in range(W):
                Cda = Cd[a]
                s = 0
                for b in nz:
                    s += Cda[b] * py[b]
                row_acc[a] += s
        out.append([Fraction(v, scale) for v in row_acc])
    return out


def verify_V_involutive_int(C, N, W):
    """Direct exact integer matrix check sum_k C[d-k] C[k] == delta_{d,0} I."""
    lcm = 1
    for d in range(2 * N):
        for a in range(W):
            for b in range(W):
                lcm = math.lcm(lcm, C[d][a][b].denominator)
    C_int = [
        [[C[d][a][b].numerator * (lcm // C[d][a][b].denominator) for b in range(W)] for a in range(W)]
        for d in range(2 * N)
    ]
    lcm2 = lcm * lcm
    for d in range(2 * N):
        for a in range(W):
            for b in range(W):
                acc = 0
                for k in range(2 * N):
                    rowA = C_int[(d - k) % (2 * N)][a]
                    Ck = C_int[k]
                    for m in range(W):
                        if rowA[m] != 0 and Ck[m][b] != 0:
                            acc += rowA[m] * Ck[m][b]
                target = lcm2 if (d == 0 and a == b) else 0
                assert acc == target, f"V^2 != I at d={d}, ({a},{b})"


def build_V_rank1_pure(Phi, Psi, N, W, ell):
    """
    Pure-stdlib construction of the rank-1 Householder reflection data
    (d_p, d_r, r_poly, sgn) over Q[T]/(T^N - (-1)^ell), verifying:
      1. su == sv (exact norm matching at all roots of z^N = (-1)^ell),
      2. uv == 0  (exact parity-clock orthogonality),
      3. r_poly * su == 1 and r_poly(T^{-1}) == r_poly(T) (symmetry V^T = V),
      4. r_poly * (d_r^T d_p) == 2 (exact involution V^2 = I).
    """
    sgn = 1 if (ell % 2 == 0) else -1
    mod_poly = [Fraction(-sgn, 1)] + [Fraction(0, 1)] * (N - 1) + [Fraction(1, 1)]

    def vec_poly(vec):
        return poly_trim(vec[:N])

    def rev_poly(vec):
        out = [Fraction(0, 1)] * N
        out[0] = vec[0]
        for x in range(1, N):
            out[N - x] = sgn * vec[x]
        return poly_trim(out)

    u_p = [vec_poly([Phi[x][w] for x in range(N)]) for w in range(W)]
    v_p = [vec_poly([Psi[x][w] for x in range(N)]) for w in range(W)]
    u_r = [rev_poly([Phi[x][w] for x in range(N)]) for w in range(W)]
    v_r = [rev_poly([Psi[x][w] for x in range(N)]) for w in range(W)]

    su = []
    sv = []
    uv = []
    for w in range(W):
        su = poly_add(su, poly_mul_mod_tn(u_p[w], u_r[w], N, sgn))
        sv = poly_add(sv, poly_mul_mod_tn(v_p[w], v_r[w], N, sgn))
        uv = poly_add(uv, poly_mul_mod_tn(u_p[w], v_r[w], N, sgn))
    assert su == sv, f"Ring norm matching failed at step {ell}"
    assert uv == [], f"Parity-clock orthogonality failed at step {ell}"

    r_poly, _, g = poly_gcdex(su, mod_poly)
    assert g == [Fraction(1, 1)], f"su not invertible mod T^{N}-({sgn})"
    r_poly = poly_mod_tn(r_poly, N, sgn)
    assert poly_mul_mod_tn(r_poly, su, N, sgn) == [Fraction(1, 1)]

    # Verify r_poly is reversal-symmetric: r_poly(T^{-1}) == r_poly(T) mod (T^N - sgn)
    r_padded = r_poly + [Fraction(0, 1)] * (N - len(r_poly))
    r_rev = rev_poly(r_padded)
    assert r_rev == r_poly, f"r_poly not symmetric at step {ell}"

    d_p = [poly_sub(u_p[w], v_p[w]) for w in range(W)]
    d_r = [poly_sub(u_r[w], v_r[w]) for w in range(W)]
    dd = []
    for w in range(W):
        dd = poly_add(dd, poly_mul_mod_tn(d_p[w], d_r[w], N, sgn))
    assert poly_mul_mod_tn(r_poly, dd, N, sgn) == [Fraction(2, 1)]
    return (d_p, d_r, r_poly, sgn)


def apply_V_rank1_pure(V_data, psi, N, W):
    """Exact O(W) application of V_ell in Q[T]/(T^N - sgn) (identical to dense V_ell)."""
    d_p, d_r, r_poly, sgn = V_data
    half = Fraction(1, 2)
    # Split psi = psi_in (sgn-eigenspace) + psi_out (-sgn-eigenspace)
    psi_in = [[(psi[x][w] + sgn * psi[x + N][w]) * half for w in range(W)] for x in range(N)]
    psi_out = [[(psi[x][w] - sgn * psi[x + N][w]) * half for w in range(W)] for x in range(N)]

    # Compute scalar polynomial alpha(T) = sum_w d_r[w](T) * psi_in[w](T) mod (T^N - sgn)
    alpha = []
    for w in range(W):
        if not d_r[w]:
            continue
        pw = poly_trim([psi_in[x][w] for x in range(N)])
        if pw:
            alpha = poly_add(alpha, poly_mul_mod_tn(d_r[w], pw, N, sgn))
    beta = poly_mul_mod_tn(r_poly, alpha, N, sgn)

    out = [[Fraction(0, 1)] * W for _ in range(2 * N)]
    for w in range(W):
        sub = poly_mul_mod_tn(beta, d_p[w], N, sgn) if (beta and d_p[w]) else []
        for x in range(N):
            delta_xw = sub[x] if x < len(sub) else Fraction(0, 1)
            new_in = psi_in[x][w] - delta_xw
            o_val = psi_out[x][w]
            out[x][w] = new_in + o_val
            out[x + N][w] = sgn * new_in - sgn * o_val
    return out


def verify_end_to_end_osp_n6():
    N = 6
    q1 = [Fraction(1, 1)] + [Fraction(1, 2) * (Fraction(1, 1) - Fraction(2 * r, N)) for r in range(1, N)]
    # Exact 4-square rows for Q0 (1/12 = (1/6)^2 + (1/6)^2 + (1/6)^2), Q1, Q2 (1/2 = (1/2)^2 + (1/2)^2)
    R0 = [[Fraction(1, 6)] * N for _ in range(3)]
    R1 = build_sos_rows_from_fejer_riesz(q1, OSP6_CERT["p_int"], OSP6_CERT["P_den"], OSP6_CERT["sq"])
    R2 = [[Fraction(1, 2) if a == N - 1 else Fraction(0, 1) for a in range(N)] for _ in range(2)]

    W_half = max(len(R0), len(R1), len(R2))
    W = 2 * W_half

    def mk_state(R_rows, ell):
        psi = [[Fraction(0, 1)] * W for _ in range(2 * N)]
        off = (ell % 2) * W_half
        sign = 1 if (ell % 2 == 0) else -1
        for x in range(N):
            a = N - 1 - x
            for r_idx, row in enumerate(R_rows):
                psi[x][off + r_idx] = row[a]
                psi[x + N][off + r_idx] = sign * row[a]
        assert sum(v * v for x in range(2 * N) for v in psi[x]) == Fraction(1, 1)
        return psi

    Psi0, Psi1, Psi2 = mk_state(R0, 0), mk_state(R1, 1), mk_state(R2, 2)
    Phi1, Phi2 = apply_F_pure(Psi0, 0, N, W), apply_F_pure(Psi1, 0, N, W)
    C1 = build_V_ring_pure(Phi1, Psi1, N, W, 1)
    C2 = build_V_ring_pure(Phi2, Psi2, N, W, 2)
    V1_r1 = build_V_rank1_pure(Phi1, Psi1, N, W, 1)
    V2_r1 = build_V_rank1_pure(Phi2, Psi2, N, W, 2)

    # Full exact integer matrix verification of V1^2 = I and V2^2 = I
    verify_V_involutive_int(C1, N, W)
    verify_V_involutive_int(C2, N, W)

    # Exact simulation on ALL 6 inputs j = 0..5 (verifying dense matrix == rank-1 operator bit-for-bit!)
    for j in range(N):
        s_dense = apply_V_pure(C2, apply_F_pure(apply_V_pure(C1, apply_F_pure(Psi0, j, N, W), N, W), j, N, W), N, W)
        s_r1 = apply_V_rank1_pure(
            V2_r1, apply_F_pure(apply_V_rank1_pure(V1_r1, apply_F_pure(Psi0, j, N, W), N, W), j, N, W), N, W
        )
        assert s_dense == s_r1, f"Dense vs rank-1 mismatch at j={j}"
        probs = [sum(v * v for v in s_dense[x]) for x in range(2 * N)]
        assert probs[j] == Fraction(1, 2) and probs[j + N] == Fraction(1, 2)
        assert sum(probs) == Fraction(1, 1)
    print(f"[PASS] Check 2: OSP(k=2, N=6) end-to-end exact rational V1,V2 in O({2*N*W}, Q) verified on all j=0..5")


def verify_end_to_end_mp_n10():
    c = MP10_CERT
    N = c["N"]
    M = N // 2
    Q_den = c["Q_den"]
    a1_r = [Fraction(v, Q_den) for v in c["a1_int"]]
    b2_map = {2: Fraction(c["b2_int"][0], Q_den), 4: Fraction(c["b2_int"][1], Q_den)}
    a3_map = {2: Fraction(c["a3_int"][0], Q_den), 4: Fraction(c["a3_int"][1], Q_den)}

    q1 = [Fraction(1, 1)] + [Fraction(0, 1)] * (N - 1)
    q2 = [Fraction(1, 1)] + [Fraction(0, 1)] * (N - 1)
    q3e = [Fraction(1, 1)] + [Fraction(0, 1)] * (M - 1)
    half = Fraction(1, 2)
    for idx, r in enumerate(range(1, N // 2 + 1)):
        a1 = a1_r[idx]
        b0 = Fraction(N - 2 * r, N)
        b2 = b2_map.get(r, Fraction(0, 1))
        if r == N - r:
            q1[r] = q2[r] = a1 * half
        else:
            q1[r] = (a1 + b0) * half
            q1[N - r] = (a1 - b0) * half
            q2[r] = (a1 + b2) * half
            q2[N - r] = (a1 - b2) * half
    for r in (2, 4):
        d = r // 2
        q3e[d] = (a3_map[r] + b2_map[r]) * half
        q3e[M - d] = (a3_map[r] - b2_map[r]) * half

    # Verify Q3_even is genuinely non-constant!
    assert q3e[1] != 0 and q3e[2] != 0

    # 1/(2*10) = 1/20 = (1/10)^2 + (1/5)^2
    R0 = [[Fraction(1, 10)] * N, [Fraction(1, 5)] * N]
    R1 = build_sos_rows_from_fejer_riesz(q1, c["p1"]["p_int"], c["p1"]["P_den"], c["sq1"])
    R2 = build_sos_rows_from_fejer_riesz(q2, c["p2"]["p_int"], c["p2"]["P_den"], c["sq2"])
    R3e = build_sos_rows_from_fejer_riesz(q3e, c["p3e"]["p_int"], c["p3e"]["P_den"], c["sq3e"])

    # Embed R3e onto EVEN positions x = 2m (stored at col a = N - 1 - 2m)
    R3 = []
    for row in R3e:
        full_row = [Fraction(0, 1)] * N
        for m_idx in range(M):
            full_row[N - 1 - 2 * m_idx] = row[M - 1 - m_idx]
        R3.append(full_row)

    W_half = max(len(R0), len(R1), len(R2), len(R3))
    W = 2 * W_half

    def mk_state(R_rows, ell):
        psi = [[Fraction(0, 1)] * W for _ in range(2 * N)]
        off = (ell % 2) * W_half
        sign = 1 if (ell % 2 == 0) else -1
        for x in range(N):
            a = N - 1 - x
            for r_idx, row in enumerate(R_rows):
                psi[x][off + r_idx] = row[a]
                psi[x + N][off + r_idx] = sign * row[a]
        assert sum(v * v for x in range(2 * N) for v in psi[x]) == Fraction(1, 1)
        return psi

    Psi0, Psi1, Psi2, Psi3 = mk_state(R0, 0), mk_state(R1, 1), mk_state(R2, 2), mk_state(R3, 3)
    assert all(Psi3[x][w] == 0 for x in range(1, 2 * N, 2) for w in range(W))
    nonzero_even_positions = [x for x in range(0, N, 2) if any(Psi3[x][w] != 0 for w in range(W))]
    assert len(nonzero_even_positions) >= 3

    V1 = build_V_rank1_pure(apply_F_pure(Psi0, 0, N, W), Psi1, N, W, 1)
    V2 = build_V_rank1_pure(apply_F_pure(Psi1, 0, N, W), Psi2, N, W, 2)
    V3 = build_V_rank1_pure(apply_F_pure(Psi2, 0, N, W), Psi3, N, W, 3)

    # Verify V_ell^2(psi) == psi on test vectors and exact parity measurement on ALL 10 inputs j = 0..9
    for j in range(N):
        s0 = apply_F_pure(Psi0, j, N, W)
        s1 = apply_V_rank1_pure(V1, s0, N, W)
        assert apply_V_rank1_pure(V1, s1, N, W) == s0  # direct V1^2 = I check
        s1f = apply_F_pure(s1, j, N, W)
        s2 = apply_V_rank1_pure(V2, s1f, N, W)
        assert apply_V_rank1_pure(V2, s2, N, W) == s1f  # direct V2^2 = I check
        s2f = apply_F_pure(s2, j, N, W)
        s3 = apply_V_rank1_pure(V3, s2f, N, W)
        assert apply_V_rank1_pure(V3, s3, N, W) == s2f  # direct V3^2 = I check
        p_even = sum(v * v for x in range(0, 2 * N, 2) for v in s3[x])
        p_odd = sum(v * v for x in range(1, 2 * N, 2) for v in s3[x])
        if j % 2 == 0:
            assert p_even == Fraction(1, 1) and p_odd == Fraction(0, 1)
        else:
            assert p_even == Fraction(0, 1) and p_odd == Fraction(1, 1)
    print(f"[PASS] Check 3: MP(k=3, N=10) nontrivial even-support V1,V2,V3 in O({2*N*W}, Q) verified on all j=0..9")


# ---------------------------------------------------------------------------
# Verification Section 4: Exact Rational SOS Certificates for OSP(3,56) & MP(3,86)
# ---------------------------------------------------------------------------


def verify_k3_large_certificates():
    half = Fraction(1, 2)

    # (a) OSP(k=3, N=56)
    c56 = OSP56_CERT
    N = c56["N"]
    Q_den = c56["Q_den"]
    a_r = [Fraction(v, Q_den) for v in c56["a_int"]]
    q1 = [Fraction(1, 1)] + [Fraction(0, 1)] * (N - 1)
    q2 = [Fraction(1, 1)] + [Fraction(0, 1)] * (N - 1)
    for idx, r in enumerate(range(1, N // 2 + 1)):
        a1 = a_r[idx]
        b0 = Fraction(N - 2 * r, N)
        if r == N - r:
            q1[r] = q2[r] = a1 * half
        else:
            q1[r] = (a1 + b0) * half
            q1[N - r] = (a1 - b0) * half
            q2[r] = q2[N - r] = a1 * half
    # Verify exact matching constraints of Proposition (FGSS99)
    for r in range(1, N):
        assert q1[r] - q1[N - r] == Fraction(N - 2 * r, N)
        assert q2[r] + q2[N - r] == q1[r] + q1[N - r]
        assert q2[r] - q2[N - r] == 0
    _, d1_56 = verify_fejer_riesz_sos(q1, c56["p1"]["p_int"], c56["p1"]["P_den"])
    _, d2_56 = verify_fejer_riesz_sos(q2, c56["p2"]["p_int"], c56["p2"]["P_den"])

    # (b) Direct even-support Monotone Parity MP(k=3, N=86)
    c86 = MP86_CERT
    N = c86["N"]
    M = N // 2
    Q_den = c86["Q_den"]
    a1_r = [Fraction(v, Q_den) for v in c86["a1_int"]]
    b2_map = {2 * (i + 1): Fraction(v, Q_den) for i, v in enumerate(c86["b2_int"])}
    a3_map = {2 * (i + 1): Fraction(v, Q_den) for i, v in enumerate(c86["a3_int"])}
    q1 = [Fraction(1, 1)] + [Fraction(0, 1)] * (N - 1)
    q2 = [Fraction(1, 1)] + [Fraction(0, 1)] * (N - 1)
    q3e = [Fraction(1, 1)] + [Fraction(0, 1)] * (M - 1)
    for idx, r in enumerate(range(1, N // 2 + 1)):
        a1 = a1_r[idx]
        b0 = Fraction(N - 2 * r, N)
        b2 = b2_map.get(r, Fraction(0, 1))
        if r == N - r:
            q1[r] = q2[r] = a1 * half
        else:
            q1[r] = (a1 + b0) * half
            q1[N - r] = (a1 - b0) * half
            q2[r] = (a1 + b2) * half
            q2[N - r] = (a1 - b2) * half
    for r in range(2, N // 2 + 1, 2):
        d = r // 2
        a3 = a3_map[r]
        b2 = b2_map.get(r, Fraction(0, 1))
        if d == M - d:
            q3e[d] = a3 * half
        else:
            q3e[d] = (a3 + b2) * half
            q3e[M - d] = (a3 - b2) * half

    # Verify exact matching constraints for even-support k=3 Monotone Parity
    for r in range(1, N):
        assert q1[r] - q1[N - r] == Fraction(N - 2 * r, N)
        assert q2[r] + q2[N - r] == q1[r] + q1[N - r]
        if r % 2 == 1:
            assert q2[r] - q2[N - r] == 0
        else:
            d = r // 2
            assert q2[r] - q2[N - r] == q3e[d] - q3e[M - d]

    _, d1_86 = verify_fejer_riesz_sos(q1, c86["p1"]["p_int"], c86["p1"]["P_den"])
    _, d2_86 = verify_fejer_riesz_sos(q2, c86["p2"]["p_int"], c86["p2"]["P_den"])
    _, d3_86 = verify_fejer_riesz_sos(q3e, c86["p3e"]["p_int"], c86["p3e"]["P_den"])
    assert d1_56 > 0 and d2_56 > 0 and d1_86 > 0 and d2_86 > 0 and d3_86 > 0
    print("[PASS] Check 4: OSP(3,56) and MP(3,86) exact Fejer-Riesz rational SOS certificates verified over Q")


# ---------------------------------------------------------------------------
# Verification Section 5: Supporting Lemmas & Exhaustive Algebraic Checks
# ---------------------------------------------------------------------------


def verify_supporting_lemmas():
    # 5(a) Exact Taylor check of W_0(N) > (N/2) ln N for all N = 2..120
    # Equivalent to exp(2 W_0(N) / N) > N, certified via partial sum sum_{m=0}^K x^m / m! > N (since x > 0)
    def exp_lower_bound(x_frac, K):
        total = Fraction(0, 1)
        term = Fraction(1, 1)
        for m in range(K + 1):
            total += term
            term = term * x_frac * Fraction(1, m + 1)
        return total

    # Analytic proof inequalities: 1 - ln 2 > 0 (exp(1) > 2) and 5/3 - ln 5 > 0 (exp(5/3) > 5)
    assert exp_lower_bound(Fraction(1, 1), 6) > Fraction(2, 1)
    assert exp_lower_bound(Fraction(5, 3), 12) > Fraction(5, 1)
    # Direct check for N = 2..120
    for N in range(2, 121):
        W0 = sum(Fraction(N - d, d) for d in range(1, N, 2))
        x = W0 * Fraction(2, N)
        assert exp_lower_bound(x, 18) > Fraction(N, 1), f"Failed W0 > (N/2) ln N at N={N}"

    # 5(b) Exact k=1 MP_3 lower bound: eps*(3, 1) = 1/2!
    # Dual identity (holds for EVERY probability vector p0+p1+p2+p3=1):
    #   G[0,1] + G[1,2] + G[2,3] - G[0,3] = (1-2p1)+(1-2p2)+(1-2p3)+(2(p1+p2+p3)-1) = 2,
    #   hence max_{a+b odd} |G[a,b]| >= 2/4 = 1/2!
    # Primal tightness at p_opt = (1/4, 1/4, 1/4, 1/4):
    p_opt = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    max_odd = Fraction(0, 1)
    for a in range(4):
        for b in range(a + 1, 4):
            if (a + b) % 2 == 1:
                g_ab = sum(
                    p_opt[i] * (1 if (i == 0 or (i <= a) == (i <= b)) else -1)
                    for i in range(4)
                )
                if abs(g_ab) > max_odd:
                    max_odd = abs(g_ab)
    assert max_odd == Fraction(1, 2)
    # Also verify dual sum == 2 on every basis vector p = e_i (i=0..3) => holds for all affine combinations!
    for i in range(4):
        s = [1] * 4 if i == 0 else [1 if j < i else -1 for j in range(4)]
        val = s[0] * s[1] + s[1] * s[2] + s[2] * s[3] - s[0] * s[3]
        assert val == 2, f"Dual identity failed at i={i}: {val}"

    # 5(c) Exhaustive verification of Census + 1-Query Bernstein-Vazirani and rational (H otimes H)
    # for ALL M in {1, 2, 3, 4} and ALL 2^M answer vectors a in {0, 1}^M!
    HH = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2)],
        [Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2)],
        [Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(1, 2)],
    ]
    # Check (H otimes H)^T == (H otimes H) and (H otimes H)^2 == I_4
    for r in range(4):
        for c in range(4):
            assert HH[r][c] == HH[c][r]
            ip = sum(HH[r][k] * HH[k][c] for k in range(4))
            assert ip == Fraction(1 if r == c else 0, 1)

    for M in (1, 2, 3, 4):
        M_pad = M if (M % 2 == 1) else (M + 1)  # M_pad + 1 is even!
        dim = int_pow(2, M_pad + 1)
        for a_tuple in itertools.product((0, 1), repeat=M):
            S_star = {i for i in range(M) if a_tuple[i] == 1}
            w = len(S_star)
            # Verify Census-unique NP predicate Phi_{z,w}(y) == <a, y> mod 2 for EVERY y in {0,1}^{M_pad}
            # Initial state: |0^{M_pad}, 1> -> apply (H otimes H)^{\otimes (M_pad+1)/2}
            state = [Fraction(0, 1)] * dim
            state[1] = Fraction(1, 1)  # LSB is target qubit b = 1

            def apply_HH_all(st):
                cur = st[:]
                n_pairs = (M_pad + 1) // 2
                for p_idx in range(n_pairs):
                    b0 = 2 * p_idx
                    b1 = 2 * p_idx + 1
                    nxt = [Fraction(0, 1)] * dim
                    for idx in range(dim):
                        if cur[idx] == 0:
                            continue
                        v0 = (idx >> b0) & 1
                        v1 = (idx >> b1) & 1
                        code_in = (v1 << 1) | v0
                        base_idx = idx & ~((1 << b0) | (1 << b1))
                        for code_out in range(4):
                            o0 = code_out & 1
                            o1 = (code_out >> 1) & 1
                            out_idx = base_idx | (o0 << b0) | (o1 << b1)
                            nxt[out_idx] += HH[code_out][code_in] * cur[idx]
                    cur = nxt
                return cur

            state = apply_HH_all(state)
            # Apply 1 oracle query U_{Phi_{z,w}}: flips target qubit b (bit 0) iff Phi_{z,w}(y) == 1
            queried = [Fraction(0, 1)] * dim
            for idx in range(dim):
                if state[idx] == 0:
                    continue
                y_bits = [(idx >> (k + 1)) & 1 for k in range(M_pad)]
                # Exact NP predicate: exists S subseteq [M], |S|=w, S subseteq S_star, XOR_{i in S} y_i == 1
                np_ans = 0
                for S_cand in itertools.combinations(range(M), w):
                    if set(S_cand).issubset(S_star):
                        parity = 0
                        for i in S_cand:
                            parity ^= y_bits[i]
                        if parity == 1:
                            np_ans = 1
                            break
                # Verify exact algebraic identity np_ans == <a, y> mod 2
                dot = sum(a_tuple[i] * y_bits[i] for i in range(M)) % 2
                assert np_ans == dot
                out_idx = idx ^ np_ans
                queried[out_idx] += state[idx]
            final = apply_HH_all(queried)
            # Verify final state is EXACTLY |a_padded, 1> with probability 1!
            target_idx = 1
            for i in range(M):
                if a_tuple[i] == 1:
                    target_idx |= 1 << (i + 1)
            for idx in range(dim):
                if idx == target_idx:
                    assert final[idx] * final[idx] == Fraction(1, 1)
                else:
                    assert final[idx] == 0

    # 5(d) Composed k=6 gadget (N = 56 * 86 = 4816, M = 4815) strictly beats BQP_{1/3, ||}^{NP[63]}:
    # Condition: (M - 2q) / M > 2*sqrt((1/3)*(2/3)) = 2*sqrt(2)/3  <=>  9 * (M - 2q)^2 > 8 * M^2
    M6 = 56 * 86 - 1
    q6 = int_pow(2, 6) - 1  # 63
    assert M6 == 4815 and q6 == 63
    assert 9 * (M6 - 2 * q6) * (M6 - 2 * q6) > 8 * M6 * M6

    # 5(e) Carolan-Childs strictified step-ratio inequality at r = 2:
    # (r-1)^2 / (4r) = 1/8 < 1/2 = 1/r
    r_step = 2
    assert Fraction((r_step - 1) * (r_step - 1), 4 * r_step) < Fraction(1, r_step)

    print("[PASS] Check 5: Odd-Hilbert W0 > (N/2) ln N, MP_3, Census+BV (M=1..4 exhaustive), k=6 BQP sep")


# ---------------------------------------------------------------------------
# Verification Section 6: Strict AST Purity Self-Audit
# ---------------------------------------------------------------------------


def verify_ast_purity():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "sys"}
    allowed_math_attrs = {"comb", "gcd", "lcm", "isqrt", "factorial", "perm", "prod"}
    forbidden_calls = {"float", "complex", "pow", "eval", "exec"}
    violations = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"L{node.lineno}: float/complex constant {node.value!r}")
        elif isinstance(node, ast.Div):
            violations.append(f"L{getattr(node, 'lineno', '?')}: ast.Div (/) forbidden")
        elif isinstance(node, ast.Pow):
            violations.append(f"L{getattr(node, 'lineno', '?')}: ast.Pow (**) forbidden")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    violations.append(f"L{node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed_imports:
                violations.append(f"L{node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                violations.append(f"L{node.lineno}: forbidden call {node.func.id}()")
            elif isinstance(node.func, ast.Attribute):
                if isinstance(node.func.value, ast.Name) and node.func.value.id == "math":
                    if node.func.attr not in allowed_math_attrs:
                        violations.append(f"L{node.lineno}: forbidden math.{node.func.attr}")

    assert not violations, "AST purity violations:\n" + "\n".join(violations)
    print("[PASS] Check 6: Strict AST purity self-audit passed (0 violations)")


def main():
    verify_mp7_dual_certificate()
    verify_end_to_end_osp_n6()
    verify_end_to_end_mp_n10()
    verify_k3_large_certificates()
    verify_supporting_lemmas()
    verify_ast_purity()
    print("PASS")


if __name__ == "__main__":
    main()
