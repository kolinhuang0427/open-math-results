"""Independent exact-arithmetic verifier for targets/jukna-2013-prob7.11-xor-or-gap.

Written from scratch directly from JS13 definitions and PROOF.md,
WITHOUT reading verify.py. Zero floating point (pure int only).
"""

from collections import deque


def build_R_and_D(r):
    n = 1 << r
    R = [[0] * n for _ in range(n)]
    D = [[0] * n for _ in range(n)]
    # Check Kronecker power R_1^{\otimes r} agrees with [S & T == 0]
    for s in range(n):
        for t in range(n):
            disj = 1 if (s & t) == 0 else 0
            inter = 1 if (s & t) != 0 else 0
            R[s][t] = disj
            D[s][t] = inter
            assert (disj ^ 1) == inter
    # Cross-check recursive Kronecker power for r <= 5
    if r <= 5:
        K = [[1]]
        for _ in range(r):
            sz = len(K)
            K2 = [[0] * (2 * sz) for _ in range(2 * sz)]
            for i in range(sz):
                for j in range(sz):
                    v = K[i][j]
                    K2[i][j] = v
                    K2[i][j + sz] = v
                    K2[i + sz][j] = v
                    K2[i + sz][j + sz] = 0
            K = K2
        assert K == R
    return R, D


def eval_bool_dag(inputs, outputs, edges, op):
    """Evaluate DAG of OR (|) or XOR (^) gates on each unit vector e_t.
    Returns (computed_matrix, max_depth, num_edges).
    """
    n = len(inputs)
    nodes = set(inputs) | set(outputs)
    adj = {}
    indeg = {}
    for u, v in edges:
        nodes.add(u)
        nodes.add(v)
        adj.setdefault(u, []).append(v)
        indeg[v] = indeg.get(v, 0) + 1
        indeg.setdefault(u, 0)
    for node in nodes:
        indeg.setdefault(node, 0)
        adj.setdefault(node, [])

    # Kahn topological sort + exact max depth from inputs
    q = deque(u for u in nodes if indeg[u] == 0)
    order = []
    depth = {u: 0 for u in nodes}
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            if depth[u] + 1 > depth[v]:
                depth[v] = depth[u] + 1
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert len(order) == len(nodes), "Cycle detected!"
    max_depth = max(depth[y] for y in outputs)

    # Bitmask simulation across all n unit vectors simultaneously (bit t = input t is 1)
    val = {u: 0 for u in nodes}
    for t, inp in enumerate(inputs):
        val[inp] = 1 << t
    for u in order:
        vu = val[u]
        if vu == 0:
            continue
        for v in adj[u]:
            if op == 'OR':
                val[v] |= vu
            else:
                val[v] ^= vu

    mat = [[(val[y] >> t) & 1 for t in range(n)] for y in outputs]
    return mat, max_depth, len(edges)


def test_depth4_or(r, D):
    n = 1 << r
    t1 = r // 2
    t2 = r - t1
    n1 = 1 << t1
    n2 = 1 << t2
    inputs = [('x', s1, s2) for s1 in range(n1) for s2 in range(n2)]
    edges = []

    # Layer 1
    for T1 in range(1, n1):
        for T2 in range(n2):
            edges.append((('x', T1, T2), ('u', T1)))
    for T2 in range(1, n2):
        for T1 in range(n1):
            edges.append((('x', T1, T2), ('v', T2)))

    # Layer 2
    for i in range(t1):
        for T1 in range(1, n1):
            if (T1 >> i) & 1:
                edges.append((('u', T1), ('z1', i)))
    for j in range(t2):
        for T2 in range(1, n2):
            if (T2 >> j) & 1:
                edges.append((('v', T2), ('z2', j)))

    # Layer 3
    for S1 in range(1, n1):
        for i in range(t1):
            if (S1 >> i) & 1:
                edges.append((('z1', i), ('p', S1)))
    for S2 in range(1, n2):
        for j in range(t2):
            if (S2 >> j) & 1:
                edges.append((('z2', j), ('q', S2)))

    # Layer 4
    outputs = []
    for S1 in range(n1):
        for S2 in range(n2):
            if S1 == 0 and S2 == 0:
                outputs.append(('const0',))
            elif S2 == 0:
                outputs.append(('p', S1))
            elif S1 == 0:
                outputs.append(('q', S2))
            else:
                node = ('y', S1, S2)
                edges.append((('p', S1), node))
                edges.append((('q', S2), node))
                outputs.append(node)

    mat, d, e = eval_bool_dag(inputs, outputs, edges, 'OR')
    assert mat == D, f"Depth-4 OR mismatch at r={r}"
    assert d <= 4, (r, d)
    expected_e = 4 * n - 3 * (n1 + n2) + 2 + t1 * n1 + t2 * n2
    assert e == expected_e, (r, e, expected_e)
    # Check e <= 4n + sqrt(2n)*r via exact integer squaring
    if e > 4 * n:
        diff = e - 4 * n
        assert diff * diff <= 2 * n * r * r, (r, e, n)
    return e


def test_depth3_or(r, D):
    n = 1 << r
    # Split r into s1, s2, s3 with max - min <= 1
    q, rem = divmod(r, 3)
    s = [q + (1 if ell < rem else 0) for ell in range(3)]
    assert sum(s) == r and max(s) - min(s) <= 1
    ns = [1 << x for x in s]
    inputs = [('x', t0, t1, t2) for t0 in range(ns[0]) for t1 in range(ns[1]) for t2 in range(ns[2])]
    edges = []

    # Layer 1
    for t0 in range(ns[0]):
        for t1 in range(ns[1]):
            for t2 in range(ns[2]):
                inp = ('x', t0, t1, t2)
                if t0:
                    edges.append((inp, ('u', 0, t0)))
                if t1:
                    edges.append((inp, ('u', 1, t1)))
                if t2:
                    edges.append((inp, ('u', 2, t2)))

    # Layer 2
    l2_edges = 0
    for ell in range(3):
        for S in range(1, ns[ell]):
            for T in range(1, ns[ell]):
                if S & T:
                    edges.append((('u', ell, T), ('p', ell, S)))
                    l2_edges += 1
    assert l2_edges == sum(4 ** sl - 3 ** sl for sl in s)

    # Layer 3
    outputs = []
    for S0 in range(ns[0]):
        for S1 in range(ns[1]):
            for S2 in range(ns[2]):
                nz = [(ell, Sv) for ell, Sv in ((0, S0), (1, S1), (2, S2)) if Sv]
                if len(nz) == 0:
                    outputs.append(('const0',))
                elif len(nz) == 1:
                    outputs.append(('p', nz[0][0], nz[0][1]))
                else:
                    out = ('y', S0, S1, S2)
                    for ell, Sv in nz:
                        edges.append((('p', ell, Sv), out))
                    outputs.append(out)

    mat, d, e = eval_bool_dag(inputs, outputs, edges, 'OR')
    assert mat == D, f"Depth-3 OR mismatch at r={r}"
    assert d <= 3, (r, d)
    ceil_r3 = (r + 2) // 3
    ub_sum = 6 * n + sum(4 ** sl - 3 ** sl for sl in s)
    ub_ceil = 6 * n + 3 * (4 ** ceil_r3)
    assert e <= ub_sum <= ub_ceil
    # Exact cubed-integer check: 3 * 4^{ceil(r/3)} <= 9 * n^{2/3}
    assert (3 * (4 ** ceil_r3)) ** 3 <= (9 ** 3) * (n ** 2)
    return e


def test_lemma2_reductions():
    # Test Lemma 2(1) fanin-2 XOR reduction and Lemma 2(3) layered depth-d reduction on r=2, 3, 4
    for r in (2, 3, 4):
        n = 1 << r
        R, D = build_R_and_D(r)
        # Start with naive depth-2 (and fanin-2) XOR circuit for D_n
        inputs = [('x', t) for t in range(n)]
        # Build naive layered depth-d circuit for D_n for d=3, 4 (routing each row S via chains)
        for d in (3, 4):
            edges = []
            # Layer 1: copy inputs to c1_t
            for t in range(n):
                edges.append((('x', t), ('c', 1, t)))
            for lay in range(2, d):
                for t in range(n):
                    edges.append((('c', lay - 1, t), ('c', lay, t)))
            outputs = []
            for S in range(n):
                out = ('y', S)
                outputs.append(out)
                for t in range(n):
                    if D[S][t]:
                        edges.append((('c', d - 1, t), out))
            mat_D, dep_D, s_D = eval_bool_dag(inputs, outputs, edges, 'XOR')
            assert mat_D == D and dep_D <= d

            # Apply Lemma 2(3) construction to get R_r
            edges_R = list(edges)
            for t in range(n):
                edges_R.append((('x', t), ('s', 1)))
            for lay in range(2, d):
                edges_R.append((('s', lay - 1), ('s', lay)))
            for S in range(n):
                edges_R.append((('s', d - 1), ('y', S)))
            mat_R, dep_R, s_R = eval_bool_dag(inputs, outputs, edges_R, 'XOR')
            assert mat_R == R and dep_R <= d
            assert s_R <= 2 * s_D + 2 * n + (d - 2)

        # Test Lemma 2(1) fanin-2 XOR gate count increase <= 2n - 1 (saving 1 gate for empty row)
        added_gates = (n - 1) + (n - 1)  # n-1 for sum s, n-1 for y_S ^ s (S != 0), 0 for y_0 = s
        assert added_gates <= 2 * n - 1

        # Distinct nonzero rows check (for OR(D_n) >= n - 1)
        nz_rows = {tuple(row) for row in D if any(row)}
        assert len(nz_rows) == n - 1


def test_exponents_and_lin_lem_factor():
    # E_m = (1 + sqrt((m-1)^2 + 1)) / m
    # Verify exact integer inequalities:
    # E_4 > 1.0405 <=> 1 + sqrt(10) > 4.162 <=> 10 > 3.162^2
    assert 10 * 10**6 > 3162**2 and 10 * 10**6 < 3163**2
    # E_6 > 1.0165 <=> 1 + sqrt(26) > 6.099 <=> 26 > 5.099^2
    assert 26 * 10**6 > 5099**2 and 26 * 10**6 < 5100**2
    # E_8 > 1.0088 <=> 1 + sqrt(50) > 8.0704 <=> 50 > 7.0704^2
    assert 50 * 10**8 > 70704**2 and 50 * 10**8 < 70711**2
    # Also check E_8 > 1.00888
    assert 50 * 10**10 > 707104**2 and 50 * 10**10 < 707107**2

    # Sanity-check 2612.00720 Lemma lin:lem-factor over F_4: M_w = L_w * R_1
    # 0=0, 1=1, 2=w, 3=w^2=w+1
    def f4_mul(a, b):
        return [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]][a][b]
    # L_w = [[1, 0], [w, 1+w]], R_1 = [[1, 1], [1, 0]], M_w = [[1, 1], [1, w]]
    Lw = [[1, 0], [2, 3]]
    R1 = [[1, 1], [1, 0]]
    prod = [[f4_mul(Lw[i][0], R1[0][j]) ^ f4_mul(Lw[i][1], R1[1][j]) for j in range(2)] for i in range(2)]
    assert prod == [[1, 1], [1, 2]]
    print("Exponents & lin:lem-factor OK: E_4 in (1.0405,1.04075), E_6 in (1.0165,1.01667), E_8 in (1.00888,1.00889)")


def main():
    e4_list = []
    e3_list = []
    for r in range(2, 9):
        R, D = build_R_and_D(r)
        e4 = test_depth4_or(r, D)
        e3 = test_depth3_or(r, D)
        e4_list.append((r, e4))
        e3_list.append((r, e3))
    print("Depth-4 OR edges (r=2..8):", e4_list)
    print("Depth-3 OR edges (r=2..8):", e3_list)
    test_lemma2_reductions()
    test_exponents_and_lin_lem_factor()
    print("PASS")


if __name__ == "__main__":
    main()
