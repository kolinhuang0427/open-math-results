"""Exact pure-integer verifier for the 14-vertex unweighted tree FHG best-response cycle.

Verifies:
1. AST self-audit (imports only ast and sys; zero floats/complex/div/mod/pow/shifts/bitwise).
2. Tree structure of T (|N|=14, |E|=13, connected, acyclic, no isolated vertices,
   depth 2, diameter 4).
3. Exact 24-step best-response cycle from sigma across ALL 14 candidate coalitions
   (exact integer cross-multiplication; strict improvement and max-payoff optimality
   at all 24 steps; 21/24 strictly unique |BR|=1 and 3/24 hub steps BR={C_t, C_q};
   24 distinct states; exact return to sigma).
4. Regression checks of Figure 5 (43-vertex bipartite 24-step cycle, Theorem 13)
   and P_4 tree Nash stability baseline.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    allowed_un = (ast.Not, ast.USub)
    forbidden_calls = {
        "eval", "exec", "compile", "__import__", "float", "complex", "round", "divmod", "pow"
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex, bytes)):
                raise AssertionError("forbidden constant type: " + repr(type(node.value)))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("forbidden binop: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_un):
                raise AssertionError("forbidden unop: " + type(node.op).__name__)
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    assert sorted(imports) == ["ast", "sys"], "unexpected imports: " + repr(sorted(imports))
    return node_count, sorted(imports), sorted(binops), sorted(augops), sorted(unops)


def add_edge(adj, u, v):
    assert u != v
    if u not in adj:
        adj[u] = set()
    if v not in adj:
        adj[v] = set()
    adj[u].add(v)
    adj[v].add(u)


def count_edges(adj):
    twice = 0
    for u in adj:
        twice = twice + len(adj[u])
    # Count undirected edges without division.
    seen = set()
    for u in adj:
        for v in adj[u]:
            pair = (u, v) if u < v else (v, u)
            seen.add(pair)
    assert 2 * len(seen) == twice
    return len(seen)


def bfs_dists(adj, src):
    dist = {src: 0}
    queue = [src]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        for w in adj[u]:
            if w not in dist:
                dist[w] = dist[u] + 1
                queue.append(w)
    return dist


def check_is_tree(adj, root):
    n = len(adj)
    e = count_edges(adj)
    assert e == n - 1
    for u in adj:
        assert len(adj[u]) >= 1
    d_root = bfs_dists(adj, root)
    assert len(d_root) == n
    depth = 0
    for u in d_root:
        if d_root[u] > depth:
            depth = d_root[u]
    diam = 0
    for u in adj:
        du = bfs_dists(adj, u)
        for v in du:
            if du[v] > diam:
                diam = du[v]
    return n, e, depth, diam


def frac_gt(n1, d1, n2, d2):
    assert d1 > 0 and d2 > 0
    return n1 * d2 > n2 * d1


def frac_eq(n1, d1, n2, d2):
    assert d1 > 0 and d2 > 0
    return n1 * d2 == n2 * d1


def best_responses_all_n(adj, part, u, n_coal):
    """Exact best-response set for agent u across all n_coal coalitions [0..n_coal-1]."""
    coal = {}
    for ci in range(n_coal):
        coal[ci] = set()
    for v in part:
        coal[part[v]].add(v)
    cur_c = part[u]
    cur_n = len(adj[u].intersection(coal[cur_c]))
    cur_d = len(coal[cur_c])
    best_n = -1
    best_d = 1
    best_cs = []
    for ci in range(n_coal):
        if ci == cur_c:
            num = cur_n
            den = cur_d
        else:
            num = len(adj[u].intersection(coal[ci]))
            den = len(coal[ci]) + 1
        if frac_gt(num, den, best_n, best_d):
            best_n = num
            best_d = den
            best_cs = [ci]
        elif frac_eq(num, den, best_n, best_d):
            best_cs.append(ci)
    return cur_n, cur_d, best_n, best_d, sorted(best_cs)


def check_14_vertex_tree_cycle():
    adj = {}
    for p in range(3):
        add_edge(adj, "r", "l" + str(p) + "_0")
        add_edge(adj, "r", "l" + str(p) + "_1")
    add_edge(adj, "r", "x1")
    add_edge(adj, "x1", "s1a")
    add_edge(adj, "x1", "s1b")
    add_edge(adj, "r", "x2")
    add_edge(adj, "x2", "s2")
    add_edge(adj, "r", "x3")
    add_edge(adj, "x3", "s3")

    n, e, depth, diam = check_is_tree(adj, "r")
    assert n == 14 and e == 13 and depth == 2 and diam == 4

    M = ["r", "x1", "x2", "x3", "s1a", "s1b", "s2", "s3"]
    part = {}
    for u in M:
        part[u] = 0
    for p in range(3):
        part["l" + str(p) + "_0"] = p
        part["l" + str(p) + "_1"] = p
    init_state = tuple(sorted(part.items()))

    seen_states = set()
    unique_steps = 0
    tie_hub_steps = 0
    step_count = 0
    expected_targets = [1, 2, 0]
    for p in range(3):
        target = expected_targets[p]
        idle = expected_targets[(p + 1) if p < 2 else 0]
        for u in M:
            st = tuple(sorted(part.items()))
            assert st not in seen_states
            seen_states.add(st)
            cur_n, cur_d, best_n, best_d, best_cs = best_responses_all_n(adj, part, u, 14)
            assert frac_gt(best_n, best_d, cur_n, cur_d)
            assert target in best_cs and target != part[u]
            if u == "r":
                assert best_cs == sorted([target, idle])
                assert frac_eq(cur_n, cur_d, 1, 2)
                assert frac_eq(best_n, best_d, 2, 3)
                tie_hub_steps = tie_hub_steps + 1
            else:
                assert best_cs == [target]
                unique_steps = unique_steps + 1
            part[u] = target
            step_count = step_count + 1

    assert step_count == 24 and unique_steps == 21 and tie_hub_steps == 3
    assert len(seen_states) == 24
    assert tuple(sorted(part.items())) == init_state
    return n, e, depth, diam, step_count, unique_steps, tie_hub_steps


def check_fig5_baseline():
    adj = {}
    for i in range(1, 22):
        z = "z" + str(i)
        add_edge(adj, "x0", z)
        add_edge(adj, "y0", z)
    for i in range(1, 6):
        add_edge(adj, "x0", "x" + str(i))
        add_edge(adj, "x0", "a" + str(i))
        add_edge(adj, "y0", "y" + str(i))
        add_edge(adj, "y0", "b" + str(i))
    assert len(adj) == 43
    # Bipartite check (2-coloring).
    color = {"x0": 0}
    queue = ["x0"]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        for w in adj[u]:
            if w not in color:
                color[w] = 1 - color[u]
                queue.append(w)
            else:
                assert color[w] != color[u]
    assert len(color) == 43

    part = {}
    part["x0"] = 0
    part["y0"] = 2
    for i in range(1, 6):
        part["x" + str(i)] = 0
        part["a" + str(i)] = 0
        part["y" + str(i)] = 2
        part["b" + str(i)] = 2
    for i in range(1, 22):
        part["z" + str(i)] = 1
    init_state = tuple(sorted(part.items()))
    order = (
        ["x0", "y0"]
        + ["x" + str(i) for i in range(1, 6)]
        + ["y" + str(i) for i in range(1, 6)]
    )
    seq = [(u, 1) for u in order]
    for u in order:
        tgt = 0 if (u[0] == "x") else 2
        seq.append((u, tgt))
    for u, tgt in seq:
        cur_n, cur_d, best_n, best_d, best_cs = best_responses_all_n(adj, part, u, 43)
        assert frac_gt(best_n, best_d, cur_n, cur_d)
        assert tgt in best_cs and len(best_cs) == 1
        part[u] = tgt
    assert tuple(sorted(part.items())) == init_state
    return len(adj), len(seq)


def check_p4_baseline():
    adj = {}
    add_edge(adj, "0", "1")
    add_edge(adj, "1", "2")
    add_edge(adj, "2", "3")
    n, e, _, diam = check_is_tree(adj, "0")
    assert n == 4 and e == 3 and diam == 3
    for part in [
        {"0": 0, "1": 0, "2": 1, "3": 1},
        {"0": 0, "1": 0, "2": 0, "3": 0},
    ]:
        for u in adj:
            cur_n, cur_d, best_n, best_d, _ = best_responses_all_n(adj, part, u, 4)
            assert not frac_gt(best_n, best_d, cur_n, cur_d)
    return True


def run_all():
    nodes, imports, binops, augops, unops = ast_self_audit(sys.argv[0])
    n, e, depth, diam, steps, uniq, ties = check_14_vertex_tree_cycle()
    fn, fsteps = check_fig5_baseline()
    p4_ok = check_p4_baseline()
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " imports=" + repr(imports)
        + " binops=" + repr(binops)
        + " augops=" + repr(augops)
        + " unops=" + repr(unops)
        + " | TREE_CX=(n:" + str(n) + ",e:" + str(e) + ",depth:" + str(depth)
        + ",diam:" + str(diam) + ",steps:" + str(steps)
        + ",unique:" + str(uniq) + ",hub_ties:" + str(ties) + ")"
        + " | FIG5_BASELINE=(n:" + str(fn) + ",steps:" + str(fsteps) + ")"
        + " P4_NASH=" + str(p4_ok)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    run_all()
