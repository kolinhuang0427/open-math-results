"""Exact zero-float verification for targets/guo-zeng-0909.0307-conj77/.

Verifies the refutation of Conjecture 7.7 of arXiv:0909.0307v2 / JNT 130(1):172-186 (2010):
- Suite 1: Catalan triangle sanity checks against Guo-Zeng L617-622 and exact table of B(6,k), B(7,k), C(12,6).
- Suite 2: Exact integer witness (n,r,s)=(6,3,4) (all 6 summands, total, quotient, 0 != 3696 mod 7392)
  plus (12,3,4) and (14,3,4).
- Suite 3: 2-adic proof ingredients and direct checks for odd r in {3,5,7,9,11,13} and even s in {r+1,r+3,r+5}.
"""

import ast
import math


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(f"forbidden op {type(node).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                bad.append(f"forbidden constant {type(node.value).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                bad.append(f"forbidden call {node.func.id} at line {node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "math"):
                    bad.append(f"unexpected import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            bad.append(f"unexpected from-import {node.module} at line {node.lineno}")
    assert not bad, f"AST self-audit failed: {bad}"


def ipow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def B(n, k):
    assert 1 <= k <= n
    num = k * math.comb(2 * n, n - k)
    assert num % n == 0
    val = num // n
    # Cross-check against difference formula C(2n-1, n-k) - C(2n-1, n-k-1)
    c_prev = 0 if k == n else math.comb(2 * n - 1, n - k - 1)
    assert val == math.comb(2 * n - 1, n - k) - c_prev
    return val


def v2(x):
    assert x > 0
    return (x & -x).bit_length() - 1


def S(n, r, s):
    return sum(ipow(B(n, k), r) * ipow(B(n + 1, k), s) for k in range(1, n + 1))


def suite1_sanity_and_table():
    # Guo-Zeng L617-622 published numerical examples
    assert sum(ipow(B(7, k), 3) for k in range(1, 8)) == 354331692
    assert sum(ipow(B(12, k), 3) for k in range(1, 13)) == 96906387191038334
    # Exact values in PROOF.md Section 2 table
    b6 = [B(6, k) for k in range(1, 7)]
    b7 = [B(7, k) for k in range(1, 7)]
    assert b6 == [132, 165, 110, 44, 10, 1]
    assert b7 == [429, 572, 429, 208, 65, 12]
    assert [v2(x) for x in b6] == [2, 0, 1, 2, 1, 0]
    assert [v2(x) for x in b7] == [0, 2, 0, 4, 0, 2]
    assert [x // ipow(2, v2(x)) for x in b6] == [33, 165, 55, 11, 5, 1]
    assert [x // ipow(2, v2(x)) for x in b7] == [429, 143, 429, 13, 65, 3]
    assert math.comb(12, 6) == 924 and 924 == 4 * 231 and 231 % 2 == 1
    print("Suite 1 PASS: Guo-Zeng L617-622 examples and Section 2 table verified exactly")


def suite2_witnesses():
    expected_terms = [
        77902422391430208,
        480879150564384000,
        45082420365411000,
        159445170520064,
        17850625000,
        20736,
    ]
    terms = [ipow(B(6, k), 3) * ipow(B(7, k), 4) for k in range(1, 7)]
    assert terms == expected_terms
    total = sum(terms)
    assert total == 604023456342391008
    c12_6 = math.comb(12, 6)
    mod = c12_6 * 8
    half = c12_6 * 4
    assert mod == 7392 and half == 3696
    assert total == 81713129916449 * 7392
    assert total % mod == 0 and total % mod != half
    # Verify n=6 satisfies 2^3 - 2^1 with a=3 > b=1 >= 1
    assert 6 == ipow(2, 3) - ipow(2, 1)
    # Additional witnesses mentioned in Section 4: (12, 3, 4) and (14, 3, 4)
    for n, a, b in ((12, 4, 2), (14, 4, 1)):
        assert n == ipow(2, a) - ipow(2, b) and a > b >= 1
        cn = math.comb(2 * n, n)
        mn = cn * ipow(2, 3)
        hn = cn * ipow(2, 2)
        sn = S(n, 3, 4)
        assert sn % mn == 0 and sn % mn != hn
    print("Suite 2 PASS: (6,3,4) exact terms/total/quotient verified (0 != 3696 mod 7392), plus (12,3,4) & (14,3,4)")


def suite3_infinite_family():
    # Verify mod-4 base congruences cited in Section 3 proof
    assert 55 % 4 == 3 and 429 % 4 == 1 and 5 % 4 == 1 and 65 % 4 == 1
    checked = 0
    for r in (3, 5, 7, 9, 11, 13):
        for s in (r + 1, r + 3, r + 5):
            assert r % 2 == 1 and s % 2 == 0 and r < s
            sn = S(6, r, s)
            assert sn % ipow(2, r + 2) == 0
            c12_6 = math.comb(12, 6)
            mod = c12_6 * ipow(2, r)
            want = c12_6 * ipow(2, r - 1)
            assert sn % mod != want
            assert (sn % mod) % ipow(2, r + 2) == 0
            assert want % ipow(2, r + 2) == ipow(2, r + 1)
            checked += 1
    print(f"Suite 3 PASS: {checked} triples in infinite family (6, odd r>=3, even s>r) satisfy 2^(r+2) | S and fail Conj 7.7")


if __name__ == "__main__":
    ast_self_audit(__file__)
    suite1_sanity_and_table()
    suite2_witnesses()
    suite3_infinite_family()
    print("ALL 3 SUITES PASSED")
