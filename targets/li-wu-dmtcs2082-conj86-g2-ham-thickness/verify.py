"""Pure-integer exact verifier for li-wu-dmtcs2082-conj86-g2-ham-thickness.

Uses strictly exact integer arithmetic (zero floats, zero complex, zero
Decimal/Fraction, zero `/`, `//`, `%`, `**`, `divmod`, `pow`, `round`).
All AST restrictions are enforced by `ast_self_audit()` at startup.

Verifies:
1. For `G_n` (`n = 9..16`): connectedness, exact all-pairs BFS distances, exact `G_n^2`,
   explicit Hamiltonian cycle `C` in `G_n^2`, `deg_{G_n^2}(t_i) == 2` with
   `N_{G_n^2}(t_i) == {s_i, x_i}`, and `d_{G_n}(t_i, t_j) == 5 > 2` for `i != j`.
2. For `G_9, G_10, G_11, G_12` (and `S_4` on 12 vertices): exhaustive bitmask-DP proof
   (checking the definition of 2-thick Hamiltonian vertex ordering directly, without
   relying on the pigeonhole shortcut!) that `G^2` has NO 2-thick Hamiltonian vertex
   ordering (`G^2 not in F^2`).
3. For `S_m` (`m = 3..6`, `3m` vertices): connectedness, exact `S_m^2`, explicit Hamiltonian
   cycle in `S_m^2`, and independent set `{t_1, ..., t_m}` of `m` degree-2 vertices.
"""

import ast
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    forbidden_names = {
        "float", "complex", "Decimal", "Fraction",
        "divmod", "pow", "round", "eval", "exec", "compile", "__import__",
    }
    allowed_imports = {"ast", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"float const: {node.value}"
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            raise AssertionError(f"forbidden BinOp: {type(node.op).__name__} line {node.lineno}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_ops):
            raise AssertionError(f"forbidden AugAssign: {type(node.op).__name__} line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"forbidden Name: {node.id} line {node.lineno}")
    print("AST_SELF_AUDIT=PASS")


def build_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def bfs_distances(n, adj):
    dist = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        queue = [s]
        head = 0
        while head < len(queue):
            u = queue[head]
            head = head + 1
            for w in adj[u]:
                if d[w] == -1:
                    d[w] = d[u] + 1
                    queue.append(w)
        assert all(x >= 0 for x in d), "graph disconnected"
        dist.append(d)
    return dist


def build_square(n, dist):
    g2 = [set() for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u != v and dist[u][v] <= 2:
                g2[u].add(v)
    return g2


def check_ham_cycle(n, g2, cyc):
    assert len(cyc) == n
    assert set(cyc) == set(range(n))
    for i in range(n - 1):
        assert cyc[i + 1] in g2[cyc[i]], f"missing edge {cyc[i]}-{cyc[i+1]}"
    assert cyc[0] in g2[cyc[n - 1]], f"missing closing edge {cyc[n-1]}-{cyc[0]}"


def has_2thick_ham_ordering(n, g2):
    # Exact check of Li-Wu definition:
    # pi[i] adjacent to pi[i+1] for 0 <= i < n - 1, and
    # |N_{g2}(pi[i]) cap {pi[i+1], ..., pi[n-1]}| >= min(2, n - 1 - i) for 0 <= i < n.
    full = (1 << n) - 1
    nb_mask = [0] * n
    for u in range(n):
        mk = 0
        for w in g2[u]:
            mk = mk | (1 << w)
        nb_mask[u] = mk
    dead = set()

    def dfs(used, last, pos):
        if pos == n:
            return True
        key = (used, last)
        if key in dead:
            return False
        rem = full ^ used
        cand = rem & nb_mask[last]
        need = 2 if (n - 1 - pos) >= 2 else (n - 1 - pos)
        while cand:
            lb = cand & (0 - cand)
            w = lb.bit_length() - 1
            cand = cand ^ lb
            after = rem ^ lb
            fwd = (nb_mask[w] & after).bit_count()
            if fwd >= need:
                if dfs(used | lb, w, pos + 1):
                    return True
        dead.add(key)
        return False

    need0 = 2 if (n - 1) >= 2 else (n - 1)
    for s in range(n):
        lb = 1 << s
        after = full ^ lb
        if (nb_mask[s] & after).bit_count() >= need0:
            if dfs(lb, s, 1):
                return True
    return False


def build_gn(n):
    # Vertices: 0,1,2 = x_1,x_2,x_3; 3,4,5 = s_1,s_2,s_3; 6,7,8 = t_1,t_2,t_3; 9..n-1 = leaves at x_1.
    assert n >= 9
    edges = [(0, 1), (1, 2), (2, 0), (0, 3), (3, 6), (1, 4), (4, 7), (2, 5), (5, 8)]
    for j in range(9, n):
        edges.append((0, j))
    cyc = [6, 3] + list(range(9, n)) + [1, 7, 4, 2, 8, 5, 0]
    return edges, cyc, [6, 7, 8], [3, 4, 5], [0, 1, 2]


def build_sm(m):
    # Vertices: 0..m-1 = x_i; m..2m-1 = s_i; 2m..3m-1 = t_i.
    assert m >= 3
    n = 3 * m
    edges = []
    for i in range(m):
        nxt = 0 if i == m - 1 else i + 1
        edges.append((i, nxt))
    for i in range(m):
        edges.append((i, m + i))
        edges.append((m + i, 2 * m + i))
    cyc = [2 * m, m]
    for i in range(1, m):
        cyc.append(i)
        cyc.append(2 * m + i)
        cyc.append(m + i)
    cyc.append(0)
    return n, edges, cyc, [2 * m + i for i in range(m)], [m + i for i in range(m)], list(range(m))


def verify_gn_family():
    for n in range(9, 17):
        edges, cyc, ts, ss, xs = build_gn(n)
        adj = build_adj(n, edges)
        dist = bfs_distances(n, adj)
        g2 = build_square(n, dist)
        check_ham_cycle(n, g2, cyc)
        for i in range(3):
            assert g2[ts[i]] == {ss[i], xs[i]}
            assert len(g2[ts[i]]) == 2
        for i in range(3):
            for j in range(i + 1, 3):
                assert dist[ts[i]][ts[j]] == 5
                assert ts[j] not in g2[ts[i]]
        if n <= 12:
            assert not has_2thick_ham_ordering(n, g2)
    print("GN_FAMILY=PASS n=9..16 dp_exact_n=9..12")


def verify_sm_family():
    for m in range(3, 7):
        n, edges, cyc, ts, ss, xs = build_sm(m)
        adj = build_adj(n, edges)
        dist = bfs_distances(n, adj)
        g2 = build_square(n, dist)
        check_ham_cycle(n, g2, cyc)
        for i in range(m):
            assert g2[ts[i]] == {ss[i], xs[i]}
            assert len(g2[ts[i]]) == 2
        for i in range(m):
            for j in range(i + 1, m):
                assert dist[ts[i]][ts[j]] >= 5
                assert ts[j] not in g2[ts[i]]
        if m <= 4:
            assert not has_2thick_ham_ordering(n, g2)
    print("SM_FAMILY=PASS m=3..6 dp_exact_m=3..4")


def verify_general_obstruction_lemma():
    # Confirm the 3-vertex degree-2 independent set obstruction directly on the
    # three 10-vertex examples also discovered during screening.
    examples = [
        [(0, 1), (0, 8), (1, 2), (1, 4), (1, 5), (2, 3), (3, 6), (4, 5), (5, 7), (7, 9)],
        [(0, 1), (0, 2), (0, 3), (0, 5), (1, 2), (2, 6), (3, 4), (5, 7), (6, 8), (6, 9)],
        [(0, 1), (0, 2), (0, 4), (0, 7), (1, 9), (2, 3), (2, 7), (3, 5), (3, 6), (4, 8)],
    ]
    cycs = [
        [0, 4, 7, 9, 5, 2, 6, 3, 1, 8],
        [0, 4, 3, 1, 6, 8, 9, 2, 5, 7],
        [0, 8, 4, 2, 5, 6, 3, 7, 1, 9],
    ]
    for edges, cyc in zip(examples, cycs):
        adj = build_adj(10, edges)
        dist = bfs_distances(10, adj)
        g2 = build_square(10, dist)
        check_ham_cycle(10, g2, cyc)
        assert not has_2thick_ham_ordering(10, g2)
    print("EXTRA_10V_EXAMPLES=PASS count=3")


if __name__ == "__main__":
    ast_self_audit()
    verify_gn_family()
    verify_sm_family()
    verify_general_obstruction_lemma()
    print("ALL_CHECKS=PASS")
