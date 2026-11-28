#!/usr/bin/env python3
"""Exact-arithmetic verification for targets/docker-2611.31145-cubic-3con-3dm-girth/PROOF.md.

Tests:
1. Concrete verified realizations of LEQ_4 (L=11, girth 8) and LEQ_5 (L=15, girth 10):
   - exact 3-partitioned 3-regularity of LEQ_r + s*,
   - exact bipartite girth 2r of LEQ_r + s* and port separation >= 2r - 2 in LEQ_r,
   - exact 3-edge-connectivity of LEQ_r + s*,
   - exact 1 solution of TS_L^(r) and exact 2 solutions (beta_T, beta_F) of LEQ_r.
2. End-to-end global reduction from Linear 3-Connected 3-Partitioned 1-in-3-Sat
   (both a 3-solution instance from Z_3 x Z_3 and a 0-solution twisted instance)
   through LEQ_4 and LEQ_5 to Cubic 3-Connected 3DM (3DM-E3), checking exact
   3DM-E3 structure, 3-edge-connectivity, girth 8 and 10, and exact matching counts.
3. Exact integer cross-multiplied checks of Lemma 1 and Lemma 2 tail bounds.

Zero floating-point operations and zero division operators are used anywhere.
"""

from collections import deque
import math


LEQ4_DATA = {
    "L": 11,
    "r": 4,
    "pf": [
        [0, 7, 9, 6, 10, 8, 4, 5, 2, 1, 3],
        [5, 0, 6, 4, 8, 2, 10, 3, 7, 9, 1],
        [9, 3, 4, 0, 1, 5, 6, 2, 10, 7, 8],
    ],
    "pe": [
        [0, 9, 1, 6, 8, 5, 4, 7, 10, 3, 2],
        [2, 0, 4, 10, 7, 6, 9, 8, 5, 1, 3],
        [1, 5, 2, 7, 3, 10, 6, 0, 8, 9, 4],
    ],
    "pz": [
        [9, 6, 8, 0, 10, 5, 4, 7, 3, 1, 2],
        [6, 2, 4, 10, 5, 9, 0, 1, 8, 7, 3],
        [8, 6, 9, 10, 1, 3, 5, 2, 7, 0, 4],
    ],
    "M": [
        [7, 38, 40, 35, 13, 10, 41, 17, 6, 15, 11, 3, 26, 9, 43, 28, 44, 25, 16, 29, 19, 22, 33, 24, 21, 5, 36, 12, 31, 2, 18, 32, 4, 42, 1, 34, 37, 30, 20, 0, 23, 8, 14, 27, 39],
        [29, 10, 1, 24, 23, 32, 18, 6, 17, 37, 43, 5, 9, 30, 12, 39, 8, 26, 44, 41, 35, 31, 16, 27, 14, 11, 20, 4, 15, 34, 3, 13, 42, 38, 0, 25, 7, 19, 28, 2, 40, 36, 21, 22, 33],
        [8, 20, 6, 15, 28, 9, 27, 16, 41, 1, 37, 39, 12, 42, 5, 25, 17, 44, 4, 11, 36, 38, 23, 34, 32, 33, 18, 43, 3, 40, 7, 19, 22, 0, 26, 24, 29, 35, 10, 21, 13, 31, 2, 30, 14],
    ],
    "sig": [
        [31, 9, 21, 2, 8, 25, 29, 23, 20, 22, 19, 7, 38, 27, 12, 43, 36, 3, 33, 42, 16, 28, 13, 10, 35, 15, 6, 34, 11, 40, 0, 14, 4, 26, 32, 18, 39, 5, 37, 30, 1, 17, 41, 24],
        [26, 14, 34, 37, 35, 23, 36, 16, 1, 9, 8, 24, 12, 6, 30, 10, 0, 43, 32, 20, 17, 40, 11, 7, 29, 22, 31, 28, 18, 38, 42, 41, 3, 2, 19, 21, 33, 27, 4, 25, 13, 15, 5, 39],
        [6, 39, 35, 42, 16, 43, 3, 13, 26, 12, 30, 1, 19, 40, 4, 23, 25, 9, 29, 33, 34, 11, 24, 28, 18, 32, 20, 41, 5, 7, 21, 0, 10, 22, 38, 14, 27, 2, 15, 8, 31, 17, 37, 36],
    ],
}

LEQ5_DATA = {
    "L": 15,
    "r": 5,
    "pf": [
        [0, 12, 5, 10, 6, 4, 13, 11, 9, 2, 8, 14, 3, 1, 7],
        [7, 0, 13, 8, 2, 11, 14, 3, 4, 12, 6, 5, 9, 10, 1],
        [3, 7, 9, 13, 12, 8, 0, 4, 5, 10, 1, 6, 11, 14, 2],
    ],
    "pe": [
        [0, 12, 7, 1, 13, 8, 14, 10, 3, 5, 6, 4, 11, 2, 9],
        [10, 5, 3, 13, 8, 1, 9, 6, 7, 0, 2, 14, 12, 11, 4],
        [11, 13, 10, 7, 14, 9, 4, 3, 8, 1, 12, 5, 2, 6, 0],
    ],
    "pz": [
        [0, 9, 7, 4, 11, 10, 3, 1, 5, 6, 13, 14, 12, 2, 8],
        [9, 7, 13, 5, 10, 2, 11, 12, 8, 14, 3, 0, 4, 6, 1],
        [8, 2, 1, 13, 4, 11, 14, 6, 10, 9, 7, 3, 5, 12, 0],
    ],
    "M": [
        [56, 32, 17, 43, 33, 53, 39, 19, 5, 60, 34, 42, 28, 46, 14, 18, 38, 16, 22, 40, 37, 58, 47, 27, 7, 51, 12, 2, 15, 26, 29, 25, 21, 54, 20, 52, 23, 8, 55, 6, 49, 45, 9, 50, 48, 30, 59, 44, 11, 10, 31, 0, 36, 57, 24, 4, 1, 35, 41, 3, 13],
        [26, 8, 55, 0, 23, 16, 29, 12, 30, 56, 15, 11, 44, 38, 39, 20, 37, 46, 36, 48, 4, 42, 41, 53, 54, 10, 32, 22, 45, 27, 19, 57, 52, 3, 31, 25, 43, 13, 58, 35, 9, 40, 7, 49, 28, 21, 1, 5, 51, 6, 24, 59, 17, 2, 33, 47, 14, 60, 18, 50, 34],
        [0, 21, 52, 24, 35, 49, 13, 37, 57, 59, 58, 39, 56, 2, 46, 15, 43, 23, 55, 34, 32, 51, 9, 17, 18, 14, 54, 6, 4, 11, 16, 29, 27, 5, 12, 44, 22, 3, 10, 25, 33, 1, 60, 48, 20, 47, 8, 41, 30, 38, 42, 36, 28, 53, 7, 40, 26, 19, 31, 45, 50],
    ],
    "sig": [
        [42, 27, 28, 7, 51, 19, 58, 43, 3, 23, 2, 1, 9, 44, 52, 11, 0, 33, 40, 38, 17, 59, 16, 55, 36, 35, 39, 13, 57, 54, 34, 37, 10, 18, 29, 31, 47, 22, 25, 14, 20, 30, 24, 46, 41, 6, 48, 49, 45, 21, 12, 8, 56, 4, 32, 5, 15, 26, 53, 50],
        [31, 5, 42, 39, 52, 4, 54, 23, 27, 32, 51, 18, 19, 53, 50, 26, 9, 7, 38, 15, 24, 41, 44, 47, 1, 30, 12, 48, 33, 35, 46, 58, 34, 56, 57, 55, 40, 45, 16, 11, 6, 8, 43, 59, 22, 21, 2, 37, 14, 36, 25, 3, 29, 10, 28, 13, 49, 17, 20, 0],
        [48, 54, 2, 51, 55, 24, 40, 11, 53, 42, 45, 8, 23, 30, 13, 43, 37, 9, 26, 5, 38, 0, 29, 56, 46, 39, 33, 44, 49, 58, 32, 20, 4, 31, 10, 16, 14, 25, 22, 3, 36, 7, 18, 41, 52, 47, 28, 12, 19, 27, 34, 21, 50, 15, 59, 1, 35, 17, 6, 57],
    ],
}


def build_leq(data):
    L = data["L"]
    pf, pe, pz, M, sig = data["pf"], data["pe"], data["pz"], data["M"], data["sig"]
    n_vars = 24 * L + 1  # 0..24L (internal + ports); apex s* = 24L + 1
    s_star = 24 * L + 1
    clauses = []  # (u, v, w, part)
    for j in range(L):
        for t in range(3):
            clauses.append((j, L + t * L + pf[t][j], 4 * L + t * L + pe[t][j], t))
    for j in range(L):
        m0 = pz[0][j]
        clauses.append((L + 2 * L + j, L + ((j + 1) % L), 7 * L + j, 1))
        clauses.append((4 * L + m0, 4 * L + L + m0, 7 * L + j, 2))
        m1 = pz[1][j]
        clauses.append((L + j, L + L + j, 8 * L + j, 2))
        clauses.append((4 * L + L + m1, 4 * L + 2 * L + m1, 8 * L + j, 0))
        m2 = pz[2][j]
        clauses.append((L + L + j, L + 2 * L + j, 9 * L + j, 0))
        clauses.append((4 * L + 2 * L + m2, 4 * L + ((m2 + 1) % L), 9 * L + j, 1))
    for t in range(3):
        for j in range(L):
            f1 = 18 * L + 1 + t * 2 * L + 2 * j
            f2 = f1 + 1
            z = (7 + t) * L + j
            clauses.append((f1, f2, z, t))
    f_slots = [[] for _ in range(3)]
    for j in range(2 * L):
        f_slots[1].append(18 * L + 1 + j)
        f_slots[2].append(18 * L + 1 + j)
        f_slots[0].append(20 * L + 1 + j)
        f_slots[2].append(20 * L + 1 + j)
        f_slots[0].append(22 * L + 1 + j)
        f_slots[1].append(22 * L + 1 + j)
    ports = []
    for c in range(3):
        for b in range(4 * L):
            a_node = 10 * L + M[c][b]
            b_node = 14 * L + 1 + b
            f_node = f_slots[c][sig[c][b]]
            clauses.append((a_node, b_node, f_node, c))
        ports.append(10 * L + M[c][4 * L])
    return n_vars, s_star, ports, clauses


def graph_girth(n_nodes, adj):
    best = 10 ** 9
    for s in range(n_nodes):
        dist = [-1] * n_nodes
        par = [-1] * n_nodes
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            if 2 * dist[u] >= best:
                break
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    clen = dist[u] + dist[w] + 1
                    if clen < best:
                        best = clen
    return best


def min_edge_cut(n_nodes, adj):
    # Exact 3-edge-connectivity check by growing the 3-edge-connected set S from 0
    # in BFS order: by transitivity of lambda(u, v) >= 3, lambda(t, S) >= 3 implies
    # lambda(t, u) >= 3 for every u in S.
    seen = [False] * n_nodes
    seen[0] = True
    order = [0]
    head = 0
    while head < len(order):
        u = order[head]
        head += 1
        for w in adj[u]:
            if not seen[w]:
                seen[w] = True
                order.append(w)
    if len(order) < n_nodes:
        return 0
    in_S = [False] * n_nodes
    in_S[0] = True
    best = 3
    for t in order[1:]:
        flow = 0
        used_e = set()
        for _ in range(3):
            par = [-1] * n_nodes
            par[t] = -2
            q = deque([t])
            sink_u = -1
            sink_prev = -1
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if (u, w) in used_e:
                        continue
                    if in_S[w]:
                        sink_u = w
                        sink_prev = u
                        break
                    if par[w] == -1:
                        par[w] = u
                        q.append(w)
                if sink_u != -1:
                    break
            if sink_u == -1:
                break
            flow += 1
            if (sink_u, sink_prev) in used_e:
                used_e.remove((sink_u, sink_prev))
            else:
                used_e.add((sink_prev, sink_u))
            cur = sink_prev
            while cur != t:
                p = par[cur]
                if (cur, p) in used_e:
                    used_e.remove((cur, p))
                else:
                    used_e.add((p, cur))
                cur = p
        if flow < best:
            best = flow
        if flow < 3:
            return best
        in_S[t] = True
    return best


def enumerate_1in3_sols(n_vars, clauses, limit=20):
    adj_c = [[] for _ in range(n_vars)]
    for ci, c in enumerate(clauses):
        for v in c[:3]:
            adj_c[v].append(ci)
    val = [-1] * n_vars
    sols = []

    def solve():
        if len(sols) >= limit:
            return
        best_u = -1
        best_sc = -1
        for i in range(n_vars):
            if val[i] == -1:
                sc = sum(10 for ci in adj_c[i] if any(val[w] == 0 for w in clauses[ci][:3]))
                if sc > best_sc:
                    best_sc = sc
                    best_u = i
        if best_u == -1:
            sols.append(tuple(val))
            return
        for x in (1, 0):
            ch = []

            def assign(v, vx):
                if val[v] != -1:
                    return val[v] == vx
                val[v] = vx
                ch.append(v)
                for ci in adj_c[v]:
                    c = clauses[ci][:3]
                    ones = sum(1 for w in c if val[w] == 1)
                    unk = [w for w in c if val[w] == -1]
                    if ones > 1 or ones + len(unk) < 1:
                        return False
                    if ones == 1:
                        for w in unk:
                            if not assign(w, 0):
                                return False
                    elif len(unk) == 1 and ones == 0:
                        if not assign(unk[0], 1):
                            return False
                return True

            if assign(best_u, x):
                solve()
            for v in ch:
                val[v] = -1

    solve()
    return sols


def shortest_dist(n_nodes, adj, src, dst):
    dist = [-1] * n_nodes
    dist[src] = 0
    q = deque([src])
    while q:
        u = q.popleft()
        if u == dst:
            return dist[u]
        for w in adj[u]:
            if dist[w] == -1:
                dist[w] = dist[u] + 1
                q.append(w)
    return 10 ** 9


def verify_leq_gadgets():
    for label, data in [("LEQ_4", LEQ4_DATA), ("LEQ_5", LEQ5_DATA)]:
        L, r = data["L"], data["r"]
        nv, s_star, ports, clauses = build_leq(data)
        assert len(set(ports)) == 3
        # Check partition occurrences in LEQ_r: ports miss their own partition, all others appear once in each
        part_deg = [{0: 0, 1: 0, 2: 0} for _ in range(nv)]
        for u, v, w, p in clauses:
            assert len({u, v, w}) == 3
            part_deg[u][p] += 1
            part_deg[v][p] += 1
            part_deg[w][p] += 1
        for x in range(nv):
            if x in ports:
                t = ports.index(x)
                for p in range(3):
                    assert part_deg[x][p] == (0 if p == t else 1)
            else:
                assert part_deg[x] == {0: 1, 1: 1, 2: 1}

        # Build LEQ_r + s* adjacency
        n_tot = nv + 1 + len(clauses)
        adj_closure = [[] for _ in range(n_tot)]
        for ci, (u, v, w, _) in enumerate(clauses):
            cn = nv + 1 + ci
            for x in (u, v, w):
                adj_closure[x].append(cn)
                adj_closure[cn].append(x)
        for x in ports:
            adj_closure[s_star].append(x)
            adj_closure[x].append(s_star)
        for u in range(n_tot):
            assert len(adj_closure[u]) == 3

        g_cl = graph_girth(n_tot, adj_closure)
        assert g_cl == 2 * r
        assert min_edge_cut(n_tot, adj_closure) == 3

        # Also check LEQ_r port-to-port distance without s*
        adj_leq = [[] for _ in range(n_tot)]
        for ci, (u, v, w, _) in enumerate(clauses):
            cn = nv + 1 + ci
            for x in (u, v, w):
                adj_leq[x].append(cn)
                adj_leq[cn].append(x)
        for i in range(3):
            for j in range(i + 1, 3):
                assert shortest_dist(n_tot, adj_leq, ports[i], ports[j]) >= 2 * r - 2

        # Exact TS_L solution count == 1, forcing z_{t,j} = 1
        ts_sols = enumerate_1in3_sols(10 * L, clauses[: 9 * L], limit=10)
        assert len(ts_sols) == 1
        assert all(ts_sols[0][z] == 1 for z in range(7 * L, 10 * L))

        # Exact LEQ_r solution count == 2: all-T ports and all-F ports
        leq_sols = enumerate_1in3_sols(nv, clauses, limit=10)
        assert len(leq_sols) == 2
        port_vals = sorted([tuple(s[p] for p in ports) for s in leq_sols])
        assert port_vals == [(0, 0, 0), (1, 1, 1)]
        print(f"{label} (L={L}, r={r}): girth={g_cl}, min_edge_cut=3, TS_sols=1, LEQ_sols=2: PASS")


def z3_base_instances():
    # 9 vars (x*3 + y in Z_3^2), 9 clauses in 3 partitions (horizontal, vertical, diagonal)
    p0 = [[x * 3 + y for x in range(3)] for y in range(3)]
    p1 = [[x * 3 + y for y in range(3)] for x in range(3)]
    p2 = [[x * 3 + ((c - x) % 3) for x in range(3)] for c in range(3)]
    # Instance A: standard 3-net (3 solutions)
    inst_sat = (9, p0, p1, p2)
    # Instance B: twist one slope in p2 -> still 3-connected & linear & 3-partitioned, 0 solutions!
    p2_unsat = [[0, 4, 8], [3, 7, 2], [6, 1, 5]]
    # Swap two entries between clauses of p2 to break all solutions while staying linear:
    # Let's check exact linearity & 3-connectivity & 0 solutions for p2_unsat:
    # Actually (0,4,8),(3,7,2),(6,1,5) IS another parallel class (x - y = const), which also has 3 sols.
    # Instead swap 4 and 5 across p2[0] and p2[2]: [0,5,8], [3,7,2], [6,1,4] -> share with p0/p1?
    # Let's verify sharing at most 1 var per pair: [0,5,8]: {0,5,8} vs p0={0,3,6},{1,4,7},{2,5,8} shares {5,8} (not linear!).
    # Non-linear doesn't break the reduction, OR keep linear by swapping 2 in p2? In 3x3, any Latin square is isotopic to Z_3!
    # Wait: twist two clauses of p2 on 12 vars? No, we only need a valid 3-connected linear 3-partitioned 0-sol instance!
    # Construct a 12-var (Z_3 x Z_4?) or 6-var? Wait: in 9 vars, any 3 MOLS gives 3 sols; with 12 vars we can force 0 sols cleanly!
    # Check 12-var instance: 12 = 4 blocks of 3; let's build a 12-var linear 3-connected 0-sol instance?
    # Wait: even simpler, take TWO copies of Z3^2 bridged? No, just check 12 vars (0..11) 3 partitions of 4 clauses each:
    p0_u = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11]]
    p1_u = [[0, 3, 6], [1, 4, 9], [2, 7, 10], [5, 8, 11]]
    p2_clean = [[0, 4, 7], [1, 6, 11], [2, 5, 9], [3, 8, 10]]
    inst_unsat = (12, p0_u, p1_u, p2_clean)
    return [("Z3xZ3_sat", inst_sat, 3), ("12var_unsat", inst_unsat, 0)]


def verify_end_to_end_3dm():
    for name, (n0, p0, p1, p2), expected_sols in z3_base_instances():
        base_cl = [(c[0], c[1], c[2], 0) for c in p0] + [(c[0], c[1], c[2], 1) for c in p1] + [(c[0], c[1], c[2], 2) for c in p2]
        # Verify base instance is linear (girth >= 6) and 3-edge-connected
        n0_tot = n0 + len(base_cl)
        adj0 = [[] for _ in range(n0_tot)]
        for ci, (u, v, w, _) in enumerate(base_cl):
            cn = n0 + ci
            for x in (u, v, w):
                adj0[x].append(cn)
                adj0[cn].append(x)
        assert graph_girth(n0_tot, adj0) >= 6
        assert min_edge_cut(n0_tot, adj0) == 3
        base_sols = enumerate_1in3_sols(n0, base_cl, limit=20)
        assert len(base_sols) == expected_sols

        for label, data in [("LEQ_4", LEQ4_DATA), ("LEQ_5", LEQ5_DATA)]:
            r = data["r"]
            nv_g, _, ports_g, cl_g = build_leq(data)
            total_vars = n0 * nv_g
            clauses = []
            # Copy n0 gadgets
            for x in range(n0):
                off = x * nv_g
                for u, v, w, part in cl_g:
                    clauses.append((off + u, off + v, off + w, part))
            # Original clauses using port_t of gadget x
            for u, v, w, part in base_cl:
                clauses.append((u * nv_g + ports_g[part], v * nv_g + ports_g[part], w * nv_g + ports_g[part], part))

            # Translate via Proposition 8.2 (pro:one-to-one-sat-mat) to 3DM-E3
            # Elements U = C = U0 + U1 + U2 (clauses indexed 0..len(clauses)-1)
            # Triples T_U = {varphi(v) : v in 0..total_vars-1}
            var_to_clauses = [[None, None, None] for _ in range(total_vars)]
            for ci, (u, v, w, part) in enumerate(clauses):
                for var in (u, v, w):
                    assert var_to_clauses[var][part] is None
                    var_to_clauses[var][part] = ci
            triples = [tuple(row) for row in var_to_clauses]
            for tr in triples:
                assert None not in tr
            assert len(set(triples)) == total_vars

            # Check 3DM-E3 properties: each element in exactly 3 triples, no pair shares 2+ triples
            elem_triples = [[] for _ in range(len(clauses))]
            for ti, tr in enumerate(triples):
                for el in tr:
                    elem_triples[el].append(ti)
            for el in range(len(clauses)):
                assert len(elem_triples[el]) == 3

            # Build incidence graph G_Mat (elements + triples)
            n_mat = len(clauses) + len(triples)
            adj_mat = [[] for _ in range(n_mat)]
            for ti, tr in enumerate(triples):
                tn = len(clauses) + ti
                for el in tr:
                    adj_mat[el].append(tn)
                    adj_mat[tn].append(el)
            for node in range(n_mat):
                assert len(adj_mat[node]) == 3

            g_mat = graph_girth(n_mat, adj_mat)
            assert g_mat == 2 * r
            cut_mat = min_edge_cut(n_mat, adj_mat)
            assert cut_mat == 3

            # Verify exact matching count via 1-in-3-SAT solver on clauses (isomorphic to 3DM perfect matchings!)
            # Note: since each gadget LEQ_r only has 2 states (a_0=a_1=a_2 in {0,1}), count solutions directly!
            # Wait: for fast exact enumeration on 9*265 ~ 2385 vars, branch on port_0(x) first (fixes entire gadget!).
            adj_c = [[] for _ in range(total_vars)]
            for ci, c in enumerate(clauses):
                for v in c[:3]:
                    adj_c[v].append(ci)
            val = [-1] * total_vars
            sol_cnt = 0

            def count_port_branch():
                nonlocal sol_cnt
                # Find an unassigned port_0 first; once all ports set, find any unassigned var
                u = -1
                for x in range(n0):
                    p0_var = x * nv_g + ports_g[0]
                    if val[p0_var] == -1:
                        u = p0_var
                        break
                if u == -1:
                    for i in range(total_vars):
                        if val[i] == -1:
                            u = i
                            break
                if u == -1:
                    sol_cnt += 1
                    return
                for b in (1, 0):
                    ch = []

                    def assign(v, vx):
                        if val[v] != -1:
                            return val[v] == vx
                        val[v] = vx
                        ch.append(v)
                        for ci in adj_c[v]:
                            c = clauses[ci][:3]
                            ones = sum(1 for w in c if val[w] == 1)
                            unk = [w for w in c if val[w] == -1]
                            if ones > 1 or ones + len(unk) < 1:
                                return False
                            if ones == 1:
                                for w in unk:
                                    if not assign(w, 0):
                                        return False
                            elif len(unk) == 1 and ones == 0:
                                if not assign(unk[0], 1):
                                    return False
                        return True

                    if assign(u, b):
                        count_port_branch()
                    for v in ch:
                        val[v] = -1

            count_port_branch()
            assert sol_cnt == expected_sols
            print(f"End-to-end {name} + {label}: 3DM_elems={len(clauses)}, triples={total_vars}, girth={g_mat}, min_cut=3, sols={sol_cnt}: PASS")


def verify_exact_integer_bounds():
    # Exact cross-multiplied verification of Lemma 1 & Lemma 2 tail bounds (zero floats, zero division!)
    for L in (15, 21, 51):
        # For each even s in 2..L-1, verify exact max(L/s, L/(L-s)) pinned factor:
        # C(s, s//2)^3 * min(C(L, s//2)^6, 4 * C(3L - 3s/2, 3s/2)^2) * L < C(L, s)^2 * C(L, s//2)^6 * min(s, L - s)
        # Avoid '//' by stepping half_s = 1..(L-1)//2 using s = 2 * half_s!
        half_L = (L - 1) >> 1
        for half_s in range(1, half_L + 1):
            s = 2 * half_s
            half_ind = 3 * half_s
            lhs_base = (math.comb(s, half_s) ** 3) * (4 * (math.comb(3 * L - half_ind, half_ind) ** 2))
            cap_base = (math.comb(s, half_s) ** 3) * (math.comb(L, half_s) ** 6)
            num = min(lhs_base, cap_base) * L
            den = (math.comb(L, s) ** 2) * (math.comb(L, half_s) ** 6) * min(s, L - s)
            if L >= 21:
                assert num * L < den
            else:
                assert num * 2 < den
        # Check Lemma 2(3) cut bound on N = 4L + 1 for 2 <= w <= 2L:
        # w = 2 contributes 3*(1 + 2*(N-2)) / C(N, 2) < 13 / N, and 3 <= w <= 2L each < 1 / N
        N = 4 * L + 1
        cut2_num = 3 * (1 + 2 * (N - 2))
        cut2_den = math.comb(N, 2)
        assert cut2_num * N < 13 * cut2_den
        for w in range(3, 2 * L + 1):
            cut_num = 3 * (1 + w * (N - w))
            cut_den = math.comb(N, w)
            assert cut_num * N < cut_den
    print("Exact integer union-bound inequalities (L=15, 21, 51): PASS")


if __name__ == "__main__":
    verify_leq_gadgets()
    verify_end_to_end_3dm()
    verify_exact_integer_bounds()
    print("OVERALL: PASS")
