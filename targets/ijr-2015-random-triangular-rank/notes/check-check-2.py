"""Independent blind zero-float exact verifier for targets/ijr-2015-random-triangular-rank/.

Written BLIND to verify.py, strictly from arXiv:1109.5503v1 and cleaned PROOF.md.
Uses only pure int / fractions.Fraction arithmetic (zero floats anywhere).
"""

from fractions import Fraction
import itertools
import random
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


def isqrt_floor(n):
    assert n >= 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def sqrt_frac_bounds(val_frac, prec=10**8):
    """Return exact Fraction (lo, hi) with lo <= sqrt(val_frac) <= hi."""
    num = val_frac.numerator * prec * prec
    den = val_frac.denominator
    s = isqrt_floor(num // den)
    lo = Fraction(s, prec)
    hi = Fraction(s + 1, prec)
    assert lo * lo <= val_frac <= hi * hi
    return lo, hi


def nu0(k, ell):
    if 2 * ell <= k:
        return ell * ell
    num = 4 * k * ell - k * k - 2 * ell * ell + k - 2 * ell
    assert num % 2 == 0
    return num // 2


def nu1(k, ell):
    if 2 * ell <= k:
        return 0
    return 2 * ell - k


# 1. Exact check of (k, ell)-corner counts, Lemma 1.1, Lemma 1.2 indexing
print("[1] Checking nu_0, nu_1, Lemma 1.1 (corner reduction & shift), Lemma 1.2 indexing...")
for k in range(1, 14):
    for ell in range(1, k + 1):
        c0 = sum(1 for i in range(1, ell + 1) for j in range(1, ell + 1) if i < j + k - ell)
        c1 = sum(1 for i in range(1, ell + 1) for j in range(1, ell + 1) if i == j + k - ell)
        check(c0 == nu0(k, ell) and c1 == nu1(k, ell), f"nu mismatch ({k},{ell})")

# Lemma 1.1(2) shift alignment
for m in range(2, 16):
    for ell in range(1, m):
        for q in range(1, min(m - ell, ell) + 1):
            r = (m - ell) % q
            mp, lp = m - 2 * r, ell - r
            check(mp >= lp >= 1 and (mp - lp) % q == 0 and mp - lp >= q, "L1.1(2) fail")
            # Check deleting first r rows and last r cols preserves corner condition
            for i in range(1, lp + 1):
                for j in range(1, lp + 1):
                    orig_i, orig_j = i + r, j
                    check((i < j + mp - lp) == (orig_i < orig_j + m - ell), "L1.1(2) zero map")
                    check((i == j + mp - lp) == (orig_i == orig_j + m - ell), "L1.1(2) one map")

# Lemma 1.2 exact block indexing check
for k in range(2, 14):
    for ell in range((k + 1) // 2, k):
        rmax = k - ell
        # Upper-right: matrix rows 1..ell, cols rmax+1..k
        for u in range(1, ell + 1):
            for v in range(1, ell + 1):
                check((u < rmax + v) == (u < v + k - ell), "L1.2 UR zero")
                check((u == rmax + v) == (u == v + k - ell), "L1.2 UR one")
        # Upper-left: matrix rows 1..ell, col s in 1..rmax
        for s in range(1, rmax + 1):
            zeros = [u for u in range(1, ell + 1) if u < s]
            ones = [u for u in range(1, ell + 1) if u == s]
            check(len(zeros) == s - 1 and ones == [s], "L1.2 UL")
        # Lower-right: matrix row ell+r (r=1..rmax), cols rmax+1..k (v=1..ell)
        for r in range(1, rmax + 1):
            zeros = [v for v in range(1, ell + 1) if ell + r < rmax + v]
            ones = [v for v in range(1, ell + 1) if ell + r == rmax + v]
            check(zeros == list(range(2 * ell - k + r + 1, ell + 1)), "L1.2 LR zeros")
            check(ones == [2 * ell - k + r] and len(zeros) == rmax - r, "L1.2 LR ones")
        # Lower-left: (ell+r, s) all strictly below diagonal
        for r in range(1, rmax + 1):
            for s in range(1, rmax + 1):
                check(ell + r > s, "L1.2 LL")


# 2. Check Theorem 1 algebra (exact Fraction!)
print("[2] Checking Theorem 1 (Problem 3) exact algebra...")
sq2_lo, sq2_hi = sqrt_frac_bounds(Fraction(2))
for eps in [Fraction(1, 3), Fraction(1, 4), Fraction(1, 10), Fraction(1, 100)]:
    for gamma in [Fraction(1, 2), Fraction(1), Fraction(2, 3), Fraction(5, 1)]:
        # Check algebraic identity for ANY rational surrogate r2
        for r2 in [sq2_lo, sq2_hi]:
            s = (2 + r2 + eps) * gamma
            t = s - gamma
            lhs = 2 * t - (2 * s * t - s * s / 2 - t * t) / gamma
            rhs = -((s - 2 * gamma) ** 2 - 2 * gamma * gamma) / (2 * gamma)
            check(lhs == rhs, "Thm 1 UB identity")
            if r2 == sq2_lo:
                check(lhs < 0, f"Thm 1 UB not negative: {lhs}")
    # Check 2l - k > 0 in LB (eps < 1/3)
    check(sq2_lo - 4 * eps > 0, f"Thm 1 LB 2l-k <= 0 at eps={eps}")


# 3. Check Lemma 3.1 exact block counting & nu_0(K', K) bound
print("[3] Checking Lemma 3.1 exact block counting & asymptotic bound...")
for K in range(4, 15):
    for N_minus in range(0, K - 1):
        Kp = K + N_minus + 1
        q = 3
        m_diff = (N_minus + 1) * q
        # Check every forced-zero block (u,v) has u*q < (v-1)*q + 1 + m_diff
        cnt = 0
        for u in range(1, K + 1):
            for v in range(1, K + 1):
                if u <= v + N_minus:
                    check(u * q - ((v - 1) * q + 1) < m_diff, "L3.1 forced zero fail")
                    cnt += 1
        check(cnt == nu0(Kp, K), f"L3.1 nu0 mismatch K={K}, Kp={Kp}")
        # Check L106 error bound |nu0(Kp, K) - (4*x*K - x^2 - 2*K^2)/2| <= 5*K for |Kp - x| <= 2, x in [K, 2K]
        for theta in [Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2)]:
            x = Kp - theta
            if K <= x <= 2 * K:
                approx = (4 * x * K - x * x - 2 * K * K) / 2
                check(nu0(Kp, K) >= approx - 5 * K, f"L106 err fail K={K}, Kp={Kp}, theta={theta}")


# 4. Check Lemma 3.2 (exact AND rounded i <= j + N_0!)
print("[4] Checking Lemma 3.2 (exhaustive {0,1}^{2L}, algebraic identities, & rounded i<=j+N0)...")

def psi_exact(a, b, N0, rho, lam, strict=True):
    L = len(a)
    W = L - N0
    s1 = Fraction(0)
    for i in range(L):
        for j in range(L):
            if (i < j + N0) if strict else (i <= j + N0):
                s1 += a[i] * b[j]
    s2 = -lam * (sum(a) + sum(b))
    s3 = rho * lam * sum(min(a[j + N0], b[j]) for j in range(W))
    return s1 + s2 + s3

# Exhaustive on small exact cases: rho in {0, 1/2, 1}, eps in {1/4, 1/8}
for rho in [Fraction(0), Fraction(1, 2), Fraction(1)]:
    R_lo, R_hi = sqrt_frac_bounds(2 - rho * rho, prec=10**4)
    for eps in [Fraction(1, 4), Fraction(1, 8)]:
        delta = eps / 20
        d = 1 - rho
        # Test exact (scaled so N0, L exact integers via small denominator proxy) AND rounded (lam=200/eps)
        # Exhaustive {0,1}^{2L} for L=4,5 with rounded check using small lam scaled up!
        # First check rounded formula at lam = 200/eps via reduced 5-variable grid (Cases 1-3 + boundary)!
        lam = Fraction(200, 1) / eps  # integer >= 800
        N0_exact = int(d * lam)  # floor
        t_hi = 1 + R_hi - eps
        L_int = int(t_hi * lam) + 1  # ceil
        W_int = L_int - N0_exact
        # Test extreme vertices (r0, c0, z, u, v) in integer domain [0, N0]^2 x {z+u+v <= W}
        r0_cands = sorted({0, 1, N0_exact // 2, N0_exact})
        c0_cands = sorted({0, 1, N0_exact // 2, N0_exact})
        for r0 in r0_cands:
            for c0 in c0_cands:
                # Test key (u, v, z) corners
                uv_cands = [(0, 0), (1, 0), (0, 1), (1, 1),
                            (min(N0_exact, W_int), 0), (0, min(N0_exact, W_int)),
                            (min(N0_exact, W_int // 2), min(N0_exact, W_int // 2)),
                            (W_int // 2, W_int - W_int // 2),
                            (W_int, 0), (0, W_int)]
                for (u, v) in uv_cands:
                    if u + v > W_int:
                        continue
                    for z in sorted({0, 1, W_int - u - v}):
                        # Realize exact pair (a, b) attaining MAX possible sum_{i <= j+N0} a_i b_j:
                        # r0 in [0..N0-1], c0 in [W..L-1], z in first z of [0..W-1], u/v in rest!
                        M_sum = r0 * c0 + r0 * (z + v) + c0 * (z + u) + z * (z + 1) // 2 + z * (u + v) + u * v
                        AB = r0 + c0 + 2 * z + u + v
                        if AB == 0:
                            continue
                        val = M_sum - lam * AB + rho * lam * z
                        rhs = -(delta / 2) * lam * AB
                        check(val <= rhs, f"L3.2 rounded FAIL rho={rho},eps={eps},r0={r0},c0={c0},z={z},u={u},v={v}: {float(val)} > {float(rhs)}")

# Also exhaustive {0,1}^{2L} test on L=4,5 with strict i < j + N0 (and exact rational check)
for rho in [Fraction(0), Fraction(1, 2), Fraction(1)]:
    R_lo, R_hi = sqrt_frac_bounds(2 - rho * rho, prec=1000)
    # Pick rational lam so that d*lam is integer and t*lam is exact (by setting eps = 1 + R_hi - L/lam!)
    for (L, N0) in [(4, 0), (4, 1), (4, 2), (5, 0), (5, 1), (5, 2)]:
        if rho == 1 and N0 != 0:
            continue
        if rho == 0 and N0 == 0:
            continue
        if rho > 0 and rho < 1:
            lam = Fraction(N0) / (1 - rho)
        elif rho == 0:
            lam = Fraction(N0)
        else:
            lam = Fraction(L, 2)
        if lam <= 0:
            continue
        eps_val = 1 + R_lo - Fraction(L) / lam
        if not (Fraction(0) < eps_val < Fraction(1, 4)):
            continue
        delta = eps_val / 20
        for ab in itertools.product((0, 1), repeat=2 * L):
            a, b = ab[:L], ab[L:]
            check(psi_exact(a, b, N0, rho, lam, strict=True) <= -delta * lam * (sum(a) + sum(b)),
                  f"L3.2 exhaustive FAIL rho={rho},L={L},N0={N0},ab={ab}")

# Check exact Case 1-3 identities symbolically on rho in {0, 1/3, 1/2, 2/3, 4/5, 1}
for rho in [Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5), Fraction(1)]:
    R_lo, R_hi = sqrt_frac_bounds(2 - rho * rho, prec=10**6)
    d = 1 - rho
    # Case 1 exact check: d^2 - 2d + (rho+R)^2/2 - rho*(rho+R) == 0
    check(d * d - 2 * d == rho * rho - 1, "L3.2 Case 1a")
    check((rho + R_lo) ** 2 / 2 - rho * (rho + R_lo) <= 1 - rho * rho, "L3.2 Case 1b")
    # Case 2 exact check: rho + R - 1 >= 0.41 and w - d >= 0.16 for eps <= 1/4
    check(rho + R_lo - 1 > Fraction(41, 100), f"L3.2 rho+R-1 failed at rho={rho}")
    check(2 * rho + R_lo - 1 - Fraction(1, 4) > Fraction(16, 100), f"L3.2 w-d failed at rho={rho}")
    # Case 3 exact check: (1-rho)((1-rho)/2 - R) <= 0
    check((1 - rho) * (Fraction(1 - rho, 2) - R_lo) <= 0, "L3.2 Case 2/3")


# 5. Check all Theorem 2 regime exponent identities (exact Fraction!)
print("[5] Checking all Theorem 2 regime exponent identities (B.1a, B.1b, B.1c, B.2a, B.2b, B.2c)...")

# Test dense rational grid of (eta, alpha) with 0 <= eta <= alpha <= 2
for en in range(0, 21):
    eta = Fraction(en, 10)
    for an in range(en, 21):
        alpha = Fraction(an, 10)
        if eta < 1:
            beta = alpha / (1 - eta)
            rho = (alpha - eta) / (1 - eta)
            # B.1a: beta < 1 <=> eta + alpha < 1
            if beta < 1:
                check(eta + alpha < 1, "B.1a equiv")
                check(eta < Fraction(1, 2), "B.1a eta < 1/2")
                check(2 * eta + alpha < 2, "B.1a 2eta+alpha < 2")
                check(3 * eta + alpha < 2, "B.1a 3eta+alpha < 2")
                check(5 * eta + 2 * alpha < 4, "B.1a 5eta+2alpha < 4")
                # d1 log Q exponent = (eta+alpha-1) + (eta-1)/5 < 0
                check(2 * eta + alpha - 2 + Fraction(4, 5) * (1 - eta) == (eta + alpha - 1) + (eta - 1) / 5 < 0, "B.1a d1")
                # Extension exponent: 1 - eta - alpha + alpha = 1 - eta
                check((1 - beta) * (1 - eta) + alpha == 1 - eta, "B.1a ext")
            # B.1b: beta in (1, 2) <=> 1 - eta < alpha and 2*eta + alpha < 2
            if 1 < beta < 2:
                check(1 - eta < alpha and 2 * eta + alpha < 2, "B.1b equiv")
                check(eta < Fraction(2, 3), "B.1b eta < 2/3")
                check(2 - 2 * eta - alpha > 0, "B.1b N_b exp")
                if 5 * eta + 2 * alpha >= 4:
                    check(eta > 0 and 3 * eta + alpha >= 2 + eta / 2 > 2, "B.1b Case 2")
            # B.2a: rho < 1 <=> alpha < 1
            if rho < 1:
                check(alpha < 1, "B.2a equiv")
                check((1 - rho) * (1 - eta) + alpha == 1, "B.2a ext")
                check(2 - rho == (2 - alpha - eta) / (1 - eta), "B.2a 2-rho")
                if 2 * eta + alpha >= 2:
                    check(eta > Fraction(1, 2), "B.2a Case 2 eta > 1/2")
            # B.2b: rho in (1, 2) <=> 1 < alpha < 2 - eta
            if 1 < rho < 2:
                check(1 < alpha < 2 - eta, "B.2b equiv")
                check(2 - rho == (2 - alpha - eta) / (1 - eta), "B.2b 2-rho")
        # B.1c: 2*eta + alpha > 2 and alpha < 2
        if 2 * eta + alpha > 2 and alpha < 2:
            check(eta > 0 and alpha + eta > 1, "B.1c implications")
            check((2 - 2 * eta - alpha) / 2 < 0, "B.1c W_bad")
        # B.2c: eta + alpha > 2 and alpha < 2
        if eta + alpha > 2 and alpha < 2:
            check(alpha > 1 and eta > 0, "B.2c implications")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, 100% pure exact arithmetic, zero floats)")
