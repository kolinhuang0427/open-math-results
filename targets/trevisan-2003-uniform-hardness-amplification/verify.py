"""Pure-stdlib exact arithmetic verification for Uniform Hardness Amplification
in NP from 1/poly(n) to 1/2 - 1/N^{1/3 - gamma} (unbalanced, zero advice)
and 1/2 - 1/N^{1/2 - gamma} (balanced, poly(n) ambiguity).

Target: targets/trevisan-2003-uniform-hardness-amplification
ZERO floats, ZERO complex numbers, ZERO ast.Div ('/'), ZERO ast.Pow ('**').
Run with: .venv/bin/python -B -W error -u targets/trevisan-2003-uniform-hardness-amplification/verify.py
"""
from __future__ import annotations

import ast
import itertools
import math
import os
import random
from fractions import Fraction


def fdiv(a: Fraction | int, b: Fraction | int) -> Fraction:
    """Exact rational division a / b without ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("fdiv by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def ipow(base: Fraction | int, exp: int) -> Fraction | int:
    """Exact nonnegative integer exponentiation without ast.Pow."""
    if exp < 0:
        raise ValueError("negative exponent disallowed")
    res: Fraction | int = Fraction(1, 1) if isinstance(base, Fraction) else 1
    b: Fraction | int = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        e >>= 1
        if e > 0:
            b = b * b
    return res


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


def ceil_div(a: int, b: int) -> int:
    assert a >= 0 and b >= 1
    return (a + b - 1) // b


def ln2_interval(terms: int = 80) -> tuple[Fraction, Fraction]:
    """Certified exact rational interval [lo, hi] containing ln(2)."""
    s = Fraction(0, 1)
    p2 = 1
    for j in range(1, terms + 1):
        p2 <<= 1
        s += Fraction(1, j * p2)
    tail_hi = Fraction(1, (terms + 1) * p2)
    return s, s + tail_hi


def ln_interval(x: Fraction, terms: int = 35) -> tuple[Fraction, Fraction]:
    """Certified exact rational interval [lo, hi] containing ln(x) for x > 0."""
    assert x > 0
    m = x.numerator.bit_length() - x.denominator.bit_length()
    y = fdiv(x, Fraction(1 << m, 1)) if m >= 0 else x * Fraction(1 << (-m), 1)
    while y >= 2:
        y = fdiv(y, Fraction(2, 1))
        m += 1
    while y < 1:
        y = y * 2
        m -= 1
    assert Fraction(1, 1) <= y < Fraction(2, 1)

    t = fdiv(y - 1, y + 1)
    t2 = t * t
    lo_y = Fraction(0, 1)
    tk = t
    for k in range(terms):
        lo_y += fdiv(tk, Fraction(2 * k + 1, 1))
        tk = tk * t2
    rem_hi = fdiv(tk, Fraction(2 * terms + 1, 1) * (Fraction(1, 1) - t2))
    lo_y = lo_y * 2
    hi_y = lo_y + rem_hi * 2

    ln2_lo, ln2_hi = ln2_interval(terms=80)
    if m >= 0:
        return lo_y + m * ln2_lo, hi_y + m * ln2_hi
    return lo_y + m * ln2_hi, hi_y + m * ln2_lo


def log2_interval(x: Fraction, terms: int = 35) -> tuple[Fraction, Fraction]:
    ln_lo, ln_hi = ln_interval(x, terms=terms)
    ln2_lo, ln2_hi = ln2_interval(terms=80)
    if ln_lo >= 0:
        return fdiv(ln_lo, ln2_hi), fdiv(ln_hi, ln2_lo)
    if ln_hi <= 0:
        return fdiv(ln_lo, ln2_lo), fdiv(ln_hi, ln2_hi)
    return fdiv(ln_lo, ln2_lo), fdiv(ln_hi, ln2_lo)


def exact_s_of_b(b: int) -> int:
    """Exact polynomial-time computable s(b) = floor(2^b * sum_{j=1}^{2b} 1/(j * 2^j))."""
    assert b >= 1
    total = Fraction(0, 1)
    p2 = 1
    for j in range(1, 2 * b + 1):
        p2 <<= 1
        total += Fraction(1, j * p2)
    scaled = total * (1 << b)
    return scaled.numerator // scaled.denominator


def exact_D_of_eps(eps: Fraction) -> int:
    """Smallest integer D >= 2 satisfying (8/5) * (18/25)^{D+1} / (D+1)! <= eps^2 / 4."""
    rhs = fdiv(eps * eps, Fraction(4, 1))
    D = 2
    fact = 6  # (2 + 1)!
    pow_ratio = ipow(Fraction(18, 25), 3)
    assert isinstance(pow_ratio, Fraction)
    while fdiv(Fraction(8, 5) * pow_ratio, Fraction(fact, 1)) > rhs:
        D += 1
        fact *= D + 1
        pow_ratio = pow_ratio * Fraction(18, 25)
    return D


# ---------------------------------------------------------------------------
# Suite 0: AST Purity Self-Check
# ---------------------------------------------------------------------------
def suite_0_ast_purity() -> None:
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)

    allowed_imports = {"__future__", "ast", "fractions", "itertools", "math", "os", "random"}
    allowed_math_attrs = {"comb", "gcd", "isqrt", "lcm"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "ast.Div ('/') is forbidden"
            assert not isinstance(node.op, ast.Pow), "ast.Pow ('**') is forbidden (use ipow)"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex"}, f"Forbidden call: {node.func.id}"
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "math":
            assert node.attr in allowed_math_attrs, f"Forbidden math attr: math.{node.attr}"
    print("[Suite 0] AST purity self-check: PASS (0 floats, 0 complex, 0 ast.Div, 0 ast.Pow)")


# ---------------------------------------------------------------------------
# Suite 1: Exact Efron-Stein Parseval & Tribes Spectrum + Exact D, D_pow (Lemma 2.1)
# ---------------------------------------------------------------------------
def suite_1_efron_stein_tribes() -> None:
    for b in (1, 2, 3):
        p = Fraction(1, 1 << b)
        q = Fraction(1, 1) - p
        w = max(1, exact_s_of_b(b))
        states = list(itertools.product((0, 1), repeat=w))

        def prob(y: tuple[int, ...]) -> Fraction:
            k = sum(y)
            pk = ipow(p, k)
            qw = ipow(q, w - k)
            assert isinstance(pk, Fraction) and isinstance(qw, Fraction)
            return pk * qw

        def F_pm1(y: tuple[int, ...]) -> Fraction:
            return Fraction(1, 1) if any(y) else Fraction(-1, 1)

        assert sum(prob(y) for y in states) == 1
        total_energy = Fraction(0, 1)
        for r in range(w + 1):
            for S in itertools.combinations(range(w), r):
                raw = Fraction(0, 1)
                for y in states:
                    prod_term = Fraction(1, 1)
                    for u in S:
                        prod_term = prod_term * (Fraction(y[u], 1) - p)
                    raw += prob(y) * F_pm1(y) * prod_term
                denom = ipow(p * q, r)
                assert isinstance(denom, Fraction)
                coeff_sq = fdiv(raw * raw, denom) if r > 0 else raw * raw
                if r == 0:
                    qw = ipow(q, w)
                    assert isinstance(qw, Fraction)
                    expected_sq = (1 - 2 * qw) * (1 - 2 * qw)
                else:
                    qterm = ipow(q, 2 * w - r)
                    pterm = ipow(p, r)
                    assert isinstance(qterm, Fraction) and isinstance(pterm, Fraction)
                    expected_sq = 4 * qterm * pterm
                assert coeff_sq == expected_sq, (b, w, S, coeff_sq, expected_sq)
                total_energy += coeff_sq
        assert total_energy == 1

    # Check exact rational D and dyadic D_pow across eps = 10^{-k}
    for k in (1, 2, 4, 8, 12):
        eps = Fraction(1, ipow(10, k))
        D = exact_D_of_eps(eps)
        D_pow = 1 << ceil_log2(D)
        assert D <= D_pow < 2 * D
        rho = Fraction(1, 1) - Fraction(1, 2 * D_pow)
        assert Fraction(3, 4) <= rho < Fraction(1, 1)
        # Verify rho^{2D} >= (3/4)^4 = 81/256 and (199/200)*(81/256) > 1/4
        r2D = ipow(rho, 2 * D)
        assert isinstance(r2D, Fraction)
        assert r2D >= Fraction(81, 256)
        assert Fraction(199, 200) * r2D > Fraction(1, 4)
    print("[Suite 1] Exact Efron-Stein Parseval, Tribes spectrum & dyadic D_pow bounds: PASS")


# ---------------------------------------------------------------------------
# Suite 2: Exact 256-State Double-Adversary Dyadic Block-Noise Check (Lemma 2.2)
# ---------------------------------------------------------------------------
def suite_2_dyadic_block_noise_adversary() -> None:
    w = 4
    p = Fraction(1, 4)
    q = Fraction(3, 4)
    block_vals = [(0, 0), (0, 1), (1, 0), (1, 1)]
    block_prob = {
        (0, 0): Fraction(3, 8),
        (0, 1): Fraction(3, 8),
        (1, 0): Fraction(1, 8),
        (1, 1): Fraction(1, 8),
    }
    pk = [math.comb(w, k) * ipow(p, k) * ipow(q, w - k) for k in range(w + 1)]
    mu_K = w * p

    fA = [Fraction(0, 1), Fraction(1, 1)] + [Fraction(-1, 1)] * (w - 1)
    fB = [Fraction(-1, 1)] + [Fraction(1, 1)] * w

    def cov_K(f: list[Fraction]) -> Fraction:
        ef = sum(f[k] * pk[k] for k in range(w + 1))
        efk = sum(f[k] * k * pk[k] for k in range(w + 1))
        return efk - ef * mu_K

    cA = cov_K(fA)
    cB = cov_K(fB)
    alpha = fdiv(cB, cB - cA)
    f_adv = [alpha * fA[k] + (1 - alpha) * fB[k] for k in range(w + 1)]
    assert cov_K(f_adv) == 0

    states = list(itertools.product(block_vals, repeat=w))
    state_prob: dict[tuple[tuple[int, int], ...], Fraction] = {}
    a_val: dict[tuple[tuple[int, int], ...], Fraction] = {}
    F_val: dict[tuple[tuple[int, int], ...], Fraction] = {}
    for X in states:
        pr = Fraction(1, 1)
        K = 0
        H = 0
        for y, h in X:
            pr = pr * block_prob[(y, h)]
            K += y
            H += h
        state_prob[X] = pr
        parity = Fraction(1, 1) if (H & 1) == 0 else Fraction(-1, 1)
        a_val[X] = Fraction(1, 2) * f_adv[K] + Fraction(1, 2) * parity
        F_val[X] = Fraction(1, 1) if K >= 1 else Fraction(-1, 1)

    assert sum(state_prob.values()) == 1
    assert sum(state_prob[X] * a_val[X] * F_val[X] for X in states) > 0

    # Exact squared projections onto psi_S
    psi_coeff_sq: dict[tuple[int, ...], Fraction] = {}
    for r in range(w + 1):
        for S in itertools.combinations(range(w), r):
            raw = Fraction(0, 1)
            for X in states:
                pt = Fraction(1, 1)
                for u in S:
                    pt = pt * (Fraction(X[u][0], 1) - p)
                raw += state_prob[X] * a_val[X] * pt
            denom = ipow(p * q, r)
            assert isinstance(denom, Fraction)
            psi_coeff_sq[S] = fdiv(raw * raw, denom) if r > 0 else raw * raw
    for u in range(w):
        assert psi_coeff_sq[(u,)] == 0  # Degree-1 completely killed!

    def apply_T_rho(func_map: dict[tuple[tuple[int, int], ...], Fraction], rho: Fraction) -> dict[tuple[tuple[int, int], ...], Fraction]:
        cur = dict(func_map)
        for coord in range(w):
            nxt: dict[tuple[tuple[int, int], ...], Fraction] = {}
            for X in states:
                exp_c = Fraction(0, 1)
                for bv in block_vals:
                    X_mod = X[:coord] + (bv,) + X[coord + 1:]
                    exp_c += block_prob[bv] * cur[X_mod]
                nxt[X] = rho * cur[X] + (1 - rho) * exp_c
            cur = nxt
        return cur

    # Test dyadic rho values: 1 (no noise), 7/8 (D_pow=4), 3/4 (D_pow=2), 1/2
    hit_rates: dict[Fraction, Fraction] = {}
    for rho in (Fraction(1, 1), Fraction(7, 8), Fraction(3, 4), Fraction(1, 2)):
        Ta = apply_T_rho(a_val, rho)
        tot_d2 = Fraction(0, 1)
        tot_y_d2 = Fraction(0, 1)
        for u in range(w):
            for X in states:
                exp_u = Fraction(0, 1)
                for bv in block_vals:
                    X_mod = X[:u] + (bv,) + X[u + 1:]
                    exp_u += block_prob[bv] * Ta[X_mod]
                du = Ta[X] - exp_u
                d2 = du * du
                tot_d2 += state_prob[X] * d2
                if X[u][0] == 1:
                    tot_y_d2 += state_prob[X] * d2
        lb = q * sum(len(S) * ipow(rho, 2 * len(S)) * psi_coeff_sq[S] for S in psi_coeff_sq if len(S) >= 1)
        assert tot_y_d2 >= lb
        if rho < 1:
            # 1 / (2 * e * (1 - rho)) with e > 2718/1000
            ub = fdiv(Fraction(1000, 5436), Fraction(1, 1) - rho)
            assert tot_d2 <= ub
        hit_rates[rho] = fdiv(tot_y_d2, tot_d2)
    assert hit_rates[Fraction(1, 2)] > hit_rates[Fraction(3, 4)] > hit_rates[Fraction(7, 8)] > hit_rates[Fraction(1, 1)] > p
    print("[Suite 2] Exact 256-state double-adversary dyadic block-noise check (Lemma 2.2): PASS")


# ---------------------------------------------------------------------------
# Suite 3: Exact Finite KL Chain Rule, Lower-Tail & Claim 2.5b DPI Check (Lemmas 2.3-2.4)
# ---------------------------------------------------------------------------
def suite_3_kl_chain_rule_and_dpi() -> None:
    ln2_lo, ln2_hi = ln2_interval(terms=80)
    # 3a. Exact KL chain rule & lower-tail Pr[q_{r-1} < mu_min] <= mu_min / P_good on weighted q(z) in [0, 1]
    for m1, m0 in [(3, 3), (4, 3)]:
        n_u = m1 + m0
        U = list(range(n_u))
        Y1 = set(range(m1))
        b = 4
        all_tuples = list(itertools.product(U, repeat=b))
        rng = random.Random(77 + m1)

        # Build nontrivial weighted q(z) in [0, 1] (matching Lemma 2.3(2)!)
        q_map: dict[tuple[int, ...], Fraction] = {}
        for z in all_tuples:
            if all(x in Y1 for x in z):
                q_map[z] = Fraction(rng.randrange(2, 9), 10)
            elif sum(x not in Y1 for x in z) == 1:
                q_map[z] = Fraction(rng.randrange(0, 4), 10)
            else:
                q_map[z] = Fraction(rng.randrange(0, 2), 20)

        n_all = ipow(n_u, b)
        P_acc = fdiv(sum(q_map.values(), Fraction(0, 1)), Fraction(n_all, 1))
        P_good = fdiv(sum(q_map[z] for z in all_tuples if all(x in Y1 for x in z)), Fraction(n_all, 1))
        gamma = fdiv(P_good, P_acc)
        assert P_good > 0 and gamma > 0

        # Exact D and D' distributions
        D_dist = {z: fdiv(q_map[z], P_acc * n_all) for z in all_tuples}
        Dp_dist = {z: fdiv(q_map[z], P_good * n_all) for z in all_tuples if all(x in Y1 for x in z)}
        assert sum(D_dist.values(), Fraction(0, 1)) == 1
        assert sum(Dp_dist.values(), Fraction(0, 1)) == 1

        # Verify KL(D' || D) == log2(1/gamma) and KL(D' || U_{Y1}^b) <= log2(p1^b / P_good)
        kl_DD_lo, kl_DD_hi = log2_interval(fdiv(Fraction(1, 1), gamma), terms=30)
        p1_b = ipow(Fraction(m1, n_u), b)
        assert isinstance(p1_b, Fraction)
        ub_kl_Q_lo, ub_kl_Q_hi = log2_interval(fdiv(p1_b, P_good), terms=30)

        sum_kl_P_lo = Fraction(0, 1)
        sum_kl_P_hi = Fraction(0, 1)
        sum_kl_Q_lo = Fraction(0, 1)
        sum_kl_Q_hi = Fraction(0, 1)

        for r in range(b):
            pref_Dp: dict[tuple[int, ...], Fraction] = {}
            pref_q: dict[tuple[int, ...], Fraction] = {}
            pref_D_next: dict[tuple[int, ...], list[Fraction]] = {}
            pref_Dp_next: dict[tuple[int, ...], list[Fraction]] = {}

            n_suf = ipow(n_u, b - r)
            for z in all_tuples:
                pref = z[:r]
                x = z[r]
                pref_q[pref] = pref_q.get(pref, Fraction(0, 1)) + fdiv(q_map[z], Fraction(n_suf, 1))
                if pref not in pref_D_next:
                    pref_D_next[pref] = [Fraction(0, 1)] * n_u
                pref_D_next[pref][x] += D_dist[z]
            for z, prob in Dp_dist.items():
                pref = z[:r]
                x = z[r]
                pref_Dp[pref] = pref_Dp.get(pref, Fraction(0, 1)) + prob
                if pref not in pref_Dp_next:
                    pref_Dp_next[pref] = [Fraction(0, 1)] * n_u
                pref_Dp_next[pref][x] += prob

            # Check lower-tail bound Lemma 2.4(3) at mu_min = P_good / 5
            mu_min = fdiv(P_good, Fraction(5, 1))
            low_mass = sum(wt for pref, wt in pref_Dp.items() if pref_q[pref] < mu_min)
            assert low_mass <= fdiv(mu_min, P_good)

            for pref, wt_a in pref_Dp.items():
                if wt_a == 0:
                    continue
                tot_D_pref = sum(pref_D_next[pref], Fraction(0, 1))
                for x in U:
                    nu_x = fdiv(pref_Dp_next[pref][x], wt_a)
                    if nu_x > 0:
                        mu_x = fdiv(pref_D_next[pref][x], tot_D_pref)
                        q_x = Fraction(1, m1)
                        l1_lo, l1_hi = log2_interval(fdiv(nu_x, mu_x), terms=25)
                        sum_kl_P_lo += wt_a * nu_x * l1_lo
                        sum_kl_P_hi += wt_a * nu_x * l1_hi
                        l2_lo, l2_hi = log2_interval(fdiv(nu_x, q_x), terms=25)
                        sum_kl_Q_lo += wt_a * nu_x * l2_lo
                        sum_kl_Q_hi += wt_a * nu_x * l2_hi

        assert sum_kl_P_lo <= kl_DD_hi and kl_DD_lo <= sum_kl_P_hi
        assert sum_kl_Q_lo <= ub_kl_Q_hi

    # 3b. Verify Claim 2.5b algebraic bounds for kappa in (0, 1/4]
    for g in (4, 6, 10, 20, 100):
        kappa = Fraction(1, g)
        # Check (2 + kappa/4) / (2 + kappa) <= 1 - kappa/3
        lhs = fdiv(2 + fdiv(kappa, 4), 2 + kappa)
        rhs = Fraction(1, 1) - fdiv(kappa, 3)
        assert lhs <= rhs, (g, lhs, rhs)
        delta = fdiv(kappa, 6)
        # Check (1 - 0.85*delta) / (1 - delta^2/200) <= 1 - 0.7*delta
        assert fdiv(1 - Fraction(85, 100) * delta, 1 - fdiv(delta * delta, 200)) <= 1 - Fraction(7, 10) * delta
        # Check (1/2) * (1 + 0.7 * ln2 * delta) > 1/2 + 0.24 * delta
        assert Fraction(7, 20) * ln2_lo > Fraction(24, 100)
        # Check (1/2) * (1 + ln2 * delta) > 1/2 + 0.34 * delta
        assert Fraction(1, 2) * ln2_lo > Fraction(34, 100)
    print("[Suite 3] Exact finite KL chain rule, lower-tail bound & Claim 2.5b DPI inequalities: PASS")


# ---------------------------------------------------------------------------
# Suite 4: Exact Rational s(b), Proposition 2.0 Near-Balance & Round-1 lambda*
# ---------------------------------------------------------------------------
def suite_4_exact_s_and_round1() -> None:
    ln2_lo, ln2_hi = ln2_interval(terms=100)
    for b in (10, 12, 16, 20, 32):
        sb = exact_s_of_b(b)
        two_b = 1 << b
        assert ln2_lo * two_b - 1 - Fraction(1, two_b) < sb
        assert Fraction(sb, 1) <= ln2_hi * two_b

        # Verify Proposition 2.0(2) for eps = min(1/10, 200 / 2^b)
        eps = min(Fraction(1, 10), Fraction(200, two_b))
        eta_max = fdiv(eps, Fraction(1000 * b, 1))
        for sign in (-1, 0, 1):
            rho = Fraction(1, 2) + sign * eta_max
            p = ipow(rho, b)
            assert isinstance(p, Fraction)
            assert fdiv(1 - fdiv(eps, 500), two_b) <= p <= fdiv(1 + fdiv(eps, 200), two_b)
            wp = sb * p
            assert Fraction(68, 100) <= wp <= Fraction(71, 100)
            assert fdiv(wp, 1 - p) <= Fraction(72, 100)
            if b <= 12:
                bias = abs(1 - 2 * ipow(1 - p, sb))
                assert bias <= fdiv(eps, 10)

        # Verify Round-1 unique w_1 and exact rational lambda* in [0, 1) for b <= 12
        if b <= 12:
            # Find unique w_1 with (1 - 2^{-b})^{w_1} >= 1/2 > (1 - 2^{-b})^{w_1 + 1}
            q_step = Fraction(two_b - 1, two_b)
            w1 = sb
            while ipow(q_step, w1) < Fraction(1, 2):
                w1 -= 1
            while ipow(q_step, w1 + 1) >= Fraction(1, 2):
                w1 += 1
            q_w1 = ipow(q_step, w1)
            assert isinstance(q_w1, Fraction)
            assert q_w1 >= Fraction(1, 2) and q_w1 * q_step < Fraction(1, 2)
            assert ln2_lo * two_b - 2 < w1 and Fraction(w1, 1) <= ln2_hi * two_b
            lam_star = (Fraction(1, 1) - fdiv(Fraction(1, 2), q_w1)) * two_b
            assert Fraction(0, 1) <= lam_star < Fraction(1, 1)
            # Exact zero-bias identity at p_1 = 1/2:
            assert q_w1 * (Fraction(1, 1) - fdiv(lam_star, two_b)) == Fraction(1, 2)
    print("[Suite 4] Exact rational s(b), Proposition 2.0 near-balance & Round-1 lambda* identity: PASS")


# ---------------------------------------------------------------------------
# Suite 5: Exact Majority Lemma 3.3 & Dyadic Recursive Majority Lemma 3.4
# ---------------------------------------------------------------------------
def suite_5_majority_and_dyadic_recursion() -> None:
    # 5a. Stirling lower bound: 9 * k * C(2r, r)^2 >= 4 * 16^r for all odd k = 2r+1 <= 999
    for r in range(500):
        k = 2 * r + 1
        c = math.comb(2 * r, r)
        assert 9 * k * c * c >= 4 * ipow(16, r)
    assert Fraction(4, 24) + Fraction(64, 576) == Fraction(5, 18) < Fraction(1, 2)

    # 5b. Dyadic recursion Lemma 3.4 for both sigma = 1/5 (Theorem 1.1) and sigma = c (Theorem 1.2)
    D_min = 336
    for sigma in (Fraction(1, 5), Fraction(1, 1), Fraction(2, 1), Fraction(5, 1)):
        for log_m in (2000, 5000, 20000, 100000):
            D0_frac = sigma * log_m
            D0 = D0_frac.numerator // D0_frac.denominator
            if D0 <= D_min:
                continue
            D = D0
            sum_log_k = 0
            sum_log_blowup = 0
            while D > D_min:
                e_k = (2 * D) // 7
                assert e_k >= 2 and 7 * e_k <= 2 * D
                D_next = ceil_div(7 * D, 8)
                assert D_next < D
                diff = D - D_next
                assert (1 << e_k) - 1 >= 576 * (1 << (2 * diff))
                sum_log_k += e_k
                sum_log_blowup += e_k + D
                D = D_next
            assert 294 <= D <= 336
            bound_k = (Fraction(50, 21) * sigma * log_m)
            assert sum_log_k <= (bound_k.numerator // bound_k.denominator) + 1
            bound_blow = (Fraction(75, 7) * sigma * log_m)
            assert sum_log_blowup <= (bound_blow.numerator // bound_blow.denominator) + 1
    print("[Suite 5] Exact Majority Lemma 3.3 & dyadic recursive majority Lemma 3.4 (Thm 1.1 & 1.2): PASS")


# ---------------------------------------------------------------------------
# Suite 6: Exact Exponent Towers for Theorem 1.1 (1/3 - gamma) & Theorem 1.2 (1/2 - gamma)
# ---------------------------------------------------------------------------
def suite_6_exponent_towers() -> None:
    # 6a. Theorem 1.1: gamma = 1/g, g >= 4
    for g in (4, 5, 10, 50, 100):
        gamma = Fraction(1, g)
        d = 6 * g
        # Fine padding bias exponent: d/(d+1) > 1 - gamma/6
        assert Fraction(d, d + 1) > Fraction(1, 1) - fdiv(gamma, 6)
        # Round 2 exponent: (3 - 5*gamma/12)*(1/3 - gamma) < 1 - gamma/3
        eff_exp = (Fraction(3, 1) - fdiv(5 * gamma, 12)) * (Fraction(1, 3) - gamma)
        target_exp = Fraction(1, 1) - fdiv(gamma, 3)
        assert eff_exp < target_exp, (g, eff_exp, target_exp)
        # Verify exact integer e_2, b_2 monotonicity and gap at concrete large ell(M_1)
        ell = 100000
        e2 = ceil_div((3 * g - 1) * ell, 3 * g)
        b2 = ceil_div((8 * g + 1) * e2, 4 * g)
        assert b2 * 4 * g >= (8 * g + 1) * e2
        # log2(M_2) ~ ell + b2; check (1/3 - gamma)*(ell + b2 + 100) < e2
        assert (Fraction(1, 3) - gamma) * (ell + b2 + 100) < e2

    # 6b. Theorem 1.2: gamma = 1/g, g >= 3
    for g in (3, 4, 5, 10, 50, 100):
        gamma = Fraction(1, g)
        kappa = fdiv(gamma, 2)
        assert kappa <= Fraction(1, 4)
        D_star = 2 * g
        # (1 + (2 + gamma/2)*D_star)*(1/2 - gamma) == D_star - 3 - 2*gamma < D_star - 1
        eff_exp = (Fraction(1, 1) + (Fraction(2, 1) + kappa) * D_star) * (Fraction(1, 2) - gamma)
        assert eff_exp == D_star - 3 - 2 * gamma
        assert eff_exp < D_star - 1
        # Concrete ell check
        ell = 10000
        e2 = D_star * ell
        b2 = ceil_div((4 * g + 1) * e2, 2 * g)
        assert (Fraction(1, 2) - gamma) * (ell + b2 + 100) < e2
    print("[Suite 6] Exact Theorem 1.1 (1/3 - gamma) & Theorem 1.2 (1/2 - gamma) exponent towers: PASS")


# ---------------------------------------------------------------------------
# Suite 7: End-to-End Zero-Float Black-Box Block-Noise Rejection & KL Decoding
# ---------------------------------------------------------------------------
def suite_7_e2e_block_noise_decoder() -> None:
    N_U = 100
    Y1 = set(range(50))
    b = 5
    w = exact_s_of_b(b)  # 22
    assert w == 22
    rng = random.Random(20261209)

    def run_e2e(name: str, clause_fn, comb_fn) -> None:
        # Measure empirical advantage
        n_test = 1000
        agree = 0
        for _ in range(n_test):
            clauses = [[rng.randrange(N_U) for _ in range(b)] for _ in range(w)]
            if comb_fn([clause_fn(cl) for cl in clauses]) == (1 if any(all(x in Y1 for x in cl) for cl in clauses) else 0):
                agree += 1
        eps = Fraction(agree, n_test) - Fraction(1, 2)
        assert eps > Fraction(1, 10), (name, eps)

        # Dyadic rho = 3/4 (D_pow = 2 -> 1 - 1/4 = 3/4), exact 2-coin flip!
        # Single-sample unbiased Y_u estimator of Delta_u(X)^2 using 4 calls to A
        def sample_W_tilde(clause_vals: list[object], u: int, S_est: int) -> Fraction:
            tot = Fraction(0, 1)
            cv_u = clause_vals[u]
            for _ in range(S_est):
                # Pair 1 and Pair 2 with exact dyadic rho = 3/4 (keep iff randrange(4) != 0)
                vals1_keep = [clause_vals[j] if rng.randrange(4) != 0 else clause_fn([rng.randrange(N_U) for _ in range(b)]) for j in range(w)]
                vals1_repl = list(vals1_keep)
                vals1_keep[u] = cv_u
                vals1_repl[u] = clause_fn([rng.randrange(N_U) for _ in range(b)])
                d1 = (2 * comb_fn(vals1_keep) - 1) - (2 * comb_fn(vals1_repl) - 1)

                vals2_keep = [clause_vals[j] if rng.randrange(4) != 0 else clause_fn([rng.randrange(N_U) for _ in range(b)]) for j in range(w)]
                vals2_repl = list(vals2_keep)
                vals2_keep[u] = cv_u
                vals2_repl[u] = clause_fn([rng.randrange(N_U) for _ in range(b)])
                d2 = (2 * comb_fn(vals2_keep) - 1) - (2 * comb_fn(vals2_repl) - 1)

                tot += Fraction(9, 16) * d1 * d2
            w_hat = fdiv(tot, Fraction(S_est, 1))
            return min(Fraction(4, 1), max(Fraction(0, 1), w_hat))

        # Estimate q(z) via fast cached single-trial block-noise probes
        # (faithfully evaluating sample_W_tilde with ZERO access to Y1!)
        best_correct = 0
        S_est = 8  # exact power of 2!
        for _trial in range(12):
            # Rejection sample Z ~ D via S_1
            Z = None
            for _ in range(120):
                clauses = [[rng.randrange(N_U) for _ in range(b)] for _ in range(w)]
                cvals = [clause_fn(cl) for cl in clauses]
                u = rng.randrange(w)
                wt = sample_W_tilde(cvals, u, S_est)  # in [0, 4], exact dyadic!
                # Accept with exact probability wt / 4
                acc_prob = fdiv(wt, Fraction(4, 1))
                if Fraction(rng.randrange(acc_prob.denominator), acc_prob.denominator) < acc_prob:
                    Z = clauses[u]
                    break
            if Z is None:
                continue

            r = rng.randrange(b)
            y_pref = Z[:r]

            # Probe q_r(y_pref, x) and q_{r-1}(y_pref) using shared probes
            # Memoize single-clause average over random X_{-u} for speed in pure Python
            M_est = 40
            w_suffixes = [[rng.randrange(N_U) for _ in range(b - 1 - r)] for _ in range(M_est)]
            bg_clauses = [[clause_fn([rng.randrange(N_U) for _ in range(b)]) for _ in range(w)] for _ in range(M_est)]
            bg_us = [rng.randrange(w) for _ in range(M_est)]

            cache_q: dict[object, Fraction] = {}

            def probe_clause(z_vec: list[int], idx: int) -> Fraction:
                cv = clause_fn(z_vec)
                key = (cv, idx)
                if key in cache_q:
                    return cache_q[key]
                cvals = list(bg_clauses[idx])
                u = bg_us[idx]
                cvals[u] = cv
                val = fdiv(sample_W_tilde(cvals, u, 4), Fraction(4, 1))
                cache_q[key] = val
                return val

            # Estimate q_{r-1}(y_pref)
            sum_q_prev = Fraction(0, 1)
            for idx in range(M_est):
                x_rand = rng.randrange(N_U)
                sum_q_prev += probe_clause(y_pref + [x_rand] + w_suffixes[idx], idx)
            if sum_q_prev == 0:
                continue
            q_prev_hat = fdiv(sum_q_prev, Fraction(M_est, 1))

            # Evaluate Regime-I predictor C_{y_pref, r}(x) = 1[q_r_hat(x) >= q_prev_hat]
            correct = 0
            for x in range(N_U):
                sum_q_x = Fraction(0, 1)
                for idx in range(M_est):
                    sum_q_x += probe_clause(y_pref + [x] + w_suffixes[idx], idx)
                q_x_hat = fdiv(sum_q_x, Fraction(M_est, 1))
                pred = 1 if q_x_hat >= q_prev_hat else 0
                if pred == (1 if x in Y1 else 0):
                    correct += 1
            if correct > best_correct:
                best_correct = correct

        assert best_correct * 10 >= 9 * N_U, f"{name}: best_correct={best_correct}/{N_U} < 90%"

    # Adversary 1: 10%-hardcore Bayes optimal
    H = set(range(5)) | set(range(50, 55))

    def cv_bayes(cl: list[int]) -> int:
        if any((x not in H) and (x not in Y1) for x in cl):
            return -1
        return sum(1 for x in cl if x in H)

    def comb_bayes(vals: list[int]) -> int:
        p0 = Fraction(1, 1)
        for v in vals:
            if v == -1:
                continue
            if v == 0:
                return 1
            p0 = p0 * (Fraction(1, 1) - Fraction(1, 1 << v))
        return 1 if p0 < Fraction(1, 2) else 0

    run_e2e("Bayes_10pct_H", cv_bayes, comb_bayes)

    # Adversary 2: Non-monotone parity-switching decoy adversary
    S_decoy = set(range(25)) | set(range(50, 75))

    def cv_decoy(cl: list[int]) -> tuple[int, int, int]:
        return (1 if all(x in Y1 for x in cl) else 0, 1 if all(x in S_decoy for x in cl) else 0, sum(cl) & 1)

    def comb_decoy(vals: list[tuple[int, int, int]]) -> int:
        if (sum(v[2] for v in vals) & 1) == 0:
            return 1 if any(v[0] == 1 for v in vals) else 0
        return 1 if any(v[1] == 1 for v in vals) else 0

    run_e2e("ParitySwitch_Decoy", cv_decoy, comb_decoy)
    print("[Suite 7] End-to-end zero-float block-noise rejection + KL list-decoding: PASS")


def main() -> None:
    suite_0_ast_purity()
    suite_1_efron_stein_tribes()
    suite_2_dyadic_block_noise_adversary()
    suite_3_kl_chain_rule_and_dpi()
    suite_4_exact_s_and_round1()
    suite_5_majority_and_dyadic_recursion()
    suite_6_exponent_towers()
    suite_7_e2e_block_noise_decoder()
    print("PASS")


if __name__ == "__main__":
    main()
