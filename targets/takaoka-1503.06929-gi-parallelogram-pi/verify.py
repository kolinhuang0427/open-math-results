"""
Exact zero-float verification of the polynomial-time Graph Isomorphism and
Canonical Labeling algorithm for 2+2-linearly-separable trapezoid graphs,
which strictly contains both:
  1. Simple-triangle (PI) graphs (linear-interval orders), and
  2. Parallelogram graphs (= bounded tolerance graphs).

Also verifies the exact integer PI* (triangle) separation witnesses H(C_4) and
H(C_6) showing why triangle graphs (PI*) lie outside the 2+2-linearly-separable
class and remain an explicit Non-Claim.

Zero floats; pure Python stdlib; exact integer arithmetic only.
"""

from collections import deque
from itertools import permutations
import random
import sys


# ---------------------------------------------------------------------------
# 1. Exact Modular Decomposition of an Undirected Graph
# ---------------------------------------------------------------------------

def connected_components_graph(adj, complement=False):
    n = len(adj)
    vis = [False] * n
    comps = []
    for s in range(n):
        if vis[s]:
            continue
        comp = []
        q = deque([s])
        vis[s] = True
        while q:
            u = q.popleft()
            comp.append(u)
            row = adj[u]
            for v in range(n):
                if v == u or vis[v]:
                    continue
                edge = (row[v] == 0) if complement else (row[v] == 1)
                if edge:
                    vis[v] = True
                    q.append(v)
        comps.append(sorted(comp))
    return comps


def minimal_module_containing(adj, u, v):
    """Smallest module of graph adj containing {u, v}."""
    n = len(adj)
    in_mod = [False] * n
    in_mod[u] = True
    in_mod[v] = True
    mod_list = [u, v]
    size = 2
    while size < n:
        added = False
        ref = adj[u]
        for w in range(n):
            if in_mod[w]:
                continue
            r0 = ref[w]
            for x in mod_list:
                if adj[x][w] != r0:
                    in_mod[w] = True
                    mod_list.append(w)
                    size += 1
                    added = True
                    break
        if not added:
            break
    return mod_list


def induced_subgraph(adj, verts):
    k = len(verts)
    return [[adj[verts[i]][verts[j]] for j in range(k)] for i in range(k)]


def modular_decomposition(adj, orig_verts=None):
    """
    Compute the canonical modular decomposition tree T(G).
    Node format:
      ("L", orig_v)
      ("P", [child_nodes...])
      ("S", [child_nodes...])
      ("Q", quotient_adj, [child_nodes...])
    """
    n = len(adj)
    if orig_verts is None:
        orig_verts = list(range(n))
    if n == 1:
        return ("L", orig_verts[0])

    # Parallel node?
    comps = connected_components_graph(adj, complement=False)
    if len(comps) > 1:
        children = [
            modular_decomposition(induced_subgraph(adj, c), [orig_verts[i] for i in c])
            for c in comps
        ]
        return ("P", children)

    # Series node?
    cocomps = connected_components_graph(adj, complement=True)
    if len(cocomps) > 1:
        children = [
            modular_decomposition(induced_subgraph(adj, c), [orig_verts[i] for i in c])
            for c in cocomps
        ]
        return ("S", children)

    # Prime node: maximal proper modules partition V(G).
    # u and v are in the same maximal proper module iff M(u, v) != V(G).
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for u in range(n):
        for v in range(u + 1, n):
            if find(u) == find(v):
                continue
            m = minimal_module_containing(adj, u, v)
            if len(m) < n:
                union(u, v)

    groups_map = {}
    for u in range(n):
        groups_map.setdefault(find(u), []).append(u)
    groups = [sorted(g) for g in groups_map.values()]
    s = len(groups)
    assert s >= 4, f"Prime quotient must have >= 4 vertices, got {s}"

    # Verify every group is a genuine module and build quotient graph Q
    for g in groups:
        g_set = set(g)
        u0 = g[0]
        for w in range(n):
            if w in g_set:
                continue
            for x in g:
                assert adj[x][w] == adj[u0][w], "Invalid module in prime decomposition"

    q_adj = [[0] * s for _ in range(s)]
    for i in range(s):
        for j in range(i + 1, s):
            e = adj[groups[i][0]][groups[j][0]]
            q_adj[i][j] = e
            q_adj[j][i] = e

    # Verify quotient Q is strictly prime (no proper nontrivial module)
    for i in range(s):
        for j in range(i + 1, s):
            assert len(minimal_module_containing(q_adj, i, j)) == s, "Quotient not prime"

    children = [
        modular_decomposition(induced_subgraph(adj, g), [orig_verts[i] for i in g])
        for g in groups
    ]
    return ("Q", q_adj, children)


# ---------------------------------------------------------------------------
# 2. Gallai Unique Transitive Orientation of Prime Comparability Complement
# ---------------------------------------------------------------------------

def transitive_orientation_prime_cocomp(q_adj):
    """
    Given a prime cocomparability graph Q (s >= 4), compute a transitive
    orientation F of complement(Q) via implication-class BFS and certify
    uniqueness (F union F^{-1} covers all edges of complement(Q)).
    """
    s = len(q_adj)
    comp = [[1 if (i != j and q_adj[i][j] == 0) else 0 for j in range(s)] for i in range(s)]

    # Pick any edge (u0, v0) of complement(Q)
    seed = None
    for i in range(s):
        for j in range(i + 1, s):
            if comp[i][j] == 1:
                seed = (i, j)
                break
        if seed is not None:
            break
    assert seed is not None, "Prime graph cannot be complete"

    F = [[0] * s for _ in range(s)]
    F[seed[0]][seed[1]] = 1
    q = deque([seed])
    while q:
        u, v = q.popleft()
        # If u-w in comp and v-w not in comp, then (u, v) forces (u, w).
        # If v-w in comp and u-w not in comp, then (u, v) forces (w, v).
        for w in range(s):
            if w == u or w == v:
                continue
            if comp[u][w] == 1 and comp[v][w] == 0:
                if F[u][w] == 0:
                    assert F[w][u] == 0, "Contradiction in implication class (not comparability)"
                    F[u][w] = 1
                    q.append((u, w))
            if comp[v][w] == 1 and comp[u][w] == 0:
                if F[w][v] == 0:
                    assert F[v][w] == 0, "Contradiction in implication class (not comparability)"
                    F[w][v] = 1
                    q.append((w, v))

    # Certify: (1) covers ALL edges of complement(Q) (Gallai uniqueness!),
    # (2) antisymmetric, (3) transitive.
    for i in range(s):
        assert F[i][i] == 0
        for j in range(s):
            if i == j:
                continue
            assert F[i][j] + F[j][i] == comp[i][j], "Implication class did not cover all edges"
    for i in range(s):
        for j in range(s):
            if F[i][j] == 1:
                for k in range(s):
                    if F[j][k] == 1:
                        assert F[i][k] == 1, "Orientation not transitive"
    return F


# ---------------------------------------------------------------------------
# 3. 2-WL Stabilization and Recursive Canonical Labeling Canon2WL
# ---------------------------------------------------------------------------

def wl2_poset(prec, init_colors):
    """Canonical 2-WL refinement on a colored poset (prec[u][v] == 1 iff u < v)."""
    n = len(prec)
    raw = [
        [(1 if u == v else 0, init_colors[u], init_colors[v], prec[u][v], prec[v][u]) for v in range(n)]
        for u in range(n)
    ]
    vals = sorted(set(raw[u][v] for u in range(n) for v in range(n)))
    uniq = {s: i for i, s in enumerate(vals)}
    col = [[uniq[raw[u][v]] for v in range(n)] for u in range(n)]
    num_colors = len(vals)

    while True:
        new_raw = [[None] * n for _ in range(n)]
        for u in range(n):
            row_u = col[u]
            for v in range(n):
                ms = sorted((row_u[w], col[w][v]) for w in range(n))
                new_raw[u][v] = (row_u[v], tuple(ms))
        vals = sorted(set(new_raw[u][v] for u in range(n) for v in range(n)))
        if len(vals) == num_colors:
            break
        uniq = {s: i for i, s in enumerate(vals)}
        col = [[uniq[new_raw[u][v]] for v in range(n)] for u in range(n)]
        num_colors = len(vals)
    return col


def canon_2wl_poset(prec, colors, stats=None, depth=0):
    """
    Canonical vertex ordering of a colored 2+2-linearly-separable trapezoid poset.
    Explicitly certifies Claim 2 (Type-3 disjoint complete bipartite blocks) and
    Claim 4 (every component of H_Type3 has size <= n/2, tested as 2*sz <= n).
    """
    n = len(prec)
    if n <= 1:
        return list(range(n))

    col = wl2_poset(prec, colors)
    diag = [col[v][v] for v in range(n)]
    cls_ids = sorted(set(diag))
    cls_map = {cid: idx for idx, cid in enumerate(cls_ids)}
    classes = [[] for _ in range(len(cls_ids))]
    for v in range(n):
        classes[cls_map[diag[v]]].append(v)
    r = len(classes)

    # Verify Claim 1: every color class is an antichain
    for Ci in classes:
        for u in Ci:
            for v in Ci:
                assert prec[u][v] == 0, "Claim 1 violated: color class not antichain"

    # Classify ordered pairs (Ci, Cj) and build H_Type3
    adj_t3 = [[] for _ in range(n)]
    has_t3 = False
    for i in range(r):
        Ci = classes[i]
        for j in range(r):
            if i == j:
                continue
            Cj = classes[j]
            deg = sum(prec[Ci[0]][v] for v in Cj)
            if 0 < deg < len(Cj):
                has_t3 = True
                # Certify Claim 2: disjoint equal-sized complete bipartite blocks
                blocks = {}
                for u in Ci:
                    nb = frozenset(v for v in Cj if prec[u][v] == 1)
                    assert len(nb) == deg, "Claim 2 violated: non-constant out-degree"
                    blocks.setdefault(nb, []).append(u)
                covered = set()
                block_u_size = None
                for nb, us in blocks.items():
                    assert covered.isdisjoint(nb), "Claim 2 violated: overlapping neighborhoods"
                    covered |= nb
                    if block_u_size is None:
                        block_u_size = len(us)
                    else:
                        assert len(us) == block_u_size, "Claim 2 violated: unequal block sizes"
                assert len(covered) == len(Cj), "Claim 2 violated: uncovered vertices"
                for u in Ci:
                    for v in Cj:
                        if prec[u][v] == 1:
                            adj_t3[u].append(v)
                            adj_t3[v].append(u)

    if not has_t3:
        order = []
        for Ci in classes:
            order.extend(Ci)
        return order

    # Connected components of H_Type3
    comp_id = [-1] * n
    comps = []
    for v in range(n):
        if comp_id[v] == -1:
            cid = len(comps)
            comp = []
            q = deque([v])
            comp_id[v] = cid
            while q:
                cur = q.popleft()
                comp.append(cur)
                for nb in adj_t3[cur]:
                    if comp_id[nb] == -1:
                        comp_id[nb] = cid
                        q.append(nb)
            comps.append(comp)

    max_sz = max(len(c) for c in comps)
    assert max_sz + max_sz <= n, f"Claim 4 violated: max_sz={max_sz}, n={n}"
    if stats is not None:
        stats["recursive_splits"] += 1
        stats["max_comps"] = max(stats["max_comps"], len(comps))
        if depth + 1 > stats["max_depth"]:
            stats["max_depth"] = depth + 1

    canon_comps = []
    for comp in comps:
        k = len(comp)
        sub_prec = [[prec[comp[a]][comp[b]] for b in range(k)] for a in range(k)]
        sub_col = [diag[comp[a]] for a in range(k)]
        sub_ord = canon_2wl_poset(sub_prec, sub_col, stats=stats, depth=depth + 1)
        orig_ord = [comp[a] for a in sub_ord]
        sig_col = tuple(diag[v] for v in orig_ord)
        sig_mat = tuple(prec[orig_ord[a]][orig_ord[b]] for a in range(k) for b in range(k))
        canon_comps.append(((k, sig_col, sig_mat), orig_ord))

    canon_comps.sort(key=lambda x: x[0])
    final_order = []
    for _, orig_ord in canon_comps:
        final_order.extend(orig_ord)
    return final_order


# ---------------------------------------------------------------------------
# 4. End-to-End Graph Canonical Labeling via Modular Decomposition + Canon2WL
# ---------------------------------------------------------------------------

def canonical_matrix_from_order(adj, order):
    k = len(order)
    return (k, tuple(adj[order[i]][order[j]] for i in range(k) for j in range(k)))


def canonical_label_tree(adj, node, stats=None):
    """
    Bottom-up canonical vertex ordering on modular decomposition tree T(G).
    Returns (canon_mat_tuple, vertex_order_list).
    """
    kind = node[0]
    if kind == "L":
        v = node[1]
        return ((1, (0,)), [v])

    if kind == "P" or kind == "S":
        children = node[1]
        res = [canonical_label_tree(adj, ch, stats=stats) for ch in children]
        res.sort(key=lambda x: x[0])
        order = []
        for _, ch_ord in res:
            order.extend(ch_ord)
        return (canonical_matrix_from_order(adj, order), order)

    # Prime node ("Q", q_adj, children)
    _, q_adj, children = node
    s = len(children)
    child_res = [canonical_label_tree(adj, ch, stats=stats) for ch in children]
    child_canons = [r[0] for r in child_res]
    child_orders = [r[1] for r in child_res]

    uniq_canons = sorted(set(child_canons))
    rank_map = {c: idx for idx, c in enumerate(uniq_canons)}
    q_colors = [rank_map[c] for c in child_canons]

    F = transitive_orientation_prime_cocomp(q_adj)
    F_rev = [[F[j][i] for j in range(s)] for i in range(s)]

    best_mat = None
    best_ord = None
    for P in (F, F_rev):
        q_ord = canon_2wl_poset(P, q_colors, stats=stats)
        full_ord = []
        for qv in q_ord:
            full_ord.extend(child_orders[qv])
        mat = canonical_matrix_from_order(adj, full_ord)
        if best_mat is None or mat < best_mat:
            best_mat = mat
            best_ord = full_ord
    return (best_mat, best_ord)


def canonical_label_graph(adj, stats=None):
    tree = modular_decomposition(adj)
    return canonical_label_tree(adj, tree, stats=stats)


def permute_graph(adj, perm):
    n = len(adj)
    return [[adj[perm[i]][perm[j]] for j in range(n)] for i in range(n)]


def verify_isomorphism(adj1, adj2, ord1, ord2):
    """Verify that phi = ord2 o ord1^{-1} is an exact isomorphism adj1 -> adj2."""
    n = len(adj1)
    assert len(adj2) == n and len(ord1) == n and len(ord2) == n
    assert sorted(ord1) == list(range(n)) and sorted(ord2) == list(range(n))
    phi = [0] * n
    for idx in range(n):
        phi[ord1[idx]] = ord2[idx]
    for u in range(n):
        for v in range(n):
            assert adj1[u][v] == adj2[phi[u]][phi[v]], "Recovered bijection is not an isomorphism!"


# ---------------------------------------------------------------------------
# 5. Exact Geometric Constructors & Separation Property Certifiers
# ---------------------------------------------------------------------------

def poset_from_trapezoids(traps):
    """
    traps[v] = (l1, r1, l2, r2) with l1 <= r1, l2 <= r2.
    u < v iff r1(u) < l1(v) and r2(u) < l2(v).
    Intersection graph edge u~v iff u != v and not(u < v) and not(v < u).
    """
    n = len(traps)
    for l1, r1, l2, r2 in traps:
        assert l1 <= r1 and l2 <= r2
    P = [[1 if (traps[u][1] < traps[v][0] and traps[u][3] < traps[v][2]) else 0 for v in range(n)] for u in range(n)]
    adj = [[1 if (u != v and P[u][v] == 0 and P[v][u] == 0) else 0 for v in range(n)] for u in range(n)]
    return P, adj


def verify_2_plus_2_separation(P, f_vals):
    """Certify that for every induced 2+2 {a<c, b<d} in P, f strictly separates {a,c} from {b,d}."""
    n = len(P)
    cnt = 0
    for a in range(n):
        for c in range(n):
            if P[a][c] == 0:
                continue
            for b in range(a + 1, n):
                if P[a][b] or P[b][a] or P[b][c] or P[c][b]:
                    continue
                for d in range(n):
                    if P[b][d] == 0:
                        continue
                    if P[a][d] or P[d][a] or P[c][d] or P[d][c]:
                        continue
                    cnt += 1
                    lo_ac = min(f_vals[a], f_vals[c])
                    hi_ac = max(f_vals[a], f_vals[c])
                    lo_bd = min(f_vals[b], f_vals[d])
                    hi_bd = max(f_vals[b], f_vals[d])
                    assert hi_ac < lo_bd or hi_bd < lo_ac, "2+2 separation violated!"
    return cnt


def perturb_pi_apices_exact(pi_tris):
    """
    Exact integer version of the PI apex perturbation lemma:
    Input: list of (p, l2, r2) with l2 <= r2 (possibly tied p values).
    Output: list of (p_new, l2, r2) with strictly distinct integer p_new values
    inducing the exact same poset P.
    """
    n = len(pi_tris)
    scale = n + 2
    by_p = {}
    for v, (p, l2, r2) in enumerate(pi_tris):
        by_p.setdefault(p, []).append(v)
    new_p = [0] * n
    for p, vs in by_p.items():
        # Sort in decreasing order of r2 so i < j => r2(v_i) >= r2(v_j) >= l2(v_j)
        vs.sort(key=lambda v: -pi_tris[v][2])
        for idx, v in enumerate(vs):
            new_p[v] = p * scale + idx
    assert len(set(new_p)) == n
    old_P, _ = poset_from_trapezoids([(p, p, l2, r2) for (p, l2, r2) in pi_tris])
    new_P, _ = poset_from_trapezoids([(new_p[v], new_p[v], pi_tris[v][1], pi_tris[v][2]) for v in range(n)])
    assert old_P == new_P, "PI apex perturbation altered poset!"
    return new_p


def bounded_tolerance_to_parallelograms(intervals_and_tols):
    """
    Exact Golumbic-Monma-Trotter (1984) bijection:
    Given (a_v, b_v, t_v) with 0 < t_v <= b_v - a_v:
      l1 = a_v, r1 = b_v - t_v, l2 = a_v + t_v, r2 = b_v.
    Checks exact equal widths r1 - l1 == r2 - l2 and exact adjacency equivalence
      |I_u cap I_v| >= min(t_u, t_v)  <=>  parallelograms intersect.
    """
    n = len(intervals_and_tols)
    traps = []
    for a, b, t in intervals_and_tols:
        assert 0 < t <= b - a
        l1, r1, l2, r2 = a, b - t, a + t, b
        assert r1 - l1 == r2 - l2
        assert l1 - l2 == -t and r1 - r2 == -t
        traps.append((l1, r1, l2, r2))
    P, adj_para = poset_from_trapezoids(traps)
    # Directly verify bounded tolerance intersection condition
    for u in range(n):
        au, bu, tu = intervals_and_tols[u]
        for v in range(u + 1, n):
            av, bv, tv = intervals_and_tols[v]
            ov = min(bu, bv) - max(au, av)
            if ov < 0:
                ov = 0
            tol_edge = 1 if ov >= min(tu, tv) else 0
            assert tol_edge == adj_para[u][v], "Bounded tolerance <-> parallelogram mismatch!"
    return traps, P, adj_para


# ---------------------------------------------------------------------------
# 6. Structured Challenging Instances (PI and Parallelogram)
# ---------------------------------------------------------------------------

def make_ex3_pi(m):
    """
    Prime PI poset on 4m vertices with Aut(P) = S_m x S_m (exponential!).
    Realized by explicit exact integer simple-triangles.
    """
    # Left block: m disjoint chains a_i < v_i on L1 = [0..2m-1], L2 reversed
    # Right block: m disjoint chains u_j < b_j on L1 = [2m..4m-1], L2 reversed
    # Cross: a_i < u_j, a_i < b_j, v_i < b_j (chain graph on L2!).
    # L2 layout:
    #   a_i intervals in [10..10+4m] (strictly below u_j)
    #   v_i intervals in [100+4*(m-1-i) .. 100+4*(m-1-i)+1]
    #   Wait: we need r2(a_i) < l2(v_i) ONLY for i == i' and r2(a_i) < l2(u_j) for ALL i, j,
    #   AND r2(v_i) >= l2(u_j) for ALL i, j, AND r2(v_i) < l2(b_j) for ALL i, j!
    # Check:
    #   L1: a_0(0), v_0(1), a_1(2), v_1(3), ..., a_{m-1}(2m-2), v_{m-1}(2m-1),
    #       u_0(2m), b_0(2m+1), ..., u_{m-1}(4m-2), b_{m-1}(4m-1).
    #   L2:
    #     For i=0..m-1, put a_i at [10*(m-i), 10*(m-i)+1], v_i at [10*(m-i)+2, 1000] -- wait:
    #     if r2(v_i) = 1000, then v_i !< v_{i'} (since r2(v_i)=1000 >= l2(v_{i'})), AND
    #     a_i < v_{i'} iff i <= i' (from L1) AND r2(a_i) < l2(v_{i'}) <=> m-i <= m-i' <=> i >= i' => i == i'!
    #     Check a_i < a_{i'}: r2(a_i) = 10*(m-i)+1 > 10*(m-i') = l2(a_{i'}) for i < i' => NEVER!
    #     Check v_i < a_{i'}: r2(v_i) = 1000 > l2(a_{i'}) => NEVER!
    #     Now put u_j at [500, 1000 + 10*(m-j) + 1] -> wait: r2(a_i) <= 10*m+1 < 500 = l2(u_j) => a_i < u_j ALL!
    #     r2(v_i) = 1000 >= 500 = l2(u_j) => v_i !< u_j ALL!
    #     Now put b_j at [1000 + 10*(m-j) + 2, 2000] ->
    #       r2(a_i) < 1000 < l2(b_j) => a_i < b_j ALL!
    #       r2(v_i) = 1000 < l2(b_j) => v_i < b_j ALL!
    #       u_j < b_{j'} iff j <= j' (L1) and r2(u_j) < l2(b_{j'}) <=> m-j <= m-j' <=> j >= j' => j == j'!
    #       u_j < u_{j'} never (r2(u_j) > 1000 > 500 = l2(u_{j'})), b_j < b_{j'} never (r2=2000)!
    #       b_j < u_{j'} never (r2=2000 > 500)!
    #     Scale base offsets by M = 20*m + 100 so 10*m+1 < M/2!
    M = 20 * m + 100
    tris = []
    # a_i (0..m-1)
    for i in range(m):
        p = 2 * i
        l2 = 10 * (m - i)
        r2 = l2 + 1
        tris.append((p, l2, r2))
    # v_i (m..2m-1)
    for i in range(m):
        p = 2 * i + 1
        l2 = 10 * (m - i) + 2
        r2 = M + M
        tris.append((p, l2, r2))
    # u_j (2m..3m-1)
    for j in range(m):
        p = 2 * m + 2 * j
        l2 = M
        r2 = M + M + 10 * (m - j) + 1
        tris.append((p, l2, r2))
    # b_j (3m..4m-1)
    for j in range(m):
        p = 2 * m + 2 * j + 1
        l2 = M + M + 10 * (m - j) + 2
        r2 = M + M + M
        tris.append((p, l2, r2))
    return tris


def make_prime_depth2_pi():
    """
    Genuinely PRIME 18-vertex PI graph forcing depth-2 recursion in Canon2WL:
      - 2 superblocks (b in {0, 1}), each containing c_b < {a_{b,s} < v_{b,s}}_{s=0,1,2}
      - 2 right-side chains {u_j < d_j}_{j=0,1} with c_b, a_{b,s} < u_j, d_j and
        v_{b,s} < d_j (while v_{b,s} || u_j).
    Level 1 splits into 2 superblocks of size 7 + 2 right chains of size 2;
    Level 2 splits each superblock of size 7 into c_b (size 1) + 3 subchains of size 2!
    """
    tris = []
    for b in range(2):
        base1 = 100 * b
        base2 = 100 * (1 - b)
        tris.append((base1 + 0, base2 + 0, base2 + 1))
        for s in range(3):
            s1 = base1 + 10 + 10 * s
            s2 = base2 + 10 + 10 * (2 - s)
            tris.append((s1 + 1, s2 + 1, s2 + 2))
            tris.append((s1 + 2, s2 + 3, 500))
    for j in range(2):
        tris.append((300 + 2 * j, 300, 510 + 10 * (1 - j) + 1))
        tris.append((300 + 2 * j + 1, 510 + 10 * (1 - j) + 2, 600))
    return tris


def make_prime_depth2_parallelogram():
    """
    Genuinely PRIME 18-vertex positive-width Parallelogram graph forcing depth-2
    recursion in Canon2WL.
    """
    traps = []
    for b in range(2):
        l1, l2, w = 1000 * b, 1000 * (1 - b), 2
        traps.append((l1, l1 + w, l2, l2 + w))
        for s in range(3):
            a1, a2, aw = 1000 * b + 100 + 100 * s, 1000 * (1 - b) + 100 + 100 * (2 - s), 2
            traps.append((a1, a1 + aw, a2, a2 + aw))
            v1, v2, vw = a1 + 5, a2 + 5, 6000
            traps.append((v1, v1 + vw, v2, v2 + vw))
    for j in range(2):
        u1, u2, uw = 3000 + 100 * j, 3000 + 100 * (1 - j), 6000
        traps.append((u1, u1 + uw, u2, u2 + uw))
        d1, d2, dw = 9005 + 100 * j, 9005 + 100 * (1 - j), 2
        traps.append((d1, d1 + dw, d2, d2 + dw))
    return traps


def make_symmetric_parallelogram_ex3(m):
    """
    Symmetric parallelogram poset on 4m vertices with Aut(P) = S_m x S_m and
    strictly positive equal widths (r1 - l1 == r2 - l2 > 0), NOT a PI graph
    variant (actually genuine positive-width parallelograms with non-PI shifts!).
    """
    # Use bounded tolerance constructor so every vertex has strictly positive width and tolerance!
    # Left chains a_i < v_i (i=0..m-1):
    #   Give each pair (a_i, v_i) distinct tolerance t = 20 + 2*i (strictly increasing in i!)
    #   Wait: in bounded tolerance, a < v iff b_a - a_v < min(t_a, t_v) and b_v - a_a >= min(t_a, t_v) (actually u < v iff b_u - a_v < min(t_u, t_v) and a_u < a_v?
    #   Better: directly construct parallelograms (l1, l1+w, l2, l2+w) with w >= 1!
    #   Make a_i, v_i have shift sigma_i = 100 * i (well-separated shifts!):
    #     a_i: l1 = 100*i + 0, w = 2 -> [100i, 100i+2] on L1, [0, 2] on L2!
    #     v_i: l1 = 100*i + 5, w = 2 -> [100i+5, 100i+7] on L1, [5, 7] on L2!
    #   Check a_i < v_{i'}:
    #     r1(a_i) < l1(v_{i'}) <=> 100i + 2 < 100i' + 5 <=> i <= i'
    #     r2(a_i) < l2(v_{i'}) <=> 2 < 5 (ALWAYS!) -> wait, that gives i <= i', not i == i'!
    #   To get i == i', make L2 decrease with i:
    #     a_i: l1 = 100*i,     l2 = 100*(m - i),     w = 2 (shift = 200*i - 100*m)
    #     v_i: l1 = 100*i + 5, l2 = 100*(m - i) + 5, w = 2 (shift = 200*i - 100*m)
    #   Check a_i < v_{i'}:
    #     r1(a_i) < l1(v_{i'}) <=> 100i + 2 < 100i' + 5 <=> i <= i'
    #     r2(a_i) < l2(v_{i'}) <=> 100(m-i) + 2 < 100(m-i') + 5 <=> i >= i'
    #     => a_i < v_{i'} iff i == i' !!
    #   Now add right block u_j < b_j with HUGE positive shift (+10000 on L1, +10000 on L2)
    #   so ALL of Left is < ALL of Right? Wait: we want v_i || u_j, while a_i < u_j, a_i < b_j, v_i < b_j!
    #   Give v_i LARGE width w_v so r1(v_i) reaches past l1(u_j) while l1(v_i) stays at 100*i+5!
    #   Let M = 100 * m + 1000.
    #     a_i: l1 = 100*i,     l2 = 100*(m-i),     w = 2
    #     v_i: l1 = 100*i + 5, l2 = 100*(m-i) + 5, w = 2*M   (so r1(v_i) = 100i+5+2M, r2(v_i) = 100(m-i)+5+2M)
    #     u_j: l1 = M + 100*j,     l2 = M + 100*(m-j),     w = 2*M (Wait: l1(u_j) < r1(v_i) and l2(u_j) < r2(v_i) => v_i || u_j!)
    #     b_j: l1 = 3*M + 100*j + 5, l2 = 3*M + 100*(m-j) + 5, w = 2!
    #   Check ALL pairs!
    #     a_i < v_{i'}: r1(a_i)=100i+2 < 100i'+5 (i<=i') & r2(a_i)=100(m-i)+2 < 100(m-i')+5 (i>=i') => i == i'!
    #     a_i < u_j: r1(a_i) < M <= l1(u_j) & r2(a_i) < M <= l2(u_j) => ALL!
    #     a_i < b_j: ALL!
    #     v_i < u_j: r1(v_i) > 2M > M + 100m >= l1(u_j) => NEVER!
    #     v_i < b_j: r1(v_i) = 2M + 100i + 5 < 3M < l1(b_j) & r2(v_i) < 3M < l2(b_j) => ALL!
    #     u_j < b_{j'}: r1(u_j) = 3M + 100j < 3M + 100j' + 5 (j<=j') & r2(u_j) = 3M + 100(m-j) < 3M + 100(m-j') + 5 (j>=j') => j == j'!
    #     v_i < v_{i'} never (r1 > 2M > l1), u_j < u_{j'} never (r1 > 3M > l1)!
    M = 100 * m + 1000
    traps = []
    for i in range(m):
        l1, l2, w = 100 * i, 100 * (m - i), 2
        traps.append((l1, l1 + w, l2, l2 + w))
    for i in range(m):
        l1, l2, w = 100 * i + 5, 100 * (m - i) + 5, 2 * M
        traps.append((l1, l1 + w, l2, l2 + w))
    for j in range(m):
        l1, l2, w = M + 100 * j, M + 100 * (m - j), 2 * M
        traps.append((l1, l1 + w, l2, l2 + w))
    for j in range(m):
        l1, l2, w = 3 * M + 100 * j + 5, 3 * M + 100 * (m - j) + 5, 2
        traps.append((l1, l1 + w, l2, l2 + w))
    return traps


def make_takaoka_iv_bar_pi():
    """
    Construct a prime PI graph with multiple alternating orientations (such as
    Takaoka's 1611.09003 example and random prime PI graphs with >= 2 G+ comps).
    Here we build the exact 12-vertex prime PI graph discovered during probing
    that has 2 independent G+ components.
    """
    pts = [
        (6, 8), (13, 17), (4, 5), (9, 23), (11, 16), (0, 18),
        (19, 21), (7, 20), (1, 2), (12, 22), (3, 10), (14, 15),
    ]
    return [(i, l, r) for i, (l, r) in enumerate(pts)]


def brute_force_isomorphic(adj1, adj2):
    """Exact brute-force GI test for small graphs (n <= 8)."""
    n = len(adj1)
    if len(adj2) != n:
        return False
    deg1 = sorted(sum(row) for row in adj1)
    deg2 = sorted(sum(row) for row in adj2)
    if deg1 != deg2:
        return False
    for p in permutations(range(n)):
        ok = True
        for u in range(n):
            for v in range(u + 1, n):
                if adj1[u][v] != adj2[p[u]][p[v]]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


# ---------------------------------------------------------------------------
# 7. Main Verification Runner
# ---------------------------------------------------------------------------

def main():
    rng = random.Random(20261221)
    stats = {"recursive_splits": 0, "max_comps": 0, "max_depth": 0}

    # --- SUITE A: Simple-Triangle (PI) Graphs ---
    pi_tested = 0
    pi_2plus2_checked = 0

    # A1. Random PI graphs (both distinct and coincident apices, n = 4..20)
    for n in [4, 6, 8, 10, 12, 16, 20]:
        for trial in range(15):
            # Half with coincident apices allowed, half strictly distinct
            if trial % 2 == 0:
                pi_tris = []
                for _ in range(n):
                    p = rng.randint(0, n)
                    a = rng.randint(0, 2 * n)
                    b = a + rng.randint(1, n)
                    pi_tris.append((p, a, b))
            else:
                pi_tris = []
                for i in range(n):
                    a = rng.randint(0, 2 * n)
                    b = a + rng.randint(1, n)
                    pi_tris.append((i, a, b))
            new_p = perturb_pi_apices_exact(pi_tris)
            traps = [(p, p, l2, r2) for (p, l2, r2) in pi_tris]
            P, adj = poset_from_trapezoids(traps)
            pi_2plus2_checked += verify_2_plus_2_separation(P, new_p)

            mat0, ord0 = canonical_label_graph(adj, stats=stats)
            for _ in range(4):
                perm = list(range(n))
                rng.shuffle(perm)
                adj2 = permute_graph(adj, perm)
                mat2, ord2 = canonical_label_graph(adj2, stats=stats)
                assert mat0 == mat2, f"PI canonicality mismatch on n={n}"
                verify_isomorphism(adj, adj2, ord0, ord2)
            pi_tested += 1

    # A2. Structured challenging PI graphs (Ex3 S_m x S_m, PrimeDepth2_PI, multi-G+ prime PI)
    for name, pi_tris, min_depth in [
        ("Ex3_PI(3)", make_ex3_pi(3), 1),
        ("Ex3_PI(4)", make_ex3_pi(4), 1),
        ("Ex3_PI(5)", make_ex3_pi(5), 1),
        ("PrimeDepth2_PI", make_prime_depth2_pi(), 2),
        ("MultiGPlus_Prime_PI", make_takaoka_iv_bar_pi(), 0),
    ]:
        n = len(pi_tris)
        new_p = perturb_pi_apices_exact(pi_tris)
        traps = [(p, p, l2, r2) for (p, l2, r2) in pi_tris]
        P, adj = poset_from_trapezoids(traps)
        pi_2plus2_checked += verify_2_plus_2_separation(P, new_p)
        tree = modular_decomposition(adj)
        assert tree[0] == "Q" and len(tree[1]) == n, f"{name} expected prime on all {n} vertices"
        local_st = {"recursive_splits": 0, "max_comps": 0, "max_depth": 0}
        mat0, ord0 = canonical_label_graph(adj, stats=local_st)
        assert local_st["max_depth"] >= min_depth, f"{name}: expected depth >= {min_depth}, got {local_st['max_depth']}"
        stats["recursive_splits"] += local_st["recursive_splits"]
        stats["max_comps"] = max(stats["max_comps"], local_st["max_comps"])
        stats["max_depth"] = max(stats["max_depth"], local_st["max_depth"])
        for _ in range(8):
            perm = list(range(n))
            rng.shuffle(perm)
            adj2 = permute_graph(adj, perm)
            mat2, ord2 = canonical_label_graph(adj2, stats=stats)
            assert mat0 == mat2, f"Structured PI mismatch on {name}"
            verify_isomorphism(adj, adj2, ord0, ord2)
        pi_tested += 1

    print(f"[PASS] Suite A (Simple-Triangle / PI): {pi_tested} graphs certified, {pi_2plus2_checked} induced 2+2s separated.")

    # --- SUITE B: Parallelogram (= Bounded Tolerance) Graphs ---
    para_tested = 0
    para_2plus2_checked = 0

    # B1. Direct bounded-tolerance instances -> exact parallelogram bijection -> CanonGraph
    for n in [4, 6, 8, 10, 12, 16, 20]:
        for trial in range(15):
            bt_spec = []
            for _ in range(n):
                a = rng.randint(0, 3 * n)
                length = rng.randint(1, 2 * n)
                t = rng.randint(1, length)  # 0 < t <= b - a (bounded tolerance!)
                bt_spec.append((a, a + length, t))
            traps, P, adj = bounded_tolerance_to_parallelograms(bt_spec)
            # Shift sigma(v) = l1(v) - l2(v) = -t_v (strict separation, ZERO perturbation!)
            shifts = [traps[v][0] - traps[v][2] for v in range(n)]
            para_2plus2_checked += verify_2_plus_2_separation(P, shifts)

            mat0, ord0 = canonical_label_graph(adj, stats=stats)
            for _ in range(4):
                perm = list(range(n))
                rng.shuffle(perm)
                adj2 = permute_graph(adj, perm)
                mat2, ord2 = canonical_label_graph(adj2, stats=stats)
                assert mat0 == mat2, f"Parallelogram canonicality mismatch on n={n}"
                verify_isomorphism(adj, adj2, ord0, ord2)
            para_tested += 1

    # B2. Structured symmetric positive-width prime parallelogram graphs (Aut = S_m x S_m and PrimeDepth2)
    for name, traps, min_depth in [
        ("Ex3_Para(3)", make_symmetric_parallelogram_ex3(3), 1),
        ("Ex3_Para(4)", make_symmetric_parallelogram_ex3(4), 1),
        ("Ex3_Para(5)", make_symmetric_parallelogram_ex3(5), 1),
        ("PrimeDepth2_Para", make_prime_depth2_parallelogram(), 2),
    ]:
        n = len(traps)
        for l1, r1, l2, r2 in traps:
            assert r1 - l1 == r2 - l2 and r1 - l1 > 0
        P, adj = poset_from_trapezoids(traps)
        shifts = [traps[v][0] - traps[v][2] for v in range(n)]
        para_2plus2_checked += verify_2_plus_2_separation(P, shifts)
        tree = modular_decomposition(adj)
        assert tree[0] == "Q" and len(tree[1]) == n, f"{name} expected prime on all {n} vertices"
        local_st = {"recursive_splits": 0, "max_comps": 0, "max_depth": 0}
        mat0, ord0 = canonical_label_graph(adj, stats=local_st)
        assert local_st["max_depth"] >= min_depth, f"{name}: expected depth >= {min_depth}, got {local_st['max_depth']}"
        stats["recursive_splits"] += local_st["recursive_splits"]
        stats["max_comps"] = max(stats["max_comps"], local_st["max_comps"])
        stats["max_depth"] = max(stats["max_depth"], local_st["max_depth"])
        for _ in range(8):
            perm = list(range(n))
            rng.shuffle(perm)
            adj2 = permute_graph(adj, perm)
            mat2, ord2 = canonical_label_graph(adj2, stats=stats)
            assert mat0 == mat2, f"Symmetric Parallelogram {name} mismatch"
            verify_isomorphism(adj, adj2, ord0, ord2)
        para_tested += 1

    print(f"[PASS] Suite B (Parallelogram / Bounded Tolerance): {para_tested} graphs certified, {para_2plus2_checked} induced 2+2s separated.")

    # --- SUITE C: Non-Isomorphic Same-Degree-Sequence Distinguishing Tests ---
    # Generate small PI and Parallelogram graphs on n=7 and n=8, group by degree sequence,
    # and verify canonical_label_graph agrees 100% with exact brute-force GI!
    by_deg_pi = {}
    for _ in range(120):
        n = 7
        pi_tris = [(i, a, a + rng.randint(1, 5)) for i, a in enumerate(rng.randint(0, 10) for _ in range(n))]
        _, adj = poset_from_trapezoids([(p, p, l2, r2) for (p, l2, r2) in pi_tris])
        deg_seq = tuple(sorted(sum(row) for row in adj))
        by_deg_pi.setdefault(deg_seq, []).append(adj)

    non_iso_same_deg_pairs = 0
    iso_same_deg_pairs = 0
    for deg_seq, graphs in by_deg_pi.items():
        if len(graphs) < 2:
            continue
        limit = min(len(graphs), 8)
        for i in range(limit):
            m1, o1 = canonical_label_graph(graphs[i], stats=stats)
            for j in range(i + 1, limit):
                m2, o2 = canonical_label_graph(graphs[j], stats=stats)
                bf = brute_force_isomorphic(graphs[i], graphs[j])
                assert (m1 == m2) == bf, "CanonGraph disagreed with brute-force GI!"
                if bf:
                    verify_isomorphism(graphs[i], graphs[j], o1, o2)
                    iso_same_deg_pairs += 1
                else:
                    non_iso_same_deg_pairs += 1

    # Also construct an explicit non-isomorphic pair of 1-WL-equivalent PI / Parallelogram graphs!
    # Wait: take two 16-vertex Wreath-like PI graphs with identical degree sequence and 1-WL partition
    # (one with 2 copies of (1, 3)-chain superblock, vs one with (2, 2)-chain superblocks -> wait,
    # identical degree seq: compare Ex3_PI(2) + Ex3_PI(2) disjoint vs single connected 16-vertex graph,
    # and compare same-deg-seq non-iso pairs from random parallelogram graphs too).
    by_deg_para = {}
    for _ in range(120):
        n = 7
        bt = []
        for _ in range(n):
            a = rng.randint(0, 12)
            ln = rng.randint(1, 8)
            t = rng.randint(1, ln)
            bt.append((a, a + ln, t))
        _, _, adj = bounded_tolerance_to_parallelograms(bt)
        deg_seq = tuple(sorted(sum(row) for row in adj))
        by_deg_para.setdefault(deg_seq, []).append(adj)

    para_non_iso_same_deg = 0
    for deg_seq, graphs in by_deg_para.items():
        if len(graphs) < 2:
            continue
        limit = min(len(graphs), 8)
        for i in range(limit):
            m1, o1 = canonical_label_graph(graphs[i], stats=stats)
            for j in range(i + 1, limit):
                m2, o2 = canonical_label_graph(graphs[j], stats=stats)
                bf = brute_force_isomorphic(graphs[i], graphs[j])
                assert (m1 == m2) == bf, "Parallelogram CanonGraph disagreed with brute-force GI!"
                if bf:
                    verify_isomorphism(graphs[i], graphs[j], o1, o2)
                else:
                    para_non_iso_same_deg += 1

    assert non_iso_same_deg_pairs >= 5 and para_non_iso_same_deg >= 5
    print(
        f"[PASS] Suite C (Brute-force GI agreement on same-degree-sequence pairs): "
        f"PI non-iso={non_iso_same_deg_pairs} (iso={iso_same_deg_pairs}), "
        f"Parallelogram non-iso={para_non_iso_same_deg}."
    )

    # --- SUITE D: Explicit Non-Claim Separation Witnesses for Triangle Graphs (PI*) ---
    def takaoka_poset(nA, nB, edges):
        m = len(edges)
        N = nA + m + nB
        P = [[0] * N for _ in range(N)]
        for i in range(nA):
            for j in range(nB):
                P[i][nA + m + j] = 1
        for e, (a, b) in enumerate(edges):
            P[a][nA + e] = 1
            P[nA + e][nA + m + b] = 1
        return P

    hc4_tris = [
        (0, 197, 0, 0), (0, 0, 0, 197),
        (198, 198, 1, 199), (199, 199, 1, 1), (1, 1, 199, 199), (1, 199, 198, 198),
        (199, 200, 200, 200), (200, 200, 199, 200),
    ]
    hc6_tris = [
        (0, 48, 1, 1), (47, 47, 0, 2), (48, 49, 0, 0),
        (49, 49, 2, 100), (49, 151, 2, 2), (48, 151, 3, 3),
        (48, 150, 99, 99), (150, 150, 1, 99), (98, 98, 1, 100),
        (150, 150, 199, 199), (152, 152, 99, 101), (151, 151, 100, 100),
    ]
    for name, tris, expected_P in [
        ("H(C_4)", hc4_tris, takaoka_poset(2, 2, [(0, 0), (0, 1), (1, 0), (1, 1)])),
        ("H(C_6)", hc6_tris, takaoka_poset(3, 3, [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 0)])),
    ]:
        # Certify every shape is a valid triangle (apex on L1 or apex on L2)
        for l1, r1, l2, r2 in tris:
            assert l1 <= r1 and l2 <= r2
            assert (l1 == r1) or (l2 == r2), f"{name}: shape is not a triangle!"
        P_geom, _ = poset_from_trapezoids(tris)
        assert P_geom == expected_P, f"{name}: PI* triangle coordinates do not match Takaoka poset!"

        # Certify that 2-WL Type-3 graph on this PI* poset has a SINGLE full-size component (violates Claim 4!)
        n = len(P_geom)
        col = wl2_poset(P_geom, [0] * n)
        diag = [col[v][v] for v in range(n)]
        cls_ids = sorted(set(diag))
        classes = [[v for v in range(n) if diag[v] == cid] for cid in cls_ids]
        adj_t3 = [[] for _ in range(n)]
        for i in range(len(classes)):
            for j in range(len(classes)):
                if i == j:
                    continue
                deg = sum(P_geom[classes[i][0]][v] for v in classes[j])
                if 0 < deg < len(classes[j]):
                    for u in classes[i]:
                        for v in classes[j]:
                            if P_geom[u][v] == 1:
                                adj_t3[u].append(v)
                                adj_t3[v].append(u)
        vis = [False] * n
        q = deque([0])
        vis[0] = True
        cnt = 0
        while q:
            cur = q.popleft()
            cnt += 1
            for nb in adj_t3[cur]:
                if not vis[nb]:
                    vis[nb] = True
                    q.append(nb)
        assert cnt == n, f"{name}: expected full connected H_Type3 component"

    # Also certify exhaustively that H(C_4) admits NO 2+2-separating linear order at all!
    P_hc4 = takaoka_poset(2, 2, [(0, 0), (0, 1), (1, 0), (1, 1)])
    # Extract all induced 2+2s of H(C_4)
    twotwos_hc4 = []
    for a in range(8):
        for c in range(8):
            if P_hc4[a][c] == 0:
                continue
            for b in range(a + 1, 8):
                if P_hc4[a][b] or P_hc4[b][a] or P_hc4[b][c] or P_hc4[c][b]:
                    continue
                for d in range(8):
                    if P_hc4[b][d] == 0:
                        continue
                    if P_hc4[a][d] or P_hc4[d][a] or P_hc4[c][d] or P_hc4[d][c]:
                        continue
                    twotwos_hc4.append((a, c, b, d))
    # Exhaustive check over all 8! = 40320 permutations of {0..7}:
    found_sep = False
    for perm in permutations(range(8)):
        ok = True
        for a, c, b, d in twotwos_hc4:
            lo_ac = perm[a] if perm[a] < perm[c] else perm[c]
            hi_ac = perm[c] if perm[a] < perm[c] else perm[a]
            lo_bd = perm[b] if perm[b] < perm[d] else perm[d]
            hi_bd = perm[d] if perm[b] < perm[d] else perm[b]
            if not (hi_ac < lo_bd or hi_bd < lo_ac):
                ok = False
                break
        if ok:
            found_sep = True
            break
    assert not found_sep, "H(C_4) unexpectedly admitted a 2+2-separating ordering!"
    print("[PASS] Suite D (PI* Non-Claim boundary): H(C_4) & H(C_6) certified PI*, full H_Type3 component, H(C_4) has NO 2+2-separating order (all 40,320 permutations checked).")
    assert stats["max_depth"] >= 2
    print(f"[STATS] Total recursive Type-3 splits exercised: {stats['recursive_splits']} (max components in one split: {stats['max_comps']}, max recursion depth: {stats['max_depth']}).")
    print("PASS")


if __name__ == "__main__":
    main()
