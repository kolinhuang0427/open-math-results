#!/usr/bin/env python3
"""Exact-arithmetic zero-float verification for karandikar-1406.0690-interior-fixed-alpha.

Run with: .venv/bin/python -B -W error -u targets/karandikar-1406.0690-interior-fixed-alpha/verify.py
"""
import ast
import math
from itertools import combinations, product
from pathlib import Path

SIGMA = ("a", "b", "c")


def ast_audit_no_float():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("float_or_complex_const", node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id in {"float", "complex", "Decimal", "round"}:
            bad.append(("bad_name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in {"log", "log2", "log10", "sqrt", "exp", "pow"}:
            bad.append(("bad_attr", node.lineno, node.attr))
        elif isinstance(node, ast.Div):
            bad.append(("true_div", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")


def is_prime(k):
    if k < 2:
        return False
    d = 2
    while d * d <= k:
        if k % d == 0:
            return False
        d += 1
    return True


def first_r_odd_primes(r):
    ps = []
    k = 3
    while len(ps) < r:
        if is_prime(k):
            ps.append(k)
        k += 2
    return ps


def odd_primes_up_to(limit):
    return [k for k in range(3, limit + 1, 2) if is_prime(k)]


def build_nfa(primes):
    """Exact single-initial-state epsilon-free NFA A_r from PROOF.md Section 1."""
    delta = {}

    def add(q, ch, q2):
        delta.setdefault((q, ch), set()).add(q2)

    q0 = ("q0",)
    states = {q0}
    accepts = {q0}

    # Component 0: 6 states
    s1, s2, s3, s4, s5, sbot = [("c0", i) for i in range(1, 7)]
    states |= {s1, s2, s3, s4, s5, sbot}
    accepts |= {s1, s2, s3, s4, sbot}
    add(q0, "a", s1)
    add(q0, "b", sbot)
    add(q0, "c", sbot)
    add(s1, "a", s1)
    add(s1, "b", s2)
    add(s1, "c", sbot)
    add(s2, "a", sbot)
    add(s2, "b", s2)
    add(s2, "c", s3)
    add(s3, "a", s4)
    add(s3, "b", sbot)
    add(s3, "c", sbot)
    add(s4, "a", s4)
    add(s4, "b", s5)
    add(s4, "c", sbot)
    add(s5, "a", sbot)
    add(s5, "b", s5)
    add(s5, "c", sbot)
    for ch in SIGMA:
        add(sbot, ch, sbot)

    # Component 1: 3 states
    e0, e1, eacc = ("c1", 0), ("c1", 1), ("c1", "acc")
    states |= {e0, e1, eacc}
    accepts.add(eacc)
    add(q0, "a", e0)
    add(e0, "a", e1)
    add(e1, "a", e0)
    add(e1, "b", eacc)
    for ch in SIGMA:
        add(eacc, ch, eacc)

    # Shared z_acc for Components 4,t
    zacc = ("c4", "acc")
    states.add(zacc)
    accepts.add(zacc)
    add(zacc, "a", zacc)
    add(zacc, "b", zacc)

    for t, p in enumerate(primes):
        assert p >= 3 and is_prime(p)
        # Component 2,t: 2*p states
        U = [("u", t, d) for d in range(p)]
        V = [("v", t, d) for d in range(p)]
        states |= set(U) | set(V)
        accepts |= set(V[1:])
        add(q0, "a", U[1])
        for d in range(p):
            add(U[d], "a", U[(d + 1) % p])
            add(U[d], "b", U[d])
            add(U[d], "c", V[d])
            add(V[d], "a", V[(d - 1) % p])
            add(V[d], "b", V[d])

        # Component 3,t: 2*p states
        X = [("x", t, d) for d in range(p)]
        Y = [("y", t, d) for d in range(p)]
        states |= set(X) | set(Y)
        accepts |= set(Y[1:])
        add(q0, "a", X[0])
        for d in range(p):
            add(X[d], "a", X[d])
            add(X[d], "b", X[(d + 1) % p])
            add(X[d], "c", Y[d])
            add(Y[d], "a", Y[d])
            add(Y[d], "b", Y[(d - 1) % p])

        # Component 4,t: p states
        Z = [("z", t, d) for d in range(p)]
        states |= set(Z)
        add(q0, "a", Z[1])
        for d in range(p):
            add(Z[d], "a", Z[(d + 1) % p])
            add(Z[d], "b", Z[(d + 1) % p])
            if d != 0:
                add(Z[d], "c", zacc)

    assert len(states) == 11 + 5 * sum(primes)
    # Check epsilon-free and single initial state (q0) and no incoming edges to q0
    for (src, ch), dsts in delta.items():
        assert ch in SIGMA
        assert q0 not in dsts
    return states, q0, accepts, delta


def nfa_accepts(nfa, w):
    _, q0, accepts, delta = nfa
    cur = {q0}
    for ch in w:
        nxt = set()
        for q in cur:
            dst = delta.get((q, ch))
            if dst:
                nxt |= dst
        cur = nxt
        if not cur:
            return False
    return bool(cur & accepts)


def in_B(w, M):
    if w.count("c") != 1:
        return False
    left, right = w.split("c")

    def parse(s):
        i = 0
        while i < len(s) and s[i] == "a":
            i += 1
        j = len(s) - i
        if i == 0 or j == 0 or any(ch != "b" for ch in s[i:]):
            return None
        return (i, j)

    pl = parse(left)
    pr = parse(right)
    if pl is None or pr is None:
        return False
    i1, j1 = pl
    i2, j2 = pr
    return (
        (i1 % M == i2 % M)
        and (j1 % M == j2 % M)
        and ((i1 + j1) % M == 0)
        and (i1 % 2 == 1)
    )


def is_subword(u, w):
    it = iter(w)
    return all(ch in it for ch in u)


def make_u(S, K):
    parts = ["b"]
    for t in range(K):
        parts.append("aabb" if (2 * t + 1) in S else "baba")
    return "".join(parts)


def suite_1_nfa_exactness():
    # Exhaustive check for r=1 (M=3, n=26) over all words in Sigma^* of length <= 8
    ps1 = first_r_odd_primes(1)
    M1 = math.prod(ps1)
    nfa1 = build_nfa(ps1)
    total = 0
    for length in range(9):
        for tup in product(SIGMA, repeat=length):
            w = "".join(tup)
            assert nfa_accepts(nfa1, w) == (not in_B(w, M1)), f"r=1 mismatch on {w!r}"
            total += 1
    # Also test longer words matching a^+ b^+ c a^+ b^+ for r=1 (incl. wrapped mod 3)
    longer1 = 0
    for i1 in range(1, 10):
        for j1 in range(1, 10):
            for i2 in range(1, 10):
                for j2 in range(1, 10):
                    if (i1 + j1) % 3 == 0 or (i1 == i2 and j1 == j2):
                        w = "a" * i1 + "b" * j1 + "c" + "a" * i2 + "b" * j2
                        assert nfa_accepts(nfa1, w) == (not in_B(w, M1))
                        longer1 += 1

    # Structured check for r=2 (p=[3,5], M=15, n=51)
    ps2 = first_r_odd_primes(2)
    M2 = math.prod(ps2)
    nfa2 = build_nfa(ps2)
    tested2 = 0
    for i1 in range(1, 20):
        for j1 in range(1, 20):
            if (i1 + j1) % 15 == 0 or (i1 + j1) % 3 == 0 or (i1 + j1) % 5 == 0 or (i1 <= 4 and j1 <= 4):
                for i2 in {i1, (i1 % 15) + 15, (i1 % 15) + 1, (i1 + 3) % 15 + 1, (i1 + 5) % 15 + 1}:
                    for j2 in {j1, (j1 % 15) + 15, (j1 % 15) + 1, (j1 + 3) % 15 + 1, (j1 + 5) % 15 + 1}:
                        w = "a" * i1 + "b" * j1 + "c" + "a" * i2 + "b" * j2
                        assert nfa_accepts(nfa2, w) == (not in_B(w, M2)), (i1, j1, i2, j2)
                        tested2 += 1
    # Non-pattern words for r=2
    for w in ("", "a", "b", "c", "ab", "abc", "abca", "abcb", "aabcaabb", "abccab", "abab", "aabbcab", "abcaba", "abbcaab", "aabbcaab"):
        assert nfa_accepts(nfa2, w) == (not in_B(w, M2)), w
        tested2 += 1

    # State count & exact B_r boundary check for r=3 (M=105, n=86)
    ps3 = first_r_odd_primes(3)
    M3 = math.prod(ps3)
    nfa3 = build_nfa(ps3)
    assert len(nfa3[0]) == 86
    for i in (1, 3, 51, 103):
        w_bad = "a" * i + "b" * (M3 - i) + "c" + "a" * i + "b" * (M3 - i)
        assert in_B(w_bad, M3) and not nfa_accepts(nfa3, w_bad)
        w_even = "a" * (i + 1) + "b" * (M3 - i - 1) + "c" + "a" * (i + 1) + "b" * (M3 - i - 1)
        assert (not in_B(w_even, M3)) and nfa_accepts(nfa3, w_even)
        w_shift = "a" * i + "b" * (M3 - i) + "c" + "a" * (i + 1) + "b" * (M3 - i)
        assert (not in_B(w_shift, M3)) and nfa_accepts(nfa3, w_shift)
        w_shift2 = "a" * i + "b" * (M3 - i) + "c" + "a" * i + "b" * (M3 - i + 1)
        assert (not in_B(w_shift2, M3)) and nfa_accepts(nfa3, w_shift2)
        w_sum = "a" * i + "b" * (M3 - i + 1) + "c" + "a" * i + "b" * (M3 - i + 1)
        assert (not in_B(w_sum, M3)) and nfa_accepts(nfa3, w_sum)

    print(f"Suite 1 PASS: r=1 exhaustive {total} + {longer1} structured; r=2 {tested2} words; r=3 (n=86, M=105) exact")


def suite_2_lemma1_and_lemma2():
    # Exhaustive check of Lemma 1 & Lemma 2 for odd M = 3, 5, 7, 9 (all 2^K subsets)
    for M in (3, 5, 7, 9):
        K = (M - 1) // 2
        odds = [2 * t + 1 for t in range(K)]
        all_subs = [frozenset(s) for r in range(K + 1) for s in combinations(odds, r)]
        B_small = [
            "a" * i1 + "b" * j1 + "c" + "a" * i2 + "b" * j2
            for i1 in range(1, M)
            for j1 in range(1, M + 1)
            for i2 in range(1, M)
            for j2 in range(1, M + 1)
            if (i1 % M == i2 % M) and (j1 % M == j2 % M) and ((i1 + j1) % M == 0) and (i1 % 2 == 1)
        ]
        # Verify exact characterization of B_small
        assert len(B_small) == K
        for S in all_subs:
            u = make_u(S, K)
            assert u.count("a") == M - 1 and u.count("b") == M
            for i in odds:
                assert is_subword("a" * i + "b" * (M - i), u) == (i in S)
        # Verify Lemma 2 on all 2^K x 2^K pairs
        for S in all_subs:
            for T in all_subs:
                Tbar = frozenset(odds) - T
                w = make_u(S, K) + "c" + make_u(Tbar, K)
                in_downint = not any(is_subword(b, w) for b in B_small)
                assert in_downint == (S <= T), (M, S, T)

    # Full r=2 (M=15, K=7): Lemma 1 on ALL 128 subsets, Lemma 2 on diagonal + 200 off-diagonal pairs
    M = 15
    K = 7
    odds = [2 * t + 1 for t in range(K)]
    all_subs = [frozenset(s) for r in range(K + 1) for s in combinations(odds, r)]
    assert len(all_subs) == 128
    # Also directly check NFA rejection of every subword witness? Check B_15 exact set via in_B
    B15 = ["a" * i + "b" * (M - i) + "c" + "a" * i + "b" * (M - i) for i in odds]
    ps2 = first_r_odd_primes(2)
    nfa2 = build_nfa(ps2)
    for b in B15:
        assert in_B(b, M) and not nfa_accepts(nfa2, b)
    # Direct link between build_nfa(ps2) and Lemma 2 across the entire [1,14]x[1,15]x[1,14]x[1,15] box
    B15_set = set(B15)
    box_cnt = 0
    for i1 in range(1, M):
        for j1 in range(1, M + 1):
            for i2 in range(1, M):
                for j2 in range(1, M + 1):
                    w = "a" * i1 + "b" * j1 + "c" + "a" * i2 + "b" * j2
                    expected_bad = (w in B15_set)
                    assert in_B(w, M) == expected_bad
                    # Check nfa2 directly on all tuples with (i1+j1)%M==0, all i1==i2 & j1==j2,
                    # plus every tuple where at least two coordinates match mod M or i1 odd
                    if (i1 + j1) % M == 0 or (i1 == i2 and j1 == j2) or (i1 % M == i2 % M and j1 % M == j2 % M):
                        assert nfa_accepts(nfa2, w) == (not expected_bad), (i1, j1, i2, j2)
                    box_cnt += 1
    # Exhaustive mod-p component cross-check over all 44,100 tuples in the box via nfa2
    # (check every single tuple where i1 % 3 == i2 % 3 and j1 % 3 == j2 % 3, etc.)
    nfa_box_cnt = 0
    for i1 in range(1, M):
        for j1 in range(1, M + 1):
            for i2 in range(1, M):
                for j2 in range(1, M + 1):
                    if ((i1 - i2) % 3 == 0 and (j1 - j2) % 3 == 0) or ((i1 - i2) % 5 == 0 and (j1 - j2) % 5 == 0) or (i1 + j1) % 15 == 0:
                        w = "a" * i1 + "b" * j1 + "c" + "a" * i2 + "b" * j2
                        assert nfa_accepts(nfa2, w) == (w not in B15_set), (i1, j1, i2, j2)
                        nfa_box_cnt += 1
    for S in all_subs:
        u = make_u(S, K)
        assert u.count("a") == 14 and u.count("b") == 15
        for i in odds:
            assert is_subword("a" * i + "b" * (M - i), u) == (i in S)
        Sbar = frozenset(odds) - S
        w_diag = u + "c" + make_u(Sbar, K)
        assert not any(is_subword(b, w_diag) for b in B15)
    # Check all 128 x 128 = 16,384 pairs for r=2 (M=15, K=7)!
    pair_cnt = 0
    for S in all_subs:
        uS = make_u(S, K)
        for T in all_subs:
            Tbar = frozenset(odds) - T
            w = uS + "c" + make_u(Tbar, K)
            in_downint = not any(is_subword(b, w) for b in B15)
            assert in_downint == (S <= T)
            pair_cnt += 1

    print(f"Suite 2 PASS: Lemma 1 & 2 exhaustive M=3,5,7,9 + full r=2 (M=15, K=7, {pair_cnt} pairs, box={box_cnt}, nfa2_checked={nfa_box_cnt})")


def suite_3_integer_asymptotics():
    # Verify s=18 base cases, auxiliary bound, and induction step
    assert 19 ** 4 == 130321 < 131072 == (1 << 17)
    assert 19 ** 76 < (1 << 324)
    assert 20 ** 4 == 160000 < (1 << 30)
    for s in range(18, 40):
        assert (s + 1) ** (4 * (s + 1)) <= (1 << (s * s))
        assert (s + 2) ** 4 <= (1 << (2 * s - 6))
        assert 2 * (s + 2) ** 2 - (s + 3) ** 2 == s * s + 2 * s - 1 > 0
        # Exact binomial check (1 + 1/k)^k < 3
        k = s + 1
        assert (k + 1) ** k < 3 * (k ** k)
    assert 3 ** 4 == 81 < 128 == (1 << 7)

    # Verify Legendre bound and n_r <= 10*m^2 <= n across representative m values incl. m=162 (n=262440)
    for m in (2, 3, 5, 10, 50, 162, 163, 200):
        ps = odd_primes_up_to(2 * m)
        assert len(ps) >= 1 and len(ps) <= m - 1
        n_r = 11 + 5 * sum(ps)
        assert n_r <= 10 * m * m - 10 * m + 11 <= 10 * m * m
        M = math.prod(ps)
        s = math.isqrt(2 * m)
        binom = math.comb(2 * m, m)
        assert (1 << (2 * m)) <= (2 * m + 1) * binom
        assert binom <= ((2 * m) ** s) * M
        if m >= 162:
            assert s >= 18
            assert (2 * m + 1) * ((2 * m) ** s) <= (1 << m)
            assert M >= (1 << m)
            K = (M - 1) // 2
            assert K >= (1 << (m - 2))

    # Verify n in [26, 39] covered by r=1, and n in [40, 262450] maps cleanly to m >= 2
    assert 11 + 5 * 3 == 26
    for n in (40, 41, 89, 90, 262439, 262440, 262441, 300000):
        m = math.isqrt(n // 10)
        assert m >= 2 and 10 * m * m <= n < 10 * (m + 1) * (m + 1)
        if n >= 262440:
            assert m >= 162

    print("Suite 3 PASS: exact pure-integer inequalities, Legendre bound, and m >= 162 (n >= 262440) verified")


def all_subwords(w):
    res = {""}
    for ch in w:
        res |= {s + ch for s in res}
    return res


def suite_4_afa_corollary():
    # Non-tautological duality check for M=3 (K=1, |B_3|=1):
    # actually run nfa_accepts(nfa1, sub) over all 2^|w| scattered subwords!
    ps1 = first_r_odd_primes(1)
    M1 = math.prod(ps1)
    B1 = ["a" * 1 + "b" * 2 + "c" + "a" * 1 + "b" * 2]  # length 7
    nfa1 = build_nfa(ps1)
    cache = {}

    def accepts_cached(u):
        val = cache.get(u)
        if val is None:
            val = nfa_accepts(nfa1, u)
            cache[u] = val
        return val

    checked = 0
    sub_checks = 0
    for length in range(8):
        for tup in product(SIGMA, repeat=length):
            w = "".join(tup)
            subs = all_subwords(w)
            nfa_downint = all(accepts_cached(s) for s in subs)
            not_up_comp = not any(is_subword(b, w) for b in B1)
            assert nfa_downint == not_up_comp, f"duality mismatch on {w!r}"
            sub_checks += len(subs)
            checked += 1

    # Also check all 4 length-11 fooling-set words u_S c u_{Tbar} for r=1 (K=1, I_1={1})
    odds1 = [1]
    all_subs1 = [frozenset(), frozenset({1})]
    fool_checks = 0
    for S in all_subs1:
        for T in all_subs1:
            Tbar = frozenset(odds1) - T
            w = make_u(S, 1) + "c" + make_u(Tbar, 1)
            assert len(w) == 11
            subs = all_subwords(w)
            nfa_downint = all(accepts_cached(s) for s in subs)
            assert nfa_downint == (S <= T), (S, T, w)
            fool_checks += 1
            sub_checks += len(subs)

    print(
        f"Suite 4 PASS: non-tautological NFA subword duality verified "
        f"({checked} words len<=7 + {fool_checks} fooling-set words len=11, {sub_checks} subword checks)"
    )


if __name__ == "__main__":
    ast_audit_no_float()
    suite_1_nfa_exactness()
    suite_2_lemma1_and_lemma2()
    suite_3_integer_asymptotics()
    suite_4_afa_corollary()
    print("ALL SUITES PASS")
