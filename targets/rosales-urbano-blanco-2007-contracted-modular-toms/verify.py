#!/usr/bin/env python3
"""Exact zero-float verifier for the proof that every contracted modular
numerical semigroup T(a, b, c) U {0} (a, b, c >= 0, b >= 1) is a finite
intersection of proportionally modular numerical semigroups (hence admits a
Toms decomposition by Rosales-Garcia-Sanchez, Canad. Math. Bull. 51, 2008).

Also verifies the bonus generalization to contracted proportionally modular
semigroups P(a, b, c, d) U {0} with 1 <= c <= a, b >= 1, d >= 0, and a
negative control (<4, 6, 9>, which fails Toms decomposition at gap h = 11).
"""

from __future__ import annotations

from fractions import Fraction


def interval_to_pm(u: Fraction, v: Fraction) -> tuple[int, int, int]:
    """Convert rational [u, v] (0 < u < v) to normalized (alpha', beta, gamma)
    with S([u, v]) = S(alpha', beta, gamma) and 0 < gamma < alpha' < beta
    (assuming S([u, v]) != N).
    """
    assert Fraction(0) < u < v
    p1, q1 = u.numerator, u.denominator
    p2, q2 = v.numerator, v.denominator
    alpha = q1 * p2
    beta = p1 * p2
    gamma = q1 * p2 - q2 * p1
    assert alpha > 0 and beta > 0 and 0 < gamma < alpha
    alpha_red = alpha % beta
    return alpha_red, beta, gamma


def check_contracted_pm(a: int, b: int, c_coeff: int, d_shift: int) -> int:
    """Verify exact construction for S = {0} U {x in Z : (a*x)%b <= c_coeff*x - d_shift}.
    When c_coeff == 1, this is T(a, b, d_shift) U {0}.
    Returns number of gaps verified.
    """
    assert a >= 0 and b >= 1 and c_coeff >= 1 and d_shift >= 0
    # Upper bound on conductor: for x >= ceil((b - 1 + d_shift)/c_coeff), RHS >= b - 1.
    cond_ub = (b - 1 + d_shift + c_coeff - 1) // c_coeff + 2
    inS = [((a * x) % b <= c_coeff * x - d_shift) for x in range(cond_ub + 1)]
    inS[0] = True
    # Confirm negative integers never satisfy the inequality
    for x in range(-5, 0):
        assert not ((a * x) % b <= c_coeff * x - d_shift)
    # Confirm semigroup closure on [0, cond_ub]
    for x in range(1, cond_ub + 1):
        if not inS[x]:
            continue
        for y in range(x, cond_ub + 1 - x):
            if inS[y]:
                assert inS[x + y], f"Closure failed for {(a,b,c_coeff,d_shift)}: {x}+{y}"

    cond = cond_ub + 1
    while cond > 0 and inS[cond - 1]:
        cond -= 1
    if cond == 0:
        # S = N
        return 0

    e = next(x for x in range(1, cond_ub + 1) if inS[x])
    assert e >= 2
    lim = cond + e
    inS_ext = [((a * x) % b <= c_coeff * x - d_shift) for x in range(lim + 1)]
    inS_ext[0] = True

    # Compute minimal generators (every minimal generator is <= cond + e - 1)
    gens: list[int] = []
    span = [False] * (lim + 1)
    span[0] = True
    for x in range(1, lim + 1):
        if inS_ext[x] and not span[x]:
            gens.append(x)
            for y in range(x, lim + 1):
                if span[y - x]:
                    span[y] = True
    # Confirm gens generate exact S on [0, lim]
    for x in range(lim + 1):
        assert span[x] == inS_ext[x]

    gaps = [h for h in range(1, cond) if not inS[h]]
    assert gaps and gaps[-1] == cond - 1

    # Build one proportionally modular S(alpha', beta, gamma) per gap h
    factors: list[tuple[int, int, int]] = []
    for h in gaps:
        if a <= c_coeff:
            # S is ordinary: {0} U [e, inf) = S([e, 2e - 1])
            assert all(x >= e for x in range(1, cond) if inS[x])
            u, v = Fraction(e, 1), Fraction(2 * e - 1, 1)
            al, be, ga = interval_to_pm(u, v)
        elif d_shift == 0:
            al = a % b
            be = b
            ga = c_coeff
        else:
            q = (a * h) // b
            if q == 0:
                assert h < e, f"Subcase 1 violated at {(a,b,c_coeff,d_shift)}, h={h}, e={e}"
                u, v = Fraction(e, 1), Fraction(2 * e - 1, 1)
                al, be, ga = interval_to_pm(u, v)
            else:
                lo = Fraction(h, q + 1)
                hi = Fraction(h, q)
                ratios: list[Fraction] = []
                for g in gens:
                    if g < h:
                        kg = (a * g) // b
                        assert 1 <= kg <= q
                    else:
                        kg = (q * g) // h + 1
                        assert kg >= 1
                    r = Fraction(g, kg)
                    assert lo < r < hi, (
                        f"Ratio {r} outside ({lo}, {hi}) for {(a,b,c_coeff,d_shift)}, h={h}, g={g}"
                    )
                    ratios.append(r)
                u = (lo + min(ratios)) / 2
                v = (max(ratios) + hi) / 2
                assert lo < u < v < hi
                al, be, ga = interval_to_pm(u, v)

        assert 0 < ga < al < be, f"Bad normalized params {(al, be, ga)} for {(a,b,c_coeff,d_shift)}, h={h}"
        # Gap h must be excluded
        assert (al * h) % be > ga * h
        # Every element of S in [0, lim] must be included
        for g in gens:
            assert (al * g) % be <= ga * g
        factors.append((al, be, ga))

    # Verify exact equality of intersection with S on ALL x in [0, lim]
    for x in range(lim + 1):
        in_inter = all((al * x) % be <= ga * x for al, be, ga in factors)
        assert in_inter == inS_ext[x], (
            f"Intersection mismatch at {(a,b,c_coeff,d_shift)}, x={x}: {in_inter} vs {inS_ext[x]}"
        )
    return len(gaps)


def verify_lemma1_interval_equiv() -> None:
    """Directly verify S([u, v]) == S(alpha', beta, gamma) on [0, 80] for sample intervals."""
    samples = [
        (Fraction(3, 5), Fraction(5, 8)),   # v < 1, alpha > beta before mod
        (Fraction(3, 2), Fraction(5, 2)),
        (Fraction(3, 1), Fraction(5, 1)),   # ordinary {0, 3, ->}
        (Fraction(7, 4), Fraction(11, 6)),
        (Fraction(4, 9), Fraction(5, 11)),  # k=2 -> [8/9,10/11], k=3 -> [4/3,15/11], k=4 -> [16/9,20/11], k=5 -> [20/9,25/11] (1,2,3 excluded!)
    ]
    for u, v in samples:
        al, be, ga = interval_to_pm(u, v)
        assert 0 < ga < al < be, f"Expected proper interval for [{u}, {v}], got {(al, be, ga)}"
        for x in range(81):
            in_pm = ((al * x) % be <= ga * x)
            if x == 0:
                in_int = True
            else:
                # Exact check: exists integer k >= 1 with k*u <= x <= k*v <=> x/v <= k <= x/u
                lo_r = Fraction(x, 1) / v
                hi_r = Fraction(x, 1) / u
                k_min = (lo_r.numerator + lo_r.denominator - 1) // lo_r.denominator
                k_max = hi_r.numerator // hi_r.denominator
                in_int = (k_min <= k_max and k_max >= 1)
            assert in_pm == in_int, f"Lemma 1 mismatch for [{u},{v}] at x={x}: {in_pm} vs {in_int}"
    # Also confirm a sample whose S([u, v]) == N (1 in 3*[1/3, 2/5]) gives alpha' <= gamma:
    al_n, be_n, ga_n = interval_to_pm(Fraction(1, 3), Fraction(2, 5))
    assert al_n <= ga_n and all((al_n * x) % be_n <= ga_n * x for x in range(81))


def verify_negative_control() -> None:
    """Confirm <4, 6, 9> fails the Toms separation criterion at gap h = 11."""
    gens = [4, 6, 9]
    h = 11
    ok = False
    for j in range(1, h):
        if all(((j * g) // h + 1) * h < (j + 1) * g for g in gens if g < h):
            ok = True
            break
    assert not ok, "Negative control <4, 6, 9> unexpectedly passed!"


def main() -> None:
    verify_lemma1_interval_equiv()
    verify_negative_control()

    # 1) Exhaustive check of contracted modular T(a, b, c) U {0}:
    #    b in 1..16, a in 0..2b+2, c in 0..2b+2 (includes a=0,1, b=1, c=0, a>=b, c>b)
    cm_count = 0
    cm_gaps = 0
    for b in range(1, 17):
        for a in range(0, 2 * b + 3):
            for c in range(0, 2 * b + 3):
                cm_gaps += check_contracted_pm(a, b, 1, c)
                cm_count += 1

    # 2) Larger spot checks (including b up to 101, c up to 300, a > b and a < b)
    spots = [
        (2, 101, 50), (3, 101, 200), (17, 97, 83), (53, 89, 140),
        (140, 89, 61), (251, 100, 300), (1, 100, 250), (0, 100, 57),
        (37, 64, 0), (13, 30, 17), (19, 30, 11), (41, 30, 29),
    ]
    for a, b, c in spots:
        cm_gaps += check_contracted_pm(a, b, 1, c)
        cm_count += 1

    # 3) Bonus generalization: contracted proportionally modular P(a, b, c, d) U {0}
    #    for ALL c >= 1 (including c >= a!), b in 1..10, a in 0..2b, c in 1..a+3, d in 0..b+4
    cpm_count = 0
    cpm_gaps = 0
    for b in range(1, 11):
        for a in range(0, 2 * b + 1):
            for c_coeff in range(1, a + 4):
                for d_shift in range(0, b + 5):
                    cpm_gaps += check_contracted_pm(a, b, c_coeff, d_shift)
                    cpm_count += 1

    print(
        f"ALL_CHECKS_PASSED (cm_cases={cm_count}, cm_gaps={cm_gaps}, "
        f"cpm_cases={cpm_count}, cpm_gaps={cpm_gaps}, lemma1=5, neg_control=1)"
    )


if __name__ == "__main__":
    main()
