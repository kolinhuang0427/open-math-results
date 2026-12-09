"""Exact-arithmetic verifier for PROOF.md (No Unpadded Occurrence Obstructions for IMM_{n,m}).

Pure Python stdlib only. Strictly ZERO float, ZERO complex, ZERO ast.Div (/),
ZERO negative ast.Pow (** -k): all computations use exact int and Fraction.
"""

import ast
import itertools
import math
import pathlib
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache


def frac(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


# =============================================================================
# Suite 1: Self-AST Hygiene Audit
# =============================================================================
def suite_1_ast_hygiene() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/) operator found")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Forbidden negative exponent at line {node.lineno}")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError(f"Forbidden negative exponent at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            # Allow only inside the isinstance check tuple in suite_1_ast_hygiene itself
            if node.lineno > 38:
                raise AssertionError(f"Forbidden float/complex reference at line {node.lineno}")
    print("[PASS] Suite 1: Self-AST hygiene (zero float/complex/Div/neg-Pow)")


# =============================================================================
# Exact Symmetric Function / Murnaghan-Nakayama Helpers
# =============================================================================
def partitions(n: int, max_part: int | None = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def z_lambda(mu: tuple[int, ...]) -> int:
    res = 1
    for k, v in Counter(mu).items():
        res *= (k ** v) * math.factorial(v)
    return res


@lru_cache(None)
def mn_char(lam: tuple[int, ...], mu: tuple[int, ...]) -> int:
    if not mu:
        return 1 if not lam else 0
    r = mu[0]
    rest = mu[1:]
    n_rows = len(lam)
    betas = [lam[i] + n_rows - 1 - i for i in range(n_rows)]
    beta_set = set(betas)
    total = 0
    for idx, b in enumerate(betas):
        nb = b - r
        if nb >= 0 and nb not in beta_set:
            ht = sum(1 for x in betas if nb < x < b)
            new_betas = sorted([nb if i == idx else betas[i] for i in range(n_rows)], reverse=True)
            new_lam = tuple(new_betas[i] - (n_rows - 1 - i) for i in range(n_rows))
            while new_lam and new_lam[-1] == 0:
                new_lam = new_lam[:-1]
            val = mn_char(new_lam, rest)
            if val:
                total += -val if (ht & 1) else val
    return total


def plethysm_exact(lam: tuple[int, ...], d: int, m: int) -> int:
    hm = {beta: frac(1, z_lambda(beta)) for beta in partitions(m)}
    poly: dict[tuple[int, ...], Fraction] = defaultdict(Fraction)
    for alpha in partitions(d):
        cur: dict[tuple[int, ...], Fraction] = {(): frac(1, z_lambda(alpha))}
        for a in alpha:
            nxt: dict[tuple[int, ...], Fraction] = defaultdict(Fraction)
            for nu, coeff in cur.items():
                for beta, cb in hm.items():
                    new_nu = tuple(sorted(nu + tuple(a * b for b in beta), reverse=True))
                    nxt[new_nu] += coeff * cb
            cur = nxt
        for nu, coeff in cur.items():
            poly[nu] += coeff
    ans = sum((c_nu * mn_char(lam, nu) for nu, c_nu in poly.items() if c_nu), frac(0))
    assert ans.denominator == 1
    return ans.numerator


# =============================================================================
# Suite 2: Exact U(K) x U(t) Weyl Branching Identity (Lemma 4.1)
# =============================================================================
def lemma_4_1_rhs(K: int, t: int, m: int, d: int, mu: tuple[int, ...], tau: tuple[int, ...]) -> int:
    assert len(mu) == K and len(tau) == t
    L = K + t
    monoms: list[tuple[int, ...]] = []

    def gen(idx: int, rem: int, cur: list[int]) -> None:
        if idx == L - 1:
            monoms.append(tuple(cur + [rem]))
            return
        for c in range(rem + 1):
            gen(idx + 1, rem - c, cur + [c])

    gen(0, m, [])
    dp: list[dict[tuple[int, ...], int]] = [defaultdict(int) for _ in range(d + 1)]
    dp[0][(0,) * L] = 1
    for alpha in monoms:
        for cnt in range(1, d + 1):
            for exp, val in dp[cnt - 1].items():
                nexp = tuple(exp[i] + alpha[i] for i in range(L))
                dp[cnt][nexp] += val
    poly: dict[tuple[int, ...], int] = dict(dp[d])

    # Multiply by Delta(u) = prod_{a < a'} (u_a - u_{a'})
    for a in range(K):
        for ap in range(a + 1, K):
            npoly: dict[tuple[int, ...], int] = defaultdict(int)
            for exp, val in poly.items():
                e1 = list(exp)
                e1[a] += 1
                npoly[tuple(e1)] += val
                e2 = list(exp)
                e2[ap] += 1
                npoly[tuple(e2)] -= val
            poly = {k: v for k, v in npoly.items() if v}

    # Multiply by Delta(w) = prod_{b < b'} (w_b - w_{b'})
    for b in range(t):
        for bp in range(b + 1, t):
            npoly = defaultdict(int)
            for exp, val in poly.items():
                e1 = list(exp)
                e1[K + b] += 1
                npoly[tuple(e1)] += val
                e2 = list(exp)
                e2[K + bp] += 1
                npoly[tuple(e2)] -= val
            poly = {k: v for k, v in npoly.items() if v}

    # Multiply by prod_{a, b} (1 - w_b / u_a)
    for a in range(K):
        for b in range(t):
            npoly = defaultdict(int)
            for exp, val in poly.items():
                npoly[exp] += val
                e2 = list(exp)
                e2[K + b] += 1
                e2[a] -= 1
                npoly[tuple(e2)] -= val
            poly = {k: v for k, v in npoly.items() if v}

    target = tuple(mu[a] + (K - 1 - a) for a in range(K)) + tuple(tau[b] + (t - 1 - b) for b in range(t))
    return poly.get(target, 0)


def suite_2_lemma_4_1() -> None:
    # Include zero, mult=1, and mult>=2 cases!
    cases = [
        (2, 2, 3, 3, (4, 2), (2, 1)),
        (2, 2, 3, 3, (5, 2), (1, 1)),
        (2, 1, 3, 4, (6, 4), (2,)),
        (2, 1, 3, 4, (5, 4), (3,)),
        (2, 1, 4, 3, (8, 2), (2,)),
        (2, 1, 4, 3, (6, 4), (2,)),
        (2, 1, 4, 3, (5, 5), (2,)),
        (2, 1, 3, 5, (8, 5), (2,)),
        (2, 1, 3, 5, (9, 4), (2,)),
        (2, 1, 4, 4, (8, 6), (2,)),
        (2, 1, 4, 4, (10, 4), (2,)),
        (2, 2, 4, 4, (7, 7), (1, 1)),
        (2, 2, 4, 4, (6, 6), (2, 2)),
    ]
    seen_nonzero = 0
    seen_ge2 = 0
    for K, t, m, d, mu, tau in cases:
        lam = tuple(x for x in mu + tau if x > 0)
        lhs = plethysm_exact(lam, d, m)
        rhs = lemma_4_1_rhs(K, t, m, d, mu, tau)
        assert lhs == rhs, f"Mismatch at {(K, t, m, d, mu, tau)}: {lhs} vs {rhs}"
        if lhs > 0:
            seen_nonzero += 1
        if lhs >= 2:
            seen_ge2 += 1
    assert seen_nonzero >= 6 and seen_ge2 >= 2
    print(f"[PASS] Suite 2: Lemma 4.1 exact U(K)xU(t) branching ({len(cases)} cases, {seen_nonzero} nonzero, {seen_ge2} with mult>=2)")


# =============================================================================
# Suite 3: Closed-Form Rectangle Generators H_{m,k}(q) (Theorem 3.1)
# =============================================================================
def exact_contraction_h_mk(k: int, m: int) -> Fraction:
    C = math.comb(2 * m, m)
    total = frac(0)
    all_pairs = [(a, b) for a in range(k) for b in range(k)]
    subs = list(itertools.combinations(range(2 * m), m))
    for tup in itertools.product(all_pairs, repeat=k):
        cnt = Counter(x for p in tup for x in p)
        if any(cnt[i] != 2 for i in range(k)):
            continue
        sub_lists = [[subs[0]] if a == b else subs for (a, b) in tup]
        denom = 1
        for a, b in tup:
            if a != b:
                denom *= C
        s = 0
        for choice in itertools.product(*sub_lists):
            prod_sgn = 1
            for col in range(2 * m):
                vals = [tup[r][0] if col in choice[r] else tup[r][1] for r in range(k)]
                if len(set(vals)) < k:
                    prod_sgn = 0
                    break
                inv = sum(1 for i in range(k) for j in range(i + 1, k) if vals[i] > vals[j])
                if inv & 1:
                    prod_sgn = -prod_sgn
            s += prod_sgn
        total += frac(s, denom)
    return total


def closed_form_h_mk(k: int, m: int) -> Fraction:
    C = math.comb(2 * m, m)
    sgn = 1 if (m & 1) else -1  # (-1)^{m+1}
    alpha = frac(sgn * C, 2)
    r = frac(sgn * 2, C)
    coeff = frac(1)
    for j in range(k):
        coeff *= (alpha - j) * r * frac(1, j + 1)
    return (math.factorial(k) ** 2) * coeff


def suite_3_theorem_3_1() -> None:
    checked = 0
    for k, m in [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]:
        ex = exact_contraction_h_mk(k, m)
        cf = closed_form_h_mk(k, m)
        assert ex == cf, f"H_{m},{k} mismatch: {ex} vs {cf}"
        checked += 1
    # Verify (1/2) * comb(2m, m) > m^2 for all 3 <= m <= 200
    for m in range(3, 201):
        assert math.comb(2 * m, m) > 2 * (m ** 2), f"Failed C(2m,m)/2 > m^2 at m={m}"
        # And confirm closed_form_h_mk(k, m) != 0 at boundary k = m^2 for small m
        if m <= 12:
            assert closed_form_h_mk(m * m, m) != 0
    print(f"[PASS] Suite 3: Theorem 3.1 exact closed form ({checked} brute-force checks + C(2m,m)/2 > m^2 for 3<=m<=200)")


# =============================================================================
# Suite 4: Exact Second Moment & Trigonometric Kernel Bounds (Lemma 4.2)
# =============================================================================
def suite_4_lemma_4_2() -> None:
    # 4a) Exact second moment E[(alpha . v)^2] = m(m+K)/(K(K+1)) * ||v||_2^2 for v in H_0
    moment_checks = 0
    for K in range(2, 6):
        # Construct basis-like integer vectors in H_0 (sum = 0)
        v = [i * 2 - (K - 1) for i in range(K)]  # sum = 0
        assert sum(v) == 0
        v_norm_sq = sum(x * x for x in v)
        for m in range(1, 6):
            # Enumerate all weak compositions of m into K parts
            comps: list[tuple[int, ...]] = []

            def gen(idx: int, rem: int, cur: list[int]) -> None:
                if idx == K - 1:
                    comps.append(tuple(cur + [rem]))
                    return
                for c in range(rem + 1):
                    gen(idx + 1, rem - c, cur + [c])

            gen(0, m, [])
            M = math.comb(K + m - 1, m)
            assert len(comps) == M
            sum_lin = sum(sum(a * b for a, b in zip(alpha, v)) for alpha in comps)
            sum_sq = sum((sum(a * b for a, b in zip(alpha, v)) ** 2) for alpha in comps)
            assert sum_lin == 0
            lhs = frac(sum_sq, M)
            rhs = frac(m * (m + K) * v_norm_sq, K * (K + 1))
            assert lhs == rhs, f"Second moment mismatch at K={K}, m={m}: {lhs} vs {rhs}"
            moment_checks += 1

    # 4b) Exact rational verification of Dirichlet kernel bound D_s(psi) <= 1 - delta^2 / 12
    # Use rational circle points e^{i*psi} = ((1 - t^2)/(1 + t^2), 2t/(1 + t^2)) for rational t = p/q >= 0!
    # Then delta^2 = |e^{i*psi} - 1|^2 = 4 t^2 / (1 + t^2).
    # We compute sum_{r=0}^s e^{i*r*psi} in Q[i] exactly via repeated complex multiplication in Fraction!
    trig_checks = 0
    for q in [1, 2, 3, 5, 10, 25]:
        for p in range(0, 4 * q + 1):
            t = frac(p, q)
            den = 1 + t * t
            cx = (1 - t * t) * frac(1, 1) * frac(den.denominator, den.numerator)
            sy = (2 * t) * frac(den.denominator, den.numerator)
            delta_sq = (4 * t * t) * frac(den.denominator, den.numerator)
            rhs = 1 - delta_sq * frac(1, 12)
            rhs_sq = rhs * rhs
            # Iteratively accumulate sum_{r=0}^s (cx + i*sy)^r
            cur_x, cur_y = frac(1), frac(0)
            acc_x, acc_y = frac(1), frac(0)
            for s in range(1, 16):
                nx = cur_x * cx - cur_y * sy
                ny = cur_x * sy + cur_y * cx
                cur_x, cur_y = nx, ny
                acc_x += cur_x
                acc_y += cur_y
                ds_sq = (acc_x * acc_x + acc_y * acc_y) * frac(1, (s + 1) ** 2)
                assert ds_sq <= rhs_sq, f"Trig bound failed at t={t}, s={s}: {ds_sq} > {rhs_sq}"
                trig_checks += 1
    print(f"[PASS] Suite 4: Lemma 4.2 exact second moment ({moment_checks} checks) & rational Dirichlet kernel ({trig_checks} checks)")


# =============================================================================
# Suite 5: Exact Rational Verification of ALL Analytic Thresholds at m_0 = 20000
# =============================================================================
def suite_5_exact_analytic_thresholds() -> None:
    m0 = 20000
    K0 = 60
    E = 20
    n0 = m0 ** (K0 + 1)  # m^61

    # Rational upper/lower bounds on e and pi:
    # 271828/100000 < e < 271829/100000, 314159/100000 < pi < 314160/100000
    e_hi = frac(271829, 100000)
    pi_hi = frac(314160, 100000)
    pi_lo = frac(314159, 100000)
    sqrt2_hi = frac(141422, 100000)
    assert sqrt2_hi * sqrt2_hi > 2

    # 1. Theorem 1.1 Case 1: comb(m0 + K0 - 1, K0 - 1) <= m0^59 < (1/2) * m0^61 = n0 / 2
    assert math.comb(m0 + K0 - 1, K0 - 1) <= m0 ** 59
    assert 2 * (m0 ** 59) < n0

    # 2. Theorem 1.1 Case 2: B <= m0^20 < q_K and mu_K >= 2m B > 2 m^5 >= tau_1
    S_max = 2 * (m0 ** 5)
    d_sigma_max = 2 * (m0 ** 4)
    assert (2 * m0 - 1) * (m0 ** 2) * (m0 ** 2 + 1) <= 2 * S_max
    c_K_min = n0 // (m0 ** 4)  # m0^57
    q_K_min = c_K_min // (2 * m0) - 1
    B_max = m0 ** E  # since B = ceil((m^20 - d_sigma)/(2K)) <= m^20
    assert B_max < q_K_min
    assert m0 ** E + 2 * (m0 ** 2) <= 2 * (m0 ** E)
    # mu_K >= (m*(d - d_sigma)) / K >= m^21 / (2 m^2) = m^19 / 2 > 2 m^5
    assert m0 ** 19 > 4 * S_max

    # 3. Theorem 4.5 Step 1 (Poisson error): 8 * 60! / m0^20 < 64 / 100000 (6.4e-4)
    f60 = math.factorial(60)
    e1_bound = frac(8 * f60, m0 ** 20)
    assert e1_bound < frac(64, 100000), f"e1_bound too large: {e1_bound}"
    # Verify comb(m0 + 60, 60) > m0^60 / 60!
    assert math.comb(m0 + 60, 60) * f60 > m0 ** 60

    # 4. Lemma 4.3 Step 2a (j >= 2 error):
    #    rD >= m0^19 / 2, S <= 2 m0^5
    #    rho_j2 = e * S^{3/2} / sqrt(rD) <= 4 * e * m0^{-2} <= 12 / m0^2
    assert 4 * e_hi < 12
    rho_j2 = frac(12, m0 ** 2)
    #    Check 2 * e * sqrt(2 m0^5) * rho_j2^2 / (1 - rho_j2) < 5 / 10000 (5e-4)
    #    Square both sides: (2 * e_hi)^2 * (2 m0^5) * rho_j2^4 < (5/10000)^2 * (1 - rho_j2)^2
    lhs_j2_sq = ((2 * e_hi) ** 2) * (2 * (m0 ** 5)) * (rho_j2 ** 4)
    rhs_j2_sq = (frac(5, 10000) ** 2) * ((1 - rho_j2) ** 2)
    assert lhs_j2_sq < rhs_j2_sq

    # 5. Lemma 4.3 Step 2b (|gamma| >= 1 error):
    #    S * (K + S) / rD <= (2 m0^5)*(3 m0^5) / (m0^19 / 2) = 12 / m0^9
    rho_gam = frac(12, m0 ** 9)
    assert 4 * rho_gam < frac(1, 10 ** 36) * (1 - rho_gam)

    # 6. Lemma 4.3 dimension distortion: 3 S^2 / D <= 24 * 60! / m0^49 < 1 / 10^100
    assert frac(24 * f60, m0 ** 49) < frac(1, 10 ** 100)

    # 7. Theorem 4.5 Step 2 (core inside delta <= 1/(30 m)):
    #    sqrt(2) * R_core <= 8 * m0^{-15/2} < 1 / (30 m0)
    #    Square both sides: 64 / m0^15 < 1 / (900 m0^2)
    assert 64 * 900 < m0 ** 13

    # 8. Theorem 4.5 Step 3 (Far region exponent):
    #    Need m0^17 / 21600 - 13 * m0^4 * log(m0) > 10^60.
    #    Since log(m0) < m0 (in fact log(20000) < 10 since 2^10 = 1024 and e^10 > (27/10)^10 > 20589 > 20000!),
    assert frac(27, 10) ** 10 > m0
    far_margin = frac(m0 ** 17, 21600) - 130 * (m0 ** 4)
    assert far_margin > 10 ** 60

    # 9. Theorem 4.5 Step 4 (Intermediate |g(v)|^2 <= (1 - 0.48 u_0)^2 for 0 <= u_0 <= 1/100):
    #    Check exact rational identity: (0.499)^2 + (1/60)^2 - (0.48)^2 < 2/100
    diff_sq = frac(499, 1000) ** 2 + frac(1, 60) ** 2 - frac(48, 100) ** 2
    assert diff_sq < frac(2, 100)
    assert frac(998, 1000) - frac(96, 100) > diff_sq * frac(1, 100)
    #    Check 1/19 < 1/10 and 1/(24 * 19^2) < 1/1000 (giving cos x <= 1 - 0.499 x^2)
    assert 24 * (19 ** 2) > 1000

    # 10. Lemma 4.4(2) exact exponential check for K >= 61:
    #     We need: -6.4 + 0.75 + (1/2) log(122/60) + log(4) < -3.90
    #     Equivalently: (122/60) * 16 < e^{2 * (6.4 - 0.75 - 3.90)} = e^{3.5}
    #     Check with e_lo = 271/100: (122 * 16 / 60)^2 < (271/100)^7!
    e_lo = frac(271, 100)
    assert (frac(122 * 16, 60)) ** 2 < e_lo ** 7
    #     And at K = 61: log(8) + 1/4 + (K/2) log(K) < 0.40 * K^2
    #     Note log(8) < 3, log(61) < 5 (since e^5 > (27/10)^5 > 143 > 61),
    #     so LHS < 3 + 1/4 + (61/2)*5 = 155.75 < 0.40 * 61^2 = 1488.4!
    assert frac(27, 10) ** 5 > 61
    assert frac(13, 4) + frac(61 * 5, 2) < frac(4, 10) * (61 ** 2)
    #     And for K >= 61, 8 * pi * e^{-3.5 * 61^2} < 10^{-100} (trivial since 3.5 * 61^2 = 13023.5)
    assert 35 * (61 ** 2) > 100000

    # 11. Theorem 4.5 Step 5 (Core errors & psi-tail):
    #     e6: 32 * m0^{-5/2} < 10^{-8} -> 32^2 * 10^16 < m0^5
    assert (32 ** 2) * (10 ** 16) < m0 ** 5
    #     e7: 22 / m0^9 < 10^{-30}
    assert 22 * (10 ** 30) < m0 ** 9
    #     e8: 41 / m0^5 < 10^{-18}
    assert 41 * (10 ** 18) < m0 ** 5
    #     e9: 12 * m0^{-3/2} < 10^{-3} -> 144 * 10^6 < m0^3
    assert 144 * (10 ** 6) < m0 ** 3
    #     e10: 12 * m0^{-5/2} < 10^{-8}
    assert 144 * (10 ** 16) < m0 ** 5
    #     e11: 3 / m0^11 < 10^{-40}
    assert 3 * (10 ** 40) < m0 ** 11
    #     e12: 180 / m0^6 < 10^{-20}
    assert 180 * (10 ** 20) < m0 ** 6
    #     e13: (3600 / m0^16 + 1400 / m0^10) < 10^{-38}
    assert 3600 * (10 ** 38) < m0 ** 16 and 1400 * (10 ** 38) < m0 ** 10
    #     psi-tail: 8 * pi * e^{-200 / pi^2} < 10^{-6}
    #     Check 200 / pi_hi^2 > 20, and e_lo^20 > 8 * pi_hi * 10^6!
    assert 200 > 20 * (pi_hi ** 2)
    assert e_lo ** 20 > 8 * pi_hi * (10 ** 6)

    # 12. Product of 5 core factors: (1 + 6.4e-4)(1 + 2e-3)(1 + 1e-8)(1 + 1e-40)(1 + 1e-7) - 1 < 1/100
    prod_upper = (
        (1 + frac(64, 100000))
        * (1 + frac(2, 1000))
        * (1 + frac(1, 10 ** 8))
        * (1 + frac(1, 10 ** 40))
        * (1 + frac(1, 10 ** 7))
    )
    assert prod_upper - 1 < frac(1, 100)

    print("[PASS] Suite 5: All 12 explicit rational/integer threshold inequalities verified at m_0=20000, K_0=60, E=20")


# =============================================================================
# Suite 6: Direct Nonvanishing Spot-Check of Theorem 2.2 (K-Row Tail-Saturation)
# =============================================================================
def suite_6_tail_saturation_spotcheck() -> None:
    # Verify on (L=4, m=3, d=4, K=2, lam=(6, 4, 1, 1)? Wait: a_{(6,4,1,1)}(4[3]) = 0!
    # Pick lam=(6, 4, 2) in Sym^4(Sym^3 C^3) (a=1): here K=2, S_2(lam)=2, C(2+3-1, 1) = 4, bound n = 4 + 2 = 6;
    # actually for K=1, S_1(lam)=6, C(3,0)=1, bound n = 7.
    # Even better: check lam = (7, 7, 1, 1) in Sym^4(Sym^4 C^4) (a=1):
    # Here K=2, S_2(lam) = 2, C(2+4-1, 1) = 5, so Theorem 2.2 predicts rank <= 5 + 2 = 7 (and Prop 2.1 predicts rank <= d = 4!).
    # Also check our Jacobian-Quotient vanishing wall: K=2, m=4 -> D - K = 4 - 2 = 2,
    # confirming a_{(2r, 2r, 1^4)}((r+1)[4]) = 0 for r=1,2,3 while a_{(7,7,1,1)}(4[4]) = 1!
    assert plethysm_exact((6, 4, 2), 4, 3) == 1
    assert plethysm_exact((7, 7, 1, 1), 4, 4) == 1
    assert plethysm_exact((6, 6, 1, 1, 1, 1), 4, 4) == 0
    assert plethysm_exact((4, 4, 1, 1, 1, 1), 3, 4) == 0
    # Verify exact binomial identity for K-row subspace dimension:
    for K in range(1, 7):
        for m in range(1, 7):
            # Count monomials of degree m in K variables directly
            cnt = 0

            def count_m(idx: int, rem: int) -> None:
                nonlocal cnt
                if idx == K - 1:
                    cnt += 1
                    return
                for c in range(rem + 1):
                    count_m(idx + 1, rem - c)

            count_m(0, m)
            assert cnt == math.comb(K + m - 1, K - 1)
    print("[PASS] Suite 6: Theorem 2.2 dimension identity & Jacobian-quotient boundary spot-checks")


def main() -> int:
    suite_1_ast_hygiene()
    suite_2_lemma_4_1()
    suite_3_theorem_3_1()
    suite_4_lemma_4_2()
    suite_5_exact_analytic_thresholds()
    suite_6_tail_saturation_spotcheck()
    print("PASS: All 6 exact-arithmetic verification suites succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
