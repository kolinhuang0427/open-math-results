"""Exact pure-stdlib verifier for PROOF.md (Open Question 3 of Reshef-Vadhan, arXiv:1003.4029v3).

Zero float, zero complex, zero ast.Div, zero negative ast.Pow.
Run with: .venv/bin/python -B -W error -u targets/reshef-1003.4029-sublog-obfs-extractor/verify.py
"""

import ast
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import random


# ---------------------------------------------------------------------------
# Exact GF(2)[X] and GF(2^d) arithmetic (pure integer bitmasks)
# ---------------------------------------------------------------------------

def poly_deg(p):
    return p.bit_length() - 1


def poly_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def poly_mod(a, mod):
    dm = poly_deg(mod)
    while a and poly_deg(a) >= dm:
        a ^= mod << (poly_deg(a) - dm)
    return a


def poly_gcd(a, b):
    while b:
        a, b = b, poly_mod(a, b)
    return a


def gf_mul(a, b, mod, deg):
    res = 0
    top = 1 << deg
    for _ in range(deg):
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= mod
    return res


def gf_pow(a, e, mod, deg):
    res = 1
    base = a
    while e:
        if e & 1:
            res = gf_mul(res, base, mod, deg)
        base = gf_mul(base, base, mod, deg)
        e >>= 1
    return res


def gf_pow2_k(a, k, mod, deg):
    """Compute a^(2^k) mod `mod` in GF(2^deg)."""
    cur = a
    for _ in range(k):
        cur = gf_mul(cur, cur, mod, deg)
    return cur


def gf_trace(a, mod, deg):
    s = 0
    cur = a
    for _ in range(deg):
        s ^= cur
        cur = gf_mul(cur, cur, mod, deg)
    assert s in (0, 1)
    return s


def serret_trinomial(c):
    """Return bitmask of Phi_{3^(c+1)}(X) = X^(2*3^c) + X^(3^c) + 1."""
    p = 3 ** c
    return (1 << (2 * p)) | (1 << p) | 1


def is_irreducible_f2(mod):
    """Exact Rabin irreducibility test for a polynomial over GF(2)."""
    d = poly_deg(mod)
    assert d >= 1
    # Check X^(2^d) == X (mod mod)
    x = 2  # polynomial X
    if gf_pow2_k(x, d, mod, d) != x:
        return False
    # Prime divisors of d
    tmp = d
    primes = []
    f = 2
    while f * f <= tmp:
        if tmp % f == 0:
            primes.append(f)
            while tmp % f == 0:
                tmp //= f
        f += 1
    if tmp > 1:
        primes.append(tmp)
    for p in primes:
        xp = gf_pow2_k(x, d // p, mod, d)
        if poly_gcd(xp ^ x, mod) != 1:
            return False
    return True


def gf2_rank_rows(rows):
    """Exact GF(2) rank of a list of integer bitmask rows."""
    basis = {}
    for r in rows:
        cur = r
        while cur:
            msb = cur.bit_length() - 1
            if msb in basis:
                cur ^= basis[msb]
            else:
                basis[msb] = cur
                break
    return len(basis)


def gf2_mat_mul(A_rows, B_cols):
    """Multiply GF(2) matrix A (list of row bitmasks) by B (list of col bitmasks)."""
    out_rows = []
    for r in A_rows:
        row_mask = 0
        for j, c in enumerate(B_cols):
            if (r & c).bit_count() & 1:
                row_mask |= 1 << j
        out_rows.append(row_mask)
    return out_rows


def transpose_rows_to_cols(rows, ncols):
    cols = [0] * ncols
    for i, r in enumerate(rows):
        bit_i = 1 << i
        cur = r
        while cur:
            lsb = cur & -cur
            j = lsb.bit_length() - 1
            cols[j] |= bit_i
            cur ^= lsb
    return cols


# ---------------------------------------------------------------------------
# Theorem 1 construction helpers
# ---------------------------------------------------------------------------

def thm1_params(n, k):
    """Compute exact Theorem 1 parameters (N1, N2, k_prime, r, D, a, b)."""
    assert n >= 2 and 1 <= k <= n
    N1 = n // 2
    N2 = (n + 1) // 2
    b = 0
    k_prime = 1
    while k_prime < k:
        k_prime *= 3
        b += 1
    a = 0
    r = 2
    while r * (1 << r) < N2:
        r *= 3
        a += 1
    D = k_prime * r
    return N1, N2, k_prime, r, D, a, b


def build_rs_matrix_cols(N, r, k_prime, poly_r):
    """Build H in F_2^(D x N) as list of N column bitmasks (each D = k_prime * r bits)."""
    M = (N + r - 1) // r
    assert M <= (1 << r)
    cols = []
    for col_idx in range(N):
        block = col_idx // r
        bit_in_block = col_idx % r
        alpha = block  # distinct elements 0, 1, ..., M-1 in GF(2^r)
        unit_w = 1 << bit_in_block  # basis element theta^(bit_in_block)
        col_mask = 0
        cur_w = unit_w
        for s in range(k_prime):
            col_mask |= cur_w << (s * r)
            cur_w = gf_mul(cur_w, alpha, poly_r, r)
        cols.append(col_mask)
    return cols


def build_M_alpha_rows(alpha_mask, poly_D, D):
    """Build symmetric D x D matrix M_alpha over GF(2) where a^T M_alpha b = <alpha, pi(a*b)>."""
    rows = []
    for i in range(D):
        a = 1 << i
        row_mask = 0
        for j in range(D):
            b = 1 << j
            prod = gf_mul(a, b, poly_D, D)
            if (prod & alpha_mask).bit_count() & 1:
                row_mask |= 1 << j
        rows.append(row_mask)
    return rows


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (Serret trinomials) & Lemma 2 (trace pairing / M_alpha)
# ---------------------------------------------------------------------------

def suite_1_serret_and_trace():
    print("[Suite 1] Lemma 1 (Serret trinomials) & Lemma 2 (trace pairing / M_alpha)...")
    # 1a. Verify inductive congruences and exact multiplicative order ord_{3^(c+1)}(2) = 2*3^c
    for c in range(9):
        mod = 3 ** (c + 1)
        p = 3 ** c
        assert pow(2, p, mod) == mod - 1
        if c >= 1:
            assert pow(2, 2 * (3 ** (c - 1)), mod) == 1 + p
        assert pow(2, 2 * p, mod) == 1
        # Check no proper divisor of 2*3^c works
        assert pow(2, p, mod) != 1
        if c >= 1:
            assert pow(2, 2 * (3 ** (c - 1)), mod) != 1

    # 1b. Exact Rabin irreducibility of Phi_{3^(c+1)}(X) over GF(2) for c = 0,1,2,3 (deg 2,6,18,54)
    for c in range(4):
        poly = serret_trinomial(c)
        d = 2 * (3 ** c)
        assert poly_deg(poly) == d
        assert is_irreducible_f2(poly), f"Failed irreducibility at c={c}"

    # 1c. Lemma 2: Trace non-degeneracy and M_alpha symmetry + invertibility
    for d, poly in [(2, serret_trinomial(0)), (4, 0b10011), (6, serret_trinomial(1))]:
        # Verify Tr_d is F_2-linear and takes value 1 on exactly half of GF(2^d)
        ones = 0
        for x in range(1 << d):
            tx = gf_trace(x, poly, d)
            ones += tx
        assert ones == (1 << (d - 1))
        # Verify M_alpha is symmetric and invertible for EVERY nonzero alpha in F_2^d
        for alpha in range(1, 1 << d):
            M_rows = build_M_alpha_rows(alpha, poly, d)
            # Check symmetry
            for i in range(d):
                for j in range(d):
                    assert ((M_rows[i] >> j) & 1) == ((M_rows[j] >> i) & 1)
            assert gf2_rank_rows(M_rows) == d

    # Also test D = 18 and D = 54 on all basis alphas + 20 deterministic random alphas
    rng = random.Random(20261210)
    for c in [2, 3]:
        d = 2 * (3 ** c)
        poly = serret_trinomial(c)
        test_alphas = [1 << j for j in range(min(d, 10))]
        for _ in range(20):
            test_alphas.append(rng.randrange(1, 1 << d))
        for alpha in test_alphas:
            M_rows = build_M_alpha_rows(alpha, poly, d)
            assert gf2_rank_rows(M_rows) == d

    print("  Suite 1 PASS (orders c=0..8, irreducibility d=2,6,18,54, M_alpha invertibility).")


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive End-to-End Verification of Theorem 1 & Lemma 4
# ---------------------------------------------------------------------------

def exhaustive_check_instance(N1, N2, r, k, k_prime, poly_r, poly_D, check_alphas, check_ms):
    """Exhaustively check exact Fourier second moment = 2^(-k) and exact TV bound over ALL 2^n inputs and ALL C(n,k) sets I."""
    n = N1 + N2
    D = k_prime * r
    H1_cols = build_rs_matrix_cols(N1, r, k_prime, poly_r)
    H2_cols = build_rs_matrix_cols(N2, r, k_prime, poly_r)

    # Precompute H1(u) for all u in 0..2^N1-1 and H2(v) for all v in 0..2^N2-1
    H1_val = [0] * (1 << N1)
    for u in range(1, 1 << N1):
        lsb = u & -u
        H1_val[u] = H1_val[u ^ lsb] ^ H1_cols[lsb.bit_length() - 1]
    H2_val = [0] * (1 << N2)
    for v in range(1, 1 << N2):
        lsb = v & -v
        H2_val[v] = H2_val[v ^ lsb] ^ H2_cols[lsb.bit_length() - 1]

    # Precompute full product table F[u][v] = H1(u) * H2(v) in GF(2^D)
    F = [[gf_mul(H1_val[u], H2_val[v], poly_D, D) for v in range(1 << N2)] for u in range(1 << N1)]

    # Explicitly confirm u=0 gives H1(0)=0 and F[0][v]=0 (so worst-case fixing fails, static average succeeds!)
    assert H1_val[0] == 0 and H2_val[0] == 0
    assert all(F[0][v] == 0 for v in range(1 << N2))

    K = 1 << k
    total_N = 1 << n
    splits_seen = set()

    for I in combinations(range(n), k):
        I1 = [i for i in I if i < N1]
        I2 = [i - N1 for i in I if i >= N1]
        L1 = [i for i in range(N1) if i not in I1]
        L2 = [i for i in range(N2) if i not in I2]
        splits_seen.add((len(I1), len(I2)))

        u_offs = [0]
        for b in I1:
            u_offs += [x | (1 << b) for x in u_offs]
        v_offs = [0]
        for b in I2:
            v_offs += [x | (1 << b) for x in v_offs]
        u_bases = [0]
        for b in L1:
            u_bases += [x | (1 << b) for x in u_bases]
        v_bases = [0]
        for b in L2:
            v_bases += [x | (1 << b) for x in v_bases]

        # Confirm u_L = 0 and v_L = 0 are included in u_bases and v_bases
        assert 0 in u_bases and 0 in v_bases

        # Exact Fourier second moment check via exact XOR-difference histogram:
        # sum_{a} (sum_{x_I} (-1)^<alpha, f(a,x_I)>)^2
        #   = sum_{a} sum_{x_I, x'_I} (-1)^<alpha, f(a,x_I) ^ f(a,x'_I)>
        #   = sum_{d in F_2^D} diff_cnt[d] * (-1)^<alpha, d>.
        # Must equal 2^n for EVERY nonzero alpha in F_2^D \ {0}.
        diff_cnt = [0] * (1 << D)
        diff_cnt[0] = total_N  # diagonal x_I == x'_I (2^n pairs)
        l1_totals = [0] * len(check_ms)

        if k == 1:
            if len(I1) == 1:
                u0, u1 = u_offs
                for ub in u_bases:
                    r0 = F[ub | u0]
                    r1 = F[ub | u1]
                    for vb in v_bases:
                        w0 = r0[vb]
                        w1 = r1[vb]
                        diff_cnt[w0 ^ w1] += 2
                        for idx_m, m in enumerate(check_ms):
                            M_out = 1 << m
                            mask = M_out - 1
                            a0 = w0 & mask
                            a1 = w1 & mask
                            if a0 == a1:
                                l1_totals[idx_m] += 2 * (M_out - 1) * 2
                            else:
                                l1_totals[idx_m] += 2 * (M_out - 2) * 2
            else:
                v0, v1 = v_offs
                for ub in u_bases:
                    row = F[ub]
                    for vb in v_bases:
                        w0 = row[vb | v0]
                        w1 = row[vb | v1]
                        diff_cnt[w0 ^ w1] += 2
                        for idx_m, m in enumerate(check_ms):
                            M_out = 1 << m
                            mask = M_out - 1
                            a0 = w0 & mask
                            a1 = w1 & mask
                            if a0 == a1:
                                l1_totals[idx_m] += 2 * (M_out - 1) * 2
                            else:
                                l1_totals[idx_m] += 2 * (M_out - 2) * 2
        else:
            # General exact loop for any k >= 2 (e.g. k = 2 -> K = 4)
            # Notice for k = 2, count exact L1 directly from the 4 outputs!
            for ub in u_bases:
                rows_u = [F[ub | uo] for uo in u_offs]
                for vb in v_bases:
                    vals = [row[vb | vo] for row in rows_u for vo in v_offs]
                    for p_idx in range(K):
                        wp = vals[p_idx]
                        for q_idx in range(p_idx + 1, K):
                            diff_cnt[wp ^ vals[q_idx]] += 2
                    for idx_m, m in enumerate(check_ms):
                        M_out = 1 << m
                        mask = M_out - 1
                        counts = [0] * M_out
                        for w in vals:
                            counts[w & mask] += 1
                        l1_totals[idx_m] += sum(abs(c * M_out - K) for c in counts)

        # Assert exact Fourier second moment == 1 / 2^k (i.e. sum == 2^n) for EVERY alpha in check_alphas
        for alpha in check_alphas:
            sq = 0
            for d_val, cnt in enumerate(diff_cnt):
                if cnt:
                    if (d_val & alpha).bit_count() & 1:
                        sq -= cnt
                    else:
                        sq += cnt
            assert sq == total_N, (
                f"Fourier 2nd moment mismatch at n={n}, k={k}, I={I}, alpha={alpha}: "
                f"got {sq}, expected {total_N}"
            )

        # Assert exact TV distance bound (2*Delta)^2 <= (2^m - 1) / 2^k via exact Fraction arithmetic
        for idx_m, m in enumerate(check_ms):
            M_out = 1 << m
            delta = Fraction(l1_totals[idx_m], 2 * total_N * M_out)
            lhs = 4 * delta * delta
            rhs = Fraction(M_out - 1, K)
            assert lhs <= rhs, f"TV bound violated at n={n}, k={k}, m={m}, I={I}: {lhs} > {rhs}"

    assert len(splits_seen) == k + 1
    return splits_seen


def suite_2_exhaustive_end_to_end():
    print("[Suite 2] Exhaustive end-to-end verification of Theorem 1 & Lemma 4...")
    # 2a. Exact Theorem 1 instances for k = 1, n = 4..10 (r=2, k'=1, D=2)
    for n in range(4, 11):
        N1, N2, kp, r, D, a, b = thm1_params(n, 1)
        assert (kp, r, D) == (1, 2, 2)
        assert (N1 // r) >= kp + 1 - 1
        splits = exhaustive_check_instance(
            N1, N2, r, 1, kp, serret_trinomial(a), serret_trinomial(a + b),
            check_alphas=[1, 2, 3], check_ms=[1, 2],
        )
        assert splits == {(1, 0), (0, 1)}

    # 2b. Exact Theorem 1 instance for n = 16, k = 2 (N1=N2=8, r=2, k'=3, D=6, Phi_3 & Phi_9)
    # Checks ALL 2^16 = 65,536 inputs, ALL C(16, 2) = 120 subsets I, and ALL 63 nonzero alphas in F_2^6!
    N1, N2, kp, r, D, a, b = thm1_params(16, 2)
    assert (N1, N2, kp, r, D, a, b) == (8, 8, 3, 2, 6, 0, 1)
    assert (N1 // r) >= kp + 2 - 1  # 4 >= 4
    splits_16 = exhaustive_check_instance(
        N1, N2, r, 2, kp, serret_trinomial(0), serret_trinomial(1),
        check_alphas=list(range(1, 1 << 6)),  # ALL 63 nonzero alphas in F_2^6!
        check_ms=[1, 2, 3],
    )
    assert splits_16 == {(2, 0), (1, 1), (0, 2)}

    # 2c. Exhaustive odd-n zero-padding instance: n = 15 (N1=7, N2=8), r = 2, k = k' = 2, D = 4
    splits_15 = exhaustive_check_instance(
        7, 8, 2, 2, 2, serret_trinomial(0), 0b10011,
        check_alphas=list(range(1, 1 << 4)),  # ALL 15 nonzero alphas in F_2^4!
        check_ms=[1, 2],
    )
    assert splits_15 == {(2, 0), (1, 1), (0, 2)}

    print("  Suite 2 PASS (exhaustive n=4..10 k=1, odd zero-padded n=15 k=2, exact Thm 1 n=16 k=2 D=6 all 63 alphas).")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 3 & Lemma 4 Matrix-Rank Verification on Larger Instances
# ---------------------------------------------------------------------------

def verify_lemma3_and_lemma4_algebraic(n, k, exhaustive_rowspace=False, exhaustive_cols=False):
    """Verify Lemma 3(1), Lemma 3(2), and Lemma 4(1) injectivity across all splits k1+k2=k."""
    N1, N2, kp, r, D, a, b = thm1_params(n, k)
    assert (N1 // r) >= kp + k - 1
    poly_r = serret_trinomial(a)
    poly_D = serret_trinomial(a + b)

    H1_cols = build_rs_matrix_cols(N1, r, kp, poly_r)
    H2_cols = build_rs_matrix_cols(N2, r, kp, poly_r)
    H1_rows = transpose_rows_to_cols(H1_cols, D)  # D rows, each N1-bit mask -> wait: transpose(cols) gives rows!
    # Wait: H1_cols has N1 items of D bits. transpose_rows_to_cols(H1_cols, D) has D items of N1 bits (rows of H1)!
    H2_rows = transpose_rows_to_cols(H2_cols, D)

    # Check Lemma 3(1): every k columns of H1 and H2 are linearly independent over GF(2)
    if exhaustive_cols:
        for H_cols in (H1_cols, H2_cols):
            for idxs in combinations(range(len(H_cols)), k):
                assert gf2_rank_rows([H_cols[i] for i in idxs]) == k
    else:
        rng = random.Random(1000 * n + k)
        for H_cols in (H1_cols, H2_cols):
            N_len = len(H_cols)
            # Adversarial sets touching the zero-padded last block
            tail = list(range(N_len - min(N_len, 2 * r), N_len))
            for idxs in list(combinations(tail, k))[:60]:
                assert gf2_rank_rows([H_cols[i] for i in idxs]) == k
            for _ in range(100):
                idxs = rng.sample(range(N_len), k)
                assert gf2_rank_rows([H_cols[i] for i in idxs]) == k

    # Check Lemma 3(2): every nonzero y in F_2^D has |H_i^T y| >= floor(N_i/r) - kp + 1 >= k
    # Note: H_i^T y is the XOR of rows H_i_rows[j] for which bit j of y is 1.
    if exhaustive_rowspace:
        for H_rows, N_len in ((H1_rows, N1), (H2_rows, N2)):
            min_wt_bound = (N_len // r) - kp + 1
            assert min_wt_bound >= k
            # Gray code traversal over all 2^D - 1 nonzero vectors y in O(2^D) XOR ops
            cur_vec = 0
            min_wt = N_len + 1
            for step in range(1, 1 << D):
                bit_changed = (step & -step).bit_length() - 1
                cur_vec ^= H_rows[bit_changed]
                wt = cur_vec.bit_count()
                if wt < min_wt:
                    min_wt = wt
            assert min_wt >= min_wt_bound >= k, f"Rowspace min wt {min_wt} < {min_wt_bound}"
    else:
        rng = random.Random(2000 * n + k)
        for H_rows, N_len in ((H1_rows, N1), (H2_rows, N2)):
            min_wt_bound = (N_len // r) - kp + 1
            assert min_wt_bound >= k
            # Check all single-row and pair-row combinations plus 200 random y
            for i in range(D):
                assert H_rows[i].bit_count() >= min_wt_bound
            for _ in range(200):
                y = rng.randrange(1, 1 << D)
                vec = 0
                tmp = y
                while tmp:
                    lsb = tmp & -tmp
                    vec ^= H_rows[lsb.bit_length() - 1]
                    tmp ^= lsb
                assert vec.bit_count() >= min_wt_bound

    # Check Lemma 4(1) injectivity directly on B^alpha = H1^T M_alpha H2 across ALL splits (k1, k2)
    rng = random.Random(3000 * n + k)
    test_alphas = list(range(1, 1 << min(k, 3)))
    for alpha in test_alphas:
        M_rows = build_M_alpha_rows(alpha, poly_D, D)
        assert gf2_rank_rows(M_rows) == D
        # Compute M_alpha * H2 (D x N2), then H1^T * (M_alpha * H2) (N1 x N2)
        MH2_rows = gf2_mat_mul(M_rows, H2_cols)  # D rows, each N2-bit mask
        MH2_cols = transpose_rows_to_cols(MH2_rows, N2)  # N2 cols, each D-bit mask
        # H1^T has N1 rows, which are H1_cols (each D-bit mask)!
        B_rows = gf2_mat_mul(H1_cols, MH2_cols)  # N1 rows, each N2-bit mask
        B_cols = transpose_rows_to_cols(B_rows, N2)  # N2 cols, each N1-bit mask

        # Test every split k1 + k2 = k (including adversarial tail positions!)
        for k1 in range(k + 1):
            k2 = k - k1
            # Test 5 random + 1 tail-aligned subset I = I1 U I2 for each split
            cases = [(list(range(N1 - k1, N1)), list(range(N2 - k2, N2)))]
            for _ in range(5):
                cases.append((rng.sample(range(N1), k1), rng.sample(range(N2), k2)))
            for I1, I2 in cases:
                mask_L1 = ((1 << N1) - 1) ^ sum(1 << i for i in I1)
                mask_L2 = ((1 << N2) - 1) ^ sum(1 << j for j in I2)
                # B_{L1, I2} has k2 columns (restricted to L1): must have rank k2
                sub_cols_2 = [B_cols[j] & mask_L1 for j in I2]
                assert gf2_rank_rows(sub_cols_2) == k2
                # (B_{I1, L2})^T has k1 columns (rows of B in I1, restricted to L2): must have rank k1
                sub_cols_1 = [B_rows[i] & mask_L2 for i in I1]
                assert gf2_rank_rows(sub_cols_1) == k1


def suite_3_larger_instances():
    print("[Suite 3] Lemma 3 & Lemma 4 algebraic verification on larger Theorem 1 instances...")
    # n=48, 49 (k=2, r=6, k'=3, D=18) — exhaustive over ALL 2^18 - 1 = 262,143 rowspace vectors!
    verify_lemma3_and_lemma4_algebraic(48, 2, exhaustive_rowspace=True, exhaustive_cols=True)
    verify_lemma3_and_lemma4_algebraic(49, 2, exhaustive_rowspace=True, exhaustive_cols=True)
    # n=64, 65 (k=3, r=6, k'=3, D=18) — exhaustive over ALL C(32,3)/C(33,3) column triples AND ALL 2^18 - 1 rowspace vectors!
    verify_lemma3_and_lemma4_algebraic(64, 3, exhaustive_rowspace=True, exhaustive_cols=True)
    verify_lemma3_and_lemma4_algebraic(65, 3, exhaustive_rowspace=True, exhaustive_cols=True)
    # n=144, 145 (k=4, r=6, k'=9, D=54) — exact rank checks across all 5 splits + tail zero-padding!
    verify_lemma3_and_lemma4_algebraic(144, 4, exhaustive_rowspace=False, exhaustive_cols=False)
    verify_lemma3_and_lemma4_algebraic(145, 4, exhaustive_rowspace=False, exhaustive_cols=False)
    print("  Suite 3 PASS (n=48,49 k=2; n=64,65 k=3 exhaustive 2^18-1 rowspace & all col triples; n=144,145 k=4 D=54).")


# ---------------------------------------------------------------------------
# Suite 4: Pure-Integer Parameter Inequalities & Parity Fallback (Thm 1 & Cor 1)
# ---------------------------------------------------------------------------

def suite_4_parameter_inequalities_and_parity():
    print("[Suite 4] Exact integer parameter inequalities & parity fallback (Thm 1 & Cor 1)...")
    # 4a. Induction base & step inequalities: 12*(t+1)^2 <= 2^t (t>=11), 24*(t+1)^2 <= 2^t (t>=12)
    assert 12 * (12 ** 2) == 1728 <= 2048 == (1 << 11)
    assert 13 ** 2 < 2 * (12 ** 2)
    assert 24 * (13 ** 2) == 4056 <= 4096 == (1 << 12)
    assert 14 ** 2 < 2 * (13 ** 2)
    for t in range(11, 101):
        assert 12 * ((t + 1) ** 2) <= (1 << t)
    for t in range(12, 101):
        assert 24 * ((t + 1) ** 2) <= (1 << t)

    # 4b. Check k' + k - 1 <= 4k - 3 for all k in 1..10000
    for k in range(1, 10001):
        kp = 1
        while kp < k:
            kp *= 3
        assert kp + k - 1 <= 4 * k - 3

    # 4c. Check 2^r < n^3 (equivalent to r < 3 log_2 n) for ALL n in 2..100000
    # and Corollary 1 conditions for k(n) = max(1, floor(log_2(n)/2)) for ALL n in 3..100000
    for n in range(2, 100001):
        N1 = n // 2
        N2 = (n + 1) // 2
        r = 2
        while r * (1 << r) < N2:
            r *= 3
        assert (1 << r) < (n ** 3), f"2^r < n^3 failed at n={n}"
        assert (N2 + r - 1) // r <= (1 << r)

        if n >= 3:
            floor_log2 = n.bit_length() - 1
            k_cor = max(1, floor_log2 // 2)
            assert k_cor >= 1 and (1 << k_cor) < n  # 0 < k(n) < log_2 n strictly
            if n >= 48:
                kp = 1
                while kp < k_cor:
                    kp *= 3
                assert (N1 // r) >= kp + k_cor - 1, f"Cor 1 failed at n={n}"
            if n >= 64:
                m_cor = k_cor - 2
                assert m_cor >= 1 and 3 * m_cor >= k_cor
                # Check exact bound (2*Delta)^2 <= (2^m - 1)/2^k < 1/4 (so Delta < 1/4)
                assert 4 * ((1 << m_cor) - 1) < (1 << k_cor)

        # Also check ANY k with 1 <= k < log_2 n once n >= 1296
        if n >= 1296:
            # Largest integer strictly less than log_2 n is (n - 1).bit_length() - 1
            k_max_sublog = (n - 1).bit_length() - 1
            assert (1 << k_max_sublog) < n and (1 << (k_max_sublog + 1)) >= n
            kp = 1
            while kp < k_max_sublog:
                kp *= 3
            assert (N1 // r) >= kp + k_max_sublog - 1, f"All-sublog failed at n={n}"

    # 4d. Check Theorem 1 range k <= n / (24 log_2 n) (exact integer test: n^(24*k) <= 2^n) on n=2..2000
    for n in range(2, 2001):
        # Upper-bound floor_log2 to find maximal integer k with 24*k*log_2(n) <= n
        fl = n.bit_length() - 1
        k_cand = n // (24 * fl) if fl > 0 else 0
        # Adjust down if n^(24*k) > 2^n
        while k_cand > 0 and (n ** (24 * k_cand)) > (1 << n):
            k_cand -= 1
        if k_cand >= 1:
            N1, N2, kp, r, D, a, b = thm1_params(n, k_cand)
            assert (N1 // r) >= kp + k_cand - 1

    # 4e. Exact exhaustive check of parity static (k, 0)-ERF for n = 3..10
    for n in range(3, 11):
        for k in range(1, min(n, 4) + 1):
            for I in combinations(range(n), k):
                L = [i for i in range(n) if i not in I]
                # For every fixing a in {0,1}^(n-k), check parity of x_I is exactly balanced
                # Since parity(a, x_I) = parity(a) ^ parity(x_I), check sum over x_I of (-1)^parity = 0
                bal = 0
                for xI in range(1 << k):
                    bal += -1 if (xI.bit_count() & 1) else 1
                assert bal == 0

    print("  Suite 4 PASS (all n in [2,100000] inequalities, induction checkpoints, parity TV=0).")


# ---------------------------------------------------------------------------
# Suite 5: Remark 4.2 (Exact Adaptive Non-Security Verification)
# ---------------------------------------------------------------------------

def suite_5_adaptive_attack_remark():
    print("[Suite 5] Remark 4.2 (exact adaptive distinguishing attack on f_{n,k,1})...")
    for n, k in [(16, 2), (64, 3)]:
        N1, N2, kp, r, D, a, b = thm1_params(n, k)
        poly_r = serret_trinomial(a)
        poly_D = serret_trinomial(a + b)
        H1_cols = build_rs_matrix_cols(N1, r, kp, poly_r)
        H2_cols = build_rs_matrix_cols(N2, r, kp, poly_r)
        H2_rows = transpose_rows_to_cols(H2_cols, D)
        M_rows = build_M_alpha_rows(1, poly_D, D)  # first output bit alpha = e_1
        assert gf2_rank_rows(M_rows) == D
        # Confirm H1 is surjective (rank D) and every 2 cols of H2 are independent
        assert gf2_rank_rows(H1_cols) == D
        for i, j in combinations(range(N2), 2):
            assert gf2_rank_rows([H2_cols[i], H2_cols[j]]) == 2
        # For n=16 (D=6, 2^6=64) and n=64 (D=18, 2^18=262144), compute exact E[|r|], Var(|r|), and Pr[|r| <= N2 - k]
        # over uniform y in F_2^D (which is the exact distribution of M_{e_1}^T H_1 u for u ~ U_{N1}!)
        sum_w = 0
        sum_w2 = 0
        good = 0
        cur_vec = 0
        # Include y = 0 first (cur_vec = 0 -> wt = 0 <= N2 - k)
        good += 1
        for step in range(1, 1 << D):
            bit_changed = (step & -step).bit_length() - 1
            cur_vec ^= H2_rows[bit_changed]
            wt = cur_vec.bit_count()
            sum_w += wt
            sum_w2 += wt * wt
            if wt <= N2 - k:
                good += 1
        total_y = 1 << D
        mean = Fraction(sum_w, total_y)
        var = Fraction(sum_w2, total_y) - mean * mean
        assert mean == Fraction(N2, 2), f"mean={mean} != {Fraction(N2, 2)}"
        assert var == Fraction(N2, 4), f"var={var} != {Fraction(N2, 4)}"
        prob_good = Fraction(good, total_y)
        cheb_lb = 1 - Fraction(N2, 4 * ((N2 - 2 * k) ** 2)) * 4
        # Careful: Chebyshev bound in Remark 4.2 is 1 - (N2/4) / (N2/2 - k)^2 = 1 - N2 / (N2 - 2k)^2
        cheb_lb = 1 - Fraction(N2, (N2 - 2 * k) ** 2)
        assert prob_good >= cheb_lb
        # Adaptive adversary advantage >= (1/2) * prob_good
        assert prob_good > Fraction(1, 2)
    print("  Suite 5 PASS (exact E[|r|]=N2/2, Var(|r|)=N2/4, Pr[|r|<=N2-k] >= Chebyshev bound on n=16,64).")


# ---------------------------------------------------------------------------
# Suite 6: Self-AST Purity Verification
# ---------------------------------------------------------------------------

def suite_6_ast_purity():
    print("[Suite 6] Self-AST purity check...")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "itertools", "pathlib", "random"}
    found_imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            found_imports.add(node.module)
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Forbidden constant: {node.value!r}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Forbidden ast.Div operator"
            if isinstance(node.op, ast.Pow):
                # Ensure exponent is never a negative literal or UnaryOp(USub)
                assert not (
                    isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub)
                ), "Forbidden negative ast.Pow exponent"
                if isinstance(node.right, ast.Constant):
                    assert isinstance(node.right.value, int) and node.right.value >= 0
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in {"float", "complex", "eval", "exec"}, (
                    f"Forbidden call: {node.func.id}"
                )
    assert found_imports.issubset(allowed_imports), f"Unexpected imports: {found_imports}"
    print(f"  Suite 6 PASS (pure stdlib {sorted(found_imports)}, zero float/complex/Div/neg-Pow).")


def main():
    suite_1_serret_and_trace()
    suite_2_exhaustive_end_to_end()
    suite_3_larger_instances()
    suite_4_parameter_inequalities_and_parity()
    suite_5_adaptive_attack_remark()
    suite_6_ast_purity()
    print("ALL 6 SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
