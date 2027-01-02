"""Independent pure-integer verifier for Cuijpers (EPTCS 120, 2013), arXiv:1307.7445v1.

Scope: targets/cuijpers-eptcs2013-prefix-order-tree-limit/PROOF.md
Verifies:
  1. SUITE1_DJ_ORDER: exact Lemma 1 properties of D_j and g_j on exact (num, den)
     rationals (well-ordering via omega^2 ordinal pair map, nesting D_j <= D_k,
     right-closed floor g_j vs brute-force grid max, idempotence, monotonicity,
     coherence g_j(g_k(t)) == g_j(t), approximation t - 2^{-j} < g_j(t) <= t,
     backward simulation, Theorem 1 surjectivity bound t_k < t_0 + 1, negative
     check for old false bound t_k <= ceil(t_0), and dyadic reconstruction).
  2. SUITE2_SAWTOOTH: Theorem 1 Corollary for x' in {-1, 1} piecewise-linear
     flows (1-Lipschitz, exact variation, non-dyadic-endpoint closure on
     accumulating switches at t* = 4/3, phi_inf Limit-execution coherence and
     order reflection, and remark separating finite-switch sawtooths).
  3. SUITE3_DISCRETIZATION_DOUBLE: Section 4 remark on the Section 7
     discretization theorem doubling witness H(1/2) vs H'(1/2^-) and exact
     elimination of that doubling by D_j.
  4. SUITE4_THM2_FINITE_TREE: Theorem 2 Case 1 and Case 2 H' gap constructions
     (including partial bonding maps at j < i and all three Limit-execution
     clauses).
"""

import ast
import signal


def ast_audit():
    """Self-audit enforcing pure-integer, stdlib-minimal, no-CLI contract."""
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    nodes = 0
    open_calls = 0
    floor_div_count = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.asname is None, f"forbidden import alias: {alias.asname}"
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden true division operator '/'")
        elif isinstance(node, ast.FloorDiv):
            floor_div_count += 1
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"forbidden float/complex literal: {node.value!r}"
        elif isinstance(node, ast.Attribute):
            assert node.attr != "argv", "forbidden argv access"
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, f"forbidden name: {node.id}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
                assert len(node.args) >= 1 and isinstance(node.args[0], ast.Name) and node.args[0].id == "__file__"
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and type(node.args[0].value) is int
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
    assert open_calls == 1, open_calls
    assert floor_div_count == 4, floor_div_count
    assert has_alarm_30, "missing signal.alarm(30)"
    return nodes


def gcd(a, b):
    """Euclidean gcd for integers."""
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y:
        x, y = y, x % y
    return x


def qnorm(num, den):
    """Reduced rational (num, den) with den > 0."""
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = gcd(num, den)
    return (num // g, den // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qabs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qeq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def qceil_nonneg(a):
    """Ceiling of non-negative rational a = (num, den)."""
    assert a[0] >= 0
    return (a[0] + a[1] - 1) // a[1]


def q_pow2_neg(k):
    """Exact rational 2^{-k} for integer k >= 0."""
    return (1, 1 << k)


def q_is_pow2(n):
    return n > 0 and (n & (n - 1)) == 0


def q_is_dyadic(a):
    return q_is_pow2(a[1])


def in_dj(q, j):
    """Exact membership predicate for D_j from PROOF.md Section 2."""
    if q[0] < 0:
        return False
    if q[0] == 0:
        return True
    scale = 1 << j
    if scale % q[1] == 0:
        return True
    p = qceil_nonneg((q[0] * scale, q[1]))
    diff = qsub((p, scale), q)
    # Must equal 2^{-n} with n >= j + 1
    return diff[0] == 1 and q_is_pow2(diff[1]) and diff[1] >= (1 << (j + 1))


def dj_ordinal_key(q, j):
    """Order-preserving map from D_j into omega^2 encoded as (block, offset)."""
    assert in_dj(q, j)
    if q[0] == 0:
        return (0, 0)
    scale = 1 << j
    p = qceil_nonneg((q[0] * scale, q[1]))
    upper = qnorm(p, scale)
    if qeq(q, upper):
        # Represents omega within block p
        return (p, 1000000000)
    diff = qsub(upper, q)
    assert diff[0] == 1 and q_is_pow2(diff[1])
    n = diff[1].bit_length() - 1
    assert n >= j + 1
    return (p, n - (j + 1))


def gj(t, j):
    """Exact right-closed floor g_j(t) from Lemma 1(3)."""
    assert t[0] >= 0
    if t[0] == 0:
        return (0, 1)
    scale = 1 << j
    p = qceil_nonneg((t[0] * scale, t[1]))
    upper = qnorm(p, scale)
    if qeq(t, upper):
        return upper
    first_step = qsub(upper, q_pow2_neg(j + 1))
    if qlt(t, first_step):
        return qnorm(p - 1, scale)
    # Unique n >= j + 1 with p/2^j - 2^{-n} <= t < p/2^j - 2^{-(n+1)}
    # Equivalently, 2^{-(n+1)} < upper - t <= 2^{-n}.
    rem = qsub(upper, t)
    assert rem[0] > 0
    n = j + 1
    while True:
        lo_rem = q_pow2_neg(n + 1)
        hi_rem = q_pow2_neg(n)
        if qlt(lo_rem, rem) and qle(rem, hi_rem):
            return qsub(upper, hi_rem)
        n += 1


def sort_rationals(items):
    """Simple deterministic insertion sort on exact rationals."""
    arr = list(items)
    for idx in range(1, len(arr)):
        key = arr[idx]
        pos = idx - 1
        while pos >= 0 and qlt(key, arr[pos]):
            arr[pos + 1] = arr[pos]
            pos -= 1
        arr[pos + 1] = key
    return arr


def build_dj_sample(j, max_p, max_n_extra):
    """Generate a finite representative subset of D_j."""
    pts = {(0, 1)}
    for p in range(1, max_p + 1):
        pts.add(qnorm(p, 1 << j))
        for extra in range(1, max_n_extra + 1):
            n = j + extra
            pts.add(qsub((p, 1 << j), q_pow2_neg(n)))
    return sort_rationals(pts)


def suite1_dj_order():
    """Verify Lemma 1 properties of D_j, g_j, surjectivity bound, and negative ceil check."""
    # 1. Exact membership, omega^2 ordinal preservation, and nesting D_j <= D_k
    nesting_checks = 0
    ordinal_checks = 0
    for j in range(5):
        sample = build_dj_sample(j, 3 * (1 << (j if j <= 2 else 2)), 6)
        for q in sample:
            assert in_dj(q, j), f"{q} not in D_{j}"
            # Verify idempotence g_j(d) == d
            assert qeq(gj(q, j), q)
            # Verify nesting into all k in [j, 5]
            for k in range(j, 6):
                assert in_dj(q, k), f"{q} in D_{j} missing from D_{k}"
                nesting_checks += 1
        # Verify strictly order-preserving omega^2 ordinal key
        for idx in range(len(sample) - 1):
            a = sample[idx]
            b = sample[idx + 1]
            assert qlt(a, b)
            ka = dj_ordinal_key(a, j)
            kb = dj_ordinal_key(b, j)
            assert ka < kb, f"ordinal violation j={j}: {a}->{ka} vs {b}->{kb}"
            ordinal_checks += 1
        # Verify every non-empty finite subset has a least element matching ordinal min
        for start in range(0, len(sample), 5):
            sub = sample[start:start + 7]
            if sub:
                min_q = sub[0]
                min_k = dj_ordinal_key(min_q, j)
                for q in sub[1:]:
                    if qlt(q, min_q):
                        min_q = q
                        min_k = dj_ordinal_key(q, j)
                assert all(min_k <= dj_ordinal_key(q, j) for q in sub)

    # 2. Test g_j against dense brute-force max in D_j on dyadic and non-dyadic rationals
    test_times = [
        (0, 1), (1, 1), (2, 1), (3, 1),
        (1, 4), (5, 4), (1, 3), (2, 5), (5, 7), (11, 6), (7, 12),
        (19, 15), (31, 16), (63, 64), (127, 128), (2, 3), (4, 3), (7, 3),
        (5, 11), (22, 7), (1, 2), (3, 2), (999, 2000), (1001, 2000),
        (511, 512), (383, 256), (1, 1000), (1, 32), (15, 32), (17, 32),
    ]
    test_times_sorted = sort_rationals(test_times)

    floor_checks = 0
    coherence_checks = 0
    approx_checks = 0
    back_sim_checks = 0

    for j in range(6):
        # Build D_j grid covering up to t = 4 with deep n so brute force captures exact floor
        # for every test time whose rem isn't tiny.
        grid = build_dj_sample(j, 4 * (1 << j), 12)
        prev_g = None
        for t in test_times_sorted:
            g = gj(t, j)
            assert in_dj(g, j)
            assert qle(g, t)
            # Monotonicity
            if prev_g is not None:
                assert qle(prev_g, g)
            prev_g = g
            # Approximation: t - 2^{-j} < g_j(t) <= t
            assert qlt(qsub(t, q_pow2_neg(j)), g)
            approx_checks += 1
            # Cross-check against grid max (for points matching grid resolution)
            grid_le = [d for d in grid if qle(d, t)]
            assert grid_le
            grid_max = grid_le[-1]
            # g_j(t) is >= grid_max (exact equality when n <= j + 12)
            assert qle(grid_max, g)
            if qlt(grid_max, g):
                # Must be strictly inside (p/2^j - 2^{-(j+12)}, p/2^j)
                p = qceil_nonneg((t[0] * (1 << j), t[1]))
                upper = qnorm(p, 1 << j)
                assert qlt(qsub(upper, q_pow2_neg(j + 12)), t) and qlt(t, upper)
            floor_checks += 1

        # Coherence g_j(g_k(t)) == g_j(t) and backward simulation for 0 <= j <= k <= 5
        for k in range(j, 6):
            for t in test_times_sorted:
                gk = gj(t, k)
                assert qeq(gj(gk, j), gj(t, j))
                coherence_checks += 1
            # Backward simulation: for d in D_k sample and d' in D_j with d' <= g_j(d)
            dk_small = build_dj_sample(k, 2 * (1 << (k if k <= 2 else 2)), 3)
            dj_small = build_dj_sample(j, 2 * (1 << (j if j <= 2 else 2)), 3)
            for d in dk_small[:18]:
                gd = gj(d, j)
                for dp in dj_small[:12]:
                    if qle(dp, gd):
                        assert in_dj(dp, k)
                        assert qle(dp, d)
                        assert qeq(gj(dp, j), dp)
                        back_sim_checks += 1

    # 3. Convergence on non-dyadic rationals for j = 0..8
    nondyadic = [(1, 3), (2, 5), (5, 7), (11, 6), (7, 12), (5, 11), (22, 7)]
    for t in nondyadic:
        assert not q_is_dyadic(t)
        for j in range(9):
            g = gj(t, j)
            assert qlt(g, t)  # D_j contains only dyadic rationals
            assert qlt(qsub(t, g), q_pow2_neg(j))

    # 4. Theorem 1 surjectivity bound t_k < t_0 + 1 (incl. t_0 = 0, 1, 2)
    # and negative check for old false bound t_k <= ceil(t_0).
    bound_checks = 0
    for t in test_times_sorted:
        t0 = gj(t, 0)
        limit_hi = qadd(t0, (1, 1))
        for k in range(7):
            tk = gj(t, k)
            assert qlt(tk, limit_hi), f"t_k={tk} not < t_0+1={limit_hi}"
            bound_checks += 1

    # Old false bound witnesses: ceil(0) = 0 < 1/4, ceil(1) = 1 < 5/4
    for t_bad, exp_t0, exp_t2 in (((1, 3), (0, 1), (1, 4)), ((4, 3), (1, 1), (5, 4))):
        t0 = gj(t_bad, 0)
        t2 = gj(t_bad, 2)
        assert qeq(t0, exp_t0) and qeq(t2, exp_t2)
        ceil_t0 = (qceil_nonneg(t0), 1)
        assert not qle(t2, ceil_t0)  # old bound fails!
        assert qlt(t2, qadd(t0, (1, 1)))  # fixed bound holds!

    # 5. Dyadic reconstruction step from Theorem 1 surjectivity
    # If t = r / 2^k in D_j (k >= j) and t_ell = g_ell(t) for all ell, then t_k == t.
    # Also test strictness: if s < t in D_k, there exists m >= k+1 with s < t - 2^{-m} in D_k.
    dyadic_recon = 0
    for j in range(4):
        for q in build_dj_sample(j, 3, 4):
            if q[0] > 0:
                k = q[1].bit_length() - 1
                if k < j:
                    k = j
                assert qeq(gj(q, k), q)
                assert qeq(gj(gj(q, k), j), gj(q, j))
                # Pick any strictly smaller s in D_k and confirm t - 2^{-m} witness
                s = gj(qsub(q, q_pow2_neg(k + 2)), k)
                assert qlt(s, q)
                m = k + 1
                while not qlt(s, qsub(q, q_pow2_neg(m))):
                    m += 1
                cand = qsub(q, q_pow2_neg(m))
                assert in_dj(cand, k) and qlt(s, cand) and qlt(cand, q)
                dyadic_recon += 1

    return (
        f"SUITE1_DJ_ORDER=PASS nesting={nesting_checks} ord={ordinal_checks} "
        f"floor={floor_checks} coh={coherence_checks} approx={approx_checks} "
        f"back_sim={back_sim_checks} bound={bound_checks} dyadic_recon={dyadic_recon}"
    )


def eval_pwl(segs, t):
    """Evaluate exact piecewise-linear flow defined by (t0, t1, x0, slope) segments."""
    if t[0] == 0:
        return segs[0][2]
    for t0, t1, x0, slope in segs:
        if qle(t0, t) and qle(t, t1):
            dt = qsub(t, t0)
            return qadd(x0, qmul((slope, 1), dt))
    raise AssertionError(f"time {t} out of domain")


def restrict_pwl(segs, t_end):
    """Restrict piecewise-linear flow to [0, t_end]."""
    if t_end[0] == 0:
        return [( (0, 1), (0, 1), segs[0][2], segs[0][3] )]
    out = []
    for t0, t1, x0, slope in segs:
        if qle(t1, t_end):
            out.append((t0, t1, x0, slope))
            if qeq(t1, t_end):
                break
        else:
            out.append((t0, t_end, x0, slope))
            break
    return out


def pwl_equal(s1, s2, max_t):
    """Check equality of two PWL flows on [0, max_t] by testing all breakpoints + endpoints."""
    pts = {(0, 1), max_t}
    for t0, t1, _, _ in s1 + s2:
        if qle(t0, max_t):
            pts.add(t0)
        if qle(t1, max_t):
            pts.add(t1)
    for t in pts:
        if not qeq(eval_pwl(s1, t), eval_pwl(s2, t)):
            return False
    return True


def make_pwl(x0, switches):
    """Build PWL segments from initial x0 and list of (t_end, slope) pairs."""
    segs = []
    cur_t = (0, 1)
    cur_x = x0
    for t_end, slope in switches:
        assert slope in (-1, 1)
        assert qlt(cur_t, t_end)
        segs.append((cur_t, t_end, cur_x, slope))
        cur_x = qadd(cur_x, qmul((slope, 1), qsub(t_end, cur_t)))
        cur_t = t_end
    return segs


def suite2_sawtooth():
    """Verify Theorem 1 Corollary for x' in {-1, 1} flows and non-dyadic endpoint closure."""
    # 1. Concrete flows incl. arbitrary x0 and non-dyadic switch times
    f_pos = make_pwl((0, 1), [((2, 1), 1)])
    f_neg = make_pwl((0, 1), [((2, 1), -1)])
    f_saw = make_pwl((-5, 3), [((1, 3), 1), ((5, 7), -1), ((4, 3), 1), ((2, 1), -1)])
    f_saw_ext = make_pwl((-5, 3), [((1, 3), 1), ((5, 7), -1), ((4, 3), 1), ((2, 1), -1), ((5, 2), 1)])
    f_alt = make_pwl((-5, 3), [((1, 3), 1), ((5, 7), -1), ((4, 3), -1), ((2, 1), 1)])

    sample_pts = sort_rationals([
        (0, 1), (1, 6), (1, 3), (1, 2), (5, 7), (1, 1), (5, 4), (4, 3), (3, 2), (2, 1)
    ])
    lip_checks = 0
    for flow in (f_pos, f_neg, f_saw, f_alt):
        for i in range(len(sample_pts)):
            for j in range(i, len(sample_pts)):
                s1 = sample_pts[i]
                s2 = sample_pts[j]
                dx = qabs(qsub(eval_pwl(flow, s2), eval_pwl(flow, s1)))
                dt = qsub(s2, s1)
                assert qle(dx, dt), f"1-Lipschitz violated: {dx} > {dt}"
                lip_checks += 1
        # Exact variation equals domain length for slopes in {-1, 1}
        var = (0, 1)
        for t0, t1, _, slope in flow:
            dx = qabs(qmul((slope, 1), qsub(t1, t0)))
            assert qeq(dx, qsub(t1, t0))
            var = qadd(var, dx)
        assert qeq(var, flow[-1][1])

    # 2. Verify phi_inf Limit-execution coherence and order reflection (f <= f', f || f')
    max_j = 5
    def phi_inf(flow, t_max):
        return [(gj(t_max, j), restrict_pwl(flow, gj(t_max, j))) for j in range(max_j + 1)]

    h_saw = phi_inf(f_saw, (2, 1))
    h_ext = phi_inf(f_saw_ext, (5, 2))
    h_alt = phi_inf(f_alt, (2, 1))
    h_saw_sub = phi_inf(f_saw, (4, 3))

    coh_checks = 0
    for h in (h_saw, h_ext, h_alt, h_saw_sub):
        for j in range(max_j + 1):
            for k in range(j, max_j + 1):
                tj, sj = h[j]
                tk, sk = h[k]
                assert qeq(gj(tk, j), tj)
                assert pwl_equal(restrict_pwl(sk, tj), sj, tj)
                coh_checks += 1

    # f_saw <= f_saw_ext => phi_inf(f_saw) <= phi_inf(f_saw_ext)
    for j in range(max_j + 1):
        assert qle(h_saw[j][0], h_ext[j][0])
        assert pwl_equal(h_saw[j][1], restrict_pwl(h_ext[j][1], h_saw[j][0]), h_saw[j][0])
    # f_saw_sub <= f_saw
    for j in range(max_j + 1):
        assert qle(h_saw_sub[j][0], h_saw[j][0])
        assert pwl_equal(h_saw_sub[j][1], restrict_pwl(h_saw[j][1], h_saw_sub[j][0]), h_saw_sub[j][0])
    # f_saw and f_alt agree up to 5/7, disagree after 5/7 (at j = 0: g_0(2)=2 -> disagree!)
    assert not pwl_equal(h_saw[0][1], h_alt[0][1], h_saw[0][0])
    # At j = 0, g_0(4/3) = 1 > 5/7, so they already differ at j = 0
    assert pwl_equal(restrict_pwl(f_saw, (5, 7)), restrict_pwl(f_alt, (5, 7)), (5, 7))
    assert not pwl_equal(restrict_pwl(f_saw, (1, 1)), restrict_pwl(f_alt, (1, 1)), (1, 1))

    # 3. Non-dyadic-endpoint closure with switches accumulating at non-dyadic t* = 4/3:
    # Intervals: [t_r, t_{r+1}] where t_r = 4/3 - 2^{-r} (for r >= 0, starting at t_0 = 1/3),
    # alternating slopes +1, -1, +1, -1, ... starting from x(0) = 0 with slope +1 on [0, 1/3].
    # Exact sum of alternating signed lengths from t_0 = 1/3:
    # sum_{r=0}^{inf} (-1)^r * 2^{-(r+1)} = (1/2) / (1 + 1/2) = 1/3!
    # So limit x(4/3) = 1/3 + 1/3 = 2/3.
    t_star = (4, 3)
    assert not q_is_dyadic(t_star)
    x_star = (2, 3)
    switches = [((1, 3), 1)]
    slope = 1
    for r in range(12):
        t_next = qsub(t_star, q_pow2_neg(r + 1))
        switches.append((t_next, slope))
        slope = -slope
    accum_flow = make_pwl((0, 1), switches)
    # Check convergence |x(t_r) - 2/3| <= 2^{-r} and 1-Lipschitz across all r
    for r in range(12):
        tr = qsub(t_star, q_pow2_neg(r))
        xr = eval_pwl(accum_flow, tr)
        err = qabs(qsub(xr, x_star))
        assert qle(err, q_pow2_neg(r))
        # Also verify exact geometric partial sum equals x(t_r)
        exact_err = qnorm(1, 3 * (1 << r))
        assert qeq(err, exact_err)
    # Remark: this accumulating flow has arbitrarily many switches on [0, t*), so it lies
    # in Caratheodory/AC Phi_{+-1} (unique extension x(4/3) = 2/3) while NOT in finite-switch
    # piecewise-C^1 sawtooths.
    assert len(switches) == 13

    return (
        f"SUITE2_SAWTOOTH=PASS lip={lip_checks} coh={coh_checks} "
        f"accum_steps=12 t_star={t_star[0]}/{t_star[1]} x_star={x_star[0]}/{x_star[1]}"
    )


def disc_phi(t, k):
    """phi_k(0|_{[0, t]}) = floor(2^k * t) + 1."""
    return ((t[0] * (1 << k)) // t[1]) + 1


def disc_bond(n):
    """f_{k, k+1}(n) = floor((n - 1) / 2) + 1."""
    return ((n - 1) >> 1) + 1


def disc_bond_iter(n, steps):
    cur = n
    for _ in range(steps):
        cur = disc_bond(cur)
    return cur


def suite3_discretization_double():
    """Verify Section 4 doubling defect H(1/2) vs H'(1/2^-) and D_j elimination."""
    # 1. Verify f_{k, k+1} is order-preserving, backward simulation, and commutes with phi_k
    comm_checks = 0
    for k in range(6):
        max_n = (1 << (k + 1)) + 1
        prev_b = 1
        for n in range(1, max_n + 1):
            b = disc_bond(n)
            assert 1 <= b <= (1 << k) + 1
            assert prev_b <= b
            prev_b = b
        # Backward simulation: for every v <= f(n), there exists n' <= n with f(n') == v
        for n in range(1, max_n + 1):
            fn = disc_bond(n)
            for v in range(1, fn + 1):
                # 2*(v - 1) + 1 maps to v and is <= n
                np = 2 * (v - 1) + 1
                assert np <= n and disc_bond(np) == v
        # Commutativity f_{k, k+1}(phi_{k+1}(t)) == phi_k(t)
        for den in (1, 2, 3, 4, 5, 7, 8, 16, 32):
            for num in range(den + 1):
                t = qnorm(num, den)
                assert disc_bond(disc_phi(t, k + 1)) == disc_phi(t, k)
                comm_checks += 1

    # 2. Construct H(1/2) and H'(1/2^-) for k = 0..8
    max_k = 8
    h_half = [1] + [(1 << (k - 1)) + 1 for k in range(1, max_k + 1)]
    h_left = [1] + [1 << (k - 1) for k in range(1, max_k + 1)]
    assert h_half != h_left
    assert h_half[1:] == [2, 3, 5, 9, 17, 33, 65, 129]
    assert h_left[1:] == [1, 2, 4, 8, 16, 32, 64, 128]
    # Both satisfy coherence clauses (1)-(3)
    for j in range(max_k + 1):
        for k in range(j, max_k + 1):
            assert disc_bond_iter(h_half[k], k - j) == h_half[j]
            assert disc_bond_iter(h_left[k], k - j) == h_left[j]
    # Verify H(1/2) == phi_k(1/2) and H(s) <= H'(1/2^-) < H(1/2) for all s < 1/2
    for k in range(max_k + 1):
        assert h_half[k] == disc_phi((1, 2), k)
    for s in ((0, 1), (1, 4), (1, 3), (3, 8), (127, 256), (499, 1000), (511, 1024)):
        assert qlt(s, (1, 2))
        for k in range(1, max_k + 1):
            assert disc_phi(s, k) <= h_left[k] < h_half[k]

    # 3. Verify D_j eliminates the doubling at t = 1/2 (for n = 2..10)
    elim_checks = 0
    for n in range(2, 11):
        # Candidate t_1 = 1/2 - 2^{-n} in D_1; pick m = n + 1 so t_l >= 1/2 - 2^{-m} in D_1
        t1 = qsub((1, 2), q_pow2_neg(n))
        tm = qsub((1, 2), q_pow2_neg(n + 1))
        assert in_dj(t1, 1) and in_dj(tm, 1)
        assert qlt(t1, tm) and qlt(tm, (1, 2))
        # g_1(tm) == tm > t1, ruling out t_1 < 1/2!
        assert qeq(gj(tm, 1), tm) and not qeq(gj(tm, 1), t1)
        elim_checks += 1
    assert qeq(gj((1, 2), 1), (1, 2))

    return f"SUITE3_DISCRETIZATION_DOUBLE=PASS comm={comm_checks} max_k={max_k} elim={elim_checks}"


def verify_h_prime_limit_clauses(i, max_k, dom_f, f_map, h_tail):
    """Verify all three Limit-execution clauses for H' across 0 <= j <= k <= max_k."""
    # H' = {h_tail[j] : j >= i} U {f_{j, i}(h_tail[i]) : j < i and h_tail[i] in dom(f_{j, i})}
    h_elts = {}
    for j in range(max_k + 1):
        if j >= i:
            h_elts[j] = h_tail[j - i]
        elif (j, i, h_tail[0]) in dom_f:
            h_elts[j] = f_map[(j, i, h_tail[0])]
    # Clause 1: coherence for all j <= k with both defined
    for j in range(max_k + 1):
        for k in range(j, max_k + 1):
            if j in h_elts and k in h_elts:
                assert (j, k, h_elts[k]) in dom_f
                assert f_map[(j, k, h_elts[k])] == h_elts[j]
    # Clause 2: downward closure when w_k in dom(f_{j, k})
    for j in range(max_k + 1):
        for k in range(j, max_k + 1):
            if k in h_elts and (j, k, h_elts[k]) in dom_f:
                assert j in h_elts
                assert f_map[(j, k, h_elts[k])] == h_elts[j]
    # Clause 3: upward existence for all j <= k when w_j in H'
    for j in range(max_k + 1):
        for k in range(j, max_k + 1):
            if j in h_elts:
                assert k in h_elts
    return h_elts


def suite4_thm2_finite_tree():
    """Verify Theorem 2 Case 1 and Case 2 finite-history tree H' gap constructions."""
    # Represent [0, 1] via a finite set of sample rationals including b = 1/2
    # and points approaching b from both sides.
    b = (1, 2)
    left_pts = sort_rationals([(0, 1), (1, 4), (3, 8), (7, 16), (15, 32), (31, 64), (63, 128)])
    right_pts = sort_rationals([(1, 1), (3, 4), (5, 8), (9, 16), (17, 32), (33, 64), (65, 128)])
    all_pts = sort_rationals(left_pts + [b] + right_pts)

    i_idx = 2
    max_k = 6

    # --- Case 1: b in I_0 = [0, 1/2] ---
    # Levels j >= 2: rho_j(s) = 0 if s <= 1/2, else 1 + count of thresholds 1/2 + 2^{-m} (m = 2..j) <= s.
    # Level 0: partial (domain excludes values > 0). Level 1: partial (domain excludes values > 1).
    def rho_case1(j, s):
        if j >= i_idx:
            if qle(s, b):
                return 0
            val = 1
            for m in range(2, j + 1):
                if qle(qadd(b, q_pow2_neg(m)), s):
                    val += 1
            return val
        # Below i_idx, map 0 -> 0; at j=1 map 1 -> 1 (leave >=2 undefined); at j=0 leave >=1 undefined
        r_i = rho_case1(i_idx, s)
        if j == 1:
            return r_i if r_i <= 1 else None
        return 0 if r_i == 0 else None

    def bond_case1(j, k, v):
        if j == k:
            return v
        if j >= i_idx:
            if v == 0:
                return 0
            shifted = v - (k - j)
            return shifted if shifted >= 1 else 1
        vi = bond_case1(i_idx, k, v)
        if j == 1:
            return vi if vi <= 1 else None
        return 0 if vi == 0 else None

    dom1 = set()
    f1 = {}
    for j in range(max_k + 1):
        for k in range(j, max_k + 1):
            max_v = 2 + (k - i_idx) if k >= i_idx else 2
            for v in range(max_v + 1):
                res = bond_case1(j, k, v)
                if res is not None:
                    dom1.add((j, k, v))
                    f1[(j, k, v)] = res
    # Compute v'_j = min {rho_j(s) : s in (b, 1]} for j >= i_idx
    v_prime = [min(rho_case1(j, s) for s in right_pts) for j in range(i_idx, max_k + 1)]
    assert v_prime == [1, 1, 1, 1, 1]
    h1 = verify_h_prime_limit_clauses(i_idx, max_k, dom1, f1, v_prime)
    # Level 0 undefined (since v'_i = 1 not in dom(f_{0,2})), level 1 == 1!
    assert 0 not in h1 and h1[1] == 1
    # Verify rho_i(b) = 0 < 1 = v'_i <= rho_j(s) for all s in (b, 1]
    assert rho_case1(i_idx, b) < h1[i_idx]
    for s in right_pts:
        for j in range(i_idx, max_k + 1):
            assert h1[j] <= rho_case1(j, s)

    # --- Case 2: b not in I_0 = [0, 1/2) ---
    # Levels j >= 2: rho_j(s) = count of thresholds 1/2 - 2^{-m} (m = 2..j) <= s (so < j-1 on [0, b)),
    # and rho_j(s) = j for s >= 1/2 (so rho_i(b) = u_1 = 1 while u_0 = 0 on [0, 1/4)).
    # Make u'_j = max {rho_j(s) : s in [0, b)} = 1 + (j - 2) - 1? Let thresholds be m = 3..j+1 so u'_2 = 0,
    # u'_j = j - 2 for j >= 2, and rho_j(b) = j - 1!
    def rho_case2(j, s):
        if j >= i_idx:
            if qle(b, s):
                return (j - i_idx) + 1
            val = 0
            for m in range(3, j + 1):
                if qle(qsub(b, q_pow2_neg(m)), s):
                    val += 1
            return val
        r_i = rho_case2(i_idx, s)
        if j == 1:
            return r_i if r_i == 0 else None
        return None

    def bond_case2(j, k, v):
        if j == k:
            return v
        if j >= i_idx:
            top_k = (k - i_idx) + 1
            top_j = (j - i_idx) + 1
            if v == top_k:
                return top_j
            cap = j - i_idx
            return v if v <= cap else cap
        vi = bond_case2(i_idx, k, v)
        if j == 1:
            return vi if vi == 0 else None
        return None

    dom2 = set()
    f2 = {}
    for j in range(max_k + 1):
        for k in range(j, max_k + 1):
            max_v = (k - i_idx) + 1 if k >= i_idx else 1
            for v in range(max_v + 1):
                res = bond_case2(j, k, v)
                if res is not None:
                    dom2.add((j, k, v))
                    f2[(j, k, v)] = res
    u_prime = [max(rho_case2(j, s) for s in left_pts) for j in range(i_idx, max_k + 1)]
    assert u_prime == [0, 1, 2, 3, 4]
    h2 = verify_h_prime_limit_clauses(i_idx, max_k, dom2, f2, u_prime)
    assert 0 not in h2 and h2[1] == 0
    assert h2[i_idx] < rho_case2(i_idx, b)
    for s in left_pts:
        for j in range(i_idx, max_k + 1):
            assert rho_case2(j, s) <= h2[j]
    # Also verify commutativity of bonding maps on all_pts
    for j in range(i_idx, max_k + 1):
        for k in range(j, max_k + 1):
            for s in all_pts:
                assert bond_case1(j, k, rho_case1(k, s)) == rho_case1(j, s)
                assert bond_case2(j, k, rho_case2(k, s)) == rho_case2(j, s)

    return (
        f"SUITE4_THM2_FINITE_TREE=PASS case1_vprime={v_prime} case2_uprime={u_prime} "
        f"partial_jlti=OK"
    )


def main():
    signal.alarm(30)
    nodes = ast_audit()
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_dj_order())
    print(suite2_sawtooth())
    print(suite3_discretization_double())
    print(suite4_thm2_finite_tree())
    print("OVERALL=PASS")


if __name__ == "__main__":
    main()
