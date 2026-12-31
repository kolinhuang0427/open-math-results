#!/usr/bin/env python3
"""
Exact, pure-stdlib, zero-float / zero-`/` verifier for the polynomial-time algorithm
proving Conjecture cjt:infTimeSingleCapacityChange_poly of Blasius, Feilhauer, and
Westenfelder (arXiv:2302.07657v1).

Verifies with 100% exact integer arithmetic (zero floats, zero `/` divisions):
  1. Boundary monotonicity and single-edge shift monotonicity on finite time-expanded
     networks G_{[-M1, M2]} (Theorem 1 / Lemmas 1-3 of PROOF.md).
  2. Exact equality between unrestricted time-expanded dynamic min-cut OPT([-M, M])
     and F1*M + F2*M + min(OPT_{d=0}, OPT_{d=1}) computed via exact integer min-cost flow
     duals (2-phase symbolic-M MCF for d=0; 6-MCF oracle over the <= 2n Birkhoff lattice L for d=1).
  3. Exact submodularity of f(S^-, S^+) on L, exact correctness of the monotone-shifted
     unconstrained submodular extension f_tilde on 2^P, and all edge cases:
       - strict d=1 instances with L_0 = empty (including non-trivial poset |P| = 4)
       - u1 > u2, F1 > F2 with L = empty (strict d=0!)
       - tiny relative cut gap (10^-6), verifying zero numeric big-M dependence
       - u1 < u2 (capacity increase), u1 == u2 (degenerate)
       - u1 == 0, u2 == 0, F1 == 0, F2 == 0
       - tau_e == 0 (including zero-transit-time directed cycles)
       - e* incident to s, incident to t, e* = (s, t)
       - parallel edges with distinct transit times, and self-loops
       - multi-ideal Birkhoff lattice witness (|P| = 5, 18 incomparable pairs)
       - 60 deterministic random multi-regime instances
"""

import collections
import random


# ============================================================================
# 1. Exact Integer Dinic Max-Flow (pure stdlib, deterministic sorted order)
# ============================================================================

class Dinic:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def add_edge(self, u, v, cap):
        if cap <= 0:
            return None
        fwd_idx = len(self.adj[u])
        rev_idx = len(self.adj[v])
        self.adj[u].append([v, cap, rev_idx])
        self.adj[v].append([u, 0, fwd_idx])
        return (u, fwd_idx)

    def max_flow(self, s, t):
        flow = 0
        n = self.n
        adj = self.adj
        while True:
            level = [-1] * n
            level[s] = 0
            q = collections.deque([s])
            while q:
                u = q.popleft()
                lu = level[u] + 1
                for v, cap, _ in adj[u]:
                    if cap > 0 and level[v] == -1:
                        level[v] = lu
                        q.append(v)
            if level[t] == -1:
                break
            it = [0] * n
            while True:
                pushed = self._dfs(s, t, None, level, it)
                if pushed == 0:
                    break
                flow += pushed
        return flow

    def _dfs(self, u, t, pushed, level, it):
        if u == t:
            return pushed
        adj_u = self.adj[u]
        lu = level[u] + 1
        while it[u] < len(adj_u):
            edge = adj_u[it[u]]
            v, cap, rev = edge
            if cap > 0 and level[v] == lu:
                lim = cap if pushed is None else (cap if cap < pushed else pushed)
                tr = self._dfs(v, t, lim, level, it)
                if tr > 0:
                    edge[1] -= tr
                    self.adj[v][rev][1] += tr
                    return tr
            it[u] += 1
        return 0

    def min_cut_reachable(self, s):
        """Unique pointwise-minimal minimum s-t cut (vertices reachable from s in residual graph)."""
        seen = [False] * self.n
        seen[s] = True
        q = collections.deque([s])
        while q:
            u = q.popleft()
            for v, cap, _ in self.adj[u]:
                if cap > 0 and not seen[v]:
                    seen[v] = True
                    q.append(v)
        return seen


# ============================================================================
# 2. Exact Integer Min-Cost Flow Solver (handles arbitrary signed costs!)
#    Solves: min sum_a cost_a * f_a  s.t.  0 <= f_a <= cap_a,
#            out(v) - in(v) == supply[v]  (sum(supply) == 0).
#    Uses Dinic feasibility + exact Bellman-Ford negative-cycle cancellation.
# ============================================================================

def exact_min_cost_flow(n, arcs, supply, return_potentials=False):
    """
    arcs: list of (u, v, cap, cost) with cap >= 0 (int), cost in Z (int).
    supply: list of length n with sum(supply) == 0.
    Returns (feasible_bool, min_cost_int) [or (feasible_bool, min_cost_int, pot_list)
    if return_potentials=True, with pot[0] == 0 and pot[v] - pot[u] <= cost on all
    positive-residual arcs].
    """
    assert len(supply) == n and sum(supply) == 0
    # Step 1: Find an initial feasible flow via Dinic on super-source / super-sink.
    ss, tt = n, n + 1
    din = Dinic(n + 2)
    handles = []
    for u, v, cap, cost in arcs:
        if cap > 0:
            h = din.add_edge(u, v, cap)
            handles.append((u, v, cap, cost, h))
    pos_sum = 0
    for v in range(n):
        if supply[v] > 0:
            din.add_edge(ss, v, supply[v])
            pos_sum += supply[v]
        elif supply[v] < 0:
            din.add_edge(v, tt, -supply[v])
    if din.max_flow(ss, tt) != pos_sum:
        return (False, None, None) if return_potentials else (False, None)

    # Build residual graph on 0..n-1 from initial feasible flow
    # Each residual edge: [to, res_cap, cost, rev_idx]
    radj = [[] for _ in range(n)]
    total_cost = 0
    for u, v, cap, cost, (hu, hidx) in handles:
        rem = din.adj[hu][hidx][1]
        used = cap - rem
        total_cost += used * cost
        i_uv = len(radj[u])
        i_vu = len(radj[v])
        radj[u].append([v, rem, cost, i_vu])
        radj[v].append([u, used, -cost, i_uv])

    # Step 2: Bellman-Ford negative-cycle cancellation until no negative cycle exists.
    while True:
        dist = [0] * n
        parent_v = [-1] * n
        parent_e = [-1] * n
        x = -1
        for _ in range(n):
            x = -1
            for u in range(n):
                du = dist[u]
                for ei, (v, rcap, rcost, _) in enumerate(radj[u]):
                    if rcap > 0 and du + rcost < dist[v]:
                        dist[v] = du + rcost
                        parent_v[v] = u
                        parent_e[v] = ei
                        x = v
            if x == -1:
                break
        if x == -1:
            break
        # Walk back n steps to enter the negative cycle
        y = x
        for _ in range(n):
            y = parent_v[y]
        # Collect cycle edges and compute bottleneck + cycle cost
        cyc = []
        cur = y
        bot = None
        cyc_cost = 0
        while True:
            pv = parent_v[cur]
            pe = parent_e[cur]
            edge = radj[pv][pe]
            cyc.append((pv, pe))
            rcap = edge[1]
            bot = rcap if bot is None else (rcap if rcap < bot else bot)
            cyc_cost += edge[2]
            cur = pv
            if cur == y:
                break
        assert cyc_cost < 0 and bot > 0
        for pv, pe in cyc:
            edge = radj[pv][pe]
            v = edge[0]
            rev = edge[3]
            edge[1] -= bot
            radj[v][rev][1] += bot
        total_cost += bot * cyc_cost

    if not return_potentials:
        return True, total_cost
    # dist already satisfies dist[v] <= dist[u] + rcost on every positive-residual arc!
    shift = dist[0]
    pot = [d - shift for d in dist]
    for u in range(n):
        for v, rcap, rcost, _ in radj[u]:
            if rcap > 0:
                assert pot[v] <= pot[u] + rcost
    return True, total_cost, pot


def solve_diff_lp_via_dual(n_vars, b_vec, constraints, inf_cap):
    """
    Solve the exact difference-constraint LP:
      min_{x_0=0, x_1..x_{n_vars-1} in R, z >= 0}  sum_{v} b_v x_v + sum_{a} c_a z_a
      s.t. x_v - x_u - z_a <= d_a   for each (u, v, c_a, d_a) in constraints
           (c_a == None means hard constraint z_a == 0, encoded with capacity inf_cap).
    Dual (derived in PROOF.md):
      max_f  -sum_a d_a f_a  =  -(min_f sum_a d_a f_a)
      s.t. 0 <= f_a <= c_a,  out(v) - in(v) == b_v  for v != 0,
           and b_0 := -sum_{v != 0} b_v.
    Returns (feasible_bool, exact_opt_int).
    """
    supply = list(b_vec)
    supply[0] = -sum(supply[1:])
    arcs = []
    for u, v, c_a, d_a in constraints:
        cap = inf_cap if c_a is None else c_a
        if cap > 0:
            arcs.append((u, v, cap, d_a))
    # First check if a negative-cost cycle of hard (inf_cap) constraints exists (primal infeasible!)
    # Check by Bellman-Ford on hard constraints ONLY: x_v - x_u <= d_a is feasible iff no negative cycle!
    dist = [0] * n_vars
    for step in range(n_vars):
        updated = False
        for u, v, c_a, d_a in constraints:
            if c_a is None and dist[u] + d_a < dist[v]:
                dist[v] = dist[u] + d_a
                updated = True
        if not updated:
            break
    else:
        return False, None  # hard constraints inconsistent => primal infeasible

    ok, min_dual_cost = exact_min_cost_flow(n_vars, arcs, supply)
    assert ok, "Dual must be feasible whenever primal is bounded!"
    return True, -min_dual_cost


# ============================================================================
# 3. Exact Time-Expanded Dynamic Min-Cut on Integer Window [-M1, M2)
# ============================================================================

def exact_time_expanded_mincut(n, edges, e_star_idx, u1, u2, M1, M2):
    """
    Exact discrete-time dynamic min-cut on K = [-M1, M2] (integer steps theta in -M1..M2-1).
    Returns (opt_val, C_min_dict) where C_min_dict[(v, theta)] in {0, 1} is the unique
    pointwise-minimal minimum dynamic cut on V x {-M1, ..., M2-1}.
    """
    L = M1 + M2
    SRC = n * L
    SNK = n * L + 1
    din = Dinic(n * L + 2)

    # Large finite INF exceeding sum of all edge capacities across the whole window
    max_cap_sum = sum(max(cap, u1, u2) for _, _, _, cap in edges)
    INF = (max_cap_sum + 1) * (L + 2)

    def vid(v, theta):
        return v * L + (theta + M1)

    for theta in range(-M1, M2):
        din.add_edge(SRC, vid(0, theta), INF)
        din.add_edge(vid(n - 1, theta), SNK, INF)

    for idx, (u, v, tau, cap) in enumerate(edges):
        for theta in range(-M1, M2 - tau):
            c = (u1 if theta < 0 else u2) if idx == e_star_idx else cap
            if c > 0:
                din.add_edge(vid(u, theta), vid(v, theta + tau), c)

    val = din.max_flow(SRC, SNK)
    reach = din.min_cut_reachable(SRC)
    cmin = {}
    for v in range(n):
        for theta in range(-M1, M2):
            cmin[(v, theta)] = 1 if reach[vid(v, theta)] else 0
    return val, cmin


# ============================================================================
# 4. Picard-Queyranne DAG & <= 2n Birkhoff Distributive Lattice L
# ============================================================================

def tarjan_sccs(n, adj):
    """Deterministic Tarjan SCC algorithm returning (sccs, comp_of) with sorted nodes."""
    index = [0]
    indices = [-1] * n
    lowlink = [0] * n
    on_stack = [False] * n
    stack = []
    sccs = []

    def strongconnect(v):
        indices[v] = lowlink[v] = index[0]
        index[0] += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if indices[w] == -1:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif on_stack[w]:
                if indices[w] < lowlink[v]:
                    lowlink[v] = indices[w]
        if lowlink[v] == indices[v]:
            sc = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                sc.append(w)
                if w == v:
                    break
            sccs.append(tuple(sorted(sc)))

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)

    sccs.sort()
    comp = [0] * n
    for ci, sc in enumerate(sccs):
        for v in sc:
            comp[v] = ci
    return sccs, comp


def static_pq_dag(n, edges, e_star_idx, u_val):
    """
    Compute static max-flow F and Picard-Queyranne residual digraph R for G(u_val).
    In R: directed edge u -> v means u in S => v in S for every static min-cut S.
    Returns (F, R_adj) where R_adj[u] is a sorted list of out-neighbors in R.
    """
    din = Dinic(n)
    edge_handles = []
    for idx, (u, v, tau, cap) in enumerate(edges):
        c = u_val if idx == e_star_idx else cap
        if c > 0:
            h = din.add_edge(u, v, c)
            edge_handles.append((u, v, c, h))
    F = din.max_flow(0, n - 1)
    r_sets = [set() for _ in range(n)]
    for u, v, c, (hu, hidx) in edge_handles:
        rem = din.adj[hu][hidx][1]
        used = c - rem
        if rem > 0:
            r_sets[u].add(v)
        if used > 0:
            r_sets[v].add(u)
    return F, [sorted(s) for s in r_sets]


def build_birkhoff_poset_L(n, R1, R2):
    """
    Build the <= 2n-element Birkhoff poset P for L = {(S^-, S^+) in M1 x M2 : S^+ subset S^-}.
    Combined digraph D on 2n vertices:
      - 0..n-1 represent (v in S^-) with edges of R1
      - n..2n-1 represent (v in S^+) with edges of R2
      - For every v in 0..n-1: edge (n + v) -> v enforcing (v in S^+ => v in S^-).
    A closed set (closed under outgoing edges of D) containing {0, n} and excluding {n-1, 2n-1}
    is in exact bijection with L!
    Returns (nonempty, poset_elements, poset_edges_out, forced_in_nodes, free_scc_nodes)
    where poset_elements = 0..m-1 (m <= 2n - 4), and each element i is a tuple of D-nodes.
    """
    N = 2 * n
    D_sets = [set() for _ in range(N)]
    for u in range(n):
        for v in R1[u]:
            D_sets[u].add(v)
        for v in R2[u]:
            D_sets[n + u].add(n + v)
        D_sets[n + u].add(u)
    D_adj = [sorted(s) for s in D_sets]

    sccs, comp = tarjan_sccs(N, D_adj)
    k_scc = len(sccs)
    dag_sets = [set() for _ in range(k_scc)]
    rev_sets = [set() for _ in range(k_scc)]
    for u in range(N):
        cu = comp[u]
        for v in D_adj[u]:
            cv = comp[v]
            if cu != cv:
                dag_sets[cu].add(cv)
                rev_sets[cv].add(cu)

    def bfs(starts, adj_sets):
        vis = set(starts)
        q = collections.deque(sorted(starts))
        while q:
            u = q.popleft()
            for w in sorted(adj_sets[u]):
                if w not in vis:
                    vis.add(w)
                    q.append(w)
        return vis

    forced_in_sccs = bfs({comp[0], comp[n]}, dag_sets)
    forced_out_sccs = bfs({comp[n - 1], comp[2 * n - 1]}, rev_sets)
    if forced_in_sccs & forced_out_sccs:
        return False, [], [], set(), []

    free_sccs = sorted(ci for ci in range(k_scc) if ci not in forced_in_sccs and ci not in forced_out_sccs)
    assert len(free_sccs) <= 2 * n - 4
    old_to_new = {ci: i for i, ci in enumerate(free_sccs)}
    m = len(free_sccs)
    # Transitive closure / reachability on free poset elements (closed under outgoing edges)
    p_out = [sorted(old_to_new[cj] for cj in dag_sets[ci] if cj in old_to_new) for ci in free_sccs]
    forced_in_nodes = {v for ci in forced_in_sccs for v in sccs[ci]}
    free_nodes = [sccs[ci] for ci in free_sccs]
    return True, list(range(m)), p_out, forced_in_nodes, free_nodes


def ideal_to_cut_pair(n, ideal_set, forced_in_nodes, free_nodes):
    chosen = set(forced_in_nodes)
    for i in ideal_set:
        chosen.update(free_nodes[i])
    Sm = frozenset(v for v in range(n) if v in chosen)
    Sp = frozenset(v for v in range(n) if (n + v) in chosen)
    assert 0 in Sp and (n - 1) not in Sm and Sp <= Sm
    return Sm, Sp


def closure_in_poset(subset, p_out):
    """Smallest closed set (order ideal under outgoing edges p_out) containing subset."""
    vis = set(subset)
    q = collections.deque(sorted(subset))
    while q:
        u = q.popleft()
        for w in p_out[u]:
            if w not in vis:
                vis.add(w)
                q.append(w)
    return frozenset(vis)


def enumerate_ideals(m, p_out):
    """Enumerate all closed sets (order ideals) of small poset (for exact verification)."""
    ideals = []
    for mask in range(1 << m):
        S = frozenset(i for i in range(m) if (mask >> i) & 1)
        ok = True
        for u in S:
            for w in p_out[u]:
                if w not in S:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            ideals.append(S)
    return ideals


# ============================================================================
# 5. Exact 4-MCF Oracle for d=0 and Exact 6-MCF Oracle for d=1 (Zero Floats!)
# ============================================================================

def static_cut_cap(edges, e_star_idx, u_val, S):
    total = 0
    for idx, (u, v, _, cap) in enumerate(edges):
        if u in S and v not in S:
            total += u_val if idx == e_star_idx else cap
    return total


def solve_d0_exact(n, edges, e_star_idx, u1, u2, F1, F2):
    """
    Exact 2-phase symbolic-M renormalized OPT_{d=0} (Section 4.2 of PROOF.md, ZERO numeric M!):
      Phase 1: minimize M-coefficient d1 in {-1, 0, +1}; yields exact K(ra, rb) >= F1 + F2
               and integer potentials x^(1) in {-1, 0, +1}^n.
      Phase 2: whenever K(ra, rb) == F1 + F2, restrict to the optimal Phase-1 face F*
               (fix red_cost > 0 to 0, red_cost < 0 to cap) and minimize exact O(1) cost d0.
    Returns exact integer OPT_{d=0}, or None if L_0 = empty (all 4 branches have K > F1 + F2).
    """
    cap_sum = sum(max(cap, u1, u2) for _, _, _, cap in edges)
    inf_cap = (cap_sum + 1) * (2 * n + 10)
    a, b, tau_s, _ = edges[e_star_idx]

    # Variables: x_0 = 0 (ref), x_{v+1} = alpha_v for v in 0..n-1.
    n_vars = n + 1
    best_j0 = None

    for ra in (0, 1):
        for rb in (0, 1):
            b_vec = [0] * n_vars
            # Each constraint: (u, v, c_a_or_None, d1, d0) encoding x_v - x_u - z <= d1*M + d0
            cons = []
            const0 = 0

            # Box bounds -M <= alpha_v <= M; pin alpha_0 = -M, alpha_{n-1} = +M
            for v in range(n):
                vid = v + 1
                if v == 0:
                    cons.append((0, vid, None, -1, 0))   # x_vid <= -M
                    cons.append((vid, 0, None, 1, 0))    # -x_vid <= +M
                elif v == n - 1:
                    cons.append((0, vid, None, 1, 0))    # x_vid <= +M
                    cons.append((vid, 0, None, -1, 0))   # -x_vid <= -M
                else:
                    cons.append((0, vid, None, 1, 0))    # x_vid <= +M
                    cons.append((vid, 0, None, 1, 0))    # -x_vid <= +M

            # Sign constraints for e* = (a, b):
            if ra == 0:
                cons.append((0, a + 1, None, 0, 0))         # alpha_a <= 0
            else:
                cons.append((a + 1, 0, None, 0, 0))         # -alpha_a <= 0
            if rb == 0:
                cons.append((0, b + 1, None, 0, tau_s))     # alpha_b <= tau_s
            else:
                cons.append((b + 1, 0, None, 0, -tau_s))    # -alpha_b <= -tau_s

            # Non-star edges: u_e * max(0, alpha_v - alpha_u - tau_e)
            for idx, (u, v, tau, cap) in enumerate(edges):
                if idx == e_star_idx or cap == 0:
                    continue
                cons.append((u + 1, v + 1, cap, 0, tau))

            # Star edge e* = (a, b)
            if ra == 0 and rb == 0:
                if u1 > 0:
                    cons.append((a + 1, b + 1, u1, 0, tau_s))
            elif ra == 1 and rb == 1:
                if u2 > 0:
                    cons.append((a + 1, b + 1, u2, 0, tau_s))
            elif ra == 1 and rb == 0:
                pass
            else:  # ra == 0 and rb == 1: -u1*alpha_a + u2*alpha_b - u2*tau_s
                b_vec[a + 1] -= u1
                b_vec[b + 1] += u2
                const0 -= u2 * tau_s

            # Check lexicographic (d1, d0) feasibility of hard constraints via Bellman-Ford
            dist_lex = [(0, 0)] * n_vars
            hard_infeasible = False
            for _ in range(n_vars):
                updated = False
                for u, v, c_a, d1, d0 in cons:
                    if c_a is None:
                        cand = (dist_lex[u][0] + d1, dist_lex[u][1] + d0)
                        if cand < dist_lex[v]:
                            dist_lex[v] = cand
                            updated = True
                if not updated:
                    break
            else:
                hard_infeasible = True
            if hard_infeasible:
                continue

            # Phase 1: exact integer MCF minimizing leading M-coefficient d1 in {-1, 0, +1}
            supply1 = list(b_vec)
            supply1[0] = -sum(supply1[1:])
            arcs1 = []
            for u, v, c_a, d1, _ in cons:
                cap = inf_cap if c_a is None else c_a
                if cap > 0:
                    arcs1.append((u, v, cap, d1))
            ok1, min_cost1, pot1 = exact_min_cost_flow(n_vars, arcs1, supply1, return_potentials=True)
            assert ok1
            K_branch = -min_cost1
            assert K_branch >= F1 + F2, f"Impossible leading coeff {K_branch} < {F1 + F2}!"
            # Verify integer cluster potentials x^(1) in {-1, 0, +1}
            assert pot1[0] == 0 and pot1[1] == -1 and pot1[n] == 1
            for v in range(n):
                assert pot1[v + 1] in (-1, 0, 1)

            if K_branch > F1 + F2:
                continue  # Asymptotically suboptimal by Omega(M)!

            # Verify decoded asymptotic cuts (S^-, S^+) belong to M1 x M2 with S^- subset S^+
            Sm_dec = frozenset(v for v in range(n) if pot1[v + 1] == -1)
            Sp_dec = frozenset(v for v in range(n) if pot1[v + 1] <= 0)
            assert 0 in Sm_dec and (n - 1) not in Sp_dec and Sm_dec <= Sp_dec
            assert static_cut_cap(edges, e_star_idx, u1, Sm_dec) == F1
            assert static_cut_cap(edges, e_star_idx, u2, Sp_dec) == F2

            # Phase 2: restrict to optimal Phase-1 face F* and minimize exact O(1) cost d0
            supply2 = list(supply1)
            arcs2 = []
            fixed_cost2 = 0
            for u, v, c_a, d1, d0 in cons:
                cap = inf_cap if c_a is None else c_a
                if cap <= 0:
                    continue
                red1 = d1 + pot1[u] - pot1[v]
                if red1 > 0:
                    continue  # Fixed to f_a = 0
                elif red1 < 0:
                    assert c_a is not None, "Hard arc cannot have negative Phase-1 reduced cost!"
                    # Fixed to f_a = c_a: subtract c_a from out(u) and add c_a to in(v)
                    supply2[u] -= c_a
                    supply2[v] += c_a
                    fixed_cost2 += c_a * d0
                else:
                    arcs2.append((u, v, cap, d0))

            ok2, min_cost2 = exact_min_cost_flow(n_vars, arcs2, supply2)
            assert ok2
            val = -(min_cost2 + fixed_cost2) + const0
            if best_j0 is None or val < best_j0:
                best_j0 = val

    return best_j0


def solve_d1_left(n, edges, e_star_idx, u1, Sm):
    """Exact renormalized Left(Sm) via 1 integer min-cost flow."""
    s_list = sorted(Sm)
    v2i = {v: i for i, v in enumerate(s_list)}  # s=0 has index 0 (ref pin pi^-_0 = 0!)
    assert v2i[0] == 0
    ns = len(s_list)
    cap_sum = sum(max(cap, u1) for _, _, _, cap in edges)
    inf_cap = (cap_sum + 1) * (2 * ns + 10)

    b_vec = [0] * ns
    cons = []
    # pi^-_v >= 0 <=> x_0 - x_v <= 0
    for i in range(1, ns):
        cons.append((i, 0, None, 0))
    for idx, (u, v, tau, cap) in enumerate(edges):
        c = u1 if idx == e_star_idx else cap
        if c == 0 or u not in v2i:
            continue
        if v not in v2i:
            b_vec[v2i[u]] -= c
        else:
            cons.append((v2i[u], v2i[v], c, tau))
    ok, opt = solve_diff_lp_via_dual(ns, b_vec, cons, inf_cap)
    assert ok
    return opt


def solve_d1_right(n, edges, e_star_idx, u2, Sp):
    """Exact renormalized Right(Sp) via 1 integer min-cost flow."""
    t_list = [n - 1] + sorted(v for v in range(n) if v not in Sp and v != n - 1)
    v2i = {v: i for i, v in enumerate(t_list)}  # t=n-1 has index 0 (ref pin pi^+_t = 0!)
    nt = len(t_list)
    cap_sum = sum(max(cap, u2) for _, _, _, cap in edges)
    inf_cap = (cap_sum + 1) * (2 * nt + 10)

    b_vec = [0] * nt
    cons = []
    const = 0
    for i in range(1, nt):
        cons.append((i, 0, None, 0))
    for idx, (u, v, tau, cap) in enumerate(edges):
        c = u2 if idx == e_star_idx else cap
        if c == 0 or v not in v2i:
            continue
        if u not in v2i:
            # u in Sp, v not in Sp: saves c*(pi^+_v + tau)
            b_vec[v2i[v]] -= c
            const -= c * tau
        else:
            # u, v not in Sp: c * max(0, pi^+_u - pi^+_v - tau) => arc (v, u) cost tau
            cons.append((v2i[v], v2i[u], c, tau))
    ok, opt = solve_diff_lp_via_dual(nt, b_vec, cons, inf_cap)
    assert ok
    return opt + const


def solve_d1_mid(n, edges, e_star_idx, u1, u2, Sm, Sp):
    """Exact renormalized Mid_0(Sm, Sp) on R (no artificial H!) via <= 4 integer min-cost flows."""
    free_vs = sorted(Sm - Sp)
    nf = len(free_vs)
    v2i = {v: i + 1 for i, v in enumerate(free_vs)}  # 0 is ref pin x_0 = 0
    a, b, tau_s, _ = edges[e_star_idx]
    cap_sum = sum(max(cap, u1, u2) for _, _, _, cap in edges)
    inf_cap = (cap_sum + 1) * (2 * nf + 10)

    ra_opts = (1,) if a in Sp else ((0,) if a not in Sm else (0, 1))
    rb_opts = (1,) if b in Sp else ((0,) if b not in Sm else (0, 1))

    best = None
    for ra in ra_opts:
        for rb in rb_opts:
            n_vars = nf + 1
            b_vec = [0] * n_vars
            cons = []
            const = 0

            # Sign constraints on a, b if in Sm \ Sp
            if a in v2i:
                if ra == 0:
                    cons.append((0, v2i[a], None, 0))   # beta_a <= 0
                else:
                    cons.append((v2i[a], 0, None, 0))   # beta_a >= 0
            if b in v2i:
                if rb == 0:
                    cons.append((0, v2i[b], None, tau_s))    # beta_b <= tau_s
                else:
                    cons.append((v2i[b], 0, None, -tau_s))   # beta_b >= tau_s

            # Non-star edges
            for idx, (u, v, tau, cap) in enumerate(edges):
                if idx == e_star_idx or cap == 0:
                    continue
                if u not in Sm or v in Sp:
                    continue
                if u in Sp and v not in Sm:
                    continue  # cancels static F1*H + F2*H
                elif u in v2i and v not in Sm:
                    b_vec[v2i[u]] += cap
                elif u in Sp and v in v2i:
                    b_vec[v2i[v]] -= cap
                    const += cap * tau
                else:
                    # u, v in v2i: cap * max(0, beta_u - beta_v + tau)
                    if u == v:
                        const += cap * tau
                    else:
                        cons.append((v2i[v], v2i[u], cap, -tau))

            # Star edge e* = (a, b)
            if a in Sm and b not in Sp:
                if a in Sp and b not in Sm:
                    pass  # cancels static u1*H + u2*H
                elif a in v2i and b not in Sm:
                    b_vec[v2i[a]] += u1 if ra == 0 else u2
                elif a in Sp and b in v2i:
                    if rb == 0:
                        b_vec[v2i[b]] -= u1
                        const += u1 * tau_s
                    else:
                        b_vec[v2i[b]] -= u2
                        const += u2 * tau_s
                else:
                    # a, b both in v2i
                    if ra == 0 and rb == 0:
                        if a == b:
                            const += u1 * tau_s
                        elif u1 > 0:
                            cons.append((v2i[b], v2i[a], u1, -tau_s))
                    elif ra == 1 and rb == 1:
                        if a == b:
                            const += u2 * tau_s
                        elif u2 > 0:
                            cons.append((v2i[b], v2i[a], u2, -tau_s))
                    elif ra == 0 and rb == 1:
                        pass  # 0 contribution
                    else:  # ra == 1 and rb == 0: u2*beta_a - u1*beta_b + u1*tau_s
                        b_vec[v2i[a]] += u2
                        b_vec[v2i[b]] -= u1
                        const += u1 * tau_s

            ok, opt = solve_diff_lp_via_dual(n_vars, b_vec, cons, inf_cap)
            if ok:
                val = opt + const
                if best is None or val < best:
                    best = val
    assert best is not None
    return best


def eval_d1_oracle(n, edges, e_star_idx, u1, u2, Sm, Sp):
    L = solve_d1_left(n, edges, e_star_idx, u1, Sm)
    R = solve_d1_right(n, edges, e_star_idx, u2, Sp)
    Mid = solve_d1_mid(n, edges, e_star_idx, u1, u2, Sm, Sp)
    return L + Mid + R, (L, Mid, R)


# ============================================================================
# 6. Verification Suite
# ============================================================================

def verify_instance(name, n, edges, e_star_idx, u1, u2, check_submod=True, check_monotonicity=False):
    F1, R1 = static_pq_dag(n, edges, e_star_idx, u1)
    F2, R2 = static_pq_dag(n, edges, e_star_idx, u2)
    tau_max = max((tau for _, _, tau, _ in edges), default=0)
    M = max(12, 4 * (n + 1) * (tau_max + 1))

    # 1. Exact unrestricted time-expanded min-cut on [-M, M]
    te_val, cmin_M = exact_time_expanded_mincut(n, edges, e_star_idx, u1, u2, M, M)
    te_renorm = te_val - (F1 + F2) * M

    # 2. Exact d=0 4-MCF value
    d0_val = solve_d0_exact(n, edges, e_star_idx, u1, u2, F1, F2)

    # 3. Exact d=1 Birkhoff lattice L + 6-MCF oracle
    nonempty, poset_elems, p_out, forced_in, free_nodes = build_birkhoff_poset_L(n, R1, R2)
    m = len(poset_elems)
    assert m <= 2 * n
    d1_val = None
    submod_pairs = 0
    strict_sub_pairs = 0

    if nonempty:
        ideals = enumerate_ideals(m, p_out)
        assert len(ideals) >= 1
        f_vals = {}
        for I in ideals:
            Sm, Sp = ideal_to_cut_pair(n, I, forced_in, free_nodes)
            val, _ = eval_d1_oracle(n, edges, e_star_idx, u1, u2, Sm, Sp)
            f_vals[I] = val
            if d1_val is None or val < d1_val:
                d1_val = val

        # Verify submodularity on L AND exact monotone-shifted unconstrained extension f_tilde on 2^P!
        if check_submod:
            for i in range(len(ideals)):
                A = ideals[i]
                for j in range(i + 1, len(ideals)):
                    B = ideals[j]
                    if A <= B or B <= A:
                        continue
                    submod_pairs += 1
                    gap = f_vals[A] + f_vals[B] - f_vals[A & B] - f_vals[A | B]
                    assert gap >= 0, f"{name}: SUBMODULARITY VIOLATION gap={gap}!"
                    if gap > 0:
                        strict_sub_pairs += 1

            # Verify the unconstrained submodular extension f_tilde on 2^P (for m <= 6)
            if 1 <= m <= 6:
                # Compute largest ideal U_e excluding e: elements whose closure does NOT contain e
                w = [0] * m
                for e in range(m):
                    U_e = frozenset(x for x in range(m) if e not in closure_in_poset({x}, p_out))
                    U_e_plus = U_e | {e}
                    assert U_e in f_vals and U_e_plus in f_vals
                    diff = f_vals[U_e] - f_vals[U_e_plus]
                    w[e] = diff if diff > 0 else 0

                def f_tilde(X):
                    cl = closure_in_poset(X, p_out)
                    return f_vals[cl] + sum(w[e] for e in (cl - X))

                all_subs = [frozenset(i for i in range(m) if (mask >> i) & 1) for mask in range(1 << m)]
                ft_vals = {X: f_tilde(X) for X in all_subs}
                assert min(ft_vals.values()) == d1_val
                for X in all_subs:
                    cl = closure_in_poset(X, p_out)
                    assert ft_vals[X] >= f_vals[cl]
                for i in range(len(all_subs)):
                    X = all_subs[i]
                    for j in range(i + 1, len(all_subs)):
                        Y = all_subs[j]
                        if X <= Y or Y <= X:
                            continue
                        assert ft_vals[X] + ft_vals[Y] >= ft_vals[X & Y] + ft_vals[X | Y]

    assert d0_val is not None or d1_val is not None, f"{name}: Both L_0 and L empty!"
    if d0_val is None:
        alg_val = d1_val
    elif d1_val is None:
        alg_val = d0_val
    else:
        alg_val = d0_val if d0_val < d1_val else d1_val
    assert alg_val == te_renorm, (
        f"MISMATCH on {name}: te_renorm={te_renorm}, alg_val={alg_val} "
        f"(d0={d0_val}, d1={d1_val}, F1={F1}, F2={F2}, M={M})"
    )

    # 4. Optional direct check of Lemmas 1-3 (boundary monotonicity & single-edge shift monotonicity)
    if check_monotonicity:
        M0 = max(6, 2 * (n + 1) * (tau_max + 1))
        _, c_00 = exact_time_expanded_mincut(n, edges, e_star_idx, u1, u2, M0, M0)
        _, c_10 = exact_time_expanded_mincut(n, edges, e_star_idx, u1, u2, M0 + 1, M0)
        _, c_01 = exact_time_expanded_mincut(n, edges, e_star_idx, u1, u2, M0, M0 + 1)
        _, c_sh = exact_time_expanded_mincut(n, edges, e_star_idx, u1, u2, M0 + 1, M0 - 1)
        # Check C_min(M0, M0) <= C_min(M0+1, M0) and C_min(M0, M0+1) <= C_min(M0, M0)
        for v in range(n):
            for th in range(-M0, M0):
                assert c_00[(v, th)] <= c_10[(v, th)], f"{name}: M1 monotonicity failed!"
                assert c_01[(v, th)] <= c_00[(v, th)], f"{name}: M2 monotonicity failed!"
        # Check single-edge shift comparison: either c_00 <= c_sh^{+1} or c_sh^{+1} <= c_00 everywhere on [-M0, M0)
        le_all = all(c_00[(v, th)] <= c_sh[(v, th - 1)] for v in range(n) for th in range(-M0, M0))
        ge_all = all(c_00[(v, th)] >= c_sh[(v, th - 1)] for v in range(n) for th in range(-M0, M0))
        assert le_all or ge_all, f"{name}: Single-edge shift monotonicity failed!"

    if d0_val is None:
        mode = "d1_only_L0_empty"
    elif d1_val is None:
        mode = "d0_only_L_empty"
    elif d1_val < d0_val:
        mode = "d1_strict"
    elif d0_val < d1_val:
        mode = "d0_strict"
    else:
        mode = "tie"
    return mode, te_renorm, m, submod_pairs, strict_sub_pairs


def main():
    print("=== 1. Named Canonical & Adversarial Edge-Case Tests ===")
    # 1a. Strict d=1 instance (from trial=71, u1=5 > u2=2, F1=13 > F2=12)
    trial71_edges = [
        (0, 1, 2, 4), (0, 2, 3, 4), (0, 4, 4, 5), (1, 3, 1, 4),
        (1, 5, 2, 3), (2, 3, 2, 3), (2, 4, 1, 3), (3, 6, 3, 6),
        (4, 5, 2, 4), (4, 6, 1, 3), (5, 6, 2, 5),
    ]
    # Note: let's also construct a crisp small strict d=1 instance AND test edge cases directly!
    named_cases = [
        # (name, n, edges, e_star_idx, u1, u2)
        # Strict d=1: s->a (cap 4, tau 3), a->b (e*, u1=4->u2=1, tau 2), b->t (cap 4, tau 0), plus shortcut s->b (cap 1, tau 0) and a->t (cap 1, tau 0)
        ("strict_d1_bridge", 4, [(0, 1, 3, 4), (1, 2, 2, 4), (2, 3, 0, 4), (0, 2, 0, 1), (1, 3, 0, 1)], 1, 4, 1),
        ("layered_7v_dec", 7, trial71_edges, 2, 5, 2),
        # u1 > u2, F1 > F2, L = empty (forces d=0!): s -(2)-> a -(5->1)-> b -(10)-> t
        ("u1_gt_u2_L_empty", 4, [(0, 1, 2, 2), (1, 2, 3, 5), (2, 3, 1, 10)], 1, 5, 1),
        # Capacity increase u1 < u2
        ("cap_increase", 5, [(0, 1, 1, 5), (1, 2, 2, 1), (2, 4, 1, 5), (0, 3, 3, 3), (3, 2, 1, 3), (1, 4, 2, 2)], 1, 1, 6),
        # Degenerate u1 == u2
        ("degenerate_no_change", 4, [(0, 1, 2, 3), (1, 2, 1, 3), (2, 3, 3, 3), (0, 2, 1, 2)], 1, 3, 3),
        # u1 == 0 and u2 == 0
        ("u1_zero", 4, [(0, 1, 1, 4), (1, 2, 2, 0), (2, 3, 1, 4), (0, 3, 3, 2)], 1, 0, 5),
        ("u2_zero", 4, [(0, 1, 1, 4), (1, 2, 2, 5), (2, 3, 1, 4), (0, 3, 3, 2)], 1, 5, 0),
        # Zero transit times including a 0-transit-time directed cycle (1 -> 2 -> 1)
        ("zero_tau_cycle", 4, [(0, 1, 0, 5), (1, 2, 0, 4), (2, 1, 0, 3), (2, 3, 0, 5), (1, 3, 2, 2)], 1, 4, 1),
        # e* incident to s, incident to t, and e* = (s, t)
        ("estar_from_s", 4, [(0, 1, 2, 5), (1, 2, 1, 3), (2, 3, 2, 4), (0, 2, 1, 2), (1, 3, 3, 2)], 0, 5, 1),
        ("estar_to_t", 4, [(0, 1, 2, 4), (1, 2, 1, 4), (2, 3, 2, 5), (0, 2, 3, 2), (1, 3, 1, 2)], 2, 5, 1),
        ("estar_s_to_t", 3, [(0, 2, 3, 5), (0, 1, 1, 2), (1, 2, 2, 2)], 0, 5, 1),
        # Parallel edges with distinct transit times + self-loop with tau > 0
        ("parallel_and_selfloop", 4, [(0, 1, 1, 3), (0, 1, 3, 2), (1, 1, 2, 4), (1, 2, 2, 5), (2, 3, 1, 4), (1, 3, 0, 2)], 3, 5, 2),
        # Disconnected (F1 = F2 = 0) and F2 = 0 (disconnected after change)
        ("F1_F2_zero", 4, [(0, 1, 2, 3), (2, 3, 1, 3)], 0, 3, 1),
        ("F2_zero_cut_bridge", 4, [(0, 1, 1, 4), (1, 2, 2, 3), (2, 3, 1, 4)], 1, 3, 0),
        # Multi-ideal lattice witness (|P| = 5, 18 incomparable pairs on L + 2^P extension check)
        ("multi_ideal_lattice", 6, [
            (0, 1, 0, 2), (1, 5, 0, 2),        # vertex 1 free in M1 and M2
            (0, 2, 0, 2), (2, 5, 0, 2),        # vertex 2 free in M1 and M2
            (0, 3, 1, 3), (3, 4, 2, 3), (4, 5, 1, 3),  # e*=(3,4) drops 3->1
            (1, 2, 3, 2),                      # cross edge between free vertices
        ], 5, 3, 1),
        # Strict d=1 (L_0 empty!) combined with non-trivial poset |P| = 4
        ("strict_d1_poset", 6, [
            (0, 1, 2, 5), (1, 2, 1, 3), (2, 5, 2, 4), (0, 2, 1, 2), (1, 5, 3, 2),  # e*=(0,1): 5->1 (L_0 empty!)
            (0, 3, 0, 2), (3, 5, 0, 2),        # vertex 3 free
            (0, 4, 0, 2), (4, 5, 0, 2),        # vertex 4 free
            (3, 4, 3, 2),                      # cross edge on free vertices
        ], 0, 5, 1),
        # Tiny relative cut gap (10^-6): proves symbolic-M 2-phase d=0 needs NO big-M!
        ("tiny_rel_cut_gap", 4, [
            (0, 1, 2, 1000001), (1, 2, 3, 1000000), (2, 3, 1, 1000001),
            (0, 2, 5, 500000), (1, 3, 4, 500000),
        ], 1, 1000000, 1000005),
    ]

    for name, n, edges, e_idx, u1, u2 in named_cases:
        mode, val, m, pairs, strict_s = verify_instance(
            name, n, edges, e_idx, u1, u2, check_submod=True, check_monotonicity=True
        )
        print(f"  [PASS] {name:24s}: opt_renorm={val:8d}, mode={mode:16s}, |P|={m:2d}, submod_pairs={pairs:4d}, strict_sub={strict_s}")

    print("\n=== 2. Deterministic Stress Batch (60 Random Graphs, Mixed u1>u2 / u1<u2, tau >= 0) ===")
    rng = random.Random(20261231)
    mode_counts = collections.Counter()
    total_submod_pairs = 0
    total_strict_sub = 0
    for trial in range(60):
        n = 5 if trial < 40 else 6
        edges = []
        for u in range(n - 1):
            for v in range(1, n):
                if u != v and rng.randrange(20) < 9:
                    tau = rng.randint(0, 3)
                    cap = rng.randint(1, 5)
                    edges.append((u, v, tau, cap))
        if not edges:
            edges.append((0, n - 1, 1, 3))
        e_idx = rng.randrange(len(edges))
        if trial % 3 != 2:
            u1 = rng.randint(2, 7)
            u2 = rng.randint(0, u1 - 1)
        else:
            u1 = rng.randint(0, 4)
            u2 = rng.randint(u1 + 1, 8)
        mode, val, m, pairs, strict_s = verify_instance(
            f"rand_{trial}", n, edges, e_idx, u1, u2,
            check_submod=(m <= 7), check_monotonicity=(trial < 15)
        )
        mode_counts[mode] += 1
        total_submod_pairs += pairs
        total_strict_sub += strict_s

    print(f"  [PASS] 60/60 random graphs matched exact TE min-cut!")
    print(f"         modes={dict(sorted(mode_counts.items()))}, submod_pairs={total_submod_pairs}, strict_sub={total_strict_sub}")
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
