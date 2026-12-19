"""Zero-float pure-stdlib verifier for targets/tsaban-cs0207027-rnd3-fast-forward.

Checks:
  Suite 1: Exact rational Bernstein certificates on I_r = [r/16, (r+1)/16] (r=0..7)
           for h(u), -h'(u), g_A(u) (r=0..3), and g_B(u) (r=4..7).
  Suite 2: Exact rational checks of all numeric bounds in Lemma 2 and Theorem 1.
  Suite 3: Exhaustive check of Lemma 1 preimage counts m(s, a) and Lemma 2(2) sum
           for all N in 2..35, 0 <= s <= M, 1 <= a <= N - s.
  Suite 4: Exact monotone discretization inequalities for N in 2..40 and exact
           step inequality at N = 65536, K_0 = 23 across sampled states s.
  Suite 5: Exact full S_N enumeration (N = 2..7) confirming Pr_PFF[max > N/2]
           = sum_{m > N/2} 1/m, exact enumeration of without-replacement RND_3
           (N = 6, 7), and exact i.i.d. RND_3 DP vs h(0) = 67/100 (N = 60, 120, 200).
  Suite 6: Strict AST audit (zero floats, zero ast.Div, only stdlib integer/Fraction).
"""

from __future__ import annotations

import ast
import itertools
import sys
from fractions import Fraction


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def fpow(a: Fraction, k: int) -> Fraction:
    res = Fraction(1, 1)
    for _ in range(k):
        res = res * a
    return res


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(1, min(k, n - k) + 1):
        num *= n - i + 1
        den *= i
    return num // den


def poly_eval(p: list[Fraction], u: Fraction) -> Fraction:
    val = Fraction(0, 1)
    for k in range(len(p) - 1, -1, -1):
        val = val * u + p[k]
    return val


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    return [p[k] * k for k in range(1, len(p))]


def poly_antideriv_to_half(p: list[Fraction]) -> list[Fraction]:
    half = Fraction(1, 2)
    const = Fraction(0, 1)
    res = [Fraction(0, 1)]
    for k, c in enumerate(p):
        term = fdiv(c, Fraction(k + 1, 1))
        const = const + term * fpow(half, k + 1)
        res.append(-term)
    res[0] = const
    return res


def poly_scale_arg(p: list[Fraction], s: int) -> list[Fraction]:
    return [p[k] * fpow(Fraction(s, 1), k) for k in range(len(p))]


def poly_add(a: list[Fraction], b: list[Fraction], sign: int = 1) -> list[Fraction]:
    n = max(len(a), len(b))
    out: list[Fraction] = []
    for i in range(n):
        ai = a[i] if i < len(a) else Fraction(0, 1)
        bi = b[i] if i < len(b) else Fraction(0, 1)
        out.append(ai + sign * bi)
    return out


def to_bernstein(poly: list[Fraction], a: Fraction, b: Fraction) -> list[Fraction]:
    d = len(poly) - 1
    span = b - a
    pt = [Fraction(0, 1) for _ in range(d + 1)]
    for k, c in enumerate(poly):
        for j in range(k + 1):
            pt[j] = pt[j] + c * comb(k, j) * fpow(a, k - j) * fpow(span, j)
    betas: list[Fraction] = []
    for i in range(d + 1):
        val = Fraction(0, 1)
        for j in range(i + 1):
            val = val + pt[j] * Fraction(comb(i, j), comb(d, j))
        betas.append(val)
    return betas


def check_bernstein_identity(poly: list[Fraction], a: Fraction, b: Fraction, betas: list[Fraction]) -> None:
    d = len(poly) - 1
    span = b - a
    for m in range(d + 2):
        t = Fraction(m, d + 1)
        lhs = poly_eval(poly, a + span * t)
        rhs = Fraction(0, 1)
        for i, beta in enumerate(betas):
            rhs = rhs + beta * comb(d, i) * fpow(t, i) * fpow(Fraction(1, 1) - t, d - i)
        assert lhs == rhs, f"Bernstein identity mismatch at t={t}: {lhs} != {rhs}"


H_POLY = [
    Fraction(67, 100),
    Fraction(-22, 25),
    Fraction(-14, 5),
    Fraction(96, 25),
]
DELTA = Fraction(1, 1000)
W1_POLY = [Fraction(1, 2), Fraction(-1, 1)]
H_INT = poly_antideriv_to_half(H_POLY)


def suite1_bernstein() -> None:
    neg_dh = [-c for c in poly_deriv(H_POLY)]
    assert neg_dh == [Fraction(22, 25), Fraction(28, 5), Fraction(-288, 25)]
    g_a = poly_add(
        poly_add(H_POLY, [-DELTA]),
        poly_add(poly_add(W1_POLY, [2 * c for c in H_INT]), poly_scale_arg(H_INT, 2), -1),
        -1,
    )
    g_b = poly_add(
        poly_add(H_POLY, [-DELTA]),
        poly_add(W1_POLY, [2 * c for c in H_INT]),
        -1,
    )
    assert poly_eval(H_POLY, Fraction(0, 1)) == Fraction(67, 100)
    assert poly_eval(H_INT, Fraction(1, 2)) == Fraction(0, 1)
    assert poly_eval(H_POLY, Fraction(1, 2)) == Fraction(1, 100)
    # Check g_A(1/4) == g_B(1/4)
    assert poly_eval(g_a, Fraction(1, 4)) == poly_eval(g_b, Fraction(1, 4))

    for r in range(8):
        a = Fraction(r, 16)
        b = Fraction(r + 1, 16)
        for name, poly in [("h", H_POLY), ("-h'", neg_dh)]:
            betas = to_bernstein(poly, a, b)
            check_bernstein_identity(poly, a, b, betas)
            assert all(x >= 0 for x in betas), f"{name} negative on [{a},{b}]: {betas}"
        g_poly = g_a if r < 4 else g_b
        g_name = "g_A" if r < 4 else "g_B"
        betas_g = to_bernstein(g_poly, a, b)
        check_bernstein_identity(g_poly, a, b, betas_g)
        assert all(x >= 0 for x in betas_g), f"{g_name} negative on [{a},{b}]: {betas_g}"
    print("Suite 1 PASS: all Bernstein certificates non-negative on I_0..I_7")


def suite2_numeric_bounds() -> None:
    ln2_lb = Fraction(0, 1)
    for j in range(1, 12):
        ln2_lb = ln2_lb + Fraction(1, j * (1 << j))
    assert ln2_lb > Fraction(6931, 10000), f"ln2_lb={ln2_lb}"

    ln2_ub = 2 * (
        Fraction(1, 3)
        + Fraction(1, 81)
        + Fraction(1, 1215)
        + Fraction(1, 15309) * Fraction(9, 8)
    )
    assert ln2_ub < Fraction(7, 10), f"ln2_ub={ln2_ub}"

    n0 = 1 << 16
    assert n0 == 65536
    assert 32 * Fraction(6931, 10000) > 22
    assert 32 * Fraction(7, 10) < 23
    assert 16 * Fraction(6931, 10000) > 11
    assert Fraction(23 + 1, 1) < Fraction(n0, 1000)
    assert fdiv(Fraction(n0, 1), Fraction(2 * (n0 - 23), 1)) < Fraction(500, 999) + Fraction(1, 1000000)
    assert fdiv(Fraction(1000, 1), Fraction(2 * 999, 1)) == Fraction(500, 999)
    assert Fraction(500, 999) < Fraction(501, 1000)
    assert 501 ** 10 < 10 ** 27
    assert fpow(Fraction(501, 1000), 10) < Fraction(1, 1000)
    assert Fraction(6931, 10000) - Fraction(1, n0 + 1) > Fraction(693, 1000)
    assert Fraction(693, 1000) - Fraction(671, 1000) == Fraction(11, 500)
    assert Fraction(11, 500) > Fraction(1, 50)
    print("Suite 2 PASS: all Lemma 2 & Theorem 1 exact rational bounds verified")


def suite3_lemma1_preimages() -> None:
    checked = 0
    for n in range(2, 36):
        m_cap = (n + 1) // 2 - 1
        for s in range(m_cap + 1):
            counts = [0] * (n - s + 1)
            for x in range(n):
                a = (x % (n - s)) + 1
                counts[a] += 1
            for a in range(1, n - s + 1):
                expected = 2 if a <= s else 1
                assert counts[a] == expected, f"N={n},s={s},a={a}: {counts[a]}!={expected}"
                checked += 1
            low_sum = sum(counts[a] for a in range(1, m_cap - s + 1))
            assert low_sum == min(m_cap, 2 * (m_cap - s))
            assert low_sum <= m_cap
            assert 2 * m_cap < n
    print(f"Suite 3 PASS: Lemma 1 preimages & Lemma 2(2) sum verified ({checked} pairs)")


def suite4_discretization() -> None:
    for n in range(2, 41):
        m_cap = (n + 1) // 2 - 1
        half_floor = n // 2
        half_ceil = (n + 1) // 2
        assert m_cap + half_floor + 1 == n
        for s in range(m_cap + 1):
            u = Fraction(s, n)
            imm_exact = Fraction(half_ceil - s, n)
            assert imm_exact <= (Fraction(1, 2) - u) + Fraction(1, 2 * n)
            cont_sum = Fraction(0, 1)
            for t in range(s + 1, m_cap + 1):
                mult = 2 if t <= 2 * s else 1
                cont_sum = cont_sum + mult * poly_eval(H_POLY, Fraction(t, n))
            cont_sum = fdiv(cont_sum, Fraction(n, 1))
            cap2 = 2 * u if 2 * u < Fraction(1, 2) else Fraction(1, 2)
            cont_ub = 2 * poly_eval(H_INT, u) - poly_eval(H_INT, cap2)
            assert cont_sum <= cont_ub, f"N={n},s={s}: {cont_sum} > {cont_ub}"

    # Check exact step inequality at N = 65536, K_0 = 23 on sampled s
    n0 = 65536
    k0 = 23
    m0 = (n0 + 1) // 2 - 1
    scale = fdiv(Fraction(n0, 1), Fraction(n0 - k0, 1))
    samples = sorted(set([0, 1, 2, 10, 100, m0 - 2, m0 - 1, m0] + [r * 163 for r in range(1, m0 // 163 + 1)]))
    for s in samples:
        u = Fraction(s, n0)
        cap2 = 2 * u if 2 * u < Fraction(1, 2) else Fraction(1, 2)
        t_h = (Fraction(1, 2) - u) + 2 * poly_eval(H_INT, u) - poly_eval(H_INT, cap2)
        rhs = scale * (t_h + Fraction(1, 2 * n0))
        lhs = poly_eval(H_POLY, u)
        assert rhs <= lhs, f"Step fail at N={n0},s={s}"
    print(f"Suite 4 PASS: monotone discretization (N=2..40) & step bound (N=65536, {len(samples)} pts)")


def max_cycle_len(perm: tuple[int, ...]) -> int:
    n = len(perm)
    seen = [False] * n
    best = 0
    for i in range(n):
        if not seen[i]:
            cur = i
            length = 0
            while not seen[cur]:
                seen[cur] = True
                cur = perm[cur]
                length += 1
            if length > best:
                best = length
    return best


def suite5_exact_enum_and_dp() -> None:
    # Full S_N check for N = 2..7
    for n in range(2, 8):
        total = 0
        big = 0
        for perm in itertools.permutations(range(n)):
            total += 1
            if 2 * max_cycle_len(perm) > n:
                big += 1
        formula = Fraction(0, 1)
        for m in range(n // 2 + 1, n + 1):
            formula = formula + Fraction(1, m)
        assert Fraction(big, total) == formula, f"S_{n}: {Fraction(big, total)} != {formula}"

    # Exact brute-force without-replacement RND_3 (l = 4) vs Claim 1 bound for N = 6, 7
    for n in (6, 7):
        l_cap = 4
        m_cap = (n + 1) // 2 - 1
        k_max = l_cap - 1
        total = 0
        win = 0
        early = 0
        late = 0
        for xs in itertools.permutations(range(n), k_max):
            total += 1
            s = 0
            hit_win = False
            hit_early = False
            for k in range(k_max):
                if s == n:
                    break
                a = (xs[k] % (n - s)) + 1
                if 2 * a > n:
                    hit_win = True
                    if s <= m_cap:
                        hit_early = True
                s += a
            if s < n:
                a_last = n - s
                if 2 * a_last > n:
                    hit_win = True
            hit_late = s <= m_cap
            if hit_win:
                win += 1
                assert hit_early or hit_late
            if hit_early:
                early += 1
            if hit_late:
                late += 1
        assert win <= early + late
        assert Fraction(late, total) <= fpow(fdiv(Fraction(n, 1), Fraction(2 * (n - k_max), 1)), k_max)

    # Exact i.i.d. RND_3 DP for N = 60, 120, 200 (untruncated) vs h(0) = 67/100 and PFF
    for n in (60, 120, 200):
        m_cap = (n + 1) // 2 - 1
        dp = [Fraction(0, 1)] * (m_cap + 1)
        for s in range(m_cap, -1, -1):
            imm = Fraction((n + 1) // 2 - s, n)
            acc = imm
            for t in range(s + 1, m_cap + 1):
                mult = 2 if t <= 2 * s else 1
                acc = acc + Fraction(mult, n) * dp[t]
            # Move self-loop? t starts at s+1, strictly increasing, no self-loop!
            dp[s] = acc
        p_rnd3 = dp[0]
        assert p_rnd3 < Fraction(67, 100), f"N={n}: dp[0]={p_rnd3}"
        p_pff = Fraction(0, 1)
        for m in range(n // 2 + 1, n + 1):
            p_pff = p_pff + Fraction(1, m)
        assert p_pff - p_rnd3 > Fraction(1, 50), f"N={n}: diff={p_pff - p_rnd3}"
    print("Suite 5 PASS: S_N enum (N=2..7), RND_3 exact enum (N=6,7), & i.i.d. DP (N=60,120,200)")


def suite6_ast_check() -> None:
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    floats = []
    divs = []
    bad_imports = []
    allowed_imports = {"__future__", "ast", "itertools", "sys", "fractions"}
    float_name = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == float_name:
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == float_name:
            floats.append(node.lineno)
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad_imports.append(alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                bad_imports.append(node.module)
    assert not floats, f"Floats found: {floats}"
    assert not divs, f"ast.Div found: {divs}"
    assert not bad_imports, f"Disallowed imports: {bad_imports}"
    print(f"Suite 6 PASS: AST clean (floats={floats}, divs={divs}, bad_imports={bad_imports})")


def main() -> int:
    suite1_bernstein()
    suite2_numeric_bounds()
    suite3_lemma1_preimages()
    suite4_discretization()
    suite5_exact_enum_and_dp()
    suite6_ast_check()
    print("ALL SUITES PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
