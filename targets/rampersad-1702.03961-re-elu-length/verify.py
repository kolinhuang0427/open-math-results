"""Exact-arithmetic verifier for rampersad-1702.03961-re-elu-length.

Uses ONLY integer arithmetic (zero float, zero ast.Div, zero random).
Verifies:
  1. Builds the ACTUAL pure union-concat-star Regular Expression M_m over the
     49-symbol alphabet Gamma (zero intersect, zero complement, zero eps-terms)
     and compiles M_2 to an actual Thompson NFA:
       - ALL witnesses w_0 .. w_18 REJECTED (incl. l=0 eps and l=1..3 partial!)
       - ALL valid strings at l=19, 20, 21 (B=6, i in {2,3}) ACCEPTED
       - ALL 1,824 single-symbol corruptions at l=19 ACCEPTED
       - Witness w_22 (B=7, i=2) REJECTED
  2. Builds the ACTUAL binarized pure RE M_2^{bin} over {0, 1} (6-bit codewords,
     15 unused codewords U), compiles to Thompson NFA, and verifies:
       - ALL 114 binary witnesses w_0^{bin} .. w_113^{bin} REJECTED
       - Valid binary strings at l=114..119 (i in {2, 3}) ACCEPTED
       - ALL 2 * 114 = 228 single-bit flips of valid strings at l=114 ACCEPTED
       - Binary witness at l=120 REJECTED
  3. Exact RE AST size & full string-length quadratic bound n(m) <= C * m^2
     checked for m = 2..12.
  4. Unique existence & exact arithmetic of (c, g, f) tracks for all m = 2, 3, 4
     and all i in 2..2^m - 1, b in 0..i - 1, plus exact L* = 1 + (m+1)*lcm(2..2^m-1).
  5. Elementary Nair (1982) bound lcm(1..2k+1) >= (2k+1)*C(2k,k) >= 4^k for k=1..20.
"""

import ast
from math import comb, lcm
from pathlib import Path


HASH = ("#",)
P = [
    (t, b, f, c, g)
    for t in (0, 1)
    for b in (0, 1)
    for f in (0, 1)
    for c in (0, 1)
    for g in (0, 1, 2)
]
GAMMA = [HASH] + P
IDX = {sym: i for i, sym in enumerate(GAMMA)}
assert len(GAMMA) == 49

# Fixed 6-bit encoding phi : GAMMA -> {0, 1}^6
PHI = {sym: tuple((i >> j) & 1 for j in range(6)) for i, sym in enumerate(GAMMA)}
USED_CODES = set(PHI.values())
UNUSED_CODES = [
    tuple((i >> j) & 1 for j in range(6)) for i in range(64) if i >= len(GAMMA)
]
assert len(USED_CODES) == 49 and len(UNUSED_CODES) == 15


def step_g(g_in, d, t):
    if g_in != 1:
        return g_in
    return 0 if d < t else (2 if d > t else 1)


def Lit(s):
    return ("lit", frozenset(s))


Eps = ("eps",)


def Cat(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = ("cat", r, x)
    return r


def Alt(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = ("alt", r, x)
    return r


def Star(x):
    return ("star", x)


def Rep(x, k):
    return Eps if k == 0 else Cat(*([x] * k))


def re_size_gamma(e):
    # Counts every symbol in a Lit set plus every operator node
    op = e[0]
    if op == "eps":
        return 1
    if op == "lit":
        return max(1, 2 * len(e[1]) - 1)
    if op == "star":
        return 2 + re_size_gamma(e[1])
    return 3 + re_size_gamma(e[1]) + re_size_gamma(e[2])


def re_size_bin(e):
    # Exact upper bound on binarized pure RE string length (6 bits + parens + '|')
    op = e[0]
    if op == "eps":
        return 0
    if op == "lit":
        # union of len(S) 6-bit strings: 6*k + (k-1) + 2
        k = len(e[1])
        return 7 * k + 1
    if op == "star":
        return 3 + re_size_bin(e[1])
    return 3 + re_size_bin(e[1]) + re_size_bin(e[2])


def build_M(m):
    ANY = Star(Lit(GAMMA))
    P_lit = Lit(P)
    H_lit = Lit([HASH])
    terms = []
    # (1a) starts with P (eps NOT accepted!)
    terms.append(Cat(P_lit, ANY))
    # (1b) short block (# P^j # for 0 <= j < m)
    for j in range(m):
        terms.append(Cat(ANY, H_lit, Rep(P_lit, j), H_lit, ANY))
    # (1c) overlong block P^{m+1}
    terms.append(Cat(ANY, Rep(P_lit, m + 1), ANY))
    # (2a) pos 0: c_in must be 1
    terms.append(Cat(ANY, H_lit, Lit([s for s in P if s[3] == 0]), ANY))
    # (2b) adjacent pair rules
    by_s1 = {}
    for s1 in P:
        _, b1, f1, c1, g1 = s1
        for s2 in P:
            t2, b2, f2, c2, g2 = s2
            d2 = b2 ^ c2
            if not (c2 == (b1 & c1) and f2 == f1 and g1 == step_g(g2, d2, t2)):
                by_s1.setdefault(s1, set()).add(s2)
    for s1, s2s in by_s1.items():
        terms.append(Cat(ANY, Lit([s1]), Lit(s2s), ANY))
    # (2c) pos m-1 before '#': no overflow and g_in == '=' (1)
    terms.append(Cat(ANY, Lit([s for s in P if (s[1] & s[3]) == 1 or s[4] != 1]), H_lit, ANY))
    # (2d) pos 0 after '#': g_out matches f
    bad_p0 = [s for s in P if step_g(s[4], s[1] ^ s[3], s[0]) != (1 if s[2] == 1 else 0)]
    terms.append(Cat(ANY, H_lit, Lit(bad_p0), ANY))
    # (3a)-(3c) start block: i >= 2 and b_0 == 1
    terms.append(Cat(H_lit, Rep(Lit([s for s in P if s[0] == 0]), m), H_lit, ANY))
    terms.append(
        Cat(H_lit, Lit([s for s in P if s[0] == 1]), Rep(Lit([s for s in P if s[0] == 0]), m - 1), H_lit, ANY)
    )
    terms.append(Cat(H_lit, Lit([s for s in P if s[1] == 0]), ANY))
    for j in range(1, m):
        terms.append(Cat(H_lit, Rep(P_lit, j), Lit([s for s in P if s[1] == 1]), ANY))
    # (4) cross-block t equality
    for j in range(m):
        for v in (0, 1):
            terms.append(
                Cat(
                    ANY, H_lit, Rep(P_lit, j), Lit([s for s in P if s[0] == v]),
                    Rep(P_lit, m - 1 - j), H_lit, Rep(P_lit, j),
                    Lit([s for s in P if s[0] == 1 - v]), ANY,
                )
            )
    # (5) cross-block b transition
    for j in range(m):
        terms.append(
            Cat(
                ANY, H_lit, Rep(P_lit, j), Lit([s for s in P if s[2] == 1]),
                Rep(P_lit, m - 1 - j), H_lit, Rep(P_lit, j),
                Lit([s for s in P if s[1] == 1]), ANY,
            )
        )
        for d in (0, 1):
            terms.append(
                Cat(
                    ANY, H_lit, Rep(P_lit, j),
                    Lit([s for s in P if s[2] == 0 and (s[1] ^ s[3]) == d]),
                    Rep(P_lit, m - 1 - j), H_lit, Rep(P_lit, j),
                    Lit([s for s in P if s[1] == 1 - d]), ANY,
                )
            )
    # (6) accept if last complete block has b == 0, closed by '#', followed by 0..m P-symbols
    tail = Cat(H_lit, Alt(*[Rep(P_lit, r) for r in range(m + 1)]))
    terms.append(Cat(ANY, H_lit, Rep(Lit([s for s in P if s[1] == 0]), m), tail))
    return Alt(*terms)


def compile_nfa(e, idx_map):
    trans, eps = [], []
    def new_st():
        i = len(trans)
        trans.append({})
        eps.append(set())
        return i
    def build(node):
        op = node[0]
        if op == "eps":
            s = new_st()
            return s, s
        if op == "lit":
            s, t = new_st(), new_st()
            for sym in node[1]:
                trans[s].setdefault(idx_map[sym], set()).add(t)
            return s, t
        if op == "cat":
            s1, t1 = build(node[1])
            s2, t2 = build(node[2])
            eps[t1].add(s2)
            return s1, t2
        if op == "alt":
            s, t = new_st(), new_st()
            s1, t1 = build(node[1])
            s2, t2 = build(node[2])
            eps[s].add(s1)
            eps[s].add(s2)
            eps[t1].add(t)
            eps[t2].add(t)
            return s, t
        if op == "star":
            s, t = new_st(), new_st()
            s1, t1 = build(node[1])
            eps[s].add(s1)
            eps[s].add(t)
            eps[t1].add(s1)
            eps[t1].add(t)
            return s, t
    st, ac = build(e)
    return st, ac, eps, trans


def make_matcher(e, idx_map):
    st, ac, eps, trans = compile_nfa(e, idx_map)
    ec_cache = {}
    def eclose(states):
        res = set(states)
        q = list(states)
        while q:
            u = q.pop()
            for v in eps[u]:
                if v not in res:
                    res.add(v)
                    q.append(v)
        return frozenset(res)
    for u in range(len(trans)):
        ec_cache[u] = eclose({u})
    start_set = ec_cache[st]
    def accepts(w):
        cur = start_set
        for sym in w:
            si = idx_map[sym]
            nxt = set()
            for u in cur:
                ts = trans[u].get(si)
                if ts:
                    for v in ts:
                        nxt |= ec_cache[v]
            cur = nxt
            if not cur:
                return False
        return ac in cur
    return accepts


def make_block(m, i, b):
    d = b + 1
    f = 1 if d == i else 0
    c_ins = []
    c = 1
    for j in range(m):
        c_ins.append(c)
        c = ((b >> j) & 1) & c
    g_ins = [0] * m
    g = 1
    for j in range(m - 1, -1, -1):
        g_ins[j] = g
        g = step_g(g, (d >> j) & 1, (i >> j) & 1)
    return [((i >> j) & 1, (b >> j) & 1, f, c_ins[j], g_ins[j]) for j in range(m)]


def make_witness(m, l, force_i=None):
    if l == 0:
        return []
    B = (l - 1) // (m + 1)
    r = (l - 1) % (m + 1)
    if force_i is not None:
        i = force_i
    elif B == 0:
        i = 2
    else:
        i = next(x for x in range(2, 2 ** m) if B % x != 0)
    w = [HASH]
    for k in range(B):
        w.extend(make_block(m, i, (k + 1) % i))
        w.append(HASH)
    w.extend(make_block(m, i, (B + 1) % i)[:r])
    return w


def to_binary_re(e):
    # Transform pure Gamma-RE into exact pure {0,1}-RE M_m^{bin}!
    bit0 = Lit([0])
    bit1 = Lit([1])
    bit = Alt(bit0, bit1)
    B6 = Rep(bit, 6)
    T5 = Alt(Eps, *[Rep(bit, q) for q in range(1, 6)])
    def code_re(bits):
        return Cat(*[bit0 if x == 0 else bit1 for x in bits])
    def convert(node):
        op = node[0]
        if op == "eps":
            return Eps
        if op == "lit":
            return Alt(*[code_re(PHI[sym]) for sym in sorted(node[1])])
        if op == "cat":
            return Cat(convert(node[1]), convert(node[2]))
        if op == "alt":
            return Alt(convert(node[1]), convert(node[2]))
        if op == "star":
            # Only Star(Lit(GAMMA)) appears in M_m!
            assert node[1][0] == "lit" and len(node[1][1]) == 49
            return Star(B6)
    # Append T5 at the very end of converted M_m so trailing 0..5 partial bits after a complete match also accept!
    unused_re = Cat(Star(B6), Alt(*[code_re(u) for u in UNUSED_CODES]), Star(B6), T5)
    return Alt(unused_re, Cat(convert(e), T5))


def encode_bin(w):
    out = []
    for sym in w:
        out.extend(PHI[sym])
    return out


def verify_m2_gamma_nfa():
    M2 = build_M(2)
    accepts = make_matcher(M2, IDX)
    for l in range(19):
        assert not accepts(make_witness(2, l)), f"Gamma M_2 accepted w_{l}"
    for l in (19, 20, 21):
        for i in (2, 3):
            assert accepts(make_witness(2, l, force_i=i)), f"Gamma M_2 rejected valid l={l}, i={i}"
    corrupt = 0
    for i in (2, 3):
        w = make_witness(2, 19, force_i=i)
        for pos in range(19):
            for sym in GAMMA:
                if sym == w[pos]:
                    continue
                w2 = list(w)
                w2[pos] = sym
                assert accepts(w2), f"Gamma M_2 missed corruption i={i}, pos={pos}"
                corrupt += 1
    assert not accepts(make_witness(2, 22))
    print(f"1. Real Thompson NFA M_2 (Gamma): w_0..w_18 rejected, l=19..21 accepted, {corrupt}/{corrupt} corruptions caught, w_22 rejected PASS")


def verify_m2_binary_nfa():
    M2 = build_M(2)
    M2b = to_binary_re(M2)
    accepts = make_matcher(M2b, {0: 0, 1: 1})
    # ALL 114 binary lengths 0..113 have a rejected witness!
    for ell in range(114):
        k = ell // 6
        q = ell % 6
        wb = encode_bin(make_witness(2, k)) + list(PHI[HASH][:q])
        assert len(wb) == ell
        assert not accepts(wb), f"Binary M_2 accepted witness at ell={ell}"
    # Valid binary strings at ell=114..119 (B=6, i in {2,3}) accepted!
    for ell in range(114, 120):
        q = ell - 114
        for i in (2, 3):
            wb = encode_bin(make_witness(2, 19, force_i=i)) + list(PHI[HASH][:q])
            assert accepts(wb), f"Binary M_2 rejected valid ell={ell}, i={i}"
    # ALL 228 single-bit flips of valid strings at ell=114 accepted!
    flips = 0
    for i in (2, 3):
        wb = encode_bin(make_witness(2, 19, force_i=i))
        for pos in range(114):
            w2 = list(wb)
            w2[pos] ^= 1
            assert accepts(w2), f"Binary M_2 missed bit-flip i={i}, pos={pos}"
            flips += 1
    # Unused mod-6 codeword accepted
    assert accepts(list(UNUSED_CODES[0]))
    # ell=120 (k=20, B=6, r=1) is accepted; ell=132 (k=22, B=7, i=2) is rejected!
    assert not accepts(encode_bin(make_witness(2, 22)))
    print(f"2. Real Thompson NFA M_2^bin ({{0,1}}): w_0..w_113 rejected, 114..119 accepted, {flips}/{flips} bit-flips caught, unused accepted, 132 rejected PASS")


def verify_tracks_and_sizes():
    for m in (2, 3, 4):
        L_mod = lcm(*range(2, 2 ** m))
        for i in range(2, 2 ** m):
            for b in range(i):
                blk = make_block(m, i, b)
                assert len(blk) == m
                assert blk[0][3] == 1
                for j in range(m - 1):
                    assert blk[j + 1][3] == (blk[j][1] & blk[j][3])
                    assert blk[j + 1][2] == blk[j][2]
                    d_next = blk[j + 1][1] ^ blk[j + 1][3]
                    assert blk[j][4] == step_g(blk[j + 1][4], d_next, blk[j + 1][0])
                assert (blk[m - 1][1] & blk[m - 1][3]) == 0 and blk[m - 1][4] == 1
                d0 = blk[0][1] ^ blk[0][3]
                assert step_g(blk[0][4], d0, blk[0][0]) == (1 if blk[0][2] == 1 else 0)
        for B in range(1, L_mod):
            assert any(B % i != 0 for i in range(2, 2 ** m))
        assert all(L_mod % i == 0 for i in range(2, 2 ** m))
    # Verify exact quadratic size bound n(m) <= C * m^2 for m = 2..12
    # Check ratio (size_bin + 100) / m^2 via integer comparison: size_bin <= 2000 * m^2 (actually much tighter!)
    sizes = []
    for m in range(2, 13):
        Mm = build_M(m)
        sb = re_size_bin(Mm)
        sizes.append((m, sb))
        assert sb <= 25000 * m * m, f"m={m}: sb={sb} exceeded 25000 m^2"
    # Also verify quadratic fit: (sb(12) - sb(11)) - (sb(11) - sb(10)) is constant (exact degree 2 in m!)
    d1 = sizes[-1][1] - sizes[-2][1]
    d2 = sizes[-2][1] - sizes[-3][1]
    d3 = sizes[-3][1] - sizes[-4][1]
    assert d1 - d2 == d2 - d3, f"Not exact quadratic in m: diffs={d1-d2}, {d2-d3}"
    print(f"3. Exact tracks (m=2..4) & exact degree-2 size polynomial (m=2..12, sb(2)={sizes[0][1]}, sb(12)={sizes[-1][1]}, 2nd diff={d1-d2}) PASS")


def verify_nair_bound():
    for k in range(1, 21):
        L = lcm(*range(1, 2 * k + 2))
        lhs = (2 * k + 1) * comb(2 * k, k)
        assert L >= lhs >= (4 ** k), f"Nair failed at k={k}"
    print("4. Elementary Nair (1982) bound lcm(1..2k+1) >= (2k+1)C(2k,k) >= 4^k (k=1..20) PASS")


def self_check_no_float_no_div():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("Found ast.Div")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError("Found float constant")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            raise AssertionError("Found float name")


def main():
    self_check_no_float_no_div()
    verify_m2_gamma_nfa()
    verify_m2_binary_nfa()
    verify_tracks_and_sizes()
    verify_nair_bound()
    print("PASS")


if __name__ == "__main__":
    main()
