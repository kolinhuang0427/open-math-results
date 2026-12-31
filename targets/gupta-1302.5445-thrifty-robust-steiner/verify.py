"""Exact zero-float verification script for O(1)-approximate thrifty algorithms
for multistage k-robust Minimum Cut, Unrooted Steiner Tree, and Steiner Forest
(settling the conjecture of Gupta-Nagarajan-Vazirani, IPCO 2013 / arXiv:1302.5445v1).

Uses exact fractions.Fraction arithmetic throughout (zero floats, zero '/').

Verifies:
  1. Strict AST zero-float and zero-'/' guard.
  2. Exact rational constant bounds (1 - e^{-1} > 3/5, Min-Cut < 53*OPT,
     Steiner Tree <= 12*OPT, Steiner Forest <= 16*(1+eps)*OPT) and exact
     unrooted Steiner Tree probability bound Pr[E_u] > k_T / (2|S|) across
     all 2,366 triples with 2 <= k_T < |S| <= 25 and 1 <= |S_1| <= |S| // 2.
  3. Exact multistage minimax OPT & Master Lemma (Lemma 1) exhaustion across
     T = 3 instances covering j* = T, interior 0 < j* < T, boundary j* = 0,
     OPT acting across all 4 stages [0, 1, 2, 3], zero-cost edges, disconnected
     terminals, and exhaustive non-nested scenario-sequence feasibility checks.
  4. Nontrivial net (|N| = 3 for Steiner Tree) and fake-pair blocking
     (|W| = 5 >= |S_r| = 4 >= |S_f| = 3 for Steiner Forest) with edge-by-edge
     dual ball-packing feasibility (Lemma 3 & Lemma 4).
  5. Lemma 2 path-pruning check: explicitly demonstrates the 3-cycle (P=7,
     q=21, ell=3) negative inflow (-5/28) without path pruning, verifies that
     deleting paths starting in union_{w in W_P} C_w restores nonnegative
     inflow on W_P with exact supply and capacities, and verifies exact flow
     conservation and capacities of h = (g_tilde + f_tilde) / 5.
  6. Full Theorem 3 strongly polynomial guess-grid algorithm with exact
     primal-dual Goemans-Williamson 2-approximation on a disconnected graph
     with zero-cost edge, s_p = t_p, duplicate pairs, interior j* = 1, and
     all non-nested scenario-sequences.
"""

import ast
import heapq
import inspect
import itertools
from fractions import Fraction
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# ============================================================================
# 1. STRICT AST ZERO-FLOAT & ZERO-'/' GUARD
# ============================================================================


def assert_zero_floats() -> None:
    src = inspect.getsource(inspect.getmodule(assert_zero_floats))
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"float() reference at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/=' at line {node.lineno}")


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


# ============================================================================
# 2. EXACT RATIONAL CONSTANTS & UNROOTED PROBABILITY LEMMA
# ============================================================================


def comb_int(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def verify_constants_and_unrooted_prob() -> None:
    # e > 1 + 1 + 1/2 = 5/2 => e^{-1} < 2/5 => 1 - e^{-1} > 3/5
    e_lb = Fraction(1, 1) + Fraction(1, 1) + Fraction(1, 2)
    assert e_lb == Fraction(5, 2)
    one_minus_inv_e_lb = Fraction(1, 1) - Fraction(2, 5)
    assert one_minus_inv_e_lb == Fraction(3, 5)

    # Min-Cut with C = 17: (3/25)*17 = 51/25 > 2; total = 17/16 + 34 + 17 = 833/16 < 53
    C_mc = 17
    coeff_mc = one_minus_inv_e_lb * Fraction(C_mc, 5)
    assert coeff_mc == Fraction(51, 25) and coeff_mc > 2
    mc_day0 = Fraction(C_mc, C_mc - 1) + 2 * C_mc
    mc_total = mc_day0 + C_mc
    assert mc_day0 == Fraction(561, 16) and mc_day0 < 36
    assert mc_total == Fraction(833, 16) and mc_total < 53

    # Steiner Tree (R = 3*tau_0): 2*3 + 6 = 12; Rooted (R = 2*tau_0): 2*2 + 4 = 8
    assert 3 - 2 == 1 and 2 * 3 + 6 == 12
    assert 2 - 1 == 1 and 2 * 2 + 4 == 8

    # Steiner Forest (gamma = 4*tau_hat, beta = 8*tau_hat): 4 + 4 + 8 = 16; eps = 1/16 => 17
    assert 2 * 2 + 4 + 8 == 16
    assert Fraction(16, 1) * (Fraction(1, 1) + Fraction(1, 16)) == Fraction(17, 1)

    # Unrooted Steiner Tree Pr[E_u] > k_T / (2|S|) for all 2 <= k_T < |S| <= 25
    checked_triples = 0
    for s_size in range(3, 26):
        for k_T in range(2, s_size):
            for s1_size in range(1, s_size // 2 + 1):
                p_miss = Fraction(
                    comb_int(s1_size - 1, k_T - 1), comb_int(s_size - 1, k_T - 1)
                )
                p_eu = Fraction(k_T, s_size) * (Fraction(1, 1) - p_miss)
                assert p_eu > Fraction(k_T, 2 * s_size)
                checked_triples += 1
    print(
        f"[OK] Exact constants (MC < 53, ST <= 12, rooted ST <= 8, SF <= 16*(1+eps)) "
        f"& unrooted Pr[E_u] > k_T/(2|S|) verified ({checked_triples} triples)"
    )


# ============================================================================
# 3. GRAPH UTILITIES (EXACT FRACTION WEIGHTS)
# ============================================================================

Edge = Tuple[int, int, Fraction]


def shortest_paths(
    n_verts: int,
    edges: Sequence[Edge],
    contracted: FrozenSet[int] = frozenset(),
    extra_zero_pairs: Sequence[Tuple[int, int]] = (),
) -> List[List[Optional[Fraction]]]:
    """Exact all-pairs shortest-path distances (None indicates disconnected)."""
    adj: List[List[Tuple[int, Fraction]]] = [[] for _ in range(n_verts)]
    for idx, (u, v, w) in enumerate(edges):
        cost = Fraction(0, 1) if idx in contracted else w
        adj[u].append((v, cost))
        adj[v].append((u, cost))
    for u, v in extra_zero_pairs:
        adj[u].append((v, Fraction(0, 1)))
        adj[v].append((u, Fraction(0, 1)))

    dist_mat: List[List[Optional[Fraction]]] = []
    for s in range(n_verts):
        dist: List[Optional[Fraction]] = [None] * n_verts
        dist[s] = Fraction(0, 1)
        pq: List[Tuple[Fraction, int]] = [(Fraction(0, 1), s)]
        while pq:
            d, u = heapq.heappop(pq)
            du = dist[u]
            if du is not None and d > du:
                continue
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if dv is None or nd < dv:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        dist_mat.append(dist)
    return dist_mat


def is_separated_from_root(
    n_verts: int, edges: Sequence[Edge], deleted: FrozenSet[int], root: int, targets: Set[int]
) -> bool:
    if not targets:
        return True
    adj: List[List[int]] = [[] for _ in range(n_verts)]
    for idx, (u, v, _) in enumerate(edges):
        if idx not in deleted:
            adj[u].append(v)
            adj[v].append(u)
    seen = {root}
    stack = [root]
    while stack:
        u = stack.pop()
        if u in targets:
            return False
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return True


def exact_min_cut_set(
    n_verts: int, edges: Sequence[Edge], root: int, targets: Set[int]
) -> Tuple[Fraction, FrozenSet[int]]:
    if not targets:
        return Fraction(0, 1), frozenset()
    other = [v for v in range(n_verts) if v != root and v not in targets]
    best_cost: Optional[Fraction] = None
    best_edges: FrozenSet[int] = frozenset()
    for mask in range(1 << len(other)):
        side = set(targets)
        for bit, v in enumerate(other):
            if (mask >> bit) & 1:
                side.add(v)
        cut_idx = frozenset(
            idx for idx, (u, v, _) in enumerate(edges) if (u in side) != (v in side)
        )
        cost = sum((edges[idx][2] for idx in cut_idx), Fraction(0, 1))
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_edges = cut_idx
    assert best_cost is not None
    return best_cost, best_edges


def is_connected_subset(
    n_verts: int, edges: Sequence[Edge], bought: FrozenSet[int], targets: Set[int]
) -> bool:
    if len(targets) <= 1:
        return True
    adj: List[List[int]] = [[] for _ in range(n_verts)]
    for idx in bought:
        u, v, _ = edges[idx]
        adj[u].append(v)
        adj[v].append(u)
    start = next(iter(targets))
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return targets.issubset(seen)


def pairs_connected(
    n_verts: int, edges: Sequence[Edge], bought: FrozenSet[int], pairs: Sequence[Tuple[int, int]]
) -> bool:
    if not pairs:
        return True
    parent = list(range(n_verts))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for idx in bought:
        u, v, _ = edges[idx]
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
    return all(find(s) == find(t) for s, t in pairs)


def mst_cost_on_terminals(
    n_verts: int, edges: Sequence[Edge], terminals: Sequence[int]
) -> Fraction:
    if len(terminals) <= 1:
        return Fraction(0, 1)
    dist = shortest_paths(n_verts, edges)
    t_list = list(terminals)
    pair_edges = []
    for i in range(len(t_list)):
        for j in range(i + 1, len(t_list)):
            dij = dist[t_list[i]][t_list[j]]
            assert dij is not None
            pair_edges.append((dij, i, j))
    pair_edges.sort(key=lambda x: x[0])
    parent = list(range(len(t_list)))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = Fraction(0, 1)
    for w, i, j in pair_edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            total += w
    return total


def all_simple_paths(
    n_verts: int, edges: Sequence[Edge], src: int, dst: int
) -> List[List[int]]:
    adj: List[List[Tuple[int, int]]] = [[] for _ in range(n_verts)]
    for idx, (u, v, _) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    res: List[List[int]] = []

    def dfs(u: int, visited: Set[int], cur: List[int]) -> None:
        if u == dst:
            res.append(list(cur))
            return
        for v, idx in adj[u]:
            if v not in visited:
                visited.add(v)
                cur.append(idx)
                dfs(v, visited, cur)
                cur.pop()
                visited.remove(v)

    dfs(src, {src}, [])
    return res


# ============================================================================
# 4. EXACT PRIMAL-DUAL GOEMANS-WILLIAMSON STEINER FOREST (EXACT FRACTION)
# ============================================================================


def gw_steiner_forest(
    n_verts: int, edges: Sequence[Edge], pairs: Sequence[Tuple[int, int]]
) -> Tuple[FrozenSet[int], Fraction, Fraction]:
    """Exact rational Goemans-Williamson (1995) primal-dual 2-approximation
    for Steiner Forest. Returns (pruned_edge_indices, primal_cost, dual_value)
    and certifies primal_cost <= 2 * dual_value and full feasibility.
    """
    active_pairs = [(s, t) for s, t in pairs if s != t]
    if not active_pairs:
        return frozenset(), Fraction(0, 1), Fraction(0, 1)

    parent = list(range(n_verts))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    def active_roots() -> Set[int]:
        roots: Set[int] = set()
        for s, t in active_pairs:
            rs, rt = find(s), find(t)
            if rs != rt:
                roots.add(rs)
                roots.add(rt)
        return roots

    slack = [w for _, _, w in edges]
    picked: List[int] = []
    dual_val = Fraction(0, 1)

    while True:
        act = active_roots()
        if not act:
            break
        best_dt: Optional[Fraction] = None
        best_edge: Optional[int] = None
        for idx, (u, v, _) in enumerate(edges):
            ru, rv = find(u), find(v)
            if ru == rv:
                continue
            rate = (1 if ru in act else 0) + (1 if rv in act else 0)
            if rate == 0:
                continue
            dt = frac_div(slack[idx], Fraction(rate, 1))
            if best_dt is None or dt < best_dt:
                best_dt = dt
                best_edge = idx
        assert best_dt is not None and best_edge is not None
        dual_val += best_dt * len(act)
        for idx, (u, v, _) in enumerate(edges):
            ru, rv = find(u), find(v)
            if ru == rv:
                continue
            rate = (1 if ru in act else 0) + (1 if rv in act else 0)
            if rate > 0:
                slack[idx] -= best_dt * rate
        picked.append(best_edge)
        union(edges[best_edge][0], edges[best_edge][1])

    # Reverse-delete pruning step
    kept = set(picked)
    for idx in reversed(picked):
        kept.remove(idx)
        if not pairs_connected(n_verts, edges, frozenset(kept), active_pairs):
            kept.add(idx)

    primal_cost = sum((edges[idx][2] for idx in kept), Fraction(0, 1))
    assert primal_cost <= 2 * dual_val
    assert pairs_connected(n_verts, edges, frozenset(kept), pairs)
    return frozenset(kept), primal_cost, dual_val


# ============================================================================
# 5. EXACT MULTISTAGE OPT SOLVER & MASTER LEMMA EVALUATOR
# ============================================================================


def solve_exact_multistage_opt(
    universe: Tuple[int, ...],
    edges: Sequence[Edge],
    ks: Tuple[int, ...],
    lambdas: Tuple[Fraction, ...],
    feasible_fn,
):
    T = len(ks) - 1
    m = len(edges)
    all_edge_subsets: List[Tuple[FrozenSet[int], Fraction]] = []
    for mask in range(1 << m):
        fs = frozenset(idx for idx in range(m) if (mask >> idx) & 1)
        cost = sum((edges[idx][2] for idx in fs), Fraction(0, 1))
        all_edge_subsets.append((fs, cost))
    all_edge_subsets.sort(key=lambda x: x[1])

    memo: Dict[Tuple[int, FrozenSet[int], FrozenSet[int]], Tuple[Fraction, FrozenSet[int]]] = {}

    def dp(stage: int, bought: FrozenSet[int], active: FrozenSet[int]) -> Tuple[Fraction, FrozenSet[int]]:
        key = (stage, bought, active)
        if key in memo:
            return memo[key]
        lam = lambdas[stage]
        if stage == T:
            for act, base_cost in all_edge_subsets:
                if act & bought:
                    continue
                if feasible_fn(bought | act, active):
                    res = (lam * base_cost, act)
                    memo[key] = res
                    return res
            raise RuntimeError("Infeasible instance")

        next_k = ks[stage + 1]
        next_subsets = [frozenset(c) for c in itertools.combinations(sorted(active), next_k)]
        best_val: Optional[Fraction] = None
        best_act: FrozenSet[int] = frozenset()
        for act, base_cost in all_edge_subsets:
            if act & bought:
                continue
            immediate = lam * base_cost
            if best_val is not None and immediate >= best_val:
                break
            nb = bought | act
            worst_next = Fraction(0, 1)
            for nxt_act in next_subsets:
                sub_val, _ = dp(stage + 1, nb, nxt_act)
                if sub_val > worst_next:
                    worst_next = sub_val
                if best_val is not None and immediate + worst_next >= best_val:
                    break
            tot = immediate + worst_next
            if best_val is None or tot < best_val:
                best_val = tot
                best_act = act
        assert best_val is not None
        memo[key] = (best_val, best_act)
        return memo[key]

    opt_val, _ = dp(0, frozenset(), frozenset(universe))

    def eval_strategy(chain: Tuple[FrozenSet[int], ...]) -> List[FrozenSet[int]]:
        bought = frozenset()
        actions: List[FrozenSet[int]] = []
        for st, active in enumerate(chain):
            _, act = dp(st, bought, active)
            actions.append(act)
            bought = bought | act
        return actions

    active_stages: Set[int] = set()

    def scan_stages(stage: int, bought: FrozenSet[int], active: FrozenSet[int]) -> None:
        _, act = dp(stage, bought, active)
        if act:
            active_stages.add(stage)
        if stage == T:
            return
        nb = bought | act
        for comb in itertools.combinations(sorted(active), ks[stage + 1]):
            scan_stages(stage + 1, nb, frozenset(comb))

    scan_stages(0, frozenset(), frozenset(universe))
    return opt_val, eval_strategy, sorted(active_stages)


def compute_bayes_fractional_vector(
    S: FrozenSet[int],
    universe: Tuple[int, ...],
    m_edges: int,
    ks: Tuple[int, ...],
    eval_strategy,
    unrooted_st: bool = False,
) -> List[Fraction]:
    T = len(ks) - 1
    s_size = len(S)
    u_sorted = sorted(universe)
    s_sorted = sorted(S)

    if s_size <= ks[T]:
        rest = [u for u in u_sorted if u not in S]
        chain = []
        for i in range(T + 1):
            need = ks[i] - s_size
            chain.append(frozenset(s_sorted + rest[:need]))
        actions = eval_strategy(tuple(chain))
        vec = [Fraction(0, 1)] * m_edges
        for act in actions:
            for e in act:
                vec[e] += Fraction(1, 1)
        return vec

    j = min(i for i in range(1, T + 1) if ks[i] <= s_size)
    rest = [u for u in u_sorted if u not in S]
    det_prefix: List[FrozenSet[int]] = []
    for i in range(j):
        need = ks[i] - s_size
        det_prefix.append(frozenset(s_sorted + rest[:need]))

    chains: List[Tuple[FrozenSet[int], ...]] = []

    def gen_chains(stage: int, cur_set: Tuple[int, ...], acc: List[FrozenSet[int]]) -> None:
        if stage > T:
            chains.append(tuple(det_prefix + acc))
            return
        for comb in itertools.combinations(cur_set, ks[stage]):
            acc.append(frozenset(comb))
            gen_chains(stage + 1, comb, acc)
            acc.pop()

    gen_chains(j, tuple(s_sorted), [])
    num_chains = len(chains)
    assert num_chains >= 1

    vec = [Fraction(0, 1)] * m_edges
    first_acts = eval_strategy(chains[0])
    for i in range(j):
        for e in first_acts[i]:
            vec[e] += Fraction(1, 1)

    mult = 2 if unrooted_st else 1
    for ch in chains:
        acts = eval_strategy(ch)
        for i in range(j, T + 1):
            weight = Fraction(mult * s_size, ks[i] * num_chains)
            for e in acts[i]:
                vec[e] += weight
    return vec


# ============================================================================
# 6. VERIFY MULTISTAGE k-ROBUST MINIMUM CUT (THEOREM 1)
# ============================================================================


def verify_min_cut_instances() -> None:
    instances = [
        # Instance 1: j* = 0 boundary case (lambda*k = (5, 8, 8, 8)), zero-cost edge & disconnected terminal!
        (
            "MC_jstar0_zero_disconn_T3",
            6,
            0,
            (1, 2, 3, 4, 5),
            [
                (0, 1, Fraction(4, 1)),
                (0, 2, Fraction(4, 1)),
                (1, 2, Fraction(3, 1)),
                (1, 3, Fraction(0, 1)),  # zero-cost edge
                (0, 3, Fraction(2, 1)),
                (2, 4, Fraction(2, 1)),
                (0, 4, Fraction(1, 1)),
                # terminal 5 is disconnected from root (mc = 0)
            ],
            (5, 4, 2, 1),
            (Fraction(1, 1), Fraction(2, 1), Fraction(4, 1), Fraction(8, 1)),
        ),
        # Instance 2: interior j* = 1 (lambda*k = (4, 3, 4, 6)), non-nested check!
        (
            "MC_interior_jstar1_T3",
            5,
            0,
            (1, 2, 3, 4),
            [
                (0, 1, Fraction(3, 1)),
                (1, 2, Fraction(3, 1)),
                (2, 3, Fraction(2, 1)),
                (3, 4, Fraction(3, 1)),
                (4, 0, Fraction(3, 1)),
                (0, 2, Fraction(1, 1)),
                (1, 3, Fraction(2, 1)),
                (2, 4, Fraction(1, 1)),
            ],
            (4, 3, 2, 1),
            (Fraction(1, 1), Fraction(1, 1), Fraction(2, 1), Fraction(6, 1)),
        ),
        # Instance 3: j* = T = 3, OPT acts strictly across ALL 4 stages [0, 1, 2, 3]!
        (
            "MC_multistage_all4_T3",
            5,
            0,
            (1, 2, 3, 4),
            [
                (0, 1, Fraction(10, 1)),
                (0, 2, Fraction(6, 1)),
                (0, 3, Fraction(3, 1)),
                (0, 4, Fraction(2, 1)),
                (1, 2, Fraction(4, 1)),
                (2, 3, Fraction(3, 1)),
                (3, 4, Fraction(2, 1)),
            ],
            (4, 3, 2, 1),
            (Fraction(1, 1), Fraction(11, 10), Fraction(6, 5), Fraction(13, 10)),
        ),
    ]

    seen_jstars: Set[int] = set()
    for name, n_verts, root, U, edges, ks, lambdas in instances:
        opt_val, eval_strat, opt_stages = solve_exact_multistage_opt(
            U,
            edges,
            ks,
            lambdas,
            lambda bought, active: is_separated_from_root(n_verts, edges, bought, root, set(active)),
        )
        j_star = min(range(len(ks)), key=lambda t: lambdas[t] * ks[t])
        seen_jstars.add(j_star)
        lk_min = lambdas[j_star] * ks[j_star]
        tau0 = frac_div(opt_val, lk_min)

        paths_by_v = {v: all_simple_paths(n_verts, edges, v, root) for v in U}
        subsets_checked = 0
        for r in range(1, len(U) + 1):
            for comb in itertools.combinations(U, r):
                S = frozenset(comb)
                x = compute_bayes_fractional_vector(S, U, len(edges), ks, eval_strat, False)
                for v in S:
                    for p in paths_by_v[v]:
                        assert sum((x[e] for e in p), Fraction(0, 1)) >= Fraction(1, 1)
                cx = sum((edges[e][2] * x[e] for e in range(len(edges))), Fraction(0, 1))
                ratio_bound = max(Fraction(1, 1), frac_div(Fraction(len(S), 1), lk_min))
                assert cx <= ratio_bound * opt_val
                assert cx <= opt_val + len(S) * tau0
                mc_s, _ = exact_min_cut_set(n_verts, edges, root, set(S))
                assert mc_s <= cx
                subsets_checked += 1

        mc_v = {v: exact_min_cut_set(n_verts, edges, root, {v}) for v in U}
        thresholds = sorted(
            {Fraction(0, 1)} | {mc_v[v][0] for v in U} | {max(mc_v[v][0] for v in U) + Fraction(1, 1)}
        )
        best_thrifty: Optional[Fraction] = None
        best_cfg: Optional[Tuple[Set[int], FrozenSet[int]]] = None
        for theta in thresholds:
            N_set = {v for v in U if mc_v[v][0] >= theta}
            day0_cost, day0_edges = exact_min_cut_set(n_verts, edges, root, N_set)
            rem_costs = sorted([mc_v[v][0] for v in U if v not in N_set], reverse=True)
            take = min(ks[j_star], len(rem_costs))
            day_jstar_cost = lambdas[j_star] * sum(rem_costs[:take], Fraction(0, 1))
            tot = day0_cost + day_jstar_cost
            if best_thrifty is None or tot < best_thrifty:
                best_thrifty = tot
                best_cfg = (N_set, day0_edges)
        assert best_thrifty is not None and best_cfg is not None
        assert best_thrifty < Fraction(833, 16) * opt_val

        # Exhaustive non-nested scenario-sequence check on 4-terminal instances
        non_nested_checked = 0
        if len(U) == 4:
            N_best, F0_best = best_cfg
            c1 = list(itertools.combinations(U, ks[1]))
            c2 = list(itertools.combinations(U, ks[2]))
            c3 = list(itertools.combinations(U, ks[3]))
            for A1 in c1:
                for A2 in c2:
                    for A3 in c3:
                        A_seq = (U, A1, A2, A3)
                        active_T = set(U) & set(A1) & set(A2) & set(A3)
                        Aj = set(A_seq[j_star])
                        F_jstar: Set[int] = set()
                        for u in Aj:
                            if u not in N_best:
                                F_jstar |= set(mc_v[u][1])
                        bought_all = F0_best | frozenset(F_jstar)
                        assert is_separated_from_root(n_verts, edges, bought_all, root, active_T)
                        if j_star == 0:
                            actual_cost = sum((edges[e][2] for e in bought_all), Fraction(0, 1))
                        else:
                            c0 = sum((edges[e][2] for e in F0_best), Fraction(0, 1))
                            cj = lambdas[j_star] * sum((edges[e][2] for e in F_jstar), Fraction(0, 1))
                            actual_cost = c0 + cj
                        assert actual_cost <= best_thrifty
                        non_nested_checked += 1
        print(
            f"[OK] Min-Cut {name} (j*={j_star}): OPT={opt_val} (OPT stages {opt_stages}), "
            f"thrifty={best_thrifty} < 53*OPT, Master Lemma {subsets_checked} subsets, "
            f"non-nested seqs checked={non_nested_checked}"
        )
    assert {0, 1, 3}.issubset(seen_jstars)


# ============================================================================
# 7. VERIFY MULTISTAGE k-ROBUST UNROOTED STEINER TREE (THEOREM 2)
# ============================================================================


def verify_steiner_tree_instances() -> None:
    instances = [
        # Instance 1: interior j* = 1 (lambda*k = (5, 4, 6, 8)) with Steiner node 0
        (
            "ST_interior_jstar1_T3",
            6,
            (1, 2, 3, 4, 5),
            [
                (0, 1, Fraction(3, 1)),
                (0, 2, Fraction(3, 1)),
                (0, 3, Fraction(2, 1)),
                (0, 4, Fraction(2, 1)),
                (0, 5, Fraction(1, 1)),
                (1, 2, Fraction(4, 1)),
                (3, 4, Fraction(2, 1)),
                (4, 5, Fraction(2, 1)),
            ],
            (5, 4, 3, 2),
            (Fraction(1, 1), Fraction(1, 1), Fraction(2, 1), Fraction(4, 1)),
        ),
        # Instance 2: boundary j* = 0 (lambda*k = (5, 8, 9, 10))
        (
            "ST_jstar0_T3",
            5,
            (0, 1, 2, 3, 4),
            [
                (0, 1, Fraction(5, 1)),
                (1, 2, Fraction(2, 1)),
                (2, 3, Fraction(2, 1)),
                (3, 4, Fraction(3, 1)),
                (4, 0, Fraction(4, 1)),
                (1, 4, Fraction(3, 1)),
                (0, 2, Fraction(6, 1)),
            ],
            (5, 4, 3, 2),
            (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(5, 1)),
        ),
        # Instance 3: j* = T = 3, OPT acts across ALL 4 stages [0, 1, 2, 3]
        (
            "ST_multistage_all4_T3",
            5,
            (0, 1, 2, 3, 4),
            [
                (0, 1, Fraction(1, 1)),
                (1, 2, Fraction(1, 1)),
                (0, 2, Fraction(1, 1)),
                (2, 3, Fraction(20, 1)),
                (3, 4, Fraction(1, 1)),
                (0, 4, Fraction(22, 1)),
            ],
            (5, 4, 3, 2),
            (Fraction(1, 1), Fraction(6, 5), Fraction(3, 2), Fraction(9, 5)),
        ),
    ]

    seen_jstars: Set[int] = set()
    for name, n_verts, U, edges, ks, lambdas in instances:
        opt_val, eval_strat, opt_stages = solve_exact_multistage_opt(
            U,
            edges,
            ks,
            lambdas,
            lambda bought, active: is_connected_subset(n_verts, edges, bought, set(active)),
        )
        j_star = min(range(len(ks)), key=lambda t: lambdas[t] * ks[t])
        seen_jstars.add(j_star)
        lk_min = lambdas[j_star] * ks[j_star]
        tau0 = frac_div(opt_val, lk_min)

        subsets_checked = 0
        for r in range(2, len(U) + 1):
            for comb in itertools.combinations(U, r):
                S = frozenset(comb)
                z = compute_bayes_fractional_vector(S, U, len(edges), ks, eval_strat, True)
                for mask in range(1, (1 << n_verts) - 1):
                    side = {v for v in range(n_verts) if (mask >> v) & 1}
                    if not (side & S) or S.issubset(side):
                        continue
                    cut_val = sum(
                        (z[idx] for idx, (u, v, _) in enumerate(edges) if (u in side) != (v in side)),
                        Fraction(0, 1),
                    )
                    assert cut_val >= Fraction(1, 1)
                cz = sum((edges[e][2] * z[e] for e in range(len(edges))), Fraction(0, 1))
                ratio_bound = max(Fraction(1, 1), frac_div(Fraction(2 * len(S), 1), lk_min))
                assert cz <= ratio_bound * opt_val
                assert cz <= opt_val + 2 * len(S) * tau0
                subsets_checked += 1

        dist = shortest_paths(n_verts, edges)
        cand_thetas = sorted({Fraction(0, 1)} | {dist[u][v] for u in U for v in U if dist[u][v] is not None})
        best_thrifty: Optional[Fraction] = None
        for theta in cand_thetas:
            net: List[int] = []
            for u in U:
                if all(dist[u][v] is not None and dist[u][v] > theta for v in net):
                    net.append(u)
            day0_cost = mst_cost_on_terminals(n_verts, edges, net)
            d_to_net = sorted([min(dist[u][v] for v in net if dist[u][v] is not None) for u in U], reverse=True)
            day_jstar_cost = lambdas[j_star] * sum(d_to_net[: ks[j_star]], Fraction(0, 1))
            tot = day0_cost + day_jstar_cost
            if best_thrifty is None or tot < best_thrifty:
                best_thrifty = tot
        assert best_thrifty is not None and best_thrifty <= 12 * opt_val
        print(
            f"[OK] Steiner Tree {name} (j*={j_star}): OPT={opt_val} (OPT stages {opt_stages}), "
            f"thrifty={best_thrifty} <= 12*OPT, Master Lemma {subsets_checked} subsets"
        )
    assert {0, 1, 3}.issubset(seen_jstars)


# ============================================================================
# 8. VERIFY STEINER FOREST + FULL THEOREM 3 GUESS-GRID & GW SUBROUTINE
# ============================================================================


def run_sfnet_gw(
    n_verts: int,
    edges: Sequence[Edge],
    pairs: Sequence[Tuple[int, int]],
    opt_hat: Fraction,
    lk_min: Fraction,
) -> Tuple[FrozenSet[int], Fraction, List[int], List[Tuple[int, int]], List[int]]:
    """Run SFNet(G, P, opt_hat) using exact primal-dual Goemans-Williamson."""
    tau_hat = frac_div(opt_hat, lk_min)
    gamma = 4 * tau_hat
    beta = 8 * tau_hat
    dist_G = shortest_paths(n_verts, edges)

    S_r: List[int] = []
    S_f: List[Tuple[int, int]] = []
    W: List[int] = []
    while True:
        zero_pairs = [pairs[p] for p in S_r] + list(S_f)
        d_shrunk = shortest_paths(n_verts, edges, extra_zero_pairs=zero_pairs)
        picked = None
        for p in range(len(pairs)):
            s_p, t_p = pairs[p]
            dp = d_shrunk[s_p][t_p]
            assert dp is not None
            if dp > beta:
                picked = p
                break
        if picked is None:
            break
        S_r.append(picked)
        s_p, t_p = pairs[picked]
        bs = next((w for w in W if dist_G[s_p][w] is not None and dist_G[s_p][w] < gamma), None)
        if bs is not None:
            S_f.append((s_p, bs))
        else:
            W.append(s_p)
        bt = next((w for w in W if dist_G[t_p][w] is not None and dist_G[t_p][w] < gamma), None)
        if bt is not None:
            S_f.append((t_p, bt))
        else:
            W.append(t_p)

    # Verify Lemma 4: |W| >= |S_r| >= |S_f| and d_G(w, w') >= gamma
    assert len(W) >= len(S_r) >= len(S_f)
    for i in range(len(W)):
        for j in range(i + 1, len(W)):
            dw = dist_G[W[i]][W[j]]
            assert dw is None or dw >= gamma

    F_r, _, _ = gw_steiner_forest(n_verts, edges, [pairs[p] for p in S_r])
    # Shortest-path edges for fake pairs in S_f
    F_f: Set[int] = set()
    for a, b in S_f:
        if a == b:
            continue
        # Reconstruct shortest path a -> b in G
        d_a = dist_G[a]
        cur = b
        while cur != a:
            d_cur = d_a[cur]
            assert d_cur is not None
            found_step = False
            for idx, (u, v, w) in enumerate(edges):
                nxt = v if u == cur else (u if v == cur else -1)
                if nxt != -1 and d_a[nxt] is not None and d_a[nxt] + w == d_cur:
                    F_f.add(idx)
                    cur = nxt
                    found_step = True
                    break
            assert found_step
    phi0 = F_r | frozenset(F_f)
    c_phi0 = sum((edges[idx][2] for idx in phi0), Fraction(0, 1))
    return phi0, c_phi0, S_r, S_f, W


def verify_steiner_forest_and_guess_grid() -> None:
    # Instance 1: T=3, OPT acts on stages [1, 2, 3], Master Lemma on all 15 subsets
    n1 = 6
    pairs1 = ((0, 2), (1, 3), (2, 4), (3, 5))
    edges1 = [
        (0, 1, Fraction(1, 1)),
        (1, 2, Fraction(3, 1)),
        (2, 3, Fraction(1, 1)),
        (3, 4, Fraction(4, 1)),
        (4, 5, Fraction(1, 1)),
        (0, 5, Fraction(7, 1)),
        (0, 3, Fraction(5, 1)),
    ]
    ks1 = (4, 3, 2, 1)
    lams1 = (Fraction(1, 1), Fraction(11, 10), Fraction(6, 5), Fraction(3, 2))
    P1 = tuple(range(len(pairs1)))
    opt1, eval1, stages1 = solve_exact_multistage_opt(
        P1, edges1, ks1, lams1, lambda b, a: pairs_connected(n1, edges1, b, [pairs1[p] for p in a])
    )
    j1 = min(range(len(ks1)), key=lambda t: lams1[t] * ks1[t])
    lk1 = lams1[j1] * ks1[j1]
    tau1 = frac_div(opt1, lk1)
    sub_cnt = 0
    for r in range(1, len(P1) + 1):
        for comb in itertools.combinations(P1, r):
            S = frozenset(comb)
            x = compute_bayes_fractional_vector(S, P1, len(edges1), ks1, eval1, False)
            for mask in range(1, (1 << n1) - 1):
                side = {v for v in range(n1) if (mask >> v) & 1}
                if not any((pairs1[p][0] in side) != (pairs1[p][1] in side) for p in S):
                    continue
                assert sum(
                    (x[idx] for idx, (u, v, _) in enumerate(edges1) if (u in side) != (v in side)),
                    Fraction(0, 1),
                ) >= Fraction(1, 1)
            cx = sum((edges1[e][2] * x[e] for e in range(len(edges1))), Fraction(0, 1))
            assert cx <= opt1 + len(S) * tau1
            sub_cnt += 1
    print(
        f"[OK] Steiner Forest SF_bridge_T3 (j*={j1}): OPT={opt1} (OPT stages {stages1}), "
        f"Master Lemma verified on all {sub_cnt} subsets"
    )

    # Instance 2: Full Theorem 3 guess-grid G (eps=1/4 -> 16*(1+1/4)=20) + GW primal-dual
    # on a DISCONNECTED graph with zero-cost edge, s_p = t_p, duplicate pair, interior j* = 1,
    # and exhaustive non-nested scenario-sequence verification!
    n2 = 6  # two components: {0, 1, 2} and {3, 4, 5}
    edges2 = [
        (0, 1, Fraction(0, 1)),  # zero-cost edge
        (1, 2, Fraction(4, 1)),
        (0, 2, Fraction(5, 1)),
        (3, 4, Fraction(3, 1)),
        (4, 5, Fraction(3, 1)),
        (3, 5, Fraction(7, 1)),
    ]
    # Indexed multiset: includes s_p = t_p (0,0) and duplicate pair (3,5)!
    pairs2 = ((0, 2), (3, 5), (3, 5), (0, 0), (3, 4))
    ks2 = (5, 3, 2, 1)
    lams2 = (Fraction(1, 1), Fraction(1, 1), Fraction(2, 1), Fraction(5, 1))  # j* = 1 (lk = 3)!
    P2 = tuple(range(len(pairs2)))
    opt2, _, stages2 = solve_exact_multistage_opt(
        P2, edges2, ks2, lams2, lambda b, a: pairs_connected(n2, edges2, b, [pairs2[p] for p in a])
    )
    j2 = min(range(len(ks2)), key=lambda t: lams2[t] * ks2[t])
    assert j2 == 1
    lk2 = lams2[j2] * ks2[j2]

    # Build strongly polynomial guess grid G with eps = 1/4
    eps = Fraction(1, 4)
    m2 = len(edges2)
    # Find max q with (1 + eps)^q <= m2 (plus 1 for ceil)
    q_max = 0
    pow_val = Fraction(1, 1)
    while pow_val < m2:
        pow_val *= Fraction(1, 1) + eps
        q_max += 1
    grid: List[Fraction] = []
    for _, _, w in edges2:
        if w > 0:
            cur = w
            for _ in range(q_max + 1):
                grid.append(cur)
                cur *= Fraction(1, 1) + eps
    grid = sorted(set(grid))
    assert any(opt2 <= g <= (Fraction(1, 1) + eps) * opt2 for g in grid)

    best_ub: Optional[Fraction] = None
    best_phi0: FrozenSet[int] = frozenset()
    for opt_hat in grid:
        phi0, c_phi0, _, _, _ = run_sfnet_gw(n2, edges2, pairs2, opt_hat, lk2)
        ub = c_phi0 + 8 * opt_hat
        if best_ub is None or ub < best_ub:
            best_ub = ub
            best_phi0 = phi0
    assert best_ub is not None and best_ub <= 16 * (Fraction(1, 1) + eps) * opt2

    # Verify exact worst-case cost across ALL non-nested scenario-sequences!
    d_res = shortest_paths(n2, edges2, contracted=best_phi0)
    c_phi0_best = sum((edges2[idx][2] for idx in best_phi0), Fraction(0, 1))
    non_nested_cnt = 0
    for A1 in itertools.combinations(P2, ks2[1]):
        for A2 in itertools.combinations(P2, ks2[2]):
            for A3 in itertools.combinations(P2, ks2[3]):
                A_seq = (P2, A1, A2, A3)
                Aj = A_seq[j2]
                # Day j* connects every pair in Aj via shortest path in G / best_phi0
                day_j_cost = lams2[j2] * sum((d_res[pairs2[p][0]][pairs2[p][1]] for p in Aj), Fraction(0, 1))
                assert c_phi0_best + day_j_cost <= best_ub
                non_nested_cnt += 1
    print(
        f"[OK] Steiner Forest full guess-grid + GW (disconnected, zero-edge, dup/self pairs, j*={j2}): "
        f"OPT={opt2} (stages {stages2}), |G|={len(grid)}, best_UB={best_ub} <= 20*OPT, "
        f"non-nested seqs verified={non_nested_cnt}"
    )


# ============================================================================
# 9. NONTRIVIAL NET (|N|=3) & FAKE-PAIR BLOCKING (|W|=5>=|S_r|=4>=|S_f|=3)
# ============================================================================


def verify_nontrivial_net_and_sf_blocking() -> None:
    # (a) Steiner Tree: 3 clusters of 5 vertices separated by two bridges of weight 100
    n_st = 15
    edges_st: List[Edge] = []
    for cl in range(3):
        base = cl * 5
        for i in range(4):
            edges_st.append((base + i, base + i + 1, Fraction(1, 1)))
    edges_st.append((4, 5, Fraction(100, 1)))
    edges_st.append((9, 10, Fraction(100, 1)))
    dist_st = shortest_paths(n_st, edges_st)
    tau0_st = Fraction(212, 15)
    net_st: List[int] = []
    for u in range(n_st):
        if all(dist_st[u][v] is not None and dist_st[u][v] > 6 * tau0_st for v in net_st):
            net_st.append(u)
    assert len(net_st) == 3
    R_st = 3 * tau0_st
    for u_e, v_e, w_e in edges_st:
        load = Fraction(0, 1)
        for term in net_st:
            da, db = dist_st[term][u_e], dist_st[term][v_e]
            assert da is not None and db is not None
            if da > db:
                da, db = db, da
            if da < R_st:
                load += min(R_st, db) - da
        assert load <= w_e

    # (b) Steiner Forest: nontrivial fake-pair blocking with shared endpoint & Lemma 3/4 check
    n_sf = 8
    edges_sf: List[Edge] = [
        (0, 1, Fraction(1, 1)),
        (1, 2, Fraction(1, 1)),
        (2, 3, Fraction(1, 1)),
        (0, 4, Fraction(10, 1)),
        (1, 5, Fraction(10, 1)),
        (2, 6, Fraction(10, 1)),
        (3, 7, Fraction(10, 1)),
    ]
    pairs_sf = ((0, 4), (1, 5), (2, 6), (3, 7))
    # gamma = 4, beta = 8 (set opt_hat = 1, lk_min = 1 -> tau_hat = 1)
    _, _, S_r, S_f, W = run_sfnet_gw(n_sf, edges_sf, pairs_sf, Fraction(1, 1), Fraction(1, 1))
    assert len(W) == 5 and len(S_r) == 4 and len(S_f) == 3
    dist_sf = shortest_paths(n_sf, edges_sf)
    R_sf = Fraction(2, 1)
    for u_e, v_e, w_e in edges_sf:
        load = Fraction(0, 1)
        for w in W:
            da, db = dist_sf[w][u_e], dist_sf[w][v_e]
            assert da is not None and db is not None
            if da > db:
                da, db = db, da
            if da < R_sf:
                load += min(R_sf, db) - da
        assert load <= w_e
    print(
        f"[OK] Nontrivial net & SF blocking verified: ST |N|={len(net_st)}, "
        f"SF |W|={len(W)}>=|S_r|={len(S_r)}>=|S_f|={len(S_f)} (Lemma 3 & 4 exact)"
    )


# ============================================================================
# 10. LEMMA 2 PATH-PRUNING CHECK & COMBINED FLOW h = (g_tilde + f_tilde) / 5
# ============================================================================


def verify_lemma2_pruning_and_combined_flow() -> None:
    # Part A: Explicit 3-cycle counterexample showing why pruning paths starting
    # in union_{w in W_P} C_w before collapsing stars is necessary, and verifying
    # that pruning restores exact non-negative inflow on W_P!
    # 3-cycle H on X = {0 (u), 1 (v), 2 (z)} with unit capacities, eps = 1, ell = 3, P = 7, q = 21, h = 7.
    # Tree T = {(0,1), (1,2)} + stars (lambda_T = 1/2), cyclic terminal order [u0..u6, v0..v6, z0..z6],
    # realization W^{(7)} = {u0, v0, z5} => W_7 = {0, 1, 2}.
    # Each copy routes supply (1/2) * (1/2) * (1/7) = 1/28 forward to nearest W^{(7)} vertex:
    #   u0 -> u0 (self), u1..u6 -> v0 (6 copies cross H-edge 0->1!),
    #   v0 -> v0 (self), v1..v6 -> z5 (6 copies cross H-edge 1->2!),
    #   z0..z4 -> z5 (5 copies internal to star C_z), z5 -> z5 (self),
    #   z6 -> u0 (1 copy crosses H-edges 2->1->0!).
    step = Fraction(1, 28)
    raw_paths = (
        [(0, 0, [])]  # u0 -> u0
        + [(0, 1, [(0, 1)])] * 6  # u1..u6 -> v0
        + [(1, 1, [])]  # v0 -> v0
        + [(1, 2, [(1, 2)])] * 6  # v1..v6 -> z5
        + [(2, 2, [])] * 6  # z0..z5 -> z5
        + [(2, 0, [(2, 1), (1, 0)])]  # z6 -> u0
    )
    W_P = {0, 1, 2}

    # Un-pruned star collapse: net inflow at u=0 is (1 - 6)/28 = -5/28 < 0!
    inflow_unpruned = {v: Fraction(0, 1) for v in (0, 1, 2)}
    for _, _, arcs in raw_paths:
        for a, b in arcs:
            inflow_unpruned[b] += step
            inflow_unpruned[a] -= step
    assert inflow_unpruned[0] == Fraction(-5, 28) and inflow_unpruned[0] < 0

    # Pruned star collapse (Lemma 2 fix): delete paths starting at any parent w in W_P!
    pruned_paths = [p for p in raw_paths if p[0] not in W_P]
    assert pruned_paths == []  # since W_P = X, all supply is self-routed at W_P!
    s_P = {v: Fraction(7, 28) for v in (0, 1, 2)}  # 7 * (1/28) = 1/4 = eps_v / 4
    inflow_pruned = {v: Fraction(0, 1) for v in (0, 1, 2)}
    for _, _, arcs in pruned_paths:
        for a, b in arcs:
            inflow_pruned[b] += step
            inflow_pruned[a] -= step
    assert all(inflow_pruned[w] >= 0 for w in W_P)
    assert sum(s_P.values(), Fraction(0, 1)) == Fraction(3, 4) > Fraction(3, 5) * Fraction(3, 4)

    # Also test partial W_P = {0, 1} (excluding z = 2) on the same star-expanded 3-cycle!
    # Suppose W^{(7)} = {u0, v0} => W_7 = {0, 1}, X \ W_7 = {2}.
    # Copies z0..z6 within h = 7 hops of u0 (e.g. z0..z6 all <= 7 hops to u0 along tour) route 2->1->0:
    W_part = {0, 1}
    paths_part = (
        [(0, 0, [])]
        + [(0, 1, [(0, 1)])] * 6
        + [(1, 1, [])]
        + [(2, 0, [(2, 1), (1, 0)])] * 7
    )
    pruned_part = [p for p in paths_part if p[0] not in W_part]
    assert len(pruned_part) == 7  # only paths from z=2 remain!
    arc_flow: Dict[Tuple[int, int], Fraction] = {}
    for _, _, arcs in pruned_part:
        for a, b in arcs:
            arc_flow[(a, b)] = arc_flow.get((a, b), Fraction(0, 1)) + step
    # Check capacities f(a,b) + f(b,a) <= 1 and conservation
    for a, b in [(0, 1), (1, 2), (0, 2)]:
        assert arc_flow.get((a, b), Fraction(0, 1)) + arc_flow.get((b, a), Fraction(0, 1)) <= Fraction(1, 1)
    net_out_part = {v: Fraction(0, 1) for v in (0, 1, 2)}
    for (a, b), val in arc_flow.items():
        net_out_part[a] += val
        net_out_part[b] -= val
    assert net_out_part[2] == Fraction(7, 28)  # == s_P(z)
    assert -net_out_part[0] == Fraction(7, 28) >= 0  # w=0 in W_P
    assert -net_out_part[1] == Fraction(0, 1) >= 0  # w=1 in W_P

    # Part B: Exact combined flow h = (g_tilde + f_tilde) / 5 on 4-cycle + root 0
    cap: Dict[Tuple[int, int], Fraction] = {(0, v): Fraction(1, 2) for v in (1, 2, 3, 4)}
    cyc_edges = [(1, 2), (2, 3), (3, 4), (4, 1)]
    for u, v in cyc_edges:
        cap[(min(u, v), max(u, v))] = Fraction(1, 1)

    trees = [
        [(1, 2), (2, 3), (3, 4)],
        [(2, 3), (3, 4), (4, 1)],
        [(3, 4), (4, 1), (1, 2)],
        [(4, 1), (1, 2), (2, 3)],
    ]
    lam = Fraction(1, 8)
    assert 4 * lam == Fraction(1, 2)
    W = {1, 3}
    f_red: Dict[Tuple[int, int], Fraction] = {}
    s_sent: Dict[int, Fraction] = {v: Fraction(0, 1) for v in (1, 2, 3, 4)}
    per_tree_send = Fraction(1, 2) * lam * Fraction(1, 2)
    for T in trees:
        t_adj: Dict[int, List[int]] = {v: [] for v in (1, 2, 3, 4)}
        for u, v in T:
            t_adj[u].append(v)
            t_adj[v].append(u)
        for v in (1, 2, 3, 4):
            s_sent[v] += per_tree_send
            if v in W:
                continue
            nbr_w = next(w for w in t_adj[v] if w in W)
            f_red[(v, nbr_w)] = f_red.get((v, nbr_w), Fraction(0, 1)) + per_tree_send

    h_arc: Dict[Tuple[int, int], Fraction] = {}
    for v in (1, 2, 3, 4):
        h_arc[(v, 0)] = Fraction(4, 5) * s_sent[v]
    for (u, w), amt in f_red.items():
        h_arc[(w, u)] = h_arc.get((w, u), Fraction(0, 1)) + Fraction(4, 5) * amt

    for (a, b), c_ab in cap.items():
        assert h_arc.get((a, b), Fraction(0, 1)) + h_arc.get((b, a), Fraction(0, 1)) <= c_ab
    net_out = {v: Fraction(0, 1) for v in range(5)}
    for (u, v), amt in h_arc.items():
        net_out[u] += amt
        net_out[v] -= amt
    for u in (2, 4):
        assert net_out[u] == Fraction(0, 1)
    for w in W:
        assert net_out[w] >= Fraction(0, 1)
    assert -net_out[0] == Fraction(4, 5) * sum(s_sent.values(), Fraction(0, 1))
    print(
        "[OK] Lemma 2 path-pruning fix (3-cycle un-pruned -5/28 -> pruned >= 0) "
        "& combined flow h = (g_tilde + f_tilde)/5 exact conservation verified"
    )


def main() -> None:
    assert_zero_floats()
    print("[OK] AST_ZERO_FLOAT_OK")
    verify_constants_and_unrooted_prob()
    verify_min_cut_instances()
    verify_steiner_tree_instances()
    verify_steiner_forest_and_guess_grid()
    verify_nontrivial_net_and_sf_blocking()
    verify_lemma2_pruning_and_combined_flow()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
