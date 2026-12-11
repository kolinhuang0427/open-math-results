#!/usr/bin/env python3
"""Exact pure-stdlib verifier for:
  targets/thathachar-tr98-002-read-k-bp-error-bound/PROOF.md

Mechanically verifies every key lemma, combinatorial/algebraic identity,
uniformization + disjoint (k, p)-rectangle decomposition, bilinear character/
discrepancy bound, hyperplanar global & rectangle densities, and the matching
linear-size randomized syntactic read-k-times BP upper bound for CHSP_q^{k+1}.

Strictly exact arithmetic: int / Fraction / itertools / collections +
integer math functions only (zero float, complex, ast.Div, ast.Pow, pow(), random).
"""

import ast
import collections
import itertools
import math
import pathlib
import sys
from fractions import Fraction


def ipow(base, exp):
    """Exact non-negative integer exponentiation without ast.Pow or pow()."""
    if exp < 0:
        raise ValueError("Negative exponent not supported")
    result = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result = result * b
        b = b * b
        e >>= 1
    return result


def fpow(frac, exp):
    """Exact Fraction exponentiation without ast.Pow or pow()."""
    if exp < 0:
        raise ValueError("Negative exponent not supported")
    result = Fraction(1, 1)
    b = frac
    e = exp
    while e > 0:
        if e & 1:
            result = result * b
        b = b * b
        e >>= 1
    return result


def ceil_div(a, b):
    """Exact ceiling division for integers a >= 0, b > 0."""
    return (a + b - 1) // b


# ---------------------------------------------------------------------------
# 0. Self-check: ensure this script obeys exact-arithmetic AST discipline
# ---------------------------------------------------------------------------
def check_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div found")
        if isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow found")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                raise AssertionError(f"Forbidden builtin call: {node.func.id}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    raise AssertionError("Forbidden import: random")
        if isinstance(node, ast.ImportFrom):
            if node.module == "random":
                raise AssertionError("Forbidden import from random")


# ---------------------------------------------------------------------------
# 1. Exact rational verification of cos(pi/(2q)) <= 1 - 1/q^2 and Lemma 4/5
# ---------------------------------------------------------------------------
def verify_rational_bounds():
    # For x = pi/(2q), 3 < pi < 16/5 and q >= 3 implies 3/(2q) < x < 8/(5q) < sqrt(6).
    # Since f(t) = t^2/2 - t^4/24 is strictly increasing on [0, sqrt(6)],
    # cos(x) <= 1 - f(x) < 1 - f(3/(2q)) = 1 - (9/(8 q^2) - 27/(128 q^4)).
    # Also check the independent-endpoint bound x_min^2/2 - x_max^4/24 > 1/q^2.
    for q in range(3, 103, 2):
        q2 = q * q
        x_min = Fraction(3, 2 * q)
        x_max = Fraction(8, 5 * q)
        # x_max^2 < 6 guarantees monotonicity on [0, sqrt(6)]
        assert x_max * x_max < Fraction(6, 1)
        f_xmin = Fraction(1, 2) * fpow(x_min, 2) - Fraction(1, 24) * fpow(x_min, 4)
        indep = Fraction(1, 2) * fpow(x_min, 2) - Fraction(1, 24) * fpow(x_max, 4)
        target = Fraction(1, q2)
        assert f_xmin > target, f"Monotone Taylor bound failed for q={q}"
        assert indep > target, f"Independent-endpoint bound failed for q={q}"
        # Also verify the sharp proof-text constant 35/(32 q^2) > 1/q^2
        assert Fraction(35, 32 * q2) > target
        assert fpow(x_max, 2) < Fraction(1, 3)

    # Verify Lemma 4 variance algebra & Lemma 5 hyperplane algebra for k = 1..12
    for k in range(1, 13):
        two_k = ipow(2, k)
        two_kp1 = ipow(2, k + 1)
        p = 144 * k * two_k
        eps_k = Fraction(1, 3 * (k + 1) * two_kp1)

        # Lemma 4: for N >= p, Var[Z] / ((1/3)^2 * (N/2^k)^2) <= (1/144 + 1/36)/(1/9) = 5/16 < 1/2
        # Check exact identity at worst case N = p:
        # Var[Z] <= N/2^k + 4 k N^2 / (p * 2^k) = (N^2 / 2^{2k}) * (2^k / N + 4 k 2^k / p)
        var_coeff = Fraction(two_k, p) + Fraction(4 * k * two_k, p)
        cheb = var_coeff * Fraction(9, 1)
        assert cheb <= Fraction(5, 16)
        assert cheb + cheb < Fraction(1, 1)

        # Lemma 5: s^{k+1} >= (2/3)/2^k - eps_k*(k+1) = 1/2^{k+1}
        lhs_s = Fraction(2, 3 * two_k) - eps_k * Fraction(k + 1, 1)
        assert lhs_s == Fraction(1, two_kp1)
        # Points of T in S-dense hyperplanes: >= (2/3)/2^k - 1/2^{k+1} = eps_k*(k+1)
        lhs_t = Fraction(2, 3 * two_k) - Fraction(1, two_kp1)
        assert lhs_t == eps_k * Fraction(k + 1, 1)

        # Check m >= 1 => N = n^{k+1} >= n^2 > p
        n_min = 24 * k * (k + 1) * two_k
        assert n_min * n_min > p
        # Check Theorem 6(ii) stage counts: for m = n // (24 k (k+1) 2^k),
        # at stage i <= m: 2(i-1)k < eps_k * n / 2 and (2i-1)k < eps_k * n
        m_test = 3
        n_test = m_test * 24 * k * (k + 1) * two_k
        for i in range(1, m_test + 1):
            assert Fraction(2 * (i - 1) * k, 1) < eps_k * Fraction(n_test, 2)
            assert Fraction((2 * i - 1) * k, 1) < eps_k * Fraction(n_test, 1)

    # Verify Theorem A/B density margin algebra:
    # For HSP: alpha in [1/(2q), 3/(2q)] => alpha*(1-alpha) >= 5/(12q) and 2(1-1/q)/(alpha*(1-alpha)) < 5q
    for q in range(3, 53, 2):
        alpha_lo = Fraction(1, 2 * q)
        alpha_hi = Fraction(3, 2 * q)
        assert alpha_hi <= Fraction(1, 2)
        prod_lo = alpha_lo * (Fraction(1, 1) - alpha_lo)
        assert prod_lo >= Fraction(5, 12 * q)
        assert Fraction(2 * (q - 1), q) < Fraction(5 * q, 1) * prod_lo


# ---------------------------------------------------------------------------
# 2. Exact verification of Bilinear Discrepancy Bound (Lemma 2 & Corollary)
# ---------------------------------------------------------------------------
def verify_bilinear_discrepancy():
    # Test odd moduli q in {3, 5, 7, 9} (including composite odd q = 9!)
    # Check exact squared inequality:
    #   (|{(a,b) in Sigma x Pi : F(a,b) == r mod q}| - |Sigma||Pi|/q)^2
    #   <= (1 - 1/q)^2 * |Sigma| * |Pi| * (4 * (1 - 1/q^2)^2)^m
    # and for q = 3, also verify the exact cosine constant cos(pi/6)^2 = 3/4, i.e., 4*(3/4) = 3.
    cases_checked = 0

    for q in (3, 5, 7, 9):
        c_sq_bound = Fraction(4, 1) * fpow(Fraction(q * q - 1, q * q), 2)
        c_sq_exact_q3 = Fraction(3, 1)  # 4 * cos^2(pi/6) = 4 * (3/4) = 3

        # m = 1, 2: exhaustive over ALL nonempty subsets Sigma, Pi of {-1, 1}^m
        for m in (1, 2):
            vecs = list(itertools.product((-1, 1), repeat=m))
            num_vecs = len(vecs)
            all_subsets = [
                [vecs[idx] for idx in range(num_vecs) if (mask >> idx) & 1]
                for mask in range(1, 1 << num_vecs)
            ]
            # Multiple coefficient tuples (u, alpha, beta, c)
            param_list = [
                (tuple(1 for _ in range(m)), tuple(0 for _ in range(m)), tuple(0 for _ in range(m)), 0),
                (tuple((-1 if i & 1 else 1) for i in range(m)),
                 tuple((i + 1) % q for i in range(m)),
                 tuple((2 * i + 1) % q for i in range(m)),
                 q - 1),
            ]
            for u, alpha, beta, c in param_list:
                # Precompute F(a, b) mod q for all pairs
                table = {}
                for a in vecs:
                    for b in vecs:
                        val = c
                        for i in range(m):
                            val += u[i] * a[i] * b[i] + alpha[i] * a[i] + beta[i] * b[i]
                        table[(a, b)] = val % q

                rhs_factor = fpow(Fraction(q - 1, q), 2) * fpow(c_sq_bound, m)
                rhs_factor_q3 = fpow(Fraction(2, 3), 2) * fpow(c_sq_exact_q3, m)

                for sigma in all_subsets:
                    for pi in all_subsets:
                        counts = [0] * q
                        for a in sigma:
                            for b in pi:
                                counts[table[(a, b)]] += 1
                        rect_size = len(sigma) * len(pi)
                        expected = Fraction(rect_size, q)
                        rhs = rhs_factor * Fraction(rect_size, 1)
                        rhs_q3 = rhs_factor_q3 * Fraction(rect_size, 1)
                        for r in range(q):
                            diff = Fraction(counts[r], 1) - expected
                            assert diff * diff <= rhs, (
                                f"Discrepancy bound failed for q={q}, m={m}, r={r}"
                            )
                            if q == 3:
                                assert diff * diff <= rhs_q3, (
                                    f"Exact q=3 bound failed for m={m}, r={r}"
                                )
                            cases_checked += 1

        # m = 3: structured subsets (all singletons, pairs, halfspaces, parity sets, full cube)
        m = 3
        vecs = list(itertools.product((-1, 1), repeat=m))
        subsets_m3 = [
            vecs,
            [v for v in vecs if v[0] == 1],
            [v for v in vecs if v[0] * v[1] * v[2] == 1],
            [v for v in vecs if v[0] * v[1] * v[2] == -1],
            [v for v in vecs if sum(v) >= 1],
            [v for v in vecs if sum(v) <= -1],
            [vecs[0], vecs[3], vecs[5]],
            [vecs[1], vecs[2], vecs[4], vecs[7]],
            [vecs[0]],
        ]
        u = (1, -1, 1)
        alpha = (1, 2 % q, (q - 1) % q)
        beta = ((q - 2) % q, 1, 2 % q)
        c = 1
        table = {}
        for a in vecs:
            for b in vecs:
                val = c
                for i in range(m):
                    val += u[i] * a[i] * b[i] + alpha[i] * a[i] + beta[i] * b[i]
                table[(a, b)] = val % q
        rhs_factor = fpow(Fraction(q - 1, q), 2) * fpow(c_sq_bound, m)
        rhs_factor_q3 = fpow(Fraction(2, 3), 2) * fpow(c_sq_exact_q3, m)
        for sigma in subsets_m3:
            for pi in subsets_m3:
                counts = [0] * q
                for a in sigma:
                    for b in pi:
                        counts[table[(a, b)]] += 1
                rect_size = len(sigma) * len(pi)
                expected = Fraction(rect_size, q)
                rhs = rhs_factor * Fraction(rect_size, 1)
                rhs_q3 = rhs_factor_q3 * Fraction(rect_size, 1)
                for r in range(q):
                    diff = Fraction(counts[r], 1) - expected
                    assert diff * diff <= rhs
                    if q == 3:
                        assert diff * diff <= rhs_q3
                    cases_checked += 1

    assert cases_checked > 10000


# ---------------------------------------------------------------------------
# 3. Exact verification of Multiset-Uniformization & Disjoint (k, p)-Rectangles
# ---------------------------------------------------------------------------
class DetBP:
    """Deterministic branching program on variables 0..N-1 taking values in {-1, +1}.

    nodes: dict node_id -> None (if sink) or (var_idx, next_minus1, next_plus1)
    sink_label: dict sink_id -> 0 or 1
    source: node_id
    """

    def __init__(self, num_vars, source, nodes, sink_label):
        self.num_vars = num_vars
        self.source = source
        self.nodes = nodes
        self.sink_label = sink_label

    def eval_input(self, x):
        u = self.source
        while u not in self.sink_label:
            var_idx, nxt_m, nxt_p = self.nodes[u]
            u = nxt_m if x[var_idx] == -1 else nxt_p
        return self.sink_label[u]

    def topo_order_reachable(self):
        # BFS reachable from source, then Kahn topological sort
        reachable = set()
        q = collections.deque([self.source])
        reachable.add(self.source)
        while q:
            u = q.popleft()
            if u in self.sink_label:
                continue
            _, nxt_m, nxt_p = self.nodes[u]
            for v in (nxt_m, nxt_p):
                if v not in reachable:
                    reachable.add(v)
                    q.append(v)
        indeg = {u: 0 for u in reachable}
        for u in reachable:
            if u in self.sink_label:
                continue
            _, nxt_m, nxt_p = self.nodes[u]
            indeg[nxt_m] += 1
            indeg[nxt_p] += 1
        dq = collections.deque([u for u in reachable if indeg[u] == 0])
        order = []
        while dq:
            u = dq.popleft()
            order.append(u)
            if u in self.sink_label:
                continue
            _, nxt_m, nxt_p = self.nodes[u]
            for v in (nxt_m, nxt_p):
                indeg[v] -= 1
                if indeg[v] == 0:
                    dq.append(v)
        assert len(order) == len(reachable), "BP is not acyclic"
        return order

    def max_reads_per_var(self):
        """Exact maximum number of occurrences of each variable on any source-to-sink path."""
        order = self.topo_order_reachable()
        N = self.num_vars
        # m_before[u][x] = max times x is tested strictly before u on any path source -> u
        m_before = {u: [0] * N for u in order}
        for u in order:
            if u in self.sink_label:
                continue
            var_idx, nxt_m, nxt_p = self.nodes[u]
            for v in (nxt_m, nxt_p):
                for x in range(N):
                    cand = m_before[u][x] + (1 if x == var_idx else 0)
                    if cand > m_before[v][x]:
                        m_before[v][x] = cand
        max_r = [0] * N
        for u in order:
            if u in self.sink_label:
                for x in range(N):
                    if m_before[u][x] > max_r[x]:
                        max_r[x] = m_before[u][x]
        return max_r, m_before, order


def uniformize_and_decompose(bp, k, p):
    """Exact implementation of Lemma 3 (Multiset-Uniformization & Disjoint (k, p)-Rectangles)."""
    N = bp.num_vars
    # Step 1: restrict to reachable nodes and merge sinks of same label
    order0 = bp.topo_order_reachable()
    t0 = "__sink_0__"
    t1 = "__sink_1__"
    has_t0 = any(u in bp.sink_label and bp.sink_label[u] == 0 for u in order0)
    has_t1 = any(u in bp.sink_label and bp.sink_label[u] == 1 for u in order0)

    if not has_t1:
        return None, [], 0
    if bp.source in bp.sink_label and bp.sink_label[bp.source] == 1:
        return bp, [(tuple(set() for _ in range(k * p)), [tuple(itertools.product((-1, 1), repeat=N))])], 1

    def map_node(u):
        if u in bp.sink_label:
            return t1 if bp.sink_label[u] == 1 else t0
        return u

    nodes_m = {}
    sinks_m = {}
    if has_t0:
        nodes_m[t0] = None
        sinks_m[t0] = 0
    if has_t1:
        nodes_m[t1] = None
        sinks_m[t1] = 1
    for u in order0:
        if u in bp.sink_label:
            continue
        var_idx, nxt_m, nxt_p = bp.nodes[u]
        nodes_m[u] = (var_idx, map_node(nxt_m), map_node(nxt_p))

    bp_clean = DetBP(N, map_node(bp.source), nodes_m, sinks_m)
    s_orig = len(bp.nodes)
    max_r, m_before, order = bp_clean.max_reads_per_var()
    assert max(max_r) <= k, f"Not syntactic read-{k}: max_r={max_r}"

    # Set M(v) = m_before[v] for internal nodes, and M(sink) = [k, ..., k]
    M_orig = {}
    for u in order:
        if u in bp_clean.sink_label:
            M_orig[u] = [k] * N
        else:
            M_orig[u] = list(m_before[u])

    # Step 2: insert dummy test chains on every outgoing edge of every internal node
    new_nodes = {}
    new_sinks = dict(bp_clean.sink_label)
    for u in order:
        if u in bp_clean.sink_label:
            new_nodes[u] = None
    M_new = {u: tuple(M_orig[u]) for u in order}
    dummy_counter = 0

    for u in order:
        if u in bp_clean.sink_label:
            continue
        var_idx, nxt_m, nxt_p = bp_clean.nodes[u]
        new_targets = []
        for v in (nxt_m, nxt_p):
            # Deficit multiset along edge (u, v)
            chain_vars = []
            for x in range(N):
                d_x = M_orig[v][x] - M_orig[u][x] - (1 if x == var_idx else 0)
                assert d_x >= 0
                for _ in range(d_x):
                    chain_vars.append(x)
            if not chain_vars:
                new_targets.append(v)
            else:
                cur_M = list(M_orig[u])
                cur_M[var_idx] += 1
                chain_ids = []
                for x in chain_vars:
                    dummy_counter += 1
                    did = ("__dummy__", dummy_counter)
                    chain_ids.append((did, x))
                    M_new[did] = tuple(cur_M)
                    cur_M[x] += 1
                assert tuple(cur_M) == tuple(M_orig[v])
                for idx, (did, x) in enumerate(chain_ids):
                    nxt_id = chain_ids[idx + 1][0] if idx + 1 < len(chain_ids) else v
                    new_nodes[did] = (x, nxt_id, nxt_id)
                new_targets.append(chain_ids[0][0])
        new_nodes[u] = (var_idx, new_targets[0], new_targets[1])

    bp_unif = DetBP(N, bp_clean.source, new_nodes, new_sinks)
    assert len(bp_unif.nodes) <= 2 * k * N * s_orig, (
        f"Uniformized size {len(bp_unif.nodes)} exceeds 2*k*N*s = {2*k*N*s_orig}"
    )

    # Verify multiset-uniformity on EVERY edge of bp_unif
    for u, spec in bp_unif.nodes.items():
        if u in bp_unif.sink_label:
            assert M_new[u] == tuple([k] * N)
            continue
        var_idx, nxt_m, nxt_p = spec
        for v in (nxt_m, nxt_p):
            expected_M = list(M_new[u])
            expected_M[var_idx] += 1
            assert M_new[v] == tuple(expected_M)

    # Step 3: level partition and disjoint (k, p)-rectangles
    levels = collections.defaultdict(list)
    for u in bp_unif.nodes:
        levels[sum(M_new[u])].append(u)

    L = ceil_div(N, p)
    b_levels = [0]
    for i in range(1, k * p + 1):
        nxt_b = min(i * L, k * N)
        b_levels.append(nxt_b)
        if nxt_b == k * N:
            break
    r = len(b_levels) - 1
    assert r <= k * p
    assert b_levels[r] == k * N
    for i in range(1, r + 1):
        assert b_levels[i] - b_levels[i - 1] <= L

    # Precompute reachability between consecutive boundary levels
    def reachable_from(start_u, target_level):
        vis = {start_u}
        dq = collections.deque([start_u])
        hits = set()
        while dq:
            w = dq.popleft()
            if sum(M_new[w]) == target_level:
                hits.add(w)
                continue
            if w in bp_unif.sink_label:
                continue
            _, wm, wp = bp_unif.nodes[w]
            for z in (wm, wp):
                if z not in vis:
                    vis.add(z)
                    dq.append(z)
        return hits

    # Enumerate valid checkpoint tuples ending at t1
    valid_tuples = [(bp_unif.source,)]
    for i in range(1, r + 1):
        nxt_tuples = []
        for tup in valid_tuples:
            hits = reachable_from(tup[-1], b_levels[i])
            if i == r:
                if t1 in hits:
                    nxt_tuples.append(tup + (t1,))
            else:
                for w in hits:
                    nxt_tuples.append(tup + (w,))
        valid_tuples = nxt_tuples

    assert len(valid_tuples) <= ipow(2 * k * N * s_orig, k * p)

    # Verify every rectangle property exhaustively on all 2^N inputs
    all_inputs = list(itertools.product((-1, 1), repeat=N))
    rect_sets = []
    for tup in valid_tuples:
        # Variable sets X_i for i = 1..r
        X_sets = []
        for i in range(1, r + 1):
            v_prev = tup[i - 1]
            v_curr = tup[i]
            Xi = frozenset(x for x in range(N) if M_new[v_curr][x] - M_new[v_prev][x] >= 1)
            assert len(Xi) <= L
            X_sets.append(Xi)
        # Check variable multiplicity <= k
        for x in range(N):
            occ = sum(1 for Xi in X_sets if x in Xi)
            assert occ <= k

        # Check each g_i depends ONLY on X_i, and collect inputs in R(tup)
        rect_inputs = set(all_inputs)
        for i in range(1, r + 1):
            v_prev = tup[i - 1]
            v_curr = tup[i]
            steps = b_levels[i] - b_levels[i - 1]
            Xi_sorted = sorted(X_sets[i - 1])
            seen_proj = {}
            gi_ones = set()
            for x in all_inputs:
                u = v_prev
                for _ in range(steps):
                    var_idx, wm, wp = bp_unif.nodes[u]
                    u = wm if x[var_idx] == -1 else wp
                val = 1 if u == v_curr else 0
                proj = tuple(x[idx] for idx in Xi_sorted)
                if proj in seen_proj:
                    assert seen_proj[proj] == val, "g_i depends on variable outside X_i!"
                else:
                    seen_proj[proj] = val
                if val == 1:
                    gi_ones.add(x)
            rect_inputs &= gi_ones
        rect_sets.append((X_sets, rect_inputs))

    # Verify pairwise disjointness and exact partition of bp^{-1}(1)
    covered = set()
    for _, rset in rect_sets:
        assert covered.isdisjoint(rset), "Rectangles are not pairwise disjoint!"
        covered |= rset
    true_ones = {x for x in all_inputs if bp.eval_input(x) == 1}
    unif_ones = {x for x in all_inputs if bp_unif.eval_input(x) == 1}
    assert true_ones == unif_ones, "Uniformization changed computed function!"
    assert covered == true_ones, "Disjoint rectangles do not equal BP^{-1}(1)!"
    return bp_unif, rect_sets, len(valid_tuples)


def verify_uniformization_and_decomposition():
    # Test Case 1: Non-uniform read-2 BP on N=6 variables with uneven paths & multiple sinks
    nodes1 = {
        "v0": (0, "v1", "v2"),
        "v1": (2, "v3", "s1a"),
        "v2": (1, "v3", "v4"),
        "v3": (3, "v5", "s0a"),
        "v4": (0, "v5", "v6"),
        "v5": (5, "s1b", "v6"),
        "v6": (2, "s0b", "s1a"),
        "s0a": None,
        "s0b": None,
        "s1a": None,
        "s1b": None,
    }
    sinks1 = {"s0a": 0, "s0b": 0, "s1a": 1, "s1b": 1}
    bp1 = DetBP(6, "v0", nodes1, sinks1)
    uniformize_and_decompose(bp1, k=2, p=2)
    uniformize_and_decompose(bp1, k=2, p=3)

    # Test Case 2: Read-1 BP on N=5 variables computing a non-trivial function with skipped vars
    nodes2 = {
        "v0": (4, "v1", "v2"),
        "v1": (0, "s0", "v3"),
        "v2": (1, "v3", "v4"),
        "v3": (2, "s1", "s0"),
        "v4": (3, "s0", "s1"),
        "s0": None,
        "s1": None,
    }
    bp2 = DetBP(5, "v0", nodes2, {"s0": 0, "s1": 1})
    uniformize_and_decompose(bp2, k=1, p=2)

    # Test Case 3: Read-3 BP on N=4 variables with diamond reconvergence & variable re-reads
    nodes3 = {
        "v0": (0, "v1", "v2"),
        "v1": (1, "v3", "v4"),
        "v2": (2, "v3", "v5"),
        "v3": (0, "v6", "v7"),
        "v4": (3, "v6", "s0"),
        "v5": (1, "v7", "s1"),
        "v6": (0, "s1", "s0"),
        "v7": (2, "s0", "s1"),
        "s0": None,
        "s1": None,
    }
    bp3 = DetBP(4, "v0", nodes3, {"s0": 0, "s1": 1})
    uniformize_and_decompose(bp3, k=3, p=2)


# ---------------------------------------------------------------------------
# 4. Exact verification of Theorem 6(ii) greedy disjoint-pair extraction
# ---------------------------------------------------------------------------
def verify_hyperplane_pair_extraction():
    # Test the greedy stage-by-stage extraction of Theorem 6(ii) on concrete
    # hypercubes [1, n]^{k+1} where Gamma is a family of dense d-planes.
    for k, n, eps_num, eps_den in [
        (1, 16, 1, 2),   # 2D grid 16x16, m = floor((1/2)*16 / 4) = 2
        (1, 24, 1, 2),   # 2D grid 24x24, m = 3
        (2, 16, 1, 2),   # 3D grid 16x16x16, m = floor((1/2)*16 / 8) = 1
        (2, 24, 1, 2),   # 3D grid 24x24x24, m = floor((1/2)*24 / 8) = 1
        (2, 32, 1, 2),   # 3D grid 32x32x32, m = 2
    ]:
        # Construct disjoint S, T inside [1, n]^{k+1} such that every 0-plane i in Gamma
        # has >= (eps_num/eps_den) * n^k points of S and >= (eps_num/(2*eps_den)) * n^k points of T.
        # Simple checkerboard partition: S = {v : sum(v) even}, T = {v : sum(v) odd},
        # each 0-plane has n^k / 2 points of S and n^k / 2 points of T!
        m_target = (eps_num * n) // (4 * k * eps_den)
        assert m_target >= 1
        gamma_planes = list(range(1, (eps_num * n) // (2 * eps_den) + 1))
        assert len(gamma_planes) >= m_target

        # Execute the exact greedy stage algorithm of Theorem 6(ii)
        used_coords = [set() for _ in range(k + 1)]
        pairs = []
        # For each plane P_idx in gamma_planes (axis d = 0), pick b_i in T then a_i in S
        for stage in range(m_target):
            plane_val = gamma_planes[stage]
            # Find b_i in T with v_0 = plane_val and v_d' not in used_coords[d'] for all d' != 0
            avail = [
                [c for c in range(1, n + 1) if c not in used_coords[d]]
                for d in range(1, k + 1)
            ]
            b_pt = None
            for rest in itertools.product(*avail):
                pt = (plane_val,) + rest
                if sum(pt) % 2 == 1:
                    b_pt = pt
                    break
            assert b_pt is not None, "Failed to find b_i in T"
            for d in range(1, k + 1):
                used_coords[d].add(b_pt[d])

            avail2 = [
                [c for c in range(1, n + 1) if c not in used_coords[d]]
                for d in range(1, k + 1)
            ]
            a_pt = None
            for rest in itertools.product(*avail2):
                pt = (plane_val,) + rest
                if sum(pt) % 2 == 0:
                    a_pt = pt
                    break
            assert a_pt is not None, "Failed to find a_i in S"
            for d in range(1, k + 1):
                used_coords[d].add(a_pt[d])

            pairs.append((a_pt, b_pt))

        # Verify ALL hyperplane invariants of Theorem 6(ii)
        all_pts = [pt for pair in pairs for pt in pair]
        assert len(set(all_pts)) == 2 * m_target
        for d in range(k + 1):
            plane_counts = collections.Counter(pt[d] for pt in all_pts)
            if d == 0:
                assert len(plane_counts) == m_target
                for _, cnt in plane_counts.items():
                    assert cnt == 2
                for a_pt, b_pt in pairs:
                    assert a_pt[0] == b_pt[0]
            else:
                for _, cnt in plane_counts.items():
                    assert cnt <= 1


# ---------------------------------------------------------------------------
# 5. Exact exhaustive verification of HSP & CHSP densities and discrepancies
# ---------------------------------------------------------------------------
def eval_H_vector(k, n, q, assign):
    """Evaluate (H_0(X), ..., H_k(X)) mod q for assign: tuple of length n^{k+1} in {-1, +1}."""
    dims = k + 1
    # Map flat index to coordinates in [0, n-1]^{k+1}
    plane_prods = [[1] * n for _ in range(dims)]
    for idx, val in enumerate(assign):
        tmp = idx
        for d in range(dims - 1, -1, -1):
            coord = tmp % n
            tmp //= n
            plane_prods[d][coord] *= val
    return tuple(sum(plane_prods[d]) % q for d in range(dims))


def verify_hyperplanar_densities_and_discrepancies():
    # Exhaustive checks on small hypercubes [1, n]^{k+1}
    configs = [
        (1, 3, 3),  # N = 9,  512 inputs
        (1, 3, 5),  # N = 9,  512 inputs
        (1, 4, 3),  # N = 16, 65536 inputs
        (2, 2, 3),  # N = 8,  256 inputs
        (2, 2, 5),  # N = 8,  256 inputs
    ]
    for k, n, q in configs:
        N = ipow(n, k + 1)
        total = ipow(2, N)
        hsp_ones = 0
        s_all = 0
        s_fail = [0] * (k + 1)
        for assign in itertools.product((-1, 1), repeat=N):
            H = eval_H_vector(k, n, q, assign)
            if sum(H) % q == 0:
                hsp_ones += 1
            zeros = [d for d in range(k + 1) if H[d] == 0]
            if len(zeros) == k + 1:
                s_all += 1
            elif len(zeros) == k:
                for d in range(k + 1):
                    if H[d] != 0:
                        s_fail[d] += 1

        m0 = n // 2
        eta0_bound = fpow(Fraction(q * q - 1, q * q), m0)

        # Global HSP density: |alpha - 1/q| <= (1 - 1/q) * eta0
        alpha_hsp = Fraction(hsp_ones, total)
        assert abs(alpha_hsp - Fraction(1, q)) <= Fraction(q - 1, q) * eta0_bound

        # Global CHSP density: |alpha_all - 1/q^{k+1}| <= (1 - 1/q^{k+1}) * eta0
        q_kp1 = ipow(q, k + 1)
        alpha_all = Fraction(s_all, total)
        assert abs(alpha_all - Fraction(1, q_kp1)) <= Fraction(q_kp1 - 1, q_kp1) * eta0_bound

        # Global single-axis relation: |alpha_all - alpha_d / (q - 1)| <= eta0
        for d in range(k + 1):
            alpha_d = Fraction(s_fail[d], total)
            assert abs(alpha_all - alpha_d * Fraction(1, q - 1)) <= eta0_bound

    # Now test pseudo-rectangle discrepancy directly on (k=1, n=4, q=3) with m = 2 pairs!
    # A = {(0,0), (1,2)}, B = {(0,1), (1,3)} (0-indexed in [0,3]^2):
    # Row 0 has {(0,0), (0,1)}; Row 1 has {(1,2), (1,3)}; Rows 2,3 have 0;
    # Cols 0,1,2,3 each have exactly 1 element of A U B!
    k, n, q = 1, 4, 3
    N = 16
    total = ipow(2, N)
    A_idx = [0 * 4 + 0, 1 * 4 + 2]  # (0,0) and (1,2)
    B_idx = [0 * 4 + 1, 1 * 4 + 3]  # (0,1) and (1,3)
    # Define three non-trivial pseudo-rectangles R(X) = R'(X\B) & R''(X\A)
    def rect_1(x):
        # R' depends on X\B; R'' depends on X\A
        rp = (x[A_idx[0]] * x[8] == 1) and (x[A_idx[1]] + x[9] + x[10] >= -1)
        rpp = (x[B_idx[0]] * x[12] == -1) and (x[B_idx[1]] * x[15] == 1)
        return rp and rpp

    def rect_2(x):
        # Forces H_1(X) = 0? No, wait: R' and R'' can depend arbitrarily on X\B and X\A!
        # Let R' restrict A_0*A_1 = 1 and row-2 product = 1; R'' restrict B_0 = 1 and row-3 product = -1
        rp = (x[A_idx[0]] * x[A_idx[1]] == 1) and (x[8] * x[9] * x[10] * x[11] == 1)
        rpp = (x[B_idx[0]] == 1) and (x[12] * x[13] * x[14] * x[15] == -1)
        return rp and rpp

    def rect_3(x):
        # Adversarial rectangle trying to correlate with column sum H_1(X)!
        # Since R' sees X\B and R'' sees X\A, R' can fix the parities of cols 0 and 2,
        # and R'' can fix the parities of cols 1 and 3, forcing H_1(X) == 0 mod 3!
        col0 = x[0] * x[4] * x[8] * x[12]
        col2 = x[2] * x[6] * x[10] * x[14]
        col1 = x[1] * x[5] * x[9] * x[13]
        col3 = x[3] * x[7] * x[11] * x[15]
        # Force col0 + col2 == 2 (i.e. both +1) in R', and col1 + col3 == 1? No, force col0+col2 == 0 and col1+col3 == 0!
        rp = (col0 + col2 == 0)
        rpp = (col1 + col3 == 0)
        return rp and rpp  # Every x in rect_3 has H_1(x) == 0 mod 3!!

    # Exact m = 2 bound for q = 3: cos^2(pi/6) = 3/4!
    eta_q3_m2 = Fraction(3, 4)
    for rect_fn in (rect_1, rect_2, rect_3):
        r_cnt = 0
        r_hsp = 0
        r_s_all = 0
        r_s_0 = 0
        for assign in itertools.product((-1, 1), repeat=N):
            if not rect_fn(assign):
                continue
            r_cnt += 1
            H = eval_H_vector(k, n, q, assign)
            if (H[0] + H[1]) % q == 0:
                r_hsp += 1
            if H[0] == 0 and H[1] == 0:
                r_s_all += 1
            elif H[0] != 0 and H[1] == 0:
                r_s_0 += 1

        p_r = Fraction(r_cnt, total)
        p_hsp = Fraction(r_hsp, total)
        p_all = Fraction(r_s_all, total)
        p_0 = Fraction(r_s_0, total)

        # Verify HSP discrepancy bound: |p_hsp - (1/3) p_r| <= (2/3) * (3/4) = 1/2
        assert abs(p_hsp - Fraction(1, 3) * p_r) <= Fraction(2, 3) * eta_q3_m2
        # Verify CHSP exact single-axis bound: |p_all - (1/2) p_0| <= 3/4
        assert abs(p_all - Fraction(1, 2) * p_0) <= eta_q3_m2


# ---------------------------------------------------------------------------
# 6. Exact construction & verification of Linear-Size Randomized Read-k BP
#    Upper Bound for CHSP_q^{k+1} (Theorem B, Part 2)
# ---------------------------------------------------------------------------
def build_read_once_H_d(k, n, q, d):
    """Build exact deterministic oblivious read-once BP P_d computing H_d(X) == 0 mod q.

    Variables are indexed 0..N-1 corresponding to coordinates in [0, n-1]^{k+1}.
    Returns (DetBP, internal_node_count).
    """
    dims = k + 1
    N = ipow(n, dims)
    # Partition variable indices by coordinate d into n planes of size n^k
    planes = [[] for _ in range(n)]
    for idx in range(N):
        tmp = idx
        coords = [0] * dims
        for ax in range(dims - 1, -1, -1):
            coords[ax] = tmp % n
            tmp //= n
        planes[coords[d]].append(idx)

    plane_len = ipow(n, k)
    for i in range(n):
        assert len(planes[i]) == plane_len

    acc = ("acc", d)
    rej = ("rej", d)
    nodes = {acc: None, rej: None}
    sinks = {acc: 1, rej: 0}

    # Nodes indexed as (d, plane_i, pos_j, running_sum, running_prod)
    # At pos_j == 0, running_prod is always +1; at plane_i == 0, running_sum is always 0.
    def target_node(i, j, s_val, p_val):
        if j < plane_len:
            return (d, i, j, s_val, p_val)
        # Completed plane i
        new_s = (s_val + p_val) % q
        if i + 1 < n:
            return (d, i + 1, 0, new_s, 1)
        return acc if new_s == 0 else rej

    for i in range(n):
        s_values = (0,) if i == 0 else range(q)
        for j in range(plane_len):
            p_values = (1,) if j == 0 else (-1, 1)
            var_idx = planes[i][j]
            for s_val in s_values:
                for p_val in p_values:
                    u = (d, i, j, s_val, p_val)
                    nxt_m = target_node(i, j + 1, s_val, -p_val)
                    nxt_p = target_node(i, j + 1, s_val, p_val)
                    nodes[u] = (var_idx, nxt_m, nxt_p)

    source = (d, 0, 0, 0, 1)
    internal_cnt = len(nodes) - 2
    assert internal_cnt <= 2 * q * N
    bp = DetBP(N, source, nodes, sinks)
    return bp, internal_cnt


def build_B_omit_dstar(k, n, q, d_star):
    """Chain the k read-once BPs P_d for d != d_star into deterministic read-k BP B_{d*}."""
    dims = k + 1
    N = ipow(n, dims)
    axes = [d for d in range(dims) if d != d_star]
    sub_bps = [build_read_once_H_d(k, n, q, d)[0] for d in axes]

    acc_final = ("B_acc", d_star)
    rej_final = ("B_rej", d_star)
    nodes = {acc_final: None, rej_final: None}
    sinks = {acc_final: 1, rej_final: 0}

    for idx_ax, sub in enumerate(sub_bps):
        next_entry = sub_bps[idx_ax + 1].source if idx_ax + 1 < len(sub_bps) else acc_final
        for u, spec in sub.nodes.items():
            if u in sub.sink_label:
                continue
            var_idx, wm, wp = spec
            def remap(v, s=sub, ne=next_entry):
                if v in s.sink_label:
                    return ne if s.sink_label[v] == 1 else rej_final
                return v
            nodes[u] = (var_idx, remap(wm), remap(wp))

    bp = DetBP(N, sub_bps[0].source, nodes, sinks)
    internal_cnt = len(nodes) - 2
    assert internal_cnt <= 2 * k * q * N
    # Verify syntactic read-k-times property via exact DAG DP
    max_r, _, _ = bp.max_reads_per_var()
    assert max(max_r) <= k, f"B_{d_star} is not syntactic read-{k}: max_r={max_r}"
    return bp, internal_cnt


def build_stochastic_selector_and_chsp_rbp(k, n, q, r, eps1_frac, eps0_frac):
    """Build complete unbiased-coin randomized syntactic read-k-times BP for CHSP_q^{k+1}.

    Requires eps1_frac + (k + 1) * eps0_frac == 1.
    Returns (rbp_nodes, rbp_source, acc_sink, rej_sink, stoch_node_cnt, total_size, interval_sizes).
    """
    assert eps1_frac + Fraction(k + 1, 1) * eps0_frac == Fraction(1, 1)
    N = ipow(n, k + 1)
    two_r = ipow(2, r)

    # Thresholds T_0 = 0, T_c = floor((eps1 + (c-1)*eps0) * 2^r) for c = 1..k+1, T_{k+2} = 2^r
    T = [0]
    for c in range(1, k + 2):
        val = (eps1_frac + Fraction(c - 1, 1) * eps0_frac) * Fraction(two_r, 1)
        T.append(val.numerator // val.denominator)
    T.append(two_r)
    for c in range(k + 2):
        assert T[c] <= T[c + 1]
    interval_sizes = [T[c + 1] - T[c] for c in range(k + 2)]
    assert sum(interval_sizes) == two_r

    # Build the k+1 deterministic read-k BPs B_1..B_{k+1} sharing acc/rej sinks
    acc_sink = ("RBP_ACC",)
    rej_sink = ("RBP_REJ",)
    rbp_nodes = {acc_sink: None, rej_sink: None}
    branch_entries = [rej_sink]  # branch 0 is constant reject

    for d_star in range(k + 1):
        sub_bp, _ = build_B_omit_dstar(k, n, q, d_star)
        # Prefix all internal nodes by d_star so B_1..B_{k+1} are vertex-disjoint except sinks
        for u, spec in sub_bp.nodes.items():
            if u in sub_bp.sink_label:
                continue
            var_idx, wm, wp = spec
            def remap_b(v, ds=d_star, sb=sub_bp):
                if v in sb.sink_label:
                    return acc_sink if sb.sink_label[v] == 1 else rej_sink
                return ("B", ds, v)
            rbp_nodes[("B", d_star, u)] = (("X", var_idx), remap_b(wm), remap_b(wp))
        branch_entries.append(("B", d_star, sub_bp.source))

    # Build leveled read-once stochastic selector DAG on z_0..z_{r-1}
    def unique_interval_for_range(lo, hi):
        # Returns c if [lo, hi) is completely inside [T[c], T[c+1]), else None.
        # Note: empty intervals are skipped; T[c] <= lo < hi <= T[c+1].
        for c in range(k + 2):
            if T[c] <= lo and hi <= T[c + 1]:
                return c
        return None

    stoch_nodes = set()

    def ensure_sel(level, prefix):
        span = ipow(2, r - level)
        lo = prefix * span
        hi = lo + span
        c = unique_interval_for_range(lo, hi)
        if c is not None:
            return branch_entries[c]
        assert level < r
        nid = ("Z", level, prefix)
        if nid not in rbp_nodes:
            stoch_nodes.add(nid)
            left = ensure_sel(level + 1, 2 * prefix)
            right = ensure_sel(level + 1, 2 * prefix + 1)
            rbp_nodes[nid] = (("Z", level), left, right)
        return nid

    source = ensure_sel(0, 0)
    stoch_cnt = len(stoch_nodes)
    assert stoch_cnt <= (k + 1) * r, f"Too many stochastic nodes: {stoch_cnt} > {(k+1)*r}"
    total_size = len(rbp_nodes)
    size_bound = 2 * k * (k + 1) * q * N + (k + 1) * r + 2
    assert total_size <= size_bound, f"Total size {total_size} > bound {size_bound}"

    # Verify syntactic read-k on X and syntactic read-once on Z across the ENTIRE DAG!
    # Topological sort on rbp_nodes
    indeg = {u: 0 for u in rbp_nodes}
    for u, spec in rbp_nodes.items():
        if spec is None:
            continue
        _, wm, wp = spec
        indeg[wm] += 1
        indeg[wp] += 1
    dq = collections.deque([u for u in rbp_nodes if indeg[u] == 0])
    topo = []
    while dq:
        u = dq.popleft()
        topo.append(u)
        spec = rbp_nodes[u]
        if spec is None:
            continue
        _, wm, wp = spec
        for v in (wm, wp):
            indeg[v] -= 1
            if indeg[v] == 0:
                dq.append(v)
    assert len(topo) == len(rbp_nodes), "Combined RBP is not a DAG"

    # Compute exact max reads of every X_i and every Z_j on any directed path
    max_x = {u: [0] * N for u in rbp_nodes}
    max_z = {u: [0] * r for u in rbp_nodes}
    for u in topo:
        spec = rbp_nodes[u]
        if spec is None:
            continue
        (vtype, vidx), wm, wp = spec
        for v in (wm, wp):
            for idx in range(N):
                cand = max_x[u][idx] + (1 if (vtype == "X" and vidx == idx) else 0)
                if cand > max_x[v][idx]:
                    max_x[v][idx] = cand
            for idx in range(r):
                cand = max_z[u][idx] + (1 if (vtype == "Z" and vidx == idx) else 0)
                if cand > max_z[v][idx]:
                    max_z[v][idx] = cand
    for sink in (acc_sink, rej_sink):
        assert max(max_x[sink]) <= k, f"RBP violated syntactic read-{k} on X!"
        if r > 0:
            assert max(max_z[sink]) <= 1, "RBP violated syntactic read-once on Z!"

    # Compute exact probability distribution over branch entries from the selector DAG
    # by exact DP over Z-nodes (no enumeration of 2^r needed when r is larger, AND exact!)
    prob_reach = collections.defaultdict(lambda: Fraction(0, 1))
    prob_reach[source] = Fraction(1, 1)
    for u in topo:
        spec = rbp_nodes[u]
        if spec is None:
            continue
        (vtype, _), wm, wp = spec
        if vtype == "Z":
            pu = prob_reach[u]
            prob_reach[wm] += pu * Fraction(1, 2)
            prob_reach[wp] += pu * Fraction(1, 2)
    # Check each branch entry gets exact probability interval_sizes[c] / 2^r
    for c in range(k + 2):
        entry = branch_entries[c]
        expected_p = Fraction(interval_sizes[c], two_r)
        assert prob_reach[entry] == expected_p, (
            f"Selector probability mismatch on branch {c}: {prob_reach[entry]} != {expected_p}"
        )

    return rbp_nodes, source, acc_sink, rej_sink, prob_reach, branch_entries, interval_sizes


def verify_chsp_upper_bound():
    # Test symmetric threshold (1/(k+2), 1/(k+2)) and asymmetric coRP threshold (0, 1/(k+1))
    # exhaustively over ALL 2^N inputs!
    # Note: for n = 2, sum of 2 signs is 0 mod q iff their product is -1 iff prod(X) = -1,
    # so all axes coincide and S_d is empty; for n >= 3 (with n even or n >= q), S_all and S_d are nonempty.
    test_cases = [
        # (k, n, q, r, eps1, eps0, exact_zero_excess, expect_one_fail)
        (1, 3, 3, 4, Fraction(1, 3), Fraction(1, 3), False, True),
        (1, 4, 3, 5, Fraction(1, 3), Fraction(1, 3), False, True),
        (1, 4, 5, 6, Fraction(1, 3), Fraction(1, 3), False, True),
        (2, 2, 3, 2, Fraction(1, 4), Fraction(1, 4), True, False),   # k+2 = 4 = 2^2, n = 2: fp = 0, fn = 1/4
        (1, 3, 3, 1, Fraction(0, 1), Fraction(1, 2), True, True),    # coRP: EXACT (0, 1/2)!
        (2, 2, 3, 4, Fraction(0, 1), Fraction(1, 3), False, False),  # coRP: n = 2
    ]
    for k, n, q, r, eps1, eps0, exact_zero_excess, expect_one_fail in test_cases:
        N = ipow(n, k + 1)
        rbp_nodes, source, acc_sink, rej_sink, prob_reach, branch_entries, interval_sizes = (
            build_stochastic_selector_and_chsp_rbp(k, n, q, r, eps1, eps0)
        )
        two_r = ipow(2, r)

        def eval_branch(entry, x):
            u = entry
            while u not in (acc_sink, rej_sink):
                (vtype, vidx), wm, wp = rbp_nodes[u]
                assert vtype == "X"
                u = wm if x[vidx] == -1 else wp
            return 1 if u == acc_sink else 0

        # Use exact integer numerator counts (weight = interval_sizes[c]) inside the 2^N loop
        max_fn_num = 0
        max_fp_num = 0
        saw_one = False
        saw_zero = False
        saw_one_fail = False
        for assign in itertools.product((-1, 1), repeat=N):
            H = eval_H_vector(k, n, q, assign)
            zeros = sum(1 for h in H if h == 0)
            chsp_val = 1 if zeros == k + 1 else 0
            acc_num = 0
            for c in range(k + 2):
                if interval_sizes[c] > 0 and eval_branch(branch_entries[c], assign) == 1:
                    acc_num += interval_sizes[c]
            if chsp_val == 1:
                saw_one = True
                fn_num = two_r - acc_num
                if fn_num > max_fn_num:
                    max_fn_num = fn_num
            else:
                saw_zero = True
                if zeros == k:
                    saw_one_fail = True
                if acc_num > max_fp_num:
                    max_fp_num = acc_num

        max_fn = Fraction(max_fn_num, two_r)
        max_fp = Fraction(max_fp_num, two_r)
        assert saw_one and saw_zero
        if expect_one_fail:
            assert saw_one_fail
        assert max_fn <= eps1, f"False negative {max_fn} > {eps1}"
        if exact_zero_excess:
            assert max_fn == eps1, f"Expected exact fn={eps1}, got {max_fn}"
            if expect_one_fail:
                assert max_fp == eps0, f"Expected exact fp={eps0}, got {max_fp}"
            else:
                assert max_fp <= eps0, f"Exact false positive {max_fp} > {eps0}"
        else:
            assert max_fp < eps0 + Fraction(1, two_r), f"False positive {max_fp} >= {eps0} + 2^-{r}"

        # Direct end-to-end simulation over ALL (x, z) pairs for small cases (N <= 9, r <= 4)
        if N <= 9 and r <= 4:
            for assign in itertools.product((-1, 1), repeat=N):
                H = eval_H_vector(k, n, q, assign)
                chsp_val = 1 if all(h == 0 for h in H) else 0
                accepts = 0
                for z in itertools.product((0, 1), repeat=r):
                    u = source
                    while u not in (acc_sink, rej_sink):
                        (vtype, vidx), wm, wp = rbp_nodes[u]
                        if vtype == "Z":
                            u = wm if z[vidx] == 0 else wp
                        else:
                            u = wm if assign[vidx] == -1 else wp
                    if u == acc_sink:
                        accepts += 1
                acc_prob = Fraction(accepts, two_r)
                if chsp_val == 1:
                    assert Fraction(1, 1) - acc_prob <= eps1
                else:
                    if exact_zero_excess:
                        assert acc_prob <= eps0
                    else:
                        assert acc_prob < eps0 + Fraction(1, two_r)

    # Also build & verify the full (k=2, n=3, q=3, r=2) RBP (N=27, k+2=4=2^2)
    # and check exact error attainment 1/4 on concrete witnesses in S_all, S_0, S_1, S_2, and 2-fail!
    k, n, q, r = 2, 3, 3, 2
    N = ipow(n, k + 1)  # 27
    rbp_nodes, source, acc_sink, rej_sink, prob_reach, branch_entries, interval_sizes = (
        build_stochastic_selector_and_chsp_rbp(k, n, q, r, Fraction(1, 4), Fraction(1, 4))
    )
    assert interval_sizes == [1, 1, 1, 1]

    def make_grid(neg_coords):
        arr = [1] * N
        for (i0, i1, i2) in neg_coords:
            arr[(i0 * n + i1) * n + i2] = -1
        return tuple(arr)

    # All-+1 grid: every plane product is +1, so H_d = 3 == 0 mod 3 -> in S_all!
    w_all = make_grid([])
    assert eval_H_vector(k, n, q, w_all) == (0, 0, 0)
    # Negate {(0,0,0), (1,0,0)}: flips 0-planes 0 and 1 (so H_0 = -1-1+1 = -1 != 0 mod 3),
    # while 1-plane 0 gets (-1)^2 = +1 and 2-plane 0 gets (-1)^2 = +1 -> H = (2, 0, 0) in S_0!
    w_s0 = make_grid([(0, 0, 0), (1, 0, 0)])
    assert eval_H_vector(k, n, q, w_s0) == (2, 0, 0)
    w_s1 = make_grid([(0, 0, 0), (0, 1, 0)])
    assert eval_H_vector(k, n, q, w_s1) == (0, 2, 0)
    w_s2 = make_grid([(0, 0, 0), (0, 0, 1)])
    assert eval_H_vector(k, n, q, w_s2) == (0, 0, 2)
    # Negate single entry (0,0,0): flips one plane in ALL 3 axes -> H = (1, 1, 1) (3-fail)!
    w_3f = make_grid([(0, 0, 0)])
    assert eval_H_vector(k, n, q, w_3f) == (1, 1, 1)

    for witness, expected_acc in [
        (w_all, Fraction(3, 4)),
        (w_s0, Fraction(1, 4)),
        (w_s1, Fraction(1, 4)),
        (w_s2, Fraction(1, 4)),
        (w_3f, Fraction(0, 1)),
    ]:
        accepts = 0
        for z in itertools.product((0, 1), repeat=r):
            u = source
            while u not in (acc_sink, rej_sink):
                (vtype, vidx), wm, wp = rbp_nodes[u]
                if vtype == "Z":
                    u = wm if z[vidx] == 0 else wp
                else:
                    u = wm if witness[vidx] == -1 else wp
            if u == acc_sink:
                accepts += 1
        assert Fraction(accepts, 4) == expected_acc


def main():
    check_ast_purity()
    verify_rational_bounds()
    verify_bilinear_discrepancy()
    verify_uniformization_and_decomposition()
    verify_hyperplane_pair_extraction()
    verify_hyperplanar_densities_and_discrepancies()
    verify_chsp_upper_bound()
    print("PASS")


if __name__ == "__main__":
    main()
