import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float constant disallowed")
        elif isinstance(node, ast.BinOp) and not isinstance(node.op, allowed_binops):
            raise AssertionError("disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and not isinstance(node.op, allowed_binops):
            raise AssertionError("disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("bitwise Invert disallowed")
    assert imports == {"ast", "sys"}, "bad imports: " + str(imports)
    print("AST_AUDIT_OK nodes=" + str(node_count))


def sub_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    if a == 0:
        return b
    if b == 0:
        return a
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a


def exact_div_assert(num, den):
    assert den > 0
    neg = False
    if num < 0:
        neg = True
        num = -num
    if num == 0:
        return 0
    step = den
    mult = 1
    while step + step <= num:
        step = step + step
        mult = mult + mult
    q = 0
    rem = num
    while mult > 0:
        if rem >= step:
            rem = rem - step
            q = q + mult
        if mult == 1:
            break
        half_m = 1
        half_s = den
        while half_m + half_m < mult:
            half_m = half_m + half_m
            half_s = half_s + half_s
        mult = half_m
        step = half_s
    assert rem == 0, "inexact division"
    if neg:
        q = -q
    return q


def reduce_frac(num, den):
    assert den > 0
    if num == 0:
        return (0, 1)
    g = sub_gcd(num, den)
    return (exact_div_assert(num, g), exact_div_assert(den, g))


def is_simple(n, edges):
    seen = set()
    for e in edges:
        u, v = e[0], e[1]
        if u < 0 or u >= n or v < 0 or v >= n or u == v:
            return False
        key = (u, v) if u < v else (v, u)
        if key in seen:
            return False
        seen.add(key)
    return True


def is_connected(n, edges):
    if n <= 1:
        return True
    adj = []
    i = 0
    while i < n:
        adj.append([])
        i += 1
    for e in edges:
        u, v = e[0], e[1]
        adj[u].append(v)
        adj[v].append(u)
    seen = set([0])
    stack = [0]
    while len(stack) > 0:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def is_bipartite(n, edges):
    adj = []
    color = []
    i = 0
    while i < n:
        adj.append([])
        color.append(-1)
        i += 1
    for e in edges:
        u, v = e[0], e[1]
        adj[u].append(v)
        adj[v].append(u)
    s = 0
    while s < n:
        if color[s] == -1:
            color[s] = 0
            stack = [s]
            while len(stack) > 0:
                x = stack.pop()
                nx = 1 - color[x]
                for y in adj[x]:
                    if color[y] == -1:
                        color[y] = nx
                        stack.append(y)
                    elif color[y] != nx:
                        return False
        s += 1
    return True


def spanning_tree_split(n, edges):
    adj = []
    i = 0
    while i < n:
        adj.append([])
        i += 1
    for idx in range(len(edges)):
        u, v = edges[idx][0], edges[idx][1]
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    seen = set([0])
    tree_idx = set()
    queue = [0]
    head = 0
    while head < len(queue):
        x = queue[head]
        head += 1
        for pair in adj[x]:
            y, idx = pair[0], pair[1]
            if y not in seen:
                seen.add(y)
                tree_idx.add(idx)
                queue.append(y)
    assert len(seen) == n
    assert len(tree_idx) == n - 1
    tree_edges = []
    non_tree_edges = []
    for idx in range(len(edges)):
        if idx in tree_idx:
            tree_edges.append(edges[idx])
        else:
            non_tree_edges.append(edges[idx])
    return (tree_edges, non_tree_edges)


def scg_banzhaf_exact(n, edges, watch_idxs):
    # Computes |W(G)|, D(G), and exact eta[idx] for idx in watch_idxs using
    # iterative backtracking with O(n+m) Tarjan bridge detection per connected subgraph.
    m = len(edges)
    w_count = 0
    eta = []
    i = 0
    while i < m:
        eta.append(0)
        i += 1

    # Prebuild adjacency slot lists for chosen edges
    adj = []
    i = 0
    while i < n:
        adj.append([])
        i += 1

    def tarjan_and_count(num_chosen):
        nonlocal w_count
        disc = []
        low = []
        i = 0
        while i < n:
            disc.append(0)
            low.append(0)
            i += 1
        timer = [0]
        bridges = []
        visited = [0]

        def tdfs(u, pe):
            timer[0] = timer[0] + 1
            disc[u] = timer[0]
            low[u] = timer[0]
            visited[0] = visited[0] + 1
            for pair in adj[u]:
                v, eidx = pair[0], pair[1]
                if eidx == pe:
                    continue
                if disc[v] == 0:
                    tdfs(v, eidx)
                    if low[v] < low[u]:
                        low[u] = low[v]
                    if low[v] > disc[u]:
                        bridges.append(eidx)
                else:
                    if disc[v] < low[u]:
                        low[u] = disc[v]

        tdfs(0, -1)
        if visited[0] == n:
            w_count = w_count + 1
            for bidx in bridges:
                eta[bidx] = eta[bidx] + 1

    def dfs(pos, num_chosen):
        if pos == m:
            if num_chosen >= n - 1:
                tarjan_and_count(num_chosen)
            return
        if num_chosen + (m - pos) >= n - 1:
            dfs(pos + 1, num_chosen)
        u, v = edges[pos][0], edges[pos][1]
        adj[u].append((v, pos))
        adj[v].append((u, pos))
        dfs(pos + 1, num_chosen + 1)
        adj[u].pop()
        adj[v].pop()

    dfs(0, 0)
    d_val = 0
    for val in eta:
        d_val = d_val + val
    assert d_val >= 1
    out = {}
    for idx in watch_idxs:
        out[idx] = eta[idx]
    return (w_count, out, d_val)


def count_css_direct(n, edges):
    if n <= 1:
        return 1
    if not is_connected(n, edges):
        return 0
    m = len(edges)
    w_count = 0

    def find_root(parent, x):
        while parent[x] != x:
            x = parent[x]
        return x

    chosen = []

    def dfs(pos):
        nonlocal w_count
        if pos == m:
            if len(chosen) < n - 1:
                return
            parent = []
            k = 0
            while k < n:
                parent.append(k)
                k += 1
            comps = n
            for idx in chosen:
                e = edges[idx]
                ru = find_root(parent, e[0])
                rv = find_root(parent, e[1])
                if ru != rv:
                    parent[ru] = rv
                    comps = comps - 1
            if comps == 1:
                w_count = w_count + 1
            return
        if len(chosen) + (m - pos) >= n - 1:
            dfs(pos + 1)
        chosen.append(pos)
        dfs(pos + 1)
        chosen.pop()

    dfs(0)
    return w_count


def verify_reduction(name, n, edges, check_full_h=False):
    assert is_simple(n, edges), "not simple: " + name
    true_w = count_css_direct(n, edges)
    if n <= 1:
        assert true_w == 1
        return 0
    if not is_connected(n, edges):
        assert true_w == 0
        return 0
    bip = is_bipartite(n, edges)
    tree_edges, non_tree = spanning_tree_split(n, edges)
    r = len(non_tree)
    # Build G_0, G_1, ..., G_r where G_i = G \ {f_1, ..., f_i}
    graphs = []
    i = 0
    while i <= r:
        g_edges = list(tree_edges)
        j = i
        while j < r:
            g_edges.append(non_tree[j])
            j += 1
        assert is_simple(n, g_edges)
        assert is_connected(n, g_edges)
        if bip:
            assert is_bipartite(n, g_edges)
        graphs.append(g_edges)
        i += 1
    assert len(graphs[r]) == n - 1
    # Run backward induction from i = r down to 1
    cur_w = 1
    assert count_css_direct(n, graphs[r]) == 1

    i = r
    while i >= 1:
        g_prev = graphs[i - 1]
        g_curr = graphs[i]
        # Note: in graphs[i-1], the edge f_i = non_tree[i-1] is at index (n - 1)
        f_idx = n - 1
        assert g_prev[f_idx] == non_tree[i - 1]
        # Attach pendant bridge e_i = (0, n)
        h_edges = list(g_prev) + [(0, n)]
        e_idx = len(h_edges) - 1
        assert is_simple(n + 1, h_edges)
        assert is_connected(n + 1, h_edges)
        if bip:
            assert is_bipartite(n + 1, h_edges)

        w_h, eta_map, d_h = scg_banzhaf_exact(n + 1, h_edges, [e_idx, f_idx])
        w_prev = count_css_direct(n, g_prev)
        w_curr = cur_w
        assert w_curr == count_css_direct(n, g_curr)
        # Lemma 2(2)
        assert w_h == w_prev
        assert eta_map[e_idx] == w_prev
        assert eta_map[f_idx] == w_prev - 2 * w_curr
        # Lemma 2(3) with reduced exact rationals
        pe, qe = reduce_frac(eta_map[e_idx], d_h)
        pf, qf = reduce_frac(eta_map[f_idx], d_h)
        den = pe * qf - pf * qe
        assert den > 0
        num = w_curr * (2 * pe * qf)
        next_w = exact_div_assert(num, den)
        assert next_w == w_prev
        # Also unreduced check
        assert (eta_map[e_idx] - eta_map[f_idx]) == 2 * w_curr
        assert next_w * (eta_map[e_idx] - eta_map[f_idx]) == w_curr * (2 * eta_map[e_idx])
        cur_w = next_w
        i = i - 1

    assert cur_w == true_w
    return r


def all_labeled_connected_graphs(n):
    pairs = []
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            pairs.append((i, j))
            j += 1
        i += 1
    out = []
    chosen = []

    def dfs(pos):
        if pos == len(pairs):
            if len(chosen) >= n - 1 and is_connected(n, chosen):
                out.append(list(chosen))
            return
        dfs(pos + 1)
        chosen.append(pairs[pos])
        dfs(pos + 1)
        chosen.pop()

    dfs(0)
    return out


def main():
    ast_audit(sys.argv[0])

    # 1. Exhaustive check over ALL labeled connected simple graphs on n = 2, 3, 4
    # Counts: n=2 -> 1, n=3 -> 4, n=4 -> 38 (total 43 labeled connected graphs)
    counts = {}
    total_steps = 0
    for n in [2, 3, 4]:
        gs = all_labeled_connected_graphs(n)
        counts[n] = len(gs)
        for idx in range(len(gs)):
            total_steps = total_steps + verify_reduction("n" + str(n) + "_" + str(idx), n, gs[idx])
    assert counts[2] == 1 and counts[3] == 4 and counts[4] == 38
    print("EXHAUSTIVE_N234_OK n2=1 n3=4 n4=38 steps=" + str(total_steps))

    # 2. Structured graphs (trees, bipartite planar, non-planar bipartite, non-bipartite, disconnected)
    structured = [
        ("single_vertex", 1, []),
        ("disconnected_2", 2, []),
        ("disconnected_C3_K2", 5, [(0, 1), (1, 2), (2, 0), (3, 4)]),
        ("P3_tree", 3, [(0, 1), (1, 2)]),
        ("K13_star", 4, [(0, 1), (0, 2), (0, 3)]),
        ("C4_bip_planar", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C6_bip_planar", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]),
        ("K23_bip_planar", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
        (
            "grid_2x3_bip_planar",
            6,
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)],
        ),
        (
            "barbell_K3_K3",
            6,
            [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3)],
        ),
        (
            "wheel_W4",
            5,
            [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3)],
        ),
        (
            "K33_bip_nonplanar",
            6,
            [
                (0, 3),
                (0, 4),
                (0, 5),
                (1, 3),
                (1, 4),
                (1, 5),
                (2, 3),
                (2, 4),
                (2, 5),
            ],
        ),
        (
            "grid_2x4_bip_planar",
            8,
            [
                (0, 1),
                (1, 2),
                (2, 3),
                (4, 5),
                (5, 6),
                (6, 7),
                (0, 4),
                (1, 5),
                (2, 6),
                (3, 7),
            ],
        ),
        (
            "K5_complete",
            5,
            [
                (0, 1),
                (0, 2),
                (0, 3),
                (0, 4),
                (1, 2),
                (1, 3),
                (1, 4),
                (2, 3),
                (2, 4),
                (3, 4),
            ],
        ),
    ]
    s_steps = 0
    for name, n, edges in structured:
        s_steps = s_steps + verify_reduction(name, n, edges)
    print("STRUCTURED_OK count=" + str(len(structured)) + " steps=" + str(s_steps))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
