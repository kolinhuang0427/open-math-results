#!/usr/bin/env python3
"""Independent zero-float exact verifier for kempton-1611.02093-qt-bound.

Written from scratch directly from arXiv:1611.02093v2 (quantum_path_final.tex)
and PROOF.md without reading the author's verify.py.

Uses pure int, Fraction, and 100-digit Decimal (zero IEEE-754 float).
Run with:
    .venv/bin/python -B -W error -u targets/kempton-1611.02093-qt-bound/notes/check-2-verify.py
"""

from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd
import sys


def compute_pi_dec() -> Decimal:
    """Machin's formula pi/4 = 4*atan(1/5) - atan(1/239) in pure Decimal."""
    tol = Decimal("1e-95")

    def atan_inv(m: int) -> Decimal:
        m2 = m * m
        term = Decimal(1) / Decimal(m)
        s = term
        k = 1
        while True:
            term = -term / Decimal(m2)
            add = term / Decimal(2 * k + 1)
            if abs(add) < tol:
                break
            s += add
            k += 1
        return s

    return Decimal(4) * (Decimal(4) * atan_inv(5) - atan_inv(239))


_PI_CACHE: Decimal | None = None


def c_exp_i(x: Decimal) -> tuple[Decimal, Decimal]:
    """(cos x, sin x) via range-reduced Taylor series in current Decimal context."""
    global _PI_CACHE
    if _PI_CACHE is None:
        _PI_CACHE = compute_pi_dec()
    two_pi = Decimal(2) * _PI_CACHE
    q = (x / two_pi).to_integral_value()
    r = x - q * two_pi
    tol = Decimal("1e-95")
    cos_v = Decimal(1)
    sin_v = r
    tc = Decimal(1)
    ts = r
    k = 1
    while True:
        tc = -tc * r * r / Decimal((2 * k - 1) * (2 * k))
        ts = -ts * r * r / Decimal((2 * k) * (2 * k + 1))
        if abs(tc) < tol and abs(ts) < tol:
            break
        cos_v += tc
        sin_v += ts
        k += 1
    return cos_v, sin_v


def check_4x4_pst_eu(h_mat: list[list[Decimal]], t: Decimal, expected_phase: tuple[Decimal, Decimal]) -> Decimal:
    """Directly compute exp(i*t*H)*e_u via orthonormal eigenbasis of H (4x4 diamond block)
    and check ||exp(i*t*H)*e_u - phase*e_v||_inf."""
    # Check symmetry and diamond structure
    q = -h_mat[2][2]
    assert h_mat == [
        [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
        [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
        [Decimal(1), Decimal(1), -q, Decimal(1)],
        [Decimal(1), Decimal(1), Decimal(1), -q],
    ]
    # Build orthonormal eigenvectors directly from M(q) = [[0, 2], [2, 1-q]]
    inv_rt2 = Decimal(1) / Decimal(2).sqrt()
    f1 = [inv_rt2, -inv_rt2, Decimal(0), Decimal(0)]
    f2 = [Decimal(0), Decimal(0), inv_rt2, -inv_rt2]
    f3 = [inv_rt2, inv_rt2, Decimal(0), Decimal(0)]
    f4 = [Decimal(0), Decimal(0), inv_rt2, inv_rt2]
    d = Decimal(1) - q
    sq = (d * d + Decimal(16)).sqrt()
    lam_p = (d + sq) / Decimal(2)
    lam_m = (d - sq) / Decimal(2)
    # Eigenvectors of M(q): (2, lam)^T normalized
    n_p = (Decimal(4) + lam_p * lam_p).sqrt()
    n_m = (Decimal(4) + lam_m * lam_m).sqrt()
    ap, bp = Decimal(2) / n_p, lam_p / n_p
    am, bm = Decimal(2) / n_m, lam_m / n_m
    vp = [ap * f3[r] + bp * f4[r] for r in range(4)]
    vm = [am * f3[r] + bm * f4[r] for r in range(4)]

    # Verify H v = lam v for all 4 eigenpairs
    basis = [(Decimal(0), f1), (Decimal(-1) - q, f2), (lam_p, vp), (lam_m, vm)]
    for lam, vec in basis:
        for r in range(4):
            hv = sum(h_mat[r][c] * vec[c] for c in range(4))
            assert abs(hv - lam * vec[r]) < Decimal("1e-80")
    # Verify orthonormality
    for i in range(4):
        for j in range(4):
            ip = sum(basis[i][1][r] * basis[j][1][r] for r in range(4))
            assert abs(ip - (Decimal(1) if i == j else Decimal(0))) < Decimal("1e-80")

    # Compute exp(i*t*H) e_0 = sum_j exp(i*t*lam_j) * vec_j[0] * vec_j
    out_re = [Decimal(0)] * 4
    out_im = [Decimal(0)] * 4
    for lam, vec in basis:
        c, s = c_exp_i(t * lam)
        coeff = vec[0]
        for r in range(4):
            out_re[r] += c * coeff * vec[r]
            out_im[r] += s * coeff * vec[r]

    # Compare to expected_phase * e_1
    max_err = Decimal(0)
    for r in range(4):
        tr = expected_phase[0] if r == 1 else Decimal(0)
        ti = expected_phase[1] if r == 1 else Decimal(0)
        max_err = max(max_err, abs(out_re[r] - tr), abs(out_im[r] - ti))
    return max_err


def main() -> int:
    with localcontext() as ctx:
        ctx.prec = 100
        pi = compute_pi_dec()
        two_pi = Decimal(2) * pi

        # 1. Verify Pell sequence (33 + 8*sqrt(17))^m for m = 1..6
        k, l = 33, 8
        for m in range(1, 7):
            assert k * k - 17 * l * l == 1
            assert (k % 2) == 1 and (l % 2) == 0
            assert gcd(k, l) == 1
            assert k > l >= 8 * (33 ** (m - 1))
            if m <= 5:
                sq_d = Decimal(16 * l * l + 1).sqrt()
                q_m = Decimal(1) - Decimal(4 * l) / sq_d
                t_m = (pi / Decimal(2)) * sq_d
                assert Decimal(0) < q_m < Decimal(1)
                h_m = [
                    [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
                    [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
                    [Decimal(1), Decimal(1), -q_m, Decimal(1)],
                    [Decimal(1), Decimal(1), Decimal(1), -q_m],
                ]
                err = check_4x4_pst_eu(h_m, t_m, (Decimal(-1), Decimal(0)))
                assert err < Decimal("1e-70"), f"m={m}: err={err}"
                qt = q_m * t_m
                assert qt < pi / Decimal(16 * l)
                qt2 = q_m * t_m * t_m
                assert qt2 > (pi * pi) / Decimal(8)
                # Also verify convergence at m=5: qt2 - pi^2/8 < 1e-10
                if m == 5:
                    assert qt2 - (pi * pi) / Decimal(8) < Decimal("1e-10")
            k, l = 33 * k + 136 * l, 8 * k + 33 * l

        # 2. Verify simple q=1, t=pi/2 case (qt = pi/2 < 2*pi)
        h_one = [
            [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
            [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
            [Decimal(1), Decimal(1), Decimal(-1), Decimal(1)],
            [Decimal(1), Decimal(1), Decimal(1), Decimal(-1)],
        ]
        err_one = check_4x4_pst_eu(h_one, pi / Decimal(2), (Decimal(-1), Decimal(0)))
        assert err_one < Decimal("1e-80")
        assert pi / Decimal(2) < two_pi

        # 3. Verify endpoint-potential gauge Q' = diag(q', q', 0, 0) via (4 + sqrt(17))^{2m-1}
        kp, lp = 4, 1
        for m in range(1, 7):
            assert kp * kp - 17 * lp * lp == -1
            assert (kp % 2) == 0 and (lp % 2) == 1
            assert gcd(kp, lp) == 1
            if m <= 5:
                sq_p = Decimal(16 * lp * lp - 1).sqrt()
                qp = Decimal(4 * lp) / sq_p - Decimal(1)
                tp = (pi / Decimal(2)) * sq_p
                assert qp > Decimal(0)
                # H'(q') = H(-q') - q' I_4 -> phase is -exp(-i * t' * q')
                h_neg = [
                    [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
                    [Decimal(0), Decimal(0), Decimal(1), Decimal(1)],
                    [Decimal(1), Decimal(1), qp, Decimal(1)],
                    [Decimal(1), Decimal(1), Decimal(1), qp],
                ]
                err_p = check_4x4_pst_eu(h_neg, tp, (Decimal(-1), Decimal(0)))
                assert err_p < Decimal("1e-70"), f"endpoint m={m}: err={err_p}"
                assert qp * tp < pi / Decimal(8 * lp)
            kp, lp = 33 * kp + 136 * lp, 8 * kp + 33 * lp

        # 4. Verify q=0 has no rational l/k = 1/sqrt(17) (17 not a square)
        assert 4 * 4 < 17 < 5 * 5

        # 5. Verify minimality for q_1 (k_1=33, l_1=8): no 1<=k'<33 has l'/k' == 8/33
        for k_try in range(1, 33):
            assert (8 * k_try) % 33 != 0

        # 6. Verify Theorem 2 exactly in Fraction arithmetic (divided by pi^2) for ALL opposite-parity k > |l|, k < 200
        # For 0 < q < 1: (1-q)^2 = 16 l^2 / (k^2 - l^2) < 1 <=> k^2 > 17 l^2, and
        # 2q > 2q - q^2 = (k^2 - 17 l^2)/(k^2 - l^2) >= 1/(k^2 - l^2) = 1/(4 (t/pi)^2)
        pairs_checked = 0
        for kk in range(1, 200):
            for ll in range(-kk + 1, kk):
                if (kk - ll) % 2 == 0:
                    continue
                if kk * kk - 17 * ll * ll > 0:
                    diff_sq = Fraction(kk * kk - 17 * ll * ll, kk * kk - ll * ll)
                    t_over_pi_sq = Fraction(kk * kk - ll * ll, 4)
                    # Check (2q) * (t/pi)^2 > 1/4 <=> (diff_sq) * (t_over_pi_sq) >= 1/4
                    assert diff_sq * t_over_pi_sq >= Fraction(1, 4)
                    pairs_checked += 1

        # Also verify exact sample numeric values quoted in PROOF.md L32 & L35
        q1_val = Decimal(1) - Decimal(32) / Decimal(1025).sqrt()
        t1_val = (pi / Decimal(2)) * Decimal(1025).sqrt()
        assert Decimal("0.000487") < q1_val < Decimal("0.000489")
        assert Decimal("50.28") < t1_val < Decimal("50.30")
        assert Decimal("0.0245") < q1_val * t1_val < Decimal("0.0246")

        q1p_val = Decimal(4) / Decimal(15).sqrt() - Decimal(1)
        t1p_val = (pi / Decimal(2)) * Decimal(15).sqrt()
        assert Decimal("0.0327") < q1p_val < Decimal("0.0329")
        assert Decimal("6.08") < t1p_val < Decimal("6.09")
        assert Decimal("0.199") < q1p_val * t1p_val < Decimal("0.200")

    print(
        f"CHECK PASS: 100-digit Decimal full 4x4 eigenbasis exp(itH)e_u=-e_v verified for m=1..5 "
        f"(both Q & Q', err<1e-70), q=1/t=pi/2, Pell norms m=1..6, minimality, and {pairs_checked} "
        f"Thm 2 pairs (k<200)"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
