#!/usr/bin/env python3
"""
Exact zero-float verifier for Wilmott (2008, arXiv:0811.1879v1) Conjecture:
For every prime p and integer m >= 1 (q = p^m), the minimal period of
    a_j = sum_{i=0}^{floor(j/q)} C(j - (q - 1)*i, i)  (mod q)
is EXACTLY p^{m-1} * (p^{2m} - 1).

Uses int exclusively (zero floats).
"""

import ast
import math


def prime_factors(n):
    fs = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            fs.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        fs.append(n)
    return fs


def poly_mul(a, b, mod_n, q):
    """Multiply polynomials in (Z/mod_n Z)[X]/(X^q - X^{q-1} - 1)."""
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % mod_n
    for deg in range(len(res) - 1, q - 1, -1):
        c = res[deg]
        if c:
            res[deg - 1] = (res[deg - 1] + c) % mod_n
            res[deg - q] = (res[deg - q] + c) % mod_n
            res[deg] = 0
    return tuple(res[:q])


def poly_pow(base, exp, mod_n, q):
    res = (1,) + (0,) * (q - 1)
    b = base
    while exp > 0:
        if exp & 1:
            res = poly_mul(res, b, mod_n, q)
        b = poly_mul(b, b, mod_n, q)
        exp >>= 1
    return res


def verify_case(p, m, check_direct=False):
    q = p ** m
    conj = (p ** (m - 1)) * (q * q - 1)
    X = (0, 1) + (0,) * (q - 2)
    one = (1,) + (0,) * (q - 1)

    # 1. Verify exact recurrence and initial values for a_j = sum C(j-(q-1)i, i)
    a_vals = [sum(math.comb(j - (q - 1) * i, i) for i in range(j // q + 1)) % q for j in range(3 * q + 5)]
    assert all(a_vals[j] == 1 for j in range(q))
    for j in range(2 * q + 5):
        assert a_vals[j + q] == (a_vals[j + q - 1] + a_vals[j]) % q

    # 2. Verify c_j = a_{j+1} - a_j is the impulse response (0,...,0,1)
    c_vals = [(a_vals[j + 1] - a_vals[j]) % q for j in range(2 * q)]
    assert c_vals[:q - 1] == [0] * (q - 1) and c_vals[q - 1] == 1
    assert all(c_vals[j] == poly_pow(X, j, q, q)[q - 1] for j in range(2 * q))

    # 3. Verify Lemma 2: X^{q^2 - 1} == 1 in F_p[X]/(f)
    assert poly_pow(X, q * q - 1, p, q) == one

    # 4. Verify Lemma 3: exact order of X in R_p^x is q^2 - 1
    for r in prime_factors(q * q - 1):
        assert poly_pow(X, (q * q - 1) // r, p, q) != one, f"Failed Lemma 3 at ({p},{m}), r={r}"

    # 5. Verify Lemma 4 (for m >= 2): exact closed-form congruence mod p^2 + non-vanishing!
    if m >= 2:
        s = p ** (m - 1)
        t = poly_pow(X, q - 1, p * p, q)
        # Check t(X - 1) == 1 mod (p^2, f)
        Xm1 = tuple([(-1) % (p * p), 1] + [0] * (q - 2))
        assert poly_mul(t, Xm1, p * p, q) == one
        # Check X^{q^2 - 1} == 1 + p * sum_{k=1}^{p-1} (C(p,k)/p) t^{k*s} mod (p^2, f)
        lhs = poly_pow(X, q * q - 1, p * p, q)
        rhs = [0] * q
        rhs[0] = 1
        g = [0] * q
        for k in range(1, p):
            coeff = (math.comb(p, k) // p) % p
            tk = poly_pow(t, k * s, p, q)
            for idx in range(q):
                g[idx] = (g[idx] + coeff * tk[idx]) % p
                rhs[idx] = (rhs[idx] + p * coeff * tk[idx]) % (p * p)
        assert lhs == tuple(rhs), f"Lemma 4 identity mismatch at ({p},{m})"
        assert any(v != 0 for v in g), f"g == 0 mod p at ({p},{m})"
        if p == 2 and m >= 3:
            g_t = tuple(g)
            g2 = poly_mul(g_t, g_t, 2, q)
            assert any((g_t[idx] + g2[idx]) % 2 != 0 for idx in range(q))
        # Check exact inductive lift: X^{p^{m-2}(q^2-1)} != 1 in R_q
        assert poly_pow(X, (p ** (m - 2)) * (q * q - 1), q, q) != one

    # 6. Verify upper bound X^conj == 1 in R_q and exact order == conj
    assert poly_pow(X, conj, q, q) == one
    for r in prime_factors(conj):
        assert poly_pow(X, conj // r, q, q) != one, f"Strict divisor {conj // r} at ({p},{m})"

    # 7. Direct sequence period check for small conj
    if check_direct:
        init = tuple([1] * q)
        cur = init
        per = None
        for step in range(1, conj + 2):
            nxt = (cur[-1] + cur[0]) % q
            cur = cur[1:] + (nxt,)
            if cur == init:
                per = step
                break
        assert per == conj, f"Direct period {per} != {conj} at ({p},{m})"


def main():
    with open(__file__) as fh:
        tree = ast.parse(fh.read())
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))]
    assert not floats, f"Floats found: {floats}"

    cases = [
        (2, 1, True), (2, 2, True), (2, 3, True), (2, 4, True), (2, 5, False),
        (3, 1, True), (3, 2, True), (3, 3, False),
        (5, 1, True), (5, 2, True),
        (7, 1, True), (7, 2, False),
        (11, 1, True), (13, 1, True), (17, 1, False), (19, 1, False),
        (23, 1, False), (29, 1, False), (31, 1, False), (37, 1, False),
        (41, 1, False), (43, 1, False), (47, 1, False),
        (53, 1, False), (59, 1, False), (61, 1, False),
    ]
    for p, m, direct in cases:
        verify_case(p, m, direct)

    print(f"PASS: All {len(cases)} prime & prime-power cases (incl. q=2^5=32, 3^3=27, 5^2=25, 7^2=49, p<=61):")
    print("  - Exact binomial recurrence and impulse response c_j = a_{j+1} - a_j verified")
    print("  - Lemmas 2 & 3 (X^{q^2-1}==1 and exact order q^2-1 in R_p^x) verified")
    print("  - Lemma 4 closed-form mod p^2 identity, g != 0, g+g^2 != 0 (p=2,m>=3), and lift verified")
    print("  - Exact order p^{m-1}(p^{2m}-1) in R_q^x & direct sequence periods verified")
    print("ALL CHECKS PASSED (ZERO FLOATS)!")


if __name__ == "__main__":
    main()
