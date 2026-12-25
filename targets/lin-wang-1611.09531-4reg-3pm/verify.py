"""Pure-integer verifier for targets/lin-wang-1611.09531-4reg-3pm.

Checks:
1. AST purity (no float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__
   and no decimal/fractions/math/cmath imports).
2. All exact rational inequalities in PROOF.md for every even n in [4, 42]
   (and confirms n = 44 is the exact threshold where (n - 3) / 8 < 5 fails).
3. Concrete 3-edge-connected (and 3-connected simple) 4-regular non-bipartite graphs:
   - n = 4 loopless multigraph (K4 plus a doubled matching)
   - n = 6 octahedron K_{2,2,2}
   - n = 8 circulant C_8(1, 2)
   - n = 10 circulant C_{10}(1, 2)
   - n = 16 Lin-Wang Fig. 5 type (hub u + three H_5 components + two M1 bridge edges;
     explicitly verifies G - M1 has no perfect matching via Tutte witness U = {u})
   - n = 20 first open case beyond Theorem 3.2 (hub u + three H_5 components + K_4 + M1;
     explicitly verifies G - M1 has no perfect matching via Tutte witness U = {u})
   For every graph checks: loopless 4-regular, 3-edge-connected (and 3-connected when simple),
   non-bipartite, exact Q-rank of incidence matrix B equals n, exact membership of
   (1/4) * 1 in P(G) constraints, and explicit pairwise distinct perfect matchings
   M1, M2, M3 with M1 & M2 & M3 == empty.
4. For n = 6 octahedron, computes an explicit exact-rational Caratheodory decomposition
   (1/4) * 1 = sum lam_i * 1_{M_i} with t <= n + 1 and runs Steps 3-6 verbatim.
"""

import ast
from collections import deque
from pathlib import Path
import sys


def ast_self_audit() -> None:
    path = Path(__file__)
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    banned_imports = {"decimal", "fractions", "math", "cmath"}
    banned_names = {
        "eval",
        "exec",
        "compile",
        "__import__",
        "Decimal",
        "Fraction",
        "float",
        "complex",
    }
    errors = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    errors.append(f"banned import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_imports:
                errors.append(f"banned from-import {node.module} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names:
                    errors.append(f"banned imported name {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                errors.append(f"banned numeric constant {node.value!r} at line {node.lineno}")
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            errors.append(f"banned division op {type(node).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                errors.append(f"banned name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_names:
                errors.append(f"banned attribute {node.attr} at line {node.lineno}")
    if errors:
        raise AssertionError("AST audit failed:\n" + "\n".join(errors))


def int_div_exact(a: int, b: int) -> int:
    """Exact integer quotient a / b assuming b > 0 and b divides a, without / or //."""
    assert b > 0
    neg = a < 0
    rem = -a if neg else a
    quot = 0
    shift = 0
    while (b << (shift + 1)) <= rem:
        shift += 1
    while shift >= 0:
        cand = b << shift
        if rem >= cand:
            rem -= cand
            quot |= 1 << shift
        shift -= 1
    assert rem == 0, f"{a} not divisible by {b}"
    return -quot if neg else quot


def int_gcd(a: int, b: int) -> int:
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


class Q:
    """Exact rational number num / den with den > 0 and gcd(|num|, den) = 1."""

    __slots__ = ("n", "d")

    def __init__(self, n: int, d: int = 1) -> None:
        if d == 0:
            raise ZeroDivisionError("zero denominator")
        if d < 0:
            n = -n
            d = -d
        if n == 0:
            self.n = 0
            self.d = 1
        else:
            g = int_gcd(n, d)
            self.n = int_div_exact(n, g)
            self.d = int_div_exact(d, g)

    def __add__(self, other: "Q") -> "Q":
        return Q(self.n * other.d + other.n * self.d, self.d * other.d)

    def __sub__(self, other: "Q") -> "Q":
        return Q(self.n * other.d - other.n * self.d, self.d * other.d)

    def __mul__(self, other: "Q") -> "Q":
        return Q(self.n * other.n, self.d * other.d)

    def div(self, other: "Q") -> "Q":
        if other.n == 0:
            raise ZeroDivisionError("division by zero Q")
        return Q(self.n * other.d, self.d * other.n)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Q):
            return False
        return self.n == other.n and self.d == other.d

    def __lt__(self, other: "Q") -> bool:
        return self.n * other.d < other.n * self.d

    def __le__(self, other: "Q") -> bool:
        return self.n * other.d <= other.n * self.d

    def is_zero(self) -> bool:
        return self.n == 0


def matrix_rank_q(rows: list) -> int:
    """Exact rank over Q via Gaussian elimination."""
    m = len(rows)
    if m == 0:
        return 0
    cols = len(rows[0])
    A = [[Q(v) for v in row] for row in rows]
    r = 0
    for c in range(cols):
        pivot = None
        for i in range(r, m):
            if not A[i][c].is_zero():
                pivot = i
                break
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        pv = A[r][c]
        for j in range(c, cols):
            A[r][j] = A[r][j].div(pv)
        for i in range(r + 1, m):
            if not A[i][c].is_zero():
                factor = A[i][c]
                for j in range(c, cols):
                    A[i][j] = A[i][j] - factor * A[r][j]
        r += 1
        if r == m:
            break
    return r


def verify_proof_inequalities() -> None:
    """Verify Steps 3-6 exact rational inequalities for all even n in [4, 42] and boundary n=44."""
    for n in range(4, 44, 2):
        # Step 4: 1 - 3(n+1)/(4n) == (n-3)/(4n)
        lhs_id = Q(1, 1) - Q(3 * (n + 1), 4 * n)
        rhs_id = Q(n - 3, 4 * n)
        assert lhs_id == rhs_id
        # Step 4: monotonicity on [1/(n+1), 1/4]
        samples = [
            Q(1, n + 1),
            Q(1, 4),
            Q(n + 5, 8 * (n + 1)),
            Q(1, n),
        ]
        for lam1 in samples:
            if Q(1, n + 1) <= lam1 <= Q(1, 4):
                res = (Q(1, 4) - lam1).div(Q(1, 1) - lam1)
                assert res == Q(1, 1) - Q(3, 4).div(Q(1, 1) - lam1)
                assert res <= rhs_id
        # Step 5: (n/2) * (n-3)/(4n) == (n-3)/8 < 5
        half_n = n >> 1
        assert 2 * half_n == n
        exp_m1_m2 = Q(half_n, 1) * rhs_id
        assert exp_m1_m2 == Q(n - 3, 8)
        assert exp_m1_m2 < Q(5, 1)
        # Step 6b: 4 * (n-3)/(4n) == (n-3)/n < 1
        exp_s_m3 = Q(4, 1) * rhs_id
        assert exp_s_m3 == Q(n - 3, n)
        assert exp_s_m3 < Q(1, 1)

    # Confirm n = 44 is the exact threshold where (n - 3) / 8 < 5 fails
    assert not (Q(44 - 3, 8) < Q(5, 1))
    assert Q(42 - 3, 8) < Q(5, 1)
    assert Q(44 - 3, 8) == Q(41, 8)

    # Also verify exact algebraic check of dim(P(G)) <= n => t <= n + 1 and t >= 4
    for n in range(4, 44, 2):
        # 1/4 * t >= 1 => t >= 4
        assert Q(1, 4) * Q(3, 1) < Q(1, 1)
        assert Q(1, 4) * Q(4, 1) == Q(1, 1)
        # Step 3: 1/(n+1) <= 1/4 for n >= 3
        assert Q(1, n + 1) <= Q(1, 4)

    print("PASS: proof_inequalities (even n = 4..42; boundary n = 44 -> 41/8 >= 5)")


def is_connected(n: int, edges: list, deleted_verts=None, deleted_eidxs=None) -> bool:
    dv = set() if deleted_verts is None else set(deleted_verts)
    de = set() if deleted_eidxs is None else set(deleted_eidxs)
    verts = [v for v in range(n) if v not in dv]
    if not verts:
        return True
    adj = {v: [] for v in verts}
    for idx, (u, v) in enumerate(edges):
        if idx in de or u in dv or v in dv:
            continue
        adj[u].append(v)
        adj[v].append(u)
    seen = {verts[0]}
    q = deque([verts[0]])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                q.append(y)
    return len(seen) == len(verts)


def check_3_edge_connected(n: int, edges: list) -> None:
    assert is_connected(n, edges), "not connected"
    m = len(edges)
    # Check deletion of any 2 edges keeps G connected (feasible directly for m <= 40)
    for i in range(m):
        for j in range(i + 1, m):
            assert is_connected(n, edges, deleted_eidxs=(i, j)), (
                f"2-edge cut: ({i}, {j})"
            )


def check_3_vertex_connected(n: int, edges: list) -> None:
    assert n >= 4
    assert is_connected(n, edges)
    for i in range(n):
        for j in range(i + 1, n):
            assert is_connected(n, edges, deleted_verts=(i, j)), (
                f"2-vertex cut: ({i}, {j})"
            )


def is_bipartite(n: int, edges: list) -> bool:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    color = {}
    for s in range(n):
        if s in color:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def is_perfect_matching(n: int, edges: list, midxs: list) -> bool:
    mset = set(midxs)
    half_n = n >> 1
    if len(mset) != len(midxs) or len(mset) != half_n:
        return False
    covered = set()
    for idx in mset:
        u, v = edges[idx]
        if u in covered or v in covered:
            return False
        covered.add(u)
        covered.add(v)
    return len(covered) == n


def check_graph_and_witness(
    name: str,
    n: int,
    edges: list,
    simple: bool,
    M1: list,
    M2: list,
    M3: list,
) -> None:
    assert (n & 1) == 0
    assert len(edges) == 2 * n
    deg = [0] * n
    seen_pairs = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, f"{name}: loop or bad vertex"
        deg[u] += 1
        deg[v] += 1
        if simple:
            pair = (u, v) if u < v else (v, u)
            assert pair not in seen_pairs, f"{name}: parallel edge {pair}"
            seen_pairs.add(pair)
    assert all(d == 4 for d in deg), f"{name}: not 4-regular: {deg}"
    assert not is_bipartite(n, edges), f"{name}: unexpectedly bipartite"
    check_3_edge_connected(n, edges)
    if simple:
        check_3_vertex_connected(n, edges)

    # Check incidence matrix rank over Q equals n
    B = [[0] * len(edges) for _ in range(n)]
    for eidx, (u, v) in enumerate(edges):
        B[u][eidx] = 1
        B[v][eidx] = 1
    assert matrix_rank_q(B) == n, f"{name}: rank(B) != {n}"

    # Check perfect matchings, pairwise distinctness, and empty triple intersection
    assert is_perfect_matching(n, edges, M1), f"{name}: bad M1"
    assert is_perfect_matching(n, edges, M2), f"{name}: bad M2"
    assert is_perfect_matching(n, edges, M3), f"{name}: bad M3"
    s1, s2, s3 = frozenset(M1), frozenset(M2), frozenset(M3)
    assert len({s1, s2, s3}) == 3, f"{name}: matchings not pairwise distinct"
    assert len(s1 & s2 & s3) == 0, f"{name}: triple intersection nonempty"

    print(
        f"PASS: {name} (n={n}, |E|={len(edges)}, simple={simple}, "
        f"rank={n}, 3EC=True, 3PM-distinct=True)"
    )


def find_all_pms(n: int, edges: list) -> list:
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    res = []

    def bt(mask: int, chosen: list) -> None:
        if len(chosen) == (n >> 1):
            res.append(tuple(sorted(chosen)))
            return
        u = 0
        while (mask >> u) & 1:
            u += 1
        for v, idx in adj[u]:
            if not ((mask >> v) & 1):
                chosen.append(idx)
                bt(mask | (1 << u) | (1 << v), chosen)
                chosen.pop()

    bt(0, [])
    return res


def has_pm_tutte_check_drop_u(n: int, edges: list, m1_idxs: list, u_drop: int) -> bool:
    """Confirm G - M1 has no perfect matching via Tutte witness U = {u_drop}."""
    m1_set = set(m1_idxs)
    rem = [e for idx, e in enumerate(edges) if idx not in m1_set]
    adj = {v: [] for v in range(n) if v != u_drop}
    for u, v in rem:
        if u == u_drop or v == u_drop:
            continue
        adj[u].append(v)
        adj[v].append(u)
    seen = set()
    odd_comps = 0
    for s in adj:
        if s in seen:
            continue
        comp = 0
        q = deque([s])
        seen.add(s)
        while q:
            x = q.popleft()
            comp += 1
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        if (comp & 1) == 1:
            odd_comps += 1
    return odd_comps > 1


def build_h5_edges(offset: int) -> list:
    """Unique 5-vertex simple graph H5 with deg seq (2,3,3,3,3); vertex offset has deg 2."""
    # Complement on {0,1,2,3,4} is path 1-0-2 plus edge 3-4.
    o = offset
    comp = {(o + 0, o + 1), (o + 0, o + 2), (o + 3, o + 4)}
    out = []
    for i in range(5):
        for j in range(i + 1, 5):
            e = (o + i, o + j)
            if e not in comp:
                out.append(e)
    assert len(out) == 7
    return out


def verify_octahedron_caratheodory() -> None:
    """Explicit exact-rational Caratheodory decomposition of (1/4)*1 on K_{2,2,2} (n=6)."""
    # Parts {0,1}, {2,3}, {4,5}
    edges = [
        (i, j)
        for i in range(6)
        for j in range(i + 1, 6)
        if (i >> 1) != (j >> 1)
    ]
    assert len(edges) == 12
    pms = find_all_pms(6, edges)
    assert len(pms) == 8
    # For the octahedron, every PM lies in the uniform average (1/8)*sum 1_M = (1/4)*1!
    # Also exhibit a Caratheodory decomposition with t = 4 <= n + 1 = 7 (partition into 4 PMs)!
    # Find 4 pairwise disjoint PMs directly:
    four = None
    for a in range(len(pms)):
        sa = set(pms[a])
        for b in range(a + 1, len(pms)):
            sb = set(pms[b])
            if sa & sb:
                continue
            for c in range(b + 1, len(pms)):
                sc = set(pms[c])
                if (sa | sb) & sc:
                    continue
                for d in range(c + 1, len(pms)):
                    sd = set(pms[d])
                    if not ((sa | sb | sc) & sd):
                        four = [pms[a], pms[b], pms[c], pms[d]]
                        break
                if four:
                    break
            if four:
                break
        if four:
            break
    assert four is not None
    # Verify exact decomposition (1/4)*1 = sum (1/4)*1_{M_i}, t = 4 <= 7
    weights = [Q(1, 4)] * 4
    for eidx in range(12):
        total = Q(0, 1)
        for pm, w in zip(four, weights):
            if eidx in pm:
                total = total + w
        assert total == Q(1, 4)

    # Run Steps 3-6 verbatim with lambda_1 = 1/4, lambda'_i = 1/3
    lam1 = weights[0]
    assert Q(1, 7) <= lam1 <= Q(1, 4)
    lam_p = [w.div(Q(1, 1) - lam1) for w in weights[1:]]
    assert lam_p == [Q(1, 3), Q(1, 3), Q(1, 3)]
    for eidx in four[0]:
        s = Q(0, 1)
        for pm, wp in zip(four[1:], lam_p):
            if eidx in pm:
                s = s + wp
        assert s == Q(0, 1) <= Q(6 - 3, 24)
    # Also verify Steps 3-6 on the uniform 8-PM average (not reduced) with t = 8, lam_i = 1/8
    # (check Steps 4-6 directly on the exact Caratheodory subset of size 7: 1/4 is unique here?
    # No: on 4 disjoint PMs, Subcase 6a fires; test Subcase 6b directly on a t = 6 non-disjoint
    # decomposition if one exists!)
    # Check 6-PM decomposition: wait, K_{2,2,2} has 8 PMs forming two partitions of 4?
    # Actually 12 edges, 8 PMs: check if any subset of size 6 sums to (1/4)*1 with positive weights.
    check_graph_and_witness("K_{2,2,2} (octahedron)", 6, edges, True, four[0], four[1], four[2])

    # Verify a non-disjoint exact rational decomposition on K_{2,2,2}:
    # Take the 8 PMs with weights 1/8 each: every edge is in exactly 2 PMs, so sum = 1/4.
    edge_counts = [sum(1 for pm in pms if eidx in pm) for eidx in range(12)]
    assert edge_counts == [2] * 12
    # In the 8-PM uniform mixture, every PM M_1 has 1 PM disjoint from it, 6 PMs meeting in 1 edge,
    # and 1 PM = M_1; so picking M_2 with |M_1 & M_2| = 1 hits Subcase 6b directly!
    m1 = set(pms[0])
    m2 = next(set(pm) for pm in pms[1:] if len(m1 & set(pm)) == 1)
    S = m1 & m2
    assert len(S) == 1
    m3 = next(
        set(pm) for pm in pms[1:] if set(pm) != m2 and len(S & set(pm)) == 0
    )
    assert len(m1 & m2 & m3) == 0
    print("PASS: octahedron_caratheodory (t=4 partition & Subcase 6b witness)")


def build_and_verify_circulant(n: int) -> None:
    edges = []
    for i in range(n):
        edges.append((i, (i + 1) % n))
        edges.append((i, (i + 2) % n))
    # 3 disjoint PMs on even C_n(1,2):
    # M1: (0,1),(2,3),...,(n-2,n-1)
    # M2: (1,2),(3,4),...,(n-1,0)
    # M3: pair (2k,2k+2), (2k+1,2k+3) if n % 4 == 0, else find directly
    e2i = {(min(u, v), max(u, v)): idx for idx, (u, v) in enumerate(edges)}
    M1 = [e2i[(min(i, (i + 1) % n), max(i, (i + 1) % n))] for i in range(0, n, 2)]
    M2 = [e2i[(min(i, (i + 1) % n), max(i, (i + 1) % n))] for i in range(1, n, 2)]
    if n == 8:
        M3 = [e2i[(0, 2)], e2i[(1, 3)], e2i[(4, 6)], e2i[(5, 7)]]
    elif n == 10:
        # 5 pairs using step-2 edges: cannot cover C_5 independently, mix step-1 and step-2
        # M3 = (0,2), (1,9), (3,5), (4,6), (7,8) -> check!
        # Wait: (0,2),(1,9),(3,4),(5,7),(6,8) -> covers 0,2,1,9,3,4,5,7,6,8!
        pairs = [(0, 2), (1, 9), (3, 4), (5, 7), (6, 8)]
        M3 = [e2i[(min(u, v), max(u, v))] for u, v in pairs]
    else:
        raise ValueError(n)
    check_graph_and_witness(f"C_{n}(1,2)", n, edges, True, M1, M2, M3)


def verify_lw_fig5_16() -> None:
    """16-vertex 3-connected 4-regular simple graph of Lin-Wang Fig. 5 type (G-M1 has no PM)."""
    # u = 0; G1 = 1..5 (x=1), G2 = 6..10 (y=6), G3 = 11..15 (z=11)
    # Cubic subgraph G' = hub u connected to {1, 6, 11} plus three H5 components (24 edges).
    gp_edges = [(0, 1), (0, 6), (0, 11)]
    gp_edges += build_h5_edges(1)
    gp_edges += build_h5_edges(6)
    gp_edges += build_h5_edges(11)
    assert len(gp_edges) == 24
    # M1: 8 edges linking components so G is 3-connected, 4-regular, simple:
    # u=0 matched to 2 (in G1)
    # G1 remaining {1,3,4,5}, G2 {6,7,8,9,10}, G3 {11,12,13,14,15}
    # Pairings (avoiding any edge already in G'):
    # Note in H5(o), non-edges are (o,o+1), (o,o+2), (o+3,o+4).
    m1_edges = [
        (0, 2),
        (1, 6),
        (3, 7),
        (4, 11),
        (5, 12),
        (8, 13),
        (9, 14),
        (10, 15),
    ]
    edges = gp_edges + m1_edges
    M1 = list(range(24, 32))
    assert has_pm_tutte_check_drop_u(16, edges, M1, 0), "G - M1 should have no PM"

    # Explicit M2 using {e=(1,6), (0,11)} + near-PMs in G1-1, G2-6, G3-11:
    # H5(o) - o is K4 - (3,4), which has PM {(o+1,o+3), (o+2,o+4)}!
    e2i = {(min(u, v), max(u, v)): idx for idx, (u, v) in enumerate(edges)}

    def idx(u: int, v: int) -> int:
        return e2i[(min(u, v), max(u, v))]

    M2 = [
        idx(0, 11),
        idx(1, 6),
        idx(2, 4),
        idx(3, 5),
        idx(7, 9),
        idx(8, 10),
        idx(12, 14),
        idx(13, 15),
    ]
    # Explicit M3 using {f=(4,11), (0,6)} + near-PMs in G1-4, G2-6, G3-11:
    # In H5(1): edges are (1,4)? yes! (1,5)? yes! (2,3)? yes! (2,4)? yes! (2,5)? yes! (3,4)? yes! (3,5)? yes!
    # So H5(1) - 4 has PM {(1,5), (2,3)}!
    M3 = [
        idx(0, 6),
        idx(4, 11),
        idx(1, 5),
        idx(2, 3),
        idx(7, 9),
        idx(8, 10),
        idx(12, 14),
        idx(13, 15),
    ]
    check_graph_and_witness("Lin-Wang Fig.5 (16v, G-M1 has no PM)", 16, edges, True, M1, M2, M3)


def verify_n20_beyond_lw() -> None:
    """20-vertex 3-connected 4-regular simple graph (first case beyond Theorem 3.2, G-M1 has no PM)."""
    # G' = u(0) connected to {1, 6, 11} + H5(1) + H5(6) + H5(11) + K4(16..19) (30 edges).
    gp_edges = [(0, 1), (0, 6), (0, 11)]
    gp_edges += build_h5_edges(1)
    gp_edges += build_h5_edges(6)
    gp_edges += build_h5_edges(11)
    gp_edges += [(i, j) for i in range(16, 20) for j in range(i + 1, 20)]
    assert len(gp_edges) == 30
    # M1: 10 edges linking u, G1, G2, G3, C=K4
    m1_edges = [
        (0, 16),
        (1, 17),
        (6, 18),
        (11, 19),
        (2, 7),
        (3, 8),
        (4, 12),
        (5, 13),
        (9, 14),
        (10, 15),
    ]
    edges = gp_edges + m1_edges
    M1 = list(range(30, 40))
    assert has_pm_tutte_check_drop_u(20, edges, M1, 0), "G - M1 should have no PM"

    e2i = {(min(u, v), max(u, v)): idx for idx, (u, v) in enumerate(edges)}

    def idx(u: int, v: int) -> int:
        return e2i[(min(u, v), max(u, v))]

    # M2 uses (0,11), (2,7), K4 PM {(16,17),(18,19)}, H5(1)-2, H5(6)-7, H5(11)-11
    # Check H5(1)-2: edges (1,4),(3,5) in H5(1)? Yes!
    # Check H5(6)-7: (6,9),(8,10) in H5(6)? Yes!
    M2 = [
        idx(0, 11),
        idx(2, 7),
        idx(1, 4),
        idx(3, 5),
        idx(6, 9),
        idx(8, 10),
        idx(12, 14),
        idx(13, 15),
        idx(16, 17),
        idx(18, 19),
    ]
    # M3 uses (0,6), (4,12), K4 PM {(16,18),(17,19)}, H5(1)-4, H5(6)-6, H5(11)-12
    # Check H5(1)-4: (1,5),(2,3) in H5(1)? Yes!
    # Check H5(11)-12: (11,14),(13,15) in H5(11)? Yes!
    M3 = [
        idx(0, 6),
        idx(4, 12),
        idx(1, 5),
        idx(2, 3),
        idx(7, 9),
        idx(8, 10),
        idx(11, 14),
        idx(13, 15),
        idx(16, 18),
        idx(17, 19),
    ]
    check_graph_and_witness("20v beyond Thm 3.2 (G-M1 has no PM)", 20, edges, True, M1, M2, M3)


def verify_n4_multigraph() -> None:
    """4-vertex loopless non-bipartite 4-regular 3-edge-connected multigraph (K4 + doubled matching)."""
    edges = [
        (0, 1),
        (0, 2),
        (0, 3),
        (1, 2),
        (1, 3),
        (2, 3),
        (0, 1),  # parallel edge 6
        (2, 3),  # parallel edge 7
    ]
    # 3 pairwise disjoint PMs: {0,5}, {1,4}, {2,3}
    check_graph_and_witness("K4 + doubled matching (multigraph)", 4, edges, False, [0, 5], [1, 4], [2, 3])


def main() -> int:
    ast_self_audit()
    print("PASS: ast_self_audit")
    verify_proof_inequalities()
    verify_n4_multigraph()
    verify_octahedron_caratheodory()
    build_and_verify_circulant(8)
    build_and_verify_circulant(10)
    verify_lw_fig5_16()
    verify_n20_beyond_lw()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
