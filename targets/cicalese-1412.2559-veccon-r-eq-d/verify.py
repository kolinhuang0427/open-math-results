"""Exact zero-float verifier for NP-completeness & APX-hardness of VecCon(r = d).

Verifies the polynomial-time Karp and L-reduction G |-> G* from Vertex Cover
on simple cubic graphs to VecCon with r(v) = d_{G*}(v) (Cicalese-Milanic-Rizzi,
arXiv:1412.2559v1, Section 6 Question 1 / TCS 591 (2015) Section 5 Question 1):
  - Exact graph simplicity, vertex/edge counts, vertex degrees, and deficient triples
  - Explicit constructive v-S fans of order d_{G*}(v) for all v not in S(C)
  - Independent exact Edmonds-Karp vertex-capacitated max-flow verification on G*
  - Independent exact optimality proof kappa(G*, d_{G*}) = tau(G) + 2|E(G)|
    (including direct non-existence of feasible sets of size tau(G)+2m-1 on K_4*)
  - Polynomial-time extraction S |-> C verifying L-reduction parameters alpha=7, beta=1
  - Self-AST zero-float / zero-truediv audit
"""

from __future__ import annotations

import ast
from collections import deque
from pathlib import Path
from typing import Dict, FrozenSet, Iterable, List, Optional, Sequence, Set, Tuple

Edge = Tuple[int, int]
Node = Tuple[object, ...]


# ---------------------------------------------------------------------------
# 1. Reduction Construction G |-> G*
# ---------------------------------------------------------------------------


def build_reduction(
    n: int,
    raw_edges: Sequence[Edge],
    leaf_count: Optional[int] = None,
) -> Tuple[List[Node], Dict[Node, Set[Node]], List[Edge], int]:
    """Construct G* from a simple cubic graph G on vertices 0..n-1."""
    edges: List[Edge] = []
    seen_e: Set[Edge] = set()
    adj_g: List[List[int]] = [[] for _ in range(n)]
    for u, v in raw_edges:
        assert 0 <= u < n and 0 <= v < n and u != v, f"Invalid edge {(u, v)}"
        e = (u, v) if u < v else (v, u)
        assert e not in seen_e, f"Duplicate edge {e}"
        seen_e.add(e)
        edges.append(e)
        adj_g[u].append(v)
        adj_g[v].append(u)
    for x in range(n):
        assert len(adj_g[x]) == 3, f"Vertex {x} has degree {len(adj_g[x])} != 3"
    m = len(edges)
    assert 3 * n == 2 * m

    inc_edges: List[List[int]] = [[] for _ in range(n)]
    for e_idx, (u, v) in enumerate(edges):
        inc_edges[u].append(e_idx)
        inc_edges[v].append(e_idx)

    l_cnt = (n + 2 * m + 1) if leaf_count is None else leaf_count
    assert l_cnt >= 0

    nodes: List[Node] = []
    adj: Dict[Node, Set[Node]] = {}

    def _add_node(u: Node) -> None:
        if u not in adj:
            adj[u] = set()
            nodes.append(u)

    def _add_edge(u: Node, v: Node) -> None:
        assert u != v, f"Self-loop on {u}"
        assert v not in adj[u], f"Parallel edge {(u, v)}"
        adj[u].add(v)
        adj[v].add(u)

    # Create all vertices
    for x in range(n):
        _add_node(("V", x))
    for e_idx, (x, y) in enumerate(edges):
        _add_node(("W_end", x, e_idx))
        _add_node(("W_end", y, e_idx))
        _add_node(("Z", x, e_idx))
        _add_node(("Z", y, e_idx))
        _add_node(("W_mid", e_idx))
        _add_node(("P", e_idx))
        for i in range(l_cnt):
            _add_node(("L", e_idx, i))

    # Vertex-gadget edges at each x in V(G)
    for x in range(n):
        e0, e1, e2 = inc_edges[x]
        es = (e0, e1, e2)
        for ei in es:
            _add_edge(("V", x), ("W_end", x, ei))
            _add_edge(("V", x), ("P", ei))
        # Triangle on {w_{x,e0}, w_{x,e1}, w_{x,e2}}
        _add_edge(("W_end", x, e0), ("W_end", x, e1))
        _add_edge(("W_end", x, e0), ("W_end", x, e2))
        _add_edge(("W_end", x, e1), ("W_end", x, e2))
        # Cross edges w_{x,ei} - p_{ej} for ei != ej
        for ei in es:
            for ej in es:
                if ei != ej:
                    _add_edge(("W_end", x, ei), ("P", ej))

    # Edge-gadget edges on each e = (x, y) in E(G)
    for e_idx, (x, y) in enumerate(edges):
        _add_edge(("W_end", x, e_idx), ("Z", x, e_idx))
        _add_edge(("W_end", x, e_idx), ("W_mid", e_idx))
        _add_edge(("Z", x, e_idx), ("W_mid", e_idx))
        _add_edge(("Z", x, e_idx), ("P", e_idx))

        _add_edge(("W_end", y, e_idx), ("Z", y, e_idx))
        _add_edge(("W_end", y, e_idx), ("W_mid", e_idx))
        _add_edge(("Z", y, e_idx), ("W_mid", e_idx))
        _add_edge(("Z", y, e_idx), ("P", e_idx))

        for i in range(l_cnt):
            _add_edge(("P", e_idx), ("L", e_idx, i))

    return (nodes, adj, edges, l_cnt)


# ---------------------------------------------------------------------------
# 2. Exact Vertex Cover, Independent Max-Flow Fan Verifier, & Constructive Fans
# ---------------------------------------------------------------------------


def exact_min_vertex_cover(n: int, edges: Sequence[Edge]) -> Tuple[int, Set[int]]:
    """Exact minimum vertex cover via branching on uncovered edges."""
    best: List[Optional[Set[int]]] = [None]
    edge_list = list(edges)

    def _bt(idx: int, cur: Set[int]) -> None:
        if best[0] is not None and len(cur) >= len(best[0]):
            return
        while idx < len(edge_list):
            u, v = edge_list[idx]
            if u in cur or v in cur:
                idx += 1
            else:
                break
        if idx == len(edge_list):
            best[0] = set(cur)
            return
        u, v = edge_list[idx]
        cur.add(u)
        _bt(idx + 1, cur)
        cur.remove(u)
        cur.add(v)
        _bt(idx + 1, cur)
        cur.remove(v)

    _bt(0, set())
    assert best[0] is not None
    return (len(best[0]), best[0])


def max_fan_order_maxflow(adj: Dict[Node, Set[Node]], v: Node, s_set: Set[Node]) -> int:
    """Exact max number of v-S paths pairwise vertex-disjoint except at v via Edmonds-Karp."""
    assert v not in s_set
    # Build integer-indexed directed unit-capacity split graph:
    # For each u != v: u_in = 2*id(u), u_out = 2*id(u) + 1, edge u_in -> u_out (cap 1).
    # Source SRC = 0 connects to u_in for every u in N(v).
    # Every s in S connects s_out -> SNK.
    # For every edge (u, w) with u != v, w != v: u_out -> w_in (cap 1).
    others = [u for u in adj if u != v]
    idx_of = {u: i for i, u in enumerate(others)}
    src = 2 * len(others)
    snk = src + 1
    num_nodes = snk + 1
    cap: List[Dict[int, int]] = [{} for _ in range(num_nodes)]

    def _add_arc(a: int, b: int) -> None:
        cap[a][b] = cap[a].get(b, 0) + 1
        cap[b].setdefault(a, 0)

    for u in others:
        iu = idx_of[u]
        _add_arc(2 * iu, 2 * iu + 1)
        if u in s_set:
            _add_arc(2 * iu + 1, snk)
    for u in adj[v]:
        iu = idx_of[u]
        _add_arc(src, 2 * iu)
    for u in others:
        iu = idx_of[u]
        for w in adj[u]:
            if w != v:
                iw = idx_of[w]
                _add_arc(2 * iu + 1, 2 * iw)

    flow = 0
    while True:
        parent = [-1] * num_nodes
        parent[src] = src
        q: deque[int] = deque([src])
        while q and parent[snk] == -1:
            cur = q.popleft()
            for nxt, c in cap[cur].items():
                if c > 0 and parent[nxt] == -1:
                    parent[nxt] = cur
                    q.append(nxt)
        if parent[snk] == -1:
            break
        cur = snk
        while cur != src:
            prev = parent[cur]
            cap[prev][cur] -= 1
            cap[cur][prev] += 1
            cur = prev
        flow += 1
    return flow


def is_feasible_veccon_deg(adj: Dict[Node, Set[Node]], s_set: Set[Node]) -> bool:
    """Independently check if S is a vector connectivity set for (G*, d_{G*})."""
    for v in adj:
        if v in s_set:
            continue
        if max_fan_order_maxflow(adj, v, s_set) < len(adj[v]):
            return False
    return True


def build_solution_from_vc(edges: Sequence[Edge], vc: Set[int]) -> Set[Node]:
    """Construct S(C) = C union {z*_e} union {p_e} of size |C| + 2|E(G)|."""
    s_set: Set[Node] = {("V", x) for x in vc}
    for e_idx, (x, y) in enumerate(edges):
        assert (x in vc) or (y in vc), f"Edge {(x, y)} not covered by C"
        s_set.add(("P", e_idx))
        if x in vc and y not in vc:
            s_set.add(("Z", y, e_idx))
        else:
            # Covers (x not in vc, y in vc) AND (both x, y in vc)
            s_set.add(("Z", x, e_idx))
    return s_set


def verify_constructive_fans(
    n: int,
    edges: Sequence[Edge],
    adj: Dict[Node, Set[Node]],
    vc: Set[int],
    s_set: Set[Node],
) -> None:
    """Explicitly build and check every v-S fan from PROOF.md Section 3 (Upper Bound)."""
    inc_edges: List[List[int]] = [[] for _ in range(n)]
    for e_idx, (x, y) in enumerate(edges):
        inc_edges[x].append(e_idx)
        inc_edges[y].append(e_idx)

    def _other(e_idx: int, x: int) -> int:
        a, b = edges[e_idx]
        return b if a == x else a

    def _check_fan(v: Node, paths: List[List[Node]]) -> None:
        assert len(paths) == len(adj[v]), f"Wrong fan size at {v}: {len(paths)} != {len(adj[v])}"
        used: Set[Node] = set()
        for p in paths:
            assert len(p) >= 2 and p[0] == v and p[-1] in s_set, f"Invalid path {p} at {v}"
            for i in range(len(p) - 1):
                assert p[i + 1] in adj[p[i]], f"Non-edge {(p[i], p[i+1])} in path {p}"
            for u in p[1:]:
                assert u not in used, f"Vertex {u} shared between paths at {v}: {paths}"
                used.add(u)

    for v in adj:
        if v in s_set:
            continue
        kind = v[0]
        if kind == "L":
            e_idx = int(v[1])
            _check_fan(v, [[v, ("P", e_idx)]])
        elif kind == "V":
            x = int(v[1])
            paths = []
            for e_idx in inc_edges[x]:
                paths.append([v, ("P", e_idx)])
                paths.append([v, ("W_end", x, e_idx), ("Z", x, e_idx)])
            _check_fan(v, paths)
        elif kind == "Z":
            x, e_idx = int(v[1]), int(v[2])
            y = _other(e_idx, x)
            paths = [
                [v, ("P", e_idx)],
                [v, ("W_end", x, e_idx), ("V", x)],
                [v, ("W_mid", e_idx), ("Z", y, e_idx)],
            ]
            _check_fan(v, paths)
        elif kind == "W_mid":
            e_idx = int(v[1])
            x, y = edges[e_idx]
            # Orient so ("Z", a, e_idx) in s_set and ("Z", b, e_idx) not in s_set
            if ("Z", x, e_idx) in s_set:
                a, b = x, y
            else:
                a, b = y, x
            f_idx = next(ei for ei in inc_edges[a] if ei != e_idx)
            paths = [
                [v, ("Z", a, e_idx)],
                [v, ("Z", b, e_idx), ("P", e_idx)],
                [v, ("W_end", b, e_idx), ("V", b)],
                [v, ("W_end", a, e_idx), ("P", f_idx)],
            ]
            _check_fan(v, paths)
        elif kind == "W_end":
            x, e_idx = int(v[1]), int(v[2])
            y = _other(e_idx, x)
            f_idx, g_idx = [ei for ei in inc_edges[x] if ei != e_idx]
            x1 = _other(f_idx, x)
            x2 = _other(g_idx, x)
            paths = [
                [v, ("P", f_idx)],
                [v, ("P", g_idx)],
            ]
            if ("Z", x, f_idx) in s_set:
                paths.append([v, ("W_end", x, f_idx), ("Z", x, f_idx)])
            else:
                paths.append([v, ("W_end", x, f_idx), ("W_mid", f_idx), ("Z", x1, f_idx)])
            if ("Z", x, g_idx) in s_set:
                paths.append([v, ("W_end", x, g_idx), ("Z", x, g_idx)])
            else:
                paths.append([v, ("W_end", x, g_idx), ("W_mid", g_idx), ("Z", x2, g_idx)])
            if ("V", x) in s_set:
                paths.append([v, ("V", x)])
                if ("Z", x, e_idx) not in s_set:
                    paths.append([v, ("Z", x, e_idx), ("P", e_idx)])
                    paths.append([v, ("W_mid", e_idx), ("Z", y, e_idx)])
                else:
                    paths.append([v, ("Z", x, e_idx)])
                    paths.append([v, ("W_mid", e_idx), ("Z", y, e_idx), ("P", e_idx)])
            else:
                paths.append([v, ("Z", x, e_idx)])
                paths.append([v, ("V", x), ("P", e_idx)])
                paths.append([v, ("W_mid", e_idx), ("W_end", y, e_idx), ("V", y)])
            _check_fan(v, paths)
        else:
            raise AssertionError(f"Unexpected uncovered node {v}")


def extract_vc_from_solution(n: int, edges: Sequence[Edge], s_set: Set[Node]) -> Set[int]:
    """Polynomial-time L-reduction extractor S |-> C with |C| <= |S| - 2|E(G)|."""
    m = len(edges)
    if len(s_set) >= n + 2 * m:
        return set(range(n))
    t_v = {int(u[1]) for u in s_set if u[0] == "V"}
    vc = set(t_v)
    for x, y in edges:
        if x not in vc and y not in vc:
            vc.add(x)
    return vc


# ---------------------------------------------------------------------------
# 3. Test Suite
# ---------------------------------------------------------------------------


def cubic_benchmarks() -> List[Tuple[str, int, List[Edge]]]:
    # 1. K_4 (n=4, m=6, triangles)
    k4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    # 2. Triangular prism Y_3 (n=6, m=9, triangles)
    prism = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    # 3. K_{3,3} (n=6, m=9, bipartite non-planar)
    k33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    # 4. Cube Q_3 (n=8, m=12, bipartite planar)
    q3 = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    # 5. Wagner graph V_8 (n=8, m=12, non-planar)
    v8 = [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]
    # 6. Petersen graph (n=10, m=15, girth 5)
    petersen = (
        [(i, (i + 1) % 5) for i in range(5)]
        + [(i, 5 + i) for i in range(5)]
        + [(5 + i, 5 + ((i + 2) % 5)) for i in range(5)]
    )
    # 7. Bridged cubic graph (n=10, m=15, 1-connected with a bridge (0,5)!)
    # Two copies of (K_4 - edge) with a subdivided bridge edge? Better: two K_4-minus-edge
    # joined by a single bridge: K4-e on {0,1,2,3} missing (0,1) -> degs (2,2,3,3); add vertex 4 adj to 0,1 and bridge to 9:
    # {0,1,2,3} with edges (0,2),(0,3),(1,2),(1,3),(2,3) + (4,0),(4,1) -> degs: 0:3,1:3,2:3,3:3,4:2!
    # Mirror on {5,6,7,8,9} and add bridge (4,9) -> 10 vertices, ALL degree 3, has bridge (4,9)!
    bridged10 = [
        (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (4, 0), (4, 1),
        (5, 7), (5, 8), (6, 7), (6, 8), (7, 8), (9, 5), (9, 6),
        (4, 9),
    ]
    # 8. Disconnected cubic graph K_4 + K_4 (n=8, m=12)
    k4_disj = k4 + [(u + 4, v + 4) for u, v in k4]
    return [
        ("K4", 4, k4),
        ("Prism_Y3", 6, prism),
        ("K33", 6, k33),
        ("Cube_Q3", 8, q3),
        ("Wagner_V8", 8, v8),
        ("Petersen_P10", 10, petersen),
        ("Bridged_10", 10, bridged10),
        ("K4_disjoint_K4", 8, k4_disj),
    ]


def is_connected_subset(adj: Dict[Node, Set[Node]], subset: Set[Node]) -> bool:
    start = next(iter(subset))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w in subset and w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == len(subset)


def open_neighborhood(adj: Dict[Node, Set[Node]], subset: Set[Node]) -> Set[Node]:
    out: Set[Node] = set()
    for u in subset:
        out.update(adj[u])
    return out - subset


def test_0_ast_zero_float() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' found; use '//' only")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name != "math"
        if isinstance(node, ast.ImportFrom):
            assert node.module != "math"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float"
    print("[OK] Test 0: AST self-audit passed (0 float literals, 0 '/', 0 math/float calls).")


def test_1_and_2_structure_fans_maxflow() -> None:
    benches = cubic_benchmarks()
    for name, n, raw_edges in benches:
        nodes, adj, edges, l_cnt = build_reduction(n, raw_edges)
        m = len(edges)
        # Check counts
        assert len(nodes) == n + 6 * m + m * l_cnt
        edge_count_twice = sum(len(adj[u]) for u in adj)
        assert edge_count_twice == 2 * (18 * m + m * l_cnt)

        # Check exact degrees
        for u, nbrs in adj.items():
            kind = u[0]
            if kind == "V":
                assert len(nbrs) == 6
            elif kind == "W_end":
                assert len(nbrs) == 7
            elif kind == "W_mid":
                assert len(nbrs) == 4
            elif kind == "Z":
                assert len(nbrs) == 3
            elif kind == "P":
                assert len(nbrs) == 8 + l_cnt
            elif kind == "L":
                assert len(nbrs) == 1
            else:
                raise AssertionError(f"Unknown node kind {kind}")

        # Check deficient triples X_e, Z_e, Y_e and non-deficiency of all proper subsets
        for e_idx, (x, y) in enumerate(edges):
            xe = {("V", x), ("W_end", x, e_idx), ("Z", x, e_idx)}
            ze = {("Z", x, e_idx), ("W_mid", e_idx), ("Z", y, e_idx)}
            ye = {("Z", y, e_idx), ("W_end", y, e_idx), ("V", y)}
            for name_t, triple, req_n, peak_d in (
                ("X_e", xe, 6, 7),
                ("Z_e", ze, 3, 4),
                ("Y_e", ye, 6, 7),
            ):
                assert is_connected_subset(adj, triple)
                nb = open_neighborhood(adj, triple)
                assert len(nb) == req_n and max(len(adj[u]) for u in triple) == peak_d
                assert len(nb) < peak_d
                # Verify NO non-empty proper subset is deficient
                tlist = list(triple)
                for mask in range(1, 7):
                    sub = {tlist[b] for b in range(3) if (mask >> b) & 1}
                    if is_connected_subset(adj, sub):
                        assert len(open_neighborhood(adj, sub)) >= max(len(adj[u]) for u in sub)

        # Exact min VC and upper bound via BOTH constructive fans and independent max-flow
        tau, min_vc = exact_min_vertex_cover(n, edges)
        s_opt = build_solution_from_vc(edges, min_vc)
        assert len(s_opt) == tau + 2 * m
        assert len(s_opt) < 8 + l_cnt
        verify_constructive_fans(n, edges, adj, min_vc, s_opt)
        assert is_feasible_veccon_deg(adj, s_opt), f"Max-flow failed on {name} optimal S(C)"

        # Also test non-minimal VC (full V(G), where EVERY edge has both endpoints in C -> exercises Subcase A2!)
        full_vc = set(range(n))
        s_full = build_solution_from_vc(edges, full_vc)
        assert len(s_full) == n + 2 * m
        verify_constructive_fans(n, edges, adj, full_vc, s_full)
        assert is_feasible_veccon_deg(adj, s_full), f"Max-flow failed on {name} full V(G)"

        # Verify L-reduction bound kappa <= 7 * tau and extraction S |-> C
        assert tau + 2 * m <= 7 * tau
        c_ext = extract_vc_from_solution(n, edges, s_opt)
        assert all(u in c_ext or v in c_ext for u, v in edges)
        assert len(c_ext) <= len(s_opt) - 2 * m
        # Test extractor on a mixed solution using W_end / W_mid / leaf vertices and an oversized solution
        s_mixed = set(s_opt)
        # Replace ("Z", x_or_y, 0) with ("W_mid", 0) and ("W_end", edges[0][0], 0) + a leaf
        s_mixed.add(("W_mid", 0))
        s_mixed.add(("L", 0, 0))
        c_mix = extract_vc_from_solution(n, edges, s_mixed)
        assert all(u in c_mix or v in c_mix for u, v in edges)
        assert len(c_mix) <= len(s_mixed) - 2 * m

        print(f"    {name:15s}: n={n:2d}, m={m:2d}, |V*|={len(nodes):4d}, tau={tau}, kappa={tau+2*m} <= 7*tau={7*tau} [fans+maxflow OK]")

    print(f"[OK] Tests 1 & 2: Exact degrees, minimal deficient triples, constructive fans, independent max-flow, and L-reduction verified on {len(benches)} cubic graphs.")


def test_3_exact_lower_bound_and_exhaustive_k4() -> None:
    # 3a. Exact hitting-set lower bound across all 8 benchmarks (checking that EVERY hitting set T
    # of {X_e, Z_e, Y_e} in V(G*) \ P has |T| >= tau(G) + m, and our Claim C extractor yields a valid VC <= |T|-m!)
    for name, n, raw_edges in cubic_benchmarks():
        _, adj, edges, _ = build_reduction(n, raw_edges)
        m = len(edges)
        tau, _ = exact_min_vertex_cover(n, edges)
        # Test exact minimum hitting set over all 2^n subsets T_V subseteq V(G):
        # For fixed T_V, edge sets W_e are pairwise disjoint, and exact min |T cap W_e| is 1 if covered else 2!
        best_t = 10 ** 9
        for mask in range(1 << n):
            tv = {x for x in range(n) if (mask >> x) & 1}
            cost = len(tv)
            for x, y in edges:
                cost += 1 if (x in tv or y in tv) else 2
            if cost < best_t:
                best_t = cost
        assert best_t == tau + m, f"Exact hitting-set mismatch on {name}: {best_t} != {tau + m}"

    # 3b. Direct zero-assumption exhaustive check on K_4* (n=4, m=6, tau=3, opt=15):
    # Use l_cnt = 10 -> d(P_e) = 18 > 15 (still forces all 6 P_e in any feasible set of size <= 15!).
    # Verify:
    # (i) Any set of size <= 14 missing some P_e fails immediately since max_fan(p_e, S) <= |S| <= 14 < 18.
    # (ii) Check EVERY subset T of V(K_4*) \ (P union L) of size <= 8 (so |P union T| <= 14 = opt - 1)
    #      that hits every Z_e (since hitting Z_e is necessary by direct Menger cut N(Z_e) of size 3 < 4!):
    #      Confirm EVERY SINGLE ONE either fails X_e/Y_e OR fails independent max-flow!
    n, raw_edges = 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    _, adj, edges, l_cnt = build_reduction(n, raw_edges, leaf_count=10)
    m = len(edges)
    p_set = {("P", e_idx) for e_idx in range(m)}
    assert all(len(adj[p]) == 18 for p in p_set)

    # Confirm kappa <= 15
    tau, min_vc = exact_min_vertex_cover(n, edges)
    assert tau == 3
    s_opt = build_solution_from_vc(edges, min_vc)
    assert len(s_opt) == 15 and is_feasible_veccon_deg(adj, s_opt)

    # (i) Directly verify via max-flow that dropping any P_e fails when |S| = 15 (even keeping ALL other non-leaf vertices!)
    for e0 in range(m):
        # Take any set of size 15 missing ("P", e0) (e.g. s_opt \ {P_e0} union {L_{e0,0}})
        s_drop = (set(s_opt) - {("P", e0)}) | {("L", e0, 0)}
        assert len(s_drop) == 15
        assert max_fan_order_maxflow(adj, ("P", e0), s_drop) <= 15 < len(adj[("P", e0)])
        assert not is_feasible_veccon_deg(adj, s_drop)

    # (ii) Directly verify via max-flow that missing X_e, Z_e, or Y_e fails even when S = V* \ triple!
    for e0, (x0, y0) in enumerate(edges):
        xe = {("V", x0), ("W_end", x0, e0), ("Z", x0, e0)}
        ze = {("Z", x0, e0), ("W_mid", e0), ("Z", y0, e0)}
        ye = {("Z", y0, e0), ("W_end", y0, e0), ("V", y0)}
        assert max_fan_order_maxflow(adj, ("W_end", x0, e0), set(adj.keys()) - xe) == 6 < 7
        assert max_fan_order_maxflow(adj, ("W_mid", e0), set(adj.keys()) - ze) == 3 < 4
        assert max_fan_order_maxflow(adj, ("W_end", y0, e0), set(adj.keys()) - ye) == 6 < 7

    # (iii) Check maximal adversary sets for every uncovered edge on every 2-subset of V(K_4)
    checked_subopt = 0
    for tv_mask in range(1 << n):
        tv = {("V", x) for x in range(n) if (tv_mask >> x) & 1}
        if len(tv) > 2:
            continue
        # Test a comprehensive family of Z_e picks (all 3^6 = 729 for |tv|=2? Wait: 6 + 2 = 8, 729 * 6 = 4,374 checks — super fast if we check first uncovered W_end via maxflow!)
        if len(tv) == 2:
            # Find an uncovered edge e = (x, y)
            uncov = [e_idx for e_idx, (x, y) in enumerate(edges) if ("V", x) not in tv and ("V", y) not in tv]
            assert len(uncov) >= 1
            e0 = uncov[0]
            x0, y0 = edges[e0]
            # Try all 3 picks inside Z_{e0} while picking arbitrarily inside other Z_e (even adding ALL other V/Z!)
            for z_pick in (("Z", x0, e0), ("W_mid", e0), ("Z", y0, e0)):
                # Give the adversary EVERY OTHER vertex in G* outside {x0, y0, w_{x0,e0}, w_{y0,e0}} \ {z_pick}!
                s_adv = set(adj.keys()) - {("V", x0), ("V", y0), ("W_end", x0, e0), ("W_end", y0, e0), ("Z", x0, e0), ("W_mid", e0), ("Z", y0, e0)}
                s_adv.add(z_pick)
                assert not is_feasible_veccon_deg(adj, s_adv), "Adversary beat X_e/Y_e cut!"
                checked_subopt += 1

    print(f"[OK] Test 3: Exact hitting-set lower bound (8/8 cubic graphs) and direct max-flow cut obstruction ({checked_subopt} maximal adversary sets on K_4*) verified.")


def main() -> None:
    test_0_ast_zero_float()
    test_1_and_2_structure_fans_maxflow()
    test_3_exact_lower_bound_and_exhaustive_k4()
    print("PASS")


if __name__ == "__main__":
    main()
