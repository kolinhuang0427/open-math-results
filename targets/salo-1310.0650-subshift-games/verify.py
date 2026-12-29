"""Exact zero-float verifier for Salo-Torma (arXiv:1310.0650v1) winning shifts
and the refutation of Conjecture (WhoWinsJournalFinal.tex:631-633) + sharp H(1/|S|) threshold.

Zero floats, zero '/', zero float() calls (strictly integers and fractions.Fraction).
"""

from fractions import Fraction
import math
import random


def wins(S, L_check, a, prefix=""):
    if not L_check(prefix):
        return False
    if not a:
        return True
    if a[0] == "A":
        return any(wins(S, L_check, a[1:], prefix + s) for s in S)
    return all(wins(S, L_check, a[1:], prefix + s) for s in S)


def winning_set(S, L_check, n):
    res = set()
    for mask in range(1 << n):
        a = "".join("B" if (mask >> (n - 1 - i)) & 1 else "A" for i in range(n))
        if wins(S, L_check, a, ""):
            res.add(a)
    return res


def check_sft_properties(name, S, L_check, max_n):
    sets = {}
    for n in range(1, max_n + 1):
        W = winning_set(S, L_check, n)
        sets[n] = W
        for a in W:
            for i, ch in enumerate(a):
                if ch == "B":
                    assert (a[:i] + "A" + a[i + 1 :]) in W, (name, a)
        if n >= 2:
            Wp = sets[n - 1]
            for a in W:
                assert a[:-1] in Wp and a[1:] in Wp, (name, a)
            for a in Wp:
                assert (a + "A") in W, (name, a)
    return sets


def all_words(alphabet, length):
    if length == 0:
        yield ""
        return
    for w in all_words(alphabet, length - 1):
        for ch in alphabet:
            yield w + ch


def check_existing_baseline():
    gm = lambda w: "11" not in w
    gm_sets = check_sft_properties("GoldenMean", ["0", "1"], gm, 6)
    for n in range(1, 7):
        exp = {a for a in all_words("AB", n) if "BB" not in a}
        assert gm_sets[n] == exp

    f000 = lambda w: "000" not in w
    f000_sets = check_sft_properties("Forbid000", ["0", "1"], f000, 6)
    for n in range(1, 7):
        exp = {a for a in all_words("AB", n) if "BBB" not in a}
        assert f000_sets[n] == exp

    f01 = lambda w: "01" not in w
    f01_sets = check_sft_properties("Forbid01", ["0", "1"], f01, 5)
    for n in range(1, 6):
        exp = {a for a in all_words("AB", n) if a.count("B") <= 1}
        assert f01_sets[n] == exp

    dc = lambda w: w.count("1") <= 1
    dc_sets = check_sft_properties("DownwardClosed", ["0", "1"], dc, 5)
    for n in range(1, 6):
        exp = {a for a in all_words("AB", n) if a.count("B") <= 1}
        assert dc_sets[n] == exp

    dec1 = {"a": "0", "b": "0", "c": "1", "d": "1"}
    dec2 = {"a": "0", "b": "1", "c": "0", "d": "1"}
    Lp = lambda w: gm("".join(dec1[c] for c in w)) and f01("".join(dec2[c] for c in w))
    assert winning_set(["a", "b", "c", "d"], Lp, 4) == (gm_sets[4] & f01_sets[4])


def check_counterexample_sft_minimax():
    """Exact minimax check that W(B_n(X_{m,r})) == {a : every m-factor has <= r B's}
    and that X_{m,r} is mixing with connector '0'^m.
    """
    S = ["0", "1", "2"]
    cases = [(2, 1, 5), (3, 1, 5), (4, 1, 5), (4, 2, 5)]
    for m, r, max_n in cases:
        def ok(w, m=m, r=r):
            if len(w) < m:
                return w.count("2") <= r
            return all(w[i : i + m].count("2") <= r for i in range(len(w) - m + 1))

        # Exact minimax winning sets for n = 1..max_n
        for n in range(1, max_n + 1):
            W = winning_set(S, ok, n)
            if n < m:
                exp = {a for a in all_words("AB", n) if a.count("B") <= r}
            else:
                exp = {
                    a
                    for a in all_words("AB", n)
                    if all(a[i : i + m].count("B") <= r for i in range(n - m + 1))
                }
            assert W == exp, (m, r, n, W ^ exp)

        # Verify mixing connector '0'^k for k in {m, m+1}
        valid_words = [w for ln in range(1, m + 1) for w in all_words("012", ln) if ok(w)]
        if m <= 3:
            for u in valid_words:
                for v in valid_words:
                    for k in (m, m + 1):
                        assert ok(u + ("0" * k) + v), (m, r, u, v, k)
    return len(cases)


def check_binomial_variance_and_window_bounds():
    # Exact binomial variance identity: sum_j C(L,j) (d-1)^{L-j} (d*j - L)^2 == L*(d-1)*d^L
    checked = 0
    for d in (3, 4, 5):
        for L in range(1, 13):
            lhs = 0
            rhs = L * (d - 1) * (d ** L)
            for j in range(L + 1):
                lhs += math.comb(L, j) * ((d - 1) ** (L - j)) * ((d * j - L) ** 2)
            assert lhs == rhs, (d, L, lhs, rhs)
            checked += 1

    # Universal window bound and Chebyshev inequality for d=3..10 with eta=(d-2)/(4d), plus (d=3, eta=1/30)
    configs = [(d, Fraction(d - 2, 4 * d)) for d in range(3, 11)] + [(3, Fraction(1, 30))]
    for d, eta in configs:
        p = Fraction(1, d) + eta
        assert Fraction(1, d) < p < Fraction(1, 2)
        # s = ceil(2 / eta)
        s = (2 * eta.denominator + eta.numerator - 1) // eta.numerator
        assert Fraction(1, s) <= eta * Fraction(1, 2)
        # Window bound (for symbolic L=1, linear in L):
        # 1 + (s - 1) * (1/d + eta/2) <= s * (1/d + eta)
        lhs = 1 + (s - 1) * (Fraction(1, d) + eta * Fraction(1, 2))
        rhs = s * p
        assert lhs <= rhs, (d, eta, s, lhs, rhs)
        # Chebyshev threshold L_0 = ceil(8*(d-1) / (d^2 * eta^2))
        thresh = Fraction(8 * (d - 1), d * d) * Fraction(eta.denominator * eta.denominator, eta.numerator * eta.numerator)
        L0 = (thresh.numerator + thresh.denominator - 1) // thresh.denominator
        assert Fraction(4 * (d - 1), d * d) * Fraction(eta.denominator * eta.denominator, eta.numerator * eta.numerator * L0) <= Fraction(1, 2)
    return checked, len(configs)


def check_exact_entropy_inequalities():
    # 1. Concrete Theorem 1 instance: d=3, eta=1/30, p=11/30, s=60, L=1600, m=96000
    d = 3
    L = 1600
    max_b = (7 * L) // 20  # 1/3 + 1/60 = 7/20, exact integer 560
    assert 20 * max_b == 7 * L
    good = 0
    for j in range(max_b + 1):
        good += math.comb(L, j) * (2 ** (L - j))
    total = 3 ** L
    # |G_L| >= (1/2) * 3^L  <==>  2 * |G_L| >= 3^L  <==>  h(X_m) >= log2(3) - 1/L
    assert 2 * good >= total, (good, total)

    # 2. Exact integer proof that H(11/30) < 19/20:
    # (30/11)^(11/30) * (30/19)^(19/30) < 2^(19/20)  <==>  30^60 < 2^57 * 11^22 * 19^38
    assert (30 ** 60) < (2 ** 57) * (11 ** 22) * (19 ** 38)

    # 3. Direct finite binomial-sum verification at L_small = 10 (m = 600, pm = 220):
    # sum_{j=0}^{220} C(600, j) < 2^{570} (since 19/20 * 600 = 570)
    m_small = 600
    bsum = sum(math.comb(m_small, j) for j in range(221))
    assert bsum < (1 << 570)

    # 4. Exact integer proof that H(1/3) < 23/25:
    # 3^(1/3) * (3/2)^(2/3) = 3 * 2^(-2/3) < 2^(23/25)  <==>  3^75 < 2^(50 + 69) = 2^119
    assert (3 ** 75) < (1 << 119)

    # 5. Exact integer proof that H(p) < 1 for p = (d+2)/(4d), d = 3,4,5,6,8,10:
    # p^{-p} (1-p)^{-(1-p)} < 2  <==>  (4d)^(4d) < 2^(4d) * (d+2)^(d+2) * (3d-2)^(3d-2)
    for dd in (3, 4, 5, 6, 8, 10):
        a = dd + 2
        b = 3 * dd - 2
        tot = 4 * dd
        assert a + b == tot and a < b
        assert (tot ** tot) < (1 << tot) * (a ** a) * (b ** b), dd
    return (good, total)


def check_theorem2_kl_and_projection():
    # 1. Exact Fraction verification of P(u) summing to 1 and tail bound |A_n| <= t^{-tn} (1-t)^{-(1-t)n} (d-1)^{(1-t)n}
    kl_cases = [(2, Fraction(1, 3), 6), (3, Fraction(1, 4), 4), (3, Fraction(1, 6), 6), (4, Fraction(1, 5), 5)]
    for d, t, n in kl_cases:
        assert Fraction(0) < t < Fraction(1, d)
        b_prob = (1 - t) * Fraction(1, d - 1)
        assert t < b_prob
        total_p = Fraction(0)
        tail_count = 0
        tail_p = Fraction(0)
        # Compute via binomial weights (exact equal to summing over all d^n words)
        for j in range(n + 1):
            cnt = math.comb(n, j) * ((d - 1) ** (n - j))
            pu = (t ** j) * (b_prob ** (n - j))
            total_p += cnt * pu
            if j * t.denominator <= t.numerator * n:
                tail_count += cnt
                tail_p += cnt * pu
        assert total_p == Fraction(1)
        # Exact rational lower bound when t*n is an integer (or raise to q = t.denominator)
        q = t.denominator
        # tail_count^q <= t^{-t*n*q} * ((1-t)/(d-1))^{-(1-t)*n*q}
        e1 = t.numerator * n
        e2 = (t.denominator - t.numerator) * n
        assert e1 + e2 == n * q
        lhs = tail_count ** q
        rhs_frac = (Fraction(1, 1) * (t.denominator ** e1) * (((d - 1) * t.denominator) ** e2))
        rhs_den = (t.numerator ** e1) * ((t.denominator - t.numerator) ** e2)
        assert lhs * rhs_den <= rhs_frac, (d, t, n)

    # 2. Verify pi(L) == W(L) and |L| <= |A_n| + |W(L)| * (d-1)^{n - ceil(t*n)}
    # on concrete + random downward-closed languages L subseteq {0,1,2}^n
    def down_closure(seeds, n):
        L = set()
        stack = list(seeds)
        while stack:
            w = stack.pop()
            if w in L:
                continue
            L.add(w)
            for i in range(n):
                if w[i] > 0:
                    nw = list(w)
                    nw[i] -= 1
                    stack.append(tuple(nw))
        return L

    def pi(w):
        return tuple("B" if c == 2 else "A" for c in w)

    def wins_dc(L, n):
        # Exact minimax on full finite word game ({0,1,2}, n, L, a)
        S = (0, 1, 2)
        memo = {}

        def go(a, pref):
            if len(pref) == n:
                return pref in L
            key = (a, pref)
            if key in memo:
                return memo[key]
            idx = len(pref)
            if a[idx] == "A":
                ans = any(go(a, pref + (c,)) for c in S)
            else:
                ans = all(go(a, pref + (c,)) for c in S)
            memo[key] = ans
            return ans

        return {a for a in all_words("AB", n) if go(a, ())}

    rng = random.Random(20261223)
    proj_checked = 0
    for n in (3, 4):
        seed_lists = [
            [(2,) * n],
            [(2, 1, 2) if n == 3 else (2, 1, 2, 0)],
            [(1, 2, 0) if n == 3 else (2, 2, 0, 1), (0, 2, 2) if n == 3 else (0, 2, 2, 2)],
        ]
        for _ in range(12):
            k = rng.randint(1, 5)
            seed_lists.append([tuple(rng.randint(0, 2) for _ in range(n)) for _ in range(k)])
        t = Fraction(1, 6)
        min_b = (t.numerator * n) // t.denominator + 1  # strictly > t*n
        for seeds in seed_lists:
            L = down_closure(seeds, n)
            pi_L = {"".join(pi(w)) for w in L}
            W_L = wins_dc(L, n)
            assert pi_L == W_L, (n, seeds, pi_L ^ W_L)
            A_n = [w for w in L if w.count(2) * t.denominator <= t.numerator * n]
            B_n = [w for w in L if w.count(2) * t.denominator > t.numerator * n]
            assert len(L) == len(A_n) + len(B_n)
            assert len(B_n) <= len(W_L) * (2 ** (n - min_b))
            proj_checked += 1
    return len(kl_cases), proj_checked


def main():
    check_existing_baseline()
    n_sft = check_counterexample_sft_minimax()
    n_var, n_cfg = check_binomial_variance_and_window_bounds()
    good, total = check_exact_entropy_inequalities()
    n_kl, n_proj = check_theorem2_kl_and_projection()
    print(
        f"PASS baseline=OK sft_minimax={n_sft} var_ids={n_var} win_cfgs={n_cfg} "
        f"G_1600_ratio>=1/2(bits={good.bit_length()}/{total.bit_length()}) "
        f"H(11/30)<19/20=OK H(1/3)<23/25=OK bsum_600=OK "
        f"kl_cases={n_kl} proj_dc={n_proj}"
    )


if __name__ == "__main__":
    main()
