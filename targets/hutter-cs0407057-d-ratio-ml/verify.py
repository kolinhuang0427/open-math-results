#!/usr/bin/env python3
"""
Exact-arithmetic verification suite for targets/hutter-cs0407057-d-ratio-ml
(Hutter-Muchnik 2004/2007 Primary Q1: on-sequence conditional ratio M.L.
convergence D(omega_t | omega_{<t}) / mu(omega_t | omega_{<t}) -> 1).

Strictly pure Python stdlib exact int / Fraction / math.isqrt arithmetic:
- Zero float / complex literals or conversions
- Zero ast.Div ('/'), zero ast.Pow ('**'), zero pow() calls
- Zero randomness (100% deterministic)
"""

from fractions import Fraction
from itertools import product
from math import isqrt
import sys


# ---------------------------------------------------------------------------
# Exact rational & integer arithmetic helpers (no '/', no '**', no pow())
# ---------------------------------------------------------------------------

def fdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact division a / b for Fraction objects without using ast.Div."""
    if b == 0:
        raise ZeroDivisionError("Exact Fraction division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ipow(base: int, exp: int) -> int:
    """Exact integer exponentiation base^exp for exp >= 0 without '**' or pow()."""
    if exp < 0:
        raise ValueError("ipow requires non-negative exponent")
    result = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result *= b
        b *= b
        e >>= 1
    return result


def fpow(q: Fraction, exp: int) -> Fraction:
    """Exact Fraction exponentiation q^exp for exp >= 0 without '**' or pow()."""
    if exp < 0:
        raise ValueError("fpow requires non-negative exponent")
    return Fraction(ipow(q.numerator, exp), ipow(q.denominator, exp))


def sqrt_lo(q: Fraction, s: int) -> Fraction:
    """Exact dyadic lower bracket floor(2^s * sqrt(q)) / 2^s for q >= 0, s >= 0."""
    assert q >= 0 and s >= 0
    scale = ipow(2, s)
    scale2 = scale * scale
    # Want max m >= 0 with m^2 <= scale^2 * (num / den), i.e. m^2 <= (scale2 * num) // den.
    m = isqrt((scale2 * q.numerator) // q.denominator)
    assert q.denominator * m * m <= scale2 * q.numerator
    assert q.denominator * (m + 1) * (m + 1) > scale2 * q.numerator
    return Fraction(m, scale)


def sqrt_hi(q: Fraction, s: int) -> Fraction:
    """Exact dyadic upper bracket ceil(2^s * sqrt(q)) / 2^s for q >= 0, s >= 0."""
    assert q >= 0 and s >= 0
    scale = ipow(2, s)
    scale2 = scale * scale
    num = scale2 * q.numerator
    den = q.denominator
    m = isqrt(num // den)
    if den * m * m < num:
        m += 1
    assert den * m * m >= num
    assert m == 0 or den * (m - 1) * (m - 1) < num
    return Fraction(m, scale)


_LN2_CACHE: dict[int, tuple[Fraction, Fraction]] = {}


def _mercator_bounds(z: Fraction, n_terms: int) -> tuple[Fraction, Fraction]:
    """Exact bounds for ln((1+z)/(1-z)) = 2 * sum_{j=0}^{inf} z^{2j+1}/(2j+1), |z| <= 1/3."""
    partial = Fraction(0, 1)
    z2 = z * z
    zp = z
    for j in range(n_terms):
        partial += Fraction(2, 2 * j + 1) * zp
        zp *= z2
    az = abs(z)
    tail = fdiv(
        Fraction(2, 2 * n_terms + 1) * fpow(az, 2 * n_terms + 1),
        Fraction(1, 1) - z2,
    )
    if z >= 0:
        return (partial, partial + tail)
    return (partial - tail, partial)


def ln_bounds(q: Fraction, terms: int = 12) -> tuple[Fraction, Fraction]:
    """
    Exact rational (lower, upper) bounds for ln(q) for any rational q > 0.
    Reduces q = 2^k * r with r in [3/4, 3/2], so z = (r - 1)/(r + 1) satisfies
    |z| <= 1/5, then uses the exact Mercator series for ln(r) and cached ln(2).
    """
    assert q > 0
    if q == Fraction(1, 1):
        return (Fraction(0, 1), Fraction(0, 1))
    k = 0
    r = q
    low_thresh = Fraction(3, 4)
    high_thresh = Fraction(3, 2)
    while r > high_thresh:
        r = fdiv(r, Fraction(2, 1))
        k += 1
    while r < low_thresh:
        r = r * Fraction(2, 1)
        k -= 1
    assert low_thresh <= r <= high_thresh

    key = terms + 4
    if key not in _LN2_CACHE:
        _LN2_CACHE[key] = _mercator_bounds(Fraction(1, 3), key)
    ln2_lo, ln2_hi = _LN2_CACHE[key]

    z = fdiv(r - Fraction(1, 1), r + Fraction(1, 1))
    assert abs(z) <= Fraction(1, 5)
    lnr_lo, lnr_hi = _mercator_bounds(z, terms)

    if k >= 0:
        lo = Fraction(k, 1) * ln2_lo + lnr_lo
        hi = Fraction(k, 1) * ln2_hi + lnr_hi
    else:
        lo = Fraction(k, 1) * ln2_hi + lnr_lo
        hi = Fraction(k, 1) * ln2_lo + lnr_hi
    assert lo <= hi
    return (lo, hi)


def eps_weight(i: int) -> Fraction:
    """Hutter-Muchnik weight eps_i = i^{-6} * 2^{-i}."""
    assert i >= 1
    return Fraction(1, ipow(i, 6) * ipow(2, i))


# ---------------------------------------------------------------------------
# Finite-tree measure builders & enumeration schedules
# ---------------------------------------------------------------------------

def all_strings(alphabet: tuple[int, ...], max_len: int) -> list[tuple[int, ...]]:
    out: list[tuple[int, ...]] = [()]
    for n in range(1, max_len + 1):
        out.extend(product(alphabet, repeat=n))
    return out


def build_measure_from_conditionals(
    alphabet: tuple[int, ...],
    max_len: int,
    cond_fn,
) -> dict[tuple[int, ...], Fraction]:
    """Build exact probability measure dict on X^{<= max_len} from conditional law."""
    m: dict[tuple[int, ...], Fraction] = {(): Fraction(1, 1)}
    for n in range(max_len):
        for x in product(alphabet, repeat=n):
            probs = cond_fn(x)
            assert len(probs) == len(alphabet)
            assert sum(probs, Fraction(0, 1)) == Fraction(1, 1)
            for a, p in zip(alphabet, probs):
                assert p >= 0
                m[x + (a,)] = m[x] * p
    # Verify exact additivity at every internal node and sum=1 at every level.
    for n in range(max_len):
        for x in product(alphabet, repeat=n):
            assert sum((m[x + (a,)] for a in alphabet), Fraction(0, 1)) == m[x]
    for n in range(max_len + 1):
        assert sum((m[x] for x in product(alphabet, repeat=n)), Fraction(0, 1)) == Fraction(1, 1)
    return m


def build_lower_schedule(
    measure: dict[tuple[int, ...], Fraction],
    alphabet: tuple[int, ...],
    max_len: int,
    max_stage: int,
    delay_seed: int,
) -> list[dict[tuple[int, ...], Fraction]]:
    """
    Construct a deterministic, intentionally uneven rational lower-approximation
    schedule nu^s(x) nearrow nu(x) for s = 1..max_stage (0-indexed list where
    sched[s-1] is stage s). Simulates asynchronous Turing-machine enumeration.
    """
    sched: list[dict[tuple[int, ...], Fraction]] = []
    strings = all_strings(alphabet, max_len)
    for s in range(1, max_stage + 1):
        stage_map: dict[tuple[int, ...], Fraction] = {}
        for idx, x in enumerate(strings):
            val = measure[x]
            if val == 0:
                stage_map[x] = Fraction(0, 1)
            elif s == max_stage:
                stage_map[x] = val
            else:
                # Uneven delay depending on node index and seed, monotone in s.
                delay = (idx + delay_seed) % 3
                eff = s - delay
                if eff <= 0:
                    stage_map[x] = Fraction(0, 1)
                else:
                    # Strictly increasing fraction eff / (eff + 2) < 1 of true value.
                    stage_map[x] = val * Fraction(eff, eff + 2)
        sched.append(stage_map)
    return sched


def upper_bracket_from_lower(
    lower_map: dict[tuple[int, ...], Fraction],
    alphabet: tuple[int, ...],
    max_len: int,
) -> dict[tuple[int, ...], Fraction]:
    """Compute exact upper bracket overline{nu}^s(x) = 1 - sum_{y != x} underline{nu}^s(y)."""
    upper_map: dict[tuple[int, ...], Fraction] = {}
    for n in range(max_len + 1):
        level = list(product(alphabet, repeat=n))
        total_lower = sum((lower_map[y] for y in level), Fraction(0, 1))
        for x in level:
            # 1 - (total_lower - lower_map[x])
            upper_map[x] = Fraction(1, 1) - (total_lower - lower_map[x])
    return upper_map


# ---------------------------------------------------------------------------
# Test 1: Weights, telescoping harmonic tail, and Elias-gamma Kraft code
# ---------------------------------------------------------------------------

def test_weights_and_kraft() -> None:
    # 1a. Hutter-Muchnik weights: sum eps_i < 51/100 < 1, sum i(i+1)eps_i < 3/2.
    s_eps = Fraction(0, 1)
    s_dom = Fraction(0, 1)
    for i in range(1, 61):
        ei = eps_weight(i)
        s_eps += ei
        s_dom += Fraction(i * (i + 1), 1) * ei
    # Tail beyond i=60: sum_{i=61}^inf eps_i < 61^{-6} * 2^{-60},
    # sum_{i=61}^inf (i+1)/(i^5 2^i) < 2 * 61^{-4} * 2^{-60}.
    tail_eps = Fraction(1, ipow(61, 6) * ipow(2, 60))
    tail_dom = Fraction(2, ipow(61, 4) * ipow(2, 60))
    assert s_eps + tail_eps < Fraction(51, 100) < Fraction(1, 1)
    assert s_dom + tail_dom < Fraction(3, 2)

    # 1b. Telescoping inequality sum_{k=k0+1}^K k^{-2} < k0^{-1} - K^{-1} < k0^{-1}.
    for k0 in range(1, 21):
        acc = Fraction(0, 1)
        for K in range(k0 + 1, 61):
            acc += Fraction(1, K * K)
            assert acc < Fraction(1, k0) - Fraction(1, K)
            assert acc < Fraction(1, k0)

    # 1c. Elias gamma code: exact length, invertibility, prefix-freeness, Kraft sum.
    def elias_encode(m: int) -> str:
        assert m >= 1
        bits = bin(m)[2:]
        L = len(bits) - 1
        code = ("0" * L) + bits
        assert len(code) == 2 * L + 1
        return code

    def elias_decode(buf: str, pos: int = 0) -> tuple[int, int]:
        L = 0
        while buf[pos + L] == "0":
            L += 1
        val = int(buf[pos + L : pos + 2 * L + 1], 2)
        return (val, pos + 2 * L + 1)

    for m in range(1, 257):
        c = elias_encode(m)
        m2, end = elias_decode(c)
        assert m2 == m and end == len(c)

    # Exact Kraft sum for 1..2^L - 1 equals 1 - 2^{-L}.
    for L in range(1, 10):
        ksum = Fraction(0, 1)
        for m in range(1, ipow(2, L)):
            ksum += Fraction(1, ipow(2, len(elias_encode(m))))
        assert ksum == Fraction(1, 1) - Fraction(1, ipow(2, L))

    # Prefix-freeness of s(k0, k, S) = gamma(k0) gamma(k) vec_k(S) for 1 <= k0 < k <= 6.
    codes: list[str] = []
    kraft_triples = Fraction(0, 1)
    for k0 in range(1, 6):
        g0 = elias_encode(k0)
        for k in range(k0 + 1, 7):
            gk = elias_encode(k)
            for mask in range(ipow(2, k)):
                vec = format(mask, "0" + str(k) + "b")
                s_code = g0 + gk + vec
                # Verify unique decoding
                d0, p1 = elias_decode(s_code, 0)
                dk, p2 = elias_decode(s_code, p1)
                dvec = s_code[p2 : p2 + dk]
                assert d0 == k0 and dk == k and dvec == vec and p2 + dk == len(s_code)
                # Verify bound 2^{|s|} <= 4 * k0^2 * k^2 * 2^k
                assert ipow(2, len(s_code)) <= 4 * k0 * k0 * k * k * ipow(2, k)
                codes.append(s_code)
                kraft_triples += Fraction(1, ipow(2, len(s_code)))
    # Check pairwise prefix-free via sorted adjacency.
    codes.sort()
    for idx in range(len(codes) - 1):
        assert not codes[idx + 1].startswith(codes[idx])
    assert kraft_triples < Fraction(1, 1)

    # 1d. Rational upper bound ln(eps_{k0}^{-1}) = k0*ln(2) + 6*ln(k0) <= 7*k0.
    for k0 in range(1, 51):
        _, hi_val = ln_bounds(fdiv(Fraction(1, 1), eps_weight(k0)))
        assert hi_val < Fraction(7 * k0, 1)

    print("[OK] Test 1: Weights, telescoping tails, and Elias-gamma Kraft prefix code")


# ---------------------------------------------------------------------------
# Test 2: Lemma 1 bracketing & strict-semimeasure obstruction
# ---------------------------------------------------------------------------

def build_test_measures_binary(max_len: int) -> dict[str, dict[tuple[int, ...], Fraction]]:
    bin_alpha = (0, 1)

    # 1. Uniform Lebesgue measure
    m_unif = build_measure_from_conditionals(
        bin_alpha, max_len, lambda x: (Fraction(1, 2), Fraction(1, 2))
    )

    # 2. Rapidly decaying conditional probability measure: P(1 | x) = 1 / (len(x) + 2)^2
    def cond_decay(x: tuple[int, ...]) -> tuple[Fraction, Fraction]:
        t = len(x) + 1
        p1 = Fraction(1, (t + 1) * (t + 1))
        return (Fraction(1, 1) - p1, p1)

    m_decay = build_measure_from_conditionals(bin_alpha, max_len, cond_decay)

    # 3. Non-full-support measure: zeros out subtree starting with (0, 1) and (1, 1, 1)
    def cond_partial(x: tuple[int, ...]) -> tuple[Fraction, Fraction]:
        if x == (0,):
            return (Fraction(1, 1), Fraction(0, 1))
        if x == (1, 1):
            return (Fraction(1, 1), Fraction(0, 1))
        if len(x) % 2 == 0:
            return (Fraction(1, 3), Fraction(2, 3))
        return (Fraction(3, 5), Fraction(2, 5))

    m_partial = build_measure_from_conditionals(bin_alpha, max_len, cond_partial)

    # 4. Deterministic Dirac measure concentrated on 01010...
    def cond_dirac(x: tuple[int, ...]) -> tuple[Fraction, Fraction]:
        target = len(x) % 2
        if target == 0:
            return (Fraction(1, 1), Fraction(0, 1))
        return (Fraction(0, 1), Fraction(1, 1))

    m_dirac = build_measure_from_conditionals(bin_alpha, max_len, cond_dirac)

    # 5. Oscillating-ratio measure relative to uniform: flips bias 1/5 vs 4/5 by parity & bit
    def cond_osc(x: tuple[int, ...]) -> tuple[Fraction, Fraction]:
        if (len(x) + sum(x)) % 2 == 0:
            return (Fraction(1, 5), Fraction(4, 5))
        return (Fraction(4, 5), Fraction(1, 5))

    m_osc = build_measure_from_conditionals(bin_alpha, max_len, cond_osc)

    # 6. Sharp upcrossing measure relative to m_unif:
    # At depth 0 -> 1: splits (1/4, 3/4) (ratios 1/2 and 3/2)
    # At depth 1 -> 2: from 0 splits (3/4, 1/4) -> ratio at 00 is 3/4; from 1 splits (1/4, 3/4) -> 11 is 9/4
    def cond_sharp(x: tuple[int, ...]) -> tuple[Fraction, Fraction]:
        if len(x) == 0:
            return (Fraction(1, 4), Fraction(3, 4))
        if x[-1] == 0:
            return (Fraction(7, 8), Fraction(1, 8))
        return (Fraction(1, 8), Fraction(7, 8))

    m_sharp = build_measure_from_conditionals(bin_alpha, max_len, cond_sharp)

    return {
        "unif": m_unif,
        "decay": m_decay,
        "partial": m_partial,
        "dirac": m_dirac,
        "osc": m_osc,
        "sharp": m_sharp,
    }


def build_test_measures_ternary(max_len: int) -> dict[str, dict[tuple[int, ...], Fraction]]:
    tri_alpha = (0, 1, 2)

    m_unif3 = build_measure_from_conditionals(
        tri_alpha, max_len, lambda x: (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3))
    )

    def cond_skew3(x: tuple[int, ...]) -> tuple[Fraction, Fraction, Fraction]:
        t = len(x) + 1
        p2 = Fraction(1, (t + 2) * (t + 2))
        p1 = Fraction(1, t + 2)
        return (Fraction(1, 1) - p1 - p2, p1, p2)

    m_skew3 = build_measure_from_conditionals(tri_alpha, max_len, cond_skew3)

    def cond_zero3(x: tuple[int, ...]) -> tuple[Fraction, Fraction, Fraction]:
        if len(x) == 0:
            return (Fraction(1, 2), Fraction(1, 2), Fraction(0, 1))
        if x[0] == 0:
            return (Fraction(0, 1), Fraction(2, 5), Fraction(3, 5))
        return (Fraction(1, 4), Fraction(0, 1), Fraction(3, 4))

    m_zero3 = build_measure_from_conditionals(tri_alpha, max_len, cond_zero3)

    return {"unif3": m_unif3, "skew3": m_skew3, "zero3": m_zero3}


def test_lemma1_bracketing() -> None:
    max_len_bin = 5
    max_stage = 7
    bin_alpha = (0, 1)
    measures_bin = build_test_measures_binary(max_len_bin)

    for seed, (name, m) in enumerate(measures_bin.items()):
        sched = build_lower_schedule(m, bin_alpha, max_len_bin, max_stage, seed)
        uppers = [upper_bracket_from_lower(lo, bin_alpha, max_len_bin) for lo in sched]
        for x in all_strings(bin_alpha, max_len_bin):
            for s in range(max_stage):
                assert Fraction(0, 1) <= sched[s][x] <= m[x] <= uppers[s][x]
                if s + 1 < max_stage:
                    assert sched[s][x] <= sched[s + 1][x]
                    assert uppers[s + 1][x] <= uppers[s][x]
            # Exact convergence at final stage (even when m[x] == 0 or m[x] == 1!)
            assert sched[-1][x] == m[x] == uppers[-1][x]

    # Ternary alphabet check
    max_len_tri = 3
    tri_alpha = (0, 1, 2)
    measures_tri = build_test_measures_ternary(max_len_tri)
    for seed, (name, m) in enumerate(measures_tri.items()):
        sched = build_lower_schedule(m, tri_alpha, max_len_tri, max_stage, seed + 10)
        uppers = [upper_bracket_from_lower(lo, tri_alpha, max_len_tri) for lo in sched]
        for x in all_strings(tri_alpha, max_len_tri):
            for s in range(max_stage):
                assert Fraction(0, 1) <= sched[s][x] <= m[x] <= uppers[s][x]
                if s + 1 < max_stage:
                    assert sched[s][x] <= sched[s + 1][x]
                    assert uppers[s + 1][x] <= uppers[s][x]
            assert sched[-1][x] == m[x] == uppers[-1][x]

    # Remark 3.5 check: strict semimeasure (mass 5/8 < 1, imitating HM's nu)
    # has upper bracket strictly above nu(x) by exact defect 3/8 at every leaf!
    defect = Fraction(3, 8)
    semi_mass = Fraction(1, 1) - defect
    strict_semi = {x: semi_mass * v for x, v in measures_bin["unif"].items()}
    upper_semi = upper_bracket_from_lower(strict_semi, bin_alpha, max_len_bin)
    for x in all_strings(bin_alpha, max_len_bin):
        assert upper_semi[x] - strict_semi[x] == defect > 0

    print("[OK] Test 2: Lemma 1 uniform rational bracketing (binary, ternary, Dirac, zero-mass, & strict-semimeasure defect)")


# ---------------------------------------------------------------------------
# Test 3: Lemmas 2, 3, 4 (Stage-s Upcrossings, Doob Bound, Enumerable Semimeasure)
# ---------------------------------------------------------------------------

def run_upcrossing_analysis(
    mu: dict[tuple[int, ...], Fraction],
    nu: dict[tuple[int, ...], Fraction],
    mu_sched: list[dict[tuple[int, ...], Fraction]],
    nu_sched: list[dict[tuple[int, ...], Fraction]],
    alphabet: tuple[int, ...],
    max_len: int,
    a: Fraction,
    b: Fraction,
) -> None:
    assert Fraction(0, 1) < a < b
    assert len(mu_sched) >= max_len and len(nu_sched) >= max_len

    mu_uppers = [upper_bracket_from_lower(lo, alphabet, max_len) for lo in mu_sched]
    nu_uppers = [upper_bracket_from_lower(lo, alphabet, max_len) for lo in nu_sched]

    # Precompute Y(z) = nu(z)/mu(z) if mu(z) > 0 else 0
    Y: dict[tuple[int, ...], Fraction] = {}
    for z in all_strings(alphabet, max_len):
        Y[z] = fdiv(nu[z], mu[z]) if mu[z] > 0 else Fraction(0, 1)

    # Verify exact mu-supermartingale inequality at every internal node z
    for n in range(max_len):
        for z in product(alphabet, repeat=n):
            diff = sum((mu[z + (c,)] * (Y[z + (c,)] - Y[z]) for c in alphabet), Fraction(0, 1))
            assert diff <= Fraction(0, 1)

    # Track stopping times and U^s across s = 1..max_len
    prev_tau: dict[tuple[int, ...], list[int]] = {}
    prev_sigma: dict[tuple[int, ...], list[int]] = {}
    prev_U: dict[tuple[int, ...], int] = {}
    tilde_mu_levels: list[dict[tuple[int, ...], Fraction]] = []

    for s in range(1, max_len + 1):
        mu_lo = mu_sched[s - 1]
        mu_hi = mu_uppers[s - 1]
        nu_lo = nu_sched[s - 1]
        nu_hi = nu_uppers[s - 1]

        def A_s(z: tuple[int, ...]) -> bool:
            return nu_hi[z] < a * mu_lo[z]

        def B_s(z: tuple[int, ...]) -> bool:
            return nu_lo[z] > b * mu_hi[z]

        # Check Lemma 2(1): disjointness and monotonicity of A_s, B_s
        for z in all_strings(alphabet, s):
            assert not (A_s(z) and B_s(z))
            if s >= 2 and len(z) <= s - 1:
                mu_lo_prev = mu_sched[s - 2]
                mu_hi_prev = mu_uppers[s - 2]
                nu_lo_prev = nu_sched[s - 2]
                nu_hi_prev = nu_uppers[s - 2]
                if nu_hi_prev[z] < a * mu_lo_prev[z]:
                    assert A_s(z)
                if nu_lo_prev[z] > b * mu_hi_prev[z]:
                    assert B_s(z)

        cur_tau: dict[tuple[int, ...], list[int]] = {}
        cur_sigma: dict[tuple[int, ...], list[int]] = {}
        cur_U: dict[tuple[int, ...], int] = {}

        E_G = Fraction(0, 1)
        E_U = Fraction(0, 1)
        INF = s + 100

        for x in product(alphabet, repeat=s):
            # Method 1: recursive stopping times tau_j^s, sigma_j^s
            taus: list[int] = []
            sigmas: list[int] = []
            r_start = 0
            while True:
                t_found = INF
                for r in range(r_start, s + 1):
                    if A_s(x[:r]):
                        t_found = r
                        break
                if t_found == INF:
                    break
                taus.append(t_found)
                sig_found = INF
                for r in range(t_found + 1, s + 1):
                    if B_s(x[:r]):
                        sig_found = r
                        break
                if sig_found == INF:
                    break
                sigmas.append(sig_found)
                r_start = sig_found + 1

            # Method 2: 2-state automaton giving predictable C_t(x_{1:t-1})
            state = 0  # 0 = WAIT_A, 1 = WAIT_B
            auto_count = 0
            C_vals: list[int] = []
            for r in range(0, s + 1):
                if state == 0 and A_s(x[:r]):
                    state = 1
                elif state == 1 and B_s(x[:r]):
                    state = 0
                    auto_count += 1
                if r < s:
                    C_vals.append(state)  # C_{r+1}(x[:r])

            assert auto_count == len(sigmas)
            # Verify C_t agrees with indicator {exists j: tau_j < t <= sigma_j}
            for t in range(1, s + 1):
                in_cycle = False
                for j, tj in enumerate(taus):
                    sj = sigmas[j] if j < len(sigmas) else INF
                    if tj < t <= sj:
                        in_cycle = True
                        break
                assert C_vals[t - 1] == (1 if in_cycle else 0)

            cur_tau[x] = taus
            cur_sigma[x] = sigmas
            cur_U[x] = auto_count

            # Lemma 2(3): exact monotonicity vs stage s-1
            if s >= 2:
                xp = x[:-1]
                pt = prev_tau[xp]
                ps = prev_sigma[xp]
                for j in range(len(pt)):
                    assert j < len(taus) and taus[j] <= pt[j]
                for j in range(len(ps)):
                    assert j < len(sigmas) and sigmas[j] <= ps[j]
                assert auto_count >= prev_U[xp]

            # Lemma 3: exact betting gain G_s(x)
            G_x = Fraction(0, 1)
            for t in range(1, s + 1):
                if C_vals[t - 1] == 1:
                    G_x += Y[x[:t]] - Y[x[: t - 1]]
            if mu[x] > 0:
                assert G_x >= (b - a) * Fraction(auto_count, 1) - a
            E_G += mu[x] * G_x
            E_U += mu[x] * Fraction(auto_count, 1)

        assert E_G <= Fraction(0, 1)
        assert E_U <= fdiv(a, b - a)

        # Lemma 4: build tilde_mu_s(z) on X^{<= max_len}
        scale = fdiv(b - a, a)
        tmu_s: dict[tuple[int, ...], Fraction] = {}
        for z in all_strings(alphabet, max_len):
            if len(z) > s:
                tmu_s[z] = Fraction(0, 1)
            else:
                rem = s - len(z)
                tot = Fraction(0, 1)
                for y in product(alphabet, repeat=rem):
                    xy = z + y
                    tot += mu[xy] * Fraction(cur_U[xy], 1)
                tmu_s[z] = scale * tot
        assert tmu_s[()] <= Fraction(1, 1)
        # Exact additivity for |z| < s and zero children for |z| >= s
        for z in all_strings(alphabet, max_len - 1):
            child_sum = sum((tmu_s[z + (c,)] for c in alphabet), Fraction(0, 1))
            if len(z) < s:
                assert child_sum == tmu_s[z]
            else:
                assert child_sum == Fraction(0, 1) <= tmu_s[z]
        # Exact monotonicity tilde_mu_{s-1}(z) <= tilde_mu_s(z) everywhere
        if tilde_mu_levels:
            prev_tmu = tilde_mu_levels[-1]
            for z in all_strings(alphabet, max_len):
                assert prev_tmu[z] <= tmu_s[z]
        # Lower witness using underline{mu}^s is <= tilde_mu_s(z)
        for z in all_strings(alphabet, s):
            rem = s - len(z)
            w_tot = Fraction(0, 1)
            for y in product(alphabet, repeat=rem):
                xy = z + y
                w_tot += mu_lo[xy] * Fraction(cur_U[xy], 1)
            assert scale * w_tot <= tmu_s[z]

        tilde_mu_levels.append(tmu_s)
        prev_tau = cur_tau
        prev_sigma = cur_sigma
        prev_U = cur_U


def test_lemmas_2_3_4_upcrossings() -> None:
    max_len_bin = 5
    bin_alpha = (0, 1)
    measures_bin = build_test_measures_binary(max_len_bin)
    scheds_bin = {
        name: build_lower_schedule(m, bin_alpha, max_len_bin, max_len_bin, idx)
        for idx, (name, m) in enumerate(measures_bin.items())
    }

    # Test diverse pairs (mu, nu) including non-full-support, Dirac, skewed, oscillating
    # and diverse rational (a, b) including a < 1 < b, 1 < a < b (tau_1 = 0 edge case!), and a < b < 1.
    pairs = [
        ("unif", "osc"),
        ("unif", "sharp"),
        ("decay", "unif"),
        ("decay", "osc"),
        ("partial", "unif"),
        ("partial", "osc"),
        ("dirac", "unif"),
        ("dirac", "partial"),
        ("sharp", "partial"),
    ]
    intervals = [
        (Fraction(1, 2), Fraction(3, 2)),
        (Fraction(6, 5), Fraction(2, 1)),   # a > 1 => triggers tau_1^s = 0 at root!
        (Fraction(1, 4), Fraction(3, 4)),   # b < 1
        (Fraction(3, 4), Fraction(5, 4)),
    ]
    for m_name, n_name in pairs:
        for a, b in intervals:
            run_upcrossing_analysis(
                measures_bin[m_name],
                measures_bin[n_name],
                scheds_bin[m_name],
                scheds_bin[n_name],
                bin_alpha,
                max_len_bin,
                a,
                b,
            )

    # Also test exact sharp supermartingale case on ternary alphabet (with zero-mass branches)
    max_len_tri = 3
    tri_alpha = (0, 1, 2)
    measures_tri = build_test_measures_ternary(max_len_tri)
    scheds_tri = {
        name: build_lower_schedule(m, tri_alpha, max_len_tri, max_len_tri, idx + 3)
        for idx, (name, m) in enumerate(measures_tri.items())
    }
    for m_name in ("unif3", "skew3", "zero3"):
        for n_name in ("unif3", "skew3", "zero3"):
            for a, b in ((Fraction(2, 3), Fraction(4, 3)), (Fraction(11, 10), Fraction(9, 5))):
                run_upcrossing_analysis(
                    measures_tri[m_name],
                    measures_tri[n_name],
                    scheds_tri[m_name],
                    scheds_tri[n_name],
                    tri_alpha,
                    max_len_tri,
                    a,
                    b,
                )

    print("[OK] Test 3: Lemmas 2-4 exact upcrossing monotonicity, Doob supermartingale bound, and enumerable semimeasure tilde_mu")


# ---------------------------------------------------------------------------
# Test 4: Lemma 5 (KL-Hellinger-Ratio Expectation Inequality)
# ---------------------------------------------------------------------------

def verify_kl_hellinger_ratio(
    rho: dict[tuple[int, ...], Fraction],
    sigma: dict[tuple[int, ...], Fraction],
    w: Fraction,
    alphabet: tuple[int, ...],
    N: int,
) -> None:
    assert Fraction(0, 1) < w <= Fraction(1, 1)
    # Verify dominance sigma(x) >= w * rho(x) everywhere
    for x in all_strings(alphabet, N):
        assert sigma[x] >= w * rho[x]

    # Exact rational bounds for:
    # (1) R_sum = sum_{t=1}^N E_rho[ 1_{rho>0} (sqrt(sigma_t/rho_t) - 1)^2 ]
    # (2) H_sum = sum_{t=1}^N E_rho[ h_t(sigma, rho) ]
    # (3) KL_chain = sum_{t=1}^N E_rho[ D_KL(rho(.|x_{<t}) || sigma(.|x_{<t})) ]
    # (4) KL_leaf = sum_{x in X^N : rho(x)>0} rho(x) ln(rho(x)/sigma(x))
    # (5) ln(1/w)
    prec = 40
    R_lo = Fraction(0, 1)
    R_hi = Fraction(0, 1)
    H_lo = Fraction(0, 1)
    H_hi = Fraction(0, 1)
    KL_chain_lo = Fraction(0, 1)
    KL_chain_hi = Fraction(0, 1)
    same_law = True

    for t in range(1, N + 1):
        for x_prev in product(alphabet, repeat=t - 1):
            if rho[x_prev] == 0:
                continue
            r_prev = rho[x_prev]
            s_prev = sigma[x_prev]
            assert s_prev > 0
            step_R_lo = Fraction(0, 1)
            step_R_hi = Fraction(0, 1)
            step_H_lo = Fraction(0, 1)
            step_H_hi = Fraction(0, 1)
            step_KL_lo = Fraction(0, 1)
            step_KL_hi = Fraction(0, 1)
            step_differs = False
            for a in alphabet:
                p_a = fdiv(rho[x_prev + (a,)], r_prev)
                q_a = fdiv(sigma[x_prev + (a,)], s_prev)
                if p_a != q_a:
                    step_differs = True
                    same_law = False
                # (sqrt(q_a) - sqrt(p_a))^2 = q_a + p_a - 2 sqrt(p_a q_a)
                prod_lo = sqrt_lo(p_a * q_a, prec)
                prod_hi = sqrt_hi(p_a * q_a, prec)
                term_lo = max(Fraction(0, 1), q_a + p_a - Fraction(2, 1) * prod_hi)
                term_hi = q_a + p_a - Fraction(2, 1) * prod_lo
                step_H_lo += term_lo
                step_H_hi += term_hi
                if p_a > 0:
                    assert q_a > 0
                    step_R_lo += term_lo
                    step_R_hi += term_hi
                    # Verify pointwise 2*(1 - sqrt(q_a/p_a)) <= ln(p_a/q_a)
                    u = fdiv(q_a, p_a)
                    u_inv = fdiv(p_a, q_a)
                    ln_lo, ln_hi = ln_bounds(u_inv, 14)
                    if u == Fraction(1, 1):
                        assert ln_lo == Fraction(0, 1) == ln_hi
                    else:
                        lhs_hi = Fraction(2, 1) * (Fraction(1, 1) - sqrt_lo(u, prec))
                        assert lhs_hi < ln_lo
                    step_KL_lo += p_a * ln_lo
                    step_KL_hi += p_a * ln_hi
            # Per-step chain check: R_step <= H_step <= KL_step (strict H < KL when p != q)
            assert step_R_lo <= step_H_lo and step_R_hi <= step_H_hi
            if step_differs:
                assert step_H_hi < step_KL_lo
            else:
                assert step_H_lo == Fraction(0, 1) and step_KL_lo == Fraction(0, 1) == step_KL_hi
            R_lo += r_prev * step_R_lo
            R_hi += r_prev * step_R_hi
            H_lo += r_prev * step_H_lo
            H_hi += r_prev * step_H_hi
            KL_chain_lo += r_prev * step_KL_lo
            KL_chain_hi += r_prev * step_KL_hi

    KL_leaf_lo = Fraction(0, 1)
    KL_leaf_hi = Fraction(0, 1)
    for x in product(alphabet, repeat=N):
        if rho[x] == 0:
            continue
        assert sigma[x] > 0
        ln_lo, ln_hi = ln_bounds(fdiv(rho[x], sigma[x]), 14)
        KL_leaf_lo += rho[x] * ln_lo
        KL_leaf_hi += rho[x] * ln_hi

    ln_winv_lo, ln_winv_hi = ln_bounds(fdiv(Fraction(1, 1), w), 14)

    # Exact telescoping agreement of KL intervals and non-overlapping chain R <= H <= KL <= ln(1/w)
    assert KL_chain_lo <= KL_leaf_hi and KL_leaf_lo <= KL_chain_hi
    assert R_lo <= H_lo and R_hi <= H_hi
    if same_law:
        assert KL_leaf_lo == Fraction(0, 1) == KL_leaf_hi
        assert Fraction(0, 1) <= ln_winv_lo
    else:
        assert H_hi < KL_leaf_lo
        assert KL_leaf_hi < ln_winv_lo


def test_lemma5_kl_hellinger() -> None:
    max_len_bin = 4
    bin_alpha = (0, 1)
    mb = build_test_measures_binary(max_len_bin)

    # Form mixtures sigma = (1 - lam)*rho + lam*other >= (1 - lam)*rho
    for r_name in ("unif", "decay", "partial", "dirac", "osc"):
        for o_name in ("unif", "osc", "sharp", "decay"):
            for lam in (Fraction(1, 2), Fraction(1, 10), Fraction(4, 5)):
                w = Fraction(1, 1) - lam
                rho = mb[r_name]
                other = mb[o_name]
                sigma = {x: w * rho[x] + lam * other[x] for x in rho}
                verify_kl_hellinger_ratio(rho, sigma, w, bin_alpha, max_len_bin)

    # Ternary alphabet including zero-mass measure rho = zero3
    max_len_tri = 3
    tri_alpha = (0, 1, 2)
    mt = build_test_measures_ternary(max_len_tri)
    for r_name in ("unif3", "skew3", "zero3"):
        for o_name in ("unif3", "skew3", "zero3"):
            w = Fraction(3, 7)
            lam = Fraction(4, 7)
            rho = mt[r_name]
            other = mt[o_name]
            sigma = {x: w * rho[x] + lam * other[x] for x in rho}
            verify_kl_hellinger_ratio(rho, sigma, w, tri_alpha, max_len_tri)

    print("[OK] Test 4: Lemma 5 exact KL-Hellinger-Ratio inequality and telescoping (binary & ternary, full & zero-mass)")


# ---------------------------------------------------------------------------
# Test 5: Lemma 6 (Exact delta_{k-1}(eps) Cancellation, Dyadic isqrt Grid, F_n^k, bar_mu)
# ---------------------------------------------------------------------------

def test_lemma6_dyadic_and_cancellation() -> None:
    # 5a. Exhaustive joint monotonicity check of sqrt_lo and sqrt_hi on dense rational grid.
    grid = [Fraction(num, den) for den in (1, 2, 3, 5, 7, 12) for num in range(0, 2 * den + 1)]
    grid = sorted(set(grid))
    for s in range(0, 6):
        for idx, q in enumerate(grid):
            lo_s = sqrt_lo(q, s)
            hi_s = sqrt_hi(q, s)
            assert lo_s * lo_s <= q <= hi_s * hi_s
            assert hi_s - lo_s <= Fraction(1, ipow(2, s))
            # Monotonicity in s
            assert lo_s <= sqrt_lo(q, s + 1)
            assert sqrt_hi(q, s + 1) <= hi_s
            # Monotonicity in q
            if idx + 1 < len(grid):
                q2 = grid[idx + 1]
                assert lo_s <= sqrt_lo(q2, s)
                assert lo_s <= sqrt_lo(q2, s + 1)
                assert sqrt_hi(q, s + 1) <= sqrt_hi(q2, s)

    # 5b. Finite Hutter-Muchnik mixture tower with exact weights eps_i = i^{-6} 2^{-i}
    # Index 1: omitted (non-measure, i not in J_K)
    # Index 2: partial (non-full-support mu = nu_{k0}, k0 = 2)
    # Index 3: dirac (k = 3)
    # Index 4: omitted (non-measure)
    # Index 5: unif (k = 5)
    # Index 6: decay (k = 6)
    # Index 7: osc (k = 7)
    max_len = 4
    bin_alpha = (0, 1)
    mb = build_test_measures_binary(max_len)
    indexed_measures: dict[int, dict[tuple[int, ...], Fraction]] = {
        2: mb["partial"],
        3: mb["dirac"],
        5: mb["unif"],
        6: mb["decay"],
        7: mb["osc"],
    }
    K_max = 7
    k0 = 2
    mu = indexed_measures[k0]
    O_idx = min(indexed_measures.keys())
    assert O_idx == 2

    # Build schedules for every i in J_K
    max_stage = max_len + 2
    lo_scheds = {
        i: build_lower_schedule(m, bin_alpha, max_len, max_stage, i)
        for i, m in indexed_measures.items()
    }
    hi_scheds = {
        i: [upper_bracket_from_lower(lo, bin_alpha, max_len) for lo in sched]
        for i, sched in lo_scheds.items()
    }

    # Build delta_m and hat_delta_m for m = k0..K_max
    deltas: dict[int, dict[tuple[int, ...], Fraction]] = {}
    hat_deltas: dict[int, dict[tuple[int, ...], Fraction]] = {}
    for m in range(k0, K_max + 1):
        dm: dict[tuple[int, ...], Fraction] = {}
        for x in all_strings(bin_alpha, max_len):
            dm[x] = sum(
                (eps_weight(i) * indexed_measures[i][x] for i in indexed_measures if i <= m),
                Fraction(0, 1),
            )
        deltas[m] = dm
        hat_deltas[m] = {x: fdiv(dm[x], dm[()]) for x in dm}

    # Verify exact cancellation inequality for every k = k0+1..K_max
    for k in range(k0 + 1, K_max + 1):
        d_prev_eps = deltas[k - 1][()]
        assert d_prev_eps < Fraction(1, 1)
        # Check (7) and (8) at every string x
        w_k = fdiv(d_prev_eps, d_prev_eps + eps_weight(k))
        for x in all_strings(bin_alpha, max_len):
            assert mu[x] <= fdiv(d_prev_eps, eps_weight(k0)) * hat_deltas[k - 1][x]
            assert hat_deltas[k][x] >= w_k * hat_deltas[k - 1][x]
        # Exact cancellation: (d_prev_eps / eps_{k0}) * ln(1 + eps_k / d_prev_eps) <= eps_k / eps_{k0}
        _, ln_hi = ln_bounds(Fraction(1, 1) + fdiv(eps_weight(k), d_prev_eps), 14)
        lhs_hi = fdiv(d_prev_eps, eps_weight(k0)) * ln_hi
        rhs = fdiv(eps_weight(k), eps_weight(k0))
        assert lhs_hi <= rhs
        # Also verify strictly tighter than HM's eps_O^{-1} bound when d_prev_eps < 1
        assert rhs < fdiv(eps_weight(k), eps_weight(O_idx) * eps_weight(k0))

    # Helper to test F_n and bar_mu_n for a pair (rho_dict, sig_dict) and brackets
    def check_F_and_barmu(
        rho_raw: dict[tuple[int, ...], Fraction],
        sig_raw: dict[tuple[int, ...], Fraction],
        rho_lo_s: list[dict[tuple[int, ...], Fraction]],
        rho_hi_s: list[dict[tuple[int, ...], Fraction]],
        sig_lo_s: list[dict[tuple[int, ...], Fraction]],
        sig_hi_s: list[dict[tuple[int, ...], Fraction]],
        eta_bound: Fraction,
    ) -> None:
        # Compute g_{t,s}(x_{1:t}) for t = 1..max_len, s = 1..max_stage
        g_vals: dict[tuple[int, tuple[int, ...]], Fraction] = {}
        for s in range(1, max_stage + 1):
            rlo, rhi = rho_lo_s[s - 1], rho_hi_s[s - 1]
            slo, shi = sig_lo_s[s - 1], sig_hi_s[s - 1]
            for t in range(1, max_len + 1):
                for x in product(bin_alpha, repeat=t):
                    xp = x[:-1]
                    if rlo[x] == 0 or slo[xp] == 0:
                        g = Fraction(0, 1)
                    else:
                        L_val = fdiv(slo[x] * rlo[xp], shi[xp] * rhi[x])
                        U_val = fdiv(shi[x] * rhi[xp], slo[xp] * rlo[x])
                        assert L_val <= U_val
                        a_part = max(Fraction(0, 1), sqrt_lo(L_val, s) - Fraction(1, 1))
                        b_part = max(Fraction(0, 1), Fraction(1, 1) - sqrt_hi(U_val, s))
                        assert a_part == 0 or b_part == 0
                        g = a_part * a_part + b_part * b_part
                    # Zero-mass safety
                    if rho_raw[x] == 0:
                        assert g == Fraction(0, 1)
                    else:
                        r_exact = fdiv(sig_raw[x] * rho_raw[xp], sig_raw[xp] * rho_raw[x])
                        sr_lo = sqrt_lo(r_exact, 30)
                        sr_hi = sqrt_hi(r_exact, 30)
                        err_hi = max(
                            (sr_lo - Fraction(1, 1)) * (sr_lo - Fraction(1, 1)),
                            (sr_hi - Fraction(1, 1)) * (sr_hi - Fraction(1, 1)),
                        )
                        assert g <= err_hi
                    # Monotonicity in s
                    if s >= 2:
                        assert g >= g_vals[(s - 1, x)]
                    g_vals[(s, x)] = g

        # Build F_n(x_{1:n}) and bar_mu_n(z) for n = 1..max_len
        prev_F: dict[tuple[int, ...], Fraction] = {(): Fraction(0, 1)}
        prev_barmu: dict[tuple[int, ...], Fraction] | None = None
        for n in range(1, max_len + 1):
            cur_F: dict[tuple[int, ...], Fraction] = {}
            E_mu_Fn = Fraction(0, 1)
            for x in product(bin_alpha, repeat=n):
                fnx = sum((g_vals[(n, x[:t])] for t in range(1, n + 1)), Fraction(0, 1))
                assert fnx >= prev_F[x[:-1]]
                cur_F[x] = fnx
                E_mu_Fn += mu[x] * fnx
            assert E_mu_Fn <= eta_bound

            # Build bar_mu_n on X^{<= max_len}
            barmu_n: dict[tuple[int, ...], Fraction] = {}
            inv_eta = fdiv(Fraction(1, 1), eta_bound)
            for z in all_strings(bin_alpha, max_len):
                if len(z) > n:
                    barmu_n[z] = Fraction(0, 1)
                else:
                    rem = n - len(z)
                    tot = Fraction(0, 1)
                    for y in product(bin_alpha, repeat=rem):
                        tot += mu[z + y] * cur_F[z + y]
                    barmu_n[z] = inv_eta * tot
            assert barmu_n[()] <= Fraction(1, 1)
            for z in all_strings(bin_alpha, max_len - 1):
                csum = sum((barmu_n[z + (c,)] for c in bin_alpha), Fraction(0, 1))
                if len(z) < n:
                    assert csum == barmu_n[z]
                else:
                    assert csum == Fraction(0, 1) <= barmu_n[z]
            if prev_barmu is not None:
                for z in all_strings(bin_alpha, max_len):
                    assert prev_barmu[z] <= barmu_n[z]
            prev_F = cur_F
            prev_barmu = barmu_n

    # Build delta_m lower/upper schedules
    delta_lo_scheds: dict[int, list[dict[tuple[int, ...], Fraction]]] = {}
    delta_hi_scheds: dict[int, list[dict[tuple[int, ...], Fraction]]] = {}
    for m in range(k0, K_max + 1):
        dlo_list: list[dict[tuple[int, ...], Fraction]] = []
        dhi_list: list[dict[tuple[int, ...], Fraction]] = []
        for s_idx in range(max_stage):
            dlo_map: dict[tuple[int, ...], Fraction] = {}
            dhi_map: dict[tuple[int, ...], Fraction] = {}
            for x in all_strings(bin_alpha, max_len):
                dlo_map[x] = sum(
                    (eps_weight(i) * lo_scheds[i][s_idx][x] for i in indexed_measures if i <= m),
                    Fraction(0, 1),
                )
                dhi_map[x] = sum(
                    (eps_weight(i) * hi_scheds[i][s_idx][x] for i in indexed_measures if i <= m),
                    Fraction(0, 1),
                )
            dlo_list.append(dlo_map)
            dhi_list.append(dhi_map)
        delta_lo_scheds[m] = dlo_list
        delta_hi_scheds[m] = dhi_list

    # Check F_n^0 (mu vs delta_{k0}) with eta_0 = 7 * k0
    check_F_and_barmu(
        mu,
        deltas[k0],
        lo_scheds[k0],
        hi_scheds[k0],
        delta_lo_scheds[k0],
        delta_hi_scheds[k0],
        Fraction(7 * k0, 1),
    )

    # Check F_n^k (delta_{k-1} vs delta_k) with eta_{k, k0} = eps_k / eps_{k0}
    for k in range(k0 + 1, K_max + 1):
        check_F_and_barmu(
            deltas[k - 1],
            deltas[k],
            delta_lo_scheds[k - 1],
            delta_hi_scheds[k - 1],
            delta_lo_scheds[k],
            delta_hi_scheds[k],
            fdiv(eps_weight(k), eps_weight(k0)),
        )

    print("[OK] Test 5: Lemma 6 exact delta_{k-1}(eps) cancellation, dyadic isqrt grid monotonicity, F_n^k, and bar_mu_n")


# ---------------------------------------------------------------------------
# Test 6: Theorem 2 Chaining Algebra (Weierstrass Products, Cauchy-Schwarz, eps/3)
# ---------------------------------------------------------------------------

def test_theorem2_chaining_algebra() -> None:
    # 6a. Exact Weierstrass product inequalities on signed rational vectors
    test_vectors = [
        [Fraction(1, 10), Fraction(-1, 20), Fraction(1, 25), Fraction(-1, 50)],
        [Fraction(-1, 5), Fraction(-1, 6), Fraction(-1, 7), Fraction(-1, 8)],
        [Fraction(1, 4), Fraction(1, 5), Fraction(1, 6)],
        [Fraction(-1, 3), Fraction(1, 3), Fraction(-1, 10), Fraction(1, 10)],
        [Fraction(0, 1), Fraction(-1, 100), Fraction(1, 100)],
        [Fraction(1, 2), Fraction(-1, 4), Fraction(1, 8), Fraction(-1, 16)],
    ]
    for u_vec in test_vectors:
        a_vec = [abs(u) for u in u_vec]
        S = sum(a_vec, Fraction(0, 1))
        assert S < Fraction(1, 1)
        prod_minus = Fraction(1, 1)
        prod_u = Fraction(1, 1)
        prod_plus = Fraction(1, 1)
        for u, a in zip(u_vec, a_vec):
            prod_minus *= Fraction(1, 1) - a
            prod_u *= Fraction(1, 1) + u
            prod_plus *= Fraction(1, 1) + a
        assert Fraction(1, 1) - S <= prod_minus <= prod_u <= prod_plus <= fdiv(Fraction(1, 1), Fraction(1, 1) - S)

    # 6b. Exact finite Cauchy-Schwarz chaining on an actual mixture tower
    max_len = 4
    bin_alpha = (0, 1)
    mb = build_test_measures_binary(max_len)
    indexed_measures = {2: mb["partial"], 3: mb["dirac"], 4: mb["unif"], 5: mb["decay"], 6: mb["osc"]}
    k0, K_max = 2, 6
    deltas = {}
    for m in range(k0, K_max + 1):
        deltas[m] = {
            x: sum(
                (eps_weight(i) * indexed_measures[i][x] for i in indexed_measures if i <= m),
                Fraction(0, 1),
            )
            for x in all_strings(bin_alpha, max_len)
        }
    # Along every path with mu(x) > 0, check telescoping product and Cauchy-Schwarz
    prec = 30
    mu = indexed_measures[k0]
    for x in product(bin_alpha, repeat=max_len):
        if mu[x] == 0:
            continue
        # u_{k, t} approximated tightly by [u_lo, u_hi]; verify telescoping and CS
        A_hi_sq_sum = Fraction(0, 1)
        S_k_hi = {k: Fraction(0, 1) for k in range(k0 + 1, K_max + 1)}
        for t in range(1, max_len + 1):
            xp = x[: t - 1]
            xt = x[:t]
            prod_lo = Fraction(1, 1)
            prod_hi = Fraction(1, 1)
            A_t_hi = Fraction(0, 1)
            for k in range(k0 + 1, K_max + 1):
                r_kt = fdiv(deltas[k][xt] * deltas[k - 1][xp], deltas[k][xp] * deltas[k - 1][xt])
                s_lo = sqrt_lo(r_kt, prec)
                s_hi = sqrt_hi(r_kt, prec)
                prod_lo *= s_lo
                prod_hi *= s_hi
                u_abs_hi = max(abs(s_lo - Fraction(1, 1)), abs(s_hi - Fraction(1, 1)))
                A_t_hi += u_abs_hi
                S_k_hi[k] += u_abs_hi * u_abs_hi
            # Exact telescoping sqrt(delta_K(x_t|x_{<t}) / delta_{k0}(x_t|x_{<t}))
            r_tot = fdiv(deltas[K_max][xt] * deltas[k0][xp], deltas[K_max][xp] * deltas[k0][xt])
            tot_lo = sqrt_lo(r_tot, prec)
            tot_hi = sqrt_hi(r_tot, prec)
            assert prod_lo <= tot_hi and tot_lo <= prod_hi
            if A_t_hi < Fraction(1, 1):
                assert Fraction(1, 1) - A_t_hi <= tot_hi
                assert tot_lo <= fdiv(Fraction(1, 1), Fraction(1, 1) - A_t_hi)
            A_hi_sq_sum += A_t_hi * A_t_hi
        inv_k2_sum = sum((Fraction(1, k * k) for k in range(k0 + 1, K_max + 1)), Fraction(0, 1))
        weighted_Sk = sum(
            (Fraction(k * k, 1) * S_k_hi[k] for k in range(k0 + 1, K_max + 1)),
            Fraction(0, 1),
        )
        assert inv_k2_sum < Fraction(1, k0)
        assert A_hi_sq_sum <= inv_k2_sum * weighted_Sk

    # 6c. Exact eps/3-threshold exceedance algebra for all rational eps in (0, 1]
    eps_grid = [Fraction(1, 1), Fraction(3, 4), Fraction(1, 2), Fraction(1, 3), Fraction(1, 10), Fraction(1, 100)]
    for eps in eps_grid:
        bound = fdiv(eps, Fraction(3, 1))
        # Test boundary values slightly below eps/3: delta0 in {-(1-1/m), +(1-1/m)}*eps/3, A = (1-1/m)*eps/3
        for m in (2, 5, 20, 100):
            factor = Fraction(m - 1, m)
            A = factor * bound
            assert A < Fraction(1, 3)
            r1_lo = Fraction(1, 1) - A
            r1_hi = fdiv(Fraction(1, 1), Fraction(1, 1) - A)
            assert r1_hi < Fraction(3, 2)
            assert max(abs(r1_lo - Fraction(1, 1)), abs(r1_hi - Fraction(1, 1))) < fdiv(eps, Fraction(2, 1))
            for sign in (-1, 1):
                r0 = Fraction(1, 1) + Fraction(sign, 1) * factor * bound
                for r1 in (r1_lo, Fraction(1, 1), r1_hi):
                    assert abs(r0 * r1 - Fraction(1, 1)) < eps

    print("[OK] Test 6: Theorem 2 Weierstrass product bounds, Cauchy-Schwarz chaining, and eps/3 exceedance algebra")


def main() -> int:
    test_weights_and_kraft()
    test_lemma1_bracketing()
    test_lemmas_2_3_4_upcrossings()
    test_lemma5_kl_hellinger()
    test_lemma6_dyadic_and_cancellation()
    test_theorem2_chaining_algebra()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
