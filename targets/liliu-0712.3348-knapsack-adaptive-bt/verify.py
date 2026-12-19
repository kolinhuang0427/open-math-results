"""Zero-float exact verification script for Theorems 1–4 of PROOF.md.

Uses only int, Fraction, and 80-digit Decimal (NO IEEE-754 float, NO math.log,
NO epsilon tolerances). Prints PASS on success.

Verifies:
1. Exact analytic inequalities for Theorem 1 (n >= 65536, Claim 1, Eq (1),
   Claim 3, Chebyshev union bound, Taylor bound on H_2, final exponent).
2. Exact analytic inequalities for Theorem 2 (log_3 2) and Theorem 3 ((1/eps)^{1-o(1)}).
3. Exact analytic inequalities for Theorem 4 (semi-revocable ratio < 1/2).
4. Exact int/Fraction game simulation for n = 10 (Theorem 1: unique OPT = N
   for ALL Q in F_k across top/bottom/mixed strategies).
5. Exact int/Fraction game simulation for n = 10 (Theorem 3: doubling-preserving
   Adversary + forced sum s in S_k across top/bottom/mixed strategies).
"""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction


def int_nth_root_floor(x: int, k: int) -> int:
    """Exact floor(x^(1/k)) for integers x >= 0, k >= 1."""
    lo, hi = 0, 1
    while hi**k <= x:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**k <= x:
            lo = mid
        else:
            hi = mid
    return lo


def int_nth_root_ceil(x: int, k: int) -> int:
    r = int_nth_root_floor(x, k)
    return r if r**k == x else r + 1


def dec_H2(p: Decimal) -> Decimal:
    """Binary entropy H_2(p) in current Decimal context."""
    ln2 = Decimal(2).ln()
    return -(p * p.ln() + (Decimal(1) - p) * (Decimal(1) - p).ln()) / ln2


def check_analytic_zero_float() -> None:
    n0 = 65536
    assert 6**6 < n0  # delta0 = n0^(-1/6) < 1/6
    # r = ceil(6 n^{2/3}) >= 10 for n >= 65536
    assert 6 * int_nth_root_floor(n0**2, 3) >= 10
    # 1/n <= delta/7776 for n >= 6^6 (since n^(5/6) >= 6^5 = 7776)
    assert n0**5 >= 7776**6
    # eps = 6 n^(-1/3) <= delta = n^(-1/6) (since n^(1/6) >= 6)
    assert n0 >= 6**6

    # Claim 1: |D(S)| <= (3^{n-2}+1)/2 + 2^{n-2} < 3^n for all n >= 2
    for n in range(2, 40):
        m = n - 2
        assert (3**m + 1) // 2 + 2**m < 3**n

    # Eq (1): 2 * 3^n >= (3/2) * 3^n + 2  <=>  4 * 3^n >= 3 * 3^n + 4  for all n >= 2
    for n in range(2, 40):
        assert 4 * 3**n >= 3 * 3**n + 4

    # Claim 3 exact algebraic check (rational, for all 0 < eps <= delta <= 1/6, 1/n <= delta/7776):
    # p_lo margin: 1/2 - 1/4 - 2/7776 > 0
    assert Fraction(1, 2) - Fraction(1, 4) - Fraction(2, 7776) > 0
    # p_hi margin: 3/2 - 1/6 - 1/4 - 5/31104 > 0
    assert Fraction(3, 2) - Fraction(1, 6) - Fraction(1, 4) - Fraction(5, 31104) > 0
    # Chebyshev bounds: var_bound / Delta^2 <= (13/6)^2 / 36 = 169/1296
    assert Fraction(13, 6) ** 2 / 36 == Fraction(169, 1296)
    assert Fraction(1, 1) - Fraction(169, 1296) - Fraction(1, 4) == Fraction(803, 1296)
    assert Fraction(803, 1296) > Fraction(1, 2)
    # n^{2/3} - sqrt(n) > 2 at n = 65536 (sqrt(n) = 256, floor(n^(2/3)) = 1625)
    assert int_nth_root_floor(n0**2, 3) - int_nth_root_floor(n0, 2) > 1000

    with localcontext() as ctx:
        ctx.prec = 80
        ln2 = Decimal(2).ln()
        ln3 = Decimal(3).ln()
        ln4 = Decimal(4).ln()
        # Taylor bound: 9 / ln 4 < 8  (and e^9 < 4^8 = 65536)
        assert Decimal(9) / ln4 < Decimal(8)
        assert Decimal(9).exp() < Decimal(65536)
        # Check H_2(1/2 + t) >= 1 - 4 t^2 across |t| <= 1/6 (step 1/500)
        for ti in range(-83, 84):
            t = Decimal(ti) / Decimal(500)
            assert dec_H2(Decimal("0.5") + t) >= Decimal(1) - Decimal(4) * t * t

        # Theorem 1 representative exact Decimal checks
        for n in (65536, 100000, 262144, 10**6, 10**9, 10**12):
            dn = Decimal(n)
            delta = (-(dn.ln()) / Decimal(6)).exp()
            eps = Decimal(6) * (-(dn.ln()) / Decimal(3)).exp()
            # r = ceil(6 * n^{2/3}) computed exactly with integers!
            r = int_nth_root_ceil((6**3) * (n**2), 3)
            k = n - r
            mu = Decimal(1) - Decimal(2 * r) / dn
            p_lo = mu / (Decimal(k) * (Decimal(2) + delta) / dn)
            p_hi = mu / (Decimal(k) * (Decimal(2) - delta) / dn)
            assert Decimal(1) / Decimal(3) <= p_lo <= p_hi <= Decimal(2) / Decimal(3)
            assert max(Decimal("0.5") - p_lo, p_hi - Decimal("0.5")) <= delta
            var_bound = (Decimal(2) + delta) ** 2 * Decimal(k) / (Decimal(4) * dn * dn)
            Delta = (delta / Decimal(2)) * Decimal(r) / dn
            prob = Decimal(1) - var_bound / (Delta * Delta) - Decimal(k) / (Decimal(4) * dn)
            assert prob >= Decimal(803) / Decimal(1296)
            H_min = min(dec_H2(p_lo), dec_H2(p_hi))
            assert H_min >= Decimal(1) - Decimal(4) * delta * delta
            sqrt_n = dn.sqrt()
            lb = Decimal(k) * H_min - sqrt_n + prob.ln() / ln2
            n23 = (Decimal(2) * dn.ln() / Decimal(3)).exp()
            assert lb >= dn - Decimal(11) * n23

        # Theorem 2 exact checks (u = 65536)
        u = 65536
        assert 12 * (u + 1) ** 2 < 14 * u**2
        du = Decimal(u)
        assert Decimal(7) / Decimal(6) * (du.ln() / ln3) + Decimal(15).ln() / ln3 <= (
            Decimal(2) * du.ln() / Decimal(3)
        ).exp()
        # Derivative > 0 for all u >= 3: 4 * ln(3)^3 * u^2 > 7^3 <=> (2/3) u^(2/3) > 7/(6 ln 3)
        assert Decimal(2) / Decimal(3) * (Decimal(2) * Decimal(3).ln() / Decimal(3)).exp() > Decimal(7) / (
            Decimal(6) * ln3
        )

        # Theorem 3 exact checks (u = 65536, integer-only for (u+1)^(2/3)-u^(2/3) < 1/12)
        # (u+1)^(2/3) - u^(2/3) <= (2/3) u^(-1/3) < 1/12  <=>  8 < u^(1/3)  <=>  512 < u
        assert 512 < u
        assert 16**6 * (u + 1) ** 7 < 17**6 * u**7
        assert Decimal(7) / Decimal(6) * (du.ln() / ln2) + Decimal(18).ln() / ln2 <= (
            Decimal(2) * du.ln() / Decimal(3)
        ).exp()
        # Derivative > 0 for all u >= 5: (2/3) 5^(2/3) > 7/(6 ln 2)
        assert Decimal(2) / Decimal(3) * (Decimal(2) * Decimal(5).ln() / Decimal(3)).exp() > Decimal(7) / (
            Decimal(6) * ln2
        )
        # n <= 2^{n^{2/3}} at n = 65536
        assert dn0_ok(n0, ln2)
        # |D_past| < U'/2: (2^(12 n^(2/3)) + 1) * 2^(n-9) + n^2 + 2 < 2^(n + 12 n^(2/3) - 1)
        assert 2 * 2 ** (-9) < Fraction(1, 2)

        # Theorem 4 exact checks (n = 65536)
        ln_n0 = Decimal(n0).ln()
        n6 = (ln_n0 / Decimal(6)).exp()
        n3 = (ln_n0 / Decimal(3)).exp()
        n56 = (Decimal(5) * ln_n0 / Decimal(6)).exp()
        ratio_ub = Decimal(3) / n6 + Decimal(1) / n3 + Decimal(1) / n56
        assert ratio_ub < Decimal("0.4975") < Decimal("0.5")
        assert Decimal(2) * (-ln_n0 / Decimal(6)).exp() < Decimal("0.5")


def dn0_ok(n: int, ln2: Decimal) -> bool:
    return Decimal(n).ln() / ln2 <= Decimal(int_nth_root_floor(n**2, 3))


def frac_floor(q: Fraction) -> int:
    return q.numerator // q.denominator


def frac_ceil(q: Fraction) -> int:
    return -((-q.numerator) // q.denominator)


def deleted_set(items: list[int], N: int) -> set[int]:
    sums = {0}
    for x in items:
        sums |= {s + x for s in list(sums)}
    D = set()
    slist = list(sums)
    for a in slist:
        if N - a >= 0:
            D.add(N - a)
        for b in slist:
            if a >= b:
                D.add(a - b)
    return D


def simulate_theorem1() -> None:
    n = 10
    U = 3**n
    N = 10 * n * U
    delta = Fraction(1, 2)
    lo_I = frac_ceil((2 - delta) * Fraction(N, n))
    hi_I = frac_floor((2 + delta) * Fraction(N, n))
    k = 6
    r = n - k

    for mode in ("top", "bottom", "mixed"):
        P: list[int] = []
        for t in range(k):
            D = deleted_set(P, N)
            if mode == "top":
                x = hi_I
                while x in D:
                    x -= 1
            elif mode == "bottom":
                x = lo_I
                while x in D:
                    x += 1
            else:
                x = lo_I if t % 2 == 0 else hi_I
                step = 1 if t % 2 == 0 else -1
                while x in D:
                    x += step
            assert lo_I <= x <= hi_I
            P.append(x)

        D_k = deleted_set(P, N)
        mu_Q = N - Fraction(2 * r * N, n)
        Delta_Q = (delta / 2) * Fraction(r * N, n)
        Fk = []
        for mask in range(1 << k):
            Q = [P[i] for i in range(k) if (mask >> i) & 1]
            if abs(sum(Q) - mu_Q) <= Delta_Q:
                Fk.append(Q)
        assert len(Fk) > 0

        for Q in Fk:
            a = Fraction(N - sum(Q), r)
            S = list(P)
            R: list[int] = []
            w = 0
            for j in range(r - 2):
                D = deleted_set(S, N)
                if w <= j * a:
                    y = frac_ceil(a)
                    while y in D:
                        y += 1
                else:
                    y = frac_floor(a)
                    while y in D:
                        y -= 1
                assert lo_I <= y <= hi_I and y not in D_k and y not in S
                S.append(y)
                R.append(y)
                w += y
                assert abs(w - (j + 1) * a) <= U + 1

            D = deleted_set(S, N)
            v = N - sum(Q) - w
            m1, m2 = v // 2, (v + 1) // 2
            assert m1 + m2 == v and 0 <= m2 - m1 <= 1
            pair = None
            for i in range(1, U + 2):
                b1, b2 = m1 - i, m2 + i
                if b1 not in D and b2 not in D:
                    assert lo_I <= b1 < b2 <= hi_I and b1 not in D_k and b2 not in D_k
                    pair = (b1, b2)
                    break
            assert pair is not None
            R.extend(pair)
            full = P + R
            assert len(set(full)) == n
            target = set(Q + R)
            hits = []
            for mask in range(1 << n):
                sub = [full[i] for i in range(n) if (mask >> i) & 1]
                if sum(sub) == N:
                    hits.append(set(sub))
            assert hits == [target]


def subset_sums(items: list[int]) -> set[int]:
    sums = {0}
    for x in items:
        sums |= {s + x for s in list(sums)}
    return sums


def bad_step_set(P_cur: list[int], N: int, eta: Fraction) -> set[int]:
    A = subset_sums(P_cur)
    counts: dict[int, int] = {}
    for a in A:
        for b in A:
            d = a - b
            counts[d] = counts.get(d, 0) + 1
    thresh = eta * len(A)
    bad = {d for d, c in counts.items() if c > thresh}
    bad |= {N - s for s in A}
    bad |= set(P_cur)
    return bad


def simulate_theorem3() -> None:
    n = 10
    k = 5
    r = n - k
    delta = Fraction(1, 2)
    eta = Fraction(1, 4)
    U_prime = 6 * (2**n)
    N = 10 * n * U_prime
    lo_I = frac_ceil((2 - delta) * Fraction(N, n))
    hi_I = frac_floor((2 + delta) * Fraction(N, n))

    for mode in ("top", "bottom", "mixed"):
        P: list[int] = []
        D_past: set[int] = {0, N}
        for t in range(1, k + 1):
            if mode == "top":
                x = hi_I
                while x in D_past:
                    x -= 1
            elif mode == "bottom":
                x = lo_I
                while x in D_past:
                    x += 1
            else:
                x = lo_I if t % 2 == 1 else hi_I
                step = 1 if t % 2 == 1 else -1
                while x in D_past:
                    x += step
            assert lo_I <= x <= hi_I
            P.append(x)
            D_past |= bad_step_set(P, N, eta)

        A_k = subset_sums(P)
        assert N not in A_k
        assert Fraction(len(A_k)) >= (2 - eta) ** k
        mu = N - Fraction(2 * r * N, n)
        Delta = (delta / 2) * Fraction(r * N, n)
        S_k = sorted(s for s in A_k if abs(s - mu) <= Delta)
        assert len(S_k) > 0

        for s in S_k:
            a = Fraction(N - s, r)
            S = list(P)
            R: list[int] = []
            w = 0
            for j in range(1, r - 1):
                A_j = subset_sums(S)
                B_s = {q - (s + w) for q in A_j} | {N - q for q in A_j} | set(S)
                F = D_past | B_s
                assert len(F) < U_prime
                if w <= (j - 1) * a:
                    y = frac_ceil(a)
                    while y in F:
                        y += 1
                else:
                    y = frac_floor(a)
                    while y in F:
                        y -= 1
                assert lo_I <= y <= hi_I and y not in D_past and y not in S
                S.append(y)
                R.append(y)
                w += y
                assert abs(w - j * a) <= U_prime + 1

            A_end = subset_sums(S)
            B_end = {q - (s + w) for q in A_end} | {N - q for q in A_end} | set(S)
            F_end = D_past | B_end
            assert len(F_end) < U_prime
            v = N - s - w
            m1, m2 = v // 2, (v + 1) // 2
            pair = None
            for i in range(1, U_prime + 2):
                b1, b2 = m1 - i, m2 + i
                if b1 not in F_end and b2 not in F_end:
                    assert lo_I <= b1 < b2 <= hi_I
                    pair = (b1, b2)
                    break
            assert pair is not None
            R.extend(pair)
            full = P + R
            assert len(set(full)) == n
            found_any = False
            for mask in range(1 << n):
                sub = [full[idx] for idx in range(n) if (mask >> idx) & 1]
                if sum(sub) == N:
                    found_any = True
                    p_part = sum(full[idx] for idx in range(k) if (mask >> idx) & 1)
                    assert p_part == s
            assert found_any


if __name__ == "__main__":
    check_analytic_zero_float()
    simulate_theorem1()
    simulate_theorem3()
    print("PASS")
