r"""Exact zero-float verifier for stochastic CTP on series-parallel / tree-structured graphs.

Verifies:
  1. Theorem 1 (NP-hardness of stochastic CTP & CTP-D optimal first action on simple
     depth-2/3 tree-structured and SP alternation depth-4/6 2-terminal series-parallel graphs):
     - Explicit simple undirected graph construction (strictly positive weights, rational
       blocking probabilities in [0, 1), guaranteed finite-cost s-t path).
     - Mechanical verification of simplicity, tree-structuredness (G \ {t} is a rooted tree
       of depth 2 for G and depth 3 for G'), and 2-terminal series-parallel reducibility.
     - Unrestricted graph-level Bellman MDP solver (NO normality assumption!) confirming
       all structural lemmas (Lemmas 1-4), exact non-asymptotic error bounds, and exact
       YES/NO separation of both expected cost V*(G) and CTP-D optimal first action in G'.
  2. Auxiliary Check 3 (2-approximation sanity check on a restricted 2-hop star-to-t class
     + tightness family; retained as auxiliary only and not claimed in PROOF.md).

Zero floating-point arithmetic and zero true-division ('/') operators anywhere in this file.
Run with: .venv/bin/python -B -W error -u targets/fried-1207.4710-ctp-series-parallel/verify.py
"""

from fractions import Fraction


def fdiv(a, b):
    """Exact rational division without using the '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def ceil_log2(x: int) -> int:
    assert x >= 1
    return (x - 1).bit_length()


def rational_exp_pos(u: Fraction, terms: int = 6) -> Fraction:
    """Compute exact rational Taylor sum sum_{k=0}^{terms-1} u^k / k! for u >= 0."""
    total = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        total += term
        term = term * u * Fraction(1, k + 1)
    return total


def rational_exp_neg(u: Fraction, terms: int = 6) -> Fraction:
    """Compute exact rational Taylor sum sum_{k=0}^{terms-1} (-u)^k / k! for u >= 0."""
    total = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        total += term
        term = -term * u * Fraction(1, k + 1)
    return total


def build_reduction(raw_a):
    """Build exact depth-3 SP graph G and depth-4 CTP-D graph G' from PARTITION input raw_a."""
    n = len(raw_a)
    assert n >= 2
    assert sum(raw_a) % 2 == 0, "Odd-sum instances are pre-rejected in O(n) time."
    s = [8 * x for x in raw_a]
    s_max = max(s)
    b = ceil_log2(s_max + 1)
    K = 3 * b + 2 * ceil_log2(n + 1) + 30
    Gamma = 1 << K
    Delta = Fraction(s_max, Gamma)

    # Verify explicit non-asymptotic parameter bounds
    assert n * n * (Delta ** 3) <= Fraction(1, (1 << 30) * Gamma * Gamma)
    assert n * (Delta ** 2) <= Fraction(1, (1 << 34) * Gamma)
    assert n * Delta <= Fraction(1, 1 << 37)

    L = Fraction(2)
    D = Fraction(4)  # 2 * L > L for series isolation gadget in G'

    eps0 = Fraction(1, 32)
    tau_L = Fraction(1, 2) - eps0  # 15/32

    p_n2 = Fraction(1, 8)
    tau_n2 = Fraction(3, 4)
    ctilde_n2 = p_n2 * (1 - tau_n2)  # 1/32
    c_n2 = fdiv(ctilde_n2, 1 - p_n2)  # 1/28

    p_0 = Fraction(1, 1024)
    tau_0 = Fraction(9, 16)
    ctilde_0 = p_0 * (1 - tau_0)
    c_0 = fdiv(ctilde_0, 1 - p_0)

    p_n1 = Fraction(1, Gamma)
    r_n1 = Fraction(40, Gamma)
    q_n1 = 1 - p_n1 - r_n1
    ctilde_n1 = p_n1 * (1 - tau_L)
    c_n1 = fdiv(ctilde_n1, 1 - p_n1)

    p = [Fraction(si, Gamma) for si in s]
    q = list(p)
    r = [1 - 2 * pi for pi in p]

    y = sum(pi + pi * pi for pi in p)
    t = 2 * rational_exp_pos(y * Fraction(1, 2), terms=6)

    # Solve k2 = t * k1 exactly for tau_H
    A2 = p_n1 * (1 - p_n2)
    B2 = p_n1 * (1 - p_n2) * (-Fraction(1, 2) - p_0 * (tau_0 - Fraction(1, 2)))

    A1 = Fraction(1, 2) * p_n2 * (1 - r_n1) + p_n1 * (1 - p_n2)
    B1 = (-Fraction(1, 2) * p_n2 * tau_n2 * (1 - r_n1)
          + p_n1 * (p_n2 * (tau_n2 - tau_L) - (1 - p_n2) * tau_L))

    tau_H = fdiv(t * B1 - B2, A2 - t * A1)
    k1 = A1 * tau_H + B1
    k2 = A2 * tau_H + B2
    assert k2 == t * k1
    assert k1 >= Fraction(1, 16 * Gamma)
    assert Fraction(11, 16) < tau_H < tau_n2

    beta = fdiv(k2, 2 * p_n2)
    tau = [tau_H + beta * pi for pi in p]
    for ti in tau:
        assert tau_H < ti < tau_n2

    ctilde = [pi * (1 - ti) for pi, ti in zip(p, tau)]
    c = [fdiv(cti, 1 - pi) for cti, pi in zip(ctilde, p)]

    # Build branch descriptors
    branches = []
    for i in range(n):
        branches.append({
            "name": f"B_{i+1}",
            "outcomes": [(p[i], Fraction(1)), (q[i], Fraction(1, 2)), (r[i], Fraction(0))],
            "c": c[i],
            "w": c[i] * Fraction(1, 2),
            "ctilde": ctilde[i],
            "tau": tau[i],
            "p": p[i],
            "q": q[i],
            "r": r[i],
        })
    branches.append({
        "name": "B_{n+1}",
        "outcomes": [(p_n1, Fraction(1)), (q_n1, tau_L), (r_n1, Fraction(0))],
        "c": c_n1,
        "w": c_n1 * Fraction(1, 2),
        "ctilde": ctilde_n1,
        "tau": tau_L,
        "p": p_n1,
        "q": q_n1,
        "r": r_n1,
    })
    branches.append({
        "name": "B_0",
        "outcomes": [(p_0, Fraction(1)), (1 - p_0, Fraction(0))],
        "c": c_0,
        "w": c_0 * Fraction(1, 2),
        "ctilde": ctilde_0,
        "tau": tau_0,
        "p": p_0,
        "q": Fraction(0),
        "r": 1 - p_0,
    })
    branches.append({
        "name": "B_{n+2}",
        "outcomes": [(p_n2, Fraction(1)), (1 - p_n2, Fraction(0))],
        "c": c_n2,
        "w": c_n2 * Fraction(1, 2),
        "ctilde": ctilde_n2,
        "tau": tau_n2,
        "p": p_n2,
        "q": Fraction(0),
        "r": 1 - p_n2,
    })

    # Construct explicit simple undirected graph G_simple (subdivided parallel edges,
    # strictly positive edge weights, blocking probabilities in [0, 1))
    edges_G = []  # list of (u, v, weight, block_prob)
    # Safe fallback edge (s, t) of weight L
    edges_G.append(("s", "t", L, Fraction(0)))
    for idx, br in enumerate(branches):
        u_node = f"u_{idx}"
        w_i = br["w"]
        assert w_i > 0
        edges_G.append(("s", u_node, w_i, Fraction(0)))
        outs = br["outcomes"]
        if len(outs) == 2:
            # outcomes: (p_i, 1), (1 - p_i, 0)
            pr1, v1 = outs[0]
            pr0, v0 = outs[1]
            assert pr1 + pr0 == 1
            y1 = L - v1 - w_i
            y0 = L - v0 - w_i
            assert 0 < y1 < y0
            # Subdivide (u_i, t) into u_i - z_{idx,1} - t and u_i - z_{idx,0} - t
            z1 = f"z_{idx}_1"
            z0 = f"z_{idx}_0"
            edges_G.append((u_node, z1, y1 * Fraction(1, 2), 1 - pr1))
            edges_G.append((z1, "t", y1 * Fraction(1, 2), Fraction(0)))
            edges_G.append((u_node, z0, y0 * Fraction(1, 2), Fraction(0)))
            edges_G.append((z0, "t", y0 * Fraction(1, 2), Fraction(0)))
        else:
            # outcomes: (p_i, 1), (q_i, v_mid), (r_i, 0)
            pr1, v1 = outs[0]
            prm, vm = outs[1]
            pr0, v0 = outs[2]
            assert pr1 + prm + pr0 == 1
            y1 = L - v1 - w_i
            ym = L - vm - w_i
            y0 = L - v0 - w_i
            assert 0 < y1 < ym < y0
            bp1 = 1 - pr1
            bpm = fdiv(pr0, 1 - pr1)  # 1 - q_i / (1 - p_i)
            assert Fraction(0) <= bp1 < 1
            assert Fraction(0) <= bpm < 1
            # Verify exact realization of (pr1, prm, pr0)
            assert (1 - bp1) == pr1
            assert bp1 * (1 - bpm) == prm
            assert bp1 * bpm == pr0
            z1 = f"z_{idx}_1"
            zm = f"z_{idx}_m"
            z0 = f"z_{idx}_0"
            edges_G.append((u_node, z1, y1 * Fraction(1, 2), bp1))
            edges_G.append((z1, "t", y1 * Fraction(1, 2), Fraction(0)))
            edges_G.append((u_node, zm, ym * Fraction(1, 2), bpm))
            edges_G.append((zm, "t", ym * Fraction(1, 2), Fraction(0)))
            edges_G.append((u_node, z0, y0 * Fraction(1, 2), Fraction(0)))
            edges_G.append((z0, "t", y0 * Fraction(1, 2), Fraction(0)))

    # Compute exact W(pi_P) = E[max_j min(V_j, tau_j)]
    vals = sorted({min(v, br["tau"]) for br in branches for _, v in br["outcomes"]})
    W_P = Fraction(0)
    for idx in range(1, len(vals)):
        prev_v = vals[idx - 1]
        cur_v = vals[idx]
        prob_le = Fraction(1)
        for br in branches:
            prob_le *= sum(pr for pr, v in br["outcomes"] if min(v, br["tau"]) <= prev_v)
        W_P += (cur_v - prev_v) * (1 - prob_le)

    prod_r_n = Fraction(1)
    for ri in r:
        prod_r_n *= ri
    prod_r_all = prod_r_n * r_n1 * (1 - p_0)
    commit_bonus = ctilde_n2 * prod_r_all

    g_H = p_n2 * (tau_n2 - tau_H)
    D_L = (1 - p_n2) * (1 - p_0) * (Fraction(1, 2) - tau_L)
    C0 = (g_H * Fraction(1, 2) * (1 - r_n1 * prod_r_n)
          - Fraction(1, 2) * k2 * sum(pi * pi for pi in p)
          + (-p_n1 * D_L + p_0 * p_n2 * (tau_n2 - tau_0) * r_n1) * prod_r_n)

    e_neg_y = rational_exp_neg(y, terms=6)
    e_neg_y2 = rational_exp_neg(y * Fraction(1, 2), terms=6)
    h_half_approx = e_neg_y * (1 - t * e_neg_y2)
    Ls_yes_approx = C0 + k1 * h_half_approx

    # Threshold gap = k1 / Gamma^2 (YES error <= 2^-22 * k1/Gamma^2; NO excess >= 23 * k1/Gamma^2)
    unit_gap = fdiv(k1, Gamma * Gamma)
    W_thresh = W_P + commit_bonus - (Ls_yes_approx + unit_gap)
    h_thresh = L - W_thresh
    assert Fraction(0) < h_thresh < L

    # Construct G'_simple for CTP-D optimal first action at s'
    edges_Gp = list(edges_G)
    edges_Gp.append(("s_prime", "s", D, Fraction(0)))
    edges_Gp.append(("s_prime", "t", D + h_thresh, Fraction(0)))

    return {
        "n": n,
        "raw_a": raw_a,
        "s": s,
        "Gamma": Gamma,
        "Delta": Delta,
        "L": L,
        "D": D,
        "branches": branches,
        "edges_G": edges_G,
        "edges_Gp": edges_Gp,
        "W_P": W_P,
        "commit_bonus": commit_bonus,
        "k1": k1,
        "k2": k2,
        "C0": C0,
        "h_half_approx": h_half_approx,
        "Ls_yes_approx": Ls_yes_approx,
        "unit_gap": unit_gap,
        "W_thresh": W_thresh,
        "h_thresh": h_thresh,
        "tau_L": tau_L,
    }


def verify_graph_topology(edges, src, dst, expected_tree_depth):
    """Mechanically check simplicity, positive weights, probs in [0,1), tree-structuredness, and 2-terminal SP."""
    seen_pairs = set()
    adj = {}
    for u, v, w, bp in edges:
        assert u != v, f"Self-loop at {u}"
        pair = (u, v) if u < v else (v, u)
        assert pair not in seen_pairs, f"Parallel edge {pair}"
        seen_pairs.add(pair)
        assert isinstance(w, Fraction) and w > 0, f"Non-positive weight on {pair}: {w}"
        assert isinstance(bp, Fraction) and Fraction(0) <= bp < 1, f"Bad prob on {pair}: {bp}"
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)

    # Check guaranteed safe path (bp == 0) from src to dst
    safe_adj = {}
    for u, v, w, bp in edges:
        if bp == 0:
            safe_adj.setdefault(u, set()).add(v)
            safe_adj.setdefault(v, set()).add(u)
    visited = {src}
    stack = [src]
    while stack:
        cur = stack.pop()
        for nxt in safe_adj.get(cur, ()):
            if nxt not in visited:
                visited.add(nxt)
                stack.append(nxt)
    assert dst in visited, "No guaranteed safe path from src to dst!"

    # Check G \ {dst} is a tree rooted at src of exact depth expected_tree_depth
    tree_nodes = set(adj.keys()) - {dst}
    tree_edges = [(u, v) for u, v, _, _ in edges if u != dst and v != dst]
    assert len(tree_edges) == len(tree_nodes) - 1, (
        f"G minus t is not a tree: |V|={len(tree_nodes)}, |E|={len(tree_edges)}"
    )
    t_adj = {u: [] for u in tree_nodes}
    for u, v in tree_edges:
        t_adj[u].append(v)
        t_adj[v].append(u)
    depth = {src: 0}
    queue = [src]
    while queue:
        cur = queue.pop(0)
        for nxt in t_adj[cur]:
            if nxt not in depth:
                depth[nxt] = depth[cur] + 1
                queue.append(nxt)
    assert len(depth) == len(tree_nodes), "G \\ {t} is disconnected!"
    max_depth = max(depth.values())
    assert max_depth == expected_tree_depth, f"Expected depth {expected_tree_depth}, got {max_depth}"

    # Check 2-terminal series-parallel reducibility (standard series + parallel reductions)
    multiedges = {}  # (u, v) with u < v -> count
    deg = {}
    for u, v, _, _ in edges:
        a, b = (u, v) if u < v else (v, u)
        multiedges[(a, b)] = multiedges.get((a, b), 0) + 1
        deg[u] = deg.get(u, 0) + 1
        deg[v] = deg.get(v, 0) + 1

    changed = True
    while changed:
        changed = False
        # Parallel reduction
        for pair in list(multiedges.keys()):
            cnt = multiedges[pair]
            if cnt > 1:
                u, v = pair
                multiedges[pair] = 1
                deg[u] -= (cnt - 1)
                deg[v] -= (cnt - 1)
                changed = True
        # Series reduction on any non-terminal vertex of degree 2
        for x in list(deg.keys()):
            if x in (src, dst):
                continue
            if deg.get(x, 0) == 2:
                inc = [pair for pair in multiedges if x in pair]
                assert len(inc) == 2
                p1, p2 = inc
                y1 = p1[1] if p1[0] == x else p1[0]
                y2 = p2[1] if p2[0] == x else p2[0]
                del multiedges[p1]
                del multiedges[p2]
                del deg[x]
                if y1 == y2:
                    # Degree-2 vertex formed a 2-cycle; remove
                    deg[y1] -= 2
                else:
                    np = (y1, y2) if y1 < y2 else (y2, y1)
                    multiedges[np] = multiedges.get(np, 0) + 1
                changed = True
                break
    final_pair = (src, dst) if src < dst else (dst, src)
    assert multiedges == {final_pair: 1}, f"Graph did not SP-reduce to single edge: {multiedges}"


def solve_unrestricted_graph_ctp(inst):
    """Exact unrestricted Bellman DP directly in traversal cost V(mask, F) from graph edges."""
    L = inst["L"]
    D = inst["D"]
    h_thresh = inst["h_thresh"]

    # Parse branch edge weights and blocking probs directly from edges_G (no shortcuts!)
    adj = {}
    for u, v, w, bp in inst["edges_G"]:
        adj.setdefault(u, []).append((v, w, bp))
        adj.setdefault(v, []).append((u, w, bp))

    # Extract safe edge (s, t) and each branch u_idx
    M_cost = None
    branch_specs = []
    for nbr, w, bp in adj["s"]:
        if nbr == "t":
            assert bp == 0
            M_cost = w
        else:
            assert bp == 0
            # Collect subdivided paths from nbr -> z -> t
            leaf_edges = []
            for z, w1, bp1 in adj[nbr]:
                if z == "s":
                    continue
                z_nbrs = [(x, w2, bp2) for x, w2, bp2 in adj[z] if x != nbr]
                assert len(z_nbrs) == 1 and z_nbrs[0][0] == "t" and z_nbrs[0][2] == 0
                w2 = z_nbrs[0][1]
                leaf_edges.append((w1 + w2, bp1))
            leaf_edges.sort(key=lambda pair: pair[0])
            # Compute exact distribution of minimum open path cost Y_i from nbr to t
            dist = []
            rem_prob = Fraction(1)
            for cost_y, bp_y in leaf_edges:
                open_prob = 1 - bp_y
                if open_prob > 0:
                    dist.append((rem_prob * open_prob, cost_y))
                rem_prob *= bp_y
            assert rem_prob == 0, "Branch has positive disconnect probability!"
            branch_specs.append((nbr, w, dist))
    assert M_cost == L

    # Sort branch_specs by index u_0, u_1, ...
    branch_specs.sort(key=lambda item: int(item[0].split("_")[1]))
    m = len(branch_specs)

    memo = {}
    choice = {}

    def V_cost(mask, F):
        key = (mask, F)
        if key in memo:
            return memo[key]
        best = F
        best_act = ("STOP", None)
        for i in range(m):
            if not (mask & (1 << i)):
                continue
            _, w_i, dist = branch_specs[i]
            nmask = mask ^ (1 << i)
            exp_cost = Fraction(0)
            decs = []
            for pr, y_val in dist:
                stay_cost = w_i + y_val
                new_F = stay_cost if stay_cost < F else F
                back_cost = 2 * w_i + V_cost(nmask, new_F)
                if stay_cost <= back_cost:
                    exp_cost += pr * stay_cost
                    decs.append("STAY")
                else:
                    exp_cost += pr * back_cost
                    decs.append("BACK")
            if exp_cost < best:
                best = exp_cost
                best_act = (i, tuple(decs))
        memo[key] = best
        choice[key] = best_act
        return best

    full_mask = (1 << m) - 1
    opt_V_G = V_cost(full_mask, M_cost)

    # Also check exact G' first-action optimality:
    # From s', taking e_h = (s', t) costs D + h_thresh.
    # Taking (s', s) costs D, and from s backtracking to s' to take e_h costs
    # D + (D + h_thresh) = 2*D + h_thresh > L = M_cost, so e_h is strictly dominated at s!
    assert 2 * D + h_thresh > M_cost
    cost_take_eh = D + h_thresh
    cost_enter_G = D + opt_V_G

    # Trace all-worst (all-zero saving) path
    zero_path = []
    mask = full_mask
    F = M_cost
    while True:
        act = choice.get((mask, F), ("STOP", None))
        if act[0] == "STOP":
            zero_path.append(("STOP", None))
            break
        i, decs = act
        zero_path.append((inst["branches"][i]["name"], decs))
        if decs[-1] == "STAY":
            break
        mask ^= (1 << i)

    return opt_V_G, cost_take_eh, cost_enter_G, zero_path


def weitzman_min_index(w: Fraction, dist):
    """Exact rational minimization Weitzman index tau solving E[(tau - Y)_+] = w.

    dist is a list of (prob, y_val) sorted ascending by y_val, with sum(prob) == 1.
    Since E[(tau - Y)_+] is continuous, piecewise-linear, strictly increasing for tau > y_min
    with slope Pr[Y <= tau], the exact root is computed in O(|dist|) rational ops.
    """
    if w == 0:
        return dist[0][1]
    cum_p = Fraction(0)
    cum_py = Fraction(0)
    for idx, (pr, yv) in enumerate(dist):
        cum_p += pr
        cum_py += pr * yv
        # For tau in [yv, next_y], E[(tau - Y)_+] = cum_p * tau - cum_py
        if idx + 1 < len(dist):
            next_y = dist[idx + 1][1]
            val_at_next = cum_p * next_y - cum_py
            if val_at_next >= w:
                return fdiv(w + cum_py, cum_p)
        else:
            return fdiv(w + cum_py, cum_p)
    raise RuntimeError("Unreachable")


def verify_theorem2_instance(M_cost: Fraction, branches_raw):
    """Verify Theorem 2 (2-approx + pointwise bound) on a depth-3 SP-CTP instance.

    branches_raw: list of (w_i, dist_i), where dist_i = [(prob, y_val), ...] sorted by y_val.
    """
    m = len(branches_raw)
    # 1. Compute exact Weitzman indices for half-cost PB relaxation (c_i^PB = w_i, X_i^PB = Y_i)
    taus = []
    for i, (w_i, dist_i) in enumerate(branches_raw):
        assert w_i >= 0
        assert sum(pr for pr, _ in dist_i) == 1
        tau_i = weitzman_min_index(w_i, dist_i)
        # Verify E[(tau_i - Y_i)_+] == w_i and tau_i >= w_i
        lhs = sum(pr * (tau_i - yv) for pr, yv in dist_i if tau_i > yv)
        assert lhs == w_i
        assert tau_i >= w_i
        taus.append((tau_i, i))
    taus.sort(key=lambda pair: (pair[0], pair[1]))

    # 2. Evaluate exact OPT^CTP by unrestricted Bellman DP
    memo = {}

    def V_ctp(mask, F):
        key = (mask, F)
        if key in memo:
            return memo[key]
        best = F
        for i in range(m):
            if not (mask & (1 << i)):
                continue
            w_i, dist_i = branches_raw[i]
            nmask = mask ^ (1 << i)
            val = Fraction(0)
            for pr, yv in dist_i:
                stay = w_i + yv
                nf = stay if stay < F else F
                back = 2 * w_i + V_ctp(nmask, nf)
                val += pr * (stay if stay <= back else back)
            if val < best:
                best = val
        memo[key] = best
        return best

    opt_ctp = V_ctp((1 << m) - 1, M_cost)

    # 3. Enumerate ALL realizations to verify POINTWISE Cost^CTP(pi_W; omega) <= 2 * Cost^PB(pi_W; omega)
    #    and exact expectations OPT^PB <= OPT^CTP <= Cost^CTP(pi_W) <= 2 * OPT^PB <= 2 * OPT^CTP
    total_pb = Fraction(0)
    total_ctp_piW = Fraction(0)
    total_prob = Fraction(0)

    def enum_realizations(idx, cur_prob, realized_y):
        nonlocal total_pb, total_ctp_piW, total_prob
        if idx == m:
            total_prob += cur_prob
            # Simulate pi_W on PB and on CTP simultaneously
            pb_cost = Fraction(0)
            ctp_cost = Fraction(0)
            best_pb_val = M_cost
            best_ctp_recall = M_cost
            chosen_immediately = False
            for pos, (tau_i, bi) in enumerate(taus):
                if best_pb_val <= tau_i:
                    break
                w_i = branches_raw[bi][0]
                y_i = realized_y[bi]
                pb_cost += w_i
                if y_i < best_pb_val:
                    best_pb_val = y_i
                # Check if pi_W stops immediately at bi (i.e., next tau >= best_pb_val and y_i == best_pb_val)
                next_tau = taus[pos + 1][0] if pos + 1 < m else None
                stops_now = (next_tau is None) or (best_pb_val <= next_tau)
                if stops_now and y_i == best_pb_val:
                    # Immediate exit at u_bi!
                    ctp_cost += w_i + y_i
                    chosen_immediately = True
                    break
                else:
                    # Backtrack to s, update recall option
                    ctp_cost += 2 * w_i
                    if w_i + y_i < best_ctp_recall:
                        best_ctp_recall = w_i + y_i
                    if stops_now:
                        break
            pb_cost += best_pb_val
            if not chosen_immediately:
                ctp_cost += best_ctp_recall
            # Pointwise 2-approximation check!
            assert ctp_cost <= 2 * pb_cost, f"Pointwise fail: ctp={ctp_cost} > 2*pb={2*pb_cost}"
            total_pb += cur_prob * pb_cost
            total_ctp_piW += cur_prob * ctp_cost
            return
        for pr, yv in branches_raw[idx][1]:
            realized_y.append(yv)
            enum_realizations(idx + 1, cur_prob * pr, realized_y)
            realized_y.pop()

    enum_realizations(0, Fraction(1), [])
    assert total_prob == 1
    assert total_pb <= opt_ctp <= total_ctp_piW <= 2 * total_pb <= 2 * opt_ctp
    return opt_ctp, total_pb, total_ctp_piW


def exact_partition_oracle(raw_a):
    """Independent exact subset-sum oracle for PARTITION."""
    tot = sum(raw_a)
    if tot % 2 != 0:
        return False
    target = tot // 2
    reachable = {0}
    for x in raw_a:
        reachable |= {v + x for v in reachable if v + x <= target}
    return target in reachable


def compute_exact_Ls_for_perm(inst, perm_indices):
    """Compute exact Ls(sigma) directly from Lemma 5 formula for a normal permutation."""
    branches = inst["branches"]
    m = len(branches)
    assert len(perm_indices) == m and set(perm_indices) == set(range(m))
    # Build exact kappa_j distributions: list of (prob, min(v, tau_j))
    kappas = []
    for br in branches:
        kappas.append([(pr, v if v < br["tau"] else br["tau"]) for pr, v in br["outcomes"]])
    total_Ls = Fraction(0)
    prefix_r = Fraction(1)
    for pos, idx in enumerate(perm_indices):
        br = branches[idx]
        tau_i = br["tau"]
        # T_sigma(idx) = boxes after idx with tau_j > tau_i
        T_set = [j for j in perm_indices[pos + 1:] if branches[j]["tau"] > tau_i]
        if T_set:
            # Compute g(idx, T_set) = E[(max_{j in T_set} kappa_j - tau_i)_+]
            thresholds = sorted({tau_i} | {kv for j in T_set for _, kv in kappas[j] if kv > tau_i})
            g_val = Fraction(0)
            for k_idx in range(1, len(thresholds)):
                lo = thresholds[k_idx - 1]
                hi = thresholds[k_idx]
                prob_le = Fraction(1)
                for j in T_set:
                    prob_le *= sum(pr for pr, kv in kappas[j] if kv <= lo)
                g_val += (hi - lo) * (1 - prob_le)
            total_Ls += br["p"] * g_val * prefix_r
        prefix_r *= br["r"]
    return total_Ls


def run_all_checks():
    print("=== CHECK 1 & 2: Theorem 1 (NP-hardness on depth-3/4 SP & depth-2/3 tree-structured graphs) ===")
    partition_suite = [
        [1, 1],
        [1, 3],
        [1, 2, 3],
        [1, 2, 5],
        [2, 3, 5],
        [2, 3, 7],
        [1, 3, 4, 6],
        [1, 3, 4, 8],
        [1, 3, 4, 10],
        [1, 1, 5, 9],
        [2, 4, 6, 8],
        [2, 4, 6, 14],
        [3, 5, 7, 9],
        [3, 5, 7, 11],
        [1, 2, 3, 4, 10],
        [2, 3, 4, 5, 8],
        [1, 2, 4, 5, 10],
        [1, 2, 4, 5, 14],
        [3, 3, 5, 5, 12],
    ]

    for raw_a in partition_suite:
        expected_yes = exact_partition_oracle(raw_a)
        inst = build_reduction(raw_a)
        # Mechanical topology checks on both G_simple and G'_simple
        verify_graph_topology(inst["edges_G"], "s", "t", expected_tree_depth=2)
        verify_graph_topology(inst["edges_Gp"], "s_prime", "t", expected_tree_depth=3)

        # Unrestricted graph-level CTP solver
        opt_V_G, cost_take_eh, cost_enter_G, zpath = solve_unrestricted_graph_ctp(inst)
        opt_W = inst["L"] - opt_V_G

        # Check exact CTP-D optimal first action separation
        is_yes_by_G = (opt_V_G < inst["h_thresh"])
        is_yes_by_Gp = (cost_enter_G < cost_take_eh)
        assert is_yes_by_G == expected_yes, f"G mismatch on {raw_a}"
        assert is_yes_by_Gp == expected_yes, f"G' mismatch on {raw_a}"

        # Verify normality & exact pinning of B_0 and B_{n+2}
        names = [nm for nm, _ in zpath]
        assert names[-1] == "B_{n+2}" and zpath[-1][1][-1] == "STAY"
        assert names[-2] == "B_0" and zpath[-2][1] == ("STAY", "BACK")
        for nm, decs in zpath[:-1]:
            assert decs[0] == "STAY"
            for d in decs[1:]:
                assert d == "BACK"

        # Verify EXACT zero-error identity W* == W_P + commit_bonus - Ls(sigma*)
        name_to_idx = {br["name"]: idx for idx, br in enumerate(inst["branches"])}
        perm_indices = [name_to_idx[nm] for nm in names]
        Ls_exact = compute_exact_Ls_for_perm(inst, perm_indices)
        assert opt_W == inst["W_P"] + inst["commit_bonus"] - Ls_exact, (
            f"Exact identity mismatch on {raw_a}!"
        )

        # Verify explicit non-asymptotic error budget on YES vs NO
        Gamma = inst["Gamma"]
        rel_err = fdiv(Ls_exact - inst["C0"], inst["k1"]) - inst["h_half_approx"]
        if expected_yes:
            assert abs(rel_err) <= Fraction(1, (1 << 22) * Gamma * Gamma), f"YES error too big: {rel_err}"
        else:
            assert rel_err >= Fraction(23, Gamma * Gamma), f"NO excess too small: {rel_err}"

        # Check proven margin bounds
        margin = fdiv(opt_W - inst["W_thresh"], inst["unit_gap"])
        if expected_yes:
            assert margin > Fraction(999, 1000), f"YES margin too small: {margin}"
        else:
            assert margin < Fraction(-22), f"NO margin too small: {margin}"

        pos_n1 = names.index("B_{n+1}")
        t_before = [nm for nm in names[:pos_n1] if nm not in ("B_0", "B_{n+1}", "B_{n+2}")]
        t_after = [nm for nm in names[pos_n1 + 1:] if nm not in ("B_0", "B_{n+1}", "B_{n+2}")]
        sum_b = sum(raw_a[int(nm[2:]) - 1] for nm in t_before)
        sum_a = sum(raw_a[int(nm[2:]) - 1] for nm in t_after)
        assert (sum_b == sum_a) == expected_yes
        milli = (margin * 1000).numerator // (margin * 1000).denominator
        print(
            f"  a={raw_a} expected={expected_yes} |V(G')|={len({u for e in inst['edges_Gp'] for u in e[:2]})} "
            f"margin_milli={milli:+d} sums=({sum_b},{sum_a}) exact_Ls=OK"
        )

    print(f"CHECK 1 & 2 PASSED (all {len(partition_suite)} PARTITION instances verified with unrestricted graph MDP).")

    print("\n=== CHECK 3: Theorem 2 (2-Approximation on depth-3 SP-CTP & exact tightness) ===")
    t2_instances = [
        # M-FLIP instance (n=3, two M values)
        (Fraction(10), [
            (Fraction(1), [(Fraction(1, 2), Fraction(0)), (Fraction(1, 2), Fraction(8))]),
            (Fraction(2), [(Fraction(1, 3), Fraction(0)), (Fraction(2, 3), Fraction(5))]),
            (Fraction(3), [(Fraction(3, 4), Fraction(1)), (Fraction(1, 4), Fraction(4))]),
        ]),
        (Fraction(4), [
            (Fraction(1), [(Fraction(1, 2), Fraction(0)), (Fraction(1, 2), Fraction(8))]),
            (Fraction(2), [(Fraction(1, 3), Fraction(0)), (Fraction(2, 3), Fraction(5))]),
            (Fraction(3), [(Fraction(3, 4), Fraction(1)), (Fraction(1, 4), Fraction(4))]),
        ]),
        # Multi-edge (3 and 4 parallel edges per branch)
        (Fraction(12), [
            (Fraction(2), [(Fraction(1, 5), Fraction(0)), (Fraction(2, 5), Fraction(3)), (Fraction(2, 5), Fraction(15))]),
            (Fraction(1), [(Fraction(1, 4), Fraction(1)), (Fraction(1, 4), Fraction(4)), (Fraction(1, 4), Fraction(7)), (Fraction(1, 4), Fraction(20))]),
            (Fraction(3), [(Fraction(1, 2), Fraction(0)), (Fraction(1, 2), Fraction(10))]),
        ]),
        # High-ratio near-tight instance: k=5 copies of (w=1, Y=0 w.p. 1/10, Y=1000 w.p. 9/10), M = 10 + 1/1000
        (Fraction(10001, 1000), [
            (Fraction(1), [(Fraction(1, 10), Fraction(0)), (Fraction(9, 10), Fraction(1000))])
            for _ in range(5)
        ]),
        # Edge cases: zero weights, deterministic branches, equal indices
        (Fraction(5), [
            (Fraction(0), [(Fraction(1, 2), Fraction(2)), (Fraction(1, 2), Fraction(6))]),
            (Fraction(2), [(Fraction(1, 1), Fraction(1))]),
            (Fraction(1), [(Fraction(1, 3), Fraction(0)), (Fraction(2, 3), Fraction(9))]),
        ]),
        # Recall-heavy instance where pi_W recalls an earlier branch
        (Fraction(20), [
            (Fraction(3), [(Fraction(1, 2), Fraction(0)), (Fraction(1, 2), Fraction(7))]),
            (Fraction(1), [(Fraction(1, 10), Fraction(0)), (Fraction(9, 10), Fraction(100))]),
            (Fraction(2), [(Fraction(1, 4), Fraction(1)), (Fraction(3, 4), Fraction(30))]),
        ]),
    ]

    # Add 20 deterministic pseudorandom instances (exact rational LCG)
    seed = 20261231
    for _ in range(20):
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        m_br = 2 + (seed % 3)  # 2..4 branches
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        M_val = Fraction(3 + (seed % 25), 2)
        brs = []
        for _b in range(m_br):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            w_val = Fraction(seed % 11, 3)
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            k_out = 2 + (seed % 2)
            weights_p = []
            ys = []
            cur_y = Fraction(0)
            for _o in range(k_out):
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                weights_p.append(1 + (seed % 7))
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                cur_y += Fraction(seed % 9, 2)
                ys.append(cur_y)
            tot_wp = sum(weights_p)
            dist = [(Fraction(wp, tot_wp), yv) for wp, yv in zip(weights_p, ys)]
            brs.append((w_val, dist))
        t2_instances.append((M_val, brs))

    max_ratio = Fraction(0)
    for idx, (M_val, brs) in enumerate(t2_instances):
        opt_ctp, opt_pb, cost_piW = verify_theorem2_instance(M_val, brs)
        ratio = fdiv(cost_piW, opt_ctp) if opt_ctp > 0 else Fraction(1)
        if ratio > max_ratio:
            max_ratio = ratio
    print(f"  Verified {len(t2_instances)} depth-3 SP-CTP instances (pointwise <= 2*PB and <= 2*OPT); max empirical ratio = {max_ratio} ({max_ratio.numerator * 1000 // max_ratio.denominator} / 1000)")

    # Verify exact closed-form tightness family:
    # k identical branches with w_i = 1, Y_i = 0 w.p. p and Y_i = L_big w.p. 1-p; M = 1/p + eps.
    # For half-cost PB: tau_i = 1/p < M, so pi_W visits all k branches before M.
    # Exact CTP cost of pi_W: sum_{j=0}^{k-1} (1-p)^j [p*1 + (1-p)*2] + (1-p)^k * M
    #   = (2 - p)/p * (1 - (1-p)^k) + (1-p)^k * M.
    # Meanwhile OPT^CTP <= M = 1/p + eps.
    p_tight = Fraction(1, 100)
    k_tight = 600
    M_tight = Fraction(100) + Fraction(1, 1000000)
    q_pow = (1 - p_tight) ** k_tight
    cost_piW_tight = fdiv(2 - p_tight, p_tight) * (1 - q_pow) + q_pow * M_tight
    ratio_tight = fdiv(cost_piW_tight, M_tight)
    assert ratio_tight > Fraction(198, 100) and ratio_tight < Fraction(2)
    print(f"  Tightness family (p=1/100, k=600): Cost(pi_W)/M > 1.98 (exact {ratio_tight.numerator * 10000 // ratio_tight.denominator} / 10000 < 2)")
    print("CHECK 3 PASSED.")
    print("\nALL_CHECKS_PASSED")


if __name__ == "__main__":
    run_all_checks()
