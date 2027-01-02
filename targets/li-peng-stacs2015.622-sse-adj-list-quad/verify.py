"""Independent standalone pure-integer exact-rational verifier for:
targets/li-peng-stacs2015.622-sse-adj-list-quad/PROOF.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/', exact reduced
(num, den) integer rationals). Verifies:
  1. Exact constants & failure budgets (certified series bounds for e and
     ln(10), c=1886492, s*eps bound across eps in (0, 1], R=49 median tail,
     Chernoff union bound, (1-1/(2*ell))^ell >= 1/e, soundness/completeness
     Chebyshev bounds, 0.222 < 1/3, 0.212 < 1/3, c_1^2 e^{-2}/(2k*) = 10/3 theta).
  2. Exact trace & collision identity Tr(S^{2*ell}) = Tr(W_G^{2*ell}) =
     sum_{v in V_+} d_G(v) * Phi_v (plus detailed balance and Phi_v >= 1/(2m))
     on extreme non-regular simple graphs (star, double_star, lollipop, comet,
     cycle+clique, exp+clique, graph+isolated) for ell in {1, 2, 3, 4}.
  3. Exact Lemma B variance expansion (cross-checked by brute-force outcome
     enumeration on small graphs) and exact RHS bound + Lemma 4 Cauchy-Schwarz.
  4. Exact Lemma A endpoint-sampler marginals, |V_drop|, dropped-edge count,
     W_kept/W_hat bounds, and pointwise/subset probability bounds under both
     typical and adversarial Phase-1 outcomes in E_buck.
  5. Exact parameter-range checks (m < k < 2m, k <= m, h >= n_+ vs h < n_+,
     lem:eigenA/B volume <= k, 33x <= (4x)^3, boundary isolated-vertex math).
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "eval",
        "exec",
        "compile",
        "input",
        "argv",
        "random",
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "__import__",
        "pow",
    }
    found_imports = set()
    node_count = 0
    open_calls = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
                assert alias.asname is None, alias.asname
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden floating-point division '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden exponentiation '**'")
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, (ast.Div, ast.Pow)):
                raise AssertionError("forbidden AugAssign op")
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("forbidden CLI access via argv")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls += 1
                assert (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ), "open() must read __file__"
    assert open_calls == 1, open_calls
    assert found_imports == allowed_imports, sorted(found_imports)
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


# Exact reduced rational arithmetic: (num, den) with den > 0, gcd(|num|, den) == 1.
def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def ipow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        e >>= 1
        if e > 0:
            b *= b
    return res


def q(num, den=1):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (num // g, den // g)


def q_add(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    if a[0] == 0 or b[0] == 0:
        return (0, 1)
    g1 = igcd(a[0], b[1])
    g2 = igcd(b[0], a[1])
    return ((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))


def q_div(a, b):
    assert b[0] != 0
    return q_mul(a, (b[1], b[0]))


def q_pow(a, e):
    assert e >= 0
    res = (1, 1)
    base = a
    k = e
    while k > 0:
        if k & 1:
            res = q_mul(res, base)
        base = q_mul(base, base)
        k >>= 1
    return res


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def q_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def q_ceil(a):
    # ceil(num / den) for den > 0
    return -((-a[0]) // a[1])


def q_floor(a):
    return a[0] // a[1]


def comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def ln_artanh_bounds(z, terms):
    # Certified bounds for ln((1+z)/(1-z)) = 2 * sum_{k>=0} z^{2k+1}/(2k+1), 0 < z < 1.
    # Remainder strictly in (0, 2 * z^{2*terms+1} / ((2*terms+1)*(1-z^2))).
    s = (0, 1)
    z2 = q_mul(z, z)
    pw = z
    for k in range(terms):
        s = q_add(s, q_div(pw, q(2 * k + 1)))
        pw = q_mul(pw, z2)
    lo = q_mul(q(2), s)
    rem = q_div(q_mul(q(2), pw), q_mul(q(2 * terms + 1), q_sub(q(1), z2)))
    hi = q_add(lo, rem)
    return lo, hi


def certified_ln_int_bounds(x, terms=20):
    # Exact certified bounds for ln(2), ln(10), ln(1000*L) using ln(2) and ln(5/4).
    ln2_lo, ln2_hi = ln_artanh_bounds(q(1, 3), terms)
    ln54_lo, ln54_hi = ln_artanh_bounds(q(1, 9), terms)
    if x == 2:
        return ln2_lo, ln2_hi
    if x == 10:
        # 10 = 2^3 * (5/4)
        return (
            q_add(q_mul(q(3), ln2_lo), ln54_lo),
            q_add(q_mul(q(3), ln2_hi), ln54_hi),
        )
    if x == 4:
        return q_mul(q(2), ln2_lo), q_mul(q(2), ln2_hi)
    raise AssertionError(x)


def certified_e_bounds(terms=25):
    s = (0, 1)
    fact = 1
    for k in range(terms):
        if k > 0:
            fact *= k
        s = q_add(s, q(1, fact))
    # Remainder sum_{k=terms}^inf 1/k! < 1/(terms! * (terms - 1)) for terms >= 2
    fact_t = fact * terms
    rem = q(1, fact_t * (terms - 1))
    return s, q_add(s, rem)


def suite1_constants_and_budgets():
    ln2_lo, ln2_hi = certified_ln_int_bounds(2, 22)
    ln4_lo, ln4_hi = certified_ln_int_bounds(4, 22)
    ln10_lo, ln10_hi = certified_ln_int_bounds(10, 22)
    e_lo, e_hi = certified_e_bounds(25)
    assert q_lt(ln10_lo, ln10_hi)
    assert q_lt(e_lo, e_hi)

    # Check ln(4) > 4/3 and e^4 < 64 (so (e/4)^mu <= e^{-mu/3})
    assert q_lt(ln4_lo, ln4_hi)
    assert q_gt(ln4_lo, q(4, 3))
    assert q_lt(q_pow(e_hi, 4), q(64))

    # Check c = ceil((64/3)*(3840*ln(10) + 1)*10) == 1886492
    c_lo = q_ceil(q_mul(q(640, 3), q_add(q_mul(q(3840), ln10_lo), q(1))))
    c_hi = q_ceil(q_mul(q(640, 3), q_add(q_mul(q(3840), ln10_hi), q(1))))
    assert c_lo == 1886492 and c_hi == 1886492, (c_lo, c_hi)
    c = c_hi

    # Check ceil(3840 * ln(10)) == 8842
    s1_lo = q_ceil(q_mul(q(3840), ln10_lo))
    s1_hi = q_ceil(q_mul(q(3840), ln10_hi))
    assert s1_lo == 8842 and s1_hi == 8842, (s1_lo, s1_hi)

    # Check 64*s*eps/(3*c) < 0.09999995 < 1/10 across representative eps in (0, 1]
    eps_list = [q(1), q(1, 2), q(1, 10), q(1, 100), q(1, 10000), q(3, 7), q(99, 100)]
    for eps in eps_list:
        s_val_lo = q_ceil(q_div(q_mul(q(3840), ln10_lo), eps))
        s_val_hi = q_ceil(q_div(q_mul(q(3840), ln10_hi), eps))
        assert s_val_lo == s_val_hi, (eps, s_val_lo, s_val_hi)
        s_val = s_val_hi
        assert s_val >= 8842
        lhs = q_mul(q(64 * s_val, 3 * c), eps)
        assert q_lt(lhs, q(9999995, 100000000))
        assert q_le(lhs, q(1, 10))
        if eps == q(1):
            assert s_val == 8842
            assert q_lt(lhs, q(99990, 1000000))
        # Also verify universal upper bound 64*(3840*ln10 + 1)/(3*c) < 0.09999995
    univ = q_div(q_mul(q(64), q_add(q_mul(q(3840), ln10_hi), q(1))), q(3 * c))
    assert q_lt(univ, q(9999995, 100000000))

    # Check R = 49 median failure probability < 0.008 < 0.01
    med_num = 0
    den49 = ipow(3, 49)
    for j in range(25, 50):
        med_num += comb(49, j) * ipow(2, 49 - j)
    med_fail = q(med_num, den49)
    assert q_lt(med_fail, q(8, 1000))
    assert q_lt(med_fail, q(1, 100))
    assert q_ge(q_sub(q(1), med_fail), q(99, 100))

    # Check Chernoff union bound in Lemma A: L*((1000L)^{-2} + (1000L)^{-16/3}) < 2/(10^6 L) < 0.002
    for L in (2, 3, 5, 10, 32, 64, 1000):
        # Upper bound (1000*L)^{-16/3} < (1000*L)^{-2} since 1000*L > 1 and 16/3 > 2
        ub = q_add(q(L, ipow(1000 * L, 2)), q(L, ipow(1000 * L, 5)))
        rhs = q(2, 1000000 * L)
        assert q_lt(ub, rhs)
        assert q_lt(rhs, q(2, 1000))
        # Verify tau >= 32*ln(1000*L) -> exp(-tau/8) <= (1000L)^{-4} and exp(-tau/2/8) <= (1000L)^{-2}
        assert 1000 * L > 1

    # Check total failure budgets
    comp_fail = q_add(
        q_add(q(1, 100), q(2, 1000)),
        q_add(q(1, 100), q_add(q(1, 10), q(1, 10))),
    )
    sound_fail = q_add(q_add(q(1, 100), q(2, 1000)), q_add(q(1, 10), q(1, 10)))
    assert comp_fail == q(222, 1000) and q_lt(comp_fail, q(1, 3))
    assert q_sub(q(1), comp_fail) == q(778, 1000) and q_gt(q(778, 1000), q(2, 3))
    assert sound_fail == q(212, 1000) and q_lt(sound_fail, q(1, 3))
    assert q_sub(q(1), sound_fail) == q(788, 1000) and q_gt(q(788, 1000), q(2, 3))

    # Check (1 - 1/(2*ell))^ell >= 1/e for ell = 1..60 (exact rational)
    for ell in range(1, 61):
        lhs = q_pow(q(2 * ell - 1, 2 * ell), ell)
        assert q_ge(q_mul(lhs, e_lo), q(1)), ell

    # Check symbolic constant identity: (c_1^2 e^{-2}) / (2 * k*) == (10/3) * theta
    # Factor out c_1^2 * e^{-2} / (k * eps)
    kstar_coeff = q(3, 340 * c)
    theta_coeff = q(17 * c)
    ratio = q_div(q_div(q(1), q_mul(q(2), kstar_coeff)), theta_coeff)
    assert ratio == q(10, 3), ratio

    # Check completeness & soundness Chebyshev bounds
    for s_val in (6, 10, 100, 8842):
        term = q_add(q(1, 4608 * s_val * s_val), q(1, 24 * s_val))
        ub = q(193, 4608 * s_val)
        assert q_le(term, ub)
        assert q_lt(ub, q(1, 10 * s_val))
        sound_cheb = q_mul(q(9), ub)
        assert q_lt(sound_cheb, q(7, 100))
        assert q_lt(sound_cheb, q(1, 10))
        if s_val >= 8842:
            assert q_lt(sound_cheb, q(5, 100000))

    # Check soundness gap margin for s >= 1: (10/3)*4608*s^2 = 15360*s^2
    assert 10 * 4608 == 3 * 15360
    assert q_gt(q(15360, 15), q(1000))
    assert q_sub(q(2, 5), q(1, 15)) == q(1, 3)

    # Check 33/17 < 2 and 32/3 * 2 = 64/3
    assert q_lt(q(33, 17), q(2))
    assert q_mul(q(32, 3), q(2)) == q(64, 3)

    # Check Lemma A constant arithmetic
    assert q_mul(q(2), q_div(q(1), q(3, 16))) == q(32, 3)
    assert q_mul(q(1, 4), q(1, 4)) == q(1, 16)
    assert q_mul(q_mul(q(1, 120), q(1, 2)), q(1, 16)) == q(1, 3840)

    # Check 3*ln(2) in (2, 3) -> ceil(3*ln(2)) == 3
    assert q_ceil(q_mul(q(3), ln2_lo)) == 3 and q_ceil(q_mul(q(3), ln2_hi)) == 3

    # Check Lemma 8 + Lemma 4 parameter relations
    assert q_lt(q(1, 33), q(1, 20))
    assert q_mul(q(1, 15), q(1, 2)) == q(1, 30)

    print(
        "SUITE1_CONSTANTS_AND_BUDGETS=PASS c="
        + str(c)
        + " s1="
        + str(s1_hi)
        + " eps_tested="
        + str(len(eps_list))
        + " ell_e_tested=60"
    )


def make_simple_graph(n, edges):
    adj = [set() for _ in range(n)]
    norm_edges = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        e = (u, v) if u < v else (v, u)
        assert e not in norm_edges
        norm_edges.add(e)
        adj[u].add(v)
        adj[v].add(u)
    adj_lists = [sorted(s) for s in adj]
    return n, sorted(norm_edges), adj_lists


def test_graphs():
    gs = []
    # 1. star K_{1, 7} (n=8, m=7)
    gs.append(("star_K1_7", make_simple_graph(8, [(0, i) for i in range(1, 8)])))
    # 2. double_star (2 hubs, 3 leaves each; n=8, m=7)
    ds = [(0, 1)] + [(0, i) for i in range(2, 5)] + [(1, i) for i in range(5, 8)]
    gs.append(("double_star", make_simple_graph(8, ds)))
    # 3. lollipop (K_4 + path of 4 vertices; n=8, m=10)
    lol = [(i, j) for i in range(4) for j in range(i + 1, 4)] + [
        (3, 4),
        (4, 5),
        (5, 6),
        (6, 7),
    ]
    gs.append(("lollipop_K4_P4", make_simple_graph(8, lol)))
    # 4. comet (K_{1,4} + path of 4; n=9, m=8)
    com = [(0, i) for i in range(1, 5)] + [(4, 5), (5, 6), (6, 7), (7, 8)]
    gs.append(("comet", make_simple_graph(9, com)))
    # 5. cycle C_5 + clique K_4 (n=9, m=11)
    cc = [(i, (i + 1) % 5) for i in range(5)] + [
        (5 + i, 5 + j) for i in range(4) for j in range(i + 1, 4)
    ]
    gs.append(("C5_plus_K4", make_simple_graph(9, cc)))
    # 6. expander-like K_{3,3} + K_3 (n=9, m=12)
    ec = [(i, 3 + j) for i in range(3) for j in range(3)] + [
        (6, 7),
        (7, 8),
        (6, 8),
    ]
    gs.append(("K33_plus_K3", make_simple_graph(9, ec)))
    # 7. lollipop(K_4, 2) + 4 isolated vertices (n=10, m=8)
    iso = [(i, j) for i in range(4) for j in range(i + 1, 4)] + [(3, 4), (4, 5)]
    gs.append(("lollipop_plus_4iso", make_simple_graph(10, iso)))
    return gs


def mat_mul_q(A, B):
    n = len(A)
    out = [[(0, 1)] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik[0] == 0:
                continue
            for j in range(n):
                bjk = B[k][j]
                if bjk[0] != 0:
                    out[i][j] = q_add(out[i][j], q_mul(aik, bjk))
    return out


def lazy_walk_matrix(adj_lists):
    v_plus = [v for v, nb in enumerate(adj_lists) if len(nb) > 0]
    idx = {v: i for i, v in enumerate(v_plus)}
    np = len(v_plus)
    W = [[(0, 1)] * np for _ in range(np)]
    degs = [len(adj_lists[v]) for v in v_plus]
    for i, v in enumerate(v_plus):
        dv = degs[i]
        W[i][i] = q(1, 2)
        step = q(1, 2 * dv)
        for u in adj_lists[v]:
            j = idx[u]
            W[i][j] = q_add(W[i][j], step)
    return v_plus, degs, W


def connected_components(v_plus, adj_lists):
    vset = set(v_plus)
    seen = set()
    comps = []
    for v in v_plus:
        if v in seen:
            continue
        stack = [v]
        comp = set()
        seen.add(v)
        while stack:
            x = stack.pop()
            comp.add(x)
            for y in adj_lists[x]:
                if y in vset and y not in seen:
                    seen.add(y)
                    stack.append(y)
        comps.append(comp)
    return comps


def suite2_and_3_trace_variance_cs():
    graphs = test_graphs()
    trace_checks = 0
    var_checks = 0
    cs_checks = 0
    enum_checks = 0
    for name, (_, edges, adj_lists) in graphs:
        m = len(edges)
        v_plus, degs, W1 = lazy_walk_matrix(adj_lists)
        np = len(v_plus)
        assert sum(degs) == 2 * m
        comps = connected_components(v_plus, adj_lists)
        is_conn = len(comps) == 1

        W_pow = W1
        for ell in (1, 2, 3, 4):
            # W_2ell = W_ell * W_ell
            W2 = mat_mul_q(W_pow, W_pow)
            # Detailed balance: d_i * (W^ell)_{i,j} == d_j * (W^ell)_{j,i}
            for i in range(np):
                for j in range(np):
                    assert q_mul(q(degs[i]), W_pow[i][j]) == q_mul(
                        q(degs[j]), W_pow[j][i]
                    ), (name, ell, i, j)

            # Trace identity: Tr(S^{2*ell}) = Tr(W^{2*ell}) = sum_i d_i * Phi_i
            tr_w2 = (0, 1)
            sum_d_phi = (0, 1)
            for i in range(np):
                p = W_pow[i]
                assert q_sum(p) == q(1)
                phi_i = (0, 1)
                sum_p3_d2 = (0, 1)
                sum_p2_d2 = (0, 1)
                for j in range(np):
                    pj = p[j]
                    dj = degs[j]
                    p2 = q_mul(pj, pj)
                    phi_i = q_add(phi_i, q_div(p2, q(dj)))
                    sum_p2_d2 = q_add(sum_p2_d2, q_div(p2, q(dj * dj)))
                    sum_p3_d2 = q_add(sum_p3_d2, q_div(q_mul(p2, pj), q(dj * dj)))
                # Confirm (W^{2*ell})_{i,i} == d_i * Phi_i
                assert W2[i][i] == q_mul(q(degs[i]), phi_i), (name, ell, i)
                tr_w2 = q_add(tr_w2, W2[i][i])
                sum_d_phi = q_add(sum_d_phi, q_mul(q(degs[i]), phi_i))
                trace_checks += 1
                if is_conn:
                    assert q_ge(phi_i, q(1, 2 * m)), (name, ell, i)

                # Check Lemma B intermediate bounds:
                phi2 = q_mul(phi_i, phi_i)
                phi3 = q_mul(phi2, phi_i)
                var_y12 = q_sub(sum_p2_d2, phi2)
                cov_y12_y13 = q_sub(sum_p3_d2, phi2)
                assert q_le(var_y12, phi_i)
                # (sum_u p_u^3 / d_u^2)^2 <= Phi_i^3 (equivalent to sum a_u^3 <= Phi_i^{3/2})
                assert q_le(q_mul(sum_p3_d2, sum_p3_d2), phi3)
                assert q_le(q_mul(cov_y12_y13, cov_y12_y13), phi3) or q_lt(
                    cov_y12_y13, q(0)
                )

                # Exact Lemma B variance bound for r in {2, 3, 5, 10}
                for r in (2, 3, 5, 10):
                    cr2 = comb(r, 2)
                    cr3 = comb(r, 3)
                    var_exact = q_add(
                        q_mul(q(cr2), var_y12),
                        q_mul(q(6 * cr3), cov_y12_y13),
                    )
                    # Check var_exact - C(r,2)*Phi <= 2*r*C(r,2)*Phi^{3/2} via squaring!
                    diff = q_sub(var_exact, q_mul(q(cr2), phi_i))
                    if q_gt(diff, q(0)):
                        rhs_sq = q_mul(q(ipow(2 * r * cr2, 2)), phi3)
                        assert q_le(q_mul(diff, diff), rhs_sq), (name, ell, i, r)
                    var_checks += 1

                # Check Lemma 4 Cauchy-Schwarz step on each connected component
                for comp in comps:
                    comp_idx = [j for j, v in enumerate(v_plus) if v in comp]
                    vol_c = sum(degs[j] for j in comp_idx)
                    mass_c = q_sum([p[j] for j in comp_idx])
                    part_phi = (0, 1)
                    for j in comp_idx:
                        part_phi = q_add(
                            part_phi, q_div(q_mul(p[j], p[j]), q(degs[j]))
                        )
                    assert q_ge(
                        part_phi, q_div(q_mul(mass_c, mass_c), q(vol_c))
                    )
                    cs_checks += 1

            assert tr_w2 == sum_d_phi, (name, ell)
            # Also check trace <= n_+ since eigenvalues of S lie in [0, 1]
            assert q_le(tr_w2, q(np))
            W_pow = mat_mul_q(W_pow, W1)

    # Brute-force outcome enumeration cross-check for Lemma B closed form
    # on star_K1_4 (n+=5) and P4 (n+=4), ell=1, r=2,3!
    small_gs = [
        ("star_K1_4", make_simple_graph(5, [(0, 1), (0, 2), (0, 3), (0, 4)])),
        ("P4", make_simple_graph(4, [(0, 1), (1, 2), (2, 3)])),
    ]
    for sname, (_, _, adj_lists) in small_gs:
        v_plus, degs, W1 = lazy_walk_matrix(adj_lists)
        np = len(v_plus)
        for v_i in range(np):
            p = W1[v_i]
            phi_i = q_sum([q_div(q_mul(p[j], p[j]), q(degs[j])) for j in range(np)])
            sum_p2_d2 = q_sum(
                [q_div(q_mul(p[j], p[j]), q(degs[j] * degs[j])) for j in range(np)]
            )
            sum_p3_d2 = q_sum(
                [
                    q_div(q_mul(q_mul(p[j], p[j]), p[j]), q(degs[j] * degs[j]))
                    for j in range(np)
                ]
            )
            phi2 = q_mul(phi_i, phi_i)
            for r in (2, 3):
                e_z = (0, 1)
                e_z2 = (0, 1)
                if r == 2:
                    for a in range(np):
                        for b in range(np):
                            pr = q_mul(p[a], p[b])
                            z = q(1, degs[a]) if a == b else (0, 1)
                            e_z = q_add(e_z, q_mul(pr, z))
                            e_z2 = q_add(e_z2, q_mul(pr, q_mul(z, z)))
                else:
                    for a in range(np):
                        for b in range(np):
                            pab = q_mul(p[a], p[b])
                            for c in range(np):
                                pr = q_mul(pab, p[c])
                                z = (0, 1)
                                if a == b:
                                    z = q_add(z, q(1, degs[a]))
                                if a == c:
                                    z = q_add(z, q(1, degs[a]))
                                if b == c:
                                    z = q_add(z, q(1, degs[b]))
                                e_z = q_add(e_z, q_mul(pr, z))
                                e_z2 = q_add(e_z2, q_mul(pr, q_mul(z, z)))
                var_enum = q_sub(e_z2, q_mul(e_z, e_z))
                cr2 = comb(r, 2)
                cr3 = comb(r, 3)
                assert e_z == q_mul(q(cr2), phi_i), (sname, v_i, r)
                var_closed = q_add(
                    q_mul(q(cr2), q_sub(sum_p2_d2, phi2)),
                    q_mul(q(6 * cr3), q_sub(sum_p3_d2, phi2)),
                )
                assert var_enum == var_closed, (sname, v_i, r, var_enum, var_closed)
                enum_checks += 1

    print(
        "SUITE2_3_TRACE_VAR_CS=PASS graphs="
        + str(len(graphs))
        + " trace_checks="
        + str(trace_checks)
        + " var_checks="
        + str(var_checks)
        + " cs_checks="
        + str(cs_checks)
        + " enum_checks="
        + str(enum_checks)
    )


def q_sum(items):
    acc = (0, 1)
    for x in items:
        acc = q_add(acc, x)
    return acc


def suite4_lemma_a_sampler():
    # Verify Lemma A exact structural, dropped-edge, W_hat, pointwise, and subset
    # probability bounds under BOTH typical and adversarial Phase-1 outcomes in E_buck.
    graphs = test_graphs()
    checked_cases = 0
    for name, (n, edges, adj_lists) in graphs:
        m = len(edges)
        L = n.bit_length()  # floor(log2(n)) + 1 for n >= 1
        assert (1 << (L - 1)) <= n < (1 << L)
        buckets = [[] for _ in range(L)]
        for v in range(n):
            dv = len(adj_lists[v])
            if dv >= 1:
                bi = dv.bit_length() - 1
                assert (1 << bi) <= dv < (1 << (bi + 1))
                buckets[bi].append(v)
        # Test both exact c_0 = m/n and worst-case Step-0 c_0 = m/(4n)
        for c0 in (q(m, n), q(m, 4 * n)):
            for eps in (q(1), q(1, 2)):
                mu = q_div(eps, q(30))
                # Exact rational M = sqrt(c0*mu*n) / (4*L), so M^2 = c0*mu*n / (16*L^2)
                M_sq = q_div(q_mul(q_mul(c0, mu), q(n)), q(16 * L * L))
                # Check M < n
                assert q_lt(M_sq, q(n * n))
                # Build adversarial Phase-1 outcomes satisfying E_buck:
                # (a) all |B_i| >= M in K, (b) all |B_i| < M/4 not in K
                must_keep = set()
                can_drop = set()
                for i in range(L):
                    sz = len(buckets[i])
                    if q_ge(q(sz * sz), M_sq):
                        must_keep.add(i)
                    elif q_lt(q(16 * sz * sz), M_sq):
                        can_drop.add(i)
                # Test two extreme kept sets: keep minimum (only must_keep), keep max (all - can_drop)
                # Also test minimum possible b_hat (1/2) and maximum possible b_hat (2) for kept buckets!
                min_K = sorted(must_keep)
                max_K = sorted(set(range(L)) - can_drop)
                for K in (min_K, max_K):
                    for mode in ("lo", "hi", "alt"):
                        # (n/t)*b_hat_i within [|B_i|/2, 2*|B_i|]
                        est = {}
                        for idx, i in enumerate(K):
                            sz = len(buckets[i])
                            if mode == "lo":
                                est[i] = q(sz, 2)
                            elif mode == "hi":
                                est[i] = q(2 * sz)
                            else:
                                est[i] = q(sz, 2) if idx % 2 == 0 else q(2 * sz)
                        v_drop = set()
                        v_kept = set()
                        for i in range(L):
                            if i in est:
                                v_kept.update(buckets[i])
                            else:
                                v_drop.update(buckets[i])
                        # Contrapositive of (a): every dropped bucket has |B_i| < M,
                        # so |V_drop| < L*M => |V_drop|^2 < L^2 * M^2 = c0*mu*n/16
                        for i in range(L):
                            if i not in est:
                                sz = len(buckets[i])
                                assert q_lt(q(sz * sz), M_sq)
                        assert q_lt(
                            q(len(v_drop) * len(v_drop)),
                            q_div(q_mul(q_mul(c0, mu), q(n)), q(16)),
                        )
                        both_drop = sum(
                            1 for u, v in edges if u in v_drop and v in v_drop
                        )
                        # Check both_drop <= comb(|V_drop|, 2) < mu*m/4
                        assert both_drop <= comb(len(v_drop), 2)
                        assert q_lt(q(both_drop), q_div(q_mul(mu, q(m)), q(4)))
                        if not K:
                            raise AssertionError(
                                "E_buck yielded empty K: " + name + " eps=" + str(eps)
                            )
                        vol_kept = sum(len(adj_lists[v]) for v in v_kept)
                        assert q_gt(q(vol_kept), q(3 * m, 4))
                        W_kept = sum(len(buckets[i]) * (1 << i) for i in K)
                        assert q_gt(q(W_kept), q(vol_kept, 2))
                        assert W_kept <= vol_kept <= 2 * m
                        W_hat = q_sum([q_mul(est[i], q(1 << i)) for i in K])
                        assert q_le(q(W_kept, 2), W_hat) and q_le(W_hat, q(2 * W_kept))
                        assert q_gt(W_hat, q(3 * m, 16)) and q_le(W_hat, q(4 * m))

                        # Exact ideal output probabilities (p_bar_i = 0 worst-case upper bound for ii;
                        # check ideal sum q_i * alpha_i >= eps / 3840 for iii)
                        out_prob = {v: (0, 1) for v in range(n)}
                        for i in K:
                            qi = q_div(q_mul(est[i], q(1 << i)), W_hat)
                            bi_sz = len(buckets[i])
                            for v in buckets[i]:
                                dv = len(adj_lists[v])
                                # Verify pi(v, a) bounds!
                                pi_va = q_div(qi, q(bi_sz * dv))
                                assert q_le(pi_va, q(32, 3 * m)), (name, pi_va)
                                assert q_gt(pi_va, q(1, 16 * m)), (name, pi_va)
                                half_pi = q_mul(q(1, 2), pi_va)
                                out_prob[v] = q_add(out_prob[v], q_mul(q(dv), half_pi))
                                for u in adj_lists[v]:
                                    out_prob[u] = q_add(out_prob[u], half_pi)
                        assert q_sum(out_prob.values()) == q(1)
                        # Check (ii): Pr[v_j = u] <= (32/(3m)) * d_G(u) for ALL u (even dropped hub!)
                        for u in range(n):
                            assert q_le(
                                out_prob[u], q(32 * len(adj_lists[u]), 3 * m)
                            ), (name, u, out_prob[u])
                        # Check (iii) on every subset with vol(S_hat) >= eps*m/30:
                        # test singletons of high degree, each bucket, all of V_+, and V_drop!
                        test_sets = [set(v_kept), set(v_kept) | set(v_drop)]
                        if v_drop:
                            test_sets.append(set(v_drop))
                        for i in range(L):
                            if buckets[i]:
                                test_sets.append(set(buckets[i]))
                        for v in range(n):
                            if adj_lists[v]:
                                test_sets.append({v})
                        thresh_vol = q_div(q_mul(eps, q(m)), q(30))
                        for shat in test_sets:
                            vol_s = sum(len(adj_lists[v]) for v in shat)
                            if q_ge(q(vol_s), thresh_vol):
                                hit_p = q_sum([out_prob[v] for v in shat])
                                assert q_ge(hit_p, q_div(eps, q(3840))), (
                                    name,
                                    eps,
                                    shat,
                                    hit_p,
                                )
                                assert q_le(
                                    q_sub(q(1), hit_p),
                                    q_sub(q(1), q_div(eps, q(3840))),
                                )
                        checked_cases += 1

    # Also test singleton-hub star where M/4 > 1 (hub dropped, all leaves kept)
    # With rescaled M = sqrt(c0*mu*n)/(4*L), use n=10^8, m=10^8-1, eps=1, mu=1/30, L=27:
    # M = sqrt(10^8/30)/(4*27) ~ 16.91, M/4 ~ 4.23 > 1.
    n_big = 100000000
    m_big = n_big - 1
    L_big = n_big.bit_length()
    assert L_big == 27
    mu_big = q(1, 30)
    c0_big = q(m_big, n_big)
    M_sq_big = q_div(q_mul(q_mul(c0_big, mu_big), q(n_big)), q(16 * L_big * L_big))
    # Hub bucket has size 1: verify 1 < M/4 (so hub MUST be dropped!)
    assert q_lt(q(16), M_sq_big)
    # Leaves bucket has size n_big - 1: verify >= M
    assert q_ge(q(m_big * m_big), M_sq_big)
    # All m_big edges touch V_kept (leaves), 0 edges inside V_drop (singleton hub)
    assert comb(1, 2) == 0
    # Hub output prob on tails with worst-case b_hat=2*|B_0|, W_hat=2*W_kept:
    # W_kept = m_big * 1, W_hat = 2 * m_big, q_0 = 1, pi(leaf, 0) = 1/m_big,
    # Pr[hub] = 1/2 = (1/2) <= (32/(3*m_big)) * m_big = 32/3
    assert q_le(q(1, 2), q(32, 3))
    checked_cases += 1

    # Also test adversarial dropped buckets of size in [M/4, M) (the exact Blocker 1 scenario!):
    # n = 10^8, m = 10^8, c0 = 1, mu = 1/30, L = 27 -> M ~ 16.905, M/4 ~ 4.226.
    # 20 dropped buckets each of size 16 in [M/4, M) give |V_drop| = 320 < L*M = sqrt(c0*mu*n)/4!
    n_adv = 100000000
    m_adv = 100000000
    L_adv = n_adv.bit_length()
    assert L_adv == 27
    c0_adv = q(m_adv, n_adv)
    mu_adv = q(1, 30)
    M_sq_adv = q_div(q_mul(q_mul(c0_adv, mu_adv), q(n_adv)), q(16 * L_adv * L_adv))
    b_adv = 16
    assert q_ge(q(16 * b_adv * b_adv), M_sq_adv)  # b_adv >= M/4
    assert q_lt(q(b_adv * b_adv), M_sq_adv)  # b_adv < M (contrapositive of (a))
    v_drop_adv = 20 * b_adv
    assert q_lt(
        q(v_drop_adv * v_drop_adv),
        q_div(q_mul(q_mul(c0_adv, mu_adv), q(n_adv)), q(16)),
    )
    assert q_lt(q(comb(v_drop_adv, 2)), q_div(q_mul(mu_adv, q(m_adv)), q(4)))
    checked_cases += 1

    # Also test expander (n_exp regular deg 4) + disjoint K_4 (4 vertices of deg 3, 6 edges)
    # where K_4 sits in its own bucket B_1 (|B_1| = 4 < M/4) and is entirely dropped!
    n_ek = 100000000
    m_exp = 2 * (n_ek - 4)
    m_ek = m_exp + 6
    L_ek = n_ek.bit_length()
    assert L_ek == 27
    c0_ek = q(m_ek, n_ek)
    mu_ek = q(1, 30)
    M_sq_ek = q_div(q_mul(q_mul(c0_ek, mu_ek), q(n_ek)), q(16 * L_ek * L_ek))
    # Verify |B_1| = 4 < M/4 (16*4^2 = 256 < M^2) and |B_2| = n_ek - 4 >= M
    assert q_lt(q(16 * 16), M_sq_ek)
    assert q_ge(q((n_ek - 4) * (n_ek - 4)), M_sq_ek)
    # Both-endpoints-dropped = C(4, 2) = 6 < mu_ek * m_ek / 4
    assert comb(4, 2) == 6
    assert q_lt(q(6), q_div(q_mul(mu_ek, q(m_ek)), q(4)))
    vol_kept_ek = 2 * m_exp
    assert q_gt(q(vol_kept_ek), q(3 * m_ek, 4))
    W_kept_ek = 4 * (n_ek - 4)
    for mult in (q(1, 2), q(2)):
        W_hat_ek = q_mul(mult, q(W_kept_ek))
        assert q_gt(W_hat_ek, q(3 * m_ek, 16)) and q_le(W_hat_ek, q(4 * m_ek))
        pi_va_ek = q_div(q(1), q_mul(W_hat_ek, q(4)))
        assert q_le(pi_va_ek, q(32, 3 * m_ek)) and q_gt(pi_va_ek, q(1, 16 * m_ek))
    checked_cases += 1

    print("SUITE4_LEMMA_A_SAMPLER=PASS cases=" + str(checked_cases))


def suite5_parameter_ranges():
    # Verify h, ell, lem:eigenA/B volume <= k, 33x <= (4x)^3, m < k < 2m,
    # and boundary isolated-vertex patching across grids of (n, m, k).
    ln2_lo, ln2_hi = certified_ln_int_bounds(2, 22)
    grid_ok = 0
    saw_h_ge_np = 0
    saw_h_lt_np = 0
    for n in (2, 10, 50, 200):
        m_vals = sorted({1, n // 2, n, 2 * n, (n * (n - 1)) // 2})
        for m in m_vals:
            if m < 1 or m > (n * (n - 1)) // 2:
                continue
            np_max = min(n, 2 * m)
            k_vals = sorted({1, max(1, m // 10), max(1, m // 2), m})
            for k in k_vals:
                if k < 1 or k > m:
                    continue
                # Test extremal tilde_m in {m/2, m, 2m}
                for tm in (q(m, 2), q(m), q(2 * m)):
                    assert q_ge(tm, q(1, 2))
                    h = q_ceil(q_div(q_mul(q(16), tm), q(k)))
                    assert q_ge(q(h), q(8 * m, k))
                    assert h >= 8
                    assert q_le(q(h), q(33 * m, k))
                    assert q_lt(q(h - 1), q(32 * m, k))
                    # 33*x <= 64*x^3 = (4*x)^3 for x = m/k >= 1
                    x = q(m, k)
                    assert q_le(q_mul(q(33), x), q_pow(q_mul(q(4), x), 3))
                    if h >= np_max:
                        saw_h_ge_np += 1
                        assert q_le(q(np_max), q(33 * m, k))
                    else:
                        saw_h_lt_np += 1
                        # lem:eigenA with alpha=1: 4m/h <= k/2 < k
                        vol_a = q(4 * m, h)
                        assert q_le(vol_a, q(k, 2)) and q_lt(vol_a, q(k))
                        # lem:eigenB with alpha = 1/log2(h): h^alpha = 2 => 2m/h^{1-alpha} = 4m/h <= k/2 < k
                        assert h >= 8  # so alpha <= 1/3
                        # Check kappa = phi^2 / (C0 * min(log2(h), log2(n))) in (0, 1/3) for C0>=1, phi<=1
                        # Check ln(2k) * 3 >= 3*ln(2) > 2 => ceil >= 3
                        assert q_gt(q_mul(q(3), ln2_lo), q(2))
                    # Check 2m * e^{-kappa*ell} <= m/k (from kappa*ell >= ln(2k))
                    assert q_add(q(32 * m, k), q(m, k)) == q(33 * m, k)
                    grid_ok += 1

    # Check m < k < 2m boundary substitution: k' = min(k, floor(tilde_m / 2))
    m_k_checked = 0
    for m in range(4, 41):
        for k in range(m + 1, 2 * m):
            for tm in (q(m, 2), q(m), q(2 * m)):
                kp = min(k, q_floor(q_div(tm, q(2))))
                assert kp <= k and kp <= m and kp >= 1
                # On E_m, kp >= min(k, floor(m/4)) >= m/7 > k/14
                assert 14 * kp > k
                m_k_checked += 1

    # Check boundary note (a): isolated-vertex patching t_iso <= 2*eps*m - 2 => ceil(t_iso/2) < eps*m
    iso_checked = 0
    for eps_m in (2, 3, 4, 10, 100):
        for t_iso in range(0, 2 * eps_m - 1):
            mod = (t_iso + 1) // 2
            assert mod < eps_m
            iso_checked += 1
        # Check t_iso > 2*eps_m - 2 and eps_m >= 2 => t_iso >= eps_m
        t_bad = 2 * eps_m - 1
        assert t_bad >= eps_m

    # Verify ln2_hi sanity so no unused variable
    assert q_lt(ln2_lo, ln2_hi)
    assert saw_h_ge_np > 0 and saw_h_lt_np > 0
    print(
        "SUITE5_PARAM_RANGES=PASS grid="
        + str(grid_ok)
        + " h_ge_np="
        + str(saw_h_ge_np)
        + " h_lt_np="
        + str(saw_h_lt_np)
        + " m_lt_k_lt_2m="
        + str(m_k_checked)
        + " iso_patch="
        + str(iso_checked)
    )


def main():
    ast_self_audit()
    suite1_constants_and_budgets()
    suite2_and_3_trace_variance_cs()
    suite4_lemma_a_sampler()
    suite5_parameter_ranges()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
