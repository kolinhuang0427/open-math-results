"""Pure-stdlib exact integer verifier for
targets/bang-jensen-1511.00270-bipartite-pm/PROOF.md (arXiv:1511.00270v1 §2.3 L146-148).
Zero floating point.
"""

from collections import deque


def build_reduction(num_vars, clauses):
    """Exact reduction from 3-SAT (clauses = list of 3-tuples of nonzero ints ±v, 1<=v<=num_vars)
    to CR-2PM instance (U, V, E1, E2, meta)."""
    pos_occ = {x: [] for x in range(1, num_vars + 1)}
    neg_occ = {x: [] for x in range(1, num_vars + 1)}
    for j, cl in enumerate(clauses):
        assert len(cl) == 3
        for r, lit in enumerate(cl):
            x = abs(lit)
            assert 1 <= x <= num_vars
            if lit > 0:
                pos_occ[x].append((j, r))
            else:
                neg_occ[x].append((j, r))

    U, V = set(), set()
    E1, E2 = set(), set()

    def add_edge(S, u, v):
        assert u in U and v in V, f"Edge ({u}, {v}) not U-V bipartite!"
        e = (u, v)
        assert e not in E1 and e not in E2, f"Parallel edge {e}!"
        S.add(e)
        return e

    ports = {}       # (j, r) -> (y in V, z in U, x, is_pos, w_edge, mid_edge)
    var_Mplus = {}
    var_Mminus = {}
    var_cycles = {}

    for x in range(1, num_vars + 1):
        a = len(pos_occ[x])
        b = len(neg_occ[x])
        if a == 0 and b == 0:
            continue
        k = max(a, b, 2)
        u_nodes = [f"u_{x}_{i}" for i in range(k)]
        v_nodes = [f"v_{x}_{i}" for i in range(k)]
        U.update(u_nodes)
        V.update(v_nodes)

        Mp, Mm = set(), set()
        cyc_edges = set()

        for i in range(k):
            # Even edge e^+_{x,i} = u_{x,i} v_{x,i}
            if i < a:
                j, r = pos_occ[x][i]
                y = f"yp_{x}_{i}"
                z = f"zp_{x}_{i}"
                V.add(y)
                U.add(z)
                e0 = add_edge(E1, u_nodes[i], y)
                e1 = add_edge(E1, z, y)
                e2 = add_edge(E1, z, v_nodes[i])
                Mp.update((e0, e2))
                Mm.add(e1)
                cyc_edges.update((e0, e1, e2))
                ports[(j, r)] = (y, z, x, True, e0, e1)
            else:
                e = add_edge(E1, u_nodes[i], v_nodes[i])
                Mp.add(e)
                cyc_edges.add(e)

            # Odd edge e^-_{x,i} = v_{x,i} u_{x,(i+1)%k}
            nxt = (i + 1) % k
            if i < b:
                j, r = neg_occ[x][i]
                z = f"zn_{x}_{i}"
                y = f"yn_{x}_{i}"
                U.add(z)
                V.add(y)
                e0 = add_edge(E1, z, v_nodes[i])
                e1 = add_edge(E1, z, y)
                e2 = add_edge(E1, u_nodes[nxt], y)
                Mm.update((e0, e2))
                Mp.add(e1)
                cyc_edges.update((e0, e1, e2))
                ports[(j, r)] = (y, z, x, False, e2, e1)
            else:
                e = add_edge(E1, u_nodes[nxt], v_nodes[i])
                Mm.add(e)
                cyc_edges.add(e)

        var_Mplus[x] = Mp
        var_Mminus[x] = Mm
        var_cycles[x] = cyc_edges

    clause_edges = set()
    for j in range(len(clauses)):
        cU = f"cU_{j}"
        cV = f"cV_{j}"
        U.add(cU)
        V.add(cV)
        clause_edges.add(add_edge(E1, cU, cV))
        for r in range(3):
            y, z, *_ = ports[(j, r)]
            add_edge(E2, cU, y)
            add_edge(E2, z, cV)

    meta = {
        "ports": ports,
        "var_Mplus": var_Mplus,
        "var_Mminus": var_Mminus,
        "var_cycles": var_cycles,
        "clause_edges": clause_edges,
    }
    return U, V, E1, E2, meta


def check_valid_solution(U, V, E1, E2, M1, M2):
    assert M1 <= E1
    assert M2 <= (E1 | E2)
    assert M1.isdisjoint(M2)
    assert len(M1) == len(U) == len(V)
    assert len(M2) == len(U) == len(V)
    for M in (M1, M2):
        cu = {u for u, _ in M}
        cv = {v for _, v in M}
        assert cu == U and cv == V


def check_structural(U, V, E1, E2, num_vars, clauses):
    assert U.isdisjoint(V)
    assert len(U) == len(V)
    assert E1.isdisjoint(E2)
    # Check degrees
    deg1 = {w: 0 for w in U | V}
    deg2 = {w: 0 for w in U | V}
    for u, v in E1:
        deg1[u] += 1
        deg1[v] += 1
    for u, v in E2:
        deg2[u] += 1
        deg2[v] += 1
    assert max(deg1.values()) <= 2
    assert max(deg2.values()) <= 3
    assert max(deg1[w] + deg2[w] for w in U | V) <= 4
    # Check B[E1] components are strictly even cycles and K_2's
    adj1 = {w: [] for w in U | V}
    for u, v in E1:
        adj1[u].append(v)
        adj1[v].append(u)
    seen = set()
    n_k2 = 0
    n_cyc = 0
    for start in sorted(U | V):
        if start in seen:
            continue
        comp = set()
        q = deque([start])
        seen.add(start)
        while q:
            cur = q.popleft()
            comp.add(cur)
            for nb in adj1[cur]:
                if nb not in seen:
                    seen.add(nb)
                    q.append(nb)
        degs = {deg1[w] for w in comp}
        if degs == {1}:
            assert len(comp) == 2
            n_k2 += 1
        else:
            assert degs == {2} and len(comp) >= 4 and len(comp) % 2 == 0
            n_cyc += 1
    assert n_k2 == len(clauses)
    active_vars = len({abs(l) for cl in clauses for l in cl})
    assert n_cyc == active_vars


def find_cr2pm_witness(U, V, E1, E2):
    """Exact backtracking solver for CR-2PM (independent of reduction meta!)."""
    U_list = sorted(U)
    adj1 = {u: [] for u in U}
    for u, v in sorted(E1):
        adj1[u].append(v)

    # First check M1 in B[E1] — note B[E1] is disjoint union of K_2 and even cycles!
    # Enumerate ALL perfect matchings M1 of B[E1] (2^{active_vars} total),
    # and for each test if (E1 U E2) \ M1 has a perfect matching M2 (via augmenting paths!).
    E_all = E1 | E2
    adj_all = {u: [] for u in U}
    for u, v in sorted(E_all):
        adj_all[u].append(v)

    # Collect E1 components
    rev1 = {v: [] for v in V}
    for u, v in sorted(E1):
        rev1[v].append(u)
    visited = set()
    forced_M1 = set()
    cycle_choices = []
    for u0 in U_list:
        if u0 in visited:
            continue
        # BFS component in B[E1]
        comp_u, comp_v = [], []
        q = deque([("U", u0)])
        visited.add(u0)
        while q:
            side, w = q.popleft()
            if side == "U":
                comp_u.append(w)
                for nb in adj1[w]:
                    if nb not in visited:
                        visited.add(nb)
                        q.append(("V", nb))
            else:
                comp_v.append(w)
                for nb in rev1[w]:
                    if nb not in visited:
                        visited.add(nb)
                        q.append(("U", nb))
        if len(comp_u) == 1 and len(comp_v) == 1:
            forced_M1.add((comp_u[0], comp_v[0]))
        else:
            # Traverse cycle starting at comp_u[0]
            a_set, b_set = [], []
            cur = comp_u[0]
            prev = None
            edges = []
            while True:
                nxt_list = [nb for nb in adj1[cur] if nb != prev]
                v = nxt_list[0]
                edges.append((cur, v))
                prev = cur
                nxt_u = [nb for nb in rev1[v] if nb != cur][0]
                edges.append((nxt_u, v))
                prev = v
                cur = nxt_u
                if cur == comp_u[0]:
                    break
            assert len(edges) == 2 * len(comp_u)
            cycle_choices.append((set(edges[0::2]), set(edges[1::2])))

    def max_matching_without(banned):
        match_v = {}
        def dfs(u, seen_v):
            for v in adj_all[u]:
                if (u, v) in banned or v in seen_v:
                    continue
                seen_v.add(v)
                if v not in match_v or dfs(match_v[v], seen_v):
                    match_v[v] = u
                    return True
            return False
        cnt = 0
        for u in U_list:
            if dfs(u, set()):
                cnt += 1
        if cnt == len(U_list):
            return {(u, v) for v, u in match_v.items()}
        return None

    nc = len(cycle_choices)
    for mask in range(1 << nc):
        M1 = set(forced_M1)
        for idx in range(nc):
            M1.update(cycle_choices[idx][(mask >> idx) & 1])
        M2 = max_matching_without(M1)
        if M2 is not None:
            return M1, M2
    return None


def solve_3sat_bruteforce(num_vars, clauses):
    for mask in range(1 << num_vars):
        assign = {x: bool((mask >> (x - 1)) & 1) for x in range(1, num_vars + 1)}
        if all(any(assign[abs(l)] == (l > 0) for l in cl) for cl in clauses):
            return assign
    return None


def construct_witness_from_assign(assign, clauses, meta):
    M1 = set(meta["clause_edges"])
    M_opp = set()
    for x, Mp in meta["var_Mplus"].items():
        if assign[x]:
            M1.update(Mp)
            M_opp.update(meta["var_Mminus"][x])
        else:
            M1.update(meta["var_Mminus"][x])
            M_opp.update(Mp)
    del_mid = set()
    add_c = set()
    for j, cl in enumerate(clauses):
        chosen = next(r for r, l in enumerate(cl) if assign[abs(l)] == (l > 0))
        y, z, _, _, _, mid = meta["ports"][(j, chosen)]
        assert mid in M_opp
        del_mid.add(mid)
        add_c.add((f"cU_{j}", y))
        add_c.add((z, f"cV_{j}"))
    M2 = (M_opp - del_mid) | add_c
    return M1, M2


def main():
    tests = [
        ("1-var SAT", 1, [(1, 1, 1)]),
        ("1-var UNSAT", 1, [(1, 1, 1), (-1, -1, -1)]),
        ("dup-var SAT", 1, [(1, 1, -1), (-1, -1, -1)]),
        ("2-var XOR SAT", 2, [(1, 2, 2), (-1, -2, -2)]),
        ("2-var all-4 UNSAT", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)]),
        ("3-var 7-clause SAT", 3, [
            (1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3),
            (-1, 2, 3), (-1, 2, -3), (-1, -2, 3),
        ]),
        ("3-var 8-clause UNSAT", 3, [
            (1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3),
            (-1, 2, 3), (-1, 2, -3), (-1, -2, 3), (-1, -2, -3),
        ]),
    ]

    for name, nv, clauses in tests:
        sat = solve_3sat_bruteforce(nv, clauses)
        U, V, E1, E2, meta = build_reduction(nv, clauses)
        check_structural(U, V, E1, E2, nv, clauses)
        if sat is not None:
            M1, M2 = construct_witness_from_assign(sat, clauses, meta)
            check_valid_solution(U, V, E1, E2, M1, M2)
        wit = find_cr2pm_witness(U, V, E1, E2)
        if sat is not None:
            assert wit is not None, f"{name}: SAT but no CR-2PM witness!"
            check_valid_solution(U, V, E1, E2, wit[0], wit[1])
        else:
            assert wit is None, f"{name}: UNSAT but found CR-2PM witness {wit}!"
        print(f"OK: {name} (|U|=|V|={len(U)}, |E1|={len(E1)}, |E2|={len(E2)}, sat={sat is not None}, cr2pm={wit is not None})")

    print("PASS")


if __name__ == "__main__":
    main()
