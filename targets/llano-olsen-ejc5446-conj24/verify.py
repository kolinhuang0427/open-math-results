r"""Zero-float executable verifier for Llano-Olsen (2017), Conjecture 24.

Verifies:
  1. Exact recurrence b(s) = D_{s-1} for s = 2..30 against E-JC 24(4) #P4.5 p. 14 table.
  2. Family T_{k,a} (k >= 2, 0 <= a <= floor(k/2)) plus C_3 = T_{1,0}:
     - valid circulant tournament partition J_{k,a} U (-J_{k,a}) = Z_n \ {0};
     - exact beta(T_{k,a}) == k + 1 via full bitmask DP over N^+(0) (m = k+a <= 15);
     - cyclic interval {0..k} acyclic (hence Lambda_{n,k+1} subseteq H_1(T_{k,a}));
     - tightness via 0-singleton triangle collapse (k <= 30) AND full unrestricted
       C_3-free 3-coloring search (n <= 13, without assuming Lemma 7);
     - explicit Lemma 2 proof-edge checks (k <= 30) and Lemma 3 Subcase 1/2
       cyclic-triangle checks (k <= 20).
  3. Lemma 1 (Proposition 11) explicit K = ceil(r*n/t) interval coloring:
     - coverage >= r for every v in Z_n (r = 2..8, 2 <= k <= 16, 0 <= a <= floor(k/2));
     - end-to-end explicit K-coloring acyclicity (topological sort) and surjectivity
       on composed tournaments C_3[C_3], T_{2,0}[C_3], T_{2,1}[C_3], T_{3,1}[C_3],
       plus direct lower-bound confirmation for dc(C_3[C_3]) == 3.
  4. Theorem inductive coverage check for s = 3..20 and all R in [2*b(s-1)-1, 4*b(s-1)+5],
     plus s = 7 remark (B(7) <= 23 vs table 25, and Prop 21(iii)-(iv) for R = 23, 24).
  5. Sanity check of cited Corollary 10 (C_{nn(p+1)+1}(J)) validity, tightness, and
     exact dc == nn + 1 on small cases.
  6. Mutation tests (6/6 caught) confirming checks detect violated hypotheses/bounds.

Pure-integer implementation: imports only {ast, sys}; uses divmod (no /, //, **, pow,
float, complex, Decimal, Fraction, eval, exec, compile, __import__). Run with:
  .venv/bin/python -B -W error -u verify.py
"""

import ast
import sys


ALLOWED_IMPORTS = {"ast", "sys"}
FORBIDDEN_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "pow",
    "eval",
    "exec",
    "compile",
    "__import__",
}


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    violations.append((node.lineno, f"import {alias.name}"))
        elif isinstance(node, ast.ImportFrom):
            violations.append((node.lineno, f"from {node.module} import ..."))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                violations.append((node.lineno, f"forbidden op {type(node.op).__name__}"))
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                violations.append((node.lineno, f"forbidden name {node.id}"))
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                violations.append((node.lineno, f"forbidden attr {node.attr}"))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                violations.append((node.lineno, f"forbidden constant {type(node.value).__name__}"))
    if violations:
        raise AssertionError(f"AST audit failed: {violations}")
    return len(list(ast.walk(tree)))


def floor_div(num, den):
    q, _ = divmod(num, den)
    return q


def ceil_div(num, den):
    q, r = divmod(num, den)
    return q + (1 if r > 0 else 0)


def mod_n(val, n):
    _, r = divmod(val, n)
    return r


def make_J_tka(k, a):
    m = k + a
    n = 2 * m + 1
    J = set(range(1, k + 1))
    for x in range(m + 1, m + a + 1):
        J.add(x)
    return n, m, J


def is_valid_circulant(n, J):
    _, rem = divmod(n, 2)
    if rem != 1 or n < 3 or 0 in J:
        return False
    m = floor_div(n - 1, 2)
    if len(J) != m:
        return False
    for j in range(1, n):
        in_j = j in J
        in_neg = (n - j) in J
        if in_j == in_neg:
            return False
    return True


def exact_beta_circulant(n, J):
    Jlist = sorted(J)
    m = len(Jlist)
    in_mask = [0] * m
    for i in range(m):
        u = Jlist[i]
        for j in range(m):
            if i != j and mod_n(u - Jlist[j], n) in J:
                in_mask[i] |= 1 << j
    size = 1 << m
    acyc = bytearray(size)
    acyc[0] = 1
    best = 0
    for mask in range(1, size):
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            i = lsb.bit_length() - 1
            if (mask & in_mask[i]) == 0:
                if acyc[mask ^ lsb]:
                    acyc[mask] = 1
                    c = mask.bit_count()
                    if c > best:
                        best = c
                break
            tmp ^= lsb
    return best + 1


def is_interval_acyclic(n, J, length):
    for i in range(length):
        for j in range(i + 1, length):
            if mod_n(j - i, n) not in J:
                return False
    return True


def zero_triangle_components(n, J):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx = find(x)
        ry = find(y)
        if rx != ry:
            parent[rx] = ry

    for u in J:
        for d in J:
            v = mod_n(u + d, n)
            if v != 0 and v not in J:
                union(u, v)
    return len(set(find(x) for x in range(1, n)))


def has_unrestricted_c3free_3coloring(n, J):
    # Break color symmetry: fix vertex 0 to color 0.
    # Also break swap(1, 2) symmetry: first vertex with nonzero color gets color 1.
    tris = []
    for a in range(n):
        for b in range(n):
            if b == a or mod_n(b - a, n) not in J:
                continue
            for c in range(n):
                if c == a or c == b:
                    continue
                if mod_n(c - b, n) in J and mod_n(a - c, n) in J:
                    if a < b and a < c:
                        tris.append((a, b, c))
    tri_by_max = [[] for _ in range(n)]
    for a, b, c in tris:
        mx = c if c > b else b
        tri_by_max[mx].append((a, b, c))
    colors = [0] * n

    def bt(idx, max_used):
        if idx == n:
            return max_used == 2
        limit = max_used + 1
        if limit > 2:
            limit = 2
        for col in range(limit + 1):
            colors[idx] = col
            bad = False
            for a, b, c in tri_by_max[idx]:
                if colors[a] != colors[b] and colors[b] != colors[c] and colors[a] != colors[c]:
                    bad = True
                    break
            if not bad:
                nxt_max = col if col > max_used else max_used
                if bt(idx + 1, nxt_max):
                    return True
        return False

    return bt(1, 0)


def check_b_recurrence():
    b = {2: 2}
    for s in range(3, 31):
        b[s] = ceil_div(3 * b[s - 1], 2)
    expected = [2, 3, 5, 8, 12, 18, 27, 41, 62, 93]
    for idx, val in enumerate(expected):
        assert b[idx + 2] == val, (idx + 2, b[idx + 2], val)
    return b


def check_lemma2_edges(k, a):
    n, m, J = make_J_tka(k, a)
    neg_J = set(range(1, n)) - J
    A = set(range(1, k + 1))
    C = set(range(k + 1, m + 1))
    B = set(range(m + 1, m + a + 1))
    D = set(range(m + a + 1, 2 * m + 1))
    assert J == (A | B) and neg_J == (C | D)
    assert len(A) == k and len(C) == a and len(B) == a and len(D) == k
    if a == 0:
        for u in A:
            assert mod_n((k + 1) - u, n) in J
        for v in D:
            assert (v - k) in A and mod_n(v - (v - k), n) in J
    else:
        for v in C:
            assert mod_n(v - k, n) in J
        for u in A:
            assert mod_n((k + 1) - u, n) in J
        for v in D:
            assert mod_n(v - (m + a), n) in J
        for u in B:
            assert mod_n((m + a + 1) - u, n) in J
        assert 1 in A and (m + a + 1) in D and mod_n((m + a + 1) - 1, n) == m + a and (m + a) in B


def check_lemma3_triangles(k, a):
    n, m, J = make_J_tka(k, a)
    neg_J = set(range(1, n)) - J
    # Verify arc sign rules between x in A and y = m + v in B
    for x in range(1, k + 1):
        for v in range(1, a + 1):
            y = m + v
            diff = mod_n(y - x, n)
            if v <= x <= v + a - 1:
                assert diff in neg_J, (k, a, x, v, diff)
            elif v + a <= x <= k:
                assert diff in J, (k, a, x, v, diff)
    # Verify Subcase 1 cyclic triangles (m+vmin, x0, x')
    for vmin in range(1, a + 1):
        assert vmin + a - 1 < k
        for x0 in range(vmin, vmin + a):
            for xp in range(vmin + a, k + 1):
                assert mod_n(x0 - (m + vmin), n) in J
                assert mod_n(xp - x0, n) in J
                assert mod_n((m + vmin) - xp, n) in J
    # Verify Subcase 2 cyclic triangles (m+vmin, m+vmax, x)
    for vmin in range(1, a + 1):
        for vmax in range(vmin + 1, a + 1):
            assert vmax + a - 1 < k
            for x in range(vmin + a, vmax + a):
                assert mod_n((m + vmax) - (m + vmin), n) in J
                assert mod_n(x - (m + vmax), n) in J
                assert mod_n((m + vmin) - x, n) in J


def is_induced_acyclic(adj_out, vertices):
    # Kahn topological sort on induced subdigraph
    vset = set(vertices)
    indeg = {v: 0 for v in vset}
    for u in vset:
        for v in adj_out[u]:
            if v in vset:
                indeg[v] += 1
    stack = [v for v in vset if indeg[v] == 0]
    seen = 0
    while stack:
        u = stack.pop()
        seen += 1
        for v in adj_out[u]:
            if v in vset:
                indeg[v] -= 1
                if indeg[v] == 0:
                    stack.append(v)
    return seen == len(vset)


def build_lemma1_coloring(n, J, t, u_n, u_J, u_coloring, r):
    K = ceil_div(r * n, t)
    assert K > r
    intervals = []
    for c in range(K):
        jc = floor_div(c * n, K)
        intervals.append(set(mod_n(jc + d, n) for d in range(t)))
    cover_for = []
    for v in range(n):
        cols = [c for c in range(K) if v in intervals[c]]
        assert len(cols) >= r, (n, t, r, v, cols)
        cover_for.append(cols[:r])
    # Build composition graph T[U]
    total = n * u_n
    adj_out = [[] for _ in range(total)]
    for v1 in range(n):
        for u1 in range(u_n):
            idx1 = v1 * u_n + u1
            for v2 in range(n):
                for u2 in range(u_n):
                    idx2 = v2 * u_n + u2
                    if idx1 == idx2:
                        continue
                    if (v1 != v2 and mod_n(v2 - v1, n) in J) or (
                        v1 == v2 and mod_n(u2 - u1, u_n) in u_J
                    ):
                        adj_out[idx1].append(idx2)
    coloring = {}
    for v in range(n):
        for u in range(u_n):
            coloring[v * u_n + u] = cover_for[v][u_coloring[u]]
    classes = [[] for _ in range(K)]
    for vtx, col in coloring.items():
        classes[col].append(vtx)
    used = 0
    for c in range(K):
        if classes[c]:
            used += 1
        assert is_induced_acyclic(adj_out, classes[c]), (n, t, r, c)
    assert used == K
    return K, adj_out


def check_c3_c3_dc_is_3():
    # Direct exhaustive check that C_3[C_3] (9 vertices) has no acyclic 2-coloring.
    n = 3
    J = {1}
    total = 9
    adj_out = [[] for _ in range(total)]
    for v1 in range(n):
        for u1 in range(n):
            i1 = v1 * n + u1
            for v2 in range(n):
                for u2 in range(n):
                    i2 = v2 * n + u2
                    if i1 != i2 and (
                        (v1 != v2 and mod_n(v2 - v1, n) in J)
                        or (v1 == v2 and mod_n(u2 - u1, n) in J)
                    ):
                        adj_out[i1].append(i2)
    # Fix vertex 0 to color 0; try all 2^8 assignments to remaining 8 vertices.
    for mask in range(1 << (total - 1)):
        c0 = [0]
        c1 = []
        for idx in range(1, total):
            if (mask >> (idx - 1)) & 1:
                c1.append(idx)
            else:
                c0.append(idx)
        if is_induced_acyclic(adj_out, c0) and is_induced_acyclic(adj_out, c1):
            raise AssertionError(f"Found 2-coloring of C_3[C_3]: {c0}, {c1}")
    return True


def check_covering_lemma1(r, k, a, override_K=None):
    n, m, _ = make_J_tka(k, a)
    t = k + 1
    K = ceil_div(r * n, t) if override_K is None else override_K
    intervals = []
    for c in range(K):
        jc = floor_div(c * n, K)
        intervals.append(set(mod_n(jc + d, n) for d in range(t)))
    for v in range(n):
        cnt = sum(1 for s in intervals if v in s)
        if cnt < r:
            return False
    return True


def theorem_assign(s, R, b, allow_bad_case3=False, force_case3=False):
    if s == 3:
        assert R >= 3
        if R == 3:
            return ("base_C3", 2, 1, 0, 3, 2, 3)
        q = floor_div(R, 2)
        a = R - 2 * q
        k = 2 * q - 1
        assert q >= 2 and 0 <= a <= 1 and 2 * a <= k
        n = 2 * (k + a) + 1
        dc_val = ceil_div(q * n, k + 1)
        return ("base_T", q, k, a, n, k + 1, dc_val)
    r = b[s - 1]
    if not force_case3:
        assert r >= 3 and R >= 2 * r - 1
    if (not force_case3) and R == 2 * r - 1:
        k = r - 1
        a = 0
        q = r
        tag = "case1"
    elif (not force_case3) and R <= 3 * r - 1:
        k = 2 * r - 1
        a = R - 2 * r
        q = r
        tag = "case2"
    else:
        q = floor_div(R, 2)
        a = R - 2 * q
        k = 2 * q - 1
        if not allow_bad_case3:
            assert q >= 2 * b[s - 2] - 1
            assert 6 * q - 6 * (2 * b[s - 2] - 1) >= r + 3
        tag = "case3"
    assert k >= 2 and q >= 2 and 0 <= 2 * a <= k
    n = 2 * (k + a) + 1
    dc_val = ceil_div(q * n, k + 1)
    return (tag, q, k, a, n, k + 1, dc_val)


def exact_dc_circulant(n, J):
    in_mask = [0] * n
    for u in range(n):
        for v in range(n):
            if u != v and mod_n(u - v, n) in J:
                in_mask[u] |= 1 << v
    full = (1 << n) - 1
    acyc = bytearray(1 << n)
    acyc[0] = 1
    for mask in range(1, 1 << n):
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            i = lsb.bit_length() - 1
            if (mask & in_mask[i]) == 0:
                if acyc[mask ^ lsb]:
                    acyc[mask] = 1
                break
            tmp ^= lsb
    if acyc[full]:
        return 1
    for m in range(1, 1 << (n - 1)):
        s1 = (m << 1) | 1
        if acyc[s1] and acyc[full ^ s1]:
            return 2
    for s1 in range(1, 1 << n, 2):
        if not acyc[s1]:
            continue
        rem = full ^ s1
        lsb = rem & -rem
        sub = rem
        while sub:
            if (sub & lsb) and acyc[sub] and acyc[rem ^ sub]:
                return 3
            sub = (sub - 1) & rem
    return 4


def check_cor10():
    # Corollary 10: r = nn + 1, p = (nn - 1)(t + 1) + 1, N = nn(p + 1) + 1
    checked = 0
    for nn in range(2, 5):
        for t in range(0, 3):
            p = (nn - 1) * (t + 1) + 1
            N = nn * (p + 1) + 1
            J = set()
            for i in range(nn):
                lo = i * p + i + 1
                hi = i * p + p - i * t
                for x in range(lo, hi + 1):
                    J.add(x)
            assert is_valid_circulant(N, J), (nn, t, N)
            assert zero_triangle_components(N, J) == 1, (nn, t, N)
            if N <= 13:
                d = exact_dc_circulant(N, J)
                assert d == nn + 1, (nn, t, d)
            checked += 1
    return checked


def run_mutations(b):
    caught = 0
    # M1: violating k >= 2a (k=3, a=2) breaks beta == k + 1
    n1, _, J1 = make_J_tka(3, 2)
    assert exact_beta_circulant(n1, J1) != 4
    caught += 1
    # M2: violating J symmetry (dropping 1 from J_{2,1}) fails validity check
    n2, _, J2 = make_J_tka(2, 1)
    J2_bad = set(J2)
    J2_bad.remove(1)
    assert not is_valid_circulant(n2, J2_bad)
    caught += 1
    # M3: using K - 1 colors in Lemma 1 fails coverage check
    assert not check_covering_lemma1(3, 5, 1, override_K=ceil_div(3 * 13, 6) - 1)
    caught += 1
    # M4: Lemma 17 index typo check (m=2 => C_5<1> has beta 3 != m-1=1)
    J_m2 = {2, 4}
    assert is_valid_circulant(5, J_m2)
    assert exact_beta_circulant(5, J_m2) == 3
    caught += 1
    # M5: forcing Case 3 at s=6, R=16 gives q=8 < 2*b(4)-1=9, caught by Case 3 guard
    failed_case3 = False
    try:
        theorem_assign(6, 16, b, allow_bad_case3=False, force_case3=True)
    except AssertionError:
        failed_case3 = True
    assert failed_case3
    assert floor_div(16, 2) < 2 * b[4] - 1
    caught += 1
    # M6: wrong cyclic step in T_{3,1} (adding 2 instead of 1 to interval) fails acyclicity
    n6, _, J6 = make_J_tka(3, 1)
    assert not is_interval_acyclic(n6, J6, 5)
    caught += 1
    return caught


def main():
    ast_nodes = ast_self_audit(__file__)
    b = check_b_recurrence()
    print(f"B_RECURRENCE_OK s=2..30 table_match=10 ast_nodes={ast_nodes}")

    # Check C_3 = T_{1,0}
    n0, _, J0 = make_J_tka(1, 0)
    assert is_valid_circulant(n0, J0)
    assert exact_beta_circulant(n0, J0) == 2
    assert is_interval_acyclic(n0, J0, 2)
    assert not has_unrestricted_c3free_3coloring(n0, J0)

    # Check T_{k,a} exhaustively
    dp_pairs = 0
    full_3col_pairs = 0
    edge_pairs = 0
    tri_pairs = 0
    for k in range(2, 31):
        for a in range(0, floor_div(k, 2) + 1):
            n, m, J = make_J_tka(k, a)
            assert is_valid_circulant(n, J), (k, a)
            assert is_interval_acyclic(n, J, k + 1), (k, a)
            assert zero_triangle_components(n, J) == 1, (k, a)
            check_lemma2_edges(k, a)
            edge_pairs += 1
            if k <= 20 and a >= 1:
                check_lemma3_triangles(k, a)
                tri_pairs += 1
            if m <= 15:
                beta = exact_beta_circulant(n, J)
                assert beta == k + 1, (k, a, beta)
                dp_pairs += 1
            if n <= 13:
                assert not has_unrestricted_c3free_3coloring(n, J), (k, a, n)
                full_3col_pairs += 1
    print(
        f"TKA_OK dp_pairs={dp_pairs} full_3col_pairs={full_3col_pairs} "
        f"edge_pairs={edge_pairs} tri_pairs={tri_pairs}"
    )

    # Check Lemma 1 interval covering
    cov_checks = 0
    for r in range(2, 9):
        for k in range(2, 17):
            for a in range(0, floor_div(k, 2) + 1):
                assert check_covering_lemma1(r, k, a), (r, k, a)
                cov_checks += 1
    print(f"LEMMA1_COVER_OK checks={cov_checks}")

    # End-to-end explicit Lemma 1 colorings on composed tournaments with U = C_3 (dc=2)
    c3_J = {1}
    c3_col = [0, 0, 1]  # {0, 1} acyclic, {2} acyclic
    e2e = []
    for k, a in [(1, 0), (2, 0), (2, 1), (3, 1)]:
        n, _, J = make_J_tka(k, a)
        K, _ = build_lemma1_coloring(n, J, k + 1, 3, c3_J, c3_col, 2)
        assert K == ceil_div(2 * n, k + 1)
        e2e.append((k, a, 3 * n, K))
    assert check_c3_c3_dc_is_3()
    print(f"LEMMA1_E2E_OK cases={e2e} c3_c3_dc=3")

    # Check Theorem coverage s = 3..20
    thm_checks = 0
    for s in range(3, 21):
        lo = 2 * b[s - 1] - 1
        hi = 4 * b[s - 1] + 5
        for R in range(lo, hi + 1):
            tag, q, k, a, n, t, dc_val = theorem_assign(s, R, b)
            assert dc_val == R, (s, R, tag, dc_val)
            thm_checks += 1
    # Check Remark 1 (s = 7: R = 23, 24)
    assert 2 * b[6] - 1 == 23
    assert theorem_assign(7, 23, b)[6] == 23
    assert theorem_assign(7, 24, b)[6] == 24
    assert ceil_div(15 * 3, 2) == 23 and ceil_div(16 * 3, 2) == 24
    print(f"THEOREM_COVERAGE_OK s=3..20 checks={thm_checks} s7_R23_24=OK")

    cor10 = check_cor10()
    print(f"COR10_OK checked={cor10}")

    caught = run_mutations(b)
    print(f"MUTATION_TESTS_OK caught={caught}/6")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
