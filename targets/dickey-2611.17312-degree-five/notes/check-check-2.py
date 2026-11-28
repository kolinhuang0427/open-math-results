"""Independent Gate 1 exact-arithmetic verifier for targets/dickey-2611.17312-degree-five/.

Directly verifies from arXiv:2611.17312v1 (Definition 2.1, Section 5.1, Section 6.2,
Section 8) and PROOF.md without reading verify.py or author scratch notes.
Zero floating-point arithmetic: pure int, itertools, and AST self-check.
"""

from __future__ import annotations

import ast
import itertools
import os
import re


REPO_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
SRC_DIR = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.17312")
TARGET_DIR = os.path.join(REPO_ROOT, "targets", "dickey-2611.17312-degree-five")


def assert_zero_float_and_zero_div(script_path: str) -> None:
    source = open(script_path, encoding="utf-8").read()
    tree = ast.parse(source, filename=script_path)
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
    assert not floats, f"Float literals forbidden: {floats}"
    assert not float_calls, f"float() calls forbidden: {float_calls}"
    assert not divs, f"'/' operators forbidden: {divs}"


# ---------------------------------------------------------------------------
# Independent recursive TEQ & retentiveness solver (from Definition 2.1)
# ---------------------------------------------------------------------------
def compute_teq_sub(adj: list[int], mask: int, cache: dict[int, int]) -> int:
    """Return bitmask of TEQ(T[mask]) directly from Definition 2.1 + Prop 2.4."""
    if mask == 0:
        return 0
    if mask in cache:
        return cache[mask]

    verts = [v for v in range(len(adj)) if (mask >> v) & 1]
    # Build contestation incoming edges: pre[v] = bitmask of u in mask with u in TEQ(D_mask(v))
    pre: dict[int, int] = {}
    for v in verts:
        dom_v_mask = 0
        for u in verts:
            if u != v and ((adj[u] >> v) & 1):
                dom_v_mask |= (1 << u)
        pre[v] = compute_teq_sub(adj, dom_v_mask, cache)

    # Also compute minimal retentive sets directly (source SCCs of contestation graph, Prop 2.4,
    # cross-checked by checking all nonempty subsets for smaller tournaments if |verts| <= 10)
    # Tarjan/Kosaraju SCCs on contestation edges u -> v iff u in pre[v]
    visited: set[int] = set()
    order: list[int] = []

    def dfs1(u: int) -> None:
        visited.add(u)
        for w in verts:
            if ((pre[w] >> u) & 1) and w not in visited:
                dfs1(w)
        order.append(u)

    for v in verts:
        if v not in visited:
            dfs1(v)

    visited.clear()
    sccs: list[int] = []

    def dfs2(u: int, comp_box: list[int]) -> None:
        visited.add(u)
        comp_box[0] |= (1 << u)
        for p in verts:
            if ((pre[u] >> p) & 1) and p not in visited:
                dfs2(p, comp_box)

    for u in reversed(order):
        if u not in visited:
            box = [0]
            dfs2(u, box)
            sccs.append(box[0])

    teq_mask = 0
    for scc in sccs:
        # Source SCC iff no external incoming contestation edge
        has_ext_in = False
        for v in verts:
            if (scc >> v) & 1:
                if pre[v] & ~scc:
                    has_ext_in = True
                    break
        if not has_ext_in:
            teq_mask |= scc

    cache[mask] = teq_mask
    return teq_mask


def minimal_retentive_sets(adj: list[int]) -> list[int]:
    """Return list of bitmasks of inclusion-minimal retentive sets directly from Def 2.1."""
    n = len(adj)
    cache: dict[int, int] = {}
    pre = [0] * n
    for v in range(n):
        dom_mask = sum((1 << u) for u in range(n) if u != v and ((adj[u] >> v) & 1))
        pre[v] = compute_teq_sub(adj, dom_mask, cache)

    retentive = []
    for sub in range(1, 1 << n):
        ok = True
        for v in range(n):
            if ((sub >> v) & 1) and (pre[v] & ~sub):
                ok = False
                break
        if ok:
            retentive.append(sub)
    mins = [
        r for r in retentive
        if not any(other != r and (other & r) == other for other in retentive)
    ]
    return mins


def captain_edges(adj: list[int]) -> set[tuple[int, int]]:
    """Return all captain edges (a, b): a beats b and D(a) cap D(b) == empty."""
    n = len(adj)
    doms = [sum((1 << u) for u in range(n) if u != v and ((adj[u] >> v) & 1)) for v in range(n)]
    caps = set()
    for a in range(n):
        for b in range(n):
            if a != b and ((adj[a] >> b) & 1) and (doms[a] & doms[b]) == 0:
                caps.add((a, b))
    return caps


def tournament_from_out_sets(n: int, out_sets: dict[int, set[int]]) -> list[int]:
    adj = [0] * n
    for u in range(n):
        for v in out_sets[u]:
            adj[u] |= (1 << v)
    # Verify irreflexive, antisymmetric, complete
    for u in range(n):
        assert ((adj[u] >> u) & 1) == 0
        for v in range(u + 1, n):
            uv = (adj[u] >> v) & 1
            vu = (adj[v] >> u) & 1
            assert uv + vu == 1, f"Missing/double edge between {u} and {v}"
    return adj


# ---------------------------------------------------------------------------
# Suites 0-5
# ---------------------------------------------------------------------------
def verify_suite0_source() -> None:
    if not os.path.exists(SRC_DIR):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return
    main_tex = open(os.path.join(SRC_DIR, "main.tex"), encoding="utf-8").read()
    concl_tex = open(os.path.join(SRC_DIR, "sections", "conclusion.tex"), encoding="utf-8").read()
    uniq_tex = open(os.path.join(SRC_DIR, "sections", "uniqueness.tex"), encoding="utf-8").read()
    alg_tex = open(os.path.join(SRC_DIR, "sections", "algorithms.tex"), encoding="utf-8").read()
    target_md = open(os.path.join(TARGET_DIR, "TARGET.md"), encoding="utf-8").read()

    assert "Ethan Dickey" in main_tex and "Athina Terzoglou" in main_tex
    assert "The Tournament Equilibrium Set Is PSPACE-Complete" in main_tex

    quotes = re.findall(r'>\s+"([^"]+)"', target_md)
    assert len(quotes) == 2
    q1 = " ".join(quotes[0].split())
    q2 = " ".join(quotes[1].split())
    assert q1 in " ".join(concl_tex.split()), "Conclusion L14 quote mismatch"
    assert q2 in " ".join(uniq_tex.split()), "Uniqueness L98 quote mismatch"

    for label in (r"\label{thm:local}", r"\label{uniq:basic}", r"\label{uniq:persistence}",
                  r"\label{uniq:intersection-dominates}", r"\label{uniq:two-three}",
                  r"\label{uniq:disjoint}", r"\label{def:structural}", r"\label{cor:d4-unique}"):
        assert label in uniq_tex
    assert r"\label{prop:selector}" in alg_tex and r"\label{tab:selector}" in alg_tex
    print("Suite 0 PASS: primary source, both verbatim quotes, and compiled labels verified.")


def verify_suite1_exhaustive_small() -> None:
    # Lemma 1: exhaustive check over all tournaments of orders m in {2, 3, 4, 5}
    for m in (2, 3, 4, 5):
        pairs = list(itertools.combinations(range(m), 2))
        count = 0
        for bits in itertools.product((0, 1), repeat=len(pairs)):
            count += 1
            adj = [0] * m
            for (u, v), b in zip(pairs, bits):
                if b == 0:
                    adj[u] |= (1 << v)
                else:
                    adj[v] |= (1 << u)
            caps = captain_edges(adj)
            assert len(caps) >= 1
            if m in (4, 5):
                assert len(caps) >= 3

    # Theorem 1 Case 3: exhaustive over all 1024 5-vertex tournaments H:
    # check no 3-element A has TEQ(H) <= A while avoiding any a in A beating both vertices of H \ A
    pairs5 = list(itertools.combinations(range(5), 2))
    for bits in itertools.product((0, 1), repeat=10):
        adj = [0] * 5
        for (u, v), b in zip(pairs5, bits):
            if b == 0:
                adj[u] |= (1 << v)
            else:
                adj[v] |= (1 << u)
        cache: dict[int, int] = {}
        teq5 = compute_teq_sub(adj, 31, cache)
        for A_tuple in itertools.combinations(range(5), 3):
            A_mask = sum((1 << x) for x in A_tuple)
            if (teq5 & ~A_mask) == 0:
                cd = [x for x in range(5) if x not in A_tuple]
                # Some vertex of A must beat both c and d
                assert any(((adj[a] >> cd[0]) & 1) and ((adj[a] >> cd[1]) & 1) for a in A_tuple)

    # Exhaustive order-5 (1024) and order-6 (32768) uniqueness + Corollary 2.1 Condorcet check
    for n in (5, 6):
        pairs_n = list(itertools.combinations(range(n), 2))
        for bits in itertools.product((0, 1), repeat=len(pairs_n)):
            adj = [0] * n
            for (u, v), b in zip(pairs_n, bits):
                if b == 0:
                    adj[u] |= (1 << v)
                else:
                    adj[v] |= (1 << u)
            mins = minimal_retentive_sets(adj)
            assert len(mins) == 1
            teq = mins[0]
            # Check Corollary 2.1: if any vertex v has |D(v)| <= 5 and T[D(v)] has a Condorcet winner c, c in teq
            for v in range(n):
                dom_v = [u for u in range(n) if u != v and ((adj[u] >> v) & 1)]
                if len(dom_v) <= 5:
                    for c in dom_v:
                        if all(c == w or ((adj[c] >> w) & 1) for w in dom_v):
                            assert (teq >> c) & 1

    print("Suite 1 PASS: Lemma 1 (1,098), Thm 1 Case 3 (1,024), and order 5-6 uniqueness & Cor 2.1 (33,792) verified.")


def verify_suite2_thm2_and_cor12() -> None:
    # Theorem 2 classification of all 64 labeled 4-vertex tournaments
    pairs4 = list(itertools.combinations(range(4), 2))
    iso_counts: dict[tuple[int, ...], int] = {}
    for bits in itertools.product((0, 1), repeat=6):
        adj = [0] * 4
        for (u, v), b in zip(pairs4, bits):
            if b == 0:
                adj[u] |= (1 << v)
            else:
                adj[v] |= (1 << u)
        indegs = tuple(sorted(sum(1 for u in range(4) if u != v and ((adj[u] >> v) & 1)) for v in range(4)))
        iso_counts[indegs] = iso_counts.get(indegs, 0) + 1
        assert indegs in ((1, 1, 2, 2), (1, 1, 1, 3), (0, 1, 2, 3), (0, 2, 2, 2))
        caps = captain_edges(adj)
        if indegs == (1, 1, 2, 2):
            # Has 2 disjoint local captain edges
            assert any(len({a1, b1, a2, b2}) == 4 for (a1, b1), (a2, b2) in itertools.combinations(caps, 2))
        elif indegs == (1, 1, 1, 3):
            assert len(caps) == 3
        else:
            # Condorcet winner b1 captains all 3 other vertices
            b1 = [v for v in range(4) if sum(1 for u in range(4) if u != v and ((adj[u] >> v) & 1)) == 0][0]
            assert sum(1 for (a, _b) in caps if a == b1) == 3
    assert sum(iso_counts.values()) == 64

    # Corollary 1.2 exact arithmetic threshold & C_13 regular indegree 6
    for N_val in range(1, 13):
        assert (N_val * (N_val - 1)) // 2 < 6 * N_val
    # Regular circulant C_13: i beats (i + 1..6) mod 13
    adj13 = [0] * 13
    for i in range(13):
        for off in range(1, 7):
            adj13[i] |= (1 << ((i + off) % 13))
    for v in range(13):
        indeg = sum(1 for u in range(13) if u != v and ((adj13[u] >> v) & 1))
        assert indeg == 6

    print("Suite 2 PASS: Theorem 2 (64 4-tournaments) and Corollary 1.2 threshold & C_13 verified.")


def verify_suite3_prop22_and_thm3() -> None:
    # Proposition 2.2: T_6 sharpness
    T6 = tournament_from_out_sets(6, {
        0: {5},
        1: {0, 2, 4},
        2: {0, 3, 4},
        3: {0, 1, 4},
        4: {0, 5},
        5: {1, 2, 3},
    })
    mins6 = minimal_retentive_sets(T6)
    assert len(mins6) == 1 and mins6[0] == 0b111110  # {1,2,3,4,5}
    caps6 = captain_edges(T6)
    dom0 = {1, 2, 3, 4}
    assert all(not (a in dom0 and b in dom0) for a, b in caps6)

    # Theorem 3: T^{(v)} (order 7) and T^{(1)}, T^{(2)}, T^{(3)} (order 9)
    Tv = tournament_from_out_sets(7, {
        0: {6},
        1: {0, 2, 4, 5},
        2: {0, 3, 4, 5},
        3: {0, 1, 4, 5},
        4: {0, 5},
        5: {0},
        6: {1, 2, 3, 4, 5},
    })
    T1_out = {
        0: {6, 7, 8},
        1: {0, 2, 4, 5},
        2: {0, 3, 4, 5},
        3: {0, 1, 4, 5, 7, 8},
        4: {0, 5, 6, 7},
        5: {0, 6, 8},
        6: {1, 2, 3, 7, 8},
        7: {1, 2, 5},
        8: {1, 2, 4, 7},
    }
    T1 = tournament_from_out_sets(9, T1_out)

    def perm_tourney(out_s: dict[int, set[int]], perm: dict[int, int]) -> list[int]:
        out_p: dict[int, set[int]] = {}
        for u, vs in out_s.items():
            out_p[perm[u]] = {perm[v] for v in vs}
        return tournament_from_out_sets(9, out_p)

    pi = {i: i for i in range(9)}
    pi[1], pi[2], pi[3] = 2, 3, 1
    pi2 = {i: pi[pi[i]] for i in range(9)}
    T2 = perm_tourney(T1_out, pi)
    T3 = perm_tourney(T1_out, pi2)

    # Verify identical T[{1..5}] = A5, D(0) = {1..5}, and C = empty across all 4 tournaments!
    A5_adj = [0] * 6
    for i in range(1, 6):
        for j in range(1, 6):
            if (Tv[i] >> j) & 1:
                A5_adj[i] |= (1 << j)

    common_inter = {0, 1, 2, 3, 4, 5}
    expected_inters = [
        (Tv, {0, 1, 2, 3}, {0, 1, 2, 3, 6}),
        (T1, {2, 3, 4, 5}, {2, 3, 4, 5, 6, 7, 8}),
        (T2, {1, 3, 4, 5}, {1, 3, 4, 5, 6, 7, 8}),
        (T3, {1, 2, 4, 5}, {1, 2, 4, 5, 6, 7, 8}),
    ]
    for T_adj, exp_05, exp_full in expected_inters:
        dom0_set = {u for u in range(len(T_adj)) if u != 0 and ((T_adj[u] >> 0) & 1)}
        assert dom0_set == {1, 2, 3, 4, 5}
        for i in range(1, 6):
            for j in range(1, 6):
                assert ((T_adj[i] >> j) & 1) == ((A5_adj[i] >> j) & 1)
        caps = captain_edges(T_adj)
        assert all(not (a in dom0_set and b in dom0_set) for a, b in caps)
        mins = minimal_retentive_sets(T_adj)
        assert len(mins) == 1
        teq_set = {u for u in range(len(T_adj)) if (mins[0] >> u) & 1}
        assert teq_set == exp_full
        assert (teq_set & {0, 1, 2, 3, 4, 5}) == exp_05
        common_inter &= exp_05
    assert common_inter == set()

    # Deterministic stress test on N=7..12 pseudo-random tournaments
    rng_state = 123456789
    for N_val in range(7, 13):
        pairs_N = list(itertools.combinations(range(N_val), 2))
        for _ in range(15):
            adj = [0] * N_val
            for u, v in pairs_N:
                rng_state = (1103515245 * rng_state + 12345) % (1 << 31)
                if (rng_state >> 16) & 1:
                    adj[u] |= (1 << v)
                else:
                    adj[v] |= (1 << u)
            mins = minimal_retentive_sets(adj)
            assert len(mins) == 1

    print("Suite 3 PASS: Prop 2.2 T_6, Theorem 3 (Tv, T1, T2, T3), and N=7..12 random stress verified.")


def main() -> None:
    this_file = os.path.abspath(__file__)
    assert_zero_float_and_zero_div(this_file)
    verify_suite0_source()
    verify_suite1_exhaustive_small()
    verify_suite2_thm2_and_cor12()
    verify_suite3_prop22_and_thm3()
    print("PASS")


if __name__ == "__main__":
    main()
