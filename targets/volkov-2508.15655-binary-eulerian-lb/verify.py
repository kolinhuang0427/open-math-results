#!/usr/bin/env python3
"""Exact verifier for PROOF.md (binary Eulerian synchronizing series M_n, rt = (n^2 - 5)/2).

Pure Python stdlib, exact integer arithmetic, zero floats. Checks:
1. Eulerianness (in-deg == out-deg == 2), strong connectivity, and ba-action for k = 2..15 (n = 5..31).
2. Exact Lemma 1 identities (P1)-(P6), exact P_r / O_m distinctness and closed transition table,
   and exact Lemma 2 potential bound (phi(gamma(S)) - phi(S) <= 1) on every vertex for k = 2..15.
3. Exact forward synchronization delta(Q, w_k) = {1} with |w_k| = (n^2 - 5)/2 for k = 2..20 (n = 5..41).
4. Independent power-automaton BFS confirming exact rt(M_n) = (n^2 - 5)/2 for n = 5, 7, 9, 11.
5. Exact closed-form D_n = (n^2 - 5)/2 and strict improvement (3n - 9)/2 over Gusev (2011).
"""

from collections import deque


def build_M(k):
    n = 2 * k + 1
    a = (0, 0) + tuple(range(n - 1, 1, -1))
    b = tuple(range(n - 1, 1, -1)) + (1, 1)
    return n, a, b


def pre(mp, n, S):
    return frozenset(i for i in range(n) if mp[i] in S)


def interval(x, y):
    return frozenset(range(x, y + 1))


def canonical_U(n, m):
    if m == n:
        return frozenset(range(n))
    return interval(0, m - 1) if m % 2 == 0 else interval(n - m, n - 1)


def check_eulerian_sc_and_p_identities(k):
    n, a, b = build_M(k)
    Q = frozenset(range(n))

    # Eulerian: in-degree == 2 == out-degree at every state
    indeg = [0] * n
    for q in range(n):
        indeg[a[q]] += 1
        indeg[b[q]] += 1
    assert all(d == 2 for d in indeg)

    # Action of ba
    for i in range(n):
        expected = i + 2 if i <= 2 * k - 2 else 0
        assert a[b[i]] == expected

    # Strong connectivity via BFS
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

    # Identities (P1)-(P6)
    for x in range(2, 2 * k + 1):
        for y in range(x, 2 * k + 1):
            assert pre(a, n, interval(x, y)) == interval(2 * k + 2 - y, 2 * k + 2 - x)
            if y <= 2 * k - 2:
                assert pre(b, n, interval(x, y)) == interval(2 * k - y, 2 * k - x)
    for r in range(1, 2 * k - 1):
        assert pre(b, n, interval(0, r)) == interval(2 * k - r, 2 * k)
    for r in range(2, 2 * k):
        assert pre(b, n, interval(2 * k + 1 - r, 2 * k)) == interval(0, r - 1)
    for r in range(2, 2 * k - 1):
        assert pre(b, n, interval(2 * k - r, 2 * k - 1)) == interval(1, r)
        assert pre(a, n, interval(1, r)) == interval(2 * k + 2 - r, 2 * k)
        assert pre(b, n, interval(1, r)) == interval(2 * k - r, 2 * k)
    assert pre(a, n, interval(1, 2 * k)) == interval(2, 2 * k)
    assert pre(b, n, interval(1, 2 * k)) == Q


def build_Pr(k, r):
    n = 2 * k + 1
    Q = frozenset(range(n))
    I = []
    for t in range(2 * k + 2 - r):
        if t == 0:
            I.append(interval(0, r - 1))
        elif t % 2 == 1:
            s = (t - 1) // 2
            I.append(interval(2 * k + 1 - r - 2 * s, 2 * k - 2 * s))
        else:
            s = t // 2
            I.append(interval(2 * s, 2 * s + r - 1))
    J = [I[0]]
    for t in range(1, r // 2):
        if t % 2 == 1:
            s = (t - 1) // 2
            G = interval(2 * s + 2, 2 * k + 2 - r + 2 * s)
        else:
            s = t // 2
            G = interval(r - 2 * s, 2 * k - 2 * s)
        assert len(G) == 2 * k + 1 - r
        assert G <= interval(2, 2 * k)
        J.append(Q - G)
    return I, J


def check_lemmas_1_and_2(k):
    n, a, b = build_M(k)
    Q = frozenset(range(n))

    # Delta_m and D_m
    Delta = {}
    for m in range(2, n):
        Delta[m] = (n - m + 1) if m % 2 == 0 else (m + 1)
    D = {2: 1, 3: 2 * k}
    for m in range(3, n):
        D[m + 1] = D[m] + Delta[m]
    assert D[n] == 2 * k * k + 2 * k - 2
    assert 2 * D[n] == n * n - 5
    # Strict improvement over Gusev 2011: (n^2 - 3n + 4)/2
    assert D[n] - (n * n - 3 * n + 4) // 2 == (3 * n - 9) // 2 > 0

    # Check Lemma 1 for every even r in {2, 4, ..., 2k}
    for r in range(2, n, 2):
        I, J = build_Pr(k, r)
        all_sets = I + J[1:]
        assert len(set(all_sets)) == len(all_sets)
        assert all(len(S) == r for S in all_sets)
        assert I[0] == canonical_U(n, r)
        assert I[-1] == interval(1, r)

        # (2) Root I_0
        assert pre(b, n, I[0]) == I[1]
        if r == 2:
            assert pre(a, n, I[0]) == I[0]
        else:
            assert pre(a, n, I[0]) == J[1]

        # (1) Main arm interior
        for t in range(1, 2 * k + 1 - r):
            if t % 2 == 1:
                assert pre(b, n, I[t]) == I[t - 1]
                assert pre(a, n, I[t]) == I[t + 1]
            else:
                assert pre(a, n, I[t]) == I[t - 1]
                assert pre(b, n, I[t]) == I[t + 1]

        # (3) Dead-end arm
        for t in range(1, r // 2):
            if t % 2 == 1:
                assert pre(a, n, J[t]) == J[t - 1]
                nxt = J[t + 1] if t < r // 2 - 1 else J[t]
                assert pre(b, n, J[t]) == nxt
            else:
                assert pre(b, n, J[t]) == J[t - 1]
                nxt = J[t + 1] if t < r // 2 - 1 else J[t]
                assert pre(a, n, J[t]) == nxt

        # (4) Exit vertex E_r
        E_r = I[-1]
        assert pre(b, n, E_r) == canonical_U(n, r + 1)
        exp_down = frozenset({2 * k}) if r == 2 else canonical_U(n, r - 1)
        assert pre(a, n, E_r) == exp_down

    # Build full potential phi on U = union O_m and verify Lemma 2 on EVERY vertex & letter!
    phi = {}
    for q in range(n):
        phi[frozenset({q})] = 0
    for m in range(2, n):
        if m % 2 == 0:
            I, J = build_Pr(k, m)
            I_m, J_m = I, J
        else:
            I, J = build_Pr(k, n - m)
            I_m = [Q - S for S in I]
            J_m = [Q - S for S in J]
        assert len(I_m) == Delta[m]
        if m == 2:
            phi[I_m[0]] = 1
            for t in range(1, len(I_m)):
                phi[I_m[t]] = t
        else:
            for t, S in enumerate(I_m):
                phi[S] = D[m] + t
            for t in range(1, len(J_m)):
                phi[J_m[t]] = D[m]
    phi[Q] = D[n]

    for S, pS in list(phi.items()):
        for mp in (a, b):
            NS = pre(mp, n, S)
            if not NS:
                continue
            assert NS in phi, f"Escaped U: k={k}, S={sorted(S)}, NS={sorted(NS)}"
            assert phi[NS] - pS <= 1, f"Potential jumped: k={k}, S={sorted(S)} ({pS}) -> {sorted(NS)} ({phi[NS]})"


def check_reset_word(k):
    n, a, b = build_M(k)
    w = ("bb" + "ab" * k) * (k - 1) + "bb" + "ab" * (k - 1)
    assert len(w) == (n * n - 5) // 2
    # Forward image of Q
    S = frozenset(range(n))
    for ch in w:
        mp = a if ch == "a" else b
        S = frozenset(mp[i] for i in S)
    assert S == frozenset({1})
    # Also check exact backward operator factorization V_k = ((ba)^{k-1} bb) ((ba)^k bb)^{k-1}
    Vk = ("ba" * (k - 1) + "bb") + ("ba" * k + "bb") * (k - 1)
    assert Vk[::-1] == w
    P = frozenset({1})
    for ch in Vk:
        mp = a if ch == "a" else b
        P = pre(mp, n, P)
    assert P == frozenset(range(n))


def check_exact_bfs(k):
    n, a, b = build_M(k)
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
    assert rt == (n * n - 5) // 2, f"n={n}: bfs rt={rt} != {(n*n-5)//2}"


def main():
    for k in range(2, 16):
        check_eulerian_sc_and_p_identities(k)
        check_lemmas_1_and_2(k)
    for k in range(2, 21):
        check_reset_word(k)
    for k in (2, 3, 4, 5):  # n = 5, 7, 9, 11
        check_exact_bfs(k)
    print("PASS: Verified binary Eulerian M_{2k+1} exact reset threshold (n^2 - 5)/2 (k=2..15 Lemmas 1-2 & potential, k=2..20 w_k, n=5,7,9,11 full BFS).")


if __name__ == "__main__":
    main()
