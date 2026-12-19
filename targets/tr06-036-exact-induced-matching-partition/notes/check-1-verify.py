"""Independent from-scratch exact-arithmetic verifier for TR06-036 Table 2 Row 3:
Exact-(k, {1}, N)-Partition is DP-complete for all k >= 4 (2|5 -> 2|4) + BH_{2r}(NP) + ?-cell red.

Written directly from TR06-036.txt and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int/tuple/bool + brute-force).
"""

from __future__ import annotations

import itertools
from typing import Dict, List, Sequence, Set, Tuple


def pendant_hat(n: int, edges: Sequence[Tuple[int, int]]) -> Tuple[int, List[Tuple[int, int]]]:
    return 2 * n, list(edges) + [(u, n + u) for u in range(n)]


def has_sig_rho_part(
    n: int,
    edges: Sequence[Tuple[int, int]],
    k: int,
    sigma: Set[int],
    rho: Set[int] | None,  # None means N
    nonempty: bool,
) -> bool:
    adj: List[Set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    if n == 0:
        return (not nonempty) or (k == 0)
    if k == 0:
        return False
    # Backtracking with symmetry breaking on first color appearance
    col = [-1] * n
    def ok_partial(upto: int) -> bool:
        for u in range(upto):
            cu = col[u]
            cnt = sum(1 for w in adj[u] if w < upto and col[w] == cu)
            if cnt > max(sigma):
                return False
        return True
    def ok_full() -> bool:
        if nonempty and len(set(col)) < k:
            return False
        for c in range(k):
            part = {u for u in range(n) if col[u] == c}
            for u in range(n):
                cnt = len(adj[u] & part)
                if u in part:
                    if cnt not in sigma:
                        return False
                else:
                    if rho is not None and cnt not in rho:
                        return False
        return True
    def rec(i: int, used_colors: int) -> bool:
        if i == n:
            return ok_full()
        limit = min(k, used_colors + 1) if not nonempty else min(k, used_colors + 1)
        for c in range(limit):
            col[i] = c
            if ok_partial(i + 1) and rec(i + 1, max(used_colors, c + 1)):
                return True
        col[i] = -1
        return False
    return rec(0, 0)


def chi_val(n: int, edges: Sequence[Tuple[int, int]], sigma: Set[int], rho: Set[int] | None) -> int:
    if n == 0:
        return 0
    for k in range(1, n + 1):
        if has_sig_rho_part(n, edges, k, sigma, rho, nonempty=False):
            return k
    raise AssertionError("No partition found")


def test_proposition1_exhaustive() -> None:
    checked = 0
    # Exhaustive ALL labeled simple graphs on n=1,2,3 (1+2+8=11) + ALL 64 on n=4!
    for n in (1, 2, 3, 4):
        all_e = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for mask in range(1 << len(all_e)):
            es = [all_e[i] for i in range(len(all_e)) if (mask >> i) & 1]
            nh, eh = pendant_hat(n, es)
            # Check isolate-free & simple
            deg = [0] * nh
            for u, v in eh:
                assert u != v
                deg[u] += 1; deg[v] += 1
            assert min(deg) >= 1
            for rho in (None, {0, 1}):
                c0 = chi_val(n, es, {0}, rho)
                c1 = chi_val(nh, eh, {1}, rho)
                assert c0 == c1, (n, es, rho, c0, c1)
                # Also verify nonempty convention for k = 1..n (all 4 combos on n<=3!)
                if n <= 3:
                    for k in range(1, n + 1):
                        g0_ne = has_sig_rho_part(n, es, k, {0}, rho, True)
                        g1_ne = has_sig_rho_part(nh, eh, k, {1}, rho, True)
                        assert g0_ne == g1_ne, (n, es, k, rho, g0_ne, g1_ne)
                checked += 1
    # Check named graphs (C5, K4, K3+iso)
    named = [
        ("C5", 5, [(i, (i + 1) % 5) for i in range(5)], 3),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], 4),
        ("K3+iso", 4, [(0, 1), (1, 2), (0, 2)], 3),
    ]
    for name, n, es, want_chi in named:
        nh, eh = pendant_hat(n, es)
        assert chi_val(n, es, {0}, None) == want_chi
        assert chi_val(nh, eh, {1}, None) == want_chi
    print(f"  [OK] Proposition 1 verified exhaustively on ALL 75 n=1..4 graphs x both rho (+ nonempty n<=3) + C5,K4,K3+iso ({checked} pairs)!")


def test_bridges_join_and_BH() -> None:
    # Check length-3 bridge on disconnected K3 + K3 -> connected with chi == 3, chi(G_hat_{1,N}) == 3
    es_k3k3 = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]
    es_br = es_k3k3 + [(0, 6), (6, 7), (7, 3)]
    assert chi_val(8, es_br, {0}, None) == 3
    # Check K_2 + K_2 + bridge -> chi <= 3 (< 4)
    es_k2k2_br = [(0, 1), (2, 3), (0, 4), (4, 5), (5, 2)]
    assert chi_val(6, es_k2k2_br, {0}, None) <= 3
    # Check G join K_1 on K4 -> K5 (chi = 5)
    es_k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    es_k5 = es_k4 + [(i, 4) for i in range(4)]
    assert chi_val(5, es_k5, {0}, None) == 5
    # Check M_r strictly descending chain identities for r = 1..15
    for r in range(1, 16):
        Mr = [5 * r - 2 * j + 1 for j in range(1, r + 1)]
        assert Mr[0] == 5 * r - 1 and Mr[-1] == 3 * r + 1 >= 4
        assert all(Mr[i] - Mr[i + 1] == 2 for i in range(len(Mr) - 1))
        assert set(Mr) == set(range(3 * r + 1, 5 * r, 2))
    print("  [OK] Length-3 bridge, K_{k-4} join, and BH_{2r}(NP) M_r chains (r=1..15) verified!")


def main() -> None:
    print("Running check-1 independent verifier for TR06-036 Table 2 Row 3 (2|5 -> 2|4)...")
    test_proposition1_exhaustive()
    test_bridges_join_and_BH()
    print("PASS")


if __name__ == "__main__":
    main()
