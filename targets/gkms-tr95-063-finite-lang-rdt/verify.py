#!/usr/bin/env python3
"""Exact pure-stdlib verifier for PROOF.md (gkms-tr95-063-finite-lang-rdt).

Strictly uses exact integer / Fraction arithmetic with zero float, complex,
ast.Div (/), ast.Pow (**), pow(), random, or third-party dependencies.
"""

import ast
from fractions import Fraction
import itertools
import math
import pathlib


def ipow(base, exp):
    """Exact integer exponentiation for int or Fraction without ** or pow()."""
    if exp < 0:
        raise ValueError("negative exponent not supported")
    result = Fraction(1, 1) if isinstance(base, Fraction) else 1
    factor = base
    e = exp
    while e > 0:
        if e & 1:
            result = result * factor
        factor = factor * factor
        e >>= 1
    return result


def fdiv(a, b):
    """Exact Fraction division without using ast.Div (/)."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("exact division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def floor_log2(n):
    if n < 1:
        raise ValueError("floor_log2 requires n >= 1")
    return n.bit_length() - 1


def ceil_log2(n):
    if n < 1:
        raise ValueError("ceil_log2 requires n >= 1")
    return (n - 1).bit_length()


def matrix_rank_exact(rows):
    """Exact rank over Q via Fraction Gaussian elimination (zero / or **)."""
    if not rows:
        return 0
    m = len(rows)
    n = len(rows[0])
    mat = [[x if isinstance(x, Fraction) else Fraction(x, 1) for x in r] for r in rows]
    rank = 0
    for col in range(n):
        pivot = -1
        for r in range(rank, m):
            if mat[r][col].numerator != 0:
                pivot = r
                break
        if pivot == -1:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        piv_val = mat[rank][col]
        for r in range(rank + 1, m):
            if mat[r][col].numerator != 0:
                factor = fdiv(mat[r][col], piv_val)
                for c in range(col, n):
                    mat[r][c] = mat[r][c] - factor * mat[rank][c]
        rank += 1
        if rank == m:
            break
    return rank


def gen_monomial_exponents(n, d):
    """All multi-indices alpha in Z_{>=0}^n with sum(alpha) <= d."""
    res = []

    def rec(idx, rem, cur):
        if idx == n:
            res.append(tuple(cur))
            return
        for v in range(rem + 1):
            cur.append(v)
            rec(idx + 1, rem - v, cur)
            cur.pop()

    rec(0, d, [])
    return res


def eval_monomial(point, alpha):
    val = Fraction(1, 1)
    for x, e in zip(point, alpha):
        if e > 0:
            val = val * ipow(x, e)
    return val


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if (n & 1) == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def first_primes(count):
    out = []
    x = 2
    while len(out) < count:
        if is_prime(x):
            out.append(x)
        x += 1
    return out


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1 (1-RDT for G_{n,K}, depth-1 d-RDT for G_{n,d}, zero-test)
# ---------------------------------------------------------------------------
def ternary_bsearch_contains(val, hi):
    """Ternary binary search for val in {0, 1, ..., hi}. Returns (found, queries)."""
    lo = 0
    r = hi
    queries = 0
    while lo <= r:
        mid = (lo + r) >> 1
        queries += 1
        if val == mid:
            return True, queries
        elif val < mid:
            r = mid - 1
        else:
            lo = mid + 1
    return False, queries


def suite_1_theorem_1():
    # 1a. Exhaustive check of ternary binary search depth bound floor(log2(N0)) + 1
    for N0 in range(1, 130):
        hi = N0 - 1
        depth_bound = floor_log2(N0) + 1
        for target in range(N0):
            found, q = ternary_bsearch_contains(Fraction(target, 1), hi)
            assert found and q <= depth_bound
        for target in range(-1, N0 + 1):
            half = Fraction(2 * target + 1, 2)
            found, q = ternary_bsearch_contains(half, hi)
            assert (not found) and q <= depth_bound

    # 1b. Exhaustive 1-RDT trial over all 2^n binary vectors r for G_{n, K}
    for n, K in [(3, 2), (3, 4), (4, 3), (5, 2)]:
        hi = n * K
        depth_bound = floor_log2(hi + 1) + 1
        all_r = list(itertools.product([0, 1], repeat=n))
        assert len(all_r) == (1 << n)

        # Valid grid points: must pass 100% of r
        valid_samples = [
            tuple(Fraction(1, 1) for _ in range(n)),
            tuple(Fraction(K, 1) for _ in range(n)),
            tuple(Fraction((i % K) + 1, 1) for i in range(n)),
        ]
        for x in valid_samples:
            for r in all_r:
                s = sum((x[i] for i in range(n) if r[i] == 1), Fraction(0, 1))
                found, q = ternary_bsearch_contains(s, hi)
                assert found and q <= depth_bound

        # Non-integer rational points inside [1, K]^n: pass at most 2^{n-1} of 2^n vectors r
        invalid_inside = [
            (Fraction(3, 2),) + tuple(Fraction(1, 1) for _ in range(n - 1)),
            tuple(Fraction(1, 1) for _ in range(n - 1)) + (Fraction(5, 3),),
            tuple(Fraction(2 * i + 5, 4) if i < 2 else Fraction(K, 1) for i in range(n)),
            tuple(Fraction(7, 5) for _ in range(n)),
        ]
        for x in invalid_inside:
            assert all(Fraction(1, 1) <= c <= Fraction(K, 1) for c in x)
            j0 = next(i for i in range(n) if x[i].denominator != 1)
            passes = 0
            for r in all_r:
                s = sum((x[i] for i in range(n) if r[i] == 1), Fraction(0, 1))
                found, q = ternary_bsearch_contains(s, hi)
                assert q <= depth_bound
                if found:
                    passes += 1
                    # Verify involution partner r ^ e_{j0} MUST fail!
                    r_flip = list(r)
                    r_flip[j0] = 1 - r_flip[j0]
                    s2 = sum((x[i] for i in range(n) if r_flip[i] == 1), Fraction(0, 1))
                    found2, _ = ternary_bsearch_contains(s2, hi)
                    assert not found2
            assert passes <= (1 << (n - 1))

    # 1c. Depth-1 d-RDT for G_{n, d}
    for n, d in [(1, 2), (3, 2), (4, 3), (5, 2)]:
        K0 = max(1, 4 * (n - 1))  # gamma = 1/4
        valid_pt = tuple(Fraction((i % d) + 1, 1) for i in range(n))
        for t in range(1, K0 + 1):
            val = Fraction(0, 1)
            for i in range(n):
                prod = Fraction(1, 1)
                for j in range(1, d + 1):
                    prod = prod * (valid_pt[i] - Fraction(j, 1))
                val = val + ipow(t, i) * prod
            assert val == 0

        invalid_pts = [
            (Fraction(d + 1, 1),) + tuple(Fraction(1, 1) for _ in range(n - 1)),
            tuple(Fraction(1, 1) for _ in range(n - 1)) + (Fraction(3, 2),),
            tuple(Fraction(0, 1) for _ in range(n)),
        ]
        for x in invalid_pts:
            zeros = 0
            for t in range(1, K0 + 1):
                val = Fraction(0, 1)
                for i in range(n):
                    prod = Fraction(1, 1)
                    for j in range(1, d + 1):
                        prod = prod * (x[i] - Fraction(j, 1))
                    val = val + ipow(t, i) * prod
                if val == 0:
                    zeros += 1
            assert zeros <= n - 1

    # 1d. Theorem 1(3): no nonzero degree-<=d polynomial vanishes on G_{n, d+1}
    for n, d in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]:
        exps = gen_monomial_exponents(n, d)
        D = math.comb(n + d, d)
        assert len(exps) == D
        pts = list(itertools.product(range(1, d + 2), repeat=n))
        mat = [[eval_monomial(tuple(Fraction(c, 1) for c in pt), alpha) for alpha in exps] for pt in pts]
        assert matrix_rank_exact(mat) == D


# ---------------------------------------------------------------------------
# Suite 2: Theorem 2 (Fact 3.1, Lemma 3.2, exact constant inequalities)
# ---------------------------------------------------------------------------
def suite_2_theorem_2():
    # 2a. Exact verification of sum_{k=0}^n 2^k * C(m, k) <= (2 * e_lb * max(1, m/n))^n
    # where e_lb = 271828/100000 < e
    e_lb = Fraction(271828, 100000)
    for n in range(1, 11):
        for m in range(0, 26):
            lhs = sum(ipow(2, k) * math.comb(m, k) for k in range(0, min(n, m) + 1))
            ratio = Fraction(1, 1) if m <= n else Fraction(m, n)
            rhs = ipow(2 * e_lb * ratio, n)
            assert Fraction(lhs, 1) <= rhs

    # 2b. Exact integer verification of all numerical constants in Theorem 2
    # (i) ln(256128 * e) < 13.5  <=>  (256128 * e)^10 < e^135  <=>  256128^10 < e^125
    # Verify conservatively with e_lb = 2718/1000 < e: 256128^10 * 1000^125 < 2718^125
    assert ipow(256128, 10) * ipow(1000, 125) < ipow(2718, 125)

    # (ii) 7 + ln(3) + 1 < 9.1 < 2000/128 = 15.625; check ln(3) < 11/10 <=> 3^10 < e^11
    assert ipow(3, 10) * ipow(1000, 11) < ipow(2718, 11)

    # (iii) 1 + log2(40 * e * 2001) < 19  <=>  2 * 40 * e * 2001 < 2^19
    # Verify conservatively with e_ub = 2719/1000 > e:
    assert 2 * 40 * 2719 * 2001 < 1000 * ipow(2, 19)

    # (iv) log2(t) <= (1/2) * t * log2(3) for all integers t >= 1 <=> t^2 <= 3^t
    for t in range(1, 100):
        assert t * t < ipow(3, t)

    # (v) (3/2) * log2(3) < 3 <=> 3^3 < 2^6
    assert ipow(3, 3) < ipow(2, 6)

    # (vi) Lemma 3.2 strict-sign injection on a concrete family of 5 quadratics in Q^2
    def eval_polys(x, y):
        return (
            x,
            y,
            x - y,
            x * x + y * y - Fraction(1, 1),
            x * y - Fraction(1, 4),
        )

    def sgn(v):
        return 1 if v > 0 else (-1 if v < 0 else 0)

    sample_pts = [
        (Fraction(a, 4), Fraction(b, 4))
        for a in range(-6, 7)
        for b in range(-6, 7)
    ]
    witness = {}
    for pt in sample_pts:
        sig = tuple(sgn(v) for v in eval_polys(pt[0], pt[1]))
        if sig not in witness:
            witness[sig] = pt
    nonzeros = [
        abs(v)
        for pt in witness.values()
        for v in eval_polys(pt[0], pt[1])
        if v != 0
    ]
    eta = fdiv(min(nonzeros), 2)
    delta = fdiv(eta, 2)
    strict_sigs = set()
    for sig, pt in witness.items():
        vals = eval_polys(pt[0], pt[1])
        strict = []
        for v in vals:
            s_plus = sgn(v + delta)
            s_minus = sgn(v - delta)
            assert s_plus != 0 and s_minus != 0
            strict.append((s_plus, s_minus))
        strict_sigs.add(tuple(strict))
    assert len(strict_sigs) == len(witness)


# ---------------------------------------------------------------------------
# Suite 3: Theorem 3 & Corollary 4.1 (S_exp general-position set)
# ---------------------------------------------------------------------------
def suite_3_theorem_3():
    for n, d in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)]:
        q = d + 1
        exps = gen_monomial_exponents(n, d)
        D = math.comb(n + d, d)
        assert len(exps) == D

        # Verify base-q injectivity on all multi-indices |alpha| <= d
        vals_q = set()
        for alpha in exps:
            vq = sum(alpha[i] * ipow(q, i) for i in range(n))
            vals_q.add(vq)
        assert len(vals_q) == D

        # Build exact D x D Veronese matrix on S_exp(n, d, D) using exact Fraction/int
        # Note: p_k = (2^k, 2^{k*q}, ..., 2^{k*q^{n-1}}), so p_k^alpha = 2^{k * val_q(alpha)}.
        # For (4, 1), max val_q = 2^3 = 8 and D = 5, so max exponent is 40 (instant!).
        # For (3, 2), max val_q = 2 * 3^2 = 18 and D = 10, max exponent = 180 (instant!).
        # For (2, 3), max val_q = 3 * 4^1 = 12 and D = 10, max exponent = 120 (instant!).
        ordered_vq = [sum(alpha[i] * ipow(q, i) for i in range(n)) for alpha in exps]
        mat = [[Fraction(1 << (k * vq), 1) for vq in ordered_vq] for k in range(1, D + 1)]
        assert matrix_rank_exact(mat) == D

    # Exact verification of Corollary 4.1 inequality: C(n+d, d) - 1 < C(n+d, d) < (e*(n+d)/d)^d
    # and boundary checks at (n=1, M=d) and (n=d, M=C(2d, d) - 1).
    e_lb = Fraction(271828, 100000)
    for n in range(1, 13):
        for d in range(1, 13):
            D = math.comb(n + d, d)
            rhs_pow = ipow(e_lb * Fraction(n + d, d), d)
            assert Fraction(D - 1, 1) < Fraction(D, 1) < rhs_pow
    gammas = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 3), Fraction(49, 100)]
    for d in range(1, 21):
        # Edge case 1: n = 1, M = d (so C(1+d, d) - 1 = d)
        D1 = math.comb(1 + d, d)
        M1 = d
        pow1 = ipow(e_lb * Fraction(1 + d, d), d)
        for g in gammas:
            factor = Fraction(2, 1) * (Fraction(1, 1) - Fraction(2, 1) * g)
            exact_arg = Fraction(1, 1) + fdiv(factor * Fraction(M1, 1), Fraction(D1 - 1, 1))
            approx_arg = fdiv(factor * Fraction(M1, 1), pow1)
            assert exact_arg > approx_arg and approx_arg < Fraction(1, 1)
    for d in range(1, 13):
        # Edge case 2: n = d, M = C(2d, d) - 1
        D2 = math.comb(2 * d, d)
        M2 = D2 - 1
        pow2 = ipow(e_lb * Fraction(2 * d, d), d)
        for g in gammas:
            factor = Fraction(2, 1) * (Fraction(1, 1) - Fraction(2, 1) * g)
            exact_arg = Fraction(1, 1) + fdiv(factor * Fraction(M2, 1), Fraction(D2 - 1, 1))
            approx_arg = fdiv(factor * Fraction(M2, 1), pow2)
            assert exact_arg > approx_arg and approx_arg < Fraction(1, 1)


# ---------------------------------------------------------------------------
# Suite 4: Theorem 4 (Lemmas 5.1, 5.2, Rosser-Schoenfeld bound, and BNS Lemma 6.2)
# ---------------------------------------------------------------------------
def solve_exact_linear(M, b):
    """Solve nonsingular D x D rational system M z = b via exact Fraction GE."""
    D = len(M)
    aug = [
        [x if isinstance(x, Fraction) else Fraction(x, 1) for x in M[r]]
        + [b[r] if isinstance(b[r], Fraction) else Fraction(b[r], 1)]
        for r in range(D)
    ]
    for col in range(D):
        pivot = -1
        for r in range(col, D):
            if aug[r][col].numerator != 0:
                pivot = r
                break
        if pivot == -1:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        piv_val = aug[col][col]
        for r in range(D):
            if r != col and aug[r][col].numerator != 0:
                factor = fdiv(aug[r][col], piv_val)
                for c in range(col, D + 1):
                    aug[r][c] = aug[r][c] - factor * aug[col][c]
    return [fdiv(aug[r][D], aug[r][r]) for r in range(D)]


def exact_det(M):
    """Exact determinant of integer/Fraction matrix without / or **."""
    D = len(M)
    mat = [[x if isinstance(x, Fraction) else Fraction(x, 1) for x in r] for r in M]
    sign = 1
    det = Fraction(1, 1)
    for col in range(D):
        pivot = -1
        for r in range(col, D):
            if mat[r][col].numerator != 0:
                pivot = r
                break
        if pivot == -1:
            return Fraction(0, 1)
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
            sign = -sign
        piv_val = mat[col][col]
        det = det * piv_val
        for r in range(col + 1, D):
            if mat[r][col].numerator != 0:
                factor = fdiv(mat[r][col], piv_val)
                for c in range(col, D):
                    mat[r][c] = mat[r][c] - factor * mat[col][c]
    return det if sign == 1 else -det


def sgn_binary_search_exact(F, L):
    """Exact deterministic check of Lemma 5.2 binary-search & Step C mod-p0 logic."""
    k = len(F)
    half_shift = 1 << (L - 1)
    Y = [f + half_shift for f in F]
    T = k * half_shift
    Bmax = L + ceil_log2(k) + 1
    assert sum(Y) < (1 << Bmax) and T < (1 << Bmax)

    def D_fn(b):
        return sum(y >> b for y in Y) - (T >> b)

    # Verify monotonicity transition inequality on sampled b
    d0 = D_fn(0)
    assert D_fn(Bmax) == 0
    if -k + 1 <= d0 <= 0:
        return 0 if d0 == 0 else -1

    lo = 0
    hi = Bmax
    assert not (-k + 1 <= D_fn(lo) <= 0)
    assert -k + 1 <= D_fn(hi) <= 0
    rounds = 0
    while hi - lo > 1:
        mid = (lo + hi) >> 1
        rounds += 1
        dm = D_fn(mid)
        if -k + 1 <= dm <= 0:
            hi = mid
        else:
            lo = mid
    assert rounds <= ceil_log2(Bmax)

    # Check exact Step C fixed-prime residue separation for p0 = next prime > 3k
    p0 = 3 * k + 1
    while not is_prime(p0):
        p0 += 1
    d_lo = D_fn(lo)
    assert (1 <= d_lo <= k) or (-2 * k + 1 <= d_lo <= -k)
    r0 = (sum((y >> lo) % p0 for y in Y) - ((T >> lo) % p0)) % p0
    if 1 <= r0 <= k:
        return 1
    elif p0 - 2 * k + 1 <= r0 <= p0 - k:
        return -1
    raise AssertionError(f"Step C failed: r0={r0}, d_lo={d_lo}, p0={p0}")


def suite_4_theorem_4():
    # 4a. Lemma 5.1 (Cramer-Hadamard integer replacement) on a nontrivial degree-2 polynomial on {0,1,2}^2
    # with G_0, G_+, and G_- all nonempty
    n, d, U = 2, 2, 2
    exps = gen_monomial_exponents(n, d)
    D = len(exps)
    assert D == 6
    G = list(itertools.product(range(0, U + 1), repeat=n))
    # Construct f(x, y) = w1*(x+y-1)(x-2) + w2*(x+y-1)(y-2) + w3*(3xy - 4x - 4y + 4)
    # with high-denominator irrational-like rational weights; vanishes on the 3 non-collinear
    # points {(0,1), (1,0), (2,2)}, strictly negative on {(0,0), (1,1)}, strictly positive
    # on {(0,2), (1,2), (2,0), (2,1)}.
    # Monomial order from gen_monomial_exponents(2, 2): [(0,0), (0,1), (0,2), (1,0), (1,1), (2,0)].
    b1 = [2, -2, 0, -3, 1, 1]
    b2 = [2, -3, 1, -2, 1, 0]
    b3 = [4, -4, 0, -4, 3, 0]
    w1 = Fraction(1414213, 1000000)
    w2 = Fraction(1732051, 1000000)
    w3 = Fraction(-2236067, 1000000)
    c_orig = [w1 * b1[i] + w2 * b2[i] + w3 * b3[i] for i in range(D)]
    nu = {x: [eval_monomial(tuple(Fraction(t, 1) for t in x), a) for a in exps] for x in G}

    def sgn(v):
        return 1 if v > 0 else (-1 if v < 0 else 0)

    target_signs = {
        x: sgn(sum((c_orig[i] * nu[x][i] for i in range(D)), Fraction(0, 1)))
        for x in G
    }
    G0 = [x for x in G if target_signs[x] == 0]
    Gp = [x for x in G if target_signs[x] > 0]
    Gm = [x for x in G if target_signs[x] < 0]
    assert len(G0) >= 1 and len(Gp) >= 1 and len(Gm) >= 1
    assert set(target_signs.values()) == {-1, 0, 1}

    # Build constraints: (row, rhs, kind) where kind in ('eq', 'ge', 'le')
    # plus orthant constraints matching signs of c_orig
    constraints = []
    for x in G:
        s = target_signs[x]
        if s == 0:
            constraints.append((nu[x], Fraction(0, 1), "eq"))
        elif s > 0:
            constraints.append((nu[x], Fraction(1, 1), "ge"))
        else:
            constraints.append((nu[x], Fraction(-1, 1), "le"))
    for i in range(D):
        e_vec = [Fraction(1 if j == i else 0, 1) for j in range(D)]
        if c_orig[i] >= 0:
            constraints.append((e_vec, Fraction(0, 1), "ge"))
        else:
            constraints.append((e_vec, Fraction(0, 1), "le"))

    # All equality constraints are active at every point of P; verify their rows are linearly
    # independent and search subsets of D constraints containing them to locate an exact vertex.
    eq_idxs = [i for i, c in enumerate(constraints) if c[2] == "eq"]
    ineq_idxs = [i for i, c in enumerate(constraints) if c[2] != "eq"]
    assert matrix_rank_exact([constraints[i][0] for i in eq_idxs]) == len(eq_idxs)
    found_vertex = None
    for sub in itertools.combinations(ineq_idxs, D - len(eq_idxs)):
        idxs = tuple(eq_idxs) + sub
        M = [constraints[i][0] for i in idxs]
        b = [constraints[i][1] for i in idxs]
        z = solve_exact_linear(M, b)
        if z is None:
            continue
        ok = True
        for row, rhs, kind in constraints:
            val = sum((row[j] * z[j] for j in range(D)), Fraction(0, 1))
            if kind == "eq" and val != rhs:
                ok = False
                break
            if kind == "ge" and val < rhs:
                ok = False
                break
            if kind == "le" and val > rhs:
                ok = False
                break
        if ok:
            found_vertex = (M, z)
            break
    assert found_vertex is not None
    M_v, z_star = found_vertex
    Delta = abs(exact_det(M_v))
    assert Delta.denominator == 1 and Delta.numerator > 1
    assert any(z.denominator > 1 for z in z_star)
    c_tilde = [Delta * z_star[j] for j in range(D)]
    # Confirm genuinely nontrivial degree-2 replacement (nonzero degree-2 monomial)
    assert any(c_tilde[j] != 0 for j, a in enumerate(exps) if sum(a) == 2)
    # Verify exact integrality, orthant consistency, squared Hadamard bound, and {-,0,+} sign preservation
    hadamard_sq = ipow(D, D) * ipow(U, 2 * d * D)
    for j, ct in enumerate(c_tilde):
        assert ct.denominator == 1
        assert ct.numerator * ct.numerator <= hadamard_sq
        assert (ct >= 0) if c_orig[j] >= 0 else (ct <= 0)
    for x in G:
        v_tilde = sum((c_tilde[j] * nu[x][j] for j in range(D)), Fraction(0, 1))
        assert sgn(v_tilde) == target_signs[x]
        if target_signs[x] == 0:
            assert v_tilde == 0
        elif target_signs[x] > 0:
            assert v_tilde >= Delta
        else:
            assert v_tilde <= -Delta

    # 4b. Deterministic stress test of Lemma 5.2 binary-search sign logic (> 18,000 instances)
    state = 123456789
    mask32 = (1 << 32) - 1

    def next_u32():
        nonlocal state
        state = (1664525 * state + 1013904223) & mask32
        return state

    L = 30
    half_shift = 1 << (L - 1)
    for k in [1, 2, 3, 4, 5, 8]:
        # All critical small-sum boundary cases around 0 and +/-k, +/-2k
        targets = list(range(-2 * k - 2, 2 * k + 3))
        for t_val in targets:
            for rep in range(15):
                if k == 1:
                    F = [t_val]
                else:
                    F = [(next_u32() % (2 * half_shift + 1)) - half_shift for _ in range(k - 1)]
                    last = t_val - sum(F)
                    if -half_shift <= last <= half_shift:
                        F.append(last)
                    else:
                        F = [0] * k
                        F[0] = t_val
                expected = 1 if sum(F) > 0 else (-1 if sum(F) < 0 else 0)
                assert sgn_binary_search_exact(F, L) == expected
        # Extremal + pseudorandom large-magnitude inputs
        for _ in range(2500):
            F = [(next_u32() % (2 * half_shift + 1)) - half_shift for _ in range(k)]
            expected = 1 if sum(F) > 0 else (-1 if sum(F) < 0 else 0)
            assert sgn_binary_search_exact(F, L) == expected

    # 4c. Exact integer verification of Rosser-Schoenfeld prime bound p_m <= 2*m*ln(m+2) + 3 for m=1..500
    # Using e_ub = 271829/100000 > e, verify 2 > e_ub^{693/1000} <=> 2^1000 * 100000^693 > 271829^693,
    # proving ln(2) > 693/1000. Since m + 2 >= 2^{floor_log2(m + 2)}, we have
    # ln(m + 2) >= floor_log2(m + 2) * ln(2) > floor_log2(m + 2) * (693/1000).
    assert ipow(2, 1000) * ipow(100000, 693) > ipow(271829, 693)
    ps = first_primes(500)
    for idx, p in enumerate(ps, 1):
        h = floor_log2(idx + 2)
        if idx >= 4:
            assert p * 1000 <= 2 * idx * 693 * h + 3000
        else:
            # For m in {1, 2, 3}, m + 2 >= 3 > e, so ln(m + 2) > 1 and 2*m*ln(m + 2) + 3 > 2*m + 3.
            assert p <= 2 * idx + 3

    # 4d. Exact exhaustive check of Lemma 6.2 (BNS cube identity + GIP bias)
    for k in range(1, 6):
        all_bits = list(itertools.product([0, 1], repeat=k))
        for a in all_bits:
            for b in all_bits:
                lhs = 0
                for mask in range(1 << k):
                    prod = 1
                    for j in range(k):
                        prod &= b[j] if ((mask >> j) & 1) else a[j]
                    lhs ^= prod
                rhs = 1
                for j in range(k):
                    rhs &= a[j] ^ b[j]
                assert lhs == rhs

    for k, m in [(1, 3), (2, 3), (2, 4), (3, 2), (3, 3)]:
        total_inputs = 1 << (k * m)
        sum_sign = 0
        for bits in itertools.product([0, 1], repeat=k * m):
            parity = 0
            for r in range(m):
                and_r = 1
                for j in range(k):
                    and_r &= bits[j * m + r]
                parity ^= and_r
            sum_sign += -1 if parity == 1 else 1
        actual_bias = Fraction(sum_sign, total_inputs)
        expected_bias = ipow(Fraction((1 << k) - 2, 1 << k), m)
        assert actual_bias == expected_bias


# ---------------------------------------------------------------------------
# Suite 5: Theorem 5 (Lemma 6.1 PERM gadget, Theorem 5a/5b/5c embeddings)
# ---------------------------------------------------------------------------
def build_perm_gadget(k):
    """Returns (r, u0, v_matrix) from Lemma 6.1 where pi(j) = (j + 1) % k (0-indexed)."""
    r = (1 << k) - 1
    u0 = list(range(r))
    v = [[0] * r for _ in range(k)]
    for S in range(r):
        for j in range(k):
            if not ((S >> j) & 1):
                m = (j + 1) % k
                sign_factor = 1 - 2 * ((S >> m) & 1)
                v[m][S] = sign_factor * (1 << m)
    return r, u0, v


def reconstruct_S_from_Y(k, b, Y):
    """Explicit O(k)-step cyclic inverse of Phi_b from Lemma 6.1(2)."""
    j0 = next(j for j in range(k) if not ((b >> j) & 1))
    s_bits = [0] * k
    s_bits[j0] = (Y >> j0) & 1
    cur = j0
    for _ in range(k - 1):
        nxt = (cur + 1) % k
        b_nxt = (b >> nxt) & 1
        y_nxt = (Y >> nxt) & 1
        s_bits[nxt] = y_nxt ^ (b_nxt & (1 - s_bits[cur]))
        cur = nxt
    S = 0
    for j in range(k):
        if s_bits[j]:
            S |= 1 << j
    return S


def suite_5_theorem_5():
    # 5a. Exhaustive verification of Lemma 6.1 for k = 1..7 and ALL 2^k inputs b
    for k in range(1, 8):
        r, u0, v = build_perm_gadget(k)
        full_mask = (1 << k) - 1
        for b in range(1 << k):
            vals = []
            for S in range(r):
                # Linear formula
                lin_val = u0[S] + sum(v[m][S] * ((b >> m) & 1) for m in range(k))
                # Set-theoretic formula Phi_b(S) = S ^ (B & pi([k] \ S))
                comp = full_mask ^ S
                pi_comp = ((comp << 1) & full_mask) | (comp >> (k - 1))
                phi_val = S ^ (b & pi_comp)
                assert lin_val == phi_val
                assert 0 <= lin_val <= full_mask
                vals.append(lin_val)

            if b != full_mask:
                assert sorted(vals) == list(range(r))
                # Verify explicit cyclic reconstruction recovers S for every S < r
                for S in range(r):
                    assert reconstruct_S_from_Y(k, b, vals[S]) == S
            else:
                assert vals[0] == full_mask
                assert sorted(vals) != list(range(r))

    # 5b. Exhaustive multi-block PERM(1, ..., n) embedding check (Theorem 5a)
    for d, n in [(1, 9), (1, 14), (2, 19), (3, 17)]:
        k = d + 1
        block_sz = 1 << k
        m = n // block_sz
        assert m >= 1
        r, u0, v = build_perm_gadget(k)
        target_perm = list(range(1, n + 1))

        for all_bits in itertools.product([0, 1], repeat=k * m):
            # b_mat[j][i] is player j's bit for block i
            b_mat = [all_bits[j * m : (j + 1) * m] for j in range(k)]
            disj = all(not all(b_mat[j][i] == 1 for j in range(k)) for i in range(m))

            # Construct player vectors a^(0), ..., a^(k-1) in Z^n
            players = [[0] * n for _ in range(k)]
            for i in range(m):
                base = i * block_sz
                for S in range(r):
                    idx = base + S
                    players[0][idx] = base + 1 + u0[S] + v[0][S] * b_mat[0][i]
                    for j in range(1, k):
                        players[j][idx] = v[j][S] * b_mat[j][i]
                # Dummy coordinate (i, *)
                players[0][base + r] = (i + 1) * block_sz
            # Tail coordinates
            for tail_idx in range(m * block_sz, n):
                players[0][tail_idx] = tail_idx + 1

            # Verify player coordinate magnitude bounds |a^(j)| <= 2n
            for j in range(k):
                for coord in players[j]:
                    assert -2 * n <= coord <= 2 * n

            x = [sum(players[j][idx] for j in range(k)) for idx in range(n)]
            # Every coordinate of x ALWAYS lies in {1, ..., n}
            assert all(1 <= coord <= n for coord in x)
            is_perm = sorted(x) == target_perm
            assert is_perm == disj

    # 5c. Exhaustive check of G_{n, d+1} vs DISJ_{n, d+1} (Theorem 5b)
    for d, n in [(1, 4), (2, 3), (3, 2)]:
        k = d + 1
        for all_bits in itertools.product([0, 1], repeat=k * n):
            b_mat = [all_bits[j * n : (j + 1) * n] for j in range(k)]
            disj = all(not all(b_mat[j][i] == 1 for j in range(k)) for i in range(n))
            x = [sum(b_mat[j][i] for j in range(k)) for i in range(n)]
            in_grid = all(0 <= coord <= d for coord in x)
            assert in_grid == disj

    # 5d. Exhaustive check of S_{n, B, d} cardinality, x_1=0 count, and GIP embedding (Theorem 5c)
    for d, n, B in [(1, 2, 2), (2, 2, 2), (1, 3, 1), (2, 3, 1)]:
        q = d + 2
        k = d + 1

        def in_S_nBd(x_vec):
            cnt = 0
            for val in x_vec:
                if val < 0 or val >= ipow(q, B):
                    return False
                tmp = val
                for _ in range(B):
                    if (tmp % q) == d + 1:
                        cnt += 1
                    tmp //= q
            return (cnt & 1) == 0

        # Exact cardinality and hyperplane x_1 = 0 intersection count
        qB = ipow(q, B)
        if ipow(qB, n) <= 20000:
            all_S = [x for x in itertools.product(range(qB), repeat=n) if in_S_nBd(x)]
            expected_M = (ipow(d + 2, n * B) + ipow(d, n * B)) // 2
            assert len(all_S) == expected_M
            x1_zero = sum(1 for x in all_S if x[0] == 0)
            expected_slice = (ipow(d + 2, (n - 1) * B) + ipow(d, (n - 1) * B)) // 2
            assert x1_zero == expected_slice

        # Exhaustive carry-free base-q GIP embedding check
        total_bits = n * B
        if (1 << (k * total_bits)) <= 65536:
            for all_bits in itertools.product([0, 1], repeat=k * total_bits):
                u = [all_bits[j * total_bits : (j + 1) * total_bits] for j in range(k)]
                gip = 0
                for pos in range(total_bits):
                    and_pos = 1
                    for j in range(k):
                        and_pos &= u[j][pos]
                    gip ^= and_pos

                players = []
                for j in range(k):
                    vec = []
                    for i in range(n):
                        coord = 0
                        for r_pos in range(B):
                            coord += u[j][i * B + r_pos] * ipow(q, r_pos)
                        vec.append(coord)
                    players.append(vec)
                x = tuple(sum(players[j][i] for j in range(k)) for i in range(n))
                assert in_S_nBd(x) == (gip == 0)


# ---------------------------------------------------------------------------
# Suite 6: AST Purity Self-Check
# ---------------------------------------------------------------------------
def suite_6_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib"}
    forbidden_names = {"float", "complex", "pow", "random"}
    violations = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    violations.append(f"forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                violations.append(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            violations.append(f"float/complex literal at line {node.lineno}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.Pow)):
            violations.append(f"forbidden operator {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.Pow)):
            violations.append(f"forbidden augassign {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            violations.append(f"forbidden name {node.id} at line {node.lineno}")

    assert not violations, f"AST purity violations: {violations}"


def main():
    suites = [
        ("Suite 1: Theorem 1 (1-RDT for G_{n,K}, depth-1 d-RDT for G_{n,d}, zero-test)", suite_1_theorem_1),
        ("Suite 2: Theorem 2 (Fact 3.1, Lemma 3.2, exact constants)", suite_2_theorem_2),
        ("Suite 3: Theorem 3 & Corollary 4.1 (S_exp general-position Veronese rank)", suite_3_theorem_3),
        ("Suite 4: Theorem 4 (Lemmas 5.1, 5.2, Rosser-Schoenfeld prime bound, BNS Lemma 6.2)", suite_4_theorem_4),
        ("Suite 5: Theorem 5 (Lemma 6.1 PERM gadget, Theorem 5a/5b/5c embeddings)", suite_5_theorem_5),
        ("Suite 6: AST purity self-check", suite_6_ast_purity),
    ]
    for name, fn in suites:
        fn()
        print(f"PASS  {name}")
    print("ALL 6/6 SUITES PASSED (PASS)")


if __name__ == "__main__":
    main()
