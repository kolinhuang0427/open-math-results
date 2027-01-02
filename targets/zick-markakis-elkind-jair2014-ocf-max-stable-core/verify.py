"""Independent pure-integer verifier for Zick-Markakis-Elkind JAIR 2014 proof.

Verifies Theorem 1 (1-homogeneous OCF games have non-empty optimistic/sensitive
cores via p in dV(e^N), worked example p=(5/2,7/2,4), V=0 case, second game) and
Theorem 2 (refutation of published Corollary 5.16, Eq. (15) for k=2, exact
polytope vertices, r-balanced violation), plus negative controls, from PROOF.md
(doi:10.1613/jair.4237).

Strict pure-integer reduced (num, den) rational arithmetic.
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {"pow", "float", "complex", "eval", "exec", "compile"}
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    return node_count


# =============================================================================
# Exact rational arithmetic: reduced (n, d) with d > 0
# =============================================================================


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def rq(n, d=1):
    if d == 0:
        raise ZeroDivisionError("Zero denominator")
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def r_add(a, b):
    return rq(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def r_sub(a, b):
    return rq(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def r_mul(a, b):
    return rq(a[0] * b[0], a[1] * b[1])


def r_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def r_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def r_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def r_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def r_eq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def r_min(a, b):
    return a if r_le(a, b) else b


def r_max(a, b):
    return a if r_ge(a, b) else b


def r_dot(u, v):
    acc = rq(0)
    for a, b in zip(u, v):
        acc = r_add(acc, r_mul(a, b))
    return acc


def r_vec_add(u, v):
    return tuple(r_add(a, b) for a, b in zip(u, v))


def r_vec_sub(u, v):
    return tuple(r_sub(a, b) for a, b in zip(u, v))


def r_vec_scale(alpha, v):
    return tuple(r_mul(alpha, a) for a in v)


# =============================================================================
# Suite 1: Theorem 1 (1-homogeneous OCF games)
# =============================================================================


def v_worked(c):
    # v(c) = 2*min(c1,c2) + 3*min(c1,c3) + 5*min(c2,c3)
    t1 = r_mul(rq(2), r_min(c[0], c[1]))
    t2 = r_mul(rq(3), r_min(c[0], c[2]))
    t3 = r_mul(rq(5), r_min(c[1], c[2]))
    return r_add(r_add(t1, t2), t3)


def v_sym1(c):
    # v(c) = min(c1,c2) + min(c1,c3) + min(c2,c3)
    return r_add(r_add(r_min(c[0], c[1]), r_min(c[0], c[2])), r_min(c[1], c[2]))


def v_zero(c):
    return rq(0)


def check_optimistic_stability(v_fn, cs, p_vec, grid_fracs, v_star_fn=None):
    """Check x_j^i = p_i * c_j^i is in I(CS) and passes Eq. (1) optimistic stability.

    Tests both uniform-alpha proportional deviations d(c) = alpha_j * c^S across
    all coalitions in CS \\ CS_c and heterogeneous per-player deviations d(c)_i =
    alpha_{j,i} * c_i (independent coordinate corners {0, c_i} and mixed fractions).
    When v_star_fn is supplied, uses v_star_fn for v*(e^{i}) and v*(w^S(CS_c)+w(CS'))
    and v_fn for v(c_j) and v(c - d(c)), exercising the non-superadditive v != v* case.
    """
    vs_fn = v_fn if v_star_fn is None else v_star_fn
    n = len(p_vec)
    # Verify p >= 0 and w(CS) == e^N
    for pi in p_vec:
        assert r_ge(pi, rq(0))
    w_sum = tuple(rq(0) for _ in range(n))
    for c in cs:
        w_sum = r_vec_add(w_sum, c)
    assert all(r_eq(w, rq(1)) for w in w_sum)
    # Construct x_j^i = p_i * c_j^i and check I(CS)
    xs = []
    for c in cs:
        xj = tuple(r_mul(p_vec[i], c[i]) for i in range(n))
        for i in range(n):
            assert r_ge(xj[i], rq(0))
            if r_eq(c[i], rq(0)):
                assert r_eq(xj[i], rq(0))
        assert r_eq(sum_vec(xj), v_fn(c))
        xs.append(xj)
    # Individual rationality: p^i >= v*(e^{i})
    for i in range(n):
        ei = tuple(rq(1) if k == i else rq(0) for k in range(n))
        assert r_ge(p_vec[i], vs_fn(ei))

    # Check Eq. (1) (with outer max{0, .}) for all S subset N, all CS|_S <= CS_c <= CS,
    # and a grid of partial deviations d(c) with 0 <= d(c) <= c^S.
    m = len(cs)
    checks = 0
    for s_mask in range(1 << n):
        s_bits = tuple((s_mask >> i) & 1 for i in range(n))
        p_s = rq(0)
        for i in range(n):
            if s_bits[i]:
                p_s = r_add(p_s, p_vec[i])
        # Determine CS|_S indices
        must_keep = set()
        for j, c in enumerate(cs):
            if all((s_bits[i] == 1) or r_eq(c[i], rq(0)) for i in range(n)):
                must_keep.add(j)
        # Iterate over all CS_c with must_keep <= CS_c <= {0..m-1}
        free_idx = [j for j in range(m) if j not in must_keep]
        for sub_mask in range(1 << len(free_idx)):
            cs_c = set(must_keep)
            for bi, j in enumerate(free_idx):
                if (sub_mask >> bi) & 1:
                    cs_c.add(j)
            cs_rem = [j for j in range(m) if j not in cs_c]
            w_s_csc = tuple(rq(0) for _ in range(n))
            for j in cs_c:
                proj = tuple(cs[j][i] if s_bits[i] else rq(0) for i in range(n))
                w_s_csc = r_vec_add(w_s_csc, proj)
            # Test deviations d(c) = alpha_j * c^S for alpha_j in grid_fracs
            n_rem = len(cs_rem)
            combos = [()]
            for _ in range(n_rem):
                nxt = []
                for tup in combos:
                    for al in grid_fracs:
                        nxt.append(tup + (al,))
                combos = nxt
            for alphas in combos:
                w_dev = tuple(rq(0) for _ in range(n))
                arb_sum = rq(0)
                for pos, j in enumerate(cs_rem):
                    c = cs[j]
                    c_s = tuple(c[i] if s_bits[i] else rq(0) for i in range(n))
                    d_c = r_vec_scale(alphas[pos], c_s)
                    w_dev = r_vec_add(w_dev, d_c)
                    rem_c = r_vec_sub(c, d_c)
                    non_s_pay = rq(0)
                    for i in range(n):
                        if not s_bits[i]:
                            non_s_pay = r_add(non_s_pay, xs[j][i])
                    arb_c = r_max(rq(0), r_sub(v_fn(rem_c), non_s_pay))
                    arb_sum = r_add(arb_sum, arb_c)
                lhs = r_add(vs_fn(r_vec_add(w_s_csc, w_dev)), arb_sum)
                assert r_le(lhs, p_s), "Optimistic stability violated!"
                checks += 1
            # Heterogeneous per-player deviation checks: independent coordinate corners
            # {0, c_i} and asymmetric fractions across players in S n supp(c).
            if n_rem >= 1:
                mixed_vecs = []
                for pos, j in enumerate(cs_rem):
                    c = cs[j]
                    active = [i for i in range(n) if s_bits[i] and not r_eq(c[i], rq(0))]
                    opts = [tuple(rq(0) for _ in range(n))]
                    if active:
                        # All binary withdrawal corners per active player in S
                        for bmask in range(1, 1 << len(active)):
                            dv = [rq(0) for _ in range(n)]
                            for bi, i in enumerate(active):
                                if (bmask >> bi) & 1:
                                    dv[i] = c[i]
                            opts.append(tuple(dv))
                        if len(active) >= 2:
                            # Mixed fractional vector (1/3, 2/3, 1/2, ...)
                            frac_pat = (rq(1, 3), rq(2, 3), rq(1, 2))
                            dv = [rq(0) for _ in range(n)]
                            for bi, i in enumerate(active):
                                dv[i] = r_mul(frac_pat[bi % len(frac_pat)], c[i])
                            opts.append(tuple(dv))
                    mixed_vecs.append(opts)
                total_het = 1
                for opts in mixed_vecs:
                    total_het *= len(opts)
                het_combos = []
                if total_het <= 128:
                    het_combos = [()]
                    for opts in mixed_vecs:
                        nxt = []
                        for tup in het_combos:
                            for dv in opts:
                                nxt.append(tup + (dv,))
                        het_combos = nxt
                else:
                    # Include all single-coalition heterogeneous vectors plus diagonal
                    base0 = tuple(opts[0] for opts in mixed_vecs)
                    het_combos.append(base0)
                    for pos, opts in enumerate(mixed_vecs):
                        for dv in opts[1:]:
                            lst = list(base0)
                            lst[pos] = dv
                            het_combos.append(tuple(lst))
                    het_combos.append(tuple(opts[-1] for opts in mixed_vecs))
                for dvs in het_combos:
                    w_dev = tuple(rq(0) for _ in range(n))
                    arb_sum = rq(0)
                    for pos, j in enumerate(cs_rem):
                        c = cs[j]
                        d_c = dvs[pos]
                        w_dev = r_vec_add(w_dev, d_c)
                        rem_c = r_vec_sub(c, d_c)
                        non_s_pay = rq(0)
                        for i in range(n):
                            if not s_bits[i]:
                                non_s_pay = r_add(non_s_pay, xs[j][i])
                        arb_c = r_max(rq(0), r_sub(v_fn(rem_c), non_s_pay))
                        arb_sum = r_add(arb_sum, arb_c)
                    lhs = r_add(vs_fn(r_vec_add(w_s_csc, w_dev)), arb_sum)
                    assert r_le(lhs, p_s), "Heterogeneous optimistic stability violated!"
                    checks += 1
    return checks


def sum_vec(v):
    acc = rq(0)
    for x in v:
        acc = r_add(acc, x)
    return acc


def suite1_thm1():
    p_w = (rq(5, 2), rq(7, 2), rq(4))
    en = (rq(1), rq(1), rq(1))
    assert r_eq(v_worked(en), rq(10))
    assert r_eq(r_dot(p_w, en), rq(10))

    # Grid check of 1-homogeneity, monotonicity, superadditivity, and v(y) <= p.y
    grid = [rq(k, 4) for k in range(5)]
    pts = [(a, b, c) for a in grid for b in grid for c in grid]
    for c in pts:
        vc = v_worked(c)
        assert r_le(vc, r_dot(p_w, c))
        for al in (rq(0), rq(1, 2), rq(1)):
            assert r_eq(v_worked(r_vec_scale(al, c)), r_mul(al, vc))
    sup_checks = 0
    for idx_a in range(0, len(pts), 5):
        a = pts[idx_a]
        va = v_worked(a)
        for idx_b in range(0, len(pts), 5):
            b = pts[idx_b]
            s = r_vec_add(a, b)
            if all(r_le(x, rq(1)) for x in s):
                assert r_ge(v_worked(s), r_add(va, v_worked(b)))
                sup_checks += 1

    # Exact worked CS from PROOF.md
    cs_w = ((rq(3, 10), rq(3, 10), rq(3, 10)), (rq(7, 10), rq(7, 10), rq(7, 10)))
    assert r_eq(r_vec_scale(rq(3, 10), p_w)[0], rq(3, 4))
    assert r_eq(r_vec_scale(rq(3, 10), p_w)[1], rq(21, 20))
    assert r_eq(r_vec_scale(rq(3, 10), p_w)[2], rq(6, 5))
    assert r_eq(r_vec_scale(rq(7, 10), p_w)[0], rq(7, 4))
    assert r_eq(r_vec_scale(rq(7, 10), p_w)[1], rq(49, 20))
    assert r_eq(r_vec_scale(rq(7, 10), p_w)[2], rq(14, 5))
    alphas = (rq(0), rq(1, 3), rq(1, 2), rq(2, 3), rq(1))
    chk_w = check_optimistic_stability(v_worked, cs_w, p_w, alphas)

    # Degenerate V = 0 case
    chk_z = check_optimistic_stability(v_zero, cs_w, (rq(0), rq(0), rq(0)), (rq(0), rq(1, 2), rq(1)))

    # Second 1-homogeneous game: v_sym1 with p = (1, 1, 1) and 3-coalition optimal CS
    p_s = (rq(1), rq(1), rq(1))
    assert r_eq(v_sym1(en), rq(3)) and r_eq(r_dot(p_s, en), rq(3))
    for c in pts:
        vc = v_sym1(c)
        assert r_le(vc, r_dot(p_s, c))
        for al in (rq(0), rq(1, 2), rq(1)):
            assert r_eq(v_sym1(r_vec_scale(al, c)), r_mul(al, vc))
    for idx_a in range(0, len(pts), 5):
        a = pts[idx_a]
        va = v_sym1(a)
        for idx_b in range(0, len(pts), 5):
            b = pts[idx_b]
            s = r_vec_add(a, b)
            if all(r_le(x, rq(1)) for x in s):
                assert r_ge(v_sym1(s), r_add(va, v_sym1(b)))
    cs_s = ((rq(1, 2), rq(1, 2), rq(1, 2)), (rq(1, 4), rq(1, 4), rq(1, 4)), (rq(1, 4), rq(1, 4), rq(1, 4)))
    chk_s = check_optimistic_stability(v_sym1, cs_s, p_s, (rq(0), rq(1, 2), rq(1)))

    # Non-superadditive v != v* game: v_k1(c) = max{min(c1,c2), min(c1,c3), min(c2,c3)}
    # with exact 1-homogeneous superadditive cover v_k1*(c) = min(c1+c2, c1+c3, c2+c3, (c1+c2+c3)/2).
    def v_k1(c):
        return r_max(r_max(r_min(c[0], c[1]), r_min(c[0], c[2])), r_min(c[1], c[2]))

    def v_k1_star(c):
        s12 = r_add(c[0], c[1])
        s13 = r_add(c[0], c[2])
        s23 = r_add(c[1], c[2])
        half = r_mul(rq(1, 2), r_add(s12, c[2]))
        return r_min(r_min(s12, s13), r_min(s23, half))

    # Confirm strict gap v_k1 < v_k1* at (1/2, 1/2, 1/2)
    half_pt = (rq(1, 2), rq(1, 2), rq(1, 2))
    assert r_eq(v_k1(half_pt), rq(1, 2)) and r_eq(v_k1_star(half_pt), rq(3, 4))
    assert r_lt(v_k1(half_pt), v_k1_star(half_pt))
    cs_k1 = ((rq(1, 2), rq(1, 2), rq(0)), (rq(1, 2), rq(0), rq(1, 2)), (rq(0), rq(1, 2), rq(1, 2)))
    chk_ns = check_optimistic_stability(
        v_k1, cs_k1, (rq(1, 2), rq(1, 2), rq(1, 2)), (rq(0), rq(1, 2), rq(1)), v_star_fn=v_k1_star
    )

    print(
        "SUITE1_THM1=PASS pts=%d sup=%d worked_stab=%d zero_stab=%d sym_stab=%d nonsup_stab=%d"
        % (len(pts), sup_checks, chk_w, chk_z, chk_s, chk_ns)
    )


# =============================================================================
# Suite 2: Theorem 2 (Refutation of Corollary 5.16 for k = 2)
# =============================================================================


def v_k2(c):
    m12 = r_min(c[0], c[1])
    m13 = r_min(c[0], c[2])
    m23 = r_min(c[1], c[2])
    return r_max(r_max(r_mul(m12, m12), r_mul(m13, m13)), r_mul(m23, m23))


def in_p(pt, c):
    a, b, d = pt
    return (
        r_ge(a, rq(0))
        and r_ge(b, rq(0))
        and r_ge(d, rq(0))
        and r_le(r_add(a, b), c[0])
        and r_le(r_add(a, d), c[1])
        and r_le(r_add(b, d), c[2])
    )


def f_k2_max_grid(c, denom):
    best = rq(0)
    for ia in range(denom + 1):
        a = rq(ia, denom)
        if r_gt(a, c[0]) or r_gt(a, c[1]):
            continue
        for ib in range(denom + 1):
            b = rq(ib, denom)
            if r_gt(r_add(a, b), c[0]) or r_gt(b, c[2]):
                continue
            for ic in range(denom + 1):
                d = rq(ic, denom)
                if in_p((a, b, d), c):
                    val = r_add(r_add(r_mul(a, a), r_mul(b, b)), r_mul(d, d))
                    if r_gt(val, best):
                        best = val
    return best


def suite2_thm2():
    # Validity & 2-homogeneity of v_k2
    assert r_eq(v_k2((rq(0), rq(0), rq(0))), rq(0))
    grid = [rq(k, 4) for k in range(5)]
    pts = [(a, b, c) for a in grid for b in grid for c in grid]
    for c in pts:
        vc = v_k2(c)
        assert r_ge(vc, rq(0))
        for al in (rq(0), rq(1, 3), rq(1, 2), rq(2, 3), rq(1)):
            lhs = v_k2(r_vec_scale(al, c))
            rhs = r_mul(r_mul(al, al), vc)
            assert r_eq(lhs, rhs)
    # Monotonicity along coordinate steps
    for a in range(4):
        for b in range(5):
            for c in range(5):
                c1 = (rq(a, 4), rq(b, 4), rq(c, 4))
                c2 = (rq(a + 1, 4), rq(b, 4), rq(c, 4))
                assert r_le(v_k2(c1), v_k2(c2))

    # Exact 5 extreme points of P(1, 1, 1)
    en = (rq(1), rq(1), rq(1))
    verts = (
        ((rq(0), rq(0), rq(0)), rq(0)),
        ((rq(1), rq(0), rq(0)), rq(1)),
        ((rq(0), rq(1), rq(0)), rq(1)),
        ((rq(0), rq(0), rq(1)), rq(1)),
        ((rq(1, 2), rq(1, 2), rq(1, 2)), rq(3, 4)),
    )
    for vt, exp in verts:
        assert in_p(vt, en)
        val = r_add(r_add(r_mul(vt[0], vt[0]), r_mul(vt[1], vt[1])), r_mul(vt[2], vt[2]))
        assert r_eq(val, exp)
    # Check algebraic upper bound 1 - (1 - A)(3A - 1) <= 1 for A in [1/2, 1]
    for k in range(0, 21):
        a = r_add(rq(1, 2), rq(k, 40))
        lhs = r_add(r_mul(a, a), r_mul(rq(2), r_mul(r_sub(rq(1), a), r_sub(rq(1), a))))
        rhs = r_sub(rq(1), r_mul(r_sub(rq(1), a), r_sub(r_mul(rq(3), a), rq(1))))
        assert r_eq(lhs, rhs) and r_le(lhs, rq(1))
    # Exhaustive check of P(1,1,1) on denominator-12 lattice
    v123 = f_k2_max_grid(en, 12)
    assert r_eq(v123, rq(1))
    # Two-player exact values and 2-homogeneity: f(1/2, 1/2, 1/2) = 1/4 = (1/2)^2 * f(1, 1, 1)
    pair_vals = []
    for c_pair in ((rq(1), rq(1), rq(0)), (rq(1), rq(0), rq(1)), (rq(0), rq(1), rq(1))):
        assert r_eq(v_k2(c_pair), rq(1))
        pv = f_k2_max_grid(c_pair, 6)
        assert r_eq(pv, rq(1))
        pair_vals.append(pv)
    v12, v13, v23 = pair_vals
    assert r_eq(f_k2_max_grid((rq(1, 2), rq(1, 2), rq(1, 2)), 12), rq(1, 4))
    assert r_eq(v_k2((rq(1, 2), rq(1, 2), rq(1, 2))), rq(1, 4))
    # Check 3-way split of (1,1,1) into (1/2,1/2,0),(1/2,0,1/2),(0,1/2,1/2) gives 3/4 < 1
    split_val = r_add(
        r_add(v_k2((rq(1, 2), rq(1, 2), rq(0))), v_k2((rq(1, 2), rq(0), rq(1, 2)))),
        v_k2((rq(0), rq(1, 2), rq(1, 2))),
    )
    assert r_eq(split_val, rq(3, 4)) and r_lt(split_val, v123)
    # Empty conservative core inequality computed from f_k2_max_grid outputs:
    # 2*(p1+p2+p3) >= v*(1,1,0) + v*(1,0,1) + v*(0,1,1) = 3 > 2*v*(1,1,1) = 2
    pair_sum = r_add(r_add(v12, v13), v23)
    assert r_gt(pair_sum, r_mul(rq(2), v123))
    # Direct violation of Eqs. (14)-(15) in Corollary 5.16 proof
    d1 = rq(1, 2)
    d2 = rq(1, 2)
    d3 = rq(1, 2)
    assert r_eq(r_add(d1, d2), rq(1))
    assert r_eq(r_add(d1, d3), rq(1))
    assert r_eq(r_add(d2, d3), rq(1))
    w_sum = r_vec_add(
        r_vec_add(r_vec_scale(d1, (rq(1), rq(1), rq(0))), r_vec_scale(d2, (rq(1), rq(0), rq(1)))),
        r_vec_scale(d3, (rq(0), rq(1), rq(1))),
    )
    assert w_sum == en
    lhs_15 = r_add(r_add(r_mul(d1, v12), r_mul(d2, v13)), r_mul(d3, v23))
    assert r_eq(lhs_15, rq(3, 2)) and r_gt(lhs_15, v123)

    # Exact verification of all 5 extreme points of P(1,1,1) via all C(6,3)=20 constraint triples
    planes = (
        ((rq(1), rq(0), rq(0)), rq(0)),  # A = 0
        ((rq(0), rq(1), rq(0)), rq(0)),  # B = 0
        ((rq(0), rq(0), rq(1)), rq(0)),  # C = 0
        ((rq(1), rq(1), rq(0)), rq(1)),  # A + B = 1
        ((rq(1), rq(0), rq(1)), rq(1)),  # A + C = 1
        ((rq(0), rq(1), rq(1)), rq(1)),  # B + C = 1
    )

    def det3(m):
        return r_add(
            r_sub(
                r_mul(m[0][0], r_sub(r_mul(m[1][1], m[2][2]), r_mul(m[1][2], m[2][1]))),
                r_mul(m[0][1], r_sub(r_mul(m[1][0], m[2][2]), r_mul(m[1][2], m[2][0]))),
            ),
            r_mul(m[0][2], r_sub(r_mul(m[1][0], m[2][1]), r_mul(m[1][1], m[2][0]))),
        )

    found_verts = set()
    for i in range(6):
        for j in range(i + 1, 6):
            for l_i in range(j + 1, 6):
                mat = (planes[i][0], planes[j][0], planes[l_i][0])
                rhs = (planes[i][1], planes[j][1], planes[l_i][1])
                dt = det3(mat)
                if r_eq(dt, rq(0)):
                    continue
                sol = []
                for col in range(3):
                    cm = tuple(
                        tuple(rhs[r_i] if c_i == col else mat[r_i][c_i] for c_i in range(3))
                        for r_i in range(3)
                    )
                    d_c = det3(cm)
                    sol.append(rq(d_c[0] * dt[1], d_c[1] * dt[0]))
                pt = tuple(sol)
                if in_p(pt, en):
                    found_verts.add(pt)
    expected_verts = {vt for vt, _ in verts}
    assert found_verts == expected_verts, found_verts
    # Also check integer k = 3 and k = 4: 3 * 2^{-k} < 1 < 3/2 and v_k*(1,1,0)=1
    for k_exp in (2, 3, 4):
        pow2 = 1
        for _ in range(k_exp):
            pow2 = pow2 * 2
        val_half = rq(3, pow2)
        assert r_lt(val_half, rq(1)) and r_lt(r_max(rq(1), val_half), rq(3, 2))
    print("SUITE2_THM2=PASS hom2_pts=%d verts=5 p111_max=1 p_half_max=1/4 r_bal=3/2>1" % len(pts))


def suite3_neg_controls():
    # NC1: Eq. (15) points the wrong way for k=2, delta=1/2 on v_k2
    d = rq(1, 2)
    en = (rq(1), rq(1), rq(1))
    lhs_nc1 = r_mul(d, v_k2(en))
    rhs_nc1 = v_k2(r_vec_scale(d, en))
    assert r_eq(lhs_nc1, rq(1, 2)) and r_eq(rhs_nc1, rq(1, 4)) and r_gt(lhs_nc1, rhs_nc1)

    # NC2: Concrete k=1/2-homogeneous function v_half(c) = sqrt(min(c1,c2,c3))
    # (tested via exact rational v_half_sq(c) = min(c1,c2,c3)):
    # 1/2-homogeneity gives v_half(alpha*c)^2 = alpha * v_half(c)^2; splitting e^N into
    # m equal shares e^N/m forces (sum v_half(e^N/m))^2 = m^2 * (1/m) = m > 1 = v_half(e^N)^2.
    def v_half_sq(c):
        return r_min(r_min(c[0], c[1]), c[2])

    for al in (rq(0), rq(1, 4), rq(1, 2), rq(1)):
        assert r_eq(v_half_sq(r_vec_scale(al, en)), r_mul(al, v_half_sq(en)))
    m_nc2 = 4
    share_c = r_vec_scale(rq(1, m_nc2), en)
    sum_shares_sq = r_mul(rq(m_nc2 * m_nc2), v_half_sq(share_c))
    assert r_eq(sum_shares_sq, rq(m_nc2)) and r_gt(sum_shares_sq, v_half_sq(en))

    # NC3: k=1 analogue v_k1(c) = max{min(c1,c2), min(c1,c3), min(c2,c3)} IS conservative-core nonempty
    def v_k1(c):
        return r_max(r_max(r_min(c[0], c[1]), r_min(c[0], c[2])), r_min(c[1], c[2]))

    def v_k1_star_grid(c, denom):
        best = rq(0)
        for ia in range(denom + 1):
            a = rq(ia, denom)
            if r_gt(a, c[0]) or r_gt(a, c[1]):
                continue
            for ib in range(denom + 1):
                b = rq(ib, denom)
                if r_gt(r_add(a, b), c[0]) or r_gt(b, c[2]):
                    continue
                for ic in range(denom + 1):
                    d_v = rq(ic, denom)
                    if in_p((a, b, d_v), c):
                        val = r_add(r_add(a, b), d_v)
                        if r_gt(val, best):
                            best = val
        return best

    cs_k1 = ((rq(1, 2), rq(1, 2), rq(0)), (rq(1, 2), rq(0), rq(1, 2)), (rq(0), rq(1, 2), rq(1, 2)))
    w_k1 = tuple(rq(0) for _ in range(3))
    for c in cs_k1:
        w_k1 = r_vec_add(w_k1, c)
    assert w_k1 == en
    v_tot = sum_vec(tuple(v_k1(c) for c in cs_k1))
    assert r_eq(v_tot, rq(3, 2)) and r_eq(v_tot, v_k1_star_grid(en, 4))
    p_k1 = (rq(1, 2), rq(1, 2), rq(1, 2))
    assert r_eq(sum_vec(p_k1), v_tot)
    for c in cs_k1:
        assert r_eq(r_dot(p_k1, c), v_k1(c))
    # Check conservative-core inequality p^S >= v_k1*(e^S) on all 8 subsets S subset N
    for s_mask in range(8):
        e_s = tuple(rq(1) if (s_mask >> i) & 1 else rq(0) for i in range(3))
        assert r_ge(r_dot(p_k1, e_s), v_k1_star_grid(e_s, 4))

    # NC4: Exhaustive simplex-grid check + Farkas dual certificate showing no p >= 0
    # satisfies p.e^N = 1 and p.c >= v_k2*(c) on all three two-player coalitions.
    pair_vecs = ((rq(1), rq(1), rq(0)), (rq(1), rq(0), rq(1)), (rq(0), rq(1), rq(1)))
    pair_rhs = tuple(f_k2_max_grid(pv, 6) for pv in pair_vecs)
    denom_p = 24
    simplex_pts = 0
    for i in range(denom_p + 1):
        for j in range(denom_p + 1 - i):
            k = denom_p - i - j
            p = (rq(i, denom_p), rq(j, denom_p), rq(k, denom_p))
            assert not all(r_ge(r_dot(p, pv), pr) for pv, pr in zip(pair_vecs, pair_rhs))
            simplex_pts += 1
    # Exact Farkas certificate y = (1/2, 1/2, 1/2): A^T y = (1, 1, 1), b^T y = 3/2 > v_k2*(1,1,1) = 1
    y_f = (rq(1, 2), rq(1, 2), rq(1, 2))
    for coord in range(3):
        lhs_coord = sum_vec(tuple(r_mul(y_f[t], pair_vecs[t][coord]) for t in range(3)))
        assert r_eq(lhs_coord, rq(1))
    assert r_gt(r_dot(y_f, pair_rhs), f_k2_max_grid(en, 12))

    print(
        "SUITE3_NEG=PASS nc1_eq15_flip=OK nc2_k_lt_1=OK nc3_k1_nonempty=3/2 nc4_no_supergrad=%d"
        % simplex_pts
    )


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_thm1()
    suite2_thm2()
    suite3_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
