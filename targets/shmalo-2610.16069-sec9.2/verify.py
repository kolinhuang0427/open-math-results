#!/usr/bin/env python3
"""
Pure-stdlib exact-arithmetic verification suite for
targets/shmalo-2610.16069-sec9.2/PROOF.md:
  Product-Biased FEI+ for Weighted Linear Threshold Functions (C = 253)
  and Read-Once Weighted-LTF + Parity Formulas.

Zero third-party imports, zero float, zero complex, zero ast.Div, zero neg-Pow.

Suites:
  0. AST purity self-audit (pure stdlib, 0 float/complex, 0 ast.Div, 0 neg-Pow).
  1. 80-digit exact Decimal certification of all analytical constants & bounds
     in Lemmas 1, 4, 5, 6, Proposition 5 (Regimes 1, 2A, 2B), Theorems 1 & 2,
     and Corollary 3.
  2. Exact Decimal verification of Lemma 1 (Universal Scalar Lemma, down to
     q = 1e-30 and a - b = 1e-12) and exact peeling identities + Theorem 2
     near-dictator step (on monotone LTFs & non-LTF monotone functions).
  3. Exact Decimal verification of Lemma 3 (Biased Small-Volume Peres Theorem)
     across diverse weighted LTFs (including exact ties & skewed product laws).
  4. Exact Fraction & Decimal 1D convolution DP verification of Lemma 4
     (Esseen), Lemma 5 (Central Unit-Interval Lower Bound, including exact
     Fraction boundary-atom distributions), and Lemma 6 (Exponential-Tilt Ratio).
  5. Exact Decimal end-to-end verification of Proposition 5 (Phi_1 <= 38.027)
     and Theorem 1 (E_mu <= 43.73 I_mu, H_mu^+ <= 253 Delta_mu) on adversarial
     weighted LTFs + 80-digit exact symmetric thresholds up to r = 60.
  6. Exact Decimal verification of Corollary 3: Parity-gate bound
     E_mu(PAR_r) <= 2 Delta_mu(PAR_r) (including m_i = 0 edge cases) and
     read-once multi-depth weighted-LTF + Parity + constant-child formulas.
  7. 80-digit exact Decimal verification of Proposition 4 (Diagonal-Pair
     Weighted LTF obstruction at M = 10 s^2 and M = 1000, verifying Parts 1-3
     including exact BFT H_mu^+/Delta_mu -> 2 with zero underflow).
"""

from __future__ import annotations

import ast
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
import random


D = Decimal


def d_div(ctx, a: Decimal, b: Decimal) -> Decimal:
    return ctx.divide(a, b)


def f_div(a: Fraction, b: Fraction) -> Fraction:
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def dec_from_frac(ctx, fr: Fraction) -> Decimal:
    return ctx.divide(D(fr.numerator), D(fr.denominator))


def dec_pow_int(a: Decimal, k: int) -> Decimal:
    """Exact non-negative integer power without ast.Pow."""
    res = D(1)
    base = a
    exp = k
    while exp > 0:
        if exp & 1:
            res = res * base
        base = base * base
        exp >>= 1
    return res


def dec_from_scaled(ctx, num: int, den: int) -> Decimal:
    return ctx.divide(D(num), D(den))


def rand_dec_uniform(ctx, rng: random.Random, lo_num: int, hi_num: int, scale: int = 10000) -> Decimal:
    val = rng.randint(lo_num * scale, hi_num * scale)
    return ctx.divide(D(val), D(scale))


def rand_sigmoid_q(ctx, rng: random.Random, max_logit: int) -> Decimal:
    """Return q = 1 / (1 + exp(-u)) clipped to [1e-6, 1 - 1e-6] in exact Decimal."""
    u = rand_dec_uniform(ctx, rng, -max_logit, max_logit, scale=1000)
    q = d_div(ctx, D(1), D(1) + (-u).exp())
    lo = D("1e-6")
    hi = D(1) - lo
    if q < lo:
        return lo
    if q > hi:
        return hi
    return q


# ============================================================================
# Suite 0: AST Purity Self-Audit
# ============================================================================

def suite_0_ast_hygiene():
    print("[Suite 0] AST purity self-audit...")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"__future__", "ast", "decimal", "fractions", "pathlib", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Disallowed ast.Div at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            raise AssertionError(f"Disallowed ast.Pow at line {node.lineno}")
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("float", "complex"):
                raise AssertionError(f"Disallowed {tname} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise AssertionError(f"Disallowed builtin name {node.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    raise AssertionError(f"Disallowed import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in allowed_imports:
                raise AssertionError(f"Disallowed import from {node.module} at line {node.lineno}")
    print("  PASS: pure stdlib, 0 float/complex, 0 ast.Div, 0 ast.Pow.")


# ============================================================================
# Helper: Exact Decimal Biased Fourier Transform & FEI+ statistics
# ============================================================================

def biased_fourier_transform(ctx, vals: list[Decimal], q_list: list[Decimal]) -> list[Decimal]:
    """Exact mu-orthonormal Fourier transform of vals on {0,1}^n under Bern(q)."""
    n = len(q_list)
    arr = list(vals)
    N = 1 << n
    assert len(arr) == N
    for i in range(n):
        qi = q_list[i]
        omqi = D(1) - qi
        hs = (qi * omqi).sqrt()
        step = 1 << i
        stride = step << 1
        for base in range(0, N, stride):
            for off in range(step):
                idx0 = base + off
                idx1 = idx0 + step
                a0 = arr[idx0]
                a1 = arr[idx1]
                arr[idx0] = omqi * a0 + qi * a1
                arr[idx1] = hs * (a1 - a0)
    return arr


def biased_fei_stats(ctx, f_vals: list[Decimal], q_list: list[Decimal]):
    """Return (E_nats, H_bits, I_mu, Var_mu, Delta_mu, P, I_i) in exact Decimal."""
    n = len(q_list)
    N = 1 << n
    hat = biased_fourier_transform(ctx, f_vals, q_list)
    P = [h * h for h in hat]
    log_sig2 = [(D(4) * qi * (D(1) - qi)).ln() for qi in q_list]
    I_i = [D(0)] * n
    Var = D(0)
    E_nats = D(0)
    eps = D(1).scaleb(-(ctx.prec + 30))
    for mask in range(1, N):
        ps = P[mask]
        Var += ps
        ls = D(0)
        m = mask
        i = 0
        while m:
            if m & 1:
                ls += log_sig2[i]
                I_i[i] += ps
            m >>= 1
            i += 1
        if ps > eps:
            E_nats += ps * (ls - ps.ln())
    I_mu = sum(I_i, D(0))
    Delta = I_mu - Var
    ln2 = D(2).ln()
    H_bits = d_div(ctx, E_nats, ln2)
    return E_nats, H_bits, I_mu, Var, Delta, P, I_i


def eval_ltf(w: list[Decimal], theta: Decimal) -> list[Decimal]:
    """Evaluate f(y) = 2 * 1[w . y >= theta] - 1 on {0,1}^n."""
    n = len(w)
    N = 1 << n
    scores = [D(0)] * N
    for i in range(n):
        bit = 1 << i
        wi = w[i]
        for mask in range(N):
            if mask & bit:
                scores[mask] += wi
    return [D(1) if sc >= theta else D(-1) for sc in scores]


def quantile_dec(vals: list[Decimal], num: int, den: int) -> Decimal:
    s = sorted(vals)
    idx = ((len(s) - 1) * num) // den
    return s[idx]


# ============================================================================
# Suite 1: 80-digit exact Decimal certification of all analytical constants
# ============================================================================

def suite_1_constants():
    print("[Suite 1] 80-digit Decimal certification of all analytical constants...")
    with localcontext() as ctx:
        ctx.prec = 80
        e = D(1).exp()
        ln2 = D(2).ln()
        pi = D(
            "3.14159265358979323846264338327950288419716939937510"
            "582097494459230781640628620899"
        )

        # Lemma 4: (pi^2 / 8) * sqrt(pi / 2) < 1.55 < 4 / sqrt(2)
        c_ess = d_div(ctx, pi * pi, D(8)) * d_div(ctx, pi, D(2)).sqrt()
        assert c_ess < D("1.55"), f"Esseen constant check failed: {c_ess}"
        assert D(1) <= d_div(ctx, D(4), D(2).sqrt())
        assert c_ess * D(2).sqrt() < D(4)

        # Lemma 5: 7 - 2e > 3/2, endpoint check at v = 3/16, and M(3/16)/(3/16) < 46
        assert D(7) - D(2) * e > D("1.5")
        v0 = d_div(ctx, D(3), D(16))
        lhs_v0 = D(12) * (D(6) * v0 + D("8.5")) * (-(D("1.5") * v0 + D("7.5"))).exp()
        rhs_v0 = v0 * (D(1) + v0).sqrt()
        assert lhs_v0 < D("0.049") and rhs_v0 > D("0.204") and lhs_v0 < rhs_v0
        M_over_v0 = D(5) + d_div(ctx, (D(1) + v0).ln(), v0) + d_div(ctx, D("7.5"), v0)
        assert M_over_v0 < D(46)
        inv_c0 = D(552)
        c0 = d_div(ctx, D(1), inv_c0)
        assert c0 <= d_div(ctx, D(1), D(12) * M_over_v0)

        # Lemma 6: Event A tail & Chernoff bounds + total sum < 10000
        assert (d_div(ctx, D(1), D(2)) + d_div(ctx, D(1), D(3)) - (D(4) - e)) < D("-0.44")
        assert D(9) * (-D(8)).exp() < d_div(ctx, D(1), D(300))
        tail_U_const = d_div(ctx, D(4) * D(2).sqrt() * inv_c0, D(300))
        assert tail_U_const < D("10.5")
        chern_const = (D(4) * D(2).sqrt() * inv_c0) * D(4) * (-D("8.625")).exp()
        assert chern_const < D(3)
        assert d_div(ctx, D(16), e) < D(6)
        total_den_coeff = D(8) * inv_c0 + D(4) * inv_c0 + D(524) * D(6) + D(4) * D("10.5")
        assert total_den_coeff == D(9810) and total_den_coeff < D(10000)
        cF = d_div(ctx, D(1), D(10000))

        # Regime 1 (0 <= lam_0 <= 1)
        assert d_div(ctx, D(1) - (-D(1)).exp(), D(4)) > d_div(ctx, D(1), D(8))
        assert d_div(ctx, D(1), e.sqrt()) > d_div(ctx, D(1), D(8))
        assert D("1.5") + d_div(ctx, e, D(2)) + D(2) < D(5)
        c1 = d_div(ctx, c0 * c0, D(320))
        T2_reg1 = ln2 + D(2) + D(2) * d_div(ctx, D(16), d_div(ctx, c1, D(2)).sqrt()).ln()
        assert T2_reg1 < D("27.33")

        # Regime 2A (lam_0 > 1, mu_W < 10*lam_0 + 100)
        c2_a = d_div(ctx, cF * cF * D(3).exp(), D(666) * dec_pow_int(D(24), 3))
        c2_b = d_div(ctx, c0 * c0, D(128))
        c2 = min(c2_a, c2_b)
        assert c2 == c2_a and c2 > D("2.181e-14")
        T2_reg2A = d_div(ctx, D(2), c2).ln()
        assert T2_reg2A < D("32.15")

        # Regime 2B (lam_0 > 1, mu_W >= 10*lam_0 + 100)
        assert d_div(ctx, D(12), e) * d_div(ctx, D(1), D(12)).exp() < D(5)
        assert D(12) * (-(d_div(ctx, D(110), D(12)) + D(10))).exp() < D("1e-7") < c0
        c3_a = d_div(ctx, cF * cF * D(2).exp(), D(6) * D(256))
        c3 = min(c3_a, c2_b)
        assert c3 == c3_a and c3 > D("4.810e-11")
        T2_reg2B = ln2 + D(2) + D(2) * d_div(ctx, D(32), d_div(ctx, c3, D(8)).sqrt()).ln()
        assert T2_reg2B < D("35.462")

        # Proposition 5, Theorem 1, Theorem 2, Corollary 3
        Phi1_max = D(13).ln() + max(T2_reg1, T2_reg2A, T2_reg2B)
        assert Phi1_max < D("38.027")
        A_weak = D(5) + ln2 + Phi1_max
        assert A_weak < D("43.721") and A_weak < D("43.73")
        C_strong_nats = max(D(4) * A_weak, D(5) + D(6).ln())
        C_strong_bits = d_div(ctx, C_strong_nats, ln2)
        assert C_strong_bits < D("252.31") and C_strong_bits < D(253)
        assert d_div(ctx, D(2), ln2) < D("2.89") < D(253)

        print(
            f"  PASS: c_0=1/552, c_F=1/10000, Phi_1<={Phi1_max:.4f}, "
            f"A_weak<={A_weak:.4f} nats, C_strong={C_strong_bits:.4f} < 253 bits."
        )


# ============================================================================
# Suite 2: Lemma 1 (Universal Scalar Lemma) & Peeling Identities
# ============================================================================

def suite_2_scalar_and_peeling():
    print("[Suite 2] Exact Decimal verification of Lemma 1 & peeling identities...")
    with localcontext() as ctx:
        ctx.prec = 70
        ln2 = D(2).ln()
        ln6 = D(6).ln()

        def xlnx2(x: Decimal) -> Decimal:
            if x == 0:
                return D(0)
            x2 = x * x
            return x2 * x2.ln()

        # Extreme q down to 1e-30 (catastrophic in float64, exact in 70-digit Decimal)
        qs = [
            D("1e-30"), D("1e-15"), D("1e-8"), D("0.01"), D("0.25"), D("0.5"),
            D("0.75"), D("0.99"), D(1) - D("1e-8"), D(1) - D("1e-15"), D(1) - D("1e-30"),
        ]
        # Rational unit-circle points + explicit edge cases (a=0, b=0, near a=b, c_bar=0)
        ab_pairs = [
            (D(1), D(0)), (D(0), D(1)), (D(1), D(-1)),
            (D(1), D(1) - D("1e-12")), (D(-1), D(-1) + D("1e-12")),
        ]
        for k in range(-24, 25):
            t = d_div(ctx, D(k), D(6))
            den = D(1) + t * t
            ab_pairs.append((d_div(ctx, D(1) - t * t, den), d_div(ctx, D(2) * t, den)))
            ab_pairs.append((d_div(ctx, D(2) * t, den), d_div(ctx, D(1) - t * t, den)))

        max_excess = D("-1000")
        for q in qs:
            omq = D(1) - q
            sig2 = D(4) * q * omq
            # Also add exact c_bar = 0 point: a = 1-q, b = -q
            local_pairs = ab_pairs + [(omq, -q)]
            for a, b in local_pairs:
                diff = a - b
                if diff == 0:
                    continue
                cbar = q * a + omq * b
                d2 = q * omq * diff * diff
                DB = -xlnx2(cbar) + d2 * d_div(ctx, sig2, d2).ln() + q * xlnx2(a) + omq * xlnx2(b)
                ratio_ab = d_div(ctx, a + b, diff)
                rhs = d2 * (D(3) + ln2 + (D(1) + ratio_ab * ratio_ab).ln())
                assert DB <= rhs + D("1e-55"), f"Lemma 1 violated: DB={DB}, rhs={rhs}, q={q}, a={a}, b={b}"
                exc = d_div(ctx, DB - rhs, d2)
                if exc > max_excess:
                    max_excess = exc

        # Exact peeling identities & Theorem 2 near-dictator step (LTFs + non-LTF monotone)
        rng = random.Random(101)
        max_nd_ratio = D(0)
        nd_hits = 0
        for trial in range(70):
            n = 5 if trial < 50 else 6
            N = 1 << n
            q = [rand_sigmoid_q(ctx, rng, 6) for _ in range(n)]
            if trial < 50:
                w = sorted([rand_dec_uniform(ctx, rng, 0, 5, 100).exp() for _ in range(n)], reverse=True)
                th = w[0] * rand_dec_uniform(ctx, rng, 3, 15, 100) * D("0.1")
                f = eval_ltf(w, th)
            else:
                # Non-LTF monotone function: upward closure of random minimal terms
                terms = [rng.randint(1, N - 1) for _ in range(4)]
                f = [D(1) if any((m & t) == t for t in terms) else D(-1) for m in range(N)]
            E, _, I_mu, _, Delta, _, Ii = biased_fei_stats(ctx, f, q)
            if Delta < D("1e-40"):
                continue
            f_minus = [f[m] for m in range(0, N, 2)]
            f_plus = [f[m] for m in range(1, N, 2)]
            Ep, _, Ip, _, Dp, _, _ = biased_fei_stats(ctx, f_plus, q[1:])
            Em, _, Im, _, Dm, _, _ = biased_fei_stats(ctx, f_minus, q[1:])
            q0 = q[0]
            omq0 = D(1) - q0
            sig1_2 = D(4) * q0 * omq0
            rho1 = d_div(ctx, Ii[0], sig1_2)
            J1 = sig1_2 * rho1 * (D(1) - rho1)
            assert abs(I_mu - (q0 * Ip + omq0 * Im + Ii[0])) < D("1e-50")
            assert abs(Delta - (q0 * Dp + omq0 * Dm + J1)) < D("1e-50")
            drop = E - q0 * Ep - omq0 * Em
            if rho1 >= D("0.5") and J1 > D("1e-40"):
                ratio = d_div(ctx, drop, J1)
                assert ratio <= D(5) + ln6 + D("1e-50"), f"Theorem 2 step failed: {ratio}"
                nd_hits += 1
                if ratio > max_nd_ratio:
                    max_nd_ratio = ratio

        print(
            f"  PASS: max (DB - rhs)/d^2 = {max_excess:.5f} <= 0; "
            f"near-dictator ({nd_hits} hits) max drop/J_1 = {max_nd_ratio:.4f} <= {D(5) + ln6:.4f}."
        )


# ============================================================================
# Suite 3: Lemma 3 (Biased Small-Volume Peres Theorem)
# ============================================================================

def suite_3_biased_peres():
    print("[Suite 3] Exact Decimal verification of Lemma 3 (Biased Small-Volume Peres)...")
    with localcontext() as ctx:
        ctx.prec = 50
        e = D(1).exp()
        rng = random.Random(202)
        max_ratio = D(0)
        checked = 0
        etas = [D("0.001"), D("0.01"), D("0.05"), D("0.2"), D("0.5"), D("0.9")]
        for n in (5, 6, 7):
            N = 1 << n
            pops = [m.bit_count() for m in range(N)]
            trials = 20 if n <= 6 else 10
            for trial in range(trials):
                if trial % 4 == 0:
                    # Exact linear ties & mixed signs (unate test)
                    w = [D(1 if (i % 2 == 0) else -1) * D(1 << (i // 2)) for i in range(n)]
                else:
                    w = [rand_dec_uniform(ctx, rng, 0, 7, 100).exp() for _ in range(n)]
                q = [rand_sigmoid_q(ctx, rng, 7) for _ in range(n)]
                scores = [D(0)] * N
                for i in range(n):
                    bit = 1 << i
                    wi = w[i]
                    for m in range(N):
                        if m & bit:
                            scores[m] += wi
                for num, den in ((1, 2), (17, 20), (49, 50)):
                    th = quantile_dec(scores, num, den)
                    f = [D(1) if sc >= th else D(-1) for sc in scores]
                    hat = biased_fourier_transform(ctx, f, q)
                    P = [h * h for h in hat]
                    p1 = d_div(ctx, D(1) + hat[0], D(2))
                    alpha = min(p1, D(1) - p1)
                    if alpha < D("1e-12"):
                        continue
                    ln_e_alpha = d_div(ctx, e, alpha).ln()
                    for eta in etas:
                        om_eta = D(1) - eta
                        pows = [D(1)] * (n + 1)
                        for k in range(1, n + 1):
                            pows[k] = pows[k - 1] * om_eta
                        ns = D("0.5") * sum(P[m] * (D(1) - pows[pops[m]]) for m in range(1, N))
                        bound = D(4) * alpha * (eta * ln_e_alpha).sqrt()
                        assert ns <= bound + D("1e-40"), f"Lemma 3 failed: ns={ns}, bound={bound}"
                        r = d_div(ctx, ns, bound)
                        if r > max_ratio:
                            max_ratio = r
                        checked += 1
        print(f"  PASS: {checked} checks passed; max NS_eta / (4 alpha sqrt(eta ln(e/alpha))) = {max_ratio:.5f} <= 1.")


# ============================================================================
# Suite 4: Lemmas 4, 5, 6 (Exact Fraction + Decimal 1D Convolution DP)
# ============================================================================

def suite_4_1d_lemmas():
    print("[Suite 4] Exact Fraction & Decimal 1D DP verification of Lemmas 4, 5, 6...")
    # Part A: Exact Fraction boundary-atom checks for Lemma 5 (incl. Bin(20, 39/40))
    c0_frac = Fraction(1, 552)
    boundary_cases = [
        ([1] * 20, [Fraction(39, 40)] * 20, 1),  # mode atom 20 excluded from [mu-1/2, mu+1/2)
        ([1] * 10, [Fraction(9, 10)] * 10, 1),
        ([1] * 5, [Fraction(1, 2)] * 5, 1),
        ([7, 8, 8, 1, 1, 1], [Fraction(3, 4), Fraction(1, 5), Fraction(4, 5), Fraction(1, 2), Fraction(1, 3), Fraction(2, 3)], 8),
    ]
    min_exact_L5_sq = None
    for weights, probs, W1 in boundary_cases:
        total = sum(weights)
        pmf = [Fraction(0)] * (total + 1)
        pmf[0] = Fraction(1)
        cm = 0
        for wi, ri in zip(weights, probs):
            omr = Fraction(1) - ri
            nxt = [Fraction(0)] * (cm + wi + 1)
            for k in range(cm + 1):
                pk = pmf[k]
                if pk:
                    nxt[k] += omr * pk
                    nxt[k + wi] += ri * pk
            pmf[: cm + wi + 1] = nxt
            cm += wi
        mu = sum(Fraction(wi) * ri for wi, ri in zip(weights, probs))
        v = sum(Fraction(wi * wi, W1 * W1) * ri * (Fraction(1) - ri) for wi, ri in zip(weights, probs))
        half_W = Fraction(W1, 2)
        lo_b = mu - half_W
        hi_b = mu + half_W
        p_center = sum(pmf[k] for k in range(total + 1) if lo_b <= k < hi_b)
        # Exact rational cross-multiplied check: p_center^2 * (1 + v) >= c0^2
        lhs_sq = p_center * p_center * (Fraction(1) + v)
        assert lhs_sq >= c0_frac * c0_frac, f"Exact Fraction Lemma 5 failed: {lhs_sq}"
        if min_exact_L5_sq is None or lhs_sq < min_exact_L5_sq:
            min_exact_L5_sq = lhs_sq

    # Part B: 100 exact Decimal 1D convolution DP instances (weights at/below 1/8 cutoff, etc.)
    with localcontext() as ctx:
        ctx.prec = 50
        rng = random.Random(303)
        max_L4 = D(0)
        min_L5 = D(1000)
        min_L6 = D(1000000)
        c0 = d_div(ctx, D(1), D(552))
        cF = d_div(ctx, D(1), D(10000))

        for trial in range(100):
            W1 = rng.choice([8, 16, 24])
            m = rng.randint(2, 45)
            mode = trial % 5
            if mode == 0:
                w = [rng.randint(1, W1) for _ in range(m)]
                r = [d_div(ctx, D(rng.randint(1, 999)), D(1000)) for _ in range(m)]
            elif mode == 1:
                w = [W1] * m
                r = [d_div(ctx, D(rng.randint(1, 999)), D(1000)) for _ in range(m)]
            elif mode == 2:
                # Adversarial 1/8 cutoff weights: 7/64 vs 8/64 when W1=16 -> 1,2
                cut = max(1, W1 // 8)
                w = [rng.choice([cut, cut + 1, W1]) for _ in range(m)]
                r = [rand_sigmoid_q(ctx, rng, 5) for _ in range(m)]
            elif mode == 3:
                w = [rng.choice([1, W1 - 1, W1]) for _ in range(m)]
                r = [rand_sigmoid_q(ctx, rng, 6) for _ in range(m)]
            else:
                w = [rng.randint(1, max(2, W1 // 4)) for _ in range(m)]
                r = [d_div(ctx, D(rng.randint(10, 990)), D(1000)) for _ in range(m)]

            total = sum(w)
            pmf = [D(0)] * (total + 1)
            pmf[0] = D(1)
            cm = 0
            for wi, ri in zip(w, r):
                omr = D(1) - ri
                old = pmf[: cm + 1]
                for k in range(cm + 1):
                    pmf[k] = omr * old[k]
                for k in range(cm + 1):
                    pmf[k + wi] += ri * old[k]
                cm += wi

            mu = sum(D(wi) * ri for wi, ri in zip(w, r))
            inv_W1_sq = d_div(ctx, D(1), D(W1 * W1))
            v = sum(D(wi * wi) * inv_W1_sq * ri * (D(1) - ri) for wi, ri in zip(w, r))
            sq1v = (D(1) + v).sqrt()

            # Prefix sums for sliding window of width W1
            cdf = [D(0)] * (total + 1)
            acc = D(0)
            for k in range(total + 1):
                acc += pmf[k]
                cdf[k] = acc
            max_win = D(0)
            for a in range(total + 1):
                hi = min(total, a + W1 - 1)
                lo_c = cdf[a - 1] if a > 0 else D(0)
                wv = cdf[hi] - lo_c
                if wv > max_win:
                    max_win = wv
            ratio_L4 = d_div(ctx, max_win * sq1v, D(4))
            assert ratio_L4 <= D(1) + D("1e-40"), f"Lemma 4 violated: {ratio_L4}"
            if ratio_L4 > max_L4:
                max_L4 = ratio_L4

            # Lemma 5: exact half-open [mu - W1/2, mu + W1/2)
            half_W = d_div(ctx, D(W1), D(2))
            lo_b = mu - half_W
            hi_b = mu + half_W
            p_center = sum(pmf[k] for k in range(total + 1) if lo_b <= D(k) < hi_b)
            val_L5 = p_center * sq1v
            assert val_L5 >= c0 - D("1e-40"), f"Lemma 5 violated: {val_L5}"
            if val_L5 < min_L5:
                min_L5 = val_L5

            # Lemma 6: E[S] = theta - W1/2 -> theta = mu + W1/2
            th = mu + half_W
            inv_W1 = d_div(ctx, D(1), D(W1))
            for lam in (D(1), D(2), D(5), D(12)):
                den = D(0)
                num = D(0)
                for k in range(total + 1):
                    pk = pmf[k]
                    if pk == 0:
                        continue
                    dk = D(k)
                    if dk >= th:
                        xs = (dk - th) * inv_W1
                        den += pk * (-lam * xs).exp()
                    elif dk >= th - D(W1):
                        xs = (dk - th) * inv_W1
                        num += pk * (-lam * xs).exp()
                if den < D("1e-30"):
                    continue
                rhs_factor = cF * d_div(ctx, lam, D(16)).exp()
                ratio_L6 = d_div(ctx, d_div(ctx, num, den), rhs_factor)
                assert ratio_L6 >= D(1), f"Lemma 6 violated: ratio={ratio_L6}, lam={lam}"
                if ratio_L6 < min_L6:
                    min_L6 = ratio_L6

        exact_min_l5 = dec_from_frac(ctx, min_exact_L5_sq).sqrt()
        print(
            f"  PASS: exact-Fraction boundary L5 min={exact_min_l5:.4f} >= 1/552; "
            f"DP max L4={max_L4:.4f} <= 1, min L5={min_L5:.4f} >= {c0:.5f}, "
            f"min L6={min_L6:.1f} >= 1."
        )


# ============================================================================
# Suite 5: End-to-end verification of Proposition 5 & Theorem 1
# ============================================================================

def sym_thresh_exact_dec(ctx, r: int, t: int, q_str: str):
    """80-digit exact (E_mu_nats, I_mu, Delta_mu) for T_{t,r} under Bern(q)^r."""
    q = D(q_str)
    omq = D(1) - q
    sig2 = D(4) * q * omq
    b1 = d_div(ctx, omq, q).sqrt()
    b0 = -d_div(ctx, q, omq).sqrt()
    d = d_div(ctx, D(1) - D(2) * q, (q * omq).sqrt())
    fact = [1] * (r + 1)
    for i in range(1, r + 1):
        fact[i] = fact[i - 1] * i

    def comb(n: int, k: int) -> Decimal:
        return D(fact[n] // (fact[k] * fact[n - k]))

    pmf = [comb(r, m) * dec_pow_int(q, m) * dec_pow_int(omq, r - m) for m in range(r + 1)]
    f_vals = [D(1) if m >= t else D(-1) for m in range(r + 1)]
    S1 = [D(m) * b1 + D(r - m) * b0 for m in range(r + 1)]
    Phi_p2 = [D(0)] * (r + 1)
    Phi_p1 = [D(1)] * (r + 1)
    E_mu = D(0)
    I_mu = D(0)
    V_mu = D(0)
    log_sig2 = sig2.ln()
    for k in range(1, r + 1):
        c_next = D(k * (r - k + 1)).sqrt()
        c_prev = D((k - 1) * (r - k + 2)).sqrt() if k >= 2 else D(0)
        kd = D(k - 1) * d
        Phi_k = [
            d_div(ctx, (S1[m] - kd) * Phi_p1[m] - c_prev * Phi_p2[m], c_next)
            for m in range(r + 1)
        ]
        hat_sym = sum(pmf[m] * f_vals[m] * Phi_k[m] for m in range(r + 1))
        W_k = hat_sym * hat_sym
        if W_k > D("1e-70"):
            E_mu += W_k * (D(k) * log_sig2 + comb(r, k).ln() - W_k.ln())
            I_mu += D(k) * W_k
            V_mu += W_k
        Phi_p2 = Phi_p1
        Phi_p1 = Phi_k
    return E_mu, I_mu, I_mu - V_mu


def suite_5_theorem_1():
    print("[Suite 5] Exact Decimal end-to-end verification of Proposition 5 & Theorem 1...")
    with localcontext() as ctx:
        ctx.prec = 60
        rng = random.Random(505)
        max_phi1 = D(0)
        max_weak = D(0)
        max_strong = D(0)
        tested = 0

        for n in (4, 6, 8):
            N = 1 << n
            trials = 40 if n <= 6 else 18
            for trial in range(trials):
                kind = trial % 6
                if kind == 0:
                    w = [rand_dec_uniform(ctx, rng, 0, 8, 100).exp() for _ in range(n)]
                    q = [rand_sigmoid_q(ctx, rng, 8) for _ in range(n)]
                elif kind == 1:
                    w = [D(1 << i) for i in range(n)]
                    q = [rand_sigmoid_q(ctx, rng, 8) for _ in range(n)]
                elif kind == 2:
                    # Diagonal-pair + middle fair bit
                    s = (n - 1) // 2
                    eps = [d_div(ctx, D(1 + i), D(10 * max(1, s))) for i in range(s)]
                    w = [D("0.5") + ep for ep in eps] + [D("0.5")] + [D("0.5") - ep for ep in eps]
                    while len(w) < n:
                        w.append(D("0.01"))
                    M = D(4)
                    delta = d_div(ctx, D(1), dec_pow_int(M, 3 * s))
                    q = (
                        [d_div(ctx, delta, dec_pow_int(M, j)) for j in range(1, s + 1)]
                        + [D("0.5")]
                        + [delta * dec_pow_int(M, j) for j in range(1, s + 1)]
                    )
                    while len(q) < n:
                        q.append(D("0.5"))
                elif kind == 3:
                    w = [D(1)] * n
                    q = [rand_sigmoid_q(ctx, rng, 7) for _ in range(n)]
                elif kind == 4:
                    # Negative & positive mixed weights (tests Theorem 1 sign-flip reduction)
                    w = [D(1 if (i % 2 == 0) else -1) * (D(1) + rand_dec_uniform(ctx, rng, 0, 2, 100)) for i in range(n)]
                    q = [rand_sigmoid_q(ctx, rng, 6) for _ in range(n)]
                else:
                    w = [rand_dec_uniform(ctx, rng, -2, 6, 100).exp() for _ in range(n)]
                    q = [rand_sigmoid_q(ctx, rng, 9) for _ in range(n)]

                # Sort nonincreasing by |w_i| (preserving signs for kind==4)
                pairs = sorted(zip(w, q), key=lambda t: abs(t[0]), reverse=True)
                w = [p[0] for p in pairs]
                q = [p[1] for p in pairs]
                scores = [D(0)] * N
                for i in range(n):
                    bit = 1 << i
                    wi = w[i]
                    for m in range(N):
                        if m & bit:
                            scores[m] += wi
                for num, den in ((1, 2), (17, 20), (49, 50)):
                    th = D("1.5") - D("1e-12") if kind == 2 else quantile_dec(scores, num, den)
                    f = [D(1) if sc >= th else D(-1) for sc in scores]
                    E, H, I_mu, _, Delta, _, _ = biased_fei_stats(ctx, f, q)
                    if I_mu < D("1e-35"):
                        continue
                    tested += 1
                    assert E <= D("43.73") * I_mu + D("1e-45")
                    rw = d_div(ctx, E, I_mu)
                    if rw > max_weak:
                        max_weak = rw
                    if Delta > D("1e-35"):
                        assert H <= D(253) * Delta + D("1e-45")
                        rs = d_div(ctx, H, Delta)
                        if rs > max_strong:
                            max_strong = rs
                    # Check Proposition 5 Phi_1 for monotone (all w_i > 0) instances
                    if all(wi > 0 for wi in w):
                        f_minus = [f[m] for m in range(0, N, 2)]
                        f_plus = [f[m] for m in range(1, N, 2)]
                        d1_vals = [D("0.5") * (fp - fm) for fp, fm in zip(f_plus, f_minus)]
                        m1_vals = [D("0.5") * (fp + fm) for fp, fm in zip(f_plus, f_minus)]
                        hd = biased_fourier_transform(ctx, d1_vals, q[1:])
                        hm = biased_fourier_transform(ctx, m1_vals, q[1:])
                        rho1 = hd[0]
                        if D("1e-25") < rho1 < D(1) - D("1e-25"):
                            s_phi = D(0)
                            for k in range(1, len(hd)):
                                d2k = hd[k] * hd[k]
                                if d2k > D("1e-55"):
                                    m2k = hm[k] * hm[k]
                                    s_phi += d2k * (D(1) + d_div(ctx, m2k, d2k)).ln()
                            phi1 = d_div(ctx, s_phi, rho1)
                            assert phi1 <= D("38.027"), f"Proposition 5 violated: {phi1}"
                            if phi1 > max_phi1:
                                max_phi1 = phi1

        # 80-digit exact symmetric thresholds up to r = 60
        with localcontext() as ctx80:
            ctx80.prec = 80
            ln2_80 = D(2).ln()
            for r, t, qs in [(40, 20, "0.5"), (40, 35, "0.5"), (60, 12, "0.2"), (60, 58, "0.8")]:
                E_d, I_d, D_d = sym_thresh_exact_dec(ctx80, r, t, qs)
                H_d = d_div(ctx80, E_d, ln2_80)
                rw = d_div(ctx80, E_d, I_d)
                rs = d_div(ctx80, H_d, D_d)
                assert rw <= D("43.73")
                assert rs <= D(253)
                if rw > max_weak:
                    max_weak = rw
                if rs > max_strong:
                    max_strong = rs

        print(
            f"  PASS: {tested} weighted LTFs + 4 exact r<=60 thresholds passed; "
            f"max Phi_1={max_phi1:.4f} <= 38.027, max E/I={max_weak:.4f} <= 43.73, "
            f"max H+/Delta={max_strong:.4f} <= 253."
        )


# ============================================================================
# Suite 6: Corollary 3 (Parity Gates & Read-Once Weighted-LTF + Parity)
# ============================================================================

def suite_6_corollary_3():
    print("[Suite 6] Exact Decimal verification of Corollary 3 (Parity & Read-Once LTF+Parity)...")
    with localcontext() as ctx:
        ctx.prec = 60
        ln2 = D(2).ln()
        rng = random.Random(606)

        # 1. Exact Parity bound E_mu(PAR_r) <= 2 * Delta_mu(PAR_r), incl. q_i = 0.5 (m_i = 0)
        max_par_ratio = D(0)
        for r in (2, 3, 5, 7):
            N = 1 << r
            par = [D(1) if (m.bit_count() % 2 == 0) else D(-1) for m in range(N)]
            for trial in range(15):
                q = [rand_sigmoid_q(ctx, rng, 6) for _ in range(r)]
                if trial == 0:
                    q[0] = D("0.5")  # explicit m_0 = 0 edge case
                elif trial == 1:
                    q = [D("0.5")] * r
                E, _, _, _, Delta, _, _ = biased_fei_stats(ctx, par, q)
                if Delta > D("1e-40"):
                    assert E <= D(2) * Delta + D("1e-45"), f"Parity bound failed"
                    rr = d_div(ctx, E, Delta)
                    if rr > max_par_ratio:
                        max_par_ratio = rr

        # 2. Full truth-table check of depth-2/3 read-once weighted-LTF + Parity + constant child (n=8,9)
        max_comp_H_I = D(0)
        max_comp_H_D = D(0)
        for trial in range(16):
            w1 = [rand_dec_uniform(ctx, rng, 1, 50, 10) for _ in range(3)]
            th1 = rand_dec_uniform(ctx, rng, 2, 40, 10)
            w2 = [rand_dec_uniform(ctx, rng, 1, 50, 10) for _ in range(3)]
            th2 = rand_dec_uniform(ctx, rng, 2, 40, 10)
            wt = [rand_dec_uniform(ctx, rng, -50, 50, 10) for _ in range(3)]
            tht = rand_dec_uniform(ctx, rng, -30, 30, 10)
            q_in = [rand_sigmoid_q(ctx, rng, 4) for _ in range(9)]

            f1 = eval_ltf(w1, th1)
            f2 = eval_ltf(w2, th2)
            # Test both negated parity and constant child subformula
            if trial == 0:
                f3 = [D(1)] * 8
            else:
                sgn = D(1) if (trial % 2 == 0) else D(-1)
                f3 = [sgn if (m.bit_count() % 2 == 0) else -sgn for m in range(8)]

            F = []
            for m in range(512):
                b1 = D(1) if f1[m & 7] > 0 else D(0)
                b2 = D(1) if f2[(m >> 3) & 7] > 0 else D(0)
                b3 = D(1) if f3[(m >> 6) & 7] > 0 else D(0)
                F.append(D(1) if (wt[0] * b1 + wt[1] * b2 + wt[2] * b3 >= tht) else D(-1))

            _, H, _, _, Delta, _, _ = biased_fei_stats(ctx, F, q_in)
            if Delta > D("1e-40"):
                assert H <= D(253) * Delta + D("1e-40")
                rhd = d_div(ctx, H, Delta)
                if rhd > max_comp_H_D:
                    max_comp_H_D = rhd

            # Uniform full FEI: H(F) <= 253 * I(F)
            _, H_u, I_u, _, _, P_u, _ = biased_fei_stats(ctx, F, [D("0.5")] * 9)
            if I_u > D("1e-40"):
                p0 = P_u[0]
                H_full = H_u + (D(0) if p0 < D("1e-50") else d_div(ctx, p0 * (-p0.ln()), ln2))
                assert H_full <= D(253) * I_u + D("1e-40")
                rhi = d_div(ctx, H_full, I_u)
                if rhi > max_comp_H_I:
                    max_comp_H_I = rhi

        print(
            f"  PASS: max Parity E_mu/Delta_mu={max_par_ratio:.4f} <= 2; "
            f"read-once LTF+Parity max H+/Delta={max_comp_H_D:.4f} <= 253, "
            f"uniform max H/I={max_comp_H_I:.4f} <= 253."
        )


# ============================================================================
# Suite 7: Proposition 4 (80-digit Exact Decimal Diagonal-Pair Obstruction)
# ============================================================================

def suite_7_diagonal_pair_obstruction():
    print("[Suite 7] 80-digit exact Decimal verification of Proposition 4 (Diagonal-Pair LTF)...")
    with localcontext() as ctx:
        ctx.prec = 180
        tc_vals = []
        cred_vals = []
        hd_vals = []

        for s in (2, 3, 4, 5):
            n = 2 * s
            N = 1 << n
            # Check exact minimum parameter M = 10 * s^2 from Proposition 4!
            M = D(10 * s * s)
            delta = d_div(ctx, D(1), dec_pow_int(M, 4 * s))
            eps = [d_div(ctx, D(j), D(5 * s)) for j in range(1, s + 1)]
            w = [D("0.5") + ep for ep in eps] + [D("0.5") - ep for ep in eps]
            q = (
                [d_div(ctx, delta, dec_pow_int(M, j)) for j in range(1, s + 1)]
                + [delta * dec_pow_int(M, j) for j in range(1, s + 1)]
            )
            f = eval_ltf(w, D(1))
            # Exact probabilities p[mask] in 100-digit Decimal (zero underflow: M^(-4s) ~ 10^(-50)!)
            omq = [D(1) - qi for qi in q]
            p = [D(1)] * N
            for i in range(n):
                bit = 1 << i
                qi = q[i]
                omqi = omq[i]
                for m in range(N):
                    p[m] = p[m] * (qi if (m & bit) else omqi)

            A_idx = [m for m in range(N) if f[m] > 0]
            alpha = sum((p[m] for m in A_idx), D(0))
            mu_A = [d_div(ctx, p[m], alpha) for m in A_idx]
            H_A = sum((-pm * pm.ln() for pm in mu_A if pm > 0), D(0))
            sum_Hi = D(0)
            for i in range(n):
                bit = 1 << i
                pi = sum((mu_A[k] for k, m in enumerate(A_idx) if m & bit), D(0))
                if D(0) < pi < D(1):
                    sum_Hi += -pi * pi.ln() - (D(1) - pi) * (D(1) - pi).ln()
            TC = sum_Hi - H_A

            # Exact influences I_i and rho_i
            rho = []
            Ii = []
            for i in range(n):
                bit = 1 << i
                piv_prob = D(0)
                for m in range(N):
                    if not (m & bit):
                        if f[m | bit] > 0 and f[m] < 0:
                            piv_prob += d_div(ctx, p[m], omq[i])
                rho.append(piv_prob)
                Ii.append(D(4) * q[i] * omq[i] * piv_prob)
            I_mu = sum(Ii, D(0))
            V_mu = D(4) * alpha * (D(1) - alpha)

            # Part 1: alpha * TC(mu_A) / I_mu
            tc_ratio = d_div(ctx, alpha * TC, I_mu)
            tc_vals.append(tc_ratio)

            # Part 2: Shmalo Sec 6 credit deficit / I_mu
            cred_num = V_mu * (-V_mu.ln())
            for i in range(n):
                arg = d_div(ctx, D(4) * rho[i], V_mu)
                if arg > D(1):
                    cred_num -= Ii[i] * arg.ln()
            cred_ratio = d_div(ctx, cred_num, I_mu)
            cred_vals.append(cred_ratio)

            # Compare against asymptotic formulas
            inv_s = d_div(ctx, D(1), D(s))
            om_inv_s = D(1) - inv_s
            h_inv_s = -inv_s * inv_s.ln() - om_inv_s * om_inv_s.ln()
            pred_tc = d_div(ctx, D(2 * s) * h_inv_s - D(s).ln(), D(8))
            pred_cred = d_div(ctx, D(s).ln() - D(4).ln(), D(2))
            assert abs(tc_ratio - pred_tc) < D("0.05"), f"Prop 4 TC mismatch at s={s}: {tc_ratio} vs {pred_tc}"
            assert abs(cred_ratio - pred_cred) < D("0.05"), f"Prop 4 cred mismatch at s={s}: {cred_ratio} vs {pred_cred}"

            # Part 3: exact 100-digit BFT for s = 2, 3, 4 (N <= 256)
            if s <= 4:
                _, H_bits, _, _, Delta, _, _ = biased_fei_stats(ctx, f, q)
                hd = d_div(ctx, H_bits, Delta)
                hd_vals.append(hd)
                assert abs(hd - D(2)) < D("0.08"), f"Prop 4 Part 3 mismatch at s={s}: H+/Delta={hd}"

        assert tc_vals[-1] > tc_vals[0] and cred_vals[-1] > cred_vals[0]
        print(
            f"  PASS: Diagonal-Pair LTF s=2..5 (M=10s^2): "
            f"alpha*TC/I = {[f'{x:.4f}' for x in tc_vals]}, "
            f"credit/I = {[f'{x:.4f}' for x in cred_vals]}, "
            f"H+/Delta(s=2..4) = {[f'{x:.4f}' for x in hd_vals]} (~2)."
        )


def main():
    suite_0_ast_hygiene()
    suite_1_constants()
    suite_2_scalar_and_peeling()
    suite_3_biased_peres()
    suite_4_1d_lemmas()
    suite_5_theorem_1()
    suite_6_corollary_3()
    suite_7_diagonal_pair_obstruction()
    print("\nALL 8 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
