"""Exact pure-integer AST-audited verifier for PROOF.md
(Grytczuk, Kierstead, and Pralat, DMTCS 10:3 (2008), 63-74, §4 p. 72:
 r~(S_n, H) <= n * e(H) for every finite simple graph H and integer n >= 1).

Uses ONLY exact integer +, -, * arithmetic (zero floats, complex numbers,
division, floor division, modulo, exponentiation, bitwise, or shift ops):
  1. Verifies Lemma 1 (MCS rank bound r <= D_{k+1}, sum D_j == e(H),
     sum f_k <= e(H)) on ALL 1,024 labeled simple graphs on 5 vertices and
     26 named structured graphs up to 16 vertices (empty0, empty4, plus 24
     nonempty graphs incl. Petersen, Q_4, K_6, K_{4,4}, W_5, 1-subdivision of
     K_4, disconnected graphs).
  2. Runs EXACT exhaustive minimax game-tree DFS (exact_dfs_verify) via the
     abstract memoized (i, r, rdeg) -> (max_edges, max_verts) recurrence over
     ALL possible Painter responses to Builder's MCS strategy on 12 graphs for
     n = 1, 2, 3, verifying the exact vertex cap h + (h-1)(n-1), sharper edge
     bound (n-1) * sum(f_k) + e(H), and target bound n * e(H).
  3. Runs 6 deterministic adversarial Painter strategies (simulate_painter,
     incl. red_last_two) on 14 named graphs (empty0, empty4, petersen, Q3, Q4,
     K5, K5-e, K6, K6-M, K33, K44, prism, W5, subdiv_K4) for n = 1..5 (420
     runs), explicitly checking move legality (no repeated edges/self-loops),
     the final red S_n or induced blue H certificate, vertex cap, and edge
     bounds.
"""
import ast


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast"}
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Pow, ast.Mod,
        ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift, ast.RShift,
    )
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, alias.name
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, node.module
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            ok = (
                isinstance(node.value, (int, str, bytes, bool))
                or node.value is None
            )
            if not ok:
                fconsts += 1
            assert ok, repr(node.value)
        elif isinstance(node, ast.Name):
            assert node.id not in ("fl" + "oat", "comp" + "lex"), node.id
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_ops), type(node.op).__name__
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_ops), type(node.op).__name__
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, node.func.id
            if node.func.id == "open":
                open_calls += 1
    assert fconsts == 0 and open_calls == 1
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


def rem_nonneg(a, m):
    r = a
    while r >= m:
        r -= m
    while r < 0:
        r += m
    return r


def make_graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v and 0 <= u < n and 0 <= v < n
        adj[u].add(v)
        adj[v].add(u)
    return adj


def edge_count(adj):
    s = 0
    for a in adj:
        s += len(a)
    # exact half without division
    m = 0
    while m + m < s:
        m += 1
    assert m + m == s
    return m


def mcs_order_and_check(adj):
    h = len(adj)
    m = edge_count(adj)
    if h == 0:
        return [], [], [], [], 0, 0
    placed = [False] * h
    back_deg = [0] * h
    order = []
    for _ in range(h):
        best_v = -1
        best_d = -1
        for x in range(h):
            if not placed[x]:
                if back_deg[x] > best_d:
                    best_d = back_deg[x]
                    best_v = x
        order.append(best_v)
        placed[best_v] = True
        for u in adj[best_v]:
            if not placed[u]:
                back_deg[u] += 1
    pos = [0] * h
    for i, v in enumerate(order):
        pos[v] = i
    back = [[] for _ in range(h)]
    D = [0] * h
    sum_D = 0
    for i, v in enumerate(order):
        b = [pos[u] for u in adj[v] if pos[u] < i]
        b.sort()
        back[i] = b
        D[i] = len(b)
        sum_D += D[i]
    assert D[0] == 0
    assert sum_D == m
    # Verify Lemma 1: for every i >= 1 and every r = 1..D[i], k = back[i][r-1] satisfies r <= D[k+1]
    f = [0] * h
    for i in range(1, h):
        for r_idx, k in enumerate(back[i]):
            r = r_idx + 1
            assert 0 <= k < i
            assert r <= D[k + 1], (i, r, k, D[k + 1])
            if r > f[k]:
                f[k] = r
    sum_f = 0
    for k in range(h - 1):
        assert f[k] <= D[k + 1]
        sum_f += f[k]
    assert sum_f <= m
    return order, back, D, f, m, sum_f


def build_named_graphs():
    g = {}
    g["empty0"] = make_graph(0, [])
    g["empty4"] = make_graph(4, [])
    g["K2"] = make_graph(2, [(0, 1)])
    g["P3"] = make_graph(3, [(0, 1), (1, 2)])
    g["P4"] = make_graph(4, [(0, 1), (1, 2), (2, 3)])
    g["C3"] = make_graph(3, [(0, 1), (1, 2), (2, 0)])
    g["C4"] = make_graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    g["C5"] = make_graph(5, [(i, rem_nonneg(i + 1, 5)) for i in range(5)])
    g["K4-e"] = make_graph(4, [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)])
    g["K4"] = make_graph(4, [(i, j) for i in range(4) for j in range(i + 1, 4)])
    g["K5"] = make_graph(5, [(i, j) for i in range(5) for j in range(i + 1, 5)])
    g["K5-e"] = make_graph(5, [(i, j) for i in range(5) for j in range(i + 1, 5) if (i, j) != (3, 4)])
    g["K6"] = make_graph(6, [(i, j) for i in range(6) for j in range(i + 1, 6)])
    g["K6-M"] = make_graph(6, [(i, j) for i in range(6) for j in range(i + 1, 6) if not ((i, j) in ((0, 1), (2, 3), (4, 5)))])
    g["K23"] = make_graph(5, [(i, j) for i in range(2) for j in range(2, 5)])
    g["K33"] = make_graph(6, [(i, j) for i in range(3) for j in range(3, 6)])
    g["K44"] = make_graph(8, [(i, j) for i in range(4) for j in range(4, 8)])
    g["bowtie"] = make_graph(5, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)])
    g["K4+p"] = make_graph(5, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (3, 4)])
    g["disj"] = make_graph(6, [(0, 1), (1, 2), (2, 0), (3, 4)])
    g["prism"] = make_graph(6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)])
    g["W5"] = make_graph(6, [(0, i) for i in range(1, 6)] + [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)])
    pet_e = [(i, rem_nonneg(i + 1, 5)) for i in range(5)]
    pet_e += [(5 + i, 5 + rem_nonneg(i + 2, 5)) for i in range(5)]
    pet_e += [(i, 5 + i) for i in range(5)]
    g["petersen"] = make_graph(10, pet_e)
    # Q_3 and Q_4 without bitwise XOR: represent vertices as bit tuples
    q3_e = []
    bits3 = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    for i in range(8):
        for j in range(i + 1, 8):
            diff = 0
            for t in range(3):
                if bits3[i][t] != bits3[j][t]:
                    diff += 1
            if diff == 1:
                q3_e.append((i, j))
    g["Q3"] = make_graph(8, q3_e)
    q4_e = []
    bits4 = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]
    for i in range(16):
        for j in range(i + 1, 16):
            diff = 0
            for t in range(4):
                if bits4[i][t] != bits4[j][t]:
                    diff += 1
            if diff == 1:
                q4_e.append((i, j))
    g["Q4"] = make_graph(16, q4_e)
    # 1-subdivision of K_4 (10 vertices, 12 edges)
    sub_e = []
    idx = 4
    for i in range(4):
        for j in range(i + 1, 4):
            sub_e.append((i, idx))
            sub_e.append((j, idx))
            idx += 1
    g["subdiv_K4"] = make_graph(10, sub_e)
    return g


def check_all_5vertex_graphs():
    # Generate all 2^10 = 1024 labeled simple graphs on 5 vertices without bitwise ops
    pairs = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    masks = [[]]
    for _ in pairs:
        nxt = []
        for m in masks:
            nxt.append(m + [0])
            nxt.append(m + [1])
        masks = nxt
    assert len(masks) == 1024
    tight = 0
    for bits in masks:
        edges = [pairs[t] for t in range(10) if bits[t] == 1]
        adj = make_graph(5, edges)
        _, _, _, _, m, sum_f = mcs_order_and_check(adj)
        if sum_f == m:
            tight += 1
    print("LEMMA1_ALL_5V_OK graphs=1024 tight=" + str(tight))


def exact_dfs_verify(name, adj, n_star):
    order, back, D, f, m, sum_f = mcs_order_and_check(adj)
    h = len(adj)
    if m == 0:
        return (0, h)
    v_cap = h + (h - 1) * (n_star - 1)
    sharp_cap = (n_star - 1) * sum_f + m
    target_cap = n_star * m
    assert sharp_cap <= target_cap
    memo = {}

    def dfs(i, r, rdeg):
        # Returns (max_edges_from_here, max_verts_from_here)
        if i == h:
            return (0, 0)
        if D[i] == 0:
            # picks fresh isolated vertex x_i, 0 edges
            e_sub, v_sub = dfs(i + 1, 0, rdeg)
            return (e_sub, v_sub + 1)
        key = (i, r, rdeg)
        if key in memo:
            return memo[key]
        k = back[i][r]
        # Branch BLUE: edge w x_k colored blue
        if r + 1 == D[i]:
            # attempt succeeds: w becomes x_i (1 vertex counted when attempt starts, i.e., r == 0)
            be, bv = dfs(i + 1, 0, rdeg)
        else:
            be, bv = dfs(i, r + 1, rdeg)
        be += 1
        if r == 0:
            bv += 1
        # Branch RED: edge w x_k colored red
        nr = rdeg[k] + 1
        if nr == n_star:
            re = 1
            rv = 1 if r == 0 else 0
        else:
            nrdeg = rdeg[:k] + (nr,) + rdeg[k + 1:]
            re, rv = dfs(i, 0, nrdeg)
            re += 1
            if r == 0:
                rv += 1
        res = (be if be >= re else re, bv if bv >= rv else rv)
        memo[key] = res
        return res

    # Initial vertex x_0 counts as 1
    worst_e, worst_v = dfs(1, 0, (0,) * (h - 1))
    worst_v += 1
    assert worst_e <= sharp_cap <= target_cap, (name, n_star, worst_e, sharp_cap, target_cap)
    assert worst_v <= v_cap, (name, n_star, worst_v, v_cap)
    return (worst_e, worst_v)


def simulate_painter(adj, n_star, mode):
    # Full explicit game simulation verifying legality, no repeats, exact red S_n or induced blue H
    order, back, D, f, m, sum_f = mcs_order_and_check(adj)
    h = len(adj)
    if m == 0:
        return (0, h)
    sharp_cap = (n_star - 1) * sum_f + m
    target_cap = n_star * m
    v_cap = h + (h - 1) * (n_star - 1)

    drawn_red = {}
    drawn_blue = set()
    all_edges = set()
    red_deg = {}
    next_v = 0
    x = [0] * h

    def fresh():
        nonlocal next_v
        v = next_v
        next_v += 1
        red_deg[v] = 0
        drawn_red[v] = []
        return v

    x[0] = fresh()
    step_cnt = 0
    won_red = False
    for i in range(1, h):
        if D[i] == 0:
            x[i] = fresh()
            continue
        while True:
            w = fresh()
            aborted = False
            for r_idx, k in enumerate(back[i]):
                u = x[k]
                assert w != u
                pair = (u, w) if u < w else (w, u)
                assert pair not in all_edges
                all_edges.add(pair)
                step_cnt += 1
                # Choose Painter color
                if mode == "always_red":
                    color_red = True
                elif mode == "always_blue":
                    color_red = False
                elif mode == "alternate":
                    color_red = (rem_nonneg(step_cnt, 2) == 1)
                elif mode == "red_on_max_back":
                    color_red = (r_idx == D[i] - 1)
                elif mode == "red_on_min_back":
                    color_red = (r_idx == 0)
                elif mode == "red_last_two":
                    # red whenever the queried edge is among the last two backward neighbors of v_i
                    color_red = (r_idx + 2 >= D[i])
                else:
                    raise AssertionError("unknown mode: " + repr(mode))
                if color_red:
                    red_deg[u] += 1
                    drawn_red[u].append(w)
                    if red_deg[u] == n_star:
                        # Verify exact red S_n certificate: n distinct leaves adjacent to u in red
                        assert len(set(drawn_red[u])) == n_star
                        assert u not in drawn_red[u]
                        won_red = True
                    aborted = True
                    break
                else:
                    drawn_blue.add(pair)
            if won_red:
                break
            if not aborted:
                x[i] = w
                break
        if won_red:
            break

    if not won_red:
        # Verify exact INDUCED blue copy of H on x[0..h-1]
        assert len(set(x)) == h
        for a in range(h):
            for b in range(a + 1, h):
                u, v = x[a], x[b]
                pair = (u, v) if u < v else (v, u)
                in_H = (order[b] in adj[order[a]])
                if in_H:
                    assert pair in drawn_blue
                else:
                    assert pair not in all_edges
    assert step_cnt == len(all_edges)
    assert step_cnt <= sharp_cap <= target_cap
    assert next_v <= v_cap
    return (step_cnt, next_v)


def main():
    ast_self_audit()
    check_all_5vertex_graphs()

    graphs = build_named_graphs()
    for name in sorted(graphs):
        _, _, _, _, m, sum_f = mcs_order_and_check(graphs[name])
        if name == "petersen":
            assert m == 15 and sum_f == 15
    print("LEMMA1_NAMED_OK count=" + str(len(graphs)) + " petersen_sum_f=15")

    dfs_names = [
        "K2", "P3", "P4", "C3", "C4", "C5",
        "K4-e", "K4", "K23", "bowtie", "K4+p", "disj",
    ]
    dfs_runs = 0
    for name in dfs_names:
        for ns in (1, 2, 3):
            exact_dfs_verify(name, graphs[name], ns)
            dfs_runs += 1
    print("EXACT_DFS_ALL_PAINTERS_OK graphs=" + str(len(dfs_names)) + " runs=" + str(dfs_runs))

    sim_names = [
        "empty0", "empty4", "petersen", "Q3", "Q4",
        "K5", "K5-e", "K6", "K6-M", "K33", "K44", "prism", "W5", "subdiv_K4",
    ]
    modes = (
        "always_red", "always_blue", "alternate",
        "red_on_max_back", "red_on_min_back", "red_last_two",
    )
    sim_runs = 0
    for name in sim_names:
        for ns in (1, 2, 3, 4, 5):
            for mode in modes:
                simulate_painter(graphs[name], ns, mode)
                sim_runs += 1
    print("SIMULATION_CERT_OK graphs=" + str(len(sim_names)) + " runs=" + str(sim_runs))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
