"""Exact pure-integer verifier for Axenovich-Martin (E-JC 15, 2008, #R12) Section 6:
{n : exists G with |V(G)| = n and G -> Lambda} = {4, 5} U {n >= 7}, where Lambda = P_3 + K_1.

Pure integer arithmetic only (no float, complex, Decimal, Fraction, /, //, **, pow).
"""

import ast
import itertools
from pathlib import Path


def ast_self_audit() -> None:
    """Verify this script uses only pure integer arithmetic and allowed stdlib imports."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed_imports:
                raise AssertionError(f"Disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"Disallowed numeric literal: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Disallowed operator: {type(node.op).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError(f"Disallowed identifier: {node.id}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_names:
                raise AssertionError(f"Disallowed call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in banned_names:
                raise AssertionError(f"Disallowed attr call: {node.func.attr}")


def is_induced_lambda(adj: list[int], a: int, b: int, c: int, d: int) -> bool:
    """Check whether {a, b, c, d} induces Lambda = P_3 + K_1 (2 edges, degrees 0,1,1,2)."""
    ab = (adj[a] >> b) & 1
    ac = (adj[a] >> c) & 1
    ad = (adj[a] >> d) & 1
    bc = (adj[b] >> c) & 1
    bd = (adj[b] >> d) & 1
    cd = (adj[c] >> d) & 1
    if ab + ac + ad + bc + bd + cd != 2:
        return False
    da = ab + ac + ad
    db = ab + bc + bd
    dc = ac + bc + cd
    dd = ad + bd + cd
    return da == 2 or db == 2 or dc == 2 or dd == 2


def is_induced_paw(adj: list[int], a: int, b: int, c: int, d: int) -> bool:
    """Check whether {a, b, c, d} induces complement of Lambda = paw (4 edges, degrees 1,2,2,3)."""
    ab = (adj[a] >> b) & 1
    ac = (adj[a] >> c) & 1
    ad = (adj[a] >> d) & 1
    bc = (adj[b] >> c) & 1
    bd = (adj[b] >> d) & 1
    cd = (adj[c] >> d) & 1
    if ab + ac + ad + bc + bd + cd != 4:
        return False
    da = ab + ac + ad
    db = ab + bc + bd
    dc = ac + bc + cd
    dd = ad + bd + cd
    return da == 3 or db == 3 or dc == 3 or dd == 3


def verify_avoiding_coloring(n: int, adj: list[int], col: list[int], target: str = "lambda") -> bool:
    """Verify col is a surjective 4-coloring with zero rainbow induced copies of target."""
    if len(col) != n:
        return False
    used = 0
    for c in col:
        if c < 0 or c > 3:
            return False
        used |= 1 << c
    if used != 15:
        return False
    checker = is_induced_lambda if target == "lambda" else is_induced_paw
    for a, b, c, d in itertools.combinations(range(n), 4):
        if (1 << col[a]) | (1 << col[b]) | (1 << col[c]) | (1 << col[d]) == 15:
            if checker(adj, a, b, c, d):
                return False
    return True


def is_triangle_free(n: int, adj: list[int]) -> bool:
    for u in range(n):
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and (adj[u] & adj[v]):
                return False
    return True


def find_triangle(n: int, adj: list[int]) -> tuple[int, int, int] | None:
    for u in range(n):
        for v in range(u + 1, n):
            if (adj[u] >> v) & 1:
                common = adj[u] & adj[v]
                if common:
                    w = (common & -common).bit_length() - 1
                    return (u, v, w)
    return None


def find_bipartition(n: int, adj: list[int]) -> tuple[list[int], list[int]] | None:
    side = [-1] * n
    for start in range(n):
        if side[start] != -1:
            continue
        side[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            su = side[u]
            nb = adj[u]
            while nb:
                lsb = nb & -nb
                v = lsb.bit_length() - 1
                nb ^= lsb
                if side[v] == -1:
                    side[v] = 1 - su
                    stack.append(v)
                elif side[v] == su:
                    return None
    part_a = [v for v in range(n) if side[v] == 0]
    part_b = [v for v in range(n) if side[v] == 1]
    return part_a, part_b


def find_c5_in_6(adj: list[int]) -> tuple[list[int], int] | None:
    """Find a 5-cycle (v0, v1, v2, v3, v4) and remaining vertex x in a triangle-free 6-vertex graph."""
    for x in range(6):
        rem = [v for v in range(6) if v != x]
        v0 = rem[0]
        for perm in itertools.permutations(rem[1:]):
            cyc = [v0, perm[0], perm[1], perm[2], perm[3]]
            ok = True
            for i in range(5):
                u = cyc[i]
                v = cyc[i + 1] if i < 4 else cyc[0]
                if not ((adj[u] >> v) & 1):
                    ok = False
                    break
            if ok:
                return cyc, x
    return None


def theorem1_coloring_n6(adj: list[int]) -> list[int]:
    """Constructive rainbow-Lambda-free surjective 4-coloring from Theorem 1 for any 6-vertex graph."""
    n = 6
    tri = find_triangle(n, adj)
    if tri is not None:
        x, y, z = tri
        col = [3] * n
        col[x] = 0
        col[y] = 1
        col[z] = 2
        return col

    bip = find_bipartition(n, adj)
    if bip is None:
        res = find_c5_in_6(adj)
        if res is None:
            raise AssertionError("Non-bipartite triangle-free 6-vertex graph must contain C_5")
        cyc, x = res
        # Orient C_5 so N(x) is empty, {v1}, or {v0, v2}
        nx_idx = [i for i in range(5) if (adj[x] >> cyc[i]) & 1]
        if len(nx_idx) == 0:
            shift = 0
        elif len(nx_idx) == 1:
            # want unique neighbor at index 1
            shift = (nx_idx[0] - 1) % 5
        elif len(nx_idx) == 2:
            # two nonadjacent vertices on C_5 are at distance 2: want them at indices 0 and 2
            a, b = nx_idx[0], nx_idx[1]
            if (b - a) % 5 == 2:
                shift = a
            else:
                shift = b
        else:
            raise AssertionError("Triangle-free graph cannot have x adjacent to >=3 vertices of C_5")
        v = [cyc[(shift + k) % 5] for k in range(5)]
        col = [0] * n
        col[v[0]] = 0
        col[v[1]] = 1
        col[x] = 1
        col[v[2]] = 2
        col[v[3]] = 3
        col[v[4]] = 3
        return col

    part_a, part_b = bip
    # Subcase 3a: check complete bipartite
    non_edges = [(x, y) for x in part_a for y in part_b if not ((adj[x] >> y) & 1)]
    if not non_edges:
        return [0, 1, 2, 3, 0, 0]

    # Subcase 3b: find non-edge (x, y) with both C_1 and C_2 nonempty
    set_a = set(part_a)
    set_b = set(part_b)
    for x, y in non_edges:
        nx_set = {u for u in part_b if (adj[x] >> u) & 1}
        ny_set = {u for u in part_a if (adj[y] >> u) & 1}
        c1 = nx_set | (set_a - (ny_set | {x}))
        c2 = ny_set | (set_b - (nx_set | {y}))
        if c1 and c2:
            col = [-1] * n
            col[x] = 2
            col[y] = 3
            for u in c1:
                col[u] = 0
            for u in c2:
                col[u] = 1
            return col

    # Subcase 3c: G = K_{a,b} + t K_1
    iso = [v for v in range(n) if adj[v] == 0]
    a_non = [v for v in part_a if adj[v] != 0]
    b_non = [v for v in part_b if adj[v] != 0]
    if len(a_non) > len(b_non):
        a_non, b_non = b_non, a_non
    a_sz = len(a_non)
    b_sz = len(b_non)
    if a_sz == 0 or b_sz <= 1:
        return [0, 1, 2, 3, 0, 0]
    if b_sz >= 3:
        col = [0] * n
        for idx, u in enumerate(b_non):
            col[u] = 1 if idx == 0 else (2 if idx == 1 else 3)
        return col
    if a_sz == 1 and b_sz == 2:
        col = [0] * n
        col[iso[0]] = 1
        col[iso[1]] = 2
        col[iso[2]] = 3
        return col
    if a_sz == 2 and b_sz == 2:
        col = [0] * n
        for u in a_non:
            col[u] = 0
        for u in b_non:
            col[u] = 1
        col[iso[0]] = 2
        col[iso[1]] = 3
        return col
    raise AssertionError(f"Unexpected bipartite degeneracy: a={a_sz}, b={b_sz}, t={len(iso)}")


def arrows_exact_backtrack(n: int, adj: list[int], target: str = "lambda") -> tuple[bool, int]:
    """Exact pure-Python backtracking over canonical surjective 4-colorings (up to color permutation).
    Returns (arrows_flag, visited_nodes).
    """
    checker = is_induced_lambda if target == "lambda" else is_induced_paw
    quads_at: list[list[tuple[int, int, int]]] = [[] for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    if checker(adj, a, b, c, d):
                        quads_at[d].append((a, b, c))

    col = [-1] * n
    nodes = [0]

    def dfs(v: int, used: int) -> bool:
        """Return True iff an avoiding surjective 4-coloring exists."""
        nodes[0] += 1
        if v == n:
            return used == 4
        if n - v < 4 - used:
            return False
        forb = 0
        for a, b, x in quads_at[v]:
            ca = col[a]
            cb = col[b]
            cx = col[x]
            if ca != cb and ca != cx and cb != cx:
                forb |= 1 << (6 - ca - cb - cx)
                if forb == 15:
                    return False
        lim = used + 1 if used < 4 else 4
        for c in range(lim):
            if (forb >> c) & 1:
                continue
            col[v] = c
            if dfs(v + 1, used + 1 if c == used else used):
                return True
        return False

    avoidable = dfs(0, 0)
    return (not avoidable), nodes[0]


def make_Gm(m: int) -> tuple[int, list[int]]:
    """Construct Axenovich's graph G(m) on 7m vertices."""
    n = 7 * m
    adj = [0] * n

    def idx(i: int, j: int) -> int:
        return (i % 7) * m + j

    for i in range(7):
        for j in range(m):
            u = idx(i, j)
            for k in range(m):
                if k != j:
                    v = idx(i + 1, k)
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            v = idx(i + 3, j)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    return n, adj


def make_Gm_blowup(m: int, doubled: int) -> tuple[int, list[int]]:
    """Construct {1,2}-blow-up of G(m) with the first `doubled` vertices doubled."""
    base_n, base_adj = make_Gm(m)
    if doubled < 0 or doubled > base_n:
        raise AssertionError("Invalid doubled count")
    mapping = list(range(base_n)) + list(range(doubled))
    n = len(mapping)
    adj = [0] * n
    for a in range(n):
        ma = mapping[a]
        for b in range(a + 1, n):
            if (base_adj[ma] >> mapping[b]) & 1:
                adj[a] |= 1 << b
                adj[b] |= 1 << a
    return n, adj


def complement_graph(n: int, adj: list[int]) -> list[int]:
    full = (1 << n) - 1
    return [(full ^ adj[u] ^ (1 << u)) for u in range(n)]


def suite1_small_orders() -> None:
    """Exhaustively check all labeled graphs on n = 4, 5, 6 vertices."""
    # n = 4: all 64 labeled graphs
    pairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    arrow4 = 0
    for mask in range(1 << len(pairs4)):
        adj = [0] * 4
        for bit, (u, v) in enumerate(pairs4):
            if (mask >> bit) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        ok, _ = arrows_exact_backtrack(4, adj)
        is_lam = is_induced_lambda(adj, 0, 1, 2, 3)
        assert ok == is_lam, f"n=4 mismatch at mask={mask}"
        if ok:
            arrow4 += 1
    assert arrow4 == 12, f"Expected 12 labeled Lambda on 4 vertices, got {arrow4}"

    # n = 5: all 1024 labeled graphs
    pairs5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    arrow5 = 0
    for mask in range(1 << len(pairs5)):
        adj = [0] * 5
        for bit, (u, v) in enumerate(pairs5):
            if (mask >> bit) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        ok, _ = arrows_exact_backtrack(5, adj)
        # Check if G is isomorphic to C_4 + K_1 (4 edges, degree sequence [0,2,2,2,2])
        degs = sorted(a.bit_count() for a in adj)
        is_c4k1 = degs == [0, 2, 2, 2, 2]
        assert ok == is_c4k1, f"n=5 mismatch at mask={mask}, degs={degs}"
        if ok:
            arrow5 += 1
    assert arrow5 == 15, f"Expected 15 labeled C_4+K_1 on 5 vertices, got {arrow5}"

    # n = 6: all 32,768 labeled graphs via Theorem 1 constructive coloring
    pairs6 = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    checked6 = 0
    tri_cnt = 0
    nonbip_tf_cnt = 0
    bip_cnt = 0
    for mask in range(1 << len(pairs6)):
        adj = [0] * 6
        for bit, (u, v) in enumerate(pairs6):
            if (mask >> bit) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        if find_triangle(6, adj) is not None:
            tri_cnt += 1
        elif find_bipartition(6, adj) is None:
            nonbip_tf_cnt += 1
        else:
            bip_cnt += 1
        col = theorem1_coloring_n6(adj)
        assert verify_avoiding_coloring(6, adj, col), f"Theorem 1 coloring failed at mask={mask}"
        checked6 += 1
    assert checked6 == 32768
    assert tri_cnt + nonbip_tf_cnt + bip_cnt == 32768
    print(
        f"SUITE1_OK n4_labeled=64 arrow4={arrow4} n5_labeled=1024 arrow5={arrow5} "
        f"n6_labeled={checked6} arrow6=0 (tri={tri_cnt},nonbip_tf={nonbip_tf_cnt},bip={bip_cnt})"
    )


def suite2_proposition3_witnesses() -> None:
    """Verify every witness in Proposition 3 (G(1), G(2), G(3), G(4))."""
    # 1. Exhaustively check all 350 surjective 4-colorings (up to color permutation) of G(1) = C_7
    n1, adj1 = make_Gm(1)
    assert n1 == 7
    partitions_checked = 0
    # Generate all canonical restricted-growth strings of length 7 with max symbol 3
    def gen_rgs(pos: int, used: int, cur: list[int]) -> None:
        nonlocal partitions_checked
        if pos == 7:
            if used == 4:
                partitions_checked += 1
                assert not verify_avoiding_coloring(7, adj1, cur), f"C_7 avoiding coloring: {cur}"
            return
        if 7 - pos < 4 - used:
            return
        lim = used + 1 if used < 4 else 4
        for c in range(lim):
            cur.append(c)
            gen_rgs(pos + 1, used + 1 if c == used else used, cur)
            cur.pop()

    gen_rgs(0, 0, [])
    assert partitions_checked == 350, f"Expected S(7,4)=350, got {partitions_checked}"

    # 2. Verify G(2) bijection to C_14 + chords x_t x_{t+4} and all Case 2A/2B witnesses
    n2, adj2_raw = make_Gm(2)
    assert n2 == 14
    # Map t -> index of v(t % 7, t % 2) in make_Gm(2)
    perm = [(t % 7) * 2 + (t % 2) for t in range(14)]
    assert sorted(perm) == list(range(14))
    adj2 = [0] * 14
    for t1 in range(14):
        for t2 in range(14):
            e_raw = (adj2_raw[perm[t1]] >> perm[t2]) & 1
            e_circ = 1 if (t1 - t2) % 14 in (1, 4, 10, 13) else 0
            assert e_raw == e_circ, f"G(2) bijection mismatch at ({t1}, {t2})"
            if e_circ:
                adj2[t1] |= 1 << t2

    # All 14 induced C_7s: C(t) = (t, t+4, t+3, t+2, t-2, t-3, t-4)
    c7_sets = []
    for t in range(14):
        cyc = [(t + o) % 14 for o in (0, 4, 3, 2, 12, 11, 10)]
        for a in range(7):
            for b in range(a + 1, 7):
                want = 1 if (b - a) in (1, 6) else 0
                assert ((adj2[cyc[a]] >> cyc[b]) & 1) == want
        c7_sets.append(set(cyc))

    # All 14 induced C_4 + K_1s
    for t in range(14):
        c4 = [t, (t + 1) % 14, (t + 5) % 14, (t + 4) % 14]
        iso = (t + 7) % 14
        for a in range(4):
            for b in range(a + 1, 4):
                want = 1 if (b - a) in (1, 3) else 0
                assert ((adj2[c4[a]] >> c4[b]) & 1) == want
            assert ((adj2[c4[a]] >> iso) & 1) == 0

    # Verify Case 2A.1, 2A.2, 2B.1, 2B.2 explicit Lambda witnesses in G(2)
    g2_lambda_witnesses = [
        # Case 2A.1 & 2A.2
        (0, 2, 3, 7),
        (0, 2, 6, 5),
        # Case 2B.1 forbidden sites & subcases
        (0, 1, 5, 3),
        (3, 2, 6, 0),
        (2, 3, 7, 0),
        (1, 0, 10, 3),
        (0, 1, 11, 3),
        (3, 2, 12, 0),
        (9, 13, 3, 1),
        (1, 0, 4, 9),
        (3, 4, 0, 9),
        # Case 2B.2 all 9 sites u = 5..13
        (0, 4, 5, 2),
        (1, 0, 4, 6),
        (1, 0, 4, 7),
        (0, 4, 8, 2),
        (1, 0, 4, 9),
        (10, 0, 4, 2),
        (0, 4, 3, 11),
        (1, 0, 4, 12),
        (13, 0, 4, 2),
    ]
    for q in g2_lambda_witnesses:
        assert is_induced_lambda(adj2, q[0], q[1], q[2], q[3]), f"G(2) witness failed: {q}"
    # Verify Case 2A C_7 memberships
    assert {0, 1, 2, 4, 6, 7, 8} == c7_sets[4]
    assert {0, 1, 2, 8, 9, 10, 12} == c7_sets[12]
    assert {1, 2, 3, 7}.issubset(c7_sets[5])
    assert {0, 1, 3, 7}.issubset(c7_sets[3])
    assert {0, 1, 5, 6}.issubset(c7_sets[3])

    # 3. Verify every Claim 3 (G(3)) witness
    n3, adj3 = make_Gm(3)
    assert n3 == 21

    def id3(i: int, j: int) -> int:
        return (i % 7) * 3 + (j - 1)

    g3_witnesses = [
        # Subcase 3.1 & 3.2
        ((0, 2), (1, 1), (0, 3), (0, 1)),
        ((0, 2), (1, 1), (0, 3), (2, 1)),
        ((0, 2), (1, 1), (0, 3), (3, 1)),
        ((0, 2), (6, 1), (0, 3), (4, 1)),
        ((0, 2), (6, 1), (0, 3), (5, 1)),
        # Subcase 3.3 all 4 orbits
        ((0, 1), (1, 2), (2, 3), (0, 2)),
        ((1, 2), (0, 1), (1, 3), (3, 3)),
        ((1, 2), (0, 1), (4, 1), (4, 3)),
        ((2, 2), (5, 2), (4, 3), (0, 1)),
        ((5, 2), (4, 3), (5, 1), (0, 1)),
    ]
    for wq in g3_witnesses:
        a, b, c, d = (id3(i, j) for i, j in wq)
        assert is_induced_lambda(adj3, a, b, c, d), f"G(3) witness failed: {wq}"

    # 4. Verify G(4) monochromatic-layer witness
    n4, adj4 = make_Gm(4)
    assert n4 == 28

    def id4(i: int, j: int) -> int:
        return (i % 7) * 4 + (j - 1)

    assert is_induced_lambda(adj4, id4(0, 1), id4(1, 2), id4(0, 3), id4(3, 4))

    print(
        f"SUITE2_OK c7_partitions={partitions_checked} g2_c7s=14 g2_c4k1s=14 "
        f"g2_witnesses={len(g2_lambda_witnesses)} g3_witnesses={len(g3_witnesses)} g4_witness=1"
    )


def check_twin_doubling_hypotheses(m: int) -> None:
    """Verify 2m-regularity, triangle-freeness, unique common neighbor, and (H1)-(H3) on G(m)."""
    n, adj = make_Gm(m)
    assert n == 7 * m
    for u in range(n):
        assert adj[u].bit_count() == 2 * m, f"Not 2m-regular at m={m}, u={u}"
    assert is_triangle_free(n, adj), f"G({m}) has a triangle"

    # Unique common neighbor of v(3,1) and v(4,1) is v(0,1)
    v0 = 0
    v3 = 3 * m
    v4 = 4 * m
    assert (adj[v3] & adj[v4]) == (1 << v0), f"Common neighbor identity failed at m={m}"

    full = (1 << n) - 1
    # (H2): no dominating edge
    for u in range(n):
        for v in range(u + 1, n):
            if (adj[u] >> v) & 1:
                assert (adj[u] | adj[v] | (1 << u) | (1 << v)) != full

    # (H3): no nested neighborhoods among non-adjacent distinct vertices
    for u in range(n):
        for v in range(n):
            if u != v and not ((adj[u] >> v) & 1):
                assert (adj[u] & adj[v]) != adj[u]

    # (H1): B_{G(m)}(v) connected with both sides nonempty for every v
    for v in range(n):
        nb_list = [u for u in range(n) if (adj[v] >> u) & 1]
        m_list = [w for w in range(n) if w != v and not ((adj[v] >> w) & 1)]
        assert nb_list and m_list
        vis_n = {nb_list[0]}
        vis_m: set[int] = set()
        stack: list[tuple[int, int]] = [(0, nb_list[0])]
        while stack:
            side, cur = stack.pop()
            if side == 0:
                for w in m_list:
                    if w not in vis_m and not ((adj[cur] >> w) & 1):
                        vis_m.add(w)
                        stack.append((1, w))
            else:
                for u in nb_list:
                    if u not in vis_n and not ((adj[cur] >> u) & 1):
                        vis_n.add(u)
                        stack.append((0, u))
        assert len(vis_n) == len(nb_list) and len(vis_m) == len(m_list)


def suite3_twin_doubling_and_coverage() -> None:
    """Verify (H1)-(H3) for G(1)..G(10), exact backtracking for n=7..15, complementation, and n=7..200."""
    for m in range(1, 11):
        check_twin_doubling_hypotheses(m)

    # Exact canonical-partition backtracking proving G -> Lambda for all orders n = 7..15
    checked_orders = []
    # n = 7..14 via {1,2}-blow-ups of G(1) = C_7
    for r in range(8):
        n, adj = make_Gm_blowup(1, r)
        ok, _ = arrows_exact_backtrack(n, adj, target="lambda")
        assert ok, f"G(1)+{r} failed to arrow Lambda"
        checked_orders.append(n)
    # n = 14, 15 via G(2) and G(2) with 1 doubled vertex
    for r in range(2):
        n, adj = make_Gm_blowup(2, r)
        ok, _ = arrows_exact_backtrack(n, adj, target="lambda")
        assert ok, f"G(2)+{r} failed to arrow Lambda"
        checked_orders.append(n)

    # Verify complementation equivalence G -> Lambda <=> Gbar -> Lambda_bar on n = 4, 5, 7, 8
    comp_cases = [
        (4, [0b0010, 0b0101, 0b0010, 0b0000]),  # P_3 + K_1
        (5, [0b1010, 0b0101, 0b1010, 0b0101, 0b0000]),  # C_4 + K_1
        make_Gm(1),
        make_Gm_blowup(1, 1),
    ]
    for n, adj in comp_cases:
        ok_lam, _ = arrows_exact_backtrack(n, adj, target="lambda")
        ok_paw, _ = arrows_exact_backtrack(n, complement_graph(n, adj), target="paw")
        assert ok_lam and ok_paw

    # Verify pure-integer decomposition n = 7m + r (m >= 1, 0 <= r <= 6) for all 7 <= n <= 200
    covered = 0
    m_cur = 1
    r_cur = 0
    for n in range(7, 201):
        assert 7 * m_cur + r_cur == n
        assert m_cur >= 1 and 0 <= r_cur <= 6 and r_cur < 7 * m_cur
        covered += 1
        r_cur += 1
        if r_cur == 7:
            r_cur = 0
            m_cur += 1
    assert covered == 194

    print(
        f"SUITE3_OK gm_hypotheses=1..10 max_gm_n=70 exact_backtrack_orders=7..15 "
        f"comp_checks={len(comp_cases)} decomp_range=7..200({covered})"
    )


def main() -> None:
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    suite1_small_orders()
    suite2_proposition3_witnesses()
    suite3_twin_doubling_and_coverage()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
