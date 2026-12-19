"""Independent zero-float & CP-SAT verifier for targets/ms-1110.4077-listham-fvs/PROOF.md.

Written strictly from primary source (arXiv:1110.4077v3) and PROOF.md before reading verify.py.
Uses only Python stdlib int + ortools CP-SAT (zero floats, zero /, zero reduction assumptions).
"""

from collections import deque
from itertools import product
from ortools.sat.python import cp_model


def build_listham_reduction(r: int, N: int, edges0: list[tuple[tuple[int, int], tuple[int, int]]]):
    assert r >= 2 and N >= 2
    e0 = set()
    for (i1, u1), (i2, u2) in edges0:
        assert 0 <= i1 < r and 0 <= i2 < r and i1 != i2
        assert 0 <= u1 < N and 0 <= u2 < N
        a, b = ((i1, u1), (i2, u2)) if i1 < i2 else ((i2, u2), (i1, u1))
        e0.add((a, b))

    pairs = [(i, j) for i in range(r) for j in range(i + 1, r)]
    M = len(pairs)
    D1 = N * N + 2 * N + 9
    D2A = N + 1
    D2B = N * N + 1

    nxt = 0
    hubs = set()
    lists = {}  # v -> set of ints

    def new_v(is_hub: bool):
        nonlocal nxt
        v = nxt
        nxt += 1
        lists[v] = set()
        if is_hub:
            hubs.add(v)
        return v

    def add_range(v, lo, hi):
        lists[v].update(range(lo, hi + 1))

    edges = set()
    def add_e(u, v):
        assert u != v
        edges.add((u, v) if u < v else (v, u))

    def make_path(length: int):
        vs = [new_v(False) for _ in range(length)]
        for k in range(length - 1):
            add_e(vs[k], vs[k + 1])
        return vs

    # 6M forest paths
    C, Cp, R, Rp, P, Pp = {}, {}, {}, {}, {}, {}
    for e in pairs:
        C[e] = make_path(N)
        Cp[e] = make_path(N)
        R[e] = make_path(N)
        Rp[e] = make_path(N)
        P[e] = make_path(N * N)
        Pp[e] = make_path(N * N)

    # Phase 1
    h_b = [new_v(True) for _ in range(M + 1)]
    for t in range(M + 1):
        lists[h_b[t]].add(1 + t * D1)

    p1_hubs = {}
    for t, e in enumerate(pairs):
        i, j = e
        Be = 1 + t * D1
        se, ue = h_b[t], h_b[t + 1]
        me = new_v(True)
        ze = new_v(True)
        we = new_v(True)
        y1 = new_v(True)
        y2 = new_v(True)
        p1_hubs[e] = (se, me, ze, we, y1, y2, ue)

        # 1. C_e
        for k in range(N):
            add_e(se, C[e][k])
            add_range(C[e][k], Be + 1, Be + N)
        add_e(C[e][0], me)
        add_range(me, Be + 2, Be + N + 1)

        # 2. P_e
        add_e(me, P[e][0])
        for v in P[e]:
            add_range(v, Be + 3, Be + N * N + 2)
        for c in range(N):
            add_e(P[e][N * c], ze)
            lists[ze].add(Be + 4 + (N + 1) * c)

        # 3. R_e
        for b in range(N):
            add_e(ze, R[e][b])
            add_range(R[e][b], Be + 5, Be + N * N + N + 3)
        add_e(R[e][0], we)
        for b in range(N):
            for c in range(N):
                if ((i, b), (j, c)) in e0:
                    lists[we].add(Be + 6 + (N + 1) * c + b)

        # 4. R'_e
        add_e(we, Rp[e][0])
        for k in range(N):
            add_e(Rp[e][k], y1)
            add_range(Rp[e][k], Be + 7, Be + N * N + 2 * N + 4)
        for c in range(N):
            lists[y1].add(Be + N + 7 + (N + 1) * c)

        # 5. C'_e
        add_e(y1, Cp[e][0])
        for k in range(N):
            add_e(Cp[e][k], y2)
            add_range(Cp[e][k], Be + N + 8, Be + N * N + 2 * N + 5)
        for c in range(N):
            lists[y2].add(Be + 2 * N + 8 + N * c)

        # 6. P'_e
        add_e(y2, Pp[e][0])
        for k in range(N * N):
            add_e(Pp[e][k], ue)
            add_range(Pp[e][k], Be + 2 * N + 9, Be + N * N + 2 * N + 8)

    # Phase 2A
    alpha_cur = h_b[M]
    T_cur = 1 + M * D1
    p2a_hubs = {}
    for i in range(r):
        inc = []
        for e in pairs:
            if e[0] == i:
                inc.append((e, 0, R[e], Rp[e]))
            elif e[1] == i:
                inc.append((e, 1, C[e], Cp[e]))
        assert len(inc) == r - 1
        for q in range(r - 1):
            qp = (q + 1) % (r - 1)
            AL = inc[q][2]
            ARp = inc[qp][3]
            alpha, T = alpha_cur, T_cur
            mu = new_v(True)
            beta = new_v(True)
            p2a_hubs[(i, q)] = (alpha, mu, beta, AL, ARp)
            add_range(mu, T + 1, T + N)
            lists[beta].add(T + N + 1)
            for a in AL:
                add_e(alpha, a)
                add_range(a, T + 1, T + N - 1)
            add_e(AL[N - 1], mu)
            add_e(alpha, mu)
            for ap in ARp:
                add_e(mu, ap)
                add_range(ap, T + 2, T + N)
            add_e(ARp[N - 1], beta)
            add_e(mu, beta)
            alpha_cur = beta
            T_cur = T + D2A

    # Phase 2B
    p2b_hubs = {}
    for e in pairs:
        gamma, T = alpha_cur, T_cur
        nu = new_v(True)
        delta = new_v(True)
        p2b_hubs[e] = (gamma, nu, delta)
        add_range(nu, T + 1, T + N * N)
        lists[delta].add(T + N * N + 1)
        for c in range(N):
            if N * c + 1 < N * N:
                add_e(gamma, P[e][N * c + 1])
        add_e(P[e][N * N - 1], nu)
        for c in range(1, N):
            add_e(nu, Pp[e][N * N - N * c])
        add_e(Pp[e][N * N - 1], delta)
        add_e(nu, delta)
        for v in P[e]:
            add_range(v, T + 1, T + N * N - 1)
        for v in Pp[e]:
            add_range(v, T + 2, T + N * N)
        alpha_cur = delta
        T_cur = T + D2B

    assert T_cur == nxt == M * (2 * N * N + 4 * N + 12) + 1
    assert len(hubs) == 12 * M + 1

    # Verify H - S is strictly a disjoint union of 6M induced simple paths!
    forest = set(range(nxt)) - hubs
    fadj = {v: [] for v in forest}
    for u, v in edges:
        if u in forest and v in forest:
            fadj[u].append(v)
            fadj[v].append(u)
    assert all(len(nbs) <= 2 for nbs in fadj.values())
    seen = set()
    comps = 0
    for start in sorted(forest):
        if start in seen:
            continue
        comps += 1
        dq = deque([start])
        seen.add(start)
        cnt_v = 0
        cnt_e2 = 0
        while dq:
            u = dq.popleft()
            cnt_v += 1
            cnt_e2 += len(fadj[u])
            for w in fadj[u]:
                if w not in seen:
                    seen.add(w)
                    dq.append(w)
        assert cnt_e2 == 2 * (cnt_v - 1)
    assert comps == 6 * M

    meta = (pairs, C, Cp, R, Rp, P, Pp, h_b, p1_hubs, p2a_hubs, p2b_hubs, e0)
    return nxt, edges, lists, hubs, meta


def verify_completeness_path(n_v, edges, lists, meta, clique_a):
    pairs, C, Cp, R, Rp, P, Pp, h_b, p1_hubs, p2a_hubs, p2b_hubs, e0 = meta
    r = len(clique_a)
    N = len(C[pairs[0]])
    path = [h_b[0]]
    for e in pairs:
        i, j = e
        b, c = clique_a[i], clique_a[j]
        se, me, ze, we, y1, y2, ue = p1_hubs[e]
        path.extend(C[e][k] for k in range(c, -1, -1))
        path.append(me)
        path.extend(P[e][k] for k in range(0, N * c + 1))
        path.append(ze)
        path.extend(R[e][k] for k in range(b, -1, -1))
        path.append(we)
        path.extend(Rp[e][k] for k in range(0, N - b))
        path.append(y1)
        path.extend(Cp[e][k] for k in range(0, N - c))
        path.append(y2)
        path.extend(Pp[e][k] for k in range(0, N * N - N * c))
        path.append(ue)
    for i in range(r):
        a = clique_a[i]
        for q in range(r - 1):
            alpha, mu, beta, AL, ARp = p2a_hubs[(i, q)]
            if a < N - 1:
                path.extend(AL[k] for k in range(a + 1, N))
            path.append(mu)
            if a > 0:
                path.extend(ARp[k] for k in range(N - a, N))
            path.append(beta)
    for e in pairs:
        c = clique_a[e[1]]
        gamma, nu, delta = p2b_hubs[e]
        path.extend(P[e][k] for k in range(N * c + 1, N * N))
        path.append(nu)
        if c > 0:
            path.extend(Pp[e][k] for k in range(N * N - N * c, N * N))
        path.append(delta)

    assert len(path) == n_v and len(set(path)) == n_v
    for t, v in enumerate(path, start=1):
        assert t in lists[v], f"pos {t} not in L({v})"
    for u, v in zip(path, path[1:]):
        assert (min(u, v), max(u, v)) in edges, f"missing edge {(u, v)}"


def cpsat_listham(n_v, edges, lists):
    """Zero-assumption exact CP-SAT solver for List Hamilton Path via position-indexed variables."""
    # Exact variable pos[v] in L(v) + AddAllDifferent + edge adjacency for every t -> t+1
    # Faster exact formulation: Bool var x[v, t] for t in L(v)!
    model = cp_model.CpModel()
    x = {}
    by_t = [[] for _ in range(n_v + 1)]
    for v in range(n_v):
        vs = []
        for t in sorted(lists[v]):
            b = model.NewBoolVar(f"x_{v}_{t}")
            x[(v, t)] = b
            vs.append(b)
            by_t[t].append((v, b))
        if not vs:
            return False
        model.Add(sum(vs) == 1)
    for t in range(1, n_v + 1):
        if not by_t[t]:
            return False
        model.Add(sum(b for _, b in by_t[t]) == 1)
    adj = [set() for _ in range(n_v)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for t in range(1, n_v):
        for v, bv in by_t[t]:
            nbr_bs = [x[(w, t + 1)] for w in adj[v] if (w, t + 1) in x]
            model.Add(sum(nbr_bs) >= bv)
    solver = cp_model.CpSolver()
    st = solver.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    if st == cp_model.INFEASIBLE:
        return False
    path = [None] * n_v
    for t in range(1, n_v + 1):
        vs = [v for v, b in by_t[t] if solver.Value(b) == 1]
        assert len(vs) == 1
        path[t - 1] = vs[0]
    assert len(set(path)) == n_v
    for t, v in enumerate(path, start=1):
        assert t in lists[v]
    for u, v in zip(path, path[1:]):
        assert (min(u, v), max(u, v)) in edges
    return True


def has_mc(r, N, e0):
    for tup in product(range(N), repeat=r):
        if all(((i, tup[i]), (j, tup[j])) in e0 for i in range(r) for j in range(i + 1, r)):
            return tup
    return None


def main():
    cases = [
        ("r2_N2_NO", 2, 2, []),
        ("r2_N2_YES_00", 2, 2, [((0, 0), (1, 0))]),
        ("r2_N2_YES_10", 2, 2, [((0, 1), (1, 0))]),
        ("r2_N3_NO", 2, 3, []),
        ("r2_N3_YES_21", 2, 3, [((0, 2), (1, 1))]),
        ("r3_N2_NO_empty", 3, 2, []),
        ("r3_N2_NO_C6", 3, 2, [
            ((0, 0), (1, 0)), ((1, 0), (2, 1)), ((0, 1), (2, 1)),
            ((0, 1), (1, 1)), ((1, 1), (2, 0)), ((0, 0), (2, 0)),
        ]),
        ("r3_N2_NO_miss1", 3, 2, [((0, 0), (1, 1)), ((1, 1), (2, 0))]),
        ("r3_N2_YES_010", 3, 2, [((0, 0), (1, 1)), ((1, 1), (2, 0)), ((0, 0), (2, 0))]),
        ("r3_N2_YES_111", 3, 2, [((0, 1), (1, 1)), ((1, 1), (2, 1)), ((0, 1), (2, 1))]),
        ("r3_N3_NO_dense", 3, 3, [
            ((0, 0), (1, 0)), ((0, 0), (1, 1)), ((0, 1), (1, 2)),
            ((1, 0), (2, 1)), ((1, 1), (2, 2)), ((1, 2), (2, 0)),
            ((0, 0), (2, 0)), ((0, 1), (2, 1)), ((0, 2), (2, 2)),
        ]),
        ("r3_N3_YES_021", 3, 3, [((0, 0), (1, 2)), ((1, 2), (2, 1)), ((0, 0), (2, 1))]),
    ]
    for name, r, N, es in cases:
        nv, edges, lists, hubs, meta = build_listham_reduction(r, N, es)
        clq = has_mc(r, N, meta[-1])
        if clq is not None:
            verify_completeness_path(nv, edges, lists, meta, clq)
        got = cpsat_listham(nv, edges, lists)
        assert got == (clq is not None), f"{name}: got={got}, clq={clq}"
        print(f"  CP-SAT exact {name} (|V|={nv}, |S|={len(hubs)}): {'YES' if got else 'NO'} PASS")
    # Completeness r=4, N=3
    e4 = [((i, i % 3), (j, j % 3)) for i in range(4) for j in range(i + 1, 4)]
    nv4, edges4, lists4, hubs4, meta4 = build_listham_reduction(4, 3, e4)
    verify_completeness_path(nv4, edges4, lists4, meta4, (0, 1, 2, 0))
    print(f"  Completeness r=4, N=3 (|V|={nv4}, |S|={len(hubs4)}): PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
