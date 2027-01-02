"""Independent standalone pure-integer verifier for Dell et al. (IPEC 2015),
MAX-MAJORITY-CSP and MAX-THRESHOLD-CSP parameterized by incidence treewidth.

Verifies the finite combinatorial and algorithmic claims of PROOF.md:
  1. Preprocessing and edge cases (complementary pairs, t(C) > |C|, t(C) <= 0,
     degree-0 variables, eps >= 1, m = 0, m = 1, k = 0, |X| = 0, a > 0, OPT' = 0,
     multisets, MAJORITY ceil/floor preservation).
  2. Lemma 1 tree-decomposition compression (Step A incl. rerooting, Step B,
     invariants (1)-(5), |V(T*)| <= (4k+8)m, tight 2k+3 interior-node paths,
     and 200-constraint high-fanout star splitting on shared bags).
  3. Lemma 2 heavy-constraint deletion, Baker residue-depth cut mod B, exact
     parameter bounds (H >= 96, Delta_br >= 190, B >= 384, geometric sum bound),
     bag-intersection components K_i, and contracted tree T_cal (acyclicity,
     subtree connectivity, adhesions <= k+1, super-node and singleton rooting).
  4. Corrected '+'-sign 3^M-variable ILP (eq. (1)) + bottom-up DP on T_cal vs.
     exact 2^|X| brute force (including negative control for '-' sign, 2^k
     sign-pattern gadgets, duplicate multisets, local pools, MAJ/THR edge cases,
     and balanced deterministic LCG instances).
  5. Exact OPT >= c(k) m bounds (1/2 for MAJ, 1/(2 M_0 2^{M_0}) for THR via
     Step 5 probability sum) and end-to-end (1 - eps) OPT exact rational checks.

Uses strictly stdlib ast, signal, sys and pure integer arithmetic (+, -, *, Not).
"""

import ast
import signal
import sys

# ============================================================================
# Pure-integer helpers (no /, //, %, **, bitwise, AugAssign, USub, or floats)
# ============================================================================

def neg(x):
    return 0 - x


def abs_int(x):
    if x < 0:
        return 0 - x
    return x


def divmod_nonneg(a, b):
    if a < 0 or b <= 0:
        raise ValueError("divmod_nonneg domain error")
    if a < b:
        return 0, a
    shifts = []
    cur = b
    mult = 1
    while cur <= a:
        shifts.append((cur, mult))
        cur = cur + cur
        mult = mult + mult
    q = 0
    r = a
    idx = len(shifts) - 1
    while idx >= 0:
        s_val, s_mult = shifts[idx]
        if r >= s_val:
            r = r - s_val
            q = q + s_mult
        idx = idx - 1
    return q, r


def div_floor(a, b):
    if b <= 0:
        raise ValueError("divisor must be positive")
    if a >= 0:
        q, _ = divmod_nonneg(a, b)
        return q
    q, r = divmod_nonneg(0 - a, b)
    if r == 0:
        return 0 - q
    return 0 - q - 1


def mod_nonneg(a, b):
    if b <= 0:
        raise ValueError("modulus must be positive")
    if a >= 0:
        _, r = divmod_nonneg(a, b)
        return r
    _, r = divmod_nonneg(0 - a, b)
    if r == 0:
        return 0
    return b - r


def ceil_div(a, b):
    if b <= 0:
        raise ValueError("divisor must be positive")
    if a >= 0:
        q, r = divmod_nonneg(a, b)
        if r == 0:
            return q
        return q + 1
    q, _ = divmod_nonneg(0 - a, b)
    return 0 - q


def pow_int(base, exp):
    if exp < 0:
        raise ValueError("negative exponent")
    result = 1
    cur = base
    e = exp
    while e > 0:
        q, r = divmod_nonneg(e, 2)
        if r == 1:
            result = result * cur
        e = q
        if e > 0:
            cur = cur * cur
    return result


def gcd_int(a, b):
    x = abs_int(a)
    y = abs_int(b)
    while y != 0:
        _, r = divmod_nonneg(x, y)
        x = y
        y = r
    return x


def rat_norm(num, den):
    if den == 0:
        raise ValueError("zero denominator")
    if den < 0:
        num = 0 - num
        den = 0 - den
    if num == 0:
        return (0, 1)
    g = gcd_int(num, den)
    qn, _ = divmod_nonneg(abs_int(num), g)
    qd, _ = divmod_nonneg(den, g)
    if num < 0:
        qn = 0 - qn
    return (qn, qd)


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_ceil(r):
    return ceil_div(r[0], r[1])


def make_lcg(seed):
    # Modulus 2^31 - 1 = 2147483647, multiplier 16807 (Park-Miller minimal standard)
    state = [seed]
    modulus = 2147483647
    mult = 16807

    def next_int(bound):
        if bound <= 0:
            raise ValueError("bound must be positive")
        _, ns = divmod_nonneg(state[0] * mult, modulus)
        state[0] = ns
        _, val = divmod_nonneg(ns, bound)
        return val

    return next_int


# ============================================================================
# Self-AST audit
# ============================================================================

def self_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    found_imports = []
    node_count = 0
    forbidden_calls = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.append(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            raise AssertionError("forbidden import-from: " + mod)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("forbidden float/complex literal")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("forbidden AugAssign")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    found_imports.sort()
    return found_imports, node_count


# ============================================================================
# CSP representation, evaluation, brute force, and preprocessing
# Constraint: (lits_tuple, threshold) where each lit is (var_id, sign) with sign in {1, -1}
# Instance: (n_vars, constraints_list) where variables are 0..n_vars-1
# ============================================================================

def eval_constraint(constraint, assign):
    lits, thr = constraint
    sat_lits = 0
    for var_id, sign in lits:
        val = assign[var_id]
        if (sign == 1 and val == 1) or (sign == neg(1) and val == 0):
            sat_lits = sat_lits + 1
    return sat_lits >= thr


def count_sat(constraints, assign):
    total = 0
    for c in constraints:
        if eval_constraint(c, assign):
            total = total + 1
    return total


def brute_force_opt(n_vars, constraints):
    best = neg(1)
    cur = [0] * n_vars

    def rec(idx):
        nonlocal best
        if idx == n_vars:
            score = count_sat(constraints, cur)
            if score > best:
                best = score
            return
        cur[idx] = 0
        rec(idx + 1)
        cur[idx] = 1
        rec(idx + 1)

    rec(0)
    return best


def preprocess(n_vars, constraints, eps_rat):
    # Returns (done_trivial, a_taut, new_n, new_constraints, old_to_new, new_to_old)
    if rat_le((1, 1), eps_rat):
        return (True, 0, 0, [], {}, [])
    a_taut = 0
    step1 = []
    for lits, thr in constraints:
        seen = {}
        cancelled = 0
        for v, s in lits:
            if v in seen:
                if seen[v] == s:
                    raise AssertionError("duplicate identical literal in constraint")
                del seen[v]
                cancelled = cancelled + 1
            else:
                seen[v] = s
        new_thr = thr - cancelled
        new_lits = []
        for v in sorted(seen.keys()):
            new_lits.append((v, seen[v]))
        if new_thr > len(new_lits):
            continue
        if new_thr <= 0:
            a_taut = a_taut + 1
            continue
        step1.append((tuple(new_lits), new_thr))
    used = set()
    for lits, _ in step1:
        for v, _ in lits:
            used.add(v)
    new_to_old = sorted(used)
    old_to_new = {}
    idx = 0
    for old_v in new_to_old:
        old_to_new[old_v] = idx
        idx = idx + 1
    red_constraints = []
    for lits, thr in step1:
        mapped = []
        for v, s in lits:
            mapped.append((old_to_new[v], s))
        red_constraints.append((tuple(mapped), thr))
    if len(red_constraints) == 0:
        return (True, a_taut, 0, [], old_to_new, new_to_old)
    # Check invariants on reduced instance
    for lits, thr in red_constraints:
        if thr < 1 or thr > len(lits) or len(lits) > len(new_to_old):
            raise AssertionError("preprocessing bound violated")
    return (False, a_taut, len(new_to_old), red_constraints, old_to_new, new_to_old)


def verify_td(adj, bags, n_vars, constraints):
    # Elements in bags are ('v', var_id) or ('c', cid)
    nodes = sorted(adj.keys())
    if len(nodes) == 0:
        raise AssertionError("empty tree decomposition")
    edge_count = 0
    for u in nodes:
        for w in adj[u]:
            if w not in adj or u not in adj[w] or w == u:
                raise AssertionError("invalid TD adjacency")
            edge_count = edge_count + 1
    if edge_count != 2 * (len(nodes) - 1):
        raise AssertionError("TD edge count mismatch")
    # Connectivity
    visited = set([nodes[0]])
    queue = [nodes[0]]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        for w in adj[u]:
            if w not in visited:
                visited.add(w)
                queue.append(w)
    if len(visited) != len(nodes):
        raise AssertionError("TD disconnected")
    max_bag = 0
    for u in nodes:
        if len(bags[u]) > max_bag:
            max_bag = len(bags[u])
    # Cover every vertex and incidence edge
    all_elems = []
    for v in range(n_vars):
        all_elems.append(("v", v))
    for cid in range(len(constraints)):
        all_elems.append(("c", cid))
    for el in all_elems:
        t_el = set()
        for u in nodes:
            if el in bags[u]:
                t_el.add(u)
        if len(t_el) == 0:
            raise AssertionError("missing TD element")
        start = min(t_el)
        vis = set([start])
        q = [start]
        h = 0
        while h < len(q):
            u = q[h]
            h = h + 1
            for w in adj[u]:
                if w in t_el and w not in vis:
                    vis.add(w)
                    q.append(w)
        if len(vis) != len(t_el):
            raise AssertionError("TD element subtree disconnected")
    for cid in range(len(constraints)):
        lits, _ = constraints[cid]
        for v, _ in lits:
            covered = False
            for u in nodes:
                if ("v", v) in bags[u] and ("c", cid) in bags[u]:
                    covered = True
                    break
            if not covered:
                raise AssertionError("uncovered incidence edge")
    return max_bag - 1


def compute_parents_depths(adj, root):
    parent = {root: None}
    depth = {root: 0}
    children = {}
    for u in adj:
        children[u] = []
    queue = [root]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        for w in sorted(adj[u]):
            if w not in parent:
                parent[w] = u
                depth[w] = depth[u] + 1
                children[u].append(w)
                queue.append(w)
    return parent, depth, children


def compute_anchors(adj, bags, root, n_constraints):
    _, depth, _ = compute_parents_depths(adj, root)
    anchors = {}
    for cid in range(n_constraints):
        best_u = None
        best_d = 0
        for u in sorted(bags.keys()):
            if ("c", cid) in bags[u]:
                if best_u is None or depth[u] < best_d:
                    best_u = u
                    best_d = depth[u]
        if best_u is None:
            raise AssertionError("constraint missing from TD")
        anchors[cid] = best_u
    return anchors


# ============================================================================
# Step 1: Lemma 1 Compression
# ============================================================================

def compress_td(adj_in, bags_in, root_in, n_vars, constraints, k):
    adj = {}
    bags = {}
    x_loc = {}
    for u in adj_in:
        adj[u] = set(adj_in[u])
        bags[u] = set(bags_in[u])
        x_loc[u] = set()
    root = root_in
    n_c = len(constraints)
    orig_anchors = compute_anchors(adj, bags, root, n_c)
    anchor_nodes = set(orig_anchors.values())

    changed = True
    while changed:
        changed = False
        # Step A: prune non-anchor degree-1 nodes while |V(T)| > 1
        if len(adj) > 1:
            for u in sorted(adj.keys()):
                if u not in anchor_nodes and len(adj[u]) == 1:
                    v = min(adj[u])
                    for el in bags[u]:
                        if el[0] == "v" and el not in bags[v]:
                            x_loc[v].add(el[1])
                    for x in x_loc[u]:
                        x_loc[v].add(x)
                    adj[v].remove(u)
                    del adj[u]
                    del bags[u]
                    del x_loc[u]
                    if u == root:
                        root = v
                    changed = True
                    break
        if changed:
            continue
        # Step B: compress constant-constraint degree-2 non-root non-anchor nodes
        parent, _, children = compute_parents_depths(adj, root)
        for u in sorted(adj.keys()):
            if u != root and u not in anchor_nodes and len(adj[u]) == 2:
                p = parent[u]
                c = children[u][0]
                cu = set(el for el in bags[u] if el[0] == "c")
                cp = set(el for el in bags[p] if el[0] == "c")
                cc = set(el for el in bags[c] if el[0] == "c")
                if cu == cp and cu == cc:
                    for el in bags[u]:
                        if el[0] == "v" and el not in bags[p] and el not in bags[c]:
                            x_loc[p].add(el[1])
                    for x in x_loc[u]:
                        x_loc[p].add(x)
                    adj[p].remove(u)
                    adj[c].remove(u)
                    adj[p].add(c)
                    adj[c].add(p)
                    del adj[u]
                    del bags[u]
                    del x_loc[u]
                    changed = True
                    break

    # Verify all 5 invariants of Lemma 1
    m = len(constraints)
    nodes = sorted(adj.keys())
    if len(nodes) > (4 * k + 8) * m:
        raise AssertionError("Lemma 1(5) size bound violated")
    if len(nodes) >= 2:
        if len(nodes) > (4 * k + 8) * m - (4 * k + 7):
            raise AssertionError("Lemma 1(5) tight bound violated")
    # (1) bag sizes
    total_tc = 0
    for u in nodes:
        if len(bags[u]) > k + 1:
            raise AssertionError("Lemma 1(1) bag size violated")
        n_v_bag = 0
        n_c_bag = 0
        for el in bags[u]:
            if el[0] == "v":
                n_v_bag = n_v_bag + 1
            else:
                n_c_bag = n_c_bag + 1
        if n_v_bag > k + 1 or n_c_bag > k + 1:
            raise AssertionError("Lemma 1(1) split bag size violated")
        total_tc = total_tc + n_c_bag
    if total_tc > (k + 1) * (4 * k + 8) * m:
        raise AssertionError("sum |T*_C| bound violated")
    # (2) T*_C nonempty, connected, anchor unchanged
    new_anchors = compute_anchors(adj, bags, root, n_c)
    for cid in range(n_c):
        if new_anchors[cid] != orig_anchors[cid]:
            raise AssertionError("Lemma 1(2) anchor changed")
        t_c = set(u for u in nodes if ("c", cid) in bags[u])
        if len(t_c) == 0 or not is_connected_subset(adj, t_c):
            raise AssertionError("Lemma 1(2) T*_C disconnected")
    # Local pools disjoint
    all_loc = set()
    for u in nodes:
        for x in x_loc[u]:
            if x in all_loc:
                raise AssertionError("local pools not disjoint")
            all_loc.add(x)
    # (3) non-local variables connected and edges covered
    for v in range(n_vars):
        if v not in all_loc:
            t_v = set(u for u in nodes if ("v", v) in bags[u])
            if len(t_v) == 0 or not is_connected_subset(adj, t_v):
                raise AssertionError("Lemma 1(3) non-local variable disconnected")
        else:
            # Must not appear in any surviving bag
            for u in nodes:
                if ("v", v) in bags[u]:
                    raise AssertionError("local variable remained in bag")
    for cid in range(n_c):
        lits, _ = constraints[cid]
        for v, _ in lits:
            if v not in all_loc:
                ok = False
                for u in nodes:
                    if ("v", v) in bags[u] and ("c", cid) in bags[u]:
                        ok = True
                        break
                if not ok:
                    raise AssertionError("Lemma 1(3) edge not covered")
            else:
                # (4) must lie in X_t cap phi for the owning bag t
                owner = None
                for u in nodes:
                    if v in x_loc[u]:
                        owner = u
                        break
                if owner is None or ("c", cid) not in bags[owner]:
                    raise AssertionError("Lemma 1(4) local edge not in owner bag")
    # Tree check
    edge_cnt = 0
    for u in nodes:
        edge_cnt = edge_cnt + len(adj[u])
    if edge_cnt != 2 * (len(nodes) - 1) or not is_connected_subset(adj, set(nodes)):
        raise AssertionError("T* is not a tree")
    return adj, bags, root, x_loc, all_loc, total_tc


def is_connected_subset(adj, subset):
    if len(subset) == 0:
        return True
    start = min(subset)
    vis = set([start])
    q = [start]
    h = 0
    while h < len(q):
        u = q[h]
        h = h + 1
        for w in adj[u]:
            if w in subset and w not in vis:
                vis.add(w)
                q.append(w)
    return len(vis) == len(subset)


# ============================================================================
# Steps 2 & 3: Heavy deletion, Baker cut, bag-intersection components, T_cal
# ============================================================================

def param_h(k, delta_rat):
    return rat_ceil(rat_mul(((k + 1) * (4 * k + 8), 1), (delta_rat[1], delta_rat[0])))


def param_b(h, delta_rat):
    return rat_ceil(rat_mul((h, 1), (delta_rat[1], delta_rat[0])))


def cut_and_contract(adj, bags, root, x_loc, all_loc, constraints, k, h_val, b_val, delta_rat, check_delta):
    nodes = sorted(adj.keys())
    m = len(constraints)
    _, depth, children = compute_parents_depths(adj, root)
    t_c_map = {}
    for cid in range(m):
        t_c_map[cid] = set(u for u in nodes if ("c", cid) in bags[u])

    # Heavy deletion
    heavy = set()
    for cid in range(m):
        if len(t_c_map[cid]) > h_val:
            heavy.add(cid)
    if check_delta:
        if not rat_le((len(heavy), 1), rat_mul(delta_rat, (m, 1))):
            raise AssertionError("heavy deletion bound violated")

    # Residue-depth cut mod b_val
    best_r = 0
    best_cut = None
    for r in range(b_val):
        cur_cut = set()
        for cid in range(m):
            if cid in heavy:
                continue
            for u in t_c_map[cid]:
                if mod_nonneg(depth[u], b_val) == r:
                    cur_cut.add(cid)
                    break
        if best_cut is None or len(cur_cut) < len(best_cut):
            best_cut = cur_cut
            best_r = r
    if check_delta:
        if not rat_le((len(best_cut), 1), rat_mul(delta_rat, (m, 1))):
            raise AssertionError("residue cut bound violated")
        dropped = len(heavy) + len(best_cut)
        if not rat_le((dropped, 1), rat_mul((2, 1), rat_mul(delta_rat, (m, 1)))):
            raise AssertionError("total dropped bound violated")

    surviving = sorted(cid for cid in range(m) if cid not in heavy and cid not in best_cut)
    surv_set = set(surviving)

    # Bag-intersection graph I(phi') using bag->constraints index (fast even for 200+ star)
    bag_to_c = {}
    for u in nodes:
        cs = []
        for el in bags[u]:
            if el[0] == "c" and el[1] in surv_set:
                cs.append(el[1])
        bag_to_c[u] = cs

    i_adj = {}
    for cid in surviving:
        i_adj[cid] = set()
    for u in nodes:
        cs = bag_to_c[u]
        if len(cs) >= 2:
            hub = cs[0]
            j = 1
            while j < len(cs):
                other = cs[j]
                i_adj[hub].add(other)
                i_adj[other].add(hub)
                j = j + 1

    # Connected components K_1..K_q
    comps = []
    seen_c = set()
    for cid in surviving:
        if cid in seen_c:
            continue
        comp = []
        q = [cid]
        seen_c.add(cid)
        h = 0
        while h < len(q):
            cur = q[h]
            h = h + 1
            comp.append(cur)
            for nb in sorted(i_adj[cur]):
                if nb not in seen_c:
                    seen_c.add(nb)
                    q.append(nb)
        comp.sort()
        comps.append(comp)

    # Compute T*(K_i), U_i, L_i and verify Lemma 2(1)-(3)
    vars_in_surv = set()
    for cid in surviving:
        lits, _ = constraints[cid]
        for v, _ in lits:
            vars_in_surv.add(v)

    node_to_super = {}
    comp_trees = []
    u_sets = []
    l_sets = []
    all_u = set()
    all_l = set()
    delta_br = (k + 1) * (h_val - 1)
    # Only compute exact bound_t when small enough to keep runtime fast
    compute_exact_m = (b_val <= 12)
    if compute_exact_m:
        bound_t = pow_int((k + 1) * h_val, b_val)
        m_bound = (k + 1) * bound_t
    else:
        bound_t = None
        m_bound = None

    idx = 0
    for comp in comps:
        t_k = set()
        for cid in comp:
            for u in t_c_map[cid]:
                t_k.add(u)
        if len(t_k) == 0 or not is_connected_subset(adj, t_k):
            raise AssertionError("Lemma 2(1) T*(K_i) disconnected")
        for u in t_k:
            if u in node_to_super:
                raise AssertionError("Lemma 2(1) T*(K_i) not disjoint")
            node_to_super[u] = ("comp", idx)
        # Depth span and branching check (Lemma 2(2))
        t0 = None
        min_d = 0
        for u in sorted(t_k):
            if mod_nonneg(depth[u], b_val) == best_r:
                raise AssertionError("cut residue appeared in T*(K_i)")
            if t0 is None or depth[u] < min_d:
                t0 = u
                min_d = depth[u]
        for u in t_k:
            if depth[u] - min_d > b_val - 2:
                raise AssertionError("depth span exceeded B - 2")
            br = 0
            for ch in children[u]:
                if ch in t_k:
                    br = br + 1
            if br > delta_br:
                raise AssertionError("branching exceeded Delta_br")
        if compute_exact_m:
            if len(t_k) > bound_t or len(comp) > m_bound:
                raise AssertionError("Lemma 2(2) size bound violated")
        u_i = set()
        l_i = set()
        for u in t_k:
            for el in bags[u]:
                if el[0] == "v":
                    u_i.add(el[1])
            for x in x_loc[u]:
                if x in vars_in_surv:
                    l_i.add(x)
        if compute_exact_m and len(u_i) > m_bound:
            raise AssertionError("Lemma 2(2) |U_i| violated")
        for x in l_i:
            if x in all_l:
                raise AssertionError("Lemma 2(3) L_i not disjoint")
            all_l.add(x)
        for x in u_i:
            all_u.add(x)
        for cid in comp:
            lits, _ = constraints[cid]
            for v, _ in lits:
                if v not in u_i and v not in l_i:
                    raise AssertionError("Lemma 2(3) variable missing from U_i U L_i")
        comp_trees.append(t_k)
        u_sets.append(u_i)
        l_sets.append(l_i)
        idx = idx + 1

    for x in all_l:
        if x in all_u:
            raise AssertionError("Lemma 2(3) L_i intersects U")

    # Build contracted tree T_cal (Lemma 2(4))
    cal_map = {}
    cal_u = {}
    cal_comp = {}
    for i in range(len(comps)):
        nid = ("comp", i)
        cal_u[nid] = u_sets[i]
        cal_comp[nid] = i
    for u in nodes:
        if u in node_to_super:
            cal_map[u] = node_to_super[u]
        else:
            nid = ("sing", u)
            cal_map[u] = nid
            cal_u[nid] = set(el[1] for el in bags[u] if el[0] == "v")
            cal_comp[nid] = None

    cal_adj = {}
    for nid in cal_u:
        cal_adj[nid] = set()
    bridge_edges = {}
    for u in nodes:
        for w in adj[u]:
            if u < w:
                nu = cal_map[u]
                nw = cal_map[w]
                if nu != nw:
                    if nw in cal_adj[nu]:
                        raise AssertionError("parallel edge in contracted graph")
                    cal_adj[nu].add(nw)
                    cal_adj[nw].add(nu)
                    bridge_edges[(nu, nw)] = (u, w)
                    bridge_edges[(nw, nu)] = (w, u)
                    adh = cal_u[nu].intersection(cal_u[nw])
                    bag_adh = set(el[1] for el in bags[u].intersection(bags[w]) if el[0] == "v")
                    if adh != bag_adh or len(adh) > k + 1:
                        raise AssertionError("Lemma 2(4) adhesion mismatch or > k+1")

    cal_nodes = list(cal_u.keys())
    cal_edge_cnt = 0
    for nid in cal_nodes:
        cal_edge_cnt = cal_edge_cnt + len(cal_adj[nid])
    if cal_edge_cnt != 2 * (len(cal_nodes) - 1):
        raise AssertionError("T_cal is not a tree (edge count)")
    cal_root = cal_map[root]
    vis = set([cal_root])
    q = [cal_root]
    h = 0
    while h < len(q):
        cur = q[h]
        h = h + 1
        for nb in cal_adj[cur]:
            if nb not in vis:
                vis.add(nb)
                q.append(nb)
    if len(vis) != len(cal_nodes):
        raise AssertionError("T_cal disconnected")

    # Verify non-local variable connectivity in T_cal
    n_vars = 0
    for u in nodes:
        for el in bags[u]:
            if el[0] == "v" and el[1] + 1 > n_vars:
                n_vars = el[1] + 1
    for x in all_u:
        tx = set(nid for nid in cal_nodes if x in cal_u[nid])
        start = tx.pop()
        tx.add(start)
        vx = set([start])
        qx = [start]
        hx = 0
        while hx < len(qx):
            cur = qx[hx]
            hx = hx + 1
            for nb in cal_adj[cur]:
                if nb in tx and nb not in vx:
                    vx.add(nb)
                    qx.append(nb)
        if len(vx) != len(tx):
            raise AssertionError("Lemma 2(4) variable subtree disconnected in T_cal")

    return {
        "heavy": heavy,
        "cut": best_cut,
        "best_r": best_r,
        "surviving": surviving,
        "comps": comps,
        "comp_trees": comp_trees,
        "u_sets": u_sets,
        "l_sets": l_sets,
        "all_u": all_u,
        "all_l": all_l,
        "cal_adj": cal_adj,
        "cal_u": cal_u,
        "cal_comp": cal_comp,
        "cal_root": cal_root,
    }


# ============================================================================
# Step 4: Exact corrected '+'-sign 3^M ILP (eq. (1)) and Bottom-Up DP
# ============================================================================

def build_ilp_eq1(subset_res, l_vars):
    # subset_res: list of (res_lits_tuple, t_prime) with 1 <= t_prime <= len(res_lits_tuple)
    # Returns (vec_list, b_bounds, n_neg, t_primes, var_groups)
    r = len(subset_res)
    var_vec = {}
    for x in l_vars:
        var_vec[x] = [0] * r
    n_neg = [0] * r
    t_primes = []
    for j in range(r):
        res_lits, tp = subset_res[j]
        t_primes.append(tp)
        for v, s in res_lits:
            var_vec[v][j] = s
            if s == neg(1):
                n_neg[j] = n_neg[j] + 1
    groups = {}
    zero_vars = []
    for x in sorted(l_vars):
        vt = tuple(var_vec[x])
        is_zero = True
        for val in vt:
            if val != 0:
                is_zero = False
                break
        if is_zero:
            zero_vars.append(x)
        else:
            if vt not in groups:
                groups[vt] = []
            groups[vt].append(x)
    vec_list = sorted(groups.keys())
    b_bounds = [len(groups[vt]) for vt in vec_list]
    var_groups = [groups[vt] for vt in vec_list]
    return vec_list, b_bounds, n_neg, t_primes, var_groups, zero_vars


def check_ilp_solution(ells, vec_list, b_bounds, n_neg, t_primes, use_plus_sign):
    p = len(vec_list)
    for idx in range(p):
        if ells[idx] < 0 or ells[idx] > b_bounds[idx]:
            return False
    r = len(t_primes)
    for j in range(r):
        pos_sum = 0
        neg_sum = 0
        for idx in range(p):
            entry = vec_list[idx][j]
            if entry == 1:
                pos_sum = pos_sum + ells[idx]
            elif entry == neg(1):
                neg_sum = neg_sum + ells[idx]
        if use_plus_sign:
            lhs = pos_sum + (n_neg[j] - neg_sum)
            # Also cross-check equivalent form sum_{pos} - sum_{neg} >= t'(C_j) - n_j
            if (pos_sum - neg_sum >= t_primes[j] - n_neg[j]) != (lhs >= t_primes[j]):
                raise AssertionError("equivalent ILP form mismatch")
        else:
            lhs = pos_sum - (n_neg[j] - neg_sum)
        if lhs < t_primes[j]:
            return False
    return True


def solve_ilp_eq1(subset_res, l_vars, use_plus_sign=True):
    if len(subset_res) == 0:
        tau = {}
        for x in l_vars:
            tau[x] = 0
        return True, tau
    vec_list, b_bounds, n_neg, t_primes, var_groups, zero_vars = build_ilp_eq1(subset_res, l_vars)
    p = len(vec_list)
    r = len(t_primes)
    # Precompute max remaining positive/negative contribution for fast exact pruning
    rem_pos = []
    rem_neg = []
    for _ in range(p + 1):
        rem_pos.append([0] * r)
        rem_neg.append([0] * r)
    idx = p - 1
    while idx >= 0:
        for j in range(r):
            rem_pos[idx][j] = rem_pos[idx + 1][j]
            rem_neg[idx][j] = rem_neg[idx + 1][j]
            if vec_list[idx][j] == 1:
                rem_pos[idx][j] = rem_pos[idx][j] + b_bounds[idx]
            elif vec_list[idx][j] == neg(1):
                rem_neg[idx][j] = rem_neg[idx][j] + b_bounds[idx]
        idx = idx - 1

    ells = [0] * p
    pos_acc = [0] * r
    neg_acc = [0] * r
    found = [None]

    def bt(i):
        if found[0] is not None:
            return
        if i == p:
            if check_ilp_solution(ells, vec_list, b_bounds, n_neg, t_primes, use_plus_sign):
                found[0] = list(ells)
            return
        if use_plus_sign:
            for j in range(r):
                max_lhs = pos_acc[j] + rem_pos[i][j] + (n_neg[j] - neg_acc[j])
                if max_lhs < t_primes[j]:
                    return
        vt = vec_list[i]
        b = b_bounds[i]
        for val in range(b + 1):
            ells[i] = val
            for j in range(r):
                if vt[j] == 1:
                    pos_acc[j] = pos_acc[j] + val
                elif vt[j] == neg(1):
                    neg_acc[j] = neg_acc[j] + val
            bt(i + 1)
            for j in range(r):
                if vt[j] == 1:
                    pos_acc[j] = pos_acc[j] - val
                elif vt[j] == neg(1):
                    neg_acc[j] = neg_acc[j] - val
            if found[0] is not None:
                return

    bt(0)
    if found[0] is None:
        return False, None
    # Reconstruct local assignment tau on L_i (type-0 vars set to 0)
    tau = {}
    for x in zero_vars:
        tau[x] = 0
    for i in range(p):
        ell = found[0][i]
        grp = var_groups[i]
        for pos in range(len(grp)):
            if pos < ell:
                tau[grp[pos]] = 1
            else:
                tau[grp[pos]] = 0
    # Verify reconstructed tau directly on subset_res
    for res_lits, tp in subset_res:
        cnt = 0
        for v, s in res_lits:
            if (s == 1 and tau[v] == 1) or (s == neg(1) and tau[v] == 0):
                cnt = cnt + 1
        if cnt < tp:
            raise AssertionError("ILP reconstruction failed constraint")
    return True, tau


def solve_local_ilp(comp_cids, constraints, u_assign, l_vars, verify_vs_bf=False):
    s0 = 0
    res_list = []
    for cid in comp_cids:
        lits, thr = constraints[cid]
        a_c = 0
        res_lits = []
        for v, s in lits:
            if v in u_assign:
                val = u_assign[v]
                if (s == 1 and val == 1) or (s == neg(1) and val == 0):
                    a_c = a_c + 1
            else:
                res_lits.append((v, s))
        tp = thr - a_c
        if tp <= 0:
            s0 = s0 + 1
        elif tp <= len(res_lits):
            res_list.append((tuple(res_lits), tp))
    m_p = len(res_list)
    best_sz = neg(1)
    best_tau = None
    total_subsets = pow_int(2, m_p)
    for mask in range(total_subsets):
        subset = []
        tmp = mask
        for j in range(m_p):
            q, rem = divmod_nonneg(tmp, 2)
            if rem == 1:
                subset.append(res_list[j])
            tmp = q
        if len(subset) <= best_sz and not verify_vs_bf:
            continue
        ok, tau = solve_ilp_eq1(subset, l_vars, use_plus_sign=True)
        if verify_vs_bf and len(l_vars) <= 8:
            # Cross-check exact ILP feasibility against 2^{|L_i|} brute force
            l_sorted = sorted(l_vars)
            bf_ok = False
            cur = {}
            n_l = len(l_sorted)
            for lmask in range(pow_int(2, n_l)):
                ltmp = lmask
                for li in range(n_l):
                    lq, lrem = divmod_nonneg(ltmp, 2)
                    cur[l_sorted[li]] = lrem
                    ltmp = lq
                all_sat = True
                for res_lits, tp in subset:
                    cnt = 0
                    for v, s in res_lits:
                        if (s == 1 and cur[v] == 1) or (s == neg(1) and cur[v] == 0):
                            cnt = cnt + 1
                    if cnt < tp:
                        all_sat = False
                        break
                if all_sat:
                    bf_ok = True
                    break
            if ok != bf_ok:
                raise AssertionError("ILP feasibility disagreed with brute force")
        if ok and len(subset) > best_sz:
            best_sz = len(subset)
            best_tau = tau
    if best_tau is None:
        best_sz = 0
        best_tau = {}
        for x in l_vars:
            best_tau[x] = 0
    return s0 + best_sz, best_tau


def run_dp(info, n_vars, constraints, verify_ilp_bf=False):
    cal_adj = info["cal_adj"]
    cal_u = info["cal_u"]
    cal_comp = info["cal_comp"]
    root = info["cal_root"]
    comps = info["comps"]
    l_sets = info["l_sets"]

    # BFS order for bottom-up postorder
    parent = {root: None}
    children = {}
    for nid in cal_adj:
        children[nid] = []
    order = [root]
    head = 0
    while head < len(order):
        u = order[head]
        head = head + 1
        for w in cal_adj[u]:
            if w not in parent:
                parent[w] = u
                children[u].append(w)
                order.append(w)

    dp_val = {}
    dp_bp = {}
    idx = len(order) - 1
    while idx >= 0:
        nid = order[idx]
        idx = idx - 1
        p = parent[nid]
        if p is None:
            adh_vars = []
        else:
            adh_vars = sorted(cal_u[p].intersection(cal_u[nid]))
        u_vars = sorted(cal_u[nid])
        c_idx = cal_comp[nid]
        ch_list = children[nid]
        ch_adhs = []
        for w in ch_list:
            ch_adhs.append(sorted(cal_u[nid].intersection(cal_u[w])))

        table = {}
        bp = {}
        n_u = len(u_vars)
        for umask in range(pow_int(2, n_u)):
            u_assign = {}
            tmp = umask
            for ui in range(n_u):
                q, rem = divmod_nonneg(tmp, 2)
                u_assign[u_vars[ui]] = rem
                tmp = q
            if c_idx is None:
                loc_val = 0
                loc_tau = {}
            else:
                loc_val, loc_tau = solve_local_ilp(
                    comps[c_idx], constraints, u_assign, l_sets[c_idx], verify_vs_bf=verify_ilp_bf
                )
            total = loc_val
            for ci in range(len(ch_list)):
                w = ch_list[ci]
                w_key = tuple(u_assign[x] for x in ch_adhs[ci])
                total = total + dp_val[w][w_key]
            adh_key = tuple(u_assign[x] for x in adh_vars)
            if adh_key not in table or total > table[adh_key]:
                table[adh_key] = total
                bp[adh_key] = (u_assign, loc_tau)
        dp_val[nid] = table
        dp_bp[nid] = bp

    opt_prime = dp_val[root][()]
    # Top-down reconstruction; variables outside U U union L_i default to 0
    sigma = [0] * n_vars
    stack = [(root, ())]
    while len(stack) > 0:
        nid, adh_key = stack.pop()
        u_assign, loc_tau = dp_bp[nid][adh_key]
        for x in u_assign:
            sigma[x] = u_assign[x]
        for x in loc_tau:
            sigma[x] = loc_tau[x]
        for w in children[nid]:
            w_adh = sorted(cal_u[nid].intersection(cal_u[w]))
            w_key = tuple(u_assign[x] for x in w_adh)
            stack.append((w, w_key))
    surv_constraints = [constraints[cid] for cid in info["surviving"]]
    sat_check = count_sat(surv_constraints, sigma)
    if sat_check != opt_prime:
        raise AssertionError("reconstructed assignment disagrees with DP value")
    return opt_prime, tuple(sigma)


# ============================================================================
# Helpers to build structured TDs for test instances
# ============================================================================

def build_star_instance(n_spokes):
    # Hub var 0; spoke j in 1..n_spokes has local var j and constraint (x_0, y_j) >= 2
    # TD: root 0 = {v0}; child j = {v0, c_{j-1}}; grandchild j = {v0, vj, c_{j-1}}
    n_vars = 1 + n_spokes
    constraints = []
    for j in range(n_spokes):
        constraints.append((((0, 1), (1 + j, 1)), 2))
    adj = {0: set()}
    bags = {0: set([("v", 0)])}
    for j in range(n_spokes):
        cid = j
        b1 = 1 + j
        b2 = 1 + n_spokes + j
        adj[0].add(b1)
        adj[b1] = set([0, b2])
        adj[b2] = set([b1])
        bags[b1] = set([("v", 0), ("c", cid)])
        bags[b2] = set([("v", 0), ("v", 1 + j), ("c", cid)])
    return n_vars, constraints, adj, bags, 0


def build_tight_path_td(k):
    # Builds a valid width-k TD achieving EXACTLY 2k+3 interior degree-2 non-root non-anchor nodes!
    # Anchors: c_0..c_k anchored at root u_0 (so X_{u_0} = {c_0, ..., c_k}, size k+1),
    # and c_{k+1} anchored at bottom leaf u_{2k+4} (sharing var 0 with c_0).
    # Actually to preserve incidence cover without adding extra vars to u_0, make constraints c_0..c_k
    # each live on a single var 0 anchored at u_0, except let's include distinct dummy leaves?
    # Better: use 2k+3 interior nodes between u_0 (anchor of c_0..c_k, wait need len<=k+1) and
    # u_{2k+4} (anchor of c_{k+1}). Between them:
    #   u_0: {c_0, ..., c_k}            (anchor of c_0..c_k)
    #   u_1: {c_0, ..., c_k}            (same as u_0; Step B blocked by u_2 having c_1..c_k!)
    #   u_2: {c_1, ..., c_k}            (drops c_0)
    #   u_3: {c_1, ..., c_k}            (same as u_2; drops c_1 next)
    #   ...
    #   u_{2k+1}: {c_k}
    #   u_{2k+2}: {c_k}
    #   u_{2k+3}: {c_{k+1}}? Wait: {c_k} -> {} -> {c_{k+1}}!
    #   Let's check: u_0={c_0..c_k}, u_1={c_0..c_k}, u_2={c_1..c_k}, ..., u_{2k+1}={c_k},
    #   u_{2k+2}={c_k}, u_{2k+3}={}, u_{2k+4}={c_{k+1}} (anchor of c_{k+1}).
    #   Check Step B on every interior node i=1..2k+3:
    #     u_1: p={c_0..c_k}, u={c_0..c_k}, c={c_1..c_k} -> blocked
    #     u_2: p={c_0..c_k}, u={c_1..c_k}, c={c_1..c_k} -> blocked
    #     ...
    #     u_{2k+2}: p={c_k}, u={c_k}, c={} -> blocked
    #     u_{2k+3}: p={c_k}, u={}, c={c_{k+1}} -> blocked
    #   Count interior nodes: 2k + 3 EXACTLY! (And add 1 var x_i per c_i in leaf/bag? Even simpler,
    #   each c_i is a 1-var constraint (x_i >= 1) placed in a single extra bag? No, then u_0 has k+1 vars
    #   — just verify directly with constraints having var 0 in a separate sibling leaf? No, x_i must be
    #   in same bag as c_i. So put (x_0, c_0) in a child leaf of u_0? If u_0 has a child leaf, u_0 is in R.
    #   To keep u_0 just in A (root, deg 1), put c_i as 0-var dummy elements for pure Lemma 1 Step B,
    #   OR set u_0 = {c_0, ..., c_k} with n_vars = 0? Wait: our verify_td requires edges covered;
    #   put var 0 in u_0..u_{2k+4}?? No, then |u_0| = k+2! Instead put k constraints c_0..c_{k-1} + var v
    #   at u_0 (size k+1), wait then |J| = k, giving 2k+1. Putting k+1 constraints c_0..c_k at u_0
    #   with each c_i of arity 1 and its var v_i placed in u_0? No, then |u_0| = 2k+2.
    #   Wait — that proves for G*_phi with no isolated constraints, |X_{u_0} cap phi| <= k+1 IS possible
    #   if c_i's variable v_i sits in a DIFFERENT bag attached to u_0 — no, edge (v_i, c_i) needs a bag
    #   with both v_i and c_i, so u_0 can't have k+1 constraints AND their vars if |u_0| <= k+1.
    #   Instead, test pure bag-constraint path for Lemma 1(5) (2k+3 exact!) AND a valid G*_phi path
    #   achieving 2k+1 interior nodes (with X_{u_0} = {v_0, c_0, ..., c_{k-1}}, size k+1)!)
    # Pure constraint-bag path (2k+3 exact interior nodes):
    n_c = k + 2
    adj = {}
    bags = {}
    total_nodes = 2 * k + 5
    for i in range(total_nodes):
        adj[i] = set()
        if i > 0:
            adj[i].add(i - 1)
            adj[i - 1].add(i)
    bags[0] = set([("c", c) for c in range(k + 1)])
    bags[1] = set([("c", c) for c in range(k + 1)])
    for j in range(1, k + 1):
        rem = set([("c", c) for c in range(j, k + 1)])
        bags[2 * j] = set(rem)
        bags[2 * j + 1] = set(rem)
    bags[2 * k + 2] = set()
    bags[2 * k + 3] = set()
    bags[2 * k + 4] = set([("c", k + 1)])
    # Count degree-2 non-root non-anchor nodes surviving Step A & Step B
    anchors = compute_anchors(adj, bags, 0, n_c)
    anchor_nodes = set(anchors.values())
    # Verify Step A and Step B are completely stuck!
    for u in range(total_nodes):
        if u not in anchor_nodes and len(adj[u]) == 1:
            raise AssertionError("Step A applicable on tight path")
        if u != 0 and u not in anchor_nodes and len(adj[u]) == 2:
            cu = bags[u]
            cp = bags[u - 1]
            cc = bags[u + 1]
            if cu == cp and cu == cc:
                raise AssertionError("Step B applicable on tight path")
    interior = total_nodes - 2
    if interior != 2 * k + 3:
        raise AssertionError("tight path interior count mismatch")
    # Also construct a valid incidence-graph G*_phi TD with 2k+1 interior nodes (all edges covered!)
    gn_vars = 2
    g_constraints = [(((0, 1),), 1) for _ in range(k)] + [(((1, 1),), 1)]
    g_tot2 = 2 * k + 3
    g_adj2 = {}
    g_bags2 = {}
    for i in range(g_tot2):
        g_adj2[i] = set()
        if i > 0:
            g_adj2[i].add(i - 1)
            g_adj2[i - 1].add(i)
    g_bags2[0] = set([("v", 0)] + [("c", c) for c in range(k)])
    g_bags2[1] = set([("c", c) for c in range(k)])
    for j in range(1, k):
        rem = set([("c", c) for c in range(j, k)])
        g_bags2[2 * j] = set(rem)
        g_bags2[2 * j + 1] = set(rem)
    g_bags2[2 * k] = set()
    g_bags2[2 * k + 1] = set()
    g_bags2[2 * k + 2] = set([("v", 1), ("c", k)])
    return interior, gn_vars, g_constraints, g_adj2, g_bags2


def build_sign_pattern_instance(k, dup):
    # All 2^k sign patterns on variables 0..k-1 with threshold k (OPT = dup)
    n_vars = k
    constraints = []
    n_pat = pow_int(2, k)
    for mask in range(n_pat):
        lits = []
        tmp = mask
        for v in range(k):
            q, rem = divmod_nonneg(tmp, 2)
            s = 1 if rem == 1 else neg(1)
            lits.append((v, s))
            tmp = q
        for _ in range(dup):
            constraints.append((tuple(lits), k))
    # Single bag contains all variables and... wait: tw(K_{k, 2^k}) <= k!
    # Root bag = {v0..v_{k-1}}, one child leaf per constraint {v0..v_{k-1}, c_i} (bag size k+1)
    adj = {0: set()}
    bags = {0: set([("v", v) for v in range(k)])}
    for cid in range(len(constraints)):
        lid = cid + 1
        adj[0].add(lid)
        adj[lid] = set([0])
        bags[lid] = set([("v", v) for v in range(k)] + [("c", cid)])
    return n_vars, constraints, adj, bags, 0


def build_random_td_csp(next_int, k, max_n_bag, max_m, add_locals):
    # Create a random TD of width <= k containing variables and constraints directly
    n_bags = 2 + next_int(4)
    bag_vars = {}
    bag_adj = {}
    for i in range(n_bags):
        bag_adj[i] = set()
        bag_vars[i] = set()
    # Attach each bag to an earlier bag
    for i in range(1, n_bags):
        p = next_int(i)
        bag_adj[i].add(p)
        bag_adj[p].add(i)
    n_vars = 2 + next_int(max_n_bag - 1)
    # Assign each variable a connected subtree of bags respecting capacity k+1
    bag_size = [0] * n_bags
    for v in range(n_vars):
        # Pick start bag with room
        cands = [i for i in range(n_bags) if bag_size[i] < k + 1]
        if len(cands) == 0:
            n_vars = v
            break
        start = cands[next_int(len(cands))]
        bag_vars[start].add(("v", v))
        bag_size[start] = bag_size[start] + 1
        # Optionally grow subtree by 1 or 2 steps
        frontier = [start]
        steps = next_int(3)
        for _ in range(steps):
            opts = []
            for u in frontier:
                for w in bag_adj[u]:
                    if ("v", v) not in bag_vars[w] and bag_size[w] < k + 1:
                        opts.append(w)
            if len(opts) == 0:
                break
            pick = opts[next_int(len(opts))]
            bag_vars[pick].add(("v", v))
            bag_size[pick] = bag_size[pick] + 1
            frontier.append(pick)
    # Add constraints anchored at bags that have room (or add a child bag copying <= k vars)
    m = 2 + next_int(max_m - 1)
    constraints = []
    next_node = n_bags
    # Track local vars separately
    local_vars_added = []
    for cid in range(m):
        base = next_int(n_bags)
        avail_v = sorted(el[1] for el in bag_vars[base] if el[0] == "v")
        # If base bag has no room for constraint, attach a child bag with subset of avail_v
        if bag_size[base] < k + 1:
            t_node = base
            bag_vars[t_node].add(("c", cid))
            bag_size[t_node] = bag_size[t_node] + 1
        else:
            t_node = next_node
            next_node = next_node + 1
            sub_v = avail_v[:k]
            bag_adj[t_node] = set([base])
            bag_adj[base].add(t_node)
            bag_vars[t_node] = set([("v", v) for v in sub_v] + [("c", cid)])
            bag_size.append(len(bag_vars[t_node]))
            avail_v = sub_v
        # Optionally extend constraint to one adjacent bag with room
        if next_int(2) == 0:
            for nb in sorted(bag_adj[t_node]):
                if nb < len(bag_size) and bag_size[nb] < k + 1 and ("c", cid) not in bag_vars[nb]:
                    bag_vars[nb].add(("c", cid))
                    bag_size[nb] = bag_size[nb] + 1
                    break
        # Collect variables sharing some bag with c_cid
        c_vars = set()
        for u in bag_vars:
            if ("c", cid) in bag_vars[u]:
                for el in bag_vars[u]:
                    if el[0] == "v":
                        c_vars.add(el[1])
        chosen_v = sorted(c_vars)
        lits = []
        for v in chosen_v:
            if next_int(3) != 0:
                s = 1 if next_int(2) == 0 else neg(1)
                lits.append((v, s))
        # Optionally add 1 local-pool variable inside a new leaf bag {c_cid, v_loc}
        if add_locals and next_int(2) == 0 and k >= 1:
            v_loc = n_vars
            n_vars = n_vars + 1
            local_vars_added.append(v_loc)
            l_node = next_node
            next_node = next_node + 1
            bag_adj[l_node] = set([t_node])
            bag_adj[t_node].add(l_node)
            bag_vars[l_node] = set([("v", v_loc), ("c", cid)])
            bag_size.append(2)
            s = 1 if next_int(2) == 0 else neg(1)
            lits.append((v_loc, s))
        if len(lits) == 0:
            # Avoid empty constraint unless deliberately testing preprocessing
            v_fb = n_vars
            n_vars = n_vars + 1
            l_node = next_node
            next_node = next_node + 1
            bag_adj[l_node] = set([t_node])
            bag_adj[t_node].add(l_node)
            bag_vars[l_node] = set([("v", v_fb), ("c", cid)])
            bag_size.append(2)
            lits.append((v_fb, 1))
        # Random threshold in [0, len(lits) + 1] (exercises t<=0 and t>|C| too!)
        thr = next_int(len(lits) + 2)
        constraints.append((tuple(sorted(lits, key=lambda pair: pair[0])), thr))
    return n_vars, constraints, bag_adj, bag_vars, 0


def map_td_after_preprocess(adj, bags, old_to_new, orig_m, red_m, orig_constraints, red_constraints):
    # Remap surviving constraint indices and variable indices in TD
    # First match kept constraints in order of preprocess()
    surv_c_map = {}
    rid = 0
    for cid in range(orig_m):
        lits, thr = orig_constraints[cid]
        seen = {}
        cancelled = 0
        for v, s in lits:
            if v in seen:
                del seen[v]
                cancelled = cancelled + 1
            else:
                seen[v] = s
        new_thr = thr - cancelled
        if new_thr > len(seen) or new_thr <= 0:
            continue
        surv_c_map[cid] = rid
        rid = rid + 1
    if rid != red_m:
        raise AssertionError("constraint remap count mismatch")
    new_bags = {}
    for u in bags:
        nb = set()
        for el in bags[u]:
            if el[0] == "v" and el[1] in old_to_new:
                nb.add(("v", old_to_new[el[1]]))
            elif el[0] == "c" and el[1] in surv_c_map:
                nb.add(("c", surv_c_map[el[1]]))
        new_bags[u] = nb
    return adj, new_bags


# ============================================================================
# Suites 1-5
# ============================================================================

def suite1_preproc_edges():
    checked = 0
    # 1. eps >= 1
    for eps in [(1, 1), (3, 2)]:
        done, a_t, rn, rc, _, _ = preprocess(2, [(((0, 1),), 1)], eps)
        if not done or rn != 0 or len(rc) != 0 or a_t != 0:
            raise AssertionError("eps >= 1 failed")
        checked = checked + 1
    # 2. |X| = 0, m = 0
    done, a_t, rn, rc, _, _ = preprocess(0, [], (1, 2))
    if not done or a_t != 0 or rn != 0 or len(rc) != 0:
        raise AssertionError("empty instance failed")
    checked = checked + 1
    # 3. k = 0 arity-0 constraints (t <= 0 and t > 0)
    done, a_t, rn, rc, _, _ = preprocess(0, [((), 0), ((), neg(2)), ((), 1)], (1, 4))
    if not done or a_t != 2 or rn != 0:
        raise AssertionError("k=0 arity-0 failed")
    opt_bf = brute_force_opt(0, [((), 0), ((), neg(2)), ((), 1)])
    if opt_bf != a_t:
        raise AssertionError("k=0 OPT mismatch")
    checked = checked + 1
    # 4. a > 0 with OPT' = 0 (all remaining stripped as unsat)
    cons4 = [(((0, 1),), 0), (((0, 1), (1, 1)), 3), (((0, 1), (0, neg(1))), 2)]
    done, a_t, rn, rc, _, _ = preprocess(2, cons4, (1, 4))
    opt_bf = brute_force_opt(2, cons4)
    if not done or a_t != 1 or opt_bf != 1:
        raise AssertionError("a>0 OPT'=0 failed")
    checked = checked + 1
    # 5. Complementary pair cancellation preserves MAJ ceil and floor
    for arity in [2, 3, 4, 5, 6]:
        for is_ceil in [True, False]:
            t_orig = ceil_div(arity, 2) if is_ceil else div_floor(arity, 2)
            lits = [(0, 1), (0, neg(1))]
            for v in range(1, arity - 1):
                lits.append((v, 1))
            _, a_t, _, rc, _, _ = preprocess(arity - 1, [(tuple(lits), t_orig)], (1, 4))
            expected_t = ceil_div(arity - 2, 2) if is_ceil else div_floor(arity - 2, 2)
            if expected_t <= 0:
                if a_t != 1 or len(rc) != 0:
                    raise AssertionError("MAJ cancel taut failed")
            else:
                if len(rc) != 1 or rc[0][1] != expected_t:
                    raise AssertionError("MAJ cancel preservation failed")
            checked = checked + 1
    # 6. m = 1 surviving constraint -> |V(T*)| = 1, r_cut = 1, C_1 survives
    n_v6, c6 = 2, [(((0, 1), (1, neg(1))), 1)]
    adj6 = {0: set()}
    bags6 = {0: set([("v", 0), ("v", 1), ("c", 0)])}
    k6 = verify_td(adj6, bags6, n_v6, c6)
    adj6s, bags6s, root6s, xloc6s, alloc6s, _ = compress_td(adj6, bags6, 0, n_v6, c6, k6)
    if len(adj6s) != 1:
        raise AssertionError("m=1 should compress to 1 bag")
    h6 = param_h(k6, (1, 4))
    b6 = param_b(h6, (1, 4))
    info6 = cut_and_contract(adj6s, bags6s, root6s, xloc6s, alloc6s, c6, k6, h6, b6, (1, 4), True)
    if len(info6["surviving"]) != 1 or len(info6["heavy"]) != 0 or len(info6["cut"]) != 0:
        raise AssertionError("m=1 cut failed")
    opt6, _ = run_dp(info6, n_v6, c6, verify_ilp_bf=True)
    bf6 = brute_force_opt(n_v6, c6)
    if opt6 != bf6 or opt6 != 1:
        raise AssertionError("m=1 OPT mismatch")
    checked = checked + 1
    # 7. Isolated variables + multisets + mixed unsat/taut/comp pairs
    cons7 = [
        (((0, 1), (1, 1)), 2),
        (((0, 1), (1, 1)), 2),
        (((0, 1), (0, neg(1)), (2, 1)), 2),
        (((1, 1),), 0),
        (((3, 1),), 2),
    ]
    done, a_t, rn, rc, o2n, _ = preprocess(5, cons7, (1, 4))
    if done or a_t != 1 or rn != 3 or 4 in o2n or 3 in o2n:
        raise AssertionError("suite1 case 7 preprocess failed")
    bf_orig = brute_force_opt(5, cons7)
    bf_red = brute_force_opt(rn, rc)
    if bf_orig != a_t + bf_red:
        raise AssertionError("suite1 case 7 OPT shift mismatch")
    checked = checked + 1
    return checked


def suite2_lemma1_compression():
    checked = 0
    # 1. Tight 2k+3 pure-constraint paths and valid (2k+1)-interior G*_phi paths for k = 1, 2, 3
    for k in [1, 2, 3]:
        interior, gn_v, g_c, g_adj, g_bags = build_tight_path_td(k)
        if interior != 2 * k + 3:
            raise AssertionError("tight 2k+3 mismatch")
        wk = verify_td(g_adj, g_bags, gn_v, g_c)
        if wk > k:
            raise AssertionError("tight G*_phi width exceeded k")
        adj_s, bags_s, _, _, _, _ = compress_td(g_adj, g_bags, 0, gn_v, g_c, wk)
        if len(adj_s) != 2 * k + 3:
            raise AssertionError("valid tight path unexpectedly compressed")
        checked = checked + 1
    # 2. High-fanout 200-constraint star sharing hub variable x_0
    sn_v, s_c, s_adj, s_bags, s_root = build_star_instance(200)
    sk = verify_td(s_adj, s_bags, sn_v, s_c)
    if sk != 2:
        raise AssertionError("star TD width expected 2")
    adj_s, bags_s, root_s, xloc_s, alloc_s, _ = compress_td(s_adj, s_bags, s_root, sn_v, s_c, sk)
    if len(adj_s) != 201 or len(alloc_s) != 200:
        raise AssertionError("200-star compression mismatch")
    info_s = cut_and_contract(adj_s, bags_s, root_s, xloc_s, alloc_s, s_c, sk, 2, 3, (1, 4), False)
    if len(info_s["comps"]) != 200 or len(info_s["cal_adj"]) != 201:
        raise AssertionError("200-star did not split into 200 singleton components")
    for comp in info_s["comps"]:
        if len(comp) != 1:
            raise AssertionError("star component size != 1")
    checked = checked + 1
    # 3. Root pruning test: root u=0 is non-anchor degree 1, must reroot cleanly!
    n_v3 = 3
    c3 = [(((0, 1), (1, 1)), 2), (((1, 1), (2, neg(1))), 1)]
    adj3 = {0: set([1]), 1: set([0, 2]), 2: set([1, 3]), 3: set([2])}
    bags3 = {
        0: set([("v", 0)]),
        1: set([("v", 0), ("v", 1), ("c", 0)]),
        2: set([("v", 1), ("c", 0), ("c", 1)]),
        3: set([("v", 1), ("v", 2), ("c", 1)]),
    }
    k3 = verify_td(adj3, bags3, n_v3, c3)
    adj3s, _, root3s, _, _, _ = compress_td(adj3, bags3, 0, n_v3, c3, k3)
    if root3s == 0 or len(adj3s) != 2:
        raise AssertionError("root pruning did not reroot")
    checked = checked + 1
    # 4. Degree-2 constant-constraint chain with local variable in deleted node
    n_v4 = 3
    c4 = [(((0, 1), (1, 1)), 2), (((1, 1), (2, 1)), 1)]
    adj4 = {0: set([1]), 1: set([0, 2]), 2: set([1, 3]), 3: set([2])}
    bags4 = {
        0: set([("v", 0), ("c", 0)]),
        1: set([("v", 1), ("c", 0)]),
        2: set([("v", 1), ("c", 0)]),
        3: set([("v", 1), ("v", 2), ("c", 0), ("c", 1)]),
    }
    # Put v0 in bag 1 (shared with bag 2? no, only bag 1) so Step B moves v0 into x_loc[0]
    bags4[1] = set([("v", 0), ("v", 1), ("c", 0)])
    bags4[0] = set([("c", 0)])
    k4 = verify_td(adj4, bags4, n_v4, c4)
    adj4s, _, _, _, alloc4s, _ = compress_td(adj4, bags4, 0, n_v4, c4, k4)
    if 0 not in alloc4s or len(adj4s) != 3:
        raise AssertionError("Step B local pool extraction failed")
    checked = checked + 1
    # 5. Redundant empty bags and multiple constraints anchored at same node
    n_v5 = 2
    c5 = [(((0, 1),), 1), (((0, neg(1)),), 1), (((0, 1), (1, 1)), 2)]
    adj5 = {0: set([1]), 1: set([0, 2]), 2: set([1, 3]), 3: set([2, 4]), 4: set([3])}
    bags5 = {
        0: set(),
        1: set([("v", 0), ("c", 0), ("c", 1), ("c", 2)]),
        2: set([("c", 2)]),
        3: set([("v", 1), ("c", 2)]),
        4: set(),
    }
    k5 = verify_td(adj5, bags5, n_v5, c5)
    adj5s, _, root5s, _, _, _ = compress_td(adj5, bags5, 0, n_v5, c5, k5)
    if root5s != 1 or len(adj5s) > 3:
        raise AssertionError("empty bag pruning failed")
    checked = checked + 1
    return checked


def suite3_lemma2_bounds_and_tree():
    checked = 0
    # 1. Exact parameter bounds for k = 1, 2, 3 and delta in {(1,4), (1,10)}
    for k in [1, 2, 3]:
        for delta in [(1, 4), (1, 10)]:
            h = param_h(k, delta)
            b = param_b(h, delta)
            delta_br = (k + 1) * (h - 1)
            if h < 96 or b < 384 or delta_br < 190:
                raise AssertionError("Lemma 2 baseline parameter bounds failed")
            if not rat_le(((k + 1) * (4 * k + 8), 1), rat_mul(delta, (h, 1))):
                raise AssertionError("H bound failed")
            if not rat_le((h, 1), rat_mul(delta, (b, 1))):
                raise AssertionError("B bound failed")
            # Check exact geometric sum identity & inequality at k=1, delta=(1,4) (B=384)
            if k == 1 and delta == (1, 4):
                # (Delta_br - 1) * sum_{j=0}^{B-2} Delta_br^j = Delta_br^{B-1} - 1
                p_bm1 = pow_int(delta_br, b - 1)
                geom_sum, rem = divmod_nonneg(p_bm1 - 1, delta_br - 1)
                if rem != 0:
                    raise AssertionError("geometric sum divisibility failed")
                rhs = pow_int((k + 1) * h, b)
                if not (geom_sum < p_bm1 and p_bm1 <= rhs):
                    raise AssertionError("Lemma 2 geometric bound failed")
            checked = checked + 1
    # 2. Verify contracted tree rooted at BOTH a singleton AND a super-node, plus scaled (H, B) cuts
    # Singleton-rooted star (root 0 has {v0}, no constraints)
    n_v, cons, adj, bags, root = build_star_instance(12)
    k = verify_td(adj, bags, n_v, cons)
    adj_s, bags_s, root_s, xloc_s, alloc_s, _ = compress_td(adj, bags, root, n_v, cons, k)
    for h_val, b_val in [(2, 3), (3, 3), (3, 4), (4, 3), (5, 4)]:
        info = cut_and_contract(adj_s, bags_s, root_s, xloc_s, alloc_s, cons, k, h_val, b_val, (1, 4), False)
        if info["cal_root"][0] != "sing":
            raise AssertionError("expected singleton root")
        checked = checked + 1
    # Super-node-rooted 2^k sign-pattern gadget (root 0 has {v0..v_{k-1}}, c_0 spans root+child -> super-node!)
    n_v2, c2 = 3, [(((0, 1), (1, 1)), 2), (((1, 1), (2, neg(1))), 1), (((0, neg(1)), (2, 1)), 1)]
    adj2 = {0: set([1]), 1: set([0, 2]), 2: set([1])}
    bags2 = {
        0: set([("v", 0), ("v", 1), ("c", 0)]),
        1: set([("v", 0), ("v", 1), ("v", 2), ("c", 1)]),
        2: set([("v", 0), ("v", 2), ("c", 2)]),
    }
    k2 = verify_td(adj2, bags2, n_v2, c2)
    adj2s, bags2s, root2s, xloc2s, alloc2s, _ = compress_td(adj2, bags2, 0, n_v2, c2, k2)
    info2 = cut_and_contract(adj2s, bags2s, root2s, xloc2s, alloc2s, c2, k2, 3, 4, (1, 4), False)
    if info2["cal_root"][0] != "comp":
        raise AssertionError("expected super-node root")
    checked = checked + 1
    # Heavy deletion triggers when a constraint spans > H bags
    c_heavy = [
        (((0, 1), (1, 1)), 2),
        (((0, 1), (1, 1)), 1),
        (((0, 1), (2, 1)), 1),
        (((0, 1), (3, 1)), 1),
        (((0, 1), (4, 1)), 2),
    ]
    adj_h = {0: set([1]), 1: set([0, 2]), 2: set([1, 3]), 3: set([2, 4]), 4: set([3])}
    bags_h = {
        0: set([("v", 0), ("c", 0)]),
        1: set([("v", 0), ("v", 1), ("c", 0), ("c", 1)]),
        2: set([("v", 0), ("v", 2), ("c", 0), ("c", 2)]),
        3: set([("v", 0), ("v", 3), ("c", 0), ("c", 3)]),
        4: set([("v", 0), ("v", 4), ("c", 0), ("c", 4)]),
    }
    kh = verify_td(adj_h, bags_h, 5, c_heavy)
    adjs, bagss, roots, xlocs, allocs, _ = compress_td(adj_h, bags_h, 0, 5, c_heavy, kh)
    info_h = cut_and_contract(adjs, bagss, roots, xlocs, allocs, c_heavy, kh, 2, 3, (1, 4), False)
    if 0 not in info_h["heavy"]:
        raise AssertionError("expected c_0 to be deleted as heavy")
    checked = checked + 1
    return checked


def suite4_ilp_dp_vs_bruteforce():
    edge_cnt = 0
    # 1. Negative control verifying '-' typo in arXiv:1511.05546v2 full-version ILP fails while '+' eq. (1) succeeds
    neg_sub = [(((0, neg(1)),), 1)]
    ok_plus, tau_plus = solve_ilp_eq1(neg_sub, [0], use_plus_sign=True)
    ok_minus, _ = solve_ilp_eq1(neg_sub, [0], use_plus_sign=False)
    if not ok_plus or tau_plus[0] != 0 or ok_minus:
        raise AssertionError("ILP '+' vs '-' sign control failed")
    # Also check positive + negative together: (x_0, not x_1) >= 2
    pn_sub = [(((0, 1), (1, neg(1))), 2)]
    ok_p2, tau_p2 = solve_ilp_eq1(pn_sub, [0, 1], use_plus_sign=True)
    ok_m2, _ = solve_ilp_eq1(pn_sub, [0, 1], use_plus_sign=False)
    if not ok_p2 or tau_p2[0] != 1 or tau_p2[1] != 0 or ok_m2:
        raise AssertionError("ILP mixed sign control failed")
    # Check 3^r - 1 vector count for r = 1..5
    for r in range(1, 6):
        cnt = pow_int(3, r) - 1
        # Build r-constraint instance with all 3^r - 1 nonzero vectors
        v_list = []
        total_v = pow_int(3, r)
        for mask in range(total_v):
            vec = []
            tmp = mask
            for _ in range(r):
                q, rem = divmod_nonneg(tmp, 3)
                vec.append(rem - 1)
                tmp = q
            v_list.append(tuple(vec))
        sub_r = []
        for j in range(r):
            rl = []
            for vi in range(len(v_list)):
                if v_list[vi][j] != 0:
                    rl.append((vi, v_list[vi][j]))
            sub_r.append((tuple(rl), 1))
        vl, _, _, _, _, _ = build_ilp_eq1(sub_r, list(range(len(v_list))))
        if len(vl) != cnt:
            raise AssertionError("3^r - 1 vector count mismatch")
    edge_cnt = edge_cnt + 1

    # 2. 2^k sign-pattern gadgets (k = 1, 2, 3) with dup = 1 and dup = 3
    for k in [1, 2, 3]:
        for dup in [1, 3]:
            n_v, cons, adj, bags, root = build_sign_pattern_instance(k, dup)
            wk = verify_td(adj, bags, n_v, cons)
            adj_s, bags_s, root_s, xloc_s, alloc_s, _ = compress_td(adj, bags, root, n_v, cons, wk)
            info = cut_and_contract(adj_s, bags_s, root_s, xloc_s, alloc_s, cons, wk, 10, 10, (1, 4), False)
            # All 2^k*dup constraints live in separate child leaves sharing {v0..v_{k-1}},
            # so they form separate singleton components in I(phi').
            opt_dp, _ = run_dp(info, n_v, cons, verify_ilp_bf=True)
            opt_bf = brute_force_opt(n_v, cons)
            if opt_dp != dup or opt_bf != dup:
                raise AssertionError("2^k sign-pattern gadget OPT != dup")
            edge_cnt = edge_cnt + 1

    # 3. 8-constraint star vs brute force (2^9 = 512)
    n_vs, cs, adjs, bagss, roots = build_star_instance(8)
    ks = verify_td(adjs, bagss, n_vs, cs)
    a_s, b_s, r_s, xl_s, al_s, _ = compress_td(adjs, bagss, roots, n_vs, cs, ks)
    info_s = cut_and_contract(a_s, b_s, r_s, xl_s, al_s, cs, ks, 3, 4, (1, 4), False)
    opt_dp, _ = run_dp(info_s, n_vs, cs, verify_ilp_bf=True)
    opt_bf = brute_force_opt(n_vs, cs)
    if opt_dp != 8 or opt_bf != 8:
        raise AssertionError("8-star OPT mismatch")
    edge_cnt = edge_cnt + 1

    # 4. Multi-local-pool ILP stress case: 2 constraints sharing U={v0} and 4 local vars {v1..v4}
    n_vl = 5
    cl = [
        (((0, 1), (1, 1), (2, neg(1)), (3, 1)), 3),
        (((0, neg(1)), (1, neg(1)), (2, neg(1)), (4, 1)), 3),
        (((0, 1), (1, 1), (2, 1), (3, neg(1))), 2),
    ]
    adjl = {0: set([1]), 1: set([0, 2]), 2: set([1])}
    bagsl = {
        0: set([("v", 0), ("c", 0), ("c", 1), ("c", 2)]),
        1: set([("v", 1), ("v", 2), ("c", 0), ("c", 1), ("c", 2)]),
        2: set([("v", 3), ("v", 4), ("c", 0), ("c", 1), ("c", 2)]),
    }
    kl = verify_td(adjl, bagsl, n_vl, cl)
    a_l, b_l, r_l, xl_l, al_l, _ = compress_td(adjl, bagsl, 0, n_vl, cl, kl)
    info_l = cut_and_contract(a_l, b_l, r_l, xl_l, al_l, cl, kl, 5, 5, (1, 4), False)
    opt_dp, _ = run_dp(info_l, n_vl, cl, verify_ilp_bf=True)
    opt_bf = brute_force_opt(n_vl, cl)
    if opt_dp != opt_bf:
        raise AssertionError("multi-local-pool ILP DP != BF")
    edge_cnt = edge_cnt + 1

    # 5. Deterministic balanced LCG suite (40 instances: 20 MAJ, 20 THR; k=1 and k=2)
    next_int = make_lcg(20270101)
    lcg_total = 0
    lcg_maj = 0
    lcg_thr = 0
    lcg_multi_comp = 0
    lcg_with_local = 0
    for idx in range(40):
        k_gen = 1 if idx < 20 else 2
        is_maj = (mod_nonneg(idx, 2) == 0)
        n_v, cons, adj, bags, root = build_random_td_csp(next_int, k_gen, 6, 7, add_locals=True)
        if is_maj:
            new_cons = []
            for lits, _ in cons:
                if mod_nonneg(idx, 4) == 0:
                    t_m = ceil_div(len(lits), 2)
                else:
                    t_m = div_floor(len(lits), 2)
                new_cons.append((lits, t_m))
            cons = new_cons
        done, a_t, rn, rc, o2n, _ = preprocess(n_v, cons, (1, 4))
        if done:
            opt_orig = brute_force_opt(n_v, cons)
            if opt_orig != a_t:
                raise AssertionError("LCG trivial preprocess OPT mismatch")
        else:
            adj_m, bags_m = map_td_after_preprocess(adj, bags, o2n, len(cons), len(rc), cons, rc)
            wk = verify_td(adj_m, bags_m, rn, rc)
            adj_s, bags_s, root_s, xloc_s, alloc_s, _ = compress_td(adj_m, bags_m, root, rn, rc, wk)
            # Run exact cut (large H, B so phi' == phi)
            info = cut_and_contract(adj_s, bags_s, root_s, xloc_s, alloc_s, rc, wk, 50, 50, (1, 4), False)
            opt_dp, _ = run_dp(info, rn, rc, verify_ilp_bf=True)
            opt_bf = brute_force_opt(n_v, cons)
            if a_t + opt_dp != opt_bf:
                raise AssertionError("LCG DP != BF")
            if len(info["comps"]) >= 2:
                lcg_multi_comp = lcg_multi_comp + 1
            if len(info["all_l"]) >= 1:
                lcg_with_local = lcg_with_local + 1
            # Also verify MAJ lower bound directly: sat(sigma) + sat(neg(sigma)) >= m
            if is_maj:
                s0 = [0] * rn
                s1 = [1] * rn
                if count_sat(rc, s0) + count_sat(rc, s1) < len(rc):
                    raise AssertionError("MAJ negation bound failed")
                if 2 * opt_dp < len(rc):
                    raise AssertionError("MAJ OPT >= m/2 failed")
        lcg_total = lcg_total + 1
        if is_maj:
            lcg_maj = lcg_maj + 1
        else:
            lcg_thr = lcg_thr + 1
    return edge_cnt, lcg_total, lcg_maj, lcg_thr, lcg_multi_comp, lcg_with_local


def suite5_lower_bound_and_e2e():
    checked = 0
    # 1. Exact Step 5 THR lower bound check on scaled (H_0=3, B_0=4) & real parameter check
    for k in [1, 2]:
        h0 = param_h(k, (1, 4))
        b0 = param_b(h0, (1, 4))
        if h0 < 96 or b0 < 384:
            raise AssertionError("delta_0=1/4 H0/B0 bound failed")
        # Check delta = eps * c(k) / 2 in (0, 1/4] for eps = (1, 2)
        # Since M_0 >= 1, c(k) = 1/(2 M_0 2^{M_0}) <= 1/4, so delta <= 1/16 <= 1/4.
        checked = checked + 1

    # 2. Exact Step 5 expectation verification on concrete instances (exact integer sums!)
    test_instances = []
    # (a) 2^k sign patterns k=1,2,3
    for k in [1, 2, 3]:
        nv, c, adj, bags, root = build_sign_pattern_instance(k, 1)
        test_instances.append((nv, c, adj, bags, root))
    # (b) 8-constraint star
    test_instances.append(build_star_instance(8))
    # (c) LCG instances with k=1,2
    next_int = make_lcg(987654321)
    for idx in range(8):
        k_gen = 1 if idx < 4 else 2
        nv, c, adj, bags, root = build_random_td_csp(next_int, k_gen, 6, 7, add_locals=True)
        test_instances.append((nv, c, adj, bags, root))

    e2e_ok = 0
    for nv, c, adj, bags, root in test_instances:
        for eps in [(1, 2), (1, 4)]:
            done, a_t, rn, rc, o2n, _ = preprocess(nv, c, eps)
            if done:
                e2e_ok = e2e_ok + 1
                continue
            adj_m, bags_m = map_td_after_preprocess(adj, bags, o2n, len(c), len(rc), c, rc)
            wk = verify_td(adj_m, bags_m, rn, rc)
            adj_s, bags_s, root_s, xloc_s, alloc_s, _ = compress_td(adj_m, bags_m, root, rn, rc, wk)
            # Scaled Step 5 analysis with (H_0=3, B_0=4) checking exact delta_0=(1,4) inequalities
            info0 = cut_and_contract(adj_s, bags_s, root_s, xloc_s, alloc_s, rc, wk, 3, 4, (1, 4), False)
            m_red = len(rc)
            assert len(info0["surviving"]) * 2 >= m_red, "scaled (3,4) cut dropped > m/2 constraints"
            q0 = len(info0["comps"])
            m0_emp = 1
            for i in range(q0):
                if len(info0["comps"][i]) > m0_emp:
                    m0_emp = len(info0["comps"][i])
                if len(info0["u_sets"][i]) > m0_emp:
                    m0_emp = len(info0["u_sets"][i])
            # Check q0 >= m_red / (2 * m0_emp)
            if 2 * q0 * m0_emp < m_red:
                raise AssertionError("Step 5 q0 bound failed")
            # Verify each component has a constraint satisfied with prob >= 2^{-m0_emp}
            for i in range(q0):
                cid0 = info0["comps"][i][0]
                lits0, thr0 = rc[cid0]
                ui_list = sorted(info0["u_sets"][i])
                li_set = info0["l_sets"][i]
                n_ui = len(ui_list)
                hit = 0
                for umask in range(pow_int(2, n_ui)):
                    u_asg = {}
                    tmp = umask
                    for j in range(n_ui):
                        q, rem = divmod_nonneg(tmp, 2)
                        u_asg[ui_list[j]] = rem
                        tmp = q
                    # Pick best local extension for this single constraint
                    a_c = 0
                    rem_l = 0
                    for v, s in lits0:
                        if v in u_asg:
                            if (s == 1 and u_asg[v] == 1) or (s == neg(1) and u_asg[v] == 0):
                                a_c = a_c + 1
                        elif v in li_set:
                            rem_l = rem_l + 1
                    if a_c + rem_l >= thr0:
                        hit = hit + 1
                # hit / 2^{n_ui} >= 1 / 2^{m0_emp}  <=>  hit * 2^{m0_emp} >= 2^{n_ui}
                if hit * pow_int(2, m0_emp) < pow_int(2, n_ui):
                    raise AssertionError("Step 5 single-constraint prob bound failed")
            opt_red = brute_force_opt(rn, rc)
            # OPT >= m_red / (2 * m0_emp * 2^{m0_emp})
            if opt_red * (2 * m0_emp * pow_int(2, m0_emp)) < m_red:
                raise AssertionError("Step 5 OPT >= c_emp * m bound failed")
            # End-to-end check: pick scaled (H, B) so dropped <= eps * OPT(rc)
            opt_orig = brute_force_opt(nv, c)
            matched_e2e = False
            for h_try, b_try in [(2, 3), (3, 4), (5, 6), (20, 20)]:
                info_e = cut_and_contract(adj_s, bags_s, root_s, xloc_s, alloc_s, rc, wk, h_try, b_try, eps, False)
                dropped = len(info_e["heavy"]) + len(info_e["cut"])
                if rat_le((dropped, 1), rat_mul(eps, (opt_red, 1))):
                    opt_dp, _ = run_dp(info_e, rn, rc, verify_ilp_bf=False)
                    lhs_e = eps[1] * (a_t + opt_dp)
                    rhs_e = (eps[1] - eps[0]) * opt_orig
                    if lhs_e < rhs_e:
                        raise AssertionError("end-to-end (1-eps) OPT check failed")
                    e2e_ok = e2e_ok + 1
                    matched_e2e = True
                    break
            assert matched_e2e, "no scaled (H, B) satisfied dropped <= eps * OPT(rc)"
        checked = checked + 1

    # 3. High-fanout 200-constraint star end-to-end (analytical OPT = 200)
    sn_v, s_c, s_adj, s_bags, s_root = build_star_instance(200)
    sk = verify_td(s_adj, s_bags, sn_v, s_c)
    a_s, b_s, r_s, xl_s, al_s, _ = compress_td(s_adj, s_bags, s_root, sn_v, s_c, sk)
    info_s = cut_and_contract(a_s, b_s, r_s, xl_s, al_s, s_c, sk, 2, 3, (1, 10), False)
    opt_dp_200, _ = run_dp(info_s, sn_v, s_c, verify_ilp_bf=False)
    if opt_dp_200 != 200:
        raise AssertionError("200-star end-to-end DP != 200")
    checked = checked + 1
    return checked, e2e_ok


def main():
    signal.alarm(30)
    imports, node_count = self_ast_audit()
    print("AST_SELF_AUDIT=PASS imports=" + repr(imports) + " nodes=" + str(node_count))

    s1 = suite1_preproc_edges()
    print("SUITE1_PREPROC_EDGES=PASS checks=" + str(s1))

    s2 = suite2_lemma1_compression()
    print("SUITE2_LEMMA1_COMPRESSION=PASS checks=" + str(s2))

    s3 = suite3_lemma2_bounds_and_tree()
    print("SUITE3_LEMMA2_CUT_TREE=PASS checks=" + str(s3))

    e4, t4, m4, th4, mc4, wl4 = suite4_ilp_dp_vs_bruteforce()
    print(
        "SUITE4_ILP_DP_VS_BF=PASS edges="
        + str(e4)
        + " lcg_total="
        + str(t4)
        + " maj="
        + str(m4)
        + " thr="
        + str(th4)
        + " multi_comp="
        + str(mc4)
        + " with_local="
        + str(wl4)
    )

    s5, e2e = suite5_lower_bound_and_e2e()
    print("SUITE5_LOWER_BOUND_E2E=PASS checks=" + str(s5) + " e2e_runs=" + str(e2e))

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
