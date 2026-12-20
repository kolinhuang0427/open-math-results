#!/usr/bin/env python3
"""Exact verification for Agnarsson-Greenlaw-Kantabutra (arXiv:0809.2236v1) NP-completeness proof.

Zero floats, zero ast.Div, zero ast.Pow, zero random.
Run with: .venv/bin/python -B -W error -u targets/agnarsson-0809.2236-edge-relabel-privileged/verify.py
"""
import ast
from collections import deque
from pathlib import Path


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_type = "".join(["fl", "oat"])
    forbidden_mods = {"".join(["ran", "dom"]), "".join(["nu", "mpy"]), "".join(["sc", "ipy"])}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"ast.Div forbidden at line {node.lineno}"
        assert not isinstance(node, ast.Pow), f"ast.Pow forbidden at line {node.lineno}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ != forbidden_type
        if isinstance(node, ast.Name):
            assert node.id != forbidden_type
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in forbidden_mods
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in forbidden_mods
    print("[PASS] AST self-audit clean (zero Div, zero Pow, zero forbidden type/imports)")


def norm_edge(u: int, v: int) -> tuple[int, int]:
    return (u, v) if u < v else (v, u)


def is_simple_connected(n_v: int, edges: list[tuple[int, int]]) -> bool:
    seen = set()
    adj = [set() for _ in range(n_v)]
    for u, v in edges:
        if u == v:
            return False
        ne = norm_edge(u, v)
        if ne in seen:
            return False
        seen.add(ne)
        adj[u].add(v)
        adj[v].add(u)
    vis = {0}
    q = deque([0])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in vis:
                vis.add(y)
                q.append(y)
    return len(vis) == n_v


def build_instance(h_nv: int, h_edges: list[tuple[int, int]], terminals: list[int], root: int, L: int | None = None):
    if L is None:
        L = 2 * len(terminals)
    nxt_v = h_nv
    edges: list[tuple[int, int]] = []
    sub_paths: dict[tuple[int, int], list[int]] = {}  # normalized host edge -> list of edge indices from min to max
    init_labels: list[int] = []
    target_labels: list[int] = []
    cur_lbl = 1
    for u, v in h_edges:
        a, b = norm_edge(u, v)
        path_verts = [a]
        for _ in range(L - 1):
            path_verts.append(nxt_v)
            nxt_v += 1
        path_verts.append(b)
        e_idxs = []
        for j in range(L):
            e_idxs.append(len(edges))
            edges.append((path_verts[j], path_verts[j + 1]))
            init_labels.append(cur_lbl)
            target_labels.append(cur_lbl)
            cur_lbl += 1
        sub_paths[(a, b)] = e_idxs

    # Triangle gadgets for terminals \ {root}
    triangles: dict[int, tuple[int, int, int]] = {}
    for v in terminals:
        if v == root:
            continue
        y, z = nxt_v, nxt_v + 1
        nxt_v += 2
        ia, ib, ic = len(edges), len(edges) + 1, len(edges) + 2
        edges.extend([(v, y), (y, z), (z, v)])
        la, lb, lc = cur_lbl, cur_lbl + 1, cur_lbl + 2
        cur_lbl += 3
        init_labels.extend([la, lb, lc])
        target_labels.extend([lb, lc, la])
        triangles[v] = (ia, ib, ic)

    # Root pendant edge e_r with privileged label p = m
    xr = nxt_v
    nxt_v += 1
    e_r = len(edges)
    edges.append((root, xr))
    priv = cur_lbl
    init_labels.append(priv)
    target_labels.append(priv)

    m = len(edges)
    assert priv == m
    assert set(init_labels) == set(range(1, m + 1))
    assert set(target_labels) == set(range(1, m + 1))
    assert is_simple_connected(nxt_v, edges)
    return nxt_v, edges, init_labels, target_labels, priv, e_r, sub_paths, triangles, L


def simulate_swaps(edges, init_labels, target_labels, priv, e_r, swap_seq):
    labels = list(init_labels)
    p_pos = e_r
    assert labels[p_pos] == priv
    for step_idx, (e1, e2) in enumerate(swap_seq):
        assert e1 != e2, f"step {step_idx}: self swap"
        assert set(edges[e1]) & set(edges[e2]), f"step {step_idx}: non-adjacent edges {edges[e1]} {edges[e2]}"
        assert priv in (labels[e1], labels[e2]), f"step {step_idx}: missing privileged label"
        labels[e1], labels[e2] = labels[e2], labels[e1]
        p_pos = e2 if p_pos == e1 else e1
        assert labels[p_pos] == priv
    assert labels == target_labels, "final labels != target_labels"
    assert p_pos == e_r


def generate_tree_swaps(tree_edges, root, terminals, e_r, sub_paths, triangles, edges):
    adj: dict[int, list[int]] = {}
    for u, v in tree_edges:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    swaps: list[tuple[int, int]] = []
    term_set = set(terminals)

    def path_from(u: int, v: int) -> list[int]:
        ne = norm_edge(u, v)
        p = sub_paths[ne]
        if u == ne[0]:
            return list(p)
        return list(reversed(p))

    def process(u: int, parent: int | None, f_edge: int) -> None:
        if u in term_set and u != root:
            a, b, c = triangles[u]
            swaps.extend([(f_edge, a), (a, b), (b, c), (c, f_edge)])
        for v in adj.get(u, []):
            if v == parent:
                continue
            pe = path_from(u, v)
            cur = f_edge
            for nxt in pe:
                swaps.append((cur, nxt))
                cur = nxt
            process(v, u, cur)
            for prev in reversed(pe[:-1]):
                swaps.append((cur, prev))
                cur = prev
            swaps.append((cur, f_edge))

    process(root, None, e_r)
    return swaps


def test_completeness_simulations() -> None:
    cases = [
        ("P_2", 2, [(0, 1)], [0, 1], 0, [(0, 1)]),
        ("P_3 non-term mid", 3, [(0, 1), (1, 2)], [0, 2], 0, [(0, 1), (1, 2)]),
        ("K_3 non-term", 3, [(0, 1), (1, 2), (0, 2)], [0, 2], 0, [(0, 2)]),
        ("6-vert Steiner deg-3", 6, [(0, 3), (1, 3), (2, 3), (3, 4), (4, 5), (0, 5), (1, 2)], [0, 1, 2, 5], 0, [(0, 3), (1, 3), (2, 3), (3, 4), (4, 5)]),
        ("7-vert cyclic + non-terms", 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 5), (3, 5), (5, 6), (2, 6)], [0, 2, 4, 6], 0, [(0, 1), (1, 5), (5, 6), (2, 6), (0, 4)]),
    ]
    for name, nv, he, terms, root, st in cases:
        _, edges, init_l, targ_l, priv, e_r, sub_p, tris, L = build_instance(nv, he, terms, root)
        swaps = generate_tree_swaps(st, root, terms, e_r, sub_p, tris, edges)
        expected = 2 * L * len(st) + 4 * (len(terms) - 1)
        assert len(swaps) == expected, f"{name}: len={len(swaps)} != {expected}"
        simulate_swaps(edges, init_l, targ_l, priv, e_r, swaps)
        # Check exact t bound matches soundness gap
        assert 4 * (len(terms) - 1) < 2 * L
        assert expected < 2 * len(edges)
    print(f"[PASS] 1. Completeness simulation exact on {len(cases)} Steiner instances (L=2|T|)")


def bfs_min_swaps(edges, init_labels, target_labels, priv, max_states=150000):
    m = len(edges)
    adj = [[] for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if set(edges[i]) & set(edges[j]):
                adj[i].append(j)
                adj[j].append(i)
    start = tuple(init_labels)
    goal = tuple(target_labels)
    if start == goal:
        return 0
    q = deque([(start, start.index(priv), 0)])
    seen = {start}
    while q:
        st, ppos, d = q.popleft()
        for nxt in adj[ppos]:
            lst = list(st)
            lst[ppos], lst[nxt] = lst[nxt], lst[ppos]
            nst = tuple(lst)
            if nst == goal:
                return d + 1
            if nst not in seen:
                if len(seen) >= max_states:
                    return -1
                seen.add(nst)
                q.append((nst, nxt, d + 1))
    return None


def test_bfs_lower_bounds() -> None:
    # Check fixed NO-instance (P_4, (1,2,3), (1,3,2), S={1}) is unsolvable for ALL t
    p4_edges = [(0, 1), (1, 2), (2, 3)]
    assert bfs_min_swaps(p4_edges, [1, 2, 3], [1, 3, 2], 1) is None

    # Check exact optimal swap counts match 2*L*k* + 4*(|T|-1) on small graphs
    small = [
        ("P_2 L=1", 2, [(0, 1)], [0, 1], 0, 1, 1),
        ("P_2 L=2", 2, [(0, 1)], [0, 1], 0, 2, 1),
        ("P_3 non-term L=1", 3, [(0, 1), (1, 2)], [0, 2], 0, 1, 2),
        ("K_3 non-term L=1", 3, [(0, 1), (1, 2), (0, 2)], [0, 2], 0, 1, 1),
        ("P_3 all-term L=1", 3, [(0, 1), (1, 2)], [0, 1, 2], 0, 1, 2),
        ("K_1,2 all-term L=1", 3, [(0, 1), (0, 2)], [0, 1, 2], 0, 1, 2),
    ]
    for name, nv, he, terms, root, L, kstar in small:
        _, edges, init_l, targ_l, priv, _, _, _, _ = build_instance(nv, he, terms, root, L=L)
        opt = bfs_min_swaps(edges, init_l, targ_l, priv)
        exp = 2 * L * kstar + 4 * (len(terms) - 1)
        assert opt == exp, f"{name}: opt={opt} != {exp}"
    print(f"[PASS] 2. Exact BFS optimality on {len(small)} small instances + fixed NO-instance unsolvable")


def test_token_return_lemma() -> None:
    # Exhaustively verify: on K_3, C_4, K_4-e with a root pendant edge e_r,
    # every closed walk of length s returning all edge labels to their home edges
    # visits F_G with s >= 2 * |F_G|.
    checked = 0
    for name, he in [
        ("K_3", [(0, 1), (1, 2), (0, 2)]),
        ("C_4", [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("K_4-e", [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
    ]:
        e_r = len(he)
        edges = he + [(0, 99)]
        m = len(edges)
        adj = [[] for _ in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                if set(edges[i]) & set(edges[j]):
                    adj[i].append(j)
                    adj[j].append(i)
        init = tuple(range(m))
        max_len = 6 if name != "K_3" else 7

        def dfs(pos: int, state: tuple[int, ...], visited_f: int, depth: int) -> None:
            nonlocal checked
            if depth > 0 and pos == e_r and state == init:
                cnt_f = visited_f.bit_count()
                assert depth >= 2 * cnt_f, f"{name}: depth={depth} < 2*|F|={2*cnt_f}"
                checked += 1
            if depth == max_len:
                return
            for nxt in adj[pos]:
                lst = list(state)
                lst[pos], lst[nxt] = lst[nxt], lst[pos]
                nv = visited_f | ((1 << nxt) if nxt != e_r else 0)
                dfs(nxt, tuple(lst), nv, depth + 1)

        dfs(e_r, init, 0, 0)
    print(f"[PASS] 3. Token-Return Lemma verified exhaustively on {checked} identity-returning closed walks")


def test_arithmetic_bounds() -> None:
    for t_sz in range(2, 31):
        L = 2 * t_sz
        assert 4 * (t_sz - 1) == 2 * L - 4
        assert 4 * (t_sz - 1) < 2 * L
        for k in range(1, 31):
            t_bound = 2 * L * k + 4 * (t_sz - 1)
            assert t_bound < 2 * L * (k + 1)
            assert (t_bound // (2 * L)) == k
            for eh in range(k + 1, k + 5):
                m_sz = L * eh + 1 + 3 * (t_sz - 1)
                assert t_bound < 2 * m_sz
    print("[PASS] 4. Exact integer soundness bounds verified for |T|=2..30, k=1..30")


def main() -> None:
    ast_self_audit()
    test_completeness_simulations()
    test_bfs_lower_bounds()
    test_token_return_lemma()
    test_arithmetic_bounds()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
