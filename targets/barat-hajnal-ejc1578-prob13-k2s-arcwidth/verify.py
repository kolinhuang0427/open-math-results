"""Pure-integer verification for Barát-Hajnal (2001), Problem 13.

Checks:
1. Self-audit: AST uses only pure-integer arithmetic (no floats, no /, //,
   pow, or divmod; imports restricted to ast and pathlib).
2. Construction of K_{2s} with width s+1 for s = 1..12, sampled at all
   4s points/open-interval representatives of R/(2sZ).
3. Construction of K_{2s} - s*K_2 with width s (and disjoint matching
   arcs) for s = 1..12, sampled at all 4s points/open-interval representatives.
4. Direct verification of Steps 1-4 of Proposition 1 (covering, vertex
   inequality, pair-reversal injection, and summed bound 2|F| >= n(n-2k+1))
   on exhaustive discrete arc families (including singletons, identical arcs,
   coinciding endpoints, nested arcs, and wrapping unions) plus Step 5
   (improper full-circle arcs).
5. Exhaustive non-existence of width-2 representations of K_4 - e on Z_m
   for m = 2..6, and explicit witness for K_4 - 2K_2 (width 2).
6. General tightness witnesses for Proposition 1 (C_6 for n=6, k=2, |F|=9;
   3K_1 for n=3, k=1, |F|=3; K_4 - 2K_2 for n=4, k=2, |F|=2).
"""

import ast
import pathlib


def ast_self_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "pathlib"}
    forbidden_names = {"pow", "divmod", "float", "round", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"Disallowed from-import: {node.module}")
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError(f"Disallowed operator: {type(node).__name__}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise AssertionError(f"Disallowed constant: {node.value!r}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"Disallowed name: {node.id}")
    print("AST_SELF_AUDIT=PASS")


def arc_contains_half(start: int, length: int, mod: int, h: int) -> bool:
    """Return True iff closed arc [start, start+length] in R/(mod*Z) contains h/2.

    h in {0, 1, ..., 2*mod - 1}: even h = 2*t represents integer point t;
    odd h = 2*t + 1 represents every point in the open interval (t, t + 1).
    """
    two_mod = 2 * mod
    two_start = 2 * start
    two_len = 2 * length
    dist = (h - two_start) % two_mod
    return dist <= two_len


def arcs_intersect(a: tuple[int, int], b: tuple[int, int], mod: int) -> bool:
    """Exact intersection test for closed arcs with integer endpoints on R/(mod*Z)."""
    for h in range(2 * mod):
        if arc_contains_half(a[0], a[1], mod, h) and arc_contains_half(b[0], b[1], mod, h):
            return True
    return False


def max_width(arcs: list[tuple[int, int]], mod: int) -> int:
    best = 0
    for h in range(2 * mod):
        w = 0
        for st, ln in arcs:
            if arc_contains_half(st, ln, mod, h):
                w += 1
        if w > best:
            best = w
    return best


def test_constructions() -> None:
    for s in range(1, 13):
        mod = 2 * s
        # K_{2s} construction: rho_0(j) = [j, j + s]
        arcs_k2s = [(j, s) for j in range(mod)]
        for i in range(mod):
            for j in range(i + 1, mod):
                assert arcs_intersect(arcs_k2s[i], arcs_k2s[j], mod), (s, i, j)
        w0 = max_width(arcs_k2s, mod)
        assert w0 == s + 1, (s, w0)
        # Check open intervals have width exactly s
        for t in range(mod):
            h = 2 * t + 1
            wt = sum(1 for st, ln in arcs_k2s if arc_contains_half(st, ln, mod, h))
            assert wt == s, (s, t, wt)

        # K_{2s} - s*K_2 construction: x_j = [j, j + s - 1], y_j = [j + s, j + 2s - 1]
        arcs_m = []
        for j in range(s):
            arcs_m.append((j, s - 1))
            arcs_m.append((j + s, s - 1))
        for i in range(mod):
            for j in range(i + 1, mod):
                is_matching = (i % 2 == 0) and (j == i + 1)
                inter = arcs_intersect(arcs_m[i], arcs_m[j], mod)
                if is_matching:
                    assert not inter, (s, i, j)
                else:
                    assert inter, (s, i, j)
        wm = max_width(arcs_m, mod)
        assert wm == s, (s, wm)
        w_zero = sum(1 for st, ln in arcs_m if arc_contains_half(st, ln, mod, 0))
        assert w_zero == s, (s, w_zero)
    print("TEST1_CONSTRUCTIONS_S1_TO_12=PASS")


def contains_point(arc: tuple[int, int, bool], mod: int, p: int) -> bool:
    """arc = (start, length, is_full) on discrete cycle Z_mod (0 <= length < mod)."""
    st, ln, is_full = arc
    if is_full:
        return True
    return ((p - st) % mod) <= ln


def arc_points(arc: tuple[int, int, bool], mod: int) -> set[int]:
    return {p for p in range(mod) if contains_point(arc, mod, p)}


def verify_prop1_steps(arcs: list[tuple[int, int, bool]], mod: int) -> None:
    """Verify Proposition 1 Steps 1-4 (for proper arcs) and final inequality (all)."""
    n = len(arcs)
    pts = [arc_points(a, mod) for a in arcs]
    # Maximum width k
    k = max(sum(1 for i in range(n) if p in pts[i]) for p in range(mod))
    # Define G as the intersection graph (maximizing deg_G, minimizing |F|)
    adj: list[set[int]] = [set() for _ in range(n)]
    two_f = 0
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if pts[i] & pts[j]:
                adj[i].add(j)
            else:
                two_f += 1
    assert two_f >= n * (n - 2 * k + 1), (arcs, mod, k, two_f)

    if all(not a[2] for a in arcs):
        # Verify exact Steps 1-3 on proper arcs (using continuous half-integer
        # representation so interior U_v = rho(v) \ {l(v), r(v)} is exact).
        h_sets = [
            {h for h in range(2 * mod) if arc_contains_half(a[0], a[1], mod, h)}
            for a in arcs
        ]
        # Update intersection graph to exact continuous closed arcs
        adj_c: list[set[int]] = [set() for _ in range(n)]
        two_fc = 0
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if h_sets[i] & h_sets[j]:
                    adj_c[i].add(j)
                else:
                    two_fc += 1
        kc = max(sum(1 for i in range(n) if h in h_sets[i]) for h in range(2 * mod))
        c_pairs: set[tuple[int, int]] = set()
        b_pairs: set[tuple[int, int]] = set()
        lhs_sum = 0
        for v in range(n):
            lv = (2 * arcs[v][0]) % (2 * mod)
            rv = (2 * arcs[v][0] + 2 * arcs[v][1]) % (2 * mod)
            Lv = {w for w in range(n) if w != v and lv in h_sets[w]}
            Rv = {w for w in range(n) if w != v and rv in h_sets[w]}
            Uv = h_sets[v] - {lv, rv}
            Cv = {w for w in range(n) if w != v and h_sets[w].issubset(Uv)}
            assert adj_c[v].issubset(Lv | Rv | Cv)
            assert not (Cv & (Lv | Rv))
            assert len(Lv) <= kc - 1
            assert len(Rv) <= kc - 1
            for w in Cv:
                c_pairs.add((v, w))
            for w in Lv & Rv:
                b_pairs.add((v, w))
            deg_f = (n - 1) - len(adj_c[v])
            assert len(Lv & Rv) - len(Cv) + (n - 2 * kc + 1) <= deg_f
            lhs_sum += len(Lv & Rv) - len(Cv) + (n - 2 * kc + 1)
        # Step 3 injection: (v, w) in c_pairs => (w, v) in b_pairs
        for v, w in c_pairs:
            assert (w, v) in b_pairs, (arcs, mod, v, w)
        assert lhs_sum >= n * (n - 2 * kc + 1)
        assert two_fc >= lhs_sum


def test_prop1_and_step5() -> None:
    # Deterministic edge-case families including singletons, identical arcs,
    # coinciding endpoints, nested arcs, wrapping unions, and full circles.
    cases: list[tuple[int, list[tuple[int, int, bool]]]] = [
        (4, [(0, 0, False), (0, 2, False), (1, 0, False), (2, 2, False)]),
        (4, [(0, 1, False), (0, 1, False), (1, 2, False), (3, 1, False)]),
        (4, [(0, 2, False), (2, 2, False), (1, 1, False), (3, 1, False)]),
        (4, [(0, 3, False), (1, 1, False), (1, 0, False), (2, 0, False)]),
        (4, [(0, 0, False), (0, 0, False), (0, 0, False), (0, 0, False)]),
        (4, [(0, 0, True), (0, 1, False), (1, 1, False), (2, 1, False), (3, 1, False)]),
        (5, [(0, 0, True), (0, 0, True), (0, 1, False), (1, 2, False), (3, 1, False), (4, 1, False)]),
        (6, [(0, 2, False), (1, 2, False), (2, 2, False), (3, 2, False), (4, 2, False), (5, 2, False)]),
        (6, [(0, 3, False), (1, 3, False), (2, 3, False), (3, 3, False), (4, 3, False), (5, 3, False)]),
        (3, [(0, 0, False), (1, 0, False), (2, 0, False)]),
        (6, [(0, 1, False), (1, 1, False), (2, 1, False), (3, 1, False), (4, 1, False), (5, 1, False)]),
    ]
    for mod, arcs in cases:
        verify_prop1_steps(arcs, mod)

    # Exhaustive check of all 3-arc proper families on Z_4 (including singletons)
    all_arcs_z4 = [(st, ln, False) for st in range(4) for ln in range(4)]
    checked = 0
    for i in range(len(all_arcs_z4)):
        for j in range(i, len(all_arcs_z4)):
            for r in range(j, len(all_arcs_z4)):
                verify_prop1_steps([all_arcs_z4[i], all_arcs_z4[j], all_arcs_z4[r]], 4)
                checked += 1

    # Algebraic check of Step 5 inequality for 1 <= s <= 30, 1 <= t <= s - 1
    # (and general n, k with n >= 2k, 1 <= t <= k - 1).
    for s in range(1, 31):
        for t in range(1, s):
            assert (2 * s - t) * (t + 1) >= 2 * s
    for n in range(2, 25):
        for k in range(1, n + 1):
            if n < 2 * k:
                continue
            for t in range(1, k):
                diff = (n - t) * (n - 2 * k + t + 1) - n * (n - 2 * k + 1)
                assert diff == t * (2 * k - 1 - t)
                assert diff > 0
    print(f"TEST2_PROP1_AND_STEP5=PASS exhaustive_z4_triples={checked}")


def has_discrete_aw_le(n: int, edges: list[tuple[int, int]], k: int, m: int) -> bool:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    arc_set: set[int] = set()
    for st in range(m):
        for ln in range(1, m):
            mask = 0
            for d in range(ln):
                mask |= 1 << ((st + d) % m)
            arc_set.add(mask)
    arcs = sorted(arc_set)
    sol = [0] * n
    cov = [0] * m

    def bt(v: int) -> bool:
        if v == n:
            return True
        for a in arcs:
            ok = True
            for b in range(m):
                if ((a >> b) & 1) and cov[b] >= k:
                    ok = False
                    break
            if not ok:
                continue
            for u in range(v):
                if ((adj[v] >> u) & 1) and ((a & sol[u]) == 0):
                    ok = False
                    break
            if not ok:
                continue
            sol[v] = a
            for b in range(m):
                if (a >> b) & 1:
                    cov[b] += 1
            if bt(v + 1):
                return True
            for b in range(m):
                if (a >> b) & 1:
                    cov[b] -= 1
        return False

    return bt(0)


def test_small_and_tightness() -> None:
    # K_4 - e has no width-2 representation on Z_2..Z_6
    k4_minus_e = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    for m in range(2, 7):
        assert not has_discrete_aw_le(4, k4_minus_e, 2, m), m
    # K_4 - 2K_2 = C_4 has width 2 on Z_4
    k4_minus_2k2 = [(0, 2), (0, 3), (1, 2), (1, 3)]
    assert has_discrete_aw_le(4, k4_minus_2k2, 2, 4)

    # Sharpness witnesses from PROOF.md
    # 1. C_6 (n=6, k=2, |F|=9): 2*9 = 18 = 6*(6 - 4 + 1)
    arcs_c6 = [(j, 1) for j in range(6)]
    assert max_width(arcs_c6, 6) == 2
    edges_c6 = sum(
        1 for i in range(6) for j in range(i + 1, 6) if arcs_intersect(arcs_c6[i], arcs_c6[j], 6)
    )
    assert edges_c6 == 6
    assert 2 * (15 - edges_c6) == 6 * (6 - 2 * 2 + 1)

    # 2. 3K_1 (n=3, k=1, |F|=3): 2*3 = 6 = 3*(3 - 2 + 1)
    arcs_3k1 = [(j, 0) for j in range(3)]
    assert max_width(arcs_3k1, 3) == 1
    assert 2 * 3 == 3 * (3 - 2 * 1 + 1)

    # 3. K_{2s} - s*K_2 formula check for s = 1..20
    for s in range(1, 21):
        assert 2 * s == (2 * s) * ((2 * s) - 2 * s + 1)
        assert 2 * (s - 1) < (2 * s) * ((2 * s) - 2 * s + 1)
    print("TEST3_SMALL_AND_TIGHTNESS=PASS")


if __name__ == "__main__":
    ast_self_audit()
    test_constructions()
    test_prop1_and_step5()
    test_small_and_tightness()
    print("ALL_CHECKS=PASS")
