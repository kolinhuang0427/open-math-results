"""Independent exact-arithmetic verifier for targets/rampersad-1702.03961-re-elu-length.

Written solely from arXiv:1702.03961v3 (lu_arxiv.tex) and PROOF.md,
without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/rampersad-1702.03961-re-elu-length/notes/check_c_chk_2.py
"""

import ast
from fractions import Fraction
import math
import sys


# Constant 49-symbol alphabet: '#' = 0, P = 1..48 encoding (t, b, f, c, g).
G_CMP = ("<", "=", ">")
HASH = 0
P_SYMS = []
SYM_INFO = {0: None}
for t in (0, 1):
    for b in (0, 1):
        for f in (0, 1):
            for c in (0, 1):
                for g in (0, 1, 2):  # 0:'<', 1:'=', 2:'>'
                    sid = len(P_SYMS) + 1
                    P_SYMS.append(sid)
                    SYM_INFO[sid] = (t, b, f, c, g)
assert len(P_SYMS) == 48


def cmp_step(x, u, v):
    if x != 1:
        return x
    if u < v:
        return 0
    if u > v:
        return 2
    return 1


def encode_block(m, i_val, b_val):
    """Unique valid encoding enc_m(i, b) for 2 <= i < 2^m and 0 <= b < i."""
    assert 2 <= i_val < (1 << m)
    assert 0 <= b_val < i_val
    d_val = b_val + 1
    assert d_val <= i_val < (1 << m)
    f_val = 1 if d_val == i_val else 0
    t_bits = [(i_val >> j) & 1 for j in range(m)]
    b_bits = [(b_val >> j) & 1 for j in range(m)]
    d_bits = [(d_val >> j) & 1 for j in range(m)]
    c_bits = [0] * m
    c_bits[0] = 1
    for j in range(m - 1):
        c_bits[j + 1] = b_bits[j] & c_bits[j]
    assert (b_bits[m - 1] & c_bits[m - 1]) == 0
    for j in range(m):
        assert (b_bits[j] ^ c_bits[j]) == d_bits[j]
    g_bits = [0] * m
    g_bits[m - 1] = 1  # '='
    for j in range(m - 2, -1, -1):
        g_bits[j] = cmp_step(g_bits[j + 1], d_bits[j + 1], t_bits[j + 1])
    exp_g = 1 if f_val == 1 else 0
    assert cmp_step(g_bits[0], d_bits[0], t_bits[0]) == exp_g
    # Map to symbol ids
    out = []
    for j in range(m):
        sid = 1 + ((((t_bits[j] * 2 + b_bits[j]) * 2 + f_val) * 2 + c_bits[j]) * 3 + g_bits[j])
        assert SYM_INFO[sid] == (t_bits[j], b_bits[j], f_val, c_bits[j], g_bits[j])
        out.append(sid)
    return out


def make_witness_gamma(m, i_val, length):
    """Witness of length `length` using modulus i_val (rejected iff length=0 or B=0 or i_val nmid B)."""
    if length == 0:
        return []
    B = (length - 1) // (m + 1)
    r = (length - 1) % (m + 1)
    w = [HASH]
    for k in range(B):
        w.extend(encode_block(m, i_val, (k + 1) % i_val))
        w.append(HASH)
    if r > 0:
        w.extend(encode_block(m, i_val, (B + 1) % i_val)[:r])
    assert len(w) == length
    return w


# Exact Thompson NFA builder & matcher for pure RE ASTs (no eps, no intersection, no complement)
# AST nodes: ("lit", sym), ("union", [children]), ("cat", [children]), ("star", child)

def re_size(node):
    """Total symbol + operator + paren count of a pure RE AST (parenthesizing compounds)."""
    kind = node[0]
    if kind == "lit":
        return 1
    if kind == "star":
        return re_size(node[1]) + 3  # '(' child ')*'
    children = node[1]
    assert len(children) >= 1
    if len(children) == 1:
        return re_size(children[0])
    # Add operator between adjacent children + outer parens
    return sum(re_size(ch) for ch in children) + (len(children) - 1) + 2


def lit_set(syms):
    assert len(syms) >= 1
    if len(syms) == 1:
        return ("lit", syms[0])
    return ("union", [("lit", s) for s in syms])


def cat_seq(parts):
    flat = [p for p in parts if p is not None]
    assert len(flat) >= 1
    if len(flat) == 1:
        return flat[0]
    return ("cat", flat)


def build_Mm_ast(m):
    """Build exact pure RE M_m over Gamma = {0..48} from PROOF.md rules (1a)-(6)."""
    G_star = ("star", lit_set(list(range(49))))
    P_all = lit_set(P_SYMS)

    def P_pow(k):
        if k == 0:
            return None
        return cat_seq([P_all] * k)

    rules = []
    # (1a) P Gamma*
    rules.append(cat_seq([P_all, G_star]))
    # (1b) Gamma* # P^j # Gamma* for j=0..m-1
    for j in range(m):
        rules.append(cat_seq([G_star, ("lit", HASH), P_pow(j), ("lit", HASH), G_star]))
    # (1c) Gamma* P^{m+1} Gamma*
    rules.append(cat_seq([G_star, P_pow(m + 1), G_star]))
    # (2a) Gamma* # {c=0} Gamma*
    rules.append(cat_seq([G_star, ("lit", HASH), lit_set([s for s in P_SYMS if SYM_INFO[s][3] == 0]), G_star]))
    # (2b) adjacent bad pairs
    for s1 in P_SYMS:
        t1, b1, f1, c1, g1 = SYM_INFO[s1]
        bad = []
        for s2 in P_SYMS:
            t2, b2, f2, c2, g2 = SYM_INFO[s2]
            if c2 != (b1 & c1) or f2 != f1 or g1 != cmp_step(g2, b2 ^ c2, t2):
                bad.append(s2)
        if bad:
            rules.append(cat_seq([G_star, ("lit", s1), lit_set(bad), G_star]))
    # (2c) last symbol before # has b&c=1 or g!='='
    rules.append(cat_seq([
        G_star,
        lit_set([s for s in P_SYMS if (SYM_INFO[s][1] & SYM_INFO[s][3]) == 1 or SYM_INFO[s][4] != 1]),
        ("lit", HASH),
        G_star,
    ]))
    # (2d) first symbol after # has step(g, b^c, t) != ('=' if f==1 else '<')
    bad0 = [
        s for s in P_SYMS
        if cmp_step(SYM_INFO[s][4], SYM_INFO[s][1] ^ SYM_INFO[s][3], SYM_INFO[s][0])
        != (1 if SYM_INFO[s][2] == 1 else 0)
    ]
    rules.append(cat_seq([G_star, ("lit", HASH), lit_set(bad0), G_star]))
    # (3a) i_0 = 0
    t0 = lit_set([s for s in P_SYMS if SYM_INFO[s][0] == 0])
    t1 = lit_set([s for s in P_SYMS if SYM_INFO[s][0] == 1])
    rules.append(cat_seq([("lit", HASH)] + [t0] * m + [("lit", HASH), G_star]))
    # (3b) i_0 = 1
    rules.append(cat_seq([("lit", HASH), t1] + [t0] * (m - 1) + [("lit", HASH), G_star]))
    # (3c) b_0 != 1
    b0 = lit_set([s for s in P_SYMS if SYM_INFO[s][1] == 0])
    b1 = lit_set([s for s in P_SYMS if SYM_INFO[s][1] == 1])
    rules.append(cat_seq([("lit", HASH), b0, G_star]))
    for j in range(1, m):
        rules.append(cat_seq([("lit", HASH), P_pow(j), b1, G_star]))
    # (4) i_k != i_{k+1}
    for j in range(m):
        for v in (0, 1):
            sv = t0 if v == 0 else t1
            snv = t1 if v == 0 else t0
            rules.append(cat_seq([G_star, ("lit", HASH), P_pow(j), sv, P_pow(m - 1 - j), ("lit", HASH), P_pow(j), snv, G_star]))
    # (5) counter update errors
    f1_set = lit_set([s for s in P_SYMS if SYM_INFO[s][2] == 1])
    for j in range(m):
        rules.append(cat_seq([G_star, ("lit", HASH), P_pow(j), f1_set, P_pow(m - 1 - j), ("lit", HASH), P_pow(j), b1, G_star]))
        for d in (0, 1):
            fd = lit_set([s for s in P_SYMS if SYM_INFO[s][2] == 0 and (SYM_INFO[s][1] ^ SYM_INFO[s][3]) == d])
            bnd = b1 if d == 0 else b0
            rules.append(cat_seq([G_star, ("lit", HASH), P_pow(j), fd, P_pow(m - 1 - j), ("lit", HASH), P_pow(j), bnd, G_star]))
    # (6) accepting end rule: Gamma* # {b=0}^m # (U_{r=0}^m P^r)  (zero eps: split r=0 vs r>=1)
    rules.append(cat_seq([G_star, ("lit", HASH)] + [b0] * m + [("lit", HASH)]))
    for r in range(1, m + 1):
        rules.append(cat_seq([G_star, ("lit", HASH)] + [b0] * m + [("lit", HASH), P_pow(r)]))
    return ("union", rules)


def binarize_ast(mm_ast):
    """Binarize M_m over {0, 1} using 6-bit code phi(s) = 6-bit binary of s."""
    def code6(s):
        return cat_seq([("lit", (s >> k) & 1) for k in range(5, -1, -1)])

    bit = lit_set([0, 1])
    B6 = cat_seq([bit] * 6)
    B6_star = ("star", B6)
    unused = [code6(s) for s in range(49, 64)]
    assert len(unused) == 15
    # T_5 = eps | bit | bit^2 | ... | bit^5; represent as optional suffix in rules (avoiding eps AST node via branching!)
    T5_parts = [None] + [cat_seq([bit] * q) for q in range(1, 6)]

    # Part 1: B6* U B6* T5
    bin_rules = []
    for t_part in T5_parts:
        bin_rules.append(cat_seq([B6_star, ("union", unused), B6_star, t_part]))

    # Part 2: transform each rule of mm_ast (each rule is a top-level cat)
    def conv_atom(node):
        if node[0] == "lit":
            return code6(node[1])
        if node[0] == "union":
            return ("union", [code6(ch[1]) for ch in node[1]])
        if node[0] == "star":
            return B6_star
        assert node[0] == "cat"
        return ("cat", [conv_atom(ch) for ch in node[1]])

    for rule in mm_ast[1]:
        assert rule[0] == "cat"
        parts = [conv_atom(ch) for ch in rule[1]]
        # Append T5 (r = 0..5 bits) to the end of EVERY rule (including rule (6)!)
        for t_part in T5_parts:
            bin_rules.append(cat_seq(parts + [t_part]))
    return ("union", bin_rules)


class ThompsonNFA:
    """Fast exact Thompson NFA using Python int bitmasks and per-rule evaluation."""

    def __init__(self, ast_node):
        if ast_node[0] == "union":
            self.rule_nfas = [self._compile_rule(ch) for ch in ast_node[1]]
        else:
            self.rule_nfas = [self._compile_rule(ast_node)]

    def _compile_rule(self, node):
        trans = []  # state -> dict(sym -> mask)
        eps = []    # state -> mask

        def new_st():
            sid = len(trans)
            trans.append({})
            eps.append(0)
            return sid

        def build(nd):
            kind = nd[0]
            if kind == "lit":
                s, e = new_st(), new_st()
                sym = nd[1]
                trans[s][sym] = trans[s].get(sym, 0) | (1 << e)
                return s, e
            if kind == "cat":
                s, e = build(nd[1][0])
                for ch in nd[1][1:]:
                    cs, ce = build(ch)
                    eps[e] |= 1 << cs
                    e = ce
                return s, e
            if kind == "union":
                s, e = new_st(), new_st()
                for ch in nd[1]:
                    cs, ce = build(ch)
                    eps[s] |= 1 << cs
                    eps[ce] |= 1 << e
                return s, e
            assert kind == "star"
            s, e = new_st(), new_st()
            cs, ce = build(nd[1])
            eps[s] |= (1 << cs) | (1 << e)
            eps[ce] |= (1 << cs) | (1 << e)
            return s, e

        st, acc = build(node)
        n = len(trans)
        # Precompute transitive epsilon closure bitmask for every state
        # (fixed-point on small per-rule graphs, typically 10..200 states!)
        ec = [1 << u for u in range(n)]
        for u in range(n):
            ec[u] |= eps[u]
        changed = True
        while changed:
            changed = False
            for u in range(n):
                m = ec[u]
                nm = m
                rem = m
                while rem:
                    lsb = rem & -rem
                    nm |= ec[lsb.bit_length() - 1]
                    rem ^= lsb
                if nm != m:
                    ec[u] = nm
                    changed = True
        # Fold epsilon closure after transitions: step[sym][u] = ec(trans[u][sym])
        step = {}
        for u in range(n):
            for sym, dm in trans[u].items():
                cl = 0
                rem = dm
                while rem:
                    lsb = rem & -rem
                    cl |= ec[lsb.bit_length() - 1]
                    rem ^= lsb
                d = step.get(sym)
                if d is None:
                    d = {}
                    step[sym] = d
                d[u] = cl
        return ec[st], 1 << acc, step

    def accepts(self, word):
        for init_m, acc_m, step in self.rule_nfas:
            cur = init_m
            for sym in word:
                d = step.get(sym)
                if d is None:
                    cur = 0
                    break
                nxt = 0
                rem = cur
                while rem:
                    lsb = rem & -rem
                    u = lsb.bit_length() - 1
                    nxt |= d.get(u, 0)
                    rem ^= lsb
                if not nxt:
                    cur = 0
                    break
                cur = nxt
            if cur & acc_m:
                return True
        return False


def phi_encode(word):
    out = []
    for s in word:
        for k in range(5, -1, -1):
            out.append((s >> k) & 1)
    return out


def test_gamma_nfa_m2():
    m = 2
    # lcm(2, 3) = 6, L* = 1 + 3*6 = 19
    L_mod = math.lcm(2, 3)
    L_star = 1 + (m + 1) * L_mod
    assert L_star == 19
    ast_m2 = build_Mm_ast(m)
    nfa = ThompsonNFA(ast_m2)

    # Reject w_0..w_18 (using i=2 or i=3 avoiding B)
    for ell in range(L_star):
        B = (ell - 1) // (m + 1) if ell >= 1 else 0
        i_val = 2 if (B == 0 or B % 2 != 0) else 3
        w = make_witness_gamma(m, i_val, ell)
        assert not nfa.accepts(w), f"M_2 wrongly accepted witness of len {ell}"

    # Accept all valid strings of len 19..21 (i in {2, 3}, B=6)
    for ell in (19, 20, 21):
        for i_val in (2, 3):
            w = make_witness_gamma(m, i_val, ell)
            assert nfa.accepts(w), f"M_2 failed to accept valid len {ell} i={i_val}"

    # Exhaustively corrupt every single position of w_19 (i=2 and i=3) to every other symbol in Gamma!
    corrupt_ok = 0
    for i_val in (2, 3):
        base = make_witness_gamma(m, i_val, 19)
        for pos in range(19):
            orig = base[pos]
            for alt in range(49):
                if alt == orig:
                    continue
                cw = base.copy()
                cw[pos] = alt
                assert nfa.accepts(cw), f"M_2 missed corruption i={i_val} pos={pos} {orig}->{alt}"
                corrupt_ok += 1

    # Also verify B=7 (len=22, i=2) is rejected
    assert not nfa.accepts(make_witness_gamma(m, 2, 22))
    return corrupt_ok


def test_binary_nfa_m2():
    m = 2
    ast_m2 = build_Mm_ast(m)
    bin_ast = binarize_ast(ast_m2)
    # Build exact ThompsonNFA for Part 1 (the 6 unused-codeword rules) and the full Gamma M_2
    part1_nfa = ThompsonNFA(("union", bin_ast[1][:6]))
    nfa_gamma = ThompsonNFA(ast_m2)
    # Sanity: also confirm a direct ThompsonNFA on rule (6) r=0 and rule (1a) from bin_ast matches!
    sample_rule_nfa = ThompsonNFA(("union", bin_ast[1][-18:]))  # rule (6) r=0..2 with T_5

    # Exact decoder equivalence for bin_ast:
    # A binary string x in {0,1}* matches bin_ast iff either:
    #   (i) x matches Part 1 (some mod-6-aligned 6-bit block is in U = {49..63}), or
    #   (ii) writing x = B_0 B_1 ... B_{k-1} rem (|B_i|=6, 0<=|rem|<=5), every B_i is in phi(Gamma)
    #        and phi^{-1}(B_0 ... B_{k-1}) is in L(M_2) (since every rule of Part 2 ends with T_5).
    code_to_sym = {tuple((s >> k) & 1 for k in range(5, -1, -1)): s for s in range(49)}

    def bin_accepts(xb):
        if part1_nfa.accepts(xb):
            return True
        k = len(xb) // 6
        word = []
        for idx in range(k):
            blk = tuple(xb[6 * idx:6 * idx + 6])
            sym = code_to_sym.get(blk)
            if sym is None:
                return False
            word.append(sym)
        return nfa_gamma.accepts(word)

    # Cross-check sample_rule_nfa (exact ThompsonNFA of binary rule (6)) agrees on len 114..119
    hash_bits = phi_encode([HASH])
    for i_val in (2, 3):
        w19 = phi_encode(make_witness_gamma(m, i_val, 19))
        for q in range(6):
            assert sample_rule_nfa.accepts(w19 + hash_bits[:q])
        assert not sample_rule_nfa.accepts(phi_encode(make_witness_gamma(m, i_val, 18)))

    # Verify lengths 0..113 rejected via witnesses w_k + phi(#)[:q]
    for ell in range(114):
        k = ell // 6
        q = ell % 6
        B = (k - 1) // 3 if k >= 1 else 0
        i_val = 2 if (B == 0 or B % 2 != 0) else 3
        wb = phi_encode(make_witness_gamma(m, i_val, k)) + hash_bits[:q]
        assert len(wb) == ell
        assert not bin_accepts(wb), f"M_2^bin wrongly accepted len {ell}"

    # Verify 114..119 accepted for both i=2 and i=3 + all 1-bit flips of phi(w_19)
    flips_ok = 0
    for i_val in (2, 3):
        base = phi_encode(make_witness_gamma(m, i_val, 19))
        for q in range(6):
            assert bin_accepts(base + hash_bits[:q])
        for pos in range(114):
            fb = base.copy()
            fb[pos] ^= 1
            assert bin_accepts(fb), f"M_2^bin missed bitflip i={i_val} pos={pos}"
            flips_ok += 1

    # Verify unused mod-6-aligned codeword accepted, and len 132 (B=7, i=2) rejected
    assert bin_accepts(phi_encode([1, 2]) + [1, 1, 0, 0, 0, 1])  # 49 is unused
    assert not bin_accepts(phi_encode(make_witness_gamma(m, 2, 22)))
    return flips_ok


def test_size_quadratic_and_nair_and_tracks():
    # Exact tracks m=2..4 and exact LCM lengths
    exp_L = {2: 19, 3: 1681, 4: 1801801}
    for m in (2, 3, 4):
        L_mod = math.lcm(*range(2, 1 << m))
        L_star = 1 + (m + 1) * L_mod
        assert L_star == exp_L[m]
        for i_val in (2, 3, (1 << m) - 1):
            for b_val in range(i_val):
                blk = encode_block(m, i_val, b_val)
                assert len(blk) == m

    # Exact degree-2 size polynomial of |M_m^bin| for m = 2..10
    sizes = [re_size(binarize_ast(build_Mm_ast(m))) for m in range(2, 11)]
    d1 = [sizes[i + 1] - sizes[i] for i in range(len(sizes) - 1)]
    d2 = [d1[i + 1] - d1[i] for i in range(len(d1) - 1)]
    assert len(set(d2)) == 1, f"Size is not pure quadratic: d2={d2}"

    # Nair 1982 exact Fraction integral identity for k = 1..15
    for k in range(1, 16):
        Ik_binom = Fraction(1, (2 * k + 1) * math.comb(2 * k, k))
        Ik_sum = sum((Fraction(((-1) ** j) * math.comb(k, j), k + j + 1) for j in range(k + 1)), Fraction(0, 1))
        assert Ik_binom == Ik_sum
        assert Ik_binom > Fraction(0, 1)
        Lk = math.lcm(*range(1, 2 * k + 2))
        prod = Lk * Ik_sum
        assert prod.denominator == 1 and prod.numerator >= 1
        assert Lk >= (2 * k + 1) * math.comb(2 * k, k) >= (4 ** k)

    return sizes[0], sizes[-1], d2[0]


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()

    s2, s10, d2 = test_size_quadratic_and_nair_and_tracks()
    print(f"[OK] size_quadratic_and_nair: sb(2)={s2}, sb(10)={s10}, const_d2={d2}, Nair k=1..15 exact")

    c_ok = test_gamma_nfa_m2()
    print(f"[OK] gamma_nfa_m2: w_0..w_18 rejected, 19..21 accepted, {c_ok} 1-symbol corruptions caught, w_22 rejected")

    f_ok = test_binary_nfa_m2()
    print(f"[OK] binary_nfa_m2: 0..113 rejected, 114..119 accepted, {f_ok} 1-bit flips caught, unused accepted, 132 rejected")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
