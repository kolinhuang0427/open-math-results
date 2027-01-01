#!/usr/bin/env python3
"""Exact pure-integer verifier for datta-stacs2012.254-planar-odd-cycle PROOF.md."""
import ast
from collections import deque
import random
import signal

signal.alarm(30)


def ast_audit_self():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    floats = 0
    complex_cnt = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                floats += 1
            elif isinstance(node.value, complex):
                complex_cnt += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                floats += 1
            elif node.func.id == "complex":
                complex_cnt += 1
        elif isinstance(node, ast.Div):
            divs += 1
    assert floats == 0, f"Found {floats} float constants/calls"
    assert complex_cnt == 0, f"Found {complex_cnt} complex constants/calls"
    assert divs == 0, f"Found {divs} ast.Div nodes"
    return floats, complex_cnt, divs


def reach_matrix(n, arcs):
    """Exact transitive closure via BFS (arcs is iterable of (u, v, ...))."""
    adj = [set() for _ in range(n)]
    for e in arcs:
        adj[e[0]].add(e[1])
    rm = [[False] * n for _ in range(n)]
    for s in range(n):
        q = deque([s])
        rm[s][s] = True
        while q:
            u = q.popleft()
            for v in adj[u]:
                if not rm[s][v]:
                    rm[s][v] = True
                    q.append(v)
    return rm


def has_simple_odd_weight_cycle(n, warcs):
    """Exact DFS for a simple directed cycle of odd total weight mod 2.
    warcs is a list of (u, v, w_mod2) allowing self-loops and parallel arcs.
    """
    adj = [[] for _ in range(n)]
    for u, v, w in warcs:
        if u == v:
            if w & 1:
                return True
            continue
        adj[u].append((v, w & 1))

    # Fix start vertex s as the minimum vertex in the cycle to avoid duplicates
    for s in range(n):
        def dfs(u, par, vis):
            for v, w in adj[u]:
                if v == s:
                    if (par ^ w) == 1:
                        return True
                elif v > s and not ((vis >> v) & 1):
                    if dfs(v, par ^ w, vis | (1 << v)):
                        return True
            return False

        if dfs(s, 0, 1 << s):
            return True
    return False


def build_signed_double_cover(n, warcs):
    """Build H' = (V x {0, 1}, E_{H'}) from (u, v, w_mod2) arcs."""
    has_odd_loop = any(u == v and (w & 1) for u, v, w in warcs)
    rm = reach_matrix(n, warcs)
    adj_hp = [set() for _ in range(2 * n)]
    for u, v, w in warcs:
        if u == v:
            continue
        if rm[u][v] and rm[v][u]:
            p = w & 1
            for b in (0, 1):
                x = 2 * u + b
                y = 2 * v + (b ^ p)
                adj_hp[x].add(y)
                adj_hp[y].add(x)
    return has_odd_loop, adj_hp


def connected_components(num_v, adj):
    comp = [-1] * num_v
    cid = 0
    for s in range(num_v):
        if comp[s] != -1:
            continue
        q = deque([s])
        comp[s] = cid
        while q:
            u = q.popleft()
            for v in adj[u]:
                if comp[v] == -1:
                    comp[v] = cid
                    q.append(v)
        cid += 1
    return comp


def check_double_cover_oracle(n, warcs):
    has_odd_loop, adj_hp = build_signed_double_cover(n, warcs)
    if has_odd_loop:
        return True
    comp = connected_components(2 * n, adj_hp)
    return any(comp[2 * u] == comp[2 * u + 1] for u in range(n))


def rot_h_double_prime_2(n, adj_hp, node, port):
    """Explicit O(log n)-space involution rotation map for simple 3-regular H''_2.
    node = (v, w, c) with v in [0..N-1], w in [0..M-1], c in {0, 1},
    where N = 2*n and M = max(3, N).
    """
    N = 2 * n
    M = max(3, N)
    v, w, c = node
    if port == 0:
        return (v, (w - 1) % M, c), 1
    if port == 1:
        return (v, (w + 1) % M, c), 0
    assert port == 2
    if w < N and w in adj_hp[v]:
        return (w, v, c), 2
    return (v, w, 1 - c), 2


def verify_3reg_transform(n, adj_hp):
    N = 2 * n
    M = max(3, N)
    nodes = [(v, w, c) for c in (0, 1) for v in range(N) for w in range(M)]
    node_id = {x: i for i, x in enumerate(nodes)}
    adj_reg = [set() for _ in range(len(nodes))]
    for x in nodes:
        nbs = set()
        for p in (0, 1, 2):
            y, q = rot_h_double_prime_2(n, adj_hp, x, p)
            # Involution check
            x2, p2 = rot_h_double_prime_2(n, adj_hp, y, q)
            assert (x2, p2) == (x, p), f"non-involution at {x},{p}"
            # Simple loopless check
            assert y != x, f"self-loop at {x},{p}"
            assert y not in nbs, f"parallel edge at {x}"
            nbs.add(y)
            adj_reg[node_id[x]].add(node_id[y])
        assert len(nbs) == 3, f"deg != 3 at {x}"

    comp_hp = connected_components(N, adj_hp)
    comp_reg = connected_components(len(nodes), adj_reg)
    for u in range(N):
        for v in range(u, N):
            c_hp = comp_hp[u] == comp_hp[v]
            c_reg = comp_reg[node_id[(u, 0, 0)]] == comp_reg[node_id[(v, 0, 0)]]
            assert c_hp == c_reg, f"conn mismatch for {(u, v)}: {c_hp} vs {c_reg}"


def check_scc_bipartite_unweighted(n, edges):
    """Verify Lemma 1 directly (SCC underlying undirected bipartiteness)."""
    rm = reach_matrix(n, edges)
    has_loop = any(u == v for u, v in edges)
    if has_loop:
        return True
    adj_u = [set() for _ in range(n)]
    for u, v in edges:
        if rm[u][v] and rm[v][u]:
            adj_u[u].add(v)
            adj_u[v].add(u)
    col = [-1] * n
    for s in range(n):
        if col[s] != -1:
            continue
        col[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj_u[u]:
                if col[v] == -1:
                    col[v] = 1 - col[u]
                    q.append(v)
                elif col[v] == col[u]:
                    return True
    return False


def main():
    floats, complex_cnt, divs = ast_audit_self()
    print(f"AST_SELF_AUDIT_PASS floats={floats} complex={complex_cnt} div={divs}")

    rng = random.Random(20270101)

    # (a) Named edge cases (unweighted and {0,1}-weighted)
    named = [
        ("empty_1", 1, []),
        ("loop_wt0", 1, [(0, 0, 0)]),
        ("loop_wt1", 1, [(0, 0, 1)]),
        ("antiparallel_unwt", 2, [(0, 1, 1), (1, 0, 1)]),
        ("antiparallel_opp_wt", 2, [(0, 1, 0), (1, 0, 1)]),
        ("parallel_same_dir_opp_wt", 2, [(0, 1, 0), (0, 1, 1), (1, 0, 0)]),
        ("parallel_same_dir_no_back", 2, [(0, 1, 0), (0, 1, 1)]),
        ("disconnected_odd_in_second", 5, [(0, 1, 1), (1, 0, 1), (2, 3, 1), (3, 4, 1), (4, 2, 1)]),
        ("dag_plus_odd_chord_outside_scc", 4, [(0, 1, 1), (1, 2, 1), (2, 1, 1), (2, 3, 1), (0, 2, 1)]),
        ("overlapping_odd_and_even_scc", 4, [(0, 1, 1), (1, 2, 1), (2, 0, 1), (2, 3, 1), (3, 2, 1)]),
    ]
    for name, n, warcs in named:
        got_w = check_double_cover_oracle(n, warcs)
        want_w = has_simple_odd_weight_cycle(n, warcs)
        assert got_w == want_w, f"{name}: weighted got {got_w} != {want_w}"
        # Also verify 3-regularization on every named case
        _, adj_hp = build_signed_double_cover(n, warcs)
        verify_3reg_transform(n, adj_hp)
    print(f"NAMED_CASES_PASS count={len(named)}")

    # (b) Random unweighted digraphs n=1..7 (incl. self-loops, 2-cycles, disconnected; pure integer pct)
    unwt_yes = 0
    unwt_no = 0
    for trial in range(3000):
        n = 1 + (trial % 7)
        p_pct = rng.randint(5, 55)
        edges = []
        for u in range(n):
            for v in range(n):
                if rng.randrange(100) < p_pct:
                    edges.append((u, v))
        warcs = [(u, v, 1) for u, v in edges]
        a = check_scc_bipartite_unweighted(n, edges)
        b = check_double_cover_oracle(n, warcs)
        c = has_simple_odd_weight_cycle(n, warcs)
        assert a == b == c, f"unwt mismatch trial={trial} n={n}: scc={a} dc={b} dfs={c} edges={edges}"
        if c:
            unwt_yes += 1
        else:
            unwt_no += 1
    print(f"UNWEIGHTED_RANDOM_PASS total=3000 yes={unwt_yes} no={unwt_no} mismatches=0")

    # (c) Random {0,1}-weighted multidigraphs n=1..7 (allowing parallel opposite-parity arcs!)
    wt_yes = 0
    wt_no = 0
    for trial in range(3000):
        n = 1 + (trial % 7)
        p_pct = rng.randint(5, 45)
        warcs = []
        for u in range(n):
            for v in range(n):
                if rng.randrange(100) < p_pct:
                    warcs.append((u, v, 0))
                if rng.randrange(100) < p_pct:
                    warcs.append((u, v, 1))
        b = check_double_cover_oracle(n, warcs)
        c = has_simple_odd_weight_cycle(n, warcs)
        assert b == c, f"wt mismatch trial={trial} n={n}: dc={b} dfs={c} warcs={warcs}"
        if c:
            wt_yes += 1
        else:
            wt_no += 1
    print(f"WEIGHTED_MULTI_RANDOM_PASS total=3000 yes={wt_yes} no={wt_no} mismatches=0")

    # (d) Random simple 3-regularization transform verification n=1..6
    for trial in range(80):
        n = 1 + (trial % 6)
        p_pct = rng.randint(5, 50)
        warcs = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.randrange(100) < p_pct:
                    warcs.append((u, v, rng.randint(0, 1)))
        _, adj_hp = build_signed_double_cover(n, warcs)
        verify_3reg_transform(n, adj_hp)
    print("REG3_TRANSFORM_PASS total=80 deg=3_exact simple_loopless=True conn_exact=True")

    # (e) Check n=0 degenerate handling note (empty graph has 0 cycles -> False)
    assert has_simple_odd_weight_cycle(0, []) is False
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
