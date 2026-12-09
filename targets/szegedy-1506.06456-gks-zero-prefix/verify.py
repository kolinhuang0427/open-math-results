"""
Exact verification suite for the affirmative resolution of Szegedy's Problem 2
(arXiv:1506.06456v1 / ECCC TR15-102, Section 2, Problem 2, main.tex L322-324):

    "Is there a (O(sqrt(n)), n) strategy in which Alice always answers with
     zero in the first n - O(sqrt(n)) steps?"

Uses pure Python standard library and exact integer arithmetic only
(no float, no complex, no single-slash division, no negative powers).
"""

import itertools
import math
import random


def ceil_div(a, b):
    assert b > 0
    return (a + b - 1) // b


def ceil_isqrt(n):
    assert n >= 0
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def sieve_primes(limit):
    if limit < 2:
        return []
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = 0
    is_p[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if is_p[i]:
            step = i
            start = i * i
            is_p[start : limit + 1 : step] = bytearray((limit - start) // step + 1)
    return [i for i in range(2, limit + 1) if is_p[i]]


def subset_sums_mod_p(counts, p):
    """
    Given counts[r - 1] = multiplicity of r in R' for r = 1..p-1,
    return a bitmask of all residues in Z/pZ reachable as subset sums of R'.
    Bit k is 1 iff k in Sigma(R').
    """
    full_mask = (1 << p) - 1
    mask = 1  # {0}
    for r in range(1, p):
        c = counts[r - 1]
        for _ in range(c):
            # Shift bitmask cyclically by r mod p
            shifted = ((mask << r) | (mask >> (p - r))) & full_mask
            mask |= shifted
            if mask == full_mask:
                return full_mask
    return mask


def excess_counts(raw_counts):
    return [c - 1 if c > 0 else 0 for c in raw_counts]


def color_of(j, p):
    """Even coloring c: {0, ..., n-1} -> {1, ..., p-1}."""
    return (j % (p - 1)) + 1


def alice_order_oblivious_move(arr, j, p, m):
    """
    Order-oblivious strategy S(A, j) depending ONLY on the current partial
    assignment arr in {None, 0, 1}^n and the queried index j (with arr[j] is None).
    """
    assert arr[j] is None
    n = len(arr)
    rem_indices = [idx for idx in range(n) if arr[idx] is None]
    if len(rem_indices) > m:
        return 0

    # Compute Q(A) = (sum_{i in X} c(i) + sum_{i in R} c(i)) mod p
    q_val = 0
    raw_counts_new = [0] * (p - 1)
    for idx in range(n):
        v = arr[idx]
        if v == 1:
            q_val = (q_val + color_of(idx, p)) % p
        elif v is None:
            c = color_of(idx, p)
            q_val = (q_val + c) % p
            if idx != j:
                raw_counts_new[c - 1] += 1

    sig_new = subset_sums_mod_p(excess_counts(raw_counts_new), p)
    if (sig_new >> q_val) & 1:
        return 1
    return 0


def bob_canonical_guess(arr, p, m):
    """
    Canonical Bob strategy T(sigma) = {j in {0..n-1} : {sigma, sigma xor e_j} in E(G)}.
    """
    n = len(arr)
    wt = 0
    res = 0
    for idx in range(n):
        if arr[idx] == 1:
            wt += 1
            res = (res + color_of(idx, p)) % p
    if wt > m:
        return []
    if res == 0:
        return [idx for idx in range(n) if arr[idx] == 1]
    if wt == m:
        return []
    c_star = p - res  # in {1, ..., p-1}
    return [idx for idx in range(n) if arr[idx] == 0 and color_of(idx, p) == c_star]


def suite_1_subset_sum_lemmas():
    # Exhaustive check of Lemma 1 & Lemma 2 for p = 3, 5, 7 at m = 2p - 3 and 2p - 2
    for p in (3, 5, 7):
        for m in (2 * p - 3, 2 * p - 2):
            full_mask = (1 << p) - 1
            total = 0
            for comb in itertools.combinations_with_replacement(range(1, p), m):
                total += 1
                counts = [0] * (p - 1)
                s = 0
                for x in comb:
                    counts[x - 1] += 1
                    s = (s + x) % p
                distinct = sum(1 for c in counts if c > 0)
                ex = excess_counts(counts)
                sig = subset_sums_mod_p(ex, p)
                assert (sig >> s) & 1, f"Lemma 2 failed for p={p}, m={m}, comb={comb}"
                if distinct <= p - 2:
                    assert sum(ex) >= p - 1
                    assert sig == full_mask
                elif m == 2 * p - 3 and distinct == p - 1:
                    # Subcase B: full sum of excess multiset equals sum(comb) mod p
                    ex_sum = sum((r + 1) * ex[r] for r in range(p - 1)) % p
                    assert ex_sum == s
            assert total == math.comb(m + p - 2, m)

    # Sharpness of m = 2p - 3 for all odd primes 5 <= p <= 97
    primes = [p for p in sieve_primes(97) if p >= 5]
    for p in primes:
        # Multiset U = {1^(p-1), 2, 3, ..., p-2} has size 2p - 4
        counts = [0] * (p - 1)
        counts[0] = p - 1
        for r in range(2, p - 1):
            counts[r - 1] = 1
        assert sum(counts) == 2 * p - 4
        s = sum((r + 1) * counts[r] for r in range(p - 1)) % p
        assert s == p - 1
        ex = excess_counts(counts)
        assert ex == [p - 2] + [0] * (p - 2)
        sig = subset_sums_mod_p(ex, p)
        assert sig == (1 << (p - 1)) - 1  # {0, 1, ..., p-2}
        assert ((sig >> s) & 1) == 0

    # Composite modulus counterexample q = 4: shows primality is needed for Lemma 1
    q = 4
    counts_q = [1, 4, 0]  # U = {1, 2, 2, 2, 2} of size 2q - 3 = 5
    ex_q = excess_counts(counts_q)  # {2, 2, 2}
    s_q = (1 + 4 * 2) % q  # 1
    sig_q = subset_sums_mod_p(ex_q, q)  # {0, 2}
    assert sig_q == ((1 << 0) | (1 << 2))
    assert ((sig_q >> s_q) & 1) == 0

    print("Suite 1 PASS: Lemma 1 & Lemma 2 exhaustive (p=3,5,7), sharpness (5<=p<=97), composite obstruction (q=4).")


def check_invariant(arr, p):
    """Verify Q(A) in Sigma(c(R(A))') directly from the partial assignment arr."""
    n = len(arr)
    q_val = 0
    raw_counts = [0] * (p - 1)
    for idx in range(n):
        v = arr[idx]
        if v == 1:
            q_val = (q_val + color_of(idx, p)) % p
        elif v is None:
            c = color_of(idx, p)
            q_val = (q_val + c) % p
            raw_counts[c - 1] += 1
    sig = subset_sums_mod_p(excess_counts(raw_counts), p)
    return ((sig >> q_val) & 1) == 1


def suite_2_exhaustive_gks_game():
    # Base cases n = 1..4 (trivial all-zero strategy: m = 1, cost = n <= 2 * ceil(sqrt(n)))
    for n in range(1, 5):
        bound = 2 * ceil_isqrt(n)
        assert n <= bound
        for mask in range(1 << n):
            arr = [(mask >> j) & 1 for j in range(n)]
            wt = sum(arr)
            if wt == 0:
                guess = list(range(n))
            elif wt == 1:
                guess = [j for j in range(n) if arr[j] == 1]
            else:
                guess = []
            assert len(guess) <= bound
        for pi in itertools.permutations(range(n)):
            arr = [None] * n
            for i in range(n - 1):
                arr[pi[i]] = 0
            for b in (0, 1):
                arr[pi[n - 1]] = b
                wt = sum(arr)
                guess = list(range(n)) if wt == 0 else [j for j in range(n) if arr[j] == 1]
                assert pi[n - 1] in guess
                assert len(guess) <= bound

    # Mod-p order-oblivious strategy exhaustive over ALL n! * 2 plays and ALL 2^n Bob inputs
    cases = [(5, 3, 3), (6, 3, 3), (7, 3, 3), (8, 3, 3), (8, 5, 7)]
    total_plays = 0
    for n, p, m in cases:
        bound = max(m, ceil_div(n, p - 1))
        if (n, p) != (8, 5):
            assert bound <= 2 * ceil_isqrt(n)

        # Verify Bob's worst-case output size over ALL 2^n binary strings
        for mask in range(1 << n):
            arr = [(mask >> j) & 1 for j in range(n)]
            T = bob_canonical_guess(arr, p, m)
            assert len(T) <= bound

        # Cache Alice's order-oblivious decision and invariant check by partial assignment
        move_cache = {}
        inv_cache = {}

        def alice_cached(arr_tuple, j):
            key = (arr_tuple, j)
            val = move_cache.get(key)
            if val is None:
                val = alice_order_oblivious_move(arr_tuple, j, p, m)
                move_cache[key] = val
            return val

        def inv_cached(arr_tuple):
            val = inv_cache.get(arr_tuple)
            if val is None:
                val = check_invariant(arr_tuple, p)
                inv_cache[arr_tuple] = val
            return val

        for pi in itertools.permutations(range(n)):
            arr = [None] * n
            # Check first n - m steps are identically 0
            for i in range(n - m):
                bit = alice_cached(tuple(arr), pi[i])
                assert bit == 0
                arr[pi[i]] = 0
            assert inv_cached(tuple(arr))
            # Check remaining m - 1 steps maintain Q(A) in Sigma(c(R)')
            for i in range(n - m, n - 1):
                bit = alice_cached(tuple(arr), pi[i])
                arr[pi[i]] = bit
                assert inv_cached(tuple(arr))
            # After step n - 1, verify edge condition sum(X) + c(pi[n-1]) == 0 (mod p)
            last = pi[n - 1]
            assert arr[last] is None
            sum_x = sum(color_of(idx, p) for idx in range(n) if arr[idx] == 1) % p
            assert (sum_x + color_of(last, p)) % p == 0
            for b in (0, 1):
                arr[last] = b
                T = bob_canonical_guess(arr, p, m)
                assert last in T
                assert len(T) <= bound
                total_plays += 1

    print(f"Suite 2 PASS: Exhaustive GKS game verified for n=1..4 and {cases} ({total_plays} mod-p plays).")


def suite_3_hypercube_subgraph_and_divider_chooser():
    """
    Independently construct the explicit subgraph G subset B(0^n, m) and verify:
      1. Exact maximum degree Delta(G) <= max(m, ceil(n / (p - 1))),
      2. Bipartiteness between {r(u) == 0} and {r(u) != 0},
      3. Independent bottom-up Divider-Chooser game DP on G cap Q_U for EVERY
         U in binom([n], m) (without invoking Alice's strategy).
    """
    cases = [(5, 3, 3), (6, 3, 3), (7, 3, 3), (8, 3, 3), (9, 3, 3), (10, 3, 3), (9, 5, 7)]
    for n, p, m in cases:
        bound = max(m, ceil_div(n, p - 1))
        # Build G on vertices of weight <= m
        verts = []
        for w in range(m + 1):
            for comb in itertools.combinations(range(n), w):
                mask = 0
                for bit in comb:
                    mask |= 1 << bit
                verts.append(mask)
        deg = {v: 0 for v in verts}
        edges = set()
        for v in verts:
            wt = v.bit_count()
            if wt == m:
                continue
            r_v = sum(color_of(j, p) for j in range(n) if (v >> j) & 1) % p
            for j in range(n):
                if not ((v >> j) & 1):
                    if (r_v + color_of(j, p)) % p == 0:
                        u = v | (1 << j)
                        assert r_v != 0
                        r_u = sum(color_of(t, p) for t in range(n) if (u >> t) & 1) % p
                        assert r_u == 0
                        edges.add((v, u))
                        deg[v] += 1
                        deg[u] += 1

        max_deg = max(deg.values())
        assert max_deg <= bound, f"Degree exceeded: {max_deg} > {bound}"

        # Verify independent Divider-Chooser DP on Q_U for EVERY m-subset U of [n]
        subcubes_by_dim = [[] for _ in range(m + 1)]
        for stars in range(1, 1 << m):
            d = stars.bit_count()
            rem = ((1 << m) - 1) ^ stars
            ones = rem
            while True:
                subcubes_by_dim[d].append((ones, stars))
                if ones == 0:
                    break
                ones = (ones - 1) & rem

        full_stars = (1 << m) - 1
        num_U = 0
        for U in itertools.combinations(range(n), m):
            num_U += 1
            local_to_global = [0] * (1 << m)
            for idx in range(m):
                bit_pos = 1 << U[idx]
                step = 1 << idx
                for prev in range(step):
                    local_to_global[prev | step] = local_to_global[prev] | bit_pos

            win = {}
            for ones, stars in subcubes_by_dim[1]:
                u0 = local_to_global[ones]
                u1 = local_to_global[ones | stars]
                win[(ones, stars)] = (u0, u1) in edges

            for d in range(2, m + 1):
                for ones, stars in subcubes_by_dim[d]:
                    ok = True
                    s_tmp = stars
                    while s_tmp:
                        lsb = s_tmp & -s_tmp
                        nstars = stars ^ lsb
                        if not (win[(ones, nstars)] or win[(ones | lsb, nstars)]):
                            ok = False
                            break
                        s_tmp ^= lsb
                    win[(ones, stars)] = ok

            assert win[(0, full_stars)], f"Divider wins on U={U} for n={n}, p={p}, m={m}"
        assert num_U == math.comb(n, m)

    print(f"Suite 3 PASS: Explicit subgraph G degree and independent Divider-Chooser DP verified for {cases}.")


def suite_4_bertrand_and_asymptotic_parameters():
    """
    Verify Corollary 1 (explicit Bertrand's postulate bound <= 2*ceil(sqrt(n))
    and m = 2p - 3 < 2*sqrt(n) with m < n) for EVERY 1 <= n <= 100,000,
    and Corollary 2 (asymptotic sqrt(2n) prime choice) for EVERY 8 <= n <= 100,000.
    """
    N_MAX = 100000
    s_max = ceil_isqrt(N_MAX)
    primes = sieve_primes(s_max + 200)
    limit = s_max + 200
    next_p = [0] * (limit + 1)
    cur = 0
    p_idx = len(primes) - 1
    for x in range(limit, -1, -1):
        while p_idx >= 0 and primes[p_idx] >= x:
            cur = primes[p_idx]
            p_idx -= 1
        next_p[x] = cur

    # Corollary 1 check for all 1 <= n <= 100,000
    for n in range(1, N_MAX + 1):
        s = ceil_isqrt(n)
        if n <= 4:
            m = 1
            cost = n
            assert m * m < 4 * n
            assert cost <= 2 * s
        else:
            assert s >= 3
            k = ceil_div(s, 2)
            assert k >= 2
            p = next_p[k + 1]
            assert k < p < 2 * k
            assert p % 2 == 1
            assert p <= s
            m = 2 * p - 3
            assert m <= 2 * s - 3
            assert m * m < 4 * n  # exact integer check for m < 2*sqrt(n)
            assert m < n
            blk = ceil_div(n, p - 1)
            assert blk <= 2 * s
            cost = m if m >= blk else blk
            assert cost <= 2 * s

    # Corollary 2 check: smallest prime p >= ceil(sqrt(n/2)) + 1 for 8 <= n <= 100,000
    worst_ratio_num = 0
    worst_ratio_den = 1
    for n in range(8, N_MAX + 1):
        target = ceil_isqrt(ceil_div(n, 2)) + 1
        p = next_p[target]
        assert p >= 3 and p % 2 == 1
        m = 2 * p - 3
        assert m < n
        blk = ceil_div(n, p - 1)
        cost = m if m >= blk else blk
        if n >= 10000:
            # Verify cost^2 / n < 26 / 10 (prime gap 113->127 gives 63001/25089 < 2.512)
            assert 10 * cost * cost < 26 * n
        if n >= 50000:
            # Verify cost^2 / n < 23 / 10 (prime gap 199->211 gives 175561/78409 < 2.24)
            assert 10 * cost * cost < 23 * n
        if n == N_MAX:
            assert p == 227 and m == 451 and blk == 443 and cost == 451
            worst_ratio_num = cost * cost
            worst_ratio_den = n

    assert worst_ratio_num == 203401 and worst_ratio_den == 100000
    print(f"Suite 4 PASS: Corollary 1 verified for all 1..{N_MAX}; Corollary 2 at n={N_MAX}: p=227, m=451, cost=451 (cost^2/n = 203401/100000).")


def suite_5_large_n_stress_test():
    """
    Deterministic seeded stress test (plus adversarial color-ordered permutations)
    of the exact order-oblivious protocol at n in {25, 50, 100, 500, 2000}.
    """
    primes = sieve_primes(200)
    rng = random.Random(20261209)
    total_runs = 0
    for n in (25, 50, 100, 500, 2000):
        s = ceil_isqrt(n)
        k = ceil_div(s, 2)
        p = next(pr for pr in primes if pr > k)
        assert k < p < 2 * k
        m = 2 * p - 3
        bound = max(m, ceil_div(n, p - 1))
        assert bound <= 2 * s and m < n

        perms = []
        perms.append(list(range(n)))
        perms.append(list(range(n - 1, -1, -1)))
        perms.append(sorted(range(n), key=lambda j: (color_of(j, p), j)))
        perms.append(sorted(range(n), key=lambda j: (-color_of(j, p), j)))
        for _ in range(40):
            perm = list(range(n))
            rng.shuffle(perm)
            perms.append(perm)

        for pi in perms:
            arr = [None] * n
            for i in range(n - m):
                if n <= 100 or i == 0 or i == n - m - 1:
                    assert alice_order_oblivious_move(arr, pi[i], p, m) == 0
                arr[pi[i]] = 0
            assert check_invariant(arr, p)
            for i in range(n - m, n - 1):
                bit = alice_order_oblivious_move(arr, pi[i], p, m)
                arr[pi[i]] = bit
                assert check_invariant(arr, p)
            last = pi[n - 1]
            sum_x = sum(color_of(idx, p) for idx in range(n) if arr[idx] == 1) % p
            assert (sum_x + color_of(last, p)) % p == 0
            for b in (0, 1):
                arr[last] = b
                T = bob_canonical_guess(arr, p, m)
                assert last in T
                assert len(T) <= bound
                total_runs += 1

    print(f"Suite 5 PASS: Large-n stress test (n up to 2000) passed all {total_runs} adversarial & random plays.")


def main():
    suite_1_subset_sum_lemmas()
    suite_2_exhaustive_gks_game()
    suite_3_hypercube_subgraph_and_divider_chooser()
    suite_4_bertrand_and_asymptotic_parameters()
    suite_5_large_n_stress_test()
    print("ALL 5 SUITES PASS")


if __name__ == "__main__":
    main()
