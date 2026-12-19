"""Independent pure-integer verifier (check-5) for targets/kp-2018-fg-le1/.

Written strictly from TARGET.md and PROOF.md BEFORE reading the author's verify.py.
Uses pure Python int arithmetic only (zero float, zero complex, zero ast.Div).
"""

import ast
from collections import deque
import itertools
import random
import time


# ---------------------------------------------------------------------------
# 0. Self-AST purity audit
# ---------------------------------------------------------------------------

def audit_self(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=filepath)
    banned = {"float", "complex", "Fraction", "Decimal", "truediv"}
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            violations.append((node.lineno, f"literal {node.value!r}"))
        elif isinstance(node, ast.Div):
            violations.append((node.lineno, "ast.Div"))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append((node.lineno, "/="))
        elif isinstance(node, ast.Name) and node.id in banned:
            violations.append((node.lineno, f"name {node.id}"))
        elif isinstance(node, ast.Attribute) and node.attr in banned:
            violations.append((node.lineno, f"attr {node.attr}"))
    if violations:
        raise AssertionError(f"AST purity audit failed: {violations}")


# ---------------------------------------------------------------------------
# 1. Graph helpers (finite loopless undirected multigraphs)
# ---------------------------------------------------------------------------

def build_mult_matrix(n, edges):
    mult = [[0] * n for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, "Graph must be loopless"
        mult[u][v] += 1
        mult[v][u] += 1
    return mult


def degrees_from_mult(n, mult):
    return [sum(mult[v]) for v in range(n)]


def build_adj_list_mult(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        assert u != v
        adj[u].append(v)
        adj[v].append(u)
    return adj


def dedup_simple_adj(n, edges):
    """Deduplicate parallel edges in O(n + m) time using timestamp marks."""
    raw = [[] for _ in range(n)]
    for u, v in edges:
        assert u != v
        raw[u].append(v)
        raw[v].append(u)
    adj = [[] for _ in range(n)]
    seen = [-1] * n
    for u in range(n):
        for v in raw[u]:
            if seen[v] != u:
                seen[v] = u
                adj[u].append(v)
    return adj


def connected_components_subset(verts, adj):
    vset = set(verts)
    seen = set()
    comps = []
    for start in verts:
        if start in seen:
            continue
        seen.add(start)
        q = deque([start])
        comp = []
        while q:
            u = q.popleft()
            comp.append(u)
            for v in adj[u]:
                if v in vset and v not in seen:
                    seen.add(v)
                    q.append(v)
        comps.append(comp)
    return comps


# ---------------------------------------------------------------------------
# 2. Exact brute-force oracles
# ---------------------------------------------------------------------------

def oracle_all_edge_orientations(n, edges, f, g):
    """Enumerate ALL 2^|E| edge orientations, check acyclicity via Kahn's algorithm."""
    m = len(edges)
    d = [0] * n
    for u, v in edges:
        d[u] += 1
        d[v] += 1
    for mask in range(1 << m):
        indeg = [0] * n
        out_adj = [[] for _ in range(n)]
        for i, (u, v) in enumerate(edges):
            if (mask >> i) & 1:
                out_adj[v].append(u)
                indeg[u] += 1
            else:
                out_adj[u].append(v)
                indeg[v] += 1
        # Check degree bounds first
        ok = True
        for v in range(n):
            if indeg[v] < f[v] or indeg[v] > d[v] - g[v]:
                ok = False
                break
        if not ok:
            continue
        # Check acyclicity via Kahn topological sort (handles 2-cycles of parallel edges too!)
        rem_in = list(indeg)
        q = deque([v for v in range(n) if rem_in[v] == 0])
        visited = 0
        while q:
            u = q.popleft()
            visited += 1
            for w in out_adj[u]:
                rem_in[w] -= 1
                if rem_in[w] == 0:
                    q.append(w)
        if visited == n:
            return True
    return False


def oracle_all_orderings(n, mult, f, g):
    """Enumerate ALL n! strict vertex orderings."""
    if n == 0:
        return True
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for idx, v in enumerate(perm):
            pos[v] = idx
        ok = True
        for v in range(n):
            left = 0
            right = 0
            pv = pos[v]
            row = mult[v]
            for u in range(n):
                if row[u]:
                    if pos[u] < pv:
                        left += row[u]
                    else:
                        right += row[u]
            if left < f[v] or right < g[v]:
                ok = False
                break
        if ok:
            return True
    return False


def check_ordering_valid(n, mult, f, g, sigma):
    assert len(sigma) == n and set(sigma) == set(range(n))
    pos = [0] * n
    for i, v in enumerate(sigma):
        pos[v] = i
    for v in range(n):
        left = 0
        right = 0
        pv = pos[v]
        for u in range(n):
            if mult[v][u]:
                if pos[u] < pv:
                    left += mult[v][u]
                else:
                    right += mult[v][u]
        if left < f[v] or right < g[v]:
            return False
    return True


def brute_cond1(n, mult, h):
    """Check Condition 1 directly over ALL 2^n - 1 nonempty subsets X <= V."""
    for mask in range(1, 1 << n):
        X = [i for i in range(n) if (mask >> i) & 1]
        Xset = set(X)
        ok = False
        for x in X:
            ext = sum(mult[x][y] for y in range(n) if y not in Xset)
            if h[x] <= ext:
                ok = True
                break
        if not ok:
            return False
    return True


def brute_cond3(n, mult, f, g):
    """Check Condition 3 directly over ALL 2^|D| - 1 nonempty subsets K <= D."""
    D = [v for v in range(n) if f[v] == 1 and g[v] == 1]
    k = len(D)
    for mask in range(1, 1 << k):
        K = [D[i] for i in range(k) if (mask >> i) & 1]
        Kset = set(K)
        nbrs = set()
        for u in range(n):
            if u not in Kset:
                if any(mult[u][x] > 0 for x in K):
                    nbrs.add(u)
        if len(nbrs) < 2:
            return False
    return True


def cond3_prime_naive(n, simple_adj, D_set):
    """Lemma 1 (3'): check on each connected component of size >= 2 that deleting any x leaves no component <= D."""
    all_comps = connected_components_subset(list(range(n)), simple_adj)
    for comp in all_comps:
        if len(comp) == 1:
            if comp[0] in D_set:
                return False
            continue
        for x in comp:
            rem = [v for v in comp if v != x]
            sub_comps = connected_components_subset(rem, simple_adj)
            for sc in sub_comps:
                if all(v in D_set for v in sc):
                    return False
    return True


# ---------------------------------------------------------------------------
# 3. Linear-time algorithm (greedy Theorem 2 + iterative Tarjan) & constructive
# ---------------------------------------------------------------------------

def greedy_cond1(verts, adj, h_map):
    """O(|V_sub| + |E_sub|) queue-based greedy test for Condition 1 on induced subgraph of verts."""
    vset = set(verts)
    rem = {v: h_map[v] for v in verts}
    q = deque([v for v in verts if rem[v] == 0])
    removed = set()
    order = []
    while q:
        v = q.popleft()
        if v in removed:
            continue
        removed.add(v)
        order.append(v)
        for u in adj[v]:
            if u in vset and u not in removed and rem[u] > 0:
                rem[u] -= 1
                if rem[u] == 0:
                    q.append(u)
    if len(order) == len(verts):
        return True, order
    return False, None


def tarjan_blocks_and_cuts(comp, simple_adj):
    """Iterative Tarjan biconnected components on a connected simple component (|comp| >= 2).
    Returns (blocks_as_vertex_sets, cut_vertices_set).
    """
    disc = {}
    low = {}
    parent = {}
    timer = 0
    edge_stack = []
    blocks = []
    cuts = set()
    root = comp[0]
    root_children = 0

    disc[root] = low[root] = timer
    timer += 1
    parent[root] = None
    # Stack frames: (u, next_neighbor_index)
    stack = [(root, 0)]
    comp_set = set(comp)

    while stack:
        u, idx = stack[-1]
        nbrs = simple_adj[u]
        if idx < len(nbrs):
            stack[-1] = (u, idx + 1)
            v = nbrs[idx]
            if v not in comp_set:
                continue
            if v not in disc:
                parent[v] = u
                if u == root:
                    root_children += 1
                edge_stack.append((u, v))
                disc[v] = low[v] = timer
                timer += 1
                stack.append((v, 0))
            elif v != parent[u] and disc[v] < disc[u]:
                # Back edge (push once)
                edge_stack.append((u, v))
                if disc[v] < low[u]:
                    low[u] = disc[v]
        else:
            stack.pop()
            pu = parent[u]
            if pu is not None:
                if low[u] < low[pu]:
                    low[pu] = low[u]
                if (pu != root and low[u] >= disc[pu]) or (pu == root and root_children >= 2 and low[u] >= disc[pu]):
                    if pu != root:
                        cuts.add(pu)
                if low[u] >= disc[pu]:
                    bverts = set()
                    while True:
                        e = edge_stack.pop()
                        bverts.add(e[0])
                        bverts.add(e[1])
                        if e == (pu, u):
                            break
                    blocks.append(bverts)

    if root_children >= 2:
        cuts.add(root)
    return blocks, cuts


def cond3_double_prime_tarjan(n, simple_adj, D_set):
    """Lemma 1 (3'') via iterative Tarjan's O(|V| + |E|) algorithm."""
    all_comps = connected_components_subset(list(range(n)), simple_adj)
    for comp in all_comps:
        if len(comp) == 1:
            if comp[0] in D_set:
                return False
            continue
        blocks, cuts = tarjan_blocks_and_cuts(comp, simple_adj)
        if not cuts:
            if sum(1 for v in comp if v not in D_set) < 2:
                return False
        else:
            for B in blocks:
                cut_in_B = [v for v in B if v in cuts]
                if len(cut_in_B) == 1:
                    cB = cut_in_B[0]
                    if all(v in D_set for v in B if v != cB):
                        return False
    return True


def decide_linear_time(n, edges, f, g):
    """Theorem 2(1): O(|V| + |E|) exact decision algorithm."""
    if n == 0:
        return True
    adj_mult = build_adj_list_mult(n, edges)
    # Check input feasibility f(v) + g(v) <= d(v)
    for v in range(n):
        assert f[v] >= 0 and g[v] >= 0 and f[v] * g[v] <= 1
        assert f[v] + g[v] <= len(adj_mult[v])
    if n == 1:
        return f[0] == 0 and g[0] == 0
    f_map = {v: f[v] for v in range(n)}
    g_map = {v: g[v] for v in range(n)}
    ok1, _ = greedy_cond1(list(range(n)), adj_mult, f_map)
    if not ok1:
        return False
    ok2, _ = greedy_cond1(list(range(n)), adj_mult, g_map)
    if not ok2:
        return False
    simple_adj = dedup_simple_adj(n, edges)
    D_set = {v for v in range(n) if f[v] == 1 and g[v] == 1}
    return cond3_double_prime_tarjan(n, simple_adj, D_set)


def construct_poly_time(n, edges, f, g):
    """Theorem 2(2): O(|V|^2 (|V| + |E|)) constructive algorithm."""
    if n == 0:
        return []
    adj_mult = build_adj_list_mult(n, edges)
    verts = list(range(n))
    f_rem = {v: f[v] for v in verts}
    g_rem = {v: g[v] for v in verts}
    right_stack = []
    while len(verts) > 1:
        SR = [v for v in verts if g_rem[v] == 0]
        assert SR, "S_R must be nonempty when Condition (2) holds"
        chosen = None
        for v in SR:
            rem_verts = [u for u in verts if u != v]
            ok, _ = greedy_cond1(rem_verts, adj_mult, f_rem)
            if ok:
                chosen = v
                break
        assert chosen is not None, "Claim guarantees at least one v in S_R works!"
        right_stack.append(chosen)
        vset = set(verts)
        for u in adj_mult[chosen]:
            if u in vset and u != chosen and g_rem[u] > 0:
                g_rem[u] -= 1
        verts = [u for u in verts if u != chosen]
    right_stack.append(verts[0])
    right_stack.reverse()
    return right_stack


# ---------------------------------------------------------------------------
# 4. Verification suites
# ---------------------------------------------------------------------------

def valid_fg_pairs_for_deg(d, sum_le_2=False):
    out = []
    if d >= 0:
        out.append((0, 0))
    for a in range(1, d + 1):
        out.append((a, 0))
        out.append((0, a))
    if d >= 2:
        out.append((1, 1))
    if sum_le_2:
        out = [(a, b) for (a, b) in out if a + b <= 2]
    return out


def verify_instance_full(n, edges, f, g, check_2m=False, check_perm=False, check_brute_cond=False):
    mult = build_mult_matrix(n, edges)
    simple_adj = dedup_simple_adj(n, edges)
    D_set = {v for v in range(n) if f[v] == 1 and g[v] == 1}

    ans_lin = decide_linear_time(n, edges, f, g)
    ans_3p = None
    if check_brute_cond:
        c1 = brute_cond1(n, mult, f)
        c2 = brute_cond1(n, mult, g)
        c3 = brute_cond3(n, mult, f, g)
        ans_br = c1 and c2 and c3
        assert ans_lin == ans_br, f"Mismatch lin={ans_lin} vs brute_cond={ans_br} on n={n}, e={edges}, f={f}, g={g}"
        if c1 and c2:
            # Check Lemma 1 directly (3 == 3' == 3'' on every component with |V| >= 2)
            ans_3p = cond3_prime_naive(n, simple_adj, D_set)
            ans_3pp = cond3_double_prime_tarjan(n, simple_adj, D_set)
            assert c3 == ans_3p == ans_3pp, f"Lemma 1 mismatch on n={n}, e={edges}, D={D_set}"
    else:
        f_map = {v: f[v] for v in range(n)}
        g_map = {v: g[v] for v in range(n)}
        c1, _ = greedy_cond1(list(range(n)), build_adj_list_mult(n, edges), f_map)
        c2, _ = greedy_cond1(list(range(n)), build_adj_list_mult(n, edges), g_map)
        if c1 and c2:
            ans_3p = cond3_prime_naive(n, simple_adj, D_set)
            assert ans_lin == ans_3p, f"3' vs 3'' mismatch on n={n}, e={edges}, f={f}, g={g}"

    if check_perm:
        ans_perm = oracle_all_orderings(n, mult, f, g)
        assert ans_lin == ans_perm, f"Mismatch lin={ans_lin} vs n!={ans_perm} on n={n}, e={edges}, f={f}, g={g}"

    if check_2m:
        ans_2m = oracle_all_edge_orientations(n, edges, f, g)
        assert ans_lin == ans_2m, f"Mismatch lin={ans_lin} vs 2^m={ans_2m} on n={n}, e={edges}, f={f}, g={g}"

    if ans_lin:
        sigma = construct_poly_time(n, edges, f, g)
        assert check_ordering_valid(n, mult, f, g, sigma), (
            f"Constructed ordering invalid: n={n}, e={edges}, f={f}, g={g}, sigma={sigma}"
        )
    return ans_lin


def suite_a_all_2m_orientations():
    """Compare raw 2^|E| edge orientations (with Kahn acyclicity) vs n! vs Theorem 1/2 on multigraphs."""
    cases = [
        (0, []),
        (1, []),
        (2, [(0, 1)]),
        (2, [(0, 1), (0, 1)]),
        (2, [(0, 1), (0, 1), (0, 1)]),
        (3, [(0, 1), (1, 2), (0, 2)]),
        (3, [(0, 1), (0, 1), (1, 2), (0, 2)]),
        (3, [(0, 1), (0, 1), (1, 2), (1, 2), (0, 2)]),
        (3, [(0, 1), (0, 1), (1, 2), (1, 2)]),  # doubled P3
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),  # C4
        (4, [(0, 1), (1, 2), (2, 0), (0, 3)]),  # paw
        (4, [(0, 1), (1, 2), (2, 0), (0, 3), (0, 3)]),  # paw with doubled pendant
        (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),  # diamond
        (4, [(0, 1), (0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),  # diamond + parallel edge
        (4, list(itertools.combinations(range(4), 2))),  # K4
        (4, [(0, 1), (0, 1), (2, 3), (2, 3)]),  # disconnected doubled edges
    ]
    total = 0
    yes_cnt = 0
    rng = random.Random(180603426)
    for n, edges in cases:
        mult = build_mult_matrix(n, edges)
        degs = degrees_from_mult(n, mult)
        pools = [valid_fg_pairs_for_deg(d) for d in degs]
        prod_sz = 1
        for p in pools:
            prod_sz *= len(p)
        if prod_sz <= 64:
            combos = list(itertools.product(*pools))
        else:
            # Sample 60 random combos + edge-case combos (all (1,1) where deg>=2, all (0,0), max bounds)
            combos = [tuple(rng.choice(p) for p in pools) for _ in range(55)]
            combos.append(tuple((1, 1) if d >= 2 else (0, 0) for d in degs))
            combos.append(tuple((d, 0) for d in degs))
            combos.append(tuple((0, d) for d in degs))
            combos.append(tuple((0, 0) for _ in degs))
            # Force end-block in D
            combos.append(tuple((1, 1) if (v >= 2 and degs[v] >= 2) else (0, 0) for v in range(n)))
        for fg in combos:
            f = [x[0] for x in fg]
            g = [x[1] for x in fg]
            res = verify_instance_full(n, edges, f, g, check_2m=True, check_perm=True, check_brute_cond=True)
            total += 1
            if res:
                yes_cnt += 1
    print(f"[PASS] Suite A: Raw 2^|E| orientations + n! + brute Cond 1-3 + Tarjan + constructive ({total} cases, {yes_cnt} YES)")


def suite_b_exhaustive_small():
    """ALL n=1,2,3 multigraphs (mult in {0,1,2}) and ALL n=4 simple graphs (64 graphs) with ALL valid (f,g)."""
    total = 0
    yes_cnt = 0
    op2_total = 0
    # 1. ALL n=3 multigraphs with edge mult in {0, 1, 2} (27 graphs)
    pairs3 = [(0, 1), (1, 2), (0, 2)]
    for mults in itertools.product((0, 1, 2), repeat=3):
        edges = []
        for (u, v), mu in zip(pairs3, mults):
            edges.extend([(u, v)] * mu)
        mult = build_mult_matrix(3, edges)
        degs = degrees_from_mult(3, mult)
        pools = [valid_fg_pairs_for_deg(d) for d in degs]
        for fg in itertools.product(*pools):
            f = [x[0] for x in fg]
            g = [x[1] for x in fg]
            res = verify_instance_full(3, edges, f, g, check_2m=True, check_perm=True, check_brute_cond=True)
            total += 1
            if res:
                yes_cnt += 1
            if all(f[i] + g[i] <= 2 for i in range(3)):
                op2_total += 1

    # 2. ALL 64 labeled simple graphs on n=4 with ALL valid (f, g) where f*g <= 1, f+g <= d
    pairs4 = list(itertools.combinations(range(4), 2))
    for gmask in range(1 << 6):
        edges = [pairs4[i] for i in range(6) if (gmask >> i) & 1]
        mult = build_mult_matrix(4, edges)
        degs = degrees_from_mult(4, mult)
        pools = [valid_fg_pairs_for_deg(d) for d in degs]
        for fg in itertools.product(*pools):
            f = [x[0] for x in fg]
            g = [x[1] for x in fg]
            # Verify via n! AND brute Cond 1-3 AND Tarjan AND constructive
            res = verify_instance_full(4, edges, f, g, check_2m=False, check_perm=True, check_brute_cond=True)
            total += 1
            if res:
                yes_cnt += 1
            if all(f[i] + g[i] <= 2 for i in range(4)):
                op2_total += 1

    print(
        f"[PASS] Suite B: EXHAUSTIVE all 27 n=3 multigraphs (mult<=2) + ALL 64 n=4 simple graphs "
        f"({total} total (G,f,g) instances, {yes_cnt} YES, {op2_total} OP2 f+g<=2 instances)"
    )


def suite_c_adversarial_and_random_n5_to_n7():
    """Adversarial block-cut/bowtie/cactus/disconnected graphs + random multigraphs n=5..7 vs n! & Claim."""
    adv = [
        # K3 counterexample from PROOF.md §5
        (3, [(0, 1), (1, 2), (0, 2)], [0, 1, 1], [0, 1, 1], False),
        # K3 with double edge on (1, 2) still NO!
        (3, [(0, 1), (1, 2), (1, 2), (0, 2)], [0, 1, 1], [0, 1, 1], False),
        # K3 with double edge on (0, 1), f=(0,1,1), g=(0,1,1): still |N(D)| = 1 -> NO!
        (3, [(0, 1), (0, 1), (1, 2), (0, 2)], [0, 1, 1], [0, 1, 1], False),
        # Bowtie: (0,1,2) and (2,3,4) sharing cut-vertex 2
        (5, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4)], [1, 1, 0, 1, 0], [1, 1, 0, 1, 0], False),
        (5, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4)], [0, 1, 1, 1, 0], [0, 1, 1, 1, 0], True),
        (5, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4)], [0, 2, 1, 1, 0], [0, 0, 1, 1, 0], True),
        # Interior block completely inside D: triangle(0,1,2) - triangle(2,3,4) - triangle(4,5,6)
        (
            7,
            [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4), (4, 5), (5, 6), (4, 6)],
            [0, 1, 1, 1, 1, 1, 0],
            [0, 1, 1, 1, 1, 1, 0],
            True,
        ),
        # Same chain, right end-block {5,6} subset of D -> NO
        (
            7,
            [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4), (4, 5), (5, 6), (4, 6)],
            [0, 1, 1, 1, 1, 1, 1],
            [0, 1, 1, 1, 1, 1, 1],
            False,
        ),
        # K4 with all vertices in D -> NO (|V\D| = 0 < 2)
        (4, list(itertools.combinations(range(4), 2)), [1, 1, 1, 1], [1, 1, 1, 1], False),
        # K4 with 1 vertex not in D -> NO (|V\D| = 1 < 2)
        (4, list(itertools.combinations(range(4), 2)), [0, 1, 1, 1], [0, 1, 1, 1], False),
        # K4 with 2 vertices not in D -> YES!
        (4, list(itertools.combinations(range(4), 2)), [0, 0, 1, 1], [0, 0, 1, 1], True),
        # K4 with (3,0), (0,3), (1,1), (1,1) -> 0 must be last, 1 must be first, 2,3 in middle -> YES!
        (4, list(itertools.combinations(range(4), 2)), [3, 0, 1, 1], [0, 3, 1, 1], True),
        # K4 with (3,0), (2,0), (1,1), (1,1) -> g=0 on 0,1, f=0 fails on {0,1} -> NO
        (4, list(itertools.combinations(range(4), 2)), [3, 2, 1, 1], [0, 0, 1, 1], False),
        # Disconnected: K2 (valid) + K3 counterexample (invalid) -> NO
        (5, [(0, 1), (2, 3), (3, 4), (2, 4)], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], False),
        # Disconnected: K1 + K4 (valid) -> YES
        (5, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)], [0, 2, 0, 1, 1], [0, 0, 2, 1, 1], True),
        # Path of 4 vertices with all internal in D -> YES
        (4, [(0, 1), (1, 2), (2, 3)], [0, 1, 1, 0], [0, 1, 1, 0], True),
        # Path of 4 vertices with (1, 0), (1, 1), (1, 1), (0, 1) -> YES via (3, 2, 1, 0)
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 1, 0], [0, 1, 1, 1], True),
        # Path of 4 vertices with both endpoints (1, 0) -> NO (Cond 1 fails on V)
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 1, 1], [0, 1, 1, 0], False),
        # Doubled K2 with (2, 0) and (0, 2) -> YES
        (2, [(0, 1), (0, 1)], [2, 0], [0, 2], True),
        # Doubled K2 with (1, 1) and (0, 0) -> NO (|N({0})| = 1)
        (2, [(0, 1), (0, 1)], [1, 0], [1, 0], False),
        # Bridge between two K3s, both endpoints of bridge in D, other verts in K3s have (0,0) -> YES
        (6, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (3, 5)], [0, 0, 1, 1, 0, 0], [0, 0, 1, 1, 0, 0], True),
        # Same, but K3 on left has vertices 0,1 in D and cut-vertex 2 at (0,0) -> end-block {0,1} subset of D -> NO
        (6, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (3, 5)], [1, 1, 0, 1, 0, 0], [1, 1, 0, 1, 0, 0], False),
    ]
    for n, edges, f, g, expected in adv:
        res = verify_instance_full(n, edges, f, g, check_2m=(len(edges) <= 10), check_perm=(n <= 6), check_brute_cond=True)
        assert res == expected, f"Adversarial expected {expected}, got {res} on n={n}, e={edges}, f={f}, g={g}"

    # Random multigraphs on n = 5 (250 cases) and n = 6 (100 cases) vs n! + brute Cond 1-3 + Tarjan + constructive
    rng = random.Random(20261214)
    rand_cnt = 0
    claim_cnt = 0
    for n, trials in ((5, 250), (6, 100)):
        all_pairs = list(itertools.combinations(range(n), 2))
        for _ in range(trials):
            edges = []
            p_edge = rng.choice([25, 45, 65])
            for u, v in all_pairs:
                if rng.randint(0, 99) < p_edge:
                    edges.extend([(u, v)] * rng.choice([1, 1, 2, 3]))
            mult = build_mult_matrix(n, edges)
            degs = degrees_from_mult(n, mult)
            f = []
            g = []
            for d in degs:
                pool = valid_fg_pairs_for_deg(d)
                # Slightly bias toward (1, 1) to stress Condition (3) heavily!
                if (1, 1) in pool and rng.randint(0, 99) < 40:
                    a, b = 1, 1
                else:
                    a, b = rng.choice(pool)
                f.append(a)
                g.append(b)
            res = verify_instance_full(n, edges, f, g, check_2m=False, check_perm=True, check_brute_cond=True)
            rand_cnt += 1
            # Directly verify the Claim on n=5 YES instances (find max p(alpha) over ALL f-valid orderings!)
            if n == 5 and res and claim_cnt < 60:
                SR = {v for v in range(n) if g[v] == 0}
                max_p = -1
                for perm in itertools.permutations(range(n)):
                    pos = [0] * n
                    for idx, v in enumerate(perm):
                        pos[v] = idx
                    f_ok = True
                    for v in range(n):
                        left = sum(mult[v][u] for u in range(n) if pos[u] < pos[v])
                        if left < f[v]:
                            f_ok = False
                            break
                    if f_ok:
                        p_val = max(idx + 1 for idx, v in enumerate(perm) if v in SR)
                        if p_val > max_p:
                            max_p = p_val
                assert max_p == n, f"Claim violated! max_p={max_p} < {n}"
                claim_cnt += 1

    # Also test n = 7 random multigraphs (30 cases vs ALL 7! = 5040 orderings!)
    n7_cnt = 0
    for _ in range(30):
        n = 7
        all_pairs = list(itertools.combinations(range(n), 2))
        edges = []
        for u, v in all_pairs:
            if rng.randint(0, 99) < 35:
                edges.extend([(u, v)] * rng.choice([1, 1, 2]))
        mult = build_mult_matrix(n, edges)
        degs = degrees_from_mult(n, mult)
        f, g = [], []
        for d in degs:
            pool = valid_fg_pairs_for_deg(d)
            a, b = (1, 1) if ((1, 1) in pool and rng.randint(0, 99) < 45) else rng.choice(pool)
            f.append(a)
            g.append(b)
        verify_instance_full(n, edges, f, g, check_2m=False, check_perm=True, check_brute_cond=True)
        n7_cnt += 1

    print(
        f"[PASS] Suite C: {len(adv)} adversarial + {rand_cnt} random n=5,6 + {n7_cnt} random n=7 "
        f"(all vs n! & brute Cond 1-3 & Tarjan & constructive; Claim verified on {claim_cnt} n=5 YES instances)"
    )


def suite_d_large_stress():
    """Larger multigraphs n=15..50 comparing linear Tarjan vs naive 3' and verifying constructive output."""
    rng = random.Random(424242)
    yes_cnt = 0
    total = 0

    # 1. Chain of 25 triangles (n = 51, 24 cut-vertices) with all interior blocks in D
    k_tri = 25
    n = 2 * k_tri + 1
    edges = []
    for i in range(k_tri):
        a, b, c = 2 * i, 2 * i + 1, 2 * i + 2
        edges.extend([(a, b), (b, c), (a, c)])
    f = [1] * n
    g = [1] * n
    f[0] = g[0] = 0
    f[n - 1] = g[n - 1] = 0
    assert verify_instance_full(n, edges, f, g) is True
    # Flip end-block vertex n-1 to (1,1) -> must be NO
    f_bad = list(f)
    g_bad = list(g)
    f_bad[n - 1] = g_bad[n - 1] = 1
    assert verify_instance_full(n, edges, f_bad, g_bad) is False
    # Make triangle #12 contain a non-D vertex while both ends are in D -> still NO
    f_bad2 = list(f_bad)
    g_bad2 = list(g_bad)
    f_bad2[25] = g_bad2[25] = 0
    assert verify_instance_full(n, edges, f_bad2, g_bad2) is False
    total += 3
    yes_cnt += 1

    # 2. Random multi-block / disconnected / dense multigraphs n = 15..35
    for _ in range(40):
        n = rng.randint(15, 35)
        edges = []
        # Build 1..3 components with articulation points + random extra edges + parallel edges
        n_blocks = rng.randint(2, 6)
        cur_v = 0
        for b in range(n_blocks):
            if cur_v >= n:
                break
            if b > 0 and rng.randint(0, 99) < 75:
                attach = rng.randint(0, cur_v - 1)
                sz = min(rng.randint(1, 7), n - cur_v)
                bverts = [attach] + list(range(cur_v, cur_v + sz))
                cur_v += sz
            else:
                sz = min(rng.randint(1, 8), n - cur_v)
                bverts = list(range(cur_v, cur_v + sz))
                cur_v += sz
            for i in range(len(bverts)):
                for j in range(i + 1, len(bverts)):
                    if rng.randint(0, 99) < 55:
                        edges.extend([(bverts[i], bverts[j])] * rng.choice([1, 1, 2]))
            # Ensure block is at least connected if sz >= 1
            for i in range(1, len(bverts)):
                edges.append((bverts[i - 1], bverts[i]))
        mult = build_mult_matrix(n, edges)
        degs = degrees_from_mult(n, mult)
        f, g = [], []
        op2 = rng.randint(0, 1) == 1
        for d in degs:
            pool = valid_fg_pairs_for_deg(d, sum_le_2=op2)
            if (1, 1) in pool and rng.randint(0, 99) < 55:
                a, b = 1, 1
            else:
                a, b = rng.choice(pool)
            f.append(a)
            g.append(b)
        res = verify_instance_full(n, edges, f, g)
        total += 1
        if res:
            yes_cnt += 1

    print(f"[PASS] Suite D: Larger stress tests n=15..51 ({total} multigraphs incl. 25-triangle chain, {yes_cnt} YES, all Tarjan==3' & constructive verified)")


def main():
    t0 = time.monotonic_ns()
    audit_self(__file__)
    print("[PASS] Check 0: Self-AST purity audit (zero float, zero complex, zero ast.Div)")
    suite_a_all_2m_orientations()
    suite_b_exhaustive_small()
    suite_c_adversarial_and_random_n5_to_n7()
    suite_d_large_stress()
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"\nALL INDEPENDENT CHECKS PASSED in {elapsed_ms} ms (pure int, zero float/complex/ast.Div).")


if __name__ == "__main__":
    main()
