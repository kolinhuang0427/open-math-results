"""Independent pure-integer zero-float verifier for targets/am-1310.2775-pos-bags.

Written directly from PROOF.md and arXiv:1310.2775v1 BEFORE reading finder's
verify.py. Pure int, AST-verified zero float and zero ast.Div.
"""

import ast
from collections import deque


def check_simple_asym_strong_and_transmission(n, arcs):
    arc_set = set()
    adj = [[] for _ in range(n)]
    uadj = [set() for _ in range(n)]
    for u, v in arcs:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert (u, v) not in arc_set, f"Parallel arc {(u, v)}"
        assert (v, u) not in arc_set, f"C2 pair {(u, v)}"
        arc_set.add((u, v))
        adj[u].append(v)
        uadj[u].add(v)
        uadj[v].add(u)

    def sum_dists(graph):
        tot = 0
        for s in range(n):
            d = [-1] * n
            d[s] = 0
            q = deque([s])
            while q:
                x = q.popleft()
                for y in graph[x]:
                    if d[y] == -1:
                        d[y] = d[x] + 1
                        q.append(y)
            assert all(x >= 0 for x in d), "Not strongly connected"
            tot += sum(d)
        return tot

    sd = sum_dists(adj)
    su = sum_dists([list(s) for s in uadj])
    return sd, su, sd - su


def build_Fn(n):
    arcs = [(i, i + 1) for i in range(n - 1)] + [(n - 1, 0)]
    arcs.extend((i, 0) for i in range(2, n - 1))
    return arcs


def build_Hnk(n, k):
    arcs = [(i, i + 1) for i in range(k - 1)]
    for i in range(2, k):
        for j in range(i - 1):
            arcs.append((i, j))
    # Path k-1 -> k -> ... -> n-1 -> 0
    for i in range(k - 1, n - 1):
        arcs.append((i, i + 1))
    arcs.append((n - 1, 0))
    return arcs


def build_Cn(n):
    return [(i, (i + 1) % n) for i in range(n)]


def p_even_12(n, k):
    return 3 * n**3 - 12 * n**2 + 36 * n - 12 + (3 * n**2 - 18 * n - 20) * k + (24 - 3 * n) * k**2 - k**3


def lemma2_12P(n, k):
    pe = p_even_12(n, k)
    return pe if ((n - k) % 2 == 0) else pe + 3 * (n - 3 * k + 6)


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. Raw BFS verification of Lemma 1 (F_n) for n = 4..26
    for n in range(4, 27):
        sd, su, pm = check_simple_asym_strong_and_transmission(n, build_Fn(n))
        assert 3 * sd == n * (n - 1) * (n + 1) + 3
        assert su == 2 * n * n - 6 * n + 6
        assert 3 * pm == n**3 - 6 * n**2 + 17 * n - 15
    print("OK Lemma 1 raw BFS on F_n (n=4..26)")

    # 2. Raw BFS verification of Lemma 2 (H_n(k)) for n = 4..21, k = 3..n-1
    for n in range(4, 22):
        for k in range(3, n):
            sd, su, pm = check_simple_asym_strong_and_transmission(n, build_Hnk(n, k))
            assert 12 * pm == lemma2_12P(n, k), f"H_{n}({k}): {12*pm} != {lemma2_12P(n, k)}"
    print("OK Lemma 2 raw BFS on all H_n(k) (n=4..21, 3<=k<n)")

    # 3. Exact algebraic identities in Theorem 1 for n = 4..120, 3 <= k < n
    for n in range(4, 121):
        pF12 = 4 * (n**3 - 6 * n**2 + 17 * n - 15)
        for k in range(3, n):
            assert lemma2_12P(n, k) <= p_even_12(n, k) + 3 * n
            C = k**3 + 3 * n * k**2 - 3 * n**2 * k + n**3
            lhs = pF12 - p_even_12(n, k) - 3 * n
            rhs = C + (-12 * n**2 - 24 * k**2 + 18 * n * k) + 29 * n + 20 * k - 48
            assert lhs == rhs
            # SOS identity
            assert 76 * 125 * (3 * C - n**3) == 1140 * k * (5 * k - 2 * n)**2 + 3 * n * (190 * k - 79 * n)**2 + 277 * n**3
            # Remaining term lower bound
            assert -12 * n**2 - 24 * k**2 + 18 * n * k == -18 * n**2 + 6 * (n - k) * (n + 4 * k) >= -18 * n**2
            if n >= 53:
                assert 3 * (pF12 - lemma2_12P(n, k)) > (n - 53) * (n * n - n + 34) + 1658 > 0
            elif n >= 20:
                assert pF12 > lemma2_12P(n, k), f"Fail at n={n}, k={k}"
        if n >= 20:
            # Verify C_n bound
            c_rhs = 3 * n * (n - 1)**2
            assert pF12 - c_rhs == (n - 20) * (n * n + 2 * n + 105) + 2040 > 0
            if n <= 25:
                _, _, pmc = check_simple_asym_strong_and_transmission(n, build_Cn(n))
                assert 12 * pmc <= c_rhs
                assert pF12 > 12 * pmc
    # Spot check exact values quoted in PROOF.md L130-131
    assert (4 * (20**3 - 6 * 20**2 + 17 * 20 - 15)) // 12 == 1975
    assert lemma2_12P(20, 8) == 12 * 1971
    assert (4 * (53**3 - 6 * 53**2 + 17 * 53 - 15)) // 12 == 44303
    assert max(lemma2_12P(53, k) for k in range(3, 53)) == 12 * 41898
    print("OK Theorem 1 exact SOS, polynomial identities, n=20..52, n>=53, and C_n checks")

    # 4. Theorem 2: all 7 explicit counterexamples for 13 <= n <= 19
    t2 = [
        (13, 5, (7, 5), 484, 482, 6),
        (14, 5, (7, 5), 621, 617, 6),
        (15, 6, (8, 6), 783, 775, 6),
        (16, 6, (8, 6), 970, 957, 7),
        (17, 7, (9, 7), 1184, 1166, 7),
        (18, 7, (10, 7), 1429, 1403, 8),
        (19, 7, (10, 7), 1707, 1672, 8),
    ]
    for n, k, extra_arc, exp_pm, exp_best, exp_kstar in t2:
        sd, su, pm = check_simple_asym_strong_and_transmission(n, build_Hnk(n, k) + [extra_arc])
        assert pm == exp_pm
        if n == 13:
            assert sd == 888 and su == 404
            _, _, pmc13 = check_simple_asym_strong_and_transmission(13, build_Cn(13))
            assert pmc13 == 468
        best_12, best_k = max((lemma2_12P(n, kk), kk) for kk in range(3, n))
        assert best_12 == 12 * exp_best and best_k == exp_kstar
        assert pm > exp_best
    print("OK Theorem 2 all 7/7 explicit counterexamples (n=13..19, G_13: 888-404=484 > 482 > 468)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
