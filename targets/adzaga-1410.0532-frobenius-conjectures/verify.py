"""Exact zero-float verification of PROOF.md for arXiv:1410.0532v3 (C1, C2, C3)."""

from __future__ import annotations

import heapq
import math


def frobenius_apery(gens: list[int]) -> int:
    """Exact Frobenius number via Dijkstra shortest paths (Apery set mod min gen)."""
    gens = sorted(gens)
    assert gens[0] >= 1
    assert math.gcd(*gens) == 1
    m = gens[0]
    if m == 1:
        return -1
    dist: list[int | None] = [None] * m
    dist[0] = 0
    pq: list[tuple[int, int]] = [(0, 0)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for g in gens[1:]:
            nd = d + g
            v = nd % m
            cur = dist[v]
            if cur is None or nd < cur:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    assert all(x is not None for x in dist)
    return max(x for x in dist if x is not None) - m


def coin_c_formula(s: int) -> int:
    q, r = divmod(s, 13)
    return q + r // 4 + r % 4


def verify_lemma_1_1() -> int:
    max_s = 400
    dp = [10**9] * (max_s + 1)
    dp[0] = 0
    for s in range(1, max_s + 1):
        dp[s] = min(dp[s - c] + 1 for c in (1, 4, 13) if s >= c)
    for s in range(max_s + 1):
        val = coin_c_formula(s)
        assert dp[s] == val, (s, dp[s], val)
        q = s // 13
        assert q <= val <= q + 5
        assert s - 12 <= 13 * val <= s + 65
        if s >= 1:
            assert dp[s - 1] <= dp[s] + 2
        if s + 13 <= max_s:
            assert coin_c_formula(s + 13) == val + 1
    # Verify exact base-residue tables for (C1) and (C2)
    for k in range(13):
        r1 = k - 3 * ((2 * k) // 13) - 3 * ((2 * k + 6) // 13) + 3 * ((2 * k + 19) // 26)
        assert coin_c_formula(4 * k) == r1, (k, r1)
        r2 = k + 2 - 3 * ((2 * k + 1) // 13) - 3 * ((2 * k + 7) // 13) + 3 * ((k + 3) // 13)
        assert coin_c_formula(4 * k + 2) == r2, (k, r2)
    return max_s + 1


def verify_c1_c2_identities_and_apery() -> tuple[int, int]:
    # Check polynomial identities and small odd m explicitly
    c1_count = 0
    c2_count = 0
    for k in range(0, 120):
        x = 4 * k + 1
        y = 3 * x + 2
        z = 3 * y + 2
        w = 3 * z + 2
        assert (y, z, w) == (3 * x + 2, 9 * x + 8, 27 * x + 26)
        assert 48 * k * k + 16 * k - 1 == (4 * k + 1) * (12 * k + 1) - 2
        f1 = (
            48 * k * k
            + 16 * k
            - 1
            - 3 * (4 * k + 1) * (k + (2 * k) // 13 + (2 * k + 6) // 13 - (2 * k + 19) // 26)
        )
        if k == 0:
            assert frobenius_apery([x, y, z, w]) == -1 == f1
        else:
            unified = x * (2 * x - 1 + coin_c_formula(x - 1)) - 2
            assert unified == f1, (k, unified, f1)
            assert frobenius_apery([x, y, z, w]) == f1, (k, f1)
        c1_count += 1

    for k in range(0, 120):
        x = 4 * k + 3
        y = 3 * x + 2
        z = 3 * y + 2
        w = 3 * z + 2
        assert (y, z, w) == (3 * x + 2, 9 * x + 8, 27 * x + 26)
        assert 48 * k * k + 64 * k + 19 == (4 * k + 3) * (12 * k + 7) - 2
        f2 = (
            48 * k * k
            + 64 * k
            + 19
            - 3 * (4 * k + 3) * (k + (2 * k + 1) // 13 + (2 * k + 7) // 13 - (k + 3) // 13)
        )
        unified = x * (2 * x - 1 + coin_c_formula(x - 1)) - 2
        assert unified == f2, (k, unified, f2)
        assert frobenius_apery([x, y, z, w]) == f2, (k, f2)
        c2_count += 1
    # Check boundary inequality for m = 7 in Step 2 of Theorem 1.2
    assert 27 * 7 - 155 > 0
    assert 27 * 5 - 155 <= 0  # explains why m=3,5 are checked explicitly
    return c1_count, c2_count


C3_WITNESSES_0_23: dict[int, tuple[int, int, int, int, int]] = {
    0: (0, 0, 0, 0, 0),
    1: (0, 0, 1, 0, 0),
    2: (0, 0, 2, 0, 0),
    3: (1, 0, 0, 0, 0),
    4: (1, 0, 1, 0, 0),
    5: (1, 0, 2, 0, 0),
    6: (0, 1, 0, 0, 0),
    7: (0, 0, 0, 1, 0),
    8: (0, 0, 1, 1, 0),
    9: (1, 1, 0, 0, 0),
    10: (1, 0, 0, 1, 0),
    11: (1, 0, 1, 1, 0),
    12: (0, 2, 0, 0, 0),
    13: (0, 0, 0, 0, 1),
    14: (0, 0, 1, 0, 1),
    15: (1, 2, 0, 0, 0),
    16: (1, 0, 0, 0, 1),
    17: (1, 0, 1, 0, 1),
    18: (0, 3, 0, 0, 0),
    19: (0, 1, 0, 0, 1),
    20: (0, 0, 0, 1, 1),
    21: (1, 3, 0, 0, 0),
    22: (1, 1, 0, 0, 1),
    23: (1, 0, 0, 1, 1),
}

C3_BASE_24_36: dict[int, tuple[int, int, int, int, int]] = {
    24: (0, 4, 0, 0, 0),
    25: (0, 2, 0, 0, 1),
    26: (0, 0, 0, 0, 2),
    27: (1, 4, 0, 0, 0),
    28: (1, 2, 0, 0, 1),
    29: (1, 0, 0, 0, 2),
    30: (0, 5, 0, 0, 0),
    31: (0, 3, 0, 0, 1),
    32: (0, 1, 0, 0, 2),
    33: (1, 5, 0, 0, 0),
    34: (1, 3, 0, 0, 1),
    35: (1, 1, 0, 0, 2),
    36: (0, 6, 0, 0, 0),
}


def verify_lemma_2_1() -> int:
    # (1) Lower bound coefficient inequalities
    for r, cost in [(3, 1), (6, 1), (1, 2), (7, 2), (13, 2)]:
        assert 13 * cost >= 2 * r
    # (3) Explicit witnesses R=0..23 with cost <= 5
    for r in range(24):
        c1, c2, c3, c4, c5 = C3_WITNESSES_0_23[r]
        assert min(c1, c2, c3, c4, c5) >= 0
        assert 3 * c1 + 6 * c2 + c3 + 7 * c4 + 13 * c5 == r
        assert c1 + c2 + 2 * c3 + 2 * c4 + 2 * c5 <= 5
    # (2) Explicit witnesses R=24..36 with cost == ceil(2R/13)
    for r in range(24, 37):
        c1, c2, c3, c4, c5 = C3_BASE_24_36[r]
        assert min(c1, c2, c3, c4, c5) >= 0
        assert 3 * c1 + 6 * c2 + c3 + 7 * c4 + 13 * c5 == r
        assert c1 + c2 + 2 * c3 + 2 * c4 + 2 * c5 == (2 * r + 12) // 13
    # Cross-check DP up to 400
    max_r = 400
    dp = [10**9] * (max_r + 1)
    dp[0] = 0
    for r in range(1, max_r + 1):
        for step, cost in [(3, 1), (6, 1), (1, 2), (7, 2), (13, 2)]:
            if r >= step and dp[r - step] + cost < dp[r]:
                dp[r] = dp[r - step] + cost
        assert 13 * dp[r] >= 2 * r
        if r <= 23:
            assert dp[r] <= 5
        else:
            assert dp[r] == (2 * r + 12) // 13
    return max_r + 1


def verify_c3_apery() -> tuple[int, int]:
    # Verify negative control: k=1..4 fail the formula (explains k>=5)
    neg_fails = 0
    for k in range(1, 5):
        gens = [6 * k + 1, 6 * k + 4, 6 * k + 7, 12 * k + 3, 12 * k + 9, 12 * k + 15]
        actual = frobenius_apery(gens)
        pred = (6 * k + 1) * (k - k // 13) - 1
        assert actual != pred
        neg_fails += 1
    assert neg_fails == 4
    # Verify k=5..150 exactly
    c3_count = 0
    for k in range(5, 151):
        gens = [6 * k + 1, 6 * k + 4, 6 * k + 7, 12 * k + 3, 12 * k + 9, 12 * k + 15]
        m = 6 * k + 1
        assert gens == [m, m + 3, m + 6, 2 * m + 1, 2 * m + 7, 2 * m + 13]
        actual = frobenius_apery(gens)
        mk = k - k // 13
        assert mk == (12 * k + 12) // 13 == (2 * (m - 1) + 12) // 13
        assert mk >= 5
        pred = m * mk - 1
        assert actual == pred, (k, actual, pred)
        c3_count += 1
    return c3_count, neg_fails


def main() -> None:
    l1 = verify_lemma_1_1()
    c1, c2 = verify_c1_c2_identities_and_apery()
    l2 = verify_lemma_2_1()
    c3, neg = verify_c3_apery()
    print(
        f"ALL_CHECKS_PASSED (lemma1_1={l1}, c1={c1}, c2={c2}, lemma2_1={l2}, c3={c3}, neg_controls={neg})"
    )


if __name__ == "__main__":
    main()
