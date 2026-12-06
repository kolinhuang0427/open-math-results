"""Standalone exact pure-stdlib verifier for targets/miltzow-1110.3211-planar-tron-ratio/.

Refutes Miltzow's planar Tron Theta(sqrt(n)) extremal score-ratio conjecture
(arXiv:1110.3211v1, extremalQuestion.tex Section 3.1, ll. 143-146, 257-271)
by exhibiting the planar double-bipyramid family G_{k, m} on n = 8k + 8 + m
vertices (k >= 4, 0 <= m <= 7), covering every integer order n >= 40, with
optimal Tron ratio (#B / #A)_{G_{k, m}} >= (4k + 4) / 10 = (n - m) / 20 = Theta(n).

Checks performed with zero floats, zero ast.Div (/), and pure Python stdlib:
  1. Built-in AST self-audit (rejects float literals, float() calls, ast.Div, non-stdlib imports).
  2. Exact minimax sanity checks on Miltzow's small baseline graphs (P_3..P_6, 2*P_3..2*P_5).
  3. Simplicity, connectivity, exact vertex/edge counts, Euler's inequality, and exact
     integer crossing-free straight-line planar embedding check (via exact integer orient2d
     cross products on all pairs of edges) for:
       - every consecutive order n = 40..63 (k in {4, 5, 6}, m in 0..7),
       - k in {7, 8, 9, 10, 12, 16, 20, 50} with m = 0 (up to n = 408).
  4. Exhaustive game-tree verification of Bob's explicit deterministic strategy against
     ALL start vertices a_0 in V(G_{k, m}) and ALL legal move sequences of Alice, verifying:
       - exact worst-case ratio == Fraction(4*k + 4, 10),
       - #A <= 10 on every terminal leaf,
       - Alice never visits P2 when starting in V1 (nor P1 when starting in V2),
       - at k = 50 (n = 408), (#B / #A)^2 >= (102/5)^2 = 10404/25 > 408 = n.
  5. Exact integer verification of all 13 closed-form branch inequalities for all k >= 4.
"""

from __future__ import annotations

import ast
from collections import deque
from fractions import Fraction
from pathlib import Path
import sys


STDLIB_ALLOWED = frozenset({"__future__", "ast", "collections", "fractions", "pathlib", "sys"})


def ast_self_audit(path: Path) -> None:
    """Reject float literals, float() calls, ast.Div (/), and non-stdlib imports."""
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (ast.Div) node found")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                raise AssertionError(f"float() call found at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in STDLIB_ALLOWED:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.module is None:
                raise AssertionError("Relative import disallowed")
            root = node.module.split(".")[0]
            if root not in STDLIB_ALLOWED:
                raise AssertionError(f"Disallowed import-from: {node.module}")


# ---------------------------------------------------------------------------
# 1. Exact minimax Tron solver for small baseline sanity checks
# ---------------------------------------------------------------------------

def solve_tron_exact(adj: dict[int, list[int]]) -> Fraction:
    """Exact minimax Tron outcome min_{a0} max_{b0} ... (#B / #A) on small graphs."""
    n = len(adj)
    memo: dict[tuple[int, int, int, int, int, int], Fraction] = {}

    def rec(a_pos: int, b_pos: int, mask: int, turn: int, na: int, nb: int) -> Fraction:
        key = (a_pos, b_pos, mask, turn, na, nb)
        if key in memo:
            return memo[key]
        a_moves = [v for v in adj[a_pos] if not (mask & (1 << v))]
        b_moves = [v for v in adj[b_pos] if not (mask & (1 << v))]
        if not a_moves and not b_moves:
            res = Fraction(nb, na)
            memo[key] = res
            return res
        if turn == 0:
            if not a_moves:
                res = rec(a_pos, b_pos, mask, 1, na, nb)
            else:
                res = min(
                    rec(nxt, b_pos, mask | (1 << nxt), 1, na + 1, nb)
                    for nxt in a_moves
                )
        else:
            if not b_moves:
                res = rec(a_pos, b_pos, mask, 0, na, nb)
            else:
                res = max(
                    rec(a_pos, nxt, mask | (1 << nxt), 0, na, nb + 1)
                    for nxt in b_moves
                )
        memo[key] = res
        return res

    best_for_alice: Fraction | None = None
    for a0 in range(n):
        best_for_bob: Fraction | None = None
        for b0 in range(n):
            if b0 == a0:
                continue
            val = rec(a0, b0, (1 << a0) | (1 << b0), 0, 1, 1)
            if best_for_bob is None or val > best_for_bob:
                best_for_bob = val
        assert best_for_bob is not None
        if best_for_alice is None or best_for_bob < best_for_alice:
            best_for_alice = best_for_bob
    assert best_for_alice is not None
    return best_for_alice


def run_rule_sanity_checks() -> None:
    """Confirm Tron minimax rules match Miltzow's paths and Example 1 (two paths)."""
    # Paths P_3..P_6: exact values 1/2, 1, 2/3, 1
    expected_paths = {
        3: Fraction(1, 2),
        4: Fraction(1, 1),
        5: Fraction(2, 3),
        6: Fraction(1, 1),
    }
    for n, exp in expected_paths.items():
        adj = {i: [] for i in range(n)}
        for i in range(n - 1):
            adj[i].append(i + 1)
            adj[i + 1].append(i)
        got = solve_tron_exact(adj)
        assert got == exp, f"P_{n}: got {got}, expected {exp}"

    # Two disjoint paths of length L (Miltzow Example 1):
    # L=3 -> 3/2, L=4 -> 4/3, L=5 -> 3/2
    for L, exp in ((3, Fraction(3, 2)), (4, Fraction(4, 3)), (5, Fraction(3, 2))):
        adj = {i: [] for i in range(2 * L)}
        for offset in (0, L):
            for i in range(L - 1):
                adj[offset + i].append(offset + i + 1)
                adj[offset + i + 1].append(offset + i)
        got = solve_tron_exact(adj)
        assert got == exp, f"2*P_{L}: got {got}, expected {exp}"


# ---------------------------------------------------------------------------
# 2. Planar Double-Bipyramid G_{k, m} and exact integer planar embedding
# ---------------------------------------------------------------------------

Vertex = str | tuple[str, int]


def build_double_bipyramid(k: int, m: int = 0) -> dict[Vertex, set[Vertex]]:
    """Construct G_{k, m} on n = 8k + 8 + m vertices, e = 11k + 10 + m edges."""
    assert k >= 4 and 0 <= m <= 7
    M = 4 * k
    adj: dict[Vertex, set[Vertex]] = {}

    def add_edge(u: Vertex, v: Vertex) -> None:
        assert u != v
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)

    for i in range(M):
        add_edge(("c1", i), ("c1", (i + 1) % M))
        add_edge(("c2", i), ("c2", (i + 1) % M))

    for j in range(k):
        idx = 4 * j
        add_edge(("c1", idx), ("c2", idx))
        add_edge("P1", ("c1", idx))
        add_edge("P2", ("c2", idx))

    for t in range(3):
        add_edge("P1", ("u", t))
        add_edge("P2", ("w", t))
        if t + 1 < 3:
            add_edge(("u", t), ("u", t + 1))
            add_edge(("w", t), ("w", t + 1))

    for t in range(m):
        add_edge("P1", ("z", t))

    return adj


def verify_graph_structure(adj: dict[Vertex, set[Vertex]], k: int, m: int) -> int:
    """Verify simplicity, symmetry, connectivity, vertex/edge counts, and Euler bound."""
    n = len(adj)
    assert n == 8 * k + 8 + m, f"Expected {8 * k + 8 + m} vertices, got {n}"
    deg_sum = 0
    for u, nbrs in adj.items():
        assert u not in nbrs, f"Self-loop at {u}"
        for v in nbrs:
            assert u in adj[v], f"Asymmetric edge {u}-{v}"
        deg_sum += len(nbrs)
    assert deg_sum % 2 == 0
    edge_count = deg_sum // 2
    assert edge_count == 11 * k + 10 + m, f"Expected {11 * k + 10 + m} edges, got {edge_count}"
    assert edge_count <= 3 * n - 6, "Violates Euler planar edge bound"

    # BFS connectivity check
    start = next(iter(adj))
    seen = {start}
    q = deque([start])
    while q:
        cur = q.popleft()
        for nxt in adj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    assert len(seen) == n, "Graph is not connected"
    return edge_count


def integer_planar_embedding(k: int, m: int = 0) -> dict[Vertex, tuple[int, int]]:
    """Explicit integer straight-line planar embedding of G_{k, m} in Z^2."""
    L = 2 * k - 2
    assert L >= 6
    coords: dict[Vertex, tuple[int, int]] = {}
    for i in range(4 * k - 3):
        x = i - L
        y_par = L * L - x * x
        coords[("c1", i)] = (x, y_par)
        coords[("c2", i)] = (x, 10 + y_par)

    y_p2 = 2 * L * L + 20
    coords["P2"] = (0, y_p2)
    coords[("w", 0)] = (L + 1, y_p2 - 1)
    coords[("w", 1)] = (L + 2, y_p2 - 3)
    coords[("w", 2)] = (L + 3, y_p2 - 6)

    coords["P1"] = (0, -10)
    coords[("u", 0)] = (-2, -12)
    coords[("u", 1)] = (-1, -13)
    coords[("u", 2)] = (0, -12)
    for t in range(m):
        coords[("z", t)] = (1, -13 - t)

    coords[("c1", 4 * k - 3)] = (L, -30)
    coords[("c1", 4 * k - 2)] = (0, -31)
    coords[("c1", 4 * k - 1)] = (-L, -30)

    coords[("c2", 4 * k - 3)] = (L + 1, -40)
    coords[("c2", 4 * k - 2)] = (0, -41)
    coords[("c2", 4 * k - 1)] = (-L - 1, -40)
    return coords


def orient2d(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_closed_segment(a: tuple[int, int], b: tuple[int, int], p: tuple[int, int]) -> bool:
    return (
        orient2d(a, b, p) == 0
        and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def disjoint_segments_intersect(
    p1: tuple[int, int],
    p2: tuple[int, int],
    q1: tuple[int, int],
    q2: tuple[int, int],
) -> bool:
    # Fast axis-aligned bounding-box rejection
    if max(p1[0], p2[0]) < min(q1[0], q2[0]) or max(q1[0], q2[0]) < min(p1[0], p2[0]):
        return False
    if max(p1[1], p2[1]) < min(q1[1], q2[1]) or max(q1[1], q2[1]) < min(p1[1], p2[1]):
        return False
    o1 = orient2d(p1, p2, q1)
    o2 = orient2d(p1, p2, q2)
    o3 = orient2d(q1, q2, p1)
    o4 = orient2d(q1, q2, p2)
    if ((o1 > 0 and o2 < 0) or (o1 < 0 and o2 > 0)) and (
        (o3 > 0 and o4 < 0) or (o3 < 0 and o4 > 0)
    ):
        return True
    if o1 == 0 and on_closed_segment(p1, p2, q1):
        return True
    if o2 == 0 and on_closed_segment(p1, p2, q2):
        return True
    if o3 == 0 and on_closed_segment(q1, q2, p1):
        return True
    if o4 == 0 and on_closed_segment(q1, q2, p2):
        return True
    return False


def verify_straight_line_planarity(
    adj: dict[Vertex, set[Vertex]],
    coords: dict[Vertex, tuple[int, int]],
) -> None:
    """Exhaustively check all vertices are distinct integers and no edge pairs cross/overlap."""
    assert set(coords.keys()) == set(adj.keys())
    pts = list(coords.values())
    assert len(pts) == len(set(pts)), "Duplicate vertex coordinates"
    for x, y in pts:
        assert type(x) is int and type(y) is int

    edges: list[tuple[Vertex, Vertex]] = []
    seen: set[tuple[Vertex, Vertex]] = set()
    for u, nbrs in adj.items():
        for v in nbrs:
            key = (u, v) if repr(u) < repr(v) else (v, u)
            if key not in seen:
                seen.add(key)
                edges.append(key)

    num_e = len(edges)
    for i in range(num_e):
        u1, v1 = edges[i]
        p1, p2 = coords[u1], coords[v1]
        for j in range(i + 1, num_e):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                # Shared endpoint: reject collinear same-direction overlap
                c = u1 if (u1 == u2 or u1 == v2) else v1
                o1 = v1 if u1 == c else u1
                o2 = v2 if u2 == c else u2
                pc, po1, po2 = coords[c], coords[o1], coords[o2]
                if orient2d(pc, po1, po2) == 0:
                    dx1, dy1 = po1[0] - pc[0], po1[1] - pc[1]
                    dx2, dy2 = po2[0] - pc[0], po2[1] - pc[1]
                    if dx1 * dx2 + dy1 * dy2 > 0:
                        raise AssertionError(f"Overlapping incident edges {(u1, v1)} and {(u2, v2)}")
            else:
                q1, q2 = coords[u2], coords[v2]
                if disjoint_segments_intersect(p1, p2, q1, q2):
                    raise AssertionError(f"Crossing disjoint edges {(u1, v1)} and {(u2, v2)}")


# ---------------------------------------------------------------------------
# 3. Bob's explicit deterministic strategy and exhaustive Alice game-tree check
# ---------------------------------------------------------------------------

def mirror_vertex(v: Vertex) -> Vertex:
    if v == "P1":
        return "P2"
    if v == "P2":
        return "P1"
    assert isinstance(v, tuple)
    tag, idx = v
    if tag == "c1":
        return ("c2", idx)
    if tag == "c2":
        return ("c1", idx)
    if tag == "u":
        return ("w", idx)
    if tag == "w":
        return ("u", idx)
    raise ValueError(f"Unexpected vertex in mirror: {v}")


def is_side2(v: Vertex) -> bool:
    if v == "P2":
        return True
    if v == "P1":
        return False
    assert isinstance(v, tuple)
    return v[0] in ("c2", "w")


def bob_strategy_side1(
    k: int,
    a_prefix: list[Vertex],
    turn: int,
    b_last: Vertex | None,
    is_used,
) -> Vertex | None:
    """Explicit deterministic Bob strategy when Alice starts in V1 (strictly O(1) per call)."""
    M = 4 * k
    a0 = a_prefix[0]

    def cycle_step(cur: Vertex | None, direction: int) -> Vertex | None:
        if isinstance(cur, tuple) and cur[0] in ("c1", "c2"):
            tag, idx = cur
            nxt = (tag, (idx + direction) % M)
            if not is_used(nxt):
                return nxt
        return None

    # Case 1: a0 in W1 union Z
    if isinstance(a0, tuple) and a0[0] in ("u", "z"):
        if turn == 0:
            return "P1"
        if turn == 1:
            return ("c1", 0)
        return cycle_step(b_last, 1)

    # Case 2: a0 == P1
    if a0 == "P1":
        if turn == 0:
            return ("w", 0)
        a1 = a_prefix[1]
        if isinstance(a1, tuple) and a1[0] in ("u", "z"):
            if turn == 1:
                return "P2"
            if turn == 2:
                return ("c2", 0)
            return cycle_step(b_last, 1)
        assert isinstance(a1, tuple) and a1[0] == "c1" and a1[1] % 4 == 0
        j = a1[1] // 4
        if turn == 1:
            return ("w", 1)
        a2 = a_prefix[2]
        if turn == 2:
            return "P2"
        if a2 == ("c2", 4 * j):
            a3 = a_prefix[3]
            sig = 1 if a3 == ("c2", (4 * j + 1) % M) else -1
            jp = (j + sig) % k
            if turn == 3:
                return ("c2", 4 * jp)
            return cycle_step(b_last, sig)
        sig = 1 if a2 == ("c1", (4 * j + 1) % M) else -1
        jp = (j + sig) % k
        if turn == 3:
            return ("c2", 4 * jp)
        if turn == 4:
            return ("c1", 4 * jp)
        return cycle_step(b_last, sig)

    # Case 3: a0 == ('c1', pos)
    assert isinstance(a0, tuple) and a0[0] == "c1"
    pos = a0[1]
    j0, t = divmod(pos, 4)

    # Case 3a: t == 0
    if t == 0:
        if turn == 0:
            return ("w", 0)
        a1 = a_prefix[1]
        if a1 == "P1":
            if turn == 1:
                return ("w", 1)
            a2 = a_prefix[2]
            if isinstance(a2, tuple) and a2[0] in ("u", "z"):
                if turn == 2:
                    return "P2"
                if turn == 3:
                    return ("c2", 0)
                return cycle_step(b_last, 1)
            assert isinstance(a2, tuple) and a2[0] == "c1" and a2[1] % 4 == 0
            j = a2[1] // 4
            if turn == 2:
                return ("w", 2)
            a3 = a_prefix[3]
            if turn == 3:
                return "P2"
            if a3 == ("c2", 4 * j):
                a4 = a_prefix[4]
                sig = 1 if a4 == ("c2", (4 * j + 1) % M) else -1
                jp = (j + sig) % k
                if turn == 4:
                    return ("c2", 4 * jp)
                return cycle_step(b_last, sig)
            sig = 1 if a3 == ("c1", (4 * j + 1) % M) else -1
            jp = (j + sig) % k
            jpp = (jp + sig) % k
            if jp == j0:
                if turn == 4:
                    return ("c2", 0)
                return cycle_step(b_last, 1)
            if jpp == j0:
                if turn == 4:
                    return ("c2", 4 * jp)
                return cycle_step(b_last, sig)
            if turn == 4:
                return ("c2", 4 * jp)
            if turn == 5:
                return ("c1", 4 * jp)
            if b_last == ("c1", 4 * jpp):
                return ("c2", 4 * jpp)
            return cycle_step(b_last, sig)
        if a1 == ("c2", 4 * j0):
            if turn == 1:
                return "P2"
            a2 = a_prefix[2]
            sig = 1 if a2 == ("c2", (4 * j0 + 1) % M) else -1
            jp = (j0 + sig) % k
            if turn == 2:
                return ("c2", 4 * jp)
            return cycle_step(b_last, sig)
        sig = 1 if a1 == ("c1", (4 * j0 + 1) % M) else -1
        jp = (j0 + sig) % k
        if turn == 1:
            return "P2"
        if turn == 2:
            return ("c2", 4 * jp)
        if turn == 3:
            return ("c1", 4 * jp)
        return cycle_step(b_last, sig)

    # Case 3b-i: t == 1
    if t == 1:
        if turn == 0:
            return ("c1", 4 * j0)
        if turn == 1:
            return "P1"
        if turn == 2:
            return ("c1", 4 * ((j0 + 1) % k))
        return cycle_step(b_last, 1)

    # Case 3b-ii: t == 3
    if t == 3:
        if turn == 0:
            return ("c1", 4 * ((j0 + 1) % k))
        if turn == 1:
            return "P1"
        if turn == 2:
            return ("c1", 4 * j0)
        return cycle_step(b_last, -1)

    # Case 3b-iii: t == 2
    assert t == 2
    if turn == 0:
        return "P1"
    a1 = a_prefix[1]
    if a1 == ("c1", (pos + 1) % M):
        sig = 1
        target_j = (j0 + 1) % k
    else:
        assert a1 == ("c1", (pos - 1) % M)
        sig = -1
        target_j = j0
    if turn == 1:
        return ("c1", 4 * target_j)
    return cycle_step(b_last, sig)


def bob_strategy(
    k: int,
    a_hist: list[Vertex],
    b_hist: list[Vertex],
    used: set[Vertex],
) -> Vertex | None:
    turn = len(b_hist)
    b_last = b_hist[-1] if turn > 0 else None
    if is_side2(a_hist[0]):
        ma = [mirror_vertex(v) for v in a_hist[:5]]
        mb_last = None if b_last is None else mirror_vertex(b_last)
        res = bob_strategy_side1(k, ma, turn, mb_last, lambda v: mirror_vertex(v) in used)
        return None if res is None else mirror_vertex(res)
    return bob_strategy_side1(k, a_hist, turn, b_last, used.__contains__)


def verify_exhaustive_game_tree(
    k: int,
    m: int,
    adj: dict[Vertex, set[Vertex]],
) -> tuple[Fraction, int, int]:
    """Exhaustively test ALL Alice start vertices and ALL legal Alice move sequences."""
    worst_ratio: Fraction | None = None
    max_alice = 0
    total_leaves = 0

    def finish_bob_solo(
        a_hist: list[Vertex],
        b_hist: list[Vertex],
        used: set[Vertex],
        side2: bool,
    ) -> tuple[int, int]:
        added: list[Vertex] = []
        a_pref = [mirror_vertex(v) for v in a_hist[:5]] if side2 else a_hist[:5]
        is_used = (lambda v: mirror_vertex(v) in used) if side2 else used.__contains__
        turn = len(b_hist)
        b_last = b_hist[-1]
        M = 4 * k
        fast_tag: str | None = None
        fast_dir: int = 0
        while True:
            if fast_tag is not None:
                assert isinstance(b_last, tuple) and b_last[0] == fast_tag
                cand = (fast_tag, (b_last[1] + fast_dir) % M)
                nxt = cand if cand not in used else None
            else:
                if side2:
                    raw = bob_strategy_side1(k, a_pref, turn, mirror_vertex(b_last), is_used)
                    nxt = None if raw is None else mirror_vertex(raw)
                else:
                    nxt = bob_strategy_side1(k, a_pref, turn, b_last, is_used)
                if (
                    turn >= 11
                    and nxt is not None
                    and isinstance(b_last, tuple)
                    and isinstance(nxt, tuple)
                    and b_last[0] in ("c1", "c2")
                    and nxt[0] == b_last[0]
                ):
                    diff = (nxt[1] - b_last[1]) % M
                    if diff == 1:
                        fast_tag, fast_dir = b_last[0], 1
                    elif diff == M - 1:
                        fast_tag, fast_dir = b_last[0], -1
            if nxt is None:
                b_moves = [v for v in adj[b_last] if v not in used]
                if not b_moves:
                    break
                nxt = min(b_moves, key=repr)
                fast_tag = None
            assert nxt in adj[b_last] and nxt not in used
            used.add(nxt)
            b_hist.append(nxt)
            added.append(nxt)
            b_last = nxt
            turn += 1
        la, lb = len(a_hist), len(b_hist)
        for _ in added:
            used.remove(b_hist.pop())
        return la, lb

    def dfs(a_hist: list[Vertex], b_hist: list[Vertex], used: set[Vertex], turn_a: bool, side2: bool) -> None:
        nonlocal worst_ratio, max_alice, total_leaves
        # Check pole non-reachability invariant
        if side2:
            assert a_hist[-1] != "P1", f"Alice reached P1 from Side 2: {a_hist}"
        else:
            assert a_hist[-1] != "P2", f"Alice reached P2 from Side 1: {a_hist}"

        a_moves = [v for v in adj[a_hist[-1]] if v not in used]
        if not a_moves:
            la, lb = finish_bob_solo(a_hist, b_hist, used, side2)
            total_leaves += 1
            if la > max_alice:
                max_alice = la
            ratio = Fraction(lb, la)
            if worst_ratio is None or ratio < worst_ratio:
                worst_ratio = ratio
            return

        if turn_a:
            for nxt in a_moves:
                used.add(nxt)
                a_hist.append(nxt)
                dfs(a_hist, b_hist, used, False, side2)
                a_hist.pop()
                used.remove(nxt)
        else:
            b_moves = [v for v in adj[b_hist[-1]] if v not in used]
            if not b_moves:
                dfs(a_hist, b_hist, used, True, side2)
            else:
                nxt = bob_strategy(k, a_hist, b_hist, used)
                assert nxt is not None and nxt in adj[b_hist[-1]] and nxt not in used, (
                    f"Illegal Bob move {nxt} from {b_hist[-1]} (a={a_hist}, b={b_hist})"
                )
                used.add(nxt)
                b_hist.append(nxt)
                dfs(a_hist, b_hist, used, True, side2)
                b_hist.pop()
                used.remove(nxt)

    for a0 in adj:
        side2 = is_side2(a0)
        a_hist = [a0]
        used = {a0}
        b0 = bob_strategy(k, a_hist, [], used)
        assert b0 is not None and b0 in adj and b0 not in used
        b_hist = [b0]
        used.add(b0)
        dfs(a_hist, b_hist, used, True, side2)

    assert worst_ratio is not None
    expected = Fraction(4 * k + 4, 10)
    assert worst_ratio == expected, f"k={k}, m={m}: got {worst_ratio}, expected {expected}"
    assert max_alice <= 10, f"k={k}, m={m}: max_alice={max_alice} > 10"
    return worst_ratio, max_alice, total_leaves


# ---------------------------------------------------------------------------
# 4. Exact algebraic verification of all 13 closed-form branch bounds for k >= 4
# ---------------------------------------------------------------------------

def verify_all_k_branch_inequalities() -> None:
    """Check (num_k * k + num_c) / den >= (4k + 4) / 10 for all k >= 4 by exact integer linear inequalities."""
    # Each entry: (label, a_max, b_k_coeff, b_const) representing #B >= b_k_coeff * k + b_const, #A <= a_max
    branches = [
        ("Case 1",       3, 4,  1),
        ("Case 2a",      4, 4,  2),
        ("Case 2b-i",    6, 4, -1),
        ("Case 2b-ii",   5, 4,  0),
        ("Case 3a-1a",   5, 4,  3),
        ("Case 3a-1b-A", 7, 4,  0),
        ("Case 3a-1b-B1",6, 4,  4),
        ("Case 3a-1b-B2",10,4,  4),
        ("Case 3a-1b-B3",6, 4,  6),
        ("Case 3a-2",    5, 4, -2),
        ("Case 3a-3",    4, 4, -1),
        ("Case 3b-i/ii", 3, 4, -2),
        ("Case 3b-iii",  2, 4, -1),
    ]
    for label, a_max, bk, bc in branches:
        assert a_max <= 10
        # Cross-multiply: 10 * (bk * k + bc) - a_max * (4 * k + 4) = c1 * k + c0
        c1 = 10 * bk - 4 * a_max
        c0 = 10 * bc - 4 * a_max
        assert c1 >= 0, f"{label}: negative slope {c1}"
        val_at_4 = 4 * c1 + c0
        assert val_at_4 >= 0, f"{label}: fails at k=4 ({val_at_4})"


def main() -> None:
    self_path = Path(__file__).resolve()
    ast_self_audit(self_path)
    print("[1/5] AST self-audit (zero floats, zero ast.Div, pure stdlib): PASS")

    run_rule_sanity_checks()
    print("[2/5] Exact Tron minimax baseline sanity checks (P_3..P_6, 2*P_3..2*P_5): PASS")

    verify_all_k_branch_inequalities()
    print("[3/5] All-k >= 4 algebraic check of 13 closed-form branch ratios: PASS")

    # Exhaustive verification on consecutive orders n = 40..63 (k=4,5,6; m=0..7)
    checked_orders: list[int] = []
    for k in (4, 5, 6):
        for m in range(8):
            adj = build_double_bipyramid(k, m)
            verify_graph_structure(adj, k, m)
            coords = integer_planar_embedding(k, m)
            verify_straight_line_planarity(adj, coords)
            worst, max_a, leaves = verify_exhaustive_game_tree(k, m, adj)
            n = 8 * k + 8 + m
            checked_orders.append(n)
            assert worst >= Fraction(n - 7, 20)
    assert checked_orders == list(range(40, 64))
    print(f"[4/5] Consecutive orders n=40..63 (24 graphs): planarity + exhaustive game tree: PASS")

    # Scaling verification up to k=50 (n=408, where ratio 102/5 > sqrt(408))
    for k in (7, 8, 9, 10, 12, 16, 20, 50):
        adj = build_double_bipyramid(k, 0)
        ecnt = verify_graph_structure(adj, k, 0)
        coords = integer_planar_embedding(k, 0)
        verify_straight_line_planarity(adj, coords)
        worst, max_a, leaves = verify_exhaustive_game_tree(k, 0, adj)
        n = 8 * k + 8
        assert worst == Fraction(n, 20)
        print(
            f"      k={k:2d}, n={n:3d}, e={ecnt:3d} | int_planar=PASS | "
            f"leaves={leaves:5d} | max_#A={max_a:2d} | min(#B/#A)={worst}"
        )
        if k == 50:
            # Verify exact inequality (102/5)^2 > 408 = n (beating sqrt(n) with constant 1)
            assert worst.numerator * worst.numerator > n * worst.denominator * worst.denominator

    print("[5/5] Scaling witness check up to n=408 (ratio 102/5 > sqrt(408)): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
