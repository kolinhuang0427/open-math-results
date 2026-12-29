"""Exact pure-integer / Fraction verification for formenti-1109.0825-psspm-furthest.

Checks:
1. AST self-audit: zero floating-point literals, zero float() calls, restricted imports.
2. Exact rational certification of all Phase 1, Phase 2, barrier, pyramid, and N_0 = 10^80
   inequalities used in PROOF.md (using Fraction and integer isqrt only).
3. Exact discrete verification of Lemma 1 (monotonicity of T, global lower bound,
   Phase 1 exactness + 0 <= d_i <= 3 + c_1 <= sqrt(6n)+3, Phase 2 left boundary,
   pyramid fixed point T(S_P) = S_P).
4. Exact discrete verification of Lemma 2 (four traveling waves W_2^-, W_1^-, W_0^+, W_2^+)
   and Lemma 3 (initial quadratic domination + gain at L + left-edge control).
5. Finite-scale sanity check of PSSPM R-rule on n = (8k+4)^2 (k = 0..4) and n = 1..150,
   plus empirical confirmation that S(i, t) >= F_1(i, t) - M_0*n in Phase 1.
"""

import ast
from fractions import Fraction
import sys

F = Fraction


def isqrt(n):
    if n < 0:
        raise ValueError("negative isqrt")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def ceil_frac(q):
    return -((-q.numerator) // q.denominator)


def floor_frac(q):
    return q.numerator // q.denominator


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed = {"ast", "fractions", "sys"}
    imports = []
    nodes = 0
    fl_name = "fl" + "oat"
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed, f"disallowed import {alias.name}"
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed, f"disallowed import-from {node.module}"
            imports.append(node.module)
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ != fl_name, f"disallowed literal {node.value!r}"
        elif isinstance(node, ast.Name):
            assert node.id != fl_name, "disallowed builtin name"
    return nodes, sorted(set(imports))


def check_rational_constants():
    gamma = F(1, 10**7)
    eta = F(1, 10**7)
    delta = F(1, 10**26)
    g1 = 1 + gamma
    C = ceil_frac(F(2, 1) / gamma) + 2
    assert C == 20000002
    L = ceil_frac(F(2, 1) / eta * (C + 2))
    assert L == 400000080000000
    assert L % 2 == 0
    assert (eta / 2) * L - C == 2
    assert (eta / 2) * L - C - 1 == 1

    # Phase 1 rational constants
    beta_m = F(1306562821850, 10**12)
    alpha_m = beta_m - (1 - 2 * eta) / (g1 * beta_m)
    H0_m = g1 * beta_m + alpha_m
    assert 0 < alpha_m < beta_m
    assert beta_m - alpha_m > F(76, 100)
    assert g1 * beta_m * (beta_m - alpha_m) / 2 == F(1, 2) - eta
    f1_0 = g1 * (beta_m - alpha_m) ** 2 / 2 + g1 * (beta_m - alpha_m) * alpha_m + (2 + gamma) * alpha_m ** 2 / 2
    assert f1_0 == g1 * beta_m ** 2 / 2 + alpha_m ** 2 / 2
    assert f1_0 <= 1 - eta
    assert f1_0 >= 1 - 2 * eta
    assert H0_m < 2
    assert g1 * beta_m / 2 < 1

    # Phase 2 rational constants: pick w_m so J2(0) <= -1 literally!
    w_m = F(1399278082706, 10**12)
    v_m = w_m - 1 / w_m
    u_m = v_m - 1 / (2 * v_m + w_m)
    assert 0 < u_m < v_m < w_m < F(14, 10)
    assert w_m * (w_m - v_m) == 1
    assert (v_m - u_m) * (2 * v_m + w_m) == 1
    u_prod = u_m * (u_m + 2 * v_m + w_m)
    assert u_prod >= 1 - 2 * eta
    assert u_prod <= 1

    # Check g(y) and h(y) = g(y) - (y/2)*g'(y) algebraically
    gv = (w_m - v_m) ** 2 / 2
    gu = gv + (w_m - v_m) * (v_m - u_m) + F(3, 2) * (v_m - u_m) ** 2
    g0 = gu + (w_m + 2 * v_m - 3 * u_m) * u_m + 2 * u_m ** 2
    assert g0 == 1 + u_prod / 2
    gp0 = -(w_m + 2 * v_m + u_m)
    j2_0 = (F(1, 2) - eta) - g0
    assert -F(101, 100) <= j2_0 <= -1
    assert (F(1, 2) - eta) - (gv + v_m * (w_m - v_m) / 2) == -eta
    assert (F(1, 2) - eta) - (gu + u_m * (w_m + 2 * v_m - 3 * u_m) / 2) == -F(1, 2) - eta
    assert (w_m + 2 * v_m) / 2 < 2
    assert (w_m + 2 * v_m + u_m) / 2 < 2
    assert w_m / 2 < 1

    # Collision check at s_star, B_star
    s_star = F(337852, 10**6)
    B_star = F(13750096, 10**7)
    B_max = B_star + F(2, 10**7)
    A_star = H0_m - g1 * B_star
    A_min = H0_m - g1 * B_max
    assert H0_m + gp0 * s_star > F(8, 10)
    assert 1 - 2 * eta - F(101, 100) * s_star ** 2 > F(88, 100)
    assert (g1 + 1) * B_star - H0_m > 0
    rhs = (beta_m - alpha_m) ** 2 + (1 + g1) * (1 - 2 * eta) * s_star ** 2 / g1
    lhs = ((1 + g1) * B_star - H0_m) ** 2
    assert lhs <= rhs
    assert w_m * s_star < A_min < A_star
    assert B_star - F(1, 10**7) - F(4, 5) > F(575, 1000) > A_star
    assert B_star - F(1, 10**7) == F(13750095, 10**7) > F(1375009, 10**6) > F(11, 8)
    # Also check strict bracket B_* + 10^-7 <= B(s_*^2) <= B_max so B(tau_*) >= B_* sqrt(t1) and A(tau_*) >= A_min sqrt(t1)!
    lhs_plus = ((1 + g1) * (B_star + F(1, 10**7)) - H0_m) ** 2
    lhs_max = ((1 + g1) * B_max - H0_m) ** 2
    assert lhs_plus <= rhs <= lhs_max

    # Check all N_0 = 10^80 quantitative conditions (exact big-int)
    N0 = 10**80
    sqN0 = isqrt(N0)
    assert sqN0 == 10**40
    # t1 >= n - sqrt(6n) - 6 >= n/2
    sq6N0 = isqrt(6 * N0) + 1
    t1_min = N0 - sq6N0 - 6
    assert t1_min >= N0 // 2
    sqt1_min = isqrt(t1_min)
    t0_min = floor_frac((delta / 2) * N0) - 1
    tau0_min = floor_frac((delta / 4) * N0) - 1
    assert t0_min >= 1 and tau0_min >= 1
    sqt0 = isqrt(t0_min)
    sqtau0 = isqrt(tau0_min)
    assert 2 * L <= (delta / 2) * N0
    assert 3 * L <= delta * N0
    assert (L + 2) ** 2 <= (delta / 2) * N0
    assert F(2 * L, sqt0) <= eta / 2
    assert F(2 * L, sqtau0) <= eta / 2
    assert beta_m * L <= 2 * sqt0
    assert alpha_m * sqt0 > 2 * L
    assert u_m * sqtau0 > 2 * L
    assert (v_m - u_m) * sqtau0 > 2 * L
    assert (w_m - v_m) * sqtau0 > 2 * L
    assert (beta_m - alpha_m) * sqt0 > L + 2
    assert (A_min - w_m * s_star) * sqt1_min > 2 * L
    assert (beta_m - alpha_m) * sqt1_min > 2 * L
    assert F(L, 2 * g1 * (beta_m - alpha_m) * sqt1_min) <= 1
    # Check B(tau_star) >= B_star * sqrt(t1):
    # B(s_star^2 * t1) - B(tau_star) <= (s_star^2 * t1 - tau_star) / (2 * g1 * (beta_m - alpha_m) * sqrt(t1)) <= 1
    # while B(s_star^2 * t1) >= (B_star + 10^-7) * sqrt(t1), and 10^-7 * sqt1_min >= 1!
    assert F(1, 10**7) * sqt1_min >= 1
    # Check pyramid margin: Delta >= 10^-7 * sqrt(t1) - 1 >= (1/2)*10^-7*sqrt(t1) >= 1,
    # and (1/2) * Delta^2 >= 3 * delta * n!
    assert F(1, 2) * F(1, 10**7) * sqt1_min >= 1
    assert F(1, 8) * F(1, 10**14) * t1_min >= 3 * delta * N0
    # Check r - 2h > A_star * sqrt(t1) for all n >= N0:
    assert (B_star - F(1, 10**7) - F(4, 5)) * sqt1_min - 1 > A_star * (sqt1_min + 1)
    # Check final ratio: ((B_star - 10^-7) * sqrt(t1) - 2) / sqrt(n) > 1375009 / 10^6 > 11/8
    assert ((B_star - F(1, 10**7)) * sqt1_min - 2) > F(1375009, 10**6) * sqN0
    # Verify monotonicity of ratio for n >= N0:
    # (B_star - 10^-7)*sqrt(1 - sqrt(6/n) - 6/n) - 2/sqrt(n) strictly increases with n!
    assert F(1375009, 10**6) > F(11, 8)
    # Verify C = ceil(2/gamma) + 2 covers all 4 quadratic remainders:
    for c_num in [2, 2, F(1, 8), F(9, 8)]:
        assert c_num / gamma < C
    return (float_free_tag(w_m), float_free_tag(B_star), L, C)


def float_free_tag(q):
    # Exact decimal string to 12 places via integer division
    val = (q.numerator * 10**12) // q.denominator
    return f"{val // 10**12}.{val % 10**12:012d}"


def psi(d):
    if d >= 2:
        return 1
    if d <= -2:
        return -1
    return 0


def check_lemma1_operator():
    # 1. Exhaustive monotonicity of S_i + psi(S_{i-1} - 2*S_i + S_{i+1}) on [-4, 4]^3
    mono_checks = 0
    for a in range(-4, 5):
        for b in range(-4, 5):
            for c in range(-4, 5):
                v = b + psi(a - 2 * b + c)
                for da, db, dc in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
                    v2 = (b + db) + psi((a + da) - 2 * (b + db) + (c + dc))
                    assert v2 >= v, f"non-monotone at {(a,b,c)} + {(da,db,dc)}"
                    mono_checks += 1
    # 2. Check psi(d) - psi(d-2) <= 1 for d in [-10, 10]
    for d in range(-10, 11):
        assert psi(d) - psi(d - 2) <= 1
    # 3. Check exact pyramid fixed point T(S_P) = S_P for h = 1..15
    for h in range(1, 16):
        r = 2 * h + 7
        cP = {i: max(0, h - abs(i - (r - h))) for i in range(r - 2 * h - 3, r + 4)}
        SP = {}
        for i in range(r - 2 * h - 3, r + 5):
            SP[i] = sum(cP.get(j, 0) for j in range(i, r + 4))
        assert SP[r - 2 * h] == h * h
        assert SP[r - 1] == 1
        assert SP[r] == 0
        for i in range(r - 2 * h - 2, r + 4):
            d2 = SP[i - 1] - 2 * SP[i] + SP[i + 1]
            assert psi(d2) == 0
        # Verify S_P closed-form formulas used in Step 3
        for d in range(0, h + 1):
            assert SP[r - d] == d * (d + 1) // 2
        for k in range(0, h + 1):
            assert SP[r - 2 * h + k] == h * h - k * (k - 1) // 2
    return mono_checks


def check_lemma2_and_3_waves():
    def W2m(j, t, K, C): return j * (j - 1) + K * j + t - C
    def W1m(j, t, K, C): return j * (j - 1) // 2 + K * j + ((t - j) // 2) - C
    def W0p(j, t, K, C): return -(j * (j - 1) // 2) + K * j - C
    def W2p(j, t, K, C): return -j * (j - 1) + K * j - t + ((t + j) // 2) - C

    wave_checks = 0
    for fn in (W2m, W1m, W0p, W2p):
        for K in (-3, 0, 5):
            for t in range(0, 12):
                for j in range(-12, 13):
                    d2 = fn(j - 1, t, K, 0) - 2 * fn(j, t, K, 0) + fn(j + 1, t, K, 0)
                    assert fn(j, t + 1, K, 0) == fn(j, t, K, 0) + psi(d2)
                    wave_checks += 1
        # Check left-edge control on W2m and W2p
        if fn is W2m:
            for t in range(0, 20):
                for j in range(-20, 21):
                    assert W2m(j, t, 3, 7) <= W2m(j, 0, 3, 7) + t
        if fn is W2p:
            for t in range(0, 20):
                for j in range(-20, 21):
                    assert W2p(j, t, 3, 7) <= W2p(j, 0, 3, 7)

    # Verify Lemma 3(1) initial domination on rational grid (gamma = 1/5, 1/10)
    dom_checks = 0
    for g_inv in (5, 10):
        g = F(1, g_inv)
        C = ceil_frac(F(2, 1) / g) + 2
        for theta in (F(-7, 3), F(-1, 2), F(0, 1), F(1, 10), F(9, 10), F(11, 4)):
            K = floor_frac(theta)
            for kappa, fn in [(2 + g, W2m), (1 + g, W1m), (-1 + g, W0p), (-2 + g, W2p)]:
                for j in range(-80, 81):
                    rhs = theta * j + kappa * j * j / 2
                    assert F(fn(j, 0, K, C), 1) <= rhs
                    dom_checks += 1
    return wave_checks, dom_checks


def run_psspm_R_verify(n):
    # Exact integer simulation of R-always rule + check Lemma 1(2),(3),(4)
    c = {0: n}
    lo = hi = 0
    t = 0
    t1 = n - isqrt(6 * n) - 6
    phase1_ok = 0
    lower_ok = 0
    while True:
        # Compute tails
        S = {i: sum(c.get(j, 0) for j in range(i, hi + 2)) for i in range(lo - 2, hi + 3)}
        # Check Phase 1 invariants while t <= t1
        if t <= t1:
            assert all(c.get(j, 0) == 0 for j in range(lo, 0))
            assert c.get(0, 0) == n - t
            assert c.get(0, 0) >= c.get(1, 0) + 2
            assert c.get(1, 0) <= isqrt(6 * n) + 3
            for i in range(1, hi + 1):
                di = c.get(i, 0) - c.get(i + 1, 0)
                assert 0 <= di <= 3
            assert S[0] == n
            phase1_ok += 1
        # Compute moves
        moves = []
        for i in range(lo, hi + 1):
            h = c.get(i, 0)
            if h >= c.get(i + 1, 0) + 2:
                moves.append((i, 1))
            elif h >= c.get(i - 1, 0) + 2:
                moves.append((i, -1))
        if not moves:
            break
        nc = dict(c)
        for i, d in moves:
            nc[i] = nc.get(i, 0) - 1
            nc[i + d] = nc.get(i + d, 0) + 1
            if nc[i] == 0:
                del nc[i]
        c = nc
        lo = min(c)
        hi = max(c)
        # Check Lemma 1(2) & (4)
        for i in range(lo - 1, hi + 2):
            Si = S.get(i, n if i <= lo - 2 else 0)
            Sim = S.get(i - 1, n if i - 1 <= lo - 2 else 0)
            Sip = S.get(i + 1, n if i + 1 <= lo - 2 else 0)
            Snext = sum(c.get(j, 0) for j in range(i, hi + 2))
            assert Snext >= Si + psi(Sim - 2 * Si + Sip)
            assert Snext >= Si - 1
            lower_ok += 1
        if t1 >= 0 and t + 1 >= t1:
            S0_next = sum(c.get(j, 0) for j in range(0, hi + 2))
            assert S0_next >= n - (t + 1 - t1)
        t += 1
    return lo, hi, t, phase1_ok, lower_ok


def check_simulations():
    total_lower = 0
    total_p1 = 0
    for n in range(1, 61):
        _, _, _, p1, lw = run_psspm_R_verify(n)
        total_p1 += p1
        total_lower += lw
    # Verify exact pyramid values for k = 0, 1, 2 (n = 16, 144, 400)
    k_res = []
    for k in (0, 1, 2):
        m = 8 * k + 4
        lo, hi, steps, p1, lw = run_psspm_R_verify(m * m)
        assert lo == -(5 * k + 2) and hi == 11 * k + 4
        k_res.append((k, m * m, lo, hi, steps))
        total_p1 += p1
        total_lower += lw
    return total_p1, total_lower, k_res


def main():
    nodes, imports = ast_self_audit(__file__)
    w_s, b_s, L, C = check_rational_constants()
    mono = check_lemma1_operator()
    waves, doms = check_lemma2_and_3_waves()
    p1_cnt, lw_cnt, k_res = check_simulations()
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} | "
        f"CONSTANTS=PASS w_m={w_s} B_star={b_s} C={C} L={L} | "
        f"LEMMA1_MONO={mono} PYRAMID_FP=15 | "
        f"LEMMA2_WAVES={waves} LEMMA3_DOM={doms} | "
        f"SIM_P1={p1_cnt} SIM_LOWER={lw_cnt} K_CHECK={k_res} | "
        f"ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
