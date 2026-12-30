"""Zero-float, pure-stdlib verifier for PROOF.md (arXiv:1710.04171v1 §3.2)."""

from __future__ import annotations


def pell(n: int) -> list[int]:
    p = [0, 1]
    while len(p) <= n:
        p.append(2 * p[-1] + p[-2])
    return p


def f_d_inner(p: int, q: int, x: int, y: int, u: int, v: int, v0: int) -> bool:
    """Exact 6-inequality conjunction of F_d(x; y) in standard form."""
    return (
        x - u <= 0
        and -3 * x + 2 * u <= 0
        and p * x - q * v0 <= 0
        and -p * x + q * v0 <= q - 1
        and p * y - p * u - q * v <= 0
        and p * x - 2 * p * y + 2 * p * u + 2 * q * v - q * v0 <= 0
    )


def eval_F_d_exact(p: int, q: int, x: int, y: int) -> bool:
    """Exact brute-force evaluator of F_d(x; y) over all integers (u, v, v0).

    For fixed (x, y) and u, v0 is uniquely forced by 0 <= q*v0 - p*x <= q - 1,
    and v is uniquely forced (when r_x/2 < q) by 0 <= q*v - p*(y-u) <= r_x // 2.
    We also check neighboring v0, v values to confirm no boundary wrap-around.
    """
    r_x = (-p * x) % q
    v0 = (p * x + r_x) // q
    assert q * v0 - p * x == r_x and 0 <= r_x <= q - 1
    assert q * (v0 - 1) - p * x < 0 and q * (v0 + 1) - p * x >= q
    u_lo = x
    u_hi = (3 * x) // 2
    assert 2 * u_hi <= 3 * x and 2 * (u_hi + 1) > 3 * x
    for u in range(u_lo, u_hi + 1):
        rem = (-p * (y - u)) % q
        v = (p * (y - u) + rem) // q
        assert q * v - p * (y - u) == rem and 0 <= rem <= q - 1
        assert q * (v - 1) - p * (y - u) < 0
        # Since r_x <= q - 1, r_x // 2 < q, so only this v can lie in [0, r_x // 2].
        assert 2 * (q * (v + 1) - p * (y - u)) > r_x
        if f_d_inner(p, q, x, y, u, v, v0):
            return True
    return False


def eval_G_d_exact(p: int, q: int, t: int) -> bool:
    """Exact evaluator of G_d(t) (Corollary 3, 10-inequality bounded version)."""
    x = t % q
    w = (t - x) // q
    assert 0 <= t - q * w <= q - 1
    assert t - q * (w - 1) >= q and t - q * (w + 1) < 0
    if not (0 <= w <= q):
        return False
    # Explicitly check the expanded 8 inequalities of G_d(t) for any candidate (u, v, v0)
    r_x = (-p * x) % q
    v0 = (p * x + r_x) // q
    for u in range(x, (3 * x) // 2 + 1):
        rem = (-p * (w - u)) % q
        v = (p * (w - u) + rem) // q
        if (
            q * w - t <= 0
            and t - q * w <= q - 1
            and t - q * w - u <= 0
            and -3 * t + 3 * q * w + 2 * u <= 0
            and p * t - p * q * w - q * v0 <= 0
            and -p * t + p * q * w + q * v0 <= q - 1
            and p * w - p * u - q * v <= 0
            and p * t - (p * q + 2 * p) * w + 2 * p * u + 2 * q * v - q * v0 <= 0
        ):
            return True
    return False


def verify_lemma1(max_m: int = 120) -> int:
    P = pell(max_m)
    assert P[0] == 0 and P[1] == 1
    for n in range(max_m):
        assert P[n] < P[n + 1]
        assert P[n + 1] >= 2 * P[n]
        if n >= 2:
            assert P[n + 1] > 2 * P[n]
    for n in range(max_m - 1):
        assert P[n + 2] >= 5 * P[n]
    for n in range(max_m + 1):
        assert P[n] < 3**n
    for s in range(1, max_m // 2 + 1):
        assert 4 * sum(P[2 * j] for j in range(1, s)) < P[2 * s]
    for n in range(1, max_m):
        assert P[n + 1] * P[n - 1] - P[n] ** 2 == (-1) ** n
    identities = 0
    for m in range(2, min(max_m + 1, 61)):
        for k in range(1, m):
            assert P[m] * P[k - 1] - P[m - 1] * P[k] == ((-1) ** k) * P[m - k]
            identities += 1
    return identities


def verify_shattering(d: int, check_G: bool = True) -> int:
    P = pell(2 * d + 2)
    p, q = P[2 * d + 1], P[2 * d + 2]
    A = [P[2 * i] for i in range(1, d + 1)]
    assert len(set(A)) == d and all(0 < x < q for x in A)
    checks = 0
    for mask in range(1 << d):
        y_S = sum(P[2 * (j + 1)] for j in range(d) if (mask >> j) & 1)
        assert 0 <= y_S < q
        for i in range(d):
            want = bool((mask >> i) & 1)
            x_i = A[i]
            got = eval_F_d_exact(p, q, x_i, y_S)
            assert got == want, f"F_d mismatch at d={d}, mask={bin(mask)}, i={i}"
            # Also verify Corollary 2 explicit nonnegative witness when want is True
            if want:
                u_w = sum(P[2 * (j + 1)] for j in range(i + 1) if (mask >> j) & 1)
                v_w = sum(P[2 * (j + 1) - 1] for j in range(i + 1, d) if (mask >> j) & 1)
                v0_w = P[2 * (i + 1) - 1]
                assert u_w >= 0 and v_w >= 0 and v0_w >= 0
                assert f_d_inner(p, q, x_i, y_S, u_w, v_w, v0_w)
                # Corollary 2 bounded-polytope box check
                assert 0 <= x_i <= q and 0 <= y_S <= q
                assert 0 <= 2 * u_w <= 3 * q
                assert 0 <= v0_w < p + 1
                assert -3 * p <= 2 * v_w < 2 * p + 1
            if check_G:
                got_g = eval_G_d_exact(p, q, x_i + q * y_S)
                assert got_g == want, f"G_d mismatch at d={d}, mask={bin(mask)}, i={i}"
            checks += 1
    return checks


def verify_corollary1_and_bit_bounds(max_d: int = 40) -> None:
    for d in range(1, max_d + 1):
        P = pell(2 * d + 2)
        p, q = P[2 * d + 1], P[2 * d + 2]
        assert p < q < 3 ** (2 * d + 2)
        assert (p * q + 2 * p) < 3 ** (4 * d + 4)
        for i in range(1, d + 1):
            r_i = q * P[2 * i - 1] - p * P[2 * i]
            s_i = -(q * P[2 * i - 2] - p * P[2 * i - 1])
            assert r_i == P[2 * (d + 1 - i)]
            assert s_i == P[2 * (d + 1 - i) + 1]
            assert 0 < r_i <= q - 1 and s_i > 2 * r_i


def verify_negative_controls() -> None:
    """Confirm B=1 Fibonacci fails at d=4, and dropping 2u<=3x fails at d=2."""
    # 1. Ordinary Fibonacci (B=1) violates sum_{j<s} F_{2j} < F_{2s}/4 and breaks F_d at d=4.
    F = [0, 1]
    for _ in range(12):
        F.append(F[-1] + F[-2])
    d = 4
    p, q = F[2 * d + 1], F[2 * d + 2]  # 34, 55
    # S = {1, 2, 3} (mask 0b0111), i = 1 (0-idx 0): 1 in S, yet F_4+F_6 = 11 > 21/2 = F_8/2
    y_S = F[2] + F[4] + F[6]  # 12
    assert not eval_F_d_exact(p, q, F[2], y_S), "Expected B=1 Fibonacci d=4 to fail"

    # 2. Dropping 2u <= 3x allows false positive at d=2 (S={2}, i=1) via u = y_S = P_4, v = 0.
    P = pell(6)
    p2, q2 = P[5], P[6]  # 29, 70
    x1, y2 = P[2], P[4]  # 2, 12
    u, v, v0 = y2, 0, P[1]
    assert x1 - u <= 0 and p2 * x1 - q2 * v0 <= 0 and -p2 * x1 + q2 * v0 <= q2 - 1
    assert p2 * y2 - p2 * u - q2 * v <= 0
    assert p2 * x1 - 2 * p2 * y2 + 2 * p2 * u + 2 * q2 * v - q2 * v0 <= 0
    assert -3 * x1 + 2 * u > 0  # blocked solely by 2u <= 3x


def main() -> None:
    ids = verify_lemma1(120)
    verify_corollary1_and_bit_bounds(40)
    verify_negative_controls()
    total_checks = 0
    for d in range(1, 6):
        total_checks += verify_shattering(d, check_G=True)
    total_checks += verify_shattering(6, check_G=False)
    print(
        f"ALL_CHECKS_PASSED (lemma1_ids={ids}, bit_bounds_d=1..40, "
        f"brute_force_shatter_d=1..6_checks={total_checks}, neg_ctrls=ok)"
    )


if __name__ == "__main__":
    main()
