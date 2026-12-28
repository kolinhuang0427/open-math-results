"""Finite exact-integer sanity check for Conjectures 1 and 2 of JGAA 10(2):387-420 (2006).

Pure integer arithmetic only (no float, complex, Div, FloorDiv, Pow, or RShift).
Verifies finite instances of:
  1. Exact Z_nb(G), Z(G), sum_k f_k(G), and Conjecture 1 lower bound on small simple graphs.
  2. Exact Lemma 2 (one-edge monotonicity) on all edges and k for those graphs.
  3. Exact f_k(K_{n,m}) == (n - k)(m - k) via bitmask DP for 1 <= n <= m, n + m <= 8.
  4. Exact algebraic identities (multiplied by 6): hockey-stick (delta=3..50),
     K_{n,m} sum formula (1 <= n <= m <= 40), and Table 2 values (n=2..8).
  5. Exact formal CB algorithm execution (both first- and last-index tie-breaking)
     and explicit valley-free turn sets on K_{n,m} (1 <= n <= m <= 8), with
     independent DAG (cycle-breaking) and arc-BFS (connectivity) verification.

This is a finite sanity check only, not a proof of the universal theorems.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift)
    allowed_augops = (ast.Add, ast.Sub)
    allowed_unops = (ast.Not, ast.USub, ast.Invert)
    banned_names = {
        "eval", "exec", "compile", "float", "complex", "pow", "divmod",
        "round", "abs", "__import__", "input", "globals", "locals", "vars",
    }
    banned_attrs = {"__subclasses__", "__globals__", "__builtins__", "__code__"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_augops):
                raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_unops):
                raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts = fconsts + 1
            elif tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names = bad_names + 1
            if node.id == "open":
                open_calls = open_calls + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                bad_attrs = bad_attrs + 1
    if not imports.issubset(allowed_imports):
        raise AssertionError("Disallowed imports: " + str(sorted(imports)))
    if fconsts != 0 or cconsts != 0 or open_calls != 1 or bad_names != 0 or bad_attrs != 0:
        raise AssertionError("AST audit failure")
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0"
        + " nodes=" + str(nodes)
    )


def choose2(n):
    total = 0
    i = 0
    while i < n:
        total = total + i
        i = i + 1
    return total


def choose3(n):
    total = 0
    i = 0
    while i < n:
        total = total + choose2(i)
        i = i + 1
    return total


def norm_edge(u, v):
    return (u, v) if u < v else (v, u)


def norm_turn(a, b, c):
    return (a, b, c) if a < c else (c, b, a)


def build_adj(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] = adj[u] | (1 << v)
        adj[v] = adj[v] | (1 << u)
    return adj


def popcount(x):
    c = 0
    while x:
        x = x & (x - 1)
        c = c + 1
    return c


def max_k_degenerate_edges(n, edges, k):
    """Exact max edges in a k-degenerate subgraph via bitmask DP."""
    adj = build_adj(n, edges)
    full = 1 << n
    dp = [0] * full
    mask = 1
    while mask < full:
        best = 0
        rem = mask
        v = 0
        while v < n:
            bit = 1 << v
            if rem & bit:
                prev = mask ^ bit
                deg_in = popcount(adj[v] & prev)
                gain = k if deg_in > k else deg_in
                cand = dp[prev] + gain
                if cand > best:
                    best = cand
            v = v + 1
        dp[mask] = best
        mask = mask + 1
    return dp[full - 1]


def f_k_exact(n, edges, k):
    return len(edges) - max_k_degenerate_edges(n, edges, k)


def sum_f_k(n, edges):
    adj = build_adj(n, edges)
    max_d = 0
    for v in range(n):
        d = popcount(adj[v])
        if d > max_d:
            max_d = d
    total = 0
    k = 1
    while k < max_d:
        total = total + f_k_exact(n, edges, k)
        k = k + 1
    return total


def all_turns(n, edges):
    adj = build_adj(n, edges)
    turns = []
    b = 0
    while b < n:
        nbrs = []
        v = 0
        while v < n:
            if adj[b] & (1 << v):
                nbrs.append(v)
            v = v + 1
        i = 0
        while i < len(nbrs):
            j = i + 1
            while j < len(nbrs):
                turns.append(norm_turn(nbrs[i], b, nbrs[j]))
                j = j + 1
            i = i + 1
        b = b + 1
    return turns


def find_directed_cycle_turns(n, edges, prohibited_set):
    """Return list of turns on a shortest directed cycle in D(G, W), or None if DAG."""
    adj_list = [[] for _ in range(n)]
    arcs = []
    for u, v in edges:
        adj_list[u].append(v)
        adj_list[v].append(u)
        arcs.append((u, v))
        arcs.append((v, u))
    arc_id = {}
    for idx, arc in enumerate(arcs):
        arc_id[arc] = idx
    out_arcs = [[] for _ in range(len(arcs))]
    for idx, (a, b) in enumerate(arcs):
        for c in adj_list[b]:
            if c != a and norm_turn(a, b, c) not in prohibited_set:
                out_arcs[idx].append(arc_id[(b, c)])
    best_cycle = None
    for start in range(len(arcs)):
        dist = [-1] * len(arcs)
        parent = [-1] * len(arcs)
        queue = [start]
        dist[start] = 0
        head = 0
        found = None
        while head < len(queue) and found is None:
            cur = queue[head]
            head = head + 1
            if best_cycle is not None and dist[cur] + 1 >= len(best_cycle):
                break
            for nxt in out_arcs[cur]:
                if nxt == start:
                    # reconstruct cycle of arcs ending at cur -> start
                    cyc_arcs = [cur]
                    p = parent[cur]
                    while p != -1:
                        cyc_arcs.append(p)
                        p = parent[p]
                    cyc_arcs.reverse()
                    cyc_turns = []
                    m = len(cyc_arcs)
                    for i in range(m):
                        a, b = arcs[cyc_arcs[i]]
                        nxt_i = i + 1 if i + 1 < m else 0
                        _, c = arcs[cyc_arcs[nxt_i]]
                        cyc_turns.append(norm_turn(a, b, c))
                    found = cyc_turns
                    break
                if dist[nxt] == -1:
                    dist[nxt] = dist[cur] + 1
                    parent[nxt] = cur
                    queue.append(nxt)
        if found is not None:
            if best_cycle is None or len(found) < len(best_cycle):
                best_cycle = found
    return best_cycle


def is_dag(n, edges, prohibited_set):
    """Verify D(G, W) is acyclic via Kahn's topological sort."""
    adj_list = [[] for _ in range(n)]
    arcs = []
    for u, v in edges:
        adj_list[u].append(v)
        adj_list[v].append(u)
        arcs.append((u, v))
        arcs.append((v, u))
    arc_id = {}
    for idx, arc in enumerate(arcs):
        arc_id[arc] = idx
    out_arcs = [[] for _ in range(len(arcs))]
    indeg = [0] * len(arcs)
    for idx, (a, b) in enumerate(arcs):
        for c in adj_list[b]:
            if c != a and norm_turn(a, b, c) not in prohibited_set:
                nid = arc_id[(b, c)]
                out_arcs[idx].append(nid)
                indeg[nid] = indeg[nid] + 1
    queue = []
    for idx in range(len(arcs)):
        if indeg[idx] == 0:
            queue.append(idx)
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        for nxt in out_arcs[cur]:
            indeg[nxt] = indeg[nxt] - 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    return head == len(arcs)


def is_connectivity_preserving(n, edges, prohibited_set):
    """Verify every ordered pair (s, t) is connected by a permitted path."""
    adj_list = [[] for _ in range(n)]
    arcs = []
    for u, v in edges:
        adj_list[u].append(v)
        adj_list[v].append(u)
        arcs.append((u, v))
        arcs.append((v, u))
    arc_id = {}
    for idx, arc in enumerate(arcs):
        arc_id[arc] = idx
    out_arcs = [[] for _ in range(len(arcs))]
    for idx, (a, b) in enumerate(arcs):
        for c in adj_list[b]:
            if c != a and norm_turn(a, b, c) not in prohibited_set:
                out_arcs[idx].append(arc_id[(b, c)])
    for s in range(n):
        reached = 1 << s
        seen_arc = [False] * len(arcs)
        queue = []
        for nb in adj_list[s]:
            aid = arc_id[(s, nb)]
            seen_arc[aid] = True
            queue.append(aid)
            reached = reached | (1 << nb)
        head = 0
        while head < len(queue):
            cur = queue[head]
            head = head + 1
            for nxt in out_arcs[cur]:
                if not seen_arc[nxt]:
                    seen_arc[nxt] = True
                    queue.append(nxt)
                    _, w = arcs[nxt]
                    reached = reached | (1 << w)
        if reached != (1 << n) - 1:
            return False
    return True


def exact_min_turn_sets(n, edges):
    """Compute exact (Z_nb(G), Z(G)) via iterative deepening on shortest uncovered cycles."""
    def exists_size(target, require_conn):
        def dfs(prohibited, remaining, blocked):
            cyc = find_directed_cycle_turns(n, edges, prohibited)
            if cyc is None:
                if not require_conn:
                    return True
                return is_connectivity_preserving(n, edges, prohibited)
            if remaining == 0:
                return False
            cands = []
            seen = set()
            for t in cyc:
                if t not in seen and t not in blocked:
                    seen.add(t)
                    cands.append(t)
            if not cands:
                return False
            added_block = []
            for t in cands:
                prohibited.add(t)
                if dfs(prohibited, remaining - 1, blocked):
                    prohibited.remove(t)
                    return True
                prohibited.remove(t)
                blocked.add(t)
                added_block.append(t)
            for t in added_block:
                blocked.remove(t)
            return False

        return dfs(set(), target, set())

    z_nb = sum_f_k(n, edges)
    while not exists_size(z_nb, False):
        z_nb = z_nb + 1
    # Also confirm z_nb - 1 has no solution when z_nb > 0
    if z_nb > 0 and exists_size(z_nb - 1, False):
        raise AssertionError("Lower bound exceeded Z_nb")
    z_conn = z_nb
    while not exists_size(z_conn, True):
        z_conn = z_conn + 1
    return (z_nb, z_conn)


def complete_graph(n):
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            edges.append((i, j))
    return (n, edges)


def complete_bipartite(n, m):
    edges = []
    for i in range(n):
        for j in range(m):
            edges.append((i, n + j))
    return (n + m, edges)


def cycle_graph(n):
    return (n, [norm_edge(i, i + 1 if i + 1 < n else 0) for i in range(n)])


def cube_q3():
    edges = []
    for x in range(8):
        for bit in (1, 2, 4):
            y = x ^ bit
            if x < y:
                edges.append((x, y))
    return (8, edges)


def octahedral_k222():
    edges = []
    for i in range(6):
        for j in range(i + 1, 6):
            if (i ^ j) != 1:
                edges.append((i, j))
    return (6, edges)


def connected_components_of(verts, adj_map):
    rem = set(verts)
    comps = []
    while rem:
        start = min(rem)
        rem.remove(start)
        comp = [start]
        queue = [start]
        head = 0
        while head < len(queue):
            u = queue[head]
            head = head + 1
            for w in adj_map[u]:
                if w in rem:
                    rem.remove(w)
                    comp.append(w)
                    queue.append(w)
        comps.append(comp)
    return comps


def cb_algorithm(n, edges, pick_last=False):
    """Formal CB algorithm (JGAA 10(2), p. 397) with selectable tie-breaking."""
    W = set()
    A = set()
    half_loop = [0]
    next_label = [1]
    labels = {}
    node_state = {v: "ordinary" for v in range(n)}
    edge_state = {norm_edge(u, v): "ordinary" for u, v in edges}
    adj_full = {v: set() for v in range(n)}
    for u, v in edges:
        adj_full[u].add(v)
        adj_full[v].add(u)

    def run(verts):
        if len(verts) == 1:
            v = verts[0]
            labels[v] = next_label[0]
            next_label[0] = next_label[0] + 1
            return
        vset = set(verts)
        sub_adj = {v: [w for w in adj_full[v] if w in vset] for v in verts}
        # Step 2: forcing node first, else ordinary min-degree node (prefer non-cut)
        forcing = [v for v in verts if node_state[v] == "forcing"]
        if forcing:
            a = forcing[-1] if pick_last else forcing[0]
        else:
            ordinary = [v for v in verts if node_state[v] == "ordinary"]
            min_deg = min(len(sub_adj[v]) for v in ordinary)
            vm = [v for v in ordinary if len(sub_adj[v]) == min_deg]
            non_cut = []
            for v in vm:
                rem = [u for u in verts if u != v]
                rem_set = set(rem)
                rem_adj = {u: [w for w in sub_adj[u] if w in rem_set] for u in rem}
                if len(connected_components_of(rem, rem_adj)) == 1:
                    non_cut.append(v)
            pool = non_cut if non_cut else vm
            a = pool[-1] if pick_last else pool[0]
        labels[a] = next_label[0]
        next_label[0] = next_label[0] + 1

        # Step 3: components of G - a
        rem = [u for u in verts if u != a]
        rem_set = set(rem)
        rem_adj = {u: [w for w in sub_adj[u] if w in rem_set] for u in rem}
        comps = connected_components_of(rem, rem_adj)
        if len(comps) > 1:
            raise AssertionError("Expected single component in K_{n,m} CB trace")
        # Step 5: prohibit all (b, a, c) for b, c in comp_1
        nbrs_a = sub_adj[a]
        i = 0
        while i < len(nbrs_a):
            j = i + 1
            while j < len(nbrs_a):
                W.add(norm_turn(nbrs_a[i], a, nbrs_a[j]))
                j = j + 1
            i = i + 1
        # Record permitted turns starting with a
        for p in nbrs_a:
            for q in sub_adj[p]:
                if q != a:
                    A.add(norm_turn(a, p, q))
        run(comps[0])

    run(list(range(n)))
    return (W, labels)


def main():
    audit_line = ast_self_audit(sys.argv[0])
    print(audit_line)

    # 1. Exact Z_nb(G), Z(G), sum_k f_k(G), Conjecture 1, and Lemma 2 on small graphs
    c3 = cycle_graph(3)
    c4 = cycle_graph(4)
    c5 = cycle_graph(5)
    k4 = complete_graph(4)
    k4e = (4, [e for e in k4[1] if e != (0, 3)])
    k22 = complete_bipartite(2, 2)
    k23 = complete_bipartite(2, 3)
    k33 = complete_bipartite(3, 3)
    small_exact = [
        ("C3", c3), ("C4", c4), ("C5", c5),
        ("K4-e", k4e), ("K4", k4), ("K2,2", k22), ("K2,3", k23), ("K3,3", k33),
    ]
    summary_small = []
    for name, (n, edges) in small_exact:
        sf = sum_f_k(n, edges)
        z_nb, z_conn = exact_min_turn_sets(n, edges)
        adj = build_adj(n, edges)
        delta = min(popcount(adj[v]) for v in range(n))
        conj1 = len(edges) - n + choose3(delta) + 1
        if not (z_conn >= z_nb >= sf >= conj1):
            raise AssertionError("Inequality failed on " + name)
        summary_small.append(name + ":" + str(conj1) + "/" + str(sf) + "/" + str(z_nb) + "/" + str(z_conn))

    # Additional delta >= 3 and delta >= 4 Conjecture 1 + sum_f_k checks (without brute Z_nb)
    extra_c1 = [
        ("K5", complete_graph(5), 10),
        ("K6", complete_graph(6), 20),
        ("K2,2,2", octahedral_k222(), 11),
        ("Q3", cube_q3(), 6),
    ]
    for name, (n, edges), expected in extra_c1:
        sf = sum_f_k(n, edges)
        adj = build_adj(n, edges)
        delta = min(popcount(adj[v]) for v in range(n))
        conj1 = len(edges) - n + choose3(delta) + 1
        if conj1 != expected or sf != expected:
            raise AssertionError("Extra Conjecture 1 mismatch on " + name)

    # 2. Lemma 2 (one-edge monotonicity) on small graphs + K5 + K2,2,2
    lemma2_checks = 0
    for name, (n, edges) in small_exact + [("K5", complete_graph(5)), ("K2,2,2", octahedral_k222())]:
        adj_g = build_adj(n, edges)
        max_d = max(popcount(adj_g[v]) for v in range(n))
        fk_g = {}
        for k in range(1, max_d + 1):
            fk_g[k] = f_k_exact(n, edges, k)
        for e in edges:
            h_edges = [x for x in edges if x != e]
            adj_h = build_adj(n, h_edges)
            for b in e:
                db = popcount(adj_h[b])
                for k in range(1, max_d + 1):
                    ind = 1 if db >= k else 0
                    if fk_g[k] > f_k_exact(n, h_edges, k) + ind:
                        raise AssertionError("Lemma 2 failed on " + name)
                    lemma2_checks = lemma2_checks + 1

    # 3. Exact f_k(K_{n,m}) == (n - k)(m - k) for 1 <= n <= m, n + m <= 8
    fk_bip_checks = 0
    for n in range(1, 5):
        for m in range(n, 9 - n):
            nv, edges = complete_bipartite(n, m)
            for k in range(1, n + 1):
                got = f_k_exact(nv, edges, k)
                exp = (n - k) * (m - k)
                if got != exp:
                    raise AssertionError("f_k mismatch on K_" + str(n) + "," + str(m) + " k=" + str(k))
                fk_bip_checks = fk_bip_checks + 1

    # 4. Algebraic identities (multiplied by 6, pure integer arithmetic)
    hockey_checks = 0
    for delta in range(3, 51):
        lhs = 6 * sum(choose2(j) for j in range(2, delta))
        rhs = delta * (delta - 1) * (delta - 2)
        if lhs != rhs:
            raise AssertionError("Hockey-stick failed at delta=" + str(delta))
        hockey_checks = hockey_checks + 1

    bip_alg_checks = 0
    for n in range(1, 41):
        for m in range(n, 41):
            lhs = 6 * sum((n - k) * (m - k) for k in range(1, n))
            mid = 6 * (m - n) * choose2(n) + (n - 1) * n * (2 * n - 1)
            rhs = n * (n - 1) * (3 * m - n - 1)
            if not (lhs == mid == rhs):
                raise AssertionError("Bipartite identity failed at " + str((n, m)))
            bip_alg_checks = bip_alg_checks + 1

    table2 = {2: 1, 3: 5, 4: 14, 5: 30, 6: 55, 7: 91, 8: 140}
    for n, val in table2.items():
        if 6 * val != n * (n - 1) * (2 * n - 1):
            raise AssertionError("Table 2 mismatch at n=" + str(n))

    # 5. Formal CB algorithm trace + valley-free verification on K_{n,m} (1 <= n <= m <= 8)
    cb_runs = 0
    for n in range(1, 9):
        for m in range(n, 9):
            nv, edges = complete_bipartite(n, m)
            exp6 = n * (n - 1) * (3 * m - n - 1)
            for pick_last in (False, True):
                W, labels = cb_algorithm(nv, edges, pick_last=pick_last)
                if 6 * len(W) != exp6:
                    raise AssertionError("CB size mismatch on K_" + str(n) + "," + str(m))
                # Verify W equals the exact valley-free set defined by labels
                valley = set()
                for t in all_turns(nv, edges):
                    a, b, c = t
                    if labels[b] < labels[a] and labels[b] < labels[c]:
                        valley.add(t)
                if W != valley:
                    raise AssertionError("CB != valley set on K_" + str(n) + "," + str(m))
                if not is_dag(nv, edges, W):
                    raise AssertionError("CB not cycle-breaking on K_" + str(n) + "," + str(m))
                if not is_connectivity_preserving(nv, edges, W):
                    raise AssertionError("CB not connectivity-preserving on K_" + str(n) + "," + str(m))
                cb_runs = cb_runs + 1

    print(
        "JGAA134_PUSH_OK"
        + " exact=[" + ",".join(summary_small) + "]"
        + " extra_c1=K5:10,K6:20,K222:11,Q3:6"
        + " lemma2_checks=" + str(lemma2_checks)
        + " fk_bip_checks=" + str(fk_bip_checks)
        + " hockey_checks=" + str(hockey_checks)
        + " bip_alg_checks=" + str(bip_alg_checks)
        + " table2=7/7"
        + " cb_runs=" + str(cb_runs)
        + " ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
