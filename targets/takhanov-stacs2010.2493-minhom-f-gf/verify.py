"""Exact zero-float verification for the counterexample to Takhanov (STACS 2010)
Section 9 Open Problem 1 (G_F conjecture for MinHom_F(Gamma)).

Uses pure integer arithmetic only (no floats, no true division).
"""

import collections
import itertools
import random

D = (0, 1, 2)
R = frozenset((x, y) for x in D for y in D if x + y >= 2)
UNARY = {0: frozenset((0,)), 1: frozenset((1,)), 2: frozenset((2,))}

# Strictly positive unary functions D -> Z_{>0}
F1 = {
    "f1": (1, 2, 3),
    "f2": (3, 2, 1),
}
F2 = {
    "f1": (1, 2, 3),
    "f2": (3, 2, 1),
    "f3": (1, 2, 1),
}


def digraph_G(F):
    arcs = set()
    for x in D:
        for y in D:
            if any(f[x] > f[y] for f in F.values()):
                arcs.add((x, y))
    return frozenset(arcs)


def check_rigid_core():
    endos = []
    for h in itertools.product(D, repeat=3):
        ok = True
        for d in D:
            if h[d] != d:
                ok = False
                break
        if ok:
            for x, y in R:
                if (h[x], h[y]) not in R:
                    ok = False
                    break
        if ok:
            endos.append(h)
    assert endos == [(0, 1, 2)], f"Expected rigid core, got endos={endos}"


def check_digraphs_equal():
    g1 = digraph_G(F1)
    g2 = digraph_G(F2)
    k3 = frozenset((x, y) for x in D for y in D if x != y)
    assert g1 == k3, f"G_F1 = {g1}"
    assert g2 == k3, f"G_F2 = {g2}"
    assert len(k3) == 6
    # Verify all function values are strictly positive integers
    for F in (F1, F2):
        for name, vals in F.items():
            for v in vals:
                assert isinstance(v, int) and v >= 1, (name, v)


def check_affine_and_frac_poly():
    # Every nonnegative combination of F1 is affine: 2*c(1) == c(0) + c(2).
    for w1 in range(7):
        for w2 in range(7):
            c = tuple(w1 * F1["f1"][x] + w2 * F1["f2"][x] for x in D)
            assert c == tuple((w1 - w2) * x + (w1 + 3 * w2) for x in D)
            assert 2 * c[1] == c[0] + c[2]

    # Binary fractional polymorphism (m1, m2) preserving R, constants, f1, f2,
    # but violating f3.
    m1 = {
        (0, 0): 0, (0, 1): 0, (0, 2): 1,
        (1, 0): 0, (1, 1): 1, (1, 2): 2,
        (2, 0): 1, (2, 1): 2, (2, 2): 2,
    }
    m2 = {
        (0, 0): 0, (0, 1): 1, (0, 2): 1,
        (1, 0): 1, (1, 1): 1, (1, 2): 1,
        (2, 0): 1, (2, 1): 1, (2, 2): 2,
    }
    for d in D:
        assert m1[(d, d)] == d and m2[(d, d)] == d
    for (x1, y1) in R:
        for (x2, y2) in R:
            assert (m1[(x1, x2)], m1[(y1, y2)]) in R
            assert (m2[(x1, x2)], m2[(y1, y2)]) in R
    for name, f in F1.items():
        for x in D:
            for y in D:
                assert f[m1[(x, y)]] + f[m2[(x, y)]] <= f[x] + f[y], name
    # f3 fails at (0, 2)
    f3 = F2["f3"]
    assert f3[m1[(0, 2)]] + f3[m2[(0, 2)]] == 4
    assert f3[0] + f3[2] == 2


def edmonds_karp_min_cut(num_nodes, cap_init, s, t):
    """Exact integer Edmonds-Karp max-flow; returns (flow_value, S_set)."""
    cap = [row[:] for row in cap_init]
    adj = [[] for _ in range(num_nodes)]
    for u in range(num_nodes):
        for v in range(num_nodes):
            if cap[u][v] > 0 or cap[v][u] > 0:
                adj[u].append(v)

    total = 0
    while True:
        parent = [-1] * num_nodes
        parent[s] = s
        q = collections.deque([s])
        while q and parent[t] == -1:
            u = q.popleft()
            for v in adj[u]:
                if parent[v] == -1 and cap[u][v] > 0:
                    parent[v] = u
                    q.append(v)
        if parent[t] == -1:
            break
        # Find bottleneck
        v = t
        push = None
        while v != s:
            u = parent[v]
            if push is None or cap[u][v] < push:
                push = cap[u][v]
            v = u
        v = t
        while v != s:
            u = parent[v]
            cap[u][v] -= push
            cap[v][u] += push
            v = u
        total += push

    s_side = {u for u in range(num_nodes) if parent[u] != -1}
    # Verify cut capacity equals flow
    cut_cap = 0
    for u in s_side:
        for v in range(num_nodes):
            if v not in s_side:
                cut_cap += cap_init[u][v]
    assert cut_cap == total
    return total, s_side


def solve_f1_poly(n, edges, unary_pins, weights):
    """Exact polynomial-time algorithm for MinHom_{F1}(Gamma).

    edges: iterable of (i, j) for constraints R(x_i, x_j).
    unary_pins: list of (i, d) for constraints x_i in {d}.
    weights: list of (w_f1, w_f2) for each i in 0..n-1.
    Returns (opt_cost, assignment) or None if infeasible.
    """
    dom = [set(D) for _ in range(n)]
    for i, d in unary_pins:
        dom[i].intersection_update({d})

    edge_list = list(edges)

    # Arc-consistency propagation
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if not dom[i]:
                return None
        for i, j in edge_list:
            new_i = {a for a in dom[i] if any((a, b) in R for b in dom[j])}
            if len(new_i) < len(dom[i]):
                dom[i] = new_i
                changed = True
            new_j = {b for b in dom[j] if any((a, b) in R for a in dom[i])}
            if len(new_j) < len(dom[j]):
                dom[j] = new_j
                changed = True

    for i in range(n):
        assert dom[i] in ({0}, {1}, {2}, {1, 2}, {0, 1, 2}), dom[i]

    assign = [None] * n
    slopes = [w1 - w2 for (w1, w2) in weights]
    rem_vars = []
    for i in range(n):
        if len(dom[i]) == 1:
            assign[i] = next(iter(dom[i]))
        elif slopes[i] <= 0:
            assign[i] = 2
        else:
            rem_vars.append(i)

    idx_map = {v: k for k, v in enumerate(rem_vars)}
    m = len(rem_vars)
    if m > 0:
        b_edges = set()
        for v in rem_vars:
            if dom[v] == {1, 2}:
                k = idx_map[v]
                b_edges.add((k, k))
        for i, j in edge_list:
            if i in idx_map and j in idx_map:
                ki = idx_map[i]
                kj = idx_map[j]
                b_edges.add((ki, kj))
                b_edges.add((kj, ki))

        sum_c = sum(slopes[v] for v in rem_vars)
        big_m = 1 + 2 * sum_c
        s = 2 * m
        t = 2 * m + 1
        num_nodes = 2 * m + 2
        cap = [[0] * num_nodes for _ in range(num_nodes)]
        for k, v in enumerate(rem_vars):
            c = slopes[v]
            assert c > 0
            cap[s][k] = c
            cap[m + k][t] = c
        for ki, kj in b_edges:
            cap[ki][m + kj] = big_m

        flow, s_side = edmonds_karp_min_cut(num_nodes, cap, s, t)
        assert flow < big_m
        for k, v in enumerate(rem_vars):
            in_u = k not in s_side      # U intersect T
            in_w = (m + k) in s_side    # W intersect S
            assign[v] = (1 if in_u else 0) + (1 if in_w else 0)

    # Verify feasibility and compute exact cost
    for i, d in unary_pins:
        assert assign[i] == d
    for i, j in edge_list:
        assert (assign[i], assign[j]) in R
    cost = sum(
        weights[i][0] * F1["f1"][assign[i]] + weights[i][1] * F1["f2"][assign[i]]
        for i in range(n)
    )
    return cost, tuple(assign)


def solve_f1_bruteforce(n, edges, unary_pins, weights):
    best = None
    for x in itertools.product(D, repeat=n):
        ok = True
        for i, d in unary_pins:
            if x[i] != d:
                ok = False
                break
        if not ok:
            continue
        for i, j in edges:
            if (x[i], x[j]) not in R:
                ok = False
                break
        if not ok:
            continue
        cost = sum(
            weights[i][0] * F1["f1"][x[i]] + weights[i][1] * F1["f2"][x[i]]
            for i in range(n)
        )
        if best is None or cost < best:
            best = cost
    return best


def check_f1_poly_vs_bruteforce():
    rng = random.Random(20102493)
    checked = 0

    # All 64 graphs (including self-loops) on n = 3
    pairs3 = [(0, 1), (0, 2), (1, 2), (0, 0), (1, 1), (2, 2)]
    for mask in range(1 << len(pairs3)):
        edges = [pairs3[b] for b in range(len(pairs3)) if (mask >> b) & 1]
        weights = [(rng.randint(1, 5), rng.randint(1, 5)) for _ in range(3)]
        pins = []
        if rng.randint(0, 2) == 0:
            pins.append((rng.randint(0, 2), rng.randint(0, 2)))
        res = solve_f1_poly(3, edges, pins, weights)
        bf = solve_f1_bruteforce(3, edges, pins, weights)
        if bf is None:
            assert res is None, (edges, pins, weights, res)
        else:
            assert res is not None and res[0] == bf, (edges, pins, weights, res, bf)
        checked += 1

    # Also test negative/zero weights and conflicting pins on n = 3
    for trial in range(30):
        edges = [p for p in pairs3 if rng.randint(0, 1) == 1]
        weights = [(rng.randint(-3, 5), rng.randint(-3, 5)) for _ in range(3)]
        pins = [(rng.randint(0, 2), rng.randint(0, 2)) for _ in range(rng.randint(0, 2))]
        res = solve_f1_poly(3, edges, pins, weights)
        bf = solve_f1_bruteforce(3, edges, pins, weights)
        if bf is None:
            assert res is None
        else:
            assert res is not None and res[0] == bf
        checked += 1

    # All 64 simple graphs on n = 4
    pairs4_simple = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for mask in range(1 << len(pairs4_simple)):
        edges = [pairs4_simple[b] for b in range(len(pairs4_simple)) if (mask >> b) & 1]
        weights = [(rng.randint(1, 6), rng.randint(1, 6)) for _ in range(4)]
        res = solve_f1_poly(4, edges, [], weights)
        bf = solve_f1_bruteforce(4, edges, [], weights)
        assert res is not None and res[0] == bf
        checked += 1

    # 40 random instances on n = 4 with self-loops, pins, arbitrary weights
    pairs4_all = pairs4_simple + [(i, i) for i in range(4)]
    for trial in range(40):
        edges = [p for p in pairs4_all if rng.randint(0, 2) == 0]
        weights = [(rng.randint(0, 7), rng.randint(0, 7)) for _ in range(4)]
        pins = [(rng.randint(0, 3), rng.randint(0, 2)) for _ in range(rng.randint(0, 2))]
        res = solve_f1_poly(4, edges, pins, weights)
        bf = solve_f1_bruteforce(4, edges, pins, weights)
        if bf is None:
            assert res is None
        else:
            assert res is not None and res[0] == bf
        checked += 1

    # 30 random instances on n = 5 with self-loops and pins
    pairs5_all = [(i, j) for i in range(5) for j in range(i, 5)]
    for trial in range(30):
        edges = [p for p in pairs5_all if rng.randint(0, 3) == 0]
        weights = [(rng.randint(1, 8), rng.randint(1, 8)) for _ in range(5)]
        pins = [(rng.randint(0, 4), rng.randint(0, 2)) for _ in range(rng.randint(0, 2))]
        res = solve_f1_poly(5, edges, pins, weights)
        bf = solve_f1_bruteforce(5, edges, pins, weights)
        if bf is None:
            assert res is None
        else:
            assert res is not None and res[0] == bf
        checked += 1

    return checked


def verify_vc_reduction_instance(n, edges):
    w1, w2, w3 = 2, 1, 2 * n + 1
    assert w1 >= 1 and w2 >= 1 and w3 >= 1
    local = tuple(
        w1 * F2["f1"][a] + w2 * F2["f2"][a] + w3 * F2["f3"][a]
        for a in D
    )
    assert local == (2 * n + 6, 4 * n + 8, 2 * n + 8), local
    assert local[1] - local[2] == 2 * n

    # Exact minimum vertex cover size
    tau = None
    for mask in range(1 << n):
        ok = True
        for i, j in edges:
            if not (((mask >> i) & 1) or ((mask >> j) & 1)):
                ok = False
                break
        if ok:
            sz = mask.bit_count()
            if tau is None or sz < tau:
                tau = sz

    expected_opt = n * (2 * n + 6) + 2 * tau

    # Exact brute force over all 3^n assignments to MinHom_{F2}({R})
    best = None
    opts = []
    for x in itertools.product(D, repeat=n):
        ok = True
        for i, j in edges:
            if (x[i], x[j]) not in R:
                ok = False
                break
        if not ok:
            continue
        cost = sum(local[a] for a in x)
        if best is None or cost < best:
            best = cost
            opts = [x]
        elif cost == best:
            opts.append(x)

    assert best == expected_opt, (n, edges, best, expected_opt)
    for x in opts:
        assert all(a in (0, 2) for a in x), (n, edges, x)
        cover = {i for i in range(n) if x[i] == 2}
        assert len(cover) == tau
        for i, j in edges:
            assert i in cover or j in cover
    return expected_opt


def check_f2_vc_reduction():
    checked = 0
    # Canonical cases: n=1 empty, K_2, K_3, C_5
    assert verify_vc_reduction_instance(1, []) == 8
    assert verify_vc_reduction_instance(2, [(0, 1)]) == 22
    assert verify_vc_reduction_instance(3, [(0, 1), (0, 2), (1, 2)]) == 40
    assert verify_vc_reduction_instance(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]) == 86
    checked += 4

    # All 64 simple graphs on n = 4
    pairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for mask in range(1 << len(pairs4)):
        edges = [pairs4[b] for b in range(len(pairs4)) if (mask >> b) & 1]
        verify_vc_reduction_instance(4, edges)
        checked += 1

    # 20 random simple graphs on n = 5 and 10 on n = 6
    rng = random.Random(201002493)
    for n, trials in ((5, 20), (6, 10)):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for _ in range(trials):
            edges = [p for p in pairs if rng.randint(0, 1) == 1]
            verify_vc_reduction_instance(n, edges)
            checked += 1

    return checked


def main():
    check_rigid_core()
    check_digraphs_equal()
    check_affine_and_frac_poly()
    n_f1 = check_f1_poly_vs_bruteforce()
    n_f2 = check_f2_vc_reduction()
    print(f"OK rigid_core=True G_F1=G_F2=K3 frac_poly=True f1_instances={n_f1} f2_vc_instances={n_f2}")


if __name__ == "__main__":
    main()
