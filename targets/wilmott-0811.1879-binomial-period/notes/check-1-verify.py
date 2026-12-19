"""Independent from-scratch exact-arithmetic verifier for Wilmott (arXiv:0811.1879v1 §3):
Exact minimal period of a_j = sum_{i=0}^{floor(j/q)} C(j-(q-1)i, i) mod q is p^{m-1}(p^{2m}-1).

Written directly from main.tex and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int/list).
"""

from __future__ import annotations

import math
from typing import List, Tuple


def poly_mul_mod(a: List[int], b: List[int], q: int, mod: int) -> List[int]:
    """Multiply in (Z/mod Z)[X] / (X^q - X^{q-1} - 1)."""
    prod = [0] * (2 * q - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    prod[i + j] = (prod[i + j] + ai * bj) % mod
    for d in range(2 * q - 2, q - 1, -1):
        c = prod[d]
        if c:
            prod[d - 1] = (prod[d - 1] + c) % mod
            prod[d - q] = (prod[d - q] + c) % mod
            prod[d] = 0
    return prod[:q]


def poly_pow_mod(base: List[int], exp: int, q: int, mod: int) -> List[int]:
    res = [0] * q
    res[0] = 1 % mod
    cur = [x % mod for x in base]
    e = exp
    while e > 0:
        if e & 1:
            res = poly_mul_mod(res, cur, q, mod)
        cur = poly_mul_mod(cur, cur, q, mod)
        e >>= 1
    return res


def prime_factors(n: int) -> List[int]:
    fs = []
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            fs.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        fs.append(x)
    return fs


def a_seq(q: int, length: int) -> List[int]:
    out = []
    for j in range(length):
        s = 0
        for i in range(j // q + 1):
            s += math.comb(j - (q - 1) * i, i)
        out.append(s % q)
    return out


def main() -> None:
    print("Running check-1 independent verifier for Wilmott (arXiv:0811.1879v1 §3)...")
    cases: List[Tuple[int, int]] = [
        (2, 1), (2, 2), (2, 3), (2, 4), (2, 5),
        (3, 1), (3, 2), (3, 3),
        (5, 1), (5, 2),
        (7, 1), (7, 2),
        (11, 1), (13, 1), (17, 1), (19, 1), (23, 1), (29, 1), (31, 1),
    ]
    for p, m in cases:
        q = p ** m
        target = (p ** (m - 1)) * (q * q - 1)
        X = [0] * q
        X[1] = 1
        one = [0] * q
        one[0] = 1
        # Exact order of X in R_q^* == target
        assert poly_pow_mod(X, target, q, q) == one, (p, m)
        for r in prime_factors(target):
            assert poly_pow_mod(X, target // r, q, q) != one, (p, m, r)
        # Check mod p order == q^2 - 1
        assert poly_pow_mod(X, q * q - 1, q, p) == one
        for r in prime_factors(q * q - 1):
            assert poly_pow_mod(X, (q * q - 1) // r, q, p) != one
        # Check Lemma 4 mod p^2 identity for m >= 2
        if m >= 2:
            s = p ** (m - 1)
            t = poly_pow_mod(X, q - 1, q, p * p)
            lhs = poly_pow_mod(X, q * q - 1, q, p * p)
            rhs = [0] * q
            rhs[0] = 1
            g_mod_p = [0] * q
            for k in range(1, p):
                coeff = math.comb(p, k) // p
                tk = poly_pow_mod(t, k * s, q, p * p)
                for idx in range(q):
                    rhs[idx] = (rhs[idx] + p * coeff * tk[idx]) % (p * p)
                    g_mod_p[idx] = (g_mod_p[idx] + coeff * tk[idx]) % p
            assert lhs == rhs, (p, m, lhs, rhs)
            assert any(c != 0 for c in g_mod_p), (p, m)
            if p == 2 and m >= 3:
                # Check g + g^2 != 0 in R_2
                g2 = poly_mul_mod(g_mod_p, g_mod_p, q, 2)
                assert any(((g_mod_p[i] + g2[i]) % 2) != 0 for i in range(q)), (p, m)
        # Direct sequence recurrence & exact minimal period check for target <= 2000
        if target <= 2000:
            seq = a_seq(q, 2 * target + q)
            for j in range(q, len(seq)):
                assert seq[j] == (seq[j - 1] + seq[j - q]) % q
            for j in range(target + q):
                assert seq[j + target] == seq[j]
            for r in prime_factors(target):
                d = target // r
                assert any(seq[j + d] != seq[j] for j in range(target)), (p, m, d)
    print(f"  [OK] All {len(cases)} prime/prime-power cases verified (exact order, Lemma 4 mod p^2, g+g^2, direct periods!)")
    print("PASS")


if __name__ == "__main__":
    main()
