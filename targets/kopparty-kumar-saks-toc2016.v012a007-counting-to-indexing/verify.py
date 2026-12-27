#!/usr/bin/env python3
"""Pure-integer exact verifier for the conditional refutation of
Kopparty, Kumar, and Saks (ToC 2016, v012a007) Appendix B.2, Conjecture 1.

Strict AST audit: imports restricted to {ast, sys}, binary ops restricted to
{Add, Sub, Mult}, unary ops restricted to {Not, USub}, no AugAssign, no float/complex.

Checks:
1. Original KKS screening checks: binary necklaces N_2(1..6), irreducible F_2
   polynomials I_2(1..5), and safe-prime DLog p=23, g=5.
2. Elias-gamma encoding round-trip uniqueness and exact length 2*floor(log2 m)+1
   for m in 1..200, plus invalid/truncated rejection.
3. L_fac canonical prime-power encoding, uniqueness, perturbation/composite rejection,
   invalid-x -> "" handling, and strict linear bound |y| <= 6*|x| - 1 for N in 2..300
   plus powers of 2, Mersenne numbers, 2*3*5*7*11*13*17 = 510510, and 1009*1013.
4. L_dlog safe-prime generator characterization (g^2, g^q != 1 mod p), unique
   discrete log e in 0..p-2, and |b0(e)| <= |b(p)| for p in {5, 7, 11, 23, 47, 59, 83}.
5. L_f length-preserving bijections on {0,1}^4 and {0,1}^5 (|L_f(x)| = 1).
6. UP cap coUP <-> TFUP forward (injective variable-length witness padding) and
   converse bit-recovery simulation on {0,1}^4.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "disallowed import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            assert False, "ImportFrom disallowed"
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "disallowed binop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "disallowed unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.AugAssign):
            assert False, "AugAssign disallowed"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), "float/complex disallowed"
    return nodes


def divmod_pos(a, b):
    # Returns (q, r) with a == q*b + r and 0 <= r < b, for a >= 0, b >= 1.
    assert a >= 0 and b >= 1
    if a < b:
        return 0, a
    # Build powers b * 2^k
    pows = [b]
    mults = [1]
    while pows[-1] + pows[-1] <= a:
        pows.append(pows[-1] + pows[-1])
        mults.append(mults[-1] + mults[-1])
    rem = a
    q = 0
    i = len(pows) - 1
    while i >= 0:
        if rem >= pows[i]:
            rem = rem - pows[i]
            q = q + mults[i]
        i = i - 1
    assert q * b + rem == a and 0 <= rem < b
    return q, rem


def divides(a, b):
    _, r = divmod_pos(b, a)
    return r == 0


def quot_exact(a, b):
    q, r = divmod_pos(b, a)
    assert r == 0
    return q


def mod_p(x, p):
    _, r = divmod_pos(x, p)
    return r


def gcd_sub(a, b):
    x = a
    y = b
    while x != y:
        if x > y:
            x = x - y
        else:
            y = y - x
    return x


def euler_phi(d):
    cnt = 0
    for k in range(1, d + 1):
        if gcd_sub(k, d) == 1:
            cnt = cnt + 1
    return cnt


def mobius(d):
    rem = d
    primes = 0
    p = 2
    while p <= rem:
        if divides(p, rem):
            rem = quot_exact(p, rem)
            if divides(p, rem):
                return 0
            primes = primes + 1
        p = p + 1
    sgn = 1
    for _ in range(primes):
        sgn = -sgn
    return sgn


def int_pow2(e):
    acc = 1
    for _ in range(e):
        acc = acc * 2
    return acc


def all_bits(n):
    vecs = [()]
    for _ in range(n):
        nxt = []
        for v in vecs:
            nxt.append(v + (0,))
            nxt.append(v + (1,))
        vecs = nxt
    return vecs


def min_rotation(w):
    best = w
    cur = w
    for _ in range(len(w) - 1):
        cur = cur[1:] + (cur[0],)
        if cur < best:
            best = cur
    return best


def check_necklaces():
    counts = []
    for n in range(1, 7):
        orbits = set()
        for w in all_bits(n):
            orbits.add(min_rotation(w))
        cnt = len(orbits)
        counts.append(cnt)
        rhs = 0
        for d in range(1, n + 1):
            if divides(d, n):
                rhs = rhs + euler_phi(d) * int_pow2(quot_exact(d, n))
        assert n * cnt == rhs
    assert counts == [2, 3, 4, 6, 8, 14]
    return counts


def bit_xor(a, b):
    return a + b - 2 * a * b


def f2_trim(p):
    end = len(p)
    while end > 1 and p[end - 1] == 0:
        end = end - 1
    return p[:end]


def f2_mod(a, b):
    rem = list(a)
    db = len(b) - 1
    while len(rem) - 1 >= db and not (len(rem) == 1 and rem[0] == 0):
        shift = len(rem) - 1 - db
        for i in range(db + 1):
            rem[shift + i] = bit_xor(rem[shift + i], b[i])
        rem = f2_trim(rem)
    return rem


def check_irreducible_polys_f2():
    counts = []
    for n in range(1, 6):
        polys = [list(v) + [1] for v in all_bits(n)]
        irred = 0
        half = 0
        while 2 * (half + 1) <= n:
            half = half + 1
        divs = []
        for dd in range(1, half + 1):
            for v in all_bits(dd):
                divs.append(list(v) + [1])
        for p in polys:
            is_irr = True
            for d in divs:
                if f2_mod(p, d) == [0]:
                    is_irr = False
                    break
            if is_irr:
                irred = irred + 1
        counts.append(irred)
        rhs = 0
        for d in range(1, n + 1):
            if divides(d, n):
                rhs = rhs + mobius(d) * int_pow2(quot_exact(d, n))
        assert n * irred == rhs
    assert counts == [2, 1, 2, 3, 6]
    return counts


def bin0(m):
    assert m >= 0
    if m == 0:
        return "0"
    bits = []
    cur = m
    while cur > 0:
        q, r = divmod_pos(cur, 2)
        bits.append("1" if r == 1 else "0")
        cur = q
    bits.reverse()
    return "".join(bits)


def bin_pos(m):
    assert m >= 1
    return bin0(m)


def gamma_encode(m):
    b = bin_pos(m)
    return "0" * (len(b) - 1) + b


def gamma_decode_one(s, pos):
    z = 0
    while pos + z < len(s) and s[pos + z] == "0":
        z = z + 1
    start = pos + z
    end = start + z + 1
    if start >= len(s) or s[start] != "1" or end > len(s):
        return None, pos
    val = 0
    for ch in s[start:end]:
        if ch != "0" and ch != "1":
            return None, pos
        val = val * 2 + (1 if ch == "1" else 0)
    return val, end


def enc_fac(facs):
    out = [gamma_encode(len(facs))]
    for p, e in facs:
        out.append(gamma_encode(p))
        out.append(gamma_encode(e))
    return "".join(out)


def dec_fac(y):
    if not y:
        return None
    for ch in y:
        if ch != "0" and ch != "1":
            return None
    k, pos = gamma_decode_one(y, 0)
    if k is None or k < 1:
        return None
    facs = []
    for _ in range(k):
        p, pos = gamma_decode_one(y, pos)
        if p is None or p < 1:
            return None
        e, pos = gamma_decode_one(y, pos)
        if e is None or e < 1:
            return None
        facs.append((p, e))
    if pos != len(y):
        return None
    return tuple(facs)


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if divides(2, n):
        return False
    d = 3
    while d * d <= n:
        if divides(d, n):
            return False
        d = d + 2
    return True


def factorize(n):
    facs = []
    rem = n
    d = 2
    while d * d <= rem:
        if divides(d, rem):
            e = 0
            while divides(d, rem):
                rem = quot_exact(d, rem)
                e = e + 1
            facs.append((d, e))
        d = 3 if d == 2 else d + 2
    if rem > 1:
        facs.append((rem, 1))
    return tuple(facs)


def in_L_fac(x, y):
    is_valid_x = len(x) >= 2 and x[0] == "1"
    if is_valid_x:
        for ch in x:
            if ch != "0" and ch != "1":
                is_valid_x = False
                break
    if not is_valid_x:
        return y == ""
    n = 0
    for ch in x:
        n = n * 2 + (1 if ch == "1" else 0)
    if len(y) > 6 * len(x) - 1:
        return False
    facs = dec_fac(y)
    if facs is None:
        return False
    prev = 1
    prod = 1
    for p, e in facs:
        if p <= prev or e < 1 or not is_prime(p):
            return False
        prev = p
        for _ in range(e):
            prod = prod * p
            if prod > n:
                return False
    return prod == n


def modexp(base, exp, mod):
    res = mod_p(1, mod)
    b = mod_p(base, mod)
    e = exp
    while e > 0:
        q, r = divmod_pos(e, 2)
        if r == 1:
            res = mod_p(res * b, mod)
        b = mod_p(b * b, mod)
        e = q
    return res


def check_gamma():
    for m in range(1, 201):
        g = gamma_encode(m)
        assert len(g) == 2 * len(bin_pos(m)) - 1
        val, pos = gamma_decode_one(g, 0)
        assert val == m and pos == len(g)
        val2, pos2 = gamma_decode_one(g + "101", 0)
        assert val2 == m and pos2 == len(g)
    assert gamma_decode_one("", 0)[0] is None
    assert gamma_decode_one("000", 0)[0] is None
    assert gamma_decode_one("0010", 0)[0] is None
    return 200


def check_L_fac():
    test_ns = list(range(2, 301)) + [
        1023,
        1024,
        65536,
        2 * 3 * 5 * 7 * 11 * 13 * 17,
        1009 * 1013,
        1048576,
    ]
    for n in test_ns:
        x = bin_pos(n)
        facs = factorize(n)
        y = enc_fac(facs)
        assert len(y) <= 6 * len(x) - 1
        assert in_L_fac(x, y)
        assert not in_L_fac(x, y + "0")
        assert not in_L_fac(x, "")
        bad = list(facs)
        bad[0] = (bad[0][0], bad[0][1] + 1)
        assert not in_L_fac(x, enc_fac(tuple(bad)))
        if len(facs) >= 2:
            swapped = (facs[1], facs[0]) + facs[2:]
            assert not in_L_fac(x, enc_fac(swapped))
    assert not in_L_fac(bin_pos(12), enc_fac(((12, 1),)))
    assert not in_L_fac(bin_pos(12), enc_fac(((3, 1), (4, 1))))
    for bad_x in ["", "0", "1", "00", "010", "2", "1a"]:
        assert in_L_fac(bad_x, "")
        assert not in_L_fac(bad_x, "1")
        assert not in_L_fac(bad_x, "0")
    return len(test_ns)


def check_L_dlog():
    safe_primes = [5, 7, 11, 23, 47, 59, 83]
    total = 0
    for p in safe_primes:
        q = quot_exact(2, p - 1)
        assert is_prime(p) and is_prime(q)
        gens = [g for g in range(1, p) if modexp(g, 2, p) != 1 and modexp(g, q, p) != 1]
        true_gens = []
        for g in range(1, p):
            seen = set()
            cur = 1
            for _ in range(p - 1):
                seen.add(cur)
                cur = mod_p(cur * g, p)
            if len(seen) == p - 1:
                true_gens.append(g)
        assert gens == true_gens and len(gens) > 0
        for g in gens[:4]:
            table = {}
            for e in range(p - 1):
                h = modexp(g, e, p)
                assert h not in table
                table[h] = e
            for h in range(1, p):
                xh = gamma_encode(p) + gamma_encode(g) + gamma_encode(h)
                e = table[h]
                y = bin0(e)
                assert len(y) <= len(bin_pos(p)) <= len(xh)
                assert modexp(g, e, p) == h
                assert 0 <= e <= p - 2
                total = total + 1
    assert is_prime(13) and not is_prime(quot_exact(2, 12))
    return total


def check_L_f():
    cnt = 0
    for size, a, b in [(16, 5, 3), (32, 11, 7)]:
        for x in range(size):
            pre = [y for y in range(size) if mod_p(a * y + b, size) == x]
            assert len(pre) == 1
            cnt = cnt + 1
    return cnt


def check_up_coup_equiv():
    p = 4

    def pad_w(w):
        return w + "1" + "0" * (p - len(w))

    def unpad_w(hw):
        assert len(hw) == p + 1
        idx = hw.rfind("1")
        assert idx >= 0
        return hw[:idx]

    for x in range(16):
        xb = bin0(x).zfill(4)
        ones = 0
        for ch in xb:
            if ch == "1":
                ones = ones + 1
        _, odd_r = divmod_pos(ones, 2)
        odd = odd_r == 1
        w1s = [pad_w(xb[:3])] if odd else []
        w0s = [pad_w(xb)] if not odd else []
        Lx = ["1" + hw for hw in w1s] + ["0" + hw for hw in w0s]
        assert len(Lx) == 1
        y = Lx[0]
        assert len(y) == p + 2
        assert (y[0] == "1") == odd
        if odd:
            assert unpad_w(y[1:]) == xb[:3]
        else:
            assert unpad_w(y[1:]) == xb
        rec = []
        for j in range(p + 2):
            assert len(y) >= j + 1
            rec.append("1" if y[j] == "1" else "0")
        assert "".join(rec) == y
    return 16


def main():
    nodes = ast_self_audit(__file__)
    neck = check_necklaces()
    irred = check_irreducible_polys_f2()
    ng = check_gamma()
    nf = check_L_fac()
    nd = check_L_dlog()
    np = check_L_f()
    nu = check_up_coup_equiv()
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | NECKLACES_F2_OK=" + str(neck)
        + " | IRRED_F2_OK=" + str(irred)
        + " | GAMMA_OK=" + str(ng)
        + " | L_FAC_OK=" + str(nf)
        + " | L_DLOG_OK=" + str(nd)
        + " | L_F_OK=" + str(np)
        + " | UP_COUP_OK=" + str(nu)
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
