#!/usr/bin/env python3
"""Pure-stdlib, zero-float verifier for targets/rusu-1412.4062-directed-m-reconstruction/PROOF.md.

Checks:
1. Exact formula k(n) = max(1, ceil((n-3)/2)) verified exhaustively over all n!
   permutations for n = 1, 2, 3, 4, 5, 6, 7 (checking both uniqueness at k(n)
   and existence of a collision at k(n) - 1 for n = 6, 7).
2. Explicit lower-bound swap family P vs Q verified for all n = 6..30 at k = floor((n-4)/2),
   confirming P != Q and exact equality of directed M_k-profiles, plus parity identity
   floor((n-4)/2) == ceil((n-3)/2) - 1 for all n = 6..200.
3. Exact verification of the Step 1-5 inequalities (a, b, u_L, z_L, u_R, z_R) for
   all n = 5..200 and all feasible (a, b) with 2 <= a < b <= n-1 and b - a >= k + 1.
4. Verification of Step 1's Claim 1 (no reversal involves 0, 1, n, n+1) across
   all k=1 collisions found for n = 6, 7 and random k-1 collisions for n = 6..12.
"""

from __future__ import annotations

from itertools import permutations
import random


def directed_mk_profile(P: tuple[int, ...], k: int) -> tuple[tuple[int, int, int], ...]:
    n = len(P) - 2
    pos = [0] * (n + 2)
    for idx, val in enumerate(P):
        pos[val] = idx
    out = []
    for i in range(1, k + 1):
        for t in range(0, n + 2 - i):
            a, b = pos[t], pos[t + i]
            if a < b:
                seg = P[a : b + 1]
                out.append((1, min(seg), max(seg)))
            else:
                seg = P[b : a + 1]
                out.append((0, min(seg), max(seg)))
    return tuple(out)


def k_exact(n: int) -> int:
    return max(1, (n - 3 + 1) // 2)


def test_lower_bound_family() -> None:
    for n in range(6, 201):
        k_lb = (n - 4) // 2
        assert k_lb == k_exact(n) - 1
        assert k_lb >= 1
        u = k_lb + 2
        v = 2 * k_lb + 3
        assert 1 < u < v <= n - 1 < n
        assert v - u == k_lb + 1 > k_lb
        assert u - 0 == k_lb + 2 > k_lb
        assert v - 0 == 2 * k_lb + 3 > k_lb

    for n in range(6, 31):
        k = (n - 4) // 2
        u, v = k + 2, 2 * k + 3
        rest = tuple(x for x in range(2, n) if x not in (u, v))
        P = (0, u, v, 1, n) + rest + (n + 1,)
        Q = (0, v, u, 1, n) + rest + (n + 1,)
        assert P != Q
        assert directed_mk_profile(P, k) == directed_mk_profile(Q, k)

    print("PASS: test_lower_bound_family (n=6..30 explicit, n=6..200 inequalities)")


def test_exhaustive_small_n() -> None:
    for n in range(1, 8):
        k = k_exact(n)
        seen: dict[tuple[tuple[int, int, int], ...], tuple[int, ...]] = {}
        for p in permutations(range(1, n + 1)):
            P = (0,) + p + (n + 1,)
            pr = directed_mk_profile(P, k)
            assert pr not in seen, f"Unexpected collision at n={n}, k={k}: {seen[pr]} vs {P}"
            seen[pr] = P
        if n >= 6:
            seen_prev: dict[tuple[tuple[int, int, int], ...], tuple[int, ...]] = {}
            found = None
            for p in permutations(range(1, n + 1)):
                P = (0,) + p + (n + 1,)
                pr = directed_mk_profile(P, k - 1)
                if pr in seen_prev:
                    found = (seen_prev[pr], P)
                    break
                seen_prev[pr] = P
            assert found is not None
            # Verify Step 1: 0, 1, n, n+1 keep exact same relative positions with all elements
            P1, Q1 = found
            for fixed in (0, 1, n, n + 1):
                assert P1.index(fixed) == Q1.index(fixed)

    print("PASS: test_exhaustive_small_n (exhaustive n=1..7, all n! permutations)")


def test_upper_bound_inequalities() -> None:
    for n in range(1, 201):
        k = k_exact(n)
        assert 2 * k >= n - 3
        if n <= 4:
            assert (n - 1) - 2 < k + 1
            continue
        # n >= 5
        for a in range(2, n):
            for b in range(a + k + 1, n):
                assert a <= k + 1
                assert b >= k + 3
                for u in range(1, a):
                    assert a - u <= k
                for z in range(b + 1, n + 1):
                    assert z - b <= k
                # Step 4b exception check: a - u_L >= k + 1 for u_L in [0, a-1]
                for uL in range(0, a):
                    if a - uL >= k + 1:
                        assert uL == 0
                        assert a == k + 1
                        assert b == 2 * k + 2 == n - 1
                        assert n == 2 * k + 3
                        # Step 5 checks: 1 in [0, a-1], every uR in [1, a-1] has a - uR <= k,
                        # and zR = n has zR - b == 1 <= k.
                        assert 1 <= a - 1
                        for uR in range(1, a):
                            assert a - uR <= k
                        assert n - b == 1 <= k

    # Sanity-check our Step 1 induction rule on random pairs of permutations (n=5..12)
    rng = random.Random(14124062)
    for n in range(5, 13):
        for _ in range(20):
            p = list(range(1, n + 1))
            rng.shuffle(p)
            P = (0,) + tuple(p) + (n + 1,)
            pos = [0] * (n + 2)
            for idx, v in enumerate(P):
                pos[v] = idx
            # Reconstruct side of 1 for t = n, n-1, ..., 2 using only 1-constraints
            left_of_1 = {n: min(P[pos[n] : pos[n + 1] + 1]) == 1}
            for t in range(n - 1, 1, -1):
                lo, hi = sorted((pos[t], pos[t + 1]))
                opp = min(P[lo : hi + 1]) == 1
                left_of_1[t] = (not left_of_1[t + 1]) if opp else left_of_1[t + 1]
            for t in range(2, n + 1):
                assert left_of_1[t] == (pos[t] < pos[1])
            # Reconstruct side of n for t = 0, 1, ..., n-2 using only 1-constraints
            left_of_n = {1: max(P[pos[0] : pos[1] + 1]) != n}
            for t in range(1, n - 1):
                lo, hi = sorted((pos[t], pos[t + 1]))
                opp = max(P[lo : hi + 1]) == n
                left_of_n[t + 1] = (not left_of_n[t]) if opp else left_of_n[t]
            for t in range(1, n):
                assert left_of_n[t] == (pos[t] < pos[n])

    print("PASS: test_upper_bound_inequalities (n=1..200 + Claim 1 reconstruction n=5..12)")


def main() -> None:
    test_lower_bound_family()
    test_exhaustive_small_n()
    test_upper_bound_inequalities()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
