#!/usr/bin/env python3
"""
Pure-stdlib exact-arithmetic verification suite for:
  targets/ambainis-0903.1291-nand-zero-error/PROOF.md

Strictly zero floats, zero complex numbers, zero ast.Div ('/'),
zero negative ast.Pow, and zero randomness.
Run with:
  .venv/bin/python -B -W error -u targets/ambainis-0903.1291-nand-zero-error/verify.py
"""

import ast
import itertools
import math
import pathlib
import sys
from fractions import Fraction


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction division without using the '/' operator."""
    if b == 0:
        raise ZeroDivisionError("Exact Fraction division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def finv(a: Fraction) -> Fraction:
    """Exact Fraction reciprocal without '/' or negative power."""
    if a == 0:
        raise ZeroDivisionError("Exact Fraction reciprocal of zero")
    return Fraction(a.denominator, a.numerator)


def binom(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


# ============================================================================
# Suite 1: Exact Truth-Table Normal Form (Lemma 5.1) & Restrictions (Lemma 5.2)
# ============================================================================

def eval_F_dk(d: int, k: int, bits: tuple[int, ...] | list[int]) -> int:
    """Evaluate d-regular k-level balanced NAND formula F_{d,k} on d^k bits."""
    assert len(bits) == d ** k
    if k == 0:
        return bits[0]
    chunk = d ** (k - 1)
    for i in range(d):
        if eval_F_dk(d, k - 1, bits[i * chunk:(i + 1) * chunk]) == 0:
            return 1
    return 0


def eval_normal_form(d: int, k: int, bits: tuple[int, ...] | list[int]) -> int:
    """Evaluate alternating OR_d o AND_d normal form of Lemma 5.1."""
    assert len(bits) == d ** k
    if k == 0:
        return bits[0]
    if k % 2 == 1:
        # F_{d, 2r+1} = NOT( AND_d( F_{d, 2r} ) )
        chunk = d ** (k - 1)
        for i in range(d):
            if eval_normal_form(d, k - 1, bits[i * chunk:(i + 1) * chunk]) == 0:
                return 1
        return 0
    # Even k = 2r >= 2: F_{d, 2r} = OR_d( AND_d( F_{d, 2r-2} ) )
    sub_chunk = d ** (k - 2)
    outer_chunk = d ** (k - 1)
    for a in range(d):
        all_one = True
        for b in range(d):
            start = a * outer_chunk + b * sub_chunk
            if eval_normal_form(d, k - 2, bits[start:start + sub_chunk]) == 0:
                all_one = False
                break
        if all_one:
            return 1
    return 0


def restrict_even_F(d: int, k: int, free_vars: tuple[int, ...] | list[int]) -> list[int]:
    """Lemma 5.2(1): embed d^{r+1} free vars into F_{d,2r} by fixing others to 1."""
    assert k >= 2 and k % 2 == 0
    r = k // 2
    assert len(free_vars) == d ** (r + 1)
    if k == 2:
        return list(free_vars)
    sub_free = d ** r
    sub_leaves = d ** (k - 2)
    out: list[int] = []
    for a in range(d):
        out.extend(restrict_even_F(d, k - 2, free_vars[a * sub_free:(a + 1) * sub_free]))
        for _b in range(1, d):
            out.extend([1] * sub_leaves)
    return out


def restrict_even_to_AND(d: int, k: int, free_vars: tuple[int, ...] | list[int]) -> list[int]:
    """Lemma 5.2(2) helper tau_r: embed d^r free vars into F_{d,2r} by fixing others to 0."""
    assert k >= 0 and k % 2 == 0
    r = k // 2
    assert len(free_vars) == d ** r
    if k == 0:
        return list(free_vars)
    sub_free = d ** (r - 1)
    sub_leaves = d ** (k - 2)
    out: list[int] = []
    for b in range(d):
        out.extend(restrict_even_to_AND(d, k - 2, free_vars[b * sub_free:(b + 1) * sub_free]))
    for _a in range(1, d):
        out.extend([0] * (d * sub_leaves))
    return out


def restrict_odd_F(d: int, k: int, free_vars: tuple[int, ...] | list[int]) -> list[int]:
    """Lemma 5.2(2): embed d^{r+1} free vars into F_{d,2r+1} by fixing others to 0."""
    assert k >= 1 and k % 2 == 1
    r = (k - 1) // 2
    assert len(free_vars) == d ** (r + 1)
    sub_free = d ** r
    out: list[int] = []
    for a in range(d):
        out.extend(restrict_even_to_AND(d, k - 1, free_vars[a * sub_free:(a + 1) * sub_free]))
    return out


def eval_OR_AND(M: int, N: int, bits: tuple[int, ...] | list[int]) -> int:
    assert len(bits) == M * N
    for i in range(M):
        if all(bits[i * N + j] == 1 for j in range(N)):
            return 1
    return 0


def eval_NAND(L: int, bits: tuple[int, ...] | list[int]) -> int:
    assert len(bits) == L
    return 0 if all(b == 1 for b in bits) else 1


def det_bit_pattern(seed: int, length: int) -> list[int]:
    """Deterministic LCG bit generator (zero random module)."""
    state = (seed * 1103515245 + 12345) & 0x7FFFFFFF
    out: list[int] = []
    for _ in range(length):
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        out.append((state >> 16) & 1)
    return out


def run_suite_1() -> None:
    print("[Suite 1] Normal form (Lemma 5.1) & exact variable restrictions (Lemma 5.2)")
    # 1a. Exhaustive normal form verification
    for d, k in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2)]:
        n = d ** k
        for bits in itertools.product((0, 1), repeat=n):
            assert eval_F_dk(d, k, bits) == eval_normal_form(d, k, bits)
        # Check monotonicity boundary values for even k
        if k % 2 == 0:
            assert eval_F_dk(d, k, (0,) * n) == 0
            assert eval_F_dk(d, k, (1,) * n) == 1
        print(f"  EXHAUSTIVE normal form PASS: F_{{{d},{k}}} ({2 ** n} inputs)")

    # 1b. Exhaustive restriction verification
    for d, k in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2)]:
        if k % 2 == 0:
            r = k // 2
            M, N = d ** r, d
            for bits in itertools.product((0, 1), repeat=M * N):
                emb = restrict_even_F(d, k, bits)
                assert len(emb) == d ** k
                assert eval_F_dk(d, k, emb) == eval_OR_AND(M, N, bits)
            # Also verify tau_r -> AND_{d^r}
            for bits in itertools.product((0, 1), repeat=M):
                emb = restrict_even_to_AND(d, k, bits)
                assert eval_F_dk(d, k, emb) == (1 if all(b == 1 for b in bits) else 0)
            print(f"  EXHAUSTIVE restriction PASS: F_{{{d},{k}}} -> OR_{M} o AND_{N} ({2 ** (M * N)} inputs)")
        else:
            r = (k - 1) // 2
            L = d ** (r + 1)
            for bits in itertools.product((0, 1), repeat=L):
                emb = restrict_odd_F(d, k, bits)
                assert len(emb) == d ** k
                assert eval_F_dk(d, k, emb) == eval_NAND(L, bits)
            print(f"  EXHAUSTIVE restriction PASS: F_{{{d},{k}}} -> NAND_{L} ({2 ** L} inputs)")

    # 1c. Deterministic structured + critical tests for larger (d, k)
    for d, k in [(2, 5), (2, 6), (3, 3), (3, 4), (4, 3), (4, 4)]:
        if k % 2 == 0:
            r = k // 2
            M, N = d ** r, d
            cases: list[list[int]] = []
            # Critical 0-inputs: one 0 per row at deterministic shifts
            for shift in range(N):
                bits = [1] * (M * N)
                for i in range(M):
                    bits[i * N + ((i + shift) % N)] = 0
                cases.append(bits)
            # Critical 1-inputs: one all-1 row, one 0 in every other row
            for skip in range(M):
                bits = [1] * (M * N)
                for i in range(M):
                    if i != skip:
                        bits[i * N + (i % N)] = 0
                cases.append(bits)
            # Deterministic LCG bit patterns
            for s in range(1, 30):
                cases.append(det_bit_pattern(s * 97 + d * 13 + k, M * N))
            for bits in cases:
                emb = restrict_even_F(d, k, bits)
                val_f = eval_F_dk(d, k, emb)
                assert val_f == eval_normal_form(d, k, emb)
                assert val_f == eval_OR_AND(M, N, bits)
            print(f"  STRUCTURED+CRITICAL PASS: F_{{{d},{k}}} -> OR_{M} o AND_{N} ({len(cases)} cases)")
        else:
            r = (k - 1) // 2
            L = d ** (r + 1)
            cases = [[1] * L, [0] * L]
            for j in range(L):
                bits = [1] * L
                bits[j] = 0
                cases.append(bits)
            for s in range(1, 30):
                cases.append(det_bit_pattern(s * 101 + d * 17 + k, L))
            for bits in cases:
                emb = restrict_odd_F(d, k, bits)
                val_f = eval_F_dk(d, k, emb)
                assert val_f == eval_normal_form(d, k, emb)
                assert val_f == eval_NAND(L, bits)
            print(f"  STRUCTURED+CRITICAL PASS: F_{{{d},{k}}} -> NAND_{L} ({len(cases)} cases)")


# ============================================================================
# Suite 2: Exact Chebyshev Polynomial Identities & Growth Bound (Lemma 3.1)
# ============================================================================

def chebyshev_coeffs(m: int) -> list[int]:
    """Return exact integer coefficients [c_0, c_1, ..., c_m] of T_m(z)."""
    if m == 0:
        return [1]
    if m == 1:
        return [0, 1]
    t_prev = [1]
    t_curr = [0, 1]
    for _ in range(2, m + 1):
        # T_{k} = 2 z T_{k-1} - T_{k-2}
        t_next = [0] + [2 * c for c in t_curr]
        for idx, c in enumerate(t_prev):
            t_next[idx] -= c
        t_prev, t_curr = t_curr, t_next
    return t_curr


def eval_poly(coeffs: list[int] | list[Fraction], z: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * z + c
    return acc


def run_suite_2() -> None:
    print("[Suite 2] Exact Chebyshev identities & growth bound (Lemma 3.1)")
    # Verify exact identities for m = 0..16 at rational squares delta = r^2
    test_rs = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(2, 5), Fraction(3, 7)]
    for m in range(17):
        Tm = chebyshev_coeffs(m)
        assert len(Tm) == m + 1
        for r in test_rs:
            delta = r * r
            w = fdiv(1 + r, 1 - r)
            inv_w = finv(w)
            z1 = fdiv(1 + delta, 1 - delta)
            # Check (w + w^{-1}) / 2 == z1
            assert fdiv(w + inv_w, Fraction(2)) == z1
            # Check T_m(z1) == (w^m + w^{-m}) / 2
            tm_val = eval_poly(Tm, z1)
            expected_tm = fdiv(w ** m + inv_w ** m, Fraction(2))
            assert tm_val == expected_tm
            # For even m = 2q, check half-angle identity exactly in Q:
            # (1 + T_{2q}(z1)) / 2 == ((w^q + w^{-q}) / 2)^2
            if m % 2 == 0:
                q = m // 2
                lhs = fdiv(1 + tm_val, Fraction(2))
                half = fdiv(w ** q + inv_w ** q, Fraction(2))
                assert lhs == half * half
    # Test Chebyshev growth bound |P(z1)| <= L * T_m(z1) on exact polynomials bounded by 1 on [-1,1]
    # Use convex combinations of Chebyshev polynomials P = sum a_k T_k with sum |a_k| <= 1 -> |P| <= 1 on [-1,1]
    for m in range(1, 10):
        Tm = chebyshev_coeffs(m)
        # Construct P(z) = (1/2) T_m(z) + (1/3) T_{m-1}(z) - (1/6) T_0(z), bounded by 1 on [-1, 1]
        Tm1 = chebyshev_coeffs(m - 1)
        P = [Fraction(0)] * (m + 1)
        for i, c in enumerate(Tm):
            P[i] += Fraction(1, 2) * c
        for i, c in enumerate(Tm1):
            P[i] += Fraction(1, 3) * c
        P[0] -= Fraction(1, 6)
        for z1 in [Fraction(11, 10), Fraction(3, 2), Fraction(2), Fraction(5)]:
            assert abs(eval_poly(P, z1)) <= eval_poly(Tm, z1)
    print("  PASS: Exact Chebyshev identities (m=0..16, 6 rational deltas) & growth tests")


# ============================================================================
# Suite 3: Exact Rational Verification of Lemma 3.2 & Master Inequality (1)
# ============================================================================

def ln_1px_over_1mx_bounds(x: Fraction, terms: int = 25) -> tuple[Fraction, Fraction]:
    """
    Exact rational lower and upper bounds for ln((1+x)/(1-x)) = 2 * sum_{k>=0} x^{2k+1}/(2k+1)
    for 0 < x < 1:
      lower = 2 * sum_{k=0}^{terms-1} x^{2k+1}/(2k+1)
      upper = lower + 2 * (x^{2*terms+1} / (2*terms+1)) * 1 / (1 - x^2).
    """
    assert Fraction(0) < x < Fraction(1)
    s = Fraction(0)
    x2 = x * x
    xp = x
    for k in range(terms):
        s += fdiv(xp, Fraction(2 * k + 1))
        xp *= x2
    lower = 2 * s
    tail = 2 * fdiv(fdiv(xp, Fraction(2 * terms + 1)), 1 - x2)
    return lower, lower + tail


def run_suite_3() -> None:
    print("[Suite 3] Exact rational bounds (Lemma 3.2) & Master Inequality (Theorem 1)")
    # 3a. Prove e < 11743/4320 < 272/100 and e^4 < 64 => ln 4 > 4/3 => 9 ln(4)/40 > 3/10 > 1/4
    fact = 1
    e_partial = Fraction(1)
    for j in range(1, 6):
        fact *= j
        e_partial += Fraction(1, fact)
    # Tail sum_{j>=6} 1/j! < (1/720) * (7/6) = 7/4320
    e_upper = e_partial + Fraction(7, 4320)
    assert e_upper == Fraction(11743, 4320)
    assert e_upper < Fraction(272, 100)
    assert Fraction(272, 100) ** 4 < Fraction(64)
    # Also check exact Taylor lower bound for ln(4) = 2 ln((1 + 1/3)/(1 - 1/3)) > 4/3
    ln2_lo, ln2_hi = ln_1px_over_1mx_bounds(Fraction(1, 3), terms=12)
    ln4_lo = 2 * ln2_lo
    assert ln4_lo > Fraction(4, 3)
    assert Fraction(9, 40) * ln4_lo > Fraction(3, 10)
    assert Fraction(3, 10) > Fraction(1, 4)
    # Check e^2 < 8 (used for N >= 8 in Theorem 1(4)-(5))
    assert e_upper * e_upper < Fraction(8)
    print(f"  PASS: e < {e_upper} < 272/100, (272/100)^4 < 64, 9*ln(4)/40 > 3/10 > 1/4, e^2 < 8")

    # 3b. Verify Lemma 3.2(1)-(2): ln((1+x)/(1-x)) <= 2x/(1-x^2) on (0,1) and <= (20/9)x on (0,1/2]
    for q in range(2, 41):
        for p in range(1, q):
            x = Fraction(p, q)
            _lo, hi = ln_1px_over_1mx_bounds(x, terms=20)
            assert hi <= fdiv(2 * x, 1 - x * x)
            if x <= Fraction(1, 2):
                assert hi <= Fraction(20, 9) * x
    print("  PASS: Lemma 3.2(1)-(2) certified across all reduced/unreduced p/q (q=2..40)")

    # 3c. Verify Master Inequality (1) in exact Fraction arithmetic rules out every integer D <= floor((1/4) M sqrt(N))
    # for eps = 1/2 across a wide grid of (M, N) using exact rational squares delta = r^2!
    checked_pairs = 0
    for M in [1, 2, 3, 4, 5, 8, 12]:
        for N in [1, 2, 3, 4, 9, 15, 16, 25, 36, 49, 64, 100]:
            # D_target = floor( (1/4) M sqrt(N) ) = isqrt(M^2 * N) // 4
            D_target = math.isqrt(M * M * N) // 4
            if D_target < M:
                # Immediately ruled out by D >= M
                checked_pairs += 1
                continue
            # Choose exact rational square delta = r^2 near 4/N: r = 2 / isqrt(N) (exact when N is square!)
            sN = math.isqrt(N)
            r = Fraction(2, sN)
            assert Fraction(0) < r <= Fraction(1, 2)
            delta = r * r
            m = D_target - M
            Tm = chebyshev_coeffs(m)
            z1 = fdiv(1 + delta, 1 - delta)
            lhs = fdiv(1 + eval_poly(Tm, z1), Fraction(2))
            R = fdiv(Fraction(N) * delta, 1 - (1 - delta) ** N)
            rhs = Fraction(1, 2) * (R ** M)
            assert lhs < rhs, f"Master bound failed at M={M}, N={N}, D={D_target}"
            checked_pairs += 1
    print(f"  PASS: Exact Fraction Master Inequality (1) verified for {checked_pairs} (M, N) pairs")


# ============================================================================
# Suite 4: Exact Fraction Phase-I Simplex LP + Exact Farkas Dual Certificates
# ============================================================================

def exact_simplex_feasibility(
    A: list[list[Fraction]],
    b: list[Fraction],
) -> tuple[bool, list[Fraction]]:
    """
    Exact Fraction-arithmetic Phase-I Simplex for A x <= b (x unrestricted).
    Returns:
      (True, x)  with A x <= b verified exactly, OR
      (False, y) with exact Farkas certificate y >= 0, y^T A == 0, y^T b < 0!
    Uses Bland's anti-cycling rule and zero floating-point arithmetic.
    """
    m = len(A)
    n = len(A[0])
    if all(bi >= 0 for bi in b):
        return True, [Fraction(0)] * n

    # Variables: 0..n-1 are u_j >= 0, n..2n-1 are v_j >= 0 (x = u - v),
    # 2n..2n+m-1 are slacks s_i >= 0, 2n+m is artificial z >= 0.
    num_vars = 2 * n + m + 1
    z_col = 2 * n + m

    # Tableau T[0..m-1] holds [A, -A, I, -1 | b]; track row-combination matrix Y[0..m-1] = I_m
    T: list[list[Fraction]] = []
    Y: list[list[Fraction]] = []
    for i in range(m):
        row = [Fraction(0)] * (num_vars + 1)
        for j in range(n):
            row[j] = A[i][j]
            row[n + j] = -A[i][j]
        row[2 * n + i] = Fraction(1)
        row[z_col] = Fraction(-1)
        row[num_vars] = b[i]
        T.append(row)
        yrow = [Fraction(0)] * m
        yrow[i] = Fraction(1)
        Y.append(yrow)

    # Objective row: minimize z -> reduced cost row starts as e_{z_col}, RHS = 0, Y_obj = 0
    obj = [Fraction(0)] * (num_vars + 1)
    obj[z_col] = Fraction(1)
    T.append(obj)
    Y.append([Fraction(0)] * m)
    basis = [2 * n + i for i in range(m)]

    def pivot(pr: int, pc: int) -> None:
        piv = T[pr][pc]
        inv_piv = finv(piv)
        row_pr = T[pr]
        y_pr = Y[pr]
        for k in range(num_vars + 1):
            row_pr[k] *= inv_piv
        for k in range(m):
            y_pr[k] *= inv_piv
        for r in range(m + 1):
            if r == pr:
                continue
            factor = T[r][pc]
            if factor != 0:
                row_r = T[r]
                y_r = Y[r]
                for k in range(num_vars + 1):
                    row_r[k] -= factor * row_pr[k]
                for k in range(m):
                    y_r[k] -= factor * y_pr[k]
        basis[pr] = pc

    # Initial pivot: bring z into the row with smallest (most negative) b_i
    min_row = 0
    for i in range(1, m):
        if T[i][num_vars] < T[min_row][num_vars]:
            min_row = i
    pivot(min_row, z_col)

    # Phase-I Bland iterations
    while True:
        enter = -1
        for c in range(num_vars):
            if T[m][c] < 0:
                enter = c
                break
        if enter == -1:
            break
        leave = -1
        best_ratio: Fraction | None = None
        for r in range(m):
            a = T[r][enter]
            if a > 0:
                ratio = fdiv(T[r][num_vars], a)
                if best_ratio is None or ratio < best_ratio or (ratio == best_ratio and basis[r] < basis[leave]):
                    best_ratio = ratio
                    leave = r
        assert leave != -1
        pivot(leave, enter)

    opt_z = -T[m][num_vars]
    if opt_z == 0:
        sol = [Fraction(0)] * num_vars
        for r in range(m):
            sol[basis[r]] = T[r][num_vars]
        x = [sol[j] - sol[n + j] for j in range(n)]
        # Independently verify A x <= b
        for i in range(m):
            lhs = sum(A[i][j] * x[j] for j in range(n))
            assert lhs <= b[i]
        return True, x
    else:
        # T[m] = e_{z_col} + y^T [A, -A, I, -1 | b], and all entries T[m][0..num_vars-1] >= 0,
        # while T[m][num_vars] = y^T b = -opt_z < 0!
        y = list(Y[m])
        # Independently verify exact Farkas certificate: y >= 0, y^T A == 0, y^T b < 0
        assert all(yi >= 0 for yi in y)
        for j in range(n):
            col_dot = sum(y[i] * A[i][j] for i in range(m))
            assert col_dot == 0
        yb = sum(y[i] * b[i] for i in range(m))
        assert yb < 0
        return False, y


def partitions_bounded(max_sum: int, length: int, max_part: int) -> list[tuple[int, ...]]:
    res: list[tuple[int, ...]] = []
    def rec(idx: int, rem: int, upper: int, cur: list[int]) -> None:
        if idx == length:
            res.append(tuple(cur))
            return
        for val in range(min(rem, upper), -1, -1):
            cur.append(val)
            rec(idx + 1, rem - val, val, cur)
            cur.pop()
    rec(0, max_sum, max_part, [])
    return res


def eval_monomial_sym_int(lam: tuple[int, ...], t: tuple[int, ...]) -> int:
    perms = set(itertools.permutations(lam))
    total = 0
    for p in perms:
        prod = 1
        for ti, ei in zip(t, p):
            if ei:
                prod *= ti ** ei
        total += prod
    return total


def exact_chebyshev_integer_lb(M: int, N: int, eps: Fraction) -> int:
    """
    Find largest integer D_lb certified in exact Fraction arithmetic by Master Inequality (1)
    across a grid of rational squares delta = r^2 in (0, 1).
    """
    if N == 1:
        return M
    # Candidate rational r = sqrt(delta) values in (0, 1)
    cand_rs: list[Fraction] = []
    for denom in [2, 3, 4, 5, 6, 8, 10, 12, 16]:
        for num in range(1, denom):
            cand_rs.append(Fraction(num, denom))
    # Remove duplicates while preserving deterministic order
    seen: set[Fraction] = set()
    rs: list[Fraction] = []
    for r in cand_rs:
        if r not in seen:
            seen.add(r)
            rs.append(r)

    D = M
    while True:
        # Can we rule out degree D?
        m = D - M
        Tm = chebyshev_coeffs(m)
        ruled_out = False
        for r in rs:
            delta = r * r
            z1 = fdiv(1 + delta, 1 - delta)
            lhs = fdiv(1 + eval_poly(Tm, z1), Fraction(2))
            R = fdiv(Fraction(N) * delta, 1 - (1 - delta) ** N)
            rhs = eps * (R ** M)
            if lhs < rhs:
                ruled_out = True
                break
        if ruled_out:
            D += 1
        else:
            return D


def run_suite_4() -> None:
    print("[Suite 4] Exact Fraction Simplex LP minimal degree D*(M,N) + Farkas duals (eps=1/2)")
    eps = Fraction(1, 2)
    test_pairs = [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 8), (2, 2), (2, 3), (2, 4), (3, 2), (3, 3)]
    for M, N in test_pairs:
        points = list(itertools.combinations_with_replacement(range(1, N + 1), M))
        d_star: int | None = None
        witness_x: list[Fraction] = []
        witness_lams: list[tuple[int, ...]] = []
        farkas_checked = False
        for D in range(M, M * N + 1):
            m = D - M
            lams = partitions_bounded(m, M, N - 1)
            A: list[list[Fraction]] = []
            b: list[Fraction] = []
            for t in points:
                pt = 1
                for ti in t:
                    pt *= ti
                row = [Fraction(pt * eval_monomial_sym_int(lam, t)) for lam in lams]
                A.append(row)
                b.append(Fraction(1))
                A.append([-v for v in row])
                b.append(-eps)
            ok, cert = exact_simplex_feasibility(A, b)
            if ok:
                d_star = D
                witness_x = cert
                witness_lams = lams
                break
            else:
                farkas_checked = True
        assert d_star is not None
        if d_star > M:
            assert farkas_checked

        # Independently check witness polynomial on ALL of {1..N}^M and check exact Bernoulli G(u)
        for t in itertools.product(range(1, N + 1), repeat=M):
            pt = 1
            for ti in t:
                pt *= ti
            val = Fraction(pt) * sum(
                witness_x[idx] * eval_monomial_sym_int(witness_lams[idx], t)
                for idx in range(len(witness_lams))
            )
            assert eps <= val <= Fraction(1)

        # Compute exact Bernoulli expectation G(u) at u = 1/3, 1/2, 3/4 and check (8)
        for u in [Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)]:
            p_zero = 1 - u
            G_u = Fraction(0)
            for t in itertools.product(range(1, N + 1), repeat=M):
                prob = Fraction(1)
                pt = 1
                for ti in t:
                    prob *= binom(N, ti) * (p_zero ** ti) * (u ** (N - ti))
                    pt *= ti
                val = Fraction(pt) * sum(
                    witness_x[idx] * eval_monomial_sym_int(witness_lams[idx], t)
                    for idx in range(len(witness_lams))
                )
                G_u += prob * val
            exact_pr = (1 - u ** N) ** M
            assert eps * exact_pr <= G_u <= exact_pr

        # Symbolically expand G(1 - p) = sum_{k=0}^{MN} c_k p^k in Q[p]:
        # Each t = (t_1,...,t_M) contributes P(t) * prod_i C(N, t_i) * p^{sum t_i} * (1 - p)^{MN - sum t_i}.
        # Check NON-TRIVIALLY: (i) c_0 == ... == c_{M-1} == 0 (exact divisibility p^M | G(1-p)),
        # (ii) c_k == 0 for ALL k > d_star (exact degree cancellation from MN down to d_star!),
        # (iii) eps * N^M <= c_M = H(1) <= N^M!
        MN = M * N
        poly_G = [Fraction(0)] * (MN + 1)
        for t in itertools.product(range(1, N + 1), repeat=M):
            s_t = sum(t)
            pt = 1
            comb_prod = 1
            for ti in t:
                pt *= ti
                comb_prod *= binom(N, ti)
            val = Fraction(pt) * sum(
                witness_x[idx] * eval_monomial_sym_int(witness_lams[idx], t)
                for idx in range(len(witness_lams))
            )
            weight = val * Fraction(comb_prod)
            rem_deg = MN - s_t
            for j in range(rem_deg + 1):
                sign = -1 if (j % 2 == 1) else 1
                poly_G[s_t + j] += weight * Fraction(sign * binom(rem_deg, j))
        for k_deg in range(M):
            assert poly_G[k_deg] == 0
        for k_deg in range(d_star + 1, MN + 1):
            assert poly_G[k_deg] == 0, f"Unexpected degree {k_deg} > {d_star} in G(1-p)"
        H_at_1 = poly_G[M]
        assert eps * Fraction(N ** M) <= H_at_1 <= Fraction(N ** M)

        cheb_d = exact_chebyshev_integer_lb(M, N, eps)
        assert d_star >= cheb_d
        assert 16 * d_star * d_star > M * M * N
        print(f"  PASS (M={M}, N={N}): exact D*={d_star} (Farkas@D*-1={'yes' if farkas_checked else 'D*=M'}), exact Cheb LB={cheb_d}")


# ============================================================================
# Suite 5: Corollary 4 Witness Polynomials & Lemma 2.2 Multilinear Uniqueness
# ============================================================================

def run_suite_5() -> None:
    print("[Suite 5] Corollary 4 nondeterministic witnesses & Lemma 2.2 multilinear uniqueness")
    # 5a. Exhaustively verify P_1 and P_0 for F_{d,2} = OR_d o AND_d (d = 2, 3)
    for d in [2, 3]:
        for bits in itertools.product((0, 1), repeat=d * d):
            fval = eval_OR_AND(d, d, bits)
            # P_1(x) = sum_{i=0}^{d-1} prod_{j=0}^{d-1} x_{i,j} (degree d)
            p1 = 0
            for i in range(d):
                prod = 1
                for j in range(d):
                    prod *= bits[i * d + j]
                p1 += prod
            # P_0(x) = prod_{i=0}^{d-1} sum_{j=0}^{d-1} (1 - x_{i,j}) (degree d)
            p0 = 1
            for i in range(d):
                row_zeros = sum(1 - bits[i * d + j] for j in range(d))
                p0 *= row_zeros
            if fval == 1:
                assert p1 >= 1 and p0 == 0
            else:
                assert p1 == 0 and p0 >= 1
        print(f"  EXHAUSTIVE PASS: F_{{{d},2}} degree-{d} witnesses P_1, P_0 verify rdeg <= {d} ({2 ** (d * d)} inputs)")

    # 5b. Exact Mobius inversion on {0,1}^L (L = 1..6) for indicator of 1^L
    for L in range(1, 7):
        # f(x) = 1 iff x == 1^L; multilinear coeff c_S = sum_{T subset S} (-1)^{|S|-|T|} f(1_T)
        for mask in range(1 << L):
            coeff = 0
            sub = mask
            while True:
                fval = 1 if sub == (1 << L) - 1 else 0
                if fval:
                    parity = (mask.bit_count() - sub.bit_count()) % 2
                    coeff += -1 if parity else 1
                if sub == 0:
                    break
                sub = (sub - 1) & mask
            if mask == (1 << L) - 1:
                assert coeff == 1
            else:
                assert coeff == 0
    print("  PASS: Exact Mobius inversion confirms unique multilinear polynomial for AND_L has degree L (L=1..6)")


# ============================================================================
# Suite 6: Self-AST Purity Audit
# ============================================================================

def run_suite_6() -> None:
    print("[Suite 6] Self-AST purity audit")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            root = node.module.split(".")[0]
            assert root in allowed_imports, f"Forbidden import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Forbidden constant: {node.value!r}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Forbidden ast.Div ('/')"
            if isinstance(node.op, ast.Pow):
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError("Forbidden negative ast.Pow")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int):
                    assert node.right.value >= 0, "Forbidden negative exponent"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in {"float", "complex", "pow"}, f"Forbidden call: {node.func.id}"
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in {"log", "sqrt", "exp", "acosh", "cosh", "random"}, (
                    f"Forbidden math/random attr: {node.func.attr}"
                )
    print("  PASS: Pure stdlib exact arithmetic (zero float/complex/Div/neg-Pow/random)")


def main() -> int:
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    run_suite_5()
    run_suite_6()
    print("\nALL 6 VERIFICATION SUITES PASSED: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
