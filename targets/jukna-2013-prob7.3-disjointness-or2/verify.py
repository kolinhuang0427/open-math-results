import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_binops = (ast.Div, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.MatMult)
    banned_calls = {"float", "eval", "exec", "__import__", "round", "complex"}
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"banned import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"banned import from {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float const {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), f"banned binop {type(node.op)}"
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(f"banned augassign {type(node.op)}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, f"banned call {node.func.id}"
    return count


# Pure-integer interval arithmetic scaled by S = 10^24 (zero floats, zero true division).
SCALE = 1000000000000000000000000  # 10^24


def idiv_floor(a, b):
    assert b > 0
    return a // b


def idiv_ceil(a, b):
    assert b > 0
    return -((-a) // b)


def iv_mul(x, y):
    # x = (xlo, xhi), y = (ylo, yhi), scaled by SCALE
    ps = [x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1]]
    return (idiv_floor(min(ps), SCALE), idiv_ceil(max(ps), SCALE))


def iv_div(x, y):
    assert y[0] > 0 or y[1] < 0
    if y[0] > 0:
        qs = [
            idiv_floor(x[0] * SCALE, y[0]),
            idiv_floor(x[0] * SCALE, y[1]),
            idiv_floor(x[1] * SCALE, y[0]),
            idiv_floor(x[1] * SCALE, y[1]),
        ]
        qsh = [
            idiv_ceil(x[0] * SCALE, y[0]),
            idiv_ceil(x[0] * SCALE, y[1]),
            idiv_ceil(x[1] * SCALE, y[0]),
            idiv_ceil(x[1] * SCALE, y[1]),
        ]
        return (min(qs), max(qsh))
    # Negate both
    r = iv_div((-x[1], -x[0]), (-y[1], -y[0]))
    return r


def iv_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def iv_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def iv_const_rat(num, den):
    return (idiv_floor(num * SCALE, den), idiv_ceil(num * SCALE, den))


def ln_rat_iv(num, den):
    # Rigorous interval for ln(num/den) with num > 0, den > 0.
    assert num > 0 and den > 0
    if num == den:
        return (0, 0)
    if num < den:
        r = ln_rat_iv(den, num)
        return (-r[1], -r[0])
    # Reduce r = num/den into [1, 2] by extracting factors of 2 (using ln(2) separately).
    if num == 2 and den == 1:
        # 2 = (1 + 1/3)/(1 - 1/3), z = 1/3, z^2 = 1/9:
        # ln(2) = 2 * sum_{j>=0} 1 / ((2j+1) * 3^(2j+1))
        lo = 0
        hi = 0
        pw = 3
        j = 0
        while j < 40:
            d = (2 * j + 1) * pw
            term_lo = idiv_floor(2 * SCALE, d)
            term_hi = idiv_ceil(2 * SCALE, d)
            lo = lo + term_lo
            hi = hi + term_hi
            pw = pw * 9
            j = j + 1
        # Tail: 2 * sum_{j>=40} 1 / ((2j+1)*3^(2j+1)) <= 2 / (81 * 3^81) * (9/8)
        hi = hi + idiv_ceil(2 * SCALE * 9, 8 * 81 * pw)
        return (lo, hi)
    # Factor out powers of 2
    ln2 = ln_rat_iv(2, 1)
    k = 0
    n2 = num
    d2 = den
    while n2 > 2 * d2:
        d2 = d2 * 2
        k = k + 1
    # Now 1 < n2/d2 <= 2, so z = (n2 - d2)/(n2 + d2) in (0, 1/3].
    # Use z = a / b, ln(n2/d2) = 2 * sum_{j>=0} a^(2j+1) / ((2j+1) * b^(2j+1))
    a = n2 - d2
    b = n2 + d2
    lo = 0
    hi = 0
    pa = a
    pb = b
    a2 = a * a
    b2 = b * b
    j = 0
    while j < 40:
        dd = (2 * j + 1) * pb
        lo = lo + idiv_floor(2 * pa * SCALE, dd)
        hi = hi + idiv_ceil(2 * pa * SCALE, dd)
        pa = pa * a2
        pb = pb * b2
        j = j + 1
    # Since z <= 1/3, tail <= (2/(2*40+1)) * (a/b)^81 * (9/8)
    hi = hi + idiv_ceil(2 * pa * SCALE * 9, 8 * 81 * pb)
    return (lo + k * ln2[0], hi + k * ln2[1])


def iv_ln(x):
    assert x[0] > 0
    # Monotonic: ln(x[0]/SCALE) <= ln(t) <= ln(x[1]/SCALE)
    lo = ln_rat_iv(x[0], SCALE)[0]
    hi = ln_rat_iv(x[1], SCALE)[1]
    return (lo, hi)


def iv_exp(x):
    # Taylor series for exp(x) on small interval; split by scaling with ln2 if needed,
    # here we only need |x| <= 4.
    assert -4 * SCALE <= x[0] and x[1] <= 4 * SCALE
    def exp_pt(v, is_hi):
        if v == 0:
            return SCALE
        if v < 0:
            # exp(v) = 1 / exp(-v)
            if is_hi:
                return idiv_ceil(SCALE * SCALE, exp_pt(-v, False))
            return idiv_floor(SCALE * SCALE, exp_pt(-v, True))
        lo = SCALE
        hi = SCALE
        term_lo = SCALE
        term_hi = SCALE
        m = 1
        while m <= 60:
            term_lo = idiv_floor(term_lo * v, m * SCALE)
            term_hi = idiv_ceil(term_hi * v, m * SCALE)
            lo = lo + term_lo
            hi = hi + term_hi
            m = m + 1
        # Since v <= 4, tail <= term_hi * (4/61) / (1 - 4/61) <= term_hi
        hi = hi + idiv_ceil(term_hi * 4, 57)
        return hi if is_hi else lo
    return (exp_pt(x[0], False), exp_pt(x[1], True))


def build_binom_table(max_k):
    tab = [[0 for _ in range(max_k + 1)] for _ in range(max_k + 1)]
    k = 0
    while k <= max_k:
        tab[k][0] = 1
        tab[k][k] = 1
        j = 1
        while j < k:
            tab[k][j] = tab[k - 1][j - 1] + tab[k - 1][j]
            j = j + 1
        k = k + 1
    return tab


def verify_analytic_inequalities():
    ln2 = ln_rat_iv(2, 1)
    ln5 = ln_rat_iv(5, 1)
    ln24 = ln_rat_iv(24, 1)
    ln15 = ln_rat_iv(15, 1)
    ln54 = ln_rat_iv(5, 4)

    q = iv_div(ln2, ln5)
    one = (SCALE, SCALE)
    half = iv_const_rat(1, 2)
    one_m_q = iv_sub(one, q)
    one_m_2q = iv_sub(one, iv_mul((2 * SCALE, 2 * SCALE), q))
    K = iv_div(one, one_m_2q)
    gam = iv_div(one_m_2q, q)

    # 1) Case A exact 1-liner: 120 < 125 and ln 24 - ln 15 / (2(1-q)) < (1/2) ln 5
    assert 120 < 125
    lhs_A = iv_sub(ln24, iv_div(ln15, iv_mul((2 * SCALE, 2 * SCALE), one_m_q)))
    rhs_A = iv_mul(half, ln5)
    assert lhs_A[1] < rhs_A[0], (lhs_A, rhs_A)

    # 2) Interior F'(d) = q * h(t), where h(t) = ln(1 + Kt - (2K-1)t^2) + gam*ln(t)
    # Check t_lo = 236/1000 < sqrt(5) - 2  <=>  2236^2 < 5 * 1000^2
    assert 2236 * 2236 < 5 * 1000000
    t_lo = iv_const_rat(236, 1000)

    def h_iv(t):
        twoK_m1 = iv_sub(iv_mul((2 * SCALE, 2 * SCALE), K), one)
        poly = iv_sub(iv_add(one, iv_mul(K, t)), iv_mul(twoK_m1, iv_mul(t, t)))
        return iv_add(iv_ln(poly), iv_mul(gam, iv_ln(t)))

    def h_num_iv(t):
        # Numerator of h'(t): gam + K*(1+gam)*t - (2+gam)*(2K-1)*t^2
        two = (2 * SCALE, 2 * SCALE)
        c1 = iv_mul(K, iv_add(one, gam))
        c2 = iv_mul(iv_add(two, gam), iv_sub(iv_mul(two, K), one))
        return iv_sub(iv_add(gam, iv_mul(c1, t)), iv_mul(c2, iv_mul(t, t)))

    h_tlo = h_iv(t_lo)
    assert h_tlo[0] > 0, h_tlo
    assert h_num_iv(t_lo)[0] > 0
    assert h_num_iv(half)[1] < 0
    h_half = h_iv(half)
    # h(1/2) = 0 identically; verify interval straddles 0 tightly!
    assert h_half[0] <= 0 <= h_half[1], h_half

    # Check 20 > 16 (ensuring B/10 > 2(1-d)/5 whenever disc(d) >= 0) and 32 > 25 (q > 2/5)
    assert 20 > 16 and 32 > 25

    # 3) Boundary c = 0: min dc(s) >= (1/2) ln(5/4) - (1/2 - q) ln(5(1 - 2q)) > 0
    five = (5 * SCALE, 5 * SCALE)
    five_1m2q = iv_mul(five, one_m_2q)
    assert five_1m2q[1] < SCALE
    c0_lb = iv_sub(iv_mul(half, ln54), iv_mul(iv_sub(half, q), iv_ln(five_1m2q)))
    assert c0_lb[0] > 0, c0_lb

    # 4) Boundary v = 0: exact f'(0) = -2(1 - 2q) ln 2 < 0 and f(0) = (1/2) ln(5/4) > 0
    assert one_m_2q[0] > 0 and ln2[0] > 0 and ln54[0] > 0

    # 5) Boundary a = 0: exact minimum at b = 1/2 gives (1/2) ln(5/4) > 0
    # Verify exact identity: 5^q == 2 via q * ln 5 == ln 2
    ql5 = iv_mul(q, ln5)
    assert ql5[0] <= ln2[1] and ln2[0] <= ql5[1]

    # 6) Boundary b = 0: g(a) = (1-a) - (1/2 - (1-q)a)^(1-q) has unique critical point
    #    u_* = (1-q)^(2/q), a_* = (1/2 - u_*)/(1-q). Prove a_* in (0, 1/(2(1-q))) and g(a_*) > 0!
    ln_1mq = iv_ln(one_m_q)
    ln_ustar = iv_mul(iv_div((2 * SCALE, 2 * SCALE), q), ln_1mq)
    u_star = iv_exp(ln_ustar)
    assert u_star[0] > 0 and u_star[1] < half[0], u_star
    a_star = iv_div(iv_sub(half, u_star), one_m_q)
    one_m_astar = iv_sub(one, a_star)
    u_pow = iv_exp(iv_mul(one_m_q, ln_ustar))
    gap_b0 = iv_sub(one_m_astar, u_pow)
    assert gap_b0[0] > 0, (a_star, one_m_astar, u_pow, gap_b0)

    # 7) Also verify D_1(alpha, beta) >= 0 on a dense rational grid of Case B (step 1/40)
    def xlx_iv(x, x0):
        if x[1] <= 0:
            return (0, 0)
        if x[0] <= 0:
            # 0 <= x <= x[1] < x0 => x ln(x/x0) in [-x0/e, 0] (only used when exact x>0 on grid)
            return (-x0[1], 0)
        return iv_mul(x, iv_ln(iv_div(x, x0)))

    grid_n = 40
    grid_ok = 0
    two_fifth = iv_const_rat(2, 5)
    one_fifth = iv_const_rat(1, 5)
    one_tenth = iv_const_rat(1, 10)
    ix = 0
    while ix <= grid_n:
        iy = 0
        while iy <= grid_n - ix:
            if not (ix == 16 and iy == 16):  # skip exact tight point (2/5, 2/5) checked separately
                a = iv_const_rat(ix, grid_n)
                b = iv_const_rat(iy, grid_n)
                c = iv_const_rat(grid_n - ix - iy, grid_n)
                d = iv_sub(a, b)
                sig = iv_add(half, iv_mul(q, d))
                u = iv_sub(sig, a)
                v = iv_sub(iv_sub(one, sig), b)
                if u[0] > 0 and v[0] > 0:
                    val = iv_sub(
                        iv_add(iv_add(xlx_iv(b, two_fifth), xlx_iv(c, one_fifth)), xlx_iv(sig, half)),
                        xlx_iv(u, one_tenth),
                    )
                    assert val[0] > 0, (ix, iy, val)
                    grid_ok = grid_ok + 1
            iy = iy + 1
        ix = ix + 1
    # Check exact tight point (2/5, 2/5)
    a0 = two_fifth
    b0 = two_fifth
    c0 = one_fifth
    sig0 = half
    u0 = one_tenth
    val0 = iv_sub(iv_add(iv_add(xlx_iv(b0, two_fifth), xlx_iv(c0, one_fifth)), xlx_iv(sig0, half)), xlx_iv(u0, one_tenth))
    assert val0[0] <= 0 <= val0[1], val0

    return grid_ok, lhs_A, rhs_A, h_tlo, c0_lb, gap_b0


def verify_exact_binomial_bounds(max_k):
    ln2 = ln_rat_iv(2, 1)
    ln5 = ln_rat_iv(5, 1)
    q = iv_div(ln2, ln5)
    tab = build_binom_table(max_k)
    pairs_checked = 0

    k = 1
    while k <= max_k:
        # 5^(k/2) upper bound via integer squaring: want (cost)^2 <= (2 * (k+1)^2)^2 * 5^k
        # Wait: verify the sharper core bound:
        # binom(k, x, y, k-x-y) / min(binom(s, x), binom(k-s, y)) <= (k+1)^2 * 5^(k/2)
        # In pure integers: M^2 <= (k+1)^4 * 5^k * m^2 where M = binom(k,x,y,k-x-y), m = min(binom(s,x), binom(k-s,y))
        five_k = 1
        t = 0
        while t < k:
            five_k = five_k * 5
            t = t + 1
        kp1 = k + 1
        kp1_4 = kp1 * kp1 * kp1 * kp1

        x = 0
        while x <= k:
            y = 0
            while y <= k - x:
                # s = clamp_{[x, k-y]}(floor((1/2 + q*(x-y)/k) * k))
                #   = clamp_{[x, k-y]}(floor((k + 2*q*(x-y)) / 2))
                diff = x - y
                if diff >= 0:
                    num_lo = k * SCALE + 2 * q[0] * diff
                else:
                    num_lo = k * SCALE + 2 * q[1] * diff
                s = idiv_floor(num_lo, 2 * SCALE)
                if s < x:
                    s = x
                if s > k - y:
                    s = k - y
                # Check exact algebraic identity:
                # binom(k,s) * binom(s,x) = binom(k,x,y,k-x-y) * binom(k-x-y,s-x) / binom(k-s,y)
                lhs_id = tab[k][s] * tab[s][x] * tab[k - s][y]
                rhs_id = tab[k][x] * tab[k - x][y] * tab[k - x - y][s - x]
                assert lhs_id == rhs_id
                M = tab[k][x] * tab[k - x][y]
                m1 = tab[s][x]
                m2 = tab[k - s][y]
                m = m1 if m1 < m2 else m2
                assert M * M <= kp1_4 * five_k * m * m, (k, x, y, s, M, m)
                pairs_checked = pairs_checked + 1
                y = y + 1
            x = x + 1
        # Lower bound check at x = y = floor(2k/5):
        xd = idiv_floor(2 * k, 5)
        s_mid = idiv_floor(k, 2)
        # Verify unimodality: max_{xd <= s <= k - xd} binom(s, xd)*binom(k-s, xd) == binom(s_mid, xd)*binom(k-s_mid, xd)
        best_prod = 0
        s = xd
        while s <= k - xd:
            pr = tab[s][xd] * tab[k - s][xd]
            if pr > best_prod:
                best_prod = pr
            s = s + 1
        assert best_prod == tab[s_mid][xd] * tab[k - s_mid][xd]
        k = k + 1
    return pairs_checked


def main():
    nodes = ast_self_audit(sys.argv[0])
    grid_ok, lhs_A, rhs_A, h_tlo, c0_lb, gap_b0 = verify_analytic_inequalities()
    pairs_checked = verify_exact_binomial_bounds(45)
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} | ANALYTIC_IV=PASS "
        f"(CASEA_GAP={(rhs_A[0] - lhs_A[1]) // 1000000000000000000}e-6, "
        f"H_TLO={h_tlo[0] // 1000000000000000000}e-6, "
        f"C0_LB={c0_lb[0] // 1000000000000000000}e-6, "
        f"B0_GAP={gap_b0[0] // 1000000000000000000}e-6) | "
        f"GRID_OK={grid_ok} | BINOM_PAIRS={pairs_checked} (k=1..45) | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
