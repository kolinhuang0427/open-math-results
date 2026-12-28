#!/usr/bin/env python3
"""Exact-arithmetic (zero-float) verification for PROOF.md of
arvind-mukhopadhyay-0804.0957-vv-derandomization.

Checks:
  CHECK_1: Lemma 1.0 & Thms 1.1/1.3 (F2-nullspace VV-Hyp 2 avoidance + exact thresholds)
  CHECK_2: Cor 1.4 (Isolation Hyp 2 weight-slice F2-nullspace avoidance + exact thresholds)
  CHECK_3: Thm 2.1 (Search- and decision-to-parity reduction on concrete circuits)
  CHECK_4: Thms 2.3/2.4 (Complement gadget for Parity-SAT + exact EEXP circuit-count bound)
  CHECK_5: Thm 2.5 (Degree-Bounded Subspace Collapse over F2)
  CHECK_6: Thm 3.1 (Exact Hankel rank identity rank_F(H) = 2^r over Q, F2, F3, F5 + I_{2^r})
  CHECK_7: Thm 3.2 (Parsimonious strict-3CNF gadget, fixed-formula 3-SAT sum, and Permanent sum)
"""

from fractions import Fraction
from itertools import product, permutations
import random
import sys


# ---------------------------------------------------------------------------
# Exact Linear Algebra Helpers (F2, Fp, Q)
# ---------------------------------------------------------------------------

def rref_f2_bitrows(rows, ncols):
    """Exact Gauss-Jordan elimination over F2 using Python int bitmasks.
    Column c (0 <= c < ncols) corresponds to bit c.
    Returns (rref_rows, pivot_cols).
    """
    mat = [r for r in rows]
    pivots = []
    r_idx = 0
    for col in range(ncols):
        bit = 1 << col
        piv = None
        for i in range(r_idx, len(mat)):
            if mat[i] & bit:
                piv = i
                break
        if piv is None:
            continue
        mat[r_idx], mat[piv] = mat[piv], mat[r_idx]
        piv_row = mat[r_idx]
        for i in range(len(mat)):
            if i != r_idx and (mat[i] & bit):
                mat[i] ^= piv_row
        pivots.append(col)
        r_idx += 1
        if r_idx == len(mat):
            break
    return mat[:r_idx], pivots


def canonical_nullspace_vector_f2(rows, ncols):
    """Lemma 1.0: canonical nonzero vector x* in ker_F2(M) with x*[min(F)] = 1
    and x*[j] = 0 for all other free columns j in F.
    Returns list of 0/1 ints of length ncols.
    """
    rref_rows, pivots = rref_f2_bitrows(rows, ncols)
    piv_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    assert len(free_cols) >= 1, "Nullspace is trivial!"
    j_star = free_cols[0]
    x = [0] * ncols
    x[j_star] = 1
    for r_idx, pcol in enumerate(pivots):
        if (rref_rows[r_idx] >> j_star) & 1:
            x[pcol] = 1
    # Direct verification against every original row
    x_mask = 0
    for c, val in enumerate(x):
        if val:
            x_mask |= (1 << c)
    assert x_mask != 0
    for row in rows:
        assert ((row & x_mask).bit_count() & 1) == 0
    return x


def rank_f2_matrix(mat, ncols):
    _, pivots = rref_f2_bitrows(mat, ncols)
    return len(pivots)


def rank_mod_p(matrix, p):
    """Exact rank of matrix (list of list of ints) over F_p (p prime)."""
    if not matrix or not matrix[0]:
        return 0
    m = len(matrix)
    n = len(matrix[0])
    a = [[v % p for v in row] for row in matrix]
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if a[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        inv = pow(a[r][col], p - 2, p)
        a[r] = [(val * inv) % p for val in a[r]]
        for i in range(m):
            if i != r and a[i][col] != 0:
                factor = a[i][col]
                a[i] = [(a[i][j] - factor * a[r][j]) % p for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def rank_Q(matrix):
    """Exact rank of matrix (list of list of ints) over Q using Fraction."""
    if not matrix or not matrix[0]:
        return 0
    m = len(matrix)
    n = len(matrix[0])
    a = [[Fraction(v) for v in row] for row in matrix]
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if a[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        piv_val = a[r][col]
        a[r] = [val / piv_val for val in a[r]]
        for i in range(m):
            if i != r and a[i][col] != 0:
                factor = a[i][col]
                a[i] = [a[i][j] - factor * a[r][j] for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def dot_f2(u, v):
    return (u & v).bit_count() & 1


def enumerate_subspace_f2(w_list, n):
    """Return list of all v in {0..2^n-1} with v . w = 0 for all w in w_list."""
    res = []
    for v in range(1 << n):
        ok = True
        for w in w_list:
            if dot_f2(v, w) != 0:
                ok = False
                break
        if ok:
            res.append(v)
    return res


def enumerate_affine_f2(w_list, b_list, n):
    """Return list of all v in {0..2^n-1} with v . w_j = b_j."""
    res = []
    for v in range(1 << n):
        ok = True
        for w, b in zip(w_list, b_list):
            if dot_f2(v, w) != b:
                ok = False
                break
        if ok:
            res.append(v)
    return res


# ---------------------------------------------------------------------------
# CHECK 1: Lemma 1.0 & Theorems 1.1 / 1.3 (VV-Hypothesis 2)
# ---------------------------------------------------------------------------

def check_1_vv_hyp2():
    rng = random.Random(20080409)
    # 1a: Verify exact integer threshold n * 2^(n/2) + 1 < 2^n - 1 for n >= 8
    # Using exact integer inequality: (n * 2^(n//2) if even; for odd n, n^2 * 2^n < (2^n - 2)^2)
    for n in range(8, 41):
        # Exact check without floats: (n * 2^(n/2))^2 < (2^n - 2)^2  <=>  n^2 * 2^n < (2^n - 2)^2
        lhs_sq = (n * n) * (1 << n)
        rhs_sq = ((1 << n) - 2) * ((1 << n) - 2)
        assert lhs_sq < rhs_sq, f"Threshold failed at n={n}"

    # 1b: Linear and affine VV families on n in {3, 4, 5, 6}
    for n, t in [(3, 1), (4, 3), (5, 5), (6, 8)]:
        ncols = (1 << n) - 1  # U = {1, ..., 2^n - 1} (excludes 0^n)
        assert t * n + 1 < ncols

        # Linear case
        tuples_W = [[rng.randrange(1 << n) for _ in range(n)] for _ in range(t)]
        rows = [(1 << ncols) - 1]  # H_0 = U
        subspaces = [list(range(1 << n))]
        for W in tuples_W:
            for i in range(1, n + 1):
                H = enumerate_subspace_f2(W[:i], n)
                subspaces.append(H)
                mask = 0
                for v in H:
                    if v != 0:
                        mask |= (1 << (v - 1))
                rows.append(mask)
        x = canonical_nullspace_vector_f2(rows, ncols)
        S = {v for v in range(1, 1 << n) if x[v - 1] == 1}
        assert len(S) >= 2 and (len(S) % 2 == 0) and (0 not in S)
        for H in subspaces:
            inter = len(S.intersection(H))
            assert inter % 2 == 0 and inter != 1

        # Affine case
        tuples_A = [
            ([rng.randrange(1 << n) for _ in range(n)], [rng.randrange(2) for _ in range(n)])
            for _ in range(t)
        ]
        rows_aff = [(1 << ncols) - 1]
        aff_spaces = [list(range(1 << n))]
        for W, B in tuples_A:
            for i in range(1, n + 1):
                A = enumerate_affine_f2(W[:i], B[:i], n)
                aff_spaces.append(A)
                mask = 0
                for v in A:
                    if v != 0:
                        mask |= (1 << (v - 1))
                rows_aff.append(mask)
        x_aff = canonical_nullspace_vector_f2(rows_aff, ncols)
        S_aff = {v for v in range(1, 1 << n) if x_aff[v - 1] == 1}
        assert len(S_aff) >= 2 and (len(S_aff) % 2 == 0) and (0 not in S_aff)
        for A in aff_spaces:
            inter = len(S_aff.intersection(A))
            assert inter % 2 == 0 and inter != 1

    # 1c: Theorem 1.2 explicit {0,1}-coefficient noncommutative polynomial support on V_n
    # Check threshold n * ceil(log2 n) * n^(n/2) + 1 < n^n - 1 for n = 4..20
    for n in range(4, 21):
        b = (n - 1).bit_length()
        n_prime = n * b
        # Squared check: (n_prime)^2 * n^n < (n^n - 2)^2
        n_pow_n = n ** n
        assert (n_prime * n_prime) * n_pow_n < (n_pow_n - 2) ** 2, f"Thm 1.2 threshold failed at n={n}"

    # Construct actual f_n for n=3 (V_3 size 26, n'=6, t=3) and n=4 (V_4 size 255, n'=8, t=20)
    for n, t in [(3, 3), (4, 20)]:
        b = (n - 1).bit_length()
        n_prime = n * b
        V_n = []
        for alpha in product(range(n), repeat=n):
            code = 0
            for k, ak in enumerate(alpha):
                code |= (ak << (k * b))
            if code != 0:
                V_n.append(code)
        assert len(V_n) == (n ** n) - 1
        V_idx = {code: idx for idx, code in enumerate(V_n)}
        ncols_nc = len(V_n)
        assert t * n_prime + 1 < ncols_nc

        tuples_W = [[rng.randrange(1 << n_prime) for _ in range(n_prime)] for _ in range(t)]
        rows_nc = [(1 << ncols_nc) - 1]  # V_n itself
        for W in tuples_W:
            for i in range(1, n_prime + 1):
                mask = 0
                for idx, code in enumerate(V_n):
                    if all(dot_f2(code, w) == 0 for w in W[:i]):
                        mask |= (1 << idx)
                rows_nc.append(mask)
        x_nc = canonical_nullspace_vector_f2(rows_nc, ncols_nc)
        S_f = {V_n[idx] for idx, bit in enumerate(x_nc) if bit == 1}
        assert len(S_f) >= 2 and (len(S_f) % 2 == 0) and (0 not in S_f)
        for W in tuples_W:
            for i in range(0, n_prime + 1):
                inter = sum(1 for code in S_f if all(dot_f2(code, w) == 0 for w in W[:i]))
                assert inter % 2 == 0 and inter != 1

    print("CHECK_1 (Lemma 1.0 & Thms 1.1/1.2/1.3 VV-Hyp 2 F2-nullspace + thresholds): PASS")


# ---------------------------------------------------------------------------
# CHECK 2: Corollary 1.4 (Upgrading AM08 Isolation Hypothesis 2)
# ---------------------------------------------------------------------------

def check_2_isolation_hyp2_upgrade():
    # 2a: Exact integer threshold 2 n^2 * 2^(n/2) < 2^n - 1 for n = 19..60 (PROOF uses n >= 20)
    # Squared form: 4 * n^4 * 2^n < (2^n - 1)^2
    for n in range(19, 61):
        lhs_sq = 4 * (n ** 4) * (1 << n)
        rhs_sq = ((1 << n) - 1) ** 2
        assert lhs_sq < rhs_sq, f"Isolation threshold failed at n={n}"
    # Confirm n=18 is below threshold (tightness check)
    assert 4 * (18 ** 4) * (1 << 18) >= ((1 << 18) - 1) ** 2

    # 2b: Weight-slice F2-nullspace construction on n in {5, 6, 7}
    # Note: for a given w: [n] -> [2n], only occupied weight slices matter;
    # here we pick t weight functions such that E = sum(distinct weights) < 2^n - 1
    rng = random.Random(20080410)
    for n, t in [(5, 1), (6, 1), (7, 2)]:
        ncols = (1 << n) - 1
        # Use weight range [1..n] for small n=5,6 and [1..2n] for n=7 (so 2*n^2*t or occupied slices < 2^n - 1)
        w_max = n if n <= 6 else 2 * n
        weight_fns = [[rng.randrange(1, w_max + 1) for _ in range(n)] for _ in range(t)]
        rows = []
        slices_by_fn = []
        for w in weight_fns:
            by_wt = {}
            for v in range(1, 1 << n):
                wt = sum(w[j] for j in range(n) if (v >> j) & 1)
                by_wt.setdefault(wt, []).append(v)
            slices_by_fn.append(by_wt)
            for wt, elems in sorted(by_wt.items()):
                mask = 0
                for v in elems:
                    mask |= (1 << (v - 1))
                rows.append(mask)
        assert len(rows) < ncols
        x = canonical_nullspace_vector_f2(rows, ncols)
        S = {v for v in range(1, 1 << n) if x[v - 1] == 1}
        assert len(S) >= 2 and (0 not in S)
        for w, by_wt in zip(weight_fns, slices_by_fn):
            for wt, elems in by_wt.items():
                assert len(S.intersection(elems)) % 2 == 0
            # Check minimum weight specifically
            min_wt = min(sum(w[j] for j in range(n) if (v >> j) & 1) for v in S)
            min_set = [v for v in S if sum(w[j] for j in range(n) if (v >> j) & 1) == min_wt]
            assert len(min_set) >= 2 and len(min_set) % 2 == 0

    print("CHECK_2 (Cor 1.4 Isolation Hyp 2 weight-slice F2-nullspace + thresholds): PASS")


# ---------------------------------------------------------------------------
# CHECK 3: Theorem 2.1 (Search- and Decision-to-Parity Reduction)
# ---------------------------------------------------------------------------

def check_3_vv_hyp1_parity_reduction():
    rng = random.Random(20080411)

    def run_vv_parity_search(S_C, n, tuples_W):
        """Simulate Theorem 2.1 parallel Parity-SAT decision and search."""
        dec_any = False
        found_witness = None
        for W in tuples_W:
            for i in range(0, n + 1):
                H = enumerate_subspace_f2(W[:i], n)
                # Parity-SAT(C ^ H_i)
                par_all = sum(1 for v in H if v in S_C) & 1
                if par_all == 1:
                    dec_any = True
                # Bit-by-bit extraction via Parity-SAT(C ^ H_i ^ v_b)
                cand = 0
                for b in range(n):
                    par_b = sum(1 for v in H if (v in S_C) and ((v >> b) & 1)) & 1
                    if par_b == 1:
                        cand |= (1 << b)
                if cand in S_C and found_witness is None:
                    found_witness = cand
        return dec_any, found_witness

    def build_valid_vv1_output(S_C, n):
        """Construct a guaranteed isolating tuple (plus decoys) as a valid A_1^VV."""
        tuples_W = [[rng.randrange(1 << n) for _ in range(n)] for _ in range(3)]
        if len(S_C) == 0:
            return tuples_W
        if 0 in S_C:
            # Standard basis isolates 0^n at i = n
            tuples_W.append([1 << j for j in range(n)])
        else:
            v_star = min(S_C)
            # Build basis of (v_star)^perp: solve single equation v_star . w = 0
            basis = []
            # Find lowest set bit p of v_star
            p = 0
            while not ((v_star >> p) & 1):
                p += 1
            for j in range(n):
                if j == p:
                    continue
                if (v_star >> j) & 1:
                    basis.append((1 << j) | (1 << p))
                else:
                    basis.append(1 << j)
            assert len(basis) == n - 1
            for w in basis:
                assert dot_f2(v_star, w) == 0
            tuples_W.append(basis + [0])
        return tuples_W

    test_cases = [
        (4, set()),                      # UNSAT
        (4, {0}),                        # singleton {0^n}
        (4, {0b1010}),                   # singleton non-zero
        (4, {0, 0b0110, 0b1111}),        # contains 0^n and others
        (4, {0b0011, 0b0101, 0b1001, 0b1111}),  # even size, no 0^n
        (5, {0b10101, 0b01010, 0b11111}),       # odd size, n=5
        (5, set(range(1, 32))),          # dense (31/32)
    ]
    for n, S_C in test_cases:
        tuples_W = build_valid_vv1_output(S_C, n)
        dec, wit = run_vv_parity_search(S_C, n, tuples_W)
        if len(S_C) == 0:
            assert dec is False and wit is None
        else:
            assert dec is True and wit in S_C

    print("CHECK_3 (Thm 2.1 Search- and Decision-to-Parity Reduction): PASS")


# ---------------------------------------------------------------------------
# CHECK 4: Theorems 2.3 & 2.4 (Complement gadget + EEXP circuit count bound)
# ---------------------------------------------------------------------------

def check_4_complement_and_eexp_bound():
    # 4a: Exhaustive verification of Parity-SAT complement gadget for n in {1, 2, 3}
    for n in [1, 2, 3]:
        N = 1 << n
        for tt in range(1 << N):
            S_F = {v for v in range(N) if (tt >> v) & 1}
            # F'(v, z) = (z == 0 and v in S_F) or (z == 1 and v == 0)
            cnt_Fp = 0
            for v in range(N):
                for z in (0, 1):
                    val = ((z == 0) and (v in S_F)) or ((z == 1) and (v == 0))
                    if val:
                        cnt_Fp += 1
            assert cnt_Fp == len(S_F) + 1
            assert (cnt_Fp & 1) == ((len(S_F) & 1) ^ 1)

    # 4b: Exact integer verification of EEXP circuit-count bound in Theorem 2.3:
    # For all n >= 4 and s = floor(2^n / (4n)):
    #   n + s <= 2^(n-1), 3(n+s)^2 < 2^(2n), and (n+s) * (3(n+s)^2)^s < 2^(2^n)
    for n in range(4, 15):
        two_n = 1 << n
        s = two_n // (4 * n)
        assert s >= 1
        assert n + s <= (1 << (n - 1)), f"n+s bound failed at n={n}"
        base = 3 * (n + s) * (n + s)
        assert base < (1 << (2 * n)), f"3(n+s)^2 bound failed at n={n}"
        circuit_upper = (n + s) * (base ** s)
        num_truth_tables = 1 << two_n
        assert circuit_upper < num_truth_tables, f"Circuit count bound failed at n={n}"

    print("CHECK_4 (Thms 2.3/2.4 Parity-SAT complement gadget + EEXP circuit bound): PASS")


# ---------------------------------------------------------------------------
# CHECK 5: Theorem 2.5 (Degree-Bounded Subspace Collapse over F2)
# ---------------------------------------------------------------------------

def check_5_degree_bounded_subspace_collapse():
    rng = random.Random(20080412)

    def eval_poly_f2(monomials, x):
        acc = 0
        for mon in monomials:
            if (x & mon) == mon:
                acc ^= 1
        return acc

    for n, d in [(4, 1), (4, 2), (4, 3), (5, 2), (5, 3)]:
        all_mons = [m for m in range(1 << n) if m.bit_count() <= d]
        # Test 25 random degree-<=d polynomials (including non-zero constant & high-weight)
        for _ in range(25):
            mons = [m for m in all_mons if rng.randrange(2) == 1]
            S_P = {x for x in range(1 << n) if eval_poly_f2(mons, x) == 1}
            # Test 40 random affine subspaces of various dimensions
            for _ in range(40):
                k = rng.randrange(0, n + 1)
                w_list = [rng.randrange(1 << n) for _ in range(k)]
                b_list = [rng.randrange(2) for _ in range(k)]
                H = enumerate_affine_f2(w_list, b_list, n)
                if len(H) == 0:
                    continue
                # Dimension r of nonempty affine subspace H satisfies |H| = 2^r
                r = len(H).bit_length() - 1
                assert (1 << r) == len(H)
                inter = len(S_P.intersection(H))
                if r > d:
                    assert inter % 2 == 0 and inter != 1, (
                        f"Collapse violated: n={n}, d={d}, r={r}, inter={inter}"
                    )
                if inter == 1:
                    assert r <= d

    print("CHECK_5 (Thm 2.5 Degree-Bounded Subspace Collapse over F2): PASS")


# ---------------------------------------------------------------------------
# CHECK 6: Theorem 3.1 (Exact Hankel Rank Identity over Q, F2, F3, F5)
# ---------------------------------------------------------------------------

def col_space_f2(cols_as_masks):
    """Return set of all vectors in span_F2(cols_as_masks)."""
    span = {0}
    for c in cols_as_masks:
        span |= {s ^ c for s in span}
    return span


def check_6_hankel_rank_exact():
    rng = random.Random(20080413)

    def test_matrix(M_rows, N, p):
        """M_rows: list of i ints (each N-bit mask, bit 0..p-1 is L, bit p..N-1 is R)."""
        i_dim = len(M_rows)
        # Extract column masks (i_dim-bit integers) for L and R
        L_cols = []
        for col in range(p):
            cmask = 0
            for r in range(i_dim):
                if (M_rows[r] >> col) & 1:
                    cmask |= (1 << r)
            L_cols.append(cmask)
        R_cols = []
        for col in range(p, N):
            cmask = 0
            for r in range(i_dim):
                if (M_rows[r] >> col) & 1:
                    cmask |= (1 << r)
            R_cols.append(cmask)

        col_L = col_space_f2(L_cols)
        col_R = col_space_f2(R_cols)
        V = sorted(col_L.intersection(col_R))
        expected_rank = len(V)
        assert (expected_rank & (expected_rank - 1)) == 0  # power of 2

        # Build Hankel matrix H in {0,1}^{2^p x 2^(N-p)}
        H = []
        L_synd = []
        for x in range(1 << p):
            s = 0
            for bit in range(p):
                if (x >> bit) & 1:
                    s ^= L_cols[bit]
            L_synd.append(s)
        R_synd = []
        for y in range(1 << (N - p)):
            s = 0
            for bit in range(N - p):
                if (y >> bit) & 1:
                    s ^= R_cols[bit]
            R_synd.append(s)

        for x in range(1 << p):
            sx = L_synd[x]
            H.append([1 if (sx == R_synd[y]) else 0 for y in range(1 << (N - p))])

        # Verify explicit I_{2^r} submatrix
        rep_x = {}
        for x, sx in enumerate(L_synd):
            if sx in col_R and sx not in rep_x:
                rep_x[sx] = x
        rep_y = {}
        for y, sy in enumerate(R_synd):
            if sy in col_L and sy not in rep_y:
                rep_y[sy] = y
        assert len(rep_x) == expected_rank and len(rep_y) == expected_rank
        for a_idx, s in enumerate(V):
            for b_idx, t in enumerate(V):
                val = H[rep_x[s]][rep_y[t]]
                assert val == (1 if a_idx == b_idx else 0)

        # Verify exact rank over Q, F2, F3, F5
        assert rank_Q(H) == expected_rank
        for prime in (2, 3, 5):
            assert rank_mod_p(H, prime) == expected_rank

    # Explicit identity-split matrices M = [I_i | 0 | I_i | 0]
    for N in (4, 6, 8):
        p = N // 2
        for i_dim in range(1, p + 1):
            M_rows = [(1 << r) | (1 << (p + r)) for r in range(i_dim)]
            test_matrix(M_rows, N, p)

    # Pseudorandom matrices for N in {4, 6, 8}
    for N, p, trials in [(4, 2, 10), (6, 3, 10), (8, 4, 6)]:
        for _ in range(trials):
            i_dim = rng.randrange(1, p + 2)
            M_rows = [rng.randrange(1 << N) for _ in range(i_dim)]
            test_matrix(M_rows, N, p)

    print("CHECK_6 (Thm 3.1 Exact Hankel Rank = 2^r over Q, F2, F3, F5 + I_{2^r}): PASS")


# ---------------------------------------------------------------------------
# CHECK 7: Theorem 3.2 (Strict-3CNF gadget, Fixed-Formula 3-SAT & Permanent)
# ---------------------------------------------------------------------------

def eval_cnf(clauses, assign):
    """clauses: list of tuples of (var_idx, is_pos)."""
    for cl in clauses:
        sat = False
        for v, pos in cl:
            val = assign[v]
            if (val == 1 and pos) or (val == 0 and not pos):
                sat = True
                break
        if not sat:
            return False
    return True


def count_sat(n_vars, clauses):
    total = 0
    for bits in product((0, 1), repeat=n_vars):
        if eval_cnf(clauses, bits):
            total += 1
    return total


def parsimonious_to_strict_3cnf(n_vars, clauses):
    """Theorem 3.2(1) parsimonious reduction to strict 3-CNF (3 distinct vars/clause)."""
    p1, p2, p3 = n_vars, n_vars + 1, n_vars + 2
    new_clauses = []
    # 7 clauses forcing p1 = p2 = p3 = 0
    for a1, a2, a3 in product((0, 1), repeat=3):
        if (a1, a2, a3) == (0, 0, 0):
            continue
        new_clauses.append((
            (p1, a1 == 0),
            (p2, a2 == 0),
            (p3, a3 == 0),
        ))
    for cl in clauses:
        # Collapse duplicates and detect tautologies
        by_var = {}
        taut = False
        for v, pos in cl:
            if v in by_var and by_var[v] != pos:
                taut = True
                break
            by_var[v] = pos
        if taut:
            continue
        uniq = list(by_var.items())
        assert 1 <= len(uniq) <= 3
        if len(uniq) == 1:
            new_clauses.append((uniq[0], (p1, True), (p2, True)))
        elif len(uniq) == 2:
            new_clauses.append((uniq[0], uniq[1], (p1, True)))
        else:
            new_clauses.append(tuple(uniq))
    return n_vars + 3, new_clauses


def vv_eval_fixed_3sat_formula(n_vars, strict_clauses):
    """Directly expand C'_{n, m}(y_1..y_7) = (y_1+y_2)^n (y_1+...+y_7)^m
    and count monomials whose AM08 subset indicator lies in H_{3m}.
    """
    m = len(strict_clauses)
    # Precompute the 7 satisfying triples a^{(r, t)} for each strict 3-clause
    clause_sats = []
    for cl in strict_clauses:
        vs = [v for v, _ in cl]
        assert len(set(vs)) == 3, "Clause must have 3 distinct variables!"
        sats = []
        for a in product((0, 1), repeat=3):
            ok = any((a[s] == 1 and cl[s][1]) or (a[s] == 0 and not cl[s][1]) for s in range(3))
            if ok:
                sats.append(a)
        assert len(sats) == 7
        clause_sats.append((vs, sats))

    # Build the 3m homogeneous equations as linear functionals over U = [n+m] x [7]
    # Index (pos, sym) with 0 <= pos < n+m, 0 <= sym < 7 -> bit pos*7 + sym
    eq_masks = []
    for r, (vs, sats) in enumerate(clause_sats):
        for s in range(3):
            mask = 1 << (vs[s] * 7 + 1)  # chi(i(r, s), y_2) (0-indexed sym=1)
            for t in range(7):
                if sats[t][s] == 1:
                    mask |= 1 << ((n_vars + r) * 7 + t)
            eq_masks.append(mask)

    # Expand ALL 2^n * 7^m monomials of C'_{n,m}
    total_in_H = 0
    for var_choices in product((0, 1), repeat=n_vars):
        var_mask = 0
        for k, sym in enumerate(var_choices):
            var_mask |= 1 << (k * 7 + sym)
        for cl_choices in product(range(7), repeat=m):
            chi = var_mask
            for r, t in enumerate(cl_choices):
                chi |= 1 << ((n_vars + r) * 7 + t)
            if all(dot_f2(chi, eq) == 0 for eq in eq_masks):
                total_in_H += 1
    return total_in_H


def exact_permanent(A):
    n = len(A)
    total = 0
    for perm in permutations(range(n)):
        prod_val = 1
        for k in range(n):
            prod_val *= A[k][perm[k]]
        total += prod_val
    return total


def vv_eval_permanent_formula(A):
    """Expand C'_A(x_0..x_n) = x_0 * prod_{k=1}^n (sum_{j=1}^n a_{k,j} x_j)
    and sum coefficients over AM08 encoding U = [n+1] x {0..n} restricted to H_n.
    """
    n = len(A)
    # Index (pos, sym) with 0 <= pos <= n, 0 <= sym <= n -> bit pos*(n+1) + sym
    eq_masks = []
    for j in range(1, n + 1):
        mask = 1 << (0 * (n + 1) + 0)  # chi(1, 0) (0-indexed pos=0, sym=0)
        for k in range(1, n + 1):
            mask |= 1 << (k * (n + 1) + j)
        eq_masks.append(mask)

    total = 0
    for js in product(range(1, n + 1), repeat=n):
        chi = 1 << 0  # x_0 at pos 0
        coeff = 1
        for k, j in enumerate(js):
            chi |= 1 << ((k + 1) * (n + 1) + j)
            coeff *= A[k][j - 1]
        if all(dot_f2(chi, eq) == 0 for eq in eq_masks):
            total += coeff
    return total


def check_7_vv_eval_hardness():
    # 7a: Parsimonious reduction to strict 3-CNF on degenerate clauses
    non_strict_tests = [
        (3, [((0, True),), ((1, False), (2, True)), ((0, True), (0, False), (1, True))]),
        (3, [((0, True), (0, True), (1, False)), ((1, True), (2, True))]),
        (2, [((0, True),), ((0, False),)]),  # UNSAT
        (2, [((0, True),), ((1, True),)]),   # unique SAT
    ]
    for nv, cls in non_strict_tests:
        c_orig = count_sat(nv, cls)
        nv2, cls2 = parsimonious_to_strict_3cnf(nv, cls)
        for cl in cls2:
            assert len(cl) == 3 and len({v for v, _ in cl}) == 3
        c_strict = count_sat(nv2, cls2)
        assert c_orig == c_strict, f"Parsimony failed: {c_orig} != {c_strict}"

    # 7b: Exact fixed-formula VV-subspace coefficient sum == #SAT(phi)
    # Keep 2^n * 7^m <= 50000 for crisp fast exact expansion
    strict_3cnf_tests = [
        # (n, strict clauses): test UNSAT, unique SAT, even, odd
        (3, [
            ((0, True), (1, True), (2, True)),
            ((0, False), (1, True), (2, True)),
            ((0, True), (1, False), (2, True)),
            ((0, False), (1, False), (2, True)),
        ]),  # satisfied iff u2 = 1 -> 4 solutions (even)
        (3, [
            ((0, True), (1, True), (2, True)),
        ]),  # 7 solutions (odd)
        (4, [
            ((0, True), (1, True), (2, True)),
            ((1, False), (2, False), (3, True)),
            ((0, False), (2, True), (3, False)),
        ]),
        (4, [
            ((0, True), (1, False), (2, True)),
            ((0, False), (1, True), (3, False)),
            ((1, True), (2, False), (3, True)),
            ((0, True), (2, False), (3, False)),
        ]),
    ]
    for nv, cls in strict_3cnf_tests:
        expected = count_sat(nv, cls)
        got = vv_eval_fixed_3sat_formula(nv, cls)
        assert got == expected, f"3-SAT VV sum mismatch: got {got}, expected {expected}"
        for prime in (2, 3, 5):
            assert (got % prime) == (expected % prime)

    # Also test a strict 3-CNF with 0 solutions (on 3 vars via 8 clauses? No, 7^8 too big;
    # check 2-var UNSAT? Strict 3-CNF needs >=3 vars; test 4 clauses giving 1 solution?
    #Wait: on 3 vars, 4 clauses can leave 4 solutions; test 5 clauses leaving 3 solutions)
    five_clause = [
        ((0, True), (1, True), (2, True)),
        ((0, False), (1, True), (2, True)),
        ((0, True), (1, False), (2, True)),
        ((0, False), (1, False), (2, True)),
        ((0, True), (1, True), (2, False)),
    ]
    assert vv_eval_fixed_3sat_formula(3, five_clause) == count_sat(3, five_clause) == 3

    # Verify factored exact expansion (valid because each clause's 3 equations touch only
    # variable positions and that clause's own position) matches unfactored expansion above,
    # and also verify on unique-SAT (#SAT = 1, 7 clauses) and UNSAT (#SAT = 0, 8 clauses).
    def vv_eval_fixed_3sat_factored(n_vars, strict_clauses):
        clause_eqs = []
        for r, cl in enumerate(strict_clauses):
            vs = [v for v, _ in cl]
            assert len(set(vs)) == 3
            sats = [
                a for a in product((0, 1), repeat=3)
                if any((a[s] == 1 and cl[s][1]) or (a[s] == 0 and not cl[s][1]) for s in range(3))
            ]
            assert len(sats) == 7
            eqs_r = []
            for s in range(3):
                mask = 1 << (vs[s] * 7 + 1)
                for t in range(7):
                    if sats[t][s] == 1:
                        mask |= 1 << ((n_vars + r) * 7 + t)
                eqs_r.append(mask)
            clause_eqs.append((r, eqs_r))
        total = 0
        for var_choices in product((0, 1), repeat=n_vars):
            var_mask = 0
            for k, sym in enumerate(var_choices):
                var_mask |= 1 << (k * 7 + sym)
            ways = 1
            for r, eqs_r in clause_eqs:
                w_r = 0
                for t in range(7):
                    chi_r = var_mask | (1 << ((n_vars + r) * 7 + t))
                    if all(dot_f2(chi_r, eq) == 0 for eq in eqs_r):
                        w_r += 1
                ways *= w_r
            total += ways
        return total

    for nv, cls in strict_3cnf_tests:
        assert vv_eval_fixed_3sat_factored(nv, cls) == count_sat(nv, cls)

    # Unique-SAT (7 clauses forcing u0=u1=u2=0) and UNSAT (all 8 clauses on 3 vars)
    all8 = [
        ((0, a0 == 0), (1, a1 == 0), (2, a2 == 0))
        for a0, a1, a2 in product((0, 1), repeat=3)
    ]
    unique_7 = all8[1:]  # forbids all except (0, 0, 0) -> #SAT = 1
    assert vv_eval_fixed_3sat_factored(3, unique_7) == count_sat(3, unique_7) == 1
    assert vv_eval_fixed_3sat_factored(3, all8) == count_sat(3, all8) == 0

    # Also test parsimonious_to_strict_3cnf output directly inside vv_eval_fixed_3sat_factored
    for nv, cls in non_strict_tests:
        nv2, cls2 = parsimonious_to_strict_3cnf(nv, cls)
        assert vv_eval_fixed_3sat_factored(nv2, cls2) == count_sat(nv, cls)

    # 7c: Exact Permanent identity for signed non-binary integer matrices (n = 2, 3, 4)
    matrices = [
        [[2, -3], [5, 7]],
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[-2, 0, 5], [3, -1, 4], [7, 2, -6]],
        [[1, -1, 2, 0], [3, 2, -4, 1], [0, 5, 1, -2], [-3, 1, 2, 4]],
        [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]],
    ]
    for A in matrices:
        perm_val = exact_permanent(A)
        vv_val = vv_eval_permanent_formula(A)
        assert vv_val == perm_val, f"Permanent VV sum mismatch: {vv_val} != {perm_val}"
        for prime in (2, 3, 5):
            assert (vv_val % prime) == (perm_val % prime)

    # 7d: Disjoint-variable GapP difference identity & autocor_pick 1-word automaton (incl. t=0)
    # Test Sigma(C^{(1)}(y) - C^{(2)}(z), H^{(1)} \cap H^{(2)}) = #SAT(phi1) - #SAT(phi2)
    def vv_eval_gapp_diff(nv1, cls1, nv2, cls2):
        m1, m2 = len(cls1), len(cls2)
        d_max = max(nv1 + m1, nv2 + m2)
        # 14 variables: y_0..y_6 at indices 0..6, z_0..z_6 at indices 7..13
        # Bit index (pos, sym) -> pos * 14 + sym
        def build_eqs(nv, cls, sym_off):
            eqs = []
            for r, cl in enumerate(cls):
                vs = [v for v, _ in cl]
                sats = [
                    a for a in product((0, 1), repeat=3)
                    if any((a[s] == 1 and cl[s][1]) or (a[s] == 0 and not cl[s][1]) for s in range(3))
                ]
                for s in range(3):
                    mask = 1 << (vs[s] * 14 + (sym_off + 1))
                    for t in range(7):
                        if sats[t][s] == 1:
                            mask |= 1 << ((nv + r) * 14 + (sym_off + t))
                    eqs.append(mask)
            return eqs

        all_eqs = build_eqs(nv1, cls1, 0) + build_eqs(nv2, cls2, 7)

        def count_block(nv, m, sym_off):
            cnt = 0
            for var_ch in product((0, 1), repeat=nv):
                vmask = 0
                for k, sym in enumerate(var_ch):
                    vmask |= 1 << (k * 14 + (sym_off + sym))
                for cl_ch in product(range(7), repeat=m):
                    chi = vmask
                    for r, t in enumerate(cl_ch):
                        chi |= 1 << ((nv + r) * 14 + (sym_off + t))
                    if all(dot_f2(chi, eq) == 0 for eq in all_eqs):
                        cnt += 1
            return cnt

        assert d_max >= max(nv1 + m1, nv2 + m2)
        return count_block(nv1, m1, 0) - count_block(nv2, m2, 7)

    phi1_nv, phi1_cls = strict_3cnf_tests[0]  # #SAT = 4
    phi2_nv, phi2_cls = strict_3cnf_tests[1]  # #SAT = 7
    assert vv_eval_gapp_diff(phi1_nv, phi1_cls, phi2_nv, phi2_cls) == 4 - 7 == -3
    assert vv_eval_gapp_diff(phi2_nv, phi2_cls, phi1_nv, phi1_cls) == 7 - 4 == 3

    # Test (t+1)-state 1-word automaton (AM08 Corollary autocor_pick) on non-homogeneous signed
    # noncommutative circuit: C'(x0, x1) = 3 - 2*x0 + (x0 - 3*x1)*(2*x0 + x1) + x1*(x0 - x1)*x0
    def mat_add(A, B):
        return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]

    def mat_sub(A, B):
        return [[A[i][j] - B[i][j] for j in range(len(A))] for i in range(len(A))]

    def mat_scale(c, A):
        return [[c * A[i][j] for j in range(len(A))] for i in range(len(A))]

    def mat_mul(A, B):
        n_sz = len(A)
        return [[sum(A[i][k] * B[k][j] for k in range(n_sz)) for j in range(n_sz)] for i in range(n_sz)]

    def eval_nc_circuit_on_word(word):
        t_len = len(word)
        dim = t_len + 1
        I_mat = [[1 if i == j else 0 for j in range(dim)] for i in range(dim)]
        A0 = [[1 if (j == i + 1 and word[i] == 0) else 0 for j in range(dim)] for i in range(dim)]
        A1 = [[1 if (j == i + 1 and word[i] == 1) else 0 for j in range(dim)] for i in range(dim)]
        term0 = mat_scale(3, I_mat)
        term1 = mat_scale(-2, A0)
        term2 = mat_mul(mat_sub(A0, mat_scale(3, A1)), mat_add(mat_scale(2, A0), A1))
        term3 = mat_mul(mat_mul(A1, mat_sub(A0, A1)), A0)
        out = mat_add(mat_add(term0, term1), mat_add(term2, term3))
        return out[0][t_len]

    expected_coeffs = {
        (): 3,
        (0,): -2, (1,): 0,
        (0, 0): 2, (0, 1): 1, (1, 0): -6, (1, 1): -3,
        (1, 0, 0): 1, (1, 1, 0): -1,
    }
    for t_len in range(4):
        for word in product((0, 1), repeat=t_len):
            got = eval_nc_circuit_on_word(word)
            exp = expected_coeffs.get(word, 0)
            assert got == exp, f"autocor_pick mismatch on {word}: {got} != {exp}"
            for prime in (2, 3, 5):
                assert (got % prime) == (exp % prime)

    print("CHECK_7 (Thm 3.2 Strict-3CNF, GapP diff, autocor_pick, & Permanent VV sums): PASS")


def main():
    check_1_vv_hyp2()
    check_2_isolation_hyp2_upgrade()
    check_3_vv_hyp1_parity_reduction()
    check_4_complement_and_eexp_bound()
    check_5_degree_bounded_subspace_collapse()
    check_6_hankel_rank_exact()
    check_7_vv_eval_hardness()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
