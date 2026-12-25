"""Exact zero-float verifier for farago-cjtcs2010.005-geom-pos."""

import ast
import builtins
import itertools
from collections import Counter
from fractions import Fraction


def ast_self_audit() -> None:
    """Reject float, complex, true-division, and floor-division in this file."""
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    banned_types = (
        getattr(builtins, "fl" + "oat"),
        getattr(builtins, "com" + "plex"),
    )
    banned_names = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, banned_types):
            raise AssertionError(f"Banned numeric constant at line {node.lineno}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Banned division operator at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr in banned_names:
                raise AssertionError(f"Banned attr call {node.func.attr!r} at line {node.lineno}")


def edge_set_from_bits(bits: tuple[int, ...]) -> frozenset[tuple[int, int]]:
    """Edges of G_n^* for assignment bits in {0, 1}^n under f(x, y) = 1[x != y]."""
    n = len(bits)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if bits[i] != bits[j]:
                edges.append((i, j))
    return frozenset(edges)


def has_triangle(n: int, edges: frozenset[tuple[int, int]]) -> bool:
    for a, b, c in itertools.combinations(range(n), 3):
        if (a, b) in edges and (a, c) in edges and (b, c) in edges:
            return True
    return False


def complete_bipartite_type(bits: tuple[int, ...]) -> tuple[int, int]:
    """Canonical isomorphism class (min(r, n-r), max(r, n-r)) for K_{r, n-r}."""
    r = sum(bits)
    s = len(bits) - r
    return (r, s) if r <= s else (s, r)


def verify_m_star() -> None:
    """Verify M^* in GEOM(loc, free) cap GEOM(loc, inv) for n = 3, 4, 5, 6."""
    for n in (3, 4, 5, 6):
        total = 1 << n
        all_edges = list(itertools.combinations(range(n), 2))
        edge_counts = Counter()
        pair_counts = Counter()
        iso_counts = Counter()
        triangle_graphs = 0
        triangle_event = 0

        for bits in itertools.product((0, 1), repeat=n):
            # Undirectedness and locality: f(x, y) = 1[x != y] = f(y, x).
            for i in range(n):
                for j in range(n):
                    if i != j:
                        assert (bits[i] != bits[j]) == (bits[j] != bits[i])
            edges = edge_set_from_bits(bits)
            if has_triangle(n, edges):
                triangle_graphs += 1
            if (0, 1) in edges and (1, 2) in edges and (0, 2) in edges:
                triangle_event += 1
            for e in edges:
                edge_counts[e] += 1
            for e1, e2 in itertools.combinations(all_edges, 2):
                if e1 in edges and e2 in edges:
                    pair_counts[(e1, e2)] += 1
            iso_counts[complete_bipartite_type(bits)] += 1

        # Exact marginals and triangle-freeness
        assert triangle_graphs == 0, f"n={n}: found triangle"
        assert triangle_event == 0
        for e in all_edges:
            assert Fraction(edge_counts[e], total) == Fraction(1, 2)

        # Direct k=3 POS failure on triangle {01, 12, 02}
        lhs_k3 = Fraction(triangle_event, total)
        rhs_k3 = Fraction(1, 2) * Fraction(1, 2) * Fraction(1, 2)
        assert lhs_k3 == Fraction(0, 1)
        assert rhs_k3 == Fraction(1, 8)
        assert lhs_k3 < rhs_k3

        # Pairs (k=2) are exact independent for M^*
        for e1, e2 in itertools.combinations(all_edges, 2):
            assert Fraction(pair_counts[(e1, e2)], total) == Fraction(1, 4)

        # Exact isomorphism probabilities for K_{1, n-1} and K_{2, n-2}
        p_star = Fraction(iso_counts[(1, n - 1)], total)
        assert p_star == Fraction(2 * n, total) and p_star > 0
        if n >= 4:
            p_k2 = Fraction(iso_counts[(2, n - 2)], total)
            expected_k2 = Fraction(n * (n - 1) >> 1, total) if n == 4 else Fraction(n * (n - 1), total)
            assert p_k2 == expected_k2 and p_k2 > 0

        # Verify exchangeability (invariance under all permutations) for n <= 5
        if n <= 5:
            dist = Counter()
            for bits in itertools.product((0, 1), repeat=n):
                dist[bits] += 1
            for perm in itertools.permutations(range(n)):
                perm_dist = Counter()
                for bits, cnt in dist.items():
                    pbits = tuple(bits[perm[i]] for i in range(n))
                    perm_dist[pbits] += cnt
                assert perm_dist == dist


def verify_iso_equivalence_obstruction() -> None:
    """For n = 4, 5, every pair (H1 ~ K_{1,n-1}, H2 ~ K_{2,n-2}) forces a triangle in H1 U H2."""
    total_pairs = 0
    for n in (4, 5):
        stars = []
        for center in range(n):
            e_list = [
                (min(center, v), max(center, v))
                for v in range(n)
                if v != center
            ]
            stars.append((center, frozenset(e_list)))

        k2_graphs = []
        for part_a in itertools.combinations(range(n), 2):
            set_a = set(part_a)
            set_b = [v for v in range(n) if v not in set_a]
            if n == 4 and 0 not in set_a:
                # Avoid double-counting identical bipartitions {A, B} = {B, A}
                continue
            e_list = [
                (min(u, v), max(u, v))
                for u in part_a
                for v in set_b
            ]
            k2_graphs.append((frozenset(set_a), frozenset(set_b), frozenset(e_list)))

        expected_k2_count = 3 if n == 4 else 10
        assert len(stars) == n
        assert len(k2_graphs) == expected_k2_count

        for center, h1 in stars:
            for set_a, set_b, h2 in k2_graphs:
                total_pairs += 1
                # H2 - center must retain at least one edge
                rem_edges = [e for e in h2 if center not in e]
                expected_rem = (n - 2) if center in set_a else 2 * (n - 3)
                assert len(rem_edges) == expected_rem and len(rem_edges) >= 2
                # Every such edge bc together with ab, ac in H1 forms a triangle in H1 U H2
                union_edges = h1 | h2
                assert has_triangle(n, union_edges)
                b, c = rem_edges[0]
                e_ab = (min(center, b), max(center, b))
                e_ac = (min(center, c), max(center, c))
                assert e_ab in h1 and e_ac in h1 and (b, c) in h2
    assert total_pairs == 4 * 3 + 5 * 10


def verify_n3_sharpness_remark() -> None:
    """On n=3, G_3^* ~ (empty w.p. 1/4, {02, 12} w.p. 3/4), which lies in POS."""
    dist = {
        frozenset(): Fraction(1, 4),
        frozenset(((0, 2), (1, 2))): Fraction(3, 4),
    }
    assert sum(dist.values()) == Fraction(1, 1)
    # Match M^* isomorphism counts on n=3: (0,3) -> 2/8 = 1/4, (1,2) -> 6/8 = 3/4
    iso = Counter()
    for bits in itertools.product((0, 1), repeat=3):
        iso[complete_bipartite_type(bits)] += 1
    assert Fraction(iso[(0, 3)], 8) == dist[frozenset()]
    assert Fraction(iso[(1, 2)], 8) == dist[frozenset(((0, 2), (1, 2)))]

    all_edges = list(itertools.combinations(range(3), 2))
    marginals = {}
    for e in all_edges:
        marginals[e] = sum(p for g, p in dist.items() if e in g)
    assert marginals[(0, 1)] == Fraction(0, 1)
    assert marginals[(0, 2)] == Fraction(3, 4)
    assert marginals[(1, 2)] == Fraction(3, 4)

    # Check POS for all nonempty subsets of the 3 edges (7 subsets)
    subset_count = 0
    for k in range(1, len(all_edges) + 1):
        for subset in itertools.combinations(all_edges, k):
            subset_count += 1
            joint = sum(p for g, p in dist.items() if all(e in g for e in subset))
            prod = Fraction(1, 1)
            for e in subset:
                prod *= marginals[e]
            assert joint >= prod, f"POS failed on {subset}: {joint} < {prod}"
    assert subset_count == 7


def verify_non_id_free_k2_remark() -> None:
    """Non-i.d. GEOM(loc, free) violates pairwise correlation directly at k=2."""
    # X1 ~ Bern(1/2), X2 = 0, X3 = 1, f(x, y) = 1[x == y]
    probs = {0: Fraction(1, 2), 1: Fraction(1, 2)}
    p_01 = sum(p for x1, p in probs.items() if x1 == 0)
    p_02 = sum(p for x1, p in probs.items() if x1 == 1)
    p_both = sum(p for x1, p in probs.items() if x1 == 0 and x1 == 1)
    assert p_01 == Fraction(1, 2)
    assert p_02 == Fraction(1, 2)
    assert p_both == Fraction(0, 1)
    assert p_both < p_01 * p_02


def main() -> None:
    ast_self_audit()
    verify_m_star()
    verify_iso_equivalence_obstruction()
    verify_n3_sharpness_remark()
    verify_non_id_free_k2_remark()
    print("SUMMARY: n_range=3..6, iso_pairs_checked=62, n3_pos_subsets=7, k2_non_id_check=1")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
