"""Exact finite exhaustive verifier (zero floats) for arXiv:cs/0410021v1 §5 (UNIV-ERN):

Suites:
  1. Exhaustive ground-truth verification of the P_tt^{GI} algorithm for UNIV-ERN
     across ALL graphs with m >= 1 on n = 4 and n = 5 vertices (comparing the
     exact ground-truth ern_forall(G) over ALL graphs H on (n, m) against the
     O(m * n^2) candidate search H = (G - e0) + e' + bipartite matching).
  2. Exact verification of the logspace many-one reduction GI <=_m^l UNIV-ERN:
     - Checks X0 + K3 isomorphism equivalence (X0 + K3 ~= Y0 + K3 <=> X0 ~= Y0)
       and delta >= 3 across all pairs of 3-vertex graphs.
     - Checks G = G_M(A) U G_{M-1}(B) with exact proof threshold M = 2*(m0+n)+3
       on A = B = K_4 (iso -> ern_forall(G) == M -> True) and with M >= 7 on
       non-isomorphic delta >= 2 pairs (non-iso -> max_shared >= M -> False).
  3. Checks the fixed-c extension (c = 2) on all 4-vertex graphs with m >= 2.
"""

from collections import defaultdict
import itertools
import networkx as nx


def fast_sig(G: nx.Graph) -> tuple:
    """Exact polynomial-time graph invariant (degree + sorted neighbor degrees)."""
    degs = dict(G.degree())
    return tuple(sorted((degs[v], tuple(sorted(degs[w] for w in G[v]))) for v in G))


def max_shared_edge_cards(G: nx.Graph, H: nx.Graph) -> int:
    """Exact |edge-deck_1(G) intersect edge-deck_1(H)| via bipartite matching."""
    G_cards = []
    for e in G.edges():
        Hc = G.copy()
        Hc.remove_edge(*e)
        G_cards.append((fast_sig(Hc), Hc))
    by_sig = defaultdict(list)
    for i, (s, _) in enumerate(G_cards):
        by_sig[s].append(i)

    H_cards = []
    for f in H.edges():
        Hc = H.copy()
        Hc.remove_edge(*f)
        H_cards.append((fast_sig(Hc), Hc))

    Bmat = nx.Graph()
    for i in range(len(G_cards)):
        Bmat.add_node(("g", i), bipartite=0)
    for j in range(len(H_cards)):
        Bmat.add_node(("h", j), bipartite=1)
    for j, (s, hc) in enumerate(H_cards):
        for i in by_sig.get(s, ()):
            if nx.is_isomorphic(G_cards[i][1], hc):
                Bmat.add_edge(("g", i), ("h", j))
    matching = nx.bipartite.maximum_matching(
        Bmat, top_nodes=[("g", i) for i in range(len(G_cards))]
    )
    return len(matching) // 2


def algo_ern_forall(G: nx.Graph) -> int | None:
    """Exact polynomial-time (with GI oracle) computation of ern_forall(G) for m >= 1.
    Returns None for infinity (when G is not edge-reconstructible).
    """
    m = G.number_of_edges()
    assert m >= 1
    G_sig = fast_sig(G)
    G_cards = []
    for e in G.edges():
        Hc = G.copy()
        Hc.remove_edge(*e)
        G_cards.append((fast_sig(Hc), Hc))
    by_sig = defaultdict(list)
    for i, (s, _) in enumerate(G_cards):
        by_sig[s].append(i)

    nodes = list(G.nodes())
    # Deduplicate G - e0 by isomorphism (isomorphic G - e0 yield isomorphic H = (G-e0)+e')
    unique_bases = []
    for _s, base in G_cards:
        if not any(fast_sig(base) == fast_sig(b) and nx.is_isomorphic(base, b) for b in unique_bases):
            unique_bases.append(base)

    best = 0
    for base in unique_bases:
        non_edges = [(u, v) for u, v in itertools.combinations(nodes, 2) if not base.has_edge(u, v)]
        # Also skip symmetric non-edges within identical isolated vertices (keep at most 1 representative per isolated class)
        iso_nodes = [v for v in nodes if base.degree(v) == 0]
        iso_keep = set(iso_nodes[:2])  # at most 2 isolated vertices needed for (iso, iso) or (v, iso)
        seen_H_sigs = []
        for u, v in non_edges:
            if (u in iso_nodes and u not in iso_keep) or (v in iso_nodes and v not in iso_keep):
                continue
            H = base.copy()
            H.add_edge(u, v)
            hs = fast_sig(H)
            if hs == G_sig and nx.is_isomorphic(G, H):
                continue
            # Deduplicate H within same base by exact isomorphism
            if any(s == hs and nx.is_isomorphic(H, prev) for s, prev in seen_H_sigs):
                continue
            seen_H_sigs.append((hs, H))
            # Quick invariant bound: count matching fast_sigs against by_sig
            H_sigs = []
            for f in H.edges():
                Hc = H.copy()
                Hc.remove_edge(*f)
                H_sigs.append((fast_sig(Hc), Hc))
            h_sig_counts = defaultdict(int)
            for s, _ in H_sigs:
                h_sig_counts[s] += 1
            ub = sum(min(len(by_sig[s]), cnt) for s, cnt in h_sig_counts.items())
            if ub <= best:
                continue
            Bmat = nx.Graph()
            for i in range(m):
                Bmat.add_node(("g", i), bipartite=0)
            for j in range(m):
                Bmat.add_node(("h", j), bipartite=1)
            for j, (s, hc) in enumerate(H_sigs):
                for i in by_sig.get(s, ()):
                    if nx.is_isomorphic(G_cards[i][1], hc):
                        Bmat.add_edge(("g", i), ("h", j))
            shared = len(
                nx.bipartite.maximum_matching(Bmat, top_nodes=[("g", i) for i in range(m)])
            ) // 2
            if shared > best:
                best = shared
    if best == m:
        return None  # infinity: not edge-reconstructible
    return best + 1


def suite_1_exhaustive_univ_ern() -> None:
    print("Suite 1: Exhaustively verifying P_tt^{GI} UNIV-ERN algorithm on all n=4,5 graphs...")
    atlas = nx.graph_atlas_g()
    for n in [4, 5]:
        by_m = defaultdict(list)
        for g in atlas:
            if g.number_of_nodes() == n and g.number_of_edges() >= 1:
                by_m[g.number_of_edges()].append(g)

        checked = 0
        for m, graphs in sorted(by_m.items()):
            for g in graphs:
                # Ground truth over ALL non-isomorphic graphs H on (n, m)
                gt_best = 0
                for h in graphs:
                    if nx.is_isomorphic(g, h):
                        continue
                    shared = max_shared_edge_cards(g, h)
                    if shared > gt_best:
                        gt_best = shared
                gt_ern = None if gt_best == m else (gt_best + 1)
                alg_ern = algo_ern_forall(g)
                assert gt_ern == alg_ern, (
                    f"Mismatch at n={n}, m={m}, edges={list(g.edges())}: gt={gt_ern}, alg={alg_ern}"
                )
                checked += 1
        print(f"  n={n}: verified all {checked} non-isomorphic graphs with m >= 1")
    print("  Suite 1 PASS")


def build_Gr(X: nx.Graph, r: int, M: int) -> nx.Graph:
    n = X.number_of_nodes()
    G = nx.Graph()
    nodes = list(X.nodes())
    idx_map = {v: i for i, v in enumerate(nodes)}
    for i in range(n):
        G.add_node(("x", i))
    for u, v in X.edges():
        G.add_edge(("x", idx_map[u]), ("x", idx_map[v]))
    G.add_node("u")
    for i in range(n):
        G.add_edge("u", ("x", i))
    for j in range(r):
        G.add_node(("p", j))
        G.add_edge("u", ("p", j))
    for j in range(M - r):
        G.add_node(("iso", j))
    return G


def join_with_K3(X0: nx.Graph) -> nx.Graph:
    G = nx.Graph()
    n = X0.number_of_nodes()
    nodes = list(X0.nodes())
    idx = {v: i for i, v in enumerate(nodes)}
    for i in range(n):
        G.add_node(("x", i))
    for u, v in X0.edges():
        G.add_edge(("x", idx[u]), ("x", idx[v]))
    for j in range(3):
        G.add_node(("k", j))
    for j1 in range(3):
        for j2 in range(j1 + 1, 3):
            G.add_edge(("k", j1), ("k", j2))
        for i in range(n):
            G.add_edge(("k", j1), ("x", i))
    return G


def suite_2_gi_reduction() -> None:
    print("Suite 2: Verifying logspace reduction GI <=_m^l UNIV-ERN...")
    # 2A: Check X0 + K3 preserves isomorphism and ensures delta >= 3 on all 3-vertex graphs
    graphs_3 = [g for g in nx.graph_atlas_g() if g.number_of_nodes() == 3]
    assert len(graphs_3) == 4
    for g1 in graphs_3:
        jg1 = join_with_K3(g1)
        assert min(dict(jg1.degree()).values()) >= 3
        assert nx.is_connected(jg1)
        for g2 in graphs_3:
            jg2 = join_with_K3(g2)
            assert nx.is_isomorphic(g1, g2) == nx.is_isomorphic(jg1, jg2)

    # 2B: Exact proof threshold M = 2*(m0 + n) + 3 on K4 vs K4 (n=4, m0=6, delta=3 -> M=23)
    A = nx.complete_graph(4)
    M_exact = 2 * (A.number_of_edges() + A.number_of_nodes()) + 3
    assert M_exact == 23
    G_iso_exact = nx.disjoint_union(build_Gr(A, M_exact, M_exact), build_Gr(A, M_exact - 1, M_exact))
    assert algo_ern_forall(G_iso_exact) == M_exact, "Expected ern_forall == M when A ~= B"

    # Explicit Case 4b / 4c checks on C_A = G_{M-1}(K4) U G_{M-1}(K4) (M=23):
    # Adding {p1, v} (Case 4b) shares <= 2 cards; adding {p1, p2} (Case 4c) shares <= 1 card.
    C_A = nx.disjoint_union(build_Gr(A, M_exact - 1, M_exact), build_Gr(A, M_exact - 1, M_exact))
    pendants = [u for u, d in C_A.degree() if d == 1]
    core_nodes = [u for u, d in C_A.degree() if 4 <= d <= 10]
    p1, p2 = pendants[0], pendants[1]
    v_core = core_nodes[0]
    H_4b = C_A.copy()
    H_4b.add_edge(p1, v_core)
    assert H_4b.number_of_nodes() == C_A.number_of_nodes()
    assert H_4b.number_of_edges() == C_A.number_of_edges() + 1
    assert not nx.is_isomorphic(H_4b, G_iso_exact)
    assert max_shared_edge_cards(G_iso_exact, H_4b) <= 2
    H_4c = C_A.copy()
    H_4c.add_edge(p1, p2)
    assert H_4c.number_of_nodes() == C_A.number_of_nodes()
    assert H_4c.number_of_edges() == C_A.number_of_edges() + 1
    assert not nx.is_isomorphic(H_4c, G_iso_exact)
    assert max_shared_edge_cards(G_iso_exact, H_4c) <= 1

    # 2C: Exact proof threshold M = 2*(m0 + n) + 3 on non-isomorphic delta=3 pair?
    # Take two non-iso 6-vertex, 9-edge cubic (delta=3) graphs: K_{3,3} vs Triangular Prism
    # Here n=6, m0=9 -> M = 33. Check that H = G_{M-1}(A) U G_M(B) shares >= M cards and H !=_iso G!
    K33 = nx.complete_bipartite_graph(3, 3)
    Prism = nx.circular_ladder_graph(3)
    assert K33.number_of_nodes() == 6 and Prism.number_of_nodes() == 6
    assert K33.number_of_edges() == 9 and Prism.number_of_edges() == 9
    assert not nx.is_isomorphic(K33, Prism)
    M_cubic = 2 * (9 + 6) + 3
    G_non = nx.disjoint_union(build_Gr(K33, M_cubic, M_cubic), build_Gr(Prism, M_cubic - 1, M_cubic))
    H_twin = nx.disjoint_union(build_Gr(K33, M_cubic - 1, M_cubic), build_Gr(Prism, M_cubic, M_cubic))
    assert not nx.is_isomorphic(G_non, H_twin)
    shared = max_shared_edge_cards(G_non, H_twin)
    assert shared >= M_cubic, f"Expected shared >= {M_cubic}, got {shared}"

    # 2D: Exhaustive algo check on n=5, m0=6 (delta=2) non-isomorphic pair with M=7
    A5 = nx.cycle_graph(5)
    A5.add_edge(0, 2)
    B5 = nx.complete_bipartite_graph(2, 3)
    G5_iso = nx.disjoint_union(build_Gr(A5, 7, 7), build_Gr(A5, 6, 7))
    G5_non = nx.disjoint_union(build_Gr(A5, 7, 7), build_Gr(B5, 6, 7))
    assert algo_ern_forall(G5_iso) == 7
    assert algo_ern_forall(G5_non) == 8  # > 7, so <G5_non, 7> not in UNIV-ERN
    print("  Suite 2 PASS")


def suite_3_fixed_c_extension() -> None:
    print("Suite 3: Verifying c=2 edge-card characterization on all n=4, m>=2 graphs...")
    atlas = nx.graph_atlas_g()
    by_m = defaultdict(list)
    for g in atlas:
        if g.number_of_nodes() == 4 and g.number_of_edges() >= 2:
            by_m[g.number_of_edges()].append(g)

    def c2_cards(G: nx.Graph) -> list[nx.Graph]:
        out = []
        for e1, e2 in itertools.combinations(G.edges(), 2):
            Hc = G.copy()
            Hc.remove_edge(*e1)
            Hc.remove_edge(*e2)
            out.append(Hc)
        return out

    def max_shared_c2(G: nx.Graph, H: nx.Graph) -> int:
        gc = c2_cards(G)
        hc = c2_cards(H)
        Bmat = nx.Graph()
        for i in range(len(gc)):
            Bmat.add_node(("g", i), bipartite=0)
        for j in range(len(hc)):
            Bmat.add_node(("h", j), bipartite=1)
        for i, g1 in enumerate(gc):
            for j, h1 in enumerate(hc):
                if nx.is_isomorphic(g1, h1):
                    Bmat.add_edge(("g", i), ("h", j))
        return len(nx.bipartite.maximum_matching(Bmat, top_nodes=[("g", i) for i in range(len(gc))])) // 2

    checked = 0
    for m, graphs in sorted(by_m.items()):
        for g in graphs:
            gt_best = max(
                (max_shared_c2(g, h) for h in graphs if not nx.is_isomorphic(g, h)),
                default=0,
            )
            # Candidate H = (G - S0) + S' for |S0| = |S'| = 2
            alg_best = 0
            nodes = list(g.nodes())
            for e1, e2 in itertools.combinations(g.edges(), 2):
                base = g.copy()
                base.remove_edge(*e1)
                base.remove_edge(*e2)
                non_edges = [
                    (u, v) for u, v in itertools.combinations(nodes, 2) if not base.has_edge(u, v)
                ]
                for f1, f2 in itertools.combinations(non_edges, 2):
                    H = base.copy()
                    H.add_edge(*f1)
                    H.add_edge(*f2)
                    if nx.is_isomorphic(g, H):
                        continue
                    s = max_shared_c2(g, H)
                    if s > alg_best:
                        alg_best = s
            assert gt_best == alg_best, f"c=2 mismatch at m={m}: {gt_best} vs {alg_best}"
            checked += 1
    print(f"  n=4, c=2: verified all {checked} graphs with m >= 2")
    print("  Suite 3 PASS")


if __name__ == "__main__":
    suite_1_exhaustive_univ_ern()
    suite_2_gi_reduction()
    suite_3_fixed_c_extension()
    print("PASS")
