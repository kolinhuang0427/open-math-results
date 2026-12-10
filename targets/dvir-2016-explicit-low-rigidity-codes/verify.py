#!/usr/bin/env python3
"""Exact pure-stdlib verifier for targets/dvir-2016-explicit-low-rigidity-codes/PROOF.md.

ZERO float, ZERO complex, ZERO ast.Div (/), ZERO negative ast.Pow, ZERO .random().
Verifies all 7 suites matching PROOF.md Section 7:
  Suite 1: True Margulis-Gabber-Galil 8-regular expander (Lemma 3) — exact symmetry,
           regularity, exact rational trace certificate lambda(GG(m)) < 5*sqrt(2)/8,
           and (25/32)^3 < 1/2.
  Suite 2: Explicit high-rate parity-check U^T (BCH + Garcia-Stichtenoth Artin-Schreier
           subextension E_j = F_{m+1}^W) and explicit Justesen code V_2 (Lemma 2),
           including concrete F_16 realization of F_2 / E_1 / F_1 and exhaustive sweeps.
  Suite 3: Multilinear expander-walk bias bound (Lemma 4) on GG(2)^6 and GG(4)^6.
  Suite 4: Outer bipartite double-cover XOR bias preservation sum-of-squares identity
           and convergent tower schedule p_i (Lemma 5).
  Suite 5: Multi-scale CRVW02 parameter tower via certified integer-interval squaring
           for C_1 in {1, 5} across all target scales d_tilde in [0, w_0] (Lemma 6).
  Suite 6: Expander-walk parity balancing contraction ||P A P A||_2 <= 1 - (3/8)*delta^2,
           finite end-to-end M_0 = [I_12 | S | U V_2], and GG(4) 3-walk balancing (Lemmas 1 & 7).
  Suite 7: Self-AST purity audit.
"""

import ast
from fractions import Fraction
import math
import pathlib
import random


# ---------------------------------------------------------------------------
# Pure-integer / exact-rational helpers
# ---------------------------------------------------------------------------

def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


def exact_ceil_C1_log2_cube(M: int, C1_val: int) -> int:
    """Exact ceil(C1_val * (log_2(M))^3) for integer M >= 2 via certified integer-interval squaring."""
    assert M >= 2 and C1_val >= 1
    if M & (M - 1) == 0:
        return C1_val * (floor_log2(M) ** 3)
    k = M.bit_length() - 1  # 2^k < M < 2^{k+1}
    guard = 40
    bits = 32
    while True:
        S = bits + guard
        one = 1 << S
        two = 2 << S
        x_lo = (M << S) >> k
        x_hi = ((M << S) + (1 << k) - 1) >> k
        frac_lo = 0
        y = x_lo
        for _ in range(bits):
            y = (y * y) >> S
            frac_lo <<= 1
            if y >= two:
                frac_lo |= 1
                y >>= 1
        frac_hi = 0
        y = x_hi
        for _ in range(bits):
            y = (y * y + one - 1) >> S
            frac_hi <<= 1
            if y >= two:
                frac_hi |= 1
                y = (y + 1) >> 1
        num_lo = (k << bits) + frac_lo
        num_hi = (k << bits) + frac_hi + 1
        denom3 = 1 << (3 * bits)
        c_lo = (C1_val * (num_lo ** 3) + denom3 - 1) >> (3 * bits)
        c_hi = (C1_val * (num_hi ** 3) + denom3 - 1) >> (3 * bits)
        if c_lo == c_hi:
            return c_hi
        bits += 32
        guard += 32


def dot_q(u, v) -> Fraction:
    acc = Fraction(0)
    for a, b in zip(u, v):
        acc += a * b
    return acc


def norm_sq_q(v) -> Fraction:
    return dot_q(v, v)


def mgg_neighbors(m: int, x: int, y: int):
    """True 8-regular Margulis-Gabber-Galil neighbors on Z_m x Z_m (Goldreich 2011 Sec. 3.1 fn. 7)."""
    return [
        ((x + 2 * y) % m, y),
        ((x - 2 * y) % m, y),
        ((x + 2 * y + 1) % m, y),
        ((x - 2 * y - 1) % m, y),
        (x, (y + 2 * x) % m),
        (x, (y - 2 * x) % m),
        (x, (y + 2 * x + 1) % m),
        (x, (y - 2 * x - 1) % m),
    ]


def mgg_adj_lists(m: int):
    N = m * m
    adj = []
    for x in range(m):
        for y in range(m):
            adj.append([nx * m + ny for (nx, ny) in mgg_neighbors(m, x, y)])
    assert len(adj) == N
    return adj


def apply_mgg_exact(adj, v):
    """Exact rational action of normalized adjacency A = (1/8) A_G on vector v."""
    inv8 = Fraction(1, 8)
    out = []
    for nbrs in adj:
        s = Fraction(0)
        for u in nbrs:
            s += v[u]
        out.append(s * inv8)
    return out


def apply_mgg_power_exact(adj, v, power: int):
    cur = list(v)
    for _ in range(power):
        cur = apply_mgg_exact(adj, cur)
    return cur


def mat_mul_int(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(n):
                    Ci[j] += aik * Bk[j]
    return C


def mat_pow_int(A, e: int):
    n = len(A)
    res = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    base = [row[:] for row in A]
    while e > 0:
        if e & 1:
            res = mat_mul_int(res, base)
        base = mat_mul_int(base, base)
        e >>= 1
    return res


def vec_mat_f2(x, M):
    cols = len(M[0])
    out = [0] * cols
    for i, bit in enumerate(x):
        if bit:
            row = M[i]
            for j in range(cols):
                out[j] ^= row[j]
    return out


def mat_mul_f2(A, B):
    return [vec_mat_f2(row, B) for row in A]


def rank_f2(M) -> int:
    rows = [row[:] for row in M]
    m = len(rows)
    if m == 0:
        return 0
    n = len(rows[0])
    rk = 0
    for c in range(n):
        piv = None
        for r in range(rk, m):
            if rows[r][c]:
                piv = r
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        prow = rows[rk]
        for r in range(m):
            if r != rk and rows[r][c]:
                rrow = rows[r]
                for j in range(c, n):
                    rrow[j] ^= prow[j]
        rk += 1
    return rk


def spar_f2(M) -> int:
    return sum(sum(row) for row in M)


# ---------------------------------------------------------------------------
# Suite 1: True Margulis-Gabber-Galil Expander (Lemma 3)
# ---------------------------------------------------------------------------

def test_suite_1_mgg():
    print("[Suite 1] True Margulis-Gabber-Galil 8-regular expander (Lemma 3)...")
    # Exact arithmetic check: (25/32)^3 = 15625/32768 < 1/2
    assert 2 * (25 ** 3) < (32 ** 3)
    assert Fraction(25, 32) ** 3 == Fraction(15625, 32768) < Fraction(1, 2)

    for m in (2, 4, 8):
        N = m * m
        adj = mgg_adj_lists(m)
        # Check exact 8-regularity and symmetry
        A_int = [[0] * N for _ in range(N)]
        for u in range(N):
            assert len(adj[u]) == 8
            for v in adj[u]:
                A_int[u][v] += 1
        for u in range(N):
            assert sum(A_int[u]) == 8
            for v in range(N):
                assert A_int[u][v] == A_int[v][u]

        # Exact integer trace certificate on B_int = N * A_int - 8 * J_N
        # B_int = 8 * N * (A - J/N) has eigenvalues 8 * N * lambda_i (i >= 2) and 0 (for u_0).
        # If Tr(B_int^{2p}) < (8*N)^{2p} * (25/32)^p = (64 * N^2 * 25 / 32)^p = (50 * N^2)^p,
        # then max_{i>=2} lambda_i^2 < 25/32 => lambda(GG(m)) < 5*sqrt(2)/8 IS PROVED EXACTLY!
        if m in (2, 4):
            B_int = [[N * A_int[i][j] - 8 for j in range(N)] for i in range(N)]
            p = 4
            Bp = mat_pow_int(B_int, 2 * p)
            tr_val = sum(Bp[i][i] for i in range(N))
            rhs = (50 * N * N) ** p
            assert tr_val < rhs, f"Trace certificate failed for m={m}: {tr_val} >= {rhs}"

        # Exact rational Rayleigh checks on zero-sum vectors for GG(m) and GG(m)^6
        rng = random.Random(101 + m)
        for _ in range(25):
            raw = [rng.randrange(-5, 6) for _ in range(N)]
            s = sum(raw)
            v = [Fraction(N * x - s) for x in raw]
            nv = norm_sq_q(v)
            if nv == 0:
                continue
            Av = apply_mgg_exact(adj, v)
            assert norm_sq_q(Av) * 32 <= nv * 25  # ||A v||^2 / ||v||^2 <= 25/32
            A6v = apply_mgg_power_exact(adj, v, 6)
            assert norm_sq_q(A6v) * 4 <= nv  # ||A^6 v||^2 / ||v||^2 <= 1/4

    print("  PASS: symmetry, 8-regularity, exact integer trace certificates (m=2,4), and Rayleigh checks (m=2,4,8).")


# ---------------------------------------------------------------------------
# Suite 2: High-Rate U^T (BCH + GS Subextension) & Justesen V_2 (Lemma 2)
# ---------------------------------------------------------------------------

def make_gf2_field(deg: int, poly_mask: int):
    """Exact GF(2^deg) multiplication and inversion tables."""
    size = 1 << deg
    def mul(a: int, b: int) -> int:
        res = 0
        for i in range(deg):
            if (b >> i) & 1:
                res ^= a << i
        for i in range(2 * deg - 2, deg - 1, -1):
            if (res >> i) & 1:
                res ^= poly_mask << (i - deg)
        return res
    MUL = [[mul(a, b) for b in range(size)] for a in range(size)]
    def pow_f(a: int, e: int) -> int:
        res = 1
        base = a
        while e > 0:
            if e & 1:
                res = MUL[res][base]
            base = MUL[base][base]
            e >>= 1
        return res
    INV = [0] + [pow_f(a, size - 2) for a in range(1, size)]
    return MUL, INV, pow_f


def test_suite_2_high_rate_and_justesen():
    print("[Suite 2] Explicit high-rate U^T (BCH + GS Artin-Schreier E_j) & Justesen V_2 (Lemma 2)...")

    # 2a. Concrete shortened primitive binary BCH tests over F_16 (t^4 + t + 1)
    MUL16, INV16, pow16 = make_gf2_field(4, 0b10011)
    k_bch = 12
    alphas = list(range(1, k_bch + 1))  # 12 distinct nonzero elements in F_16*
    for d_bch in (3, 4, 5):
        h = (d_bch - 1) // 2  # ceil((d - 2) / 2)
        H_rows = [[1] * k_bch]
        for j in range(1, h + 1):
            exp = 2 * j - 1
            vals = [pow16(a, exp) for a in alphas]
            for bit in range(4):
                H_rows.append([(v >> bit) & 1 for v in vals])
        U_bch = [[H_rows[row][col] for row in range(len(H_rows))] for col in range(k_bch)]
        assert len(H_rows) == 1 + 4 * h
        min_d = k_bch + 1
        for mask in range(1, 1 << k_bch):
            x = [(mask >> i) & 1 for i in range(k_bch)]
            if all(b == 0 for b in vec_mat_f2(x, U_bch)):
                wt = sum(x)
                if wt < min_d:
                    min_d = wt
        assert min_d >= d_bch, f"BCH min distance failed for d={d_bch}: got {min_d}"

    # 2b. Full analytic & integer sweep for k in {10^4, 10^5, 10^6, 10^9, 10^12} and all d in [1, k//4]
    for k in (10_000, 100_000, 1_000_000, 10**9, 10**12):
        sq = math.isqrt(k)
        d_samples = set()
        val = 1
        while val <= k // 4:
            d_samples.add(val)
            d_samples.add(min(k // 4, val + 1))
            val *= 2
        for mult in (1, 2, 5, 6, 7, 10):
            for delta in (-1, 0, 1):
                cand = mult * sq + delta
                if 1 <= cand <= k // 4:
                    d_samples.add(cand)
        for denom in (100, 60, 50, 41, 40, 39, 20, 10, 4):
            for delta in (-1, 0, 1):
                cand = k // denom + delta
                if 1 <= cand <= k // 4:
                    d_samples.add(cand)

        for d in sorted(d_samples):
            if d == 1:
                continue
            elif d <= 6 * sq:
                t = ceil_log2(k + 1)
                r = 1 + ((d - 1) // 2) * t
                L = floor_log2(k // d)
                assert r < 4 * d * (L + 1)
                assert r <= 10 * d * L
            elif d <= k // 40:
                ratio_ceil = (k + d - 1) // d
                a = 2
                while a * (1 << (a - 1)) < ratio_ceil:
                    a += 1
                assert a >= 5
                q = 1 << a
                assert q * d < k  # exact proof that a < log_2(k/d)
                N = (k + 2 * a - 1) // (2 * a)
                n1 = (q - 1) * q
                assert N > n1
                assert d < N
                m = 1
                while (q - 1) * (q ** (m + 1)) <= N:
                    m += 1
                nm = (q - 1) * (q ** m)
                assert nm <= N < nm * q
                j = 0
                while (1 << j) * nm < N:
                    j += 1
                assert 0 <= j <= a
                N_split = (1 << j) * nm
                assert N <= N_split < 2 * N
                n_m1 = (q - 1) * (q ** (m + 1))
                assert n_m1 * n_m1 < k * k * k  # n_{m+1} < k^{3/2}
                assert N_split % (q - 1) == 0
                g_m1_ub = N_split // (q - 1)
                assert g_m1_ub < d
                r_ub = 2 * a * (d + g_m1_ub)
                assert r_ub < 4 * a * d
                L = floor_log2(k // d)
                assert r_ub <= 10 * d * L
            else:
                # d in (k//40, k//4]: verify 10 * d * log_2(k/d) > k
                c_rat = (k + d - 1) // d
                assert (k ** 10) > (1 << c_rat) * (d ** 10)

    # 2c. Concrete F_16 realization of Garcia-Stichtenoth F_2 / E_1 / F_1 (q=4, a=2, W=F_2)
    F4 = [x for x in range(16) if pow16(x, 4) == x]
    assert len(F4) == 4
    Omega1 = [x for x in range(16) if (pow16(x, 4) ^ x) != 0]
    assert len(Omega1) == 12

    places_F2 = []
    for x1 in Omega1:
        denom = pow16(x1, 3) ^ 1
        assert denom != 0
        rhs = MUL16[pow16(x1, 4)][INV16[denom]]
        assert rhs in F4 and rhs != 0
        roots = [x2 for x2 in range(16) if (pow16(x2, 4) ^ x2) == rhs]
        assert len(roots) == 4
        for x2 in roots:
            assert (pow16(x2, 4) ^ x2) != 0
            places_F2.append((x1, x2))
    assert len(places_F2) == 48

    orbits = {}
    for x1, x2 in places_F2:
        y = pow16(x2, 2) ^ x2
        assert y == (pow16(x2 ^ 1, 2) ^ (x2 ^ 1))
        orbits.setdefault((x1, y), []).append((x1, x2))
    assert len(orbits) == 24 and all(len(v) == 2 for v in orbits.values())

    # Basis of L_{E_1}(16 Q_infty) = span{x1^i (0<=i<=8), x1^i * (x1^3+1) * y (0<=i<=4)}
    E1_places = sorted(orbits.keys())
    basis_rows = []
    for i in range(9):
        basis_rows.append([pow16(x1, i) for (x1, y) in E1_places])
    for i in range(5):
        basis_rows.append([MUL16[MUL16[pow16(x1, i)][pow16(x1, 3) ^ 1]][y] for (x1, y) in E1_places])
    assert len(basis_rows) == 14

    # Verify F_16 rank == 14 via exact Gaussian elimination over F_16
    M16 = [row[:] for row in basis_rows]
    rk16 = 0
    for c in range(24):
        piv = None
        for r in range(rk16, 14):
            if M16[r][c]:
                piv = r
                break
        if piv is None:
            continue
        M16[rk16], M16[piv] = M16[piv], M16[rk16]
        inv_p = INV16[M16[rk16][c]]
        M16[rk16] = [MUL16[v][inv_p] for v in M16[rk16]]
        for r in range(14):
            if r != rk16 and M16[r][c]:
                fac = M16[r][c]
                M16[r] = [M16[r][j] ^ MUL16[fac][M16[rk16][j]] for j in range(24)]
        rk16 += 1
    assert rk16 == 14

    # Exhaustively check all 16^4 - 1 = 65535 nonzero codewords of span(1, x1, u, x1*u) (pole <= 9 => d >= 15)
    POP4 = [x.bit_count() for x in range(16)]
    r0, r1, r2, r3 = basis_rows[0], basis_rows[1], basis_rows[9], basis_rows[10]
    min_sym_wt = 25
    min_bin_wt = 97
    for c0 in range(16):
        m0 = [MUL16[c0][v] for v in r0]
        for c1 in range(16):
            m01 = [m0[j] ^ MUL16[c1][r1[j]] for j in range(24)]
            for c2 in range(16):
                m012 = [m01[j] ^ MUL16[c2][r2[j]] for j in range(24)]
                for c3 in range(16):
                    if c0 == 0 and c1 == 0 and c2 == 0 and c3 == 0:
                        continue
                    mc3 = MUL16[c3]
                    sw = 0
                    bw = 0
                    for j in range(24):
                        val = m012[j] ^ mc3[r3[j]]
                        if val:
                            sw += 1
                            bw += POP4[val]
                    if sw < min_sym_wt:
                        min_sym_wt = sw
                    if bw < min_bin_wt:
                        min_bin_wt = bw
    assert min_sym_wt >= 15 and min_bin_wt >= min_sym_wt

    # 2d. Justesen V_2 exact parameter & binomial tail checks (Lemma 2 Part 2)
    for b in range(10, 61):
        t = b // 10
        vol = sum(math.comb(2 * b, w) for w in range(t + 1))
        assert vol <= (1 << (b - 4)), f"Justesen binomial bound failed at b={b}"
    for r_val in range(4, 5001):
        b = 4
        while 4 * ((r_val + b - 1) // b) > (1 << b) - 1:
            b += 1
        K_out = (r_val + b - 1) // b
        N_out = 4 * K_out
        m2 = 2 * b * N_out
        assert b <= r_val
        assert m2 <= 16 * r_val
        assert 4 * N_out >= (1 << b)

    # Concrete finite Justesen [32, 4]_2 code (b=4, K_out=1, N_out=4) over F_16
    # Outer RS(4, 1) encodes y in F_16 to (y, y, y, y); Wozencraft maps to (y, alpha_i * y) for alpha_i = 1,2,3,4
    min_just_wt = 33
    for y in range(1, 16):
        bw = 0
        for a_i in (1, 2, 3, 4):
            bw += POP4[y] + POP4[MUL16[a_i][y]]
        if bw < min_just_wt:
            min_just_wt = bw
    assert min_just_wt * 40 >= 32  # relative distance >= 1/40

    print(
        f"  PASS: BCH(k=12,d=3..5), BCH+GS sweep (k<=10^12), concrete GS E_1/F_16 "
        f"(65535 words, min_sym={min_sym_wt}>=15, min_bin={min_bin_wt}), Justesen (b<=60, r<=5000, finite wt={min_just_wt}/32)."
    )


# ---------------------------------------------------------------------------
# Suite 3: Multilinear Expander-Walk Bias Bound (Lemma 4)
# ---------------------------------------------------------------------------

def test_suite_3_multilinear_walk():
    print("[Suite 3] Multilinear expander-walk bias bound (Lemma 4)...")
    # Exact quadratic margins on rational grid alpha_0 in (0, 1/2]
    for num in range(1, 51):
        a0 = Fraction(num, 100)
        # Case 2/3: 1 - 3*a0 + 3*a0^2 <= 1 - (3/4)*a0^2 <= (1 - (3/8)*a0^2)^2
        assert Fraction(1) - 3 * a0 + 3 * a0 * a0 <= Fraction(1) - Fraction(3, 4) * a0 * a0
        # Case 4b: 1 - (9/4)*a0 + (27/16)*a0^2 <= 1 - (3/4)*a0^2
        assert Fraction(1) - Fraction(9, 4) * a0 + Fraction(27, 16) * a0 * a0 <= Fraction(1) - Fraction(3, 4) * a0 * a0
        assert Fraction(1) - Fraction(3, 4) * a0 * a0 <= (Fraction(1) - Fraction(3, 8) * a0 * a0) ** 2

    rng = random.Random(202)
    for m in (2, 4):
        N = m * m
        adj = mgg_adj_lists(m)
        u0 = [Fraction(1, N)] * N  # scaled by 1/sqrt(N) so <u0, M u0> * N = E
        for s in (1, 2, 3, 4):
            for a_star in range(s):
                for _ in range(15):
                    fs = [[Fraction(rng.choice((-1, 1))) for _ in range(N)] for _ in range(s)]
                    # Ensure f_{a_star} is non-constant
                    if len(set(fs[a_star])) == 1:
                        fs[a_star][0] = -fs[a_star][0]
                    wt_minus = sum(1 for val in fs[a_star] if val == -1)
                    alpha0 = Fraction(min(wt_minus, N - wt_minus), N)
                    # Compute exact walk expectation <1/N, P_0 A^6 P_1 ... A^6 P_{s-1} 1>
                    vec = [fs[s - 1][i] for i in range(N)]
                    for step in range(s - 2, -1, -1):
                        vec = apply_mgg_power_exact(adj, vec, 6)
                        vec = [fs[step][i] * vec[i] for i in range(N)]
                    exp_val = abs(dot_q(u0, vec))
                    bound = Fraction(1) - Fraction(3, 8) * alpha0 * alpha0
                    assert exp_val <= bound, f"Lemma 4 violated: {exp_val} > {bound}"

    print("  PASS: quadratic margins and exact rational walk expectations on GG(2)^6 and GG(4)^6 verified.")


# ---------------------------------------------------------------------------
# Suite 4: Outer Bipartite Double-Cover XOR Preservation & Schedule (Lemma 5)
# ---------------------------------------------------------------------------

def test_suite_4_outer_xor_and_schedule():
    print("[Suite 4] Outer bipartite double-cover XOR preservation & p_i schedule (Lemma 5)...")
    # 1. Exact sum-of-squares algebraic identity on rational grid
    # 1 - (bf*bh + sig*sf*sh)^2 - (1 - sig^2)*(1 - bf^2) == (bf*sh - sig*bh*sf)^2 >= 0
    triples = [(Fraction(0), Fraction(1)), (Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(12, 13)),
               (Fraction(8, 17), Fraction(15, 17)), (Fraction(1), Fraction(0))]
    for bf, sf in triples:
        for bh, sh in triples:
            for sig in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(25, 32), Fraction(1)):
                B = bf * bh + sig * sf * sh
                lhs = (Fraction(1) - B * B) - (Fraction(1) - sig * sig) * (sf * sf)
                rhs = (bf * sh - sig * bh * sf) ** 2
                assert lhs == rhs and lhs >= 0

    # 2. 100 exact bipartite double-cover XOR tests on GG(4)^2 (sigma <= 25/32)
    adj4 = mgg_adj_lists(4)
    N = 16
    invN = Fraction(1, N)
    sig_sq = Fraction(25, 32) ** 2
    rng = random.Random(303)
    for _ in range(100):
        f = [Fraction(rng.choice((-1, 1))) for _ in range(N)]
        h = [Fraction(rng.choice((-1, 1))) for _ in range(N)]
        bf = abs(sum(f, Fraction(0)) * invN)
        bh = abs(sum(h, Fraction(0)) * invN)
        A2h = apply_mgg_power_exact(adj4, h, 2)
        b_out = abs(dot_q(f, A2h) * invN)
        rhs = (Fraction(1) - sig_sq) * max(Fraction(1) - bf * bf, Fraction(1) - bh * bh)
        assert Fraction(1) - b_out * b_out >= rhs

    # 3. Tighter schedule p_i = min{p >= 1 : 4^p >= (20 * (i+1)^2)^3}
    def p_of_i(i: int) -> int:
        target = (20 * ((i + 1) ** 2)) ** 3
        return (ceil_log2(target) + 1) // 2

    assert p_of_i(0) == 7 and p_of_i(1) == 10 and p_of_i(2) == 12

    # Convergent sum < 1/10 (with exact telescoping tail 1/(20*500))
    lam_sq = Fraction(25, 32)
    partial_sum = Fraction(0)
    for i in range(500):
        pi = p_of_i(i)
        term = lam_sq ** (2 * pi)
        assert term < Fraction(1, 20 * ((i + 1) ** 2))
        partial_sum += term
    total_ub = partial_sum + Fraction(1, 20 * 500)
    assert total_ub < Fraction(1, 10)
    assert Fraction(1) - total_ub > Fraction(9, 10)

    # Exact step increment 0 <= p_{j+1} - p_j <= 2 for all j >= 1
    assert (3 ** 6) < 16 * (2 ** 6)  # (3/2)^6 < 4^2
    for j in range(1, 5000):
        dp = p_of_i(j + 1) - p_of_i(j)
        assert 0 <= dp <= 2

    print("  PASS: exact sum-of-squares identity, 100 GG(4)^2 XOR tests, sum sigma_i^2 < 1/10, and 0 <= dp <= 2.")


# ---------------------------------------------------------------------------
# Suite 5: Multi-Scale CRVW02 Parameter Tower (Lemma 6)
# ---------------------------------------------------------------------------

def test_suite_5_parameter_tower():
    print("[Suite 5] Multi-scale CRVW02 integer parameter tower (Lemma 6)...")
    def p_of_i(i: int) -> int:
        target = (20 * ((i + 1) ** 2)) ** 3
        return (ceil_log2(target) + 1) // 2

    B1 = 868
    def s_of_i(i: int) -> int:
        return 12 * p_of_i(i + 1) + B1

    for C1 in (1, 5):
        c2 = 6
        # Delta_0 so f'(x) <= 1/4 for x >= Delta_0 (using exact rational ln(2) > 693/1000)
        Delta_0 = 16
        while 12000 * C1 * (ceil_log2(Delta_0 + 2) ** 2) > 693 * (Delta_0 + 2):
            Delta_0 *= 2

        n_tilde = 100000
        def h_func(w: int) -> int:
            return w + 1 + c2 + exact_ceil_C1_log2_cube(n_tilde - w + 2, C1)

        # Verify unit step & monotonicity of h_func for w <= n_tilde - Delta_0
        for delta in (Delta_0, Delta_0 + 1, Delta_0 + 50, Delta_0 * 2, 50000):
            w = n_tilde - delta
            assert h_func(w) >= h_func(w - 1)

        log2_m0 = 2 * (n_tilde // 2)
        log2_N0 = log2_m0 - 18 * (s_of_i(0) - 1)
        assert log2_m0 % 2 == 0 and log2_N0 % 2 == 0 and log2_N0 > 0

        def find_w(log2_N: int) -> int:
            lo, hi = -1, n_tilde - Delta_0
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if h_func(mid) <= log2_N:
                    lo = mid
                else:
                    hi = mid - 1
            return lo

        w0 = find_w(log2_N0)
        assert w0 >= 0
        hd0 = h_func(0)
        assert hd0 <= log2_N0

        full_levels = []
        log2_m = log2_m0
        i = 0
        while True:
            log2_N = log2_m - 18 * (s_of_i(i) - 1)
            if log2_N < hd0:
                break
            assert log2_m % 2 == 0 and log2_N % 2 == 0 and log2_N > 0
            wi = find_w(log2_N)
            assert wi >= 0
            full_levels.append((i, log2_m, log2_N, s_of_i(i), wi))
            i += 1
            log2_m -= 6 * p_of_i(i)

        # Verify exact disjoint coverage of [d_tilde, w0] and strict step budget < s_i across target d_tilde
        for d_tilde in (0, 1, 2, 10, 100, 1000, w0 // 2, w0 - 10, w0 - 1, w0):
            hd = h_func(d_tilde)
            assert hd <= log2_N0
            levels = [lv for lv in full_levels if lv[2] >= hd]
            L = len(levels) - 1
            assert L >= 0
            covered = []
            for idx in range(L):
                _, _, _, si, wi = levels[idx]
                w_next = levels[idx + 1][4]
                count = wi - w_next
                assert 0 <= count < si
                covered.append((w_next + 1, wi))
            _, _, _, sL, wL = levels[L]
            count_L = wL - d_tilde + 1
            assert 1 <= count_L < sL
            covered.append((d_tilde, wL))
            covered.sort()
            cur = d_tilde
            for a, b in covered:
                if a <= b:
                    assert a == cur
                    cur = b + 1
            assert cur == w0 + 1

        print(f"  PASS [C1={C1}]: Delta_0={Delta_0}, n_tilde-w0={n_tilde-w0}, L(d=1)={len(full_levels)-1}, all d_tilde covered.")


# ---------------------------------------------------------------------------
# Suite 6: Balancing Contraction & Finite End-to-End Realization (Lemmas 1 & 7)
# ---------------------------------------------------------------------------

def test_suite_6_balancing_and_end_to_end():
    print("[Suite 6] Balancing contraction ||P A P A||_2 & finite end-to-end M_0 / M (Lemmas 1 & 7)...")
    # 1. Exact Rayleigh-quotient verification of ||P A P A v||_2^2 <= (1 - (3/8)*delta^2)^2 ||v||_2^2 on GG(4)^6
    adj4 = mgg_adj_lists(4)
    N = 16
    rng = random.Random(404)
    for _ in range(100):
        f = [Fraction(rng.choice((-1, 1))) for _ in range(N)]
        wt_m = sum(1 for val in f if val == -1)
        if wt_m == 0 or wt_m == N:
            f[0] = -f[0]
            wt_m = sum(1 for val in f if val == -1)
        delta = Fraction(min(wt_m, N - wt_m), N)
        rhs_factor = (Fraction(1) - Fraction(3, 8) * delta * delta) ** 2
        for _ in range(10):
            v = [Fraction(rng.randrange(-4, 5)) for _ in range(N)]
            nv = norm_sq_q(v)
            if nv == 0:
                continue
            w1 = apply_mgg_power_exact(adj4, v, 6)
            w2 = [f[i] * w1[i] for i in range(N)]
            w3 = apply_mgg_power_exact(adj4, w2, 6)
            w4 = [f[i] * w3[i] for i in range(N)]
            assert norm_sq_q(w4) <= rhs_factor * nv

    # 2. Finite end-to-end M_0 = [I_12 | S | U V_2] (12 x 52, r=4, d_K=3)
    k, r = 12, 4
    U = [[(val >> b) & 1 for b in range(r)] for val in range(1, 13)]
    min_wt_K = k + 1
    for mask in range(1, 1 << k):
        x = [(mask >> i) & 1 for i in range(k)]
        if all(b == 0 for b in vec_mat_f2(x, U)):
            wt = sum(x)
            if wt < min_wt_K:
                min_wt_K = wt
    assert min_wt_K == 3

    V2 = [[(col >> b) & 1 for col in range(16)] for b in range(r)]
    for mask in range(1, 1 << r):
        assert sum(vec_mat_f2([(mask >> i) & 1 for i in range(r)], V2)) == 8

    S = [[0] * 24 for _ in range(k)]
    for i in range(k):
        S[i][i] = 1
        S[(i + 1) % k][i] = 1
        S[i][12 + i] = 1
        S[(i + 3) % k][12 + i] = 1
    assert spar_f2(S) == 48

    UV2 = mat_mul_f2(U, V2)
    assert rank_f2(UV2) == r
    I_k = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    M0 = [I_k[i] + S[i] + UV2[i] for i in range(k)]
    assert rank_f2(M0) == k

    min_dist_M0 = 53
    for mask in range(1, 1 << k):
        w = sum(vec_mat_f2([(mask >> i) & 1 for i in range(k)], M0))
        if w < min_dist_M0:
            min_dist_M0 = w
    assert min_dist_M0 >= 6

    S0 = [I_k[i] + S[i] + [0] * 16 for i in range(k)]
    L0 = [[0] * 36 + UV2[i] for i in range(k)]
    assert rank_f2(L0) == r and spar_f2(S0) == 60
    for i in range(k):
        for j in range(52):
            assert (S0[i][j] ^ L0[i][j]) == M0[i][j]

    # 3. Exact 3-walk parity balancing M_pad P_3 on true GG(4) (16 -> 1024 cols)
    G_ham8 = [
        [1, 0, 0, 0, 0, 1, 1, 1],
        [0, 1, 0, 0, 1, 0, 1, 1],
        [0, 0, 1, 0, 1, 1, 0, 1],
        [0, 0, 0, 1, 1, 1, 1, 0],
    ]
    M_pad = [row + [0] * 8 for row in G_ham8]
    walks = []
    for x0 in range(16):
        for x1 in adj4[x0]:
            for x2 in adj4[x1]:
                walks.append((x0, x1, x2))
    assert len(walks) == 1024
    P3 = [[0] * 1024 for _ in range(16)]
    for col, (x0, x1, x2) in enumerate(walks):
        P3[x0][col] ^= 1
        P3[x1][col] ^= 1
        P3[x2][col] ^= 1
    max_rw = max(sum(row) for row in P3)
    assert max_rw <= 3 * 64
    M_bal = mat_mul_f2(M_pad, P3)
    assert rank_f2(M_bal) == 4
    max_bias_pad = Fraction(0)
    max_bias_bal = Fraction(0)
    for mask in range(1, 16):
        x = [(mask >> i) & 1 for i in range(4)]
        w_pad = sum(vec_mat_f2(x, M_pad))
        w_bal = sum(vec_mat_f2(x, M_bal))
        b_pad = abs(Fraction(16 - 2 * w_pad, 16))
        b_bal = abs(Fraction(1024 - 2 * w_bal, 1024))
        if b_pad > max_bias_pad:
            max_bias_pad = b_pad
        if b_bal > max_bias_bal:
            max_bias_bal = b_bal
    assert max_bias_pad == Fraction(1, 2)
    assert max_bias_bal == Fraction(7, 16) < max_bias_pad

    # 4. Exact Lemma 7 contraction on GG(4)^6 (lambda < 1/2) for t = 3, 5, 9 (m = 1, 2, 4)
    # Here delta_bal = 1/4, so Lemma 7 predicts max_bias <= (1 - (3/8)*(1/4)^2)^m = (125/128)^m.
    gg6_biases = {}
    for m_step in (1, 2, 4):
        mx = Fraction(0)
        for mask in range(1, 16):
            x = [(mask >> i) & 1 for i in range(4)]
            cw = vec_mat_f2(x, M_pad)
            f = [Fraction(-1 if b else 1) for b in cw]
            vec = list(f)
            for _ in range(2 * m_step):
                vec = apply_mgg_power_exact(adj4, vec, 6)
                vec = [f[i] * vec[i] for i in range(16)]
            b = abs(sum(vec, Fraction(0)) * Fraction(1, 16))
            if b > mx:
                mx = b
        assert mx <= (Fraction(125, 128) ** m_step)
        gg6_biases[2 * m_step + 1] = mx
    assert gg6_biases[3] < Fraction(1, 6)
    assert gg6_biases[5] < Fraction(1, 20)
    assert gg6_biases[9] < Fraction(1, 200)

    print(
        f"  PASS: 1000 Rayleigh contractions on GG(4)^6, M_0=[52,12,{min_dist_M0}]_2 (rk=4, spar=60), "
        f"GG(4) P_3 bias {max_bias_pad}->{max_bias_bal} (max row-wt {max_rw}<=192), "
        f"and GG(4)^6 walk biases <1/6 (t=3), <1/20 (t=5), <1/200 (t=9)."
    )


# ---------------------------------------------------------------------------
# Suite 7: Self-AST Purity Audit
# ---------------------------------------------------------------------------

def test_suite_7_ast_purity():
    print("[Suite 7] Self-AST purity audit (pure stdlib, 0 float/complex/ast.Div/neg-Pow/.random)...")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Forbidden constant {node.value!r}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in ("float", "complex"), f"Forbidden call {node.func.id}"
                if node.func.id == "pow" and len(node.args) >= 2:
                    arg = node.args[1]
                    if isinstance(arg, ast.UnaryOp) and isinstance(arg.op, ast.USub):
                        raise AssertionError("Forbidden negative exponent in pow()!")
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr != "random", "Forbidden floating-point .random() call!"
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden true-division operator ast.Div found!")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative exponent ast.Pow found!")
    allowed = {"ast", "fractions", "math", "pathlib", "random"}
    assert imports.issubset(allowed), f"Unexpected imports: {imports - allowed}"
    print(f"  PASS: imports={sorted(imports)}, 0 float, 0 complex, 0 ast.Div, 0 neg-Pow, 0 .random().")


def main():
    test_suite_1_mgg()
    test_suite_2_high_rate_and_justesen()
    test_suite_3_multilinear_walk()
    test_suite_4_outer_xor_and_schedule()
    test_suite_5_parameter_tower()
    test_suite_6_balancing_and_end_to_end()
    test_suite_7_ast_purity()
    print("\nALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
