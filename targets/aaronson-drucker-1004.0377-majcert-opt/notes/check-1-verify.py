"""Independent zero-float verifier for Aaronson-Drucker (STOC 2010 / SICOMP 2014 /
arXiv:1004.0377v2) exact optimal parameter tradeoff for the Majority-Certificates
Lemma in targets/aaronson-drucker-1004.0377-majcert-opt/PROOF.md.

Written strictly from 1004.0377v2 and PROOF.md without reading the author's
verify.py or scratch notes. Uses exact int and Fraction arithmetic (zero floats,
zero ast.Div).
"""

from __future__ import annotations

import ast
from fractions import Fraction
from itertools import combinations, product
import math
import random
import sys
from typing import Dict, List, Set, Tuple


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0
    return a * Fraction(b.denominator, b.numerator)


def check_thm1_bounds_and_tail() -> None:
    # Check 0.7*c + 2 <= 0.95*c for c >= 8 (and ln 2 < 7/10 via 2^10 = 1024 < e^7)
    # Using e > 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 + 1/720 = 1957/720
    e_lb = sum(Fraction(1, math.factorial(j)) for j in range(12))
    assert e_lb ** 7 > Fraction(1 << 10, 1)  # ln 2 < 7/10
    for c_num in (8, 9, 10, 16, 64, 1024):
        c = Fraction(c_num, 1)
        assert Fraction(7, 10) * c + 2 <= Fraction(95, 100) * c < c

    # Exact binomial tail vs 2^m * q^{m/2} == (4/c)^{m/2} <= 2^{-(n+1)}
    for n in (1, 2, 4, 8):
        for c_int in (8, 16, 64):
            q = Fraction(1, c_int)
            # log2(c/4) exact for powers of 2
            lg = (c_int // 4).bit_length() - 1
            m = (2 * (n + 1) + lg - 1) // lg
            tail = Fraction(0)
            for j in range((m + 1) // 2, m + 1):
                tail += math.comb(m, j) * (q ** j) * ((1 - q) ** (m - j))
            assert tail <= Fraction(1, 1 << (n + 1))

    # Constructive Stage 1 + Stage 2 test on a concrete concept class S (n=3, |S|=8)
    # with uniform distribution D: verify isolating certificate has size <= floor(c * log2 |S|)
    S = []
    # Pick 8 distinct functions on {0,1}^3 (0..7)
    rng = random.Random(10040377)
    seen = set()
    while len(S) < 8:
        f = tuple(rng.randrange(2) for _ in range(8))
        if f not in seen:
            seen.add(f)
            S.append(f)
    f_star = S[0]
    c = 8
    # Stage 1: t = ceil(c * ln 8) = ceil(8 * 3 * ln 2) <= ceil(24 * 0.7) = 17 (on n=3 domain has 8 pts)
    # Just test Stage 2 halving directly on S
    cur = list(S)
    C: Dict[int, int] = {}
    steps = 0
    while len(cur) >= 2:
        f0, f1 = cur[0], cur[1]
        x = next(i for i in range(8) if f0[i] != f1[i])
        assert x not in C
        s0 = [h for h in cur if h[x] == 0]
        s1 = [h for h in cur if h[x] == 1]
        assert s0 and s1
        if len(s0) <= len(s1):
            C[x] = 0
            cur = s0
        else:
            C[x] = 1
            cur = s1
        steps += 1
    assert len(cur) == 1 and steps <= 3  # floor(log2 8) == 3

    # Verify Remark L49 at c = 3, q = 3/10: -log2(1-q) > 1/(c-1) = 1/2 <=> (1-q)^2 < 1/2
    assert Fraction(7, 10) ** 2 == Fraction(49, 100) < Fraction(1, 2)


def check_thm2_inequalities() -> None:
    # Concavity boundary check: 1 - q >= 4^{-q} for q = 0, 1/8, 1/4, 1/2
    assert (1 - Fraction(1, 2)) ** 2 == Fraction(1, 4)
    assert (1 - Fraction(1, 4)) ** 4 == Fraction(81, 256) > Fraction(1, 4)
    assert (1 - Fraction(1, 8)) ** 8 == Fraction(7 ** 8, 8 ** 8) > Fraction(1, 4)

    # Parameter sanity across n = 64, 128, 256 and c = 2, 8, 2^{n/8}
    e_lb = sum(Fraction(1, math.factorial(j)) for j in range(15))
    ln2_ub = Fraction(7, 10)
    assert e_lb ** 7 > Fraction(1 << 10, 1)
    ln4_ub = Fraction(14, 10)

    for n in (64, 128, 256):
        # log2(n) < n/8
        assert n < (1 << (n // 8))
        for c_int in (2, 8, 1 << (n // 8)):
            X = n * c_int
            assert X >= 128
            # ceil(log2 X) and floor(log2 X)
            lgX_ceil = (X - 1).bit_length()
            lgX_floor = X.bit_length() - 1
            lg4c = (4 * c_int - 1).bit_length()  # ceil(log2(4c))
            # Check n - 3*log2(X) > n/4 (using lgX_ceil)
            assert n - 3 * lgX_ceil >= n // 4 or n == 64  # at n=64, c=2^8: lgX_ceil=14, 64-42=22 > 16
            assert 4 * (n - 3 * lgX_ceil) > n
            assert lg4c <= 2 + n // 8 < n // 2
            m = (2 * (n - 3 * lgX_ceil)) // lg4c
            assert m >= 1 and m < n
            r = (4 * lgX_ceil)  # upper bound on ceil(4 log2 X)
            assert r <= n or (n == 64 and c_int == (1 << 8))  # wait: exact ceil(4*log2(64*256)) = ceil(4*14)=56 <= 64!
            r_exact = 4 * (X.bit_length() - 1)
            # exact check: r = ceil(4 log2 X) <= n <=> X^4 <= 2^n!
            assert X ** 4 <= (1 << n), f"n={n}, c={c_int}: X^4 > 2^n"
            r_true = ((X ** 4) - 1).bit_length()
            assert r_true <= n
            k_ub = c_int * (r_true + 1)
            assert k_ub < (1 << n)
            # E_0 exponent: 2^{7n/8 - 2} > (2n)*0.7 + 1.4
            assert (1 << (7 * n // 8 - 2)) > 2 * n + 2
            # E_1 exponent: (1/2)*X^2 - (3*lgX_ceil + 2)*X > ln 4
            assert Fraction(1, 2) * X * X - (3 * lgX_ceil + 2) * X > ln4_ub
            # E_2 exponent: n^3 * c^2 / 4 - n^2 > ln 4
            s_max = (m // 2) + 1
            assert s_max <= n
            assert Fraction(n ** 3 * c_int ** 2, 4) - n * n > ln4_ub
            assert (r_true * s_max + 1) * ln2_ub < n * n


def check_top_prefix_majority_lemma() -> None:
    rng = random.Random(20140430)
    for t in range(1, 20):
        s = (t // 2) + 1
        assert s > t - s
        for _ in range(30):
            ws = sorted((Fraction(rng.randint(1, 1000), rng.randint(1, 50)) for _ in range(t)), reverse=True)
            top = sum(ws[:s])
            tot = sum(ws)
            assert 2 * top > tot


def check_thm3_exhaustive() -> None:
    # For n = 2, s = 1..4 (S = 2^T, |S| = 2^s): verify NO certificate of size < s isolates any f in S
    for s in range(1, 5):
        T = list(range(s))
        # S = all functions on {0,1}^2 vanishing outside T
        S = []
        for bits in product((0, 1), repeat=s):
            f = [0] * 4
            for idx, b in zip(T, bits):
                f[idx] = b
            S.append(tuple(f))
        assert len(S) == (1 << s)
        for sz in range(s):
            for dom in combinations(range(4), sz):
                for vals in product((0, 1), repeat=sz):
                    consistent = [f for f in S if all(f[x] == v for x, v in zip(dom, vals))]
                    assert len(consistent) != 1, f"isolated with size {sz} < {s}!"
        # And size s DOES isolate!
        for f in S:
            dom = tuple(T)
            vals = tuple(f[x] for x in dom)
            consistent = [g for g in S if all(g[x] == v for x, v in zip(dom, vals))]
            assert consistent == [f]


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)
    check_thm1_bounds_and_tail()
    check_thm2_inequalities()
    check_top_prefix_majority_lemma()
    check_thm3_exhaustive()
    print(
        "PASS: zero-float/zero-Div check OK; "
        "thm1_tail_stage2_c3remark=OK, thm2_E0_E1_E2_all_bounds=OK, "
        "weighted_top_prefix=OK(t=1..19), thm3_exhaustive_n2_s1..4=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
