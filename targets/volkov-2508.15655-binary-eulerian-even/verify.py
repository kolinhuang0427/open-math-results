#!/usr/bin/env python3
"""Exact verifier for PROOF.md (binary Eulerian M_{4k}, rt = 8k^2 - 3 = floor((n^2 - 5)/2)).

Pure Python stdlib, exact integer arithmetic, zero floats. Checks:
1. Eulerianness, strong connectivity, and ba-action for k = 2..10 (n = 8..40).
2. Lemma 1 (all cyclic-interval preimages) for k = 2..6 (n = 8..24).
3. Lemma 2 (bijection, exact edge-label parity rule, exact portal positions) for k = 2..12 (n = 8..48).
4. Lemma 3 (phi(gamma(C)) - phi(C) <= 1 on all 2n(n-1) edges) and D_n = 8k^2 - 3 for k = 2..12.
5. Exact backward stage words v_m, V_k^R == w_k, and forward reset delta(Q, w_k) = {1} for k = 2..15.
6. Independent full power-automaton BFS confirming rt(M_{4k}) = 8k^2 - 3 for n = 8, 12, 16.
"""

from collections import deque


def build_M4k(k):
    n = 4 * k
    a = (0, 0) + tuple(range(n - 1, 1, -1))
    b = tuple(
        2 * k - i if i <= 2 * k - 2 else (1 if i <= 2 * k else 6 * k - i)
        for i in range(n)
    )
    return n, a, b


def pre(mp, n, S):
    return frozenset(i for i in range(n) if mp[i] in S)


def civ(n, x, m):
    if m == 0:
        return frozenset()
    if m == n:
        return frozenset(range(n))
    return frozenset((x + d) % n for d in range(m))


def pos_m(k, m, x):
    n = 4 * k
    inv = 2 * k - 1
    c = (inv * (2 - m)) % n
    u = (inv * x) % n
    if m % 2 == 0:
        u0 = c // 2
        t = (u - u0) % n
    else:
        u0 = ((c + 1) % n) // 2
        t = (u0 - u) % n
    if t == 0:
        return 0
    return 2 * t - 1 if t <= 2 * k else 2 * (n - t)


def check_basic(k):
    n, a, b = build_M4k(k)
    indeg = [0] * n
    for q in range(n):
        indeg[a[q]] += 1
        indeg[b[q]] += 1
    assert all(d == 2 for d in indeg)

    for i in range(n):
        if i <= 2 * k - 2:
            assert a[b[i]] == i + 2 * k + 1
        elif i <= 2 * k:
            assert a[b[i]] == 0
        else:
            assert a[b[i]] == i - (2 * k - 1)

    for src in range(n):
        vis = {src}
        q = deque([src])
        while q:
            u = q.popleft()
            for v in (a[u], b[u]):
                if v not in vis:
                    vis.add(v)
                    q.append(v)
        assert len(vis) == n


def check_lemma1(k):
    n, a, b = build_M4k(k)
    for m in range(1, n):
        xm = (1 - m) % n
        ym = 1
        assert xm != ym
        for x in range(n):
            C = civ(n, x, m)
            if x == xm:
                assert (0 in C) and (1 not in C)
                assert pre(a, n, C) == civ(n, 0, m + 1)
                assert pre(b, n, C) == civ(n, (2 * k + 1) % n, m - 1)
            elif x == ym:
                assert (1 in C) and (0 not in C)
                assert pre(b, n, C) == civ(n, (2 * k - m) % n, m + 1)
                assert pre(a, n, C) == civ(n, (1 - m) % n, m - 1)
            else:
                assert ((0 in C) + (1 in C)) in (0, 2)
                assert pre(a, n, C) == civ(n, (2 - x - m) % n, m)
                assert pre(b, n, C) == civ(n, (2 * k + 1 - x - m) % n, m)


def check_lemmas_2_and_3(k):
    n = 4 * k
    assert (2 * k - 1) * (2 * k - 1) % n == 1

    Delta = {}
    for m in range(2, n):
        if m <= 2 * k and m % 2 == 0:
            Delta[m] = 4 * k + 2 - 2 * m
        elif m < 2 * k and m % 2 == 1:
            Delta[m] = 2 * m
        elif m == 2 * k + 1:
            Delta[m] = 4 * k - 1
        elif m > 2 * k and m % 2 == 0:
            Delta[m] = 2 * m - 4 * k
        else:
            Delta[m] = 8 * k + 2 - 2 * m
    D = {2: 1, 3: 4 * k - 2}
    for m in range(3, n):
        D[m + 1] = D[m] + Delta[m]
    assert D[n] == 8 * k * k - 3
    assert D[n] == (n * n - 6) // 2 == (n * n - 5) // 2
    assert D[n] - (n * n - 3 * n + 4) // 2 == (3 * n - 10) // 2 > 0

    for m in range(2, n):
        inv_p = [None] * n
        for x in range(n):
            p = pos_m(k, m, x)
            assert inv_p[p] is None
            inv_p[p] = x
        # Exact edge-label parity rule and self-loops
        for r in range(n - 1):
            xr, xr1 = inv_p[r], inv_p[r + 1]
            fa = (2 - xr - m) % n
            fb = (2 * k + 1 - xr - m) % n
            if (m + r) % 2 == 0:
                assert fb == xr1
            else:
                assert fa == xr1
        for r in (0, n - 1):
            xr = inv_p[r]
            if m % 2 == 0:
                assert (2 - xr - m) % n == xr
            else:
                assert (2 * k + 1 - xr - m) % n == xr

        # Exact portal positions
        pA = pos_m(k, m, 0)
        pB = pos_m(k, m, (2 * k + 1 - m) % n)
        px = pos_m(k, m, (1 - m) % n)
        py = pos_m(k, m, 1)
        if m % 2 == 0:
            assert (pA, pB, px, py) == (m - 2, m - 1, 4 * k - m, 4 * k - 1 - m)
        elif m < 2 * k:
            assert (pA, pB, px, py) == (2 * k - 2 + m, 2 * k - 1 + m, 2 * k - m, 2 * k - 1 - m)
        elif m == 2 * k + 1:
            assert (pA, pB, px, py) == (0, 0, 4 * k - 1, 4 * k - 2)
        else:
            assert (pA, pB, px, py) == (m - 2 * k - 2, m - 2 * k - 1, 6 * k - m, 6 * k - 1 - m)

    def phi(m, x):
        if m == 1:
            return 0
        if m == n:
            return D[n]
        p = pos_m(k, m, x)
        Fm = D[m + 1] if m not in (2 * k, n - 1) else D[m + 1] - 1
        if m == 2:
            if p <= 1:
                return 1
            return p if p <= n - 3 else D[3]
        if m <= 2 * k and m % 2 == 0:
            if p <= m - 2:
                return D[m]
            return D[m] + (p - (m - 2)) if p <= n - 1 - m else Fm
        if m < 2 * k and m % 2 == 1:
            if p >= 2 * k - 1 + m:
                return D[m]
            return D[m] + ((2 * k - 1 + m) - p) if p >= 2 * k - m else Fm
        if m == 2 * k + 1:
            return D[m] + p if p <= n - 2 else Fm
        if m > 2 * k and m % 2 == 0:
            if p >= m - 1:
                return D[m]
            return D[m] + ((m - 1) - p) if p >= n - m else Fm
        if p <= m - 2 * k - 2:
            return D[m]
        return D[m] + (p - (m - 2 * k - 2)) if p <= 6 * k - 1 - m else Fm

    # Check ALL 2n(n-1) edges satisfy phi(C') - phi(C) <= 1
    for m in range(1, n):
        xm, ym = (1 - m) % n, 1
        for x in range(n):
            p0 = phi(m, x)
            if x == xm:
                tgts = [(m + 1, 0)] + ([(m - 1, 2 * k + 1)] if m >= 2 else [])
            elif x == ym:
                tgts = [(m + 1, (2 * k - m) % n)] + ([(m - 1, (1 - m) % n)] if m >= 2 else [])
            else:
                tgts = [(m, (2 - x - m) % n), (m, (2 * k + 1 - x - m) % n)]
            for m2, x2 in tgts:
                assert phi(m2, x2) - p0 <= 1


def check_reset_word(k):
    n, a, b = build_M4k(k)
    # Build exact stage words v_2 .. v_{4k-1}
    vs = ["ba" * (2 * k - 2) + "bb"]  # v_2
    for j in range(1, k):
        vs.append("ba" * (2 * j + 1))                    # v_{2j+1}
        vs.append("ba" * (2 * k - 2 * (j + 1)) + "bb")   # v_{2j+2}
    vs.append("ab" * (2 * k - 1) + "b")                  # v_{2k+1}
    for j in range(1, k):
        vs.append("ba" * (2 * j))                        # v_{2k+2j}
        vs.append("ba" * (2 * k - 1 - 2 * j) + "bb")     # v_{2k+2j+1}
    Vk = "".join(vs)
    Vk_closed = (
        ("ba" * (2 * k - 2) + "bb")
        + ("ba" * (2 * k - 1) + "bb") * (k - 2)
        + ("ba" * (2 * k - 1) + "b")
        + ("ba" * (2 * k - 1) + "bb") * k
    )
    assert Vk == Vk_closed
    wk = (
        ("bb" + "ab" * (2 * k - 1)) * k
        + ("b" + "ab" * (2 * k - 1))
        + ("bb" + "ab" * (2 * k - 1)) * (k - 2)
        + ("bb" + "ab" * (2 * k - 2))
    )
    assert Vk[::-1] == wk
    assert len(wk) == 8 * k * k - 3

    # Verify backward trace through {1} -> Q and forward trace Q -> {1}
    P = frozenset({1})
    for ch in Vk:
        P = pre(a if ch == "a" else b, n, P)
    assert P == frozenset(range(n))

    S = frozenset(range(n))
    for ch in wk:
        mp = a if ch == "a" else b
        S = frozenset(mp[i] for i in S)
    assert S == frozenset({1})


def check_exact_bfs(k):
    n, a, b = build_M4k(k)
    full = (1 << n) - 1
    singletons = {1 << i for i in range(n)}
    dist = {full: 0}
    q = deque([full])
    rt = None
    while q:
        S = q.popleft()
        d = dist[S]
        for mp in (a, b):
            NS = 0
            x = S
            while x:
                lsb = x & -x
                NS |= 1 << mp[lsb.bit_length() - 1]
                x ^= lsb
            if NS in singletons:
                rt = d + 1
                break
            if NS not in dist:
                dist[NS] = d + 1
                q.append(NS)
        if rt is not None:
            break
    assert rt == 8 * k * k - 3


def main():
    for k in range(2, 11):
        check_basic(k)
    for k in range(2, 7):
        check_lemma1(k)
    for k in range(2, 13):
        check_lemmas_2_and_3(k)
    for k in range(2, 16):
        check_reset_word(k)
    for k in (2, 3, 4):  # n = 8, 12, 16
        check_exact_bfs(k)
    print("PASS: Verified binary Eulerian M_{4k} exact rt = 8k^2 - 3 = floor((n^2 - 5)/2) (k=2..6 Lem 1, k=2..12 Lem 2-3 & all 2n(n-1) edges, k=2..15 w_k, n=8,12,16 full BFS).")


if __name__ == "__main__":
    main()
