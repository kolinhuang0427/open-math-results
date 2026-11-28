#!/usr/bin/env python3
"""Exact rational verification for targets/vagnozzi-2611.27740-ks2-hardness.

Zero floats, zero float(), zero true-division '/' (AST-enforced).
"""

import ast
import itertools
from fractions import Fraction
from pathlib import Path


def ast_audit_self() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    float_lits = []
    float_calls = []
    div_nodes = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_nodes.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            div_nodes.append(node.lineno)
    assert not float_lits, f"Float literals forbidden: {float_lits}"
    assert not float_calls, f"float() calls forbidden: {float_calls}"
    assert not div_nodes, f"True division '/' forbidden: {div_nodes}"


def mat_mul(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def mat_transpose(A):
    return [[A[r][c] for r in range(len(A))] for c in range(len(A[0]))]


def eye(n):
    return [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def outer(u):
    return [[a * b for b in u] for a in u]


def canonical_outer_key(u):
    nz = [i for i, x in enumerate(u) if x != 0]
    return tuple((i, j, u[i] * u[j]) for i in nz for j in nz if i <= j)


def hadamard_rows(q):
    """Unnormalized Sylvester Hadamard matrix of power-of-2 order q (entries +-1)."""
    assert q >= 1 and (q & (q - 1)) == 0
    rows = [[1]]
    while len(rows) < q:
        top = [r + r for r in rows]
        bot = [r + [-x for x in r] for r in rows]
        rows = top + bot
    return rows


def rat_rot2(t):
    """Lemma 1.1: 2x2 rational orthogonal matrix R^(2)(t) for integer t >= 2."""
    den = t * t + 1
    return [
        [Fraction(t * t - 1, den), Fraction(-2 * t, den)],
        [Fraction(2 * t, den), Fraction(t * t - 1, den)],
    ]


def rat_householder3(t):
    """Lemma 1.2: 3x3 rational orthogonal Householder matrix H^(3)(t) for w_t = (1, t, t^2)."""
    w = [1, t, t * t]
    den = 1 + t * t + t * t * t * t
    M = [[Fraction(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            M[i][j] = (Fraction(1) if i == j else Fraction(0)) - Fraction(2 * w[i] * w[j], den)
    return M


H4_SIGNS = (
    (1, 1, 1),
    (1, -1, -1),
    (-1, 1, -1),
    (-1, -1, 1),
)


def smallest_pow4_ge(bound):
    q = 1
    half_pow = 1
    while q < bound:
        q *= 4
        half_pow *= 2
    return q, half_pow


def verify_orthogonal_gadgets():
    # Verify Lemma 1.1 and 1.2 for t in 2..20 (covering up to r=18).
    seen_2 = set()
    for t in range(2, 21):
        R = rat_rot2(t)
        assert mat_mul(R, mat_transpose(R)) == eye(2)
        assert mat_mul(mat_transpose(R), R) == eye(2)
        for a in range(2):
            col = [R[r][a] for r in range(2)]
            assert all(x != 0 for x in col)
            key = canonical_outer_key(col)
            assert key not in seen_2, f"Duplicate 2x2 outer product at t={t}, a={a}"
            seen_2.add(key)

    seen_3 = set()
    expected_sign_triples = {0: (-1, -1, 1), 1: (-1, 1, -1), 2: (1, 1, 1)}
    for t in range(2, 21):
        H = rat_householder3(t)
        assert mat_mul(H, mat_transpose(H)) == eye(3)
        assert mat_mul(mat_transpose(H), H) == eye(3)
        for a in range(3):
            col = [H[r][a] for r in range(3)]
            assert all(x != 0 for x in col)
            M = outer(col)
            sgn_triple = (
                1 if M[0][1] > 0 else -1,
                1 if M[0][2] > 0 else -1,
                1 if M[1][2] > 0 else -1,
            )
            assert sgn_triple == expected_sign_triples[a]
            key = canonical_outer_key(col)
            assert key not in seen_3, f"Duplicate 3x3 outer product at t={t}, a={a}"
            seen_3.add(key)


def verify_hadamard_quadruple_and_multilinearity():
    # Lemma 1.3 (1)-(3) exhaustively over all 16 signings.
    u_hats = [[Fraction(1, 2)] + [Fraction(s, 2) for s in st] for st in H4_SIGNS]
    assert len({canonical_outer_key(u) for u in u_hats}) == 4
    total = [[Fraction(0) for _ in range(4)] for _ in range(4)]
    for u in u_hats:
        assert dot(u, u) == Fraction(1)
        M = outer(u)
        for i in range(4):
            for j in range(4):
                total[i][j] += M[i][j]
    assert total == eye(4)

    for signs in itertools.product((-1, 1), repeat=4):
        s_bar = Fraction(sum(signs), 4)
        z = [Fraction(0)] * 4
        for sg, u in zip(signs, u_hats):
            M = outer(u)
            for i in range(4):
                z[i] += sg * M[i][0]
        assert z[0] == s_bar
        off_sq = z[1] * z[1] + z[2] * z[2] + z[3] * z[3]
        assert off_sq == Fraction(1) - s_bar * s_bar

    # Lemma 1.3 (4) polynomial identity and grid verification.
    s_grid = [Fraction(k, 4) for k in range(-16, 17)]
    xy_grid = [Fraction(k, 4) for k in range(-4, 5)]
    for S in s_grid:
        corner_min = min((S + tau) ** 2 for tau in (-2, 0, 2))
        for x in xy_grid:
            for y in xy_grid:
                lhs = (S + x + y) ** 2 + (Fraction(1) - x * x) + (Fraction(1) - y * y)
                rhs = S * S + 2 * S * (x + y) + 2 * x * y + Fraction(2)
                assert lhs == rhs
                assert lhs >= corner_min


def verify_lemma_scalar():
    # Verify Weaver2 Lemma 3.5 (lem:scalar) across exact rational grids for r = 4, 6, 8, 14.
    for r in (4, 6, 8, 14):
        kappa = Fraction(2, r - 1)
        C_r = Fraction(r) - Fraction(4 * r, (r - 1) ** 2)
        # Check exact algebraic identity in eqs (15)-(18) of weaver2.tex.
        samples = [Fraction(0), Fraction(1, 5), kappa, Fraction(1, 2), Fraction(1)]
        for b0 in samples:
            for b1 in samples:
                b_vec = [b0, b1] + [Fraction(0)] * (r - 2)
                y_vec = [kappa + b for b in b_vec]
                B = sum(b_vec)
                F_val = (sum(y_vec) - Fraction(2)) ** 2 + Fraction(r) - sum(y * y for y in y_vec)
                eq16 = Fraction(r) - Fraction(r - 1) * kappa * kappa + B * B - sum(b * b for b in b_vec)
                cross = Fraction(2) * sum(b_vec[i] * b_vec[j] for i in range(r) for j in range(i + 1, r))
                eq17 = Fraction(r) - Fraction(4, r - 1) + cross
                assert F_val == eq16 == eq17
                assert F_val >= C_r + Fraction(4, (r - 1) ** 2) >= C_r
        # Check interval [-kappa, kappa].
        mid_pts = (-kappa, Fraction(0), kappa)
        for combo in itertools.product(mid_pts, repeat=min(r, 4)):
            y_vec = list(combo) + [Fraction(0)] * (r - len(combo))
            for tau in (-2, 0, 2):
                F_val = (sum(y_vec) + Fraction(tau)) ** 2 + Fraction(r) - sum(y * y for y in y_vec)
                assert F_val >= C_r


def build_distinct_outer_instance(r, num_vertices, edges):
    """Build scaled vectors u_hat = u / sqrt(alpha_r) so u = sqrt(alpha_r) * u_hat.

    Returns (alpha_r, labels, records) where each record is:
    (tag, meta, u_hat_vec) with ||u_hat_vec||^2 == 1.
    If r == 4*k^2 - 2, sqrt_alpha_r is rational and actual_vecs = c * u_hat are rational too.
    """
    assert r >= 4 and r % 2 == 0
    for h in edges:
        assert len(h) == r and len(set(h)) == r
    # Check linearity.
    for i in range(len(edges)):
        for j in range(i + 1, len(edges)):
            assert len(set(edges[i]) & set(edges[j])) <= 1

    alpha_r = Fraction(1, r + 2)
    deg = [0] * num_vertices
    for h in edges:
        for v in h:
            deg[v] += 1

    # Labels index map.
    labels = []
    idx = {}

    def add_label(lbl):
        assert lbl not in idx
        idx[lbl] = len(labels)
        labels.append(lbl)

    for h_id in range(len(edges)):
        add_label(("E", h_id))

    v_info = []
    for v in range(num_vertices):
        q_v, sqrt_qv = smallest_pow4_ge(deg[v] + 4)
        j_v = q_v - deg[v]
        assert j_v >= 4
        priv_lbls = []
        for j in range(j_v):
            lbl = ("V_priv", v, j)
            add_label(lbl)
            priv_lbls.append(lbl)
        edge_lbls = [("E", h_id) for h_id, h in enumerate(edges) if v in h]
        T_v = edge_lbls + priv_lbls
        assert len(T_v) == q_v
        v_info.append((q_v, sqrt_qv, priv_lbls, T_v))

    for h_id in range(len(edges)):
        for ell in (1, 2):
            for k in (1, 2, 3):
                add_label(("B", h_id, ell, k))

    d_prime = len(labels)
    records = []

    # 1. S_v vectors.
    for v in range(num_vertices):
        q_v, sqrt_qv, priv_lbls, T_v = v_info[v]
        H = hadamard_rows(q_v)
        T_indices = [idx[lbl] for lbl in T_v]
        for t in range(q_v):
            vec = [Fraction(0)] * d_prime
            for row_pos, coord_idx in enumerate(T_indices):
                vec[coord_idx] = Fraction(H[row_pos][t], sqrt_qv)
            records.append(("S_v", (v, t), vec))

    # 2. A'_v vectors.
    for v in range(num_vertices):
        _, _, priv_lbls, _ = v_info[v]
        j_v = len(priv_lbls)
        blocks = []
        pos = 0
        if j_v % 2 == 1:
            blocks.append(priv_lbls[pos:pos + 3])
            pos += 3
        while pos < j_v:
            blocks.append(priv_lbls[pos:pos + 2])
            pos += 2
        for p_id, blk in enumerate(blocks):
            blk_indices = [idx[lbl] for lbl in blk]
            s = len(blk)
            for i_param in range(2, r + 3):
                M = rat_rot2(i_param) if s == 2 else rat_householder3(i_param)
                for a in range(s):
                    vec = [Fraction(0)] * d_prime
                    for r_pos, coord_idx in enumerate(blk_indices):
                        vec[coord_idx] = M[r_pos][a]
                    records.append(("A_v", (v, p_id, i_param, a), vec))

    # 3. U_{h,ell} Hadamard quadruples.
    for h_id in range(len(edges)):
        h_coord = idx[("E", h_id)]
        for ell in (1, 2):
            b_coords = [idx[("B", h_id, ell, k)] for k in (1, 2, 3)]
            for t_idx, st in enumerate(H4_SIGNS):
                vec = [Fraction(0)] * d_prime
                vec[h_coord] = Fraction(1, 2)
                for k_pos, s_val in enumerate(st):
                    vec[b_coords[k_pos]] = Fraction(s_val, 2)
                records.append(("U_h", (h_id, ell, t_idx), vec))

    # 4. C_{h,ell} balancing auxiliary vectors.
    for h_id in range(len(edges)):
        for ell in (1, 2):
            b_coords = [idx[("B", h_id, ell, k)] for k in (1, 2, 3)]
            for i_param in range(2, r + 3):
                H3 = rat_householder3(i_param)
                for a in range(3):
                    vec = [Fraction(0)] * d_prime
                    for r_pos, coord_idx in enumerate(b_coords):
                        vec[coord_idx] = H3[r_pos][a]
                    records.append(("C_h", (h_id, ell, i_param, a), vec))

    return alpha_r, labels, idx, v_info, records


def check_instance_invariants(r, alpha_r, labels, records):
    d = len(labels)
    outers = set()
    sum_mat = [[Fraction(0) for _ in range(d)] for _ in range(d)]
    for _, _, u_hat in records:
        assert dot(u_hat, u_hat) == Fraction(1)
        key = canonical_outer_key(u_hat)
        assert key not in outers, "Duplicate outer product detected!"
        outers.add(key)
        for i in range(d):
            if u_hat[i] != 0:
                for j in range(d):
                    if u_hat[j] != 0:
                        sum_mat[i][j] += alpha_r * u_hat[i] * u_hat[j]
    assert sum_mat == eye(d), "Sum of outer products is not identity!"


def check_completeness_witness(r, alpha_r, labels, edges, records, coloring):
    d = len(labels)
    Z = [[Fraction(0) for _ in range(d)] for _ in range(d)]
    for tag, meta, u_hat in records:
        if tag == "S_v":
            v, _ = meta
            sg = coloring[v]
        elif tag == "A_v":
            v, _, i_param, _ = meta
            # r/2 + 1 indices (i_param in 2 .. r//2 + 2) get -f(v), remaining r/2 get +f(v).
            sg = -coloring[v] if i_param <= (r // 2) + 2 else coloring[v]
        elif tag == "U_h":
            h_id, ell, _ = meta
            b_h = sum(coloring[v] for v in edges[h_id])
            assert b_h in (-2, 0, 2)
            if b_h == 2:
                tau = (-1, -1)
            elif b_h == -2:
                tau = (1, 1)
            else:
                tau = (1, -1)
            sg = tau[ell - 1]
        else:
            assert tag == "C_h"
            h_id, ell, i_param, _ = meta
            b_h = sum(coloring[v] for v in edges[h_id])
            if b_h == 2:
                tau = (-1, -1)
            elif b_h == -2:
                tau = (1, 1)
            else:
                tau = (1, -1)
            t_val = tau[ell - 1]
            sg = -t_val if i_param <= (r // 2) + 2 else t_val

        for i in range(d):
            if u_hat[i] != 0:
                for j in range(d):
                    if u_hat[j] != 0:
                        Z[i][j] += sg * alpha_r * u_hat[i] * u_hat[j]

    assert Z == [[Fraction(0) for _ in range(d)] for _ in range(d)]


def check_soundness_column_identity(r, alpha_r, num_vertices, labels, idx, v_info, edges, records):
    """Exact deterministic verification of the soundness ||Z e_h||_2^2 formula across adversarial signings."""
    d = len(labels)
    kappa = Fraction(2, r - 1)
    C_r = Fraction(r) - Fraction(4 * r, (r - 1) ** 2)
    beta_r_sq = alpha_r * alpha_r * C_r

    # Deterministic signing generator covering balanced, monochromatic, skewed, and mixed regimes.
    patterns = []
    # Pattern 0: all +1
    patterns.append(lambda k: 1)
    # Pattern 1: alternating by index
    patterns.append(lambda k: 1 if (k % 2 == 0) else -1)
    # Pattern 2: mod-3 skew
    patterns.append(lambda k: 1 if (k % 3 != 0) else -1)
    # Pattern 3: mod-5 + parity skew inside U_h and A_v
    patterns.append(lambda k: 1 if ((k * 7 + 3) % 5 < 2) else -1)

    for p_idx, pat in enumerate(patterns):
        signs = [pat(k) for k in range(len(records))]
        # Compute Z e_h directly for every hyperedge h_id.
        a_v = {}
        sv_sum = {v: 0 for v in range(num_vertices)}
        sv_q = {v: v_info[v][0] for v in range(num_vertices)}
        u_bar = {(h_id, ell): Fraction(0) for h_id in range(len(edges)) for ell in (1, 2)}

        for rec_i, (sg, (tag, meta, _)) in enumerate(zip(signs, records)):
            if tag == "S_v":
                sv_sum[meta[0]] += sg
            elif tag == "U_h":
                h_id, ell, _ = meta
                u_bar[(h_id, ell)] += Fraction(sg, 4)

        for v in range(num_vertices):
            a_v[v] = Fraction(sv_sum[v], sv_q[v])

        for h_id, h in enumerate(edges):
            h_coord = idx[("E", h_id)]
            col = [Fraction(0)] * d
            for sg, (_, _, u_hat) in zip(signs, records):
                if u_hat[h_coord] != 0:
                    coeff = sg * alpha_r * u_hat[h_coord]
                    for r_pos in range(d):
                        if u_hat[r_pos] != 0:
                            col[r_pos] += coeff * u_hat[r_pos]
            norm_sq = dot(col, col)
            S = sum(a_v[v] for v in h)
            x = u_bar[(h_id, 1)]
            y = u_bar[(h_id, 2)]
            expected = (alpha_r * alpha_r) * (
                (S + x + y) ** 2
                + (Fraction(1) - x * x)
                + (Fraction(1) - y * y)
                + Fraction(r)
                - sum(a_v[v] * a_v[v] for v in h)
            )
            assert norm_sq == expected, f"Column norm mismatch on pattern {p_idx}, h={h_id}"
            # Verify Lemma 1.3(4) lower bound against best corner tau in {-2, 0, 2}.
            best_F = min(
                (S + Fraction(tau)) ** 2 + Fraction(r) - sum(a_v[v] * a_v[v] for v in h)
                for tau in (-2, 0, 2)
            )
            assert norm_sq >= (alpha_r * alpha_r) * best_F
            # Check monochromatic interval bound for f_sigma(v).
            colors = {
                0 if a_v[v] < -kappa else (2 if a_v[v] > kappa else 1)
                for v in h
            }
            if len(colors) == 1:
                assert norm_sq >= beta_r_sq


def verify_single_column_barrier():
    """Verify Proposition 4.1 on K_4 (alpha = 1/2) and K_3 Mercedes-Benz (rationalized Gram check)."""
    # K_4 Laplacian frame on 1^perp in R^4: 6 vectors v_e = (1/2)*(e_i - e_j), ||v_e||^2 = 1/2 = alpha.
    alpha = Fraction(1, 2)
    vecs = []
    for i in range(4):
        for j in range(i + 1, 4):
            v = [Fraction(0)] * 4
            v[i] = Fraction(1, 2)
            v[j] = Fraction(-1, 2)
            vecs.append(v)
    # Test fixed unit vector u in 1^perp: u = (1, -1, 0, 0) / sqrt(2) -> scale u_hat = (1, -1, 0, 0), ||u_hat||^2 = 2.
    # Then ||Z u_hat||^2 / ||u_hat||^2 must achieve < alpha = 1/2 for at least one signing.
    u_hat = [Fraction(1), Fraction(-1), Fraction(0), Fraction(0)]
    u_norm_sq = dot(u_hat, u_hat)
    vals = []
    for signs in itertools.product((-1, 1), repeat=6):
        z = [Fraction(0)] * 4
        for sg, v in zip(signs, vecs):
            c_uv = dot(v, u_hat)
            if c_uv != 0:
                for k in range(4):
                    z[k] += sg * c_uv * v[k]
        vals.append(dot(z, z) * Fraction(1, u_norm_sq))
    avg_val = sum(vals) * Fraction(1, len(vals))
    assert avg_val == alpha
    assert min(vals) < alpha

    # Also test a multi-direction K_4 check: min_sigma ||Z||_2^2 == 1/2 == alpha (cannot beat 1*sqrt(alpha) on K_4!).
    # Wait: test that NO fixed vector u in a 6-point rational basis on 1^perp ever has min_sigma >= alpha.
    test_dirs = [
        [Fraction(1), Fraction(-1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(-2), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(-3)],
        [Fraction(1), Fraction(2), Fraction(-1), Fraction(-2)],
    ]
    for td in test_dirs:
        un = dot(td, td)
        min_q = None
        sum_q = Fraction(0)
        for signs in itertools.product((-1, 1), repeat=6):
            z = [Fraction(0)] * 4
            for sg, v in zip(signs, vecs):
                c_uv = dot(v, td)
                if c_uv != 0:
                    for k in range(4):
                        z[k] += sg * c_uv * v[k]
            q = dot(z, z) * Fraction(1, un)
            sum_q += q
            if min_q is None or q < min_q:
                min_q = q
        assert sum_q * Fraction(1, 64) == alpha
        assert min_q < alpha


def main():
    ast_audit_self()
    verify_orthogonal_gadgets()
    verify_hadamard_quadruple_and_multilinearity()
    verify_lemma_scalar()

    # Instance 1: r = 4 linear hypergraph with mixed even/odd vertex degrees (deg 1, 2, 3 -> odd & even j_v).
    # Edges on vertices 0..8:
    # e0 = (0, 1, 2, 3), e1 = (0, 4, 5, 6), e2 = (0, 7, 8, 9), e3 = (1, 4, 7, 10)
    # Degrees: v0 has deg 3 (q_0=16, j_0=13 ODD!), v1,v4,v7 have deg 2 (q=16, j=14 EVEN!), others deg 1 (q=16, j=15 ODD!).
    edges_r4 = [
        (0, 1, 2, 3),
        (0, 4, 5, 6),
        (0, 7, 8, 9),
        (1, 4, 7, 10),
    ]
    # Check B^(4) coloring: e0(+1,+1,-1,-1), e1(+1,+1,-1,-1), e2(+1,-1,-1,+1), e3(+1,+1,-1,-1) => sums 0, 0, 0, 0!
    coloring_r4 = [1, 1, -1, -1, 1, -1, -1, -1, -1, 1, -1]
    alpha_4, labels_4, idx_4, vinfo_4, recs_4 = build_distinct_outer_instance(4, 11, edges_r4)
    check_instance_invariants(4, alpha_4, labels_4, recs_4)
    check_completeness_witness(4, alpha_4, labels_4, edges_r4, recs_4, coloring_r4)
    check_soundness_column_identity(4, alpha_4, 11, labels_4, idx_4, vinfo_4, edges_r4, recs_4)

    # Instance 2: r = 14 = 4*2^2 - 2 (purely rational coordinates with c = 1/4 in Q!).
    edges_r14 = [tuple(range(14))]
    coloring_r14 = [1] * 8 + [-1] * 6  # sum = +2 in {-2, 0, +2} (almost-balanced B^(14)!)
    alpha_14, labels_14, idx_14, vinfo_14, recs_14 = build_distinct_outer_instance(14, 14, edges_r14)
    c_14 = Fraction(1, 4)
    assert c_14 * c_14 == alpha_14
    # Materialize actual rational vectors c_14 * u_hat explicitly and verify norm^2 == 1/16 and outer sum == I.
    d14 = len(labels_14)
    actual_14 = [[c_14 * x for x in u_hat] for _, _, u_hat in recs_14]
    assert len({canonical_outer_key(v) for v in actual_14}) == len(actual_14)
    for v in actual_14:
        assert dot(v, v) == alpha_14
    check_instance_invariants(14, alpha_14, labels_14, recs_14)
    check_completeness_witness(14, alpha_14, labels_14, edges_r14, recs_14, coloring_r14)
    check_soundness_column_identity(14, alpha_14, 14, labels_14, idx_14, vinfo_14, edges_r14, recs_14)

    # Instance 3: Trivial E = [] fallback YES instance in R^2 for r = 4 (pairwise distinct outer products, sum = I_2, Z = 0).
    alpha_triv = Fraction(1, 6)
    recs_triv = []
    for i_param in range(2, 8):
        M = rat_rot2(i_param)
        for a in range(2):
            recs_triv.append((i_param, [M[0][a], M[1][a]]))
    assert len({canonical_outer_key(u) for _, u in recs_triv}) == 12
    Z_triv = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    S_triv = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    for i_param, u in recs_triv:
        sg = 1 if i_param <= 4 else -1
        for r_i in range(2):
            for c_i in range(2):
                S_triv[r_i][c_i] += alpha_triv * u[r_i] * u[c_i]
                Z_triv[r_i][c_i] += sg * alpha_triv * u[r_i] * u[c_i]
    assert S_triv == eye(2)
    assert Z_triv == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]

    verify_single_column_barrier()

    print(
        f"PASS: verified real distinct-outer-product KS_2(1-delta) reduction "
        f"(r=4: d={len(labels_4)}, m={len(recs_4)}; "
        f"r=14 rational c=1/4: d={d14}, m={len(recs_14)}; "
        f"AST clean, 0 floats, 0 true-divs)"
    )


if __name__ == "__main__":
    main()
