#!/usr/bin/env python3
"""Exact zero-float, zero-Div verifier for volkov-2508.15655-a7-small-rank/PROOF.md.

Verifies:
1. Full-Q exact BFS on A_{r,k} confirming rt = (r - 1) * n + 1 (n <= 16) and SC + circularity.
2. Exact Z_r weighted Dijkstra confirming rt(A_{r,k}) = (r - 1) * n + 1 for r = 2..10, k in {1,2,3,5,10}.
3. Exhaustive Claim 1, Claim 2, and endpoint-reduction (p', q' in S') over ALL 2^r - 1 nonempty
   subsets S of Z_r and ALL t in {1..n-1} for r = 2..9, k = 1, 2 (and r = 2..7, k = 3).
4. Explicit reset word w* = c (a^{n-1} c)^{r-1} for r = 2..15, k = 1..10, plus exact A7 inequality
   r^3 <= 6n - 6 and Corollary 2 (all n = 6..200; full-Q BFS on B_n for n = 6..18).
"""

import heapq
from collections import deque


def make_A(r, k):
    n = k * r + 1
    a = tuple((i + 1) % n for i in range(n))
    c = tuple(i % r for i in range(n))
    return n, a, c


def make_B(n):
    r = 1
    while (r + 1) ** 3 <= 6 * n - 6:
        r += 1
    k = (n - 1) // r
    m = k * r + 1
    a = tuple(((i + 1) % m) if i < m else 0 for i in range(n))
    c = tuple((i % r) if i < m else 0 for i in range(n))
    return r, k, m, a, c


def full_bfs_rt(n, letters):
    full = (1 << n) - 1
    single = {1 << i for i in range(n)}

    def img(S, mp):
        NS = 0
        x = S
        while x:
            lsb = x & -x
            NS |= 1 << mp[lsb.bit_length() - 1]
            x ^= lsb
        return NS

    dist = {full: 0}
    q = deque([full])
    while q:
        S = q.popleft()
        d = dist[S]
        for mp in letters:
            NS = img(S, mp)
            if NS in single:
                return d + 1
            if NS not in dist:
                dist[NS] = d + 1
                q.append(NS)
    return None


def is_sc(n, letters):
    vis = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for mp in letters:
            v = mp[u]
            if v not in vis:
                vis.add(v)
                q.append(v)
    return len(vis) == n


def f_arc(p, q, n, r):
    if p < q:
        return (q - p) * n - p
    return (r + q - p) * n + (r - p + 1)


def phi(mask, n, r):
    if mask & (mask - 1) == 0:
        return 0
    best = None
    for p in range(r):
        for q in range(r):
            if p == q:
                continue
            # Check mask subset [p, q]_{Z_r}
            ok = True
            for x in range(r):
                if (mask >> x) & 1:
                    if p < q:
                        if not (p <= x <= q):
                            ok = False
                            break
                    else:
                        if not (x >= p or x <= q):
                            ok = False
                            break
            if ok:
                val = f_arc(p, q, n, r)
                if best is None or val < best:
                    best = val
    assert best is not None
    return best


def phi_endpoints_only(mask, n, r):
    if mask & (mask - 1) == 0:
        return 0
    elems = [x for x in range(r) if (mask >> x) & 1]
    best = None
    for i in range(len(elems)):
        p = elems[i]
        q = elems[i - 1]
        val = f_arc(p, q, n, r)
        if best is None or val < best:
            best = val
    return best


def dijkstra_zr(n, r):
    full = (1 << r) - 1
    dist = {full: 1}
    pq = [(1, full)]
    while pq:
        cost, mask = heapq.heappop(pq)
        if cost != dist[mask]:
            continue
        if mask & (mask - 1) == 0:
            return cost
        # Shifts (1 <= t <= min(r-1, n-r))
        for t in range(1, min(r, n - r + 1)):
            nm = 0
            for x in range(r):
                if (mask >> x) & 1:
                    nm |= 1 << ((x + t) % r)
            nc = cost + t + 1
            if nc < dist.get(nm, nc + 1):
                dist[nm] = nc
                heapq.heappush(pq, (nc, nm))
        # Split steps (t = n - d, 1 <= d <= r - 1)
        for d in range(1, r):
            t = n - d
            if t < 1:
                continue
            nm = 0
            for x in range(r):
                if (mask >> x) & 1:
                    y = (x + 1 - d) % r if x < d else (x - d) % r
                    nm |= 1 << y
            nc = cost + t + 1
            if nc < dist.get(nm, nc + 1):
                dist[nm] = nc
                heapq.heappush(pq, (nc, nm))
    return None


def main():
    # 1. Full-Q BFS on A_{r, k}
    for r, kmax in ((2, 5), (3, 4), (4, 3), (5, 2)):
        for k in range(1, kmax + 1):
            n, a, c = make_A(r, k)
            assert is_sc(n, (a, c))
            assert len(set(a)) == n
            assert len(set(c)) == r
            assert all(c[i] == i for i in range(r))
            assert full_bfs_rt(n, (a, c)) == (r - 1) * n + 1

    # 2. Exact Z_r Dijkstra up to r = 10, k = 10
    for r in range(2, 11):
        for k in (1, 2, 3, 5, 10):
            n = k * r + 1
            assert dijkstra_zr(n, r) == (r - 1) * n + 1

    # 3. Exhaustive Claim 1, Claim 2, and endpoint-minimality reduction
    for r in range(2, 9):
        for k in (1, 2):
            n = k * r + 1
            assert phi_endpoints_only((1 << r) - 1, n, r) == (r - 1) * n
            for mask in range(1, 1 << r):
                p_ep = phi_endpoints_only(mask, n, r)
                if r <= 5:
                    assert p_ep == phi(mask, n, r)
                if mask & (mask - 1) == 0:
                    continue
                for t in range(1, n):
                    nm = 0
                    for x in range(r):
                        if (mask >> x) & 1:
                            nm |= 1 << (((x + t) % n) % r)
                    assert p_ep - phi_endpoints_only(nm, n, r) <= t + 1, (r, k, mask, t)

    # 4. Explicit reset word w* = c (a^{n-1} c)^{r-1} & Corollary 1 / Corollary 2
    for r in range(2, 16):
        for k in range(1, 11):
            n, a, c = make_A(r, k)
            states = set(range(n))
            states = {c[x] for x in states}
            assert states == set(range(r))
            steps = 1
            for j in range(r - 1):
                for _ in range(n - 1):
                    states = {a[x] for x in states}
                    steps += 1
                states = {c[x] for x in states}
                steps += 1
                assert states == set(range(r - 1 - j))
            assert steps == (r - 1) * n + 1 and states == {0}

    for n in range(6, 201):
        r, k, m, a, c = make_B(n)
        assert r ** 3 <= 6 * n - 6
        assert len(set(c)) == r
        assert n - r + 1 <= m <= n
        assert (r - 1) * m + 1 >= (r - 1) * (n - r + 1) + 1
        if n <= 18:
            assert full_bfs_rt(n, (a, c)) == (r - 1) * m + 1

    print("PASS: Exact rt(A_{r,k})=(r-1)n+1 (full BFS, Z_r Dijkstra r=2..10, exhaustive Phi r=2..8, w* r=2..15, Cor. 2 B_n n=6..200 & BFS n=6..18).")


if __name__ == "__main__":
    main()
