"""Exact-arithmetic verification for targets/lautemann-1998-qgrpun-bc-cfl/PROOF.md.

Pure Python stdlib, zero floating-point arithmetic. Prints PASS/FAIL and exits 0 iff all checks pass.
"""
from itertools import product
import random
import sys


# ---------------------------------------------------------------------------
# 1. Exact verification of the 6-element groupoid G1 (Lemma 1)
# ---------------------------------------------------------------------------

G1_ELEMS = ("a", "b", "e", "p", "q", "bot")
G1_MULT = {(x, y): "bot" for x in G1_ELEMS for y in G1_ELEMS}
for _x in G1_ELEMS:
    G1_MULT[("e", _x)] = _x
    G1_MULT[(_x, "e")] = _x
G1_MULT[("a", "b")] = "p"
G1_MULT[("p", "b")] = "q"
G1_MULT[("a", "q")] = "p"

G2_ELEMS = ("1", "0")
G2_MULT = {
    ("0", "0"): "0",
    ("0", "1"): "1",
    ("1", "0"): "1",
    ("1", "1"): "0",
}


def groupoid_val(word, mult):
    """Exact CYK-style evaluation returning set of all elements reachable by parenthesizing word."""
    n = len(word)
    assert n >= 1
    dp = [[set() for _ in range(n + 1)] for _ in range(n)]
    for i in range(n):
        dp[i][i + 1].add(word[i])
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length
            cell = dp[i][j]
            for mid in range(i + 1, j):
                left_set = dp[i][mid]
                right_set = dp[mid][j]
                for lx in left_set:
                    for rx in right_set:
                        cell.add(mult[(lx, rx)])
    return dp[0][n]


def check_groupoid_g1():
    # (a) All 5 inductive properties on {a, b}^+ up to length 10
    ab_checked = 0
    for L in range(1, 11):
        for tup in product(("a", "b"), repeat=L):
            vals = groupoid_val(tup, G1_MULT)
            s = "".join(tup)
            assert "e" not in vals, f"e unexpectedly in val({s})"
            assert ("a" in vals) == (s == "a"), f"a mismatch on {s}"
            assert ("b" in vals) == (s == "b"), f"b mismatch on {s}"
            is_akbk = (L % 2 == 0) and (s == "a" * (L // 2) + "b" * (L // 2))
            is_akbk1 = (L >= 3) and (L % 2 == 1) and (s == "a" * ((L - 1) // 2) + "b" * ((L + 1) // 2))
            assert ("p" in vals) == is_akbk, f"p mismatch on {s}: {vals}"
            assert ("q" in vals) == is_akbk1, f"q mismatch on {s}: {vals}"
            ab_checked += 1

    # (b) Full Lemma 1 on {a, b, e}^+ up to length 8 (9,840 words)
    abe_checked = 0
    for L in range(1, 9):
        for tup in product(("a", "b", "e"), repeat=L):
            vals = groupoid_val(tup, G1_MULT)
            proj = "".join(ch for ch in tup if ch != "e")
            if len(proj) == 0:
                assert vals == {"e"}, f"e+ mismatch on {tup}: {vals}"
            else:
                expected_p = (
                    len(proj) >= 2
                    and len(proj) % 2 == 0
                    and proj == "a" * (len(proj) // 2) + "b" * (len(proj) // 2)
                )
                assert ("p" in vals) == expected_p, f"Lemma 1 mismatch on {tup}: {vals}"
            abe_checked += 1

    print(f"[OK] Lemma 1 (G1): {ab_checked} words in {{a,b}}^+ (len<=10) and {abe_checked} words in {{a,b,e}}^+ (len<=8)")


# ---------------------------------------------------------------------------
# 2. Direct evaluation of the exact FO(QGrp^{un}) sentence Phi_xor (Theorem 1)
# ---------------------------------------------------------------------------

def in_l_xor(w):
    """Ground-truth membership in L_xor."""
    if w.count("$") != 1:
        return False
    x, y = w.split("$")
    if len(x) == 0 or len(x) != len(y):
        return False
    if any(ch not in ("0", "1") for ch in x + y):
        return False
    ip = sum(1 for a, b in zip(x, y) if a == "1" and b == "1")
    return (ip % 2) == 1


def eval_phi_xor(w):
    """Exact semantics of Phi_xor from PROOF.md Section 2.2 on 1-indexed word w."""
    n = len(w)
    assert n >= 1
    positions = range(1, n + 1)
    min_pos = 1
    max_pos = n

    def P0(z):
        return w[z - 1] == "0"

    def P1(z):
        return w[z - 1] == "1"

    def P_dollar(z):
        return w[z - 1] == "$"

    def same_offset(i, j, d):
        # Q_{W({p}, G1)}^{un} z [z <= i, d < z and z <= j, z = z, false, false]
        emitted = []
        for z in positions:
            if z <= i:
                emitted.append("a")
            elif d < z and z <= j:
                emitted.append("b")
            elif z == z:
                emitted.append("e")
            elif False:
                emitted.append("p")
            elif False:
                emitted.append("q")
            else:
                emitted.append("bot")
        return "p" in groupoid_val(tuple(emitted), G1_MULT)

    def psi_fmt(d):
        return (
            P_dollar(d)
            and all(P_dollar(z) == (z == d) for z in positions)
            and all((z == d) or P0(z) or P1(z) for z in positions)
        )

    def pred(i0, d):
        return (i0 < d) and not any(i0 < z < d for z in positions)

    def psi_match(i, d):
        return (
            (i < d)
            and P1(i)
            and any((d < j) and P1(j) and same_offset(i, j, d) for j in positions)
        )

    def psi_odd(d):
        # Q_{W({1}, G2)}^{un} i [psi_match(i; d)] over ordered alphabet (1, 0)
        emitted = tuple("1" if psi_match(i, d) else "0" for i in positions)
        return "1" in groupoid_val(emitted, G2_MULT)

    for d in positions:
        if (
            psi_fmt(d)
            and (min_pos < d)
            and (d < max_pos)
            and any(pred(i0, d) and same_offset(i0, max_pos, d) for i0 in positions)
            and psi_odd(d)
        ):
            return True
    return False


def check_theorem_1():
    checked_all = 0
    for L in range(1, 8):
        for tup in product(("0", "1", "$"), repeat=L):
            w = "".join(tup)
            got = eval_phi_xor(w)
            exp = in_l_xor(w)
            assert got == exp, f"Phi_xor mismatch on {w!r}: got={got}, exp={exp}"
            checked_all += 1

    # Also check all 256 balanced length-9 words (m = 4)
    checked_m4 = 0
    for x_tup in product(("0", "1"), repeat=4):
        for y_tup in product(("0", "1"), repeat=4):
            w = "".join(x_tup) + "$" + "".join(y_tup)
            assert eval_phi_xor(w) == in_l_xor(w), f"Phi_xor mismatch on m=4 word {w!r}"
            checked_m4 += 1

    # Targeted edge cases
    edge_cases = [
        "$", "0$", "$1", "000", "0$0$0", "11$1", "1$11",
        "101$10", "10$101", "1111$1111", "1111$1110", "10101$10101",
    ]
    for w in edge_cases:
        assert eval_phi_xor(w) == in_l_xor(w), f"Phi_xor mismatch on edge case {w!r}"

    print(
        f"[OK] Theorem 1 (Phi_xor): {checked_all} words in {{0,1,$}}^+ (len<=7), "
        f"{checked_m4} balanced words (m=4), and {len(edge_cases)} edge cases"
    )


# ---------------------------------------------------------------------------
# 3. Planar Parse-Tree Separator Lemma (Lemma 2)
# ---------------------------------------------------------------------------

def block_p(x, b, r, d):
    if x == d:
        return r + 1
    assert 1 <= x < d
    return (x - 1) // b + 1


def block_q(y, b, r, d):
    if y == d:
        return 0
    assert d < y <= 2 * r * b + 1
    return (y - d - 1) // b + 1


def region_of_interval(lo, hi, left_rng, right_rng, a, e, n):
    """Return which single region ('left', 'right', 'out') contains [lo, hi], or None."""
    if left_rng[0] <= lo and hi <= left_rng[1]:
        return "left"
    if right_rng[0] <= lo and hi <= right_rng[1]:
        return "right"
    if (1 <= lo and hi <= a - 1) or (e + 1 <= lo and hi <= n):
        return "out"
    return None


def check_separator_geometry():
    """Exhaustively check block-region separation for all valid descriptors across (r, b)."""
    total_desc = 0
    for r in (4, 5):
        for b in (1, 2, 3):
            n = 2 * r * b + 1
            d = r * b + 1
            I_blocks = {j: ((j - 1) * b + 1, j * b) for j in range(1, r + 1)}
            J_blocks = {j: (d + (j - 1) * b + 1, d + j * b) for j in range(1, r + 1)}

            # Case L: 1 <= a < c <= d < e <= n and p(a) <= q(e) < p(c)
            for a in range(1, d):
                pa = block_p(a, b, r, d)
                for c in range(a + 1, d + 1):
                    pc = block_p(c, b, r, d)
                    for e in range(d + 1, n + 1):
                        qe = block_q(e, b, r, d)
                        if pa <= qe < pc:
                            bad = {pa, pc, qe} & set(range(1, r + 1))
                            assert len(bad) <= 3
                            left_rng = (a, c - 1)
                            right_rng = (c, e)
                            for j in range(1, r + 1):
                                if j in bad:
                                    continue
                                reg_I = region_of_interval(*I_blocks[j], left_rng, right_rng, a, e, n)
                                reg_J = region_of_interval(*J_blocks[j], left_rng, right_rng, a, e, n)
                                assert reg_I is not None and reg_J is not None, (
                                    f"Split block on Case L {(r,b,a,c,e,j)}: {reg_I}, {reg_J}"
                                )
                                assert reg_I != reg_J, (
                                    f"Same region on Case L {(r,b,a,c,e,j)}: {reg_I}"
                                )
                            total_desc += 1

            # Case R: 1 <= a < d <= c < e <= n and q(c) < p(a) <= q(e)
            for a in range(1, d):
                pa = block_p(a, b, r, d)
                for c in range(d, n):
                    qc = block_q(c, b, r, d)
                    for e in range(c + 1, n + 1):
                        qe = block_q(e, b, r, d)
                        if qc < pa <= qe:
                            bad = {qc, pa, qe} & set(range(1, r + 1))
                            assert len(bad) <= 3
                            left_rng = (a, c)
                            right_rng = (c + 1, e)
                            for j in range(1, r + 1):
                                if j in bad:
                                    continue
                                reg_I = region_of_interval(*I_blocks[j], left_rng, right_rng, a, e, n)
                                reg_J = region_of_interval(*J_blocks[j], left_rng, right_rng, a, e, n)
                                assert reg_I is not None and reg_J is not None, (
                                    f"Split block on Case R {(r,b,a,c,e,j)}: {reg_I}, {reg_J}"
                                )
                                assert reg_I != reg_J, (
                                    f"Same region on Case R {(r,b,a,c,e,j)}: {reg_I}"
                                )
                            total_desc += 1

    print(f"[OK] Lemma 2 geometry: verified strict region separation on all {total_desc} valid descriptors (r in {{4,5}}, b in {{1,2,3}})")


class CNFGrammar:
    """Chomsky Normal Form grammar over {0, 1, $}."""

    def __init__(self, start, binary_rules, terminal_rules):
        self.start = start
        self.binary_rules = list(binary_rules)  # list of (A, B, C)
        self.terminal_rules = list(terminal_rules)  # list of (A, ch)
        verts = {start}
        for A, B, C in self.binary_rules:
            verts.update((A, B, C))
        for A, _ in self.terminal_rules:
            verts.add(A)
        self.nonterminals = sorted(verts)
        self.by_pair = {}
        for A, B, C in self.binary_rules:
            self.by_pair.setdefault((B, C), []).append(A)
        self.by_term = {}
        for A, ch in self.terminal_rules:
            self.by_term.setdefault(ch, set()).add(A)

    def cyk_table(self, seq):
        """CYK over a sequence whose elements are either terminals ('0','1','$') or a single nonterminal ('NT', A)."""
        n = len(seq)
        dp = [[set() for _ in range(n + 1)] for _ in range(n)]
        for i, tok in enumerate(seq):
            if isinstance(tok, tuple) and tok[0] == "NT":
                dp[i][i + 1].add(tok[1])
            else:
                dp[i][i + 1].update(self.by_term.get(tok, ()))
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length
                cell = dp[i][j]
                for mid in range(i + 1, j):
                    for B in dp[i][mid]:
                        for C in dp[mid][j]:
                            for A in self.by_pair.get((B, C), ()):
                                cell.add(A)
        return dp

    def accepts(self, w):
        dp = self.cyk_table(list(w))
        return self.start in dp[0][len(w)]

    def derives_from(self, nt, substr):
        if len(substr) == 0:
            return False
        dp = self.cyk_table(list(substr))
        return nt in dp[0][len(substr)]

    def derives_context(self, prefix, nt, suffix):
        seq = list(prefix) + [("NT", nt)] + list(suffix)
        dp = self.cyk_table(seq)
        return self.start in dp[0][len(seq)]


def make_test_cnf_grammars():
    # 1. Palindromes around '$': { x $ x^R : x in {0, 1}^+ }
    g_pal = CNFGrammar(
        start="S",
        binary_rules=[
            ("S", "Z", "S0"), ("S0", "S", "Z"), ("S0", "D", "Z"),
            ("S", "O", "S1"), ("S1", "S", "O"), ("S1", "D", "O"),
        ],
        terminal_rules=[("Z", "0"), ("O", "1"), ("D", "$")],
    )

    # 2. Equal Hamming weight around '$': { x $ y : |x|_1 = |y|_1 }
    #    Generate balanced 1's around '$' with arbitrary 0's anywhere!
    #    T -> $ | Z T | T Z | O T1 ; T1 -> T O
    g_eq1 = CNFGrammar(
        start="S",
        binary_rules=[
            ("S", "Z", "S"), ("S", "S", "Z"),
            ("S", "O", "R"), ("R", "S", "O"),
            ("S", "Z", "D"), ("S", "D", "Z"),
            ("R", "D", "O"),
        ],
        terminal_rules=[("Z", "0"), ("O", "1"), ("D", "$"), ("S", "$")],
    )

    # 3. Ambiguous CNF grammar: union of palindromes around '$' and words with x_1 == y_last
    g_amb = CNFGrammar(
        start="S",
        binary_rules=[
            # Branch 1 (palindromes)
            ("S", "Z", "P0"), ("P0", "P", "Z"), ("P0", "D", "Z"),
            ("P", "Z", "P0"), ("P", "O", "P1"),
            ("S", "O", "P1"), ("P1", "P", "O"), ("P1", "D", "O"),
            # Branch 2 (x_1 = y_last, arbitrary middle containing '$')
            ("S", "Z", "M0"), ("M0", "M", "Z"), ("M0", "D", "Z"),
            ("S", "O", "M1"), ("M1", "M", "O"), ("M1", "D", "O"),
            ("M", "B", "M"), ("M", "M", "B"), ("M", "B", "D"), ("M", "D", "B"),
        ],
        terminal_rules=[
            ("Z", "0"), ("O", "1"), ("D", "$"),
            ("B", "0"), ("B", "1"),
        ],
    )
    return [("palindromes", g_pal), ("equal_hamming_weight", g_eq1), ("ambiguous_union", g_amb)]


def check_lemma_2_concrete_grammars():
    """Verify exact union L(G) cap W_{r,b} == union E_tau AND exact slice rectangles."""
    grammars = make_test_cnf_grammars()
    for r, b in ((4, 1), (2, 2)):
        n = 2 * r * b + 1
        d = r * b + 1
        words = []
        for bits in product(("0", "1"), repeat=2 * r * b):
            s = "".join(bits[: r * b]) + "$" + "".join(bits[r * b :])
            words.append(s)

        for name, G in grammars:
            # Ground truth via CYK
            lang_words = {w for w in words if G.accepts(w)}

            # Enumerate all descriptors tau in T
            descriptors = []
            for A, B1, B2 in G.binary_rules:
                # Case L
                for a in range(1, d):
                    pa = block_p(a, b, r, d)
                    for c in range(a + 1, d + 1):
                        pc = block_p(c, b, r, d)
                        for e in range(d + 1, n + 1):
                            qe = block_q(e, b, r, d)
                            if pa <= qe < pc:
                                bad = {pa, pc, qe} & set(range(1, r + 1))
                                descriptors.append(("L", a, c, e, A, B1, B2, (a, c - 1), (c, e), bad))
                # Case R
                for a in range(1, d):
                    pa = block_p(a, b, r, d)
                    for c in range(d, n):
                        qc = block_q(c, b, r, d)
                        for e in range(c + 1, n + 1):
                            qe = block_q(e, b, r, d)
                            if qc < pa <= qe:
                                bad = {qc, pa, qe} & set(range(1, r + 1))
                                descriptors.append(("R", a, c, e, A, B1, B2, (a, c), (c + 1, e), bad))

            V = len(G.nonterminals)
            assert len(descriptors) <= 2 * (V ** 3) * (n ** 3), "Descriptor count bound violated"

            # Precompute CYK tables for all words in W_{r,b} and context caches
            # Memoize derives_from and derives_context for speed
            sub_cache = {}
            ctx_cache = {}

            def derives_sub(nt, sub):
                key = (nt, sub)
                res = sub_cache.get(key)
                if res is None:
                    res = G.derives_from(nt, sub)
                    sub_cache[key] = res
                return res

            def derives_ctx(pref, nt, suff):
                key = (pref, nt, suff)
                res = ctx_cache.get(key)
                if res is None:
                    res = G.derives_context(pref, nt, suff)
                    ctx_cache[key] = res
                return res

            union_E = set()
            nonempty_E = 0
            rect_checks = 0
            for side, a, c, e, A, B1, B2, left_rng, right_rng, bad in descriptors:
                E_tau = []
                l0, l1 = left_rng
                r0, r1 = right_rng
                for w in words:
                    if (
                        derives_sub(B1, w[l0 - 1 : l1])
                        and derives_sub(B2, w[r0 - 1 : r1])
                        and derives_ctx(w[: a - 1], A, w[e:])
                    ):
                        E_tau.append(w)
                if not E_tau:
                    continue
                nonempty_E += 1
                union_E.update(E_tau)

                # Verify Slice Rectangle Property for EVERY j not in bad and EVERY z_{-j}
                for j in range(1, r + 1):
                    if j in bad:
                        continue
                    i_lo = (j - 1) * b
                    i_hi = j * b
                    j_lo = d + (j - 1) * b
                    j_hi = d + j * b
                    slices = {}
                    for w in E_tau:
                        z_key = w[:i_lo] + w[i_hi:j_lo] + w[j_hi:]
                        uj = w[i_lo:i_hi]
                        vj = w[j_lo:j_hi]
                        slices.setdefault(z_key, set()).add((uj, vj))
                    for z_key, pairs in slices.items():
                        A_set = {u for u, _ in pairs}
                        B_set = {v for _, v in pairs}
                        assert len(pairs) == len(A_set) * len(B_set), (
                            f"Non-rectangle slice in {name} (r={r},b={b},tau={(side,a,c,e,A,B1,B2)},j={j})"
                        )
                        rect_checks += 1

            assert union_E == lang_words, (
                f"Exact union mismatch for {name} (r={r},b={b}): "
                f"|L|={len(lang_words)}, |U|={len(union_E)}, "
                f"missing={len(lang_words - union_E)}, extra={len(union_E - lang_words)}"
            )
            print(
                f"[OK] Lemma 2 CNF ({name}, r={r}, b={b}): |L cap W|={len(lang_words)}, "
                f"|T|={len(descriptors)} <= {2 * (V ** 3) * (n ** 3)}, "
                f"nonempty E_tau={nonempty_E}, verified {rect_checks} slices are exact rectangles"
            )


# ---------------------------------------------------------------------------
# 4. Lindsey's Lemma (Lemma 3) and Pure-Integer Threshold Contradiction
# ---------------------------------------------------------------------------

def popcount_and(x, y):
    return (x & y).bit_count() & 1


def check_lindsey():
    # Verify H_b^T H_b = 2^b I for b = 1..5
    for b in range(1, 6):
        size = 1 << b
        H = [[1 if popcount_and(x, y) == 0 else -1 for y in range(size)] for x in range(size)]
        for x in range(size):
            for xp in range(size):
                dot = sum(H[x][y] * H[xp][y] for y in range(size))
                expected = size if x == xp else 0
                assert dot == expected, f"H^T H mismatch at b={b}, ({x},{xp})"

    # Exhaustive squared Lindsey check for b = 1, 2, 3
    for b in (1, 2, 3):
        size = 1 << b
        H = [[1 if popcount_and(x, y) == 0 else -1 for y in range(size)] for x in range(size)]
        num_subsets = 1 << size
        # Precompute row sums H * 1_B for all subsets B
        col_sums = []
        popcnts = [mask.bit_count() for mask in range(num_subsets)]
        for bmask in range(num_subsets):
            vec = [0] * size
            for y in range(size):
                if (bmask >> y) & 1:
                    for x in range(size):
                        vec[x] += H[x][y]
            col_sums.append(vec)
        pairs_checked = 0
        for amask in range(num_subsets):
            card_A = popcnts[amask]
            a_indices = [x for x in range(size) if (amask >> x) & 1]
            for bmask in range(num_subsets):
                vec = col_sums[bmask]
                val = sum(vec[x] for x in a_indices)
                assert val * val <= size * card_A * popcnts[bmask], (
                    f"Lindsey failed at b={b}, A={amask}, B={bmask}"
                )
                pairs_checked += 1
        print(f"[OK] Lemma 3 (Lindsey exhaustive, b={b}): verified all {pairs_checked} subset pairs (exact int)")

    # Deterministic random check for b = 4, 5
    rng = random.Random(20261129)
    for b in (4, 5):
        size = 1 << b
        H = [[1 if popcount_and(x, y) == 0 else -1 for y in range(size)] for x in range(size)]
        for _ in range(500):
            A = [x for x in range(size) if rng.getrandbits(1)]
            B = [y for y in range(size) if rng.getrandbits(1)]
            val = sum(H[x][y] for x in A for y in B)
            assert val * val <= size * len(A) * len(B), f"Lindsey failed at b={b}"
        print(f"[OK] Lemma 3 (Lindsey sampled, b={b}): verified 500 random rectangles (exact int)")


def check_integer_threshold():
    """Verify Step 3 pure-integer arithmetic contradiction in Theorem 2 (zero floats)."""
    # First check 2^m > m for m = 0..200
    for m in range(201):
        assert (1 << m) > m

    # Full exact big-int test at (k=1, V_max=1): b = 186,624, exact 1 << b comparison!
    k, V_max = 1, 1
    r = 3 * k + 1
    C = 8 * k * (V_max ** 3) * ((6 * k + 3) ** 3)
    T = max(6 * k + 2, 4 * (C ** k))
    b = (6 * k + 2) * T
    n = 2 * r * b + 1
    M = 2 * (V_max ** 3) * (n ** 3)
    rhs = 4 * ((4 * k * M) ** k)
    assert n <= (6 * k + 3) * b
    assert 4 * k * M <= C * (b ** 3)
    assert (1 << b) > rhs, "Exact big-int contradiction failed at (k=1, V_max=1)"

    # Exact bit-length verification (still 100% pure int: 2^b > rhs iff b >= rhs.bit_length())
    test_cases = [(1, 1), (1, 5), (2, 1), (2, 3), (3, 4), (5, 10), (10, 20)]
    for k, V_max in test_cases:
        r = 3 * k + 1
        C = 8 * k * (V_max ** 3) * ((6 * k + 3) ** 3)
        T = max(6 * k + 2, 4 * (C ** k))
        b = (6 * k + 2) * T
        n = 2 * r * b + 1
        M = 2 * (V_max ** 3) * (n ** 3)
        rhs = 4 * ((4 * k * M) ** k)
        assert n <= (6 * k + 3) * b
        assert 4 * k * M <= C * (b ** 3)
        assert rhs <= 4 * (C ** k) * (b ** (3 * k))
        # Exact integer check: 2^b > rhs iff b >= rhs.bit_length()
        assert b >= rhs.bit_length(), f"Threshold failed at (k={k}, V_max={V_max})"

    print(
        f"[OK] Theorem 2 Step 3 (pure-integer threshold): exact big-int 2^b > 4(4kM)^k at (1,1) "
        f"and exact bit-length check across {len(test_cases)} parameter pairs"
    )


def main():
    check_groupoid_g1()
    check_theorem_1()
    check_separator_geometry()
    check_lemma_2_concrete_grammars()
    check_lindsey()
    check_integer_threshold()
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
