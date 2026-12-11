"""Exact pure-stdlib verification of key lemmas and base cases in PROOF.md.

Uses only exact integer and Fraction arithmetic (zero float, complex, '/', '**', pow, random).
Run with: .venv/bin/python -B -W error -u verify.py
"""

from fractions import Fraction
from math import comb, isqrt


def int_pow(base: int, exp: int) -> int:
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction division without using the '/' (ast.Div) operator."""
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def check_lemma2_odd_to_even() -> None:
    """Verify MAJORITY_{2n+1}(Y, 1) == MAJORITY_{2n}(Y) for all Y in {0,1}^{2n}, n=1..5."""
    for n in range(1, 6):
        m = 2 * n
        for mask in range(1 << m):
            wt_y = mask.bit_count()
            maj_even = 1 if (2 * wt_y >= m) else 0
            wt_x = wt_y + 1
            maj_odd = 1 if (2 * wt_x >= m + 1) else 0
            assert maj_even == maj_odd, f"Lemma 2 failed at n={n}, mask={mask}"


def check_lemma4_truncated_variance() -> None:
    """Verify Claim (i) and (ii) of Lemma 4 for all integer 1 <= M0 <= 12, 0 <= a, b <= 35."""
    for m0 in range(1, 13):
        cap = 4 * m0 * m0
        for a in range(36):
            ga = min(a * a, cap)
            for b in range(36):
                gb = min(b * b, cap)
                gp = min((a + b) * (a + b), cap)
                d = a - b if a >= b else b - a
                gm = min(d * d, cap)
                assert gp + gm <= 2 * (ga + gb), f"Lemma 4(i) failed: m0={m0}, a={a}, b={b}"
                assert 0 <= gp - gm <= cap, f"Lemma 4(ii) failed: m0={m0}, a={a}, b={b}"


def check_lemma5_binomial_and_hard_dist() -> None:
    """Verify exact binomial inequalities and hard distribution nu in Lemma 5."""
    # (a) comb(2n, n)^2 * 4n >= 4^(2n) for n = 1..60
    for n in range(1, 61):
        c = comb(2 * n, n)
        lhs = c * c * (4 * n)
        rhs = 1 << (4 * n)
        assert lhs >= rhs, f"Lemma 5a failed at n={n}"

    # (b) n * comb(2n, n + k) >= (n - k^2) * comb(2n, n) for n = 1..50, k = 0..n
    for n in range(1, 51):
        c0 = comb(2 * n, n)
        for k in range(n + 1):
            ck = comb(2 * n, n + k)
            assert n * ck >= (n - k * k) * c0, f"Lemma 5b failed at n={n}, k={k}"

    # (c) Exact Fraction PMF g(x) = Pr[2 + 2*(U1 + ... + UK) = x] and distribution nu
    test_cases = [
        (3, 2, 12),
        (4, 3, 24),
        (5, 2, 20),
        (2, 1, 16),   # L = 2, 4*L^2 = 16 == N (tight boundary)
        (3, 1, 36),   # L = 3, 4*L^2 = 36 == N (tight boundary)
        (2, 2, 40),   # L = 3, 4*L^2 = 36 < 40 (interior)
        (3, 2, 100),  # L = 5, 4*L^2 = 100 == N (tight boundary)
    ]
    checked_z_bound = 0
    for b_param, k_param, n_bits in test_cases:
        dp = {2: Fraction(1, 1)}
        step_prob = Fraction(1, b_param)
        for _ in range(k_param):
            ndp: dict[int, Fraction] = {}
            for x, p in dp.items():
                for u in range(b_param):
                    nx = x + 2 * u
                    ndp[nx] = ndp.get(nx, Fraction(0, 1)) + p * step_prob
            dp = ndp
        ell = 1 + k_param * (b_param - 1)
        assert sum(dp.values(), Fraction(0, 1)) == Fraction(1, 1)
        assert min(dp.keys()) == 2 and max(dp.keys()) == 2 * ell
        for x, p in dp.items():
            assert x % 2 == 0 and p > 0
            assert dp[2 * ell + 2 - x] == p  # symmetry around ell + 1

        # Verify exact Z = E_unif[g(D(X))] and lower bound Z >= 1/(2*sqrt(2*N)) when 2*ell <= sqrt(N)
        total_inputs = 1 << n_bits
        z_pos = Fraction(0, 1)
        z_neg = Fraction(0, 1)
        for wt in range(n_bits + 1):
            disc = 2 * wt - n_bits
            cnt = comb(n_bits, wt)
            prob_layer = Fraction(cnt, total_inputs)
            if disc > 0:
                z_pos += dp.get(disc, Fraction(0, 1)) * prob_layer
            elif disc < 0:
                z_neg += dp.get(-disc, Fraction(0, 1)) * prob_layer
        assert z_pos == z_neg and z_pos > 0
        if 4 * ell * ell <= n_bits:
            # Z^2 >= 1 / (8 * N)
            assert z_pos * z_pos * (8 * n_bits) >= Fraction(1, 1)
            checked_z_bound += 1
    assert checked_z_bound == 4, f"Expected 4 Lemma 5 Z-bound checks, executed {checked_z_bound}"


def check_theorem1_explicit_constants() -> None:
    """Verify every exact integer/rational constant inequality in the proof of Theorem 1."""
    # 1. 2^2 > (3/2)^3 => 2^(2/3) > 3/2
    assert 4 * 8 > 27

    # 2. 225/4 > 56 and bootstrap N > 10^8 > 2^26
    assert 225 > 4 * 56
    c56_3 = 56 * 56 * 56
    assert c56_3 == 175616 and c56_3 > (1 << 17)
    assert c56_3 * 17 * 17 > (1 << 25)
    assert c56_3 * 25 * 25 > 100000000 and 100000000 > (1 << 26)

    # 3. (75/2)^3 > 200^2 => (75/2)^(3/2) > 200
    assert 75 * 75 * 75 > 8 * 200 * 200

    # 4. L + 1 < (49/10) M log2 N < 5 M log2 N
    assert Fraction(21, 10) * Fraction(7, 3) == Fraction(49, 10)
    assert Fraction(49, 10) < Fraction(5, 1)

    # 5. L / sqrt(N) < 1/2: 5*sqrt(8/37) < 3 (i.e. 200 < 9*37) and 3*(26^2 / 2^26)^(1/3) < 1/2
    assert 25 * 8 < 9 * 37
    assert (6 * 6 * 6) * (26 * 26) < (1 << 26)

    # 6. Term 1 constant: 160 / (125 * 3) = 32/75 < 43/100
    assert Fraction(160, 125 * 3) == Fraction(32, 75)
    assert Fraction(32, 75) + Fraction(1, 100) + Fraction(1, 100) < Fraction(1, 2)

    # 7. Terms 3 & 4 constant: 3 * 37^2 / 64 > 64, and 464^3 < 10^8
    assert 3 * 37 * 37 > 64 * 64
    assert 464 * 464 * 464 < 100000000


_B_SIGNED_CACHE: dict[tuple[tuple[int, ...], int], int] = {}
_F_STRONG_CMP_CACHE: dict[tuple[int, ...], int] = {}
_F_STRONG_XOR_CACHE: dict[tuple[int, tuple[int, ...]], int] = {}
_F_WEAK_XOR_CACHE: dict[tuple[int, tuple[int, ...]], int] = {}


def b_count_signed(w: tuple[int, ...], s0: int = 0) -> int:
    key = (w, s0)
    cached = _B_SIGNED_CACHE.get(key)
    if cached is not None:
        return cached
    dp = {s0: 1}
    for x in w:
        ndp: dict[int, int] = {}
        for k, v in dp.items():
            ndp[k + x] = ndp.get(k + x, 0) + v
            ndp[k - x] = ndp.get(k - x, 0) + v
        dp = ndp
    res = dp.get(0, 0)
    _B_SIGNED_CACHE[key] = res
    return res


def f_strong_cmp(w: tuple[int, ...]) -> int:
    cached = _F_STRONG_CMP_CACHE.get(w)
    if cached is not None:
        return cached
    b = b_count_signed(w, 0)
    if b == 0 or len(w) == 0:
        _F_STRONG_CMP_CACHE[w] = 0
        return 0
    best = -1
    k = len(w)
    seen: set[tuple[int, int]] = set()
    for i in range(k):
        for j in range(i + 1, k):
            pair = (w[i], w[j])
            if pair in seen:
                continue
            seen.add(pair)
            rest = w[:i] + w[i + 1 : j] + w[j + 1 :]
            wp = tuple(sorted(rest + (w[i] + w[j],)))
            diff = w[j] - w[i]
            if diff == 0:
                cost = b + f_strong_cmp(wp) + 2 * f_strong_cmp(rest)
            else:
                wm = tuple(sorted(rest + (diff,)))
                cost = b + f_strong_cmp(wp) + f_strong_cmp(wm)
            if best < 0 or cost < best:
                best = cost
    _F_STRONG_CMP_CACHE[w] = best
    return best


def f_strong_xor(s0: int, w: tuple[int, ...]) -> int:
    key = (s0, w)
    cached = _F_STRONG_XOR_CACHE.get(key)
    if cached is not None:
        return cached
    b = b_count_signed(w, s0)
    if b == 0 or (s0 == 0 and len(w) == 0):
        _F_STRONG_XOR_CACHE[key] = 0
        return 0
    best = -1
    k = len(w)
    seen_p: set[tuple[int, int]] = set()
    for i in range(k):
        for j in range(i + 1, k):
            pair = (w[i], w[j])
            if pair in seen_p:
                continue
            seen_p.add(pair)
            rest = w[:i] + w[i + 1 : j] + w[j + 1 :]
            wp = tuple(sorted(rest + (w[i] + w[j],)))
            diff = w[j] - w[i]
            if diff == 0:
                cost = b + f_strong_xor(s0, wp) + 2 * f_strong_xor(s0, rest)
            else:
                wm = tuple(sorted(rest + (diff,)))
                cost = b + f_strong_xor(s0, wp) + f_strong_xor(s0, wm)
            if best < 0 or cost < best:
                best = cost
    seen_s: set[int] = set()
    for i in range(k):
        wi = w[i]
        if wi in seen_s:
            continue
        seen_s.add(wi)
        rest = w[:i] + w[i + 1 :]
        cost = b + f_strong_xor(s0 + wi, rest) + f_strong_xor(s0 - wi, rest)
        if best < 0 or cost < best:
            best = cost
    _F_STRONG_XOR_CACHE[key] = best
    return best


def f_weak_xor(s0: int, w: tuple[int, ...]) -> int:
    key = (s0, w)
    cached = _F_WEAK_XOR_CACHE.get(key)
    if cached is not None:
        return cached
    b = b_count_signed(w, s0)
    if b == 0 or s0 >= sum(w):
        _F_WEAK_XOR_CACHE[key] = 0
        return 0
    best = -1
    k = len(w)
    seen_p: set[tuple[int, int]] = set()
    for i in range(k):
        for j in range(i + 1, k):
            pair = (w[i], w[j])
            if pair in seen_p:
                continue
            seen_p.add(pair)
            rest = w[:i] + w[i + 1 : j] + w[j + 1 :]
            wp = tuple(sorted(rest + (w[i] + w[j],)))
            diff = w[j] - w[i]
            if diff == 0:
                cost = b + f_weak_xor(s0, wp) + 2 * f_weak_xor(s0, rest)
            else:
                wm = tuple(sorted(rest + (diff,)))
                cost = b + f_weak_xor(s0, wp) + f_weak_xor(s0, wm)
            if best < 0 or cost < best:
                best = cost
    seen_s: set[int] = set()
    for i in range(k):
        wi = w[i]
        if wi in seen_s:
            continue
        seen_s.add(wi)
        rest = w[:i] + w[i + 1 :]
        cost = b + f_weak_xor(s0 + wi, rest) + f_weak_xor(s0 - wi, rest)
        if best < 0 or cost < best:
            best = cost
    _F_WEAK_XOR_CACHE[key] = best
    return best


def check_theorem4_and_prop5() -> None:
    """Verify exact Theorem 4 reductions and Proposition 5 E_OP exact match for even N <= 12."""
    # Exact oblivious-pairing expected cost as Fraction for even N <= 24
    e_op: dict[int, Fraction] = {0: Fraction(0, 1)}
    for n in range(2, 26, 2):
        half = n // 2
        tot = comb(n, half)
        exp_next = Fraction(0, 1)
        for m in range(half // 2 + 1):
            c = half - 2 * m
            cnt = comb(half, m) * comb(half - m, m) * (1 << c)
            exp_next += Fraction(cnt, tot) * e_op[2 * m]
        e_op[n] = Fraction(half, 1) + exp_next
        # Verify upper bound E_OP(N) <= 2N/3
        assert e_op[n] <= Fraction(2 * n, 3)

    # Verify F_strong_xor == F_strong_cmp == E_OP(N) * comb(N, N/2) for N = 2,4,6,8,10,12
    for n in range(2, 14, 2):
        w = (1,) * n
        b = comb(n, n // 2)
        fc = f_strong_cmp(w)
        fx = f_strong_xor(0, w)
        fw = f_weak_xor(0, w)
        assert fx == fc, f"Theorem 4 full-XOR vs pairwise failed at N={n}: {fx} vs {fc}"
        assert Fraction(fc, b) == e_op[n], f"Prop 5 E_OP mismatch at N={n}"
        # Verify Case 3 balanced-count identity: B(0, W) == B(w_i, W\{w_i}) + B(-w_i, W\{w_i})
        rest = w[1:]
        assert b_count_signed(w, 0) == b_count_signed(rest, w[0]) + b_count_signed(rest, -w[0])
        # Verify weak-to-strong gap <= log2(2^N / comb(N, N/2)):
        # i.e. 2^((fc - fw)/b) <= 2^N / b, checked via exact integer power:
        # b^b * 2^(fc - fw) <= 2^(N*b)
        gap = fc - fw
        assert gap >= 0
        assert int_pow(b, b) * (1 << gap) <= (1 << (n * b)), f"Theorem 4 KL bound failed at N={n}"

    # Verify Theorem 4 exact identity 2^(1[s0 != 0]) * F_strong_xor(s0, W) == F_strong_cmp(W_hat)
    for s0, w in [
        (1, (1, 1, 1)),
        (-1, (1, 1, 1)),
        (2, (1, 1, 2, 2)),
        (1, (1, 2, 2, 3)),
        (3, (1, 1, 2, 3)),
        (0, (1, 1, 2, 2, 2)),
    ]:
        w_hat = tuple(sorted(w + (abs(s0),))) if s0 != 0 else w
        factor = 2 if s0 != 0 else 1
        assert factor * b_count_signed(w, s0) == b_count_signed(w_hat, 0)
        assert factor * f_strong_xor(s0, w) == f_strong_cmp(w_hat)

    # Verify Proposition 5 base cases h(N) <= E_OP(N) for N = 2, 4, 6, 8:
    # h(N) = 2N/3 - (1/6)log2(N) - 1/3
    assert e_op[2] >= Fraction(4, 3) - Fraction(1, 6) - Fraction(1, 3)
    assert e_op[4] >= Fraction(8, 3) - Fraction(2, 6) - Fraction(1, 3)
    assert e_op[8] >= Fraction(16, 3) - Fraction(3, 6) - Fraction(1, 3)
    # For N=6: E_OP(6) = 18/5, h(6) = 11/3 - (1/6)log2(6), check 6*(11/3 - 18/5) = 2/5 < log2(6) (2^2 < 6^5)
    diff6 = Fraction(11, 3) - e_op[6]
    assert diff6 == Fraction(1, 15)
    assert int_pow(2, 6 * diff6.numerator) < int_pow(6, diff6.denominator)


def check_prop6_capacity_barrier() -> None:
    """Verify exact rational curvature phi''(1/3) = -27/(2 ln 2) and tail-sum capacity in Prop 6."""
    # 1. Exact rational function R(alpha) = 2*(1 - 2*alpha)^2 / (alpha*(1 - alpha))
    #    where phi'(alpha) = log2(R(alpha)) and (ln 2) * phi''(alpha) = R'(alpha) / R(alpha).
    def r_func(alpha: Fraction) -> Fraction:
        one_m_2a = Fraction(1, 1) - 2 * alpha
        return frac_div(2 * one_m_2a * one_m_2a, alpha * (Fraction(1, 1) - alpha))

    a0 = Fraction(1, 3)
    assert r_func(a0) == Fraction(1, 1)

    # Exact formula (ln 2) * phi''(alpha) = -4/(1 - 2*alpha) - 1/alpha + 1/(1 - alpha) at alpha = 1/3
    exact_curv_ln2 = (
        frac_div(Fraction(-4, 1), Fraction(1, 1) - 2 * a0)
        - frac_div(Fraction(1, 1), a0)
        + frac_div(Fraction(1, 1), Fraction(1, 1) - a0)
    )
    assert exact_curv_ln2 == Fraction(-27, 2)

    # Exact algebraic identity (R(1/3 + h) - 1)/h == (-27 + 81*h)/(2 + 3*h - 9*h^2) and finite differences
    for q in (100, 1000, 10000):
        h = Fraction(1, q)
        lhs = frac_div(r_func(a0 + h) - Fraction(1, 1), h)
        rhs = frac_div(Fraction(-27, 1) + 81 * h, Fraction(2, 1) + 3 * h - 9 * h * h)
        assert lhs == rhs
        sym_diff = frac_div(r_func(a0 + h) - r_func(a0 - h), 2 * h)
        # Exact symmetric difference is -54 / (4 - 45*h^2 + 81*h^4) = -27/2 - (1215/8)*h^2 + O(h^4)
        h2 = h * h
        assert sym_diff == frac_div(Fraction(-54, 1), Fraction(4, 1) - 45 * h2 + 81 * h2 * h2)
        assert abs(sym_diff - Fraction(-27, 2)) < Fraction(160, q * q)

    # Discrete consecutive ratio r_c = (a_{c+1}*2^{c+1}) / (a_c*2^c) finite difference at N = 3000, c = 1000
    n_fd = 3000
    c_fd = 1000
    r_c0 = Fraction(2 * (n_fd - 2 * c_fd) * (n_fd - 2 * c_fd - 1), (c_fd + 1) * (n_fd - c_fd))
    r_c1 = Fraction(
        2 * (n_fd - 2 * (c_fd + 1)) * (n_fd - 2 * (c_fd + 1) - 1),
        (c_fd + 2) * (n_fd - c_fd - 1),
    )
    assert abs(n_fd * (r_c1 - r_c0) - Fraction(-27, 2)) < Fraction(1, 10)

    # 2. Exact Fibonacci leaf-capacity total identities for even N = 2..60
    for n in range(2, 62, 2):
        total = sum(comb(n - c, c) << c for c in range(n // 2 + 1))
        assert 3 * total == (1 << (n + 1)) + 1
        total_no_k1 = sum(comb(n - 1 - c, c - 1) << c for c in range(1, n // 2 + 1))
        assert 3 * total_no_k1 == (1 << n) + 2

    # 3. Exact integer tail-sum dominance vs single-slice failure for c0 = 1/10 < sqrt(2 ln 2 / 27)
    #    Confirm 27 * c0^2 < 2 * ln(2) using exact lower bound ln(2) > 1/2 + 1/8 + 1/24 + 1/64 = 131/192
    ln2_lb = Fraction(1, 2) + Fraction(1, 8) + Fraction(1, 24) + Fraction(1, 64)
    assert ln2_lb == Fraction(131, 192)
    c0 = Fraction(1, 10)
    assert 27 * c0 * c0 < 2 * ln2_lb

    prev_single_ratio: Fraction | None = None
    prev_tail_ratio: Fraction | None = None
    for n in (200, 600, 1000, 1500):
        klog = n.bit_length() - 1
        shift = isqrt(n * klog) // 10
        c_star = (n + 2) // 3 + shift
        bal = comb(n, n // 2)
        single = comb(n - c_star, c_star) << c_star
        tail = sum(comb(n - c, c) << c for c in range(c_star, n // 2 + 1))
        tail_no_k1 = sum(comb(n - 1 - c, c - 1) << c for c in range(c_star, n // 2 + 1))
        assert single < bal, f"Single slice unexpectedly >= comb(N, N/2) at N={n}"
        assert tail > bal, f"Tail sum failed to exceed comb(N, N/2) at N={n}"
        assert tail_no_k1 > bal, f"No-k=1 tail sum failed to exceed comb(N, N/2) at N={n}"

        # Verify consecutive ratio monotonicity and exact geometric upper bound on the tail
        r_prev = Fraction(2 * (n - 2 * c_star) * (n - 2 * c_star - 1), (c_star + 1) * (n - c_star))
        assert r_prev < Fraction(1, 1)
        assert Fraction(tail, 1) * (Fraction(1, 1) - r_prev) <= Fraction(single, 1)
        for c in range(c_star + 1, n // 2):
            r_cur = Fraction(2 * (n - 2 * c) * (n - 2 * c - 1), (c + 1) * (n - c))
            assert r_cur < r_prev
            r_prev = r_cur

        single_ratio = Fraction(single, bal)
        tail_ratio = Fraction(tail, bal)
        if prev_single_ratio is not None and prev_tail_ratio is not None:
            assert single_ratio < prev_single_ratio
            assert tail_ratio > prev_tail_ratio
        prev_single_ratio = single_ratio
        prev_tail_ratio = tail_ratio


def check_prop7_z5_and_z7() -> None:
    """Exhaustively verify all finite base cases and small states for Proposition 7 in Z/5Z and Z/7Z."""
    # --- Z/5Z ---
    b5_cache: dict[tuple[int, int, int], int] = {}

    def b5(n1: int, n2: int, r: int = 0) -> int:
        key = (n1, n2, r)
        cached = b5_cache.get(key)
        if cached is not None:
            return cached
        if n1 == 0 and n2 == 0:
            res = 1 if r == 0 else 0
        elif n1 > 0:
            res = b5(n1 - 1, n2, (r + 1) % 5) + b5(n1 - 1, n2, (r - 1) % 5)
        else:
            res = b5(n1, n2 - 1, (r + 2) % 5) + b5(n1, n2 - 1, (r - 2) % 5)
        b5_cache[key] = res
        return res

    c5_cache: dict[tuple[int, int], int] = {}

    def c5_opt(n1: int, n2: int) -> int:
        key = (n1, n2)
        cached = c5_cache.get(key)
        if cached is not None:
            return cached
        if n1 + n2 <= 1 or b5(n1, n2) == 0:
            c5_cache[key] = 0
            return 0
        best = 0
        if n1 >= 2:
            v = 2 * b5(n1 - 2, n2) + c5_opt(n1 - 2, n2 + 1) + 2 * c5_opt(n1 - 2, n2)
            if v > best:
                best = v
        if n2 >= 2:
            v = 2 * b5(n1, n2 - 2) + c5_opt(n1 + 1, n2 - 2) + 2 * c5_opt(n1, n2 - 2)
            if v > best:
                best = v
        if n1 >= 1 and n2 >= 1:
            v = c5_opt(n1 - 1, n2) + c5_opt(n1, n2 - 1)
            if v > best:
                best = v
        c5_cache[key] = best
        return best

    def e5_move(n1: int, n2: int, u: int) -> int:
        if u == 1:
            assert n1 >= 2
            return 2 * b5(n1 - 2, n2) + c5_opt(n1 - 2, n2 + 1) + 2 * c5_opt(n1 - 2, n2)
        assert u == 2 and n2 >= 2
        return 2 * b5(n1, n2 - 2) + c5_opt(n1 + 1, n2 - 2) + 2 * c5_opt(n1, n2 - 2)

    def u5_12(n1: int, n2: int) -> int:
        assert n1 >= 1 and n2 >= 1
        return c5_opt(n1 - 1, n2) + c5_opt(n1, n2 - 1)

    # Non-tautological check of the 3 base cases in Z/5Z: E_u(n) - U_12(n) >= 0 (exact values 0, 0, 4)
    expected_z5 = {(1, 2): 0, (2, 1): 0, (2, 2): 4}
    for (n1, n2), exp_val in expected_z5.items():
        un_move = u5_12(n1, n2)
        eq_moves: list[int] = []
        if n1 >= 2:
            eq_moves.append(e5_move(n1, n2, 1))
        if n2 >= 2:
            eq_moves.append(e5_move(n1, n2, 2))
        assert len(eq_moves) >= 1
        for eq_move in eq_moves:
            diff = eq_move - un_move
            assert diff == exp_val and diff >= 0, f"Z/5Z base case {(n1, n2)} failed: {diff}"
        if len(eq_moves) == 2:
            assert eq_moves[0] == eq_moves[1]

    # Verify all states n1 + n2 <= 12
    for s in range(2, 13):
        for n1 in range(s + 1):
            n2 = s - n1
            opt = c5_opt(n1, n2)
            un_val = u5_12(n1, n2) if (n1 >= 1 and n2 >= 1) else 0
            if n1 >= 2:
                e1 = e5_move(n1, n2, 1)
                assert e1 == opt and e1 >= un_val
            if n2 >= 2:
                e2 = e5_move(n1, n2, 2)
                assert e2 == opt and e2 >= un_val

    # --- Z/7Z ---
    b7_cache: dict[tuple[int, int, int, int], int] = {}

    def b7(n1: int, n2: int, n3: int, r: int = 0) -> int:
        key = (n1, n2, n3, r)
        cached = b7_cache.get(key)
        if cached is not None:
            return cached
        if n1 == 0 and n2 == 0 and n3 == 0:
            res = 1 if r == 0 else 0
        elif n1 > 0:
            res = b7(n1 - 1, n2, n3, (r + 1) % 7) + b7(n1 - 1, n2, n3, (r - 1) % 7)
        elif n2 > 0:
            res = b7(n1, n2 - 1, n3, (r + 2) % 7) + b7(n1, n2 - 1, n3, (r - 2) % 7)
        else:
            res = b7(n1, n2, n3 - 1, (r + 3) % 7) + b7(n1, n2, n3 - 1, (r - 3) % 7)
        b7_cache[key] = res
        return res

    c7_cache: dict[tuple[int, int, int], int] = {}

    def c7_opt(n1: int, n2: int, n3: int) -> int:
        key = (n1, n2, n3)
        cached = c7_cache.get(key)
        if cached is not None:
            return cached
        if n1 + n2 + n3 <= 1 or b7(n1, n2, n3) == 0:
            c7_cache[key] = 0
            return 0
        best = 0
        if n1 >= 2:
            v = 2 * b7(n1 - 2, n2, n3) + c7_opt(n1 - 2, n2 + 1, n3) + 2 * c7_opt(n1 - 2, n2, n3)
            if v > best:
                best = v
        if n2 >= 2:
            v = 2 * b7(n1, n2 - 2, n3) + c7_opt(n1, n2 - 2, n3 + 1) + 2 * c7_opt(n1, n2 - 2, n3)
            if v > best:
                best = v
        if n3 >= 2:
            v = 2 * b7(n1, n2, n3 - 2) + c7_opt(n1 + 1, n2, n3 - 2) + 2 * c7_opt(n1, n2, n3 - 2)
            if v > best:
                best = v
        if n1 >= 1 and n2 >= 1:
            v = c7_opt(n1 - 1, n2 - 1, n3 + 1) + c7_opt(n1, n2 - 1, n3)
            if v > best:
                best = v
        if n1 >= 1 and n3 >= 1:
            v = c7_opt(n1 - 1, n2, n3) + c7_opt(n1 - 1, n2 + 1, n3 - 1)
            if v > best:
                best = v
        if n2 >= 1 and n3 >= 1:
            v = c7_opt(n1, n2, n3 - 1) + c7_opt(n1 + 1, n2 - 1, n3 - 1)
            if v > best:
                best = v
        c7_cache[key] = best
        return best

    def e7_move(n1: int, n2: int, n3: int, u: int) -> int:
        if u == 1:
            assert n1 >= 2
            return 2 * b7(n1 - 2, n2, n3) + c7_opt(n1 - 2, n2 + 1, n3) + 2 * c7_opt(n1 - 2, n2, n3)
        if u == 2:
            assert n2 >= 2
            return 2 * b7(n1, n2 - 2, n3) + c7_opt(n1, n2 - 2, n3 + 1) + 2 * c7_opt(n1, n2 - 2, n3)
        assert u == 3 and n3 >= 2
        return 2 * b7(n1, n2, n3 - 2) + c7_opt(n1 + 1, n2, n3 - 2) + 2 * c7_opt(n1, n2, n3 - 2)

    def u7_12(n1: int, n2: int, n3: int) -> int:
        assert n1 >= 1 and n2 >= 1
        return c7_opt(n1 - 1, n2 - 1, n3 + 1) + c7_opt(n1, n2 - 1, n3)

    # Non-tautological check of the 6 base cases in Z/7Z with max(n1, n2) = 2, n3 in {0, 1}:
    # E_u(n) - U_12(n) == 0, 0, 0, 0, 4, 4 >= 0
    expected_z7 = {
        (1, 2, 0): 0,
        (2, 1, 0): 0,
        (1, 2, 1): 0,
        (2, 1, 1): 0,
        (2, 2, 0): 4,
        (2, 2, 1): 4,
    }
    for (n1, n2, n3), exp_val in expected_z7.items():
        un_move = u7_12(n1, n2, n3)
        eq_moves_7: list[int] = []
        if n1 >= 2:
            eq_moves_7.append(e7_move(n1, n2, n3, 1))
        if n2 >= 2:
            eq_moves_7.append(e7_move(n1, n2, n3, 2))
        assert len(eq_moves_7) >= 1
        for eq_move in eq_moves_7:
            diff = eq_move - un_move
            assert diff == exp_val and diff >= 0, f"Z/7Z base case {(n1, n2, n3)} failed: {diff}"
        if len(eq_moves_7) == 2:
            assert eq_moves_7[0] == eq_moves_7[1]

    # Verify all states n1 + n2 + n3 <= 10 (both equality with opt and dominance over all unequal pairs)
    for s in range(2, 11):
        for n1 in range(s + 1):
            for n2 in range(s - n1 + 1):
                n3 = s - n1 - n2
                opt = c7_opt(n1, n2, n3)
                un_vals: list[int] = []
                if n1 >= 1 and n2 >= 1:
                    un_vals.append(c7_opt(n1 - 1, n2 - 1, n3 + 1) + c7_opt(n1, n2 - 1, n3))
                if n1 >= 1 and n3 >= 1:
                    un_vals.append(c7_opt(n1 - 1, n2, n3) + c7_opt(n1 - 1, n2 + 1, n3 - 1))
                if n2 >= 1 and n3 >= 1:
                    un_vals.append(c7_opt(n1, n2, n3 - 1) + c7_opt(n1 + 1, n2 - 1, n3 - 1))
                max_un = max(un_vals) if un_vals else 0
                if n1 >= 2:
                    e1 = e7_move(n1, n2, n3, 1)
                    assert e1 == opt and e1 >= max_un
                if n2 >= 2:
                    e2 = e7_move(n1, n2, n3, 2)
                    assert e2 == opt and e2 >= max_un
                if n3 >= 2:
                    e3 = e7_move(n1, n2, n3, 3)
                    assert e3 == opt and e3 >= max_un


def main() -> None:
    check_lemma2_odd_to_even()
    check_lemma4_truncated_variance()
    check_lemma5_binomial_and_hard_dist()
    check_theorem1_explicit_constants()
    check_theorem4_and_prop5()
    check_prop6_capacity_barrier()
    check_prop7_z5_and_z7()
    print("PASS")


if __name__ == "__main__":
    main()
