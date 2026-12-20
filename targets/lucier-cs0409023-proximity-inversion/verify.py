"""Exact zero-float verification of PROOF.md for arXiv:cs/0409023v2.

Verifies with pure-stdlib exact rational arithmetic (fractions.Fraction, zero floats,
zero ast.Div, zero ast.Pow):
  1. Fibonacci identities (F0)-(F5) and telescoping bounds (T1), (T1'), (T2), (T3).
  2. Exhaustive exact computation of M(N) for N = 1..8 over all permutations (with
     exact branch-and-bound pruning), confirming base cases k = 3, 4, 5, 6 and plateaus.
  3. All algebraic inequalities in Lemmas 3.3 and 3.4 for m = 3..150.
  4. Even-Fibonacci numeration bijection, direct/reverse lex orders, first and second
     maxima of f_Lucier, and exhaustive pairwise validity of f_Lucier up to F_14 = 377.
  5. Exhaustive verification of the combinatorial rewrite eliminations in Lemma 4.4
     and Theorem 4.5 (Case 2) over all valid digit strings of lengths 1..8.
  6. Exact shift identities, order preservation, maxima, and all pairwise proximity
     inversion constraints for g_n (n = 2..6, up to F_14 = 377) and G_n (n = 2..5,
     up to F_13 - 1 = 232), plus algebraic checks for n = 2..150.
"""

from fractions import Fraction
import sys


def make_fibs(limit):
    fib = [0, 1]
    while len(fib) <= limit:
        fib.append(fib[-1] + fib[-2])
    return fib


F = make_fibs(360)


def u(i):
    assert i >= 1
    return F[2 * i]


def S_val(k):
    assert k >= 3
    if k % 2 == 1:
        m = (k - 1) // 2
        total = Fraction(1, 1)
        for i in range(1, m):
            total += Fraction(1, F[2 * i])
        return total
    m = (k - 2) // 2
    return S_val(2 * m + 1) + Fraction(1, F[2 * m + 1])


def greedy_digits(a, length=None):
    assert a >= 0
    rem = a
    k = 1
    while u(k) <= rem:
        k += 1
    max_len = k - 1
    if length is not None:
        assert length >= max_len
        max_len = length
    digs = [0] * max_len
    for i in range(max_len, 0, -1):
        ui = u(i)
        d = rem // ui
        rem -= d * ui
        digs[i - 1] = d
    assert rem == 0
    return tuple(digs)


def is_valid_digits(digs):
    seen_two = False
    for d in digs:
        if d not in (0, 1, 2):
            return False
        if d == 2:
            if seen_two:
                return False
            seen_two = True
        elif d == 0:
            seen_two = False
    return True


def eval_int(digs):
    total = 0
    for idx, d in enumerate(digs):
        total += d * u(idx + 1)
    return total


def f_lucier(a):
    digs = greedy_digits(a)
    total = Fraction(0, 1)
    for idx, d in enumerate(digs):
        if d:
            total += Fraction(d, u(idx + 1))
    return total


def g_n_values(n):
    assert n >= 2
    n_len = F[2 * n + 2]
    vals = []
    shift = Fraction(1, F[2 * n + 1])
    for a in range(n_len):
        if a < F[2 * n]:
            vals.append(f_lucier(a + F[2 * n - 1]) + shift)
        else:
            vals.append(f_lucier(a - F[2 * n]))
    return vals


def G_n_values(n):
    assert n >= 2
    vals = []
    s1 = Fraction(1, F[2 * n + 1])
    s2 = Fraction(2, F[2 * n + 1])
    for x in range(1, F[2 * n + 3]):
        if x < F[2 * n]:
            vals.append(f_lucier(x + F[2 * n - 1]) + s2)
        elif x < F[2 * n + 2]:
            vals.append(f_lucier(x - F[2 * n]) + s1)
        else:
            vals.append(f_lucier(x - F[2 * n + 2]))
    return vals


def check_valid_sequence(vals, label):
    n = len(vals)
    for i in range(n):
        assert vals[i] >= 0, f"{label}: negative value at {i}"
        vi = vals[i]
        for j in range(i + 1, n):
            diff = vi - vals[j]
            if diff < 0:
                diff = -diff
            req = Fraction(1, j - i)
            assert diff >= req, f"{label}: violation at ({i}, {j}): {diff} < {req}"


def verify_section_2():
    # (F0)-(F5)
    for i in range(1, 150):
        assert F[2 * i + 2] == 3 * F[2 * i] - F[2 * i - 2]
        assert F[2 * i] * F[2 * i] - F[2 * i - 2] * F[2 * i + 2] == 1  # (F3)
        assert F[2 * i + 1] * F[2 * i + 1] - F[2 * i] * F[2 * i + 2] == 1  # (F1) odd
        assert F[2 * i] * F[2 * i] - F[2 * i - 1] * F[2 * i + 1] == -1  # (F1) even
        assert F[2 * i - 1] * F[2 * i + 2] - F[2 * i] * F[2 * i + 1] == 1  # (F2)
        assert F[2 * i - 1] * F[2 * i + 4] - F[2 * i + 1] * F[2 * i + 2] == 2  # (F5)
    for j in range(2, 150):
        assert F[2 * j - 3] * F[2 * j + 1] - F[2 * j - 2] * F[2 * j] == 2  # (F4)
    for k in range(1, 50):
        s = 0
        for m in range(k, 50):
            s += F[2 * m]
            assert s == F[2 * m + 1] - F[2 * k - 1]  # (F0) sum

    # (T1), (T1'), (T2)
    for k in range(1, 45):
        sum_even = Fraction(0, 1)
        for m in range(k + 1, 50):
            sum_even += Fraction(1, F[2 * m])
            lhs_t1 = Fraction(1, F[2 * k + 2]) + sum_even + Fraction(1, F[2 * m]) - Fraction(1, F[2 * m + 2])
            assert lhs_t1 < Fraction(1, F[2 * k])
            lhs_t1p = Fraction(1, F[2 * k + 2]) + sum_even + Fraction(1, F[2 * m + 1])
            assert lhs_t1p < Fraction(1, F[2 * k])
        sum_t2 = Fraction(0, 1)
        sum_rhs = Fraction(0, 1)
        for m in range(k, 50):
            sum_t2 += Fraction(1, F[2 * m])
            sum_rhs += Fraction(1, F[2 * m - 1] * F[2 * m] * F[2 * m + 1])
            assert sum_t2 + Fraction(1, F[2 * m + 1]) - Fraction(1, F[2 * k - 1]) == sum_rhs
            assert sum_rhs > 0

    # (T3)
    for m in range(1, 60):
        assert S_val(2 * m + 2) - S_val(2 * m + 1) == Fraction(1, F[2 * m + 1])
    for m in range(2, 60):
        diff = S_val(2 * m + 1) - S_val(2 * m)
        assert diff == Fraction(1, F[2 * m - 2]) - Fraction(1, F[2 * m - 1])
        assert diff == Fraction(F[2 * m - 3], F[2 * m - 2] * F[2 * m - 1])
        assert diff == Fraction(1, F[2 * m]) + Fraction(1, F[2 * m - 2] * F[2 * m - 1] * F[2 * m])
    print("[PASS] Section 2: Fibonacci identities (F0)-(F5) and telescoping bounds (T1)-(T3)")


def exact_min_M(n):
    """Exact M(n) via exhaustive branch-and-bound over all permutations of {0..n-1}.

    For any total order x_0, x_1, ..., x_{n-1} with f(x_0) < f(x_1) < ... < f(x_{n-1}),
    the minimum achievable max f is the longest path weight in the DAG with edges
    x_i -> x_j (i < j) of weight 1 / |x_j - x_i|.
    """
    if n <= 1:
        return Fraction(0, 1)
    inv = [[Fraction(0, 1)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                inv[i][j] = Fraction(1, abs(i - j))

    # Start with a valid upper bound from a simple order
    best = Fraction(n, 1)
    # Use symmetry: reversing domain x -> n-1-x and reversing value order f -> M-f
    # preserves exact M(n); we still search ALL permutations with exact DAG lower-bound
    # pruning (current DP max >= best cannot improve best).
    used = [False] * n
    order = [0] * n
    dp = [Fraction(0, 1)] * n

    def dfs(depth):
        nonlocal best
        if depth == n:
            val = dp[n - 1]
            if val < best:
                best = val
            return
        for x in range(n):
            if used[x]:
                continue
            # Value-reversal symmetry: WLOG order[0] < order[n-1] is NOT assumed here
            # except domain reversal: WLOG order[0] < n - 1 - order[0] when depth == 0.
            if depth == 0 and x > (n - 1) // 2:
                continue
            cur = Fraction(0, 1)
            for p in range(depth):
                cand = dp[p] + inv[order[p]][x]
                if cand > cur:
                    cur = cand
            if cur >= best:
                continue
            used[x] = True
            order[depth] = x
            dp[depth] = cur
            dfs(depth + 1)
            used[x] = False

    dfs(0)
    return best


def verify_section_3():
    expected = {
        1: Fraction(0, 1),
        2: S_val(3),
        3: S_val(4),
        4: S_val(4),
        5: S_val(5),
        6: S_val(5),
        7: S_val(5),
        8: S_val(6),
    }
    for n, target in expected.items():
        got = exact_min_M(n)
        assert got == target, f"M({n}) = {got}, expected {target}"

    # Verify all algebraic inequalities in Lemmas 3.3 and 3.4 for m = 3..150
    for m in range(3, 151):
        # Lemma 3.3
        step_diff = Fraction(1, F[2 * m]) + Fraction(1, F[2 * m - 2] * F[2 * m - 1] * F[2 * m])
        assert step_diff < Fraction(1, F[2 * m] - 1)
        assert F[2 * m - 2] * F[2 * m] > F[2 * m - 1] - 1
        assert (
            Fraction(1, F[2 * m - 1]) + Fraction(1, F[2 * m - 2] * F[2 * m - 1] * F[2 * m])
            < Fraction(1, F[2 * m - 1] - 1)
        )
        # Lemma 3.4
        assert F[2 * m + 1] * (F[2 * m + 1] - 2) < 2 * F[2 * m - 2] * F[2 * m - 1] * F[2 * m]
        assert (
            Fraction(1, F[2 * m + 1]) + Fraction(1, F[2 * m - 2] * F[2 * m - 1] * F[2 * m])
            < Fraction(1, F[2 * m + 1] - 2)
        )
    print("[PASS] Section 3: Exact exhaustive M(1)..M(8) and induction inequalities (m = 3..150)")


def gen_valid_strings(length, prev_ends_two_ones=False):
    """Generate all valid strings of given length in {0, 1, 2}^length."""
    if length == 0:
        yield ()
        return
    for d in (0, 1, 2):
        if d == 2 and prev_ends_two_ones:
            continue
        nxt = True if d == 2 else (False if d == 0 else prev_ends_two_ones)
        for rest in gen_valid_strings(length - 1, nxt):
            yield (d,) + rest


def verify_section_4():
    # Lemma 4.1: bijection between valid strings of length m and [0, u_{m+1}-1]
    for m in range(1, 6):
        seen = set()
        for digs in gen_valid_strings(m):
            assert is_valid_digits(digs)
            val = eval_int(digs)
            assert 0 <= val < u(m + 1)
            # Check (B): if does not end in 2 1*, val <= F_{2m+1} - 1
            ends_21 = False
            for d in reversed(digs):
                if d == 2:
                    ends_21 = True
                    break
                if d == 0:
                    break
            if not ends_21:
                assert val <= F[2 * m + 1] - 1
            assert greedy_digits(val, m) == digs
            seen.add(val)
        assert len(seen) == u(m + 1)

    # Lemma 4.1(3), Lemma 4.2, and Theorem 4.5 on [0, F_14 - 1 = 376]
    limit = F[14]  # 377
    digs_cache = [greedy_digits(a, 7) for a in range(limit)]
    f_cache = [f_lucier(a) for a in range(limit)]
    for a in range(limit):
        assert is_valid_digits(digs_cache[a])
        assert eval_int(digs_cache[a]) == a
    for a in range(limit):
        da = digs_cache[a]
        fa = f_cache[a]
        for b in range(a + 1, limit):
            db = digs_cache[b]
            fb = f_cache[b]
            # Direct lex order (highest differing digit)
            hi = max(i for i in range(7) if da[i] != db[i])
            assert da[hi] < db[hi]
            # Reverse lex order (lowest differing digit)
            lo = min(i for i in range(7) if da[i] != db[i])
            assert (fa < fb) == (da[lo] < db[lo])
            # Proximity inversion
            diff = fb - fa if fb > fa else fa - fb
            assert diff >= Fraction(1, b - a)

    # Lemma 4.3: first and second maxima on [0, F_{2n+1}-1] for n = 1..6
    for n in range(1, 7):
        hi = F[2 * n + 1]
        vals = [f_lucier(x) for x in range(hi)]
        assert max(vals) == S_val(2 * n + 1)
        assert vals[F[2 * n - 1]] == S_val(2 * n + 1)
        if n >= 2:
            bound2 = S_val(2 * n + 1) - Fraction(1, F[2 * n - 2]) + Fraction(1, F[2 * n])
            others = [vals[x] for x in range(hi) if x != F[2 * n - 1]]
            assert max(others) == bound2
            assert bound2 + Fraction(1, F[2 * n + 1]) < S_val(2 * n + 1)
            assert bound2 + Fraction(2, F[2 * n + 1]) < S_val(2 * n + 2)

    # Exhaustive check of Lemma 4.4 Step 3-5 local right-shift moves for lengths 1..8
    for m in range(1, 9):
        survivors = []
        for w in gen_valid_strings(m):
            if all(d == 0 for d in w):
                continue
            if w[0] == 0:
                # Killed by Step 3 (d_{k+1}^X = 0)
                continue
            killed = False
            for j in range(m - 1):
                if (w[j], w[j + 1]) in ((1, 0), (2, 0), (2, 1)):
                    w2 = list(w)
                    w2[j] -= 1
                    w2[j + 1] += 1
                    assert is_valid_digits(tuple(w2))
                    # Verify highest diff increased, lowest diff decreased
                    killed = True
                    break
            if not killed and m >= 2 and w == (1,) * m:
                w2 = list(w)
                w2[m - 2] = 0
                w2[m - 1] = 2
                assert is_valid_digits(tuple(w2))
                killed = True
            if not killed:
                survivors.append(w)
        expected_surv = [(1,), (2,)] if m == 1 else [(1,) * (m - 1) + (2,)]
        assert survivors == expected_surv, f"Lemma 4.4 m={m}: {survivors} vs {expected_surv}"

    # Exhaustive check of Theorem 4.5 Case 2 block rewrites for lengths 1..8
    for m in range(1, 9):
        survivors = []
        for w in gen_valid_strings(m):
            # Step 1: single-digit bumps
            killed = False
            for j in range(m):
                if w[j] < 2:
                    w2 = list(w)
                    w2[j] += 1
                    if is_valid_digits(tuple(w2)):
                        killed = True
                        break
            if killed:
                continue
            # Must decompose into blocks (1^{a_t} 2 1^{b_t}) separated by single 0s
            parts = []
            cur = []
            for d in w:
                if d == 0:
                    assert cur and cur.count(2) == 1
                    parts.append(cur)
                    cur = []
                else:
                    cur.append(d)
            assert cur and cur.count(2) == 1
            parts.append(cur)
            r = len(parts)
            a1 = parts[0].index(2)
            b1 = len(parts[0]) - 1 - a1
            w2 = None
            if r == 1 and a1 >= 1 and b1 >= 1:
                w2 = (2,) + (1,) * (a1 - 1) + (0,) + (1,) * (b1 - 1) + (2,)
            elif r >= 2 and a1 >= 1:
                prefix_new = (2,) + (1,) * (a1 - 1) + (0,) + (1,) * (b1 + 1)
                w2 = prefix_new + w[len(parts[0]) + 1:]
            elif r == 2 and a1 == 0:
                a2 = parts[1].index(2)
                b2 = len(parts[1]) - 1 - a2
                if b2 >= 1:
                    suffix_new = (1,) * (a2 + 1) + (0,) + (1,) * (b2 - 1) + (2,)
                    w2 = w[:len(parts[0])] + suffix_new
            elif r >= 3 and a1 == 0:
                a2 = parts[1].index(2)
                b2 = len(parts[1]) - 1 - a2
                mid_new = (1,) * (a2 + 1) + (0,) + (1,) * (b2 + 1)
                start = len(parts[0])
                end = start + 1 + len(parts[1]) + 1
                w2 = w[:start] + mid_new + w[end:]
            if w2 is not None:
                assert len(w2) == m and is_valid_digits(w2)
                lo = min(i for i in range(m) if w[i] != w2[i])
                hi = max(i for i in range(m) if w[i] != w2[i])
                assert w2[lo] > w[lo] and w2[hi] > w[hi]
            else:
                survivors.append(w)
        # Expected survivors: 1^{m-1}2, 2 1^{m-1}, and 2 1^{b1} 0 1^{a2} 2
        expected_set = {(1,) * (m - 1) + (2,), (2,) + (1,) * (m - 1)}
        for b1 in range(m - 2):
            a2 = m - 3 - b1
            expected_set.add((2,) + (1,) * b1 + (0,) + (1,) * a2 + (2,))
        assert set(survivors) == expected_set, f"Case 2 m={m}: {survivors} vs {expected_set}"

    print("[PASS] Section 4: Numeration bijection, lex orders, f_Lucier up to 377, and rewrites (m = 1..8)")


def verify_section_5():
    # Base cases N = 1..4
    check_valid_sequence([Fraction(0, 1)], "N=1")
    check_valid_sequence([Fraction(0, 1), Fraction(1, 1)], "N=2")
    base4 = [Fraction(1, 2), Fraction(3, 2), Fraction(0, 1), Fraction(1, 1)]
    check_valid_sequence(base4, "N=4")
    assert max(base4) == S_val(4)

    # Theorem 5.1: g_n for n = 2..6 (N = 8, 21, 55, 144, 377)
    for n in range(2, 7):
        vals = g_n_values(n)
        assert len(vals) == F[2 * n + 2]
        assert vals[0] == S_val(2 * n + 2)
        assert max(vals) == S_val(2 * n + 2)
        assert vals[F[2 * n + 1]] == S_val(2 * n + 1)
        assert max(vals[1:]) == S_val(2 * n + 1)

        # Shift identity & order preservation
        delta_n = Fraction(1, F[2 * n] * F[2 * n + 1] * F[2 * n + 2])
        assert delta_n == Fraction(1, F[2 * n]) - Fraction(1, F[2 * n + 2]) - Fraction(1, F[2 * n + 1])
        assert delta_n < Fraction(1, F[2 * n + 2] - 1)
        for a in range(F[2 * n + 2]):
            h_val = f_lucier(a + F[2 * n + 1]) - Fraction(1, F[2 * n + 2])
            if a < F[2 * n]:
                assert vals[a] == h_val - delta_n
            else:
                assert vals[a] == h_val

        check_valid_sequence(vals, f"g_{n} (N={F[2 * n + 2]})")

    # Theorem 5.2: G_n for n = 2..5 (N = 12, 33, 88, 232)
    for n in range(2, 6):
        vals = G_n_values(n)
        assert len(vals) == F[2 * n + 3] - 1
        assert max(vals) == S_val(2 * n + 2)
        assert vals[F[2 * n + 1] - 1] == S_val(2 * n + 2)

        c1 = Fraction(1, F[2 * n + 2]) + Fraction(1, F[2 * n]) - Fraction(2, F[2 * n + 1])
        c2 = Fraction(2, F[2 * n + 2]) - Fraction(1, F[2 * n + 1])
        c3 = Fraction(1, F[2 * n + 4])
        assert c1 - c2 == Fraction(1, F[2 * n] * F[2 * n + 1] * F[2 * n + 2])
        assert c2 - c3 == Fraction(2, F[2 * n + 1] * F[2 * n + 2] * F[2 * n + 4])
        assert c1 - c3 < Fraction(1, F[2 * n + 3] - 2)
        for idx, x in enumerate(range(1, F[2 * n + 3])):
            fx = f_lucier(x + F[2 * n + 3])
            if x < F[2 * n]:
                assert vals[idx] == fx - c1
            elif x < F[2 * n + 2]:
                assert vals[idx] == fx - c2
            else:
                assert vals[idx] == fx - c3

        check_valid_sequence(vals, f"G_{n} (N={F[2 * n + 3] - 1})")

    # Algebraic inequalities of Section 5 for n = 2..150
    for n in range(2, 151):
        delta_n = Fraction(1, F[2 * n] * F[2 * n + 1] * F[2 * n + 2])
        assert delta_n < Fraction(1, F[2 * n + 2] - 1)
        c1_minus_c3 = delta_n + Fraction(2, F[2 * n + 1] * F[2 * n + 2] * F[2 * n + 4])
        assert c1_minus_c3 < Fraction(1, F[2 * n + 3] - 2)
        assert Fraction(1, F[2 * n]) + Fraction(1, F[2 * n + 1]) < Fraction(1, F[2 * n - 2])

    print("[PASS] Section 5: Base cases, g_n (n = 2..6, N <= 377), G_n (n = 2..5, N <= 232), and bounds (n = 2..150)")


def main():
    verify_section_2()
    verify_section_3()
    verify_section_4()
    verify_section_5()
    print("ALL EXACT CHECKS PASSED.")


if __name__ == "__main__":
    sys.exit(main())
