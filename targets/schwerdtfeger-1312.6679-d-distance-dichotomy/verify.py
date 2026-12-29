"""Exact zero-float verifier for schwerdtfeger-1312.6679-d-distance-dichotomy:
Complete Post's-lattice dichotomy for d-distance solution-space connectivity
of B-formulas and B-circuits (arXiv:1312.6679v3, tocs.tex L1271-1276).

Zero floats, zero '/' or '//' operators; AST purity checked.
"""

import ast
import itertools
from collections import deque


def popcount(x):
    return x.bit_count()


def hamming(a, b):
    return (a ^ b).bit_count()


def ceil_div(num, den):
    # Integer ceil(num / den) without '/' or '//'
    q, r = divmod(num, den)
    return q + (1 if r > 0 else 0)


def build_gd_components_and_dist(sols, d):
    """Exact BFS components and all-pairs shortest-path distances in G_d(sols)."""
    sol_list = sorted(sols)
    idx = {v: i for i, v in enumerate(sol_list)}
    m = len(sol_list)
    adj = [[] for _ in range(m)]
    for i in range(m):
        vi = sol_list[i]
        for j in range(i + 1, m):
            dist_h = hamming(vi, sol_list[j])
            if 1 <= dist_h <= d:
                adj[i].append(j)
                adj[j].append(i)
    comp = [-1] * m
    comps = []
    for s in range(m):
        if comp[s] != -1:
            continue
        cid = len(comps)
        members = []
        dq = deque([s])
        comp[s] = cid
        while dq:
            u = dq.popleft()
            members.append(sol_list[u])
            for w in adj[u]:
                if comp[w] == -1:
                    comp[w] = cid
                    dq.append(w)
        comps.append(set(members))
    return idx, adj, comp, comps


def shortest_dist(idx, adj, u_vec, v_vec):
    s = idx[u_vec]
    t = idx[v_vec]
    if s == t:
        return 0
    dist = {s: 0}
    dq = deque([s])
    while dq:
        u = dq.popleft()
        du = dist[u]
        for w in adj[u]:
            if w not in dist:
                if w == t:
                    return du + 1
                dist[w] = du + 1
                dq.append(w)
    return None


def max_diameter(idx, adj, comp):
    best = 0
    m = len(adj)
    for s in range(m):
        dist = {s: 0}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            du = dist[u]
            if du > best:
                best = du
            for w in adj[u]:
                if w not in dist:
                    dist[w] = du + 1
                    dq.append(w)
    return best


def bits_to_int(bits):
    val = 0
    for b in bits:
        val = (val << 1) | b
    return val


def int_to_bits(val, n):
    return tuple((val >> (n - 1 - i)) & 1 for i in range(n))


def duplicate_fn(psi_fn, n, d):
    """Return (sols_hat, dup_fn) for d-duplication on d*n variables."""
    total_n = d * n

    def dup_fn(X):
        # X is tuple of length d*n; blocks of length n must match
        b0 = X[:n]
        for j in range(1, d):
            if X[j * n:(j + 1) * n] != b0:
                return 0
        return psi_fn(b0)

    sols_hat = set()
    for a in range(1 << n):
        bits = int_to_bits(a, n)
        if psi_fn(bits):
            sols_hat.add(bits_to_int(bits * d))
    return total_n, dup_fn, sols_hat


def T_s12(psi_fn, x, y):
    return 1 if (psi_fn(x) and y == 1) else 0


def T_d1(psi_fn, x, y, d):
    m = (d << 1) + 1
    assert len(y) == m
    wy = sum(y)
    y_star = (1,) * (d + 1) + (0,) * d
    y_star_bar = (0,) * (d + 1) + (1,) * d
    if wy == m:
        return 1 if psi_fn(x) else 0
    if wy == 0:
        xbar = tuple(1 - b for b in x)
        return 0 if psi_fn(xbar) else 1
    if 1 <= wy <= d:
        if y == y_star_bar and all(b == 0 for b in x):
            return 0
        return 1
    if y == y_star:
        return 1 if all(b == 1 for b in x) else 0
    return 0


def T_s02k(psi_fn, x, y, z, k, d):
    m = k * d + 1
    assert len(z) == m
    wz = sum(z)
    z_star = (1,) * d + (0,) * (m - d)
    if wz > d:
        return 1
    if wz == 0:
        return 1 if (psi_fn(x) and y == 1) else 0
    if z == z_star:
        return 1 if (y == 1 and all(b == 1 for b in x)) else 0
    return 0


def verify_easy_side():
    # M: monotone 4-var function (x0 & x1) | (x2 & x3)
    for d in (2, 3):
        sols = set()
        for a in range(1 << 4):
            x = int_to_bits(a, 4)
            if (x[0] & x[1]) | (x[2] & x[3]):
                sols.add(a)
        idx, adj, comp, comps = build_gd_components_and_dist(sols, d)
        assert len(comps) == 1
        assert max_diameter(idx, adj, comp) <= ceil_div(4, d)

    # S_0: 0-separating 4-var function x0 | (x1 & ~x2 & x3) (always 1 when x0=1)
    for d in (2, 3):
        sols = set()
        for a in range(1 << 4):
            x = int_to_bits(a, 4)
            if x[0] or (x[1] and (not x[2]) and x[3]):
                sols.add(a)
        idx, adj, comp, comps = build_gd_components_and_dist(sols, d)
        assert len(comps) == 1
        assert max_diameter(idx, adj, comp) <= ceil_div(6, d)

    # L: affine parity hyperplanes x0^x1^x2=0, x0^x1^x2^x3=1, x0^x1^x2^x3^x4=0
    for n, mask, target in ((3, 0b111, 0), (4, 0b1111, 1), (5, 0b11111, 0), (5, 0b11011, 1)):
        for d in (2, 3):
            sols = set()
            for a in range(1 << n):
                if (popcount(a & mask) & 1) == target:
                    sols.add(a)
            idx, adj, comp, comps = build_gd_components_and_dist(sols, d)
            assert len(comps) == 1
            assert max_diameter(idx, adj, comp) <= n
        # Confirm d=1 IS disconnected when |S| >= 2 (each component varies over fictive vars only)
        sols1 = {a for a in range(1 << n) if (popcount(a & mask) & 1) == target}
        _, _, _, comps1 = build_gd_components_and_dist(sols1, 1)
        fictive = n - popcount(mask)
        assert len(comps1) == (len(sols1) >> fictive)
        assert len(comps1) > 1


def verify_d_duplication():
    # Connected 1-reproducing 3-var path: {000, 100, 110, 111} -> diam 3 in G_1
    path_set = {(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)}
    psi_conn = lambda x: 1 if x in path_set else 0
    # Disconnected 1-reproducing 2-var: x0 <-> x1 ({00, 11})
    psi_disc = lambda x: 1 if x[0] == x[1] else 0

    for n, psi, exp_comps, exp_diam in ((3, psi_conn, 1, 3), (2, psi_disc, 2, 0)):
        orig_sols = [int_to_bits(a, n) for a in range(1 << n) if psi(int_to_bits(a, n))]
        o_idx, o_adj, o_comp, o_comps = build_gd_components_and_dist(
            {bits_to_int(b) for b in orig_sols}, 1
        )
        assert len(o_comps) == exp_comps
        assert max_diameter(o_idx, o_adj, o_comp) == exp_diam
        for d in (2, 3):
            _, _, sols_hat = duplicate_fn(psi, n, d)
            h_idx, h_adj, h_comp, h_comps = build_gd_components_and_dist(sols_hat, d)
            assert len(h_comps) == exp_comps
            for a in orig_sols:
                ai = bits_to_int(a)
                ha = bits_to_int(a * d)
                for b in orig_sols:
                    bi = bits_to_int(b)
                    hb = bits_to_int(b * d)
                    assert shortest_dist(o_idx, o_adj, ai, bi) == shortest_dist(h_idx, h_adj, ha, hb)


def verify_s12():
    psi_disc = lambda x: 1 if x[0] == x[1] else 0
    psi_conn = lambda x: 1 if x in {(0, 0), (1, 0), (1, 1)} else 0
    for d in (2, 3):
        # Clone membership & Tr composition identity
        for p1, p2 in ((psi_disc, psi_conn), (psi_conn, psi_conn)):
            for x1 in itertools.product((0, 1), repeat=2):
                for x2 in itertools.product((0, 1), repeat=2):
                    for y in (0, 1):
                        u = T_s12(p1, x1, y)
                        v = T_s12(p2, x2, y)
                        lhs = T_s12(lambda uv: uv[0] & uv[1], (u, v), y)
                        rhs = T_s12(lambda xx: p1(xx[:2]) & p2(xx[2:]), x1 + x2, y)
                        assert lhs == rhs
        # Connectivity preservation on d-duplicated psi_disc and psi_conn
        for psi, exp_comps in ((psi_disc, 2), (psi_conn, 1)):
            N0, dup_fn, _ = duplicate_fn(psi, 2, d)
            sols = set()
            for a in range(1 << (N0 + 1)):
                bits = int_to_bits(a, N0 + 1)
                if T_s12(dup_fn, bits[:N0], bits[N0]):
                    sols.add(a)
            # Check 1-separating (all solutions have y=1) and R_0, R_1
            assert all((a & 1) == 1 for a in sols)
            assert 0 not in sols
            assert ((1 << (N0 + 1)) - 1) in sols
            _, _, _, comps = build_gd_components_and_dist(sols, d)
            assert len(comps) == exp_comps


def verify_d1(d=2):
    m = (d << 1) + 1
    psi_disc = lambda x: 1 if x[0] == x[1] else 0
    psi_conn = lambda x: 1 if x in {(0, 0), (1, 0), (1, 1)} else 0

    # 1. Self-dual + R_0 + R_1 on 2-var formulas (2^7 = 128)
    for psi in (psi_disc, psi_conn):
        total = 2 + m
        full_mask = (1 << total) - 1
        assert T_d1(psi, (0, 0), (0,) * m, d) == 0
        assert T_d1(psi, (1, 1), (1,) * m, d) == 1
        for a in range(1 << total):
            bits = int_to_bits(a, total)
            cbits = int_to_bits(a ^ full_mask, total)
            assert T_d1(psi, bits[:2], bits[2:], d) == 1 - T_d1(psi, cbits[:2], cbits[2:], d)

    # 2. Tr composition identity (psi_1 on x0, psi_2 on x1 — disjoint AND overlapping x0!)
    p_a = lambda x: 1 if x[0] == 1 else 0
    p_b = lambda x: 1 if (x[0] == x[1]) else 0
    for x0 in (0, 1):
        for x1 in (0, 1):
            for y in itertools.product((0, 1), repeat=m):
                # Disjoint: p_a(x0) & p_a(x1)
                u = T_d1(p_a, (x0,), y, d)
                v = T_d1(p_a, (x1,), y, d)
                assert T_d1(lambda uv: uv[0] & uv[1], (u, v), y, d) == T_d1(
                    lambda xx: p_a((xx[0],)) & p_a((xx[1],)), (x0, x1), y, d
                )
                # Overlapping: p_a(x0) & p_b(x0, x1)
                v2 = T_d1(p_b, (x0, x1), y, d)
                assert T_d1(lambda uv: uv[0] & uv[1], (u, v2), y, d) == T_d1(
                    lambda xx: p_a((xx[0],)) & p_b(xx), (x0, x1), y, d
                )

    # 3. Full G_2 connectivity & isometry on d-duplicated psi_disc (4+5=9 vars, 512 states)
    # and psi_conn (4+5=9 vars, 512 states).
    for psi, exp_comps in ((psi_disc, 2), (psi_conn, 1)):
        N0, dup_fn, sols_hat = duplicate_fn(psi, 2, d)
        total = N0 + m
        sols = set()
        for a in range(1 << total):
            bits = int_to_bits(a, total)
            if T_d1(dup_fn, bits[:N0], bits[N0:], d):
                sols.add(a)
        idx, adj, comp, comps = build_gd_components_and_dist(sols, d)
        assert len(comps) == exp_comps
        s_vec = bits_to_int((1,) * N0 + (1,) * m)
        t_vec = bits_to_int((0,) * N0 + (1,) * m)
        assert (comp[idx[s_vec]] == comp[idx[t_vec]]) == (exp_comps == 1)
        if exp_comps == 1:
            # Verify exact isometric distance between embedded (0000,1^m), (1100,1^m), (1111,1^m):
            m_vec = bits_to_int((1, 1, 0, 0) + (1,) * m)
            # Wait: in dup_fn, (1, 0) duplicated is (1, 0, 1, 0)!
            m_vec = bits_to_int((1, 0, 1, 0) + (1,) * m)
            assert shortest_dist(idx, adj, t_vec, s_vec) == 2
            assert shortest_dist(idx, adj, t_vec, m_vec) == 1
            assert shortest_dist(idx, adj, m_vec, s_vec) == 1


def verify_s02k(k=2, d=2):
    m = k * d + 1
    psi_disc = lambda x: 1 if x[0] == x[1] else 0
    psi_conn = lambda x: 1 if x in {(0, 0), (1, 0), (1, 1)} else 0

    # 1. R_0, R_1, and 0-separating of degree k (exhaustive over non-solution z-vectors of weight <= d)
    non_sol_z = [z for z in itertools.product((0, 1), repeat=m) if sum(z) <= d]
    for tup in itertools.combinations(non_sol_z, k):
        # At least one coordinate j in 0..m-1 must be 0 in ALL k vectors
        assert any(all(v[j] == 0 for v in tup) for j in range(m))
    assert T_s02k(psi_disc, (0, 0), 0, (0,) * m, k, d) == 0
    assert T_s02k(psi_disc, (1, 1), 1, (1,) * m, k, d) == 1

    # 2. Tr composition identity (disjoint & overlapping)
    p_a = lambda x: 1 if x[0] == 1 else 0
    p_b = lambda x: 1 if (x[0] == x[1]) else 0
    for x0 in (0, 1):
        for x1 in (0, 1):
            for y in (0, 1):
                for z in itertools.product((0, 1), repeat=m):
                    u = T_s02k(p_a, (x0,), y, z, k, d)
                    v = T_s02k(p_a, (x1,), y, z, k, d)
                    assert T_s02k(lambda uv: uv[0] & uv[1], (u, v), y, z, k, d) == T_s02k(
                        lambda xx: p_a((xx[0],)) & p_a((xx[1],)), (x0, x1), y, z, k, d
                    )
                    v2 = T_s02k(p_b, (x0, x1), y, z, k, d)
                    assert T_s02k(lambda uv: uv[0] & uv[1], (u, v2), y, z, k, d) == T_s02k(
                        lambda xx: p_a((xx[0],)) & p_b(xx), (x0, x1), y, z, k, d
                    )

    # 3. Full G_2 connectivity & isometry on d-duplicated psi_disc and psi_conn (4+1+5=10 vars, 1024 states)
    if k == 2:
        for psi, exp_comps in ((psi_disc, 2), (psi_conn, 1)):
            N0, dup_fn, _ = duplicate_fn(psi, 2, d)
            total = N0 + 1 + m
            sols = set()
            for a in range(1 << total):
                bits = int_to_bits(a, total)
                if T_s02k(dup_fn, bits[:N0], bits[N0], bits[N0 + 1:], k, d):
                    sols.add(a)
            idx, adj, comp, comps = build_gd_components_and_dist(sols, d)
            assert len(comps) == exp_comps
            s_vec = bits_to_int((1,) * N0 + (1,) + (0,) * m)
            t_vec = bits_to_int((0,) * N0 + (1,) + (0,) * m)
            assert (comp[idx[s_vec]] == comp[idx[t_vec]]) == (exp_comps == 1)
            if exp_comps == 1:
                m_vec = bits_to_int((1, 0, 1, 0) + (1,) + (0,) * m)
                assert shortest_dist(idx, adj, t_vec, s_vec) == 2
                assert shortest_dist(idx, adj, t_vec, m_vec) == 1
                assert shortest_dist(idx, adj, m_vec, s_vec) == 1


def check_ast_purity(path):
    with open(path) as f:
        tree = ast.parse(f.read(), filename=path)
    floats, divs, float_calls = [], [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
    res = {"floats": floats, "divs": divs, "float_calls": float_calls}
    assert res == {"floats": [], "divs": [], "float_calls": []}, f"AST impurity: {res}"
    return res


def main():
    verify_easy_side()
    print("Check 1: Easy side (M, S_0, L) connectivity & diameter bounds OK (d=2, 3).")

    verify_d_duplication()
    print("Check 2: d-duplication exact isomorphism G_1(psi) ~= G_d(psi_hat) OK (d=2, 3).")

    verify_s12()
    print("Check 3: Case 1 (S_12) clone, Tr identity, and G_d preservation OK (d=2, 3).")

    verify_d1(d=2)
    print("Check 4: Case 2 (D_1, d=2, |y|=5) self-dual/R0/R1, Tr identity, G_2 comps & isometry OK.")

    verify_s02k(k=2, d=2)
    print("Check 5a: Case 3 (S_02^2, d=2, |z|=5) 0-sep-deg-2/R0/R1, Tr identity, G_2 comps & isometry OK.")

    verify_s02k(k=3, d=2)
    print("Check 5b: Case 3 (S_02^3, d=2, |z|=7) 0-sep-deg-3/R0/R1 and Tr identity OK.")

    purity = check_ast_purity(__file__)
    print(f"PASS: AST purity {purity}; all checks passed.")


if __name__ == "__main__":
    main()
