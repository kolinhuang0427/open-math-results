#!/usr/bin/env python3
"""Independent from-scratch pure-Fraction exact verifier for bazzi-tr14-112-q3.7.

Written directly from Louay Bazzi (CJTCS 2015 Art. 2 / ECCC TR14-112, §3 Q3.7)
and PROOF.md WITHOUT reading the author's verify.py.

Uses ONLY exact Python ints and Fractions with certified interval enclosures
for ln / lg via artanh Taylor series (zero floats, zero Decimal, zero math.log/sqrt).
Run with:
    .venv/bin/python -B -W error -u targets/bazzi-tr14-112-q3.7/notes/check-r2-2-verify.py
"""

from fractions import Fraction
from math import comb
import random
import sys


def ln_iv(x: Fraction, terms: int = 35) -> tuple[Fraction, Fraction]:
    """Certified rational interval [lo, hi] containing ln(x) for exact Fraction x > 0."""
    assert x > 0
    if x == 1:
        return Fraction(0), Fraction(0)
    # Reduce x into [1/2, 2] using exact powers of 2 to ensure fast artanh convergence
    k2 = 0
    y = x
    while y > 2:
        y /= 2
        k2 += 1
    while y < Fraction(1, 2):
        y *= 2
        k2 -= 1
    if k2 != 0:
        ln2_lo, ln2_hi = _ln_raw_iv(Fraction(2), terms=terms)
        y_lo, y_hi = _ln_raw_iv(y, terms=terms)
        if k2 > 0:
            return y_lo + k2 * ln2_lo, y_hi + k2 * ln2_hi
        else:
            return y_lo + k2 * ln2_hi, y_hi + k2 * ln2_lo
    return _ln_raw_iv(y, terms=terms)


def _ln_raw_iv(y: Fraction, terms: int = 35) -> tuple[Fraction, Fraction]:
    """ln(y) = 2 * artanh(t) for t = (y-1)/(y+1); y in [1/2, 2] => |t| <= 1/3."""
    if y == 1:
        return Fraction(0), Fraction(0)
    neg = False
    if y < 1:
        y = Fraction(1, 1) / y
        neg = True
    # Now y > 1, so t in (0, 1/3] (or (0, 1) generally)
    t = (y - 1) / (y + 1)
    assert 0 < t < 1
    t2 = t * t
    p = t  # t^(2j+1)
    s = Fraction(0)
    for j in range(terms):
        s += p / (2 * j + 1)
        p *= t2
    # Remainder: 0 <= sum_{j>=terms} t^(2j+1)/(2j+1) <= t^(2*terms+1)/((2*terms+1)*(1-t^2))
    rem = p / ((2 * terms + 1) * (1 - t2))
    lo = 2 * s
    hi = 2 * (s + rem)
    if neg:
        return -hi, -lo
    return lo, hi


LN2_LO, LN2_HI = _ln_raw_iv(Fraction(2), terms=40)
assert Fraction(693, 1000) < LN2_LO < LN2_HI < Fraction(694, 1000)


def lg_iv(x: Fraction, terms: int = 35) -> tuple[Fraction, Fraction]:
    """Certified [lo, hi] containing log_2(x) for Fraction x > 0."""
    lo, hi = ln_iv(x, terms=terms)
    if lo >= 0:
        return lo / LN2_HI, hi / LN2_LO
    if hi <= 0:
        return lo / LN2_LO, hi / LN2_HI
    return lo / LN2_LO, hi / LN2_LO


def entropy_iv(probs: list[Fraction], terms: int = 35) -> tuple[Fraction, Fraction]:
    lo = Fraction(0)
    hi = Fraction(0)
    for p in probs:
        assert p >= 0
        if p == 0:
            continue
        lg_lo, lg_hi = lg_iv(p, terms=terms)
        # -p * lg(p): flips lo/hi
        lo += -p * lg_hi
        hi += -p * lg_lo
    return lo, hi


def h2_iv(p: Fraction, terms: int = 35) -> tuple[Fraction, Fraction]:
    assert 0 <= p <= 1
    return entropy_iv([p, 1 - p], terms=terms)


def kl2_iv(p: list[Fraction], q: list[Fraction], terms: int = 35) -> tuple[Fraction, Fraction]:
    assert len(p) == len(q)
    lo = Fraction(0)
    hi = Fraction(0)
    for pw, qw in zip(p, q):
        assert pw >= 0 and qw > 0
        if pw == 0:
            continue
        lg_lo, lg_hi = lg_iv(pw / qw, terms=terms)
        lo += pw * lg_lo
        hi += pw * lg_hi
    return lo, hi


def iv_sub(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return a[0] - b[1], a[1] - b[0]


def iv_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return a[0] + b[0], a[1] + b[1]


def iv_overlap(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> bool:
    return a[0] <= b[1] and b[0] <= a[1]


def bin_dist(k: int) -> list[Fraction]:
    denom = 1 << k
    return [Fraction(comb(k, w), denom) for w in range(k + 1)]


def weight_dist(nu: list[Fraction], k: int, u: int) -> list[Fraction]:
    """Weight distribution of sigma_u(nu): w -> sum_{|y|=w} nu[y ^ u]."""
    out = [Fraction(0)] * (k + 1)
    for y in range(1 << k):
        out[y.bit_count()] += nu[y ^ u]
    return out


def marginal_dist(mu: list[Fraction], n: int, subset_mask: int) -> tuple[list[Fraction], int]:
    bits = [i for i in range(n) if (subset_mask >> i) & 1]
    k = len(bits)
    nu = [Fraction(0)] * (1 << k)
    for x in range(1 << n):
        y = 0
        for pos, i in enumerate(bits):
            if (x >> i) & 1:
                y |= 1 << pos
        nu[y] += mu[x]
    return nu, k


def parity_bias(mu: list[Fraction], n: int, z_mask: int) -> Fraction:
    s = Fraction(0)
    for x in range(1 << n):
        sign = -1 if ((x & z_mask).bit_count() & 1) else 1
        s += sign * mu[x]
    return s


def make_test_distributions(k: int, rng: random.Random) -> list[tuple[str, list[Fraction]]]:
    N = 1 << k
    dists: list[tuple[str, list[Fraction]]] = []
    # 1. Uniform
    dists.append((f"U_{k}", [Fraction(1, N)] * N))
    # 2. Point mass at 0 and at 1^k (|delta| = 1 boundary)
    d0 = [Fraction(0)] * N
    d0[0] = Fraction(1)
    dists.append((f"delta0_{k}", d0))
    d1 = [Fraction(0)] * N
    d1[N - 1] = Fraction(1)
    dists.append((f"delta1_{k}", d1))
    # 3. Even-weight uniform (for k >= 2)
    if k >= 2:
        ev = [Fraction(2, N) if (x.bit_count() % 2 == 0) else Fraction(0) for x in range(N)]
        dists.append((f"even_{k}", ev))
    # 4. Biased product Bern(1/5)^k
    bp = []
    for x in range(N):
        wt = x.bit_count()
        bp.append(Fraction(1, 5) ** wt * Fraction(4, 5) ** (k - wt))
    dists.append((f"prod15_{k}", bp))
    # 5. Sparse 2-point support
    sp = [Fraction(0)] * N
    sp[0] = Fraction(2, 5)
    sp[N - 1] = Fraction(3, 5)
    dists.append((f"2pt_{k}", sp))
    # 6. Random rational distributions (including zeros)
    for t in range(3):
        ws = [0 if (rng.randrange(4) == 0) else rng.randint(1, 10) for _ in range(N)]
        if sum(ws) == 0:
            ws[0] = 1
        tot = sum(ws)
        dists.append((f"rand_{k}_{t}", [Fraction(w, tot) for w in ws]))
    return dists


def check_lemmas_1_and_2() -> None:
    rng = random.Random(20261212)
    checked = 0
    for k in (1, 2, 3, 4):
        bk = bin_dist(k)
        h_bk = entropy_iv(bk)
        for name, nu in make_test_distributions(k, rng):
            assert sum(nu) == 1
            delta = parity_bias(nu, k, (1 << k) - 1)
            psi_lo, psi_hi = iv_sub((Fraction(1), Fraction(1)), h2_iv((1 + abs(delta)) / 2))
            avg_p = [Fraction(0)] * (k + 1)
            sum_kl = (Fraction(0), Fraction(0))
            sum_h = (Fraction(0), Fraction(0))
            for u in range(1 << k):
                p = weight_dist(nu, k, u)
                assert sum(p) == 1
                for w in range(k + 1):
                    avg_p[w] += p[w]
                # Exact parity check: p(E) - p(O) == (-1)^|u| * delta
                pe = sum(p[w] for w in range(0, k + 1, 2))
                po = sum(p[w] for w in range(1, k + 1, 2))
                sign_u = -1 if (u.bit_count() & 1) else 1
                assert pe - po == sign_u * delta
                # Lemma 2 check: D2(p || bin_k) >= 1 - h2((1 + |delta|)/2)
                kl = kl2_iv(p, bk)
                assert kl[1] >= psi_lo, f"Lemma 2 fail {name} u={u}: {kl} vs {(psi_lo, psi_hi)}"
                sum_kl = iv_add(sum_kl, kl)
                sum_h = iv_add(sum_h, entropy_iv(p))
            # Exact average distribution == bin_k
            assert [a / (1 << k) for a in avg_p] == bk
            avg_kl = (sum_kl[0] / (1 << k), sum_kl[1] / (1 << k))
            avg_h = (sum_h[0] / (1 << k), sum_h[1] / (1 << k))
            # Lemma 1 check: E[D2] == H(bin_k) - H_avg(nu)
            rhs = iv_sub(h_bk, avg_h)
            assert iv_overlap(avg_kl, rhs), f"Lemma 1 fail {name}: {avg_kl} vs {rhs}"
            assert avg_kl[1] - avg_kl[0] < Fraction(1, 10**20)
            checked += 1
    print(f"CHECK 1-2 PASS: Lemmas 1 & 2 verified on {checked} distributions (k=1..4) with exact Fractions & <1e-20 intervals")


def check_lemma_3() -> None:
    pts = [Fraction(i, 100) for i in range(101)] + [
        Fraction(1, 1000), Fraction(1, 10000), Fraction(1, 1000000),
    ]
    for d in pts:
        if d == 0:
            lo0, hi0 = h2_iv(Fraction(1, 2))
            assert lo0 <= 1 <= hi0 and hi0 - lo0 < Fraction(1, 10**25)
            continue
        psi_lo, psi_hi = iv_sub((Fraction(1), Fraction(1)), h2_iv((1 + d) / 2, terms=45))
        rhs_hi = (d * d) / (2 * LN2_LO)
        assert psi_lo >= rhs_hi, f"Lemma 3 fail at d={d}: psi_lo={psi_lo} < rhs_hi={rhs_hi}"
        # Symmetry: check -d as well
        psi_neg = iv_sub((Fraction(1), Fraction(1)), h2_iv((1 - d) / 2, terms=45))
        assert psi_neg[0] >= rhs_hi
    # Exact endpoint d = 1: 1 - h2(1) = 1 > 1 / (2 ln 2)
    assert Fraction(1) > Fraction(1) / (2 * LN2_LO)
    print(f"CHECK 3 PASS: Lemma 3 verified rigorously on {len(pts)} points (incl. 1e-6 & endpoints)")


def check_main_theorem_and_corollary() -> None:
    rng = random.Random(314159)
    checked = 0
    for n in (1, 2, 3, 4):
        for name, mu in make_test_distributions(n, rng):
            # Compute upper bounds on eps (min-entropy) and eps_avg (avg-entropy)
            eps_hi = Fraction(0)
            eps_avg_hi = Fraction(0)
            for mask in range(1, 1 << n):
                nu, k = marginal_dist(mu, n, mask)
                bk = bin_dist(k)
                h_bk = entropy_iv(bk)
                h_min_lo = h_bk[1]
                h_sum_lo = Fraction(0)
                for u in range(1 << k):
                    h_u = entropy_iv(weight_dist(nu, k, u))
                    if h_u[0] < h_min_lo:
                        h_min_lo = h_u[0]
                    h_sum_lo += h_u[0]
                def_min = h_bk[1] - h_min_lo
                def_avg = h_bk[1] - h_sum_lo / (1 << k)
                if def_min > eps_hi:
                    eps_hi = def_min
                if def_avg > eps_avg_hi:
                    eps_avg_hi = def_avg
            assert eps_avg_hi <= eps_hi
            max_bias = Fraction(0)
            for z in range(1, 1 << n):
                dz = abs(parity_bias(mu, n, z))
                if dz > max_bias:
                    max_bias = dz
                psi_lo, _ = iv_sub((Fraction(1), Fraction(1)), h2_iv((1 + dz) / 2))
                # Theorem Part (1) (even under H_avg)
                assert psi_lo <= eps_avg_hi
                assert psi_lo <= eps_hi
                # Theorem Part (2) (squared form: delta^2 <= (2 ln 2) * eps)
                assert dz <= 1
                assert dz * dz <= (2 * LN2_HI) * eps_avg_hi
                assert dz * dz <= (2 * LN2_HI) * eps_hi
            # Corollary (squared form): L1^2 <= (2 ln 2) * (n * delta_ub + eps_hi)
            # where delta_ub^2 = min(1, (2 ln 2) * eps_hi)
            # Use exact rational upper bound on min(1, sqrt((2 ln 2) * eps_hi))
            rhs_in = (2 * LN2_HI) * eps_hi
            if rhs_in >= 1:
                delta_ub = Fraction(1)
            else:
                # Simple certified rational sqrt upper bound using integer isqrt scaled by 10^12
                S = 10**12
                scaled = (rhs_in * S * S)
                q_floor = scaled.numerator // scaled.denominator
                from math import isqrt
                r_ceil = isqrt(q_floor)
                if r_ceil * r_ceil < q_floor or (scaled.numerator % scaled.denominator != 0 and r_ceil * r_ceil == q_floor):
                    r_ceil += 1
                delta_ub = Fraction(r_ceil, S)
                assert delta_ub * delta_ub >= rhs_in
            max_l1 = Fraction(0)
            for mask in range(1, 1 << n):
                nu, k = marginal_dist(mu, n, mask)
                bk = bin_dist(k)
                for u in range(1 << k):
                    p = weight_dist(nu, k, u)
                    l1 = sum(abs(p[w] - bk[w]) for w in range(k + 1))
                    if l1 > max_l1:
                        max_l1 = l1
            assert max_l1 * max_l1 <= (2 * LN2_HI) * (n * delta_ub + eps_hi)
            checked += 1

    # Also confirm proper-subset counterexample (even-weight uniform on n=2,3,4)
    for n in (2, 3, 4):
        N = 1 << n
        mu = [Fraction(2, N) if (x.bit_count() % 2 == 0) else Fraction(0) for x in range(N)]
        for mask in range(1, N - 1):  # all proper nonempty subsets
            nu, k = marginal_dist(mu, n, mask)
            assert nu == [Fraction(1, 1 << k)] * (1 << k)
        assert abs(parity_bias(mu, n, N - 1)) == 1
    print(f"CHECK 4 PASS: Main Theorem (1)-(2) & Corollary verified on {checked} distributions (n=1..4) + even-parity proper-subset witness")


def check_sharpness_part_3() -> None:
    for n in (1, 2, 3, 4):
        N = 1 << n
        for dstar in [Fraction(0), Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5), Fraction(1)]:
            mu = [(1 + (dstar if (x & 1) == 0 else -dstar)) / N for x in range(N)]
            assert all(p >= 0 for p in mu) and sum(mu) == 1
            assert parity_bias(mu, n, 1) == dstar
            for z in range(2, N):
                assert parity_bias(mu, n, z) == 0
            eps_iv = iv_sub((Fraction(1), Fraction(1)), h2_iv((1 + dstar) / 2, terms=40))
            for mask in range(1, N):
                nu, k = marginal_dist(mu, n, mask)
                bk = bin_dist(k)
                if not (mask & 1):
                    # 1 not in I => uniform
                    assert nu == [Fraction(1, 1 << k)] * (1 << k)
                else:
                    # 1 in I => all shifted weight dists agree up to reversal!
                    p0 = weight_dist(nu, k, 0)
                    p0_rev = list(reversed(p0))
                    for u in range(1 << k):
                        pu = weight_dist(nu, k, u)
                        assert pu == p0 or pu == p0_rev
                    # Log-sum inequality check: D2(p0 || bin_k) <= eps_iv
                    kl = kl2_iv(p0, bk, terms=40)
                    assert kl[0] <= eps_iv[1]
                    if k == 1:
                        assert iv_overlap(kl, eps_iv)
                    elif 0 < dstar < 1:
                        assert kl[1] < eps_iv[0]
                    # Also verify H_min(nu) >= H(bin_k) - eps
                    h_bk = entropy_iv(bk, terms=40)
                    h_p0 = entropy_iv(p0, terms=40)
                    assert h_p0[1] >= h_bk[0] - eps_iv[1]

    # Asymptotic check: psi(d) / (d^2 / (2 ln 2)) -> 1 as d -> 0
    for d in [Fraction(1, 1000), Fraction(1, 10000)]:
        psi_lo, psi_hi = iv_sub((Fraction(1), Fraction(1)), h2_iv((1 + d) / 2, terms=40))
        ratio_lo = (d * d) / psi_hi
        ratio_hi = (d * d) / psi_lo
        target_lo, target_hi = 2 * LN2_LO, 2 * LN2_HI
        # Ratio must be slightly below 2 ln 2 and within d^2 (since psi(d) = d^2/(2ln2)*(1 + d^2/6 + ...))
        assert target_lo - Fraction(1, 10**5) < ratio_lo <= ratio_hi < target_hi
    print("CHECK 5 PASS: Sharpness Part (3) exact symmetry, log-sum inequality, and asymptotic constant 2 ln 2 verified")


def main() -> int:
    check_lemmas_1_and_2()
    check_lemma_3()
    check_main_theorem_and_corollary()
    check_sharpness_part_3()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
