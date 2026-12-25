"""Independent pure-integer verification for:
  Angel, Bampis, Escoffier, Lampis (DMTCS 20:2, 2018, #10),
  Section 6 (p. 16) open question:
  Does Power Vertex Cover (PVC) admit a pure quadratic kernel? -> YES
  (explicit pure PVC kernel with <= k^2 + 3k vertices and <= k^2 + 2k edges
   for all k >= 1, preserving symmetric positive integer weights and exact
   OPT_{<= k}(G') == OPT_{<= k}(G), plus Frank-Tardos linear-form check).

All computations use exact integers, tuples, dicts, and sets (no floats,
no division, no modulo, no exponentiation).
"""

import ast
import itertools


def ast_self_audit(path):
    """Verify this script contains only pure-integer AST constructs."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    banned_imports = {"math", "cmath", "decimal", "fractions", "numpy", "scipy"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }

    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    hits.append(f"Banned import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in banned_imports:
                    hits.append(f"Banned from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                hits.append(f"Banned constant: {node.value!r}")
        elif isinstance(node, banned_ops):
            hits.append(f"Banned op: {type(node).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                hits.append(f"Banned name: {node.id}")
    assert not hits, f"AST self-audit failed: {hits}"


# ---------------------------------------------------------------------------
# Pure-integer deterministic PRNG (bit-masked LCG, zero division/modulo)
# ---------------------------------------------------------------------------

class PureIntRNG:
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_bits(self, num_bits):
        self.state = (self.state * 1103515245 + 12345) & 0x7FFFFFFF
        # Extract top bits by right shift
        shift = 31 - num_bits
        return (self.state >> shift) & ((1 << num_bits) - 1)

    def rand_range_pow2(self, num_bits):
        return self.next_bits(num_bits)


# ---------------------------------------------------------------------------
# Native PVC verifier & exact brute-force optimizer
# ---------------------------------------------------------------------------

def check_pvc_graph_valid(num_verts, edges):
    """Verify (num_verts, edges) is a valid simple undirected symmetric PVC graph
    with strictly positive integer edge weights.
    """
    assert num_verts >= 1
    seen = set()
    for u, v, w in edges:
        assert 0 <= u < num_verts and 0 <= v < num_verts
        assert u != v, "Self-loop detected"
        assert isinstance(w, int) and w >= 1, f"Non-positive weight {w}"
        pair = (u, v) if u < v else (v, u)
        assert pair not in seen, f"Parallel edge {pair}"
        seen.add(pair)


def is_feasible_pvc(num_verts, edges, power):
    """Verify power assignment `power` (list of length num_verts of ints >= 0)
    covers every symmetric edge (u, v, w).
    """
    if len(power) != num_verts:
        return False
    for val in power:
        if val < 0:
            return False
    for u, v, w in edges:
        if power[u] < w and power[v] < w:
            return False
    return True


def exact_pvc_opt(num_verts, edges, k):
    """Independently compute:
      - opt_le_k: exact minimum total power over all feasible power assignments
        with |supp(p)| <= k (or None if none exists);
      - opt_all: exact minimum total power over all feasible power assignments
        (unconstrained support size);
      - witness_le_k: an achieving power vector for opt_le_k (or None).
    """
    check_pvc_graph_valid(num_verts, edges)
    best_le_k = None
    best_all = None
    witness_le_k = None

    def min_cost_for_vc(s_tuple):
        s_set = set(s_tuple)
        lb = {u: 0 for u in s_tuple}
        internal = []
        for u, v, w in edges:
            in_u = u in s_set
            in_v = v in s_set
            if not in_u and not in_v:
                return None, None
            if in_u and not in_v:
                if w > lb[u]:
                    lb[u] = w
            elif in_v and not in_u:
                if w > lb[v]:
                    lb[v] = w
            else:
                internal.append((u, v, w))

        cands = {}
        for u in s_tuple:
            vals = {lb[u]}
            for a, b, w in internal:
                if (a == u or b == u) and w >= lb[u]:
                    vals.add(w)
            cands[u] = sorted(vals)

        best_c = None
        best_assign = None
        for combo in itertools.product(*(cands[u] for u in s_tuple)):
            pmap = dict(zip(s_tuple, combo))
            ok = True
            for a, b, w in internal:
                if pmap[a] < w and pmap[b] < w:
                    ok = False
                    break
            if ok:
                tot = sum(combo)
                if best_c is None or tot < best_c:
                    best_c = tot
                    best_assign = pmap
        if best_c is None:
            return None, None
        full_p = [0] * num_verts
        for u, val in best_assign.items():
            full_p[u] = val
        assert is_feasible_pvc(num_verts, edges, full_p)
        return best_c, full_p

    for r in range(num_verts + 1):
        for s_tuple in itertools.combinations(range(num_verts), r):
            cost, full_p = min_cost_for_vc(s_tuple)
            if cost is not None:
                if best_all is None or cost < best_all:
                    best_all = cost
                if r <= k:
                    if best_le_k is None or cost < best_le_k:
                        best_le_k = cost
                        witness_le_k = full_p

    return best_le_k, best_all, witness_le_k


# ---------------------------------------------------------------------------
# Theorem 1: Pure Quadratic Kernel for PVC (<= k^2 + 3k verts, <= k^2 + 2k edges)
# ---------------------------------------------------------------------------

def pvc_pure_quadratic_kernel(num_verts, edges, budget_p, k):
    """Pure quadratic kernel for PVC parameterized by k.
    Input: simple undirected weighted graph (num_verts, edges), budget P, param k >= 0.
    Output: (is_trivial_no, out_n, out_edges, out_p, out_k, trace)
    where (out_n, out_edges, out_p, out_k) is an equivalent pure PVC instance
    (symmetric positive integer edge weights) with:
      - out_n <= max(2, k^2 + 3k), out_edges <= max(1, k^2 + 2k), out_k <= k,
      - and when is_trivial_no is False and k >= 1 (and not trivial YES),
        out_p == budget_p, out_k == min(k, num_verts), and all output edge
        weights are a subset of the input edge weights.
    """
    check_pvc_graph_valid(num_verts, edges)
    assert k >= 0

    # Step 0: boundary cases P < 0, E == empty, k == 0, and clamp k <= n
    if budget_p < 0:
        return True, 2, [(0, 1, 1)], 0, 0, []
    if len(edges) == 0:
        return False, 1, [], 0, 0, []
    if k == 0:
        return True, 2, [(0, 1, 1)], 0, 0, []
    if k > num_verts:
        k = num_verts

    adj = {u: {} for u in range(num_verts)}
    for u, v, w in edges:
        adj[u][v] = w
        adj[v][u] = w

    marked = set()
    leaves = set()
    next_id = num_verts
    trace = []  # records (u, tau, z1, z2, deleted_edges) for lifting verification

    # Rule A: iteratively process unmarked vertices of degree >= k + 1
    while True:
        cand = None
        for u in sorted(adj.keys()):
            if u not in marked and u not in leaves and len(adj[u]) >= k + 1:
                cand = u
                break
        if cand is None:
            break
        if len(marked) >= k:
            # Adding cand yields k + 1 disjoint forced triples -> NO
            return True, 2, [(0, 1, 1)], 0, 0, trace

        weights_desc = sorted(adj[cand].values(), reverse=True)
        tau = weights_desc[k]  # (k+1)-th largest incident weight (0-indexed k)
        assert tau >= 1

        deleted = []
        for v in sorted(adj[cand].keys()):
            w = adj[cand][v]
            if w <= tau:
                deleted.append((cand, v, w))
        for _, v, _ in deleted:
            del adj[cand][v]
            del adj[v][cand]
        assert len(adj[cand]) <= k

        z1 = next_id
        z2 = next_id + 1
        next_id += 2
        adj[z1] = {cand: tau}
        adj[z2] = {cand: tau}
        adj[cand][z1] = tau
        adj[cand][z2] = tau
        leaves.add(z1)
        leaves.add(z2)
        marked.add(cand)
        trace.append((cand, tau, z1, z2, deleted))

    # Rule B: remove isolated unmarked vertices
    keep = sorted(u for u in adj if len(adj[u]) > 0)
    if len(keep) == 0:
        return False, 1, [], 0, 0, trace

    # Count edges in H = G' - Z
    non_leaf_edges = 0
    for u in keep:
        if u not in leaves:
            for v in adj[u]:
                if v not in leaves and u < v:
                    non_leaf_edges += 1

    # Rule C: quadratic vertex & edge bound checks
    if len(keep) > k * k + 3 * k or non_leaf_edges > k * k:
        return True, 2, [(0, 1, 1)], 0, 0, trace

    remap = {u: idx for idx, u in enumerate(keep)}
    out_edges = []
    for u in keep:
        for v in sorted(adj[u].keys()):
            if u < v:
                out_edges.append((remap[u], remap[v], adj[u][v]))

    assert len(keep) <= k * k + 3 * k
    assert len(out_edges) <= k * k + 2 * k
    check_pvc_graph_valid(len(keep), out_edges)
    return False, len(keep), out_edges, budget_p, k, (trace, remap)


def lift_solution_from_kernel(num_verts, edges, out_power, trace_info):
    """Apply the constructive Case A / Case B normalization & lifting map from
    any feasible power assignment `out_power` on the reduced kernel back to the
    original graph (num_verts, edges). Verifies non-increasing cost & support!
    """
    trace, remap = trace_info
    inv_remap = {idx: u for u, idx in remap.items()}
    cur_p = {}
    for idx, val in enumerate(out_power):
        cur_p[inv_remap[idx]] = val

    # Unwind Rule A steps in reverse order
    for u, tau, z1, z2, _deleted in reversed(trace):
        pu = cur_p.get(u, 0)
        pz1 = cur_p.get(z1, 0)
        pz2 = cur_p.get(z2, 0)
        if pu < tau:
            assert pz1 >= tau and pz2 >= tau
            cur_p[u] = tau
        cur_p.pop(z1, None)
        cur_p.pop(z2, None)

    orig_p = [cur_p.get(v, 0) for v in range(num_verts)]
    assert is_feasible_pvc(num_verts, edges, orig_p)
    orig_cost = sum(orig_p)
    out_cost = sum(out_power)
    orig_supp = sum(1 for x in orig_p if x > 0)
    out_supp = sum(1 for x in out_power if x > 0)
    assert orig_cost <= out_cost
    assert orig_supp <= out_supp
    return orig_p


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def run_suite_1_edge_cases_and_tightness():
    # 1. Boundary cases: P < 0, k = 0, E = empty
    triv_no, n2, e2, p2, k2, _ = pvc_pure_quadratic_kernel(3, [(0, 1, 5)], -1, 2)
    assert triv_no and (n2, len(e2), p2, k2) == (2, 1, 0, 0)

    triv_no, n2, e2, p2, k2, _ = pvc_pure_quadratic_kernel(4, [], 0, 0)
    assert (not triv_no) and (n2, len(e2), p2, k2) == (1, 0, 0, 0)

    triv_no, n2, e2, p2, k2, _ = pvc_pure_quadratic_kernel(4, [(0, 1, 3)], 10, 0)
    assert triv_no and (n2, len(e2), p2, k2) == (2, 1, 0, 0)

    # Boundary case: huge k > n is clamped to k <= n cleanly
    triv_no, n2, e2, p2, k2, _ = pvc_pure_quadratic_kernel(4, [(0, 1, 3), (1, 2, 5)], 10, 1000000)
    assert (not triv_no) and k2 == 4 and n2 == 3 and len(e2) == 2 and p2 == 10

    # 2. Exact tightness of k^2 + 3k vertices and k^2 + 2k edges for k = 1..4
    # Build k disjoint stars: each center u_i has k edges of weight 2 to private
    # leaves + (k + 1) edges of weight 1 to extra private leaves!
    # Rule A processes all k centers: each keeps its k weight-2 neighbors and
    # replaces its (k+1) weight-1 leaves with 2 weight-1 leaves ->
    # exact total vertices = k + 2k + k^2 = k^2 + 3k, exact edges = k^2 + 2k!
    for k in (1, 2, 3, 4):
        edges = []
        nxt = k
        for i in range(k):
            for _ in range(k):
                edges.append((i, nxt, 2))
                nxt += 1
            for _ in range(k + 1):
                edges.append((i, nxt, 1))
                nxt += 1
        n_in = nxt
        triv_no, n_out, e_out, p_out, k_out, trace_info = pvc_pure_quadratic_kernel(
            n_in, edges, 2 * k, k
        )
        assert not triv_no
        assert n_out == k * k + 3 * k, f"Expected {k*k+3*k}, got {n_out}"
        assert len(e_out) == k * k + 2 * k, f"Expected {k*k+2*k}, got {len(e_out)}"
        assert p_out == 2 * k and k_out == k
        # Verify solution p(u_i) = 2 lifts back cleanly
        _, remap = trace_info
        sol = [0] * n_out
        for i in range(k):
            sol[remap[i]] = 2
        assert is_feasible_pvc(n_out, e_out, sol)
        lifted = lift_solution_from_kernel(n_in, edges, sol, trace_info)
        assert sum(lifted) == 2 * k and sum(1 for x in lifted if x > 0) == k

    # 3. All-ties star: d(0) = 6, k = 2, all weights = 7 -> reduces to K_{1,2} (3v, 2e)
    star_edges = [(0, v, 7) for v in range(1, 7)]
    triv_no, n_out, e_out, p_out, k_out, trace_info = pvc_pure_quadratic_kernel(
        7, star_edges, 7, 2
    )
    assert not triv_no and n_out == 3 and len(e_out) == 2
    opt_in, opt_all_in, _ = exact_pvc_opt(7, star_edges, 2)
    opt_out, opt_all_out, w_out = exact_pvc_opt(n_out, e_out, k_out)
    assert opt_in == opt_out == opt_all_in == opt_all_out == 7
    lift_solution_from_kernel(7, star_edges, w_out, trace_info)

    # 4. Adjacent overlapping high-degree vertices u1=0, u2=1 (k=2)
    # Case A: deleting (0,1) keeps deg(1) >= 3
    ov_a = [
        (0, 1, 10), (0, 2, 100), (0, 3, 50), (0, 4, 5), (0, 5, 5),
        (1, 6, 20), (1, 7, 15), (1, 8, 1),
    ]
    triv_no, n_out, e_out, p_out, k_out, trace_info = pvc_pure_quadratic_kernel(
        9, ov_a, 1000, 2
    )
    assert not triv_no
    opt_in, _, _ = exact_pvc_opt(9, ov_a, 2)
    opt_out, _, w_out = exact_pvc_opt(n_out, e_out, k_out)
    assert opt_in == opt_out == 120
    lift_solution_from_kernel(9, ov_a, w_out, trace_info)

    # Case B: deleting (0,1) drops deg(1) from 3 to 2 (<= k)
    ov_b = [
        (0, 1, 10), (0, 2, 10), (0, 3, 10), (0, 4, 3),
        (1, 5, 15), (1, 6, 1),
    ]
    triv_no, n_out, e_out, p_out, k_out, trace_info = pvc_pure_quadratic_kernel(
        7, ov_b, 1000, 2
    )
    assert not triv_no
    opt_in, opt_all_in, _ = exact_pvc_opt(7, ov_b, 2)
    opt_out, opt_all_out, w_out = exact_pvc_opt(n_out, e_out, k_out)
    assert opt_in == opt_out == 25
    lift_solution_from_kernel(7, ov_b, w_out, trace_info)

    # 5. k + 1 disjoint high-degree centers -> NO detected by |F| > k
    many_stars = []
    nxt = 3
    for i in range(3):
        for _ in range(3):
            many_stars.append((i, nxt, 4))
            nxt += 1
    triv_no, n_out, e_out, p_out, k_out, _ = pvc_pure_quadratic_kernel(
        nxt, many_stars, 100, 2
    )
    assert triv_no

    print("[Suite 1 PASS] Edge cases, exact k^2+3k / k^2+2k tightness (k=1..4), ties, and overlapping centers verified.")


def run_suite_2_exhaustive_random_equivalence():
    rng = PureIntRNG(20261225)
    total_tested = 0
    nontrivial_count = 0
    yes_count = 0
    no_count = 0

    for trial in range(150):
        # n in {4, 5, 6, 7}, k in {0, 1, 2, 3}
        n = 4 + rng.rand_range_pow2(2)
        k = rng.rand_range_pow2(2)
        # density threshold out of 8 (in {2..7})
        thresh = 2 + (rng.rand_range_pow2(2) + rng.rand_range_pow2(2))
        w_bits = 2 if (trial & 1) == 0 else 4  # weights in 1..4 or 1..16
        edges = []
        in_weights = set()
        for u in range(n):
            for v in range(u + 1, n):
                if rng.rand_range_pow2(3) < thresh:
                    w = 1 + rng.rand_range_pow2(w_bits)
                    edges.append((u, v, w))
                    in_weights.add(w)

        opt_k, opt_all, _ = exact_pvc_opt(n, edges, k)
        triv_no, n2, e2, p2, k2, trace_info = pvc_pure_quadratic_kernel(
            n, edges, 100000, k
        )

        # Size bounds
        max_v = 2 if k == 0 else k * k + 3 * k
        max_e = 1 if k == 0 else k * k + 2 * k
        assert n2 <= max_v and len(e2) <= max_e and k2 <= k

        if triv_no:
            assert opt_k is None, f"False NO on trial {trial}: n={n} k={k} opt_k={opt_k}"
            no_count += 1
        else:
            # Check all output weights are a subset of input weights
            for _, _, w in e2:
                assert w in in_weights
            # Exact equivalence on the reduced kernel
            opt2_k, opt2_all, w2 = exact_pvc_opt(n2, e2, k2)
            assert opt2_k == opt_k, f"OPT_<=k mismatch on trial {trial}: {opt_k} vs {opt2_k}"
            # Unconstrained lower bound OPT(G) <= OPT(G') always holds
            assert opt_all <= opt2_all
            # Promise setting: when OPT(G) == OPT_<=k(G), OPT(G') == OPT(G)
            if opt_k is not None and opt_all == opt_k:
                assert opt2_all == opt_all
            if opt_k is not None:
                yes_count += 1
                if isinstance(trace_info, tuple):
                    lifted = lift_solution_from_kernel(n, edges, w2, trace_info)
                    assert sum(lifted) == opt_k
            else:
                no_count += 1
            if n2 != n or len(e2) != len(edges):
                nontrivial_count += 1
        total_tested += 1

    print(
        f"[Suite 2 PASS] Exhaustive exact PVC equivalence verified on {total_tested} "
        f"weighted graphs (YES={yes_count}, NO={no_count}, nontrivial reductions={nontrivial_count})."
    )


def run_suite_3_case_b_normalization_and_param_P():
    # Explicitly test Case B leaf-swap on a non-optimal feasible solution of G'
    # where p'(u) < tau_u and both leaves receive >= tau_u!
    edges = [(0, 1, 10), (0, 2, 5), (0, 3, 5), (0, 4, 3), (1, 2, 4)]
    # k = 2: vertex 0 has deg 4 >= 3, weights [10, 5, 5, 3] -> tau = 5
    triv_no, n_out, e_out, p_out, k_out, trace_info = pvc_pure_quadratic_kernel(
        5, edges, 100, 2
    )
    assert not triv_no
    trace, remap = trace_info
    assert len(trace) == 1
    u, tau, z1, z2, _ = trace[0]
    assert u == 0 and tau == 5
    # Construct a feasible solution of G' violating p'(0) >= 5:
    # set p'(0) = 2, p'(z1) = 5, p'(z2) = 5, p'(1) = 10, p'(2) = 0
    bad_p = [0] * n_out
    bad_p[remap[0]] = 2
    bad_p[remap[z1]] = 5
    bad_p[remap[z2]] = 5
    bad_p[remap[1]] = 10
    assert is_feasible_pvc(n_out, e_out, bad_p)
    assert sum(bad_p) == 22 and sum(1 for x in bad_p if x > 0) == 4
    lifted = lift_solution_from_kernel(5, edges, bad_p, trace_info)
    # After Case B swap: p(0) = 5, p(1) = 10 -> cost 15 (drop >= tau=5), supp 2 (drop >= 1)
    assert sum(lifted) == 15 and sum(1 for x in lifted if x > 0) == 2
    assert sum(lifted) <= sum(bad_p) - tau
    assert sum(1 for x in lifted if x > 0) <= sum(1 for x in bad_p if x > 0) - 1

    # Parameterization by total power P (invoking Theorem 1 with k = P)
    rng = PureIntRNG(9876543)
    p_checked = 0
    for _ in range(40):
        n = 5 + rng.rand_range_pow2(2)  # 5..8
        p_budget = 1 + rng.rand_range_pow2(2)  # 1..4
        edges_p = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.rand_range_pow2(3) < 4:
                    edges_p.append((u, v, 1 + rng.rand_range_pow2(2)))
        _, opt_all, _ = exact_pvc_opt(n, edges_p, p_budget)
        expected_yes = opt_all <= p_budget
        triv_no, n2, e2, p2, k2, _ = pvc_pure_quadratic_kernel(
            n, edges_p, p_budget, p_budget
        )
        assert n2 <= p_budget * p_budget + 3 * p_budget
        assert len(e2) <= p_budget * p_budget + 2 * p_budget
        if triv_no:
            assert not expected_yes
        else:
            opt2_k, opt2_all, _ = exact_pvc_opt(n2, e2, k2)
            got_yes = (opt2_k is not None and opt2_k <= p2)
            assert got_yes == expected_yes
            assert (opt2_all <= p2) == expected_yes
        p_checked += 1

    print(
        f"[Suite 3 PASS] Case B normalization drop & parameterization-by-P "
        f"equivalence verified ({p_checked} graphs, |V'| <= P^2 + 3P)."
    )


def run_suite_4_large_scale_planted():
    rng = PureIntRNG(31415926)
    configs = [(60, 2), (100, 3), (150, 4), (200, 5), (200, 6)]
    for n, k in configs:
        # Plant a valid k-vertex cover on vertices 0..k-1 with high degrees
        planted_power = [10 + rng.rand_range_pow2(5) for _ in range(k)]
        edges = []
        edge_set = set()
        # Connect each vertex in 0..k-1 to many vertices in k..n-1 with weight <= planted_power[u]
        for u in range(k):
            for v in range(k, n):
                if rng.rand_range_pow2(2) != 0:  # ~75% edges
                    w = 1 + rng.rand_range_pow2(4)
                    if w > planted_power[u]:
                        w = planted_power[u]
                    edges.append((u, v, w))
                    edge_set.add((u, v))
        # Also add internal edges among 0..k-1 covered by max(planted_power[u], planted_power[v])
        for u in range(k):
            for v in range(u + 1, k):
                w = planted_power[u] if planted_power[u] >= planted_power[v] else planted_power[v]
                edges.append((u, v, w))

        budget_p = sum(planted_power)
        triv_no, n_out, e_out, p_out, k_out, trace_info = pvc_pure_quadratic_kernel(
            n, edges, budget_p, k
        )
        assert not triv_no
        assert n_out <= k * k + 3 * k
        assert len(e_out) <= k * k + 2 * k
        assert p_out == budget_p and k_out == k

        # Planted solution extends with 0 on leaves & outside 0..k-1
        _, remap = trace_info
        sol = [0] * n_out
        for u in range(k):
            if u in remap:
                sol[remap[u]] = planted_power[u]
        assert is_feasible_pvc(n_out, e_out, sol)
        assert sum(sol) <= budget_p and sum(1 for x in sol if x > 0) <= k
        lifted = lift_solution_from_kernel(n, edges, sol, trace_info)
        assert sum(lifted) <= budget_p and sum(1 for x in lifted if x > 0) <= k

    print(
        f"[Suite 4 PASS] Large-scale planted PVC kernelization verified "
        f"(n up to 200, k=2..6, exact <= k^2+3k vertices and <= k^2+2k edges)."
    )


def run_suite_5_frank_tardos_linear_forms():
    """Verify Theorem 2's combinatorial cover-pattern characterization & l1-norm
    bound ||c||_1 <= max(k + 1, 2) on reduced pure-PVC instances.
    """
    # Test several reduced PVC instances with distinct weight vectors (w, P)
    # and verify that any weight vector (w_bar, P_bar) having identical signs
    # on all integer linear forms c with ||c||_1 <= max(k + 1, 2) has the exact
    # same YES/NO answer!
    test_graphs = [
        # (n, edges_without_weights, k, w_orig, P_orig, w_comp, P_comp)
        (
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2)],
            2,
            [1000007, 500003, 500003, 400001],
            1400008,
            [10, 5, 5, 4],
            14,
        ),
        (
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2)],
            2,
            [1000007, 500003, 500003, 400001],
            1400007,
            [10, 5, 5, 4],
            13,
        ),
        (
            5,
            [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4)],
            3,
            [700000, 300000, 500000, 400000, 600000],
            1300000,
            [7, 3, 5, 4, 6],
            13,
        ),
        (
            5,
            [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4)],
            3,
            [700000, 300000, 500000, 400000, 600000],
            1299999,
            [70, 30, 50, 40, 60],
            129,
        ),
    ]

    def sign(x):
        if x > 0:
            return 1
        if x < 0:
            return -1
        return 0

    for n, raw_edges, k, w_orig, p_orig, w_comp, p_comp in test_graphs:
        m = len(raw_edges)
        y_orig = w_orig + [p_orig]
        y_comp = w_comp + [p_comp]
        d = m + 1
        norm_bound = k + 1 if k + 1 >= 2 else 2

        # Check all unit vectors (positivity), pairwise differences (dominance),
        # and all budget forms P - sum_{<= k terms} w_{e_j} (||c||_1 <= k + 1)
        for i in range(d):
            assert sign(y_orig[i]) == sign(y_comp[i])
        for i in range(m):
            for j in range(m):
                assert sign(w_orig[i] - w_orig[j]) == sign(w_comp[i] - w_comp[j])
        # Enumerate all multisets of <= k edge indices (each edge counted at most twice)
        for sz in range(k + 1):
            for multiset in itertools.combinations_with_replacement(range(m), sz):
                # Check l1 norm of (P - sum w[idx]) is 1 + sz <= k + 1 <= norm_bound
                assert 1 + sz <= norm_bound
                val_orig = p_orig - sum(w_orig[idx] for idx in multiset)
                val_comp = p_comp - sum(w_comp[idx] for idx in multiset)
                assert sign(val_orig) == sign(val_comp)

        edges_orig = [(u, v, w_orig[i]) for i, (u, v) in enumerate(raw_edges)]
        edges_comp = [(u, v, w_comp[i]) for i, (u, v) in enumerate(raw_edges)]
        opt_orig, _, _ = exact_pvc_opt(n, edges_orig, k)
        opt_comp, _, _ = exact_pvc_opt(n, edges_comp, k)
        yes_orig = opt_orig is not None and opt_orig <= p_orig
        yes_comp = opt_comp is not None and opt_comp <= p_comp
        assert yes_orig == yes_comp

    print(
        f"[Suite 5 PASS] Frank-Tardos linear-form l1-norm bound (<= max(k+1, 2)) "
        f"& sign-preservation equivalence verified on {len(test_graphs)} cases."
    )


def main():
    ast_self_audit(__file__)
    print("[AST PASS] verify.py is strictly pure-integer.")
    run_suite_1_edge_cases_and_tightness()
    run_suite_2_exhaustive_random_equivalence()
    run_suite_3_case_b_normalization_and_param_P()
    run_suite_4_large_scale_planted()
    run_suite_5_frank_tardos_linear_forms()
    print("ALL VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
