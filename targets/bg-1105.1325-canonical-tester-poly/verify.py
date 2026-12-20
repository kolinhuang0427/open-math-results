#!/usr/bin/env python3
"""Exact-arithmetic (zero-float) verification of all lemmas and constants in PROOF.md
for targets/bg-1105.1325-canonical-tester-poly/ (BGRS11 Question 1, arXiv:1105.1325v1).
"""

from fractions import Fraction
from itertools import combinations, product


def gf2_rank(rows: list[int], ncols: int) -> int:
    """Exact rank over GF(2) of a matrix given as bitmask rows."""
    basis: list[int] = []
    for r in rows:
        x = r
        for b in basis:
            lsb = b & -b
            if x & lsb:
                x ^= b
        if x:
            # Reduce existing basis rows for cleanliness (optional, keeps basis reduced)
            lsb = x & -x
            basis = [b ^ x if (b & lsb) else b for b in basis]
            basis.append(x)
    return len(basis)


def alt_matrix_from_bits(n: int, bits: int) -> list[int]:
    """Decode bitmask of length n*(n-1)//2 into symmetric zero-diagonal GF(2) matrix rows."""
    rows = [0] * n
    idx = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (bits >> idx) & 1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
            idx += 1
    return rows


def eval_quadratic(n: int, alt_rows: list[int], lin: int, const: int) -> list[int]:
    """Return truth table of length 2^n for Q(x) = sum_{i<j} alt[i,j] x_i x_j + <lin,x> + const."""
    table = [0] * (1 << n)
    for x in range(1 << n):
        val = const ^ ((x & lin).bit_count() & 1)
        for i in range(n):
            if (x >> i) & 1:
                # only j > i
                upper = alt_rows[i] >> (i + 1)
                xj = x >> (i + 1)
                val ^= (upper & xj).bit_count() & 1
        table[x] = val
    return table


def bilinear_from_table(n: int, table: list[int]) -> tuple[bool, list[int]]:
    """Compute B_f(x, y) = f(x^y)^f(x)^f(y)^f(0) on basis and verify whether f in RM(n, 2)."""
    f0 = table[0]
    rows = [0] * n
    for i in range(n):
        ei = 1 << i
        for j in range(i + 1, n):
            ej = 1 << j
            b = table[ei ^ ej] ^ table[ei] ^ table[ej] ^ f0
            if b:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
    # Check f in RM(n, 2) by checking f matches quadratic reconstructed from (rows, lin, f0)
    lin = 0
    for i in range(n):
        if table[1 << i] ^ f0:
            lin |= 1 << i
    rebuilt = eval_quadratic(n, rows, lin, f0)
    return (rebuilt == table), rows


def standard_symplectic(two_k: int) -> list[int]:
    """Return J_{2k} as GF(2) bitmask rows."""
    assert two_k % 2 == 0
    rows = [0] * two_k
    for t in range(0, two_k, 2):
        rows[t] = 1 << (t + 1)
        rows[t + 1] = 1 << t
    return rows


def omega(two_k: int, u: int, v: int) -> int:
    """Standard non-degenerate symplectic form omega(u, v) on F_2^{2k}."""
    res = 0
    for t in range(0, two_k, 2):
        u0 = (u >> t) & 1
        u1 = (u >> (t + 1)) & 1
        v0 = (v >> t) & 1
        v1 = (v >> (t + 1)) & 1
        res ^= (u0 & v1) ^ (u1 & v0)
    return res


def enumerate_subspaces(n: int, d: int) -> list[list[int]]:
    """Enumerate all d-dimensional subspaces of F_2^n via RREF d x n basis matrices."""
    subspaces: list[list[int]] = []
    for pivs in combinations(range(n), d):
        piv_set = set(pivs)
        # For each row i with pivot pivs[i], free columns are {c > pivs[i] : c not in piv_set}
        free_per_row = [[c for c in range(pivs[i] + 1, n) if c not in piv_set] for i in range(d)]
        counts = [1 << len(fc) for fc in free_per_row]
        for choice in product(*(range(cnt) for cnt in counts)):
            basis = []
            for i in range(d):
                vec = 1 << pivs[i]
                mask = choice[i]
                for bit_i, col in enumerate(free_per_row[i]):
                    if (mask >> bit_i) & 1:
                        vec |= 1 << col
                basis.append(vec)
            subspaces.append(basis)
    return subspaces


def gaussian_binomial_2(n: int, d: int) -> int:
    """Exact Gaussian binomial coefficient [n choose d]_2."""
    num = 1
    den = 1
    for i in range(d):
        num *= (1 << (n - i)) - 1
        den *= (1 << (i + 1)) - 1
    assert num % den == 0
    return num // den


def suite_1_lemma1() -> None:
    print("[Suite 1] Lemma 1: Even symplectic rank & affine/singular pullback closure...")
    # 1a. Exhaustive even-rank check over all Alt_n(F_2) for n = 1..5
    for n in range(1, 6):
        num_bits = n * (n - 1) // 2
        total = 1 << num_bits
        for bits in range(total):
            rows = alt_matrix_from_bits(n, bits)
            rk = gf2_rank(rows, n)
            assert rk % 2 == 0, f"Odd rank {rk} for n={n}, bits={bits}"
        print(f"  Alt_{n}(F_2): checked all {total} matrices, all ranks even.")

    # 1b. Exhaustive affine (including ALL singular linear) pullback closure
    # Test (m, n) = (3, 3) all 512 linear x 8 shifts on rank-2 quadratic f(x)=x0*x1 + x2
    n_src = 3
    f_src = eval_quadratic(n_src, alt_matrix_from_bits(3, 0b001), 0b100, 1)
    is_rm2, b_src = bilinear_from_table(n_src, f_src)
    assert is_rm2 and gf2_rank(b_src, n_src) == 2

    m_dst = 3
    checked_maps = 0
    for cols in product(range(1 << n_src), repeat=m_dst):
        # L: F_2^3 -> F_2^3 maps basis vector e_j to cols[j]
        lin_imgs = [0] * (1 << m_dst)
        for u in range(1, 1 << m_dst):
            lsb = u & -u
            bit = lsb.bit_length() - 1
            lin_imgs[u] = lin_imgs[u ^ lsb] ^ cols[bit]
        for c in range(1 << n_src):
            pulled = [f_src[lin_imgs[u] ^ c] for u in range(1 << m_dst)]
            ok, b_pull = bilinear_from_table(m_dst, pulled)
            assert ok, "Pullback left RM(m, 2)"
            assert gf2_rank(b_pull, m_dst) <= 2, "Pullback increased symplectic rank"
            checked_maps += 1
    print(f"  (m=3, n=3) rank<=2: verified ALL {checked_maps} affine maps (singular + invertible).")

    # Also test (m=2, n=4) all 256 linear x 16 shifts = 4096 affine maps,
    # and (m=4, n=2) all 256 linear x 4 shifts = 1024 affine maps (dimension increase!),
    # and (m=3, n=4) all 4096 linear maps on rank-2 quadratic in F_2^4.
    f4_r2 = eval_quadratic(4, alt_matrix_from_bits(4, 1), 0b1010, 0)
    ok, b4 = bilinear_from_table(4, f4_r2)
    assert ok and gf2_rank(b4, 4) == 2
    cnt_24 = 0
    for c0 in range(16):
        for c1 in range(16):
            imgs = [0, c0, c1, c0 ^ c1]
            for shift in range(16):
                pulled = [f4_r2[imgs[u] ^ shift] for u in range(4)]
                ok, bp = bilinear_from_table(2, pulled)
                assert ok and gf2_rank(bp, 2) <= 2
                cnt_24 += 1
    f2_r2 = eval_quadratic(2, alt_matrix_from_bits(2, 1), 0b01, 1)
    cnt_42 = 0
    for cols in product(range(4), repeat=4):
        imgs = [0] * 16
        for u in range(1, 16):
            lsb = u & -u
            imgs[u] = imgs[u ^ lsb] ^ cols[lsb.bit_length() - 1]
        for shift in range(4):
            pulled = [f2_r2[imgs[u] ^ shift] for u in range(16)]
            ok, bp = bilinear_from_table(4, pulled)
            assert ok and gf2_rank(bp, 4) <= 2
            cnt_42 += 1
    print(f"  (m=2, n=4) all {cnt_24} affine maps & (m=4, n=2) all {cnt_42} affine maps verified.")


def suite_2_lemmas2_3() -> None:
    print("[Suite 2] Lemmas 2 & 3: Quadratic bias, exact distance 1/4, & 1-sided canonical lower bound...")
    # 2a. Exhaustive bias/weight check over ALL RM(n, 2) for n = 2, 3, 4
    for n in (2, 3, 4):
        num_alt = 1 << (n * (n - 1) // 2)
        total = 0
        for abits in range(num_alt):
            arows = alt_matrix_from_bits(n, abits)
            rk = gf2_rank(arows, n)
            assert rk % 2 == 0
            t = rk // 2
            max_bias = Fraction(1, 1 << t)
            lo = Fraction(1, 2) - Fraction(1, 1 << (t + 1))
            hi = Fraction(1, 2) + Fraction(1, 1 << (t + 1))
            for lin in range(1 << n):
                for const in (0, 1):
                    tbl = eval_quadratic(n, arows, lin, const)
                    ones = sum(tbl)
                    wt = Fraction(ones, 1 << n)
                    bias = Fraction((1 << n) - 2 * ones, 1 << n)
                    assert abs(bias) <= max_bias
                    assert lo <= wt <= hi
                    total += 1
        print(f"  RM({n}, 2): verified bias & weight bounds on all {total} polynomials.")

    # 2b. Exact minimum distance of f_NO = x0*x1 + x2*x3 from P_{1,4}
    f_no_4 = eval_quadratic(4, standard_symplectic(4), 0, 0)
    min_dist = Fraction(1, 1)
    p14_count = 0
    for abits in range(1 << 6):
        arows = alt_matrix_from_bits(4, abits)
        if gf2_rank(arows, 4) <= 2:
            for lin in range(16):
                for const in (0, 1):
                    g = eval_quadratic(4, arows, lin, const)
                    diff = sum(a ^ b for a, b in zip(f_no_4, g))
                    d_frac = Fraction(diff, 16)
                    if d_frac < min_dist:
                        min_dist = d_frac
                    p14_count += 1
    assert min_dist == Fraction(1, 4), f"Expected exact distance 1/4, got {min_dist}"
    print(f"  k=1, n=4: |P_{{1,4}}| = {p14_count}, exact delta(f_NO, P_{{1,4}}) = {min_dist}.")

    # 2c. Exhaustive 1-sided canonical check on ALL 3-dim subspaces of F_2^4 (k=1)
    subs_4_3 = enumerate_subspaces(4, 3)
    assert len(subs_4_3) == gaussian_binomial_2(4, 3) == 15
    for basis in subs_4_3:
        sub_tbl = [0] * 8
        for u in range(8):
            vec = 0
            for i in range(3):
                if (u >> i) & 1:
                    vec ^= basis[i]
            sub_tbl[u] = f_no_4[vec]
        ok, br = bilinear_from_table(3, sub_tbl)
        assert ok and gf2_rank(br, 3) <= 2
    print(f"  k=1, n=4, d=3: f_NO|_H in P_{{1,3}} on all {len(subs_4_3)}/15 subspaces.")

    # 2d. Exhaustive 1-sided canonical check on ALL 5-dim subspaces of F_2^6 (k=2)
    f_no_6 = eval_quadratic(6, standard_symplectic(6), 0, 0)
    subs_6_5 = enumerate_subspaces(6, 5)
    assert len(subs_6_5) == gaussian_binomial_2(6, 5) == 63
    for basis in subs_6_5:
        sub_tbl = [0] * 32
        for u in range(32):
            vec = 0
            for i in range(5):
                if (u >> i) & 1:
                    vec ^= basis[i]
            sub_tbl[u] = f_no_6[vec]
        ok, br = bilinear_from_table(5, sub_tbl)
        assert ok and gf2_rank(br, 5) <= 4
    print(f"  k=2, n=6, d=5: f_NO|_H in P_{{2,5}} on all {len(subs_6_5)}/63 subspaces.")


def suite_3_lemma4() -> None:
    print("[Suite 3] Lemma 4: Exact symplectic coupling TV bound & random Alt_n rank tail...")
    # 3a. Exact TV(V^T J_{2k} V, Unif(Alt_d(F_2)))
    for k, d in [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (2, 4)]:
        two_k = 2 * k
        num_alt = 1 << (d * (d - 1) // 2)
        counts = [0] * num_alt
        total_v = 1 << (two_k * d)
        # Precompute omega table on F_2^{2k}
        sz = 1 << two_k
        om = [[omega(two_k, u, v) for v in range(sz)] for u in range(sz)]
        for cols in product(range(sz), repeat=d):
            bits = 0
            idx = 0
            for i in range(d):
                ci = cols[i]
                for j in range(i + 1, d):
                    if om[ci][cols[j]]:
                        bits |= 1 << idx
                    idx += 1
            counts[bits] += 1
        unif_p = Fraction(1, num_alt)
        tv = Fraction(0, 1)
        for c in counts:
            p = Fraction(c, total_v)
            if p > unif_p:
                tv += p - unif_p
        # Exact coupling product bound
        prod_indep = Fraction(1, 1)
        for i in range(d - 1):
            prod_indep *= Fraction(1, 1) - Fraction(1 << i, 1 << two_k)
        coupling_bound = Fraction(1, 1) - prod_indep
        union_bound = Fraction((1 << (d - 1)) - 1, 1 << two_k)
        strict_bound = Fraction(1 << d, 1 << (two_k + 1))
        assert tv <= coupling_bound <= union_bound < strict_bound, (
            f"TV bound failed for (k={k}, d={d}): {tv}, {coupling_bound}, {union_bound}, {strict_bound}"
        )
        print(
            f"  (k={k}, d={d}): exact TV = {tv} <= prod bound {coupling_bound} "
            f"<= {union_bound} < {strict_bound}"
        )

    # 3b. Exact E[|ker(M)|] and Pr[rank(M) <= 2k] over ALL Alt_n(F_2) for n = 2..5
    for n in range(2, 6):
        total = 1 << (n * (n - 1) // 2)
        ker_sum = 0
        rank_counts: dict[int, int] = {}
        for bits in range(total):
            rows = alt_matrix_from_bits(n, bits)
            rk = gf2_rank(rows, n)
            ker_sum += 1 << (n - rk)
            rank_counts[rk] = rank_counts.get(rk, 0) + 1
        exact_ek = Fraction(ker_sum, total)
        formula_ek = Fraction(3, 1) - Fraction(1, 1 << (n - 1))
        assert exact_ek == formula_ek, f"E[|ker|] mismatch for n={n}: {exact_ek} != {formula_ek}"
        for k in range(n // 2 + 1):
            le_cnt = sum(c for rk, c in rank_counts.items() if rk <= 2 * k)
            prob = Fraction(le_cnt, total)
            bound = formula_ek / (1 << (n - 2 * k))
            assert prob <= bound
        print(f"  Alt_{n}(F_2): exact E[|ker(M)|] = {exact_ek} == 3 - 2^{{-(n-1)}}; all rank tails verified.")

    # 3c. Closed-form exact count of rank-2t alternating n x n matrices over F_2 for n up to 16
    # Standard formula (MacWilliams 1969): N(n, 2t) = prod_{i=0}^{2t-1} (2^{n-i} - 1) / prod_{j=1}^{t} (2^{2j} - 1) * 2^{t(t-1)}?
    # Let's verify exact formula against brute force n=2..5 first!
    def alt_rank_count(n: int, two_t: int) -> int:
        assert two_t % 2 == 0
        t = two_t // 2
        if two_t > n:
            return 0
        if t == 0:
            return 1
        # Number of (n - 2t)-dim kernels: [n choose 2t]_2 times number of non-degenerate Alt_{2t}(F_2).
        # Number of non-degenerate Alt_{2t}(F_2) = 2^{t(t-1)} * prod_{i=0}^{t-1} (2^{2i+1} - 1)?
        # Check t=1 (2x2): 1 (2^0 * (2^1 - 1) = 1).
        # Check t=2 (4x4): total 64; rank 0 = 1, rank 2 = [4 choose 2]_2 * 1 = 35, so rank 4 = 28 = 2^2 * (2^1-1) * (2^3-1) = 4*1*7 = 28!
        # General: |Alt_{2t}^{full}| = 2^{t(t-1)} * prod_{i=0}^{t-1} (2^{2i+1} - 1)
        # Wait: verify by induction: pick non-degenerate on 2t: actually for 2t=4: 2^2 * 1 * 7 = 28.
        # Let's cross-check for n=5, 2t=4: [5 choose 4]_2 * 28 = 31 * 28 = 868;
        # rank 0 = 1, rank 2 = [5 choose 2]_2 * 1 = 155; 1 + 155 + 868 = 1024 = 2^10! EXACT!
        full = 1 << (t * (t - 1))
        for i in range(t):
            full *= (1 << (2 * i + 1)) - 1
        return gaussian_binomial_2(n, two_t) * full

    for n in (2, 3, 4, 5, 6, 8, 12, 16, 20):
        total = 1 << (n * (n - 1) // 2)
        s = sum(alt_rank_count(n, 2 * t) for t in range(n // 2 + 1))
        assert s == total, f"Partition of Alt_{n} failed: {s} != {total}"
        if n >= 12:
            k = n // 4
            le_cnt = sum(alt_rank_count(n, 2 * t) for t in range(k + 1))
            prob = Fraction(le_cnt, total)
            bound = Fraction(3, 1 << (n - 2 * k))
            assert prob < bound
    print("  Closed-form Alt_n rank counts verified up to n=20; Lemma 4(2) tail holds with wide margin.")


def exact_blr_eta(n: int, table: list[int]) -> tuple[Fraction, Fraction, Fraction]:
    """Compute exact (eta(g), delta(g, Aff), sum_alpha G_hat(alpha)^4) for g: F_2^n -> F_2."""
    size = 1 << n
    # Exact unnormalized Walsh-Hadamard transform of G(x) = (-1)^{g(x)}: sum_x G(x) (-1)^{<alpha, x>}
    w = [1 if v == 0 else -1 for v in table]
    step = 1
    while step < size:
        for i in range(0, size, step << 1):
            for j in range(i, i + step):
                a, b = w[j], w[j + step]
                w[j] = a + b
                w[j + step] = a - b
        step <<= 1
    # sum_alpha G_hat(alpha)^4 = (sum w[alpha]^4) / size^4
    fourth_num = sum(c ** 4 for c in w)
    fourth = Fraction(fourth_num, size ** 4)
    # 1 - 2*eta = fourth => eta = (1 - fourth)/2
    eta = (Fraction(1, 1) - fourth) / 2
    max_abs = max(abs(c) for c in w)
    delta_aff = Fraction(size - max_abs, 2 * size)
    return eta, delta_aff, fourth


def exact_deg2_rho(n: int, table: list[int]) -> Fraction:
    """Compute exact rho(f) = E_x[eta(Delta_x f)] via exact integer WHT of each derivative."""
    size = 1 << n
    total_eta = Fraction(0, 1)
    for x in range(size):
        gx = [table[u ^ x] ^ table[u] for u in range(size)]
        eta_x, _, _ = exact_blr_eta(n, gx)
        total_eta += eta_x
    return total_eta / size


def suite_4_lemmas5_6() -> None:
    print("[Suite 4] Lemmas 5 & 6: Exact degree-2 test bound & random kernel expectation identity...")
    # 4a. Exhaustive check of Lemma 5 Step A (and full Lemma 5) on ALL 256 functions on F_2^3
    rm3_2 = []
    for abits in range(8):
        arows = alt_matrix_from_bits(3, abits)
        for lin in range(8):
            for const in (0, 1):
                rm3_2.append(eval_quadratic(3, arows, lin, const))
    assert len(rm3_2) == 128

    for fbits in range(256):
        tbl = [(fbits >> x) & 1 for x in range(8)]
        eta, d_aff, fourth = exact_blr_eta(3, tbl)
        # Cross-check eta by direct enumeration of (u, y, z) on a subset (first 16 functions)
        if fbits < 16:
            rej = 0
            for u in range(8):
                for y in range(8):
                    for z in range(8):
                        if tbl[u ^ y ^ z] ^ tbl[u ^ y] ^ tbl[u ^ z] ^ tbl[u]:
                            rej += 1
            assert eta == Fraction(rej, 512)
        assert d_aff <= eta, f"Step A failed for fbits={fbits}: {d_aff} > {eta}"

        rho = exact_deg2_rho(3, tbl)
        min_d2 = min(sum(a ^ b for a, b in zip(tbl, q)) for q in rm3_2)
        d2 = Fraction(min_d2, 8)
        assert rho >= min(d2 / 6, Fraction(1, 25)), f"Lemma 5 failed on n=3, fbits={fbits}"
    print("  n=3: verified Step A and Lemma 5 exhaustively on all 256/256 Boolean functions.")

    # 4b. Structured high-degree & corrupted quadratic test suite on F_2^4 (exact distance over all 2048 RM(4,2))
    rm4_2 = []
    for abits in range(64):
        arows = alt_matrix_from_bits(4, abits)
        for lin in range(16):
            for const in (0, 1):
                rm4_2.append(eval_quadratic(4, arows, lin, const))
    assert len(rm4_2) == 2048

    test_funcs_4: list[tuple[str, list[int]]] = [
        ("monomial x0*x1*x2", [((x >> 0) & (x >> 1) & (x >> 2) & 1) for x in range(16)]),
        ("monomial x0*x1*x2*x3", [1 if x == 15 else 0 for x in range(16)]),
        ("e3 symmetric", [1 if (x.bit_count() in (3, 4) and (x.bit_count() * (x.bit_count() - 1) * (x.bit_count() - 2) // 6) % 2 == 1) else 0 for x in range(16)]),
        ("bent + 1 flip", [eval_quadratic(4, standard_symplectic(4), 0, 0)[x] ^ (1 if x == 0 else 0) for x in range(16)]),
        ("bent + 2 flips", [eval_quadratic(4, standard_symplectic(4), 0, 0)[x] ^ (1 if x in (0, 15) else 0) for x in range(16)]),
        ("bent + x0*x1*x2", [eval_quadratic(4, standard_symplectic(4), 0, 0)[x] ^ ((x >> 0) & (x >> 1) & (x >> 2) & 1) for x in range(16)]),
        ("indicator wt>=2", [1 if x.bit_count() >= 2 else 0 for x in range(16)]),
    ]
    for name, tbl in test_funcs_4:
        rho = exact_deg2_rho(4, tbl)
        d2 = Fraction(min(sum(a ^ b for a, b in zip(tbl, q)) for q in rm4_2), 16)
        rhs = min(d2 / 6, Fraction(1, 25))
        assert rho >= rhs, f"Lemma 5 failed on n=4 ({name}): {rho} < {rhs}"
        print(f"  n=4 ({name}): exact delta_2 = {d2}, exact rho = {rho} >= {rhs}")

    # 4c. Exact Lemma 6 identity E[|ker(M)|] = 1 + (2^r - 1)(2^{-2R} + (1 - 2^{-2R}) 2^{-(r-1)})
    for two_R, r in [(2, 2), (2, 3), (2, 4), (4, 2), (4, 3)]:
        sz = 1 << two_R
        om = [[omega(two_R, u, v) for v in range(sz)] for u in range(sz)]
        ker_sum = 0
        total = sz ** r
        for ys in product(range(sz), repeat=r):
            rows = [0] * r
            for i in range(r):
                yi = ys[i]
                row = 0
                for j in range(r):
                    if om[yi][ys[j]]:
                        row |= 1 << j
                rows[i] = row
            rk = gf2_rank(rows, r)
            ker_sum += 1 << (r - rk)
        exact_ek = Fraction(ker_sum, total)
        p_z0 = Fraction(1, 1 << two_R)
        formula = Fraction(1, 1) + ((1 << r) - 1) * (p_z0 + (1 - p_z0) * Fraction(1, 1 << (r - 1)))
        assert exact_ek == formula, f"Lemma 6 mismatch for (2R={two_R}, r={r}): {exact_ek} != {formula}"
        print(f"  Lemma 6 (2R={two_R}, r={r}): exact E[|ker(M)|] = {exact_ek} == formula.")


def suite_5_exact_constants() -> None:
    print("[Suite 5] Exact rational verification of all constants in Theorems 1 & 2...")
    # 5a. Taylor bound for e^{7/6} > 3
    x = Fraction(7, 6)
    e_lb = Fraction(1, 1) + x + (x ** 2) / 2 + (x ** 3) / 6
    assert e_lb == Fraction(4033, 1296) and e_lb > 3
    assert Fraction(1, 1) / e_lb < Fraction(1, 3)

    # 5b. Step 2 soundness union bound
    step2_err = Fraction(67, 256) + Fraction(1, 20)
    assert step2_err == Fraction(399, 1280) and step2_err < Fraction(1, 3)

    # 5c. Lemma 4(3) 2-sided canonical contradiction for n >= 2k + 6
    adv_lb = Fraction(1, 3) - Fraction(3, 64)
    assert adv_lb == Fraction(55, 192) and adv_lb > Fraction(1, 4)

    # 5d. Exact query comparison table for k = 0..25 at eps = 1/4
    for k in range(26):
        r = 2 * k + 8
        m_k = 1 + r + r * (r - 1) // 2
        assert m_k == 2 * k * k + 17 * k + 37
        # At eps = 1/4: 1/(20 m_k) < 1/8 = eps/2
        delta = Fraction(1, 20 * m_k)
        assert delta < Fraction(1, 8)
        assert delta / 6 < Fraction(1, 25)
        t1 = Fraction(7, 1) / delta
        assert t1.denominator == 1 and int(t1) == 140 * m_k
        q_noncan = 8 * int(t1) + m_k
        assert q_noncan == 1121 * m_k
        can_2s = 1 << (2 * k)
        can_1s = 1 << (2 * k + 2)
        if k >= 10:
            assert q_noncan < can_2s < can_1s
    print(
        f"  Exact rational bounds verified: e^{{7/6}} > {e_lb} > 3, "
        f"Step2 err < {step2_err} < 1/3, TV adv >= {adv_lb} > 1/4."
    )
    print(f"  At k=10 (eps=1/4): q_noncan = {1121 * (2*100 + 170 + 37)} < 2^20 = {1 << 20} < 2^22 = {1 << 22}.")
    print(f"  At k=20 (eps=1/4): q_noncan = {1121 * (2*400 + 340 + 37)} << 2^40 = {1 << 40}.")

    # 5e. Theorem 2 check for n >= 12
    for n in range(12, 60):
        k = n // 4
        assert k >= 3
        assert n - 2 * k >= 6
        if n >= 40:
            m_k = 2 * k * k + 17 * k + 37
            assert 1121 * m_k < (1 << (2 * k))
    print("  Theorem 2 single-property P* checks verified for n = 12..59 (strict crossover at n = 40).")


def main() -> None:
    suite_1_lemma1()
    suite_2_lemmas2_3()
    suite_3_lemma4()
    suite_4_lemmas5_6()
    suite_5_exact_constants()
    print("ALL 5 SUITES PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
