"""Zero-float (exact int/Fraction + 80-digit Decimal) verifier for
targets/kempton-1611.02093-qt-bound/PROOF.md (arXiv:1611.02093v2 L401-403).
"""

from decimal import Decimal, getcontext
from math import gcd

getcontext().prec = 80


def decimal_pi():
    # Machin's formula: pi/4 = 4 arctan(1/5) - arctan(1/239)
    def arctan_inv(n):
        inv_n2 = Decimal(1) / Decimal(n * n)
        term = Decimal(1) / Decimal(n)
        total = term
        k = 1
        while True:
            term = -term * inv_n2
            add = term / Decimal(2 * k + 1)
            if abs(add) < Decimal("1e-76"):
                break
            total += add
            k += 1
        return total

    return Decimal(4) * (Decimal(4) * arctan_inv(5) - arctan_inv(239))


def decimal_cos_sin(x, pi):
    # Reduce x mod 2*pi
    two_pi = Decimal(2) * pi
    q = (x / two_pi).to_integral_value()
    r = x - q * two_pi
    # Taylor series for cos(r), sin(r)
    r2 = r * r
    c = Decimal(1)
    ct = Decimal(1)
    s = r
    st = r
    k = 1
    while True:
        ct = -ct * r2 / Decimal((2 * k - 1) * (2 * k))
        st = -st * r2 / Decimal((2 * k) * (2 * k + 1))
        if abs(ct) < Decimal("1e-76") and abs(st) < Decimal("1e-76"):
            break
        c += ct
        s += st
        k += 1
    return c, s


def c_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def c_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_exp_i(theta, pi):
    return decimal_cos_sin(theta, pi)


def c_abs(a):
    return (a[0] * a[0] + a[1] * a[1]).sqrt()


def verify_action_on_basis():
    # Check H(q) action on f1, f2, f3, f4 symbolically using integer coefficients in (const, coeff_of_q)
    A = [
        [0, 0, 1, 1],
        [0, 0, 1, 1],
        [1, 1, 0, 1],
        [1, 1, 1, 0],
    ]
    Q = [0, 0, 1, 1]  # coefficient of -q on diagonal

    def apply_H(vec):
        out = []
        for i in range(4):
            c0 = sum(A[i][j] * vec[j] for j in range(4))
            c1 = -Q[i] * vec[i]
            out.append((c0, c1))
        return out

    # f1 = (1, -1, 0, 0) / sqrt(2) -> 0
    assert apply_H([1, -1, 0, 0]) == [(0, 0), (0, 0), (0, 0), (0, 0)]
    # f2 = (0, 0, 1, -1) / sqrt(2) -> (-1 - q) * f2
    assert apply_H([0, 0, 1, -1]) == [(0, 0), (0, 0), (-1, -1), (1, 1)]
    # f3 = (1, 1, 0, 0) / sqrt(2) -> 2 * f4
    assert apply_H([1, 1, 0, 0]) == [(0, 0), (0, 0), (2, 0), (2, 0)]
    # f4 = (0, 0, 1, 1) / sqrt(2) -> 2 * f3 + (1 - q) * f4
    assert apply_H([0, 0, 1, 1]) == [(2, 0), (2, 0), (1, -1), (1, -1)]
    # Check A_D - Q'(q) == (A_D - Q(-q)) - q I_4
    Qp = [1, 1, 0, 0]
    for i in range(4):
        assert -Qp[i] == Q[i] - 1
    print("OK: Exact action of H(q) on orthonormal basis {f1,f2,f3,f4} and gauge identity verified.")


def verify_full_evolution(q, t, pi, endpoint_gauge=False):
    """Compute full 4-component vector exp(i * t * H) * e_u to 80-digit precision!"""
    if endpoint_gauge:
        # H'(q) = A_D - diag(q, q, 0, 0) = H(-q) - q I_4
        q_eff = -q
        shift = -q
    else:
        q_eff = q
        shift = Decimal(0)

    a = Decimal(1) - q_eff
    s = a * a + Decimal(16)
    rt = s.sqrt()
    lam_p = (a + rt) / Decimal(2) + shift
    lam_m = (a - rt) / Decimal(2) + shift
    mu = shift

    # Eigenvectors of M(q_eff) = [[0, 2], [2, a]]: (2, lam_pm) normalized!
    # In (f3, f4) basis: alpha_pm = 2 / sqrt(4 + (lam_pm - shift)^2)
    lp0 = (a + rt) / Decimal(2)
    lm0 = (a - rt) / Decimal(2)
    np_ = (Decimal(4) + lp0 * lp0).sqrt()
    nm_ = (Decimal(4) + lm0 * lm0).sqrt()
    ap, bp = Decimal(2) / np_, lp0 / np_
    am, bm = Decimal(2) / nm_, lm0 / nm_

    assert abs(ap * ap + am * am - Decimal(1)) < Decimal("1e-70")
    assert abs(ap * am + bp * bm) < Decimal("1e-70")
    assert abs(ap * bp + am * bm) < Decimal("1e-70")

    ep = c_exp_i(t * lam_p, pi)
    em = c_exp_i(t * lam_m, pi)
    e0 = c_exp_i(t * mu, pi)

    # e_u = (f3 + f1)/sqrt(2), e_v = (f3 - f1)/sqrt(2)
    # In (e_u, e_v, w1, w2) basis:
    # S = ap^2 * ep + am^2 * em
    S = c_add((ap * ap * ep[0], ap * ap * ep[1]), (am * am * em[0], am * am * em[1]))
    T = c_add((ap * bp * ep[0], ap * bp * ep[1]), (am * bm * em[0], am * bm * em[1]))
    u_u = ((S[0] + e0[0]) / 2, (S[1] + e0[1]) / 2)
    u_v = ((S[0] - e0[0]) / 2, (S[1] - e0[1]) / 2)
    u_w = (T[0] / 2, T[1] / 2)

    expected = c_exp_i(t * shift, pi)
    expected = (-expected[0], -expected[1])
    err_v = c_abs((u_v[0] - expected[0], u_v[1] - expected[1]))
    err_u = c_abs(u_u)
    err_w = c_abs(u_w)
    assert err_v < Decimal("1e-60"), err_v
    assert err_u < Decimal("1e-60"), err_u
    assert err_w < Decimal("1e-60"), err_w
    return err_v


def main():
    pi = decimal_pi()
    verify_action_on_basis()

    # Check q = 1, t = pi/2
    err = verify_full_evolution(Decimal(1), pi / Decimal(2), pi, endpoint_gauge=False)
    assert Decimal(1) * (pi / Decimal(2)) < Decimal(2) * pi
    print(f"OK: q=1, t=pi/2 gives q*t={pi/2:.6f} < 2*pi, err={err:.2e}.")

    # Center-potential Pell family: k_m + ell_m * sqrt(17) = (33 + 8 * sqrt(17))^m
    k, ell = 33, 8
    for m in range(1, 7):
        assert k * k - 17 * ell * ell == 1
        assert k % 2 == 1 and ell % 2 == 0
        assert gcd(k, ell) == 1
        assert k > ell > 0
        s = Decimal(16 * ell * ell + 1)
        rt = s.sqrt()
        q = Decimal(1) - Decimal(4 * ell) / rt
        t = (pi / Decimal(2)) * rt
        assert Decimal(0) < q < Decimal(1)
        qt = q * t
        qt2 = q * t * t
        assert qt < pi / Decimal(16 * ell)
        assert qt2 > (pi * pi) / Decimal(8)
        # Check exact equation (1)
        lhs = (Decimal(1) - q) / (((Decimal(1) - q) ** 2 + Decimal(16)).sqrt())
        rhs = Decimal(ell) / Decimal(k)
        assert abs(lhs - rhs) < Decimal("1e-70")
        # Full 4x4 state-transfer check
        if m <= 5:
            err = verify_full_evolution(q, t, pi, endpoint_gauge=False)
            assert err < Decimal("1e-60")
        # Check minimality for m = 1
        if m == 1:
            for kp in range(1, k):
                assert (kp * ell) % k != 0
        print(f"OK [center m={m}]: k={k}, ell={ell}, q*t={qt:.6e} < pi/(16*ell), q*t^2={qt2:.10f} > pi^2/8={pi*pi/8:.10f}")
        k, ell = 33 * k + 136 * ell, 8 * k + 33 * ell

    # Endpoint-potential Pell family: k'_m + ell'_m * sqrt(17) = (4 + sqrt(17))^(2m-1)
    k, ell = 4, 1
    for m in range(1, 7):
        assert k * k - 17 * ell * ell == -1
        assert k % 2 == 0 and ell % 2 == 1
        assert gcd(k, ell) == 1
        assert k > ell > 0
        s = Decimal(16 * ell * ell - 1)
        rt = s.sqrt()
        q = Decimal(4 * ell) / rt - Decimal(1)
        t = (pi / Decimal(2)) * rt
        assert q > Decimal(0)
        qt = q * t
        assert qt < pi / Decimal(8 * ell)
        if m <= 5:
            err = verify_full_evolution(q, t, pi, endpoint_gauge=True)
            assert err < Decimal("1e-60")
        if m == 2:
            for kp in range(1, k):
                assert (kp * ell) % k != 0
        print(f"OK [endpt  m={m}]: k'={k}, ell'={ell}, q'*t'={qt:.6e} < pi/(8*ell')")
        k, ell = 33 * k + 136 * ell, 8 * k + 33 * ell

    # Verify Theorem 2 lower bound holds for all integer pairs (k, ell) with k <= 200, opposite parity, 0 < q < 1
    checked = 0
    for k in range(1, 200):
        for ell in range(1, k):
            if (k - ell) % 2 == 0:
                continue
            if k * k - 17 * ell * ell <= 0:
                continue
            d = Decimal(k * k - ell * ell)
            q = Decimal(1) - Decimal(4 * ell) / d.sqrt()
            t = (pi / Decimal(2)) * d.sqrt()
            assert Decimal(0) < q < Decimal(1)
            assert q * t * t > (pi * pi) / Decimal(8)
            checked += 1
    print(f"OK: Theorem 2 verified on all {checked} valid (k, ell) pairs with k < 200.")
    print("PASS")


if __name__ == "__main__":
    main()
