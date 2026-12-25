"""Exact zero-float verifier for Manyem (2008) Conjecture 2.6 proof."""

import ast
import collections
import pathlib


def ast_audit(path):
    src = pathlib.Path(path).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    bad_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            floats.append((node.lineno, repr(node.value)))
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex", "Decimal", "Fraction"):
            bad_calls.append((node.lineno, node.func.id))
    assert not floats and not divs and not bad_calls, (floats, divs, bad_calls)


def is_simple_dag(n, edges, s, t):
    assert 0 <= s < n and 0 <= t < n and s != t
    assert (s, t) not in edges
    assert len(edges) == len(set(edges))
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
    adj = collections.defaultdict(list)
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = collections.deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return len(order) == n


def all_vertices_on_st_path(n, edges, s, t):
    fwd = collections.defaultdict(list)
    rev = collections.defaultdict(list)
    for u, v in edges:
        fwd[u].append(v)
        rev[v].append(u)

    def bfs(start, g):
        seen = {start}
        q = collections.deque([start])
        while q:
            u = q.popleft()
            for v in g[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        return seen

    return bfs(s, fwd) == set(range(n)) and bfs(t, rev) == set(range(n))


def max_flow_unit(n, edges, s, t, undirected=False):
    cap = collections.defaultdict(int)
    adj = collections.defaultdict(set)
    for u, v in edges:
        cap[(u, v)] += 1
        adj[u].add(v)
        adj[v].add(u)
        if undirected:
            cap[(v, u)] += 1
    flow = 0
    while True:
        parent = {s: None}
        q = collections.deque([s])
        while q and t not in parent:
            u = q.popleft()
            for v in adj[u]:
                if v not in parent and cap[(u, v)] > 0:
                    parent[v] = u
                    q.append(v)
        if t not in parent:
            break
        v = t
        while v != s:
            u = parent[v]
            cap[(u, v)] -= 1
            cap[(v, u)] += 1
            v = u
        flow += 1
    return flow


def eval_phi1_to_phi5(n, edges, P):
    G = set(edges)
    s = 0
    phi1 = all((s, w) in G for (_, _, w) in P)
    by_ij = collections.defaultdict(set)
    for i, j, w in P:
        if (i, j) in G:
            by_ij[(i, j)].add(w)
    phi2 = all(len(ws) <= 1 for ws in by_ij.values())
    phi3 = all(x != y for (x, y, _) in P)
    by_w = collections.defaultdict(set)
    for x, y, w in P:
        by_w[w].add((x, y))
    phi4 = True
    for w, pairs in by_w.items():
        for u1, u2 in pairs:
            for v2, u3 in pairs:
                if u2 == v2 and (u1, u3) not in pairs:
                    phi4 = False
    phi5_eq219 = True
    phi5_eq220 = True
    for z1, z2, w in P:
        has_mid = any((z1, z3) in by_w[w] and (z3, z2) in by_w[w] for z3 in range(n))
        if not has_mid and (z1, z2) not in G:
            phi5_eq219 = False
        for z3 in range(n):
            c1 = ((z1, z3) in by_w[w]) or ((z1, z2) in G)
            c2 = ((z3, z2) in by_w[w]) or ((z1, z2) in G)
            if not (c1 and c2):
                phi5_eq220 = False
    return phi1, phi2, phi3, phi4, phi5_eq219, phi5_eq220


def check_theorem1():
    for k in range(0, 6):
        n = 3 * k + 6
        s, t = 0, n - 1
        edges = [(s, 1), (1, t)]
        gadgets = []
        for r in range(1, k + 2):
            wr, wrp, vr = 3 * r - 1, 3 * r, 3 * r + 1
            edges.extend([(s, wr), (s, wrp), (wr, vr), (wrp, vr), (vr, t)])
            gadgets.append((wr, wrp, vr))
        assert is_simple_dag(n, edges, s, t)
        assert all_vertices_on_st_path(n, edges, s, t)
        P0 = {(1, t, 1)}
        assert eval_phi1_to_phi5(n, edges, P0) == (True, True, True, True, True, True)
        # Adversarial choices of k-element subset X
        for start in range(0, min(k + 1, 3)):
            X = set()
            for idx in range(k):
                g_idx = (start + idx) % len(gadgets)
                X.add(gadgets[g_idx][idx % 3])
            U = {s, t} | X
            missed = [g for g in gadgets if not (set(g) & U)]
            assert missed, f"pigeonhole failed for k={k}"
            wr, wrp, vr = missed[0]
            P1 = P0 | {(wr, vr, wr), (wr, vr, wrp)}
            assert eval_phi1_to_phi5(n, edges, P1) == (True, False, True, True, True, True)
            assert {tr for tr in P0 if set(tr).issubset(U)} == {tr for tr in P1 if set(tr).issubset(U)}
            # Full-path remark variant
            P1_ext = P0 | {
                (wr, vr, wr), (wr, t, wr), (vr, t, wr),
                (wrp, vr, wrp), (wrp, t, wrp), (vr, t, wrp),
            }
            p1, p2, p3, p4, p5_219, _ = eval_phi1_to_phi5(n, edges, P1_ext)
            assert (p1, p2, p3, p4, p5_219) == (True, False, True, True, True)
            assert {tr for tr in P0 if set(tr).issubset(U)} == {tr for tr in P1_ext if set(tr).issubset(U)}
    print("THEOREM1_OK k=0..5")


def build_g2(L):
    n = 2 * L + 2
    s, t = 0, n - 1
    p1 = [i for i in range(1, L + 1)]
    p2 = [L + i for i in range(1, L + 1)]
    edges = [(s, p1[0]), (s, p2[0]), (p1[-1], t), (p2[-1], t)]
    for i in range(L - 1):
        edges.append((p1[i], p1[i + 1]))
        edges.append((p2[i], p2[i + 1]))
    return n, s, t, p1, p2, set(edges)


def check_theorem2():
    cases = [(1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2), (3, 1)]
    checked_rewires = 0
    for a, k in cases:
        L = 4 * (a + k) + 2
        n, s, t, p1, p2, g2 = build_g2(L)
        assert is_simple_dag(n, g2, s, t)
        assert all_vertices_on_st_path(n, g2, s, t)
        assert max_flow_unit(n, g2, s, t, undirected=False) == 2
        assert max_flow_unit(n, g2, s, t, undirected=True) == 2
        # Check adversarial U patterns hitting up to 2(a+k) internal vertices
        num_pairs = 2 * (a + k) + 1
        adv_sets = [
            set(p1[2 * q] for q in range(min(2 * (a + k), num_pairs))),
            set(p2[2 * q + 1] for q in range(min(2 * (a + k), num_pairs))),
            set(p1[2 * q] for q in range(a + k)) | set(p2[2 * q + 1] for q in range(a + k)),
            set(range(1, 2 * (a + k) + 1)),
            set(p1[2 * q] for q in range(max(0, num_pairs - 2))) | ({p2[0]} if a + k > 0 else set()),
        ]
        for U_int in adv_sets:
            assert len(U_int) <= 2 * (a + k)
            U = {s, t} | U_int
            cand1 = [q for q in range(num_pairs) if p1[2 * q] not in U and p1[2 * q + 1] not in U]
            cand2 = [q for q in range(num_pairs) if p2[2 * q] not in U and p2[2 * q + 1] not in U]
            assert cand1 and cand2
            q1, q2 = cand1[0], cand2[0]
            u1, w1 = p1[2 * q1], p1[2 * q1 + 1]
            u2, w2 = p2[2 * q2], p2[2 * q2 + 1]
            assert len({u1, w1, u2, w2}) == 4
            assert (u1, u2) not in g2 and (w_check := (w2, w1)) not in g2
            gp = (g2 - {(u1, w1)}) | {(u1, u2), w_check}
            assert is_simple_dag(n, gp, s, t)
            assert all_vertices_on_st_path(n, gp, s, t)
            # Explicit topological order check
            topo = (
                [s]
                + p1[: 2 * q1 + 1]
                + p2[: 2 * q2 + 1]
                + [p2[2 * q2 + 1]]
                + p1[2 * q1 + 1 :]
                + p2[2 * q2 + 2 :]
                + [t]
            )
            assert len(topo) == n and set(topo) == set(range(n))
            pos = {v: idx for idx, v in enumerate(topo)}
            for x, y in gp:
                assert pos[x] < pos[y]
            # Explicit cut (S, T) check (directed and undirected)
            S = {s} | set(p1[: 2 * q1 + 1]) | set(p2[: 2 * q2 + 1])
            T = set(range(n)) - S
            cut_dir = [(x, y) for (x, y) in gp if x in S and y in T]
            cut_undir = [(x, y) for (x, y) in gp if (x in S) != (y in S)]
            assert cut_dir == [(u2, w2)]
            assert cut_undir == [(u2, w2)]
            assert max_flow_unit(n, gp, s, t, undirected=False) == 1
            assert max_flow_unit(n, gp, s, t, undirected=True) == 1
            # Agreement on U x U
            g2_u = {(x, y) for (x, y) in g2 if x in U and y in U}
            gp_u = {(x, y) for (x, y) in gp if x in U and y in U}
            assert g2_u == gp_u
            checked_rewires += 1
    print(f"THEOREM2_OK cases={len(cases)} rewires={checked_rewires}")


if __name__ == "__main__":
    ast_audit(__file__)
    print("AST_CLEAN_OK")
    check_theorem1()
    check_theorem2()
    print("ALL_CHECKS_PASSED")
