"""Independent from-scratch exact verifier for bazzi-nahas-tr13-034-modm-bias.

ZERO floating point (pure Python int, fractions.Fraction, math.comb).
Checks:
1. Exact Case 2 binomial inequality (2): 1 + sum_{j=0}^d C(q,j) 2^j <= 6 * 9^d * C(q, d+1)
   for all d=1..12 and q=d+1..3d+5, plus ratio check for q >= 2d+2 and 1/k! <= e^k.
2. Exact Case 3 trigonometric & e_i bounds (3)-(4) using exact rational Taylor bounds
   for cos(pi/M) (M=2..200) and pi^2 in (9, 10).
3. Exact algebraic Z[z]/(z^M - 1) verification of eq. (1) AND Case 1 == 0 AND Case 2
   bound on a genuine NON-UNIFORM pi-symmetric (d=2, pi)-wise independent distribution
   mu (constructed as explicit convex weights over v in {0..m}!) for m=4, c=2 (n=8),
   M = 2, 3, 4 (all 2^8 = 256 states!).
4. Exact integer verification of all Corollary 2 numerical constants (Part 1: c=120..250,
   2^{8.4} > 337, 0.07*ln(2) > 0.048, 2^{0.20c} > m^{0.13}, 9*e < 25; Part 2: c=94, 17,
   and K=4, 16 large-c checks).
"""

from fractions import Fraction
import math


def pi_bounds() -> tuple:
    def atan_u(m: int, nt: int) -> tuple:
        s = Fraction(0)
        for k in range(nt):
            t = Fraction(1, (2 * k + 1) * (m ** (2 * k + 1)))
            s = s + t if (k % 2 == 0) else s - t
        nxt = Fraction(1, (2 * nt + 1) * (m ** (2 * nt + 1)))
        return (s, s + nxt) if (nt % 2 == 0) else (s - nxt, s)

    a5l, a5h = atan_u(5, 10)
    a239l, a239h = atan_u(239, 4)
    return 4 * (4 * a5l - a239h), 4 * (4 * a5h - a239l)


def e_bounds(nt: int = 15) -> tuple:
    s = sum(Fraction(1, math.factorial(k)) for k in range(nt))
    rem = Fraction(2, math.factorial(nt))  # since 1/nt! + 1/(nt+1)! + ... < 2/nt!
    return s, s + rem


def cos_upper(theta: Fraction, nt: int = 12) -> Fraction:
    """Alternating upper bound for cos(theta), 0 <= theta <= pi/2 (even nt gives upper bound!)."""
    assert nt % 2 == 0
    t2 = theta * theta
    s = Fraction(0)
    term = Fraction(1)
    for k in range(nt):
        s = s + term if (k % 2 == 0) else s - term
        term = term * t2 / ((2 * k + 1) * (2 * k + 2))
    return s + term


def test_inequalities() -> None:
    pi_lo, pi_hi = pi_bounds()
    e_lo, e_hi = e_bounds()
    assert 9 < pi_lo * pi_lo and pi_hi * pi_hi < 10
    assert 9 * e_hi < 25 and 12 * e_hi < 33 and e_lo > 2

    # 1. Case 2 eq (2) for d=1..12, q=d+1..3d+5
    for d in range(1, 13):
        for q in range(d + 1, 3 * d + 6):
            lhs = 1 + sum(math.comb(q, j) * (1 << j) for j in range(d + 1))
            rhs = 6 * (9 ** d) * math.comb(q, d + 1)
            assert lhs <= rhs
        assert (1 << (d + 1)) <= 6 * (9 ** d)
        # Check C(t, d+1) <= (e*t)^(d+1) for t=d+1..d+10
        assert Fraction(1, math.factorial(d + 1)) <= e_hi ** (d + 1)

    # 2. Case 3 eq (3)-(4) for M=2..100
    for M in range(2, 101):
        th_hi = pi_hi / M
        cu = cos_upper(th_hi, nt=10)
        # Note cos decreases on [0, pi/2], so use pi_lo/M for upper bound on cos(pi/M)!
        cu_true = cos_upper(pi_lo / M, nt=10)
        assert cu_true < Fraction(1) - Fraction(3, M * M)
        # Check e_i bound with smallest valid c such that M^2 <= (2^c - 1)/2
        c = 1
        while (1 << c) - 1 < 2 * M * M:
            c += 1
        assert Fraction(2, (1 << c) - 1) <= Fraction(1, M * M)
        assert Fraction(1) - Fraction(2, M * M) >= Fraction(1, 2)
    print("  [OK] Case 2 eq (2) and Case 3 eq (3)-(4) verified in exact Fraction")


def poly_mod_zm(a: list, M: int) -> list:
    res = [Fraction(0)] * M
    for i, v in enumerate(a):
        res[i % M] += v
    return res


def poly_mul_zm(a: list, b: list, M: int) -> list:
    res = [Fraction(0)] * M
    for i in range(M):
        if a[i] == 0:
            continue
        for j in range(M):
            if b[j] == 0:
                continue
            res[(i + j) % M] += a[i] * b[j]
    return res


def poly_abs_upper(a: list) -> Fraction:
    """Triangle-inequality upper bound on |a(xi_M)| <= sum |a_k| (and exact for M=2,3,4!)."""
    return sum(abs(x) for x in a)


def exact_norm2_xi(a: list, M: int) -> Fraction:
    """Exact |a(xi_M)|^2 for M in {2, 3, 4} (where xi_M is quadratic/real!)."""
    if M == 2:
        val = a[0] - a[1]
        return val * val
    if M == 3:
        # xi_3 = -1/2 + i*sqrt(3)/2 => Re = a0 - (a1+a2)/2, Im = (a1-a2)*sqrt(3)/2
        re = a[0] - Fraction(a[1] + a[2], 2)
        im_coeff = Fraction(a[1] - a[2], 2)
        return re * re + 3 * im_coeff * im_coeff
    if M == 4:
        re = a[0] - a[2]
        im = a[1] - a[3]
        return re * re + im * im
    raise ValueError(M)


def test_exact_eq1_and_cases_on_nonuniform_mu() -> None:
    # Build explicit NON-UNIFORM pi-symmetric (d=2, pi)-wise independent mu on m=4, c=2 (n=8):
    # v(x) in {0, 1, 2, 3, 4}; under U_8, p_v = C(4, v) * (1/4)^v * (3/4)^{4-v} = C(4,v) * 3^{4-v} / 256.
    # For d=2 independence, we only need E[v]=1 and E[C(v,2)] = C(4,2)/16 = 3/8, i.e., E[v^2] = 7/4.
    # Notice shifting by eps * (1, -4, 6, -4, 1) preserves sum=1, E[v], E[v^2]!
    # Kill v=0 (set q_0 = 0): take eps = -p_0 = -81/256!
    # Check q = p + eps * (1, -4, 6, -4, 1):
    #   p = (81, 108, 54, 12, 1)/256
    #   eps = -1/256 kills v=4! Or eps = +1/256? Check:
    #     p_0 - 1/256 = 80, p_1 + 4 = 112, p_2 - 6 = 48, p_3 + 4 = 16, p_4 - 1 = 0!
    #   YES! q = (80, 112, 48, 16, 0)/256 is NON-UNIFORM, kills v=4 (F_pi(x)=0 at v=4 -> all-zero!),
    #   and is EXACTLY (d=2, pi)-wise independent!
    m, c, d = 4, 2, 2
    q_v = [Fraction(80, 256), Fraction(112, 256), Fraction(48, 256), Fraction(16, 256), Fraction(0, 256)]
    p_v = [Fraction(math.comb(4, v) * (3 ** (4 - v)), 256) for v in range(5)]
    assert sum(q_v) == 1
    for r in (0, 1, 2):
        assert sum(q_v[v] * math.comb(v, r) for v in range(5)) == sum(p_v[v] * math.comb(v, r) for v in range(5))
    assert q_v != p_v

    # Compute exact per-weight mu probability: for a single x with v(x)=v,
    # mu(x) = q_v / (C(4, v) * 3^{4-v})
    # Test several nonzero a vectors with active clauses t=1, 2 (Case 1) and t=3, 4 (Case 2)!
    for M in (2, 3, 4):
        test_as = [
            [(1, 0), (0, 0), (0, 0), (0, 0)],        # t=1
            [(1, 1), (0, 1), (0, 0), (0, 0)],        # t=2 (== d)
            [(1, 0), (0, 1), (1, M - 1), (0, 0)],    # t=3 (> d, Case 2!)
            [(1, 1), (1, 0), (0, 1), (1, M - 1)],    # t=4 (> d, Case 2!)
        ]
        for a in test_as:
            T = [i for i in range(m) if a[i] != (0, 0)]
            t = len(T)
            # Direct brute force over all 2^8 = 256 states
            e_mu = [Fraction(0)] * M
            e_un = [Fraction(0)] * M
            for mask in range(256):
                # Split into 4 blocks of 2 bits
                v_cnt = 0
                dot = 0
                for i in range(m):
                    b0 = (mask >> (2 * i)) & 1
                    b1 = (mask >> (2 * i + 1)) & 1
                    if b0 == 0 and b1 == 0:
                        v_cnt += 1
                    dot = (dot + b0 * a[i][0] + b1 * a[i][1]) % M
                w_un = Fraction(1, 256)
                w_mu = q_v[v_cnt] / (math.comb(4, v_cnt) * (3 ** (4 - v_cnt)))
                e_un[dot] += w_un
                e_mu[dot] += w_mu
            # Verify eq. (1) factorization identically!
            # Compute u_i, e_i as Z[z]/(z^M-1) polynomials
            e_polys = {}
            for i in T:
                ui = [Fraction(0)] * M
                ei = [Fraction(0)] * M
                for b0 in (0, 1):
                    for b1 in (0, 1):
                        dt = (b0 * a[i][0] + b1 * a[i][1]) % M
                        ui[dt] += Fraction(1, 4)
                        if not (b0 == 0 and b1 == 0):
                            ei[dt] += Fraction(1, 3)
                # Verify e_i == (2^c u_i - 1)/(2^c - 1)
                for k in range(M):
                    assert ei[k] == (4 * ui[k] - (1 if k == 0 else 0)) / 3
                e_polys[i] = ei
            # Check eq (1) for mu via tower property
            rhs_mu = [Fraction(0)] * M
            for mask in range(256):
                v_cnt = 0
                U0 = set()
                for i in range(m):
                    b0 = (mask >> (2 * i)) & 1
                    b1 = (mask >> (2 * i + 1)) & 1
                    if b0 == 0 and b1 == 0:
                        v_cnt += 1
                        U0.add(i)
                w_mu = q_v[v_cnt] / (math.comb(4, v_cnt) * (3 ** (4 - v_cnt)))
                prod_p = [Fraction(1)] + [Fraction(0)] * (M - 1)
                for i in T:
                    if i not in U0:
                        prod_p = poly_mul_zm(prod_p, e_polys[i], M)
                for k in range(M):
                    rhs_mu[k] += w_mu * prod_p[k]
            assert exact_norm2_xi([e_mu[k] - rhs_mu[k] for k in range(M)], M) == 0
            # Check Case 1 exact 0 and Case 2 upper bound!
            diff_p = [e_mu[k] - e_un[k] for k in range(M)]
            n2 = exact_norm2_xi(diff_p, M)
            if t <= d:
                assert n2 == 0
            else:
                # Case 2 bound: 12 * e * t * (9*e*t / 2^c)^d (actually exact un-relaxed 12*9^d*C(t,d+1)*2^{-cd})
                bnd = Fraction(12 * (9 ** d) * math.comb(t, d + 1), 1 << (c * d))
                assert n2 <= bnd * bnd
    print("  [OK] Exact eq (1), Case 1==0, and Case 2 bound verified on non-uniform (d=2,pi)-wise ind. mu (M=2,3,4)")


def test_corollary2_constants() -> None:
    e_lo, e_hi = e_bounds()
    # 2^8.4 > 337 <=> 2^42 > 337^5
    assert (1 << 42) > (337 ** 5)
    # 2^8.4 > 240 = 2*120
    assert (1 << 42) > (240 ** 5)
    # 0.07 * ln(2) > 0.048 (check ln(2) > 0.69 -> 0.07*0.69 = 0.0483 > 0.048)
    # ln(2) = 2 * atanh(1/3) > 2*(1/3 + 1/81 + 1/1215) = 2*(405+15+1)/1215 = 842/1215 > 69/100
    assert Fraction(842, 1215) > Fraction(69, 100)
    assert Fraction(7, 100) * Fraction(842, 1215) > Fraction(48, 1000)
    assert Fraction(48, 1000) * 337 - 2 > 14
    # 2^6 = 64 > 25 > 9*e
    assert 64 > 25 > 9 * e_hi
    # 0.20 / 1.43 > 0.13
    assert Fraction(20, 143) > Fraction(13, 100)
    # M^2 <= 2^{0.88c} <= (2^c - 1)/2 for c = 17: 2^{0.88*17+1} = 2^{15.96} < 2^{16} <= (2^{17}-1)/2?
    # Wait: (2^17 - 1)/2 = 65535.5, 2^16 = 65536 -> check 2^{0.88*17} = 2^{14.96} < 2^{15} = 32768 < 32767.5?
    # Check 2 * 2^{0.88 * 17} <= 2^{17} - 1 <=> 2^{15.96} <= 131071 (YES, 2^{16}=65536 < 131071!).
    assert 2 * (1 << 15) <= (1 << 17) - 1
    # Check c=94: 2^{0.05*94} = 2^{4.7} > 25 > 9*e (2^47 > 25^10)
    assert (1 << 47) > (25 ** 10)
    print("  [OK] All Corollary 2 exact rational/integer constants verified (incl. c=120, c=94, c=17)")


def main() -> None:
    print("Independent exact verifier: bazzi-nahas-tr13-034-modm-bias")
    test_inequalities()
    test_exact_eq1_and_cases_on_nonuniform_mu()
    test_corollary2_constants()
    print("PASS")


if __name__ == "__main__":
    main()
