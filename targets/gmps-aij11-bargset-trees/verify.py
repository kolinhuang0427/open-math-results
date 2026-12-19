#!/usr/bin/env python3
"""
Exact zero-float verifier for Greco-Malizia-Palopoli-Scarcello (AIJ 2011, Table 3, Row 3):
coNP-hardness of In-BargainingSet on diameter-3 trees (treewidth 1) with binary-encoded
integer weights and strictly positive integer imputations (hence also acyclic agent-graph
and incidence-graph MC-nets).

Uses fractions.Fraction and int exclusively (zero floats, zero scipy).
"""

import ast
import random
from fractions import Fraction


def eval_tree_game(edges, S):
    return sum(w for u, v, w in edges if u in S and v in S)


def excess(edges, x, S):
    return eval_tree_game(edges, S) - sum(x[u] for u in S)


def check_tree(n, edges):
    assert len(edges) == n - 1
    adj = {u: [] for u in range(n)}
    for u, v, _ in edges:
        assert u != v
        adj[u].append(v)
        adj[v].append(u)
    # Connectivity
    vis = {0}
    stack = [0]
    while stack:
        c = stack.pop()
        for nb in adj[c]:
            if nb not in vis:
                vis.add(nb)
                stack.append(nb)
    assert len(vis) == n
    # Diameter <= 3
    for src in range(n):
        dist = {src: 0}
        q = [src]
        for cur in q:
            for nb in adj[cur]:
                if nb not in dist:
                    dist[nb] = dist[cur] + 1
                    q.append(nb)
        assert max(dist.values()) <= 3, f"Diameter > 3 from {src}: {dist}"


def check_ig_tree(n, edges):
    """1-subdivision of G is the incidence graph IG(M_G) of the equivalent 2-literal MC-net."""
    # Vertices: 0..n-1 players, n..n+|E|-1 rules
    n_ig = n + len(edges)
    ig_edges = []
    for idx, (u, v, w) in enumerate(edges):
        r = n + idx
        ig_edges.append((u, r, 0))
        ig_edges.append((v, r, 0))
    assert len(ig_edges) == 2 * (n - 1) == n_ig - 1
    adj = {k: [] for k in range(n_ig)}
    for u, v, _ in ig_edges:
        adj[u].append(v)
        adj[v].append(u)
    vis = {0}
    st = [0]
    while st:
        c = st.pop()
        for nb in adj[c]:
            if nb not in vis:
                vis.add(nb)
                st.append(nb)
    assert len(vis) == n_ig


def knapsack_to_tree(p_list, v_list, P_max, V_min):
    items = [(p, v) for p, v in zip(p_list, v_list) if p <= P_max]
    ps = [p for p, _ in items]
    vs = [v for _, v in items]
    m = len(ps)
    if m == 0 or V_min > sum(vs):
        return None  # trivial NO -> 2-vertex game
    S_v = sum(vs)
    M = S_v + 1
    V_star = V_min - 1
    P_star = M * P_max + 1
    B = P_star + V_star
    # 0=a, 1=i, 2=j, 3..m+2 = u_0..u_{m-1}
    n = m + 3
    x = [V_star + 1, 1, S_v - V_star] + [M * p for p in ps]
    edges = [
        (0, 1, B + V_star + 2),
        (1, 2, -(B + V_star)),
    ]
    for r in range(m):
        edges.append((2, 3 + r, M * ps[r] + vs[r]))
    return {
        "n": n, "m": m, "edges": edges, "x": x,
        "ps": ps, "vs": vs, "P_max": P_max, "V_min": V_min,
        "S_v": S_v, "M": M, "V_star": V_star, "P_star": P_star, "B": B,
    }


def solve_knapsack(p_list, v_list, P_max, V_min):
    m = len(p_list)
    for mask in range(1 << m):
        if sum(p_list[r] for r in range(m) if (mask >> r) & 1) <= P_max and \
           sum(v_list[r] for r in range(m) if (mask >> r) & 1) >= V_min:
            return [r for r in range(m) if (mask >> r) & 1]
    return None


def verify_instance(p_list, v_list, P_max, V_min, rng):
    G = knapsack_to_tree(p_list, v_list, P_max, V_min)
    wit_A = solve_knapsack(p_list, v_list, P_max, V_min)
    if G is None:
        assert wit_A is None
        return "trivial_no"

    n, m, edges, x = G["n"], G["m"], G["edges"], G["x"]
    ps, vs, M, V_star, B, S_v = G["ps"], G["vs"], G["M"], G["V_star"], G["B"], G["S_v"]

    # 1. Tree, diameter <= 3, IG(M_G) is also a tree (tw = 1)!
    check_tree(n, edges)
    check_ig_tree(n, edges)

    # 2. Strictly positive integer imputation (v({k}) = 0 < x_k, sum(x) = v(N))
    assert all(isinstance(v, int) and v > 0 for v in x)
    assert sum(x) == eval_tree_game(edges, set(range(n)))
    for k in range(n):
        assert eval_tree_game(edges, {k}) == 0

    # 3. Exhaustively verify the 2-type classification of ALL proper subsets Q with e(Q, x) >= 0!
    for mask in range(1, (1 << n) - 1):  # all nonempty proper subsets
        Q = {u for u in range(n) if (mask >> u) & 1}
        eQ = excess(edges, x, Q)
        if eQ >= 0:
            if 1 in Q:
                assert 2 not in Q and 0 in Q, f"Bad Type I: Q={Q}, eQ={eQ}"
                A = [r for r in range(m) if (3 + r) in Q]
                assert eQ == B - sum(M * ps[r] for r in A)
            else:
                assert 2 in Q and 0 not in Q, f"Bad Type II: Q={Q}, eQ={eQ}"
                missing_v = sum(vs[r] for r in range(m) if (3 + r) not in Q)
                assert eQ == V_star - missing_v

    if wit_A is not None:
        # 4. Forward direction: construct exact rational justified objection (y, S) of i=1 vs j=2!
        # Map wit_A indices back into filtered ps/vs
        filt_items = [(p, v) for p, v in zip(p_list, v_list) if p <= P_max]
        # Solve directly on filtered list for exact A
        A = solve_knapsack(ps, vs, P_max, V_min)
        assert A is not None
        S = {0, 1} | {3 + r for r in A}
        eS = excess(edges, x, S)
        sum_v_A = sum(vs[r] for r in A)
        assert sum_v_A >= V_min == V_star + 1
        assert sum(ps[r] for r in A) <= P_max
        target_sum = Fraction(2 * V_star + 1, 2)  # V* + 1/2
        deltas = {}
        for r in A:
            sr = target_sum * Fraction(vs[r], sum_v_A)
            assert Fraction(0) < sr < Fraction(vs[r])
            deltas[3 + r] = sr
        rem = Fraction(eS) - sum(deltas.values(), Fraction(0))
        assert rem >= Fraction(1, 2)
        deltas[0] = rem / 2
        deltas[1] = rem / 2
        assert all(d > 0 for d in deltas.values())
        assert sum(deltas.values(), Fraction(0)) == Fraction(eS)
        y = {k: Fraction(x[k]) + deltas[k] for k in S}
        assert sum(y.values(), Fraction(0)) == Fraction(eval_tree_game(edges, S))

        # Exhaustively verify NO coalition T in I_{j=2, i=1} can counterobject!
        for mask in range(1 << n):
            if not ((mask >> 2) & 1) or ((mask >> 1) & 1):
                continue
            T = {u for u in range(n) if (mask >> u) & 1}
            need = sum((y[k] for k in T & S), Fraction(0)) + sum((Fraction(x[k]) for k in T - S), Fraction(0))
            assert Fraction(eval_tree_game(edges, T)) < need, f"Counterobjection found: T={T}"
        return "yes"
    else:
        # 5. Converse direction: verify the proof's EXACT counterobjection for every (p, q, S)
        #    and 10 random positive rational splits delta summing to e(S, x)!
        for p in range(n):
            for q in range(n):
                if p == q:
                    continue
                for mask in range(1, (1 << n) - 1):
                    if not ((mask >> p) & 1) or ((mask >> q) & 1):
                        continue
                    S = {u for u in range(n) if (mask >> u) & 1}
                    eS = excess(edges, x, S)
                    if eS <= 0:
                        continue
                    if 1 not in S:
                        # Type II: explicit disjoint counterobjection!
                        assert 2 in S and 0 not in S and q != 2
                        T = {0, 1} if q in (0, 1) else {0, 1, q}
                        assert p in S and q in T and p not in T and not (S & T)
                        assert excess(edges, x, T) >= 1
                    else:
                        # Type I: S = {0, 1} U {3+r : r in A}, q in {2} U {3+r : r not in A}
                        A = [r for r in range(m) if (3 + r) in S]
                        rp = (p - 3) if p >= 3 else None
                        A_prime = [r for r in A if r != rp]
                        # Since Knapsack = NO, either sum p_r >= P_max + 1 OR sum v_r <= V_min - 1 = V*!
                        sp = sum(ps[r] for r in A)
                        sv = sum(vs[r] for r in A)
                        assert sp >= P_max + 1 or sv <= V_star
                        # Verify with 10 random strictly positive rational splits delta (incl. heavy on one leaf)!
                        S_list = sorted(S)
                        for sample_idx in range(10):
                            if sample_idx == 0 and A_prime:
                                # Adversarial split: dump almost all budget on first leaf of A_prime!
                                wts = [1] * len(S_list)
                                wts[S_list.index(3 + A_prime[0])] = 1000 * len(S_list)
                            else:
                                wts = [rng.randint(1, 20) for _ in S_list]
                            sw = sum(wts)
                            deltas = {u: Fraction(eS * w, sw) for u, w in zip(S_list, wts)}
                            # Check proof's exact counterobjection: either T* or T_eff!
                            T_star = {2} | {3 + r for r in range(m) if r != rp}
                            assert q in T_star and p not in T_star and 1 not in T_star
                            # Build T_eff dropping {r in A' : delta_{u_r} > v_r}
                            dropped = {r for r in A_prime if deltas[3 + r] > Fraction(vs[r])}
                            T_eff = {2} | {3 + r for r in range(m) if r != rp and r not in dropped}
                            assert q in T_eff and p not in T_eff and 1 not in T_eff
                            ok_star = Fraction(excess(edges, x, T_star)) >= sum((deltas[k] for k in T_star & S), Fraction(0))
                            ok_eff = Fraction(excess(edges, x, T_eff)) >= sum((deltas[k] for k in T_eff & S), Fraction(0))
                            assert ok_star or ok_eff, (
                                f"Neither T* nor T_eff counterobjected! p={p},q={q},A={A},sp={sp},sv={sv}"
                            )
        return "no"


def main():
    with open(__file__) as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))]
    assert not floats, f"Floats found: {floats}"

    rng = random.Random(20261212)
    counts = {"yes": 0, "no": 0, "trivial_no": 0}

    # Edge cases explicitly tested
    edge_cases = [
        ([5], [3], 2, 1),          # all items filtered -> trivial NO
        ([2], [3], 2, 4),          # V_min > S_v -> trivial NO
        ([2], [3], 2, 3),          # m=1 exact YES
        ([2], [3], 2, 1),          # m=1 loose YES
        ([2, 3], [2, 2], 4, 4),    # NO: cannot fit both
        ([2, 3, 4], [2, 3, 4], 5, 6),  # NO: best feasible value is 5 < 6
        ([2, 3, 4], [2, 3, 4], 5, 5),  # YES: {0, 1} gives p=5, v=5
    ]
    for p_l, v_l, pm, vm in edge_cases:
        res = verify_instance(p_l, v_l, pm, vm, rng)
        counts[res] += 1

    # Check trivial 2-vertex fallback game is indeed in the bargaining set
    assert excess([(0, 1, 2)], [1, 1], {0}) == -1 and excess([(0, 1, 2)], [1, 1], {1}) == -1

    # 80 random instances (m = 1..5), incl. both YES and NO and boundary P_max = max(p)
    for _ in range(80):
        m = rng.randint(1, 5)
        p_l = [rng.randint(1, 6) for _ in range(m)]
        v_l = [rng.randint(1, 6) for _ in range(m)]
        pm = rng.randint(1, sum(p_l))
        vm = rng.randint(1, sum(v_l) + 1)
        res = verify_instance(p_l, v_l, pm, vm, rng)
        counts[res] += 1

    # Large-integer binary-weight sanity test (m=3, 30-digit integers!)
    BIG = 10**30
    res_big_yes = verify_instance([2 * BIG + 1, 3 * BIG, 4 * BIG], [BIG, 2 * BIG, 2 * BIG], 5 * BIG + 1, 3 * BIG, rng)
    res_big_no = verify_instance([2 * BIG + 1, 3 * BIG, 4 * BIG], [BIG, 2 * BIG, 2 * BIG], 5 * BIG, 3 * BIG, rng)
    assert res_big_yes == "yes" and res_big_no == "no"

    print(f"PASS: 87+2 instances (counts={counts}, big_yes={res_big_yes}, big_no={res_big_no}):")
    print("  - Diameter <= 3 tree & IG(M_G) tree (tw = 1) verified on every instance")
    print("  - Strictly positive integer imputation verified on every instance")
    print("  - Exhaustive 2-type classification verified over ALL proper subsets Q")
    print("  - Forward exact rational justified objection (zero counterobjections over all T) verified on all YES")
    print("  - Converse exact proof counterobjections (T* or T_eff) verified on all NO & adversarial splits")
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()
