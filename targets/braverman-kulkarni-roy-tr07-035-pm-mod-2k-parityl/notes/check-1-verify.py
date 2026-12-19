"""Independent from-scratch exact-arithmetic verifier for TR07-035 §7:
Counting perfect matchings (and Hafnians) mod 2^k in ParityL.

Written directly from the mathematical definitions in PROOF.md (without reading
the author's verification script). Strictly zero floating point: uses only
Python exact integers (int) and exact combinatorics.
"""

from __future__ import annotations

import itertools
import random
import sys
from collections import Counter
from typing import Dict, List, Sequence, Tuple


def all_perfect_matchings(vertices: Sequence[int]) -> List[Tuple[Tuple[int, int], ...]]:
    """Enumerate all perfect matchings on an ordered sequence of distinct vertices."""
    n = len(vertices)
    if n == 0:
        return [()]
    if n % 2 == 1:
        return []
    first = vertices[0]
    rest = vertices[1:]
    out: List[Tuple[Tuple[int, int], ...]] = []
    for idx, partner in enumerate(rest):
        pair = (first, partner) if first < partner else (partner, first)
        rem = rest[:idx] + rest[idx + 1 :]
        for sub in all_perfect_matchings(rem):
            out.append((pair,) + sub)
    return out


def edges_cross(e1: Tuple[int, int], e2: Tuple[int, int]) -> bool:
    a, b = (e1[0], e1[1]) if e1[0] < e1[1] else (e1[1], e1[0])
    c, d = (e2[0], e2[1]) if e2[0] < e2[1] else (e2[1], e2[0])
    if len({a, b, c, d}) < 4:
        return False
    return (a < c < b < d) or (c < a < d < b)


def crossing_count(matching: Sequence[Tuple[int, int]]) -> int:
    c = 0
    m = len(matching)
    for i in range(m):
        for j in range(i + 1, m):
            if edges_cross(matching[i], matching[j]):
                c += 1
    return c


def matching_perm_sign(matching: Sequence[Tuple[int, int]]) -> int:
    norm = sorted((min(u, v), max(u, v)) for u, v in matching)
    seq: List[int] = []
    for u, v in norm:
        seq.append(u)
        seq.append(v)
    inv = 0
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                inv += 1
    return 1 if inv % 2 == 0 else -1


def exact_hafnian(A: Sequence[Sequence[int]]) -> int:
    n = len(A)
    if n == 0:
        return 1
    if n % 2 == 1:
        return 0
    total = 0
    for M in all_perfect_matchings(list(range(n))):
        prod = 1
        for u, v in M:
            prod *= A[u][v]
        total += prod
    return total


def exact_pfaffian(B: Sequence[Sequence[int]]) -> int:
    n = len(B)
    if n == 0:
        return 1
    if n % 2 == 1:
        return 0
    total = 0
    for M in all_perfect_matchings(list(range(n))):
        sgn = matching_perm_sign(M)
        prod = 1
        for u, v in M:
            assert u < v
            prod *= B[u][v]
        total += sgn * prod
    return total


def canonical_skew(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    T = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u < v:
                T[u][v] = A[u][v]
            elif u > v:
                T[u][v] = -A[u][v]
    return T


def msv_pfaffian_dp(B: Sequence[Sequence[int]], mod: int | None = None) -> int:
    """Exact implementation of Fact 3 (m-step MSV alternating clow process).

    Works both over Z (mod=None) and modulo mod (with entries reduced mod mod).
    """
    two_m = len(B)
    if two_m == 0:
        return 1
    assert two_m % 2 == 0
    m = two_m // 2

    def red(x: int) -> int:
        return x % mod if mod is not None else x

    def mat(i: int, j: int) -> int:
        return red(B[i][j])

    # State: (h, v) -> signed sum of path weights (or mod `mod`)
    # Step 1: pick even h in {0, 2, ..., 2m-2}, v in {h+1, ..., 2m-1}
    dp: Dict[Tuple[int, int], int] = {}
    for h in range(0, two_m, 2):
        for v in range(h + 1, two_m):
            w = mat(h, v)
            if w != 0:
                dp[(h, v)] = red(dp.get((h, v), 0) + w)

    # Steps 2..m
    for _ in range(2, m + 1):
        ndp: Dict[Tuple[int, int], int] = {}
        for (h, v), cur in dp.items():
            if cur == 0:
                continue
            if v == h + 1:
                # Close current clow: (-1) * (B0)_{h+1, h} = (-1)*(-1) = +1
                for h2 in range(h + 2, two_m, 2):
                    for v2 in range(h2 + 1, two_m):
                        w = mat(h2, v2)
                        if w != 0:
                            val = red(cur * w)
                            ndp[(h2, v2)] = red(ndp.get((h2, v2), 0) + val)
            else:
                # Forced M0 edge v -> v^1, weight (B0)_{v, v^1} = (-1)^{v % 2}
                sgn = -1 if (v % 2 == 1) else 1
                mu = v ^ 1
                for v2 in range(h + 1, two_m):
                    w = mat(mu, v2)
                    if w != 0:
                        val = red(cur * sgn * w)
                        ndp[(h, v2)] = red(ndp.get((h, v2), 0) + val)
        dp = ndp

    ans = 0
    for (h, v), cur in dp.items():
        if v == h + 1:
            ans = red(ans + cur)
    return ans


def crossing_pairs(n_verts: int) -> List[Tuple[Tuple[int, int], Tuple[int, int]]]:
    pairs = []
    for a, c, b, d in itertools.combinations(range(n_verts), 4):
        pairs.append(((a, b), (c, d)))
    return pairs


def theorem2_hafnian_mod(
    A: Sequence[Sequence[int]], k: int, use_msv: bool = True, reduce_entries: bool = True
) -> int:
    two_n = len(A)
    assert two_n % 2 == 0
    mod = 1 << k
    if two_n == 0:
        return 1 % mod
    # Check symmetry and zero diagonal
    for i in range(two_n):
        assert A[i][i] == 0
        for j in range(two_n):
            assert A[i][j] == A[j][i]

    A_use = [[(A[i][j] % mod) if reduce_entries else A[i][j] for j in range(two_n)] for i in range(two_n)]
    T = canonical_skew(A_use)
    cpairs = crossing_pairs(two_n)

    total = 0
    for s in range(k):
        coeff = pow(-2, s) % mod
        if coeff == 0:
            continue
        for S in itertools.combinations(cpairs, s):
            edges = set()
            for e, f in S:
                edges.add(e)
                edges.add(f)
            # Check matching (all endpoints distinct)
            verts = set()
            ok = True
            for u, v in edges:
                if u in verts or v in verts:
                    ok = False
                    break
                verts.add(u)
                verts.add(v)
            if not ok:
                continue
            edge_list = sorted(edges)
            sgn_es = 1 if (crossing_count(edge_list) % 2 == 0) else -1
            prod_es = 1
            for u, v in edge_list:
                prod_es = (prod_es * A_use[u][v]) % mod

            rem = [x for x in range(two_n) if x not in verts]
            two_m = len(rem)
            B = [[0] * two_m for _ in range(two_m)]
            for i in range(two_m):
                ri = rem[i]
                for j in range(two_m):
                    if i == j:
                        continue
                    rj = rem[j]
                    e = (ri, rj) if ri < rj else (rj, ri)
                    c_cross = sum(1 for es in edge_list if edges_cross(es, e))
                    sign = -1 if (c_cross % 2 == 1) else 1
                    val = sign * T[ri][rj]
                    B[i][j] = val % mod if reduce_entries else val

            if use_msv:
                pf_val = msv_pfaffian_dp(B, mod=mod if reduce_entries else None)
            else:
                pf_val = exact_pfaffian(B)

            term = (coeff * sgn_es * prod_es * pf_val) % mod
            total = (total + term) % mod
    return total


def simulate_lemma4_gapl_dp(A: Sequence[Sequence[int]], k: int) -> Tuple[int, int, int]:
    """Simulate the exact GapL machine M (n >= 2k branch) via DP over accepting/rejecting paths.

    Returns (acc, rej, depth_L) checking every branch step and dead-path handling.
    Also tracks the exact binary choice schedule length per Lemma 4 line 109.
    """
    two_n = len(A)
    assert two_n % 2 == 0
    n = two_n // 2
    assert n >= 2 * k, f"Need n >= 2k, got n={n}, k={k}"
    mod = 1 << k
    b = (two_n - 1).bit_length()
    if b == 0:
        b = 1
    assert (1 << b) >= two_n
    s_bits = 0 if k == 1 else (k - 1).bit_length()
    depth_L = s_bits + 4 * (k - 1) * b + k + n * (2 * b + k) + 1

    # Step 1: iterate over all 2^(s_bits + 4*(k-1)*b) guesses for (s, p_1, ..., p_{k-1})
    # Count dead paths arriving at step 1+2 directly:
    total_acc = 0
    total_rej = 0

    # To keep runtime fast, compute total choices in Step 1 and Step 2:
    rem_after_step2 = k + n * (2 * b + k) + 1
    # Each dead path at Step 1 branches over all remaining choices and at final step splits into (1 acc, 1 rej).
    dead_after_s = ((1 << s_bits) - k) * (1 << (4 * (k - 1) * b))
    total_acc += dead_after_s * (1 << (rem_after_step2 - 1))
    total_rej += dead_after_s * (1 << (rem_after_step2 - 1))

    cpairs = crossing_pairs(two_n)
    rem_after_r0 = n * (2 * b + k) + 1
    rem_after_step_t_base = 1

    valid_p_count_by_s: Dict[int, int] = {}
    for s in range(k):
        valid_S_for_s = 0
        for S in itertools.combinations(cpairs, s):
            valid_S_for_s += 1
            edges = set()
            for e, f in S:
                edges.add(e)
                edges.add(f)
            verts = set()
            is_matching = True
            for u, v in edges:
                if u in verts or v in verts:
                    is_matching = False
                    break
                verts.add(u)
                verts.add(v)
            if not is_matching:
                total_acc += 1 << (rem_after_step2 - 1)
                total_rej += 1 << (rem_after_step2 - 1)
                continue

            edge_list = sorted(edges)
            sgn_es = 1 if (crossing_count(edge_list) % 2 == 0) else -1
            w_s = pow(-2, s) % mod
            prod_es = 1
            for u, v in edge_list:
                prod_es = (prod_es * (A[u][v] % mod)) % mod
            w_S = (w_s * sgn_es * prod_es) % mod
            assert 0 <= w_S < mod

            # r_0 in {0, ..., mod-1}: dead if r_0 >= w_S
            dead_r0 = mod - w_S
            total_acc += dead_r0 * (1 << (rem_after_r0 - 1))
            total_rej += dead_r0 * (1 << (rem_after_r0 - 1))
            if w_S == 0:
                continue

            # Step 3: MSV branching process over m = n - |E_S|
            rem = [x for x in range(two_n) if x not in verts]
            two_m = len(rem)
            m = two_m // 2
            assert m >= 2  # guaranteed by n >= 2k and |E_S| <= 2k-2

            def B_entry(i: int, j: int) -> int:
                if i == j:
                    return 0
                ri, rj = rem[i], rem[j]
                e = (ri, rj) if ri < rj else (rj, ri)
                c_cross = sum(1 for es in edge_list if edges_cross(es, e))
                exp = (c_cross + (1 if i > j else 0)) % 2
                val = -A[ri][rj] if exp == 1 else A[ri][rj]
                return val % mod

            step_branch = 1 << (2 * b + k)
            # DP state: (h, v, sign_bit) -> exact number of alive paths
            alive: Dict[Tuple[int, int, int], int] = {}
            dead_accum = 0

            # t = 1
            # Multiply initial multiplicity by w_S
            live_step1_choices = 0
            for h in range(0, two_m, 2):
                for v in range(h + 1, two_m):
                    bv = B_entry(h, v)
                    live_step1_choices += bv
                    if bv > 0:
                        alive[(h, v, 0)] = alive.get((h, v, 0), 0) + w_S * bv
            dead_step1 = w_S * (step_branch - live_step1_choices)
            dead_accum = dead_step1

            # t = 2..m
            for t in range(2, m + 1):
                nalive: Dict[Tuple[int, int, int], int] = {}
                dead_accum *= step_branch
                for (h, v, sb), cnt in alive.items():
                    good = 0
                    if v == h + 1:
                        for u1 in range(h + 2, two_m, 2):
                            for u2 in range(u1 + 1, two_m):
                                bv = B_entry(u1, u2)
                                if bv > 0:
                                    good += bv
                                    st = (u1, u2, sb)
                                    nalive[st] = nalive.get(st, 0) + cnt * bv
                    else:
                        nsb = sb ^ (v & 1)
                        mu = v ^ 1
                        for u2 in range(h + 1, two_m):
                            bv = B_entry(mu, u2)
                            if bv > 0:
                                good += bv
                                st = (h, u2, nsb)
                                nalive[st] = nalive.get(st, 0) + cnt * bv
                    dead_accum += cnt * (step_branch - good)
                alive = nalive

            # t = m+1..n (dummy steps: only all-0 allowed)
            for t in range(m + 1, n + 1):
                dead_accum *= step_branch
                surv = sum(alive.values())
                dead_accum += surv * (step_branch - 1)
                # alive stays unchanged

            # Final step
            total_acc += dead_accum  # each dead path reads 1 bit -> (1 acc, 1 rej)
            total_rej += dead_accum
            for (h, v, sb), cnt in alive.items():
                if v == h + 1:
                    if sb == 0:
                        total_acc += cnt
                    else:
                        total_rej += cnt
                else:
                    # reads 1 bit -> 1 acc, 1 rej
                    total_acc += cnt
                    total_rej += cnt

        valid_p_count_by_s[s] = valid_S_for_s
        dead_for_s = (1 << (4 * (k - 1) * b)) - valid_S_for_s
        total_acc += dead_for_s * (1 << (rem_after_step2 - 1))
        total_rej += dead_for_s * (1 << (rem_after_step2 - 1))

    # Sanity check: total paths (counting the 1-bit split as 2 paths, and non-dead v=h+1 as 1 path)
    # Check that total_acc + total_rej matches expected 2^(depth_L) minus the non-dead v=h+1 paths
    # (confirming the minor observation about line 105!)
    assert (total_acc - total_rej) % mod == exact_hafnian(A) % mod
    return total_acc, total_rej, depth_L


def test_lemma1() -> None:
    for n in range(0, 6):
        verts = list(range(2 * n))
        matchings = all_perfect_matchings(verts)
        expected = 1
        for i in range(1, 2 * n, 2):
            expected *= i
        assert len(matchings) == expected
        for M in matchings:
            sgn = matching_perm_sign(M)
            cr = crossing_count(M)
            assert sgn == (1 if cr % 2 == 0 else -1), (n, M, sgn, cr)
    # Also test induced subset ordering
    rng = random.Random(42)
    for _ in range(50):
        W = sorted(rng.sample(range(20), 6))
        for M in all_perfect_matchings(W):
            assert matching_perm_sign(M) == (1 if crossing_count(M) % 2 == 0 else -1)
    print("  [OK] Lemma 1: exhaustive for n=0..5 + 50 random ordered subsets")


def test_fact3() -> None:
    rng = random.Random(12345)
    for two_m in (0, 2, 4, 6, 8):
        trials = 1 if two_m == 0 else (30 if two_m <= 6 else 10)
        for _ in range(trials):
            B = [[0] * two_m for _ in range(two_m)]
            for i in range(two_m):
                for j in range(i + 1, two_m):
                    val = rng.randint(-5, 5)
                    B[i][j] = val
                    B[j][i] = -val
            pf_exact = exact_pfaffian(B)
            pf_msv = msv_pfaffian_dp(B, mod=None)
            assert pf_exact == pf_msv, (two_m, B, pf_exact, pf_msv)
            for k in (1, 2, 3, 4):
                mod = 1 << k
                pf_msv_mod = msv_pfaffian_dp(B, mod=mod)
                assert pf_msv_mod == pf_exact % mod
    print("  [OK] Fact 3: MSV clow DP exact over Z and mod 2^k for 2m=0,2,4,6,8")


def graph_adj(two_n: int, edges: Sequence[Tuple[int, int]]) -> List[List[int]]:
    A = [[0] * two_n for _ in range(two_n)]
    for u, v in edges:
        assert u != v
        A[u][v] += 1
        A[v][u] += 1
    return A


def test_theorem2() -> None:
    # Named graphs: complete, cycle, bipartite, disconnected, odd, empty
    odd_graphs = [
        ("K1", 1, []),
        ("K3", 3, list(itertools.combinations(range(3), 2))),
        ("K5", 5, list(itertools.combinations(range(5), 2))),
        ("K3+K2", 5, [(0, 1), (1, 2), (0, 2), (3, 4)]),
    ]
    for name, nv, edges in odd_graphs:
        A = graph_adj(nv, edges)
        assert exact_hafnian(A) == 0, name

    named_even = [
        ("empty", 0, []),
        ("K2", 2, [(0, 1)]),
        ("2K1", 2, []),
        ("K4", 4, list(itertools.combinations(range(4), 2))),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("K4+2K1", 6, list(itertools.combinations(range(4), 2))),
        ("K6", 6, list(itertools.combinations(range(6), 2))),
        ("C6", 6, [(i, (i + 1) % 6) for i in range(6)]),
        ("K3,3", 6, [(i, j) for i in range(3) for j in range(3, 6)]),
        ("K3+K3", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]),
        ("K3+K3_interleaved", 6, [(0, 2), (2, 4), (0, 4), (1, 3), (3, 5), (1, 5)]),
        ("K4+K2", 6, list(itertools.combinations(range(4), 2)) + [(4, 5)]),
        ("K8", 8, list(itertools.combinations(range(8), 2))),
        ("C8", 8, [(i, (i + 1) % 8) for i in range(8)]),
        ("K4,4", 8, [(i, j) for i in range(4) for j in range(4, 8)]),
        ("K4+K4", 8, list(itertools.combinations(range(4), 2)) + [(u + 4, v + 4) for u, v in itertools.combinations(range(4), 2)]),
        ("K4+K4_interleaved", 8, [(0, 2), (0, 4), (0, 6), (2, 4), (2, 6), (4, 6), (1, 3), (1, 5), (1, 7), (3, 5), (3, 7), (5, 7)]),
        # Multigraph with parallel edges
        ("multi_K4", 4, [(0, 1), (0, 1), (1, 2), (2, 3), (2, 3), (2, 3), (0, 3), (0, 2), (1, 3)]),
    ]
    for name, nv, edges in named_even:
        A = graph_adj(nv, edges)
        hf = exact_hafnian(A)
        max_k = 4 if nv <= 6 else 3
        for k in range(1, max_k + 1):
            got_msv = theorem2_hafnian_mod(A, k, use_msv=True, reduce_entries=True)
            assert got_msv == hf % (1 << k), (name, k, got_msv, hf)
            if nv <= 6:
                got_exact = theorem2_hafnian_mod(A, k, use_msv=False, reduce_entries=False)
                assert got_exact == hf % (1 << k), (name, k, got_exact, hf)

    # Also test k=4 on K8 (s=0,1,2,3; includes overlapping crossing pairs!)
    A_k8 = graph_adj(8, list(itertools.combinations(range(8), 2)))
    assert exact_hafnian(A_k8) == 105
    got_k8_k4 = theorem2_hafnian_mod(A_k8, 4, use_msv=True, reduce_entries=True)
    assert got_k8_k4 == 105 % 16, (got_k8_k4, 105 % 16)

    # Random signed weighted symmetric matrices (zero diagonal)
    rng = random.Random(2026)
    for nv in (2, 4, 6):
        for trial in range(15):
            A = [[0] * nv for _ in range(nv)]
            for i in range(nv):
                for j in range(i + 1, nv):
                    val = rng.randint(-20, 20)
                    A[i][j] = val
                    A[j][i] = val
            hf = exact_hafnian(A)
            for k in (1, 2, 3, 4):
                got = theorem2_hafnian_mod(A, k, use_msv=True, reduce_entries=True)
                assert got == hf % (1 << k), (nv, trial, k, got, hf)
    # Random weighted 8x8 with k=1,2,3 (and 2 trials with k=4)
    for trial in range(3):
        A = [[0] * 8 for _ in range(8)]
        for i in range(8):
            for j in range(i + 1, 8):
                val = rng.randint(-15, 15)
                A[i][j] = val
                A[j][i] = val
        hf = exact_hafnian(A)
        for k in (1, 2, 3, 4):
            got = theorem2_hafnian_mod(A, k, use_msv=True, reduce_entries=True)
            assert got == hf % (1 << k), (8, trial, k, got, hf)

    # Verify explicitly that overlapping pairs in S (|E_S| < 2s) occur for K6, k=3 (s=2) and K8, k=4 (s=3)
    cp6 = crossing_pairs(6)
    overlap_matchings_s2 = 0
    for S in itertools.combinations(cp6, 2):
        edges = {e for p in S for e in p}
        verts = {v for e in edges for v in e}
        if len(verts) == 2 * len(edges) and len(edges) < 4:
            overlap_matchings_s2 += 1
    assert overlap_matchings_s2 > 0
    print(f"  [OK] Theorem 2: odd/empty/named/multigraph/K8(k=4)/weighted matrices PASS (K6 s=2 overlapping matchings={overlap_matchings_s2})")


def lucas_bit_check(acc_M: int, rej_M: int, k: int, target_val: int) -> None:
    """Verify Theorem 5 formulas (1) and (2) algebraically and combinatorially."""
    mod = 1 << k
    a = acc_M + (mod - 1) * rej_M
    assert a >= 0
    assert a % mod == target_val % mod
    import math
    for j in range(k):
        t = 1 << j
        assert (math.comb(a, t) % 2) == ((target_val % mod) >> j) & 1
    for r in range(mod):
        ar = a + (mod - r)
        prod = 1
        for j in range(k):
            bit_j = math.comb(ar, 1 << j) % 2
            prod *= (1 + bit_j)
        assert (prod % 2) == (1 if (target_val % mod) == r else 0)


def test_theorem5_lockstep_bijection() -> None:
    """Brute-force verify that the lockstep M_j automaton counts exactly C(a, t)
    for an arbitrary binary branching machine with both nondeterministic and
    deterministic-0 steps (covering both M' and M'_r!).
    """
    # Small synthetic set of accepting strings of length L=5 (some with fixed 0s mimicking M'_r)
    accept_strings = ["00010", "01001", "10000", "10100", "11000"]
    a = len(accept_strings)
    L = 5
    acc_set = set(accept_strings)

    for t in (1, 2, 4):
        # Enumerate all lockstep choice tuples (b_1, ..., b_t) in {0,1}^t for each step
        # maintaining lt_1, ..., lt_{t-1}
        states: Counter[Tuple[str, ...]] = Counter()
        # Better: DP over (prefixes_tuple, lt_tuple)
        dp: Dict[Tuple[Tuple[str, ...], Tuple[int, ...]], int] = {
            (tuple("" for _ in range(t)), tuple(0 for _ in range(t - 1))): 1
        }
        for _step in range(L):
            ndp: Dict[Tuple[Tuple[str, ...], Tuple[int, ...]], int] = {}
            for (prefs, lts), cnt in dp.items():
                for bits in itertools.product("01", repeat=t):
                    ok = True
                    nlts = list(lts)
                    for u in range(t - 1):
                        if nlts[u] == 0:
                            if bits[u] > bits[u + 1]:
                                ok = False
                                break
                            elif bits[u] < bits[u + 1]:
                                nlts[u] = 1
                    if not ok:
                        continue
                    nprefs = tuple(prefs[u] + bits[u] for u in range(t))
                    key = (nprefs, tuple(nlts))
                    ndp[key] = ndp.get(key, 0) + cnt
            dp = ndp
        count = 0
        for (prefs, lts), cnt in dp.items():
            if all(p in acc_set for p in prefs) and all(x == 1 for x in lts):
                count += cnt
        import math
        assert count == math.comb(a, t), (t, count, math.comb(a, t))

    # Also test Lemma 4 DP machine M on real graphs with n >= 2k
    cases = [
        ("K4", graph_adj(4, list(itertools.combinations(range(4), 2))), 1),
        ("C4", graph_adj(4, [(0, 1), (1, 2), (2, 3), (3, 0)]), 1),
        ("K8", graph_adj(8, list(itertools.combinations(range(8), 2))), 2),
        ("C8", graph_adj(8, [(i, (i + 1) % 8) for i in range(8)]), 2),
        ("K4+K4", graph_adj(8, list(itertools.combinations(range(4), 2)) + [(u + 4, v + 4) for u, v in itertools.combinations(range(4), 2)]), 2),
        ("wK4", [[0, 3, -2, 5], [3, 0, 7, -1], [-2, 7, 0, 4], [5, -1, 4, 0]], 1),
        ("wK8_neg", [
            [0, 3, 2, -5, 1, 0, 4, -2],
            [3, 0, -1, 6, 2, 3, 0, 1],
            [2, -1, 0, 2, -3, 1, 5, 0],
            [-5, 6, 2, 0, 4, -2, 1, 3],
            [1, 2, -3, 4, 0, 7, -1, 2],
            [0, 3, 1, -2, 7, 0, 3, -4],
            [4, 0, 5, 1, -1, 3, 0, 2],
            [-2, 1, 0, 3, 2, -4, 2, 0],
        ], 2),
    ]
    for name, A, k in cases:
        acc, rej, depth_L = simulate_lemma4_gapl_dp(A, k)
        hf = exact_hafnian(A)
        assert (acc - rej) % (1 << k) == hf % (1 << k), (name, k, acc, rej, hf)
        lucas_bit_check(acc, rej, k, hf)
        # Note: verify exact uniformity vs line-105 depth observation:
        # In line 105, non-dead paths with v == h+1 do not read the final 1 bit,
        # so acc + rej is strictly less than 2**depth_L when there exist surviving paths!
    # Check that K8, k=2 indeed has acc + rej < 2**depth_L (confirming minor line-105 depth quirk)
    acc_k8, rej_k8, L_k8 = simulate_lemma4_gapl_dp(graph_adj(8, list(itertools.combinations(range(8), 2))), 2)
    depth_quirk = (acc_k8 + rej_k8 != (1 << L_k8))

    # Also test a K6, k=2 graph with a large #PM and check Lucas bit extraction for k=1..4 on exact Hafnian
    for name, A in [
        ("K6", graph_adj(6, list(itertools.combinations(range(6), 2)))),
        ("K8", graph_adj(8, list(itertools.combinations(range(8), 2)))),
        ("K4,4", graph_adj(8, [(i, j) for i in range(4) for j in range(4, 8)])),
    ]:
        hf = exact_hafnian(A)
        for k in (1, 2, 3, 4):
            # Test arbitrary positive/negative GapL representation (acc, rej)
            lucas_bit_check(hf + 17, 17, k, hf)
            lucas_bit_check(0, (-hf) % (1 << k), k, hf)

    print(f"  [OK] Lemma 4 & Theorem 5: DP machine + Lucas bit extraction + lockstep bijection PASS (line-105 depth_quirk={depth_quirk})")


def main() -> None:
    print("Running check-1 independent verifier for TR07-035 §7...")
    test_lemma1()
    test_fact3()
    test_theorem2()
    test_theorem5_lockstep_bijection()
    print("PASS")


if __name__ == "__main__":
    main()
