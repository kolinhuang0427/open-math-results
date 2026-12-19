"""Pure-stdlib exact integer verifier for
targets/bang-jensen-1511.00270-mixed-2factor/PROOF.md (arXiv:1511.00270v1 §2.3 L140-144).
Zero floating point.
"""

from collections import deque


def build_reduction(num_vars, clauses):
    active = sorted({abs(l) for cl in clauses for l in cl})
    n_prime = len(active)
    assert n_prime >= 1 and len(clauses) >= 1
    pos_occ = {x: [] for x in active}
    neg_occ = {x: [] for x in active}
    for j, cl in enumerate(clauses):
        assert len(cl) == 3
        for r, lit in enumerate(cl):
            if lit > 0:
                pos_occ[abs(lit)].append((j, r))
            else:
                neg_occ[abs(lit)].append((j, r))

    V = set()
    A = set()

    def add_arc(u, v):
        assert u != v, f"Self-loop at {u}!"
        assert (u, v) not in A, f"Parallel arc ({u}, {v})!"
        assert (v, u) not in A, f"Bidirected 2-cycle ({u}, {v})!"
        V.add(u)
        V.add(v)
        A.add((u, v))

    ports = {}       # (j, r) -> (p, q, d1, d2, d3, x, is_pos)
    var_paths = {}   # x -> (P_plus_internal_list, P_minus_internal_list)

    for idx, x in enumerate(active):
        s_i = f"s_{x}"
        t_i = f"t_{x}"
        V.add(s_i)
        V.add(t_i)
        if idx > 0:
            add_arc(f"t_{active[idx - 1]}", s_i)

        # Build P_plus (holds negative occurrences of x!)
        p_plus = []
        prev = s_i
        for j, r in neg_occ[x]:
            p = f"p_{j}_{r}"
            q = f"q_{j}_{r}"
            d1, d2, d3 = f"d1_{j}_{r}", f"d2_{j}_{r}", f"d3_{j}_{r}"
            add_arc(prev, p)
            add_arc(p, q)
            add_arc(p, d1)
            add_arc(q, d2)
            add_arc(d1, d2)
            add_arc(d1, d3)
            add_arc(d2, d3)
            prev = q
            p_plus.extend([p, q])
            ports[(j, r)] = (p, q, d1, d2, d3, x, False)
        add_arc(prev, t_i)

        # Build P_minus (holds positive occurrences of x!)
        p_minus = []
        prev = s_i
        for j, r in pos_occ[x]:
            p = f"p_{j}_{r}"
            q = f"q_{j}_{r}"
            d1, d2, d3 = f"d1_{j}_{r}", f"d2_{j}_{r}", f"d3_{j}_{r}"
            add_arc(prev, p)
            add_arc(p, q)
            add_arc(p, d1)
            add_arc(q, d2)
            add_arc(d1, d2)
            add_arc(d1, d3)
            add_arc(d2, d3)
            prev = q
            p_minus.extend([p, q])
            ports[(j, r)] = (p, q, d1, d2, d3, x, True)
        add_arc(prev, t_i)

        var_paths[x] = (p_plus, p_minus)

    w0 = "w0"
    add_arc(f"t_{active[-1]}", w0)
    add_arc(w0, f"s_{active[0]}")

    for j in range(len(clauses)):
        cj = f"c_{j}"
        for r in range(3):
            p, q, *_ = ports[(j, r)]
            add_arc(p, cj)
            add_arc(q, cj)

    meta = {"active": active, "ports": ports, "var_paths": var_paths, "w0": w0}
    return V, A, meta


def is_dag(V_sub, A_sub):
    indeg = {v: 0 for v in V_sub}
    adj = {v: [] for v in V_sub}
    for u, v in A_sub:
        if u in V_sub and v in V_sub:
            adj[u].append(v)
            indeg[v] += 1
    q = deque([v for v in V_sub if indeg[v] == 0])
    seen = 0
    while q:
        u = q.popleft()
        seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return seen == len(V_sub)


def check_valid_2factor(V, A, C1, rest_cycles):
    UG = set()
    for u, v in A:
        UG.add((u, v))
        UG.add((v, u))
    assert len(C1) >= 3 and len(set(C1)) == len(C1)
    for i in range(len(C1)):
        assert (C1[i], C1[(i + 1) % len(C1)]) in A, f"C1 arc missing: {C1[i]}->{C1[(i+1)%len(C1)]}"
    covered = set(C1)
    for C in rest_cycles:
        assert len(C) >= 3 and len(set(C)) == len(C)
        for i in range(len(C)):
            assert (C[i], C[(i + 1) % len(C)]) in UG
        assert covered.isdisjoint(C)
        covered.update(C)
    assert covered == V


def find_all_directed_cycles_through(V, A, root):
    """Find all simple directed cycles passing through root (in D - root DAG, equals all dicycles!)."""
    adj = {v: [] for v in V}
    for u, v in A:
        adj[u].append(v)
    cycles = []
    path = [root]
    used = {root}
    def dfs(u):
        for v in sorted(adj[u]):
            if v == root:
                cycles.append(list(path))
            elif v not in used:
                used.add(v)
                path.append(v)
                dfs(v)
                path.pop()
                used.remove(v)
    dfs(root)
    return cycles


def has_undirected_2factor(V_sub, UG_adj):
    """Exact backtracking check whether induced subgraph on V_sub has a spanning 2-factor."""
    nodes = sorted(V_sub)
    if not nodes:
        return True
    # Each node in V_sub must have exactly 2 selected edges inside V_sub!
    adj = {v: sorted(nb for nb in UG_adj[v] if nb in V_sub) for v in nodes}
    if any(len(adj[v]) < 2 for v in nodes):
        return False
    # Branch on choosing 2 incident edges at vertex with fewest remaining candidates!
    # Track remaining degree needed (rem[v] in {0,1,2}) and selected edges.
    edges_all = sorted({(u, v) if u < v else (v, u) for u in nodes for v in adj[u]})
    inc = {v: [] for v in nodes}
    for ei, (u, v) in enumerate(edges_all):
        inc[u].append(ei)
        inc[v].append(ei)
    # Stateless recursive solver with unit propagation:
    def solve_clean(rem_d, dec_d):
        rem_d = dict(rem_d)
        dec_d = list(dec_d)
        while True:
            progressed = False
            for v in nodes:
                if rem_d[v] < 0:
                    return False
                undef = [ei for ei in inc[v] if dec_d[ei] == 0]
                if len(undef) < rem_d[v]:
                    return False
                if rem_d[v] == 0 and undef:
                    for ei in undef:
                        dec_d[ei] = -1
                    progressed = True
                elif len(undef) == rem_d[v] and undef:
                    for ei in undef:
                        dec_d[ei] = 1
                        u, w = edges_all[ei]
                        rem_d[u] -= 1
                        rem_d[w] -= 1
                    progressed = True
            if not progressed:
                break
        best_v = next((v for v in nodes if rem_d[v] > 0), None)
        if best_v is None:
            return True
        ei = next(e for e in inc[best_v] if dec_d[e] == 0)
        u, w = edges_all[ei]
        dec1 = list(dec_d); rem1 = dict(rem_d)
        dec1[ei] = 1; rem1[u] -= 1; rem1[w] -= 1
        if solve_clean(rem1, dec1):
            return True
        dec2 = list(dec_d); dec2[ei] = -1
        return solve_clean(rem_d, dec2)

    return solve_clean({v: 2 for v in nodes}, [0] * len(edges_all))


def solve_3sat(num_vars, clauses):
    for mask in range(1 << num_vars):
        assign = {x: bool((mask >> (x - 1)) & 1) for x in range(1, num_vars + 1)}
        if all(any(assign[abs(l)] == (l > 0) for l in cl) for cl in clauses):
            return assign
    return None


def construct_2factor(assign, clauses, meta):
    active = meta["active"]
    C1 = []
    for x in active:
        p_plus, p_minus = meta["var_paths"][x]
        C1.append(f"s_{x}")
        C1.extend(p_plus if assign[x] else p_minus)
        C1.append(f"t_{x}")
    C1.append(meta["w0"])
    C1_set = set(C1)

    selected = set()
    rest = []
    for j, cl in enumerate(clauses):
        r_star = next(r for r, l in enumerate(cl) if assign[abs(l)] == (l > 0))
        selected.add((j, r_star))
        p, q, d1, d2, d3, _, _ = meta["ports"][(j, r_star)]
        assert p not in C1_set and q not in C1_set
        rest.append([f"c_{j}", p, q])
        rest.append([d1, d2, d3])

    for (j, r), (p, q, d1, d2, d3, _, _) in meta["ports"].items():
        if (j, r) in selected:
            continue
        if p in C1_set:
            assert q in C1_set
            rest.append([d1, d2, d3])
        else:
            assert q not in C1_set
            rest.append([p, q, d2, d3, d1])
    return C1, rest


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
        sat = solve_3sat(nv, clauses)
        V, A, meta = build_reduction(nv, clauses)
        n_prime = len(meta["active"])
        assert len(V) == 2 * n_prime + 16 * len(clauses) + 1
        assert is_dag(V - {meta["w0"]}, A), "D - w0 not acyclic!"

        if sat is not None:
            C1, rest = construct_2factor(sat, clauses, meta)
            check_valid_2factor(V, A, C1, rest)

        # Independent check: enumerate ALL directed cycles C1 (must equal 2^{n'}!)
        dicycles = find_all_directed_cycles_through(V, A, meta["w0"])
        assert len(dicycles) == (1 << n_prime)
        UG_adj = {v: set() for v in V}
        for u, v in A:
            UG_adj[u].add(v)
            UG_adj[v].add(u)
        found = any(has_undirected_2factor(V - set(C1), UG_adj) for C1 in dicycles)
        assert found == (sat is not None), (name, found, sat)
        print(f"OK: {name} (|V|={len(V)}, |A|={len(A)}, dicycles={len(dicycles)}, sat={sat is not None}, d1_2f={found})")

    print("PASS")


if __name__ == "__main__":
    main()
