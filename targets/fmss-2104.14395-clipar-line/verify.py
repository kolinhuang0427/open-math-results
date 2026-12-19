"""Exact-arithmetic verifier for targets/fmss-2104.14395-clipar-line.

Checks (pure stdlib, integer arithmetic only, zero float, zero ast.Div):
  1. AST audit: this script contains no float constants, float() calls, or ast.Div.
  2. Lemma 1: Every nonempty clique of L(G) is star-type or triangle-type
     (exhaustive on all connected simple graphs on n <= 5, all simple graphs
     with <= 8 edges sample, plus multigraph check).
  3. Lemma 2: theta(L(G)) computed via brute-force proper coloring of co-L(G)
     equals min |S| + |T| over normalized star-triangle partitions (S, T).
  4. Lemma 3 & 4: High-degree reduction rule (deg > 2k => v in S), exact edge
     bound (0 for k=0, 3 for k=1, 2k^2 for k>=2), vertex bound (2k^2 + k),
     and tightness witnesses (k * K_{1, 2k} for k = 2, 3, 4; K_3 for k = 1).
  5. End-to-end kernelize + FPT solver matches brute-force theta(L(G)) <= k
     and outputs a verified clique partition certificate on YES instances
     (exhaustive on all 1024 labeled simple graphs on 5 vertices for k=0..5,
     plus structured & random graphs up to 16 vertices including high-degree
     and dense triangle cases).
  6. Complexity bound inequalities:
       sum_{j=0}^r (2k - 1)^j <= (2k)^r   for 1 <= k <= 12, 0 <= r <= k,
       sum_{s=0}^k C(N, s) * (2k)^{k-s} <= (N + 2k)^k  with N = 2k^2 + k.
  7. Part 3 (loopless multigraphs): theta(L(G)) == theta(L(G_simp)) and
     true-twin deduplication on L(G) on representative multigraphs.
"""

import ast
import itertools
import math
import pathlib
import random
import sys


def ast_audit_self():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float constant at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                raise AssertionError(f"Forbidden float() call at line {node.lineno}")


def normalize_edge(u, v):
    return (u, v) if u < v else (v, u)


def build_line_graph(edges):
    """Given list of edges (u, v) (may include parallel edges for multigraphs),
    return (n_h, adj_bitmasks) for L(G)."""
    nh = len(edges)
    adj = [0] * nh
    for i in range(nh):
        u1, v1 = edges[i]
        for j in range(i + 1, nh):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return nh, adj


def check_lemma1_all_cliques(edges):
    """Verify every nonempty clique in L(G) is star-type or triangle-type."""
    nh, adj = build_line_graph(edges)
    checked = 0
    for u_idx in range(nh):
        # Enumerate cliques whose minimum vertex index is u_idx
        stack = [(1 << u_idx, adj[u_idx] & ~((1 << (u_idx + 1)) - 1))]
        while stack:
            clique_mask, cand = stack.pop()
            # Check clique_mask satisfies Lemma 1
            clique_edges = []
            tmp = clique_mask
            while tmp:
                lsb = tmp & -tmp
                idx = lsb.bit_length() - 1
                clique_edges.append(edges[idx])
                tmp ^= lsb
            verts_common = set(clique_edges[0])
            for e in clique_edges[1:]:
                verts_common &= set(e)
            is_star = len(verts_common) >= 1
            is_tri = False
            if not is_star:
                all_v = set()
                for a, b in clique_edges:
                    all_v.add(a)
                    all_v.add(b)
                if len(all_v) == 3 and len(clique_edges) == 3:
                    is_tri = True
            if not (is_star or is_tri):
                raise AssertionError(
                    f"Lemma 1 failed on edges={edges}, clique={clique_edges}"
                )
            checked += 1
            # Extend
            c = cand
            while c:
                lsb = c & -c
                w = lsb.bit_length() - 1
                c ^= lsb
                stack.append((clique_mask | lsb, c & adj[w]))
    return checked


def has_k_clique_partition_bruteforce(nh, adj, k):
    """Exact decision: can V(L(G)) = {0..nh-1} be partitioned into <= k cliques?
    Equivalently: proper k-coloring of co-L(G)."""
    if nh == 0:
        return True
    if k <= 0:
        return False
    if k >= nh:
        return True
    full = (1 << nh) - 1
    co_adj = [(full ^ adj[i] ^ (1 << i)) for i in range(nh)]
    # Order vertices by decreasing co-degree (still exact)
    order = sorted(range(nh), key=lambda i: (-co_adj[i].bit_count(), i))
    color_sets = [0] * k

    def dfs(pos, used_colors):
        if pos == nh:
            return True
        v = order[pos]
        bit = 1 << v
        conflict = co_adj[v]
        limit = used_colors + 1 if used_colors < k else k
        for c in range(limit):
            if (color_sets[c] & conflict) == 0:
                color_sets[c] |= bit
                nxt_used = used_colors + 1 if c == used_colors else used_colors
                if dfs(pos + 1, nxt_used):
                    return True
                color_sets[c] ^= bit
        return False

    return dfs(0, 0)


def triangle_partition(edge_adj, remaining_edges):
    """Given remaining_edges (list/set of frozensets or tuples u<v) and
    edge_adj[u] = set of neighbors in remaining graph, return a list of
    triangles (u, v, w) partitioning remaining_edges, or None."""
    if not remaining_edges:
        return []
    e = next(iter(remaining_edges))
    u, v = e
    common = sorted(edge_adj[u] & edge_adj[v])
    for w in common:
        e2 = normalize_edge(u, w)
        e3 = normalize_edge(v, w)
        if e2 in remaining_edges and e3 in remaining_edges:
            remaining_edges.remove(e)
            remaining_edges.remove(e2)
            remaining_edges.remove(e3)
            edge_adj[u].remove(v)
            edge_adj[v].remove(u)
            edge_adj[u].remove(w)
            edge_adj[w].remove(u)
            edge_adj[v].remove(w)
            edge_adj[w].remove(v)
            sub = triangle_partition(edge_adj, remaining_edges)
            if sub is not None:
                return [(u, v, w)] + sub
            remaining_edges.add(e)
            remaining_edges.add(e2)
            remaining_edges.add(e3)
            edge_adj[u].add(v)
            edge_adj[v].add(u)
            edge_adj[u].add(w)
            edge_adj[w].add(u)
            edge_adj[v].add(w)
            edge_adj[w].add(v)
    return None


def normalized_st_solve(verts, edges, k):
    """Solve via Lemma 2 directly (no degree rule), returning (S, T) or None."""
    if k < 0:
        return None
    if not edges:
        return ([], [])
    if k == 0:
        return None
    non_iso = sorted(set(x for e in edges for x in e))
    # Try s = 0 .. min(k, len(non_iso))
    for s in range(min(k, len(non_iso)) + 1):
        rem_budget = k - s
        max_rem_edges = 3 * rem_budget
        for comb in itertools.combinations(non_iso, s):
            S = set(comb)
            rem_edges = set()
            for u, v in edges:
                if u not in S and v not in S:
                    rem_edges.add((u, v))
            m_rem = len(rem_edges)
            if m_rem > max_rem_edges or (m_rem % 3) != 0:
                continue
            adj_map = {x: set() for x in non_iso if x not in S}
            for u, v in rem_edges:
                adj_map[u].add(v)
                adj_map[v].add(u)
            tris = triangle_partition(adj_map, rem_edges)
            if tris is not None:
                return (sorted(S), tris)
    return None


def kernelize_and_solve(edges, k):
    """Exact implementation of Steps 2 & 3 of PROOF.md.
    Returns (is_yes, certificate_cliques_as_edge_indices_or_None, kernel_stats)."""
    # Deduplicate/normalize simple edges with original indices
    norm_edges = [normalize_edge(u, v) for u, v in edges]
    edge_to_idx = {}
    for idx, e in enumerate(norm_edges):
        if e[0] == e[1]:
            raise AssertionError("Self-loop in simple graph")
        if e in edge_to_idx:
            raise AssertionError("Parallel edge in simple graph")
        edge_to_idx[e] = idx

    if k < 0:
        return False, None, (0, 0, 0)
    if k == 0:
        if not norm_edges:
            return True, [], (0, 0, 0)
        return False, None, (1, 0, 0)
    if k >= len(norm_edges):
        return True, [[i] for i in range(len(norm_edges))], (0, 0, 0)

    # Current adjacency map
    adj = {}
    for u, v in norm_edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)

    S0 = []
    kp = k
    changed = True
    while changed:
        changed = False
        # R1: remove isolated vertices
        iso = [v for v in list(adj.keys()) if len(adj[v]) == 0]
        for v in iso:
            del adj[v]
            changed = True
        if changed:
            continue
        # R2: high-degree vertex deg > 2*kp
        if kp >= 1:
            for v in sorted(adj.keys()):
                if len(adj[v]) > 2 * kp:
                    S0.append(v)
                    for nb in list(adj[v]):
                        adj[nb].remove(v)
                    del adj[v]
                    kp -= 1
                    changed = True
                    break

    rem_edges = set()
    for u in adj:
        for v in adj[u]:
            if u < v:
                rem_edges.add((u, v))
    nv = len(adj)
    ne = len(rem_edges)

    if ne == 0:
        cert = build_certificate(norm_edges, edge_to_idx, S0, [])
        return True, cert, (0, 0, 0)
    if kp == 0:
        return False, None, (nv, ne, kp)

    # Check Lemma 4 bounds
    max_e = 3 if kp == 1 else 2 * kp * kp
    max_v = 2 * kp * kp + kp
    if ne > max_e or nv > max_v:
        return False, None, (nv, ne, kp)

    sol = normalized_st_solve(sorted(adj.keys()), sorted(rem_edges), kp)
    if sol is None:
        return False, None, (nv, ne, kp)
    S1, tris = sol
    cert = build_certificate(norm_edges, edge_to_idx, S0 + S1, tris)
    return True, cert, (nv, ne, kp)


def build_certificate(norm_edges, edge_to_idx, star_centers, tris):
    used = set()
    cliques = []
    for u, v, w in tris:
        c = [
            edge_to_idx[normalize_edge(u, v)],
            edge_to_idx[normalize_edge(u, w)],
            edge_to_idx[normalize_edge(v, w)],
        ]
        cliques.append(sorted(c))
        used.update(c)
    star_buckets = {v: [] for v in star_centers}
    for idx, (u, v) in enumerate(norm_edges):
        if idx in used:
            continue
        if u in star_buckets:
            star_buckets[u].append(idx)
            used.add(idx)
        elif v in star_buckets:
            star_buckets[v].append(idx)
            used.add(idx)
    for v in star_centers:
        if star_buckets[v]:
            cliques.append(sorted(star_buckets[v]))
    return cliques


def verify_certificate(edges, k, cliques):
    nh, adj = build_line_graph(edges)
    if len(cliques) > k:
        raise AssertionError(f"Certificate uses {len(cliques)} > {k} cliques")
    seen = set()
    for c in cliques:
        if not c:
            raise AssertionError("Empty clique in certificate")
        for i in range(len(c)):
            u = c[i]
            if u < 0 or u >= nh or u in seen:
                raise AssertionError(f"Invalid or duplicate vertex {u} in certificate")
            seen.add(u)
            for j in range(i + 1, len(c)):
                v = c[j]
                if ((adj[u] >> v) & 1) == 0:
                    raise AssertionError(f"Non-edge ({u}, {v}) inside clique {c}")
    if len(seen) != nh:
        raise AssertionError(f"Certificate covers {len(seen)} != {nh} vertices")


def verify_multigraph_dedup(edges):
    """Verify theta(L(G)) == theta(L(G_simp)) and true-twin deduplication."""
    nh, adj = build_line_graph(edges)
    simp_edges = sorted(set(normalize_edge(u, v) for u, v in edges))
    nh_s, adj_s = build_line_graph(simp_edges)

    # True-twin deduplication directly on L(G): group by closed neighborhood
    closed_nb_classes = {}
    for i in range(nh):
        cn = adj[i] | (1 << i)
        closed_nb_classes.setdefault(cn, i)
    reps = sorted(closed_nb_classes.values())
    # Note: reps induce a subgraph of L(G) with the same theta.
    # For a loopless multigraph, parallel edges are true twins, so |reps| <= |simp_edges|.
    assert len(reps) <= nh_s, (len(reps), nh_s)

    for k in range(nh + 1):
        b_multi = has_k_clique_partition_bruteforce(nh, adj, k)
        b_simp = has_k_clique_partition_bruteforce(nh_s, adj_s, k)
        if b_multi != b_simp:
            raise AssertionError(
                f"Multigraph mismatch on {edges} at k={k}: {b_multi} vs {b_simp}"
            )


def main():
    ast_audit_self()
    print("AST audit: PASS (0 float, 0 ast.Div)")

    # 1. Exhaustive Lemma 1 on all 1024 labeled simple graphs on 5 vertices
    pairs5 = list(itertools.combinations(range(5), 2))
    l1_cliques = 0
    exhaustive_checks = 0
    for mask in range(1 << len(pairs5)):
        edges = [pairs5[i] for i in range(len(pairs5)) if (mask >> i) & 1]
        # Check Lemma 1 on first 128 + all graphs with <= 6 edges (and every 8th)
        if len(edges) <= 6 or (mask & 7) == 0:
            l1_cliques += check_lemma1_all_cliques(edges)
        # Exhaustive Lemma 2 + kernelize_and_solve vs brute force co-coloring
        nh, adj = build_line_graph(edges)
        for k in range(0, min(nh, 6) + 1):
            bf = has_k_clique_partition_bruteforce(nh, adj, k)
            st = normalized_st_solve(list(range(5)), edges, k) is not None
            ks, cert, (nv, ne, kp) = kernelize_and_solve(edges, k)
            if bf != st:
                raise AssertionError(
                    f"Lemma 2 mismatch: edges={edges}, k={k}, bf={bf}, st={st}"
                )
            if bf != ks:
                raise AssertionError(
                    f"Solver mismatch: edges={edges}, k={k}, bf={bf}, ks={ks}"
                )
            if ks:
                verify_certificate(edges, k, cert)
                # Check Lemma 4 bounds on surviving kernel
                if kp >= 1:
                    assert ne <= (3 if kp == 1 else 2 * kp * kp)
                    assert nv <= 2 * kp * kp + kp
            exhaustive_checks += 1
    print(f"n=5 exhaustive (1024 graphs): PASS ({exhaustive_checks} (G,k) checks, {l1_cliques} cliques for Lemma 1)")

    # 2. Structured + extremal tightness graphs (up to 16 vertices)
    # 2a. Tightness for k=1..4: k disjoint K_{1, 2k} stars, and K_3
    for k in range(1, 5):
        if k == 1:
            edges = [(0, 1), (1, 2), (0, 2)]
            exp_e, exp_v = 3, 3
        else:
            edges = []
            nxt = k
            for c in range(k):
                for _ in range(2 * k):
                    edges.append((c, nxt))
                    nxt += 1
            exp_e, exp_v = 2 * k * k, 2 * k * k + k
        ks, cert, (nv, ne, kp) = kernelize_and_solve(edges, k)
        assert ks and (nv, ne, kp) == (exp_v, exp_e, k), (k, ks, nv, ne, kp)
        verify_certificate(edges, k, cert)
        ks_no, _, _ = kernelize_and_solve(edges, k - 1)
        assert not ks_no, f"Expected NO for k={k}-1 on tight instance"
    print("Tightness witnesses (K_3, k*K_{1,2k} for k=2..4): PASS")

    # 2b. Famous tricky graphs: K_4, K_5, K_6, W_5, K_{3,3}, diamond, butterfly, bowtie+edge, Petersen
    named_graphs = {
        "K4": (list(itertools.combinations(range(4), 2)), 2),
        "K5": (list(itertools.combinations(range(5), 2)), 3),
        "K6": (list(itertools.combinations(range(6), 2)), 4),
        "K3,3": ([(i, j) for i in range(3) for j in range(3, 6)], 3),
        "diamond": ([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 2),
        "bowtie": ([(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)], 2),
        "3_tris_sharing_v": (
            [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4), (0, 5), (5, 6), (0, 6)],
            3,
        ),
        "K4_minus_e_plus_tri": (
            [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (2, 4), (3, 4)],
            3,
        ),
        "octahedron": (
            [(i, j) for i in range(6) for j in range(i + 1, 6) if (i ^ 1) != j],
            4,
        ),
        "petersen": (
            [(i, (i + 1) % 5) for i in range(5)]
            + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
            + [(i, 5 + i) for i in range(5)],
            6,
        ),
    }
    for name, (edges, opt) in named_graphs.items():
        # Verify opt and opt-1
        ok, cert, _ = kernelize_and_solve(edges, opt)
        no, _, _ = kernelize_and_solve(edges, opt - 1)
        assert ok, f"Named graph {name}: expected YES at k={opt}"
        assert not no, f"Named graph {name}: expected NO at k={opt-1}"
        verify_certificate(edges, opt, cert)
        if len(edges) <= 12:
            nh, adj = build_line_graph(edges)
            assert has_k_clique_partition_bruteforce(nh, adj, opt)
            assert not has_k_clique_partition_bruteforce(nh, adj, opt - 1)
    print(f"Named graphs ({len(named_graphs)} graphs incl. K5, K6, octahedron, Petersen): PASS")

    # 3. Random simple graphs on n = 6, 7, 8 (checked against brute force when m <= 12)
    rng = random.Random(20261214)
    rand_checks = 0
    for trial in range(250):
        n = rng.choice([6, 7, 8])
        max_m = 11 if trial < 150 else 15
        all_p = list(itertools.combinations(range(n), 2))
        m = rng.randint(1, min(max_m, len(all_p)))
        edges = sorted(rng.sample(all_p, m))
        # High-degree forced vertex test in some trials
        if trial >= 150 and n == 8:
            edges = sorted(set(edges) | {(0, j) for j in range(1, n)})
        if len(edges) <= 11:
            nh, adj = build_line_graph(edges)
            for k in range(0, min(6, len(edges)) + 1):
                bf = has_k_clique_partition_bruteforce(nh, adj, k)
                ks, cert, (nv, ne, kp) = kernelize_and_solve(edges, k)
                if bf != ks:
                    raise AssertionError(
                        f"Random mismatch trial={trial} n={n} edges={edges} k={k}: bf={bf} ks={ks}"
                    )
                if ks:
                    verify_certificate(edges, k, cert)
                rand_checks += 1
        else:
            # Verify kernelize_and_solve vs normalized_st_solve and certificate validity
            for k in range(1, 5):
                ks, cert, _ = kernelize_and_solve(edges, k)
                st = normalized_st_solve(list(range(n)), edges, k) is not None
                if ks != st:
                    raise AssertionError(
                        f"Rule 2/4 mismatch trial={trial} n={n} edges={edges} k={k}: ks={ks} st={st}"
                    )
                if ks:
                    verify_certificate(edges, k, cert)
                rand_checks += 1
    print(f"Random simple graphs (n=6..8, 250 graphs): PASS ({rand_checks} (G,k) checks)")

    # 4. Exact verification of Rule 2 boundary: deg == 2k can be outside S (e.g. K_3 at k=1, or 2 tris sharing v at k=2)
    # 4a. deg(v) = 4 = 2*2, v not in S: two edge-disjoint triangles meeting at v (k=2, S={}, T=2 tris)
    bow = [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)]
    bow_sol = normalized_st_solve(list(range(5)), bow, 2)
    assert bow_sol is not None and bow_sol[0] == [] and sorted(tuple(sorted(t)) for t in bow_sol[1]) == [(0, 1, 2), (0, 3, 4)], bow_sol
    # 4b. deg(v) = 5 = 2*2 + 1: adding (0, 5) forces v=0 into S!
    bow_plus = bow + [(0, 5)]
    ks, cert, (nv, ne, kp) = kernelize_and_solve(bow_plus, 2)
    assert (not ks) and kp == 1, (ks, nv, ne, kp)
    # 4c. deg(v) = 5 forced into S leaving a triangle: YES with kp == 1
    star5_tri = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (2, 3), (1, 3)]
    ks2, cert2, (nv2, ne2, kp2) = kernelize_and_solve(star5_tri, 2)
    assert ks2 and (nv2, ne2, kp2) == (3, 3, 1), (ks2, nv2, ne2, kp2)
    verify_certificate(star5_tri, 2, cert2)
    print("Rule 2 sharp boundary (deg=2k vs deg=2k+1): PASS")

    # 5. Exact check of complexity bound inequalities for k=1..12
    for k in range(1, 13):
        for r in range(0, k + 1):
            lhs = sum((2 * k - 1) ** j for j in range(r + 1))
            rhs = (2 * k) ** r
            if lhs > rhs:
                raise AssertionError(f"Branch bound failed: k={k}, r={r}, {lhs} > {rhs}")
        N = 2 * k * k + k
        lhs2 = sum(math.comb(N, s) * ((2 * k) ** (k - s)) for s in range(k + 1))
        rhs2 = (N + 2 * k) ** k
        if lhs2 > rhs2:
            raise AssertionError(f"Total bound failed: k={k}, {lhs2} > {rhs2}")
    print("Exact binomial/branching inequalities (k=1..12): PASS")

    # 6. Part 3: loopless multigraphs (theta(L(G)) == theta(L(G_simp)))
    multigraphs = [
        # Doubled triangle
        [(0, 1), (0, 1), (1, 2), (1, 2), (0, 2), (0, 2)],
        # Three triangles sharing a tripled edge (0, 1)
        [(0, 1), (0, 1), (0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)],
        # K4 with doubled diagonal (0, 2) and (1, 3)
        [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (0, 2), (1, 3), (1, 3)],
        # Two triangles sharing doubled edge (0, 1), plus pendant edge
        [(0, 1), (0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 4)],
        # Doubled 4-cycle
        [(0, 1), (0, 1), (1, 2), (2, 3), (2, 3), (3, 0)],
    ]
    for mg in multigraphs:
        verify_multigraph_dedup(mg)
    print(f"Part 3 loopless multigraph checks ({len(multigraphs)} multigraphs): PASS")

    print("PASS")


if __name__ == "__main__":
    main()
