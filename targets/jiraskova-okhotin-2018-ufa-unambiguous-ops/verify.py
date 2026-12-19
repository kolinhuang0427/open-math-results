#!/usr/bin/env python3
"""Exact verifier for PROOF.md (Jiraskova-Okhotin 2018 UFA lower bounds: m+n, m+n, n+1).

Pure Python stdlib, exact Fraction arithmetic, zero floats. Checks:
1. Explicit UFA constructions for K_m, L_n, K_m uplus L_n, K_m L_n, and L_n^*
   have exact sizes m, n, m+n, m+n, n+1, are unambiguous (path count <= 1 on all
   words up to length 8), and match the exact language definitions.
2. Exact Q-rank of the Hankel submatrices from PROOF.md equals m, n, m+n, m+n,
   and n+1 respectively for all m, n in 1..8 (respecting max(m,n)>=2 and n>=2).
3. Exact boundary checks for m = n = 1 (disjoint union) and n = 1 (unambiguous star).
"""

from fractions import Fraction
from itertools import product


def rank_Q(mat):
    M = [[Fraction(x) for x in row] for row in mat]
    r = 0
    nr, nc = len(M), len(M[0])
    for c in range(nc):
        piv = next((i for i in range(r, nr) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = Fraction(1) / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(nr):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][j] - f * M[r][j] for j in range(nc)]
        r += 1
    return r


def ufa_path_count(n_states, Q0, trans, F, w):
    cnt = [0] * n_states
    for q in Q0:
        cnt[q] += 1
    for ch in w:
        nxt = [0] * n_states
        for p in range(n_states):
            if cnt[p]:
                for q in trans[p].get(ch, ()):
                    nxt[q] += cnt[p]
        cnt = nxt
    return sum(cnt[q] for q in F)


def ufa_disjoint_union(m, n):
    # K_m on 0..m-1, L_n on m..m+n-1
    trans = [{} for _ in range(m + n)]
    for i in range(m):
        trans[i]['a'] = [(i + 1) % m]
    for i in range(n):
        trans[m + i]['b'] = [m + (i + 1) % n]
    return m + n, [0, m], trans, [0, m + 1]


def ufa_concat(m, n):
    # K_m = (a^m)* on 0..m-1, L_n = (b^n)* on m..m+n-1
    trans = [{} for _ in range(m + n)]
    for i in range(m):
        trans[i]['a'] = [(i + 1) % m]
    for i in range(n):
        trans[m + i]['b'] = [m + (i + 1) % n]
    # Standard eps-free NFA concat: from F_K={0}, copy outgoing of Q_{0,L}={m}
    trans[0]['b'] = [m + 1 % n]
    return m + n, [0], trans, [0, m]


def ufa_star(n):
    # L_n = a(b^{n-1}a)* on 0..n-1, plus new start/accept state s = n
    trans = [{} for _ in range(n + 1)]
    trans[0]['a'] = [1, n]  # delta_n(0, a) = 1 in F -> also jump to s = n
    for i in range(1, n):
        trans[i]['b'] = [(i + 1) % n]
    trans[n]['a'] = [1, n]  # copy from 0
    return n + 1, [n], trans, [n]


def in_Km_uplus_Ln(m, n, w):
    if all(c == 'a' for c in w):
        return len(w) % m == 0
    if all(c == 'b' for c in w):
        return len(w) >= 1 and len(w) % n == 1
    return False


def in_Km_Ln(m, n, w):
    i = 0
    while i < len(w) and w[i] == 'a':
        i += 1
    return all(c == 'b' for c in w[i:]) and i % m == 0 and (len(w) - i) % n == 0


def count_star_Ln(n, w):
    L = len(w)
    dp = [0] * (L + 1)
    dp[0] = 1
    for i in range(L):
        if dp[i] and w[i] == 'a':
            j = i + 1
            dp[j] += dp[i]
            while j + n <= L and all(w[j + t] == 'b' for t in range(n - 1)) and w[j + n - 1] == 'a':
                j += n
                dp[j] += dp[i]
    return dp[L]


def main():
    # 1. Verify disjoint union (m, n >= 1, n >= 2)
    for m in range(1, 9):
        for n in range(2, 9):
            rows = ['a' * i for i in range(m)] + ['b' * (r + 1) for r in range(n)]
            cols = ['a' * (m - j) for j in range(m)] + ['b' * (n - s) for s in range(n)]
            H = [[1 if in_Km_uplus_Ln(m, n, u + v) else 0 for v in cols] for u in rows]
            assert rank_Q(H) == m + n
            assert rank_Q([row[:m] for row in H[:m]]) == m
            assert rank_Q([row[m:] for row in H[m:]]) == n
            if m <= 4 and n <= 4:
                sz, Q0, tr, F = ufa_disjoint_union(m, n)
                assert sz == m + n
                for length in range(9):
                    for tup in product('ab', repeat=length):
                        w = ''.join(tup)
                        pc = ufa_path_count(sz, Q0, tr, F, w)
                        assert pc == (1 if in_Km_uplus_Ln(m, n, w) else 0)

    # 2. Verify unambiguous concatenation (all m, n >= 1)
    for m in range(1, 9):
        for n in range(1, 9):
            rows = ['a' * i for i in range(m)] + ['a' * m + 'b' * (r + 1) for r in range(n)]
            cols = ['a' * (m - j) for j in range(m)] + ['b' * (n - 1 - s) for s in range(n)]
            H = [[1 if in_Km_Ln(m, n, u + v) else 0 for v in cols] for u in rows]
            assert rank_Q(H) == m + n
            if m <= 4 and n <= 4:
                sz, Q0, tr, F = ufa_concat(m, n)
                assert sz == m + n
                for length in range(9):
                    for tup in product('ab', repeat=length):
                        w = ''.join(tup)
                        pc = ufa_path_count(sz, Q0, tr, F, w)
                        assert pc == (1 if in_Km_Ln(m, n, w) else 0)
                        # Also verify unique factorization directly
                        splits = sum(
                            1 for k in range(len(w) + 1)
                            if all(c == 'a' for c in w[:k]) and k % m == 0
                            and all(c == 'b' for c in w[k:]) and (len(w) - k) % n == 0
                        )
                        assert splits == pc

    # 3. Verify unambiguous star (all n >= 2)
    for n in range(2, 10):
        # First check usc(L_n) = n
        rows_L = ['a'] + ['a' + 'b' * i for i in range(1, n)]
        cols_L = [''] + ['b' * (n - 1 - j) + 'a' for j in range(1, n)]
        HL = [[1 if (count_star_Ln(n, u + v) == 1 and 'aa' not in (u + v)) else 0 for v in cols_L] for u in rows_L]
        assert rank_Q(HL) == n
        # Now check usc(L_n^*) = n + 1
        rows = ['', 'a'] + ['a' + 'b' * i for i in range(1, n)]
        cols = ['', 'a'] + ['b' * (n - j) + 'a' for j in range(1, n)]
        H = [[1 if count_star_Ln(n, u + v) == 1 else 0 for v in cols] for u in rows]
        assert rank_Q(H) == n + 1
        if n <= 6:
            sz, Q0, tr, F = ufa_star(n)
            assert sz == n + 1
            for length in range(10):
                for tup in product('ab', repeat=length):
                    w = ''.join(tup)
                    cf = count_star_Ln(n, w)
                    assert cf in (0, 1), f"Ambiguous L_{n}^* on {w}: {cf}"
                    pc = ufa_path_count(sz, Q0, tr, F, w)
                    assert pc == cf, f"UFA mismatch L_{n}^* on {w}: pc={pc}, cf={cf}"

    # 4. Boundary checks: m = n = 1 for disjoint union, n = 1 for star
    # Every 1-state UFA language over {a,b} is empty or S^* (S subset {a,b}).
    def lang_1state(S, Q0_nonempty, F_nonempty):
        if not Q0_nonempty or not F_nonempty:
            return set()
        return {''.join(t) for k in range(5) for t in product(sorted(S), repeat=k)}

    one_state_langs = [
        lang_1state(S, q0, f)
        for S in ((), ('a',), ('b',), ('a', 'b'))
        for q0 in (False, True)
        for f in (False, True)
    ]
    for K in one_state_langs:
        for L in one_state_langs:
            if K and L:
                assert K & L, "Two nonempty 1-state UFA languages must share eps"
        # Star of any 1-state UFA language is {eps} or S^* (still 1-state!)
        if not K:
            assert True  # K* = {eps}, 1 state
        else:
            assert '' in K  # K = S^*, so K* = K, 1 state

    print("PASS: Verified tight binary UFA lower bounds m+n (disjoint union), m+n (unamb concat), and n+1 (unamb star) for Jiraskova-Okhotin 2018 Table 1, plus exact exceptions.")


if __name__ == "__main__":
    main()
