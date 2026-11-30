#!/usr/bin/env python3
"""
Exact zero-float verification of the algebraic lemmas underlying the finite-range
ultraproduct model M_p = (I*, F_p(t), M_mat) proving QLA |/- (WLI => LI)
(Soltys, CSL 2005 / arXiv:cs/0505087v1, Section 5, p. 12).

All arithmetic is performed strictly in exact integers mod p, exact polynomials
F_p[t], and exact reduced rational functions F_p(t) (zero floats, zero true-div).
"""

import ast
import os
import sys


# ---------------------------------------------------------------------------
# Exact arithmetic in F_p[t] (represented as trimmed tuples of ints in 0..p-1,
# where () represents the zero polynomial and (c_0, ..., c_d) with c_d != 0
# represents c_0 + c_1 t + ... + c_d t^d).
# ---------------------------------------------------------------------------

def poly_trim(coeffs, p):
    c = [x % p for x in coeffs]
    while c and c[-1] == 0:
        c.pop()
    return tuple(c)


def poly_deg(a):
    return len(a) - 1  # -1 for zero polynomial


def poly_add(a, b, p):
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return poly_trim(res, p)


def poly_neg(a, p):
    return tuple((-x) % p for x in a)


def poly_sub(a, b, p):
    return poly_add(a, poly_neg(b, p), p)


def poly_mul(a, b, p):
    if not a or not b:
        return ()
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return poly_trim(res, p)


def poly_divmod(a, b, p):
    if not b:
        raise ZeroDivisionError("poly division by zero")
    rem = list(a)
    db = len(b) - 1
    inv_lc = pow(b[-1], p - 2, p)
    q = [0] * max(0, len(a) - db)
    while len(rem) >= len(b):
        if rem[-1] != 0:
            shift = len(rem) - len(b)
            coef = (rem[-1] * inv_lc) % p
            q[shift] = coef
            for k in range(len(b)):
                rem[shift + k] = (rem[shift + k] - coef * b[k]) % p
        rem.pop()
    return poly_trim(q, p), poly_trim(rem, p)


def poly_gcd(a, b, p):
    while b:
        _, r = poly_divmod(a, b, p)
        a, b = b, r
    if not a:
        return ()
    inv_lc = pow(a[-1], p - 2, p)
    return tuple((c * inv_lc) % p for c in a)


def poly_monic(a, p):
    if not a:
        return ()
    inv_lc = pow(a[-1], p - 2, p)
    return tuple((c * inv_lc) % p for c in a)


# ---------------------------------------------------------------------------
# Exact arithmetic in F_p(t): canonical reduced pair (num, den) with den monic,
# and zero represented canonically as ((), (1,)).
# ---------------------------------------------------------------------------

def rf_make(num, den, p):
    num = poly_trim(num, p)
    den = poly_trim(den, p)
    if not den:
        raise ZeroDivisionError("rational function zero denominator")
    if not num:
        return ((), (1,))
    g = poly_gcd(num, den, p)
    num, r1 = poly_divmod(num, g, p)
    den, r2 = poly_divmod(den, g, p)
    assert not r1 and not r2
    inv_lc = pow(den[-1], p - 2, p)
    num = tuple((c * inv_lc) % p for c in num)
    den = tuple((c * inv_lc) % p for c in den)
    return (num, den)


def rf_zero():
    return ((), (1,))


def rf_one():
    return ((1,), (1,))


def rf_from_poly(poly, p):
    return rf_make(poly, (1,), p)


def rf_add(x, y, p):
    n1, d1 = x
    n2, d2 = y
    num = poly_add(poly_mul(n1, d2, p), poly_mul(n2, d1, p), p)
    den = poly_mul(d1, d2, p)
    return rf_make(num, den, p)


def rf_neg(x, p):
    return (poly_neg(x[0], p), x[1])


def rf_sub(x, y, p):
    return rf_add(x, rf_neg(y, p), p)


def rf_mul(x, y, p):
    return rf_make(poly_mul(x[0], y[0], p), poly_mul(x[1], y[1], p), p)


def rf_inv_total(x, p):
    """Totalized LA field inverse: 0^{-1} = 0, else multiplicative inverse."""
    if not x[0]:
        return rf_zero()
    return rf_make(x[1], x[0], p)


def rf_is_zero(x):
    return len(x[0]) == 0


# ---------------------------------------------------------------------------
# LA 1-based Matrix operations & exact axioms A28-A34 over F_p(t)
# ---------------------------------------------------------------------------

class LAMatrix:
    """1-based m x n matrix over F_p(t), matching LA axioms A28-A34."""

    def __init__(self, rows, cols, entries, p):
        assert rows >= 0 and cols >= 0
        self.r = rows
        self.c = cols
        self.p = p
        # entries is list of rows (length rows), each of length cols (empty if rows==0 or cols==0)
        if rows == 0 or cols == 0:
            self.data = []
        else:
            assert len(entries) == rows and all(len(row) == cols for row in entries)
            self.data = [list(row) for row in entries]

    def e(self, i, j):
        # Axiom A28: 1-based; 0 out of bounds
        if i <= 0 or i > self.r or j <= 0 or j > self.c:
            return rf_zero()
        return self.data[i - 1][j - 1]

    def sigma(self):
        acc = rf_zero()
        for i in range(1, self.r + 1):
            for j in range(1, self.c + 1):
                acc = rf_add(acc, self.e(i, j), self.p)
        return acc

    def transpose(self):
        if self.r == 0 or self.c == 0:
            return LAMatrix(self.c, self.r, [], self.p)
        return LAMatrix(
            self.c,
            self.r,
            [[self.e(i, j) for i in range(1, self.r + 1)] for j in range(1, self.c + 1)],
            self.p,
        )

    def matmul(self, other):
        assert self.p == other.p
        p = self.p
        m, n = self.r, other.c
        kmax = max(self.c, other.r)
        if m == 0 or n == 0:
            return LAMatrix(m, n, [], p)
        rows = []
        for i in range(1, m + 1):
            row = []
            for j in range(1, n + 1):
                acc = rf_zero()
                for k in range(1, kmax + 1):
                    acc = rf_add(acc, rf_mul(self.e(i, k), other.e(k, j), p), p)
                row.append(acc)
            rows.append(row)
        return LAMatrix(m, n, rows, p)

    def is_zero(self):
        for i in range(1, self.r + 1):
            for j in range(1, self.c + 1):
                if not rf_is_zero(self.e(i, j)):
                    return False
        return True

    def entry_set(self):
        s = {rf_zero()}
        for i in range(1, self.r + 1):
            for j in range(1, self.c + 1):
                s.add(self.e(i, j))
        return s

    def __eq__(self, other):
        if self.r != other.r or self.c != other.c or self.p != other.p:
            return False
        for i in range(1, self.r + 1):
            for j in range(1, self.c + 1):
                if self.e(i, j) != other.e(i, j):
                    return False
        return True


def rf_rref_kernel(mat):
    """Exact RREF and kernel basis for LAMatrix over F_p(t)."""
    p = mat.p
    m, n = mat.r, mat.c
    A = [[mat.e(i, j) for j in range(1, n + 1)] for i in range(1, m + 1)]
    pivots = []
    row = 0
    for col in range(n):
        piv = None
        for r in range(row, m):
            if not rf_is_zero(A[r][col]):
                piv = r
                break
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        inv_p = rf_inv_total(A[row][col], p)
        A[row] = [rf_mul(val, inv_p, p) for val in A[row]]
        for r in range(m):
            if r != row and not rf_is_zero(A[r][col]):
                factor = A[r][col]
                A[r] = [rf_sub(A[r][c], rf_mul(factor, A[row][c], p), p) for c in range(n)]
        pivots.append(col)
        row += 1
        if row == m:
            break
    pivot_set = set(pivots)
    free_cols = [c for c in range(n) if c not in pivot_set]
    basis = []
    for fc in free_cols:
        vec = [rf_zero()] * n
        vec[fc] = rf_one()
        for r, pc in enumerate(pivots):
            vec[pc] = rf_neg(A[r][fc], p)
        basis.append(vec)
    return len(pivots), basis


def fp_kernel_vector(rows, ncols, p):
    """Exact Gaussian elimination over F_p returning one nonzero vector in ker(rows)."""
    m = len(rows)
    A = [[x % p for x in r] for r in rows]
    pivots = []
    row = 0
    for col in range(ncols):
        piv = None
        for r in range(row, m):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        inv_p = pow(A[row][col], p - 2, p)
        A[row] = [(v * inv_p) % p for v in A[row]]
        for r in range(m):
            if r != row and A[r][col] != 0:
                factor = A[r][col]
                A[r] = [(A[r][c] - factor * A[row][c]) % p for c in range(ncols)]
        pivots.append(col)
        row += 1
        if row == m:
            break
    pivot_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in pivot_set]
    assert free_cols, "Expected nontrivial kernel over F_p"
    fc = free_cols[0]
    vec = [0] * ncols
    vec[fc] = 1
    for r, pc in enumerate(pivots):
        vec[pc] = (-A[r][fc]) % p
    return vec


# ---------------------------------------------------------------------------
# Test 1: LA field axioms A18-A26 and matrix/Sigma axioms A28-A34 over F_p(t)
# ---------------------------------------------------------------------------

def test_la_axioms():
    for p in (2, 3, 5, 7):
        z = rf_zero()
        o = rf_one()
        t = rf_from_poly((0, 1), p)
        inv_tp1 = rf_make((1,), (1, 1), p)          # 1/(1+t)
        frac2 = rf_make((1, 0, 1), (1, 1, 1), p)    # (1+t^2)/(1+t+t^2)
        elems = [z, o, t, rf_neg(t, p), inv_tp1, frac2]

        # Field axioms A18-A26 + totalized 0^{-1} = 0
        assert z != o
        assert rf_inv_total(z, p) == z
        for a in elems:
            assert rf_add(a, z, p) == a
            assert rf_add(a, rf_neg(a, p), p) == z
            assert rf_mul(o, a, p) == a
            if not rf_is_zero(a):
                assert rf_mul(a, rf_inv_total(a, p), p) == o
            for b in elems:
                assert rf_add(a, b, p) == rf_add(b, a, p)
                assert rf_mul(a, b, p) == rf_mul(b, a, p)
                for c in elems[:4]:
                    assert rf_add(a, rf_add(b, c, p), p) == rf_add(rf_add(a, b, p), c, p)
                    assert rf_mul(a, rf_mul(b, c, p), p) == rf_mul(rf_mul(a, b, p), c, p)
                    assert rf_mul(a, rf_add(b, c, p), p) == rf_add(rf_mul(a, b, p), rf_mul(a, c, p), p)

        # Characteristic p check: sum of p copies of 1 is 0
        s = z
        for _ in range(p):
            s = rf_add(s, o, p)
        assert s == z

        # Matrix axioms A28-A34
        # Empty matrices (A34)
        for (m, n) in ((0, 0), (0, 5), (4, 0)):
            E = LAMatrix(m, n, [], p)
            assert E.sigma() == z
            assert E.e(0, 0) == z and E.e(1, 1) == z

        # 1x1 matrix (A30)
        M1 = LAMatrix(1, 1, [[frac2]], p)
        assert M1.sigma() == M1.e(1, 1)
        assert M1.e(0, 1) == z and M1.e(2, 1) == z and M1.e(1, 0) == z and M1.e(1, 2) == z

        # 1x4 row vector (A31) and 4x1 col vector (A32)
        R = LAMatrix(1, 4, [[o, t, inv_tp1, frac2]], p)
        R_prefix = LAMatrix(1, 3, [[o, t, inv_tp1]], p)
        assert R.sigma() == rf_add(R_prefix.sigma(), R.e(1, 4), p)
        C = R.transpose()
        assert C.c == 1 and C.sigma() == C.transpose().sigma()

        # 3x4 matrix decomposition (A33)
        M = LAMatrix(
            3,
            4,
            [
                [o, t, inv_tp1, z],
                [frac2, o, z, t],
                [inv_tp1, frac2, o, rf_neg(t, p)],
            ],
            p,
        )
        R_sub = LAMatrix(1, 3, [[M.e(1, j) for j in range(2, 5)]], p)
        S_sub = LAMatrix(2, 1, [[M.e(i, 1)] for i in range(2, 4)], p)
        M_sub = LAMatrix(2, 3, [[M.e(i, j) for j in range(2, 5)] for i in range(2, 4)], p)
        rhs = rf_add(
            rf_add(M.e(1, 1), R_sub.sigma(), p),
            rf_add(S_sub.sigma(), M_sub.sigma(), p),
            p,
        )
        assert M.sigma() == rhs
    print("  [OK] Test 1: LA field axioms A18-A26 and matrix/Sigma axioms A28-A34 over F_p(t) (p=2,3,5,7)")


# ---------------------------------------------------------------------------
# Test 2: Finite-Range Closure Lemma (especially Sigma in char p)
# ---------------------------------------------------------------------------

def fp_span(elements, p):
    """All F_p-linear combinations of elements in F_p(t)."""
    span = {rf_zero()}
    for elem in elements:
        new_span = set()
        # multiples 0..p-1 of elem
        mults = [rf_zero()]
        for _ in range(1, p):
            mults.append(rf_add(mults[-1], elem, p))
        for cur in span:
            for m in mults:
                new_span.add(rf_add(cur, m, p))
        span = new_span
    return span


def test_finite_range_closure():
    for p in (2, 3, 5):
        z = rf_zero()
        o = rf_one()
        t = rf_from_poly((0, 1), p)
        inv_tp1 = rf_make((1,), (1, 1), p)
        S = [z, o, t, inv_tp1]
        S_set = set(S)
        S_sigma = fp_span(S, p)
        assert len(S_sigma) <= p ** len(S)
        # Since {1, t, 1/(1+t)} are F_p-linearly independent, |span| = p^3
        assert len(S_sigma) == p ** 3

        # Deterministic matrices of sizes up to 35x35 with entries in S
        for m, n in ((1, 1), (5, 7), (13, 19), (25, 35)):
            data = [
                [S[(i * 7 + j * 11 + i * j) % len(S)] for j in range(1, n + 1)]
                for i in range(1, m + 1)
            ]
            M = LAMatrix(m, n, data, p)
            assert M.entry_set().issubset(S_set)
            val = M.sigma()
            assert val in S_sigma

        # Nested LA-term closure: A * B (each entry is Sigma of products in S*S)
        S_prod = {rf_mul(x, y, p) for x in S for y in S}
        S_matmul = fp_span(list(S_prod), p)
        for dim in (3, 9, 17):
            A = LAMatrix(
                dim,
                dim,
                [[S[(3 * i + 5 * j) % len(S)] for j in range(1, dim + 1)] for i in range(1, dim + 1)],
                p,
            )
            B = LAMatrix(
                dim,
                dim,
                [[S[(2 * i + 7 * j + 1) % len(S)] for j in range(1, dim + 1)] for i in range(1, dim + 1)],
                p,
            )
            AB = A.matmul(B)
            assert AB.entry_set().issubset(S_matmul)
            # And totalized inverse of entries stays in {x^{-1} : x in S_matmul}
            S_inv = {rf_inv_total(x, p) for x in S_matmul}
            inv_entries = {rf_inv_total(AB.e(i, j), p) for i in range(1, dim + 1) for j in range(1, dim + 1)}
            assert inv_entries.issubset(S_inv)
    print("  [OK] Test 2: Finite-Range Closure Lemma for Sigma, matmul, and inverse (p=2,3,5)")


# ---------------------------------------------------------------------------
# Test 3: Bidiagonal Shift Matrix A_n -> ¬LI, ¬Principle 2, ¬POW([t], n)
# ---------------------------------------------------------------------------

def build_shift_matrix(n, p):
    z = rf_zero()
    o = rf_one()
    neg_t = rf_neg(rf_from_poly((0, 1), p), p)
    rows = [[z for _ in range(n + 1)] for _ in range(n)]
    for i in range(n):
        rows[i][i] = neg_t
        rows[i][i + 1] = o
    return LAMatrix(n, n + 1, rows, p)


def test_shift_counterexample():
    for p in (2, 3, 5, 7):
        t = rf_from_poly((0, 1), p)
        o = rf_one()
        z = rf_zero()
        neg_t = rf_neg(t, p)
        c_test = rf_make((1, 1), (1, 0, 1), p)  # (1+t)/(1+t^2), arbitrary nonzero scalar

        for n in (1, 2, 3, 5, 8, 12, 16):
            A = build_shift_matrix(n, p)
            assert A.entry_set().issubset({z, o, neg_t})
            rk, basis = rf_rref_kernel(A)
            assert rk == n and len(basis) == 1
            v = basis[0]
            # Normalize v so v[0] == 1
            inv0 = rf_inv_total(v[0], p)
            v_norm = [rf_mul(x, inv0, p) for x in v]
            # Verify v_norm == (1, t, t^2, ..., t^n)
            cur = o
            for j in range(n + 1):
                assert v_norm[j] == cur
                cur = rf_mul(cur, t, p)
            # Verify A * v_norm == 0
            v_col = LAMatrix(n + 1, 1, [[x] for x in v_norm], p)
            assert A.matmul(v_col).is_zero()
            # Verify c * v_norm has n + 1 pairwise distinct entries
            scaled = [rf_mul(c_test, x, p) for x in v_norm]
            assert len(set(scaled)) == n + 1

            # Principle 2 matrix A' = A with zero bottom row
            A_prime = LAMatrix(n + 1, n + 1, A.data + [[z] * (n + 1)], p)
            rk_p, basis_p = rf_rref_kernel(A_prime)
            assert rk_p == n and len(basis_p) == 1
            assert all(rf_is_zero(A_prime.e(n + 1, j)) for j in range(1, n + 2))

            # POW([t], n) witness powers 1, t, ..., t^n have n + 1 distinct entries
            C = LAMatrix(1, 1, [[t]], p)
            pow_entries = []
            X = LAMatrix(1, 1, [[o]], p)
            for _ in range(n + 1):
                pow_entries.append(X.e(1, 1))
                X = X.matmul(C)
            assert len(set(pow_entries)) == n + 1
    print("  [OK] Test 3: Shift matrix A_n kernel uniqueness, ¬LI, ¬Principle 2, ¬POW([t], n) (p=2,3,5,7)")


# ---------------------------------------------------------------------------
# Test 4: Block-Shift Matrix B_{n, r} for sublinear excess r(n) = o(n)
# ---------------------------------------------------------------------------

def build_block_shift(n, r, p):
    assert 1 <= r <= n
    b = n // r
    s = n - r * b
    z = rf_zero()
    o = rf_one()
    neg_t = rf_neg(rf_from_poly((0, 1), p), p)
    rows = [[z for _ in range(n + r)] for _ in range(n)]
    for blk in range(r):
        r0 = blk * b
        c0 = blk * (b + 1)
        for i in range(b):
            rows[r0 + i][c0 + i] = neg_t
            rows[r0 + i][c0 + i + 1] = o
    # Tail s x s identity block
    r_tail = r * b
    c_tail = r * (b + 1)
    for i in range(s):
        rows[r_tail + i][c_tail + i] = o
    return LAMatrix(n, n + r, rows, p), b, s


def test_block_shift():
    for p in (2, 3, 5):
        z = rf_zero()
        o = rf_one()
        t = rf_from_poly((0, 1), p)
        neg_t = rf_neg(t, p)
        for n, r in ((6, 2), (10, 3), (12, 3), (17, 4), (23, 4), (25, 5)):
            B, b, s = build_block_shift(n, r, p)
            assert B.r == n and B.c == n + r
            assert B.entry_set().issubset({z, o, neg_t})
            rk, basis = rf_rref_kernel(B)
            assert rk == n and len(basis) == r
            # Verify each basis vector corresponds to one disjoint block of length b+1
            # with zero tail and b+1 pairwise distinct nonzero entries
            seen_blocks = set()
            for vec in basis:
                # Tail must be zero
                for idx in range(r * (b + 1), n + r):
                    assert rf_is_zero(vec[idx])
                nz_blocks = []
                for blk in range(r):
                    sl = vec[blk * (b + 1):(blk + 1) * (b + 1)]
                    if any(not rf_is_zero(x) for x in sl):
                        nz_blocks.append((blk, sl))
                assert len(nz_blocks) == 1
                blk_id, sl = nz_blocks[0]
                seen_blocks.add(blk_id)
                assert len(set(sl)) == b + 1
                # Verify B * vec == 0
                vcol = LAMatrix(n + r, 1, [[x] for x in vec], p)
                assert B.matmul(vcol).is_zero()
            assert seen_blocks == set(range(r))
    print("  [OK] Test 4: Block-shift B_{n,r} kernel distinct-entry bound floor(n/r)+1 (p=2,3,5)")


# ---------------------------------------------------------------------------
# Test 5: Uniform Polynomial-Degree Kernel Existence (WLI_{a/b} & WLI_k)
# ---------------------------------------------------------------------------

def solve_bounded_degree_kernel(M, a, b):
    """
    Given LAMatrix M of size m x q over F_p(t) with b*q >= (a+b)*m,
    constructs nonzero x in (F_p[t]_{<=Delta})^q with M * x = 0 in F_p(t)^m,
    following the exact proof of Theorem (WLI_{a/b}).
    """
    p = M.p
    m, q = M.r, M.c
    assert m >= 1 and b * q >= (a + b) * m

    # Step 1: Collect finite entry set S_M and common denominator Q(t)
    S_M = sorted(M.entry_set())
    Q = (1,)
    for _, den in S_M:
        Q = poly_mul(Q, den, p)
    Q = poly_monic(Q, p)

    # Step 2: Clear denominator to polynomial matrix M_tilde = Q(t) * M
    M_tilde = []
    D = 0
    for i in range(1, m + 1):
        row = []
        for j in range(1, q + 1):
            num, den = M.e(i, j)
            if not num:
                poly = ()
            else:
                quot, rem = poly_divmod(Q, den, p)
                assert not rem
                poly = poly_mul(num, quot, p)
                if poly_deg(poly) > D:
                    D = poly_deg(poly)
            row.append(poly)
        M_tilde.append(row)

    # Step 3: Exact standard degree bound Delta = floor(b * D / a)
    Delta = (b * D) // a
    ncols_fp = q * (Delta + 1)
    nrows_fp = m * (Delta + D + 1)
    assert ncols_fp > nrows_fp

    # Step 4: Assemble exact F_p-linear system T(x) = M_tilde(t) x(t) = 0
    # Variable index for coeff of t^d in x_j (0 <= j < q, 0 <= d <= Delta): j*(Delta+1) + d
    fp_rows = []
    for i in range(m):
        for deg_out in range(Delta + D + 1):
            row = [0] * ncols_fp
            for j in range(q):
                poly = M_tilde[i][j]
                if not poly:
                    continue
                for k, coeff in enumerate(poly):
                    if coeff == 0:
                        continue
                    d = deg_out - k
                    if 0 <= d <= Delta:
                        idx = j * (Delta + 1) + d
                        row[idx] = (row[idx] + coeff) % p
            fp_rows.append(row)

    # Step 5: Exact Gaussian elimination over F_p
    sol = fp_kernel_vector(fp_rows, ncols_fp, p)
    assert any(c != 0 for c in sol)

    # Step 6: Convert back to q x 1 matrix over F_p(t) and verify directly!
    x_entries = []
    for j in range(q):
        coeffs = sol[j * (Delta + 1):(j + 1) * (Delta + 1)]
        poly = poly_trim(coeffs, p)
        assert poly_deg(poly) <= Delta
        x_entries.append([rf_from_poly(poly, p)])
    x_mat = LAMatrix(q, 1, x_entries, p)
    assert not x_mat.is_zero()
    prod = M.matmul(x_mat)
    assert prod.is_zero()
    # Verify entry count bound <= p^(Delta + 1)
    assert len(x_mat.entry_set()) <= p ** (Delta + 1)
    return D, Delta, x_mat


def test_wli_bounded_degree_kernels():
    for p in (2, 3, 5, 7):
        z = rf_zero()
        o = rf_one()
        t = rf_from_poly((0, 1), p)
        s1 = rf_make((1,), (1, 1), p)            # 1/(1+t)
        s2 = rf_make((0, 1), (1, 1, 1), p)       # t/(1+t+t^2)
        s3 = rf_make((1, 0, 1), (1, 1), p)       # (1+t^2)/(1+t)
        alphabet = [z, o, t, s1, s2, s3]

        # Test cases: (m, q, a, b) covering q=m^2, q=m^3, q=2m, q=ceil(1.5m), q=ceil(4/3 m)
        cases = [
            (2, 4, 1, 1),     # m^2 with m=2
            (3, 9, 1, 1),     # m^2 with m=3
            (4, 16, 1, 1),    # m^2 with m=4
            (2, 8, 1, 1),     # m^3 with m=2
            (3, 6, 1, 1),     # 2m
            (4, 6, 1, 2),     # 1.5m (eps = 1/2)
            (6, 8, 1, 3),     # 4/3 m (eps = 1/3)
            (3, 5, 2, 3),     # 5/3 m (eps = 2/3)
        ]
        for idx, (m, q, a, b) in enumerate(cases):
            # Mix polynomial-only alphabet (D=1) and multi-denominator rational alphabet (D>=3)
            pool = [z, o, t, rf_neg(t, p)] if (idx % 2 == 0) else alphabet[:5]
            rows = [
                [pool[(3 * i + 5 * j + i * j + idx) % len(pool)] for j in range(1, q + 1)]
                for i in range(1, m + 1)
            ]
            M = LAMatrix(m, q, rows, p)
            solve_bounded_degree_kernel(M, a, b)

        # Also test adversarial shift-augmented matrix [A_m | extra columns] at q = 2m
        for m in (3, 5, 7):
            q = 2 * m
            A = build_shift_matrix(m, p)
            rows = []
            for i in range(1, m + 1):
                row = [A.e(i, j) for j in range(1, m + 2)]
                for j in range(m + 2, q + 1):
                    row.append(alphabet[(i * 3 + j * 2) % 4])
                rows.append(row)
            M = LAMatrix(m, q, rows, p)
            solve_bounded_degree_kernel(M, 1, 1)
    print("  [OK] Test 5: Exact degree-bounded WLI_{a/b} & WLI_k kernels in F_p[t]_{<=Delta} (p=2,3,5,7)")


# ---------------------------------------------------------------------------
# Test 6: AST Zero-Float / Zero-TrueDiv Self-Audit
# ---------------------------------------------------------------------------

def test_zero_float_ast():
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=src_path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Float constant found at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True-division (/) operator found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Name 'float' found at line {node.lineno}")
    print("  [OK] Test 6: AST self-audit confirms 0 float literals/names and 0 true-div operators")


def main():
    print("Running exact zero-float verification for soltys-cs0505087-qla-weak-li:")
    test_la_axioms()
    test_finite_range_closure()
    test_shift_counterexample()
    test_block_shift()
    test_wli_bounded_degree_kernels()
    test_zero_float_ast()
    print("PASS")


if __name__ == "__main__":
    main()
