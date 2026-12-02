"""Exact-arithmetic verifier for targets/tantau-tr00-077-hypercube-walks/PROOF.md."""


def find_perm_window(tr, d):
    L = len(tr)
    for s in range(L):
        if len({tr[(s + j) % L] for j in range(d)}) == d:
            return s
    return None


def trans_to_walk(tr, closed=True):
    w = [0]
    for b in tr:
        w.append(w[-1] ^ (1 << b))
    if closed:
        w.pop()
    return w


def walk_to_trans(walk, closed=True):
    m = len(walk)
    steps = m if closed else m - 1
    return [(walk[i] ^ walk[(i + 1) % m]).bit_length() - 1 for i in range(steps)]


def verify_walk(walk, n, k, check_perm=False):
    closed = (k % 2 == 0)
    want_v = n * k if closed else n * k + 1
    assert len(walk) == want_v, (n, k, len(walk), want_v)
    assert len(set(walk)) == want_v, (n, k, len(set(walk)), want_v)
    counts = [0] * n
    tr = []
    for idx in range(n * k):
        d = walk[idx] ^ walk[(idx + 1) % want_v]
        assert d != 0 and (d & (d - 1)) == 0, (n, k, idx, d)
        b = d.bit_length() - 1
        tr.append(b)
        counts[b] += 1
    assert counts == [k] * n, (n, k, counts)
    if check_perm and closed:
        assert find_perm_window(tr, n) is not None, (n, k)
    return tr


def lift_ladder(walk_prev, n_prev, k):
    if k % 2 == 0:
        tr = walk_to_trans(walk_prev, closed=True)
        ws = find_perm_window(tr, n_prev)
        assert ws is not None
        wp = walk_prev[ws:] + walk_prev[:ws]
        replace_starts = set(n_prev + 2 * j for j in range(k // 2))
        walk = []
        i = 0
        while i < len(wp):
            if i in replace_starts:
                u = wp[i]
                v = wp[(i + 1) % len(wp)]
                walk.append(u)
                walk.append(u | (1 << n_prev))
                walk.append(v | (1 << n_prev))
                walk.append(v)
                i += 2
            else:
                walk.append(wp[i])
                i += 1
        return walk
    m = (k - 1) // 2
    replace_starts = set(2 * j for j in range(m))
    walk = []
    i = 0
    while i < len(walk_prev):
        if i in replace_starts:
            u = walk_prev[i]
            v = walk_prev[i + 1]
            walk.append(u)
            walk.append(u | (1 << n_prev))
            walk.append(v | (1 << n_prev))
            walk.append(v)
            i += 2
        else:
            walk.append(walk_prev[i])
            i += 1
    walk.append(walk_prev[-1] | (1 << n_prev))
    return walk


def build_even_cycle(tr_cycle, n, k_list):
    L = len(tr_cycle)
    d_prev = n - 2
    ws = find_perm_window(tr_cycle, d_prev)
    assert ws is not None
    tr_path = [tr_cycle[(ws + t) % L] for t in range(L - 1)]
    V_target = sum(k_list)
    assert V_target % 2 == 0
    d = 2 * L - V_target // 2
    assert d >= 0
    c_p = [tr_path.count(i) for i in range(n - 2)]
    need_F = []
    for i in range(n - 2):
        rem = k_list[i] - 2 * c_p[i]
        assert rem >= 0 and rem % 2 == 0 and rem // 2 <= c_p[i]
        need_F.append(rem // 2)

    chosen = set()
    if d > 0:
        avoid_end = set(range(max(1, L - 1 - (d + 1)), L - 1))
        by_coord = [[t for t, b in enumerate(tr_path) if b == i and t != 0 and t not in avoid_end] for i in range(n - 2)]
        if all(len(by_coord[i]) >= need_F[i] for i in range(n - 2)):
            for i in range(n - 2):
                chosen.update(by_coord[i][:need_F[i]])
        else:
            by_coord = [[t for t, b in enumerate(tr_path) if b == i and t != 0] for i in range(n - 2)]
            assert all(len(by_coord[i]) >= need_F[i] for i in range(n - 2))
            for i in range(n - 2):
                chosen.update(by_coord[i][:need_F[i]])
    else:
        by_coord = [[t for t, b in enumerate(tr_path) if b == i and t != 0] for i in range(n - 2)]
        assert all(len(by_coord[i]) >= need_F[i] for i in range(n - 2))
        for i in range(n - 2):
            chosen.update(by_coord[i][:need_F[i]])

    comps = []
    cur = [0]
    for t in range(L - 1):
        if t in chosen:
            cur.append(t + 1)
        else:
            comps.append(cur)
            cur = [t + 1]
    comps.append(cur)
    iso_int = [ci for ci, comp in enumerate(comps) if len(comp) == 1 and comp[0] not in (0, L - 1)]
    assert len(iso_int) >= d
    skip_set = set(comps[ci][0] for ci in iso_int[:d])
    blocks = [comp for comp in comps if not (len(comp) == 1 and comp[0] in skip_set)]

    u = [0]
    for b in tr_path:
        u.append(u[-1] ^ (1 << b))
    walk = []
    cur_row = 0
    t = 0
    sh = n - 2
    col_to_block = {c: comp for comp in blocks for c in comp}
    while t < L:
        if t in skip_set:
            walk.append((cur_row << sh) | u[t])
            t += 1
        else:
            comp = col_to_block[t]
            a, b = comp[0], comp[-1]
            if cur_row == 0:
                for c in range(a, b + 1):
                    walk.append((0 << sh) | u[c])
                for c in range(b, a - 1, -1):
                    walk.append((1 << sh) | u[c])
                for c in range(a, b + 1):
                    walk.append((3 << sh) | u[c])
                cur_row = 3
            else:
                for c in range(a, b + 1):
                    walk.append((3 << sh) | u[c])
                for c in range(b, a - 1, -1):
                    walk.append((1 << sh) | u[c])
                for c in range(a, b + 1):
                    walk.append((0 << sh) | u[c])
                cur_row = 0
            t = b + 1
    for c in range(L - 1, -1, -1):
        walk.append((2 << sh) | u[c])
    return walk


def step_c4_pair(cur_c4, a, b):
    """Realize (a, b) in {(0,0),(1,0),(0,1),(1,1),(2,1),(1,2)} from cur_c4."""
    # C4 cycle: 0='00' -n-> 1='01' -(n-1)-> 2='11' -n-> 3='10' -(n-1)-> 0
    if (a, b) == (0, 0):
        return [cur_c4]
    # From even row (0, 2): +1 flips bit n, -1 flips bit n-1.
    # From odd row (1, 3): -1 flips bit n, +1 flips bit n-1.
    sgn_n = 1 if (cur_c4 % 2 == 0) else -1
    if (a, b) == (1, 0):
        sgn, steps = sgn_n, 1
    elif (a, b) == (0, 1):
        sgn, steps = -sgn_n, 1
    elif (a, b) == (1, 1):
        sgn, steps = sgn_n, 2
    elif (a, b) == (2, 1):
        sgn, steps = sgn_n, 3
    elif (a, b) == (1, 2):
        sgn, steps = -sgn_n, 3
    else:
        raise ValueError((a, b))
    seq = [cur_c4]
    r = cur_c4
    for _ in range(steps):
        r = (r + sgn) % 4
        seq.append(r)
    return seq


def realize_tail_closed_form(start_c4, d_tail, vn, vn1):
    assert vn1 == vn - 1 and 1 <= vn and 2 * vn - 1 <= 3 * d_tail
    pairs = []
    if vn <= d_tail:
        pairs.append((1, 0))
        for _ in range(vn - 1):
            pairs.append((1, 1))
        for _ in range(d_tail - vn):
            pairs.append((0, 0))
    else:
        q = vn - d_tail
        assert 1 <= q and 2 * q - 1 <= d_tail
        for _ in range(q):
            pairs.append((2, 1))
        for _ in range(q - 1):
            pairs.append((1, 2))
        for _ in range(d_tail - (2 * q - 1)):
            pairs.append((1, 1))
    assert len(pairs) == d_tail
    assert sum(p[0] for p in pairs) == vn and sum(p[1] for p in pairs) == vn1
    ans = []
    cur = start_c4
    for a, b in pairs:
        seq = step_c4_pair(cur, a, b)
        ans.append(seq)
        cur = seq[-1]
    return ans


def build_odd_from_cycle(tr_cycle, n, k):
    L_full = len(tr_cycle)
    d_tail = n - 2
    ws = find_perm_window(tr_cycle, d_tail)
    assert ws is not None
    L_0 = L_full - d_tail
    rot = (ws + d_tail + 1) % L_full
    tr_all = [tr_cycle[(rot + t) % L_full] for t in range(L_full - 1)]
    tr_pref = tr_all[:L_0 - 1]
    c_p = [tr_pref.count(i) for i in range(n - 2)]
    need_F = []
    for i in range(n - 2):
        rem = (k - 1) - 2 * c_p[i]
        assert rem >= 0 and rem % 2 == 0 and rem // 2 <= c_p[i]
        need_F.append(rem // 2)
    num_F = sum(need_F)
    r_max = L_0 - num_F
    d_skip_want = max(0, r_max - (k - 1))

    chosen = set()
    if d_skip_want > 0:
        avoid_end = set(range(max(0, L_0 - 1 - (d_skip_want + 1)), L_0 - 1))
        by_coord = [[t for t, b in enumerate(tr_pref) if b == i and t not in avoid_end] for i in range(n - 2)]
        if all(len(by_coord[i]) >= need_F[i] for i in range(n - 2)):
            for i in range(n - 2):
                chosen.update(by_coord[i][:need_F[i]])
        else:
            by_coord = [[t for t, b in enumerate(tr_pref) if b == i] for i in range(n - 2)]
            for i in range(n - 2):
                chosen.update(by_coord[i][:need_F[i]])
    else:
        by_coord = [[t for t, b in enumerate(tr_pref) if b == i] for i in range(n - 2)]
        for i in range(n - 2):
            chosen.update(by_coord[i][:need_F[i]])

    comps = []
    cur = [0]
    for t in range(L_0 - 1):
        if t in chosen:
            cur.append(t + 1)
        else:
            comps.append(cur)
            cur = [t + 1]
    comps.append(cur)
    iso_int = [ci for ci, comp in enumerate(comps) if len(comp) == 1 and comp[0] not in (0, L_0 - 1)]
    assert len(iso_int) >= d_skip_want
    r = r_max - d_skip_want
    vn = k - r
    vn1 = k - r - 1
    ans = realize_tail_closed_form(0 if (r % 2 == 0) else 2, d_tail, vn, vn1)

    skip_set = set(comps[ci][0] for ci in iso_int[:d_skip_want])
    blocks = [comp for comp in comps if not (len(comp) == 1 and comp[0] in skip_set)]
    u = [0]
    for b in tr_all:
        u.append(u[-1] ^ (1 << b))
    sh = n - 2
    c4_to_bits = {0: 0, 1: 1, 2: 3, 3: 2}
    walk = [(c4_to_bits[3] << sh) | u[c] for c in range(L_0 - 1, -1, -1)]
    cur_c4 = 0
    t = 0
    col_to_block = {c: comp for comp in blocks for c in comp}
    while t < L_0:
        if t in skip_set:
            walk.append((c4_to_bits[cur_c4] << sh) | u[t])
            t += 1
        else:
            comp = col_to_block[t]
            a, b = comp[0], comp[-1]
            if cur_c4 == 0:
                for c in range(a, b + 1):
                    walk.append((c4_to_bits[0] << sh) | u[c])
                for c in range(b, a - 1, -1):
                    walk.append((c4_to_bits[1] << sh) | u[c])
                for c in range(a, b + 1):
                    walk.append((c4_to_bits[2] << sh) | u[c])
                cur_c4 = 2
            else:
                for c in range(a, b + 1):
                    walk.append((c4_to_bits[2] << sh) | u[c])
                for c in range(b, a - 1, -1):
                    walk.append((c4_to_bits[1] << sh) | u[c])
                for c in range(a, b + 1):
                    walk.append((c4_to_bits[0] << sh) | u[c])
                cur_c4 = 0
            t = b + 1
    for j in range(d_tail):
        col = L_0 + j
        for r_c4 in ans[j]:
            walk.append((c4_to_bits[r_c4] << sh) | u[col])
    return walk


def balanced_counts(n):
    L = 1 << n
    base = 2 * (L // (2 * n))
    rem = (L - n * base) // 2
    if rem <= n - 2:
        return [base + (2 if i < rem else 0) for i in range(n)]
    return [base + 2] * (n - 3) + [base] + [base + 2, base + 2]


def suite_0_base_cases():
    H = {
        1: {1: [0, 1], 2: [0, 1]},
        2: {1: [0, 1, 3], 2: [0, 1, 3, 2]},
        3: {2: trans_to_walk([1, 2, 1, 0, 2, 0], True)},
        4: {
            3: trans_to_walk([2, 0, 3, 2, 1, 0, 1, 2, 1, 3, 0, 3], False),
            4: trans_to_walk([0, 2, 0, 3, 1, 3, 2, 0, 2, 3, 1, 2, 1, 0, 1, 3], True),
        },
        5: {
            5: trans_to_walk([2, 0, 2, 3, 1, 0, 1, 4, 1, 2, 4, 3, 4, 2, 0, 3, 1, 2, 3, 0, 3, 4, 0, 1, 4], False),
            6: trans_to_walk([4, 2, 4, 1, 2, 3, 0, 3, 2, 1, 2, 4, 3, 1, 0, 3, 0, 2, 1, 3, 4, 0, 1, 0, 4, 0, 1, 2, 4, 3], True),
        },
    }
    H[3][1] = lift_ladder(H[2][1], 2, 1)
    for k in (1, 2):
        H[4][k] = lift_ladder(H[3][k], 3, k)
    for k in (1, 2, 3, 4):
        H[5][k] = lift_ladder(H[4][k], 4, k)

    G = {
        4: [0, 1, 0, 2, 3, 2, 0, 1, 2, 1, 3, 1, 0, 3, 2, 3],
        5: [0, 2, 1, 3, 4, 2, 0, 1, 0, 4, 0, 1, 0, 3, 0, 4, 2, 0, 2, 1, 2, 3, 4, 0, 3, 1, 3, 4, 1, 3, 2, 4],
    }
    for n in range(1, 6):
        for k, w in H[n].items():
            verify_walk(w, n, k, check_perm=(k % 2 == 0))
    for n in (4, 5):
        w = trans_to_walk(G[n], True)
        assert len(w) == (1 << n) and len(set(w)) == (1 << n)
        assert [G[n].count(i) for i in range(n)] == balanced_counts(n)
        assert find_perm_window(G[n], n) is not None
    print("Suite 0 PASS: Base cases n=1..5 and G4, G5 verified.")
    return H, G


def suite_1_inductive_n6_to_n13(H, G):
    total = sum(len(H[n]) for n in range(1, 6))
    for n in range(6, 14):
        H[n] = {}
        G_w = build_even_cycle(G[n - 2], n, balanced_counts(n))
        assert len(G_w) == (1 << n) and len(set(G_w)) == (1 << n)
        G[n] = walk_to_trans(G_w, closed=True)
        assert [G[n].count(i) for i in range(n)] == balanced_counts(n)
        assert find_perm_window(G[n], n) is not None

        k_max_prev = (1 << (n - 1)) // (n - 1)
        k_max_cur = (1 << n) // n
        for k in range(1, k_max_cur + 1):
            if k <= k_max_prev:
                w = lift_ladder(H[n - 1][k], n - 1, k)
            elif k % 2 == 0:
                num = n * k
                den = 4 * (n - 2)
                q = (num + den - 1) // den
                two_b = q if q % 2 == 0 else q + 1
                if (n - 2) * two_b <= (1 << (n - 2)):
                    tr_2b = walk_to_trans(H[n - 2][two_b], closed=True)
                    w = build_even_cycle(tr_2b, n, [k] * n)
                else:
                    w = build_even_cycle(G[n - 2], n, [k] * n)
            else:
                num = n * (k - 1)
                den = 4 * (n - 2)
                q = (num + den - 1) // den + 1
                two_b = q if q % 2 == 0 else q + 1
                if (n - 2) * two_b <= (1 << (n - 2)):
                    tr_2b = walk_to_trans(H[n - 2][two_b], closed=True)
                    w = build_odd_from_cycle(tr_2b, n, k)
                else:
                    w = build_odd_from_cycle(G[n - 2], n, k)
            verify_walk(w, n, k, check_perm=(k % 2 == 0))
            H[n][k] = w
            total += 1
    print(f"Suite 1 PASS: All {total} conjectured (n, k) cases for n=1..13 verified.")


def suite_2_analytic_inequalities_and_tail():
    # Verify exact integer arithmetic inequalities from Section 3 of PROOF.md for n=14..200
    for n in range(14, 201):
        two_a = 2 * ((1 << (n - 2)) // (2 * (n - 2)))
        two_A = 2 * ((1 << (n - 1)) // n)
        k_min = (1 << (n - 1)) // (n - 1) + 1
        k_max = (1 << n) // n

        # I_2(n): 2*(2a+2) <= 2A and 2A+2 <= 4*(2a-1) - 2
        assert 2 * (two_a + 2) <= two_A, n
        assert two_A + 2 <= 4 * (two_a - 1) - 2, n

        # Case A even: 2*c'_i < k and avoid <= 4n-7 <= (4*(2b-1)-k)/2
        # Check at boundary k >= k_min (with k even):
        k_e = k_min if k_min % 2 == 0 else k_min + 1
        # 2*(2b) < n*k/(2*(n-2)) + 4 <= k  <=>  (n-4)*k > 8*(n-2)
        assert (n - 4) * k_e > 8 * (n - 2), n
        # 4n - 7 <= k/(n-2) - 2  <=>  (4n - 5)*(n - 2) <= k
        assert (4 * n - 5) * (n - 2) <= k_e, n

        # Case B even: Case B trigger (n-2)*(2b) > 2^(n-2) => n*k/4 + 2*(n-2) > 2^(n-2) => n*k > 2^n - 8*(n-2)
        k_lo_B = ((1 << n) - 8 * (n - 2)) // n + 1
        assert 2 * (two_a + 2) < k_lo_B and k_lo_B <= k_max, n
        assert 4 * n - 7 <= 2 * (two_a - 1) - (k_max // 2), n

        # Case Ao odd: k' = k_o - 1 >= k_min - 1 (even)
        k_p = k_min if k_min % 2 == 0 else k_min - 1
        assert (n - 4) * k_p > 8 * (n - 2), n
        assert (4 * n - 5) * (n - 2) <= k_p, n

        # Case Bo odd: trigger (n-2)*(2b) > 2^(n-2) => n*k'/4 + 3*(n-2) > 2^(n-2) => n*k' > 2^n - 12*(n-2)
        k_o_max = k_max if k_max % 2 == 1 else k_max - 1
        k_p_lo_Bo = ((1 << n) - 12 * (n - 2)) // n + 1
        assert 2 * (two_a + 1) < k_p_lo_Bo and k_p_lo_Bo <= k_o_max - 1, n
        assert 4 * n - 10 <= 2 * (two_a - 2) - ((k_o_max - 1) // 2), n

        # Bound on v_n when r_max < k': 2*v_n - 1 <= 3*(n-2)
        # Since n >= 14, k_o_max * n <= 2^n - 1 (and -2 if n even)
        gap = (1 << n) - n * (k_o_max - 1)
        assert gap >= n + 1 and gap % 2 == 0, n
        vn_bound = 2 * (n - 2) + 2 - (gap // 2)
        assert 2 * vn_bound - 1 <= 3 * (n - 2), n

    # Verify closed-form C4 tail realization for all d_tail in 4..40, start_c4 in {0..3}, 1 <= vn <= (3*d+1)//2
    c4_bits = {0: 0, 1: 1, 2: 3, 3: 2}
    for d_tail in range(4, 41):
        vn_max = (3 * d_tail + 1) // 2
        for start_c4 in range(4):
            for vn in range(1, vn_max + 1):
                ans = realize_tail_closed_form(start_c4, d_tail, vn, vn - 1)
                assert len(ans) == d_tail and ans[0][0] == start_c4
                f_n = 0
                f_n1 = 0
                for seq in ans:
                    assert 1 <= len(seq) <= 4 and len(set(seq)) == len(seq)
                    for a, b in zip(seq, seq[1:]):
                        diff = c4_bits[a] ^ c4_bits[b]
                        assert diff in (1, 2)
                        if diff == 1:
                            f_n += 1
                        else:
                            f_n1 += 1
                assert f_n == vn and f_n1 == vn - 1
    print("Suite 2 PASS: Analytic inequalities (n=14..200) and closed-form C4 tail (d=4..40) verified.")


def suite_3_fact28_upper_bound_exact():
    # Exhaustively verify Fact 28 upper bound on small hypercubes B^n (n=1..3, all k with nk <= 2^n):
    # no walk (even non-simple!) with transition counts <= k can visit > m*(n,k) bitstrings.
    for n, k in [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2)]:
        m_star = n * k + 1 if (k % 2 == 1) else n * k
        # BFS/DFS over walks starting at 0 with remaining transition budget (k,...,k)
        best = 1
        stack = [(0, tuple([k] * n), frozenset([0]))]
        seen_states = set()
        while stack:
            u, rem, vis = stack.pop()
            if len(vis) > best:
                best = len(vis)
            state = (u, rem, vis)
            if state in seen_states:
                continue
            seen_states.add(state)
            for i in range(n):
                if rem[i] > 0:
                    v = u ^ (1 << i)
                    nrem = list(rem)
                    nrem[i] -= 1
                    stack.append((v, tuple(nrem), vis | {v}))
        assert best == m_star, (n, k, best, m_star)
    print("Suite 3 PASS: Exhaustive Fact 28 tight optimality confirmed on B^1..B^3.")


def main():
    H, G = suite_0_base_cases()
    suite_1_inductive_n6_to_n13(H, G)
    suite_2_analytic_inequalities_and_tail()
    suite_3_fact28_upper_bound_exact()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
