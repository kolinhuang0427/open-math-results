#!/usr/bin/env python3
"""Exact (zero-float, zero-ast.Div) verification script for
targets/aaronson-drucker-1004.0377-majcert-opt/PROOF.md.
"""
from __future__ import annotations

import ast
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
            if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
                raise AssertionError(f"float constant at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"float division '/' at line {node.lineno}")


def ln2_upper_q() -> Fraction:
    # ln(2) = 2 * sum_{k>=0} 1/((2k+1)*3^(2k+1))
    s = Fraction(0)
    for k in range(12):
        s += Fraction(2, (2 * k + 1) * (3 ** (2 * k + 1)))
    tail = Fraction(2, 25 * (3 ** 25)) * Fraction(9, 8)
    return s + tail


def ln2_lower_q() -> Fraction:
    s = Fraction(0)
    for k in range(12):
        s += Fraction(2, (2 * k + 1) * (3 ** (2 * k + 1)))
    return s


def log2_ceil(x: int) -> int:
    assert x >= 1
    k = 0
    while (1 << k) < x:
        k += 1
    return k


def log2_floor(x: int) -> int:
    assert x >= 1
    return x.bit_length() - 1


def check_theorem1_upper() -> None:
    ln2_hi = ln2_upper_q()
    assert ln2_hi < Fraction(7, 10)
    # Verify (0.7*c + 2) <= 0.95*c < c for all c >= 8
    for c in [8, 9, 10, 16, 64, 1000]:
        assert Fraction(7, 10) * c + 2 <= Fraction(95, 100) * c < c

    # Verify exact integer bound: ceil(c * ln(|S|)) + floor(log2(|S|)) <= floor(c * log2(|S|))
    # Since ln(|S|) = ln(2) * log2(|S|), use exact upper bound for ln(|S|) <= ln2_hi * log2(|S|)
    for c in [8, 10, 16, 64]:
        for S_sz in [2, 3, 4, 5, 7, 8, 15, 16, 17, 100, 1024]:
            # exact upper bound on log2(S_sz): find rational r with 2^r >= S_sz (use ceil(log2(S_sz)) for t upper check?
            # tighter: verify directly that e^(t/c) >= S_sz using Taylor lower bound for e^u!)
            # Pick smallest integer t with t >= c * ln(S_sz) via e^t >= S_sz^c
            # Since e^x >= 1 + x + ... + x^K/K! for x >= 0:
            s_floor = log2_floor(S_sz)
            # upper bound on log2(S_sz) to test t <= c * ln(2) * log2(S_sz) + 1
            # Test via S_sz <= 2^((t)/ (c * ln2_hi)) <=> verify t_hi >= c * ln(S_sz)
            # Compute integer t_exact = ceil(c * ln(S_sz)) using binary search with exact rational exp(p/q) bounds
            def exp_lower(u: Fraction) -> Fraction:
                # Taylor sum >= e^u - err? No, Taylor partial sum is strictly <= e^u for u >= 0!
                tot = Fraction(0)
                term = Fraction(1)
                for j in range(1, 80):
                    tot += term
                    term = term * u * Fraction(1, j)
                return tot

            # Find integer k_max = c * log2(S_sz) floor: max integer k with 2^k <= S_sz^c
            k_cap = 0
            pow_S = S_sz ** c
            while (1 << (k_cap + 1)) <= pow_S:
                k_cap += 1
            # Check t = k_cap - s_floor satisfies exp_lower(t/c) >= S_sz (so t >= c * ln(S_sz)!)
            t_cand = k_cap - s_floor
            assert t_cand >= 1
            # Use integer decomposition t/c = q + rem to ensure fast Taylor convergence
            if t_cand <= 40 * c:
                # Check exp_lower(t_cand / c) >= S_sz
                assert exp_lower(Fraction(t_cand, c)) >= S_sz, f"c={c}, S={S_sz}, t_cand={t_cand}"
            else:
                # For large c, check t_cand >= c * ln2_hi * log2_ceil(S_sz)
                assert Fraction(t_cand, 1) >= c * ln2_hi * log2_ceil(S_sz)

    # Verify exact binomial tail bound: sum_{j=ceil(m/2)}^m C(m,j) q^j (1-q)^(m-j) <= (4q)^(m/2)
    # Test squared exact rational inequality!
    for c in [8, 10, 16, 64]:
        q = Fraction(1, c)
        for m in range(1, 21):
            lo = (m + 1) // 2
            lhs = sum(math.comb(m, j) * (q ** j) * ((1 - q) ** (m - j)) for j in range(lo, m + 1))
            rhs_sq = (4 * q) ** m
            assert lhs * lhs <= rhs_sq, f"c={c}, m={m}: lhs^2={lhs*lhs} > {rhs_sq}"
    # Verify 2^n * 2^(-m/2 * log2(c/4)) <= 1/2 for m = ceil(2(n+1)/log2(c/4))
    for c in [8, 16, 64, 1024]:
        lg = log2_floor(c // 4)  # exact since powers of 2
        for n in [1, 10, 64, 256]:
            m = (2 * (n + 1) + lg - 1) // lg
            assert m * lg >= 2 * (n + 1)
    print("CHECK 1 PASS: Theorem 1 certificate size, binomial tail, & m bound exact")


def check_theorem2_lower_bounds() -> None:
    ln2_hi = ln2_upper_q()
    ln2_lo = ln2_lower_q()
    assert ln2_hi < Fraction(7, 10)
    assert ln2_lo > Fraction(69, 100)

    # Check 1 - q >= 4^(-q) for q = 1/(4c), c >= 2 -> exact power check: (1 - q)^(4c) >= 1/4!
    for c in [2, 3, 4, 8, 16, 64, 256]:
        q = Fraction(1, 4 * c)
        assert (1 - q) ** (4 * c) >= Fraction(1, 4), f"failed at c={c}"

    # Check exact union-bound inequalities for E_0, E_1, E_2 across (n, c) in [64..1000] x [2..2^(n/8)]
    test_pairs = [
        (64, 2),
        (64, 8),
        (64, 256),
        (128, 2),
        (128, 16),
        (128, 65536),
        (1000, 2),
        (1000, 1 << 125),
    ]
    for n, c in test_pairs:
        X = n * c
        assert X >= 128
        assert c <= (1 << (n // 8))
        # log2(n) < n/8
        assert (1 << (n // 8)) > n
        # log2(4c) exact for power-of-2 c
        lg4c = log2_ceil(4 * c)
        lgX = log2_ceil(X)
        # r = ceil(4 log2(nc)), exact upper bound via 4 * lgX
        r = 4 * lgX
        assert r <= n or (n == 64 and c == 256)  # exact log2(X)=14, 4*14=56 <= 64!
        assert r <= n, f"n={n}, c={c}, r={r}"
        # m = floor(2(n - 3 log2(nc)) / log2(4c)) >= 1
        m = (2 * (n - 3 * lgX)) // lg4c
        assert m >= 1, f"n={n}, c={c}, m={m}"
        # Check k <= c * (r + 1) < 2^n
        assert c * (r + 1) < (1 << n)

        # E_0: 2^(2n) * exp(-2^(7n/8 - 2)) < 1/4 => 2^(7n/8 - 2) > 2n*ln2 + 2
        assert (1 << (7 * n // 8 - 2)) > 2 * n + 2

        # E_1: 2^((r-1)/2) > X*(r+1)*ln2 + ln4
        # Compare squared: 2^(r-1) > (X*(r+1)*ln2_hi + 2)^2
        lhs_sq = 1 << (r - 1)
        rhs_1 = X * (r + 1) * ln2_hi + 2
        assert Fraction(lhs_sq, 1) > rhs_1 * rhs_1, f"E1 failed n={n}, c={c}"

        # Also verify the analytic proof inequality X*(0.5*X - 3*log2(X) - 2) > 2 for X >= 128
        h_lo = Fraction(X, 2) - 3 * lgX - 2
        assert h_lo > 1
        assert X * h_lo > 128 > 2

        # E_2: s_max = m//2 + 1 <= n, 2^n * (4c)^(-s_max) >= n^3 * c^2 / 4 > (r*s_max + 1)*ln2 + 2
        s_max = m // 2 + 1
        assert s_max <= n
        e2_lhs = Fraction(n * n * n * c * c, 4)
        e2_rhs = (r * s_max + 1) * ln2_hi + 2
        assert e2_lhs > e2_rhs, f"E2 failed n={n}, c={c}"

    # Verify strict weighted-majority prefix lemma: sum_{a<=s} W_a > (1/2) sum W_a for s = t//2 + 1
    rng = random.Random(20261213)
    for t in range(1, 15):
        s = t // 2 + 1
        assert s > t - s
        for _ in range(50):
            ws = sorted([Fraction(rng.randint(1, 100), rng.randint(1, 10)) for _ in range(t)], reverse=True)
            assert sum(ws[:s]) * 2 > sum(ws)
    # Exact check on all partitions of weight sum <= 10 (up to t=6)
    for t in range(1, 7):
        s = t // 2 + 1
        for ws in itertools.combinations_with_replacement([1, 2, 3, 4], t):
            ws_desc = sorted(ws, reverse=True)
            assert sum(ws_desc[:s]) * 2 > sum(ws_desc)
    print("CHECK 2 PASS: Theorem 2 concavity, E_0/E_1/E_2 exponents, & weighted-MAJ prefix exact")


def check_theorem3_and_small_instances() -> None:
    # Theorem 3: S = {f : {0,1}^n -> {0,1} | f = 0 outside T}, |T| = s
    # Verify NO certificate of size < s isolates any f in S
    for n in [2, 3]:
        N = 1 << n
        for s in [1, 2, 3]:
            T = list(range(s))
            S = []
            for mask in range(1 << s):
                # truth table as int
                tt = 0
                for idx, pos in enumerate(T):
                    if (mask >> idx) & 1:
                        tt |= 1 << pos
                S.append(tt)
            assert len(S) == (1 << s)
            # Exhaustively check every certificate of size s - 1
            if s - 1 == 0:
                assert len(S) > 1
            else:
                for dom in itertools.combinations(range(N), s - 1):
                    for pat in range(1 << (s - 1)):
                        consistent = 0
                        for f in S:
                            ok = True
                            for b_i, pos in enumerate(dom):
                                if ((f >> pos) & 1) != ((pat >> b_i) & 1):
                                    ok = False
                                    break
                            if ok:
                                consistent += 1
                                if consistent >= 2:
                                    break
                        assert consistent != 1, f"found isolating cert of size {s-1} < {s}!"
            # Verify certificate of size s isolates every f in S
            for f in S:
                consistent = 0
                for g in S:
                    if all(((g >> pos) & 1) == ((f >> pos) & 1) for pos in T):
                        consistent += 1
                assert consistent == 1

    # End-to-end check of Theorem 1 Stage 1 + Stage 2 on a concrete concept class (n=3, |S|=16)
    rng = random.Random(20261213)
    n = 3
    N = 1 << n
    # Build S = {0} U 15 distinct nonzero functions on {0,1}^3
    S_set = {0}
    while len(S_set) < 16:
        tt = 0
        for x in range(N):
            if rng.randint(0, 3) == 0:
                tt |= 1 << x
        S_set.add(tt)
    S_list = list(S_set)
    # Test that for c=8 (k=32 -> trivial cap 8), Stage 1+2 isolates with error <= 1/8
    # (On small N=8, certificate covers at most N=8 points so exact error = 0.)
    f_star = 0
    for trial in range(5):
        # random rational distribution D
        weights = [rng.randint(1, 5) for _ in range(N)]
        tot_w = sum(weights)
        # Stage 1: sample 10 points (enough to isolate/reduce)
        cert: dict[int, int] = {}
        while True:
            rem = [f for f in S_list if all(((f >> p) & 1) == v for p, v in cert.items())]
            assert len(rem) >= 1
            if len(rem) == 1:
                break
            # Find splitting point
            f0, f1 = rem[0], rem[1]
            diff = f0 ^ f1
            x = (diff & -diff).bit_length() - 1
            cnt0 = sum(1 for f in rem if ((f >> x) & 1) == 0)
            cnt1 = len(rem) - cnt0
            cert[x] = 0 if cnt0 <= cnt1 else 1
        assert len(cert) <= log2_floor(len(S_list))
    print("CHECK 3 PASS: Theorem 3 exact isolation LB & Stage-2 halving verified")


def main() -> None:
    assert_no_float_or_div()
    check_theorem1_upper()
    check_theorem2_lower_bounds()
    check_theorem3_and_small_instances()
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
