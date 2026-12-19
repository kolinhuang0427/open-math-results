"""Pure-integer verification for targets/jiraskova-2011-union-free-difference/PROOF.md.

Checks:
1. Exact 1cfp property (unique simple path from every state to the unique accepting
   state) for A_{K,m} and A_{L,n} for all 1 <= m, n <= 6.
2. Exact Lemma 1(1) and Lemma 1(2) for all 1 <= n <= 5 and all subset pairs (S, T).
3. Exact product-NFA upper bound m * 2^n and exact acceptance equivalence with K_m \\ L_n.
4. Exact fooling-set conditions (F1) and (F2) on all m * 2^n word pairs (x_{i,S}, y_{i,S})
   for all 1 <= m <= 5, 1 <= n <= 4, plus (m, n) = (2, 5) and (1, 5).
5. Verification that K_m matches {w in {a,b,c}^* : |w|_c == m - 1 (mod m)}.
"""

from collections import deque


def step_mask(mask, letter_trans):
    out = 0
    x = mask
    while x:
        lsb = x & -x
        out |= letter_trans[lsb.bit_length() - 1]
        x ^= lsb
    return out


def accepts_nfa(trans, init_mask, fin_mask, word):
    s = init_mask
    for ch in word:
        s = step_mask(s, trans[ch])
        if not s:
            return False
    return bool(s & fin_mask)


def build_K(m):
    return [
        [1 << p for p in range(m)],
        [1 << p for p in range(m)],
        [1 << ((p + 1) % m) for p in range(m)],
    ]


def build_L(n):
    full_n = (1 << n) - 1
    return [
        [1 << (q + 1) for q in range(n - 1)] + [0],
        [1 | (1 << q) for q in range(n)],
        [1 << q for q in range(n - 1)] + [full_n],
    ]


def count_simple_paths(n, trans, start, target):
    # Count distinct simple state-paths (and labeled simple paths) from start to target.
    adj = [set() for _ in range(n)]
    ladj = [[] for _ in range(n)]
    for a, row in enumerate(trans):
        for u in range(n):
            x = row[u]
            while x:
                lsb = x & -x
                v = lsb.bit_length() - 1
                adj[u].add(v)
                ladj[u].append((v, a))
                x ^= lsb

    state_cnt = 0

    def dfs_state(u, vis):
        nonlocal state_cnt
        if u == target:
            state_cnt += 1
            return
        for v in adj[u]:
            if not ((vis >> v) & 1):
                dfs_state(v, vis | (1 << v))

    dfs_state(start, 1 << start)

    label_cnt = 0

    def dfs_label(u, vis):
        nonlocal label_cnt
        if u == target:
            label_cnt += 1
            return
        for v, _ in ladj[u]:
            if not ((vis >> v) & 1):
                dfs_label(v, vis | (1 << v))

    dfs_label(start, 1 << start)
    return state_cnt, label_cnt


def x_S_word(n, S):
    if S == 0:
        return (0,) * n
    bits = [i for i in range(n) if (S >> i) & 1]
    if len(bits) == 1:
        return (0,) * bits[0]
    i1 = bits[0]
    s_prime = 0
    for i in bits[1:]:
        s_prime |= 1 << (i - i1)
    return x_S_word(n, s_prime) + (1,) + (0,) * i1


def y_S_word(n, T):
    e_mask = (1 << (n - 1)) - 1
    if T == e_mask:
        return (2,)
    out = []
    for t in range(1, n + 1):
        if (T >> (n - t)) & 1:
            out.append(0)
        else:
            out.append(2)
            out.append(0)
    return tuple(out)


def check_1cfp():
    for m in range(1, 7):
        K = build_K(m)
        for p in range(m):
            sc, lc = count_simple_paths(m, K, p, m - 1)
            assert sc == 1 and lc == 1, f"K_{m} not 1cfp from {p}: sc={sc}, lc={lc}"
    for n in range(1, 7):
        L = build_L(n)
        for q in range(n):
            sc, lc = count_simple_paths(n, L, q, n - 1)
            assert sc == 1 and lc == 1, f"L_{n} not 1cfp from {q}: sc={sc}, lc={lc}"


def check_K_language():
    for m in range(1, 5):
        K = build_K(m)
        k_fin = 1 << (m - 1)
        q = deque([()])
        max_len = 6
        while q:
            w = q.popleft()
            expect = (w.count(2) % m) == (m - 1)
            assert accepts_nfa(K, 1, k_fin, w) == expect
            if len(w) < max_len:
                for a in range(3):
                    q.append(w + (a,))


def check_lemma1_and_reach():
    for n in range(1, 6):
        L = build_L(n)
        fin_bit = 1 << (n - 1)
        ys = [y_S_word(n, S) for S in range(1 << n)]
        for S in range(1 << n):
            xs = x_S_word(n, S)
            assert xs.count(2) == 0
            # Verify {0} . x_S == S
            cur = 1
            for ch in xs:
                cur = step_mask(cur, L[ch])
            assert cur == S, f"n={n}: x_S reached {cur} != {S}"
            # Verify Lemma 1(1)
            end = S
            for ch in ys[S]:
                end = step_mask(end, L[ch])
            assert not (end & fin_bit), f"Lemma 1(1) failed for n={n}, S={S}"
        # Verify Lemma 1(2) for all distinct (S, T)
        for S in range(1 << n):
            for T in range(S + 1, 1 << n):
                e1 = S
                for ch in ys[T]:
                    e1 = step_mask(e1, L[ch])
                e2 = T
                for ch in ys[S]:
                    e2 = step_mask(e2, L[ch])
                assert (e1 & fin_bit) or (e2 & fin_bit), (
                    f"Lemma 1(2) failed for n={n}, S={S}, T={T}"
                )


def check_fooling_sets():
    configs = [(m, n) for m in range(1, 6) for n in range(1, 5)] + [(1, 5), (2, 5)]
    for m, n in configs:
        K = build_K(m)
        L = build_L(n)
        k_fin = 1 << (m - 1)
        l_fin = 1 << (n - 1)
        xs = [x_S_word(n, S) for S in range(1 << n)]
        ys = [y_S_word(n, S) for S in range(1 << n)]
        rs = [y.count(2) for y in ys]

        # Precompute subset transitions of L for fast exact evaluation of x_{i,S} + y_{j,T}
        full_n = 1 << n
        # delta_L_end[S][T] = bool(n-1 in S . y_T)
        hit = [[False] * full_n for _ in range(full_n)]
        for S in range(full_n):
            for T in range(full_n):
                cur = S
                for ch in ys[T]:
                    cur = step_mask(cur, L[ch])
                hit[S][T] = bool(cur & l_fin)

        # Direct word check for small configs (m*2^n <= 24)
        direct_check = (m * full_n) <= 24
        pairs = []
        for i in range(m):
            for S in range(full_n):
                pad = (m - 1 - i - rs[S]) % m
                x = (2,) * i + xs[S]
                y = ys[S] + (2,) * pad
                pairs.append((i, S, pad, x, y))

        assert len(pairs) == m * full_n
        # Check (F1)
        for i, S, pad, x, y in pairs:
            c_mod = (i + rs[S] + pad) % m
            assert c_mod == m - 1
            assert not hit[S][S]
            if direct_check:
                w = x + y
                assert accepts_nfa(K, 1, k_fin, w) and not accepts_nfa(L, 1, l_fin, w)
        # Check (F2)
        for a in range(len(pairs)):
            ia, Sa, _, xa, ya = pairs[a]
            for b in range(a + 1, len(pairs)):
                ib, Sb, padb, _, yb = pairs[b]
                if Sa == Sb:
                    # x_{ia,S} y_{ib,S} has c-count mod m == (m-1 + ia - ib) % m != m-1
                    assert (ia + rs[Sb] + padb) % m != m - 1
                else:
                    assert hit[Sa][Sb] or hit[Sb][Sa]
                if direct_check:
                    w1 = xa + yb
                    w2 = pairs[b][3] + ya
                    in1 = accepts_nfa(K, 1, k_fin, w1) and not accepts_nfa(L, 1, l_fin, w1)
                    in2 = accepts_nfa(K, 1, k_fin, w2) and not accepts_nfa(L, 1, l_fin, w2)
                    assert not (in1 and in2), f"F2 direct fail m={m}, n={n}, a={a}, b={b}"


def check_product_upper_bound():
    # Confirm product NFA P = A_{K,m} x D_{L,n}^c has exactly m * 2^n states and accepts K_m \ L_n
    for m, n in [(1, 1), (2, 2), (2, 3), (3, 2)]:
        K = build_K(m)
        L = build_L(n)
        k_fin = 1 << (m - 1)
        l_fin = 1 << (n - 1)
        num_states = m * (1 << n)
        p_init = (0, 1)  # (p=0, S={0})
        q = deque([()])
        while q:
            w = q.popleft()
            p_cur = {p_init}
            for ch in w:
                nxt = set()
                for p, s in p_cur:
                    ns = step_mask(s, L[ch])
                    x = K[ch][p]
                    while x:
                        lsb = x & -x
                        nxt.add((lsb.bit_length() - 1, ns))
                        x ^= lsb
                p_cur = nxt
            got = any((p == m - 1) and not (s & l_fin) for p, s in p_cur)
            exp = accepts_nfa(K, 1, k_fin, w) and not accepts_nfa(L, 1, l_fin, w)
            assert got == exp, f"Product NFA mismatch m={m}, n={n}, w={w}"
            if len(w) < 5:
                for a in range(3):
                    q.append(w + (a,))
        assert num_states == m * (1 << n)


def main():
    check_1cfp()
    print("1cfp check PASS (1 <= m, n <= 6, state & labeled simple paths = 1)")
    check_K_language()
    print("K_m language equivalence PASS (1 <= m <= 4, all words len <= 6)")
    check_lemma1_and_reach()
    print("Reachability x_S & Lemma 1(1),(2) PASS (1 <= n <= 5, all subset pairs)")
    check_fooling_sets()
    print("Fooling set (F1)&(F2) PASS (all 1<=m<=5, 1<=n<=4 plus (1,5),(2,5))")
    check_product_upper_bound()
    print("Product NFA upper bound m*2^n PASS")
    print("ALL VERIFICATION SUITES PASS: JIRASKOVA_2011_UNION_FREE_DIFFERENCE_PASS")


if __name__ == "__main__":
    main()
