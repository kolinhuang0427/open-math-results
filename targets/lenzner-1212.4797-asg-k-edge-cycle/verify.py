#!/usr/bin/env python3
"""Pure-stdlib zero-float exact verifier for targets/lenzner-1212.4797-asg-k-edge-cycle/PROOF.md.

Checks:
  1. Exact Sum-ASG and Max-ASG base sequences G_1..G_4 (simple, loopless, connected,
     every vertex owns exactly 1 edge, moves cycle G_1 -> G_2 -> G_3 -> G_4 -> G_1).
  2. Exact universal all-k algebraic inequalities from Lemma 1:
     - Sum-ASG: for all 4 steps, G_0 - e_u disconnected or sum(d_del) - S_0 >= 1;
       and for ALL 4 x 19 = 76 (step, v) pairs, the three integer coefficients
       (c2, c1, c0) of RHS(t) = c2*t^2 + c1*t + c0 (t = k - 2 >= 0) are ALL >= 0!
     - Max-ASG: for all 4 steps, G_0 - e_u disconnected or max(d_del) >= D_0;
       and for ALL 4 x 19 = 76 (step, v) pairs, max_{y != v} d_lb^(v)(y) >= D_0!
  3. Direct end-to-end BFS verification on the ACTUAL constructed graph G^(k)
     for k = 1, 2, 3 (checking simplicity, zero parallel edges, exact ownership k,
     and all representative admissible single-edge swaps of all k owned edges).
"""
from collections import deque

INF = 10**9


def bfs(n: int, adj: list[list[int]] | list[set[int]], s: int) -> list[int]:
    d = [-1] * n
    d[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if d[v] == -1:
                d[v] = d[u] + 1
                q.append(v)
    return d


def make_sum_seq() -> tuple[list[str], list[list[list[int]]], list[tuple[int, int, int]]]:
    names = [
        "a1", "a2", "a3", "a4", "a5",
        "b1", "b2", "b3",
        "c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8",
        "d1", "d2", "d3", "d4",
    ]
    idx = {x: i for i, x in enumerate(names)}

    def state(a1_to: str, b1_to: str) -> list[list[int]]:
        ow: list[list[int]] = [[] for _ in names]
        ow[idx["a5"]] = [idx["a4"]]
        ow[idx["a4"]] = [idx["a3"]]
        ow[idx["a3"]] = [idx["a2"]]
        ow[idx["a2"]] = [idx["a1"]]
        ow[idx["a1"]] = [idx[a1_to]]
        for j in range(2, 9):
            ow[idx[f"c{j}"]] = [idx["c1"]]
        ow[idx["c1"]] = [idx["b1"]]
        for j in range(2, 5):
            ow[idx[f"d{j}"]] = [idx["d1"]]
        ow[idx["d1"]] = [idx["b3"]]
        ow[idx["b3"]] = [idx["b2"]]
        ow[idx["b2"]] = [idx["b1"]]
        ow[idx["b1"]] = [idx[b1_to]]
        return ow

    seq = [state("b1", "d1"), state("c1", "d1"), state("c1", "a4"), state("b1", "a4")]
    moves = [
        (idx["a1"], idx["b1"], idx["c1"]),
        (idx["b1"], idx["d1"], idx["a4"]),
        (idx["a1"], idx["c1"], idx["b1"]),
        (idx["b1"], idx["a4"], idx["d1"]),
    ]
    return names, seq, moves


def make_max_seq() -> tuple[list[str], list[list[list[int]]], list[tuple[int, int, int]]]:
    names = [
        "a1", "a2", "a3", "a4", "a5", "a6",
        "b1", "b2", "b3", "b4",
        "c1",
        "d1", "d2", "d3",
        "e1", "e2", "e3", "e4", "e5", "e6",
    ]
    idx = {x: i for i, x in enumerate(names)}

    def state(a1_to: str, b1_to: str) -> list[list[int]]:
        ow: list[list[int]] = [[] for _ in names]
        for j in range(6, 1, -1):
            ow[idx[f"a{j}"]] = [idx[f"a{j-1}"]]
        ow[idx["a1"]] = [idx[a1_to]]
        for j in range(6, 1, -1):
            ow[idx[f"e{j}"]] = [idx[f"e{j-1}"]]
        ow[idx["e1"]] = [idx["d1"]]
        ow[idx["d3"]] = [idx["d2"]]
        ow[idx["d2"]] = [idx["d1"]]
        ow[idx["d1"]] = [idx["c1"]]
        ow[idx["c1"]] = [idx["b1"]]
        ow[idx["b4"]] = [idx["b3"]]
        ow[idx["b3"]] = [idx["b2"]]
        ow[idx["b2"]] = [idx["b1"]]
        ow[idx["b1"]] = [idx[b1_to]]
        return ow

    seq = [state("e1", "a1"), state("e5", "a1"), state("e5", "a3"), state("e1", "a3")]
    moves = [
        (idx["a1"], idx["e1"], idx["e5"]),
        (idx["b1"], idx["a1"], idx["a3"]),
        (idx["a1"], idx["e5"], idx["e1"]),
        (idx["b1"], idx["a3"], idx["a1"]),
    ]
    return names, seq, moves


def verify_family(label: str, names: list[str], seq: list[list[list[int]]], moves: list[tuple[int, int, int]], mode: str) -> None:
    n0 = len(names)
    assert n0 == 20
    # 1. Verify cycle transitions and base optimality
    for s in range(4):
        ow = seq[s]
        assert all(len(es) == 1 for es in ow)
        u, ov, nv = moves[s]
        assert ow[u] == [ov]
        nxt = [list(es) for es in ow]
        nxt[u] = [nv]
        assert nxt == seq[(s + 1) % 4]

        def g0_dists(target: int) -> list[int] | None:
            adj: list[list[int]] = [[] for _ in range(n0)]
            for x, es in enumerate(ow):
                t = target if x == u else es[0]
                assert x != t and t not in adj[x]
                adj[x].append(t)
                adj[t].append(x)
            d = bfs(n0, adj, u)
            return None if any(x < 0 for x in d) else d

        adj0 = set(ow[u]) | {x for x, es in enumerate(ow) if u in es}
        d_cur = g0_dists(ov)
        d_mv = g0_dists(nv)
        assert d_cur is not None and d_mv is not None
        val_cur = sum(d_cur) if mode == "sum" else max(d_cur)
        val_mv = sum(d_mv) if mode == "sum" else max(d_mv)
        assert val_mv < val_cur, (label, s, val_cur, val_mv)
        for w in range(n0):
            if w == u or w in adj0:
                continue
            dw = g0_dists(w)
            if dw is not None:
                vw = sum(dw) if mode == "sum" else max(dw)
                assert vw >= val_mv, (label, s, names[w], vw, val_mv)

        # 2. Universal all-(k >= 2) algebraic verification of Lemma 1
        adj_del: list[list[int]] = [[] for _ in range(n0)]
        for x, es in enumerate(ow):
            if x == u:
                continue
            t = es[0]
            adj_del[x].append(t)
            adj_del[t].append(x)
        d_del = bfs(n0, adj_del, u)
        del_disc = any(x < 0 for x in d_del)

        if mode == "sum":
            del_gap = "DISCONNECTED" if del_disc else str(sum(d_del) - val_mv)
            if not del_disc:
                assert sum(d_del) - val_mv >= 1
            min_c2 = min_c1 = min_c0 = INF
            for v in range(n0):
                if v == u:
                    continue
                dv = bfs(n0, adj_del, v)
                if del_disc and dv[u] < 0:
                    # Wait: u connects to v via w', so G'' is connected iff every vertex is reachable from u or v in G_0 - e_u!
                    if any(d_del[y] < 0 and dv[y] < 0 for y in range(n0)):
                        continue
                elif del_disc and any(d_del[y] < 0 and dv[y] < 0 for y in range(n0)):
                    continue
                d_lb = []
                for y in range(n0):
                    p1 = INF if d_del[y] < 0 else d_del[y]
                    p2 = INF if dv[y] < 0 else 2 + dv[y]
                    val = min(p1, p2)
                    assert val < INF, (label, s + 1, names[v], names[y])
                    d_lb.append(val)
                A = sum(d_lb[y] - d_mv[y] for y in range(n0) if y != v)
                B = d_lb[v] - d_mv[v]
                C = d_mv[v]
                # RHS(t) = 2(A+B) t^2 + (7A+5B-2C) t + (6A+B-5C) for t = k - 2 >= 0
                c2 = 2 * (A + B)
                c1 = 7 * A + 5 * B - 2 * C
                c0 = 6 * A + B - 5 * C
                min_c2 = min(min_c2, c2)
                min_c1 = min(min_c1, c1)
                min_c0 = min(min_c0, c0)
                assert c2 >= 0 and c1 >= 0 and c0 >= 0, (label, s + 1, names[v], A, B, C, c2, c1, c0)
                for kk in (2, 3, 4, 10):
                    sk = 2 * kk + 1
                    Mk = 1 + (kk - 1) * sk
                    tk = kk - 2
                    assert Mk * A + (1 + tk * sk) * B - sk * C == c2 * tk * tk + c1 * tk + c0
            print(
                f"  PASS {label} step {s+1} ({names[u]}: {names[ov]}->{names[nv]}, "
                f"{val_cur}->{val_mv}, del_gap={del_gap}): min (c2,c1,c0)=({min_c2},{min_c1},{min_c0})"
            )
        else:
            del_max = "DISCONNECTED" if del_disc else str(max(d_del))
            if not del_disc:
                assert max(d_del) >= val_mv
            min_mx_other = INF
            for v in range(n0):
                if v == u:
                    continue
                dv = bfs(n0, adj_del, v)
                if any(d_del[y] < 0 and dv[y] < 0 for y in range(n0)):
                    continue
                mx_other = max(
                    min(INF if d_del[y] < 0 else d_del[y], INF if dv[y] < 0 else 2 + dv[y])
                    for y in range(n0)
                    if y != v
                )
                min_mx_other = min(min_mx_other, mx_other)
                assert mx_other >= val_mv, (label, s + 1, names[v], mx_other, val_mv)
            print(
                f"  PASS {label} step {s+1} ({names[u]}: {names[ov]}->{names[nv]}, "
                f"{val_cur}->{val_mv}, del_max={del_max}): min max_lb={min_mx_other} >= {val_mv}"
            )

    # 3. Direct end-to-end BFS verification on ACTUAL constructed graph G^(k) for k = 1, 2, 3!
    for k in (1, 2, 3):
        sz = 2 * k + 1
        N = n0 * (1 + (k - 1) * sz)
        for s in range(4):
            ow0 = seq[s]
            u, ov, nv = moves[s]
            owned: list[list[int]] = [list(es) for es in ow0]
            for v in range(n0):
                for j in range(k - 1):
                    base = len(owned)
                    for r in range(sz):
                        owned.append([base + (r + t) % sz for t in range(1, k + 1)])
                    owned[v].append(base)
            assert len(owned) == N
            assert all(len(es) == k for es in owned)
            adjG: list[set[int]] = [set() for _ in range(N)]
            for x, es in enumerate(owned):
                for y in es:
                    assert x != y and y not in adjG[x]
                    adjG[x].add(y)
                    adjG[y].add(x)
            assert all(x >= 0 for x in bfs(N, adjG, 0))
            # Check exact swap optimality over ALL k owned edges and ALL representative targets
            # (every vertex in V_0, plus h_{v,j,0} and h_{v,j,1} in every attached clique C_{v,j})
            reps = list(range(n0))
            for v in range(n0):
                for j in range(k - 1):
                    base = n0 + (v * (k - 1) + j) * sz
                    reps.append(base)
                    reps.append(base + 1)

            def g_cost(ov_x: int, nv_x: int) -> int:
                adjG[u].remove(ov_x)
                adjG[ov_x].remove(u)
                adjG[u].add(nv_x)
                adjG[nv_x].add(u)
                d = bfs(N, adjG, u)
                adjG[u].remove(nv_x)
                adjG[nv_x].remove(u)
                adjG[u].add(ov_x)
                adjG[ov_x].add(u)
                if any(x < 0 for x in d):
                    return INF
                return sum(d) if mode == "sum" else max(d)

            d0_cur = bfs(N, adjG, u)
            cur_g = sum(d0_cur) if mode == "sum" else max(d0_cur)
            mv_g = g_cost(ov, nv)
            assert mv_g < cur_g
            # Check identities (1) and (2) explicitly
            if mode == "sum":
                M = 1 + (k - 1) * sz
                K0 = n0 * (k - 1) * (4 * k + 1)
                d_base = bfs(n0, [{es[0]} | {x for x, e2 in enumerate(ow0) if v in e2} for v, es in enumerate(ow0)], u)
                assert cur_g == M * sum(d_base) + K0
            for ov_x in owned[u]:
                for nv_x in reps:
                    if nv_x == u or nv_x in adjG[u]:
                        continue
                    assert g_cost(ov_x, nv_x) >= mv_g
        print(f"  PASS {label} actual G^(k={k}) (N={N}, all {k}-owned, simple, connected, all swaps verified)")


def main() -> None:
    s_names, s_seq, s_moves = make_sum_seq()
    m_names, m_seq, m_moves = make_max_seq()
    verify_family("Sum-ASG", s_names, s_seq, s_moves, "sum")
    verify_family("Max-ASG", m_names, m_seq, m_moves, "max")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
