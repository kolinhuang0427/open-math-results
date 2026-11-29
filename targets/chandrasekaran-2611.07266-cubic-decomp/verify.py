#!/usr/bin/env python3
"""
Exact zero-float verification suite for:
  targets/chandrasekaran-2611.07266-cubic-decomp/PROOF.md
(Affirmative resolution of arXiv:2611.07266v1 Section 11 Open Question:
 cubic & degree-d polynomial source structure theorems, explicit cubic disperser
 CDisp at min-entropy n - n^{1/200}, and sharp r * t^{d-1} <= O_d(k) barrier.)

Uses strictly exact integer and Fraction arithmetic (zero floats, zero '/' ops).
"""

from fractions import Fraction
import itertools
import math
import random


def popcount(x):
    """Exact bit-count compatible with Python 3.8+."""
    return bin(x).count("1")


def qbinom(n, k):
    """Exact Gaussian binomial coefficient [n choose k]_2 over F_2."""
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(k):
        num *= (1 << (n - i)) - 1
        den *= (1 << (i + 1)) - 1
    assert num % den == 0
    return num // den


def rank_f2(vecs):
    """Exact F_2 linear rank of a list of bitmask vectors."""
    basis = []
    for v in vecs:
        x = v
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def nullspace_f2(rows, dim):
    """Exact basis for the F_2 nullspace of a matrix with given row bitmasks (width=dim)."""
    pivots = {}
    for r in rows:
        x = r
        while x:
            hb = x.bit_length() - 1
            if hb in pivots:
                x ^= pivots[hb]
            else:
                pivots[hb] = x
                break
    # Back-substitute to RREF
    for col in sorted(pivots.keys()):
        row = pivots[col]
        for other_col in list(pivots.keys()):
            if other_col > col and ((pivots[other_col] >> col) & 1):
                pivots[other_col] ^= row
    pivot_cols = set(pivots.keys())
    free_cols = [c for c in range(dim) if c not in pivot_cols]
    basis = []
    for fc in free_cols:
        vec = 1 << fc
        for pc, prow in pivots.items():
            if (prow >> fc) & 1:
                vec |= 1 << pc
        for r in rows:
            assert popcount(r & vec) % 2 == 0
        basis.append(vec)
    assert len(basis) == dim - len(pivots)
    return basis


def span_from_basis(basis):
    """Enumerate all 2^len(basis) vectors in the F_2 span of basis."""
    pts = [0]
    for b in basis:
        pts = pts + [p ^ b for p in pts]
    return pts


def suite1_algebraic_and_random_subspace():
    print("--- Suite 1: Lemma 1.1 (trilinear/coset invariance) & Lemma 1.2 (Random Subspace) ---")
    rng = random.Random(261107266)

    # 1a. Concrete cubic f: F_2^6 -> F_2^10; verify Lemma 1.1 exhaustively on parallel cosets
    k, n = 6, 10
    lin_masks = [rng.randrange(1 << k) for _ in range(n)]
    quad_terms = [
        (b, i, j)
        for b in range(n)
        for i in range(k)
        for j in range(i + 1, k)
        if rng.randrange(10) < 3
    ]
    cubic_terms = [
        (b, i, j, l)
        for b in range(n)
        for i in range(k)
        for j in range(i + 1, k)
        for l in range(j + 1, k)
        if rng.randrange(10) < 3
    ]

    fvals = []
    for x in range(1 << k):
        out = 0
        for b in range(n):
            if popcount(x & lin_masks[b]) & 1:
                out ^= 1 << b
        for b, i, j in quad_terms:
            if ((x >> i) & 1) and ((x >> j) & 1):
                out ^= 1 << b
        for b, i, j, l in cubic_terms:
            if ((x >> i) & 1) and ((x >> j) & 1) and ((x >> l) & 1):
                out ^= 1 << b
        fvals.append(out)

    def T_eval(a, b, c, x=0):
        return (
            fvals[x]
            ^ fvals[x ^ a]
            ^ fvals[x ^ b]
            ^ fvals[x ^ c]
            ^ fvals[x ^ a ^ b]
            ^ fvals[x ^ a ^ c]
            ^ fvals[x ^ b ^ c]
            ^ fvals[x ^ a ^ b ^ c]
        )

    for _ in range(300):
        a = rng.randrange(1 << k)
        b = rng.randrange(1 << k)
        c = rng.randrange(1 << k)
        x1 = rng.randrange(1 << k)
        x2 = rng.randrange(1 << k)
        tval = T_eval(a, b, c, x1)
        assert tval == T_eval(a, b, c, x2)
        assert tval == T_eval(b, a, c, 0) == T_eval(a, c, b, 0)
        assert T_eval(a, a, c, 0) == 0
        assert T_eval(a, b, a ^ b, 0) == 0
        a2 = rng.randrange(1 << k)
        assert T_eval(a ^ a2, b, c, 0) == (T_eval(a, b, c, 0) ^ T_eval(a2, b, c, 0))

    # Parallel-coset shift invariance on a 4-dim subspace U <= F_2^6
    u_basis = [0b000011, 0b000101, 0b001010, 0b010100]
    assert rank_f2(u_basis) == 4
    U = span_from_basis(u_basis)
    for x0 in (0, 0b100000, 0b101011, 0b011111):
        for a in U:
            for b in U:
                if a == 0 or b == 0 or a == b:
                    continue
                counts = {}
                for u in U:
                    y = x0 ^ u
                    d2 = fvals[y] ^ fvals[y ^ a] ^ fvals[y ^ b] ^ fvals[y ^ a ^ b]
                    counts[d2] = counts.get(d2, 0) + 1
                rk = rank_f2([T_eval(a, b, ub, 0) for ub in u_basis])
                assert len(counts) == (1 << rk)
                assert all(cnt == (len(U) >> rk) for cnt in counts.values())
                # Also check 2-plane basis invariance: T(a, a^b, u) == T(a, b, u)
                rk2 = rank_f2([T_eval(a, a ^ b, ub, 0) for ub in u_basis])
                assert rk == rk2

    # 1b. Exact Euler product lower bound: prod_{j=1}^N (1 - 2^-j) > 9/32 > 1/4
    prod_val = Fraction(1, 1)
    for j in range(1, 40):
        prod_val *= Fraction((1 << j) - 1, 1 << j)
    assert prod_val > Fraction(9, 32) > Fraction(1, 4)

    # 1c. Exact Lemma 1.2 inequalities (cubic case d=3 and general d=2..6)
    for m in range(10, 20):
        for kp in range(7, min(m + 1, 14)):
            for r in range(1, (kp - 5) // 2 + 1):
                D = kp - r - 1
                R = r + 4
                assert qbinom(kp - 2, r - 1) < 4 * (1 << ((r - 1) * D))
                if m - 2 - R >= 0:
                    ratio = Fraction(qbinom(m - 2 - R, D), qbinom(m - 2, D))
                    assert ratio <= Fraction(1, 1 << (D * R))
                assert qbinom(kp, 2) < (1 << (2 * kp - 2))
                tot = Fraction(qbinom(kp, 2) * 4, 1 << (5 * D))
                assert tot < Fraction(1, 4)
                # 2 / alpha < 4 * qbinom(kp, 2) < 2^(2*kp)
                assert 4 * qbinom(kp, 2) < (1 << (2 * kp))

    for deg in range(2, 7):
        for r in range(1, 6):
            kp = 2 * r + 2 * deg + 1
            D = kp - deg - r + 2
            R = r + 2 * deg
            assert 2 * D >= kp + 5
            qb = qbinom(kp, deg - 1)
            assert qb < (1 << ((deg - 1) * kp))
            tot = Fraction(qb * 4, 1 << (D * (R - r + 1)))
            assert tot < Fraction(1, 4)
            assert 4 * qb < (1 << ((deg - 1) * kp + 2))

    print("  Lemma 1.1 & Lemma 1.2 exact checks: PASS")
    print("Suite 1: PASS")


def suite2_bogolyubov_ruzsa_self_contained():
    print("--- Suite 2: Lemma 1.3 (Self-Contained Sanders Bogolyubov-Ruzsa over F_2^m) ---")
    # 2a. Exact factorial inequality (2k)! >= 2^k * k! and (2q)! / (2^q q!) <= (2q)^q
    for q in range(0, 15):
        lhs = math.factorial(2 * q)
        rhs = (1 << q) * math.factorial(q)
        assert lhs >= rhs
        assert lhs % rhs == 0
        if q >= 1:
            assert (lhs // rhs) <= ((2 * q) ** q)

    # 2b. Exact Rademacher even-moment inequality for p = 2, 4, 6 on concrete vectors
    for a_vec in ([1, 1, 1, 1], [1, -1, 1, 0, -1], [2, -1, 3, -2]):
        r_len = len(a_vec)
        sq_sum = sum(x * x for x in a_vec)
        for q in (1, 2, 3):
            p = 2 * q
            tot = 0
            for mask in range(1 << r_len):
                s = 0
                for idx in range(r_len):
                    s += a_vec[idx] if ((mask >> idx) & 1) else -a_vec[idx]
                tot += s ** p
            mom = Fraction(tot, 1 << r_len)
            exact_ub = Fraction(math.factorial(2 * q), (1 << q) * math.factorial(q)) * (sq_sum ** q)
            assert mom <= exact_ub <= (p ** q) * (sq_sum ** q)

    # 2c. Exact integer verification of 8 * ln(2) < 6 via e > 65/24 and 65^6 > 256 * 24^6
    # e > 1 + 1 + 1/2 + 1/6 + 1/24 = 65/24
    e_lb = Fraction(1, 1) + Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 6) + Fraction(1, 24)
    assert e_lb == Fraction(65, 24)
    assert (65 ** 6) > 256 * (24 ** 6)
    assert (e_lb ** 6) > (1 << 8)

    # 2d. Exact parameter & Fourier verification on subsets B <= F_2^6
    m = 6
    N = 1 << m
    rng = random.Random(1337)
    for trial in range(5):
        B = sorted(rng.sample(range(N), 18))
        B_set = set(B)
        twoB = {a ^ b for a in B for b in B}
        fourB = {x ^ y for x in twoB for y in twoB}
        # Exact H(x) = (1_{2B} * mu_B)(x) = |{b in B : x ^ b in 2B}| / |B|
        H = [Fraction(sum(1 for b in B if (x ^ b) in twoB), len(B)) for x in range(N)]
        # Verify H(b) == 1 for all b in B and <H, mu_B> == 1
        for b in B:
            assert H[b] == Fraction(1, 1)
        inner_0 = sum(H[b] for b in B) * Fraction(1, len(B))
        assert inner_0 == Fraction(1, 1)
        # Verify <tau_v H, mu_B> > 0 implies v in 4B for EVERY v in F_2^6
        for v in range(N):
            val = sum(H[b ^ v] for b in B) * Fraction(1, len(B))
            if val > 0:
                assert v in fourB
        # Verify Parseval for H and mu_B in exact Fraction arithmetic
        muB = [Fraction(N, len(B)) if x in B_set else Fraction(0, 1) for x in range(N)]
        H_hat = [
            sum(H[x] * (1 if (popcount(g & x) % 2 == 0) else -1) for x in range(N)) * Fraction(1, N)
            for g in range(N)
        ]
        muB_hat = [
            sum(muB[x] * (1 if (popcount(g & x) % 2 == 0) else -1) for x in range(N)) * Fraction(1, N)
            for g in range(N)
        ]
        lhs_p = sum(H[x] * muB[x] for x in range(N)) * Fraction(1, N)
        rhs_p = sum(H_hat[g] * muB_hat[g] for g in range(N))
        assert lhs_p == rhs_p == Fraction(1, 1)
        # Check L2 norms: ||H||_2^2 <= 1 and ||mu_B||_2^2 == 1/alpha == N / |B|
        assert sum(H[x] * H[x] for x in range(N)) * Fraction(1, N) <= Fraction(1, 1)
        assert sum(muB[x] * muB[x] for x in range(N)) * Fraction(1, N) == Fraction(N, len(B))

    # 2e. Check Sanders step constants: 1 - 1/4 - 1/4 - 1/8 = 3/8 > 0 and 1 + r*(L-1) <= r*L
    assert Fraction(1, 1) - Fraction(1, 4) - Fraction(1, 4) - Fraction(1, 8) == Fraction(3, 8) > 0
    for L in range(1, 20):
        r_s = 2048 * L * (L + 3) * (L + 3)
        assert 1 + r_s * (L - 1) <= r_s * L
        assert 6 * r_s * L == 12288 * L * L * (L + 3) * (L + 3)
        # Check L <= 2*kp gives <= 49152 * kp^2 * (2*kp + 3)^2
        if L % 2 == 0:
            kp = L // 2
            assert 12288 * L * L * (L + 3) * (L + 3) == 49152 * kp * kp * (2 * kp + 3) * (2 * kp + 3)

    print("  Lemma 1.3 exact Fourier, Rademacher, Chang & Sanders constant checks: PASS")
    print("Suite 2: PASS")


def eval_poly_f2(x, lin_mask, quad_pairs, cubic_triples, const_bit=0):
    val = const_bit ^ (popcount(x & lin_mask) & 1)
    for i, j in quad_pairs:
        if ((x >> i) & 1) and ((x >> j) & 1):
            val ^= 1
    for i, j, l in cubic_triples:
        if ((x >> i) & 1) and ((x >> j) & 1) and ((x >> l) & 1):
            val ^= 1
    return val


def suite3_partitions_cauchy_schwarz_and_cdisp():
    print("--- Suite 3: Lemma 3.2 (Uniform Partitions), Lemma 3.3 (Cubic CS) & Theorem 2 (CDisp) ---")
    rng = random.Random(20261128)

    # 3a. Execute Lemma 3.2(1) quadratic uniform partition on F_2^8 with m2 = 2 quadratics
    D = 8
    m2 = 2
    D1 = (D + m2) // (m2 + 1)  # ceil(8/3) = 3
    D2 = D1 - m2               # 3 - 2 = 1
    assert D1 == 3 and D2 == 1
    quads = []
    for _ in range(m2):
        lm = rng.randrange(1 << D)
        qp = [(i, j) for i in range(D) for j in range(i + 1, D) if rng.randrange(2)]
        quads.append((lm, qp, rng.randrange(2)))

    def B_quad(idx, u, v):
        lm, qp, cb = quads[idx]
        return (
            eval_poly_f2(0, lm, qp, [], cb)
            ^ eval_poly_f2(u, lm, qp, [], cb)
            ^ eval_poly_f2(v, lm, qp, [], cb)
            ^ eval_poly_f2(u ^ v, lm, qp, [], cb)
        )

    # Greedy construction of W of dim D1 = 3 where B_i|_{W^2} == 0
    W_basis = []
    for step in range(D1):
        # Find vector w not in span(W_basis) satisfying B_i(w_a, w) == 0 for all a, i
        rows = []
        for wa in W_basis:
            for qi in range(m2):
                # Row mask of linear functional v -> B_quad(qi, wa, v)
                rm = 0
                for bit in range(D):
                    if B_quad(qi, wa, 1 << bit):
                        rm |= 1 << bit
                rows.append(rm)
        ns = nullspace_f2(rows, D)
        chosen = None
        for cand in ns:
            if rank_f2(W_basis + [cand]) == len(W_basis) + 1:
                chosen = cand
                break
        assert chosen is not None
        W_basis.append(chosen)

    W_pts = span_from_basis(W_basis)
    assert len(W_pts) == (1 << D1)
    # Partition F_2^D into cosets of W, verify all quads are affine on every coset,
    # then partition each coset by level sets and subdivide to dim D2
    covered = set()
    cells = []
    for x0 in range(1 << D):
        if x0 in covered:
            continue
        coset = [x0 ^ w for w in W_pts]
        covered.update(coset)
        # Verify every quadratic is affine on coset
        for qi in range(m2):
            lm, qp, cb = quads[qi]
            base = eval_poly_f2(x0, lm, qp, [], cb)
            for u in W_pts:
                for v in W_pts:
                    val_uv = eval_poly_f2(x0 ^ u ^ v, lm, qp, [], cb)
                    val_u = eval_poly_f2(x0 ^ u, lm, qp, [], cb)
                    val_v = eval_poly_f2(x0 ^ v, lm, qp, [], cb)
                    assert (val_uv ^ val_u ^ val_v ^ base) == 0
        # Group coset by (q_1, ..., q_{m2})
        by_val = {}
        for pt in coset:
            key = tuple(eval_poly_f2(pt, lm, qp, [], cb) for lm, qp, cb in quads)
            by_val.setdefault(key, []).append(pt)
        for key, fiber in by_val.items():
            # Each nonempty fiber is an affine subspace of size >= 2^D2
            assert len(fiber) >= (1 << D2)
            assert (len(fiber) & (len(fiber) - 1)) == 0
            # Subdivide into parallel cosets of a D2-dim subspace
            f0 = fiber[0]
            f_dir = [p ^ f0 for p in fiber]
            # Pick D2 linearly independent vectors from f_dir
            sub_basis = []
            for v in f_dir:
                if rank_f2(sub_basis + [v]) == len(sub_basis) + 1:
                    sub_basis.append(v)
                    if len(sub_basis) == D2:
                        break
            assert len(sub_basis) == D2
            sub_pts = span_from_basis(sub_basis)
            seen_f = set()
            for p in fiber:
                if p not in seen_f:
                    cell = [p ^ s for s in sub_pts]
                    seen_f.update(cell)
                    cells.append(cell)
    assert sum(len(c) for c in cells) == (1 << D)
    assert len({p for c in cells for p in c}) == (1 << D)
    for cell in cells:
        assert len(cell) == (1 << D2)
        vals = {tuple(eval_poly_f2(p, lm, qp, [], cb) for lm, qp, cb in quads) for p in cell}
        assert len(vals) == 1

    # 3b. Execute Lemma 3.2(2) cubic reduction on F_2^10 with m3 = 1 cubic -> D = floor(sqrt(10)) = 3
    N_cub = 10
    m3 = 1
    D_cub = 3
    assert N_cub >= max(9, 4 * m3)
    assert D_cub * D_cub <= N_cub < (D_cub + 1) * (D_cub + 1)
    assert m3 * (D_cub - 1) * (D_cub - 2) // 2 + (D_cub - 1) < N_cub
    c_lin = rng.randrange(1 << N_cub)
    c_quad = [(i, j) for i in range(N_cub) for j in range(i + 1, N_cub) if rng.randrange(3) == 0]
    c_cub = [
        (i, j, l)
        for i in range(N_cub)
        for j in range(i + 1, N_cub)
        for l in range(j + 1, N_cub)
        if rng.randrange(5) == 0
    ]

    def T_cub(u, v, w):
        res = 0
        for mask in range(8):
            pt = (u if (mask & 1) else 0) ^ (v if (mask & 2) else 0) ^ (w if (mask & 4) else 0)
            res ^= eval_poly_f2(pt, c_lin, c_quad, c_cub, 0)
        return res

    V_basis = []
    for step in range(D_cub):
        rows = []
        for i in range(len(V_basis)):
            for j in range(i + 1, len(V_basis)):
                rm = 0
                for bit in range(N_cub):
                    if T_cub(V_basis[i], V_basis[j], 1 << bit):
                        rm |= 1 << bit
                rows.append(rm)
        ns = nullspace_f2(rows, N_cub)
        chosen = None
        for cand in ns:
            if rank_f2(V_basis + [cand]) == len(V_basis) + 1:
                chosen = cand
                break
        assert chosen is not None
        V_basis.append(chosen)
    V_pts = span_from_basis(V_basis)
    assert len(V_pts) == (1 << D_cub)
    # Verify c restricted to every coset x0 + V has degree <= 2 (all 3rd derivatives vanish)
    for x0 in (0, 0b1010101010, 0b0101010101):
        for a in V_pts:
            for b in V_pts:
                for c in V_pts:
                    d3 = 0
                    for mask in range(8):
                        pt = x0 ^ (a if (mask & 1) else 0) ^ (b if (mask & 2) else 0) ^ (c if (mask & 4) else 0)
                        d3 ^= eval_poly_f2(pt, c_lin, c_quad, c_cub, 0)
                    assert d3 == 0

    # 3c. Exact verification of Lemma 3.3 (Cubic Two-Round Cauchy-Schwarz inequality)
    # Concrete cubic g(Y, Z) = g1(Y) + g_mix(Y, Z) + g3(Z) on Y in F_2^4, Z in F_2^2 -> F_2^3
    sy, sz, n_out = 4, 2, 3
    # Build random g1 (cubic in Y), g_mix (deg<=2 in Y, linear in Z), g3 (deg<=3 in Z)
    g1_tbl = [0] * (1 << sy)
    for b_out in range(n_out):
        lm = rng.randrange(1 << sy)
        qp = [(i, j) for i in range(sy) for j in range(i + 1, sy) if rng.randrange(2)]
        ct = [(i, j, l) for i in range(sy) for j in range(i + 1, sy) for l in range(j + 1, sy) if rng.randrange(2)]
        for y in range(1 << sy):
            if eval_poly_f2(y, lm, qp, ct):
                g1_tbl[y] ^= 1 << b_out
    gmix_tbl = [[0] * (1 << sz) for _ in range(1 << sy)]
    for b_out in range(n_out):
        for zbit in range(sz):
            lm = rng.randrange(1 << sy)
            qp = [(i, j) for i in range(sy) for j in range(i + 1, sy) if rng.randrange(2)]
            for y in range(1 << sy):
                if eval_poly_f2(y, lm, qp, []):
                    for z in range(1 << sz):
                        if (z >> zbit) & 1:
                            gmix_tbl[y][z] ^= 1 << b_out
    g3_tbl = [rng.randrange(1 << n_out) for _ in range(1 << sz)]
    # Linear map per z (seed w = z): L_z(x) = <mask_z, x> (1-bit output, S = {1})
    L_masks = [rng.randrange(1, 1 << n_out) for _ in range(1 << sz)]

    # Compute exact E_Z[b(Z)^4] and compare with exact RHS from Lemma 3.3
    lhs_num = 0
    for z in range(1 << sz):
        s_y = 0
        for y in range(1 << sy):
            gx = g1_tbl[y] ^ gmix_tbl[y][z] ^ g3_tbl[z]
            s_y += 1 if (popcount(gx & L_masks[z]) % 2 == 0) else -1
        lhs_num += s_y ** 4
    lhs_exact = Fraction(lhs_num, (1 << sz) * ((1 << sy) ** 4))

    # Exact RHS: E_{Z, A, B, Y}[chi(L_Z(partial_{A,B} g(Y, Z)))]
    # and upper bound Pr[A,B dep] + max_{indep a,b} E_Z |E_Y[chi(L_Z(partial_{a,b} g1(Y)))]|
    mid_num = 0
    dep_cnt = 0
    max_indep = Fraction(0, 1)
    for a in range(1 << sy):
        for b in range(1 << sy):
            if a == 0 or b == 0 or a == b:
                dep_cnt += 1
            else:
                z_sum = 0
                for z in range(1 << sz):
                    inner = 0
                    for y in range(1 << sy):
                        d2 = g1_tbl[y] ^ g1_tbl[y ^ a] ^ g1_tbl[y ^ b] ^ g1_tbl[y ^ a ^ b]
                        inner += 1 if (popcount(d2 & L_masks[z]) % 2 == 0) else -1
                    z_sum += abs(inner)
                val_ab = Fraction(z_sum, (1 << sz) * (1 << sy))
                if val_ab > max_indep:
                    max_indep = val_ab
            for z in range(1 << sz):
                for y in range(1 << sy):
                    d2g = (
                        (g1_tbl[y] ^ gmix_tbl[y][z])
                        ^ (g1_tbl[y ^ a] ^ gmix_tbl[y ^ a][z])
                        ^ (g1_tbl[y ^ b] ^ gmix_tbl[y ^ b][z])
                        ^ (g1_tbl[y ^ a ^ b] ^ gmix_tbl[y ^ a ^ b][z])
                    )
                    mid_num += 1 if (popcount(d2g & L_masks[z]) % 2 == 0) else -1
    mid_exact = Fraction(mid_num, (1 << sz) * ((1 << sy) ** 3))
    dep_prob = Fraction(dep_cnt, (1 << sy) * (1 << sy))
    assert dep_prob < Fraction(3, 1 << sy)
    assert lhs_exact <= mid_exact <= dep_prob + max_indep < Fraction(3, 1 << sy) + max_indep

    # 3d. Exact rational verification of EVERY Theorem 2 (CDisp) exponent & slack at c = 1/200
    c = Fraction(1, 200)
    kbar_exp = Fraction(1, 2) - Fraction(5, 2) * c     # 4875 / 10000
    t_exp = Fraction(23, 100)                          # 0.23
    kp_exp = c                                         # 0.005
    r_exp = c                                          # 0.005
    # Corollary 1C budget: t*(k')^4 and r*t^2 strictly below kbar
    assert t_exp + 4 * kp_exp < kbar_exp               # 0.25 < 0.4875
    assert r_exp + 2 * t_exp < kbar_exp                # 0.465 < 0.4875
    # Non-pure chain
    t1_exp = t_exp - c                                 # 0.225
    t2_exp = t1_exp - c                                # 0.220
    d_rc_exp = Fraction(6, 100)                        # 0.06
    t_aff_exp = Fraction(7, 100)                       # 0.07
    r_quad_exp = d_rc_exp                              # 0.06
    t3_exp = t2_exp - c                                # 0.215
    # Check ALL inequalities simultaneously
    assert Fraction(1, 10) * d_rc_exp > c              # r_rc = n^{0.006} / log^{3/2} >> Delta = n^{0.005}
    assert t_aff_exp > d_rc_exp                        # Subcase 1a: affine entropy >= d_rc for RCombExt!
    assert t_aff_exp + r_quad_exp < t2_exp             # 0.13 < 0.22: Thm 5.1 applies to W''!
    assert t3_exp > c                                  # Subcase 1b: t3 >> ell' = O(Delta)
    # Check exact smoothness exponents (in multiples of Delta):
    # eps = 2^{-1000 D}, eps1 = 2^{-250 D}, eta2 < 2^{-80 D}, eta2^2 < 2^{-160 D}
    # eps4 = 4 * 2^{0.1 D} * eta2^2 < 2^{-150 D}
    assert Fraction(250, 3) > 80
    assert 160 - Fraction(1, 10) > 150
    # Check CGLExt seed length and entropy: k_cg <= 20.1 D < 40 D = r, seed <= 80.2 D + o(D) < 100 D = d_1
    assert Fraction(201, 10) < 40
    assert Fraction(802, 10) < 100
    # Check Lemma 3.3 pure error exponents: eta <= 4 * 2^{-8 D}, l_out = 0.1 D
    assert Fraction(1, 10) - Fraction(8, 2) < Fraction(-7, 2)  # 2^{l_out} * eta^{1/2} = 2^{-3.9 D}
    assert Fraction(1, 20) - Fraction(8, 8) < Fraction(-9, 10) # 2^{l_out/2} * eta^{1/8} = 2^{-0.95 D}

    print("  Lemma 3.2 partitions, Lemma 3.3 cubic CS, & Theorem 2 CDisp exponents: PASS")
    print("Suite 3: PASS")


def suite4_mobius_centering_and_sharpness_barrier():
    print("--- Suite 4: Lemma 4.1 (Mobius Centering), Theorem 3, & Theorem 4 (Sharpness) ---")
    rng = random.Random(20260404)

    # 4a. Exact verification of Lemma 4.1 (Mobius Centering & Cube Identity) for k = 2, 3, 4
    for k_ord, m_dim, l_dim in ((2, 3, 2), (3, 3, 2), (4, 2, 2)):
        tensors = {}
        for mask in range(1 << k_ord):
            idxs = [i for i in range(k_ord) if (mask >> i) & 1]
            sz = m_dim ** len(idxs)
            tensors[mask] = [rng.randrange(1 << l_dim) for _ in range(sz)]

        def eval_term(mask, xs):
            idxs = [i for i in range(k_ord) if (mask >> i) & 1]
            t_arr = tensors[mask]
            res = 0

            def rec(pos, flat):
                nonlocal res
                if pos == len(idxs):
                    res ^= t_arr[flat]
                    return
                xv = xs[idxs[pos]]
                for b in range(m_dim):
                    if (xv >> b) & 1:
                        rec(pos + 1, flat * m_dim + b)

            rec(0, 0)
            return res

        def eval_phi(xs):
            val = 0
            for mask in range(1 << k_ord):
                val ^= eval_term(mask, xs)
            return val

        a = [rng.randrange(1 << m_dim) for _ in range(k_ord)]
        y_val = eval_phi(a)

        def eval_psi(I_mask, us):
            res = 0
            sub = I_mask
            while True:
                pt = [a[i] ^ (us[i] if ((sub >> i) & 1) else 0) for i in range(k_ord)]
                res ^= eval_phi(pt)
                if sub == 0:
                    break
                sub = (sub - 1) & I_mask
            return res

        full_mask = (1 << k_ord) - 1
        for _ in range(25):
            us = [rng.randrange(1 << m_dim) for _ in range(k_ord)]
            # Check Mobius inversion for all 2^k corners
            for eps in range(1 << k_ord):
                pt = [a[i] ^ (us[i] if ((eps >> i) & 1) else 0) for i in range(k_ord)]
                lhs = eval_phi(pt)
                rhs = y_val
                sub = eps
                while sub > 0:
                    rhs ^= eval_psi(sub, us)
                    sub = (sub - 1) & eps
                assert lhs == rhs
            # Check strict |I|-linearity of psi_I
            for I_mask in range(1, 1 << k_ord):
                for coord in range(k_ord):
                    if (I_mask >> coord) & 1:
                        u1 = rng.randrange(1 << m_dim)
                        u2 = rng.randrange(1 << m_dim)
                        us1 = list(us)
                        us2 = list(us)
                        us12 = list(us)
                        us0 = list(us)
                        us1[coord] = u1
                        us2[coord] = u2
                        us12[coord] = u1 ^ u2
                        us0[coord] = 0
                        assert eval_psi(I_mask, us12) == (eval_psi(I_mask, us1) ^ eval_psi(I_mask, us2))
                        assert eval_psi(I_mask, us0) == 0
            # Check k-linear cube sum identity: sum_{eps} F(a + eps*u) == F(u)
            lhs_f = eval_term(full_mask, us)
            rhs_f = 0
            for eps in range(1 << k_ord):
                pt = [a[i] ^ (us[i] if ((eps >> i) & 1) else 0) for i in range(k_ord)]
                rhs_f ^= eval_term(full_mask, pt)
            assert lhs_f == rhs_f

    # 4b. Check Theorem 3A quartic constant: sum_{j=0}^{t-1} C(j,2) * 512 < 86 * t^3
    for t_val in range(1, 30):
        s_val = sum((j * (j - 1) // 2) * 512 for j in range(t_val))
        assert s_val == 512 * math.comb(t_val, 3) < 86 * (t_val ** 3)

    # 4c. Exact verification of Theorem 4 counting inequality: [k choose t]_2 < 2^(k*t - 7) for t >= 3
    for k_val in range(3, 15):
        for t_val in range(3, k_val + 1):
            assert qbinom(k_val, t_val) < (1 << (k_val * t_val - 7))
            # Check lower bound on (t-d+1)^(d-1) / d! < C(t, d) / t for d=3..min(6,t)
            for d_val in range(3, min(7, t_val + 1)):
                lhs = Fraction((t_val - d_val + 1) ** (d_val - 1), math.factorial(d_val))
                rhs = Fraction(math.comb(t_val, d_val), t_val)
                assert lhs < rhs

    # 4d. Concrete finite witness for Theorem 4: k = 6, m = 4, d = 3
    # Bound gives m * C(t, 3) >= k * t at t = 4 (4*4 = 16 vs 24: wait, at t=5: 4*10 = 40 >= 30!)
    # Verify existence of an injective cubic f: F_2^6 -> F_2^10 with m=4 cubics having:
    # (i) max H_inf(partial_{a,b} f) <= 4 on all subspaces, (ii) ZERO 5-dim quadratic subspaces!
    k_w, m_w = 6, 4
    assert m_w * math.comb(5, 3) >= k_w * 5  # 40 >= 30
    triples_6 = list(itertools.combinations(range(k_w), 3))
    # Enumerate all [6 choose 5]_2 = 63 hyperplanes U in F_2^6 (dual to nonzero vectors h in F_2^6)
    hyperplanes = []
    for h in range(1, 1 << k_w):
        basis_h = nullspace_f2([h], k_w)
        assert len(basis_h) == 5
        hyperplanes.append(basis_h)
    assert len(hyperplanes) == qbinom(6, 5) == 63

    # Find deterministic witness (p_1, ..., p_4) with NO 5-dim isotropic subspace
    witness_polys = None
    for seed in range(100):
        r2 = random.Random(1000 + seed)
        polys = [
            [tr for tr in triples_6 if r2.randrange(2)]
            for _ in range(m_w)
        ]
        # Check if any hyperplane U is isotropic for all m_w cubics
        ok = True
        for b_h in hyperplanes:
            # U is isotropic iff for all 0 <= i < j < l < 5, T_q(b_h[i], b_h[j], b_h[l]) == 0 for all q
            iso = True
            for q_idx in range(m_w):
                ct = polys[q_idx]
                for i in range(5):
                    for j in range(i + 1, 5):
                        for l in range(j + 1, 5):
                            u, v, w = b_h[i], b_h[j], b_h[l]
                            # T_q(u, v, w) = sum_{(a,b,c) in ct} det_3([[u_a,u_b,u_c],[v_a,v_b,v_c],[w_a,w_b,w_c]]) mod 2
                            val = 0
                            for ia, ib, ic in ct:
                                ua, ub, uc = (u >> ia) & 1, (u >> ib) & 1, (u >> ic) & 1
                                va, vb, vc = (v >> ia) & 1, (v >> ib) & 1, (v >> ic) & 1
                                wa, wb, wc = (w >> ia) & 1, (w >> ib) & 1, (w >> ic) & 1
                                det = (
                                    (ua & vb & wc) ^ (ua & vc & wb)
                                    ^ (ub & va & wc) ^ (ub & vc & wa)
                                    ^ (uc & va & wb) ^ (uc & vb & wa)
                                )
                                val ^= det
                            if val:
                                iso = False
                                break
                        if not iso:
                            break
                    if not iso:
                        break
                if not iso:
                    break
            if iso:
                ok = False
                break
        if ok:
            witness_polys = polys
            break
    assert witness_polys is not None
    # Verify f(x) = (x, p1(x), ..., p4(x)) is injective and every 2nd derivative has rank <= 4
    f_w = []
    for x in range(1 << k_w):
        out = x
        for qi, ct in enumerate(witness_polys):
            if eval_poly_f2(x, 0, [], ct, 0):
                out |= 1 << (k_w + qi)
        f_w.append(out)
    assert len(set(f_w)) == (1 << k_w)
    for a in range(1, 1 << k_w):
        for b in range(a + 1, 1 << k_w):
            imgs = {f_w[x] ^ f_w[x ^ a] ^ f_w[x ^ b] ^ f_w[x ^ a ^ b] for x in range(1 << k_w)}
            assert len(imgs) <= (1 << m_w)

    print("  Lemma 4.1 Mobius centering (k=2,3,4), Theorem 3A, & Theorem 4 witness (k=6,m=4): PASS")
    print("Suite 4: PASS")


if __name__ == "__main__":
    suite1_algebraic_and_random_subspace()
    suite2_bogolyubov_ruzsa_self_contained()
    suite3_partitions_cauchy_schwarz_and_cdisp()
    suite4_mobius_centering_and_sharpness_barrier()
    print("OVERALL: PASS")
