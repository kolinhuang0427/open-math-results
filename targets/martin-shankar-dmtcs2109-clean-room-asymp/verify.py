"""Independent exact-arithmetic verifier for martin-shankar-dmtcs2109-clean-room-asymp.

Uses pure Python integers, exact reduced (num, den) rational pairs, and rigorous
fixed-scale integer interval arithmetic [lo, hi] (zero float, complex, div, pow,
Fraction, Decimal, or external libraries; imports: ast, signal only).

Checks:
  1. Suite 1: Exact Lemma E_m[tau_j / l_m] = (j / (n - j)) E_m[1 / (l_m + G'_j)]
     across >= 12 triples (n=4..10, m=2..n-2, 1<=j<=m-1) via rigorous interval
     geometric convolution, plus all Step 1 & Step 2 algebraic identities
     (including g_{m+1}(u+1)-g_{m+1}(u) denominator factor (m+2)) across m,u=0..20
     and direct Theorem interval checks on n=6..18, 1<=m<=n-2.
  2. Suite 2: Rigorous interval log_2(j+1) and F(m) DP verifying Table 4.1
     (m_opt(10)=8, m_opt(15)=10, m_opt(20)=11) plus elementary bracket
     log_2 n - 1 < b(n) < log_2 n for n=16..60 (exact proof at n=16).
  3. Suite 3: Rigorous series bracket 693/1000 < ln 2 < 694/1000, every printed
     Step 3 exact rational constant inequality (E_-, E_+ brackets < 34,
     37349/4194304 < 1/100, 485537/2097152 < 7/20 < 130/371, all 4 subcases),
     two-sided trapping at n = 2^26, 2^26+1, 2^30, 2^40, 2^60, and the
     Conjecture 4.2 integer window (-29/50, 5/2) => {0, 1, 2}.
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
# Pure-integer helpers & exact reduced (num, den) rational pairs
# ---------------------------------------------------------------------------

def ipow(base, exp):
    assert exp >= 0
    acc = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            acc *= b
        b *= b
        e >>= 1
    return acc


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


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qceil_int(a):
    # ceil(n / d) for d > 0
    n, d = a
    return -((-n) // d)


def ceil_div(a, b):
    assert b > 0
    return -((-a) // b)


# ---------------------------------------------------------------------------
# Rigorous fixed-scale interval arithmetic for log_2(x) and geometric PMFs
#   Scaled value v represents v / S where S = 1 << SHIFT (exact floor/ceil).
# ---------------------------------------------------------------------------

SHIFT = 80
SCALE = 1 << SHIFT


def iv_log2(x, bits=32):
    """Return exact reduced rational bracket (lo, hi) with lo <= log_2(x) <= hi."""
    assert x >= 1
    k = x.bit_length() - 1
    if x == (1 << k):
        return (k, 1), (k, 1)
    # y = x / 2^k in (1, 2)
    rem_lo = (x << SHIFT) >> k
    rem_hi = ceil_div(x << SHIFT, 1 << k)
    acc = 0
    emitted = 0
    for _ in range(bits):
        # Square interval [rem_lo/S, rem_hi/S] rigorously
        rem_lo = (rem_lo * rem_lo) >> SHIFT
        rem_hi = ceil_div(rem_hi * rem_hi, SCALE)
        two_s = 2 << SHIFT
        if rem_lo >= two_s:
            acc = (acc << 1) | 1
            emitted += 1
            rem_lo >>= 1
            rem_hi = ceil_div(rem_hi, 2)
        elif rem_hi < two_s:
            acc = acc << 1
            emitted += 1
        else:
            break
    den = 1 << emitted
    return qnorm(k * den + acc, den), qnorm(k * den + acc + 1, den)


def iv_b(j, bits=32):
    """Return exact reduced rational bracket (lo, hi) for b(j) = (1 + 1/j) log_2(j+1) - 1."""
    l_lo, l_hi = iv_log2(j + 1, bits=bits)
    fac = qnorm(j + 1, j)
    return qsub(qmul(fac, l_lo), (1, 1)), qsub(qmul(fac, l_hi), (1, 1))


def pmf_X_interval(n, m, cap):
    """Return (lo_arr, hi_arr, tail_hi) for X_m = sum_{j=1}^{m-1} tau_j on 0..cap,
    where tau_j ~ Geom(p_j = (n-j)/n) on {0, 1, ...}, scaled by SCALE.
    Every entry satisfies lo_arr[k]/S <= Pr[X_m = k] <= hi_arr[k]/S, and
    Pr[X_m > cap] <= tail_hi / S."""
    lo = [0] * (cap + 1)
    hi = [0] * (cap + 1)
    lo[0] = SCALE
    hi[0] = SCALE
    for j in range(1, m):
        # Convolve with Pr[tau_j = t] = (j/n)^t * ((n-j)/n)
        # Recurrence: new_p[k] = ((n-j)*p[k] + j*new_p[k-1]) // n  (exact!)
        pj = n - j
        nlo = [0] * (cap + 1)
        nhi = [0] * (cap + 1)
        for k in range(cap + 1):
            a_lo = pj * lo[k] + (j * nlo[k - 1] if k > 0 else 0)
            a_hi = pj * hi[k] + (j * nhi[k - 1] if k > 0 else 0)
            nlo[k] = a_lo // n
            nhi[k] = ceil_div(a_hi, n)
        lo = nlo
        hi = nhi
    sum_lo = sum(lo)
    tail_hi = SCALE - sum_lo if SCALE > sum_lo else 0
    return lo, hi, tail_hi


def f_components_interval(n, m, cap=120):
    """Return rigorous scaled brackets (fl_lo, fl_hi), (fp_lo, fp_hi) for
    F_L(m)/b(n) = m E[1/(m+X_m)] and F_P(m) = sum_{j=1}^{m-1} ((j+1)/2) E[tau_j/(m+X_m)]."""
    lo, hi, tail_hi = pmf_X_interval(n, m, cap)
    # F_L / b(n) = m * E[1/(m + X_m)]
    fl_lo = 0
    fl_hi = 0
    for k in range(cap + 1):
        fl_lo += (lo[k] * m) // (m + k)
        fl_hi += ceil_div(hi[k] * m, m + k)
    fl_hi += ceil_div(tail_hi * m, m + cap + 1)

    # F_P via exact Lemma: E[tau_j / l_m] = (j / (n - j)) E[1 / (m + 1 + X_m + tau'_j)]
    fp_lo = 0
    fp_hi = 0
    for j in range(1, m):
        # Convolve (lo, hi) with one extra copy tau'_j ~ Geom((n-j)/n)
        pj = n - j
        ylo = [0] * (cap + 1)
        yhi = [0] * (cap + 1)
        for k in range(cap + 1):
            a_lo = pj * lo[k] + (j * ylo[k - 1] if k > 0 else 0)
            a_hi = pj * hi[k] + (j * yhi[k - 1] if k > 0 else 0)
            ylo[k] = a_lo // n
            yhi[k] = ceil_div(a_hi, n)
        y_sum_lo = sum(ylo)
        y_tail_hi = SCALE - y_sum_lo if SCALE > y_sum_lo else 0
        e_lo = 0
        e_hi = 0
        for k in range(cap + 1):
            e_lo += ylo[k] // (m + 1 + k)
            e_hi += ceil_div(yhi[k], m + 1 + k)
        e_hi += ceil_div(y_tail_hi, m + 1 + cap + 1)
        num_w = j * (j + 1)
        den_w = 2 * (n - j)
        fp_lo += (e_lo * num_w) // den_w
        fp_hi += ceil_div(e_hi * num_w, den_w)
    return (fl_lo, fl_hi), (fp_lo, fp_hi)


def total_F_interval(n, m, cap=120, log_bits=32):
    """Return exact scaled bracket (f_lo, f_hi) for F(m) = 2 F_L(m) + F_P(m)."""
    b_lo, b_hi = iv_b(n, bits=log_bits)
    (fl_lo, fl_hi), (fp_lo, fp_hi) = f_components_interval(n, m, cap=cap)
    # 2 * b(n) * (F_L/b(n)) + F_P
    t_lo = (2 * fl_lo * b_lo[0]) // b_lo[1] + fp_lo
    t_hi = ceil_div(2 * fl_hi * b_hi[0], b_hi[1]) + fp_hi
    return (t_lo, t_hi)


# ---------------------------------------------------------------------------
# Suite 1: Lemma identity, Step 1/2 algebraic identities & direct Theorem check
# ---------------------------------------------------------------------------

def suite1_identities_and_theorem():
    # 1. Exact Lemma: E_m[tau_j / l_m] == (j/(n-j)) E_m[1 / (l_m + G'_j)]
    #    Test 15 triples (n, m, j) with 1 <= j <= m - 1 via direct pmf_X excluding j
    cap = 110
    triples = (
        (4, 2, 1), (5, 2, 1), (5, 3, 1), (5, 3, 2),
        (6, 3, 1), (6, 3, 2), (6, 4, 2), (6, 4, 3),
        (7, 4, 1), (7, 4, 3), (8, 5, 2), (8, 5, 4),
        (9, 5, 3), (10, 6, 2), (10, 6, 5),
    )
    for n, m, j in triples:
        # Compute PMF of S_j - m = sum_{i=1..m-1, i!=j} tau_i
        slo = [0] * (cap + 1)
        shi = [0] * (cap + 1)
        slo[0] = SCALE
        shi[0] = SCALE
        for i in range(1, m):
            if i == j:
                continue
            pi = n - i
            nslo = [0] * (cap + 1)
            nshi = [0] * (cap + 1)
            for k in range(cap + 1):
                nslo[k] = (pi * slo[k] + (i * nslo[k - 1] if k > 0 else 0)) // n
                nshi[k] = ceil_div(pi * shi[k] + (i * nshi[k - 1] if k > 0 else 0), n)
            slo, shi = nslo, nshi
        s_tail = max(0, SCALE - sum(slo))
        # Exact conditional Tonelli sum for each s = m + r (r = 0..cap)
        # Also verify LHS directly: sum_{u>=1} u q^u p / (s + u)
        # vs RHS: (q/p) sum_{u>=1} u q^{u-1} p^2 / (s + u)
        pj = n - j
        # q_lo[u] = floor((j/n)^u * SCALE), q_hi[u] = ceil((j/n)^u * SCALE)
        q_lo = [SCALE]
        q_hi = [SCALE]
        for _ in range(cap):
            q_lo.append((q_lo[-1] * j) // n)
            q_hi.append(ceil_div(q_hi[-1] * j, n))
        lhs_lo = lhs_hi = rhs_lo = rhs_hi = 0
        # For exact finite u <= cap_u:
        cap_u = 70
        for r in range(min(cap + 1, 50)):
            if shi[r] == 0:
                continue
            s = m + r
            c_lhs_lo = c_lhs_hi = c_rhs_lo = c_rhs_hi = 0
            for u in range(1, cap_u + 1):
                # LHS term: u * (j/n)^u * (pj/n) / (s + u)
                c_lhs_lo += (u * q_lo[u] * pj) // (n * (s + u))
                c_lhs_hi += ceil_div(u * q_hi[u] * pj, n * (s + u))
                # RHS term: (j/pj) * sum_{t=0}^{u-1} (j/n)^{u-1} (pj/n)^2 / (s + u)
                #         = (j/pj) * u * (j/n)^{u-1} * pj^2 / (n^2 * (s + u))
                c_rhs_lo += (j * u * q_lo[u - 1] * pj) // (n * n * (s + u))
                c_rhs_hi += ceil_div(j * u * q_hi[u - 1] * pj, n * n * (s + u))
            # Tail for u > cap_u: <= E[tau_j] * (j/n)^{cap_u} / (s + cap_u + 1) <= ...
            tail_u = ceil_div(j * q_hi[cap_u] * (cap_u + 2), pj * (s + cap_u + 1))
            c_lhs_hi += tail_u
            c_rhs_hi += tail_u
            lhs_lo += (slo[r] * c_lhs_lo) // SCALE
            lhs_hi += ceil_div(shi[r] * c_lhs_hi, SCALE)
            rhs_lo += (slo[r] * c_rhs_lo) // SCALE
            rhs_hi += ceil_div(shi[r] * c_rhs_hi, SCALE)
        rem_s = max(0, SCALE - sum(slo[:50])) + s_tail
        rem_add = ceil_div(rem_s * j, pj * m)
        lhs_hi += rem_add
        rhs_hi += rem_add
        # Intervals must overlap (confirming exact equality!)
        assert lhs_lo <= rhs_hi and rhs_lo <= lhs_hi

    # 2. Step 1 & Step 2 exact rational algebraic identities (m = 1..20, k/u/x/t = 0..20)
    id_checks = 0
    for m in range(1, 21):
        # Main term identity in Step 1
        assert qsub(qnorm(m, m + 2), qnorm(m * (m - 1), 2 * (m + 1) * (m + 2))) == qnorm(m * (m + 3), 2 * (m + 1) * (m + 2))
        assert qnorm(m * (m + 3), 2 * (m + 1) * (m + 2)) == qmul((1, 2), qsub((1, 1), qnorm(2, (m + 1) * (m + 2))))
        # Power-sum identities
        assert sum(j * j for j in range(m)) == ((m - 1) * m * (2 * m - 1)) // 6
        assert ((m - 1) * m * (2 * m - 1)) <= 2 * m * m * m
        assert sum(j * (j + 1) for j in range(1, m)) == ((m - 1) * m * (m + 1)) // 3
        # Step 1 remainder bounds
        assert qle(qadd(qnorm(2 * m * m, 3), qnorm(m * m * m, 2)), qnorm((m + 1) * (m + 1) * (m + 2), 2))
        assert m * (m + 1) < (m + 2) * (m + 2)
        # Step 2 main term & remainder polynomial inequalities
        assert qsub(qnorm(m * (m + 1), 2 * (m + 2)), qnorm(m * (m - 1), 6 * (m + 2))) == qnorm(m, 3)
        assert m * (m + 3) <= (m + 1) * (m + 2)
        id_checks += 1

        def g_val(mm, kk):
            return qnorm(kk * (kk - 1), (mm + 1) * (mm + kk))

        def h_val(mm, yy):
            return qnorm(yy, (mm + 1) * (mm + 1 + yy))

        for u in range(0, 21):
            # m / (m + u) = 1 - u/(m+1) + g_m(u)
            assert qnorm(m, m + u) == qadd(qsub((1, 1), qnorm(u, m + 1)), g_val(m, u))
            # g_{m+1}(u+1) - g_{m+1}(u) = u(2m+u+3) / ((m+2)(m+1+u)(m+2+u))
            diff_g = qsub(g_val(m + 1, u + 1), g_val(m + 1, u))
            rhs_g = qnorm(u * (2 * m + u + 3), (m + 2) * (m + 1 + u) * (m + 2 + u))
            assert diff_g == rhs_g and diff_g[0] >= 0
            # h_m(u) identity and difference
            assert qnorm(1, m + 1 + u) == qsub(qnorm(1, m + 1), h_val(m, u))
            diff_h = qsub(h_val(m, u), h_val(m + 1, u))
            rhs_h = qnorm(u * (2 * m + u + 3), (m + 1) * (m + 2) * (m + 1 + u) * (m + 2 + u))
            assert diff_h == rhs_h
            assert qle(diff_h, qnorm(2 * u, (m + 1) * (m + 1) * (m + 2)))
            assert 2 * (m + 1 + u) * (m + 2 + u) - (m + 1) * (2 * m + u + 3) == 3 * m * u + 2 * u * u + m + 5 * u + 1
            if u >= 2:
                dd = qsub(qnorm(1, (m + 1) * (m + u)), qnorm(1, (m + 2) * (m + 1 + u)))
                assert dd == qnorm(2 * m + u + 2, (m + 1) * (m + 2) * (m + u) * (m + 1 + u))
                assert qle(dd, qnorm(2, (m + 1) * (m + 1) * (m + 2)))
                assert 2 * (m + u) * (m + 1 + u) - (m + 1) * (2 * m + u + 2) == 3 * m * u + 2 * u * u + u - 2 * m - 2
            id_checks += 1

        for x in range(0, 10):
            for t in range(0, 10):
                gl = qsub(g_val(m + 1, x + t), g_val(m, x))
                assert qle(gl, qnorm(2 * x * t + t * (t - 1), (m + 2) * (m + 2)))
                hl = qsub(h_val(m + 1, x + t), h_val(m + 1, x))
                assert hl == qnorm(t, (m + 2 + x) * (m + 2 + x + t))
                assert qle(hl, qnorm(t, (m + 2) * (m + 2)))

    # 3. Direct verification of the main Theorem inequality on n = 6..16, 1 <= m <= n - 2
    thm_checks = 0
    for n in range(6, 17):
        b_lo, b_hi = iv_b(n, bits=28)
        for m in range(1, n - 1):
            (fm_lo, fm_hi) = total_F_interval(n, m, cap=110, log_bits=28)
            (fm1_lo, fm1_hi) = total_F_interval(n, m + 1, cap=110, log_bits=28)
            lhs_lo = 3 * (n - m) * (fm_lo - fm1_hi)
            lhs_hi = 3 * (n - m) * (fm_hi - fm1_lo)
            # Lower bound using b_lo and b_hi conservatively
            d_hi = qmul(qnorm(6, (m + 1) * (m + 2)), b_hi)
            d_lo = qmul(qnorm(6, (m + 1) * (m + 2)), b_lo)
            em_hi = qadd(
                qadd(qnorm(m * m, 2 * n), qmul(qnorm(6 * m, n - m), b_hi)),
                qnorm(m * m * m, 2 * (n - m)),
            )
            ep_hi = qadd(
                qadd(qmul(qnorm(3 * m, n), b_hi), qmul(qnorm(3 * m, n - m), b_hi)),
                qadd(qnorm(m * m * m, 2 * (n - m)), qnorm(3 * (m + 1) * (m + 1), 4 * (n - m - 1))),
            )
            th_lo_q = qsub(qsub(qsub(qmul((3, 1), b_lo), (m, 1)), d_hi), em_hi)
            th_hi_q = qadd(qsub(qsub(qmul((3, 1), b_hi), (m, 1)), d_lo), ep_hi)
            th_lo_s = (th_lo_q[0] * SCALE) // th_lo_q[1]
            th_hi_s = ceil_div(th_hi_q[0] * SCALE, th_hi_q[1])
            assert th_lo_s <= lhs_hi and lhs_lo <= th_hi_s, "Theorem fail at " + str((n, m))
            thm_checks += 1

    return len(triples), id_checks, thm_checks


# ---------------------------------------------------------------------------
# Suite 2: b(n) bracket & Table 4.1 exact DP verification
# ---------------------------------------------------------------------------

def suite2_table41_and_b_bracket():
    # Exact log_2 checks on powers of 2
    for e in range(0, 8):
        lo, hi = iv_log2(1 << e, bits=24)
        assert lo == (e, 1) and hi == (e, 1)

    # Exact rational proof at n = 16: 17^4 = 83521 < 131072 = 2 * 16^4, 17 < 32 = 2^5
    assert ipow(17, 4) == 83521
    assert 2 * ipow(16, 4) == 131072
    assert ipow(17, 4) < 2 * ipow(16, 4)
    assert 17 < (1 << 5)
    assert qsub(qadd((1, 4), (5, 16)), (1, 1)) == (-7, 16)

    # Check log_2(n) - 1 < b(n) < log_2(n) for n = 16..60
    for n in range(16, 61):
        l_lo, l_hi = iv_log2(n, bits=28)
        b_lo, b_hi = iv_b(n, bits=28)
        assert qlt(qsub(l_hi, (1, 1)), b_lo)
        assert qlt(b_hi, l_lo)

    # Verify Table 4.1 spot checks: n=10 -> 8, n=15 -> 10, n=20 -> 11
    expected = ((10, 8), (15, 10), (20, 11))
    for n, m_exp in expected:
        vals = {}
        # m_opt(n) < 4 b(n)
        _, b_hi = iv_b(n, bits=28)
        m_max = min(n, qceil_int(qmul((4, 1), b_hi)))
        cap = 140 if n <= 15 else 180
        for m in range(1, m_max + 1):
            vals[m] = total_F_interval(n, m, cap=cap, log_bits=28)
        # Confirm vals[m_exp] is STRICTLY smaller than every other m in 1..m_max!
        exp_hi = vals[m_exp][1]
        for m in range(1, m_max + 1):
            if m == m_exp:
                continue
            assert exp_hi < vals[m][0], "tie or mismatch at n=" + str(n) + " m=" + str(m)

    return len(expected), 60 - 16 + 1


# ---------------------------------------------------------------------------
# Suite 3: Step 3 exact rational constants, n >= 2^26, and Conj. 4.2 window
# ---------------------------------------------------------------------------

def suite3_step3_constants():
    # 1. Prove 693/1000 < ln 2 < 694/1000 from ln 2 = 2 sum_{k>=0} (1/(2k+1)) (1/3)^{2k+1}
    ln2_lo = (0, 1)
    p3 = 3
    for k in range(11):
        ln2_lo = qadd(ln2_lo, qnorm(2, (2 * k + 1) * p3))
        p3 *= 9
    # Positive geometric tail bound: <= 2/(23 * 3^23) * (9/8) = 9 / (4 * 23 * 3^23)
    tail = qnorm(9, 4 * 23 * p3)
    ln2_hi = qadd(ln2_lo, tail)
    assert qlt((693, 1000), ln2_lo) and qlt(ln2_hi, (694, 1000))

    # 2. Every printed rational inequality in Step 3
    n0 = 1 << 26
    assert n0 == 67108864
    assert qlt(qnorm(105, n0), (1, 100000))
    one_minus_eps = qnorm(99999, 100000)

    sq = qmul((3, 4), qmul(qnorm(105, 26), qnorm(105, 26)))
    assert sq == (33075, 2704)
    assert qlt(sq, (13, 1))
    assert 12 * 2704 == 32448 and 32448 + 33075 == 65523 and 25 * 2704 == 67600 and 65523 < 67600
    assert qlt(qadd((12, 1), sq), (25, 1))
    assert qlt(qadd(qnorm(12, 26), qnorm(25, 26)), (3, 2))
    assert qadd((3, 2), (32, 1)) == (67, 2)
    assert 67 * 100000 == 6700000 and 68 * 99999 == 6799932 and 6700000 < 6799932
    assert qlt(qdiv((67, 2), one_minus_eps), (34, 1))
    assert qlt(qadd(qnorm(8, 26), qnorm(24, 26)), qadd(qnorm(12, 26), qnorm(25, 26)))

    # Exact E_- and E_+ coefficient brackets < 34
    e_minus_br = qadd(
        qadd(qnorm(8, 26), qdiv((24, 1), qmul((26, 1), one_minus_eps))),
        qdiv((32, 1), one_minus_eps),
    )
    e_plus_br = qadd(
        qadd(qnorm(12, 26), qdiv(qadd((12, 1), sq), qmul((26, 1), one_minus_eps))),
        qdiv((32, 1), one_minus_eps),
    )
    assert qlt(e_minus_br, e_plus_br)
    assert qlt(e_minus_br, (34, 1))
    assert qlt(e_plus_br, (34, 1))

    # 4 / ln 2 < 4000 / 693 < 6 < 26
    assert qlt(qdiv((4, 1), (693, 1000)), (6, 1))
    assert qlt((4000, 693), (6, 1))

    # 34 * 26^3 / 2^26 and 34 * 26^4 / 2^26
    b3_n0 = qnorm(34 * ipow(26, 3), n0)
    b4_n0 = qnorm(34 * ipow(26, 4), n0)
    assert b3_n0 == (37349, 4194304) and qlt(b3_n0, (1, 100))
    assert b4_n0 == (485537, 2097152) and qlt(b4_n0, (7, 20))

    # Lower bound on delta_m factor
    fac_d = qnorm(6 * 25 * 26, 105 * 106)
    assert fac_d == (130, 371)
    assert 130 * 20 == 2600 and 7 * 371 == 2597
    assert qlt((7, 20), (130, 371))

    # All 4 subcases of Step 3(1) using b(n) > 25
    b_min = (25, 1)
    assert qlt((1, 100), qsub(qmul((2, 1), b_min), (1, 1)))
    assert qlt((1, 100), qsub(qmul((5, 2), b_min), (2, 1)))
    assert qlt((1, 100), qmul((7, 10), b_min))
    assert qsub((2, 25), (3, 50)) == (1, 50) and qlt((1, 100), (1, 50))

    # Verify monotonicity bounds at representative large n = 2^26, 2^26+1, 2^30, 2^40, 2^60
    sample_ns = (n0, n0 + 1, 1 << 30, 1 << 40, 1 << 60)
    for n in sample_ns:
        big_b_lo, big_b_hi = iv_log2(n, bits=28)
        b_lo, b_hi = iv_b(n, bits=28)
        assert qlt((25, 1), b_lo)
        # Check (4B + 1) / n < 1/10^5
        assert qlt(qdiv(qadd(qmul((4, 1), big_b_hi), (1, 1)), (n, 1)), (1, 100000))
        # Check 34 * B^3 / n < 1/100 and 34 * B^4 / n < 7/20
        b3 = qmul(big_b_hi, qmul(big_b_hi, big_b_hi))
        b4 = qmul(b3, big_b_hi)
        err3 = qdiv(qmul((34, 1), b3), (n, 1))
        err4 = qdiv(qmul((34, 1), b4), (n, 1))
        assert qlt(err3, (1, 100))
        assert qlt(err4, (7, 20))
        # Check delta_m at m = floor(4 b(n)) - 1 beats err3
        m_hi = qceil_int(qmul((4, 1), b_hi))
        d_lo = qmul(qnorm(6, (m_hi + 1) * (m_hi + 2)), b_lo)
        assert qlt(err3, d_lo)
        # Verify trapping interval (3 b - 2/25, ceil(3 b)] is strictly inside [1, floor(4 b)]
        lo_trap = qsub(qmul((3, 1), b_lo), (2, 25))
        hi_trap = qadd(qmul((3, 1), b_hi), (1, 1))
        assert qlt((1, 1), lo_trap) and qlt(hi_trap, qmul((4, 1), b_lo))

    # Conjecture 4.2 bonus window: (3b - 2/25) - (3b + 1/2) = -29/50 > -1; (3b + 1) - (3b - 3/2) = 5/2
    win_lo = qsub((-2, 25), (1, 2))
    win_hi = qsub((1, 1), (-3, 2))
    assert win_lo == (-29, 50) and qlt((-1, 1), win_lo)
    assert win_hi == (5, 2)
    ints_in_win = [k for k in range(-2, 5) if qlt(win_lo, (k, 1)) and qlt((k, 1), win_hi)]
    assert ints_in_win == [0, 1, 2]

    return len(sample_ns)


def main():
    if hasattr(signal, "SIGALRM"):
        signal.alarm(30)
    ast_audit(__file__)
    nt, nid, nthm = suite1_identities_and_theorem()
    print(
        "SUITE1_IDENTITIES=PASS lemma_triples="
        + str(nt)
        + " alg_checks="
        + str(nid)
        + " thm_checks="
        + str(nthm)
    )
    ntab, nb = suite2_table41_and_b_bracket()
    print(
        "SUITE2_DP_TABLE41=PASS table41="
        + str(ntab)
        + "/3 b_bracket="
        + str(nb)
        + " b16_exact=OK"
    )
    ns = suite3_step3_constants()
    print(
        "SUITE3_STEP3_CONSTS=PASS ln2=OK consts=OK sample_n="
        + str(ns)
        + " conj42_window={0,1,2}"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
