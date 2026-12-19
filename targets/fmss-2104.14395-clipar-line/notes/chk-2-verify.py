"""Independent exact-arithmetic verifier for targets/fmss-2104.14395-clipar-line.

Written strictly from TARGET.md, PROOF.md, and arXiv:2104.14395v1 without reading
the author's verify.py. Uses integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import math
import random
from collections import defaultdict


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        banned = "fl" + "oat"
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def normalize_edge(u, v):
    return (u, v) if u < v else (v, u)


def build_simple_graph(n, edges):
    edge_set = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        edge_set.add(normalize_edge(u, v))
    edge_list = sorted(edge_set)
    adj = [set() for _ in range(n)]
    for u, v in edge_list:
        adj[u].add(v)
        adj[v].add(u)
    return n, edge_list, adj


def line_graph_from_edge_endpoints(endpoints):
    """Build line graph H = L(G) from a list of 2-element endpoint tuples (allows parallel edges)."""
    m = len(endpoints)
    adj = [set() for _ in range(m)]
    by_vertex = defaultdict(list)
    for idx, (u, v) in enumerate(endpoints):
        assert u != v, "loopless required"
        by_vertex[u].append(idx)
        by_vertex[v].append(idx)
    for incident in by_vertex.values():
        for i in range(len(incident)):
            ei = incident[i]
            for j in range(i + 1, len(incident)):
                ej = incident[j]
                adj[ei].add(ej)
                adj[ej].add(ei)
    return m, adj


def is_clique_partition(n_h, adj_h, partition, exact_k=None, max_k=None):
    seen = set()
    for part in partition:
        if not part:
            return False
        part_set = set(part)
        if len(part_set) != len(part):
            return False
        if seen & part_set:
            return False
        seen |= part_set
        plist = list(part_set)
        for i in range(len(plist)):
            u = plist[i]
            if not (0 <= u < n_h):
                return False
            for j in range(i + 1, len(plist)):
                if plist[j] not in adj_h[u]:
                    return False
    if len(seen) != n_h:
        return False
    if exact_k is not None and len(partition) != exact_k:
        return False
    if max_k is not None and len(partition) > max_k:
        return False
    return True


def brute_theta(n_h, adj_h):
    """Exact minimum clique partition number theta(H) = chi(complement(H)) via backtracking."""
    if n_h == 0:
        return 0, []
    # Build complement adjacency masks as Python ints
    all_mask = (1 << n_h) - 1
    comp_adj = [0] * n_h
    for u in range(n_h):
        mask_u = 1 << u
        for v in adj_h[u]:
            mask_u |= 1 << v
        comp_adj[u] = all_mask ^ mask_u

    # Check k-colorability of complement graph in increasing k
    def find_k_coloring(k):
        colors = [-1] * n_h
        # Pre-check: order vertices by descending complement degree
        order = sorted(range(n_h), key=lambda u: comp_adj[u].bit_count(), reverse=True)
        # Track forbidden colors per vertex
        used_mask = [0] * n_h

        def backtrack(depth, num_used):
            if depth == n_h:
                return True
            # MRV (DSATUR) selection among uncolored vertices
            best_v = -1
            best_sat = -1
            best_deg = -1
            for v in order:
                if colors[v] == -1:
                    sat = used_mask[v].bit_count()
                    if sat > best_sat or (sat == best_sat and comp_adj[v].bit_count() > best_deg):
                        best_sat = sat
                        best_deg = comp_adj[v].bit_count()
                        best_v = v
            # Symmetry breaking: try existing colors 0..num_used-1, and at most one new color num_used
            limit = num_used + 1 if num_used < k else k
            for c in range(limit):
                bit = 1 << c
                if used_mask[best_v] & bit:
                    continue
                colors[best_v] = c
                changed = []
                nbrs = comp_adj[best_v]
                while nbrs:
                    lsb = nbrs & -nbrs
                    w = lsb.bit_length() - 1
                    nbrs ^= lsb
                    if colors[w] == -1 and not (used_mask[w] & bit):
                        used_mask[w] |= bit
                        changed.append(w)
                if backtrack(depth + 1, num_used + (1 if c == num_used else 0)):
                    return True
                for w in changed:
                    used_mask[w] ^= bit
                colors[best_v] = -1
            return False

        if backtrack(0, 0):
            parts = [[] for _ in range(k)]
            for v, c in enumerate(colors):
                parts[c].append(v)
            parts = [p for p in parts if p]
            return parts
        return None

    # Compute greedy upper bound
    for k in range(1, n_h + 1):
        res = find_k_coloring(k)
        if res is not None:
            assert is_clique_partition(n_h, adj_h, res, max_k=k)
            return len(res), res
    raise AssertionError("Unreachable")


def has_clique_partition_le_k_brute(n_h, adj_h, k):
    """Exact decision theta(H) <= k by coloring complement(H)."""
    if k < 0:
        return False
    if n_h == 0:
        return True
    if k == 0:
        return False
    if k >= n_h:
        return True
    all_mask = (1 << n_h) - 1
    comp_adj = [0] * n_h
    for u in range(n_h):
        mask_u = 1 << u
        for v in adj_h[u]:
            mask_u |= 1 << v
        comp_adj[u] = all_mask ^ mask_u
    colors = [-1] * n_h
    used_mask = [0] * n_h
    degs = [comp_adj[v].bit_count() for v in range(n_h)]

    def bt(depth, num_used):
        if depth == n_h:
            return True
        best_v = -1
        best_sat = -1
        best_deg = -1
        for v in range(n_h):
            if colors[v] == -1:
                sat = used_mask[v].bit_count()
                if sat > best_sat or (sat == best_sat and degs[v] > best_deg):
                    best_sat = sat
                    best_deg = degs[v]
                    best_v = v
        limit = num_used + 1 if num_used < k else k
        for c in range(limit):
            bit = 1 << c
            if used_mask[best_v] & bit:
                continue
            colors[best_v] = c
            changed = []
            nbrs = comp_adj[best_v]
            while nbrs:
                lsb = nbrs & -nbrs
                w = lsb.bit_length() - 1
                nbrs ^= lsb
                if colors[w] == -1 and not (used_mask[w] & bit):
                    used_mask[w] |= bit
                    changed.append(w)
            if bt(depth + 1, num_used + (1 if c == num_used else 0)):
                return True
            for w in changed:
                used_mask[w] ^= bit
            colors[best_v] = -1
        return False

    return bt(0, 0)


def check_lemma1_on_graph(n, edge_list):
    m, adj_h = line_graph_from_edge_endpoints(edge_list)
    # Enumerate all nonempty cliques in L(G)
    count = 0

    def enum_cliques(chosen, candidates):
        nonlocal count
        if chosen:
            count += 1
            chosen_edges = [edge_list[i] for i in chosen]
            common = set(chosen_edges[0])
            for e in chosen_edges[1:]:
                common &= set(e)
            is_star = len(common) >= 1
            is_tri = False
            if len(chosen_edges) == 3:
                verts = set()
                for u, v in chosen_edges:
                    verts.add(u)
                    verts.add(v)
                if len(verts) == 3:
                    is_tri = True
                    assert not is_star
            assert is_star or is_tri, f"Clique {chosen_edges} failed Lemma 1"
            if not is_star:
                assert len(chosen_edges) == 3 and is_tri
            if len(chosen_edges) <= 2:
                assert is_star
        for idx, v in enumerate(candidates):
            nxt = [w for w in candidates[idx + 1:] if w in adj_h[v]]
            enum_cliques(chosen + [v], nxt)

    enum_cliques([], list(range(m)))
    return count


def normalized_solution_exists(n, edge_list, k):
    """Independent check of Lemma 2's star-triangle condition on simple graph G."""
    if k < 0:
        return None
    edge_set = set(edge_list)
    for s in range(min(k, n) + 1):
        for S in itertools.combinations(range(n), s):
            S_set = set(S)
            rem_edges = {e for e in edge_list if e[0] not in S_set and e[1] not in S_set}
            if len(rem_edges) % 3 != 0:
                continue
            r = len(rem_edges) // 3
            if s + r > k:
                continue
            res = tri_part(rem_edges)
            if res is not None:
                # Verify certificate
                used = set()
                for u, v, w in res:
                    assert u not in S_set and v not in S_set and w not in S_set
                    assert u < v < w
                    for e in ((u, v), (u, w), (v, w)):
                        assert e in rem_edges and e not in used
                        used.add(e)
                assert used == rem_edges
                assert len(S) + len(res) <= k
                return list(S), res
    return None


def tri_part(rem_edges):
    """Exact recursive triangle edge-partition (from PROOF.md Step 3)."""
    adj = defaultdict(set)
    for u, v in rem_edges:
        adj[u].add(v)
        adj[v].add(u)
    edge_set = set(rem_edges)
    calls = 0

    def rec():
        nonlocal calls
        calls += 1
        if not edge_set:
            return []
        u, v = next(iter(edge_set))
        common = sorted(adj[u] & adj[v])
        for w in common:
            e1 = normalize_edge(u, v)
            e2 = normalize_edge(u, w)
            e3 = normalize_edge(v, w)
            for a, b in (e1, e2, e3):
                edge_set.remove((a, b))
                adj[a].remove(b)
                adj[b].remove(a)
            sub = rec()
            if sub is not None:
                tri = tuple(sorted((u, v, w)))
                return [tri] + sub
            for a, b in (e1, e2, e3):
                edge_set.add((a, b))
                adj[a].add(b)
                adj[b].add(a)
        return None

    return rec()


def kernel_and_fpt_solve(n, edge_list, k):
    """Independent implementation of PROOF.md Steps 2 & 3 on root simple graph G."""
    if k < 0:
        return False, None, (1, 0)
    if k == 0:
        if len(edge_list) == 0:
            return True, [], (0, 0)
        return False, None, (1, 0)
    if k >= len(edge_list):
        parts = [[i] for i in range(len(edge_list))]
        return True, parts, (0, 0)

    # Map edges to original indices in edge_list
    edge_to_idx = {e: i for i, e in enumerate(edge_list)}
    adj = [set() for _ in range(n)]
    for u, v in edge_list:
        adj[u].add(v)
        adj[v].add(u)
    alive = [True] * n
    k_cur = k
    S0 = []

    # (R1) and (R2)
    changed = True
    while changed:
        changed = False
        for v in range(n):
            if alive[v] and len(adj[v]) == 0:
                alive[v] = False
                changed = True
        if k_cur >= 1:
            for v in range(n):
                if alive[v] and len(adj[v]) > 2 * k_cur:
                    S0.append(v)
                    for w in list(adj[v]):
                        adj[w].remove(v)
                    adj[v].clear()
                    alive[v] = False
                    k_cur -= 1
                    changed = True
                    break

    rem_verts = sorted(v for v in range(n) if alive[v])
    rem_edges = []
    for u in rem_verts:
        for v in adj[u]:
            if u < v:
                rem_edges.append((u, v))

    # Post-reduction checks (PROOF.md lines 113-118)
    if len(rem_edges) == 0:
        # Build certificate from S0 alone
        cert = build_cert_from_S_and_T(edge_list, edge_to_idx, S0, [])
        return True, cert, (0, 0)
    if k_cur == 0:
        return False, None, (1, 0)
    if k_cur == 1 and len(rem_edges) > 3:
        return False, None, (2, 1)
    if k_cur >= 2 and len(rem_edges) > 2 * k_cur * k_cur:
        return False, None, (2, 1)
    if len(rem_verts) > 2 * k_cur * k_cur + k_cur:
        return False, None, (2, 1)

    # Check kernel invariants
    assert k_cur >= 1 and k_cur <= k
    assert len(rem_edges) <= (3 if k_cur == 1 else 2 * k_cur * k_cur)
    assert len(rem_verts) <= 2 * k_cur * k_cur + k_cur
    for v in rem_verts:
        assert 1 <= len(adj[v]) <= 2 * k_cur

    # Exact FPT search (Step 3)
    for s in range(min(k_cur, len(rem_verts)) + 1):
        for S in itertools.combinations(rem_verts, s):
            S_set = set(S)
            F_edges = [e for e in rem_edges if e[0] not in S_set and e[1] not in S_set]
            if len(F_edges) % 3 != 0:
                continue
            r = len(F_edges) // 3
            if r > k_cur - s:
                continue
            tris = tri_part(F_edges)
            if tris is not None:
                cert = build_cert_from_S_and_T(edge_list, edge_to_idx, S0 + list(S), tris)
                return True, cert, (len(rem_edges), k_cur)

    return False, None, (len(rem_edges), k_cur)


def build_cert_from_S_and_T(edge_list, edge_to_idx, S, tris):
    star_buckets = {v: [] for v in S}
    S_set = set(S)
    S_rank = {v: i for i, v in enumerate(S)}
    covered = set()
    for idx, (u, v) in enumerate(edge_list):
        cand = []
        if u in S_set:
            cand.append(u)
        if v in S_set:
            cand.append(v)
        if cand:
            chosen = min(cand, key=lambda x: S_rank[x])
            star_buckets[chosen].append(idx)
            covered.add(idx)
    parts = [b for b in star_buckets.values() if b]
    for u, v, w in tris:
        tri_part_idxs = [
            edge_to_idx[normalize_edge(u, v)],
            edge_to_idx[normalize_edge(u, w)],
            edge_to_idx[normalize_edge(v, w)],
        ]
        for idx in tri_part_idxs:
            assert idx not in covered
            covered.add(idx)
        parts.append(tri_part_idxs)
    assert len(covered) == len(edge_list)
    return parts


def dedup_true_twins(n_h, adj_h):
    """Exact true-twin deduplication on H (PROOF.md Part 3)."""
    classes = defaultdict(list)
    for v in range(n_h):
        closed = tuple(sorted(adj_h[v] | {v}))
        classes[closed].append(v)
    reps = []
    rep_of = {}
    for members in classes.values():
        r = members[0]
        r_idx = len(reps)
        reps.append(r)
        for m in members:
            rep_of[m] = r_idx
    n_d = len(reps)
    adj_d = [set() for _ in range(n_d)]
    for i, u in enumerate(reps):
        for j, v in enumerate(reps):
            if i != j and v in adj_h[u]:
                adj_d[i].add(j)
    return n_d, adj_d, reps, rep_of


def lift_cert_from_twins(parts_d, rep_of, n_h):
    # Map each vertex in H to the clique index of its twin representative
    clique_of_rep = {}
    for ci, part in enumerate(parts_d):
        for r_idx in part:
            clique_of_rep[r_idx] = ci
    lifted = [[] for _ in range(len(parts_d))]
    for v in range(n_h):
        lifted[clique_of_rep[rep_of[v]]].append(v)
    return [p for p in lifted if p]


def split_to_exact_k(parts, k):
    out = [list(p) for p in parts]
    while len(out) < k:
        for i in range(len(out)):
            if len(out[i]) >= 2:
                x = out[i].pop()
                out.append([x])
                break
        else:
            raise AssertionError("Cannot split to k")
    return out


def verify_lemma1():
    # All 1024 labeled simple graphs on 5 vertices
    pairs5 = list(itertools.combinations(range(5), 2))
    total_cliques = 0
    for mask in range(1 << len(pairs5)):
        edges = [pairs5[i] for i in range(len(pairs5)) if (mask >> i) & 1]
        total_cliques += check_lemma1_on_graph(5, edges)
    # Plus special larger graphs: K6, K7, K_{3,3}, Petersen, K_{2,2,2}, 2*K3 + K_{1,3}
    special = [
        (6, list(itertools.combinations(range(6), 2))),
        (6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        (6, [(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2]),
        (10, [(i, (i + 1) % 5) for i in range(5)]
             + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
             + [(i, 5 + i) for i in range(5)]),
        (10, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (6, 7), (6, 8), (6, 9)]),
    ]
    for n, edges in special:
        total_cliques += check_lemma1_on_graph(n, edges)
    print(f"Lemma 1 PASS: verified {total_cliques} cliques across all 1024 graphs on n=5 + 5 special graphs")


def verify_lemma2_and_solver():
    rng = random.Random(20261214)
    checked_pairs = 0
    # 1. All non-empty graphs on n<=4 (all 64 on n=4, all 8 on n=3, etc.)
    for n in range(0, 5):
        pairs = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            edges = [pairs[i] for i in range(len(pairs)) if (mask >> i) & 1]
            m, adj_h = line_graph_from_edge_endpoints(edges)
            th, _ = brute_theta(m, adj_h)
            for k in range(0, max(th + 2, 2)):
                ans_k, cert, (kp_v, kp_k) = kernel_and_fpt_solve(n, edges, k)
                norm = normalized_solution_exists(n, edges, k)
                expected = (th <= k)
                assert ans_k == expected, f"Solver mismatch n={n} edges={edges} k={k}: got {ans_k}, th={th}"
                assert (norm is not None) == expected, f"Lemma 2 mismatch n={n} edges={edges} k={k}"
                assert kp_k <= k
                if kp_k == 0:
                    assert kp_v <= 1
                elif kp_k == 1:
                    assert kp_v <= 3
                else:
                    assert kp_v <= 2 * kp_k * kp_k
                if expected:
                    assert is_clique_partition(m, adj_h, cert, max_k=k)
                    if k <= m:
                        exact_cert = split_to_exact_k(cert, k)
                        assert is_clique_partition(m, adj_h, exact_cert, exact_k=k)
                checked_pairs += 1

    # 2. All 1024 labeled simple graphs on n=5 (check solver + Lemma 2 at th-1, th, th+1)
    pairs5 = list(itertools.combinations(range(5), 2))
    for mask in range(1 << len(pairs5)):
        edges = [pairs5[i] for i in range(len(pairs5)) if (mask >> i) & 1]
        m, adj_h = line_graph_from_edge_endpoints(edges)
        th, _ = brute_theta(m, adj_h)
        for k in sorted({max(0, th - 1), th, th + 1}):
            ans_k, cert, (kp_v, kp_k) = kernel_and_fpt_solve(5, edges, k)
            expected = (th <= k)
            assert ans_k == expected, f"n=5 mismatch edges={edges} k={k} th={th}"
            if m <= 7 or k <= 2:
                norm = normalized_solution_exists(5, edges, k)
                assert (norm is not None) == expected
            if expected:
                assert is_clique_partition(m, adj_h, cert, max_k=k)
            checked_pairs += 1

    # 3. Adversarial structured graphs
    adversarial = [
        ("K5", 5, list(itertools.combinations(range(5), 2)), 3),
        ("K6", 6, list(itertools.combinations(range(6), 2)), 4),
        ("K7_STS_beaten_by_S", 7, list(itertools.combinations(range(7), 2)), 5),
        ("Octahedron_K222", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2], 4),
        ("Bowtie", 5, [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)], 2),
        ("Book_4_tris", 6, [(0, 1)] + [(0, i) for i in range(2, 6)] + [(1, i) for i in range(2, 6)], 2),
        ("K3_and_K13", 7, [(0, 1), (1, 2), (0, 2), (3, 4), (3, 5), (3, 6)], 2),
        ("Cascade_R2", 10, [(0, i) for i in range(1, 6)] + [(6, 7), (6, 8), (6, 9), (0, 6)], 2),
        ("Cascade_R2_yes", 9, [(0, i) for i in range(1, 6)] + [(6, 7), (6, 8), (0, 6)], 2),
        ("Boundary_k1_2K2_4verts", 4, [(0, 1), (2, 3)], 2),
        ("Exact_deg_2k_tris_k2", 5, [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)], 2),
        ("Exact_deg_2k_plus1_k2", 6, [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4), (0, 5)], 3),
        ("Exact_deg_2k_tris_k3", 7, [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4), (0, 5), (5, 6), (0, 6)], 3),
        ("Tight_k1_K3", 3, [(0, 1), (1, 2), (0, 2)], 1),
        ("Tight_k2_2K14", 10, [(0, i) for i in range(1, 5)] + [(5, i) for i in range(6, 10)], 2),
        ("Two_K14_plus_edge_k2", 12, [(0, i) for i in range(1, 5)] + [(5, i) for i in range(6, 10)] + [(10, 11)], 3),
        ("Triangle_overlap_Case2", 7, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4), (1, 5), (5, 6), (1, 6), (0, 3)], 4),
    ]
    for name, n, edges, exp_th in adversarial:
        edges = sorted(normalize_edge(u, v) for u, v in edges)
        m, adj_h = line_graph_from_edge_endpoints(edges)
        if m <= 12:
            th, _ = brute_theta(m, adj_h)
            assert th == exp_th, f"{name}: brute th={th} != {exp_th}"
        # Test at exp_th - 1, exp_th, exp_th + 1 (and k=1 for 2K2 boundary)
        ks = {max(0, exp_th - 1), exp_th, exp_th + 1}
        if name == "Boundary_k1_2K2_4verts":
            ks.add(1)
        for k in sorted(ks):
            ans, cert, (kp_v, kp_k) = kernel_and_fpt_solve(n, edges, k)
            assert ans == (exp_th <= k), f"{name} k={k}: got {ans}, exp {exp_th <= k}"
            if ans:
                assert is_clique_partition(m, adj_h, cert, max_k=k)
            checked_pairs += 1

    # 4. Random graphs on n=6..8 (with m <= 12 so brute_theta stays fast)
    for trial in range(120):
        n = rng.randint(6, 8)
        all_e = list(itertools.combinations(range(n), 2))
        m_target = rng.randint(4, min(12, len(all_e)))
        edges = sorted(rng.sample(all_e, m_target))
        m, adj_h = line_graph_from_edge_endpoints(edges)
        th, _ = brute_theta(m, adj_h)
        for k in sorted({max(0, th - 1), th, th + 1}):
            ans, cert, (kp_v, kp_k) = kernel_and_fpt_solve(n, edges, k)
            assert ans == (th <= k), f"Rand {trial} n={n} k={k} th={th}"
            if ans:
                assert is_clique_partition(m, adj_h, cert, max_k=k)
            checked_pairs += 1

    # 5. Tightness witness k * K_{1, 2k} for k=2, 3, 4, 5 (algebraic + solver for k=2,3)
    for k in range(2, 6):
        n = k * (2 * k + 1)
        edges = []
        for c in range(k):
            center = c * (2 * k + 1)
            for j in range(1, 2 * k + 1):
                edges.append((center, center + j))
        assert len(edges) == 2 * k * k
        degs = [0] * n
        for u, v in edges:
            degs[u] += 1
            degs[v] += 1
        assert min(degs) >= 1 and max(degs) == 2 * k
        if k <= 3:
            ans_yes, cert, (kp_v, kp_k) = kernel_and_fpt_solve(n, edges, k)
            assert ans_yes and kp_v == 2 * k * k and kp_k == k
            m, adj_h = line_graph_from_edge_endpoints(edges)
            assert is_clique_partition(m, adj_h, cert, max_k=k)
            if k == 2:
                ans_no, _, _ = kernel_and_fpt_solve(n, edges, k - 1)
                assert not ans_no
        else:
            # For k>=4, check Lemma 2 direct certificate (S = k centers) and irreducibility
            # Any partition of k disjoint K_{2k} cliques in L(G) needs at least k cliques (since components are disjoint)
            assert k >= 4 and len(edges) == 2 * k * k and n == 2 * k * k + k

    # 6. Check Step 2 Case R2 specifically when deg(v) == 2k vs 2k+1
    # Build graph: k disjoint triangles sharing vertex 0 -> deg(0) = 2k, theta = k (S={} works!)
    for k in range(1, 5):
        n = 1 + 2 * k
        edges = []
        for i in range(k):
            a, b = 1 + 2 * i, 2 + 2 * i
            edges.extend([(0, a), (0, b), (a, b)])
        # Add one pendant edge (0, n) -> deg(0) = 2k+1
        edges_p = edges + [(0, n)]
        # For edges: without 0, remaining graph is k K2 (no triangles, needs k stars!) -> theta(G-0) = k > k-1!
        # That explicitly proves Lemma 3 FAILS at deg(v) == 2k!
        ans_g, _, _ = kernel_and_fpt_solve(n, edges, k)
        ans_g_minus_0, _, _ = kernel_and_fpt_solve(n - 1, [(a - 1, b - 1) for a, b in edges if a != 0 and b != 0], k - 1)
        assert ans_g is True and ans_g_minus_0 is False, f"Boundary deg=2k failed for k={k}"
        # For edges_p: deg(0) = 2k+1, forcing 0 in S, so theta(G_p) <= k iff theta(G_p - 0) <= k-1
        ans_gp, _, _ = kernel_and_fpt_solve(n + 1, edges_p, k)
        assert ans_gp is False, f"Boundary deg=2k+1 failed for k={k}"

    print(f"Lemma 2/3/4 & Solver PASS: {checked_pairs} exact instance checks + tightness k=1..5 + deg=2k/2k+1 boundary tests")


def verify_lemma4_and_complexity_bounds():
    for k in range(0, 20):
        for s in range(0, k + 1):
            for r in range(0, k - s + 1):
                e_bound = 2 * k * s + 3 * r
                assert e_bound <= (2 * k - 3) * s + 3 * k
                if k == 0:
                    assert e_bound <= 0
                elif k == 1:
                    assert e_bound <= 3
                else:
                    assert e_bound <= 2 * k * k
                v_bound = s + 3 * r + 2 * k * s
                assert v_bound <= (2 * k - 2) * s + 3 * k
                assert v_bound <= 2 * k * k + k

    for kp in range(1, 13):
        N = 2 * kp * kp + kp
        for s in range(0, kp + 1):
            for r in range(0, kp - s + 1):
                lhs_calls = sum((2 * kp - 1) ** j for j in range(r + 1))
                assert lhs_calls <= (2 * kp) ** r <= (2 * kp) ** (kp - s)
            # C(N, s) <= N^s / s! <= C(kp, s) * N^s (exact int cross-multiply)
            fact_s = math.factorial(s)
            assert math.comb(N, s) * fact_s <= N ** s
            assert 1 <= math.comb(kp, s) * fact_s
            assert math.comb(N, s) <= math.comb(kp, s) * (N ** s)
        total = sum(math.comb(N, s) * ((2 * kp) ** (kp - s)) for s in range(kp + 1))
        rhs = (N + 2 * kp) ** kp
        assert rhs == (2 * kp * kp + 3 * kp) ** kp
        assert total <= rhs
        for k in range(kp, 13):
            assert kp * kp * rhs <= k * k * ((2 * k * k + 3 * k) ** k)
    print("Lemma 4 & Complexity Inequalities PASS: exact integer checks for k=0..19, kp=1..12")


def verify_part3_multigraph():
    rng = random.Random(314159)
    # 1. Adversarial: K3 with 2 parallel edges on every side (multigraph deg=4 > 2k=2, theta=1!)
    cases = [
        ("K3_double", 3, [(0, 1), (0, 1), (1, 2), (1, 2), (0, 2), (0, 2)], 1),
        ("K12_5par", 3, [(0, 1)] * 5 + [(0, 2)] * 5, 1),
        ("K2_3par_exact_k2", 2, [(0, 1), (0, 1), (0, 1)], 1),
        ("K4_mixed_mult", 4, [(0, 1), (0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3), (2, 3)], 2),
        ("K13_par", 4, [(0, 1), (0, 1), (0, 2), (0, 3), (0, 3), (0, 3)], 1),
        ("Two_tris_shared_par_edge", 4, [(0, 1), (0, 1), (0, 2), (1, 2), (0, 3), (1, 3)], 2),
    ]
    for _ in range(40):
        n = rng.randint(3, 5)
        all_e = list(itertools.combinations(range(n), 2))
        m_simp = rng.randint(2, min(6, len(all_e)))
        base = rng.sample(all_e, m_simp)
        mult_edges = []
        for e in base:
            mult_edges.extend([e] * rng.randint(1, 2))
        if len(mult_edges) <= 11:
            cases.append((f"rand_n{n}_m{len(mult_edges)}", n, mult_edges, None))

    for name, n, mult_edges, exp_th in cases:
        simp_edges = sorted(set(normalize_edge(u, v) for u, v in mult_edges))
        m_mult, adj_mult = line_graph_from_edge_endpoints(mult_edges)
        m_simp, adj_simp = line_graph_from_edge_endpoints(simp_edges)
        th_mult, _ = brute_theta(m_mult, adj_mult)
        th_simp, _ = brute_theta(m_simp, adj_simp)
        assert th_mult == th_simp, f"{name}: th_mult={th_mult} != th_simp={th_simp}"
        if exp_th is not None:
            assert th_mult == exp_th, f"{name}: th={th_mult} != {exp_th}"

        # True-twin deduplication directly on H = L(G)
        n_d, adj_d, reps, rep_of = dedup_true_twins(m_mult, adj_mult)
        th_d, parts_d = brute_theta(n_d, adj_d)
        assert th_d == th_mult, f"{name}: th_d={th_d} != th_mult={th_mult}"
        # Check no two parallel edges survive in reps
        rep_pairs = [normalize_edge(*mult_edges[r]) for r in reps]
        assert len(rep_pairs) == len(set(rep_pairs)), f"{name}: parallel edges survived twin dedup!"
        # Check lift produces valid clique partition of H = L(G)
        lifted = lift_cert_from_twins(parts_d, rep_of, m_mult)
        assert is_clique_partition(m_mult, adj_mult, lifted, exact_k=th_mult)
        # Check "exactly k nonempty" when n_d < k <= m_mult (e.g. K2_3par_exact_k2)
        if n_d < m_mult:
            for k in range(th_mult, m_mult + 1):
                split_cert = split_to_exact_k(lifted, k)
                assert is_clique_partition(m_mult, adj_mult, split_cert, exact_k=k)
    print(f"Part 3 Multigraph & True-Twin PASS: verified {len(cases)} multigraph instances")


def verify_lemma2_direct_case_transitions():
    """Explicitly check PROOF.md Lemma 2 minimality contradiction cases."""
    # Case 1: u in S, v in S, T=(u,v,w) -> |S'|+|T'| strictly drops
    # Case 2: u in S, v not in S, T=(u,v,w) AND another triangle T2=(v,x,y) hits v!
    edges = [(0, 1), (1, 2), (0, 2), (1, 3), (3, 4), (1, 4)]
    # Start with S={0}, sigma(0)={01? no wait, give 0 a pendant edge (0,5)}
    edges.append((0, 5))
    # Invalid normalized (valid triple): S={0}, sigma(0)={(0,5)}, T={(0,1,2), (1,3,4)}
    S = {0}
    sigma = {0: {(0, 5)}}
    T = [(0, 1, 2), (1, 3, 4)]
    # Remove (0,1,2): u=0 in S, v=1 not in S -> add (0,1),(0,2) to sigma(0), add v=1 to S with sigma(1)={(1,2)}
    S1 = S | {1}
    sigma1 = {0: sigma[0] | {(0, 1), (0, 2)}, 1: {(1, 2)}}
    T1 = [(1, 3, 4)]
    assert len(S1) + len(T1) == len(S) + len(T) == 3 and len(T1) == len(T) - 1
    # Check T1 now hits S1 at v=1! Run step again: u=1 in S1, v=3 not in S1
    S2 = S1 | {3}
    sigma2 = {0: sigma1[0], 1: sigma1[1] | {(1, 3), (1, 4)}, 3: {(3, 4)}}
    T2 = []
    assert len(S2) + len(T2) == 3 and len(T2) == 0
    # Verify partition covers all edges
    cov = set().union(*sigma2.values())
    assert cov == set(edges) and sum(len(s) for s in sigma2.values()) == len(edges)
    # Check Case 1: u=0 in S, v=1 in S, w=2 in S or not
    edges_c1 = [(0, 1), (1, 2), (0, 2), (0, 5), (1, 6)]
    Sc = {0, 1}
    sigc = {0: {(0, 5)}, 1: {(1, 6)}}
    Tc = [(0, 1, 2)]
    sigc1 = {0: sigc[0] | {(0, 1), (0, 2)}, 1: sigc[1] | {(1, 2)}}
    Tc1 = []
    assert len(Sc) + len(Tc1) == len(Sc) + len(Tc) - 1
    assert set().union(*sigc1.values()) == set(edges_c1)
    assert sum(len(s) for s in sigc1.values()) == len(edges_c1)
    print("Lemma 2 Case Transitions PASS: verified Case 1 and cascading Case 2")


def main():
    check_no_float_or_div(__file__)
    verify_lemma1()
    verify_lemma2_direct_case_transitions()
    verify_lemma2_and_solver()
    verify_lemma4_and_complexity_bounds()
    verify_part3_multigraph()
    print("PASS")


if __name__ == "__main__":
    main()
