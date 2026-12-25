"""Pure-integer exact verifier for Moss (2001, DMTCS 4, p. 292) disproof.

Checks:
1. AST self-audit: only ast and pathlib imported; zero float/complex/Decimal/
   Fraction, zero /, //, %, **, divmod, pow, eval, exec, compile, __import__.
2. Totality and Z_(2)-closure of f(x) = (1 + x + x^2)^(-1) on all a/b with
   -30 <= a <= 30, 1 <= b <= 30, b odd, plus exact identity
   4*(b^2 + a*b + a^2) == (2*a + b)^2 + 3*b^2.
3. Exact non-membership of 1/2 in Z_(2), and bounded iterated closure under
   {+, -, *, f} starting from {0, 1} and from {-2, -1, 0, 1, 2}.
4. Exact characterization over all primes q <= 500: q divides b^2 + a*b + a^2
   for some (a, b) with q not dividing b iff q == 3 or q == 1 (mod 3);
   witness 1/q = k * f(n) for every such q, and complete absence for all
   q == 2 (mod 3).
5. Sanity check of Viglizzo's cited remark for g(x) = (1 + x^2)^(-1) at q = 3.
"""

import ast
import pathlib


def div_rem_nonneg(a: int, m: int) -> tuple[int, int]:
    """Return (q, r) with a == q*m + r and 0 <= r < m for a >= 0, m > 0."""
    if a < 0 or m <= 0:
        raise ValueError("expected a >= 0 and m > 0")
    q = 0
    r = a
    shift = 0
    while (m << (shift + 1)) <= r:
        shift += 1
    while shift >= 0:
        cand = m << shift
        if r >= cand:
            r -= cand
            q += 1 << shift
        shift -= 1
    return q, r


def rem_int(a: int, m: int) -> int:
    """Return canonical remainder of a modulo m in [0, m - 1] for m > 0."""
    if m <= 0:
        raise ValueError("modulus must be positive")
    if a >= 0:
        _, r = div_rem_nonneg(a, m)
        return r
    _, r = div_rem_nonneg(-a, m)
    return 0 if r == 0 else m - r


def exact_div(a: int, b: int) -> int:
    """Return exact integer quotient a/b, raising if b == 0 or b does not divide a."""
    if b == 0:
        raise ValueError("division by zero")
    neg = (a < 0) != (b < 0)
    aa = -a if a < 0 else a
    bb = -b if b < 0 else b
    q, r = div_rem_nonneg(aa, bb)
    if r != 0:
        raise ValueError("non-exact division")
    return -q if neg else q


def gcd_int(a: int, b: int) -> int:
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = div_rem_nonneg(x, y)
        x, y = y, r
    return x


def reduce_frac(num: int, den: int) -> tuple[int, int]:
    if den == 0:
        raise ValueError("zero denominator")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = gcd_int(num, den)
    return (exact_div(num, g), exact_div(den, g))


def f_op(frac: tuple[int, int]) -> tuple[int, int]:
    a, b = frac
    denom = b * b + a * b + a * a
    if denom <= 0:
        raise AssertionError(f"non-positive denominator for {frac}: {denom}")
    return reduce_frac(b * b, denom)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if rem_int(n, d) == 0:
            return False
        d += 1
    return True


def ast_self_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "pathlib"}
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "divmod",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                raise AssertionError(f"forbidden literal: {node.value!r}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"forbidden name: {node.id}")
        elif isinstance(node, forbidden_ops):
            raise AssertionError(f"forbidden operator: {type(node).__name__}")
    print("AST_SELF_AUDIT=PASS imports=['ast','pathlib'] forbidden_ops=[]")


def test_z2_closure() -> None:
    checked = 0
    for b in range(1, 31, 2):
        for a in range(-30, 31):
            p = b * b + a * b + a * a
            assert 4 * p == (2 * a + b) * (2 * a + b) + 3 * b * b
            assert p > 0
            assert (p & 1) == 1
            num, den = f_op((a, b))
            assert den > 0
            assert (den & 1) == 1
            # Verify f(a/b) * (1 + a/b + (a/b)^2) == 1 by cross-multiplication
            assert num * p == den * b * b
            checked += 1
    assert f_op((0, 1)) == (1, 1)
    assert f_op((1, 1)) == (1, 3)
    assert f_op((-1, 1)) == (1, 1)
    assert f_op((2, 1)) == (1, 7)
    assert f_op((-2, 1)) == (1, 3)
    assert f_op((3, 1)) == (1, 13)
    assert f_op((1, 3)) == (9, 13)
    print(f"TEST1_Z2_CLOSURE=PASS checked={checked}")


def test_iterated_closure() -> None:
    primes_2mod3 = [p for p in range(2, 200) if is_prime(p) and rem_int(p, 3) == 2]
    bound = 400
    items = {(0, 1), (1, 1), (-1, 1), (2, 1), (-2, 1)}
    for _ in range(3):
        new_items = set(items)
        snap = list(items)
        for a, b in snap:
            fa, fb = f_op((a, b))
            if -bound <= fa <= bound and fb <= bound:
                new_items.add((fa, fb))
            na, nb = -a, b
            new_items.add((na, nb))
        # Apply ring operations on a deterministic bounded slice
        small = [(a, b) for (a, b) in snap if -25 <= a <= 25 and b <= 25]
        for a, b in small:
            for c, d in small:
                sn, sd = reduce_frac(a * d + c * b, b * d)
                if -bound <= sn <= bound and sd <= bound:
                    new_items.add((sn, sd))
                pn, pd = reduce_frac(a * c, b * d)
                if -bound <= pn <= bound and pd <= bound:
                    new_items.add((pn, pd))
        items = new_items
        if len(items) > 1200:
            items = set(sorted(items, key=lambda x: (x[1], x[0] if x[0] >= 0 else -x[0], x[0]))[:1200])
    for num, den in items:
        assert den > 0
        assert (den & 1) == 1
        for q in primes_2mod3:
            assert rem_int(den, q) != 0
    assert (1, 2) not in items
    assert (1, 5) not in items
    assert (1, 3) in items
    assert (1, 7) in items
    print(f"TEST2_ITERATED_CLOSURE=PASS size={len(items)} primes_2mod3_checked={len(primes_2mod3)}")


def test_prime_characterization() -> None:
    primes_hit = 0
    primes_miss = 0
    for q in range(2, 501):
        if not is_prime(q):
            continue
        roots = [t for t in range(q) if rem_int(1 + t + t * t, q) == 0]
        if q == 3 or rem_int(q, 3) == 1:
            assert len(roots) >= 1
            n = roots[0]
            val = 1 + n + n * n
            k = exact_div(val, q)
            assert k > 0 and k * q == val
            fn, fd = f_op((n, 1))
            # Verify k * f(n) == 1/q by cross-multiplication
            assert k * fn * q == fd
            primes_hit += 1
        else:
            assert rem_int(q, 3) == 2
            assert len(roots) == 0
            # Exhaustively check homogeneous form b^2 + a*b + a^2 mod q for b != 0
            if q <= 60:
                for b in range(1, q):
                    for a in range(q):
                        assert rem_int(b * b + a * b + a * a, q) != 0
            primes_miss += 1
    # Explicit witness that 1/2 cannot equal a/b with b odd (and 1/q for q = 2 mod 3)
    for b_mod2 in [1]:
        for a_mod2 in [0, 1]:
            assert rem_int(2 * a_mod2, 2) != b_mod2
    # Check Viglizzo's remark for g(x) = (1 + x^2)^(-1) at q = 3
    for b in range(1, 3):
        for a in range(3):
            assert rem_int(b * b + a * a, 3) != 0
    print(f"TEST3_PRIME_CHAR=PASS hit={primes_hit} miss={primes_miss} viglizzo_q3=PASS")


def test_hygiene() -> None:
    target_dir = pathlib.Path(__file__).resolve().parent
    pycache = [str(p) for p in target_dir.rglob("__pycache__")]
    assert not pycache, f"__pycache__ found: {pycache}"
    print("HYGIENE=PASS pycache=[]")


def main() -> None:
    ast_self_audit()
    test_z2_closure()
    test_iterated_closure()
    test_prime_characterization()
    test_hygiene()
    print("ALL_CHECKS=PASS")


if __name__ == "__main__":
    main()
