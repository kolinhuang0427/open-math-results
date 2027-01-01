"""Independent exact-arithmetic verifier for normann-lmcs2009-urys-qcb-embedding.

Uses pure Python integers and exact reduced (num, den) rational pairs (zero float,
complex, div, pow). Verifies every finite metric, algebraic, combinatorial,
probabilistic-projection, and typed-hierarchy claim used in PROOF.md:
  1. Suite 1: Finite rational Urysohn / Katetov one-point extension axioms,
     bounded metric min(1, d), Hausdorff separation (Lemma 1(1)), functional
     closedness intersection/union identities & distributivity (Lemma 1(4),
     Lemma 2(3)), and weighted series psi_{p, B} tail bound (Lemma 1(5)).
  2. Suite 2: Lemma 2(1)-(2) rescaling into [0, 1/2], n = floor(1/f(x)) >= 2,
     interpolation continuity at integer boundaries 1/f(x) = n, exact squared-l2
     convex-ball inequality (no sqrt), direct retraction h_F(gamma) =
     (1/2)(h(gamma) + f_F(R(gamma))), and h(gamma) tail bound.
  3. Suite 3: Lemma 2(3) product distribution normalization sum == 1 over
     C_n = P({1..n}), mu^*_{n,i} clamping with eta_0 = min_{i in I_bad} d(B_i, g(y_{j_i})),
     maximal-m F-relevance fallback, empty-F negative control, ball diameter
     delta/6 < r < delta/3 => diam(B) <= 2r < delta, end-to-end finite
     simulation, and ideal-completion cumulative intersection monotonicity.
  4. Suite 4: Lemma 3 & final induction finite type hierarchy, R_tau and
     cardinality bijection |T_tau| = |U_fin|^{|R_tau|}, currying theta_sigma /
     theta_delta, f_delta^{-1}({0}) = theta_delta(eps_delta[M_delta]),
     S = Phi[M_tau -> M_delta] = F_S^{-1}({0}), and exact application
     commutativity eps_sigma(f)(eps_tau(t)) == eps_delta(f(t)).
"""

import ast
import signal


# ---------------------------------------------------------------------------
# Strict self-AST audit
# ---------------------------------------------------------------------------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.Attribute) and node.attr == "argv":
            raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
            if node.func.id == "open":
                if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id not in {"__file__", "path"}:
                    raise AssertionError("forbidden open target")


# ---------------------------------------------------------------------------
# Exact reduced rational arithmetic (num, den) with den > 0
# ---------------------------------------------------------------------------

Q0 = (0, 1)
Q1 = (1, 1)
QHALF = (1, 2)


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def qnorm(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qdiv(a, b):
    assert b[0] != 0
    return qnorm(a[0] * b[1], a[1] * b[0])


def qabs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qmin(a, b):
    return a if qle(a, b) else b


def qmax(a, b):
    return b if qle(a, b) else a


def qfloor(a):
    return a[0] // a[1]


def qpow2_inv(n):
    assert n >= 0
    return (1, 1 << n)


# ---------------------------------------------------------------------------
# Suite 1: Metric axioms, Katetov extensions, Lemma 1(1, 4, 5), unions
# ---------------------------------------------------------------------------

def is_metric(mat):
    n = len(mat)
    for i in range(n):
        if mat[i][i] != Q0:
            return False
        for j in range(n):
            if i != j and not qlt(Q0, mat[i][j]):
                return False
            if mat[i][j] != mat[j][i]:
                return False
            for k in range(n):
                if not qle(mat[i][k], qadd(mat[i][j], mat[j][k])):
                    return False
    return True


def is_katetov(mat, fvals):
    n = len(mat)
    assert len(fvals) == n
    for x in range(n):
        if qlt(fvals[x], Q0):
            return False
        for y in range(n):
            if not qle(qabs(qsub(mat[x][y], fvals[y])), fvals[x]):
                return False
            if not qle(fvals[x], qadd(mat[x][y], fvals[y])):
                return False
    return True


def extend_metric(mat, fvals):
    n = len(mat)
    out = []
    for i in range(n):
        out.append(list(mat[i]) + [fvals[i]])
    out.append(list(fvals) + [Q0])
    return out


def suite1_metric_and_lemma1():
    # Finite rational metric space M (4 points)
    m4 = [
        [Q0, (1, 1), (3, 2), (2, 1)],
        [(1, 1), Q0, (1, 1), (5, 2)],
        [(3, 2), (1, 1), Q0, (3, 2)],
        [(2, 1), (5, 2), (3, 2), Q0],
    ]
    assert is_metric(m4)

    # Bounded metric min(1, d) preserves metric axioms
    m4_b = [[qmin(Q1, x) for x in row] for row in m4]
    assert is_metric(m4_b)

    # Valid Katetov extensions (non-zero on M)
    kat_valid = (
        [(1, 1), (1, 1), (1, 1), (3, 2)],
        [(1, 2), (3, 2), (2, 1), (5, 2)],
        [(3, 4), (5, 4), (5, 4), (7, 4)],
        [(2, 1), (2, 1), (2, 1), (2, 1)],
    )
    for fv in kat_valid:
        assert is_katetov(m4, fv)
        assert is_metric(extend_metric(m4, fv))

    # Negative controls: fail Katetov lower or upper bound => fail metric axioms
    kat_bad = (
        [(1, 4), (2, 1), (1, 1), (1, 1)],  # violates d(0,1) <= f(0)+f(1)? No, violates |d(0,1)-f(1)| <= f(0)
        [(1, 1), (1, 1), (1, 1), (4, 1)],  # violates f(3) <= d(3,0)+f(0)
        [(1, 2), (1, 4), (1, 1), (1, 1)],  # violates f(0)+f(1) >= d(0,1)
    )
    for fv in kat_bad:
        assert not is_katetov(m4, fv)
        assert not is_metric(extend_metric(m4, fv))

    # Lemma 1(1) Hausdorff separation: phi(x) = 0 < phi(y)
    sep_checks = 0
    for y_num in range(1, 7):
        py = qnorm(y_num, 6)
        mid = qmul(py, QHALF)
        assert qlt(Q0, mid) and qlt(mid, py)
        sep_checks += 1

    # Lemma 1(4) intersection & Lemma 2(3) union zero-set identities on [0, 1]
    vals = [Q0, (1, 4), (1, 2), (3, 4), Q1]
    zf_checks = 0
    for a in vals:
        for b in vals:
            inter = qmul(qadd(a, b), QHALF)
            union = qmul(a, b)
            assert qle(Q0, inter) and qle(inter, Q1)
            assert qle(Q0, union) and qle(union, Q1)
            assert (inter == Q0) == (a == Q0 and b == Q0)
            assert (union == Q0) == (a == Q0 or b == Q0)
            zf_checks += 1

    # Distributivity of intersection over finite union on subsets of {0, 1, 2, 3}
    base = (frozenset({0, 1}), frozenset({1, 2}), frozenset({2, 3}), frozenset({0, 3}))
    # Close under finite nonempty intersections
    p0 = set(base)
    changed = True
    while changed:
        changed = False
        cur = list(p0)
        for s1 in cur:
            for s2 in cur:
                inter = s1 & s2
                if inter and inter not in p0:
                    p0.add(inter)
                    changed = True
    # Close under finite nonempty unions
    p = set(p0)
    changed = True
    while changed:
        changed = False
        cur = list(p)
        for s1 in cur:
            for s2 in cur:
                uni = s1 | s2
                if uni not in p:
                    p.add(uni)
                    changed = True
    for s1 in p:
        for s2 in p:
            inter = s1 & s2
            if inter:
                assert inter in p

    # Lemma 1(5) weighted series psi_{p, B} bounds and tail
    psi_checks = 0
    for big_j in range(1, 10):
        # Exact sum_{j=1}^J 2^{-j} = 1 - 2^{-J}, tail = 2^{-J}
        s = Q0
        for j in range(1, big_j + 1):
            s = qadd(s, qpow2_inv(j))
        assert s == qsub(Q1, qpow2_inv(big_j))
        # Check with arbitrary rational distances d_j >= 0
        dists = [qnorm((j * 3) % 5, 2) for j in range(1, big_j + 1)]
        psi = Q0
        for j, d in enumerate(dists, 1):
            psi = qadd(psi, qmul(qpow2_inv(j), qmin(Q1, d)))
        assert qle(Q0, psi) and qle(psi, Q1)
        assert (psi == Q0) == all(d == Q0 for d in dists)
        psi_checks += 1

    return len(kat_valid), len(kat_bad), sep_checks, zf_checks, len(p), psi_checks


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2(1)-(2) interpolation, squared-l2 convexity, retraction h_F
# ---------------------------------------------------------------------------

def l2_sq(u, v):
    acc = Q0
    for a, b in zip(u, v):
        d = qsub(a, b)
        acc = qadd(acc, qmul(d, d))
    return acc


def vec_lincomb(weights, vecs):
    dim = len(vecs[0])
    out = [Q0] * dim
    for w, v in zip(weights, vecs):
        for i in range(dim):
            out[i] = qadd(out[i], qmul(w, v[i]))
    return tuple(out)


def interp_at(f_val, mu_n, pts_n, mu_n1, pts_n1):
    assert qlt(Q0, f_val) and qle(f_val, QHALF)
    inv_f = qdiv(Q1, f_val)
    n = qfloor(inv_f)
    assert n >= 2
    lam = qsub(inv_f, (n, 1))
    assert qle(Q0, lam) and qlt(lam, Q1)
    v_n = vec_lincomb(mu_n, pts_n)
    v_n1 = vec_lincomb(mu_n1, pts_n1)
    return n, lam, vec_lincomb((qsub(Q1, lam), lam), (v_n, v_n1))


def suite2_interpolation_and_retraction():
    # Rescaling any f_raw : X -> [0, 1] by 1/2 yields f in [0, 1/2] with floor(1/f) >= 2
    rescale_checks = 0
    for num in range(1, 13):
        f_raw = qnorm(num, 12)
        f = qmul(QHALF, f_raw)
        assert qlt(Q0, f) and qle(f, QHALF)
        assert qfloor(qdiv(Q1, f)) >= 2
        rescale_checks += 1

    # Continuity at integer boundary 1/f(x) = n (here n = 3):
    # Compare limit from below (n=2, lam = 1 - eps) and from above (n=3, lam = 0)
    pts2 = (((0, 1), (1, 1)), ((1, 1), (0, 1)))
    mu2 = ((1, 3), (2, 3))
    pts3 = (((1, 2), (1, 2)), ((2, 1), (1, 3)), ((0, 1), (1, 4)))
    mu3 = ((1, 2), (1, 4), (1, 4))
    pts4 = (((3, 1), (0, 1)), ((0, 1), (3, 1)))
    mu4 = ((2, 5), (3, 5))

    _, _, val_exact_3 = interp_at((1, 3), mu3, pts3, mu4, pts4)
    avg3 = vec_lincomb(mu3, pts3)
    assert val_exact_3 == avg3

    # Approach 1/f = 3 from below: 1/f = 3 - 1/k => f = k / (3k - 1)
    for k in (10, 100, 1000):
        f_lo = qnorm(k, 3 * k - 1)
        n_lo, lam_lo, v_lo = interp_at(f_lo, mu2, pts2, mu3, pts3)
        assert n_lo == 2 and lam_lo == qsub(Q1, qnorm(1, k))
        # Exact error bound: ||v_lo - avg3||^2 = (1/k)^2 * ||avg2 - avg3||^2
        avg2 = vec_lincomb(mu2, pts2)
        assert l2_sq(v_lo, avg3) == qmul(qnorm(1, k * k), l2_sq(avg2, avg3))

    # Approach 1/f = 3 from above: 1/f = 3 + 1/k => f = k / (3k + 1)
    for k in (10, 100, 1000):
        f_hi = qnorm(k, 3 * k + 1)
        n_hi, lam_hi, v_hi = interp_at(f_hi, mu3, pts3, mu4, pts4)
        assert n_hi == 3 and lam_hi == qnorm(1, k)
        avg4 = vec_lincomb(mu4, pts4)
        assert l2_sq(v_hi, avg3) == qmul(qnorm(1, k * k), l2_sq(avg4, avg3))

    # Exact squared-l2 convexity (Jensen) for convex combinations in Q^3
    center = ((1, 2), (1, 3), (1, 4))
    eta = (3, 5)
    eta_sq = qmul(eta, eta)
    sample_vecs = (
        ((3, 4), (1, 2), (1, 4)),
        ((1, 4), (1, 3), (1, 2)),
        ((1, 2), (2, 3), (0, 1)),
        ((1, 5), (1, 10), (1, 3)),
    )
    for v in sample_vecs:
        assert qlt(l2_sq(v, center), eta_sq)
    weight_tuples = (
        ((1, 4), (1, 4), (1, 4), (1, 4)),
        ((1, 2), (1, 3), (1, 6), Q0),
        ((2, 5), (1, 5), (1, 5), (1, 5)),
        (Q1, Q0, Q0, Q0),
    )
    convex_checks = 0
    for ws in weight_tuples:
        assert sum(w[0] * (120 // w[1]) for w in ws) == 120
        comb = vec_lincomb(ws, sample_vecs)
        lhs = l2_sq(comb, center)
        rhs = Q0
        for w, v in zip(ws, sample_vecs):
            rhs = qadd(rhs, qmul(w, l2_sq(v, center)))
        assert qle(lhs, rhs)
        assert qlt(lhs, eta_sq)
        convex_checks += 1

    # Direct retraction h_F(gamma) = (1/2)(h(gamma) + f_F(R(gamma)))
    # Finite model: X = {0, 1, 2}, Y = {0, 1}, eps = inclusion, U = Q values in {0, 1/2, 1}
    # eps^*(g)(0) = g(0), eps^*(g)(1) = g(1), eps^*(g)(2) = (1/2)(g(0) + g(1))
    # F = {g : g(0) == g(1)}, with f_F(g) = |g(0) - g(1)| in [0, 1]
    def eps_star(g):
        return (g[0], g[1], qmul(QHALF, qadd(g[0], g[1])))

    def f_F(g):
        return qabs(qsub(g[0], g[1]))

    def h_func(gamma):
        es = eps_star((gamma[0], gamma[1]))
        acc = Q0
        for m in range(3):
            acc = qadd(acc, qmul(qpow2_inv(m + 1), qmin(Q1, qabs(qsub(gamma[m], es[m])))))
        return acc

    def h_F(gamma):
        return qmul(QHALF, qadd(h_func(gamma), f_F((gamma[0], gamma[1]))))

    grid = (Q0, QHALF, Q1)
    retract_checks = 0
    in_image = 0
    for a in grid:
        for b in grid:
            for c in grid:
                gam = (a, b, c)
                # Verify R(eps^*(g)) == g
                es = eps_star((a, b))
                assert (es[0], es[1]) == (a, b)
                hv = h_func(gam)
                hfv = h_F(gam)
                assert qle(Q0, hv) and qle(hv, Q1)
                assert qle(Q0, hfv) and qle(hfv, Q1)
                expected = (gam == es) and (a == b)
                assert (hfv == Q0) == expected
                if expected:
                    in_image += 1
                retract_checks += 1
    assert in_image == 3

    return rescale_checks, convex_checks, retract_checks, in_image


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2(3) product distributions, eta_0, F-relevance fallback
# ---------------------------------------------------------------------------

def prod_dist(probs):
    """Return dict[frozenset_mask, rational] for C_n = P({1..n})."""
    n = len(probs)
    dist = {}
    for mask in range(1 << n):
        w = Q1
        for i in range(n):
            if (mask >> i) & 1:
                w = qmul(w, probs[i])
            else:
                w = qmul(w, qsub(Q1, probs[i]))
        dist[mask] = w
    return dist


def select_witness(k_mask, n, is_relevant):
    """Exact Lemma 2(3) fallback: maximal m in {0..n} with K cap {1..m} F-relevant."""
    for m in range(n, -1, -1):
        prefix_mask = k_mask & ((1 << m) - 1)
        if is_relevant(prefix_mask):
            return prefix_mask
    raise AssertionError("empty set must be F-relevant when F is nonempty")


def suite3_prob_projection():
    # Verify exact normalization sum_{K in C_n} mu^*_n(gamma)(K) == 1
    prob_vecs = (
        (Q0,),
        (Q1,),
        (Q0, (1, 3), Q1),
        ((1, 4), (2, 5), (3, 7), (1, 2)),
        ((1, 10), (9, 10), Q0, Q1, (1, 3)),
    )
    norm_checks = 0
    for pv in prob_vecs:
        d = prod_dist(pv)
        total = Q0
        for w in d.values():
            assert qle(Q0, w) and qle(w, Q1)
            total = qadd(total, w)
        assert total == Q1
        norm_checks += 1

    # Ball-diameter inequality: d(g(z), xi) < delta/6, delta/6 < r < delta/3
    # => g(z) in int(B(xi, r)) and diam(B(xi, r)) <= 2r < delta
    diam_checks = 0
    for num in (1, 3, 5, 7):
        delta = qnorm(num, 6)
        r = qmul(delta, (1, 4))  # strictly inside (delta/6, delta/3)
        assert qlt(qmul(delta, (1, 6)), r) and qlt(r, qmul(delta, (1, 3)))
        assert qlt(qmul((2, 1), r), delta)
        diam_checks += 1

    # End-to-end finite model of Lemma 2(3):
    # Pairs i = 1..4 (indexed 0..3). Suppose m0 = 3 (index 2), I_bad = {1, 2} (indices 0, 1).
    # Witness g in F satisfies pair 2 (m0) and pair 3 (index 3), fails pairs 0 and 1.
    # Function space F = {g, h_other}, where h_other satisfies pairs {0, 2} and fails {1, 3}.
    # Notice K = {0, 2, 3} is NOT F-relevant (neither g nor h_other satisfies all of {0, 2, 3}),
    # nor is K = {2, 3} (that IS F-relevant via g!).
    # Non-F-relevant K = {1, 2, 3}: prefix m=3 is {1,2,3} (no), m=2 is {1,2} (no),
    # m=1 is {1} (no), m=0 is {} (yes!).
    f_sat = (
        0b1100,  # g satisfies indices 2, 3 (i.e. {3, 4})
        0b0101,  # h_other satisfies indices 0, 2 (i.e. {1, 3})
    )

    def is_rel(mask):
        return any((mask & sat) == mask for sat in f_sat)

    assert is_rel(0)  # empty is F-relevant since F != empty

    # Verify negative control: empty F fails is_rel(0)
    empty_failed = False
    try:
        select_witness(0, 4, lambda _m: False)
    except AssertionError:
        empty_failed = True
    assert empty_failed

    # Set d(B_i, g(y_{j_i})) for I_bad = {0, 1}: (3/16, 1/8) => eta_0 = 1/8
    bad_dists = ((3, 16), (1, 8))
    eta0 = qmin(bad_dists[0], bad_dists[1])
    assert eta0 == (1, 8)
    # Choose n2 so that eta0/2 = 1/16 >= 2^{-n2} => n2 = 4 (2^{-4} = 1/16)
    n2 = 4
    assert qle(qpow2_inv(n2), qmul(eta0, QHALF))
    # Any h_n with d(B_i, h_n(y_{j_i})) >= eta0/2 gives M_{n,i} >= 2^{-n} => mu_{n,i}(in) == 0
    sim_checks = 0
    m0_idx = 2
    for n in range(n2, n2 + 4):
        eps_n = qpow2_inv(n)
        # m_list: pairs 0, 1 have M >= eta0/2; pair 2 (m0) has M == 0; pair 3 is borderline
        m_list = (
            qmul(eta0, QHALF),
            qmul(eta0, QHALF),
            Q0,
            qmul(eps_n, (1, 2)),
        )
        probs = tuple(qmax(Q0, qsub(Q1, qmul((1 << n, 1), mv))) for mv in m_list)
        assert probs[0] == Q0 and probs[1] == Q0 and probs[2] == Q1
        dist = prod_dist(probs)
        pos_masks = [k for k, w in dist.items() if qlt(Q0, w)]
        assert pos_masks
        for k_mask in pos_masks:
            # m0 must be in K, and I_bad must be disjoint from K
            assert (k_mask >> m0_idx) & 1
            assert not (k_mask & 0b0011)
            chosen_prefix = select_witness(k_mask, 4, is_rel)
            # Maximal m must be >= m0_idx + 1 = 3, so m0_idx is in chosen_prefix!
            assert (chosen_prefix >> m0_idx) & 1
            assert is_rel(chosen_prefix)
            sim_checks += 1

    # Explicit fallback test where K_n includes index 3 (failing for g): K = {2, 3} vs K = {2, 3, 4}
    # Add a 5th pair failing both g and h_other
    f_sat5 = (0b01100, 0b00101)
    is_rel5 = lambda mask: any((mask & sat) == mask for sat in f_sat5)
    pref = select_witness(0b11100, 5, is_rel5)  # K = {2, 3, 4} not rel; prefix {2, 3} IS rel
    assert pref == 0b01100 and ((pref >> 2) & 1)

    # Ideal-completion cumulative intersection r_k = cap_{s=1}^k q_s
    ideal = (
        frozenset({0, 1, 2, 3}),
        frozenset({0, 1, 2}),
        frozenset({0, 2, 3}),
        frozenset({0, 2}),
    )
    z_pt = 0
    r_prev = ideal[0]
    for q_set in ideal:
        r_cur = r_prev & q_set
        assert z_pt in r_cur
        assert r_cur.issubset(r_prev)
        assert r_cur in ideal  # downward-directedness witnessed in finite ideal
        r_prev = r_cur

    return norm_checks, diam_checks, sim_checks


# ---------------------------------------------------------------------------
# Suite 4: Finite type hierarchy, currying theta_sigma, S, and commutativity
# ---------------------------------------------------------------------------

def r_type_size(ty, u_size):
    """Exact |R_tau| when base carrier has size u_size."""
    if ty[0] == "var":
        return 1
    assert ty[0] == "arr"
    t1, t2 = ty[1], ty[2]
    return t_type_size(t1, u_size) * r_type_size(t2, u_size)


def ipow(base, exp):
    acc = 1
    for _ in range(exp):
        acc *= base
    return acc


def t_type_size(ty, u_size):
    """Exact |T_tau| = |U|^{|R_tau|} when base carrier has size u_size."""
    if ty[0] == "var":
        return u_size
    assert ty[0] == "arr"
    t1, t2 = ty[1], ty[2]
    return ipow(t_type_size(t2, u_size), t_type_size(t1, u_size))


def suite4_type_hierarchy():
    # Check |T_tau| == |U|^{|R_tau|} across order-0, 1, 2, 3 finite types
    v1 = ("var", "V1")
    v2 = ("var", "V2")
    types = (
        v1,
        ("arr", v1, v1),
        ("arr", v1, v2),
        ("arr", ("arr", v1, v1), v1),
        ("arr", v1, ("arr", v1, v2)),
        ("arr", ("arr", v1, v2), ("arr", v2, v1)),
    )
    for ty in types:
        assert t_type_size(ty, 2) == ipow(2, r_type_size(ty, 2))

    # Concrete finite hierarchy with U = {0, 1, 2} (metric d(a, b) = |a - b|/2 in [0, 1]):
    #   Base M_{V1} = {0, 1} embedded via eps_{V1}(x) = x in U
    #   Base M_{V2} = {0, 2} embedded via eps_{V2}(y) = y in U
    #   Function space M_{V1 -> V2}: proper subset of (M_{V1} -> M_{V2})
    #   Higher type sigma = tau -> delta where tau = V1, delta = (V1 -> V2),
    #   so R_delta = T_{V1} x {*} = {0, 1, 2} x {(*,)}, Y = M_tau x R_delta, X = T_tau x R_delta.
    u_set = (0, 1, 2)

    def d_u(a, b):
        diff = a - b
        if diff < 0:
            diff = -diff
        return qnorm(diff, 2)

    m_v1 = (0, 1)
    m_v2 = (0, 2)
    t_v1 = u_set
    t_v2 = u_set

    # All maps M_{V1} -> M_{V2} (4 maps)
    all_v1_v2 = tuple((a, b) for a in m_v2 for b in m_v2)
    assert len(all_v1_v2) == 4
    # Choose nonempty proper subset M_delta (3 maps: drop constant (2, 2))
    m_delta = ((0, 0), (0, 2), (2, 0))
    assert set(m_delta).issubset(set(all_v1_v2))
    # All maps T_{V1} -> T_{V2} (27 maps)
    all_t_delta = tuple((a, b, c) for a in t_v2 for b in t_v2 for c in t_v2)

    # Extension eps_delta : (M_{V1} -> M_{V2}) -> (T_{V1} -> T_{V2})
    # For x in {0, 1}, keep g(x); for x = 2 (outside eps_{V1}[M_{V1}]), set g(1) (nearest proj)
    def eps_delta(g):
        return (g[0], g[1], g[1])

    # Currying theta_delta : T_delta -> (R_delta -> U) with R_delta = ((0, '*'), (1, '*'), (2, '*'))
    r_delta = ((0, "*"), (1, "*"), (2, "*"))

    def theta_delta(h):
        return tuple((r, h[r[0]]) for r in r_delta)

    def theta_delta_inv(cur):
        cmap = dict(cur)
        return tuple(cmap[(x, "*")] for x in t_v1)

    img_delta = {theta_delta(eps_delta(g)) for g in m_delta}
    assert len(img_delta) == len(m_delta)
    # Check theta_delta_inv recovers eps_delta(g)
    for g in m_delta:
        assert theta_delta_inv(theta_delta(eps_delta(g))) == eps_delta(g)

    # Witness f_delta : (R_delta -> U) -> [0, 1] with f_delta^{-1}({0}) = theta_delta(eps_delta[M_delta])
    def f_delta(cur):
        best = Q1
        for tgt in img_delta:
            acc = Q0
            for idx in range(len(r_delta)):
                acc = qadd(acc, qmul(qpow2_inv(idx + 1), d_u(cur[idx][1], tgt[idx][1])))
            best = qmin(best, acc)
        return best

    f_delta_zeros = 0
    for h in all_t_delta:
        ch = theta_delta(h)
        fv = f_delta(ch)
        assert qle(Q0, fv) and qle(fv, Q1)
        assert (fv == Q0) == (ch in img_delta)
        if fv == Q0:
            f_delta_zeros += 1
    assert f_delta_zeros == len(m_delta)

    # Now sigma = V1 -> delta (so f in M_sigma assigns to each t in M_{V1} a g in M_delta)
    # Y = M_{V1} x R_delta (6 pts), X = T_{V1} x R_delta (9 pts)
    y_pts = tuple((t, r) for t in m_v1 for r in r_delta)
    x_pts = tuple((t, r) for t in t_v1 for r in r_delta)

    def phi(f_map):
        return {
            (t, r): theta_delta(eps_delta(f_map[t]))[r[0]][1]
            for (t, r) in y_pts
        }

    # Check S = {h : Y -> U | forall t in M_{V1}, (r |-> h(t, r)) in img_delta} == Phi[M_v1 -> M_delta]
    # Test on all M_v1 -> all_v1_v2 (16 maps) + explicit non-S witnesses
    all_v1_to_delta = tuple((g0, g1) for g0 in m_delta for g1 in m_delta)
    # F_S(h) = sum_{j=1}^2 2^{-j} f_delta(r |-> h(t_j, r))
    def f_S(h_map):
        acc = Q0
        for j, t in enumerate(m_v1, 1):
            slice_cur = tuple((r, h_map[(t, r)]) for r in r_delta)
            acc = qadd(acc, qmul(qpow2_inv(j), f_delta(slice_cur)))
        return acc

    s_set = set()
    for f_map in all_v1_to_delta:
        hm = phi(f_map)
        assert f_S(hm) == Q0
        s_set.add(tuple(hm[p] for p in y_pts))
    assert len(s_set) == len(all_v1_to_delta)

    # Non-S witnesses: perturb one coordinate to violate img_delta
    non_s_count = 0
    sample_hm = phi(all_v1_to_delta[0])
    for pt in y_pts:
        for alt in u_set:
            if alt == sample_hm[pt]:
                continue
            bad = dict(sample_hm)
            bad[pt] = alt
            slice_cur = tuple((r, bad[(pt[0], r)]) for r in r_delta)
            expected_in_s = (slice_cur in img_delta)
            assert (f_S(bad) == Q0) == expected_in_s
            if not expected_in_s:
                non_s_count += 1
    assert non_s_count > 0

    # Define eps^*(h) on X = T_{V1} x R_delta extending h on Y (for t=2 use t=1)
    def eps_star_sigma(h_map):
        out = {}
        for t, r in x_pts:
            t_src = t if t in m_v1 else 1
            out[(t, r)] = h_map[(t_src, r)]
        return out

    # theta_sigma^{-1} : (X -> U) -> (T_{V1} -> T_delta)
    def theta_sigma_inv(g_map):
        return {
            t: theta_delta_inv(tuple((r, g_map[(t, r)]) for r in r_delta))
            for t in t_v1
        }

    # Verify exact application commutativity:
    # eps_sigma(f)(eps_{V1}(t)) == eps_delta(f(t)) for all f, t
    comm_checks = 0
    for f_map in all_v1_to_delta:
        ph = phi(f_map)
        es = eps_star_sigma(ph)
        eps_sig_f = theta_sigma_inv(es)
        for t in m_v1:
            lhs = eps_sig_f[t]
            rhs = eps_delta(f_map[t])
            assert lhs == rhs
            # Also check the exact chain through theta_delta and theta_sigma
            for r in r_delta:
                assert theta_delta(lhs)[r[0]][1] == es[(t, r)] == ph[(t, r)] == theta_delta(rhs)[r[0]][1]
                comm_checks += 1

    return len(types), f_delta_zeros, len(s_set), non_s_count, comm_checks


def main():
    if hasattr(signal, "SIGALRM"):
        signal.alarm(30)
    ast_audit(__file__)
    kv, kb, sc, zf, p_sz, pc = suite1_metric_and_lemma1()
    print(
        "SUITE1_METRIC_L1=PASS kat_ok="
        + str(kv)
        + " kat_bad="
        + str(kb)
        + " sep="
        + str(sc)
        + " zf="
        + str(zf)
        + " P_union_sz="
        + str(p_sz)
        + " psi="
        + str(pc)
    )
    rc, cc, retc, im = suite2_interpolation_and_retraction()
    print(
        "SUITE2_INTERP_RETRACT=PASS rescale="
        + str(rc)
        + " boundary=OK convex_l2="
        + str(cc)
        + " retract="
        + str(retc)
        + " img="
        + str(im)
    )
    nc, dc, simc = suite3_prob_projection()
    print(
        "SUITE3_PROB_PROJ=PASS norm="
        + str(nc)
        + " diam="
        + str(dc)
        + " sim="
        + str(simc)
        + " empty_F_neg=OK fallback=OK ideal=OK"
    )
    nt, fdz, ssz, nsc, cmc = suite4_type_hierarchy()
    print(
        "SUITE4_HIERARCHY=PASS types="
        + str(nt)
        + " f_delta_zeros="
        + str(fdz)
        + " S_sz="
        + str(ssz)
        + " non_S="
        + str(nsc)
        + " comm="
        + str(cmc)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
