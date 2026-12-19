"""Zero-float exact verification of Theorem 1 (PROOF.md) for
targets/hims-tr10-193-automatizable-correct-proof.

Uses ONLY exact integer arithmetic, fractions.Fraction, math.comb, and ast.
Contains zero floats, zero true-division operators (/), and zero randomness.
"""

import ast
import math
from fractions import Fraction
from pathlib import Path


def assert_ast_hygiene() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_imports = {"random", "numpy", "scipy"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad.append(f"ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(f"float constant {node.value!r} at line {node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    bad.append(f"forbidden import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in forbidden_imports:
                bad.append(f"forbidden from-import {node.module} at line {node.lineno}")
            if mod == "math" and any(a.name in {"exp", "log", "log2"} for a in node.names):
                bad.append(f"forbidden math float fn at line {node.lineno}")
    assert not bad, f"AST hygiene failed: {bad}"


def M(s: int) -> int:
    return 256 * s * s * s


def tau_pi(alpha_num: int, alpha_den: int, s: int) -> int:
    assert (256 * alpha_num) % alpha_den == 0
    return ((256 * alpha_num) // alpha_den) * s * s * s + 128 * s * s


def tau_a(alpha_num: int, alpha_den: int, s: int) -> int:
    assert (256 * alpha_num) % alpha_den == 0
    return ((256 * alpha_num) // alpha_den) * s * s * s + 256 * s * s


def smallest_pow2_ge(x: int) -> int:
    p = 1
    while p < x:
        p *= 2
    return p


def check_parameters_and_hoeffding_exponents() -> None:
    alphas = [Fraction(1, 8), Fraction(1, 4)]
    for alpha in alphas:
        an, ad = alpha.numerator, alpha.denominator
        for s in range(4, 201):
            m = M(s)
            tp = tau_pi(an, ad, s)
            ta = tau_a(an, ad, s)
            fp = Fraction(tp, m)
            fa = Fraction(ta, m)

            # Exact fraction identities
            assert fp == alpha + Fraction(1, 2 * s)
            assert fa == alpha + Fraction(1, s)
            assert 0 < tp < ta <= m

            # 1. Completeness (p >= 1/2)
            eps_comp = Fraction(1, 2) - fp
            assert eps_comp >= Fraction(1, 8)
            assert 2 * eps_comp * eps_comp * m >= 8 * s * s * s
            assert 8 * s * s * s >= 512

            # 2. Soundness (p <= alpha)
            eps_snd = fp - alpha
            assert eps_snd == Fraction(1, 2 * s)
            assert 2 * eps_snd * eps_snd * m == 128 * s
            assert 128 * s >= 512

            # 3. Claim A (p >= alpha + 5/(8s) => q(s) > 1/2)
            eps_a1 = (alpha + Fraction(5, 8 * s)) - fp
            assert eps_a1 == Fraction(1, 8 * s)
            assert 2 * eps_a1 * eps_a1 * m == 8 * s
            assert 8 * s >= 32

            # 4. Bad-proof acceptance (p < alpha + 5/(8s))
            eps_a2 = fa - (alpha + Fraction(5, 8 * s))
            assert eps_a2 == Fraction(3, 8 * s)
            assert 2 * eps_a2 * eps_a2 * m == 72 * s
            assert 72 * s >= 288

            # 5. Claim B (p <= alpha + 3/(8K) => q(K) < 1/2)
            eps_b1 = fp - (alpha + Fraction(3, 8 * s))
            assert eps_b1 == Fraction(1, 8 * s)
            assert 2 * eps_b1 * eps_b1 * m == 8 * s
            assert 8 * s >= 32

            # 6. Length bound at s* = smallest power of 2 >= 4K
            s_star = smallest_pow2_ge(4 * s)
            assert 4 * s <= s_star < 8 * s
            assert s_star >= 16
            assert (s_star & (s_star - 1)) == 0
            p_lb = alpha + Fraction(3, 8 * s)
            assert p_lb >= alpha + Fraction(3, 2 * s_star)
            fa_star = Fraction(tau_a(an, ad, s_star), M(s_star))
            eps_b2 = p_lb - fa_star
            assert eps_b2 >= Fraction(1, 2 * s_star)
            assert 2 * eps_b2 * eps_b2 * M(s_star) >= 128 * s_star
            assert 128 * s_star >= 2048

            # 7. All subsequent powers of 2 (s_j >= s*) also satisfy gap >= 1/(2 s_j)
            s_next = s_star * 2
            fa_next = Fraction(tau_a(an, ad, s_next), M(s_next))
            assert p_lb - fa_next >= Fraction(1, 2 * s_next)
            assert 2 * Fraction(1, 2 * s_next) ** 2 * M(s_next) == 128 * s_next


def check_elementary_exponential_bounds() -> None:
    # Since e = sum_{k>=0} 1/k! > 1 + 1 = 2, we have 2 * e^{-t} < 2^{1-t}.
    assert Fraction(1, 1 << 511) < Fraction(1, 8)
    assert Fraction(1, 1 << 511) < Fraction(1, 4)
    assert Fraction(1, 1 << 511) < Fraction(1, 2)
    assert Fraction(1, 1 << 31) < Fraction(1, 2)
    assert Fraction(1, 1 << 2047) < Fraction(1, 4)

    # Geometric sum bound for E_bad:
    # sum_{s>=4} 2 * e^{-72s} < sum_{s>=4} 2 * 2^{-72s} = 2 * 2^{-288} / (1 - 2^{-72})
    ratio = Fraction(1, 1 << 72)
    geom_sum = 2 * Fraction(1, 1 << 288) * Fraction(1, 1 - ratio)
    assert geom_sum < Fraction(4, 1 << 288)
    assert Fraction(4, 1 << 288) == Fraction(1, 1 << 286)
    assert geom_sum < Fraction(1, 4)

    # Total success probability lower bound: 1 - 1/4 - 1/4 = 1/2
    assert 1 - geom_sum - Fraction(1, 1 << 2047) > Fraction(1, 2)
    # Also note > 1/4 for TR10-193 Def 4.2
    assert Fraction(1, 2) > Fraction(1, 4)


def binom_tail_ge_exact(n: int, k_min: int, p: Fraction) -> Fraction:
    """Exact Pr[Binomial(n, p) >= k_min] using scaled integer recurrence.

    For p = a/b, compares numerator of sum_{k=k_min}^n C(n,k) a^k (b-a)^{n-k}
    against b^n, returning the exact Fraction.
    """
    a = p.numerator
    b = p.denominator
    c = b - a
    if k_min <= 0:
        return Fraction(1, 1)
    if k_min > n:
        return Fraction(0, 1)
    if a == 0:
        return Fraction(0, 1)
    if c == 0:
        return Fraction(1, 1)
    # Sum upper tail if k_min >= n // 2, else compute 1 - lower tail.
    if k_min * 2 >= n:
        total = 0
        term = math.comb(n, k_min) * pow(a, k_min) * pow(c, n - k_min)
        total += term
        for k in range(k_min, n):
            term = (term * (n - k) * a) // ((k + 1) * c)
            total += term
        return Fraction(total, pow(b, n))
    # Lower tail 0..k_min-1
    k_max = k_min - 1
    total = 0
    term = math.comb(n, k_max) * pow(a, k_max) * pow(c, n - k_max)
    total += term
    for k in range(k_max, 0, -1):
        term = (term * k * c) // ((n - k + 1) * a)
        total += term
    return Fraction(pow(b, n) - total, pow(b, n))


def check_exact_binomial_tails_s4() -> None:
    """Exact zero-float binomial tail check at the tightest boundary s = 4 (M = 16384)."""
    # Verify helper on small known case first.
    assert binom_tail_ge_exact(5, 3, Fraction(1, 2)) == Fraction(16, 32)
    assert binom_tail_ge_exact(4, 2, Fraction(1, 3)) == Fraction(33, 81)

    s = 4
    m = M(s)
    assert m == 16384
    for alpha in (Fraction(1, 8), Fraction(1, 4)):
        an, ad = alpha.numerator, alpha.denominator
        tp = tau_pi(an, ad, s)
        ta = tau_a(an, ad, s)

        # Completeness at p = 1/2: Pr[X >= tp] > 1/2
        p_comp = binom_tail_ge_exact(m, tp, Fraction(1, 2))
        assert 1 - p_comp < Fraction(1, 1 << 511)
        assert p_comp > Fraction(1, 2)

        # Soundness at p = alpha: Pr[X >= tp] < 1/8
        p_snd = binom_tail_ge_exact(m, tp, alpha)
        assert p_snd < Fraction(1, 1 << 511)
        assert p_snd < Fraction(1, 8)

        # Claim A boundary p = alpha + 5/32: Pr[X < tp] < 1/2 and Pr[X >= ta] < 1/2^287
        p_a = alpha + Fraction(5, 8 * s)
        q_a = binom_tail_ge_exact(m, tp, p_a)
        assert 1 - q_a < Fraction(1, 1 << 31)
        assert q_a > Fraction(1, 2)
        stop_a = binom_tail_ge_exact(m, ta, p_a)
        assert stop_a < Fraction(1, 1 << 287)

        # Claim B boundary p = alpha + 3/32: Pr[X >= tp] < 1/2
        p_b = alpha + Fraction(3, 8 * s)
        q_b = binom_tail_ge_exact(m, tp, p_b)
        assert q_b < Fraction(1, 1 << 31)
        assert q_b < Fraction(1, 2)

        # Tightest threshold case (p = alpha + 1/8 = tp/M): still accepted by A w.p. << 1/4!
        stop_mid = binom_tail_ge_exact(m, tp, alpha + Fraction(1, 2 * s))
        assert stop_mid > Fraction(1, 2)
        stop_mid_a = binom_tail_ge_exact(m, ta, alpha + Fraction(1, 2 * s))
        assert stop_mid_a < Fraction(1, 1 << 511)


def check_geometric_runtime_and_remarks() -> None:
    # Geometric sum bound sum_{j=2}^J (2^j)^a <= 2 * (2^J)^a for a=1..6, J=2..15.
    for a in range(1, 7):
        for big_j in range(2, 16):
            lhs = sum(pow(2, a * j) for j in range(2, big_j + 1))
            rhs = 2 * pow(2, a * big_j)
            assert lhs <= rhs
    # a = 0 case: J - 1 <= 2^J
    for big_j in range(2, 20):
        assert big_j - 1 <= pow(2, big_j)

    # Polynomial bound p(z) = 8z + 4 covers both x = epsilon (l_Pi=4, |w|=4) and |x|>=1, d>=1.
    assert 4 <= 8 * 0 + 4
    for d in (1, 2, 10):
        for lx in (1, 2, 10):
            for lpi in (4, 5, 100):
                assert 8 * lpi <= 8 * d * lx * lpi + 4

    # Black-box Reading B obstruction: 5 disjoint intervals each requiring >= 1/4.
    assert 5 * Fraction(1, 4) == Fraction(5, 4) > 1


def main() -> None:
    assert_ast_hygiene()
    print("[1/5] AST hygiene PASS (zero floats, zero ast.Div, zero random/exp)")

    check_parameters_and_hoeffding_exponents()
    print("[2/5] Parameters & Hoeffding exponents PASS (alpha=1/8,1/4; s=4..200)")

    check_elementary_exponential_bounds()
    print("[3/5] Elementary e>2 exponential & union bounds PASS")

    check_exact_binomial_tails_s4()
    print("[4/5] Exact binomial tails at s=4 (M=16384) PASS")

    check_geometric_runtime_and_remarks()
    print("[5/5] Geometric runtime, edge-case p(z), & 5-level obstruction PASS")

    print("ALL VERIFICATION SUITES PASSED")


if __name__ == "__main__":
    main()
