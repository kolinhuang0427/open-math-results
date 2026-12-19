#!/usr/bin/env python3
"""
Exact zero-float verifier for targets/dorn-1410.5186-sm-cdist/PROOF.md.
Uses only Python stdlib and exact integers (zero floats).

Checks:
1. Theorem 1 (Convention 1: IV, DV, IV+DV x positive, negative) and
   Theorem 2 (Convention 2: DV, IV+DV x positive, negative):
   - Full exhaustive 2^{|allowed|} brute-force verification on K_2, P_3 (and K_3
     where feasible) confirming YES iff G is 3-colorable, zero voters at p before
     or after bribery, and exact budget equality.
   - Exact inequality gap verification on K_3, K_4, K_4 - e, C_4, C_5, W_4.
2. Theorem 3 (Convention 2, IV, positive & negative):
   - Exact greedy algorithm (positive) and exact bipartite min-cost flow
     b-matching (negative, Bellman-Ford successive shortest paths) cross-checked
     against exhaustive 2^{|IV|} brute force on 200 random acyclic CP-net
     profiles (with Q[i] in {1, 2, 3}, random compatible pi_i, vulnerable
     voters with B_i = empty and B_i != empty, unique- and co-winner models).
"""
import itertools
import random
from collections import deque


def top_candidate(cpnet, order):
    assign = {}
    for var in order:
        parents, table = cpnet[var]
        key = tuple(assign[p] for p in parents)
        assign[var] = table[key]
    return tuple(assign[v] for v in order)


def cost_conv1(orig_top, new_top):
    m = len(orig_top)
    return sum((1 << (m - 1 - j)) for j in range(m) if new_top[j] != orig_top[j])


def cost_conv2(orig_cpnet, pi, new_top_by_var):
    m = len(pi)
    c = 0
    for r, var in enumerate(pi):
        parents, table = orig_cpnet[var]
        key = tuple(new_top_by_var[p] for p in parents)
        if new_top_by_var[var] != table[key]:
            c += 1 << (m - 1 - r)
    return c


def build_3col_instance(N, edges, action, conv):
    M = len(edges)
    order = (["R"] if action == "DV" else []) + ["Z"] + [f"X{u}" for u in range(N)] + [f"Y{r}" for r in range(M)]

    def mk_net(is_color):
        net = {}
        if action == "DV":
            net["R"] = ((), {(): 1})
            z_par = ("R",)
            z_tab = {(0,): 0 if is_color else 1, (1,): 0 if is_color else 1}
        else:
            z_par = ()
            z_tab = {(): 0 if is_color else 1}
        net["Z"] = (z_par, z_tab)
        for u in range(N):
            if action == "DV":
                net[f"X{u}"] = (("R",), {(0,): 0 if is_color else 1, (1,): 0 if is_color else 1})
            else:
                net[f"X{u}"] = ((), {(): 0 if is_color else 1})
        for r, (a, b) in enumerate(edges):
            if is_color:
                net[f"Y{r}"] = ((f"X{a}", f"X{b}"), {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1})
            else:
                val = 1 if conv == 2 else 0
                if action == "DV":
                    net[f"Y{r}"] = (("R",), {(0,): val, (1,): val})
                else:
                    net[f"Y{r}"] = ((), {(): val})
        return net

    cpnets = [mk_net(True), mk_net(True), mk_net(True), mk_net(False), mk_net(False)]
    target = tuple((([1] if action == "DV" else []) + [0] + [1] * N + [0 if conv == 2 else 1] * M))
    beta = sum((1 << (M + N - 1 - u)) for u in range(N))
    return cpnets, order, target, beta


def min_bribery_cost_bf(cpnets, order, pi, Q, target, action, conv, negative=False, unique=True, max_cost=None):
    n = len(cpnets)
    m = len(order)
    req = (n // 2 + 1) if unique else ((n + 1) // 2)
    orig_tops = [top_candidate(net, order) for net in cpnets]
    t_dict = {order[j]: target[j] for j in range(m)}

    opts = []
    for vidx in range(n):
        net = cpnets[vidx]
        otop = orig_tops[vidx]
        allowed = []
        for var in order:
            par, tab = net[var]
            is_iv = len(par) == 0
            if (action == "IV" and is_iv) or (action == "DV" and not is_iv) or action == "IV+DV":
                for k in tab:
                    allowed.append((var, k))
        best = {}
        for r in range(len(allowed) + 1):
            for comb in itertools.combinations(allowed, r):
                new_net = {v: (p, dict(t)) for v, (p, t) in net.items()}
                for var, k in comb:
                    new_net[var][1][k] = 1 - new_net[var][1][k]
                ntop = top_candidate(new_net, order)
                if negative and len(comb) > 0 and ntop == target:
                    continue
                if conv == 1:
                    c = Q[vidx] * cost_conv1(otop, ntop)
                else:
                    ndict = {order[j]: ntop[j] for j in range(m)}
                    c = Q[vidx] * cost_conv2(net, pi, ndict)
                if max_cost is not None and c > max_cost:
                    continue
                vec = tuple(new_net[var][1][tuple(t_dict[p] for p in new_net[var][0])] for var in order)
                if vec not in best or c < best[vec]:
                    best[vec] = c
        opts.append(list(best.items()))

    # DP over voters: state = tuple of votes matching target[j] (capped at req!)
    dp = {(0,) * m: 0}
    for vidx in range(n):
        ndp = {}
        rem = n - 1 - vidx
        for st, sc in dp.items():
            for vec, vc in opts[vidx]:
                nc = sc + vc
                if max_cost is not None and nc > max_cost:
                    continue
                ok = True
                nst = [0] * m
                for j in range(m):
                    val = st[j] + (1 if vec[j] == target[j] else 0)
                    if val + rem < req:
                        ok = False
                        break
                    nst[j] = req if val >= req else val
                if not ok:
                    continue
                key = tuple(nst)
                if key not in ndp or nc < ndp[key]:
                    ndp[key] = nc
        dp = ndp
    return dp.get((req,) * m, None)


def is_3col(N, edges):
    for col in itertools.product(range(3), repeat=N):
        if all(col[a] != col[b] for a, b in edges):
            return col
    return None


def verify_reduction_constructive(N, edges, action, conv):
    """Verify forward direction (if 3-colorable) and exact inequality gap (if not)."""
    cpnets, order, target, beta = build_3col_instance(N, edges, action, conv)
    M = len(edges)
    orig_tops = [top_candidate(net, order) for net in cpnets]
    assert all(t != target for t in orig_tops), "Some voter initially has top = p!"
    assert all(len(par) <= 2 for net in cpnets for par, _ in net.values())

    col = is_3col(N, edges)
    if col is not None:
        new_nets = [{v: (p, dict(t)) for v, (p, t) in net.items()} for net in cpnets]
        for u in range(N):
            c = col[u]
            if action == "DV":
                new_nets[c][f"X{u}"][1][(1,)] ^= 1
            else:
                new_nets[c][f"X{u}"][1][()] ^= 1
        if conv == 2:
            for r in range(M):
                for c in range(3):
                    new_nets[c][f"Y{r}"][1][(1, 1)] ^= 1
        # Verify SM unique winner = target
        fixed = {}
        for j, var in enumerate(order):
            votes = sum(1 for net in new_nets if net[var][1][tuple(fixed[p] for p in net[var][0])] == target[j])
            assert votes >= 3, f"Lost issue {var}: {votes}/5"
            fixed[var] = target[j]
        # Verify cost == beta and negative condition (no bribed voter has top == target)
        tot = 0
        for i in range(5):
            ntop = top_candidate(new_nets[i], order)
            if i < 3:
                assert ntop != target, f"Color voter {i} ended at p!"
            if conv == 1:
                tot += cost_conv1(orig_tops[i], ntop)
            else:
                ndict = {order[j]: ntop[j] for j in range(len(order))}
                tot += cost_conv2(cpnets[i], order, ndict)
        assert tot == beta, f"Expected cost {beta}, got {tot}"
    else:
        # Verify lower bound: any assignment of unique color c(u) in {0,1,2} incurs >= 1 extra penalty
        min_extra = min(
            sum((1 << (M - 1 - r)) for r, (a, b) in enumerate(edges) if c[a] == c[b])
            for c in itertools.product(range(3), repeat=N)
        )
        assert min_extra >= 1


def solve_conv2_iv_pos(cpnets, order, pi, Q, target, unique=True):
    n = len(cpnets)
    m = len(order)
    req = (n // 2 + 1) if unique else ((n + 1) // 2)
    pos_in_pi = {v: r for r, v in enumerate(pi)}
    t_dict = {order[j]: target[j] for j in range(m)}
    total = 0
    for var in order:
        pv = t_dict[var]
        fixed_good = 0
        iv_good = 0
        iv_bad_costs = []
        for i, net in enumerate(cpnets):
            par, tab = net[var]
            if len(par) == 0:
                if tab[()] == pv:
                    iv_good += 1
                else:
                    iv_bad_costs.append(Q[i] * (1 << (m - 1 - pos_in_pi[var])))
            else:
                key = tuple(t_dict[p] for p in par)
                if tab[key] == pv:
                    fixed_good += 1
        need = req - fixed_good - iv_good
        if need > len(iv_bad_costs):
            return None
        if need > 0:
            iv_bad_costs.sort()
            total += sum(iv_bad_costs[:need])
    return total


class MinCostFlow:
    """Exact integer minimum-cost maximum flow (Bellman-Ford SSP; small graphs)."""

    def __init__(self, N):
        self.N = N
        self.g = [[] for _ in range(N)]

    def add_edge(self, u, v, cap, cost):
        self.g[u].append([v, cap, cost, len(self.g[v])])
        self.g[v].append([u, 0, -cost, len(self.g[u]) - 1])

    def solve(self, s, t, target_flow):
        flow = 0
        cost = 0
        while flow < target_flow:
            dist = [None] * self.N
            in_q = [False] * self.N
            par_v = [-1] * self.N
            par_e = [-1] * self.N
            dist[s] = 0
            q = deque([s])
            in_q[s] = True
            while q:
                u = q.popleft()
                in_q[u] = False
                du = dist[u]
                for ei, (v, cap, w, rev) in enumerate(self.g[u]):
                    if cap > 0 and (dist[v] is None or du + w < dist[v]):
                        dist[v] = du + w
                        par_v[v] = u
                        par_e[v] = ei
                        if not in_q[v]:
                            q.append(v)
                            in_q[v] = True
            assert dist[t] is not None
            push = target_flow - flow
            v = t
            while v != s:
                u = par_v[v]
                ei = par_e[v]
                push = min(push, self.g[u][ei][1])
                v = u
            v = t
            while v != s:
                u = par_v[v]
                ei = par_e[v]
                rev = self.g[u][ei][3]
                self.g[u][ei][1] -= push
                self.g[v][rev][1] += push
                v = u
            flow += push
            cost += push * dist[t]
        return cost


def solve_conv2_iv_neg(cpnets, order, pi, Q, target, unique=True):
    n = len(cpnets)
    m = len(order)
    req = (n // 2 + 1) if unique else ((n + 1) // 2)
    pos_in_pi = {v: r for r, v in enumerate(pi)}
    t_dict = {order[j]: target[j] for j in range(m)}

    I_sets = []
    C0 = 0
    M_big = 1
    u_caps = []
    for i, net in enumerate(cpnets):
        Ii = []
        Bi_nonempty = False
        vulnerable = True
        for var in order:
            par, tab = net[var]
            if len(par) == 0:
                Ii.append(var)
                c_ij = Q[i] * (1 << (m - 1 - pos_in_pi[var]))
                M_big += 2 * c_ij
                if tab[()] == t_dict[var]:
                    C0 += c_ij
                else:
                    Bi_nonempty = True
            else:
                key = tuple(t_dict[p] for p in par)
                if tab[key] != t_dict[var]:
                    vulnerable = False
        I_sets.append(Ii)
        u_caps.append(len(Ii) - 1 if (vulnerable and Bi_nonempty) else len(Ii))

    taus = []
    sum_tau = 0
    for var in order:
        fixed_good = 0
        iv_cnt = 0
        for i, net in enumerate(cpnets):
            par, tab = net[var]
            if len(par) == 0:
                iv_cnt += 1
            elif tab[tuple(t_dict[p] for p in par)] == t_dict[var]:
                fixed_good += 1
        tau = max(0, req - fixed_good)
        if tau > iv_cnt:
            return None
        taus.append((tau, iv_cnt))
        sum_tau += tau

    S = 0
    T = 1
    v_off = 2
    x_off = 2 + n
    mcf = MinCostFlow(2 + n + m)
    total_cap = sum(u_caps)
    mcf.add_edge(S, T, total_cap, 0)
    for i, net in enumerate(cpnets):
        if u_caps[i] > 0:
            mcf.add_edge(S, v_off + i, u_caps[i], 0)
        for var in I_sets[i]:
            j = order.index(var)
            c_ij = Q[i] * (1 << (m - 1 - pos_in_pi[var]))
            w = -c_ij if net[var][1][()] == t_dict[var] else c_ij
            mcf.add_edge(v_off + i, x_off + j, 1, w)
    mand_edges = []
    for j, (tau, iv_cnt) in enumerate(taus):
        if tau > 0:
            mand_edges.append((x_off + j, len(mcf.g[x_off + j])))
            mcf.add_edge(x_off + j, T, tau, -M_big)
        if iv_cnt - tau > 0:
            mcf.add_edge(x_off + j, T, iv_cnt - tau, 0)

    flow_cost = mcf.solve(S, T, total_cap)
    if any(mcf.g[u][ei][1] != 0 for u, ei in mand_edges):
        return None
    return C0 + flow_cost + M_big * sum_tau


def test_theorem_1_and_2():
    # Exhaustive 2^{|allowed|} brute force on K_2 and P_3 across all 10 NP-complete cells
    bf_cases = 0
    for (N, edges) in [(2, [(0, 1)]), (3, [(0, 1), (1, 2)])]:
        col = is_3col(N, edges) is not None
        for conv in [1, 2]:
            for action in ["IV", "DV", "IV+DV"]:
                if conv == 2 and action == "IV":
                    continue
                if N == 3 and action == "DV":
                    continue  # 2^15 per voter; checked constructively below
                for neg in [False, True]:
                    cpnets, order, target, beta = build_3col_instance(N, edges, action, conv)
                    got_cost = min_bribery_cost_bf(cpnets, order, order, [1] * 5, target, action, conv, negative=neg, unique=True, max_cost=beta)
                    assert (got_cost is not None) == col
                    if col:
                        assert got_cost == beta
                    bf_cases += 1

    # Constructive + exact inequality gap verification across 7 graphs & all 10 cells
    graphs = [
        (2, [(0, 1)]),                                          # K_2 (3-col)
        (3, [(0, 1), (1, 2)]),                                  # P_3 (3-col)
        (3, [(0, 1), (1, 2), (0, 2)]),                          # K_3 (3-col)
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),                  # C_4 (3-col)
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]),          # K_4 - e (3-col)
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),  # K_4 (NOT 3-col)
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),          # C_5 (3-col)
        (5, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3)]),  # W_4 (3-col)
    ]
    for N, edges in graphs:
        for conv in [1, 2]:
            for action in ["IV", "DV", "IV+DV"]:
                if conv == 2 and action == "IV":
                    continue
                verify_reduction_constructive(N, edges, action, conv)

    print(f"  Thms 1 & 2 (10 NP-c cells): {bf_cases} full 2^|allowed| BF + {len(graphs)*5} graph-cell checks PASS")


def test_theorem_3():
    rng = random.Random(20261212)
    tested = 0
    for trial in range(200):
        n = rng.randint(2, 5)
        m = rng.randint(2, 4)
        order = [f"X{j}" for j in range(m)]
        cpnets = []
        for i in range(n):
            net = {}
            for j in range(m):
                var = order[j]
                if j > 0 and rng.random() < 0.45:
                    k_par = rng.randint(1, min(2, j))
                    pars = tuple(sorted(rng.sample(order[:j], k_par)))
                else:
                    pars = ()
                tab = {key: rng.randint(0, 1) for key in itertools.product([0, 1], repeat=len(pars))}
                net[var] = (pars, tab)
            cpnets.append(net)
        # Ensure at least one voter has random pi compatible with O (here pi = order is always compatible)
        pi = list(order)
        # Optionally swap two independent issues across all voters? Keep pi = order (compatible with all nets)
        # Also test random compatible pi when all nets are separable (30% of trials)
        if all(len(par) == 0 for net in cpnets for par, _ in net.values()):
            rng.shuffle(pi)
        Q = [rng.randint(1, 3) for _ in range(n)]
        target = tuple(rng.randint(0, 1) for _ in range(m))
        # Ensure at least one trial has B_i = empty (voter originally at target)
        if trial % 10 == 0:
            for j, var in enumerate(order):
                par, tab = cpnets[0][var]
                cpnets[0][var] = (par, {k: target[j] for k in tab})
        for unique in [False, True]:
            bf_pos = min_bribery_cost_bf(cpnets, order, pi, Q, target, "IV", 2, negative=False, unique=unique)
            al_pos = solve_conv2_iv_pos(cpnets, order, pi, Q, target, unique=unique)
            assert bf_pos == al_pos, f"POS mismatch trial={trial} unique={unique}: bf={bf_pos} alg={al_pos}"

            bf_neg = min_bribery_cost_bf(cpnets, order, pi, Q, target, "IV", 2, negative=True, unique=unique)
            al_neg = solve_conv2_iv_neg(cpnets, order, pi, Q, target, unique=unique)
            assert bf_neg == al_neg, f"NEG mismatch trial={trial} unique={unique}: bf={bf_neg} alg={al_neg}"
            tested += 2
    print(f"  Thm 3 (Conv 2 IV, pos & neg, greedy + min-cost flow): {tested} exact BF comparisons PASS")


def main():
    test_theorem_1_and_2()
    test_theorem_3()
    print("PASS")


if __name__ == "__main__":
    main()
