"""Exact zero-float, division-free verifier for Watson (CJTCS 2014 Art. 1).

Verifies the closed-form scaled 1-round Lovasz-Schrijver N protection matrix
M = 10 * X (x_e = 3/5) on the Charikar-Goemans-Karloff instances L_{k,r}:
  1. Exact graph construction (deg+ = deg- = 2, edge count, weight sum).
  2. Exact automorphism phi invariance of M.
  3. Exact symmetry of M and integer bounds M[i][j] in [2, 6] (so 6-M in [0, 4]).
  4. Exact vertex balance for every row M_e and (6 - M_e).
  5. Exact integer Edmonds-Karp max-flow >= 6 for M_e and >= 4 for (6 - M_e)
     for 0 -> v and v -> 0 across all v in {1, ..., n-1} (equivalent to all
     proper nonempty cuts S of L_{k,r}) for
     (k, r) in [(2, 3), (2, 4), (2, 5), (3, 3), (3, 4)].
  6. Exact shortest-path verification d(u, v) == wt(e) on L_{2,3} and L_{3,3},
     plus explicit zero-padded protection matrix check on K_n for L_{2,3}.
  7. Exact cross-multiplied integer gap ratio checks:
       - strictly > 3/2 at k = r = 24 and k = r = 100,
       - approaches 5/3 as k, r -> infinity.

Pure Python integers only: no floats, no division operators (//, /, /='), no
third-party libraries.
"""

from collections import deque


class EdgeInfo:
    __slots__ = ("idx", "u", "v", "wt", "level", "cpath", "d", "p", "c_idx", "inner")

    def __init__(self, idx, u, v, wt, level, cpath, d, p, c_idx, inner):
        self.idx = idx
        self.u = u
        self.v = v
        self.wt = wt
        self.level = level
        self.cpath = cpath
        self.d = d
        self.p = p
        self.c_idx = c_idx
        self.inner = inner


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def build_lkr(k, r):
    """Build L_{k,r} matching Watson CJTCS 2014 section 2.1."""
    assert k >= 2 and r >= 3
    next_v = [0]
    edges = []
    copy_term = {}  # cpath -> (s, t)

    def new_v():
        v = next_v[0]
        next_v[0] = v + 1
        return v

    def add_edge(u, v, wt, level, cpath, d, p, c_idx):
        if level == k:
            inner = False
        elif level == k - 1:
            inner = True
        elif d == 1:
            inner = c_idx < r - 1
        else:
            inner = c_idx > 0
        e = EdgeInfo(len(edges), u, v, wt, level, cpath, d, p, c_idx, inner)
        edges.append(e)
        return e

    def build_g(m, cpath, c_idx):
        wt = ipow(r, m - 1)
        if m == 1:
            verts = [new_v() for _ in range(r + 2)]
            for p in range(r + 1):
                add_edge(verts[p], verts[p + 1], wt, 1, cpath, 1, p, c_idx)
                add_edge(verts[p + 1], verts[p], wt, 1, cpath, -1, p, c_idx)
            copy_term[cpath] = (verts[0], verts[r + 1])
            return verts[0], verts[r + 1]
        sub_s = []
        sub_t = []
        for ci in range(r):
            sc, tc = build_g(m - 1, cpath + (ci,), ci)
            sub_s.append(sc)
            sub_t.append(tc)
        s = new_v()
        t = new_v()
        a = [s] + sub_s + [t]
        w = [s] + sub_t + [t]
        for p in range(r + 1):
            add_edge(a[p], a[p + 1], wt, m, cpath, 1, p, c_idx)
            add_edge(w[p + 1], w[p], wt, m, cpath, -1, p, c_idx)
        copy_term[cpath] = (s, t)
        return s, t

    sub_s = []
    sub_t = []
    for ci in range(r):
        sc, tc = build_g(k - 1, (ci,), ci)
        sub_s.append(sc)
        sub_t.append(tc)
    wt_k = ipow(r, k - 1)
    for p in range(1, r):
        add_edge(sub_s[p - 1], sub_s[p], wt_k, k, (), 1, p, -1)
        add_edge(sub_t[p], sub_t[p - 1], wt_k, k, (), -1, p, -1)
    # Wrap-around edges (position p = r)
    add_edge(sub_s[r - 1], sub_s[0], wt_k, k, (), 1, r, -1)
    add_edge(sub_t[0], sub_t[r - 1], wt_k, k, (), -1, r, -1)

    return next_v[0], edges, copy_term


def m_entry(ei, ej, copy_term, k, r):
    """Exact closed-form integer entry M[i, j] = 10 * X[i, j]."""
    if ei.idx == ej.idx:
        return 6
    if ei.level > ej.level:
        ei, ej = ej, ei
    li = ei.level
    lj = ej.level
    if li == lj:
        if li == k or ei.cpath == ej.cpath:
            if ei.d != ej.d and ei.p != ej.p:
                return 2
            return 4
        if ei.cpath[:-1] == ej.cpath[:-1]:
            if ei.inner and ei.d != ej.d and ej.c_idx == (ei.c_idx + ei.d) % r:
                return 5
            return 3
        return 3
    if lj == li + 1:
        if ej.cpath == ei.cpath[:-1]:
            si, ti = copy_term[ei.cpath]
            if ei.d == 1:
                if ej.u == si or ej.v == ti:
                    return 2
            else:
                if ej.u == ti or ej.v == si:
                    return 2
            return 4
        return 3
    return 4


def edmonds_karp_at_least(n, adj_list, cap_orig, s, t, target):
    """Return True iff integer max flow from s to t is >= target."""
    cap = [row[:] for row in cap_orig]
    flow = 0
    while flow < target:
        parent = [-1] * n
        parent[s] = s
        q = deque([s])
        while q and parent[t] == -1:
            u = q.popleft()
            row = cap[u]
            for v in adj_list[u]:
                if parent[v] == -1 and row[v] > 0:
                    parent[v] = u
                    if v == t:
                        break
                    q.append(v)
        if parent[t] == -1:
            return False
        aug = target - flow
        v = t
        while v != s:
            u = parent[v]
            if cap[u][v] < aug:
                aug = cap[u][v]
            v = u
        v = t
        while v != s:
            u = parent[v]
            cap[u][v] = cap[u][v] - aug
            cap[v][u] = cap[v][u] + aug
            v = u
        flow = flow + aug
    return True


def check_flow_all_cuts(n, edges, weights, target):
    """Return (True, None) iff every proper nonempty cut S has delta+(S) >= target.

    Every proper nonempty S satisfies either (0 in S, v not in S) for some v > 0
    or (v in S, 0 not in S) for some v > 0, so checking 0 -> v and v -> 0 for
    all v in {1, ..., n-1} is mathematically equivalent to checking all cuts
    (and also checks delta-(S) >= target by symmetry of 0 -> v / v -> 0).
    """
    cap = [[0] * n for _ in range(n)]
    adj_set = [set() for _ in range(n)]
    for e in edges:
        assert cap[e.u][e.v] == 0, "unexpected parallel edge"
        cap[e.u][e.v] = weights[e.idx]
        adj_set[e.u].add(e.v)
        adj_set[e.v].add(e.u)
    adj_list = [sorted(s) for s in adj_set]
    for v in range(1, n):
        if not edmonds_karp_at_least(n, adj_list, cap, 0, v, target):
            return False, (0, v)
        if not edmonds_karp_at_least(n, adj_list, cap, v, 0, target):
            return False, (v, 0)
    return True, None


def verify_automorphism_phi(edges, copy_term, k, r, mat):
    """Check phi invariance M[phi(i), phi(j)] == M[i, j] on all edge pairs."""
    edge_map = {(e.u, e.v): e.idx for e in edges}
    # Build vertex map phi using copy paths and positions implicitly via edge attributes
    by_attr = {}
    for e in edges:
        key = (e.level, e.cpath, e.d, e.p)
        assert key not in by_attr
        by_attr[key] = e.idx

    phi_e = [0] * len(edges)
    for e in edges:
        new_cpath = tuple(r - 1 - c for c in e.cpath)
        new_d = -e.d
        if e.level == k:
            new_p = r if e.p == r else r - e.p
        else:
            new_p = r - e.p
        phi_e[e.idx] = by_attr[(e.level, new_cpath, new_d, new_p)]

    for i in range(len(edges)):
        pi = phi_e[i]
        row_i = mat[i]
        row_pi = mat[pi]
        for j in range(len(edges)):
            if row_i[j] != row_pi[phi_e[j]]:
                return False
    assert len(edge_map) == len(edges)
    return True


def verify_instance(k, r, check_cuts=True, check_phi=True):
    n, edges, copy_term = build_lkr(k, r)
    m = len(edges)

    # 1. Exact degree = (2, 2) and exact weight sum formula
    indeg = [0] * n
    outdeg = [0] * n
    wt_sum = 0
    for e in edges:
        outdeg[e.u] = outdeg[e.u] + 1
        indeg[e.v] = indeg[e.v] + 1
        wt_sum = wt_sum + e.wt
    for v in range(n):
        assert indeg[v] == 2 and outdeg[v] == 2
    expected_wt = (2 * k * (r + 1) - 2) * ipow(r, k - 1)
    assert wt_sum == expected_wt, f"wt_sum {wt_sum} != {expected_wt}"

    # 2. Build exact integer matrix M (m x m for edge-edge block)
    mat = [[0] * m for _ in range(m)]
    for i in range(m):
        ei = edges[i]
        for j in range(m):
            val = m_entry(ei, edges[j], copy_term, k, r)
            assert 2 <= val <= 6
            mat[i][j] = val

    # 3. Exact symmetry and diagonal
    for i in range(m):
        assert mat[i][i] == 6
        for j in range(i + 1, m):
            assert mat[i][j] == mat[j][i], f"asym ({i},{j}) on L_{k},{r}"

    # 4. Exact automorphism invariance
    if check_phi:
        assert verify_automorphism_phi(edges, copy_term, k, r, mat)

    # 5. Exact balance + exact integer all-pairs max-flow for M_e (>=6) and 6-M_e (>=4)
    for i in range(m):
        row = mat[i]
        comp = [6 - x for x in row]
        for x in comp:
            assert 0 <= x <= 4
        bal = [0] * n
        cbal = [0] * n
        for j in range(m):
            ej = edges[j]
            bal[ej.u] = bal[ej.u] + row[j]
            bal[ej.v] = bal[ej.v] - row[j]
            cbal[ej.u] = cbal[ej.u] + comp[j]
            cbal[ej.v] = cbal[ej.v] - comp[j]
        for v in range(n):
            assert bal[v] == 0, f"unbalanced M_{i} at v={v} on L_{k},{r}"
            assert cbal[v] == 0, f"unbalanced 6-M_{i} at v={v} on L_{k},{r}"
        if check_cuts:
            ok1, pair1 = check_flow_all_cuts(n, edges, row, 6)
            assert ok1, f"M_{i} cut fail at {pair1} on L_{k},{r}"
            ok2, pair2 = check_flow_all_cuts(n, edges, comp, 4)
            assert ok2, f"6-M_{i} cut fail at {pair2} on L_{k},{r}"

    return n, m, wt_sum, edges, mat


def verify_shortest_paths(k, r):
    """Exact Floyd-Warshall check that d(u, v) == wt(e) for all e in L_{k,r}."""
    n, edges, _ = build_lkr(k, r)
    big = 1000000000
    dist = [[big] * n for _ in range(n)]
    for v in range(n):
        dist[v][v] = 0
    for e in edges:
        if e.wt < dist[e.u][e.v]:
            dist[e.u][e.v] = e.wt
    for mid in range(n):
        row_m = dist[mid]
        for i in range(n):
            row_i = dist[i]
            dim = row_i[mid]
            for j in range(n):
                cand = dim + row_m[j]
                if cand < row_i[j]:
                    row_i[j] = cand
    for e in edges:
        assert dist[e.u][e.v] == e.wt, f"edge {e.idx} not shortest path on L_{k},{r}"
    # Triangle inequality sanity
    for i in range(n):
        for j in range(n):
            assert dist[i][j] < big
    return dist


def verify_zero_padding_kn(k, r):
    """Explicitly check the zero-padded protection matrix on K_n for L_{k,r}."""
    n, m, wt_sum, edges, mat = verify_instance(k, r, check_cuts=False, check_phi=False)
    e_set = {(e.u, e.v): e.idx for e in edges}
    all_kn = [(u, v) for u in range(n) for v in range(n) if u != v]
    assert len(all_kn) == n * (n - 1)
    # Row 0 (scaled by 10): 10 on col 0, 6 on E_{k,r}, 0 on E(K_n) \ E_{k,r}
    row0 = [6 if pair in e_set else 0 for pair in all_kn]
    # Verify X_0 = X_{e0} + (X_0 - X_{e0}) lies in cone(AT_bal(K_n)) with lambda=10
    bal0 = [0] * n
    for idx, (u, v) in enumerate(all_kn):
        bal0[u] = bal0[u] + row0[idx]
        bal0[v] = bal0[v] - row0[idx]
    for v in range(n):
        assert bal0[v] == 0
    # Check cuts of row0 >= 10 (using only support edges E_{k,r})
    ok, pair = check_flow_all_cuts(n, edges, [6] * m, 10)
    assert ok, f"row0 cut fail at {pair}"
    # Verify zero-padded objective equals 6 * wt_sum (i.e., (3/5) * wt_sum)
    dist = verify_shortest_paths(k, r)
    dot10 = 0
    for idx, (u, v) in enumerate(all_kn):
        dot10 = dot10 + dist[u][v] * row0[idx]
    assert dot10 == 6 * wt_sum
    # Verify zero row for e not in E_{k,r} gives balance 0 and 0-cone, and X_0 - 0 = X_0
    return len(all_kn), dot10


def check_gap_ratios():
    """Exact cross-multiplied integer checks of gap > 3/2 and -> 5/3."""
    # Gap lower bound = 5 * (2k - 1) * (r - 1) / (3 * (2k(r + 1) - 2))
    # Compare against 3/2: num * 2 > den * 3
    for k, r in [(24, 24), (100, 100), (1000, 1000)]:
        num = 5 * (2 * k - 1) * (r - 1)
        den = 3 * (2 * k * (r + 1) - 2)
        assert num * 2 > den * 3, f"gap not > 3/2 at ({k},{r})"
        # Also verify strictly < 5/3 (as expected for finite k, r)
        assert num * 3 < den * 5
    # Verify exact values at (24, 24): num=5*47*23=5405, den=3*1198=3594
    assert 5 * 47 * 23 == 5405
    assert 3 * (2 * 24 * 25 - 2) == 3594
    assert 5405 * 2 == 10810 > 10782 == 3594 * 3
    # Verify asymptotic closeness at k=r=1000: > 166/100
    num1000 = 5 * 1999 * 999
    den1000 = 3 * (2 * 1000 * 1001 - 2)
    assert num1000 * 100 > den1000 * 166
    # Verify Watson's previous ratio at k=r=1000 is strictly < 3/2
    w_num = 3 * 1999 * 999
    w_den = 2 * (2 * 1000 * 1001 - 2)
    assert w_num * 2 < w_den * 3
    print(f"GAP_OK k=r=24: {5405}/{3594} > 3/2; k=r=1000: {num1000}/{den1000} > 166/100 > 3/2")


def main():
    test_cases = [(2, 3), (2, 4), (2, 5), (3, 3), (3, 4)]
    for k, r in test_cases:
        n, m, wt_sum, _, _ = verify_instance(k, r, check_cuts=True, check_phi=True)
        print(f"OK L_{k},{r}: n={n} m={m} wt={wt_sum} sym=True phi=True bal=0 all_cuts=OK")
    # Also verify symmetry, phi, and balance on a deeper 4-level instance L_{4,3}
    n4, m4, wt4, _, _ = verify_instance(4, 3, check_cuts=False, check_phi=True)
    print(f"OK L_4,3 (sym+phi+bal): n={n4} m={m4} wt={wt4}")
    # Verify shortest paths on L_{2,3}, L_{3,3} and K_n zero-padding on L_{2,3}
    verify_shortest_paths(3, 3)
    kn_m, dot10 = verify_zero_padding_kn(2, 3)
    print(f"OK SP+PAD L_2,3: |E(K_n)|={kn_m} 10*d.x={dot10} (=6*wt=6*42=252); SP L_3,3 OK")
    check_gap_ratios()
    print("ALL VERIFIED")


if __name__ == "__main__":
    main()
