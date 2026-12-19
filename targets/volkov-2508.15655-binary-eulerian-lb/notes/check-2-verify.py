"""Independent zero-float verifier for volkov-2508.15655-binary-eulerian-lb.

Written strictly from:
  - Volkov, arXiv:2508.15655v4 (14 Jan 2026), Item A6 (L390-417)
  - Szykula & Vorel, arXiv:1604.02879v2 (2016), Sec 1 & Sec 5
  - targets/volkov-2508.15655-binary-eulerian-lb/PROOF.md

Does NOT read, import, or consult verify.py.
Uses exact integer arithmetic & frozensets/bitmasks only (zero floating point).
"""

from collections import deque


def build_Mn(k):
    """Return (n, da, db, inv_a, inv_b) for M_{2k+1}."""
    assert k >= 2
    n = 2 * k + 1
    da = [0 if i in (0, 1) else (2 * k + 2 - i) for i in range(n)]
    db = [(2 * k - i) if i <= 2 * k - 2 else 1 for i in range(n)]
    assert all(0 <= x < n for x in da)
    assert all(0 <= x < n for x in db)
    inv_a = [0] * n
    inv_b = [0] * n
    for i in range(n):
        inv_a[da[i]] |= (1 << i)
        inv_b[db[i]] |= (1 << i)
    return n, da, db, inv_a, inv_b


def pre_mask(mask, inv_tbl, n):
    out = 0
    m = mask
    while m:
        lsb = m & -m
        q = lsb.bit_length() - 1
        out |= inv_tbl[q]
        m ^= lsb
    return out


def interval_mask(x, y):
    if x > y:
        return 0
    return ((1 << (y - x + 1)) - 1) << x


def make_word_k(k):
    """w_k = (bb(ab)^k)^{k-1} bb(ab)^{k-1}."""
    unit = "bb" + "ab" * k
    tail = "bb" + "ab" * (k - 1)
    return unit * (k - 1) + tail


def check_eulerian_sc_and_ba(k):
    n, da, db, inv_a, inv_b = build_Mn(k)
    # Eulerian: in-degree + out-degree balance (in_a + in_b == 2, out == 2)
    for q in range(n):
        indeg = inv_a[q].bit_count() + inv_b[q].bit_count()
        assert indeg == 2, f"Not Eulerian at k={k}, q={q}: indeg={indeg}"
    # Strong connectivity via BFS from every state
    for s in range(n):
        seen = {s}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in (da[u], db[u]):
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        assert len(seen) == n, f"Not strongly connected at k={k}, from {s}"
    # Check ba action
    for i in range(n):
        nxt = da[db[i]]
        if i <= 2 * k - 2:
            assert nxt == i + 2
        else:
            assert nxt == 0


def check_word_reset(k):
    n, da, db, _, _ = build_Mn(k)
    w = make_word_k(k)
    expected_len = (n * n - 5) // 2
    assert len(w) == expected_len == 2 * k * k + 2 * k - 2
    cur = set(range(n))
    for ch in w:
        trans = da if ch == "a" else db
        cur = {trans[i] for i in cur}
    assert cur == {1}, f"w_{k} mapped Q to {cur}, expected {{1}}!"


def check_identities_P1_P6(k):
    n, _, _, inv_a, inv_b = build_Mn(k)
    alpha = lambda S: pre_mask(S, inv_a, n)
    beta = lambda S: pre_mask(S, inv_b, n)
    Q = (1 << n) - 1
    # Complement duality (1)
    for x in range(0, n, 2):
        S = interval_mask(0, x)
        assert alpha(Q ^ S) == Q ^ alpha(S)
        assert beta(Q ^ S) == Q ^ beta(S)
    # P1
    for x in range(2, 2 * k + 1):
        for y in range(x, 2 * k + 1):
            assert alpha(interval_mask(x, y)) == interval_mask(2 * k + 2 - y, 2 * k + 2 - x)
    # P2
    for x in range(2, 2 * k - 1):
        for y in range(x, 2 * k - 1):
            assert beta(interval_mask(x, y)) == interval_mask(2 * k - y, 2 * k - x)
    # P3
    for r in range(1, 2 * k - 1):
        assert beta(interval_mask(0, r)) == interval_mask(2 * k - r, 2 * k)
    # P4
    for r in range(2, 2 * k):
        assert beta(interval_mask(2 * k + 1 - r, 2 * k)) == interval_mask(0, r - 1)
    # P5
    for r in range(2, 2 * k - 1):
        assert beta(interval_mask(2 * k - r, 2 * k - 1)) == interval_mask(1, r)
    # P6
    for r in range(2, 2 * k - 1):
        assert alpha(interval_mask(1, r)) == interval_mask(2 * k + 2 - r, 2 * k)
        assert beta(interval_mask(1, r)) == interval_mask(2 * k - r, 2 * k)
    assert alpha(interval_mask(1, 2 * k)) == interval_mask(2, 2 * k)
    assert beta(interval_mask(1, 2 * k)) == Q


def U_mask(m, k):
    n = 2 * k + 1
    if m == n:
        return (1 << n) - 1
    if m % 2 == 0:
        return interval_mask(0, m - 1)
    return interval_mask(2 * k + 1 - m, 2 * k)


def build_Pr(r, k):
    """Build exact I_list and J_list (1..r/2-1) of Lemma 1 for even r in {2,4,...,2k}."""
    n = 2 * k + 1
    Q = (1 << n) - 1
    I_list = []
    for t in range(2 * k + 2 - r):
        if t == 0:
            I_list.append(interval_mask(0, r - 1))
        elif t % 2 == 1:
            s = (t - 1) // 2
            I_list.append(interval_mask(2 * k + 1 - r - 2 * s, 2 * k - 2 * s))
        else:
            s = t // 2
            I_list.append(interval_mask(2 * s, 2 * s + r - 1))
    J_list = []
    for t in range(1, r // 2):
        if t % 2 == 0:
            s = t // 2
            G_t = interval_mask(r - 2 * s, 2 * k - 2 * s)
        else:
            s = (t - 1) // 2
            G_t = interval_mask(2 * s + 2, 2 * k + 2 - r + 2 * s)
        J_list.append(Q ^ G_t)
    return I_list, J_list


def check_lemmas_1_and_2(k):
    n, _, _, inv_a, inv_b = build_Mn(k)
    Q = (1 << n) - 1
    alpha = lambda S: pre_mask(S, inv_a, n)
    beta = lambda S: pre_mask(S, inv_b, n)

    # Lemma 1 for every even r
    for r in range(2, 2 * k + 1, 2):
        I_list, J_list = build_Pr(r, k)
        all_p = I_list + J_list
        assert len(all_p) == len(set(all_p)), f"Duplicate in P_{r} at k={k}!"
        for S in all_p:
            assert S.bit_count() == r
        assert I_list[0] == U_mask(r, k)
        assert I_list[-1] == interval_mask(1, r)
        # Main arm root
        assert beta(I_list[0]) == I_list[1]
        if r >= 4:
            assert alpha(I_list[0]) == J_list[0]
        else:
            assert alpha(I_list[0]) == I_list[0]
        # Main arm interior
        for t in range(1, 2 * k + 1 - r):
            if t % 2 == 1:
                assert beta(I_list[t]) == I_list[t - 1]
                assert alpha(I_list[t]) == I_list[t + 1]
            else:
                assert alpha(I_list[t]) == I_list[t - 1]
                assert beta(I_list[t]) == I_list[t + 1]
        # Dead-end arm
        for idx, Jt in enumerate(J_list):
            t = idx + 1
            prev_J = I_list[0] if t == 1 else J_list[idx - 1]
            is_last = (t == r // 2 - 1)
            next_J = Jt if is_last else J_list[idx + 1]
            if t % 2 == 1:
                assert alpha(Jt) == prev_J
                assert beta(Jt) == next_J
            else:
                assert beta(Jt) == prev_J
                assert alpha(Jt) == next_J
        # Unique exit vertex
        Er = I_list[-1]
        assert beta(Er) == U_mask(r + 1, k)
        if r >= 4:
            assert alpha(Er) == U_mask(r - 1, k)
        else:
            assert alpha(Er) == (1 << (2 * k))

    # Build full U and potential phi from PROOF.md Sec 2-3
    Delta = {}
    for m in range(2, 2 * k + 1):
        Delta[m] = (n - m + 1) if (m % 2 == 0) else (m + 1)
    D = {2: 1, 3: 2 * k}
    for m in range(3, 2 * k + 1):
        D[m + 1] = D[m] + Delta[m]
    assert D[n] == 2 * k * k + 2 * k - 2 == (n * n - 5) // 2

    phi = {}
    # O_1
    for q in range(n):
        phi[1 << q] = 0
    # O_2
    I2, J2 = build_Pr(2, k)
    assert not J2
    phi[I2[0]] = 1
    for t in range(1, 2 * k):
        phi[I2[t]] = t
    # O_m (3 <= m <= 2k)
    for m in range(3, 2 * k + 1):
        if m % 2 == 0:
            Im, Jm = build_Pr(m, k)
        else:
            Ir, Jr = build_Pr(n - m, k)
            Im = [Q ^ S for S in Ir]
            Jm = [Q ^ S for S in Jr]
        assert len(Im) == Delta[m]
        for t, S in enumerate(Im):
            assert S not in phi
            assert S.bit_count() == m
            phi[S] = D[m] + t
        for S in Jm:
            assert S not in phi
            assert S.bit_count() == m
            phi[S] = D[m]
    # O_n
    phi[Q] = D[n]

    # Check Lemma 2 on EVERY S in U and BOTH gamma in {alpha, beta}!
    for S, pS in phi.items():
        for g_fn in (alpha, beta):
            T = g_fn(S)
            if T == 0:
                continue
            assert T in phi, f"U NOT CLOSED at k={k}: size {S.bit_count()} -> {T.bit_count()}"
            assert phi[T] - pS <= 1, f"1-Lipschitz violated at k={k}: {pS} -> {phi[T]}"


def full_backward_bfs(k):
    """Exact full power-automaton backward BFS confirming exact rt(M_n) = (n^2-5)/2."""
    n, _, _, inv_a, inv_b = build_Mn(k)
    Q = (1 << n) - 1
    target = (n * n - 5) // 2
    dist = {1 << q: 0 for q in range(n)}
    q = deque(1 << i for i in range(n))
    while q:
        S = q.popleft()
        d = dist[S]
        if S == Q:
            assert d == target, f"BFS got rt={d} != {target} for n={n}"
            return d
        for inv_tbl in (inv_a, inv_b):
            T = pre_mask(S, inv_tbl, n)
            if T and T not in dist:
                dist[T] = d + 1
                q.append(T)
    raise AssertionError(f"M_{n} not synchronizing!")


def main():
    # 1. Eulerian, SC, ba action, P1-P6, Lemma 1 & Lemma 2 for k=2..16 (n=5..33)
    for k in range(2, 17):
        check_eulerian_sc_and_ba(k)
        check_identities_P1_P6(k)
        check_lemmas_1_and_2(k)
    print("  [1] Eulerian, SC, ba, (P1)-(P6), Lemma 1 & Lemma 2 (k=2..16, n=5..33): PASS")

    # 2. Forward reset word w_k for k=2..25 (n=5..51)
    for k in range(2, 26):
        check_word_reset(k)
    print("  [2] Forward reset w_k (k=2..25, n=5..51): PASS")

    # 3. Full backward power-automaton BFS for n = 5, 7, 9, 11, 13
    rts = {}
    for k in range(2, 7):
        rts[2 * k + 1] = full_backward_bfs(k)
    assert rts == {5: 10, 7: 22, 9: 38, 11: 58, 13: 82}
    print(f"  [3] Exact full backward BFS: {rts}: PASS")

    # 4. Gusev (2011) gap check for all odd n = 5..101
    for n in range(5, 102, 2):
        assert (n * n - 5) // 2 - (n * n - 3 * n + 4) // 2 == (3 * n - 9) // 2 > 0
    print("  [4] Gusev (2011) gap (3n-9)/2 (n=5..101 odd): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
