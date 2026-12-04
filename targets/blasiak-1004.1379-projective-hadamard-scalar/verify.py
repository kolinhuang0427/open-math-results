"""Exact AST-pure verifier for Blasiak-Kleinberg-Lubetzky (arXiv:1004.1379v2) Open Problem 4.

Verifies all structural lemmas, exact finite-field projective-Hadamard graph counts,
spectral matrix identity A^2 = qI + J, confusion-graph induced-complement isomorphism,
integer Hoffman clique bounds, F_q-Gram scalar decoding, and finite-field minrank bounds
using strictly integer and finite-field arithmetic.
"""

import ast
from pathlib import Path
from pysat.solvers import Solver


def check_ast_purity():
    """Verify zero float literals, divisions, float calls, or randomness in this script."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float_const", getattr(node, "lineno", 0)))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("div_op", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                bad.append(("float_call", getattr(node, "lineno", 0)))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif node.module:
                names = [node.module]
            for nm in names:
                if "random" in nm:
                    bad.append(("random_import", getattr(node, "lineno", 0)))
    assert not bad, f"AST purity violation: {bad}"
    print("AST_CLEAN")


def gf_tables(q):
    """Return (add, mul, inv) multiplication tables on {0..q-1} for prime powers q<=11."""
    if q in (2, 3, 5, 7, 11):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        inv = [0] + [pow(a, q - 2, q) for a in range(1, q)]
        return add, mul, inv
    if q == 4:
        # F_4 = F_2[t] with t^2 + t + 1 = 0
        add = [[a ^ b for b in range(4)] for a in range(4)]
        mul = [[0] * 4 for _ in range(4)]
        for a in range(4):
            for b in range(4):
                a0, a1 = a & 1, (a >> 1) & 1
                b0, b1 = b & 1, (b >> 1) & 1
                c0 = (a0 * b0 + a1 * b1) & 1
                c1 = (a0 * b1 + a1 * b0 + a1 * b1) & 1
                mul[a][b] = c0 | (c1 << 1)
    elif q == 8:
        # F_8 = F_2[t] with t^3 + t + 1 = 0
        add = [[a ^ b for b in range(8)] for a in range(8)]
        mul = [[0] * 8 for _ in range(8)]
        for a in range(8):
            for b in range(8):
                prod = 0
                for i in range(3):
                    if (a >> i) & 1:
                        prod ^= (b << i)
                for bit in (4, 3):
                    if (prod >> bit) & 1:
                        prod ^= (0b1011 << (bit - 3))
                mul[a][b] = prod & 7
    elif q == 9:
        # F_9 = F_3[t] with t^2 + 1 = 0, encoding a = a0 + 3*a1
        def enc(x0, x1):
            return (x0 % 3) + 3 * (x1 % 3)

        def dec(x):
            return (x % 3, 0 if x < 3 else (1 if x < 6 else 2))

        add = [[0] * 9 for _ in range(9)]
        mul = [[0] * 9 for _ in range(9)]
        for a in range(9):
            a0, a1 = dec(a)
            for b in range(9):
                b0, b1 = dec(b)
                add[a][b] = enc(a0 + b0, a1 + b1)
                mul[a][b] = enc(a0 * b0 - a1 * b1, a0 * b1 + a1 * b0)
    else:
        raise ValueError(f"Unsupported q={q}")

    inv = [0] * q
    for a in range(1, q):
        for b in range(1, q):
            if mul[a][b] == 1:
                inv[a] = b
                break
        assert inv[a] != 0
    return add, mul, inv


def dot_fq(u, v, add, mul):
    """Compute u . v in F_q."""
    p0 = mul[u[0]][v[0]]
    p1 = mul[u[1]][v[1]]
    p2 = mul[u[2]][v[2]]
    return add[add[p0][p1]][p2]


def build_projective_hadamard(q):
    """Build P^2(F_q) polarity matrix A and projective-Hadamard graph H(F_q)."""
    add, mul, inv = gf_tables(q)
    pts = []
    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if (a, b, c) == (0, 0, 0):
                    continue
                for x in (a, b, c):
                    if x != 0:
                        iv = inv[x]
                        nv = (mul[a][iv], mul[b][iv], mul[c][iv])
                        break
                if nv not in seen:
                    seen.add(nv)
                    pts.append(nv)
    n_proj = len(pts)
    assert n_proj == q * q + q + 1

    # Full polarity adjacency matrix A on P^2(F_q): A[i][j] = 1 iff pts[i].pts[j] == 0
    A = [[1 if dot_fq(pts[i], pts[j], add, mul) == 0 else 0 for j in range(n_proj)] for i in range(n_proj)]
    for i in range(n_proj):
        for j in range(n_proj):
            s = sum(A[i][k] * A[k][j] for k in range(n_proj))
            assert s == (q + 1 if i == j else 1), (q, i, j, s)

    verts = [v for v in pts if dot_fq(v, v, add, mul) != 0]
    n = len(verts)
    assert n == q * q, (q, n)
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and dot_fq(verts[i], verts[j], add, mul) != 0:
                adj[i] |= (1 << j)
    return verts, adj, add, mul, inv


def is_confusable(x, y, n, adj):
    """Return True iff bitstrings x != y are adjacent in confusion graph Gamma_1(G)."""
    d = x ^ y
    if d == 0:
        return False
    tmp = d
    while tmp:
        lsb = tmp & -tmp
        u = lsb.bit_length() - 1
        if (d & adj[u]) == 0:
            return True
        tmp ^= lsb
    return False


def sat_chromatic_number(n_verts, edges, k):
    """Exact SAT test for k-colorability of an undirected graph."""
    s = Solver(name="g4")

    def xvar(v, c):
        return 1 + v * k + c

    for v in range(n_verts):
        s.add_clause([xvar(v, c) for c in range(k)])
    for u, v in edges:
        for c in range(k):
            s.add_clause([-xvar(u, c), -xvar(v, c)])
    ok = s.solve()
    s.delete()
    return ok


def suite1_induced_complement_and_small_graphs():
    """Verify A^2 = qI + J, |V| = q^2, Lemma 1, exact chi(Gamma_1), and exact chibar."""
    for q in (2, 3, 4, 5, 7, 8, 9):
        verts, adj, _, _, _ = build_projective_hadamard(q)
        n = len(verts)
        # Verify Lemma 1 on standard basis {e_0..e_{n-1}}: confusable iff non-adjacent in H(F_q)
        basis = [1 << i for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                conf = is_confusable(basis[i], basis[j], n, adj)
                non_edge = ((adj[i] >> j) & 1) == 0
                assert conf == non_edge, (q, i, j, conf, non_edge)

        # Compute exact chibar(H(F_q)) for q <= 7 via complement edges
        if q <= 7:
            comp_edges = [
                (i, j)
                for i in range(n)
                for j in range(i + 1, n)
                if ((adj[i] >> j) & 1) == 0
            ]
            chibar = None
            for k in range(3, 9):
                if sat_chromatic_number(n, comp_edges, k):
                    chibar = k
                    break
            expected = {2: 3, 3: 3, 4: 4, 5: 4, 7: 4}[q]
            assert chibar == expected, (q, chibar, expected)

        # Compute exact chi(Gamma_1(H(F_q))) for q = 2, 3
        if q in (2, 3):
            total = 1 << n
            g_edges = [
                (x, y)
                for x in range(total)
                for y in range(x + 1, total)
                if is_confusable(x, y, n, adj)
            ]
            assert not sat_chromatic_number(total, g_edges, 7)
            assert sat_chromatic_number(total, g_edges, 8)
    print("SUITE1_INDUCED_COMPLEMENT_AND_EXACT_CHIBAR_PASS")


def suite2_spectral_hoffman_and_threshold():
    """Verify exact polynomial identity and integer Hoffman bound across 2 <= q <= 200."""
    # Exact polynomial identity: (x^2 + x + 1)*(x^3 - x^2 + x) == x^5 + x^3 + x
    for x in range(0, 50):
        lhs = (x * x + x + 1) * (x * x * x - x * x + x)
        rhs = x ** 5 + x ** 3 + x
        assert lhs == rhs

    # Integer squared Hoffman bound: for any clique S of H(F_q), (q+1)^2 * S^2 <= q * (N - S)^2
    # Check that max integer S satisfying this implies chibar_f >= q^2 / S > sqrt(q),
    # i.e. q^4 > q * S^2, i.e. q^3 > S^2 for all q in 2..200.
    for q in range(2, 201):
        N = q * q + q + 1
        # Binary search largest integer S <= N with (q+1)^2 * S^2 <= q * (N - S)^2
        lo, hi = 0, N
        while lo < hi:
            mid = (lo + hi + 1) >> 1
            if (q + 1) * (q + 1) * mid * mid <= q * (N - mid) * (N - mid):
                lo = mid
            else:
                hi = mid - 1
        s_max = lo
        assert s_max >= 1
        # Strict bound: q^2 / s_max > sqrt(q)  <==>  q^3 > s_max^2
        assert q * q * q > s_max * s_max, (q, s_max)
        if q == 64:
            # At q = 64, N = 4161, s_max = 456, 64^2 = 4096 > 8 * 456 = 3648
            assert s_max == 456
            assert q * q > 8 * s_max
    print("SUITE2_SPECTRAL_HOFFMAN_AND_Q64_THRESHOLD_PASS")


def suite3_fq_gram_scalar_coding():
    """Verify F_q-Gram scalar encoding/decoding achieves <= ceil(3 log2 q) bits."""
    for q in (2, 3, 4, 5, 7, 8, 9, 11):
        verts, adj, add, mul, inv = build_projective_hadamard(q)
        n = len(verts)
        # Upper bit bound: q^3 messages fit in ceil(log2(q^3)) bits
        # Verify q^3 <= 2^B with B = (q^3 - 1).bit_length() <= 3 * (q - 1).bit_length()
        b_upper = (q * q * q - 1).bit_length()
        assert (1 << b_upper) >= q * q * q
        assert b_upper <= 3 * ((q - 1).bit_length())

        # Precompute non-neighbors? No, decoder uses neighbors N_H(u) directly!
        nbrs = [[w for w in range(n) if (adj[u] >> w) & 1] for u in range(n)]

        # Test all 2^n inputs for q=2,3 and deterministic structured patterns for q=4..11
        if q in (2, 3):
            inputs = range(1 << n)
        else:
            inputs = [0, (1 << n) - 1]
            for i in range(n):
                inputs.append(1 << i)
            for step in range(1, min(n, 200)):
                val = 0
                for j in range(0, n, step):
                    val |= (1 << j)
                inputs.append(val)
                inputs.append(((1 << n) - 1) ^ val)

        for x_mask in inputs:
            # Encoder computes y = sum_{w} x_w * v_w in F_q^3
            y = [0, 0, 0]
            for w in range(n):
                if (x_mask >> w) & 1:
                    vw = verts[w]
                    y[0] = add[y[0]][vw[0]]
                    y[1] = add[y[1]][vw[1]]
                    y[2] = add[y[2]][vw[2]]
            # Every receiver u recovers x_u from y and {x_w : w in N_H(u)}
            for u in range(n):
                vu = verts[u]
                lhs = dot_fq(vu, y, add, mul)
                known = 0
                for w in nbrs[u]:
                    if (x_mask >> w) & 1:
                        known = add[known][dot_fq(vu, verts[w], add, mul)]
                neg_known = 0
                for z in range(q):
                    if add[known][z] == 0:
                        neg_known = z
                        break
                diff = add[lhs][neg_known]
                diag = dot_fq(vu, vu, add, mul)
                assert diag != 0
                rec = mul[diff][inv[diag]]
                assert rec in (0, 1)
                assert rec == ((x_mask >> u) & 1)
    print("SUITE3_FQ_GRAM_SCALAR_CODING_PASS")


def minrk2_witness(n, adj, r):
    """Find an exact F_2 rank-r representation M = U V^T via SAT if one exists."""
    s = Solver(name="g4")

    def uvar(i, k):
        return 1 + i * r + k

    def vvar(j, k):
        return 1 + n * r + j * r + k

    nxt = 1 + 2 * n * r
    for i in range(n):
        for j in range(n):
            if i == j or ((adj[i] >> j) & 1) == 0:
                target = 1 if i == j else 0
                ps = []
                for k in range(r):
                    p = nxt
                    nxt += 1
                    u, v = uvar(i, k), vvar(j, k)
                    s.add_clause([-p, u])
                    s.add_clause([-p, v])
                    s.add_clause([p, -u, -v])
                    ps.append(p)
                for mask in range(1 << r):
                    if (mask.bit_count() & 1) != target:
                        s.add_clause([(-ps[t] if ((mask >> t) & 1) else ps[t]) for t in range(r)])
    if not s.solve():
        s.delete()
        return None
    pos = {lit for lit in s.get_model() if lit > 0}
    s.delete()
    us = [tuple(1 if uvar(i, k) in pos else 0 for k in range(r)) for i in range(n)]
    vs = [tuple(1 if vvar(j, k) in pos else 0 for k in range(r)) for j in range(n)]
    return us, vs


def suite4_finite_field_minrk_bounds():
    """Verify exact minrk_2 values and clique-partition property of (U_u, V_u) pairs."""
    expected = {2: 3, 3: 3, 4: 4, 5: 4}
    for q, exp_r in expected.items():
        verts, adj, _, _, _ = build_projective_hadamard(q)
        n = len(verts)
        assert minrk2_witness(n, adj, exp_r - 1) is None
        wit = minrk2_witness(n, adj, exp_r)
        assert wit is not None
        us, vs = wit
        # Verify matrix constraints and clique partition by (U_u, V_u) pairs
        for i in range(n):
            for j in range(n):
                val = sum(us[i][k] * vs[j][k] for k in range(exp_r)) & 1
                if i == j:
                    assert val == 1
                elif ((adj[i] >> j) & 1) == 0:
                    assert val == 0
        groups = {}
        for i in range(n):
            groups.setdefault((us[i], vs[i]), []).append(i)
        assert len(groups) <= (1 << (2 * exp_r))
        for members in groups.values():
            for a_idx in range(len(members)):
                for b_idx in range(a_idx + 1, len(members)):
                    u, v = members[a_idx], members[b_idx]
                    assert ((adj[u] >> v) & 1) == 1
    print("SUITE4_FINITE_FIELD_MINRK_PASS")


if __name__ == "__main__":
    check_ast_purity()
    suite1_induced_complement_and_small_graphs()
    suite2_spectral_hoffman_and_threshold()
    suite3_fq_gram_scalar_coding()
    suite4_finite_field_minrk_bounds()
    print("PASS")
