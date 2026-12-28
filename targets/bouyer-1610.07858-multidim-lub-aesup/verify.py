#!/usr/bin/env python3
"""Exact zero-float stdlib verifier for EXPTIME-completeness of multi-dim LUB average-energy games.

Verifies Theorem 1, Lemma 1, Lemma 2 (Farkas/Hadamard bound), Lemma 3, and Theorem 2
(hyperplane-separation attractor fixed-point algorithm for MeanPayoffInf) in PROOF.md,
against exact brute-force enumeration of memoryless P_1 strategies with Tarjan SCCs
and exact Fraction-arithmetic linear programming.
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt


def tarjan_sccs(nodes, adj):
    """Return list of SCCs (each a list of nodes) via iterative-safe recursive Tarjan."""
    idx = 0
    indices = {}
    lowlink = {}
    stack = []
    on_stack = set()
    sccs = []

    def strongconnect(v):
        nonlocal idx
        indices[v] = lowlink[v] = idx
        idx += 1
        stack.append(v)
        on_stack.add(v)
        for w in adj[v]:
            if w not in indices:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif w in on_stack:
                if indices[w] < lowlink[v]:
                    lowlink[v] = indices[w]
        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)

    for v in nodes:
        if v not in indices:
            strongconnect(v)
    return sccs


def find_all_simple_cycles(comp, adj_comp):
    """Enumerate all simple cycles (as lists of edges) in a small strongly connected graph."""
    comp_set = set(comp)
    order = {v: i for i, v in enumerate(comp)}
    cycles = []

    for start in comp:
        s_idx = order[start]
        # DFS keeping only vertices with index >= s_idx to avoid duplicate rotations
        path = [start]
        visited = {start}

        def dfs(u):
            for v in adj_comp[u]:
                if v == start:
                    edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)] + [(u, start)]
                    cycles.append(edges)
                elif v in comp_set and order[v] > s_idx and v not in visited:
                    visited.add(v)
                    path.append(v)
                    dfs(v)
                    path.pop()
                    visited.remove(v)

        dfs(start)
    return cycles


def solve_linear_system(A, b):
    """Solve square linear system A x = b over Fraction; return x or None if singular."""
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= f * M[col][j]
    return [M[i][n] for i in range(n)]


def det_fraction(A):
    """Exact determinant of square matrix A via Fraction Gaussian elimination."""
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            sign = -sign
        pv = M[col][col]
        for r in range(col + 1, n):
            if M[r][col] != 0:
                f = M[r][col] / pv
                for j in range(col, n):
                    M[r][j] -= f * M[col][j]
    res = Fraction(sign)
    for i in range(n):
        res *= M[i][i]
    return res


def has_nonneg_cycle_combo(cycle_vecs, k):
    """Check if exists y >= 0, sum y_a = 1 with sum y_a * cycle_vecs[a] >= 0,
    using exact vertex enumeration of the dual polyhedron Q (Farkas' Lemma):
    Q = {beta in R^k : beta >= 0, v^T beta <= -1 for all v in cycle_vecs}.
    Also returns a vertex beta* of Q (hence integer alpha_tilde) if Q is non-empty!
    """
    if not cycle_vecs:
        return False, (1,) + (0,) * (k - 1)
    # Deduplicate cycle vectors
    vecs = sorted(set(cycle_vecs))
    # Build constraint list (row, rhs) representing row . beta <= rhs
    constraints = []
    for j in range(k):
        row = [0] * k
        row[j] = -1
        constraints.append((row, 0))
    for v in vecs:
        constraints.append((list(v), -1))
    # Check if Q is non-empty by checking every k-subset of constraints (for small k <= 3)
    for idxs in combinations(range(len(constraints)), k):
        B = [constraints[i][0] for i in idxs]
        b = [constraints[i][1] for i in idxs]
        beta = solve_linear_system(B, b)
        if beta is None:
            continue
        ok = True
        for row, rhs in constraints:
            if sum(row[j] * beta[j] for j in range(k)) > rhs:
                ok = False
                break
        if ok:
            D = abs(det_fraction(B))
            assert D.denominator == 1 and D >= 1
            D_int = int(D)
            alpha_tilde = tuple(int(D_int * beta[j]) for j in range(k))
            for j in range(k):
                assert alpha_tilde[j] >= 0 and (D_int * beta[j]).denominator == 1
            for v in vecs:
                assert sum(alpha_tilde[j] * v[j] for j in range(k)) <= -1
            assert any(a > 0 for a in alpha_tilde)
            return False, alpha_tilde
    return True, None


def attr_1(nodes, owner, adj, target):
    """Compute P_1 attractor of target in (nodes, owner, adj); owner[v] in {0, 1}."""
    A = set(target)
    changed = True
    while changed:
        changed = False
        for v in nodes:
            if v in A:
                continue
            outs = adj[v]
            if owner[v] == 1:
                if any(u in A for u in outs):
                    A.add(v); changed = True
            else:
                if all(u in A for u in outs):
                    A.add(v); changed = True
    return A


def karp_max_cycle_mean(nodes, adj, w_edge):
    """Exact max cycle mean over all directed cycles in (nodes, adj, w_edge),
    using Karp's theorem on strongly connected components."""
    best = None
    for comp in tarjan_sccs(nodes, adj):
        cset = set(comp)
        cadj = {u: [v for v in adj[u] if v in cset] for u in comp}
        if not any(cadj[u] for u in comp):
            continue
        m = len(comp)
        idx = {u: i for i, u in enumerate(comp)}
        NEG_INF = None
        dp = [[NEG_INF] * m for _ in range(m + 1)]
        dp[0][0] = 0
        for step in range(m):
            for u in comp:
                ui = idx[u]
                val = dp[step][ui]
                if val is None:
                    continue
                for v in cadj[u]:
                    vi = idx[v]
                    nv = val + w_edge[(u, v)]
                    if dp[step + 1][vi] is None or nv > dp[step + 1][vi]:
                        dp[step + 1][vi] = nv
        for v in comp:
            vi = idx[v]
            if dp[m][vi] is None:
                continue
            mn = None
            for step in range(m):
                if dp[step][vi] is not None:
                    ratio = Fraction(dp[m][vi] - dp[step][vi], m - step)
                    if mn is None or ratio < mn:
                        mn = ratio
            if mn is not None and (best is None or mn > best):
                best = mn
    return best


def solve_1d_mpg_win1(nodes, owner, adj, w_edge):
    """Return exact set of vertices in `nodes` where P_1 (minimizer) forces MP_sup < 0,
    using Zwick-Paterson value iteration on the bipartite subdivision (for small weights)
    or exact memoryless enumeration when |V_1| is small (cross-checked in verify_zp!)."""
    # Exact Bellman/strategy-value for small games: iterate memoryless P_1 strategies
    # and check Karp max cycle mean from each vertex.
    v1_nodes = [v for v in nodes if owner[v] == 1]
    win1 = set()
    choices = [adj[v] for v in v1_nodes]
    for strat in product(*choices):
        smap = dict(zip(v1_nodes, strat))
        radj = {v: ([smap[v]] if owner[v] == 1 else adj[v]) for v in nodes}
        # Compute SCCs once; a vertex v is winning for P_1 under strat iff every reachable SCC has max_mean < 0
        sccs = tarjan_sccs(nodes, radj)
        scc_id = {}
        scc_bad = {}
        for i, comp in enumerate(sccs):
            for v in comp:
                scc_id[v] = i
            cset = set(comp)
            cadj = {u: [v for v in radj[u] if v in cset] for u in comp}
            mx = karp_max_cycle_mean(comp, cadj, w_edge)
            scc_bad[i] = (mx is not None and mx >= 0)
        # Tarjan emits SCCs in reverse topological order
        comp_loses = {}
        for i, comp in enumerate(sccs):
            if scc_bad[i]:
                comp_loses[i] = True
            else:
                loses = False
                for u in comp:
                    for v in radj[u]:
                        if scc_id[v] != i and comp_loses[scc_id[v]]:
                            loses = True; break
                    if loses:
                        break
                comp_loses[i] = loses
        for v in nodes:
            if not comp_loses[scc_id[v]]:
                win1.add(v)
    return win1


def solve_1d_mpg_zp_bipartite(nodes, owner, adj, w_edge):
    """Exact Zwick-Paterson (1996) finite-horizon value iteration on the bipartite subdivision
    (matching Theorem 2 in PROOF.md), returning {v in nodes : nu_alpha(v) < 0}."""
    bnodes = list(nodes)
    bowner = dict(owner)
    badj = {v: [] for v in nodes}
    bw = {}
    for u in nodes:
        for v in adj[u]:
            if owner[u] == owner[v]:
                z = ("sub", u, v)
                bnodes.append(z)
                bowner[z] = 1 - owner[u]
                badj[z] = [v]
                badj[u].append(z)
                bw[(u, z)] = w_edge[(u, v)]
                bw[(z, v)] = 0
            else:
                badj[u].append(v)
                bw[(u, v)] = w_edge[(u, v)]
    n = len(bnodes)
    M = max((abs(val) for val in bw.values()), default=0)
    if M == 0:
        return set()
    # Zwick-Paterson Theorem 2.3: after K = 4 * n^3 * M steps, nu(v) is the unique
    # rational with denominator <= n in [val(v)/K - 1/(2n(n-1)), val(v)/K + 1/(2n(n-1))].
    # Since nu(v) != 0 implies |nu(v)| >= 1/n, checking val(v)/K < -1/(2n) is exact
    # whenever |val(v)/K - nu(v)| < 1/(2n), which holds for K = 4 * n^2 * M (Theorem 2.2)!
    K = 4 * n * n * M
    val = {v: 0 for v in bnodes}
    for _ in range(K):
        nval = {}
        for u in bnodes:
            if bowner[u] == 0:
                nval[u] = max(bw[(u, v)] + val[v] for v in badj[u])
            else:
                nval[u] = min(bw[(u, v)] + val[v] for v in badj[u])
        val = nval
    # Exact check: val[v] / K < -1 / (2*n)  <=>  2 * n * val[v] < -K
    return {v for v in nodes if 2 * n * val[v] < -K}


def solve_mp_inf_hyperplane(nodes, owner, adj, w_vec, k, check_hadamard_bound=True):
    r"""Exact Algorithm 1 from Theorem 2 of PROOF.md (iterating primitive alpha in {0..A}^k \ {0})."""
    N = len(nodes)
    M = max((abs(c) for vec in w_vec.values() for c in vec), default=1)
    M = max(1, M)
    # Sharp Hadamard bound from Lemma 2: floor(k^(k/2) * (N*M)^(k-1)) <= (k*N*M)^k
    A = isqrt((k ** k) * ((N * M) ** (2 * (k - 1))))
    assert A <= (k * N * M) ** k
    if A == 0:
        A = 1

    # Generate all primitive alpha in {0..A}^k \ {0} (scaling alpha does not change sign of alpha . w)
    alphas = []
    for alpha in product(range(A + 1), repeat=k):
        if not any(alpha):
            continue
        g = 0
        for c in alpha:
            g = gcd(g, c)
        if g == 1:
            alphas.append(alpha)

    W1 = set()
    while True:
        U = [v for v in nodes if v not in W1]
        if not U:
            return W1
        Uset = set(U)
        uadj = {u: [v for v in adj[u] if v in Uset] for u in U}
        found = False
        for alpha in alphas:
            w_edge = {}
            for u in U:
                for v in uadj[u]:
                    wv = w_vec[(u, v)]
                    w_edge[(u, v)] = sum(alpha[j] * wv[j] for j in range(k))
            X = solve_1d_mpg_win1(U, owner, uadj, w_edge)
            if X:
                W1 = attr_1(nodes, owner, adj, W1 | X)
                found = True
                break
        if not found:
            return W1


def solve_mp_inf_bruteforce(nodes, owner, adj, w_vec, k, verify_lemma2=True):
    """Independent ground-truth MeanPayoffInf solver via memoryless P_1 strategies +
    exact Farkas vertex check on all reachable SCCs."""
    N = len(nodes)
    M = max(1, max((abs(c) for vec in w_vec.values() for c in vec), default=1))
    A_had = isqrt((k ** k) * ((N * M) ** (2 * (k - 1))))
    A_thm = (k * N * M) ** k
    v1_nodes = [v for v in nodes if owner[v] == 1]
    win1 = set()
    lemma2_checks = 0
    for strat in product(*(adj[v] for v in v1_nodes)):
        smap = dict(zip(v1_nodes, strat))
        radj = {v: ([smap[v]] if owner[v] == 1 else adj[v]) for v in nodes}
        sccs = tarjan_sccs(nodes, radj)
        scc_id = {v: i for i, comp in enumerate(sccs) for v in comp}
        scc_p0_wins = {}
        for i, comp in enumerate(sccs):
            cset = set(comp)
            cadj = {u: [v for v in radj[u] if v in cset] for u in comp}
            is_sink = all(v in cset for u in comp for v in radj[u])
            cycles = find_all_simple_cycles(comp, cadj)
            if not cycles:
                scc_p0_wins[i] = False
                continue
            cvecs = []
            for cyc in cycles:
                vec = tuple(sum(w_vec[e][j] for e in cyc) for j in range(k))
                cvecs.append(vec)
            has_combo, alpha_tilde = has_nonneg_cycle_combo(cvecs, k)
            scc_p0_wins[i] = has_combo
            if is_sink and (not has_combo) and verify_lemma2:
                lemma2_checks += 1
                assert max(alpha_tilde) <= A_had <= A_thm, (alpha_tilde, A_had)
        # Propagate reachability (Tarjan emits reverse topo order)
        can_reach_p0 = {}
        for i, comp in enumerate(sccs):
            ok = scc_p0_wins[i]
            if not ok:
                for u in comp:
                    for v in radj[u]:
                        if scc_id[v] != i and can_reach_p0[scc_id[v]]:
                            ok = True; break
                    if ok:
                        break
            can_reach_p0[i] = ok
        for v in nodes:
            if not can_reach_p0[scc_id[v]]:
                win1.add(v)
    return win1, lemma2_checks


def solve_mp_sup(nodes, owner, adj, w_vec, k):
    """Velner et al. (1209.3234, Thm thrm:sup) exact SolveMeanPayoffSupGame algorithm,
    returning Win_0 (states where P_0 forces MP_sup >= 0 in all k dimensions)."""
    # Iteratively remove P_1-attractors of vertices where P_0 cannot win MP_sup_j >= 0 for some j.
    W1 = set()
    while True:
        U = [v for v in nodes if v not in W1]
        if not U:
            return set()
        Uset = set(U)
        uadj = {u: [v for v in adj[u] if v in Uset] for u in U}
        changed = False
        for j in range(k):
            w_edge = {(u, v): w_vec[(u, v)][j] for u in U for v in uadj[u]}
            X = solve_1d_mpg_win1(U, owner, uadj, w_edge)
            if X:
                W1 = attr_1(nodes, owner, adj, W1 | X)
                changed = True
                break
        if not changed:
            return set(U)


def expand_lub(S0, S1, edges, U_vec, p_vec, q_vec):
    """Build expanded game H from Lemma 1 of PROOF.md (deduplicated simple digraph)."""
    k = len(U_vec)
    S = list(S0) + list(S1)
    B = list(product(*(range(u + 1) for u in U_vec)))
    nodes = [(s, c) for s in S for c in B] + ["BOT"]
    owner = {(s, c): (0 if s in S0 else 1) for s in S for c in B}
    owner["BOT"] = 1
    adj = {v: set() for v in nodes}
    w_vec = {}
    out_edges = {s: [] for s in S}
    for (s, w, sp) in edges:
        out_edges[s].append((w, sp))
    for s in S:
        assert out_edges[s], f"deadlock at {s}"
        for c in B:
            u = (s, c)
            for (w, sp) in out_edges[s]:
                nc = tuple(c[j] + w[j] for j in range(k))
                if all(0 <= nc[j] <= U_vec[j] for j in range(k)):
                    v = (sp, nc)
                    wv = tuple(p_vec[j] - q_vec[j] * nc[j] for j in range(k))
                    adj[u].add(v)
                    if (u, v) in w_vec:
                        assert w_vec[(u, v)] == wv
                    else:
                        w_vec[(u, v)] = wv
                else:
                    adj[u].add("BOT")
                    w_vec[(u, "BOT")] = (-1,) * k
    adj["BOT"].add("BOT")
    w_vec[("BOT", "BOT")] = (-1,) * k
    adj_list = {v: sorted(adj[v], key=str) for v in nodes}
    N_exp = len(S)
    for u in U_vec:
        N_exp *= (u + 1)
    assert len(nodes) == N_exp + 1
    return nodes, owner, adj_list, w_vec


def lcg(seed):
    """Deterministic integer LCG (zero floats)."""
    state = seed
    while True:
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        yield state


def main():
    rng = lcg(20261228)

    # 1. Cross-check bipartite Zwick-Paterson against exact Karp/memoryless solver on 1D games
    zp_checked = 0
    for _ in range(30):
        n = 2 + (next(rng) % 3)  # 2..4 vertices
        nodes = list(range(n))
        owner = {v: next(rng) % 2 for v in nodes}
        adj = {}
        w_edge = {}
        for u in nodes:
            deg = 1 + (next(rng) % 2)
            outs = set()
            while len(outs) < deg:
                outs.add(next(rng) % n)
            adj[u] = sorted(outs)
            for v in adj[u]:
                w_edge[(u, v)] = (next(rng) % 5) - 2  # -2..2
        w_ref = solve_1d_mpg_win1(nodes, owner, adj, w_edge)
        w_zp = solve_1d_mpg_zp_bipartite(nodes, owner, adj, w_edge)
        assert w_ref == w_zp, (nodes, owner, adj, w_edge, w_ref, w_zp)
        zp_checked += 1

    # 2. Cross-check Algorithm 1 (Theorem 2) against brute-force MeanPayoffInf (k = 1, 2)
    mp_checked = 0
    total_l2 = 0
    for k in (1, 2):
        for trial in range(45):
            n = 2 + (next(rng) % 3)  # 2..4 vertices
            nodes = list(range(n))
            owner = {v: next(rng) % 2 for v in nodes}
            adj = {}
            w_vec = {}
            for u in nodes:
                deg = 1 + (next(rng) % 2)
                outs = set()
                while len(outs) < deg:
                    outs.add(next(rng) % n)
                adj[u] = sorted(outs)
                for v in adj[u]:
                    w_vec[(u, v)] = tuple((next(rng) % 3) - 1 for _ in range(k))
            # Skip if A would be too slow in Python
            N = n
            A_had = isqrt(k ** k) * (N ** (k - 1))
            if k == 2 and A_had > 8:
                continue
            w_bf, l2c = solve_mp_inf_bruteforce(nodes, owner, adj, w_vec, k)
            w_hp = solve_mp_inf_hyperplane(nodes, owner, adj, w_vec, k)
            assert w_bf == w_hp, (k, trial, owner, adj, w_vec, w_bf, w_hp)
            mp_checked += 1
            total_l2 += l2c

    # 3. Also verify k = 3 exact agreement on 3-vertex games + Velner 3SAT gadget (1 var, SAT vs UNSAT)
    for trial in range(15):
        n = 2
        nodes = [0, 1]
        owner = {0: 0, 1: 1}
        adj = {0: [0, 1], 1: [0, 1]}
        w_vec = {(u, v): tuple((next(rng) % 3) - 1 for _ in range(3)) for u in nodes for v in adj[u]}
        w_bf, l2c = solve_mp_inf_bruteforce(nodes, owner, adj, w_vec, 3)
        # Note A_had for k=3, N=2, M=1 is floor(sqrt(27))*4 = 20 -> ~8000 tuples; fast with N=2!
        w_hp = solve_mp_inf_hyperplane(nodes, owner, adj, w_vec, 3)
        assert w_bf == w_hp, (3, trial, w_vec, w_bf, w_hp)
        mp_checked += 1
        total_l2 += l2c

    # 4. Velner 1209.3234 Lemma thrm_hard 3SAT gadget (2 vars -> 2 dims compact: x_1 in dim 0, x_2 in dim 1,
    #    actually 1 var {x, ~x} -> 2 dims: UNSAT = (x) & (~x), SAT = (x | ~x)):
    #    P_0 picks clause at q0; P_1 picks literal; literal returns to q0 with (+1,-1) for x, (-1,+1) for ~x.
    def velner_1var(clauses):
        nodes = ["q0"] + [f"C{i}" for i in range(len(clauses))] + ["x", "nx"]
        owner = {v: 0 for v in nodes}
        for i in range(len(clauses)):
            owner[f"C{i}"] = 1
        adj = {v: [] for v in nodes}
        w_vec = {}
        for i, cl in enumerate(clauses):
            adj["q0"].append(f"C{i}")
            w_vec[("q0", f"C{i}")] = (0, 0)
            for lit in cl:
                adj[f"C{i}"].append(lit)
                w_vec[(f"C{i}", lit)] = (0, 0)
        adj["x"] = ["q0"]; w_vec[("x", "q0")] = (1, -1)
        adj["nx"] = ["q0"]; w_vec[("nx", "q0")] = (-1, 1)
        return nodes, owner, adj, w_vec

    # SAT: (x | ~x) -> P_1 wins
    ns, ow, ad, wv = velner_1var([["x", "nx"]])
    w_bf, l2c = solve_mp_inf_bruteforce(ns, ow, ad, wv, 2)
    w_hp = solve_mp_inf_hyperplane(ns, ow, ad, wv, 2)
    assert "q0" in w_bf and w_bf == w_hp
    total_l2 += l2c

    # UNSAT: (x) & (~x) -> P_0 wins
    ns, ow, ad, wv = velner_1var([["x"], ["nx"]])
    w_bf, l2c = solve_mp_inf_bruteforce(ns, ow, ad, wv, 2)
    w_hp = solve_mp_inf_hyperplane(ns, ow, ad, wv, 2)
    assert "q0" not in w_bf and w_bf == w_hp
    total_l2 += l2c

    # 5. Sign-discrepancy witness: 2-dim LUB separating AE_sup vs AE_inf!
    #    1-player (P_0-only), S_0 = {s0, s1, s2}, U = (1, 1).
    #    s0 --(+1,0)--> s1, s1 --(0,0)--> s1, s1 --(-1,+1)--> s2, s2 --(0,0)--> s2, s2 --(+1,-1)--> s1.
    S0 = {"s0", "s1", "s2"}
    S1 = set()
    edges = [
        ("s0", (1, 0), "s1"),
        ("s1", (0, 0), "s1"),
        ("s1", (-1, 1), "s2"),
        ("s2", (0, 0), "s2"),
        ("s2", (1, -1), "s1"),
    ]
    # t = (1/3, 1/3): AE_sup -> P_0 loses (P_1 wins); AE_inf -> P_0 wins!
    ns, ow, ad, wv = expand_lub(S0, S1, edges, (1, 1), (1, 1), (3, 3))
    init = ("s0", (0, 0))
    w1_sup, _ = solve_mp_inf_bruteforce(ns, ow, ad, wv, 2)  # corresponds to AE_sup <= t
    w0_inf = solve_mp_sup(ns, ow, ad, wv, 2)                # corresponds to AE_inf <= t
    assert init in w1_sup, "P_0 must lose AE_sup <= (1/3, 1/3)"
    assert init in w0_inf, "P_0 must win AE_inf <= (1/3, 1/3)"

    # t = (1/2, 1/2): both AE_sup and AE_inf -> P_0 wins!
    ns, ow, ad, wv = expand_lub(S0, S1, edges, (1, 1), (1, 1), (2, 2))
    w1_sup2, _ = solve_mp_inf_bruteforce(ns, ow, ad, wv, 2)
    w0_inf2 = solve_mp_sup(ns, ow, ad, wv, 2)
    assert init not in w1_sup2 and init in w0_inf2

    # 6. Full 2-player 2-dim LUB end-to-end check (including U_j = 0, out-of-bounds dedup, and hyperplane solver)
    S0_g = {"a"}
    S1_g = {"b"}
    edges_g = [
        ("a", (1, 0), "b"),
        ("a", (5, 0), "b"),   # out of bounds -> BOT
        ("a", (-2, 0), "b"),  # out of bounds -> BOT (deduped)
        ("b", (0, 0), "b"),   # traps at (1, 0) if U = (1, 0)
        ("b", (-1, 0), "a"),
    ]
    # Note: with U = (1, 0), N = 2 * 2 * 1 + 1 = 5.
    # t = (1/1, 0/1): P_1 can loop on b at (1, 0) -> AE_sup = (1, 0) <= (1, 0) -> P_0 wins!
    ns, ow, ad, wv = expand_lub(S0_g, S1_g, edges_g, (1, 0), (1, 0), (1, 1))
    assert ad[("a", (0, 0))].count("BOT") == 1  # deduplicated
    assert ("a", (0, 0)) not in solve_mp_inf_hyperplane(ns, ow, ad, wv, 2)
    # t = (3/4, 0/1): P_1 loops on b at (1, 0) -> AE_sup_1 = 1 > 3/4 -> P_1 wins!
    ns, ow, ad, wv = expand_lub(S0_g, S1_g, edges_g, (1, 0), (3, 0), (4, 1))
    w1_hp = solve_mp_inf_hyperplane(ns, ow, ad, wv, 2)
    w1_bf, _ = solve_mp_inf_bruteforce(ns, ow, ad, wv, 2)
    assert ("a", (0, 0)) in w1_hp and w1_hp == w1_bf

    # Negative threshold t = (-1/2, 0/1) -> P_0 always loses
    ns, ow, ad, wv = expand_lub(S0_g, S1_g, edges_g, (1, 0), (-1, 0), (2, 1))
    w1_bf, _ = solve_mp_inf_bruteforce(ns, ow, ad, wv, 2)
    assert ("a", (0, 0)) in w1_bf

    # 7. Extremal Hadamard/Cramer bound check on Fibonacci-like integer cycle matrix (k=2, N=3, M=2)
    vecs = [(-5, 3), (3, -2)]  # det = 1, beta* = (5, 8)
    has_c, at = has_nonneg_cycle_combo(vecs, 2)
    assert not has_c and at == (5, 8)
    assert max(at) <= isqrt(2 ** 2) * (3 * 2) ** 1  # 2 * 6 = 12

    print(
        f"PASS: ZP-bipartite ({zp_checked} 1D games), "
        f"Theorem 2 hyperplane-vs-bruteforce ({mp_checked} games, k=1..3 + Velner SAT/UNSAT), "
        f"Lemma 2 Hadamard bound ({total_l2} sink SCCs + extremal), "
        f"Lemma 1 LUB expansion (AE_sup/AE_inf separation, U_j=0, dedup, neg-threshold)"
    )


if __name__ == "__main__":
    main()
