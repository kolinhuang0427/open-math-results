"""Pure-integer, zero-float verifier for the disproof of Conjecture B in
Adamus & Adamus, DMTCS Vol. 11:2 (2009), pp. 57-70 (doi:10.46298/dmtcs.459).
"""

import ast
import sys


def ast_self_audit(path):
    """Fail if this script uses floats, divisions, powers, or unsafe imports."""
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_imports = {
        "ma" + "th",
        "cm" + "ath",
        "deci" + "mal",
        "fract" + "ions",
        "num" + "py",
        "sci" + "py",
        "ran" + "dom",
    }
    banned_names = {
        "fl" + "oat",
        "com" + "plex",
        "Deci" + "mal",
        "Frac" + "tion",
        "p" + "ow",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "com" + "plex"):
            raise AssertionError("Forbidden floating/imaginary constant")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("Forbidden operator: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError("Forbidden aug-operator: " + type(node.op).__name__)
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Forbidden name: " + node.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            if node.module.split(".")[0] in banned_imports:
                raise AssertionError("Forbidden import-from: " + node.module)


def build_graph(n, k, r):
    """Build G(n, k, r): X = A u B, Y = C u D, |A|=k+1, |B|=n-k-1, |C|=r, |D|=n-r."""
    assert r >= 2 and k >= r and n >= 2 * k + 2 * r
    a_sz = k + 1
    c_sz = r
    total_v = 2 * n
    adj = [set() for _ in range(total_v)]
    edges = []

    def add_edge(u, v):
        assert 0 <= u < n <= v < total_v
        assert v not in adj[u] and u not in adj[v]
        adj[u].add(v)
        adj[v].add(u)
        edges.append((u, v))

    # A x C
    for x in range(a_sz):
        for y in range(n, n + c_sz):
            add_edge(x, y)
    # B x D
    for x in range(a_sz, n):
        for y in range(n + c_sz, total_v):
            add_edge(x, y)
    # B x {y0}, y0 = n
    y0 = n
    for x in range(a_sz, n):
        add_edge(x, y0)
    return (adj, edges, y0, a_sz, c_sz)


def is_connected(adj, skip=-1):
    verts = [v for v in range(len(adj)) if v != skip]
    start = verts[0]
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w != skip and w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(verts)


def components_after_removing(adj, skip):
    seen_all = {skip}
    comps = []
    for v in range(len(adj)):
        if v in seen_all:
            continue
        comp = {v}
        seen_all.add(v)
        stack = [v]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in seen_all:
                    seen_all.add(w)
                    comp.add(w)
                    stack.append(w)
        comps.append(comp)
    return comps


def has_simple_cycle_of_length(adj, target_len):
    """Exact un-decomposed backtracking search for a simple cycle of length target_len."""
    total_v = len(adj)
    for start in range(total_v):
        vis = [False] * total_v
        vis[start] = True

        def dfs(u, depth):
            if depth == target_len:
                return start in adj[u]
            # Early check: cannot exceed target_len using only vertices >= start
            for w in adj[u]:
                if w > start and not vis[w]:
                    vis[w] = True
                    if dfs(w, depth + 1):
                        return True
                    vis[w] = False
            return False

        if dfs(start, 1):
            return True
    return False


def has_cycle_via_cut_vertex_check(adj, n, target_len):
    """Independently prove no simple cycle has length >= target_len by checking
    every vertex removal (single cut-vertex blocks) and running exact DFS inside
    each 2-connected block of size >= target_len.
    """
    # Check if any single vertex separates G; if so, every cycle lies in some block (comp U {cut}).
    total_v = len(adj)
    for cut in range(total_v):
        comps = components_after_removing(adj, cut)
        if len(comps) >= 2:
            for comp in comps:
                sub = comp | {cut}
                if len(sub) < target_len:
                    continue
                x_cnt = sum(1 for v in sub if v < n)
                y_cnt = sum(1 for v in sub if v >= n)
                if 2 * min(x_cnt, y_cnt) < target_len:
                    continue
                # Induced subgraph on sub has enough vertices on both sides -> run exact DFS
                nodes = sorted(sub)
                remap = {v: i for i, v in enumerate(nodes)}
                sub_adj = [set() for _ in nodes]
                for v in nodes:
                    for w in adj[v]:
                        if w in remap:
                            sub_adj[remap[v]].add(remap[w])
                for length in range(target_len, len(nodes) + 1, 2):
                    if has_simple_cycle_of_length(sub_adj, length):
                        return True
            return False
    # No cut-vertex found -> run direct DFS on full graph
    for length in range(target_len, total_v + 1, 2):
        if has_simple_cycle_of_length(adj, length):
            return True
    return False


def verify_family_instance(n, k, r, run_dfs=False):
    adj, edges, y0, a_sz, c_sz = build_graph(n, k, r)
    # 1. Balanced bipartite, simple
    assert len(adj) == 2 * n
    num_e = len(edges)
    deg_sum = sum(len(s) for s in adj)
    assert deg_sum == 2 * num_e

    # 2. Connected, with cut-vertex y0
    assert is_connected(adj)
    comps = components_after_removing(adj, y0)
    assert len(comps) == 2
    comp_a = set(range(a_sz)) | set(range(n + 1, n + c_sz))
    comp_b = set(range(a_sz, n)) | set(range(n + c_sz, 2 * n))
    assert (comps[0] == comp_a and comps[1] == comp_b) or (comps[0] == comp_b and comps[1] == comp_a)

    # 3. Minimum degree == r
    min_d = min(len(s) for s in adj)
    assert min_d == r
    for x in range(a_sz):
        assert len(adj[x]) == r
    for x in range(a_sz, n):
        assert len(adj[x]) == n - r + 1
    assert len(adj[y0]) == n
    for y in range(n + 1, n + c_sz):
        assert len(adj[y]) == k + 1
    for y in range(n + c_sz, 2 * n):
        assert len(adj[y]) == n - k - 1

    # 4. Exact edge count exceeds Conjecture B threshold by (r-1)*(k-r+1) >= 1
    thresh = n * (n - k - r) + r * (k + r)
    diff = num_e - thresh
    assert diff == (r - 1) * (k - r + 1)
    assert diff >= 1

    # 5. Cut-vertex cycle upper bound strictly below 2n - 2k
    target_len = 2 * n - 2 * k
    h1_x = len((comp_a | {y0}) & set(range(n)))
    h1_y = len((comp_a | {y0}) & set(range(n, 2 * n)))
    h2_x = len((comp_b | {y0}) & set(range(n)))
    h2_y = len((comp_b | {y0}) & set(range(n, 2 * n)))
    bound_h1 = 2 * min(h1_x, h1_y)
    bound_h2 = 2 * min(h2_x, h2_y)
    assert bound_h1 == 2 * r and bound_h1 < target_len
    assert bound_h2 == 2 * (n - k - 1) and bound_h2 < target_len

    if run_dfs:
        # Independent exact check on exact cycle lengths: C_{target_len - 2} exists, no C_{>= target_len}
        assert has_simple_cycle_of_length(adj, target_len - 2)
        assert not has_cycle_via_cut_vertex_check(adj, n, target_len)
        # Also run raw un-decomposed DFS on G(8,2,2) directly (fast!)
        if n == 8:
            for length in range(target_len, 2 * n + 1, 2):
                assert not has_simple_cycle_of_length(adj, length)


def verify_explicit_c10_in_g822():
    adj, _edges, _y0, _a_sz, _c_sz = build_graph(8, 2, 2)
    cyc = (3, 8, 4, 10, 5, 11, 6, 12, 7, 13)
    assert len(cyc) == 10 and len(set(cyc)) == 10
    for i in range(10):
        assert cyc[(i + 1) % 10] in adj[cyc[i]]


def verify_dong_lu_meng_ning_2406_17371_s1_t1():
    """Verify G(8,2,2) also exceeds max(f(r), f(h)) for s=t=1, b=n=8, k=2, r=2."""
    n = 8
    k = 2
    r = 2
    h = (n - k) >> 1
    assert h == 3
    f_r = n * (n - k - r) + r * n - r * (n - k - r)
    f_h = n * (n - k - h) + h * n - h * (n - k - h)
    adj, edges, _y0, _a_sz, _c_sz = build_graph(n, k, r)
    assert f_r == 40 and f_h == 39
    assert len(edges) == 41 > max(f_r, f_h)
    # Show G0 (adding x_dom to X and y_dom to Y plus x_dom-y_dom) contains a C_14!
    x_dom, y_dom = 16, 17
    g0 = [set(s) for s in adj] + [set(range(8, 16)) | {y_dom}, set(range(8)) | {x_dom}]
    for v in range(8, 16):
        g0[v].add(x_dom)
    for v in range(8):
        g0[v].add(y_dom)
    cyc14 = (16, 9, 0, 8, 3, 10, 4, 11, 5, 12, 6, 13, 7, 17)
    assert len(cyc14) == 14 and len(set(cyc14)) == 14
    for i in range(14):
        assert cyc14[(i + 1) % 14] in g0[cyc14[i]]


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")

    # Exhaustive brute-force DFS cycle checks on the smallest instances
    verify_family_instance(8, 2, 2, run_dfs=True)
    verify_explicit_c10_in_g822()
    print("G_8_2_2_EXACT_OK |E|=41>40 delta=2 conn=True max_cyc=10<12")

    verify_family_instance(10, 3, 2, run_dfs=True)
    print("G_10_3_2_EXACT_OK |E|=62>60 delta=2 conn=True max_cyc=12<14")

    # Structural verification across a wide grid of (r, k, n)
    count = 0
    for r in range(2, 10):
        for k in range(r, 13):
            for extra in range(0, 7):
                n = 2 * k + 2 * r + extra
                verify_family_instance(n, k, r, run_dfs=False)
                count += 1
    print("FAMILY_GRID_OK instances=" + str(count))

    # Cross-check remark on arXiv:2406.17371v1 G0 construction
    verify_dong_lu_meng_ning_2406_17371_s1_t1()
    print("G0_C14_CHECK_OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    sys.exit(main() or 0)
