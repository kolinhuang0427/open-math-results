import ast
import signal
import sys


def ast_self_audit():
    open_calls = 0
    with open(__file__, "r", encoding="utf-8") as fh:
        open_calls += 1
        src = fh.read()
    tree = ast.parse(src)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_calls = {
        "eval", "exec", "compile", "__import__", "input",
        "pow", "bytes", "bytearray", "chr", "ord",
    }
    floor_div_count = 0
    open_count = 0
    alarm_30_found = False
    forbidden_names = {"float", "complex", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("import alias forbidden")
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex", "bytes"}:
                raise AssertionError("forbidden constant type")
        if isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, (ast.Div, ast.Pow)):
                raise AssertionError("forbidden binop")
            if isinstance(node.op, ast.FloorDiv):
                floor_div_count += 1
        if isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("sys.argv forbidden")
        if isinstance(node, ast.Call):
            if (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and type(node.args[0].value) is int
                and node.args[0].value == 30
            ):
                alarm_30_found = True
            if isinstance(node.func, ast.Name):
                if node.func.id in forbidden_calls:
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_count += 1
                    if not (
                        len(node.args) >= 1
                        and isinstance(node.args[0], ast.Name)
                        and node.args[0].id == "__file__"
                    ):
                        raise AssertionError("open must read __file__")
    assert alarm_30_found, "signal.alarm(30) required"
    assert floor_div_count == 0, "floor division forbidden"
    assert open_count == 1 and open_calls == 1, "expected exactly 1 open(__file__)"
    node_count = sum(1 for _ in ast.walk(tree))
    return node_count, floor_div_count


def make_adj(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def norm_edge(u, v):
    return (u, v) if u < v else (v, u)


def norm_edges(edges):
    return tuple(sorted(norm_edge(u, v) for u, v in edges))


def combinations(items, k):
    if k == 0:
        yield ()
        return
    n = len(items)
    if k > n:
        return
    idx = list(range(k))
    while True:
        yield tuple(items[i] for i in idx)
        for pos in range(k - 1, -1, -1):
            if idx[pos] != pos + n - k:
                break
        else:
            return
        idx[pos] += 1
        for j in range(pos + 1, k):
            idx[j] = idx[j - 1] + 1


def permutations(items):
    n = len(items)
    arr = list(items)
    c = [0] * n
    yield tuple(arr)
    i = 0
    while i < n:
        if c[i] < i:
            if (i & 1) == 0:
                arr[0], arr[i] = arr[i], arr[0]
            else:
                arr[c[i]], arr[i] = arr[i], arr[c[i]]
            yield tuple(arr)
            c[i] += 1
            i = 0
        else:
            c[i] = 0
            i += 1


def has_short_cycle(n, adj, limit):
    # Checks whether any simple cycle of length 3..limit-1 exists.
    for start in range(n):
        stack = [(start, 1 << start, 1)]
        while stack:
            u, mask, length = stack.pop()
            nbrs = adj[u]
            while nbrs:
                lsb = nbrs & -nbrs
                w = lsb.bit_length() - 1
                nbrs ^= lsb
                if w < start:
                    continue
                if w == start:
                    if length >= 3 and length < limit:
                        return True
                elif (mask & lsb) == 0 and length + 1 < limit:
                    stack.append((w, mask | lsb, length + 1))
    return False


def cycles_of_length_dfs(n, adj, target):
    # Returns list of (vertex_mask, frozenset_of_edges) for simple cycles of length target.
    found = set()
    for start in range(n):
        stack = [(start, 1 << start, [start])]
        while stack:
            u, mask, path = stack.pop()
            length = len(path)
            if length == target:
                if ((adj[u] >> start) & 1) == 1 and path[1] < u:
                    es = frozenset(
                        norm_edge(path[i], path[(i + 1) % target])
                        for i in range(target)
                    )
                    found.add((mask, es))
                continue
            nbrs = adj[u]
            while nbrs:
                lsb = nbrs & -nbrs
                w = lsb.bit_length() - 1
                nbrs ^= lsb
                if w > start and (mask & lsb) == 0:
                    stack.append((w, mask | lsb, path + [w]))
    return list(found)


def cycles_of_length_perm(n, adj, target):
    # Independent permutation-based enumeration for cross-checking.
    found = set()
    verts = list(range(n))
    for comb in combinations(verts, target):
        v0 = comb[0]
        for perm in permutations(comb[1:]):
            if perm[0] >= perm[-1]:
                continue
            seq = (v0,) + perm
            ok = True
            for i in range(target):
                if ((adj[seq[i]] >> seq[(i + 1) % target]) & 1) == 0:
                    ok = False
                    break
            if ok:
                mask = 0
                for v in seq:
                    mask |= 1 << v
                es = frozenset(
                    norm_edge(seq[i], seq[(i + 1) % target])
                    for i in range(target)
                )
                found.add((mask, es))
    return list(found)


def eval_ev_cv(n, adj, cycles, e, v):
    x, y = e
    ev = adj[v].bit_count() - ((adj[v] >> x) & 1) - ((adj[v] >> y) & 1)
    vbit = 1 << v
    cv = 0
    for mask, es in cycles:
        if (mask & vbit) == 0 and e in es:
            cv += 1
    return ev, cv


def check_lemma15(n, edges, use_perm=False):
    es = norm_edges(edges)
    adj = make_adj(n, es)
    target = n - 2
    if target < 3:
        return False, None
    if has_short_cycle(n, adj, target):
        return False, None
    if use_perm:
        for L in range(3, target):
            if cycles_of_length_perm(n, adj, L):
                return False, None
        cycles = cycles_of_length_perm(n, adj, target)
    else:
        cycles = cycles_of_length_dfs(n, adj, target)
    if not cycles:
        return False, None
    pairs = set()
    for e in es:
        x, y = e
        for v in range(n):
            if v == x or v == y:
                continue
            ev, cv = eval_ev_cv(n, adj, cycles, e, v)
            if ((ev ^ cv) & 1) != 0:
                return False, (e, v, ev, cv)
            pairs.add((ev, cv))
    return True, (len(cycles), sorted(pairs))


def are_isomorphic(n, e1, e2):
    if len(e1) != len(e2):
        return False
    a1 = make_adj(n, e1)
    a2 = make_adj(n, e2)
    d1 = [a1[i].bit_count() for i in range(n)]
    d2 = [a2[i].bit_count() for i in range(n)]
    if sorted(d1) != sorted(d2):
        return False
    by_deg = {}
    for j in range(n):
        by_deg.setdefault(d2[j], []).append(j)
    mp = [-1] * n
    used = [False] * n

    def bt(i):
        if i == n:
            return True
        for j in by_deg[d1[i]]:
            if used[j]:
                continue
            ok = True
            for k in range(i):
                if ((a1[i] >> k) & 1) != ((a2[j] >> mp[k]) & 1):
                    ok = False
                    break
            if ok:
                mp[i] = j
                used[j] = True
                if bt(i + 1):
                    return True
                used[j] = False
                mp[i] = -1
        return False

    return bt(0)


def enum_supergraphs_exact(n):
    c_edges = [norm_edge(i, (i + 1) % (n - 2)) for i in range(n - 2)]
    cset = set(c_edges)
    rem = [
        (u, v) for u in range(n) for v in range(u + 1, n)
        if (u, v) not in cset
    ]
    total = 0
    found = []
    for mask in range(1 << len(rem)):
        total += 1
        ex = [rem[i] for i in range(len(rem)) if ((mask >> i) & 1) == 1]
        es = norm_edges(c_edges + ex)
        ok, info = check_lemma15(n, es, use_perm=False)
        if ok:
            if not any(are_isomorphic(n, es, f[0]) for f in found):
                found.append((es, info))
    return total, found


def enum_claim_ab_candidates(n):
    c_edges = [norm_edge(i, (i + 1) % (n - 2)) for i in range(n - 2)]
    a, b = n - 2, n - 1
    nbr_opts = [None] + list(range(n - 2))
    total = 0
    found = []
    for na in nbr_opts:
        for nb in nbr_opts:
            for ab in (False, True):
                ex = []
                if na is not None:
                    ex.append(norm_edge(na, a))
                if nb is not None:
                    ex.append(norm_edge(nb, b))
                if ab:
                    ex.append(norm_edge(a, b))
                es = norm_edges(c_edges + ex)
                total += 1
                ok, info = check_lemma15(n, es, use_perm=False)
                if ok:
                    found.append((es, info))
    return total, found


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def seg_cross(p1, p2, p3, p4):
    d1 = orient(p3, p4, p1)
    d2 = orient(p3, p4, p2)
    d3 = orient(p1, p2, p3)
    d4 = orient(p1, p2, p4)
    return (d1 * d2 < 0) and (d3 * d4 < 0)


def pt_in_poly_exact(pt, poly):
    # Exact integer horizontal ray-casting to +infinity (no division).
    px, py = pt
    cnt = 0
    m = len(poly)
    for i in range(m):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % m]
        if (y1 > py) != (y2 > py):
            det = (x1 - px) * (y2 - y1) + (py - y1) * (x2 - x1)
            if y2 > y1:
                if det > 0:
                    cnt ^= 1
            else:
                if det < 0:
                    cnt ^= 1
    return cnt


def phi_chi_exact(n, edges, pts):
    # Verify general position: distinct y-coordinates and no collinear triple.
    for i in range(n):
        for j in range(i + 1, n):
            assert pts[i][1] != pts[j][1], "shared y-coordinate"
            for k in range(j + 1, n):
                assert orient(pts[i], pts[j], pts[k]) != 0, "collinear triple"
    es = norm_edges(edges)
    adj = make_adj(n, es)
    chi = 0
    for i in range(len(es)):
        a, b = es[i]
        for j in range(i + 1, len(es)):
            c, d = es[j]
            if len({a, b, c, d}) == 4:
                if seg_cross(pts[a], pts[b], pts[c], pts[d]):
                    chi += 1
    phi = 0
    verts = list(range(n))
    for L in range(3, n + 1):
        for comb in combinations(verts, L):
            v0 = comb[0]
            for perm in permutations(comb[1:]):
                if perm[0] >= perm[-1]:
                    continue
                seq = (v0,) + perm
                ok = True
                for i in range(L):
                    if ((adj[seq[i]] >> seq[(i + 1) % L]) & 1) == 0:
                        ok = False
                        break
                if ok:
                    poly = [pts[u] for u in seq]
                    seen = set()
                    in_seq = set(seq)
                    for u in range(n):
                        if u not in in_seq:
                            seen.add(pt_in_poly_exact(pts[u], poly))
                    if len(seen) == 2:
                        phi += 1
    return phi, chi


def main():
    signal.alarm(30)
    node_count, floor_div_count = ast_self_audit()

    # 1. Exhaustive enumeration for n=5 (128 graphs) and n=6 (2048 graphs).
    t5, f5 = enum_supergraphs_exact(5)
    t6, f6 = enum_supergraphs_exact(6)
    assert t5 == 128 and len(f5) == 4, (t5, len(f5))
    assert t6 == 2048 and len(f6) == 2, (t6, len(f6))

    # 2. Candidate enumeration for n=7, 8, 9 (under Claims A and B).
    t7, f7 = enum_claim_ab_candidates(7)
    t8, f8 = enum_claim_ab_candidates(8)
    t9, f9 = enum_claim_ab_candidates(9)
    assert t7 == 72 and len(f7) == 0, (t7, len(f7))
    assert t8 == 98 and len(f8) == 0, (t8, len(f8))
    assert t9 == 128 and len(f9) == 0, (t9, len(f9))

    # 3. Canonical six graphs: verify both DFS and independent perm enumerations,
    #    match exhaustive sets, and verify exact straight-line (phi, chi).
    six = [
        ("K3_U_K2", 5, [(0, 1), (1, 2), (0, 2), (3, 4)],
         1, [(0, 0), (1, 1), (2, 0)],
         [(0, 1), (100, 4), (50, 101), (200, 17), (300, 52)], 0, 0),
        ("K1_U_K4", 5, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
         4, [(0, 2), (1, 1)],
         [(0, 1), (100, 4), (50, 101), (51, 32), (200, 53)], 1, 0),
        ("K1_1_3", 5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)],
         3, [(0, 2), (1, 1), (2, 0)],
         [(0, 1), (100, 4), (50, 21), (51, 52), (52, 93)], 1, 0),
        ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)],
         10, [(2, 2)],
         [(100, 0), (31, 95), (-81, 59), (-80, -59), (32, -94)], 0, 5),
        ("K1_U_K2_3", 6, [(i, j) for i in (0, 1) for j in (2, 3, 4)],
         3, [(0, 2), (1, 1), (2, 0)],
         [(0, 1), (100, 4), (50, 21), (51, 52), (52, 93), (200, 55)], 1, 0),
        ("K3_3", 6, [(i, j) for i in (0, 1, 2) for j in (3, 4, 5)],
         9, [(2, 2)],
         [(100, 0), (-50, 88), (-49, -86), (50, 87), (-100, 1), (51, -85)], 0, 3),
    ]

    for name, n, edges, exp_nc, exp_pairs, pts, exp_phi, exp_chi in six:
        ok_d, info_d = check_lemma15(n, edges, use_perm=False)
        ok_p, info_p = check_lemma15(n, edges, use_perm=True)
        assert ok_d and ok_p, name
        assert info_d == info_p == (exp_nc, exp_pairs), (name, info_d, info_p)
        pool = f5 if n == 5 else f6
        assert any(are_isomorphic(n, norm_edges(edges), g[0]) for g in pool), name
        phi, chi = phi_chi_exact(n, edges, pts)
        assert (phi, chi) == (exp_phi, exp_chi), (name, phi, chi)

    # Check exact convexity of K5 pentagon and K3,3 alternating hexagon.
    k5_pts = six[3][5]
    for i in range(5):
        assert orient(k5_pts[i], k5_pts[(i + 1) % 5], k5_pts[(i + 2) % 5]) > 0
    k33_pts = six[5][5]
    k33_cyc = [k33_pts[0], k33_pts[3], k33_pts[1], k33_pts[4], k33_pts[2], k33_pts[5]]
    for i in range(6):
        assert orient(k33_cyc[i], k33_cyc[(i + 1) % 6], k33_cyc[(i + 2) % 6]) > 0

    # 4. Exact witnesses cited in PROOF.md (Cases 5a, 6a, 6b, 7.3) & negative controls.
    witnesses = [
        ("n5_5a_db1", 5, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 3), (2, 3), (0, 4)], (1, 2), 4, (1, 2)),
        ("n6_6a_3", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 4), (0, 5)], (1, 2), 5, (1, 2)),
        ("n6_6a_4", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 4), (1, 5)], (2, 3), 5, (1, 2)),
        ("n6_6a_5", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 4), (0, 5), (2, 5)], (0, 1), 5, (1, 2)),
        ("n6_6a_6", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 4), (1, 5), (3, 5)], (0, 1), 5, (1, 2)),
        ("n6_6b_7", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (4, 5)], (0, 1), 2, (1, 0)),
        ("n6_6b_8", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (4, 5)], (0, 1), 2, (1, 0)),
        ("n6_6b_9", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (1, 5), (4, 5)], (4, 5), 2, (2, 1)),
        ("n6_6b_10", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 5), (4, 5)], (1, 2), 3, (1, 0)),
        ("n6_6b_11", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 4), (4, 5)], (0, 1), 5, (1, 2)),
        ("n6_6b_12", 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 4), (1, 5), (4, 5)], (0, 1), 3, (1, 2)),
        ("n7_73", 7, [(i, (i + 1) % 5) for i in range(5)] + [(0, 5), (5, 6), (6, 2)], (2, 3), 4, (1, 0)),
        ("n8_73", 8, [(i, (i + 1) % 6) for i in range(6)] + [(0, 6), (6, 7), (7, 3)], (0, 1), 3, (3, 0)),
    ]
    for wname, n, edges, e, v, exp_pair in witnesses:
        es = norm_edges(edges)
        adj = make_adj(n, es)
        assert not has_short_cycle(n, adj, n - 2), wname
        cycs = cycles_of_length_dfs(n, adj, n - 2)
        got = eval_ev_cv(n, adj, cycs, norm_edge(e[0], e[1]), v)
        assert got == exp_pair, (wname, got, exp_pair)
        assert ((got[0] ^ got[1]) & 1) == 1, wname

    # Negative controls: fail Lemma 15 cleanly.
    neg_controls = [
        ("K1_U_K4_minus_e", 5, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]),
        ("K5_minus_e", 5, [(i, j) for i in range(5) for j in range(i + 1, 5) if (i, j) != (3, 4)]),
        ("C5_U_2K1", 7, [(i, (i + 1) % 5) for i in range(5)]),
        ("C6_U_2K1", 8, [(i, (i + 1) % 6) for i in range(6)]),
        ("n7_case73", 7, [(i, (i + 1) % 5) for i in range(5)] + [(0, 5), (5, 6), (6, 2)]),
        ("n8_case73", 8, [(i, (i + 1) % 6) for i in range(6)] + [(0, 6), (6, 7), (7, 3)]),
    ]
    for nname, n, edges in neg_controls:
        ok, info = check_lemma15(n, edges, use_perm=False)
        assert not ok and info is not None, (nname, ok, info)

    print("AST_NODES=" + str(node_count) + " FLOOR_DIV=" + str(floor_div_count))
    print("EXHAUSTIVE n5=" + str(t5) + "->4 n6=" + str(t6) + "->2")
    print("CLAIM_AB n7=" + str(t7) + "->0 n8=" + str(t8) + "->0 n9=" + str(t9) + "->0")
    print("SIX_GRAPHS_VERIFIED=6/6 DRAW_PARITY=0,1,1,1,1,1")
    print("WITNESSES=" + str(len(witnesses)) + "/" + str(len(witnesses)))
    print("NEG_CONTROLS=" + str(len(neg_controls)) + "/" + str(len(neg_controls)))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
