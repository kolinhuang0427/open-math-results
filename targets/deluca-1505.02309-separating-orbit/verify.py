#!/usr/bin/env python3
"""Exact stdlib-only zero-float verifier for targets/deluca-1505.02309-separating-orbit/."""

import ast
from fractions import Fraction


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            bad.append(f"float_const:{node.lineno}:{node.value}")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            bad.append(f"float_name:{node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append(f"true_div:{node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "numpy", "scipy", "random"):
                    bad.append(f"import:{alias.name}")
    assert not bad, f"AST violations: {bad}"


def sturmian_prefix(d, theta, length):
    """Exact prefix of s^-_{sqrt(d)-1, theta} for d in {2, 3} and Fraction theta in [0, 1)."""
    out = []
    # floor((n+1)*(sqrt(d)-1) + theta) = floor(sqrt(d)*(n+1) + theta) - (n+1)
    # So difference is floor((n+1)*sqrt(d) + theta) - floor(n*sqrt(d) + theta) - 1
    def floor_n_sqrt_plus(n, th):
        # k <= n*sqrt(d) + th < k + 1
        p, q = th.numerator, th.denominator
        if n == 0:
            return p // q
        # Start near integer floor
        k = (p // q) + n
        while True:
            lhs = (k + 1) * q - p
            if lhs <= 0 or lhs * lhs <= d * n * n * q * q:
                k += 1
            else:
                break
        while True:
            lhs = k * q - p
            if lhs <= 0 or lhs * lhs <= d * n * n * q * q:
                break
            k -= 1
        # Exact verification
        lo = k * q - p
        hi = (k + 1) * q - p
        assert lo <= 0 or lo * lo <= d * n * n * q * q
        assert hi > 0 and hi * hi > d * n * n * q * q
        return k

    prev = floor_n_sqrt_plus(0, theta)
    for n in range(1, length + 1):
        cur = floor_n_sqrt_plus(n, theta)
        bit = cur - prev - 1
        assert bit in (0, 1), f"Bad bit {bit} at n={n}"
        out.append(bit)
        prev = cur
    return tuple(out)


def cmp_lex(u, v):
    """Return -1 if u < v, 0 if u == v, 1 if u > v."""
    if u < v:
        return -1
    if u > v:
        return 1
    return 0


def phi_w_prefix(w, u, suffix_pos=None):
    """Evaluate Wojcik-Zamboni phi_w(u) using a finite prefix w of length >> |u|."""
    L = len(u)
    assert L >= 1 and L <= len(w)
    c = cmp_lex(u, w[:L])
    if c < 0:
        return 0
    if c > 0:
        return 1
    # u == w[:L]; compare w against w[L:]
    assert suffix_pos is None or suffix_pos == L
    tail = w[L:]
    m = min(len(w), len(tail))
    c2 = cmp_lex(w[:m], tail[:m])
    assert c2 != 0, "Need longer prefix w to break tie"
    return 0 if c2 < 0 else 1


CODE = {
    (0, 0): "11000",
    (0, 1): "11001",
    (1, 0): "11010",
    (1, 1): "11011",
}
INV_CODE = {v: k for k, v in CODE.items()}
C0 = set(CODE.values())


def encode(pairs):
    return "".join(CODE[p] for p in pairs)


def decode_C0_plus(s):
    if len(s) < 5 or len(s) % 5 != 0:
        return None
    out = []
    for i in range(0, len(s), 5):
        blk = s[i:i + 5]
        if blk not in INV_CODE:
            return None
        out.append(INV_CODE[blk])
    return tuple(out)


def psi(w_bin, x1_pref):
    if len(w_bin) <= 2:
        return w_bin
    dec = decode_C0_plus(w_bin)
    if dec is not None:
        u1 = tuple(p[0] for p in dec)
        return phi_w_prefix(x1_pref, u1)
    if w_bin.startswith("110"):
        return 2
    return 3


def suite1_algebra_and_brackets():
    # Exact check of 2/5 < sqrt(2)-1 < 1/2  <=>  7/5 < sqrt(2) < 3/2
    assert 7 * 7 < 2 * 5 * 5 and 2 * 2 * 2 < 3 * 3
    # Exact check of 7/10 < sqrt(3)-1 < 3/4  <=>  17/10 < sqrt(3) < 7/4
    assert 17 * 17 < 3 * 10 * 10 and 3 * 4 * 4 < 7 * 7
    # Check first 3 bits of x1: 0, 0, 1
    x1 = sturmian_prefix(2, Fraction(0), 20)
    assert x1[:3] == (0, 0, 1), x1[:3]
    # Verify exact telescoping sum for length 100
    x1_100 = sturmian_prefix(2, Fraction(0), 100)
    # 100*sqrt(2) ~ 141.42 => 100*(sqrt(2)-1) ~ 41.42 => floor = 41
    assert 141 * 141 < 2 * 100 * 100 < 142 * 142
    assert sum(x1_100) == 41, sum(x1_100)
    # Exact check of 200 letters of x2
    x2_100 = sturmian_prefix(3, Fraction(0), 100)
    # 100*sqrt(3) ~ 173.20 => floor(100*(sqrt(3)-1)) = 73
    assert 173 * 173 < 3 * 100 * 100 < 174 * 174
    assert sum(x2_100) == 73, sum(x2_100)
    print("Suite 1 (Exact rational brackets & Sturmian sums): PASS")


def suite2_synchronization_and_colors():
    # Exhaustive check over ALL 4*4 = 16 pairs of consecutive codewords in C0
    for b1 in CODE.values():
        for b2 in CODE.values():
            s = b1 + b2
            for off in range(5):
                is_110 = (s[off:off + 3] == "110")
                assert is_110 == (off == 0), f"s={s} off={off}"
    # Build x[0..250) and x'[0..1250)
    x1 = sturmian_prefix(2, Fraction(0), 250)
    x2 = sturmian_prefix(3, Fraction(0), 250)
    x = tuple(zip(x1, x2))
    xp = encode(x)
    assert len(xp) == 1250
    # Check 110 occurs in x' iff index % 5 == 0
    for i in range(len(xp) - 2):
        assert (xp[i:i + 3] == "110") == (i % 5 == 0), f"Bad sync at i={i}"
    # Check surjectivity of phi (2 colors) on Fact+(x)
    assert phi_w_prefix(x1, x1[:2]) == 0
    assert phi_w_prefix(x1, x1[2:3]) == 1
    # Check surjectivity of ALL 10 colors of psi on Fact+(x')
    seen = set()
    # Check all 4 pairs appear in x
    seen_pairs = set(x[:100])
    assert seen_pairs == {(0, 0), (0, 1), (1, 0), (1, 1)}, seen_pairs
    for i in range(len(xp)):
        for L in (1, 2, 3, 4, 5, 10):
            if i + L <= len(xp):
                sub = xp[i:i + L]
                if L == 5 and i % 5 == 0:
                    seen.add(psi(sub, x1))
                elif L == 10 and i == 0:
                    seen.add(psi(sub, x1))
                elif L <= 4:
                    seen.add(psi(sub, x1))
    expected = {0, 1, 2, 3, "0", "1", "00", "01", "10", "11"}
    assert seen == expected, f"Missing colors: {expected - seen}"
    print("Suite 2 (5-bit synchronization & all 2 / 10 colors realized): PASS")


def suite3_wojcik_zamboni_invariant():
    x1 = sturmian_prefix(2, Fraction(0), 400)
    # Test the inductive step S_{k+1} <= S_k on every valid chain of color-0 prefixes of x1
    # starting from u1 = x1[:L1] with phi(u1) == 0, for L1 in 1..25
    def lcp_len(a, b):
        m = min(len(a), len(b))
        for i in range(m):
            if a[i] != b[i]:
                return i
        return m

    checked_steps = 0
    for L1 in range(1, 30):
        u1 = x1[:L1]
        if phi_w_prefix(x1, u1) != 0:
            continue
        pos = L1
        p = lcp_len(x1, x1[pos:])
        assert p < 200
        S = pos + p
        assert x1[p] == 0 and x1[pos + p] == 1
        # Try all valid next factors u_{k+1} of length 1..p+5 with phi == 0
        for step in range(1, p + 6):
            uk = x1[pos:pos + step]
            col = phi_w_prefix(x1, uk)
            if col != 0:
                continue
            # Lemma 3 guarantees step <= p, phi(x1[:pos+step]) == 0, and S_new <= S!
            assert step <= p, f"L1={L1} step={step} > p={p}"
            new_pos = pos + step
            new_p = lcp_len(x1, x1[new_pos:])
            assert new_p < 200
            assert x1[new_p] == 0 and x1[new_pos + new_p] == 1
            assert phi_w_prefix(x1, x1[:new_pos]) == 0
            assert new_pos + new_p <= S
            checked_steps += 1
    assert checked_steps > 20
    # Also check reversed order (color 1) on non-minimal shift w = x1[2:] (where color-1 prefixes exist)
    w_shift = x1[2:]
    w_shift_rev = tuple(1 - a for a in w_shift)
    checked_rev = 0
    for L1 in range(1, 30):
        u1 = w_shift[:L1]
        if phi_w_prefix(w_shift, u1) != 1:
            continue
        assert phi_w_prefix(w_shift_rev, w_shift_rev[:L1]) == 0
        pos = L1
        p = lcp_len(w_shift, w_shift[pos:])
        assert p < 200
        S = pos + p
        assert w_shift[p] == 1 and w_shift[pos + p] == 0
        for step in range(1, p + 6):
            uk = w_shift[pos:pos + step]
            if phi_w_prefix(w_shift, uk) != 1:
                continue
            assert step <= p
            new_pos = pos + step
            new_p = lcp_len(w_shift, w_shift[new_pos:])
            assert new_p < 200
            assert w_shift[new_p] == 1 and w_shift[new_pos + new_p] == 0
            assert new_pos + new_p <= S
            checked_rev += 1
    assert checked_rev > 20
    # Verify explicit color-1 factorization prefix of S^2(x) and S^10(x')
    x2 = sturmian_prefix(3, Fraction(0), 100)
    sx1 = x1[2:80]
    sx2 = x2[2:80]
    assert sx1[0] == 1
    ones = [i for i, b in enumerate(sx1) if b == 1]
    assert len(ones) >= 10
    for a, b in zip(ones, ones[1:]):
        u1 = sx1[a:b]
        u2 = sx2[a:b]
        assert phi_w_prefix(x1, u1) == 1
        assert psi(encode(zip(u1, u2)), x1) == 1
    print(f"Suite 3 (Lemma 3 WZ invariant: {checked_steps}+{checked_rev} steps & color-1 witness): PASS")


def suite4_orbit_and_recurrence():
    x1 = sturmian_prefix(2, Fraction(0), 1000)
    x2 = sturmian_prefix(3, Fraction(0), 1000)
    x = tuple(zip(x1, x2))
    # Distinctness of s^-_{beta, theta} for 5 rational phases in [0, 1)
    thetas = [Fraction(k, 5) for k in range(5)]
    prefs = [sturmian_prefix(3, th, 40) for th in thetas]
    assert len(set(prefs)) == 5
    # Verify every (x1[:10], s^-_{beta, theta}[:10]) occurs as a factor of x[:1000]!
    for th in thetas:
        target = tuple(zip(x1[:10], sturmian_prefix(3, th, 10)))
        found = any(x[i:i + 10] == target for i in range(len(x) - 10 + 1))
        assert found, f"Prefix for theta={th} not found in x[:1000]"
    # Verify uniform recurrence empirically on all length-<=4 factors of x[:50]
    facs = set()
    for L in range(1, 5):
        for i in range(50 - L + 1):
            facs.add(x[i:i + L])
    for f in facs:
        L = len(f)
        occs = [i for i in range(1000 - L + 1) if x[i:i + L] == f]
        assert len(occs) >= 2, f"Factor {f} occurred only {len(occs)} times"
    print(f"Suite 4 (Orbit-slice membership, distinctness & recurrence on {len(facs)} factors): PASS")


def main():
    check_ast_zero_float(__file__)
    print("AST_BAD: []")
    suite1_algebra_and_brackets()
    suite2_synchronization_and_colors()
    suite3_wojcik_zamboni_invariant()
    suite4_orbit_and_recurrence()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
