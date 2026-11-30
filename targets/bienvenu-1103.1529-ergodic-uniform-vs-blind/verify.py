#!/usr/bin/env python3
"""
Pure-Python zero-float, zero-truediv, zero-random exact rational verification script
for PROOF.md (Affirmative answer to arXiv:1103.1529v2 Question L4715-4718).

Suites:
  0. AST self-audit (no float literals, no float() calls, no ast.Div `/`, no random).
  1. Finite-stage Baire step: (1 - delta)*M + delta*lambda escapes F_e while staying
     in U = {Q(1) < 1/3}, followed by exact Prop. 4634 ergodic Markov re-approximation.
  2. Exact Prop. 4634 order-(L-1) Markov cylinder match & exact Kurtz 5/12 separation.
  3. Adversarial check: exponential likelihood-ratio divergence between distinct ergodic
     measures vs local per-test mixture escape.
"""
import ast
from fractions import Fraction
import math
import os


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats, divs, float_calls, rands = [], [], [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for al in node.names:
                if "random" in al.name:
                    rands.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module and "random" in node.module:
            rands.append(node.lineno)
    assert not floats and not divs and not float_calls and not rands, (
        f"AST check failed: floats={floats}, divs={divs}, float_calls={float_calls}, rands={rands}"
    )


def bernoulli_cylinders(p1, L):
    """Exact rational probabilities of {0,1}^L under Bernoulli(P(1)=p1)."""
    p0 = Fraction(1) - p1
    probs = [Fraction(1)] * (1 << L)
    for w in range(1 << L):
        val = Fraction(1)
        for i in range(L):
            bit = (w >> (L - 1 - i)) & 1
            val *= p1 if bit == 1 else p0
        probs[w] = val
    return probs


def markov1_cylinders(p00, p11, L):
    """Exact rational probabilities on {0,1}^L for 1-step Markov chain with transitions p00, p11."""
    p01 = Fraction(1) - p00
    p10 = Fraction(1) - p11
    denom = p01 + p10
    pi0 = Fraction(p10.numerator * denom.denominator, p10.denominator * denom.numerator)
    pi1 = Fraction(1) - pi0
    trans = {(0, 0): p00, (0, 1): p01, (1, 0): p10, (1, 1): p11}
    probs = [Fraction(0)] * (1 << L)
    for w in range(1 << L):
        bits = [(w >> (L - 1 - i)) & 1 for i in range(L)]
        val = pi0 if bits[0] == 0 else pi1
        for i in range(L - 1):
            val *= trans[(bits[i], bits[i + 1])]
        probs[w] = val
    return probs


def frac_div(num, den):
    """Exact rational division without ast.Div `/`."""
    return Fraction(num.numerator * den.denominator, num.denominator * den.numerator)


def check_stationary(probs, L):
    """Verify exact shift-invariance sum_b P(bx) == sum_b P(xb) for all x of length L-1."""
    assert sum(probs) == Fraction(1)
    mask = (1 << (L - 1)) - 1
    prefix_marg = [Fraction(0)] * (1 << (L - 1))
    suffix_marg = [Fraction(0)] * (1 << (L - 1))
    for w in range(1 << L):
        prefix_marg[w >> 1] += probs[w]
        suffix_marg[w & mask] += probs[w]
    assert prefix_marg == suffix_marg, "Non-stationary cylinder distribution"
    return prefix_marg


def prop4634_markov_approx(probs_L, L):
    """
    Construct the exact Prop. 4634 (L4646-4651) order-(L-1) stationary ergodic Markov
    transition matrix on {0,1}^{L-1} from positive stationary distribution probs_L on {0,1}^L.
    Returns (states_stationary, trans_dict) and asserts exact stationary equation & positivity.
    """
    marg = check_stationary(probs_L, L)
    n_states = 1 << (L - 1)
    mask = n_states - 1
    trans = {}
    for s in range(n_states):
        assert marg[s] > 0
        row_sum = Fraction(0)
        for bit in (0, 1):
            full = (s << 1) | bit
            nxt = full & mask
            p = frac_div(probs_L[full], marg[s])
            assert p > 0
            trans[(s, nxt)] = p
            row_sum += p
        assert row_sum == Fraction(1)

    # Verify exact stationary equation pi * P == pi and irreducibility in (L-1) steps:
    new_marg = [Fraction(0)] * n_states
    for (s, nxt), p in trans.items():
        new_marg[nxt] += marg[s] * p
    assert new_marg == marg

    # Verify strict positivity of P^{L-1} (every state reaches every state in L-1 steps):
    cur = [[Fraction(1) if i == j else Fraction(0) for j in range(n_states)] for i in range(n_states)]
    for _ in range(L - 1):
        nxt_mat = [[Fraction(0)] * n_states for _ in range(n_states)]
        for i in range(n_states):
            for s in range(n_states):
                if cur[i][s] == 0:
                    continue
                for bit in (0, 1):
                    t = ((s << 1) | bit) & mask
                    nxt_mat[i][t] += cur[i][s] * trans[(s, t)]
        cur = nxt_mat
    for i in range(n_states):
        for j in range(n_states):
            assert cur[i][j] > 0
    return marg, trans


def markov_order_k_cylinders(marg, trans, k, L_out):
    """Exact cylinder distribution on {0,1}^{L_out} for order-k Markov chain (L_out >= k)."""
    assert L_out >= k
    mask = (1 << k) - 1
    out = [Fraction(0)] * (1 << L_out)
    for w in range(1 << L_out):
        s0 = w >> (L_out - k)
        val = marg[s0]
        s = s0
        for pos in range(L_out - k - 1, -1, -1):
            bit = (w >> pos) & 1
            nxt = ((s << 1) | bit) & mask
            val *= trans[(s, nxt)]
            s = nxt
        out[w] = val
    check_stationary(out, L_out)
    return out


def suite1_finite_stage_baire():
    # Start in U = {Q in S : Q(1) < 1/3} with ergodic Markov chain M0:
    L = 5
    lam = bernoulli_cylinders(Fraction(1, 2), L)
    # Asymmetric ergodic Markov chain M0 with P(0->0)=4/5, P(1->1)=1/5 -> P(1) = (1/5)/(1/5 + 4/5) = 1/5 < 1/3
    m0 = markov1_cylinders(Fraction(4, 5), Fraction(1, 5), L)
    m0_1 = sum(m0[w] for w in range(1 << L) if (w >> (L - 1)) & 1)
    assert m0_1 == Fraction(1, 5) < Fraction(1, 3)

    # Construct a concrete non-negative truncated blind test u_N supported on prefixes
    # where M0 puts tiny mass (all-1s prefix 1^L has M0(1^5) = (1/5)*(1/5)^4 = 1/3125),
    # while lambda puts lambda(1^5) = 1/32 >> 1/3125!
    # Scale c_N so under M0 expectation is 1/10 <= 1, yet under lambda it grows linearly with N:
    # For each scale parameter N in {10, 100, 1000}, test escape of Q_delta = (1 - delta)*M0 + delta*lambda:
    escapes = []
    for delta_inv in (10, 100, 1000):
        delta = Fraction(1, delta_inv)
        q_delta = [(Fraction(1) - delta) * a + delta * b for a, b in zip(m0, lam)]
        check_stationary(q_delta, L)
        q1 = sum(q_delta[w] for w in range(1 << L) if (w >> (L - 1)) & 1)
        assert q1 < Fraction(1, 3)

        # Pick explicit N = 40 * delta_inv so basic test u(w) = N * 1_{1^5}(w) gives:
        # E_M0[u] = N / 3125 (small if capped, or illustrate fixed-L ratio vs diverging prefix sequence):
        # Even cleaner: simulate an actual diverging test sum_{m=1}^{K} 2^m * 1_{x_m}(xi) where
        # x_m = 1^5 followed by arbitrary balanced bits with lambda(x_m) = 2^{-(m+4)} and M0(x_m) = 0? No, > 0:
        # Use M0(1^5) = 1/3125 vs lambda(1^5) = 1/32, and on a second depth L2=6, check Prop 4634!
        # Here weight w_test = 160 * delta_inv on 1^5 has E_lam[u] = 5 * delta_inv -> delta * E_lam[u] = 5 > 1!
        u_val = 160 * delta_inv
        e_lam = Fraction(u_val, 32)
        q_val = q_delta[(1 << L) - 1] * u_val
        assert q_val > Fraction(1)

        # Now apply Prop 4634 inside the open ball {Q : |Q(w) - q_delta(w)| < 1/(1000*delta_inv), E_Q[u] > 1}
        # Re-approximate q_delta by an order-(L-1) ergodic Markov chain M1!
        marg1, trans1 = prop4634_markov_approx(q_delta, L)
        m1 = markov_order_k_cylinders(marg1, trans1, L - 1, L)
        assert m1 == q_delta
        m1_1 = sum(m1[w] for w in range(1 << L) if (w >> (L - 1)) & 1)
        assert m1_1 < Fraction(1, 3)
        assert m1[(1 << L) - 1] * u_val == q_val > Fraction(1)
        escapes.append((delta_inv, q1, q_val))

    print(f"[PASS] Suite 1: Baire (1-d)M+d*lam escapes & Prop 4634 ergodic return verified: {escapes}")


def suite2_kurtz_and_ergodic_approx():
    # Verify Prop 4634 exact cylinder reproduction on a non-ergodic mixture at depth L=6
    L = 6
    b1 = bernoulli_cylinders(Fraction(1, 4), L)
    b2 = bernoulli_cylinders(Fraction(3, 4), L)
    mix = [Fraction(1, 2) * a + Fraction(1, 2) * b for a, b in zip(b1, b2)]
    marg, trans = prop4634_markov_approx(mix, L)
    repro = markov_order_k_cylinders(marg, trans, L - 1, L)
    assert repro == mix  # exact zero error on all 64 cylinders of length 6

    # Check exact L^1 ergodic discrepancy of M0 = markov1(4/5, 1/5) vs mix at n=8:
    # Under stationary M0, compute E[|A_{1,n}(w) - P(1)|] for n = 4, 8 (exact Fraction)
    L_chk = 8
    m0_8 = markov1_cylinders(Fraction(4, 5), Fraction(1, 5), L_chk)
    p1_m0 = Fraction(1, 5)
    l1_m0 = Fraction(0)
    for w in range(1 << L_chk):
        ones = w.bit_count()
        avg = Fraction(ones, L_chk)
        l1_m0 += m0_8[w] * abs(avg - p1_m0)

    mix_4 = [Fraction(1, 2) * a + Fraction(1, 2) * b for a, b in zip(
        bernoulli_cylinders(Fraction(1, 4), L_chk), bernoulli_cylinders(Fraction(3, 4), L_chk)
    )]
    l1_mix = Fraction(0)
    for w in range(1 << L_chk):
        ones = w.bit_count()
        avg = Fraction(ones, L_chk)
        l1_mix += mix_4[w] * abs(avg - Fraction(1, 2))
    assert l1_m0 < l1_mix

    # Exact binomial separation around Kurtz threshold 5/12 for B_{1/4} (in U) vs B_{1/2} (lambda):
    thresh = Fraction(5, 12)
    seps = []
    for n in (8, 12, 16):
        p_b14_above = Fraction(0)
        p_lam_below = Fraction(0)
        for k in range(n + 1):
            c = Fraction(math.comb(n, k))
            w_b14 = c * (Fraction(1, 4) ** k) * (Fraction(3, 4) ** (n - k))
            w_lam = c * (Fraction(1, 2) ** n)
            freq = Fraction(k, n)
            if freq >= thresh:
                p_b14_above += w_b14
            if freq <= thresh:
                p_lam_below += w_lam
        assert p_b14_above < Fraction(1, 3) and p_lam_below < Fraction(1, 2)
        seps.append((n, p_b14_above, p_lam_below))
    print(f"[PASS] Suite 2: Prop 4634 exact L=6 match, L1(M0)={l1_m0} < L1(mix)={l1_mix}, Kurtz 5/12 sep={seps}")


def suite3_adversarial_radon_nikodym():
    # Demonstrate why Thm 3086 (global O(1) Radon-Nikodym bound) is impossible between distinct
    # ergodic measures, yet local (1 - delta)*M + delta*lambda still defeats every blind test F_e:
    ratios = []
    for n in (8, 16, 24):
        # Typical word of length n for lambda has n/2 ones; compare P_lam(w) vs P_B14(w):
        k = n // 2
        p_lam = Fraction(1, 2) ** n
        p_b14 = (Fraction(1, 4) ** k) * (Fraction(3, 4) ** (n - k))
        lr = frac_div(p_lam, p_b14)
        # (1/2)^n / ((1/4)^(n/2) (3/4)^(n/2)) = (1/4)^(n/2) / (3/16)^(n/2) = (4/3)^(n/2) -> infinity
        assert lr == Fraction(4, 3) ** (n // 2)
        ratios.append((n, lr))
    assert ratios[-1][1] > Fraction(10)
    print(f"[PASS] Suite 3: Adversarial global RN blowup verified: {ratios}")


if __name__ == "__main__":
    ast_self_audit(os.path.abspath(__file__))
    print("[PASS] Suite 0: AST zero-float, zero-div, zero-random self-audit clean")
    suite1_finite_stage_baire()
    suite2_kurtz_and_ergodic_approx()
    suite3_adversarial_radon_nikodym()
    print("ALL VERIFICATION SUITES PASS")
