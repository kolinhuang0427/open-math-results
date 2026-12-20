# Pure-Python, zero-import, zero-float, zero-Div/Pow verifier for
# targets/nordh-math0506155-countconj/ (arXiv:math/0506155v1, Conjecture countconj).


def fact(k):
    res = 1
    for i in range(2, k + 1):
        res *= i
    return res


def all_partitions(items):
    if not items:
        return [()]
    first = items[0]
    rest = items[1:]
    out = []
    for p in all_partitions(rest):
        out.append(((first,),) + p)
        for idx in range(len(p)):
            new_b = (first,) + p[idx]
            out.append(p[:idx] + (new_b,) + p[idx + 1 :])
    return out


def mu_pi(pi):
    val = 1
    for block in pi:
        sz = len(block)
        if (sz - 1) % 2 == 1:
            val = -val
        val *= fact(sz - 1)
    return val


def refines(pi, tau):
    # True iff every block of pi is contained in some block of tau
    sets_tau = [set(b) for b in tau]
    for b in pi:
        sb = set(b)
        found = False
        for tb in sets_tau:
            if sb.issubset(tb):
                found = True
                break
        if not found:
            return False
    return True


def check_lemma1():
    for k in range(1, 6):
        items = tuple(range(k))
        parts = all_partitions(items)
        zero_part = tuple((i,) for i in range(k))
        for tau in parts:
            s = 0
            for pi in parts:
                if refines(pi, tau):
                    s += mu_pi(pi)
            expected = 1 if tau == zero_part else 0
            assert s == expected, (k, tau, s, expected)
    print("PASS: Lemma 1 (Mobius function on Pi_k) verified for all 1 <= k <= 5")


def permutations_of(seq):
    if len(seq) <= 1:
        return [tuple(seq)]
    out = []
    for i in range(len(seq)):
        x = seq[i]
        rem = seq[:i] + seq[i + 1 :]
        for p in permutations_of(rem):
            out.append((x,) + p)
    return out


def combinations_of(seq, k):
    if k == 0:
        return [()]
    if k > len(seq):
        return []
    out = []
    for i in range(len(seq) - k + 1):
        first = seq[i]
        for tail in combinations_of(seq[i + 1 :], k - 1):
            out.append((first,) + tail)
    return out


def distinct_match_counts(xs, m):
    # Returns dict: sorted tuple D of m distinct positive diffs -> count
    counts = {}

    def bt(rem, chosen):
        if len(chosen) == m:
            key = tuple(sorted(chosen))
            counts[key] = counts.get(key, 0) + 1
            return
        need = m - len(chosen)
        if len(rem) < 2 * need:
            return
        first = rem[0]
        if len(rem) - 1 >= 2 * need:
            bt(rem[1:], chosen)
        for j in range(1, len(rem)):
            d = rem[j] - first
            if d in chosen:
                continue
            bt(rem[1:j] + rem[j + 1 :], chosen + (d,))

    bt(tuple(sorted(xs)), ())
    return counts


def c_abs(a_set, b_set):
    k = len(a_set)
    if k == 0:
        return 1
    total = 0
    for perm in permutations_of(b_set):
        diffs = set()
        ok = True
        for x, y in zip(a_set, perm):
            d = x - y
            if d < 0:
                d = -d
            if d in diffs:
                ok = False
                break
            diffs.add(d)
        if ok:
            total += 1
    return total


def check_lemma2():
    evens = (2, 4, 6, 8, 10)
    odds = (1, 3, 5, 7, 9)
    total_pairs = 0
    for k in range(0, 5):
        m = k // 2
        for a_set in combinations_of(evens, k):
            ca = distinct_match_counts(a_set, m)
            for b_set in combinations_of(odds, k):
                cb = distinct_match_counts(b_set, m)
                rhs = 0
                for d_key, va in ca.items():
                    if d_key in cb:
                        rhs += va * cb[d_key]
                lhs = c_abs(a_set, b_set)
                assert (lhs % 2) == (rhs % 2), (k, a_set, b_set, lhs, rhs)
                total_pairs += 1
    print(
        "PASS: Lemma 2 (c_abs mod 2 factorization) verified on "
        + str(total_pairs)
        + " disjoint pairs (0 <= k <= 4)"
    )


def check_lemma3():
    total_checked = 0
    for n in range(1, 8):
        t = n // 2
        s_n = tuple(sorted(n + 1 - 2 * a for a in range(1, t + 1)))
        s_n_set = set(s_n)
        counts = {}

        def bt_u(rem, skipped, u_chosen, r_left):
            if r_left == 0:
                left = tuple(sorted(skipped + rem))
                cw = distinct_match_counts(left, t - len(u_chosen))
                u_key = tuple(sorted(u_chosen))
                for w_key, v in cw.items():
                    pair = (u_key, w_key)
                    counts[pair] = counts.get(pair, 0) + v
                return
            if len(rem) < 2 * r_left:
                return
            first = rem[0]
            if len(rem) - 1 >= 2 * r_left:
                bt_u(rem[1:], skipped + (first,), u_chosen, r_left)
            for j in range(1, len(rem)):
                d = rem[j] - first
                if d in u_chosen:
                    continue
                bt_u(rem[1:j] + rem[j + 1 :], skipped, u_chosen + (d,), r_left - 1)

        for r in range(0, t + 1):
            bt_u(tuple(range(1, n + 1)), (), (), r)

        for (u_key, w_key), v in counts.items():
            su = set(u_key)
            sw = set(w_key)
            expected = 1 if (not (su & sw) and (su | sw) == s_n_set) else 0
            assert (v % 2) == expected, (n, u_key, w_key, v, expected)
            total_checked += 1

        # Verify every subset partition of S_n appears with odd count
        for mask in range(1 << t):
            u_key = tuple(sorted(s_n[i] for i in range(t) if (mask >> i) & 1))
            w_key = tuple(sorted(s_n[i] for i in range(t) if not ((mask >> i) & 1)))
            assert counts.get((u_key, w_key), 0) % 2 == 1, (n, u_key, w_key)

    print(
        "PASS: Lemma 3 (V_n(U, W) mod 2) verified for 1 <= n <= 7 ("
        + str(total_checked)
        + " (U, W) pairs incl. overlapping)"
    )


def enumerate_skolem_by_dedo(n):
    # Enumerate all perfect Skolem-type sequences of order n grouped by (D_E, D_O)
    used = [0] * (2 * n)
    diffs = set()
    by_dedo = {}
    total = 0

    def bt(pos):
        nonlocal total
        while pos < 2 * n and used[pos] != 0:
            pos += 1
        if pos == 2 * n:
            total += 1
            de = []
            do = []
            seen = set()
            for idx in range(2 * n):
                d = used[idx]
                if d in seen:
                    continue
                seen.add(d)
                if d % 2 == 0:
                    # 1-indexed position is idx + 1
                    if (idx + 1) % 2 == 0:
                        de.append(d)
                    else:
                        do.append(d)
            key = (tuple(sorted(de)), tuple(sorted(do)))
            by_dedo[key] = by_dedo.get(key, 0) + 1
            return
        for d in range(1, 2 * n - pos):
            if d in diffs or used[pos + d] != 0:
                continue
            used[pos] = d
            used[pos + d] = d
            diffs.add(d)
            bt(pos + 1)
            diffs.remove(d)
            used[pos] = 0
            used[pos + d] = 0

    bt(0)
    return total, by_dedo


def check_theorem1():
    expected_counts = {1: 1, 2: 1, 3: 5, 4: 29, 5: 145, 6: 957, 7: 8397}
    for n in range(1, 8):
        total, by_dedo = enumerate_skolem_by_dedo(n)
        assert total == expected_counts[n], (n, total, expected_counts[n])
        assert total % 4 == 1, (n, total)
        assert by_dedo[((), ())] == 1, (n, by_dedo[((), ())])
        for (de, do), v in by_dedo.items():
            if de or do:
                assert len(de) == len(do) >= 1
                assert not (set(de) & set(do))
                assert v % 2 == 0, (n, de, do, v)
                assert by_dedo.get((do, de), 0) == v, (n, de, do, v)
        print(
            "PASS: n="
            + str(n)
            + " total="
            + str(total)
            + " (mod 4 = 1), "
            + str(len(by_dedo) - 1)
            + " nonempty (D_E, D_O) classes all even and reversal-symmetric"
        )


def main():
    check_lemma1()
    check_lemma2()
    check_lemma3()
    check_theorem1()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
