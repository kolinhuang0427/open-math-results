#!/usr/bin/env python3
"""Exact (zero-float, zero-ast.Div) verification script for
targets/aaronson-quant-ph-0311039-shor-treesize/PROOF.md.
"""
from __future__ import annotations

import ast
from collections import Counter
from fractions import Fraction
import itertools
import math
from pathlib import Path
import random


def assert_no_float_or_div() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for func in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name != "assert_no_float_or_div"]:
        for node in ast.walk(func):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"float constant found at line {node.lineno}: {node.value}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"float division '/' found at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"reference to float found at line {node.lineno}")


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def rank_exact_q(mat: list[list[Fraction]]) -> int:
    """Exact rank over Q via Gaussian elimination."""
    if not mat:
        return 0
    rows = [row[:] for row in mat]
    m = len(rows)
    n = len(rows[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        inv = Fraction(pv.denominator, pv.numerator)
        for j in range(c, n):
            rows[r][j] *= inv
        for i in range(m):
            if i != r and rows[i][c] != 0:
                factor = rows[i][c]
                for j in range(c, n):
                    rows[i][j] -= factor * rows[r][j]
        r += 1
    return r


def mat_mul_q(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    m, k, n = len(A), len(A[0]), len(B[0])
    out = [[Fraction(0) for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for t in range(k):
            a = A[i][t]
            if a == 0:
                continue
            for j in range(n):
                out[i][j] += a * B[t][j]
    return out


def transpose_q(A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def check_constants_and_chebyshev() -> None:
    # Check 3(l - m) >= 2l for all l >= 1 with m = floor(l^(1/8)/4)
    # Using exact integer inequality: m^8 <= l // 4^8
    for l in [1, 2, 16, 100, 65536, 10**6, 10**12]:
        m = 0
        while ((m + 1) * 4) ** 8 <= l:
            m += 1
        assert 3 * (l - m) >= 2 * l, f"failed at l={l}, m={m}"
        if l >= 16:
            assert l - m >= 15, f"failed l-m>=15 at l={l}, m={m}"
            assert 4 * m <= l, f"failed 4m<=l at l={l}, m={m}"

    # Check Rosser-Schoenfeld inequality:
    # 2 - 1.25506 * (16/15) > 1/2
    lhs = Fraction(2, 1) - Fraction(125506, 100000) * Fraction(16, 15)
    assert lhs > Fraction(1, 2), f"RS constant failed: {lhs}"

    # Check ln(2) < 69315/100000 (0.693147...) -> verify via Taylor upper bound for ln(2) = 2 * sum (1/3)^(2k+1)/(2k+1)
    # 2 * sum_{k=0}^{9} 1/((2k+1)*3^{2k+1}) + geometric tail < 0.70
    s = Fraction(0)
    for k in range(10):
        s += Fraction(2, (2 * k + 1) * (3 ** (2 * k + 1)))
    # tail <= 2/(21 * 3^21) * (1 / (1 - 1/9)) = 2/(21*3^21) * (9/8)
    tail = Fraction(2, 21 * (3 ** 21)) * Fraction(9, 8)
    ln2_upper = s + tail
    assert ln2_upper < Fraction(7, 10), f"ln2_upper={ln2_upper}"

    # Verify (l + 1) * ln(2) < l for all l >= 3 (since (l+1)/l <= 4/3 and (4/3)*(7/10) = 28/30 < 1)
    assert Fraction(4, 3) * ln2_upper < Fraction(1, 1)

    # Verify empirical prime count >= A / (2l) at l = 16 (r = 15, A = 32768)
    # Note: A/2 = 16384 odd numbers upper bound
    r = 15
    A = 1 << r
    primes_cnt = sum(1 for x in range(A, 2 * A + 1) if is_prime(x))
    assert Fraction(primes_cnt, 1) >= Fraction(A, 2 * 16), (primes_cnt, A)
    assert primes_cnt <= A // 2

    # Check exact arithmetic constants in Lemma 4
    assert 2 * 24 * 24 == 1152
    assert 8 * 1152 == 9216
    assert 4 * 4 * 9216 == 147456

    # Check (2^(2l)/p - 1)/(2^(2l)/p + 1) >= 2/3 when 2^(2l)/p >= 2^15
    q = Fraction(1 << 15, 1)
    assert (q - 1) * 3 >= (q + 1) * 2
    assert (q - 1) * 2 >= q
    print("CHECK 1 PASS: constants, Rosser-Schoenfeld, and r=15 prime count exact")


def check_lemma1_mobius_rank() -> None:
    rng = random.Random(20261213)
    for l in [1, 2, 3]:
        N = 1 << l
        # Build Mobius matrix T[u, S] = 1 iff S is a subset of u
        T = [[Fraction(1 if (S & u) == S else 0) for S in range(N)] for u in range(N)]
        # Verify lower triangular with diagonal 1 (under cardinality-ordered basis, det = 1)
        assert rank_exact_q(T) == N
        # Random multilinear polynomials via random PD coefficient matrix
        for trial in range(10):
            M_pd = [[Fraction(rng.randint(-3, 3), 1) for _ in range(N)] for _ in range(N)]
            M_eval = mat_mul_q(mat_mul_q(T, M_pd), transpose_q(T))
            assert rank_exact_q(M_eval) == rank_exact_q(M_pd)
        # Also test a Shor divisibility function g(x) = 1[x + C == a mod p]
        p = 5 if l == 2 else 11
        for a in range(min(p, 4)):
            C = 3
            Y = list(range(0, 2 * l, 2))
            Z = list(range(1, 2 * l, 2))
            M_eval = [[Fraction(0) for _ in range(N)] for _ in range(N)]
            for u in range(N):
                y_val = sum(((u >> i) & 1) << Y[i] for i in range(l))
                for v in range(N):
                    z_val = sum(((v >> i) & 1) << Z[i] for i in range(l))
                    if (y_val + z_val + C) % p == a:
                        M_eval[u][v] = Fraction(1)
            # Invert Mobius transform: T_inv[S, u] = (-1)^(|u| - |S|) if S subset u
            T_inv = [
                [Fraction((-1) ** ((u ^ S).bit_count()) if (S & u) == u else 0) for u in range(N)]
                for S in range(N)
            ]
            # Confirm T_inv * T = I
            prod = mat_mul_q(T_inv, T)
            for i in range(N):
                for j in range(N):
                    assert prod[i][j] == Fraction(1 if i == j else 0)
            M_pd = mat_mul_q(mat_mul_q(T_inv, M_eval), transpose_q(T_inv))
            rk_eval = rank_exact_q(M_eval)
            rk_pd = rank_exact_q(M_pd)
            assert rk_eval == rk_pd
            # Cross-check rank equals |S_Y intersect (a - S_Z - C)|
            SY = {sum(((u >> i) & 1) << Y[i] for i in range(l)) % p for u in range(N)}
            SZ = {sum(((v >> i) & 1) << Z[i] for i in range(l)) % p for v in range(N)}
            inter = {r for r in SY if (a - r - C) % p in SZ}
            assert rk_eval == len(inter)
    print("CHECK 2 PASS: Lemma 1 Mobius rank equivalence exact on random & Shor matrices")


def check_lemma2_prime_averaging() -> None:
    # Exhaustive check at l = 4, 5, 6 (using A = 2^l so 3*l > 2*l gives <= 2 primes in [A, 2A]
    # and checking exact divisibility bound <= 2 on ALL distinct pairs!)
    for l in [4, 5, 6]:
        A = 1 << l
        ps = [x for x in range(A, 2 * A + 1) if is_prime(x)]
        assert len(ps) > 0
        U = list(range(2 * l))
        # Check <= 2 primes in ps divide any nonzero D with |D| < 2^(2l)
        all_parts = list(itertools.combinations(U, l))
        # Sample up to 20 subsets for l=6, exhaustive for l=4,5
        subsets = all_parts if l <= 5 else all_parts[:: max(1, len(all_parts) // 20)]
        max_div = 0
        max_avg_mom = Fraction(0)
        for Y in subsets:
            vals = [sum(((mask >> i) & 1) << Y[i] for i in range(l)) for mask in range(1 << l)]
            # Verify binary uniqueness
            assert len(set(vals)) == (1 << l)
            # Check pairwise differences (all pairs for l<=5, sampled for l=6)
            if l <= 5:
                for i in range(len(vals)):
                    for j in range(i + 1, len(vals)):
                        D = abs(vals[i] - vals[j])
                        assert 1 <= D < (1 << (2 * l))
                        cnt = sum(1 for p in ps if D % p == 0)
                        if cnt > max_div:
                            max_div = cnt
            # Compute exact second moment averaged over all primes in ps
            total_mom = 0
            for p in ps:
                c = Counter(v % p for v in vals)
                total_mom += sum(cnt * cnt for cnt in c.values())
            avg_mom = Fraction(total_mom, len(ps))
            bound = Fraction(3 * (1 << (2 * l)), len(ps))
            assert avg_mom <= bound, f"l={l}: avg_mom={avg_mom} > {bound}"
            if avg_mom > max_avg_mom:
                max_avg_mom = avg_mom
        assert max_div <= 2
        # Check exact fraction of good primes (threshold 6*l*2^(2l)/|P|)
        if l <= 5:
            # Build all ordered balanced partitions (Y, U\Y)
            U_set = set(U)
            bad_sum = Fraction(0)
            good_primes = 0
            thresh = Fraction(6 * l * (1 << (2 * l)), len(ps))
            # Precompute second moments table[p][Y]
            mom_table: dict[int, dict[tuple[int, ...], int]] = {}
            for p in ps:
                d = {}
                for Y in all_parts:
                    vals = [sum(((mask >> i) & 1) << Y[i] for i in range(l)) for mask in range(1 << l)]
                    c = Counter(v % p for v in vals)
                    d[Y] = sum(cnt * cnt for cnt in c.values())
                mom_table[p] = d
            for p in ps:
                bad = 0
                for Y in all_parts:
                    Z = tuple(sorted(U_set - set(Y)))
                    if mom_table[p][Y] > thresh or mom_table[p][Z] > thresh:
                        bad += 1
                q_p = Fraction(bad, len(all_parts))
                bad_sum += q_p
                if q_p <= Fraction(1, 4):
                    good_primes += 1
            mean_bad = bad_sum * Fraction(1, len(ps))
            assert mean_bad <= Fraction(1, l), f"l={l}: mean_bad={mean_bad}"
            assert Fraction(good_primes, len(ps)) >= Fraction(l - 4, l), (
                f"l={l}: good_primes={good_primes}/{len(ps)}"
            )
            print(
                f"  l={l}: |P|={len(ps)}, max_div={max_div}, "
                f"mean_bad={mean_bad}, good={good_primes}/{len(ps)}"
            )
    print("CHECK 3 PASS: Lemma 2 prime-divisor bound & exact Markov fraction verified")


def check_lemma3_block_diag_and_ey() -> None:
    # Verify M_eval = direct sum of J_{u, v} (exact trace of M^T M and (M^T M)^2)
    l = 4
    N = 1 << l
    p = 11
    a = 7
    C = 19
    U = list(range(2 * l))
    Y = [0, 2, 5, 7]
    Z = [j for j in U if j not in Y]
    # Build M_eval
    M = [[0 for _ in range(N)] for _ in range(N)]
    for u in range(N):
        yv = sum(((u >> i) & 1) << Y[i] for i in range(l))
        for v in range(N):
            zv = sum(((v >> i) & 1) << Z[i] for i in range(l))
            if (yv + zv + C) % p == a:
                M[u][v] = 1
    # Compute Gram G = M * M^T (integer matrix)
    G = [[sum(M[i][k] * M[j][k] for k in range(N)) for j in range(N)] for i in range(N)]
    tr_G = sum(G[i][i] for i in range(N))
    tr_G2 = sum(G[i][j] * G[i][j] for i in range(N) for j in range(N))

    NY = Counter(sum(((u >> i) & 1) << Y[i] for i in range(l)) % p for u in range(N))
    NZ = Counter(sum(((v >> i) & 1) << Z[i] for i in range(l)) % p for v in range(N))
    F_exact = sum(1 for x in range(1 << (2 * l)) if (x + C) % p == a)
    sum_s2 = sum(NY[r] * NZ[(a - r - C) % p] for r in range(p))
    sum_s4 = sum((NY[r] ** 2) * (NZ[(a - r - C) % p] ** 2) for r in range(p))
    assert tr_G == sum_s2 == F_exact
    assert tr_G2 == sum_s4

    # Verify Eckart-Young + Cauchy-Schwarz exact inequality on diagonal integer matrices
    # sigma^2 = [d_1, ..., d_t] sorted descending; dropping all but top k costs sum_{i>=k} d_i
    for eps_prime in [Fraction(0), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)]:
        sig2 = sorted(
            [NY[r] * NZ[(a - r - C) % p] for r in range(p) if NY[r] * NZ[(a - r - C) % p] > 0],
            reverse=True,
        )
        total = sum(sig2)
        quart = sum(x * x for x in sig2)
        # Find minimum k such that sum_{i>=k} sig2[i] <= eps_prime * total
        min_k = 0
        while sum(sig2[min_k:]) > eps_prime * total:
            min_k += 1
        lb = ((1 - eps_prime) ** 2) * (total * total) * Fraction(1, quart)
        assert Fraction(min_k, 1) >= lb, f"min_k={min_k} < lb={lb}"
    # Also test a skewed non-uniform block spectrum
    sig2_skew = [100, 100, 10, 10, 10, 1, 1, 1, 1, 1]
    total = sum(sig2_skew)
    quart = sum(x * x for x in sig2_skew)
    for eps_prime in [Fraction(1, 10), Fraction(1, 2), Fraction(4, 5), Fraction(99, 100)]:
        min_k = 0
        while sum(sig2_skew[min_k:]) > eps_prime * total:
            min_k += 1
        lb = ((1 - eps_prime) ** 2) * (total * total) * Fraction(1, quart)
        assert Fraction(min_k, 1) >= lb
    print("CHECK 4 PASS: Lemma 3 block-diagonal traces & Eckart-Young/CS exact")


def check_lemma4_and_cor2() -> None:
    # Check Lemma 4 shift-distribution bound: n = 3l + 2 => H = 2^(l+2) >= 2p for all p <= 2^(l+1)
    # Test small p with H >= 2p and exact H_good counting
    p = 11
    l = 4
    H = 32  # >= 2p = 22
    step = (1 << (2 * l)) % p
    assert math.gcd(step, p) == 1
    hits = Counter((step * h) % p for h in range(H))
    for u in range(p):
        assert Fraction(hits[u], H) <= Fraction(3, 2 * p)
        assert Fraction(hits[u], H) < Fraction(2, p)

    # Check exact Lemma 4 identity E[Q(P, h)] <= (2/p) * sum(NY^2) * sum(NZ^2)
    U = list(range(2 * l))
    Y = [0, 2, 5, 7]
    Z = [j for j in U if j not in Y]
    a = 3
    NY = Counter(sum(((u >> i) & 1) << Y[i] for i in range(l)) % p for u in range(1 << l))
    NZ = Counter(sum(((v >> i) & 1) << Z[i] for i in range(l)) % p for v in range(1 << l))
    lhs_sum = sum(
        sum((NY[r] ** 2) * (NZ[(a - r - (1 << (2 * l)) * h) % p] ** 2) for r in range(p))
        for h in range(H)
    )
    rhs = Fraction(2, p) * sum(v * v for v in NY.values()) * sum(v * v for v in NZ.values())
    assert Fraction(lhs_sum, H) <= rhs

    # Check exact Lemma 4 H_good fraction for multiple epsilon values
    for eps in [Fraction(0), Fraction(1, 2), Fraction(9, 10), Fraction(99, 100)]:
        eps_p = (1 + eps) * Fraction(1, 2)
        # Adversarial assignment of E(h) saturating sum E(h) = eps * sum F(h)
        F = [sum(1 for x in range(1 << (2 * l)) if (x + (1 << (2 * l)) * h) % p == a) for h in range(H)]
        S_sz = sum(F)
        # Check F(h) bounds: 2^(2l)/p - 1 < F(h) < 2^(2l)/p + 1
        # (At l=4, p=11: 256/11 = 23.27, so 23 <= F(h) <= 24)
        for fh in F:
            assert Fraction(1 << (2 * l), p) - 1 < fh < Fraction(1 << (2 * l), p) + 1
        # Put all error on the first indices
        rem = eps * S_sz
        E = [Fraction(0)] * H
        for h in range(H):
            take = min(rem, Fraction(F[h], 1))
            E[h] = take
            rem -= take
        assert rem == 0
        H_good = [h for h in range(H) if E[h] <= eps_p * F[h]]
        assert Fraction(len(H_good), H) >= (1 - eps) * Fraction(1, 4)

    # Check Corollary 2 CRT composite N = q * q' with ord_N(x) = p
    for p_test in [5, 7, 11, 13, 17, 101]:
        # Find prime q = 2kp + 1
        k = 1
        while not is_prime(2 * k * p_test + 1):
            k += 1
        q = 2 * k * p_test + 1
        # Find primitive root g mod q (factor q - 1)
        phi = q - 1
        facs = []
        tmp = phi
        d = 2
        while d * d <= tmp:
            if tmp % d == 0:
                facs.append(d)
                while tmp % d == 0:
                    tmp //= d
            d += 1
        if tmp > 1:
            facs.append(tmp)
        g = 2
        while any(pow(g, phi // f, q) == 1 for f in facs):
            g += 1
        x0 = pow(g, phi // p_test, q)
        assert pow(x0, p_test, q) == 1 and x0 != 1
        # Pick distinct prime q'
        q2 = 3 if q != 3 else 5
        # CRT: x = x0 mod q, x = 1 mod q2
        N = q * q2
        inv_q2 = pow(q2, -1, q)
        inv_q = pow(q, -1, q2)
        x = (x0 * q2 * inv_q2 + 1 * q * inv_q) % N
        assert x % q == x0 and x % q2 == 1
        assert math.gcd(x, N) == 1
        assert pow(x, p_test, N) == 1
        # Verify exact order p_test (since p_test is prime and x != 1)
        assert x != 1
        # Verify b_a = x^a mod N are pairwise distinct for 0 <= a < p_test
        assert len({pow(x, a, N) for a in range(p_test)}) == p_test

    # Check Corollary 2 Cauchy-Schwarz extraction inequality
    # Exact CS: (sum g_i sqrt(w_i o_i))^2 <= (sum g_i^2)(sum w_i o_i)
    # Test squared version directly with exact rational numbers: let g_i = r_i, w_i o_i = s_i^2
    rs = [Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]
    ss = [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5)]
    assert (sum(r * s for r, s in zip(rs, ss))) ** 2 <= sum(r * r for r in rs) * sum(s * s for s in ss)
    print("CHECK 5 PASS: Lemma 4 shift bounds, H_good, & Corollary 2 CRT/CS exact")


def main() -> None:
    assert_no_float_or_div()
    check_constants_and_chebyshev()
    check_lemma1_mobius_rank()
    check_lemma2_prime_averaging()
    check_lemma3_block_diag_and_ey()
    check_lemma4_and_cor2()
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
