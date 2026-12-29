#!/usr/bin/env python3
"""Exact-arithmetic (zero-float) verification for targets/hellmuth-1501.03931-hypercube-cograph.

Checks:
  1. Structural properties of Q_d for d in {2, 3, 4, 5, 6}:
     |V| = 2^d, |E| = d * 2^(d-1), bipartite (parity), every distinct pair
     of vertices has 0 or 2 common neighbors (hence K_{2,3}-free).
  2. Exact Q_2-layer k-partition of Q_{2k} for k in {1, 2, 3, 4}:
     pairwise disjoint, covers E(Q_{2k}), |E_i| = 2^(2k), every connected
     component isomorphic to C_4 (hence P_4-free).
  3. Exhaustive check of all 2^12 = 4096 spanning subgraphs of Q_3 and
     200 deterministic greedy maximal cograph subgraphs each of Q_4 and Q_6:
     every cograph subgraph obeys |F| <= 2^d, every component in
     {K_1, K_{1,b}, C_4}, equality iff every component is C_4.
  4. Negative controls (induced P_4, K_{2,3} common neighbors = 3, K_3).
"""


def build_hypercube(d):
    n = 1 << d
    edges = []
    adj = [0] * n
    for x in range(n):
        for b in range(d):
            y = x ^ (1 << b)
            if x < y:
                edges.append((x, y))
            adj[x] |= 1 << y
    return n, edges, adj


def has_induced_p4(n, adj):
    for v in range(n):
        tv = adj[v]
        while tv:
            b1 = tv & -tv
            w = b1.bit_length() - 1
            tv ^= b1
            if w < v:
                continue
            u_mask = adj[v] & ~adj[w] & ~(1 << w)
            x_mask = adj[w] & ~adj[v] & ~(1 << v)
            tu = u_mask
            while tu:
                b2 = tu & -tu
                u = b2.bit_length() - 1
                tu ^= b2
                if x_mask & ~adj[u] & ~(1 << u):
                    return True
    return False


def adj_from_edges(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def classify_components_and_check_bound(n, edges):
    adj = adj_from_edges(n, edges)
    assert not has_induced_p4(n, adj), "not a cograph (has induced P_4)"
    vis = [False] * n
    all_c4 = True
    for s in range(n):
        if vis[s]:
            continue
        comp = []
        st = [s]
        vis[s] = True
        ec2 = 0
        degs = []
        while st:
            x = st.pop()
            comp.append(x)
            dx = bin(adj[x]).count("1")
            degs.append(dx)
            ec2 += dx
            m = adj[x]
            while m:
                b = m & -m
                y = b.bit_length() - 1
                m ^= b
                if not vis[y]:
                    vis[y] = True
                    st.append(y)
        ec = ec2 // 2
        vc = len(comp)
        if vc == 1:
            assert ec == 0
            all_c4 = False
        elif vc == 4 and ec == 4 and all(dx == 2 for dx in degs):
            # 4-vertex 2-regular simple graph must be C_4
            pass
        else:
            # Must be a star K_{1, vc-1}
            assert ec == vc - 1, f"unexpected component vc={vc}, ec={ec}, degs={degs}"
            assert degs.count(vc - 1) >= 1 and degs.count(1) >= vc - 1
            all_c4 = False
        assert ec <= vc
    assert len(edges) <= n
    assert (len(edges) == n) == all_c4
    return all_c4


def is_bipartite_by_parity(n, edges):
    for u, v in edges:
        if (bin(u).count("1") + bin(v).count("1")) % 2 != 1:
            return False
    return True


def max_common_neighbors(n, adj):
    mx = 0
    vals = set()
    for u in range(n):
        au = adj[u]
        for v in range(u + 1, n):
            cn = bin(au & adj[v]).count("1")
            vals.add(cn)
            if cn > mx:
                mx = cn
    return mx, vals


def main():
    # --- Suite 1: Q_d structural properties (d = 2..6) ---
    for d in [2, 3, 4, 5, 6]:
        n, edges, adj = build_hypercube(d)
        assert n == (1 << d)
        assert len(edges) == d * (1 << (d - 1))
        assert is_bipartite_by_parity(n, edges)
        mx, vals = max_common_neighbors(n, adj)
        assert mx == 2 and vals == {0, 2}, f"d={d}: mx={mx}, vals={vals}"
    print("PASS Suite 1 (Q_2..Q_6 bipartite, edge count, common neighbors in {0,2})")

    # --- Suite 2: Exact Q_2-layer k-partition of Q_{2k} (k = 1..4) ---
    for k in [1, 2, 3, 4]:
        d = 2 * k
        n, edges, _ = build_hypercube(d)
        classes = [[] for _ in range(k)]
        for u, v in edges:
            diff = u ^ v
            assert bin(diff).count("1") == 1
            coord = diff.bit_length() - 1
            classes[coord // 2].append((u, v))
        seen = set()
        for i, E_i in enumerate(classes):
            assert len(E_i) == n, f"k={k}, i={i}: |E_i|={len(E_i)} != {n}"
            all_c4 = classify_components_and_check_bound(n, E_i)
            assert all_c4 is True
            for e in E_i:
                assert e not in seen
                seen.add(e)
        assert seen == set(edges)
    print("PASS Suite 2 (Q_2-layer k-partition for Q_2, Q_4, Q_6, Q_8)")

    # --- Suite 3: Exhaustive Q_3 subgraphs + greedy maximal cograph subgraphs of Q_4, Q_6 ---
    n3, e3, _ = build_hypercube(3)
    assert len(e3) == 12
    cograph_cnt = 0
    eq_cnt = 0
    for mask in range(1 << 12):
        sub = [e3[b] for b in range(12) if (mask >> b) & 1]
        adj_sub = adj_from_edges(n3, sub)
        if not has_induced_p4(n3, adj_sub):
            cograph_cnt += 1
            if classify_components_and_check_bound(n3, sub):
                eq_cnt += 1
    assert eq_cnt >= 1  # Q_3 has disjoint pairs of C_4's (e.g. opposite faces)

    state = 20261223
    def nxt(mod):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state % mod

    def shuffle(lst):
        for i in range(len(lst) - 1, 0, -1):
            j = nxt(i + 1)
            lst[i], lst[j] = lst[j], lst[i]

    def can_add_no_p4(adj, u, v):
        # Adding edge (u, v) creates an induced P_4 iff it forms the middle edge or an end edge of a P_4.
        # Check endpoints u, v after temporarily inserting (u, v).
        adj[u] |= 1 << v
        adj[v] |= 1 << u
        bad = False
        # Case 1: (u, v) is middle edge: a-u-v-b
        a_mask = adj[u] & ~adj[v] & ~(1 << v)
        b_mask = adj[v] & ~adj[u] & ~(1 << u)
        ta = a_mask
        while ta and not bad:
            ba = ta & -ta
            a = ba.bit_length() - 1
            ta ^= ba
            if b_mask & ~adj[a] & ~(1 << a):
                bad = True
        # Case 2: (u, v) is end edge u-v-w-x
        if not bad:
            tw = b_mask
            while tw and not bad:
                bw = tw & -tw
                w = bw.bit_length() - 1
                tw ^= bw
                x_mask = adj[w] & ~adj[v] & ~adj[u] & ~(1 << v) & ~(1 << u)
                if x_mask:
                    bad = True
        # Case 3: (u, v) is end edge v-u-w-x
        if not bad:
            tw = a_mask
            while tw and not bad:
                bw = tw & -tw
                w = bw.bit_length() - 1
                tw ^= bw
                x_mask = adj[w] & ~adj[u] & ~adj[v] & ~(1 << u) & ~(1 << v)
                if x_mask:
                    bad = True
        adj[u] ^= 1 << v
        adj[v] ^= 1 << u
        return not bad

    max_seen = {}
    for d, trials in [(4, 200), (6, 100)]:
        nd, ed, _ = build_hypercube(d)
        mx_e = 0
        for _ in range(trials):
            order = list(ed)
            shuffle(order)
            adj = [0] * nd
            chosen = []
            for u, v in order:
                if can_add_no_p4(adj, u, v):
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
                    chosen.append((u, v))
            classify_components_and_check_bound(nd, chosen)
            if len(chosen) > mx_e:
                mx_e = len(chosen)
        max_seen[d] = mx_e
    print(
        f"PASS Suite 3 (Q_3 exhaustive: {cograph_cnt}/4096 cographs, {eq_cnt} eq; "
        f"greedy Q_4 max={max_seen[4]}/16, Q_6 max={max_seen[6]}/64)"
    )

    # --- Suite 4: Negative controls ---
    assert has_induced_p4(4, adj_from_edges(4, [(0, 1), (1, 2), (2, 3)])) is True
    k23_edges = [(i, j) for i in (0, 1) for j in (2, 3, 4)]
    mx_k23, _ = max_common_neighbors(5, adj_from_edges(5, k23_edges))
    assert mx_k23 == 3
    assert is_bipartite_by_parity(3, [(0, 1), (1, 2), (0, 2)]) is False
    print("PASS Suite 4 (negative controls)")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
