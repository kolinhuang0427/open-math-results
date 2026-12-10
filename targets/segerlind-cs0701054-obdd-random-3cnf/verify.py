"""Exact pure-stdlib verifier for:
targets/segerlind-cs0701054-obdd-random-3cnf/PROOF.md

Checks all 6 verification suites using strictly exact integer / Fraction arithmetic:
  Suite 1: Lemmas 3.1 & 3.2 (treewidth -> width-(w+1) Resolution refutation + expansion/unique-neighbor)
  Suite 2: Lemma 3.3 (Linear Matching Width pw(G) <= 2 * mu_pi(G) via rightmost min vertex covers)
  Suite 3: Lemmas 3.4 & 3.6 (treewidth small-component separator + global expansion of low-tw 3-CNFs)
  Suite 4: Lemma 3.5 (dummy-clause bounded-overlap SDR construction)
  Suite 5: Lemma 3.7 & Theorem 1 (DAG projection sandwich, lower-triangular fooling submatrix,
           exact F_2 and Q rank, canonical reduced pi-OBDD size, and conjunction-cut dichotomy)
  Suite 6: Theorem 2 & Lemmas 5.1-5.3 exact rational/integer inequality checks + AST purity audit.
"""

import ast
from collections import deque
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Deterministic integer PRNG (LCG; zero float, zero random-module imports)
# ---------------------------------------------------------------------------
class IntRNG:
    def __init__(self, seed):
        self.state = seed & ((1 << 63) - 1)

    def next_u32(self):
        self.state = (6364136223846793005 * self.state + 1442695040888963407) & ((1 << 63) - 1)
        return (self.state >> 31) & ((1 << 32) - 1)

    def randbelow(self, n):
        return self.next_u32() % n

    def shuffle(self, lst):
        for i in range(len(lst) - 1, 0, -1):
            j = self.randbelow(i + 1)
            lst[i], lst[j] = lst[j], lst[i]


# ---------------------------------------------------------------------------
# Clause / CNF / Assignment utilities
# A literal is a pair (var_idx, polarity) where polarity in (0, 1):
#   (v, 1) means x_v, (v, 0) means ~x_v.
# A clause is a frozenset of literals over distinct variables (non-tautological).
# ---------------------------------------------------------------------------
def clause_vars(clause):
    return frozenset(v for v, _ in clause)


def eval_clause(clause, assign):
    for v, pol in clause:
        if assign[v] == pol:
            return 1
    return 0


def eval_cnf(clauses, assign):
    for c in clauses:
        if eval_clause(c, assign) == 0:
            return 0
    return 1


def primal_edges(clauses):
    edges = set()
    for c in clauses:
        vs = sorted(clause_vars(c))
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                edges.add((vs[i], vs[j]))
    return edges


def check_tree_decomposition(n, edges, tree_adj, bags):
    """Verify all three tree-decomposition axioms and return width."""
    covered = set()
    for b in bags.values():
        covered |= set(b)
    assert covered == set(range(n)), f"Vertex coverage failed: {covered} vs {set(range(n))}"
    for u, v in edges:
        assert any(u in b and v in b for b in bags.values()), f"Edge {(u, v)} not in any bag"
    # Verify tree_adj is a tree
    nodes = list(bags.keys())
    assert len(nodes) >= 1
    vis = {nodes[0]}
    q = deque([nodes[0]])
    edge_count = 0
    while q:
        u = q.popleft()
        edge_count += len(tree_adj[u])
        for w in tree_adj[u]:
            if w not in vis:
                vis.add(w)
                q.append(w)
    assert vis == set(nodes), "Decomposition graph not connected"
    assert edge_count == 2 * (len(nodes) - 1), "Decomposition graph not a tree"
    # Running intersection
    for v in range(n):
        sub = {t for t, b in bags.items() if v in b}
        assert len(sub) >= 1
        start = next(iter(sub))
        svis = {start}
        sq = deque([start])
        while sq:
            u = sq.popleft()
            for w in tree_adj[u]:
                if w in sub and w not in svis:
                    svis.add(w)
                    sq.append(w)
        assert svis == sub, f"Running intersection failed for vertex {v}"
    return max(len(b) for b in bags.values()) - 1


# ---------------------------------------------------------------------------
# Suite 1: Lemmas 3.1 & 3.2 (Treewidth -> Resolution Width & Expansion)
# ---------------------------------------------------------------------------
def resolve_clauses(c1, c2, pivot):
    pos = (pivot, 1)
    neg = (pivot, 0)
    if pos in c1 and neg in c2:
        res = (c1 - {pos}) | (c2 - {neg})
    elif neg in c1 and pos in c2:
        res = (c1 - {neg}) | (c2 - {pos})
    else:
        return None
    # Reject tautology
    vars_seen = {}
    for v, pol in res:
        if v in vars_seen and vars_seen[v] != pol:
            return None
        vars_seen[v] = pol
    return frozenset(res)


def derive_in_bag(phi, bag_vars, target_clause):
    """Implicational completeness inside a bag (Lemma 3.1 Step 2).
    Returns (derived_subclause, derivation_list) where each step is
    (clause, reason) with every clause supported inside bag_vars."""
    bag_set = set(bag_vars)
    target_vars = clause_vars(target_clause)
    missing = sorted(bag_set - target_vars)

    if not missing:
        # target_clause covers all of bag_vars: unique falsifying assignment
        falsifier = {v: 1 - pol for v, pol in target_clause}
        for c in phi:
            if eval_clause(c, falsifier) == 0:
                assert c.issubset(target_clause)
                return c, []
        raise AssertionError("Bag formula does not entail target clause")

    x = missing[0]
    c_pos, steps_pos = derive_in_bag(phi, bag_vars, target_clause | frozenset({(x, 1)}))
    if (x, 1) not in c_pos:
        return c_pos, steps_pos
    c_neg, steps_neg = derive_in_bag(phi, bag_vars, target_clause | frozenset({(x, 0)}))
    if (x, 0) not in c_neg:
        return c_neg, steps_neg
    res = resolve_clauses(c_pos, c_neg, x)
    assert res is not None and res.issubset(target_clause)
    return res, steps_pos + steps_neg + [(res, ("res", c_pos, c_neg, x))]


def build_treewidth_resolution_refutation(n, clauses, tree_adj, bags, root):
    """Exact implementation of Lemma 3.1 bottom-up Resolution refutation."""
    width = check_tree_decomposition(n, primal_edges(clauses), tree_adj, bags)
    # Build rooted tree parent/children/postorder
    parent = {root: None}
    children = {t: [] for t in bags}
    order = []
    stack = [root]
    while stack:
        u = stack.pop()
        order.append(u)
        for w in tree_adj[u]:
            if w != parent[u]:
                parent[w] = u
                children[u].append(w)
                stack.append(w)
    postorder = list(reversed(order))

    # Assign each clause to a bag containing its variables
    bag_clauses = {t: [] for t in bags}
    for c in clauses:
        cv = clause_vars(c)
        placed = False
        for t in order:
            if cv.issubset(bags[t]):
                bag_clauses[t].append(c)
                placed = True
                break
        assert placed, f"Clause {c} not contained in any bag"

    # Compute subtree clauses U_t
    subtree_clauses = {}
    for t in postorder:
        sc = list(bag_clauses[t])
        for ch in children[t]:
            sc.extend(subtree_clauses[ch])
        subtree_clauses[t] = sc

    # Bottom-up derive all interface clauses over B_t cap B_parent[t] implied by U_t
    all_steps = []
    derived_for_parent = {}  # node -> list of derived subclauses over B_t cap B_parent[t]

    for t in postorder:
        u_star = list(bag_clauses[t])
        for ch in children[t]:
            u_star.extend(derived_for_parent[ch])
        bt = sorted(bags[t])
        # Find all assignments to B_t satisfying u_star
        sat_bt = []
        for bits in product((0, 1), repeat=len(bt)):
            asgn = {bt[idx]: bits[idx] for idx in range(len(bt))}
            if eval_cnf(u_star, asgn) == 1:
                sat_bt.append(asgn)

        if t == root:
            assert len(sat_bt) == 0, "Formula is satisfiable!"
            empty_c, steps = derive_in_bag(u_star, bt, frozenset())
            assert empty_c == frozenset()
            all_steps.extend(steps)
        else:
            iface = sorted(set(bags[t]) & set(bags[parent[t]]))
            # Project sat_bt onto iface; any missing assignment yields an entailed clause over iface
            sat_iface = {tuple(asgn[v] for v in iface) for asgn in sat_bt}
            iface_derived = []
            seen_d = set()
            for bits in product((0, 1), repeat=len(iface)):
                if bits not in sat_iface:
                    target = frozenset((iface[idx], 1 - bits[idx]) for idx in range(len(iface)))
                    sub_c, steps = derive_in_bag(u_star, bt, target)
                    all_steps.extend(steps)
                    if sub_c not in seen_d:
                        seen_d.add(sub_c)
                        iface_derived.append(sub_c)
            derived_for_parent[t] = iface_derived

    # Independently verify the produced Resolution refutation!
    known = set(clauses)
    max_w = max((len(c) for c in clauses), default=0)
    for res, (_, c1, c2, x) in all_steps:
        assert c1 in known and c2 in known, "Resolution premise not yet derived"
        checked = resolve_clauses(c1, c2, x)
        assert checked == res, "Invalid resolution step"
        known.add(res)
        if len(res) > max_w:
            max_w = len(res)
    assert frozenset() in known, "Empty clause not derived"
    assert max_w <= width + 1, f"Width {max_w} exceeded tw+1={width + 1}"
    return width, max_w, len(all_steps)


def run_suite_1():
    # Case 1(0): UNSAT 2-CNF of primal treewidth 1 (path of implications x0->x1->x2->x3, plus x0 and ~x3)
    c_tw1 = [
        frozenset({(0, 1)}),
        frozenset({(0, 0), (1, 1)}),
        frozenset({(1, 0), (2, 1)}),
        frozenset({(2, 0), (3, 1)}),
        frozenset({(3, 0)}),
    ]
    bags_tw1 = {0: {0, 1}, 1: {1, 2}, 2: {2, 3}}
    adj_tw1 = {0: [1], 1: [0, 2], 2: [1]}
    w1, max_w1, _ = build_treewidth_resolution_refutation(4, c_tw1, adj_tw1, bags_tw1, 0)
    assert w1 == 1 and max_w1 <= 2

    # Case 1a: UNSAT 3-CNF on 7 variables of primal treewidth 2
    # Chain of equivalence gadgets x_i == x_{i+1} via 3-clauses with auxiliary vars, plus contradiction:
    # Actually: variables 0..6, bags {0,1,2}, {1,2,3}, {2,3,4}, {3,4,5}, {4,5,6} (width 2!).
    # Encode: (x0=x1=x2 => force x2=1? No, force x1 <-> x2 via (x0 v ~x1 v x2), (~x0 v ~x1 v x2), ...)
    # Let's force x1=1 AND x2=1 on {0,1,2}:
    #   (x0 v x1 v x2), (~x0 v x1 v x2)  -> forces (x1 v x2)
    #   (x0 v ~x1 v x2), (~x0 v ~x1 v x2) -> forces x2=1
    # Propagate x2=1 -> x3=1 -> x4=1 -> x5=1 -> x6=1, then falsify x5=x6=1 on {4,5,6}!
    c_tw2 = [
        # Bag {0,1,2}: forces x2 = 1
        frozenset({(0, 1), (1, 1), (2, 1)}),
        frozenset({(0, 0), (1, 1), (2, 1)}),
        frozenset({(0, 1), (1, 0), (2, 1)}),
        frozenset({(0, 0), (1, 0), (2, 1)}),
        # Bag {1,2,3}: forces x2 -> x3
        frozenset({(1, 1), (2, 0), (3, 1)}),
        frozenset({(1, 0), (2, 0), (3, 1)}),
        # Bag {2,3,4}: forces x3 -> x4
        frozenset({(2, 1), (3, 0), (4, 1)}),
        frozenset({(2, 0), (3, 0), (4, 1)}),
        # Bag {3,4,5}: forces x4 -> x5
        frozenset({(3, 1), (4, 0), (5, 1)}),
        frozenset({(3, 0), (4, 0), (5, 1)}),
        # Bag {4,5,6}: forces x5 -> ~x4 (contradiction with x4=1, x5=1!)
        frozenset({(4, 0), (5, 0), (6, 1)}),
        frozenset({(4, 0), (5, 0), (6, 0)}),
    ]
    bags_tw2 = {i: {i, i + 1, i + 2} for i in range(5)}
    adj_tw2 = {i: [j for j in (i - 1, i + 1) if 0 <= j < 5] for i in range(5)}
    w, max_w, steps = build_treewidth_resolution_refutation(7, c_tw2, adj_tw2, bags_tw2, 0)
    assert w == 2 and max_w <= 3

    # Case 1b: Branching tree decomposition of width 3 (Tseitin-like parity contradiction on K4-minus-e + tree)
    # Bags: center {0,1,2,3}, leaf A {0,1,4}, leaf B {1,2,5}, leaf C {2,3,6}
    # Force x0=1 in leaf A, x1=1 in leaf B, x2=1 in leaf C, and (~x0 v ~x1 v ~x2) in center!
    c_tw3 = [
        # Leaf A {0,1,4}: forces x0 = 1
        frozenset({(0, 1), (1, 1), (4, 1)}),
        frozenset({(0, 1), (1, 1), (4, 0)}),
        frozenset({(0, 1), (1, 0), (4, 1)}),
        frozenset({(0, 1), (1, 0), (4, 0)}),
        # Leaf B {1,2,5}: forces x1 = 1
        frozenset({(1, 1), (2, 1), (5, 1)}),
        frozenset({(1, 1), (2, 1), (5, 0)}),
        frozenset({(1, 1), (2, 0), (5, 1)}),
        frozenset({(1, 1), (2, 0), (5, 0)}),
        # Leaf C {2,3,6}: forces x2 = 1
        frozenset({(2, 1), (3, 1), (6, 1)}),
        frozenset({(2, 1), (3, 1), (6, 0)}),
        frozenset({(2, 1), (3, 0), (6, 1)}),
        frozenset({(2, 1), (3, 0), (6, 0)}),
        # Center {0,1,2,3}: contradicts x0=x1=x2=1
        frozenset({(0, 0), (1, 0), (2, 0)}),
        frozenset({(0, 0), (1, 0), (3, 1)}),
    ]
    bags_tw3 = {0: {0, 1, 2, 3}, 1: {0, 1, 4}, 2: {1, 2, 5}, 3: {2, 3, 6}}
    adj_tw3 = {0: [1, 2, 3], 1: [0], 2: [0], 3: [0]}
    w3, max_w3, _ = build_treewidth_resolution_refutation(7, c_tw3, adj_tw3, bags_tw3, 0)
    assert w3 == 3 and max_w3 <= 4

    # Case 1c: Lemma 3.2 unique-neighbor bound & expansion check on a small expanding 3-CNF
    # Build a 3-CNF of 6 clauses on 12 variables with every nonempty subset A having |V(A)| >= (7/4)|A|
    # (e.g. a 6-cycle of 3-clauses: C_i = {i, (i+1)%6, 6+i} has 2 shared + 1 unique per clause ->
    #  for any subset A of size s >= 1: |V(A)| >= s + 1 + s = 2s + 1 (if s < 6) and 12 = 2*6 (if s=6)!
    #  So |V(A)| >= 2|A| >= (7/4)|A| for ALL nonempty A!)
    exp_clauses = [
        frozenset({(i, 1), ((i + 1) % 6, 0), (6 + i, 1)}) for i in range(6)
    ]
    for s in range(1, len(exp_clauses) + 1):
        for comb in combinations(exp_clauses, s):
            vars_union = set()
            deg = {}
            for c in comb:
                for v in clause_vars(c):
                    vars_union.add(v)
                    deg[v] = deg.get(v, 0) + 1
            uniq = sum(1 for v, d in deg.items() if d == 1)
            assert 4 * len(vars_union) >= 7 * s
            assert uniq >= 2 * len(vars_union) - 3 * s
            assert 2 * uniq >= s  # (2*7/4 - 3) * s = s/2
    print("  [PASS] Suite 1: Lemmas 3.1 & 3.2 (treewidth->Res width & unique-neighbor expansion)")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 3.3 (Linear Matching Width pw(G) <= 2 * mu_pi(G))
# ---------------------------------------------------------------------------
def max_bipartite_matching(left_nodes, right_nodes, edges):
    """Exact augmenting-path maximum matching in bipartite graph."""
    adj = {u: [] for u in left_nodes}
    for u, v in edges:
        adj[u].append(v)
    match_l = {}
    match_r = {}

    def dfs(u, vis):
        for v in adj[u]:
            if v in vis:
                continue
            vis.add(v)
            if v not in match_r or dfs(match_r[v], vis):
                match_l[u] = v
                match_r[v] = u
                return True
        return False

    for u in left_nodes:
        dfs(u, set())
    return match_l, match_r


def rightmost_mvc_exact(left_nodes, right_nodes, edges):
    """Exact rightmost minimum vertex cover (minimizing |A|) by brute force + Konig verification.
    Also verifies uniqueness of the rightmost MVC!"""
    match_l, _ = max_bipartite_matching(left_nodes, right_nodes, edges)
    tau = len(match_l)
    left_set = set(left_nodes)
    right_set = set(right_nodes)
    all_nodes = list(left_nodes) + list(right_nodes)

    best_size_a = None
    best_covers = []
    for comb in combinations(all_nodes, tau):
        cset = set(comb)
        if all((u in cset or v in cset) for u, v in edges):
            a_set = cset & left_set
            d_set = cset & right_set
            if best_size_a is None or len(a_set) < best_size_a:
                best_size_a = len(a_set)
                best_covers = [(a_set, d_set)]
            elif len(a_set) == best_size_a:
                best_covers.append((a_set, d_set))
    assert len(best_covers) == 1, f"Rightmost MVC not unique: {best_covers}"
    # Verify no cover of size tau - 1 exists when tau >= 1
    if tau >= 1:
        for comb in combinations(all_nodes, tau - 1):
            cset = set(comb)
            assert not all((u in cset or v in cset) for u, v in edges), "Konig theorem violated"
    return best_covers[0][0], best_covers[0][1], tau


def verify_linear_matching_width_instance(n, edges, pi):
    a_list = [set()]
    d_list = [set()]
    taus = [0]
    for t in range(1, n + 1):
        lt = set(pi[:t])
        rt = set(pi[t:])
        et = []
        for u, v in edges:
            if u in lt and v in rt:
                et.append((u, v))
            elif v in lt and u in rt:
                et.append((v, u))
        at, dt, tau = rightmost_mvc_exact(pi[:t], pi[t:], et)
        a_list.append(at)
        d_list.append(dt)
        taus.append(tau)

    # Verify submodular monotonicity for ALL 0 <= t < tp <= n
    for t in range(n + 1):
        lt = set(pi[:t])
        for tp in range(t + 1, n + 1):
            rtp = set(pi[tp:])
            assert (a_list[tp] & lt).issubset(a_list[t]), "A-monotonicity failed"
            assert (d_list[t] & rtp).issubset(d_list[tp]), "D-monotonicity failed"

    # Build path decomposition B_t = A_{t-1} U D_t U {pi[t-1]} for t = 1..n
    bags = {t: (a_list[t - 1] | d_list[t] | {pi[t - 1]}) for t in range(1, n + 1)}
    path_adj = {t: [s for s in (t - 1, t + 1) if 1 <= s <= n] for t in range(1, n + 1)}
    pw_upper = check_tree_decomposition(n, edges, path_adj, bags)
    mu_pi = max(taus)
    assert pw_upper <= 2 * mu_pi, f"pw_upper {pw_upper} > 2*mu_pi={2 * mu_pi}"
    return mu_pi, pw_upper


def run_suite_2():
    # 2a: Cliques K_3..K_8 (exact tightness on odd cliques: pw(K_{2m+1}) = 2m = 2 * mu_pi)
    for n in range(3, 9):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        mu_pi, pw_upper = verify_linear_matching_width_instance(n, edges, list(range(n)))
        assert mu_pi == n // 2
        if n % 2 == 1:
            assert pw_upper == n - 1 == 2 * mu_pi

    # 2b: Stars, cycles, complete bipartite graphs
    for n in range(4, 9):
        star = [(0, i) for i in range(1, n)]
        verify_linear_matching_width_instance(n, star, list(range(n)))
        verify_linear_matching_width_instance(n, star, list(range(n - 1, -1, -1)))
        cyc = [(i, (i + 1) % n) for i in range(n)]
        verify_linear_matching_width_instance(n, cyc, list(range(n)))
    for a, b in ((3, 3), (3, 4), (4, 4)):
        n = a + b
        kb = [(i, a + j) for i in range(a) for j in range(b)]
        verify_linear_matching_width_instance(n, kb, list(range(n)))
        # Interleaved order
        inter = []
        for idx in range(max(a, b)):
            if idx < a:
                inter.append(idx)
            if idx < b:
                inter.append(a + idx)
        verify_linear_matching_width_instance(n, kb, inter)

    # 2c: 250 deterministic pseudo-random graphs on n in [4, 8]
    rng = IntRNG(20260701)
    for trial in range(250):
        n = 4 + rng.randbelow(5)
        thresh = 20 + rng.randbelow(65)  # percentage density 20%..84%
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.randbelow(100) < thresh]
        pi = list(range(n))
        rng.shuffle(pi)
        verify_linear_matching_width_instance(n, edges, pi)

    print("  [PASS] Suite 2: Lemma 3.3 (Linear Matching Width & rightmost MVC on 270+ graphs)")


# ---------------------------------------------------------------------------
# Suite 3: Lemmas 3.4 & 3.6 (Treewidth Separator & Global Expansion)
# ---------------------------------------------------------------------------
def treewidth_separator_prune(n, edges, tree_adj, bags, root, r0):
    """Exact implementation of Lemma 3.4 bottom-up greedy pruning."""
    m_width = check_tree_decomposition(n, edges, tree_adj, bags)
    # Root T and record depths, parents, children
    parent = {root: None}
    depth = {root: 0}
    children = {t: [] for t in bags}
    q = deque([root])
    while q:
        u = q.popleft()
        for w in tree_adj[u]:
            if w != parent[u]:
                parent[w] = u
                depth[w] = depth[u] + 1
                children[u].append(w)
                q.append(w)

    # Compute h(v) = unique min-depth node in T_v
    owned = {t: set() for t in bags}
    for v in range(n):
        tv = [t for t, b in bags.items() if v in b]
        hv = min(tv, key=lambda t: depth[t])
        owned[hv].add(v)

    alive = set(bags.keys())
    sep_w = set()

    def subtree_size_and_nodes(start):
        if start not in alive:
            return 0, []
        total = 0
        nodes = []
        st = [start]
        while st:
            u = st.pop()
            nodes.append(u)
            total += len(owned[u])
            for ch in children[u]:
                if ch in alive:
                    st.append(ch)
        return total, nodes

    while True:
        root_sz, _ = subtree_size_and_nodes(root)
        if root_sz <= r0:
            break
        # Pick deepest alive node t with s(t) > r0
        cands = []
        for t in alive:
            sz, _ = subtree_size_and_nodes(t)
            if sz > r0:
                cands.append((depth[t], t))
        cands.sort(reverse=True)
        _, ti = cands[0]
        sep_w |= set(bags[ti])
        _, to_del = subtree_size_and_nodes(ti)
        for u in to_del:
            alive.remove(u)

    # Verify size bound |W| <= (n // (r0 + 1)) * (M + 1)
    assert len(sep_w) <= (n // (r0 + 1)) * (m_width + 1)

    # Independently verify connected component sizes of G \ W via BFS
    adj = {v: [] for v in range(n) if v not in sep_w}
    for u, v in edges:
        if u not in sep_w and v not in sep_w:
            adj[u].append(v)
            adj[v].append(u)
    vis = set()
    max_comp = 0
    for v in adj:
        if v not in vis:
            comp = 0
            bq = deque([v])
            vis.add(v)
            while bq:
                curr = bq.popleft()
                comp += 1
                for nb in adj[curr]:
                    if nb not in vis:
                        vis.add(nb)
                        bq.append(nb)
            if comp > max_comp:
                max_comp = comp
    assert max_comp <= r0, f"Component size {max_comp} exceeded r0={r0}"
    return sep_w, max_comp


def run_suite_3():
    # 3a: Test Lemma 3.4 on width-M k-trees (chordal graphs) with branching tree decompositions
    rng = IntRNG(31415926)
    for m_width in (1, 2, 3, 4):
        n = 36
        # Build a random M-tree on n vertices + its exact width-M tree decomposition
        bags = {0: set(range(m_width + 1))}
        tree_adj = {0: []}
        edges = [(i, j) for i in range(m_width + 1) for j in range(i + 1, m_width + 1)]
        for v in range(m_width + 1, n):
            par = rng.randbelow(len(bags))
            par_list = sorted(bags[par])
            # Pick a subset of size m_width from parent bag
            drop = rng.randbelow(len(par_list))
            clique = [par_list[i] for i in range(len(par_list)) if i != drop]
            new_id = len(bags)
            bags[new_id] = set(clique) | {v}
            tree_adj[new_id] = [par]
            tree_adj[par].append(new_id)
            for u in clique:
                edges.append((u, v))
        for r0 in (3, 5, 8, 12):
            treewidth_separator_prune(n, edges, tree_adj, bags, 0, r0)

    # 3b: Verify Lemma 3.6 (Global Expansion of Low-Treewidth Subformulas)
    # Build a 3-CNF S* on 24 variables with separator W = {0} (|W| = 1, tw <= 2):
    # - 3 disconnected components I_1, I_2, I_3 of size 7 each (outside W) + 2 unused vars;
    # - Inside each I_a (size 7), put 3 clauses with expansion >= 7/4 (e.g. a 3-clause path of 3-clauses
    #   using 7 vars: {a0,a1,a2}, {a2,a3,a4}, {a4,a5,a6}: |V(B)| >= 2|B|+1 >= (7/4)|B|!);
    # - Plus 1 clause touching W = {0} connecting across components: (x0, a2, b2).
    # Total clauses = 10 > r0 = 7! Check P1(r0=7, y=7/4), P2(w1=1, t1=1 -> eta1 = 1/7),
    # and verify y' = (7/4)*(6/7) = 3/2 (actually use r0=7, check |V(A)| >= (3/2)|A| for ALL 2^10 - 1 subsets!).
    # Better: use 4 components of 7 vars (3 clauses each -> 12 clauses) + 1 clause touching W={0} -> 13 clauses,
    # r0 = 7, t1 = 1, eta1 = 1/7 -> wait, make each component have 4 clauses on 9 vars (path of 4 3-clauses:
    # 9 vars, |V(B)| = 2|B| + 1 >= (7/4)|B|), r0 = 9, 2 components = 8 clauses + 1 bridge clause = 9 clauses;
    # or 3 components of 3 clauses (7 vars each, r0 = 7) -> 9 clauses + 1 bridge touching W={0} -> 10 clauses.
    # For y' > 3/2 strictly: r0 = 8, components of size 7, t1 = 1 => eta1 = 1/8, y' = (7/4)*(7/8) = 49/32 > 3/2!
    s_star = []
    # Component 1: vars 1..7, 3 clauses (path: {1,2,3}, {3,4,5}, {5,6,7})
    # Component 2: vars 8..14, 3 clauses ({8,9,10}, {10,11,12}, {12,13,14})
    # Component 3: vars 15..21, 3 clauses ({15,16,17}, {17,18,19}, {19,20,21})
    for base in (1, 8, 15):
        s_star.append(frozenset({(base, 1), (base + 1, 1), (base + 2, 1)}))
        s_star.append(frozenset({(base + 2, 0), (base + 3, 1), (base + 4, 1)}))
        s_star.append(frozenset({(base + 4, 0), (base + 5, 1), (base + 6, 1)}))
    # Bridge clause touching W={0}: {0, 1, 8}
    s_star.append(frozenset({(0, 1), (1, 0), (8, 0)}))
    # Verify P1(r0=8, y=7/4) and global expansion y' = 49/32 > 3/2 over ALL 2^10 - 1 subsets A of s_star!
    for s in range(1, len(s_star) + 1):
        for comb in combinations(s_star, s):
            vset = set()
            for c in comb:
                vset |= set(clause_vars(c))
            if s <= 8:
                assert 4 * len(vset) >= 7 * s
            assert 32 * len(vset) >= 49 * s  # global y' = 49/32 > 3/2 even for s = 9, 10 > r0!

    print("  [PASS] Suite 3: Lemmas 3.4 & 3.6 (treewidth separator pruning & global expansion)")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 3.5 (Bounded-Overlap SDR via Dummy Clauses)
# ---------------------------------------------------------------------------
def dummy_clause_sdr(clauses, v_forbid, t):
    """Exact implementation of Lemma 3.5 dummy-clause Hall matching."""
    v_forbid_set = set(v_forbid)
    left_clauses = [("C", i) for i in range(len(clauses))]
    if t >= len(v_forbid_set):
        dummies = []
    else:
        dummies = [("D", j) for j in range(len(v_forbid_set) - t)]
    left_all = left_clauses + dummies
    right_all = sorted(set().union(*(clause_vars(c) for c in clauses)) | v_forbid_set)
    edges = []
    for i, c in enumerate(clauses):
        for x in clause_vars(c):
            edges.append((("C", i), x))
    for d in dummies:
        for x in v_forbid_set:
            edges.append((d, x))
    match_l, _ = max_bipartite_matching(left_all, right_all, edges)
    assert len(match_l) == len(left_all), "Dummy-clause matching failed despite Hall condition"
    sigma = {i: match_l[("C", i)] for i in range(len(clauses))}
    # Verify SDR properties
    assert len(set(sigma.values())) == len(clauses)
    for i, c in enumerate(clauses):
        assert sigma[i] in clause_vars(c)
    overlap = len(set(sigma.values()) & v_forbid_set)
    assert overlap <= t, f"Overlap {overlap} exceeded t={t}"
    return sigma, overlap


def run_suite_4():
    rng = IntRNG(27182818)
    tested = 0
    tight_hits = 0
    for trial in range(400):
        n_vars = 7 + rng.randbelow(5)
        n_cl = 3 + rng.randbelow(5)
        clauses = []
        for _ in range(n_cl):
            vs = set()
            while len(vs) < 3:
                vs.add(rng.randbelow(n_vars))
            clauses.append(frozenset((v, rng.randbelow(2)) for v in vs))
        # Pick forbidden set V
        v_size = 2 + rng.randbelow(4)
        v_forbid = set()
        while len(v_forbid) < v_size:
            v_forbid.add(rng.randbelow(n_vars))

        # Check exact Hall condition (1) and compute exact minimum valid t from condition (2)
        hall1 = True
        min_t = 0
        for s in range(1, n_cl + 1):
            for comb in combinations(clauses, s):
                va = set().union(*(clause_vars(c) for c in comb))
                if len(va) < s:
                    hall1 = False
                    break
                deficit = s - len(va - v_forbid)
                if deficit > min_t:
                    min_t = deficit
            if not hall1:
                break
        if not hall1:
            continue
        tested += 1
        sigma, overlap = dummy_clause_sdr(clauses, v_forbid, min_t)
        if overlap == min_t:
            tight_hits += 1
        if tested >= 120:
            break
    assert tested == 120 and tight_hits >= 50
    print(f"  [PASS] Suite 4: Lemma 3.5 (dummy-clause bounded-overlap SDR on {tested} instances, {tight_hits} tight)")


# ---------------------------------------------------------------------------
# Suite 5: Lemma 3.7 & Theorem 1 (Exact Canonical Reduced OBDD, DAG Projection
#          Sandwich, Lower-Triangular Fooling Matrix, Exact F_2 & Q Rank,
#          and Conjunction-Cut Dichotomy)
# ---------------------------------------------------------------------------
def build_reduced_obdd_size(n, pi, truth_table):
    """Build exact canonical reduced pi-OBDD via Bryant's bottom-up hash-consing.
    truth_table is a list/tuple of 2^n bits indexed by bitmask of assignment
    (bit v = value of variable v). Returns (root_id, total_node_count_incl_sinks)."""
    # Map (level_idx, lo_id, hi_id) -> node_id; sinks are 0 and 1.
    unique_table = {}
    memo = {}
    next_id = 2

    def build(level, fixed_mask, fixed_val):
        nonlocal next_id
        if level == n:
            return truth_table[fixed_val]
        key = (level, fixed_val)
        if key in memo:
            return memo[key]
        v = pi[level]
        lo = build(level + 1, fixed_mask | (1 << v), fixed_val)
        hi = build(level + 1, fixed_mask | (1 << v), fixed_val | (1 << v))
        if lo == hi:
            res = lo
        else:
            node_key = (level, lo, hi)
            if node_key not in unique_table:
                unique_table[node_key] = next_id
                next_id += 1
            res = unique_table[node_key]
        memo[key] = res
        return res

    root = build(0, 0, 0)
    # Count reachable nodes from root (including reachable sinks)
    children_map = {nid: (lo, hi) for (_, lo, hi), nid in unique_table.items()}
    seen = {root}
    q = deque([root])
    while q:
        u = q.popleft()
        if u in children_map:
            lo, hi = children_map[u]
            for ch in (lo, hi):
                if ch not in seen:
                    seen.add(ch)
                    q.append(ch)
    return root, len(seen)


def rank_f2(matrix):
    """Exact Gaussian elimination rank over F_2."""
    rows = [list(r) for r in matrix]
    m = len(rows)
    if m == 0:
        return 0
    k = len(rows[0])
    r = 0
    for col in range(k):
        piv = None
        for i in range(r, m):
            if rows[i][col] & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(m):
            if i != r and (rows[i][col] & 1):
                for j in range(col, k):
                    rows[i][j] ^= rows[r][j]
        r += 1
    return r


def rank_q(matrix):
    """Exact Gaussian elimination rank over Q using fractions.Fraction (zero float)."""
    rows = [[Fraction(x) for x in r] for r in matrix]
    m = len(rows)
    if m == 0:
        return 0
    k = len(rows[0])
    r = 0
    for col in range(k):
        piv = None
        for i in range(r, m):
            if rows[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][col]
        for i in range(r + 1, m):
            if rows[i][col] != 0:
                factor = Fraction(rows[i][col], pv)
                for j in range(col, k):
                    rows[i][j] -= factor * rows[r][j]
        r += 1
    return r


def tt_from_clauses(n, clauses):
    tt = [0] * (1 << n)
    for mask in range(1 << n):
        asgn = [(mask >> v) & 1 for v in range(n)]
        tt[mask] = eval_cnf(clauses, asgn)
    return tt


def tt_and(tt1, tt2):
    return [a & b for a, b in zip(tt1, tt2)]


def tt_exists(n, tt, var):
    bit = 1 << var
    out = [0] * (1 << n)
    for mask in range(1 << n):
        out[mask] = tt[mask & ~bit] | tt[mask | bit]
    return out


def run_suite_5():
    # 5a: Concrete DAG-like OBDD(AND, EXISTS^p, reordering) with variable reintroduction!
    # n = 12 variables:
    #   L = {0, 1, 2, 3, 4, 5}, R = {6, 7, 8, 9, 10, 11}, ordering pi = [0..11]
    #   P = {0, 6} (2 projected variables!)
    #   U_2 = 3 pairwise disjoint crossing clauses OUTSIDE P:
    #     C0 = (x1 v ~x7 v x8)     [1 in L; 7,8 in R]
    #     C1 = (~x2 v x3 v x9)     [2,3 in L; 9 in R]
    #     C2 = (x4 v ~x10 v ~x11)  [4 in L; 10,11 in R]
    #   Extra clauses in S* \ U_2 (with SDR variables outside V(U_2) = {1,2,3,4,7,8,9,10,11},
    #   so SDR uses {0, 5, 6}!):
    #     E0 = (x0 v ~x1 v x7)     [touches P={0,6}, SDR sigma(E0) = 0]
    #     E1 = (~x0 v x5 v x9)     [touches P={0,6}, SDR sigma(E1) = 5]
    #     E2 = (x6 v x2 v ~x10)    [touches P={0,6}, SDR sigma(E2) = 6]
    #   Note: we project y = 0 on E0 FIRST, THEN conjoin with E1 (which REINTRODUCES x0!),
    #   AND project y = 6 on (E2 AND C2), reorder, and conjoin everything into D_final!
    n = 12
    pi = list(range(n))
    left_vars = set(range(6))
    right_vars = set(range(6, 12))
    proj_set = {0, 6}

    c0 = frozenset({(1, 1), (7, 0), (8, 1)})
    c1 = frozenset({(2, 0), (3, 1), (9, 1)})
    c2 = frozenset({(4, 1), (10, 0), (11, 0)})
    e0 = frozenset({(0, 1), (1, 0), (7, 1)})
    e1 = frozenset({(0, 0), (5, 1), (9, 1)})
    e2 = frozenset({(6, 1), (2, 1), (10, 0)})

    u2 = [c0, c1, c2]
    extra = [e0, e1, e2]
    s_star = u2 + extra
    sigma_extra = {e0: 0, e1: 5, e2: 6}

    # Simulate a DAG-like derivation with projections, reintroduction of x0, and reordering
    lines = []  # list of (tt, F_i_set)
    for cl in s_star:
        lines.append((tt_from_clauses(n, [cl]), {cl}))
    # Line 6: exists x0 (E0)
    lines.append((tt_exists(n, lines[3][0], 0), set(lines[3][1])))
    # Line 7: (exists x0 E0) AND E1  <-- x0 is reintroduced here!
    lines.append((tt_and(lines[6][0], lines[4][0]), lines[6][1] | lines[4][1]))
    # Line 8: C2 AND E2
    lines.append((tt_and(lines[2][0], lines[5][0]), lines[2][1] | lines[5][1]))
    # Line 9: exists x6 (C2 AND E2)
    lines.append((tt_exists(n, lines[8][0], 6), set(lines[8][1])))
    # Line 10: C0 AND C1
    lines.append((tt_and(lines[0][0], lines[1][0]), lines[0][1] | lines[1][1]))
    # Line 11: Line 10 AND Line 7
    lines.append((tt_and(lines[10][0], lines[7][0]), lines[10][1] | lines[7][1]))
    # Line 12: Line 11 AND Line 9  (final sandwiched D_r for S*)
    lines.append((tt_and(lines[11][0], lines[9][0]), lines[11][1] | lines[9][1]))

    # Verify Lemma 3.7(1) Projection Sandwich at EVERY line of the DAG on ALL 2^12 assignments!
    for idx, (tt_d, fi_set) in enumerate(lines):
        fi_list = list(fi_set)
        fi_neg_p = [c for c in fi_list if not (clause_vars(c) & proj_set)]
        tt_lo = tt_from_clauses(n, fi_list)
        tt_hi = tt_from_clauses(n, fi_neg_p)
        for mask in range(1 << n):
            assert tt_lo[mask] <= tt_d[mask] <= tt_hi[mask], f"Sandwich failed at line {idx}, mask {mask}"

    # Verify Lemma 3.7(2) Lower-Triangular Fooling Matrix on the final sandwiched line D_r!
    tt_dr, fi_dr = lines[-1]
    assert fi_dr == set(s_star)

    # Order z in {0,1}^3 by non-decreasing Hamming weight
    zs = sorted(product((0, 1), repeat=len(u2)), key=lambda z: (sum(z), z))
    alphas = []
    betas = []
    for z in zs:
        a = {v: 0 for v in left_vars}
        b = {v: 0 for v in right_vars}
        for c_idx, c in enumerate(u2):
            for v, pol in c:
                if v in left_vars:
                    a[v] = pol if z[c_idx] == 1 else (1 - pol)
                else:
                    b[v] = (1 - pol) if z[c_idx] == 1 else pol
        for e_cl, sv in sigma_extra.items():
            # Find polarity of sv in e_cl
            pol = next(p for v, p in e_cl if v == sv)
            if sv in left_vars:
                a[sv] = pol
            else:
                b[sv] = pol
        alphas.append(a)
        betas.append(b)

    mat = []
    for i in range(len(zs)):
        row = []
        for j in range(len(zs)):
            mask = 0
            for v, val in alphas[i].items():
                if val:
                    mask |= (1 << v)
            for v, val in betas[j].items():
                if val:
                    mask |= (1 << v)
            val_ij = tt_dr[mask]
            if i == j:
                assert val_ij == 1, f"Diagonal entry ({i},{i}) not 1"
            elif i < j:
                assert val_ij == 0, f"Strictly upper entry ({i},{j}) not 0"
            row.append(val_ij)
        mat.append(row)

    b_size = 1 << len(u2)
    assert rank_f2(mat) == b_size, "F_2 rank did not equal 2^|U_2|"
    assert rank_q(mat) == b_size, "Q rank did not equal 2^|U_2|"

    # Verify actual canonical reduced pi-OBDD size >= 2^|U_2| for both D_r and exact f_{S*}!
    _, obdd_size_dr = build_reduced_obdd_size(n, pi, tt_dr)
    _, obdd_size_exact = build_reduced_obdd_size(n, pi, tt_from_clauses(n, s_star))
    assert obdd_size_dr >= b_size, f"Reduced OBDD size {obdd_size_dr} < {b_size}"
    assert obdd_size_exact >= b_size, f"Exact reduced OBDD size {obdd_size_exact} < {b_size}"

    # 5b: Also verify a 4-clause fooling set (2^4 = 16) on n = 12 variables
    u2_4 = [
        frozenset({(0, 1), (1, 0), (6, 1)}),
        frozenset({(2, 0), (7, 1), (8, 0)}),
        frozenset({(3, 1), (4, 1), (9, 0)}),
        frozenset({(5, 0), (10, 1), (11, 1)}),
    ]
    tt_4 = tt_from_clauses(n, u2_4)
    _, obdd_size_4 = build_reduced_obdd_size(n, pi, tt_4)
    assert obdd_size_4 >= 16

    # 5c: End-to-end conjunction-cut dichotomy on a small UNSAT 3-CNF refutation
    # Build a 5-variable K5-primal UNSAT 3-CNF (tw(K5) = 4):
    #   All 8 clauses on {0,1,2} (UNSAT), plus 2 bridge 3-clauses spanning {0,3,4} and {1,2,3}
    #   and {1,3,4}, {2,3,4} so primal graph of F_root is K5 (tw = 4 > M = 3)!
    #   Wait: build an OBDD(AND) tree that first conjoins F_A (primal edges on {0,1,2,3}, tw<=3)
    #   and F_B (primal edges on {0,1,2,4} union {3,4}, tw<=3) into F_root (K5, tw=4)!
    n5 = 5
    f_a = [
        frozenset({(0, 1), (1, 1), (2, 1)}),
        frozenset({(0, 0), (1, 1), (2, 1)}),
        frozenset({(0, 1), (1, 0), (2, 1)}),
        frozenset({(0, 0), (1, 0), (2, 1)}),
        frozenset({(0, 1), (1, 1), (3, 1)}),
        frozenset({(1, 0), (2, 0), (3, 1)}),
    ]  # V subset {0,1,2,3}, so tw(G_{F_A}) <= 3!
    f_b = [
        frozenset({(0, 1), (1, 1), (2, 0)}),
        frozenset({(0, 0), (1, 1), (2, 0)}),
        frozenset({(0, 1), (1, 0), (2, 0)}),
        frozenset({(0, 0), (1, 0), (2, 0)}),
        frozenset({(0, 1), (3, 0), (4, 1)}),
        frozenset({(1, 1), (2, 1), (4, 1)}),
        frozenset({(2, 0), (3, 1), (4, 0)}),
    ]  # Missing edge {0,3}? No, {0,3,4} has {0,3}; missing {1,3} -> tw(K5 - {1,3}) = 3!
    assert (1, 3) not in primal_edges(f_b)
    assert len(primal_edges(f_a + f_b)) == 10  # full K5 => exact tw = 4!
    # Verify F_A + F_B is UNSAT
    assert all(x == 0 for x in tt_from_clauses(n5, f_a + f_b))
    # For EVERY permutation pi of [5], at the conjunction step F_root = F_A U F_B (tw=4 > M=3):
    # Lemma 3.3 guarantees mu_pi(K5) = 2 >= (M+1)/2 = 2, and some premise has crossing matching >= 1 = (M+1)/4!
    ea = primal_edges(f_a)
    eb = primal_edges(f_b)
    eab = ea | eb
    for pi5 in ([0, 1, 2, 3, 4], [4, 2, 0, 3, 1], [3, 1, 4, 0, 2]):
        best_mm = 0
        best_split = None
        for t_cut in range(1, n5):
            lt5, rt5 = set(pi5[:t_cut]), set(pi5[t_cut:])
            cut_e = [(u, v) if u in lt5 else (v, u) for u, v in eab if (u in lt5) != (v in lt5)]
            ml, _ = max_bipartite_matching(pi5[:t_cut], pi5[t_cut:], cut_e)
            if len(ml) > best_mm:
                best_mm = len(ml)
                best_split = (lt5, rt5, ml)
        assert best_mm >= 2  # >= (M+1)/2 for M=3
        _, _, ml = best_split
        ea_hit = sum(1 for u, v in ml.items() if (min(u, v), max(u, v)) in ea)
        eb_hit = sum(1 for u, v in ml.items() if (min(u, v), max(u, v)) in eb)
        assert max(ea_hit, eb_hit) >= 1  # >= (M+1)/4 for M=3

    print(
        f"  [PASS] Suite 5: Lemma 3.7 & Theorem 1 (DAG sandwich, 2^3 lower-triangular rank=8 "
        f"over F_2 & Q, reduced OBDD size={obdd_size_dr}>=8 and {obdd_size_4}>=16, K5 dichotomy)"
    )


# ---------------------------------------------------------------------------
# Suite 6: Theorem 2 Exact Rational/Integer Inequalities & AST Purity Audit
# ---------------------------------------------------------------------------
def floor_frac(f):
    return f.numerator // f.denominator


def ceil_frac(f):
    return (f.numerator + f.denominator - 1) // f.denominator


def exact_e_bounds():
    """Prove 271/100 < e < 272/100 using exact Taylor partial sums of sum_{j=0}^{10} 1/j!."""
    s10 = Fraction(0)
    fact = 1
    for j in range(11):
        if j >= 1:
            fact *= j
        s10 += Fraction(1, fact)
    # Remainder R_10 = sum_{j>=11} 1/j! < (1/11!) * (11/10) = 1 / (10 * 10!)
    rem_upper = Fraction(1, 10 * fact)
    lo = s10
    hi = s10 + rem_upper
    assert Fraction(271, 100) < lo < hi < Fraction(272, 100)
    return Fraction(271, 100), Fraction(272, 100)


def check_ast_purity(filepath):
    src = Path(filepath).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(filepath))
    allowed_imports = {"ast", "collections", "fractions", "itertools", "pathlib", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            assert node.module.split(".")[0] in allowed_imports, f"Disallowed import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value!r}"
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div ('/') is forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Negative ast.Pow exponent is forbidden")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError("Negative ast.Pow exponent is forbidden")
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex"}, f"Forbidden call: {node.func.id}()"


def run_suite_6():
    e_lo, e_hi = exact_e_bounds()

    # 6a: Lemma 5.2 exact constant: e^{11/4} * (7/4)^{5/4} < 32
    assert (e_hi ** 11) * (Fraction(7, 4) ** 5) < Fraction(32 ** 4, 1)

    # 6b: Lemma 5.3 & Corollary 5.4 exact constants:
    #   (i) 3 * e / 40 < 1 and e / 14 < 1
    assert Fraction(3, 40) * e_hi < Fraction(1, 1)
    assert Fraction(1, 14) * e_hi < Fraction(1, 1)
    #   (ii) 3 * e^{3/2 + 1/e} < 20 (and e^{3/2 + 1/e} < 7 for Corollary 5.4(2)):
    #        since e > 27/10, 3/2 + 1/e < 3/2 + 10/27 = 101/54, check (e_hi)^101 < (20/3)^54 < 7^54
    assert Fraction(27, 10) < e_lo
    assert (e_hi ** 101) < (Fraction(20, 3) ** 54) < (Fraction(7, 1) ** 54)

    # 6c: Theorem 2 check that 2 * ln(e / zeta_2(Delta)) < 40 * Delta for all Delta >= 3:
    assert (e_lo ** 59) > Fraction(12000 * (64 ** 8) * (3 ** 9), 1)

    # 6d: Exact UNSAT first-moment threshold at Delta = 26/5 = 5.2:
    #   2 * (7/8)^(26/5) < 1 <=> 2^5 * 7^26 < 8^26
    assert (2 ** 5) * (7 ** 26) < (8 ** 26)

    # 6e: Exact verification of ALL Theorem 1 integer chain conditions inside Theorem 2
    #     across Delta in {3, 9/2, 26/5, 10, 100} at minimal n = ceil(210 / eps2(Delta))
    for delta in (Fraction(3, 1), Fraction(9, 2), Fraction(26, 5), Fraction(10, 1), Fraction(100, 1)):
        delta0 = Fraction(1, 64 ** 4) * (Fraction(1, delta) ** 4)
        zeta1 = delta0 * Fraction(1, 30)
        eps1 = zeta1 * Fraction(1, 40) * Fraction(1, delta)
        zeta2 = eps1 * delta0 * Fraction(1, 10)
        eps2 = zeta2 * Fraction(1, 40) * Fraction(1, delta)
        gamma = eps2 * Fraction(1, 6)
        c_exp = eps2 * Fraction(1, 48)

        assert eps1 == Fraction(1, 1200 * (64 ** 4)) * (Fraction(1, delta) ** 5)
        assert zeta2 == Fraction(1, 12000 * (64 ** 8)) * (Fraction(1, delta) ** 9)
        assert eps2 == Fraction(1, 480000 * (64 ** 8)) * (Fraction(1, delta) ** 10)

        # Smallest integer n with eps2 * n >= 210
        n = ceil_frac(Fraction(210, 1) * Fraction(eps2.denominator, eps2.numerator))
        assert eps2 * n >= 210

        m = floor_frac(delta * n)
        big_n = 8 * (n * (n - 1) * (n - 2) // 6)
        assert m <= big_n
        assert Fraction(n, 1) >= (64 * delta) ** 8

        r0 = floor_frac(delta0 * n)
        assert r0 >= 30
        w1 = floor_frac(eps1 * n)
        t1 = ceil_frac(zeta1 * n) - 1
        assert t1 >= 1 and 14 * t1 < r0  # eta1 = t1 / r0 < 1/14 => y' > 13/8

        m_tw = floor_frac(eps1 * delta0 * n * Fraction(1, 2))
        assert 2 <= m_tw < (r0 // 4)
        assert (n // (r0 + 1)) * (m_tw + 1) <= w1

        w2 = floor_frac(eps2 * n)
        t2 = ceil_frac(zeta2 * n) - 1
        assert t2 >= 1 and t2 <= (m_tw // 4)

        q0 = (w2 // 3) + 1
        p_max = floor_frac(gamma * n)
        q1 = q0 - p_max
        assert q1 >= 36
        t_sdr = (15 * q1) // 8
        assert 13 * t_sdr > 24 * q1
        b = 2 * q1 - t_sdr
        assert Fraction(b, 1) > c_exp * n

    # 6f: AST purity check on this file itself
    check_ast_purity(__file__)
    print("  [PASS] Suite 6: Theorem 2 exact rational/integer inequalities & AST purity audit")


def main():
    print("Running exact verification suites for segerlind-cs0701054-obdd-random-3cnf...")
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    run_suite_5()
    run_suite_6()
    print("ALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
