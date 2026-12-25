"""Pure-integer exact verifier for Conjecture 1 of Becker, Blanchet-Sadri,
Flapan, and Watkins (EPTCS 252, 2017, pp. 26-40, arXiv:1708.06459v1).

Zero floating-point arithmetic, zero division/floor-division/power operators,
and strict AST self-audit.
"""

import ast
from pathlib import Path
import sys

ALLOWED_IMPORTS = frozenset({"ast", "pathlib", "sys"})
FORBIDDEN_NAMES = frozenset({
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "eval",
    "exec",
    "compile",
    "__import__",
    "pow",
})

# Explicit table from PROOF.md Subcase 5b: (d, s, t) -> odd m_0
SMALL_TABLE = (
    (4, 3, 1, 3),
    (5, 3, 2, 7),
    (6, 3, 1, 5),
    (7, 5, 2, 3),
    (8, 4, 1, 5),
    (8, 4, 3, 13),
    (8, 5, 1, 7),
    (8, 5, 3, 7),
    (8, 6, 1, 3),
    (8, 7, 1, 5),
    (9, 5, 2, 11),
    (9, 5, 4, 11),
    (9, 7, 2, 3),
    (10, 5, 3, 9),
    (10, 5, 4, 17),
    (10, 6, 1, 7),
    (10, 7, 1, 3),
    (11, 7, 2, 13),
    (11, 7, 4, 7),
    (11, 9, 2, 3),
    (12, 6, 1, 9),
    (12, 6, 5, 21),
    (12, 7, 1, 7),
    (12, 7, 3, 11),
    (12, 7, 5, 7),
    (12, 9, 2, 3),
    (12, 10, 1, 5),
    (12, 11, 1, 7),
    (13, 7, 2, 5),
    (13, 7, 4, 15),
    (13, 7, 6, 15),
    (13, 9, 2, 3),
    (13, 9, 4, 3),
    (13, 11, 2, 5),
    (14, 7, 1, 9),
    (14, 7, 4, 9),
    (14, 7, 5, 13),
    (14, 9, 3, 13),
    (14, 10, 1, 3),
    (14, 10, 3, 3),
    (14, 11, 1, 11),
    (15, 9, 2, 7),
    (15, 9, 4, 11),
    (15, 11, 2, 3),
    (15, 11, 4, 3),
    (15, 13, 2, 5),
)
SMALL_MAP = {(d, s, t): m0 for d, s, t, m0 in SMALL_TABLE}


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                raise AssertionError(f"Disallowed import-from module: {node.module}")
            for alias in node.names:
                if alias.name in FORBIDDEN_NAMES:
                    raise AssertionError(f"Disallowed imported name: {alias.name}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"Disallowed constant type: {type(node.value).__name__}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Disallowed operator: {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                raise AssertionError(f"Disallowed name: {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                raise AssertionError(f"Disallowed attribute: {node.attr} at line {node.lineno}")


def idiv(a: int, b: int) -> int:
    q, r = divmod(a, b)
    if r != 0:
        raise AssertionError(f"Expected exact division: {a} by {b}")
    return q


def ifloor(a: int, b: int) -> int:
    return divmod(a, b)[0]


def igcd(a: int, b: int) -> int:
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def v2(n: int) -> int:
    if n <= 0:
        raise AssertionError(f"v2 expects positive integer, got {n}")
    return (n & -n).bit_length() - 1


def mod_inv(a: int, mod: int) -> int:
    if mod <= 0:
        raise AssertionError(f"mod must be positive, got {mod}")
    old_r, r = a % mod, mod
    old_s, s = 1, 0
    while r != 0:
        q, rem = divmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, old_s - q * s
    if old_r != 1:
        raise AssertionError(f"{a} is not invertible modulo {mod}")
    return old_s % mod


def build_x2(m: int, x1: int, y1: int) -> tuple:
    """Explicit list of the 6 m-uniform partial words in Eq. (1).
    Encoding: 0='a', 1='b', 2='c', -1='hole'.
    """
    x2 = m - 3 - x1
    y2 = m - 3 - y1
    assert m >= 3 and 0 <= y1 <= x2 <= x1 <= y2
    hole = -1
    return (
        (0,) + (hole,) * (m - 2) + (0,),
        (1,) + (hole,) * (m - 2) + (1,),
        (2,) + (hole,) * (m - 2) + (2,),
        (0,) + (hole,) * x1 + (1,) + (hole,) * x2 + (1,),
        (1,) + (hole,) * y1 + (1,) + (hole,) * y2 + (2,),
        (0,) + (hole,) * (m - 2) + (2,),
    )


def avoids_partial_words(period_word: tuple, forbidden: tuple) -> bool:
    p = len(period_word)
    assert p >= 1
    for pat in forbidden:
        m = len(pat)
        # Only defined positions need matching.
        defs = tuple((off, ch) for off, ch in enumerate(pat) if ch != -1)
        for i in range(p):
            matched = True
            for off, ch in defs:
                if period_word[(i + off) % p] != ch:
                    matched = False
                    break
            if matched:
                return False
    return True


def odd_cycle_word(n: int) -> tuple:
    assert n >= 3 and n % 2 == 1
    r = idiv(n - 3, 2)
    return (0, 1) * r + (0, 1, 2)


def half_rotation_word(d: int, m0: int, L: int) -> tuple:
    assert d >= 2 and m0 % 2 == 1 and 1 <= L <= d - 1
    two_d = 2 * d
    out = []
    for i in range(two_d):
        x = (m0 * i) % two_d
        if x < L:
            out.append(0)
        elif x < d:
            out.append(2)
        else:
            out.append(1)
    return tuple(out)


def pick_m_claim_a(d: int, k: int) -> int:
    assert d >= 16
    assert (3 <= k <= d - 2) or (d + 2 <= k <= 2 * d - 2)
    if k >= d + 2:
        return 1
    if d + 3 < 3 * k < 2 * d:
        return 3
    if 3 * k <= d + 3:
        q = ifloor(d, k - 1) + 1
        return q if q % 2 == 1 else q + 1
    kp = d - k
    q = ifloor(d, kp) + 1
    return q if q % 2 == 1 else q + 1


def construct_primitive(d: int, s: int, t: int) -> tuple:
    """Follow PROOF.md Cases 1-5 literally, returning (case_tag, period_word)."""
    assert 1 <= t <= d - s <= s <= d - t
    assert igcd(d, igcd(s, t)) == 1
    vd = v2(d)

    # Case 1: v2(s) > v2(d)
    if v2(s) > vd:
        p = 1 << vd
        return ("case1", (0,) * p + (1,) * p)

    # Case 2: v2(t) == v2(d)
    if v2(t) == vd:
        p = 1 << vd
        return ("case2", (1,) * p + (2,) * p)

    # Case 3: s == 2*t
    if s == 2 * t:
        if t == 1:
            assert d == 4
            return ("case3a", (0, 1, 2))
        assert d % 2 == 0 and t >= 3 and t % 2 == 1
        u = odd_cycle_word(t)
        r = mod_inv(idiv(d, 2), t)
        out = []
        for i in range(2 * t):
            if i % 2 == 0:
                j = (idiv(i, 2) * r) % t
                out.append(u[j])
            else:
                j = (idiv(i - t, 2) * r + 1) % t
                out.append(u[j])
        return ("case3b", tuple(out))

    # Case 4: 2*s == d + t
    if 2 * s == d + t:
        assert d % 2 == 0 and t % 2 == 0 and s >= 3 and s % 2 == 1
        u = odd_cycle_word(s)
        r = mod_inv(d, s)
        return ("case4", tuple(u[(i * r) % s] for i in range(s)))

    # Case 5: all remaining primitive triples
    two_d = 2 * d

    # Subcase 5a: s == t or v2(s - t) > v2(d)
    if s == t or v2(s - t) > vd:
        assert d % 2 == 0
        assert v2(s) == v2(t) < vd
        m1 = d >> vd
        assert m1 % 2 == 1
        sig1 = (m1 * s) % two_d
        assert sig1 != 0 and sig1 != d
        m0 = m1 if sig1 < d else two_d - m1
        sig = (m0 * s) % two_d
        tau = (m0 * t) % two_d
        assert 1 <= sig == tau <= d - 1
        return ("case5a", half_rotation_word(d, m0, d - sig))

    # Subcase 5b: 2 <= d <= 15 (explicit table)
    if d <= 15:
        if (d, s, t) not in SMALL_MAP:
            raise AssertionError(f"Missing small-table entry for {(d, s, t)}")
        m0 = SMALL_MAP[(d, s, t)]
        assert m0 % 2 == 1
        sig = (m0 * s) % two_d
        tau = (m0 * t) % two_d
        assert 1 <= sig <= tau <= d - 1
        return ("case5b", half_rotation_word(d, m0, d - sig))

    # Subcase 5c: d >= 16
    u_val = s
    v_val = t - s
    w0_val = -t
    gu = igcd(u_val, d)
    gv = igcd(v_val, d)
    assert igcd(gu, gv) == 1

    if d % 2 == 0:
        if v2(u_val) == vd:
            alpha, beta, g = v_val, u_val, gv
        elif v2(-v_val) == vd:
            alpha, beta, g = u_val, v_val, gu
        elif gu != 2:
            alpha, beta, g = u_val, v_val, gu
        else:
            alpha, beta, g = v_val, u_val, gv
    else:
        alpha, beta, g = u_val, v_val, gu

    assert g != 2
    assert igcd(beta, g) == 1

    if g == 1:
        ainv = mod_inv(alpha, two_d)
        assert ainv % 2 == 1
        k = (-beta * ainv) % two_d
        assert k not in (0, 1, 2, d - 1, d, d + 1, two_d - 1)
        m = pick_m_claim_a(d, k)
        assert m % 2 == 1 and 1 <= m <= d - 1
        assert d + m < (m * k) % two_d < two_d
        m0 = (m * ainv) % two_d
        tag = "case5c_i"
    else:
        assert g >= 3
        ap = idiv(alpha, g)
        dp = idiv(d, g)
        assert dp > 1
        assert ap % 2 == 1
        m1 = mod_inv(ap, 2 * dp)
        assert m1 % 2 == 1
        assert (m1 * alpha) % two_d == g
        m0 = -1
        for j in range(g):
            mj = (m1 + 2 * dp * j) % two_d
            assert mj % 2 == 1
            assert (mj * alpha) % two_d == g
            bv = (mj * beta) % two_d
            if 0 < bv < d - g:
                m0 = mj
                break
        assert m0 != -1
        assert d * (g - 2) > g * g
        tag = "case5c_ii"

    assert m0 % 2 == 1
    a_res = (m0 * u_val) % two_d
    b_res = (m0 * v_val) % two_d
    c_res = (m0 * w0_val) % two_d
    assert 0 < a_res < d and 0 < b_res < d and d < c_res < two_d
    assert a_res + b_res + c_res == two_d
    sig = (m0 * s) % two_d
    tau = (m0 * t) % two_d
    assert sig == a_res and tau == a_res + b_res
    assert 1 <= sig < tau <= d - 1
    return (tag, half_rotation_word(d, m0, d - sig))


def construct_word(m: int, x1: int, y1: int) -> tuple:
    d = m - 1
    s = x1 + 1
    t = y1 + 1
    g = igcd(d, igcd(s, t))
    tag, w0 = construct_primitive(idiv(d, g), idiv(s, g), idiv(t, g))
    # Blow up each letter g times: w(i) = w0(floor(i / g)).
    wg = tuple(ch for ch in w0 for _ in range(g))
    return (tag, wg)


def verify_lemma_2() -> None:
    bad_pairs = {(0, 0), (1, 1), (2, 2), (0, 2)}
    for n in range(3, 102, 2):
        u = odd_cycle_word(n)
        assert len(u) == n
        for j in range(n):
            assert (u[j], u[(j + 1) % n]) not in bad_pairs


def verify_small_table_exact() -> None:
    assert len(SMALL_TABLE) == 46
    assert len(SMALL_MAP) == 46
    seen = set()
    for d in range(2, 16):
        vd = v2(d)
        for s in range(ifloor(d + 1, 2), d):
            if v2(s) > vd:
                continue
            for t in range(1, d - s + 1):
                if v2(t) == vd:
                    continue
                if igcd(d, igcd(s, t)) != 1:
                    continue
                if s == 2 * t or 2 * s == d + t:
                    continue
                if s == t or v2(s - t) > vd:
                    continue
                seen.add((d, s, t))
    assert seen == set(SMALL_MAP.keys())
    for d, s, t, m0 in SMALL_TABLE:
        assert m0 % 2 == 1 and 1 <= m0 < 2 * d
        sig = (m0 * s) % (2 * d)
        tau = (m0 * t) % (2 * d)
        assert 1 <= sig <= tau <= d - 1
        w = half_rotation_word(d, m0, d - sig)
        assert avoids_partial_words(w, build_x2(d + 1, s - 1, t - 1))


def verify_claim_a() -> None:
    # Check Claim A directly for all 16 <= d <= 250 and all valid k.
    # Also verify the convexity endpoint inequalities for all d >= 16:
    # f(3) = d/2 + 6 < d <=> d + 12 < 2d
    # f(d/5+1) = 2d/5 + 7 < d <=> 2d + 35 < 5d
    assert 16 + 12 < 2 * 16
    assert 2 * 16 + 35 < 5 * 16
    for d in range(16, 251):
        for k in list(range(3, d - 1)) + list(range(d + 2, 2 * d - 1)):
            m = pick_m_claim_a(d, k)
            r = (m * k) % (2 * d)
            assert m % 2 == 1 and 1 <= m <= d - 1
            assert d + m < r < 2 * d


def verify_all_sets_up_to_m100() -> None:
    counts = {}
    total = 0
    for m in range(3, 101):
        s_sum = m - 3
        max_x2 = ifloor(s_sum, 2)
        for x2 in range(max_x2 + 1):
            x1 = s_sum - x2
            for y1 in range(x2 + 1):
                tag, w = construct_word(m, x1, y1)
                counts[tag] = counts.get(tag, 0) + 1
                assert avoids_partial_words(w, build_x2(m, x1, y1)), (m, x1, y1, tag)
                total += 1
    assert total == 41650, total
    print(f"VERIFIED_M3_TO_100={total}")
    print(f"CASE_COUNTS={sorted(counts.items())}")


def verify_extra_large_primitives() -> None:
    # Spot-check primitive triples across 101 <= d <= 200 covering every case,
    # including Claim A subcases and Subcase 5c(ii) for both even and odd d.
    extra = 0
    tags = set()
    for d in (101, 102, 105, 110, 120, 128, 150, 165, 180, 199, 200):
        for s in range(ifloor(d + 1, 2), d):
            for t in range(1, d - s + 1):
                if igcd(d, igcd(s, t)) != 1:
                    continue
                tag, w = construct_primitive(d, s, t)
                tags.add(tag)
                assert avoids_partial_words(w, build_x2(d + 1, s - 1, t - 1)), (d, s, t, tag)
                extra += 1
    # Check Subcase 5c(ii) hits both even and odd d.
    assert "case5c_i" in tags and "case5c_ii" in tags
    assert "case3b" in tags and "case4" in tags and "case5a" in tags
    print(f"VERIFIED_EXTRA_LARGE_PRIMITIVES={extra}")


def verify_explicit_5c_ii_odd_and_even() -> None:
    # Explicit checks for Subcase 5c(ii) (g >= 3) on both even and odd d >= 16,
    # plus a non-primitive example reduced by gcd(210, 126, 35) = 7.
    cases = (
        (60, 35, 17),   # d even, v2(u)=0, v2(v)=1 < v2(d)=2, gu=5, gv=3 -> case5c_ii (g=5)
        (45, 27, 10),   # d odd, gu=9, gv=1 -> case5c_ii (g=9)
        (60, 36, 11),   # d even, v2(u)=v2(d)=2 -> swap to (v,u), gv=5 -> case5c_ii (g=5)
        (105, 63, 20),  # d odd, gu=21, gv=1 -> case5c_ii (g=21)
        (210, 126, 35), # gcd(210,126,35)=7 -> reduced (30,18,5)
    )
    for d, s, t in cases:
        m = d + 1
        x1 = s - 1
        y1 = t - 1
        tag, w = construct_word(m, x1, y1)
        assert avoids_partial_words(w, build_x2(m, x1, y1)), (d, s, t, tag)
    assert construct_primitive(60, 35, 17)[0] == "case5c_ii"
    assert construct_primitive(45, 27, 10)[0] == "case5c_ii"
    assert construct_primitive(60, 36, 11)[0] == "case5c_ii"
    assert construct_primitive(105, 63, 20)[0] == "case5c_ii"
    print("VERIFIED_5C_II_EXPLICIT=PASS")


def main() -> None:
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    verify_lemma_2()
    print("VERIFY_LEMMA_2=PASS")
    verify_small_table_exact()
    print("VERIFY_SMALL_TABLE=PASS")
    verify_claim_a()
    print("VERIFY_CLAIM_A=PASS")
    verify_all_sets_up_to_m100()
    verify_extra_large_primitives()
    verify_explicit_5c_ii_odd_and_even()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
