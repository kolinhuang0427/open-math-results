"""Exact pure-stdlib verifier disproving Conjecture 11 of Smith
(Electron. J. Combin. 21(2), 2014, #P2.11, Section 5.2, pp. 16-18; arXiv:1306.5926v3).

Zero floats, zero complex numbers, zero division operators, zero math import, zero exponentiation.
"""

import ast
from itertools import combinations


_PASCAL = [[1]]


def binom(n, k):
    """Exact binomial coefficient via additive Pascal triangle (zero division)."""
    if k < 0 or k > n:
        return 0
    while len(_PASCAL) <= n:
        prev = _PASCAL[-1]
        row = [1] + [prev[i] + prev[i + 1] for i in range(len(prev) - 1)] + [1]
        _PASCAL.append(row)
    return _PASCAL[n][k]


def ast_self_audit(path):
    """Verify path uses zero floats, complex numbers, divisions, or forbidden imports/names."""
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
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            bad.append(("binop", node.lineno, type(node.op).__name__))
    assert not bad, f"AST self-audit failed: {bad}"


def standardize(seq):
    order = sorted(range(len(seq)), key=lambda i: seq[i])
    res = [0] * len(seq)
    for rank, idx in enumerate(order, 1):
        res[idx] = rank
    return tuple(res)


def direct_perm_mu(sigma, pi):
    """Exact Mobius function mu(sigma, pi) directly on the permutation pattern
    poset using standardization only (independent of Bjorner's theorem)."""
    n = len(pi)
    m = len(sigma)
    by_len = {n: {pi}}
    for k in range(n, m, -1):
        nxt = set()
        for tau in by_len[k]:
            for i in range(k):
                nxt.add(standardize(tau[:i] + tau[i + 1:]))
        by_len[k - 1] = nxt
    assert sigma in by_len[m], "sigma is not contained in pi"

    ids = {sigma: 0}
    below = {0: 1}
    mu_list = [1]
    for k in range(m + 1, n + 1):
        for tau in sorted(by_len[k]):
            b = 0
            for i in range(k):
                parent = standardize(tau[:i] + tau[i + 1:])
                pid = ids.get(parent)
                if pid is not None:
                    b |= below[pid]
            if b:
                tid = len(mu_list)
                ids[tau] = tid
                total = 0
                x = b
                while x:
                    lsb = x & -x
                    total += mu_list[lsb.bit_length() - 1]
                    x ^= lsb
                mu_list.append(-total)
                below[tid] = b | (1 << tid)

    # Verify defining Mobius identity sum_{sigma <= x <= pi} mu(sigma, x) == 0.
    pi_id = ids[pi]
    assert pi_id > 0
    full_sum = 0
    x = below[pi_id]
    while x:
        lsb = x & -x
        full_sum += mu_list[lsb.bit_length() - 1]
        x ^= lsb
    assert full_sum == 0, f"Mobius identity failed: sum={full_sum}"
    return mu_list[pi_id], len(mu_list)


def perm_to_bin(pi):
    n = len(pi)
    descents = [i for i in range(n - 1) if pi[i] > pi[i + 1]]
    assert len(descents) == 1, f"expected 1 descent, got {len(descents)}"
    d = descents[0]
    left = set(pi[:d + 1])
    return tuple(0 if v in left else 1 for v in range(1, n + 1))


def bin_to_perm(w):
    left = [i + 1 for i, b in enumerate(w) if b == 0]
    right = [i + 1 for i, b in enumerate(w) if b == 1]
    return tuple(left + right)


def M_perm(m):
    return tuple(range(2, 2 * m + 1, 2)) + tuple(range(1, 2 * m, 2))


def is_subword(u, w):
    it = iter(w)
    return all(c in it for c in u)


def runs(w):
    res = []
    for c in w:
        if res and res[-1][0] == c:
            res[-1][1] += 1
        else:
            res.append([c, 1])
    return tuple((c, r) for c, r in res)


def bjorner_subword_mu(u, w):
    """Exact subword-order Mobius function via Bjorner (1990) normal embeddings:
    only the first position of a maximal constant run of w may be deleted."""
    n = len(w)
    m = len(u)
    dp = [0] * (m + 1)
    dp[0] = 1
    for i in range(n):
        ndp = [0] * (m + 1)
        ch = w[i]
        can_skip = (i == 0) or (w[i] != w[i - 1])
        for j in range(m + 1):
            cur = dp[j]
            if cur == 0:
                continue
            if can_skip:
                ndp[j] += cur
            if j < m and u[j] == ch:
                ndp[j + 1] += cur
        dp = ndp
    cnt = dp[m]
    return -cnt if ((n - m) & 1) else cnt


def brute_subword_mu(u, w):
    if not is_subword(u, w):
        return 0
    if u == w:
        return 1
    subs = set()
    n = len(w)
    for mask in range(1 << n):
        z = tuple(w[i] for i in range(n) if (mask >> i) & 1)
        if len(u) <= len(z) <= n and is_subword(u, z):
            subs.add(z)
    by_len = sorted(subs, key=len)
    mu = {u: 1}
    for z in by_len[1:]:
        mu[z] = -sum(mu[x] for x in by_len if len(x) < len(z) and is_subword(x, z))
    return mu[w]


def con_top_pred(pi, m, i0_mode="literal", beta_after_zero=False,
                 eps_after_zero=True, half_le=False, return_stats=False):
    n = len(pi)
    if (n >= 2 and pi[0] == 1 and pi[1] == 2) or (
        n >= 2 and pi[-2] == n - 1 and pi[-1] == n
    ):
        return (0, None) if return_stats else 0
    descents = [i for i in range(n - 1) if pi[i] > pi[i + 1]]
    assert len(descents) == 1
    des_idx = descents[0]
    for i in range(n - 2):
        if pi[i + 1] == pi[i] + 1 and pi[i + 2] == pi[i + 1] + 1:
            return (0, None) if return_stats else 0

    adjs = [
        (pi[i], 0 if i < des_idx else 1)
        for i in range(n - 1)
        if pi[i + 1] == pi[i] + 1
    ]
    a = len(adjs)
    nhat = n - 1 if pi[-1] == n else n
    if i0_mode == "literal":
        i0 = -1 if pi[0] != 1 else 0
    else:
        i0 = -1 if pi[0] == 1 else 0
    A = [(i0, 0)] + sorted(adjs) + [(nhat + 1, 1)]
    jhat = [(A[k + 1][0] - A[k][0] - 2) >> 1 for k in range(a + 1)]
    ja = [jhat[k] for k in range(a + 1) if A[k][1] == A[k + 1][1]]
    jb = [jhat[k] for k in range(a + 1) if A[k][1] != A[k + 1][1]]
    s = sum(jhat)
    if not ja:
        jb.remove(max(jb))
        eps = 0
    else:
        mx = max(ja)
        ja.remove(mx)
        eps = mx - sum(ja)

    if not beta_after_zero:
        alpha = len(ja)
        beta = len(jb)
    ja = [x for x in ja if x != 0]
    jb = [x for x in jb if x != 0]
    if eps_after_zero and not jb:
        eps = 0
    if beta_after_zero:
        alpha = len(ja)
        beta = len(jb)
    ja.sort()
    jb.sort(reverse=True)

    t = 1 if (
        (pi[0] == 1 and (n & 1) == 0 and pi[-1] == n)
        or (pi[0] == 1 and (n & 1) == 1 and pi[-1] != n)
    ) else 0
    lam = ((nhat + 1) >> 1) + m - ((5 * a + 1) >> 1) + beta - t
    sig = 2 * m - 2 * a + beta

    def chat(alp, bet, k, sv):
        if bet < 0:
            return 0
        if (0 <= k and 2 * k <= sv) if half_le else (0 <= k and 2 * k < sv):
            top = alp - 2 * k
        elif (sv < 2 * k if half_le else sv <= 2 * k) and k < sv:
            top = alp - 2 * (sv - k) + 1
        else:
            return 0
        return binom(top, bet) if top >= bet else 0

    def sa(lo, hi):
        return sum(ja[lo:hi + 1]) if lo <= hi else 0

    def sb(lo, hi):
        return sum(jb[lo:hi + 1]) if lo <= hi else 0

    val = binom(lam, sig) if (0 <= sig <= lam) else 0
    terms = [val]
    for tau in range(len(jb)):
        for gam in range(tau + 1):
            hi = jb[gam] + sb(tau + 1, len(jb) - 1) - 1
            for om in range(tau - gam, hi + 1):
                c = chat(lam - tau - 2, sig - tau - 1, om, s)
                val -= c
                terms.append(-c)
    for tau in range(len(ja)):
        for gam in range(1, ja[tau] + sa(0, tau - 1) + 1):
            c = chat(lam - len(jb) - tau, sig - len(jb) - tau, gam, s + 1)
            val += c
            terms.append(c)
        for om in range(1, eps + 1):
            c = chat(lam - len(jb) - tau, sig - len(jb) - tau, om + 1, s + 1)
            val += c
            terms.append(c)

    signed = val if ((n & 1) == 0) else -val
    if return_stats:
        return signed, {
            "a": a, "nhat": nhat, "t": t, "A": A, "jhat": jhat,
            "s": s, "ja": ja, "jb": jb, "alpha": alpha, "beta": beta,
            "eps": eps, "lam": lam, "sig": sig, "terms": terms,
        }
    return signed


def alt_count(indices, first_par, last_par, k):
    if k == 0:
        return 1
    total = 0
    for subset in combinations(indices, k):
        if (subset[0] & 1) != first_par or (subset[-1] & 1) != last_par:
            continue
        if all(((subset[i + 1] - subset[i]) & 1) == 1 for i in range(k - 1)):
            total += 1
    return total


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")

    # 1. Cross-check Bjorner normal-embedding DP against brute-force subword poset.
    pairs_checked = 0
    for n in range(1, 7):
        for mask in range(1 << n):
            w = tuple((mask >> i) & 1 for i in range(n))
            seen = set()
            for um in range(1 << n):
                u = tuple(w[i] for i in range(n) if (um >> i) & 1)
                if u in seen:
                    continue
                seen.add(u)
                assert bjorner_subword_mu(u, w) == brute_subword_mu(u, w)
                pairs_checked += 1
    u1010 = (1, 0, 1, 0)
    len9_checked = 0
    for mask in range(512):
        w = tuple((mask >> i) & 1 for i in range(9))
        if is_subword(u1010, w):
            assert bjorner_subword_mu(u1010, w) == brute_subword_mu(u1010, w)
            len9_checked += 1
    print(f"Bjorner DP verified: {pairs_checked} pairs (|w|<=6), {len9_checked} intervals (u=1010, |w|=9)")

    # 2. Primary Witness 1: Example 12 (VoR p. 18; m=4, n=28).
    ex_stat = (
        2, 4, 6, 7, 9, 12, 14, 16, 18, 21, 23, 24, 26, 28,
        1, 3, 5, 8, 10, 11, 13, 15, 17, 19, 20, 22, 25, 27,
    )
    assert len(ex_stat) == 28 and set(ex_stat) == set(range(1, 29))
    assert ex_stat[0] != 1 and ex_stat[-1] != 28
    w_ex = perm_to_bin(ex_stat)
    u_m4 = perm_to_bin(M_perm(4))
    assert u_m4 == (1, 0, 1, 0, 1, 0, 1, 0)
    assert is_subword(u_m4, w_ex)
    r_ex = runs(w_ex)
    assert len(r_ex) == 24
    double_pos = [i for i, (_, r) in enumerate(r_ex) if r == 2]
    assert double_pos == [5, 8, 16, 19]
    assert all(r in (1, 2) for _, r in r_ex)

    # Explicit 5-case hand count matching COUNTEREXAMPLE.md Section 1b.
    breakdown = {}
    hand_total = 0
    for k0 in (0, 1, 3):
        c0 = alt_count(range(0, 5), 0, 0, k0)
        for k1 in (0, 2):
            for k2 in (1, 3):
                c2 = alt_count(range(9, 16), 1, 1, k2)
                for k3 in (0, 2):
                    k4 = 4 - (k0 + k1 + k2 + k3)
                    if k4 in (0, 2, 4):
                        c4 = alt_count(range(20, 24), 0, 1, k4)
                        val = c0 * c2 * c4
                        breakdown[(k0, k1, k2, k3, k4)] = (c0, c2, c4, val)
                        hand_total += val
    assert breakdown == {
        (1, 0, 1, 0, 2): (3, 4, 3, 36),
        (1, 0, 1, 2, 0): (3, 4, 1, 12),
        (1, 0, 3, 0, 0): (3, 10, 1, 30),
        (1, 2, 1, 0, 0): (3, 4, 1, 12),
        (3, 0, 1, 0, 0): (4, 4, 1, 16),
    }
    assert hand_total == 106
    ex_exact = bjorner_subword_mu(u_m4, w_ex)
    assert ex_exact == 106

    ex_pred, ex_st = con_top_pred(ex_stat, 4, return_stats=True)
    assert ex_st["a"] == 4 and ex_st["nhat"] == 28 and ex_st["t"] == 0
    assert ex_st["A"] == [(-1, 0), (6, 0), (10, 1), (19, 1), (23, 0), (29, 1)]
    assert ex_st["jhat"] == [2, 1, 3, 1, 2] and ex_st["s"] == 9
    assert ex_st["ja"] == [2] and ex_st["jb"] == [2, 1, 1]
    assert ex_st["alpha"] == 1 and ex_st["beta"] == 3 and ex_st["eps"] == 1
    assert ex_st["lam"] == 11 and ex_st["sig"] == 3
    assert ex_st["terms"] == [165, -36, -21, -10, -3, -6, -4, -8, -6, -1, 1, 1, 1]
    assert ex_pred == 73
    print(f"Example 12 (m=4, n=28): exact={ex_exact} (hand count={hand_total}), Conjecture 11={ex_pred} (VoR p. 18)")

    # 3. Primary Witness 2: minimal-n counterexamples (m=3, n=15), raw pattern poset.
    M3 = M_perm(3)
    w_m3 = perm_to_bin(M3)
    witnesses_15 = [
        ("pi_A", (2, 4, 7, 8, 10, 12, 15, 1, 3, 5, 6, 9, 11, 13, 14), -6, -5, 1036),
        ("pi_B", (2, 4, 7, 9, 11, 12, 14, 15, 1, 3, 5, 6, 8, 10, 13), -6, -5, 958),
        ("pi_C", (2, 5, 7, 9, 11, 12, 14, 15, 1, 3, 4, 6, 8, 10, 13), -7, -6, 958),
    ]
    for name, pi, exp_mu, exp_pred, exp_sz in witnesses_15:
        assert len(pi) == 15 and set(pi) == set(range(1, 16))
        exact_mu, iv_sz = direct_perm_mu(M3, pi)
        bj_mu = bjorner_subword_mu(w_m3, perm_to_bin(pi))
        pred, st = con_top_pred(pi, 3, return_stats=True)
        assert exact_mu == exp_mu and bj_mu == exp_mu and iv_sz == exp_sz
        assert pred == exp_pred and exact_mu != pred
        print(
            f"{name} (m=3, n=15): |I|={iv_sz}, exact={exact_mu}, "
            f"Conjecture 11={pred}, stats(a={st['a']},s={st['s']},ja={st['ja']},jb={st['jb']},"
            f"lam={st['lam']},sig={st['sig']},eps={st['eps']})"
        )

    # 4. Alternative convention checks (all verified by direct_perm_mu / Example 12).
    M2 = M_perm(2)
    alt_checks = [
        ("flipped_i0 (n=7)", M2, (2, 5, 7, 1, 3, 4, 6), -3,
         dict(i0_mode="flipped"), -4, 14),
        ("beta_after_zero (n=7)", M2, (2, 3, 6, 7, 1, 4, 5), -1,
         dict(beta_after_zero=True), 0, 8),
        ("eps_before_zero (n=12)", M2, (3, 5, 8, 10, 12, 1, 2, 4, 6, 7, 9, 11), 6,
         dict(eps_after_zero=False), 7, 330),
        ("half_le (n=15 pi_A)", M3, witnesses_15[0][1], -6,
         dict(half_le=True), -5, 1036),
        ("flipped_i0 (n=15 pi_C)", M3, witnesses_15[2][1], -7,
         dict(i0_mode="flipped"), -10, 958),
    ]
    for label, sig_p, pi, exp_mu, kw, exp_alt, exp_sz in alt_checks:
        exact_mu, iv_sz = direct_perm_mu(sig_p, pi)
        alt_pred = con_top_pred(pi, len(sig_p) >> 1, **kw)
        assert exact_mu == exp_mu and iv_sz == exp_sz
        assert alt_pred == exp_alt and exact_mu != alt_pred
        print(f"alt {label}: |I|={iv_sz}, exact={exact_mu}, variant={alt_pred}")

    for kw_name, kw in [
        ("flipped_i0", dict(i0_mode="flipped")),
        ("beta_after_zero", dict(beta_after_zero=True)),
        ("eps_before_zero", dict(eps_after_zero=False)),
        ("half_le", dict(half_le=True)),
    ]:
        alt_ex = con_top_pred(ex_stat, 4, **kw)
        assert alt_ex == 73
    print("Example 12: all 4 alternative readings also return +73 != +106")

    # 5. Exhaustive check n=6..15 confirming first failures occur at n=15.
    total_6_14 = 0
    for n in range(6, 16):
        checked = 0
        fails = 0
        for mask in range(1 << n):
            w = tuple((mask >> i) & 1 for i in range(n))
            pi = bin_to_perm(w)
            if sum(1 for i in range(n - 1) if pi[i] > pi[i + 1]) != 1:
                continue
            for m in range(1, (n >> 1) + 1):
                wm = perm_to_bin(M_perm(m))
                if not is_subword(wm, w):
                    continue
                checked += 1
                if bjorner_subword_mu(wm, w) != con_top_pred(pi, m):
                    fails += 1
        if n <= 14:
            assert fails == 0, f"unexpected failure at n={n}"
            total_6_14 += checked
        else:
            assert checked == 114688 and fails == 48
            print(f"Exhaustive n=6..14: 0/{total_6_14} fails; n=15: {fails}/{checked} fails")
    assert total_6_14 == 98256

    print("PASS")


if __name__ == "__main__":
    main()
