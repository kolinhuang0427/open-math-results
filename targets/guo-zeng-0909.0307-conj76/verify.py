"""Exact integer verification for disproof of Guo-Zeng (arXiv:0909.0307v2) Conjecture 7.6."""

import ast


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError(f"Disallowed op {type(node).__name__} at line {node.lineno}")
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Disallowed literal {type(node.value).__name__} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                raise AssertionError(f"Disallowed call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name != "ast":
                    raise AssertionError(f"Disallowed import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            raise AssertionError(f"Disallowed import-from {node.module} at line {node.lineno}")


def binom(m, k):
    if k < 0 or k > m:
        return 0
    if k > m - k:
        k = m - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= m - k + i
        den *= i
    assert num % den == 0
    return num // den


def ipow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def B(n, k):
    assert 1 <= k <= n
    num = k * binom(2 * n, n - k)
    assert num % n == 0
    return num // n


def S(n, r, s):
    return sum(ipow(B(n, k), r) * ipow(B(2 * n, k), s) for k in range(1, n + 1))


def M(n, r, s):
    m = min(2 * r, s)
    assert m >= 1
    return binom(4 * n, n) * ipow(2, m - 1)


def is_special(n):
    assert n >= 1
    x = n
    while x % 2 == 0:
        x //= 2
    t = 3 * x - 1
    if t <= 0:
        return False
    # check t == 2^(2b+1) for some b >= 0
    e = 0
    while t % 2 == 0:
        t //= 2
        e += 1
    return t == 1 and (e % 2 == 1)


def main():
    ast_self_audit(__file__)
    print("AST self-audit: PASS")

    # Suite 1: Catalan triangle identity, row sums, and Theorem 2 exact numbers
    for n in range(1, 31):
        row_sum = 0
        for k in range(1, n + 1):
            val = B(n, k)
            alt = binom(2 * n - 1, n - k) - binom(2 * n - 1, n - k - 1)
            assert val == alt, f"Identity mismatch at ({n},{k}): {val} vs {alt}"
            row_sum += val
        c2n = binom(2 * n, n)
        assert 2 * row_sum == c2n

    b7_exp = [429, 572, 429, 208, 65, 12, 1]
    b14_exp = [2674440, 4345965, 4601610, 3749460, 2466750, 1332045, 592020]
    assert [B(7, k) for k in range(1, 8)] == b7_exp
    assert [B(14, k) for k in range(1, 8)] == b14_exp
    assert binom(28, 7) == 1184040
    assert 1184040 == 8 * 148005
    assert 2674440 == 8 * 334305
    assert 572 == 4 * 143 and 208 == 4 * 52 and 12 == 4 * 3
    assert 429 % 4 == 1 and 65 % 4 == 1
    assert 4601610 % 2 == 0 and 2466750 % 2 == 0
    assert 4601610 + 2466750 == 7068360
    assert 7068360 == 8 * 883545
    assert 592020 == 8 * 74002 + 4
    print("Suite 1 (Catalan triangle identity n<=30 and Theorem 2 constants): PASS")

    # Suite 2: Explicit counterexamples and infinite families
    # Branch 1 (if): (1,1,4) and non-n=1 witnesses
    assert is_special(1) and is_special(3) and is_special(6)
    assert S(1, 1, 4) == 16 and M(1, 1, 4) == 8 and S(1, 1, 4) % 8 == 0
    assert S(3, 1, 2) == 208120 and M(3, 1, 2) == 440 and 208120 == 473 * 440
    s612 = S(6, 1, 2)
    assert s612 == 37951665057768 and M(6, 1, 2) == 269192
    assert s612 == 140983629 * 269192
    for n, r, s in [(2, 1, 4), (4, 1, 4), (8, 1, 4), (11, 1, 2), (12, 1, 2)]:
        assert is_special(n)
        assert (r - s) % 2 != 0
        mod = M(n, r, s)
        want = mod // 2
        assert S(n, r, s) % mod != want

    # Branch 2 (otherwise): (7,2,1), (14,2,1), (15,2,1)
    for n in (7, 14, 15):
        assert not is_special(n)
    s721 = S(7, 2, 1)
    assert s721 == 2933852793300 and M(7, 2, 1) == 1184040
    assert s721 == 2477832 * 1184040 + 592020
    assert 2 * 592020 == 1184040
    for n in (14, 15):
        mod = M(n, 2, 1)
        assert S(n, 2, 1) % mod == mod // 2 and mod // 2 != 0

    # Family 1: n=1, odd 1<=r<=11, even 2r < s <= 2r+10
    fam1 = 0
    for r in range(1, 12, 2):
        for s in range(2 * r + 2, 2 * r + 11, 2):
            mod = M(1, r, s)
            want = ipow(2, 2 * r)
            assert mod == ipow(2, 2 * r + 1)
            val = S(1, r, s)
            assert val == ipow(2, s)
            assert val % mod == 0 and want % mod != 0
            fam1 += 1

    # Family 2: n=7, even 2<=r<=24, s=1
    fam2 = 0
    for r in range(2, 25, 2):
        val = S(7, r, 1)
        mod = M(7, r, 1)
        assert mod == 1184040
        assert val % 8 == 4
        assert val % mod != 0
        fam2 += 1
    assert fam1 == 30 and fam2 == 12
    print(f"Suite 2 (explicit CEs + fam1={fam1} + fam2={fam2}): PASS")

    # Suite 3: Special-set enumeration and bounded scan
    sp_enum = set()
    for a in range(0, 6):
        for b in range(0, 4):
            num = ipow(2, a) * (ipow(2, 2 * b + 1) + 1)
            assert num % 3 == 0
            v = num // 3
            if v <= 20:
                sp_enum.add(v)
    sp_fn = {n for n in range(1, 21) if is_special(n)}
    assert sp_enum == sp_fn == {1, 2, 3, 4, 6, 8, 11, 12, 16}

    ce_count = 0
    for n in range(1, 13):
        sp = is_special(n)
        for r in range(1, 6):
            for s in range(1, 7):
                if (r - s) % 2 == 0:
                    continue
                mod = M(n, r, s)
                want = (mod // 2) if sp else 0
                if S(n, r, s) % mod != want:
                    ce_count += 1
    assert ce_count == 30
    print(f"Suite 3 (special set n<=20 + scan 1<=n<=12, 1<=r<=5, 1<=s<=6, ce_count={ce_count}): PASS")
    print("ALL 3 SUITES PASSED")


if __name__ == "__main__":
    main()
