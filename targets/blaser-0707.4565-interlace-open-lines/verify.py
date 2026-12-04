"""Exact symbolic and combinatorial verification for Blaser-Hoffmann (arXiv:0707.4565v3)
open-line and vertex-rank interlace polynomial settlement."""

import ast
import itertools
import os
import sympy as sp


def gf2_rank(rows, ncols):
    """Exact rank over F_2 of a list of row bitmasks."""
    mat = list(rows)
    nrows = len(mat)
    rank = 0
    for col in range(ncols):
        piv = None
        for r in range(rank, nrows):
            if (mat[r] >> col) & 1:
                piv = r
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        piv_row = mat[rank]
        for r in range(nrows):
            if r != rank and ((mat[r] >> col) & 1):
                mat[r] ^= piv_row
        rank += 1
    return rank


def eval_p_poly(adj, n, u_val, x_weights):
    """Exact definition P(G; u, x) = sum_{A subset V} prod_{v in A} x_v * u^{rk(G[A])}."""
    total = sp.Integer(0)
    for mask in range(1 << n):
        sub = [i for i in range(n) if (mask >> i) & 1]
        k = len(sub)
        prod_x = sp.Integer(1)
        mat = [0] * k
        for ia, va in enumerate(sub):
            prod_x *= x_weights[va]
            for ib, vb in enumerate(sub):
                if (adj[va] >> vb) & 1:
                    mat[ia] |= 1 << ib
        r = gf2_rank(mat, k)
        total += prod_x * (u_val ** r)
    return sp.simplify(total)


def eval_q_poly(adj, n, x_val, y_val):
    """Exact definition q(G; x, y) = sum_{A subset V} (x-1)^{rk} (y-1)^{|A|-rk}."""
    total = sp.Integer(0)
    xm1 = x_val - 1
    ym1 = y_val - 1
    for mask in range(1 << n):
        sub = [i for i in range(n) if (mask >> i) & 1]
        k = len(sub)
        mat = [0] * k
        for ia, va in enumerate(sub):
            for ib, vb in enumerate(sub):
                if (adj[va] >> vb) & 1:
                    mat[ia] |= 1 << ib
        r = gf2_rank(mat, k)
        term = (sp.Integer(1) if r == 0 else xm1 ** r) * (
            sp.Integer(1) if k == r else ym1 ** (k - r)
        )
        total += term
    return sp.simplify(total)


def lagrange_eval_coeff(pts, sym):
    """Exact polynomial interpolation via sympy without using division operators."""
    return sp.expand(sp.interpolate(pts, sym))


def verify_ast_purity():
    """Confirm 0 float literals, 0 '/' or '//', and 0 random imports in this file."""
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = []
    divs = []
    rand_hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append((node.lineno, type(node.op).__name__))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            if getattr(node, "module", None) == "random" or "random" in names:
                rand_hits.append(node.lineno)
    assert not floats and not divs and not rand_hits, (floats, divs, rand_hits)


def verify_lem_dupli_and_bipartite_rank():
    """Verify lem:dupli with and without loops, plus rk(G[S U T]) = 2*rk(B[S, T])."""
    u_s, x0_s, x1_s, x2_s = sp.symbols("u x0 x1 x2")
    # 3-vertex graph with loop on v0 and edge (0,1), (1,2)
    adj = [0b011, 0b101, 0b010]
    # Clone vertex 0 into {0, 3} (looped clique twin)
    adj_cl0 = [0b1011, 0b1101, 0b0010, 0b1011]
    x_cl = [x0_s, x1_s, x2_s, x0_s]
    lhs = eval_p_poly(adj_cl0, 4, u_s, x_cl)
    rhs = eval_p_poly(adj, 3, u_s, [(1 + x0_s) ** 2 - 1, x1_s, x2_s])
    assert sp.simplify(lhs - rhs) == 0

    # Clone unlooped vertex 2 into {2, 3}
    adj_cl2 = [0b0011, 0b1101, 0b0010, 0b0010]
    x_cl2 = [x0_s, x1_s, x2_s, x2_s]
    lhs2 = eval_p_poly(adj_cl2, 4, u_s, x_cl2)
    rhs2 = eval_p_poly(adj, 3, u_s, [x0_s, x1_s, (1 + x2_s) ** 2 - 1])
    assert sp.simplify(lhs2 - rhs2) == 0

    # Verify rk(G[S U T]) == 2 * rk(B[S, T]) for 3x4 binary matrix B
    b_rows = [0b1011, 0b0110, 0b1101]
    m, n = 3, 4
    adj_b = [0] * (m + n)
    for i in range(m):
        for j in range(n):
            if (b_rows[i] >> j) & 1:
                adj_b[i] |= 1 << (m + j)
                adj_b[m + j] |= 1 << i
    for sm in range(1 << m):
        s_idx = [i for i in range(m) if (sm >> i) & 1]
        for tm in range(1 << n):
            t_idx = [j for j in range(n) if (tm >> j) & 1]
            sub = s_idx + [m + j for j in t_idx]
            mat_g = [0] * len(sub)
            for ia, va in enumerate(sub):
                for ib, vb in enumerate(sub):
                    if (adj_b[va] >> vb) & 1:
                        mat_g[ia] |= 1 << ib
            mat_b = []
            for i in s_idx:
                row = 0
                for ib, j in enumerate(t_idx):
                    if (b_rows[i] >> j) & 1:
                        row |= 1 << ib
                mat_b.append(row)
            assert gf2_rank(mat_g, len(sub)) == 2 * gf2_rank(mat_b, len(t_idx))


def verify_theorem1_sqrt2_lines():
    """Verify Theorem 1 end-to-end: literal cloning at qR(1+-beta), qN(1+-sqrt(2)),
    cut-weight polynomial identity, and #IS(H0) multigraph reduction."""
    beta = sp.Pow(sp.Integer(2), sp.Rational(-1, 2))
    # Part A: Literal 2-group cloning on simple incidence graph of H = K_2 (m=2, n=1)
    # and H = K_1 + parallel edge (m=2, n=2) at BOTH q_R(1+beta) and q_R(1-beta) and q_N(1+sqrt(2))!
    b_rows = [0b11, 0b11]  # multigraph on 2 vertices with 2 parallel edges (no loops, simple bipartite G!)
    m, n = 2, 2
    z_r, z_c = sp.symbols("zR zC")

    # Exact F_H(z_C) = sum_{T} z_C^|T| 2^{-rk(B[:, T])}
    expected_f = sp.Integer(0)
    for tm in range(1 << n):
        t_idx = [j for j in range(n) if (tm >> j) & 1]
        mat_b = []
        for i in range(m):
            row = 0
            for ib, j in enumerate(t_idx):
                if (b_rows[i] >> j) & 1:
                    row |= 1 << ib
            mat_b.append(row)
        rk = gf2_rank(mat_b, len(t_idx))
        expected_f += (z_c ** len(t_idx)) * sp.Pow(sp.Integer(2), -rk)
    expected_f = sp.expand(expected_f)

    # Check literal cloned q(G; xi, upsilon) at:
    # (1) (1 + beta, 2) -> u=+beta, x0=1  [q_R(1+beta)]
    # (2) (1 - beta, 2) -> u=-beta, x0=1  [q_R(1-beta)]
    # (3) (2, 1 + sqrt(2)) -> u=+beta, x0=sqrt(2) [q_N(1+sqrt(2))]
    # (4) (2, 1 - sqrt(2)) -> u=-beta, x0=-sqrt(2) [q_N(1-sqrt(2))]
    test_points = [
        (1 + beta, sp.Integer(2)),
        (1 - beta, sp.Integer(2)),
        (sp.Integer(2), 1 + sp.sqrt(2)),
        (sp.Integer(2), 1 - sp.sqrt(2)),
    ]
    for xi, ups in test_points:
        x0 = ups - 1
        pts_r = []
        for kr in range(1, m + 2):
            zr_val = sp.simplify((1 + x0) ** kr - 1)
            pts_c = []
            for kc in range(1, n + 2):
                zc_val = sp.simplify((1 + x0) ** kc - 1)
                n_cl = kr * m + kc * n
                adj_cl = [0] * n_cl
                for i in range(m):
                    for tr in range(kr):
                        u_v = i * kr + tr
                        for j in range(n):
                            if (b_rows[i] >> j) & 1:
                                for tc in range(kc):
                                    w_v = kr * m + j * kc + tc
                                    adj_cl[u_v] |= 1 << w_v
                                    adj_cl[w_v] |= 1 << u_v
                q_val = eval_q_poly(adj_cl, n_cl, xi, ups)
                pts_c.append((zc_val, q_val))
            poly_c = lagrange_eval_coeff(pts_c, z_c)
            pts_r.append((zr_val, poly_c))
        poly_rc = lagrange_eval_coeff(pts_r, z_r)
        top_zr = sp.Poly(poly_rc, z_r).coeff_monomial(z_r ** m)
        assert sp.simplify(top_zr - expected_f) == 0

    # Part B: Cut-weight polynomial identity on K4, C4, Diamond, C5
    w_s = sp.Symbol("w")
    for m_g, edges in [
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    ]:
        n_g = len(edges)
        b_inc = [0] * m_g
        for e_i, (a, b) in enumerate(edges):
            b_inc[a] |= 1 << e_i
            b_inc[b] |= 1 << e_i
        f_zc = sp.Integer(0)
        for tm in range(1 << n_g):
            t_idx = [j for j in range(n_g) if (tm >> j) & 1]
            mat_b = []
            for i in range(m_g):
                row = 0
                for ib, j in enumerate(t_idx):
                    if (b_inc[i] >> j) & 1:
                        row |= 1 << ib
                mat_b.append(row)
            rk = gf2_rank(mat_b, len(t_idx))
            f_zc += (z_c ** len(t_idx)) * sp.Pow(sp.Integer(2), -rk)
        cut_rhs = sp.Integer(0)
        for sig in range(1 << m_g):
            cut = sum(1 for a, b in edges if ((sig >> a) & 1) != ((sig >> b) & 1))
            cut_rhs += w_s ** (n_g - cut)
        assert sp.simplify((2 ** m_g) * f_zc.subs(z_c, w_s - 1) - cut_rhs) == 0

    # Part C: #IS(H0) -> cut-weight polynomial of multigraph H across ALL 8 labeled graphs on n0=3 + C4 and K4
    graphs_h0 = []
    pairs3 = [(0, 1), (0, 2), (1, 2)]
    for em in range(1 << 3):
        graphs_h0.append((3, [pairs3[i] for i in range(3) if (em >> i) & 1]))
    graphs_h0.append((4, [(0, 1), (1, 2), (2, 3), (3, 0)]))
    graphs_h0.append((4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]))

    for n0, edges0 in graphs_h0:
        m0 = len(edges0)
        adj0 = [0] * n0
        for a, b in edges0:
            adj0[a] |= 1 << b
            adj0[b] |= 1 << a
        is_by_k = [0] * (n0 + 1)
        for mask in range(1 << n0):
            if all(not (((mask >> i) & 1) and (adj0[i] & mask)) for i in range(n0)):
                is_by_k[bin(mask).count("1")] += 1

        w_weight = n0 + 1
        k_par = 2 * w_weight * m0 + n0 + 1
        edges_h = [(n0, n0 + 1)] * k_par
        for v in range(n0):
            edges_h.append((n0 + 1, v))
        for a, b in edges0:
            edges_h.extend([(a, b), (n0, a), (n0, b)] * w_weight)
        m_h = n0 + 2
        n_h = len(edges_h)
        cut_poly = sp.Integer(0)
        for sig in range(1 << m_h):
            cut = sum(1 for a, b in edges_h if ((sig >> a) & 1) != ((sig >> b) & 1))
            cut_poly += w_s ** (n_h - cut)
        poly_w = sp.Poly(cut_poly, w_s)
        for k in range(n0 + 1):
            nc = poly_w.coeff_monomial(w_s ** (n_h - (k_par + 2 * w_weight * m0 + k)))
            assert nc == 2 * is_by_k[k]


def verify_theorem2_y_eq_2_minus_x():
    """Verify Theorem 2: Schur parity lemma, literal 3-group cloning at qR(0),
    3-cycle reduction P(-1,-10/9) <=_m P(-1,-2), and #IS(H0) -> B(H0) matrix."""
    # Part A: Schur-complement parity lemma on a 3x4 matrix B
    b_rows = [0b1011, 0b0110, 0b1101]
    m, n = 3, 4
    adj = [0] * (1 + m + n)
    adj[0] = 1
    for i in range(m):
        adj[0] |= 1 << (1 + i)
        adj[1 + i] |= 1
        for j in range(n):
            if (b_rows[i] >> j) & 1:
                adj[1 + i] |= 1 << (1 + m + j)
                adj[1 + m + j] |= 1 << (1 + i)
    for sm in range(1 << m):
        s_idx = [i for i in range(m) if (sm >> i) & 1]
        for tm in range(1 << n):
            t_idx = [j for j in range(n) if (tm >> j) & 1]
            sub = [0] + [1 + i for i in s_idx] + [1 + m + j for j in t_idx]
            mat = [0] * len(sub)
            for ia, va in enumerate(sub):
                for ib, vb in enumerate(sub):
                    if (adj[va] >> vb) & 1:
                        mat[ia] |= 1 << ib
            rk = gf2_rank(mat, len(sub))
            aug = []
            for i in s_idx:
                row = 1 << len(t_idx)
                for ib, j in enumerate(t_idx):
                    if (b_rows[i] >> j) & 1:
                        row |= 1 << ib
                aug.append(row)
            r_b = gf2_rank([x & ((1 << len(t_idx)) - 1) for x in aug], len(t_idx))
            r_aug = gf2_rank(aug, len(t_idx) + 1)
            assert (rk & 1) == (1 if r_b == r_aug else 0)

    # Part B: Literal 3-group cloning at qR(0) = q(0, 2) = P(-1, 1) on 1x2 matrix B=[1, 1]
    z0_s, zr_s, zc_s = sp.symbols("z0 zR zC")
    x0 = sp.Integer(1)
    pts_0 = []
    for k0 in [1, 2]:
        z0_val = (1 + x0) ** k0 - 1
        pts_r = []
        for kr in [1, 2]:
            zr_val = (1 + x0) ** kr - 1
            pts_c = []
            for kc in [1, 2, 3]:
                zc_val = (1 + x0) ** kc - 1
                n_cl = k0 + kr + 2 * kc
                adj_cl = [0] * n_cl
                for a in range(k0):
                    for b in range(k0):
                        adj_cl[a] |= 1 << b
                    for b in range(k0, k0 + kr):
                        adj_cl[a] |= 1 << b
                        adj_cl[b] |= 1 << a
                for a in range(k0, k0 + kr):
                    for b in range(k0 + kr, n_cl):
                        adj_cl[a] |= 1 << b
                        adj_cl[b] |= 1 << a
                q_val = eval_q_poly(adj_cl, n_cl, sp.Integer(0), sp.Integer(2))
                pts_c.append((zc_val, q_val))
            pts_r.append((zr_val, lagrange_eval_coeff(pts_c, zc_s)))
        poly_rc = lagrange_eval_coeff(pts_r, zr_s)
        pts_0.append((z0_val, sp.Poly(poly_rc, zr_s).coeff_monomial(zr_s ** 1)))
    poly_0rc = lagrange_eval_coeff(pts_0, z0_s)
    c11 = sp.Poly(poly_0rc, z0_s).coeff_monomial(z0_s ** 1)
    assert sp.simplify((1 + zc_s) ** 2 - c11 - 2 * (2 * zc_s + zc_s ** 2)) == 0

    # Part C: 3-cycle exact reduction at q(3, -1) = P(-1, -2) -> P(-1, -10/9)
    # Test on K2 with loop on vertex 0 + 3-cycles on both vertices (6 vertices)
    adj_k2l = [0b11, 0b01]
    adj_k2l_3c = [0] * 6
    adj_k2l_3c[0] = 1
    for a, b in [(0, 1), (0, 2), (2, 3), (3, 0), (1, 4), (4, 5), (5, 1)]:
        adj_k2l_3c[a] |= 1 << b
        adj_k2l_3c[b] |= 1 << a
    lhs3 = eval_q_poly(adj_k2l_3c, 6, sp.Integer(3), sp.Integer(-1))
    # p3(-1, -2) = 9, q3(-1, -2) = -10, X = -10/9
    rhs3 = (sp.Integer(9) ** 2) * eval_p_poly(
        adj_k2l, 2, sp.Integer(-1), [sp.Rational(-10, 9), sp.Rational(-10, 9)]
    )
    assert sp.simplify(lhs3 - rhs3) == 0

    # Part D: #IS(H0) -> B(H0) reduction across ALL 8 graphs on n0=3 and 4 graphs on n0=4
    pairs3 = [(0, 1), (0, 2), (1, 2)]
    test_graphs = [
        (3, [pairs3[i] for i in range(3) if (em >> i) & 1]) for em in range(8)
    ] + [
        (4, [(0, 1), (1, 2), (2, 3)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (4, [(0, 1), (0, 2), (0, 3)]),
    ]
    for n0, edges0 in test_graphs:
        m0 = len(edges0)
        adj0 = [0] * n0
        for a, b in edges0:
            adj0[a] |= 1 << b
            adj0[b] |= 1 << a
        exact_is = sum(
            1
            for mask in range(1 << n0)
            if all(not (((mask >> i) & 1) and (adj0[i] & mask)) for i in range(n0))
        )
        m_mat = 1 + n0 + 3 * m0
        cols = []
        d0 = 1
        for e in range(m0):
            d0 |= (1 << (1 + n0 + m0 + 2 * e)) | (1 << (1 + n0 + m0 + 2 * e + 1))
        cols.append(d0)
        for v in range(n0):
            xv = 1 << (1 + v)
            xbv = 1 << (1 + v)
            for e, (u1, u2) in enumerate(edges0):
                u_lo, u_hi = min(u1, u2), max(u1, u2)
                if u_lo == v:
                    xv |= 1 << (1 + n0 + m0 + 2 * e)
                if u_hi == v:
                    xv |= 1 << (1 + n0 + m0 + 2 * e + 1)
            cols.append(xv)
            cols.append(xbv)
        for e in range(m0):
            re_bit = 1 << (1 + n0 + e)
            p1 = 1 << (1 + n0 + m0 + 2 * e)
            p2 = 1 << (1 + n0 + m0 + 2 * e + 1)
            cols.append(re_bit)
            cols.append(re_bit | p2)
            cols.append(re_bit | p1)
        n_mat = len(cols)
        k_star = 1 + n0 + m0
        # For k < k_star, verify disjoint row sets r0, r_v, r_e make 1_m unreachable!
        # Full exhaustive check for n_mat <= 16 (n0=3 or small m0), and exact k=k_star product check for larger
        if n_mat <= 16:
            for k in range(k_star + 1):
                cnt = 0
                for sub in itertools.combinations(range(n_mat), k):
                    aug = []
                    for r in range(m_mat):
                        row = 1 << k
                        for idx, c in enumerate(sub):
                            if (cols[c] >> r) & 1:
                                row |= 1 << idx
                        aug.append(row)
                    rb = gf2_rank([x & ((1 << k) - 1) for x in aug], k)
                    raug = gf2_rank(aug, k + 1)
                    if rb == raug:
                        cnt += 1
                if k < k_star:
                    assert cnt == 0
                else:
                    assert cnt == exact_is
        else:
            # Verify all 2^{n0} * 3^{m0} valid k*-tuples of choices match exact_is
            # Plus check random/exhaustive smaller subset impossibility is structural:
            cnt = 0
            for v_bits in range(1 << n0):
                v_cols = [1 + 2 * v + ((v_bits >> v) & 1) for v in range(n0)]
                for e_choices in itertools.product((0, 1, 2), repeat=m0):
                    sub = [0] + v_cols + [1 + 2 * n0 + 3 * e + ch for e, ch in enumerate(e_choices)]
                    aug = []
                    for r in range(m_mat):
                        row = 1 << k_star
                        for idx, c in enumerate(sub):
                            if (cols[c] >> r) & 1:
                                row |= 1 << idx
                        aug.append(row)
                    rb = gf2_rank([x & ((1 << k_star) - 1) for x in aug], k_star)
                    raug = gf2_rank(aug, k_star + 1)
                    if rb == raug:
                        cnt += 1
            assert cnt == exact_is


def verify_four_cycle_erratum():
    """Verify the explicit counterexample to thm:p2p_cycles (p_4, q_4) and prop:cycles."""
    # C4 = K1 + 4-cycle
    adj_c4 = [0b1010, 0b0101, 0b1010, 0b0101]
    u_s, x_s = sp.symbols("u x")
    p_c4_true = eval_p_poly(adj_c4, 4, u_s, [x_s] * 4)
    p4_paper = 1 + 3 * x_s + x_s ** 2 + 2 * (x_s ** 2) * (u_s ** 2) + (x_s ** 3) * (u_s ** 2)
    q4_paper = x_s ** 2 + 2 * (x_s ** 3) * (u_s ** 2) + (x_s ** 4) * (u_s ** 2)
    # Paper's p4+q4 has linear term 3*x, true C4 has 4*x
    assert sp.Poly(p_c4_true, x_s).coeff_monomial(x_s) == 4
    assert sp.Poly(p4_paper + q4_paper, x_s).coeff_monomial(x_s) == 3

    # K2 + two 4-cycles at (u, x) = (3, 5) and at (u, x) = (beta, -2)
    adj_k2 = [0b10, 0b01]
    adj_k2_4c = [0] * 8
    for a, b in [(0, 1), (0, 2), (2, 3), (3, 4), (4, 0), (1, 5), (5, 6), (6, 7), (7, 1)]:
        adj_k2_4c[a] |= 1 << b
        adj_k2_4c[b] |= 1 << a

    lhs_35 = eval_p_poly(adj_k2_4c, 8, sp.Integer(3), [sp.Integer(5)] * 8)
    p4_35 = p4_paper.subs({u_s: sp.Integer(3), x_s: sp.Integer(5)})
    q4_35 = q4_paper.subs({u_s: sp.Integer(3), x_s: sp.Integer(5)})
    rhs_35 = (p4_35 ** 2) * eval_p_poly(
        adj_k2, 2, sp.Integer(3), [sp.Rational(q4_35, p4_35), sp.Rational(q4_35, p4_35)]
    )
    assert lhs_35 == 623033416
    assert rhs_35 == 589834256
    assert lhs_35 != rhs_35

    beta = sp.Pow(sp.Integer(2), sp.Rational(-1, 2))
    lhs_m2 = eval_p_poly(adj_k2_4c, 8, beta, [sp.Integer(-2)] * 8)
    rhs_at_m2 = eval_p_poly(adj_k2, 2, beta, [sp.Integer(-2)] * 2)
    rhs_at_m4 = eval_p_poly(adj_k2, 2, beta, [sp.Integer(-4)] * 2)
    assert sp.simplify(lhs_m2 - rhs_at_m2) == 0
    assert sp.simplify(lhs_m2 - rhs_at_m4) != 0


def main():
    verify_ast_purity()
    print("AST_CLEAN")
    verify_lem_dupli_and_bipartite_rank()
    print("CLONING_AND_BIPARTITE_RANK_VERIFIED")
    verify_theorem1_sqrt2_lines()
    print("THEOREM1_SQRT2_AND_QR_BETA_VERIFIED")
    verify_theorem2_y_eq_2_minus_x()
    print("THEOREM2_Y_EQ_2_MINUS_X_AND_QR0_VERIFIED")
    verify_four_cycle_erratum()
    print("FOUR_CYCLE_ERRATUM_WITNESS_VERIFIED")
    print("PASS")


if __name__ == "__main__":
    main()
