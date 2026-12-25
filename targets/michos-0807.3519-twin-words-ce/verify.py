#!/usr/bin/env python3
"""Exact zero-float verifier for the counterexample to
Conjectures 2.9, 4.7, and 5.8 of Ioannis C. Michos,
"On the support of the free Lie algebra: the Schutzenberger problems",
Discrete Math. Theor. Comput. Sci. 12:3 (2010), pp. 1-28, eid 11
(doi:10.46298/dmtcs.521; arXiv:0807.3519v1),
and simultaneously Theorems 1.5, 1.6, and 1.7 of arXiv:1011.1528v1
(sequel published in J. Algebraic Combin. 36(3):355-388, 2012).

Checks:
0. Sanity checks on definitions for small lengths (n=1..4) and paper examples.
1. Exact l*(u) = l*(v) = -l*(rev(v)) = -l*(rev(u)) != 0 via eq. (2.6), p. 4
   for u = 'aaabaaba', v = 'abaaabaa', rev(v) = 'aabaaaba', rev(u) = 'abaabaaa'.
2. Direct computation of (l(x), w) over ALL 2^8 = 256 words x in {a, b}^8
   (via l(wa) = [l(w), a], eq. (2.3), p. 4), confirming exact agreement with the
   6 non-zero entries and (l('abaaabaa'), u) = (l('abaaabaa'), v) = 12 != 0.
3. Direct expansion of the Dynkin operator l_8 = (1 - zeta_2)...(1 - zeta_8)
   (eq. (4.2), p. 15, all 128 signed permutations in S_8) acting on (6,2)-tabloids
   t_1, t_2, t_3, confirming l_8 . t_1 = l_8 . t_2 = -l_8 . t_3 != 0 (refuting Conjecture 4.7).
4. Exact Pascal descent polynomial p_8(I) via Proposition 5.3, p. 21,
   confirming p_8({4,7}) = p_8({2,6}) = -p_8({3,7}) = -p_8({2,5}) = -6*x5 - 12*x6 - 10*x7 != 0
   (refuting Conjecture 5.8).
5. Exhaustive binary scan for n = 2..8 confirming n = 8 is minimal and listing
   the exact two collision classes at n = 8, plus verification of companion
   witnesses at n = 9 (via l* and p_9), n = 14 (via p_14), and n = 20 (via p_20).
"""

import ast


_PASCAL = [[1]]


def comb(n, k):
    """Exact binomial coefficient via additive Pascal triangle (zero division)."""
    if k < 0 or k > n:
        return 0
    while len(_PASCAL) <= n:
        prev = _PASCAL[-1]
        row = [1] + [prev[i] + prev[i + 1] for i in range(len(prev) - 1)] + [1]
        _PASCAL.append(row)
    return _PASCAL[n][k]


def ast_self_audit(path):
    """Verify path uses only allowed pure-integer arithmetic and no forbidden names/imports."""
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    banned_imports = {"decimal", "fractions", "math", "cmath", "numpy", "scipy"}
    banned_names = {
        "fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion",
        "ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__",
    }
    banned_attrs = {"true" + "div", "floor" + "div", "Deci" + "mal", "Frac" + "tion"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_imports:
                bad.append(("from", node.lineno, node.module))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            bad.append(("attr", node.lineno, node.attr))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "com" + "plex"):
            bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(("binop", node.lineno, type(node.op).__name__))
    assert not bad, f"AST self-audit failed: {bad}"


def poly_add(a, b, sign=1):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) + sign * v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def l_star(w, memo):
    """Recursive adjoint l*(w) from DMTCS 12:3 (2010), eq. (2.6), p. 4."""
    if not w:
        return {}
    if len(w) == 1:
        return {w: 1}
    if w in memo:
        return memo[w]
    d = {}
    for k, v in l_star(w[:-1], memo).items():
        nk = k + w[-1]
        d[nk] = d.get(nk, 0) + v
    for k, v in l_star(w[1:], memo).items():
        nk = k + w[0]
        d[nk] = d.get(nk, 0) - v
    res = {k: v for k, v in d.items() if v != 0}
    memo[w] = res
    return res


def l_left(w, memo):
    """Left-normed Lie bracketing l(w) from DMTCS 12:3 (2010), eq. (2.3), p. 4."""
    if not w:
        return {}
    if len(w) == 1:
        return {w: 1}
    if w in memo:
        return memo[w]
    d = {}
    c = w[-1]
    for k, v in l_left(w[:-1], memo).items():
        lk = k + c
        rk = c + k
        d[lk] = d.get(lk, 0) + v
        d[rk] = d.get(rk, 0) - v
    res = {k: v for k, v in d.items() if v != 0}
    memo[w] = res
    return res


def dynkin_operator(n):
    """Expand l_n = (1 - zeta_2)(1 - zeta_3)...(1 - zeta_n) in Z[S_n]
    (DMTCS 12:3, 2010, eq. (4.2), p. 15),
    where zeta_k is the descending k-cycle (k ... 2 1) acting on {1..n}:
    zeta_k(1) = k, zeta_k(i) = i - 1 for 2 <= i <= k, zeta_k(i) = i for i > k.
    Permutations are stored as 0-indexed tuples p where p[i-1] = sigma(i)-1,
    and group product (sigma * tau)(i) = sigma(tau(i))."""
    ops = {tuple(range(n)): 1}
    for k in range(2, n + 1):
        z = list(range(n))
        z[0] = k - 1
        for i in range(1, k):
            z[i] = i - 1
        nxt = {}
        for p, c in ops.items():
            # Multiply on the right by (1 - z): p * 1 - p * z
            nxt[p] = nxt.get(p, 0) + c
            pz = tuple(p[z[i]] for i in range(n))
            nxt[pz] = nxt.get(pz, 0) - c
        ops = {p: c for p, c in nxt.items() if c != 0}
    return ops


def apply_dynkin_to_tabloid(ops, b_set):
    """Apply l_n to the (n-s, s)-tabloid whose s-element block is b_set (1-indexed).
    Returns dict mapping frozenset(image of b_set) -> coeff."""
    out = {}
    for p, c in ops.items():
        img = frozenset(p[i - 1] + 1 for i in b_set)
        nv = out.get(img, 0) + c
        if nv == 0:
            out.pop(img, None)
        else:
            out[img] = nv
    return out


def zeta_set(n, S):
    """Descending n-cycle (n ... 2 1) on a 1-indexed subset S of [n]."""
    return frozenset(n if i == 1 else i - 1 for i in S)


def tau_set(n, S):
    """Reversal involution tau_n(i) = n + 1 - i on a 1-indexed subset S of [n]."""
    return frozenset(n + 1 - i for i in S)


def pascal_descent_poly(n, I, memo):
    """Compute p_n(I) via Proposition 5.3 (DMTCS 12:3, 2010, p. 21)."""
    I = frozenset(I)
    if not I:
        return {}
    if len(I) == 1:
        i = next(iter(I))
        sgn = -1 if ((i - 1) % 2 == 1) else 1
        return {(): sgn * comb(n - 1, i - 1)}
    key = (n, I)
    if key in memo:
        return memo[key]

    def rec_sub(S):
        if n in S:
            sub = pascal_descent_poly(n - 1, S - {n}, memo)
            return {tuple(sorted(mon + (n,))): c for mon, c in sub.items()}
        return pascal_descent_poly(n - 1, S, memo)

    res = poly_add(rec_sub(I), rec_sub(zeta_set(n, I)), -1)
    memo[key] = res
    return res


def b_positions(w):
    return frozenset(i + 1 for i, ch in enumerate(w) if ch == "b")


def all_binary_words(n):
    out = []
    for mask in range(1 << n):
        out.append("".join("b" if ((mask >> (n - 1 - i)) & 1) else "a" for i in range(n)))
    return out


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")

    memo_ls = {}
    memo_ll = {}
    memo_p = {}

    # Check 0: small-length sanity checks and l* reversal identity (DMTCS 12:3, Section 2).
    for n in range(1, 5):
        for w in all_binary_words(n):
            lw = l_star(w, memo_ls)
            lr = l_star(w[::-1], memo_ls)
            sgn = 1 if ((n + 1) % 2 == 0) else -1
            assert lr == poly_add({}, lw, sgn)
            # Check adjoint identity on random/all small words
            for x in all_binary_words(n):
                assert lw.get(x, 0) == l_left(x, memo_ll).get(w, 0)
    # Paper example (DMTCS 12:3, Section 5): w = a^2 b^2 a^2 b a^2 -> I = {3,4,7}, p_9(I) != 0
    assert pascal_descent_poly(9, b_positions("aabbaabaa"), memo_p) != {}
    # Paper example (DMTCS 12:3, Section 5): u = ab^3 a^2 b a^2, v = a^2 b^2 a^2 b^2 a have p_9(I) != p_9(J)
    assert pascal_descent_poly(9, b_positions("abbbaabaa"), memo_p) != pascal_descent_poly(
        9, b_positions("aabbaabba"), memo_p
    )
    # Sanity check (DMTCS 12:3, Section 5): even palindromes vanish
    for w in ("aa", "abba", "baab", "abbbba"):
        assert l_star(w, memo_ls) == {}
    print("CHECK 0 PASS: small-length sanity, adjoint identity, reversal lemma, and paper examples verified")

    # Check 1: Primary counterexample at n = 8 via l* (eq. (2.6), p. 4).
    u = "aaabaaba"
    v = "abaaabaa"
    v_rev = v[::-1]  # aabaaaba
    u_rev = u[::-1]  # abaabaaa
    assert len(u) == 8 and len(v) == 8
    assert v_rev == "aabaaaba" and u_rev == "abaabaaa"
    assert len(set(u)) == 2 and len(set(v)) == 2
    assert u != u_rev and v != v_rev
    assert u != v and u != v_rev

    expected_ls = {
        "abaaaaba": 10,
        "abaaabaa": 12,
        "abaabaaa": 6,
        "baaaaaba": -10,
        "baaaabaa": -12,
        "baaabaaa": -6,
    }
    lu = l_star(u, memo_ls)
    lv = l_star(v, memo_ls)
    lvr = l_star(v_rev, memo_ls)
    lur = l_star(u_rev, memo_ls)
    assert lu == expected_ls
    assert lv == expected_ls
    assert lvr == poly_add({}, expected_ls, -1)
    assert lur == poly_add({}, expected_ls, -1)
    print("CHECK 1 PASS: l*(aaabaaba) == l*(abaaabaa) == -l*(aabaaaba) == -l*(abaabaaa) != 0 (6 terms)")

    # Check 2: Direct check of (l(x), w) over ALL 2^8 = 256 words x in {a, b}^8.
    nz_entries = {}
    for x in all_binary_words(8):
        lx = l_left(x, memo_ll)
        cu = lx.get(u, 0)
        cv = lx.get(v, 0)
        cvr = lx.get(v_rev, 0)
        cur = lx.get(u_rev, 0)
        assert cu == cv and cu == -cvr and cu == -cur, (x, cu, cv, cvr, cur)
        if cu != 0:
            nz_entries[x] = cu
    assert nz_entries == expected_ls
    assert l_left("abaaabaa", memo_ll)[u] == 12
    assert l_left("abaaabaa", memo_ll)[v] == 12
    print("CHECK 2 PASS: all 256 words x in {a,b}^8 satisfy (l(x),u)==(l(x),v)==-(l(x),rev(v)); max coeff = 12")

    # Check 3: Direct action of Dynkin operator l_8 in Z[S_8] on (6,2)-tabloids (Conjecture 4.7).
    ops8 = dynkin_operator(8)
    assert len(ops8) == 128 and sum(abs(c) for c in ops8.values()) == 128
    Iu = b_positions(u)        # {4, 7}
    Iv = b_positions(v)        # {2, 6}
    Ivr = b_positions(v_rev)   # {3, 7}
    Iur = b_positions(u_rev)   # {2, 5}
    assert Iu == frozenset((4, 7))
    assert Iv == frozenset((2, 6))
    assert Ivr == frozenset((3, 7)) == tau_set(8, Iv)
    assert Iur == frozenset((2, 5)) == tau_set(8, Iu)
    assert Iu != Iv and Iu != tau_set(8, Iv)

    dt1 = apply_dynkin_to_tabloid(ops8, Iu)
    dt2 = apply_dynkin_to_tabloid(ops8, Iv)
    dt3 = apply_dynkin_to_tabloid(ops8, Ivr)
    expected_tab = {
        frozenset((1, 7)): -10,
        frozenset((1, 6)): -12,
        frozenset((1, 5)): -6,
        frozenset((2, 7)): 10,
        frozenset((2, 6)): 12,
        frozenset((2, 5)): 6,
    }
    assert dt1 == expected_tab
    assert dt2 == expected_tab
    assert dt3 == poly_add({}, expected_tab, -1)
    print("CHECK 3 PASS: Dynkin operator l_8 (128 terms) satisfies l_8.t1 == l_8.t2 == -l_8.t3 != 0")

    # Check 4: Exact Pascal descent polynomial p_8(I) (Conjecture 5.8).
    expected_p8 = {(5,): -6, (6,): -12, (7,): -10}
    pu = pascal_descent_poly(8, Iu, memo_p)
    pv = pascal_descent_poly(8, Iv, memo_p)
    pvr = pascal_descent_poly(8, Ivr, memo_p)
    pur = pascal_descent_poly(8, Iur, memo_p)
    assert pu == expected_p8
    assert pv == expected_p8
    assert pvr == poly_add({}, expected_p8, -1)
    assert pur == poly_add({}, expected_p8, -1)
    print("CHECK 4 PASS: p_8({4,7}) == p_8({2,6}) == -p_8({3,7}) == -p_8({2,5}) == -6*x5 - 12*x6 - 10*x7 != 0")

    # Check 5: Exhaustive scan for n = 2..8 + companion witnesses at n = 9, 14, 20.
    for n in range(2, 9):
        by_key = {}
        for w in all_binary_words(n):
            lw = l_star(w, memo_ls)
            if not lw:
                continue
            items = tuple(sorted(lw.items()))
            neg = tuple((k, -val) for k, val in items)
            key = items if items < neg else neg
            by_key.setdefault(key, []).append(w)
        collisions = []
        for ws in by_key.values():
            orbits = set(min(w, w[::-1]) for w in ws)
            if len(orbits) > 1:
                collisions.append(sorted(ws))
        if n < 8:
            assert collisions == [], (n, collisions)
        else:
            flip = lambda s: "".join("b" if c == "a" else "a" for c in s)
            cls1 = sorted([u, v, v_rev, u_rev])
            cls2 = sorted([flip(w) for w in cls1])
            assert sorted(collisions) == sorted([cls1, cls2]), collisions

    # Companion n = 9 (exact l* and p_9):
    w9a = "abaaabaab"
    w9b = "baaabaaba"
    assert len(w9a) == 9 and len(w9b) == 9 and w9a != w9b and w9a != w9b[::-1]
    assert l_star(w9a, memo_ls) != {}
    assert l_star(w9a, memo_ls) == poly_add({}, l_star(w9b, memo_ls), -1)
    assert pascal_descent_poly(9, b_positions(w9a), memo_p) == poly_add(
        {}, pascal_descent_poly(9, b_positions(w9b), memo_p), -1
    )

    # Companion n = 14 and n = 20 (exact p_n, same (2m+1, 2m, 2m-1) vs (2m-1, 2m+1, 2m) family):
    for m, exp_p in (
        (2, {(7,): -70, (8,): -210, (9,): -315, (10,): -280, (11,): -126}),
        (3, {(9,): -924, (10,): -3696, (11,): -7560, (12,): -10080, (13,): -9240, (14,): -5544, (15,): -1716}),
    ):
        nm = 6 * m + 2
        wa = ("a" * (2 * m + 1)) + "b" + ("a" * (2 * m)) + "b" + ("a" * (2 * m - 1))
        wb = ("a" * (2 * m - 1)) + "b" + ("a" * (2 * m + 1)) + "b" + ("a" * (2 * m))
        assert len(wa) == nm and len(wb) == nm and wa != wb and wa != wb[::-1]
        Ia = b_positions(wa)
        Ib = b_positions(wb)
        assert Ia != Ib and Ia != tau_set(nm, Ib)
        assert pascal_descent_poly(nm, Ia, memo_p) == exp_p
        assert pascal_descent_poly(nm, Ib, memo_p) == exp_p
    print("CHECK 5 PASS: n=8 minimal (exact 2 classes), plus companion witnesses at n=9, 14, 20 verified")
    print("PASS")


if __name__ == "__main__":
    main()
