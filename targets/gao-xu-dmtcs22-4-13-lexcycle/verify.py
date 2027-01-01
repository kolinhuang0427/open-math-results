#!/usr/bin/env python3
"""Independent zero-dependency, zero-float verifier refuting Dusart & Habib (2017)
Conjecture 2.1 (LexCycle(G) = 2 for cocomparability graphs).

Verifies:
  1. Calibration: exact reproduction of Charbit et al. (arXiv:1702.02133v5) G_3 (3-cycle)
     and G_4 (4-cycle) under literal Algorithm 1-2 LBFS+.
  2. Three independent Python encodings of LBFS+ agree on every sweep of every witness.
  3. G1 (n=9, |E|=20): connected, exact height-3 poset certificate for cocomparability,
     non-comparability (non-permutation), induced domino & co-(P_2 U P_3), exact 4-cycle
     of cocomparability LBFS+ orderings satisfying 4-Point Condition, LBFS C_4 Property,
     and Flipping Lemma, plus |Aut(G1)| = 2 and an explicit 2-cycle (two distinct cycle
     lengths in G_{lex}, answering Charbit et al. Sec. 2).
  4. G20_6 (n=20, |E|=115, 6-cycle), G20_8 (n=20, |E|=109, 8-cycle), and
     G28_14 (n=28, |E|=230, 14-cycle): connected cocomparability graphs with exact poset
     certificates whose cycles are pairwise inequivalent even modulo Aut(G).
  5. Exact trace check of Gao & Xu's Claim 1 failure on (s1, s3) of G1 (optional sanity).
"""
from __future__ import annotations

import itertools


def lbfs_plus_list(n: int, adj: list[set[int]], pi: list[int]) -> list[int]:
    """Literal Algorithm 1-2 (Gao & Xu 1904.08076v5; Charbit et al. 1702.02133v5)."""
    assert len(pi) == n and set(pi) == set(range(n))
    pos = {v: i for i, v in enumerate(pi)}
    labels: list[list[int]] = [[] for _ in range(n)]
    labels[pi[-1]] = [n]
    used = [False] * n
    sigma: list[int] = []
    for i in range(1, n + 1):
        u = max((v for v in range(n) if not used[v]), key=lambda v: (labels[v], pos[v]))
        used[u] = True
        sigma.append(u)
        val = n - i
        for w in adj[u]:
            if not used[w]:
                labels[w].append(val)
    return sigma


def lbfs_plus_bitmask(n: int, adj: list[set[int]], pi: list[int]) -> list[int]:
    """Independent encoding 2: integer bitmask (bit n-i set iff neighbor of sigma[i])."""
    pos = {v: i for i, v in enumerate(pi)}
    labels = [0] * n
    labels[pi[-1]] = 1 << n
    used = [False] * n
    sigma: list[int] = []
    for i in range(1, n + 1):
        u = max((v for v in range(n) if not used[v]), key=lambda v: (labels[v], pos[v]))
        used[u] = True
        sigma.append(u)
        bit = 1 << (n - i)
        for w in adj[u]:
            if not used[w]:
                labels[w] |= bit
    return sigma


def lbfs_plus_tuple(n: int, adj: list[set[int]], pi: list[int]) -> list[int]:
    """Independent encoding 3: tuple of (n+1 - visit_step) values."""
    pos = {v: i for i, v in enumerate(pi)}
    labels: list[tuple[int, ...]] = [()] * n
    labels[pi[-1]] = (n + 1,)
    used = [False] * n
    sigma: list[int] = []
    for i in range(1, n + 1):
        u = max((v for v in range(n) if not used[v]), key=lambda v: (labels[v], pos[v]))
        used[u] = True
        sigma.append(u)
        tag = n + 1 - i
        for w in adj[u]:
            if not used[w]:
                labels[w] = labels[w] + (tag,)
    return sigma


def lbfs_plus_checked(n: int, adj: list[set[int]], pi: list[int]) -> list[int]:
    a = lbfs_plus_list(n, adj, pi)
    b = lbfs_plus_bitmask(n, adj, pi)
    c = lbfs_plus_tuple(n, adj, pi)
    assert a == b == c, f"LBFS+ encoding mismatch: {a} vs {b} vs {c}"
    return a


def parse_edges(s: str) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for tok in s.split():
        a, b = tok.split("-")
        out.append((int(a), int(b)))
    return out


def build_adj(n: int, edges: list[tuple[int, int]]) -> list[set[int]]:
    adj: list[set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n, f"Invalid edge ({u},{v})"
        assert v not in adj[u], f"Duplicate edge ({u},{v})"
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_connected(n: int, adj: list[set[int]]) -> bool:
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def is_umbrella_free(n: int, adj: list[set[int]], ord_: list[int]) -> bool:
    for i in range(n):
        x = ord_[i]
        for k in range(i + 2, n):
            z = ord_[k]
            if z not in adj[x]:
                continue
            for j in range(i + 1, k):
                y = ord_[j]
                if y not in adj[x] and y not in adj[z]:
                    return False
    return True


def verify_poset_certificate(n: int, adj: list[set[int]], ord_: list[int]) -> int:
    """Verify ord_ induces a strict poset (irreflexive, asymmetric, transitive) whose
    incomparability graph equals G. Returns the height of the poset."""
    assert len(ord_) == n and set(ord_) == set(range(n))
    pos = {v: i for i, v in enumerate(ord_)}
    lt: list[set[int]] = [set() for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if v not in adj[u]:
                if pos[u] < pos[v]:
                    lt[u].add(v)
                else:
                    lt[v].add(u)
    # Irreflexive & asymmetric
    for u in range(n):
        assert u not in lt[u]
        for v in lt[u]:
            assert u not in lt[v]
    # Transitive
    for x in range(n):
        for y in lt[x]:
            for z in lt[y]:
                assert z in lt[x], f"Non-transitive triple ({x}, {y}, {z})"
    # Exact match with non-edges of G
    for u in range(n):
        for v in range(u + 1, n):
            incomp = (v not in lt[u]) and (u not in lt[v])
            assert incomp == (v in adj[u])
    # Compute poset height along linear extension ord_
    h = [1] * n
    for u in ord_:
        for v in lt[u]:
            if h[u] + 1 > h[v]:
                h[v] = h[u] + 1
    return max(h)


def check_four_point_and_c4(n: int, adj: list[set[int]], ord_: list[int]) -> None:
    """Verify 4-Point Condition (Lemma 2.2) and LBFS C_4 Property (Theorem 2.3)."""
    for i in range(n):
        x = ord_[i]
        for k in range(i + 2, n):
            z = ord_[k]
            if z not in adj[x]:
                continue
            for j in range(i + 1, k):
                y = ord_[j]
                if y in adj[x]:
                    continue
                # Bad triple: x < y < z, xz in E, xy not in E.
                # Require w < x with wy in E, wz not in E, and wx in E (LBFS C_4).
                found_c4 = False
                for r in range(i):
                    w = ord_[r]
                    if y in adj[w] and z not in adj[w]:
                        assert x in adj[w], f"4-pt w={w} lacks wx edge on ({x},{y},{z})"
                        assert z in adj[y], f"C_4 lacks yz edge on ({w},{x},{y},{z})"
                        found_c4 = True
                        break
                assert found_c4, f"Missing 4-pt / LBFS C_4 witness for ({x},{y},{z})"


def check_flipping_lemma(n: int, adj: list[set[int]], sig: list[int], tau: list[int]) -> None:
    ps = {v: i for i, v in enumerate(sig)}
    pt = {v: i for i, v in enumerate(tau)}
    for u in range(n):
        for v in range(u + 1, n):
            if v not in adj[u]:
                assert (ps[u] < ps[v]) == (pt[v] < pt[u]), f"Flipping lemma failed on ({u},{v})"


def is_aut_map(n: int, adj: list[set[int]], a: list[int], b: list[int]) -> bool:
    f = {a[i]: b[i] for i in range(n)}
    for u in range(n):
        for v in range(u + 1, n):
            if (v in adj[u]) != (f[v] in adj[f[u]]):
                return False
    return True


def is_comparability_graph(n: int, adj: list[set[int]]) -> bool:
    """Check if G admits a transitive orientation via forcing classes (implication classes)."""
    edges = [(u, v) for u in range(n) for v in range(u + 1, n) if v in adj[u]]
    arcs = edges + [(v, u) for (u, v) in edges]
    force: dict[tuple[int, int], set[tuple[int, int]]] = {x: set() for x in arcs}
    for u, v in arcs:
        for w in adj[v]:
            if w != u and w not in adj[u]:
                force[(u, v)].add((w, v))
                force[(w, v)].add((u, v))
        for w in adj[u]:
            if w != v and w not in adj[v]:
                force[(u, v)].add((u, w))
                force[(u, w)].add((u, v))
    seen: set[tuple[int, int]] = set()
    for x in arcs:
        if x in seen:
            continue
        comp: set[tuple[int, int]] = set()
        st = [x]
        while st:
            cur = st.pop()
            if cur in comp:
                continue
            comp.add(cur)
            st.extend(force[cur] - comp)
        seen |= comp
        if any((v, u) in comp for (u, v) in comp):
            return False
    return True


def check_charbit_calibration() -> None:
    """Check 1: Reproduce G_3 (3-cycle) and G_4 (4-cycle) from arXiv:1702.02133v5 Figs. G3, G4."""
    # G_3: vertices f, y, x, a, e, b, c, d, z (9 vertices)
    names3 = ["f", "y", "x", "a", "e", "b", "c", "d", "z"]
    id3 = {k: i for i, k in enumerate(names3)}
    e3_raw = [
        ("f", "y"), ("f", "a"), ("f", "e"), ("y", "e"), ("a", "e"),
        ("a", "x"), ("a", "b"), ("a", "c"), ("e", "c"), ("x", "b"),
        ("b", "c"), ("c", "d"), ("e", "d"), ("c", "z"), ("d", "z"),
    ]
    adj3 = build_adj(9, [tuple(sorted((id3[u], id3[v]))) for u, v in e3_raw])
    s1 = [id3[k] for k in ["x", "b", "a", "c", "e", "f", "d", "z", "y"]]
    s2 = [id3[k] for k in ["y", "f", "e", "a", "c", "d", "b", "x", "z"]]
    s3 = [id3[k] for k in ["z", "d", "c", "e", "a", "b", "f", "y", "x"]]
    assert lbfs_plus_checked(9, adj3, s1) == s2, "G_3 s1 -> s2 mismatch"
    assert lbfs_plus_checked(9, adj3, s2) == s3, "G_3 s2 -> s3 mismatch"
    assert lbfs_plus_checked(9, adj3, s3) == s1, "G_3 s3 -> s1 mismatch"
    assert len({tuple(s1), tuple(s2), tuple(s3)}) == 3

    # G_4: 12 vertices from Fig. G4 tikz edge list
    # f=z1, y=x1, x=x4, a=y1, e=y2, b=y4, c=y3, d=z2, z=x2, u=x3, v=z3, w=z4
    names4 = ["z1", "x1", "x4", "y1", "y2", "y4", "y3", "z2", "x2", "x3", "z3", "z4"]
    alias = {
        "f": "z1", "y": "x1", "x": "x4", "a": "y1", "e": "y2", "b": "y4",
        "c": "y3", "d": "z2", "z": "x2", "u": "x3", "v": "z3", "w": "z4",
    }
    id4 = {k: i for i, k in enumerate(names4)}
    e4_toks = (
        "f/y f/a f/e y/e a/e a/x a/b a/c e/c x/w b/c c/d e/d c/z d/z "
        "e/b u/v v/c v/b u/b w/b w/a f/b a/d e/v w/c"
    ).split()
    e4_pairs = sorted({tuple(sorted((id4[alias[t.split("/")[0]]], id4[alias[t.split("/")[1]]]))) for t in e4_toks})
    adj4 = build_adj(12, e4_pairs)
    m1 = [id4[k] for k in ["x4", "z4", "y1", "y3", "y4", "y2", "z2", "z1", "z3", "x2", "x3", "x1"]]
    m2 = [id4[k] for k in ["x1", "z1", "y2", "y4", "y1", "y3", "z3", "z2", "z4", "x3", "x4", "x2"]]
    m3 = [id4[k] for k in ["x2", "z2", "y3", "y1", "y2", "y4", "z4", "z3", "z1", "x4", "x1", "x3"]]
    m4 = [id4[k] for k in ["x3", "z3", "y4", "y2", "y3", "y1", "z1", "z4", "z2", "x1", "x2", "x4"]]
    assert lbfs_plus_checked(12, adj4, m1) == m2, "G_4 m1 -> m2 mismatch"
    assert lbfs_plus_checked(12, adj4, m2) == m3, "G_4 m2 -> m3 mismatch"
    assert lbfs_plus_checked(12, adj4, m3) == m4, "G_4 m3 -> m4 mismatch"
    assert lbfs_plus_checked(12, adj4, m4) == m1, "G_4 m4 -> m1 mismatch"
    assert len({tuple(m1), tuple(m2), tuple(m3), tuple(m4)}) == 4
    print("CHECK1_CALIBRATION: G_3 (3-cycle) and G_4 (4-cycle) match arXiv:1702.02133v5 verbatim (OK)")


def check_g1_minimal() -> None:
    """Check 2-3: Full verification of G1 (n=9, |E|=20, LexCycle>=4, plus 2-cycle)."""
    n = 9
    edges = parse_edges("0-1 0-3 0-4 1-2 1-5 2-3 2-4 2-5 2-6 3-4 3-5 3-6 3-8 4-5 4-7 5-7 5-8 6-7 6-8 7-8")
    assert len(edges) == 20
    adj = build_adj(n, edges)
    assert is_connected(n, adj)
    pi = list(range(n))
    height = verify_poset_certificate(n, adj, pi)
    assert height == 3

    # Verify explicit 10 covering relations generate the exact same poset
    covers = [(0, 2), (0, 5), (1, 3), (1, 4), (2, 7), (2, 8), (3, 7), (4, 6), (4, 8), (5, 6)]
    reach: list[set[int]] = [set() for _ in range(n)]
    for u, v in covers:
        reach[u].add(v)
    for _ in range(n):
        for u in range(n):
            nxt = set(reach[u])
            for w in reach[u]:
                nxt |= reach[w]
            reach[u] = nxt
    for u in range(n):
        assert u not in reach[u]
        for v in range(u + 1, n):
            assert ((v not in reach[u]) and (u not in reach[v])) == (v in adj[u])
            assert u not in reach[v]
    # Check each cover really is a cover (no intermediate z)
    for u, v in covers:
        assert not any((w in reach[u] and v in reach[w]) for w in range(n) if w not in (u, v))

    # Run LBFS+ from sigma_0 = pi = [0..8] (so s1 = LBFS+(pi), matching 1702.02133v5!)
    s1 = lbfs_plus_checked(n, adj, pi)
    s2 = lbfs_plus_checked(n, adj, s1)
    s3 = lbfs_plus_checked(n, adj, s2)
    s4 = lbfs_plus_checked(n, adj, s3)
    s5 = lbfs_plus_checked(n, adj, s4)
    assert s1 == [8, 7, 6, 5, 3, 4, 2, 1, 0]
    assert s2 == [0, 1, 4, 3, 2, 5, 7, 6, 8]
    assert s3 == [8, 6, 7, 3, 5, 2, 4, 0, 1]
    assert s4 == [1, 0, 2, 5, 4, 3, 6, 7, 8]
    assert s5 == s1
    assert len({tuple(s1), tuple(s2), tuple(s3), tuple(s4)}) == 4

    for prev_o, cur_o in [(pi, s1), (s1, s2), (s2, s3), (s3, s4), (s4, s5)]:
        assert is_umbrella_free(n, adj, cur_o)
        assert verify_poset_certificate(n, adj, cur_o) == 3
        check_four_point_and_c4(n, adj, cur_o)
        check_flipping_lemma(n, adj, prev_o, cur_o)

    # Verify non-comparability (not permutation), induced domino, induced co-(P2 U P3)
    assert not is_comparability_graph(n, adj)
    dom = (0, 1, 2, 4, 6, 7)
    dom_edges = [(u, v) for u, v in itertools.combinations(dom, 2) if v in adj[u]]
    assert len(dom_edges) == 7
    assert sorted(sum(1 for v in dom if v != u and v in adj[u]) for u in dom) == [2, 2, 2, 2, 3, 3]
    # Specifically check the two C_4s sharing edge 2-4: (0,1,2,4)? No: 0-1-2-4-0? Check explicit 7 edges!
    assert set(dom_edges) == {(0, 1), (0, 4), (1, 2), (2, 4), (2, 6), (4, 7), (6, 7)}
    # Check co-(P2 U P3) on (0,1,2,3,4): complement edges should be P2 U P3
    sub5 = (0, 1, 2, 3, 4)
    comp5 = [(u, v) for u, v in itertools.combinations(sub5, 2) if v not in adj[u]]
    assert set(comp5) == {(0, 2), (1, 3), (1, 4)}  # P_2 = {0,2}, P_3 = 3-1-4

    # Automorphism group of G1
    autos = []
    for perm in itertools.permutations(range(n)):
        if all((v in adj[u]) == (perm[v] in adj[perm[u]]) for u in range(n) for v in range(u + 1, n)):
            autos.append(perm)
    assert len(autos) == 2
    tau = (1, 0, 4, 5, 2, 3, 7, 6, 8)
    assert tau in autos
    assert [tau[v] for v in s1] == s3
    assert [tau[v] for v in s2] == s4
    assert not is_aut_map(n, adj, s1, s2)
    assert is_aut_map(n, adj, s1, s3)
    assert not is_aut_map(n, adj, s1, s4)

    # Bonus: explicit 2-cycle on G1 starting from rev(pi)
    rpi = list(reversed(pi))
    assert verify_poset_certificate(n, adj, rpi) == 3
    t0 = lbfs_plus_checked(n, adj, rpi)
    t1 = lbfs_plus_checked(n, adj, t0)
    t2 = lbfs_plus_checked(n, adj, t1)
    assert t0 == [0, 1, 3, 4, 2, 5, 6, 8, 7]
    assert t1 == [7, 8, 6, 5, 4, 3, 2, 1, 0]
    assert t2 == t0 and t0 != t1
    print("CHECK2_G1_POS_DOMINO_COMP: n=9, |E|=20, 10 covers, height=3, non-perm, domino & co-(P2 U P3) verified (OK)")
    print("CHECK3_G1_CYCLES: exact 4-cycle (all 4-pt/C4/Flipping OK) + |Aut|=2 + exact 2-cycle from rev(pi) (OK)")


def verify_higher_cycle(name: str, n: int, expected_m: int, es_str: str, expected_st: int, expected_len: int) -> None:
    edges = parse_edges(es_str)
    assert len(edges) == expected_m
    adj = build_adj(n, edges)
    assert is_connected(n, adj)
    pi = list(range(n))
    h = verify_poset_certificate(n, adj, pi)
    assert h == 3

    seq: list[list[int]] = []
    seen: dict[tuple[int, ...], int] = {}
    prev = pi
    cyc = None
    for t in range(1, 40):
        cur = lbfs_plus_checked(n, adj, prev)
        assert is_umbrella_free(n, adj, cur)
        assert verify_poset_certificate(n, adj, cur) == 3
        check_four_point_and_c4(n, adj, cur)
        check_flipping_lemma(n, adj, prev, cur)
        seq.append(cur)
        k = tuple(cur)
        if k in seen:
            cyc = (seen[k] + 1, t - (seen[k] + 1))  # 1-indexed from s1=LBFS+(pi)
            break
        seen[k] = t - 1
        prev = cur
    assert cyc == (expected_st, expected_len), f"{name}: got {cyc}, expected {(expected_st, expected_len)}"
    cyc_ords = seq[expected_st - 1 : expected_st - 1 + expected_len]
    assert len({tuple(o) for o in cyc_ords}) == expected_len
    assert lbfs_plus_checked(n, adj, cyc_ords[-1]) == cyc_ords[0]
    # Check pairwise non-automorphic against cyc_ords[0] AND all pairs (i, j)
    for i in range(expected_len):
        for j in range(i + 1, expected_len):
            assert not is_aut_map(n, adj, cyc_ords[i], cyc_ords[j]), f"{name}: pair ({i},{j}) is automorphic!"
    print(f"CHECK_{name}: n={n}, |E|={expected_m}, height=3, start=s{expected_st}, len={expected_len}, all {expected_len*(expected_len-1)//2} pairs non-automorphic (OK)")


def check_claim1_failure_on_g1() -> None:
    """Check 5: Exact trace showing Gao & Xu's Claim 1 breaks at t=3, Case 2 on G1."""
    n = 9
    adj = build_adj(n, parse_edges("0-1 0-3 0-4 1-2 1-5 2-3 2-4 2-5 2-6 3-4 3-5 3-6 3-8 4-5 4-7 5-7 5-8 6-7 6-8 7-8"))
    # Using cocomparability ordering pi = [0..8] and o_i = LBFS+^{i+1}(pi) (matches Thm 3.1: o0 = LBFS+(pi)):
    o0 = lbfs_plus_checked(n, adj, list(range(n)))  # [8,7,6,5,3,4,2,1,0]
    o1 = lbfs_plus_checked(n, adj, o0)              # [0,1,4,3,2,5,7,6,8]
    o2 = lbfs_plus_checked(n, adj, o1)              # [8,6,7,3,5,2,4,0,1]
    o3 = lbfs_plus_checked(n, adj, o2)              # [1,0,2,5,4,3,6,7,8]
    assert next(i for i in range(n) if o1[i] != o3[i]) == 0
    a1, b1 = o1[0], o3[0]
    assert (a1, b1) == (0, 1)
    a2 = next(w for w in o2[: o2.index(a1)] if a1 in adj[w] and b1 not in adj[w])
    b2 = next(w for w in o0[: o0.index(b1)] if b1 in adj[w] and a1 not in adj[w])
    assert (a2, b2) == (3, 5)
    # t=2 succeeds: o1 places a1=0 < b1=1 < a2=3 < b2=5
    assert o1.index(a1) < o1.index(b1) < o1.index(a2) < o1.index(b2)
    a3 = next(w for w in o2[: o2.index(a2)] if a2 in adj[w] and b2 not in adj[w])
    b3 = next(w for w in o0[: o0.index(b2)] if b2 in adj[w] and a2 not in adj[w])
    assert (a3, b3) == (6, 7)
    # t=3 hits Case 2: b2=5 <_1 b3=7 <_1 a3=6
    assert o1.index(b2) < o1.index(b3) < o1.index(a3)
    g1 = next(w for w in o1[: o1.index(a2)] if b3 in adj[w] and a3 not in adj[w])
    assert g1 == 4
    sub = sorted([g1, a2, b2, b3, a3])
    assert sub == [3, 4, 5, 6, 7]
    comp_edges = {(u, v) for u, v in itertools.combinations(sub, 2) if v not in adj[u]}
    # P_2 = a2-b3 = (3,7); P_3 = g1-a3-b2 = (4,6), (5,6)
    assert comp_edges == {(3, 7), (4, 6), (5, 6)}
    print("CHECK5_CLAIM1_FAILURE: t=3 Case 2 realized on {g1=4, a2=3, b2=5, b3=7, a3=6} inducing co-(P2 U P3) (OK)")


def main() -> None:
    check_charbit_calibration()
    check_g1_minimal()
    verify_higher_cycle(
        "G20_6",
        20,
        115,
        "0-1 0-2 0-3 0-4 0-8 0-10 0-12 0-13 0-14 1-2 1-3 1-4 1-8 1-9 1-10 1-12 1-14 "
        "2-3 2-4 2-6 2-9 2-11 2-12 2-13 2-14 3-4 3-6 3-9 3-13 4-5 4-7 4-8 4-12 4-13 "
        "5-6 5-7 5-8 5-9 5-10 5-11 5-12 5-13 5-14 5-15 5-19 6-7 6-8 6-9 6-10 6-11 6-12 6-13 6-14 6-16 6-17 6-18 6-19 "
        "7-8 7-9 7-10 7-11 7-12 7-13 7-14 7-15 8-9 8-10 8-11 8-12 8-13 8-14 8-16 8-19 "
        "9-10 9-11 9-12 9-13 9-14 9-15 9-16 9-18 10-11 10-12 10-13 10-14 10-15 "
        "11-12 11-13 11-14 11-15 11-17 11-18 12-13 12-14 12-17 12-18 12-19 13-14 13-16 13-17 13-18 "
        "14-15 14-16 14-17 14-18 15-16 15-17 15-18 15-19 16-17 16-18 16-19 17-18 17-19 18-19",
        4,
        6,
    )
    verify_higher_cycle(
        "G20_8",
        20,
        109,
        "0-1 0-2 0-3 0-4 0-5 0-6 0-7 0-8 0-9 0-10 0-11 1-2 1-3 1-4 1-5 1-6 1-7 1-9 1-14 "
        "2-3 2-4 2-5 2-8 2-9 2-10 2-12 2-13 3-4 3-5 3-10 3-13 4-5 4-8 4-13 4-14 5-8 5-9 5-11 5-14 "
        "6-7 6-8 6-9 6-10 6-11 6-12 6-13 6-14 6-17 7-8 7-9 7-10 7-11 7-12 7-13 7-14 7-15 7-16 7-18 "
        "8-9 8-10 8-11 8-12 8-13 8-14 8-15 8-17 8-19 9-10 9-11 9-12 9-13 9-14 9-17 9-18 "
        "10-11 10-12 10-13 10-14 10-18 10-19 11-12 11-13 11-14 11-17 11-18 11-19 "
        "12-13 12-14 12-15 12-16 12-17 12-19 13-14 13-15 13-16 13-17 14-16 14-18 14-19 "
        "15-16 15-17 15-18 15-19 16-17 16-18 16-19 17-18 17-19 18-19",
        6,
        8,
    )
    verify_higher_cycle(
        "G28_14",
        28,
        230,
        "0-1 0-2 0-3 0-4 0-5 0-6 0-7 0-8 0-10 0-11 0-13 0-14 0-18 0-19 "
        "1-2 1-3 1-4 1-5 1-6 1-7 1-8 1-10 1-11 1-14 1-15 1-16 1-19 1-20 1-21 "
        "2-3 2-4 2-5 2-6 2-7 2-8 2-9 2-10 2-11 2-17 2-18 2-20 2-21 "
        "3-4 3-5 3-6 3-7 3-8 3-10 3-11 3-13 3-16 3-17 3-19 "
        "4-5 4-6 4-7 4-8 4-11 4-12 4-13 4-16 4-17 5-6 5-7 5-8 5-10 5-11 5-12 5-13 5-18 5-19 5-21 "
        "6-7 6-8 6-9 6-14 6-16 6-17 6-19 6-20 7-8 7-9 7-13 7-14 7-15 7-17 7-19 7-20 "
        "8-10 8-14 8-15 8-16 8-18 8-19 8-20 8-21 9-10 9-11 9-12 9-13 9-14 9-15 9-16 9-17 9-18 9-19 9-20 9-21 9-22 9-23 9-27 "
        "10-11 10-12 10-13 10-14 10-15 10-16 10-17 10-18 10-19 10-20 10-21 10-24 10-25 "
        "11-12 11-13 11-14 11-15 11-16 11-17 11-18 11-19 11-20 11-21 11-23 11-26 "
        "12-13 12-14 12-15 12-16 12-17 12-18 12-19 12-20 12-21 12-23 12-24 12-27 "
        "13-14 13-15 13-16 13-17 13-18 13-19 13-20 13-21 13-22 13-23 13-26 "
        "14-15 14-16 14-17 14-18 14-19 14-20 14-21 14-22 14-23 14-25 14-26 14-27 "
        "15-16 15-17 15-18 15-19 15-20 15-21 15-22 15-24 15-26 16-17 16-18 16-19 16-20 16-21 16-22 16-25 16-27 "
        "17-18 17-19 17-20 17-21 17-22 17-23 17-24 17-25 17-26 18-19 18-20 18-21 18-25 18-26 "
        "19-20 19-21 19-22 19-25 19-26 19-27 20-21 20-24 20-26 21-22 21-24 21-26 21-27 "
        "22-23 22-24 22-25 22-26 22-27 23-24 23-25 23-26 23-27 24-25 24-26 24-27 25-26 25-27 26-27",
        3,
        14,
    )
    check_claim1_failure_on_g1()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
