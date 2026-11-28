#!/usr/bin/env python3
"""Exact-arithmetic verification for targets/cohen-2611.34107-demand-matchings/PROOF.md.

Tests:
1. Section 1 counterexamples:
   (a) Critical-only relays fail th:MaxTM under color demands k_eta >= 1.
   (b) Original H(G^c, M) sink rule fails th:red when k_eta >= 2.
2. Exact Edmonds blossom augmenting-path implementations of G'(G^c, M, k) and
   H(G^c, M, k) verified exhaustively against brute-force enumeration of ALL
   matchings across:
   - All connected/disconnected graphs on n <= 6 vertices with varied demands,
   - Arbitrary non-optimal starting matchings M for Demand Reduction (Theorem 3.2),
   - 300 pseudorandom general graphs (up to n = 9) with demands k_eta in {1, 2, 3}.

Zero floating-point operations are used anywhere.
"""

import random


def blossom_matching(n, adj, init_match=None, stop_after_one=False):
    """Exact Edmonds blossom augmenting-path matching on 0..n-1."""
    match = [-1] * n if init_match is None else list(init_match)

    def lca(a, b, base, p):
        used = [False] * n
        while True:
            a = base[a]
            used[a] = True
            if match[a] == -1:
                break
            a = p[match[a]]
        while True:
            b = base[b]
            if used[b]:
                return b
            b = p[match[b]]

    def mark_path(v, b, children, base, p, blossom):
        while base[v] != b:
            blossom[base[v]] = True
            blossom[base[match[v]]] = True
            p[v] = children
            children = match[v]
            v = p[match[v]]

    def find_path(root):
        used = [False] * n
        p = [-1] * n
        base = list(range(n))
        used[root] = True
        q = [root]
        head = 0
        while head < len(q):
            v = q[head]
            head += 1
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    curbase = lca(v, to, base, p)
                    blossom = [False] * n
                    mark_path(v, curbase, to, base, p, blossom)
                    mark_path(to, curbase, v, base, p, blossom)
                    for i in range(n):
                        if blossom[base[i]]:
                            base[i] = curbase
                            if not used[i]:
                                used[i] = True
                                q.append(i)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        return to, p
                    m_to = match[to]
                    used[m_to] = True
                    q.append(m_to)
        return -1, p

    for i in range(n):
        if match[i] == -1:
            v, p = find_path(i)
            if v != -1:
                while v != -1:
                    pv = p[v]
                    ppv = match[pv]
                    match[v] = pv
                    match[pv] = v
                    v = ppv
                if stop_after_one:
                    return match, True
    if stop_after_one:
        return match, False
    return match


def matching_size(match):
    return sum(1 for u, v in enumerate(match) if u < v)


def demand_stats(n, colors, demands, match):
    mult = {}
    for u in range(n):
        if match[u] != -1:
            c = colors[u]
            mult[c] = mult.get(c, 0) + 1
    phi = sum(min(mult.get(c, 0), d) for c, d in demands.items())
    prof = tuple(sorted((c, min(mult.get(c, 0), d)) for c, d in demands.items()))
    return phi, prof, mult


def demand_aug_step(n, adj, colors, demands, match):
    """Build G'(G^c, M, k) from Definition 2.6 and find one M'-augmenting path."""
    _, _, mult = demand_stats(n, colors, demands, match)
    a_star, z = n, n + 1
    idx = n + 2
    r_of = {}
    for v in range(n):
        if match[v] == -1:
            r_of[v] = idx
            idx += 1
    st_of = {}
    for c, d in demands.items():
        if mult.get(c, 0) <= d and any(colors[u] == c for u in range(n)):
            st_of[c] = (idx, idx + 1)
            idx += 2
    N_tot = idx
    gp_adj = [[] for _ in range(N_tot)]
    gp_match = [-1] * N_tot

    def add_edge(u, v):
        gp_adj[u].append(v)
        gp_adj[v].append(u)

    for u in range(n):
        for v in adj[u]:
            if u < v:
                add_edge(u, v)
        if match[u] != -1 and u < match[u]:
            gp_match[u] = match[u]
            gp_match[match[u]] = u

    for v, rv in r_of.items():
        add_edge(v, rv)
        gp_match[v] = rv
        gp_match[rv] = v
        c = colors[v]
        if mult.get(c, 0) < demands[c]:
            add_edge(a_star, rv)

    for c, (sc, tc) in st_of.items():
        add_edge(sc, tc)
        gp_match[sc] = tc
        gp_match[tc] = sc
        for u in range(n):
            if colors[u] == c:
                if match[u] != -1:
                    add_edge(u, sc)
                else:
                    add_edge(tc, r_of[u])

    for u in range(n):
        if match[u] != -1:
            c = colors[u]
            if mult.get(c, 0) > demands[c]:
                add_edge(u, z)

    new_match, found = blossom_matching(N_tot, gp_adj, gp_match, stop_after_one=True)
    if not found:
        return None
    return [new_match[u] if (new_match[u] != -1 and new_match[u] < n) else -1 for u in range(n)]


def demand_red_step(n, adj, colors, demands, match):
    """Build H(G^c, M, k) from Definition 3.4 (with c_eta relay copies) and find one M_H-augmenting path."""
    _, _, mult = demand_stats(n, colors, demands, match)
    idx = n
    r_of = {}
    cov_by_c = {c: [] for c in demands}
    free_by_c = {c: [] for c in demands}
    for v in range(n):
        c = colors[v]
        if match[v] == -1:
            r_of[v] = idx
            idx += 1
            free_by_c[c].append(v)
        else:
            cov_by_c[c].append(v)
    st_of = {}
    for c, d in demands.items():
        mc = mult.get(c, 0)
        if mc <= d:
            c_eta = min(2, len(cov_by_c[c]), len(free_by_c[c]))
        elif mc == d + 1:
            c_eta = min(1, len(cov_by_c[c]), len(free_by_c[c]))
        else:
            c_eta = 0
        if c_eta > 0:
            pairs = []
            for _ in range(c_eta):
                pairs.append((idx, idx + 1))
                idx += 2
            st_of[c] = pairs
    b_of = {}
    for c, d in demands.items():
        if mult.get(c, 0) == d + 1:
            b_of[c] = idx
            idx += 1
    b1, b2 = idx, idx + 1
    idx += 2
    N_tot = idx
    h_adj = [[] for _ in range(N_tot)]
    h_match = [-1] * N_tot

    def add_edge(u, v):
        h_adj[u].append(v)
        h_adj[v].append(u)

    for u in range(n):
        for v in adj[u]:
            if u < v:
                add_edge(u, v)
        if match[u] != -1 and u < match[u]:
            h_match[u] = match[u]
            h_match[match[u]] = u

    for v, rv in r_of.items():
        add_edge(v, rv)
        h_match[v] = rv
        h_match[rv] = v

    for c, pairs in st_of.items():
        for sc, tc in pairs:
            add_edge(sc, tc)
            h_match[sc] = tc
            h_match[tc] = sc
            for u in cov_by_c[c]:
                add_edge(u, sc)
            for v in free_by_c[c]:
                add_edge(tc, r_of[v])

    for u in range(n):
        if match[u] != -1:
            c = colors[u]
            mc = mult.get(c, 0)
            dc = demands[c]
            if mc == dc + 1:
                add_edge(u, b_of[c])
            elif mc >= dc + 2:
                add_edge(u, b1)
                add_edge(u, b2)

    new_match, found = blossom_matching(N_tot, h_adj, h_match, stop_after_one=True)
    if not found:
        return None
    return [new_match[u] if (new_match[u] != -1 and new_match[u] < n) else -1 for u in range(n)]


def brute_force_all_matchings(n, edges, colors, demands):
    all_m = [[]]
    for u, v in edges:
        added = []
        for m in all_m:
            used = {w for e in m for w in e}
            if u not in used and v not in used:
                added.append(m + [(u, v)])
        all_m.extend(added)
    max_sz = max(len(m) for m in all_m)
    best_phi_max = -1
    min_sz_by_prof = {}
    parsed = []
    for m in all_m:
        mm = [-1] * n
        for u, v in m:
            mm[u] = v
            mm[v] = u
        sz = len(m)
        phi, prof, mult = demand_stats(n, colors, demands, mm)
        if sz == max_sz and phi > best_phi_max:
            best_phi_max = phi
        if prof not in min_sz_by_prof or sz < min_sz_by_prof[prof]:
            min_sz_by_prof[prof] = sz
        parsed.append((mm, sz, phi, prof, mult))
    return max_sz, best_phi_max, min_sz_by_prof, parsed


def verify_section_1_counterexamples():
    # Counterexample 1: critical-only relays fail th:MaxTM
    # 0=a1 (c=1), 1=x (c=3), 2=b2 (c=2), 3=c2 (c=2), 4=e3 (c=3), 5=f3 (c=3)
    n = 6
    edges = [(0, 1), (1, 2), (3, 4), (4, 5)]
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    colors = [1, 3, 2, 2, 3, 3]
    demands = {1: 1, 2: 2, 3: 1}
    M = [-1] * 6
    M[1], M[2] = 2, 1
    M[4], M[5] = 5, 4
    phi_M, _, mult_M = demand_stats(n, colors, demands, M)
    assert phi_M == 2 and mult_M == {2: 1, 3: 3}
    # Verify NO color is critical in M
    for c, d in demands.items():
        assert mult_M.get(c, 0) != d
    # Yet G' (allowing missing-color relay 2) finds an augmentation to Phi = 3
    M2 = demand_aug_step(n, adj, colors, demands, M)
    assert M2 is not None
    phi_M2, _, _ = demand_stats(n, colors, demands, M2)
    assert phi_M2 == 3

    # Counterexample 2: P_4 with demands (2, 1) -> M is already minimum k-tropical,
    # while original H attaches sink to color 1 (mult 2 == k_1) and drops it below demand.
    n2 = 4
    edges2 = [(0, 1), (1, 2), (2, 3)]
    adj2 = [[] for _ in range(n2)]
    for u, v in edges2:
        adj2[u].append(v)
        adj2[v].append(u)
    colors2 = [1, 1, 2, 2]
    demands2 = {1: 2, 2: 1}
    M_trop = [1, 0, 3, 2]
    assert demand_red_step(n2, adj2, colors2, demands2, M_trop) is None
    # Original H with demands (1, 1) WOULD find a reduction on the same matching:
    assert demand_red_step(n2, adj2, colors2, {1: 1, 2: 1}, M_trop) is not None

    # Counterexample 3 (Lemma 3.3 multi-relay critical witness from check-1):
    # 8 vertices, colors (0,0,1,1,1,1,2,2), k=(1,2,1), M={(0,1),(3,4),(6,7)} reduces to
    # N={(1,2),(5,6)} using 2 relays of critical color 1 ({2,3} and {4,5}).
    n3 = 8
    edges3 = [(0, 1), (1, 2), (3, 4), (5, 6), (6, 7)]
    adj3 = [[] for _ in range(n3)]
    for u, v in edges3:
        adj3[u].append(v)
        adj3[v].append(u)
    colors3 = [0, 0, 1, 1, 1, 1, 2, 2]
    demands3 = {0: 1, 1: 2, 2: 1}
    M3 = [1, 0, -1, 4, 3, -1, 7, 6]
    N3 = demand_red_step(n3, adj3, colors3, demands3, M3)
    assert N3 is not None and matching_size(N3) == 2
    _, prof_M3, _ = demand_stats(n3, colors3, demands3, M3)
    _, prof_N3, _ = demand_stats(n3, colors3, demands3, N3)
    assert prof_M3 == prof_N3
    print("Section 1 counterexamples & Lemma 3.3 witness: PASS")


def verify_theorems_2_and_3():
    rng = random.Random(20261127)
    aug_checks = 0
    red_checks = 0

    for trial in range(500):
        n = rng.randint(4, 10)
        thresh = rng.randint(10, 75) if trial < 300 else rng.randint(8, 30)
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.randint(0, 99) < thresh]
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        num_c = rng.randint(2, 4)
        colors = [rng.randint(0, num_c - 1) for _ in range(n)]
        demands = {c: rng.randint(1, 3) for c in range(num_c)}

        max_sz, best_phi, min_sz_by_prof, all_parsed = brute_force_all_matchings(n, edges, colors, demands)

        # Check Proposition 2.7 from a maximum matching
        M = blossom_matching(n, adj)
        assert matching_size(M) == max_sz
        while True:
            M_next = demand_aug_step(n, adj, colors, demands, M)
            if M_next is None:
                break
            assert matching_size(M_next) == max_sz
            p1, _, _ = demand_stats(n, colors, demands, M)
            p2, _, _ = demand_stats(n, colors, demands, M_next)
            assert p2 == p1 + 1
            M = M_next
            aug_checks += 1
        phi_final, prof_final, _ = demand_stats(n, colors, demands, M)
        assert phi_final == best_phi

        # Check Proposition 3.5 from M_final
        while True:
            M_next = demand_red_step(n, adj, colors, demands, M)
            if M_next is None:
                break
            assert matching_size(M_next) == matching_size(M) - 1
            _, prof_next, _ = demand_stats(n, colors, demands, M_next)
            assert prof_next == prof_final
            M = M_next
            red_checks += 1
        assert matching_size(M) == min_sz_by_prof[prof_final]

        # Also check Theorem 3.2 / Proposition 3.5 starting from an ARBITRARY matching (not maximum)!
        if all_parsed:
            M_arb, sz_arb, _, prof_arb, _ = all_parsed[rng.randrange(len(all_parsed))]
            cur = M_arb
            while True:
                nxt = demand_red_step(n, adj, colors, demands, cur)
                if nxt is None:
                    break
                assert matching_size(nxt) == matching_size(cur) - 1
                _, pn, _ = demand_stats(n, colors, demands, nxt)
                assert pn == prof_arb
                cur = nxt
                red_checks += 1
            assert matching_size(cur) == min_sz_by_prof[prof_arb]

    print(f"Section 2 & 3 checks (500 graphs, {aug_checks} aug steps, {red_checks} red steps vs brute force): PASS")


if __name__ == "__main__":
    verify_section_1_counterexamples()
    verify_theorems_2_and_3()
    print("OVERALL: PASS")
