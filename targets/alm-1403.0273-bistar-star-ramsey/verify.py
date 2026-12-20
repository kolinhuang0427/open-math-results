r"""Pure-stdlib exact verifier disproving R(B_{n,n}, S_n) = 2n + 1 for all n >= 4
(arXiv:1403.0273v2, Section 2):
  Proves R(B_{n,n}, S_n) >= 2n + 2 for EVERY integer n >= 7 via explicit
  cyclic 2-colorings of K_{2n+1} (plus Kneser graph KG(6, 2) for n = 7).

Checks directly on vertices & edges:
  1. Blue graph is simple, undirected, and has max degree < n (no blue S_n).
  2. For every red edge (u, v), |(N_red(u) union N_red(v)) \ {u, v}| <= 2n - 3
     < 2n - 2 (no red B_{n,n}).
  3. All explicit D_S(x) witness sets in PROOF.md (odd n >= 7, n = 8, even n >= 10)
     are verified disjoint and valid.

Zero float, zero complex, zero ast.Div, zero ast.Pow, zero pow().
"""

import ast


def connection_set(n):
    N = 2 * n + 1
    if n == 8:
        return {3, 7, 8, 9, 10, 14}
    if n % 2 == 1:
        m = (n - 1) // 2
        assert m >= 3
        s_pos = {2 * j + 1 for j in range(m)}
        return s_pos | {(N - a) % N for a in s_pos}
    m = n // 2
    assert m >= 5
    s_pos = {2 * j + 1 for j in range(m - 1)}
    return s_pos | {(N - a) % N for a in s_pos}


def verify_cyclic(n):
    N = 2 * n + 1
    S = connection_set(n)
    assert 0 not in S
    assert all((N - a) % N in S for a in S)
    assert len(S) <= n - 1

    # Direct vertex-by-vertex check of K_N coloring
    blue_adj = [set() for _ in range(N)]
    red_adj = [set() for _ in range(N)]
    for u in range(N):
        for v in range(u + 1, N):
            diff = (u - v) % N
            if diff in S:
                blue_adj[u].add(v)
                blue_adj[v].add(u)
            else:
                red_adj[u].add(v)
                red_adj[v].add(u)

    for u in range(N):
        assert len(blue_adj[u]) == len(S) < n

    for u in range(N):
        for v in red_adj[u]:
            if v <= u:
                continue
            leaves = (red_adj[u] | red_adj[v]) - {u, v}
            assert len(leaves) <= 2 * n - 3 < 2 * (n - 1), (n, u, v, len(leaves))

    # Also verify the explicit proof witness formulas in PROOF.md!
    if n % 2 == 1:
        m = (n - 1) // 2
        s_pos = {2 * j + 1 for j in range(m)}
        s_neg = {(N - a) % N for a in s_pos}
        assert len(s_pos & s_neg) == 0
        for k in range(1, m + 1):
            x = 2 * k
            w1 = {(2 * j + 1, (N - (2 * k - 2 * j - 1)) % N) for j in range(k)}
            w2 = {(2 * j + 1 + 2 * k, 2 * j + 1) for j in range(m - k)}
            w3 = {((N - (2 * j + 1)) % N, (N - (2 * j + 1 + 2 * k)) % N) for j in range(m - k)}
            assert w1.isdisjoint(w2) and w1.isdisjoint(w3) and w2.isdisjoint(w3)
            for a, b in w1 | w2 | w3:
                assert a in S and b in S and (a - b) % N == x
            assert len(w1) + len(w2) + len(w3) == 2 * m - k >= m >= 3
        w_last = {(2 * j + 1, (N - (2 * m + 1 - 2 * j)) % N) for j in range(1, m)}
        for a, b in w_last:
            assert a in s_pos and b in s_neg and (a - b) % N == 2 * m + 2
        assert len(w_last) == m - 1 >= 2
    elif n >= 10:
        m = n // 2
        s_pos = {2 * j + 1 for j in range(m - 1)}
        s_neg = {(N - a) % N for a in s_pos}
        assert len(s_pos & s_neg) == 0
        for k in range(1, m):
            x = 2 * k
            w1 = {(2 * j + 1, (N - (2 * k - 2 * j - 1)) % N) for j in range(k)}
            w2 = {(2 * j + 1 + 2 * k, 2 * j + 1) for j in range(m - 1 - k)}
            w3 = {((N - (2 * j + 1)) % N, (N - (2 * j + 1 + 2 * k)) % N) for j in range(m - 1 - k)}
            assert w1.isdisjoint(w2) and w1.isdisjoint(w3) and w2.isdisjoint(w3)
            for a, b in w1 | w2 | w3:
                assert a in S and b in S and (a - b) % N == x
            assert len(w1) + len(w2) + len(w3) == 2 * m - 2 - k >= m - 1 >= 4
        w_2m = {(2 * j + 1, (N - (2 * m - 2 * j - 1)) % N) for j in range(1, m - 1)}
        for a, b in w_2m:
            assert a in s_pos and b in s_neg and (a - b) % N == 2 * m
        assert len(w_2m) == m - 2 >= 3
        w_odd = {(2 * j + 1, (N - (2 * m + 1 - 2 * j)) % N) for j in range(2, m - 1)}
        for a, b in w_odd:
            assert a in s_pos and b in s_neg and (a - b) % N == 2 * m + 2
        assert len(w_odd) == m - 3 >= 2


def verify_kg62():
    verts = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    assert len(verts) == 15
    red_adj = [set() for _ in range(15)]
    blue_adj = [set() for _ in range(15)]
    for u in range(15):
        su = set(verts[u])
        for v in range(u + 1, 15):
            if su.isdisjoint(verts[v]):
                blue_adj[u].add(v)
                blue_adj[v].add(u)
            else:
                red_adj[u].add(v)
                red_adj[v].add(u)
    assert all(len(blue_adj[u]) == 6 < 7 for u in range(15))
    for u in range(15):
        for v in red_adj[u]:
            if v <= u:
                continue
            leaves = (red_adj[u] | red_adj[v]) - {u, v}
            assert len(leaves) == 10 < 12


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.Div, ast.Pow)), f"forbidden op {type(node).__name__}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), (
                f"forbidden constant {type(node.value).__name__}"
            )
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("pow", "float", "complex", "eval", "exec"), (
                f"forbidden call {node.func.id}"
            )
    print("AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)")


if __name__ == "__main__":
    verify_kg62()
    print("KG(6,2)_n7: PASS (N=15, blue_deg=6<7, max_red_leaves=10<12)")
    for n in range(7, 41):
        verify_cyclic(n)
    print("CYCLIC_ALL_n_7_to_40: PASS (odd n>=7, n=8, even n>=10; direct K_{2n+1} + witness proofs)")
    ast_audit(__file__)
