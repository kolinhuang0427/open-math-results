#!/usr/bin/env python3
"""
Independent pure-integer, zero-float, zero-bitwise verification script for:
targets/buhrman-cs9902005-mutual-search-row-conj

Disproof of the Buhrman-Franklin-Garay-Hoepman-Tromp-Vitanyi
(arXiv:cs/9902005v1, Sec. 6, pp. 15-16; JACM 46(4):517-536, 1999)
row-length conjecture for synchronous two-agent Mutual Search.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# AST self-audit: imports == {'ast', 'sys'}, zero floats, only Add/Sub/Mult
# ---------------------------------------------------------------------------
def ast_audit_self():
    path = __file__
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Disallowed constant type: {type(node.value)}")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed BinOp: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "eval", "exec", "complex"):
                raise AssertionError(f"Disallowed call: {node.func.id}")
    if imports != {"ast", "sys"}:
        raise AssertionError(f"Unexpected imports: {sorted(imports)}")
    return len(list(ast.walk(tree)))


# ---------------------------------------------------------------------------
# Pure-integer helpers (no //, no %, no bitwise ops)
# ---------------------------------------------------------------------------
def mod_pos(a, b):
    if b <= 0:
        raise AssertionError("Modulus must be positive")
    while a < 0:
        a = a + b
    while a >= b:
        a = a - b
    return a


def floor_half(x):
    if x < 0:
        raise AssertionError("Expected non-negative integer")
    q = 0
    while 2 * (q + 1) <= x:
        q = q + 1
    return q


def ceil_quarter(x):
    if x < 0:
        raise AssertionError("Expected non-negative integer")
    q = 0
    while 4 * q < x:
        q = q + 1
    return q


def tri(s):
    """Return s * (s + 1) / 2 using exact integer arithmetic."""
    return floor_half(s * (s + 1))


# ---------------------------------------------------------------------------
# Tournament construction T_m (n = 3m + 1, c = 2m)
# ---------------------------------------------------------------------------
def build_Tm(m):
    if m < 1:
        raise AssertionError("m must be >= 1")
    b = 2 * m + 1
    n = m + b  # 3m + 1
    adj = [[0] * n for _ in range(n)]

    # 1. Transitive tournament on S = {0..m-1}
    for s in range(m):
        for sp in range(s + 1, m):
            adj[s][sp] = 1

    # 2. Regular circulant tournament on B = {m..3m}
    for i in range(b):
        for d in range(1, m + 1):
            j = mod_pos(i + d, b)
            adj[m + i][m + j] = 1

    # 3. Between S and B: p(s, a) = s(s+1)/2 + a, j = p mod 2m
    mod_b = 2 * m
    for s in range(m):
        seen_j = set()
        for a in range(s + 1):
            p = tri(s) + a
            j = mod_pos(p, mod_b)
            if j in seen_j:
                raise AssertionError(f"Duplicate target j={j} for s={s} at m={m}")
            seen_j.add(j)
            adj[s][m + j] = 1
        for j in range(b):
            if adj[s][m + j] == 0:
                adj[m + j][s] = 1

    check_tournament(n, adj)
    return n, adj


def check_tournament(n, adj):
    total = 0
    for i in range(n):
        if adj[i][i] != 0:
            raise AssertionError(f"Self-loop at {i}")
        for j in range(i + 1, n):
            s = adj[i][j] + adj[j][i]
            if s != 1:
                raise AssertionError(f"Invalid pair ({i},{j}): sum={s}")
            total = total + 1
    if 2 * total != n * (n - 1):
        raise AssertionError("Edge count mismatch")


def build_retirement_order(m, adj):
    order = []
    # Phase s = 0..m-1
    for s in range(m):
        # Substep 1: s -> s' (s < s' < m)
        for sp in range(s + 1, m):
            assert adj[s][sp] == 1
            order.append((s, sp))
        # Substep 2: s -> v (v in B)
        for j in range(2 * m + 1):
            if adj[s][m + j] == 1:
                order.append((s, m + j))
        # Substep 3: v -> s (v in B)
        for j in range(2 * m + 1):
            if adj[m + j][s] == 1:
                order.append((m + j, s))
    # Phase m: u -> v (u, v in B)
    for i in range(2 * m + 1):
        for j in range(2 * m + 1):
            if adj[m + i][m + j] == 1:
                order.append((m + i, m + j))
    return order


def verify_order_both_defs(n, adj, ret_order):
    """Verify retirement order under BOTH Def. 4 (backward) and Def. 2 (forward)."""
    expected_m = floor_half(n * (n - 1))
    if len(ret_order) != expected_m:
        raise AssertionError(f"Order length {len(ret_order)} != {expected_m}")

    # Def. 4: backward retirement cost c(e) = r[i] + r[j]
    r = [sum(adj[i]) for i in range(n)]
    seen = set()
    max_def4 = 0
    for i, j in ret_order:
        if adj[i][j] != 1 or (i, j) in seen:
            raise AssertionError(f"Invalid/duplicate edge {(i, j)}")
        seen.add((i, j))
        val = r[i] + r[j]
        if val > max_def4:
            max_def4 = val
        r[i] = r[i] - 1
    for i in range(n):
        if r[i] != 0:
            raise AssertionError(f"Unretired edges left at {i}: {r[i]}")

    # Def. 2: chronological execution c(e) = |E_i^{<e}| + 1 + |E_j^{<e}|
    asked = [0] * n
    max_def2 = 0
    chrono = list(reversed(ret_order))
    for i, j in chrono:
        asked[i] = asked[i] + 1
        cost_e = asked[i] + asked[j]
        if cost_e > max_def2:
            max_def2 = cost_e
    for i in range(n):
        if asked[i] != sum(adj[i]):
            raise AssertionError(f"Chronological count mismatch at {i}")

    if max_def4 != max_def2:
        raise AssertionError(f"Def4={max_def4} != Def2={max_def2}")
    return max_def4


def greedy_optimal_cost(n, adj):
    """Lemma 4 exact greedy retirement cost for the underlying tournament."""
    r = [sum(adj[i]) for i in range(n)]
    edges = [(i, j) for i in range(n) for j in range(n) if adj[i][j] == 1]
    rem = list(range(len(edges)))
    max_cost = 0
    order = []
    while rem:
        best_pos = 0
        ei, ej = edges[rem[0]]
        best_val = r[ei] + r[ej]
        pos = 1
        while pos < len(rem):
            ti, tj = edges[rem[pos]]
            val = r[ti] + r[tj]
            if val < best_val:
                best_val = val
                best_pos = pos
            pos = pos + 1
        if best_val > max_cost:
            max_cost = best_val
        idx = rem.pop(best_pos)
        bi, bj = edges[idx]
        r[bi] = r[bi] - 1
        order.append((bi, bj))
    check_c = verify_order_both_defs(n, adj, order)
    assert check_c == max_cost
    return max_cost


def adj_from_bitmasks(n, masks):
    """Convert list of integer bitmasks into 0/1 adjacency matrix without bitwise ops."""
    adj = [[0] * n for _ in range(n)]
    for i in range(n):
        val = masks[i]
        for j in range(n):
            bit = mod_pos(val, 2)
            adj[i][j] = bit
            val = floor_half(val)
        assert val == 0
    return adj


def verify_family_Tm():
    violating_ms = []
    for m in range(1, 26):
        n, adj = build_Tm(m)
        degs = sorted(sum(adj[i]) for i in range(n))
        ret_order = build_retirement_order(m, adj)
        c = verify_order_both_defs(n, adj, ret_order)
        assert c == 2 * m, f"Expected c=2m={2*m}, got {c} at m={m}"

        # Verify greedy optimal refinement cost for m <= 12
        if m <= 12:
            c_opt = greedy_optimal_cost(n, adj)
            assert c_opt == 2 * m, f"Greedy opt {c_opt} != {2*m} at m={m}"

        # Verify exact row length formulas
        assert degs[0] == m
        assert degs[n - 1] == 2 * m  # saturated
        for s in range(m):
            assert sum(adj[s]) == m
        assert sum(adj[3 * m]) == 2 * m
        expected_dm = 2 * m - ceil_quarter(m + 1)
        assert degs[m] == expected_dm, f"d[m]={degs[m]} != {expected_dm} at m={m}"

        # Check hypothesis: d_(0) >= floor(c/2) (here equal to c/2 = m)
        assert degs[0] >= floor_half(c)

        # Check exact violation formula: 2*d[m] - (c + m) = m - 2*ceil((m+1)/4)
        lhs = 2 * degs[m] - (c + m)
        rhs = m - 2 * ceil_quarter(m + 1)
        assert lhs == rhs
        # Check linear lower bound: 2 * lhs >= m - 4
        assert 2 * lhs >= m - 4

        if m == 3 or m >= 5:
            assert lhs > 0, f"Expected violation at m={m}, got {lhs}"
            violating_ms.append(m)
        else:
            assert lhs <= 0

    return violating_ms


def verify_T3_global_optimality():
    """Prove no MS algorithm on n=10 sites has cost <= 5 using Lemma 6."""
    n = 10
    needed = floor_half(n * (n - 1))
    assert needed == 45
    for c in range(6):
        upper = 0
        for k in range(n):
            bound_k = floor_half(c + 2 * k)
            if c < bound_k:
                bound_k = c
            upper = upper + bound_k
        assert upper < needed, f"Cost {c} not ruled out: upper={upper} >= {needed}"
    # Confirm T_3 exact sorted row lengths and violation
    n3, adj3 = build_Tm(3)
    assert n3 == 10
    degs3 = sorted(sum(adj3[i]) for i in range(10))
    assert degs3 == [3, 3, 3, 5, 5, 5, 5, 5, 5, 6]
    assert 2 * degs3[3] == 10 and 6 + 3 == 9  # 10 > 9 => 5 > 4.5
    return upper  # at c=5, upper == 44


def verify_small_odd_n8():
    """Also verify the n=8, c=5 odd-cost counterexample."""
    n = 8
    masks = [86, 156, 72, 225, 108, 71, 130, 53]
    adj = adj_from_bitmasks(n, masks)
    check_tournament(n, adj)
    degs = sorted(sum(adj[i]) for i in range(n))
    assert degs == [2, 2, 4, 4, 4, 4, 4, 4]
    c = greedy_optimal_cost(n, adj)
    assert c == 5
    assert degs[0] == floor_half(c)  # 2 == floor(5/2)
    assert 2 * degs[2] > c + 2       # 8 > 7 => 4 > 3.5
    return c, degs


def main():
    ast_nodes = ast_audit_self()
    violating_ms = verify_family_Tm()
    upper_c5 = verify_T3_global_optimality()
    c8, degs8 = verify_small_odd_n8()
    print(f"AST_AUDIT_OK nodes={ast_nodes}")
    print(f"FAMILY_TM_OK tested=1..25 greedy_opt=1..12 violating_count={len(violating_ms)}")
    print(f"T3_GLOBAL_OPT_OK n=10 c=6 lemma6_upper_c5={upper_c5} lt_45=True")
    print(f"SMALL_ODD_N8_OK n=8 c={c8} degs={degs8}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
