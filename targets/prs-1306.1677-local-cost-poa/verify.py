#!/usr/bin/env python3
"""Exact zero-float stdlib verifier for tight Price of Anarchy bounds of the
Local Cost Network Creation Game (arXiv:1306.1677v1, §4 L429).

1. Exhaustively verifies Lemma 1:
   - All simple graphs on n=4,5 (plus all 1024+ sample? No: ALL 2^10=1024 on n=5, ALL 2^15=32768 on n=6!)
     satisfying the NE condition are threshold/split graphs, and have a universal vertex if min deg >= 1.
   - All threshold graphs on n=2..12 satisfy SW = sum d^2 = sum gamma(u).
2. Exhaustively verifies Lemma 2 on all threshold graphs for n=2..12:
   - e >= 3 => 27 * (sum d^2)^2 >= 64 * e^3
   - e in {1, 2} => (sum d^2)^2 >= e^3
3. Exhaustively checks exact PoA_conn(n, m) and PoA_gen(n, m) on n=2..12 against our proved upper bounds:
   - Connected: (PoA - 2)^3 <= (n - 1) / 2   (i.e. PoA <= 2 + 2^{-1/3} (n-1)^{1/3})
   - General: 16 * PoA^2 <= 27 * (n - 1)     (i.e. PoA <= (3*sqrt(3)/4) * sqrt(n-1))
4. Explicitly constructs and verifies:
   - Connected lower-bound family (G_{n,s}, G^*_{n,s}) for s=2..15 (strict NE for n>=3s+3, connectedness,
     exact m, exact SW, lower-bound ratio approaching 7^{-2/3} n^{1/3}).
   - General lower-bound family (G_c, G^*_c) for c=3..30 (strict NE, isolated vertices, ratio -> (2*sqrt(2))^{-1} n^{1/2}).
"""

from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction
from typing import List, Tuple


def is_local_ne(n: int, adj: List[int]) -> bool:
    deg = [x.bit_count() for x in adj]
    for u in range(n):
        nu = adj[u]
        min_in = n + 1
        max_out = -1
        for x in range(n):
            if x == u:
                continue
            if (nu >> x) & 1:
                if deg[x] < min_in:
                    min_in = deg[x]
            else:
                if deg[x] > max_out:
                    max_out = deg[x]
        if min_in <= max_out:
            return False
    return True


def is_threshold(n: int, adj: List[int]) -> bool:
    # Iteratively peel isolated or universal vertices (exact Lemma 1(2) algorithm)
    rem = (1 << n) - 1
    while rem:
        sz = rem.bit_count()
        if sz <= 1:
            return True
        peeled = False
        for u in range(n):
            if not ((rem >> u) & 1):
                continue
            d = (adj[u] & rem).bit_count()
            if d == 0 or d == sz - 1:
                rem ^= (1 << u)
                peeled = True
                break
        if not peeled:
            return False
    return True


def threshold_graph(n: int, mask: int) -> List[int]:
    adj = [0] * n
    for i in range(1, n):
        if (mask >> (i - 1)) & 1:
            for j in range(i):
                adj[i] |= (1 << j)
                adj[j] |= (1 << i)
    return adj


def social_welfare(n: int, adj: List[int]) -> Tuple[int, int]:
    deg = [x.bit_count() for x in adj]
    m = sum(deg) // 2
    sw = sum(d * d for d in deg)
    # Also verify sum_u gamma(u) == sum_v deg(v)^2!
    sw_gamma = 0
    for u in range(n):
        nu = adj[u]
        for v in range(n):
            if (nu >> v) & 1:
                sw_gamma += deg[v]
    assert sw == sw_gamma
    return m, sw


def check_all_graphs(n: int) -> None:
    pairs = list(itertools.combinations(range(n), 2))
    ne_cnt = 0
    for mask in range(1 << len(pairs)):
        adj = [0] * n
        for idx, (u, v) in enumerate(pairs):
            if (mask >> idx) & 1:
                adj[u] |= (1 << v)
                adj[v] |= (1 << u)
        if is_local_ne(n, adj):
            ne_cnt += 1
            assert is_threshold(n, adj), f"Non-threshold NE found on n={n}: {adj}"
            deg = [x.bit_count() for x in adj]
            if min(deg) >= 1:
                assert max(deg) == n - 1, f"Connected NE without universal vertex on n={n}"
    print(f"ALL-GRAPHS n={n}: {1 << len(pairs)} graphs checked, {ne_cnt} NEs (100% threshold & universal-if-connected)")


def main() -> int:
    # 1. Exhaustive check on ALL labeled simple graphs for n = 4, 5, 6 (32,768 graphs on n=6!)
    for n in (4, 5, 6):
        check_all_graphs(n)

    # 2. Exhaustive check of Lemma 2 and exact PoA upper bounds over ALL threshold graphs for n = 2..12
    #    (Note: by Ahlswede-Katona / Lemma 1(2) applied to local maxima of exact potential Phi,
    #     every global maximizer of SW(G) is a local cost swap equilibrium, hence a threshold graph!)
    for n in range(2, 13):
        opt_by_m = {}
        min_conn_by_m = {}
        min_gen_by_m = {}
        for mask in range(1 << (n - 1)):
            adj = threshold_graph(n, mask)
            m, sw = social_welfare(n, adj)
            if m == 0:
                continue
            # Lemma 2 check on every threshold graph
            if m >= 3:
                assert 27 * sw * sw >= 64 * m * m * m, f"Lemma 2 failed n={n}, m={m}, sw={sw}"
            else:
                assert sw * sw >= m * m * m, f"Lemma 2 (small) failed n={n}, m={m}, sw={sw}"
            if sw > opt_by_m.get(m, -1):
                opt_by_m[m] = sw
            if is_local_ne(n, adj):
                if sw < min_gen_by_m.get(m, 10**18):
                    min_gen_by_m[m] = sw
                deg = [x.bit_count() for x in adj]
                if min(deg) >= 1 and sw < min_conn_by_m.get(m, 10**18):
                    min_conn_by_m[m] = sw

        for m, opt in opt_by_m.items():
            # General upper bound: 16 * (opt/ne)^2 <= 27 * (n - 1)
            ne_g = min_gen_by_m[m]
            assert 16 * opt * opt <= 27 * (n - 1) * ne_g * ne_g, (
                f"Gen UB failed n={n}, m={m}, opt={opt}, ne={ne_g}"
            )
            if m >= n - 1:
                ne_c = min_conn_by_m[m]
                # Connected upper bound: opt/ne_c <= 2 + 2^{-1/3} (n-1)^{1/3}
                diff = opt - 2 * ne_c
                if diff > 0:
                    assert 2 * diff * diff * diff <= (n - 1) * ne_c * ne_c * ne_c, (
                        f"Conn UB failed n={n}, m={m}, opt={opt}, ne={ne_c}"
                    )
    print("THRESHOLD EXHAUSTIVE n=2..12: Lemma 2 + Conn UB + Gen UB all exact OK")

    # 3. Verify connected lower-bound family (G_{n,s}, G^*_{n,s}) for s = 2..15
    #    Check exact edge count, connectedness, strict NE, exact SW formula, and PoA^3 / n -> 1/49 = (7^{-2/3})^3!
    last_ratio_cubed_over_n = Fraction(0)
    for s in range(2, 121):
        n = max(3 * s + 3, math.isqrt(7 * s * s * s) + 1)
        m_prime = 3 * s * s - s
        m = (n - 1) + m_prime
        # Verify degrees & NE condition directly (without building O(n^2) graph for large n)
        # Partition: u0 (1), A (s), B (s), C (s), L (n-1-3s >= 2)
        d_u0, d_A, d_B, d_C, d_L = n - 1, 3 * s, 2 * s, s + 1, 1
        assert d_A + d_B + d_C + d_L > 0
        # Edge count via degree sum
        deg_sum = d_u0 + s * d_A + s * d_B + s * d_C + (n - 1 - 3 * s) * d_L
        assert deg_sum == 2 * m
        # Check strict NE swap gains: deg(w) + 1 - deg(v) < 0 (or <= 0 at s=2, B)
        assert d_L + 1 - d_C < 0        # A: nbr min = C, non-nbr max = L
        assert d_C + 1 - d_B <= 0       # B: nbr min = B, non-nbr max = C
        assert d_B + 1 - d_A < 0        # C: nbr min = A, non-nbr max = B
        assert d_A + 1 - d_u0 < 0       # L: nbr = u0, non-nbr max = A
        # Exact SW(G_{n,s}) formula
        sw_ne = d_u0 * d_u0 + s * d_A * d_A + s * d_B * d_B + s * d_C * d_C + (n - 1 - 3 * s) * d_L * d_L
        sw_formula = (n - 1) ** 2 + 14 * s**3 + 2 * s**2 - 2 * s + n - 1
        assert sw_ne == sw_formula

        # Also directly build the graph as adjacency bitmasks when n <= 120 to double-check is_local_ne!
        if n <= 120:
            adj = [0] * n
            for v in range(1, n):
                adj[0] |= (1 << v)
                adj[v] |= (1 << 0)
            # A = 1..s, B = s+1..2s, C = 2s+1..3s, L = 3s+1..n-1
            for u in range(1, 2 * s + 1):
                for v in range(u + 1, 2 * s + 1):
                    adj[u] |= (1 << v)
                    adj[v] |= (1 << u)
            for u in range(1, s + 1):
                for v in range(2 * s + 1, 3 * s + 1):
                    adj[u] |= (1 << v)
                    adj[v] |= (1 << u)
            assert is_local_ne(n, adj)
            m_chk, sw_chk = social_welfare(n, adj)
            assert m_chk == m and sw_chk == sw_ne

        # Build competing connected G^*_{n,s} degree sequence and verify exact edge count
        k = 1
        while (k + 1) * (n - 1) - (k + 1) * k // 2 <= m:
            k += 1
        r = m - (k * (n - 1) - k * (k - 1) // 2)
        assert 0 <= r <= n - k - 1
        # Degrees of G^*: k of deg (n-1); if r>0: 1 of deg k+r, r of deg k+1, (n-k-1-r) of deg k
        if r == 0:
            sw_opt = k * (n - 1) ** 2 + (n - k) * k * k
            ds_opt = k * (n - 1) + (n - k) * k
        else:
            sw_opt = k * (n - 1) ** 2 + (k + r) ** 2 + r * (k + 1) ** 2 + (n - k - 1 - r) * k * k
            ds_opt = k * (n - 1) + (k + r) + r * (k + 1) + (n - k - 1 - r) * k
        assert ds_opt == 2 * m
        assert sw_opt >= k * (n - 1) ** 2
        # Check upper bound on this exact pair!
        diff = sw_opt - 2 * sw_ne
        if diff > 0:
            assert 2 * diff**3 <= (n - 1) * sw_ne**3
        poa = Fraction(sw_opt, sw_ne)
        last_ratio_cubed_over_n = (poa**3) / n

    # At s=120, (poa^3)/n should be very close to 1/49 = 0.020408...
    assert last_ratio_cubed_over_n > Fraction(1, 55), f"Unexpectedly small ratio: {last_ratio_cubed_over_n}"
    assert last_ratio_cubed_over_n < Fraction(1, 2), f"Ratio exceeded UB: {last_ratio_cubed_over_n}"
    print(
        f"CONNECTED LB family s=2..120 verified; at s=120: PoA^3/n = "
        f"{last_ratio_cubed_over_n.numerator}/{last_ratio_cubed_over_n.denominator} "
        f"(exact target 1/49)"
    )

    # 4. Verify general lower-bound family (K_c + (n-c) K_1 vs K_{1, m}) for c = 3..30
    last_gen_sq_over_n = Fraction(0)
    for c in range(3, 31):
        m = c * (c - 1) // 2
        n = m + 1
        sw_ne = c * (c - 1) ** 2
        sw_opt = m * m + m
        # Check NE condition directly: K_c has all deg c-1, isolated have deg 0; swap gain = 0+1-(c-1) = 2-c < 0
        assert 2 - c < 0
        # Check exact general upper bound: 16 * (sw_opt/sw_ne)^2 <= 27 * (n - 1)
        assert 16 * sw_opt * sw_opt <= 27 * (n - 1) * sw_ne * sw_ne
        last_gen_sq_over_n = Fraction(sw_opt * sw_opt, sw_ne * sw_ne * n)
    assert last_gen_sq_over_n > Fraction(1, 10)
    print(
        f"GENERAL LB family c=3..30 verified; at c=30: PoA^2/n = "
        f"{last_gen_sq_over_n.numerator}/{last_gen_sq_over_n.denominator} "
        f"(exact target 1/8)"
    )

    print("PASS (all exact graph-theoretic, Lemma 1-2, and PoA upper/lower bound checks passed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
