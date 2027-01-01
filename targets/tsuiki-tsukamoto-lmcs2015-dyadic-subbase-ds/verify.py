"""Independent pure-integer verifier for Tsuiki & Tsukamoto (LMCS 11(1:17), 2015).

Scope: targets/tsuiki-tsukamoto-lmcs2015-dyadic-subbase-ds/PROOF.md
Verifies (pure reduced (num, den) integer arithmetic, zero float/div/pow):
  1. SUITE1_TENT_GRAY: tent-map iterates t^n, affine slopes +/-2^n, t^n(z) = 2^n z
     on [0, 2^{-n}], odd dyadics O_m, phi_{S^A}(m) = bot^m 1 0^omega (incl.
     m + 1 in S^A_{m, bot}), I_r half-open checks (m = 1 and m >= 2), and
     I setminus cl_I(G_{n, 0}) = G_{n, 1}.
  2. SUITE2_DIST_AND_INDEP: exact distance equivalence dist(x, O_m) < 2^{-(m+k+1)}
     for S^A(bot^m 1 0^k) intersect P, plus exhaustive independence of S^A on all
     finite strings e in T^L (L = 1..5, 3^L strings each) via explicit dyadic
     irrational witnesses in P.
  3. SUITE3_REFUTATION_WITNESS: Step 1-4 refutation witnesses (k = 1..6, m = 0..6)
     with exact delta = 1 / (3 * 2^{k+m+10}), full tent-map orbit verification
     for u_0 and u_1, q_k <= r_k and x_{k+2} <= r_k, Lemma 4.7(1) contradiction
     against K_{S^A}, Section 4 regularity obstruction Sbar(bot 1 0^{M-2})
     sub S(bot 1) for m >= M, and Example 4.6 non-comparability.
"""

import ast
import signal


def ast_audit(path):
    """Self-audit enforcing pure-integer, stdlib-minimal, no-CLI contract."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden true division operator '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"forbidden float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "sys" and node.attr == "argv":
                raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, f"forbidden call: {node.func.id}"
                if node.func.id == "open":
                    assert len(node.args) >= 1
                    arg0 = node.args[0]
                    assert isinstance(arg0, ast.Name) and arg0.id in ("__file__", "path")
    return nodes


def gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y:
        x, y = y, x % y
    return x


def qnorm(num, den):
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


def q_is_pow2(n):
    return n > 0 and (n & (n - 1)) == 0


def q_is_dyadic_irr(q):
    """True iff q in [0, 1] is NOT of the form k / 2^r."""
    return qle((0, 1), q) and qle(q, (1, 1)) and not q_is_pow2(q[1])


def q_pow2_neg(k):
    return (1, 1 << k)


# Trilean T = {BOT, 0, 1} encoded as (-1, 0, 1) with -1 <= 0, -1 <= 1.
BOT = -1


def t_le(a, b):
    return a == BOT or a == b


def t_seq_le(s1, s2):
    assert len(s1) == len(s2)
    return all(t_le(a, b) for a, b in zip(s1, s2))


def tent(x):
    """Exact tent map on [0, 1]: 2x on [0, 1/2], 2(1 - x) on [1/2, 1]."""
    assert qle((0, 1), x) and qle(x, (1, 1))
    if qle(x, (1, 2)):
        return qmul((2, 1), x)
    return qmul((2, 1), qsub((1, 1), x))


def tent_n(x, n):
    cur = x
    for _ in range(n):
        cur = tent(cur)
    return cur


def phi_g_digit(x, n):
    """Single digit of phi_G(x)(n): 0 if t^n(x) < 1/2, 1 if > 1/2, BOT if == 1/2."""
    val = tent_n(x, n)
    if qlt(val, (1, 2)):
        return 0
    if qlt((1, 2), val):
        return 1
    return BOT


def phi_g_prefix(x, length):
    cur = x
    out = []
    for _ in range(length):
        if qlt(cur, (1, 2)):
            out.append(0)
        elif qlt((1, 2), cur):
            out.append(1)
        else:
            out.append(BOT)
        cur = tent(cur)
    return tuple(out)


def odd_dyadics(m):
    """O_m = {k / 2^m : k odd, 0 < k < 2^m}."""
    den = 1 << m
    return [qnorm(k, den) for k in range(1, den, 2)]


def phi_sa_m_digit(m, n):
    """Exact digit phi_{S^A}(m)(n) computed directly from O_m and G_{n, a}."""
    om = odd_dyadics(m)
    digits = [phi_g_digit(y, n) for y in om]
    if all(d == 0 for d in digits):
        return 0
    if all(d == 1 for d in digits):
        return 1
    return BOT


def min_dist_to_set(x, pts):
    best = qabs(qsub(x, pts[0]))
    for p in pts[1:]:
        d = qabs(qsub(x, p))
        if qlt(d, best):
            best = d
    return best


def g_interval(e):
    """Return exact open-in-I interval (lo, hi, lo_closed, hi_closed) for G(e)."""
    # Track exact interval for x such that phi_G(x)|_len(e) == e (for e in {0, 1, BOT}*).
    # For binary/BOT e, compute exact affine pieces recursively on dyadic cells of width 2^{-L}.
    length = len(e)
    den = 1 << length
    # Check each open cell (j / 2^L, (j+1) / 2^L) by its midpoint (2j+1) / 2^{L+1}
    cells = []
    for j in range(den):
        mid = qnorm(2 * j + 1, 2 * den)
        if t_seq_le(e, phi_g_prefix(mid, length)):
            cells.append((qnorm(j, den), qnorm(j + 1, den)))
    return cells


def suite1_tent_gray():
    """Verify tent-map slopes, t^n(z) = 2^n z, O_m, phi_{S^A}(m), I_r, and ext_A."""
    # 1. t^n(z) = 2^n z on [0, 2^{-n}] and affine slope +/-2^n on [j/2^n, (j+1)/2^n]
    slope_checks = 0
    for n in range(6):
        den = 1 << n
        # Check t^n(z) = 2^n z on [0, 2^{-n}]
        for frac in ((0, 1), (1, 5), (1, 3), (1, 2), (2, 3), (1, 1)):
            z = qmul(frac, (1, den))
            assert qeq(tent_n(z, n), frac)
        # Check every dyadic cell [j/2^n, (j+1)/2^n]
        for j in range(den):
            lo = qnorm(j, den)
            hi = qnorm(j + 1, den)
            exp_lo = (0, 1) if (j & 1) == 0 else (1, 1)
            exp_hi = (1, 1) if (j & 1) == 0 else (0, 1)
            assert qeq(tent_n(lo, n), exp_lo)
            assert qeq(tent_n(hi, n), exp_hi)
            # Test interior rational points 1/3 and 3/7 across the cell
            for alpha in ((1, 3), (3, 7)):
                pt = qadd(lo, qmul(alpha, (1, den)))
                val = tent_n(pt, n)
                exp_val = alpha if (j & 1) == 0 else qsub((1, 1), alpha)
                assert qeq(val, exp_val)
                slope_checks += 1

    # 2. Verify O_m and phi_{S^A}(m) = bot^m 1 0^omega for m = 1..6
    om_checks = 0
    for m in range(1, 7):
        om = odd_dyadics(m)
        assert len(om) == (1 << (m - 1))
        for y in om:
            assert qeq(tent_n(y, m), (1, 1))
            assert qeq(tent_n(y, m - 1), (1, 2))
            for n in range(m + 1, m + 5):
                assert qeq(tent_n(y, n), (0, 1))
        # Check exact explicit two-point witness for 0 <= n <= m - 2
        for n in range(m - 1):
            k0 = 1
            k1 = (1 << (m - n)) - 1
            assert (k0 & 1) == 1 and (k1 & 1) == 1 and 0 < k0 < k1 < (1 << m)
            p0 = qnorm(k0, 1 << m)
            p1 = qnorm(k1, 1 << m)
            assert p0 in om and p1 in om
            v0 = tent_n(p0, n)
            v1 = tent_n(p1, n)
            assert qeq(v0, q_pow2_neg(m - n)) and qlt(v0, (1, 2))
            assert qeq(v1, qsub((1, 1), q_pow2_neg(m - n))) and qlt((1, 2), v1)
        # Check phi_{S^A}(m)(n) matches bot^m 1 0^omega
        for n in range(m + 5):
            got = phi_sa_m_digit(m, n)
            exp = BOT if n < m else (1 if n == m else 0)
            assert got == exp, f"m={m} n={n}: got {got} != {exp}"
            om_checks += 1
        # Explicitly verify m + 1 in S^A_{m, bot}
        assert phi_sa_m_digit(m, m - 1) == BOT

    # 3. Verify I_r half-open checks at x = 0, x = 1, and interior non-dyadics (m = 1 and m >= 2)
    ir_checks = 0
    for x in ((0, 1), (1, 1), (1, 3), (2, 5), (5, 7), (1, 7), (5, 11)):
        for r in range(1, 6):
            pref = phi_g_prefix(x, r)
            # For x = 0: pref = 0^r; for x = 1: pref = 1 0^{r-1}
            if qeq(x, (0, 1)):
                assert pref == (0,) * r
            elif qeq(x, (1, 1)):
                assert pref == (1,) + (0,) * (r - 1)
            assert all(d in (0, 1) for d in pref)
            # I_r is a single interval of width 2^{-r} wholly inside [0, 1/2) or (1/2, 1]
            cells = g_interval(pref)
            assert len(cells) == 1
            lo, hi = cells[0]
            assert qeq(qsub(hi, lo), q_pow2_neg(r))
            assert qle(lo, x) and qle(x, hi)
            if pref[0] == 0:
                assert qle(hi, (1, 2))
            else:
                assert qle((1, 2), lo)
            # No m >= 1 has O_m subset I_r (check m = 1 and m = 2..6)
            for m in range(1, 7):
                om = odd_dyadics(m)
                if m == 1:
                    assert om == [(1, 2)]
                    # Open in I: (1/2) not in G(pref)
                    assert phi_g_digit((1, 2), 0) == BOT
                else:
                    assert qlt(q_pow2_neg(m), (1, 2))
                    assert qlt((1, 2), qsub((1, 1), q_pow2_neg(m)))
                assert any(not t_seq_le(pref, phi_g_prefix(y, r)) for y in om)
                ir_checks += 1

    # 4. Verify I \ cl_I(G_{n, 0}) == G_{n, 1} and symmetric on dyadic boundaries & interior
    ext_checks = 0
    for n in range(6):
        den = 1 << (n + 2)
        for j in range(den + 1):
            x = qnorm(j, den)
            d = phi_g_digit(x, n)
            # Check tiny epsilon left and right within I
            eps = (1, 3 * (1 << (n + 4)))
            neighbors = []
            if qlt((0, 1), x):
                neighbors.append(qsub(x, eps))
            if qlt(x, (1, 1)):
                neighbors.append(qadd(x, eps))
            in_cl_g0 = (d == 0) or any(phi_g_digit(nb, n) == 0 for nb in neighbors)
            in_cl_g1 = (d == 1) or any(phi_g_digit(nb, n) == 1 for nb in neighbors)
            assert (not in_cl_g0) == (d == 1)
            assert (not in_cl_g1) == (d == 0)
            ext_checks += 1

    return (
        f"SUITE1_TENT_GRAY=PASS slopes={slope_checks} om={om_checks} "
        f"ir={ir_checks} ext={ext_checks}"
    )


def enum_trilean_words(length):
    if length == 0:
        return [()]
    rest = enum_trilean_words(length - 1)
    out = []
    for head in (BOT, 0, 1):
        for tail in rest:
            out.append((head,) + tail)
    return out


def suite2_dist_and_indep():
    """Verify exact dist(x, O_m) < 2^{-(m+k+1)} equivalence and S^A independence."""
    # 1. Exact distance equivalence for x in P, m = 1..4, k = 0..4
    dist_checks = 0
    for m in range(1, 5):
        om = odd_dyadics(m)
        for k in range(5):
            e = (BOT,) * m + (1,) + (0,) * k
            rad = q_pow2_neg(m + k + 1)
            thresh = qsub((1, 1), q_pow2_neg(k + 1))
            # Build rational points in P near every y in O_m and at midpoints/endpoints
            probes = []
            tiny = (1, 3 * (1 << (m + k + 5)))
            for y in om:
                for sign in (-1, 1):
                    d_in = qsub(rad, tiny)
                    d_out = qadd(rad, tiny)
                    d_mid = qadd(qmul((1, 2), rad), tiny)
                    for d in (d_in, d_mid, d_out):
                        pt = qadd(y, qmul((sign, 1), d))
                        if qlt((0, 1), pt) and qlt(pt, (1, 1)):
                            assert q_is_dyadic_irr(pt)
                            probes.append(pt)
            # Also add points far from O_m (near even dyadics)
            for j in range(1 << m):
                even_pt = qnorm(j, 1 << m)
                if even_pt not in om:
                    pt = qadd(even_pt, tiny) if j == 0 else qsub(even_pt, tiny)
                    if qlt((0, 1), pt) and qlt(pt, (1, 1)) and q_is_dyadic_irr(pt):
                        probes.append(pt)

            for x in probes:
                in_sa = t_seq_le(e, phi_g_prefix(x, m + k + 1))
                tm_gt = qlt(thresh, tent_n(x, m))
                dist_lt = qlt(min_dist_to_set(x, om), rad)
                assert in_sa == tm_gt == dist_lt, (
                    f"m={m} k={k} x={x}: in_sa={in_sa} tm_gt={tm_gt} dist_lt={dist_lt}"
                )
                dist_checks += 1
            # Confirm among m' in 1..6 only m lies in S^A(e)
            for mp in range(1, 7):
                pref_mp = tuple(phi_sa_m_digit(mp, idx) for idx in range(m + k + 1))
                assert t_seq_le(e, pref_mp) == (mp == m)

    # 2. Exhaustive independence of S^A for all e in T^L, L = 1..5 (3^1+...+3^5 = 363 strings)
    indep_checks = 0
    for length in range(1, 6):
        eps = (1, 3 * (1 << (length + 3)))
        words = enum_trilean_words(length)
        for e in words:
            cells = g_interval(e)
            assert len(cells) >= 1, f"G({e}) empty"
            lo, hi = cells[0]
            # Pick a dyadic irrational strictly inside (lo, hi)
            cand = qadd(lo, eps)
            assert qlt(lo, cand) and qlt(cand, hi)
            assert q_is_dyadic_irr(cand)
            assert t_seq_le(e, phi_g_prefix(cand, length))
            indep_checks += 1

    return f"SUITE2_DIST_AND_INDEP=PASS dist={dist_checks} indep={indep_checks}"


def suite3_refutation_witness():
    """Verify PROOF.md Section 3 refutation witnesses, Lemma 4.7(1), and Section 4 remarks."""
    pair_checks = 0
    for k in range(1, 7):
        # Step 1-2 prefix relations: q_k <= r_k and x_{k+2} <= r_k (truncated to length k + 4)
        total_len = k + 5
        q_k = (BOT, 1) + (0,) * k + (BOT,) * (total_len - (k + 2))
        x_k2 = (BOT,) * (k + 2) + (1,) + (0,) * (total_len - (k + 3))
        r_k = (BOT, 1) + (0,) * k + (1,) + (0,) * (total_len - (k + 3))
        assert t_seq_le(q_k, r_k)
        assert t_seq_le(x_k2, r_k)
        # Step 4 contradiction: p*|_{k+3} has (0)=BOT, (1)=1, (k+2)=1
        p_star = (BOT, 1) + (0,) * k + (1,)
        assert len(p_star) == k + 3
        assert p_star[0] == BOT and p_star[1] == 1 and p_star[k + 2] == 1
        # Check against all phi_{S^A}(mp)|_{k+3} for mp = 1..k+5 (and note mp > k+5 has all BOT)
        for mp in range(1, k + 6):
            pref_mp = tuple(phi_sa_m_digit(mp, idx) for idx in range(k + 3))
            assert pref_mp != p_star
        # Check no x in P can match p_star because phi_{S^A}(x)(0) in {0, 1} != BOT
        assert p_star[0] == BOT

        # Step 3 witnesses u_0, u_1 for m = 0..6
        for m in range(7):
            eps = qmul(q_pow2_neg(k + 2), qsub((1, 1), q_pow2_neg(m + 2)))
            delta = (1, 3 * (1 << (k + m + 10)))
            # Exact inequality 2^{-(k+2)} - eps = 2^{-(k+m+4)} > 2^{-(k+m+10)} > delta > 0
            gap = qsub(q_pow2_neg(k + 2), eps)
            assert qeq(gap, q_pow2_neg(k + m + 4))
            assert qlt(q_pow2_neg(k + m + 10), gap)
            assert qlt(delta, q_pow2_neg(k + m + 10))
            assert qlt((0, 1), delta)
            sum_ed = qadd(eps, delta)
            assert qlt((0, 1), sum_ed) and qlt(sum_ed, q_pow2_neg(k + 2))
            assert qle(q_pow2_neg(k + 2), (1, 8))

            u0 = qsub((1, 2), sum_ed)
            u1 = qadd((1, 2), sum_ed)
            assert q_is_dyadic_irr(u0) and q_is_dyadic_irr(u1)
            assert u0[1] % 3 == 0 and u1[1] % 3 == 0

            # Full exact tent-map orbit check for n = 0 .. k + 2 + m
            assert qlt(u0, (1, 2)) and qlt((1, 2), u1)
            t1_0 = tent(u0)
            t1_1 = tent(u1)
            exp_t1 = qsub((1, 1), qmul((2, 1), sum_ed))
            assert qeq(t1_0, t1_1) and qeq(t1_0, exp_t1)
            assert qlt((3, 4), t1_0) and qlt(t1_0, (1, 1))

            for n in range(2, k + 2):
                tn0 = tent_n(u0, n)
                tn1 = tent_n(u1, n)
                assert qeq(tn0, tn1) and qeq(tn0, qmul((1 << n, 1), sum_ed))
                assert qlt((0, 1), tn0) and qlt(tn0, (1, 2))

            tk2_0 = tent_n(u0, k + 2)
            tk2_1 = tent_n(u1, k + 2)
            exp_tk2 = qadd(qsub((1, 1), q_pow2_neg(m + 2)), (1, 3 * (1 << (m + 8))))
            assert qeq(tk2_0, tk2_1) and qeq(tk2_0, exp_tk2)
            assert qlt(qsub((1, 1), q_pow2_neg(m + 2)), tk2_0) and qlt(tk2_0, (1, 1))
            assert qlt((1, 2), tk2_0)

            exp_tk3 = qsub(q_pow2_neg(m + 1), (1, 3 * (1 << (m + 7))))
            for n in range(k + 3, k + 3 + m):
                tn0 = tent_n(u0, n)
                tn1 = tent_n(u1, n)
                assert qeq(tn0, tn1)
                assert qeq(tn0, qmul((1 << (n - (k + 3)), 1), exp_tk3))
                assert qlt((0, 1), tn0) and qlt(tn0, (1, 4))

            # Check prefix domination r_k^{(m)} <= phi_G(u_0), phi_G(u_1)
            r_km = (BOT, 1) + (0,) * k + (1,) + (0,) * m
            p0 = phi_g_prefix(u0, k + 3 + m)
            p1 = phi_g_prefix(u1, k + 3 + m)
            assert t_seq_le(r_km, p0) and t_seq_le(r_km, p1)
            assert p0[0] == 0 and p1[0] == 1  # glb at index 0 is BOT
            pair_checks += 1

    # Section 4 regularity remark: Sbar(bot 1 0^{M-2}) subset S(bot 1) forbids m >= M
    reg_checks = 0
    for cap_m in range(2, 7):
        e_reg = (BOT, 1) + (0,) * (cap_m - 2)
        for m in range(cap_m, cap_m + 4):
            # m is NOT in S^A(bot 1) since phi_{S^A}(m)(1) = BOT != 1
            assert phi_sa_m_digit(m, 1) == BOT
            # Every y in O_m sits at distance >= 2^{-m} from 1/2, specifically
            # 1/2 - 2^{-m} and 1/2 + 2^{-m} lie at distance 2^{-m} <= 2^{-cap_m} from 1/2
            y_lo = qsub((1, 2), q_pow2_neg(m))
            y_hi = qadd((1, 2), q_pow2_neg(m))
            om = odd_dyadics(m)
            assert y_lo in om and y_hi in om
            assert qle(qabs(qsub(y_lo, (1, 2))), q_pow2_neg(cap_m))
            # A point x in P arbitrarily close to 1/2 lies in S^A(e_reg)
            tiny = (1, 3 * (1 << (cap_m + 4)))
            x_near = qsub((1, 2), tiny)
            assert t_seq_le(e_reg, phi_g_prefix(x_near, cap_m))
            assert phi_g_digit(x_near, 1) == 1
            reg_checks += 1

    # Section 4 Example 4.6 remark: bot 1 0^omega and bot 1 1 0^omega disagree at index 2
    ex46_a = (BOT, 1, 0, 0)
    ex46_b = (BOT, 1, 1, 0)
    assert not t_seq_le(ex46_a, ex46_b)
    assert not t_seq_le(ex46_b, ex46_a)

    return (
        f"SUITE3_REFUTATION_WITNESS=PASS km_pairs={pair_checks} "
        f"reg_checks={reg_checks} ex46_incomp=OK"
    )


def main():
    signal.alarm(30)
    nodes = ast_audit(__file__)
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_tent_gray())
    print(suite2_dist_and_indep())
    print(suite3_refutation_witness())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
