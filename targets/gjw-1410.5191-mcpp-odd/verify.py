"""Pure Python stdlib, zero-float exact verifier for targets/gjw-1410.5191-mcpp-odd/PROOF.md.

Verifies:
1. Exact structural invariants (Lemma 3) on BOTH weighted G_{phi,k} and literal subdivided
   simple unweighted G~_{phi,k} across adversarial and random 3-SAT instances (k in {2, 4, 6}):
   - strict simplicity (no self-loops, at most one edge or arc between any unordered pair {u,v})
   - all weights == 1
   - strong connectivity (exact forward & reverse BFS)
   - exact set of odd-degree vertices |S| == k and max total degree == 8
   - exact closed-form vertex, edge, and arc counts from Lemma 3(4)
2. Explicit completeness (Lemma 4) on the LITERAL SUBDIVIDED SIMPLE UNWEIGHTED graph G~_{phi,k}:
   - constructs exact integer multiplicities (f~, g~, z~) for every satisfying assignment
   - runs Hierholzer's algorithm to build a SINGLE closed walk W of exact length W_{phi,k}
   - checks every step of W is valid in G~_{phi,k} and covers every edge and arc at least once
3. Zero-assumption exact integer soundness (Lemma 5):
   - directly solves the raw circulation system (nabla.(y, z) = 0, extra_cost <= B_k)
     on G_{phi,k} using pure-integer exact backtracking (with NO assumptions about S-joins
     or path structure), checking exact agreement with brute-force 3-SAT across all
     adversarial and random SAT/UNSAT instances (for k = 2, 4, 6)!
   - also directly verifies Lemma 2 (subdivision equivalence) on a small unweighted graph.
"""
from collections import deque
import itertools
import random


def build_weighted(n_vars, clauses, target_k=2):
    """Build weighted mixed multigraph G_{phi,k} verbatim as in PROOF.md Section 2.1."""
    assert n_vars >= 1 and len(clauses) >= 1
    assert target_k >= 2 and target_k % 2 == 0
    p = (target_k - 2) // 2

    pos_occ = {i: [] for i in range(1, n_vars + 1)}
    neg_occ = {i: [] for i in range(1, n_vars + 1)}
    for cj, cl in enumerate(clauses):
        assert len(cl) == 3
        for r, lit in enumerate(cl):
            assert 1 <= abs(lit) <= n_vars
            if lit > 0:
                pos_occ[lit].append((cj, r))
            else:
                neg_occ[-lit].append((cj, r))

    vid = 0
    def new_v():
        nonlocal vid
        v = vid
        vid += 1
        return v

    v_chain = [new_v() for _ in range(n_vars + 1)]
    s, t = v_chain[0], v_chain[n_vars]

    light_arcs = []   # (u, v)
    light_edges = []  # (u, v)
    heavy_arcs = []   # (u, v)
    heavy_edges = []  # (u, v)

    slot_map = {}
    Q = 0
    for i in range(1, n_vars + 1):
        p_list = pos_occ[i]
        n_list = neg_occ[i]
        q_i = max(len(p_list), len(n_list), 1)
        Q += q_i
        for occ_list in (p_list, n_list):
            prev = v_chain[i - 1]
            for slot_idx in range(q_i):
                nxt = v_chain[i] if slot_idx == q_i - 1 else new_v()
                if slot_idx < len(occ_list):
                    a = new_v()
                    b = new_v()
                    light_arcs.append((prev, a))
                    light_arcs.append((b, a))
                    light_arcs.append((b, nxt))
                    heavy_arcs.append((a, b))
                    heavy_arcs.append((a, b))
                    slot_map[occ_list[slot_idx]] = (a, b)
                else:
                    u1 = new_v()
                    u2 = new_v()
                    light_arcs.append((prev, u1))
                    light_arcs.append((u1, u2))
                    light_arcs.append((u2, nxt))
                prev = nxt

    for _ in range(3):
        heavy_arcs.append((t, s))

    for cj in range(len(clauses)):
        c_j = new_v()
        cp_j = new_v()
        heavy_arcs.append((cp_j, c_j))
        heavy_arcs.append((cp_j, c_j))
        for r in range(3):
            a_r, b_r = slot_map[(cj, r)]
            # DA(a_r, b_r), DA(c_j, b_r), DA(a_r, cp_j)
            heavy_arcs.append((a_r, b_r))
            heavy_edges.append((a_r, b_r))
            heavy_arcs.append((c_j, b_r))
            heavy_edges.append((c_j, b_r))
            heavy_arcs.append((a_r, cp_j))
            heavy_edges.append((a_r, cp_j))

    # Chained leaf-padding for k > 2 (maintains max degree <= 8)
    pad_u1 = []
    pad_u2 = []
    prev_pad = s
    for _ in range(p):
        u1 = new_v()
        u2 = new_v()
        heavy_arcs.append((prev_pad, u1))
        heavy_arcs.append((u1, prev_pad))
        light_edges.append((u1, u2))
        pad_u1.append(u1)
        pad_u2.append(u2)
        prev_pad = u1

    B0 = 3 * Q
    Bk = B0 + p
    Mk = Bk + 1

    U_edges = [(u, v, 1) for u, v in light_edges] + [(u, v, Mk) for u, v in heavy_edges]
    D_arcs = [(u, v, 1) for u, v in light_arcs] + [(u, v, Mk) for u, v in heavy_arcs]

    meta = {
        "n_vars": n_vars,
        "m_clauses": len(clauses),
        "target_k": target_k,
        "p": p,
        "Q": Q,
        "B0": B0,
        "Bk": Bk,
        "Mk": Mk,
        "s": s,
        "t": t,
        "pos_occ": pos_occ,
        "neg_occ": neg_occ,
        "n_light_edges": len(light_edges),
        "n_light_arcs": len(light_arcs),
        "n_heavy_edges": len(heavy_edges),
        "n_heavy_arcs": len(heavy_arcs),
        "expected_odd": {s, t} | set(pad_u1) | set(pad_u2),
    }
    return vid, U_edges, D_arcs, meta


def subdivide_unweighted(n_verts, U_edges, D_arcs):
    """Subdivide every weight-w edge/arc (w >= 2) into a path of length w of weight-1 edges/arcs."""
    vid = n_verts
    sub_U = []
    sub_D = []
    # Keep index mapping from original U_edges / D_arcs to lists of subdivided indices
    U_paths = []
    D_paths = []
    for u, v, w in U_edges:
        if w == 1:
            idx = len(sub_U)
            sub_U.append((u, v))
            U_paths.append([idx])
        else:
            p_idxs = []
            prev = u
            for _ in range(w - 1):
                nxt = vid
                vid += 1
                p_idxs.append(len(sub_U))
                sub_U.append((prev, nxt))
                prev = nxt
            p_idxs.append(len(sub_U))
            sub_U.append((prev, v))
            U_paths.append(p_idxs)
    for u, v, w in D_arcs:
        if w == 1:
            idx = len(sub_D)
            sub_D.append((u, v))
            D_paths.append([idx])
        else:
            p_idxs = []
            prev = u
            for _ in range(w - 1):
                nxt = vid
                vid += 1
                p_idxs.append(len(sub_D))
                sub_D.append((prev, nxt))
                prev = nxt
            p_idxs.append(len(sub_D))
            sub_D.append((prev, v))
            D_paths.append(p_idxs)
    return vid, sub_U, sub_D, U_paths, D_paths


def check_strongly_connected(n_verts, edges, arcs):
    fwd = [[] for _ in range(n_verts)]
    rev = [[] for _ in range(n_verts)]
    for u, v in edges:
        fwd[u].append(v); fwd[v].append(u)
        rev[u].append(v); rev[v].append(u)
    for u, v in arcs:
        fwd[u].append(v)
        rev[v].append(u)
    for adj in (fwd, rev):
        seen = [False] * n_verts
        seen[0] = True
        q = deque([0])
        cnt = 1
        while q:
            x = q.popleft()
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    cnt += 1
                    q.append(y)
        if cnt != n_verts:
            return False
    return True


def verify_lemma3_invariants(n_verts, U_edges, D_arcs, meta):
    """Verify every closed-form formula & graph invariant of Lemma 3 on G_{phi,k} and G~_{phi,k}."""
    n = meta["n_vars"]
    m = meta["m_clauses"]
    k = meta["target_k"]
    p = meta["p"]
    Q = meta["Q"]
    Bk = meta["Bk"]
    Mk = meta["Mk"]

    # Weighted counts
    assert n_verts == 6 * Q - n + 2 * m + 2 * p + 1
    assert meta["n_light_arcs"] == 6 * Q
    assert meta["n_light_edges"] == p
    assert meta["n_heavy_arcs"] == 17 * m + 2 * p + 3
    assert meta["n_heavy_edges"] == 9 * m

    # Subdivided unweighted graph G~_{phi,k}
    nu, sub_U, sub_D, U_paths, D_paths = subdivide_unweighted(n_verts, U_edges, D_arcs)
    assert nu == n_verts + (26 * m + 2 * p + 3) * Bk
    assert len(sub_D) == 6 * Q + (17 * m + 2 * p + 3) * Mk
    assert len(sub_U) == p + 9 * m * Mk

    # Strict simplicity: no self-loops, at most 1 edge/arc per unordered pair {u, v}
    seen_pairs = set()
    deg = [0] * nu
    for u, v in sub_U:
        assert u != v
        pair = (u, v) if u < v else (v, u)
        assert pair not in seen_pairs, f"Parallel edge/arc on {pair}"
        seen_pairs.add(pair)
        deg[u] += 1; deg[v] += 1
    for u, v in sub_D:
        assert u != v
        pair = (u, v) if u < v else (v, u)
        assert pair not in seen_pairs, f"Parallel edge/arc on {pair}"
        seen_pairs.add(pair)
        deg[u] += 1; deg[v] += 1

    # Strong connectivity
    assert check_strongly_connected(nu, sub_U, sub_D), "G~ not strongly connected!"

    # Odd vertices and max degree
    odd_set = {v for v in range(nu) if deg[v] % 2 == 1}
    assert odd_set == meta["expected_odd"], f"Odd mismatch: {odd_set} vs {meta['expected_odd']}"
    assert len(odd_set) == k
    assert max(deg) == 8, f"Expected max degree 8, got {max(deg)}"

    return nu, sub_U, sub_D, U_paths, D_paths


def build_and_verify_eulerian_walk(clauses, assignment, n_verts, U_edges, D_arcs, meta, nu, sub_U, sub_D, U_paths, D_paths):
    """Lemma 4: Construct explicit circulation on G~_{phi,k} and extract a SINGLE closed walk via Hierholzer."""
    n = meta["n_vars"]
    p = meta["p"]
    pos_occ = meta["pos_occ"]
    neg_occ = meta["neg_occ"]
    Bk = meta["Bk"]

    # Pick one satisfied literal per clause
    picked = []
    for cl in clauses:
        chosen = None
        for r, lit in enumerate(cl):
            val = assignment[abs(lit) - 1] if lit > 0 else (not assignment[abs(lit) - 1])
            if val:
                chosen = r
                break
        assert chosen is not None
        picked.append(chosen)

    # Build weighted multiplicities (f_w, g_w, z_w)
    z_w = []
    for i in range(1, n + 1):
        p_list, n_list = pos_occ[i], neg_occ[i]
        q_i = max(len(p_list), len(n_list), 1)
        for is_pos in (True, False):
            flow_val = 2 if (assignment[i - 1] == is_pos) else 1
            z_w.extend([flow_val] * (3 * q_i))
    assert len(z_w) == meta["n_light_arcs"]
    z_w.extend([1] * meta["n_heavy_arcs"])
    assert len(z_w) == len(D_arcs)

    f_w = []
    g_w = []
    # Light leaf edges: f=1, g=1 (y=0, extra cost 1)
    for _ in range(p):
        f_w.append(1); g_w.append(1)
    # Heavy edges in DoubleArcs: per clause, per r in 0..2: DA(a,b), DA(c,b), DA(a,c')
    for cj, cl in enumerate(clauses):
        for r, lit in enumerate(cl):
            is_true = assignment[abs(lit) - 1] if lit > 0 else (not assignment[abs(lit) - 1])
            if r == picked[cj]:
                # y = (-1, +1, +1) -> (f,g) = ((0,1), (1,0), (1,0))
                f_w.extend([0, 1, 1]); g_w.extend([1, 0, 0])
            elif is_true:
                # y = (+1, -1, -1) -> (f,g) = ((1,0), (0,1), (0,1))
                f_w.extend([1, 0, 0]); g_w.extend([0, 1, 1])
            else:
                # y = (-1, -1, -1)
                f_w.extend([0, 0, 0]); g_w.extend([1, 1, 1])
    assert len(f_w) == len(U_edges) and len(g_w) == len(U_edges)

    # Expand to subdivided unweighted graph G~_{phi,k}
    f_sub = [0] * len(sub_U)
    g_sub = [0] * len(sub_U)
    z_sub = [0] * len(sub_D)
    for idx, path_idxs in enumerate(U_paths):
        for pid in path_idxs:
            f_sub[pid] = f_w[idx]
            g_sub[pid] = g_w[idx]
    for idx, path_idxs in enumerate(D_paths):
        for pid in path_idxs:
            z_sub[pid] = z_w[idx]

    # Check lower bounds and exact balance on G~_{phi,k}
    assert all(f_sub[i] + g_sub[i] >= 1 for i in range(len(sub_U)))
    assert all(z_sub[i] >= 1 for i in range(len(sub_D)))
    bal = [0] * nu
    for i, (u, v) in enumerate(sub_U):
        bal[u] += f_sub[i] - g_sub[i]
        bal[v] -= f_sub[i] - g_sub[i]
    for i, (u, v) in enumerate(sub_D):
        bal[u] += z_sub[i]
        bal[v] -= z_sub[i]
    assert all(b == 0 for b in bal)

    total_walk_len = sum(f_sub[i] + g_sub[i] for i in range(len(sub_U))) + sum(z_sub)
    expected_W = len(sub_U) + len(sub_D) + Bk
    assert total_walk_len == expected_W

    # Build directed multigraph and run iterative Hierholzer's algorithm to get ONE closed walk
    adj = [[] for _ in range(nu)]
    # Tag each multigraph arc with ('U', edge_idx) or ('D', arc_idx)
    for i, (u, v) in enumerate(sub_U):
        for _ in range(f_sub[i]):
            adj[u].append((v, "U", i))
        for _ in range(g_sub[i]):
            adj[v].append((u, "U", i))
    for i, (u, v) in enumerate(sub_D):
        for _ in range(z_sub[i]):
            adj[u].append((v, "D", i))

    ptr = [0] * nu
    stack = [(meta["s"], None)]
    walk_steps = []
    while stack:
        v, tag = stack[-1]
        if ptr[v] < len(adj[v]):
            nxt, kind, eid = adj[v][ptr[v]]
            ptr[v] += 1
            stack.append((nxt, (v, nxt, kind, eid)))
        else:
            stack.pop()
            if tag is not None:
                walk_steps.append(tag)
    walk_steps.reverse()

    # Verify walk validity, closedness, length, and coverage of EVERY edge & arc in G~_{phi,k}
    assert len(walk_steps) == expected_W
    assert walk_steps[0][0] == meta["s"] and walk_steps[-1][1] == meta["s"]
    cov_U = [0] * len(sub_U)
    cov_D = [0] * len(sub_D)
    for idx, (u, v, kind, eid) in enumerate(walk_steps):
        if idx > 0:
            assert walk_steps[idx - 1][1] == u
        if kind == "U":
            eu, ev = sub_U[eid]
            assert (u == eu and v == ev) or (u == ev and v == eu)
            cov_U[eid] += 1
        else:
            du, dv = sub_D[eid]
            assert u == du and v == dv
            cov_D[eid] += 1
    assert all(c >= 1 for c in cov_U)
    assert all(c >= 1 for c in cov_D)


def zero_assumption_exact_mcpp_decision(n_verts, U_edges, D_arcs, budget):
    """Zero-assumption pure-integer exact solver deciding whether weighted G = (V, U_edges, D_arcs)
    admits ANY integer circulation (y_e in Z, z_a in Z_{>=1}) with extra cost <= budget!

    Makes ZERO assumptions about gadget semantics, S-joins, or path structure:
    - Enforces ONLY w(e)*phi(y_e) <= budget, w(a)*(z_a - 1) <= budget, sum(extra) <= budget,
      and exact vertex flow conservation nabla.(y, z) = 0 at every vertex!
    Uses exact integer domain propagation + backtracking on the raw constraint graph.
    """
    mU = len(U_edges)
    mD = len(D_arcs)
    n_tot = mU + mD

    def edge_cost(idx, val):
        if idx < mU:
            w = U_edges[idx][2]
            return w * (1 if val == 0 else abs(val) - 1)
        else:
            w = D_arcs[idx - mU][2]
            return w * (val - 1)

    # Incident list per vertex: (var_idx, sign) where sign=+1 if outflow, -1 if inflow
    inc = [[] for _ in range(n_verts)]
    for i, (u, v, _) in enumerate(U_edges):
        inc[u].append((i, +1))
        inc[v].append((i, -1))
    for j, (u, v, _) in enumerate(D_arcs):
        inc[u].append((mU + j, +1))
        inc[v].append((mU + j, -1))

    # Exact degree-2 flow-conservation equivalence classes (pure consequence of nabla.(y,z)=0):
    # At any vertex v with deg(v) == 2 and incident terms (i1, s1), (i2, s2),
    # s1 * x_{i1} + s2 * x_{i2} == 0 forces x_{i2} == -(s1 * s2) * x_{i1}, so |x_{i1}| == |x_{i2}|!
    # Therefore every value val on x_i incurs AT LEAST the sum of costs across its degree-2 chain!
    deg2_adj = [[] for _ in range(n_tot)]
    for v in range(n_verts):
        if len(inc[v]) == 2:
            (i1, s1), (i2, s2) = inc[v]
            rel = -(s1 * s2)  # x_{i2} = rel * x_{i1}
            deg2_adj[i1].append((i2, rel))
            deg2_adj[i2].append((i1, rel))
    chain_comp = [-1] * n_tot
    chain_rel = [1] * n_tot
    chains = []
    for i in range(n_tot):
        if chain_comp[i] != -1:
            continue
        cid = len(chains)
        comp = []
        q = deque([(i, 1)])
        chain_comp[i] = cid
        chain_rel[i] = 1
        while q:
            cur, r_cur = q.popleft()
            comp.append((cur, r_cur))
            for nxt, rel in deg2_adj[cur]:
                if chain_comp[nxt] == -1:
                    chain_comp[nxt] = cid
                    chain_rel[nxt] = r_cur * rel
                    q.append((nxt, r_cur * rel))
        chains.append(comp)

    # Initial exact domains purely from chain_cost(val) <= budget (exact consequence of nabla.(y,z)=0!)
    domains = []
    for i in range(n_tot):
        w = U_edges[i][2] if i < mU else D_arcs[i - mU][2]
        comp = chains[chain_comp[i]]
        my_rel = chain_rel[i]
        dom = []
        if i < mU:
            max_abs = (budget // w) + 1
            cand_vals = range(-max_abs, max_abs + 1)
        else:
            max_z = (budget // w) + 1
            cand_vals = range(1, max_z + 1)
        for val in cand_vals:
            # Check exact induced value on every variable in this degree-2 chain
            tot_c = 0
            ok = True
            for j_var, j_rel in comp:
                j_val = val * my_rel * j_rel
                if j_var >= mU and j_val < 1:
                    ok = False
                    break
                tot_c += edge_cost(j_var, j_val)
                if tot_c > budget:
                    ok = False
                    break
            if ok:
                dom.append(val)
        domains.append(tuple(dom))

    # Precompute min cost per variable for each domain value
    val_costs = [{val: edge_cost(idx, val) for val in domains[idx]} for idx in range(n_tot)]

    def propagate(doms):
        """Exact interval + singleton + parity + budget propagation (zero loss of solutions)."""
        doms = list(doms)
        # Queue vertices whose incident variable domains changed
        dirty_v = set(range(n_verts))
        while True:
            # 1. Compute exact sum of minimum possible costs across all variables
            min_costs = [min(val_costs[i][val] for val in doms[i]) for i in range(n_tot)]
            base_min = sum(min_costs)
            if base_min > budget:
                return None
            # Prune any domain value whose excess over min_costs[i] exceeds remaining slack
            slack = budget - base_min
            changed_budget = False
            for i in range(n_tot):
                if len(doms[i]) == 1:
                    continue
                mc = min_costs[i]
                nd = tuple(val for val in doms[i] if val_costs[i][val] - mc <= slack)
                if not nd:
                    return None
                if len(nd) < len(doms[i]):
                    doms[i] = nd
                    changed_budget = True
                    # Mark both endpoints dirty
                    if i < mU:
                        dirty_v.add(U_edges[i][0]); dirty_v.add(U_edges[i][1])
                    else:
                        dirty_v.add(D_arcs[i - mU][0]); dirty_v.add(D_arcs[i - mU][1])

            # 2. Vertex-level exact flow conservation propagation (bounds + parity)
            changed_v = False
            while dirty_v:
                v = dirty_v.pop()
                terms = inc[v]
                # Compute sum of [min, max] of sign*val over all incident vars
                tot_lo = 0
                tot_hi = 0
                # Also track parity: count how many vars can take BOTH even and odd
                flex_par = []
                fixed_par_xor = 0
                for idx, sgn in terms:
                    d = doms[idx]
                    a, b = d[0], d[-1]  # domains are kept sorted
                    if sgn == 1:
                        tot_lo += a; tot_hi += b
                    else:
                        tot_lo -= b; tot_hi -= a
                    has_e = any(val % 2 == 0 for val in d)
                    has_o = any(val % 2 == 1 for val in d)
                    if has_e and has_o:
                        flex_par.append(idx)
                    elif has_o:
                        fixed_par_xor ^= 1
                if tot_lo > 0 or tot_hi < 0:
                    return None
                if not flex_par and fixed_par_xor != 0:
                    return None
                # If exactly one variable has flexible parity, its parity is uniquely forced!
                forced_par_idx = flex_par[0] if len(flex_par) == 1 else -1
                forced_par_bit = fixed_par_xor
                for idx, sgn in terms:
                    d = doms[idx]
                    a, b = d[0], d[-1]
                    if sgn == 1:
                        other_lo = tot_lo - a
                        other_hi = tot_hi - b
                        # Need val in [-other_hi, -other_lo]
                        lo_req = -other_hi
                        hi_req = -other_lo
                    else:
                        other_lo = tot_lo + b
                        other_hi = tot_hi + a
                        # Need -val in [-other_hi, -other_lo] <=> val in [other_lo, other_hi]
                        lo_req = other_lo
                        hi_req = other_hi
                    nd = d
                    if lo_req > a or hi_req < b:
                        nd = tuple(val for val in nd if lo_req <= val <= hi_req)
                    if idx == forced_par_idx:
                        nd = tuple(val for val in nd if (val % 2) == forced_par_bit)
                    if not nd:
                        return None
                    if len(nd) < len(d):
                        doms[idx] = nd
                        changed_v = True
                        if idx < mU:
                            dirty_v.add(U_edges[idx][0]); dirty_v.add(U_edges[idx][1])
                        else:
                            dirty_v.add(D_arcs[idx - mU][0]); dirty_v.add(D_arcs[idx - mU][1])
            if not changed_budget and not changed_v:
                # 3. Exact universal parity-cut lower bound (zero assumptions):
                # Any completion must choose even values on a T-join of T = {v : fixed_odd_count(v) is odd}
                # among flexible variables, paying at least even_excess[i] = min_even_cost[i] - min_costs[i] >= 0
                # per edge in the T-join. When |T| == 2 (say T = {u0, v0}), the T-join contains a u0-v0 path,
                # so shortest-path distance d_even(u0, v0) <= budget - base_min MUST hold!
                # When |T| > 2, sum_{v in T} min_incident_even_excess(v) // 2 is also a valid lower bound.
                min_costs = [min(val_costs[i][val] for val in doms[i]) for i in range(n_tot)]
                base_min = sum(min_costs)
                if base_min > budget:
                    return None
                slack = budget - base_min
                T_verts = []
                for v in range(n_verts):
                    par = 0
                    for idx, _ in inc[v]:
                        d = doms[idx]
                        if all(val % 2 == 1 for val in d):
                            par ^= 1
                    if par == 1:
                        T_verts.append(v)
                if len(T_verts) % 2 == 1:
                    return None
                if len(T_verts) == 2:
                    import heapq
                    u0, v0 = T_verts
                    # Build adjacency of variables that CAN take an even value
                    even_adj = [[] for _ in range(n_verts)]
                    for i in range(n_tot):
                        ev_vals = [val_costs[i][val] for val in doms[i] if val % 2 == 0]
                        if not ev_vals:
                            continue
                        ex = min(ev_vals) - min_costs[i]
                        if i < mU:
                            a, b, _ = U_edges[i]
                        else:
                            a, b, _ = D_arcs[i - mU]
                        even_adj[a].append((b, ex))
                        even_adj[b].append((a, ex))
                    dist = [slack + 1] * n_verts
                    dist[u0] = 0
                    pq = [(0, u0)]
                    while pq:
                        dcur, x = heapq.heappop(pq)
                        if dcur > dist[x]:
                            continue
                        if x == v0:
                            break
                        for y, ex in even_adj[x]:
                            nd = dcur + ex
                            if nd < dist[y]:
                                dist[y] = nd
                                heapq.heappush(pq, (nd, y))
                    if dist[v0] > slack:
                        return None
                return doms

    # Variable weights (for exact branching order only — zero impact on completeness/soundness)
    var_weights = [U_edges[i][2] for i in range(mU)] + [D_arcs[j][2] for j in range(mD)]

    def search(doms):
        doms = propagate(doms)
        if doms is None:
            return None
        # Exact branching heuristic (zero impact on completeness/soundness):
        # Prefer unassigned variable incident to an odd-parity-deficit vertex so |T| stays minimal!
        odd_def_vars = set()
        for v in range(n_verts):
            par = 0
            for idx, _ in inc[v]:
                if all(val % 2 == 1 for val in doms[idx]):
                    par ^= 1
            if par == 1:
                for idx, _ in inc[v]:
                    if len(doms[idx]) > 1:
                        odd_def_vars.add(idx)
                break
        best_i = -1
        best_key = None
        for i in range(n_tot):
            L = len(doms[i])
            if L > 1:
                key = (0 if i in odd_def_vars else 1, var_weights[i], L, i)
                if best_key is None or key < best_key:
                    best_key = key
                    best_i = i
        if best_i == -1:
            # Verify exact solution
            sol = [d[0] for d in doms]
            tot_c = sum(val_costs[i][sol[i]] for i in range(n_tot))
            assert tot_c <= budget
            for v in range(n_verts):
                assert sum(sgn * sol[idx] for idx, sgn in inc[v]) == 0
            return sol
        # Try lower-cost values first
        ordered_vals = sorted(doms[best_i], key=lambda v: (val_costs[best_i][v], v))
        for val in ordered_vals:
            ndoms = list(doms)
            ndoms[best_i] = (val,)
            res = search(ndoms)
            if res is not None:
                return res
        return None

    return search(domains)


def brute_force_sat_assignments(n_vars, clauses):
    sat_list = []
    for vals in itertools.product([False, True], repeat=n_vars):
        if all(any((vals[abs(l) - 1] if l > 0 else not vals[abs(l) - 1]) for l in cl) for cl in clauses):
            sat_list.append(vals)
    return sat_list


def main():
    adversarial = [
        ("1-var SAT", 1, [(1, 1, 1)], 2),
        ("1-var UNSAT", 1, [(1, 1, 1), (-1, -1, -1)], 2),
        ("1-var UNSAT (k=4)", 1, [(1, 1, 1), (-1, -1, -1)], 4),
        ("1-var SAT (k=6)", 1, [(1, 1, 1)], 6),
        ("2-var SAT", 2, [(1, 2, 2), (-1, -2, -2)], 2),
        ("2-var UNSAT", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)], 2),
        ("2-var UNSAT (k=4)", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)], 4),
        ("3-var SAT (1-in-3)", 3, [(1, 2, 3), (-1, -2, 3), (-1, 2, -3), (1, -2, -3)], 2),
        ("3-var SAT (k=6)", 3, [(1, 2, 3), (-1, -2, 3), (-1, 2, -3), (1, -2, -3)], 6),
        ("3-var UNSAT (all 8)", 3, [(a * 1, b * 2, c * 3) for a in (1, -1) for b in (1, -1) for c in (1, -1)], 2),
        ("3-var SAT (neg only)", 3, [(-1, -2, -3), (-1, -2, 3)], 2),
        ("3-var SAT (dup lit)", 3, [(1, 1, -2), (-1, 2, 2), (2, -3, -3), (3, 3, 1)], 2),
    ]

    print("=== 1. Verifying 12 adversarial 3-SAT instances (Lemma 3 invariants + Lemma 4 Eulerian walk + Lemma 5 exact zero-assumption soundness) ===")
    for name, nv, cl, tk in adversarial:
        sat_assigns = brute_force_sat_assignments(nv, cl)
        is_sat = len(sat_assigns) > 0
        n_v, Ue, Da, meta = build_weighted(nv, cl, target_k=tk)
        nu, sub_U, sub_D, U_paths, D_paths = verify_lemma3_invariants(n_v, Ue, Da, meta)

        # Completeness: verify explicit single Eulerian closed walk on literal subdivided simple unweighted G~_{phi,k}!
        if is_sat:
            for asn in sat_assigns[:3]:
                build_and_verify_eulerian_walk(cl, asn, n_v, Ue, Da, meta, nu, sub_U, sub_D, U_paths, D_paths)

        # Soundness: zero-assumption exact pure-integer solver on raw G_{phi,k} with extra cost <= Bk
        sol = zero_assumption_exact_mcpp_decision(n_v, Ue, Da, meta["Bk"])
        assert (sol is not None) == is_sat, f"Soundness mismatch on {name}: sat={is_sat}, sol={sol is not None}"
        print(f"  [PASS] {name:22s}: SAT={str(is_sat):5s} | k={tk}, |V~|={nu:5d}, |E~|+|A~|={len(sub_U)+len(sub_D):5d}, W={len(sub_U)+len(sub_D)+meta['Bk']:5d}")

    print("\n=== 2. Verifying 20 random 3-SAT instances (n=2..4, m=3..10, k in {2, 4, 6}) ===")
    rng = random.Random(20261213)
    sat_cnt = 0
    unsat_cnt = 0
    for idx in range(20):
        nv = rng.choice([2, 3, 4])
        m = rng.randint(3, 10)
        clauses = [tuple(v * rng.choice([-1, 1]) for v in rng.choices(range(1, nv + 1), k=3)) for _ in range(m)]
        tk = [2, 2, 2, 4, 6][idx % 5]
        sat_assigns = brute_force_sat_assignments(nv, clauses)
        is_sat = len(sat_assigns) > 0
        n_v, Ue, Da, meta = build_weighted(nv, clauses, target_k=tk)
        nu, sub_U, sub_D, U_paths, D_paths = verify_lemma3_invariants(n_v, Ue, Da, meta)
        if is_sat:
            build_and_verify_eulerian_walk(clauses, sat_assigns[0], n_v, Ue, Da, meta, nu, sub_U, sub_D, U_paths, D_paths)
            sat_cnt += 1
        else:
            unsat_cnt += 1
        sol = zero_assumption_exact_mcpp_decision(n_v, Ue, Da, meta["Bk"])
        assert (sol is not None) == is_sat, f"Random mismatch idx={idx}: sat={is_sat}, sol={sol is not None}"
    print(f"  [PASS] 20/20 random 3-SAT instances verified (SAT={sat_cnt}, UNSAT={unsat_cnt}, k in {{2,4,6}})!")

    print("\n=== 3. Direct literal UNWEIGHTED SUBDIVIDED soundness check on 1-var UNSAT (|V~|=517, k=2) ===")
    n_v, Ue, Da, meta = build_weighted(1, [(1, 1, 1), (-1, -1, -1)], target_k=2)
    nu, sub_U, sub_D, _, _ = subdivide_unweighted(n_v, Ue, Da)
    # Run the exact zero-assumption solver DIRECTLY on the 517-vertex unweighted simple graph G~ with budget Bk=9!
    # (With all weights 1, propagation across degree-2 subdivided paths enforces constant flow identically!)
    sub_U_w = [(u, v, 1) for u, v in sub_U]
    sub_D_w = [(u, v, 1) for u, v in sub_D]
    sol_unw = zero_assumption_exact_mcpp_decision(nu, sub_U_w, sub_D_w, meta["Bk"])
    assert sol_unw is None, "UNSAT subdivided unweighted graph unexpectedly feasible!"
    print(f"  [PASS] Literal 517-vertex simple unweighted 1-var UNSAT graph (k=2, w==1): ZERO valid walks of length <= {len(sub_U)+len(sub_D)+meta['Bk']}!")

    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
