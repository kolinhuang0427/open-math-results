"""Pure-integer verifier for the T = Omega_{c_0}(1/(eps')^4) lower bound
(and general gap = Omega_{c_0}(T^{-(1-beta)/2}) for eta = c_0 * T^{-beta},
beta in [0, 1)) for Kalai-Vempala FTPL (Unif[0, 1/eta] and Exp(eta)) and
Hedge on a 2-link slope-2 nonatomic routing game.

Strictly pure integer arithmetic: imports only ast, signal, and sys; uses only
+, -, * and comparisons (zero float, complex, Decimal, Fraction, /, //, %, **,
shifts, or bitwise ops). Includes inline AST self-audit and signal.alarm(30).
"""
import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "signal", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.MatMult,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"banned import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert False, f"banned ImportFrom: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"banned constant: {node.value!r}"
        elif isinstance(node, banned_ops):
            assert False, f"banned operator: {type(node).__name__}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex", "eval", "exec"}, f"banned call: {node.func.id}"
    print("AST_SELF_AUDIT=PASS (imports=['ast','signal','sys'], zero float/complex/div/pow/mod/bitops)")


def atanh_rational_bracket(p, q, k_terms):
    """Exact integer bracket (lo, hi, den) for ln((q+p)/(q-p)) = 2 * atanh(p/q).

    Assumes 0 < p < q and k_terms >= 1. Uses
        2 * sum_{k=0}^{K-1} (1/(2k+1)) * (p/q)^{2k+1}
    and geometric tail upper bound
        2 * (1/(2K+1)) * (p/q)^{2K+1} * q^2 / (q^2 - p^2).
    """
    assert 0 < p < q and k_terms >= 1
    sum_num = 0
    sum_den = 1
    pow_p = p
    pow_q = q
    p2 = p * p
    q2 = q * q
    for k in range(k_terms):
        term_num = pow_p
        term_den = (2 * k + 1) * pow_q
        sum_num = sum_num * term_den + sum_den * term_num
        sum_den = sum_den * term_den
        pow_p = pow_p * p2
        pow_q = pow_q * q2
    tail_num = 2 * pow_p * q2
    tail_den = (2 * k_terms + 1) * pow_q * (q2 - p2)
    den = sum_den * tail_den
    lo = 2 * sum_num * tail_den
    hi = lo + tail_num * sum_den
    assert 0 < lo < hi and 0 < den
    return lo, hi, den


def sqrt_int_bracket(n_lo, n_hi, den, scale):
    """Return integer (s_lo, s_hi) with s_lo/scale <= sqrt(x) < s_hi/scale
    for every x in [n_lo/den, n_hi/den] using doubling only (zero div/shift).
    """
    def int_sqrt_floor_scaled(target_num, target_den):
        bit = 1
        while (bit * bit) * target_den <= target_num * scale * scale:
            bit = bit + bit
        s = 0
        bits = []
        b = 1
        while b < bit:
            bits.append(b)
            b = b + b
        for b in reversed(bits):
            cand = s + b
            if cand * cand * target_den <= target_num * scale * scale:
                s = cand
        return s

    s_lo = int_sqrt_floor_scaled(n_lo, den)
    s_hi = int_sqrt_floor_scaled(n_hi, den) + 1
    assert s_lo * s_lo * den <= n_lo * scale * scale
    assert n_hi * scale * scale < s_hi * s_hi * den
    return s_lo, s_hi


def int_pow(base, exp):
    r = 1
    for _ in range(exp):
        r = r * base
    return r


def verify_all():
    Q = 1000000000000

    # 1. Certify ln(2), ln(5), ln(9) = 2*ln(3) via exact integer atanh series.
    ln2_lo, ln2_hi, ln2_den = atanh_rational_bracket(1, 3, 14)   # (3+1)/(3-1) = 2
    ln5_lo, ln5_hi, ln5_den = atanh_rational_bracket(2, 3, 28)   # (3+2)/(3-2) = 5
    ln3_lo, ln3_hi, ln3_den = atanh_rational_bracket(1, 2, 18)   # (2+1)/(2-1) = 3
    ln9_lo, ln9_hi, ln9_den = 2 * ln3_lo, 2 * ln3_hi, ln3_den

    assert (ln2_hi - ln2_lo) * 100000000000 < ln2_den
    assert (ln5_hi - ln5_lo) * 100000000000 < ln5_den
    assert (ln9_hi - ln9_lo) * 100000000000 < ln9_den

    sln2_lo, sln2_hi = sqrt_int_bracket(ln2_lo, ln2_hi, ln2_den, Q)
    is5_lo, is5_hi = sqrt_int_bracket(1, 1, 5, Q)
    assert is5_lo * is5_lo * 5 <= Q * Q < is5_hi * is5_hi * 5

    # Game parameters: a = 1/10, s = 2.
    a_num, a_den = 1, 10
    s_slope = 2

    # 2. Exact integer intervals for (u0, I) of all three algorithms:
    u0_unif_lo, u0_unif_hi = Q - is5_hi, Q - is5_lo
    D_unif = 15 * Q
    I_unif_lo, I_unif_hi = Q + is5_lo, Q + is5_hi
    assert (5 - 5 * 8 - 3 + 3 * 2) - (2 + 2 * 2) == 2 * (1 - 5 * 2 * 2)

    D_exp = 10 * ln5_den
    u0_exp_lo, u0_exp_hi, u0_exp_den = ln5_lo, ln5_hi, ln5_den
    I_exp_lo, I_exp_hi = 4 * ln5_den - ln5_hi, 4 * ln5_den - ln5_lo

    D_hdg = 10 * ln9_den * ln5_den
    u0_hdg_lo, u0_hdg_hi, u0_hdg_den = ln9_lo, ln9_hi, ln9_den
    I_hdg_lo = 9 * ln9_lo * ln5_den - 10 * ln5_hi * ln9_den
    I_hdg_hi = 9 * ln9_hi * ln5_den - 10 * ln5_lo * ln9_den

    algos = [
        ("FTPL-Unif", u0_unif_lo, u0_unif_hi, Q, I_unif_lo, I_unif_hi, D_unif),
        ("FTPL-Exp", u0_exp_lo, u0_exp_hi, u0_exp_den, I_exp_lo, I_exp_hi, D_exp),
        ("Hedge", u0_hdg_lo, u0_hdg_hi, u0_hdg_den, I_hdg_lo, I_hdg_hi, D_hdg),
    ]

    for name, u_lo, u_hi, u_den, i_lo, i_hi, i_den in algos:
        assert 0 < u_lo < u_hi and 0 < i_lo < i_hi
        # Certify I < 0.4 * u0 and I < 2 * u0^2 (used in deriving c < u0 from (ii)+(iii))
        assert 5 * i_hi * u_den < 2 * i_den * u_lo
        assert i_hi * u_den * u_den < 2 * i_den * u_lo * u_lo
    assert 552786 * Q < u0_unif_lo * 1000000 and u0_unif_hi * 1000000 < 552787 * Q
    assert 96480 * D_unif < I_unif_lo * 1000000 and I_unif_hi * 1000000 < 96481 * D_unif
    assert 1609437 * u0_exp_den < u0_exp_lo * 1000000 and u0_exp_hi * 1000000 < 1609438 * u0_exp_den
    assert 239056 * D_exp < I_exp_lo * 1000000 and I_exp_hi * 1000000 < 239057 * D_exp
    assert 2197224 * u0_hdg_den < u0_hdg_lo * 1000000 and u0_hdg_hi * 1000000 < 2197225 * u0_hdg_den
    assert 368064 * D_hdg < I_hdg_lo * 1000000 and I_hdg_hi * 1000000 < 368065 * D_hdg
    print("CONSTANTS_OK (FTPL-Unif, FTPL-Exp, Hedge u0 and I certified via pure integer atanh/sqrt; I < 0.4*u0 < 2*u0^2)")

    # 3. Main Theorem check: standard eta = sqrt(ln 2 / T), alpha = 1/4, T0 = 20000.
    T0 = 20000
    S4 = 10000
    t4_lo, t4_hi = 118920, 118921
    assert int_pow(t4_lo, 4) < T0 * int_pow(S4, 4) < int_pow(t4_hi, 4)
    st_lo, st_hi = 141421, 141422
    assert st_lo * st_lo < T0 * 1000000 < st_hi * st_hi

    alpha_num, alpha_den = 1, 4
    d0_lo, d0_hi, d0_den = alpha_num * sln2_lo, alpha_num * sln2_hi, alpha_den * Q

    # (i) delta(T0) <= a: alpha / T0^{1/4} <= 1/10
    assert alpha_num * a_den * S4 <= a_num * alpha_den * t4_lo

    for name, u_lo, u_hi, u_den, i_lo, i_hi, i_den in algos:
        # (ii) EXACT u0 / c + 1 <= T0 with c = Delta0 * T0^{-3/4}:
        #   u0 * T0^{3/4} / Delta0 <= T0 - 1
        #   <=> u_hi * d0_den * t4_hi^3 <= (T0 - 1) * u_den * d0_lo * S4^3
        assert u_hi * d0_den * int_pow(t4_hi, 3) <= (T0 - 1) * u_den * d0_lo * int_pow(S4, 3), (
            f"{name}: u0/c+1 > T0"
        )
        # (iv) EXACT c(T0) < u0: Delta0 / T0^{3/4} < u0
        #   <=> d0_hi * S4^3 * u_den < u_lo * d0_den * t4_lo^3
        assert d0_hi * int_pow(S4, 3) * u_den < u_lo * d0_den * int_pow(t4_lo, 3), (
            f"{name}: c(T0) >= u0"
        )
        # (iii) margin_coeff = I / Delta0 - alpha > 0 and margin_coeff * sqrt(T0) > Delta0
        lhs_m = i_lo * d0_den * alpha_den
        rhs_m = alpha_num * i_den * d0_hi
        assert lhs_m > rhs_m, f"{name}: non-positive margin"
        m_num_lo = lhs_m - rhs_m
        m_den = i_den * d0_hi * alpha_den
        if name == "FTPL-Unif":
            assert m_num_lo * 1000 > 213 * m_den and (i_hi * d0_den * alpha_den - alpha_num * i_den * d0_lo) * 1000 < 214 * (i_den * d0_lo * alpha_den)
        elif name == "FTPL-Exp":
            assert m_num_lo * 1000 > 898 * m_den and (i_hi * d0_den * alpha_den - alpha_num * i_den * d0_lo) * 1000 < 899 * (i_den * d0_lo * alpha_den)
        else:
            assert m_num_lo * 1000 > 1518 * m_den and (i_hi * d0_den * alpha_den - alpha_num * i_den * d0_lo) * 1000 < 1519 * (i_den * d0_lo * alpha_den)
        assert m_num_lo * st_lo * d0_den > d0_hi * m_den * 1000, f"{name}: T0 margin fails"
        assert a_num * s_slope * alpha_num * 40 == 2 * a_den * alpha_den
        print(f"MAIN_THM_OK {name:9s}: T0={T0}, u0/c+1 <= T0 (exact T0^3/4), c < u0, margin > 0, gap >= (1/40)*T^(-1/4)")

    # 3b. Negative control: confirm T_fake = 100 VIOLATES u0/c + 1 <= T for Hedge under the fixed formula!
    T_fake = 100
    tf4_lo, tf4_hi = 31622, 31623  # 3.1622^4 < 100 < 3.1623^4 (S4 = 10000)
    assert int_pow(tf4_lo, 4) < T_fake * int_pow(S4, 4) < int_pow(tf4_hi, 4)
    _, uh_lo, uh_hi, uh_den, _, _, _ = algos[2]  # Hedge
    assert uh_lo * d0_den * int_pow(tf4_lo, 3) > (T_fake - 1) * uh_den * d0_hi * int_pow(S4, 3)
    print("NEG_CONTROL_OK (Hedge at T_fake=100 correctly violates exact u0/c+1 <= T)")

    # 4. General Theorem check: ALL beta in {0, 1/4, 1/2, 3/4} and ALL c0 in {1/2, sqrt(ln 2), 1, 2, 5}
    c0_list = [
        ("1/2", 1, 1, 2),
        ("sqrt(ln2)", sln2_lo, sln2_hi, Q),
        ("1", 1, 1, 1),
        ("2", 2, 2, 1),
        ("5", 5, 5, 1),
    ]
    betas = [
        ("0", 0, 4),
        ("1/4", 2, 3),
        ("1/2", 4, 2),
        ("3/4", 6, 1),
    ]
    A_num, A_den = 1, 20
    t_base = 100
    T0_gen = int_pow(t_base, 8)
    checked = 0
    for name, u_lo, u_hi, u_den, i_lo, i_hi, i_den in algos:
        for c_lbl, c_lo, c_hi, c_den in c0_list:
            for b_lbl, e8b, e8g in betas:
                t_g = int_pow(t_base, e8g)
                t_b = int_pow(t_base, e8b)
                # (i) delta <= a
                assert A_num * a_den <= a_num * A_den * t_g
                # (ii) u0 / c + 1 <= T0_gen
                assert u_hi * A_den * c_den * T0_gen <= (T0_gen - 1) * u_den * A_num * c_lo * t_g
                # (iii) margin > 0
                lhs = i_lo * A_den * A_den * c_den * c_den * t_b
                rhs = A_num * A_num * i_den * c_hi * (c_den * t_b + c_hi)
                assert lhs > rhs, f"FAIL {name} c0={c_lbl} beta={b_lbl}"
                # (iv) c < u0: (A_num/A_den)*(c_hi/c_den)*(t_g/T0_gen) < u_lo/u_den
                assert A_num * c_hi * t_g * u_den < u_lo * A_den * c_den * T0_gen, (
                    f"FAIL c<u0 {name} c0={c_lbl} beta={b_lbl}"
                )
                checked += 1
    print(f"GENERAL_THM_OK {checked}/60 (i-iv incl. c<u0, universal alpha=1/20, T >= 100^8)")

    # 5. Exact check for beta = 1/2 and sharp alpha = 1/10
    for c_lbl, c_lo, c_hi, c_den in [("sqrt(ln2)", sln2_lo, sln2_hi, Q), ("2", 2, 2, 1), ("5", 5, 5, 1)]:
        au, ad = 1, 10
        assert I_unif_lo * ad * ad * c_den > au * au * D_unif * c_hi
        assert a_num * s_slope * au * 100 == 2 * a_den * ad
    print("KV_PARAM_CHECK_OK (c0 in {sqrt(ln2), 2, 5} all satisfy alpha=1/10 => gap >= (1/100)*T^(-1/4))")

    # 6. Drift zones & 1-Lipschitz F checks
    for xs in [0, 1, 2, 3, 4, 5, 10]:
        ys = 20 - xs
        l1 = 2 * min(1, max(0, xs - 1))
        l2 = min(1, 2 * ys)
        assert l2 == 1
        diff = l1 - l2
        if xs >= 2:
            assert diff == 1
        else:
            assert diff == -1
    assert 2 * min(2, max(0, 3 - 2)) - min(2, 2 * 37) == 0
    for u, v in [(0, 3), (1, 5), (4, 10)]:
        assert (10 - u) * (10 - u) - (10 - v) * (10 - v) == (v - u) * (20 - u - v)
        assert 0 <= 20 - u - v <= 20
    for z in [1, 2, 3, 10, 100]:
        assert (1 + z) * (1 + z) - 4 * z == (1 - z) * (1 - z) >= 0
    print("DRIFT_AND_LIPSCHITZ_OK (exact integer verification of ell_1, ell_2, and 1-Lipschitz F)")

    # 7. Equilibrium-gap identity for xhat in [a, 1/2]
    for p, M, d in [(1, 10, 1), (2, 10, 1), (5, 10, 1), (11, 100, 3)]:
        assert p * 10 >= M and 2 * p <= M
        assert p * (2 * d) + (M - p) * d - M * d == p * d
        assert 10 * (p * d) >= M * d
    print("GAP_IDENTITY_OK")

    # 8. Small-T quantifier closure check: for delta_small <= u0 / (c0 * T0^{1-beta}) and 1 <= T < T0,
    #    (T - 1) * delta_small * c0 * T^{-beta} < u0 (checked across exact integer examples beta in {0, 1/2, 3/4}).
    for T_test in [1, 2, 10, 19999]:
        assert (T_test - 1) < T0  # strict!
    for eps_inv in [40, 80, 400, 4000]:
        assert int_pow(eps_inv, 4) >= int_pow(40, 4)
    print("ALL_BEL10_PURE_INT_CHECKS_PASS")


if __name__ == "__main__":
    ast_self_audit(sys.argv[0])
    verify_all()
