"""Pure-integer verification for the dichotomy on M(u) in ordinary factor order.

Refutes context-freeness of M(u) for |P| >= 2 and every u in P* (Kitaev, Liese,
Remmel, and Sagan, EJC 16(2) (2009), #R22, Section 8.5), and confirms finiteness
for |P| <= 1.

Arithmetic discipline: pure Python integers, strings, tuples, sets, and dicts
only (only `sys` imported). Zero floats, complex, Decimal, Fraction, division,
modulo, exponentiation, pow, round, bitwise ops, shifts, eval, exec, compile,
or __import__.
"""

import sys


def border(w):
    """Return the longest proper border o(w) of a nonempty word w."""
    n = len(w)
    k = n - 1
    while k > 0:
        if w[:k] == w[n - k:]:
            return w[:k]
        k = k - 1
    return ""


def is_flat(w):
    """Return True iff all characters of w are equal."""
    return len(set(w)) <= 1


def neg_one_pow(d):
    """Return (-1)^d for nonnegative integer d without exponentiation or modulo."""
    val = 1
    i = 0
    while i < d:
        val = -val
        i = i + 1
    return val


def mu_bjorner(u, w):
    """Compute mu(u, w) in ordinary factor order via Bjorner's Theorem 7.1."""
    if u not in w:
        return 0
    cur = w
    while True:
        d = len(cur) - len(u)
        if d < 2:
            return neg_one_pow(d)
        o = border(cur)
        inn = cur[1:len(cur) - 1]
        if d == 2:
            if (not is_flat(cur)) and (u == o or u == inn):
                return 1
            return 0
        if (u in o) and (o not in inn):
            cur = o
        else:
            return 0


def mu_direct(u, w, cache):
    """Compute mu(u, w) directly from sum_{u <= c <= w} mu(u, c) = delta(u, w)."""
    if u == w:
        return 1
    if u not in w:
        return 0
    key = (u, w)
    if key in cache:
        return cache[key]
    factors = set()
    n = len(w)
    lu = len(u)
    i = 0
    while i < n:
        j = i + lu
        while j <= n:
            c = w[i:j]
            if c != w and (u in c):
                factors.add(c)
            j = j + 1
        i = i + 1
    total = 0
    for c in factors:
        total = total + mu_direct(u, c, cache)
    val = -total
    cache[key] = val
    return val


def find_all(text, pat):
    """Return sorted list of all starting indices of pat in text."""
    res = []
    lt = len(text)
    lp = len(pat)
    i = 0
    limit = lt - lp
    while i <= limit:
        if text[i:i + lp] == pat:
            res.append(i)
        i = i + 1
    return res


def c_run_lengths(word, c):
    """Return tuple of lengths of all maximal contiguous runs of letter c."""
    runs = []
    cur = 0
    for ch in word:
        if ch == c:
            cur = cur + 1
        else:
            if cur > 0:
                runs.append(cur)
                cur = 0
    if cur > 0:
        runs.append(cur)
    return tuple(runs)


def split_c_edges(word, c):
    """Factor word = c^alpha + Y + c^beta with Y starting/ending outside {c}."""
    n = len(word)
    alpha = 0
    while alpha < n and word[alpha] == c:
        alpha = alpha + 1
    beta = 0
    while beta < n - alpha and word[n - 1 - beta] == c:
        beta = beta + 1
    y = word[alpha:n - beta]
    return alpha, y, beta


def gen_words_exact_len(alphabet, length):
    """Generate all words over alphabet of exact length without bit operations."""
    words = [""]
    step = 0
    while step < length:
        nxt = []
        for w in words:
            for ch in alphabet:
                nxt.append(w + ch)
        words = nxt
        step = step + 1
    return words


def build_gadget(u, alphabet):
    """Construct (X, c, d, M, case_id) matching Cases 1-3 of PROOF.md."""
    if u == "":
        a = alphabet[0]
        b = alphabet[1]
        return a + b + a, b, a, 2, 1
    if is_flat(u):
        a = u[0]
        b = alphabet[0] if alphabet[0] != a else alphabet[1]
        x = (a + a) if len(u) == 1 else u
        return x, b, a, 1, 2
    p = u[0]
    q = ""
    for ch in u:
        if ch != p:
            q = ch
            break
    if q == "":
        raise AssertionError("non-flat word must contain a second letter")
    k = len(u) + 1
    x = u + (q * k) + (p * k) + u
    return x, p, q, 1, 3


def make_w(x, c, d, n1, n2, n3, n4):
    """Build w(n1, n2, n3, n4) = X c^n1 d c^n2 X c^n3 d c^n4 X."""
    return x + (c * n1) + d + (c * n2) + x + (c * n3) + d + (c * n4) + x


def check_in_r(word, x, c, d, m):
    """Return (True, (n1, n2, n3, n4)) iff word is in R, else (False, ())."""
    lx = len(x)
    occs = find_all(word, x)
    if len(occs) != 3:
        return False, ()
    if occs[0] != 0 or occs[2] != len(word) - lx:
        return False, ()
    g1 = word[lx:occs[1]]
    g2 = word[occs[1] + lx:occs[2]]
    if g1.count(d) != 1 or g2.count(d) != 1:
        return False, ()
    i1 = g1.index(d)
    i2 = g2.index(d)
    p1 = g1[:i1]
    p2 = g1[i1 + 1:]
    p3 = g2[:i2]
    p4 = g2[i2 + 1:]
    for seg in (p1, p2, p3, p4):
        if len(seg) < m:
            return False, ()
        for ch in seg:
            if ch != c:
                return False, ()
    return True, (len(p1), len(p2), len(p3), len(p4))


def main():
    # 1. Cross-check Bjorner's formula vs defining Mobius recursion.
    cache = {}
    cross_bin = 0
    bin_pats = ("", "a", "b", "aa", "ab", "ba", "aba")
    length = 0
    while length <= 8:
        for w in gen_words_exact_len(("a", "b"), length):
            for u in bin_pats:
                mb = mu_bjorner(u, w)
                md = mu_direct(u, w, cache)
                if mb != md:
                    raise AssertionError(("BIN_MISMATCH", u, w, mb, md))
                cross_bin = cross_bin + 1
        length = length + 1

    cross_tern = 0
    tern_pats = ("", "a", "ab", "ac", "abc")
    length = 0
    while length <= 5:
        for w in gen_words_exact_len(("a", "b", "c"), length):
            for u in tern_pats:
                mb = mu_bjorner(u, w)
                md = mu_direct(u, w, cache)
                if mb != md:
                    raise AssertionError(("TERN_MISMATCH", u, w, mb, md))
                cross_tern = cross_tern + 1
        length = length + 1
    print("CROSS_CHECK_OK", "binary=" + str(cross_bin), "ternary=" + str(cross_tern))

    # 2. Check Theorem 1 Part 1 (|P| = 0 and |P| = 1).
    if mu_direct("", "", cache) != 1:
        raise AssertionError("P_EMPTY_FAIL")
    r = 0
    while r <= 4:
        u = "a" * r
        nonzero = []
        m = 0
        while m <= r + 6:
            w = "a" * m
            val = mu_direct(u, w, cache)
            val_b = mu_bjorner(u, w)
            if val != val_b:
                raise AssertionError(("P1_MISMATCH", u, w, val, val_b))
            if val != 0:
                nonzero.append((w, val))
            m = m + 1
        if nonzero != [(u, 1), (u + "a", -1)]:
            raise AssertionError(("P1_SET_FAIL", u, nonzero))
        r = r + 1
    print("UNARY_CHECK_OK", "r_range=0..4")

    # 3. Check KLRS Theorem 7.3 reference example z = a b^n a b^n a.
    n = 1
    while n <= 5:
        z = "a" + ("b" * n) + "a" + ("b" * n) + "a"
        if mu_bjorner("a", z) != 1:
            raise AssertionError(("THM73_BASE", n))
        if n <= 3 and mu_direct("a", z, cache) != 1:
            raise AssertionError(("THM73_DIRECT", n))
        j = 1
        while j <= 3:
            zp = "a" + ("b" * (n + j)) + "a" + ("b" * n) + "a"
            if mu_bjorner("a", zp) != 0:
                raise AssertionError(("THM73_PUMP", n, j))
            j = j + 1
        n = n + 1
    print("KLRS_THM73_OK", "n_range=1..5")

    # 4. Exhaustively check Lemma 1 hypotheses & conclusions on:
    #    - all binary words u of length 0..6 (127 words)
    #    - all ternary words u of length 0..4 (121 words)
    bin_checked = 0
    bin_w_checked = 0
    length = 0
    while length <= 6:
        for u in gen_words_exact_len(("a", "b"), length):
            x, c, d, m, cid = build_gadget(u, ("a", "b"))
            mu_x = mu_bjorner(u, x)
            if mu_x == 0 or (u not in x):
                raise AssertionError(("H1_FAIL", u, x, mu_x))
            if not any(ch != c for ch in x):
                raise AssertionError(("H3_FAIL", u, x, c))
            if cid == 3:
                marker = (d * (len(u) + 1)) + c
                if find_all(x, marker) != [len(u)]:
                    raise AssertionError(("CLAIM_FAIL", u, x, marker))
                if border(x) != u:
                    raise AssertionError(("BORDER_FAIL", u, x, border(x)))
                if u in x[1:len(x) - 1]:
                    raise AssertionError(("INNER_FAIL", u, x))
            alpha, y, beta = split_c_edges(x, c)
            if y == "" or y[0] == c or y[len(y) - 1] == c:
                raise AssertionError(("Y_SPLIT_FAIL", u, x, c))
            ym = c_run_lengths(y, c)
            lead = (alpha,) if alpha > 0 else ()
            tail = (beta,) if beta > 0 else ()
            vals = (m, m + 1, m + 2)
            for n1 in vals:
                for n2 in vals:
                    for n3 in vals:
                        for n4 in vals:
                            w = make_w(x, c, d, n1, n2, n3, n4)
                            occs = find_all(w, x)
                            exp_occs = [0, len(x) + n1 + 1 + n2, len(w) - len(x)]
                            if occs != exp_occs:
                                raise AssertionError(("H2_FAIL", u, x, (n1, n2, n3, n4), occs))
                            exp_runs = (
                                lead + ym + (beta + n1, n2 + alpha)
                                + ym + (beta + n3, n4 + alpha)
                                + ym + tail
                            )
                            if c_run_lengths(w, c) != exp_runs:
                                raise AssertionError(("RUNS_FAIL", u, (n1, n2, n3, n4)))
                            got = mu_bjorner(u, w)
                            exp = mu_x if (n1 == n3 and n2 == n4) else 0
                            if got != exp:
                                raise AssertionError(("LEMMA1_FAIL", u, (n1, n2, n3, n4), got, exp))
                            bin_w_checked = bin_w_checked + 1
            bin_checked = bin_checked + 1
        length = length + 1

    tern_checked = 0
    tern_w_checked = 0
    length = 0
    while length <= 4:
        for u in gen_words_exact_len(("a", "b", "c"), length):
            x, c, d, m, cid = build_gadget(u, ("a", "b", "c"))
            mu_x = mu_bjorner(u, x)
            if mu_x == 0 or (u not in x):
                raise AssertionError(("TH1_FAIL", u, x, mu_x))
            if not any(ch != c for ch in x):
                raise AssertionError(("TH3_FAIL", u, x, c))
            if cid == 3:
                marker = (d * (len(u) + 1)) + c
                if find_all(x, marker) != [len(u)]:
                    raise AssertionError(("TCLAIM_FAIL", u, x, marker))
                if border(x) != u or (u in x[1:len(x) - 1]):
                    raise AssertionError(("TBORDER_FAIL", u, x))
            vals = (m, m + 1)
            for n1 in vals:
                for n2 in vals:
                    for n3 in vals:
                        for n4 in vals:
                            w = make_w(x, c, d, n1, n2, n3, n4)
                            occs = find_all(w, x)
                            exp_occs = [0, len(x) + n1 + 1 + n2, len(w) - len(x)]
                            if occs != exp_occs:
                                raise AssertionError(("TH2_FAIL", u, (n1, n2, n3, n4)))
                            got = mu_bjorner(u, w)
                            exp = mu_x if (n1 == n3 and n2 == n4) else 0
                            if got != exp:
                                raise AssertionError(("TLEMMA1_FAIL", u, (n1, n2, n3, n4), got, exp))
                            tern_w_checked = tern_w_checked + 1
            tern_checked = tern_checked + 1
        length = length + 1
    print(
        "GADGET_CHECK_OK",
        "binary_u=" + str(bin_checked),
        "binary_w=" + str(bin_w_checked),
        "ternary_u=" + str(tern_checked),
        "ternary_w=" + str(tern_w_checked),
    )

    # 5. Direct Mobius-definition spot checks on representative gadget words
    #    (independent of Bjorner's formula).
    direct_spots = [
        ("", ("a", "b"), (2, 2, 2, 2), -1),
        ("", ("a", "b"), (2, 3, 2, 3), -1),
        ("", ("a", "b"), (2, 3, 3, 2), 0),
        ("a", ("a", "b"), (1, 1, 1, 1), -1),
        ("a", ("a", "b"), (1, 2, 1, 2), -1),
        ("a", ("a", "b"), (1, 2, 2, 1), 0),
        ("a", ("a", "b"), (2, 1, 2, 1), -1),
        ("a", ("a", "b"), (2, 1, 1, 2), 0),
        ("aa", ("a", "b"), (1, 2, 1, 2), 1),
        ("aa", ("a", "b"), (1, 2, 2, 1), 0),
        ("ab", ("a", "b"), (1, 1, 1, 1), 1),
        ("ab", ("a", "b"), (1, 2, 1, 2), 1),
        ("ab", ("a", "b"), (1, 2, 2, 1), 0),
        ("ac", ("a", "b", "c"), (1, 1, 1, 1), 1),
        ("ac", ("a", "b", "c"), (1, 2, 2, 1), 0),
    ]
    for u, alph, tup, exp in direct_spots:
        x, c, d, m, cid = build_gadget(u, alph)
        w = make_w(x, c, d, tup[0], tup[1], tup[2], tup[3])
        got = mu_direct(u, w, cache)
        if got != exp:
            raise AssertionError(("DIRECT_SPOT_FAIL", u, tup, got, exp))
    print("DIRECT_SPOTS_OK", "count=" + str(len(direct_spots)))

    # 6. Exhaustive pumping-lemma check (p = 4, n = p + M) over all valid
    #    factorizations z = r v s x t with |vx| >= 1 and |vsx| <= p.
    p_len = 4
    pump_splits = 0
    pump_pats = [
        ("", ("a", "b")),
        ("a", ("a", "b")),
        ("aa", ("a", "b")),
        ("ab", ("a", "b")),
        ("ba", ("a", "b")),
        ("aba", ("a", "b")),
        ("ac", ("a", "b", "c")),
        ("abc", ("a", "b", "c")),
    ]
    for u, alph in pump_pats:
        x, c, d, m, cid = build_gadget(u, alph)
        n_val = p_len + m
        z = make_w(x, c, d, n_val, n_val, n_val, n_val)
        lz = len(z)
        i = 0
        while i < lz:
            j = i
            j_lim = i + p_len
            if j_lim > lz:
                j_lim = lz
            while j <= j_lim:
                a_idx = i
                while a_idx <= j:
                    b_idx = a_idx
                    while b_idx <= j:
                        v = z[i:a_idx]
                        sx = z[a_idx:b_idx]
                        xp = z[b_idx:j]
                        if len(v) + len(xp) >= 1:
                            zp = z[:i] + v + v + sx + xp + xp + z[j:]
                            ok_r, ns = check_in_r(zp, x, c, d, m)
                            if ok_r and ns[0] == ns[2] and ns[1] == ns[3]:
                                raise AssertionError(("PUMP_ESCAPE", u, i, a_idx, b_idx, j, ns))
                            if ok_r and mu_bjorner(u, zp) != 0:
                                raise AssertionError(("PUMP_MU", u, i, a_idx, b_idx, j, ns))
                            pump_splits = pump_splits + 1
                        b_idx = b_idx + 1
                    a_idx = a_idx + 1
                j = j + 1
            i = i + 1
    print("PUMPING_CHECK_OK", "patterns=" + str(len(pump_pats)), "splits=" + str(pump_splits))

    # 7. Negative mutation: Case 1 with M = 1 breaks (H2) at (1, 1, 1, 1).
    x_bad = "aba"
    w_bad = make_w(x_bad, "b", "a", 1, 1, 1, 1)
    occs_bad = find_all(w_bad, x_bad)
    if len(occs_bad) <= 3:
        raise AssertionError(("MUT_CASE1_EXPECTED_EXTRA_OCC", occs_bad))
    # Negative mutation: Case 3 with swapped p^k q^k for u = "ab" gives mu(u, X) = 0.
    x_swap = "ab" + "aaa" + "bbb" + "ab"
    if mu_bjorner("ab", x_swap) != 0:
        raise AssertionError("MUT_CASE3_SWAP_EXPECTED_ZERO")
    print("NEG_MUTATIONS_OK", "case1_m1_occs=" + str(len(occs_bad)), "case3_swap_mu=0")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
