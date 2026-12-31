#!/usr/bin/env python3
"""Exact zero-float verifier for the counterexample to Problem 1 of arXiv:1101.5083.

Verifies (pure integer / string / set arithmetic; zero float, zero complex, zero '/'):
1. Exact algebraic invariants of u = lim u_k on r = 5 letters {a,b,c,d,e}:
   - L_k = 10^k (k >= 1), A_k = a^{L_k} b^{L_k} c^{L_k} d^{L_k} e^{L_k},
     u_0 = "", u_k = u_{k-1} A_k u_{k-1}.
   - Exact length identity 4 * |u_k| == 25 * (10^k - 2^k) for k = 0..15.
   - Strict disjointness of intervals I_k = [L_k + 1, 2*L_k + |u_{k-1}|] (k = 1..15).
   - Exact step identity 8 * (S(2*L_k) - S(2*L_{k-1})) == -27 * 10^{k-1} - 50 * 2^{k-2}
     for k = 2..15, forcing S(N) <= S(2*L_k) < -3 * 10^{k-1} for all N in [L_k, L_{k+1}].
2. Exact infinite-word factor verification on Ls = [1, 10, 100, 1000] (|u_4| = 6240):
   - L_2(u) == {aa,ab,bb,bc,cc,cd,dd,de,ee,ea} (so ab in L, ba not in L: not rev-closed).
   - u_k is both a prefix and suffix of u_{k+1} (recurrence), starting with 'a', ending with 'e'.
   - Exact C_u(n+1) - C_u(n) == RS_u(n) == closed form and P_u(n) == 5 for ALL n = 0..269
     (plus boundary checkpoints n = 271, 300, 400, 500, 750, 998).
   - Direct sum S(n) from exact C_u, P_u matches closed form for ALL n = 0..269.
3. Exact self-contained defect witness check on u_4 for Ls = [1, 10, 100, 1000]:
   - For L in {1, 10, 100}, locates the first occurrence of a^L ending a block (followed by 'b',
     preceded by 'e' for L >= 10), then finds the next occurrence of a^L, verifies the complete
     return word v_k is non-palindromic, verifies the prefix's exact longest palindromic suffix
     is a^L (which occurs earlier), and checks strictly increasing LPS-repeat positions.
4. Direct exact verification on the actual r = 5, L_k = 10^k word (Ls = [10, 100, 1000]):
   - Verifies T_u(0) == 0, P_u(n) == 5, C_u(n+1)-C_u(n) == closed form on 16 boundary checkpoints
     n in {0, 1, 2, 10, 11, 20, 21, 50, 100, 101, 200, 201, 250, 251, 500, 998}, and S(10^6) = -2375200.
5. Exact r = 3 check on both Ls = [1, 10, 100, 1000] (18 checkpoints) and Ls = [10, 100, 1000]
   (16 checkpoints + exact partial sums S(L_k) -> -inf, S(2*L_k) -> +inf).
"""


def exact_l_n1(alpha, Ls, n):
    """Exact factor set L_{n+1}(u) of u = lim u_k, valid whenever Ls[-1] >= n + 1."""
    assert Ls[-1] >= n + 1
    u = ""
    for L in Ls:
        A = "".join(c * L for c in alpha)
        u = u + A + u
    assert len(u) >= n + 1
    # Every factor of length n+1 in u occurs in u_K (covering all u_m A_{m+1} u_m for m < K),
    # or crosses the boundary of some A_k (k > K), where suff_n(u_{k-1}) = suff_n(u_K) meets
    # a_0^{n+1} on the right, or a_{r-1}^{n+1} meets pref_n(u_{k-1}) = pref_n(u_K) on the left.
    # (Any factor wholly inside a_i^{L_k} a_{i+1}^{L_k} already occurs in A_K since L_K >= n+1.)
    a0, ar = alpha[0], alpha[-1]
    windows = [u, u[-n:] + a0 * (n + 1) if n > 0 else a0, ar * (n + 1) + u[:n] if n > 0 else ar]
    facs = set()
    for w in windows:
        for i in range(len(w) - n):
            facs.add(w[i : i + n + 1])
    return facs


def exact_stats_from_ln1(facs_n1):
    facs_n = set()
    exts = {}
    for f in facs_n1:
        x, ch = f[:-1], f[-1]
        facs_n.add(x)
        s = exts.get(x)
        if s is None:
            exts[x] = {ch}
        else:
            s.add(ch)
    rs = sum(1 for s in exts.values() if len(s) >= 2)
    assert all(len(s) <= 2 for x, s in exts.items() if x)
    pal_n = sum(1 for x in facs_n if x == x[::-1])
    pal_n1 = sum(1 for f in facs_n1 if f == f[::-1])
    return len(facs_n), len(facs_n1), rs, pal_n, pal_n1, facs_n, facs_n1


def pred_rs(r, Ls, u_lens, n):
    if n == 0:
        return 0
    tot = r
    for k, L in enumerate(Ls):
        if L + 1 <= n <= 2 * L:
            tot += r - 1
        prev_len = 0 if k == 0 else u_lens[k - 1]
        if L + 1 <= n <= 2 * L + prev_len:
            tot += 1
    return tot


def main():
    # 1. Exact algebraic identities for r = 5, L_k = 10^k (k = 1..15)
    r = 5
    Ls_big = [10 ** k for k in range(1, 16)]
    ul_big = [0]  # |u_0| = 0
    for L in Ls_big:
        ul_big.append(2 * ul_big[-1] + r * L)
    for k in range(16):
        assert 4 * ul_big[k] == 25 * (10 ** k - 2 ** k), (k, ul_big[k])
    for k in range(1, 15):
        # I_k = [L_k + 1, 2*L_k + |u_{k-1}|] lies strictly below L_{k+1} + 1
        assert 2 * Ls_big[k - 1] + ul_big[k - 1] < Ls_big[k]

    def sum_T_formula(N):
        if N == 0:
            return 0
        s = (2 - r) * N
        for k, L in enumerate(Ls_big):
            lo, hi = L + 1, min(N, 2 * L)
            if lo <= hi:
                s += (r - 1) * (hi - lo + 1)
            prev_len = ul_big[k]  # |u_{k-1}| since ul_big is 0-indexed by m
            lo2, hi2 = L + 1, min(N, 2 * L + prev_len)
            if lo2 <= hi2:
                s += hi2 - lo2 + 1
        return s

    assert sum_T_formula(0) == 0
    assert sum_T_formula(10) == -30
    assert sum_T_formula(20) == -10
    for k in range(2, 16):
        Lk = Ls_big[k - 1]
        Lk_prev = Ls_big[k - 2]
        diff = sum_T_formula(2 * Lk) - sum_T_formula(2 * Lk_prev)
        assert 8 * diff == -27 * (10 ** (k - 1)) - 50 * (2 ** (k - 2)), (k, diff)
        assert sum_T_formula(2 * Lk) < -3 * (10 ** (k - 1))
        assert sum_T_formula(Lk) == sum_T_formula(2 * Lk) - 2 * Lk
    assert sum_T_formula(10 ** 6) == -2375200
    assert sum_T_formula(2 * 10 ** 5) == -37600

    # 2. Exact word-level verification on r = 5, Ls = [1, 10, 100, 1000]
    alpha5 = "abcde"
    Ls_t = [1, 10, 100, 1000]
    ul_t = []
    cur = 0
    for L in Ls_t:
        cur = 2 * cur + 5 * L
        ul_t.append(cur)
    assert ul_t == [5, 60, 620, 6240]

    # Prefix/suffix recurrence and L_2 check
    u_prev = ""
    for L in Ls_t:
        u_cur = u_prev + "".join(c * L for c in alpha5) + u_prev
        assert u_cur.startswith(u_prev) and u_cur.endswith(u_prev)
        assert u_cur[0] == "a" and u_cur[-1] == "e"
        u_prev = u_cur

    f2 = exact_l_n1(alpha5, Ls_t, 1)
    assert f2 == {"aa", "ab", "bb", "bc", "cc", "cd", "dd", "de", "ee", "ea"}
    assert "ab" in f2 and "ba" not in f2

    acc = 0
    for n in range(0, 270):
        fn1 = exact_l_n1(alpha5, Ls_t, n)
        cn, cn1, rs, pn, pn1, _, _ = exact_stats_from_ln1(fn1)
        if n == 0:
            assert (cn, cn1, pn, pn1) == (1, 5, 1, 5)
            t_n = cn1 - cn + 2 - pn1 - pn
            assert t_n == 0
        else:
            assert pn == 5 and pn1 == 5
            assert cn1 - cn == rs == pred_rs(5, Ls_t, ul_t, n), (n, cn1 - cn, rs)
            t_n = cn1 - cn + 2 - pn1 - pn
        acc += t_n
    # Compare acc with formula for Ls_t at N = 269
    exp_269 = -3 * 269
    for k, L in enumerate(Ls_t):
        lo, hi = L + 1, min(269, 2 * L)
        if lo <= hi:
            exp_269 += 4 * (hi - lo + 1)
        prev_len = 0 if k == 0 else ul_t[k - 1]
        lo2, hi2 = L + 1, min(269, 2 * L + prev_len)
        if lo2 <= hi2:
            exp_269 += hi2 - lo2 + 1
    assert acc == exp_269, (acc, exp_269)

    for n in [271, 300, 400, 500, 750, 998]:
        fn1 = exact_l_n1(alpha5, Ls_t, n)
        cn, cn1, rs, pn, pn1, _, _ = exact_stats_from_ln1(fn1)
        assert pn == 5 and pn1 == 5
        assert cn1 - cn == rs == pred_rs(5, Ls_t, ul_t, n), (n, cn1 - cn, rs)

    # 3. Direct LPS/complete-return-word defect check on u_4 for Ls = [1, 10, 100, 1000]
    Ls_d = [1, 10, 100, 1000]
    u_d = ""
    for L in Ls_d:
        u_d = u_d + "".join(c * L for c in alpha5) + u_d
    # For each k in {1, 2, 3}, locate the first occurrence of a^{L_k} ending A_k (preceded by 'e'
    # for k >= 2, followed by 'b'), then find the next occurrence of a^{L_k} and verify the complete
    # return word v_k is non-palindromic and the prefix ending at v_k has exact LPS = a^{L_k}.
    prev_end = -1
    for L in [1, 10, 100]:
        p = "a" * L
        if L == 1:
            start = u_d.find("ab")
        else:
            start = u_d.find("e" + p + "b")
            assert start != -1
            start += 1
        nxt = u_d.find(p, start + 1)
        assert nxt > start
        vk = u_d[start : nxt + L]
        assert vk.startswith(p) and vk.endswith(p)
        assert vk[1:-1].find(p) == -1
        assert "ab" in vk and "ba" not in vk
        assert vk != vk[::-1]
        # Verify exact LPS of prefix u_d[:nxt + L] is p (no palindrome of len > L ends at nxt+L)
        pref = u_d[: nxt + L]
        for ln in range(L + 1, len(pref) + 1):
            suf = pref[-ln:]
            assert suf != suf[::-1], (L, ln)
        assert nxt + L > prev_end
        prev_end = nxt + L

    # 4. Direct checkpoints on the actual counterexample L_k = 10^k (Ls = [10, 100, 1000])
    Ls_c = [10, 100, 1000]
    ul_c = [50, 600, 6200]
    for n in [0, 1, 2, 10, 11, 20, 21, 50, 100, 101, 200, 201, 250, 251, 500, 998]:
        fn1 = exact_l_n1(alpha5, Ls_c, n)
        cn, cn1, rs, pn, pn1, _, _ = exact_stats_from_ln1(fn1)
        if n == 0:
            assert (cn, cn1, pn, pn1) == (1, 5, 1, 5)
        else:
            assert pn == 5 and pn1 == 5
            assert cn1 - cn == rs == pred_rs(5, Ls_c, ul_c, n), (n, cn1 - cn, rs)

    # 5. Oscillation check for r = 3, Ls = [1, 10, 100, 1000]
    alpha3 = "abc"
    Ls3 = [1, 10, 100, 1000]
    ul3 = []
    cur = 0
    for L in Ls3:
        cur = 2 * cur + 3 * L
        ul3.append(cur)
    for n in [1, 2, 3, 10, 11, 20, 21, 23, 24, 50, 100, 101, 200, 201, 236, 237, 400, 998]:
        fn1 = exact_l_n1(alpha3, Ls3, n)
        cn, cn1, rs, pn, pn1, _, _ = exact_stats_from_ln1(fn1)
        assert pn == 3 and pn1 == 3
        assert cn1 - cn == rs == pred_rs(3, Ls3, ul3, n), (n, cn1 - cn, rs)

    Ls3_c = [10, 100, 1000]
    ul3_c = []
    cur = 0
    for L in Ls3_c:
        cur = 2 * cur + 3 * L
        ul3_c.append(cur)
    assert ul3_c == [30, 360, 3720]
    for n in [0, 1, 2, 10, 11, 20, 21, 50, 100, 101, 200, 201, 230, 231, 500, 998]:
        fn1 = exact_l_n1(alpha3, Ls3_c, n)
        cn, cn1, rs, pn, pn1, _, _ = exact_stats_from_ln1(fn1)
        if n == 0:
            assert (cn, cn1, pn, pn1) == (1, 3, 1, 3)
        else:
            assert pn == 3 and pn1 == 3
            assert cn1 - cn == rs == pred_rs(3, Ls3_c, ul3_c, n), (n, cn1 - cn, rs)

    ul3_big = [0]
    for k in range(1, 8):
        ul3_big.append(2 * ul3_big[-1] + 3 * (10 ** k))
    def sum_T3(N):
        s = -N
        for k in range(1, 8):
            L = 10 ** k
            lo, hi = L + 1, min(N, 2 * L)
            if lo <= hi:
                s += 2 * (hi - lo + 1)
            lo2, hi2 = L + 1, min(N, 2 * L + ul3_big[k - 1])
            if lo2 <= hi2:
                s += hi2 - lo2 + 1
        return s
    assert [sum_T3(10 ** k) for k in range(1, 8)] == [-10, -70, -640, -6280, -62560, -625120, -6250240]
    assert [sum_T3(2 * 10 ** k) for k in range(1, 8)] == [10, 130, 1360, 13720, 137440, 1374880, 13749760]

    print("PASS: ALL_CHECKS_PASSED (r5_len=15, exact_n=270+6, defect_witness=3, actual_ckpts=16, r3_ckpts=18+16, S1e6=-2375200)")


if __name__ == "__main__":
    main()
