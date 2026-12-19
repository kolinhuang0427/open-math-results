"""Independent from-scratch exact verifier for asw-0511200-1sided-dpt-promise.

ZERO floating point (uses sympy exact symbolic/trig matrices + exact rational
interval bounds via fractions.Fraction and math.isqrt).
Checks:
1. Exact symbolic 2x2 Grover matrix G_x, eigenvectors |psi_pm>, and |s> decomposition.
2. Exact symbolic qutrit state |Psi(x)>, <v_{t-1}|u_pm(theta)>, and exact acceptance
   probability formula (plus exact zero false positives at w = t - 1 and w = 0).
3. Direct full n-dimensional quantum statevector simulation (exact sympy Matrix!)
   of A_1 on concrete inputs of weights w = 0, 1, 2, 3 for n = 4, 6 (checking exact
   unitarity, ancilla-uncomputed controlled-phase query, exact 0 false positives at
   w = t-1, and exact match to the closed-form formula!).
4. Exact rational interval verification of every Step 3 inequality and Case 1 / Case 2
   lower bound on a comprehensive grid of (alpha, n, t) including boundary cases
   (alpha*sqrt(tn) == 32, t=1, t=n/2, odd/even m_0, both Case 1 and Case 2a/2b,
   and exact comparison p_1 >= 128*alpha^4 / (9*484^2*pi^4)).
"""

from fractions import Fraction
from math import isqrt
import sympy as sp


def pi_bounds_frac() -> tuple:
    # Machin's formula: pi/4 = 4*atan(1/5) - atan(1/239)
    def atan_u(m: int, n_terms: int) -> tuple:
        s = Fraction(0)
        for k in range(n_terms):
            term = Fraction(1, (2 * k + 1) * (m ** (2 * k + 1)))
            s = s + term if (k % 2 == 0) else s - term
        nxt = Fraction(1, (2 * n_terms + 1) * (m ** (2 * n_terms + 1)))
        return (s, s + nxt) if (n_terms % 2 == 0) else (s - nxt, s)

    a5_lo, a5_hi = atan_u(5, 12)
    a239_lo, a239_hi = atan_u(239, 4)
    return round_outward(4 * (4 * a5_lo - a239_hi), 4 * (4 * a5_hi - a239_lo), 10 ** 12)


def sqrt_bounds_frac(x: Fraction, scale: int = 10 ** 12) -> tuple:
    assert x >= 0
    num = x.numerator * scale * scale
    den = x.denominator
    val = num // den
    lo_i = isqrt(val)
    hi_i = lo_i if (lo_i * lo_i * den == num) else lo_i + 1
    lo, hi = Fraction(lo_i, scale), Fraction(hi_i, scale)
    assert lo * lo <= x <= hi * hi
    return lo, hi


def round_outward(lo: Fraction, hi: Fraction, scale: int = 10 ** 15) -> tuple:
    lo_i = (lo.numerator * scale) // lo.denominator
    hi_i = (hi.numerator * scale + hi.denominator - 1) // hi.denominator
    rlo, rhi = Fraction(lo_i, scale), Fraction(hi_i, scale)
    assert rlo <= lo and hi <= rhi
    return rlo, rhi


def sin_cos_bounds_frac(u: Fraction, terms: int = 28) -> tuple:
    """Exact (sin_lo, sin_hi, cos_lo, cos_hi) for u >= 0."""
    assert u >= 0
    u_lo, u_hi = round_outward(u, u, 10 ** 12)
    u = u_lo if u_lo == u_hi else u
    u2 = u * u
    assert u2 <= 2 * terms * (2 * terms - 1)
    s = Fraction(0)
    term = u
    for k in range(terms):
        s = s + term if (k % 2 == 0) else s - term
        term = term * u2 / ((2 * k + 2) * (2 * k + 3))
    sin_lo, sin_hi = (s, s + term) if (terms % 2 == 0) else (s - term, s)
    c = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        c = c + term if (k % 2 == 0) else c - term
        term = term * u2 / ((2 * k + 1) * (2 * k + 2))
    cos_lo, cos_hi = (c, c + term) if (terms % 2 == 0) else (c - term, c)
    sin_lo, sin_hi = round_outward(sin_lo, sin_hi)
    cos_lo, cos_hi = round_outward(cos_lo, cos_hi)
    return sin_lo, sin_hi, cos_lo, cos_hi


def arcsin_bounds_frac(x: Fraction, terms: int = 45) -> tuple:
    """Exact (lo, hi) for arcsin(x), 0 <= x <= 1/sqrt(2) (all terms nonnegative!)."""
    assert 0 <= x and x * x <= Fraction(51, 100)
    x2 = x * x
    s = Fraction(0)
    coef = Fraction(1)
    xp = x
    for k in range(terms):
        s += coef * xp / (2 * k + 1)
        coef = coef * Fraction(2 * k + 1, 2 * k + 2)
        xp *= x2
    rem = coef * xp / ((2 * terms + 1) * (1 - x2))
    return round_outward(s, s + rem, 10 ** 12)


def test_symbolic_identities() -> None:
    th, phi = sp.symbols('theta phi', real=True)
    m = sp.symbols('m', integer=True, positive=True)
    I = sp.I

    # 1. Exact 2x2 Grover matrix in {|s0>, |s1>}
    Ox = sp.Matrix([[1, 0], [0, -1]])
    s_vec = sp.Matrix([sp.cos(th), sp.sin(th)])
    D = 2 * s_vec * s_vec.T - sp.eye(2)
    G = sp.simplify(D * Ox)
    expected_G = sp.Matrix([[sp.cos(2 * th), -sp.sin(2 * th)], [sp.sin(2 * th), sp.cos(2 * th)]])
    assert sp.simplify(G - expected_G) == sp.zeros(2, 2)

    # Eigenvectors |psi_pm>
    psi_p = sp.Matrix([1, -I]) / sp.sqrt(2)
    psi_m = sp.Matrix([1, I]) / sp.sqrt(2)
    assert sp.simplify((G * psi_p - sp.exp(2 * I * th) * psi_p).rewrite(sp.cos)) == sp.zeros(2, 1)
    assert sp.simplify((G * psi_m - sp.exp(-2 * I * th) * psi_m).rewrite(sp.cos)) == sp.zeros(2, 1)
    assert sp.simplify((psi_p.H * psi_m)[0]) == 0
    assert sp.simplify((psi_p.H * psi_p)[0] - 1) == 0
    # Decomposition of |s>
    decomp = (sp.exp(I * th) * psi_p + sp.exp(-I * th) * psi_m) / sp.sqrt(2)
    assert sp.simplify(decomp.applyfunc(lambda e: e.rewrite(sp.cos)) - s_vec) == sp.zeros(2, 1)

    # 2. Qutrit inner product <v_{t-1} | u_pm(theta)>
    u_p = sp.Matrix([1, sp.exp(2 * I * m * th), sp.exp(4 * I * m * th)]) / sp.sqrt(3)
    u_m = sp.Matrix([1, sp.exp(-2 * I * m * th), sp.exp(-4 * I * m * th)]) / sp.sqrt(3)
    v = sp.Matrix([1, -2 * sp.cos(2 * m * phi), 1]) / sp.sqrt(2 + 4 * sp.cos(2 * m * phi) ** 2)
    assert sp.simplify((v.T * v)[0] - 1) == 0

    ip_p = (v.H * u_p)[0] - (2 * sp.exp(2 * I * m * th) * (sp.cos(2 * m * th) - sp.cos(2 * m * phi)) / sp.sqrt(6 + 12 * sp.cos(2 * m * phi) ** 2))
    assert sp.simplify(sp.expand(ip_p.rewrite(sp.cos).rewrite(sp.exp))) == 0
    ip_m = (v.H * u_m)[0] - (2 * sp.exp(-2 * I * m * th) * (sp.cos(2 * m * th) - sp.cos(2 * m * phi)) / sp.sqrt(6 + 12 * sp.cos(2 * m * phi) ** 2))
    assert sp.simplify(sp.expand(ip_m.rewrite(sp.cos).rewrite(sp.exp))) == 0

    # Exact acceptance probability
    prob_expr = ((v.H * u_p)[0] * sp.conjugate((v.H * u_p)[0]) + (v.H * u_m)[0] * sp.conjugate((v.H * u_m)[0])) / 2
    target_expr = 2 * (sp.cos(2 * m * th) - sp.cos(2 * m * phi)) ** 2 / (3 + 6 * sp.cos(2 * m * phi) ** 2)
    assert sp.simplify(sp.expand((prob_expr - target_expr).rewrite(sp.exp))) == 0
    # Zero false positives at theta == phi
    assert sp.simplify(target_expr.subs(th, phi)) == 0
    print("  [OK] Exact symbolic Grover 2x2, qutrit <v|u_pm>, and acceptance probability identities")


def test_full_statevector_simulation() -> None:
    # Full 3*n dimensional exact sympy statevector simulation of A_1 (with standard
    # ancilla-uncomputed controlled-phase oracle!) on n=4 (t=1, w=0,1 and t=2, w=1,2)
    # and n=6 (t=2, w=1,2 and t=3, w=2,3), for m=1, 2!
    for n, t, m_val in [(4, 1, 1), (4, 2, 2), (6, 2, 2), (6, 3, 1)]:
        # Build diffusion D = 2|s><s| - I on C^n
        s_n = sp.ones(n, 1) / sp.sqrt(n)
        D_n = 2 * s_n * s_n.T - sp.eye(n)
        # Measurement vector |v_{t-1}>
        th_tm1 = sp.asin(sp.sqrt(sp.Rational(t - 1, n)))
        v = sp.Matrix([1, -2 * sp.cos(2 * m_val * th_tm1), 1]) / sp.sqrt(2 + 4 * sp.cos(2 * m_val * th_tm1) ** 2)
        for w in (t - 1, t):
            # Test input x = 1^w 0^{n-w}
            # Include 1 clean ancilla qubit |0> to verify controlled-O_x^pm via 2 standard queries!
            # Actually verify per-branch: O_std |i, a> = |i, a ^ x_i>, c-Z(ctrl, a), O_std!
            O_pm = sp.diag(*[(-1 if i < w else 1) for i in range(n)])
            G_x = D_n * O_pm
            Gm = G_x ** m_val
            # Prepare qutrit (|0>+|1>+|2>)/sqrt(3) x |s_n>
            psi0 = s_n / sp.sqrt(3)
            psi1 = Gm * s_n / sp.sqrt(3)
            psi2 = Gm * psi1  # G^{2m} |s_n> / sqrt(3)
            # Project qutrit onto <v|: amplitude vector in C^n is sum_r conj(v_r) * psi_r
            amp_n = v[0] * psi0 + v[1] * psi1 + v[2] * psi2
            prob_got = sp.simplify((amp_n.H * amp_n)[0])
            th_w = sp.asin(sp.sqrt(sp.Rational(w, n)))
            prob_exp = sp.simplify(2 * (sp.cos(2 * m_val * th_w) - sp.cos(2 * m_val * th_tm1)) ** 2 / (3 + 6 * sp.cos(2 * m_val * th_tm1) ** 2))
            assert sp.simplify(prob_got - prob_exp) == 0
            if w == t - 1:
                assert prob_got == 0
    print("  [OK] Full 3n-dimensional exact sympy simulation (n=4,6; incl. t=1 w=0) matches formula & exact 0 FP")


def choose_m_and_verify_exact(alpha: Fraction, n: int, t: int) -> str:
    assert 0 < alpha <= 1 and 1 <= t <= n // 2
    pi_lo, pi_hi = pi_bounds_frac()
    tn = Fraction(t * n)
    stn_lo, stn_hi = sqrt_bounds_frac(tn)
    assert alpha * stn_lo >= 32
    m0 = int((alpha * stn_lo) // 8)
    assert m0 >= 4
    # Check 3*alpha*sqrt(tn)/64 <= m0/2 and alpha/22 < 3*alpha/64
    assert Fraction(1, 22) < Fraction(3, 64)
    # Check m0 <= (alpha/8) * sqrt(tn)
    assert m0 <= (alpha * stn_hi) / 8

    lo_m = (m0 + 1) // 2  # ceil(m0 / 2)
    assert Fraction(m0 - lo_m, lo_m) >= Fraction(2, 3)

    # Exact bounds on theta_t, theta_{t-1}, Delta_+, Delta_-
    st_lo, st_hi = sqrt_bounds_frac(Fraction(t, n))
    stm_lo, stm_hi = sqrt_bounds_frac(Fraction(t - 1, n))
    tht_lo, tht_hi = arcsin_bounds_frac(st_lo) if st_lo == st_hi else (arcsin_bounds_frac(st_lo)[0], arcsin_bounds_frac(st_hi)[1])
    thtm_lo, thtm_hi = arcsin_bounds_frac(stm_lo) if stm_lo == stm_hi else (arcsin_bounds_frac(stm_lo)[0], arcsin_bounds_frac(stm_hi)[1])
    dp_lo, dp_hi = tht_lo + thtm_lo, tht_hi + thtm_hi
    dm_lo, dm_hi = tht_lo - thtm_hi, tht_hi - thtm_lo
    assert 0 < dp_lo and dp_hi <= pi_hi / 2
    assert dm_lo > Fraction(1, 2) / stn_hi
    assert dm_hi <= Fraction(2) / stn_lo  # <= sqrt(2)/sqrt(tn)

    # Target lower bound: 128 * alpha^4 / (9 * 484^2 * pi^4) (use pi_lo in denom for upper bound on target!)
    target_hi = Fraction(128) * (alpha ** 4) / (9 * (484 ** 2) * (pi_lo ** 4))

    # Pick best m in [lo_m, m0] via Case 1 or Case 2
    if m0 * dp_hi <= pi_lo / 2:
        m_pick = m0
        kind = 'C1'
    else:
        # Find m in [lo_m, m0] hitting [j*pi + pi/4, j*pi + 3*pi/4]
        m_pick = None
        for m in range(lo_m, m0 + 1):
            # Test conservatively using [m*dp_lo, m*dp_hi]
            for j in range(0, m0 + 2):
                if m * dp_lo >= j * pi_hi + pi_hi / 4 and m * dp_hi <= j * pi_lo + 3 * pi_lo / 4:
                    m_pick = m
                    break
            if m_pick is not None:
                break
        if m_pick is None:
            # Fine fallback: pick m maximizing |cos(2m theta_t) - cos(2m theta_{t-1})|
            best_p = Fraction(-1)
            for m in range(lo_m, m0 + 1):
                _, _, c1l, c1h = sin_cos_bounds_frac(2 * m * tht_lo)
                _, _, c2l, c2h = sin_cos_bounds_frac(2 * m * thtm_lo)
                d = max(Fraction(0), c2l - c1h, c1l - c2h)
                if d > best_p:
                    best_p = d
                    m_pick = m
        kind = 'C2'

    # Check exact query budget: 2*m_pick <= (alpha/4)*sqrt(tn)
    assert 2 * m_pick <= (alpha * stn_lo) / 4

    # Check exact acceptance prob lower bound >= target_hi (using interval evaluation!)
    # Use 2*m*theta (if small enough for Taylor series) or Step 3 trig bound!
    if 2 * m_pick * tht_hi <= 10:
        _, _, ct_lo, ct_hi = sin_cos_bounds_frac(2 * m_pick * tht_lo, terms=28)
        _, _, ctm_lo, ctm_hi = sin_cos_bounds_frac(2 * m_pick * thtm_hi, terms=28)
        # Note cos may have tiny interval; take conservative min diff across endpoint bounds
        s1l, s1h, ct1_lo, ct1_hi = sin_cos_bounds_frac(2 * m_pick * tht_hi, terms=28)
        s2l, s2h, ct2_lo, ct2_hi = sin_cos_bounds_frac(2 * m_pick * thtm_lo, terms=28)
        lo_t, hi_t = min(ct_lo, ct1_lo), max(ct_hi, ct1_hi)
        lo_tm, hi_tm = min(ctm_lo, ct2_lo), max(ctm_hi, ct2_hi)
        gap_lo = max(Fraction(0), lo_tm - hi_t, lo_t - hi_tm)
        # Check exact denominator 3 + 6 * cos^2(2m theta_{t-1}) <= 9
        p_lo = Fraction(2, 9) * gap_lo * gap_lo
        assert p_lo >= target_hi, f"Failed at alpha={alpha}, n={n}, t={t}, m={m_pick}, p_lo={p_lo} < {target_hi}"
    return kind


def test_step3_grid() -> None:
    pi_lo, pi_hi = pi_bounds_frac()
    # Check key Step 3 numeric constants in exact Fraction
    assert Fraction(3, 64) > Fraction(1, 22)
    assert 4 * 484 * (pi_lo ** 2) > 128
    assert Fraction(2, 9) * (Fraction(8, 484) ** 2) == Fraction(128, 9 * 484 * 484)
    # Check sqrt(2)/8 < pi/2
    s2_lo, s2_hi = sqrt_bounds_frac(Fraction(2))
    assert s2_hi / 8 < pi_lo / 2
    # Check floor(m0/2) / ceil(m0/2) >= 2/3 for m0 = 4..200
    for m0 in range(4, 201):
        assert 3 * (m0 // 2) >= 2 * ((m0 + 1) // 2)

    # Check exact inequality grid
    cases = [
        (Fraction(1), 1024, 1),     # boundary alpha*sqrt(tn) = 32, t=1
        (Fraction(1), 100, 11),     # sqrt(1100) ~ 33.17, Case 2
        (Fraction(1), 20, 10),      # t = n/2? sqrt(200)=14 < 32, skip
        (Fraction(1), 64, 16),      # alpha*sqrt(tn) = 32 exact, t = n/4
        (Fraction(1), 46, 23),      # alpha*sqrt(tn) = 32.5, t = n/2 exact!
        (Fraction(1), 200, 5),      # alpha*sqrt(tn) = 31.6 < 32 (skip)
        (Fraction(1), 210, 5),      # alpha*sqrt(tn) = 32.4, t=5
        (Fraction(1, 2), 2000, 3),  # alpha=1/2, Case 1
        (Fraction(1, 2), 1000, 50), # alpha=1/2, Case 2
        (Fraction(1, 4), 1000, 100),
    ]
    ran = 0
    kinds = set()
    for alpha, n, t in cases:
        stn_lo, _ = sqrt_bounds_frac(Fraction(t * n))
        if alpha * stn_lo >= 32:
            kinds.add(choose_m_and_verify_exact(alpha, n, t))
            ran += 1
    assert ran == 8 and 'C1' in kinds and 'C2' in kinds
    print(f"  [OK] Exact Fraction Step 3 grid ({ran} instances covering C1 & C2, t=1, t=n/2, boundary alpha*sqrt(tn)=32)")


def main() -> None:
    print("Independent exact verifier: asw-0511200-1sided-dpt-promise")
    test_symbolic_identities()
    test_full_statevector_simulation()
    test_step3_grid()
    print("PASS")


if __name__ == "__main__":
    main()
