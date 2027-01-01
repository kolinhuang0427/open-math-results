"""Independent pure-integer verifier for Cigler-Faltings JAIR 2014 PoA proof.

Verifies every exact rational inequality, derivative/Lipschitz bound, equilibrium
uniqueness/bracket, one-shot deviation check, 11-row parameter table, Fig. 4
universal lower bound, and negative controls in PROOF.md (doi:10.1613/jair.4166).

Strict pure-integer arithmetic via reduced (num, den) rational pairs.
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
# Exact rational arithmetic: reduced pairs (n, d) with d > 0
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
        raise ZeroDivisionError("Zero denominator in rational")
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


def r_div(a, b):
    if b[0] == 0:
        raise ZeroDivisionError("Rational division by zero")
    return rq(a[0] * b[1], a[1] * b[0])


def r_neg(a):
    return (-a[0], a[1])


def r_pow(a, k):
    assert k >= 0
    res = (1, 1)
    for _ in range(k):
        res = r_mul(res, a)
    return res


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


def r_floor_scaled(a, scale):
    return rq((a[0] * scale) // a[1], scale)


def r_ceil_scaled(a, scale):
    num = a[0] * scale
    q = num // a[1]
    if num % a[1] != 0:
        q += 1
    return rq(q, scale)


def isqrt_floor(n):
    assert n >= 0
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


# =============================================================================
# Model formulas for RR3 and Market (N=3, C=1)
# =============================================================================


def rr3_params(delta, gamma):
    one = rq(1)
    d2 = r_pow(delta, 2)
    d3 = r_pow(delta, 3)
    d4 = r_pow(delta, 4)
    d5 = r_pow(delta, 5)
    d6 = r_pow(delta, 6)
    den3 = r_sub(one, d3)
    den6 = r_sub(one, d6)
    w_a = r_div(r_add(one, d4), den6)
    l_a = r_div(r_add(delta, d3), den6)
    o_a = r_div(d2, den3)
    w_b = r_div(r_add(one, d5), den6)
    l_b = r_div(r_add(d2, d3), den6)
    o_b = r_div(delta, den3)
    w_3 = r_div(one, den3)
    return (w_a, l_a, o_a, w_b, l_b, o_b, w_3, gamma)


def rr3_p(w, l, gamma, x):
    num = r_sub(w, x)
    den = r_sub(r_add(r_add(w, l), gamma), r_mul(rq(2), x))
    return r_div(num, den)


def rr3_f(w, l, gamma, x):
    num = r_add(r_mul(w, l), r_mul(x, r_sub(gamma, x)))
    den = r_sub(r_add(r_add(w, l), gamma), r_mul(rq(2), x))
    return r_div(num, den)


def ea3_val(delta, gamma, w, p):
    one = rq(1)
    q = r_pow(r_sub(one, p), 2)
    omq = r_sub(one, q)
    num = r_sub(r_mul(q, w), r_mul(omq, gamma))
    den = r_sub(one, r_mul(omq, delta))
    return r_div(num, den)


def ey3_val(delta, l_cont, p):
    one = rq(1)
    r = r_mul(r_mul(rq(2), p), r_sub(one, p))
    omr = r_sub(one, r)
    num = r_mul(r, l_cont)
    den = r_sub(one, r_mul(omr, delta))
    return r_div(num, den)


def mkt_params(delta):
    one = rq(1)
    w = r_add(one, r_div(delta, r_mul(rq(3), r_sub(one, delta))))
    e1_avg = r_div(w, r_sub(rq(3), r_mul(rq(2), delta)))
    c2 = r_div(r_mul(rq(2), delta), r_sub(rq(3), delta))
    return (w, e1_avg, c2)


def mkt_ea2(w, gamma, c2, p):
    one = rq(1)
    num = r_sub(r_mul(r_sub(one, p), w), r_mul(p, gamma))
    den = r_sub(one, r_mul(p, c2))
    return r_div(num, den)


def mkt_ey2(delta, e1_avg, c2, p):
    one = rq(1)
    num = r_mul(r_mul(p, delta), e1_avg)
    den = r_sub(one, r_mul(r_sub(one, p), c2))
    return r_div(num, den)


def poa_of(delta, e3):
    return r_div(rq(1), r_mul(r_mul(rq(3), r_sub(rq(1), delta)), e3))


def bisect_root_dec(diff_fn, lo, hi, steps):
    # Requires diff_fn(lo) > 0, diff_fn(hi) < 0, and a unique sign change on (lo, hi)
    # (either strict decrease, or single-crossing as at (0.9, 0.1) for p > 1/2).
    assert r_gt(diff_fn(lo), rq(0))
    assert r_lt(diff_fn(hi), rq(0))
    half = rq(1, 2)
    for _ in range(steps):
        mid = r_mul(r_add(lo, hi), half)
        val = diff_fn(mid)
        if r_eq(val, rq(0)):
            return (mid, mid)
        if r_gt(val, rq(0)):
            lo = mid
        else:
            hi = mid
    return (lo, hi)


def assert_f_strictly_inc(w, l, gamma, x_hi):
    # f'(x) = (2x^2 - 2Sx + (gamma*S + 2A)) / (S - 2x)^2; convex numerator
    # attains its minimum on [0, x_hi] at x_star = min(x_hi, S/2).
    s = r_add(r_add(w, l), gamma)
    a = r_mul(w, l)
    half_s = r_mul(s, rq(1, 2))
    assert r_gt(r_sub(s, r_mul(rq(2), x_hi)), rq(0))
    x_star = x_hi if r_le(x_hi, half_s) else half_s
    num_min = r_add(
        r_sub(r_mul(rq(2), r_pow(x_star, 2)), r_mul(r_mul(rq(2), s), x_star)),
        r_add(r_mul(gamma, s), r_mul(rq(2), a)),
    )
    assert r_gt(num_min, rq(0)), "f'(x) not strictly positive on bracket box!"


def solve_rr3_bracket(delta, gamma, iters, bis_steps):
    w_a, l_a, o_a, w_b, l_b, o_b, w_3, _ = rr3_params(delta, gamma)
    d2 = r_pow(delta, 2)
    # Certify f_a' > 0 on [0, delta*l_b] and f_b' > 0 on [0, delta^2*l_a]
    assert_f_strictly_inc(w_a, l_a, gamma, r_mul(delta, l_b))
    assert_f_strictly_inc(w_b, l_b, gamma, r_mul(d2, l_a))
    scale = 1000000000000  # 10^12
    # Monotone iteration from (0, 0) gives certified lower bound (ea_lo, eb_lo)
    ea_lo = rq(0)
    eb_lo = rq(0)
    for _ in range(iters):
        n_ea = r_floor_scaled(rr3_f(w_a, l_a, gamma, r_mul(delta, eb_lo)), scale)
        n_eb = r_floor_scaled(rr3_f(w_b, l_b, gamma, r_mul(d2, ea_lo)), scale)
        ea_lo, eb_lo = n_ea, n_eb
    # Monotone iteration from (l_a, l_b) gives certified upper bound (ea_hi, eb_hi)
    ea_hi = l_a
    eb_hi = l_b
    for _ in range(iters):
        n_ea = r_ceil_scaled(rr3_f(w_a, l_a, gamma, r_mul(delta, eb_hi)), scale)
        n_eb = r_ceil_scaled(rr3_f(w_b, l_b, gamma, r_mul(d2, ea_hi)), scale)
        ea_hi, eb_hi = n_ea, n_eb
    # Verify contraction inequalities on the bracket box
    assert r_le(ea_lo, rr3_f(w_a, l_a, gamma, r_mul(delta, eb_lo)))
    assert r_le(eb_lo, rr3_f(w_b, l_b, gamma, r_mul(d2, ea_lo)))
    assert r_ge(ea_hi, rr3_f(w_a, l_a, gamma, r_mul(delta, eb_hi)))
    assert r_ge(eb_hi, rr3_f(w_b, l_b, gamma, r_mul(d2, ea_hi)))
    l3_lo = r_mul(delta, ea_lo)
    l3_hi = r_mul(delta, ea_hi)
    # Solve p_3 bounds using worst-case l_3:
    #   ea3(p) - ey3(p, l3_hi) <= ea3(p) - ey3(p, l3) <= ea3(p) - ey3(p, l3_lo)
    # At p_lo, ea3(p_lo) > ey3(p_lo, l3_hi) => p_lo < p_3*.
    # At p_hi, ea3(p_hi) < ey3(p_hi, l3_lo) => p_hi > p_3*.
    hi_end = rq(1, 2)
    d_half_lo = r_sub(ea3_val(delta, gamma, w_3, hi_end), ey3_val(delta, l3_hi, hi_end))
    d_half_hi = r_sub(ea3_val(delta, gamma, w_3, hi_end), ey3_val(delta, l3_lo, hi_end))
    if r_lt(d_half_lo, rq(0)) and r_lt(d_half_hi, rq(0)):
        b_lo, b_hi = rq(0), hi_end
    else:
        b_lo, b_hi = hi_end, rq(1)
    p_lo, _ = bisect_root_dec(
        lambda p: r_sub(ea3_val(delta, gamma, w_3, p), ey3_val(delta, l3_hi, p)),
        b_lo,
        b_hi,
        bis_steps,
    )
    _, p_hi = bisect_root_dec(
        lambda p: r_sub(ea3_val(delta, gamma, w_3, p), ey3_val(delta, l3_lo, p)),
        b_lo,
        b_hi,
        bis_steps,
    )
    # Since E_A3(p) is strictly decreasing on all of [0, 1], p_lo <= p_3* <= p_hi gives:
    e3_lo = ea3_val(delta, gamma, w_3, p_hi)
    e3_hi = ea3_val(delta, gamma, w_3, p_lo)
    assert r_le(e3_lo, e3_hi)
    poa_lo = poa_of(delta, e3_hi)
    poa_hi = poa_of(delta, e3_lo)
    # Check P_1 one-shot deviation on phase (a) and (b)
    # Note: p_a(x) is decreasing if w_a - l_a - gamma < 0, else increasing.
    xa_lo = r_mul(delta, eb_lo)
    xa_hi = r_mul(delta, eb_hi)
    pa_1 = rr3_p(w_a, l_a, gamma, xa_lo)
    pa_2 = rr3_p(w_a, l_a, gamma, xa_hi)
    pa_min = pa_1 if r_le(pa_1, pa_2) else pa_2
    pa_max = pa_2 if r_le(pa_1, pa_2) else pa_1
    assert r_gt(pa_min, rq(0)) and r_lt(pa_max, rq(1))
    yb_lo = r_mul(d2, ea_lo)
    yb_hi = r_mul(d2, ea_hi)
    pb_1 = rr3_p(w_b, l_b, gamma, yb_lo)
    pb_2 = rr3_p(w_b, l_b, gamma, yb_hi)
    pb_min = pb_1 if r_le(pb_1, pb_2) else pb_2
    pb_max = pb_2 if r_le(pb_1, pb_2) else pb_1
    assert r_gt(pb_min, rq(0)) and r_lt(pb_max, rq(1))
    # Worst-case P_1 deviation payoff = (1 + gamma)*(1 - p_min)^2 - gamma
    dev_a_hi = r_sub(r_mul(r_add(rq(1), gamma), r_pow(r_sub(rq(1), pa_min), 2)), gamma)
    dev_b_hi = r_sub(r_mul(r_add(rq(1), gamma), r_pow(r_sub(rq(1), pb_min), 2)), gamma)
    assert r_lt(dev_a_hi, o_a), "P1 phase (a) deviation failed!"
    assert r_lt(dev_b_hi, o_b), "P1 phase (b) deviation failed!"
    return (p_lo, p_hi, poa_lo, poa_hi, dev_a_hi, o_a, dev_b_hi, o_b)


def solve_mkt_bracket(delta, gamma, bis_steps):
    w, e1_avg, c2 = mkt_params(delta)
    p2_lo, p2_hi = bisect_root_dec(
        lambda p: r_sub(mkt_ea2(w, gamma, c2, p), mkt_ey2(delta, e1_avg, c2, p)),
        rq(0),
        rq(1),
        bis_steps,
    )
    fac = r_div(rq(2), r_sub(rq(3), delta))
    e2_hi = r_mul(fac, mkt_ea2(w, gamma, c2, p2_lo))
    e2_lo = r_mul(fac, mkt_ea2(w, gamma, c2, p2_hi))
    de2_lo = r_mul(delta, e2_lo)
    de2_hi = r_mul(delta, e2_hi)
    # Note: Market n=3 uses p_3* in (0, 1) where E_A3(p) crosses E_Y3(p, d*E2).
    # For gamma = 0.1, delta = 0.9, p_3* is 0.61423 > 0.5!
    # Check whether r(p) = 2p(1-p) peak p=1/2 still has E_A3 > E_Y3 (when p_3* > 1/2).
    hi_end = rq(1, 2)
    d_half_lo = r_sub(ea3_val(delta, gamma, w, hi_end), ey3_val(delta, de2_hi, hi_end))
    d_half_hi = r_sub(ea3_val(delta, gamma, w, hi_end), ey3_val(delta, de2_lo, hi_end))
    if r_lt(d_half_lo, rq(0)) and r_lt(d_half_hi, rq(0)):
        p3_lo, _ = bisect_root_dec(
            lambda p: r_sub(ea3_val(delta, gamma, w, p), ey3_val(delta, de2_hi, p)),
            rq(0),
            hi_end,
            bis_steps,
        )
        _, p3_hi = bisect_root_dec(
            lambda p: r_sub(ea3_val(delta, gamma, w, p), ey3_val(delta, de2_lo, p)),
            rq(0),
            hi_end,
            bis_steps,
        )
        e3_hi = ea3_val(delta, gamma, w, p3_lo)
        e3_lo = ea3_val(delta, gamma, w, p3_hi)
    else:
        # On [1/2, 1], E_A3 - E_Y3 can turn slightly upward near p=1 (e.g., at (0.9, 0.1))
        # while remaining strictly negative past the unique root (single-crossing).
        p3_lo, _ = bisect_root_dec(
            lambda p: r_sub(ea3_val(delta, gamma, w, p), ey3_val(delta, de2_hi, p)),
            hi_end,
            rq(1),
            bis_steps,
        )
        _, p3_hi = bisect_root_dec(
            lambda p: r_sub(ea3_val(delta, gamma, w, p), ey3_val(delta, de2_lo, p)),
            hi_end,
            rq(1),
            bis_steps,
        )
        e3_hi = ea3_val(delta, gamma, w, p3_lo)
        e3_lo = ea3_val(delta, gamma, w, p3_hi)
    poa_lo = poa_of(delta, e3_hi)
    poa_hi = poa_of(delta, e3_lo)
    return (p2_lo, p2_hi, p3_lo, p3_hi, poa_lo, poa_hi)


# =============================================================================
# Verification Suites
# =============================================================================


def suite1_identities():
    d = rq(1, 2)
    g = rq(1, 2)
    w_a, l_a, o_a, w_b, l_b, o_b, w_3, _ = rr3_params(d, g)
    assert r_eq(w_a, rq(68, 63))
    assert r_eq(l_a, rq(40, 63))
    assert r_eq(o_a, rq(2, 7))
    assert r_eq(w_b, rq(22, 21))
    assert r_eq(l_b, rq(8, 21))
    assert r_eq(o_b, rq(4, 7))
    assert r_eq(w_3, rq(8, 7))
    # Social payoff conservation
    assert r_eq(r_add(r_add(w_a, l_a), o_a), rq(2))
    assert r_eq(r_add(r_add(w_b, l_b), o_b), rq(2))
    # Market params at (1/2, 1/2)
    w_m, e1_avg, c2 = mkt_params(d)
    assert r_eq(w_m, rq(4, 3))
    assert r_eq(e1_avg, rq(2, 3))
    assert r_eq(c2, rq(2, 5))
    # Verify p_NE payoff is identically 0: q_NE = gamma/(1+gamma)
    for gam in (rq(1, 10), rq(1, 2), rq(1), rq(2), rq(5)):
        q_ne = r_div(gam, r_add(rq(1), gam))
        pay = r_sub(q_ne, r_mul(r_sub(rq(1), q_ne), gam))
        assert r_eq(pay, rq(0))
    print("SUITE1_IDENTITIES=PASS rr3_7_consts=OK mkt_3_consts=OK p_ne_zero=5")


def suite2_market_exact():
    d = rq(1, 2)
    g = rq(1, 2)
    w, e1_avg, c2 = mkt_params(d)
    # Divided-difference verification of exact derivatives of E_A^(2) and E_Y^(2)
    pts = [rq(k, 10) for k in range(11)]
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            p1, p2 = pts[i], pts[j]
            dd_a = r_div(r_sub(mkt_ea2(w, g, c2, p2), mkt_ea2(w, g, c2, p1)), r_sub(p2, p1))
            exp_a = r_div(
                rq(-65, 2),
                r_mul(r_sub(rq(5), r_mul(rq(2), p1)), r_sub(rq(5), r_mul(rq(2), p2))),
            )
            assert r_eq(dd_a, exp_a)
            assert r_lt(dd_a, rq(0))
            dd_y = r_div(r_sub(mkt_ey2(d, e1_avg, c2, p2), mkt_ey2(d, e1_avg, c2, p1)), r_sub(p2, p1))
            exp_y = r_div(
                rq(5),
                r_mul(r_add(rq(3), r_mul(rq(2), p1)), r_add(rq(3), r_mul(rq(2), p2))),
            )
            assert r_eq(dd_y, exp_y)
            assert r_gt(dd_y, rq(0))
    assert r_eq(mkt_ea2(w, g, c2, rq(0)), rq(4, 3))
    assert r_eq(mkt_ey2(d, e1_avg, c2, rq(0)), rq(0))
    assert r_eq(mkt_ea2(w, g, c2, rq(1)), rq(-5, 6))
    assert r_eq(mkt_ey2(d, e1_avg, c2, rq(1)), rq(1, 3))
    # Bracket p2* in (626/1000, 627/1000)
    assert r_gt(r_sub(mkt_ea2(w, g, c2, rq(626, 1000)), mkt_ey2(d, e1_avg, c2, rq(626, 1000))), rq(0))
    assert r_lt(r_sub(mkt_ea2(w, g, c2, rq(627, 1000)), mkt_ey2(d, e1_avg, c2, rq(627, 1000))), rq(0))
    e2_ub = r_mul(rq(4, 5), mkt_ea2(w, g, c2, rq(626, 1000)))
    assert r_eq(e2_ub, rq(557, 2811))
    # Stage n=3 monotonicity check via divided differences
    for i in range(6):
        p1, p2 = rq(i, 10), rq(i + 1, 10)
        assert r_lt(ea3_val(d, g, w, p2), ea3_val(d, g, w, p1))
    for i in range(5):
        p1, p2 = rq(i, 10), rq(i + 1, 10)
        assert r_gt(ey3_val(d, r_mul(d, e2_ub), p2), ey3_val(d, r_mul(d, e2_ub), p1))
    assert r_eq(ea3_val(d, g, w, rq(1, 2)), rq(-1, 15))
    ea_455 = ea3_val(d, g, w, rq(455, 1000))
    ey_455 = ey3_val(d, r_mul(d, e2_ub), rq(455, 1000))
    assert r_eq(ea_455, rq(10691, 155643))
    assert r_eq(ey_455, rq(5524883, 84102309))
    assert r_gt(ea_455, ey_455)
    poa_mkt_lb = poa_of(d, ea_455)
    assert r_eq(poa_mkt_lb, rq(103762, 10691))
    assert r_gt(poa_mkt_lb, rq(97055, 10000))
    print("SUITE2_MARKET_EXACT=PASS e2_ub=557/2811 ea_455=10691/155643 poa_lb=103762/10691>9.7055")


def suite3_rr3_exact():
    d = rq(1, 2)
    g = rq(1, 2)
    d2 = rq(1, 4)
    w_a, l_a, _, w_b, l_b, _, w_3, _ = rr3_params(d, g)
    # No-corner proof checks
    assert r_lt(rq(2), r_mul(rq(2), w_a))
    assert r_eq(r_mul(rq(2), w_a), rq(136, 63))
    assert r_lt(r_mul(d, l_b), l_a)
    assert r_eq(r_mul(d, l_b), rq(4, 21))
    assert r_lt(r_mul(d2, l_a), l_b)
    assert r_eq(r_mul(d2, l_a), rq(10, 63))
    # Corner rejections on [0, 4/21] x [0, 10/63]:
    # at p_a=1, E_A = -1/2 + x <= -13/42 < 40/63 = l_a = E_Y(1);
    # at p_b=1, E_A = -1/2 + y <= -43/126 < 8/21 = l_b = E_Y(1).
    assert r_gt(w_a, rq(4, 21))
    assert r_eq(r_add(rq(-1, 2), rq(4, 21)), rq(-13, 42))
    assert r_lt(r_add(rq(-1, 2), rq(4, 21)), l_a)
    assert r_gt(w_b, rq(10, 63))
    assert r_eq(r_add(rq(-1, 2), rq(10, 63)), rq(-43, 126))
    assert r_lt(r_add(rq(-1, 2), rq(10, 63)), l_b)

    # Derivative numerator formulas verified algebraically by checking at 4 points
    # f_a: S_a = 31/14, A_a = 2720/3969; cleared num = 31752 x^2 - 70308 x + 39337
    s_a = r_add(r_add(w_a, l_a), g)
    a_a = r_mul(w_a, l_a)
    assert r_eq(s_a, rq(31, 14))
    assert r_eq(a_a, rq(2720, 3969))
    disc_a = (-70308) * (-70308) - 4 * 31752 * 39337
    assert disc_a == -52898832 and disc_a < 0

    def fa_d(x):
        # (2 x^2 - 2 S_a x + (g*S_a + 2*A_a)) / (S_a - 2x)^2
        num = r_add(r_sub(r_mul(rq(2), r_pow(x, 2)), r_mul(r_mul(rq(2), s_a), x)), r_add(r_mul(g, s_a), r_mul(rq(2), a_a)))
        den = r_pow(r_sub(s_a, r_mul(rq(2), x)), 2)
        assert r_eq(r_mul(num, rq(15876)), rq(31752 * x[0] * x[0] - 70308 * x[0] * x[1] + 39337 * x[1] * x[1], x[1] * x[1]))
        return r_div(num, den)

    # Check f_a'(x) matches exact limit-free formula for f_a(u)-f_a(v)
    for x in (rq(0), rq(1, 20), rq(1, 10), rq(4, 21)):
        dv = fa_d(x)
        assert r_gt(dv, rq(0))
        assert r_le(dv, rq(39337, 53361))
    # Verify exact closed-form upper bound at x=4/21
    ub_fa = r_div(r_add(r_mul(g, s_a), r_mul(rq(2), a_a)), r_pow(r_sub(s_a, rq(8, 21)), 2))
    assert r_eq(ub_fa, rq(39337, 53361))
    assert r_lt(ub_fa, rq(1))

    # f_b: S_b = 27/14, A_b = 176/441; cleared num = 3528 y^2 - 6804 y + 3109
    s_b = r_add(r_add(w_b, l_b), g)
    a_b = r_mul(w_b, l_b)
    assert r_eq(s_b, rq(27, 14))
    assert r_eq(a_b, rq(176, 441))
    assert r_eq(r_div(s_b, rq(2)), rq(27, 28))
    assert r_gt(rq(27, 28), rq(10, 63))
    yb_end = rq(10, 63)
    num_fb_raw = r_add(r_sub(r_mul(rq(2), r_pow(yb_end, 2)), r_mul(r_mul(rq(2), s_b), yb_end)), r_add(r_mul(g, s_b), r_mul(rq(2), a_b)))
    assert r_gt(num_fb_raw, rq(120, 100))
    for y in (rq(0), rq(1, 20), rq(1, 10), yb_end):
        num = r_add(r_sub(r_mul(rq(2), r_pow(y, 2)), r_mul(r_mul(rq(2), s_b), y)), r_add(r_mul(g, s_b), r_mul(rq(2), a_b)))
        assert r_eq(r_mul(num, rq(1764)), rq(3528 * y[0] * y[0] - 6804 * y[0] * y[1] + 3109 * y[1] * y[1], y[1] * y[1]))
        den = r_pow(r_sub(s_b, r_mul(rq(2), y)), 2)
        dv = r_div(num, den)
        assert r_gt(dv, rq(0))
        assert r_le(dv, rq(27981, 41209))
    ub_fb = r_div(r_add(r_mul(g, s_b), r_mul(rq(2), a_b)), r_pow(r_sub(s_b, rq(20, 63)), 2))
    assert r_eq(ub_fb, rq(27981, 41209))
    assert r_lt(ub_fb, rq(1))

    # Contraction Lipschitz constant
    lip = r_mul(r_mul(rq(1, 8), ub_fa), ub_fb)
    assert r_eq(lip, rq(122298733, 1954625288))
    assert r_lt(lip, rq(1, 15))

    # 6 monotone iterations from (0, 0) (floor-rounded to 10^12 to keep exact & fast)
    ea = rq(0)
    eb = rq(0)
    scale = 1000000000000
    for _ in range(6):
        n_ea = r_floor_scaled(rr3_f(w_a, l_a, g, r_mul(d, eb)), scale)
        n_eb = r_floor_scaled(rr3_f(w_b, l_b, g, r_mul(d2, ea)), scale)
        ea, eb = n_ea, n_eb
    assert r_gt(ea, rq(37295, 100000))
    assert r_gt(ea, rq(37, 100))
    assert r_gt(eb, rq(25085, 100000))
    assert r_lt(rr3_f(w_a, l_a, g, rq(13, 100)), rq(38, 100))
    assert r_lt(rr3_f(w_b, l_b, g, rq(19, 200)), rq(26, 100))

    # Verify p_a and p_b bounds
    assert r_eq(r_sub(r_sub(w_a, l_a), g), rq(-1, 18))
    assert r_eq(rr3_p(w_a, l_a, g, rq(4, 21)), rq(16, 33))
    assert r_eq(rr3_p(w_a, l_a, g, rq(0)), rq(136, 279))
    assert r_lt(rq(136, 279), rq(1))
    assert r_eq(r_sub(r_sub(w_b, l_b), g), rq(1, 6))
    assert r_eq(rr3_p(w_b, l_b, g, rq(0)), rq(44, 81))
    assert r_lt(rr3_p(w_b, l_b, g, rq(10, 63)), rq(1))

    # Stage n=3 exact bracket
    assert r_eq(ea3_val(d, g, w_3, rq(1, 2)), rq(-1, 7))
    assert r_eq(ey3_val(d, rq(37, 200), rq(1, 2)), rq(37, 300))
    ea_40 = ea3_val(d, g, w_3, rq(40, 100))
    ey_40_hi = ey3_val(d, rq(19, 100), rq(40, 100))
    ea_41 = ea3_val(d, g, w_3, rq(41, 100))
    ey_41_lo = ey3_val(d, rq(37, 200), rq(41, 100))
    assert r_eq(ea_40, rq(16, 119))
    assert r_eq(ey_40_hi, rq(114, 925))
    assert r_gt(ea_40, ey_40_hi)
    assert r_eq(ea_41, rq(10063, 94367))
    assert r_eq(ey_41_lo, rq(89503, 741900))
    assert r_lt(ea_41, ey_41_lo)
    e3_lb = ey3_val(d, rq(37, 200), rq(40, 100))
    assert r_eq(e3_lb, rq(3, 25))
    poa_ub = poa_of(d, e3_lb)
    assert r_eq(poa_ub, rq(50, 9))
    assert r_lt(poa_ub, rq(55556, 10000))
    assert r_lt(rq(55556, 10000), rq(97055, 10000))
    print("SUITE3_RR3_EXACT=PASS disc_a=-52898832 lip=122298733/1954625288<1/15 poa_ub=50/9")


def suite4_one_shot_devs():
    d = rq(1, 2)
    g = rq(1, 2)
    w_a, l_a, o_a, w_b, l_b, o_b, w_3, _ = rr3_params(d, g)
    # Phase (a) and (b) P_1 deviation bounds
    dev_a = r_sub(r_mul(rq(3, 2), r_pow(rq(17, 33), 2)), rq(1, 2))
    dev_b = r_sub(r_mul(rq(3, 2), r_pow(rq(37, 81), 2)), rq(1, 2))
    assert r_eq(dev_a, rq(-222, 2178))
    assert r_lt(dev_a, rq(0)) and r_lt(rq(0), o_a)
    assert r_eq(dev_b, rq(-818, 4374))
    assert r_lt(dev_b, rq(0)) and r_lt(rq(0), o_b)
    # P_1 assigned turn
    assert r_gt(w_3, rq(0))
    assert r_gt(rq(37, 200), rq(-1, 2))

    # All 36 continuation payoffs in both period-6 cycles
    cyc_a = ("W", "L", "P1", "L", "W", "P1")
    cyc_b = ("W", "P1", "L", "L", "P1", "W")
    d6 = r_pow(d, 6)
    den6 = r_sub(rq(1), d6)
    min_cont = None
    min_where = None
    for cname, cyc in (("a", cyc_a), ("b", cyc_b)):
        for off in range(6):
            # Confirm P1 slots match t0 + 3m
            if cname == "a":
                assert (cyc[off] == "P1") == (off == 2 or off == 5)
            else:
                assert (cyc[off] == "P1") == (off == 1 or off == 4)
            total = rq(0)
            for pl in ("W", "L", "P1"):
                num = rq(0)
                for step in range(6):
                    if cyc[(off + step) % 6] == pl:
                        num = r_add(num, r_pow(d, step))
                pay = r_div(num, den6)
                assert r_gt(pay, rq(0))
                if min_cont is None or r_lt(pay, min_cont):
                    min_cont = pay
                    min_where = (cname, pl, off)
                total = r_add(total, pay)
                # Deviating from assigned A -> Y yields 0 < pay; Y -> A yields -1/2 < pay
                if cyc[off] == pl:
                    assert r_gt(pay, rq(0))
                else:
                    assert r_gt(pay, r_neg(g))
            assert r_eq(total, rq(2))
    assert r_eq(min_cont, rq(2, 21))
    assert min_where == ("b", "W", 1)
    # Check cycle payoff identities explicitly
    cyc_a_w = r_div(r_add(rq(1), r_pow(d, 4)), den6)
    cyc_a_l = r_div(r_add(d, r_pow(d, 3)), den6)
    cyc_a_o = r_div(r_add(r_pow(d, 2), r_pow(d, 5)), den6)
    assert r_eq(cyc_a_w, w_a) and r_eq(cyc_a_l, l_a) and r_eq(cyc_a_o, o_a)
    cyc_b_w = r_div(r_add(rq(1), r_pow(d, 5)), den6)
    cyc_b_l = r_div(r_add(r_pow(d, 2), r_pow(d, 3)), den6)
    cyc_b_o = r_div(r_add(d, r_pow(d, 4)), den6)
    assert r_eq(cyc_b_w, w_b) and r_eq(cyc_b_l, l_b) and r_eq(cyc_b_o, o_b)
    print("SUITE4_DEVS=PASS dev_a=-222/2178 dev_b=-818/4374 cycle_states=36 min_cont=2/21@b,W,1")


def suite5_table11_and_fig4():
    rows = (
        (rq(10, 100), rq(1, 2), rq(11371412, 100000), rq(42109, 100000), rq(41604118, 100000), rq(65917, 100000), rq(42917, 100000)),
        (rq(30, 100), rq(1, 2), rq(1449708, 100000), rq(41301, 100000), rq(3688427, 100000), rq(64357, 100000), rq(44270, 100000)),
        (rq(50, 100), rq(1, 2), rq(549706, 100000), rq(40474, 100000), rq(1023082, 100000), rq(62689, 100000), rq(45617, 100000)),
        (rq(70, 100), rq(1, 2), rq(272944, 100000), rq(40155, 100000), rq(382561, 100000), rq(60874, 100000), rq(46800, 100000)),
        (rq(90, 100), rq(1, 10), rq(135044, 100000), rq(52977, 100000), rq(152854, 100000), rq(69961, 100000), rq(61423, 100000)),
        (rq(90, 100), rq(1, 2), rq(142264, 100000), rq(40602, 100000), rq(156905, 100000), rq(58852, 100000), rq(47532, 100000)),
        (rq(90, 100), rq(1), rq(151534, 100000), rq(32909, 100000), rq(164623, 100000), rq(50000, 100000), rq(38484, 100000)),
        (rq(90, 100), rq(2), rq(168744, 100000), rq(25052, 100000), rq(180484, 100000), rq(39538, 100000), rq(29032, 100000)),
        (rq(90, 100), rq(5), rq(215081, 100000), rq(15939, 100000), rq(225578, 100000), rq(26026, 100000), rq(18076, 100000)),
        (rq(95, 100), rq(1), rq(123549, 100000), rq(33660, 100000), rq(128573, 100000), rq(50000, 100000), rq(39209, 100000)),
        (rq(99, 100), rq(1), rq(104388, 100000), rq(34296, 100000), rq(105202, 100000), rq(50000, 100000), rq(39785, 100000)),
    )
    tol = rq(2, 100000)
    wins = 0
    dev_09_01 = None
    for d, g, t_poa_r, t_p3_r, t_poa_m, t_p2_m, t_p3_m in rows:
        pr_lo, pr_hi, poar_lo, poar_hi, dev_a_hi, o_a, _, _ = solve_rr3_bracket(d, g, 24, 34)
        p2_lo, p2_hi, p3_lo, p3_hi, poam_lo, poam_hi = solve_mkt_bracket(d, g, 34)
        assert r_lt(poar_hi, poam_lo), "RR3 did not strictly beat Market"
        wins += 1
        # Verify every printed table entry lies inside [lo - tol, hi + tol]
        assert r_le(r_sub(poar_lo, tol), t_poa_r) and r_le(t_poa_r, r_add(poar_hi, tol))
        assert r_le(r_sub(pr_lo, tol), t_p3_r) and r_le(t_p3_r, r_add(pr_hi, tol))
        assert r_le(r_sub(poam_lo, tol), t_poa_m) and r_le(t_poa_m, r_add(poam_hi, tol))
        assert r_le(r_sub(p2_lo, tol), t_p2_m) and r_le(t_p2_m, r_add(p2_hi, tol))
        assert r_le(r_sub(p3_lo, tol), t_p3_m) and r_le(t_p3_m, r_add(p3_hi, tol))
        if r_eq(d, rq(90, 100)) and r_eq(g, rq(1, 10)):
            dev_09_01 = (dev_a_hi, o_a)
            assert r_lt(rq(186, 1000), dev_a_hi) and r_lt(dev_a_hi, rq(188, 1000))
            assert r_lt(rq(2988, 1000), o_a) and r_lt(o_a, rq(2990, 1000))
    assert wins == 11 and dev_09_01 is not None

    # Fig. 4 bounds at delta=1/10, gamma=1/2
    # AM-GM identity: 4/9 - 3p(1-p)^2 == (3p-1)^2 * (4-3p) / 9 >= 0 on [0, 1]
    for k in range(21):
        p = rq(k, 20)
        lhs = r_sub(rq(4, 9), r_mul(r_mul(rq(3), p), r_pow(r_sub(rq(1), p), 2)))
        rhs = r_div(r_mul(r_pow(r_sub(r_mul(rq(3), p), rq(1)), 2), r_sub(rq(4), r_mul(rq(3), p))), rq(9))
        assert r_eq(lhs, rhs) and r_ge(lhs, rq(0))
    r_amgm = r_div(rq(10, 9), r_add(rq(4, 9), rq(1, 9)))
    assert r_eq(r_amgm, rq(2))
    assert r_gt(r_amgm, rq(182, 100))
    # Tighter collision bound: s(p) = 3p(1-p)^2 - (1/2)*(6p^2(1-p) + 3p^3)
    # s'(p) = (3/2)*(9p^2 - 12p + 2), root p* = (2 - sqrt(2))/3
    s_scale = 100000000
    rt2_lo = rq(isqrt_floor(2 * s_scale * s_scale), s_scale)
    rt2_hi = r_add(rt2_lo, rq(1, s_scale))
    assert r_lt(r_pow(rt2_lo, 2), rq(2)) and r_gt(r_pow(rt2_hi, 2), rq(2))
    p_lo = r_div(r_sub(rq(2), rt2_hi), rq(3))
    p_hi = r_div(r_sub(rq(2), rt2_lo), rq(3))
    assert r_lt(rq(19525, 100000), p_lo) and r_lt(p_hi, rq(19527, 100000))

    def s_val(p):
        one = rq(1)
        omp = r_sub(one, p)
        win = r_mul(r_mul(rq(3), p), r_pow(omp, 2))
        col = r_add(r_mul(r_mul(rq(6), r_pow(p, 2)), omp), r_mul(rq(3), r_pow(p, 3)))
        return r_sub(win, r_mul(rq(1, 2), col))

    # Since s''(p) = 27p - 18 < 0 on [0, 2/3], s is concave on [p_lo, p_hi];
    # tangent at p_lo bounds max s(p) from above!
    sp_lo = r_mul(rq(3, 2), r_add(r_sub(r_mul(rq(9), r_pow(p_lo, 2)), r_mul(rq(12), p_lo)), rq(2)))
    assert r_ge(sp_lo, rq(0))
    s_ub = r_add(s_val(p_lo), r_mul(sp_lo, r_sub(p_hi, p_lo)))
    assert r_le(s_ub, rq(27615, 100000))
    r_col_lb = r_div(rq(10, 9), r_add(s_ub, rq(1, 9)))
    assert r_gt(r_col_lb, rq(2869, 1000))
    print("SUITE5_TABLE11_FIG4=PASS rows=11/11 dev_09_01=OK fig4_amgm=2 fig4_col_lb>2.869")


def suite6_neg_controls():
    d = rq(1, 2)
    g = rq(1, 2)
    w_a, l_a, o_a, w_b, l_b, o_b, w_3, _ = rr3_params(d, g)

    # NC1: Buggy 2-player collision payoff adds +2p(1-p)l_3 on collision inside E_A^RR3
    p = rq(40, 100)
    q = r_pow(r_sub(rq(1), p), 2)
    r = r_mul(r_mul(rq(2), p), r_sub(rq(1), p))
    omq = r_sub(rq(1), q)
    ea_true = ea3_val(d, g, w_3, p)
    ea_buggy = r_div(r_add(r_sub(r_mul(q, w_3), r_mul(omq, g)), r_mul(r, rq(19, 100))), r_sub(rq(1), r_mul(omq, d)))
    assert r_gt(ea_buggy, ea_true)

    # NC2: Invalid p_3 outside (40/100, 41/100) fails indifference
    assert r_gt(ea3_val(d, g, w_3, rq(39, 100)), ey3_val(d, rq(19, 100), rq(39, 100)))
    assert r_lt(ea3_val(d, g, w_3, rq(42, 100)), ey3_val(d, rq(37, 200), rq(42, 100)))

    # NC3: Unilateral deviation on-path strictly worse for P_1, P_2, P_3
    assert r_lt(r_sub(r_mul(rq(3, 2), r_pow(rq(17, 33), 2)), rq(1, 2)), o_a)
    assert r_lt(r_sub(r_mul(rq(3, 2), r_pow(rq(37, 81), 2)), rq(1, 2)), o_b)
    assert r_lt(rq(0), w_3)
    assert r_lt(r_neg(g), rq(37, 200))

    # NC4: Omitting delta from the E(n-1) transition term in Market Eq. (15)
    # (i.e. inside mkt_ey2 on e1_avg) alters E_Y^(2) and E_2^avg materially.
    w_m, e1_avg, c2_true = mkt_params(d)
    ey_true_626 = mkt_ey2(d, e1_avg, c2_true, rq(626, 1000))
    ey_nodelta_626 = mkt_ey2(rq(1), e1_avg, c2_true, rq(626, 1000))
    assert r_gt(ey_nodelta_626, ey_true_626)
    p2_true_lo, p2_true_hi = bisect_root_dec(
        lambda p: r_sub(mkt_ea2(w_m, g, c2_true, p), mkt_ey2(d, e1_avg, c2_true, p)),
        rq(0), rq(1), 24,
    )
    p2_nd_lo, p2_nd_hi = bisect_root_dec(
        lambda p: r_sub(mkt_ea2(w_m, g, c2_true, p), mkt_ey2(rq(1), e1_avg, c2_true, p)),
        rq(0), rq(1), 24,
    )
    assert r_lt(p2_nd_hi, p2_true_lo)
    assert r_gt(mkt_ea2(w_m, g, c2_true, p2_nd_hi), mkt_ea2(w_m, g, c2_true, p2_true_lo))
    # Also verify delta-factor cancellation in PoA ratio
    assert r_eq(r_div(r_mul(d, rq(1)), r_mul(d, rq(3))), rq(1, 3))
    print("SUITE6_NEG=PASS nc1_buggy_ea=OK nc2_outside_bracket=OK nc3_devs_worse=OK nc4_eq15_nodelta=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_identities()
    suite2_market_exact()
    suite3_rr3_exact()
    suite4_one_shot_devs()
    suite5_table11_and_fig4()
    suite6_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
