#!/usr/bin/env python3
"""Pure-integer verifier for Chandran-Mathew (DMTCS 15:2, 2013, doi:10.46298/dmtcs.609).

Verifies the explicit bipartite graph family G_{m, r} (odd m >= 3, s = m + 2, even r >= 6)
defined in COUNTEREXAMPLE.md:
  - bipartiteness, simplicity, and connectedness on sr + (s - 1) vertices,
  - exact hub-distance potential f(h_{d, p}) from X_0 and s + 2 - f(h) from X_1,
  - full 4x4 block structure of G_{m, r}^{[m]} (universal hubs d >= 2, 4 zero blocks,
    9 complete blocks, A_1-B_1 perfect matching, X_0-B_2 and A_2-X_1 degree rules),
  - explicit induced C_6 = (0, 1, L - 2s, L - 2s + m, L - s + 1, m) in G_{m, r}^{[m]},
  - explicit induced C_r = (0, s, ..., (r - 1)s) in G_{m, r}^{[m+2]} with exact
    minimum non-adjacent odd distance s + 2,
  - even-power identities G_{m, r}^{[m]} = G_{m, r}^{[m+1]} and
    G_{m, r}^{[m+2]} = G_{m, r}^{[m+3]} (giving the even m >= 4 corollary),
  - exhaustive DFS ruling out any induced cycle of length >= 8 in G_{m, r}^{[m]}
    on (3, 6), (3, 8), (3, 10), and (5, 8) (and confirming a hole of length 6),
  - exhaustive DFS confirming C(G_{3, r}^{[5]}) = r (no hole of length >= r + 2)
    on r in (6, 8, 10, 12), plus positive self-tests on literal C_6 and C_8,
  - factual chord check on the lifted 24-cycle of Paul-Das (AADM 43(2), 2026)
    Theorem 4 Case 1 applied to G_{3, 8} (not a claim about k = 4).
"""

import ast


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_attrs_set = {
        "truediv",
        "floordiv",
        "mod",
        "pow",
        "divmod",
        "uniform",
        "random",
        "gauss",
        "system",
        "popen",
        "Popen",
        "run",
        "urlopen",
        "Request",
    }
    bad_names_set = {
        "float",
        "complex",
        "Fraction",
        "Decimal",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "globals",
        "locals",
        "vars",
        "divmod",
        "pow",
    }
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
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
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            val_tname = type(node.value).__name__
            if val_tname == "float":
                fconsts = fconsts + 1
            elif val_tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in bad_attrs_set:
                bad_attr = bad_attr + 1
        elif isinstance(node, ast.Name):
            if node.id in bad_names_set:
                bad_names = bad_names + 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
    assert imports == {"ast"}, f"bad imports: {imports}"
    assert binops <= {"Add", "Sub", "Mult"}, f"bad binops: {binops}"
    assert augops == set(), f"bad augops: {augops}"
    assert unops <= {"Not", "USub"}, f"bad unops: {unops}"
    assert fconsts == 0 and cconsts == 0, f"bad consts: {fconsts}, {cconsts}"
    assert open_calls == 1, f"bad open_calls: {open_calls}"
    assert bad_attr == 0 and bad_names == 0, f"bad attr/name: {bad_attr}, {bad_names}"
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_attr=" + str(bad_attr)
        + " bad_names=" + str(bad_names)
        + " nodes=" + str(nodes)
    )


def parity(x):
    """Exact parity (0 if even, 1 if odd) using only Add/Sub."""
    while x >= 2:
        x = x - 2
    while x < 0:
        x = x + 2
    return x


def mod_pos(x, modulus):
    """Exact residue in [0, modulus - 1] using only Add/Sub."""
    while x >= modulus:
        x = x - modulus
    while x < 0:
        x = x + modulus
    return x


def half_floor(x):
    """Largest integer q with 2 * q <= x, for x >= 0."""
    q = 0
    acc = 0
    while acc + 2 <= x:
        acc = acc + 2
        q = q + 1
    return q


def build_gmr(m, r):
    s = m + 2
    L = s * r
    half = half_floor(s - 1)
    n = L + 2 * half
    adj = [set() for _ in range(n)]
    color = [0] * n
    for v in range(L):
        color[v] = parity(v)
        nxt = v + 1
        if nxt == L:
            nxt = 0
        adj[v].add(nxt)
        adj[nxt].add(v)
    hubs = []
    for d in range(1, half + 1):
        he = L + 2 * (d - 1)
        ho = he + 1
        color[he] = 0
        color[ho] = 1
        hubs.append((d, 0, he))
        hubs.append((d, 1, ho))
        for v in range(L):
            rm = mod_pos(v, s)
            if rm == d or rm == s - d:
                h = he if color[v] == 1 else ho
                adj[h].add(v)
                adj[v].add(h)
    return n, L, s, half, adj, color, hubs


def bfs_dists(n, adj, src):
    dist = [-1] * n
    dist[src] = 0
    queue = [src]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        du = dist[u]
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = du + 1
                queue.append(v)
    return dist


def check_bipartite_simple_connected(n, adj, color, all_dists):
    for u in range(n):
        assert u not in adj[u], "self-loop"
        for v in adj[u]:
            assert u in adj[v], "asymmetric edge"
            assert color[u] != color[v], "not bipartite"
    for v in range(n):
        assert all_dists[0][v] >= 0, "disconnected"


def build_bip_power(n, all_dists, color, max_odd):
    pow_adj = [set() for _ in range(n)]
    for u in range(n):
        du = all_dists[u]
        cu = color[u]
        for v in range(n):
            if cu != color[v] and du[v] <= max_odd:
                pow_adj[u].add(v)
    return pow_adj


def find_induced_cycle_ge(n, adj, min_len):
    """Exact DFS search for an induced cycle of length >= min_len (>= 3)."""
    assert min_len >= 3
    for start in range(n):
        stack = [([start], {start})]
        while stack:
            path, in_path = stack.pop()
            cur = path[-1]
            plen = len(path)
            for nxt in sorted(adj[cur]):
                if nxt <= start or nxt in in_path:
                    continue
                # Check chords only against interior vertices path[1 .. plen - 2].
                chord = False
                idx = 1
                while idx < plen - 1:
                    if nxt in adj[path[idx]]:
                        chord = True
                        break
                    idx = idx + 1
                if chord:
                    continue
                if plen >= 2 and nxt in adj[start]:
                    cyc = path + [nxt]
                    if len(cyc) >= min_len:
                        return cyc
                    # Do not extend past a vertex already adjacent to start.
                    continue
                new_path = path + [nxt]
                new_set = set(in_path)
                new_set.add(nxt)
                stack.append((new_path, new_set))
    return None


def make_cycle_adj(k):
    adj = [set() for _ in range(k)]
    for i in range(k):
        nxt = i + 1
        if nxt == k:
            nxt = 0
        adj[i].add(nxt)
        adj[nxt].add(i)
    return adj


def self_test_cycle_finder():
    c6 = make_cycle_adj(6)
    got6 = find_induced_cycle_ge(6, c6, 6)
    assert got6 is not None and len(got6) == 6 and is_induced_cycle(c6, got6)
    assert find_induced_cycle_ge(6, c6, 7) is None
    c8 = make_cycle_adj(8)
    got8 = find_induced_cycle_ge(8, c8, 8)
    assert got8 is not None and len(got8) == 8 and is_induced_cycle(c8, got8)
    assert find_induced_cycle_ge(8, c8, 4) is not None
    assert find_induced_cycle_ge(8, c8, 9) is None


def is_induced_cycle(adj, cyc):
    k = len(cyc)
    assert len(set(cyc)) == k
    for i in range(k):
        u = cyc[i]
        for j in range(i + 1, k):
            v = cyc[j]
            adj_in_c = (j == i + 1) or (i == 0 and j == k - 1)
            assert (v in adj[u]) == adj_in_c, f"cycle chord/miss at ({u},{v})"
    return True


def verify_pair(m, r, run_pm_dfs=True, run_pm2_dfs=False):
    n, L, s, half, adj, color, hubs = build_gmr(m, r)
    all_dists = [bfs_dists(n, adj, u) for u in range(n)]
    check_bipartite_simple_connected(n, adj, color, all_dists)

    # Check exact hub-distance potential f(h_{d, p}) from X_0 and s + 2 - f(h) from X_1
    X0 = {v for v in range(L) if mod_pos(v, s) == 0 and color[v] == 0}
    X1 = {v for v in range(L) if mod_pos(v, s) == 0 and color[v] == 1}
    for d, p, h in hubs:
        f_val = d + 1 if parity(d) == 1 - p else s - d + 1
        d_x0 = min(all_dists[x][h] for x in X0)
        d_x1 = min(all_dists[x][h] for x in X1)
        assert d_x0 == f_val, f"f mismatch X0: {m},{r},{d},{p}: {d_x0} != {f_val}"
        assert d_x1 == s + 2 - f_val, f"f mismatch X1: {m},{r},{d},{p}: {d_x1} != {s + 2 - f_val}"

    pm = build_bip_power(n, all_dists, color, m)
    pm2 = build_bip_power(n, all_dists, color, m + 2)

    # Check 4x4 block structure of G_{m, r}^{[m]} and universal hubs (d >= 2)
    A1 = {v for v in range(L) if mod_pos(v, s) in (1, s - 1) and color[v] == 0}
    B1 = {v for v in range(L) if mod_pos(v, s) in (1, s - 1) and color[v] == 1}
    A2 = {v for v in range(L) if mod_pos(v, s) not in (0, 1, s - 1) and color[v] == 0}
    B2 = {v for v in range(L) if mod_pos(v, s) not in (0, 1, s - 1) and color[v] == 1}
    h0 = L
    h1 = L + 1
    even_all = {v for v in range(n) if color[v] == 0}
    odd_all = {v for v in range(n) if color[v] == 1}

    for d, p, h in hubs:
        if d >= 2:
            opp = odd_all if p == 0 else even_all
            assert pm[h] == opp, f"hub {d},{p} not universal"

    for u in X0.union({h0}):
        for v in X1.union({h1}):
            assert v not in pm[u], f"unexpected edge {u}-{v}"

    for P, Q in [
        (X0, B1),
        (A1, X1),
        (A1, B2),
        (A1, {h1}),
        (A2, B1),
        (A2, B2),
        (A2, {h1}),
        ({h0}, B1),
        ({h0}, B2),
    ]:
        for u in P:
            for v in Q:
                assert v in pm[u], f"missing complete edge {u}-{v}"

    for u in A1:
        assert len(pm[u].intersection(B1)) == 1
    for v in B1:
        assert len(pm[v].intersection(A1)) == 1

    B2_nonuniv = {v for v in B2 if mod_pos(v, s) in (2, s - 2)}
    B2_univ = B2 - B2_nonuniv
    for v in B2_univ:
        assert X0 <= pm[v]
    for v in B2_nonuniv:
        assert len(pm[v].intersection(X0)) == 1

    A2_nonuniv = {u for u in A2 if mod_pos(u, s) in (2, s - 2)}
    A2_univ = A2 - A2_nonuniv
    for u in A2_univ:
        assert X1 <= pm[u]
    for u in A2_nonuniv:
        assert len(pm[u].intersection(X1)) == 1

    # Explicit induced C_6 in G_{m, r}^{[m]}
    c6 = [0, 1, L - 2 * s, L - 2 * s + m, L - 2 * s + m + 3, m]
    assert is_induced_cycle(pm, c6)

    # Explicit induced C_r in G_{m, r}^{[m+2]}
    cr = [s * i for i in range(r)]
    assert is_induced_cycle(pm2, cr)
    min_nonadj_odd = -1
    for i in range(r):
        for j in range(i + 1, r):
            if color[cr[i]] != color[cr[j]] and not (j == i + 1 or (i == 0 and j == r - 1)):
                d_ij = all_dists[cr[i]][cr[j]]
                if min_nonadj_odd == -1 or d_ij < min_nonadj_odd:
                    min_nonadj_odd = d_ij
    assert min_nonadj_odd == s + 2, f"expected min_nonadj_odd={s+2}, got {min_nonadj_odd}"

    # Verify G_{m, r}^{[m]} = G_{m, r}^{[m+1]} and G_{m, r}^{[m+2]} = G_{m, r}^{[m+3]}
    pm_e = build_bip_power(n, all_dists, color, m + 1)
    pm2_e = build_bip_power(n, all_dists, color, m + 3)
    assert pm_e == pm and pm2_e == pm2

    if run_pm_dfs:
        hole6 = find_induced_cycle_ge(n, pm, 6)
        assert hole6 is not None and len(hole6) == 6 and is_induced_cycle(pm, hole6)
        hole8 = find_induced_cycle_ge(n, pm, 8)
        assert hole8 is None, f"found hole >= 8 in G_{m},{r}^[{m}]: {hole8}"

    if run_pm2_dfs:
        holer = find_induced_cycle_ge(n, pm2, r)
        assert holer is not None and len(holer) == r and is_induced_cycle(pm2, holer)
        holer2 = find_induced_cycle_ge(n, pm2, r + 2)
        assert holer2 is None, f"found hole >= {r + 2} in G_{m},{r}^[{m + 2}]: {holer2}"

    return n, min_nonadj_odd, c6


def check_paul_das_case1():
    """Factual check of the chord (0, 9) on the lifted 24-cycle for G_{3, 8}."""
    m = 3
    r = 8
    n, L, s, half, adj, color, hubs = build_gmr(m, r)
    all_dists = [bfs_dists(n, adj, u) for u in range(n)]
    pm = build_bip_power(n, all_dists, color, m)
    c24 = []
    for i in range(r):
        base = s * i
        c24.append(base)
        c24.append(base + 3)
        c24.append(base + 4)
    for i in range(len(c24)):
        u = c24[i]
        v = c24[mod_pos(i + 1, len(c24))]
        assert v in pm[u], f"missing C24 edge {u}-{v}"
    # Chord (0, 9) is realized by the length-3 path (0, 1, h_{1, 0}, 9) in G_{3, 8}.
    h0 = L
    assert 1 in adj[0] and h0 in adj[1] and 9 in adj[h0]
    assert 9 in pm[0] and all_dists[0][9] == 3
    assert c24[0] == 0 and c24[5] == 9
    return len(c24), all_dists[0][9]


def main():
    audit_line = ast_self_audit(__file__)
    print(audit_line)
    self_test_cycle_finder()
    results = []
    for m, r, full_pm, full_pm2 in [
        (3, 6, True, True),
        (3, 8, True, True),
        (3, 10, True, True),
        (3, 12, False, True),
        (5, 8, True, False),
        (5, 10, False, False),
        (7, 8, False, False),
        (9, 8, False, False),
    ]:
        n, min_odd, c6 = verify_pair(m, r, run_pm_dfs=full_pm, run_pm2_dfs=full_pm2)
        c_tag = f"C={r}" if full_pm2 else f"C>={r}"
        results.append(f"({m},{r}:n={n},{c_tag},d={min_odd},dfs={int(full_pm)},dfs2={int(full_pm2)})")
    # Check exact induced C_6 for (3, 8): [0, 1, 30, 33, 36, 3]
    n8, L8, s8, half8, adj8, col8, hubs8 = build_gmr(3, 8)
    D8 = [bfs_dists(n8, adj8, u) for u in range(n8)]
    p3_8 = build_bip_power(n8, D8, col8, 3)
    assert is_induced_cycle(p3_8, [0, 1, 30, 33, 36, 3])
    c24_len, chord_d = check_paul_das_case1()
    print(
        "DMTCS609_VERIFY_OK self_test=C6,C8 "
        + " ".join(results)
        + f" pd_c24={c24_len}:chord_0_9_d={chord_d} ALL_CHECKS_PASSED"
    )


main()
