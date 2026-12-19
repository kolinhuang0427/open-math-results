"""Independent zero-float verifier for Gajardo-Moreira (JAC 2010 / arXiv:1012.1332v1)
Q3 & Q4 disproof in targets/gajardo-moreira-1012.1332-time-symmetric-ca/PROOF.md.

Written strictly from arXiv:1012.1332v1 and PROOF.md without reading the author's
verify.py or scratch notes. Pure integer/tuple arithmetic (zero floats, zero '/').
"""

from __future__ import annotations

import ast
import math
import random
import sys
from typing import Tuple

Cfg = Tuple[Tuple[int, int, int], ...]


def shift(c: Cfg, k: int) -> Cfg:
    p = len(c)
    return tuple(c[(i + k) % p] for i in range(p))


def H1(c: Cfg) -> Cfg:
    return tuple((y, x, z) for (x, y, z) in c)


def G1(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i - 1) % p][1], c[(i + 1) % p][0], c[i][2]) for i in range(p))


def H2(c: Cfg) -> Cfg:
    return tuple((z, y, x) for (x, y, z) in c)


def G2(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i - 1) % p][2], c[i][1], c[(i + 1) % p][0]) for i in range(p))


def P1(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i - 1) % p][0], c[(i + 1) % p][1], c[i][2]) for i in range(p))


def P1_inv(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i + 1) % p][0], c[(i - 1) % p][1], c[i][2]) for i in range(p))


def P2(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i - 1) % p][0], c[i][1], c[(i + 1) % p][2]) for i in range(p))


def P2_inv(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i + 1) % p][0], c[i][1], c[(i - 1) % p][2]) for i in range(p))


def F(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i - 2) % p][0], c[(i + 1) % p][1], c[(i + 1) % p][2]) for i in range(p))


def F_inv(c: Cfg) -> Cfg:
    p = len(c)
    return tuple((c[(i + 2) % p][0], c[(i - 1) % p][1], c[(i - 1) % p][2]) for i in range(p))


def R(c: Cfg) -> Cfg:
    p = len(c)
    return tuple(c[(-i) % p] for i in range(p))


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
    rng = random.Random(10121332)

    # 1. Identities on random configs for p = 1..16
    for p in range(1, 17):
        for _ in range(25):
            c = tuple((rng.randrange(2), rng.randrange(2), rng.randrange(2)) for _ in range(p))
            assert H1(H1(c)) == c and G1(G1(c)) == c
            assert H2(H2(c)) == c and G2(G2(c)) == c
            assert G1(H1(c)) == P1(c) and H1(P1(H1(c))) == P1_inv(c) and P1(P1_inv(c)) == c
            assert G2(H2(c)) == P2(c) and H2(P2(H2(c))) == P2_inv(c) and P2(P2_inv(c)) == c
            assert P1(P2(c)) == F(c) and F(F_inv(c)) == c and F_inv(F(c)) == c
            assert R(R(c)) == c and R(F(R(c))) == F_inv(c)
            assert R(shift(c, 1)) == shift(R(c), -1)
            for fn in (H1, G1, H2, G2, P1, P2, F):
                assert fn(shift(c, 1)) == shift(fn(c), 1)
            # Check explicit formulas for sigma^2 F and sigma^{-2} F
            s2F = shift(F(c), 2)
            assert s2F == tuple((c[i][0], c[(i + 3) % p][1], c[(i + 3) % p][2]) for i in range(p))
            sm2F = shift(F(c), -2)
            assert sm2F == tuple((c[(i - 4) % p][0], c[(i - 1) % p][1], c[(i - 1) % p][2]) for i in range(p))

    # 2. Exhaustive Fix counts over ALL 8^p configs for p = 1..6 (up to 262,144)
    fix_table = {}
    for p in range(1, 7):
        tot = 1 << (3 * p)
        c_pos = 0
        c_neg = 0
        for code in range(tot):
            c = tuple(((code >> (3 * i)) & 1, (code >> (3 * i + 1)) & 1, (code >> (3 * i + 2)) & 1) for i in range(p))
            if shift(F(c), 2) == c:
                c_pos += 1
            if shift(F(c), -2) == c:
                c_neg += 1
        exp_pos = (1 << p) * (1 << (2 * math.gcd(3, p)))
        exp_neg = (1 << math.gcd(4, p)) * 4
        assert c_pos == exp_pos, f"p={p}: {c_pos} != {exp_pos}"
        assert c_neg == exp_neg, f"p={p}: {c_neg} != {exp_neg}"
        if p % 3 == 0:
            assert c_pos == (1 << (p + 6)) > 64 >= c_neg
        fix_table[p] = (c_pos, c_neg)

    # 3. Formula check for m = 1..15 (p = 3m)
    for m in range(1, 16):
        p = 3 * m
        assert (1 << (p + 6)) >= 512 > 64 >= (1 << math.gcd(4, p)) * 4

    print(f"PASS: zero-float/zero-Div check OK; identities_p1..16=OK, exhaustive_fix_p1..6={fix_table}, periodic_m1..15=OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
