#!/usr/bin/env python3
"""Exact zero-float verifier for targets/am-1310.2775-pos-bags/PROOF.md.

Checks:
1. AST check (no float literals, no ast.Div, no float/Decimal imports/calls).
2. Lemma 1: F_n is simple, C_2-free, strongly connected, and matches exact
   closed-form sigma(F_n), sigma(F_n^), and P_sigma^-(F_n) via raw all-pairs BFS
   for every 4 <= n <= 30.
3. Lemma 2: H_n(k) exact closed-form matches raw all-pairs BFS for every
   4 <= n <= 25 and 3 <= k <= n - 1, and exact parity relation holds for all
   4 <= n <= 100 and 3 <= k <= n - 1.
4. Theorem 1: exact polynomial identities (SOS identity, factoring identity,
   n >= 53 bound, cycle comparison for all n >= 20) plus exhaustive check
   P_sigma^-(F_n) > max_{3<=k<n} P_sigma^-(H_n(k)) for every 20 <= n <= 100
   (with raw BFS cross-check at n = 20, 21, 22, 25).
5. Theorem 2: explicit counterexamples for all 13 <= n <= 19 (starting at
   G_13 = H_13(5) U {(7, 5)}: 484 > 482 > 468) verified by raw BFS.
"""

import ast
import collections
import pathlib
import sys


def assert_zero_float_ast(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"float literal found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("true division '/' found (use // only)")
        if isinstance(node, ast.Name) and node.id in {"float", "Decimal"}:
            raise AssertionError(f"forbidden name: {node.id}")


def check_and_eval_digraph(n: int, arcs: list[tuple[int, int]]) -> tuple[int, int, int]:
    """Verify simplicity, asymmetry (C_2-free), strong connectivity; return (sigma, sigma_hat, P^-)."""
    arc_set = set(arcs)
    assert len(arc_set) == len(arcs), "duplicate arc"
    adj: list[list[int]] = [[] for _ in range(n)]
    und: list[list[int]] = [[] for _ in range(n)]
    for u, v in arc_set:
        assert 0 <= u < n and 0 <= v < n and u != v, f"bad arc {(u, v)}"
        assert (v, u) not in arc_set, f"C_2 found: {(u, v)} and {(v, u)}"
        adj[u].append(v)
        und[u].append(v)
        und[v].append(u)

    dsum = 0
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q: collections.deque[int] = collections.deque([s])
        seen = 0
        while q:
            u = q.popleft()
            seen += 1
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    dsum += dist[v]
                    q.append(v)
        assert seen == n, f"not strongly connected from {s}"

    usum = 0
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = collections.deque([s])
        seen = 0
        while q:
            u = q.popleft()
            seen += 1
            for v in und[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    usum += dist[v]
                    q.append(v)
        assert seen == n

    assert dsum >= usum
    return dsum, usum, dsum - usum


def F_arcs(n: int) -> list[tuple[int, int]]:
    return [(i, (i + 1) % n) for i in range(n)] + [(i, 0) for i in range(2, n - 1)]


def H_arcs(n: int, k: int) -> list[tuple[int, int]]:
    arcs = [(i, i + 1) for i in range(k - 1)]
    for i in range(2, k):
        for j in range(i - 1):
            arcs.append((i, j))
    prev = k - 1
    for w in range(k, n):
        arcs.append((prev, w))
        prev = w
    arcs.append((prev, 0))
    return arcs


def C_arcs(n: int) -> list[tuple[int, int]]:
    return [(i, (i + 1) % n) for i in range(n)]


def sigma_F_exact(n: int) -> int:
    num = n * (n - 1) * (n + 1)
    assert num % 3 == 0
    return num // 3 + 1


def sigma_Fhat_exact(n: int) -> int:
    return 2 * n * n - 6 * n + 6


def P_F_exact(n: int) -> int:
    num = n * n * n - 6 * n * n + 17 * n - 15
    assert num % 3 == 0
    return num // 3


def sigma_H_exact(n: int, k: int) -> int:
    num = 3 * n * n * n - 3 * n * n + 3 * k * (1 - k) * n + (k - 1) * (k * k + 4 * k + 6)
    assert num % 6 == 0
    return num // 6


def sigma_Hhat_exact(n: int, k: int) -> int:
    if (n - k) % 2 == 0:
        num = n * n * n - (k - 2) * n * n - (k - 2) * (k - 6) * n + k * (k - 2) * (k - 4)
    else:
        num = n * n * n - (k - 2) * n * n - (k * k - 8 * k + 13) * n + (k - 1) * (k - 2) * (k - 3)
    assert num % 4 == 0
    return num // 4


def P_H_exact(n: int, k: int) -> int:
    return sigma_H_exact(n, k) - sigma_Hhat_exact(n, k)


def p_even(n: int, k: int) -> int:
    return (
        3 * n * n * n
        - 12 * n * n
        + 36 * n
        - 12
        + (3 * n * n - 18 * n - 20) * k
        + (24 - 3 * n) * k * k
        - k * k * k
    )


def P_C_exact(n: int) -> int:
    sc = n * n * (n - 1)
    assert sc % 2 == 0
    if n % 2 == 0:
        su = n * n * n
    else:
        su = n * (n - 1) * (n + 1)
    assert su % 4 == 0
    return sc // 2 - su // 4


def main() -> int:
    assert_zero_float_ast(pathlib.Path(__file__))

    # 1. Lemma 1: F_n exact formulas vs raw BFS for 4 <= n <= 30
    for n in range(4, 31):
        d, u, p = check_and_eval_digraph(n, F_arcs(n))
        assert d == sigma_F_exact(n), (n, d, sigma_F_exact(n))
        assert u == sigma_Fhat_exact(n), (n, u, sigma_Fhat_exact(n))
        assert p == P_F_exact(n), (n, p, P_F_exact(n))

    # 2. Lemma 2: H_n(k) exact formulas vs raw BFS for 4 <= n <= 25, 3 <= k < n
    for n in range(4, 26):
        dc, uc, pc = check_and_eval_digraph(n, C_arcs(n))
        assert pc == P_C_exact(n)
        for k in range(3, n):
            d, u, p = check_and_eval_digraph(n, H_arcs(n, k))
            assert d == sigma_H_exact(n, k), (n, k, d)
            assert u == sigma_Hhat_exact(n, k), (n, k, u)
            assert p == P_H_exact(n, k)

    # 3. Lemma 2 parity identity & Theorem 1 algebraic identities for 4 <= n <= 100
    for n in range(4, 101):
        for k in range(3, n):
            pe = p_even(n, k)
            diff = 12 * P_H_exact(n, k) - pe
            expected_diff = 0 if (n - k) % 2 == 0 else 3 * (n - 3 * k + 6)
            assert diff == expected_diff, (n, k, diff, expected_diff)
            if (n - k) % 2 == 1:
                assert n - 3 * k + 6 <= n - 3 < n

            # Polynomial expansion identity
            c_nk = k * k * k + 3 * n * k * k - 3 * n * n * k + n * n * n
            lhs = 12 * P_F_exact(n) - pe - 3 * n
            rhs = c_nk + (-12 * n * n - 24 * k * k + 18 * n * k) + 29 * n + 20 * k - 48
            assert lhs == rhs, (n, k, lhs, rhs)

            # Exact sum-of-squares identity proving 3*C(n, k) > n^3
            t = 5 * k - 2 * n
            sos_lhs = 76 * 125 * (3 * c_nk - n * n * n)
            sos_rhs = 1140 * k * t * t + 3 * n * (190 * k - 79 * n) * (190 * k - 79 * n) + 277 * n * n * n
            assert sos_lhs == sos_rhs and sos_rhs > 0

            # Exact factoring identity for quadratic part
            assert -24 * k * k + 18 * n * k + 6 * n * n == 6 * (n - k) * (n + 4 * k) >= 0

        # Factoring identity for n >= 53
        if n >= 53:
            assert n * n * n - 54 * n * n + 87 * n - 144 == (n - 53) * (n * n - n + 34) + 1658 > 0

        # Direct cycle-comparison identity for n >= 20
        if n >= 20:
            cyc_diff = 12 * P_F_exact(n) - 3 * n * (n - 1) * (n - 1)
            assert cyc_diff == n * n * n - 18 * n * n + 65 * n - 60
            assert cyc_diff == (n - 20) * (n * n + 2 * n + 105) + 2040 > 0
            assert P_F_exact(n) > P_C_exact(n)

    # 4. Theorem 1: exact verification for all 20 <= n <= 100
    for n in range(20, 101):
        pf = P_F_exact(n)
        bh, bk = max((P_H_exact(n, k), k) for k in range(3, n))
        assert pf > bh, (n, pf, bh, bk)
    assert P_F_exact(20) == 1975 and max(P_H_exact(20, k) for k in range(3, 20)) == 1971
    assert P_F_exact(21) == 2319 and max(P_H_exact(21, k) for k in range(3, 21)) == 2306
    assert P_F_exact(22) == 2701 and max(P_H_exact(22, k) for k in range(3, 22)) == 2676
    assert P_F_exact(25) == 4095 and max(P_H_exact(25, k) for k in range(3, 25)) == 4018
    assert P_F_exact(30) == 7365 and max(P_H_exact(30, k) for k in range(3, 30)) == 7144
    assert P_F_exact(53) == 44303 and max(P_H_exact(53, k) for k in range(3, 53)) == 41898

    # 5. Theorem 2: explicit counterexamples for all 13 <= n <= 19 (raw BFS)
    small_cex = [
        (13, 5, (7, 5), 484, 482, 6),
        (14, 5, (7, 5), 621, 617, 6),
        (15, 6, (8, 6), 783, 775, 6),
        (16, 6, (8, 6), 970, 957, 7),
        (17, 7, (9, 7), 1184, 1166, 7),
        (18, 7, (10, 7), 1429, 1403, 8),
        (19, 7, (10, 7), 1707, 1672, 8),
    ]
    for n, k, arc, exp_g, exp_h, exp_kstar in small_cex:
        dg, ug, pg = check_and_eval_digraph(n, H_arcs(n, k) + [arc])
        bh, bk = max((check_and_eval_digraph(n, H_arcs(n, kk))[2], kk) for kk in range(3, n))
        pc = check_and_eval_digraph(n, C_arcs(n))[2]
        assert pg == exp_g and bh == exp_h and bk == exp_kstar, (n, pg, bh, bk)
        assert pg > bh and pg > pc
        if n == 13:
            assert (dg, ug, pg) == (888, 404, 484) and pc == 468
            assert len(H_arcs(13, 5) + [arc]) == 20

    # Sanity check: n = 10 cycle beats bags, n = 11 bag beats cycle (matches Conjecture 9 threshold!)
    assert P_C_exact(10) == 200 and max(P_H_exact(10, k) for k in range(3, 10)) == 199
    assert P_C_exact(11) == 275 and max(P_H_exact(11, k) for k in range(3, 11)) == 276

    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
